---
title: Intel (vendor)
---
# Intel

A vendor is a group of products, not a product. This page only lists Intel's pages in the AI Stack section by layer; every capability claim, source and date is on the product page. 

Back to the hub: [AI Stack](../README.md)

## Products by layer

| layer | product | role | operated by | also on |
|---|---|---|---|---|
| [L10 ML framework / graph runtime](../layers/l10-ml-framework.md) | [OpenVINO](../products/openvino.md) | framework | local | - |
| [L15 ISA / machine code](../layers/l15-isa-machine-code.md) | [x86-64 (AVX-512, AVX10, AMX)](../products/x86-64.md) | compute | local | - |
| [L16 Silicon / hardware](../layers/l16-silicon-hardware.md) | [Intel Gaudi (Gaudi 2, Gaudi 3)](../products/intel-gaudi.md) | hardware | hybrid | - |

Layers covered: L10, L15, L16. Layers with no Intel page in this section: L1, L2, L3, L4, L5, L6, L7, L8, L9, L11, L12, L13, L14.
A missing layer means "no page here", not "no product".

## Related pages

These pages name a different steward or owner in their `vendor` field (a foundation, a joint steward, a spun-out project, a co-owner), but Intel is part of their story. The relationship is described on each page.

- [oneDNN](../products/onednn.md) (L11; vendor field: UXL Foundation (originated at Intel))
- [SYCL and oneAPI (Intel DPC++)](../products/sycl-oneapi.md) (L12; vendor field: Khronos Group (SYCL), UXL Foundation (oneAPI spec))

## Reading note

Products of one vendor on different layers are not alternatives to each other: they stack. Compare a product only with products on the same layer (see the layer page).
