# T2 rule groups: what frozen v1 can express

Issue: #9 · Contract review: #40 · Status: research crosswalk, 2026-12-10

This note maps each T2 prose rule group in [engine-compatibility.md](engine-compatibility.md), [compute-capacity.md](compute-capacity.md) and [hosting-rules.md](hosting-rules.md) to the v1 `Ruleset` syntax ([ruleset.schema.json](../../../contracts/v1/schemas/ruleset.schema.json)) and to the 45 starter rules in [core-ruleset.json](../../../contracts/v1/baseline/core-ruleset.json). It approves no rule and changes no contract. The "Blocked by" column summarizes the source notes and the v1 limits identified by this crosswalk; it does not record new contract decisions.

## Limits of v1 that apply to every group

- One clause, one fixed severity. The constraint, evidence and applicability clauses must be three rules. Collapsing them into reason codes is CD-1 (#40).
- The expression language compares JSON values. It has no evidence objects, so it cannot tell "absent from a source-complete list" (fail) from "absent from an unmarked list" (unknown). Every group that depends on that difference needs the CD-3 evidence-completeness work.
- Array checks (`intersects`, `subset_of`, `contains`) compare independent lists. The prose says that a list intersection is necessary, not sufficient, for joint support.
- Metrics are a fixed enum. Memory estimates come only from a version-pinned `ResourceEstimate`; the evaluator never guesses runtime memory.

## Crosswalk

| T2 group | Closest v1 starter rule(s) | What v1 can express now | Blocked by |
| --- | --- | --- | --- |
| ENGINE-01 artifact loader and architecture | `rule.engine.model.format`, `rule.training.artifact.engine` | A format-list intersection screen (already in the starter rules). Not the exact release, plugin or architecture path. | Exact support tuples and plugin revisions (#40 next-version design). |
| ENGINE-02 / COMPUTE-02 joint backend and precision | `rule.engine.accelerator.backend`, `rule.precision.engine`, `rule.precision.accelerator` | A backend-list intersection and selected-precision membership checks (`contains`, already in the starter rules). Not one joint tuple. | CD-3 configuration key and CD-6 lineage; one shared family with #81 D-R3. |
| ENGINE-03 adapter lineage | `rule.training.base.lineage`, `rule.training.artifact.engine` | Base reference and artifact format checks. Not loading mode (routing, batching, composition). | #40 review of lineage and conditional-support fields. |
| ENGINE-04 API feature and request contract | none | Only `supports_tool_calling` on the engine. | #81 W-R1 workload `output_format` and build `output_enforcement` are not v1 fields. |
| COMPUTE-01 per-device memory | `rule.vram.estimate.fit`, `rule.vram.per.device.fit` | Comparison with a version-pinned estimate (already in the starter rules). Not interval upper bounds or usable allocation. | #40 choice of interval representation; CD-2 per-pool co-residency. |
| COMPUTE-03 KV memory demand | none directly; feeds `inference.*` estimates | Nothing beyond the estimate metrics. | Architecture, cache dtype and strategy metadata (#40). |
| COMPUTE-04 multi-GPU allocation | `rule.compute.accelerator.count`, `rule.tensor.parallel.devices`, `rule.tensor.parallel.engine.support` | Device count and TP size checks (already in the starter rules). v1 also carries accelerator selection `/settings/tensor_parallel_groups` and compute profile selection `/settings/instances`; these do not express TP/PP/DP/EP placement. | #81 `placement` and per-pool semantics (#40). |
| t2-hosting-private-networking | none | **The constraint clause, with the host-side input**, as a service-level screen of the single enabled primary host. Not the selected region, and not a secondary host: the clause can skip while one requests private isolation. Proposed as a JSON line in [hosting-rules.md](hosting-rules.md#t2-hosting-private-networking) and tested in `tests/test_t2_hosting_private_networking_rule.py`. | The workload `network` input (#81 W-R8) for the "public host, private workload" case; CD-1 for the evidence and applicability clauses. |
| t2-hosting-mounted-storage-locality | none | Region and `hosting_ref` equality between storage and compute. Not "this storage is directly mounted". | CD-6 mount-versus-fetch links and CD-9 provider-location mapping. |
| t2-hosting-offering-membership | `rule.host.accelerator.catalog`, `rule.host.region` | `rule.host.accelerator.catalog` checks `accelerator_refs` membership and `rule.host.region` compares the selected host `/settings/region` with the build `/objectives/region` (a `/spec/regions` `contains` check could be written in v1 but is not a starter rule). A negative result is not safe without completeness evidence. | CD-3 and CD-9 evidence completeness and location mapping. |

## Result

Of the eleven T2 groups, one constraint clause (private networking, as a service-level screen of the primary host) can be written in v1 syntax without a contract change, and this note's companion change proposes it. Necessary-condition screens for seven other groups (ENGINE-01, ENGINE-02, ENGINE-03, COMPUTE-01, COMPUTE-02, COMPUTE-04 and offering membership) are already in the starter ruleset. The remaining work is contract work under #40 (CD-1, CD-2, CD-3, CD-6, CD-9 and #81), not rule conversion.
