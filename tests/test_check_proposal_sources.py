"""Offline tests for scripts/check_proposal_sources.py. No network access."""
import http.client
import io
import json
from pathlib import Path
import re
import socket
import ssl
import sys
import tempfile
import threading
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

    def test_collect_accepts_schemes_in_any_case(self):
        write(self.root, 'd.json', {'id': 'cat.example.d', 'kind': 'tool', 'provenance': [
            {'source_uri': 'HTTPS://example.com/upper'}, {'source_uri': 'Http://example.com/mixed'}]})
        records = cps.collect(self.root)
        checks = cps.check_all(records)
        data = cps.to_json(records, checks, '2026-12-10T00:00:00Z')
        self.assertEqual([s['source_uri'] for s in data['records'][-1]['sources']],
                         ['HTTPS://example.com/upper', 'Http://example.com/mixed'])
        self.assertIn('| `cat.example.d` | tool | 2 |',
                      cps.to_markdown(records, checks, '2026-12-10T00:00:00Z', offline=True))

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
        self.assertEqual(cps.classify(u, 200, u), 'ok')
        self.assertEqual(cps.classify(u, 200, u + '/'), 'redirected')
        self.assertEqual(cps.classify(u + '/', 200, u), 'redirected')
        self.assertEqual(cps.classify('https://example.com', 200, 'https://example.com/'), 'ok')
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
        self.assertIn('| `not_found` | 404 | <https://example.com/gone> |', markdown)
        self.assertIn('does not verify any claim', markdown)
        worksheet = markdown.split('## Review worksheet')[1]
        self.assertLess(worksheet.index('cat.example.a'), worksheet.index('cat.example.b'))
        self.assertIn('| `cat.example.a` | model | 2 | 2026-10-16 | `not_found` |', worksheet)

    def test_report_shows_markup_from_a_site_as_text(self):
        image = '![x](https://site.example/pixel.png)'
        cited, moved = f'https://docs.python.org/<{image}', 'https://docs.python.org/moved'
        records = [cps.Record('cat.example.a', 'tool', 'a.json', [
            cps.Source('cat.example.a', 'tool', 'a.json', url, '', '') for url in (cited, moved)])]
        markdown = cps.to_markdown(records, {
            cited: cps.Check(cited, 'unreachable', error=f'BadStatusLine: {image}|`a`\r\r# Title\r\n'),
            moved: cps.Check(moved, 'redirected', 200, f'https://docs.python.org/a_b/<{image}|c'),
        }, '2026-12-10T00:00:00Z', offline=False)
        # Code spans and angle brackets are literal. A bare carriage return would end the table.
        self.assertNotIn('\r', markdown)
        self.assertIn('| `unreachable` |  | <https://docs.python.org/%3C![x](https://site.example/pixel.png)> | '
                      "`BadStatusLine: ![x](https://site.example/pixel.png)\\|'a'  # Title` | `cat.example.a` |",
                      markdown)
        self.assertIn('| `redirected` | 200 | <https://docs.python.org/moved> | '
                      '<https://docs.python.org/a_b/%3C![x](https://site.example/pixel.png)\\|c> | `cat.example.a` |',
                      markdown)

    def test_main_defaults_to_offline_against_repository(self):
        with tempfile.TemporaryDirectory() as out:
            default_path = Path(out) / 'default.md'
            explicit_path = Path(out) / 'offline.md'
            with mock.patch.object(cps, 'http_check', side_effect=AssertionError('unexpected live check')):
                self.assertEqual(cps.main(['--markdown', str(default_path)]), 0)
                self.assertEqual(cps.main(['--offline', '--markdown', str(explicit_path)]), 0)
            self.assertIn('offline mode', default_path.read_text(encoding='utf-8'))
            self.assertIn('offline mode', explicit_path.read_text(encoding='utf-8'))

    def test_main_live_opt_in_and_mutually_exclusive_flags(self):
        with self.assertRaises(SystemExit):
            cps.main(['--offline', '--live'])
        seen = []

        def fake_live(url):
            seen.append(url)
            return cps.Check(url, 'ok', 200, url)

        with tempfile.TemporaryDirectory() as out:
            out_md = Path(out) / 'live.md'
            with mock.patch.object(cps, 'http_check', side_effect=fake_live):
                self.assertEqual(cps.main(['--live', '--root', str(self.root), '--markdown', str(out_md)]), 0)
            self.assertNotIn('offline mode', out_md.read_text(encoding='utf-8'))
        self.assertEqual(seen, ['https://example.com/a', 'https://example.com/gone'])

    def test_http_check_ignores_proxy_environment(self):
        with mock.patch.dict('os.environ', {'HTTP_PROXY': 'http://127.0.0.1:9999', 'HTTPS_PROXY': 'http://127.0.0.1:9999'}), \
                mock.patch('socket.getaddrinfo', return_value=[
                    (socket.AF_INET, socket.SOCK_STREAM, 6, '', ('127.0.0.1', 443)),
                ]), \
                mock.patch('socket.socket', side_effect=AssertionError('unexpected socket connect')):
            check = cps.http_check('https://docs.python.org/3/')
        self.assertEqual(check.result, 'unreachable')
        self.assertIsNone(check.status)

    def test_http_check_refuses_disallowed_destinations_before_dns_or_socket(self):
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
        with mock.patch('socket.getaddrinfo', side_effect=AssertionError('unexpected DNS lookup')), \
                mock.patch('socket.socket', side_effect=AssertionError('unexpected socket open')):
            for url in disallowed:
                with self.subTest(url=url):
                    check = cps.http_check(url)
                    self.assertEqual(check.result, 'unreachable')
                    self.assertIsNone(check.status)

    def test_http_check_refuses_dns_resolved_non_public_ips_before_connect(self):
        bad_ips = (
            [('127.0.0.1', 443)],
            [('10.0.0.1', 443)],
            [('169.254.169.254', 443)],
            [('100.64.0.1', 443)],
            [('::1', 443)],
            [('::ffff:127.0.0.1', 443)],
            [('93.184.216.34', 443), ('127.0.0.1', 443)],
        )
        for resolved in bad_ips:
            with self.subTest(resolved=resolved):
                infos = [
                    (socket.AF_INET6 if ':' in ip else socket.AF_INET, socket.SOCK_STREAM, 6, '', (ip, port))
                    for ip, port in resolved
                ]
                with mock.patch('socket.getaddrinfo', return_value=infos), \
                        mock.patch('socket.socket', side_effect=AssertionError('unexpected socket connect')):
                    check = cps.http_check('https://docs.python.org/3/')
                self.assertEqual(check.result, 'unreachable')
                self.assertIsNone(check.status)

    @staticmethod
    def _mock_transport(routes, dns_map):
        connected = []
        sni_hosts = []
        requests_seen = []

        def fake_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
            if host not in dns_map:
                raise AssertionError(f'unexpected DNS lookup for {host}')
            ip = dns_map[host]
            af = socket.AF_INET6 if ':' in ip else socket.AF_INET
            return [(af, socket.SOCK_STREAM, 6, '', (ip, port))]

        class FakeSocket:
            def __init__(self, family, type, proto):
                self.family = family
                self.peer = None
                self.host = None
                self.scheme = 'http'

            def settimeout(self, timeout):
                pass

            def bind(self, addr):
                pass

            def connect(self, sockaddr):
                connected.append(sockaddr)
                self.peer = sockaddr

            def makefile(self, mode, *args, **kwargs):
                return io.BytesIO(b'')

            def sendall(self, data):
                first = data.decode('ascii', 'replace').split('\r\n', 1)[0]
                method, target, _ = first.split(' ', 2)
                host_line = next(
                    line.split(':', 1)[1].strip()
                    for line in data.decode('ascii', 'replace').split('\r\n')
                    if line.lower().startswith('host:')
                )
                self.host = host_line
                requests_seen.append((method, f'{self.scheme}://{host_line}{target}'))

            def close(self):
                pass

        class FakeRaw(io.BytesIO):
            def __init__(self, status, reason, headers_list):
                raw = f'HTTP/1.1 {status} {reason}\r\n'.encode('ascii')
                for k, v in headers_list:
                    raw += f'{k}: {v}\r\n'.encode('ascii')
                raw += b'Content-Length: 0\r\n\r\n'
                super().__init__(raw)

        def fake_socket(family, type, proto):
            return FakeSocket(family, type, proto)

        def fake_wrap_socket(self_ctx, sock, server_hostname=None, **kwargs):
            sni_hosts.append(server_hostname)
            sock.scheme = 'https'
            return sock

        def fake_getresponse(conn):
            method, full_url = requests_seen[-1]
            status, location = routes(method, full_url)
            headers = [('Location', location)] if location is not None else []
            reason = {200: 'OK', 301: 'Moved Permanently', 302: 'Found'}.get(status, 'Error')
            fake_sock = conn.sock
            fake_sock.makefile = lambda mode, *a, **kw: FakeRaw(status, reason, headers)
            resp = http.client.HTTPResponse(fake_sock, method=method, url=full_url)
            resp.begin()
            return resp

        return fake_getaddrinfo, fake_socket, fake_wrap_socket, fake_getresponse, connected, sni_hosts, requests_seen

    def test_http_check_connects_to_validated_ip_and_refuses_disallowed_redirects(self):
        for target, dns_map in (
            ('http://169.254.169.254/latest/meta-data/', {'github.com': '140.82.114.4'}),
            ('http://127.0.0.1:8080/internal', {'github.com': '140.82.114.4'}),
            ('//localhost/admin', {'github.com': '140.82.114.4'}),
            ('file:///etc/passwd', {'github.com': '140.82.114.4'}),
            ('https://rebound.example.net/secret', {
                'github.com': '140.82.114.4',
                'rebound.example.net': '10.0.0.8',
            }),
        ):
            with self.subTest(target=target):
                getaddr, sock_fn, wrap_fn, getresp, connected, sni_hosts, reqs = self._mock_transport(
                    lambda m, u, t=target: (302, t) if u == 'https://github.com/Pick-Your-AI/start' else (200, None),
                    dns_map,
                )
                with mock.patch('socket.getaddrinfo', side_effect=getaddr), \
                        mock.patch('socket.socket', side_effect=sock_fn), \
                        mock.patch.object(ssl.SSLContext, 'wrap_socket', wrap_fn), \
                        mock.patch.object(http.client.HTTPConnection, 'getresponse', getresp):
                    check = cps.http_check('https://github.com/Pick-Your-AI/start')
                self.assertEqual(check.result, 'unreachable')
                self.assertIsNone(check.status)
                self.assertEqual(connected, [('140.82.114.4', 443)])
                self.assertEqual(sni_hosts, ['github.com'])
                self.assertEqual(reqs, [('HEAD', 'https://github.com/Pick-Your-AI/start')])

    def test_http_check_follows_public_redirect_via_validated_ips(self):
        dns_map = {'github.com': '140.82.114.4', 'docs.python.org': '151.101.1.223'}
        getaddr, sock_fn, wrap_fn, getresp, connected, sni_hosts, reqs = self._mock_transport(
            lambda m, u: (301, 'https://docs.python.org/3/') if u == 'https://github.com/Pick-Your-AI/old' else (200, None),
            dns_map,
        )
        with mock.patch('socket.getaddrinfo', side_effect=getaddr), \
                mock.patch('socket.socket', side_effect=sock_fn), \
                mock.patch.object(ssl.SSLContext, 'wrap_socket', wrap_fn), \
                mock.patch.object(http.client.HTTPConnection, 'getresponse', getresp):
            check = cps.http_check('https://github.com/Pick-Your-AI/old')
        self.assertEqual(check.result, 'redirected')
        self.assertEqual(check.status, 200)
        self.assertEqual(check.final_url, 'https://docs.python.org/3/')
        self.assertEqual(connected, [('140.82.114.4', 443), ('151.101.1.223', 443)])
        self.assertEqual(sni_hosts, ['github.com', 'docs.python.org'])
        self.assertEqual(len(reqs), 2)
        self.assertEqual(reqs[0], ('HEAD', 'https://github.com/Pick-Your-AI/old'))
        self.assertEqual(reqs[1], ('HEAD', 'https://docs.python.org/3/'))

    def test_http_check_uses_one_ascii_host_for_dns_tls_and_http_on_every_hop(self):
        # The fake DNS knows only these names. IDNA 2003, which Python uses for TLS, would ask for fass.de.
        dns_map = {'xn--fa-hia.de': '140.82.114.4', 'xn--bcher-kva.de': '151.101.1.223'}
        getaddr, sock_fn, wrap_fn, getresp, connected, sni_hosts, reqs = self._mock_transport(
            lambda m, u: (301, 'https://XN--BCHER-KVA.de./neu') if u == 'https://xn--fa-hia.de/stra%C3%9Fe' else (200, None),
            dns_map,
        )
        with mock.patch('socket.getaddrinfo', side_effect=getaddr), \
                mock.patch('socket.socket', side_effect=sock_fn), \
                mock.patch.object(ssl.SSLContext, 'wrap_socket', wrap_fn), \
                mock.patch.object(http.client.HTTPConnection, 'getresponse', getresp):
            moved = cps.http_check('https://faß.de/straße')
            stayed = cps.http_check('https://bücher.de:8443/')
        self.assertEqual((moved.url, moved.result, moved.final_url),
                         ('https://faß.de/straße', 'redirected', 'https://xn--bcher-kva.de/neu'))
        self.assertEqual((stayed.url, stayed.result), ('https://bücher.de:8443/', 'ok'))
        self.assertEqual(connected, [('140.82.114.4', 443), ('151.101.1.223', 443), ('151.101.1.223', 8443)])
        self.assertEqual(sni_hosts, ['xn--fa-hia.de', 'xn--bcher-kva.de', 'xn--bcher-kva.de'])
        self.assertEqual(reqs, [('HEAD', 'https://xn--fa-hia.de/stra%C3%9Fe'),
                                ('HEAD', 'https://xn--bcher-kva.de/neu'),
                                ('HEAD', 'https://xn--bcher-kva.de:8443/')])

    def test_live_run_gives_every_url_one_deadline(self):
        """Each site hangs in a different phase, and the run still writes both reports."""
        time_over = threading.Event()  # ends every wait below, which takes 5 seconds at most
        ok, refused = b'HTTP/1.1 200 OK\r\n', b'HTTP/1.1 405 No\r\n\r\n'
        moved = b'HTTP/1.1 302 Found\r\nLocation: http://%s.python.org/\r\n\r\n'
        # What a site answers at once, and what it adds when the time is over.
        answers = {('HEAD', 'headers'): (ok, b''), ('HEAD', 'redirect'): (moved % b'headers', b''),
                   ('HEAD', 'retry'): (refused, b''), ('GET', 'retry'): (ok, b''),
                   ('HEAD', 'late-retry'): (b'', refused), ('HEAD', 'late-redirect'): (b'', moved % b'new')}
        sites = ['dns', 'connect', 'headers', 'redirect', 'retry', 'late-retry', 'late-redirect']
        sent = []

        def hang():
            time_over.wait(5)
            raise OSError('too late')

        def fake_getaddrinfo(host, port, *args):
            if host == 'dns.python.org':
                hang()
            ip = '151.101.1.1' if host == 'connect.python.org' else '151.101.1.223'
            return [(socket.AF_INET, socket.SOCK_STREAM, 6, '', (ip, port))]

        def lines(at_once, late):
            yield from at_once.splitlines(keepends=True)
            time_over.wait(5)
            yield from late.splitlines(keepends=True)
            yield b''

        def fake_socket(*args):
            sock = mock.Mock()

            def sendall(data):
                request = re.match(r'(\w+) .*\r\nHost: ([\w-]+)', data.decode('ascii'), re.S).groups()
                sent.append(request)
                sock.makefile.return_value.readline.side_effect = lines(*answers[request])

            sock.connect.side_effect = lambda sockaddr: hang() if sockaddr[0] == '151.101.1.1' else None
            sock.sendall.side_effect = sendall
            return sock

        root = self.root / 'slow'
        write(root, 'slow.json', {'id': 'cat.example.slow', 'kind': 'tool', 'provenance': [
            {'source_uri': f'http://{site}.python.org/'} for site in sites]})
        before = threading.enumerate()
        with mock.patch.object(cps, 'URL_DEADLINE', 0.5), \
                mock.patch('socket.getaddrinfo', side_effect=fake_getaddrinfo), \
                mock.patch('socket.socket', side_effect=fake_socket):
            try:
                code = cps.main(['--live', '--workers', str(len(sites)), '--root', str(root),
                                 '--json', str(root / 'out.json'), '--markdown', str(root / 'out.md')])
            finally:
                left_behind = [thread for thread in threading.enumerate() if thread not in before]
                time_over.set()
                for thread in left_behind:
                    thread.join(5)
        self.assertEqual(code, 0)
        sources = json.loads((root / 'out.json').read_text(encoding='utf-8'))['records'][0]['sources']
        self.assertEqual([(s['source_uri'], s['result'], str(s['error'])[:12]) for s in sources],
                         [(f'http://{site}.python.org/', 'unreachable', 'TimeoutError') for site in sites])
        self.assertIn('| `cat.example.slow` | tool | 7 |  | `unreachable` |', (root / 'out.md').read_text(encoding='utf-8'))
        # What is left behind cannot keep the program alive, and an answer that comes too late starts nothing new.
        self.assertTrue(all(thread.daemon for thread in left_behind))
        self.assertNotIn(('GET', 'late-retry'), sent)
        self.assertNotIn(('HEAD', 'new'), sent)

    def test_http_check_does_not_hide_unexpected_errors(self):
        # The requests run in a thread. The tests that forbid a lookup or a connection need its errors.
        with mock.patch('socket.getaddrinfo', side_effect=AssertionError('unexpected DNS lookup')), \
                self.assertRaisesRegex(AssertionError, 'unexpected DNS lookup'):
            cps.http_check('https://docs.python.org/3/')

    def test_http_check_returns_unreachable_on_malformed_http_response(self):
        def fake_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
            return [(socket.AF_INET, socket.SOCK_STREAM, 6, '', ('140.82.114.4', port))]

        class MalformedSocket:
            def settimeout(self, timeout):
                pass
            def bind(self, addr):
                pass
            def connect(self, sockaddr):
                pass
            def sendall(self, data):
                pass
            def makefile(self, mode, *args, **kwargs):
                return io.BytesIO(b'garbage not http\r\n')
            def close(self):
                pass

        with mock.patch('socket.getaddrinfo', side_effect=fake_getaddrinfo), \
                mock.patch('socket.socket', return_value=MalformedSocket()), \
                mock.patch.object(ssl.SSLContext, 'wrap_socket', lambda ctx, sock, **kw: sock):
            check = cps.http_check('https://github.com/Pick-Your-AI/bad')
        self.assertEqual(check.result, 'unreachable')
        self.assertIsNone(check.status)
        self.assertIn('BadStatusLine', check.error or '')

    def test_http_check_preserves_head_method_and_closes_redirect_body(self):
        dns_map = {'github.com': '140.82.114.4', 'docs.python.org': '151.101.1.223'}
        getaddr, sock_fn, wrap_fn, getresp, _conn, _sni, reqs = self._mock_transport(
            lambda m, u: (302, 'https://docs.python.org/3/') if u == 'https://github.com/Pick-Your-AI/old' else (200, None),
            dns_map,
        )
        closed_fps = []
        orig_redirect = cps._PublicRedirectHandler.redirect_request

        def tracking_redirect(self_h, req, fp, code, msg, headers, newurl):
            res = orig_redirect(self_h, req, fp, code, msg, headers, newurl)
            if fp is not None:
                closed_fps.append(fp.closed)
            return res

        with mock.patch('socket.getaddrinfo', side_effect=getaddr), \
                mock.patch('socket.socket', side_effect=sock_fn), \
                mock.patch.object(ssl.SSLContext, 'wrap_socket', wrap_fn), \
                mock.patch.object(http.client.HTTPConnection, 'getresponse', getresp), \
                mock.patch.object(cps._PublicRedirectHandler, 'redirect_request', tracking_redirect):
            check = cps.http_check('https://github.com/Pick-Your-AI/old')
        self.assertEqual(check.result, 'redirected')
        self.assertEqual(reqs[1], ('HEAD', 'https://docs.python.org/3/'))
        self.assertEqual(closed_fps, [True])

    def test_markdown_does_not_reference_private_internal_discussion(self):
        records = cps.collect(self.root)
        checks = cps.check_all(records, None)
        markdown = cps.to_markdown(records, checks, '2026-12-10T00:00:00Z', offline=True)
        self.assertNotIn('internal-discussion', markdown)


if __name__ == '__main__':
    unittest.main()
