---
title: "Compare: sandbox isolation (L13)"
layer: L13
---
# Compare: container and sandbox isolation (L13 only)

Scope: the isolation technologies on [L13](../layers/l13-driver-os-container.md) that AI workloads, especially
agents that execute generated code, run inside. Hosted sandbox services built on them (E2B, Daytona, Modal Sandboxes)
are L5 or L14 and are mentioned only as users. Sources are on the product pages (accessed 2026-12-08).

| product | vendor | license | isolation model | guest kernel | GPU access | sourced users |
|---|---|---|---|---|---|---|
| [Docker (runc)](../products/docker.md) | Docker Inc / Moby project | Apache-2.0 (Engine); Desktop proprietary | Linux namespaces + cgroups on a shared host kernel | shares host kernel | yes, via [NVIDIA Container Toolkit](../products/nvidia-container-toolkit.md) (runtime hook or CDI) | general container workloads; RunPod pods are Docker containers |
| [gVisor (runsc)](../products/gvisor.md) | Google | Apache-2.0 | user-space "application kernel" written in Go intercepts syscalls; OCI runtime runsc | its own Linux-like kernel in user space (Sentry); host kernel exposure reduced | yes, with \`--nvproxy\` (CUDA, Vulkan, NVENC/NVDEC; selected GPUs and drivers) | Cloud Run first-generation environment, GKE Sandbox, Modal |
| [Firecracker](../products/firecracker.md) | AWS | Apache-2.0 | KVM-based microVM monitor with a minimal device model | own guest kernel per microVM | no GPU passthrough reported (SECONDARY) | AWS Lambda, AWS Fargate, E2B (one microVM per sandbox) |

## Trade-offs
- **Strength of the boundary:** a shared kernel (runc) < a user-space kernel (gVisor) < a hardware-virtualised microVM
  (Firecracker). A kernel exploit in a runc container reaches the host. In gVisor it must first get through the Sentry. In
  Firecracker it must escape KVM.
- **Compatibility:** runc runs anything Linux runs. gVisor implements most, but not all, syscalls (Cloud Run notes some
  may be unsupported). Firecracker runs a full guest kernel, so compatibility is high, but there are few devices.
- **GPUs:** this is the deciding factor for AI. runc with the NVIDIA toolkit is the default. gVisor's nvproxy gives
  sandboxed GPU access for a list of supported GPUs. Firecracker has no GPU passthrough per the sources found. E2B, which
  runs on Firecracker, lists "no GPU support" in its own blog. Modal, which uses gVisor or microVMs, offers GPUs to its containers.
- **Orchestration:** [Kubernetes](../products/kubernetes.md) selects among these through RuntimeClass. Kata
  Containers wraps Firecracker or other VMMs as a Kubernetes runtime (optional page, not written).

## Gaps
Firecracker GPU status is from secondary sources only. Kata Containers and cloud-hypervisor are not covered.
