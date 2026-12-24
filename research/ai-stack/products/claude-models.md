---
title: Claude models (Anthropic)
layer: L9
also_layers: []
role: model
operated_by: provider-managed
license: proprietary
maturity: GA (current lineup per vendor docs, 2026-12-08)
vendor: Anthropic
---
# Claude models (Anthropic)
Claude is Anthropic's family of large language models. Weights are not published; you reach the models only through APIs. The family is NOT the service that serves it: the HTTP service is the [Anthropic API](anthropic-api.md) (L7), and chat products are [Claude apps](claude-apps.md) (L1).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Served by: [Anthropic API](anthropic-api.md), [Amazon Bedrock](amazon-bedrock.md), [Vertex AI](vertex-ai.md), [Azure AI Foundry Models](azure-ai-foundry-models.md)
- Used by: [Claude apps](claude-apps.md)
- Alternatives (same layer): [GPT](gpt-models.md), [Gemini](gemini-models.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Current generation | Claude Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 | VERIFIED | https://docs.claude.com/en/docs/about-claude/models/overview (2026-12-08) |
| API model ids | `claude-fable-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5` | VERIFIED | same, 2026-12-08 |
| Context / output | 1M tokens context, 128K max output on all four | VERIFIED | same, 2026-12-08 |
| Modalities | Text and image input, text output; vision and tool use | VERIFIED | same, 2026-12-08 |
| Pricing (per MTok in/out) | Fable 5.2 $8/$40; Opus 5.5 $4/$20; Sonnet 5.5 $2/$10; Haiku 5.5 from $0.10/$0.50 | VERIFIED | same, 2026-12-08 |
| Knowledge cutoff | Jun 2026 (reliable and training) | VERIFIED | same, 2026-12-08 |
| Where served | Claude API, Amazon Bedrock (e.g. `anthropic.claude-opus-5-5`), Google Cloud (Google or Anthropic managed), Microsoft Foundry, Claude Platform on AWS | VERIFIED | same, 2026-12-08 |
| Open weights? | No; no weights listed on the models page (absence only) | VERIFIED (absence) | same, 2026-12-08 |

## Limits and gotchas
- Other listed models: Claude Mythos 5.2 / 5.1 / 5, Fable 5.1 / 5, Opus 5 to 4, Sonnet 5 to 4, Haiku 4.5. Older ones may be deprecated; check the deprecations page (not read).
- Earliest retirement for current models: not sooner than Sep 22, 2027 (Opus 5.5), Sep 28, 2027 (Sonnet 5.5), Oct 7, 2027 (Haiku 5.5), Nov 9, 2027 (Fable 5.2).
- Mythos models appear in the table; their access terms are unknown (not read).
- Model ids differ per cloud (Bedrock Fable id has a `global.` prefix).

## Run it locally?
No. No weights are distributed; use the API or a cloud marketplace.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.claude.com/en/docs/about-claude/pricing

Proprietary weights: the licence is the Anthropic terms of service; no weights are distributed, so the price is the token price. Full modifier list lives on [Claude API](anthropic-api.md) (not repeated). Rates below are Claude API global routing.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| input / output tokens - Claude Fable 5.2 | prompt / generation | $8 / 1M input tokens; $40 / 1M output tokens; cache hit $0.20 / 1M | per token | VERIFIED | https://docs.claude.com/en/docs/about-claude/pricing (2026-12-08) |
| input / output tokens - Claude Opus 5.5 | prompt / generation | $4 / 1M input tokens; $20 / 1M output tokens; cache hit $0.20 / 1M | per token | VERIFIED | same |
| input / output tokens - Claude Sonnet 5.5 | prompt / generation | $2 / 1M input tokens; $10 / 1M output tokens; cache hit $0.10 / 1M | per token | VERIFIED | same |
| input / output tokens - Claude Haiku 5.5 | prompt / generation | $0.10 / 1M input tokens; $0.50 / 1M output tokens for prompts up to 100,000 tokens; $0.50 / $2.50 over 100,000 tokens | per request | VERIFIED | same |

**Modifiers:** batch 50 percent off; 5-minute cache write 1.25x, 1-hour 2x; US-only inference (`inference_geo: "us"`) 1.1x; fast mode on Fable 5.2 ($16 / $80 per 1M) and Opus 5.5 ($8 / $40 per 1M) - see [Claude API](anthropic-api.md). Same models on Bedrock / Vertex / Foundry are priced by those clouds (regional endpoints +10 percent premium over global).
**Free tier and credits:** none for the models themselves; "The Claude API has no free tier". VERIFIED.
**Tier gates:** Claude Mythos models are "limited availability" for organizations verified through Anthropic's verification programs. VERIFIED.
**Limits that act like prices:** rate-limit tiers and monthly spend caps - see [Claude API](anthropic-api.md).
**Idle / hidden costs:** newer tokenizer (Claude 4.7 and later) "produces approximately 30% more tokens for the same text" than earlier models; tool-use system prompts add 286 tokens on the 5.5 models. VERIFIED.
**Price history (last 12 months):** Sonnet 5 introductory $2 / $10 became standard (planned $3 / $15 rise on 2026-09-01 cancelled), per the current page; Opus 5.5 ($4 / $20) is listed below Opus 5 ($5 / $25). VERIFIED-ARCHIVE (https://platform.claude.com/docs/en/about-claude/pricing, input / output per 1M): 2025-12-09 | Opus 4.5 $5 / $25, Sonnet 4.5 $3 / $15, Haiku 4.5 $1 / $5 (no 4.6 yet) | http://web.archive.org/web/20251209001552/https://platform.claude.com/docs/en/about-claude/pricing ; 2026-03-08 | Opus 4.6 $5 / $25 and Sonnet 4.6 $3 / $15 listed, same rates as 4.5 | http://web.archive.org/web/20260308001328/https://platform.claude.com/docs/en/about-claude/pricing ; 2026-06-08 snapshot is a shell with no prices (not determinable); 2026-09-09 | Fable 5.1 $10 / $50, Opus 5 $5 / $25, Sonnet 5 $2 / $10 (introductory price made standard; the $3 / $15 rise on 2026-09-01 did not occur), Haiku 4.5 $1 / $5 | http://web.archive.org/web/20260909000250/https://platform.claude.com/docs/en/about-claude/pricing . Opus 5.5, Sonnet 5.5 and Haiku 5.5 were not listed on 2026-09-09; listing date between 2026-09-09 and 2026-12-08 not determinable. See [Claude API](anthropic-api.md).

## Sources
- https://docs.claude.com/en/docs/about-claude/models/overview (accessed 2026-12-08)
- http://web.archive.org/web/20251209001552/https://platform.claude.com/docs/en/about-claude/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308001328/https://platform.claude.com/docs/en/about-claude/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909000250/https://platform.claude.com/docs/en/about-claude/pricing (Wayback, accessed 2026-12-08)
- https://docs.claude.com/en/docs/about-claude/pricing (accessed 2026-12-08)
