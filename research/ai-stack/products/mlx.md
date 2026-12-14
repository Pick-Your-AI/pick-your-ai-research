---
title: MLX
layer: L10
also_layers: []
role: framework
operated_by: local
license: open-source (MIT)
maturity: GA, pre-1.0 (v0.32.5 published 2026-11-25 on GitHub releases; accessed 2026-12-08)
vendor: Apple (ml-explore)
---
# MLX
MLX is an open-source array framework from Apple's machine-learning research group (GitHub org ml-explore) with a NumPy-like Python API, automatic differentiation, lazy evaluation and a unified-memory model on Apple silicon. It runs in the user's process (operated_by: local). It is NOT MLX-LM ([MLX-LM](mlx-lm.md), an L8 package for running and fine-tuning LLMs built on MLX), and not Core ML (a different Apple runtime).

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: [Metal](metal.md) on [Apple silicon](apple-silicon.md), CPU, and a CUDA backend on Linux
- Deploys to: used by [MLX-LM](mlx-lm.md)
- Speaks: Python (also C++, C, Swift APIs: background knowledge, UNVERIFIED)
- Alternatives (same layer): [PyTorch](pytorch.md), [JAX](jax.md), [TensorFlow](tensorflow.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | array framework for machine learning on Apple silicon, with autodiff, vectorisation and graph optimisation (training + inference) | VERIFIED (README) | https://github.com/ml-explore/mlx/blob/main/README.md (2026-12-08) |
| hardware backends | Apple GPU (Metal) and CPU on macOS; `pip install mlx[cuda]` installs a CUDA backend on Linux; `mlx[cpu]` a CPU-only Linux package | VERIFIED (README) | https://github.com/ml-explore/mlx/blob/main/README.md (2026-12-08) |
| CUDA backend status | first landed around v0.27.1 (matmul); 0.31.2 added CUDA FFT and MaskedScatter; installed on Linux with `pip install mlx[cuda]`; a 0.30.0 CUDA wheel targeted Linux x86-64, glibc 2.35+ | SECONDARY | https://releasebot.io/updates/ml-explore/mlx (2026-12-08) |
| distributed | NCCL-based multi-GPU mentioned by a third-party docs mirror, not official | UNVERIFIED (third-party source returned HTTP 410 on 2026-12-08) | none working |
| latest version | 0.32.5, published 2026-11-25 (GitHub releases API, read 2026-12-08) | VERIFIED | https://github.com/ml-explore/mlx/releases (2026-12-08) |
| execution model | lazy computation (arrays materialised only when needed), dynamic graph construction, unified memory model (arrays live in shared memory; ops run on any supported device without copies) | VERIFIED (README) | https://github.com/ml-explore/mlx/blob/main/README.md (2026-12-08) |
| graph format in | Python array code (no import of ONNX/TorchScript) | UNVERIFIED | same |
| license | MIT | VERIFIED (GitHub repo licence metadata) | https://github.com/ml-explore/mlx (2026-12-08) |

## Limits and gotchas
- Pre-1.0 versioning; APIs still change between minor versions.
- The CUDA backend is newer than the Metal one and its feature coverage is unknown; check the release notes per operation.
- Smaller ecosystem than PyTorch; many models need porting (see [MLX-LM](mlx-lm.md) for LLMs).

## Run it locally?
Yes: `pip install mlx` on an Apple silicon Mac; `pip install mlx[cuda]` on Linux with an NVIDIA GPU.

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/ml-explore/mlx/blob/main/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | array framework for Apple silicon | free; "MIT License ... Copyright © 2023 Apple Inc. ... Permission is hereby granted, free of charge" | n/a | VERIFIED | https://raw.githubusercontent.com/ml-explore/mlx/main/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed; no hosted offering.
**Tier gates:** none.
**Limits that act like prices:** hardware lock-in: the main backend runs on Apple silicon via [Metal](metal.md), so you need a Mac (hardware purchase, not a software charge).
**Idle / hidden costs:** none from the software.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/ml-explore/mlx/main/LICENSE (read 2026-12-08, VERIFIED)
1. https://pypi.org/project/mlx-cuda/ (search result, 2026-12-08)
2. https://releasebot.io/updates/ml-explore/mlx (SECONDARY)
3. https://simple-repository.app.cern.ch/project/mlx (SECONDARY)
4. https://github.com/ml-explore/mlx/releases and https://ml-explore.github.io/mlx/ (not fetched; UNVERIFIED)
