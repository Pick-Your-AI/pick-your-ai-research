---
title: LanceDB
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source (Apache-2.0) for LanceDB Embedded; LanceDB Enterprise is a commercial product
maturity: GA (latest GitHub release v0.42.1, published 2026-11-30)
vendor: lancedb
---
# LanceDB

LanceDB is a retrieval and data-management library for multimodal AI data, built on the open Lance columnar format and written in Rust, with Python, TypeScript and Rust SDKs. LanceDB Embedded is open source and runs inside your application process like SQLite, storing data on local disk or object storage. The company (LanceDB) also sells LanceDB Enterprise, which adds distributed indexing, search and jobs, SQL, computed columns and near-duplicate detection; hence `operated_by: hybrid`. It is not a standalone database server in its open-source form and it is not an embedding model. Name check 2026-12-08: the README calls the project "the multimodal lakehouse for AI"; the earlier "LanceDB Cloud" name is not used in the README, which says Enterprise (whether Cloud is still a separate product is unknown). The repo is active (last push 2026-12-08) and not archived.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: your application process (Python, Node, Rust) plus local disk or object storage (e.g. `s3://bucket/path`)
- Deploys to: embedded in-process; LanceDB Enterprise (vendor-operated or as documented by the vendor)
- Speaks: Python, TypeScript and Rust SDKs; Lance format files
- Alternatives (same layer): [Chroma](chroma.md), [Qdrant](qdrant.md), [Weaviate](weaviate.md), [Milvus](milvus.md), [pgvector](pgvector.md), [Pinecone](pinecone.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Deployment modes | LanceDB Embedded (in-process, open source, local disk or object storage) and LanceDB Enterprise (distributed, commercial). `lancedb.connect("./path")` or an `s3://` URI. | VERIFIED | https://raw.githubusercontent.com/lancedb/lancedb/main/README.md (2026-12-08) |
| Storage format | Versioned tables in the open Lance format; can add feature columns without rewriting data; tags pin table versions. | VERIFIED | https://raw.githubusercontent.com/lancedb/lancedb/main/README.md (2026-12-08) |
| Index types (HNSW, IVF, DiskANN) | README names none; not read. | UNVERIFIED | https://docs.lancedb.com (2026-12-08) |
| Hybrid / keyword search | "Vector, full-text and hybrid search with SQL filters" on the same table. | VERIFIED | https://raw.githubusercontent.com/lancedb/lancedb/main/README.md (2026-12-08) |
| Filtering | SQL-expression filters via `.where("aspect_ratio >= 1")` on a vector search. | VERIFIED | https://raw.githubusercontent.com/lancedb/lancedb/main/README.md (2026-12-08) |
| ML integration | Stream shuffled batches into PyTorch via `StreamingDataset` from the same table. | VERIFIED | https://raw.githubusercontent.com/lancedb/lancedb/main/README.md (2026-12-08) |
| Licence | Apache-2.0 (README and GitHub SPDX). Enterprise licence terms not read. | VERIFIED | https://raw.githubusercontent.com/lancedb/lancedb/main/README.md (2026-12-08) |
| MCP server | Not found in the README passages read. | UNVERIFIED | https://github.com/lancedb/lancedb (2026-12-08) |
| Free tier, max dimensions | Embedded has no service limits (runs locally). Enterprise pricing and tiers: unknown. Max dimensions: unknown. | UNVERIFIED | https://docs.lancedb.com/basics/embedded-vs-enterprise (2026-12-08) |

## Limits and gotchas
- Embedded mode is a library, so there is no network API, authentication layer or multi-writer server of its own; concurrency over object storage depends on the format and deployment, which were not checked.
- Distributed indexing, SQL, computed columns, backfill/incremental refresh and near-duplicate detection are described as Enterprise features, not part of Embedded.
- The README positions the project as a "multimodal lakehouse"; compare it against other vector stores only on the retrieval layer.
- Index algorithms, dimension limits and MCP support are unknown on this page.

## Run it locally?
Yes: `pip install lancedb`, then `db = lancedb.connect("./lancedb-quickstart")`. No server is needed; data sits in a local folder or in object storage.

## Pricing
Checked 2026-12-08 · pricing page: https://lancedb.com/pricing (does not exist as a pricing page: `curl -L https://lancedb.com/pricing` ends at https://www.lancedb.com/contact, HTTP 200, i.e. a contact form). LanceDB Embedded is free and open source (Apache-2.0); LanceDB Enterprise (the managed/distributed product) has no public price list on the pages loaded, so it is "contact sales".

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| LanceDB Embedded | in-process library | $0 (Apache-2.0); you pay your own disk / S3 / compute | n/a | VERIFIED | https://raw.githubusercontent.com/lancedb/lancedb/main/README.md (2026-12-08) |
| LanceDB Enterprise | managed distributed search, SQL, feature engineering | "contact sales" (no meter, rate or plan published; /pricing redirects to /contact) | n/a | VERIFIED (absence on 2026-12-08) | https://lancedb.com/pricing -> https://www.lancedb.com/contact (2026-12-08) |
| Vendor cost claim (not a price list) | 100M-vector workload, vs OpenSearch | blog summary: "LanceDB benchmarks 100M vectors at ~$779/month" (workload, region and tier not stated in the summary; full post not read) | per month, one benchmark | SECONDARY (vendor marketing) | https://lancedb.com/pricing page's blog listing, newsletter summary (2026-12-08) |

**Modifiers:** none published.
**Free tier and credits:** no hosted free tier or credits found; Embedded is free.
**Tier gates:** Enterprise-only features (per the README, see Limits section above): distributed indexing, search and jobs, SQL, computed columns, near-duplicate detection. Plan names, SSO/ZDR/etc: not published.
**Limits that act like prices:** none published; Embedded has no service limits, only your hardware.
**Idle / hidden costs:** Embedded on object storage: you pay the object store (storage, requests, egress) directly. Enterprise: unknown.
**Price history (last 12 months):** not applicable (no public price page); not checked.

### Worked scenarios (model tokens excluded)
- S1, S2, S3, S4 Embedded: $0 licence; infrastructure cost is yours (6.144 GB of raw vectors for 1M x 1536-dim float32 = 1,000,000 x 1,536 x 4 bytes, CALCULATED, plus index overhead not measured). Enterprise: n/a (contact sales; price UNVERIFIED).

## Sources
- https://lancedb.com/pricing (redirects to https://www.lancedb.com/contact, 2026-12-08)
- https://docs.lancedb.com/llms.txt (2026-12-08)
- https://raw.githubusercontent.com/lancedb/lancedb/main/README.md (2026-12-08)
- https://api.github.com/repos/lancedb/lancedb (licence, push date, 2026-12-08)
- https://api.github.com/repos/lancedb/lancedb/releases/latest (v0.42.1, 2026-12-08)
