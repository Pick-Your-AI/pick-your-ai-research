---
title: "Vector databases: Pinecone, Weaviate, Qdrant, Chroma, Milvus, pgvector, LanceDB"
layer: L5
---
# Vector databases compared

Vector databases are an [L5](../layers/l5-tools-services.md) sub-kind: they store embeddings (plus metadata)
and answer nearest-neighbour queries, usually with filters and often with keyword/hybrid search. Agents and RAG
pipelines call them through an SDK, a framework integration ([LangChain](../products/langchain.md),
[LlamaIndex](../products/llamaindex.md), [Haystack](../products/haystack.md)) or an MCP server. Memory
services such as [Mem0](../products/mem0.md) and [Zep](../products/zep.md) are built *on top of* stores
like these and are not compared here. All facts are sourced on the linked pages (accessed 2026-12-08); "unknown"
means the researcher could not read it, not that the feature is missing.

## The main split: who runs it and where it runs
| product | operated_by | embedded (in-process) | server you run | vendor cloud | licence |
|---|---|---|---|---|---|
| [Pinecone](../products/pinecone.md) | provider-managed | no | no (no self-host found for the database) | yes (serverless) | proprietary |
| [Weaviate](../products/weaviate.md) | hybrid | not found in README | yes (Docker, Kubernetes) | Weaviate Cloud | BSD-3-Clause outside `wl/`; `wl/` under a separate enterprise licence (GitHub: NOASSERTION) |
| [Qdrant](../products/qdrant.md) | hybrid | Qdrant Edge (in-app, Python/Rust) | yes (Docker) | Qdrant Cloud (free tier claimed) | Apache-2.0 |
| [Chroma](../products/chroma.md) | hybrid | yes (`chromadb.Client()`) | yes (`chroma run`) | Chroma Cloud | Apache-2.0 |
| [Milvus](../products/milvus.md) | hybrid | Milvus Lite (local file) | Standalone (Docker), Distributed (Kubernetes) | Zilliz Cloud (Zilliz, not the LF project) | Apache-2.0 (LF AI & Data project) |
| [pgvector](../products/pgvector.md) | hybrid | no: an extension inside PostgreSQL | yes, any Postgres you run | via managed Postgres services (providers not verified on the page) | PostgreSQL licence |
| [LanceDB](../products/lancedb.md) | hybrid | yes (LanceDB Embedded, local disk or object storage) | via Enterprise (distributed, commercial) | LanceDB Enterprise/Cloud | Apache-2.0 (OSS) |

## Index, search and agent access
| product | ANN index types | keyword / hybrid | MCP server | notable limits |
|---|---|---|---|---|
| Pinecone | not user-selectable, not named | yes: document indexes mix dense, sparse and `full_text_search` fields (API 2026-07) | official `@pinecone-database/mcp` (integrated-embedding indexes only) | Starter: 5 indexes, 2 GB, AWS us-east-1; sparse max 2,048 non-zeros; dense dims unknown |
| Weaviate | `hnsw` (default), `flat`, `dynamic`, `hfresh` | hybrid query (MCP tool `weaviate-query-hybrid`) | built into the binary, preview from v1.37.1 (`/v1/mcp`) | Cloud limits unknown |
| Qdrant | filterable HNSW; GPU HNSW indexing; quantization, on-disk | not captured | official `mcp-server-qdrant` (Apache-2.0) | max dims and Cloud free-tier numbers unknown |
| Chroma | HNSW (configurable) | not captured | official `chroma-mcp` | Cloud: $5 free credit (README claim) |
| Milvus | HNSW, IVF, FLAT, SCANN, DiskANN (+ quantized variants); GPU CAGRA | not captured | `zilliztech/mcp-server-milvus` (by Zilliz) | max dims unknown |
| pgvector | exact by default; HNSW, IVFFlat (no DiskANN) | via Postgres full text (not on page) | none from the project (generic Postgres MCP servers not checked) | indexed `vector` 2,000 dims, `halfvec` 4,000, `bit` 64,000, `sparsevec` 1,000 non-zeros |
| LanceDB | unknown | unknown | unknown | embedded has no service limits |

## How to choose (rules of thumb, not benchmarks)
- Already on Postgres and below the dimension limits: pgvector keeps vectors next to relational data, with
  transactions and joins, and nothing new to operate.
- Prototype or local agent, no server: Chroma, LanceDB Embedded, Milvus Lite or Qdrant Edge run in-process.
- Want zero operations and accept a single vendor: Pinecone (cloud-only; no self-host path, so plan for lock-in).
- Self-hosted at scale: Milvus (distributed on Kubernetes), Qdrant, Weaviate; check Weaviate's `wl/` enterprise
  directory before assuming all features are BSD.
- Licences to watch: Weaviate's mixed licence; Zilliz Cloud and LanceDB Enterprise are commercial products
  distinct from the Apache-2.0 projects.

## Not compared
Performance and recall: no benchmark was run or verified for this wiki; vendor benchmarks are MARKETING.
