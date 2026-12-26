---
title: OpenAI Assistants API
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed  # OpenAI
license: proprietary (hosted service)
maturity: sunset 2026-08-26 (no longer available); deprecation announced 2025-08-26 per the deprecations table (OpenAI docs, read 2026-12-08)
vendor: OpenAI
l6_test: unresolved
---
# OpenAI Assistants API
The Assistants API let developers store an assistant (model, instructions, tools) at OpenAI, keep conversation state in threads, and execute runs server-side with hosted tools such as code interpreter and file search. It is the closest pre-2026 OpenAI product to a hosted-agent service. It is not available any more: OpenAI's migration guide says it "was officially sunset on August 26, 2026, and is no longer available." The page exists so readers who find old tutorials know where it went. Replacement: [Responses API](openai-responses-api.md) plus the Conversations API; for hosted long-running agents see [OpenAI Agents API](openai-agents-api.md).

## Where it sits
- Layer: retired. Functionally it straddled [L7 Model API](../layers/l7-model-api-gateway.md) (hosted tools) and [L6](../layers/l6-managed-agent-platform.md) (stored assistants, threads, runs).
- Runs on: [OpenAI API](openai-api.md)
- Alternatives (same layer): [Responses API](openai-responses-api.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | unresolved | docs for the retired service not re-read; migration guide only maps concepts | https://developers.openai.com/api/docs/assistants/migration.md (2026-12-08) |
| T2 agent lifecycle as service resource | unresolved | guide maps `Assistants` to "Responses request configuration", implying a stored assistant object existed; create/update/delete endpoints not re-read | same (2026-12-08) |
| T3 agent-ops facility beyond inference | unresolved | threads (now Conversations) and run steps (now Items) existed per the guide | same (2026-12-08) |

Verdict: unresolved, and moot because the service is gone.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Status | Sunset 2026-08-26, no longer available | VERIFIED | https://developers.openai.com/api/docs/assistants/migration.md (2026-12-08) |
| Deprecation announcement | Listed with 2026-08-26 shutdown and 2025-08-26 announcement date; a footnote anchors the notice at 2025-08-20 (small mismatch inside OpenAI's page) | VERIFIED | https://developers.openai.com/api/docs/deprecations.md (2026-12-08) |
| Migration mapping | Assistants -> request config; Threads -> Conversations; Runs -> Responses; Run steps -> Items | VERIFIED | migration guide (2026-12-08) |
| What you deployed | A stored assistant object (declarative config); now you keep config in your app | VERIFIED | migration guide (2026-12-08) |
| Beta header history | assistants=v1 retired 2024-12-18 in favour of assistants=v2 | VERIFIED | deprecations page (2026-12-08) |
| Pricing, memory, regions, A2A, session length | unknown (service gone, not researched) | UNVERIFIED | - |

## Limits and gotchas
- Calls now fail; do not build on it.
- Responses has no stored "assistant": you pass model, instructions and tools each request, so versioning is yours to do.
- OpenAI first announced retiring the v1 beta when v2 shipped in April 2024.

## Run it locally?
No. It was hosted only, and it is shut down.

## Pricing
Checked 2026-12-08 · pricing page: https://platform.openai.com/docs/pricing (no Assistants section any more). The service was "officially sunset on August 26, 2026, and is no longer available", so there is no current price to pay. Old Assistants meters (tokens, code interpreter sessions, file search storage) were not re-read; do not budget for them.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (service shut down 2026-08-26) | n/a | n/a | n/a | VERIFIED (shutdown) | https://platform.openai.com/docs/deprecations.md (2026-12-08) |
| replacement meters: tokens at model rates; file search $2.50 / 1k calls, storage $0.10 / GB per day (1 GB free); Code Interpreter / Hosted Shell containers $0.03 per 20-minute 1 GB session | what the replacement [Responses API](openai-responses-api.md) meters | as listed | per call / GB-day / session | VERIFIED | https://platform.openai.com/docs/pricing.md (2026-12-08) |

**Modifiers:** n/a (shut down); replacement modifiers on [OpenAI API](openai-api.md).
**Free tier and credits:** n/a.
**Tier gates:** n/a.
**Limits that act like prices:** n/a; the shutdown date itself forced migration (listed under "Past deprecations", Assistants API, 2026-08-26 -> Responses API and Conversations API; announced 2025-08-26).
**Idle / hidden costs:** n/a. Migration cost: assistants/threads/runs must be rebuilt as request config / Conversations / Responses; file-search storage moves to the Responses vector-store meters above.
**Price history (last 12 months):** the product ceased to exist 2026-08-26 (VERIFIED above). Underlying model rates (VERIFIED-ARCHIVE, https://openai.com/api/pricing/): 2025-12-11 | flagship GPT-5.1 $1.250 in / $0.125 cached / $10.000 out per 1M | http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ -> 2026-03-08 | GPT-5.4 $2.50 / $0.25 / $15.00 per 1M | http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ . Assistants-specific fees (file search storage, code interpreter sessions) were not on those archived pages (not determinable).

## Sources
- https://platform.openai.com/docs/pricing.md (accessed 2026-12-08)
- http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- https://platform.openai.com/docs/deprecations.md (accessed 2026-12-08)
- https://developers.openai.com/api/docs/assistants/migration.md (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/deprecations.md (VERIFIED, 2026-12-08)
