---
title: NVIDIA PTX (and the NVCC/NVVM path)
layer: L15
also_layers: [L12]
role: compute
operated_by: local
license: proprietary, documented virtual ISA
maturity: GA - current docs are "PTX ISA 9.5 documentation" with release notes for 9.5 back to 2.x (https://docs.nvidia.com/cuda/parallel-thread-execution/, read 2026-12-08)
vendor: NVIDIA
---
# NVIDIA PTX (and the NVCC/NVVM path)
PTX (Parallel Thread Execution) is NVIDIA's proprietary, publicly documented virtual instruction set for its GPUs. Compilers emit PTX; the driver JIT-compiles it, or `ptxas` ahead of time, into [SASS](sass.md). It is not the real machine code and not a hardware spec: it is a stable target that is forward-compatible across GPU generations.

## Where it sits
- Layer: [L15 ISA / machine code](../layers/l15-isa-machine-code.md) (also [L12](../layers/l12-gpu-runtime-compiler.md) as compiler IR target)
- Lowering: CUDA C++ / [Triton](triton-lang.md) -> NVVM IR (LLVM-based) -> PTX -> `ptxas` -> SASS
- Part of: [CUDA](cuda.md); runs on [H100](nvidia-h100.md), [Blackwell](nvidia-blackwell.md)
- Alternatives (same layer): [SPIR-V](spir-v.md) (IR, vendor neutral)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Documentation | Full PTX ISA reference published by NVIDIA | VERIFIED | https://docs.nvidia.com/cuda/parallel-thread-execution/ (2026-12-08) |
| Versions | current doc is PTX ISA 9.5 (release notes list 9.1-9.5 and older); mapping to CUDA releases: 8.7 (CUDA 12.8), 8.8 (12.9), 9.2 (13.3), 9.4 (13.4 preview), 9.5 (13.5) | VERIFIED (9.5 current) / SECONDARY (CUDA mapping) | https://docs.nvidia.com/cuda/cuda-features-archive/ (2026-12-08, search snippets) |
| wgmma | Warpgroup async MMA introduced in PTX 8.0 (Hopper) | SECONDARY | https://docs.nvidia.com/cuda/archive/12.0.1/parallel-thread-execution/index.html (2026-12-08) |
| tcgen05 | Blackwell 5th-gen tensor-core instructions. The PTX ISA docs (now at 9.5) include the `ue5m3` scale type (introduced in PTX ISA 9.4), `.kind::ti16` and `tcgen05.alloc.exclusive` | VERIFIED | https://docs.nvidia.com/cuda/parallel-thread-execution/index.html, 2026-12-14 (the developer-preview 13.4 URL now redirects here) |
| NVVM IR | "a compiler IR based on the LLVM IR" for GPU kernels; two dialects: an LLVM 7 dialect (LLVM 7.0.1) and a modern dialect based on LLVM 22.1.0 that supports only Blackwell and later | VERIFIED | https://docs.nvidia.com/cuda/nvvm-ir-spec/ (2026-12-08) |
| JIT | Driver compiles PTX at load; basis of forward compatibility | UNVERIFIED (background knowledge) | https://docs.nvidia.com/cuda/parallel-thread-execution/ (2026-12-08) |
| Helper library | CCCL libcudacxx exposes PTX instructions | SECONDARY | https://nvidia.github.io/cccl/unstable/libcudacxx/ptx/instructions.html (2026-12-08) |

## Limits and gotchas
- Instructions are gated by target (sm_90a, sm_100a, sm_100f); PTX is not portable to other vendors.
- JIT adds startup cost; PTX can differ from the SASS actually executed.
- The mapping of PTX versions to CUDA releases above comes from search snippets of the features archive.

## Run it locally?
Yes: `nvcc -ptx kernel.cu` or `cuobjdump -ptx`; needs the CUDA toolkit, an NVIDIA GPU to run.

## Pricing
Checked 2026-12-08 · pricing page: none; licence: https://docs.nvidia.com/cuda/eula/index.html
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| licence (CUDA Toolkit, which contains the PTX compiler/assembler and ISA docs) | right to use the SDK | no charge line in the EULA; scope clause: "The SDK is licensed for you to develop applications only for use in systems with NVIDIA GPUs." | n/a | VERIFIED (scope); price of $0 is inferred from the EULA having no fee term and the toolkit being a free download (not quoted on the page) | https://docs.nvidia.com/cuda/eula/index.html (2026-12-08, section 2.1) |

PTX is NVIDIA-proprietary (not open source); grant: "NVIDIA hereby grants you a non-exclusive, non-transferable license, without the right to sublicense ... to: Install and use the SDK" (EULA 1.1.1).
**Modifiers:** n/a.
**Free tier and credits:** n/a (free toolkit).
**Tier gates:** none; usable only with NVIDIA GPUs per 2.1.
**Limits that act like prices:** n/a.
**Idle / hidden costs:** the cost is the NVIDIA hardware or cloud GPU hours.
**Price history (last 12 months):** not checked.
**Scenarios:** S1-S4 = n/a.

## Sources
- https://docs.nvidia.com/cuda/eula/index.html (read 2026-12-08, VERIFIED)
1. https://docs.nvidia.com/cuda/parallel-thread-execution/ (accessed 2026-12-08)
2. https://docs.nvidia.com/cuda/nvvm-ir-spec/ (accessed 2026-12-08)
3. https://docs.nvidia.com/cuda/developer-preview/13.4/parallel-thread-execution/index.html (accessed 2026-12-08)
4. https://docs.nvidia.com/cuda/cuda-features-archive/ (accessed 2026-12-08)
