---
title: Cloudflare AI Gateway
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (docs live 2026-12-08; source https://developers.cloudflare.com/ai-gateway/)
vendor: Cloudflare
---
# Cloudflare AI Gateway
Cloudflare AI Gateway is a managed proxy and control layer that sits in front of third-party model providers and adds caching, rate limiting, analytics and logging. Run by Cloudflare. It is NOT an inference engine: Workers AI (Cloudflare's own serverless GPU inference) is a separate product, though it is also one of the providers the gateway can front. It is not self-hostable.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: Cloudflare's network
- Deploys to: hosted only
- Speaks: provider-native formats plus an OpenAI-style `/chat/completions` endpoint
- Alternatives (same layer): [LiteLLM](litellm.md), [Portkey](portkey.md), [OpenRouter](openrouter.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Providers | Workers AI, Amazon Bedrock, Anthropic, Azure OpenAI, Google AI Studio, Vertex AI, OpenAI, Groq, Mistral, OpenRouter, xAI and others, via native API formats | VERIFIED | https://developers.cloudflare.com/ai-gateway/usage/providers/ (2026-12-08) |
| OpenAI-style endpoint | `https://api.cloudflare.com/client/v4/accounts/<id>/ai/v1/chat/completions` with model strings like `openai/gpt-4.1-mini` | VERIFIED | https://developers.cloudflare.com/ai-gateway/features/caching/ (2026-12-08) |
| Anthropic-compatible | Not stated; Anthropic appears only as a native provider | UNVERIFIED | https://developers.cloudflare.com/ai-gateway/usage/providers/ (2026-12-08) |
| Caching | Off by default; exact-match (SHA-256 of request); TTL 60 s to one month via `cf-aig-cache-ttl`; `cf-aig-cache-status` HIT/MISS | VERIFIED | https://developers.cloudflare.com/ai-gateway/features/caching/ (2026-12-08) |
| Rate limiting | Fixed or sliding window per gateway; HTTP 429 when exceeded | VERIFIED | https://developers.cloudflare.com/ai-gateway/features/rate-limiting/ (2026-12-08) |
| Observability | Analytics (requests, tokens, cost) and request/error logging; detail pages unread | VERIFIED (root only) | https://developers.cloudflare.com/ai-gateway/ (2026-12-08) |
| Retries / fallback | Root lists request retries and model fallback; routing page unread | VERIFIED (root only) | https://developers.cloudflare.com/ai-gateway/ (2026-12-08) |
| Guardrails, BYOK, pricing, batch | Not read | UNVERIFIED | n/a |
| Self-hostable | No; hosted proxy | UNVERIFIED | https://developers.cloudflare.com/ai-gateway/ (2026-12-08) |

## Limits and gotchas
- Cache is exact-match only (no semantic cache found), text and image responses only.
- Under concurrent identical requests the cache is volatile.
- Gateway does not run models; cost still comes from the upstream provider.
- Pricing and BYOK pages not read.

## Run it locally?
No. It is a Cloudflare-hosted service; use [LiteLLM](litellm.md) or Portkey OSS for a self-hosted gateway.

## Pricing
Checked 2026-12-08 · pricing page: https://developers.cloudflare.com/ai-gateway/reference/pricing/
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Core gateway features | proxying, dashboard analytics, caching, rate limiting | "AI Gateway's core features available today are offered for free, and all it takes is a Cloudflare account and one line of code" ("available to use on all plans") | none | VERIFIED | https://developers.cloudflare.com/ai-gateway/reference/pricing/ (2026-12-08) |
| Unified Billing credits | buying provider credits through Cloudflare (instead of your own provider keys) | "A 5% fee is applied to all credits purchased through Unified Billing. For example, a $100 credit purchase will result in a $105 charge." Provider inference "passed through with no markup" | per credit purchase; credit card only (PayPal not supported) | VERIFIED | https://developers.cloudflare.com/ai-gateway/reference/pricing/ (2026-12-08) |
| Legacy Logs storage (gateways created before 2026-09-24) | stored request logs | Workers Free: 100,000 logs total across all gateways; Workers Paid: 10,000,000 logs per gateway (storage limits, not charges) | per log | VERIFIED | https://developers.cloudflare.com/ai-gateway/reference/pricing/ (2026-12-08) |
| Workers Logs ingestion (gateways first created on/after 2026-09-24) | AI Gateway logs written to Workers Logs, measured by data size, not log count | Paid: 50 GB per billing cycle included, then $0.25 per GB; Free: 0.5 GB per day, then ingestion stops | per GB | VERIFIED | https://developers.cloudflare.com/observability/pricing/ (2026-12-08) |
| Workers Logs storage | retained log data | Paid: 10 GB-month per billing cycle included, then $0.10 per GB-month; Free: seven days of retention, not metered | per GB-month | VERIFIED | https://developers.cloudflare.com/observability/pricing/ (2026-12-08) |
| Guardrails | prompt/response safety scan | "Usage is billed as Workers AI token-based inference" using `@cf/meta/llama-guard-3-8b`; rate on the Workers AI pricing page (not read) | per token of scanned text | VERIFIED (mechanism) / UNVERIFIED (rate) | https://developers.cloudflare.com/ai-gateway/reference/pricing/ (2026-12-08) |
| DLP scanning | sensitive-data detection | "free on all plans"; two predefined profiles without a Zero Trust subscription | none | VERIFIED | https://developers.cloudflare.com/ai-gateway/reference/pricing/ (2026-12-08) |
| Logpush export | exporting logs to your storage | "billed according to Logpush pricing, based on the volume of logs exported and transformed" (rate not read) | per volume | VERIFIED (mechanism) / UNVERIFIED (rate) | https://developers.cloudflare.com/ai-gateway/reference/pricing/ (2026-12-08) |
| Workers paid plan fee | account plan | not read | n/a | UNVERIFIED | n/a |

**Modifiers:** none at the gateway: "Inference pricing from providers is passed through with no markup". Cache hits served by the gateway avoid the upstream charge (feature page; no rate). Batch, long-context and region uplifts are the provider's.
**Free tier and credits:** Core features free on all plans; Workers Free log limits above; no free inference credits found.
**Tier gates:** Log storage limits differ by Workers plan (Free vs Paid); full DLP profile set (custom, OCR) only with a Zero Trust subscription that includes DLP. Enterprise: "reach out to your account team to confirm pricing details."
**Limits that act like prices:** Free plan stops ingesting logs at 0.5 GB per day (resets 00:00 UTC); Workers Logs caps: 7 days maximum retention, 5 billion logs per account per day (then a 1% head-based sample), 256 KB maximum log size (VERIFIED, https://developers.cloudflare.com/workers/observability/logs/workers-logs/, 2026-12-08). Gateway rate limiting is user-configured.
**Idle / hidden costs:** Observability pricing "takes effect on December 1, 2026" (a week before this check): accounts that created their first gateway on or after September 24, 2026 pay by ingested GB and stored GB-month, not by log count; the allowance is shared with Workers Logs, Traces, Containers logs and R2 data access logs. Unused allowance does not carry over. Guardrails and Logpush are separate meters.
**Price history (last 12 months):**
| date | change | source |
|---|---|---|
| 2025-12-21 (snapshot; page "Last updated: Nov 10, 2025") vs 2026-12-08 | Persistent logs: "Workers Free 100,000 logs total; Workers Paid 1,000,000 logs total" with overage "N/A" then; now Workers Paid is 10,000,000 logs per gateway (Legacy Logs) | https://web.archive.org/web/20251221230613/https://developers.cloudflare.com/ai-gateway/reference/pricing/ |
| same | Logpush: then "only available on the Workers Paid plan" (Paid plan: 10 million requests / month, +$0.05/million); now "available to all AI Gateway customers", billed per Logpush pricing | same snapshot |
| same | Unified Billing 5% credit fee, DLP free note, Guardrails billed as Workers AI tokens: absent from the Dec 2025 snapshot text, present now | same snapshot |
| before 2026-12-08 (exact date in the window not pinned) | Accounts creating their first gateway on or after 2026-09-24 use Workers Logs priced by GB (Observability pricing "takes effect on December 1, 2026"); page `dateModified` 2026-11-02 | https://developers.cloudflare.com/ai-gateway/reference/pricing/ |
Wayback CDX (from 20251201) shows distinct digests on 20251221, 20260125, 20260129, 20260203, 20260227, 20260406 and more through 20261108; only the 20251221 snapshot content was compared. Intermediate snapshots not read, so intermediate changes are not dated.

## Sources
- https://developers.cloudflare.com/ai-gateway/ (2026-12-08)
- https://developers.cloudflare.com/ai-gateway/usage/providers/ (2026-12-08)
- https://developers.cloudflare.com/ai-gateway/features/caching/ (2026-12-08)
- https://developers.cloudflare.com/ai-gateway/features/rate-limiting/ (2026-12-08)
- https://developers.cloudflare.com/ai-gateway/reference/pricing/ (accessed 2026-12-08)
- https://developers.cloudflare.com/observability/pricing/ (accessed 2026-12-08)
- https://developers.cloudflare.com/workers/observability/logs/workers-logs/ (accessed 2026-12-08)
