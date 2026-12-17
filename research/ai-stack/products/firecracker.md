---
title: Firecracker
layer: L13
also_layers: []
role: os-infra
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA (in production at AWS Lambda and Fargate per its README; latest release number not read because the GitHub API was rate-limited, accessed 2026-12-08)
vendor: AWS
---
# Firecracker
Firecracker is a virtual machine monitor (VMM) from Amazon Web Services that uses the Linux KVM to run lightweight virtual machines called microVMs. Each microVM has its own guest kernel, so isolation is a hardware-virtualization boundary rather than a shared-kernel one. AWS built it for AWS Lambda and AWS Fargate and released it under Apache 2.0. In the AI stack it is the isolation layer under agent code sandboxes. It is NOT a container runtime by itself (Kata Containers and Flintlock integrate it), NOT a sandbox product with an API (that is [E2B](e2b.md)), and per secondary sources it does NOT provide GPU passthrough.

## Where it sits
- Layer: [L13 Driver / OS / container](../layers/l13-driver-os-container.md)
- Runs on: [Linux kernel](linux-kernel.md) with KVM, on [Amazon EC2](aws-ec2.md) bare-metal or nested-virtualization hosts (host requirements not read in detail)
- Used by: AWS Lambda and Fargate (README), [E2B](e2b.md) sandboxes
- Alternatives (same layer): [gVisor](gvisor.md) (user-space kernel), [Docker](docker.md) containers (shared kernel); Kata Containers, Cloud Hypervisor (plain text)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Isolation model | VMM using KVM to create and run microVMs; the guest has its own kernel | VERIFIED | https://github.com/firecracker-microvm/firecracker (README, 2026-12-08) |
| Nitro Sandbox mode | Can also run a guest as a Nitro Sandbox, isolated by the AWS Nitro System instead of KVM | VERIFIED | same README (2026-12-08) |
| Minimal device model | Excludes unnecessary devices and guest-facing functionality to cut memory footprint and attack surface | VERIFIED | same README (2026-12-08) |
| Origin and users | Developed at AWS for AWS Lambda and AWS Fargate | VERIFIED | same README (2026-12-08) |
| License | Apache 2.0 | VERIFIED | same README (2026-12-08) |
| Container-runtime integration | Integrated in Kata Containers and Flintlock | VERIFIED | same README (2026-12-08) |
| E2B uses it for agent sandboxes | E2B's open-source runtime: one Firecracker microVM per sandbox, with snapshot resume, own cgroup and network namespace | VERIFIED | https://github.com/e2b-dev/infra (README, 2026-12-08) |
| GPU passthrough | Reported as unsupported: E2B's blog lists "no GPU support" because of missing PCIe support; a vendor blog says Firecracker v1.18.0 has no GPU passthrough and VFIO work is in progress. Not confirmed in the Firecracker repo | SECONDARY | https://e2b.dev/blog/firecracker-vs-qemu (search snippet, 2026-12-08) |

## Limits and gotchas
- GPU workloads: do not assume microVMs can see a GPU; see the row above. Vendors who sell GPU sandboxes use other isolation (VFIO passthrough, gVisor) per secondary reports.
- Needs KVM on the host; on cloud this means bare-metal or nested virtualization (not verified here).
- Minimal device model means fewer guest features (no PCI-heavy devices) by design.
- It is a VMM only: networking, image management, snapshots orchestration and scheduling are the integrator's job.
- Latest release version and date: unknown (API rate-limited).

## Run it locally?
Yes on Linux with KVM enabled (x86-64 or aarch64 per project docs, not re-checked): download a release binary, provide a kernel image and root filesystem, and drive it through its REST API socket. Not available on macOS/Windows hosts without a Linux VM with nested virtualization.

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/firecracker-microvm/firecracker/blob/main/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | microVM monitor (sandbox isolation) | free; "Apache License Version 2.0, January 2004" | n/a | VERIFIED | https://raw.githubusercontent.com/firecracker-microvm/firecracker/main/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed. You pay the host: a Linux machine with KVM, e.g. [Amazon EC2](aws-ec2.md) (bare metal or nested virtualisation instances).
**Tier gates:** none.
**Limits that act like prices:** needs KVM-capable hosts; many cloud VM types do not allow nested virtualisation, so the host choice can force pricier bare-metal instances (not priced here).
**Idle / hidden costs:** host runs and bills whether or not microVMs are running.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/firecracker-microvm/firecracker/main/LICENSE (read 2026-12-08, VERIFIED)
1. https://github.com/firecracker-microvm/firecracker (README, accessed 2026-12-08)
2. https://github.com/e2b-dev/infra (README, accessed 2026-12-08)
3. https://e2b.dev/blog/firecracker-vs-qemu (search result only, 2026-12-08)
4. https://firecracker-microvm.github.io/ (not fetched; listed as starting point)
