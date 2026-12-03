# Strix Halo contributor observations

Status: draft, `unverified_contributor_report` · Refs #61 · Last researched: 2026-12-03

One contributor's readings from a Minisforum MS-S1 MAX (AMD Ryzen AI Max+ 395,
Radeon 8060S, 128 GB unified memory) running llama.cpp on Vulkan. The
[measurement record](measurements/ryzen-ai-max-395-llamacpp-2026-10-06.json)
holds all values, conditions and missing facts.

## Observations

| Sequences | 1 | 4 | 8 | 9 | 12 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| bb-1, aggregate decode tokens/s | 28.18 | 64.75 | 78.29 | 28.37 | 36.65 | 46.63 |
| bb-2, aggregate decode tokens/s | 28.08 | 64.77 | 78.20 | 28.39 | 36.61 | 46.71 |
| bb-3, aggregate decode tokens/s | 28.32 | 64.61 | 78.23 | 28.33 | 36.70 | 46.65 |

In this one configuration, aggregate decode rises up to 8 sequences and drops at 9. No
cause is established here, and other models or builds may differ.

The record also lists GTT use and MemAvailable with four models loaded one at a
time. These are system counters after load, not peaks, and GTT is shared system
memory, not dedicated VRAM.

## Evidence

Manifests: [run log](../../evidence/strix-halo-batched-bench-runlog.json),
[summary](../../evidence/strix-halo-batched-bench-summary.json),
raw output [1](../../evidence/strix-halo-batched-bench-stdout-1.json),
[2](../../evidence/strix-halo-batched-bench-stdout-2.json),
[3](../../evidence/strix-halo-batched-bench-stdout-3.json),
[binary and model hashes](../../evidence/strix-halo-batched-bench-hashes.json) (read after the run),
[memory readings](../../evidence/strix-halo-model-memory.json). Contributor-published, CC0.

## Disposition

No CatalogItem, ResourceEstimate, calibration value or compatibility rule is
proposed. Contract v1 has no field for unified memory and no `vulkan` backend
value, so this device stays note-only.
