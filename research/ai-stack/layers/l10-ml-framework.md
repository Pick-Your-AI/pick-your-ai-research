---
title: L10 ML framework / graph runtime
layer: L10
---
# L10 ML framework / graph runtime

**Definition.** The software that represents a model as tensors and operations (a graph, or eagerly executed ops),
computes gradients if it trains, and decides which kernels to run on which device. Two sub-kinds share this layer:
general **frameworks** you write models in (PyTorch, JAX, TensorFlow, MLX) and **graph runtimes / compilers** that
take a finished graph and execute or compile it (ONNX Runtime, TensorRT, XLA, OpenVINO, ExecuTorch, Core ML).

**What belongs here.** Anything whose main job is "take a model graph, schedule its ops, call kernels".
**What does not.**
- Inference servers (batching, KV-cache management, an HTTP API around a model) are
  [L8](l8-inference-server.md), even when they are built on an L10 framework: vLLM is L8, PyTorch is L10;
  TensorRT-LLM is L8, TensorRT is L10; MLX-LM is L8, MLX is L10.
- Model files and formats (ONNX, safetensors, GGUF) are [L9](l9-model-artifact.md). ONNX the format is
  L9; ONNX Runtime is L10.
- Individual kernels and kernel libraries (cuDNN, FlashAttention, Triton kernels) are
  [L11](l11-kernels-libraries.md). A framework calls them; it does not contain them as its main job.

**Boundary tests.**
1. Does it expose a tensor/graph API, or accept a graph file, and dispatch ops to kernels? -> L10.
2. Does it listen on a port and serve requests with batching? -> L8.
3. Is it a single fused operation or a library of them? -> L11.
4. Does it compile a graph to device code (XLA, TorchInductor, TensorRT builder)? Still L10, role "compiler"; the
   kernel source it emits (e.g. Triton) is L11 and the device compiler it calls (NVCC, LLVM) is L12.

## Sub-kinds
| sub-kind | examples |
|---|---|
| training + inference framework | PyTorch, JAX, TensorFlow, MLX |
| graph compiler | XLA (OpenXLA), TorchInductor (part of PyTorch), TensorRT builder |
| inference-only graph runtime | ONNX Runtime, TensorRT runtime, OpenVINO |
| on-device / mobile runtime | ExecuTorch, Core ML, LiteRT (ex TensorFlow Lite) |

## Comparison
See also [Compare: ML frameworks](../compare/ml-frameworks.md).

| product | vendor | license | role | hardware backends | graph format in | latest version (date) |
|---|---|---|---|---|---|---|
| [PyTorch](../products/pytorch.md) | PyTorch Foundation | BSD-3-Clause-style | training + inference | CUDA, ROCm, Intel XPU, Apple MPS, CPU | Python eager; torch.export | 2.15.0 (2026-10-28) |
| [JAX](../products/jax.md) | Google | Apache-2.0 | training + inference | TPU, GPU, CPU (via XLA) | traced Python functions | 0.12.1 (2026-11-18) |
| [TensorFlow](../products/tensorflow.md) | Google | Apache-2.0 | training + inference | CPU, GPU, TPU | Python, SavedModel | 2.22.0 (2026-11-30) |
| [MLX](../products/mlx.md) | Apple (ml-explore) | MIT | training + inference | Apple GPU (Metal), CPU; CUDA on Linux | Python/C++/Swift arrays | 0.32.5 (2026-11-25) |
| [XLA (OpenXLA)](../products/xla.md) | OpenXLA | Apache-2.0 | compiler | TPU, GPU, CPU | StableHLO / HLO | continuous, no releases |
| [ONNX Runtime](../products/onnx-runtime.md) | Microsoft | MIT | inference (training path) | ~20 execution providers | ONNX | 1.32.0 (2026-11-13) |
| [TensorRT](../products/tensorrt.md) | NVIDIA | proprietary; GitHub parts Apache-2.0 | inference optimizer + runtime | NVIDIA GPUs | ONNX or network API | 11.5 (2026-11-18) |
| [OpenVINO](../products/openvino.md) | Intel | Apache-2.0 | inference | Intel CPU, GPU, NPU | PyTorch, TF, ONNX, PaddlePaddle, JAX models | 2026.5.0 (2026-11-30) |
| [ExecuTorch](../products/executorch.md) | PyTorch / Meta + partners | BSD-style | on-device inference | XNNPACK CPU, Vulkan, Core ML, Qualcomm... | torch.export -> .pte | 1.6.0 (2026-11-12) |
| [Core ML](../products/core-ml.md) | Apple | proprietary (coremltools BSD-3) | on-device inference | Apple CPU, GPU, Neural Engine | .mlpackage via coremltools | OS-tied; coremltools 9.0 (2025-11-10) |

Versions read from GitHub releases on 2026-12-08; details and sources on each product page.

## Depends on (below)
Kernel libraries [L11](l11-kernels-libraries.md) (cuBLAS, cuDNN, oneDNN, FlashAttention, NCCL), GPU
runtimes and compilers [L12](l12-gpu-runtime-compiler.md) (CUDA, ROCm, Metal, XLA's own backends).

## Serves (above)
Inference servers [L8](l8-inference-server.md) (vLLM and SGLang run on PyTorch; MLX-LM on MLX;
TensorRT-LLM on TensorRT) and training code. Produces/consumes model artifacts [L9](l9-model-artifact.md).

## Open questions
- Where to put torch.compile / TorchInductor: we treat it as a component of PyTorch (L10) that emits L11 Triton kernels.
- LiteRT (ex TensorFlow Lite), Apache TVM, tinygrad are optional pages, not yet written.
