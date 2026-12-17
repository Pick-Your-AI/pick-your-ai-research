---
title: WebGPU (and WGSL)
layer: L12
also_layers: []
role: runtime
operated_by: local
license: open standard (W3C), royalty-free patent policy
maturity: W3C Candidate Recommendation Draft, 16 November 2026 (https://www.w3.org/TR/webgpu/, read 2026-12-08)
vendor: W3C GPU for the Web Working Group
---
# WebGPU (and WGSL)
WebGPU is a W3C API that gives web pages and native programs access to the GPU for rendering and general compute. WGSL (WebGPU Shading Language) is its shader language. Implementations include Dawn (Chromium), wgpu (Rust, used by Firefox) and WebKit's. It is a runtime interface, not an ML framework; libraries such as ONNX Runtime Web, Transformers.js and WebLLM build on it.

## Where it sits
- Layer: [L12 GPU runtime and compiler](../layers/l12-gpu-runtime-compiler.md)
- Runs on: native graphics APIs (Direct3D 12, Metal, Vulkan) via browser or Dawn/wgpu
- Used by: [ONNX Runtime](onnx-runtime.md) (Web, WebGPU EP), Transformers.js, WebLLM
- Alternatives (same layer): [Vulkan](vulkan.md), [OpenCL](opencl.md), [SYCL and oneAPI](sycl-oneapi.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Spec status | W3C Candidate Recommendation Draft dated 16 November 2026 (this version: https://www.w3.org/TR/2026/CRD-webgpu-20261116/); not yet a W3C Recommendation | VERIFIED | https://www.w3.org/TR/webgpu/ (2026-12-08) |
| CR entry | W3C invited implementations (CR) in Nov 2024 for WebGPU and WGSL | SECONDARY | https://www.w3.org/news/2024/w3c-invites-implementations-of-webgpu (2026-12-08) |
| Browsers | Chrome/Edge (since 2023), Firefox 141 on Windows (2025-07-22), Safari 26 (Sept 2025); Firefox on macOS ARM64 from 145 | SECONDARY | https://web.dev/blog/webgpu-supported-major-browsers (2026-12-08) |
| Shader language | WGSL; compute shaders, workgroup memory, atomics | SECONDARY | https://gpuweb.github.io/gpuweb/ (2026-12-08, listed) |
| Implementations | Dawn and wgpu | SECONDARY | https://en.wikipedia.org/wiki/WebGPU (2026-12-08) |
| AI use | ONNX Runtime Web has a WebGPU execution provider (listed in the ORT EP docs, VERIFIED); Transformers.js and WebLLM use not individually checked (UNVERIFIED) | VERIFIED / UNVERIFIED | https://onnxruntime.ai/docs/execution-providers/ (2026-12-08) |

## Limits and gotchas
- No standard matrix/tensor-core access; subgroup and other features are optional extensions and vary by browser.
- Linux and Android coverage in Firefox was still pending in sources read; check current status.
- Memory limits, browser sandbox and shader-compile latency apply.

## Run it locally?
Yes, in a current browser (check `navigator.gpu`) or natively through Dawn or wgpu.

## Pricing
Checked 2026-12-08 · pricing page: none (open web standard); policy: https://www.w3.org/policies/patent-policy/
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (standard) | browser/native GPU API for web apps | free; W3C Patent Policy: "assure that Specifications produced under this policy can be implemented on a Royalty-Free (RF) basis" | n/a | VERIFIED (policy text; that WebGPU is covered by it was not checked on its spec page) | https://www.w3.org/policies/patent-policy/ (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed.
**Tier gates:** none.
**Limits that act like prices:** availability depends on the browser and OS shipping an implementation; no fee, but no guaranteed GPU access either.
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a (no price).

## Sources
- https://www.w3.org/policies/patent-policy/ (read 2026-12-08, VERIFIED)
1. https://www.w3.org/TR/webgpu/ (accessed 2026-12-08)
2. https://gpuweb.github.io/gpuweb/ (accessed 2026-12-08)
3. https://www.w3.org/news/2024/w3c-invites-implementations-of-webgpu (accessed 2026-12-08)
4. https://web.dev/blog/webgpu-supported-major-browsers (accessed 2026-12-08)
