---
title: Google Compute Engine (GPU machines)
layer: L14
also_layers: []
role: compute
operated_by: provider-managed
license: proprietary
maturity: GA (accelerator-optimized machine page lists A2 through A5X series, accessed 2026-12-08)
vendor: Google
---
# Google Compute Engine (GPU machines)
Google Compute Engine (GCE) is Google Cloud's virtual machine service; this page covers its accelerator-optimized machine families that carry NVIDIA GPUs. Google runs the data centers, networking and capacity; customers rent VMs and install the driver and serving stack (or use Google images). It is NOT a managed ML platform (Vertex AI is separate and not covered), and it is NOT where Google's TPUs live: TPUs are sold as Cloud TPU, a separate product (this split is from the research plan; the Cloud TPU docs were not fetched, so see [Google TPU](google-tpu.md)).

## Where it sits
- Layer: [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md)
- Runs on: [L16 silicon](../layers/l16-silicon-hardware.md) listed below
- Hosts: [Kubernetes](kubernetes.md) nodes (GKE), [Docker](docker.md) hosts; [gVisor](gvisor.md) is used by Google's Cloud Run and GKE sandbox pods
- Alternatives (same layer): [Amazon EC2](aws-ec2.md), [Azure VMs](azure-vms.md), [CoreWeave](coreweave.md), [Lambda](lambda-cloud.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Blackwell machines | A4X = NVIDIA GB200 (4 GPUs per VM, NVL72 domain, 186 GB HBM3e per GPU); A4X Max = GB300 (Blackwell Ultra, 279 GB HBM3e); A4 = B200 (8 GPUs, 180 GB HBM3e) | VERIFIED | https://cloud.google.com/compute/docs/accelerator-optimized-machines (2026-12-08) |
| Rubin machines | A5X instances carry NVIDIA Vera Rubin superchips, Rubin GPUs with 288 GB HBM4 each; RoCE networking via Google's Virgo network, up to 80,000 Vera Rubin GPUs per site (as documented) | VERIFIED | same page (2026-12-08) |
| Hopper / Ampere machines | A3 Ultra = H200 (141 GB); A3 Mega/High/Edge = H100 80 GB; A2 Ultra = A100 80 GB; A2 Standard = A100 40 GB | VERIFIED | same page (2026-12-08) |
| Smaller GPUs | G4 = RTX PRO 6000 (Blackwell, 96 GB GDDR7, fractional 1/8 to 8 GPUs); G2 = L4 (24 GB) | VERIFIED | same page (2026-12-08) |
| GPU interconnect | NVLink full mesh on A2/A3/A4/A4X; PCIe on G2 and G4; per-VM network 100 Gbps (A2) up to 3,600 Gbps (A3 Ultra, A4) in the table | VERIFIED | same page (2026-12-08) |
| Titanium NICs | A5X VMs have two 400 Gbps Titanium NICs (IDPF interface) for storage and management traffic | VERIFIED | same page (2026-12-08) |
| Provisioning options | Documentation navigation lists Flex-start VMs and future reservations as alternative provisioning models | VERIFIED (existence) | same page navigation (2026-12-08) |
| Billing unit | VMs are billed for a 1-minute minimum, then per second; hypervisor not read | VERIFIED (billing) | https://cloud.google.com/compute/vm-instance-pricing (2026-12-08) |

## Limits and gotchas
- GPU machine types are per-series; the table shows GPU counts per VM that differ by series (for example 16 GPUs only on A2 Standard).
- TPUs are not Compute Engine machine types in this documentation; use Cloud TPU.
- The page appears to include products newer than its general-availability status; check each series' status on Google's page before planning.
- Billing unit, isolation technology (hypervisor) and prices were not verified; none are stated here.

## Run it locally?
No. Provider-managed cloud service.

## Pricing
Checked 2026-12-08 · pricing page: https://cloud.google.com/compute/gpus-pricing (and https://cloud.google.com/compute/vm-instance-pricing). Google's own pages load their rate tables by script, so the HTML fetched today contained no GPU rates; all machine rates below come from a third-party mirror of Google's SKU list (https://gcloud-compute.com, "Last Update: Sun Dec 6 02:50:49 2026 (GMT)", data stated as "not guaranteed") and are therefore SECONDARY. Region: us-central1 (Iowa) is quoted because H100 machines are listed there; us-east4 (N. Virginia) differs by under 0.1% for a3-highgpu. USD, Linux, no Windows/RHEL licence.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| a3-highgpu-1g on-demand (1 x H100 80GB) | VM-hours of a single-H100 machine | `$11.0612 / VM-hour` (us-central1); us-east4 `$11.0695` | "1 minute, instances are charged in 1 second increments" (billing minimum of 1 minute) | SECONDARY (rate); VERIFIED (billing quote) | https://gcloud-compute.com/a3-highgpu-1g.html ; https://cloud.google.com/compute/vm-instance-pricing (2026-12-08) |
| a3-highgpu-8g on-demand (8 x H100, 208 vCPU, 1872 GB, 6000 GB local SSD) | VM-hours of an 8-GPU machine | `$88.49 / VM-hour` (us-central1) = `$11.0613 / GPU-hour` (CALCULATED 88.49 / 8) | per second after 1 minute | SECONDARY | https://gcloud-compute.com/a3-highgpu-8g.html (2026-12-08) |
| a3-highgpu spot (Spot VM) | VM-hours of preemptible capacity | `$6.5876` (1g) / `$52.7005` (8g) per VM-hour, us-central1; mirror lists spot prices for 8g across regions from `$9.1376` (europe-north1) to `$67.4966` (europe-west4), so spot varies widely by region | per second after 1 minute | SECONDARY | same pages (2026-12-08) |
| a3-highgpu committed use (CUD) | VM-hours billed whether used or not, for 1 or 3 years | 1-yr `$5,601.26 / month` and 3-yr `$3,546.37 / month` for a3-highgpu-1g (us-central1); 8g `$44,810.08` and `$28,371` per month. The mirror's monthly figures are on a 730-hour month (64,597.70 / 88.49 = 730, CALCULATED) | monthly, 1 or 3 year term | SECONDARY | same pages (2026-12-08) |
| a2-highgpu-1g (1 x A100 40GB) | VM-hours | `$3.6734` on-demand; spot `$2.204`; 1-yr CUD `$1,689.37 / month`; 3-yr `$938.57 / month` (us-central1 and us-east1) | per second after 1 minute | SECONDARY | https://gcloud-compute.com/a2-highgpu-1g.html (2026-12-08) |
| g2-standard-4 (1 x L4) | VM-hours of a small-GPU machine | `$0.7068 / hour` (us-central1, us-east1); us-east4 `$0.7045`; spot `$0.423`; 1-yr CUD `$325.07 / month`; 3-yr `$232.19 / month` | per second after 1 minute | SECONDARY | https://gcloud-compute.com/g2-standard-4.html (2026-12-08) |
| a3-ultragpu-8g (H200) and a4-highgpu-8g (B200) | VM-hours | no us-central1 / us-east1 / us-east4 row found in the mirror pages fetched; rates not obtained | n/a | UNVERIFIED | https://gcloud-compute.com/a3-ultragpu-8g.html , https://gcloud-compute.com/a4-highgpu-8g.html (2026-12-08) |
| pd-balanced persistent disk | provisioned GB-months, billed while the disk exists (also when the VM is stopped) | `$0.10 / GB-month` (us-central1) | per GB-month | SECONDARY | https://gcloud-compute.com/pd-balanced.html (2026-12-08) |
| Egress to internet | GB leaving Google Cloud | the Premium-tier internet egress rates are script-rendered on https://cloud.google.com/vpc/network-pricing and were not retrievable | per GiB | UNVERIFIED | (2026-12-08) |

**Modifiers:** Spot VM (above; 8g us-central1 `$52.7005` is 59.6% of on-demand, CALCULATED 52.7005 / 88.49); CUD 1-year is 30.6% below on-demand and 3-year 56.1% below (CALCULATED 1 - 5,601.26 / 8,074.71 and 1 - 3,546.37 / 8,074.71, with 8,074.71 = the mirror's "Costs per month" for a3-highgpu-1g); the mirror marks Sustained Use Discount as not applicable to a3-highgpu. Flex-start VMs and future reservations are listed as provisioning options in the docs navigation (existing Capabilities row); their rates were not read.
**Free tier and credits:** none found for GPU machines on the pages read. Google Cloud's general free-trial credit not read.
**Tier gates:** none by plan. a3-highgpu-8g is the only A3 High size shown for multi-GPU; the 1g shape exists.
**Limits that act like prices:** GPU quotas per region (a project starts with a GPU quota that must be raised by request) - not read, UNVERIFIED. Spot VMs can be preempted; notice length not read. The mirror lists a3-highgpu-8g in 19 regions only.
**Idle / hidden costs:** a3-highgpu-8g bundles 6000 GB local SSD in the machine price (mirror: "Bundled with 6000 GB"); persistent disks keep billing while the VM is stopped; CUD charges accrue whether or not the VM runs; external IPv4 address and egress fees not retrieved (UNVERIFIED).
**Price history (last 12 months):** not checked (the pricing pages show no rates in static HTML, so Wayback digests would not reflect price changes).

**Scenarios (H100-class, CALCULATED; S2 = n/a):**
- S1 (10 min, 1 x H100, a3-highgpu-1g): `$11.0612 x 600 / 3600 = $1.8435` (600 s exceeds the 1-minute minimum). On a3-highgpu-8g all 8 GPUs are billed: `$88.49 x 600 / 3600 = $14.748`.
- S3 (720 h): on-demand `11.0612 x 720 = $7,964.06`; spot `6.5876 x 720 = $4,743.07`; 1-yr CUD `$5,601.26` (one monthly charge); 3-yr CUD `$3,546.37` (one monthly charge). All SECONDARY inputs.
- S4 (S3 on-demand + 100 GB pd-balanced + 100 GB egress): `7,964.06 + 100 x 0.10 = $7,974.06` before egress; the egress rate was not retrieved, so the total is incomplete (add 100 GB x the internet egress rate).

## Sources
1. https://cloud.google.com/compute/docs/accelerator-optimized-machines (accessed 2026-12-08)
3. https://cloud.google.com/compute/vm-instance-pricing (read 2026-12-08, VERIFIED billing quote); https://cloud.google.com/compute/gpus-pricing , https://cloud.google.com/compute/disks-image-pricing , https://cloud.google.com/vpc/network-pricing (loaded 2026-12-08, rates not in static HTML); https://gcloud-compute.com/a3-highgpu-8g.html , /a3-highgpu-1g.html , /a2-highgpu-1g.html , /g2-standard-4.html , /pd-balanced.html (read 2026-12-08, SECONDARY)
2. https://cloud.google.com/compute/docs/gpus (starting URL; not fetched)
