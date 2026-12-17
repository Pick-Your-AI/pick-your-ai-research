---
title: Qdrant
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source (Apache-2.0) for the server; Qdrant Cloud is a paid/free-tier managed service (proprietary operation)
maturity: GA (latest GitHub release v1.20.3, published 2026-12-01)
vendor: qdrant
---
# Qdrant

Qdrant is a vector database and similarity-search engine written in Rust. It stores "points" (vectors plus a JSON payload) and serves dense, sparse and multi-vector search with payload filtering. It is developed by Qdrant (the company); you can run the Apache-2.0 server yourself or use Qdrant Cloud, which the company operates, so `operated_by: hybrid`. It is not an embedding model, and it is not a general-purpose database; the MCP server for it is a separate small project. Name and status checked 2026-12-08: still "Qdrant", repository active (last push 2026-12-08), not archived.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: Linux/macOS/Windows binaries or containers ([Docker](docker.md))
- Deploys to: self-hosted single node or cluster ([Kubernetes](kubernetes.md)), Qdrant Cloud, in-process Qdrant Edge
- Speaks: REST (OpenAPI 3.0), gRPC, [MCP](mcp.md) via `mcp-server-qdrant`
- Alternatives (same layer): [Weaviate](weaviate.md), [Milvus](milvus.md), [Chroma](chroma.md), [LanceDB](lancedb.md), [pgvector](pgvector.md), [Pinecone](pinecone.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Deployment modes | Server via `docker run -p 6333:6333 qdrant/qdrant` (README warns this is unauthenticated and open on all interfaces); managed Qdrant Cloud with a free tier; Qdrant Edge runs inside the application process and can sync with a server (Python and Rust). Hybrid Cloud: not read. | VERIFIED | https://raw.githubusercontent.com/qdrant/qdrant/master/README.md (2026-12-08) |
| Index types | Built-in quantization and on-disk storage; sharding and replication. The ANN index is a filterable HNSW (docs: filter-aware edges are added when the HNSW graph is built after payload indexes); GPU HNSW indexing is documented. | VERIFIED (lead read the indexing page) | https://raw.githubusercontent.com/qdrant/qdrant/master/README.md ; https://qdrant.tech/documentation/concepts/indexing/ (2026-12-08) |
| Vector kinds | Dense, sparse and multivector (e.g. ColBERT-style late interaction). | VERIFIED | https://raw.githubusercontent.com/qdrant/qdrant/master/README.md (2026-12-08) |
| Hybrid / keyword search | Multiple vectors in one query merged by Reciprocal Rank Fusion or Distribution-Based Score Fusion; sparse vectors for full-text style search. | VERIFIED | https://raw.githubusercontent.com/qdrant/qdrant/master/README.md (2026-12-08) |
| Filtering | JSON payload filters: keyword, full-text, numeric range, geo, combined with `should`, `must`, `must_not`. v1.20.3 notes fixes to `min_should` filters and faster unindexed-field filters. | VERIFIED | https://raw.githubusercontent.com/qdrant/qdrant/master/README.md ; https://api.github.com/repos/qdrant/qdrant/releases/latest (2026-12-08) |
| Licence | Apache-2.0 (GitHub SPDX for the repo, and the README licence badge). No licence change seen. | VERIFIED | https://api.github.com/repos/qdrant/qdrant (2026-12-08) |
| MCP server | Official `qdrant/mcp-server-qdrant` (Apache-2.0). Tools `qdrant-store` and `qdrant-find`; embeds with FastEmbed (default `sentence-transformers/all-MiniLM-L6-v2`); config via `QDRANT_URL` or `QDRANT_LOCAL_PATH`; transports `stdio` (default), `sse`, `streamable-http`; `QDRANT_READ_ONLY` option. | VERIFIED | https://raw.githubusercontent.com/qdrant/mcp-server-qdrant/master/README.md (2026-12-08) |
| Free tier | Qdrant Cloud "including a free tier"; limits (RAM/disk) not read. | MARKETING (README claim) | https://raw.githubusercontent.com/qdrant/qdrant/master/README.md (2026-12-08) |
| Max dimensions | Not read; qdrant.tech docs were unreachable (fetch rate-limited). | UNVERIFIED | https://qdrant.tech/documentation/concepts/vectors/ (2026-12-08) |

## Limits and gotchas
- The default Docker command exposes an unauthenticated server on all interfaces; secure it before production (README link to the security guide).
- `mcp-server-qdrant` `sse` and `streamable-http` transports do not authenticate clients; its README warns about this.
- The MCP server embeds text itself (FastEmbed), so collections made with other embedding models need matching configuration.
- Qdrant Cloud tier limits, Hybrid Cloud and Private Cloud details were not verified.
- Recent releases (1.20.x) include snapshot, WAL and consensus fixes, so keep clusters on the latest patch release.

## Run it locally?
Yes. `docker run -p 6333:6333 qdrant/qdrant`, then `QdrantClient(url="http://localhost:6333")`. Prebuilt binaries, `.deb` and AppImage assets exist on the v1.20.3 release. For in-process use without a server, Qdrant Edge ships Python (`qdrant_edge`) and Rust APIs (`EdgeShard`).

## Pricing
Checked 2026-12-08 · pricing page: https://qdrant.tech/pricing/ (Qdrant Cloud; the server itself is free software under Apache-2.0, so self-hosting costs only your own infrastructure). Per-resource hourly rates are NOT printed on the loadable pages: they sit behind the interactive "Pricing Calculator" (not loaded), so no unit rate is written here.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Cluster CPU, memory, disk (Standard tier) | provisioned capacity of a dedicated cluster, not queries or points | "Qdrant database clusters in Qdrant Cloud are priced based on CPU, memory, and disk storage usage." Rate per unit: not printed (calculator) | page says "Usage-based pricing"; billing unit/rounding not stated on the pages read | VERIFIED (structure) / UNVERIFIED (rate) | https://qdrant.tech/pricing/ , https://qdrant.tech/documentation/cloud-pricing-payments/ (2026-12-08) |
| Free tier cluster | one single node | "Free forever": "0.5 vCPU / 1GB RAM/ 4 GB Disk." | no credit card ("Free clusters need no credit card") | VERIFIED | https://qdrant.tech/pricing/ (2026-12-08) |
| Backups | snapshot storage on Standard+ | AWS/GCP: "backups are incremental, so each one stores only the data that changed"; Azure: "the cost is half of the disk usage when the backup was taken". Rate: not printed | by stored size | VERIFIED (mechanics) | https://qdrant.tech/documentation/cloud-pricing-payments/ (2026-12-08) |
| Premium tier | same resources, committed contract | "Premium tier rates under a committed-spend contract with an annual minimum"; card says "Minimum spend required" | contact sales | VERIFIED | https://qdrant.tech/documentation/cloud-pricing-payments/ (2026-12-08) |
| Cloud Inference | Qdrant-hosted embedding models | "Free Cloud Inference on All Qdrant-Hosted Models" on Free and Standard cards | limits not stated on page | VERIFIED | https://qdrant.tech/pricing/ (2026-12-08) |

**Modifiers:** Multi-AZ clusters are a Premium feature (uptime "Single AZ: 99.9, Multi AZ: 99.95"); cloud provider AWS/Azure/GCP; region rates only in the calculator (UNVERIFIED). Hybrid Cloud and Private Cloud: "Talk to Our Engineers" (contact sales, no price). No per-query, per-point or per-request meter found, no batch/cache modifiers.
**Free tier and credits:** Free forever, 1 GB RAM / 4 GB disk single node. "If unused, free tier clusters are automatically suspended after 1 week, and deleted after 4 weeks of inactivity if not reactivated." (https://qdrant.tech/documentation/cloud/create-cluster/ , 2026-12-08). Outgrowing it: "you can easily upgrade to a Standard Tier and scale up your cluster."
**Tier gates:** Standard: dedicated resources, vertical/horizontal scaling, HA, backup and disaster recovery, 99.5% SLA, 10x5 support. Premium: SSO, Private VPC Links, 99.9% SLA (99.95% multi-AZ), 24x7 support, disk encryption with custom key, "Minimum spend required".
**Limits that act like prices:** free tier cap (1 GB RAM, 4 GB disk) means a ~6 GB vector set must be on a paid cluster. Failed payment: "your clusters are suspended 48 hours later ... Clusters are deleted seven days after that [the deletion warning]" (billing docs). Marketplace billing adds usage as "$0.01 Resource Usage Units".
**Idle / hidden costs:** a paid cluster bills for provisioned CPU/RAM/disk whether or not it is queried (resource-based model; hourly billing granularity not confirmed, UNVERIFIED). Backups add storage cost. Free clusters suspend after 1 week idle, so a prototype can go dark.
**Price history (last 12 months):** (VERIFIED-ARCHIVE, raw snapshots of https://qdrant.tech/pricing/ read as text on 2026-12-08; the snapshot nearest 2025-12-08 is dated 2025-11-27; the 2026-09-14 snapshot is a 1,867-byte shell with no content).
- 2025-11-27 baseline | Managed Cloud "Starting at $0 ... Starts with 1GB free cluster, no credit card required"; "Hybrid Cloud $0.014 Starting price per hour"; Private Cloud "Custom Price on request. Contact Sales" | http://web.archive.org/web/20251127180707/https://qdrant.tech/pricing/
- between 2025-11-27 and 2026-03-09 | Hybrid Cloud "$0.014 Starting price per hour" -> "Custom Price on request. Contact Us" (the only published unit rate on the page was removed); Managed Cloud "Starting at $0" with a 1GB free cluster unchanged | http://web.archive.org/web/20260309061216/https://qdrant.tech/pricing/
- 2026-06-12 | page restructured to Free Tier ("Free forever", "Single Node Cluster 0.5 vCPU / 1GB RAM/ 4 GB Disk", free Cloud Inference with selected models), Standard Tier ("Usage-based pricing", "99.5% Uptime SLA"), Premium Tier ("Minimum spend required", "99.9% Uptime SLA"); Hybrid and Private Cloud "Talk to Our Engineers"; no dollar rates printed (they sit behind the calculator, as today) | http://web.archive.org/web/20260612022552/https://qdrant.tech/pricing/
- No other rate changes found; no per-resource hourly rate was ever readable in the snapshots (calculator-driven).

### Worked scenarios (model tokens excluded)
- S1, S2, S3, S4: n/a for a dollar figure: cost is the monthly price of a cluster big enough for the index, and the rate is UNVERIFIED (calculator not loaded). Sizing note (CALCULATED): 1,000,000 x 1536 x 4 bytes = 6.144 GB of raw vectors, which exceeds the free tier's 1 GB RAM / 4 GB disk (RAM only if kept in memory; quantization or on-disk storage could change that, not verified), so the free tier cannot hold the S2/S3 index as is. Queries are not a billed meter, so S1/S2/S3 differ only by cluster size, not by query count. No seat pricing seen (S4 = S3).

## Sources
- https://qdrant.tech/pricing/ (2026-12-08)
- https://qdrant.tech/documentation/cloud-pricing-payments/ (2026-12-08)
- https://qdrant.tech/documentation/cloud/create-cluster/ (2026-12-08)
- https://raw.githubusercontent.com/qdrant/qdrant/master/README.md (2026-12-08)
- https://api.github.com/repos/qdrant/qdrant/releases/latest (v1.20.3, 2026-12-08)
- https://raw.githubusercontent.com/qdrant/mcp-server-qdrant/master/README.md (2026-12-08)
- https://api.github.com/repos/qdrant/mcp-server-qdrant (licence, 2026-12-08)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251127180707/https://qdrant.tech/pricing/ ; http://web.archive.org/web/20260309061216/https://qdrant.tech/pricing/ ; http://web.archive.org/web/20260612022552/https://qdrant.tech/pricing/
