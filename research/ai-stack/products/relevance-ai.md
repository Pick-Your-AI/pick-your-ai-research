---
title: Relevance AI
layer: L1
also_layers: []
role: app
operated_by: provider-managed  # Relevance AI (SaaS)
license: proprietary (subscription)
maturity: current SaaS; docs list changelogs to 2025 (Relevance AI docs, accessed 2026-12-08)
vendor: relevance-ai
l6_test: unresolved
---
# Relevance AI
Relevance AI is a low/no-code SaaS where teams build AI agents and "workforces" (multi-agent teams), give them tools, knowledge and app triggers, and run them as tasks. Relevance AI runs the agents; end users reach them through its chat UI, or a TypeScript SDK and API trigger. It is NOT a framework and not a model API. Its main surface is an application for building and using agents (L1), with an API layer that may qualify as L6.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md) (primary); boundary with [L6](../layers/l6-managed-agent-platform.md)
- Runs on: Relevance AI cloud; models via credits or bring-your-own LLM/API keys
- Speaks: REST/API trigger, TypeScript SDK, MCP and plugins (docs have an "MCP & Plugins" page, unread)
- Alternatives (same layer): [Copilot Studio](copilot-studio.md), [Salesforce Agentforce](agentforce.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "build, deploy, and manage your AI workforce"; agents "autonomously complete tasks"; tasks listed and scheduled | https://relevanceai.com/docs , 2026-12-08 |
| T2 agent lifecycle as service resource | unresolved | SDK "Load agents, send messages, and list tasks"; create/update/delete of agents via API not read | https://relevanceai.com/docs/sdk/introduction , 2026-12-08 |
| T3 agent-ops facility beyond inference | met | 90-day task history, knowledge/memory, Activity Center, analytics dashboard (Team+) | https://relevanceai.com/docs/get-started/pricing , 2026-12-08 |

Verdict: boundary (L1 application with an SDK; T2 unresolved)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Agents built in a no-code builder or from templates; tools; workforces | VERIFIED | https://relevanceai.com/docs (2026-12-08) |
| Frameworks accepted | None; custom tools and API integrations | VERIFIED | pricing page (2026-12-08) |
| Session isolation | Not documented on pages read: unknown | UNVERIFIED | - |
| Memory | "Knowledge" (RAG) and a Knowledge/Memory quota per plan | VERIFIED | pricing page |
| Identity / auth | API keys for server code, embed keys for browser (SDK); SSO, RBAC, audit logs Enterprise-only | VERIFIED | sdk/introduction, pricing page |
| Tool gateway / MCP | 2,000+ app integrations; MCP page exists, unread | VERIFIED / UNVERIFIED | pricing page |
| Observability | Task history, Activity Center, analytics dashboard (Team+), agent evaluations (Enterprise) | VERIFIED | pricing page |
| A2A | unknown | UNVERIFIED | - |
| Pricing unit | Actions plus Vendor Credits: Pro from $19/month annual (2,500 Actions/month, $20 credits/month), Team from $234/month annual (7,000 Actions/month); Enterprise custom | VERIFIED | https://relevanceai.com/docs/get-started/pricing (2026-12-08) |
| Regions | SDK docs mention region selection; list unknown | UNVERIFIED | sdk/introduction |

## Limits and gotchas
- Free plan retired for new signups and existing accounts.
- End-user seats capped (45 on Team); SSO, RBAC and audit logs only on Enterprise.
- The "AI Workforce" framing is vendor wording (MARKETING).

## Run it locally?
No. SaaS only; the SDK is a client.

## Pricing
Checked 2026-12-08 · pricing page: https://relevanceai.com/pricing (now shows only Enterprise / "Talk to sales"; the plan ladder is on https://relevanceai.com/docs/get-started/pricing). The public pricing page and the docs page differ: the pricing page lists no Pro/Team prices.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Action | "An Action is counted when an Agent runs a Tool - whether it's a simple task like sending one email or a complex workflow with many steps" (one tool run = one Action) | included: Pro 2,500/month (30,000/year); Team 7,000/month (84,000/year) | resets at each renewal; top-ups roll over | VERIFIED | https://relevanceai.com/docs/get-started/pricing (2026-12-08) |
| Extra Actions | tool runs past plan | "$80 per 1,000 Actions" ($0.08/Action, CALCULATED 80/1000) | bought in increments of 1,000; paid plan required | VERIFIED | same |
| Vendor Credit | "LLM and tool usage costs at wholesale, with no markup" (model tokens and third-party tool cost, not the agent run itself) | included: Pro 10,000/month ($20), Team 35,000/month ($70); implied 1 credit = $0.002 (CALCULATED: $20 / 10,000) | credits roll over indefinitely while subscribed | VERIFIED | same |
| Extra Vendor Credits | LLM/tool usage | "$20 per 10,000 Vendor Credits" | increments of 10,000 | VERIFIED | same |
| Plan Pro | org-level subscription, 2 build users, 1 project | "$19 / month annual, $29 / month monthly" ("Annual billing saves 33%") | per organization, not per user | VERIFIED | same |
| Plan Team | 5 build users, 45 end users, 5 shared projects | "$234 / month annual, $349 / month monthly" | per organization | VERIFIED | same |
| Plan Enterprise | custom Actions and credits, unlimited users | "Custom" - contact sales | contract | VERIFIED (says contact sales) | https://relevanceai.com/pricing (2026-12-08) |
| BYOK | models called with own API keys | "you can bring your own API keys to bypass [Vendor Credits] entirely" - then the model bill moves to the provider (e.g. [OpenAI API](openai-api.md)); Actions still count | n/a | VERIFIED | docs pricing FAQ (2026-12-08) |

**Modifiers:** annual billing -33% ($19 vs $29; $234 vs $349); BYOK bypasses Vendor Credits; no batch/cache/region modifiers found.
**Free tier and credits:** "The Free plan is retired for new signups and existing accounts" - every organization needs Pro or Team. The Dec-2025 Free plan had "200 / month + $2 bonus vendor credits". No trial wording on the docs page (Dec-2025 page had "TRY FOR FREE" buttons).
**Tier gates:** Calling and Meeting agents from Team (not Pro); Analytics Dashboard and Priority Support from Team; Enterprise only: SSO (SAML), RBAC, Audit Logs, Multi-Org Management, Enterprise triggers (Salesforce, Snowflake, Zendesk), Agent Evaluations, Work Hour Controls, dedicated account manager. Task history 90 days on Pro/Team.
**Limits that act like prices:** Pro 2 build users / 1 project; Team 5 build users, 45 end users, 5 shared projects; concurrency "Standard" (Pro) vs "More" (Team); when Actions run out you buy top-ups (no hard-stop behaviour described).
**Idle / hidden costs:** two meters run together (Actions per tool call AND Vendor Credits per token/tool cost); top-ups require an active paid subscription; unused plan Actions do not roll over; subscriptions cannot be transferred between organizations.
**Price history (last 12 months):** 2025-12-16 snapshot (https://web.archive.org/web/20251216212107/https://relevanceai.com/pricing, VERIFIED-ARCHIVE): Free $0 (200 Actions/month + $2 vendor credits), Pro $19 annual / $29 monthly, Team $234 / $349, Enterprise custom. Now: Pro and Team prices unchanged; Free plan retired; the public pricing page now shows Enterprise only.

## Sources
- https://relevanceai.com/pricing (2026-12-08)
- https://web.archive.org/web/20251216212107/https://relevanceai.com/pricing (snapshot 2025-12-16)
- https://relevanceai.com/docs (VERIFIED, 2026-12-08)
- https://relevanceai.com/docs/get-started/pricing (VERIFIED, 2026-12-08)
- https://relevanceai.com/docs/sdk/introduction (VERIFIED, 2026-12-08)
