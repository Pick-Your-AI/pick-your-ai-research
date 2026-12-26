---
title: Model formats compared (L9)
layer: L9
---
# Model formats compared (L9)

Same-layer comparison of weight and model file formats on [L9 Model artifact](../layers/l9-model-artifact.md).
Facts come from the linked pages (sources and access date 2026-12-08 there).

## Container formats: GGUF vs safetensors vs ONNX
| | [GGUF](../products/gguf.md) | [safetensors](../products/safetensors.md) | [ONNX](../products/onnx.md) |
|---|---|---|---|
| Owner | ggml project (spec in ggml repo) | Hugging Face | ONNX project (Linux Foundation trademark) |
| Stores | tensors + typed metadata incl. tokenizer, one file | tensors only (JSON header + byte buffer); config and tokenizer in other files | whole computation graph + weights + opset versions (protobuf) |
| Quantisation | built-in tensor types (Q4_K, IQ...) | none of its own; carries any packed dtype (FP8, AWQ/GPTQ packing...) | via operators such as QuantizeLinear |
| Read by | llama.cpp, Ollama, LocalAI, LM Studio; vLLM partly | transformers/PyTorch, vLLM, SGLang, TGI, MLX-LM | ONNX Runtime and other runtimes |
| Safety | plain data, no pickle | built to replace pickle; audited (Trail of Bits, 2023) | no pickle; custom operator domains need care |
| Typical use | local / CPU / Apple / consumer GPU | datacenter GPU serving, the Hub default for open weights | exported models for portable runtimes, edge, non-LLM |
| Version | spec v3 | release unknown (rate-limited) | onnx 1.23.2 (PyPI, 2026-10-06) |

The legacy format is a pickled PyTorch `.bin`/`.pt` state dict: loading one from an untrusted source can execute
code. That risk is why safetensors exists.

## Quantisation schemes: AWQ vs GPTQ vs EXL2/EXL3 vs bitsandbytes vs FP8/FP4
Details and sources: [Quantisation formats](../products/quantization-formats.md).

| scheme | how it is made | who loads it | status (Dec 2026) |
|---|---|---|---|
| AWQ | calibration-based weight quantisation | vLLM, transformers (pre-quantised only) | AutoAWQ deprecated; carried on in vLLM's llm-compressor |
| GPTQ | calibration on a dataset | vLLM, transformers, TGI | GPTQModel active; also in llm-compressor |
| FP8, NVFP4, MXFP4 | llm-compressor, NVIDIA ModelOpt | vLLM, TensorRT-LLM | active; "FP4" is ambiguous (NVFP4 vs MXFP4) |
| EXL3 / EXL2 | ExLlamaV3 / ExLlamaV2 quantisers | ExLlamaV3 (+ TabbyAPI) / ExLlamaV2 | EXL3 active; EXL2 UNVERIFIED |
| bitsandbytes | applied on the fly at load time | transformers, TGI | active (config-based) |
| GGUF k-quants | llama.cpp conversion tools | ggml executors | active |

## Which to pick
- Serving on NVIDIA/AMD datacenter GPUs with vLLM/SGLang: safetensors, quantised as FP8 or AWQ/GPTQ (compressed-tensors).
- Laptop, CPU, Apple or mixed consumer hardware with llama.cpp/Ollama: GGUF (Q4_K_M-class mixes are the common default).
- Mac with MLX-LM: MLX-converted safetensors.
- Portable non-LLM models or edge runtimes: ONNX.
- Adapters on top of any of these: [LoRA adapters](../products/lora-adapters.md) (must match the exact base model).
