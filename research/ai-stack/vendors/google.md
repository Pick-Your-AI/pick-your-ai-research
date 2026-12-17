---
title: Google (vendor)
---
# Google

A vendor is a group of products, not a product. This page only lists Google's pages in the AI Stack section by layer; every capability claim, source and date is on the product page. Google Cloud, Google DeepMind and Firebase products are grouped here.

Back to the hub: [AI Stack](../README.md)

## Products by layer

| layer | product | role | operated by | also on |
|---|---|---|---|---|
| [L1 Application / product](../layers/l1-application.md) | [Gemini app](../products/gemini-app.md) | app | provider-managed | - |
| [L1 Application / product](../layers/l1-application.md) | [Gemini CLI](../products/gemini-cli.md) | app | local | - |
| [L1 Application / product](../layers/l1-application.md) | [Gemini Enterprise (formerly Google Agentspace)](../products/gemini-enterprise.md) | app | provider-managed | - |
| [L1 Application / product](../layers/l1-application.md) | [Google Jules](../products/google-jules.md) | app | provider-managed | - |
| [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md) | [Genkit](../products/genkit.md) | sdk-framework | self-hosted | - |
| [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md) | [Google Agent Development Kit (ADK)](../products/google-adk.md) | sdk-framework | self-hosted | - |
| [L6 Managed agent platform](../layers/l6-managed-agent-platform.md) | [Gemini Enterprise Agent Runtime (Agent Runtime in Gemini Enterprise Agent Platform; formerly Vertex AI Agent Engine)](../products/gemini-enterprise-agent-runtime.md) | managed-platform | provider-managed | - |
| [L7 Model API / gateway](../layers/l7-model-api-gateway.md) | [Gemini API (Google AI Studio / Gemini Developer API)](../products/gemini-api.md) | model-api | provider-managed | - |
| [L7 Model API / gateway](../layers/l7-model-api-gateway.md) | [Vertex AI (now the "Gemini platform" on Google Cloud)](../products/vertex-ai.md) | model-api | provider-managed | - |
| [L9 Model artifact](../layers/l9-model-artifact.md) | [Gemini models (Google)](../products/gemini-models.md) | model | provider-managed | - |
| [L9 Model artifact](../layers/l9-model-artifact.md) | [Gemma (Google open-weight)](../products/gemma.md) | model | hybrid | - |
| [L10 ML framework / graph runtime](../layers/l10-ml-framework.md) | [JAX](../products/jax.md) | framework | local | - |
| [L10 ML framework / graph runtime](../layers/l10-ml-framework.md) | [TensorFlow](../products/tensorflow.md) | framework | local | - |
| [L13 Driver / OS / container](../layers/l13-driver-os-container.md) | [gVisor](../products/gvisor.md) | os-infra | self-hosted | - |
| [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md) | [Google Compute Engine (GPU machines)](../products/google-compute-engine.md) | compute | provider-managed | - |
| [L16 Silicon / hardware](../layers/l16-silicon-hardware.md) | [Google Cloud TPU (v5e, v5p, v6e Trillium, v7 Ironwood)](../products/google-tpu.md) | hardware | provider-managed | - |

Layers covered: L1, L3, L6, L7, L9, L10, L13, L14, L16. Layers with no Google page in this section: L2, L4, L5, L8, L11, L12, L15.
A missing layer means "no page here", not "no product".

## Related pages

These pages name a different steward or owner in their `vendor` field (a foundation, a joint steward, a spun-out project, a co-owner), but Google is part of their story. The relationship is described on each page.

- [Agent2Agent Protocol (A2A)](../products/a2a.md) (L4; vendor field: Linux Foundation (Agentic AI Foundation, Growth Stage project; contributed by Google))
- [Kubernetes](../products/kubernetes.md) (L13; vendor field: CNCF)
- [XLA (OpenXLA)](../products/xla.md) (L10; vendor field: OpenXLA project (Google and partners))

## Reading note

Products of one vendor on different layers are not alternatives to each other: they stack. Compare a product only with products on the same layer (see the layer page).
