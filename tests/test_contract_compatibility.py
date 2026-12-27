"""Two-way contract compatibility corpus and checker (Part of #587; #589, #590, #591).

Run: python -m unittest discover -s tests -p "test_contract_compatibility.py" -v
"""
import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from jsonschema import FormatChecker

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import check_contract_compatibility as cc  # noqa: E402

CORPUS = ROOT / 'tests/fixtures/contract-compatibility/corpus.json'
BASELINE = ROOT / 'contracts/v1'
PRODUCER_HAS_FORMATS = {'date-time', 'uri'} <= set(FormatChecker().checkers)


def by_id(report):
    return {c['id']: c for c in report['candidates']}


def failing(candidate, direction=None, consumer=None):
    return [c for c in candidate['cells'] if c['observed'] != c['expected']
            and (direction is None or c['direction'] == direction)
            and (consumer is None or c['consumer'] == consumer)]


def quiet_main(argv):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        status = cc.main(argv)
    return status, out.getvalue()


class CorpusMatrixTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = cc.run(CORPUS, BASELINE)
        cls.results = by_id(cls.report)

    def test_setup_is_clean_and_baseline_is_the_frozen_pin(self):
        self.assertEqual(self.report['diagnostics'], [])
        corpus = json.loads(CORPUS.read_text())
        for key in ('version', 'manifest_sha256', 'schemas_sha256'):
            self.assertEqual(self.report['baseline'][key], corpus['baseline'][key])
        self.assertEqual(self.report['baseline']['commit'], 'd4bdca479f78439b3b98e7418b37acbaccbaa63c')

    def test_every_candidate_matches_its_recorded_expectation(self):
        self.assertGreaterEqual(len(self.results), 12)
        for cid, result in self.results.items():
            with self.subTest(candidate=cid):
                self.assertIn(result['classification'], cc.CLASSIFICATIONS)
                self.assertEqual(result['classification'], result['expected_classification'])
        self.assertEqual(quiet_main([])[0], 0)

    def test_unchanged_baseline_and_compatible_optional_addition_pass_both_directions(self):
        for cid in ('unchanged-baseline', 'optional-field-added-not-emitted'):
            with self.subTest(candidate=cid):
                result = self.results[cid]
                self.assertEqual(result['classification'], 'compatible')
                directions = {c['direction'] for c in result['cells']}
                self.assertEqual(directions, {cc.D1, cc.D2})
                self.assertEqual(failing(result), [])

    def test_strict_and_tolerant_readers_differ_on_an_emitted_optional_member(self):
        result = self.results['optional-field-added-emitted']
        self.assertEqual(result['classification'], 'incompatible')
        strict = failing(result, cc.D2, 'website-gate-mirror')
        self.assertTrue(strict and strict[0]['failures'][0]['keyword'] == 'additionalProperties')
        self.assertEqual(failing(result, cc.D2, 'tolerant-reader'), [])
        self.assertEqual(failing(result, cc.D1), [])

    def test_removed_used_field_fails_both_directions(self):
        result = self.results['used-field-removed']
        self.assertEqual(result['failing_directions'], sorted([cc.D1, cc.D2]))
        self.assertIn('website-gate-mirror', result['affected_consumers'])
        self.assertEqual(result['failure_types'], ['structural'])

    def test_optional_made_required_rejects_stored_inputs(self):
        result = self.results['optional-made-required']
        cells = failing(result, cc.D1)
        self.assertEqual({c['fixture'] for c in cells}, {'rec.event'})
        self.assertTrue(all(c['failures'][0]['keyword'] == 'required' for c in cells))

    def test_narrowed_enum_rejects_the_boundary_record(self):
        cells = failing(self.results['enum-narrowed'], cc.D1)
        self.assertEqual({c['fixture'] for c in cells}, {'rec.build.lifecycle-archived'})
        self.assertTrue(all(c['failures'][0]['keyword'] == 'enum' for c in cells))

    def test_unit_change_with_unchanged_datatype_is_a_behavioural_failure(self):
        result = self.results['unit-scale-changed']
        self.assertEqual(result['failure_types'], ['domain'])
        checks = {f['check'] for c in failing(result) for f in c['failures']}
        self.assertEqual(checks, {'expected-quantities'})
        self.assertEqual(result['producer_only'], 'compatible')

    def test_broken_cross_record_reference_and_revision_lock_are_detected(self):
        for cid, check in (('cross-record-reference-broken', 'selection-refs'),
                           ('revision-lock-broken', 'revision-locks')):
            with self.subTest(candidate=cid):
                result = self.results[cid]
                self.assertEqual(result['classification'], 'incompatible')
                self.assertEqual({f['check'] for c in failing(result) for f in c['failures']}, {check})
                self.assertEqual(result['producer_only'], 'compatible')

    def test_versioned_break_has_migration_affected_consumers_and_old_new_evidence(self):
        result = self.results['used-field-renamed-with-migration']
        self.assertEqual(result['classification'], 'intentionally-breaking-with-migration')
        self.assertTrue(result['migration']['description'])
        self.assertTrue(result['migration']['passed'])
        # Old behaviour: unchanged consumers reject the new outputs.
        self.assertEqual(result['affected_consumers'], ['research-producer-validator', 'research-reference-reconciliation',
                                                        'tolerant-reader', 'website-gate-mirror'])
        # New behaviour: migrated stored records and new outputs pass rebuilt readers.
        directions = {c['direction'] for c in result['migration']['cells']}
        self.assertEqual(directions, {cc.D3_OLD, cc.D3_NEW})

    def test_producer_only_validation_misses_a_failure_and_the_correction_passes(self):
        miss = self.results['format-false-negative']
        self.assertEqual(miss['classification'], 'incompatible')
        self.assertEqual(miss['failure_types'], ['format'])
        gate = failing(miss, cc.D2, 'website-gate-mirror')
        self.assertEqual({f['instance_path'] for c in gate for f in c['failures']},
                         {'/occurred_at', '/estimates/2/source_uri'})
        if not PRODUCER_HAS_FORMATS:
            # The pinned requirements install jsonschema without format extras.
            self.assertEqual(miss['producer_only'], 'compatible')
            self.assertEqual(failing(miss, consumer='research-producer-validator'), [])
        fixed = self.results['format-corrected']
        self.assertEqual(fixed['classification'], 'compatible')
        self.assertEqual(fixed['producer_only'], 'compatible')

    def test_unenrolled_consumer_is_visible_as_unsupported(self):
        consumers = {c['id']: c for c in self.report['consumers']}
        self.assertEqual(consumers['catalog-pipeline']['status'], 'unsupported')
        self.assertEqual(consumers['website-gate-mirror']['revision'], '5430228e2e23a8fd18dd525b789071aa48313d41')
        for result in self.results.values():
            self.assertFalse(any(c['consumer'] == 'catalog-pipeline' for c in result['cells']))

    def test_evidence_cells_carry_the_required_fields(self):
        cell = failing(self.results['format-false-negative'], cc.D2, 'website-gate-mirror')[0]
        for key in ('direction', 'consumer', 'consumer_revision', 'fixture', 'schema', 'expected', 'observed', 'failures'):
            self.assertIn(key, cell)
        failure = cell['failures'][0]
        for key in ('failure_type', 'instance_path', 'schema_path', 'message'):
            self.assertIn(key, failure)
        self.assertTrue(failure['schema_path'].startswith(cell['schema'] + '#/'))
        self.assertIn('version_pair', self.results['format-false-negative'])

    def test_rerun_with_the_same_pins_reproduces_the_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            first, second = Path(tmp) / 'a.json', Path(tmp) / 'b.json'
            self.assertEqual(quiet_main(['--json', str(first)])[0], 0)
            self.assertEqual(quiet_main(['--json', str(second)])[0], 0)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertEqual(json.loads(first.read_text())['corpus']['sha256'], cc.sha256_bytes(CORPUS.read_bytes()))


class SetupDiagnosticsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.corpus = json.loads(CORPUS.read_text())

    def write_corpus(self):
        path = self.tmp / 'corpus.json'
        path.write_text(json.dumps(self.corpus))
        return path

    def test_stale_consumer_pin_is_a_distinct_diagnostic_not_compatibility(self):
        website = next(c for c in self.corpus['consumers'] if c['id'] == 'website-gate-mirror')
        website['pin']['schemas_sha256'] = '0' * 64
        report = cc.run(self.write_corpus(), BASELINE)
        self.assertEqual([d['code'] for d in report['diagnostics']], ['stale-pin'])
        consumers = {c['id']: c for c in report['consumers']}
        self.assertEqual(consumers['website-gate-mirror']['status'], 'unverified (stale pin)')
        results = by_id(report)
        self.assertNotIn('compatible', {r['classification'] for r in results.values()})
        self.assertEqual(results['unchanged-baseline']['classification'], 'unverified')
        self.assertEqual(results['unchanged-baseline']['setup']['code'], 'stale-pin')
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus())])[0], 2)
        # Still a setup failure when the surviving classification matches the expectation.
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus()), '--candidate', 'used-field-removed'])[0], 2)

    def test_unavailable_fixture_stops_before_any_verdict(self):
        self.corpus['records'][0]['sha256'] = '1' * 64
        report = cc.run(self.write_corpus(), BASELINE)
        self.assertEqual([d['code'] for d in report['diagnostics']], ['fixture-unavailable'])
        self.assertEqual(report['candidates'], [])
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus())])[0], 2)
        missing = cc.run(self.tmp / 'nope.json', BASELINE)
        self.assertEqual(missing['diagnostics'][0]['code'], 'fixture-unavailable')

    def test_baseline_bytes_must_match_the_frozen_manifest(self):
        copy = self.tmp / 'v1'
        shutil.copytree(BASELINE, copy)
        path = copy / 'schemas/event.schema.json'
        path.write_text(path.read_text().replace('"minLength": 1', '"minLength": 2', 1))
        report = cc.run(CORPUS, copy)
        self.assertEqual(report['diagnostics'][0]['code'], 'baseline-not-frozen')
        self.assertEqual(report['candidates'], [])
        self.assertEqual(quiet_main(['--baseline', str(copy)])[0], 2)

    def test_failed_candidate_setup_is_unverified(self):
        self.corpus['candidates'] = [{
            'id': 'broken-patch', 'version': 'x', 'expected_classification': 'compatible',
            'schema_patches': [{'file': 'event.schema.json', 'ops': [{'op': 'replace', 'path': '/properties/missing', 'value': {}}]}],
        }, {
            'id': 'self-invalid', 'version': 'x', 'expected_classification': 'compatible',
            'outputs': [{'id': 'o', 'kind': 'event', 'schema': 'event.schema.json', 'base': 'rec.event',
                         'patches': [{'op': 'remove', 'path': '/id'}]}],
        }]
        results = by_id(cc.run(self.write_corpus(), BASELINE))
        self.assertEqual(results['broken-patch']['classification'], 'unverified')
        self.corpus['candidates'][0]['expected_classification'] = 'unverified'
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus()), '--candidate', 'broken-patch'])[0], 2)
        self.assertEqual(results['broken-patch']['setup']['code'], 'invalid-candidate')
        self.assertEqual(results['self-invalid']['setup']['code'], 'invalid-candidate')
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus())])[0], 2)

    def test_fixture_that_breaks_its_own_bundle_is_rejected(self):
        self.corpus['records'].append({'id': 'rec.bad', 'kind': 'event', 'schema': 'event.schema.json', 'base': 'rec.event',
                                       'patches': [{'op': 'replace', 'path': '/subject_revision', 'value': 9}]})
        report = cc.run(self.write_corpus(), BASELINE)
        self.assertEqual(report['diagnostics'][0]['code'], 'fixture-invalid')

    def test_change_no_fixture_exercises_is_unverified(self):
        # Every v1 schema now has a fixture, so take the evaluation reports out to leave one unexercised,
        # with the manifests that cite them (a cited report the bundle lacks is a gap of its own).
        dropped = ('evaluation-report', 'deployment-manifest')
        self.corpus['records'] = [r for r in self.corpus['records'] if r['kind'] not in dropped]
        for bundle in self.corpus['bundles'].values():
            for kind in dropped:
                bundle.pop(kind, None)
        self.corpus['candidates'] = [{
            'id': 'evaluation-only', 'version': 'x', 'expected_classification': 'unverified',
            'schema_patches': [{'file': 'evaluation-report.schema.json', 'ops': [{'op': 'replace', 'path': '/type', 'value': 'null'}]}],
            'outputs': [{'id': 'o', 'kind': 'event', 'schema': 'event.schema.json', 'base': 'rec.event'}],
        }, {
            'id': 'common-change', 'version': 'x', 'expected_classification': 'compatible',
            'schema_patches': [{'file': 'common.schema.json', 'ops': [{'op': 'add', 'path': '/$defs/unused', 'value': {'type': 'string'}}]}],
            'outputs': [{'id': 'o', 'kind': 'event', 'schema': 'event.schema.json', 'base': 'rec.event'}],
        }, {
            'id': 'no-outputs', 'version': 'x', 'expected_classification': 'unverified',
        }]
        results = by_id(cc.run(self.write_corpus(), BASELINE))
        self.assertEqual(results['evaluation-only']['classification'], 'unverified')
        self.assertEqual(results['evaluation-only']['setup']['code'], 'uncovered-change')
        self.assertIn('evaluation-report.schema.json', results['evaluation-only']['setup']['detail'])
        # A new definition that no schema references cannot change any v1 document.
        self.assertEqual(results['common-change']['classification'], 'compatible')
        self.assertEqual(results['no-outputs']['classification'], 'unverified')
        self.assertIn('no candidate output was read', results['no-outputs']['setup']['detail'])

    def test_coverage_is_tracked_per_definition_not_per_file(self):
        # Exercised schemas reference common.schema.json, but only cost estimates and
        # pricebooks reference $defs/money. Stored ones are read (D1), but this candidate
        # emits neither, so no unchanged consumer reads a money value it produced (D2).
        widen_money = [{'op': 'add', 'path': '/$defs/money/properties/exponent', 'value': {'type': 'integer'}}]
        self.corpus['candidates'] = [{
            'id': 'money-broken', 'version': 'x', 'expected_classification': 'unverified',
            'schema_patches': [{'file': 'common.schema.json', 'ops': widen_money}],
            'outputs': [{'id': 'o', 'kind': 'resource-estimate', 'schema': 'resource-estimate.schema.json', 'base': 'rec.resource-estimate'}],
        }, {
            'id': 'money-half-read', 'version': 'x', 'expected_classification': 'unverified',
            'schema_patches': [{'file': 'common.schema.json', 'ops': widen_money}],
            'outputs': [{'id': 'o', 'kind': 'cost-estimate', 'schema': 'cost-estimate.schema.json', 'base': 'rec.cost-estimate'}],
        }, {
            'id': 'money-removed', 'version': 'x', 'expected_classification': 'incompatible',
            'schema_patches': [{'file': 'common.schema.json', 'ops': [{'op': 'replace', 'path': '/$defs/money', 'value': {'type': 'null'}}]}],
            'outputs': [{'id': 'o', 'kind': 'resource-estimate', 'schema': 'resource-estimate.schema.json', 'base': 'rec.resource-estimate'}],
        }, {
            'id': 'shared-tightened', 'version': 'x', 'expected_classification': 'unverified',
            'schema_patches': [{'file': 'common.schema.json', 'ops': [{'op': 'replace', 'path': '/$defs/id/maxLength', 'value': 200}]}],
            'outputs': [{'id': 'o', 'kind': 'resource-estimate', 'schema': 'resource-estimate.schema.json', 'base': 'rec.resource-estimate'}],
        }]
        results = by_id(cc.run(self.write_corpus(), BASELINE))
        money = results['money-broken']
        self.assertEqual(money['classification'], 'unverified')
        self.assertEqual(money['setup']['code'], 'uncovered-change')
        self.assertIn('common.schema.json#/$defs/money: no candidate output reads cost-estimate.schema.json, pricebook.schema.json',
                      money['setup']['detail'])
        self.assertNotIn('no baseline record reads', money['setup']['detail'])
        # One of the two money readers emitted is still not enough.
        half = results['money-half-read']
        self.assertEqual(half['classification'], 'unverified')
        self.assertIn('no candidate output reads pricebook.schema.json', half['setup']['detail'])
        # Stored quotes and pricebooks are now read, so breaking money is caught, not a gap.
        removed = results['money-removed']
        self.assertEqual(removed['classification'], 'incompatible')
        self.assertEqual({c['fixture'] for c in failing(removed, cc.D1)},
                         {'rec.cost-estimate', 'rec.cost-estimate.taxed-partial', 'rec.pricebook', 'rec.pricebook.valid-until'})
        # A shared definition read by exercised and unexercised schemas alike is still a gap.
        self.assertEqual(results['shared-tightened']['classification'], 'unverified')
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus())])[0], 2)

    def test_narrowing_no_record_hits_is_unverified(self):
        def candidate(cid, file, ops):
            return {'id': cid, 'version': 'x', 'expected_classification': 'unverified',
                    'schema_patches': [{'file': file, 'ops': ops}],
                    'outputs': [{'id': 'o', 'kind': 'resource-estimate', 'schema': 'resource-estimate.schema.json',
                                 'base': 'rec.resource-estimate'}]}
        build = json.loads((BASELINE / 'schemas/build.schema.json').read_text())
        lifecycle = [v for v in build['properties']['lifecycle']['enum'] if v != 'deployed']
        self.corpus['candidates'] = [
            candidate('deployed-dropped', 'build.schema.json',
                      [{'op': 'replace', 'path': '/properties/lifecycle/enum', 'value': lifecycle}]),
            candidate('subject-type-narrowed', 'event.schema.json',
                      [{'op': 'replace', 'path': '/properties/subject_type/enum', 'value': ['build']}]),
            candidate('metric-narrowed', 'resource-estimate.schema.json',
                      [{'op': 'remove', 'path': '/properties/estimates/items/properties/metric/enum/4'}]),
            candidate('note-retyped', 'event.schema.json',
                      [{'op': 'replace', 'path': '/properties/payload/properties/note', 'value': {'type': 'integer'}}]),
        ]
        results = by_id(cc.run(self.write_corpus(), BASELINE))
        for cid, where in (('deployed-dropped', '/properties/lifecycle/enum: removed "deployed"'),
                           ('subject-type-narrowed', '/properties/subject_type/enum: removed'),
                           ('metric-narrowed', '/metric/enum: removed "training.estimated_gpu_hours"'),
                           ('note-retyped', '/properties/payload/properties/note/type: type narrowed')):
            with self.subTest(cid):
                self.assertEqual(results[cid]['classification'], 'unverified')
                self.assertEqual(results[cid]['setup']['code'], 'uncovered-change')
                self.assertIn(where, results[cid]['setup']['detail'])
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus())])[0], 2)

    def test_declared_break_does_not_vouch_for_an_unrelated_narrowing(self):
        candidate = next(c for c in self.corpus['candidates'] if c['id'] == 'used-field-renamed-with-migration')
        candidate['schema_patches'][0]['ops'].append(
            {'op': 'remove', 'path': '/properties/estimates/items/properties/metric/enum/4'})
        candidate['expected_classification'] = 'unverified'
        result = by_id(cc.run(self.write_corpus(), BASELINE))['used-field-renamed-with-migration']
        self.assertTrue(result['migration']['passed'])
        self.assertEqual(result['classification'], 'unverified')
        self.assertIn('/metric/enum: removed "training.estimated_gpu_hours"', result['setup']['detail'])
        # The rename itself is shown by the failing baseline records, so it is not listed.
        self.assertNotIn('estimator_version', result['setup']['detail'])

    def test_failure_deeper_in_an_object_does_not_vouch_for_a_rule_on_it(self):
        # The rename fails baseline records at /properties/estimates/items; a new root rule on the
        # same file must still be reported, because the migration does not cover it.
        candidate = next(c for c in self.corpus['candidates'] if c['id'] == 'used-field-renamed-with-migration')
        candidate['schema_patches'][0]['ops'].append(
            {'op': 'add', 'path': '/not', 'value': {'properties': {'build_revision': {'minimum': 1000}},
                                                    'required': ['build_revision']}})
        candidate['expected_classification'] = 'unverified'
        result = by_id(cc.run(self.write_corpus(), BASELINE))['used-field-renamed-with-migration']
        self.assertTrue(result['migration']['passed'])
        self.assertEqual(result['classification'], 'unverified')
        self.assertEqual(result['setup']['code'], 'uncovered-change')
        self.assertIn('resource-estimate.schema.json#/not: added', result['setup']['detail'])
        self.assertNotIn('estimator_version', result['setup']['detail'])

    def required_break(self, *extra_ops, required=('subject_version',)):
        """The optional-made-required break, migrated so stored events gain subject_version."""
        candidate = next(c for c in self.corpus['candidates'] if c['id'] == 'optional-made-required')
        candidate['breaking'] = True
        candidate['migration'] = {'description': 'Add subject_version to every stored event.',
                                  'ops': {'event': [{'op': 'add', 'path': '/subject_version', 'value': '1.0.0'}]}}
        candidate['schema_patches'][0]['ops'] = (
            [{'op': 'add', 'path': '/required/-', 'value': name} for name in required] + list(extra_ops))
        return candidate

    def test_declared_break_alone_still_reads_as_migrated(self):
        self.required_break()['expected_classification'] = 'intentionally-breaking-with-migration'
        result = by_id(cc.run(self.write_corpus(), BASELINE))['optional-made-required']
        self.assertTrue(result['migration']['passed'])
        self.assertEqual(result['classification'], 'intentionally-breaking-with-migration')
        self.assertEqual(result['coverage_gaps'], [])

    def test_declared_break_does_not_vouch_for_a_banned_sibling_member(self):
        # Stored events that carry causation_id are rejected and the migration leaves them so;
        # the root required failure of the declared break must not vouch for it.
        self.required_break({'op': 'replace', 'path': '/properties/causation_id', 'value': False})
        result = by_id(cc.run(self.write_corpus(), BASELINE))['optional-made-required']
        self.assertEqual(result['classification'], 'unverified')
        self.assertEqual(result['setup']['code'], 'uncovered-change')
        self.assertIn('event.schema.json#/properties/causation_id: now rejects every value', result['setup']['detail'])

    def test_declared_break_does_not_vouch_for_a_root_rule_beside_it(self):
        self.required_break({'op': 'add', 'path': '/not', 'value': {'required': ['causation_id']}})
        result = by_id(cc.run(self.write_corpus(), BASELINE))['optional-made-required']
        self.assertEqual(result['classification'], 'unverified')
        self.assertEqual(result['setup']['code'], 'uncovered-change')
        self.assertIn('event.schema.json#/not: added', result['setup']['detail'])

    def test_two_outputs_of_one_kind_are_a_setup_failure(self):
        # Otherwise a second, correct resource estimate would replace the scaled one in the
        # domain bundle and the candidate would read as compatible.
        candidate = next(c for c in self.corpus['candidates'] if c['id'] == 'unit-scale-changed')
        candidate['outputs'].append({'id': 'second-estimate', 'kind': 'resource-estimate',
                                     'schema': 'resource-estimate.schema.json', 'base': 'rec.resource-estimate'})
        result = by_id(cc.run(self.write_corpus(), BASELINE))['unit-scale-changed']
        self.assertEqual(result['classification'], 'unverified')
        self.assertEqual(result['setup']['code'], 'invalid-candidate')
        self.assertIn('resource-estimate', result['setup']['detail'])
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus()), '--candidate', 'unit-scale-changed'])[0], 2)

    def test_unexpected_errors_are_setup_failures(self):
        original = cc.DOMAIN_CHECKS['metric-units']

        def explode(bundle):
            raise RuntimeError('boom')
        self.corpus['candidates'] = [c for c in self.corpus['candidates'] if c['id'] == 'unchanged-baseline']
        path = self.write_corpus()
        # Fixtures are checked with the real functions first; break the check only afterwards.
        real_check_fixtures = cc.check_fixtures

        def check_then_break(*args):
            real_check_fixtures(*args)
            cc.DOMAIN_CHECKS['metric-units'] = explode
        cc.check_fixtures = check_then_break
        try:
            report = cc.run(path, BASELINE)
        finally:
            cc.check_fixtures = real_check_fixtures
            cc.DOMAIN_CHECKS['metric-units'] = original
        result = by_id(report)['unchanged-baseline']
        self.assertEqual(result['classification'], 'unverified')
        self.assertEqual(result['setup']['code'], 'invalid-candidate')
        self.assertIn('boom', result['setup']['detail'])

    def test_missing_import_manifest_is_baseline_unavailable(self):
        copy = self.tmp / 'v1'
        shutil.copytree(BASELINE, copy)
        (copy / 'IMPORT_MANIFEST.json').unlink()
        report = cc.run(CORPUS, copy)
        self.assertEqual([d['code'] for d in report['diagnostics']], ['baseline-unavailable'])
        self.assertEqual(report['candidates'], [])
        self.assertEqual(quiet_main(['--baseline', str(copy)])[0], 2)

    def test_malformed_corpus_shapes_are_setup_failures(self):
        for label, change in (
                ('baseline', lambda c: c.__setitem__('baseline', [])),
                ('pin', lambda c: next(x for x in c['consumers'] if x.get('enrolled')).__setitem__('pin', 'x')),
                ('bundle', lambda c: c['bundles'].__setitem__(c['default_bundle'], []))):
            with self.subTest(label):
                self.corpus = json.loads(CORPUS.read_text())
                change(self.corpus)
                report = cc.run(self.write_corpus(), BASELINE)
                self.assertEqual(report['diagnostics'][-1]['code'], 'fixture-invalid')
                self.assertEqual(quiet_main(['--corpus', str(self.write_corpus())])[0], 2)

    def test_corpus_without_candidates_is_a_setup_failure(self):
        self.corpus['candidates'] = []
        report = cc.run(self.write_corpus(), BASELINE)
        self.assertEqual([d['code'] for d in report['diagnostics']], ['fixture-invalid'])
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus())])[0], 2)

    def test_malformed_inputs_are_setup_failures_not_crashes(self):
        bad = self.tmp / 'bad.json'
        bad.write_text('{not json')
        self.assertEqual(cc.run(bad, BASELINE)['diagnostics'][0]['code'], 'fixture-invalid')
        self.assertEqual(quiet_main(['--corpus', str(bad)])[0], 2)
        del self.corpus['bundles']
        self.assertEqual(cc.run(self.write_corpus(), BASELINE)['diagnostics'][0]['code'], 'fixture-invalid')
        self.assertEqual(quiet_main(['--corpus', str(self.write_corpus())])[0], 2)
        copy = self.tmp / 'v1'
        shutil.copytree(BASELINE, copy)
        (copy / 'IMPORT_MANIFEST.json').write_text('[]')
        self.assertEqual(cc.run(CORPUS, copy)['diagnostics'][0]['code'], 'baseline-not-frozen')

    def test_migration_that_breaks_cross_record_references_fails(self):
        candidate = next(c for c in self.corpus['candidates'] if c['id'] == 'used-field-renamed-with-migration')
        candidate['migration']['ops']['resource-estimate'].append(
            {'op': 'replace', 'path': '/estimates/*/selection_ids/0', 'value': 'sel_unknown'})
        result = by_id(cc.run(self.write_corpus(), BASELINE))['used-field-renamed-with-migration']
        self.assertFalse(result['migration']['passed'])
        self.assertEqual(result['classification'], 'incompatible')

    def test_schema_ids_resolve_locally_only(self):
        schemas = {'a.schema.json': {'$schema': 'https://json-schema.org/draft/2020-12/schema',
                                     '$id': 'https://schemas.ai-builder.example/v1/a.schema.json',
                                     '$ref': 'https://example.org/remote.schema.json'}}
        reader = cc.Reader('t', schemas, 'strict')
        with self.assertRaises(cc.SetupError) as ctx:
            reader.validate('a.schema.json', {})
        self.assertEqual(ctx.exception.code, 'unresolved-reference')


class CandidateDirectoryTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        shutil.copytree(BASELINE / 'schemas', self.tmp / 'schemas')
        (self.tmp / 'examples').mkdir()
        for name in ('build.json', 'event.json', 'resource-estimate.json'):
            shutil.copy(BASELINE / 'examples' / name, self.tmp / 'examples' / name)

    def test_unchanged_package_is_compatible(self):
        report = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)
        self.assertEqual(report['candidates'][0]['classification'], 'compatible')
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 0)

    def test_narrowed_package_is_reported_with_evidence(self):
        path = self.tmp / 'schemas/build.schema.json'
        schema = json.loads(path.read_text())
        schema['properties']['lifecycle']['enum'].remove('archived')
        path.write_text(json.dumps(schema))
        status, out = quiet_main(['--candidate-dir', str(self.tmp)])
        self.assertEqual(status, 1)
        self.assertIn('rec.build.lifecycle-archived', out)

    def test_package_without_outputs_is_unverified(self):
        shutil.rmtree(self.tmp / 'examples')
        path = self.tmp / 'schemas/build.schema.json'
        schema = json.loads(path.read_text())
        schema['properties']['lifecycle']['enum'].append('retired')
        path.write_text(json.dumps(schema))
        report = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)
        self.assertEqual(report['candidates'][0]['classification'], 'unverified')
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)

    def test_schema_without_dialect_is_a_setup_failure(self):
        path = self.tmp / 'schemas/event.schema.json'
        schema = json.loads(path.read_text())
        del schema['$schema']
        path.write_text(json.dumps(schema))
        report = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)
        self.assertEqual(report['candidates'][0]['setup']['code'], 'invalid-candidate')
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)
        self.assertNotIn(str(self.tmp), json.dumps(report))
        schema['$schema'] = 'https://json-schema.org/draft/2020-12/schemaa'
        path.write_text(json.dumps(schema))
        report = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)
        self.assertEqual(report['candidates'][0]['setup']['code'], 'invalid-candidate')
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)

    def test_examples_outside_the_corpus_kinds_are_named(self):
        # Every shipped example is now a corpus kind (Part of #589), so stage a standalone selection.
        build = json.loads((BASELINE / 'examples/build.json').read_text())
        (self.tmp / 'examples/selection.json').write_text(json.dumps(build['selections'][0]))
        path = self.tmp / 'schemas/selection.schema.json'
        schema = json.loads(path.read_text())
        schema['title'] = schema.get('title', '') + ' (candidate)'
        path.write_text(json.dumps(schema))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['ignored_outputs'], ['selection.json'])
        self.assertEqual(result['classification'], 'unverified')
        # selection.json is producer-checked but not read by any consumer, so the change stays a gap.
        self.assertIn('selection.schema.json: no candidate output reads', result['setup']['detail'])

    def test_a_staged_catalog_is_a_corpus_output(self):
        # Catalog snapshots are a corpus kind (Part of #589): a staged catalog.json is read by every
        # enrolled consumer and checked against the build that locks it.
        shutil.copy(BASELINE / 'examples/catalog.json', self.tmp / 'examples/catalog.json')
        self.edit_schema('catalog-snapshot.schema.json', lambda s: s.update(title=s.get('title', '') + ' (candidate)'))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['ignored_outputs'], [])
        self.assertEqual(result['classification'], 'compatible')
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 0)
        # catalog-item.schema.json is also a top-level schema, and no standalone item is read in
        # either direction, so a change there stays a gap even with the snapshot exercised.
        self.edit_schema('catalog-item.schema.json', lambda s: s.update(title=s.get('title', '') + ' (candidate)'))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertIn('catalog-item.schema.json: no candidate output reads catalog-item.schema.json', result['setup']['detail'])
        self.edit_schema('catalog-item.schema.json', lambda s: s.update(title=s['title'].replace(' (candidate)', '')))
        catalog = json.loads((self.tmp / 'examples/catalog.json').read_text())
        metered = next(i for i in catalog['items'] if i['id'] == 'cat.model.fixture')
        metered['billing_class'] = 'metered'
        (self.tmp / 'examples/catalog.json').write_text(json.dumps(catalog))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['classification'], 'incompatible')
        self.assertEqual(result['affected_consumers'], ['research-reference-reconciliation'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 1)

    def edit_schema(self, name, change):
        path = self.tmp / 'schemas' / name
        schema = json.loads(path.read_text())
        change(schema)
        path.write_text(json.dumps(schema))

    def test_changed_definition_used_only_by_unread_schemas_is_unverified(self):
        def widen_money(schema):
            schema['$defs']['money']['properties']['exponent'] = {'type': 'integer'}
        self.edit_schema('common.schema.json', widen_money)
        report = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)
        result = report['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertIn('common.schema.json#/$defs/money', result['setup']['detail'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)
        # A cost estimate alone still leaves pricebooks, the other money reader, unread.
        shutil.copy(BASELINE / 'examples/cost-estimate.json', self.tmp / 'examples/cost-estimate.json')
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertIn('no candidate output reads pricebook.schema.json', result['setup']['detail'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)
        # With both money readers shipped and read by every consumer, the widening is compatible.
        shutil.copy(BASELINE / 'examples/pricebook.json', self.tmp / 'examples/pricebook.json')
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['classification'], 'compatible')
        self.assertEqual(result['ignored_outputs'], [])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 0)
        # Breaking money now fails its own producer on the shipped quote.
        self.edit_schema('common.schema.json', lambda s: s['$defs'].update(money={'type': 'null'}))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['setup']['code'], 'invalid-candidate')
        self.assertIn('cost-estimate.json', result['setup']['detail'])

    def test_unchecked_outputs_are_a_gap_whenever_schemas_change(self):
        for name in ('evaluation-report.json', 'catalog.json'):
            shutil.copy(BASELINE / 'examples' / name, self.tmp / 'examples' / name)
        build = json.loads((BASELINE / 'examples/build.json').read_text())
        (self.tmp / 'examples/selection.json').write_text(json.dumps(build['selections'][0]))

        def widen(schema):
            schema['properties']['lifecycle']['enum'].append('retired')
        self.edit_schema('build.schema.json', widen)
        # Every ignored example has a schema in the package and passes it, so a fully
        # exercised widening stays compatible.
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['ignored_outputs'], ['selection.json'])
        self.assertEqual(result['classification'], 'compatible')
        # An example no schema in the package covers is never checked, so it blocks a verdict.
        (self.tmp / 'examples/mystery.json').write_text('{}')
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertIn('outputs not checked against any schema in the package: mystery.json', result['setup']['detail'])

    def test_catalog_example_is_checked_against_the_snapshot_schema(self):
        shutil.copy(BASELINE / 'examples/catalog.json', self.tmp / 'examples/catalog.json')
        self.edit_schema('catalog-snapshot.schema.json', lambda s: s['required'].append('not_in_the_example'))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['setup']['code'], 'invalid-candidate')
        self.assertIn('catalog.json fails its own producer validator', result['setup']['detail'])

    def test_loosened_types_do_not_crash_the_domain_checks(self):
        def nullable_metric(schema):
            schema['properties']['estimates']['items']['properties']['metric'] = {'type': ['string', 'null']}
        self.edit_schema('resource-estimate.schema.json', nullable_metric)
        path = self.tmp / 'examples/resource-estimate.json'
        doc = json.loads(path.read_text())
        doc['estimates'][0]['metric'] = None
        path.write_text(json.dumps(doc))
        report = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)
        result = report['candidates'][0]
        self.assertNotIn('setup', result)
        self.assertEqual(result['classification'], 'incompatible')
        self.assertIn('structural', result['failure_types'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 1)
        bundle = {'build': None, 'resource-estimate': {'estimates': [None, {'metric': 3}], 'build_id': None},
                  'event': {'payload': None}, 'ruleset': [], 'dependency-graph': 'x',
                  'cost-estimate': None, 'pricebook': {'rates': None}}
        for check in cc.DOMAIN_CHECKS.values():
            if check is cc.check_expected_quantities:
                self.assertEqual(check(bundle, {}), [])
            else:
                self.assertEqual(check(bundle), [])
        self.assertEqual(cc.check_revision_locks({'build': {'locks': None}}), [])

    def test_unhashable_selection_ids_keep_the_staged_verdict(self):
        # A widened schema can let a selection ID be a list. Every domain check must treat it as
        # naming no selection, so the staged package keeps its consumer verdict instead of
        # stopping as invalid-candidate (Part of #589).
        def widen(schema, pointer):
            node = schema
            for key in pointer[:-1]:
                node = node[key]
            node[pointer[-1]] = {'anyOf': [node[pointer[-1]], {'type': 'array'}]}

        def stage(schema_file, pointer, example, change):
            self.reset_package()
            self.edit_schema(schema_file, lambda s: widen(s, pointer))
            path = self.tmp / 'examples' / example
            doc = json.loads(path.read_text())
            change(doc)
            path.write_text(json.dumps(doc))
            return cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]

        def build_id(doc):
            next(s for s in doc['selections'] if s['id'] == 'sel_storage')['id'] = ['sel_storage']

        def line_id(doc):
            next(l for l in doc['line_items'] if l['selection_id'] == 'sel_storage')['selection_id'] = ['sel_storage']

        cases = {
            'build selection': ('selection.schema.json', ('properties', 'id'), 'build.json', build_id),
            'quote line': ('cost-estimate.schema.json', ('properties', 'line_items', 'items', 'properties', 'selection_id'),
                           'cost-estimate.json', line_id),
        }
        for name, args in cases.items():
            with self.subTest(case=name):
                result = stage(*args)
                self.assertNotIn('setup', result)
                self.assertEqual(result['classification'], 'incompatible')
                self.assertIn('research-reference-reconciliation', result['affected_consumers'])
                checks = {f['check'] for c in failing(result, consumer='research-reference-reconciliation')
                          for f in c['failures'] if f['failure_type'] == 'domain'}
                self.assertIn('billing-coverage', checks)
                self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 1)

    def reset_package(self):
        """Reset the staged package to the v1 schemas and every corpus example."""
        shutil.rmtree(self.tmp / 'schemas')
        shutil.copytree(BASELINE / 'schemas', self.tmp / 'schemas')
        for name in cc.SAMPLE_SCHEMAS:
            shutil.copy(BASELINE / 'examples' / name, self.tmp / 'examples' / name)

    def test_other_files_under_schemas_are_compared(self):
        path = self.tmp / 'schemas/component-registry.json'
        registry = json.loads(path.read_text())
        del registry['kinds']['workload']
        path.write_text(json.dumps(registry))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertEqual(result['setup']['code'], 'uncovered-change')
        self.assertIn('component-registry.json', result['setup']['detail'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)

    def test_narrowed_package_no_record_hits_is_unverified(self):
        def drop_deployed(schema):
            schema['properties']['lifecycle']['enum'].remove('deployed')
        self.edit_schema('build.schema.json', drop_deployed)
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertIn('build.schema.json#/properties/lifecycle/enum: removed "deployed"', result['setup']['detail'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)

    def test_schema_ids_and_dialects_must_be_unambiguous(self):
        graph_id = json.loads((self.tmp / 'schemas/dependency-graph.schema.json').read_text())['$id']
        self.edit_schema('ruleset.schema.json', lambda s: s.__setitem__('$id', graph_id))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['setup']['code'], 'invalid-candidate')
        self.assertIn('both claim $id', result['setup']['detail'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)
        shutil.copy(BASELINE / 'schemas/ruleset.schema.json', self.tmp / 'schemas/ruleset.schema.json')
        self.edit_schema('event.schema.json',
                         lambda s: s.__setitem__('$schema', 'https://json-schema.org/draft/2019-09/schema'))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['setup']['code'], 'invalid-candidate')
        self.assertIn('2019-09', result['setup']['detail'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)

    def test_changed_definition_nothing_references_is_unverified(self):
        self.edit_schema('common.schema.json', lambda s: s['$defs'].__setitem__('secret_ref', False))
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertIn('common.schema.json#/$defs/secret_ref: no schema reads this definition', result['setup']['detail'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)

    def test_directories_named_like_json_files_do_not_crash(self):
        (self.tmp / 'examples/zz.json').mkdir()
        (self.tmp / 'schemas/zz.schema.json').mkdir()
        report = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)
        self.assertEqual(report['candidates'][0]['classification'], 'compatible')
        (self.tmp / 'schemas/zz.schema.json/inner.json').write_text('{}')
        result = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertIn('zz.schema.json/inner.json', result['setup']['detail'])
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)
        with self.assertRaises(cc.SetupError) as ctx:
            cc.load_json(self.tmp / 'examples/zz.json', 'invalid-candidate')
        self.assertEqual(ctx.exception.code, 'invalid-candidate')

    def test_unreadable_example_is_an_invalid_candidate(self):
        (self.tmp / 'examples/build.json').write_text('{not json')
        report = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)
        self.assertEqual(report['diagnostics'][-1]['code'], 'invalid-candidate')
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)

    def test_unusable_package_is_a_setup_failure(self):
        shutil.rmtree(self.tmp / 'schemas')
        (self.tmp / 'schemas').mkdir()
        report = cc.run(CORPUS, BASELINE, candidate_dir=self.tmp)
        self.assertEqual(report['diagnostics'][-1]['code'], 'invalid-candidate')
        self.assertEqual(quiet_main(['--candidate-dir', str(self.tmp)])[0], 2)


