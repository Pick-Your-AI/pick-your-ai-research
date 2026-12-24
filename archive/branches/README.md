# Branch archive

Full copies of every branch in this repo whose work is **not on `main`**, taken 2026-12-13 from `main` at `bfc802d`.

68 branches: 26 with an open PR, 12 with a PR closed without merging, 27 that never had a PR, 3 with commits pushed after their PR merged.

## Status: waiting for the leads' retention decision

This is the research-side half of one decision, shared with the Knowledge-Base intake (Pick-Your-AI/Knowledge-Base#61). The leads choose whether:

- the Knowledge-Base takes the branches in, and the research repo keeps this copy as well,
- only one of the two copies is kept, or
- neither is kept, and the tip SHAs in `manifest.json` are the record.

Until that decision is recorded, this folder is a proposal, not a default permanent copy. Disposition (processed, rejected, kept) is tracked per tip commit in the Knowledge-Base `intake-ledger/pick-your-ai-research.json`. Each `BRANCH.md` lists the commit authors, PR authors and license. The branches came in under this repo's MIT license, except `preservation/20261024/pickyour.ai-a8e85c`, which has mixed third-party licenses and is metadata-only. Third-party findings: [RIGHTS-REVIEW.md](RIGHTS-REVIEW.md).

Open-PR branches are a snapshot at the tip SHA shown; they keep moving on their own PRs, and this copy is not a review or acceptance of them.

Nothing here is live code: tests, scripts and workflows under `archive/` are not run. `brand-check` does scan `archive/`; with the CompleteTech assets out it should report nothing from here. Agent config files are renamed to `*.archived`.

## Layout

`<topic>/<branch name with / as __>/`

- `BRANCH.md`: branch, tip SHA, fork point, author, PRs, file counts, and any files the branch deleted
- `files/`: the branch's version of every added or modified file, at its repo path
- `changes.patch`: full diff from the fork point; `git apply` on that commit rebuilds the branch tree exactly (checked for all 68)

`manifest.json` has the same data for scripts. This PR only preserves. It deletes no branches and changes no settings; any cleanup would be a separate decision.

## T0-configuration (13)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [codex/cd7-envelope-timestamp-checks](T0-configuration/codex__cd7-envelope-timestamp-checks/BRANCH.md) | [#341](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/341) (closed) | 2026-10-18 Zach Wright | 1/2/0 | `40ef715d63` |
| [fix/cd3-evidence-label-0416211](T0-configuration/fix__cd3-evidence-label-0416211/BRANCH.md) | [#367](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/367) (closed) | 2026-10-18 Timothy Wayne Gregg | 6/2/0 | `ec222ac894` |
| [archive/cd13-enabled-roles-44a55](T0-configuration/archive__cd13-enabled-roles-44a55/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 1/2/0 | `c83c2bc163` |
| [research/catalog-source-policy-41-44a55](T0-configuration/research__catalog-source-policy-41-44a55/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `13b11b7eb9` |
| [docs/research40-acceptance-44a55](T0-configuration/docs__research40-acceptance-44a55/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `45b20960cb` |
| [fix/saved-fork-warning-a94](T0-configuration/fix__saved-fork-warning-a94/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `53dbb1ab1b` |
| [docs/t0-receipt-attribution-3521827b-20261019](T0-configuration/docs__t0-receipt-attribution-3521827b-20261019/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `5be09abeb0` |
| [fix/saved-build-owner-constraints-3979](T0-configuration/fix__saved-build-owner-constraints-3979/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `d29e3e9bd9` |
| [contrib/completedottech/planner-catalog-api-01a23e79](T0-configuration/contrib__completedottech__planner-catalog-api-01a23e79/BRANCH.md) | [#534](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/534) (open) | 2026-12-03 Timothy Wayne Gregg | 2/0/0 | `31cf807aba` |
| [contrib/completedottech/catalog-storage-adoption-19](T0-configuration/contrib__completedottech__catalog-storage-adoption-19/BRANCH.md) | [#538](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/538) (open) | 2026-12-03 Timothy Wayne Gregg | 4/1/0 | `c4e49b6cf6` |
| [contrib/synchronic1/pr538-isolate-pricebook-projection](T0-configuration/contrib__synchronic1__pr538-isolate-pricebook-projection/BRANCH.md) | [#570](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/570) (open) | 2026-12-12 Peter Medina | 4/1/0 | `e4112e0540` |
| [contrib/synchronic1/planner-cursor-roundtrip](T0-configuration/contrib__synchronic1__planner-cursor-roundtrip/BRANCH.md) | [#575](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/575) (open) | 2026-12-12 Peter J Medina | 3/0/0 | `97fb44dcd4` |
| [dot/509-coverage-audit](T0-configuration/dot__509-coverage-audit/BRANCH.md) | none | 2026-12-13 Timothy Wayne Gregg | 0/1/0 | `d54d3ec9d3` |

## T1-model-selection (4)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [codex/t1-model-family-coverage](T1-model-selection/codex__t1-model-family-coverage/BRANCH.md) | none | 2026-10-17 Zach Wright | 10/0/0 | `bf1adaae6f` |
| [contrib/synchronic1/t1-crosswalk-supplements](T1-model-selection/contrib__synchronic1__t1-crosswalk-supplements/BRANCH.md) | [#574](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/574) (open) | 2026-12-12 Peter J Medina | 5/0/0 | `e0724eee26` |
| [contrib/zwright8/research-refresh-526](T1-model-selection/contrib__zwright8__research-refresh-526/BRANCH.md) | [#578](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/578) (open) | 2026-12-12 Zach Wright | 5/0/0 | `2e089f3499` |
| [contrib/CompleteDotTech/t1-identity-crosswalk](T1-model-selection/contrib__CompleteDotTech__t1-identity-crosswalk/BRANCH.md) | [#526](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/526) (open) | 2026-12-13 Timothy Wayne Gregg | 5/0/0 | `bf291f0ccb` |

## T2-infrastructure (7)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [checkpoint/engine-research-completion-4afbf](T2-infrastructure/checkpoint__engine-research-completion-4afbf/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/4/0 | `1b8625cbfe` |
| [contrib/CompleteDotTech/sff-external-artifacts-f6556](T2-infrastructure/contrib__CompleteDotTech__sff-external-artifacts-f6556/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 3/0/0 | `233122a246` |
| [contrib/CompleteDotTech/sff-unit-limits-f6556](T2-infrastructure/contrib__CompleteDotTech__sff-unit-limits-f6556/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 8/0/0 | `b76e29a471` |
| [contrib/AIalliAI/t2-rules-v1](T2-infrastructure/contrib__AIalliAI__t2-rules-v1/BRANCH.md) | [#563](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/563) (open) | 2026-12-10 AIalliAI | 2/1/0 | `e8d690b803` |
| [contrib/AIalliAI/amd-rdna4-accelerators](T2-infrastructure/contrib__AIalliAI__amd-rdna4-accelerators/BRANCH.md) | [#560](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/560) (open) | 2026-12-11 AlliDev | 3/1/0 | `6620e75431` |
| [contrib/synchronic1/t2-hosting-fixture-563](T2-infrastructure/contrib__synchronic1__t2-hosting-fixture-563/BRANCH.md) | [#571](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/571) (open) | 2026-12-12 Peter J Medina | 2/1/0 | `8f489dab6c` |
| [contrib/synchronic1/pin-amd-rocm-evidence](T2-infrastructure/contrib__synchronic1__pin-amd-rocm-evidence/BRANCH.md) | [#573](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/573) (open) | 2026-12-12 synchronic1 | 3/1/0 | `d5fa25de26` |

## T4-agents-integrations (4)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [preservation/20261024/pickyour-ai-pr-repairs-20261016-221505-t4-pr69-73-validation-main-ef7040](T4-agents-integrations/preservation__20261024__pickyour-ai-pr-repairs-20261016-221505-t4-pr69-73-validation-main-ef7040/BRANCH.md) | none | 2026-10-24 Timothy Wayne Gregg | 41/0/0 | `380754c79b` |
| [preservation/20261024/pickyour-ai-pr-repairs-20261016-221505-t4-pr69-73-validation-summary-50f2b0](T4-agents-integrations/preservation__20261024__pickyour-ai-pr-repairs-20261016-221505-t4-pr69-73-validation-summary-50f2b0/BRANCH.md) | none | 2026-10-24 Timothy Wayne Gregg | 1/0/0 | `d1a334354d` |
| [contrib/completedottech/correct-strands-evidence-52](T4-agents-integrations/contrib__completedottech__correct-strands-evidence-52/BRANCH.md) | [#537](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/537) (open) | 2026-12-03 Timothy Wayne Gregg | 0/2/0 | `cf5e2a3674` |
| [contrib/synchronic1/pinned-strands-session-evidence](T4-agents-integrations/contrib__synchronic1__pinned-strands-session-evidence/BRANCH.md) | [#569](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/569) (open) | 2026-12-12 synchronic1 | 0/2/0 | `9ebbe249e9` |

## T5-training-fine-tuning (4)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [fix/t2-s3-handoff-state](T5-training-fine-tuning/fix__t2-s3-handoff-state/BRANCH.md) | [#169](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/169) (closed) | 2026-10-17 Timothy Wayne Gregg | 0/3/0 | `2a051cd8a0` |
| [fix/dataset-artifact-handoff-95d1d](T5-training-fine-tuning/fix__dataset-artifact-handoff-95d1d/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/4/0 | `9458c99396` |
| [contrib/completedottech/missing-catalog-kinds-51](T5-training-fine-tuning/contrib__completedottech__missing-catalog-kinds-51/BRANCH.md) | [#536](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/536) (open) | 2026-12-06 AlliDev | 36/3/0 | `ed400130f1` |
| [contrib/synchronic1/t5-unassessed-dataset-evidence](T5-training-fine-tuning/contrib__synchronic1__t5-unassessed-dataset-evidence/BRANCH.md) | [#576](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/576) (open) | 2026-12-12 Peter J Medina | 37/3/0 | `67a0c1bf43` |

## T6-deployment-operations (11)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [feat/t6-evaluation](T6-deployment-operations/feat__t6-evaluation/BRANCH.md) | [#115](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/115) (closed) | 2026-10-17 Timothy Wayne Gregg | 1/0/0 | `9f403b4252` |
| [feat/t6-deployment](T6-deployment-operations/feat__t6-deployment/BRANCH.md) | [#116](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/116) (closed) | 2026-10-17 Timothy Wayne Gregg | 1/0/0 | `9a5efb79b6` |
| [feat/t6-monitoring](T6-deployment-operations/feat__t6-monitoring/BRANCH.md) | [#118](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/118) (closed) | 2026-10-17 Timothy Wayne Gregg | 1/0/0 | `56a25ed3cc` |
| [feat/t6-guardrails](T6-deployment-operations/feat__t6-guardrails/BRANCH.md) | [#120](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/120) (closed) | 2026-10-17 Timothy Wayne Gregg | 1/0/0 | `f4721c123c` |
| [feat/t6-cost-normalisation](T6-deployment-operations/feat__t6-cost-normalisation/BRANCH.md) | [#113](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/113) (closed) | 2026-10-17 Timothy Wayne Gregg | 1/0/0 | `14783c517d` |
| [test/t6-calculator-regressions](T6-deployment-operations/test__t6-calculator-regressions/BRANCH.md) | [#141](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/141) (closed) | 2026-10-17 Timothy Wayne Gregg | 1/1/0 | `c58d2bf047` |
| [t6/deployment-operations](T6-deployment-operations/t6__deployment-operations/BRANCH.md) | [#121](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/121) (merged) | 2026-10-17 Timothy Wayne Gregg | 9/0/0 | `e545be38c6` |
| [research/t6-followup-reconciliation](T6-deployment-operations/research__t6-followup-reconciliation/BRANCH.md) | [#192](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/192) (merged) | 2026-10-17 Timothy Wayne Gregg | 1/4/0 | `878f4dc764` |
| [fix/guardrail-received-boundaries-d42b](T6-deployment-operations/fix__guardrail-received-boundaries-d42b/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `9b4d43cdeb` |
| [snapshot/monitoring-qualified-units-c41a802e-20261019](T6-deployment-operations/snapshot__monitoring-qualified-units-c41a802e-20261019/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `5714ac3255` |
| [snapshot/monitoring-offering-scope-7e9bab-20261018](T6-deployment-operations/snapshot__monitoring-offering-scope-7e9bab-20261018/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `e810ecdde1` |

## ces-2027 (2)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [contrib/completedottech/ces-hardware-shortlist-01a23e79](ces-2027/contrib__completedottech__ces-hardware-shortlist-01a23e79/BRANCH.md) | [#535](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/535) (open) | 2026-12-03 Timothy Wayne Gregg | 1/0/0 | `074ffe7f01` |
| [contrib/synchronic1/ces-hardware-evidence-map](ces-2027/contrib__synchronic1__ces-hardware-evidence-map/BRANCH.md) | [#579](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/579) (open) | 2026-12-14 Timothy Wayne Gregg | 2/0/0 | `0d8bdaf3ee` |

## coverage (3)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [contrib/CompleteDotTech/coverage-ledger](coverage/contrib__CompleteDotTech__coverage-ledger/BRANCH.md) | [#511](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/511) (open) | 2026-11-19 Timothy Wayne Gregg | 4/3/0 | `fca237d112` |
| [contrib/synchronic1/coverage-required-proposal-dirs](coverage/contrib__synchronic1__coverage-required-proposal-dirs/BRANCH.md) | [#572](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/572) (open) | 2026-12-12 Peter Medina | 4/3/0 | `7a7deae29a` |
| [contrib/zwright8/research-refresh-511](coverage/contrib__zwright8__research-refresh-511/BRANCH.md) | [#577](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/577) (open) | 2026-12-12 Zach Wright | 4/3/0 | `b636b5ec5e` |

## market (5)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [fix/mr09-duplicate-json-keys](market/fix__mr09-duplicate-json-keys/BRANCH.md) | [#255](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/255) (closed) | 2026-10-18 Timothy Wayne Gregg | 0/3/0 | `d9cadbca17` |
| [archive/reviewed-mr57-mr58-78b6](market/archive__reviewed-mr57-mr58-78b6/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/2/0 | `78b6fbb4f0` |
| [contrib/mr09-reviewed-launcher-checkpoint-68d493](market/contrib__mr09-reviewed-launcher-checkpoint-68d493/BRANCH.md) | none | 2026-10-19 Timothy Wayne Gregg | 3/9/0 | `a5f2311fbf` |
| [contrib/synchronic1/followup-566-22dec6e](market/contrib__synchronic1__followup-566-22dec6e/BRANCH.md) | [#567](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/567) (open) | 2026-12-11 Peter J Medina | 2/6/0 | `22dec6e52a` |
| [contrib/AIalliAI/heading-anchor-check](market/contrib__AIalliAI__heading-anchor-check/BRANCH.md) | [#566](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/566) (open) | 2026-12-11 AIalliAI | 2/5/0 | `af667e5405` |

## process-and-docs (11)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [docs/apple-delivery-plan](process-and-docs/docs__apple-delivery-plan/BRANCH.md) | [#99](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/99) (merged) | 2026-10-16 Timothy Wayne Gregg | 1/4/0 | `5b0540747b` |
| [docs/bradagi-early-contributor](process-and-docs/docs__bradagi-early-contributor/BRANCH.md) | none | 2026-10-17 Timothy Wayne Gregg | 0/1/0 | `9496389c14` |
| [proposal/market-completion-union-c986](process-and-docs/proposal__market-completion-union-c986/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/3/0 | `926f1e3e25` |
| [proposal/market-completion-current-main-c986](process-and-docs/proposal__market-completion-current-main-c986/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/3/0 | `999630ab4f` |
| [contrib/CompleteDotTech/applications-parent-509-20261023](process-and-docs/contrib__CompleteDotTech__applications-parent-509-20261023/BRANCH.md) | none | 2026-10-23 Timothy Wayne Gregg | 1/0/0 | `3b220b488c` |
| [preservation/20261024/pickyour.ai-a8e85c](process-and-docs/preservation__20261024__pickyour.ai-a8e85c/BRANCH.md) | none | 2026-10-24 Timothy Wayne Gregg | 103/1/0 | `cbcef35822` |
| [contrib/CompleteDotTech/agent-review-policy-org-prompts](process-and-docs/contrib__CompleteDotTech__agent-review-policy-org-prompts/BRANCH.md) | none | 2026-11-03 Timothy Wayne Gregg | 4/2/0 | `e353c30a0b` |
| [contrib/lmvdz/outreach-drafts](process-and-docs/contrib__lmvdz__outreach-drafts/BRANCH.md) | [#539](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/539) (open) | 2026-12-05 Lars | 23/0/0 | `6a03945fa4` |
| [pullfrog-review](process-and-docs/pullfrog-review/BRANCH.md) | [#542](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/542) (closed) | 2026-12-05 karutoil | 2/1/0 | `2b9f01ab40` |
| [contrib/AIalliAI/format-checks](process-and-docs/contrib__AIalliAI__format-checks/BRANCH.md) | [#565](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/565) (open) | 2026-12-11 AIalliAI | 0/3/0 | `d508f0572e` |
| [dot/551-llms-inoculation](process-and-docs/dot__551-llms-inoculation/BRANCH.md) | none | 2026-12-13 Timothy Wayne Gregg | 0/2/0 | `a0bf679caa` |

## tooling (4)

| Branch | PR | Last commit | Files (A/M/D) | Tip |
|---|---|---|---|---|
| [fix/credential-source-contradictions-20261018](tooling/fix__credential-source-contradictions-20261018/BRANCH.md) | none | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `400f91d52e` |
| [contrib/CompleteDotTech/mr09-canonical-tempdir-3979](tooling/contrib__CompleteDotTech__mr09-canonical-tempdir-3979/BRANCH.md) | [#448](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/448) (closed) | 2026-10-18 Timothy Wayne Gregg | 0/1/0 | `cbc5922769` |
| [contrib/AIalliAI/proposal-source-check](tooling/contrib__AIalliAI__proposal-source-check/BRANCH.md) | [#562](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/562) (open) | 2026-12-10 AIalliAI | 2/0/0 | `b131593124` |
| [contrib/synchronic1/source-check-recursive-proposals](tooling/contrib__synchronic1__source-check-recursive-proposals/BRANCH.md) | [#568](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/568) (open) | 2026-12-12 Peter J Medina | 2/0/0 | `fec93f1035` |
