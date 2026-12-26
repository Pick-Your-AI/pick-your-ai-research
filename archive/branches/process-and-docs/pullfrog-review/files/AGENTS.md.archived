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

## Automated review

Pullfrog reviews every pull request and every new issue in this repo, running
`deepseek-v4.1-flash-fast` through the Coral Bricks gateway. Two workflows:
`.github/workflows/pullfrog-review.yml` for pull requests and
`.github/workflows/pullfrog-issue-review.yml` for issues. Both post as `pullfrog[bot]`.

**Both reviewers are advisory.** Neither is a required check and neither blocks a merge.
Their threads still get resolved, but nobody waits on them and nobody has to act on a
finding.

Add the `no-review` label to a pull request or an issue to skip it. Pullfrog reviews a
pull request once, when it opens or becomes ready for review, so pushing a fix does not
trigger another round.

### Handling review feedback

1. Poll the pull request for new reviewer comments.
2. For each finding, decide whether it is real and in scope. Fix it if so. If it is not,
   say why in a reply (wrong, out of scope, or already handled) and move on.
3. Commit the fix and push.
4. Reply on the thread naming what changed (for example `fixed in <sha>`), or give the
   reason you are declining, then resolve the thread either way.

On issues, Pullfrog posts at most one comment, and only when something would change what
a maintainer does next. Most issues get no comment at all. It never labels, closes or
edits an issue, so there is nothing to resolve there.
