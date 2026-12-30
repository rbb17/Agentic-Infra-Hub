# Agentic Infrastructure Stack

[← Back to Agentic Infra Hub](../README.md)

A curated map of the production open-source and developer-platform stack powering modern AI agents across **8 core infrastructure layers**. Initial catalog audited in December 2026 to omit archived repositories; PRs should continue checking active maintenance.

---

## Contents

1. [Protocols & Interoperability](#1-protocols--interoperability)
2. [Sandboxes, MicroVMs & Browser Execution](#2-sandboxes-microvms--browser-execution)
3. [Agent Harnesses, Coding Agents & Orchestration SDKs](#3-agent-harnesses-coding-agents--orchestration-sdks)
4. [Durable Execution & Long-Running Workflows](#4-durable-execution--long-running-workflows)
5. [Observability, Tracing & Evaluation Infra](#5-observability-tracing--evaluation-infra)
6. [Memory, State & Context Infrastructure](#6-memory-state--context-infrastructure)
7. [LLM Gateways, Routing & Inference Serving](#7-llm-gateways-routing--inference-serving)
8. [Agent Security, Vaults & Guardrails](#8-agent-security-vaults--guardrails)

---

## 1. Protocols & Interoperability

### Model Context Protocol (MCP)
- **[MCP Docs & Intro (`modelcontextprotocol.io`)](https://modelcontextprotocol.io)** · [Spec Repo](https://github.com/modelcontextprotocol/modelcontextprotocol) — The open standard connecting AI agents to external tools, data sources, and prompts.
- **[MCP Reference Servers (`modelcontextprotocol/servers`)](https://github.com/modelcontextprotocol/servers)** — Official reference implementations and community server index.
- **[MCP Registry (`modelcontextprotocol/registry`)](https://github.com/modelcontextprotocol/registry)** — Community-driven registry service for discovering and verifying MCP servers.
- **[MCP Apps (`modelcontextprotocol/ext-apps`)](https://github.com/modelcontextprotocol/ext-apps)** — Official extension spec & SDK for interactive UIs served by MCP servers directly inside agent clients.
- **[FastMCP (`PrefectHQ/fastmcp`)](https://github.com/PrefectHQ/fastmcp)** — The fastest, most ergonomic Pythonic framework for building production MCP servers and clients.
- **[Official Python SDK (`modelcontextprotocol/python-sdk`)](https://github.com/modelcontextprotocol/python-sdk)** & **[TypeScript SDK (`modelcontextprotocol/typescript-sdk`)](https://github.com/modelcontextprotocol/typescript-sdk)** — First-party protocol SDKs.
- **[Awesome MCP Servers (`punkpeye/awesome-mcp-servers`)](https://github.com/punkpeye/awesome-mcp-servers)** — Largest curated catalog of MCP server integrations.

### Multi-Agent, Frontend & Editor Protocols
- **[Agent2Agent / A2A (`a2aproject/A2A`)](https://github.com/a2aproject/A2A)** · [Spec Site](https://a2a-protocol.org/) — Open protocol enabling discovery, task delegation, and interoperability between opaque agent systems.
- **[AG-UI (`ag-ui-protocol/ag-ui`)](https://github.com/ag-ui-protocol/ag-ui)** — Event-driven Agent-User Interaction protocol for streaming agent state, tool calls, and generative UI into frontend apps.
- **[Agent Client Protocol / ACP (`agentclientprotocol/agent-client-protocol`)](https://github.com/agentclientprotocol/agent-client-protocol)** · [Docs](https://agentclientprotocol.com/get-started/introduction) — Open standard connecting any code editor/IDE to any coding agent.

---

## 2. Sandboxes, MicroVMs & Browser Execution

Never run untrusted agent-generated shell commands or arbitrary code on a bare host. Modern agent infra treats ephemeral sandboxes as a first-class compute primitive.

### Code & OS Sandboxes
- **[E2B (`e2b-dev/E2B`)](https://github.com/e2b-dev/E2B)** · [Docs](https://docs.e2b.dev/) — Firecracker microVM sandboxes purpose-built for fast-booting isolated agent code execution and computer use.
- **[OpenSandbox (`opensandbox-group/OpenSandbox`)](https://github.com/opensandbox-group/OpenSandbox)** — Open-source, extensible sandbox runtime designed for high-density AI agent workloads.
- **[Modal Sandboxes](https://modal.com/blog/sandbox-launch)** · [SDK (`modal-labs/modal-client`)](https://github.com/modal-labs/modal-client) — Elastic container sandboxes with filesystem directory snapshots and GPU attachability for agentic compute.
- **[Cloudflare Sandboxes (`cloudflare/sandbox-sdk`)](https://github.com/cloudflare/sandbox-sdk)** · [Docs](https://developers.cloudflare.com/sandbox/) — Run isolated code environments globally on Cloudflare's edge network alongside Cloudflare Agents.
- **[Docker Sandboxes](https://www.docker.com/products/docker-sandboxes/)** — Disposable, isolated local and cloud sandbox environments for coding and terminal agents.
- **[Microsandbox (`superradcompany/microsandbox`)](https://github.com/superradcompany/microsandbox)** — Local-first and cloud microVMs for secure, fast agent execution.
- **[Vercel Sandbox (`vercel/sandbox`)](https://github.com/vercel/sandbox)** — Ephemeral compute primitive for safely executing untrusted or agent-generated code.
- **[just-bash (`vercel-labs/just-bash`)](https://github.com/vercel-labs/just-bash)** — Lightweight virtualized bash execution layer designed specifically for AI agents.
- **[Freestyle](https://www.freestyle.sh/)** — Dedicated sandboxed execution environments built for coding agents.

### Browser & Computer-Use Infrastructure
- **[Browser-Use (`browser-use/browser-use`)](https://github.com/browser-use/browser-use)** — High-reliability stealth browser infrastructure and control layer for web-navigating AI agents.
- **[Playwright MCP (`microsoft/playwright-mcp`)](https://github.com/microsoft/playwright-mcp)** — Official Microsoft MCP server exposing structured accessibility-tree browser automation to any MCP-compatible agent.
- **[Stagehand (`browserbase/stagehand`)](https://github.com/browserbase/stagehand)** · [Site](https://www.stagehand.dev/) — Hybrid code + natural-language browser automation SDK combining deterministic Playwright steps with resilient agentic actions.

---

## 3. Agent Harnesses, Coding Agents & Orchestration SDKs

### Production Agent Harnesses & Coding Agents
- **[OpenClaw (`openclaw/openclaw`)](https://github.com/openclaw/openclaw)** · [Docs](https://docs.openclaw.ai/) — Multi-channel autonomous agent gateway with sessions, subagents, skills, cron, memory, and sandboxed tool execution.
- **[OpenCode (`anomalyco/opencode`)](https://github.com/anomalyco/opencode)** — Open-source, provider-agnostic terminal coding agent with LSP integration and clean client/server architecture.
- **[Claude Code (`anthropics/claude-code`)](https://github.com/anthropics/claude-code)** · [Docs](https://code.claude.com/docs/en/overview) — Anthropic's terminal coding harness with skills, hooks, subagents, sandboxing, and MCP support.
- **[OpenAI Codex CLI (`openai/codex`)](https://github.com/openai/codex)** — OpenAI's open-source terminal coding agent with OS-level sandboxing and `AGENTS.md` support.
- **[Pi (`earendil-works/pi`)](https://github.com/earendil-works/pi)** — Minimalist, hackable AI agent toolkit: unified LLM API, clean agent loop, TUI, and coding agent CLI.
- **[Gemini CLI (`google-gemini/gemini-cli`)](https://github.com/google-gemini/gemini-cli)** — Open-source terminal coding and workflow agent powered by Gemini models with MCP and extensions.
- **[OpenHands (`OpenHands/OpenHands`)](https://github.com/OpenHands/OpenHands)** — Open-source platform for cloud and local software-engineering agents with sandboxed runtime.
- **[Goose (`aaif-goose/goose`)](https://github.com/aaif-goose/goose)** — Extensible open-source developer agent (now under the Agentic AI Foundation) supporting MCP and any LLM provider.
- **[Cline (`cline/cline`)](https://github.com/cline/cline)** — Autonomous coding agent available as an IDE extension, CLI, and programmable SDK.
- **[Continue (`continuedev/continue`)](https://github.com/continuedev/continue)** — Open-source modular coding agent and IDE automation toolkit.
- **[Aider (`Aider-AI/aider`)](https://github.com/Aider-AI/aider)** — Git-native terminal pair-programming agent with repo-map context architecture.
- **[LangChain DeepAgents (`langchain-ai/deepagents`)](https://github.com/langchain-ai/deepagents)** — Batteries-included agent harness with planning, filesystem memory, and subagent delegation.
- **[Open SWE (`langchain-ai/open-swe`)](https://github.com/langchain-ai/open-swe)** — Open-source asynchronous software-engineering agent built for issue-to-PR workflows.

### Agent SDKs, Frameworks & Structured Primitives
- **[Claude Agent SDK — Python](https://github.com/anthropics/claude-agent-sdk-python)** & **[TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript)** — Programmatic SDKs wrapping Claude Code's production agent loop, tool permissions, and subagents.
- **[OpenAI Agents SDK (`openai/openai-agents-python`)](https://github.com/openai/openai-agents-python)** — Lightweight, composable Python SDK for tool-calling agents, handoffs, guardrails, and tracing.
- **[LangGraph (`langchain-ai/langgraph`)](https://github.com/langchain-ai/langgraph)** — Stateful graph runtime for controllable, checkpointed, human-in-the-loop agent architectures.
- **[PydanticAI (`pydantic/pydantic-ai`)](https://github.com/pydantic/pydantic-ai)** · [Docs](https://ai.pydantic.dev/) — Type-safe, model-agnostic Python agent framework with dependency injection, structured outputs, and OpenTelemetry tracing.
- **[Vercel AI SDK (`vercel/ai`)](https://github.com/vercel/ai)** · [Docs](https://ai-sdk.dev/) — Standard TypeScript toolkit for tool loops, streaming UI, structured generation, and multi-provider routing.
- **[Google ADK (`google/adk-python`)](https://github.com/google/adk-python)** — Code-first Python toolkit for building, evaluating, and deploying multi-agent systems with A2A/MCP interoperability.
- **[Strands Harness SDK (`strands-agents/harness-sdk`)](https://github.com/strands-agents/harness-sdk)** — End-to-end model-agnostic agent harness SDK in Python and TypeScript.
- **[Cloudflare Agents (`cloudflare/agents`)](https://github.com/cloudflare/agents)** · [Docs](https://developers.cloudflare.com/agents/) — Stateful, WebSocket-native agents built directly on Cloudflare Durable Objects.
- **[Mastra (`mastra-ai/mastra`)](https://github.com/mastra-ai/mastra)** — Modern TypeScript agent framework covering workflows, memory, evals, and RAG.
- **[Agno (`agno-agi/agno`)](https://github.com/agno-agi/agno)** — Lightweight Python runtime for multi-agent teams with built-in memory and toolkits.
- **[CrewAI (`crewAIInc/crewAI`)](https://github.com/crewAIInc/crewAI)** — Role-based multi-agent workflow orchestration framework.
- **[Hugging Face smolagents (`huggingface/smolagents`)](https://github.com/huggingface/smolagents)** — Minimalist library pioneering code-as-action ("CodeAgent") loops.
- **[DSPy (`stanfordnlp/dspy`)](https://github.com/stanfordnlp/dspy)** — Declarative framework for compiling and optimizing prompts, tool policies, and multi-step pipelines programmatically.
- **[BAML (`BoundaryML/baml`)](https://github.com/BoundaryML/baml)** — Typed DSL for reliable structured outputs, schema-aligned parsing, and testable agent functions.
- **[Instructor (`567-labs/instructor`)](https://github.com/567-labs/instructor)** — Clean Pydantic-backed structured extraction and validation retries across LLM providers.

---

## 4. Durable Execution & Long-Running Workflows

Long-running agents fail mid-flight (rate limits, container restarts, human approval pauses lasting hours). Durable execution engines make agent loops crash-proof and resumable.

- **[Temporal (`temporalio/temporal`)](https://github.com/temporalio/temporal)** · [Docs](https://docs.temporal.io/) — Industry-standard durable execution engine for multi-hour/multi-day agent workflows with retries, signals, and deterministic replay.
- **[Restate (`restatedev/restate`)](https://github.com/restatedev/restate)** · [Site](https://restate.dev/) — Lightweight durable execution runtime with virtual objects, journaling, and low-latency state for agents and distributed backends.
- **[Vercel Workflow SDK (`vercel/workflow`)](https://github.com/vercel/workflow)** — TypeScript durable workflow runtime for resumable, observable AI agents.
- **[Inngest (`inngest/inngest`)](https://github.com/inngest/inngest)** — Event-driven durable step functions for serverless and edge agent queues with rate limiting and sleep/wait primitives.
- **[DBOS (`dbos-inc/dbos-transact-py`)](https://github.com/dbos-inc/dbos-transact-py)** — Lightweight Postgres-backed durable workflows without standing up a separate orchestration cluster.
- **[Rivet (`rivet-dev/rivet`)](https://github.com/rivet-dev/rivet)** — Stateful actor and orchestration layer for scaling long-lived agent instances.

---

## 5. Observability, Tracing & Evaluation Infra

- **[Langfuse (`langfuse/langfuse`)](https://github.com/langfuse/langfuse)** — Open-source AI engineering platform built on OpenTelemetry: nested agent traces, prompt/skill versioning, datasets, and evals.
- **[Arize Phoenix (`Arize-ai/phoenix`)](https://github.com/Arize-ai/phoenix)** — Open-source OpenTelemetry tracing, trajectory debugging, and evaluation workbench for LLM and agent pipelines.
- **[Promptfoo (`promptfoo/promptfoo`)](https://github.com/promptfoo/promptfoo)** — Declarative CLI and CI/CD test harness for agent regression testing, model comparisons, and automated red-teaming.
- **[Inspect AI (`UKGovernmentBEIS/inspect_ai`)](https://github.com/UKGovernmentBEIS/inspect_ai)** — Rigorous open-source Python evaluation framework with sandboxed tool environments and solver/scorer abstractions.
- **[Harbor (`harbor-framework/harbor`)](https://github.com/harbor-framework/harbor)** · [Site](https://www.harborframework.com/) — Containerized framework for evaluating and improving agents across real environments (home of Terminal-Bench).
- **[Terminal-Bench (`harbor-framework/terminal-bench`)](https://github.com/harbor-framework/terminal-bench)** · [Leaderboard](https://www.tbench.ai/) — Frontier benchmark measuring real end-to-end terminal and systems engineering agent competence.
- **[SWE-bench (`SWE-bench/SWE-bench`)](https://github.com/SWE-bench/SWE-bench)** · [Leaderboard](https://www.swebench.com/) — Benchmark suite for evaluating software-engineering agents on real GitHub issues.
- **[Braintrust AutoEvals (`braintrustdata/autoevals`)](https://github.com/braintrustdata/autoevals)** — Fast, composable evaluation scorers for production LLM/agent pipelines.
- **[DeepEval (`confident-ai/deepeval`)](https://github.com/confident-ai/deepeval)** — Pytest-style unit-testing and evaluation framework for agents and RAG systems.
- **[OpenTelemetry GenAI Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)** — Vendor-neutral telemetry schema for instrumenting agent spans, tool calls, token usage, and model latency.

---

## 6. Memory, State & Context Infrastructure

- **[Mem0 (`mem0ai/mem0`)](https://github.com/mem0ai/mem0)** — Drop-in persistent memory layer extracting, consolidating, and retrieving user/session/agent memory across runs.
- **[Letta (`letta-ai/letta`)](https://github.com/letta-ai/letta)** — Stateful agent platform (evolved from MemGPT) with self-editing tiered memory and long-horizon learning.
- **[Graphiti (`getzep/graphiti`)](https://github.com/getzep/graphiti)** — Temporally-aware real-time knowledge graph memory engine for agents that must track changing facts over time.
- **[Cognee (`topoteretes/cognee`)](https://github.com/topoteretes/cognee)** — Graph + vector memory pipeline turning unstructured documents and interactions into queryable agent memory.
- **[Context7 (`upstash/context7`)](https://github.com/upstash/context7)** — Live, version-accurate library documentation injection (via MCP/API) so coding agents stop hallucinating outdated APIs.
- **[Repomix (`yamadashy/repomix`)](https://github.com/yamadashy/repomix)** — Packs codebases into clean, token-counted, AI-friendly context bundles with ignore rules and compression.

---

## 7. LLM Gateways, Routing & Inference Serving

Agent loops generate long, multi-turn prefix-heavy traffic with bursty tool calls—making prefix/KV caching, low-overhead gateways, and disaggregated serving critical.

### High-Throughput Serving & KV-Cache Infrastructure
- **[vLLM (`vllm-project/vllm`)](https://github.com/vllm-project/vllm)** — High-throughput LLM serving engine with PagedAttention, automatic prefix caching, and OpenAI-compatible tool-calling APIs.
- **[SGLang (`sgl-project/sglang`)](https://github.com/sgl-project/sglang)** — High-performance serving runtime featuring RadixAttention for aggressive multi-turn KV-cache reuse and constrained structured decoding.
- **[LMCache (`LMCache/LMCache`)](https://github.com/LMCache/LMCache)** — Distributed KV-cache storage and reuse layer dramatically lowering TTFT for long-context and multi-turn agent workloads.
- **[NVIDIA Dynamo (`ai-dynamo/dynamo`)](https://github.com/ai-dynamo/dynamo)** — Datacenter-scale distributed inference framework with prefill-decode disaggregation and KV-aware routing.

### AI & Agent Gateways
- **[LiteLLM (`BerriAI/litellm`)](https://github.com/BerriAI/litellm)** — Unified OpenAI-compatible proxy and SDK across 100+ providers with virtual keys, budgets, fallbacks, and guardrails.
- **[Bifrost (`maximhq/bifrost`)](https://github.com/maximhq/bifrost)** — Ultra-low-latency (<200µs overhead) open-source LLM, MCP, and agent gateway featuring failover, semantic caching, budgets, and MCP Code Mode.
- **[Portkey Gateway (`Portkey-AI/gateway`)](https://github.com/Portkey-AI/gateway)** — Fast open-source AI gateway with routing, retries, fallbacks, and pluggable guardrails.
- **[Helicone (`Helicone/helicone`)](https://github.com/Helicone/helicone)** — Open-source proxy gateway and observability layer for logging, caching, and cost-tracking agent traffic.

---

## 8. Agent Security, Vaults & Guardrails

- **[Infisical Agent Vault (`Infisical/agent-vault`)](https://github.com/Infisical/agent-vault)** — Open-source credential proxy and secrets vault that injects credentials at the network boundary so raw API keys never enter an agent's context or sandbox.
- **[Snyk Agent Scan (`snyk/agent-scan`)](https://github.com/snyk/agent-scan)** — Automated security scanner detecting prompt injection, tool poisoning, and supply-chain threats in MCP servers and Agent Skills.
- **[NVIDIA NeMo Guardrails (`NVIDIA-NeMo/Guardrails`)](https://github.com/NVIDIA-NeMo/Guardrails)** — Programmable input/output/tool-call safety rails and policy enforcement for production agentic systems.
