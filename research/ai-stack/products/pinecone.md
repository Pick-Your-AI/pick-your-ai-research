---
title: Pinecone
layer: L5
also_layers: []
role: supporting-service
operated_by: provider-managed
license: proprietary (closed-source managed service; client SDKs separate, licence not checked)
maturity: GA (managed service; docs show API version 2026-07, read 2026-12-08)
vendor: pinecone
---
# Pinecone

Pinecone is a managed vector database. It is operated by Pinecone Systems, Inc.; you call it over an API with a key. Developers use it to store embeddings and documents and to run semantic, keyword (BM25) and sparse-vector search for RAG and agent memory. It is not open source, it is not an embedding or LLM provider in the general sense (it only hosts a catalogue of embedding and rerank models for use with its own indexes), and the database is not something you install. Name, owner and status checked 2026-12-08: still "Pinecone"; docs now describe a product family of Pinecone Database, Pinecone Assistant and Pinecone Nexus.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: provider's cloud infrastructure (clouds and regions: see the index-configuration docs; Starter is AWS us-east-1 only)
- Deploys to: managed cloud only for the database; a BYOC deployment is documented for Pinecone Nexus (not the database)
- Speaks: REST/SDKs, [MCP](mcp.md) (stdio server and an Assistant MCP endpoint)
- Alternatives (same layer): [Weaviate](weaviate.md), [Qdrant](qdrant.md), [Milvus](milvus.md), [Chroma](chroma.md), [pgvector](pgvector.md), [LanceDB](lancedb.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Deployment modes | Serverless indexes on Pinecone's cloud; Starter plan indexes must be in AWS `us-east-1`, higher plans can pick other supported regions. No self-host option found for the database. | VERIFIED | https://docs.pinecone.io/reference/api/database-limits/object-limits.md (2026-12-08) |
| Index model | New indexes are "document indexes" with a schema mixing `dense_vector`, `sparse_vector` and `full_text_search` string fields; "legacy vector indexes" (dimension/metric) still work. As of API `2026-07`, `POST /indexes` is schema-only. | VERIFIED | https://docs.pinecone.io/guides/index-data/indexing-overview.md (2026-12-08) |
| Index types (HNSW, IVF, DiskANN) | Not user-selectable in the pages read; algorithm is not named there. Treat as unknown. | UNVERIFIED | https://docs.pinecone.io/guides/index-data/indexing-overview.md (2026-12-08) |
| Hybrid / keyword search | BM25 full-text with Lucene query syntax; sparse-vector search; ranking chosen per query with `score_by`; hybrid guide combines keyword and dense signals, often with reranking. | VERIFIED | https://docs.pinecone.io/guides/index-data/indexing-overview.md (2026-12-08) |
| Filtering | Metadata filters: `$eq $ne $gt $gte $lt $lte $in $nin $exists $and $or $not`; flat JSON metadata only, 40 KB per record; `$in` arrays up to 10,000 values. | VERIFIED | https://docs.pinecone.io/guides/index-data/indexing-overview.md (2026-12-08) |
| Integrated embedding / rerank | A schema field can declare `embed` or `sparse_embed` so Pinecone embeds text on upsert and query with a hosted model; hosted sparse model `pinecone-sparse-english-v0`; MCP exposes `rerank-documents`. | VERIFIED | https://docs.pinecone.io/guides/index-data/indexing-overview.md , https://docs.pinecone.io/guides/operations/mcp-server.md (2026-12-08) |
| MCP server | Official `@pinecone-database/mcp` (run with `npx`, needs API key). Tools: `search-docs`, `list-indexes`, `describe-index`, `describe-index-stats`, `create-index-for-model`, `upsert-records`, `search-records`, `cascading-search`, `rerank-documents`. Supports only integrated-embedding indexes. Each Assistant also gets an MCP server (managed endpoint or self-hosted Docker). | VERIFIED | https://docs.pinecone.io/guides/operations/mcp-server.md (2026-12-08) |
| Free tier and limits | Starter: 1 project, 2 users, 5 serverless indexes, 2 GB storage per org, 100 namespaces per index. Builder: 10 indexes, 10 GB. Standard/Enterprise: 100,000 / 1,000,000 namespaces. Sparse vectors: max 2048 non-zero values, `top_k` max 10,000. | VERIFIED | https://docs.pinecone.io/reference/api/database-limits/object-limits.md (2026-12-08) |
| Max dense dimensions | Not read this session. | UNVERIFIED | https://docs.pinecone.io/reference/api/database-limits.md (2026-12-08) |
| Licence | Service is proprietary; SPDX not applicable. SDK licences not checked. | UNVERIFIED | https://docs.pinecone.io (2026-12-08) |

## Limits and gotchas
- Cloud-only: no self-hosted database was found in the docs read. A "Pinecone Local" emulator could not be confirmed (the guessed docs path returned Page Not Found), so its existence is UNVERIFIED here.
- The docs index lists "Pinecone Nexus" with a BYOC quickstart; that is a separate product from the database.
- The legacy/document index split and API version `2026-07` change how indexes are created; older tutorials may not match.
- The MCP server works only with integrated-embedding indexes, so bring-your-own-vector indexes are not reachable from it.
- Pinecone Assistant (managed RAG for chat/agents) is a separate product in the same account; its details were not read beyond the docs index and the MCP page.

## Run it locally?
No for the database as documented: it is a managed service. Use the Starter plan for development. An official local emulator may exist but was not verified (see above). The MCP server runs locally via `npx` but still talks to the cloud API.

## Pricing
Checked 2026-12-08 · pricing page: https://www.pinecone.io/pricing/ (page footer: "Updated November 2026"; cost mechanics: https://docs.pinecone.io/guides/manage-cost/understanding-cost.md). Model/LLM tokens are not involved; Assistant, embedding and rerank are separate meters (not tabulated except where noted). Rates below are the Standard plan (US list; Pinecone gives a range by cloud and region); Enterprise rates are higher and listed in the Modifiers line.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Read unit (RU) | query, fetch, list, full-text search | "$16-$18 per million (varies by cloud and region)" (Standard) | Query: "1 RU for every 1 GB of namespace size, with a minimum of 0.25 RUs per query"; fetch 1 RU per 10 records (min 1); list 1 RU per request (up to 100 IDs). `top_k`, `include_metadata`, `include_values` "don't affect query cost" | VERIFIED | https://www.pinecone.io/pricing/ , https://docs.pinecone.io/guides/manage-cost/understanding-cost.md (2026-12-08) |
| Write unit (WU) | upsert, update, delete | "$4-$4.50 per million (varies by cloud and region)" (Standard) | Upsert "1 WU for each 1 KB of the request, with a minimum of 5 WUs per request"; update/delete also min 5 WU; a modifying upsert also bills 1 WU per KB of the existing record; namespace delete 5 WU | VERIFIED | same (2026-12-08) |
| Storage | size of all records across namespaces | "$0.33/GB/mo" | Size = records x (ID bytes + metadata bytes + dims x 4 bytes + sparse non-zeros x 8 bytes). 1M x 1536-dim, 8-byte ID, no metadata = 1,000,000 x (8 + 6,144) = 6.152 GB (CALCULATED from the doc formula) | VERIFIED | same (2026-12-08) |
| Egress | bytes returned by reads (query, fetch, list, search) | "$0.10/GB" beyond allowance | 1 GB (Starter), 10 GB (Builder), 100 GB (Standard, Enterprise) included per month | VERIFIED | https://docs.pinecone.io/guides/manage-cost/understanding-cost.md (2026-12-08) |
| Import from object storage | bulk load, billed by size read even if records fail | "$0.25 per GB" | by size of records read | VERIFIED | https://www.pinecone.io/pricing/ (2026-12-08) |
| Backup storage / restore | static copy of an index | "$0.10/GB/mo" backup; "$0.15 per GB" restore | by index size; cross-region restore adds "Cross-region transfer pricing" per GB | VERIFIED | https://www.pinecone.io/pricing/ (2026-12-08) |
| Embedding tokens (integrated) | hosted embedding on upsert/query | e.g. "$0.08/M tokens" for some models; range "$0.02-$0.022/M" to "$0.20/M tokens" by model/location | per token | VERIFIED | https://www.pinecone.io/pricing/ (2026-12-08) |
| Rerank | hosted reranking | "$2/1k requests" or "$2/1k rerank units" (model-dependent) | per request / rerank unit | VERIFIED | https://www.pinecone.io/pricing/ (2026-12-08) |
| Assistant (separate product) | storage, input/output/context tokens | "$3/GB/mo" storage; "$8 per million" input; "$15 per million" output; "$5 per million" context processed | see https://docs.pinecone.io/guides/assistant/pricing-and-limits.md (not read) | VERIFIED | https://www.pinecone.io/pricing/ (2026-12-08) |

**Modifiers:** Enterprise rates: WU "$6-$6.75 per million", RU "$24-$27 per million (varies by cloud and region)", storage "$0.33/GB/mo". Region/cloud changes WU and RU rate (ranges above); Starter is AWS us-east-1 only. Dedicated Read Nodes (Standard+): "aren't subject to read unit limits" (DRN price not on the page read; UNVERIFIED). Committed-use contracts: "The larger your usage commitment, the bigger the discounts and support you unlock"; prepaid credits $8,000-$25,000, usage beyond billed at list. No batch/cache/priority multipliers found.
**Free tier and credits:** Starter $0/month: up to 2 GB storage, 2M WU/mo, 1M RU/mo, 1 GB egress/mo, 5 indexes, AWS us-east-1 only. Standard: "3 week trial includes $300 credits". Promo through 2026-12-31: embedding token allowances doubled (https://docs.pinecone.io/reference/api/database-limits/rate-limits.md, 2026-12-08), reverting 2027-01-01.
**Tier gates:** Builder $20/month flat (up to 10 GB, 5M WU, 2M RU, 10 GB egress, 10 indexes per project); Standard adds Dedicated Read Nodes, import, backup/restore, RBAC, SSO (SAML 2.0), HIPAA add-on ($190/month, 6-month minimum, "the HIPAA compliance add-on is $190 per month"); Enterprise adds BYOC, Private Endpoints, Customer Managed Encryption Keys, Audit Logs, SCIM, 99.95% uptime SLA "with annual commitment", HIPAA included. Support: free; Developer/Pro support are add-ons, Pro included on Enterprise.
**Limits that act like prices:** Minimum usage "Starter $0/month, Builder $20/month (flat), Standard $50/month, Enterprise $500/month"; below it you still pay the minimum ("your total for the month is $50"). Builder: usage beyond limits "is blocked rather than billed"; Starter/Builder reads past the egress allowance return `RESOURCE_EXHAUSTED` (429). Per-namespace rate limits are the same on all plans (query 100 requests/s per namespace). Per-query RU cost grows linearly with namespace size, so one big namespace makes every query cost more.
**Idle / hidden costs:** Storage and backups bill monthly while idle; minimum monthly spend applies even at zero traffic; egress on every read response (IDs and scores count); failed imports still billed; upsert that overwrites bills the old record too. Starter inactivity pausing/deletion: not found in the pages read (UNVERIFIED).
**Price history (last 12 months):** (VERIFIED-ARCHIVE, raw snapshots of https://www.pinecone.io/pricing/ read as text on 2026-12-08). Today's page says "Updated November 2026", and the Builder plan is marked "NEW" on it.
- 2025-12-12 baseline | plans Starter / Standard / Enterprise only (no Builder); Standard "3 week trial, $300 credit", "$50/month minimum usage"; Enterprise "$500/month minimum usage"; Starter "Up to 2 GB" storage, "Up to 2M/mo" write units, "Up to 1M/mo" read units; Standard storage "$0.33/GB/mo", write units "$4 per million", read units "$16 per million"; Enterprise write "$6 per million", read "$24 per million"; "Import from object storage $1 per GB"; backups "$0.10/GB/mo", restore "$0.15 per GB"; Assistant "$3/GB/mo", "$8 per million" input, "$15 per million" output | http://web.archive.org/web/20251212234241/https://www.pinecone.io/pricing/
- 2026-03-10 | same rates as 2025-12-12 (Standard $50/month min, Enterprise $500/month min, $0.33/GB/mo, $4 / $16 per million WU / RU, import $1 per GB); Builder still not listed | http://web.archive.org/web/20260310163835/https://www.pinecone.io/pricing/
- between 2026-03-10 and 2026-12-08 (not narrowed: the 2026-06-09 snapshot is a 1,867-byte shell and the 2026-09-09 snapshot is empty, no prices) | Builder plan ("$20 flat" per the scenarios below) added (not on the page on 2025-12-12 or 2026-03-10); Standard read units "$16 per million" -> "$16-$18 per million (varies by cloud and region)"; write units "$4 per million" -> "$4-$4.50 per million (varies by cloud and region)"; import from object storage "$1 per GB" -> "$0.25 per GB"; storage $0.33/GB/mo, backups $0.10/GB/mo, restore $0.15 per GB, Assistant $3/GB/mo, $8 / $15 per million unchanged; Standard $50/month minimum unchanged | http://web.archive.org/web/20260609020149/https://www.pinecone.io/pricing/ (shell, no prices)

### Worked scenarios (model tokens excluded; index = 1M x 1536-dim, 8-byte IDs, no metadata = 6.152 GB; one namespace; Standard plan, RU $16-$18/M, storage $0.33/GB/mo)
Storage size used: 6.152 GB (the doc formula, vectors only) rather than 1 GB of source text, because Pinecone bills the vector index.
- S1 (20 queries): RU = 20 x 6.152 = 123.04 RU; usage = 123.04 x $16/1M = $0.0020 (to $0.0022 at $18/M). CALCULATED. Plan floor: Standard $50/month minimum (storage not included in S1).
- S2 (2,000 queries + one month storage): RU = 2,000 x 6.152 = 12,304 RU = $0.197-$0.221; storage = 6.152 x $0.33 = $2.03; usage $2.23-$2.25; billed $50 (Standard minimum). On Builder: $20 flat (6.15 GB < 10 GB; 12,304 RU < 2M). Starter cannot hold it (2 GB cap). CALCULATED.
- S3 (120,000 queries/month): RU = 120,000 x 6.152 = 738,240 RU = $11.81-$13.29; + storage $2.03 = $13.84-$15.32; billed $50 on Standard (minimum); Builder $20 flat (738,240 < 2M RU). Starter: no (storage cap). CALCULATED.
- S4 (+10 seats): no per-seat price on the page read; same as S3: $50 Standard / $20 Builder (Builder includes "Multiple projects and users"). CALCULATED.

## Sources
- https://www.pinecone.io/pricing/ (2026-12-08), pricing page (VERIFIED)
- https://docs.pinecone.io/guides/manage-cost/understanding-cost.md (2026-12-08)
- https://docs.pinecone.io/reference/api/database-limits/rate-limits.md (2026-12-08)
- https://docs.pinecone.io/llms.txt (2026-12-08), VERIFIED product list
- https://docs.pinecone.io/guides/index-data/indexing-overview.md (2026-12-08)
- https://docs.pinecone.io/reference/api/database-limits/object-limits.md (2026-12-08)
- https://docs.pinecone.io/guides/operations/mcp-server.md (2026-12-08)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251212234241/https://www.pinecone.io/pricing/ ; http://web.archive.org/web/20260310163835/https://www.pinecone.io/pricing/ ; http://web.archive.org/web/20260609020149/https://www.pinecone.io/pricing/ (no prices)
