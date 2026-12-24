---
title: pgvector
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source (PostgreSQL License; GitHub reports SPDX as NOASSERTION because the LICENSE is a custom-formatted permissive text)
maturity: GA (README install instructions reference tag v1.0.0; GitHub has no "latest release" object, so no release date; repo pushed 2026-12-08)
vendor: pgvector
---
# pgvector

pgvector is an open-source extension that adds vector storage and similarity search to PostgreSQL. It is not a separate server: it runs inside PostgreSQL, you enable it per database with `CREATE EXTENSION vector;`, and vectors live in ordinary tables next to your other data. It is maintained by the pgvector project on GitHub. `operated_by: hybrid` because you can compile or package-install it yourself, and many hosted Postgres providers offer it as a managed feature (the README says it is "available on these providers" and links an issue listing them). It is not a vector database product with its own cluster, auth or API; it is not a hosted service by itself. Name and status checked 2026-12-08: unchanged, repo active, not archived.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: PostgreSQL 15+ (README: "supports Postgres 15+"; Homebrew formulas for 18 and 19 mentioned)
- Deploys to: self-hosted Postgres (source, [Docker](docker.md), apt, yum, Homebrew, PGXN, etc.) or hosted Postgres providers
- Speaks: SQL; any language with a Postgres client
- Alternatives (same layer): [Qdrant](qdrant.md), [Weaviate](weaviate.md), [Milvus](milvus.md), [Chroma](chroma.md), [LanceDB](lancedb.md), [Pinecone](pinecone.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Deployment modes | Extension inside PostgreSQL (not embedded in an application, not standalone). Install by `make`, Docker, Homebrew, PGXN, APT, Yum, pkg, APK, conda-forge; preinstalled in Postgres.app. | VERIFIED | https://raw.githubusercontent.com/pgvector/pgvector/master/README.md (2026-12-08) |
| Index types | Exact search by default (perfect recall); approximate indexes HNSW (multilayer graph; defaults `m=16`, `ef_construction=64`, `hnsw.ef_search=40`) and IVFFlat (lists; probes default `-1` meaning sqrt(lists)). No DiskANN. | VERIFIED | https://raw.githubusercontent.com/pgvector/pgvector/master/README.md (2026-12-08) |
| Vector types and dimension limits | `vector` up to 2,000 dims indexed, `halfvec` 4,000, `bit` 64,000, `sparsevec` up to 1,000 non-zero elements (HNSW only; IVFFlat does not list sparsevec). | VERIFIED | https://raw.githubusercontent.com/pgvector/pgvector/master/README.md (2026-12-08) |
| Distances | L2 `<->`, negative inner product `<#>`, cosine `<=>`, L1 `<+>`, Hamming `<~>`, Jaccard `<%>`. | VERIFIED | https://raw.githubusercontent.com/pgvector/pgvector/master/README.md (2026-12-08) |
| Hybrid / keyword search | No keyword engine of its own; combine with Postgres full-text search in SQL (not described in the passages read). | UNVERIFIED | https://raw.githubusercontent.com/pgvector/pgvector/master/README.md (2026-12-08) |
| Filtering | Any SQL `WHERE`; the README advises B-tree or other indexes on filter columns, partial indexes, list partitioning for many values, and materialized CTEs for distance filters. HNSW iterative scans are on by default from 1.0. | VERIFIED | https://raw.githubusercontent.com/pgvector/pgvector/master/README.md (2026-12-08) |
| Licence | LICENSE text is the PostgreSQL-style permissive licence ("Portions Copyright (c) 1996-2026, PostgreSQL Global Development Group", UC Regents 1994). | VERIFIED | https://raw.githubusercontent.com/pgvector/pgvector/master/LICENSE (2026-12-08) |
| Managed availability | README says "available on these providers" and points to GitHub issue #54. Specific providers (RDS, Supabase, Neon etc.) were not confirmed here: the issue fetch hit a GitHub API rate limit. | UNVERIFIED | https://github.com/pgvector/pgvector/issues/54 (2026-12-08) |
| MCP server | None from the project found; MCP access would come through a generic Postgres MCP server (not checked). | UNVERIFIED | https://github.com/pgvector/pgvector (2026-12-08) |

## Limits and gotchas
- Indexed `vector` columns top out at 2,000 dimensions; use `halfvec` (4,000) or reduce dimensions for larger embeddings.
- Approximate indexes change query results versus exact search; add the index after loading data for IVFFlat.
- Version 1.0 upgrade notes: iterative HNSW scans on by default can slow queries with a distance filter; IVFFlat default probes changed to sqrt(lists); async I/O for indexes (tune `effective_io_concurrency`).
- Sharing one approximate index across tenants lets one tenant's vectors affect others' recall; the README recommends list partitioning or separate tables.
- No release object on GitHub, so version tracking relies on tags and distro packages.

## Run it locally?
Yes. Install PostgreSQL 15 or newer, add the extension (for example `apt install postgresql-19-pgvector` from the PostgreSQL APT repository, or a Docker image), then run `CREATE EXTENSION vector;`.

## Pricing
Checked 2026-12-08 · pricing page: none (pgvector is not sold). It is a free, open-source PostgreSQL extension under the PostgreSQL License (permissive, no commercial-use restriction, no usage meter), so the extension itself costs $0.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| (none: free software) | n/a | $0 (PostgreSQL License) | n/a | VERIFIED (licence per page front matter) | https://github.com/pgvector/pgvector (2026-12-08) |
| Hosted Postgres that offers pgvector | the database instance, storage, I/O, egress on the Postgres host, not on pgvector | "priced by the Postgres host" (no vendor page for pgvector states a price; no single price exists) | varies by host | n/a | n/a |

**Modifiers:** none from pgvector. Cost drivers are yours: RAM to hold the index (HNSW indexes are normally kept in memory for speed; not measured here), storage of vectors (1M x 1536 float32 = 6.144 GB raw, CALCULATED: 1,000,000 x 1,536 x 4 bytes, before index and Postgres overhead), and the host's instance size.
**Free tier and credits:** n/a for the extension; any free tier belongs to the Postgres host.
**Tier gates:** n/a (hosts decide which extension versions and index types they enable; the README says it is "available on these providers", so check your host's pgvector version).
**Limits that act like prices:** limits come from the host (instance RAM, storage cap, connections), not from pgvector.
**Idle / hidden costs:** an idle Postgres instance still bills on most hosts (instance hours and storage); the cost of building and holding indexes falls on the host's CPU, RAM and disk.
**Price history (last 12 months):** not applicable (no price).

### Worked scenarios (model tokens excluded)
- S1, S2, S3, S4: extension $0; database cost "priced by the Postgres host" (n/a here: no host price page was read). Raw vector size for the S2/S3 index: 6.144 GB (CALCULATED above). Queries are not metered by pgvector. S4 has no seats.

## Sources
- https://github.com/pgvector/pgvector (licence per page front matter, 2026-12-08)
- https://raw.githubusercontent.com/pgvector/pgvector/master/README.md (2026-12-08)
- https://raw.githubusercontent.com/pgvector/pgvector/master/LICENSE (2026-12-08)
- https://api.github.com/repos/pgvector/pgvector (repo metadata, 2026-12-08)
