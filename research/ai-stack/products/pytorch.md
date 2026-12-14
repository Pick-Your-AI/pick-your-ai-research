---
title: PyTorch
layer: L10
also_layers: []
role: framework
operated_by: local
license: open-source (BSD-3-Clause, "BSD-style")
maturity: GA (v2.15.0 published 2026-10-28 on GitHub releases; accessed 2026-12-08)
vendor: PyTorch Foundation (Linux Foundation)
---
# PyTorch
PyTorch is a Python tensor and automatic-differentiation library used to define, train and run neural networks. It runs inside the user's own process (operated_by: local); there is no PyTorch service. Governance sits with the PyTorch Foundation under the Linux Foundation (UNVERIFIED this session: the governance page was not read; the foundation relationship is long-standing public knowledge). It is NOT an inference server (vLLM, SGLang sit above it on L8), not a kernel library (cuDNN, cuBLAS and Triton sit below it on L11), and not a model format.

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: [CUDA](cuda.md), [ROCm](rocm.md), [Metal](metal.md) (MPS backend), CPU; kernels from [cuDNN](cudnn.md), [cuBLAS](cublas.md), [NCCL](nccl.md)
- Deploys to: served by [vLLM](vllm.md), [SGLang](sglang.md); exported to [ExecuTorch](executorch.md), [ONNX Runtime](onnx-runtime.md), [Core ML](core-ml.md)
- Speaks: Python eager, torch.export graphs, [safetensors](safetensors.md) and pickle checkpoints
- Alternatives (same layer): [JAX](jax.md), [TensorFlow](tensorflow.md), [MLX](mlx.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | training + inference: "Tensor computation (like NumPy) with strong GPU acceleration" and "Deep neural networks built on a tape-based autograd system"; eager by default | VERIFIED (README) | https://github.com/pytorch/pytorch/blob/main/README.md (2026-12-08) |
| compiler path | `torch.compile`: TorchDynamo captures Python bytecode into graphs; TorchInductor lowers them and generates Triton kernels on GPU (Triton itself is L11, see [Triton language](triton-lang.md)). The README confirms the "torch.compile with inductor/triton" pairing; the Dynamo detail is from the compiler docs, not re-read | VERIFIED (Inductor/Triton) / UNVERIFIED (Dynamo detail) | https://github.com/pytorch/pytorch/blob/main/README.md (2026-12-08) |
| hardware backends | README documents NVIDIA CUDA, AMD ROCm and Intel GPU support sections; Apple MPS and CPU also exist (MPS needing macOS 15+ in 2.15 is SECONDARY) | VERIFIED (CUDA/ROCm/Intel GPU) / UNVERIFIED (MPS details) | https://github.com/pytorch/pytorch/blob/main/README.md (2026-12-08) |
| graph format in | Python eager code; `torch.export` ExportedProgram; TorchScript (legacy) | UNVERIFIED (background knowledge) | https://pytorch.org/docs/stable/torch.compiler.html (2026-12-08) |
| latest version | 2.15.0, blog dated 2026-10-28; 2.14 on 2026-09-02, 2.14.1 patch around 2026-09-22 | VERIFIED for 2.15.0 = latest, published 2026-10-28 (GitHub releases API, read 2026-12-08); earlier dates SECONDARY | https://github.com/pytorch/pytorch/releases (2026-12-08) |
| release cadence | stated to be one release per two months in 2026 (was quarterly) | SECONDARY | https://dev-discuss.pytorch.org/c/release-announcements/27.md (2026-12-08) |
| Python support | 2.15 supports Python 3.11 to 3.15 incl. free-threaded builds; 3.10 dropped | SECONDARY | https://pytorch.org/blog/pytorch-2-15-release-blog/ (2026-12-08) |
| distributed | 2.15 makes a rewritten NCCL backend the default; legacy kept as rollback, to be removed in 2.16; flight recorder for hangs | SECONDARY | https://www.devclass.com/devops/2026/11/07/pytorch-215-tackles-the-one-bad-gpu-problem/5308234 (2026-12-08) |
| license | BSD-3-Clause-style (LICENSE file has the three-clause BSD text) | VERIFIED | https://github.com/pytorch/pytorch/blob/main/LICENSE (2026-12-08) |

## Limits and gotchas
- Fast release cadence (about every two months) means removals arrive quickly; 2.15 dropped Python 3.10 and macOS older than 15 for MPS.
- `torch.compile` is a separate opt-in path with graph breaks; eager remains the default behaviour.
- Version numbers above come from news and blog summaries; confirm on the GitHub releases page before pinning.

## Run it locally?
Yes. `pip install torch` with a CUDA, ROCm, XPU or CPU wheel; on Apple silicon the MPS backend uses the GPU.

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/pytorch/pytorch/blob/main/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | training and inference framework | free; BSD-style licence: "Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met" (3 numbered conditions, no-endorsement clause) | n/a | VERIFIED | https://raw.githubusercontent.com/pytorch/pytorch/main/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed; no hosted offering from the project.
**Tier gates:** none.
**Limits that act like prices:** none; you pay for the hardware and cloud you run it on (see [Google Compute Engine](google-compute-engine.md) and other compute pages).
**Idle / hidden costs:** none from the software.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/pytorch/pytorch/main/LICENSE (read 2026-12-08, VERIFIED)
1. https://pytorch.org/blog/pytorch-2-15-release-blog/ (accessed 2026-12-08, via search summary, not read directly)
2. https://dev-discuss.pytorch.org/t/pytorch-2-15-0-general-availability/3470 (search result only)
3. https://pytorch.org/blog/pytorch-2.10-release/ (search result only)
4. https://pytorch.org/docs/stable/torch.compiler.html (listed, not read)
5. https://github.com/pytorch/pytorch/releases (latest release read via GitHub API by area lead, 2026-12-08)
