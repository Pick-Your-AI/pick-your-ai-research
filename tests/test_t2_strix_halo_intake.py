"""Offline intake regression for the pinned Strix Halo contributor record."""
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_research import validate_tree


RECORD = Path("research/T2-infrastructure/measurements/ryzen-ai-max-395-llamacpp-2026-10-06.json")
NOTE = Path("research/T2-infrastructure/strix-halo-contributor-observations.md")
EXPECTED_REPEATS = {
    "bb-1": {"1": 28.18, "4": 64.75, "8": 78.29, "9": 28.37, "12": 36.65, "16": 46.63},
    "bb-2": {"1": 28.08, "4": 64.77, "8": 78.20, "9": 28.39, "12": 36.61, "16": 46.71},
    "bb-3": {"1": 28.32, "4": 64.61, "8": 78.23, "9": 28.33, "12": 36.70, "16": 46.65},
}


class StrixHaloIntake(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        target = self.root / RECORD
        target.parent.mkdir(parents=True)
        shutil.copy2(ROOT / RECORD, target)
        note = self.root / NOTE
        note.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / NOTE, note)
        evidence = self.root / "evidence"
        evidence.mkdir()
        for manifest in (ROOT / "evidence").glob("strix-halo*.json"):
            shutil.copy2(manifest, evidence / manifest.name)

    def tearDown(self):
        self.temporary.cleanup()

    def write_record(self, record):
        (self.root / RECORD).write_text(json.dumps(record), encoding="utf-8")

    def write_manifest(self, path, manifest):
        (self.root / "evidence" / path.name).write_text(json.dumps(manifest), encoding="utf-8")

    def test_pinned_record_and_manifests_pass_intake(self):
        self.assertEqual(validate_tree(self.root)[0], [])

    def test_every_pinned_repeat_and_width_is_checked(self):
        original = json.loads((self.root / RECORD).read_text(encoding="utf-8"))
        for repeat, widths in EXPECTED_REPEATS.items():
            for width, expected in widths.items():
                with self.subTest(repeat=repeat, width=width):
                    changed = json.loads(json.dumps(original))
                    changed["batched_decode"]["repeats"][repeat][width] = expected * 100
                    self.write_record(changed)
                    errors = validate_tree(self.root)[0]
                    self.assertTrue(any(f"{repeat}/width {width}" in error for error in errors), errors)

    def test_record_deletion_is_not_treated_as_an_optional_root(self):
        (self.root / RECORD).unlink()
        errors = validate_tree(self.root)[0]
        self.assertTrue(any("missing pinned Strix Halo contributor record" in error for error in errors), errors)

    def test_unrelated_temporary_root_does_not_require_record(self):
        with tempfile.TemporaryDirectory() as temporary:
            self.assertEqual(validate_tree(Path(temporary))[0], [])

    def test_evidence_ids_must_be_json_arrays(self):
        original = json.loads((self.root / RECORD).read_text(encoding="utf-8"))
        for section in ("batched_decode", "resident_memory"):
            ids = original[section]["evidence_ids"]
            for invalid in (None, 42, dict.fromkeys(ids)):
                with self.subTest(section=section, invalid=invalid):
                    changed = json.loads(json.dumps(original))
                    changed[section]["evidence_ids"] = invalid
                    self.write_record(changed)
                    errors = validate_tree(self.root)[0]
                    self.assertTrue(any("evidence IDs" in error for error in errors), errors)

    def test_unit_evidence_ids_and_manifest_hashes_are_checked(self):
        mutations = (
            ("unit", lambda record: record["batched_decode"].__setitem__("unit", "tokens/s")),
            ("evidence IDs", lambda record: record["batched_decode"]["evidence_ids"].pop()),
            ("manifest SHA-256", lambda record: record["sha256"].__setitem__(
                "strix-halo-batched-bench-summary", "0" * 64)),
        )
        original = json.loads((self.root / RECORD).read_text(encoding="utf-8"))
        for diagnostic, mutate in mutations:
            with self.subTest(diagnostic=diagnostic):
                changed = json.loads(json.dumps(original))
                mutate(changed)
                self.write_record(changed)
                errors = validate_tree(self.root)[0]
                self.assertTrue(any(diagnostic in error for error in errors), errors)

    def test_each_source_uri_version_and_digest_is_pinned(self):
        record = json.loads((self.root / RECORD).read_text(encoding="utf-8"))
        for path in sorted((ROOT / "evidence").glob("strix-halo*.json")):
            original = json.loads(path.read_text(encoding="utf-8"))
            evidence_id = original["id"]
            mutations = (
                ("source URI", lambda manifest: manifest.__setitem__(
                    "uri", f"https://example.org/{evidence_id}.txt")),
                ("source version", lambda manifest: manifest.__setitem__(
                    "version", "commit " + "0" * 40)),
                ("source SHA-256", lambda manifest: (
                    manifest.__setitem__("sha256", "0" * 64),
                    record["sha256"].__setitem__(evidence_id, "0" * 64),
                    self.write_record(record),
                )),
            )
            for diagnostic, mutate in mutations:
                with self.subTest(evidence_id=evidence_id, diagnostic=diagnostic):
                    changed = json.loads(json.dumps(original))
                    mutate(changed)
                    self.write_manifest(path, changed)
                    errors = validate_tree(self.root)[0]
                    self.assertTrue(any(
                        evidence_id in error and diagnostic in error for error in errors
                    ), errors)
                    self.write_manifest(path, original)
                    self.write_record(json.loads((ROOT / RECORD).read_text(encoding="utf-8")))
                    record = json.loads((self.root / RECORD).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
