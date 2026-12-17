---
title: L9 Model artifact
layer: L9
---
# L9 Model artifact

**Definition.** L9 is the **model itself as a thing that can be stored, versioned and shipped**: weight file
formats, quantised variants, adapters, tokenizers, the model FAMILIES (one page per family, not per version), and
the hub that distributes them. An API-only family (Claude, GPT, Gemini) is still L9: the weights exist, you just
cannot download them.

## What belongs / what does not
- Belongs: formats ([GGUF](../products/gguf.md), [safetensors](../products/safetensors.md),
  [ONNX](../products/onnx.md)), quantisation schemes as artifacts
  ([AWQ, GPTQ, EXL2, bitsandbytes, FP8...](../products/quantization-formats.md)),
  [LoRA adapters](../products/lora-adapters.md), model families, and
  [Hugging Face Hub](../products/hugging-face-hub.md) (distribution).
- Does not belong: the API that serves a model (L7), the server that runs it (L8), the runtime that executes an
  ONNX graph ([ONNX Runtime](../products/onnx-runtime.md), L10), the tensor library that defines GGUF's quant
  types ([ggml](../products/ggml.md), L11).

## Boundary tests
1. Is it a file/artifact or a family of them? -> L9. Is it a running process? -> L8. An endpoint? -> L7.
2. Quantisation *algorithm library* (llm-compressor, AutoAWQ) vs the *quantised checkpoint format*: the format is
   L9; the tooling is mentioned on the format page.

## Sub-kinds
- Formats and packaging: GGUF, safetensors, ONNX (pickle-based PyTorch .bin/.pt checkpoints mentioned as legacy).
- Quantisation and adapters: quantization-formats, lora-adapters.
- Distribution: hugging-face-hub (Ollama's registry is covered on [Ollama](../products/ollama.md)).
- Model families: [Claude](../products/claude-models.md), [GPT](../products/gpt-models.md),
  [Gemini](../products/gemini-models.md), [Gemma](../products/gemma.md),
  [Llama](../products/llama-models.md), [Mistral](../products/mistral-models.md),
  [Qwen](../products/qwen.md), [DeepSeek](../products/deepseek-models.md).

## Table 1: formats
Columns: format, what it stores, who reads it, quantisation, safety (pickle vs not).

| format | what it stores | who reads it | quantisation | safety |
|---|---|---|---|---|
| [GGUF](../products/gguf.md) | tensors + typed key-value metadata (architecture, tokenizer) in one file; spec v3 | ggml executors: llama.cpp, Ollama, LocalAI, LM Studio; vLLM partly | built-in tensor types (Q4_K, IQ2_XXS, ...) | plain data, no pickle |
| [safetensors](../products/safetensors.md) | tensors only; JSON header + one byte buffer; config/tokenizer in separate files | PyTorch/transformers, vLLM, SGLang, TGI, MLX-LM | none of its own; holds packed tensors of any scheme | designed to replace pickle; no code execution; audited 2023 |
| [ONNX](../products/onnx.md) | full computation graph + weights + opset versions (protobuf) | ONNX Runtime and other runtimes | via operators (e.g. QuantizeLinear) | no pickle; custom operator domains need care |
| [AWQ / GPTQ / FP8 / NVFP4 / MXFP4 / EXL3 / bitsandbytes](../products/quantization-formats.md) | quantised checkpoints (mostly inside safetensors) | vLLM, TGI, transformers, ExLlamaV3 | the scheme itself | as the container (safetensors) |
| [LoRA adapters](../products/lora-adapters.md) | small low-rank weight deltas for a fixed base model | vLLM, SGLang, llama.cpp (GGUF adapters), PEFT | can sit on a quantised base (QLoRA) | as the container |
| PyTorch `.bin`/`.pt` (legacy, no page) | pickled state dict | PyTorch | n/a | pickle: can execute code on load |

## Table 2: model families
Columns: family, vendor, open-weight or API-only, license, current generation as of Dec 2026 (source), where served.

Generations are as listed on the vendor pages on 2026-12-08 (sources on each family page). Model names that
moved fast in 2026 were taken from vendor pages and not cross-checked in a second source.

| family | vendor | open-weight or API-only | license | current generation (Dec 2026) | where served |
|---|---|---|---|---|---|
| [Claude](../products/claude-models.md) | Anthropic | API-only | proprietary | Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 (docs.claude.com models overview) | Claude API, Bedrock, Google Cloud, Microsoft Foundry |
| [GPT](../products/gpt-models.md) | OpenAI | API-only; gpt-oss open-weight | proprietary; gpt-oss Apache-2.0 | GPT-6.2 Astra / Sol, GPT-6.1 Terra, GPT-6 Luna; gpt-oss-120b/20b (platform.openai.com models) | OpenAI API, Microsoft Foundry, Bedrock; gpt-oss on vLLM, Ollama, Groq, Cerebras, Together |
| [Gemini](../products/gemini-models.md) | Google | API-only | proprietary | Gemini 4 Carbon / Neon / Hydrogen / Live (ai.google.dev models) | Gemini API, Vertex AI |
| [Gemma](../products/gemma.md) | Google DeepMind | open-weight | Gemma 4: Apache-2.0; Gemma 1-3: Gemma Terms of Use | Gemma 4 (2B/4B edge, 12B, 26B MoE, 31B) | Kaggle, HF Hub; Ollama, llama.cpp, vLLM, SGLang, MLX-LM; Gemini API |
| [Llama](../products/llama-models.md) | Meta | open-weight | Llama community licences | Llama 4 Scout/Maverick (Apr 2025) is the latest Llama; Meta now leads with "Muse" (Muse Spark Open is open-weight) | HF Hub (gated); vLLM, llama.cpp, Ollama; Vertex AI, Foundry (Meta), GroqCloud, Fireworks |
| [Mistral](../products/mistral-models.md) | Mistral AI | mixed | many Apache-2.0; Large 4 "other" | Mistral Large 4 (26.10), Small 4 (26.03), Medium 3.5, Ministral 3 | Mistral API, Vertex AI, Foundry; HF Hub |
| [Qwen](../products/qwen.md) | Alibaba (Qwen team) | open-weight; Max API-only (likely) | Qwen4-35B-A3B Apache-2.0; others vary | Qwen4 (open release 2026-12-04), Qwen3.8 | QwenCloud API, HF Hub, ModelScope; vLLM, SGLang; Vertex AI |
| [DeepSeek](../products/deepseek-models.md) | DeepSeek | open-weight | MIT (HF tags) | V4.1-Flash-1017, V4-Pro-0813 | DeepSeek API, HF Hub; Mistral API, Together, Bedrock, Vertex |

## Depends on (below) / serves (above)
- Below: nothing executes at L9; formats are read by L8 servers and L10 frameworks.
- Above: L8 servers load these artifacts; L7 APIs expose families by model id.

Comparisons: [Model formats](../compare/model-formats.md),
[Open-weight model families](../compare/open-weight-model-families.md).
