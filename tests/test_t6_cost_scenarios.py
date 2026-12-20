"""Regression checks for the research calculator; fixtures below are synthetic."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'research/T6-deployment-operations/cost-scenarios.py'
SPEC = SCRIPT.with_name('cost-estimate.scenarios.json')
loader = importlib.util.spec_from_file_location('cost_scenarios', SCRIPT)
calculator = importlib.util.module_from_spec(loader)
loader.loader.exec_module(calculator)


class CostScenarioTests(unittest.TestCase):
    def run_spec(self, expected, *, expression='1', sf=None):
        quote = {'low': expected}
        if sf is not None:
            quote['sf'] = sf
        spec = {'cases': {'low': {}}, 'scenarios': [
            {'id': 'synthetic', 'steps': [['cost', expression]], 'report': ['cost'],
             'expect': {'cost': quote}}]}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'synthetic.json'
            path.write_text(json.dumps(spec), encoding='utf-8')
            return subprocess.run([sys.executable, str(SCRIPT), str(path)],
                                  capture_output=True, text=True)

    def test_published_scenario_arithmetic(self):
        spec = json.loads(SPEC.read_text())
        self.assertTrue(spec['scenarios'])
        for scenario in spec['scenarios']:
            with self.subTest(scenario=scenario['id']):
                self.assertTrue(scenario['expect'])
                for expected in scenario['expect'].values():
                    self.assertEqual(set(expected) - {'sf'}, set(spec['cases']))
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'results.json'
            result = subprocess.run([sys.executable, str(SCRIPT), str(SPEC), '--json', str(output)],
                                    capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            results = json.loads(output.read_text(encoding='utf-8'))
        self.assertCountEqual(results, [sc['id'] for sc in spec['scenarios']])
        self.assertEqual(
            {case: values['monthly'] for case, values in results['W1-gemini'].items()},
            {'low': 10800, 'expected': 12000, 'high': 31200},
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('checked 306 quoted figures', result.stdout)
        # The minimum is a top-up, and the chosen 30-day period is 720 hours.
        self.assertEqual(results['W5-together-lora']['low']['one_off_job'], 4)
        self.assertAlmostEqual(results['W5-together-lora']['low']['minimum_top_up'], 0.26)
        self.assertEqual(results['W5-azure-global-sft']['expected']['hosting_hours'], 720)
        self.assertEqual(results['W5-azure-global-sft']['expected']['recurring_hosting'], 1224)

    def test_scenario_ids_cannot_collide_in_json_export(self):
        # Both costs are correct, but only the last would survive a JSON round trip.
        for ids, message in ((('W1', 'W1'), "duplicate scenario ID 'W1'"),
                             (('1', 1), 'scenario ID must be a string')):
            with self.subTest(ids=ids), tempfile.TemporaryDirectory() as directory:
                spec = {'cases': {'low': {}}, 'scenarios': [
                    {'id': ident, 'steps': [['cost', str(value)]], 'report': ['cost'],
                     'expect': {'cost': {'low': value}}}
                    for ident, value in zip(ids, (10, 20))]}
                source = Path(directory) / 'synthetic.json'
                output = Path(directory) / 'results.json'
                source.write_text(json.dumps(spec), encoding='utf-8')
                result = subprocess.run([sys.executable, str(SCRIPT), str(source), '--json', str(output)],
                                        capture_output=True, text=True, timeout=30)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn(message, result.stderr)
                self.assertNotIn('all quoted figures match', result.stdout)
                self.assertFalse(output.exists())

    def test_evaluated_and_rounded_overflow_fail_before_export(self):
        # Finite JSON inputs can still overflow during evaluation or rounding.
        for expression, quantity in (('quantity * 2', 1e308),
                                     ('min(quantity * 2, 2)', 1e308),
                                     ('quantity', 1.79e308)):
            with self.subTest(expression=expression), tempfile.TemporaryDirectory() as directory:
                spec = {'cases': {'low': {}}, 'shared': {'quantity': quantity},
                        'scenarios': [{'id': 'synthetic', 'steps': [['cost', expression]],
                                       'report': ['cost'], 'expect': {'cost': {'low': 2}}}]}
                source = Path(directory) / 'synthetic-overflow.json'
                output = Path(directory) / 'results.json'
                source.write_text(json.dumps(spec), encoding='utf-8')
                result = subprocess.run([sys.executable, str(SCRIPT), str(source), '--json', str(output)],
                                        capture_output=True, text=True, timeout=30)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn('non-finite number', result.stderr)
                self.assertNotIn('all quoted figures match', result.stdout)
                self.assertFalse(output.exists())

    def test_mismatch_fails(self):
        result = self.run_spec(2)
        self.assertEqual(result.returncode, 1)
        self.assertIn('MISMATCH:', result.stdout)

    def test_quotes_match_at_the_requested_significant_figures(self):
        # W4 uses decimal GB. A nonzero per-byte rate must not match zero.
        for expression, sf, quote, exit_code in (
                ('0.50 / 1e9', 2, 0, 1),
                ('0.50 / 1e9', 2, 5e-10, 0),
                ('1000000001', 10, 1_000_000_000, 1),
                ('1000000001', 10, 1_000_000_001, 0),
                ('1000000001', 2, 1_000_000_000, 0),
                ('2**53 + 1', 16, 2**53 + 1, 0),
                ('2**53 + 1', 16, 2**53, 1),
                ('10**16 - 1', 16, 10**16 - 1, 0),
                ('10**24', 2, 1e24, 0),
                ('0.1 + 0.2', 2, 0.3, 0)):
            with self.subTest(expression=expression, sf=sf, quote=quote):
                result = self.run_spec(quote, expression=expression, sf=sf)
                self.assertEqual(result.returncode, exit_code, result.stdout + result.stderr)
                self.assertIn('MISMATCH:' if exit_code else 'all quoted figures match', result.stdout)

    def test_nonfinite_expectations_fail(self):
        for expected in (float('nan'), float('inf'), -float('inf')):
            with self.subTest(expected=expected):
                result = self.run_spec(expected)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn('all quoted figures match', result.stdout)
                self.assertIn('non-finite number', result.stderr)

    def test_overflowing_json_number_fails(self):
        with self.assertRaisesRegex(ValueError, 'non-finite number'):
            json.loads('{"expected": 1e999}',
                       parse_float=calculator.finite_json_float)

    def test_expression_restrictions(self):
        for expression in ('().__class__', '__import__("os")',
                           '[x for x in (1,)]', 'max(*[1, 2])',
                           'round(1.2, ndigits=1)', 'True'):
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    calculator.calc(expression, {})
        self.assertEqual(calculator.calc('ceil(tokens / 2) + max(1, 3)',
                                         {'tokens': 5}), 6)

    def test_rounding_is_half_up(self):
        self.assertEqual(calculator.sf(32500, 2), 33000)
        self.assertEqual(calculator.sf(-32500, 2), -33000)


if __name__ == '__main__':
    unittest.main()
