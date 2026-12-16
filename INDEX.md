# Research vocabulary index

Use the registry to identify a component kind, then follow the mapping to its research issue. The glossary explains terms shared with other repositories. [Glossary](GLOSSARY.md) · [Research roadmap](docs/roadmap.md)

| Definition source | What it defines |
| --- | --- |
| [contracts/v1/schemas/component-registry.json](contracts/v1/schemas/component-registry.json) | All 29 kind IDs, tier membership, cardinality and activation. |
| [docs/CONTRACT_MAPPING.md](docs/CONTRACT_MAPPING.md) | Routes each kind to its issue and decision record. Separates research sources, user data sources and storage. |
| [contracts/v1/schemas/catalog-item.schema.json](contracts/v1/schemas/catalog-item.schema.json) | Component properties, kind-specific specifications and catalog lifecycle. |
| [contracts/v1/schemas/common.schema.json](contracts/v1/schemas/common.schema.json) | Shared identifier, money and provenance types, including verification status. |
| [contracts/v1/schemas/build.schema.json](contracts/v1/schemas/build.schema.json) | Build revisions, objectives and build lifecycle. |
| [contracts/v1/schemas/selection.schema.json](contracts/v1/schemas/selection.schema.json) | Per-build selections, settings and token reservations. |
| [contracts/v1/schemas/catalog-snapshot.schema.json](contracts/v1/schemas/catalog-snapshot.schema.json) | Revisioned set of component records used to resolve selections. |
| [contracts/v1/schemas/pricebook.schema.json](contracts/v1/schemas/pricebook.schema.json) | Rate identity, meter, validity, region, conditions and currency. |
| [contracts/v1/schemas/cost-estimate.schema.json](contracts/v1/schemas/cost-estimate.schema.json) | Quote lines, quantities, methods, coverage and confidence. |
| [contracts/v1/schemas/resource-estimate.schema.json](contracts/v1/schemas/resource-estimate.schema.json) | Resource estimates, units, assumptions and estimator identity. |
| [contracts/v1/schemas/quality-evaluation-run.schema.json](contracts/v1/schemas/quality-evaluation-run.schema.json) | Quality measurements, datasets, scores and run identity. |
| [contracts/v1/schemas/ruleset.schema.json](contracts/v1/schemas/ruleset.schema.json) | Rule predicates, severity and handling of unknown values. |
| [contracts/v1/schemas/evaluation-report.schema.json](contracts/v1/schemas/evaluation-report.schema.json) | Compatibility outcomes and diagnostics for a build revision. |
| [contracts/v1/baseline/core-ruleset.json](contracts/v1/baseline/core-ruleset.json) | Baseline rules and their identifiers, including context fit. |
| [contracts/v1/baseline/core-dependency-graph.json](contracts/v1/baseline/core-dependency-graph.json) | Cross-kind dependencies and activation conditions. |
| [contracts/v1/schemas/dependency-graph.schema.json](contracts/v1/schemas/dependency-graph.schema.json) | Directed edge relations, endpoints and activation vocabulary. |
| [contracts/v1/schemas/deployment-manifest.schema.json](contracts/v1/schemas/deployment-manifest.schema.json) | Deployment state, approvals and rollout strategy. |
| [contracts/v1/schemas/event.schema.json](contracts/v1/schemas/event.schema.json) | Event subject types and identifiers. |
| [contracts/v1/sql/postgres_reference.sql](contracts/v1/sql/postgres_reference.sql) | Reference table and column names for persistence. |
| [research/T0-configuration/display-labels/v1.0.0.json](research/T0-configuration/display-labels/v1.0.0.json) | Human-facing labels keyed to v1 identifiers. |
| [schemas/evidence-manifest.schema.json](schemas/evidence-manifest.schema.json) | Identity, location, version, access and rights metadata for external evidence. |
| [docs/RESEARCH_WORKFLOW.md](docs/RESEARCH_WORKFLOW.md) | Distinguishes notes, proposals, source checks, independent verification and acceptance. |
| [research/T1-model-selection/context-window.md](research/T1-model-selection/context-window.md) | Field-level semantics of model limits, configured input and output reservations. |
| [contracts/v1/docs/PRICING_AND_GATES.md](contracts/v1/docs/PRICING_AND_GATES.md) | Conditions for quoting costs, estimating capacity and interpreting quality. |
| [research/T1-model-selection/model-family-contract-proposal.md](research/T1-model-selection/model-family-contract-proposal.md) | T1-TAX1 proposal for task-specific limits and artifact composition; not model-family definitions. |
| [docs/market-research/research-methodology.md](docs/market-research/research-methodology.md) | Definitions of market evidence grades, confidence, scoring and acceptance. |
| [llms.txt](llms.txt) | Agent entry point linking vocabulary, contract schemas, proposals, and external-text rules. |
| [prompts/catalog-data.md](prompts/catalog-data.md) | Prompt-injection inoculation block and candidate external-text sources (`data-quality#9`). |
| [AGENTS.md](AGENTS.md) | Repository agent instructions, workflow boundaries, and evidence/contract authority rules. |
| [SECURITY.md](SECURITY.md) | Private-data exclusion rules and security reporting boundaries. |

The glossary under review in [PR #544](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/544) is a proposal. Catalog and pricebook proposals are instances of the contract.
