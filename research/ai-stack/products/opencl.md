---
title: OpenCL
layer: L12
also_layers: []
role: runtime
operated_by: local
license: open standard (Khronos), royalty-free
maturity: OpenCL 3.0.x (exact latest point release and date unknown; accessed 2026-12-08)
vendor: Khronos Group
---
# OpenCL
OpenCL is the Khronos Group's open standard for heterogeneous compute: a C-based kernel language (OpenCL C, and C++ for OpenCL) plus a host API, with kernels either compiled from source or loaded as SPIR-V. Version 3.0 made most post-1.2 features optional. It is a low-level GPU/CPU compute API, not an AI framework, and it is not the main AI path on NVIDIA or AMD (CUDA and ROCm are).

## Where it sits
- Layer: [L12 GPU runtime and compiler](../layers/l12-gpu-runtime-compiler.md)
- Runs on: [L13 vendor drivers](../layers/l13-driver-os-container.md) (Qualcomm Adreno, Intel, AMD, NVIDIA, Arm Mali, CPUs via PoCL)
- Compiles to: [SPIR-V](spir-v.md) or vendor binary
- Used by: [ggml](ggml.md) / [llama.cpp](llama-cpp.md) OpenCL backend (Adreno)
- Alternatives (same layer): [Vulkan](vulkan.md), [SYCL and oneAPI](sycl-oneapi.md), [WebGPU](webgpu.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Governance | Khronos open standard | SECONDARY | https://www.khronos.org/opencl/ (2026-12-08, listed, not read) |
| Kernel input | OpenCL C source, or SPIR-V IL on drivers that support it | SECONDARY | https://registry.khronos.org/SPIR-V/ (2026-12-08) |
| Version | 3.0 is the current major line; latest 3.0.x point release unknown | UNVERIFIED | https://www.khronos.org/opencl/ (2026-12-08) |
| Relation to SYCL | SYCL implementations can use OpenCL as a backend | SECONDARY | https://www.khronos.org/SYCL/ (2026-12-08) |
| AI use | llama.cpp has an OpenCL backend with a dedicated Adreno GPU section (Qualcomm, mobile/Windows on Arm) | VERIFIED (llama.cpp docs/backend/OPENCL.md) | https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENCL.md (2026-12-08) |
| Portability | Runs on CPUs, GPUs, FPGAs depending on driver | SECONDARY | https://www.khronos.org/opencl/ (2026-12-08) |

## Limits and gotchas
- Optional features in 3.0 mean support varies per driver; query device capabilities.
- Much of the AI ecosystem has moved to CUDA, ROCm, Vulkan and SYCL; OpenCL matters mostly on mobile and for portability.
- Several vendors' OpenCL drivers are older or less tuned than their main compute stack.

## Run it locally?
Yes: install a vendor ICD or PoCL, check with `clinfo`, then build llama.cpp with its OpenCL option (see the llama.cpp docs for flags; not verified here).

## Pricing
Checked 2026-12-08 · pricing page: https://www.khronos.org/conformance/adopters/ (fee table read via https://www.khronos.org/adopters)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (specification use) | writing apps that call OpenCL | free; Khronos: "Develop license-free, royalty-free products using Khronos Technologies" | n/a | VERIFIED | https://www.khronos.org/adopters (2026-12-08) |
| Adopter fee, OpenCL 1.2 | right to call an implementation "conformant" / use the OpenCL name or logo | Members $10,000; Non-Members $15,000 | one-off per API version; "Submit an unlimited number of products for that version" | VERIFIED | https://www.khronos.org/adopters (2026-12-08) |
| Adopter fee, OpenCL 3.0 | same | Members $25,000; Non-Members $30,000 | one-off per API version | VERIFIED | https://www.khronos.org/adopters (2026-12-08) |
| Adopter subscription / renewal, OpenCL | same, subscription form | Subscription Fee: Members $40,000, Non-Members $50,000; Renewal Fee: Members $30,000, Non-Members $40,000 | subscription period not stated in the table rows read | VERIFIED | https://www.khronos.org/adopters (2026-12-08) |

**Modifiers:** "$1,500 Adopters fee for Khronos Academic Members or accredited academic institutions" (OpenCL 1.2 and 3.0 rows).
**Free tier and credits:** none needed for application developers. Fees apply only to implementers: "it must pass conformance tests defined by Khronos before you can use the name or logo of the standard in association with your product or call your product 'compliant' or 'conformant'". Adopters need not be Khronos members.
**Tier gates:** Member vs non-member fee levels; conformance listing needs Adopter status.
**Limits that act like prices:** an unconformant implementation can still exist but cannot use the OpenCL name or logo; driver quality and availability depend on each hardware vendor.
**Idle / hidden costs:** conformance test porting and running are the implementer's own cost (not priced).
**Price history (last 12 months):** not checked (Wayback did not connect from this host).

## Sources
- https://www.khronos.org/adopters (read 2026-12-08, VERIFIED)
1. https://www.khronos.org/opencl/ (accessed 2026-12-08)
2. https://registry.khronos.org/SPIR-V/ (accessed 2026-12-08)
3. https://github.com/ggml-org/llama.cpp (accessed 2026-12-08, not read)
