---
title: L16 Silicon / hardware
layer: L16
---
# L16 Silicon / hardware

**Definition.** The physical chips that execute AI workloads and the parts of their supply chain that shape what
software can do: GPUs and accelerators (NVIDIA Hopper/Blackwell, AMD Instinct, Intel Gaudi), custom ASICs (Google
TPU, AWS Trainium), client SoCs with GPUs and NPUs (Apple silicon), and memory (HBM).

**What belongs here.** Chips, accelerator boards and rack-scale systems as hardware products; memory standards and
packaging that set capacity and bandwidth.
**What does not.** The ISA a chip implements is [L15](l15-isa-machine-code.md). A cloud instance that
contains the chip is [L14](l14-compute-infrastructure.md). The software stack the chip needs (CUDA,
ROCm, Neuron SDK, XLA) is [L12](l12-gpu-runtime-compiler.md) / [L10](l10-ml-framework.md).

**Boundary tests.** Can you hold it (or could a data-centre technician)? -> L16. Is it an instruction set? -> L15.

## Sub-kinds
| sub-kind | examples |
|---|---|
| data-centre GPUs | NVIDIA H100/H200, B200/GB200, AMD Instinct MI300X/MI350 |
| custom AI ASICs | Google TPU, AWS Trainium, Intel Gaudi |
| client SoCs with GPU/NPU | Apple M-series |
| memory | HBM3, HBM3E, HBM4 |

## Comparison
See [Compare: AI accelerators](../compare/ai-accelerators.md).

| product | vendor | kind | memory | process / packaging (sourced) | software stack (L12) | where to get it (L14) |
|---|---|---|---|---|---|---|
| [NVIDIA H100 / H200](../products/nvidia-h100.md) | NVIDIA | data-centre GPU (Hopper) | 80 GB HBM3 / 141 GB HBM3e | TSMC 4N | CUDA | buy; EC2 P5, GCE A3, Azure ND v5, GPU clouds |
| [NVIDIA Blackwell](../products/nvidia-blackwell.md) | NVIDIA | data-centre GPU, rack (GB200 NVL72) | 180 GB HBM3e (B200), 288 GB (B300) | not stated | CUDA | buy; EC2 P6, GCE A4/A4X, Azure ND GB200 v6, GPU clouds |
| [NVIDIA Vera Rubin](../products/nvidia-rubin.md) | NVIDIA | next-gen GPU (roadmap, preliminary specs) | see page | see page | CUDA | not generally available |
| [AMD Instinct](../products/amd-instinct.md) | AMD | data-centre GPU (CDNA 3/4) | 192 GB HBM3 (MI300X), 288 GB HBM3E (MI355X) | TSMC 5/6 nm; 3/6 nm | ROCm | buy; Azure ND MI300X v5, RunPod |
| [Google TPU](../products/google-tpu.md) | Google | custom ASIC | 192 GiB HBM (Ironwood) | not stated | XLA (JAX, PyTorch/XLA) | Google Cloud TPU only |
| [AWS Trainium](../products/aws-trainium.md) | AWS | custom ASIC | 96 GiB (Trn2), 144 GiB HBM3e (Trn3) | 3 nm claimed (Trn3) | Neuron SDK | EC2 Trn2/Trn3 only |
| [Intel Gaudi](../products/intel-gaudi.md) | Intel | AI accelerator | 128 GB HBM2e (Gaudi 3) | not stated | Intel Gaudi software | buy |
| [Apple silicon](../products/apple-silicon.md) | Apple | client SoC | unified memory (size per model) | not stated | Metal, MLX, Core ML | buy (Macs) |
| [DGX Spark](../products/dgx-spark.md) | NVIDIA | desktop (GB10) | see page | not stated | CUDA | buy |
| [HBM](../products/hbm.md) | JEDEC standard; SK hynix, Samsung, Micron | memory | HBM3 / HBM3E / HBM4 (JESD270-4, 2025) | stacked DRAM on interposer | n/a | inside accelerators |

## Serves (above)
[L15](l15-isa-machine-code.md) code runs on it; [L14](l14-compute-infrastructure.md)
providers rent it out.

## Open questions
- Fabs and packaging (TSMC CoWoS) and roadmap chips (NVIDIA Rubin) are optional pages.
