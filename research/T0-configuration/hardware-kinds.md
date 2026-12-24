# Hardware kinds: chip, module and system

Status: **unaccepted research proposal**, 2026-12-19. Refs #40. Frozen `contracts/v1/` is unchanged, and this is not an adopted `contracts/v2`.
Proposal owner: hardware repository lead (@Miliwal). Decision owners: see [Reviews needed](#reviews-needed).

This follows option B of the [#40 decision record](component-schema-compatibility.md#candidate-options): keep v1 and add a reviewed next version. It does not reopen option C.

## Decision needed

Should the next contract version replace the kind `accelerator` with `chip`, `module` and `system`, and describe memory as explicit pools?

## Problem

`accelerator` is one flat record for four things: the silicon, the card, the processing unit that runs a model, and the memory it uses. v1 describes it in three ways:

| Source | Meaning |
| --- | --- |
| [`component-registry.json`](../../contracts/v1/schemas/component-registry.json) | "Compute device capabilities, not an instance reservation." |
| [`DEPENDENCIES.md`](../../contracts/v1/docs/DEPENDENCIES.md) | `accelerator_ref` "points to a GPU SKU" |
| [`catalog-item.schema.json`](../../contracts/v1/schemas/catalog-item.schema.json) | `accelerator_type` is `gpu`, `tpu`, `npu` or `cpu`, and `vram_gb` is always required |

### What v1 does today

[`FrozenV1Gap`](../../tests/test_t0_hardware_kinds.py) runs these against the unmodified v1 evaluator, ruleset and fictional example build.

| Case | v1 result | Expected |
| --- | --- | --- |
| One 32 GB pool, GPU and NPU both selected, 48 GB required | `valid`: counts 64 GB | Reject |
| Device and runtime both list the backend `other` | Backend rule passes | Unknown: `other` is not one backend |
| Self-hosted on a CPU, no accelerator selected | Infrastructure rule fails | Allowed when the software supports that CPU |

Unified-memory, CPU and passively cooled devices also cannot be described. `vram_gb` is required, and extra spec fields are refused. `extensions` can hold such data, but no v1 rule reads it.

## Proposal

| Kind | Meaning | May contain |
| --- | --- | --- |
| `chip` | One package, such as a GPU or SoC, with one or more processing units | Processing units and on-package memory |
| `module` | A dependent part that carries chips and must be plugged into a host or carrier: graphics card, SXM or OAM module, system-on-module, M.2 card or USB stick | Chips and memory |
| `system` | A product that runs without being plugged into a host or carrier: phone, laptop, mini-PC, server | Chips, modules and memory |

**Module or system?** Ask whether it must be plugged into a host or carrier to run. If yes, it is a `module`. If no, it is a `system`. Needing a power supply, storage, memory sticks or a display does not make a product a module. Running its own operating system does not make a part a system.

| Product | Kind | Why |
| --- | --- | --- |
| Jetson Orin SoC | `chip` | Silicon |
| Jetson Orin module | `module` | Needs a carrier board |
| Jetson Orin developer kit | `system` | Module and carrier together |
| Single-board computer | `system` | Needs no host, although it is physically one board |
| Graphics card | `module` | Needs a host. Its GPU is the `chip`. |
| USB inference stick | `module` | Needs a host, even though it sits outside it |
| Blackwell GPU | `chip` | One package, although it contains more than one die |
| [GB200 Superchip](https://www.nvidia.com/en-us/data-center/gb200-nvl72/) | `module` | One Grace CPU and two Blackwell GPUs, joined by NVLink-C2C |
| [GB200 NVL72](https://www.nvidia.com/en-us/data-center/gb200-nvl72/) | `system` | A rack with 36 Grace CPUs and 72 Blackwell GPUs |

**Why `module` and not `board`?** Vendors already use it: SXM module, OAM module, M.2 module, system-on-module. `board` is easily confused with a motherboard or a single-board computer, which is a `system`. A `module` here always carries a processing unit, so a memory module is not one. The `form_factor` field says which type it is, and interfaces can still show "graphics card".

Memory is not a fourth kind. It is a field on a chip, module or system.

The exact shape is [`hardware-kinds/v0.1.0.schema.json`](hardware-kinds/v0.1.0.schema.json). `compute_profile` stays as it is, for rented capacity.

- **Processing unit:** one CPU, GPU, NPU, TPU or other unit inside a chip, with its own architecture, backends, precisions and throughput. It is not called an engine, because v1 uses `inference_engine` for software.
- **Architecture:** the design a processing unit is built on, as its maker names it. One chip can contain several, and many chips can share one. It never implies a backend, a precision or a speed.
- **Memory pool:** one physical pool, listing which processing units can use it. It is declared once, on the part whose maker fixes its size.
- **Path:** `gpu0.chip.gpu` means the processing unit `gpu`, in component `chip`, in component `gpu0`. Two identical cards are two components.

### Constraints

| Enforced by | Constraint |
| --- | --- |
| Schema | Every object refuses unknown fields. Every fixed vocabulary is a closed list. Sizes are above zero. |
| Schema | `other` is not a backend. An unlisted backend needs a schema change. |
| Schema | A pool has one fixed size or a list of options, never both. |
| Schema | A component is one chip or one module. Modules hold only chips, so nesting cannot loop. |
| Schema | Form factor, host interface and slot width must agree. |
| Schema | A cooling record must say whether the part depends on chassis airflow. A fan-cooled card cannot. |
| Schema | A source URL is required when the status is `verified` or `unverified`. |
| Catalog check | References resolve to the right kind. IDs, aliases and local names are unique. |
| Catalog check | A pool names processing units that exist. None can address more than the pool holds. |

### Unknown values

Only identity and structure are required. A missing capacity, backend list or cooling record means **not known**. It produces `unknown`, never a pass. A value absent from a list is also `unknown`, because no list here claims to be complete (CD-3).

### Memory rule

This applies the [CD-2 physical-pool decision](component-schema-compatibility.md#cd-2-explicit-physical-pool-accounting-decision--2026-10-18) in a reduced form. The caller supplies a placement. Each stored byte range is charged once to one pool, and each pool is checked on its own. Pools are never summed into one capacity, and memory already in use must be stated, even when it is zero.

It does not replace CD-2's scenarios, ranks or evidence bindings, and it does not estimate how much memory a model needs.

## Migration and v1 consumers

| v1 | Proposed |
| --- | --- |
| `accelerator`, a card | `module` + `chip`. The old ID is kept as a `research.v1_id` alias. |
| `accelerator`, an SoC | `chip`, with the pool on the product that fixes its size |
| `vram_gb` | A pool used by one processing unit |
| `accelerator_ref` + `accelerator_count` | References to modules or chips, one component each |
| Selection `device_count` | The processing units named in the placement |
| Backend `other` | A named backend, or absent |

A module with one processing unit, one fixed pool and a recorded v1 ID can be projected to a v1 `accelerator`. Everything else is withheld with a reason, as in the existing CD-7 approach. Saved v1 builds keep their IDs, versions and results.

**Affected:**

- **v1 rules:** the 11 that name `accelerator` need successors.
- **Data:** accelerator proposals and the pricebooks that reference them.
- **Clients:** website, Voice Builder, Android and Apple each hold a v1 copy.
- **#538:** it plans `cat.accelerator.*` IDs. Those should wait for this decision, as its model-hierarchy IDs already do.

## Evidence and limits

- All fixtures are fictional. No vendor fact is asserted, and no existing record is converted.
- The prototype shows the shape is consistent. It does not measure capacity, backend support or thermal behaviour.
- The module cooling check covers only a stated airflow dependency.

Run `python -m unittest discover -s tests -p test_t0_hardware_kinds.py -v`.

## Open questions

1. Can a `module` contain other modules, such as a server baseboard that holds eight GPU modules?
2. How is memory that another chip can reach described, such as GPU memory that the CPU reads over NVLink-C2C? A pool declared on a chip can only name that chip's own processing units.
3. Should a rack list its servers as systems, or only its modules?
4. Should `term.compute.accelerator` be deprecated in the dictionary instead of frozen?
5. Do hardware IDs use `cat.chip.*`, `cat.module.*` and `cat.system.*`?

## Reviews needed

| Reviewer | Decision |
| --- | --- |
| #40 assignees (@tynamite, @zwright8) | Kinds, IDs and how this enters the next version |
| @CompleteDotTech | Contract ownership and the effect on #538 |
| T2 owner (@Mattycodes69) | Processing unit, pool and module fields |
| Website, Voice Builder, Android and Apple owners | Migration and projection |

Acceptance would still need a versioned contract package with its own generator, rules and receiving-client checks.
