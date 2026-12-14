---
title: Amazon EC2 (GPU and accelerator instances)
layer: L14
also_layers: []
role: compute
operated_by: provider-managed
license: proprietary
maturity: GA (accelerated instance families listed in the EC2 instance-types guide, accessed 2026-12-08)
vendor: AWS
---
# Amazon EC2 (GPU and accelerator instances)
Amazon EC2 is AWS's virtual machine service; this page covers only its accelerated-computing families (NVIDIA GPU instances and AWS's own Trainium and Inferentia chips). AWS operates the hardware, the Nitro virtualization layer and the capacity; customers rent instances and install their own driver, runtime and serving stack on them. It is NOT a managed ML platform (that would be a separate service such as SageMaker, not covered), and a GPU instance family is not a GPU: the GPUs themselves are products at [L16](../layers/l16-silicon-hardware.md) ([H100](nvidia-h100.md), [Blackwell](nvidia-blackwell.md), [Trainium](aws-trainium.md)).

## Where it sits
- Layer: [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md)
- Runs on: [L16 silicon](../layers/l16-silicon-hardware.md) listed below
- Deploys to / hosts: [Kubernetes](kubernetes.md) nodes, [Docker](docker.md) hosts, [Firecracker](firecracker.md) (AWS-built)
- Alternatives (same layer): [Google Compute Engine](google-compute-engine.md), [Azure VMs](azure-vms.md), [CoreWeave](coreweave.md), [Lambda](lambda-cloud.md), [RunPod](runpod.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Hopper / Ampere instances | P4d, P4de = A100; P5 (p5.4xlarge, p5.48xlarge) = H100; P5e, P5en = H200 | VERIFIED | https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html (2026-12-08) |
| Blackwell instances | P6-B200 = B200; P6-B300 = B300; P6e-GB200 (p6e-gb200.36xlarge) lists B200 GPUs and a Grace CPU | VERIFIED | same page (2026-12-08) |
| Rubin instances listed | P7-Rubin, P7-VeraRubin, P7n-VeraRubin families appear with Rubin GPUs and NVIDIA Vera CPUs; availability and status not checked | VERIFIED (listed) | same page (2026-12-08) |
| Smaller GPU families | G4dn = T4; G5 = A10G; G5g = T4g (Arm); G6 = L4; G6e = L40S; G6f/Gr6 = L4 variants; G7/G7e = RTX PRO 4500 / RTX PRO Server 6000 (mapping by table order) | VERIFIED | same page (2026-12-08) |
| AWS accelerators | Inf1 = Inferentia; Inf2 = Inferentia2; Trn1/Trn1n = Trainium; Trn2/Trn2u = Trainium2; Trn3 family listed (chip not captured). DL1 = Habana Gaudi HL-205; DL2q = Qualcomm AI100 | VERIFIED | same page (2026-12-08) |
| Isolation / hypervisor | Instance table labels each family with a Nitro generation (v2 to v7); Nitro hypervisor internals not read in this pass | VERIFIED (labels only) | same page (2026-12-08) |
| Capacity Blocks for ML | Reserve GPU instances for a future start date; originally up to 8 weeks ahead, 1-14 days, 1-64 instances; later update says durations up to 6 months and extendable; price charged up front; EFA networking in UltraClusters | SECONDARY | https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-blocks.html (search result, 2026-12-08) |
| Billing unit | On-Demand: "Each partial instance-hour consumed will be billed per-second for Linux, Windows ... RHEL, and Ubuntu Pro instances" (other OSes differ); Capacity Block total is charged up front | VERIFIED | https://aws.amazon.com/ec2/pricing/on-demand/ (2026-12-08) |

## Limits and gotchas
- Family-to-GPU mapping above comes from reading the instance list's accelerator column in table order; confirm per type before relying on it.
- TPU is not here: Google's TPUs are reachable via [Google Cloud](google-compute-engine.md) (Cloud TPU), not EC2.
- Capacity Blocks support default tenancy only and terminate running instances at block end (search summary).
- Instances are virtual machines; you manage the NVIDIA driver ([NVIDIA GPU driver](nvidia-gpu-driver.md)) unless using an AWS Deep Learning AMI (not checked).
- Prices and regional availability: not recorded; check the provider's pricing page.

## Run it locally?
No. Provider-managed cloud service; you rent instances in AWS regions.

## Pricing
Checked 2026-12-08 · pricing page: https://aws.amazon.com/ec2/pricing/on-demand/ (rates below read from the page's own data feed https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia)/Linux/index.json, published 2026-12-08T18:54:05Z). Region US East (N. Virginia) us-east-1, Linux, shared tenancy, USD list price. The page itself renders rates by script; the feed is the same vendor source.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| p5.48xlarge on-demand (8 x H100, 192 vCPU, 2048 GiB) | instance-hours of an 8-GPU H100 machine | `$55.04 / instance-hour` (= `$6.88 / GPU-hour`, CALCULATED 55.04 / 8) | "pay for compute capacity by the hour or second (minimum of 60 seconds)" | VERIFIED | on-demand page + price feed (2026-12-08) |
| p5.4xlarge on-demand (1 x H100, 16 vCPU, 256 GiB) | instance-hours of a single-H100 machine | `$6.88 / instance-hour` | per second, 60 s minimum | VERIFIED | price feed (2026-12-08) |
| p5en.48xlarge (H200) | instance-hours | `$63.296 / instance-hour` | per second, 60 s minimum | VERIFIED | price feed (2026-12-08) |
| p5e.48xlarge (H200) | instance-hours | not in the us-east-1 feed (no row returned) | n/a | VERIFIED (absent) | price feed (2026-12-08) |
| p6-b200.48xlarge (8 x B200) | instance-hours | `$113.9328 / instance-hour` | per second, 60 s minimum | VERIFIED | price feed (2026-12-08) |
| p6-b300.48xlarge (8 x B300) | instance-hours | `$142.416 / instance-hour` | per second, 60 s minimum | VERIFIED | price feed (2026-12-08) |
| p4d.24xlarge (8 x A100) / p4de.24xlarge | instance-hours | `$21.957642` / `$27.44705` per instance-hour | per second, 60 s minimum | VERIFIED | price feed (2026-12-08) |
| g6.xlarge (L4) / g6e.xlarge (L40S) / g5.xlarge (A10G) / g4dn.xlarge (T4) | instance-hours of small-GPU machines | `$0.8048` / `$1.861` / `$1.006` / `$0.526` per instance-hour | per second, 60 s minimum | VERIFIED | price feed (2026-12-08) |
| Spot, p5.48xlarge Linux | instance-hours of spare capacity | `$20.0015 / instance-hour`; p5.4xlarge `$4.6722`; p5en.48xlarge `$37.3075`; p6-b200.48xlarge `$75.0498`; p4d.24xlarge `$15.6479` | per second; price moves with supply | VERIFIED (snapshot of a moving price) | https://website.spot.ec2.aws.a2z.com/spot.json (2026-12-08) |
| EC2 Capacity Blocks, p5.48xlarge | reserved future H100 machine-hours (price per instance-hour, paid up front) | `$47.757 / instance-hour` ("$5.970 USD" per accelerator); p6-b200.48xlarge page lists `$113.666`; p6-b300.48xlarge `$129.168` (per-region rows not cleanly separated; N. Virginia row for B200/B300 not confirmed) | page column: "Effective Hourly Rate PER INSTANCE (PER ACCELERATOR)" | VERIFIED (p5); UNVERIFIED region mapping (B200/B300) | https://aws.amazon.com/ec2/capacityblocks/pricing/ (2026-12-08) |
| Compute Savings Plan, p5.48xlarge | committed $/hour for 1 or 3 years | 1-yr No Upfront `$43.344`; 1-yr Partial Upfront `$41.28`; 1-yr All Upfront `$40.4544`; 3-yr Partial Upfront `$37.4272` per instance-hour (3-yr No/All Upfront not read) | hourly commitment | VERIFIED | AWS Savings Plan price file https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261207194213/us-east-1/index.json (2026-12-08) |
| EBS gp3 volume | provisioned GB-months while the volume exists (also when the instance is stopped) | `$0.08 / GB-month`; extra IOPS `$0.005 / provisioned IOPS-month` above 3,000 | per second, prorated | VERIFIED | https://aws.amazon.com/ebs/pricing/ (2026-12-08) |
| Public IPv4 address | address-hours | `$0.005 / hour` (= `$3.60 / 720 h`, CALCULATED) | "calculated in one-second increments, with a minimum of 60 seconds"; same price in use or idle | VERIFIED | https://aws.amazon.com/vpc/pricing/ (2026-12-08) |
| Data transfer out to internet | GB leaving AWS | first 100 GB/month free (all services and regions combined); then `$0.09 / GB` up to 10 TB, next 40 TB `$0.085`, next 100 TB `$0.07`, over 150 TB `$0.05` | per GB | VERIFIED | on-demand page quote: "AWS customers receive 100GB of data transfer out to the internet free each month, aggregated across all AWS Services and Regions"; rates from https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/datatransfer/USD/current/datatransfer.json (2026-12-08) |
| Data transfer us-east-1 to us-east-2 | cross-region GB | `$0.01 / GB` | per GB | VERIFIED | same feed (2026-12-08) |

**Modifiers:** spot (above; p5.48xlarge `$20.0015` is 36% of on-demand, CALCULATED 20.0015 / 55.04 = 0.363); Compute Savings Plan 1-yr No Upfront is 21% below on-demand (CALCULATED 1 - 43.344 / 55.04 = 0.2125); Capacity Blocks `$47.757` vs on-demand `$55.04` is 13% lower (CALCULATED 1 - 47.757 / 55.04 = 0.132); Windows and other OS rates differ (not read; the page lists "$0.096 per vCPU-Hour for Windows and Windows with SQL Web"). Regions differ; this page uses us-east-1.
**Free tier and credits:** no free GPU instances found on the pages read. 100 GB/month internet egress free (above). Credits for new accounts: not read.
**Tier gates:** none by plan; capacity is the gate (Capacity Blocks are the way to reserve GPU capacity: "Capacity Blocks support default tenancy only", from the existing Capabilities row, SECONDARY).
**Limits that act like prices:** GPU vCPU quotas ("Running On-Demand P instances" vCPU quota) and spot quotas exist but their default values were not read: UNVERIFIED. p5.48xlarge is only sold as an 8-GPU machine; p5.4xlarge gives 1 GPU. Capacity Block maximum duration: existing page says up to 6 months and extendable (SECONDARY, not re-verified). Spot instances can be interrupted; the interruption notice length was not read (UNVERIFIED).
**Idle / hidden costs:** a stopped instance stops instance-hour billing but EBS volumes keep billing (`$0.08 / GB-month` gp3, VERIFIED above); every public IPv4 address bills `$0.005 / hour` even when idle (VERIFIED quote above); EBS snapshots standard `$0.05 / GB-month` (quoted from the EBS page example); Capacity Block total is charged up front (existing row).
**Price history (last 12 months):** Capacity Block p5.48xlarge: 2025-12-24 snapshot shows `$31.464 USD ($3.933 USD)` per instance (per GPU) | today `$47.757 ($5.970)`, i.e. +51.8% (CALCULATED 47.757 / 31.464 - 1); change date between 2025-12-24 and 2026-12-08 not pinned (2026-06-11 snapshot rows not parsed for p5) | snapshots http://web.archive.org/web/20251224105824/https://aws.amazon.com/ec2/capacityblocks/pricing/ and http://web.archive.org/web/20260611145518/https://aws.amazon.com/ec2/capacityblocks/pricing/ . Steps pinned in lead review (VERIFIED-ARCHIVE, US East (N. Virginia) row "8 x H100"): 2025-12-24 `$31.464 USD ($3.933 USD)` | 2026-03-08 (https://web.archive.org/web/20260308000000/https://aws.amazon.com/ec2/capacityblocks/pricing/) `$31.464 USD ($3.933 USD)` | 2026-06-11 `$34.608 USD ($4.326 USD)` (+10.0%) | 2026-09-11 (https://web.archive.org/web/20260911174601/https://aws.amazon.com/ec2/capacityblocks/pricing/) `$41.528 USD ($5.191 USD)` (+20.0%) | 2026-12-08 live `$47.757 USD ($5.970 USD)` (+15.0%). Note the page's worked example still uses the old `$31.464` rate. On-demand p5.48xlarge history: not determinable from Wayback (the raw snapshots of https://aws.amazon.com/ec2/pricing/on-demand/ dated 2025-12-08, 2026-03-09 and 2026-06-08 contain no instance-price table - the rates are loaded from a separate data file - and no "p5" string; the only dollar figures in them, the burstable "CPU Credits" lines "$0.04 per vCPU-Hour" and "$0.05 per vCPU-Hour for Linux, RHEL and SLES, and $0.096 per vCPU-Hour for Windows", are identical in all three; no snapshot exists near 2026-09-08). Snapshots: http://web.archive.org/web/20251208185800/https://aws.amazon.com/ec2/pricing/on-demand/ , http://web.archive.org/web/20260309021424/https://aws.amazon.com/ec2/pricing/on-demand/ , http://web.archive.org/web/20260608234457/https://aws.amazon.com/ec2/pricing/on-demand/

**Scenarios (H100-class, CALCULATED; model-token scenarios S2 = n/a):**
- S1 (10 min of 1 H100): p5.4xlarge `$6.88/h x 600/3600 h = $1.1467`; on p5.48xlarge (8 GPUs, all billed) `$55.04 x 600/3600 = $9.173` (per GPU `$1.147`). 600 s is above the 60 s minimum.
- S3 (1 H100 for 720 h, p5.4xlarge): on-demand `6.88 x 720 = $4,953.60`; spot `4.6722 x 720 = $3,363.98`; 1-yr Compute Savings Plan No Upfront (rate of p5.48xlarge / 8, p5.4xlarge plan rate not read) `43.344 / 8 x 720 = $3,900.96`; 3-yr Partial Upfront same method `37.4272 / 8 x 720 = $3,368.45` (upfront share not separated). Capacity Block per GPU `5.970 x 720 = $4,298.40`.
- S4 (S3 on-demand + 100 GB gp3 + 100 GB egress + one public IPv4): `4,953.60 + 100 x 0.08 + 0 (inside the 100 GB free) + 720 x 0.005 = 4,953.60 + 8.00 + 0 + 3.60 = $4,965.20`; if the 100 GB free allowance is already used: `+ 100 x 0.09 = $9.00`, total `$4,974.20`.

## Sources
1. https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html (accessed 2026-12-08)
4. https://aws.amazon.com/ec2/pricing/on-demand/ and its price feed (read 2026-12-08, VERIFIED); https://website.spot.ec2.aws.a2z.com/spot.json (read 2026-12-08, VERIFIED); https://aws.amazon.com/ec2/capacityblocks/pricing/ (read 2026-12-08, VERIFIED); https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json (read 2026-12-08, VERIFIED); https://aws.amazon.com/ebs/pricing/ and https://aws.amazon.com/vpc/pricing/ (read 2026-12-08, VERIFIED); Wayback http://web.archive.org/web/20251224105824/https://aws.amazon.com/ec2/capacityblocks/pricing/ (VERIFIED-ARCHIVE)
2. https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-blocks.html (search result only, 2026-12-08)
3. https://aws.amazon.com/ec2/instance-types/ (starting URL; P5 page fetched empty, 2026-12-08)
5. Wayback snapshots of the on-demand pricing page (accessed 2026-12-08): http://web.archive.org/web/20251208185800/https://aws.amazon.com/ec2/pricing/on-demand/ ; http://web.archive.org/web/20260309021424/https://aws.amazon.com/ec2/pricing/on-demand/ ; http://web.archive.org/web/20260608234457/https://aws.amazon.com/ec2/pricing/on-demand/
