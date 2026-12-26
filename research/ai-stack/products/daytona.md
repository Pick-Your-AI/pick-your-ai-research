---
title: Daytona
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: AGPL-3.0 (public repo, frozen at v0.190.0) + proprietary cloud service
maturity: GA cloud; public repo unmaintained since June 2026 (https://github.com/daytonaio/daytona README, 2026-12-08)
vendor: daytona
---
# Daytona

Daytona provides sandboxes (isolated Linux, Windows, macOS or GPU machines) in which an agent runs code, shell commands and file operations, through SDKs, a REST API and a CLI. It is run by Daytona as a hosted cloud (app.daytona.io); the source was public under AGPL-3.0 and could be self-hosted. It is NOT an agent framework or LLM host, and it is no longer primarily a developer-environment manager: the project began as an open-source dev-environment tool and now positions itself as "infrastructure runtime for AI-generated code" (README, 2026-12-08). The date and details of the pivot beyond that were not read here: unknown.

Status change (verified 2026-12-08): the public repo `daytonaio/daytona` carries a banner saying that "as of June 2026, Daytona's core development has moved to a private codebase" and the repo gets no further updates; it stays public under its LICENSE. Self-hosting from that repo therefore means a frozen snapshot. Vendor resources moved to github.com/daytona. The slug stays `daytona`.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: Linux containers by default; VM sandboxes for Linux/Windows; separate GPU and macOS sandboxes (see [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md))
- Deploys to: Daytona cloud (regions); frozen OSS repo for self-hosting
- Speaks: SDKs (Python, TypeScript, Ruby, Go, Java), REST API, CLI, MCP ([MCP](mcp.md))
- Alternatives (same layer): [E2B](e2b.md), [Modal](modal.md) sandboxes

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Isolation | Sandboxes "run as Linux containers by default"; separate VM sandboxes (Linux VM, Windows) with fork, pause/resume, memory snapshots. The docs also say each sandbox has "a dedicated kernel"; that is true of the VM class, the container runtime itself is not named in the pages read | VERIFIED (container default, VM class); MARKETING ("dedicated kernel" for containers) | https://www.daytona.io/docs/en/sandboxes.md (2026-12-08) |
| Start time | "under 90ms" claimed for container sandboxes | MARKETING | https://github.com/daytonaio/daytona README (2026-12-08) |
| SDKs | Python (`daytona`), TypeScript (`@daytona/sdk`), Ruby, Go, Java; API; CLI | VERIFIED | README (2026-12-08) |
| License / self-host | AGPL-3.0 text in the LICENSE at tag v0.190.0; repo unmaintained after June 2026. Which cloud features the frozen repo lacks: unknown | VERIFIED | https://raw.githubusercontent.com/daytonaio/daytona/v0.190.0/LICENSE (2026-12-08) |
| MCP server | Official, run locally through the Daytona CLI (`daytona-v0 mcp init claude|cursor|windsurf`, `mcp start`); tools: sandbox management, filesystem, git, process/code execution, computer use, preview | VERIFIED | https://www.daytona.io/docs/en/mcp.md (2026-12-08) |
| Resource limits | Tier 1 (email verified): 10 vCPU / 20 GiB RAM / 30 GiB storage org-wide; Tier 2 ($25 top-up): 100/200/300; Tier 3 ($500 top-up): 250/500/2000; Tier 4: 500/1000/5000; Enterprise custom | VERIFIED | https://www.daytona.io/docs/en/limits.md (2026-12-08) |
| Rate limits | Sandbox creation per minute: 300 / 400 / 500 / 600 for tiers 1-4; general requests 10,000-50,000 per minute | VERIFIED | same limits page (2026-12-08) |
| Lifecycle | Container sandboxes auto-stop after 15 min inactivity by default (0 disables); stopped containers can be archived to object storage; VM sandboxes pause/stop without holding disk quota | VERIFIED (limits page: archive and quota rules); SECONDARY (15-min default, from a search snippet of the docs) | limits page; https://daytona.io/docs/sandbox-management (not fetched in full) (2026-12-08) |

## Limits and gotchas
- The OSS repo is frozen; do not plan a self-hosted deployment that needs upstream fixes.
- AGPL-3.0 obligations apply if you modify and offer the code as a network service.
- Default sandbox is a container sharing the host kernel (per the docs' own default); choose a VM sandbox for stronger isolation.
- Free-tier concurrency is capped by the Tier 1 pool (10 vCPU), not by a sandbox count.
- Pricing per vCPU-second: unknown (billing page not read).
- The MCP server needs the Daytona CLI and a login; it is not a hosted remote MCP endpoint (as far as the page shows).

## Run it locally?
Only as a frozen v0.190.0 checkout of the AGPL repo; the maintained platform is the cloud. Setup steps were not verified here. The MCP server and CLI run on your machine but control cloud sandboxes.

## Pricing
Checked 2026-12-08 · pricing page: https://www.daytona.io/pricing (billing rules: https://www.daytona.io/docs/en/billing.md; tiers: https://www.daytona.io/docs/en/limits.md)
Licence: public repo is AGPL-3.0 (frozen at v0.190.0, see front matter) - the free-software route is self-hosting that old code; the prices below are for Daytona's hosted cloud. Model tokens billed at L7.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| vCPU-hour | reserved CPU while sandbox is started | "$0.0504/h" per vCPU = $0.00001400 / vCPU-second (CALCULATED = 0.0504 / 3,600) | "All billing is calculated per second." | VERIFIED | https://www.daytona.io/pricing (2026-12-08) |
| GiB-hour of memory | reserved RAM while started | "$0.0162/h" per GiB = $0.0000045 / GiB-second (CALCULATED) | per second | VERIFIED | same |
| GiB-hour of storage | reserved disk (also while stopped/paused) | "$0.000108/h" per GiB ("Price per GiB after first 5 free") | per second | VERIFIED | same |
| Windows / macOS | OS licence | Windows "$0.0858/vCPU/h"; macOS "$0.0082/core/h" | per hour | VERIFIED | same |
| GPU hour | GPU sandboxes | Preemptible: H100 "$2.47/h", H200 "$2.87/h", B200 "$4.30/h", B300 "$5.17/h", L40S "$1.14/h", RTX 4090 "$0.57/h"; On-demand: H100 "$4.29/h", H200 "$4.99/h", B200 "$7.49/h", B300 "$8.99/h", L40S "$1.99/h", RTX 4090 "$0.99/h" (others on page) | per second | VERIFIED | same |
**S1 size used:** 1 vCPU + 2 GiB RAM (not Daytona's default; the default size was not read, UNVERIFIED) = 0.0504 + 2 × 0.0162 = $0.0828 / hour (CALCULATED); disk assumed within the 5 free GiB.
**Modifiers:** preemptible vs on-demand GPUs (about 40% cheaper preemptible, e.g. H100 $2.47 vs $4.29 = 42% less, CALCULATED). "Unlock volume discounts as you scale" - no rate table given (UNVERIFIED). Region pricing: not stated.
**Free tier and credits:** "$200 in free compute included"; "Sign up for a free trial - no credit card required". Free credits are used before paid credits and are "not available for GPU sandboxes"; expiry is shown in the wallet ("See breakdown and expiration"), terms not on the pages read (UNVERIFIED). Startup programme: "up to $50k in credits".
**Tier gates:** organisation tiers by verification and top-up: Tier 1 (email verified) 10 vCPU / 10 GiB / 30 GiB; Tier 2 (card linked, "$25 top-up") 100 / 200 GiB / 300 GiB; Tier 3 ("$500 top-up") 250 / 500 / 2,000 GiB; Tier 4 ("$2000 top-up every 30 days") 500 / 1,000 / 5,000 GiB. Spot GPU sandboxes need Tier 2+; network restrictions depend on tier. SSO, audit logs, larger limits and BYOC: Enterprise ("Contact Sales").
**Limits that act like prices:** compute pool per tier (above); sandbox creation per minute 300 / 400 / 500 / 600 (Tier 1-4); general API requests per minute 10,000 / 20,000 / 40,000 / 50,000.
**Idle / hidden costs:** Started (and creating/starting/stopping/pausing) bills vCPU + RAM + disk. Stopped: "Billed for reserved disk only." Paused (VM sandboxes): "Billed for reserved disk only. The preserved memory state is not billed." Archived (container sandboxes): "Not billed." Deleted: not billed, but "Snapshots created from sandbox remain billed for storage." Auto-stop intervals exist to end idle running sandboxes.
**Price history (last 12 months):** no change found in compute rates: the Wayback snapshot of 2025-12-14 (http://web.archive.org/web/20251214071644/https://www.daytona.io/pricing) shows the same vCPU "$0.0504/h", memory "$0.0162/h", storage "$0.000108/h" with "5 GB Free", and "$200 in free compute". The Windows, macOS and GPU price lists and the Enterprise "SSO, audit logs, or BYOC" line do not appear in that snapshot, so they were added after it (VERIFIED by comparison). Intermediate snapshots not checked.

## Sources
1. https://github.com/daytonaio/daytona (README, 2026-12-08)
2. https://raw.githubusercontent.com/daytonaio/daytona/v0.190.0/LICENSE (2026-12-08)
3. https://www.daytona.io/docs/en/sandboxes.md (2026-12-08)
4. https://www.daytona.io/docs/en/limits.md (2026-12-08)
5. https://www.daytona.io/docs/en/mcp.md (2026-12-08)
6. https://www.daytona.io/pricing (2026-12-08)
7. https://www.daytona.io/docs/en/billing.md (2026-12-08)
