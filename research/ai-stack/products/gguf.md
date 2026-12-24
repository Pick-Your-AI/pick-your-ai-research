---
title: GGUF (format)
layer: L9
also_layers: []
role: model
operated_by: local
license: open-source (spec lives in the ggml repo, MIT; see repo LICENSE)
maturity: GA (spec version 3; source: gguf.md, accessed 2026-12-08)
vendor: ggml-org
---
# GGUF (format)
GGUF is a binary file format for storing a model for inference with GGML and executors built on it, such as llama.cpp. A single file holds the tensors plus metadata (hyperparameters, architecture, tokenizer data), so a runtime can load it without a separate config. It is defined in the ggml repository by the ggml project. It is a file format, not a runtime, and not a quantisation algorithm: the quantisation types it can carry are listed below. Models are usually developed in PyTorch or another framework and converted to GGUF.

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Runs on (read by): [ggml](ggml.md) and executors on it: [llama.cpp](llama-cpp.md), [Ollama](ollama.md), [LocalAI](localai.md), [LM Studio](lm-studio.md), [Jan](jan.md) (the last three from their own docs, not rechecked here)
- Distributed via: [Hugging Face Hub](hugging-face-hub.md)
- Alternatives (same layer): [safetensors](safetensors.md), [ONNX](onnx.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Purpose | file format for inference with GGML-based executors; fast loading and saving, easy to read | VERIFIED | https://github.com/ggml-org/ggml/blob/master/docs/gguf.md (2026-12-08) |
| Structure | key-value metadata (replacing GGJT's untyped list), tensor info, then tensor data aligned per `general.alignment`; magic number, version field (version 3) | VERIFIED | same (2026-12-08) |
| Extensibility | new metadata can be added without breaking old models; `mmap` compatible | VERIFIED | same (2026-12-08) |
| Quantisation | tensor types include Q4_K, IQ1_S, IQ2_XXS, IQ3_S, IQ4_XS and others; `general.quantization_version` required when any tensor is quantised | VERIFIED | same (2026-12-08) |
| Naming | convention `<BaseName>-<Size>-<FineTune>-<Version>-<Encoding>-<Type>-<Shard>.gguf`, e.g. `...-Q4_K_M.gguf`; types include LoRA, mmproj and mtp sidecar files | VERIFIED | same (2026-12-08) |
| Tokenizer | metadata namespace for the tokenizer travels in the same file (`tokenizer.*` keys) | VERIFIED (concept; key names not listed here) | same (2026-12-08) |
| Byte order | little-endian by default; big-endian possible but not detectable from the file | VERIFIED | same (2026-12-08) |
| Safety | plain data structure, no pickle; the spec describes data layout only, no code execution is mentioned | VERIFIED (no pickle mention) | same (2026-12-08) |

## Limits and gotchas
- Q4_K_M and similar names are llama.cpp "mixes" of tensor types; the file stores per-tensor types, so the label is a convention.
- The spec's LoRA metadata section is marked TODO, so adapter metadata is not fully standardised.
- Big-endian files cannot be identified from the header.
- Mostly single-ecosystem: vLLM and others read GGUF only partly (not verified here).

## Run it locally?
Yes: download a `.gguf` (for example from Hugging Face) and run `llama serve -hf <repo>` or `llama.cpp` with the file path. Convert your own checkpoints with the llama.cpp conversion scripts.

## Pricing
Checked 2026-12-08 · pricing page: none (free file format; spec lives in https://github.com/ggml-org/ggml, licence https://github.com/ggml-org/ggml/blob/master/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| GGUF format / ggml repo | file format and reference code | free; MIT License ("Copyright (c) 2023-2026 The ggml authors") | n/a | VERIFIED | https://raw.githubusercontent.com/ggml-org/ggml/HEAD/LICENSE, 2026-12-08 |
| Cost effect: weight memory | VRAM/RAM needed to hold weights | "Models are usually loaded in bf16, which takes 2 bytes per parameter. An 8B model needs about 16GB for its weights in bf16, about 8GB at 8 bits, and about 4–5GB at 4 bits." (quantised GGUF types like Q4_K_M give the 4-bit case) | per parameter | VERIFIED (source is about quantisation generally) | https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md, 2026-12-08 |

**Modifiers:** the licence of the model weights inside a .gguf is the model's own, not the format's (see [L9 Model artifact](../layers/l9-model-artifact.md)).
**Free tier and credits:** n/a - free.
**Tier gates:** none.
**Limits that act like prices:** none.
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a.

## Sources
- https://raw.githubusercontent.com/ggml-org/ggml/HEAD/LICENSE — accessed 2026-12-08
- https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md — accessed 2026-12-08
- https://github.com/ggml-org/ggml/blob/master/docs/gguf.md (accessed 2026-12-08)
- https://github.com/ggml-org/llama.cpp (accessed 2026-12-08)
