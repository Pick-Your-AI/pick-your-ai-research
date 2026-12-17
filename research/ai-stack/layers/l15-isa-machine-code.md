---
title: L15 ISA / machine code
layer: L15
---
# L15 ISA / machine code

**Definition.** The instruction-set architectures and code levels that software is lowered into before it runs:
CPU ISAs (x86-64, AArch64, RISC-V) with their vector/matrix extensions, and GPU code levels (NVIDIA PTX, a documented
virtual ISA; NVIDIA SASS, the real per-architecture machine code; SPIR-V, Khronos's portable IR; AMD's GCN/CDNA/RDNA
ISAs). This layer has few "products"; its pages are ISAs and code levels.

**What belongs here.** An ISA or IR specification and the code expressed in it.
**What does not.** The chip that implements an ISA is [L16](l16-silicon-hardware.md) (Apple silicon is
L16, arm64 is L15). The compiler that emits the code is [L12](l12-gpu-runtime-compiler.md).

## The lowering chain (GPU path, NVIDIA)
1. Python model code -> framework graph ([L10](l10-ml-framework.md): PyTorch eager ops, or a
   torch.compile / XLA graph).
2. Graph -> kernel source ([L11](l11-kernels-libraries.md)): a precompiled library call (cuBLAS,
   cuDNN), or generated kernel source (TorchInductor emits Triton; XLA emits LLVM IR directly).
3. Kernel source -> IR ([L12](l12-gpu-runtime-compiler.md)): CUDA C++ through nvcc to NVVM IR (an
   LLVM IR dialect); Triton through its MLIR dialects to LLVM IR.
4. IR -> PTX (L15): virtual ISA text, stable across GPU generations; can be JIT-compiled by the driver later.
5. PTX -> SASS (L15): ptxas (or the driver's JIT) produces machine code for one architecture (sm_90 for H100,
   sm_100 for B200).
6. SASS runs on the GPU ([L16](l16-silicon-hardware.md)).
AMD path: HIP/Triton -> LLVM IR -> LLVM AMDGPU backend -> AMDGPU ISA (code object). Khronos path: GLSL/HLSL/OpenCL C/
SYCL -> SPIR-V -> the vendor driver compiles SPIR-V to native ISA. Apple: MSL -> AIR -> driver compiles to GPU ISA
(not public).

## The lowering chain (CPU path)
Framework op -> CPU kernel library (oneDNN, XNNPACK, ggml CPU backend, Accelerate) written with intrinsics or JIT
code generation -> native ISA with extensions (x86-64 AVX-512 / AMX; AArch64 NEON / SVE / SME; RISC-V RVV).

## Comparison
| ISA / code level | owner | licensing model | kind (CPU ISA / virtual ISA / IR / machine code) | AI-relevant extensions | documented publicly? |
|---|---|---|---|---|---|
| [x86-64](../products/x86-64.md) | Intel, AMD | proprietary, cross-licensed; no open licence | CPU ISA | AVX-512 (incl. on AMD Zen 4), AVX10, AMX tiles (Intel) | yes (Intel SDM, AMD manuals) |
| [Arm AArch64](../products/arm64.md) | Arm | proprietary, licensed by Arm (core or architecture licence; UNVERIFIED) | CPU ISA | NEON, SVE/SVE2, SME/SME2 | yes (Arm ARM) |
| [RISC-V](../products/risc-v.md) | RISC-V International | open standard | CPU ISA | RVV 1.0 vector; RVA23 profile (ratified; GitHub release 2025-01-21); matrix extension status unknown | yes |
| [NVIDIA PTX](../products/ptx.md) | NVIDIA | proprietary, documented | virtual ISA | wgmma (Hopper), tcgen05 (Blackwell); current PTX ISA 9.5 | yes, full reference |
| [NVIDIA SASS](../products/sass.md) | NVIDIA | proprietary | machine code (per architecture) | tensor-core instructions per sm_XX | partly: opcode lists only, no encoding spec |
| [SPIR-V](../products/spir-v.md) | Khronos | open standard | portable IR | cooperative-matrix capabilities via extensions | yes, SPIR-V 1.6 rev 7 (2026-03-12) |

Not yet pages: AMD GCN/CDNA/RDNA ISAs (documented by AMD), Apple GPU ISA (not public).

## Depends on / serves
Implemented by [L16](l16-silicon-hardware.md) chips; targeted by
[L12](l12-gpu-runtime-compiler.md) compilers.
