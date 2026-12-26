---
title: L12 GPU runtime / compiler
layer: L12
---
# L12 GPU runtime / compiler

**Definition.** The programming model for an accelerator: the language you write device code in, the compiler that
turns it into an intermediate representation and then machine code, and the user-space runtime API that allocates
device memory, launches kernels and synchronises. Examples: CUDA, ROCm/HIP, Metal, Vulkan compute, SYCL/oneAPI,
OpenCL, WebGPU.

**What belongs here.** Language extensions and shading/compute languages (CUDA C++, HIP, MSL, GLSL/HLSL for Vulkan,
SYCL C++, OpenCL C, WGSL), device compilers (nvcc/NVVM, amdclang/LLVM AMDGPU, Metal compiler, DPC++), runtime and
driver APIs called from user space.
**What does not.**
- The kernel-mode driver that owns the hardware is [L13](l13-driver-os-container.md) (the NVIDIA kernel
  modules are L13; the CUDA runtime/driver API in user space is L12).
- The intermediate and machine code levels themselves (PTX, SASS, SPIR-V, AMDGPU ISA) are
  [L15](l15-isa-machine-code.md); the compiler that produces them is L12.
- Libraries shipped "with CUDA" (cuBLAS, cuDNN, NCCL) are [L11](l11-kernels-libraries.md).

**Boundary tests.** Do you write device code against it, or call it to launch work on a device? -> L12. Is it a
format or instruction set that code is lowered into? -> L15. Does it run in kernel mode? -> L13.

## Sub-kinds
| sub-kind | examples |
|---|---|
| vendor-specific GPU platforms | CUDA (NVIDIA), ROCm/HIP (AMD), Metal (Apple) |
| open cross-vendor standards | Vulkan, OpenCL, SYCL (Khronos); oneAPI (UXL Foundation) |
| web | WebGPU / WGSL (W3C) |

## Comparison
See [Compare: GPU runtimes](../compare/gpu-runtimes.md).

| runtime | vendor | hardware | languages | compiler + IR | open or proprietary | who uses it in AI |
|---|---|---|---|---|---|---|
| [CUDA](../products/cuda.md) | NVIDIA | NVIDIA GPUs | CUDA C++ | nvcc -> NVVM IR -> PTX -> SASS | proprietary | PyTorch, JAX, TensorRT, vLLM |
| [ROCm / HIP](../products/rocm.md) | AMD | AMD Instinct, some Radeon | HIP C++ | Clang/LLVM -> AMDGPU code object | open source | PyTorch ROCm builds, vLLM |
| [Metal](../products/metal.md) | Apple | Apple GPUs | Metal Shading Language | MSL -> AIR -> driver (UNVERIFIED) | proprietary | PyTorch MPS, MLX, llama.cpp |
| [Vulkan](../products/vulkan.md) | Khronos | cross-vendor | GLSL, HLSL, Slang | -> SPIR-V -> driver | open standard | llama.cpp Vulkan backend |
| [SYCL / oneAPI](../products/sycl-oneapi.md) | Khronos / UXL Foundation | Intel and others | SYCL C++ | DPC++ (LLVM) -> SPIR-V or vendor backends | open standard, open compilers | PyTorch XPU, oneDNN |
| [OpenCL](../products/opencl.md) | Khronos | broad | OpenCL C | source/SPIR-V -> driver | open standard | llama.cpp Adreno backend |
| [WebGPU](../products/webgpu.md) | W3C | via browser on Vulkan/Metal/D3D12 | WGSL | WGSL -> Dawn/wgpu -> native API | open standard | ONNX Runtime Web |

Full comparison with versions: [Compare: GPU runtimes](../compare/gpu-runtimes.md).

## Depends on (below)
Kernel-mode drivers and the OS at [L13](l13-driver-os-container.md); lowers to
[L15](l15-isa-machine-code.md) code that runs on [L16](l16-silicon-hardware.md) chips.

## Serves (above)
[L11](l11-kernels-libraries.md) kernel libraries and [L10](l10-ml-framework.md) framework
backends (PyTorch "cuda"/"mps"/"xpu" devices; llama.cpp's ggml backends for CUDA, Metal, Vulkan, SYCL, HIP).
