---
title: AMD ROCm (including HIP)
layer: L12
also_layers: [L11]
role: runtime
operated_by: local
license: open-source (mostly permissive licences per component; per-component licences not re-checked)
maturity: GA - ROCm Core SDK 10.2.0, release notes dated 2026-11-18 (https://rocm.docs.amd.com/en/latest/about/release-notes.html, accessed 2026-12-08)
vendor: AMD
---
# AMD ROCm (including HIP)
ROCm is AMD's open GPU compute platform: runtime, compiler toolchain, HIP programming interface, libraries and profilers. HIP is a CUDA-like C++ language and runtime API inside ROCm; the HIPIFY tools translate CUDA source to HIP. AMD develops it; you install and run it on your own machine (operated_by: local). It is not a kernel driver (the amdgpu driver is L13), not an inference server, and not a framework: [PyTorch](pytorch.md), [JAX](jax.md) and [vLLM](vllm.md) run on top of it.

Naming note: the research plan expected a 7.x line. The current docs show "ROCm Core SDK 10.2.0", and say that since ROCm 7.14 ROCm is built and released with TheRock. The GitHub "latest release" API still returned rocm-7.14.0 (published 2026-07-16), so the GitHub release page lags the docs version.

## Where it sits
- Layer: [L12 GPU runtime / compiler](../layers/l12-gpu-runtime-compiler.md) (math libraries such as rocBLAS, hipBLASLt, rocSPARSE are L11)
- Runs on: amdgpu kernel driver ([L13](../layers/l13-driver-os-container.md)), [AMD Instinct](amd-instinct.md) and some Radeon/Ryzen parts ([L16](../layers/l16-silicon-hardware.md))
- Used by: [PyTorch](pytorch.md), [JAX](jax.md), [vLLM](vllm.md)
- Alternatives (same layer): [CUDA](cuda.md), [Metal](metal.md), [SYCL/oneAPI](sycl-oneapi.md), [OpenCL](opencl.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Latest version | ROCm Core SDK 10.2.0, notes dated 2026-11-18; applies to Linux and Windows | VERIFIED | https://rocm.docs.amd.com/en/latest/about/release-notes.html (2026-12-08) |
| Build system | Since ROCm 7.14, built and released through TheRock | VERIFIED | same release notes (2026-12-08) |
| Supported hardware | Instinct MI300X, MI325X, MI350X, MI355X, MI350P (virtualization notes); some Radeon (e.g. Radeon PRO W7900D) and Ryzen APUs (Ryzen 200/100 series added in 10.2.0) | VERIFIED | same release notes (2026-12-08) |
| HIP | HIP adds new module, library and kernel APIs in 10.2.0; HIP is the CUDA-like source API | VERIFIED | same release notes (2026-12-08) |
| HIPIFY | CUDA-to-HIP translation tools listed as a component in the notes | VERIFIED (component listed) | same release notes (2026-12-08) |
| Compiler / IR | HIP is compiled by the LLVM/Clang-based compiler (amdclang) through the LLVM AMDGPU backend into AMDGPU code objects; LLVM's AMDGPU documentation states "AMDGPU supports the HIP and OpenMP languages" with embedded code objects | VERIFIED (LLVM AMDGPU usage doc) / UNVERIFIED (amdclang naming) | https://llvm.org/docs/AMDGPUUsage.html (2026-12-08) |
| Libraries | hipBLASLt (complex GEMM added), rocSPARSE, hipTensor, rocALUTION | VERIFIED | same release notes (2026-12-08) |
| AI ecosystem | Updated support for PyTorch, JAX and vLLM | VERIFIED | same release notes (2026-12-08) |
| Profilers | ROCm Compute Profiler, ROCm Systems Profiler (rocsys command) | VERIFIED | same release notes (2026-12-08) |

## Limits and gotchas
- Support is per GPU model and per Linux distribution; many Radeon and APU parts are unsupported or limited. Check the support matrix before buying.
- Windows is listed for the release, but which components work there is not checked.
- The GitHub release tag (7.14.0) and docs version (10.2.0) differ; cite the docs for current state.
- Licence per component not verified; the research plan's "mostly MIT/open" is unconfirmed.
- Not a drop-in CUDA replacement: HIPIFY output usually needs manual work, and performance libraries differ.

## Run it locally?
Yes, on a supported AMD GPU under a supported Linux distribution (RHEL, SLES, Ubuntu per the notes). Install via the Runfile Installer or package manager; the common route is the ROCm builds of PyTorch.

## Pricing
Checked 2026-12-08 · pricing page: none (open source) · https://rocm.docs.amd.com/en/latest/about/license.html
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | open-source use | repo LICENSE: "MIT License, Copyright (c) 2023 - 2026 Advanced Micro Devices, Inc."; components carry their own licences (per-component list not read) | n/a | VERIFIED | https://raw.githubusercontent.com/ROCm/ROCm/develop/LICENSE (2026-12-08) |
| proprietary components | closed ROCm parts | "Proprietary products are only available on https://repo.radeon.com . Proprietary components are organized in a proprietary subdirectory" - licence terms not read | n/a | VERIFIED (statement), UNVERIFIED (terms) | https://rocm.docs.amd.com/en/latest/about/license.html (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** free. AMD paid support offering: not found / UNVERIFIED.
**Tier gates:** none found.
**Limits that act like prices:** supported GPUs and Linux distributions only; AMD GPUs only.
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a (free software; licence read today, earlier not compared). Scenarios S1-S4: n/a.

## Sources
- https://raw.githubusercontent.com/ROCm/ROCm/develop/LICENSE (read 2026-12-08, VERIFIED)
- https://rocm.docs.amd.com/en/latest/about/license.html (read 2026-12-08, VERIFIED)
- https://rocm.docs.amd.com/en/latest/about/release-notes.html (primary, 2026-12-08)
- https://api.github.com/repos/ROCm/ROCm/releases/latest (primary, rocm-7.14.0, 2026-12-08)
- https://github.com/ROCm/TheRock (linked from the release notes; not read)
- https://rocm.docs.amd.com/ (primary, 2026-12-08, front page not read in detail)
