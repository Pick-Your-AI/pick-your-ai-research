---
title: NVIDIA GPU driver
layer: L13
also_layers: []
role: os-infra
operated_by: self-hosted
license: mixed (open kernel modules MIT/GPL dual; user-mode driver and firmware proprietary)
maturity: GA (open kernel modules default since the R560 branch, announced July 2024; source: NVIDIA blog, accessed 2026-12-08)
vendor: NVIDIA
---
# NVIDIA GPU driver
The NVIDIA GPU driver is the software that lets a Linux (or Windows) host talk to an NVIDIA GPU. It has two parts: kernel modules (nvidia.ko and related, which since the R515 branch exist as open source in the `open-gpu-kernel-modules` repository) and a proprietary user-mode part (libcuda, the OpenGL/Vulkan libraries, NVML, and GPU firmware images). You install it on every machine, VM or bare-metal host that has an NVIDIA GPU; cloud GPU images ship with it preinstalled. It is NOT the CUDA toolkit (compilers, libraries, see [CUDA](cuda.md)), and it is NOT the container integration (see [NVIDIA Container Toolkit](nvidia-container-toolkit.md)). Nouveau (the reverse-engineered in-kernel driver) and NOVA (a Rust-based in-kernel successor effort) are separate projects and are mentioned here as plain text only.

