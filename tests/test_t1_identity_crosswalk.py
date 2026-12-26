"""Negative controls for the actual closed-cohort T1 research assessment."""
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('t1_crosswalk', ROOT / 'scripts/validate_t1_identity_crosswalk.py')
CROSSWALK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CROSSWALK)


class T1IdentityCrosswalkTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        for relative in (*CROSSWALK.INPUTS, CROSSWALK.DIRECTORY + 'manifest.json',
                         CROSSWALK.DIRECTORY + 'rows.jsonl', CROSSWALK.CHECKPOINT_INPUTS_FILE):
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, target)
        self.path = self.root / CROSSWALK.DIRECTORY / 'rows.jsonl'
        self.rows = [json.loads(line) for line in self.path.read_text().splitlines()]

    def write_rows(self):
        self.path.write_text(''.join(json.dumps(row) + '\n' for row in self.rows))

    def reject(self, message):
        with self.assertRaisesRegex(ValueError, message):
            CROSSWALK.validate(self.root)

    def test_committed_full_cohort_and_qualified_examples(self):
        self.assertEqual(CROSSWALK.validate(ROOT), 248)
        self.assertEqual(CROSSWALK.validate(ROOT, input_set=CROSSWALK.CHECKPOINT_INPUT_SET), 248)
        by_name = {row['candidate']: row for row in self.rows}
        self.assertEqual(by_name['BAAI/bge-m3']['identity_refs'][0]['state'],
                         'recorded_repository_locator')
        self.assertEqual(by_name['Marble2 Developer API']['assessment'],
                         'service_requires_release_binding')
        self.assertEqual(by_name['Graphormer model/backbone recipes']['next_action'],
                         'select_fitted_artifact')
        snapshot = by_name['omni-moderation-2024-09-26']
        self.assertEqual(snapshot['assessment'], 'recorded_snapshot_name')
        self.assertEqual(snapshot['known_unknowns'], 'snapshot_route_unresolved')
        self.assertEqual(sum(row['recorded_type'] != 'model' for row in self.rows), 15)

    def test_input_byte_change_is_stale_even_when_json_meaning_is_unchanged(self):
        source = self.root / CROSSWALK.INPUTS[1]
        source.write_bytes(source.read_bytes() + b'\n')
        self.reject('input bytes changed')

    def test_checkpoint_snapshot_accepts_pinned_inputs_and_rejects_appendix(self):
        note_path = CROSSWALK.NOTES[0]
        records = [{'model': f'synthetic-{i}', 'artifact_type': 'model', 'source_ids': ['S01']}
                   for i in range(248)]
        inputs = {CROSSWALK.INVENTORY: json.dumps({'records': records}).encode(),
                  CROSSWALK.SOURCE_REGISTER: json.dumps({'sources': [{'id': 'S01', 'urls': []}]}).encode()}
        for note in CROSSWALK.NOTES:
            inputs[note] = (''.join(f'| synthetic-{i} (fixture) |\n' for i in range(248)).encode()
                            if note == note_path else b'Synthetic note\n')
        pins = {name: (hashlib.sha256(raw).hexdigest(), len(raw) if name in CROSSWALK.NOTES else -1)
                for name, raw in inputs.items()}
        checkpoint_inputs = dict(inputs)
        checkpoint_inputs[note_path] = (
            inputs[note_path] + b'\n| synthetic-0 (later appendix) | Synthetic fixture |\n'
        )
        for name, raw in checkpoint_inputs.items():
            (self.root / name).write_bytes(raw)
        manifest_path = self.root / CROSSWALK.DIRECTORY / 'manifest.json'
        manifest = json.loads(manifest_path.read_bytes())
        manifest['inputs'] = {name: value[0] for name, value in pins.items()}
        manifest_path.write_text(json.dumps(manifest))
        rows = []
        for i, record in enumerate(records):
            rows.append({'row_index': i, 'row_sha256': CROSSWALK.record_digest(record),
                         'candidate': record['model'], 'recorded_type': 'model', 'source_ids': ['S01'],
                         'note_refs': [{'path': note_path, 'line': i + 1}],
                         'verification': 'local_derivation_only', 'assessment': 'candidate_requires_identity_review',
                         'identity_refs': [], 'known_unknowns': 'identity_unresolved', 'next_action': 'review_identity'})
        self.path.write_text(''.join(json.dumps(row) + '\n' for row in rows))
        receipt_path = self.root / CROSSWALK.CHECKPOINT_INPUTS_FILE
        checkpoint_hashes = {name: hashlib.sha256(raw).hexdigest()
                             for name, raw in checkpoint_inputs.items()}
        self.assertNotEqual(checkpoint_hashes[note_path], manifest['inputs'][note_path])
        receipt = {**CROSSWALK.CHECKPOINT_PROVENANCE, 'inputs': checkpoint_hashes}
        receipt_path.write_text(json.dumps(receipt))
        with patch.object(CROSSWALK, 'INPUT_PINS', pins), patch.object(
                CROSSWALK, 'CHECKPOINT_INPUT_MAP_SHA256', CROSSWALK.record_digest(receipt['inputs'])):
            self.assertEqual(CROSSWALK.validate(self.root, input_set=CROSSWALK.CHECKPOINT_INPUT_SET), 248)
            with (self.root / note_path).open('ab') as output:
                output.write(b'\nSynthetic appendix\n')
            with self.assertRaisesRegex(ValueError, 'pinned checkpoint snapshot'):
                CROSSWALK.validate(self.root, input_set=CROSSWALK.CHECKPOINT_INPUT_SET)

    def test_symlinked_inputs_manifest_rows_and_receipt_are_rejected(self):
        targets = [
            (CROSSWALK.INPUTS[0], CROSSWALK.HISTORICAL_INPUT_SET),
            (CROSSWALK.DIRECTORY + 'manifest.json', CROSSWALK.HISTORICAL_INPUT_SET),
            (CROSSWALK.DIRECTORY + 'rows.jsonl', CROSSWALK.HISTORICAL_INPUT_SET),
            (CROSSWALK.CHECKPOINT_INPUTS_FILE, CROSSWALK.CHECKPOINT_INPUT_SET),
        ]
        for relative, input_set in targets:
            with self.subTest(relative=relative, input_set=input_set):
                path = self.root / relative
                original = path.read_bytes()
                backing = self.root / (path.name + '.target')
                backing.write_bytes(original)
                path.unlink()
                path.symlink_to(backing)
                try:
                    with self.assertRaisesRegex(ValueError, 'input symlinks are not accepted'):
                        CROSSWALK.validate(self.root, input_set=input_set)
                finally:
                    path.unlink()
                    path.write_bytes(original)
                    backing.unlink()

    def test_checkpoint_receipt_cannot_repin_an_input(self):
        receipt_path = self.root / CROSSWALK.CHECKPOINT_INPUTS_FILE
        receipt = json.loads(receipt_path.read_bytes())
        receipt['inputs'][CROSSWALK.INVENTORY] = '0' * 64
        receipt_path.write_text(json.dumps(receipt))
        with self.assertRaisesRegex(ValueError, 'checkpoint input map differs'):
            CROSSWALK.validate(self.root, input_set=CROSSWALK.CHECKPOINT_INPUT_SET)

    def test_appended_claim_is_outside_the_historical_note_prefix(self):
        row = self.rows[0]
        note = self.root / row['note_refs'][0]['path']
        with note.open('ab') as output:
            output.write(f"\n| {row['candidate']} (later note) | Synthetic fixture |\n".encode('utf-8'))
        self.assertEqual(CROSSWALK.validate(self.root), 248)

    def test_edit_or_truncation_inside_a_historical_note_is_rejected(self):
        relative = self.rows[0]['note_refs'][0]['path']
        note = self.root / relative
        original = note.read_bytes()
        pinned_size = CROSSWALK.INPUT_PINS[relative][1]
        for operation, content in [('edit', b'!' + original[1:]),
                                   ('truncate', original[:pinned_size - 1])]:
            with self.subTest(operation=operation):
                note.write_bytes(content)
                self.reject('input bytes changed')

    def test_coordinated_inventory_and_manifest_rehash_is_rejected(self):
        relative = CROSSWALK.INVENTORY
        inventory = self.root / relative
        records = json.loads(inventory.read_bytes())
        record = records['records'][0]
        record['selection_caveat'] = 'Synthetic replacement for testing.'
        changed = json.dumps(records).encode('utf-8')
        inventory.write_bytes(changed)

        manifest_path = self.path.with_name('manifest.json')
        manifest = json.loads(manifest_path.read_bytes())
        manifest['inputs'][relative] = hashlib.sha256(changed).hexdigest()
        manifest_path.write_text(json.dumps(manifest))
        self.rows[0]['row_sha256'] = CROSSWALK.record_digest(record)
        self.write_rows()
        self.reject('input hash differs from version 1 baseline')

    def test_manifest_scope_cannot_be_rewritten(self):
        manifest_path = self.path.with_name('manifest.json')
        manifest = json.loads(manifest_path.read_bytes())
        manifest['scope'] = 'Synthetic alternate scope for testing.'
        manifest_path.write_text(json.dumps(manifest))
        self.reject('version 1 assessment metadata changed')

    def test_missing_extra_and_reordered_rows_are_not_a_smaller_denominator(self):
        original = self.rows[:]
        for changed in (original[:-1], original + [original[0]], original[::-1]):
            with self.subTest(length=len(changed)):
                self.rows = changed
                self.write_rows()
                self.reject('cohort row count|row identity/order')

    def test_row_binding_cannot_change_candidate_source_or_hash(self):
        original = json.loads(json.dumps(self.rows[0]))
        for key, value in [('candidate', 'different'), ('source_ids', ['R26']),
                           ('row_sha256', '0' * 64), ('row_index', False)]:
            with self.subTest(key=key):
                self.rows[0] = {**original, key: value}
                self.write_rows()
                self.reject('inventory binding|record hash|row identity/order')

    def test_claim_pointer_and_boolean_line_alias_are_rejected(self):
        self.rows[0]['note_refs'][0]['line'] = 1
        self.write_rows()
        self.reject('claim-note references')
        self.rows[0]['note_refs'][0]['line'] = True
        self.write_rows()
        self.reject('claim-note references|note line')

    def test_document_revision_cannot_be_promoted_to_weight_pin(self):
        locator = next(row for row in self.rows if row['identity_refs']
                       and row['identity_refs'][0]['state'] == 'recorded_repository_locator')
        locator['identity_refs'][0]['checkpoint_sha256'] = '0' * 64
        self.write_rows()
        self.reject('source-document locator differs')

    def test_wrong_repository_or_revision_is_not_a_matching_locator(self):
        locator = next(row for row in self.rows if row['assessment'] == 'recorded_repository_locator')
        locator['identity_refs'][0]['document_revision'] = '0' * 40
        self.write_rows()
        self.reject('source-document locator differs')

    def test_unverified_row_cannot_claim_verification_or_rights(self):
        self.rows[0]['verification'] = 'independently_verified'
        self.write_rows()
        self.reject('verification upgraded')
        self.rows[0]['verification'] = 'local_derivation_only'
        self.rows[0]['publication_eligible'] = True
        self.write_rows()
        self.reject('invalid keys')

    def test_recipe_cannot_be_relabelled_as_a_release(self):
        row = next(row for row in self.rows if row['recorded_type'] == 'architecture_recipe')
        row['assessment'] = 'recorded_repository_locator'
        self.write_rows()
        self.reject('unsupported assessment')

    def test_unknown_profile_and_required_disposition_cannot_disappear(self):
        self.rows[0]['known_unknowns'] = ''
        self.write_rows()
        self.reject('unresolved fields')
        self.rows = [json.loads(line) for line in (ROOT / CROSSWALK.DIRECTORY / 'rows.jsonl').read_text().splitlines()]
        row = next(row for row in self.rows if row['recorded_type'] != 'model')
        row['disposition_note'] = ' '
        self.write_rows()
        self.reject('specific disposition')

    def test_duplicate_keys_and_nonfinite_numbers_are_rejected_before_interpretation(self):
        self.path.write_text('{"row_index":0,"row_index":1}\n')
        self.reject('duplicate JSON key')
        self.path.write_text('{"row_index":NaN}\n')
        self.reject('non-finite JSON number')
        self.path.write_text('{"row_index":1e999}\n')
        self.reject('non-finite JSON number')

    def test_manifest_cannot_read_extra_paths_or_shrink_the_cohort(self):
        path = self.root / CROSSWALK.DIRECTORY / 'manifest.json'
        manifest = json.loads(path.read_text())
        manifest['inputs']['../../outside.json'] = '0' * 64
        path.write_text(json.dumps(manifest))
        self.reject('exactly the eight declared inputs')
        del manifest['inputs']['../../outside.json']
        manifest['row_count'] = 247
        path.write_text(json.dumps(manifest))
        self.reject('all 248 rows')


if __name__ == '__main__':
    unittest.main()
