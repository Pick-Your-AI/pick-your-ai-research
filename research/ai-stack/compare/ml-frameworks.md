---
title: "Compare: ML frameworks and graph runtimes (L10)"
layer: L10
---
# Compare: ML frameworks and graph runtimes (L10 only)

Scope: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md). Inference servers built on these (vLLM,
TensorRT-LLM, MLX-LM) are L8 and not compared here. Latest versions were read from each project's GitHub releases on
2026-12-08; other facts come from READMEs and docs cited on the product pages.

| product | vendor | license | role | hardware backends | graph format in | latest version (date) |
|---|---|---|---|---|---|---|
| [PyTorch](../products/pytorch.md) | PyTorch Foundation (Linux Foundation) | BSD-3-Clause-style | training + inference; eager, plus torch.compile | NVIDIA CUDA, AMD ROCm, Intel GPU (XPU), Apple MPS, CPU | Python eager; torch.export | 2.15.0 (2026-10-28) |
| [JAX](../products/jax.md) | Google | Apache-2.0 | training + inference; function transforms | TPU, GPU, CPU via XLA | traced Python functions | 0.12.1 (2026-11-18) |
| [TensorFlow](../products/tensorflow.md) | Google | Apache-2.0 | training + inference | CPU, GPU, TPU | Python, SavedModel | 2.22.0 (2026-11-30) |
| [MLX](../products/mlx.md) | Apple (ml-explore) | MIT | training + inference; lazy, unified memory | Apple GPU (Metal), CPU; CUDA backend on Linux | Python/C++/Swift array code | 0.32.5 (2026-11-25) |
| [XLA (OpenXLA)](../products/xla.md) | OpenXLA project | Apache-2.0 | compiler | TPU, GPU, CPU | StableHLO / HLO | no versioned releases |
| [ONNX Runtime](../products/onnx-runtime.md) | Microsoft | MIT | inference (training path exists) | about 20 execution providers: CUDA, TensorRT, ROCm, MIGraphX, OpenVINO, oneDNN, DirectML, QNN, CoreML, NNAPI, XNNPACK, WebGPU... | [ONNX](../products/onnx.md) | 1.32.0 (2026-11-13) |
| [TensorRT](../products/tensorrt.md) | NVIDIA | proprietary SDK; GitHub parts Apache-2.0 | inference optimizer + runtime | NVIDIA GPUs only | ONNX (parser) or network API | 11.5 (2026-11-18) |
| [OpenVINO](../products/openvino.md) | Intel | Apache-2.0 | inference | Intel CPU, GPU, NPU | PyTorch, TensorFlow, ONNX, Keras, PaddlePaddle, JAX/Flax models | 2026.5.0 (2026-11-30) |
| [ExecuTorch](../products/executorch.md) | PyTorch (Meta and partners) | BSD-style | on-device inference | CPU (XNNPACK), Vulkan, Core ML, Qualcomm and others | torch.export -> .pte | 1.6.0 (2026-11-12) |
| [Core ML](../products/core-ml.md) | Apple | proprietary runtime; coremltools BSD-3-Clause | on-device inference | Apple CPU, GPU, Neural Engine (UNVERIFIED) | .mlpackage / .mlmodel via coremltools | tied to OS releases; coremltools 9.0 (2025-11-10) |

## Three groups
1. **Write and train models:** PyTorch (dominant for LLM training and the base of vLLM/SGLang), JAX (XLA-first; the
   usual choice on TPU), TensorFlow, MLX (Apple silicon first).
2. **Compile a graph:** XLA (used by JAX, TensorFlow and PyTorch/XLA); TorchInductor inside PyTorch; TensorRT's builder.
3. **Run a finished graph:** ONNX Runtime (cross-vendor through execution providers), TensorRT (NVIDIA), OpenVINO
   (Intel), ExecuTorch and Core ML (devices).

## Gaps
- TensorFlow's investment level: no official statement found (status "unknown" on the page).
- Core ML's hardware dispatch and format details come from background knowledge (UNVERIFIED on the page).
- LiteRT (ex TensorFlow Lite), Apache TVM and tinygrad have no pages yet.
