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
        self.assertEqual(self.finding()['outcome'], 'unknown')

    def test_real_hosting_proposals_are_readable_by_the_rule(self):
        # Every hosting_platform proposal must expose the boolean as true, false or absent;
        # any other type would make the eq comparison silently unknown.
        hosts = [json.loads(p.read_text()) for p in (ROOT / 'catalog/proposals').glob('*.json')]
        hosts = [h for h in hosts if h.get('kind') == 'hosting_platform']
        self.assertTrue(hosts)
        for host in hosts:
            with self.subTest(host=host['id']):
                self.assertIn(host['spec'].get('supports_private_networking'), (True, False, None))


if __name__ == '__main__':
    unittest.main()
