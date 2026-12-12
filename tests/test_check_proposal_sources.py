"""Offline tests for scripts/check_proposal_sources.py. No network access."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import check_proposal_sources as cps  # noqa: E402


def write(root, name, payload):
    path = root / 'catalog/proposals' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding='utf-8')


class CheckProposalSources(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        write(self.root, 'a.json', {
            'id': 'cat.example.a', 'kind': 'model', 'provenance': [
                {'source_uri': 'https://example.com/a#:~:text=x', 'checked_at': '2026-10-16T00:00:00Z',
                 'verification_status': 'unverified'},
                {'source_uri': 'https://example.com/gone', 'checked_at': '2026-11-01T00:00:00Z',
                 'verification_status': 'unverified'}]})
        write(self.root, 'b.json', {
            'id': 'cat.example.b', 'kind': 'engine', 'provenance': [
                {'source_uri': 'https://example.com/a', 'checked_at': '2026-12-01',
                 'verification_status': 'unverified'},
                {'source_uri': 'not a url'}]})
        write(self.root, 'c.json', {'id': 'cat.example.c', 'kind': 'tool', 'provenance': []})
        (self.root / 'catalog/proposals/README.md').write_text('not json', encoding='utf-8')

    def fake(self, url):
        table = {'https://example.com/a': (200, 'https://example.com/a'),
                 'https://example.com/gone': (404, None)}
        status, final = table[url]
        return cps.Check(url, cps.classify(url, status, final), status, final)

    def test_collect_reads_only_http_provenance(self):
        records = cps.collect(self.root)
        self.assertEqual([r.record_id for r in records], ['cat.example.a', 'cat.example.b', 'cat.example.c'])
        self.assertEqual([len(r.sources) for r in records], [2, 1, 0])

    def test_offline_cli_includes_nested_catalog_proposals(self):
        write(self.root, 'hardware/gpu/nested.json', {
            'id': 'cat.example.nested', 'kind': 'gpu', 'provenance': [
                {'source_uri': 'https://example.com/nested',
                 'checked_at': '2026-10-16T00:00:00Z',
                 'verification_status': 'unverified'}]})
        output = self.root / 'worksheet.json'
        self.assertEqual(cps.main(['--root', str(self.root), '--offline',
                                   '--json', str(output)]), 0)
        records = json.loads(output.read_text(encoding='utf-8'))['records']
        nested = next((row for row in records if row['id'] == 'cat.example.nested'), None)
        self.assertIsNotNone(nested)
        self.assertEqual(nested['path'], 'catalog/proposals/hardware/gpu/nested.json')
        self.assertEqual(nested['sources'][0]['source_uri'], 'https://example.com/nested')
        self.assertEqual(nested['result'], 'not_checked')

    def test_fragments_share_one_request(self):
        checks = cps.check_all(cps.collect(self.root), self.fake)
        self.assertEqual(sorted(checks), ['https://example.com/a', 'https://example.com/gone'])

    def test_classify(self):
        u = 'https://example.com/x'
        self.assertEqual(cps.classify(u, 200, u + '/'), 'ok')
        self.assertEqual(cps.classify(u, 200, 'https://example.com/y'), 'redirected')
        self.assertEqual(cps.classify(u, 410, None), 'not_found')
        self.assertEqual(cps.classify(u, 403, None), 'blocked_by_site')
        self.assertEqual(cps.classify(u, 503, None), 'server_error')
        self.assertEqual(cps.classify(u, 400, None), 'client_error')
        self.assertEqual(cps.classify(u, None, None), 'unreachable')

    def test_record_takes_worst_source_result(self):
        records = cps.collect(self.root)
        checks = cps.check_all(records, self.fake)
        self.assertEqual([cps.record_result(r, checks) for r in records], ['not_found', 'ok', 'no_sources'])

    def test_offline_sends_no_requests(self):
        checks = cps.check_all(cps.collect(self.root), None)
        self.assertEqual({c.result for c in checks.values()}, {'not_checked'})

    def test_reports(self):
        records = cps.collect(self.root)
        checks = cps.check_all(records, self.fake)
        data = cps.to_json(records, checks, '2026-12-10T00:00:00Z')
        self.assertEqual(data['records'][0]['sources'][1]['result'], 'not_found')
        markdown = cps.to_markdown(records, checks, '2026-12-10T00:00:00Z', offline=False)
        self.assertIn('| `not_found` | 404 | https://example.com/gone |', markdown)
        self.assertIn('does not verify any claim', markdown)
        worksheet = markdown.split('## Review worksheet')[1]
        self.assertLess(worksheet.index('cat.example.a'), worksheet.index('cat.example.b'))
        self.assertIn('| `cat.example.a` | model | 2 | 2026-10-16 | `not_found` |', worksheet)

    def test_main_offline_against_repository(self):
        with tempfile.TemporaryDirectory() as out:
            path = Path(out) / 'report.md'
            self.assertEqual(cps.main(['--offline', '--markdown', str(path)]), 0)
            self.assertIn('offline mode', path.read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
