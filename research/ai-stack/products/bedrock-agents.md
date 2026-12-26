---
title: Amazon Bedrock Agents (Classic)
layer: L6
also_layers: []
role: managed-platform
operated_by: provider-managed  # AWS (managed service)
license: proprietary (managed service)
maturity: maintenance mode; closed to new customers since 2026-07-30 (VERIFIED, AWS docs)
vendor: AWS
l6_test: met
---
# Amazon Bedrock Agents (Classic)
Amazon Bedrock Agents is AWS's older, declarative agent service, launched November 2023. You configure an agent (model, instructions, action groups, knowledge bases) and AWS runs the orchestration loop; applications call it by agent alias. AWS now calls it "Amazon Bedrock Agents Classic" and does not accept new customers; existing customers can keep using it. It is NOT [Amazon Bedrock](amazon-bedrock.md) the model API, and it is not [Amazon Bedrock AgentCore](bedrock-agentcore.md), its recommended successor, which hosts code-defined agents. (VERIFIED, https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.md, 2026-12-08)

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: Amazon Bedrock models ([Amazon Bedrock](amazon-bedrock.md)), Bedrock Knowledge Bases, Lambda / OpenAPI endpoints
- Deploys to: n/a (AWS-hosted; invoked by alias)
- Speaks: AWS APIs (InvokeAgent); no MCP/A2A statement found on the pages read (unknown)
- Alternatives (same layer): [Amazon Bedrock AgentCore](bedrock-agentcore.md) (successor), [Foundry Agent Service](azure-ai-foundry-agent-service.md), [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md), [OpenAI Agents API](openai-agents-api.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "Amazon Bedrock manages prompt engineering, memory, monitoring, encryption, user permissions, and API invocation"; agents orchestrate FMs, data sources and APIs | https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html, 2026-12-08 |
| T2 agent lifecycle as service resource | met | Configure an agent, test via TSTALIASID, create versions and an alias, call InvokeAgent on the alias | https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html and agents-deploy.md, 2026-12-08 |
| T3 agent-ops facility beyond inference | met | Memory (session and cross-session), trace of each orchestration step, guardrails | https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.md, 2026-12-08 |

Verdict: L6 (legacy; in maintenance mode)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Declarative config: model, instruction, at least one action group or knowledge base, optional prompt templates (pre-processing, orchestration, KB response, post-processing) | VERIFIED | https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html (2026-12-08) |
| Lifecycle | Create agent, prepare, create version, create alias pointing to a version, InvokeAgent against the alias; test alias TSTALIASID | VERIFIED | agents.html; https://docs.aws.amazon.com/bedrock/latest/userguide/agents-deploy.md (2026-12-08) |
| Action groups | OpenAPI or function schema plus optional Lambda executor; return-of-control; built-in AMAZON.UserInput and AMAZON.CodeInterpreter groups | VERIFIED | maintenance-mode comparison table (2026-12-08) |
| Knowledge bases | Bedrock Knowledge Bases associated directly on the agent config for RAG | VERIFIED | same (2026-12-08) |
| Memory / sessions | Session and memory configuration on the agent: idle TTL, memory types, cross-session memory | VERIFIED | same (2026-12-08) |
| Observability | Trace UI and APIs show each orchestration step, action group call and KB query | VERIFIED | same (2026-12-08) |
| Multi-agent | Supervisor / collaborator roles in Classic; AgentCore equivalent is limited (agent-as-tool) | VERIFIED | same (2026-12-08) |
| Frameworks, session isolation, max session length, identity, regions, pricing unit | not read in this pass | UNVERIFIED | unknown |

## Limits and gotchas
- Status: "no longer open to new customers starting on July 30, 2026" (VERIFIED, maintenance-mode page). A secondary source says the announcement was 30 June 2026 (SECONDARY, not fetched).
- Migration to AgentCore: stage-specific prompt overrides (pre-processing, post-processing) are "not directly replicated" by the AgentCore harness; use code-defined agents for that.
- The AgentCore CLI can import Classic agent configurations (VERIFIED, same page).

## Run it locally?
No. It is an AWS-hosted service; no self-hosted version is documented.

## Pricing
Checked 2026-12-08 · pricing page: https://aws.amazon.com/bedrock/pricing/ (Agents has no section of its own; rule is in the Classic FAQ, https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.md) · region: US list price
Quote (VERIFIED): "There is no charge for Bedrock Agents Classic itself. You continue to pay only for the underlying model inference and any associated resources (Knowledge Bases, Lambda invocations, etc.) as before."

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Agent orchestration | running the agent loop (InvokeAgent) | no charge | n/a | VERIFIED "no charge for Bedrock Agents Classic itself" | maintenance-mode FAQ |
| Foundation-model tokens | every orchestration step: pre-processing, orchestration, KB response and post-processing prompts | model's on-demand token rate, same invoice line as [Amazon Bedrock](amazon-bedrock.md) (Claude Sonnet 5.5 list $2 in / $10 out per 1M on Anthropic's API; Bedrock rate UNVERIFIED because Bedrock's page loads rates by script) | per token | SECONDARY for the rate; VERIFIED that tokens are the meter | FAQ; [claude-models](claude-models.md) |
| Managed Knowledge Base index storage | raw data kept in the index | $5.00 per GB of raw data / month | monthly | VERIFIED "$5.00 per GB of raw data / month" | pricing page |
| Managed KB Retrieve API | retrieval calls | $1.00 per 1,000 API calls (parsing, embeddings, re-ranking with managed models: $0) | per call | VERIFIED | pricing page |
| Managed KB Agentic Retrieval | multi-hop retrieval with built-in planner | $4.00 per 1,000 Agentic Retrieve calls + $1.00 per 1,000 underlying Retrieve calls | per call | VERIFIED | pricing page |
| Self-managed KB (classic) | SQL generation; rerank per query; vector store | SQL generation and Amazon rerank rates load by script (UNVERIFIED); vector-store cost is billed by the store (OpenSearch etc.), not on the Bedrock page | per query (rerank: up to 100 chunks = 1 query) | UNVERIFIED rates | pricing page |
| Lambda / S3 / other action resources | action-group executors | standard AWS rates for each service | per service | VERIFIED by FAQ ("Lambda invocations, etc.") | FAQ |
| Flows (adjacent, same page) | node transitions | $0.035 per 1,000 node transitions (derived from the page's worked example "25 * 960 * $0.035/1000 = $0.84") plus model/S3 usage | per transition | VERIFIED (from example) | pricing page |

**Modifiers:** the model-API modifiers (batch, cache, priority/flex tiers, long context) apply to the tokens, not to Agents; see [amazon-bedrock](amazon-bedrock.md). Guardrails, if attached, are billed per safeguard (e.g. content filters "$0.15 per 1,000 text units"; VERIFIED on the pricing page).
**Free tier and credits:** none specific to Agents; AWS new-customer credits apply (see [bedrock-agentcore](bedrock-agentcore.md)).
**Tier gates:** closed to new customers since 2026-07-30 (see Limits), so no new accounts can start paying for it.
**Limits that act like prices:** per-account quotas not read (UNVERIFIED). Hidden multiplier: Classic sends its own prompt templates each step, so token use per task is higher than a bare model call; AWS says AgentCore's harness is "more token-efficient than Bedrock Agents Classic's internal prompts" (VERIFIED, FAQ). The size of the difference is not published.
**Idle / hidden costs:** no runtime or idle charge (nothing is hosted per hour); knowledge-base storage is billed monthly whether queried or not; CloudWatch/trace storage not read.
**Price history (last 12 months):** VERIFIED-ARCHIVE (https://aws.amazon.com/bedrock/pricing/): Flows "Price per 1,000 node transitions $0.035" and Guardrails content filters "$0.15 per 1,000 text units", "$0.00075 per image processed" are the same on 2025-12-08, 2026-03-09, 2026-06-08 and 2026-09-09 (no change found) | http://web.archive.org/web/20251208185759/https://aws.amazon.com/bedrock/pricing/ , http://web.archive.org/web/20260309021355/https://aws.amazon.com/bedrock/pricing/ , http://web.archive.org/web/20260608234438/https://aws.amazon.com/bedrock/pricing/ . The managed Knowledge Base rates ("$5.00 per GB of raw data / month", "$1.00 per 1,000 API calls") were found in the text of the 2026-09-09 capture only (a text search of the 2025-12-08, 2026-03-09 and 2026-06-08 captures did not find these strings, which may also reflect page layout; no earlier rate read) | http://web.archive.org/web/20260909003245/https://aws.amazon.com/bedrock/pricing/ ; 2026-06-08 and 2026-09-09 pages list "Bedrock Managed Agents" and AgentCore in the nav, 2025-12-08 lists only "Agents". Model-token rates on this page load by script and were not readable in old snapshots. The "no charge" statement is dated by the 2026-07-30 maintenance-mode notice only.

## Sources
- https://aws.amazon.com/bedrock/pricing/ (2026-12-08)
- http://web.archive.org/web/20251208185759/https://aws.amazon.com/bedrock/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260309021355/https://aws.amazon.com/bedrock/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260608234438/https://aws.amazon.com/bedrock/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909003245/https://aws.amazon.com/bedrock/pricing/ (Wayback, accessed 2026-12-08)
- https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html (accessed 2026-12-08)
- https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.md (2026-12-08)
- https://docs.aws.amazon.com/bedrock/latest/userguide/agents-deploy.md (2026-12-08)
