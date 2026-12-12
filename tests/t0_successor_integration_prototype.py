"""Compatibility check across the successor-contract and storage drafts.

Research-only. Not a released adapter, importer or contract reader. It encodes
the integration rules proposed in
research/T0-configuration/successor-storage-integration.md so reviewers can run
them against the identifiers the public drafts actually use. Frozen contracts/v1
is read, never changed.

The proposed canonical grammar and namespace registry are copied from
pick-your-ai-schema PR #3 (identity/pya_identity.py at cba29ba). They are
unadopted; the check reports where the sibling drafts disagree with them.
"""
from __future__ import annotations

import copy
from decimal import Decimal
import hashlib
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
V1 = ROOT / 'contracts/v1'
_COMMON = json.loads((V1 / 'schemas/common.schema.json').read_text())
V1_ID = re.compile(_COMMON['$defs']['id']['pattern'])
V1_KINDS = frozenset(json.loads((V1 / 'schemas/component-registry.json').read_text())['kinds'])
V1_METERS = frozenset(json.loads((V1 / 'schemas/pricebook.schema.json').read_text())
                      ['properties']['rates']['items']['properties']['meter']['enum'])
_REGISTRY = Registry().with_resources(
    (s['$id'], Resource.from_contents(s))
    for s in (json.loads(p.read_text()) for p in (V1 / 'schemas').glob('*.schema.json')))


def v1_validator(schema_name):
    schema = json.loads((V1 / 'schemas' / schema_name).read_text())
    return Draft202012Validator(schema, registry=_REGISTRY, format_checker=FormatChecker())


# Copied from schema PR #3 (cba29ba) identity/pya_identity.py; unadopted.
_SEGMENT = r'[a-z0-9]+(?:[_-][a-z0-9]+)*'
_NAMESPACE = r'[a-z][a-z0-9]*(?:[_-][a-z0-9]+)*'
CANONICAL = re.compile(rf'^(?=.{{3,120}}$){_NAMESPACE}(?:\.{_SEGMENT})+$')
NAMESPACES = {
    'cat': 'research', 'dataset': 'datasets', 'benchmark': 'datasets',
    'paper': 'papers', 'manifestation': 'papers',
    'app': 'applications', 'offering': 'applications', 'release': 'applications',
    'vendor': 'applications', 'integration': 'applications', 'family': 'applications',
    'price': 'applications', 'org': 'schema', 'region': 'schema',
}
# Registries whose keys stay external standard identifiers (schema PR #2):
# SPDX / LicenseRef-* licence ids and ISO 4217 codes are uppercase by standard.
EXTERNAL_KEY = {
    'license': re.compile(r'^(?:LicenseRef-[A-Za-z0-9.-]+|[A-Za-z0-9][A-Za-z0-9.+-]*)$'),
    'currency': re.compile(r'^[A-Z]{3}$'),
}
VERSION_LABEL = re.compile(r'^[\x21-\x7e]{1,128}$')


def is_canonical(value):
    return bool(CANONICAL.fullmatch(value)) and value.split('.', 1)[0] in NAMESPACES


def parse_ref(text):
    """`<id>@<version>` reference text -> (id, version). Ids cannot contain '@'."""
    entity_id, sep, version = text.partition('@')
    if not sep or not is_canonical(entity_id) or not VERSION_LABEL.fullmatch(version):
        raise ValueError(f'not an exact reference: {text!r}')
    return entity_id, version


def classify(value, kind, successor_kinds=frozenset()):
    """Return (v1_valid, canonical, adoption, minted_or_None) for one observed value.

    `kind` is the record's own declared kind; it is never inferred from spelling.
    `successor_kinds` lists non-v1 kinds whose names have been accepted for
    `cat.<kind>.` minting. A non-v1 kind that reuses a v1 kind name is a
    collision and is never minted into that v1 namespace.
    """
    v1_valid = bool(V1_ID.fullmatch(value))
    if is_canonical(value):
        return v1_valid, True, 'keep', None
    if kind in EXTERNAL_KEY and EXTERNAL_KEY[kind].fullmatch(value):
        return v1_valid, False, 'external_key', None
    if '@' in value:
        parse_ref(value)
        return v1_valid, False, 'reference_text', None
    if value.startswith('urn:'):
        return v1_valid, False, 'alias_only', None
    head = value.split('.', 1)[0]
    if '.' in value and head not in NAMESPACES and head != kind:
        return v1_valid, False, 'unregistered_namespace', None
    local = value[len(kind) + 1:] if value.startswith(kind + '.') else value
    if kind in V1_KINDS or kind in successor_kinds:
        minted = f'cat.{kind}.{local}'
        if is_canonical(minted):
            return v1_valid, False, 'alias', minted
    return v1_valid, False, 'unmapped', None


