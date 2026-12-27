#!/usr/bin/env python3
"""Check the source links of every catalog proposal and write a review worksheet.

This is an aid for the second-person review of catalog/proposals/ (#41).
It does not verify any claim. It only tells a reviewer which cited pages still answer,
which moved, and which need a manual look, so the review can start with the problems.

Usage:
    python scripts/check_proposal_sources.py [--offline] --markdown OUT.md
    python scripts/check_proposal_sources.py --live --json OUT.json --markdown OUT.md

Default mode is --offline (no network requests). Pass --live to send HEAD/GET
requests to validated public HTTP(S) destinations (GET when HEAD is refused),
enforcing the public-only egress boundary on every connection and redirect hop.
A URL without a complete answer after 60 seconds is reported as unreachable.
The script always exits 0 when it could read the proposals: network results
change from run to run, so it is not a gate.
"""
from __future__ import annotations

import argparse
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timezone
import http.client
from ipaddress import ip_address
import json
from pathlib import Path
import re
import socket
import string
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

try:
    import idna as _idna
except ImportError:
    _idna = None

ROOT = Path(__file__).resolve().parents[1]
PROPOSALS = Path('catalog/proposals')
USER_AGENT = ('pick-your-ai-research-source-check/1 '
              '(+https://github.com/Pick-Your-AI/pick-your-ai-research)')
# Seconds for one URL in total: DNS, connection, headers, redirects and the GET retry.
URL_DEADLINE = 60.0

# Order is severity, lowest first. The worst result of a record's sources is its result.
RESULTS = ('ok', 'not_checked', 'redirected', 'blocked_by_site', 'unreachable',
           'server_error', 'client_error', 'not_found')
RESULT_HELP = {
    'ok': 'Answered 2xx at the cited URL.',
    'not_checked': 'Not requested (offline run).',
    'redirected': 'Answered 2xx at a different URL. Check that the claim is still on the new page.',
    'blocked_by_site': 'The site refused an automated request (401, 403 or 429). Open it in a browser.',
    'unreachable': 'No HTTP answer (DNS, TLS, timeout or a network policy on the runner). Open it in a browser.',
    'server_error': 'Answered 5xx. Retry later before treating the source as lost.',
    'client_error': 'Answered another 4xx. Open it in a browser.',
    'not_found': 'Answered 404 or 410. The cited page is probably gone.',
}


@dataclass
class Source:
    record_id: str
    kind: str
    path: str
    source_uri: str
    checked_at: str
    verification_status: str


@dataclass
class Check:
    url: str
    result: str = 'not_checked'
    status: int | None = None
    final_url: str | None = None
    error: str | None = None


@dataclass
class Record:
    record_id: str
    kind: str
    path: str
    sources: list[Source] = field(default_factory=list)


def fetch_url(uri: str) -> str:
    """Return the part of a source URI that a server sees (no fragment or text directive)."""
    return uri.split('#', 1)[0]


def collect(root: Path = ROOT) -> list[Record]:
    records = []
    for path in sorted((root / PROPOSALS).rglob('*.json')):
        payload = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(payload, dict) or 'id' not in payload:
            continue
        record = Record(payload['id'], payload.get('kind', ''), path.relative_to(root).as_posix())
        for entry in payload.get('provenance') or []:
            uri = entry.get('source_uri') if isinstance(entry, dict) else None
            if isinstance(uri, str) and uri.lower().startswith(('http://', 'https://')):
                record.sources.append(Source(
                    record.record_id, record.kind, record.path, uri,
                    str(entry.get('checked_at', '')), str(entry.get('verification_status', ''))))
        records.append(record)
    return records


def _page(url: str) -> urllib.parse.SplitResult:
    """Split a URL for comparison. Only the root path is the same page with and without its slash."""
    parts = urllib.parse.urlsplit(url)
    return parts._replace(path=parts.path or '/')


def classify(url: str, status: int | None, final_url: str | None) -> str:
    if status is None:
        return 'unreachable'
    if 200 <= status < 300:
        if final_url and _page(final_url) != _page(url):
            return 'redirected'
        return 'ok'
    if status in (404, 410):
        return 'not_found'
    if status in (401, 403, 429):
        return 'blocked_by_site'
    if status >= 500:
        return 'server_error'
    return 'client_error'


_RESERVED_HOSTS = {'example.com', 'example.org', 'example.net', 'localhost'}
_RESERVED_SUFFIXES = (
    '.example', '.invalid', '.test', '.localhost', '.local', '.internal',
    '.localdomain', '.home.arpa', '.lan', '.example.com', '.example.org', '.example.net',
)
_OBFUSCATED_IP = re.compile(r'(?:0[xX][0-9a-fA-F]*|[0-9]+)(?:\.(?:0[xX][0-9a-fA-F]*|[0-9]+))*')


