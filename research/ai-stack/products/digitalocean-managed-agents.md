---
title: DigitalOcean Managed Agents (Harness Runtime + Action Gateway)
layer: L6
also_layers: [L5]
role: managed-platform
operated_by: provider-managed
license: proprietary
maturity: preview (public preview since 2026-09-21; docs "Last verified 23 Nov 2026")
vendor: DigitalOcean
l6_test: met
---
# DigitalOcean Managed Agents (Harness Runtime + Action Gateway)

DigitalOcean Managed Agents is a DigitalOcean-operated service, in public preview as of December 2026, made of two
parts: **Harness Runtime**, which runs an agent harness (Claude Code, Codex, OpenCode, Hermes, a LangGraph or CrewAI
application, OpenHands, or your own container) inside a hardware-isolated microVM sandbox with a managed session
lifecycle, and **Action Gateway**, a managed MCP endpoint that gives agents governed access to tools and connectors.
It is not a model API (inference is billed separately, through DigitalOcean Serverless Inference or third-party
models) and not a plain Droplet (you get a session of an agent, not a machine). Harness Runtime can also be used
with `harness: none` as a bare code sandbox, which is the L5 side of the product.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md); Action Gateway and bare sandboxes
  also on [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: microVM sandboxes ([L13](../layers/l13-driver-os-container.md)), DigitalOcean infrastructure
- Deploys onto it: [Claude Code](claude-code.md), [OpenAI Codex](openai-codex.md),
  [OpenCode](opencode.md), [LangGraph](langgraph.md),
  [CrewAI](crewai.md) apps
- Speaks: [MCP](mcp.md)
- Alternatives (same layer): [Claude Managed Agents](claude-managed-agents.md),
  [Amazon Bedrock AgentCore](bedrock-agentcore.md),
  [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md)

## L6 test
| test | verdict (met / not met / unresolved) | evidence (quote or paraphrase) | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | Harness Runtime "provides managed, hardware-isolated microVM sandboxes ... to run agents"; adapters run Codex, Claude Code, OpenCode, Hermes, LangGraph, CrewAI, OpenHands or a custom image | https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/concepts/agent-adapters/ (2026-12-08) |
| T2 agent lifecycle as service resource | met | an environment is "a reusable configuration object" (YAML spec: adapter, sandbox, credentials, egress, tools); sessions can be started, attached, listed, shown, paused, resumed, removed, checkpointed and forked | https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/features/ (2026-12-08) |
| T3 agent-ops facility beyond inference | met | durable sessions with conversation history, permission policies (allow / require approval / deny), scoped secrets, egress allowlist, Action Gateway tool access with credential isolation | https://docs.digitalocean.com/products/managed-agents/ (2026-12-08) |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | YAML environment spec choosing an adapter (`codex`, `claude-code`, `opencode`, `hermes`, `langgraph`, `crewai`, `openhands`, `codex-agentapi`, `custom`, `none`) | VERIFIED | https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/concepts/agent-adapters/ (2026-12-08) |
| Session isolation | hardware-isolated microVM per session; the launch post names Firecracker | VERIFIED (microVM) / SECONDARY (Firecracker) | https://docs.digitalocean.com/products/managed-agents/ ; https://www.digitalocean.com/blog/managed-agents-public-preview (2026-12-08) |
| Session lifecycle | pause, resume, fork from checkpoint, idle suspend (default 15 min); 744 h active compute cap per session per month; up to 100 concurrent sessions per team by default | VERIFIED | https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/limits/ (2026-12-08) |
| Sandbox sizes | 1 vCPU/1 GB up to 16 vCPU/32 GB; default 2 vCPU/4 GB | VERIFIED | same limits page (2026-12-08) |
| Tool gateway / MCP | Action Gateway: one managed MCP endpoint, catalog with web search/fetch, browser automation, connectors (GitHub, HubSpot, Stripe, Snowflake), custom MCP servers, credentials kept out of model context; vendor states "36,000+ tools" | VERIFIED (features) / MARKETING (tool count) | https://docs.digitalocean.com/products/managed-agents/ (2026-12-08) |
| Pricing unit | Harness Runtime: per second of active compute (CPU consumed and memory allocated), plus storage; Action Gateway $0.10 per 1,000 tool invocations; optional Agent Droplets plans (Pro $50/mo, Team $200/mo) discount usage | VERIFIED | https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/ ; https://docs.digitalocean.com/products/managed-agents/llms.txt (2026-12-08) |
| Recent changes | 2026-11-24 agents can deploy apps to App Platform (preview); 2026-11-25/26 update secrets, model, permission policy, skills and custom MCP servers on a live session | VERIFIED | https://docs.digitalocean.com/products/managed-agents/ (2026-12-08) |

Memory: session-level (conversation history and workspace files preserved, persistent workspaces in preview); no
separate long-term memory service found (unknown). A2A: not found in the docs read (unknown). Observability: session
logs and event stream; Action Gateway "Insights" (detail unknown).

## Limits and gotchas
- Public preview: the preview terms state there is no SLA and that APIs, endpoints, doctl support and SDKs may change
  without notice; do not submit PHI or PCI data (https://www.digitalocean.com/legal/mars-preview-terms, SECONDARY via
  search summary, 2026-12-08).
- Several features (persistent workspaces, live session updates) are enabled per team on request.
- The agent is a harness you choose, not an agent definition DigitalOcean defines; the "agent resource" is the
  environment plus its sessions.
- Third-party model usage (Claude, GPT) is billed at standard rates and not discounted by Agent Droplets.

## Run it locally?
No. It is a DigitalOcean cloud service driven by `doctl harness-runtime`, PyDo/DoTs SDKs or the control panel. The
harnesses it runs (Claude Code, Codex, LangGraph apps) can of course be run locally without it.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/ ("Last verified 4 Dec 2026"; public preview). Also https://docs.digitalocean.com/products/managed-agents/action-gateway/details/pricing/ ("Last verified 1 Dec 2026") and https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/ (Inference pricing, "Last verified 2 Dec 2026"). USD; no per-region price differences stated. https://www.digitalocean.com/pricing was fetched but has no Managed Agents entry (only one text match for the product names, not a price).
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Harness Runtime CPU ("Actual CPU consumed") | agent runtime: CPU the sandbox actually uses | $0.044 per vCPU-hour | per second of active compute; "When an agent is waiting and consuming no CPU, its CPU charge falls to zero" | VERIFIED: "Each session is billed per second of active compute based on actual CPU consumption and memory allocated over time for the sandbox utilized for the session." | harness-runtime pricing page |
| Harness Runtime memory | RAM allocated to the sandbox | $0.0095 per GB-hour | "Actual memory allocated over time" (not consumption) | VERIFIED | same |
| Session storage (volumes) | disk held by the session | $0.05 per GiB-month | "Actual capacity held over time" | VERIFIED | same |
| Snapshots and checkpoints | saved sandbox state | $0.05 per GiB-month | per stored GiB | VERIFIED: "Retained checkpoints continue to accrue storage charges while a session is paused, including when all your balances are empty." | same |
| Custom sandbox templates (BYOT) | stored container images | $0.05 per GiB-month of image size | per GiB-month | VERIFIED | same |
| Public internet egress | outbound traffic from the sandbox | $0.01 per GiB | per GiB | VERIFIED | same |
| Persistent workspaces | persistent disk | free during preview: "Pricing will be published before they become generally available" | n/a | VERIFIED | same |
| Action Gateway tool invocation | each standard SaaS/MCP tool call, including cached results | $0.10 per 1,000 tool calls = $0.0001 per call | per call; "Tool search (action_search)" included | VERIFIED: "Action Gateway charges $0.10 per 1,000 standard SaaS or MCP tool invocations." | action-gateway pricing page |
| Exa web search / web fetch via gateway | paid search / page fetch tool | search $10.10 per 1,000 calls ($10.00 + $0.10 gateway); fetch $3.10 per 1,000 ($3.00 + $0.10) | per call; requires prepaid balance | VERIFIED | same |
| Code execution (action_code) | sandbox code run | "Separate compute and memory charges; see sandbox pricing" (rows above) | per second | VERIFIED | same |
| Sandbox shapes at full allocation | one hour at 100% CPU | XSmall 1 vCPU/1 GB $0.0535/hr; Small 2/2 $0.107; Medium (default) 2/4 $0.126; Large 4/8 $0.252; XLarge 16/32 $1.008 | per hour at full use | VERIFIED | harness-runtime pricing page |
| Model tokens, third-party via Serverless Inference (same DigitalOcean invoice) | LLM inference | Claude Sonnet 5.5: $2.00 input / $10.00 output / $2.50 cache write (5 min) / $4.00 cache write (1 h) / $0.20 cache read per 1M tokens | per token | VERIFIED: "Claude Sonnet 5.5 ... Standard All prompts $2.00 $10.00 $2.50 $4.00 $0.20" | https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/ |
| Model tokens, DigitalOcean-hosted (e.g. Kimi K3, GLM-5.3) | LLM inference | rates on the Inference page, not extracted here | per token | UNVERIFIED (not read) | same |
| Agent Droplets plan | monthly prepaid discount on usage | Pro $50/month, 15% discount, covers $58.82 of standard-rate usage; Team $200/month, 20%, covers $250.00 | monthly, auto-renews | VERIFIED | harness-runtime pricing page |

**Modifiers:** Agent Droplets discount CPU, memory, session storage, DigitalOcean-hosted inference, Action Gateway tools, snapshot/checkpoint/template storage and egress; "Third-party models, such as Anthropic Claude and OpenAI GPT" are not discounted. Fast Mode on Claude models costs 2× (e.g. Fable 5.2 $16/$80). No batch, region or spot rates found. Cached tool results cost only the $0.10/1,000 gateway fee.
**Free tier and credits:** "$5 promotional credit" for new customers (shown in the page's cost examples; expiry not stated). Persistent workspaces free during preview.
**Tier gates:** no feature gating by plan found; plans only change price. Persistent workspaces and live session updates are enabled per team on request (see Limits). Preview terms: no SLA.
**Limits that act like prices:** "There is no per-session or per-product spend limit for Harness Runtime." Up to 100 concurrent sessions per team by default and 744 active compute hours per session per month (Limits page). Agent Droplets are "subject to fair use". Prepaid-only tools stop when balances hit zero: "When all your balances are empty, the gateway blocks calls to those tools until you add funds."
**Idle / hidden costs:** CPU is free while waiting ("its CPU charge falls to zero") but memory is "actual memory allocated over time", so a running idle session still bills memory ($0.0095 per GB-hour); "Pausing a session stops compute charges while preserving the sandbox's files and conversation history". Idle suspend default 15 minutes (Capabilities). Checkpoints and volumes bill while paused. Warning on the page: "A looping or compromised agent using tools that require prepayment can drain your balances quickly." Egress $0.01 per GiB. Inference is on the same invoice at the Serverless Inference rates.
**Scenarios (CALCULATED; sandbox 1 vCPU + 2 GB = $0.044 + 2 × $0.0095 = $0.063/hr at full CPU; Claude Sonnet 5.5 $2.00 in / $10.00 out / $0.20 cache read per 1M):**
- S1: wall-clock (CPU 100% for 10 min): 10/60 × $0.063 = $0.0105. Active-only (CPU 20% = 2 min, memory all 10 min): 2/60 × $0.044 + 10/60 × 2 × $0.0095 = $0.00147 + $0.00317 = $0.00463. Tool calls 20 × $0.0001 = $0.002. Tokens 0.06 × $2.00 + 0.008 × $10.00 = $0.12 + $0.08 = $0.20. Total: $0.2125 (wall-clock) or $0.2066 (active-only).
- S2: tokens 0.5 × $2.00 + 0.5 × $0.20 + 0.1 × $10.00 = $1.00 + $0.10 + $1.00 = $2.10. No document-retrieval meter on these pages (Exa search is web search at $10.10 per 1,000 calls). Total $2.10 + sandbox.
- S3: 1,000 session-hours. Wall-clock: 1,000 × $0.063 = $63.00. Active-only: CPU 0.2 × 1,000 × $0.044 = $8.80 + memory 1,000 × 2 × $0.0095 = $19.00 = $27.80. Tool calls 120,000 × $0.10/1,000 = $12.00. Tokens 360 × $2.00 + 48 × $10.00 = $720 + $480 = $1,200. Total $1,275.00 (wall-clock) or $1,239.80 (active-only) per month. Sessions are not billed while paused; an always-on, never-paused sandbox for 720 h would instead be 720 × $0.063 = $45.36 at full CPU.
- S4: seats n/a (no per-seat price). 20M in + 2M out: 20 × $2.00 + 2 × $10.00 = $60.00. Plus S3: $1,335.00 (wall-clock) or $1,299.80 (active-only). Agent Droplets would not help much: only the eligible part (sandbox + tools, $75 standard) is discounted and Claude tokens are not; Team plan saves 20% × $75 = $15 but costs $200 (Pro: $50 plan fee, 15% × $58.82 covered = $8.82 saved).
**Price history (last 12 months):** product in public preview since 2026-09-21 (per this page's Capabilities), so no price exists before that date. The earliest Wayback snapshot of this pricing page is http://web.archive.org/web/20261012223957/https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/ (2026-10-12); its text could not be fetched (Wayback host refused the connection), so no comparison. Not a "no change" claim.

## Sources
- https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/ (VERIFIED 2026-12-08, "Last verified 4 Dec 2026")
- https://docs.digitalocean.com/products/managed-agents/action-gateway/details/pricing/ (VERIFIED 2026-12-08, "Last verified 1 Dec 2026")
- https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/ (VERIFIED 2026-12-08, Inference pricing)
- https://www.digitalocean.com/pricing (fetched 2026-12-08; no Managed Agents prices on it)
- http://web.archive.org/web/20261012223957/https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/ (snapshot exists; unread)
- https://docs.digitalocean.com/products/managed-agents/ (2026-12-08)
- https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/features/ (2026-12-08)
- https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/concepts/agent-adapters/ (2026-12-08)
- https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/ (2026-12-08)
- https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/limits/ (2026-12-08)
- https://www.digitalocean.com/blog/managed-agents-public-preview (2026-12-08)
