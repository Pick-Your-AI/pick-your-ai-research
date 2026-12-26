---
title: ggml
layer: L11
also_layers: []
role: library
operated_by: local
license: open-source (MIT)
maturity: GA - latest GitHub release v1.2.0 published 2026-12-04 (https://github.com/ggml-org/ggml/releases, GitHub API read 2026-12-08)
vendor: ggml-org (ggml.ai team, joined Hugging Face Feb 2026)
---
# ggml
ggml is a tensor library for machine learning, written in plain C/C++ with no dependencies. It provides tensor operations, quantization, a compute graph and several hardware backends. It is the compute core under [llama.cpp](llama-cpp.md) and whisper.cpp. It runs inside those programs on your machine (operated_by: local). It is NOT [GGUF](gguf.md) (the model file format, L9, though its spec lives in the ggml repo docs) and NOT llama.cpp (the L8 inference engine). It is not a training framework like [PyTorch](pytorch.md).

## Where it sits
- Layer: [L11 Kernels and libraries](../layers/l11-kernels-libraries.md)
- Runs on: CPU ([x86-64](x86-64.md), [arm64](arm64.md)) and GPU runtimes: [CUDA](cuda.md), [Metal](metal.md), [Vulkan](vulkan.md), [ROCm/HIP](rocm.md), [SYCL](sycl-oneapi.md) (per the research plan; README says only "CPU, GPU, NPU, and browser")
- Called by: [llama.cpp](llama-cpp.md) (core changes go through the llama.cpp repo, per the ggml README), [Ollama](ollama.md) (SECONDARY, general knowledge)
- Alternatives (same layer): [oneDNN](onednn.md) (CPU/GPU primitives), [cuBLAS](cublas.md) (GEMM on NVIDIA). MLX is a whole L10 framework, not a peer

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Description | "Simple, portable, and efficient tensor library for machine learning with minimal setup" | VERIFIED | https://github.com/ggml-org/ggml (README, 2026-12-08) |
| Implementation | Plain C/C++ with no dependencies; zero memory allocations at runtime | VERIFIED | same README (2026-12-08) |
| CPU platforms | x86, ARM, RISC-V, LoongArch, PowerPC, s390x, WebAssembly; SIMD kernels for x86, ARM, RISC-V | VERIFIED | same README (2026-12-08) |
| Backends | README: "CPU, GPU, NPU, and browser"; individual GPU backends (CUDA, Metal, Vulkan, HIP, SYCL) not confirmed in the pages read | VERIFIED (generic) / UNVERIFIED (named backends) | same README (2026-12-08) |
| Quantization | 2- to 8-bit integer, plus MXFP4 and NVFP4 microscaling formats | VERIFIED | same README (2026-12-08) |
| File format docs | README links docs/gguf.md, the GGUF format description | VERIFIED | same README (2026-12-08) |
| Licence | MIT badge | VERIFIED | same README (2026-12-08) |
| Ownership | ggml.ai team joined Hugging Face on 2026-02-20; projects stated to stay open and community driven; some outlets call it an acquisition | SECONDARY | https://simonwillison.net/2026/Feb/20/ggmlai-joins-hugging-face/ (via search result, 2026-12-08) |

## Limits and gotchas
- Pull requests for core ggml are directed to the llama.cpp repository, so version history is tied to llama.cpp.
- Do not conflate: ggml (library), GGUF (format), llama.cpp (engine). Older "GGML" model files were a legacy format replaced by GGUF.
- Per-backend operator coverage differs; unsupported ops fall back to CPU (general knowledge, not read here).
- The Hugging Face move is reported by secondary sources; the primary Hugging Face blog post was not fetched. Whether it was a "joining" or "acquisition" differs by outlet.

## Run it locally?
Yes, but usually through llama.cpp. To use ggml directly: clone, build with CMake, and try examples/simple (a matrix multiplication example).

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/ggml-org/ggml/blob/master/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | tensor library for local inference | free; "MIT License ... Copyright (c) 2023-2026 The ggml authors ... Permission is hereby granted, free of charge" | n/a | VERIFIED | https://raw.githubusercontent.com/ggml-org/ggml/master/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed; no hosted offering.
**Tier gates:** none.
**Limits that act like prices:** none.
**Idle / hidden costs:** none from the software.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/ggml-org/ggml/master/LICENSE (read 2026-12-08, VERIFIED)
- https://github.com/ggml-org/ggml (README, primary, 2026-12-08)
- https://github.com/ggml-org/llama.cpp (README, primary; backend list not found in the part read)
- https://simonwillison.net/2026/Feb/20/ggmlai-joins-hugging-face/ (secondary, 2026-12-08)
- https://github.com/ggml-org/llama.cpp/discussions/19759 (primary announcement discussion, appeared in search results, not read)
