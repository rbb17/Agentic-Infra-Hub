# Contributing to Agentic Infra Hub

We keep **Agentic Infra Hub** high-signal, practical, and free of SEO spam or stale links.

## Curation Bar

Before adding a resource, verify it meets every criterion below:

1. **Primary source first:** Link to the official repository, specification, engineering blog post, paper, or author site — not third-party summaries, paywalled reposts, or affiliate links.
2. **Production or deep engineering relevance:** Every entry must help engineers design, build, sandbox, evaluate, observe, secure, or operate agentic infrastructure.
3. **Active and maintained:** Open-source repositories should be actively maintained (not archived) unless included explicitly as a foundational historical reference.
4. **Concise "why it matters":** Write one crisp technical sentence explaining what problem the resource solves or what takeaway it offers — avoid marketing adjectives ("revolutionary", "game-changing").
5. **Verified identity for X/Twitter handles:** Every X/Twitter account added to `docs/community-and-follows.md` must include an exact, verified handle (`https://x.com/<handle>`) and a concrete technical reason to follow.

## Pull Request Checklist

- [ ] Entry placed in the right `docs/*.md` guide (and optionally promoted to `README.md` only if truly foundational).
- [ ] No duplicate URLs within the same guide.
- [ ] Formatting matches existing entries (`- **[Name](url)** — Concise technical description.`).
- [ ] Ran `python3 scripts/check_links.py` locally with zero broken links or broken relative file references.
