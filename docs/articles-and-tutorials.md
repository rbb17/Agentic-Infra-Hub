# Articles, Benchmarks & Tutorials

[← Back to Agentic Infra Hub](../README.md)

The best primary engineering writing, empirical papers, hands-on courses, and build-from-scratch guides on **Agentic Infrastructure** (initial catalog audited in December 2026). No generic listicles or SEO fluff.

---

## Contents

- [Must-Read Architecture & Agent Harness Articles](#must-read-architecture--agent-harness-articles)
- [Context Engineering, Tool Design & MCP Deep Dives](#context-engineering-tool-design--mcp-deep-dives)
- [Sandboxing, Durable Execution & Inference Engineering](#sandboxing-durable-execution--inference-engineering)
- [Evaluation, Reliability & Observability Articles](#evaluation-reliability--observability-articles)
- [Key Benchmarks & Technical Papers](#key-benchmarks--technical-papers)
- [Best Hands-On Courses, Cookbooks & Build-From-Scratch Guides](#best-hands-on-courses-cookbooks--build-from-scratch-guides)

---

## Must-Read Architecture & Agent Harness Articles

### Anthropic Research & Engineering
- **[Building Effective AI Agents](https://www.anthropic.com/research/building-effective-agents)** — Foundational guide distinguishing composable workflows (chaining, routing, parallelization, evaluator-optimizer) from autonomous agents.
- **[Effective Harnesses for Long-Running Agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)** — Practical blueprint for keeping multi-session agents coherent across context resets using initializer agents, structured progress files, and automated verification.
- **[Harness Design for Long-Running Apps](https://www.anthropic.com/research/harness-design-long-running-apps)** — Deep dive into designing generator/evaluator harnesses that sustain multi-hour autonomous app construction.
- **[How We Built Our Multi-Agent Research System](https://www.anthropic.com/research/multi-agent-research-system)** — Real production lessons on orchestrator-worker delegation, token economics, tool descriptions, and parallel search scaling.
- **[Patterns and Problems in Emerging Multi-Agent Systems](https://www.anthropic.com/research/multiagent-systems)** (2026) — Empirical analysis of failure modes, coordination bottlenecks, and safety boundaries in multi-agent deployments.
- **[Building a C Compiler with Parallel Claudes](https://www.anthropic.com/research/building-c-compiler)** (2026) — Case study on running parallel autonomous coding agents against a shared test oracle to build real systems software.
- **[Claude Code Best Practices](https://code.claude.com/docs/en/best-practices)** — Concrete patterns for verification loops, `CLAUDE.md`/`AGENTS.md` hygiene, subagents, and session scoping.

### OpenAI, Cognition, Cursor, Stripe & Independent Systems Engineers
- **[Unrolling the Codex Agent Loop (OpenAI)](https://openai.com/index/unrolling-the-codex-agent-loop/)** — Walkthrough of the exact prompt assembly, tool execution, compaction, and loop mechanics powering Codex.
- **[Harness Engineering: Leveraging Codex in an Agent-First World (OpenAI)](https://openai.com/index/harness-engineering/)** — How engineering teams structure repos, linters, observability, and feedback loops so coding agents operate autonomously at scale.
- **[Harness Engineering for Self-Improvement (Lilian Weng, Jul 2026)](https://lilianweng.github.io/posts/2026-07-04-harness/)** — Rigorous survey of agent harnesses, environment design, memory, and closed-loop self-improvement.
- **[A Visual Guide to Agent Harnesses (Maarten Grootendorst, Nov 2026)](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses)** — Clear visual mental model of every component surrounding the LLM inside a modern agent harness.
- **[Agent Harnesses Need Their eBPF (UT InfraAI, Dec 2026)](https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/)** — Systems argument for safe, programmable, kernel-style observability and policy hooks inside agent runtimes.
- **[Don't Build Multi-Agents (Cognition)](https://cognition.com/blog/dont-build-multi-agents)** — Essential architectural warning on why splitting context blindly across subagents causes subtle contradictions—and when single-threaded context wins.
- **[What We Learned Building Cloud Agents (Cognition)](https://cognition.com/blog/what-we-learned-building-cloud-agents)** — Engineering lessons from running asynchronous cloud coding agents at scale.
- **[Long-Running Agents (Cursor)](https://cursor.com/blog/long-running-agents)** & **[Scaling Agents (Cursor)](https://cursor.com/blog/scaling-agents)** — Lessons on planning, context management, and throughput when scaling autonomous coding agents.
- **[Minions: Stripe's One-Shot, End-to-End Coding Agents (Stripe)](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents)** — How Stripe orchestrates unattended coding agents in isolated devboxes gated by deterministic linters and CI checks.
- **[Components of a Coding Agent (Sebastian Raschka, Apr 2026)](https://magazine.sebastianraschka.com/p/components-of-a-coding-agent)** — Clean anatomical breakdown of every moving part inside modern coding agents.
- **[Improving Deep Agents with Harness Engineering (LangChain)](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)** — Empirical ablations showing how harness interventions move benchmark performance without changing model weights.
- **[How and When to Build Multi-Agent Systems (LangChain)](https://www.langchain.com/blog/how-and-when-to-build-multi-agent-systems)** & **[Benchmarking Multi-Agent Architectures](https://www.langchain.com/blog/benchmarking-multi-agent-architectures)** — Practical decision framework comparing supervisor, swarm, and single-agent topologies.
- **[Agents (Chip Huyen, 2025)](https://huyenchip.com/2025/01/07/agents.html)** & **[Common Pitfalls When Building Generative AI Applications](https://huyenchip.com/2025/01/16/ai-engineering-pitfalls.html)** — Crisp systems foundation on planning, tool selection, and production failure modes.
- **[Multi-Agentic Software Development Is a Distributed Systems Problem (Kiran, Apr 2026)](https://kirancodes.me/posts/log-distributed-llms.html)** — Frames concurrent coding agents through distributed-systems primitives: leases, conflicts, idempotency, and reconciliation.
- **[12-Factor Agents (`humanlayer/12-factor-agents`)](https://github.com/humanlayer/12-factor-agents)** — Concise architectural blueprint for building deterministic, debuggable, human-in-the-loop production agent applications.

---

## Context Engineering, Tool Design & MCP Deep Dives

- **[Effective Context Engineering for AI Agents (Anthropic)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)** — Definitive guide to managing context as a finite attention resource via compaction, structured note-taking, and just-in-time retrieval.
- **[Context Engineering for AI Agents: Lessons from Building Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)** — Must-read production playbook: append-only KV-cache preservation, logit-level tool masking, filesystem-as-memory, and keeping errors visible for self-correction.
- **[How Long Contexts Fail](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html)** · **[How to Fix Your Context](https://www.dbreunig.com/2025/06/26/how-to-fix-your-context.html)** · **[The State of Context Engineering (Oct 2026)](https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html)** — Drew Breunig's influential taxonomy of context poisoning, distraction, confusion, and clash.
- **[Context Engineering (Phil Schmid)](https://www.philschmid.de/context-engineering)** & **[Part 2](https://www.philschmid.de/context-engineering-part-2)** & **[Agent Harness 2026](https://www.philschmid.de/agent-harness-2026)** — Practical architectural patterns for dynamic context assembly and agent harnesses.
- **[Dynamic Context Discovery (Cursor)](https://cursor.com/blog/dynamic-context-discovery)** — How Cursor shifted from static prompt stuffing to file- and tool-driven dynamic context discovery.
- **[The Context Window Problem (Factory)](https://factory.com/news/context-window-problem)** — Engineering strategies for scaling coding agents cleanly past single-window limits.
- **[Context Engineering for Coding Agents (Martin Fowler)](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html)** — Software-engineering perspective on rules, skills, subagents, and context hygiene.
- **[Context Engineering for Agents (Lance Martin)](https://rlancemartin.github.io/2025/06/23/context_engineering/)** — Clear four-bucket framework: write, select, compress, and isolate context.
- **[Writing Effective Tools for AI Agents (Anthropic)](https://www.anthropic.com/research/writing-tools-for-agents)** & **[Introducing Advanced Tool Use](https://www.anthropic.com/research/advanced-tool-use)** — How to design high-signal, low-token tool interfaces and evaluate them with agents in the loop.
- **[Code Mode: The Better Way to Use MCP (Cloudflare)](https://blog.cloudflare.com/code-mode/)** & **[Code Execution with MCP (Anthropic)](https://www.anthropic.com/research/code-execution-with-mcp)** — Turning MCP tool catalogs into typed APIs executed inside sandboxes to cut token overhead by orders of magnitude.
- **[Zero-Touch OAuth for MCP (MCP Blog, Jun 2026)](https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/)** & **[MCP Apps (MCP Blog)](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/)** & **[New MCP Roadmap (Aug 2026)](https://blog.modelcontextprotocol.io/posts/mcp-roadmap/)** — Official protocol evolution for enterprise authentication and interactive UIs.
- **[The "Think" Tool for Complex Tool Use (Anthropic)](https://www.anthropic.com/research/claude-think-tool)** — Using dedicated scratchpad tool calls to stabilize multi-step policy adherence.

---

## Sandboxing, Durable Execution & Inference Engineering

- **[Firecracker vs. gVisor for AI Agent Sandboxes (E2B, Dec 2026)](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes)** — Deep systems comparison of microVMs vs. user-space kernels for isolating untrusted agent code.
- **[The Agent Harness Belongs Outside the Sandbox (Mendral, May 2026)](https://www.mendral.com/blog/agent-harness-belongs-outside-sandbox)** — Security boundary architecture explaining why control planes, credentials, and policy enforcement must stay outside the execution sandbox.
- **[Making Claude Code Safer with Sandboxing (Anthropic)](https://www.anthropic.com/research/claude-code-sandboxing)** & **[Agent Sandboxing (Cursor)](https://cursor.com/blog/agent-sandboxing)** — How production coding agents combine filesystem and network isolation to reduce approval fatigue without compromising security.
- **[Directory Snapshots: Resumable Project State for Sandboxes (Modal)](https://modal.com/blog/directory-snapshots-resumable-project-state-for-sandboxes)** — Fast snapshotting and instant resume patterns for stateful agent sandboxes.
- **[Making Every Harness Durable (Vercel)](https://vercel.com/blog/making-every-harness-durable)** — Turning ephemeral agent loops into replayable, crash-resilient durable workflows.
- **[How Vercel Agent Accesses Production Safely (Vercel)](https://vercel.com/blog/how-vercel-agent-accesses-production-safely)** — Practical least-privilege patterns for production debugging agents.
- **[Beyond Prefill-Decode: Scaling Multimodal LLMs with TEPD Disaggregation (Cloudflare, Dec 2026)](https://blog.cloudflare.com/tepd-disaggregation/)** & **[Open-Sourcing Infire (Cloudflare, Dec 2026)](https://blog.cloudflare.com/open-sourcing-infire/)** — Modern inference systems architecture for high-concurrency agent workloads.
- **[Inference Engineering for Software Engineers (The Pragmatic Engineer, Nov 2026)](https://newsletter.pragmaticengineer.com/p/inference-engineering-for-software-engineers)** — Accessible production guide to KV caches, continuous batching, TTFT/ITL tradeoffs, and serving bottlenecks.

---

## Evaluation, Reliability & Observability Articles

- **[AI Evals: Everything You Need to Know (Hamel Husain, Sep 2026)](https://hamel.dev/blog/posts/evals-faq/)** — Comprehensive, battle-tested FAQ covering error analysis, LLM-as-judge calibration, synthetic data, and CI gating.
- **[How To Use Decision Models for Evals (Hamel Husain, Oct 2026)](https://hamel.dev/blog/posts/decision-model-evals/)** & **[Lies, Damned Lies, and AI Benchmarks (Dec 2026)](https://hamel.dev/blog/posts/benchmarks/)** — How to separate useful product evals from noisy public leaderboards.
- **[Selecting The Right AI Evals Tool (Hamel Husain)](https://hamel.dev/blog/posts/eval-tools/)** & **["It's Hard to Eval" Is a Product Smell (Jun 2026)](https://hamel.dev/blog/posts/eval-smell/)** — Practical rubric for tooling selection and designing evaluable agent behaviors.
- **[Demystifying Evals for AI Agents (Anthropic)](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)** — How Anthropic evaluates multi-turn agents across coding, research, and computer use with pass@k, pass^k, and grader hierarchies.
- **[Lessons from 12 Evals: Where They Break and What to Measure Instead (Eugene Yan, Nov 2026)](https://eugeneyan.com/writing/public-evals)** & **[Product Evals in Three Simple Steps](https://eugeneyan.com/writing/product-evals)** — Empirical postmortem on real-world eval failure modes and lightweight product-eval pipelines.
- **[Agent Evals (Vercel)](https://vercel.com/blog/agent-evals)** — Practical methodology for grading tool-using coding agents end-to-end.
- **[Evaluating Coding Agents (Cognition)](https://cognition.com/blog/evaluating-coding-agents)** — Why repository-level real-task evals beat toy algorithmic prompts.

---

## Key Benchmarks & Technical Papers

- **[SWE-bench](https://www.swebench.com/)** — Real-world GitHub issue resolution benchmark suite (Verified, Multimodal, Live).
- **[Terminal-Bench](https://www.tbench.ai/)** — Sandboxed terminal and systems engineering tasks executed inside Harbor containers.
- **[OSWorld](https://osworld-v1.xlang.ai/)** — Multimodal computer-use benchmark evaluating agents across real Ubuntu/macOS/Windows desktop apps.
- **[WebArena](https://webarena.dev/)** — Realistic self-hosted web environment benchmark for autonomous browser agents.
- **[SkillsBench (arXiv:2602.12670, Feb 2026)](https://arxiv.org/abs/2602.12670)** — Cross-domain evaluation measuring when Agent Skills meaningfully lift agent task performance.
- **[Evaluating AGENTS.md (arXiv:2602.11988, Feb 2026)](https://arxiv.org/abs/2602.11988)** — Controlled benchmark measuring the impact of `AGENTS.md` repository instructions on coding agents.
- **[Is grep All You Need? How Agent Harnesses Reshape Agentic Search (arXiv:2605.15184, May 2026)](https://arxiv.org/abs/2605.15184)** — Empirical comparison of lexical shell search (`ripgrep`/CLI tools) vs. semantic indexing inside agent harnesses.

---

## Best Hands-On Courses, Cookbooks & Build-From-Scratch Guides

### Build-From-Scratch Guides
- **[How to Build an Agent (Thorsten Ball / Amp)](https://ampcode.com/notes/how-to-build-an-agent)** — The clearest hands-on walkthrough showing how a complete coding agent emerges from a simple tool loop.
- **[A Practical Guide to Building Agents (OpenAI PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)** — Concise production architecture manual covering single-agent loops, guardrails, and orchestration.
- **[AI Engineer Notebooks (`calmrocks/ai-engineer-notebooks`)](https://github.com/calmrocks/ai-engineer-notebooks)** — Free, framework-free hands-on notebooks for building agents, RAG, and evals from first principles.

### Structured Courses & Official Cookbooks
- **[Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction)** · [Repo](https://github.com/huggingface/agents-course) — Free, hands-on, end-to-end engineering course covering agent loops, tool use, frameworks, and evaluation.
- **[DeepLearning.AI: MCP — Build Rich-Context AI Apps with Anthropic](https://www.deeplearning.ai/courses/mcp-build-rich-context-ai-apps-with-anthropic)** — Practical course building real MCP servers, clients, and production integrations.
- **[DeepLearning.AI: Agent Skills with Anthropic](https://www.deeplearning.ai/courses/agent-skills-with-anthropic)** — Hands-on guide to designing, structuring, and evaluating reusable `SKILL.md` capabilities.
- **[Anthropic Courses (Skilljar)](https://anthropic.skilljar.com/)** — Official self-paced courses on Claude Code, MCP, tool use, and agent engineering.
- **[Claude Cookbooks (`anthropics/claude-cookbooks`)](https://github.com/anthropics/claude-cookbooks)** — Production-grade notebooks for agentic workflows, tool use, evaluation, and context patterns.
- **[OpenAI Cookbook (`openai/openai-cookbook`)](https://github.com/openai/openai-cookbook)** · [Web](https://developers.openai.com/cookbook) & **[OpenAI Agents Guide](https://developers.openai.com/api/docs/guides/agents)** — Official recipes covering agent loops, tool execution, voice/realtime agents, and evals.
