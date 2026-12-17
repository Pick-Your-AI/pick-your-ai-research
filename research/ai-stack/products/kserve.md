---
title: KServe
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (Apache-2.0; GitHub licence metadata, 2026-12-08)
maturity: GA (v0.21.0, 2026-09-25; 0.x versioning)
vendor: kserve (CNCF)
---
# KServe
KServe is a standardised, distributed generative and predictive AI inference platform for Kubernetes. Platform teams install it into a cluster and declare models as `InferenceService` resources; KServe creates the serving pods, routing and autoscaling. It is a serving control layer and runtime catalogue, not a fast engine of its own for LLMs: its LLM runtimes use vLLM (or llm-d) underneath. The README calls it a CNCF incubating project.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Wraps (same layer): [vLLM](vllm.md) (LLM runtime)
- Runs on: [Kubernetes](kubernetes.md), [PyTorch](pytorch.md), [ONNX Runtime](onnx-runtime.md)
- Deploys to: [Kubernetes](kubernetes.md) (Knative serverless or raw deployment)
- Speaks: [OpenAI-compatible API](openai-compatible-api.md) for LLMs; the v2 predict protocol (also used by Triton) for predictive models
- Alternatives (same layer): [Ray Serve](ray-serve.md), [Triton](triton-inference-server.md), [Dynamo](nvidia-dynamo.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Scope | Generative and predictive inference on Kubernetes; multi-framework (TensorFlow, PyTorch, scikit-learn, XGBoost, ONNX) | VERIFIED | https://github.com/kserve/kserve (README), 2026-12-08 |
| LLM backends | vLLM and llm-d; Hugging Face runtime uses vLLM by default and falls back to the Hugging Face backend for unsupported models | VERIFIED / SECONDARY | README; https://kserve.github.io/website/docs/model-serving/generative-inference/overview (search listing), 2026-12-08 |
| API | OpenAI-compatible inference protocol (`/v1/completions`, `/v1/chat/completions`) | VERIFIED | README; search summary of KServe docs, 2026-12-08 |
| Scheduling / memory | Model caching, KV-cache offloading to CPU/disk, request-based autoscaling | VERIFIED | README, 2026-12-08 |
| Predictive features | Scale-to-zero, canary rollouts, InferenceGraph, explainers, drift detection | VERIFIED | README, 2026-12-08 |
| Install modes | Standard Kubernetes, Knative serverless, optional ModelMesh | VERIFIED | README, 2026-12-08 |
| CNCF status | Incubating project | VERIFIED | README, 2026-12-08 |
| Latest release | v0.21.0, 2026-09-25 | VERIFIED | https://api.github.com/repos/kserve/kserve/releases/latest, 2026-12-08 |

## Limits and gotchas
- Needs a Kubernetes cluster; the standard install lacks canary and scale-to-zero (those need Knative).
- Multi-GPU/multi-node LLM parallelism comes from the underlying engine; not detailed in sources read.
- Weight formats depend on the runtime: unknown at KServe level.

## Run it locally?
Yes, via the quick install on a local Kubernetes cluster (kind/minikube style) per the quickstart guide, but GPU LLM serving needs a GPU-capable cluster.

## Pricing
Checked 2026-12-08 · pricing page: none (free open source; licence file https://github.com/kserve/kserve/blob/master/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| KServe software | Kubernetes model-serving control plane | free; Apache License 2.0 (LICENSE file begins "Apache License Version 2.0, January 2004"); CNCF incubating project | n/a | VERIFIED | https://raw.githubusercontent.com/kserve/kserve/HEAD/LICENSE, 2026-12-08 |
| Kubernetes cluster + GPU nodes | the real cost | set by your cloud/on-prem; see [L14 Compute](../layers/l14-compute-infrastructure.md) | per node-hour | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |
| Managed KServe in vendor platforms | hosted/supported distributions | not looked up; no price verified | n/a | UNVERIFIED | n/a |

**Modifiers:** none.
**Free tier and credits:** n/a - free software.
**Tier gates:** none in the open-source project; vendor distributions may gate support (UNVERIFIED).
**Limits that act like prices:** none.
**Idle / hidden costs:** cluster control plane and idle nodes bill at the provider's rate; scale-to-zero needs Knative (per page) and can cut idle GPU cost.
**Price history (last 12 months):** n/a (no price).

## Sources
- https://raw.githubusercontent.com/kserve/kserve/HEAD/LICENSE — accessed 2026-12-08
- https://github.com/kserve/kserve (README) — 2026-12-08
- https://kserve.github.io/website/ (linked; runtime overview seen only as search listing) — 2026-12-08
- https://api.github.com/repos/kserve/kserve/releases/latest — 2026-12-08
