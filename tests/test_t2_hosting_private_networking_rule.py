"""Synthetic regression cases for the proposed T2 private-networking constraint clause.

The rule is research awaiting #40 review. These tests use the frozen evaluator and
schema-valid fictional fixtures; they do not certify any host's network isolation.
"""
import importlib.util
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource


ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / 'contracts/v1'
SPEC = importlib.util.spec_from_file_location('t2_hosting_rule_evaluator', CONTRACT / 'reference/evaluate.py')
EVALUATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(EVALUATOR)
SCHEMAS = {p.name: json.loads(p.read_text()) for p in (CONTRACT / 'schemas').glob('*.schema.json')}
REGISTRY = Registry().with_resources((s['$id'], Resource.from_contents(s)) for s in SCHEMAS.values())
RULE_ID = 'rule.t2.hosting.private-networking'
NOTE = ROOT / 'research/T2-infrastructure/rules/hosting-rules.md'


def proposed_rule():
    lines = NOTE.read_text(encoding='utf-8').splitlines()
    found = [json.loads(line) for line in lines if line.startswith('{"id":"%s"' % RULE_ID)]
    if len(found) != 1:
        raise AssertionError(f'expected exactly one {RULE_ID} line in {NOTE.name}, found {len(found)}')
    return found[0]


class T2HostingPrivateNetworking(unittest.TestCase):
    def setUp(self):
        self.build = json.loads((CONTRACT / 'examples/build.json').read_text())
        self.catalog = json.loads((CONTRACT / 'examples/catalog.json').read_text())
        self.rules = json.loads((CONTRACT / 'examples/ruleset.json').read_text())
        self.rules['rules'] = [proposed_rule()]
        self.host = next(x for x in self.catalog['items'] if x['kind'] == 'hosting_platform')
        self.selection = next(x for x in self.build['selections']
                              if x['kind'] == 'hosting_platform' and x['role'] == 'primary')

    def finding(self):
        for name, payload in [('build.schema.json', self.build),
                              ('catalog-snapshot.schema.json', self.catalog),
                              ('ruleset.schema.json', self.rules)]:
            Draft202012Validator(SCHEMAS[name], registry=REGISTRY, format_checker=FormatChecker()).validate(payload)
        return EVALUATOR.Evaluator(self.build, self.catalog, self.rules).evaluate()['findings'][0]

    def set_capability(self, value):
        if value is None:
            self.host['spec'].pop('supports_private_networking', None)
        else:
            self.host['spec']['supports_private_networking'] = value

    def test_rule_shape_follows_the_note(self):
        rule = self.rules['rules'][0]
        self.assertEqual(rule['severity'], 'error')
        self.assertEqual(rule['on_unknown'], 'review')
        self.assertEqual(rule['affected_kinds'], ['hosting_platform'])

    def test_private_request_outcomes(self):
        self.selection['settings']['network_isolation'] = 'private'
        for capability, expected in [(True, 'pass'), (False, 'fail'), (None, 'unknown')]:
            with self.subTest(capability=capability):
                self.set_capability(capability)
                finding = self.finding()
                self.assertEqual(finding['outcome'], expected)
                self.assertEqual(finding['severity'], 'error')
                self.assertEqual(bool(finding['remediation']), expected != 'pass')

    def test_other_isolation_values_skip(self):
        self.set_capability(False)
        for isolation in ['public', 'air_gapped']:
            with self.subTest(isolation=isolation):
                self.selection['settings']['network_isolation'] = isolation
                self.assertEqual(self.finding()['outcome'], 'skipped')

    def test_missing_request_is_unknown_not_skipped(self):
        self.set_capability(True)
        self.selection['settings'].pop('network_isolation', None)
        finding = self.finding()
        self.assertEqual(finding['outcome'], 'unknown')
        # Nothing was requested, so the finding must not say that it was.
        self.assertIn('could not confirm the private-networking requirement', finding['message'])
        self.assertIn('Verify both before changing hosts', finding['remediation'])

    def test_no_host_selection_skips(self):
        self.set_capability(False)
        self.build['selections'] = [
            s for s in self.build['selections']
            if not (s['kind'] == 'hosting_platform' and s['role'] == 'primary')
        ]
        self.build['links'] = [
            link for link in self.build['links']
            if self.selection['id'] not in (link['from_selection_id'], link['to_selection_id'])
        ]
        selected = {s['id'] for s in self.build['selections']}
        for link in self.build['links']:
            self.assertIn(link['from_selection_id'], selected)
            self.assertIn(link['to_selection_id'], selected)
        self.assertEqual(self.finding()['outcome'], 'skipped')

    def add_unsupported_private_host(self, role):
        host = {**self.host, 'id': 'cat.hosting_platform.second',
                'spec': {**self.host['spec'], 'supports_private_networking': False}}
        self.catalog['items'].append(host)
        self.build['selections'].append({**self.selection, 'id': 'sel_second_host', 'role': role,
                                         'catalog_item_id': host['id'],
                                         'settings': {'network_isolation': 'private'}})

    def test_secondary_host_request_is_not_checked(self):
        self.add_unsupported_private_host('secondary')
        for isolation, expected in [('public', 'skipped'), ('private', 'pass')]:
            with self.subTest(primary=isolation):
                self.selection['settings']['network_isolation'] = isolation
                self.assertEqual(self.finding()['outcome'], expected)

    def test_two_enabled_primary_hosts_skip(self):
        # v1 cannot tell several primary hosts from none, so semantic validation must reject this build.
        self.add_unsupported_private_host('primary')
        self.assertEqual(self.finding()['outcome'], 'skipped')

    def test_pass_says_nothing_about_the_selected_region(self):
        self.selection['settings']['region'] = 'undocumented-region'
        self.assertNotIn('undocumented-region', self.host['spec']['regions'])
        self.assertEqual(self.finding()['outcome'], 'pass')

    def assert_readable_host_capability(self, proposal):
        if not isinstance(proposal, dict) or proposal.get('kind') != 'hosting_platform':
            return False
        spec = proposal['spec']
        if 'supports_private_networking' in spec:
            self.assertIs(type(spec['supports_private_networking']), bool)
        return True

    def test_host_capability_requires_an_actual_boolean_when_present(self):
        key = 'supports_private_networking'
        self.assertFalse(self.assert_readable_host_capability({'kind': 'storage_backend'}))
        self.assertTrue(self.assert_readable_host_capability({'kind': 'hosting_platform', 'spec': {}}))
        for value in (True, False):
            with self.subTest(value=value):
                self.assertTrue(self.assert_readable_host_capability(
                    {'kind': 'hosting_platform', 'spec': {key: value}}))
        for value in (0, 1, 1.0, None, 'true'):
            with self.subTest(value=value), self.assertRaises(AssertionError):
                self.assert_readable_host_capability(
                    {'kind': 'hosting_platform', 'spec': {key: value}})

    def test_real_hosting_proposals_are_readable_by_the_rule(self):
        # Decode to identify proposal kind rather than relying on filename prefixes.
        # The general intake validator owns JSON syntax and non-host schema validation.
        host_count = 0
        for path in sorted((ROOT / 'catalog/proposals').glob('*.json')):
            with self.subTest(proposal=path.name):
                proposal = json.loads(path.read_text(encoding='utf-8'))
                host_count += self.assert_readable_host_capability(proposal)
        self.assertGreater(host_count, 0)


if __name__ == '__main__':
    unittest.main()
