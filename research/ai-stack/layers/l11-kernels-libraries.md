---
title: L11 Kernels / compute libraries
layer: L11
---
# L11 Kernels / compute libraries

**Definition.** Libraries of individual compute routines ("kernels") that run on a device: matrix multiply (GEMM),
convolution, attention, normalisation, collective communication. They are hand-tuned (cuBLAS, cuDNN), template-
generated (CUTLASS), or written in a kernel DSL and compiled at run time (Triton). Frameworks at L10 and inference
servers at L8 call them.

**What belongs here.** Libraries and kernel DSLs whose output is kernels: cuBLAS, cuDNN, CUTLASS, FlashAttention,
the Triton language, ggml, oneDNN, NCCL (and counterparts such as rocBLAS, MIOpen, RCCL, Apple MPS kernels).
**What does not.**
- The programming model and compiler underneath (CUDA C++, nvcc, HIP, Metal Shading Language, SPIR-V toolchains) is
  [L12](l12-gpu-runtime-compiler.md).
- Graph-level frameworks that decide which kernel to call are [L10](l10-ml-framework.md).
- ggml is L11; llama.cpp (the program and server built on it) is [L8](l8-inference-server.md); GGUF
  (the file format) is [L9](l9-model-artifact.md).
- Triton the language is L11 (`triton-lang`); Triton Inference Server is L8 (`triton-inference-server`).

**Boundary tests.** Is its unit of work one operation (or a fused group) on tensors already in device memory? -> L11.
Does it own a graph, autograd, or a model format? -> L10. Does it define the language/ISA target? -> L12/L15.

## Sub-kinds
| sub-kind | examples |
|---|---|
| vendor math libraries | cuBLAS, cuDNN, oneDNN (and rocBLAS, MIOpen) |
| kernel templates | CUTLASS / CuTe (and AMD Composable Kernel) |
| kernel DSLs / compilers for kernels | Triton language (also touches L12) |
| model-specific kernels | FlashAttention |
| whole tensor libraries for inference | ggml |
| collective communication | NCCL (and RCCL) |

## Comparison
| library | vendor | license | what it implements | target hardware | called by (L10/L8) |
|---|---|---|---|---|---|
| [cuBLAS](../products/cublas.md) | NVIDIA | proprietary (CUDA EULA) | BLAS / GEMM (cuBLASLt for fused matmul) | NVIDIA GPUs | PyTorch, TensorFlow, JAX/XLA, ggml CUDA backend (general knowledge, SECONDARY) |
| [cuDNN](../products/cudnn.md) | NVIDIA | backend proprietary; frontend Apache-2.0 | DNN primitives, Graph API, SDPA attention | NVIDIA GPUs | PyTorch, TensorFlow, JAX |
| [FlashAttention](../products/flashattention.md) | Dao-AILab | BSD-3-Clause | exact attention kernels (FA2 GA, FA3 beta, FA4 in CuTe DSL) | FA2 Ampere/Ada/Hopper; FA3 Hopper; FA4 Hopper+Blackwell; AMD port (CK and Triton backends) | model code and inference servers (adopter list not read) |
| [Triton language](../products/triton-lang.md) | triton-lang (OpenAI origin) | MIT | Python DSL + compiler for GPU kernels | NVIDIA (compute capability 8.0+), AMD GPUs | PyTorch TorchInductor; FlashAttention AMD Triton backend |
| [CUTLASS / CuTe](../products/cutlass.md) | NVIDIA | BSD-3-Clause | C++ templates and Python CuTe DSL for GEMM/conv | NVIDIA GPUs | FlashAttention 4 (CuTe DSL), cuDNN frontend kernels, JAX via cutlass_call |
| [ggml](../products/ggml.md) | ggml-org (team joined Hugging Face, 2026) | MIT | tensor library with CPU/CUDA/Metal/Vulkan/SYCL/HIP backends | CPU, most GPUs | llama.cpp, whisper.cpp |
| [oneDNN](../products/onednn.md) | UXL Foundation (Intel origin) | Apache-2.0 | DNN primitives for CPUs and GPUs | x86-64, AArch64, Intel GPUs | PyTorch, TensorFlow, OpenVINO, ONNX Runtime, llama.cpp (README "Used By") |
| [NCCL](../products/nccl.md) | NVIDIA | Apache-2.0 (parts BSD) | collective communication (all-reduce etc.) | NVIDIA GPUs over NVLink, InfiniBand, Ethernet | PyTorch distributed, multi-GPU inference servers (general knowledge, SECONDARY) |

Sources and evidence levels on each product page (accessed 2026-12-08).

## Depends on (below)
[L12](l12-gpu-runtime-compiler.md) runtimes (CUDA, ROCm, Metal, Vulkan, SYCL) and, for CPU kernels,
ISA extensions at [L15](l15-isa-machine-code.md) (AVX-512/AMX, NEON/SVE/SME).

## Serves (above)
[L10](l10-ml-framework.md) frameworks and [L8](l8-inference-server.md) servers that
call kernels directly (vLLM and SGLang ship their own attention kernels; llama.cpp calls ggml).

## Open questions
- Attention kernels in serving engines (FlashInfer, vLLM's own) are part of L8 products, not separate pages yet.
