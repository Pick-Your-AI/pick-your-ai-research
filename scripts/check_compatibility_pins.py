#!/usr/bin/env python3
"""Assert pilot and candidate identities from local committed Git objects only."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

PINS = Path(__file__).resolve().parents[1] / 'docs/compatibility/pilot-pins.json'


def blob(repo, commit, path):
    if not re.fullmatch(r'[0-9a-f]{40}', commit) or path.startswith('/') or any(p in ('', '.', '..') for p in path.split('/')):
        raise ValueError('invalid commit or path')
    kind = subprocess.check_output(['git', '-C', str(repo), 'cat-file', '-t', commit], stderr=subprocess.PIPE).strip()
    if kind != b'commit':
        raise ValueError('object is not a commit')
    return subprocess.check_output(['git', '-C', str(repo), 'show', f'{commit}:{path}'], stderr=subprocess.PIPE)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def candidate(repo, commit, path, version, expected):
    if not re.fullmatch(r'[0-9a-f]{64}', expected):
        raise ValueError('invalid manifest digest')
    data = blob(repo, commit, path + '/IMPORT_MANIFEST.json')
    if digest(data) != expected or json.loads(data)['contract_version'] != version:
        raise ValueError('candidate path/version/manifest digest mismatch')


def check(research, website, commit, path, version, expected):
    pins = json.loads(PINS.read_text())
    r, w = pins['research'], pins['website']
    candidate(research, r['commit'], r['path'], r['version'], r['manifest_sha256'])
    vendor = blob(website, w['commit'], 'contracts/PROVENANCE.json')
    sidecar = blob(website, w['commit'], 'contracts/display-labels/PROVENANCE.json')
    if digest(vendor) != w['vendor_provenance_sha256'] or digest(sidecar) != w['sidecar_provenance_sha256']:
        raise ValueError('Website provenance digest mismatch')
    v, s = json.loads(vendor), json.loads(sidecar)
    if (v['sourceSha'], v['sourcePath'], v['contractVersion']) != (r['commit'], r['path'], r['version']):
        raise ValueError('Website vendor pin mismatch')
    if (s['sourceSha'], s['sha256']) != (w['sidecar_commit'], w['sidecar_sha256']):
        raise ValueError('Website sidecar pin mismatch')
    if digest(blob(website, w['commit'], 'contracts/v1/IMPORT_MANIFEST.json')) != r['manifest_sha256'] or digest(blob(website, w['commit'], 'contracts/display-labels/v1.0.0.json')) != w['sidecar_sha256']:
        raise ValueError('Website vendored artifact mismatch')
    candidate(research, commit, path, version, expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('research', 'website', 'candidate-commit', 'candidate-path', 'candidate-version', 'candidate-manifest-sha256'):
        parser.add_argument('--' + name, required=True)
    a = parser.parse_args()
    try:
        check(a.research, a.website, a.candidate_commit, a.candidate_path, a.candidate_version, a.candidate_manifest_sha256)
    except (ValueError, KeyError, json.JSONDecodeError, subprocess.CalledProcessError, OSError) as exc:
        parser.exit(1, f'pin assertion failed: {exc}\n')
    print('pilot pins and candidate identity match; compatibility is not assessed')


if __name__ == '__main__':
    main()
