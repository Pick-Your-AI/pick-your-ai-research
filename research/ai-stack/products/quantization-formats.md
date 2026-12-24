---
title: Quantisation formats (AWQ, GPTQ, EXL2/EXL3, bitsandbytes, FP8/NVFP4, MXFP4)
layer: L9
also_layers: []
role: model
operated_by: local
license: mixed (each producer library has its own licence; see rows)
maturity: mixed (AWQ tool deprecated; GPTQ, FP8, FP4 tooling active as of 2026-12-08)
vendor: various
---
# Quantisation formats
Quantisation stores model weights (and sometimes activations or the KV cache) in fewer bits, so the same model fits in less memory and runs faster. A "quantisation format" here means the checkpoint layout a scheme produces, together with the library that writes it and the engines that read it. These are checkpoints on the L9 artifact layer, not engines. GGUF's quant types (Q4_K_M, IQ...) are on [GGUF](gguf.md); this page covers the GPU-side schemes used with Hugging Face style checkpoints ([safetensors](safetensors.md)).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Read by: [vLLM](vllm.md), [TGI](tgi.md), Hugging Face transformers, ExLlamaV3 (via [Hugging Face Hub](hugging-face-hub.md) downloads)
- Runs on: [PyTorch](pytorch.md), [CUDA](cuda.md), [ROCm](rocm.md)
- Alternatives (same layer): [GGUF](gguf.md), [LoRA adapters](lora-adapters.md) (a different axis: adapters, not compression)

## Capabilities
| scheme | who produces it | who loads it | evidence | source |
|---|---|---|---|---|
| AWQ (activation-aware weight quantisation; paper "AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration", arXiv 2306.00978) | AutoAWQ is officially deprecated and unmaintained; vLLM project "adopted" it via llm-compressor | transformers loads AWQ checkpoints only from a pre-quantised checkpoint; vLLM | VERIFIED | https://github.com/casper-hansen/AutoAWQ , https://arxiv.org/abs/2306.00978 , https://github.com/huggingface/transformers/blob/main/docs/source/en/quantization/overview.md (2026-12-08) |
| GPTQ (paper arXiv 2210.17323) | GPTQModel (Apache-2.0, active); llm-compressor has GPTQ | transformers (calibrates on a dataset at load); vLLM | VERIFIED | https://github.com/ModelCloud/GPTQModel , https://arxiv.org/abs/2210.17323 (2026-12-08) |
| compressed-tensors | llm-compressor (weights, activations, KV cache, attention; DDP and disk offload) | vLLM | VERIFIED | https://github.com/vllm-project/llm-compressor (2026-12-08) |
| FP8 | llm-compressor (e.g. FP8 block-wise checkpoints from RedHatAI) | vLLM | VERIFIED | https://github.com/vllm-project/llm-compressor (2026-12-08) |
| NVFP4 and MXFP4 (4-bit float; MXFP6 and MXFP4xFP8 mixes also listed) | llm-compressor; GPTQModel adds NVFP4 kernels | vLLM (some via PRs, v0.32+ per README) | VERIFIED | https://github.com/vllm-project/llm-compressor , https://github.com/ModelCloud/GPTQModel (2026-12-08) |
| EXL3 (based on QTIP) | ExLlamaV3 (EXL3 quantiser); GPTQModel lists native EXL3 encoding | ExLlamaV3 (CUDA, ROCm), TabbyAPI server | VERIFIED | https://github.com/turboderp-org/exllamav3 (2026-12-08) |
| EXL2 | ExLlamaV2 | ExLlamaV2 | UNVERIFIED (not fetched) | n/a |
| bitsandbytes (on-the-fly 4-/8-bit) | applied at load time via `BitsAndBytesConfig`; Hub Space can push results | transformers | VERIFIED (config use) | https://github.com/huggingface/transformers/blob/main/docs/source/en/quantization/overview.md (2026-12-08) |

## Limits and gotchas
- Support is per engine, per GPU generation and per kernel; a checkpoint that loads in one engine may not in another.
- Names collide: "FP4" checkpoints may be NVFP4 or MXFP4, which differ in block scaling and hardware support (llm-compressor ships both).
- Licences, kernel versions and AutoAWQ's state change quickly; recheck before choosing a tool.
- Accuracy depends on calibration data and model; benchmarks cited on READMEs are MARKETING until reproduced.

## Run it locally?
Mostly yes on a CUDA or ROCm GPU: quantise with llm-compressor or GPTQModel, then serve with vLLM, or use ExLlamaV3 plus TabbyAPI for consumer cards. CPU and Apple users usually prefer GGUF or MLX.

## Pricing
Checked 2026-12-08 · pricing page: none (free techniques and tools; per-tool licences differ)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Quantisation tools (llm-compressor, GPTQModel, ExLlamaV3, bitsandbytes) | producing/loading low-bit weights | free; only GPTQModel's licence ("Apache-2.0") is stated in this wiki's page above; the others' LICENSE files were not read | n/a | UNVERIFIED (except GPTQModel, from the page's own entry) | https://github.com/ModelCloud/GPTQModel, 2026-12-08 |
| Cost effect: weight memory | VRAM for weights | "Models are usually loaded in bf16, which takes 2 bytes per parameter. An 8B model needs about 16GB for its weights in bf16, about 8GB at 8 bits, and about 4–5GB at 4 bits. Fewer bits cost some accuracy" | per parameter | VERIFIED | https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md, 2026-12-08 |
| fp16 / bf16 vs fp32 | baseline | "roughly 2 * X GB of VRAM in bfloat16/float16 precision" and "roughly 4 * X GB of VRAM in float32 precision" for X billion parameters (weights only, excludes KV cache) | per billion parameters | VERIFIED | https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/llm_tutorial_optimization.md, 2026-12-08 |

**Modifiers:** none. Quantised copies of a model keep the base model's licence.
**Free tier and credits:** n/a - free.
**Tier gates:** none.
**Limits that act like prices:** none; fewer bits trade accuracy for memory.
**Idle / hidden costs:** calibration needs GPU time to quantise (not priced here); KV cache memory is extra.
**Price history (last 12 months):** n/a.

## Sources
- https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md — accessed 2026-12-08
- https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/llm_tutorial_optimization.md — accessed 2026-12-08
- https://github.com/vllm-project/llm-compressor (accessed 2026-12-08)
- https://github.com/huggingface/transformers/blob/main/docs/source/en/quantization/overview.md (accessed 2026-12-08)
- https://github.com/casper-hansen/AutoAWQ (accessed 2026-12-08)
- https://github.com/ModelCloud/GPTQModel (accessed 2026-12-08)
- https://github.com/turboderp-org/exllamav3 (accessed 2026-12-08)
- https://arxiv.org/abs/2306.00978 , https://arxiv.org/abs/2210.17323 (titles read, accessed 2026-12-08)
