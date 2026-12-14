---
title: Hugging Face Hub
layer: L9
also_layers: []
role: model
operated_by: provider-managed
license: proprietary
maturity: GA (docs read 2026-12-08, https://huggingface.co/docs/hub/index)
vendor: Hugging Face
---
# Hugging Face Hub
The Hugging Face Hub is a hosted platform where the community publishes model checkpoints, datasets and demo apps ("Spaces"). It is the main public distribution point for open model weights. It is NOT an inference service: running models on Hugging Face infrastructure is a separate product, see [HF Inference Providers](hf-inference-providers.md) (L7). It is also not a model family; it hosts many families (Llama, Qwen, Gemma, DeepSeek and others).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md) (distribution of artifacts)
- Hosts: [safetensors](safetensors.md), [GGUF](gguf.md) files, [LoRA adapters](lora-adapters.md), [quantised weights](quantization-formats.md)
- Consumed by: [vLLM](vllm.md), [SGLang](sglang.md), [llama.cpp](llama-cpp.md), [Ollama](ollama.md), [MLX-LM](mlx-lm.md)
- Alternatives (same layer): none placed yet; vendor-run download sites are plain text only.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Model hosting | "Model Hub" hosts community model checkpoints for storage, discovery and sharing | VERIFIED | https://huggingface.co/docs/hub/models-the-hub (2026-12-08) |
| Client access | Download via the `huggingface_hub` library, Transformers, or "over 15 integrated libraries" | VERIFIED | https://huggingface.co/docs/hub/models-the-hub (2026-12-08) |
| Storage backend | Repos are git-based; large binary files stored via the Xet backend (docs section "Xet: our Storage Backend") | VERIFIED | https://huggingface.co/docs/hub/xet/index (2026-12-08) |
| Gated models | Authors can enable access requests (automatic or manual approval); requests are granted to individual users, not organisations; requester username/email shared with the author unless opted out | VERIFIED | https://huggingface.co/docs/hub/models-gated (2026-12-08) |
| Model cards | Documented section "Model Cards" in the nav; content details not read | VERIFIED (existence only) | https://huggingface.co/docs/hub/index (2026-12-08) |
| Other content | Datasets, Spaces, Storage Buckets, Jobs, Agents docs sections | VERIFIED | https://huggingface.co/docs/hub/index (2026-12-08) |
| Safetensors as default format | Not checked on a Hub page in this session | UNVERIFIED | https://huggingface.co/docs/hub/index (2026-12-08) |
| Production serving | Hub docs point to Inference Providers and Inference Endpoints | VERIFIED | https://huggingface.co/docs/hub/models-the-hub (2026-12-08) |

## Limits and gotchas
- Licences are per repository and set by the author; the Hub does not make a model open. Gated models need an account and approval.
- "Gated" is about access, not licence; read the licence on each model card.
- Pricing, storage limits and rate limits exist (docs pages "Storage Limits", "Rate Limits"); figures not read.

## Run it locally?
The Hub itself is a hosted service. You use it to fetch weights and then run them locally with an L8 engine. Enterprise self-hosting: unknown.

