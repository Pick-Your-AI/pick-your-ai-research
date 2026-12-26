---
title: Vulkan (compute)
layer: L12
also_layers: []
role: runtime
operated_by: local
license: open standard (Khronos), royalty-free
maturity: Vulkan 1.4.x point releases; 1.4.370 seen in news, date unknown (Phoronix, accessed 2026-12-08)
vendor: Khronos Group
---
# Vulkan (compute)
Vulkan is a cross-vendor GPU API governed by the Khronos Group. Its compute side (compute shaders, storage buffers, subgroup operations) is used by AI runtimes as a portable GPU backend where CUDA, ROCm or Metal are not available. It is not a framework, not a kernel library, and not a driver: the driver ships with the GPU vendor, and Vulkan is the interface to it.

## Where it sits
- Layer: [L12 GPU runtime and compiler](../layers/l12-gpu-runtime-compiler.md)
- Runs on: [L13 driver](../layers/l13-driver-os-container.md) (vendor Vulkan ICD, or Mesa drivers), GPUs of NVIDIA, AMD, Intel, Arm, Qualcomm, Apple (via MoltenVK, unverified here)
- Compiles to: [SPIR-V](spir-v.md)
- Used by: [ggml](ggml.md) / [llama.cpp](llama-cpp.md) Vulkan backend
- Alternatives (same layer): [OpenCL](opencl.md), [SYCL and oneAPI](sycl-oneapi.md), [WebGPU](webgpu.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Governance and licence | Khronos open standard; specification is public | SECONDARY | https://www.vulkan.org/ (2026-12-08, not read in full) |
| Shader languages | GLSL, HLSL, Slang compile to SPIR-V; the driver turns SPIR-V into GPU machine code | SECONDARY | https://registry.khronos.org/vulkan/ (2026-12-08) |
| Version line | 1.4 released Dec 2024; point releases continue (1.4.359 dated 2026-08-07, 1.4.367 dated 2026-10-30, 1.4.370 newest seen; its date is unknown) | SECONDARY | https://phoronix.com/news/Vulkan-1.4.370 (2026-12-08) |
| Cooperative matrix | VK_KHR_cooperative_matrix (in the registry since 1.3.255) exposes tensor/matrix units for matmul | SECONDARY | https://mail.phoronix.com/news/Vulkan-1.3.255 (2026-12-08) |
| Vendor matrix extensions | NV cooperative matrix 2 ("coopmat2"), cooperative vector (EXT), maintenance extensions in 1.4.359 | SECONDARY | https://www.phoronix.com/news/Vulkan-1.4.359 (2026-12-08) |
| AI user | llama.cpp Vulkan backend uses KHR cooperative matrix (PR #10597); env GGML_VK_DISABLE_COOPMAT turns it off | SECONDARY | https://github.com/ggml-org/llama.cpp/pull/10597 (2026-12-08) |

## Limits and gotchas
- Verbose API: explicit memory, pipelines and synchronisation; AI backends hand-write many shaders.
- Matrix-unit speed depends on driver support for cooperative matrix; without it, shaders fall back to scalar/subgroup code.
- Quality and speed differ by vendor driver. No single benchmark claim is made here.
- Latest version and date of the newest 1.4.x release: UNVERIFIED (the Khronos registry was not fetched).

## Run it locally?
Yes, if a Vulkan 1.2+ driver is installed. Example: build llama.cpp with the Vulkan backend (see the llama.cpp docs). Check with `vulkaninfo`.

## Pricing
Checked 2026-12-08 · pricing page: https://www.khronos.org/conformance/adopters/ (fee table read via https://www.khronos.org/adopters)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (specification use) | writing apps that call Vulkan | free; Khronos: "Develop license-free, royalty-free products using Khronos Technologies" | n/a | VERIFIED | https://www.khronos.org/adopters (2026-12-08) |
| Adopter Subscription Fee, Vulkan | right to use the Vulkan name or logo / claim conformance for an implementation | Members $95,000; Non-Members $120,000 | subscription period not stated in the rows read | VERIFIED | https://www.khronos.org/adopters (2026-12-08) |
| Adopter Renewal Fee, Vulkan | same, renewal | Members $60,000; Non-Members $75,000 | per renewal | VERIFIED | https://www.khronos.org/adopters (2026-12-08) |

**Modifiers:** no academic discount shown on the Vulkan rows (the "Applicable Discounts" cell is empty).
**Free tier and credits:** none needed for app developers. Fees apply only to implementers, who "must pass conformance tests defined by Khronos before you can use the name or logo of the standard".
**Tier gates:** Member vs non-member rates; non-members may still become Adopters ("A company does not have to be a member of Khronos in order to become an Adopter").
**Limits that act like prices:** driver support is per hardware vendor; Apple platforms have no native Vulkan (use [Metal](metal.md) or a translation layer).
**Idle / hidden costs:** conformance testing effort is the implementer's own cost.
**Price history (last 12 months):** not checked (Wayback did not connect from this host).

## Sources
- https://www.khronos.org/adopters (read 2026-12-08, VERIFIED)
1. https://registry.khronos.org/vulkan/ (accessed 2026-12-08, primary, only listed)
2. https://www.vulkan.org/ (accessed 2026-12-08, primary, only listed)
3. https://github.com/ggml-org/llama.cpp/pull/10597 (accessed 2026-12-08, via search snippet)
4. https://www.phoronix.com/news/Vulkan-1.4.359 (accessed 2026-12-08, secondary)
5. https://phoronix.com/news/Vulkan-1.4.370 (accessed 2026-12-08, secondary)
