---
title: Docker
layer: L13
also_layers: []
role: os-infra
operated_by: self-hosted
license: mixed (Docker Engine / Moby Apache-2.0; Docker Desktop proprietary, not verified in this pass)
maturity: GA (moby release docker-v29.10.1 published 2026-11-24; source: GitHub API, accessed 2026-12-08)
vendor: Docker Inc
---
# Docker
Docker is the best-known container toolchain: the Docker Engine (daemon built from the open-source Moby project, using containerd and runc underneath) plus a CLI, image build tooling, and Docker Desktop for Mac/Windows/Linux. Docker Inc. develops it; the Moby code is open source. In AI work it packages inference servers, agents and tools as images and runs them on one host, often with GPU access through [NVIDIA Container Toolkit](nvidia-container-toolkit.md). It is NOT a cluster scheduler (see [Kubernetes](kubernetes.md)) and NOT a strong sandbox: containers share the host kernel, separated by namespaces and cgroups.

## Where it sits
- Layer: [L13 Driver / OS / container](../layers/l13-driver-os-container.md)
- Runs on: [Linux kernel](linux-kernel.md) (Docker Desktop runs a Linux VM on Mac/Windows)
- Deploys to: single hosts, [Amazon EC2](aws-ec2.md) and other VMs; images run on [Kubernetes](kubernetes.md)
- Alternatives (same layer): Podman, containerd alone (plain text); stronger isolation via [gVisor](gvisor.md) or [Firecracker](firecracker.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Open-source engine | Moby is licensed under Apache License 2.0 | VERIFIED | https://github.com/moby/moby (README, 2026-12-08) |
| Current release | docker-v29.10.1 published 2026-11-24 (latest release tag in the moby repo) | VERIFIED | https://api.github.com/repos/moby/moby/releases/latest (2026-12-08) |
| Isolation model | Containers use Linux namespaces and cgroups on a shared host kernel | SECONDARY | https://docs.docker.com/ (general model; page not read in detail, 2026-12-08) |
| GPU containers | GPUs are exposed through the NVIDIA runtime / CDI, see the toolkit page | VERIFIED | https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html (2026-12-08) |
| Docker Model Runner (DMR) | Docs section "Get started with DMR", a REST API, and Compose integration; local model running is L8-type functionality (plain text, not a page here) | VERIFIED (Model Runner docs page exists); details not read | https://docs.docker.com/ai/model-runner/ (2026-12-08) |
| Model Runner OpenAI compatibility | Docker Desktop 4.43 (July 2025) added OpenAI API compatibility and CORS configuration in Model Runner | SECONDARY | https://www.docker.com/blog/docker-desktop-4-43 (search result titled "Docker Desktop 4.43: Expanded Model Runner...", 2026-12-08) |
| MCP Toolkit / Catalog | Docker's catalog and toolkit for MCP servers; docs mark the toolkit Beta; Desktop 4.42 (June 2025) introduced it | SECONDARY | https://docs.docker.com/ai/mcp-catalog-and-toolkit/ (search result, 2026-12-08) |

## Limits and gotchas
- Shared kernel: a container escape or kernel bug reaches the host. Running untrusted AI-generated code needs an extra layer ([gVisor](gvisor.md), microVMs) or hardening; Docker's own docs on this were not read.
- The MCP Toolkit is documented as Beta as of the search result; features may change.
- Docker Desktop licensing terms (commercial use) were not verified here; check Docker's subscription terms before company use.
- Model Runner and MCP Toolkit details come from search snippets only.

## Run it locally?
Yes. Install Docker Engine on Linux (or Docker Desktop on Mac/Windows) and run `docker run`. For NVIDIA GPUs install the host driver and the Container Toolkit first.

## Pricing
Checked 2026-12-08 · pricing page: https://www.docker.com/pricing/
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence): Docker Engine / Moby | running containers on your own host | free; "Apache License 2.0" | n/a | VERIFIED | https://github.com/moby/moby (2026-12-08) |
| Docker Desktop seat, Personal | Desktop GUI/VM on a dev machine | "$0", "1 user" | per user; free only for the groups below | VERIFIED | https://www.docker.com/pricing/ (2026-12-08) |
| Docker Desktop seat, Pro | same, individual paid | "$9 per user/mo" annual; "$11" monthly; max users 1 | per user per month | VERIFIED | https://www.docker.com/pricing/ (2026-12-08) |
| Docker Desktop seat, Team | same, small org | "$15 per user/mo" annual; "$16" monthly; "2+ users", max 100 | per user per month | VERIFIED | https://www.docker.com/pricing/ (2026-12-08) |
| Docker Desktop seat, Business | same, org with SSO/SCIM | "$24 per user/mo" annual; monthly "Not included"; users "Unlimited" | per user per month | VERIFIED | https://www.docker.com/pricing/ (2026-12-08) |
| Testcontainers Cloud runtime minutes | cloud-run test containers | Pro/Team/Business include 100 / 500 / 1,500 min per month; "Additional cloud runtime minutes": "$3 per 100 minutes (expire at the end of the subscription period)"; "On-demand cloud runtime minutes": "$4 per 100 minutes" | per subscription per month | VERIFIED | https://www.docker.com/pricing/ (2026-12-08) |
| Cloud Sandboxes (Docker-managed compute) | running agent sandboxes | Micro (1 vCPU, 2 GB) "$0.07" per hour; Small (2/4 GB) $0.14; Medium (4/8) $0.28; Large (8/16) $0.56; XL (16/32) $1.12 | per hour; "A paused sandbox costs nothing" | VERIFIED | https://www.docker.com/pricing/ (2026-12-08) |
| Docker Hardened Images, Select | patched hardened base images | "Starting at $5k/repo" (period not stated on page); Enterprise: "Contact sales" | per repo | VERIFIED | https://www.docker.com/pricing/ (2026-12-08) |

