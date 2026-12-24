---
title: NCCL
layer: L11
also_layers: []
role: library
operated_by: local
license: open-source (mostly Apache-2.0; some parts BSD)
maturity: GA - NCCL 2.32.7 in the release notes (https://docs.nvidia.com/deeplearning/nccl/release-notes/index.html, accessed 2026-12-08); GitHub release v2.32.7-1 published 2026-11-24 (GitHub API read 2026-12-08)
vendor: NVIDIA
---
# NCCL
NCCL (pronounced "Nickel", NVIDIA Collective Communications Library) is a stand-alone library of communication routines between GPUs: all-reduce, all-gather, reduce, broadcast, reduce-scatter and arbitrary send/receive patterns. It runs inside distributed training and inference jobs on your machines (operated_by: local). It is not a framework, and not a network driver: it uses the interconnect. The AMD counterpart is RCCL (plain text here; not researched in this slice).

## Where it sits
- Layer: [L11 Kernels and libraries](../layers/l11-kernels-libraries.md)
- Runs on: [CUDA](cuda.md) (L12); interconnects PCIe, NVLink, NVSwitch, InfiniBand Verbs, TCP/IP sockets ([L16](../layers/l16-silicon-hardware.md))
- Called by: [PyTorch](pytorch.md) (distributed backend "nccl"; SECONDARY, general knowledge), [vLLM](vllm.md), [SGLang](sglang.md), [TensorRT-LLM](tensorrt-llm.md) for multi-GPU parallelism (not read from their sources); CUTLASS notes list distributed JAX + NCCL examples
- Alternatives (same layer): RCCL (AMD), MPI collectives; none of those has a page here

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Collectives | All-reduce, all-gather, reduce, broadcast, reduce-scatter, plus any send/receive pattern | VERIFIED | https://github.com/NVIDIA/nccl (README, 2026-12-08) |
| Interconnects | Optimised for PCIe, NVLink, NVSwitch, InfiniBand Verbs, TCP/IP sockets | VERIFIED | same README (2026-12-08) |
| Scale | Arbitrary number of GPUs in one node or across nodes; single- or multi-process (e.g. MPI) | VERIFIED | same README (2026-12-08) |
| Latest version | NCCL 2.32.7 at the top of the release notes; copyright 2026 | VERIFIED | https://docs.nvidia.com/deeplearning/nccl/release-notes/index.html (2026-12-08) |
| Build | `make -j src.build`, needs CUDA; builds for all supported architectures by default; official builds from developer.nvidia.com/nccl | VERIFIED | same README (2026-12-08) |
| Licence | "Most of this project is licensed under the Apache-2 license"; parts retain BSD | VERIFIED | https://raw.githubusercontent.com/NVIDIA/nccl/master/LICENSE.txt (2026-12-08) |
| Newer features (device-side API, symmetric memory) | Not read in the notes this session | UNVERIFIED | https://docs.nvidia.com/deeplearning/nccl/ |

## Limits and gotchas
- NVIDIA GPUs only; AMD systems use RCCL instead.
- Performance depends on topology (NVLink, NVSwitch, network cards); the README does not give numbers.
- Release notes version (2.32.7) is the first match in the page; whether it is the newest release was not cross-checked, and its date is unknown.
- The research plan expected NVLink/InfiniBand mentions: confirmed. Per-release feature lists were not read.

## Run it locally?
Yes, if you have two or more NVIDIA GPUs (or one for testing). Install the packages from NVIDIA or the PyTorch wheels bundle; building from source is also documented.

## Pricing
Checked 2026-12-08 · pricing page: none (open source); paid support via NVIDIA AI Enterprise, see [CUDA](cuda.md) (https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | open-source use | "Most of this project is licensed under the Apache-2 license"; "Parts of the project retain their original BSD license" (the research plan expected BSD-3; the file read today says Apache-2) | n/a | VERIFIED | https://raw.githubusercontent.com/NVIDIA/nccl/master/LICENSE.txt (2026-12-08) |
| NVIDIA AI Enterprise (optional support) | per-GPU subscription | headline: "$4,500 / GPU" for 1 year; "$1 / hour / GPU + CSP Instance Cost(s)" on cloud marketplaces; details on the CUDA page | per GPU | VERIFIED | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** free; AI Enterprise "90-day trial license".
**Tier gates:** enterprise support only with AI Enterprise.
**Limits that act like prices:** NVIDIA GPUs only (RCCL is the AMD equivalent); no licence restriction otherwise.
**Idle / hidden costs:** none for the software.
**Price history (last 12 months):** licence file read today; earlier versions not compared (not checked). Scenarios S1-S4: n/a (free).

## Sources
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (read 2026-12-08, VERIFIED)
- https://github.com/NVIDIA/nccl (README, primary, 2026-12-08)
- https://docs.nvidia.com/deeplearning/nccl/release-notes/index.html (primary, 2026-12-08)
- https://raw.githubusercontent.com/NVIDIA/nccl/master/LICENSE.txt (primary, 2026-12-08)
