---
title: Modal
layer: L14
also_layers: [L5]
role: compute
operated_by: provider-managed
license: proprietary
maturity: GA (docs and pricing pages live and current, accessed 2026-12-08; Windows Sandboxes marked Alpha, Sidecars and Proxies marked Beta in docs nav)
vendor: Modal Labs
---
# Modal

Modal is a serverless compute platform run by Modal Labs. You write Python (JavaScript and Go SDKs exist for Sandboxes), decorate a function with the hardware you want, such as `@app.function(gpu="H100:8")`, and Modal runs it in containers it manages, billed per second. It also offers Sandboxes (isolated environments for running untrusted or LLM-generated code), hosted Model APIs, and training products. It is not a bare-VM rental (compare [Lambda Cloud](lambda-cloud.md)) and not a Kubernetes distribution; you do not manage machines.

## Where it sits
- Layer: [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md); also [L5 Tools and services](../layers/l5-tools-services.md) through the Sandboxes API (agent code execution)
- Runs on: [NVIDIA H100/H200](nvidia-h100.md), [NVIDIA Blackwell](nvidia-blackwell.md) (B200, B300) and older NVIDIA GPUs; isolation uses [gVisor](gvisor.md) or microVMs
- Deploys to: customer Python functions, web endpoints, container images
- Alternatives (same layer): [RunPod](runpod.md), [Lambda Cloud](lambda-cloud.md); for the sandbox role at L5: [E2B](e2b.md), [Daytona](daytona.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Billing unit | Pricing page is titled "Pay per second for GPUs and CPUs"; current rates are on that page (not copied here) | VERIFIED | https://modal.com/pricing (2026-12-08) |
| GPU types | gpu= values: T4, L4, A10, L40S, A100 (40/80 GB), RTX-PRO-6000, H100, H200, B200, B300 | VERIFIED | https://modal.com/docs/guide/gpu (2026-12-08) |
| GPU count | Up to 8 GPUs per container for B300, B200, H200, H100, A100, L4, T4, L40S; A10 up to 4; all on one physical machine; more than 2 GPUs usually means longer waits | VERIFIED | https://modal.com/docs/guide/gpu (2026-12-08) |
| Sandboxes (L5 role) | "isolated environments for executing untrusted code on Modal, running as gVisor containers or hardware-virtualized microVMs"; `modal.Sandbox.create` with SDKs for Python, JavaScript, Go | VERIFIED | https://modal.com/docs/guide/sandbox (2026-12-08) |
| Isolation model (platform) | Security page: each container runs in its own sandbox, isolated from the host, "using primitives like gVisor or microVMs" | VERIFIED | https://modal.com/docs/guide/security (2026-12-08) |
| CUDA requirement | B300 requires CUDA 13.1+ in the image | VERIFIED | https://modal.com/docs/guide/gpu (2026-12-08) |
| Other products | Model APIs (hosted open-weight models), Training (including multi-node and a Tinker-compatible API, Beta), Multi-node clusters, Volumes, Queues, Dicts | VERIFIED (docs nav) | https://modal.com/docs/guide/sandbox (2026-12-08) |

## Limits and gotchas
- Modal's runtime is its own: code runs inside Modal-defined Apps and Functions, so porting from or to a plain VM means changing code structure.
- Which sandbox type (gVisor vs microVM) applies to which product or feature is not spelled out on the pages read; GPU Sandboxes behaviour unread.
- Multi-GPU requests (more than 2 per container) queue longer, per docs.
- The Modal platform is closed; only client SDKs are open.
- Pricing, free credits and volume discounts were not captured here; use the pricing page.

## Run it locally?
No for the platform (hosted only). Functions are plain Python and can be run locally by calling them directly, and the Python client can be installed locally, but GPUs, Sandboxes and scaling run only in Modal's cloud.

## Pricing
Checked 2026-12-08 · pricing page: https://modal.com/pricing (proprietary platform; client SDKs open)

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| GPU-second, B300 | GPU time of a Function container (load time + processing + idle keep-alive) | $0.002497 / sec (= $8.99 / h CALCULATED: 0.002497 × 3600) | per second; no minimum usage time | VERIFIED | https://modal.com/pricing (2026-12-08) |
| GPU-second, B200 | same | $0.002081 / sec (= $7.49 / h CALCULATED) | per second | VERIFIED | same |
| GPU-second, H200 SXM | same | $0.001386 / sec (= $4.99 / h CALCULATED) | per second | VERIFIED | same |
| GPU-second, H100 SXM5 | same | $0.001192 / sec (= $4.29 / h CALCULATED: 0.001192 × 3600 = 4.2912) | per second | VERIFIED | same |
| GPU-second, RTX PRO 6000 | same | $0.000942 / sec | per second | VERIFIED | same |
| GPU-second, A100 80 GB / 40 GB | same | $0.000747 / sec / $0.000608 / sec | per second | VERIFIED | same |
| GPU-second, L40S / A10 / L4 / T4 | same | $0.000553 / $0.000275 / $0.000206 / $0.000150 per sec | per second | VERIFIED | same |
| CPU core-second (physical core = 2 vCPU) | CPU actually used, billed separately from the GPU | $0.0000131 / core / sec | "minimum of 0.125 cores per container"; billed on max(request, usage) | VERIFIED | same |
| Memory GiB-second | RAM actually used, billed separately from the GPU | $0.00000222 / GiB / sec | "minimum of 128 MiB per container"; billed on max(request, usage) | VERIFIED | same |
| Sandbox CPU core-second (non-preemptible) | CPU of a Sandbox | $0.00003942 / core / sec | min 0.125 core | VERIFIED | same |
| Sandbox memory GiB-second (non-preemptible) | RAM of a Sandbox | $0.00000667 / GiB / sec | min 128 MiB | VERIFIED | same |
| Sandbox GPU | GPU of a Sandbox | "See standard pricing" (the GPU rates above) | per second | VERIFIED | same |
| Volumes GiB-month | stored data on Modal Volumes | $0.09 / GiB / mo, "includes 1 TiB / mo free" | monthly | VERIFIED | same |
| Network egress GiB | data leaving Modal | $0.04 / GiB; "See plan for included usage / mo" | per GiB | VERIFIED | same |
| Model APIs tokens (separate product, e.g. GLM 5.4) | LLM tokens | Prompt $1.40, cached prompt $0.26, completion $4.40 per 1M tokens (many other models listed on page) | per token | VERIFIED | same |
| Plan fee | workspace seat/features | Starter $0 + compute / month; Team $250 + compute / month; Enterprise "Custom" | monthly | VERIFIED | same |

**Modifiers:** Region selection "1.15 - 1.75x base prices" (all plans). Non-preemptible execution "3x base prices" (all plans); Sandboxes are billed at non-preemptible rates "of 3x list price" for CPU and memory (0.0000131 × 3 = 0.0000393, page shows 0.00003942). Functions are preemptible by default ("interruptions are rare"). Model APIs: cached prompt tokens priced lower than prompt (e.g. GLM 5.4 $0.26 vs $1.40). No batch/spot GPU discount found on the page; no reserved GPU price on the page.
**Free tier and credits:** Starter "$30 / month free credits"; Team "$100 / month free credits"; Enterprise "Custom". Included usage covers compute (Functions and Sandboxes; CPU, memory, GPU) and Volumes up to 1 TiB; "It does not apply to Model APIs" (tokens billed from first request, effective September 1, 2026). Startup credit grants and academic grants ("up to $10k free compute credits") by application; committed spend usable via AWS and GCP marketplace (Enterprise).
**Tier gates:** Starter: up to 3 seats, 250 containers, 10 GPU concurrency, 1 TiB/mo egress, 1 day log retention, 5 deployed crons, no custom domains, no rollbacks, no static IP proxy, no SSO. Team: unlimited seats, 10,000 containers, 50 GPU concurrency, 10 TiB/mo egress, 30 days logs, SSO and SCIM, static IP proxy, environment-level budgets. Enterprise: audit logs, HIPAA, Okta SSO, private Slack support, 100 TiB/mo egress, "Higher GPU concurrency", volume-based discounts (contact sales).
**Limits that act like prices:** GPU concurrency cap (10 / 50 / custom) and container caps (250 / 10,000 / custom) by plan; docs say more than 2 GPUs per container usually means longer waits. Workspace budgets can cap spend (Team and up per feature table; page also mentions spend limits).
**Idle / hidden costs:** "Modal bills you during application load time and during the time your container is processing inputs. By default, we keep containers alive for 60 seconds after the last inputs before we shut them down, which we also bill for." (configurable; scale-to-zero then costs nothing). CPU and memory are charged on top of GPU. Egress beyond the plan allowance $0.04 / GiB. Volumes above 1 TiB $0.09 / GiB / mo.
**Price history (last 12 months):** 2025-12-07 snapshot (https://web.archive.org/web/20251207092211/https://modal.com/pricing, VERIFIED-ARCHIVE) listed H100 $0.001097 / sec, H200 $0.001261, B200 $0.001736, A100 80 GB $0.000694, A100 40 GB $0.000583, L40S $0.000542, A10 $0.000306, L4 $0.000222, T4 $0.000164, CPU $0.0000131, memory $0.00000222 (unchanged); no B300 or RTX PRO 6000 listed; Starter "100 containers", Team "1000 containers"; startup grants "up to $25k". Now: H100 +8.7% (CALCULATED: 0.001192 / 0.001097 − 1), H200 +9.9%, B200 +19.9%, A100 80 GB +7.6%, A10 −10.1%, L4 −7.2%, T4 −8.5%; container caps raised to 250 / 10,000; Model APIs tokens excluded from free credits from 2026-09-01. Snapshots at 20260308, 20260608, 20260908 not fetched, so date of each change is unknown.

## Sources
- https://modal.com/pricing (read 2026-12-08, VERIFIED, pricing tables, plans, FAQ)
- https://web.archive.org/web/20251207092211/https://modal.com/pricing (read 2026-12-08, VERIFIED-ARCHIVE, 2025-12-07 snapshot)
- https://modal.com/docs/guide/sandbox (read 2026-12-08, VERIFIED)
- https://modal.com/docs/guide/security (read 2026-12-08, VERIFIED)
- https://modal.com/docs/guide/gpu (read 2026-12-08, VERIFIED)
- https://modal.com/pricing (read 2026-12-08, VERIFIED for page title only)
