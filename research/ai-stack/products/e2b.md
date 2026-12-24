---
title: E2B
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source runtime (Apache-2.0) + proprietary cloud service
maturity: GA (cloud, usage-based billing; docs read 2026-12-08, https://docs.e2b.dev/billing.md)
vendor: e2b
---
# E2B

E2B runs isolated Linux sandboxes in which an agent executes code, commands and file operations. It is operated by E2B as a hosted cloud (provider-managed), and the same backend is open source and can be run on your own hardware (self-hosted). The page is one entry with `operated_by: hybrid`: the cloud is a paid service, the runtime is Apache-2.0. E2B is NOT an agent framework, not an LLM host and not a general container platform; it is a place for an agent's tool calls to run. It is also not a browser service (see [Browserbase](browserbase.md)).

Name/ownership note (checked 2026-12-08): the self-host repo that older material calls `e2b-dev/infra` now redirects to `e2b-dev/runtime` (GitHub API returns "Moved Permanently" for the old name). The slug stays `e2b`.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: [Firecracker](firecracker.md) microVMs on KVM hosts (see [L13 Driver / OS / container](../layers/l13-driver-os-container.md))
- Deploys to: E2B Cloud; one Linux host via Docker Compose ("Embed"); Terraform for GCP/AWS/Azure; Kubernetes manifest
- Speaks: own SDKs (JavaScript/TypeScript, Python), REST/Connect RPC; MCP via a gateway ([MCP](mcp.md))
- Alternatives (same layer): [Daytona](daytona.md), [Modal](modal.md) sandboxes

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Isolation | One Firecracker microVM per sandbox, own cgroup and network namespace, per-sandbox nftables egress firewall with domain allow/deny lists | VERIFIED | https://raw.githubusercontent.com/e2b-dev/infra/main/README.md (2026-12-08) |
| How it starts | A sandbox is a restored snapshot (memory pages loaded lazily via userfaultfd, copy-on-write root disk); pause saves memory and filesystem, fork starts up to 100 sandboxes from a live one | VERIFIED | same README, 2026-12-08 |
| Session length | Max continuous runtime: Hobby 1 h, Pro 24 h, Enterprise custom; resets on pause/resume; default timeout 5 min; paused sandboxes kept indefinitely unless retention set | VERIFIED | https://docs.e2b.dev/faq/sandbox-lifetime.md (2026-12-08) |
| Concurrency, rates, price | Hobby 10 concurrent, 1 create/s, $0 + $100 one-time credit; Pro $150/month, 100 concurrent (add-ons of 500 slots for $500/month, up to 1,100), 5 create/s; default 2 vCPU / 512 MiB; per-second billing; 429 + Retry-After on API limits | VERIFIED | https://docs.e2b.dev/billing.md (2026-12-08) |
| SDKs | JavaScript/TypeScript and Python SDKs plus CLI (repo e2b-dev/E2B); in-VM `envd` API for processes, PTY, files, watchers, port forwarding | VERIFIED | https://github.com/e2b-dev/E2B ; runtime README (2026-12-08) |
| Self-host | Runtime repo is Apache-2.0 (GitHub license field); Embed = single KVM Linux host, one machine by design; multi-node production is sold as an Enterprise deployment in the customer's cloud | VERIFIED | https://github.com/e2b-dev/runtime (2026-12-08) |
| MCP | Official `e2b-dev/mcp-server` (code interpreter for Claude Desktop) is marked Deprecated, no longer maintained. Separately, an MCP gateway runs inside sandboxes exposing 200+ servers from the Docker MCP Catalog | VERIFIED | https://raw.githubusercontent.com/e2b-dev/mcp-server/main/README.md ; https://docs.e2b.dev/mcp-gateway.md (2026-12-08) |
| Volumes, secrets, identity | Persistent volumes outliving sandboxes; secrets (10 per project Hobby, 100 Pro); workload identity tokens | VERIFIED | runtime README; billing page (2026-12-08) |

## Limits and gotchas
- Default timeout action is `kill`, which destroys state; set `onTimeout: 'pause'` to keep it.
- 24 h cap is per continuous run, not per sandbox lifetime; pausing resets it.
- Embed is single-node; horizontal scale needs the Enterprise route (statement from the README, no pricing found).
- Runtime needs Linux with KVM, so it does not run on macOS or most nested-virt-less VMs.
- Do not mix up the many third-party "E2B MCP" projects with the e2b-dev one.
- Self-host feature parity with the cloud: unknown.

## Run it locally?
Yes, on a Linux host with KVM: `docker compose up` with the Embed compose file from the runtime repo. Apple-silicon laptops and hosts without KVM are not supported by the README's requirements.

## Pricing
Checked 2026-12-08 · pricing page: https://e2b.dev/pricing (plan table: https://docs.e2b.dev/billing.md)
Licence: the sandbox runtime is open-source Apache-2.0 (free to self-host); prices below are for E2B's cloud. Model tokens billed at L7.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| vCPU-second | CPU while a sandbox is running | 1 vCPU "$0.000014/s"; 2 vCPU (default) "$0.000028/s"; 4 "$0.000056/s"; 6 "$0.000084/s"; 8 "$0.000112/s" = $0.000014 / vCPU-second | "We charge per second of a running sandbox"; no minimum shown | VERIFIED | https://e2b.dev/pricing (2026-12-08) |
| GiB-second of RAM | memory while running | 0.5 GiB (default) "$0.00000225/s"; 1 "$0.0000045/s"; 2 "$0.0000090/s"; 4 "$0.0000180/s"; 8 "$0.0000360/s" = $0.0000045 / GiB-second | per second | VERIFIED | same |
| disk | sandbox disk | 10 GiB Hobby "Free"; 20 GiB Pro "Free" | included | VERIFIED | same |
**Plan fees:** Hobby $0/month ("$100 (one-time)" credits); Pro "$150/month"; Enterprise custom ("starts at a $2,000/mo commit, 500 concurrent included"). Add-ons: SSO "$300/month" (Pro), extra concurrency "+500 sandboxes per pack ... $500/month", up to 1,100 on Pro. (https://e2b.dev/pricing and https://docs.e2b.dev/billing.md, 2026-12-08, VERIFIED)
**Default size and S1 formulas (CALCULATED):** default 2 vCPU + 0.5 GiB = 0.000028 + 0.00000225 = $0.00003025 / s = $0.1089 / hour (matches the page estimator's $109 for 1,000 hours). 1 vCPU + 2 GiB = 0.000014 + 0.000009 = $0.000023 / s = $0.0828 / hour.
**Modifiers:** no batch, spot or region modifier found. Compute rates are identical on Hobby and Pro; "Upgrading to the Pro tier does not grant additional credits. It only increases the limits".
**Free tier and credits:** "New users receive $100 in free credits to get started" (Hobby, one-time; Pro: "No additional credits"). Some accounts are asked for "a one-time $5 card payment" that is "non-refundable" (added as usage credits). Without a payment method: "your workspace is blocked once your credits run out."
**Tier gates:** max continuous runtime 1 hour (Hobby) / 24 hours (Pro) / custom; concurrent sandboxes 10 / 100 (up to 1,100 via add-ons) / 1,100+; creation rate 1 / 5 per second; max 8 vCPU and 8 GiB RAM on Hobby and Pro; SSO $300/month add-on on Pro, included on Enterprise; SCIM, BYOC, multi-day sessions: Enterprise.
**Limits that act like prices:** concurrency and the 1-hour Hobby runtime; monthly spend limit per project (project is blocked when reached); API rate limits 10 / 20 requests per second per endpoint (Hobby / Pro).
**Idle / hidden costs:** "You only pay while a sandbox is actively running. Once a sandbox is paused, killed or times out, compute billing stops immediately." Paused sandboxes are retained unlimited (Hobby, Pro, Enterprise) and no storage charge for paused sandboxes is listed on the pricing page (UNVERIFIED for any persistent-storage fee). A running-but-idle sandbox bills; use auto-pause. Charged "at the start of the month for the previous month's usage".
**Price history (last 12 months):** no change found (VERIFIED-ARCHIVE: raw Wayback snapshots 2025-12-06, 2026-03-08, 2026-06-06 and 2026-09-04 all show the same rates: 1 vCPU "$0.000014/s", 2 vCPU "$0.000028/s", 8 vCPU "$0.0001...", RAM "$0.0000045/GiB/s", Hobby "Free + Usage Costs" with "One-time $100 of usage in credits", Pro "$150 /mo + Usage Costs"). Snapshots: http://web.archive.org/web/20251206194823/https://e2b.dev/pricing , http://web.archive.org/web/20260308013817/https://e2b.dev/pricing , http://web.archive.org/web/20260606053328/https://e2b.dev/pricing , http://web.archive.org/web/20260904052328/https://e2b.dev/pricing . (Add-on prices were not compared.)

## Sources
1. https://github.com/e2b-dev/runtime (README, licence; accessed 2026-12-08)
2. https://docs.e2b.dev/billing.md (accessed 2026-12-08)
3. https://docs.e2b.dev/faq/sandbox-lifetime.md (accessed 2026-12-08)
4. https://docs.e2b.dev/mcp-gateway.md (accessed 2026-12-08)
5. https://github.com/e2b-dev/mcp-server (accessed 2026-12-08)
6. https://e2b.dev/pricing (accessed 2026-12-08)
7. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251206194823/https://e2b.dev/pricing ; http://web.archive.org/web/20260308013817/https://e2b.dev/pricing ; http://web.archive.org/web/20260606053328/https://e2b.dev/pricing ; http://web.archive.org/web/20260904052328/https://e2b.dev/pricing
