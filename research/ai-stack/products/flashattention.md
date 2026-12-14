---
title: FlashAttention
layer: L11
also_layers: []
role: library
operated_by: local
license: open-source (BSD-3-Clause)
maturity: GA for FA2; FA3 labelled beta; FA4 (CuTeDSL) installable as flash-attn-4 - per README read 2026-12-08 (https://github.com/Dao-AILab/flash-attention); latest GitHub release v2.8.3.post2 published 2026-10-13 (GitHub API read 2026-12-08); FA3/FA4 version numbers unknown
vendor: Dao-AILab
---
# FlashAttention
FlashAttention is a set of exact-attention GPU kernels, developed by Tri Dao and collaborators in the Dao-AILab GitHub organisation. It computes attention in tiles to avoid writing the full attention matrix to GPU memory. It is a library you install on your own machine (operated_by: local). It is not a model, not an inference server, and not an approximation of attention (the output is exact). Frameworks such as [PyTorch](pytorch.md) and servers such as [vLLM](vllm.md) call it or ship their own variants.

## Where it sits
- Layer: [L11 Kernels and libraries](../layers/l11-kernels-libraries.md)
- Runs on: [CUDA](cuda.md) (NVIDIA) and [ROCm](rocm.md) (AMD); FA4 is written in CuTeDSL (see [CUTLASS](cutlass.md))
- Called by: the repo's usage.md lists adopters (not read); PyTorch and vLLM use FlashAttention-style kernels (SECONDARY, general knowledge)
- Alternatives (same layer): SDPA kernels in [cuDNN](cudnn.md), attention kernels written in [Triton](triton-lang.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| FA1 / FA2 | Official implementation; papers arXiv 2205.14135 (FA) and tridao.me flash2.pdf (FA2) | VERIFIED | https://github.com/Dao-AILab/flash-attention (README, 2026-12-08) |
| FA2 on NVIDIA | Ampere, Ada, Hopper; fp16 and bf16 (bf16 needs Ampere or newer); head dim up to 256; CUDA 12.0+; PyTorch 2.2+ | VERIFIED | same README (2026-12-08) |
| FA3 (beta) | Hopper (H100/H800) only; FP16/BF16 forward and backward, FP8 forward; CUDA >= 12.3 (12.8 recommended); paper flash3.pdf | VERIFIED | same README (2026-12-08) |
| FA4 | Written in CuTeDSL; Hopper and Blackwell (H100, B200); `pip install flash-attn-4`, `[cu13]` extra for CUDA 13 | VERIFIED | same README (2026-12-08) |
| ROCm port | Two backends for FA2: Composable Kernel (default; MI200x, MI250x, MI300x, MI355x, RDNA 3/4; fp16/bf16) and a Triton backend (CDNA, RDNA; fp16, bf16, fp32; FP8 via the FA3 interface; kernels from the aiter package); ROCm 6.0+ | VERIFIED | same README (2026-12-08) |
| Features (Triton backend) | Causal masking, variable sequence length, MQA/GQA, dropout, rotary, ALiBi, paged attention | VERIFIED | same README (2026-12-08) |
| Licence | BSD 3-Clause, copyright 2022 contributors | VERIFIED | https://raw.githubusercontent.com/Dao-AILab/flash-attention/main/LICENSE (2026-12-08) |

## Limits and gotchas
- Linux first; Windows is "might work" per the README.
- Building FA2 from source is slow and RAM-hungry; use ninja and set MAX_JOBS.
- Each generation targets specific GPUs: FA3 is Hopper only; FA2 does not cover Blackwell in the README; Turing needs a separate repo.
- Release versions and dates were not read (GitHub API rate limited); "unknown".
- FA4 maturity label is not stated in the README beyond install instructions.

## Run it locally?
Yes, on a supported NVIDIA or AMD GPU: `pip install flash-attn --no-build-isolation` (FA2) or `pip install flash-attn-4` (FA4). Many users get it indirectly through PyTorch SDPA or an inference server.

## Pricing
Checked 2026-12-08 · pricing page: none (open source)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | open-source use | "BSD 3-Clause License", "Copyright (c) 2022, the respective contributors" | n/a | VERIFIED | https://raw.githubusercontent.com/Dao-AILab/flash-attention/main/LICENSE (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** free.
**Tier gates:** none.
**Limits that act like prices:** build needs a CUDA (nvcc) or ROCm toolchain; long compile times are a time cost.
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a (free software; licence read today, earlier not compared). Scenarios S1-S4: n/a.

## Sources
- https://raw.githubusercontent.com/Dao-AILab/flash-attention/main/LICENSE (read 2026-12-08, VERIFIED)
- https://github.com/Dao-AILab/flash-attention (README, primary, 2026-12-08)
- https://raw.githubusercontent.com/Dao-AILab/flash-attention/main/LICENSE (primary, 2026-12-08)
- https://arxiv.org/abs/2205.14135 (primary, linked in README)
- https://tridao.me/blog/2024/flash3/ (primary, linked in README, not read)
