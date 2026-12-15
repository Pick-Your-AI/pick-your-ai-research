# Research glossary

**Branded copies:** [PDF, Word and web page](https://github.com/Pick-Your-AI/Knowledge-Base/tree/main/documents/glossaries/research)

Use the concept ID when a label can have multiple meanings. The dictionary records each published ID’s status. The tables below map research usage to existing dictionary concepts and proposals for lead review. [Definition sources](INDEX.md) · [Organization dictionary](https://github.com/Pick-Your-AI/Knowledge-Base/tree/main/dictionary)

For context fit, a selection with a 6,000-token input allowance and a 2,000-token output reservation requests 8,000 tokens in total. Compare the total to a documented combined window. An endpoint with separate input and output limits requires separate checks. The v1 field named `requested_context_tokens` stores the 6,000 in this example. [Field definitions](research/T1-model-selection/context-window.md)

## Existing dictionary IDs

| Concept | Class | Meaning and source |
| --- | --- | --- |
| model family (`term.model.family`) | `upper.Classification` | A named line of models from one provider sharing architecture lineage (e.g. Qwen3). Has no weights or context window of its own. [Inherited draft definition](https://github.com/Pick-Your-AI/Knowledge-Base/blob/2927363c509d91bd800086ca124be5f181ae9a02/dictionary/terms.json#L117-L133); [local mapping](#model-identity-mapping) |
| model release (`term.model.release`) | `upper.Artifact` | One specific published model within a family, with fixed parameter count and context window (e.g. Qwen3-32B). Capabilities such as context window belong here. [Inherited draft definition](https://github.com/Pick-Your-AI/Knowledge-Base/blob/2927363c509d91bd800086ca124be5f181ae9a02/dictionary/terms.json#L136-L154); [local mapping](#model-identity-mapping) |
| model artifact (`term.model.artifact`) | `upper.Artifact` | A concrete downloadable file set of a release in one format and precision (e.g. Qwen3-32B Q4_K_M GGUF). Size and VRAM need are properties of the artifact, not the release. [Inherited draft definition](https://github.com/Pick-Your-AI/Knowledge-Base/blob/2927363c509d91bd800086ca124be5f181ae9a02/dictionary/terms.json#L157-L177); [local mapping](#model-identity-mapping) |
| context window (`term.context.window_tokens`) | `upper.Measurement` | The maximum number of tokens (prompt plus generated output) a model release accepts in a single request, as published by the model provider. [Source](research/T1-model-selection/context-window.md) |
| requested tokens (`term.context.requested_tokens`) | `upper.Configuration` | The total tokens a build plans to send and reserve for one request: prompt tokens plus reserved output tokens. [Source](research/T1-model-selection/context-window.md) |
| reserved output tokens (`term.context.reserved_output_tokens`) | `upper.Configuration` | Tokens a selection sets aside for the model's reply within one request. [Source](research/T1-model-selection/context-window.md) |
| context policy limit (`term.context.policy_max_tokens`) | `upper.Rule` | A ceiling on tokens per request imposed by the operator's own policy, independent of the model's capability. [Source](research/T1-model-selection/context-window.md) |
| max output tokens (`term.model.max_output_tokens`) | `upper.Measurement` | The largest number of tokens a model release will generate in one response, as published by the provider. [Source](research/T1-model-selection/context-window.md) |
| monthly budget (`term.cost.monthly_budget`) | `upper.Configuration` | The user's spend cap per calendar month, in a stated currency. [Source](contracts/v1/schemas/build.schema.json) |
| estimated monthly cost (`term.cost.monthly_total`) | `upper.Measurement` | Estimated total spend per month for a build from the pricebook, in a stated currency. [Source](contracts/v1/docs/PRICING_AND_GATES.md) |
| system RAM (`term.memory.system_ram_gb`) | `upper.Measurement` | Host main memory not on an accelerator. [Source](contracts/v1/schemas/catalog-item.schema.json) |
| KV cache (`term.memory.kv_cache_bytes`) | `upper.Measurement` | Memory holding attention keys and values for tokens in flight. Grows with tokens times layers times KV heads times head size times bytes per element. [Source](research/T1-model-selection/context-window.md) |
| accelerator (`term.compute.accelerator`) | `upper.Artifact` | One physical compute device model (e.g. NVIDIA RTX 5090). Not a cloud instance. [Source](contracts/v1/schemas/component-registry.json) |
| compute SKU (`term.compute.sku`) | `upper.Offering` | A rentable or buyable machine configuration: host plus accelerator model plus accelerator count, in a region. [Source](contracts/v1/schemas/component-registry.json) |
| inference engine (`term.engine.inference_engine`) | `upper.Artifact` | Software that loads an artifact and serves generation (e.g. llama.cpp, vLLM, MLX). [Source](contracts/v1/schemas/component-registry.json) |
| device VRAM (`term.memory.device_vram_gb`) | `upper.Measurement` | Dedicated memory on one accelerator device. [Source](contracts/v1/schemas/catalog-item.schema.json) |
| total selected VRAM (`term.memory.total_selected_vram_gb`) | `upper.Measurement` | Sum of device VRAM across all accelerators in a selection. Usable as one pool only with tensor/pipeline parallelism. [Source](contracts/v1/docs/PRICING_AND_GATES.md) |
| estimated required VRAM (`term.memory.required_vram_gb`) | `upper.Measurement` | Estimated accelerator memory to serve an artifact: weights plus KV cache plus engine overhead, under stated settings. [Source](contracts/v1/schemas/resource-estimate.schema.json) |
| embedding dimensions (`term.embedding.dimensions`) | `upper.Measurement` | Length of the vector an embedding model outputs; must equal the vector index dimension. [Source](contracts/v1/schemas/catalog-item.schema.json) |

## Model identity mapping

The three model rows above reproduce Knowledge-Base's **draft** definitions at the pinned dictionary revision; they are not definitions established by T1-TAX1 or frozen Research contract terms. Their reuse is proposed for lead review, with these local limits:

- **Family:** use the inherited ID for a publisher's named model line. Research's [taxonomy](research/T1-model-selection/model-taxonomy.md#selection-fields-to-carry-forward) distinguishes task families, architecture, product identity and release/revision; it does not establish the dictionary's one-provider architecture-lineage definition for every candidate.
- **Release:** map an identified published model snapshot/revision where known. The [model-selection decision](research/T1-model-selection/ai-model.md#current-model-selection-decision) separates model identity from serving configuration. The draft's fixed parameter-count/context wording is not evidence that those values are public, universal across routes, or meaningful for every task. Use [task-native limits](research/T1-model-selection/model-taxonomy.md#what-the-research-changes) and [context semantics](research/T1-model-selection/context-window.md) for actual capability claims.
- **Artifact:** use the inherited ID for a concrete downloadable representation of a release. Research requires [exact artifact, revision and runtime/resource inputs](research/T1-model-selection/model-taxonomy.md#selection-fields-to-carry-forward); API-only offerings, bundles and training recipes are not automatically downloadable artifacts. Serving VRAM also depends on engine, cache, workload and allocation settings, as the [model record](research/T1-model-selection/ai-model.md#pricing-and-capacity) explains; it is not a fixed file-only property.

This mapping preserves the existing IDs without asserting that the draft hierarchy covers all Research models. Leads must reconcile these limits before freezing the definitions.

## Proposed IDs

| Concept | Class | Meaning and source |
| --- | --- | --- |
| build (`term.build.build`) | `upper.Configuration` | A user-authored stack revision that groups selections and objectives. [Source](contracts/v1/schemas/build.schema.json) |
| workload requirements (`term.build.workload`) | `upper.Configuration` | The usage pattern, concurrency, volume and latency requirements that drive component selection. [Source](contracts/v1/schemas/selection.schema.json) |
| catalog proposal (`term.catalog.proposal`) | `upper.Document` | A research submission of component facts in the v1 catalog shape, subject to evidence and publication review. [Source](docs/RESEARCH_WORKFLOW.md) |
| catalog lifecycle (`term.catalog.lifecycle`) | `upper.Status` | Current standing of a catalog item: active, preview, deprecated or retired. [Source](contracts/v1/schemas/catalog-item.schema.json) |
| compatibility rule (`term.rule.compatibility_rule`) | `upper.Rule` | Versioned condition with an applicability expression, assertion, severity, handling of unknowns and remediation. [Source](contracts/v1/schemas/ruleset.schema.json) |
| compatibility outcome (`term.rule.outcome`) | `upper.Status` | Result of evaluating a rule for a build: pass, fail, unknown or skipped. [Source](contracts/v1/schemas/evaluation-report.schema.json) |
| rule severity (`term.rule.severity`) | `upper.Status` | Importance of a rule finding: error, warning or info. [Source](contracts/v1/schemas/ruleset.schema.json) |
| unknown-handling policy (`term.rule.on_unknown`) | `upper.Rule` | Action prescribed when a rule lacks sufficient evidence: block, review or defer. [Source](contracts/v1/schemas/ruleset.schema.json) |
| dependency edge (`term.rule.dependency_edge`) | `upper.Rule` | Directed relationship between component kinds with a relation and activation condition. [Source](contracts/v1/schemas/dependency-graph.schema.json) |
| provenance entry (`term.evidence.provenance`) | `upper.Evidence` | A source URI, check timestamp and verification status recorded for evidence, with optional notes. [Source](contracts/v1/schemas/common.schema.json) |
| resource estimate (`term.estimate.resource`) | `upper.Measurement` | A versioned estimator result with a metric, value, unit, conditions and confidence for a particular build. [Source](contracts/v1/schemas/resource-estimate.schema.json) |
| deployment mode (`term.deployment.mode`) | `upper.Classification` | Contract classification of a deployment as api, managed, self_hosted or hybrid. [Source](contracts/v1/schemas/catalog-item.schema.json) |
| region (`term.compute.region`) | `upper.Scope` | Geographic qualifier on an infrastructure offer or rate. Scope depends on the publisher and offer. [Source](contracts/v1/schemas/pricebook.schema.json) |
| configured input allowance (`term.context.input_budget_tokens`) | `upper.Configuration` | Input tokens allocated to instructions, history, retrieved content, tool definitions and other serialized input. The selection stores this as requested_context_tokens. Add reserved_output_tokens once to calculate the combined request. [Source](research/T1-model-selection/context-window.md) |
| model publisher (`term.provider.model_publisher`) | `upper.Agent` | Organization that publishes an identified model release. [Source](contracts/v1/schemas/component-registry.json) |
| API serving provider (`term.provider.api_serving_provider`) | `upper.Agent` | Organization providing access through a specified API offering. Record the serving route even when the publisher also operates it. [Source](research/T1-model-selection/model-provider.md) |
| component kind (`term.component.kind`) | `upper.Classification` | Registry identifier selecting a component specification, such as model_provider or accelerator. [Source](contracts/v1/schemas/component-registry.json) |
| component tier (`term.component.tier`) | `upper.Classification` | One of T0 through T6 grouping component kinds by their role in a build. [Source](contracts/v1/schemas/component-registry.json) |
| catalog item (`term.catalog.item`) | `upper.Document` | Versioned component facts including kind, tier, specification, billing class and provenance. [Source](contracts/v1/schemas/catalog-item.schema.json) |
| catalog snapshot (`term.catalog.snapshot`) | `upper.Document` | An identified, revisioned collection of catalog items with a capture timestamp. [Source](contracts/v1/schemas/catalog-snapshot.schema.json) |
| selection (`term.build.selection`) | `upper.Configuration` | One build choice binding an item to a role and settings. [Source](contracts/v1/schemas/selection.schema.json) |
| research source (`term.evidence.source`) | `upper.Evidence` | Cited locator for material supporting a research claim. The data_source kind describes user knowledge input. [Source](docs/CONTRACT_MAPPING.md) |
| verification status (`term.evidence.verification_status`) | `upper.Status` | Grade recorded on a provenance entry. The v1 values are verified, user_supplied, estimated and unverified. A publisher source check alone retains unverified for new intake. [Source](docs/RESEARCH_WORKFLOW.md) |
| source check time (`term.time.checked_at`) | `upper.Scope` | Timestamp when a source was checked for the scoped provenance entry. [Source](contracts/v1/schemas/common.schema.json) |
| pricebook rate (`term.price.rate`) | `upper.Offering` | Dated price per meter for a catalog item ID and version, with currency and applicable region or conditions. [Source](contracts/v1/schemas/pricebook.schema.json) |
| billing meter (`term.price.meter`) | `upper.Measurement` | Unit that defines the billable quantity for a rate, such as gpu_hour or input_tokens_1m. [Source](contracts/v1/schemas/pricebook.schema.json) |
| money (`term.price.money`) | `upper.Measurement` | A decimal-string amount and three-letter currency code. [Source](contracts/v1/schemas/common.schema.json) |
| agent memory store (`term.memory.agent_store`) | `upper.Artifact` | Component that provides working, session or long-term agent memory. [Source](contracts/v1/schemas/catalog-item.schema.json) |
| evidence manifest (`term.evidence.manifest`) | `upper.Document` | Versioned metadata describing an external artifact, its locator, access and rights. [Source](schemas/evidence-manifest.schema.json) |
