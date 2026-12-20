# Contract compatibility corpus

Part of [#587](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/587). This directory holds the versioned synthetic fixture corpus ([#589](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/589)) and the Research-side leg of the two-way check ([#590](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/590)). Every record and candidate here is synthetic. None of it is research evidence, and none of it changes the frozen [contracts/v1](../../../contracts/v1/ADOPTION.md) package.

## Run it

From the Research root, with `requirements-research.txt` installed:

```sh
python scripts/check_contract_compatibility.py
python scripts/check_contract_compatibility.py --json compatibility-evidence.json
python scripts/check_contract_compatibility.py --candidate used-field-removed
python scripts/check_contract_compatibility.py --candidate-dir path/to/staged-candidate
python scripts/check_contract_compatibility.py --json evidence.json --summary summary.md --source-revision "$(git rev-parse HEAD)"
python -m unittest discover -s tests -p "test_contract_compatibility.py" -v
```

The default run evaluates every candidate in [corpus.json](corpus.json) and prints a matrix plus one line per failing cell. `--json` writes the full evidence document; two runs with the same corpus, baseline and pins produce byte-identical output. `--candidate-dir` evaluates a staged package that has `schemas/*.schema.json` and optional `examples/{build,event,resource-estimate,ruleset,dependency-graph,cost-estimate,pricebook,catalog,deployment-manifest,quality-evaluation-run,evaluation-report}.json` outputs (`catalog.json` is read with `catalog-snapshot.schema.json`). Other example files are listed under `ignored_outputs`. They are still checked against the candidate's own producer validator where the package has their schema (`<kind>.schema.json`). An example with no schema in the package is never checked, so any schema change in a package that ships one is reported `unverified`. Every other file under `schemas/`, such as `component-registry.json`, is compared with the baseline, and a changed one is reported `unverified` because the checker does not evaluate it.

Exit status: `0` when every result matches the corpus expectation (or, with `--candidate-dir`, the candidate is compatible), `1` when a result differs or the candidate is not compatible, `2` when any setup problem is reported, including a stale pin or an unexercised change, even if the classification matches. The unit tests run in the existing `Research validation` workflow. The check itself also runs in its own advisory job, described below.

## What it checks

| Direction | Readers | Question |
| --- | --- | --- |
| `baseline-records->candidate-reader` | candidate producer validator, candidate strict reader | Does the candidate accept the established v1 inputs? |
| `candidate-outputs->unchanged-consumer` | each enrolled consumer at its pinned baseline, plus its domain checks | Can an unchanged consumer read what the candidate produces? |
| `migrated-baseline-records->rebuilt-consumer`, `candidate-outputs->rebuilt-consumer` | candidate strict and tolerant readers, domain checks | Only for a declared break: does the reviewed migration work end to end? |

Readers:

- **producer**: the same `jsonschema` setup as `contracts/v1/reference/validate_payload.py`. With the pinned requirements, `date-time` and `uri` are annotations only.
- **strict**: Draft 2020-12 with `additionalProperties: false` and RFC 3339 `date-time` and absolute `uri` asserted, modelled on the website's Ajv and `ajv-formats` gate.
- **tolerant**: the same schemas with closed objects opened, so unknown members are ignored.

Domain checks run over a bundle of build, event, resource estimate, ruleset, dependency graph, cost estimate, pricebook, catalog snapshot, deployment manifest, quality evaluation run and evaluation report: `selection-refs` (cross-record selection IDs), `revision-locks` (ruleset version, dependency graph revision and build revision locks), `metric-units` (metric name and unit agree), `expected-quantities` (decoded value and unit match what the fixture records), `pricebook-locks` (the cost estimate names the bundled build and build revision) and `price-reconciliation` (for a cost estimate that cites the bundled pricebook: each line names an enabled selection and a pricebook rate for the same catalog item, version, meter and unit price; every amount is in the quote currency; `amount = quantity × unit_price`, the subtotal is the sum of line amounts and the total is subtotal plus tax, computed without rounding; rate and selection IDs are unique; and a `complete` quote lists no unpriced selection), `catalog-refs` (each build selection names an item in the catalog snapshot the build locks, at the same version and kind), `billing-coverage` (a `complete` quote of the bundled build has a line for every enabled selection whose catalog item is `metered`, and no enabled selection's item is `unknown`) and `manifest-evidence` (the deployment manifest names the bundled build and build revision; its deployment target is a `deployment_target` selection of that build; each quality run, resource estimate and compatibility report it cites is locked to the same build revision, with the cited cost estimate's lock left to `pricebook-locks`; the cited quality run's evaluation suite is an `evaluation_suite` selection of that build; and the cited compatibility report names the catalog snapshot and dependency graph the build locks and the bundled ruleset's ID and version (a build whose ruleset lock disagrees with the ruleset is left to `revision-locks`, and a build that locks another catalog snapshot or dependency graph than the bundled one is a gap, because the report for that build state is not in the bundle), names only enabled selections of that build in its findings, counts its findings by outcome in its summary, and reads `invalid` when an error finding fails, else `indeterminate` when a finding is unknown, else `valid`). The two price checks and `billing-coverage` model `contracts/v1/tests/test_contract.py::test_pricebook_and_quote_reconcile` and some of the pricebook and cost rules in [PRICING_AND_GATES.md](../../../contracts/v1/docs/PRICING_AND_GATES.md); the limits below list what they leave out. The bundle has one pricebook slot, so a cost estimate that cites another pricebook ID cannot be reconciled. That case is reported as an `uncovered-change` gap, so the candidate reads `unverified`, not `compatible`: a pricebook republished under a new ID cannot be shown safe here, because the bundle cannot hold the old pricebook beside the new one. The bundle also has one catalog slot, so a build that locks another catalog snapshot ID is the same kind of gap for `catalog-refs` and `billing-coverage`. `catalog-refs` models the catalog half of `test_build_id_lock_and_relationships`. `manifest-evidence` models `test_deployment_manifest_evidence_ids_match` and the PRICING_AND_GATES.md rule that a manifest references the same build and revision as its quality, cost and resource evidence and its target selection; its compatibility-report half models the report fields that the reference evaluator (`contracts/v1/reference/evaluate.py`) emits in `test_cross_tier_fixture_evaluates`. A manifest that cites a quality run, cost estimate, resource estimate or compatibility report by another ID than the bundled one, or that the bundle does not hold at all, is the same kind of gap. Gaps are checked on the default bundle of stored records alone as well as with the candidate's outputs in it, so an output cannot fill a slot the stored bundle leaves empty. Gaps are reported for migrated baseline records too: a declared break whose migration leaves a manifest citing evidence the bundle does not hold reads `unverified`, and its migration does not pass, because the migration domain cell for that bundle carries the gap (the migrated records or the candidate outputs). Schema `$id` values resolve only from the loaded files; remote retrieval raises `unresolved-reference`.

## Classifications and diagnostics

Each candidate gets one of the four classifications proposed for [#588](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/588): `compatible`, `intentionally-breaking-with-migration`, `incompatible` or `unverified`. The report also gives `producer_only`, the verdict that producer validation alone would reach, so a producer-only pass is never mistaken for a consumer pass.

Setup problems are reported as their own codes and never produce a `compatible` result: `stale-pin` (an enrolled consumer's pinned manifest or schema digest differs from the baseline; its cells are skipped and compatible results become `unverified`), `fixture-unavailable`, `fixture-invalid` (including a corpus with no candidates), `baseline-unavailable` (no `IMPORT_MANIFEST.json` in the baseline), `baseline-not-frozen`, `invalid-candidate` (including two outputs of one kind, which would share one domain bundle slot; two schema files with the same `$id`; a `$schema` other than Draft 2020-12; and any error raised while evaluating a candidate), `unresolved-reference` and `uncovered-change`.

Coverage is tracked per definition. Each schema file is split into its root and its `$defs` entries, and a changed root or entry counts as exercised in a direction only when every schema that reaches it through `$ref` is read in that direction. So a change to `common.schema.json#/$defs/money` is exercised only when a candidate emits both a cost estimate and a pricebook (the only schemas that use money), and stays `unverified` otherwise, even though exercised schemas reference other parts of `common.schema.json`. A changed or removed `$defs` entry that no schema references is also a gap, because it is still exported contract surface.

A change that narrows what v1 documents may contain is a gap too unless a baseline record already fails at that narrowed keyword or subschema itself: a removed `enum` value, a new or changed `const`, a smaller `type` set, a new `required` member, a new or tighter bound, `pattern` or `format`, a removed property of a closed object, a new rule for a member v1 already allows (on an open object, or matched by `patternProperties`), a changed `$ref`, any change to `oneOf`, `not` or `if`, a new composition keyword or a subschema set to `false`. A failure anywhere else does not vouch for it, even on the same object: a declared break's own failure (such as a newly required member its migration adds) does not vouch for a banned sibling member, a new root rule or a second required member beside it. A removed property is shown only by an `additionalProperties` or `unevaluatedProperties` failure that names it, and a new `required` list only when every added member has its own failing record. Records outside the corpus can still hold the removed value, so the corpus passing is not enough. A candidate with any such gap, or that leaves an enrolled consumer with no output to read, is `unverified` unless a failure already shows it incompatible.

Each failing cell records the direction, consumer and revision, reader, fixture, schema file and JSON pointer, expected and observed outcome, and failure type (`structural`, `format` or `domain`).

## Current matrix

| Candidate | Result | What it shows |
| --- | --- | --- |
| `unchanged-baseline` | compatible | Frozen v1 reproduces. |
| `optional-field-added-not-emitted` | compatible | An optional addition passes both directions while producers do not emit it. |
| `optional-field-added-emitted` | incompatible | Once emitted, the unchanged producer validator and the strict website gate reject it; only the tolerant reader accepts it. |
| `used-field-removed` | incompatible | Fails both directions. |
| `used-field-renamed-with-migration` | intentionally breaking with migration | Unchanged consumers fail; migrated records and rebuilt readers pass. |
| `optional-made-required` | incompatible | Stored events without `subject_version` are rejected. |
| `enum-narrowed` | incompatible | The `archived` boundary record is rejected. |
| `unit-scale-changed` | incompatible | Same datatype and schemas; only the decoded quantity check catches it. |
| `cross-record-reference-broken` | incompatible | Unknown selection ID, caught by a domain check only. |
| `revision-lock-broken` | incompatible | Build locks a ruleset version the bundle does not carry. |
| `format-false-negative` | incompatible | Producer validation passes; the strict gate rejects the timestamp and URI. |
| `format-corrected` | compatible | The correction passes every reader. |
| `money-member-added-not-emitted` | compatible | An optional money member is exercised by stored and emitted cost estimates and pricebooks in both directions. |
| `line-amount-miscomputed` | incompatible | A line amount is not quantity × unit price; every schema reader accepts it, only the reconciliation catches it. |
| `mixed-currency-line` | incompatible | A euro-priced line inside a US dollar quote; v1 has no exchange-rate policy, and the line no longer matches its rate. |
| `pricebook-rate-changed-in-place` | incompatible | A rate changes under the same pricebook ID; the stored quote that cites that ID no longer reconciles. |
| `catalog-item-added` | compatible | An unselected item, even one billed `unknown`, changes nothing for the locked build or its quote. |
| `catalog-item-version-bumped-in-place` | incompatible | A selected item moves to a new version under the same snapshot ID; the stored build still locks the old version. |
| `catalog-included-item-becomes-metered` | incompatible | A selected item turns `metered` under the same snapshot ID; the stored complete quote has no line for it. |
| `catalog-selected-item-billing-unknown` | incompatible | A selected item turns `unknown`, so no quote of that build can be complete. |
| `manifest-approval-recorded` | compatible | A decided owner approval, its time and a rollback URI are accepted by every reader, and the cited evidence still applies to the locked revision. |
| `quality-run-locked-to-other-revision` | incompatible | The cited quality run moves to build revision 2; every schema reader accepts it, only the evidence check catches it. |
| `manifest-target-not-deployment-target` | incompatible | The manifest's deployment target names the evaluation suite selection, a real ID of the wrong kind. |
| `deployment-reference-made-required` | incompatible | Stored proposed manifests have no deployment reference and are rejected. |
| `compatibility-report-evidence-recorded` | compatible | Observed and expected values on a passing finding are accepted by every reader, and the report still matches its build. |
| `compatibility-report-pinned-to-other-ruleset` | incompatible | The cited report names ruleset version 1.1.0 while the build and the bundled ruleset are at 1.0.0; only the evidence check catches it. |
| `compatibility-report-summary-miscounted` | incompatible | The summary counts a skipped finding as passed, so it no longer counts the findings it reports. |
| `compatibility-report-names-unknown-selection` | incompatible | A finding names a selection the build does not have. |

Every v1 object is closed (`additionalProperties: false`) and every record pins `schema_version` to `1.0.0`. So an emitted new member, or any version bump of `schema_version`, fails an unchanged strict reader. That is a policy question for #588 and the next-version process, not something this check decides.

## Pins, ownership and enrollment

The baseline is `contracts/v1` at Research `d4bdca479f78439b3b98e7418b37acbaccbaa63c`, contract `1.0.0`, manifest SHA-256 `ef6d5801…7f554`. `schemas_sha256` is the SHA-256 of the sorted `<path> <sha256>` lines for `contracts/v1/schemas`, and it is identical at that commit and on current main. Documentation-only drift, such as the later `ADOPTION.md` link change, does not count as a stale pin. Example records are pinned by their own SHA-256.

The website pin (`5430228e2e23a8fd18dd525b789071aa48313d41`, vendoring Research `d4bdca479f78`) is copied from a comment on [#588](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/588); this check does not read the website repository.

| Consumer | Status | Owner (proposed) |
| --- | --- | --- |
| `research-producer-validator` | enrolled | Research contract owner |
| `website-gate-mirror` | enrolled, Python model | Website owner |
| `tolerant-reader` | enrolled, synthetic | Research contract owner |
| `research-reference-reconciliation` | enrolled, Python model of the frozen reference tests | Research contract owner |
| `catalog-pipeline` | unsupported, fixture-only | unassigned |

Ownership is a proposed responsibility, not evidence of acceptance. To enroll a consumer, add an entry under `consumers` with its reader behaviour, domain checks, exact revision and the manifest and schema digests it vendors, then add fixtures it relies on under `records` with provenance, owner and the behaviour they cover. Every record must pass every domain check with the rest of the default bundle around it; a `build` record that locks another catalog snapshot or dependency graph is a coverage gap for the cited compatibility report, not a failure. To add a candidate, give its schema patches or a staged package, its representative outputs, and, for a declared break, `breaking: true` with a migration. Bump `corpus_version` when fixture content changes.

## Advisory CI and evidence

[`.github/workflows/contract-compatibility.yml`](../../../.github/workflows/contract-compatibility.yml) runs the default corpus check on every pull request and on pushes to `main`, as the job `Contract compatibility (advisory)` ([#591](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/591)). It is not a required check, and adding it to branch protection or a ruleset is an owner decision on #587. It has read-only permissions and checks out without stored credentials. It does not use `continue-on-error`: any mismatch or setup problem turns it red, so a green run means a real pass.

Each run publishes:

- **Job summary**: written with `--summary "$GITHUB_STEP_SUMMARY"`. It opens with the exit status and its meaning, the revisions below and the count of each classification, then the same matrix and failing cells as the command's output.
- **Evidence artifact** `compatibility-evidence`: the `--json` document, uploaded even when the check fails and kept for 30 days. Per-run evidence stays an artifact; nothing is committed back.

The evidence artifact itself records what was checked, under `source`. `revision` is the commit under review: the pushed commit on `main`, or the branch head on a pull request. `tested_revision` and `tested_tree` are the commit and tree that were actually checked out. On `main` that commit is `revision` itself and there is no `base_revision`. A pull request run is checked out as GitHub's test merge, so `tested_revision` is that merge commit and `base_revision` is the `main` commit it merged into. The job reads the merge's parents from the commit itself and fails if the merge does not contain the recorded head (or, on a push, if the checkout is not the pushed commit). The flags are `--source-revision`, `--tested-revision` with `--tested-tree`, and `--base-revision`; each takes a full lowercase SHA. Partial provenance is refused, and so is a tested commit that differs from `revision` when no `base_revision` says it was a test merge. Without them the document holds no checkout-specific field, so it stays byte-identical across runs with the same corpus, baseline and pins.

Each failing cell in the evidence names the version pair (on its candidate), direction, consumer and revision, reader, fixture, schema file and JSON pointer, expected and observed outcome, and failure type.

To reproduce a CI result from the artifact alone, check out `source.revision`; for a pull request run, merge it into `source.base_revision` and confirm that `git rev-parse 'HEAD^{tree}'` equals `source.tested_tree` (GitHub replaces the merge commit itself on the next push). Then run the same command with the pinned requirements. The output matches the artifact exactly, apart from the `source` fields when you leave their flags out.

To evaluate a migration, add the candidate to the corpus with `breaking: true` and a `migration` (a description and the operations to apply to stored records); a staged `--candidate-dir` package cannot declare one. The checker then adds the `migrated-baseline-records->rebuilt-consumer` and `candidate-outputs->rebuilt-consumer` directions. The candidate is `intentionally-breaking-with-migration` only when it fails without the migration, every cell in both rebuilt directions passes and no change is left unexercised; otherwise a failure is `incompatible`. `used-field-renamed-with-migration` is the worked example.

## Limits

- The consumer readers are Python models. The real website decoder, its generated TypeScript types and `tsc` are not run here, so real-website results remain unverified until the website-side leg runs at the pinned revision with read-only credentials (#590).
- The strict `date-time` and `uri` checks approximate `ajv-formats`; edge cases may differ. For example, `ajv-formats` also accepts a space instead of `T` in `date-time`, which this model rejects.
- Only build, event, resource estimate, ruleset, dependency graph, cost estimate, pricebook, catalog snapshot, deployment manifest, quality evaluation run and evaluation report records are in the corpus. Catalog items and selections are read only inside catalog snapshots and builds, not as standalone documents. `catalog-item.schema.json` is a top-level schema of its own, so a change to it stays `unverified` even when a catalog snapshot is read.
- The reconciliation consumer models the frozen reference test, not a deployed service. It leaves out these PRICING_AND_GATES.md rules: a rate's validity window against the quote's `estimated_at`, rate uniqueness by catalog item, version, meter and region, the 30-day billing period and any rounding rule. It also leaves out what a deployment service must establish before a manifest reads `approved` or `deployed` (real approvals, a passed quality run against the current revision and dataset), and whether a quality run's measurements agree with its `passed` flags and status. The checker follows the [v1 intake rule](../../../docs/RESEARCH_WORKFLOW.md#formats-and-unknowns) of one item per catalog ID. If two rows share an ID, the checker reports the duplicate and uses neither row to decide billing. The reference test also checks only the line unit price's currency and multiplies in Python's default 28-digit decimal context, so a line product past 28 significant digits is rounded there and exact here.
- The reconciliation consumer also reads every output with the producer schemas, as the reference test's example-conformance test does with the pinned requirements (no format extras). So a structural failure that `research-producer-validator` reports, such as `optional-field-added-emitted`, `used-field-removed` or `used-field-renamed-with-migration`, lists this consumer as affected too.
- The advisory job runs the Python models only. It does not check out or build the website, so it cannot replace the website-side leg of #590.
