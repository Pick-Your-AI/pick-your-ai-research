---
title: NVIDIA Container Toolkit
layer: L13
also_layers: []
role: os-infra
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA (maintained in GitHub repo NVIDIA/nvidia-container-toolkit; current docs "latest" accessed 2026-12-08; release number not checked)
vendor: NVIDIA
---
# NVIDIA Container Toolkit
The NVIDIA Container Toolkit lets containers use NVIDIA GPUs. It is installed on the container host next to the [NVIDIA GPU driver](nvidia-gpu-driver.md) and configures container runtimes (Docker, containerd, CRI-O, Podman) so that the driver libraries and device nodes are exposed inside the container. NVIDIA maintains it as open source. It is NOT a container runtime itself (it wraps or hooks runc-style runtimes), it is NOT the GPU driver (the host driver must be installed first), and it does NOT need the CUDA toolkit on the host. The Kubernetes side (device plugin, GPU Operator) is separate software that builds on it and is plain text here.

## Where it sits
- Layer: [L13 Driver / OS / container](../layers/l13-driver-os-container.md)
- Runs on: [NVIDIA GPU driver](nvidia-gpu-driver.md), [Linux kernel](linux-kernel.md)
- Used by: [Docker](docker.md), [Kubernetes](kubernetes.md) (via the NVIDIA device plugin / GPU Operator, plain text), and containerized servers such as [vLLM](vllm.md)
- Alternatives (same layer): AMD container tooling for ROCm and plain `--device` passthrough of /dev/dri and /dev/kfd (plain text); CDI generators from other vendors

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Components | NVIDIA Container Runtime (`nvidia-container-runtime`), CDI hooks (`nvidia-cdi-hook`), Runtime Hook (`nvidia-container-runtime-hook`), Container Library (`libnvidia-container1`), plus the `nvidia-ctk` CLI | VERIFIED | https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html (2026-12-08) |
| Purpose | "build and run GPU-accelerated containers"; includes a container runtime library and utilities to configure containers to use NVIDIA GPUs | VERIFIED | https://github.com/NVIDIA/nvidia-container-toolkit (2026-12-08) |
| Host prerequisites | NVIDIA driver required on host; CUDA toolkit not required on host | VERIFIED | https://github.com/NVIDIA/nvidia-container-toolkit (2026-12-08) |
| CDI support | CDI is an open spec abstracting device access across runtimes; `nvidia-ctk cdi generate --output=/var/run/cdi/nvidia.yaml` writes a spec; runtimes read specs from /etc/cdi or /var/run/cdi | VERIFIED | https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/cdi-support.html (2026-12-08) |
| Runtime modes | `nvidia-container-runtime.mode` can be set to `auto`, in which the runtime selects JIT-CDI (just-in-time CDI) behavior when applicable | VERIFIED | same CDI page (2026-12-08) |
| Docker usage | User guide covers running GPU containers with Docker (the `--gpus` flag and the nvidia runtime) | SECONDARY | https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html (doc index link to user guide; flag details not read, 2026-12-08) |
| License | Apache 2.0 for the toolkit and included components | VERIFIED | doc index page (2026-12-08) |

## Limits and gotchas
- Linux hosts only for this toolkit; the driver and toolkit versions on the host must match what the container image expects.
- Legacy hook mode and CDI mode behave differently; mixing them across container runtimes is a common source of "GPU not visible" problems (SECONDARY reports; not verified here).
- The toolkit exposes GPUs; it does not give isolation between workloads sharing a GPU (that needs MIG, time-slicing or similar, not covered here).
- Containers share the host kernel, so GPU access widens the attack surface compared with [Firecracker](firecracker.md) microVMs or [gVisor](gvisor.md) (gVisor has its own GPU proxy, see that page).
- Release version/date not checked in this pass: unknown.

## Run it locally?
Yes: install the host driver, then the toolkit package from NVIDIA's package repository, configure the runtime with `nvidia-ctk runtime configure`, and start containers with `docker run --gpus all ...` or via CDI device names. Needs an NVIDIA GPU on Linux.

## Pricing
Checked 2026-12-08 · pricing page: none (open source)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | open-source use | "Apache License Version 2.0, January 2004" | n/a | VERIFIED | https://raw.githubusercontent.com/NVIDIA/nvidia-container-toolkit/main/LICENSE (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** free.
**Tier gates:** none; enterprise support only through NVIDIA AI Enterprise (see [CUDA](cuda.md); coverage of this component not verified).
**Limits that act like prices:** needs an NVIDIA GPU and the host [driver](nvidia-gpu-driver.md) (see its licence limits).
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a (free software; licence unchanged: Apache-2.0 read today, earlier not compared). Scenarios S1-S4: n/a.

## Sources
- https://raw.githubusercontent.com/NVIDIA/nvidia-container-toolkit/main/LICENSE (read 2026-12-08, VERIFIED)
1. https://github.com/NVIDIA/nvidia-container-toolkit (accessed 2026-12-08)
2. https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html (accessed 2026-12-08)
3. https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/cdi-support.html (accessed 2026-12-08)
