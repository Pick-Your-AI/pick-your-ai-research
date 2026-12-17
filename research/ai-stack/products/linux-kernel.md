---
title: Linux kernel
layer: L13
also_layers: []
role: os-infra
operated_by: self-hosted
license: open-source (GPL-2.0)
maturity: GA (stable 7.3.8 released 2026-12-06; mainline 7.4-rc6; source: kernel.org releases.json, accessed 2026-12-08)
vendor: Linux kernel community (kernel.org)
---
# Linux kernel
The Linux kernel is the operating-system kernel under nearly all AI servers, cloud GPU instances and container platforms. It is developed by a community with Linus Torvalds as mainline maintainer and stable maintainers for point releases; distributions (Ubuntu, RHEL, Debian and others) ship their own builds. For the AI stack it matters as the place where device drivers (GPU, NPU, NIC), memory management, cgroups and namespaces live. It is NOT a GPU runtime (see [L12](../layers/l12-gpu-runtime-compiler.md)) and NOT a distribution; the proprietary [NVIDIA GPU driver](nvidia-gpu-driver.md) is out-of-tree code loaded into it.

## Where it sits
- Layer: [L13 Driver / OS / container](../layers/l13-driver-os-container.md)
- Runs on: hardware at [L16](../layers/l16-silicon-hardware.md)
- Serves: [Docker](docker.md), [Kubernetes](kubernetes.md), [Firecracker](firecracker.md) (needs KVM), [NVIDIA GPU driver](nvidia-gpu-driver.md), [ROCm](rocm.md) (amdgpu/amdkfd)
- Alternatives (same layer): Windows, macOS/XNU (plain text); not peers in the AI-server niche

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Release status | stable 7.3.8 (2026-12-06); mainline 7.4-rc6 (2026-12-06); a longterm series also listed | VERIFIED | https://www.kernel.org/releases.json (2026-12-08) |
| Compute accelerator subsystem | "accel" subsystem for compute accelerators; core code is part of DRM; devices appear as /dev/accel/accel*, sysfs /sys/class/accel/, driver flag DRIVER_COMPUTE_ACCEL, config CONFIG_DRM_ACCEL; drivers live in drivers/accel/ | VERIFIED | https://docs.kernel.org/accel/introduction.html (2026-12-08) |
| Accel drivers documented | The docs navigation lists an "accel/amdxdna NPU driver" page next to the introduction; other drivers (Intel ivpu, Habana) not checked in this pass | VERIFIED (amdxdna doc page exists); others UNVERIFIED | https://docs.kernel.org/accel/introduction.html (2026-12-08) |
| Accel vs GPU separation | Accelerators get a new major number (261) so graphics user space does not treat them as GPUs; CONFIG_DRM_ACCEL must be enabled | VERIFIED | same page (2026-12-08) |
| User-space stacks | Docs state accelerators typically have different, hardware-tailored runtime stacks and a compiler; the common user-space layer is DL frameworks such as PyTorch and TensorFlow | VERIFIED | same page (2026-12-08) |
| Container primitives | cgroups and namespaces are the kernel features Docker and Kubernetes use for isolation | SECONDARY | https://docs.docker.com/ (see [Docker](docker.md), 2026-12-08) |
| amdgpu/amdkfd, HMM | Listed as AI-relevant in the research plan (AMD GPU drivers, heterogeneous memory management); not read in this pass | UNVERIFIED | https://docs.kernel.org/ (not fetched) |

## Limits and gotchas
- A new kernel can break out-of-tree modules (NVIDIA proprietary, DKMS builds); forum reports of driver problems on new kernels exist (SECONDARY).
- Accelerator drivers are separate per vendor; there is no common compute API in the kernel, so user-space stacks differ per device.
- All containers on a host share one kernel; a kernel bug affects every container (the reason [gVisor](gvisor.md) and [Firecracker](firecracker.md) exist).
- Distribution kernels trail mainline; the version a cloud image runs is not the version listed on kernel.org.

