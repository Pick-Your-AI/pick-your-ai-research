---
title: safetensors
layer: L9
also_layers: []
role: model
operated_by: local
license: open-source (Apache-2.0)
maturity: GA (de facto default weight format on Hugging Face; audit published 2023-05-23; latest release unknown, GitHub API rate-limited on 2026-12-08)
vendor: Hugging Face
---
# safetensors
safetensors is a simple file format, with Rust and Python libraries, for storing tensors safely and quickly. Hugging Face created it to replace Python `pickle` (the PyTorch default), which can execute arbitrary code when a downloaded file is loaded. You use it by saving or loading `.safetensors` files, either directly or via libraries such as transformers; most open-weight checkpoints on the Hub ship in it. It is a container for weights only: not a runtime, not a graph format (that is ONNX) and not a quantisation scheme.

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Runs on (written/read with): [PyTorch](pytorch.md) and other framework bindings; read by servers such as [vLLM](vllm.md), [SGLang](sglang.md), [TGI](tgi.md), [MLX-LM](mlx-lm.md)
- Distributed via: [Hugging Face Hub](hugging-face-hub.md)
- Alternatives (same layer): [GGUF](gguf.md), [ONNX](onnx.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Purpose | store tensors safely (as opposed to pickle) and still fast, zero-copy | VERIFIED | https://github.com/huggingface/safetensors (2026-12-08) |
| Header layout | 8 bytes little-endian u64 `N`; N bytes of UTF-8 JSON header (dtype, shape, `data_offsets` per tensor; optional string-only `__metadata__`); then one byte buffer | VERIFIED | same (2026-12-08) |
| Anti-polyglot rule | the byte buffer must be fully indexed with no holes | VERIFIED | same (2026-12-08) |
| Lazy loading | can read one tensor without scanning the file; layout control | VERIFIED (project's own comparison) | same (2026-12-08) |
| Dtypes | supports bfloat16 and fp8 natively; sub-byte dtypes need non-traditional APIs | VERIFIED | same (2026-12-08) |
| Security audit | external audit by Trail of Bits, commissioned by Hugging Face with EleutherAI and Stability AI; blog dated 2023-05-23 | VERIFIED (blog; PDF not read) | https://huggingface.co/blog/safetensors-security-audit (2026-12-08) |
| Licence | Apache-2.0 | VERIFIED | https://github.com/huggingface/safetensors (2026-12-08) |
| Quantisation | no scheme of its own; stores whatever dtypes/packed tensors the producer writes | VERIFIED (by format definition) | https://github.com/huggingface/safetensors (2026-12-08) |

## Limits and gotchas
- Safe against code execution, not against bad numbers: NaN and Inf values are not checked.
- Little flexibility by design: no custom code, no graph, no tokenizer; those travel in separate files (config.json, tokenizer files).
- Duplicate JSON keys are disallowed but not every parser enforces it.
- The repo appears to be moving to a `safetensors` GitHub organisation (README clone URL); the old path still serves the README.
- The comparison table is the maintainer's own, "personal and probably biased" view.

## Run it locally?
Yes: `pip install safetensors`, then `safe_open` / `save_file`. Nothing to serve; load the files with a framework or inference server.

## Pricing
Checked 2026-12-08 · pricing page: none (free file format; licence https://github.com/huggingface/safetensors/blob/main/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| safetensors library/format | tensor file format | free; Apache License 2.0 (LICENSE file begins "Apache License Version 2.0, January 2004") | n/a | VERIFIED | https://raw.githubusercontent.com/huggingface/safetensors/HEAD/LICENSE, 2026-12-08 |
| Cost effect: weight memory | memory for weights is set by dtype, not by the format | "Models are usually loaded in bf16, which takes 2 bytes per parameter. An 8B model needs about 16GB for its weights in bf16, about 8GB at 8 bits, and about 4–5GB at 4 bits." | per parameter | VERIFIED | https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md, 2026-12-08 |

**Modifiers:** n/a. Weights' own licence applies to the content ([L9 Model artifact](../layers/l9-model-artifact.md)).
**Free tier and credits:** n/a - free.
**Tier gates:** none.
**Limits that act like prices:** none.
**Idle / hidden costs:** none (storage of files is billed by wherever you host them).
**Price history (last 12 months):** n/a.

## Sources
- https://raw.githubusercontent.com/huggingface/safetensors/HEAD/LICENSE — accessed 2026-12-08
- https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md — accessed 2026-12-08
- https://github.com/huggingface/safetensors (README, accessed 2026-12-08)
- https://huggingface.co/blog/safetensors-security-audit (accessed 2026-12-08)
- https://huggingface.co/docs/safetensors/index (fetched; content not parsed)
