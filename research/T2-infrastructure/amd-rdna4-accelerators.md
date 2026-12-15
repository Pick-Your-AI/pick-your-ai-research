# AMD RDNA 4 accelerator proposals

Status: source-checked research, 2026-12-10. These two proposals extend the
[GPU/compute decision record](gpu-compute.md). They are the only current
non-NVIDIA accelerators in `catalog/proposals/`; the earlier `amd-mi300x`
proposal was withdrawn (see the
[intake correction](gpu-compute.md#incomplete-precision-intake-correction-2026-10-18)). Every catalog provenance entry is
`unverified`: a direct vendor-source read does not establish independent
hardware verification.

Origin: the hardware catalog's
[accelerator vendor records](https://github.com/Pick-Your-AI/pick-your-ai-hardware/tree/3bce0f6863bdb0aa161ebf64a74c08bc3bb3d897/catalog/accelerator-vendors)
(facts read 2026-12-03). Of its 17 records, only these two have an eligible v1
projection. The other 15 stay in the hardware repository with their listed
blockers. This review re-read each AMD source on 2026-12-10 and found no change
to any value used here.

## Hardware identities and source mapping

Memory is the vendor's advertised GB value. Power is a reference rating, not
measured operating consumption. Partner boards can differ.

| Catalog ID | Advertised memory, GB | Rated power, W | Power row | Primary source |
| --- | ---: | ---: | --- | --- |
| `amd-radeon-ai-pro-r9700` | 32 | 300 | Total Board Power (TBP) | R |
| `amd-radeon-rx-9070-xt` | 16 | 304 | Typical Board Power (Desktop) | X |

Both cards list Bus Type PCIe 5.0 x16, 256-bit GDDR6 and 640 GB/s peak memory
bandwidth. Bandwidth is not a v1 field and is recorded here only.

| Source | Publisher and exact scope |
| --- | --- |
| [R: Radeon AI PRO R9700](https://www.amd.com/en/products/graphics/workstations/radeon-ai-pro/ai-9000-series/amd-radeon-ai-pro-r9700.html) | AMD product page, specification rows: memory, TBP, bus type and peak compute rows. |
| [X: Radeon RX 9070 XT](https://www.amd.com/en/products/graphics/desktops/radeon/9000-series/amd-radeon-rx-9070xt.html) | AMD product page, specification rows: memory, typical board power, bus type and peak compute rows. |
| [P: ROCm data types and precision support](https://rocm.docs.amd.com/en/latest/reference/precision-support.html) | AMD, page labelled ROCm 10.2.0. RDNA4 rows of the compute-unit and matrix-core tables. |
| [M: ROCm compatibility matrix](https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html) | AMD, ROCm 10.2.0. Lists both cards by name at LLVM target gfx1201 (RDNA 4). The older install-on-linux system-requirements URL, which the hardware record cites, now shows a moved-page notice that points here; that notice page is labelled ROCm 7.14.0. |

URLs are mutable and no immutable vendor-document hash is claimed.

## Complete frozen-v1 precision disposition

All seven v1 values are settled by a published AMD statement.

| v1 value | Disposition | Evidence |
| --- | --- | --- |
| `fp32` | supported | R/X: Peak Single Precision (FP32 Vector) rate. P: RDNA4 compute units. |
| `tf32` | excluded | P: RDNA4 tensorfloat32 not supported on compute units or matrix cores. |
| `bf16` | supported | P: RDNA4 bfloat16 supported on compute units and matrix cores. The product pages give no BF16 rate. |
| `fp16` | supported | R/X: FP16 vector and matrix rates. |
| `fp8` | supported | R/X: FP8 (E5M2, E4M3) matrix rate. P: RDNA4 float8 E4M3/E5M2 on matrix cores. |
| `int8` | supported | R/X: INT8 matrix rate. P: RDNA4 int8 on matrix cores. |
| `int4` | supported | R/X: INT4 matrix rate. P has no int4 column, so the product page rate is the only positive statement. |

Dense matrix rates read on 2026-12-10 (AMD also lists structured-sparsity rates at
about twice these values):

| Card | FP32 vector TFLOPs | FP16 matrix TFLOPs | FP8 matrix TFLOPs | INT8 matrix TOPs | INT4 matrix TOPs |
| --- | ---: | ---: | ---: | ---: | ---: |
| R9700 | 47.8 | 191 | 383 | 383 | 766 |
| RX 9070 XT | 48.7 | 195 | 389 | 389 | 779 |

These rates are vendor peak figures. They are not measured throughput and are
not in the v1 record.

This coverage follows the existing
[native-arithmetic boundary](gpu-compute.md#incomplete-precision-intake-correction-2026-10-18).
A stored Q4/GGUF/AWQ/GPTQ checkpoint is not itself a native instruction dtype.
The precision list does not establish converter, kernel, engine, driver or
selected-runtime support. For example, it does not prove that a given vLLM or
llama.cpp release runs a given checkpoint on gfx1201.

## Backend

`rocm` is the only backend value. M names both cards in its Radeon device list
at gfx1201. Its system-requirements table gives Linux distributions, Windows 11
and driver versions under the Radeon AI PRO R9000 Series column; the same rows
are not clearly given for the Radeon RX 9000 Series column. Vulkan is not recorded: v1 maps it to `other`,
and no AMD source for it was collected in this review.

## Retained limitations

- `status: active` is inferred from a live product page. AMD publishes no
  lifecycle field.
- The R9700 page shows an artist render marked "Not available for purchase";
  boards are sold by partners. No stock, regional access or price is claimed.
  Launch prices stay in the hardware record; retail prices belong in pricebooks.
- No compute_profile (rentable host) is added. No compatibility rule, resource
  estimate or measured result is added.
- Existing catalog records and the frozen v1 schema and evaluator are unchanged.
