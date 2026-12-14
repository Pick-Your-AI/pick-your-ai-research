---
title: Portkey AI Gateway
layer: L7
also_layers: []
role: model-api
operated_by: hybrid
license: open-source (MIT) gateway; hosted app and enterprise edition are proprietary
maturity: GA; v1.15.2 latest on releases page, dated "12 Jan" (year not shown) (https://github.com/Portkey-AI/gateway/releases, 2026-12-08)
vendor: portkey
---
# Portkey AI Gateway
Portkey is an AI gateway sold two ways: an MIT-licensed open-source gateway you can self-host, and a hosted "Portkey Cloud" plus a closed-source enterprise edition adding observability, prompt management and governance. Run by Portkey, Inc. It is NOT a model host; it routes to providers. Acquisition status as of Dec 2026: unknown (the README mentions a Series A, which is funding, not acquisition; the portkey.ai blog could not be read).

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: Node/Docker/Cloudflare Workers etc. (self-host) or Portkey Cloud
- Deploys to: self-hosted, hosted, or private enterprise deployment
- Speaks: [OpenAI-compatible API](openai-compatible-api.md)
- Alternatives (same layer): [LiteLLM](litellm.md), [OpenRouter](openrouter.md), [Cloudflare AI Gateway](cloudflare-ai-gateway.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| API shapes | OpenAI-compatible unified API across providers; Anthropic-format endpoint not checked | VERIFIED (OpenAI) / UNVERIFIED (Anthropic) | https://github.com/Portkey-AI/gateway (2026-12-08) |
| Whose models | Third-party; README counts are inconsistent (250+, 1,600+, "45+ providers") | VERIFIED (inconsistent) | https://github.com/Portkey-AI/gateway (2026-12-08) |
| Routing / fallback | Fallbacks, retries up to 5 with backoff, weighted load balancing, timeouts, conditional routing | VERIFIED | https://github.com/Portkey-AI/gateway (2026-12-08) |
| Guardrails | "40+" / "50+" guardrails (README wording differs); PII redaction listed under Enterprise | VERIFIED | https://github.com/Portkey-AI/gateway (2026-12-08) |
| Caching | Simple caching; semantic caching marked enterprise/hosted (README ambiguous) | VERIFIED | https://github.com/Portkey-AI/gateway (2026-12-08) |
| Observability | Local console at `localhost:8787/public/`; Prometheus metrics added in v1.14.0; logging/tracing/analytics asterisked as hosted app | VERIFIED | https://github.com/Portkey-AI/gateway/releases (2026-12-08) |
| Batch | Not checked | UNVERIFIED | n/a |
| Self-hostable | Yes (`npx @portkey-ai/gateway`, Docker, Node, Cloudflare); MIT licence | VERIFIED | https://github.com/Portkey-AI/gateway/blob/main/LICENSE (2026-12-08) |

## Limits and gotchas
- Many headline features (logs, observability, prompt management) are hosted-only; the OSS gateway is the routing core.
- A "Gateway 2.0" pre-release merging enterprise gateway code into open source is mentioned on a 2.0.0 branch; not verified.
- portkey.ai docs failed to load (rate limit): UNVERIFIED, not "unsupported".

## Run it locally?
Yes: `npx @portkey-ai/gateway` serves on port 8787 with a local console; Docker also supported.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.portkey.ai/docs/product/product-feature-comparison.md (https://portkey.ai/pricing now redirects to a Palo Alto Networks "Prisma AIRS AI Gateway" page with no prices; the docs say "Portkey is now PRISMA AIRS AI Gateway")
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Open source gateway | self-hosted routing core | $0; MIT licence; requests "No Limit" | none | VERIFIED | https://docs.portkey.ai/docs/product/product-feature-comparison.md (2026-12-08) |
| Dev plan: requests per month | logged gateway requests on the hosted app | "Dev (Free Forever)": 10K requests per month; "No Overage Allowed" | per month | VERIFIED | https://docs.portkey.ai/docs/product/product-feature-comparison.md (2026-12-08) |
| Pro plan: base | hosted plan fee | "Pro ($49/Month)": 100K requests per month included | per month | VERIFIED | https://docs.portkey.ai/docs/product/product-feature-comparison.md (2026-12-08) |
| Pro plan: overage | requests above 100K | "$9/Month for Every 100K Up to 3M Requests" | per block of 100K, up to 3M requests | VERIFIED | https://docs.portkey.ai/docs/product/product-feature-comparison.md (2026-12-08) |
| Enterprise | requests, deployment (managed SaaS or hybrid), compliance | "Custom" (requests per month "Custom"; overage "Custom Pricing"); contact sales via Palo Alto Networks | contract | VERIFIED | https://docs.portkey.ai/docs/product/product-feature-comparison.md (2026-12-08) |
| Log retention | how long request logs are stored | Dev 3 Days; Pro 30 Days; Enterprise Custom | per plan | VERIFIED | https://docs.portkey.ai/docs/product/product-feature-comparison.md (2026-12-08) |
The unit that the quotas count is "Requests per Month"; the page does not say whether cached, failed or retried calls count (UNVERIFIED). Token costs are the upstream provider's; Portkey adds no per-token fee on these plans (none stated).

**Modifiers:** none at the gateway. Simple cache TTL: Dev "1 Day TTL"; Pro and Enterprise "Unlimited TTL". Semantic caching: not on Dev (cell blank in the table; check-marks do not render in the text, so other gating is UNVERIFIED).
**Free tier and credits:** Dev plan "Free Forever", 10K requests per month, 3 days of log retention, up to 3 prompt templates; the docs call it "a generous free tier (10k requests/month)".
**Tier gates:** Prompt templates: Dev "Upto 3 Templates", Pro and Enterprise "Unlimited". LLM key management with budgeting and rate limiting is listed under Enterprise. Advanced RBAC and team management: Enterprise "(Advanced)". SSO, SCIM, audit logs, BAA, VPC hosting, private tenancy: rows in the comparison table whose plan cells did not render in the text read (UNVERIFIED which plan). Air-gapped deployment: "no longer offered for new deployments".
**Limits that act like prices:** Dev hard cap of 10K requests per month ("No Overage Allowed"); Pro auto-overage capped at 3M requests per month ($9 per 100K block above 100K, so 3M requests costs $49 + 29 x $9 = $310, CALCULATED: (3,000,000 - 100,000) / 100,000 = 29 blocks).
**Idle / hidden costs:** logs older than the retention period are gone (3 or 30 days); self-hosting the OSS gateway costs your own compute; a managed Enterprise plan has "Predictable pricing model" but no number published.
**Price history (last 12 months):** plan prices not compared (Wayback CDX for https://portkey.ai/pricing lists snapshots from 20251210035829 onward; snapshot content fetch failed with an archive.org connection error). Ownership change visible today: portkey.ai/pricing redirects to Palo Alto Networks (Prisma AIRS AI Gateway "generally available starting July 16, 2026", per https://www.paloaltonetworks.com/ai-security/ai-gateway, accessed 2026-12-08).

## Sources
- https://github.com/Portkey-AI/gateway (2026-12-08)
- https://github.com/Portkey-AI/gateway/blob/main/LICENSE (2026-12-08)
- https://github.com/Portkey-AI/gateway/releases (2026-12-08)
- https://portkey.ai/docs (not read; failed 2026-12-08)
- https://docs.portkey.ai/docs/product/product-feature-comparison.md (accessed 2026-12-08)
- https://portkey.ai/pricing (accessed 2026-12-08; redirects to https://www.paloaltonetworks.com/ai-security/ai-gateway)
