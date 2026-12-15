#!/usr/bin/env python3
"""Check the source links of every catalog proposal and write a review worksheet.

This is an aid for the second-person check of catalog/proposals/ (internal-discussion #52).
It does not verify any claim. It only tells a reviewer which cited pages still answer,
which moved, and which need a manual look, so the review can start with the problems.

Usage:
    python scripts/check_proposal_sources.py --offline --markdown OUT.md
    python scripts/check_proposal_sources.py --json OUT.json --markdown OUT.md

--offline lists the sources without network access. Without it, each unique URL gets one
HEAD request (GET when HEAD is refused), with redirects followed. The script always exits 0
when it could read the proposals: network results change from run to run, so it is not a gate.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timezone
from ipaddress import ip_address
import json
from pathlib import Path
import re
import sys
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
    for path in sorted((root / PROPOSALS).glob('*.json')):
        payload = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(payload, dict) or 'id' not in payload:
            continue
        record = Record(payload['id'], payload.get('kind', ''), path.relative_to(root).as_posix())
        for entry in payload.get('provenance') or []:
            uri = entry.get('source_uri') if isinstance(entry, dict) else None
            if isinstance(uri, str) and uri.startswith(('http://', 'https://')):
                record.sources.append(Source(
                    record.record_id, record.kind, record.path, uri,
                    str(entry.get('checked_at', '')), str(entry.get('verification_status', ''))))
        records.append(record)
    return records


def classify(url: str, status: int | None, final_url: str | None) -> str:
    if status is None:
        return 'unreachable'
    if 200 <= status < 300:
        if final_url and final_url.rstrip('/') != url.rstrip('/'):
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


def validate_public_destination(url: str) -> str:
    """Reject non-HTTP(S), credentialed, reserved, or non-public network URLs."""
    if not isinstance(url, str) or not url or any(
            ch.isspace() or ord(ch) < 0x20 or ord(ch) == 0x7f for ch in url):
        raise ValueError('destination URL must be nonempty without whitespace or control characters')
    parts = urllib.parse.urlsplit(url)
    _ = parts.port
    host = parts.hostname or ''
    if (parts.scheme not in {'http', 'https'} or not host
            or parts.username is not None or parts.password is not None
            or '@' in parts.netloc or '%' in host or '\\' in host):
        raise ValueError('destination must be an uncredentialed public http/https URL')
    if parts.netloc.startswith('['):
        address = ip_address(host)
        if address.version != 6:
            raise ValueError('bracketed destination host must be IPv6')
    else:
        ascii_host = _encode_host(host)
        if (not ascii_host or ascii_host in _RESERVED_HOSTS
                or any(ascii_host.endswith(suffix) for suffix in _RESERVED_SUFFIXES)):
            raise ValueError('reserved or internal destination host refused')
        try:
            address = ip_address(ascii_host)
        except ValueError:
            if _OBFUSCATED_IP.fullmatch(ascii_host) is not None or '.' not in ascii_host:
                raise ValueError('single-label or non-canonical IP host refused') from None
            return url
    address = getattr(address, 'ipv4_mapped', None) or address
    if not address.is_global or (
            address.is_multicast or address.is_reserved or address.is_private
            or address.is_loopback or address.is_link_local or address.is_unspecified
            or getattr(address, 'is_site_local', False)):
        raise ValueError('non-public destination IP address refused')
    return url


class _PublicRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_public_destination(urllib.parse.urljoin(req.full_url, newurl))
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def http_check(url: str, timeout: float = 20.0) -> Check:
    last_error = None
    try:
        validate_public_destination(url)
    except ValueError as exc:
        return Check(url, 'unreachable', None, None, f'{type(exc).__name__}: {exc}')
    opener = urllib.request.build_opener(_PublicRedirectHandler())
    for method in ('HEAD', 'GET'):
        request = urllib.request.Request(url, method=method, headers={'User-Agent': USER_AGENT})
        try:
            with opener.open(request, timeout=timeout) as response:
                status, final = response.status, response.geturl()
                return Check(url, classify(url, status, final), status, final)
        except urllib.error.HTTPError as exc:
            # 3xx HTTPError from OpenerDirector means redirection was refused or bounded.
            if 300 <= exc.code < 400:
                return Check(url, 'unreachable', None, None, f'{type(exc).__name__}: {exc.reason}')
            # Some servers refuse HEAD but answer GET; retry those once with GET.
            if method == 'HEAD' and exc.code in (400, 403, 405, 429, 501):
                last_error = exc
                continue
            return Check(url, classify(url, exc.code, exc.geturl()), exc.code, exc.geturl())
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            reason = getattr(exc, 'reason', exc)
            return Check(url, 'unreachable', None, None, f'{type(exc).__name__}: {reason}')
    code = last_error.code if last_error else None
    return Check(url, classify(url, code, None), code, None)


def check_all(records: list[Record], fetcher=http_check, workers: int = 4) -> dict[str, Check]:
    urls = sorted({fetch_url(s.source_uri) for r in records for s in r.sources})
    if fetcher is None:
        return {url: Check(url) for url in urls}
    with ThreadPoolExecutor(max_workers=workers) as pool:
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
    return str(text if text is not None else '').replace('|', '\\|').replace('\n', ' ')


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
        '([internal-discussion #52](https://github.com/Pick-Your-AI/internal-discussion/issues/52)). '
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
            detail = c.final_url if c.result == 'redirected' else (c.error or c.final_url or '')
            lines.append(f'| `{c.result}` | {cell(c.status)} | {cell(c.url)} | {cell(detail)} | '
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
    parser.add_argument('--offline', action='store_true', help='list sources without requests')
    parser.add_argument('--json', type=Path, help='write the full result as JSON')
    parser.add_argument('--markdown', type=Path, help='write the review worksheet as Markdown')
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args(argv)

    records = collect(args.root)
    checks = check_all(records, None if args.offline else http_check, args.workers)
    run_at = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    if args.json:
        args.json.write_text(json.dumps(to_json(records, checks, run_at), indent=2) + '\n',
                             encoding='utf-8')
    markdown = to_markdown(records, checks, run_at, args.offline)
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
