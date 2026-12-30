# Agentic Infra Hub

**A high-signal, actively curated engineering resource hub for Agentic Infrastructure — skills, protocols, harnesses, sandboxes, evals, production articles, tutorials, newsletters, blogs, and builders to follow.**

[![Last Commit](https://img.shields.io/github/last-commit/rbb17/ML-Engineering-Hub?style=flat-square)](https://github.com/rbb17/ML-Engineering-Hub/commits/main)
[![Link & Quality Check](https://github.com/rbb17/ML-Engineering-Hub/actions/workflows/link-check.yml/badge.svg)](https://github.com/rbb17/ML-Engineering-Hub/actions/workflows/link-check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-64748b?style=flat-square)](LICENSE)

> **Evolution of `ML-Engineering-Hub`:** This repository evolved from its original ML Engineering resource list into **Agentic Infra Hub** — an opinionated, engineering-first guide focused strictly on the infrastructure required to build, sandbox, evaluate, observe, and operate reliable AI agents in production. Initial catalog audited in December 2026; weekly CI checks HTTP reachability, internal links, and heading anchors.

---

## Navigation

| Guide | What's Inside |
| :--- | :--- |
| **[Skills, Standards & Registries](docs/skills.md)** | `SKILL.md` & `AGENTS.md` specs, `skills.sh`, ClawHub, top official & community skill packs, individual must-install skills, and skill supply-chain security |
| **[Agentic Infra Stack](docs/infra-stack.md)** | Full 8-layer open-source & production stack: protocols (MCP, A2A, AG-UI, ACP), sandboxes, harnesses, durable execution, evals/observability, memory, gateways/serving, and security |
| **[Articles, Benchmarks & Tutorials](docs/articles-and-tutorials.md)** | Primary engineering deep dives (Anthropic, OpenAI, Cursor, Cognition, Vercel, Cloudflare, Modal, Stripe, Manus), evals guides, key 2025–2026 benchmarks/papers, courses, and cookbooks |
| **[Newsletters, Sites, Podcasts & X Follows](docs/community-and-follows.md)** | Highest-signal newsletters, engineering blogs, live leaderboards/trackers, podcasts/YouTube channels, and 45+ primary-source-verified X/Twitter builders grouped by specialty |

---

## The Agentic Infrastructure Stack

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│  1. SKILLS & CONTEXT        SKILL.md · AGENTS.md · Context7 · Repomix        │
├──────────────────────────────────────────────────────────────────────────────┤
│  2. PROTOCOLS               MCP (+ MCP Apps) · A2A · AG-UI · ACP             │
├──────────────────────────────────────────────────────────────────────────────┤
│  3. HARNESSES & SDKs        Claude Code / SDK · Codex · OpenClaw · Pi        │
│                             OpenCode · LangGraph · PydanticAI · Vercel AI    │
├──────────────────────────────────────────────────────────────────────────────┤
│  4. DURABLE EXECUTION       Temporal · Restate · Vercel Workflow · Inngest   │
├──────────────────────────────────────────────────────────────────────────────┤
│  5. SANDBOXES & BROWSERS    E2B · OpenSandbox · Modal · Cloudflare Sandbox   │
│                             Docker Sandboxes · Playwright MCP · Stagehand    │
├──────────────────────────────────────────────────────────────────────────────┤
│  6. MEMORY & STATE          Mem0 · Letta · Graphiti · Cognee                 │
├──────────────────────────────────────────────────────────────────────────────┤
│  7. OBS, EVALS & BENCHMARKS Langfuse · Phoenix · Promptfoo · Inspect AI      │
│                             Harbor / Terminal-Bench · SWE-bench · Braintrust │
├──────────────────────────────────────────────────────────────────────────────┤
│  8. SERVING, GATEWAYS & SEC vLLM · SGLang · LMCache · Dynamo · LiteLLM       │
│                             Bifrost · Infisical Agent Vault · Snyk AgentScan │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## Start Here: 10 Essential Picks

If you only have 15 minutes to level up on modern agentic infrastructure, start with these ten primary resources:

1. **Standard — [Agent Skills Specification (`agentskills.io`)](https://agentskills.io/home):** The open `SKILL.md` progressive-disclosure format for packaging repeatable procedural knowledge across coding and general agents.
2. **Skill Pack — [Superpowers (`obra/superpowers`)](https://github.com/obra/superpowers):** Battle-tested software engineering skills (`brainstorming`, `test-driven-development`, `systematic-debugging`, `subagent-driven-development`).
3. **Protocol — [Model Context Protocol (`modelcontextprotocol.io`)](https://modelcontextprotocol.io):** The USB-C standard connecting agents to tools, data, and interactive UIs (MCP Apps).
4. **Architecture — [Building Effective AI Agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents):** Still the clearest taxonomy separating workflows from autonomous agents.
5. **Context — [Effective Context Engineering for AI Agents (Anthropic)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents):** How to treat context windows as a scarce, decaying attention budget rather than an append-only log.
6. **Harnesses — [Harness Engineering for Self-Improvement (Lilian Weng, 2026)](https://lilianweng.github.io/posts/2026-07-04-harness/):** Deep systems analysis of why the harness—not just the base model—drives real-world agent capability.
7. **Multi-Agent Reality Check — [Don't Build Multi-Agents (Cognition)](https://cognition.com/blog/dont-build-multi-agents):** Essential engineering principles on shared context, reliability, and when single-threaded agents beat premature swarms.
8. **Evals — [AI Evals: Everything You Need to Know (Hamel Husain, 2026)](https://hamel.dev/blog/posts/evals-faq/):** Practical error-analysis-driven evaluation methodology for production AI systems.
9. **Hands-On Build — [How to Build an Agent (Thorsten Ball / Amp)](https://ampcode.com/notes/how-to-build-an-agent):** Strips away framework magic by building a working coding agent from scratch in ~400 lines.
10. **Daily Signal — [Latent Space / AI News](https://latent.space/news/) & [Simon Willison's Weblog](https://simonwillison.net/):** Two of the highest-signal daily engineering feeds covering agent harnesses, models, and tooling.

---

## Core Highlights (Quick Index)

### 1. Best Agent Skills & Standards

*Full catalog, installer CLIs, individual skill picks, and supply-chain security in **[docs/skills.md](docs/skills.md)**.*

- **[Agent Skills (`agentskills.io`)](https://agentskills.io/home)** · [Spec Repo](https://github.com/agentskills/agentskills) — Open `SKILL.md` standard with three-stage progressive disclosure (discovery, activation, execution).
- **[AGENTS.md](https://agents.md/)** · [GitHub](https://github.com/agentsmd/agents.md) — Open repository-level instruction format adopted across Codex, Claude Code, Cursor, Gemini CLI, and OpenCode.
- **[skills.sh](https://www.skills.sh/)** · [`vercel-labs/skills`](https://github.com/vercel-labs/skills) — Open Agent Skills directory and `npx skills add <owner/repo>` installer CLI.
- **[ClawHub](https://clawhub.ai/)** · [`openclaw/clawhub`](https://github.com/openclaw/clawhub) — Skill and plugin registry for OpenClaw agents.
- **[Superpowers (`obra/superpowers`)](https://github.com/obra/superpowers)** — Engineering workflow skills for TDD, systematic debugging, plan execution, and subagent-driven development.
- **[Anthropic Official Skills (`anthropics/skills`)](https://github.com/anthropics/skills)** — Reference skills including `skill-creator`, `mcp-builder`, `frontend-design`, `docx`, `pdf`, and `pptx`.
- **[ECC (`affaan-m/ECC`)](https://github.com/affaan-m/ECC)** — Cross-harness skills, memory, security, and performance optimization patterns for Claude Code, Codex, OpenCode, and Cursor.
- **[Vercel Agent Skills (`vercel-labs/agent-skills`)](https://github.com/vercel-labs/agent-skills)** — Official React, Next.js, composition patterns, and deployment skills.
- **[Trail of Bits Security Skills (`trailofbits/skills`)](https://github.com/trailofbits/skills)** — Vulnerability detection, static analysis, and security audit workflows for coding agents.
- **[Agent Skills for Context Engineering (`muratcankoylan/Agent-Skills-for-Context-Engineering`)](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering)** — Reusable skills dedicated to context architecture and multi-agent patterns.
- **[Snyk Agent Scan (`snyk/agent-scan`)](https://github.com/snyk/agent-scan)** — Static and behavioral security scanner for agent skills, MCP servers, and tool definitions.

---

### 2. Core Agentic Infra Stack

*Full 8-layer breakdown with 65+ verified projects in **[docs/infra-stack.md](docs/infra-stack.md)**.*

- **Protocols:** [Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol) · [MCP Reference Servers](https://github.com/modelcontextprotocol/servers) · [MCP Registry](https://github.com/modelcontextprotocol/registry) · [MCP Apps](https://github.com/modelcontextprotocol/ext-apps) · [FastMCP](https://github.com/PrefectHQ/fastmcp) · [A2A Protocol](https://github.com/a2aproject/A2A) · [AG-UI](https://github.com/ag-ui-protocol/ag-ui) · [ACP](https://github.com/agentclientprotocol/agent-client-protocol)
- **Sandboxes & Browsers:** [E2B](https://github.com/e2b-dev/E2B) · [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) · [Modal Sandboxes](https://modal.com/blog/sandbox-launch) · [Cloudflare Sandboxes](https://github.com/cloudflare/sandbox-sdk) · [Docker Sandboxes](https://www.docker.com/products/docker-sandboxes/) · [Microsandbox](https://github.com/superradcompany/microsandbox) · [Playwright MCP](https://github.com/microsoft/playwright-mcp) · [Stagehand](https://github.com/browserbase/stagehand) · [Browser-Use](https://github.com/browser-use/browser-use)
- **Harnesses & SDKs:** [OpenClaw](https://github.com/openclaw/openclaw) · [OpenCode](https://github.com/anomalyco/opencode) · [Claude Code](https://github.com/anthropics/claude-code) · [OpenAI Codex](https://github.com/openai/codex) · [Pi](https://github.com/earendil-works/pi) · [Gemini CLI](https://github.com/google-gemini/gemini-cli) · [OpenHands](https://github.com/OpenHands/OpenHands) · [Goose](https://github.com/aaif-goose/goose) · [LangGraph](https://github.com/langchain-ai/langgraph) · [PydanticAI](https://github.com/pydantic/pydantic-ai) · [Vercel AI SDK](https://github.com/vercel/ai) · [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) · [Google ADK](https://github.com/google/adk-python) · [Strands Harness SDK](https://github.com/strands-agents/harness-sdk)
- **Durable Execution:** [Temporal](https://github.com/temporalio/temporal) · [Restate](https://github.com/restatedev/restate) · [Vercel Workflow SDK](https://github.com/vercel/workflow) · [Inngest](https://github.com/inngest/inngest) · [DBOS](https://github.com/dbos-inc/dbos-transact-py)
- **Observability & Evals:** [Langfuse](https://github.com/langfuse/langfuse) · [Arize Phoenix](https://github.com/Arize-ai/phoenix) · [Promptfoo](https://github.com/promptfoo/promptfoo) · [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) · [Harbor](https://github.com/harbor-framework/harbor) · [Terminal-Bench](https://www.tbench.ai/) · [SWE-bench](https://www.swebench.com/)
- **Memory & Context:** [Mem0](https://github.com/mem0ai/mem0) · [Letta](https://github.com/letta-ai/letta) · [Graphiti](https://github.com/getzep/graphiti) · [Cognee](https://github.com/topoteretes/cognee) · [Context7](https://github.com/upstash/context7) · [Repomix](https://github.com/yamadashy/repomix)
- **Gateways & Serving:** [vLLM](https://github.com/vllm-project/vllm) · [SGLang](https://github.com/sgl-project/sglang) · [LMCache](https://github.com/LMCache/LMCache) · [NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo) · [LiteLLM](https://github.com/BerriAI/litellm) · [Bifrost](https://github.com/maximhq/bifrost) · [Portkey Gateway](https://github.com/Portkey-AI/gateway)
- **Security & Guardrails:** [Infisical Agent Vault](https://github.com/Infisical/agent-vault) · [Snyk Agent Scan](https://github.com/snyk/agent-scan) · [NVIDIA NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)

---

### 3. Must-Read Articles, Benchmarks & Tutorials

*Full annotated reading list, papers, and hands-on courses in **[docs/articles-and-tutorials.md](docs/articles-and-tutorials.md)**.*

- **[Effective Harnesses for Long-Running Agents (Anthropic)](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)** — Multi-session continuity, progress state, and verification harnesses.
- **[Harness Design for Long-Running Apps (Anthropic)](https://www.anthropic.com/research/harness-design-long-running-apps)** — Architectural patterns for autonomous multi-hour application engineering.
- **[Unrolling the Codex Agent Loop (OpenAI)](https://openai.com/index/unrolling-the-codex-agent-loop/)** & **[Harness Engineering (OpenAI)](https://openai.com/index/harness-engineering/)** — Inside OpenAI's production coding agent loop and harness architecture.
- **[Context Engineering for AI Agents: Lessons from Building Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)** — Practical lessons on KV-cache hit rates, tool masking, filesystem offloading, and error retention.
- **[Code Mode: The Better Way to Use MCP (Cloudflare)](https://blog.cloudflare.com/code-mode/)** & **[Code Execution with MCP (Anthropic)](https://www.anthropic.com/research/code-execution-with-mcp)** — Why executing typed code against MCP APIs beats stuffing dozens of tool schemas into context.
- **[Making Every Harness Durable (Vercel)](https://vercel.com/blog/making-every-harness-durable)** — Durable execution, replayability, and crash recovery for multi-step agent runs.
- **[Firecracker vs. gVisor for AI Agent Sandboxes (E2B, Dec 2026)](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes)** — Isolation models, cold-start tradeoffs, and kernel attack surfaces for untrusted agent execution.
- **[Minions: Stripe's One-Shot, End-to-End Coding Agents](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents)** — How Stripe runs production unattended coding agents in isolated devboxes with deterministic CI gates.
- **[Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction)** · **[DeepLearning.AI: MCP with Anthropic](https://www.deeplearning.ai/courses/mcp-build-rich-context-ai-apps-with-anthropic)** · **[DeepLearning.AI: Agent Skills with Anthropic](https://www.deeplearning.ai/courses/agent-skills-with-anthropic)** · **[Anthropic Courses](https://anthropic.skilljar.com/)**

---

### 4. Best Newsletters, Websites & X (Twitter) Folks to Follow

*Complete directory with cadence, URLs, podcasts, and 50+ primary-source-verified X handles in **[docs/community-and-follows.md](docs/community-and-follows.md)**.*

- **Top Newsletters:** [Latent Space / AI News](https://latent.space/news/) · [Ahead of AI (Sebastian Raschka)](https://magazine.sebastianraschka.com/) · [Interconnects (Nathan Lambert)](https://www.interconnects.ai/) · [Import AI (Jack Clark)](https://importai.substack.com/) · [The Pragmatic Engineer (Gergely Orosz)](https://newsletter.pragmaticengineer.com/) · [SemiAnalysis](https://newsletter.semianalysis.com/) · [Exploring Language Models (Maarten Grootendorst)](https://newsletter.maartengrootendorst.com/) · [The Batch (DeepLearning.AI)](https://www.deeplearning.ai/the-batch)
- **Top Engineering Blogs & Hubs:** [Anthropic Research & Engineering](https://www.anthropic.com/research) · [OpenAI Cookbook](https://developers.openai.com/cookbook) · [Cursor Blog](https://cursor.com/blog) · [Cognition Blog](https://cognition.com/blog) · [Vercel Blog](https://vercel.com/blog) · [Cloudflare Blog](https://blog.cloudflare.com/) · [Modal Blog](https://modal.com/blog) · [Simon Willison](https://simonwillison.net/) · [Hamel Husain](https://hamel.dev/) · [Eugene Yan](https://eugeneyan.com/writing/) · [Lilian Weng](https://lilianweng.github.io/) · [Artificial Analysis](https://artificialanalysis.ai/) · [OpenRouter Rankings](https://openrouter.ai/rankings)
- **Selected X (Twitter) Builders (all primary-source verified — see full 50+ list in [docs/community-and-follows.md](docs/community-and-follows.md)):**
  - *Harnesses, Coding Agents & Skills:* [@mitsuhiko](https://x.com/mitsuhiko) · [@steipete](https://x.com/steipete) · [@badlogicgames](https://x.com/badlogicgames) · [@thorstenball](https://x.com/thorstenball) · [@thdxr](https://x.com/thdxr) · [@affaanmustafa](https://x.com/affaanmustafa) · [@xingyaow_](https://x.com/xingyaow_) · [@GeoffreyHuntley](https://x.com/GeoffreyHuntley) · [@techgirl1908](https://x.com/techgirl1908)
  - *Context, Evals & Applied AI:* [@simonw](https://x.com/simonw) · [@HamelHusain](https://x.com/HamelHusain) · [@sh_reya](https://x.com/sh_reya) · [@eugeneyan](https://x.com/eugeneyan) · [@chipro](https://x.com/chipro) · [@RLanceMartin](https://x.com/RLanceMartin) · [@swyx](https://x.com/swyx) · [@_philschmid](https://x.com/_philschmid) · [@dbreunig](https://x.com/dbreunig) · [@dexhorthy](https://x.com/dexhorthy)
  - *MCP, Sandboxes, Memory & Obs:* [@denniscode](https://x.com/denniscode) · [@jlowin](https://x.com/jlowin) · [@mlejva](https://x.com/mlejva) · [@bernhardsson](https://x.com/bernhardsson) · [@threepointone](https://x.com/threepointone) · [@charlespacker](https://x.com/charlespacker) · [@marcklingen](https://x.com/marcklingen) · [@samuelcolvin](https://x.com/samuelcolvin)
  - *Inference & Systems:* [@karpathy](https://x.com/karpathy) · [@lilianweng](https://x.com/lilianweng) · [@rasbt](https://x.com/rasbt) · [@natolambert](https://x.com/natolambert) · [@lm_zheng](https://x.com/lm_zheng) · [@woosuk_k](https://x.com/woosuk_k) · [@KaichaoYou](https://x.com/KaichaoYou)

---

## Maintaining Quality (Zero Link Rot)

This repository includes an automated link checker and duplicate detector at [`scripts/check_links.py`](scripts/check_links.py) and a scheduled GitHub Actions workflow at [`.github/workflows/link-check.yml`](.github/workflows/link-check.yml).

```bash
python3 scripts/check_links.py
```

Contributions are welcome — please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a PR.
