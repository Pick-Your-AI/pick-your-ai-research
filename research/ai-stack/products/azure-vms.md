---
title: Azure Virtual Machines (GPU sizes)
layer: L14
also_layers: []
role: compute
operated_by: provider-managed
license: proprietary
maturity: GA (GPU-accelerated size families listed on Microsoft Learn, accessed 2026-12-08)
vendor: Microsoft
---
# Azure Virtual Machines (GPU sizes)
Azure Virtual Machines is Microsoft's VM service; this page covers its GPU-accelerated size families (NC, ND, NG, NV). Microsoft operates the data centers and hypervisor; customers rent VMs and run their own driver, runtime and serving stack. It is NOT a managed ML service (Azure Machine Learning or Foundry are separate products), and a size name is not a GPU: the chips are at [L16](../layers/l16-silicon-hardware.md), for example [H100](nvidia-h100.md), [Blackwell](nvidia-blackwell.md) and AMD [Instinct](amd-instinct.md).

## Where it sits
- Layer: [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md)
- Runs on: [L16 silicon](../layers/l16-silicon-hardware.md) below
- Hosts: [Kubernetes](kubernetes.md) nodes, [Docker](docker.md) hosts
- Alternatives (same layer): [Amazon EC2](aws-ec2.md), [Google Compute Engine](google-compute-engine.md), [CoreWeave](coreweave.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| ND family (large-memory compute) | Series listed: ND GB300-v6, ND GB200-v6, ND_MI300X_v5, ND-H200-v5, ND-H100-v5, NDm_A100_v4, ND_A100_v4 | VERIFIED | https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/overview (2026-12-08) |
| ND GB200-v6 | Two NVIDIA Grace CPUs and four NVIDIA Blackwell GPUs per VM, GPUs linked by fifth-generation NVLink; described as aimed at deep-learning training and generative AI | VERIFIED (vendor doc) | https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/nd-gb200-v6-series (2026-12-08) |
| AMD option | ND_MI300X_v5 series is in the ND family list (AMD Instinct MI300X, by series name) | VERIFIED (name) | overview page (2026-12-08) |
| NC family | NC_RTXPRO6000BSE_v6, NCads_H100_v5, NCCads_H100_v5, NCv3, NCasT4_v3, NC_A100_v4 | VERIFIED | overview page (2026-12-08) |
| NV / NG families | NV (VDI, single-precision compute, rendering) includes NVadsA10_v5 and NVads V710 v5; NG = NGads V620 for VDI and cloud gaming | VERIFIED | overview page (2026-12-08) |
| Fractional GPUs | Overview says GPU sizes are available with single, multiple or fractional GPUs | VERIFIED | overview page (2026-12-08) |
| Cluster networking | InfiniBand on ND sizes not confirmed in the pages read | UNVERIFIED | https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/nd-family (not read) |
| Billing unit, hypervisor | Not read | UNVERIFIED | https://azure.microsoft.com/pricing/ (not fetched) |

## Limits and gotchas
- The ND-H100-v5 page was fetched but its extracted text was not parsed for details; GPU counts and interconnect per size are unknown here.
- Series names include the GPU model (H100, H200, MI300X, GB200), but memory, GPU count and networking vary per size; read the series page.
- Some NV sizes are end-of-life per the overview's link to an end-of-life list.
- No prices, quotas or regional availability recorded.
- Hyper-V is Azure's hypervisor in general, but I did not read a page confirming it for these sizes, so it is not claimed.

## Run it locally?
No. Provider-managed cloud service.

## Pricing
Checked 2026-12-08 · pricing page: https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/ (script-rendered; rates below come from Microsoft's public Azure Retail Prices API https://prices.azure.com/api/retail/prices, filter armRegionName eq 'eastus' and serviceName eq 'Virtual Machines', Linux (non-Windows) rows). Region East US, USD retail list price. In the API, "Reservation" rows carry the whole-term price (unit "1 Hour" is the API's label), which I divide by term hours (CALCULATED).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Standard_ND96isr_H100_v5 (8 x H100, InfiniBand) consumption | VM-hours of an 8-GPU H100 machine | `$98.32 / VM-hour` = `$12.29 / GPU-hour` (CALCULATED 98.32 / 8); API effective start 2023-12-01 | not confirmed on pages read | VERIFIED | Azure Retail Prices API (2026-12-08) |
| Standard_ND96is_H100_v5 / ND96is_flex_H100_v5 / ND96is_noIB_H100_v5 (8 x H100 without the "r" InfiniBand suffix) | VM-hours | `$88.488 / VM-hour` each | not confirmed | VERIFIED | same API (2026-12-08) |
| ND96isr_H100_v5 Spot | VM-hours of evictable capacity | `$18.169536 / VM-hour` (effective 2026-01-01); ND96is_H100_v5 / flex / noIB Spot `$16.352582`; ND96isr Low Priority `$19.664` | not confirmed | VERIFIED | same API (2026-12-08) |
| ND96isr_H100_v5 Reservation | VM-hours committed for 1, 3 or 5 years | 1-yr `$551,221`; 3-yr `$1,134,310`; 5-yr `$1,722,566` for the term = `$62.92` / `$43.16` / `$39.33` per VM-hour (CALCULATED 551,221 / 8,760; 1,134,310 / 26,280; 1,722,566 / 43,800) | whole term billed (payment mode not read) | VERIFIED (term prices); CALCULATED (hourly) | same API (2026-12-08) |
| Standard_NC40ads_H100_v5 (1 x H100 NVL, 40 vCPU) consumption | VM-hours of a single-H100 machine | `$6.98 / VM-hour` (effective 2024-03-01) | not confirmed | VERIFIED | same API (2026-12-08) |
| NC40ads_H100_v5 Spot / Low Priority | VM-hours | Spot `$1.56003 / hour` (effective 2026-12-01); Low Priority `$1.396` | not confirmed | VERIFIED | same API (2026-12-08) |
| NC40ads_H100_v5 Reservation | VM-hours committed | 1-yr `$45,859`; 3-yr `$100,889` = `$5.235` / `$3.839` per hour (CALCULATED 45,859 / 8,760; 100,889 / 26,280) | whole term | VERIFIED; CALCULATED | same API (2026-12-08) |
| Standard_ND128isr_NDR_GB200_v6 (4 x GB200) | VM-hours | `$108.16 / VM-hour`; Spot `$108.16`; 1-yr `$606,388`; 3-yr `$1,250,676` | not confirmed | VERIFIED | same API (2026-12-08) |
| ND H200 v5 and B200 sizes | VM-hours | no row returned by my filter for H200 / B200 in East US (filter looked for "H200" and "B200" in armSkuName) | n/a | UNVERIFIED | API (2026-12-08) |
| Standard_NC24ads_A100_v4 (1 x A100 80GB) | VM-hours | `$3.673 / hour`; Spot `$0.67877` (effective 2026-07-01); 1-yr `$21,033`; 3-yr `$35,821` | not confirmed | VERIFIED | same API (2026-12-08) |
| Standard_NV36ads_A10_v5 / NC4as_T4_v3 | VM-hours of small-GPU machines | A10 (NV36ads, 1 GPU) `$3.20`; T4 (NC4as_T4_v3) `$0.526` per hour | not confirmed | VERIFIED | same API (2026-12-08) |
| Premium SSD managed disk P10 (128 GiB) | provisioned disk-months | `$19.71 / month` (LRS) | monthly | VERIFIED | API, serviceName Storage, skuName "P10 LRS" (2026-12-08) |
| Internet egress | GB leaving Azure | quote: "first 100 GB/month of egressed data for free to all customers in all Azure regions"; above that, Retail Prices API (eastus, "Standard Data Transfer Out"): Microsoft-network routing `$0.087 / GB` from 100 GB, `$0.083` from 10,335 GB, `$0.07` from 51,295 GB, `$0.05` from 153,695 GB; "Routing Preference: Internet" `$0.08 / GB` from 100 GB, `$0.065`, `$0.06`, `$0.04` (lead review) | per GB, tiered per month | VERIFIED | https://azure.microsoft.com/en-us/pricing/details/bandwidth/ ; https://prices.azure.com/api/retail/prices?$filter=serviceName%20eq%20'Bandwidth' (2026-12-08) |

**Modifiers:** Spot `$1.56003` vs on-demand `$6.98` for NC40ads_H100_v5 is 22.4% of list (CALCULATED 1.56003 / 6.98); ND96isr_H100_v5 spot is 18.5% of list (18.169536 / 98.32). Reservation 1-yr is 25.0% below on-demand for NC40ads (CALCULATED 1 - 5.235 / 6.98) and 36.0% below for ND96isr (1 - 62.92 / 98.32). Savings plan and Windows/licence surcharges not read. Several H100 sizes exist at different prices (ND96isr `$98.32` vs ND96is `$88.488`).
**Free tier and credits:** first 100 GB/month internet egress free (quote above). No free GPU VMs found.
**Tier gates:** none by plan found. The "isr" ND H100 variant (InfiniBand) is priced above the non-InfiniBand variants (`$98.32` vs `$88.488`).
**Limits that act like prices:** per-region family vCPU quotas gate GPU VMs (NC and ND families have their own quota that starts at zero for most subscriptions) - UNVERIFIED, quota page not read. Spot VMs can be evicted; eviction notice not read.
**Idle / hidden costs:** page FAQ quote: "If the status says 'Stopped (Deallocated),' you're not being billed. If it says 'Stopped Allocated,' you're still being billed for allocated virtual cores"; managed disks (P10 `$19.71 / month`) keep billing while the VM is deallocated; public IP and egress above 100 GB are extra (rates not retrieved). Per-second vs per-minute billing for GPU sizes: not confirmed on the pages read (UNVERIFIED).
**Price history (last 12 months):** the Retail Prices API shows `effectiveStartDate` per row: on-demand ND96isr_H100_v5 2023-12-01 and NC40ads_H100_v5 2024-03-01 (so unchanged within the last 12 months, VERIFIED from the API fields); Spot rows dated 2026-01-01 (ND H100), 2026-07-01 (A100 v4), 2026-12-01 (NC40ads_H100_v5, NC4as_T4_v3), i.e. the spot prices were re-set on those dates; earlier values not retrieved. Wayback not checked (page script-rendered).

**Scenarios (H100-class, East US, CALCULATED; S2 = n/a):**
- S1 (10 min, 1 x H100, NC40ads_H100_v5): `$6.98 x 600 / 3600 = $1.1633`. On ND96isr_H100_v5 (8 GPUs billed): `$98.32 x 600 / 3600 = $16.387`.
- S3 (720 h, NC40ads_H100_v5): on-demand `6.98 x 720 = $5,025.60`; spot `1.56003 x 720 = $1,123.22`; 1-yr reservation `45,859 x 720 / 8,760 = $3,769.23`; 3-yr `100,889 x 720 / 26,280 = $2,764.09`.
- S4: `5,025.60 + 19.71 (one P10 128 GiB disk covers 100 GB) + 0 (100 GB egress inside the 100 GB free allowance) = $5,045.31`; if the free allowance is already used, egress adds 100 x $0.087 = $8.70 (CALCULATED) -> $5,054.01.

## Sources
1. https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/overview (accessed 2026-12-08)
4. https://prices.azure.com/api/retail/prices (Azure Retail Prices API, vendor, queried 2026-12-08, VERIFIED); https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/ and https://azure.microsoft.com/en-us/pricing/details/bandwidth/ (read 2026-12-08)
2. https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/nd-gb200-v6-series (accessed 2026-12-08)
3. https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/ndh100v5-series (fetched; not parsed, 2026-12-08)
