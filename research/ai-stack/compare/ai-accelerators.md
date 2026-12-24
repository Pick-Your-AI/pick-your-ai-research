---
title: "Compare: AI accelerators (L16)"
layer: L16
---
# Compare: AI accelerators (L16 only)

Scope: chips and boards on [L16 Silicon / hardware](../layers/l16-silicon-hardware.md). Specs are taken from the
vendor pages cited on each product page (accessed 2026-12-08). Peak FLOPS figures are vendor peak numbers, often with
sparsity, and are not comparable across vendors without care. Software stacks are L12/L10, and clouds that rent the
chips are L14. They are listed for orientation only.

## Memory and packaging
| chip | vendor | kind | memory per device | bandwidth | process (vendor-stated) | TDP / TBP | software stack | where to get it |
|---|---|---|---|---|---|---|---|---|
| [H100 SXM](../products/nvidia-h100.md) | NVIDIA | data-centre GPU (Hopper) | 80 GB HBM3 | 3.35 TB/s | TSMC 4N | up to 700 W | [CUDA](../products/cuda.md) | buy (HGX/DGX) or rent: [EC2 P5](../products/aws-ec2.md), [GCE A3](../products/google-compute-engine.md), [Azure ND H100 v5](../products/azure-vms.md), [Lambda](../products/lambda-cloud.md), [RunPod](../products/runpod.md), [Modal](../products/modal.md) |
| [H200 SXM](../products/nvidia-h100.md) | NVIDIA | data-centre GPU (Hopper) | 141 GB HBM3e | 4.8 TB/s | TSMC 4N (Hopper) | up to 700 W | CUDA | EC2 P5e/P5en, GCE A3 Ultra, Azure ND H200 v5 |
| [B200](../products/nvidia-blackwell.md) | NVIDIA | data-centre GPU (Blackwell) | 180 GB HBM3e (DGX B200: 1,440 GB / 8) | 8 TB/s (64 TB/s / 8, DGX B200) | not stated on pages read | DGX B200 system ~14.3 kW | CUDA | EC2 P6-B200, GCE A4, Lambda, RunPod, Modal |
| [GB200 NVL72](../products/nvidia-blackwell.md) | NVIDIA | rack: 72 Blackwell GPUs + 36 Grace CPUs | 13.4 TB HBM3E per rack | 576 TB/s per rack | not stated | not stated | CUDA | EC2 P6e-GB200, GCE A4X, Azure ND GB200 v6, CoreWeave |
| [MI300X](../products/amd-instinct.md) | AMD | data-centre GPU (CDNA 3) | 192 GB HBM3 | 5.3 TB/s | TSMC 5 nm + 6 nm | 750 W peak | [ROCm](../products/rocm.md) | Azure ND MI300X v5, RunPod |
| [MI355X](../products/amd-instinct.md) | AMD | data-centre GPU (CDNA 4) | 288 GB HBM3E | 8 TB/s | TSMC 3 nm + 6 nm | 1,400 W | ROCm | see AMD page |
| [TPU7x (Ironwood)](../products/google-tpu.md) | Google | custom ASIC, cloud-only | 192 GiB HBM | 7,380 GBps | not stated | not stated | [XLA](../products/xla.md) via [JAX](../products/jax.md) / PyTorch-XLA | Google Cloud TPU only |
| [Trainium2](../products/aws-trainium.md) | AWS | custom ASIC, cloud-only | 96 GiB HBM | 2.9 TB/s | not stated | not stated | AWS Neuron SDK | EC2 Trn2 |
| [Trainium3](../products/aws-trainium.md) | AWS | custom ASIC, cloud-only | 144 GiB HBM3e | 4.9 TB/s | 3 nm (claimed, SECONDARY) | not stated | AWS Neuron SDK | EC2 Trn3 UltraServers |
| [Gaudi 3](../products/intel-gaudi.md) | Intel | AI accelerator | 128 GB HBM2e | 3.7 TB/s | not stated | not stated | Intel Gaudi software (PyTorch) | see Intel; EC2 DL1 was Gaudi (first gen) |
| [M5 Max](../products/apple-silicon.md) | Apple | client SoC (CPU+GPU+Neural Engine) | up to 128 GB unified memory (SECONDARY) | up to 614 GB/s (SECONDARY) | not stated | not published | [Metal](../products/metal.md), [MLX](../products/mlx.md), [Core ML](../products/core-ml.md) | buy (MacBook Pro, Mac Studio) |

Memory technology is covered on [HBM](../products/hbm.md). HBM4 appears in announced parts such as AMD MI455X (432 GB, 23.3 TB/s).
Roadmap: [NVIDIA Vera Rubin](../products/nvidia-rubin.md) (preliminary specs, see page). Desktop Blackwell:
[DGX Spark](../products/dgx-spark.md).

## Differences that matter to software
- **Buy vs rent only.** NVIDIA, AMD, Intel and Apple parts can be bought. TPU and Trainium exist only as cloud
  services ([L14](../layers/l14-compute-infrastructure.md)).
- **Software lock-in follows the chip.** CUDA runs only on NVIDIA. ROCm targets AMD. TPU code goes through XLA, and
  Trainium code through Neuron. Code written in PyTorch moves between them more easily than hand-written kernels.
- **Memory per device decides what fits.** A 70B-parameter model in BF16 needs about 140 GB for weights alone, before
  KV cache. That is more than one H100 80 GB holds; on a 180-192 GB device (B200, MI300X) it fits with room for cache
  (arithmetic, not a vendor claim).

## Gaps
TDP and process node are missing for TPU, Trainium, Gaudi 3 and Blackwell on the pages read. MI325X and M3 Ultra / M4 Max
were not covered.
