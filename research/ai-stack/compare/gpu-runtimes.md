---
title: "Compare: GPU runtimes (L12)"
layer: L12
---
# Compare: GPU runtimes and compilers (L12 only)

Scope: the programming model, device compiler and user-space runtime for accelerators, all on
[L12 GPU runtime / compiler](../layers/l12-gpu-runtime-compiler.md). Kernel libraries (cuBLAS, cuDNN) are L11,
kernel drivers are L13, and the code levels these compilers emit (PTX, SASS, SPIR-V) are L15; none of those are compared
here. Facts come from the linked product pages, which carry the sources; accessed 2026-12-08.

## At a glance
| runtime | steward | hardware | languages | compiler + IR path | open or proprietary | latest (date) | AI users (examples) |
|---|---|---|---|---|---|---|---|
| [CUDA](../products/cuda.md) | NVIDIA | NVIDIA GPUs only | CUDA C++ (plus Python via other projects) | nvcc -> NVVM IR (LLVM-based) -> [PTX](../products/ptx.md) -> ptxas -> [SASS](../products/sass.md) | proprietary toolkit (NVIDIA EULA); some libraries open | CUDA Toolkit 13.5.1 (December 2026) | PyTorch, JAX, TensorRT, vLLM |
| [ROCm / HIP](../products/rocm.md) | AMD | AMD Instinct and some Radeon GPUs | HIP (CUDA-like C++), plus HIPIFY translation from CUDA | Clang/LLVM -> LLVM AMDGPU backend -> AMDGPU code object | open source, mostly permissive per component | ROCm Core SDK 10.2.0 (notes dated 2026-11-18); built with TheRock since 7.14 | PyTorch ROCm builds, vLLM, llama.cpp HIP backend |
| [Metal (+ MPS / MPS Graph)](../products/metal.md) | Apple | Apple silicon Macs (M1+), A14+ devices, Vision Pro (Metal 4) | Metal Shading Language (C++-based) | MSL -> AIR -> driver compiles to Apple GPU ISA (not public; AIR path UNVERIFIED) | proprietary | Metal 4 | PyTorch "mps" device, MLX, llama.cpp Metal backend, Core ML |
| [Vulkan (compute)](../products/vulkan.md) | Khronos | cross-vendor GPUs (desktop and mobile) | GLSL, HLSL, Slang compute shaders | shader -> [SPIR-V](../products/spir-v.md) -> vendor driver -> native ISA | open standard, royalty-free; drivers vary | 1.4.x point releases (1.4.367 dated 2026-10-30) | llama.cpp Vulkan backend (uses VK_KHR_cooperative_matrix) |
| [SYCL / oneAPI](../products/sycl-oneapi.md) | Khronos (SYCL); UXL Foundation (oneAPI) | Intel GPUs/CPUs; other vendors via DPC++ plugins or AdaptiveCpp | single-source C++ (SYCL) | DPC++ (Intel LLVM fork) -> SPIR-V or vendor backends | open standard; open-source compilers | SYCL 2020 Revision 11 | PyTorch XPU (Intel GPUs), llama.cpp SYCL backend, oneDNN |
| [OpenCL](../products/opencl.md) | Khronos | broad: CPUs, GPUs, mobile GPUs, FPGAs | OpenCL C / C++ for OpenCL | source or SPIR-V -> vendor driver | open standard, royalty-free | 3.0 line (latest point release unknown) | llama.cpp OpenCL backend for Qualcomm Adreno |
| [WebGPU](../products/webgpu.md) | W3C | any GPU through the browser (via Vulkan, Metal, D3D12) | WGSL | WGSL -> browser engine (Dawn, wgpu) -> native API | open standard, royalty-free | Candidate Recommendation Draft, 2026-11-16 | ONNX Runtime Web (WebGPU execution provider) |

## How to choose
- **You have NVIDIA GPUs and want the widest library support:** CUDA. Everything at L11 (cuBLAS, cuDNN,
  FlashAttention, CUTLASS, NCCL) targets it first.
- **AMD Instinct:** ROCm/HIP. Most CUDA source ports with HIPIFY; framework support is mainly through PyTorch's ROCm builds.
- **Mac:** Metal, usually indirectly (PyTorch MPS, MLX, llama.cpp). There is no CUDA on macOS.
- **One binary for many vendors (desktop, Android):** Vulkan compute. It is the usual choice for local inference engines.
- **Intel GPUs and portable C++:** SYCL/oneAPI.
- **In the browser:** WebGPU.
- **Legacy or embedded devices:** OpenCL. Its AI use today is mostly mobile GPUs.

## What is NOT comparable here
- Triton (the language) compiles to PTX or AMDGPU through LLVM and is an L11 kernel DSL: [Triton language](../products/triton-lang.md).
- XLA compiles whole graphs and is L10: [XLA](../products/xla.md).
- Libraries "shipped with CUDA" are L11: [cuBLAS](../products/cublas.md), [cuDNN](../products/cudnn.md).

## Gaps
- AI-user columns are examples. Those for CUDA, Vulkan, OpenCL and WebGPU are sourced on the product pages. The ROCm, SYCL and Metal examples are partly from general knowledge.
- Metal's MSL -> AIR path and its closed status are not confirmed from an Apple page (UNVERIFIED on the Metal page).
- The latest OpenCL 3.0.x point release and the date of Vulkan 1.4.370 are unknown.
