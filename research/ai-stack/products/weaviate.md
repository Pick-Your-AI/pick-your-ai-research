---
title: Weaviate
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source core (BSD-3-Clause) plus source-available enterprise code in the `wl` directory (Weaviate License, enterprise licence key)
maturity: GA (latest GitHub release v1.41.2, published 2026-12-08)
vendor: weaviate
---
# Weaviate

Weaviate is a vector database written in Go that stores objects together with their vectors and serves vector, keyword (BM25) and hybrid search, plus built-in RAG and reranking calls. It is developed by Weaviate BV. You can run the server yourself (Docker, Kubernetes) or use Weaviate Cloud, which the vendor operates, hence `operated_by: hybrid`. It is not an embedding model host of its own (it calls model providers or a local inference container through modules) and it is not an agent framework. Name and status checked 2026-12-08: the repository is active (last push 2026-12-08) and not archived.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: Linux containers; [Docker](docker.md), [Kubernetes](kubernetes.md)
- Deploys to: self-hosted (Docker/Kubernetes, AWS and GCP marketplace listings), Weaviate Cloud
- Speaks: REST, gRPC, GraphQL, and (preview) [MCP](mcp.md)
- Alternatives (same layer): [Qdrant](qdrant.md), [Milvus](milvus.md), [Chroma](chroma.md), [pgvector](pgvector.md), [LanceDB](lancedb.md), [Pinecone](pinecone.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Deployment modes | Docker, Kubernetes, Weaviate Cloud; AWS and GCP marketplace guides. An embedded in-process mode was not found in the README. | VERIFIED | https://raw.githubusercontent.com/weaviate/weaviate/main/README.md (2026-12-08) |
| Index types | `vectorIndexType` is `hnsw` (default), `flat`, `dynamic` (flat that converts to HNSW past a size threshold) or `hfresh` (cluster-based, HNSW over centroids). Docs flag dynamic as experimental from v1.25. | VERIFIED | https://raw.githubusercontent.com/weaviate/docs/main/docs/weaviate/config-refs/indexing/vector-index.mdx (2026-12-08) |
| Hybrid / keyword search | Vector similarity combined with BM25 keyword search in one query; also generative (RAG) and rerank APIs. | VERIFIED | https://raw.githubusercontent.com/weaviate/weaviate/main/README.md (2026-12-08) |
| Filtering | Filters combined with vector and keyword search (docs page "search/filters" linked from README; operators not read). | VERIFIED (existence only) | https://raw.githubusercontent.com/weaviate/weaviate/main/README.md (2026-12-08) |
| Vectorizers / modules | Automatic vectorization at import via integrated model providers (OpenAI, Cohere, HuggingFace, Google and others) or local containers such as `text2vec-model2vec`; or bring pre-computed vectors (`self_provided`). | VERIFIED | https://raw.githubusercontent.com/weaviate/weaviate/main/README.md (2026-12-08) |
| Compression, multi-tenancy | Vector quantization and multi-vector encoding; multi-tenancy, replication, horizontal scaling, RBAC, per-collection object TTL. | VERIFIED | https://raw.githubusercontent.com/weaviate/weaviate/main/README.md (2026-12-08) |
| Licence | LICENSE: code outside the `wl` directory is BSD-3-Clause (file LICENSE-BSD); code inside `wl/` is "Copyright Weaviate BV 2026-present", available only under a separate enterprise licence, enabled by licence key. GitHub reports the repo licence as NOASSERTION (mixed). The date the `wl` directory was introduced was not found. | VERIFIED | https://raw.githubusercontent.com/weaviate/weaviate/main/LICENSE (2026-12-08) |
| MCP server | Built into the main binary as a preview from v1.37.1; enable with `MCP_SERVER_ENABLED=true`; served at `/v1/mcp` on the REST port; uses API-key auth and RBAC. Tools: `weaviate-collections-get-config`, `weaviate-tenants-list`, `weaviate-query-hybrid`, `weaviate-objects-upsert`. The earlier standalone `mcp-server-weaviate` repo is deprecated. | VERIFIED | https://raw.githubusercontent.com/weaviate/mcp-server-weaviate/main/README.md (2026-12-08) |
| Max dimensions, free tier | Not read; Weaviate Cloud pages were unreachable (fetch rate-limited). | UNVERIFIED | https://docs.weaviate.io/cloud (2026-12-08) |

## Limits and gotchas
- Licence is mixed: the open-source part is BSD-3-Clause, but features under `wl/` need an enterprise licence key. Check which features you rely on before assuming everything is free.
- The MCP server is a preview and exists only in v1.37.1 or later; the old standalone MCP repo is no longer maintained.
- Weaviate Cloud free/sandbox limits and the maximum vector dimension are unknown in this page.
- Hybrid search fusion details (algorithms, weights) were not read here.
- Vectorizer modules that call a hosted provider send your text to that provider.

## Run it locally?
Yes. The README gives a `docker-compose.yml` running image `cr.weaviate.io/semitechnologies/weaviate` on ports 8080 (REST) and 50051 (gRPC) with an optional local embedding container, then `weaviate.connect_to_local()` from the Python client. It also lists a Kubernetes install.

## Pricing
Checked 2026-12-08 · pricing page: https://weaviate.io/pricing . Self-hosted open-source core is free (BSD-3-Clause; `wl/` enterprise code needs a licence key, price not published). Weaviate Cloud below. Rates on the page are "from" prices that vary by index type, compression and region; exact rates are in the Cloud console "Running Costs" module (not loaded).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Vector dimensions | total stored dimensions (objects x dims), i.e. the vector index held for search | Flex "from $0.00465 / 1M"; Premium Shared "from $0.003875 / 1M"; Premium Dedicated "from $0.002718 / 1M" (page does not print the time unit; read as per month, not confirmed) | "Vector dimension pricing varies by index type, compression method, and region." | VERIFIED (number) / UNVERIFIED (time unit) | https://weaviate.io/pricing (2026-12-08) |
| Storage | object data stored | Flex "from $0.12 / GiB"; Premium Shared "from $0.10 / GiB"; Dedicated "from $0.33 / GiB" (time unit not printed) | per GiB | VERIFIED | https://weaviate.io/pricing (2026-12-08) |
| Backup | backup retention | Flex "from $0.03036/ GiB"; Premium Shared "from $0.021 / GiB"; Dedicated "from $0.014 / GiB" | Backup retention 7 days Free, 30 days Flex, 45 days Premium Shared (per comparison table) | VERIFIED | https://weaviate.io/pricing (2026-12-08) |
| Weaviate Embeddings | hosted embedding tokens | "$0.025 / 1M tokens" (Arctic-embed-m-v1.5), "$0.040 / 1M tokens" (m-v2.0), "$0.065 / 1M tokens" (ColModernVBERT) | per token | VERIFIED | https://weaviate.io/pricing (2026-12-08) |
| Query Agent | natural-language-to-query requests | "Free to try - 1,000 requests / month"; "$30 / organization - monthly plan", "4,000 requests included", "Unlimited additional requests, usage-based" (additional rate not printed) | per request | VERIFIED | https://weaviate.io/pricing (2026-12-08) |
| Data transfer | egress | "Free for promotional period" | "Weaviate may introduce charges in future with advance notice." | VERIFIED | https://weaviate.io/pricing (2026-12-08) |
| Minimum | monthly spend | Flex "$45 / month"; Premium "Contact sales for more information" | per month | VERIFIED | https://weaviate.io/pricing (2026-12-08) |

**Modifiers:** Cost Optimized profile (HFresh index, auto compression) vs Performance Optimized (HNSW, RQ-8 compression) change the dimension rate; cloud provider and region: "list prices for all vector-dimension rates vary by cloud provider and region". Premium is a prepaid contract, shared or dedicated; no batch/cache modifiers.
**Free tier and credits:** Free sandbox, "$0 /mo": "100,000 objects · 1 GB memory · 10 GB disk", 1 collection, up to 3 tenants, Embeddings 2,000 req/day, Query Agent 1,000 req/mo, 1 database per user, AWS only, availability "Best effort". Inactivity expiry: not found on the page (UNVERIFIED).
**Tier gates:** Flex: shared cloud, RBAC, 99.5% uptime, 30-day backups, next-business-day Sev 1; Premium: prepaid commitment, shared or dedicated, up to 99.95%, 1-hour Sev 1, HIPAA (Enterprise Cloud on AWS), PrivateLink, customer-key encrypted volumes, SSO/SAML (per the plan comparison; cell-level checkmarks not machine-readable, so treat gates as UNVERIFIED beyond the SLA rows).
**Limits that act like prices:** Free: 100,000 objects hard limit; Query Agent rate limit 1,000 req/mo Free, 30,000 req/mo Flex, unlimited Premium; Flex monthly minimum "$45 / month".
**Idle / hidden costs:** the $45 minimum applies even if the database is idle; storage and backup accrue continuously; data transfer is free only "for a limited promotional period".
**Price history (last 12 months):** substantial changes (VERIFIED-ARCHIVE, raw snapshots of https://weaviate.io/pricing read as text on 2026-12-08; the 2026-03-08 and 2026-06-17 snapshots are 1,867-byte shells with no prices; units are printed without a time unit, as on today's page).
- 2025-12-09 baseline | plans "Free Trial" ("Free 14-day trial, then pay-as-you-go"), "Flex Starts at $45 /mo", "Plus Starts at $280 /mo" (prepaid, shared or dedicated), "Premium"; vector dimensions Flex "from $0.000745 / 1M", Plus and Premium "from $0.000327 / 1M"; storage Flex "from $0.255 / GiB", Plus and Premium "from $0.2125 / GiB"; backup Flex "from $0.0264 / GiB", Plus and Premium "from $0.022 / GiB"; Embeddings "$0.025 / 1M tokens" (Arctic-embed-m-v1.5), "$0.040 / 1M tokens" (m-v2.0) | http://web.archive.org/web/20251209040601/https://weaviate.io/pricing
- between 2025-12-09 and 2026-09-14 (snapshots in between carry no prices) | Free Trial (14 days) -> "Free Forever $0 /mo" ("Always free", 1 cluster per user, Query Agent 1,000 req/mo); Plus plan ($280/mo) no longer listed; Premium "Starts at $400 /mo" (Prepaid contract); Flex still "Starts at $45 /mo"; vector dimensions Flex $0.000745 -> "$0.00465 / 1M", Premium shared "$0.003875 / 1M", Premium dedicated "$0.002718 / 1M" (the dimension unit/definition may have changed - the page does not say); storage Flex $0.255 -> "$0.12 / GiB", Premium shared "$0.10 / GiB", dedicated "$0.1505 / GiB"; backup Flex "$0.0264 / GiB" (unchanged), Premium shared "$0.0042", dedicated "$0.0063"; Embeddings $0.025 / $0.040 per 1M tokens unchanged, ColModernVBERT "$0.065 / 1M tokens" added | http://web.archive.org/web/20260914111256/https://weaviate.io/pricing
- between 2026-09-14 and 2026-12-08 (no snapshot) | differences between that snapshot and today's page: storage dedicated "$0.1505" -> "from $0.33 / GiB"; backup Flex "$0.0264" -> "$0.03036 / GiB", Premium shared "$0.0042" -> "$0.021", dedicated "$0.0063" -> "$0.014"; Premium minimum "$400 / month" -> "Contact sales for more information"; Query Agent paid plan "$30 / organization" appears; vector dimension rates ($0.00465 / $0.003875 / $0.002718) and storage Flex $0.12 / shared $0.10 unchanged. Effective dates unknown.

### Worked scenarios (model tokens excluded; Flex plan, "from" prices, unit read as per month; index = 1M objects x 1536 dims)
Dimensions = 1,000,000 x 1,536 = 1,536 million. No per-query meter appears on the page, so queries add nothing.
- S1 (20 queries): $0 incremental; bill is the plan minimum, $45/month (Flex). CALCULATED.
- S2 (2,000 queries, 1 month): dimensions 1,536 x $0.00465 = $7.14; storage assuming vectors only, 6.144 GB (5.72 GiB) x $0.12 = $0.69; total about $7.83, below the minimum, so $45. (Free sandbox cannot hold it: 100,000-object cap.) CALCULATED, rate unit UNVERIFIED.
- S3 (120,000 queries): same $7.83 usage, so $45. If the Query Agent is used: 4,000 requests included in the $30 plan, extra usage-based (rate not printed). CALCULATED.
- S4: no seat price on page; same as S3 ($45), Premium n/a (contact sales).

## Sources
- https://weaviate.io/pricing (2026-12-08)
- https://raw.githubusercontent.com/weaviate/weaviate/main/README.md (2026-12-08)
- https://raw.githubusercontent.com/weaviate/weaviate/main/LICENSE (2026-12-08)
- https://raw.githubusercontent.com/weaviate/docs/main/docs/weaviate/config-refs/indexing/vector-index.mdx (2026-12-08)
- https://raw.githubusercontent.com/weaviate/mcp-server-weaviate/main/README.md (2026-12-08)
- https://api.github.com/repos/weaviate/weaviate (release v1.41.2, 2026-12-08)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251209040601/https://weaviate.io/pricing ; http://web.archive.org/web/20260914111256/https://weaviate.io/pricing
