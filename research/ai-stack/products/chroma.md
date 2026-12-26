---
title: Chroma
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source (Apache-2.0) for the OSS project; Chroma Cloud is a hosted commercial service
maturity: GA (GitHub "latest" release 1.5.9, published 2026-05-05; repo pushed 2026-12-04, so the tag shown may lag the real latest)
vendor: chroma-core
---
# Chroma

Chroma ("chromadb") is an open-source embedding database for AI applications, developed by Chroma (chroma-core). The same API runs in three ways: in-process (in-memory or persistent files), as a client-server process, and as Chroma Cloud, a hosted serverless service operated by the company, so `operated_by: hybrid`. It is not a relational database and not an embedding model (it can call embedding functions for you). The GitHub description now reads "Search infrastructure for AI", and the README tagline reads "the open-source data infrastructure for AI". Name and status checked 2026-12-08: still Chroma, owner chroma-core, not archived.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: Python or JavaScript process (embedded), or a Chroma server process/container
- Deploys to: in-process, self-hosted server (`chroma run`), Chroma Cloud
- Speaks: Python and JS clients, HTTP, [MCP](mcp.md) via `chroma-mcp`
- Alternatives (same layer): [Qdrant](qdrant.md), [LanceDB](lancedb.md), [Weaviate](weaviate.md), [Milvus](milvus.md), [pgvector](pgvector.md), [Pinecone](pinecone.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Deployment modes | `pip install chromadb`; `chromadb.Client()` is in-memory (persistence can be added); `chroma run --path <dir>` for client-server mode; Chroma Cloud as a hosted service ("$5 of free credits" per README). | VERIFIED | https://raw.githubusercontent.com/chroma-core/chroma/main/README.md (2026-12-08) |
| Index types | The MCP server lets you configure HNSW parameters per collection. Whether Chroma Cloud or newer OSS versions use a different index (the OSS repo has been rewritten partly in Rust) was not read. | VERIFIED (HNSW), UNVERIFIED (others) | https://raw.githubusercontent.com/chroma-core/chroma-mcp/main/README.md (2026-12-08) |
| Hybrid / keyword search | Cloud described as powering "serverless vector, hybrid, and full-text search"; OSS API has `where_document={"$contains": ...}` for text matching. | VERIFIED (README); hybrid details MARKETING | https://raw.githubusercontent.com/chroma-core/chroma/main/README.md (2026-12-08) |
| Filtering | `where` metadata filter and `where_document` filter on `query`. | VERIFIED | https://raw.githubusercontent.com/chroma-core/chroma/main/README.md (2026-12-08) |
| Embeddings | `collection.add(documents=...)` handles tokenization, embedding and indexing automatically; you can pass your own embeddings instead. | VERIFIED | https://raw.githubusercontent.com/chroma-core/chroma/main/README.md (2026-12-08) |
| Licence | Apache-2.0 (LICENSE file is the Apache License 2.0 text; GitHub SPDX Apache-2.0). No change seen. | VERIFIED | https://raw.githubusercontent.com/chroma-core/chroma/main/LICENSE (2026-12-08) |
| MCP server | Official `chroma-core/chroma-mcp` for self-hosting access. Client types: ephemeral, persistent, HTTP (self-hosted), cloud. Tools include `chroma_list_collections`, `chroma_create_collection`, `chroma_query_documents`, `chroma_add_documents`, `chroma_get_documents`, `chroma_update_documents`, and others. | VERIFIED | https://raw.githubusercontent.com/chroma-core/chroma-mcp/main/README.md (2026-12-08) |
| Free tier, max dimensions | Cloud: $5 free credits (README). Dimension limits not read. | MARKETING / UNVERIFIED | https://raw.githubusercontent.com/chroma-core/chroma/main/README.md (2026-12-08) |

## Limits and gotchas
- The in-memory `chromadb.Client()` loses data on exit unless you use a persistent client or the server.
- The GitHub "latest release" is 1.5.9 (2026-05-05), while the repo was pushed on 2026-12-04; the README says PyPI and npm packages are tagged on Mondays, so check PyPI for the current version.
- Chroma Cloud pricing and quotas beyond the $5 credit were not read.
- Chroma's own docs site was not read this session, so index internals, the Rust rewrite and size limits are not verified here.

## Run it locally?
Yes. `pip install chromadb` and use the embedded client, or `chroma run --path /chroma_db_path` for a local server. The MCP server can use the ephemeral, persistent, HTTP or cloud client.

## Pricing
Checked 2026-12-08 · pricing page: https://www.trychroma.com/pricing (details: https://docs.trychroma.com/cloud/pricing, page `dateModified` 2026-11-07). The OSS database is free under Apache-2.0 (self-host cost = your infrastructure); prices below are Chroma Cloud (US list, region not stated on the page).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Write, per logical GiB | add / update / upsert | "$2.50 per logical GiB" | "logical GiB is the raw, uncompressed size of the data you send to Chroma"; "billed only once per write, not for background compactions or reindexing" | VERIFIED | https://docs.trychroma.com/cloud/pricing (2026-12-08) |
| Query, per TiB queried | search (vector, metadata, full-text) | "$0.0075 per TiB queried" | scales with the size of the data scanned; a single vector similarity query counts as one query; "Each metadata or full-text predicate in a query counts as an additional query"; full-text/regex "billed as (N - 2) queries, where N is the number of characters in the search string" | VERIFIED | same (2026-12-08) |
| Network, per GiB returned | results returned to you | "$0.09 per GiB returned" | per GiB | VERIFIED | same (2026-12-08) |
| Storage, per GiB-month | stored data | "$0.33 per GiB per month, prorated by the hour" | "measured in GiB-hours"; "billed based on the logical amount of data written"; SSD caches not billed | VERIFIED | same (2026-12-08) |
| Fork request | collection fork | "$0.03 per fork request" | copy-on-write; pay incremental storage only | VERIFIED | same (2026-12-08) |
| Sync (data ingestion) | S3 / repo / web ingestion | "$0.04 per GiB processed"; "$0.01 per document page extracted"; "$0.01 per page scraped" | per GiB / page | VERIFIED | same (2026-12-08) |

Worked docs example (quoted): "10,000 queries x 10 units (1 vector + 9 full-text) = 100,000 query units; 10 GiB = 0.01 TiB scanned -> 100,000 x 0.01 TiB x $0.0075 = $7.50".
**Modifiers:** none found for batch, cache, priority or region; "no hidden fees or tiered feature gating" is the vendor's claim for the usage meters. Multi-tenancy: "Billing is account-based. All data across your collections and tenants ... is aggregated".
**Free tier and credits:** Starter "$0 per month + $5 in free credits"; "We offer $5 in credits to new users". Team plan: "$100 credits then usage-based pricing"; "The $100 of included usage in the Team plan does not rollover"; other credits "in most cases ... do not expire".
**Tier gates:** Starter $0 + usage: 10 databases, 10 team members, community Slack. Team $250/month + usage: 100 databases, 30 team members, Slack support, SOC II, volume-based discounts. Enterprise: custom pricing (contact sales): unlimited databases and team members, dedicated support, single-tenant clusters, SLAs.
**Limits that act like prices:** "There are 2 kinds of usage-limits. Customer set usage limits and Chroma set usage limits. Both result in a pausing of the service until the limit is changed." (FAQ, https://www.trychroma.com/pricing, 2026-12-08). Plan changes "pro-rated to the calendar month".
**Idle / hidden costs:** storage bills hourly while idle (no inactivity delete found); query cost grows with data scanned, so a large collection makes every query dearer; each extra filter or full-text predicate counts as another query; returned bytes cost $0.09/GiB.
**Price history (last 12 months):** no change found (VERIFIED-ARCHIVE: the raw `id_` snapshots, unlike the rendered one tried earlier, do contain the prices). Snapshots of https://www.trychroma.com/pricing dated 2025-12-04 (embedded page data), 2026-03-02, 2026-06-15 and 2026-09-14 all show Starter "$0 per month + $5 in free credits", "Write per GiB written $2.50", "Storage per GiB per month $0.33"; the three 2026 snapshots also show "Query per TiB queried $0.0075", "Network per GiB returned $0.09", Team "$250 /month + usage" with "$100 credits", Starter "10 databases 10 team members", Team "100 databases 30 team members" (the December snapshot's query, network and Team figures were not extracted). The docs page was last modified 2026-11-07 (page metadata `dateModified`). Snapshots: http://web.archive.org/web/20251204223746/https://www.trychroma.com/pricing , http://web.archive.org/web/20260302012819/https://www.trychroma.com/pricing , http://web.archive.org/web/20260615201304/https://www.trychroma.com/pricing , http://web.archive.org/web/20260914111239/https://www.trychroma.com/pricing

### Worked scenarios (model tokens excluded; index = 1M x 1536-dim float32 vectors, no documents = 6.144 GB = 5.722 GiB = 0.005588 TiB; no metadata assumed; returned bytes ignored)
Per query: 1 query unit x 0.005588 TiB x $0.0075/TiB = $0.0000419 (CALCULATED).
- S1 (20 queries): 20 x $0.0000419 = $0.00084. On Starter, covered by the $5 credit. CALCULATED.
- S2 (2,000 queries, 1 month storage): queries 2,000 x $0.0000419 = $0.084; storage 5.722 x $0.33 = $1.89; total $1.97/month; one-time load: 5.722 x $2.50 = $14.31 (billed once, month of write). Starter. CALCULATED.
- S3 (120,000 queries/month): 120,000 x $0.0000419 = $5.03; + storage $1.89 = $6.92/month (+ $14.31 first-month load). Starter. CALCULATED.
- S4 (10 seats + S3): Starter allows 10 team members at $0: $6.92 + usage; Team plan (30 members) is $250 + usage, with $100 non-rollover credits. CALCULATED.

## Sources
- https://www.trychroma.com/pricing (2026-12-08)
- https://docs.trychroma.com/cloud/pricing (2026-12-08)
- https://raw.githubusercontent.com/chroma-core/chroma/main/README.md (2026-12-08)
- https://raw.githubusercontent.com/chroma-core/chroma/main/LICENSE (2026-12-08)
- https://raw.githubusercontent.com/chroma-core/chroma-mcp/main/README.md (2026-12-08)
- https://api.github.com/repos/chroma-core/chroma/releases/latest (2026-12-08)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251204223746/https://www.trychroma.com/pricing ; http://web.archive.org/web/20260302012819/https://www.trychroma.com/pricing ; http://web.archive.org/web/20260615201304/https://www.trychroma.com/pricing ; http://web.archive.org/web/20260914111239/https://www.trychroma.com/pricing