class HelperTest(unittest.TestCase):
    def test_strict_date_time(self):
        for good in ('2026-10-16T09:00:00Z', '2026-10-16t09:00:00.5+05:30', '2024-02-29T23:59:60Z'):
            self.assertTrue(cc.strict_date_time(good), good)
        for bad in ('yesterday', '2026-10-16', '2026-13-01T00:00:00Z', '2025-02-29T00:00:00Z', '2026-10-16T24:00:00Z',
                    '2026-10-16 09:00:00Z', '2026-10-16T09:00:00Z\n', '\u0662\u0660\u0662\u0666-10-16T09:00:00Z',
                    '2026-10-16T09:00:00+25:99', '2026-10-16T09:00:00+05:60'):
            self.assertFalse(cc.strict_date_time(bad), bad)

    def test_strict_uri(self):
        for good in ('https://example.org/a?b=c#d', 'urn:isbn:0451450523', 'http://[::1]:8080/x', 'mailto:a@example.org',
                     'https://user@example.org:443/', 'https://example.org/%00', 'https://example.org/%1B',
                     'https://example.org/%7F'):
            self.assertTrue(cc.strict_uri(good), good)
        for bad in ('not a uri', '/relative/path', 'https://example.org/a b', 'http://[zz]/', 'https://example.org/%zz',
                    'https://ex\u00e4mple.com/', 'http://a:b:c/', 'http://[::1/',
                    'https://example.org/\x00', 'https://example.org/\x1b[31m', 'https://example.org/\x7f'):
            self.assertFalse(cc.strict_uri(bad), repr(bad))
        for code in (*range(0x00, 0x20), 0x7f):
            candidate = f'https://example.org/{chr(code)}'
            with self.subTest(control=hex(code)):
                self.assertFalse(cc.strict_uri(candidate), repr(candidate))
        reader = cc.Reader('strict', {
            'u.schema.json': {'$schema': cc.DIALECT, '$id': 'https://example.test/u.schema.json',
                              'type': 'string', 'format': 'uri'},
        }, 'strict')
        for bad in ('https://example.org/\x00', 'https://example.org/\x1b[31m', 'https://example.org/\x7f'):
            failures = reader.validate('u.schema.json', bad)
            self.assertEqual([f['failure_type'] for f in failures], ['format'], repr(bad))

    def test_patch_operations_and_wildcards(self):
        doc = {'items': [{'a': 1}, {'a': 2}], 'x': {'y': 1}}
        out = cc.apply_patch(doc, [
            {'op': 'move', 'from': '/items/*/a', 'path': '/items/*/b'},
            {'op': 'add', 'path': '/items/-', 'value': {'b': 3}},
            {'op': 'replace', 'path': '/x/y', 'value': 2},
            {'op': 'remove', 'path': '/items/0'},
        ])
        self.assertEqual(out, {'items': [{'b': 2}, {'b': 3}], 'x': {'y': 2}})
        self.assertEqual(doc['items'][0], {'a': 1})
        with self.assertRaises(KeyError):
            cc.apply_patch(doc, [{'op': 'replace', 'path': '/nope', 'value': 1}])
        with self.assertRaises(ValueError):
            cc.apply_patch(doc, [{'op': 'move', 'from': '/items/*/typo', 'path': '/items/*/b'}])
        self.assertEqual(cc.apply_patch({'a': [1, 2, 3]}, [{'op': 'remove', 'path': '/a/*'}]), {'a': []})
        with self.assertRaises(ValueError):
            cc.apply_patch({'a': []}, [{'op': 'remove', 'path': '/a/*'}])

    def test_vouching_needs_a_failure_at_the_narrowed_rule_itself(self):
        def cell(pointer, message):
            return {'failures': [{'schema_path': f'event.schema.json#{pointer}', 'message': message}]}
        required = cell('/required', "'subject_version' is a required property")
        # The failure at /required shows a new subject_version requirement, but not a second
        # member required beside it, a banned sibling or a root rule on the same object.
        self.assertTrue(cc.shown_by(('event.schema.json', '/required',
                                     'event.schema.json#/required: now requires subject_version'), [required]))
        self.assertFalse(cc.shown_by(('event.schema.json', '/required', 'event.schema.json#/required: '
                                      'now requires subject_version, correlation_id'), [required]))
        self.assertFalse(cc.shown_by(('event.schema.json', '/properties/causation_id', 'event.schema.json#'
                                      '/properties/causation_id: now rejects every value'), [required]))
        self.assertFalse(cc.shown_by(('event.schema.json', '/not', 'event.schema.json#/not: added'), [required]))
        # A failure at or inside the narrowed subschema does vouch for it.
        self.assertTrue(cc.shown_by(('event.schema.json', '/properties/causation_id', 'event.schema.json#'
                                     '/properties/causation_id: now rejects every value'),
                                    [cell('/properties/causation_id', 'False schema does not allow 1')]))
        self.assertTrue(cc.shown_by(('event.schema.json', '/not', 'event.schema.json#/not: added'),
                                    [cell('/not', 'should not be valid')]))
        # A removed member of a closed object is shown only by a failure that names it.
        removed = ('event.schema.json', '/properties/causation_id',
                   'event.schema.json#/properties/causation_id: property removed')
        self.assertTrue(cc.shown_by(removed, [cell('/additionalProperties',
                                                   "Additional properties are not allowed ('causation_id' was unexpected)")]))
        self.assertFalse(cc.shown_by(removed, [cell('/additionalProperties',
                                                    "Additional properties are not allowed ('other' was unexpected)")]))

    def test_narrowing_pass_separates_widening_from_narrowing(self):
        base = {'type': 'object', 'additionalProperties': False, 'required': ['a'],
                'properties': {'a': {'type': 'string', 'enum': ['x', 'y'], 'maxLength': 5},
                               'b': {'type': 'integer', 'minimum': 0}}}
        widen = json.loads(json.dumps(base))
        widen['required'] = []
        widen['properties']['a']['enum'].append('z')
        widen['properties']['a']['maxLength'] = 9
        widen['properties']['b'] = {'type': ['integer', 'null'], 'minimum': -1, 'description': 'more'}
        widen['properties']['c'] = {'type': 'string'}
        self.assertEqual(cc._narrowings(base, widen, ''), [])
        narrow = json.loads(json.dumps(base))
        narrow['required'].append('b')
        narrow['properties']['a']['enum'].remove('y')
        narrow['properties']['a']['pattern'] = '^x$'
        narrow['properties']['b']['minimum'] = 1
        del narrow['properties']['b']['type']
        narrow['properties']['b']['type'] = 'string'
        found = cc._narrowings(base, narrow, '')
        self.assertIn('/required: now requires b', found)
        self.assertIn('/properties/a/enum: removed "y"', found)
        self.assertIn('/properties/a/pattern: added', found)
        self.assertIn('/properties/b/minimum: tightened to 1', found)
        self.assertTrue(any(f.startswith('/properties/b/type: type narrowed') for f in found))
        self.assertEqual(cc._narrowings(base, {**base, 'properties': {'a': base['properties']['a']}}, ''),
                         ['/properties/b: property removed'])
        self.assertEqual(cc._narrowings({'type': 'string'}, False, '/x'), ['/x: now rejects every value'])

    def test_new_member_rules_on_open_objects_are_narrowings(self):
        new = {'properties': {'kind': {'type': 'string'}}}
        self.assertEqual(cc._narrowings({}, new, '/literal'),
                         ['/literal/properties/kind: new property constrains a member v1 already allows'])
        ref = {'$ref': 'common.schema.json#/$defs/extensions'}
        self.assertTrue(cc._narrowings(ref, {**ref, **new}, '/extensions'))
        self.assertTrue(cc._narrowings({'type': 'object'}, {'type': 'object', **new}, ''))
        # A trivially accepting member, or a closed baseline object, cannot narrow.
        self.assertEqual(cc._narrowings({}, {'properties': {'kind': {}}}, ''), [])
        self.assertEqual(cc._narrowings({'additionalProperties': False}, {'additionalProperties': False, **new}, ''), [])
        self.assertEqual(cc._narrowings({'unevaluatedProperties': False}, {'unevaluatedProperties': False, **new}, ''), [])

    def test_new_rule_for_a_member_pattern_properties_allows_is_a_narrowing(self):
        base = {'type': 'object', 'additionalProperties': False,
                'patternProperties': {'^x_[a-z][a-z0-9_]*$': {}}}
        cand = {**base, 'properties': {'x_foo': {'type': 'integer'}}}
        self.assertEqual(cc._narrowings(base, cand, ''),
                         ['/properties/x_foo: new property constrains a member v1 already allows'])
        # A name no pattern matches was rejected before, so a rule for it only widens.
        self.assertEqual(cc._narrowings(base, {**base, 'properties': {'other': {'type': 'integer'}}}, ''), [])
        common = json.loads((BASELINE / 'schemas/common.schema.json').read_text())
        extensions = common['$defs']['extensions']
        self.assertTrue(cc._narrowings(extensions, {**extensions, 'properties': {'x_foo': {'type': 'integer'}}}, ''))

    def test_one_of_not_if_and_null_const_changes_are_narrowings(self):
        base = {'oneOf': [{'required': ['a']}, {'required': ['b']}]}
        widened = {'oneOf': [{}, {'required': ['b']}]}
        self.assertEqual(cc._narrowings(base, widened, ''), ['/oneOf: changed'])
        self.assertEqual(cc._narrowings({'not': {'type': 'null'}}, {'not': {}}, ''), ['/not: changed'])
        self.assertEqual(cc._narrowings({'if': {'required': ['a']}}, {'if': {}}, ''), ['/if: changed'])
        self.assertEqual(cc._narrowings({}, {'const': None}, ''), ['/const: const added'])
        # anyOf and allOf branches still compare one by one.
        self.assertEqual(cc._narrowings({'anyOf': [{'type': 'string'}]}, {'anyOf': [{'type': ['string', 'null']}]}, ''), [])

    def test_bool_and_number_values_are_distinct_in_narrowings_and_changed_nodes(self):
        for left, right in (
            (True, 1), (1, True), (False, 0), (0, False), (True, 1.0), (False, 0.0),
            ([0, 1], [False, True]), ({'a': [1]}, {'a': [True]}), ([{'k': 0}], [{'k': False}]),
            (None, False), ({}, []),
        ):
            with self.subTest(distinct=(left, right)):
                self.assertFalse(cc._json_equal(left, right))
        for left, right in (
            (True, True), (False, False), (1, 1.0), (0, 0.0),
            ([0, 1], [0.0, 1.0]), ({'a': [1, {'b': 0}]}, {'a': [1.0, {'b': 0.0}]}),
        ):
            with self.subTest(equal=(left, right)):
                self.assertTrue(cc._json_equal(left, right))

        self.assertEqual(cc._narrowings({'enum': [0, 1]}, {'enum': [False, True]}, ''), ['/enum: removed 0, 1'])
        self.assertEqual(cc._narrowings({'enum': [False, True]}, {'enum': [0, 1]}, ''), ['/enum: removed false, true'])
        self.assertEqual(cc._narrowings({'enum': [1, 2]}, {'enum': [True, 2]}, ''), ['/enum: removed 1'])
        self.assertEqual(cc._narrowings({'enum': [True, 1]}, {'enum': [1]}, ''), ['/enum: removed true'])
        self.assertEqual(cc._narrowings({'enum': [1]}, {'enum': [True, 1]}, ''), [])
        self.assertEqual(cc._narrowings({'enum': [[1], {'a': 0}]}, {'enum': [[True], {'a': False}]}, ''),
                         ['/enum: removed [1], {"a": 0}'])
        self.assertEqual(cc._narrowings({'const': 1}, {'const': True}, ''), ['/const: const changed'])
        self.assertEqual(cc._narrowings({'const': True}, {'const': 1}, ''), ['/const: const changed'])
        self.assertEqual(cc._narrowings({'const': 0}, {'const': False}, ''), ['/const: const changed'])
        self.assertEqual(cc._narrowings({'const': False}, {'const': 0}, ''), ['/const: const changed'])
        self.assertEqual(cc._narrowings({'const': [1]}, {'const': [True]}, ''), ['/const: const changed'])
        self.assertEqual(cc._narrowings({'const': {'a': 0}}, {'const': {'a': False}}, ''), ['/const: const changed'])
        self.assertEqual(cc._narrowings({'const': None}, {'const': False}, ''), ['/const: const changed'])
        self.assertEqual(cc._narrowings({'not': {'const': 1}}, {'not': {'const': True}}, ''), ['/not: changed'])
        self.assertEqual(cc._narrowings({'anyOf': [{'const': 1}]}, {'anyOf': [{'const': True}]}, ''),
                         ['/anyOf/0/const: const changed'])
        self.assertEqual(cc._narrowings({'properties': {'x': {'const': 1}}},
                                        {'properties': {'x': {'const': True}}}, ''),
                         ['/properties/x/const: const changed'])
        # JSON Schema treats 1 and 1.0 as equal numbers, so float/int spelling changes do not narrow.
        self.assertEqual(cc._narrowings({'const': 1}, {'const': 1.0}, ''), [])
        self.assertEqual(cc._narrowings({'enum': [0, 1]}, {'enum': [0.0, 1.0]}, ''), [])
        self.assertEqual(cc._narrowings({'enum': [1, 2]}, {'enum': [1.0, 2.0, 3]}, ''), [])
        self.assertEqual(cc._narrowings({'enum': [[1], {'a': 0}]}, {'enum': [[1.0], {'a': 0.0}]}, ''), [])

        self.assertEqual(cc.changed_nodes({'a.schema.json': {'const': 1}}, {'a.schema.json': {'const': True}}),
                         [('a.schema.json', None)])
        self.assertEqual(cc.changed_nodes({'a.schema.json': {'enum': [0, 1]}}, {'a.schema.json': {'enum': [False, True]}}),
                         [('a.schema.json', None)])
        self.assertEqual(cc.changed_nodes({'a.schema.json': {'$defs': {'flag': {'const': 0}}}},
                                          {'a.schema.json': {'$defs': {'flag': {'const': False}}}}),
                         [('a.schema.json', 'flag')])
        self.assertEqual(cc.changed_nodes({'a.schema.json': {'const': 1}}, {'a.schema.json': {'const': 1.0}}), [])
        self.assertEqual(cc.narrowing_changes({'a.schema.json': {'enum': [0, 1]}},
                                              {'a.schema.json': {'enum': [False, True]}}),
                         [('a.schema.json', '/enum', 'a.schema.json#/enum: removed 0, 1')])
        self.assertEqual(cc.narrowing_changes({'a.schema.json': {'const': 1}}, {'a.schema.json': {'const': True}}),
                         [('a.schema.json', '/const', 'a.schema.json#/const: const changed')])
        self.assertTrue(cc.uncovered_changes({'a.schema.json': {'const': 1}}, {'a.schema.json': {'const': True}}, [], []))

    def test_tolerant_reader_only_drops_closed_objects(self):
        schema = {'type': 'object', 'additionalProperties': False, 'properties': {'p': {'additionalProperties': {'type': 'string'}}}}
        self.assertEqual(cc.without_additional_properties(schema),
                         {'type': 'object', 'properties': {'p': {'additionalProperties': {'type': 'string'}}}})


WORKFLOW = ROOT / '.github/workflows/contract-compatibility.yml'
REVISION = '0123456789abcdef0123456789abcdef01234567'
BASE = 'fad70f5a05c0ff99f5f77ea70bc1d482c42bf0b2'
MERGE = '4ee8a19000000000000000000000000000000000'
TREE = '6013c11b273fb49aa084bfb9dfeff40e1fa17c15'
MERGE_ARGS = ['--source-revision', REVISION, '--base-revision', BASE, '--tested-revision', MERGE, '--tested-tree', TREE]


