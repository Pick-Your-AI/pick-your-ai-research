"""Offline tests for scripts/check_proposal_sources.py. No network access."""
import http.client
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock
import urllib.request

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

    def test_http_check_refuses_disallowed_destinations_before_request(self):
        seen = []

        class StubHandler(urllib.request.HTTPSHandler, urllib.request.HTTPHandler):
            def http_open(self, req):
                seen.append(req.full_url)
                raise AssertionError(f'unexpected HTTP open: {req.full_url}')

            def https_open(self, req):
                seen.append(req.full_url)
                raise AssertionError(f'unexpected HTTPS open: {req.full_url}')

        disallowed = (
            'http://127.0.0.1/admin',
            'http://169.254.169.254/latest/meta-data/',
            'http://[::1]/',
            'http://[::ffff:127.0.0.1]/',
            'http://localhost:8080/health',
            'http://10.0.0.1/',
            'https://service.internal/metrics',
            'https://metadata/computeMetadata',
            'https://0x7f000001/',
            'https://user:secret@github.com/org/repo',
            'https://example.com/fixture',
            'file:///etc/passwd',
            'ftp://mirror.debian.org/pub',
        )
        with mock.patch('urllib.request.HTTPHandler', StubHandler), \
                mock.patch('urllib.request.HTTPSHandler', StubHandler):
            for url in disallowed:
                with self.subTest(url=url):
                    check = cps.http_check(url)
                    self.assertEqual(check.result, 'unreachable')
                    self.assertIsNone(check.status)
        self.assertEqual(seen, [])

    def test_http_check_refuses_redirect_to_disallowed_destination(self):
        seen = []

        def make_response(status, location=None, url='https://github.com/Pick-Your-AI/start'):
            headers = http.client.HTTPMessage()
            if location is not None:
                headers['Location'] = location

            class Resp:
                def __init__(self):
                    self.status = status
                    self.code = status
                    self.reason = 'Found' if status in (301, 302) else 'OK'
                    self.msg = self.reason
                    self.headers = headers
                    self._body = io.BytesIO(b'')

                def info(self):
                    return self.headers

                def geturl(self):
                    return url

                def read(self, n=-1):
                    return self._body.read(n)

                def close(self):
                    pass

                def __enter__(self):
                    return self

                def __exit__(self, *args):
                    return False

            return Resp()

        def build_stub_opener(redirect_target):
            class FakeHTTPSHandler(urllib.request.HTTPSHandler):
                def https_open(self, req):
                    seen.append(req.full_url)
                    if req.full_url == 'https://github.com/Pick-Your-AI/start':
                        return make_response(302, redirect_target, req.full_url)
                    raise AssertionError(f'followed disallowed target: {req.full_url}')

            class FakeHTTPHandler(urllib.request.HTTPHandler):
                def http_open(self, req):
                    seen.append(req.full_url)
                    raise AssertionError(f'followed disallowed target: {req.full_url}')

            return FakeHTTPHandler, FakeHTTPSHandler

        for target in (
            'http://169.254.169.254/latest/meta-data/',
            'http://127.0.0.1:8080/internal',
            '//localhost/admin',
            'file:///etc/passwd',
        ):
            with self.subTest(target=target):
                seen.clear()
                http_cls, https_cls = build_stub_opener(target)
                with mock.patch('urllib.request.HTTPHandler', http_cls), \
                        mock.patch('urllib.request.HTTPSHandler', https_cls):
                    check = cps.http_check('https://github.com/Pick-Your-AI/start')
                self.assertEqual(check.result, 'unreachable')
                self.assertIsNone(check.status)
                self.assertEqual(seen, ['https://github.com/Pick-Your-AI/start'])

    def test_http_check_follows_public_redirect(self):
        def make_response(status, url, location=None):
            headers = http.client.HTTPMessage()
            if location is not None:
                headers['Location'] = location

            class Resp:
                def __init__(self):
                    self.status = status
                    self.code = status
                    self.reason = 'Moved' if status == 301 else 'OK'
                    self.msg = self.reason
                    self.headers = headers
                    self._body = io.BytesIO(b'')

                def info(self):
                    return self.headers

                def geturl(self):
                    return url

                def read(self, n=-1):
                    return self._body.read(n)

                def close(self):
                    pass

                def __enter__(self):
                    return self

                def __exit__(self, *args):
                    return False

            return Resp()

        seen = []

        class PublicHTTPSHandler(urllib.request.HTTPSHandler):
            def https_open(self, req):
                seen.append((req.get_method(), req.full_url))
                if req.full_url == 'https://github.com/Pick-Your-AI/old':
                    return make_response(301, req.full_url, 'https://docs.python.org/3/')
                if req.full_url == 'https://docs.python.org/3/':
                    return make_response(200, req.full_url)
                raise AssertionError(f'unexpected URL: {req.full_url}')

        with mock.patch('urllib.request.HTTPSHandler', PublicHTTPSHandler):
            check = cps.http_check('https://github.com/Pick-Your-AI/old')
        self.assertEqual(check.result, 'redirected')
        self.assertEqual(check.status, 200)
        self.assertEqual(check.final_url, 'https://docs.python.org/3/')
        self.assertEqual(seen, [
            ('HEAD', 'https://github.com/Pick-Your-AI/old'),
            ('GET', 'https://docs.python.org/3/'),
        ])


if __name__ == '__main__':
    unittest.main()
