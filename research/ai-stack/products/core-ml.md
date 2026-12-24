---
title: Core ML
layer: L10
also_layers: []
role: framework
operated_by: local
license: proprietary (Core ML framework); coremltools is open-source (BSD-3-Clause)
maturity: GA (part of Apple OS releases; coremltools 9.0 released 2025-11-10 per PyPI mirror; accessed 2026-12-08)
vendor: Apple
---
# Core ML
Core ML is Apple's on-device machine-learning framework, shipped inside iOS, iPadOS, macOS, watchOS, tvOS and visionOS. Apps load a compiled model (`.mlpackage` or `.mlmodel`, compiled to `.mlmodelc`) and Core ML schedules it across CPU, GPU and Neural Engine. It runs in the app's process (operated_by: local). It is NOT a training framework for large models, not [MLX](mlx.md) (Apple's open array framework), and the converter coremltools is a separate open-source Python package, not the runtime.

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: [Apple silicon](apple-silicon.md) (CPU, GPU via [Metal](metal.md), Neural Engine)
- Deploys to: Apple devices; also used as a delegate by [ExecuTorch](executorch.md) and an execution provider in [ONNX Runtime](onnx-runtime.md)
- Speaks: `.mlpackage` / `.mlmodel`; PyTorch and TensorFlow models are converted with coremltools
- Alternatives (same layer): [ExecuTorch](executorch.md), [ONNX Runtime](onnx-runtime.md), [MLX](mlx.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | inference-only (limited on-device personalisation) | UNVERIFIED (background knowledge) | https://developer.apple.com/documentation/coreml (2026-12-08, not read) |
| hardware backends | CPU, GPU, Neural Engine, chosen by Core ML at load time | UNVERIFIED (background knowledge) | https://developer.apple.com/machine-learning/core-ml |
| graph format in | `.mlpackage` (ML Program) and `.mlmodel` (neural network) | UNVERIFIED | https://developer.apple.com/documentation/coreml |
| conversion | coremltools converts PyTorch and TensorFlow models; described by Apple as a Python package for converting third-party models | SECONDARY | https://developer.apple.com/documentation/updates/coreml.md (2026-12-08) |
| coremltools version | 9.0 listed as latest, PyPI date 2025-11-10; added Python 3.13 support (third-party wiki); no 2026 release found, so a newer one is unconfirmed | SECONDARY | https://simple-repository.app.cern.ch/project/coremltools (2026-12-08) |
| coremltools 8 | added compression techniques | SECONDARY | https://developer.apple.com/documentation/updates/coreml.md |
| runtime version | tied to OS release; latest Core ML version number: unknown | UNVERIFIED | https://developer.apple.com/documentation/updates/coreml.md |
| license | runtime proprietary (Apple OS framework); coremltools BSD-3-Clause, latest GitHub release 9.0 published 2025-11-10 | VERIFIED (coremltools licence + release via GitHub API); runtime licence UNVERIFIED | https://github.com/apple/coremltools (2026-12-08) |

## Limits and gotchas
- Apple platforms only; models must be converted, and unsupported PyTorch ops fail conversion.
- The scheduler decides whether the Neural Engine is used; developers can restrict compute units but cannot force the ANE.
- No source for a Core ML deprecation was found; status is GA as far as this session could check.

## Run it locally?
Yes on a Mac or Apple device, with Xcode or `coremltools` (`pip install coremltools`). Conversion can run on Linux, but prediction needs macOS.

## Pricing
Checked 2026-12-08 · pricing page: https://developer.apple.com/programs/
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence): Core ML runtime | on-device inference inside an app | no separate charge; ships with Apple OS/Xcode (proprietary; licence text not read) | n/a | UNVERIFIED | https://developer.apple.com/documentation/coreml (not read) |
| none (software licence): coremltools | model conversion (PyTorch/TensorFlow to Core ML) | free; BSD-3-Clause (licence verified on the repo, see Capabilities row "license") | n/a | VERIFIED | https://github.com/apple/coremltools (2026-12-08) |
| Apple Developer Program membership | right to distribute apps (including Core ML apps) on the App Store / TestFlight | "$99 annual membership" | per membership year | VERIFIED | https://developer.apple.com/programs/ (2026-12-08) |
| Apple Developer Enterprise Program | private in-house distribution to employees | "Apple Developer Enterprise Program ($299/year)" | per year; eligibility restricted to organisations needing private distribution | VERIFIED | https://developer.apple.com/programs/ (2026-12-08) |

**Modifiers:** none for the framework. Fee waivers (nonprofit, education): not stated on the page read; UNVERIFIED.
**Free tier and credits:** framework and coremltools cost nothing; running your own app on your own device needs no paid membership (not verified on this page).
**Tier gates:** App Store distribution, TestFlight and "code-level technical support from Apple experts" are listed under the $99 membership; private enterprise distribution needs the $299 programme.
**Limits that act like prices:** Platform lock-in: Core ML is proprietary and runs only on Apple platforms; prediction needs macOS/iOS-family OS, so inference cannot be moved to Linux servers without re-exporting to another runtime ([ONNX Runtime](onnx-runtime.md), [ExecuTorch](executorch.md)).
**Idle / hidden costs:** annual membership renews per year; App Store commission terms are separate and not read.
**Price history (last 12 months):** not checked (Wayback did not connect from this host).

## Sources
1. https://developer.apple.com/documentation/updates/coreml.md (search result, 2026-12-08)
5. https://developer.apple.com/programs/ (read 2026-12-08, VERIFIED)
2. https://simple-repository.app.cern.ch/project/coremltools (SECONDARY)
3. https://github.com/apple/coremltools/releases (search result; 2026 entries not found)
4. https://developer.apple.com/documentation/coreml (listed, not read)
