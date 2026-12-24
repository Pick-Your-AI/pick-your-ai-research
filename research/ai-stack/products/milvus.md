---
title: Milvus
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source (Apache-2.0) for Milvus; Zilliz Cloud is a separate managed service from Zilliz
maturity: GA (latest GitHub release v3.0.7, published 2026-11-30)
vendor: milvus-io (LF AI & Data project; Zilliz is the major contributor)
---
# Milvus

Milvus is an open-source vector database written in Go and C++. It runs as a distributed, Kubernetes-native cluster, as a single-machine "standalone" deployment, or as Milvus Lite, a pip-installable local version for Python. The open-source project sits under the LF AI & Data Foundation, with Zilliz as its major contributor. Zilliz also sells Zilliz Cloud, a managed service of Milvus (Serverless, Dedicated and BYOC options), so this page is `operated_by: hybrid`. It is not an embedding model and Zilliz Cloud is a commercial service, not the same thing as the Apache-2.0 code. Name and status checked 2026-12-08: still Milvus, repo active (last push 2026-12-08), not archived.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: [Kubernetes](kubernetes.md) (cluster), [Docker](docker.md) (standalone), local file (Milvus Lite)
- Deploys to: self-hosted, Zilliz Cloud
- Speaks: `pymilvus` / `MilvusClient` SDKs, [MCP](mcp.md) via a Zilliz-published server
- Alternatives (same layer): [Qdrant](qdrant.md), [Weaviate](weaviate.md), [Chroma](chroma.md), [LanceDB](lancedb.md), [pgvector](pgvector.md), [Pinecone](pinecone.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Deployment modes | Distributed (K8s-native), Standalone (Docker), Milvus Lite (`pip install pymilvus[milvus-lite]`, `MilvusClient("milvus_demo.db")`), and Zilliz Cloud (Serverless, Dedicated, BYOC) via the same client with `uri` and `token`. | VERIFIED | https://raw.githubusercontent.com/milvus-io/milvus/master/README.md (2026-12-08) |
| Index types | HNSW, IVF, FLAT (brute force), SCANN, DiskANN, with quantization variants (e.g. IVFPQ) and mmap. | VERIFIED | https://raw.githubusercontent.com/milvus-io/milvus/master/README.md (2026-12-08) |
| GPU | GPU indexing is supported, including NVIDIA CAGRA (via cuVS). | VERIFIED | https://raw.githubusercontent.com/milvus-io/milvus/master/README.md (2026-12-08) |
| Hybrid / keyword search | Native BM25 full-text search plus learned sparse embeddings (SPLADE, BGE-M3 named); sparse and dense vectors in one collection; functions to rerank results from several searches. | VERIFIED | https://raw.githubusercontent.com/milvus-io/milvus/master/README.md (2026-12-08) |
| Filtering | Metadata filtering with scalar indexes; range search. | VERIFIED | https://raw.githubusercontent.com/milvus-io/milvus/master/README.md (2026-12-08) |
| Licence | Apache-2.0 (README and GitHub SPDX). No licence change seen. Zilliz Cloud terms not checked. | VERIFIED | https://raw.githubusercontent.com/milvus-io/milvus/master/README.md (2026-12-08) |
| MCP server | `zilliztech/mcp-server-milvus`: requires Python 3.10+ and a running Milvus instance; run with `uv run src/mcp_server_milvus/server.py --milvus-uri http://localhost:19530`; modes stdio (default) and SSE. Published by Zilliz, not by the milvus-io org; licence not read. | VERIFIED | https://raw.githubusercontent.com/zilliztech/mcp-server-milvus/main/README.md (2026-12-08) |
| Multi-tenancy | Isolation at database, collection, partition or partition-key level; hot/cold storage; RBAC, TLS and mandatory authentication. | VERIFIED | https://raw.githubusercontent.com/milvus-io/milvus/master/README.md (2026-12-08) |
| Max dimensions, free tier | Not read this session (docs fetch rate-limited). README says Zilliz Cloud can be tried "for free"; limits unknown. | UNVERIFIED | https://milvus.io/docs (2026-12-08) |

## Limits and gotchas
- A full cluster has many components and depends on Kubernetes and external stores; Standalone or Lite is the lighter path.
- Milvus Lite is for local and prototyping use; its feature gaps versus the server were not checked here.
- The Zilliz Cloud free tier size and the maximum dimension per vector field are unknown here.
- The MCP server is maintained in a different GitHub organisation (zilliztech) from the database.
- The GitHub release number jumped to a v3.0.x line; check release notes before upgrading across majors.

## Run it locally?
Yes. `pip install -U "pymilvus[milvus-lite]"` and `MilvusClient("milvus_demo.db")` gives a local file-backed database with no server. Standalone mode runs in Docker on a single machine.

## Pricing
Checked 2026-12-08 · pricing page: https://zilliz.com/pricing (Zilliz Cloud, the managed Milvus). Milvus itself is free software under Apache-2.0; self-hosting costs only your own infrastructure. Rates below: Zilliz Cloud AWS us-east-1 where a region is needed; detailed rate tables live in the interactive pricing calculator (not loaded), so some unit prices come from doc worked examples and are labelled so.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Serverless read vCU | search, hybrid search, query | "$4 per million vCUs" | "Each read operation will cost a minimum of 6 vCUs"; usage depends on request count, data scanned (whole collection unless a partition key narrows it) and data returned. Docs table: scanning 1 million 1536-dim vectors = 25 million vCU per 1 million requests = $100 | VERIFIED | https://docs.zilliz.com/docs/serverless-cluster-cost.md (2026-12-08) |
| Serverless write vCU | insert, upsert, delete | "$4 per million vCUs" | Insert "1 KB of inserted data = 0.25 vCU"; delete "1 vCU per entity"; upsert = data KB x 0.25 + 1 vCU per entity; "rounded up to the next whole vCU, so every write request costs at least 1 vCU"; 1M 1536-dim vectors insert = 1.5 million vCU = $6; "Import and bulk insert operations do not incur costs" | VERIFIED | same (2026-12-08) |
| Storage (GB-month) | stored data, backups, volumes, suspended clusters | "Storage Cost = Storage Unit Price x Data Size x Duration"; example "$0.025/GB per month" (Performance-optimized, AWS us-east-1); managed volume example "$0.04/GB per month". Serverless storage rate not printed in text read | Cluster storage hourly, "minimum charge of 1 hour"; backup storage daily, minimum 1 day | VERIFIED (formula, examples) / UNVERIFIED (serverless rate) | https://docs.zilliz.com/docs/storage-cost.md (2026-12-08) |
| Dedicated CU-hour | provisioned compute units, billed while the cluster is in a billable status | example "CU Unit Price is $0.248/hour" (worked example: 16 CU x 720 h = $2,856.96); page: "From $63 per million vectors / month" (Performance-optimized), "From $16" (Capacity-optimized), "From $5" (Tiered-storage); Standard dedicated "From $126 /month", Enterprise "From $197 /month" | per CU; capacity per CU "2 million vectors" (perf.), 8M (capacity), 40M (tiered) at 768-dim | VERIFIED | https://zilliz.com/pricing , https://docs.zilliz.com/docs/dedicated-cluster-cost.md (2026-12-08) |
| Data transfer, audit log, lake search | optional add-ons | rates in docs pages not read | | UNVERIFIED | https://docs.zilliz.com/docs/data-transfer-cost.md (not read) |

**Modifiers:** region and cloud (AWS/GCP/Azure) change the storage and CU price; cluster type (Performance-optimized / Capacity-optimized / Tiered-storage) changes capacity and price; Dedicated multi-replica gives 99.99% SLA; Azure only on Dedicated. Marketplace billing available. No batch/cache modifiers found.
**Free tier and credits:** Free: "$0", "5 GB storage", "2.5M vCUs per month included", "Up to 5 collections", one Free cluster per organization; "Free clusters are automatically suspended after 7 consecutive days of inactivity and can be resumed at any time", and "Free clusters cannot be restored from the recycle bin after deletion." Standard and Enterprise: "Start 30-day Free Trial".
**Tier gates:** Free/Standard: community support, business-hours on-call; Enterprise: 99.95% uptime SLA, audit logs, SSO (SAML 2.0), granular RBAC, multi-replica, private endpoint and VPC peering (listed on Enterprise card); Business Critical: "Let's Talk" (contact sales), CMEK, global cluster, HIPAA-eligible. Serverless max "Manual scaling to 32 CUs" on the comparison table is for the Standard dedicated column as printed.
**Limits that act like prices:** Free: 5 GB storage and 2.5M vCU/month caps, 5 collections; every read bills at least 6 vCUs, so tiny queries on tiny data are not free; serverless read cost grows with data scanned (25 vCU per query at 1M 1536-dim; 75 at 10M).
**Idle / hidden costs:** "Storage costs apply as long as your cluster data, backups, or volume files are retained, even when the cluster is suspended" (https://docs.zilliz.com/docs/storage-cost.md, 2026-12-08); dedicated clusters bill CU-hours while running; upsert costs 1 vCU per entity even for existing keys; deleting a non-existent primary key still costs 1 vCU.
**Price history (last 12 months):** Zilliz Cloud (managed Milvus) list prices changed; the Milvus software itself is free (Apache-2.0) (VERIFIED-ARCHIVE, raw snapshots of https://zilliz.com/pricing read as text on 2026-12-08; the snapshot nearest 2025-12-08 is dated 2025-11-13; a fourth snapshot, 2026-09-14, was read on a retry and shows the same figures as 2026-06-10).
- 2025-11-13 baseline | Free "$0", "5 GB storage", "2.5M vCUs per month"; Standard "From $0 /month (Serverless)", "From $99 /GB/month (Dedicated)" (text as printed); Enterprise "From $155 /month (Dedicated)"; "Start 30-day Free Trial"; Performance-optimized "Capacity 1.5 million vectors ... From $65 per million vectors / month"; Capacity-optimized "5 million vectors ... From $20 per million vectors / month"; Tiered-storage "20 million vectors" per CU, "From $7 per million vectors / month" | http://web.archive.org/web/20251113153257/https://zilliz.com/pricing
- 2026-03-10 | identical to 2025-11-13 ($99, $155, $65, $20 per million vectors, 1.5M / 5M / 20M vectors per CU) | http://web.archive.org/web/20260310010031/https://zilliz.com/pricing
- between 2026-03-10 and 2026-06-10 | Standard dedicated "From $99" -> "From $126 /GB/month (Dedicated)" (as printed; today's page says "From $126 /month"), Enterprise dedicated "$155" -> "From $197 /month"; Performance-optimized capacity 1.5M -> 2M vectors per CU and price "From $65" -> "From $63 per million vectors / month"; Capacity-optimized 5M -> 8M vectors per CU and "$20" -> "From $16 per million vectors / month"; Tiered-storage 20M -> 40M vectors per CU and "From $7" -> "From $5 per million vectors / month"; Free tier (5 GB, 2.5M vCUs), Serverless "From $0", 30-day trial unchanged. These match today's page (so no change between 2026-06-10 and 2026-12-08 in the figures compared) | http://web.archive.org/web/20260610150630/https://zilliz.com/pricing
- 2026-09-14 | same as 2026-06-10 ("From $126", "From $197", "From $63 / $16 / $5 per million vectors / month", 2M / 8M / 40M vectors per CU) | http://web.archive.org/web/20260914111309/https://zilliz.com/pricing

### Worked scenarios (model tokens excluded; Zilliz Cloud Serverless; index = 1M x 1536-dim float32 = 6.144 GB, scalars excluded)
Rate used: read 25 vCU per request on 1M 1536-dim x $4/1M vCU = $0.0001 per query (CALCULATED from the docs table: 25 million vCU per 1 million requests); returned-data cost ignored (ID-only responses assumed).
- S1 (20 queries): 20 x 25 = 500 vCU x $4/1M = $0.002. Fits the Free cluster's 2.5M vCU, but the 6.144 GB index exceeds Free's 5 GB storage. CALCULATED.
- S2 (2,000 queries + 1 month storage): reads 2,000 x 25 = 50,000 vCU = $0.20; storage 6.144 GB x $0.025 = $0.15 (rate is the dedicated Performance-optimized us-east-1 docs example; serverless storage rate UNVERIFIED); total about $0.35; one-time load 1.5M vCU = $6. CALCULATED.
- S3 (120,000 queries/month): reads 120,000 x 25 = 3,000,000 vCU = $12.00 (exceeds Free's 2.5M vCU); + storage $0.15 = $12.15/month; Memory scenario (adds): n/a. CALCULATED.
- S4: no seat price found on the pages read; same as S3 = $12.15. Dedicated alternative (CALCULATED from the docs example rate $0.248 per CU-hour, 1 Performance-optimized CU ~2M 768-dim vectors, so about 1 CU for 1M 1536-dim, 720 h): 0.248 x 720 = $178.56/month (plan and rate of the example unconfirmed; Standard dedicated "From $126 /month").

## Sources
- https://zilliz.com/pricing (2026-12-08)
- https://docs.zilliz.com/docs/serverless-cluster-cost.md (2026-12-08)
- https://docs.zilliz.com/docs/storage-cost.md (2026-12-08)
- https://docs.zilliz.com/docs/dedicated-cluster-cost.md (2026-12-08)
- https://docs.zilliz.com/docs/free-and-serverless-clusters.md (2026-12-08)
- https://raw.githubusercontent.com/milvus-io/milvus/master/README.md (2026-12-08)
- https://api.github.com/repos/milvus-io/milvus/releases/latest (v3.0.7, 2026-12-08)
- https://raw.githubusercontent.com/zilliztech/mcp-server-milvus/main/README.md (2026-12-08)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251113153257/https://zilliz.com/pricing ; http://web.archive.org/web/20260310010031/https://zilliz.com/pricing ; http://web.archive.org/web/20260610150630/https://zilliz.com/pricing ; http://web.archive.org/web/20260914111309/https://zilliz.com/pricing
