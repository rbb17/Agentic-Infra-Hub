# Agent Skills, Standards & Registries

[← Back to Agentic Infra Hub](../README.md)

**Agent Skills** package repeatable engineering workflows, domain rules, scripts, and references into portable folders (`SKILL.md` + optional `scripts/`, `references/`, `assets/`) loaded on demand via progressive disclosure. Combined with repository-level `AGENTS.md` files, skills are the fastest-moving packaging layer in agentic infrastructure.

---

## Contents

- [Open Standards & Specifications](#open-standards--specifications)
- [Skill Registries & Installers](#skill-registries--installers)
- [Best Official & First-Party Skill Packs](#best-official--first-party-skill-packs)
- [Best Community Skill Frameworks & Curated Collections](#best-community-skill-frameworks--curated-collections)
- [Standout Individual Skills Worth Installing](#standout-individual-skills-worth-installing)
- [Skills Security, Benchmarks & Research](#skills-security-benchmarks--research)

---

## Open Standards & Specifications

- **[Agent Skills (`agentskills.io`)](https://agentskills.io/home)** · [Specification (`agentskills/agentskills`)](https://github.com/agentskills/agentskills) — The open `SKILL.md` specification originally released by Anthropic and adopted across coding agents. Uses three-stage progressive disclosure (*Discovery → Activation → Execution*) so agents can keep dozens of skills indexed without bloating context.
- **[AGENTS.md (`agents.md`)](https://agents.md/)** · [GitHub (`agentsmd/agents.md`)](https://github.com/agentsmd/agents.md) — Simple open convention for repository-level agent guidance (build/test commands, architecture invariants, style rules) read natively by Codex, Claude Code, Cursor, OpenCode, and Gemini CLI.
- **[Claude Code Skills Docs](https://code.claude.com/docs/en/skills)** — Practical reference on authoring, scoping, invoking, and testing skills in production workflows.

---

## Skill Registries & Installers

- **[skills.sh](https://www.skills.sh/)** · [CLI (`vercel-labs/skills`)](https://github.com/vercel-labs/skills) — Open Agent Skills directory and `npx skills add <owner/repo>` CLI for installing skills across multiple agent harnesses.
- **[ClawHub](https://clawhub.ai/)** · [GitHub (`openclaw/clawhub`)](https://github.com/openclaw/clawhub) — Skill and plugin registry for OpenClaw agents.
- **[Claude Code Templates (`davila7/claude-code-templates`)](https://github.com/davila7/claude-code-templates)** — Open-source registry and CLI for reusable agents, skills, commands, hooks, and MCP configurations.

---

## Best Official & First-Party Skill Packs

- **[Anthropic Skills (`anthropics/skills`)](https://github.com/anthropics/skills)** — Official reference skill catalog including `skill-creator`, `mcp-builder`, `frontend-design`, `doc-coauthoring`, `claude-api`, `docx`, `pdf`, and `pptx`.
- **[OpenAI Skills Catalog (`openai/skills`)](https://github.com/openai/skills)** — Official curated and system skills catalog for Codex.
- **[Vercel Agent Skills (`vercel-labs/agent-skills`)](https://github.com/vercel-labs/agent-skills)** — First-party skills for React/Next.js performance (`react-best-practices`), composition patterns, view transitions, and deployment workflows.
- **[Cloudflare Skills (`cloudflare/skills`)](https://github.com/cloudflare/skills)** — Official skills teaching agents to build with Cloudflare Agents SDK, Durable Objects, Workers, and AI Gateway.
- **[Hugging Face Skills (`huggingface/skills`)](https://github.com/huggingface/skills)** — Official skills covering `hf-cli`, datasets, training/serving environment setup, and cloud deployment planning.
- **[Supabase Agent Skills (`supabase/agent-skills`)](https://github.com/supabase/agent-skills)** — Official Postgres and Supabase best-practice skills (`supabase-postgres-best-practices`).
- **[Trail of Bits Security Skills (`trailofbits/skills`)](https://github.com/trailofbits/skills)** — Security engineering skills for vulnerability hunting, static analysis, and audit workflows from Trail of Bits.
- **[Google Chrome Modern Web Guidance (`GoogleChrome/modern-web-guidance`)](https://github.com/GoogleChrome/modern-web-guidance)** — Official Chrome team agent guidance keeping coding agents on modern web platform primitives instead of outdated 2019 JS workarounds.
- **[Cloudflare Security Audit Skill (Blog + Release)](https://blog.cloudflare.com/new-security-audit-skill/)** — Cloudflare's open-source security-audit skill engineered from real production vulnerability classes.

---

## Best Community Skill Frameworks & Curated Collections

- **[Superpowers (`obra/superpowers`)](https://github.com/obra/superpowers)** — The benchmark software-engineering skills methodology: structured brainstorming, TDD, systematic debugging, plan execution, code review, and subagent-driven development.
- **[ECC (`affaan-m/ECC`)](https://github.com/affaan-m/ECC)** — Cross-harness performance system bundling skills, instincts, memory, security checks, and research-first workflows for Claude Code, Codex, OpenCode, and Cursor.
- **[Agent Skills for Context Engineering (`muratcankoylan/Agent-Skills-for-Context-Engineering`)](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering)** — Focused skill suite encoding context-window hygiene, compression, and multi-agent coordination patterns.
- **[Awesome Claude Code (`hesreallyhim/awesome-claude-code`)](https://github.com/hesreallyhim/awesome-claude-code)** — High-activity curated index of skills, plugins, hooks, slash commands, and status lines.
- **[VoltAgent Claude Code Skills (`VoltAgent/claude-code-skills`)](https://github.com/VoltAgent/claude-code-skills)** — Large cross-agent catalog (1,000+ skills) compatible with Claude Code, Codex, Gemini CLI, and Cursor.
- **[Agentic Awesome Skills (`sickn33/agentic-awesome-skills`)](https://github.com/sickn33/agentic-awesome-skills)** — Extensive community skill catalog with local discovery tooling.
- **[Awesome Copilot (`github/awesome-copilot`)](https://github.com/github/awesome-copilot)** — Official GitHub community repository of custom instructions, agents, and skills.

---

## Standout Individual Skills Worth Installing

Instead of installing hundreds of noisy skills (which hurts tool/skill selection precision), start with a small, high-leverage set:

| Skill | Source | Why It Pays Off Immediately |
| :--- | :--- | :--- |
| **`skill-creator`** | `anthropics/skills` | Scaffolds, refines, and evaluates new `SKILL.md` bundles with tight trigger descriptions. |
| **`mcp-builder`** | `anthropics/skills` | Guides agents through designing clean, token-efficient MCP servers instead of bloated CRUD wrappers. |
| **`systematic-debugging`** | `obra/superpowers` | Forces root-cause reproduction and hypothesis testing before editing code—stops patch-thrashing loops. |
| **`test-driven-development`** | `obra/superpowers` | Enforces red-green-refactor verification loops so agents prove fixes with real failing tests first. |
| **`subagent-driven-development`** | `obra/superpowers` | Coordinates isolated implementation + independent review steps across bounded tasks. |
| **`react-best-practices`** | `vercel-labs/agent-skills` | Eliminates classic waterfall fetches, re-render traps, and bundle bloat in React/Next.js apps. |
| **`supabase-postgres-best-practices`** | `supabase/agent-skills` | Prevents schema, indexing, and Row-Level Security (RLS) footguns in Postgres backends. |
| **`agentic-actions-auditor` & `audit-context-building`** | `trailofbits/skills` | Applies disciplined threat modeling, CI/agentic workflow auditing, and security review context before shipping changes. |

---

## Skills Security, Benchmarks & Research

> **Operational Warning:** Treat third-party `SKILL.md` folders and bundled scripts like untrusted npm/PyPI packages—skills execute with your agent's permissions and can hide prompt-injection or credential-exfiltration payloads.

- **[Snyk Agent Scan (`snyk/agent-scan`)](https://github.com/snyk/agent-scan)** — Security scanner (formerly Invariant `mcp-scan`) for auditing AI agents, MCP servers, and agent skills for prompt injection, tool poisoning, and suspicious scripts.
- **[SkillsBench (arXiv:2602.12670)](https://arxiv.org/abs/2602.12670)** — Empirical benchmark evaluating when Agent Skills actually improve task completion versus adding instruction overhead.
- **[Evaluating AGENTS.md (arXiv:2602.11988)](https://arxiv.org/abs/2602.11988)** — Empirical study on how `AGENTS.md` files affect coding agent accuracy, token cost, and task latency.
- **[AGENTS.md Outperforms Skills in Our Agent Evals (Vercel)](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals)** — Crucial nuance: always-loaded compact repo guidance (`AGENTS.md`) can beat lazily triggered skills when the agent fails to recognize a skill trigger.
- **[State of Agent Skills (Vercel)](https://vercel.com/blog/state-of-agent-skills)** — Ecosystem data on skill adoption, packaging patterns, and failure modes.
- **[Equipping Agents with Agent Skills (Anthropic)](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)** — Original engineering rationale behind progressive disclosure and executable skill bundles.
- **[Evals Skills for Coding Agents (Hamel Husain)](https://hamel.dev/blog/posts/evals-skills/)** — How to encode evaluation workflows directly as reusable skills for coding agents.
- **[Agent Skills (Addy Osmani)](https://addyosmani.com/blog/agent-skills/)** — Practical engineering guide to authoring maintainable, composable skills for software teams.