def classify_hardware(value, kind, hardware_kinds):
    """Hardware PR #2 records: a kind name already used by v1 is a collision."""
    if kind in V1_KINDS:
        return bool(V1_ID.fullmatch(value)), False, 'kind_collision', None
    return classify(value, kind, frozenset(hardware_kinds))


def v1_projection_conflicts(members):
    """A v1 snapshot can hold one version per id: v1 spec refs carry no version.

    `members` is a list of (id, version). Returns ids that would be ambiguous.
    History lives across snapshots, not inside one projection.
    """
    seen = {}
    for item_id, version in members:
        seen.setdefault(item_id, set()).add(version)
    return sorted(i for i, versions in seen.items() if len(versions) > 1)


# ---- registry null semantics -------------------------------------------------
ABSENT = 'absent'  # the document makes no assertion: no field, no row


def license_state(item):
    """v1 item -> resolution state. Absent stays absent; it never becomes unknown."""
    lic = item.get('license')
    if lic is None:
        return ABSENT
    spdx = lic.get('spdx_id')
    if spdx in ('NOASSERTION', 'NONE'):
        return 'unknown'
    return 'asserted' if spdx else ABSENT


def project_v1_pricebook(doc):
    """Successor pricebook -> v1 pricebook. Returns (v1_doc, withheld_rate_ids).

    Rates whose meter is not a v1 meter (for example the proposed egress
    meters) are withheld. Successor availability observations ("checked, no
    price") live outside `rates` and are never projected, so a missing price
    cannot become a zero or default rate.
    """
    out = {k: copy.deepcopy(v) for k, v in doc.items() if k != 'x_availability'}
    out['rates'] = [r for r in doc['rates'] if r['meter'] in V1_METERS]
    return out, [r['id'] for r in doc['rates'] if r['meter'] not in V1_METERS]


# ---- exact bytes versus JSON projection -------------------------------------

def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        # Proposed intake policy, not current SQL behaviour: PostgreSQL jsonb
        # keeps the last duplicate and other parsers differ, so refuse.
        raise ValueError('duplicate object key')
    return dict(pairs)


def _reject_constant(name):
    raise ValueError(f'non-JSON constant {name}')


def _typed(value):
    """Tag scalars so true/false never equal 1/0. Numbers compare as exact
    decimals, as jsonb numeric equality does (1 == 1.0; long decimals differ)."""
    if isinstance(value, dict):
        return ('object', {k: _typed(v) for k, v in value.items()})
    if isinstance(value, list):
        return ('array', [_typed(v) for v in value])
    if isinstance(value, bool) or value is None:
        return ('literal', value)
    if isinstance(value, Decimal):
        return ('number', value)
    return ('string', value)


def strict_json(data: bytes):
    """Strict UTF-8, no duplicate keys, no NaN/Infinity, exact numbers."""
    text = data.decode('utf-8')  # strict: invalid sequences raise
    return _typed(json.loads(text, parse_float=Decimal, parse_int=Decimal,
                             parse_constant=_reject_constant,
                             object_pairs_hook=_no_duplicates))


def served_artifact(received: bytes | None, generated: bytes):
    """Storage PR #5 rule: serve received bytes when they exist, else the bytes
    generated once at publication. Both must decode to equal JSON values.
    The generated document is validated even when nothing was received."""
    expected = strict_json(generated)
    if received is not None and strict_json(received) != expected:
        raise ValueError('received and generated artifacts are not JSON-equal')
    data = received if received is not None else generated
    return data, sha256_hex(data)


def pointer_matches(pointer_sha256: str, served: bytes) -> bool:
    """An activation pointer's digest names bytes, not JSON content."""
    return pointer_sha256 == sha256_hex(served)


def reencode(data: bytes) -> bytes:
    """A JSON-equal re-serialization, standing in for any normalizing store."""
    return json.dumps(json.loads(data), separators=(',', ':'), sort_keys=True).encode()


# ---- migration example -------------------------------------------------------

def successor_record(v1_item, minted_id):
    """Keep the v1 item and record the canonical id plus its exact legacy alias."""
    return {
        'id': minted_id,
        'version': v1_item['version'],
        'aliases': [{'scheme': 'research.v1_id', 'value': v1_item['id']}],
        'v1_item': copy.deepcopy(v1_item),
    }


def project_v1_item(record, id_mode):
    """`legacy`: emit the alias, so snapshots for pinned builds keep their ids.
    `canonical`: emit the canonical id, only from a declared cutover snapshot."""
    item = copy.deepcopy(record['v1_item'])
    if id_mode == 'canonical':
        item['id'] = record['id']
    elif id_mode != 'legacy':
        raise ValueError(id_mode)
    return item
