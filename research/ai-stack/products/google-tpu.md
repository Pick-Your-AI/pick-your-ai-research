---
title: Google Cloud TPU (v5e, v5p, v6e Trillium, v7 Ironwood)
layer: L16
also_layers: []
role: hardware
operated_by: provider-managed
license: proprietary
maturity: v5p and v6e documented as available; TPU7x (Ironwood) documented as "latest TPU" on Cloud TPU docs; GA date not confirmed (docs accessed 2026-12-08; Google blog Nov 2025 said "generally available in the coming weeks", SECONDARY)
vendor: Google
---
# Google Cloud TPU (v5e, v5p, v6e Trillium, v7 Ironwood)

TPUs are Google's own AI accelerator chips (matrix-multiply "TensorCores" plus SparseCores). They are not sold as cards: you rent them on Google Cloud as TPU VMs, in multi-host "slices" and pods. This page covers the chips and pod hardware, not [XLA](xla.md), [JAX](jax.md) or the Google Cloud service wrapper ([Google Compute Engine](google-compute-engine.md) exposes TPUs as resources). Google's earlier TPU v4 and v2/v3 are not covered.

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Needs (L12): [XLA](xla.md) compiler; frameworks [JAX](jax.md) and [PyTorch](pytorch.md) (Cloud TPU docs have "PyTorch on Cloud TPU" and "JAX AI stack" sections)
- Memory: [HBM](hbm.md)
- Get it: Google Cloud only; TPU7x requires GKE per a search summary of the docs (not confirmed on the page text read)
- Alternatives (same layer): [AWS Trainium](aws-trainium.md), [NVIDIA Blackwell](nvidia-blackwell.md), [AMD Instinct](amd-instinct.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| v6e (Trillium) | 1 TensorCore/chip; 918 TFLOPs BF16, 1836 TOPs INT8; 32 GB HBM at 1638 GBps; ICI 800 GBps per chip; 256 chips per pod, 2D torus | VERIFIED | https://cloud.google.com/tpu/docs/v6e (2026-12-08) |
| v5p | 459 TFLOPs BF16; 95 GiB allocatable HBM (96 physical) at 2765 GBps; 8,960 chips per pod, 3D torus; 2 TensorCores and 4 SparseCores per chip | VERIFIED | https://cloud.google.com/tpu/docs/v5p (2026-12-08) |
| TPU7x (Ironwood) | 2 TensorCores and 4 SparseCores per chip; 2307 TFLOPs BF16, 4614 FP8; 192 GiB HBM at 7380 GBps; ICI 1200 GBps; 9,216 chips per pod | VERIFIED | https://docs.cloud.google.com/tpu/docs/tpu7x (2026-12-08) |
| Generation comparison | v5p vs v6e vs TPU7x in one table: chips/pod 8960 / 256 / 9216 | VERIFIED | https://docs.cloud.google.com/tpu/docs/tpu7x (2026-12-08) |
| Access model | TPU VM instances, multi-host slices, reservations (calendar mode, future reservation), Flex-start, Spot, managed instance groups | VERIFIED (docs nav and titles) | https://docs.cloud.google.com/tpu/docs/tpu7x (2026-12-08) |
| Ironwood GA | Google blog (Nov 2025) says GA "in the coming weeks"; no dated GA notice found | SECONDARY | https://www.constellationr.com/index.php/insights/news/google-clouds-ironwood-ready-general-availability (search snippet, 2026-12-08) |
| Process node, TDP | Not stated on the docs pages read: unknown | UNVERIFIED | n/a |
| v5e | Not read in this pass | UNVERIFIED | https://cloud.google.com/tpu/docs/v5e |

## Limits and gotchas
- Cloud-only: you cannot buy or install a TPU. Capacity depends on reservations and regional availability (docs have capacity-mode pages).
- Docs list allocatable HBM, less than physical (v5p: 95 of 96 GiB); framework-reported memory is the usable number.
- Software path is XLA-centric; CUDA code does not run on TPUs.
- TPU7x access may be gated (a localized docs page reportedly says to contact the account team); not verified in English text.
- Some TPU numbers in the docs are peak, not measured performance.

## Run it locally?
No. TPUs are available only as Google Cloud resources. You can write JAX or PyTorch/XLA code and test it on CPU or GPU locally, then run it on TPU.

## Pricing
Checked 2026-12-08 · pricing page: https://cloud.google.com/tpu/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| chip-hour, TPU v5e, on demand, us-central1 (Iowa) / us-east5 (Columbus) | accelerator rental (any workload on the chip) | $1.20 per chip-hour | hourly, "based on actual usage" | VERIFIED | https://cloud.google.com/tpu/pricing (2026-12-08): "TPU v5e us-central1 Iowa $1.20" |
| chip-hour, Trillium (v6e), on demand, us-east1 (South Carolina) / us-east5 (Ohio) | same | $2.70 per chip-hour | hourly | VERIFIED | same page: "Trillium us-east1 South Carolina $2.70" |
| chip-hour, TPU v5p, on demand, us-east5 (Columbus) / us-east1 | same | $4.20 per chip-hour | hourly | VERIFIED | same page: "TPU v5p us-east5 Columbus $4.20" |
| chip-hour, Ironwood, on demand, us-central1 (Iowa) | same | $12.00 per chip-hour | hourly | VERIFIED | same page: "Ironwood us-central1 Iowa $12.00" |

Prices are per chip, not per VM: "Prices displayed here are per chip-hour in USD." Billing in the console is per VM-hour ("a single Cloud TPU v4 host, which includes four TPU v4 chips and one VM, is displayed as $12.88 per hour"). Smallest slice that contains each chip = one chip-hour at the rates above for the generations listed; the pricing page does not list a minimum slice size (slice topologies are on the docs pages, not read for prices). Older v4/v3/v2 are on the page but not covered by this wiki page.
**Modifiers:** per chip-hour, same page, 2026-12-08, VERIFIED:
| version / region | on demand | DWS Flex-start | DWS Calendar Mode | 1-year commitment | 3-year commitment |
|---|---|---|---|---|---|
| v5e us-central1 | $1.20 | $0.60 / 1 hour | $0.84 / 1 hour | $0.84 | $0.54 |
| Trillium us-east1 / us-east5 | $2.70 | $1.35 / 1 hour | $1.89 / 1 hour | $1.89 | $1.22 |
| v5p us-east5 / us-east1 | $4.20 | $2.10 / 1 hour | $2.94 / 1 hour | $2.94 | $1.89 |
| Ironwood us-central1 | $12.00 | $6.00 / 1 hour | $8.40 / 1 hour | $8.40 | $5.40 |
Region: prices vary, e.g. Ironwood europe-west2 London $13.20; Trillium Tokyo $3.24; v5e Dallas $1.416. Spot/Preemptible: "Hourly, based on actual usage"; "Spot prices are dynamic and can change up to once every 30 days" - no Spot number is printed on the page (UNVERIFIED rate). Commitment billing: "Monthly, based on reserved quota"; 1Y CUD suited to "32-512 cores", 3Y CUD to "512+ cores".
**Free tier and credits:** none stated on the pricing page (general Google Cloud new-customer credit not read; UNVERIFIED).
**Tier gates:** large capacity needs quota - "Contact our sales team to purchase quota"; "Read the Cloud TPU quota policy page to learn how to request quota". Ironwood access reportedly gated (see Limits).
**Limits that act like prices:** per-region quota per TPU type; commitments are for reserved quota; DWS Flex-start and Calendar Mode are capacity-mode products priced at fixed discounts above.
**Idle / hidden costs:** "Charges for Cloud TPU accrue while a TPU node is in a READY state." A READY TPU VM bills whether or not it runs a job - delete it to stop charges. Commitments bill monthly regardless of use. Disks, networking and GKE/Compute Engine charges are separate (not on this page).
**Price history (last 12 months):** 2025-12-09 -> 2026-12-08 | on-demand and 1Y/3Y CUD rates unchanged for v5e ($1.20/$0.84/$0.54), Trillium ($2.70/$1.89/$1.22), v5p ($4.20/$2.94/$1.89); since then Ironwood rows and DWS Flex-start / Calendar Mode columns were added, and the line "New customers get $300 in free credits" is gone from the page | https://web.archive.org/web/20251209123417/https://cloud.google.com/tpu/pricing (VERIFIED-ARCHIVE, read by lead 2026-12-08).
**Scenarios (CALCULATED, one accelerator for 720 h; S1, S2 = n/a; S4 = S3):** S3 cheapest on-demand = v5e $1.20 x 720 = $864.00; Trillium $2.70 x 720 = $1,944.00; v5p $4.20 x 720 = $3,024.00; Ironwood $12.00 x 720 = $8,640.00. 1-year CUD: v5e $0.84 x 720 = $604.80; Trillium $1.89 x 720 = $1,360.80; v5p $2.94 x 720 = $2,116.80; Ironwood $8.40 x 720 = $6,048.00. Spot: not priced (dynamic).

## Sources
- https://cloud.google.com/tpu/pricing (read 2026-12-08, VERIFIED, pricing table is embedded in page source)
- https://docs.cloud.google.com/tpu/docs/tpu7x (read 2026-12-08, VERIFIED)
- https://cloud.google.com/tpu/docs/v6e (read 2026-12-08, VERIFIED)
- https://cloud.google.com/tpu/docs/v5p (read 2026-12-08, VERIFIED)
- https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads (search snippet, SECONDARY)
- https://www.constellationr.com/index.php/insights/news/google-clouds-ironwood-ready-general-availability (search snippet, SECONDARY)
- https://web.archive.org/web/20251209123417/https://cloud.google.com/tpu/pricing (read 2026-12-08, VERIFIED-ARCHIVE, price history)
