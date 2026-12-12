"""Apply the frozen governance rule to synthetic selections, without dataset access."""
import json
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
V1 = ROOT / 'contracts/v1'
Evaluator = runpy.run_path(str(V1 / 'reference/evaluate.py'))['Evaluator']
FLAGS = ('license_verified', 'privacy_approved')


def governance(flags):
    build = json.loads((V1 / 'examples/build.json').read_bytes())
    catalog = json.loads((V1 / 'examples/catalog.json').read_bytes())
    rules = json.loads((V1 / 'baseline/core-ruleset.json').read_bytes())
    rules['rules'] = [r for r in rules['rules'] if r['id'] == 'rule.training.dataset.governance']
    dataset = next(item for item in catalog['items'] if item['kind'] == 'training_dataset')
    for key in FLAGS:
        dataset['spec'].pop(key, None)
    dataset['spec'].update(flags)
    result = Evaluator(build, catalog, rules).evaluate()
    finding, = result['findings']
    return finding['outcome'], result['deployment_readiness']


class TrainingDatasetGovernanceTests(unittest.TestCase):
    def test_unassessed_hub_proposals_remain_unknown_and_blocking(self):
        for slug in ('databricks-dolly-15k', 'oasst1', 'openhermes-2-5', 'ultrachat-200k'):
            with self.subTest(dataset=slug):
                path = ROOT / 'catalog/proposals' / f't5-training-dataset-{slug}.json'
                spec = json.loads(path.read_bytes())['spec']
                flags = {key: spec[key] for key in FLAGS if key in spec}
                self.assertEqual(governance(flags), ('unknown', 'blocked'))
                self.assertEqual(flags, {})

    def test_explicit_negative_assessment_is_distinct_from_missing_evidence(self):
        self.assertEqual(governance({'license_verified': False}), ('fail', 'blocked'))
        self.assertEqual(governance({}), ('unknown', 'blocked'))