## Pricing
Checked 2026-12-08 · pricing page: https://huggingface.co/pricing
Model weights on the Hub: the licence is set per repository by the author (see each model card); the Hub itself is free to browse, download and (within storage limits) publish public repos. Paid meters are seats, storage and compute.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| PRO account | personal seat: more storage, $2 compute credits, ZeroGPU quota | "$9 /month" | per user per month | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Team seat | organization seat: SSO (SAML & OIDC), Storage Regions, Audit Logs, Resource Groups, analytics | "$20 /month per user" | per user per month | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Enterprise seat | org seat with SCIM, highest rate limits, annual commitments | "$500 /month per user" (page also says "Talk to sales", "Managed billing with annual commitments") | per user per month | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Storage, public repositories | TB of stored files (egress and CDN included) | Base $12 / TB / month; 50TB+ $10 / TB / month (-20%); 200TB+ $9 / TB / month (-25%); 500TB+ $8 / TB / month (-33%) | per TB-month; "Need more than 500TB? Contact sales" | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Storage, private repositories | TB of stored files | Base $18 / TB / month; 50TB+ $16; 200TB+ $14; 500TB+ $12 (all per TB per month) | per TB-month | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Spaces / Jobs hardware: CPU Basic | demo app hosting (2 vCPU, 16 GB) | FREE | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Spaces / Jobs hardware: CPU Upgrade | 8 vCPU, 32 GB | $0.03 / hour ($22 / month as listed) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Spaces / Jobs hardware: Nvidia T4 - small | GPU, 16 GB VRAM | $0.40 / hour ($288 / month as listed) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Spaces / Jobs hardware: Nvidia A10G - small | GPU, 24 GB VRAM | $1.00 / hour ($720 / month as listed) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Spaces / Jobs hardware: Nvidia A100 - large | GPU, 80 GB VRAM | $2.50 / hour ($1,800 / month as listed) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Spaces / Jobs hardware: 1x Nvidia RTX PRO 6000 | GPU, 96 GB VRAM | $2.75 / hour ($1,980 / month as listed) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Spaces / Jobs hardware: ZeroGPU | shared dynamic GPU, up to 96 GB (Nvidia RTX Pro 6000 Blackwell) | FREE (quota; PRO "8× ZeroGPU quota"; usage beyond quota can be paid with compute credits) | quota | VERIFIED | https://huggingface.co/pricing and https://huggingface.co/docs/inference-providers/pricing.md (2026-12-08) |
| Inference Endpoints: NVIDIA T4, 1 GPU | dedicated model serving (see [TGI](tgi.md)) | $0.50 / hour ($360 / month as listed) | per hour while running | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Inference Endpoints: NVIDIA L4, 1 GPU | dedicated serving, 24 GB | $0.80 / hour ($576 / month) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Inference Endpoints: NVIDIA A100, 1 GPU | dedicated serving, 80 GB | $2.50 / hour ($1,800 / month) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Inference Endpoints: NVIDIA H200, 1 GPU | dedicated serving, 141 GB | $5.00 / hour ($3,600 / month) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Inference Endpoints: CPU Intel Sapphire Rapids, 1 vCPU / 2GB | CPU serving | $0.03 / hour ($24 / month) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Inference Providers token usage | pass-through provider inference | provider rates, no markup; credits $2.00 for PRO, $2.00 per seat for Team/Enterprise | see [HF Inference Providers](hf-inference-providers.md) | VERIFIED | https://huggingface.co/docs/inference-providers/pricing.md (2026-12-08) |
Page quirk: the Spaces table lists the "1x Nvidia L40S" row with accelerator text "Nvidia L4" and 48 GB VRAM; read as listed, not corrected. Hourly vs monthly: "monthly price" figures are the page's own numbers (e.g. $0.40 x 720 hours = $288, CALCULATED check: matches).

**Modifiers:** Storage volume discounts (-20% / -25% / -33% at 50TB / 200TB / 500TB); Enterprise annual commitments ("Managed billing with annual commitments"). Spot vs on-demand: not listed; Spaces "Custom" hardware is "on demand". Endpoint scale-to-zero billing: not read on this page (UNVERIFIED).
**Free tier and credits:** Free account: CPU Basic Spaces and ZeroGPU free; free users have no included Inference Providers credits. PRO includes "$2 of included inference credits monthly", usable for Inference Endpoints, upgraded Spaces hardware and Jobs ([HF Inference Providers](hf-inference-providers.md) pricing page). Free-tier storage cap: not stated on the pricing page (UNVERIFIED).
**Tier gates:** Team: SSO (SAML & OIDC), Storage Regions (data location control), Audit Logs, Resource Groups, repository analytics, advanced auth policies. Enterprise: SCIM provisioning, "Highest storage, bandwidth, and API rate limits", legal and compliance processes, dedicated support. PRO: 10x private and 2x public storage capacity, Spaces Dev Mode.
**Limits that act like prices:** Storage capacity multiples (PRO 10x private / 2x public) and API rate limits rise with the plan; absolute numbers are on docs pages not read (UNVERIFIED).
**Idle / hidden costs:** Spaces on upgraded hardware and Inference Endpoints bill per hour while allocated; a 24/7 T4 endpoint is $360 / month at the listed rate. Storage is billed per TB-month of stored files whether or not downloaded; "Egress and CDN included at no extra cost".
**Price history (last 12 months):** 2025-12-08 -> 2026-12-08 | Enterprise seat: "Starting at $50 per user per month" -> "$500 /month per user" (tenfold); PRO "Subscribe for $9 per month" and Team "$20 per user per month" unchanged; PRO inference credits then described as "20× included inference credits", now "$2 of included inference credits monthly" | VERIFIED-ARCHIVE https://web.archive.org/web/20251208114936/https://huggingface.co/pricing (read by the area lead 2026-12-08) vs live page. Intermediate dates not pinned (digests change almost daily). Related change seen on the Inference Providers page: free-user monthly credit of $0.10 (Dec 2025) is gone now (see [HF Inference Providers](hf-inference-providers.md)).

## Sources
- https://huggingface.co/docs/hub/index (accessed 2026-12-08)
- https://huggingface.co/docs/hub/models-the-hub (accessed 2026-12-08)
- https://huggingface.co/docs/hub/models-gated (accessed 2026-12-08; read via the hub-docs GitHub source of the same page)
- https://huggingface.co/docs/hub/xet/index (accessed 2026-12-08)
- https://huggingface.co/pricing (accessed 2026-12-08)
- https://huggingface.co/docs/inference-providers/pricing.md (accessed 2026-12-08)
- https://web.archive.org/web/20251208114936/https://huggingface.co/pricing (Wayback snapshot 2025-12-08, accessed 2026-12-08)
