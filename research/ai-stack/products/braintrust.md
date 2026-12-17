---
title: Braintrust
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: proprietary (platform); open-source (MIT) autoevals library
maturity: GA (pricing and docs live 2026-12-08, braintrust.dev)
vendor: Braintrust Data
---
# Braintrust
Braintrust is a commercial evaluation and logging platform for LLM applications: teams log production traces, build datasets, run experiments with scorers, and compare prompt or model changes before release. Braintrust Data runs the SaaS; on the Enterprise plan the data plane (the API that stores your data) can run in the customer's own cloud while Braintrust hosts the control plane (web app, metadata), which is why `operated_by` is `hybrid`. It is NOT an open-source tracing server (only helper libraries such as autoevals are open source), NOT an agent framework, and NOT a model gateway.

## Where it sits
- Layer: [L5 Tools and supporting services](../layers/l5-tools-services.md) (eval + tracing backend)
- Fed by: SDKs, OpenTelemetry span processors, framework integrations (for example [LangChain](langchain.md))
- Speaks: OTLP via a span processor, [MCP](mcp.md)
- Alternatives (same layer): [Langfuse](langfuse.md), [LangSmith](langsmith.md), [Arize Phoenix](arize-phoenix.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Hybrid deployment | Braintrust separates the control plane (UI, auth, org metadata, platform management) from the data plane. Deployment options are SaaS (Starter, Pro, Enterprise) and BYOC, which requires an Enterprise plan | VERIFIED | https://docs.braintrust.dev/admin/deployment.md, 2026-12-14 |
| Hybrid deployment: cloud and tooling details | Data plane on AWS via a Terraform module, Kubernetes containers on GCP/Azure; data need not be exposed to Braintrust | UNVERIFIED (not on the current deployment page; the cited blog URL now redirects to a different post) | https://braintrust.dev/blog/hybrid-deployment, checked 2026-12-14 |
| OpenTelemetry | `BraintrustSpanProcessor` and `BraintrustExporter` (Python); for TypeScript, `braintrustOtlpConfig()` from the `@braintrust/otel` package supplies the endpoint and headers for your own OTLP exporter. Whether the package split dates from SDK v1.0: unknown. Support for the OTel GenAI semantic conventions or OpenInference: unknown | VERIFIED | https://docs.braintrust.dev/integrations/sdk-integrations/opentelemetry/send-traces-and-logs.md, 2026-12-14 |
| MCP server | Braintrust hosts an official MCP server at your API URL plus `/mcp`, letting AI coding tools query traces, author scorers and run evaluations. Separately, Loop (Braintrust's in-app assistant) can connect external remote MCP servers (Streamable HTTP plus OAuth). Preview status and self-hosted availability for Loop MCP: unknown | VERIFIED | https://docs.braintrust.dev/integrations/developer-tools/mcp ; https://docs.braintrust.dev/loop/mcp.md, 2026-12-14 |
| autoevals | OSS library of LLM-as-judge, heuristic (Levenshtein) and statistical (BLEU) scorers; Python (`pip install autoevals`) and TypeScript; MIT, copyright BrainTrust Data; defaults to OpenAI via `OPENAI_API_KEY` | VERIFIED | https://github.com/braintrustdata/autoevals (README, LICENSE), 2026-12-08 |
| Licence of platform | Proprietary SaaS; no open-source server found. Licence of the `braintrust` SDK: not checked, unknown | UNVERIFIED | https://github.com/braintrustdata, 2026-12-08 |
| Pricing | Pricing page shows a $0/month plan and a $249/month plan, with usage rates (per GB data and per 1k scores appear in the HTML) and an Enterprise tier by contact; exact free-tier limits were not extracted: unknown | VERIFIED (partial; HTML parsed, not rendered) | https://www.braintrust.dev/pricing, 2026-12-08 |
| Loop | Loop is described in the docs as an in-product assistant; its precise function (prompt, scorer and dataset generation) not verified here | UNVERIFIED | https://www.braintrust.dev/docs/loop/mcp.md, 2026-12-08 |

## Limits and gotchas
- Hybrid/self-hosting needs the Enterprise plan.
- Loop can connect external remote MCP servers; whether that is in preview or limited to the cloud was not confirmed on 2026-12-14 (see the MCP row).
- Free-tier quotas and Pro included usage were not extracted; check the pricing page before sizing.
- No open-source server edition: if you need a fully open server, see [Langfuse](langfuse.md).
- Ownership: no 2026 acquisition found in sources read; not specifically checked.

## Run it locally?
No for the platform (no free local server). You can run autoevals locally with your own model key, and run the data plane in your own cloud only with an Enterprise contract.

## Pricing
Checked 2026-12-08 · pricing page: https://www.braintrust.dev/pricing (page text and FAQ read from the HTML; the `.md` route returned 404)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Processed data (GB) | Bytes of trace/log data ingested ("Processed data refers to data ingested when you send data to Braintrust, not retained storage") | Starter "1 GB / month included then +$4/GB"; Pro "5 GB / month included, then +$3/GB" | Cumulative per calendar month; "After you exceed your monthly quota, deleting data does not lower processed data." Bytes per trace not published (depends on payload size) | VERIFIED | https://www.braintrust.dev/pricing, 2026-12-08 |
| Scores (count) | "Scored outputs from LLM-as-a-judge, autoevals, or custom code scorers"; "Each time you record a score... increases by one" | Starter "10K / month included then $2.50 per 1,000"; Pro "50K / month included then $1.50 per 1,000" | Per score recorded, monthly cumulative | VERIFIED | https://www.braintrust.dev/pricing, 2026-12-08 |
| Braintrust credits | Loop agent, Patterns, and built-in-model features (Topics, playgrounds) | "10 credits / month included then +$1/credit" (Starter); "100 credits / month included then +$1/credit" (Pro). "One credit represents $1 of usage." | "Credits reset monthly and don't roll over"; Loop and Patterns use credits "based on the effort each task takes", "even with your own provider key" | VERIFIED | https://www.braintrust.dev/pricing (FAQ), 2026-12-08 |
| Platform fee | Plan | Starter $0 / month; Pro $249 / month; Enterprise "Custom pricing" ("Contact us") | Pro: "immediately charged a prorated amount of the monthly $249 platform fee"; full fee + usage on the 1st | VERIFIED | https://www.braintrust.dev/pricing (FAQ), 2026-12-08 |
| Retained data beyond included period (Pro) | Storage of stored traces | "Up to 180-day data retention, billed at $0.50 per GB per month after the included 30-day period" | Starter 14-day retention (fixed); Pro 30 days included | VERIFIED | https://www.braintrust.dev/pricing, 2026-12-08 |
**Modifiers:** No batch/cache/region modifiers on the page. Built-in-model usage outside credits "is charged at published token rates" (rates on a separate "View detailed pricing, including model and token rates" section; not captured). Enterprise: custom retention/export, on-prem or hosted deployment.
**Free tier and credits:** Starter $0: 1 GB processed data, 10k scores, 10 credits, 14-day retention, "Unlimited users, projects, datasets, playgrounds, and experiments", no credit card. Startups: "6–12 months of free access to the Pro plan"; must be new customer with at least $100K raised. Credits do not roll over.
**Tier gates:** Pro: custom charts, environments, priority support, basic RBAC roles, click-through DPA, unlimited human-review scores (Starter: 1 per project). Enterprise only: SAML SSO, custom RBAC, custom DPA, BAA (HIPAA), uptime SLA, custom retention policies, S3 data export, shared Slack channel, on-prem/hosted deployment. SOC 2 Type II compliance and OAuth/MFA listed on all plans.
**Limits that act like prices:** Starter has a hard stop on credit features: "On Starter without on-demand usage, Loop, Patterns, and features that use built-in models stop until your allowance resets... Enable on-demand usage to keep them running." (on-demand usage = overage billing; exact Starter overage behaviour for data/scores beyond quota not stated on the page). Starter retention capped at 14 days.
**Idle / hidden costs:** Retention beyond 30 days on Pro is metered per GB-month. Processed data counts ingestion even if later deleted. Loop/Patterns consume credits even with your own provider key (your provider also bills inference separately). Users, projects, experiments are unlimited, so there are no seat fees.
**Price history (last 12 months):** (VERIFIED-ARCHIVE, raw snapshots of https://www.braintrust.dev/pricing read as text on 2026-12-08).
- 2025-12-03 baseline | "Free $0 / month": "1 million Trace spans", "1 GB Processed data", "10,000 Scores and custom metrics", "14 days Data retention"; "Pro $249 / month": "Unlimited Trace spans", "5 GB Processed data ($3/GB thereafter)", "50,000 Scores and custom metrics ($1.50/1,000 thereafter)", "1 month Data retention ($3/GB retained thereafter)"; no overage rates shown for Free | http://web.archive.org/web/20251203104028/https://www.braintrust.dev/pricing
- 2026-03-03 | same numbers (Free $0, 1 million spans, 1 GB, 10k scores, 14 days; Pro $249, 5 GB + $3/GB, 50k scores + $1.50/1k); Pro retention worded "30 days retention + $3/GB" | http://web.archive.org/web/20260303091238/https://www.braintrust.dev/pricing
- between 2026-03-03 and 2026-06-07 | plan renamed Free -> "Starter"; Starter now has overage: processed data "1 GB processed data + $4/GB" and scores "10k scores + $2.50/1k" (the 2025-12 page showed no overage rate for Free); new credit meter: Starter "$10 credits + tok rates" ("$10 credits / month included then $0.06/mtok input, $0.40/mtok output" for the Topics feature), Pro "$249 credits + tok rates" (with "$100" also in the page text, so the Pro credit amount is ambiguous in this snapshot); "Trace spans" column and the 1 million span limit removed; Pro $249, 5 GB + $3/GB, 50k scores + $1.50/1k unchanged | http://web.archive.org/web/20260607101429/https://www.braintrust.dev/pricing
- between 2026-06-07 and 2026-09-14 | Pro credits settled at "$100 credits + tok rates" (matches today: 100 credits); Pro retention "30-day retention + $0.50/GB/mo" (was "30 days retention + $3/GB" in 2026-03, i.e. retained-data price $3/GB -> $0.50/GB/mo, matching today's "$0.50 per GB per month"); Starter $4/GB, $2.50/1k and Pro $249, $3/GB, $1.50/1k unchanged | http://web.archive.org/web/20260914111234/https://www.braintrust.dev/pricing

## Sources
1. https://www.braintrust.dev/docs/admin/deployment.md, accessed 2026-12-08
2. https://www.braintrust.dev/docs/integrations/sdk-integrations/opentelemetry.md, accessed 2026-12-08
3. https://www.braintrust.dev/docs/loop/mcp.md, accessed 2026-12-08
4. https://github.com/braintrustdata/autoevals, accessed 2026-12-08
5. https://www.braintrust.dev/pricing, accessed 2026-12-08
6. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251203104028/https://www.braintrust.dev/pricing ; http://web.archive.org/web/20260303091238/https://www.braintrust.dev/pricing ; http://web.archive.org/web/20260607101429/https://www.braintrust.dev/pricing ; http://web.archive.org/web/20260914111234/https://www.braintrust.dev/pricing
