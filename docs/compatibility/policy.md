# Proposed compatibility policy and pilot pins

This is a test contract, not an adoption decision, compatibility verdict, or production authorization. The imported Research v1 package remains byte-frozen. New versions must be staged separately and reviewed through #40 under the [adoption rules](../../contracts/v1/ADOPTION.md).

| Version pair / behavior | Proposed direction and evidence |
| --- | --- |
| Frozen v1 → unchanged v1 consumer | Reproduce the baseline at the pinned revisions, without migration. |
| Supported old inputs → candidate | The candidate producer/validator must accept established supported inputs. |
| Candidate outputs → unchanged enrolled consumer | Exercise representative candidate outputs with the consumer at its pinned revision, without rebuilding or migration. Report this separately from the input direction. |
| Candidate outputs → rebuilt or migrated consumer | For an intentional break, identify affected consumers and direction; demonstrate the unchanged consumer failure and the reviewed rebuild or migration passing separately. A rebuilt reader is not evidence of unchanged-reader behavior. |
| Unenrolled consumer/version pair | No compatibility promise; report unverified and identify missing enrollment, fixture, tooling or policy. |

Classify each result as **compatible** (both promised directions supported by evidence), **intentionally breaking with migration** (break and reviewed migration demonstrated), **incompatible** (a supported consumer or direction fails), or **unverified** (evidence or setup is missing). Do not call setup failures incompatibility or a producer-only schema pass a consumer pass. Record producer commit, candidate package path, declared version and manifest SHA-256, consumer and exact revision, direction, fixture, owner/provenance, expected and observed behavior and classification. Future checks must cover local reference resolution, generated types, runtime decoding, units and revision locks where relied upon. Fixture owners provide synthetic or approved shareable inputs and expected outcomes; the Research contract owner maintains producer fixtures, and the enrolled consumer owner maintains and reviews consumer fixtures and behavior. Ownership is a proposed responsibility, not evidence of acceptance.

The pilot enrolls Website revision `5430228e2e23a8fd18dd525b789071aa48313d41` for offline validation. Its vendor provenance selects Research commit `d4bdca479f78439b3b98e7418b37acbaccbaa63c`, path `contracts/v1`, version `1.0.0`, and manifest SHA-256 `ef6d5801eec10f3169e2bf84653e7026b33088e305a987991ec52faadcd7f554`. The separately pinned display-label sidecar is sourced at `d3548b303eaea7450615848db056f33f97d2cea6`, SHA-256 `526af0435348c025d041a21a81fc574c3e0797a307768c79ff36bc444a66f623`. The machine-readable pins are in [pilot-pins.json](pilot-pins.json). Catalog Pipeline is fixture-only; no actual reader or production adoption is enrolled. All other consumer/version pairs are unsupported until explicitly enrolled.

## Offline pin assertion

With local Git clones containing the pinned commits, run from Research root:

```sh
python3 scripts/check_compatibility_pins.py --research . --website /path/to/website --candidate-commit <full-commit> --candidate-path <package-path> --candidate-version <version> --candidate-manifest-sha256 <sha256>
python3 -m unittest discover -s tests -p "test_compatibility_pins.py" -v
```

The first command reads committed Git objects, checks the pilot pins and asserts the selected candidate manifest at the exact commit and path has the declared version and digest. Supply a candidate's own values; selecting v1 cannot establish a v2 result. It does not validate all package bytes, schemas, fixtures, consumer behavior, or compatibility; it performs no fetch or execution of consumer code. Unavailable objects and mismatches fail. Website's current updater selects `contracts/v1`; selecting a newer candidate here does not make that updater exercise it. Corpus, behavioral harness, CI and rollout belong to later child scopes.