def _encode_host(host: str) -> str:
    if _idna is not None:
        return _idna.encode(host, uts46=True, std3_rules=True).decode('ascii').rstrip('.').lower()
    return host.encode('idna').decode('ascii').rstrip('.').lower()


def _validate_public_ip(raw_ip: str) -> None:
    if not isinstance(raw_ip, str) or not raw_ip or '%' in raw_ip:
        raise ValueError('non-public or scoped destination IP address refused')
    address = ip_address(raw_ip)
    address = getattr(address, 'ipv4_mapped', None) or address
    if not address.is_global or (
            address.is_multicast or address.is_reserved or address.is_private
            or address.is_loopback or address.is_link_local or address.is_unspecified
            or getattr(address, 'is_site_local', False)):
        raise ValueError('non-public destination IP address refused')


def _validate_public_host(host: str, *, bracketed: bool = False) -> str:
    if not host or '%' in host or '\\' in host:
        raise ValueError('destination must be an uncredentialed public http/https URL')
    if bracketed:
        address = ip_address(host)
        if address.version != 6:
            raise ValueError('bracketed destination host must be IPv6')
        _validate_public_ip(host)
        return host
    try:
        ip_address(host)
    except ValueError:
        pass
    else:
        _validate_public_ip(host)
        return host
    ascii_host = _encode_host(host)
    if (not ascii_host or ascii_host in _RESERVED_HOSTS
            or any(ascii_host.endswith(suffix) for suffix in _RESERVED_SUFFIXES)):
        raise ValueError('reserved or internal destination host refused')
    if _OBFUSCATED_IP.fullmatch(ascii_host) is not None or '.' not in ascii_host:
        raise ValueError('single-label or non-canonical IP host refused')
    return ascii_host


def validate_public_destination(url: str) -> str:
    """Reject non-HTTP(S), credentialed, reserved, or non-public network URLs.

    Returns the URL to request, in ASCII and with the validated host, so that DNS, TLS and the
    Host header all get the same name.
    """
    if not isinstance(url, str) or not url or any(
            ch.isspace() or ord(ch) < 0x20 or ord(ch) == 0x7f for ch in url):
        raise ValueError('destination URL must be nonempty without whitespace or control characters')
    parts = urllib.parse.urlsplit(url)
    _ = parts.port
    host = parts.hostname or ''
    if (parts.scheme not in {'http', 'https'} or not host
            or parts.username is not None or parts.password is not None
            or '@' in parts.netloc):
        raise ValueError('destination must be an uncredentialed public http/https URL')
    host = _validate_public_host(host, bracketed=parts.netloc.startswith('['))
    netloc = f'[{host}]' if ':' in host else host
    if parts.port is not None:
        netloc += f':{parts.port}'
    return urllib.parse.quote(parts._replace(netloc=netloc).geturl(), safe=string.punctuation)


def _resolve_public_addresses(host: str, port: int) -> list[tuple[int, int, int, tuple]]:
    ascii_host = _validate_public_host(host)
    infos = socket.getaddrinfo(ascii_host, port, 0, socket.SOCK_STREAM)
    if not infos:
        raise ValueError('destination host did not resolve')
    validated: list[tuple[int, int, int, tuple]] = []
    for family, socktype, proto, _canonname, sockaddr in infos:
        _validate_public_ip(sockaddr[0])
        validated.append((family, socktype, proto, sockaddr))
    return validated


def _connect_public(host: str, port: int, timeout: float | None, source_address) -> socket.socket:
    addresses = _resolve_public_addresses(host, port)
    last_error: OSError | None = None
    for family, socktype, proto, sockaddr in addresses:
        sock = socket.socket(family, socktype, proto)
        try:
            if timeout is not None and timeout is not socket._GLOBAL_DEFAULT_TIMEOUT:
                sock.settimeout(timeout)
            if source_address is not None:
                sock.bind(source_address)
            sock.connect(sockaddr)
            return sock
        except OSError as exc:
            sock.close()
            last_error = exc
    if last_error is not None:
        raise last_error
    raise ValueError('destination host did not resolve')


class _PublicHTTPConnection(http.client.HTTPConnection):
    def connect(self) -> None:
        if getattr(self, '_tunnel_host', None):
            raise ValueError('HTTP proxy tunneling is not allowed')
        self.sock = _connect_public(self.host, self.port, self.timeout, self.source_address)


class _PublicHTTPSConnection(http.client.HTTPSConnection):
    def connect(self) -> None:
        if getattr(self, '_tunnel_host', None):
            raise ValueError('HTTPS proxy tunneling is not allowed')
        sock = _connect_public(self.host, self.port, self.timeout, self.source_address)
        try:
            self.sock = self._context.wrap_socket(sock, server_hostname=self.host)
        except Exception:
            sock.close()
            raise


