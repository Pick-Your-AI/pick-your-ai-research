"""Synthetic pagination controls for the proposed planner operations."""
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator
import yaml


SPEC = Path(__file__).resolve().parents[1] / 'research/T0-configuration/catalog-api/openapi.yaml'


class ResourceEstimateCursorTests(unittest.TestCase):
    def test_continuation_can_be_sent_to_the_same_operation(self):
        spec = yaml.safe_load(SPEC.read_text(encoding='utf-8'))
        get = spec['paths']['/builds/{build_id}/resource-estimates']['get']
        query = next(p for p in get['parameters'] if p['in'] == 'query' and p['name'] == 'cursor')
        response = get['responses']['200']['content']['application/json']['schema']
        components = {'components': spec['components']}
        page = Draft202012Validator({**components, **response})
        cursor = Draft202012Validator({**components, **query['schema']})
        empty = {'build_id': 'build.synthetic', 'build_revision': 7, 'items': []}

        page.validate({**empty, 'next_cursor': None})
        self.assertFalse(page.is_valid(empty))
        for token in ('x', 'opaque+/=', ''):
            with self.subTest(token=token):
                accepted = cursor.is_valid(token)
                self.assertEqual(accepted, bool(token))
                self.assertEqual(page.is_valid({**empty, 'next_cursor': token}), accepted)
