---
title: RISC-V (RVV)
layer: L15
also_layers: []
role: compute
operated_by: local
license: open standard (RISC-V International)
maturity: RVA23 profile v1.0 ratified 2024-10 (document dated 2024-10-17); accessed 2026-12-08
vendor: RISC-V International
---
# RISC-V (RVV)
RISC-V is an open instruction set architecture maintained by RISC-V International; anyone may implement it without paying an ISA licence fee. Extensions are ratified by the foundation. It is an ISA, not a chip (L16) and not a product line from a single company. For AI, the vector extension RVV matters most.

## Where it sits
- Layer: [L15 ISA / machine code](../layers/l15-isa-machine-code.md)
- Implemented by: chips from many vendors (L16)
- Used by: [ggml](ggml.md) and other CPU kernels that include RVV code (not individually checked)
- Alternatives (same layer): [x86-64](x86-64.md), [Arm AArch64](arm64.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Open licensing | Open standard, ratified by RISC-V International | SECONDARY | https://riscv.org/ (2026-12-08) |
| RVV 1.0 | Vector extension; ratified late 2021 per background knowledge, date not re-verified | UNVERIFIED | https://github.com/riscv/riscv-v-spec (2026-12-08) |
| RVA23 | Profile v1.0 ratified Oct 2024; vector and hypervisor extensions mandatory | SECONDARY (date from RISC-V announcement via search) / VERIFIED (ratified status: GitHub release "RVA23 and RVB23 Profiles, Ratified", tag rva23-rvb23-ratified, published 2025-01-21) | https://riscv.org/blog/risc-v-announces-ratification-of-the-rva23-profile-standard/ ; https://github.com/riscv/riscv-profiles/releases (2026-12-08) |
| Target workloads | RVA23 described by RISC-V as addressing AI/ML and cryptography | MARKETING | https://riscv.org/ecosystem-news/2024/10/rva23-profile-ratification-bolsters-risc-v-software-ecosystem (2026-12-08) |
| Matrix extension | In development as of my background knowledge; current status unknown | UNVERIFIED | https://riscv.org/ (2026-12-08) |

## Limits and gotchas
- Open ISA does not mean open silicon; vector width and speed differ per chip.
- Many chips predate RVA23 and implement RVV 0.7 or none.
- Matrix extension status must be checked at riscv.org.

## Run it locally?
Only on RISC-V hardware or QEMU. Most readers will not.

## Pricing
Checked 2026-12-08 · pricing page: https://riscv.org/membership/
The ISA is an open standard: free to implement. The specification text is under Creative Commons Attribution 4.0 International (the LICENSE file of https://github.com/riscv/riscv-isa-manual, VERIFIED 2026-12-08: the file contains "Attribution 4.0 International").
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| ISA licence | right to implement RISC-V | $0 (open spec, CC-BY-4.0) | n/a | VERIFIED | https://github.com/riscv/riscv-isa-manual/blob/main/LICENSE (2026-12-08) |
| RISC-V International membership, Premier | voting/board participation (optional) | "$250,000 (USD) for seats on both the Board + TSC; $100,000 (USD) for seat on the TSC" | per year (period not stated in the extract) | VERIFIED | https://riscv.org/membership/ (2026-12-08) |
| membership, Strategic | same | "$35,000 (USD) 5,000+ employees; $15,000 (USD) 500 - 4,999; $5,000 (USD) Up To 499" | per size band | VERIFIED | same |
| membership, Strategic (Startup) | same | "$2,000 (USD) <10 employees & company is <2 years old" | same | VERIFIED | same |
| membership, Community | same | "$0 (USD)" - Academic/Nonprofit Entities | same | VERIFIED | same |
| cores (SiFive etc.) | licensed IP from vendors | contact sales | n/a | UNVERIFIED | not researched |

**Modifiers:** none for the ISA.
**Free tier and credits:** the whole ISA is free; Community membership $0.
**Tier gates:** membership tiers gate working-group voting and board seats, not the right to implement; trademark use is a membership question (page FAQ mentions it; not read in detail).
**Limits that act like prices:** n/a.
**Idle / hidden costs:** third-party core IP and tools are priced by their vendors.
**Price history (last 12 months):** membership fee tiers: no fee change found; the join FAQ changed between 20251221 and 20261103 (a "$0 (USD) Individuals" line was replaced by a line on the $2,000 Strategic Startup tier) | https://web.archive.org/web/20251221224724/https://riscv.org/members/join/ (Wayback via clerk price-hardware-h1).
**Scenarios:** S1-S4 = n/a.

## Sources
- https://riscv.org/membership/ (read 2026-12-08, VERIFIED)
- https://github.com/riscv/riscv-isa-manual/blob/main/LICENSE (read 2026-12-08, VERIFIED)
1. https://riscv.org/ (accessed 2026-12-08)
2. https://github.com/riscv/riscv-v-spec (accessed 2026-12-08, not read)
3. https://riscv.org/blog/risc-v-announces-ratification-of-the-rva23-profile-standard/ (accessed 2026-12-08)
4. https://github.com/riscv/riscv-profiles/releases (accessed 2026-12-08; replaces developer.riscv.org/pdf/rva23-profile.pdf, which failed DNS on 2026-12-08)
- https://web.archive.org/web/20251221224724/https://riscv.org/members/join/ (read 2026-12-08, VERIFIED-ARCHIVE, price history)