class _PublicHTTPHandler(urllib.request.HTTPHandler):
    def http_open(self, req):
        validate_public_destination(req.full_url)
        return self.do_open(_PublicHTTPConnection, req)


class _PublicHTTPSHandler(urllib.request.HTTPSHandler):
    def https_open(self, req):
        validate_public_destination(req.full_url)
        return self.do_open(_PublicHTTPSConnection, req, context=self._context)


class _PublicRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urllib.parse.urljoin(req.full_url, newurl)
        try:
            target = validate_public_destination(target)
        except Exception:
            if fp is not None:
                fp.close()
            raise
        if fp is not None:
            fp.close()
        new_req = super().redirect_request(req, fp, code, msg, headers, target)
        if new_req is not None and new_req.get_method() != req.get_method():
            new_headers = {k: v for k, v in new_req.header_items()}
            new_req = urllib.request.Request(
                new_req.full_url,
                headers=new_headers,
                origin_req_host=new_req.origin_req_host,
                unverifiable=new_req.unverifiable,
                method=req.get_method(),
            )
        return new_req


class _DeadlineHandler(urllib.request.BaseHandler):
    """Start no request after the deadline, neither a redirect hop nor the GET retry."""

    def __init__(self, deadline: float) -> None:
        self.deadline = deadline

    def http_request(self, req):
        if time.monotonic() >= self.deadline:
            raise TimeoutError('no time left for another request')
        return req

    https_request = http_request


def _request_url(url: str, timeout: float, deadline: float) -> Check:
    last_error = None
    try:
        requested = validate_public_destination(url)
    except ValueError as exc:
        return Check(url, 'unreachable', None, None, f'{type(exc).__name__}: {exc}')
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}),
        _PublicHTTPHandler(),
        _PublicHTTPSHandler(),
        _PublicRedirectHandler(),
        _DeadlineHandler(deadline),
    )
    for method in ('HEAD', 'GET'):
        request = urllib.request.Request(requested, method=method, headers={'User-Agent': USER_AGENT})
        try:
            with opener.open(request, timeout=timeout) as response:
                status, final = response.status, response.geturl()
                return Check(url, classify(requested, status, final), status, final)
        except urllib.error.HTTPError as exc:
            code, final_url, reason = exc.code, exc.geturl(), exc.reason
            exc.close()
            # 3xx HTTPError from OpenerDirector means redirection was refused or bounded.
            if 300 <= code < 400:
                return Check(url, 'unreachable', None, None, f'{type(exc).__name__}: {reason}')
            # Some servers refuse HEAD but answer GET; retry those once with GET.
            if method == 'HEAD' and code in (400, 403, 405, 429, 501):
                last_error = exc
                continue
            return Check(url, classify(url, code, final_url), code, final_url)
        except (urllib.error.URLError, http.client.HTTPException, TimeoutError, OSError, ValueError) as exc:
            reason = getattr(exc, 'reason', exc)
            return Check(url, 'unreachable', None, None, f'{type(exc).__name__}: {reason}')
    code = last_error.code if last_error else None
    return Check(url, classify(url, code, None), code, None)


def http_check(url: str, timeout: float = 20.0) -> Check:
    """Check one URL, but wait at most URL_DEADLINE seconds, whatever is slow.

    ``timeout`` limits one socket operation. A name lookup has no such limit, and a server that sends
    a byte now and then never reaches it. So the requests run in a daemon thread that can be left behind.
    """
    outcome: Future = Future()

    def run() -> None:
        try:
            outcome.set_result(_request_url(url, timeout, time.monotonic() + URL_DEADLINE))
        except BaseException as exc:
            outcome.set_exception(exc)

    threading.Thread(target=run, daemon=True).start()
    try:
        return outcome.result(URL_DEADLINE)
    except TimeoutError:
        return Check(url, 'unreachable', None, None,
                     f'TimeoutError: no complete answer within {URL_DEADLINE:g} seconds')


def check_all(records: list[Record], fetcher=None, workers: int = 4) -> dict[str, Check]:
    urls = sorted({fetch_url(s.source_uri) for r in records for s in r.sources})
    if fetcher is None:
        return {url: Check(url) for url in urls}
    worker_count = max(1, workers)
    with ThreadPoolExecutor(max_workers=worker_count) as pool:
        return dict(zip(urls, pool.map(fetcher, urls)))


def worst(results) -> str:
    results = list(results)
    return max(results, key=RESULTS.index) if results else 'not_checked'


def record_result(record: Record, checks: dict[str, Check]) -> str:
    if not record.sources:
        return 'no_sources'
    return worst(checks[fetch_url(s.source_uri)].result for s in record.sources)


