---
title: Arm AArch64 (NEON, SVE, SME)
layer: L15
also_layers: []
role: compute
operated_by: local
license: proprietary ISA (licensed by Arm: core licence or architecture licence)
maturity: Armv9.2-A introduced SME; Armv9 line current (accessed 2026-12-08)
vendor: Arm
---
# Arm AArch64 (NEON, SVE, SME)
AArch64 is the 64-bit execution state of the Arm architecture. It is a proprietary ISA owned by Arm and licensed in two ways: a core licence (use Arm's designed cores) or an architecture licence (design own cores that implement the ISA, as Apple does). It is not a chip; chips are L16 (for example [Apple silicon](apple-silicon.md)).

## Where it sits
- Layer: [L15 ISA / machine code](../layers/l15-isa-machine-code.md)
- Implemented by: Arm Neoverse/Cortex, Apple, Qualcomm, AWS Graviton (L16)
- Used by: [ggml](ggml.md) CPU kernels, [ONNX Runtime](onnx-runtime.md)
- Alternatives (same layer): [x86-64](x86-64.md), [RISC-V](risc-v.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| NEON | 128-bit fixed SIMD, baseline on AArch64 | UNVERIFIED | https://developer.arm.com/Architectures/A-Profile%20Architecture (2026-12-08, not read) |
| SVE / SVE2 | Vector-length-agnostic SIMD; SME support does not imply non-streaming SVE | SECONDARY | https://learn.arm.com/insights/sme/ (2026-12-08) |
| SME | Optional AArch64 feature, introduced in Armv9.2-A; outer-product matrix tile and streaming mode | SECONDARY | https://learn.arm.com/insights/sme/ (2026-12-08) |
| SME2 | Adds multi-vector operations and lookup-table support | SECONDARY | https://www.arm.com/technologies/sme2 (2026-12-08) |
| Apple M4 | Reported to implement FEAT_SME and SME2; regular SVE not available, only streaming-mode use; Apple has not documented it | SECONDARY | https://raw.githubusercontent.com/tzakharko/m4-sme-exploration/main/reports/01-sme-overview.md (2026-12-08) |
| Licensing | Core vs architecture licence | UNVERIFIED (from background knowledge; no source read) | https://www.arm.com (2026-12-08) |

## Limits and gotchas
- SME is optional; software must detect it. Streaming-mode switching has costs.
- Apple does not publish SME for M4; evidence is reverse-engineered, so SECONDARY.
- Arm documentation was not fetched directly.

## Run it locally?
Yes, on any AArch64 machine; check `/proc/cpuinfo` feature flags (sve, sme) on Linux.

## Pricing
Checked 2026-12-08 · pricing page: https://www.arm.com/products/licensing/arm-flexible-access
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Arm Flexible Access: licence fee "due only when you tape-out" | right to use Arm IP (cores) in a chip design | no fee amounts on the page; page text: "Low-cost access to Arm IP, tools, & support, with license fees due only when you tape-out" | per tape-out | VERIFIED (terms, no amounts) | https://www.arm.com/products/licensing/arm-flexible-access (2026-12-08) |
| Arm Total Access | broader IP package licence | "The most comprehensive package of IP, tools, support, & training"; no price listed - contact sales | n/a | VERIFIED (no price) | https://www.arm.com/products/licensing/arm-total-access (2026-12-08) |
| Architecture licence (build your own arm64 cores) | right to implement the Arm ISA in own cores | not published - contact Arm | n/a | UNVERIFIED | n/a |
| royalty | per shipped chip | not published; Arm's own filings (20-F/10-K) not read for a per-chip figure | per unit shipped | UNVERIFIED | n/a |

**Modifiers:** secondary figures (SECONDARY, search summary, conflicting, older): Flexible Access annual access fee "starts at $0" per an Arm product page snippet; a 2019 Electronic Design article reported $75,000 a year for one tape-out annually or $200,000 for unlimited tape-outs (https://www.electronicdesign.com/technologies/embedded-revolution/article/21808309/arm-eases-upfront-licensing-fees-to-head-off-riscv); another snippet shows $80k-$212k/yr; early-stage silicon startups "may be eligible ... at zero cost". Royalties are separate from licence fees and are paid per unit shipped (search summary of Arm's product page).
**Free tier and credits:** DesignStart / startup programme at zero cost per snippets above (SECONDARY; eligibility not read).
**Tier gates:** Flexible Access vs Total Access vs architecture licence decide which cores/IP are available; terms by contract.
**Limits that act like prices:** n/a (contractual).
**Idle / hidden costs:** royalty per chip after tape-out on top of the upfront fee.
**Price history (last 12 months):** not checked: Wayback has no snapshot of the Arm Flexible Access page since 2025-12-01 (CDX and available API, timestamps 20251208, 20260308, 20260608, 20260908); the page publishes no amounts anyway.
**Scenarios:** S1-S4 = n/a.

## Sources
- https://www.arm.com/products/licensing/arm-flexible-access (read 2026-12-08, VERIFIED, no amounts)
- https://www.arm.com/products/licensing/arm-total-access (read 2026-12-08)
- https://www.electronicdesign.com/technologies/embedded-revolution/article/21808309/arm-eases-upfront-licensing-fees-to-head-off-riscv (search result, SECONDARY)
1. https://developer.arm.com/Architectures/A-Profile%20Architecture (accessed 2026-12-08)
2. https://learn.arm.com/insights/sme/ (accessed 2026-12-08)
3. https://www.arm.com/technologies/sme2 (accessed 2026-12-08)
4. https://raw.githubusercontent.com/tzakharko/m4-sme-exploration/main/reports/01-sme-overview.md (accessed 2026-12-08)
