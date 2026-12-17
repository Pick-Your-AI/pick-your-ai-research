---
title: SYCL and oneAPI (Intel DPC++)
layer: L12
also_layers: []
role: runtime
operated_by: local
license: open standard (Khronos SYCL; oneAPI spec under UXL Foundation), royalty-free
maturity: SYCL 2020, Revision 11 ("SYCL Working Group Releases Revision 11 of the SYCL 2020 Specification" on khronos.org/sycl, date unknown; read 2026-12-08)
vendor: Khronos Group (SYCL), UXL Foundation (oneAPI spec)
---
# SYCL and oneAPI (Intel DPC++)
SYCL is a single-source C++ programming model for accelerators, specified by the Khronos Group (SYCL 2020). oneAPI is a multi-vendor specification now hosted by the UXL Foundation; Intel ships an implementation (oneAPI toolkits with the DPC++ compiler, open source in github.com/intel/llvm). Other SYCL compilers exist, such as AdaptiveCpp (community). It is not a kernel library (the oneAPI libraries such as oneDNN are L11) and not an AI framework.

## Where it sits
- Layer: [L12 GPU runtime and compiler](../layers/l12-gpu-runtime-compiler.md)
- Runs on: Intel GPUs and CPUs; other vendors via backends (CUDA, HIP, Level Zero, OpenCL) depending on the compiler
- Targets: [SPIR-V](spir-v.md) (Intel path), [PTX](ptx.md) (NVIDIA path in DPC++/AdaptiveCpp)
- Used by: [oneDNN](onednn.md), [PyTorch](pytorch.md) XPU backend (uses SYCL, per PyTorch 2.4 announcement)
- Alternatives (same layer): [Vulkan](vulkan.md), [OpenCL](opencl.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Standard | SYCL 2020 is a Khronos spec; Khronos news lists "SYCL 2020 Rev 11 with eight new extensions" (date unknown); the Khronos SYCL page headlines Revision 11 and a Khronos-UXL Foundation collaboration | VERIFIED (headline) | https://www.khronos.org/sycl/ (2026-12-08) |
| oneAPI governance | oneAPI specification technical overview hosted by UXL Foundation; UXL has a liaison agreement with Khronos | SECONDARY | https://uxlfoundation.org/specifications/oneapi/technical-overview/ (2026-12-08, snippet) |
| Intel DPC++ | Intel describes it as the first compiler officially supporting full SYCL 2020 | MARKETING | https://www.intel.com/content/www/us/en/developer/tools/oneapi/overview.htm (2026-12-08) |
| Open source compiler | Intel LLVM fork containing DPC++ | SECONDARY | https://github.com/intel/llvm (2026-12-08, only listed) |
| AdaptiveCpp | Independent community SYCL compiler for CPUs and GPUs of several vendors; listed by Khronos | SECONDARY | https://www.khronos.org/SYCL/ (2026-12-08, snippet) |
| PyTorch XPU | PyTorch 2.4 added support for Intel Data Center GPU Max via the SYCL stack; current status UNVERIFIED | SECONDARY | https://www.intel.com/content/www/us/en/developer/articles/technical/sycl-applications-using-oneapi-and-latest-hardware.html (2026-12-08) |

## Limits and gotchas
- "oneAPI" names both an Intel product bundle and a spec; do not treat them as one thing.
- Performance portability differs by compiler and backend; no comparison was verified.
- Latest SYCL revision date: unknown.

## Run it locally?
Yes: install Intel oneAPI Base Toolkit (`icpx -fsycl`) or build AdaptiveCpp. Intel GPUs are the best-supported target.

## Pricing
Checked 2026-12-08 · pricing page: https://www.intel.com/content/www/us/en/developer/tools/oneapi/commercial-base.html (HTTP 403 to my fetch; figures below come from a web-search summary)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (oneAPI toolkits, free of charge; SYCL is a royalty-free open standard) | right to use | free; licence text not read (Intel pages returned 403) | n/a | SECONDARY | https://www.khronos.org/sycl/ , https://uxlfoundation.org/ |
| Intel oneAPI Priority Support (per named user, per term) | paid support for the Base Toolkit | "starts at $699" (Intel page, via search summary); CDW reseller: 1-year 1-named-user $678.99, 3-year 1-named-user $1,163.99, Base+HPC 1 year 1 node/1 user $1,549.99 | per named user or node; 1- or 3-year | SECONDARY | https://www.intel.com/content/www/us/en/developer/tools/oneapi/commercial-base.html ; https://www.cdw.com/product/intel-oneapi-base-toolkit-license-3-years-priority-support-1-named-us/8192121 (search results 2026-12-08) |
**Modifiers:** academic special pricing exists (SECONDARY; amount not found).
**Free tier and credits:** toolkits free; without Priority Support, community forums only (SECONDARY).
**Tier gates:** direct access to Intel engineers, faster response only with Priority Support.
**Limits that act like prices:** Intel GPUs best supported; other vendors via plugins/AdaptiveCpp.
**Idle / hidden costs:** none.
**Price history (last 12 months):** not checked. Scenarios S1-S4: n/a (free); Priority Support is not a usage-metered scenario.

## Sources
- https://www.intel.com/content/www/us/en/developer/tools/oneapi/commercial-base.html (search result, 2026-12-08, SECONDARY; fetch 403)
- https://www.cdw.com/product/intel-oneapi-base-toolkit-license-3-years-priority-support-1-named-us/8192121 (search result, 2026-12-08, SECONDARY)
1. https://www.khronos.org/sycl/ (accessed 2026-12-08)
2. https://uxlfoundation.org/ (accessed 2026-12-08)
3. https://github.com/intel/llvm (accessed 2026-12-08)
4. https://www.khronos.org/news/tags/tag/sycl (accessed 2026-12-08)