def to_json(records, checks, run_at: str) -> dict:
    return {
        'run_at': run_at,
        'user_agent': USER_AGENT,
        'records': [
            {'id': r.record_id, 'kind': r.kind, 'path': r.path,
             'result': record_result(r, checks),
             'sources': [{'source_uri': s.source_uri, 'checked_at': s.checked_at,
                          'verification_status': s.verification_status,
                          **{k: v for k, v in vars(checks[fetch_url(s.source_uri)]).items()
                             if k != 'url'}}
                         for s in r.sources]}
            for r in records],
    }


def cell(text) -> str:
    """Keep text in its table cell: line breaks and other control characters become spaces."""
    line = ''.join(ch if ch.isprintable() else ' ' for ch in str(text if text is not None else ''))
    return line.replace('|', '\\|')


def literal(text: str) -> str:
    """Show text from a site as code, so that no image, link or HTML in it becomes active."""
    return '`' + cell(text).strip().replace('`', "'") + '`'


def link(url: str) -> str:
    """Show a URL as a link. Between angle brackets Markdown reads nothing but the URL."""
    quoted = (urllib.parse.quote(ch, errors='replace') if ch in ' <>' or not ch.isprintable() else ch
              for ch in url)
    return f'<{cell("".join(quoted))}>'


def to_markdown(records, checks, run_at: str, offline: bool) -> str:
    counts = {name: 0 for name in RESULTS}
    for check in checks.values():
        counts[check.result] += 1
    lines = [
        '# Catalog proposal source check',
        '',
        f'Run at {run_at} by `scripts/check_proposal_sources.py`'
        + (' in offline mode (no requests sent).' if offline else '.'),
        f'{len(records)} records, {sum(len(r.sources) for r in records)} provenance entries, '
        f'{len(checks)} unique URLs.',
        '',
        'This report checks only that cited pages answer. It does not verify any claim and does not '
        'change any `verification_status`. A person still reads each record against its sources '
        '([#41](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/41)). '
        'Network results depend on the runner: `unreachable` and `blocked_by_site` need a browser check.',
        '',
        '## Unique URLs by result',
        '',
        '| Result | URLs | Meaning |',
        '| --- | ---: | --- |',
    ]
    lines += [f'| `{name}` | {counts[name]} | {RESULT_HELP[name]} |' for name in RESULTS if counts[name]]
    problems = [c for c in checks.values() if c.result not in ('ok', 'not_checked')]
    if problems:
        users = {}
        for r in records:
            for s in r.sources:
                users.setdefault(fetch_url(s.source_uri), set()).add(r.record_id)
        lines += ['', '## URLs to look at first', '',
                  '| Result | Status | URL | Final URL or error | Records |', '| --- | --- | --- | --- | --- |']
        for c in sorted(problems, key=lambda c: (-RESULTS.index(c.result), c.url)):
            detail = literal(c.error) if c.error else link(c.final_url) if c.final_url else ''
            lines.append(f'| `{c.result}` | {cell(c.status)} | {link(c.url)} | {detail} | '
                         f'{cell(", ".join(f"`{i}`" for i in sorted(users[c.url])))} |')
    lines += ['', '## Review worksheet', '',
              'One row per record, worst source result first. Oldest check is the earliest '
              '`checked_at` in its provenance.', '',
              '| Record | Kind | Sources | Oldest check | Worst source result |',
              '| --- | --- | ---: | --- | --- |']
    order = list(RESULTS) + ['no_sources']
    for r in sorted(records, key=lambda r: (-order.index(record_result(r, checks)), r.record_id)):
        oldest = min((s.checked_at for s in r.sources if s.checked_at), default='')
        lines.append(f'| `{r.record_id}` | {cell(r.kind)} | {len(r.sources)} | {cell(oldest[:10])} | '
                     f'`{record_result(r, checks)}` |')
    return '\n'.join(lines) + '\n'


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--offline', action='store_true', help='list sources without requests (default)')
    mode.add_argument('--live', action='store_true', help='send HEAD/GET requests to validated public URLs')
    parser.add_argument('--json', type=Path, help='write the full result as JSON')
    parser.add_argument('--markdown', type=Path, help='write the review worksheet as Markdown')
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args(argv)

    offline = not args.live
    records = collect(args.root)
    checks = check_all(records, None if offline else http_check, args.workers)
    run_at = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    if args.json:
        args.json.write_text(json.dumps(to_json(records, checks, run_at), indent=2) + '\n',
                             encoding='utf-8')
    markdown = to_markdown(records, checks, run_at, offline)
    if args.markdown:
        args.markdown.write_text(markdown, encoding='utf-8')
    if not args.json and not args.markdown:
        sys.stdout.write(markdown)
    counts = {}
    for check in checks.values():
        counts[check.result] = counts.get(check.result, 0) + 1
    print(f'{len(records)} records, {len(checks)} URLs: '
          + ', '.join(f'{k} {v}' for k, v in sorted(counts.items())), file=sys.stderr)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
