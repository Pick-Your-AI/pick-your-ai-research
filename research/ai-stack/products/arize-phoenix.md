---
title: Arize Phoenix
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: source-available (Elastic License 2.0); not OSI open source
maturity: GA (release notes dated 2026-05, arize.com/docs/phoenix; accessed 2026-12-08)
vendor: Arize AI
---
# Arize Phoenix
Arize Phoenix is Arize AI's AI-observability and evaluation application: you run it (a Python package, Docker image or Helm chart) and send it OpenTelemetry traces from LLM apps; it also holds datasets, experiments, a prompt playground and prompt management. Developers use it to debug and evaluate agents, locally or on their own servers. Arize also sells Arize AX, a managed commercial platform, and the Phoenix README points to AX "for managed production workflows"; this page covers Phoenix (self-hosted) and notes AX only as its commercial sibling, hence `hybrid`. It is NOT an agent framework or a model host, and it is NOT OSI-approved open source: the licence is Elastic License 2.0.

## Where it sits
- Layer: [L5 Tools and supporting services](../layers/l5-tools-services.md) (tracing/eval backend)
- Runs on: local Python process, Docker, Kubernetes (Helm)
- Speaks: OTLP, OpenInference conventions, [OTel GenAI](otel-genai.md) (converted), [MCP](mcp.md)
- Alternatives (same layer): [Langfuse](langfuse.md), [LangSmith](langsmith.md), [Braintrust](braintrust.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What it provides | README lists tracing (OpenTelemetry-based), evaluation (LLM-based evals), datasets, experiments, playground, prompt management | VERIFIED | https://raw.githubusercontent.com/Arize-ai/phoenix/main/README.md, 2026-12-08 |
| OpenInference | OpenInference is Phoenix's standard attribute format; instrumentation packages are in the separate `Arize-ai/openinference` repo (its licence was not checked: unknown) | VERIFIED (via docs search snippets) | https://www.arize.com/docs/phoenix/tracing/concepts-tracing/otel-openinference/semantic-conventions.md ; https://github.com/Arize-ai/openinference, 2026-12-08 |
| OTel GenAI conventions | Phoenix converts OTel `gen_ai.*` attributes to OpenInference on arrival, from arize-phoenix 15.10.0 (release note dated 2026-05-15) | VERIFIED (search snippet of release note) | https://arize.com/docs/phoenix/release-notes/05-2026/05-15-2026-otel-semconv-conversion.md, 2026-12-08 |
| MCP | Remote MCP server built into Phoenix at the `/mcp` path (query traces, datasets, experiments). The npm `@arizeai/phoenix-mcp` stdio server is in maintenance mode for older Phoenix versions. Official (Arize) | VERIFIED (README badge links to the docs; details from search summary) | https://arize.com/docs/phoenix/integrations/mcp#remote-mcp-server, 2026-12-08 |
| Licence | Elastic License 2.0: may not offer the software to third parties as a hosted/managed service giving access to a substantial set of its features; may not circumvent licence-key functionality | VERIFIED | https://raw.githubusercontent.com/Arize-ai/phoenix/main/LICENSE, 2026-12-08 |
| Self-host | PyPI `arize-phoenix`, Docker image `arizephoenix/phoenix`, Helm chart `arizephoenix/phoenix-helm` | VERIFIED | https://github.com/Arize-ai/phoenix (README badges), 2026-12-08 |
| Relation to Arize AX | AX is the commercial managed product; docs say AX also normalizes gen_ai spans to OpenInference at ingestion and has native OTel GenAI support (blog) | SECONDARY / MARKETING | https://arize.com/blog/arize-ax-opentelemetry-genai-semantic-conventions.md, 2026-12-08 |
| AX pricing / free tier | Not read: unknown | UNVERIFIED | https://arize.com/pricing, 2026-12-08 |

## Limits and gotchas
- ELv2 forbids reselling Phoenix as a hosted service; fine for internal use. Check legal review needs if your company policy requires OSI licences.
- Two MCP routes exist (standalone npm and built-in remote); the standalone one is for older versions.
- Phoenix vs AX feature split and AX pricing were not verified.
- Phoenix is Arize's project; Arize ownership changes since 2026 were not checked.

## Run it locally?
Yes: `pip install arize-phoenix` (PyPI) or `docker run arizephoenix/phoenix`; the README shows a local MCP endpoint at `http://localhost:6006/mcp`, so the UI and OTLP collector default to port 6006 (port inferred from the MCP link; verify in docs).

## Pricing
Checked 2026-12-08 · pricing page: https://arize.com/pricing (Arize AX, the managed sibling); Phoenix itself is free software (Elastic License 2.0, see front matter and Capabilities)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Phoenix (self-hosted software) | Running the tracing/eval app yourself | $0 licence fee. ELv2 restriction acts like a price: may not offer it to third parties as a hosted/managed service | You pay your own infrastructure; no unit metering | VERIFIED | https://raw.githubusercontent.com/Arize-ai/phoenix/main/LICENSE, 2026-12-08 |
| AX "Trace spans" | Spans ingested into AX | AX Free "25k spans per month"; AX Pro "50k spans per month"; Enterprise "Custom" | Overage rate beyond the included spans: not published on the page - UNVERIFIED | VERIFIED (included volume) / UNVERIFIED (overage) | https://arize.com/pricing, 2026-12-08 |
| AX "Ingestion volume" / Storage (GB) | Data volume ingested | AX Free "1 GB per month"; AX Pro "10 GB per month"; Enterprise "Custom" | Overage rate not published | VERIFIED (included) | https://arize.com/pricing, 2026-12-08 |
| AX platform fee | Plan | AX Free $0; AX Pro "$50 per month"; AX Enterprise "Custom" ("Request demo") | Monthly | VERIFIED | https://arize.com/pricing, 2026-12-08 |
| AX "Signal" issues | Alyx/Signal agent findings | AX Free "10 issues per month"; AX Pro "25 issues per month"; Enterprise "Unlimited" | per issue | VERIFIED | https://arize.com/pricing, 2026-12-08 |
**Modifiers:** None published. Data region "US or EU or CA" on Free and Pro. "Startup pricing available" (terms not on page).
**Free tier and credits:** AX Free: 25k spans/mo, 1 GB/mo, 15-day retention, SaaS, unlimited users and evals, "No credit card required". Phoenix OSS: free to self-host.
**Tier gates:** Self-hosted deployments, Enterprise SSO, audit logs, custom projects, repo access, bring-your-own-key AI provider: AX Enterprise only. Retention: 15 days (Free), 30 days (Pro), custom (Enterprise). HIPAA not listed for Free/Pro. SOC 2 Type II and GDPR listed.
**Limits that act like prices:** Included span and GB quotas per plan (what happens past 25k/50k spans on Free/Pro - hard stop vs overage - is not stated on the pricing page: UNVERIFIED).
**Idle / hidden costs:** Phoenix self-host: you pay for the server, database and storage; no vendor licence cost. Users, evals, experiments, datasets, playgrounds are listed as "Unlimited" on all AX plans (no seat fees).
**Price history (last 12 months):** AX plan fee $50 unchanged; included allowances and overage rates changed (VERIFIED-ARCHIVE, raw snapshots of https://arize.com/pricing read as text on 2026-12-08; nearest snapshot to 2025-12-08 is dated 2025-11-24). Phoenix (self-hosted) has no price in any snapshot.
- 2025-11-24 baseline | AX Free: "1 user", "25k spans per month", "1 GB per month", "7 d[ays]" retention; AX Pro "$50 per month": "Up to 3 users", "100k spans per month", "Add'l traces $10 per Million", "50 GB per month" ingestion, "Add'l ingestion $3 per GB", "15 days" retention | http://web.archive.org/web/20251124022006/https://arize.com/pricing
- between 2025-11-24 and 2026-02-23 | AX Pro included "100k spans" -> "50k spans per month" and "50 GB" -> "10 GB per month"; the published overage lines ("$10 per Million" traces, "$3 per GB" ingestion) are no longer on the page (overage is now unpublished); user limits no longer printed; AX Free 25k spans, 1 GB, 7 days and Pro $50 / 15 days unchanged | http://web.archive.org/web/20260223201745/https://arize.com/pricing
- between 2026-02-23 and 2026-06-07 | retention AX Free 7 -> 15 days, AX Pro 15 -> 30 days; $50, 25k / 50k spans, 1 / 10 GB unchanged | http://web.archive.org/web/20260607165523/https://arize.com/pricing
- between 2026-06-07 and 2026-09-14 | page redesigned: adds "Signal" issues (Free 10, Pro 25 per month), "Users Unlimited", "Evals Unlimited"; $50, 25k / 50k spans, 1 / 10 GB, 15 / 30 days unchanged (same as today's page) | http://web.archive.org/web/20260914111233/https://arize.com/pricing

## Sources
1. https://github.com/Arize-ai/phoenix (README, LICENSE), accessed 2026-12-08
2. https://arize.com/docs/phoenix/release-notes/05-2026/05-15-2026-otel-semconv-conversion.md, accessed 2026-12-08
3. https://www.arize.com/docs/phoenix/tracing/concepts-tracing/otel-openinference/semantic-conventions.md, accessed 2026-12-08
4. https://arize.com/docs/phoenix/integrations/mcp, accessed 2026-12-08
5. https://arize.com/blog/arize-ax-opentelemetry-genai-semantic-conventions.md, accessed 2026-12-08
6. https://arize.com/pricing, accessed 2026-12-08 (AX plans)
7. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251124022006/https://arize.com/pricing ; http://web.archive.org/web/20260223201745/https://arize.com/pricing ; http://web.archive.org/web/20260607165523/https://arize.com/pricing ; http://web.archive.org/web/20260914111233/https://arize.com/pricing