## Run it locally?
Yes. Most Linux distributions are already running it; you pick the distribution kernel, or build from the kernel.org tarball. AI work needs the vendor driver matching the kernel version.

## Pricing
Checked 2026-12-08 · pricing pages: https://ubuntu.com/pricing/pro , https://www.redhat.com/en/store/linux-platforms
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | the kernel itself | free; "SPDX-License-Identifier: GPL-2.0 WITH Linux-syscall-note", "the GNU General Public License version 2 only" | n/a | VERIFIED | https://raw.githubusercontent.com/torvalds/linux/master/COPYING (2026-12-08) |
| Ubuntu Pro (Canonical), Workstation | security maintenance + support per machine | "$25 per machine per year" | per machine per year | VERIFIED | https://ubuntu.com/pricing/pro (2026-12-08) |
| Ubuntu Pro, Server with unlimited VMs | same | "$500 per machine per year" | per physical machine per year | VERIFIED | https://ubuntu.com/pricing/pro (2026-12-08) |
| Ubuntu Pro with 24/7 Enterprise support, Workstation | 24/7 support | "$300 full support per machine per year" | per machine per year | VERIFIED | https://ubuntu.com/pricing/pro (2026-12-08) |
| Ubuntu Pro with 24/7 Enterprise support, Server with unlimited VMs | 24/7 support | "$1,775 infra support per machine per year"; "$3,400 full support per machine per year" | per machine per year | VERIFIED | https://ubuntu.com/pricing/pro (2026-12-08) |
| Red Hat Enterprise Linux Server | subscription (entitlement to updates and support) | "Starting at US$383.90" (SKU RH00005) | billing term and support level not shown on the card | VERIFIED (price); term UNVERIFIED | https://www.redhat.com/en/store/linux-platforms (2026-12-08) |
| Red Hat Enterprise Linux for Virtual Datacenters | same, unlimited guests on supported hypervisors | "Starting at US$3,023.79" (SKU RH00002) | term not shown on the card | VERIFIED (price); term UNVERIFIED | https://www.redhat.com/en/store/linux-platforms (2026-12-08) |

**Modifiers:** "Weekday support is 50% price of 24/7 support" (Ubuntu Pro). Red Hat also lists SAP-oriented RHEL at "Starting at US$1,923.90" (SKU RH00764).
**Free tier and credits:** Ubuntu Pro Personal: "For up to 5 machines"; Community: "up to 50 machines for active Ubuntu community members"; "Does not include knowledge base access, Certified Windows drivers for KVM guests and Ubuntu Assurance Program". A free trial link exists on the page (terms not read). RHEL no-cost developer subscription: not shown on the store page read, UNVERIFIED.
**Tier gates:** Ubuntu: Workstation vs Server (unlimited VMs) vs 24/7 support. Red Hat: edition (Server, Virtual Datacenters, SAP, etc.) sets price.
**Limits that act like prices:** GPL-2.0 copyleft applies if you distribute modified kernel code; the syscall note lets user programs use the kernel interface without becoming GPL. Per-machine counting means large GPU fleets multiply the subscription (CALCULATED example: 8 servers × $500 per machine per year = $4,000 per year, Ubuntu Pro server, no 24/7 support).
**Idle / hidden costs:** subscriptions bill per machine per year whether or not the machine is busy.
**Price history (last 12 months):** not checked (Wayback did not connect from this host).

## Sources
- https://raw.githubusercontent.com/torvalds/linux/master/COPYING (read 2026-12-08, VERIFIED)
- https://ubuntu.com/pricing/pro (read 2026-12-08, VERIFIED)
- https://www.redhat.com/en/store/linux-platforms (read 2026-12-08, VERIFIED)
1. https://www.kernel.org/releases.json (accessed 2026-12-08)
2. https://docs.kernel.org/accel/introduction.html (accessed 2026-12-08)
3. https://docs.docker.com/ (accessed 2026-12-08, via the Docker page)
