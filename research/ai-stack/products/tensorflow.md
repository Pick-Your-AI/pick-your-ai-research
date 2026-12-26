---
title: TensorFlow
layer: L10
also_layers: []
role: framework
operated_by: local
license: open-source (Apache-2.0)
maturity: GA (v2.22.0 published 2026-11-30 on GitHub releases; accessed 2026-12-08)
vendor: Google
---
# TensorFlow
TensorFlow is Google's machine-learning framework for training and running models as dataflow graphs, with a Python API (eager by default, `tf.function` for graphs) and a SavedModel export format. It runs in the user's process (operated_by: local). It is NOT Keras (Keras 3 is a separate multi-backend library that can use TensorFlow, JAX or PyTorch), and NOT LiteRT (formerly TensorFlow Lite, the on-device runtime, a separate product), and NOT TensorFlow Serving (an L8 server).

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: [XLA](xla.md) (optional), [CUDA](cuda.md), [cuDNN](cudnn.md), CPU, TPU
- Deploys to: TensorFlow Serving, LiteRT (plain text, separate products)
- Speaks: Python eager, `tf.function` graphs, SavedModel, Keras
- Alternatives (same layer): [PyTorch](pytorch.md), [JAX](jax.md), [MLX](mlx.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | training + inference | UNVERIFIED (background knowledge) | https://github.com/tensorflow/tensorflow/releases (2026-12-08, not fetched) |
| latest version | 2.22.0, published 2026-11-30 (GitHub releases API, read 2026-12-08). Previous: 2.21.0 on 2026-03-04 (SECONDARY) | VERIFIED (2.22.0) | https://github.com/tensorflow/tensorflow/releases (2026-12-08); https://developers.googleblog.com/whats-new-in-tensorflow-221/ (2026-12-08) |
| 2.21 changes | dropped Python 3.9; LiteRT moved from preview to production; lower-precision tf.lite ops (int8, int16x8 SQRT) | SECONDARY | https://www.marktechpost.com/2026/03/06/google-launches-tensorflow-2-21-and-litert-faster-gpu-performance-new-npu-acceleration-and-seamless-pytorch-edge-deployment-upgrades/ (2026-12-08) |
| support commitment | Google's 2.21 post says minor releases will be made as needed for dependency updates incl. new Python versions, and names TF.data, TensorFlow Serving, TensorBoard as covered | SECONDARY (secondhand summary) | https://developers.googleblog.com/whats-new-in-tensorflow-221/ (2026-12-08) |
| reduced investment | no official announcement of reduced investment found; the narrow commitment wording above suggests maintenance mode, but that is inference, status: unknown | UNVERIFIED | same |
| hardware backends | CPU, CUDA GPU, TPU (and XLA) | UNVERIFIED (background knowledge) | https://github.com/tensorflow/tensorflow |
| graph format in | Python eager, `tf.function`, SavedModel | UNVERIFIED (background knowledge) | https://github.com/tensorflow/tensorflow |
| license | Apache-2.0 | VERIFIED (GitHub repo licence metadata) | https://github.com/tensorflow/tensorflow (2026-12-08) |

## Limits and gotchas
- Release pace slowed to roughly one minor release per several months; do not assume new-feature investment.
- Native Windows GPU support ended after 2.10 (background knowledge, UNVERIFIED).
- On-device use goes through LiteRT, not this package.

## Run it locally?
Yes: `pip install tensorflow` (CPU or CUDA wheels). Keras 3 can run on other backends independent of TensorFlow.

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/tensorflow/tensorflow/blob/master/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | training and inference framework | free; "Apache License Version 2.0, January 2004" | n/a | VERIFIED | https://raw.githubusercontent.com/tensorflow/tensorflow/master/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed. Running it on Google TPUs is a different product: [Google Compute Engine](google-compute-engine.md).
**Tier gates:** none.
**Limits that act like prices:** none from the licence; you pay for hardware.
**Idle / hidden costs:** none from the software.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/tensorflow/tensorflow/master/LICENSE (read 2026-12-08, VERIFIED)
1. https://developers.googleblog.com/whats-new-in-tensorflow-221/ (search result, 2026-12-08)
2. https://www.marktechpost.com/2026/03/06/google-launches-tensorflow-2-21-and-litert-faster-gpu-performance-new-npu-acceleration-and-seamless-pytorch-edge-deployment-upgrades/ (SECONDARY)
3. https://www.gitclear.com/open_repos/tensorflow/tensorflow/release/v2.21.0 (SECONDARY)
4. https://github.com/tensorflow/tensorflow/releases (not fetched; UNVERIFIED)
