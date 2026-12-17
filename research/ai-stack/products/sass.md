---
title: NVIDIA SASS (machine code)
layer: L15
also_layers: []
role: compute
operated_by: local
license: proprietary, partially documented machine ISA
maturity: GA, per architecture (sm_90 Hopper, sm_100 Blackwell); instruction lists in the current CUDA Binary Utilities doc (read 2026-12-08)
vendor: NVIDIA
---
# NVIDIA SASS (machine code)
SASS is the real machine code that NVIDIA GPUs execute. It is proprietary and changes with each architecture (sm_90, sm_100, ...), so it is not forward compatible; [PTX](ptx.md) is the stable layer above it. NVIDIA documents the instruction names per architecture but publishes no full encoding or semantics specification.

## Where it sits
- Layer: [L15 ISA / machine code](../layers/l15-isa-machine-code.md)
- Lowering: CUDA C++/Triton -> NVVM IR -> PTX -> `ptxas` -> SASS (stored in cubin, an ELF file)
- Runs on: [H100](nvidia-h100.md), [Blackwell](nvidia-blackwell.md)
- Alternatives (same layer): none in the NVIDIA stack; compare AMD GCN/CDNA ISA (not yet a page)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Tools | cuobjdump, nvdisasm, cu++filt, nvprune; cubin is ELF | VERIFIED | https://docs.nvidia.com/cuda/cuda-binary-utilities/ (2026-12-08) |
| Instruction list | CUDA Binary Utilities section 4 "Instruction Set Reference" has per-family sections: Turing; Ampere and Ada; Hopper; "Blackwell and Rubin". These are opcode lists, not an encoding spec | VERIFIED (current doc) | https://docs.nvidia.com/cuda/cuda-binary-utilities/ (2026-12-08) |
| Disassembly | cuobjdump extracts PTX and cubins from fatbins; nvdisasm takes cubin only, with control-flow analysis | VERIFIED | https://docs.nvidia.com/cuda/cuda-binary-utilities/index.html.md (2026-12-08) |
| Target flags | `nvdisasm -b SM100` selects architecture | VERIFIED | same as above |
| Not documented | Full bit-level encodings and exact semantics: no spec found; absence in search is not proof | UNVERIFIED | https://docs.nvidia.com/cuda/cuda-binary-utilities/ (2026-12-08) |
| Community work | Reverse engineering fills the gap: CuAssembler ("an unofficial cuda assembler, for all generations of SASS"), MaxAs (Maxwell assembler, Nervana), and Jia et al. 2018 "Dissecting the NVIDIA Volta GPU Architecture via Microbenchmarking" (arXiv 1804.06826). Not NVIDIA-endorsed | SECONDARY | https://github.com/cloudcores/CuAssembler , https://github.com/NervanaSystems/maxas , https://arxiv.org/abs/1804.06826 (2026-12-08) |

## Limits and gotchas
- Opcode names differ between architectures; code is not portable.
- Disassembly shows what ptxas chose; scheduling info lives in control bits that NVIDIA does not describe.
- Community encodings may be wrong or stale.

## Run it locally?
Yes: `cuobjdump -sass a.out` or `nvdisasm kernel.cubin` with the CUDA toolkit; no GPU needed to disassemble.

## Pricing
Checked 2026-12-08 · pricing page: none; licence: https://docs.nvidia.com/cuda/eula/index.html
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| licence (CUDA Toolkit binary utilities that compile/inspect SASS) | right to use the SDK | no charge line in the EULA; scope clause: "The SDK is licensed for you to develop applications only for use in systems with NVIDIA GPUs." | n/a | VERIFIED (scope); $0 inferred (no fee term in EULA; free download not quoted) | https://docs.nvidia.com/cuda/eula/index.html (2026-12-08, section 2.1) |

SASS is NVIDIA's proprietary native GPU machine code; it is not publicly specified beyond the instruction list in the CUDA binary utilities docs (not re-read in this pass). Grant: "NVIDIA hereby grants you a non-exclusive, non-transferable license, without the right to sublicense ... to: Install and use the SDK" (EULA 1.1.1).
**Modifiers:** n/a.
**Free tier and credits:** n/a.
**Tier gates:** none; NVIDIA GPUs only.
**Limits that act like prices:** n/a.
**Idle / hidden costs:** cost is the GPU hardware or cloud GPU hours.
**Price history (last 12 months):** not checked.
**Scenarios:** S1-S4 = n/a.

## Sources
- https://docs.nvidia.com/cuda/eula/index.html (read 2026-12-08, VERIFIED)
1. https://docs.nvidia.com/cuda/cuda-binary-utilities/ (accessed 2026-12-08)
2. https://docs.nvidia.com/cuda/archive/13.4.3/cuda-binary-utilities/index.html (accessed 2026-12-08)
3. https://docs.nvidia.com/cuda/parallel-thread-execution/ (accessed 2026-12-08)
4. https://github.com/cloudcores/CuAssembler (accessed 2026-12-08)
5. https://arxiv.org/abs/1804.06826 (accessed 2026-12-08)
