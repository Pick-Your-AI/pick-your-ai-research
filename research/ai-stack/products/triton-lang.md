---
title: Triton (language and compiler)
layer: L11
also_layers: [L12]
role: library
operated_by: local
license: open-source (MIT)
maturity: GA - pip-installable, wheels for CPython 3.10-3.14 (https://github.com/triton-lang/triton, accessed 2026-12-08); latest GitHub release v3.9.0 published 2026-10-27 (GitHub API read 2026-12-08)
vendor: triton-lang (originated at OpenAI)
---
# Triton (language and compiler)
Triton is a Python-embedded language and compiler for writing GPU kernels for deep-learning primitives. You write a kernel over blocks of data in Python; the Triton compiler turns it into machine code for the GPU. It was started by Philippe Tillet and OpenAI and is developed in the GitHub organisation triton-lang. It runs on your machine (operated_by: local). It is NOT Triton Inference Server (see [Triton Inference Server](triton-inference-server.md), L8, a different product from NVIDIA), and it is not a framework: [PyTorch](pytorch.md)'s TorchInductor generates Triton kernels (SECONDARY, general knowledge; not read this session).

## Where it sits
- Layer: [L11 Kernels and libraries](../layers/l11-kernels-libraries.md) (the kernel language), with its compiler reaching into [L12](../layers/l12-gpu-runtime-compiler.md)
- Runs on: [CUDA](cuda.md) (via PTX) and [ROCm](rocm.md); hardware in [L16](../layers/l16-silicon-hardware.md)
- Called by: [PyTorch](pytorch.md) (TorchInductor), [FlashAttention](flashattention.md) (a Triton backend for AMD)
- Alternatives (same layer): [CUTLASS](cutlass.md) and CuTe DSL, hand-written CUDA kernels

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What it is | "A language and compiler for writing highly efficient custom Deep-Learning primitives", aiming at higher productivity than CUDA and more flexibility than other DSLs | VERIFIED | https://github.com/triton-lang/triton (README, 2026-12-08) |
| Supported hardware | NVIDIA GPUs with compute capability 8.0+; AMD GPUs with ROCm 6.2+; CPUs "under development" | VERIFIED | same README (2026-12-08) |
| Platform | Linux | VERIFIED | same README (2026-12-08) |
| Code generation | Uses LLVM to generate code for GPUs and CPUs; the build downloads a prebuilt LLVM or can use a custom one at a pinned hash | VERIFIED | same README (2026-12-08) |
| MLIR / PTX / AMDGCN path | Described in the research plan (MLIR -> LLVM -> PTX / AMDGCN); README confirms LLVM only | SECONDARY | https://triton-lang.org/ (not read) |
| Install | `pip install triton`; wheels for CPython 3.10-3.14; nightly wheels | VERIFIED | same README (2026-12-08) |
| Licence | MIT-style permission text, copyright Philippe Tillet and OpenAI | VERIFIED | https://raw.githubusercontent.com/triton-lang/triton/main/LICENSE (2026-12-08) |
| Origin | MAPL 2019 paper "Triton: An Intermediate Language and Compiler for Tiled Neural Network Computations" | VERIFIED | same README (2026-12-08) |

## Limits and gotchas
- The build depends on a specific LLVM revision; the README warns LLVM has no stable API.
- NVIDIA support starts at compute capability 8.0 (Ampere); older GPUs are out.
- Linux only per the README.
- Same name as Triton Inference Server; they share nothing but the word.
- A repo news item announces a Triton Developer Conference on October 19 (year 2026 by the heading); no other roadmap items were read.

## Run it locally?
Yes: `pip install triton` on Linux with a supported NVIDIA or AMD GPU. PyTorch wheels already depend on it for torch.compile on GPU (SECONDARY).

## Pricing
Checked 2026-12-08 · pricing page: none (open source)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | open-source use | MIT: "Permission is hereby granted, free of charge, to any person obtaining a copy of this software" (Copyright 2018-2020 Philippe Tillet, 2020-2022 OpenAI) | n/a | VERIFIED | https://raw.githubusercontent.com/triton-lang/triton/main/LICENSE (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** free.
**Tier gates:** none.
**Limits that act like prices:** NVIDIA backend compiles through the CUDA toolchain (see [CUDA](cuda.md) EULA).
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a (free software; licence read today, earlier not compared). Scenarios S1-S4: n/a.

## Sources
- https://raw.githubusercontent.com/triton-lang/triton/main/LICENSE (read 2026-12-08, VERIFIED)
- https://github.com/triton-lang/triton (README, primary, 2026-12-08)
- https://raw.githubusercontent.com/triton-lang/triton/main/LICENSE (primary, 2026-12-08)
- https://triton-lang.org/ (primary, not read)
