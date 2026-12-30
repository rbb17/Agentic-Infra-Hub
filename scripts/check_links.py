#!/usr/bin/env python3
"""Verify internal Markdown links, heading anchors, duplicate URLs, and external HTTP reachability."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse

# Nested badge syntax: [![alt](img-url)](dest-url)
BADGE_LINK_RE = re.compile(r"\[!\[[^\]]*\]\(([^)\s]+)\)\]\(([^)\s]+)\)")
# Standard Markdown link or image: [label](target) — allows backticks inside label
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")

X_HOSTS = {"x.com", "www.x.com", "twitter.com", "www.twitter.com"}

# Domains that routinely block automated curl/CI probes with 403/429 despite being live.
BOT_PROTECTED_HOSTS = {
    "linkedin.com",
    "www.linkedin.com",
    "substack.com",
    "openai.com",
    "developers.openai.com",
    "platform.openai.com",
    "www.deeplearning.ai",
    "deeplearning.ai",
}

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def find_markdown_files(root: Path) -> list[Path]:
    return [p for p in sorted(root.rglob("*.md")) if ".git" not in p.parts]


def gh_slug(text: str) -> str:
    """Approximate GitHub Markdown heading anchor slug generation."""
    # Strip inline markdown links/formatting inside headings
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("`", "").strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"\s", "-", text)
    return text


def collect_heading_slugs(path: Path) -> set[str]:
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if not m:
            continue
        base = gh_slug(m.group(2))
        if not base:
            continue
        if base in counts:
            counts[base] += 1
            slugs.add(f"{base}-{counts[base]}")
        else:
            counts[base] = 0
            slugs.add(base)
    return slugs


def _strip_standalone_code_spans(line: str) -> str:
    """Remove inline code spans that are NOT inside a Markdown link label `[...](...)`.

    Keeps backtick-wrapped link labels like ``[`scripts/check_links.py`](scripts/check_links.py)``
    intact while ignoring literal example links inside inline code like ``(`[Name](url)`)``.
    """
    out: list[str] = []
    pos = 0
    for m in INLINE_CODE_RE.finditer(line):
        start, end = m.span()
        # Preserve code span if directly wrapped by [ ... ](
        before = line[:start]
        after = line[end:]
        if before.endswith("[") and after.startswith("]("):
            out.append(line[pos:end])
        else:
            out.append(line[pos:start])
            out.append(" " * (end - start))
        pos = end
    out.append(line[pos:])
    return "".join(out)


def extract_links(path: Path) -> list[tuple[int, str]]:
    links: list[tuple[int, str]] = []
    in_fence = False
    for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        cleaned = _strip_standalone_code_spans(line)

        # First extract nested badge links [![alt](img)](dest) and blank them out
        def _record_badge(match: re.Match[str]) -> str:
            img_url, dest_url = match.group(1).strip(), match.group(2).strip()
            links.append((idx, img_url))
            links.append((idx, dest_url))
            return " " * (match.end() - match.start())

        cleaned = BADGE_LINK_RE.sub(_record_badge, cleaned)

        for match in MD_LINK_RE.finditer(cleaned):
            target = match.group(2).strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            links.append((idx, target))
    return links


def normalize_url_for_dedup(url: str) -> str:
    parsed = urlparse(url)
    path = parsed.path.rstrip("/")
    query = f"?{parsed.query}" if parsed.query else ""
    return f"{parsed.scheme.lower()}://{parsed.netloc.lower()}{path}{query}"


def _run_curl(url: str, timeout: int, head_only: bool) -> tuple[int, str, str, int]:
    cmd = [
        "curl",
        "-sS",
        "-L",
        "--proto",
        "=http,https",
        "--max-redirs",
        "10",
        "-o",
        "/dev/null",
        "-m",
        str(timeout),
        "-w",
        "%{http_code} %{url_effective}",
        "-A",
        USER_AGENT,
    ]
    if head_only:
        cmd.append("-I")
    else:
        # Cap response body downloads (e.g. multi-MB PDFs) to first byte when supported
        cmd.extend(["-r", "0-0"])
    cmd.append(url)
    proc = subprocess.run(cmd, capture_output=True, text=True)
    out = proc.stdout.strip().split(" ", 1)
    code_str = out[0] if out and out[0].isdigit() else "0"
    final_url = out[1] if len(out) > 1 else url
    return int(code_str), final_url, proc.stderr.strip(), proc.returncode


def check_url(url: str, timeout: int = 12, retries: int = 2) -> tuple[str, int | str, str]:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()

    if host in X_HOSTS:
        # X blocks unauthenticated curl; validate profile handle format only.
        path = parsed.path.strip("/")
        if re.fullmatch(r"[A-Za-z0-9_]{1,15}", path):
            return (url, "X_FORMAT_OK", "x-handle-format-only")
        return (url, "INVALID_X_PATH", f"Unexpected X profile path: {path!r}")

    last_code: int | str = 0
    last_info = ""

    for attempt in range(retries + 1):
        # Try HEAD first to avoid downloading large bodies; fall back to ranged GET / plain GET
        code, final_url, stderr, rc = _run_curl(url, timeout, head_only=True)
        if rc != 0 or code in {400, 403, 405, 406, 500, 501}:
            code, final_url, stderr, rc = _run_curl(url, timeout, head_only=False)
            if code == 416:
                # 416 Range Not Satisfiable on empty/special resource; confirm with plain GET
                cmd = [
                    "curl", "-sS", "-L", "--proto", "=http,https", "--max-redirs", "10",
                    "-o", "/dev/null", "-m", str(timeout), "-w", "%{http_code} %{url_effective}",
                    "-A", USER_AGENT, url,
                ]
                proc = subprocess.run(cmd, capture_output=True, text=True)
                out = proc.stdout.strip().split(" ", 1)
                code = int(out[0]) if out and out[0].isdigit() else 0
                final_url = out[1] if len(out) > 1 else url
                stderr = proc.stderr.strip()
                rc = proc.returncode

        if 200 <= code < 300:
            return (url, code, final_url)

        last_code = code if code else "CURL_ERR"
        last_info = stderr or final_url

        if (code in {429, 500, 502, 503, 504} or rc != 0) and attempt < retries:
            time.sleep(1.5 * (attempt + 1))
            continue
        break

    if isinstance(last_code, int) and last_code in {403, 429} and (
        host in BOT_PROTECTED_HOSTS or host.endswith(".substack.com")
    ):
        return (url, last_code, f"bot-protected ({last_info})")
    return (url, last_code, last_info)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Markdown links in Agentic Infra Hub.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--skip-http", action="store_true", help="Only validate local paths, anchors, and duplicates.")
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()

    md_files = find_markdown_files(args.root)
    slugs_by_file = {md.resolve(): collect_heading_slugs(md) for md in md_files}

    external_urls: dict[str, list[str]] = {}
    local_errors: list[str] = []
    anchor_errors: list[str] = []
    duplicate_warnings: list[str] = []
    http_scheme_warnings: list[str] = []

    for md in md_files:
        rel = md.relative_to(args.root)
        seen_in_file: dict[str, int] = {}
        for line_no, target in extract_links(md):
            if target.startswith("mailto:"):
                continue

            if target.startswith("#"):
                frag = target[1:]
                if not frag or frag not in slugs_by_file[md.resolve()]:
                    anchor_errors.append(f"ANCHOR_MISS  {rel}:{line_no} -> {target}")
                continue

            if target.startswith("http://") or target.startswith("https://"):
                if target.startswith("http://"):
                    http_scheme_warnings.append(f"INSECURE_HTTP  {rel}:{line_no} -> {target}")
                if "img.shields.io" in target or "/actions/workflows/" in target and target.endswith("/badge.svg"):
                    continue
                norm = normalize_url_for_dedup(target)
                if norm in seen_in_file and rel.parts[0] == "docs":
                    duplicate_warnings.append(
                        f"DUP  {rel}:{line_no} repeats {target} (first at line {seen_in_file[norm]})"
                    )
                else:
                    seen_in_file[norm] = line_no
                external_urls.setdefault(target, []).append(f"{rel}:{line_no}")
                continue

            # Relative file link (with optional #anchor)
            if "#" in target:
                path_part, frag = target.split("#", 1)
            else:
                path_part, frag = target, ""
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                local_errors.append(f"LOCAL_MISS  {rel}:{line_no} -> {target}")
            elif frag and resolved.suffix.lower() == ".md":
                if frag not in slugs_by_file.get(resolved, set()):
                    anchor_errors.append(f"ANCHOR_MISS  {rel}:{line_no} -> {target}")

    print(f"Scanned {len(md_files)} markdown files; found {len(external_urls)} unique external URLs.")

    if local_errors:
        print("\nBroken local links:")
        for e in local_errors:
            print(" ", e)

    if anchor_errors:
        print("\nBroken Markdown heading anchors:")
        for e in anchor_errors:
            print(" ", e)

    if duplicate_warnings:
        print("\nDuplicate URLs inside docs/:")
        for w in duplicate_warnings:
            print(" ", w)

    if http_scheme_warnings:
        print("\nInsecure http:// links (upgrade to https://):")
        for w in http_scheme_warnings:
            print(" ", w)

    http_errors: list[str] = []
    bot_notes: list[str] = []
    x_format_count = 0
    verified_2xx_count = 0

    if not args.skip_http:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            for url, code, info in pool.map(check_url, sorted(external_urls)):
                if code == "X_FORMAT_OK":
                    x_format_count += 1
                    continue
                if isinstance(code, int) and 200 <= code < 300:
                    verified_2xx_count += 1
                    continue
                if isinstance(code, int) and code in {403, 429} and info.startswith("bot-protected"):
                    bot_notes.append(f"WARN {code}  {url}  ({info})")
                    continue
                locs = ", ".join(external_urls[url][:3])
                http_errors.append(f"FAIL {code}  {url}  [{locs}] -> {info}")

        print(
            f"HTTP summary: {verified_2xx_count} verified HTTP 2xx, "
            f"{x_format_count} X handles format-checked only, "
            f"{len(bot_notes)} bot-protected (unverified by curl), "
            f"{len(http_errors)} failed."
        )

    if bot_notes:
        print(f"\nBot-protected (unverified by curl) URLs ({len(bot_notes)}):")
        for n in bot_notes:
            print(" ", n)

    if http_errors:
        print(f"\nBroken external URLs ({len(http_errors)}):")
        for e in http_errors:
            print(" ", e)

    if local_errors or anchor_errors or http_errors or duplicate_warnings or http_scheme_warnings:
        return 1
    print("\nAll blocking link & structure checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
