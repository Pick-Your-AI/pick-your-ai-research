---
title: JAX
layer: L10
also_layers: []
role: framework
operated_by: local
license: open-source (Apache-2.0)
maturity: GA (latest release jax-v0.12.1 published 2026-11-18 on GitHub; accessed 2026-12-08)
vendor: Google
---
# JAX
JAX is a Python library for array computation with composable function transforms (`grad`, `jit`, `vmap`, `pmap`/sharding). It traces Python functions into an intermediate representation (jaxpr), lowers it to StableHLO and compiles it with [XLA](xla.md). It runs in the user's process (operated_by: local). It is developed by Google (repo moved from google/jax to jax-ml/jax). It is NOT a neural-network layer library by itself (Flax, Equinox etc. are separate libraries), not a serving system, and not a compiler (XLA is).

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: [XLA](xla.md) over [Google TPU](google-tpu.md), GPUs ([CUDA](cuda.md); ROCm via plugin, UNVERIFIED), CPU
- Deploys to: exported StableHLO / SavedModel for serving (UNVERIFIED detail)
- Speaks: Python functions in; jaxpr -> StableHLO internally
- Alternatives (same layer): [PyTorch](pytorch.md), [TensorFlow](tensorflow.md), [MLX](mlx.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | training + inference; composable function transformations (grad, jit, vmap...) on NumPy-style programs; "JAX uses XLA to compile and scale your NumPy programs on TPUs, GPUs, and other hardware accelerators" | VERIFIED (README) | https://github.com/jax-ml/jax/blob/main/README.md (2026-12-08) |
| compilation path | traced to jaxpr, lowered to StableHLO, compiled by XLA | SECONDARY (OpenXLA pages say JAX, TF, PyTorch feed XLA via StableHLO) | https://openxla.org/ (2026-12-08) |
| hardware backends | TPU, GPU, CPU (via PJRT plugins) | SECONDARY | https://openxla.org/ (2026-12-08) |
| graph format in | Python functions (traced); StableHLO via export | UNVERIFIED | https://docs.jax.dev/ (2026-12-08) |
| latest version | jax-v0.12.1, published 2026-11-18 (GitHub releases API, read 2026-12-08). Earlier: 0.11.0 on 2026-07-16, 0.11.1 (Aug 2026) added `jax.numpy.top_k` (SECONDARY, gitclear) | VERIFIED (0.12.1) / SECONDARY (older) | https://github.com/jax-ml/jax/releases (2026-12-08); https://www.gitclear.com/open_repos/google/jax/release/jax-v0.11.1 (2026-12-08) |
| 0.11.0 breaking changes | dropped Python 3.11, NumPy 2.0, SciPy 1.14; removed `jax.cloud_tpu_init` | SECONDARY | https://raw.githubusercontent.com/jax-ml/jax/jax-v0.11.0/CHANGELOG.md (2026-12-08, search snippet) |
| versioning | effort-based versioning, not fixed schedule; API deprecations are routine | SECONDARY | https://docs.jax.dev/en/latest/changelog.html (2026-12-08) |
| license | Apache-2.0 | VERIFIED (GitHub repo licence metadata) | https://github.com/jax-ml/jax (2026-12-08) |

## Limits and gotchas
- Still 0.x: breaking changes and removals appear between minor versions.
- Functional, trace-based model: Python side effects and data-dependent control flow need `jax.lax` primitives.
- GPU support depends on matching jaxlib / CUDA plugin wheels.

## Run it locally?
Yes: `pip install jax` for CPU, with CUDA extras for NVIDIA GPUs. TPUs need Google Cloud TPU VMs.

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/jax-ml/jax/blob/main/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | array computation / autodiff / compilation framework | free; "Apache License Version 2.0, January 2004" | n/a | VERIFIED | https://raw.githubusercontent.com/jax-ml/jax/main/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed. Running on Google TPUs is a different product: [Google Compute Engine](google-compute-engine.md).
**Tier gates:** none.
**Limits that act like prices:** none from the licence; you pay for hardware.
**Idle / hidden costs:** none from the software.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/jax-ml/jax/main/LICENSE (read 2026-12-08, VERIFIED)
1. https://www.gitclear.com/open_repos/google/jax/release/jax-v0.11.1 (SECONDARY, 2026-12-08)
2. https://docs.jax.dev/en/latest/changelog.html (search result, 2026-12-08)
3. https://openxla.org/ (search result, 2026-12-08)
4. https://github.com/jax-ml/jax/releases (not fetched; UNVERIFIED)
