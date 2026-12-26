---
title: Llama models (Meta)
layer: L9
also_layers: []
role: model
operated_by: hybrid
license: open-weight (Llama community licences, per version; "other" on Hugging Face)
maturity: unknown for new releases; Llama brand appears superseded by Muse on Meta's site (2026-12-08)
vendor: Meta
---
# Llama models (Meta)
Llama is Meta's family of downloadable (open-weight) language models, released 2023 to 2025 under Meta's own community licences. It is the weights, not an API or app. As of 2026-12-08 Meta's developer site leads with a newer "Muse" lineup, so Llama may no longer be Meta's current line.

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Distributed via: [Hugging Face Hub](hugging-face-hub.md) (gated, `meta-llama` org)
- Loaded by (L8): [vLLM](vllm.md), [llama.cpp](llama-cpp.md), [Ollama](ollama.md)
- Alternatives (same layer): [Gemma](gemma.md), [Qwen](qwen.md), [Mistral](mistral-models.md), [DeepSeek](deepseek-models.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Llama generations (repo table) | Llama 2 (Jul 2023), 3 (Apr 2024), 3.1 (Jul 2024, 8B/70B/405B, 128K), 3.2 (1B, 3B) and later rows | VERIFIED | https://github.com/meta-llama/llama-models (2026-12-08) |
| Latest Llama on Hugging Face | Llama-4-Scout-17B-16E and Llama-4-Maverick-17B-128E, created Apr 2025; no newer meta-llama model seen in a 6-item list sorted by last modified (partial check) | VERIFIED (API listing) | https://huggingface.co/api/models?author=meta-llama (2026-12-08) |
| Newer Meta lineup | Meta's site lists Muse Wonder, Muse Spark 1.1 to 1.3, Muse Ember, Muse Spark Open, Muse Glimmer; Llama only under "Llama Docs" | VERIFIED | https://www.llama.com/ (2026-12-08) |
| Open-weight Muse | Muse Spark Open (816B total, 42B active per repo name), described as "the most capable US open-weight model to date"; licence tag "other" | MARKETING (description); VERIFIED (repo) | https://www.llama.com/ ; https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B (2026-12-08) |
| Licence | Llama community licence per version (Llama 2/3/3.1/3.2 linked in repo); HF tag "other" for Llama 4 | VERIFIED | https://github.com/meta-llama/llama-models (2026-12-08) |
| Meta open-weight policy 2026 | No explicit policy statement found; unknown | UNVERIFIED | https://www.llama.com/ (2026-12-08) |

## Limits and gotchas
- Not an OSI open-source licence: Meta's community licence plus an acceptable use policy apply; terms not re-read here.
- Hugging Face downloads of Meta models need an approved access request (gating).
- Most Muse models appear to be API-only via Meta Model API; only Muse Spark Open and Glimmer are listed as open or on Hugging Face.
- Context length for Llama 4 and exact Muse terms: unknown.

## Run it locally?
Yes for Llama weights (small sizes on a laptop with [Ollama](ollama.md); Maverick-class needs a multi-GPU server). Muse Spark Open at 816B needs a large cluster, though community GGUF/MLX quants exist.

## Pricing
Checked 2026-12-08 · pricing page: https://www.llama.com/llama4/license/ (the licence is the price; weights are free to download under it)

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| licence - Llama 4 (Scout 17B-16E, Maverick 17B-128E, Llama Guard 4, Prompt Guard 2) | right to use, reproduce, distribute, modify | "Llama 4 Community License" (custom, not OSI open source); free of charge; Hugging Face tag `license:other` | none unless thresholds below | VERIFIED | https://www.llama.com/llama4/license/ (accessed 2026-12-08); https://huggingface.co/api/models?author=meta-llama&sort=lastModified |
| licence - Llama 3 / 3.1 era repos on the Hub | same | tags `license:llama3`, `license:llama3.1` (separate community licences; text not read) | n/a | UNVERIFIED (tags only) | HF API, same |
| MAU threshold | scale of your products | "If, on the Llama 4 version release date, the monthly active users of the products or services made available by or for Licensee, or Licensee's affiliates, is greater than 700 million monthly active users in the preceding calendar month, you must request a license from Meta, which Meta may grant to you in its sole discretion, and you are not authorized to exercise any of the rights under this Agreement unless or until Meta otherwise expressly grants you such rights." | one-time test at the version release date | VERIFIED | https://www.llama.com/llama4/license/ |
| hosted tokens - Llama 3.1 8B / Llama 3.3 70B on GroqCloud | prompt / generated | "ContactSales" (marked Enterprise) | n/a | VERIFIED | https://console.groq.com/docs/models (accessed 2026-12-08) |
| hosted tokens - Meta Muse Spark Open on Fireworks | prompt / cached / generated | `$1.25 / $0.15 / $4.25` per 1M tokens | per token | VERIFIED | https://fireworks.ai/pricing (accessed 2026-12-08) |
| hosted tokens - Muse Spark Open 816B A42B on Together AI | prompt / cached / generated | `$1.25 / $0.15 / $4.25` per 1M tokens | per token | VERIFIED | https://www.together.ai/pricing (accessed 2026-12-08) |
| hosted tokens - Llama 4 Maverick / Scout serverless | prompt / generated | not in the serverless tables read on Together or Fireworks today | n/a | UNVERIFIED | same |
| fine-tuning tokens - Llama 3.1 8B / 3.3 70B / 4 Scout / 4 Maverick (LoRA SFT / DPO) on Together AI | training tokens | `$0.34 / $0.84`, `$2.03 / $5.08`, `$2.10 / $5.25`, `$5.60 / $14.00` per 1M tokens (minimum charge `$4.00`, `$4.00`, `$6.00`, `$16.00`) | per 1M tokens, per-job minimum | VERIFIED | https://www.together.ai/pricing |

**Modifiers:** Hosted modifiers (cache, batch, priority) are on the hosts' pages: [Groq](groqcloud.md), [Together](together-ai.md), [Fireworks](fireworks-ai.md). Quantised copies (the Hub lists a FP8 Maverick repo) cut VRAM, not licence terms. Muse Spark Open (Meta's newer open model on the same hosts) has its own licence, not read here (UNVERIFIED).

