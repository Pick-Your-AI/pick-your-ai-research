---
title: L13 Driver / OS / container
layer: L13
---
# L13 Driver / OS / container

**Definition.** Everything between the machine and the user-space AI software: kernel-mode device drivers, the
operating system kernel, the isolation boundary a workload runs in (container, user-space kernel, microVM), and the
cluster scheduler that places workloads on machines.

**What belongs here.** GPU/NPU kernel drivers (NVIDIA open kernel modules, amdgpu/amdkfd, Linux accel drivers), the
OS (Linux kernel), container runtimes and GPU injection (Docker/containerd/runc, NVIDIA Container Toolkit), sandbox
runtimes (gVisor, Firecracker, Kata Containers), orchestrators and schedulers (Kubernetes, Slurm).
**What does not.**
- User-space GPU APIs (CUDA runtime, Vulkan loader) are [L12](l12-gpu-runtime-compiler.md).
- A hosted code-execution sandbox you call over an API (E2B, Daytona, Modal Sandboxes) is a tool service at
  [L5](l5-tools-services.md); the isolation technology it is built on (Firecracker, gVisor) is L13.
- The machine you rent (EC2 instance, RunPod pod) is [L14](l14-compute-infrastructure.md).

**Boundary tests.** Kernel mode or isolation boundary or scheduler -> L13. An API that hands you a sandbox -> L5. A
machine or GPU-second you pay for -> L14.

## Sub-kinds and tables (filled after review)
### Drivers and OS
| product | vendor | license | what it does | AI-relevant detail |
|---|---|---|---|---|
| [NVIDIA GPU driver](../products/nvidia-gpu-driver.md) | NVIDIA | open kernel modules MIT/GPL dual; user-space proprietary | kernel modules + GSP firmware + user-mode driver (libcuda) | open modules default since R560; required for Blackwell and Grace Hopper; latest open-module tag 620.85.02 (2026-12-02) |
| [Linux kernel](../products/linux-kernel.md) | kernel.org community | GPL-2.0 | the OS kernel | DRM and accel subsystems (NPU drivers), amdgpu/amdkfd, cgroups; stable 7.3.8 (2026-12-06) |
| [NVIDIA Container Toolkit](../products/nvidia-container-toolkit.md) | NVIDIA | Apache-2.0 | makes host GPUs visible inside containers (runtime hook, CDI) | host needs only the driver, not CUDA; v1.20.2 (2026-11-17) |

### Container and sandbox isolation
See [Compare: sandbox isolation](../compare/sandbox-isolation.md).

| product | vendor | license | isolation model | GPU access | used by (sourced) |
|---|---|---|---|---|---|
| [Docker](../products/docker.md) | Docker Inc / Moby | Engine Apache-2.0; Desktop proprietary | namespaces + cgroups, shared host kernel | yes, via NVIDIA Container Toolkit | general; RunPod pods |
| [gVisor](../products/gvisor.md) | Google | Apache-2.0 | user-space application kernel (runsc) | yes, nvproxy (selected GPUs) | Cloud Run gen 1, GKE Sandbox, Modal |
| [Firecracker](../products/firecracker.md) | AWS | Apache-2.0 | KVM microVM, minimal devices | none reported (SECONDARY) | AWS Lambda, Fargate, E2B |

### Orchestration
| product | vendor | license | GPU scheduling | latest version (date) |
|---|---|---|---|---|
| [Kubernetes](../products/kubernetes.md) | CNCF | Apache-2.0 | device plugins (nvidia.com/gpu); Dynamic Resource Allocation stable since v1.35 | 1.37.3 (2026-11-25) |

## Depends on (below)
Machines at [L14](l14-compute-infrastructure.md) (and the hypervisor the provider runs, e.g. AWS Nitro).

## Serves (above)
User-space runtimes at [L12](l12-gpu-runtime-compiler.md) and everything above them; sandbox services at
[L5](l5-tools-services.md).

## Open questions
- Hypervisors (Nitro, KVM) sit between L13 and L14; we describe them on the L14 provider pages.
