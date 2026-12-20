# Repository coverage snapshot

Refs [#509](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509).
This is a reproducible baseline for the coverage-ledger proposal, not an accepted
definition of near-exhaustiveness. It counts existing local records; it does not
add entities, resolve model aliases or change the frozen builder contract.

[`repository-snapshot.json`](repository-snapshot.json) records:

- Proposal file counts for every canonical builder kind, including zero counts.
- Pricebook file and rate counts.
- The recorded competitor-by-feature matrix denominator and each existing status.
- SHA-256 hashes of the exact input bytes, including every counted proposal file.

The committed baseline records 124 catalog proposals across 19 of 29 builder kinds,
five pricebooks containing 30 rates, and 1,920 cells (40 products × 48 features):
121 Documented and 1,799 Unknown. Exercised and Unsupported both have zero cells.
A zero proposal count does not mean the kind lacks a research issue;
the [contract mapping](../../docs/CONTRACT_MAPPING.md) assigns all 29 kinds to issues.
Proposal files are not deduplicated ecosystem entities. A Documented cell is not
an independently exercised capability, and Unknown is not Unsupported.

## Reproduce and update

From the repository root with the [research dependencies](../../requirements-research.txt):

```bash
python scripts/research_coverage.py
python scripts/research_coverage.py --check research/coverage/repository-snapshot.json
python -m unittest discover -s tests -p test_research_coverage.py -v
```

The first command emits deterministic JSON without a wall-clock timestamp or
network access. The check compares the complete rendered snapshot as exact
UTF-8 bytes, including input hashes and line endings, so even note-only or
whitespace changes are visible; when the baseline is stale it names the inputs
whose hashes changed, if any.

The committed snapshot is a point-in-time baseline identified by its input hashes. Ordinary catalog, pricing and market
pull requests do not need to regenerate it, so parallel contributions do not
conflict over it. The repository test suite instead checks that current inputs
still pass every denominator guard below and that the committed baseline is
canonical and internally consistent. It does not fail merely because the baseline
is older than its inputs, so a stale baseline describes the inputs named by its
hashes, not the current tree.

To refresh the baseline, do it in its own pull request: run `--check` to see which
inputs changed, then regenerate, review the input changes and snapshot diff
together, and update the summary counts above. Use `--output` to avoid
shell-specific encoding and newline conversions.

```bash
python scripts/research_coverage.py --output coverage.tmp.json && mv coverage.tmp.json research/coverage/repository-snapshot.json
```

Missing proposal directories fail rather than being counted as empty; existing
empty proposal directories are counted as empty.
Missing, duplicate or unknown matrix cells fail instead of shrinking the
denominator. Unknown status names, duplicate product identities, unknown catalog
kinds and ambiguous JSON also fail. This report does not replace the schema,
reference, source or evidence checks in the [submission workflow](../../docs/RESEARCH_WORKFLOW.md).

## Unmeasured dimensions and routing

No global ecosystem denominator, entity deduplication, source freshness,
independent measurement, reviewer acceptance, publication eligibility or website
adoption is inferred from these counts. In particular, eligibility remains
unmeasured rather than zero or approved. The existing
[publication handoff](../../docs/PUBLICATION_ELIGIBILITY_HANDOFF.md) retains its own
dated scope and source-use decisions. This report does not refresh them.

Scope/inclusion rules and broader entity mapping remain research #509 decisions;
the existing [T1 inventory](../T1-model-selection/model-research-inventory.json)
and its source-integrity work remain separate. Benchmark and capacity evidence
remain with research #61/#62, customer evidence with #63, and the narrower
commercial-validation decision with [the market synthesis](../market/synthesis.md).
Website publication and implementation remain with the existing website work in
Pick-Your-AI/pickyour.ai #15, #16 and #24. No owner, live issue status, repository-placement decision or research
acceptance criterion changes here.
