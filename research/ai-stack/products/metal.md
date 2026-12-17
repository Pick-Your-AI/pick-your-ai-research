---
title: Apple Metal (including Metal Performance Shaders and MPS Graph)
layer: L12
also_layers: [L11]
role: runtime
operated_by: local
license: proprietary (Apple SDK and OS component; the Metal-cpp headers and some sample code are separate)
maturity: GA - Metal 4 current API generation (https://developer.apple.com/metal/, accessed 2026-12-08); latest point release date unknown
vendor: Apple
---
# Apple Metal (including Metal Performance Shaders and MPS Graph)
Metal is Apple's GPU API and shader language for iOS, iPadOS, macOS, tvOS and visionOS. It covers graphics and compute on Apple silicon GPUs (and older AMD/Intel GPUs on some Macs). Apple ships it as part of the OS and SDK, so it runs on your own machine (operated_by: local). Metal Performance Shaders (MPS) and MPS Graph are Apple's tuned kernel and graph libraries on top of it, which makes part of the family L11. Metal is not a framework (PyTorch, [MLX](mlx.md) sit above it), and it is not the Neural Engine path (Core ML decides that).

## Where it sits
- Layer: [L12 GPU runtime / compiler](../layers/l12-gpu-runtime-compiler.md); MPS / MPS Graph are [L11](../layers/l11-kernels-libraries.md)
- Runs on: [Apple silicon](apple-silicon.md) ([L16](../layers/l16-silicon-hardware.md)), macOS and iOS-family kernels
- Used by: [PyTorch](pytorch.md) ("mps" device), [MLX](mlx.md), [llama.cpp](llama-cpp.md) and [ggml](ggml.md) (Metal backend)
- Alternatives (same layer): [CUDA](cuda.md), [ROCm](rocm.md), [Vulkan](vulkan.md), [WebGPU](webgpu.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Hardware for Metal 4 | iPhone/iPad/Apple TV with A14 Bionic or later; Mac with Apple silicon (M1 or later); Vision Pro | VERIFIED | https://developer.apple.com/metal/ (2026-12-08) |
| Metal 4 ML integration | Metal 4 adds ML integration and more efficient command encoding and shader compilation | VERIFIED | https://developer.apple.com/metal/ (2026-12-08) |
| Tensors | MTLTensor: multidimensional ML resource usable in compute, graphics and ML contexts | SECONDARY (search summary of the session page) | https://developer.apple.com/videos/play/wwdc2025/262/ (2026-12-08) |
| ML command encoder | MTL4MachineLearningCommandEncoder runs whole networks on the GPU timeline; "Shader ML" embeds ML ops in shaders | SECONDARY | https://developer.apple.com/videos/play/wwdc2025/262/ (2026-12-08) |
| Language / IR | Shaders are written in Metal Shading Language (C++-based) and compiled to AIR, then to GPU code by the driver; stated from general knowledge, page not read | UNVERIFIED | https://developer.apple.com/metal/ (2026-12-08) |
| MPS / MPS Graph | Apple: "highly optimized compute and graphics shaders through the Metal Performance Shaders framework"; the MPS Graph framework can "integrate Core ML models directly" | VERIFIED (developer.apple.com/metal) | https://developer.apple.com/metal/ (2026-12-08) |
| Open vs proprietary | Metal runtime, compiler and drivers are closed; the Metal documentation is public | UNVERIFIED | https://developer.apple.com/metal/ (2026-12-08) |

## Limits and gotchas
- Apple platforms only; no Linux or Windows use (Asahi Linux uses a different driver stack).
- Metal 4 needs recent hardware and OS; older Macs stay on earlier Metal versions.
- Metal does not target the Neural Engine; only GPU.
- PyTorch's mps backend does not cover every operator; some fall back to CPU.
- I could not confirm MPS/MPS Graph details or a latest version number and date from a primary page; treat those as unknown.

## Run it locally?
Yes, on any Mac with Apple silicon, with no separate install: Metal ships with macOS. Developers add Xcode for the compiler and debugger. Most ML users reach it through MLX, PyTorch (device "mps") or llama.cpp.

## Pricing
Checked 2026-12-08 · pricing page: https://developer.apple.com/programs/
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence): Metal / MPS / MPS Graph | GPU compute and graphics on Apple silicon | no separate charge; ships with the OS and SDK (proprietary; licence text not read) | n/a | UNVERIFIED | https://developer.apple.com/metal/ (2026-12-08) |
| Apple Developer Program membership | right to distribute apps using Metal on the App Store / TestFlight | "$99 annual membership" | per membership year | VERIFIED | https://developer.apple.com/programs/ (2026-12-08) |
| Apple Developer Enterprise Program | private in-house distribution to employees | "Apple Developer Enterprise Program ($299/year)" | per year; restricted eligibility | VERIFIED | https://developer.apple.com/programs/ (2026-12-08) |

**Modifiers:** none. Fee waivers (nonprofit, education): not stated on the page read; UNVERIFIED.
**Free tier and credits:** the API itself costs nothing; local development needs no paid membership (not verified on this page).
**Tier gates:** App Store distribution and TestFlight sit behind the $99 membership; private enterprise distribution behind the $299 programme.
**Limits that act like prices:** Platform lock-in: Metal runs only on Apple platforms and is closed-source; code written in Metal Shading Language does not run on NVIDIA/AMD/Linux and must be ported to [Vulkan](vulkan.md) or [CUDA](cuda.md). Hardware: Metal 4 needs A14 or later / Apple-silicon Mac, per the Capabilities table.
**Idle / hidden costs:** annual renewal; Mac hardware purchase is the real entry cost (not a Metal price).
**Price history (last 12 months):** not checked (Wayback did not connect from this host).

## Sources
- https://developer.apple.com/programs/ (read 2026-12-08, VERIFIED)
- https://developer.apple.com/metal/ (primary, 2026-12-08)
- https://developer.apple.com/videos/play/wwdc2025/262/ (primary video page, seen via search summary, 2026-12-08)
- https://developer.apple.com/documentation/metalperformanceshaders (primary, not fetched: UNVERIFIED)
