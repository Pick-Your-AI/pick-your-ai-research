---
title: L8 Inference server
layer: L8
---
# L8 Inference server

**Definition.** L8 is the process that **loads model weights (L9) and runs the forward pass**, usually exposing an
HTTP API (very often [OpenAI-compatible](../products/openai-compatible-api.md)). If you can start, configure and
restart it, it is L8. Its job: batching and scheduling requests, managing the KV cache, splitting the model across
GPUs, loading quantised weights.

## What belongs / what does not
- Belongs: LLM serving engines (vLLM, SGLang, TGI, TensorRT-LLM, llama.cpp server), multi-model servers (Triton),
  packaged engine containers (NIM), distributed serving frameworks that orchestrate engines (Dynamo), and
  Kubernetes/Ray serving layers (KServe, Ray Serve).
- Does not belong: a hosted endpoint wrapping such a server (L7); the tensor library or graph runtime it calls
  (L10: [PyTorch](../products/pytorch.md), [MLX](../products/mlx.md), [TensorRT](../products/tensorrt.md),
  [ONNX Runtime](../products/onnx-runtime.md)); kernels (L11: [ggml](../products/ggml.md),
  [FlashAttention](../products/flashattention.md)); desktop apps with a built-in server
  ([LM Studio](../products/lm-studio.md) is L1 with also_layers L8).

## Boundary tests
1. Does it load weights and compute? Yes -> L8 (or lower). Only forwards HTTP -> L7 gateway.
2. Is its main job serving requests (scheduling, batching, API), or tensor math? Serving -> L8; math -> L10/L11.
   llama.cpp is L8, ggml (its tensor library) is L11, GGUF (its file format) is L9.
3. Kubernetes operators that only deploy servers (KServe, Ray Serve) are kept on L8 as an "orchestration/serving"
   sub-kind because they define the serving API and autoscaling; Kubernetes itself is L13.

## Sub-kinds
| sub-kind | examples |
|---|---|
| Datacenter GPU engines | [vLLM](../products/vllm.md), [SGLang](../products/sglang.md), [TGI](../products/tgi.md), [TensorRT-LLM](../products/tensorrt-llm.md) |
| Multi-framework / packaged / distributed | [Triton Inference Server](../products/triton-inference-server.md), [NVIDIA NIM](../products/nvidia-nim.md), [NVIDIA Dynamo](../products/nvidia-dynamo.md) |
| Local / desktop engines | [llama.cpp](../products/llama-cpp.md), [Ollama](../products/ollama.md), [MLX-LM](../products/mlx-lm.md), [LocalAI](../products/localai.md) |
| Orchestration / serving on Kubernetes or Ray | [KServe](../products/kserve.md), [Ray Serve](../products/ray-serve.md) |

## Comparison table
Columns: product, vendor, license, weight formats loaded (L9), backends (CUDA / ROCm / Metal / Vulkan / CPU), API
exposed, batching/scheduling, multi-GPU / multi-node, quantisation, latest version + date.

All cells come from the linked product pages (sources and access dates there, all 2026-12-08). "unknown" = not
confirmed from a primary source.

