---
title: ExecuTorch
layer: L10
also_layers: []
role: framework
operated_by: local
license: open-source (BSD-3-Clause-style)
maturity: GA (1.0 on 2025-10-22 per Arm developer blog; latest v1.6.0 published 2026-11-12 on GitHub; accessed 2026-12-08)
vendor: PyTorch (Meta-led, PyTorch Foundation project)
---
# ExecuTorch
ExecuTorch is the PyTorch on-device inference runtime. A PyTorch model is exported (`torch.export`), lowered to an edge program, optionally partitioned to hardware "delegates", and saved as a `.pte` file that a small C++ runtime loads on phones, embedded boards and microcontrollers. It runs in the app's process (operated_by: local). It is NOT PyTorch itself ([PyTorch](pytorch.md) is the training/eager framework), not a model server, and not a replacement for LiteRT or [Core ML](core-ml.md) (alternatives).

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: delegates for CPU (XNNPACK, Arm KleidiAI), Arm Ethos-U NPUs, Qualcomm Hexagon NPU, Cadence DSPs, Core ML, Vulkan, MPS ([Vulkan](vulkan.md), [Metal](metal.md))
- Deploys to: Android, iOS, embedded Linux, microcontrollers
- Speaks: `torch.export` graphs in; `.pte` out
- Alternatives (same layer): [ONNX Runtime](onnx-runtime.md), [Core ML](core-ml.md), [OpenVINO](openvino.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | inference-only, on-device | SECONDARY | https://pytorch.org/blog/introducing-executorch-1-0/ (2026-12-08) |
| 1.0 GA | General availability 2025-10-22; marked exit from beta, with stability and multimodal focus | SECONDARY (Arm blog via search summary) | https://developer.arm.com/community/arm-community-blogs/b/ai-blog/posts/executorch-1-0-is-here-and-with-sme2-optimizations-through-kleidiai |
| hardware backends | CPU, GPU, NPU across vendors; Arm Ethos-U backend described as production quality; new VGF backend for Arm neural technology; Qualcomm Hexagon NPU; Cadence audio ops (50+) | SECONDARY | https://newsroom.arm.com/news/executorch-1-0 (2026-12-08) |
| other delegates | README lists XNNPACK (CPU), Vulkan (GPU), Qualcomm, Core ML and other backends; each needs its own export | VERIFIED (README) | https://github.com/pytorch/executorch/blob/main/README.md (2026-12-08) |
| graph format in | PyTorch model captured with `torch.export` | VERIFIED (README) | https://github.com/pytorch/executorch/blob/main/README.md (2026-12-08) |
| file format out | `.pte` program file, specialised per backend; runtime APIs in C++, Python, Swift/Objective-C, Kotlin/Java, JavaScript | VERIFIED (README) | https://github.com/pytorch/executorch/blob/main/README.md (2026-12-08) |
| latest version | 1.6.0, published 2026-11-12 (GitHub releases API, read 2026-12-08) | VERIFIED | https://github.com/pytorch/executorch/releases (2026-12-08) |
| license | BSD licence with three-clause wording ("BSD License For ExecuTorch software") | VERIFIED | https://github.com/pytorch/executorch/blob/main/LICENSE (2026-12-08) |

## Limits and gotchas
- The model must be exportable with `torch.export`; dynamic Python control flow can block export.
- Delegates are per-hardware: a `.pte` lowered for one backend may not run on another.
- This page's GA date is from a vendor blog summary, not the GitHub release page.

## Run it locally?
Yes, on a development machine: `pip install executorch` to export and run on CPU, then build runtimes for Android/iOS targets.

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/pytorch/executorch/blob/main/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | on-device inference runtime | free; licence file opens "BSD License For "ExecuTorch" software" (copyright Meta Platforms, Arm, Qualcomm, Apple, MediaTek; BSD variant clause count not read) | n/a | VERIFIED | https://raw.githubusercontent.com/pytorch/executorch/main/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed; no hosted offering.
**Tier gates:** none.
**Limits that act like prices:** none from the licence. Some delegates target proprietary hardware stacks (e.g. [Core ML](core-ml.md)) that carry their own lock-in.
**Idle / hidden costs:** none from the software.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/pytorch/executorch/main/LICENSE (read 2026-12-08, VERIFIED)
1. https://pytorch.org/blog/introducing-executorch-1-0/ (search result, 2026-12-08)
2. https://developer.arm.com/community/arm-community-blogs/b/ai-blog/posts/executorch-1-0-is-here-and-with-sme2-optimizations-through-kleidiai (SECONDARY)
3. https://newsroom.arm.com/news/executorch-1-0 (SECONDARY)
4. https://github.com/pytorch/executorch/releases and https://docs.pytorch.org/executorch/ (not fetched; UNVERIFIED)
