---
title: Google Jules
layer: L1
also_layers: []
role: app
operated_by: provider-managed  # Google
license: proprietary (hosted service)
maturity: described by Google docs as "an experimental coding agent"; Jules API is alpha (v1alpha) (docs read 2026-12-08); GA date unknown
vendor: Google
l6_test: boundary
---
# Google Jules
Jules is Google's asynchronous coding agent. You connect a GitHub repository, give it a task, and it works in a virtual machine where it clones your code, installs dependencies and edits files, then proposes changes. Google runs it. It is an end-user application with its own fixed agent, not a platform where you deploy your own agents (compare [Claude Code](claude-code.md) and [OpenAI Codex](openai-codex.md) as L1 peers; Google's L6 offering is [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md)).

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: Google-hosted VM per task; Gemini models (model list not read)
- Speaks: GitHub; reads an AGENTS.md file in the repository
- Alternatives (same layer): [OpenAI Codex](openai-codex.md), [GitHub Copilot](github-copilot.md), [Claude Code](claude-code.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met (for Google's own agent) | "Jules runs in a virtual machine where it clones your code, installs dependencies, and modifies files" | https://jules.google/docs (2026-12-08) |
| T2 agent lifecycle as service resource | not met | API resources are Source, Session, Activity; no resource for a customer-defined agent (create/version/delete an agent) | https://developers.google.com/jules/api (2026-12-08) |
| T3 agent-ops facility beyond inference | met | sessions with activities, plans, messages, progress updates | same (2026-12-08) |

Verdict: boundary (L1: vendor's own agent, not a platform for customer agents; T2 not met).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Nothing; you give a prompt plus a repo source | VERIFIED | https://developers.google.com/jules/api (2026-12-08) |
| Frameworks accepted | None | VERIFIED | same (2026-12-08) |
| Session isolation | A VM per task; max session length unknown | VERIFIED (length unknown) | https://jules.google/docs (2026-12-08) |
| API | Jules API, alpha: `https://jules.googleapis.com/v1alpha/sources`; resources Source, Session, Activity | VERIFIED | https://developers.google.com/jules/api (2026-12-08) |
| Identity / auth | Google sign-in; API key in `X-Goog-Api-Key` header, at most 3 keys | VERIFIED | same (2026-12-08) |
| Docs sections | scheduled tasks, suggested tasks, planning, code review, usage and limits (contents not read) | VERIFIED (titles only) | https://jules.google/docs (2026-12-08) |
| MCP, A2A, memory, observability, regions | unknown | UNVERIFIED | - |
| Pricing unit | unknown (plan limits page not read) | UNVERIFIED | - |

## Limits and gotchas
- Jules API alpha: Google "may change specifications, API keys, and definitions."
- Needs the Jules GitHub app installed through the web app before a source can be used via API.
- GitHub-centric; other source types unknown.

## Run it locally?
No. Hosted VM only. A CLI (Jules Tools) is listed in the docs navigation but was not read.

## Pricing
Checked 2026-12-08 · pricing page: https://jules.google/docs/usage-limits/ ("Limits and Plans")
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Task (daily) | one agent task run in a VM | "Daily Tasks (rolling 24 hours)": Jules (free) 15, Jules in Pro 100, Jules in Ultra 300 | rolling 24 hours | VERIFIED | https://jules.google/docs/usage-limits/, 2026-12-08 |
| Concurrent tasks | tasks running at once | 3 / 15 / 60 (free / Pro / Ultra) | per user | VERIFIED | same |
| Plan seat | access to paid limits | no Jules-specific price: "Jules in Pro is included as a benefit of the Google AI Pro plan"; "Jules in Ultra is included as a benefit of the Google AI Ultra plan". Plan prices on [Gemini app](gemini-app.md): Pro $19.99/month, Ultra $99.99 (5x) or $199.99 (20x) per month (VERIFIED there). Which Ultra tier gets 300 tasks: not stated | monthly | VERIFIED | same; https://gemini.google/subscriptions/, 2026-12-08 |

**Modifiers:** Model access differs by tier: free "Gemini 2.5 Pro"; Pro "Higher access to the latest model (starting with Gemini 3 Pro)"; Ultra "Priority access". Page text may predate newer models (UNVERIFIED). No batch/cache/region modifiers found.
**Free tier and credits:** Free plan "Jules": 15 tasks/day, 3 concurrent, "Evaluating Jules on real work". No credits or expiry.
**Tier gates:** "Paid Jules plans are accessed via a Google AI Plans subscription, which is currently available only for individual Google Accounts (ending in @gmail.com)"; Workspace/business users must use an interest form. Age 18+. Possible future "queue prioritization" is promised for Pro and Ultra, not live.
**Limits that act like prices:** Daily task cap is a hard stop: "you will not be able to trigger new tasks until the limit resets" (new-task button disabled). "task limits are not shared or pooled" across a family plan. "We may adjust limits and features".
**Idle / hidden costs:** none found; VM time and tokens are not metered separately on this page. Bring-your-own-key: none found.
**Price history (last 12 months):** Wayback snapshot 2025-12-05 (VERIFIED-ARCHIVE, https://web.archive.org/web/20251205172629/https://jules.google/docs/usage-limits/) shows the same limits table (15 / 100 / 300 tasks, 3 / 15 / 60 concurrent, same model names). No change found vs 2026-12-08 on this page. Underlying Google AI plan prices changed (see [Gemini app](gemini-app.md)).

Scenarios (CALCULATED): S1 = consumes 1 daily task (assuming one task = one S1 session, UNVERIFIED mapping) and 1 concurrent slot; included in plan. S2 = n/a. S3 = 6,000 sessions / 30 days = 200 tasks/day: exceeds Free 15 and Pro 100, within Ultra 300; concurrency is low (10 minutes each) so Ultra's 60 is ample => cost = Ultra seat $99.99 or $199.99 per month (which tier carries Jules Ultra: UNVERIFIED). S4 = Jules needs @gmail.com Google AI plans: 10 x Pro $19.99 = $199.90/month gives 10 x 100 tasks/day; no team plan, Workspace not supported yet; the shared S3 agent needs an Ultra seat on top.

## Sources
- https://jules.google/docs/usage-limits/ (accessed 2026-12-08)
- https://web.archive.org/web/20251205172629/https://jules.google/docs/usage-limits/ (Wayback, accessed 2026-12-08)
- https://jules.google/docs (VERIFIED, 2026-12-08)
- https://developers.google.com/jules/api (VERIFIED, 2026-12-08)