## Where it sits
- Layer: [L13 Driver / OS / container](../layers/l13-driver-os-container.md)
- Runs on: [Linux kernel](linux-kernel.md) (also Windows); hardware: [L16 Silicon](../layers/l16-silicon-hardware.md), e.g. [NVIDIA H100](nvidia-h100.md), [NVIDIA Blackwell](nvidia-blackwell.md)
- Serves: [L12 GPU runtime / compiler](../layers/l12-gpu-runtime-compiler.md) ([CUDA](cuda.md)), [NVIDIA Container Toolkit](nvidia-container-toolkit.md)
- Alternatives (same layer, other vendors' GPU drivers): amdgpu/amdkfd in the [Linux kernel](linux-kernel.md) (used by [ROCm](rocm.md)); Nouveau (plain text)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Open kernel modules | Released May 2022 with the R515 driver under dual GPL and MIT licensing; initial release targeted datacenter GPUs | VERIFIED | https://developer.nvidia.com/blog/nvidia-transitions-fully-towards-open-source-gpu-kernel-modules.md/ (2026-12-08) |
| Default flavor | NVIDIA announced a full transition to the open modules "in the upcoming R560 driver release"; the default installed by all install methods switches from proprietary to open | VERIFIED | same blog (2026-12-08) |
| Blackwell / Grace Hopper | These platforms require the open modules; the proprietary kernel modules are unsupported there | VERIFIED | same blog; https://download.nvidia.com/XFree86/Linux-x86_64/560.35.03/README/kernel_open.html (search snippet, 2026-12-08) |
| GPU coverage of open modules | Turing and later; Maxwell, Pascal and Volta need the proprietary modules | SECONDARY | NVIDIA driver docs as summarized by search result, https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/ (2026-12-08) |
| What stays closed | User-space driver (libcuda etc.) is proprietary; the repo README says it builds the kernel modules to work with the matching firmware and user-space components | VERIFIED | https://github.com/NVIDIA/open-gpu-kernel-modules (README, 2026-12-08) |
| GSP firmware | Firmware images run on the GPU System Processor; the repo embeds firmware binaries and documents their layout | VERIFIED | https://github.com/NVIDIA/open-gpu-kernel-modules (2026-12-08) |
| Opting back to proprietary | Runfile flag `--kernel-module-type=proprietary`; older branches used `-m=kernel-open` for the open flavor | VERIFIED | NVIDIA blog (2026-12-08); https://download.nvidia.com/XFree86/Linux-x86_64/550.67/README/kernel_open.html (search snippet) |
| Packaging | From 560 / CUDA 12.6, packages such as `nvidia-driver-open-560` are used | VERIFIED | NVIDIA blog (2026-12-08) |

## Limits and gotchas
- Open modules are not fully open stack: user-mode libraries and firmware remain proprietary.
- Mixed fleets (for example Volta plus Blackwell in one host) cannot use a single kernel module flavor; NVIDIA forum reports exist of this problem (SECONDARY).
- Driver, CUDA toolkit and container toolkit versions must be compatible; the driver sets the maximum CUDA version a host runs.
- Kernel upgrades can break out-of-tree module builds unless DKMS or prebuilt packages are used.
- I did not read the full current driver installation guide (search surfaced branches up to 610 and 595 pages); the latest branch number is unknown here.

## Run it locally?
Yes, on any machine with an NVIDIA GPU: install from your distro's packages or NVIDIA's runfile/repository; choose the open flavor for Turing and later. Cloud GPU VMs normally already have it.

## Pricing
Checked 2026-12-08 · pricing page: none (free of charge); paid tiers are vGPU and NVIDIA AI Enterprise, see [CUDA](cuda.md) (https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence): open GPU kernel modules | open kernel-mode driver | "Except where noted otherwise, the individual files within this package are licensed as MIT"; "when linked together to form a Linux kernel module, the resulting Linux kernel module is dual licensed as MIT/GPLv2" | n/a | VERIFIED | https://raw.githubusercontent.com/NVIDIA/open-gpu-kernel-modules/main/COPYING (2026-12-08) |
| none (user-mode driver, free of charge, NVIDIA driver licence) | right to use the proprietary driver | no fee in the licence | n/a | VERIFIED | https://www.nvidia.com/en-us/drivers/nvidia-license/ (2026-12-08) |
| NVIDIA vGPU (virtual GPU software) | per-licensed-client virtual GPU use | the vGPU docs describe "NVIDIA Virtual GPU licensed products" configured through "NVIDIA License System"; price not on the docs page: UNVERIFIED (see AI Enterprise below, which includes vGPU on some SKUs, not verified) | n/a | UNVERIFIED | https://docs.nvidia.com/vgpu/latest/grid-licensing-user-guide/index.html (2026-12-08) |
| NVIDIA AI Enterprise | per-GPU subscription | headline: "$4,500 / GPU" 1 year; "$1 / hour / GPU + CSP Instance Cost(s)" on cloud marketplaces; details on the CUDA page | per GPU | VERIFIED | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (2026-12-08) |
**Modifiers:** none for the driver itself.
**Free tier and credits:** driver is free to download; AI Enterprise "90-day trial license".
**Tier gates:** vGPU licensing and enterprise support need paid licences.
**Limits that act like prices:** driver licence (VERIFIED, 2026-12-08): "2.7 Except as expressly granted in this Agreement, you may not sell, rent, sublicense, distribute or transfer the SOFTWARE or provide commercial hosting services with the SOFTWARE." and "2.8 You agree that GeForce or Titan SOFTWARE: (i) is licensed for use only on GeForce or Titan hardware products you own, and (ii) is not licensed for datacenter deployment." So GeForce-class cards in a datacentre need a different SKU/driver: a cost lever.
**Idle / hidden costs:** none for the driver.
**Price history (last 12 months):** not checked (Wayback rate-limited). Scenarios S1-S4: n/a (free); AI Enterprise S3 = $375 (= $4,500 / 12, CALCULATED).

## Sources
- https://raw.githubusercontent.com/NVIDIA/open-gpu-kernel-modules/main/COPYING (read 2026-12-08, VERIFIED)
- https://www.nvidia.com/en-us/drivers/nvidia-license/ (read 2026-12-08, VERIFIED)
- https://docs.nvidia.com/vgpu/latest/grid-licensing-user-guide/index.html (read 2026-12-08)
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (read 2026-12-08, VERIFIED)
1. https://github.com/NVIDIA/open-gpu-kernel-modules (accessed 2026-12-08)
2. https://developer.nvidia.com/blog/nvidia-transitions-fully-towards-open-source-gpu-kernel-modules.md/ (accessed 2026-12-08)
3. https://download.nvidia.com/XFree86/Linux-x86_64/560.35.03/README/kernel_open.html (search result only, 2026-12-08)
4. https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/ (search result only, 2026-12-08)
