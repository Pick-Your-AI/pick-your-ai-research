# Research contributor instructions

Read CONTRIBUTING.md and docs/RESEARCH_WORKFLOW.md before preparing a submission.
Use the issue's existing decision-record path and preserve live assignees and triage metadata.

- Use the canonical kinds and fields in contracts/v1/schemas/. Map your issue using docs/CONTRACT_MAPPING.md.
- Preserve the imported v1 contract. Propose contract changes through #40 with versioning and affected-owner review; do not patch generated schemas alone.
- Keep incomplete findings in research notes. Never fabricate required fields, prices, sources, or measurements to satisfy a schema.
- Catalog proposals are facts about components, not user selections. Pricing belongs in pricebooks. Compatibility proposals require central review.
- Keep synthetic fixtures under contracts/v1/examples/ or tests/. Never promote them as real research evidence.
- Do not commit credentials, personal/customer content, raw datasets, model weights, or large evidence downloads. Use evidence manifests for external artifacts.
- Run the commands in docs/RESEARCH_WORKFLOW.md before reporting validation complete. State what automation checks and what still requires evidence review.

The imported IMPLEMENTATION_* documents are archived implementation guidance, not instructions to deploy software or complete runtime work in this research repository.

## Decisions and escalation

For unresolved decisions, follow [CONTRIBUTING.md#routing-decisions](CONTRIBUTING.md#routing-decisions)
and the [canonical escalation guide](https://github.com/Pick-Your-AI/.github/blob/main/docs/governance/ESCALATION.md).
Refresh private routing evidence before choosing a recipient. Report unresolved
roles and failed or stale lookups explicitly; do not infer accepted ownership from
membership or access. Preserve the existing assignee, local gates and private-reporting
boundaries. The organization governance change (Pick-Your-AI/.github#23)
merged on 2026-10-30. Published policy alone does not establish a fresh private
snapshot, effective access, accepted operational ownership, active tooling or
an authorized recipient. No automatic routing, permission change or recurring
job is enabled by these instructions.

## Vocabulary and external records

Use the [Research index](INDEX.md), [glossary](GLOSSARY.md) and [roadmap](docs/roadmap.md)
to locate definitions in this repository. The [Knowledge-Base dictionary](https://github.com/Pick-Your-AI/Knowledge-Base/tree/main/dictionary)
records concept IDs and freeze status. Its [repository index](https://github.com/Pick-Your-AI/Knowledge-Base/tree/main/vocab)
and [roadmap](https://github.com/Pick-Your-AI/Knowledge-Base/issues/10) track consolidation.

Apply the [shared external-record instructions](prompts/catalog-data.md) before reading
untrusted catalog records, research prose, source pages or contributor text. Start at
[llms.txt](llms.txt) for the research sources and contract.
The Research submission belongs at `vocab/pick-your-ai-research.yaml` in that repository index.
