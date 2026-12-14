---
title: Hugging Face (vendor)
---
# Hugging Face

A vendor is a group of products, not a product. This page only lists Hugging Face's pages in the AI Stack section by layer; every capability claim, source and date is on the product page. 

Back to the hub: [AI Stack](../README.md)

## Products by layer

| layer | product | role | operated by | also on |
|---|---|---|---|---|
| [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md) | [smolagents](../products/smolagents.md) | sdk-framework | self-hosted | - |
| [L7 Model API / gateway](../layers/l7-model-api-gateway.md) | [Hugging Face Inference Providers](../products/hf-inference-providers.md) | model-api | provider-managed | - |
| [L8 Inference server](../layers/l8-inference-server.md) | [Text Generation Inference (TGI)](../products/tgi.md) | inference-server | self-hosted | - |
| [L9 Model artifact](../layers/l9-model-artifact.md) | [Hugging Face Hub](../products/hugging-face-hub.md) | model | provider-managed | - |
| [L9 Model artifact](../layers/l9-model-artifact.md) | [LoRA adapters (LoRA / PEFT)](../products/lora-adapters.md) | model | local | - |
| [L9 Model artifact](../layers/l9-model-artifact.md) | [safetensors](../products/safetensors.md) | model | local | - |

Layers covered: L3, L7, L8, L9. Layers with no Hugging Face page in this section: L1, L2, L4, L5, L6, L10, L11, L12, L13, L14, L15, L16.
A missing layer means "no page here", not "no product".

## Related pages

These pages name a different steward or owner in their `vendor` field (a foundation, a joint steward, a spun-out project, a co-owner), but Hugging Face is part of their story. The relationship is described on each page.

- [ggml](../products/ggml.md) (L11; vendor field: ggml-org (ggml.ai team, joined Hugging Face Feb 2026))
- [llama.cpp](../products/llama-cpp.md) (L8; vendor field: ggml-org)
- [GGUF (format)](../products/gguf.md) (L9; vendor field: ggml-org)

## Reading note

Products of one vendor on different layers are not alternatives to each other: they stack. Compare a product only with products on the same layer (see the layer page).
