---
title: Flowise
layer: L3
also_layers: []
role: sdk-framework
operated_by: hybrid
license: open-source (Apache-2.0)
maturity: GA
vendor: Workday (acquired FlowiseAI)
---
# Flowise
Flowise is a low-code, open-source builder for AI agents and LLM workflows with a drag-and-drop UI, a Node.js server and an API for the flows you build. It is self-hosted from the repo, or used on Flowise Cloud (plain text). Workday announced its acquisition of Flowise on 2025-08-14; the repo and the product name continue.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: Node.js / Docker; model providers at [L7](../layers/l7-model-api-gateway.md)
- Deploys to: self-hosted (README lists many one-click hosts) or Flowise Cloud
- Speaks: [MCP](mcp.md) (client, via MCP tool nodes)
- Alternatives (same layer): [Langflow](langflow.md), [Dify](dify.md), [n8n](n8n.md)

operated_by is `hybrid`: self-host or vendor cloud.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| How you build | Visual, low-code builder (README, Workday release). | VERIFIED | https://github.com/FlowiseAI/Flowise (2026-12-08) |
| Licence | Apache-2.0 for source in the repo, per README. | VERIFIED | https://github.com/FlowiseAI/Flowise (2026-12-08) |
| Owner | Workday "today announced it has acquired Flowise, a low-code platform that makes it easy to build AI agents" (press release dated 2025-08-14, read by the area lead). A dev.to post gives 2026, which contradicts the press release. | VERIFIED | https://newsroom.workday.com/2025-08-14-Workday-Acquires-Flowise,-Bringing-Powerful-AI-Agent-Builder-Capabilities-to-the-Workday-Platform (via web search, 2026-12-08) |
| MCP / A2A | MCP client: the repo's tool nodes include `CustomMCP`, `CustomMcpServerTool` and prebuilt MCP tool nodes (Brave Search, GitHub, PostgreSQL, Slack, Supergateway and others) under `packages/components/nodes/tools/MCP`. A2A: unknown. | VERIFIED (MCP, repo listing read by area lead); UNVERIFIED (A2A) | https://github.com/FlowiseAI/Flowise/tree/main/packages/components/nodes/tools/MCP (2026-12-08) |
| Model-agnostic, state, multi-agent | Not read in this pass — unknown. | UNVERIFIED | — |
| Latest release | Newest entry in the releases feed: `flowise-ui@3.1.4`, 2026-07-29. A later release may exist under another tag. | VERIFIED | https://github.com/FlowiseAI/Flowise/releases.atom (2026-12-08) |

## Limits and gotchas
- Thin page: only README, release feed, the MCP node directory and acquisition news were read; A2A and providers unknown. The README shows an "Agentflow" canvas (multi-agent flows), details not read.
- Release feed's newest entry is about four months old as of 2026-12-08; check activity before adopting.
- Post-acquisition roadmap (Workday integration vs standalone) is not documented in sources read.

## Run it locally?
Yes, per the README (Node.js or Docker); exact commands not re-verified here.

## Pricing
Checked 2026-12-08 · pricing page: https://flowiseai.com/ (Pricing section; https://flowiseai.com/pricing redirects to the cloud sign-in page)
Software: free and open source (Apache-2.0). **Vendor is winding down**: https://flowiseai.com/sunset says "We're sunsetting Flowise." and "we've decided to wind down our operations for Flowise"; dates: Aug 10, 2026 "Announcement & Code Freeze", Aug 31, 2026 repository archival ("npm packages and Docker images will be marked deprecated"), then "End of Life (EOL)". The page does not say when Flowise Cloud is switched off or whether it is still sold, yet the homepage still shows plan prices. Treat the hosted plans as UNCERTAIN availability. Model tokens are billed at L7.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Predictions / month | one call to a flow's prediction API (`/api/v1/prediction/:id`), i.e. one chat/agent invocation | Free "$0 /month", "100 Predictions / month"; Starter "$35 /month", "10,000 Predictions / month"; Pro "$65 /month", "50,000 Predictions / month" | monthly allowance; overage rate not shown | VERIFIED | https://flowiseai.com/ (2026-12-08) |
| Storage | uploaded files / vector data hosted by Flowise | Free "5MB Storage"; Starter "1GB Storage"; Pro "10GB Storage" | per plan | VERIFIED | same |
| Users | seats | Pro: "5 Users", "+ $15/user/month" | per user | VERIFIED | same |
| Flows & assistants | number of flows | Free "2 Flows & Assistants"; Starter/Pro "Unlimited" | cap | VERIFIED | same |

**Modifiers:** Starter shows "Get Started - First Month Free". No batch/cache modifiers (not a model billing product). Annual discount: not shown.
**Free tier and credits:** Free plan: 2 flows, 100 predictions/month, 5MB; Starter first month free.
**Tier gates:** "Unlimited Workspaces", "Admin Roles & Permissions", "Priority Support" are Pro; Free has "Community Support". Enterprise: not listed on the page (UNVERIFIED).
**Limits that act like prices:** predictions per month (100 / 10,000 / 50,000) and storage; behaviour after the allowance is used (block vs overage) is not stated on the page (UNVERIFIED).
**Idle / hidden costs:** none stated; your own model/embedding keys are billed by their providers.
**Price history (last 12 months):** not checked. Product-lifecycle change: sunset announcement (code freeze 2026-08-10, archival 2026-08-31), see https://flowiseai.com/sunset.

**Scenarios (CALCULATED; tokens excluded; assumption: 1 session = 1 prediction):**
- S1: one prediction; no per-call rate published → n/a per call (allowance based: $35 / 10,000 = $0.0035 per prediction at full Starter use).
- S2: 2,000 questions = 2,000 predictions → Starter $35/month (Free's 100 is too small). Retrieval inside a prediction; index size caps: 1GB Starter, so a 1M-vector 1536-dim index (~6 GB raw float32) would need Pro 10GB: $65.
- S3: 6,000 sessions → 6,000 predictions < 10,000 → Starter $35/month.
- S4: 10 seats + S3: Pro $65 includes 5 users; extra 5 × $15 = $75; total $65 + $75 = $140/month (assumes human chat usage stays within 50,000 predictions with the 6,000 agent sessions).

## Sources
- https://flowiseai.com/ (Pricing section, accessed 2026-12-08)
- https://flowiseai.com/sunset (accessed 2026-12-08)
- https://github.com/FlowiseAI/Flowise (README; 2026-12-08)
- https://github.com/FlowiseAI/Flowise/releases.atom (2026-12-08)
- https://newsroom.workday.com/2025-08-14-Workday-Acquires-Flowise,-Bringing-Powerful-AI-Agent-Builder-Capabilities-to-the-Workday-Platform (2026-12-08, via search result)
