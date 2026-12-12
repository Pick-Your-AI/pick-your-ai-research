# Planner API additions for catalog and capacity evidence

The [OpenAPI proposal](openapi.yaml) defines three candidate planner service
operations. The local base path is `/proposed`. Research reviews the release
version, error semantics and affected consumers through
[Research #40](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/40).
The frozen v1 contract and payload schemas remain available.

| Operation | Behavior |
| --- | --- |
| `GET /catalog/activation` | Discover the active release pointer, immutable snapshot ID, revision, SHA-256, and v1 fetch path. Return 404 if no snapshot is active. |
| `GET /builds/{build_id}/resource-estimates?build_revision=N` | Return a page of existing v1 ResourceEstimate payloads for an exact accessible build revision. |
| `POST /ingest/catalog-snapshots` | Stage an immutable version for the authorized catalog writer. Replay identical bytes under the same snapshot ID and reject conflicting bytes under that ID. |

## Current catalog discovery

The current pointer is selected independently from artifact import. Callers
resolve the returned ID using the existing authenticated v1 snapshot read.
Saved builds continue to use their pinned snapshot IDs. Discovery has no effect
on saved builds. An absent release pointer never substitutes a draft. Mark the
pointer response non-cacheable and retain the active release across failed
imports. Promotion, rollback and disclosure changes follow catalog publication policy.

The digest identifies the exact bytes served by the immutable read. If storage
normalizes JSON for querying, keep the original artifact bytes and their digest,
or retain the exact deterministic serialization used to publish a generated
artifact. Re-serializing equivalent JSON can change its byte digest.

## Retained resource estimates

The required revision, scoped cursor and collection shape follow
[SO-1](../service-operation-proposal.md#so-1-revision-scoped-resource-evidence-read).
An accessible revision can have zero estimates. Preserve each candidate estimate
and its exact revision. The consumer applies its review-approved eligibility
policy before inferring fit. The receiving owner must accept per-object access,
unauthorized-existence handling, cursor bounds and paging semantics before a
shared release. Production traversal must avoid omissions and duplicates while
new estimates arrive.

## Catalog intake and promotion

Catalog Pipeline owns acquisition, normalization, rights, publication
qualification and receipts. The local prototype accepts schema-valid JSON from
a separate synthetic ingest credential and computes SHA-256 over the original
request bytes. Registration and replay return a receipt with `activated: false`.
A computed digest establishes byte identity. Production intake must also verify
an approved producer qualification receipt and bind durable retry state to its
authorized writer. Receipt transport and exact idempotency key scope are open.

The prototype has isolated controls for synthetic estimate import and
compare-and-swap pointer promotion so integration tests can exercise a complete
local flow. Those controls are outside these three proposed shared operations.
See the [pipeline architecture](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline/blob/main/docs/ARCHITECTURE.md)
and [Android shared-service baseline](https://github.com/Pick-Your-AI/pick-your-ai-android/blob/main/docs/SERVICE_BASELINE.md).

## Review before receiving

- Research accepts the versioned OpenAPI and its authorization, error and
  pagination semantics.
- Catalog Pipeline and the shared-service operating owner accept the qualification
  receipt, access controls, durable replay, promotion and recovery boundaries.
- Website, Android and Apple exercise pinned responses against their client providers
  before enabling the new API.
