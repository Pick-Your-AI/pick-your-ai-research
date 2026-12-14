"""Successor-contract and storage integration checks (research only).

Offline by default. Set PYA_SOURCE_MANIFEST to a JSON file of the form
{"<repo key>": {"root": "<local clone>"}} to re-read every fixture value from
its pinned public commit with `git show` (nothing is checked out or written).
"""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tests'))
import t0_successor_integration_prototype as p  # noqa: E402

FIXTURE = json.loads((ROOT / 'tests/fixtures/t0-successor-integration.json').read_text())
HARDWARE_KINDS = {'cpu', 'motherboard', 'memory_module', 'cooler', 'chassis', 'psu', 'gpu', 'system'}
MANIFEST_KEY = {
    'research': 'research', 'schema_ids': 'schema', 'schema_registries': 'schema',
    'schema_models': 'schema', 'schema_storage': 'schema', 'hardware': 'hardware',
    'voice_builder': 'voice-builder', 'catalog_pipeline': 'catalog-pipeline', 'datasets': 'datasets',
}


def classify(entry):
    if entry['source'] == 'hardware':
        return p.classify_hardware(entry['value'], entry['kind'], HARDWARE_KINDS)
    return p.classify(entry['value'], entry['kind'])


class IdentifierFit(unittest.TestCase):
    def test_observed_identifiers_classify_as_documented(self):
        for entry in FIXTURE['observed_ids']:
            with self.subTest(value=entry['value']):
                v1_valid, canonical, adoption, minted = classify(entry)
                expect = entry['expect']
                self.assertEqual(v1_valid, expect['v1_valid'])
                self.assertEqual(canonical, expect['canonical'])
                self.assertEqual(adoption, expect['adoption'])
                self.assertEqual(minted, expect.get('mint'))
                if minted:
                    self.assertTrue(p.V1_ID.fullmatch(minted), 'minted id must stay v1-valid')
                if 'ref' in expect:
                    self.assertEqual(list(p.parse_ref(entry['value'])), expect['ref'])

    def test_synthetic_sources_are_labelled_individually(self):
        self.assertNotIn('synthetic', FIXTURE)
        for entry in FIXTURE['observed_ids']:
            fictional = 'synthetic' in entry['path'] or entry['path'].startswith('examples/')
            with self.subTest(value=entry['value']):
                self.assertEqual(entry.get('synthetic', False), fictional)
                if fictional:
                    self.assertIn('fictional', entry['note'])

    def test_every_canonical_id_is_also_a_v1_id(self):
        for entry in FIXTURE['observed_ids']:
            if p.is_canonical(entry['value']):
                self.assertTrue(p.V1_ID.fullmatch(entry['value']), entry['value'])

    def test_model_hierarchy_prefixes_need_a_namespace_decision(self):
        # Schema PR #4 uses rel./art./off.; schema PR #3 registers none of them and
        # assigns release/family/offering to applications.
        for prefix in ('rel', 'art', 'off'):
            self.assertNotIn(prefix, p.NAMESPACES)
        for prefix in ('release', 'family', 'offering'):
            self.assertEqual(p.NAMESPACES[prefix], 'applications')
        # Proposed resolution: pipeline kind names under cat., once accepted.
        kinds = frozenset({'model_family', 'model_release', 'model_artifact', 'provider_offering'})
        _, _, adoption, minted = p.classify('qwen-qwen3-8b', 'model_release', kinds)
        self.assertEqual((adoption, minted), ('alias', 'cat.model_release.qwen-qwen3-8b'))
        _, _, adoption, _ = p.classify('qwen-qwen3-8b', 'model_release')
        self.assertEqual(adoption, 'unmapped', 'no minting before the kind is accepted')

    def test_hardware_kind_reusing_a_v1_name_is_never_minted_into_it(self):
        self.assertIn('storage', p.V1_KINDS)
        _, _, adoption, minted = p.classify_hardware('samsung-990-pro-2tb', 'storage', HARDWARE_KINDS)
        self.assertEqual((adoption, minted), ('kind_collision', None))
        example = FIXTURE['v1_kinds_from_hardware_with_v1_name']['v1_example']
        item = json.loads((ROOT / example['path']).read_text())
        self.assertEqual((item['id'], item['kind']), (example['id'], 'storage'))

    def test_spelling_never_merges_entities(self):
        # The same slug under two kinds stays two ids.
        a = p.classify('nvidia-rtx-pro-6000-blackwell-workstation', 'accelerator')[3]
        g = p.classify('nvidia-rtx-pro-6000-blackwell-workstation', 'gpu', frozenset({'gpu'}))[3]
        self.assertNotEqual(a, g)

    def test_reference_text_rejects_malformed_values(self):
        for bad in ('cat.model.x', 'cat.model.x@', 'Cat.model.x@1', 'cat.model.x@1 2', 'unknownns.x@1'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                p.parse_ref(bad)
        self.assertEqual(p.parse_ref('cat.accelerator.x@2.0.0+B'), ('cat.accelerator.x', '2.0.0+B'))


class VersionFit(unittest.TestCase):
    def test_two_versions_of_one_id_cannot_share_a_v1_projection(self):
        members = [(v['id'], v['version']) for v in FIXTURE['observed_versions']]
        self.assertEqual(p.v1_projection_conflicts(members), ['nvidia-geforce-rtx-5090'])
        for member in members:
            self.assertEqual(p.v1_projection_conflicts([member]), [])

    def test_current_research_intake_holds_one_version_per_id(self):
        ids = {}
        for path in sorted((ROOT / 'catalog/proposals').glob('*.json')):
            item = json.loads(path.read_text())
            ids.setdefault(item['id'], set()).add(item['version'])
        self.assertEqual([i for i, v in ids.items() if len(v) > 1], [])
        self.assertEqual(ids['nvidia-geforce-rtx-5090'], {'2026-10-18'})


class NullSemantics(unittest.TestCase):
    def test_absent_licence_stays_absent(self):
        states = {}
        for path in sorted((ROOT / 'catalog/proposals').glob('*.json')):
            state = p.license_state(json.loads(path.read_text()))
            states[state] = states.get(state, 0) + 1
        self.assertGreater(states.get(p.ABSENT, 0), 0)
        self.assertGreater(states.get('asserted', 0), 0)
        self.assertEqual(p.license_state({'license': {'spdx_id': 'NOASSERTION'}}), 'unknown')
        self.assertEqual(p.license_state({}), p.ABSENT)

    def test_successor_pricebook_projects_to_a_valid_v1_pricebook(self):
        base = json.loads((ROOT / 'contracts/v1/examples/pricebook.json').read_text())
        successor = copy.deepcopy(base)
        known_zero = copy.deepcopy(base['rates'][0])
        known_zero.update({'id': 'synthetic-egress-free', 'meter': 'egress_internet_gb',
                           'unit_price': {'amount': '0', 'currency': base['rates'][0]['unit_price']['currency']}})
        successor['rates'].append(known_zero)
        successor['x_availability'] = [{'catalog_item_id': base['rates'][0]['catalog_item_id'],
                                         'state': 'unknown', 'reason': 'synthetic: no price shown'}]
        projected, withheld = p.project_v1_pricebook(successor)
        self.assertEqual(withheld, ['synthetic-egress-free'])
        self.assertEqual(projected, base)
        errors = list(p.v1_validator('pricebook.schema.json').iter_errors(projected))
        self.assertEqual(errors, [])
        # Without projection, v1 rejects the successor document.
        self.assertTrue(list(p.v1_validator('pricebook.schema.json').iter_errors(successor)))
        # The known zero is kept in the successor document, not dropped as missing.
        self.assertEqual(successor['rates'][-1]['unit_price']['amount'], '0')

    def test_projected_rates_do_not_share_nested_values_with_source(self):
        source = json.loads((ROOT / 'contracts/v1/examples/pricebook.json').read_text())
        original = copy.deepcopy(source)
        projected, _ = p.project_v1_pricebook(source)
        projected['rates'][0]['unit_price']['amount'] = '100'
        self.assertEqual(source, original)


class DigestBoundary(unittest.TestCase):
    def setUp(self):
        self.original = (ROOT / 'contracts/v1/examples/catalog.json').read_bytes()
        manifest = json.loads((ROOT / 'contracts/v1/IMPORT_MANIFEST.json').read_text())
        rows = manifest['files'] if isinstance(manifest, dict) else manifest
        self.recorded = next(r['sha256'] for r in rows if r['path'] == 'examples/catalog.json')

    def test_digest_names_bytes_not_json_content(self):
        self.assertEqual(p.sha256_hex(self.original), self.recorded)
        projection = p.reencode(self.original)
        self.assertEqual(json.loads(projection), json.loads(self.original))
        self.assertNotEqual(p.sha256_hex(projection), self.recorded)

    def test_received_bytes_win_and_the_pointer_must_name_them(self):
        generated = p.reencode(self.original)
        served, digest = p.served_artifact(self.original, generated)
        self.assertEqual((served, digest), (self.original, self.recorded))
        self.assertTrue(p.pointer_matches(self.recorded, served))
        self.assertFalse(p.pointer_matches(p.sha256_hex(generated), served))
        served, digest = p.served_artifact(None, generated)
        self.assertEqual(served, generated)

    def test_non_equal_received_bytes_are_refused(self):
        changed = json.loads(self.original)
        changed['revision'] = changed['revision'] + 1
        with self.assertRaises(ValueError):
            p.served_artifact(json.dumps(changed).encode(), p.reencode(self.original))

    def test_equality_matches_jsonb_scalar_semantics(self):
        # Observed on PostgreSQL 18.7: '1'::jsonb = '1.0'::jsonb, 'true' <> '1',
        # long decimals stay distinct, invalid UTF-8 is refused.
        p.served_artifact(b'{"a":[1]}', b'{"a": [1.0]}')
        refused = [
            (b'{"a":{"b":true}}', b'{"a":{"b":1}}'),
            (b'{"a":[false]}', b'{"a":[0]}'),
            (b'{"a":null}', b'{"a":0}'),
            (b'{"a":0.10000000000000000001}', b'{"a":0.1}'),
            (b'{"a":"1"}', b'{"a":1}'),
            (b'{"a":"\xff"}', b'{"a":"x"}'),
            (b'{"a":1,"a":2}', b'{"a":2}'),
            (b'{"a":NaN}', b'{"a":NaN}'),
        ]
        for received, generated in refused:
            with self.subTest(received=received), self.assertRaises(ValueError):
                p.served_artifact(received, generated)
        for generated in (b'{"a":"\xff"}', b'{"a":1,"a":2}', b'{"a":NaN}', b'not json'):
            with self.subTest(generated_only=generated), self.assertRaises(ValueError):
                p.served_artifact(None, generated)


class MigrationExample(unittest.TestCase):
    def test_real_proposal_keeps_v1_bytes_and_gains_an_exact_alias(self):
        path = ROOT / 'catalog/proposals/t2-compute-nvidia-a100-80gb-2026-10-18.json'
        item = json.loads(path.read_text())
        _, _, adoption, minted = p.classify(item['id'], item['kind'])
        self.assertEqual(adoption, 'alias')
        record = p.successor_record(item, minted)
        legacy = p.project_v1_item(record, 'legacy')
        canonical = p.project_v1_item(record, 'canonical')
        self.assertEqual(legacy, item)
        self.assertEqual(canonical['id'], 'cat.accelerator.nvidia-a100-80gb')
        self.assertEqual(record['aliases'][0]['value'], item['id'])
        validator = p.v1_validator('catalog-item.schema.json')
        for projected in (legacy, canonical):
            self.assertEqual(list(validator.iter_errors(projected)), [])
        with self.assertRaises(ValueError):
            p.project_v1_item(record, 'mixed')


@unittest.skipUnless(os.environ.get('PYA_SOURCE_MANIFEST'), 'PYA_SOURCE_MANIFEST not set')
class PinnedSources(unittest.TestCase):
    def test_every_fixture_value_occurs_at_its_pinned_commit(self):
        manifest = json.loads(Path(os.environ['PYA_SOURCE_MANIFEST']).read_text())
        entries = [(e['source'], e['path'], e['value']) for e in FIXTURE['observed_ids']]
        entries += [(v['source'], v['path'], v['version']) for v in FIXTURE['observed_versions']]
        entries += [(v['source'], v['path'], v['id']) for v in FIXTURE['observed_versions']]
        for source, path, value in entries:
            with self.subTest(source=source, path=path, value=value):
                root = manifest[MANIFEST_KEY[source]]['root']
                sha = FIXTURE['sources'][source]['sha']
                text = subprocess.run(['git', '-C', root, 'show', f'{sha}:{path}'],
                                      check=True, capture_output=True, text=True).stdout
                self.assertIn(value, text)

    def test_cited_draft_commits_exist(self):
        manifest = json.loads(Path(os.environ['PYA_SOURCE_MANIFEST']).read_text())
        for source, pin in FIXTURE['sources'].items():
            with self.subTest(source=source):
                root = manifest[MANIFEST_KEY[source]]['root']
                kind = subprocess.run(['git', '-C', root, 'cat-file', '-t', pin['sha']],
                                      check=True, capture_output=True, text=True).stdout.strip()
                self.assertEqual(kind, 'commit')


if __name__ == '__main__':
    unittest.main()
