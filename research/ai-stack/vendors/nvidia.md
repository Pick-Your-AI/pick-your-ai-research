---
title: NVIDIA (vendor)
---
# NVIDIA

A vendor is a group of products, not a product. This page only lists NVIDIA's pages in the AI Stack section by layer; every capability claim, source and date is on the product page. 

Back to the hub: [AI Stack](../README.md)

## Products by layer

| layer | product | role | operated by | also on |
|---|---|---|---|---|
| [L8 Inference server](../layers/l8-inference-server.md) | [NVIDIA Dynamo](../products/nvidia-dynamo.md) | inference-server | self-hosted | - |
| [L8 Inference server](../layers/l8-inference-server.md) | [NVIDIA NIM](../products/nvidia-nim.md) | inference-server | self-hosted | L7 |
| [L8 Inference server](../layers/l8-inference-server.md) | [TensorRT-LLM](../products/tensorrt-llm.md) | inference-server | self-hosted | - |
| [L8 Inference server](../layers/l8-inference-server.md) | [Triton Inference Server (NVIDIA Dynamo-Triton)](../products/triton-inference-server.md) | inference-server | self-hosted | - |
| [L10 ML framework / graph runtime](../layers/l10-ml-framework.md) | [NVIDIA TensorRT](../products/tensorrt.md) | framework | local | - |
| [L11 Kernels / compute libraries](../layers/l11-kernels-libraries.md) | [cuBLAS](../products/cublas.md) | library | local | - |
| [L11 Kernels / compute libraries](../layers/l11-kernels-libraries.md) | [cuDNN](../products/cudnn.md) | library | local | - |
| [L11 Kernels / compute libraries](../layers/l11-kernels-libraries.md) | [CUTLASS (including CuTe and CuTe DSL)](../products/cutlass.md) | library | local | - |
| [L11 Kernels / compute libraries](../layers/l11-kernels-libraries.md) | [NCCL](../products/nccl.md) | library | local | - |
| [L12 GPU runtime / compiler](../layers/l12-gpu-runtime-compiler.md) | [CUDA](../products/cuda.md) | runtime | local | L11 |
| [L13 Driver / OS / container](../layers/l13-driver-os-container.md) | [NVIDIA Container Toolkit](../products/nvidia-container-toolkit.md) | os-infra | self-hosted | - |
| [L13 Driver / OS / container](../layers/l13-driver-os-container.md) | [NVIDIA GPU driver](../products/nvidia-gpu-driver.md) | os-infra | self-hosted | - |
| [L15 ISA / machine code](../layers/l15-isa-machine-code.md) | [NVIDIA PTX (and the NVCC/NVVM path)](../products/ptx.md) | compute | local | L12 |
| [L15 ISA / machine code](../layers/l15-isa-machine-code.md) | [NVIDIA SASS (machine code)](../products/sass.md) | compute | local | - |
| [L16 Silicon / hardware](../layers/l16-silicon-hardware.md) | [NVIDIA Blackwell (B200, GB200, B300/GB300)](../products/nvidia-blackwell.md) | hardware | hybrid | - |
| [L16 Silicon / hardware](../layers/l16-silicon-hardware.md) | [NVIDIA DGX Spark (GB10)](../products/dgx-spark.md) | hardware | local | - |
| [L16 Silicon / hardware](../layers/l16-silicon-hardware.md) | [NVIDIA H100 / H200 (Hopper)](../products/nvidia-h100.md) | hardware | hybrid | - |
| [L16 Silicon / hardware](../layers/l16-silicon-hardware.md) | [NVIDIA Vera Rubin (Rubin GPU, Vera CPU, NVL72)](../products/nvidia-rubin.md) | hardware | hybrid | - |

Layers covered: L8, L10, L11, L12, L13, L15, L16. Layers with no NVIDIA page in this section: L1, L2, L3, L4, L5, L6, L7, L9, L14.
A missing layer means "no page here", not "no product".

## Reading note

Products of one vendor on different layers are not alternatives to each other: they stack. Compare a product only with products on the same layer (see the layer page).