**Modifiers:** annual vs monthly billing (Pro $9 vs $11, Team $15 vs $16; Business annual only on the page). Local Sandboxes: "$0 ... Free for every developer, including for commercial and professional work"; Cloud Sandboxes page offers "Claim my $250 credit". Premium Support and TAM add-on: no price on page (contact sales).
**Free tier and credits:** Personal plan $0, 1 user, "100 Docker Hub pulls/hr", 1 private Hub repo. $250 Cloud Sandboxes promo credit (terms not read; expiry UNVERIFIED). Testcontainers Cloud: Personal gets "Free trial".
**Tier gates:** Docker Desktop licence, quoted from https://docs.docker.com/subscription-billing/desktop-license/ (read 2026-12-08): "Docker Desktop is free for: Small businesses (fewer than 250 employees AND less than $10 million in annual revenue)", personal use, education, non-commercial open source; "requires a paid subscription for: Professional use in larger organizations", government entities. Team adds audit logs, Hub role-based access control, bulk add (up to 100), 2 business day support. Business ("Contact sales" button) adds Hardened Docker Desktop, SSO, SCIM, Enhanced Container Isolation management, Registry and Image Access Management, Desktop usage insights, 1 business day support. The main plan cards show Custom/"Contact sales" for the large-organisation tier.
**Limits that act like prices:** Docker Hub pulls: Personal "100 pulls/hr per user"; Pro, Team, Business "Unlimited (fair use)". Team capped at 100 users. Pro is single-user. Testcontainers concurrent workers: 1 (Personal) / 4 (paid) per user. Docker Build Cloud minutes: not listed on the pricing page today (UNVERIFIED). Docker Desktop is proprietary; Engine stays Apache-2.0 ("The licensing and distribution terms for Docker and Moby open-source projects, such as Docker Engine, aren't changing.").
**Idle / hidden costs:** Cloud Sandboxes billed hourly while running; paused costs nothing; "Volumes, egress, and hosting public images and Kits are free". Purchased extra Testcontainers minutes expire at period end. Seats are per named user.
**Price history (last 12 months):** seat prices unchanged; two items are new (VERIFIED-ARCHIVE, raw snapshots of https://www.docker.com/pricing/ dated 2025-12-10, 2026-03-08, 2026-06-10 and 2026-09-10 read as text on 2026-12-08). All four snapshots show Personal "$0", Pro "$11" monthly / "$9" yearly per user/month, Team "$16" / "$15", Business "$24" / "$24", Testcontainers Cloud "$3 per 100 minutes" (additional, expire at the end of the period) and "$4 per 100 minutes" (on-demand), Docker Hub "100 pulls/hr" on Personal. Changes: Docker Hardened Images "Select ... Starting at $5k/repo" is not in the 2025-12-10 snapshot and is in the 2026-03-08, 2026-06-10 and 2026-09-10 ones (added between 2025-12-10 and 2026-03-08); "Docker Sandboxes" appears as a product ("New") from 2026-03-08, but none of the four snapshots shows the per-hour Cloud Sandboxes rates ($0.07 - $1.12 / hour) from the table above, so those rates are not dated. Snapshots: http://web.archive.org/web/20251210050427/https://www.docker.com/pricing/ , http://web.archive.org/web/20260308004703/https://www.docker.com/pricing/ , http://web.archive.org/web/20260610032648/https://www.docker.com/pricing/ , http://web.archive.org/web/20260910080633/https://www.docker.com/pricing/

**Scenario S4 (10-person team, company above the threshold; S1-S3 n/a):** cheapest multi-seat plan is Team: 10 × $15 per user/month (annual billing rate) = $150 / month; on monthly billing 10 × $16 = $160. CALCULATED. Alternative: 10 separate single-user Pro seats 10 × $9 = $90 / month (CALCULATED) but Pro is "1" max user per subscription with no org admin features; whether a company may do this is not stated on the page.

## Sources
1. https://github.com/moby/moby (accessed 2026-12-08)
2. https://api.github.com/repos/moby/moby/releases/latest (accessed 2026-12-08)
3. https://docs.docker.com/ai/model-runner/ (accessed 2026-12-08; the earlier /setup URL returned 404)
4. https://docs.docker.com/ai/mcp-catalog-and-toolkit/ (accessed 2026-12-08, search result only)
5. https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html (accessed 2026-12-08)
6. https://www.docker.com/pricing/ (read 2026-12-08, VERIFIED)
7. https://docs.docker.com/subscription-billing/desktop-license/ (read 2026-12-08, VERIFIED; fetched via the /subscription/desktop-license/ URL, whose page navigation points to this path)
8. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251210050427/https://www.docker.com/pricing/ ; http://web.archive.org/web/20260308004703/https://www.docker.com/pricing/ ; http://web.archive.org/web/20260610032648/https://www.docker.com/pricing/ ; http://web.archive.org/web/20260910080633/https://www.docker.com/pricing/