class EvidencePublicationTest(unittest.TestCase):
    """Job summary, source revision and the advisory workflow (Refs #591)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def test_source_revision_is_recorded_only_when_given(self):
        plain, stamped = self.tmp / 'plain.json', self.tmp / 'stamped.json'
        self.assertEqual(quiet_main(['--json', str(plain)])[0], 0)
        self.assertEqual(quiet_main(['--json', str(stamped), '--source-revision', REVISION])[0], 0)
        plain_doc, stamped_doc = json.loads(plain.read_text()), json.loads(stamped.read_text())
        self.assertNotIn('source', plain_doc)
        self.assertEqual(stamped_doc.pop('source'), {'revision': REVISION})
        # Apart from the stamp, the evidence is the same document.
        self.assertEqual(stamped_doc, plain_doc)

    def test_pull_request_provenance_is_recorded_as_distinct_fields(self):
        plain, stamped = self.tmp / 'plain.json', self.tmp / 'pr.json'
        self.assertEqual(quiet_main(['--json', str(plain)])[0], 0)
        self.assertEqual(quiet_main(['--json', str(stamped)] + MERGE_ARGS)[0], 0)
        doc = json.loads(stamped.read_text())
        self.assertEqual(doc.pop('source'), {'revision': REVISION, 'base_revision': BASE,
                                             'tested_revision': MERGE, 'tested_tree': TREE})
        self.assertEqual(doc, json.loads(plain.read_text()))

    def test_push_provenance_tests_the_head_itself_and_has_no_base(self):
        path = self.tmp / 'push.json'
        argv = ['--json', str(path), '--source-revision', REVISION, '--tested-revision', REVISION, '--tested-tree', TREE]
        self.assertEqual(quiet_main(argv)[0], 0)
        source = json.loads(path.read_text())['source']
        self.assertEqual(source, {'revision': REVISION, 'tested_revision': REVISION, 'tested_tree': TREE})
        self.assertNotIn('base_revision', source)

    def test_provenance_flags_need_their_partners_and_full_shas(self):
        partial = [
            ['--source-revision', REVISION, '--tested-revision', MERGE],
            ['--source-revision', REVISION, '--tested-tree', TREE],
            ['--source-revision', REVISION, '--base-revision', BASE],
            ['--base-revision', BASE, '--tested-revision', MERGE, '--tested-tree', TREE],
            ['--tested-revision', MERGE, '--tested-tree', TREE],
            # Neither a push (tested commit is the head) nor a test merge (base given).
            ['--source-revision', REVISION, '--tested-revision', MERGE, '--tested-tree', TREE],
        ]
        for argv in partial:
            with self.subTest(argv=argv), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as raised:
                    quiet_main(argv)
                self.assertEqual(raised.exception.code, 2)
        for flag in ('--base-revision', '--tested-revision', '--tested-tree'):
            for bad in ('HEAD^1', BASE[:7], BASE.upper()):
                argv = list(MERGE_ARGS)
                argv[argv.index(flag) + 1] = bad
                with self.subTest(flag=flag, value=bad), contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as raised:
                        quiet_main(argv)
                    self.assertEqual(raised.exception.code, 2)

    def test_source_revision_must_be_a_full_lowercase_sha(self):
        for bad in ('fad70f5', REVISION.upper(), REVISION + '0', 'main', ''):
            with self.subTest(value=bad), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as raised:
                    quiet_main(['--source-revision', bad])
                self.assertEqual(raised.exception.code, 2)

    def test_summary_is_appended_and_leads_with_the_outcome(self):
        summary = self.tmp / 'summary.md'
        summary.write_text('earlier step\n')
        status, stdout = quiet_main(['--summary', str(summary)] + MERGE_ARGS)
        self.assertEqual(status, 0)
        text = summary.read_text()
        self.assertTrue(text.startswith('earlier step\n## Contract compatibility (advisory)\n'))
        self.assertIn('Exit 0: ' + cc.EXIT_MEANINGS[0], text)
        self.assertIn(f'- Research revision under review: `{REVISION}`', text)
        self.assertIn(f'- Merged into base: `{BASE}`', text)
        self.assertIn(f'- Tested commit: `{MERGE}`', text)
        self.assertIn(f'- Tested tree: `{TREE}`', text)
        self.assertIn('- Classifications: compatible 7, intentionally-breaking-with-migration 1, incompatible 20', text)
        self.assertIn('not a required check', text)
        self.assertIn('stay unverified', text)
        # The matrix and the failing cells are the same as on stdout.
        self.assertIn(stdout.split('\n\n', 1)[1].strip(), text)
        self.assertIn('- Baseline contracts/v1 1.0.0', text)
        quiet_main(['--summary', str(summary)])
        self.assertEqual(summary.read_text().count('## Contract compatibility (advisory)'), 2)

    def test_summary_reports_setup_failures_as_exit_2(self):
        corpus = json.loads(CORPUS.read_text())
        website = next(c for c in corpus['consumers'] if c['id'] == 'website-gate-mirror')
        website['pin']['schemas_sha256'] = '0' * 64
        path = self.tmp / 'corpus.json'
        path.write_text(json.dumps(corpus))
        summary = self.tmp / 'summary.md'
        status, _ = quiet_main(['--corpus', str(path), '--summary', str(summary)])
        self.assertEqual(status, 2)
        text = summary.read_text()
        self.assertIn('Exit 2: ' + cc.EXIT_MEANINGS[2], text)
        self.assertIn('stale-pin', text)
        self.assertNotIn('Research revision under review', text)

    def test_every_exit_status_has_a_meaning(self):
        self.assertEqual(set(cc.EXIT_MEANINGS), {0, 1, 2})

    def test_advisory_workflow_publishes_evidence_without_masking_failures(self):
        import yaml
        text = WORKFLOW.read_text()
        workflow = yaml.safe_load(text)
        triggers = workflow.get('on', workflow.get(True))
        self.assertIn('pull_request', triggers)
        self.assertEqual(triggers['push'], {'branches': ['main']})
        self.assertEqual(workflow['permissions'], {'contents': 'read'})
        self.assertEqual(list(workflow['jobs']), ['contract-compatibility'])
        job = workflow['jobs']['contract-compatibility']
        self.assertEqual(job['name'], 'Contract compatibility (advisory)')
        steps = job['steps']
        # A failure must turn the job red: nothing may swallow it.
        self.assertNotIn('continue-on-error', job)
        for step in steps:
            self.assertNotIn('continue-on-error', step)
        for step in steps:
            if 'uses' in step:
                # Every action is pinned to a full commit SHA.
                self.assertRegex(step['uses'], r'^[\w.-]+/[\w.-]+@[0-9a-f]{40}$')
        checkout = next(s for s in steps if s.get('uses', '').startswith('actions/checkout@'))
        self.assertIs(checkout['with']['persist-credentials'], False)
        run = next(s for s in steps if 'check_contract_compatibility.py' in s.get('run', ''))
        for flag in ('--json "$RUNNER_TEMP/compatibility-evidence.json"', '--summary "$GITHUB_STEP_SUMMARY"',
                     '--source-revision "$SOURCE_REVISION"'):
            self.assertIn(flag, run['run'])
        self.assertNotIn('||', run['run'])
        self.assertNotIn('2>/dev/null', run['run'])
        # The shallow test merge has no parent commits, so its parents come from the raw object,
        # under a strict shell, and the merge must contain the head that is recorded.
        script = run['run']
        self.assertIn('set -euo pipefail', script)
        self.assertIn('git cat-file -p', script)
        self.assertNotIn('HEAD^1', script)
        self.assertIn('"$merged" != "$SOURCE_REVISION"', script)
        self.assertIn('"$tested" != "$SOURCE_REVISION"', script)
        for flag in ('--base-revision "$base"', '--tested-revision "$tested"', '--tested-tree "$tree"'):
            self.assertIn(flag, script)
        # Provenance is read before the checker runs, and the checker is the step's last command.
        self.assertLess(script.index('--tested-tree "$tree"'), script.index('python scripts/check_contract_compatibility.py'))
        self.assertTrue(script.rstrip().endswith('python scripts/check_contract_compatibility.py "${args[@]}"'))
        # A pull request run records its branch head, not the short-lived test merge commit.
        self.assertEqual(run['env']['SOURCE_REVISION'], '${{ github.event.pull_request.head.sha || github.sha }}')
        upload = next(s for s in steps if s.get('uses', '').startswith('actions/upload-artifact@'))
        self.assertEqual(upload['if'], 'always()')
        self.assertEqual(upload['with']['name'], 'compatibility-evidence')
        self.assertTrue(upload['with']['path'].endswith('/compatibility-evidence.json'))
        # The existing validation workflow is untouched by this job.
        self.assertNotIn('check_contract_compatibility', (ROOT / '.github/workflows/research-validation.yml').read_text())


class PriceReconciliationTest(unittest.TestCase):
    """Cost estimates and pricebooks in the corpus (Part of #589)."""

    @classmethod
    def setUpClass(cls):
        cls.report = cc.run(CORPUS, BASELINE)
        cls.results = by_id(cls.report)
        cls.corpus = json.loads(CORPUS.read_text())
        cls.records = cc.resolve_records(cls.corpus, BASELINE)

    def bundle(self, **docs):
        bundle = cc.bundle_with(self.corpus, self.records, {})
        bundle = json.loads(json.dumps(bundle))
        bundle.update(docs)
        return bundle

    def quote(self):
        return json.loads(json.dumps(self.records['rec.cost-estimate']['doc']))

    def found(self, bundle):
        return [(kind, pointer) for kind, pointer, _ in
                cc.check_pricebook_locks(bundle) + cc.check_price_reconciliation(bundle)]

    def test_quotes_and_pricebooks_are_pinned_records_in_the_default_bundle(self):
        bundle = self.corpus['bundles'][self.corpus['default_bundle']]
        self.assertEqual(bundle['cost-estimate'], 'rec.cost-estimate')
        self.assertEqual(bundle['pricebook'], 'rec.pricebook')
        manifest = json.loads((BASELINE / 'IMPORT_MANIFEST.json').read_text())
        pinned = {f['path']: f['sha256'] for f in manifest['files']}
        for rid in ('rec.cost-estimate', 'rec.pricebook'):
            entry = next(r for r in self.corpus['records'] if r['id'] == rid)
            self.assertEqual(pinned[entry['source']], entry['sha256'])
        self.assertEqual(self.corpus['corpus_version'], '1.4.0')

    def test_every_baseline_record_reconciles(self):
        self.assertEqual(self.found(self.bundle()), [])
        for rid in ('rec.cost-estimate.taxed-partial', 'rec.pricebook.valid-until'):
            rec = self.records[rid]
            with self.subTest(record=rid):
                self.assertEqual(self.found(self.bundle(**{rec['kind']: rec['doc']})), [])

    def test_reconciliation_consumer_is_enrolled_at_the_frozen_pin(self):
        consumer = next(c for c in self.report['consumers'] if c['id'] == 'research-reference-reconciliation')
        self.assertEqual(consumer['status'], 'enrolled')
        self.assertEqual(consumer['revision'], self.corpus['baseline']['commit'])
        self.assertIn('test_pricebook_and_quote_reconcile', consumer['models'])

    def test_money_widening_is_now_exercised_in_both_directions(self):
        result = self.results['money-member-added-not-emitted']
        self.assertEqual(result['classification'], 'compatible')
        self.assertEqual(result['coverage_gaps'], [])
        read = {(c['direction'], c['schema']) for c in result['cells'] if not c['domain']}
        for schema in ('cost-estimate.schema.json', 'pricebook.schema.json'):
            self.assertIn((cc.D1, schema), read)
            self.assertIn((cc.D2, schema), read)

    def test_domain_only_price_failures_are_caught_by_the_reconciliation_consumer(self):
        for cid, pointers in (
                ('line-amount-miscomputed', {'/line_items/0/amount/amount'}),
                ('mixed-currency-line', {'/line_items/1/unit_price', '/line_items/1/unit_price/currency',
                                         '/line_items/1/amount/currency'}),
                ('pricebook-rate-changed-in-place', {'/line_items/0/unit_price'})):
            with self.subTest(candidate=cid):
                result = self.results[cid]
                self.assertEqual(result['classification'], 'incompatible')
                self.assertEqual(result['producer_only'], 'compatible')
                self.assertEqual(result['failure_types'], ['domain'])
                self.assertEqual(result['affected_consumers'], ['research-reference-reconciliation'])
                cells = failing(result)
                self.assertTrue(all(c['domain'] and c['direction'] == cc.D2 for c in cells))
                self.assertEqual({f['instance_path'] for c in cells for f in c['failures']}, pointers)

    def test_quote_is_locked_to_the_bundled_build(self):
        quote = self.quote()
        quote['build_revision'] = 2
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})), [('cost-estimate', '/build_revision')])
        quote = self.quote()
        quote['build_id'] = 'build.other.fixture'
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})), [('cost-estimate', '/build_id')])

    def test_only_a_quote_citing_the_bundled_pricebook_is_reconciled(self):
        pricebook = json.loads(json.dumps(self.records['rec.pricebook']['doc']))
        pricebook['rates'][0]['unit_price']['amount'] = '0.90'
        self.assertEqual(self.found(self.bundle(pricebook=pricebook)), [('cost-estimate', '/line_items/0/unit_price')])
        self.assertIsNone(cc.price_reconciliation_gap(self.bundle(pricebook=pricebook)))
        pricebook['id'] = 'prices.fixture.2'
        self.assertEqual(self.found(self.bundle(pricebook=pricebook)), [])
        self.assertIn("cites pricebook 'prices.fixture.1' but the bundle carries 'prices.fixture.2'",
                      cc.price_reconciliation_gap(self.bundle(pricebook=pricebook)))
        quote = self.quote()
        quote['pricebook_id'] = ['prices.fixture.1']
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})), [])
        self.assertIsNotNone(cc.price_reconciliation_gap(self.bundle(**{'cost-estimate': quote})))
        self.assertIsNone(cc.price_reconciliation_gap({'cost-estimate': None, 'pricebook': None}))

    def run_extra(self, *candidates):
        corpus = json.loads(json.dumps(self.corpus))
        corpus['candidates'] = list(candidates)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'corpus.json'
            path.write_text(json.dumps(corpus))
            return by_id(cc.run(path, BASELINE))

    def test_a_quote_the_bundle_cannot_reconcile_is_unverified_not_compatible(self):
        # One pricebook slot cannot hold the old and the new pricebook, so a republish under a new
        # ID, or a broken quote that cites another ID, is a coverage gap, never a passing read.
        output = {'id': 'out.pricebook', 'kind': 'pricebook', 'schema': 'pricebook.schema.json', 'base': 'rec.pricebook',
                  'patches': [{'op': 'replace', 'path': '/id', 'value': 'prices.fixture.2'},
                              {'op': 'replace', 'path': '/rates/0/unit_price/amount', 'value': '0.90'}]}
        broken = {'id': 'out.cost-estimate', 'kind': 'cost-estimate', 'schema': 'cost-estimate.schema.json',
                  'base': 'rec.cost-estimate',
                  'patches': [{'op': 'replace', 'path': '/pricebook_id', 'value': 'prices.fixture.9'},
                              {'op': 'replace', 'path': '/line_items/0/amount/amount', 'value': '567.00'}]}
        results = self.run_extra(
            {'id': 'republished', 'version': 'x', 'outputs': [output], 'expected_classification': 'unverified'},
            {'id': 'broken-elsewhere', 'version': 'y', 'outputs': [broken], 'expected_classification': 'unverified'})
        for cid, cited, carried in (('republished', 'prices.fixture.1', 'prices.fixture.2'),
                                    ('broken-elsewhere', 'prices.fixture.9', 'prices.fixture.1')):
            with self.subTest(candidate=cid):
                result = results[cid]
                self.assertEqual(result['classification'], 'unverified')
                self.assertEqual(result['setup']['code'], 'uncovered-change')
                self.assertEqual(result['coverage_gaps'], [
                    f"research-reference-reconciliation: the cost estimate cites pricebook {cited!r} but the bundle "
                    f"carries {carried!r}, so price-reconciliation compared nothing ({cc.D2})"])

    def test_rate_and_selection_ids_must_be_unique(self):
        pricebook = json.loads(json.dumps(self.records['rec.pricebook']['doc']))
        pricebook['rates'].append(json.loads(json.dumps(pricebook['rates'][0])))
        self.assertIn(('pricebook', f'/rates/{len(pricebook["rates"]) - 1}/id'), self.found(self.bundle(pricebook=pricebook)))
        build = json.loads(json.dumps(self.records['rec.build']['doc']))
        build['selections'].append(json.loads(json.dumps(build['selections'][0])))
        self.assertIn(('build', f'/selections/{len(build["selections"]) - 1}/id'), self.found(self.bundle(build=build)))

    def test_each_line_must_match_its_rate_and_selection(self):
        cases = {
            'unknown rate': (lambda q: q['line_items'][0].update(price_rate_id='rate.missing.fixture'),
                             ('cost-estimate', '/line_items/0/price_rate_id')),
            'other meter': (lambda q: q['line_items'][0].update(meter='cpu_hour'),
                            ('cost-estimate', '/line_items/0/meter')),
            'unknown selection': (lambda q: q['line_items'][1].update(selection_id='sel_missing'),
                                  ('cost-estimate', '/line_items/1/selection_id')),
            'rate for another item': (lambda q: q['line_items'][1].update(selection_id='sel_compute_profile'),
                                      ('cost-estimate', '/line_items/1/price_rate_id')),
            'quantity does not decode': (lambda q: q['line_items'][0].update(quantity='seven'),
                                         ('cost-estimate', '/line_items/0/quantity')),
        }
        for name, (change, expected) in cases.items():
            with self.subTest(case=name):
                quote = self.quote()
                change(quote)
                self.assertIn(expected, self.found(self.bundle(**{'cost-estimate': quote})))

    def test_disabled_selection_is_not_billable(self):
        build = json.loads(json.dumps(self.records['rec.build']['doc']))
        next(s for s in build['selections'] if s['id'] == 'sel_storage')['enabled'] = False
        self.assertIn(('cost-estimate', '/line_items/1/selection_id'), self.found(self.bundle(build=build)))

    def test_quote_arithmetic_is_exact_decimal(self):
        quote = self.quote()
        quote['subtotal']['amount'] = '578.49'
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})),
                         [('cost-estimate', '/subtotal/amount'), ('cost-estimate', '/total/amount')])
        quote = self.quote()
        quote['total']['amount'] = '600.00'
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})), [('cost-estimate', '/total/amount')])
        quote = self.quote()
        quote['tax']['currency'] = 'EUR'
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})), [('cost-estimate', '/tax/currency')])
        # Trailing zeros are the same decimal value.
        quote = self.quote()
        quote['line_items'][0]['quantity'] = '720.000'
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})), [])
        # A foreign-currency line amount is reported once and not summed into the subtotal.
        quote = self.quote()
        quote['line_items'][1]['amount']['currency'] = 'EUR'
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})),
                         [('cost-estimate', '/line_items/1/amount/currency')])

    def test_arithmetic_beyond_default_decimal_precision_stays_exact(self):
        # 20-digit quantity x 12-place price needs 32 significant digits; the default 28 would round.
        quote = self.quote()
        line = quote['line_items'][0]
        line['quantity'] = '99999999999999999999'
        line['unit_price']['amount'] = '0.123456789012'
        line['amount']['amount'] = '12345678901199999999.876543210988'
        pricebook = json.loads(json.dumps(self.records['rec.pricebook']['doc']))
        pricebook['rates'][0]['unit_price']['amount'] = '0.123456789012'
        self.assertEqual(quote['line_items'][1]['amount']['amount'], '2.50')
        subtotal = '12345678901200000002.376543210988'
        quote['subtotal']['amount'] = subtotal
        quote['total']['amount'] = subtotal
        quote['tax']['amount'] = '0'
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote}, pricebook=pricebook)), [])
        line['amount']['amount'] = '12345678901199999999.876543210980'
        self.assertIn(('cost-estimate', '/line_items/0/amount/amount'),
                      self.found(self.bundle(**{'cost-estimate': quote}, pricebook=pricebook)))

    def test_amounts_outside_the_v1_decimal_pattern_are_reported_not_raised(self):
        for bad in ('1E999999', '9E+999999999', '-1', '1.0000000000001', ' 1', '01', 'Infinity'):
            with self.subTest(amount=bad):
                quote = self.quote()
                quote['line_items'][0]['quantity'] = bad
                quote['total']['amount'] = bad
                found = self.found(self.bundle(**{'cost-estimate': quote}))
                self.assertIn(('cost-estimate', '/line_items/0/quantity'), found)
                self.assertIn(('cost-estimate', '/total/amount'), found)

    def test_complete_quote_leaves_nothing_unpriced(self):
        quote = self.quote()
        quote['unpriced_selection_ids'] = ['sel_model']
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})),
                         [('cost-estimate', '/unpriced_selection_ids')])
        quote['coverage'] = 'partial'
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})), [])
        for loose in (None, {}, 'none'):
            with self.subTest(unpriced=loose):
                quote = self.quote()
                quote['unpriced_selection_ids'] = loose
                self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})),
                                 [('cost-estimate', '/unpriced_selection_ids')])

    def test_loosened_quotes_do_not_crash(self):
        quote = self.quote()
        quote['line_items'][0]['price_rate_id'] = ['rate.compute_profile.fixture']
        quote['line_items'][0]['selection_id'] = {'id': 'sel_compute_profile'}
        quote['line_items'][1] = None
        quote['subtotal'] = None
        quote['total']['amount'] = 'NaN'
        found = self.found(self.bundle(**{'cost-estimate': quote}))
        self.assertIn(('cost-estimate', '/line_items/0/price_rate_id'), found)
        self.assertIn(('cost-estimate', '/subtotal/amount'), found)
        self.assertIn(('cost-estimate', '/total/amount'), found)
        pricebook = {'id': 'prices.fixture.1', 'rates': [None, {'id': ['x']}, 'rate']}
        self.assertIn(('cost-estimate', '/line_items/0/price_rate_id'),
                      self.found(self.bundle(pricebook=pricebook)))
        self.assertEqual(self.found({'cost-estimate': None, 'pricebook': None, 'build': None}), [])

    def test_fixture_that_does_not_reconcile_is_rejected(self):
        corpus = json.loads(json.dumps(self.corpus))
        corpus['records'].append({
            'id': 'rec.cost-estimate.bad-total', 'kind': 'cost-estimate', 'schema': 'cost-estimate.schema.json',
            'base': 'rec.cost-estimate', 'patches': [{'op': 'replace', 'path': '/total/amount', 'value': '1.00'}],
            'provenance': 'synthetic', 'owner': 'test'})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'corpus.json'
            path.write_text(json.dumps(corpus))
            report = cc.run(path, BASELINE)
        self.assertEqual(report['diagnostics'][0]['code'], 'fixture-invalid')
        self.assertIn('rec.cost-estimate.bad-total', report['diagnostics'][0]['detail'])

    def test_staged_package_quote_is_reconciled(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            shutil.copytree(BASELINE / 'schemas', tmp / 'schemas')
            (tmp / 'examples').mkdir()
            for name in ('build.json', 'event.json', 'resource-estimate.json', 'cost-estimate.json', 'pricebook.json'):
                shutil.copy(BASELINE / 'examples' / name, tmp / 'examples' / name)
            result = cc.run(CORPUS, BASELINE, candidate_dir=tmp)['candidates'][0]
            self.assertEqual(result['classification'], 'compatible')
            path = tmp / 'examples/pricebook.json'
            doc = json.loads(path.read_text())
            doc['rates'][1]['unit_price']['amount'] = '0.06'
            path.write_text(json.dumps(doc))
            result = cc.run(CORPUS, BASELINE, candidate_dir=tmp)['candidates'][0]
            self.assertEqual(result['classification'], 'incompatible')
            self.assertEqual(result['affected_consumers'], ['research-reference-reconciliation'])
            self.assertEqual(quiet_main(['--candidate-dir', str(tmp)])[0], 1)


class CatalogBillingTest(unittest.TestCase):
    """The catalog snapshot in the corpus and the reference billing-class rule (Part of #589)."""

    @classmethod
    def setUpClass(cls):
        cls.report = cc.run(CORPUS, BASELINE)
        cls.results = by_id(cls.report)
        cls.corpus = json.loads(CORPUS.read_text())
        cls.records = cc.resolve_records(cls.corpus, BASELINE)

    def doc(self, rid):
        return json.loads(json.dumps(self.records[rid]['doc']))

    def bundle(self, **docs):
        bundle = json.loads(json.dumps(cc.bundle_with(self.corpus, self.records, {})))
        bundle.update(docs)
        return bundle

    def found(self, bundle):
        return [(check, kind, pointer) for check in ('catalog-refs', 'billing-coverage')
                for kind, pointer, _ in cc.DOMAIN_CHECKS[check](bundle)]

    def item(self, catalog, item_id):
        return next(i for i in catalog['items'] if i['id'] == item_id)

    def selection_index(self, item_id):
        return next(i for i, s in enumerate(self.records['rec.build']['doc']['selections'])
                    if s['catalog_item_id'] == item_id)

    def test_the_catalog_is_a_pinned_record_in_the_default_bundle(self):
        self.assertEqual(self.corpus['bundles'][self.corpus['default_bundle']]['catalog'], 'rec.catalog')
        manifest = json.loads((BASELINE / 'IMPORT_MANIFEST.json').read_text())
        pinned = {f['path']: f['sha256'] for f in manifest['files']}
        entry = next(r for r in self.corpus['records'] if r['id'] == 'rec.catalog')
        self.assertEqual(pinned[entry['source']], entry['sha256'])
        self.assertEqual(self.records['rec.build']['doc']['locks']['catalog_snapshot_id'],
                         self.records['rec.catalog']['doc']['id'])
        reconciliation = next(c for c in self.corpus['consumers'] if c['id'] == 'research-reference-reconciliation')
        for check in ('catalog-refs', 'billing-coverage'):
            self.assertIn(check, reconciliation['domain_checks'])
        self.assertNotIn('billing-class coverage', reconciliation['note'])

    def test_every_baseline_catalog_passes(self):
        self.assertEqual(self.found(self.bundle()), [])
        unknown = self.doc('rec.catalog.unselected-unknown')
        self.assertIn('unknown', {i['billing_class'] for i in unknown['items']})
        self.assertEqual(self.found(self.bundle(catalog=unknown)), [])
        self.assertIsNone(cc.catalog_gap(self.bundle(catalog=unknown)))

    def test_each_selection_resolves_to_its_catalog_item(self):
        model = self.selection_index('cat.model.fixture')
        cases = {
            'version bumped': (lambda c: self.item(c, 'cat.model.fixture').update(version='2026.11-demo'),
                               ('catalog-refs', 'build', f'/selections/{model}/catalog_item_version')),
            'kind changed': (lambda c: self.item(c, 'cat.model.fixture').update(kind='fine_tuned_model'),
                             ('catalog-refs', 'build', f'/selections/{model}/kind')),
        }
        for name, (change, expected) in cases.items():
            catalog = self.doc('rec.catalog')
            change(catalog)
            with self.subTest(case=name):
                self.assertEqual(self.found(self.bundle(catalog=catalog)), [expected])
        catalog = self.doc('rec.catalog')
        catalog['items'] = [i for i in catalog['items'] if i['id'] != 'cat.model.fixture']
        self.assertEqual(self.found(self.bundle(catalog=catalog)), [
            ('catalog-refs', 'build', f'/selections/{model}/catalog_item_id'),
            ('billing-coverage', 'build', f'/selections/{model}/catalog_item_id')])

    def test_a_complete_quote_bills_every_metered_selection_and_no_unknown_one(self):
        catalog = self.doc('rec.catalog')
        self.item(catalog, 'cat.model.fixture')['billing_class'] = 'metered'
        self.item(catalog, 'cat.tool.fixture')['billing_class'] = 'unknown'
        self.assertEqual(self.found(self.bundle(catalog=catalog)), [
            ('billing-coverage', 'cost-estimate', '/line_items'),
            ('billing-coverage', 'cost-estimate', '/coverage')])
        # Free and included items need no line; a quote's own lines satisfy metered items.
        catalog = self.doc('rec.catalog')
        self.item(catalog, 'cat.model.fixture')['billing_class'] = 'free'
        self.assertEqual(self.found(self.bundle(catalog=catalog)), [])
        quote = self.doc('rec.cost-estimate')
        quote['line_items'] = [l for l in quote['line_items'] if l['selection_id'] != 'sel_storage']
        self.assertEqual(self.found(self.bundle(**{'cost-estimate': quote})),
                         [('billing-coverage', 'cost-estimate', '/line_items')])

    def test_only_a_complete_quote_of_the_bundled_build_and_enabled_selections_are_held_to_the_rule(self):
        catalog = self.doc('rec.catalog')
        self.item(catalog, 'cat.model.fixture')['billing_class'] = 'unknown'
        partial = self.doc('rec.cost-estimate.taxed-partial')
        self.assertNotEqual(partial['coverage'], 'complete')
        self.assertEqual(self.found(self.bundle(catalog=catalog, **{'cost-estimate': partial})), [])
        other = self.doc('rec.cost-estimate')
        other['build_revision'] = other['build_revision'] + 1
        self.assertEqual(self.found(self.bundle(catalog=catalog, **{'cost-estimate': other})), [])
        build = self.doc('rec.build')
        build['selections'][self.selection_index('cat.model.fixture')]['enabled'] = False
        self.assertEqual(self.found(self.bundle(catalog=catalog, build=build)), [])

    def test_a_build_locked_to_another_snapshot_is_a_gap_not_a_pass(self):
        catalog = self.doc('rec.catalog')
        catalog['id'] = 'catalog.fixture.2'
        self.item(catalog, 'cat.model.fixture')['version'] = '2026.11-demo'
        self.assertEqual(self.found(self.bundle(catalog=catalog)), [])
        self.assertIn("the build locks catalog 'catalog.fixture.1' but the bundle carries 'catalog.fixture.2'",
                      cc.catalog_gap(self.bundle(catalog=catalog)))
        build = self.doc('rec.build')
        build['locks']['catalog_snapshot_id'] = ['catalog.fixture.1']
        self.assertEqual(self.found(self.bundle(build=build)), [])
        self.assertIsNotNone(cc.catalog_gap(self.bundle(build=build)))
        self.assertIsNone(cc.catalog_gap({'build': None, 'catalog': None}))

    def run_extra(self, *candidates):
        corpus = json.loads(json.dumps(self.corpus))
        corpus['candidates'] = list(candidates)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'corpus.json'
            path.write_text(json.dumps(corpus))
            return by_id(cc.run(path, BASELINE))

    def test_a_catalog_republished_under_a_new_id_is_unverified(self):
        # One catalog slot cannot hold the snapshot the stored build locks and the new one.
        output = {'id': 'out.catalog', 'kind': 'catalog', 'schema': 'catalog-snapshot.schema.json', 'base': 'rec.catalog',
                  'patches': [{'op': 'replace', 'path': '/id', 'value': 'catalog.fixture.2'}]}
        result = self.run_extra({'id': 'republished', 'version': 'x', 'outputs': [output],
                                 'expected_classification': 'unverified'})['republished']
        self.assertEqual(result['classification'], 'unverified')
        self.assertEqual(result['setup']['code'], 'uncovered-change')
        self.assertEqual(result['coverage_gaps'], [
            f"research-reference-reconciliation: the build locks catalog 'catalog.fixture.1' but the bundle "
            f"carries 'catalog.fixture.2', so {check} compared nothing ({cc.D2})"
            for check in ('catalog-refs', 'billing-coverage')] + [
            "research-reference-reconciliation: the build locks catalog_snapshot_id 'catalog.fixture.1' but the "
            "bundled catalog is 'catalog.fixture.2', which leaves its compatibility report out of the bundle, "
            f"so manifest-evidence compared nothing ({cc.D2})"])

    def test_duplicate_catalog_ids_cannot_hide_an_unbilled_model(self):
        catalog = self.doc('rec.catalog')
        model = self.item(catalog, 'cat.model.fixture')
        self.assertEqual(model['billing_class'], 'included')
        metered = dict(model, billing_class='metered')
        candidates = []
        for position in ('0', '-'):
            output = {'id': 'out.catalog', 'kind': 'catalog', 'schema': 'catalog-snapshot.schema.json',
                      'base': 'rec.catalog', 'patches': [{'op': 'add', 'path': f'/items/{position}', 'value': metered}]}
            candidates.append({'id': f'duplicate-{position}', 'version': 'x', 'outputs': [output],
                               'expected_classification': 'incompatible'})
        results = self.run_extra(*candidates)
        for position, index in [('0', catalog['items'].index(model) + 1), ('-', len(catalog['items']))]:
            with self.subTest(position=position):
                result = results[f'duplicate-{position}']
                self.assertEqual(result['producer_only'], 'compatible')
                self.assertEqual(result['classification'], 'incompatible')
                failures = {(f['check'], f['kind'], f['instance_path']) for c in failing(result) for f in c['failures']}
                self.assertIn(('catalog-refs', 'catalog', f'/items/{index}/id'), failures)
                self.assertIn(('billing-coverage', 'build',
                               f'/selections/{self.selection_index(model["id"])}/catalog_item_id'), failures)

    def test_another_version_and_a_third_copy_do_not_resolve_a_duplicate(self):
        catalog = self.doc('rec.catalog')
        model = self.item(catalog, 'cat.model.fixture')
        index = len(catalog['items'])
        catalog['items'].extend([dict(model, version='another-version'), dict(model)])
        self.assertEqual(self.found(self.bundle(catalog=catalog)), [
            ('catalog-refs', 'catalog', f'/items/{index}/id'),
            ('billing-coverage', 'build', f'/selections/{self.selection_index(model["id"])}/catalog_item_id')])

    def test_corpus_candidates_name_the_failing_catalog_check(self):
        self.assertEqual(self.results['catalog-item-added']['classification'], 'compatible')
        for cid, check in (('catalog-item-version-bumped-in-place', 'catalog-refs'),
                           ('catalog-included-item-becomes-metered', 'billing-coverage'),
                           ('catalog-selected-item-billing-unknown', 'billing-coverage')):
            with self.subTest(candidate=cid):
                result = self.results[cid]
                self.assertEqual(result['classification'], 'incompatible')
                self.assertEqual(result['producer_only'], 'compatible')
                self.assertEqual(result['affected_consumers'], ['research-reference-reconciliation'])
                checks = {f['check'] for c in failing(result) for f in c['failures']}
                self.assertEqual(checks, {check})

    def test_loosened_types_do_not_crash_the_catalog_checks(self):
        shapes = [
            {'catalog': dict(self.doc('rec.catalog'), items=None)},
            {'catalog': dict(self.doc('rec.catalog'), items=[None, 'x', {'id': ['a']}])},
            {'build': dict(self.doc('rec.build'), selections={'a': 1})},
            {'build': dict(self.doc('rec.build'), selections=[None, {'catalog_item_id': {'a': 1}, 'enabled': True}])},
            {'build': dict(self.doc('rec.build'), locks=None)},
            {'cost-estimate': dict(self.doc('rec.cost-estimate'), line_items=None)},
            {'cost-estimate': dict(self.doc('rec.cost-estimate'), line_items=[{'selection_id': ['sel_storage']}])},
            {'build': dict(self.doc('rec.build'), selections=[
                dict(s, id={'a': 1}) for s in self.doc('rec.build')['selections']])},
            {'catalog': 'not an object'},
        ]
        for docs in shapes:
            with self.subTest(docs=sorted(docs)):
                bundle = self.bundle(**docs)
                for check in ('catalog-refs', 'billing-coverage'):
                    self.assertIsInstance(cc.DOMAIN_CHECKS[check](bundle), list)
                cc.catalog_gap(bundle)


class DeploymentEvidenceTest(unittest.TestCase):
    """The deployment manifest, its quality run and the evidence IDs it cites (Part of #589)."""

    @classmethod
    def setUpClass(cls):
        cls.report = cc.run(CORPUS, BASELINE)
        cls.results = by_id(cls.report)
        cls.corpus = json.loads(CORPUS.read_text())
        cls.records = cc.resolve_records(cls.corpus, BASELINE)

    def doc(self, rid):
        return json.loads(json.dumps(self.records[rid]['doc']))

    def bundle(self, **docs):
        bundle = json.loads(json.dumps(cc.bundle_with(self.corpus, self.records, {})))
        bundle.update({kind.replace('_', '-'): doc for kind, doc in docs.items()})
        return bundle

    def found(self, bundle):
        return [(kind, pointer) for kind, pointer, _ in cc.check_manifest_evidence(bundle)]

    def test_manifest_and_quality_run_are_pinned_records_in_the_default_bundle(self):
        bundle = self.corpus['bundles'][self.corpus['default_bundle']]
        self.assertEqual(bundle['deployment-manifest'], 'rec.deployment-manifest')
        self.assertEqual(bundle['quality-evaluation-run'], 'rec.quality-evaluation-run')
        manifest = json.loads((BASELINE / 'IMPORT_MANIFEST.json').read_text())
        pinned = {f['path']: f['sha256'] for f in manifest['files']}
        for rid in ('rec.deployment-manifest', 'rec.quality-evaluation-run'):
            entry = next(r for r in self.corpus['records'] if r['id'] == rid)
            self.assertEqual(pinned[entry['source']], entry['sha256'])
        reconciliation = next(c for c in self.corpus['consumers'] if c['id'] == 'research-reference-reconciliation')
        self.assertEqual(reconciliation['domain_checks'][-1], 'manifest-evidence')
        self.assertIn('manifest-evidence', cc.DOMAIN_GAPS)

    def test_every_baseline_manifest_and_quality_run_passes(self):
        for manifest in ('rec.deployment-manifest', 'rec.deployment-manifest.rejected'):
            for run in ('rec.quality-evaluation-run', 'rec.quality-evaluation-run.failed'):
                bundle = self.bundle(deployment_manifest=self.doc(manifest), quality_evaluation_run=self.doc(run))
                with self.subTest(manifest=manifest, run=run):
                    self.assertEqual(self.found(bundle), [])
                    self.assertIsNone(cc.manifest_gap(bundle))

    def test_the_corpus_candidates_classify_as_expected(self):
        for cid, want in (('manifest-approval-recorded', 'compatible'),
                          ('quality-run-locked-to-other-revision', 'incompatible'),
                          ('manifest-target-not-deployment-target', 'incompatible'),
                          ('deployment-reference-made-required', 'incompatible')):
            with self.subTest(candidate=cid):
                self.assertEqual(self.results[cid]['classification'], want)
        self.assertEqual(self.results['quality-run-locked-to-other-revision']['producer_only'], 'compatible')
        self.assertEqual(self.results['manifest-target-not-deployment-target']['affected_consumers'],
                         ['research-reference-reconciliation'])

    def test_manifest_is_locked_to_the_bundled_build(self):
        manifest = self.doc('rec.deployment-manifest')
        manifest['build_id'] = 'build.fixture.2'
        bundle = self.bundle(deployment_manifest=manifest)
        self.assertEqual(self.found(bundle), [('deployment-manifest', '/build_id')])
        # A manifest of another build is a failure, not a coverage gap.
        self.assertIsNone(cc.manifest_gap(bundle))
        manifest = self.doc('rec.deployment-manifest')
        manifest['build_revision'] = 2
        self.assertEqual(self.found(self.bundle(deployment_manifest=manifest)), [('deployment-manifest', '/build_revision')])

    def test_cited_evidence_applies_to_the_manifest_build_revision(self):
        for kind, rid in (('quality-evaluation-run', 'rec.quality-evaluation-run'),
                          ('resource-estimate', 'rec.resource-estimate')):
            record = self.doc(rid)
            record['build_revision'] = 2
            bundle = self.bundle()
            bundle[kind] = record
            with self.subTest(kind=kind):
                self.assertIn((kind, '/build_revision'), self.found(bundle))
        # The cost estimate's lock is reported once, by pricebook-locks on the same consumer.
        estimate = self.doc('rec.cost-estimate')
        estimate['build_revision'] = 2
        bundle = self.bundle(cost_estimate=estimate)
        self.assertEqual(self.found(bundle), [])
        reconciliation = next(c for c in self.corpus['consumers'] if c['id'] == 'research-reference-reconciliation')
        failures = cc.run_domain(reconciliation['domain_checks'], bundle, {})
        self.assertEqual([(f['check'], f['kind'], f['instance_path']) for f in failures],
                         [('pricebook-locks', 'cost-estimate', '/build_revision')])

    def test_selections_are_of_the_named_kind_in_the_locked_build(self):
        manifest = self.doc('rec.deployment-manifest')
        manifest['deployment_target_selection_id'] = 'sel_missing'
        self.assertEqual(self.found(self.bundle(deployment_manifest=manifest)),
                         [('deployment-manifest', '/deployment_target_selection_id')])
        run = self.doc('rec.quality-evaluation-run')
        run['evaluation_suite_selection_id'] = 'sel_deployment_target'
        self.assertEqual(self.found(self.bundle(quality_evaluation_run=run)),
                         [('quality-evaluation-run', '/evaluation_suite_selection_id')])

    def test_evidence_cited_by_another_id_is_unverified(self):
        # The bundle holds one quality run, so a manifest that cites another cannot be checked
        # against it: the evidence check compares nothing for it and the candidate is unverified.
        corpus = json.loads(CORPUS.read_text())
        manifest_out = {'id': 'out.deployment-manifest', 'kind': 'deployment-manifest',
                        'schema': 'deployment-manifest.schema.json', 'base': 'rec.deployment-manifest',
                        'patches': [{'op': 'replace', 'path': '/quality_run_id', 'value': 'quality.fixture.2'}]}
        corpus['candidates'] = [{'id': 'manifest-cites-other-quality-run', 'version': 'x',
                                 'expected_classification': 'unverified', 'outputs': [manifest_out]}]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'corpus.json'
            path.write_text(json.dumps(corpus))
            report = cc.run(path, BASELINE)
        result = report['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertEqual(result['setup']['code'], 'uncovered-change')
        self.assertIn("the manifest cites quality run 'quality.fixture.2'", result['setup']['detail'])
        self.assertEqual(cc.exit_status(report), 2)

    def run_candidate(self, candidate):
        corpus = json.loads(CORPUS.read_text())
        corpus['candidates'] = [candidate]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'corpus.json'
            path.write_text(json.dumps(corpus))
            return cc.run(path, BASELINE)

    def test_report_is_a_pinned_record_in_the_default_bundle(self):
        bundle = self.corpus['bundles'][self.corpus['default_bundle']]
        self.assertEqual(bundle['evaluation-report'], 'rec.evaluation-report')
        manifest = json.loads((BASELINE / 'IMPORT_MANIFEST.json').read_text())
        pinned = {f['path']: f['sha256'] for f in manifest['files']}
        entry = next(r for r in self.corpus['records'] if r['id'] == 'rec.evaluation-report')
        self.assertEqual(pinned[entry['source']], entry['sha256'])
        self.assertEqual(self.doc('rec.deployment-manifest')['compatibility_report_id'], self.doc('rec.evaluation-report')['id'])

    def test_every_baseline_report_passes(self):
        for rid in ('rec.evaluation-report', 'rec.evaluation-report.invalid'):
            bundle = self.bundle(evaluation_report=self.doc(rid))
            with self.subTest(report=rid):
                self.assertEqual(self.found(bundle), [])
                self.assertIsNone(cc.manifest_gap(bundle))
        invalid = self.doc('rec.evaluation-report.invalid')
        self.assertEqual((invalid['result'], invalid['deployment_readiness']), ('invalid', 'blocked'))

    def test_the_report_candidates_classify_as_expected(self):
        for cid, want, pointer in (('compatibility-report-evidence-recorded', 'compatible', None),
                                   ('compatibility-report-pinned-to-other-ruleset', 'incompatible', '/ruleset_version'),
                                   ('compatibility-report-summary-miscounted', 'incompatible', '/summary/passed'),
                                   ('compatibility-report-names-unknown-selection', 'incompatible', '/findings/0/selection_ids/4')):
            result = self.results[cid]
            with self.subTest(candidate=cid):
                self.assertEqual(result['classification'], want)
                if pointer:
                    self.assertEqual(result['producer_only'], 'compatible')
                    self.assertEqual(result['affected_consumers'], ['research-reference-reconciliation'])
                    failures = [f for c in result['cells'] for f in c['failures']]
                    self.assertEqual({(f['check'], f['kind']) for f in failures}, {('manifest-evidence', 'evaluation-report')})
                    self.assertEqual(failures[0]['instance_path'], pointer)

    def test_report_agrees_with_the_build_it_was_evaluated_for(self):
        for member, value in (('catalog_snapshot_id', 'catalog.fixture.2'), ('ruleset_id', 'rules.fixture.2'),
                              ('ruleset_version', '1.1.0'), ('dependency_graph_id', 'dependencies.core.2'),
                              ('dependency_graph_revision', 2)):
            report = self.doc('rec.evaluation-report')
            report[member] = value
            with self.subTest(member=member):
                self.assertEqual(self.found(self.bundle(evaluation_report=report)), [('evaluation-report', f'/{member}')])
        report = self.doc('rec.evaluation-report')
        report['build_revision'] = 2
        self.assertEqual(self.found(self.bundle(evaluation_report=report)), [('evaluation-report', '/build_revision')])
        report = self.doc('rec.evaluation-report')
        report['findings'][2]['selection_ids'] = ['sel_retired_cache']
        self.assertEqual(self.found(self.bundle(evaluation_report=report)),
                         [('evaluation-report', '/findings/2/selection_ids/0')])

    def test_summary_and_result_follow_the_findings(self):
        report = self.doc('rec.evaluation-report')
        report['summary']['skipped'] = 5
        self.assertEqual(self.found(self.bundle(evaluation_report=report)), [('evaluation-report', '/summary/skipped')])
        # A failed error finding makes the report invalid; the reference result is not valid.
        report = self.doc('rec.evaluation-report')
        report['findings'][1]['outcome'] = 'fail'
        report['summary'].update(passed=40, failed=1)
        self.assertEqual(self.found(self.bundle(evaluation_report=report)), [('evaluation-report', '/result')])
        report['result'] = 'invalid'
        self.assertEqual(self.found(self.bundle(evaluation_report=report)), [])
        # A failed warning does not; an unknown finding makes the report indeterminate.
        report = self.doc('rec.evaluation-report')
        report['findings'][2].update(severity='warning', outcome='fail')
        report['summary'].update(passed=40, failed=1)
        self.assertEqual(self.found(self.bundle(evaluation_report=report)), [])
        report['findings'][0]['outcome'] = 'unknown'
        report['summary'].update(passed=39, unknown=1)
        self.assertEqual(self.found(self.bundle(evaluation_report=report)), [('evaluation-report', '/result')])
        report['result'] = 'indeterminate'
        self.assertEqual(self.found(self.bundle(evaluation_report=report)), [])

    def test_a_build_locking_other_evidence_leaves_the_report_a_gap(self):
        # The bundled report was evaluated for the bundled catalog and graph, so a build that locks
        # others cannot be compared with it: that is a coverage gap, not a failed report.
        for member, value in (('catalog_snapshot_id', 'catalog.fixture.2'), ('dependency_graph_id', 'dependencies.core.2'),
                              ('dependency_graph_revision', 2)):
            build = self.doc('rec.build')
            build['locks'][member] = value
            bundle = self.bundle(build=build)
            with self.subTest(member=member):
                self.assertEqual(self.found(bundle), [])
                self.assertIn(f'the build locks {member} {value!r}', cc.manifest_gap(bundle))
        # A baseline build variant that locks another catalog still loads, as it does without reports.
        corpus = json.loads(CORPUS.read_text())
        corpus['records'].append({'id': 'rec.build.other-catalog', 'kind': 'build', 'schema': 'build.schema.json',
                                  'base': 'rec.build', 'provenance': 'synthetic; derived from rec.build',
                                  'owner': 'Research contract owner (proposed)', 'covers': ['another catalog lock'],
                                  'patches': [{'op': 'replace', 'path': '/locks/catalog_snapshot_id', 'value': 'catalog.fixture.2'}]})
        corpus['candidates'] = [next(c for c in corpus['candidates'] if c['id'] == 'unchanged-baseline')]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'corpus.json'
            path.write_text(json.dumps(corpus))
            report = cc.run(path, BASELINE)
        result = report['candidates'][0]
        self.assertNotIn('setup', result)
        self.assertEqual(result['classification'], 'compatible')

    def test_findings_name_only_enabled_selections(self):
        # The reference evaluator lists only active (enabled) selections in selection_ids.
        report = self.doc('rec.evaluation-report')
        build = self.doc('rec.build')
        named = report['findings'][0]['selection_ids'][0]
        next(sel for sel in build['selections'] if sel['id'] == named)['enabled'] = False
        expected = [('evaluation-report', f'/findings/{i}/selection_ids/{f["selection_ids"].index(named)}')
                    for i, f in enumerate(report['findings']) if named in f['selection_ids']]
        self.assertTrue(expected)
        self.assertEqual(self.found(self.bundle(build=build)), expected)

    def test_cited_evidence_the_bundle_does_not_hold_is_a_gap(self):
        # A manifest's cited evidence that the bundle holds no record of cannot be checked, so it
        # is a coverage gap, never a passing read.
        for member, kind, label in cc.MANIFEST_EVIDENCE:
            bundle = self.bundle()
            del bundle[kind]
            with self.subTest(kind=kind):
                self.assertEqual(cc.manifest_gap(bundle), f"the manifest cites {label} "
                                 f"{self.doc('rec.deployment-manifest')[member]!r} but the bundle holds no {label}")
        # Without one of those slots in the baseline bundle the unchanged baseline reads unverified,
        # not compatible, even when one of its outputs fills the slot: the stored records alone
        # were not checked (a baseline-bundle gap, independent of what the candidate emits).
        for member, kind, label in cc.MANIFEST_EVIDENCE:
            corpus = json.loads(CORPUS.read_text())
            del corpus['bundles'][corpus['default_bundle']][kind]
            corpus['candidates'] = [next(c for c in corpus['candidates'] if c['id'] == 'unchanged-baseline')]
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'corpus.json'
                path.write_text(json.dumps(corpus))
                result = cc.run(path, BASELINE)['candidates'][0]
            with self.subTest(baseline_without=kind):
                self.assertEqual(result['classification'], 'unverified')
                self.assertIn(f'research-reference-reconciliation: the manifest cites {label} '
                              f"{self.doc('rec.deployment-manifest')[member]!r} but the bundle holds no {label}, "
                              f'so manifest-evidence compared nothing ({cc.D1})', result['coverage_gaps'])

    def test_a_report_cited_by_another_id_is_a_gap(self):
        manifest = self.doc('rec.deployment-manifest')
        manifest['compatibility_report_id'] = 'evaluation.build.fixture.1.r2'
        bundle = self.bundle(deployment_manifest=manifest)
        self.assertEqual(self.found(bundle), [])
        self.assertEqual(cc.manifest_gap(bundle), "the manifest cites compatibility report "
                         "'evaluation.build.fixture.1.r2' but the bundle carries 'evaluation.build.fixture.1.r1'")
        # A report of another build revision is the lock failure alone, not also report findings.
        report = self.doc('rec.evaluation-report')
        report.update(build_revision=2, ruleset_version='1.1.0')
        self.assertEqual(self.found(self.bundle(evaluation_report=report)), [('evaluation-report', '/build_revision')])

    def test_a_migration_that_cites_missing_evidence_is_unverified(self):
        # A declared break whose migration moves stored manifests onto a quality run the bundle
        # does not hold: the migrated bundle's evidence check compares nothing for that run, so
        # the migration cannot be shown to work and the candidate is unverified.
        def candidate(extra_ops):
            return {
                'id': 'deployment-reference-required-with-migration', 'version': '2.0.0-candidate.manifest',
                'breaking': True, 'expected_classification': 'intentionally-breaking-with-migration',
                'schema_patches': [{'file': 'deployment-manifest.schema.json',
                                    'ops': [{'op': 'add', 'path': '/required/-', 'value': 'deployment_reference'}]}],
                'outputs': [{'id': 'out.deployment-manifest', 'kind': 'deployment-manifest',
                             'schema': 'deployment-manifest.schema.json', 'base': 'rec.deployment-manifest',
                             'patches': [{'op': 'add', 'path': '/deployment_reference', 'value': 'fixture-deployment-ref-1'}]}],
                'migration': {'description': 'Add a deployment reference to every stored manifest.',
                              'ops': {'deployment-manifest': [
                                  {'op': 'add', 'path': '/deployment_reference', 'value': 'fixture-deployment-ref-1'},
                                  *extra_ops]}},
            }
        report = self.run_candidate(candidate([]))
        result = report['candidates'][0]
        self.assertEqual(result['classification'], 'intentionally-breaking-with-migration')
        self.assertTrue(result['migration']['passed'])
        self.assertEqual(cc.exit_status(report), 0)
        report = self.run_candidate(candidate([{'op': 'replace', 'path': '/quality_run_id', 'value': 'quality.fixture.2'}]))
        result = report['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertEqual(result['setup']['code'], 'uncovered-change')
        self.assertIn("the manifest cites quality run 'quality.fixture.2'", result['setup']['detail'])
        self.assertIn(cc.D3_OLD, result['setup']['detail'])
        self.assertEqual(cc.exit_status(report), 2)
        # The migration itself is not shown to work: its migrated-records domain cell carries the
        # gap, so the evidence never reads migration.passed while evidence is missing.
        self.assertFalse(result['migration']['passed'])
        gapped = [c for c in result['migration']['cells'] if c.get('gaps')]
        self.assertEqual([(c['direction'], c['reader']) for c in gapped],
                         [(cc.D3_OLD, 'research-reference-reconciliation:domain')])
        self.assertIn("the manifest cites quality run 'quality.fixture.2'", gapped[0]['gaps'][0])
        # The same holds when the declared break's own output cites the missing run: D2 already
        # reports the gap, and the candidate-outputs migration cell carries it too.
        broken = candidate([])
        broken['outputs'][0]['patches'].append({'op': 'replace', 'path': '/quality_run_id', 'value': 'quality.fixture.2'})
        report = self.run_candidate(broken)
        result = report['candidates'][0]
        self.assertEqual(result['classification'], 'unverified')
        self.assertFalse(result['migration']['passed'])
        gapped = [c for c in result['migration']['cells'] if c.get('gaps')]
        self.assertEqual([(c['direction'], c['reader']) for c in gapped],
                         [(cc.D3_NEW, 'research-reference-reconciliation:domain')])
        self.assertEqual(result['setup']['detail'].count("the manifest cites quality run 'quality.fixture.2'"), 1)
        self.assertEqual(cc.exit_status(report), 2)

    def test_loosened_types_keep_the_verdict(self):
        for value in (['sel_deployment_target'], {'id': 'sel_deployment_target'}, None, 7):
            manifest = self.doc('rec.deployment-manifest')
            manifest['deployment_target_selection_id'] = value
            with self.subTest(target=value):
                self.assertEqual(self.found(self.bundle(deployment_manifest=manifest)),
                                 [('deployment-manifest', '/deployment_target_selection_id')])
        for value in (['quality.fixture.1'], {'id': 'quality.fixture.1'}, None):
            manifest = self.doc('rec.deployment-manifest')
            manifest['quality_run_id'] = value
            bundle = self.bundle(deployment_manifest=manifest)
            with self.subTest(quality_run_id=value):
                self.assertEqual(self.found(bundle), [])
                self.assertIn('the manifest cites quality run', cc.manifest_gap(bundle))
        run = self.doc('rec.quality-evaluation-run')
        run['evaluation_suite_selection_id'] = ['sel_evaluation_suite']
        self.assertEqual(self.found(self.bundle(quality_evaluation_run=run)),
                         [('quality-evaluation-run', '/evaluation_suite_selection_id')])
        build = self.doc('rec.build')
        old = build['selections'][0]['id']
        build['selections'][0]['id'] = ['unhashable']
        # The build no longer has that selection, so only the report findings that name it fail.
        report = self.doc('rec.evaluation-report')
        naming = [(i, f['selection_ids'].index(old)) for i, f in enumerate(report['findings']) if old in f['selection_ids']]
        self.assertTrue(naming)
        self.assertEqual(self.found(self.bundle(build=build)),
                         [('evaluation-report', f'/findings/{i}/selection_ids/{j}') for i, j in naming])
        report['findings'][0]['selection_ids'] = [['unhashable'], None]
        report['summary'] = 'loose'
        self.assertEqual(self.found(self.bundle(evaluation_report=report)),
                         [('evaluation-report', '/findings/0/selection_ids/0'), ('evaluation-report', '/findings/0/selection_ids/1')]
                         + [('evaluation-report', f'/summary/{m}') for m, _ in cc.REPORT_SUMMARY])


if __name__ == '__main__':
    unittest.main()
