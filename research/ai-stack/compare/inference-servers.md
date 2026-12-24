---
title: Inference servers compared (L8)
layer: L8
---
# Inference servers compared (L8)

Same-layer comparison of [L8 inference servers](../layers/l8-inference-server.md): processes that load weights
and run the forward pass. Every fact here comes from the linked product page, where the source URL and access date
(2026-12-08) are given. "unknown" means no primary source was read. The full feature table is on the
[L8 layer page](../layers/l8-inference-server.md); this page explains how the products relate and which one fits
which hardware.

## Three kinds of L8 product
L8 products are not all peers. Some are engines, some wrap engines:

| kind | what it does | products |
|---|---|---|
| Engine | owns the KV cache, the scheduler and the model code | [vLLM](../products/vllm.md), [SGLang](../products/sglang.md), [TensorRT-LLM](../products/tensorrt-llm.md), [llama.cpp](../products/llama-cpp.md), [MLX-LM](../products/mlx-lm.md), [TGI](../products/tgi.md) (archived) |
| Packaging / multi-backend server | puts one or more engines behind one API and adds model management | [Ollama](../products/ollama.md) (llama.cpp/ggml + MLX runtime), [LocalAI](../products/localai.md) (80+ backends), [NVIDIA NIM](../products/nvidia-nim.md) (vLLM or SGLang per container), [Triton](../products/triton-inference-server.md) (TensorRT, PyTorch, ONNX Runtime, Python, vLLM and TRT-LLM backends) |
| Distributed / cluster serving | spreads engines across GPUs and nodes, routes requests, autoscales | [NVIDIA Dynamo](../products/nvidia-dynamo.md) (vLLM, SGLang, TRT-LLM), [KServe](../products/kserve.md) (Kubernetes CRD; vLLM runtime), [Ray Serve](../products/ray-serve.md) (Ray; vLLM) |

So "vLLM vs Dynamo" is not an either/or: Dynamo v1.7.1 pins vLLM 0.33.0, SGLang 0.5.23 and TensorRT-LLM 1.4.0rc2 as
its engines, and its README says one model on one GPU needs only the engine.

## Engine comparison
| | vLLM | SGLang | TensorRT-LLM | llama.cpp | MLX-LM |
|---|---|---|---|---|---|
| License | Apache-2.0 | Apache-2.0 | Apache-2.0 + NVIDIA licence for some prebuilt kernels | MIT | MIT |
| Hardware | NVIDIA, AMD, Intel GPU, CPU; TPU, Gaudi, Ascend, Apple via plugins | NVIDIA, AMD Instinct, TPU, Intel, Apple, Ascend | NVIDIA only | CPU, CUDA, Metal, HIP, Vulkan, SYCL | Apple silicon |
| Weights | safetensors; GGUF partly | unknown | HF checkpoints (PyTorch backend only since v1.3.0) | GGUF only | MLX safetensors |
| Scheduler | PagedAttention, continuous batching, prefix caching | RadixAttention prefix cache (SECONDARY) | prefix-aware scheduling, KV reuse/offload | continuous batching, parallel slots | basic; server not for production (vendor docs) |
| Scale-out | TP/PP/DP/EP, disaggregated prefill/decode | multi-node via RBG, llm-d, Dynamo, Ray | TP/EP, disaggregated | single node | `mx.distributed` |
| API | OpenAI, Anthropic Messages, gRPC | OpenAI: UNVERIFIED | OpenAI, Responses, Anthropic Messages | OpenAI, Anthropic Messages | "similar to" OpenAI chat |
| Latest | v0.35.0 (2026-12-08) | v1.0.0 (2026-12-04) | v1.3.0 (2026-11-20) | v1.1.1 (2026-12-04) | v0.32.2 (2026-10-16) |

## Which one for which hardware (editorial guidance from the facts above)
- **NVIDIA datacenter GPUs, many users:** vLLM or SGLang; TensorRT-LLM if you are NVIDIA-only and want NVIDIA's
  FP4/FP8 paths. Add Dynamo when one model spans many nodes or you want disaggregated prefill/decode; NIM when you
  want NVIDIA-validated containers with enterprise support.
- **AMD Instinct:** vLLM (ROCm) or SGLang (MI300X to MI355X listed). TensorRT-LLM and NIM are NVIDIA-only.
- **Google TPU:** vLLM (TPU plugin) or SGLang (TPU v6e, v7 listed).
- **Kubernetes platform team:** KServe (InferenceService CRD, scale-to-zero via Knative) or Ray Serve if you
  already run Ray; both use vLLM underneath for LLMs.
- **Laptop / desktop, CPU or consumer GPU:** llama.cpp (widest backend list) or Ollama (simplest install, model
  registry, optional cloud). LocalAI when you also need speech, images and embeddings behind one API.
- **Mac:** MLX-LM for MLX-native models and LoRA fine-tuning; llama.cpp or Ollama (Metal) for GGUF.
- **Multi-framework, non-LLM models too (ONNX, TensorRT, PyTorch):** Triton Inference Server.
- **Avoid for new work:** TGI. Its README declares maintenance mode and the GitHub repository is archived
  (VERIFIED via GitHub API, 2026-12-08).

## Gotchas across the layer
- Version churn: vLLM is still 0.x; TensorRT-LLM v1.3.0 removed the TensorRT-engine path; llama.cpp has two tag
  schemes (v1.x stable, bNNNN nightly).
- Wrappers lag engines: Dynamo and NIM pin older vLLM than vLLM's latest.
- Triton's v2.75.0 release notes warn not to expose vLLM or Ray hosts to untrusted networks.
- Naming: Triton Inference Server is branded "Dynamo-Triton" on NVIDIA pages (SECONDARY) and is not the Triton
  language ([triton-lang](../products/triton-lang.md), L11).

## Not compared here
LM Studio ([LM Studio](../products/lm-studio.md)) is an L1 app with an embedded L8 server. Hosted endpoints that
run these engines for you are L7: see [model gateways](model-gateways.md).
