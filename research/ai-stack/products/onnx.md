---
title: ONNX (the format)
layer: L9
also_layers: []
role: model
operated_by: local
license: open-source (Apache-2.0)
maturity: GA (onnx 1.23.2 on PyPI, uploaded 2026-10-06; source: PyPI, accessed 2026-12-08)
vendor: onnx
---
# ONNX (the format)
ONNX (Open Neural Network Exchange) is an open file format for AI models: an extensible computation graph, a set of built-in operators and standard data types, covering deep learning and traditional ML. A model exported once can be loaded by many runtimes. It is used by model authors exporting from PyTorch or other frameworks, and by runtimes on the other side. It is the format, not an engine: ONNX Runtime (L10, [ONNX Runtime](onnx-runtime.md)) is a separate product that executes it. The project says it currently focuses on inference (scoring).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Runs on (read by): [ONNX Runtime](onnx-runtime.md) and other runtimes; commonly exported from [PyTorch](pytorch.md)
- Distributed via: [Hugging Face Hub](hugging-face-hub.md) and others
- Alternatives (same layer): [GGUF](gguf.md), [safetensors](safetensors.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What it stores | graph (nodes, operators), initialisers (weights) and metadata in a protobuf `ModelProto` | VERIFIED (graph model); protobuf per the safetensors README comparison | https://github.com/onnx/onnx (2026-12-08) |
| Operators | "definitions of built-in operators and standard data types" | VERIFIED | https://github.com/onnx/onnx (2026-12-08) |
| Opsets | operator sets are versioned `(domain, version)` pairs; a model declares them in `opset_import`; version must increase when an operator changes; vendor domains allowed | VERIFIED | https://github.com/onnx/onnx/blob/main/docs/Versioning.md (2026-12-08) |
| Latest opset | main-branch operator docs list operators "available since version" 27 or higher of the default domain; exact current maximum not extracted | VERIFIED (partial) | https://github.com/onnx/onnx/blob/main/docs/Operators.md (2026-12-08) |
| Latest release | onnx 1.23.2, uploaded to PyPI 2026-10-06 | VERIFIED | https://pypi.org/pypi/onnx/json (2026-12-08) |
| Quantisation | handled by tooling and operators (for example QuantizeLinear); no single scheme in the format | UNVERIFIED here | n/a |
| Governance | trademark rules point to the Linux Foundation; LF AI & Data hosting not read here | SECONDARY / UNVERIFIED | https://github.com/onnx/onnx (2026-12-08) |
| Safety | no pickle; protobuf data, but external-data and custom-operator domains mean untrusted models still deserve care | UNVERIFIED (judgement) | n/a |

## Limits and gotchas
- Protobuf files have a 2 GB limit per message; large models use external data files (general knowledge, not rechecked here).
- A model is only portable up to the operators the target runtime implements; custom domains break portability.
- Not the usual format for LLM serving: LLM engines mostly use safetensors or GGUF.
- ONNX Runtime GenAI and exporters are separate projects; do not credit them to this page.

## Run it locally?
Yes, via a runtime. `pip install onnx` gives the Python package for building, checking and converting models (`onnx.checker`, version converter); `pip install onnxruntime` runs them.

## Pricing
Checked 2026-12-08 · pricing page: none (free open standard; licence https://github.com/onnx/onnx/blob/main/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| ONNX format and library | model interchange format | free; Apache License 2.0 (LICENSE file begins "Apache License Version 2.0, January 2004") | n/a | VERIFIED | https://raw.githubusercontent.com/onnx/onnx/HEAD/LICENSE, 2026-12-08 |
| Cost effect | portability to many runtimes; memory still set by weight dtype ("2 bytes per parameter" in bf16; "about 4-5GB at 4 bits" for an 8B model, per Transformers docs) | per parameter | VERIFIED | https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md, 2026-12-08 |

**Modifiers:** n/a.
**Free tier and credits:** n/a - free.
**Tier gates:** none.
**Limits that act like prices:** none.
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a.

## Sources
- https://raw.githubusercontent.com/onnx/onnx/HEAD/LICENSE — accessed 2026-12-08
- https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/quantization/overview.md — accessed 2026-12-08
- https://github.com/onnx/onnx (README, accessed 2026-12-08)
- https://github.com/onnx/onnx/blob/main/docs/Versioning.md (accessed 2026-12-08)
- https://github.com/onnx/onnx/blob/main/docs/Operators.md (accessed 2026-12-08)
- https://pypi.org/pypi/onnx/json (accessed 2026-12-08)
- https://onnx.ai/ (not fetched; UNVERIFIED)
