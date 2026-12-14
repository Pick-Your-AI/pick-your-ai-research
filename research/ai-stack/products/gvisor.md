---
title: gVisor
layer: L13
also_layers: []
role: os-infra
operated_by: self-hosted
license: open-source (Apache-2.0, not re-verified this pass)
maturity: GA (used in production at Google Cloud Run first-generation and by Modal; version not checked, accessed 2026-12-08)
vendor: Google
---
# gVisor
gVisor is an application kernel written in Go that runs in user space and implements a Linux-like interface. A containerized program talks to gVisor's kernel (called the Sentry) instead of the host kernel, so the host kernel sees far fewer system calls. It ships an OCI runtime called `runsc` that plugs into Docker and Kubernetes. Google develops it as open source. It is NOT a virtual machine monitor (compare [Firecracker](firecracker.md), which gives each sandbox its own guest kernel under KVM) and NOT a full Linux: some system calls are unsupported, which can break workloads.

## Where it sits
- Layer: [L13 Driver / OS / container](../layers/l13-driver-os-container.md)
- Runs on: [Linux kernel](linux-kernel.md) as an OCI runtime under [Docker](docker.md) or [Kubernetes](kubernetes.md)
- Used by: Google Cloud Run (first-generation environment), GKE sandbox pods, [Modal](modal.md) (each with a source below)
- Alternatives (same layer): [Firecracker](firecracker.md) (microVM), plain [Docker](docker.md) runc (shared kernel); Kata Containers (plain text)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Isolation model | Application kernel in memory-safe Go, running in user space, implementing a Linux-like interface; limits host kernel exposure | VERIFIED | https://github.com/google/gvisor (README, 2026-12-08) |
| OCI runtime | `runsc` integrates with Docker and Kubernetes | VERIFIED | same README (2026-12-08) |
| Cloud Run | In the first-generation execution environment Cloud Run containers are sandboxed with gVisor; some system calls may be unsupported | VERIFIED | https://cloud.google.com/run/docs/container-contract (2026-12-08) |
| GKE | GKE's sandbox-pods documentation describes gVisor as a userspace re-implementation of the Linux kernel API that services system calls on behalf of the host kernel | VERIFIED | https://cloud.google.com/kubernetes-engine/docs/concepts/sandbox-pods (2026-12-08) |
| Modal | Modal engineering post says it wanted a runtime with GPU support and stronger guarantees than runc, and runs gVisor containers at scale (vendor-authored figures, e.g. 40 million per day) | MARKETING | https://modal.com/blog/modal-gvisor-maintainer (search result, 2026-12-08) |
| GPU support (nvproxy) | Enabled with the `--nvproxy` flag; targets compute, graphics and video (CUDA, Vulkan, NVENC/NVDEC); supported driver versions follow those available in GKE | VERIFIED | https://gvisor.dev/docs/user_guide/gpu (search snippet, 2026-12-08) |
| GPU limits | Guide notes no integration with the Kubernetes device plugin yet; only selected GPU models (a 2024 package header lists T4, L4, A100, A10G, H100: check current docs) | SECONDARY | https://pkg.go.dev/gvisor.dev/gvisor/pkg/sentry/devices/nvproxy (search result, 2026-12-08) |
| DRA gap | An open GitHub issue reports GPUs allocated via the NVIDIA DRA driver are not isolated in gVisor sandboxes | SECONDARY | https://upd.dev/google/gvisor/issues/13621 (search result, 2026-12-08) |

## Limits and gotchas
- Not every Linux syscall is implemented; check the syscall compatibility reference before moving a workload.
- Syscall interception adds overhead for syscall- and I/O-heavy workloads (size not measured here).
- GPU use is limited to the nvproxy-supported driver and GPU matrix, and outside GKE may need extra setup.
- gVisor reduces but does not remove the shared-host-kernel attack surface; the Sentry itself still talks to the host kernel.

## Run it locally?
Yes on Linux: install `runsc`, register it as a Docker runtime (`--runtime=runsc`) and run a container. For GPUs add `--nvproxy` and a supported NVIDIA driver version.

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/google/gvisor/blob/master/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | user-space kernel sandbox for containers | free; "Apache License Version 2.0, January 2004" | n/a | VERIFIED | https://raw.githubusercontent.com/google/gvisor/master/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed. You pay the host; managed use inside Google Cloud products is priced on those products' pages, not here.
**Tier gates:** none.
**Limits that act like prices:** syscall interception adds CPU overhead (more host capacity for the same work); size not measured here.
**Idle / hidden costs:** none from the software; the host bills while idle.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/google/gvisor/master/LICENSE (read 2026-12-08, VERIFIED)
1. https://github.com/google/gvisor (README, accessed 2026-12-08)
2. https://cloud.google.com/run/docs/container-contract (accessed 2026-12-08)
3. https://cloud.google.com/kubernetes-engine/docs/concepts/sandbox-pods (accessed 2026-12-08)
4. https://gvisor.dev/docs/user_guide/gpu (search result only, 2026-12-08)
5. https://modal.com/blog/modal-gvisor-maintainer (search result only, 2026-12-08)
