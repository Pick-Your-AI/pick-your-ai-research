"""Offline verification of frozen v1 contract pins, consumer provenance, and negative controls."""

from __future__ import annotations

import copy
import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
PINS_PATH = REPO_ROOT / "tests/fixtures/compatibility/pins.json"
COMPAT_DOC_PATH = REPO_ROOT / "docs/CONTRACT_COMPATIBILITY.md"
HANDOFF_DOC_PATH = REPO_ROOT / "docs/CONSUMER_HANDOFF.md"

EXPECTED_CLASSIFICATIONS = (
    "compatible",
    "intentionally breaking with a migration",
    "incompatible with a supported consumer",
    "unverified",
)


def sha256_bytes(path: Path) -> str:
    """Return the lowercase SHA-256 hex digest of a file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_baseline_pins(repo_root: Path, pins: dict[str, Any]) -> list[str]:
    """Validate frozen v1 package bytes and recorded website provenance against pins.

    Returns a list of diagnostic error strings (empty when valid).
    """
    errors: list[str] = []
    baseline = pins["baseline"]
    contract_dir = repo_root / baseline["path"]
    manifest_path = contract_dir / "IMPORT_MANIFEST.json"
    sums_path = contract_dir / "UPSTREAM_SHA256SUMS"

    if sha256_bytes(manifest_path) != baseline["import_manifest_sha256"]:
        errors.append("IMPORT_MANIFEST.json SHA-256 mismatch against baseline pin")
    if sha256_bytes(sums_path) != baseline["upstream_sha256sums_sha256"]:
        errors.append("UPSTREAM_SHA256SUMS SHA-256 mismatch against baseline pin")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("contract_version") != baseline["contract_version"]:
        errors.append(f"Unexpected manifest contract_version: {manifest.get('contract_version')!r}")

    manifest_entries = manifest.get("files", [])
    if len(manifest_entries) != baseline["expected_manifest_file_count"]:
        errors.append(
            f"Expected {baseline['expected_manifest_file_count']} manifest entries, found {len(manifest_entries)}"
        )

    website = pins["consumers"]["website"]
    website_hashes = {entry["path"]: entry["sha256"] for entry in website["files"]}
    if len(website_hashes) != website["recorded_file_count"]:
        errors.append("Website provenance file count mismatch")

    manifest_paths: set[str] = set()
    for entry in manifest_entries:
        rel_path = entry["path"]
        manifest_paths.add(rel_path)
        disk_path = contract_dir / rel_path
        if not disk_path.is_file():
            errors.append(f"Missing frozen file: {rel_path}")
            continue
        actual_hash = sha256_bytes(disk_path)
        if actual_hash != entry["sha256"]:
            errors.append(f"Manifest hash mismatch for {rel_path}")
        if website_hashes.get(rel_path) != actual_hash:
            errors.append(f"Website provenance hash mismatch for frozen file {rel_path}")

    drift_by_path = {
        item["path"]: item for item in baseline.get("recorded_adoption_metadata_drift", [])
    }
    disk_files = {
        p.relative_to(contract_dir).as_posix()
        for p in contract_dir.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix not in {".pyc", ".pyo"}
    }
    expected_files = manifest_paths | set(website_hashes)
    for extra in sorted(disk_files - expected_files):
        errors.append(f"Unrecorded file under {baseline['path']}: {extra}")
    for missing in sorted(expected_files - disk_files):
        errors.append(f"Recorded file missing on disk under {baseline['path']}: {missing}")

    for rel_path in sorted(disk_files - manifest_paths):
        actual_hash = sha256_bytes(contract_dir / rel_path)
        recorded_hash = website_hashes.get(rel_path)
        if actual_hash == recorded_hash:
            continue
        drift = drift_by_path.get(rel_path)
        if (
            drift is None
            or drift.get("vendored_sha256") != recorded_hash
            or drift.get("current_sha256") != actual_hash
        ):
            errors.append(f"Unrecorded adoption-metadata drift for {rel_path}")

    return errors


def validate_candidate_pin(candidate: dict[str, Any], baseline: dict[str, Any]) -> list[str]:
    """Validate candidate package metadata, rejecting incomplete or baseline-reusing entries."""
    errors: list[str] = []
    required_fields = ("path", "contract_version", "commit_sha", "digest_sha256")
    present = [field for field in required_fields if candidate.get(field) is not None]

    if not present:
        if candidate.get("status") != "unverified":
            errors.append("Empty candidate block must stay status='unverified'")
        return errors

    missing = [field for field in required_fields if not candidate.get(field)]
    if missing:
        errors.append(
            f"Incomplete candidate pin: missing {', '.join(missing)} when path/metadata is set"
        )
    if candidate.get("contract_version") == baseline["contract_version"]:
        errors.append("Candidate pin cannot reuse baseline contract_version 1.0.0")
    if candidate.get("digest_sha256") in (
        baseline["import_manifest_sha256"],
        baseline["upstream_sha256sums_sha256"],
    ):
        errors.append("Candidate pin cannot reuse frozen v1 digest")
    return errors


def validate_sibling_negative_control(control_path: Path, baseline: dict[str, Any]) -> list[str]:
    """Verify a sibling-version negative control is rejected as v1 and not accepted as verified."""
    data = json.loads(control_path.read_text(encoding="utf-8"))
    rejection_reasons: list[str] = []
    if data.get("contract_version") != baseline["contract_version"]:
        rejection_reasons.append(
            f"Not frozen v1: contract_version={data.get('contract_version')!r}"
        )
    if data.get("package_path") != baseline["path"]:
        rejection_reasons.append(
            f"Not frozen v1: package_path={data.get('package_path')!r}"
        )
    if data.get("synthetic") is True:
        rejection_reasons.append("Synthetic negative control cannot be accepted as verified candidate")
    return rejection_reasons


class ContractPinsTests(unittest.TestCase):
    """Offline tests for R587-1 contract pins, matrix docs, and negative controls."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.pins = json.loads(PINS_PATH.read_text(encoding="utf-8"))

    def test_baseline_and_recorded_website_provenance_match(self) -> None:
        self.assertEqual(validate_baseline_pins(REPO_ROOT, self.pins), [])

    def test_tampered_website_hash_fails_baseline_check(self) -> None:
        mutated = copy.deepcopy(self.pins)
        mutated["consumers"]["website"]["files"][0]["sha256"] = "0" * 64
        errors = validate_baseline_pins(REPO_ROOT, mutated)
        self.assertTrue(errors)

    def test_unrecorded_adoption_drift_fails_baseline_check(self) -> None:
        mutated = copy.deepcopy(self.pins)
        mutated["baseline"]["recorded_adoption_metadata_drift"] = []
        errors = validate_baseline_pins(REPO_ROOT, mutated)
        self.assertTrue(any("ADOPTION.md" in err for err in errors), errors)

    def test_pycache_is_ignored_while_real_unrecorded_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            shutil.copytree(REPO_ROOT / "contracts/v1", tmp_root / "contracts/v1")
            pycache_file = tmp_root / "contracts/v1/reference/__pycache__/evaluate.cpython-312.pyc"
            pycache_file.parent.mkdir(parents=True, exist_ok=True)
            pycache_file.write_bytes(b"pyc")
            self.assertEqual(validate_baseline_pins(tmp_root, self.pins), [])

            extra_file = tmp_root / "contracts/v1/extra.txt"
            extra_file.write_text("unrecorded", encoding="utf-8")
            errors = validate_baseline_pins(tmp_root, self.pins)
            self.assertIn("Unrecorded file under contracts/v1: extra.txt", errors)

    def test_candidate_pin_is_unverified_and_rejects_partial_or_v1_reuse(self) -> None:
        baseline = self.pins["baseline"]
        self.assertEqual(validate_candidate_pin(self.pins["candidate"], baseline), [])

        partial = {
            "status": "unverified",
            "path": "contracts/v1.1",
            "contract_version": None,
            "commit_sha": None,
            "digest_sha256": None,
        }
        partial_errors = validate_candidate_pin(partial, baseline)
        self.assertTrue(any("Incomplete candidate pin" in err for err in partial_errors), partial_errors)

        reused_v1 = {
            "status": "verified",
            "path": "contracts/v1.1",
            "contract_version": "1.0.0",
            "commit_sha": baseline["vendored_source_sha"],
            "digest_sha256": baseline["import_manifest_sha256"],
        }
        reuse_errors = validate_candidate_pin(reused_v1, baseline)
        self.assertTrue(any("cannot reuse baseline" in err for err in reuse_errors), reuse_errors)

    def test_sibling_version_negative_control_is_rejected(self) -> None:
        control = self.pins["negative_controls"][0]
        reasons = validate_sibling_negative_control(REPO_ROOT / control["path"], self.pins["baseline"])
        self.assertTrue(any("Not frozen v1" in reason for reason in reasons), reasons)
        self.assertTrue(any("Synthetic negative control" in reason for reason in reasons), reasons)

    def test_compatibility_docs_cover_classifications_boundaries_and_command(self) -> None:
        compat_text = COMPAT_DOC_PATH.read_text(encoding="utf-8")
        for label in EXPECTED_CLASSIFICATIONS:
            self.assertIn(f"`{label}`", compat_text)
        self.assertIn("Website", compat_text)
        self.assertIn("Catalog Pipeline", compat_text)
        self.assertIn('python3 -m unittest discover -s tests -p "test_contract_pins.py" -v', compat_text)

        handoff_text = HANDOFF_DOC_PATH.read_text(encoding="utf-8")
        self.assertIn("CONTRACT_COMPATIBILITY.md", handoff_text)


if __name__ == "__main__":
    unittest.main()
