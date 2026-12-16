# Contract compatibility matrix and consumer pins

Scope: R587-1 (parent `#587`), citing [#40](../research/T0-configuration/component-schema-compatibility.md) without promoting that proposal to accepted policy. This document records supported version-pair directions, the four evidence classifications, exact package and consumer pins, fixture ownership, and offline pin verification limits. No bytes under `contracts/v1/` are modified here.

## Evidence classifications

Every `(producer version, reader version, consumer revision)` compatibility row uses one of four classifications:

- `compatible` — Exercised against the pinned producer and consumer artifacts and passes the declared direction without schema or semantic breakage.
- `intentionally breaking with a migration` — A newer contract or reader breaks compatibility with an older payload or reader, accompanied by a documented migration path or adapter.
- `incompatible with a supported consumer` — Fails against a supported consumer's validator or runtime contract without an accepted migration path.
- `unverified` — Not exercised against real consumer artifacts, or blocked because no candidate package exists yet.

## Pinned baselines and consumer boundaries

- **Research frozen v1 baseline (`contracts/v1`, version `1.0.0`)**: The 43-file frozen package is identified by `contracts/v1/IMPORT_MANIFEST.json` (SHA-256 `ef6d5801eec10f3169e2bf84653e7026b33088e305a987991ec52faadcd7f554`) and `contracts/v1/UPSTREAM_SHA256SUMS` (SHA-256 `0587a133436268bc03684ad61ff29f3bd1a12eb83db8a497eabdbb8fd8803e15`). A commit SHA alone is not a sufficient identifier: the 46-file vendored tree at commit `d4bdca479f78439b3b98e7418b37acbaccbaa63c` differs from inspected `main` (`54d2e4b0db72058cf6a018c606c38b0b78e375c7`) in one adoption-metadata file (`contracts/v1/ADOPTION.md`: `776696d62f1a50e14c6674bf4fc64e5412c75728887fc3ce4c63535df5800f5f` vs vendored `15d7a9a7eaea1ff1f6cfdaded564db1fa9503c1db9da2ae7ee5035a5be881d4f`, updated in `#586`), while all 43 frozen package entries remain byte-identical.
- **Website pilot consumer (`Pick-Your-AI/pick-your-ai-website` at `cf5a9148b35b00e9dc4a42e5e58132a0e5976971`)**: Vendors `1.0.0` from `d4bdca479f78439b3b98e7418b37acbaccbaa63c` (46 files recorded in `contracts/PROVENANCE.json`). The reader uses Ajv `8.20.0` with `ajv-formats` `3.0.1`, compiled standalone validators, and generated TypeScript types (`src/contracts/generated/`). Objects are closed (only `^x_` keys inside `extensions` are tolerated) and `date-time` / `uri` string formats are enforced; `scripts/contracts.mjs` and `generate-contract-types.mjs` hard-code `contracts/v1` and the `/v1/` `$id` base, so adopting a new contract version requires a website rebuild rather than only a pin bump.
- **Catalog Pipeline (`Pick-Your-AI/pick-your-ai-catalog-pipeline`)**: Fixture-only / unsupported consumer boundary. Its conformance scope targets `catalog-pipeline-draft-0.1.0`, explicitly does not adopt or modify frozen builder v1, keeps synthetic compatibility matrices with `receiving_acceptance: unknown`, and vendors no `contracts/v1/` package.
- **Candidate package (`contracts/v1.1/`)**: Not yet present (`null` / `unverified` in `tests/fixtures/compatibility/pins.json`, never pre-filled with v1 values). Under the `#40` proposal (`research/T0-configuration/component-schema-compatibility.md`), `v1.1` is proposed as additive (`1.0.0` documents -> `1.1.0` reader only); `1.1.0` documents -> `1.0.0` reader is not promised, and closed v1 Website schemas reject additions outside `extensions`.

## Compatibility matrix

| Producer version | Reader version | Consumer & pinned revision | Direction / mode | Exercised scope | Classification | Fixture owner |
| --- | --- | --- | --- | --- | --- | --- |
| `1.0.0` | `1.0.0` | Website `cf5a9148b35b00e9dc4a42e5e58132a0e5976971` (pin `d4bdca479f78439b3b98e7418b37acbaccbaa63c`) | Unchanged reader behavior (`1.0.0 -> 1.0.0`) | Identity baseline: compiled Ajv validators reading `1.0.0` payloads; proves nothing about other version pairs | `compatible` | Research (`contracts/v1/examples`) & Website (`contracts/PROVENANCE.json`) |
| `1.1.0` (proposed) | `1.1.0` (proposed) | Website rebuild (`contracts:types` + `contracts:verify -- --upstream`) | Rebuild after re-vendor | Not exercised; no `contracts/v1.1/` package or website rebuild exists | `unverified` | Research & Website |
| `1.0.0` | `1.1.0` (proposed) | Website migration (`#40` `x_t0_*` projection / adapter) | Older data into newer reader (`1.0.0 -> 1.1.0`) | Synthetic prototype only under `tests/`; not an accepted v1.1 reader | `unverified` | Research (`tests/`) |
| `1.1.0` (proposed) | `1.0.0` | Website `cf5a9148b35b00e9dc4a42e5e58132a0e5976971` (unchanged reader) | Newer data into older reader (`1.1.0 -> 1.0.0`) | Not promised by `#40`; closed v1 schemas reject non-`extensions` fields | `unverified` | Research (`tests/fixtures/compatibility/synthetic-v1.1-control/`) |
| `draft-0.1.0` | `1.0.0` / `draft-0.1.0` | Catalog Pipeline (no frozen v1 vendored) | Unsupported / fixture-only boundary | Catalog Pipeline uses synthetic draft records (`receiving_acceptance: unknown`) and does not consume frozen v1 | `unverified` | Catalog Pipeline |

## Fixture ownership

- **Research**: Owns `contracts/v1/examples/` (synthetic baseline examples) and `tests/fixtures/compatibility/` (`pins.json` and the synthetic `v1.1.0` sibling negative control).
- **Website**: Owns `contracts/PROVENANCE.json` and generated validators/types under `src/contracts/generated/`.
- **Catalog Pipeline**: Owns its synthetic `catalog-pipeline-draft-0.1.0` fixtures; not a supported frozen-v1 consumer.

## Offline verification command and limits

Run the offline pin and negative-control suite from the repository root:

```bash
python3 -m unittest discover -s tests -p "test_contract_pins.py" -v
```

**Limits**: This check verifies local `contracts/v1/` file bytes against `IMPORT_MANIFEST.json`, `UPSTREAM_SHA256SUMS`, the recorded `ADOPTION.md` metadata drift entry, and the recorded snapshot of Website's `contracts/PROVENANCE.json` at `cf5a9148b35b00e9dc4a42e5e58132a0e5976971`. Live cross-repository verification against Website remains `npm run contracts:verify -- --upstream` executed in a Website checkout at that revision.
