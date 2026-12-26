---
title: Ray Serve (incl. Ray Serve LLM)
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (Apache-2.0; GitHub licence metadata of ray-project/ray, 2026-12-08)
maturity: GA (Ray 2.61.0, 2026-12-05)
vendor: ray-project (Anyscale; PyTorch Foundation)
---
# Ray Serve (incl. Ray Serve LLM)
Ray Serve is the model-serving library of the Ray distributed-compute framework, created by Anyscale. Teams deploy Python "deployments" onto a Ray cluster and scale them across machines. Ray Serve LLM (`ray.serve.llm`) is a layer on top that serves LLMs through an engine, today vLLM, with an OpenAI-compatible app builder. It is not an inference engine itself and not a managed service (Anyscale's hosted offering is separate).

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Wraps (same layer): [vLLM](vllm.md) (engine); SGLang integration is documented per the SGLang README ([SGLang](sglang.md))
- Runs on: [PyTorch](pytorch.md), [CUDA](cuda.md)
- Deploys to: [Kubernetes](kubernetes.md) (Ray clusters), VMs
- Speaks: [OpenAI-compatible API](openai-compatible-api.md)
- Alternatives (same layer): [KServe](kserve.md), [Dynamo](nvidia-dynamo.md), [Triton](triton-inference-server.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Scope | General Python model-serving on Ray; model composition and autoscaling (from background knowledge) | UNVERIFIED | https://docs.ray.io/en/latest/serve/index.html (not fetched) |
| LLM entry point | `build_openai_app` creates an OpenAI-compatible Serve app from `llm_configs`; endpoint at `/v1` | VERIFIED (`build_openai_app` documented on the page) | https://docs.ray.io/en/latest/serve/llm/index.html, 2026-12-08 |
| Engine | vLLM; most `vllm serve` engine_kwargs pass through `engine_kwargs` | VERIFIED (page live, documents vLLM compatibility) | https://docs.ray.io/en/latest/serve/llm/user-guides/vllm-compatibility.html (search listing), 2026-12-08 |
| SGLang | Ray Serve is listed with a user guide for SGLang deployment | SECONDARY | https://github.com/sgl-project/sglang (README ecosystem table), 2026-12-08 |
| Multi-GPU / multi-node | Via Ray placement groups and engine parallelism; details not read | UNVERIFIED | unknown |
| Weight formats / quantisation | Inherited from the engine (vLLM); unknown at Ray level | UNVERIFIED | unknown |
| Foundation | Ray joined the PyTorch Foundation (announced 2025-10-22) alongside vLLM and PyTorch | SECONDARY | https://www.linuxfoundation.org/press/pytorch-foundation-welcomes-ray-to-deliver-a-unified-open-source-ai-compute-stack, 2026-12-08 |
| Latest release | Ray 2.61.0, 2026-12-05 | VERIFIED | https://api.github.com/repos/ray-project/ray/releases/latest, 2026-12-08 |

## Limits and gotchas
- Needs a Ray cluster; adds operational weight versus running `vllm serve` directly.
- API shape of `build_openai_app` (dict versus `LLMServingArgs`) differs across Ray versions per docs listings.
- Triton's release notes warn Ray and vLLM hosts must not be exposed to untrusted networks.
- Prefix caching, batching and quantisation features come from vLLM, not Ray.

## Run it locally?
Yes: `pip install "ray[serve,llm]"` plus vLLM (versions per the overview page: ray>=2.43.0, vllm>=0.7.2 at the time of that page) and a local GPU; a single-node Ray runs on a laptop for non-LLM work.

## Pricing
Checked 2026-12-08 · pricing page: https://www.anyscale.com/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Ray Serve (open source) | the serving library itself | free; Apache-2.0 (LICENSE of ray-project/ray: "Apache License Version 2.0, January 2004") | n/a | VERIFIED | https://raw.githubusercontent.com/ray-project/ray/master/LICENSE, 2026-12-08 |
| Anyscale instance-hour, CPU only (Hosted) | compute for Ray clusters running Serve | "AC 0.0135 /hr" | "bills users on their consumption via Anyscale Credits (ACs) on a per minute basis" | VERIFIED | https://www.anyscale.com/pricing, 2026-12-08 |
| Anyscale instance-hour, NVIDIA T4 | GPU compute | "AC 0.5682 /hr" | per minute | VERIFIED | same |
| Anyscale instance-hour, NVIDIA L4 | GPU compute | "AC 0.9542 /hr" | per minute | VERIFIED | same |
| Anyscale instance-hour, NVIDIA A10G | GPU compute | "AC 1.3635 /hr" | per minute | VERIFIED | same |
| Anyscale instance-hour, NVIDIA A100 | GPU compute | "AC 4.9591 /hr" | per minute | VERIFIED | same |
| Anyscale instance-hour, H/B/GB GPU families | GPU compute | "Contact Us" | n/a | VERIFIED | same |

**Modifiers:** The page has Hosted and BYOC (Bring Your Own Cloud) compute-cost toggles; only the table above was read (assumed Hosted, the default view; BYOC rates UNVERIFIED). Committed contracts: "Unlock volume discounts and other benefits that scales with your usage" - "Talk to Sales", no rates published. The conversion of 1 Anyscale Credit (AC) to USD is not stated on the page text read (the page has an "AC / $" display toggle); do not treat AC as USD without checking - UNVERIFIED.
**Free tier and credits:** "Get started with $100 credit"; also "$500 in Credits for KubeRay" banner and "KubeRay Connect now available with free trial" (details UNVERIFIED). Expiry not stated.
**Tier gates:** Hosted: "Limited Regions", "Business hours only" support, 5 case submissions, monthly credit-card invoices. BYOC: any cloud/region and on-prem, VMs or K8s, 24x7 enterprise SLAs, unlimited cases, invoicing via Anyscale or AWS/Azure/GCP marketplace.
**Limits that act like prices:** none found; "no monthly fixed fees".
**Idle / hidden costs:** instance-hours bill while a cluster runs; in BYOC you additionally pay your cloud provider (see [L14 Compute](../layers/l14-compute-infrastructure.md)). No per-token meter: self-hosted Ray Serve's real cost is the GPU.
**Price history (last 12 months):** Ray itself is Apache-2.0 software (no price); for Anyscale's hosted platform (https://www.anyscale.com/pricing) VERIFIED-ARCHIVE hourly Anyscale Credits (AC) per instance: 2025-11-15 (closest capture to 2025-12-08, three weeks earlier) | CPU only AC 0.0642 /hr, T4 0.5261, L4 0.8835, A10G 1.2625, A100 4.5918, H100 8.6000, H200 79.1200 | http://web.archive.org/web/20251115022124/https://www.anyscale.com/pricing -> 2026-03-04 | CPU only 0.0135 (-79%, CALCULATED 0.0135 / 0.0642 = 0.21), T4 0.5682, L4 0.9542, A10G 1.3635, A100 4.9591, H100 9.2880, H200 10.6812 (H200 -86%, 10.6812 / 79.12 = 0.135; T4, L4, A10G, A100, H100 each +8%, CALCULATED e.g. 1.3635 / 1.2625 = 1.080) | http://web.archive.org/web/20260304081138/https://www.anyscale.com/pricing -> 2026-07-08 and 2026-09-14 | same T4 / L4 / A10G / A100 / CPU rates as 2026-03-04; H100 and H200 replaced by "NVIDIA H/B/GB GPU families: Contact Us"; "Bring your own compute" row no longer shown | http://web.archive.org/web/20260708145029/https://www.anyscale.com/pricing , http://web.archive.org/web/20260914111230/https://www.anyscale.com/pricing . The change in AC rates happened between 2025-11-15 and 2026-03-04; the H100/H200 move to contact-sales happened between 2026-03-04 and 2026-07-08. The "$100 credit" welcome offer ("Get started with $100 in Anyscale Credits") appears on every capture. The dollar value of one AC was not stated in the text read.

## Sources
- https://www.anyscale.com/pricing — accessed 2026-12-08
- http://web.archive.org/web/20251115022124/https://www.anyscale.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260304081138/https://www.anyscale.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260708145029/https://www.anyscale.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260914111230/https://www.anyscale.com/pricing (Wayback, accessed 2026-12-08)
- https://raw.githubusercontent.com/ray-project/ray/master/LICENSE — accessed 2026-12-08
- https://docs.ray.io/en/latest/serve/llm/index.html — 2026-12-08 (replaces the older .../serve/llm/overview.html, which now returns 404)
- https://docs.ray.io/en/latest/serve/llm/user-guides/vllm-compatibility.html — 2026-12-08
- https://docs.ray.io/en/latest/serve/index.html (returns 200; content not read)
- https://www.linuxfoundation.org/press/pytorch-foundation-welcomes-ray-to-deliver-a-unified-open-source-ai-compute-stack — 2026-12-08
- https://api.github.com/repos/ray-project/ray/releases/latest — 2026-12-08
