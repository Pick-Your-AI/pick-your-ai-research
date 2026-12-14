---
title: LiteLLM
layer: L7
also_layers: []
role: model-api
operated_by: hybrid
license: open-source (MIT, except litellm/enterprise/ under a separate licence)
maturity: GA, actively released (v1.112.3 listed latest on the releases page, 07 Dec; year not shown on page; source https://github.com/BerriAI/litellm/releases, 2026-12-08)
vendor: berriai
---
# LiteLLM
LiteLLM is an open-source AI gateway: a Python SDK plus a self-hosted proxy server that exposes many LLM providers behind one OpenAI-format API, with virtual keys, spend tracking and load balancing. It is developed by BerriAI, which also sells an enterprise edition. It is NOT an inference engine and does not run models; it forwards calls to providers or to your own servers (for example [vLLM](vllm.md)).

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: your own host/container; upstream is any provider or [L8](../layers/l8-inference-server.md) server
- Deploys to: self-hosted (Docker, cloud; README links Render, Railway, AWS, GCP)
- Speaks: [OpenAI-compatible API](openai-compatible-api.md); Anthropic-style `/messages`
- Alternatives (same layer): [Portkey](portkey.md), [OpenRouter](openrouter.md), [Cloudflare AI Gateway](cloudflare-ai-gateway.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| API shapes | Calls "any LLM in OpenAI format"; endpoints listed: `/chat/completions`, `/responses`, `/embeddings`, `/images`, `/audio`, `/batches`, `/rerank`, `/a2a`, `/messages` | VERIFIED | https://github.com/BerriAI/litellm (2026-12-08) |
| Whose models | Third-party; "100+ LLMs", exact provider count not stated | VERIFIED | https://github.com/BerriAI/litellm (2026-12-08) |
| Routing / fallback | README lists load balancing; fallback specifics not read | VERIFIED (load balancing); UNVERIFIED (fallbacks) | https://github.com/BerriAI/litellm (2026-12-08) |
| Access control | Virtual keys, spend tracking, guardrails, admin dashboard | VERIFIED | https://github.com/BerriAI/litellm (2026-12-08) |
| Batch | `/batches` endpoint in provider table | VERIFIED | https://github.com/BerriAI/litellm (2026-12-08) |
| Observability | Callbacks such as Langfuse (see [Langfuse](langfuse.md)), MLflow, Lunary; OpenTelemetry mentioned in release notes | SECONDARY | https://github.com/BerriAI/litellm/releases (2026-12-08) |
| Caching | Not confirmed in README text read | UNVERIFIED | https://github.com/BerriAI/litellm (2026-12-08) |
| Self-hostable | Yes: "Self-hosted"; `uv tool install 'litellm[proxy]'`, default example port 4000 | VERIFIED | https://github.com/BerriAI/litellm (2026-12-08) |
| Licence | MIT (c) 2023 Berri AI; `litellm/enterprise/` governed by its own LICENSE | VERIFIED | https://github.com/BerriAI/litellm/blob/main/LICENSE (2026-12-08) |

## Limits and gotchas
- Release cadence is fast (an LTS line 1.108.27 and 1.112.3 were both tagged 07 Dec); pin versions.
- Enterprise-directory features fall under a separate licence; I did not read which features.
- The proxy docs page (docs.litellm.ai/docs/simple_proxy) failed to load (rate limit): UNVERIFIED, not "unsupported".
- You operate the proxy yourself: database, keys, uptime.

## Run it locally?
Yes. Install the `litellm[proxy]` extra and start it with a model argument, then point OpenAI SDKs at `http://0.0.0.0:4000`. Works in front of local servers.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.litellm.ai/docs/enterprise
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Open-source gateway + SDK | running the proxy / SDK yourself | $0 licence fee. Licence: MIT (c) 2023 Berri AI; `litellm/enterprise/` under a separate licence. You pay the upstream provider directly and the host that runs the proxy (and its database) | none; LiteLLM does not mark up tokens (no such fee found) | VERIFIED | https://github.com/BerriAI/litellm/blob/main/LICENSE (2026-12-08) |
| Enterprise licence | licence key on the same gateway image (SSO, audit logs, delegated admin roles, multi-region deployment, support SLAs) | contact sales: "Pricing is based on usage. Contact us for a quote tailored to your team." No list price, no unit (users, requests or spend) stated | quote | VERIFIED | https://docs.litellm.ai/docs/enterprise (2026-12-08) |
| SSO seats | Admin UI single sign-on | "SSO is free for up to 5 users; beyond that, an Enterprise license is required." | per user; free up to 5 | VERIFIED | https://docs.litellm.ai/docs/enterprise (2026-12-08) |
| Enterprise via marketplace | purchase channel | "Enterprise license through AWS Marketplace or Azure Marketplace, or directly by invoice." | n/a | VERIFIED | https://docs.litellm.ai/docs/enterprise (2026-12-08) |
Hosted (managed) LiteLLM: the page describes Enterprise as "self-hosted in your cloud"; no separate hosted per-request plan was read (UNVERIFIED that none exists).

**Modifiers:** none at the gateway; batch, cache and long-context rates are the upstream provider's (LiteLLM tracks spend per virtual key using the provider price table, which it syncs "from GitHub on demand or on a schedule").
**Free tier and credits:** "free 30-day trial" of the Enterprise licence (VERIFIED, https://docs.litellm.ai/docs/enterprise, 2026-12-08). OSS has no usage cap.
**Tier gates:** Enterprise-only per the page: SSO and SCIM beyond 5 users, audit logs, delegated admin roles per team, multi-region deployment, support SLAs. Positioned "For teams with 100+ users or 10+ production AI use cases".
**Limits that act like prices:** none imposed by the licence; budgets and rate limits per virtual key are features you set yourself.
**Idle / hidden costs:** your own compute for the proxy, a database for keys and spend logs, and ops time; the gateway adds no per-call fee.
**Price history (last 12 months):** not checked: Wayback CDX for https://docs.litellm.ai/docs/enterprise lists snapshots from 20251209 onward with changing digests; snapshot content fetch failed (archive.org connection error), so no comparison was made.

## Sources
- https://github.com/BerriAI/litellm (2026-12-08)
- https://github.com/BerriAI/litellm/blob/main/LICENSE (2026-12-08)
- https://github.com/BerriAI/litellm/releases (2026-12-08)
- https://docs.litellm.ai/ (not read; fetch failed 2026-12-08)
- https://docs.litellm.ai/docs/enterprise (accessed 2026-12-08)
