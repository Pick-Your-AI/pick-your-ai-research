---
title: SPIR-V
layer: L15
also_layers: [L12]
role: compute
operated_by: local
license: open standard (Khronos), royalty-free
maturity: SPIR-V 1.6, Revision 7 dated 2026-03-12 (Khronos registry, read 2026-12-08); accessed 2026-12-08
vendor: Khronos Group
---
# SPIR-V
SPIR-V is Khronos's binary intermediate representation for graphics shaders and compute kernels, an open standard. It is used by Vulkan, OpenCL (kernel input) and SYCL toolchains. It is an IR, not a machine ISA: each GPU driver compiles SPIR-V into the chip's own instruction set. It is not an AI framework.

## Where it sits
- Layer: [L15 ISA / machine code](../layers/l15-isa-machine-code.md) (also [L12](../layers/l12-gpu-runtime-compiler.md))
- Consumed by: [Vulkan](vulkan.md), [OpenCL](opencl.md), [SYCL and oneAPI](sycl-oneapi.md)
- Produced from: GLSL, HLSL, Slang, OpenCL C, SYCL via compilers
- Alternatives (same layer): [PTX](ptx.md) (NVIDIA-only virtual ISA)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Version | 1.6 released 2021-12-16; seven revisions listed, latest Revision 7 on 2026-03-12 (revisions 2-6: 2022-06-21, 2023-12-04, 2024-07-03, 2025-01-30, 2025-07-10) | VERIFIED | https://registry.khronos.org/SPIR-V/ (2026-12-08) |
| Machine-readable grammar | Published with the spec; SPIRV-Headers repo tracks grammar | VERIFIED (listed) | https://registry.khronos.org/SPIR-V/specs/unified1/MachineReadableGrammar.html (2026-12-08) |
| Extensions | Capabilities and extension instruction sets add features | UNVERIFIED | https://registry.khronos.org/SPIR-V/ (2026-12-08) |
| LLVM | LLVM 20 reportedly made the SPIR-V target an official backend (headline only, not confirmed in LLVM release notes) | UNVERIFIED | https://www.khronos.org/spirv/ (2026-12-08) |
| Governance | Khronos Group | SECONDARY | https://www.khronos.org/spirv/ (2026-12-08) |

## Limits and gotchas
- Optimization and final code quality are the driver's job.
- Different consumers (Vulkan vs OpenCL) accept different SPIR-V capability subsets.
- Version-to-driver mapping not checked.

## Run it locally?
Yes: SPIRV-Tools (`spirv-dis`, `spirv-val`) and glslang or Slang compile and inspect SPIR-V without a GPU.

## Pricing
Checked 2026-12-08 · pricing page: https://www.khronos.org/members/ and https://www.khronos.org/adopters
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| spec licence | right to read/use the SPIR-V spec | "Khronos grants a conditional copyright license to use and reproduce the unmodified Specification for any purpose, without fee or royalty, EXCEPT no licenses to any patent, trademark or other intellectual property rights are granted under these terms." | n/a | VERIFIED | https://registry.khronos.org/SPIR-V/specs/unified1/SPIRV.html (2026-12-08) |
| implementing | build SPIR-V producers/consumers | "Develop license-free, royalty-free products using Khronos Technologies"; "Software developers are free to use Khronos standards to program software tools, applications, and middleware with no restrictions and no need to become an Adopter." | n/a | VERIFIED | https://www.khronos.org/adopters (2026-12-08) |
| Khronos membership: Promoter / Contributor | working-group voting (optional) | "$90,000 per year" / "$22,000 per year" | per year | VERIFIED | https://www.khronos.org/members/ (2026-12-08) |
| membership: Non-Profit / Associate / Academic | same | "$9,000 per year" / "$4,000+ per year ($220 per employee, up to 100 employees)" / "$1,000 per year" | per year | VERIFIED | same |
| Adopter fee (for conformant products using the API trademark) | conformance submission | no SPIR-V row on the adopters table read; e.g. Vulkan subscription "$95,000" members / "$120,000" non-members; OpenCL 3.0 "$25,000" / "$30,000" | per API | VERIFIED (other APIs) | https://www.khronos.org/adopters (2026-12-08) |

**Modifiers:** Adopter fee applies only to using API trademarks after conformance, not to using SPIR-V.
**Free tier and credits:** SPIR-V use is free; Academic adopter discounts exist for OpenCL ($1,500).
**Tier gates:** membership gates voting and early access; Adopter status gates trademark use.
**Limits that act like prices:** n/a.
**Idle / hidden costs:** none for the format; the Khronos IP framework grants no patent licence under the spec text, only under membership/adopter agreements.
**Price history (last 12 months):** no change found: Khronos membership fees identical in 20251224043725 and today ($90,000 / $22,000 / $9,000 / $4,000+ / $1,000 per year) | https://web.archive.org/web/20251224043725/https://www.khronos.org/members/ (VERIFIED-ARCHIVE, read by lead).
**Scenarios:** S1-S4 = n/a.

## Sources
- https://registry.khronos.org/SPIR-V/specs/unified1/SPIRV.html (read 2026-12-08, VERIFIED licence text)
- https://www.khronos.org/members/ (read 2026-12-08, VERIFIED)
- https://www.khronos.org/adopters (read 2026-12-08, VERIFIED)
1. https://registry.khronos.org/SPIR-V/ (accessed 2026-12-08)
2. https://registry.khronos.org/SPIR-V/specs/unified1/SPIRV.html (accessed 2026-12-08)
3. https://www.khronos.org/spirv/ (accessed 2026-12-08)
- https://web.archive.org/web/20251224043725/https://www.khronos.org/members/ (read 2026-12-08, VERIFIED-ARCHIVE, price history)