| product | vendor | license | weight formats (L9) | backends | API | batching / scheduling | multi-GPU / multi-node | quantisation | latest version |
|---|---|---|---|---|---|---|---|---|---|
| [vLLM](../products/vllm.md) | vllm-project | Apache-2.0 | safetensors (HF), GGUF (partial) | CUDA, ROCm, Intel GPU, CPU; TPU/Gaudi/Ascend/Apple via plugins | OpenAI-compatible, Anthropic Messages, gRPC | PagedAttention, continuous batching, chunked prefill, prefix caching, speculative decoding | TP, PP, DP, EP, context parallel; disaggregated prefill/decode | FP8, MXFP4, NVFP4, INT8/INT4, GPTQ, AWQ, GGUF, compressed-tensors | v0.35.0 (2026-12-08) |
| [SGLang](../products/sglang.md) | sgl-project (LMSYS) | Apache-2.0 | unknown (not in README) | NVIDIA, AMD Instinct, Google TPU, Intel, Apple Silicon, Ascend | OpenAI-compatible: UNVERIFIED | RadixAttention prefix cache (SECONDARY) | multi-node via RBG, llm-d, Dynamo, Ray Serve; TPU multi-host | unknown | v1.0.0 (2026-12-04) |
| [TGI](../products/tgi.md) | Hugging Face | Apache-2.0 | safetensors | CUDA, ROCm, Inferentia, Intel, Gaudi, TPU | own `/generate` + OpenAI-compatible Messages API | continuous batching, Paged/Flash Attention | tensor parallel, single node | bitsandbytes, GPTQ, AWQ, EETQ, Marlin, FP8 | v3.3.7 (2025-12-19); **archived** |
| [TensorRT-LLM](../products/tensorrt-llm.md) | NVIDIA | Apache-2.0 + NVIDIA licence for some kernels | HF checkpoints via PyTorch backend (TensorRT engines removed in v1.3.0) | CUDA only (Ampere to Blackwell, Rubin preview) | `trtllm-serve`: OpenAI-compatible, Responses, Anthropic Messages, gRPC | prefix-aware scheduling, KV cache reuse and offload | TP, EP, attention-DP, context parallel, disaggregated | FP8, MXFP8, NVFP4, W4A16 | v1.3.0 (2026-11-20) |
| [Triton Inference Server](../products/triton-inference-server.md) (Dynamo-Triton) | NVIDIA | BSD-3-Clause | per backend: TensorRT plans, TorchScript, ONNX, Python | NVIDIA GPU, x86/ARM CPU, Inferentia | HTTP/gRPC (KServe v2); OpenAI frontend UNVERIFIED | dynamic and sequence batching; LLM scheduling via TRT-LLM or vLLM backend | per backend | per backend | v2.75.0 (2026-11-17) |
| [NVIDIA NIM](../products/nvidia-nim.md) | NVIDIA | proprietary containers (terms UNVERIFIED) | per engine profile; loads from NGC, HF, S3 | NVIDIA GPUs | OpenAI-compatible (from engine) | from wrapped vLLM / SGLang | profile-based; details unknown | validated quantisation profiles | docs 2.1.7 (date unknown) |
| [NVIDIA Dynamo](../products/nvidia-dynamo.md) | NVIDIA | Apache-2.0 | from engines | NVIDIA (other accelerators unknown) | OpenAI-compatible frontend | KV-aware routing, SLA planner, KV offload tiers | disaggregated prefill/decode across nodes | from engines | v1.7.1 (2026-12-04) |
| [llama.cpp](../products/llama-cpp.md) | ggml-org | MIT | GGUF only | CPU, CUDA, Metal, HIP, Vulkan, SYCL, MUSA | `llama serve`: OpenAI-compatible, Anthropic Messages route | continuous batching, parallel slots | layer/row split on one node; tensor split experimental | GGUF quant types (Q4_K, IQ...) | v1.1.1 (2026-12-04); nightly b13083 |
| [Ollama](../products/ollama.md) | Ollama | MIT | Ollama registry packages (GGUF-based; import details UNVERIFIED) | CUDA, ROCm, Vulkan, Metal, MLX | own REST, OpenAI-compatible, Anthropic Messages subset | unknown | unknown | unknown | v0.40.21 (2026-12-04) |
| [MLX-LM](../products/mlx-lm.md) | Apple (ml-explore) | MIT | MLX safetensors (HF `mlx-community`) | Metal / Apple silicon | `mlx_lm.server`, "similar to" OpenAI chat | batch generation in library; server concurrency unknown | `mx.distributed` across Macs | MLX quantisation (e.g. 4-bit) via `convert` | v0.32.2 (2026-10-16) |
| [LocalAI](../products/localai.md) | mudler | MIT | whatever the backend loads (GGUF, safetensors) | CUDA 12/13, ROCm, SYCL, Metal, Vulkan, CPU | OpenAI- and Anthropic-compatible | per backend | distributed mode | per backend | v5.2.0 (2026-12-05) |
| [KServe](../products/kserve.md) | KServe (CNCF incubating) | Apache-2.0 | per runtime | per runtime (Kubernetes) | OpenAI-compatible for LLMs; v2 predict protocol | autoscaling, model caching, KV offload; batching from vLLM | from engine | from engine | v0.21.0 (2026-09-25) |
| [Ray Serve](../products/ray-serve.md) | Anyscale / ray-project | Apache-2.0 | from vLLM | from vLLM | OpenAI-compatible via `build_openai_app` (SECONDARY) | from vLLM | Ray cluster (details UNVERIFIED) | from vLLM | Ray 2.61.0 (2026-12-05) |

## Depends on (below) / serves (above)
- Below: L10 frameworks (PyTorch, TensorRT, MLX, XLA), L11 kernels (FlashAttention, ggml, NCCL), L12 GPU runtimes
  ([CUDA](../products/cuda.md), [ROCm](../products/rocm.md), [Metal](../products/metal.md),
  [Vulkan](../products/vulkan.md)), L13 containers/Kubernetes, L16 GPUs.
- Above: L7 hosted APIs built on these engines, L1 apps (Open WebUI, LM Studio), L3 frameworks calling them directly.

Comparisons: [Inference servers compared](../compare/inference-servers.md).
