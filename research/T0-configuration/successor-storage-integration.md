# Successor contract and catalog storage: integration proposal

Status: **unaccepted research proposal**, observed 2026-12-04. It supplements the [#40 decision record](component-schema-compatibility.md#contract-versions-and-migration-cd-7-proposal) and the [service-operation proposal](service-operation-proposal.md); it replaces neither. Frozen `contracts/v1/` is unchanged. This document creates no contract version, schema, migration or activation. It compares the public drafts listed below and records where they already agree and what still has to be decided.

## Inputs compared

Every claim below cites one of these immutable commits. The pull requests are open and unaccepted; all are drafts except hardware #2, which is marked ready for review. The pipeline decisions are on `main` and have an empty `accepted_by`. Hardware #5's current head `c41c85ec` differs from the compared commit only in `README.md`.

| Area | Public change | Commit | What it proposes |
| --- | --- | --- | --- |
| IDs | [schema #3](https://github.com/Pick-Your-AI/pick-your-ai-schema/pull/3) | `cba29ba1e30cfcfc0d1259718f10a8ecba59d0a5` | Field `id`. A dot grammar that is a strict subset of the v1 pattern. Exclusive namespaces. Versions kept out of ids. Exact legacy aliases. |
| Registries | [schema #2](https://github.com/Pick-Your-AI/pick-your-ai-schema/pull/2) | `054311a1f27ea7b320bb7c4821b55182c9062e18` | `pya_registry` tables for organizations, licences, regions, currencies and rate meters. A resolution state for every raw v1 value. Amendments A1–A5. |
| Model hierarchy | [schema #4](https://github.com/Pick-Your-AI/pick-your-ai-schema/pull/4) | `d07135d16b38673a1b9bc24b2922b9998b867267` | Family → release → artifact → file, plus offerings. The v1 `model` id moves to the offering. A projection back to v1 that never invents values. |
| Storage | [schema #5](https://github.com/Pick-Your-AI/pick-your-ai-schema/pull/5) | `7590936ca565f3557b89e338d4e971bc1f6763fe` | Option C: normalized `catalog_store` authoring tables, publishing immutable v1 documents into unchanged `ai_builder` tables. Stored wire bytes. Adoption of existing snapshots. |
| PC parts | [hardware #2](https://github.com/Pick-Your-AI/pick-your-ai-hardware/pull/2), [#3](https://github.com/Pick-Your-AI/pick-your-ai-hardware/pull/3) | `27969803…`, `8c479b69…` | 240 proposed records in 11 non-v1 kinds. Typed compatibility fields and a reference check. |
| Accelerators, prices | [hardware #4](https://github.com/Pick-Your-AI/pick-your-ai-hardware/pull/4), [#5](https://github.com/Pick-Your-AI/pick-your-ai-hardware/pull/5), [#6](https://github.com/Pick-Your-AI/pick-your-ai-hardware/pull/6) | `562ecdb9…`, `f454ce68…`, `c36f27f2…` | Vendor records, each with a v1 projection or its blockers. Spec field proposals. Pricebook gaps (`instance_hour`, `price_basis`, an availability observation). |
| Voice Builder | [voice-builder #2](https://github.com/Pick-Your-AI/pick-your-ai-voice-builder/pull/2) | `7e2307fce80f2ead2eac089894c8354458629d43` | v1 snapshot and pricebook outputs, plus 71 vNext records. It reuses research accelerator ids at a newer version. |
| Measurements | [data-quality #2](https://github.com/Pick-Your-AI/pick-your-ai-data-quality/pull/2) | `8303fd58…` | Measurement runs and values linked to catalog ids. |
| Operations | research [#534](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/534), website [#368](https://github.com/Pick-Your-AI/pick-your-ai-website/pull/368) | `31cf807a…`, `c966fb9f…` | Activation pointer, staged ingest, and a revision-scoped estimate read. A local pilot that serves stored bytes. |
| Coverage | research [#513](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/513) | `2f94c319…` | The G01–G18 routing ledger. G02 (the model identity crosswalk) is still open. |
| Pipeline | [catalog-pipeline](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline/blob/a568ef2ebe4035175c51f2fee521a630981cc39a/planning/decision-register.json) D-004, D-008 | `a568ef2e…` | One canonical planner API on PostgreSQL. A separately versioned envelope that projects only compatible subsets. |

**Related public drafts, not compared here.** These are listed for receiving review; their owners decide acceptance:

- data-quality [#3](https://github.com/Pick-Your-AI/pick-your-ai-data-quality/pull/3) (`dc83fb8a`): rulesets.
- data-quality [#4](https://github.com/Pick-Your-AI/pick-your-ai-data-quality/pull/4) (`092c160e`) with research [#536](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/536) (`f1e04d33`): kind coverage and proposals.
- catalog-pipeline [#116](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline/pull/116) (`8b439778`) with cloud-agents [#6](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/pull/6) (`7df74d42`): directory-to-kind mapping.

Any id they mint falls under I1.

**Numbering hazard.** The schema drafts use `#41` for storage and `#42` for registries. In this repository, research [#41](catalog-data-sources.md) is catalog sources and freshness, and research [#42](saved-shared-builds.md) is saved and shared builds. Cite schema PR numbers or commits in review so that nobody confuses the two.

## Where the drafts already agree

1. **Frozen v1 stays byte-identical.** Every draft is additive or vNext. Every draft that emits v1 projects only representable subsets and withholds the rest. This holds for storage #5, the #4 projection, the voice-builder `v1_projection`, the hardware #4 blockers and #2's `vnext_only` meters.
2. **NULL or absent means no assertion.** It never becomes false, zero, a default or `unknown`: #2's `absent` vs `unknown` vs `unrecognized`, #4's fact columns, hardware #6's "checked, no price" observation, and the voice-builder `state: unknown` prices.
3. **Identity is never inferred from spelling.** #3, #4 (no family inferred from names), hardware #4 (one device, one record) and #2 (the region scope comes from a link, not the string) all agree.
4. **The version is separate from the id.** #3 (`entity_ref {id, version}`), #4 (`model_release.version`) and storage #5 (`item_versions(item_id, version)`) agree.
5. **A digest names bytes.** Storage #5 (`wire_sha256` / `received_wire_sha256` vs `body_jsonb_sha256`), #534 ("re-serializing equivalent JSON can change its byte digest") and the #368 pilot (stored `bytes`, `ETag: "sha256:…"`) agree.
6. **Activation is independent of import.** #534 (registration returns `activated: false`), #368 (compare-and-swap promotion; staged snapshots kept private) and storage #5 (publication does not depend on any current pointer) agree.

## Integration decisions

### I1. Legacy ids

**Proposal.** Adopt #3's grammar as the successor rule. Existing values become exact aliases. In addition, resolve the conflicts below. The [check](#executable-check) turns each one into a test:

| Observed (source) | Under #3 as drafted | Proposed resolution |
| --- | --- | --- |
| `rel.…`, `art.…`, `off.…` (#4 public fixture) | Unregistered namespaces. #3 gives `release`, `family` and `offering` to applications. | Mint `cat.model_family.*`, `cat.model_release.*`, `cat.model_artifact.*` and `cat.provider_offering.*`, using the pipeline/#114 kind names, once those kinds are accepted. Until then the ids are not minted. |
| Hardware #2 `storage` (an SSD) | v1 already has the kind `storage` (for example `postgresql`), so `cat.storage.*` would collide | Rename the hardware kind before conversion, as hardware #3 asks. The check refuses to mint into a v1 kind name. |
| `voice-builder.model_provider.*` | Unregistered namespace | Mint under `cat.model_provider.*` with aliases, or register a namespace. This is an owner choice. |
| `LicenseRef-pya-…`, `USD` (#2 seeds) | Not lowercase ids | Keep them as external standard keys (SPDX, ISO 4217) in their registries. Do not mint ids for them. |
| `urn:pya:…` (pipeline, fictional examples) | Alias only | Unchanged until the pipeline decides whether the trailing `:<n>` is identity or revision. |

**Cutover.** v1 snapshots that are already published keep their ids and bytes. A new v1 projection emits either legacy ids or canonical ids, never a mix, and only from a declared cutover snapshot. Builds pinned to older snapshots resolve through the alias table. The migration example below validates both projections against the frozen schema.

### I2. Separate versions

The voice-builder output reuses `nvidia-geforce-rtx-5090` at `2026-12-02`. Research holds the same id at `2026-10-18`. Research intake allows one version per id ([workflow](../../docs/RESEARCH_WORKFLOW.md)), because v1 spec references carry no version. Storage #5 can hold both versions in `item_versions`.

**Proposal.** Storage may keep many versions. **A single v1 projection holds at most one version per id**, and history lives across snapshots. Multi-version intake in research stays a #40 decision. Until it is made, the newer voice-builder version is staged in successor storage only and is not submitted as a research proposal.

### I3. Registry and null semantics

**Proposal.** Use #2's resolution states as the single vocabulary. An absent field gets no row. Projection rules:

- A v1 pricebook projection withholds non-v1 meters: #2 A5 `egress_internet_gb` and `egress_inter_region_gb`, hardware #6 `instance_hour`, and voice-builder `electricity_kwh`. A known `0` stays a rate in the successor document.
- Availability-only observations never become rates.
- Storage #5's `price_rates.meter` CHECK becomes a foreign key to `pya_registry.rate_meter` only together with that withholding rule.

**Gap.** #2 seeds only the egress meters. `instance_hour` and `electricity_kwh` are proposed elsewhere and are not yet in `rate_meters.csv`.

### I4. JSONB projection versus authentic wire-byte digest

PostgreSQL 18.7 behaviour, observed for this proposal:

- `'1'::jsonb = '1.0'::jsonb` is true, but `'true'::jsonb = '1'::jsonb` is false.
- Long decimals stay distinct.
- With duplicate keys, only the last one is kept.
- `convert_from` refuses invalid UTF-8.

**Proposal.**

- The digest in the activation pointer (#534/#368) and in the v1 `ETag` is `sha256(bytes served)`. Storage #5's `wire_artifact()` chooses those bytes: received bytes when they exist, otherwise the bytes generated once at publication.
- `body_jsonb_sha256` is an internal consistency check only. It is never published as an artifact digest.
- Received bytes and generated bytes must both be strict UTF-8 with no NaN/Infinity, and received bytes must match the generated body under jsonb scalar equality.
- Refusing duplicate keys is a proposed **intake policy**. Storage #5's SQL does not enforce it today, because jsonb folds duplicates silently.

**Open.** The generated-byte format: `jsonb::text` stored at publication, or a canonical form such as RFC 8785. This is storage #5 decision 3.

### I5. Staged ingest versus activation

**Gap.**

- #534's `POST /ingest/catalog-snapshots` receives producer bytes.
- Storage #5's `import_v1_catalog_snapshot(p_doc jsonb)` takes `jsonb`, so it loses the bytes.
- `adopt_v1_catalog_snapshot` keeps received bytes, but only for a row that already exists in `ai_builder.catalog_snapshots`.
- The frozen v1 read serves any stored snapshot. #368 serves only activated snapshots (`c966fb9`, "Keep staged snapshots private").

**Proposal.**

1. Stage the received bytes with their digest, without activation and without v1 visibility.
2. Import them into authoring rows and record them as `received` wire bytes.
3. Promote by compare-and-swap on `(snapshot_id, sha256)`.
4. A failed stage leaves the pointer unchanged.

Where the staged rows live is an open choice: an `ai_builder` row hidden behind a service-side visibility filter, or a separate staging table. Saved builds keep their pinned ids, whatever the pointer says.

### I6. Schema owner versus operating owner

The schema repository designs DDL and migrations. Pipeline D-004 places the one canonical planner API and its PostgreSQL database with the existing shared-service owner, and its `accepted_by` field is empty. Storage #5 decision 2 and the #368 placement review are both still open.

**Proposal.** Treat a schema draft as reviewed design only. Applying it to the D-004 database needs a separate confirmation from the operating owner covering schema placement, roles, migration runner, backup and rollback. Membership in a team or repository access is not that confirmation.

### I7. Merge and dependency order

1. **IDs (schema #3) first.** The other drafts need only mechanical renames afterwards (#2 decision 1, #4 decision 1).
2. **Storage (schema #5).** #2's optional `0101_bind_catalog_store` and #4's future foreign key to `item_versions` depend on it. #2 core and #4 do not.
3. **Registries (schema #2):** the core tables, then the binding after #5.
4. **Model hierarchy (schema #4)**, after the I1 namespace decision. This also closes #513 G02's table shape, but not its row crosswalk.
5. **Hardware #2 → #3**, after the kind names are settled. Hardware #4–#6 v1 projections can be reviewed now. Their successor fields wait for the vNext package.
6. **Voice Builder #2**, after I2. **Data-quality #2**, after I1 aliases exist for its catalog links.
7. **Research #534 and website #368** semantics can be reviewed in parallel. Running them against storage #5 needs I4 and I5.
8. **A versioned successor contract package** in research, through #40, comes last. It has its own generator, schemas, fixtures, tests and migration notes ([ADOPTION](../../contracts/v1/ADOPTION.md)).

## Migration examples

| Case | Before | After (successor) | v1 consumer |
| --- | --- | --- | --- |
| Research bare slug | `nvidia-a100-80gb@2026-10-18` | `cat.accelerator.nvidia-a100-80gb@2026-10-18`, alias `research.v1_id = nvidia-a100-80gb` | The legacy projection equals the proposal JSON exactly. The canonical projection is also schema-valid. |
| Research kind-dot | `tool.anthropic.web-fetch` | `cat.tool.anthropic.web-fetch` plus an alias | Unchanged until cutover |
| Model route | `cat.model.sonnet55_anthropic` | Kept on the offering (#4). The release gets a `cat.model_release.*` id. | The #4 projection round-trips it |
| Second version | `nvidia-geforce-rtx-5090@2026-12-02` (voice builder) | A second `item_versions` row | Not in the same v1 snapshot as `@2026-10-18` |
| Egress rate | None in v1 | `egress_internet_gb`, `0` = known free | Withheld. The projected pricebook is v1-valid. |
| Dataset version | `dataset.x@1.0.0` as an id | `{id: dataset.x, version: 1.0.0}` | Reference text only |

## Executable check

[`tests/test_t0_successor_integration.py`](../../tests/test_t0_successor_integration.py) with [`t0_successor_integration_prototype.py`](../../tests/t0_successor_integration_prototype.py) and [its fixture](../../tests/fixtures/t0-successor-integration.json) checks the following:

- 15 identifiers observed in the drafts are classified, two of them from explicitly fictional examples.
- The I1 namespace and kind collisions.
- One version per id in a v1 projection. Current intake has none duplicated.
- Absent vs unknown licences on all real proposals.
- The pricebook projection, using the frozen validator and its registry.
- I4: the manifest digest of `examples/catalog.json`, a re-encoding that changes the digest, the received-bytes preference, and the jsonb scalar cases.
- The exact-alias migration of a real proposal.

```bash
python -m unittest tests/test_t0_successor_integration.py -v
# also re-read every value at its pinned public commit (read-only git show):
PYA_SOURCE_MANIFEST=sources.json python -m unittest tests/test_t0_successor_integration.py
```

The check proves that the drafts fit together structurally. It does not accept any draft, verify any vendor fact, or test PostgreSQL behaviour beyond the observations recorded above.

## Decisions still required

| # | Decision | Accountable role |
| --- | --- | --- |
| 1 | Accept or replace #3's grammar and namespaces. Choose between the `cat.<kind>` resolution and separate namespaces for model hierarchy and voice-builder ids. Rename the hardware `storage` kind. | Research #40 lead with the affected repository owners |
| 2 | Whether release ids may embed a revision fragment (#4 `rel.qwen.qwen3-8b.b968826`) when `version` already holds the revision | #40 lead with the #4 author |
| 3 | Multi-version research intake (I2) | #40 lead |
| 4 | Generated-byte format: `jsonb::text` or RFC 8785 (I4) | Storage #5 reviewer with the planner API owner |
| 5 | Location of staged rows and v1 visibility before activation (I5) | Planner API operating owner with storage #5 |
| 6 | Placement, roles and migration operation in the D-004 database (I6) | Existing shared-service owner (not inferred) |
| 7 | Meter registry contents (`instance_hour`, `electricity_kwh`) and the CHECK → FK change (I3) | #40 lead with the #2 and #5 reviewers |
| 8 | Cutover snapshot for canonical ids, and how long aliases are kept (I1) | #40 lead with website/mobile consumers |

## Handoffs requested, not assumed

- Schema #2 and #4 drafts: cite schema #5 by PR or commit instead of `#41`.
- Schema #2: add the meters proposed by hardware #6 and voice-builder #2, or record them as out of scope.
- Schema #5: a received-bytes staging path (I5), or confirmation that the service owns staging.
- Research #534 and website #368: the pointer digest is the `wire_artifact()` digest (I4).
- Research #513: map the proposed hardware and model-hierarchy kinds in the coverage ledger once they are accepted.
