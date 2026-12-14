---
title: LoRA adapters (LoRA / PEFT)
layer: L9
also_layers: []
role: model
operated_by: local
license: open-source (PEFT library Apache-2.0; adapters inherit the base model's terms)
maturity: GA (PEFT library active; LoRA paper 2021; source: GitHub README, accessed 2026-12-08)
vendor: Hugging Face
---
# LoRA adapters (LoRA / PEFT)
A LoRA adapter is a small set of extra weights, trained on top of a frozen base model, that changes the model's behaviour (a style, a domain, a task). The technique is Low-Rank Adaptation (Hu et al., arXiv 2106.09685); QLoRA (arXiv 2305.14314) trains such adapters over a quantised base. The Hugging Face PEFT library is the usual way to train and load them, and inference servers can apply them at run time. An adapter is not a standalone model: it needs its matching base model, and it is a different thing from quantisation (see [Quantisation formats](quantization-formats.md)).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Runs on (trained with): [PyTorch](pytorch.md), PEFT, transformers; stored as [safetensors](safetensors.md) or as a [GGUF](gguf.md) adapter file
- Applied by: [vLLM](vllm.md), [SGLang](sglang.md), [llama.cpp](llama-cpp.md), [MLX-LM](mlx-lm.md) (fine-tuning)
- Alternatives (same layer): merged full-weight checkpoints ([safetensors](safetensors.md))

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Technique | LoRA: Low-Rank Adaptation of Large Language Models | VERIFIED (title) | https://arxiv.org/abs/2106.09685 (2026-12-08) |
| QLoRA | "QLoRA: Efficient Finetuning of Quantized LLMs" | VERIFIED (title) | https://arxiv.org/abs/2305.14314 (2026-12-08) |
| PEFT library | Apache-2.0; integrates with Transformers, Diffusers, Accelerate; supports LoRA plus other methods (soft prompts, IA3) | VERIFIED | https://github.com/huggingface/peft (2026-12-08) |
| Size | example: 19 MB checkpoint versus 11 GB full model (T0_3B); 0.1193% of parameters trained for Qwen2.5-3B-Instruct | VERIFIED | https://github.com/huggingface/peft (2026-12-08) |
| Multi-LoRA in vLLM | `--enable-lora` flag documented in vLLM docs; adapters served alongside the base model | VERIFIED (flag); details not read | https://docs.vllm.ai/en/latest/features/lora/ (2026-12-08) |
| Multi-LoRA in SGLang | LoRA page not retrieved | UNVERIFIED | https://github.com/sgl-project/sglang (2026-12-08) |
| LoRA in llama.cpp | `llama-server` accepts `--lora` (several, comma-separated), `--lora-scaled`, `--lora-init-without-apply` then `POST /lora-adapters` | VERIFIED | https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md (2026-12-08) |
| GGUF adapters | GGUF naming has a `LoRA` type; the spec's LoRA metadata section is still TODO | VERIFIED | https://github.com/ggml-org/ggml/blob/master/docs/gguf.md (2026-12-08) |
| Fine-tuning on Apple silicon | MLX-LM supports low-rank and full fine-tuning, including on quantised models | VERIFIED | https://github.com/ml-explore/mlx-lm (2026-12-08) |

## Limits and gotchas
- An adapter only works with its exact base model (and sometimes its quantisation); mismatches load but give bad output.
- PEFT adapters are not GGUF adapters; conversion is needed for llama.cpp.
- Servers cap the number of simultaneously loaded adapters and the rank; check each engine's limits.
- Licence: an adapter derived from a restricted base model inherits that model's terms.

## Run it locally?
Yes. Train with PEFT (QLoRA fits a 7B model on a 16 GB GPU per the PEFT README link), then load the adapter in vLLM, llama.cpp or your framework. A merged checkpoint is the fallback if the server lacks adapter support.

## Pricing
Checked 2026-12-08 · pricing page: none (technique; PEFT library licence https://github.com/huggingface/peft/blob/main/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| PEFT library | training/loading LoRA adapters | free; Apache License 2.0 (LICENSE file begins "Apache License Version 2.0, January 2004") | n/a | VERIFIED | https://raw.githubusercontent.com/huggingface/peft/HEAD/LICENSE, 2026-12-08 |
| Cost effect: adapter size | storage and training memory | per this wiki's own page: "19 MB checkpoint versus 11 GB full model (T0_3B)" and "0.1193% of parameters trained" (PEFT README); base-model weights still cost memory: "2 bytes per parameter" in bf16, "about 4-5GB at 4 bits" for 8B | per adapter | VERIFIED | https://github.com/huggingface/peft ; https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md, 2026-12-08 |

**Modifiers:** adapter licence: "an adapter derived from a restricted base model inherits that model's terms" (see Limits above; legal reading not verified).
**Free tier and credits:** n/a - free. Hosted fine-tuning is priced by each provider on its own page.
**Tier gates:** none.
**Limits that act like prices:** servers cap loaded adapters and rank (per page); none priced.
**Idle / hidden costs:** none beyond the GPU used for training/serving ([L14 Compute](../layers/l14-compute-infrastructure.md)).
**Price history (last 12 months):** n/a.

## Sources
- https://raw.githubusercontent.com/huggingface/peft/HEAD/LICENSE — accessed 2026-12-08
- https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md — accessed 2026-12-08
- https://github.com/huggingface/peft (accessed 2026-12-08)
- https://arxiv.org/abs/2106.09685 (accessed 2026-12-08)
- https://arxiv.org/abs/2305.14314 (accessed 2026-12-08)
- https://docs.vllm.ai/en/latest/features/lora/ (accessed 2026-12-08)
- https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md (accessed 2026-12-08)