**Free tier and credits:** weights free; some repos are gated on the Hub (accept the licence first; gating status per repo not checked).

**Tier gates:** licence terms, verbatim from the Llama 4 Community License page:
- Naming: "(B) prominently display 'Built with Llama' on a related website, user interface, blogpost, about page, or product documentation. If you use the Llama Materials or any outputs or results of the Llama Materials to create, train, fine tune, or otherwise improve an AI model, which is distributed or made available, you shall also include 'Llama' at the beginning of any such AI model name."
- Copy of the agreement must accompany redistributed materials; keep the notice "Llama 4 is licensed under the Llama 4 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved."
- Acceptable-use: "Your use of the Llama Materials must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama Materials (available at https://developer.meta.com/ai/llama4/use-policy), which is hereby incorporated by reference" (the AUP text itself was not read).
- 700-million-MAU clause as quoted in the table. No revenue threshold found in the sections read. Any other clauses (e.g. geographic or multimodal restrictions, termination, litigation) were not read in full - UNVERIFIED.

**Limits that act like prices:** none for weights. A licence breach can end rights under the agreement (clause not read in full, UNVERIFIED).

**Idle / hidden costs:** self-hosting GPU cost ([L14](../layers/l14-compute-infrastructure.md)); Llama 4 Maverick is 17B active parameters across 128 experts (repo name), so total weights are much larger than 17B and VRAM is set by total parameters, not active ones.

**Price history (last 12 months):** not checked (see report). The newest `meta-llama` repos on the Hub were last modified 2025-11-12 or earlier (HF API, 2026-12-08) - no newer Llama licence appeared in that listing.

## Sources
- https://www.llama.com/ (accessed 2026-12-08)
- https://github.com/meta-llama/llama-models (accessed 2026-12-08)
- https://huggingface.co/api/models?author=meta-llama&sort=lastModified (accessed 2026-12-08)
- https://huggingface.co/api/models?search=Muse-Spark-Open (accessed 2026-12-08)
- https://www.llama.com/llama4/license/ (accessed 2026-12-08)
