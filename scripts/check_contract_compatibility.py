#!/usr/bin/env python3
"""Offline two-way compatibility check for shared contract candidates.

Run from the Research root:

    python scripts/check_contract_compatibility.py
    python scripts/check_contract_compatibility.py --json compatibility-evidence.json
    python scripts/check_contract_compatibility.py --candidate-dir path/to/candidate-package
    python scripts/check_contract_compatibility.py --json evidence.json --summary summary.md \
        --source-revision "$(git rev-parse HEAD)"

The default run evaluates every synthetic candidate in the versioned fixture
corpus (tests/fixtures/contract-compatibility/corpus.json) against the frozen
contracts/v1 baseline. ``--candidate-dir`` evaluates a staged candidate package
(``schemas/*.schema.json`` plus optional ``examples/*.json`` outputs) instead.

Everything is local: schema ``$id`` values resolve only from the loaded files,
remote retrieval is disabled, and no consumer code is fetched or executed.
The consumer readers here are Python models of enrolled consumers. They are
evidence about those models, not about the real consumer runtime; see the
corpus README for what remains unverified.

Exit status: 0 when every result matches the corpus expectation (or, with
``--candidate-dir``, the candidate is compatible), 1 when a result differs or
the candidate is not compatible, 2 when setup fails.

``--summary`` appends a Markdown job summary (the advisory CI job points it at
``$GITHUB_STEP_SUMMARY``). ``--source-revision`` records the Research commit
under review (a pull request's head). ``--tested-revision`` and ``--tested-tree``
record the commit and tree actually checked out, and ``--base-revision`` the base
a test merge was merged into.
Without these flags the evidence holds no checkout-specific field, so two runs
with the same corpus, baseline and pins stay byte-identical.
"""
import argparse
import copy
import hashlib
import ipaddress
import json
import re
import sys
from datetime import datetime
from decimal import MAX_EMAX, MAX_PREC, MIN_EMIN, Context, Decimal, InvalidOperation, localcontext
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError
from referencing import Registry, Resource
from referencing.jsonschema import UnknownDialect
from referencing.exceptions import CannotDetermineSpecification, NoSuchResource, Unresolvable

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CORPUS = ROOT / 'tests/fixtures/contract-compatibility/corpus.json'
DEFAULT_BASELINE = ROOT / 'contracts/v1'

CLASSIFICATIONS = ('compatible', 'intentionally-breaking-with-migration', 'incompatible', 'unverified')
D1 = 'baseline-records->candidate-reader'
D2 = 'candidate-outputs->unchanged-consumer'
D3_OLD = 'migrated-baseline-records->rebuilt-consumer'
D3_NEW = 'candidate-outputs->rebuilt-consumer'


class SetupError(Exception):
    """A missing input, stale pin or unusable candidate. Never a compatibility verdict."""

    def __init__(self, code, detail):
        super().__init__(f'{code}: {detail}')
        self.code = code
        self.detail = detail


# ---------------------------------------------------------------- digests

def shown(path):
    """A path relative to the Research root where possible, so evidence is machine-independent."""
    path = Path(path)
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.name


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def tree_digest(root, subdir):
    """SHA-256 over sorted ``<path> <sha256>`` lines for every file under ``subdir``."""
    base = Path(root)
    files = sorted(p for p in (base / subdir).rglob('*') if p.is_file())
    lines = ''.join(f'{p.relative_to(base).as_posix()} {sha256_bytes(p.read_bytes())}\n' for p in files)
    return sha256_bytes(lines.encode())


# ---------------------------------------------------------------- JSON pointer patches

def _tokens(pointer):
    if pointer == '':
        return []
    if not pointer.startswith('/'):
        raise ValueError(f'invalid JSON pointer {pointer!r}')
    return [t.replace('~1', '/').replace('~0', '~') for t in pointer[1:].split('/')]


def _expand(doc, tokens, prefix=()):
    """Expand ``*`` tokens over array items/object members; yields concrete token tuples."""
    if not tokens:
        yield prefix
        return
    head, rest = tokens[0], tokens[1:]
    if head == '*':
        if isinstance(doc, list):
            keys = [str(i) for i in range(len(doc))]
        elif isinstance(doc, dict):
            keys = sorted(doc)
        else:
            raise ValueError('wildcard on a scalar')
        for key in keys:
            yield from _expand(_get(doc, [key]), rest, prefix + (key,))
        return
    if not rest:
        yield prefix + (head,)
        return
    yield from _expand(_get(doc, [head]), rest, prefix + (head,))


def _get(doc, tokens):
    for tok in tokens:
        if isinstance(doc, list):
            doc = doc[int(tok)]
        elif isinstance(doc, dict):
            doc = doc[tok]
        else:
            raise KeyError(tok)
    return doc


def _parent(doc, tokens):
    if not tokens:
        raise ValueError('cannot patch the document root')
    return _get(doc, tokens[:-1]), tokens[-1]


def apply_patch(document, ops):
    """Apply an RFC 6902 subset (add, remove, replace, move) with ``*`` expansion."""
    doc = copy.deepcopy(document)
    for op in ops:
        kind = op['op']
        if kind == 'move':
            src_tokens = _tokens(op['from'])
            dest_tokens = _tokens(op['path'])
            if '*' in src_tokens or '*' in dest_tokens:
                # Rename a member in each expanded container: from/path differ only in the last token.
                if src_tokens[:-1] != dest_tokens[:-1]:
                    raise ValueError('wildcard move must keep the same parent')
                moved = 0
                for concrete in list(_expand(doc, src_tokens[:-1])):
                    parent = _get(doc, list(concrete))
                    if not isinstance(parent, dict):
                        raise ValueError('wildcard move renames object members only')
                    if src_tokens[-1] in parent:
                        parent[dest_tokens[-1]] = parent.pop(src_tokens[-1])
                        moved += 1
                if not moved:
                    raise ValueError(f'wildcard move matched nothing at {op["from"]}')
                continue
            container, key = _parent(doc, src_tokens)
            value = container.pop(int(key)) if isinstance(container, list) else container.pop(key)
            dest, dkey = _parent(doc, dest_tokens)
            _put(dest, dkey, value, insert=True)
            continue
        tokens = _tokens(op['path'])
        targets = list(_expand(doc, tokens)) if '*' in tokens else [tuple(tokens)]
        if not targets:
            raise ValueError(f'wildcard matched nothing at {op["path"]}')
        if kind == 'remove':
            # Remove later list items first so earlier indices stay valid.
            targets.sort(key=lambda t: [int(x) if x.isdigit() else -1 for x in t], reverse=True)
        for concrete in targets:
            container, key = _parent(doc, list(concrete))
            if kind == 'add':
                _put(container, key, copy.deepcopy(op['value']), insert=True)
            elif kind == 'replace':
                _get(container, [key])  # must exist
                _put(container, key, copy.deepcopy(op['value']), insert=False)
            elif kind == 'remove':
                if isinstance(container, list):
                    container.pop(int(key))
                else:
                    del container[key]
            else:
                raise ValueError(f'unsupported op {kind!r}')
    return doc


def _put(container, key, value, insert):
    if isinstance(container, list):
        if key == '-':
            container.append(value)
        elif insert:
            container.insert(int(key), value)
        else:
            container[int(key)] = value
    else:
        container[key] = value


# ---------------------------------------------------------------- readers

RFC3339 = re.compile(
    r'([0-9]{4})-([0-9]{2})-([0-9]{2})[Tt]([0-9]{2}):([0-9]{2}):([0-9]{2})(?:\.[0-9]+)?'
    r'(?:[Zz]|[+-]([0-9]{2}):([0-9]{2}))'
)
URI_SCHEME = re.compile(r'^[A-Za-z][A-Za-z0-9+.\-]*:')
URI_FORBIDDEN = re.compile(r'[\x00-\x1f\x7f\s<>"{}|\\^`]|%(?![0-9A-Fa-f]{2})')


def strict_date_time(value):
    if not isinstance(value, str):
        return True
    match = RFC3339.fullmatch(value)
    if not match:
        return False
    year, month, day, hour, minute, second = (int(match.group(i)) for i in range(1, 7))
    if hour > 23 or minute > 59 or second > 60:
        return False
    if match.group(7) is not None and (int(match.group(7)) > 23 or int(match.group(8)) > 59):
        return False
    try:
        datetime(year, month, day)
    except ValueError:
        return False
    return True


def strict_uri(value):
    """Absolute URI per RFC 3986 shape: scheme, no control chars, whitespace or unescaped delimiters."""
    if not isinstance(value, str):
        return True
    if not value.isascii() or not URI_SCHEME.match(value) or URI_FORBIDDEN.search(value):
        return False
    rest = value.split(':', 1)[1]
    if rest.startswith('//'):
        authority = rest[2:].split('/', 1)[0].split('?', 1)[0].split('#', 1)[0]
        hostport = authority.rsplit('@', 1)[-1]
        if hostport.startswith('['):
            if ']' not in hostport:
                return False
            try:
                ipaddress.IPv6Address(hostport[1:hostport.index(']')])
            except ValueError:
                return False
            port = hostport[hostport.index(']') + 1:]
            if port and not (port.startswith(':') and port[1:].isdigit() or port == ':'):
                return False
        elif ':' in hostport:
            port = hostport.split(':', 1)[1]
            if port and not port.isdigit():
                return False
    return True


def strict_format_checker():
    """Formats enforced as assertions, modelled on the website's Ajv + ajv-formats gate."""
    checker = FormatChecker()
    checker.checks('date-time')(strict_date_time)
    checker.checks('uri')(strict_uri)
    return checker


def without_additional_properties(node):
    """A tolerant reader ignores unknown members: drop ``additionalProperties: false``."""
    if isinstance(node, dict):
        return {k: without_additional_properties(v) for k, v in node.items()
                if not (k == 'additionalProperties' and v is False)}
    if isinstance(node, list):
        return [without_additional_properties(v) for v in node]
    return node


def _no_remote(uri):
    raise NoSuchResource(ref=uri)


DIALECT = 'https://json-schema.org/draft/2020-12/schema'


def build_registry(schemas):
    try:
        resources = [(s['$id'], Resource.from_contents(s)) for s in schemas.values()]
    except (KeyError, TypeError, CannotDetermineSpecification, UnknownDialect) as exc:
        raise SetupError('invalid-candidate', f'schema without a usable $id or $schema: {exc!r}')
    owners = {}
    for name, schema in sorted(schemas.items()):
        if schema.get('$schema') != DIALECT:
            # Every reader validates as Draft 2020-12, so another dialect would be read wrongly.
            raise SetupError('invalid-candidate', f'{name}: $schema is {schema.get("$schema")!r}, expected {DIALECT}')
        if schema['$id'] in owners:
            # The registry would keep one of them, so a consumer resolving by $id could get the wrong schema.
            raise SetupError('invalid-candidate', f'{name} and {owners[schema["$id"]]} both claim $id {schema["$id"]}')
        owners[schema['$id']] = name
    return Registry(retrieve=_no_remote).with_resources(resources)


class Reader:
    """Validates records against one schema set with one reader behaviour."""

    def __init__(self, name, schemas, behaviour):
        self.name = name
        self.behaviour = behaviour
        if behaviour == 'tolerant':
            schemas = {k: without_additional_properties(v) for k, v in schemas.items()}
        self.schemas = schemas
        self.registry = build_registry(schemas)
        self.format_checker = FormatChecker() if behaviour == 'producer' else strict_format_checker()

    def validate(self, schema_file, record):
        if schema_file not in self.schemas:
            raise SetupError('fixture-unavailable', f'{self.name}: no schema {schema_file}')
        validator = Draft202012Validator(self.schemas[schema_file], registry=self.registry,
                                         format_checker=self.format_checker)
        failures = []
        try:
            errors = sorted(validator.iter_errors(record),
                            key=lambda e: ('/'.join(map(str, e.absolute_path)), e.validator))
            for err in errors:
                failures.append({
                    'failure_type': 'format' if err.validator == 'format' else 'structural',
                    'instance_path': '/' + '/'.join(map(str, err.absolute_path)),
                    'schema_path': schema_file + '#/' + '/'.join(map(str, err.absolute_schema_path)),
                    'keyword': err.validator,
                    'message': err.message[:200],
                })
        except Unresolvable as exc:
            raise SetupError('unresolved-reference', f'{self.name}: {schema_file}: {exc}')
        return failures


# ---------------------------------------------------------------- domain checks

METRIC_UNITS = (
    ('_vram_gb', 'gb'),
    ('_tokens_per_second', 'tokens_per_second'),
    ('_power_w', 'watt'),
    ('_gpu_hours', 'gpu_hour'),
)


def _obj(value):
    """A loosened candidate schema can emit null or another type where v1 has an object."""
    return value if isinstance(value, dict) else {}


def _items(value):
    """Yield ``(index, item)`` for a list, or nothing when the member is not a list."""
    return enumerate(value) if isinstance(value, list) else ()


def check_selection_refs(bundle):
    """Every selection ID that a link, an estimate or an event names is a build selection.

    IDs go through ``_id``: a loosened candidate can emit a list or object where v1 has a
    string, and such a value names no selection (and must not crash the set lookups).
    """
    build = bundle.get('build')
    if not isinstance(build, dict):
        return []
    known = {_id(_obj(s).get('id')) for _, s in _items(build.get('selections'))} - {None}
    out = []
    for i, link in _items(build.get('links')):
        for side in ('from_selection_id', 'to_selection_id'):
            if _id(_obj(link).get(side)) not in known:
                out.append(('build', f'/links/{i}/{side}', f'unknown selection {_obj(link).get(side)!r}'))
    estimate = _obj(bundle.get('resource-estimate'))
    for i, item in _items(estimate.get('estimates')):
        for j, sel in _items(_obj(item).get('selection_ids')):
            if _id(sel) not in known:
                out.append(('resource-estimate', f'/estimates/{i}/selection_ids/{j}', f'unknown selection {sel!r}'))
    event = _obj(bundle.get('event'))
    sel = _obj(event.get('payload')).get('selection_id')
    if sel is not None and _id(sel) not in known:
        out.append(('event', '/payload/selection_id', f'unknown selection {sel!r}'))
    return out


def check_revision_locks(bundle):
    build = bundle.get('build')
    if not isinstance(build, dict):
        return []
    locks = _obj(build.get('locks'))
    out = []
    ruleset = bundle.get('ruleset')
    if isinstance(ruleset, dict) and locks.get('ruleset_id') == ruleset.get('id') and locks.get('ruleset_version') != ruleset.get('version'):
        out.append(('build', '/locks/ruleset_version',
                    f'locks {locks.get("ruleset_version")!r} but ruleset {ruleset.get("id")!r} is {ruleset.get("version")!r}'))
    graph = bundle.get('dependency-graph')
    if isinstance(graph, dict) and locks.get('dependency_graph_id') == graph.get('id') and locks.get('dependency_graph_revision') != graph.get('revision'):
        out.append(('build', '/locks/dependency_graph_revision',
                    f'locks {locks.get("dependency_graph_revision")!r} but graph is {graph.get("revision")!r}'))
    estimate = bundle.get('resource-estimate')
    if isinstance(estimate, dict) and (estimate.get('build_id'), estimate.get('build_revision')) != (build.get('id'), build.get('revision')):
        out.append(('resource-estimate', '/build_revision', 'estimate is not locked to the bundled build revision'))
    event = bundle.get('event')
    if isinstance(event, dict) and event.get('subject_type') == 'build' and (event.get('subject_id'), event.get('subject_revision')) != (build.get('id'), build.get('revision')):
        out.append(('event', '/subject_revision', 'event is not locked to the bundled build revision'))
    return out


def check_metric_units(bundle):
    out = []
    estimate = _obj(bundle.get('resource-estimate'))
    for i, item in _items(estimate.get('estimates')):
        metric, unit = _obj(item).get('metric'), _obj(item).get('unit')
        if not isinstance(metric, str):
            # Not a metric name the website maps to a unit; the schema readers judge its type.
            continue
        for suffix, expected in METRIC_UNITS:
            if metric.endswith(suffix) and unit != expected:
                out.append(('resource-estimate', f'/estimates/{i}/unit', f'{metric} reported in {unit!r}, expected {expected!r}'))
    return out


def check_expected_quantities(bundle, expectations):
    """Decode each estimate and compare it with the fixture's recorded quantity and unit."""
    out = []
    estimate = _obj(bundle.get('resource-estimate'))
    for i, item in _items(estimate.get('estimates')):
        item = _obj(item)
        metric = item.get('metric')
        want = expectations.get(metric) if isinstance(metric, str) else None
        if want is None:
            continue
        try:
            got = Decimal(item.get('value'))
        except (InvalidOperation, TypeError, ValueError):
            out.append(('resource-estimate', f'/estimates/{i}/value', 'value does not decode as a decimal'))
            continue
        if item.get('unit') != want['unit'] or got != Decimal(want['value']):
            out.append(('resource-estimate', f'/estimates/{i}/value',
                        f'decoded {got} {item.get("unit")}, fixture records {want["value"]} {want["unit"]}'))
    return out


def _id(value):
    """An ID usable as a lookup key; a loosened candidate can emit a list or object there."""
    return value if isinstance(value, str) else None


V1_DECIMAL = re.compile(r'^(0|[1-9][0-9]*)(\.[0-9]{1,12})?$')


def _decimal(value):
    """The value of a v1 ``decimal`` string, or None for anything the v1 pattern rejects."""
    if not isinstance(value, str) or not V1_DECIMAL.match(value):
        return None
    return Decimal(value)


def _exact():
    """A decimal context whose sums and products of v1 decimals are exact (no rounding, no overflow).

    v1 decimals have unbounded integer digits and up to 12 fraction digits, so the default
    28-digit context could round a valid quote. Python's maximum precision keeps every result
    exact; operands that passed ``_decimal`` carry no exponent, so results stay small.
    """
    return localcontext(Context(prec=MAX_PREC, Emax=MAX_EMAX, Emin=MIN_EMIN))


def check_pricebook_locks(bundle):
    """A cost estimate is locked to the bundled build: ``build_id``, then ``build_revision``.

    Whether it cites the bundled pricebook is left to ``check_price_reconciliation``, which,
    like ``check_revision_locks``, compares a record only with the bundled record it names.
    """
    estimate = bundle.get('cost-estimate')
    build = bundle.get('build')
    if not isinstance(estimate, dict) or not isinstance(build, dict):
        return []
    out = []
    if estimate.get('build_id') != build.get('id'):
        out.append(('cost-estimate', '/build_id', f'quotes build {estimate.get("build_id")!r} but the bundled build is {build.get("id")!r}'))
    elif estimate.get('build_revision') != build.get('revision'):
        out.append(('cost-estimate', '/build_revision', 'quote is not locked to the bundled build revision'))
    return out


def check_price_reconciliation(bundle):
    """Each quoted line must reconcile with its pricebook rate and the quote's arithmetic must hold.

    Models contracts/v1/tests/test_contract.py::test_pricebook_and_quote_reconcile and part of
    the pricebook and cost rules in docs/PRICING_AND_GATES.md, for a quote that cites the
    bundled pricebook (``price_reconciliation_gap`` reports any other quote as a coverage gap):
    each line names an enabled build selection and a rate for the same
    catalog item and version, on the same meter, at the same unit price; every amount is in the
    quote currency (v1 defines no exchange-rate policy); ``line.amount = quantity x unit_price``;
    subtotal is the sum of line amounts; total is subtotal plus tax; and a ``complete`` quote
    lists no unpriced selection. Arithmetic is exact. Rate and selection IDs must be unique, so
    a lookup is never ambiguous. The test's billing-class rule is ``check_billing_coverage``.
    Not modelled: rate validity windows, rate uniqueness by item, meter and region, the 30-day
    period and any rounding rule.
    """
    estimate = bundle.get('cost-estimate')
    pricebook = bundle.get('pricebook')
    if not isinstance(estimate, dict) or not isinstance(pricebook, dict):
        return []
    if _id(estimate.get('pricebook_id')) is None or estimate.get('pricebook_id') != pricebook.get('id'):
        return []
    out = []
    rates = {}
    for i, rate in _items(pricebook.get('rates')):
        key = _id(_obj(rate).get('id'))
        if key is None:
            continue
        if key in rates:
            out.append(('pricebook', f'/rates/{i}/id', f'duplicate rate id {key!r}'))
        rates.setdefault(key, _obj(rate))
    build = bundle.get('build')
    selections = None
    if isinstance(build, dict):
        selections = {}
        seen = set()
        for i, sel in _items(build.get('selections')):
            sel = _obj(sel)
            key = _id(sel.get('id'))
            if key is None:
                continue
            if key in seen:
                out.append(('build', f'/selections/{i}/id', f'duplicate selection id {key!r}'))
            seen.add(key)
            if sel.get('enabled') is True:
                selections.setdefault(key, sel)
    currency = estimate.get('currency')

    def money(pointer, value):
        """Decoded amount of a money value, or None; records a failure when it is unusable."""
        value = _obj(value)
        same = value.get('currency') == currency
        if not same:
            out.append(('cost-estimate', f'{pointer}/currency',
                        f'{value.get("currency")!r} differs from the quote currency {currency!r}; v1 defines no exchange-rate policy'))
        amount = _decimal(value.get('amount'))
        if amount is None:
            out.append(('cost-estimate', f'{pointer}/amount', 'amount is not a v1 decimal'))
        return amount if same else None

    with _exact():
        line_sum = Decimal(0)
        sum_known = True
        for i, line in _items(estimate.get('line_items')):
            line = _obj(line)
            at = f'/line_items/{i}'
            sel_id = _id(line.get('selection_id'))
            sel = selections.get(sel_id) if selections is not None and sel_id is not None else None
            if selections is not None and sel is None:
                out.append(('cost-estimate', f'{at}/selection_id', f'unknown or disabled selection {line.get("selection_id")!r}'))
            rate_id = _id(line.get('price_rate_id'))
            rate = rates.get(rate_id) if rate_id is not None else None
            if rate is None:
                out.append(('cost-estimate', f'{at}/price_rate_id', f'no rate {line.get("price_rate_id")!r} in the cited pricebook'))
            else:
                if rate.get('meter') != line.get('meter'):
                    out.append(('cost-estimate', f'{at}/meter', f'quoted on {line.get("meter")!r} but the rate meters {rate.get("meter")!r}'))
                if rate.get('unit_price') != line.get('unit_price'):
                    out.append(('cost-estimate', f'{at}/unit_price', 'unit price differs from the pricebook rate'))
                if sel is not None and (rate.get('catalog_item_id'), rate.get('catalog_item_version')) != (
                        sel.get('catalog_item_id'), sel.get('catalog_item_version')):
                    out.append(('cost-estimate', f'{at}/price_rate_id',
                                f'rate prices {rate.get("catalog_item_id")!r} {rate.get("catalog_item_version")!r}, '
                                f'selection uses {sel.get("catalog_item_id")!r} {sel.get("catalog_item_version")!r}'))
            unit = money(f'{at}/unit_price', line.get('unit_price'))
            amount = money(f'{at}/amount', line.get('amount'))
            quantity = _decimal(line.get('quantity'))
            if quantity is None:
                out.append(('cost-estimate', f'{at}/quantity', 'quantity is not a v1 decimal'))
            if amount is None:
                # An unusable or foreign-currency amount cannot be summed into the subtotal.
                sum_known = False
                continue
            line_sum += amount
            if unit is not None and quantity is not None and amount != quantity * unit:
                out.append(('cost-estimate', f'{at}/amount/amount', f'{amount} is not quantity x unit price = {quantity * unit}'))

        subtotal = money('/subtotal', estimate.get('subtotal'))
        tax = money('/tax', estimate.get('tax'))
        total = money('/total', estimate.get('total'))
        if sum_known and subtotal is not None and subtotal != line_sum:
            out.append(('cost-estimate', '/subtotal/amount', f'{subtotal} is not the sum of line amounts {line_sum}'))
        if subtotal is not None and tax is not None and total is not None and total != subtotal + tax:
            out.append(('cost-estimate', '/total/amount', f'{total} is not subtotal plus tax = {subtotal + tax}'))
    if estimate.get('coverage') == 'complete' and estimate.get('unpriced_selection_ids') != []:
        out.append(('cost-estimate', '/unpriced_selection_ids', 'a complete quote must list no unpriced selection'))
    return out


def price_reconciliation_gap(bundle):
    """Why ``check_price_reconciliation`` compared nothing for this bundle, or None.

    The bundle has one pricebook slot, so a quote that cites another pricebook ID cannot be
    reconciled. That is not evidence that the quote reconciles, so it is reported as a coverage
    gap rather than an accepted read. The reference test would fail it outright; the gap keeps a
    republished pricebook from reading as either compatible or broken.
    """
    estimate = bundle.get('cost-estimate')
    pricebook = bundle.get('pricebook')
    if not isinstance(estimate, dict) or not isinstance(pricebook, dict):
        return None
    if _id(estimate.get('pricebook_id')) is None or estimate.get('pricebook_id') != pricebook.get('id'):
        return (f'the cost estimate cites pricebook {estimate.get("pricebook_id")!r} '
                f'but the bundle carries {pricebook.get("id")!r}')
    return None


def _bundled_catalog(bundle):
    """The bundled catalog snapshot and the build that locks to it, or None for either.

    The bundle has one catalog slot, so a build is compared only with the snapshot its
    ``catalog_snapshot_id`` lock names, as ``check_revision_locks`` does for the ruleset.
    """
    build = bundle.get('build')
    catalog = bundle.get('catalog')
    if not isinstance(build, dict) or not isinstance(catalog, dict):
        return None, None
    if _id(_obj(build.get('locks')).get('catalog_snapshot_id')) != catalog.get('id') or _id(catalog.get('id')) is None:
        return None, build
    return catalog, build


def _catalog_items(catalog):
    """Index unambiguous v1 items and record the first repeat of each duplicate ID."""
    items, duplicates = {}, {}
    for i, item in _items(catalog.get('items')):
        key = _id(_obj(item).get('id'))
        if key is None or key in duplicates:
            continue
        if key in items:
            del items[key]
            duplicates[key] = i
        else:
            items[key] = item
    return items, duplicates


def check_catalog_refs(bundle):
    """Each build selection names an item in the locked catalog snapshot, at the same version and kind.

    Models the catalog half of ``test_build_id_lock_and_relationships`` in the frozen reference
    test. The lock itself is compared by ``catalog_gap``: a build that locks another snapshot ID
    cannot be checked against the one snapshot the bundle holds.
    """
    catalog, build = _bundled_catalog(bundle)
    if catalog is None:
        return []
    items, duplicates = _catalog_items(catalog)
    out = [('catalog', f'/items/{i}/id', f'duplicate catalog item id {key!r}')
           for key, i in duplicates.items()]
    for i, sel in _items(build.get('selections')):
        sel = _obj(sel)
        ref = _id(sel.get('catalog_item_id'))
        if ref in duplicates:
            continue
        item = items.get(ref)
        if item is None:
            out.append(('build', f'/selections/{i}/catalog_item_id', f'{sel.get("catalog_item_id")!r} is not in catalog {catalog.get("id")!r}'))
            continue
        if sel.get('catalog_item_version') != item.get('version'):
            out.append(('build', f'/selections/{i}/catalog_item_version',
                        f'selects {ref} at {sel.get("catalog_item_version")!r} but the catalog has {item.get("version")!r}'))
        if sel.get('kind') != item.get('kind'):
            out.append(('build', f'/selections/{i}/kind', f'selection kind {sel.get("kind")!r} but {ref} is a {item.get("kind")!r}'))
    return out


def check_billing_coverage(bundle):
    """A ``complete`` quote of the bundled build bills every enabled metered selection, and no
    enabled selection has billing class ``unknown``.

    Models the billing-class rule in ``test_pricebook_and_quote_reconcile``: the reference test
    looks up each enabled selection's catalog item, so a selection whose item is missing from
    the snapshot fails here too. A quote of another build is left to ``check_pricebook_locks``.
    """
    catalog, build = _bundled_catalog(bundle)
    estimate = bundle.get('cost-estimate')
    if catalog is None or not isinstance(estimate, dict) or estimate.get('coverage') != 'complete':
        return []
    if (estimate.get('build_id'), estimate.get('build_revision')) != (build.get('id'), build.get('revision')):
        return []
    items, _ = _catalog_items(catalog)
    billed = {_id(_obj(line).get('selection_id')) for _, line in _items(estimate.get('line_items'))} - {None}
    out = []
    for i, sel in _items(build.get('selections')):
        sel = _obj(sel)
        if sel.get('enabled') is not True:
            continue
        ref = _id(sel.get('catalog_item_id'))
        item = items.get(ref)
        if item is None:
            out.append(('build', f'/selections/{i}/catalog_item_id', f'no unique catalog item {sel.get("catalog_item_id")!r} gives a billing class'))
            continue
        billing = item.get('billing_class')
        if billing == 'metered' and _id(sel.get('id')) not in billed:
            out.append(('cost-estimate', '/line_items', f'metered selection {sel.get("id")!r} ({ref}) has no line in a complete quote'))
        elif billing == 'unknown':
            out.append(('cost-estimate', '/coverage', f'selection {sel.get("id")!r} ({ref}) has billing class unknown, so the quote cannot be complete'))
    return out


def catalog_gap(bundle):
    """Why the catalog checks compared nothing for this bundle, or None.

    Like a quote that cites another pricebook, a build that locks another catalog snapshot ID
    cannot be compared with the one snapshot the bundle holds, so it is a coverage gap.
    """
    build = bundle.get('build')
    catalog = bundle.get('catalog')
    if not isinstance(build, dict) or not isinstance(catalog, dict):
        return None
    lock = _obj(build.get('locks')).get('catalog_snapshot_id')
    if _id(lock) is None or lock != catalog.get('id'):
        return f'the build locks catalog {lock!r} but the bundle carries {catalog.get("id")!r}'
    return None


# Evidence a deployment manifest cites by ID: (manifest member, bundle kind, label).
MANIFEST_EVIDENCE = (
    ('quality_run_id', 'quality-evaluation-run', 'quality run'),
    ('cost_estimate_id', 'cost-estimate', 'cost estimate'),
    ('resource_estimate_id', 'resource-estimate', 'resource estimate'),
    ('compatibility_report_id', 'evaluation-report', 'compatibility report'),
)

# What a compatibility report was evaluated against: (report member, source, source member).
# The reference evaluator copies the catalog snapshot and dependency graph from the build's locks
# and the ruleset pair from the ruleset it ran, so a report that names another snapshot, graph or
# ruleset is not this build's. A build whose ruleset lock disagrees with the ruleset is
# ``revision-locks``, which runs beside this check.
REPORT_LOCKS = (
    ('catalog_snapshot_id', 'build locks', 'catalog_snapshot_id'),
    ('ruleset_id', 'ruleset', 'id'),
    ('ruleset_version', 'ruleset', 'version'),
    ('dependency_graph_id', 'build locks', 'dependency_graph_id'),
    ('dependency_graph_revision', 'build locks', 'dependency_graph_revision'),
)

# The bundled records a report's build-lock pins must name: (build lock member, bundle kind,
# member of that record). When the build locks another one, the bundled report was not
# evaluated for this build state and the bundle cannot hold the one that was.
REPORT_SOURCES = (
    ('catalog_snapshot_id', 'catalog', 'id'),
    ('dependency_graph_id', 'dependency-graph', 'id'),
    ('dependency_graph_revision', 'dependency-graph', 'revision'),
)


def _report_source_gap(bundle, build):
    """Why the bundled report cannot be compared with this build's locks, or None."""
    locks = _obj(build.get('locks'))
    for lock, kind, member in REPORT_SOURCES:
        record = bundle.get(kind)
        if isinstance(record, dict) and locks.get(lock) != record.get(member):
            return (f'the build locks {lock} {locks.get(lock)!r} but the bundled {kind} is '
                    f'{record.get(member)!r}, which leaves its compatibility report out of the bundle')
    return None


# Summary member for each finding outcome, as the reference evaluator counts them.
REPORT_SUMMARY = (('passed', 'pass'), ('failed', 'fail'), ('unknown', 'unknown'), ('skipped', 'skipped'))

# Cited evidence whose build lock another check on the same consumer already reports: the
# cost estimate's lock is ``pricebook-locks``, so ``manifest-evidence`` does not report it twice.
LOCKED_ELSEWHERE = {'cost-estimate': 'pricebook-locks'}


def _manifest_for_build(bundle):
    """The bundled deployment manifest and build when the manifest is locked to that build revision.

    Returns ``(None, None)`` otherwise; ``check_manifest_evidence`` reports the broken lock itself.
    """
    manifest = bundle.get('deployment-manifest')
    build = bundle.get('build')
    if not isinstance(manifest, dict) or not isinstance(build, dict):
        return None, None
    if (manifest.get('build_id'), manifest.get('build_revision')) != (build.get('id'), build.get('revision')):
        return None, None
    return manifest, build


def _selection_kinds(build):
    return {_id(_obj(s).get('id')): _obj(s).get('kind') for _, s in _items(build.get('selections'))
            if _id(_obj(s).get('id')) is not None}


def check_manifest_evidence(bundle):
    """A deployment manifest and the evidence it cites apply to one build revision.

    Models ``test_deployment_manifest_evidence_ids_match`` in the frozen reference test and the
    PRICING_AND_GATES.md rule that a manifest references the same ``build_id`` and
    ``build_revision`` as its quality, cost and resource evidence and its target selection:
    the manifest is locked to the bundled build; its ``deployment_target_selection_id`` is a
    ``deployment_target`` selection of that build; each cited quality run, resource estimate and
    compatibility report that the bundle holds is locked to the same build revision (the cost
    estimate's lock is ``pricebook-locks``, which runs beside this check on the same consumer);
    the cited quality run's ``evaluation_suite_selection_id`` is an ``evaluation_suite``
    selection of that build; and the cited compatibility report is the one the reference
    evaluator would emit for that build (``check_report``). Evidence cited by another ID is
    ``manifest_gap``. Not modelled: the approval rules a deployment service applies before
    ``approved`` or ``deployed``.
    """
    manifest = bundle.get('deployment-manifest')
    build = bundle.get('build')
    if not isinstance(manifest, dict) or not isinstance(build, dict):
        return []
    if manifest.get('build_id') != build.get('id'):
        return [('deployment-manifest', '/build_id',
                 f'manifest for build {manifest.get("build_id")!r} but the bundled build is {build.get("id")!r}')]
    if manifest.get('build_revision') != build.get('revision'):
        return [('deployment-manifest', '/build_revision', 'manifest is not locked to the bundled build revision')]
    kinds = _selection_kinds(build)
    out = []
    target = manifest.get('deployment_target_selection_id')
    if kinds.get(_id(target)) != 'deployment_target':
        out.append(('deployment-manifest', '/deployment_target_selection_id',
                    f'{target!r} is not a deployment_target selection of the bundled build'))
    lock = (build.get('id'), build.get('revision'))
    for member, kind, label in MANIFEST_EVIDENCE:
        if kind in LOCKED_ELSEWHERE:
            continue
        record = bundle.get(kind)
        if not isinstance(record, dict) or _id(manifest.get(member)) is None or manifest.get(member) != record.get('id'):
            continue
        if (record.get('build_id'), record.get('build_revision')) != lock:
            out.append((kind, '/build_revision', f'the manifest cites this {label}, but it is not locked to the manifest build revision'))
    run = bundle.get('quality-evaluation-run')
    if isinstance(run, dict) and _id(manifest.get('quality_run_id')) is not None and manifest.get('quality_run_id') == run.get('id'):
        suite = run.get('evaluation_suite_selection_id')
        if kinds.get(_id(suite)) != 'evaluation_suite':
            out.append(('quality-evaluation-run', '/evaluation_suite_selection_id',
                        f'{suite!r} is not an evaluation_suite selection of the bundled build'))
    report = bundle.get('evaluation-report')
    if (isinstance(report, dict) and _id(manifest.get('compatibility_report_id')) is not None
            and manifest.get('compatibility_report_id') == report.get('id')
            and (report.get('build_id'), report.get('build_revision')) == lock
            and _report_source_gap(bundle, build) is None):
        out += check_report(report, build, bundle.get('ruleset'))
    return out


def check_report(report, build, ruleset):
    """A compatibility report agrees with the build it was evaluated for.

    Models the reference evaluator (``reference/evaluate.py``), which the frozen reference test
    runs in ``test_cross_tier_fixture_evaluates``: the report copies the build's catalog snapshot
    and dependency graph locks and the bundled ruleset's ID and version; each finding names only
    enabled selections of that build (the evaluator's active selections); the summary counts the findings by outcome; and ``result`` is ``invalid`` when an error-severity
    finding fails, else ``indeterminate`` when any finding is unknown, else ``valid``. Not
    modelled: re-running the rules, and ``deployment_readiness``, which also depends on each
    rule's ``on_unknown`` and the build policy.
    """
    out = []
    active = {_id(_obj(sel).get('id')) for _, sel in _items(build.get('selections'))
              if _obj(sel).get('enabled') is True and _id(_obj(sel).get('id')) is not None}
    sources = {'build locks': _obj(build.get('locks')), 'ruleset': _obj(ruleset)}
    for member, source, key in REPORT_LOCKS:
        want = sources[source].get(key)
        if report.get(member) != want:
            out.append(('evaluation-report', f'/{member}',
                        f'report evaluated against {report.get(member)!r}, not {want!r} from the {source}'))
    findings = [_obj(f) for _, f in _items(report.get('findings'))]
    for i, finding in enumerate(findings):
        for j, sid in _items(finding.get('selection_ids')):
            if _id(sid) is None or sid not in active:
                out.append(('evaluation-report', f'/findings/{i}/selection_ids/{j}',
                            f'{sid!r} is not an enabled selection of the bundled build'))
    summary = _obj(report.get('summary'))
    for member, outcome in REPORT_SUMMARY:
        counted = sum(f.get('outcome') == outcome for f in findings)
        if summary.get(member) != counted:
            out.append(('evaluation-report', f'/summary/{member}',
                        f'summary says {summary.get(member)!r} but {counted} findings are {outcome}'))
    if any(f.get('outcome') == 'fail' and f.get('severity') == 'error' for f in findings):
        result = 'invalid'
    elif any(f.get('outcome') == 'unknown' for f in findings):
        result = 'indeterminate'
    else:
        result = 'valid'
    if report.get('result') != result:
        out.append(('evaluation-report', '/result', f'result is {report.get("result")!r} but the findings give {result!r}'))
    return out


def manifest_gap(bundle):
    """Why the manifest check could not compare some cited evidence, or None.

    The bundle has one slot per kind, so a manifest of the bundled build that cites a quality
    run, cost estimate, resource estimate or compatibility report by another ID cannot be
    checked against it, and evidence the bundle does not hold at all cannot be checked either.
    Like a quote of another pricebook, that is a coverage gap, not an accepted read. So is a
    cited report when the build locks another catalog snapshot or
    dependency graph than the bundled one: the report for that build state is not in the bundle.
    """
    manifest, build = _manifest_for_build(bundle)
    if manifest is None:
        return None
    for member, kind, label in MANIFEST_EVIDENCE:
        record = bundle.get(kind)
        if not isinstance(record, dict):
            return f'the manifest cites {label} {manifest.get(member)!r} but the bundle holds no {label}'
        if _id(manifest.get(member)) is None or manifest.get(member) != record.get('id'):
            return f'the manifest cites {label} {manifest.get(member)!r} but the bundle carries {record.get("id")!r}'
    if isinstance(bundle.get('evaluation-report'), dict):
        return _report_source_gap(bundle, build)
    return None


# Checks that can find nothing to compare; each returns the reason, or None.
DOMAIN_GAPS = {
    'price-reconciliation': price_reconciliation_gap,
    'catalog-refs': catalog_gap,
    'billing-coverage': catalog_gap,
    'manifest-evidence': manifest_gap,
}


DOMAIN_CHECKS = {
    'selection-refs': check_selection_refs,
    'revision-locks': check_revision_locks,
    'metric-units': check_metric_units,
    'expected-quantities': check_expected_quantities,
    'pricebook-locks': check_pricebook_locks,
    'price-reconciliation': check_price_reconciliation,
    'catalog-refs': check_catalog_refs,
    'billing-coverage': check_billing_coverage,
    'manifest-evidence': check_manifest_evidence,
}


def bundle_gaps(consumer, bundle, direction):
    """One line for each of the consumer's domain checks that compared nothing in this bundle."""
    out = []
    for name in consumer['domain_checks']:
        reason = DOMAIN_GAPS[name](bundle) if name in DOMAIN_GAPS else None
        if reason:
            out.append(f'{consumer["id"]}: {reason}, so {name} compared nothing ({direction})')
    return out


def run_domain(checks, bundle, expectations):
    failures = []
    for name in checks:
        found = (check_expected_quantities(bundle, expectations) if name == 'expected-quantities'
                 else DOMAIN_CHECKS[name](bundle))
        for kind, pointer, message in found:
            failures.append({'failure_type': 'domain', 'check': name, 'kind': kind,
                             'instance_path': pointer, 'message': message})
    return failures


# ---------------------------------------------------------------- corpus loading

def load_json(path, code='fixture-unavailable'):
    try:
        return json.loads(Path(path).read_text())
    except FileNotFoundError:
        raise SetupError(code, f'missing {shown(path)}')
    except OSError as exc:
        raise SetupError(code, f'unreadable {shown(path)}: {exc.strerror or exc!r}')
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise SetupError(code, f'unreadable JSON {shown(path)}: {exc}')


def verify_baseline(baseline_dir, expected):
    """The frozen baseline must match its import manifest and the corpus pin."""
    manifest_path = Path(baseline_dir) / 'IMPORT_MANIFEST.json'
    if not manifest_path.is_file():
        raise SetupError('baseline-unavailable', f'missing {shown(manifest_path)}')
    data = manifest_path.read_bytes()
    try:
        manifest = json.loads(data)
        files, version = manifest['files'], manifest['contract_version']
    except (json.JSONDecodeError, UnicodeDecodeError, KeyError, TypeError) as exc:
        raise SetupError('baseline-not-frozen', f'unreadable IMPORT_MANIFEST.json: {exc!r}')
    for item in files:
        path = Path(baseline_dir) / item['path']
        if not path.is_file() or sha256_bytes(path.read_bytes()) != item['sha256']:
            raise SetupError('baseline-not-frozen', f'{item["path"]} differs from IMPORT_MANIFEST.json')
    observed = {
        'version': version,
        'manifest_sha256': sha256_bytes(data),
        'schemas_sha256': tree_digest(baseline_dir, 'schemas'),
    }
    for key, value in observed.items():
        if expected.get(key) != value:
            raise SetupError('baseline-not-frozen', f'baseline {key} is {value}, corpus records {expected.get(key)}')
    return observed


def load_schemas(directory):
    schemas = {}
    for path in sorted(p for p in Path(directory).glob('*.schema.json') if p.is_file()):
        schemas[path.name] = load_json(path, 'invalid-candidate')
    if not schemas:
        raise SetupError('invalid-candidate', f'no *.schema.json under {shown(directory)}')
    for name, schema in schemas.items():
        try:
            Draft202012Validator.check_schema(schema)
        except SchemaError as exc:
            raise SetupError('invalid-candidate', f'{name}: {exc.message}')
    return schemas


def load_schema_files(directory):
    """Bytes of every file under ``directory`` that is not a top-level ``*.schema.json``.

    These files (such as ``component-registry.json``) are part of the frozen schema digest
    but are not JSON Schemas the checker evaluates, so a change to one is never covered.
    """
    base = Path(directory)
    return {p.relative_to(base).as_posix(): p.read_bytes()
            for p in sorted(base.rglob('*'))
            if p.is_file() and not (p.parent == base and p.name.endswith('.schema.json'))}


def resolve_records(corpus, baseline_dir):
    """Materialise every corpus record (pinned example or patched derivative)."""
    records = {}
    for entry in corpus['records']:
        if 'source' in entry:
            path = Path(baseline_dir) / entry['source']
            if not path.is_file():
                raise SetupError('fixture-unavailable', f'record {entry["id"]}: missing {entry["source"]}')
            data = path.read_bytes()
            if sha256_bytes(data) != entry['sha256']:
                raise SetupError('fixture-unavailable', f'record {entry["id"]}: {entry["source"]} does not match its pinned sha256')
            try:
                doc = json.loads(data)
            except (json.JSONDecodeError, UnicodeDecodeError) as exc:
                raise SetupError('fixture-unavailable', f'record {entry["id"]}: unreadable JSON: {exc}')
        else:
            if entry.get('base') not in records:
                raise SetupError('fixture-unavailable', f'record {entry["id"]}: unknown base {entry.get("base")!r}')
            try:
                doc = apply_patch(records[entry['base']]['doc'], entry.get('patches', []))
            except (KeyError, IndexError, ValueError) as exc:
                raise SetupError('fixture-unavailable', f'record {entry["id"]}: patch failed: {exc}')
        base = records.get(entry.get('base'), {})
        records[entry['id']] = {
            'id': entry['id'],
            'kind': entry['kind'],
            'schema': entry['schema'],
            'doc': doc,
            'expected_quantities': entry.get('expected_quantities', base.get('expected_quantities', {})),
        }
    return records


def check_fixtures(corpus, records, baseline_schemas):
    """Every baseline record must pass the strict v1 reader and every domain check in its bundle."""
    strict = Reader('baseline-strict', baseline_schemas, 'strict')
    expectations = {}
    for rec in records.values():
        expectations.update(rec['expected_quantities'])
    for rec in records.values():
        fails = strict.validate(rec['schema'], rec['doc'])
        fails += run_domain(sorted(DOMAIN_CHECKS), bundle_with(corpus, records, {rec['kind']: rec['doc']}), expectations)
        if fails:
            raise SetupError('fixture-invalid', f'baseline record {rec["id"]}: {fails[0]["message"]}')


def bundle_with(corpus, records, substitutions):
    base_ids = corpus['bundles'][corpus['default_bundle']]
    bundle = {kind: records[rid]['doc'] for kind, rid in base_ids.items()}
    bundle.update(substitutions)
    return bundle


def check_pin(consumer, baseline):
    pin = consumer.get('pin') or {}
    for key in ('manifest_sha256', 'schemas_sha256'):
        if pin.get(key) != baseline[key]:
            return {'code': 'stale-pin', 'consumer': consumer['id'],
                    'detail': f'pinned {key} {pin.get(key)} differs from baseline {baseline[key]}'}
    return None


# ---------------------------------------------------------------- coverage

def _unescape(token):
    return token.replace('~1', '/').replace('~0', '~')


def _ref_node(ref, own_file):
    """The ``(file, $defs entry or None)`` node a ``$ref`` depends on."""
    target, _, fragment = ref.partition('#')
    file = target.rsplit('/', 1)[-1] or own_file
    parts = fragment[1:].split('/') if fragment.startswith('/') else []
    if len(parts) >= 2 and parts[0] == '$defs':
        return (file, _unescape(parts[1]))
    return (file, None)


def _refs(node, own_file):
    found = set()
    if isinstance(node, dict):
        ref = node.get('$ref')
        if isinstance(ref, str):
            found.add(_ref_node(ref, own_file))
        for value in node.values():
            found |= _refs(value, own_file)
    elif isinstance(node, list):
        for value in node:
            found |= _refs(value, own_file)
    return found


def schema_nodes(schemas):
    """Split each schema file into its root (everything but ``$defs``) and one node per ``$defs`` entry.

    Returns ``(contents, edges)``. A ``$defs`` entry also depends on its file's root, which
    carries the ``$id`` and dialect that every reference into the file resolves through.
    """
    contents, edges = {}, {}
    for name, schema in schemas.items():
        if not isinstance(schema, dict):
            contents[(name, None)] = schema
            edges[(name, None)] = set()
            continue
        root = {k: v for k, v in schema.items() if k != '$defs'}
        contents[(name, None)] = root
        edges[(name, None)] = _refs(root, name)
        defs = schema.get('$defs')
        for key, value in (defs.items() if isinstance(defs, dict) else ()):
            contents[(name, key)] = value
            edges[(name, key)] = _refs(value, name) | {(name, None)}
    return contents, edges


def node_closure(edges, start):
    """Nodes reachable from ``start`` through ``$ref`` (including ``start``)."""
    seen, todo = set(), [start]
    while todo:
        node = todo.pop()
        if node in seen:
            continue
        seen.add(node)
        todo.extend(edges.get(node, ()))
    return seen


def node_label(node):
    name, key = node
    return name if key is None else f'{name}#/$defs/{key}'


def _json_equal(a, b):
    """JSON Schema equality: booleans are distinct from numbers, recursively; 1 equals 1.0."""
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_json_equal(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_json_equal(x, y) for x, y in zip(a, b))
    if isinstance(a, (dict, list)) or isinstance(b, (dict, list)):
        return False
    return a == b


def changed_nodes(baseline_schemas, candidate_schemas):
    """Schema roots and ``$defs`` entries whose content differs between baseline and candidate."""
    base, _ = schema_nodes(baseline_schemas)
    cand, _ = schema_nodes(candidate_schemas)
    return sorted(
        (n for n in set(base) | set(cand) if n not in base or n not in cand or not _json_equal(base[n], cand[n])),
        key=lambda n: (n[0], n[1] or ''))


def uncovered_changes(baseline_schemas, candidate_schemas, record_schemas, output_schemas):
    """Changed schema nodes that some schema using them leaves unexercised in D1 or D2.

    A change counts as exercised in a direction only when every schema document that reaches
    it through ``$ref``, in the baseline or the candidate, is itself read in that direction.
    So a change to ``common.schema.json#/$defs/money`` stays a gap while no cost estimate or
    pricebook is read, even though exercised schemas reference other parts of that file.
    """
    users = {}
    for schemas in (baseline_schemas, candidate_schemas):
        _, edges = schema_nodes(schemas)
        for root in schemas:
            for node in node_closure(edges, (root, None)):
                users.setdefault(node, set()).add(root)
    base_nodes, _ = schema_nodes(baseline_schemas)
    gaps = []
    for node in changed_nodes(baseline_schemas, candidate_schemas):
        who = users.get(node, set())
        if not who and node in base_nodes:
            # Still exported contract surface: a consumer outside this corpus may reference it.
            gaps.append(f'{node_label(node)}: no schema reads this definition, so no record or output exercises the change')
            continue
        for direction, exercised, what in ((D1, set(record_schemas), 'baseline record'),
                                           (D2, set(output_schemas), 'candidate output')):
            unread = sorted(who - exercised)
            if unread:
                gaps.append(f'{node_label(node)}: no {what} reads {", ".join(unread)} ({direction})')
    return gaps


ANNOTATIONS = {'title', 'description', '$comment', 'examples', 'default', 'deprecated', 'readOnly',
               'writeOnly', '$id', '$schema', '$anchor', 'contentMediaType', 'contentEncoding'}
LOWER_BOUNDS = ('minimum', 'exclusiveMinimum', 'minLength', 'minItems', 'minProperties', 'minContains')
UPPER_BOUNDS = ('maximum', 'exclusiveMaximum', 'maxLength', 'maxItems', 'maxProperties', 'maxContains')
SCHEMA_MAPS = ('properties', 'patternProperties', '$defs', 'dependentSchemas')
SUBSCHEMAS = ('items', 'additionalProperties', 'unevaluatedProperties', 'unevaluatedItems', 'contains',
              'propertyNames', 'not', 'if', 'then', 'else')
SCHEMA_LISTS = ('allOf', 'anyOf', 'oneOf', 'prefixItems')


def _types(value):
    if value is None:
        return None
    types = {value} if isinstance(value, str) else set(value) if isinstance(value, list) else {repr(value)}
    if 'number' in types:
        types.add('integer')
    return types


def _pattern_allows(patterns, name):
    """Whether a baseline ``patternProperties`` key already lets ``name`` through a closed object."""
    for pattern in (patterns if isinstance(patterns, dict) else {}):
        try:
            if re.search(pattern, name):
                return True
        except re.error:
            return True  # An unreadable pattern might match; stay conservative.
    return False


def _narrowings(base, cand, path):
    """Changes that can make the candidate reject a document the baseline accepts.

    Conservative: anything not known to keep or widen the accepted set is reported.
    """
    if _json_equal(base, cand):
        return []
    if cand is False:
        return [f'{path or "/"}: now rejects every value']
    if cand is True or base is False:
        return []
    if not isinstance(cand, dict):
        return [f'{path or "/"}: changed to a non-schema value']
    if base is True or not isinstance(base, dict):
        base = {}
    out = []
    for key in sorted(set(base) | set(cand)):
        b, c = base.get(key), cand.get(key)
        here = f'{path}/{key}'
        if ((key in base) == (key in cand) and _json_equal(b, c)) or key in ANNOTATIONS:
            continue
        if key == 'enum':
            if c is None:
                continue
            removed = [v for v in (b or []) if not any(_json_equal(v, w) for w in c)] if b is not None else None
            if removed is None:
                out.append(f'{here}: enum added')
            elif removed:
                out.append(f'{here}: removed {", ".join(json.dumps(v) for v in removed)}')
        elif key == 'const':
            if key in cand:
                out.append(f'{here}: const {"added" if key not in base else "changed"}')
        elif key == 'type':
            bt, ct = _types(b), _types(c)
            if ct is not None and (bt is None or not bt <= ct):
                out.append(f'{here}: type narrowed from {json.dumps(b)} to {json.dumps(c)}')
        elif key == 'required':
            added = sorted(set(c or []) - set(b or []))
            if added:
                out.append(f'{here}: now requires {", ".join(added)}')
        elif key in LOWER_BOUNDS + UPPER_BOUNDS:
            if c is None:
                continue
            tighter = b is None or (c > b if key in LOWER_BOUNDS else c < b)
            if tighter:
                out.append(f'{here}: {"added" if b is None else "tightened"} to {c}')
        elif key in ('pattern', 'format', 'multipleOf', 'dependentRequired', '$ref', '$dynamicRef'):
            if c is not None:
                out.append(f'{here}: {"added" if b is None else "changed"}')
        elif key == 'uniqueItems':
            if c is True:
                out.append(f'{here}: now true')
        elif key in SCHEMA_MAPS:
            bm, cm = b if isinstance(b, dict) else {}, c if isinstance(c, dict) else {}
            for name in sorted(set(bm) | set(cm)):
                sub = f'{here}/{name}'
                if name not in cm:
                    if key == 'properties':
                        # additionalProperties: false then rejects records that carry it.
                        if cand.get('additionalProperties', True) is not True:
                            out.append(f'{sub}: property removed')
                    elif key != 'dependentSchemas':
                        out.append(f'{sub}: removed')
                elif name not in bm:
                    if key in ('patternProperties', 'dependentSchemas'):
                        out.append(f'{sub}: added')
                    elif key == 'properties' and cm[name] != {} and cm[name] is not True and (
                            (base.get('additionalProperties') is not False and base.get('unevaluatedProperties') is not False)
                            or _pattern_allows(base.get('patternProperties'), name)):
                        # Unless the baseline rejected unknown members outright, a document could already
                        # carry this member with any value (an open object, or one whose rules sit behind
                        # a $ref or in additionalProperties), so the new rule can reject it.
                        out.append(f'{sub}: new property constrains a member v1 already allows')
                else:
                    out += _narrowings(bm[name], cm[name], sub)
        elif key in ('not', 'if'):
            # Widening either can narrow what the parent accepts, so any change counts.
            if key in cand:
                out.append(f'{here}: {"added" if b is None else "changed"}')
        elif key in SUBSCHEMAS:
            if c is None:
                continue
            if b is None and key in ('additionalProperties', 'items', 'unevaluatedProperties', 'unevaluatedItems',
                                     'propertyNames'):
                b = True
            if b is None:
                out.append(f'{here}: added')
            else:
                out += _narrowings(b, c, here)
        elif key in SCHEMA_LISTS:
            if c is None:
                continue
            if key != 'oneOf' and isinstance(b, list) and isinstance(c, list) and len(b) == len(c):
                # oneOf is excluded: widening one branch into overlap with another narrows it.
                for i, (bi, ci) in enumerate(zip(b, c)):
                    out += _narrowings(bi, ci, f'{here}/{i}')
            else:
                out.append(f'{here}: {"added" if b is None else "changed"}')
        else:
            out.append(f'{here}: changed')
    return out


def narrowing_changes(baseline_schemas, candidate_schemas):
    """Schema-level narrowings as ``(file, pointer, text)``, whether or not any record hits them."""
    out = []
    for name in sorted(set(baseline_schemas) | set(candidate_schemas)):
        if name not in candidate_schemas:
            out.append((name, '', f'{name}: removed'))
        elif name in baseline_schemas:
            for n in _narrowings(baseline_schemas[name], candidate_schemas[name], ''):
                pointer = n.split(': ', 1)[0]
                out.append((name, '' if pointer == '/' else pointer, f'{name}#{n}'))
    return out


def _enclosing(pointer):
    """The schema object a narrowing at ``pointer`` belongs to."""
    parts = pointer.split('/')[:-1]
    if len(parts) > 1 and parts[-1] in SCHEMA_MAPS + SCHEMA_LISTS:
        parts = parts[:-1]
    return '/'.join(parts)


def _member(pointer):
    """The member name a pointer's last segment names, unescaped."""
    return pointer.rsplit('/', 1)[-1].replace('~1', '/').replace('~0', '~')


def shown_by(narrowing, failed_cells):
    """Whether a failing D1 cell rejected a baseline record because of this narrowing itself.

    The failure has to sit at the narrowed keyword or subschema, not merely on the same object:
    otherwise a declared break (such as a new required member its migration adds) would vouch
    for an unrelated rule beside it that the migration does not cover.
    """
    file, pointer, text = narrowing
    failures = [f for cell in failed_cells for f in cell['failures']]

    def at(failure):
        fail_file, _, fail_pointer = failure.get('schema_path', '').partition('#')
        return fail_file, '/' + fail_pointer.lstrip('/')

    if text.endswith(': property removed'):
        # A removed member of a closed object fails at that object's additionalProperties or
        # unevaluatedProperties, and the message names the member.
        where, member = _enclosing(pointer), _member(pointer)
        keywords = {f'{where}/additionalProperties', f'{where}/unevaluatedProperties'}
        return any(at(f) in {(file, k) for k in keywords} and repr(member) in f.get('message', '')
                   for f in failures)
    if ': now requires ' in text:
        # Every newly required member needs its own failing record, or a migrated one would
        # vouch for another added beside it.
        members = text.split(': now requires ', 1)[1].split(', ')
        return all(any(at(f) == (file, pointer) and f"{m!r} is a required property" in f.get('message', '')
                       for f in failures) for m in members)
    for failure in failures:
        fail_file, fail_pointer = at(failure)
        if fail_file == file and (fail_pointer == (pointer or '/') or fail_pointer.startswith(pointer + '/')):
            return True
    return False


# ---------------------------------------------------------------- evaluation

def evaluate_candidate(corpus, candidate, baseline_schemas, records, consumers, baseline, baseline_files=None):
    cells = []
    expectations = {}
    for rec in records.values():
        expectations.update(rec['expected_quantities'])

    # Candidate schema set.
    if 'schemas' in candidate:
        cand_schemas = candidate['schemas']
    else:
        cand_schemas = copy.deepcopy(baseline_schemas)
        for patch in candidate.get('schema_patches', []):
            if patch['file'] not in cand_schemas:
                raise SetupError('invalid-candidate', f'{candidate["id"]}: no schema {patch["file"]}')
            try:
                cand_schemas[patch['file']] = apply_patch(cand_schemas[patch['file']], patch['ops'])
            except (KeyError, IndexError, ValueError) as exc:
                raise SetupError('invalid-candidate', f'{candidate["id"]}: schema patch failed: {exc}')
        for name, schema in cand_schemas.items():
            try:
                Draft202012Validator.check_schema(schema)
            except SchemaError as exc:
                raise SetupError('invalid-candidate', f'{candidate["id"]}: {name}: {exc.message}')

    # Candidate outputs.
    outputs = []
    for out in candidate.get('outputs', []):
        if 'doc' in out:
            doc = out['doc']
        else:
            if out.get('base') not in records:
                raise SetupError('fixture-unavailable', f'{candidate["id"]}/{out["id"]}: unknown base {out.get("base")!r}')
            try:
                doc = apply_patch(records[out['base']]['doc'], out.get('patches', []))
            except (KeyError, IndexError, ValueError) as exc:
                raise SetupError('invalid-candidate', f'{candidate["id"]}/{out["id"]}: patch failed: {exc}')
        outputs.append({'id': out['id'], 'kind': out['kind'], 'schema': out['schema'], 'doc': doc})
    kinds = [o['kind'] for o in outputs]
    duplicates = sorted({k for k in kinds if kinds.count(k) > 1})
    if duplicates:
        # The domain bundle has one slot per kind, so a second output would hide the first.
        raise SetupError('invalid-candidate', f'{candidate["id"]}: more than one output of kind {", ".join(duplicates)}; '
                                              'give each its own candidate')

    cand_producer = Reader('candidate-producer', cand_schemas, 'producer')
    cand_strict = Reader('candidate-strict', cand_schemas, 'strict')
    cand_tolerant = Reader('candidate-tolerant', cand_schemas, 'tolerant')

    # Producer self-check: the candidate's own validator must accept its outputs, including
    # outputs outside the corpus kinds whose schema the package names.
    checked = outputs + [o for o in candidate.get('extra_outputs', []) if o['schema'] in cand_schemas]
    for out in checked:
        fails = cand_producer.validate(out['schema'], out['doc'])
        if fails:
            raise SetupError('invalid-candidate', f'{candidate["id"]}/{out["id"]} fails its own producer validator: {fails[0]["message"]}')

    def cell(direction, consumer, revision, reader, fixture, schema_file, failures, domain=False):
        cells.append({
            'direction': direction,
            'consumer': consumer,
            'consumer_revision': revision,
            'reader': reader,
            'fixture': fixture,
            'schema': schema_file,
            'expected': 'accept',
            'observed': 'reject' if failures else 'accept',
            'failures': failures,
            'domain': domain,
        })

    candidate_rev = candidate.get('version', 'candidate')
    baseline_rev = baseline['version']

    # D1: established inputs read by the candidate validator (producer and strict-format readers).
    for rec in records.values():
        for reader in (cand_producer, cand_strict):
            cell(D1, reader.name, candidate_rev, reader.behaviour, rec['id'], rec['schema'],
                 reader.validate(rec['schema'], rec['doc']))

    # D2: candidate outputs read by each enrolled consumer at its pinned baseline.
    v1_readers = {}
    domain_gaps = []
    out_bundle = bundle_with(corpus, records, {o['kind']: o['doc'] for o in outputs})
    # The stored records alone, with no output substituted: an output must not fill a slot the
    # baseline bundle leaves empty and so hide that the stored records could not be checked.
    base_bundle = bundle_with(corpus, records, {})
    for consumer in consumers:
        if not consumer.get('enrolled'):
            continue
        if consumer.get('domain_checks'):
            domain_gaps += bundle_gaps(consumer, base_bundle, D1)
        behaviour = consumer['reader']
        reader = v1_readers.setdefault(behaviour, Reader(consumer['id'], baseline_schemas, behaviour))
        revision = (consumer.get('pin') or {}).get('commit', baseline_rev)
        for out in outputs:
            cell(D2, consumer['id'], revision, behaviour, out['id'], out['schema'],
                 reader.validate(out['schema'], out['doc']))
        if consumer.get('domain_checks') and outputs:
            cell(D2, consumer['id'], revision, behaviour, candidate['id'] + ':bundle', None,
                 run_domain(consumer['domain_checks'], out_bundle, expectations), domain=True)
            domain_gaps += bundle_gaps(consumer, out_bundle, D2)

    failed = [c for c in cells if c['observed'] != c['expected']]
    # What producer-only validation would report: the jsonschema producer readers, no strict
    # formats and no domain behaviour.
    producer_only = 'incompatible' if any(c['reader'] == 'producer' and not c['domain'] for c in failed) else 'compatible'

    migration_result = None
    migration = candidate.get('migration')
    if migration:
        migration_cells = []
        migrated_docs = {}
        for rec in records.values():
            ops = migration.get('ops', {}).get(rec['kind'], [])
            try:
                migrated = apply_patch(rec['doc'], ops)
            except (KeyError, IndexError, ValueError) as exc:
                raise SetupError('invalid-candidate', f'{candidate["id"]}: migration failed on {rec["id"]}: {exc}')
            migrated_docs[rec['id']] = migrated
            for reader in (cand_strict, cand_tolerant):
                fails = reader.validate(rec['schema'], migrated)
                migration_cells.append({'direction': D3_OLD, 'reader': reader.name, 'fixture': rec['id'],
                                        'observed': 'reject' if fails else 'accept', 'failures': fails})
        for out in outputs:
            for reader in (cand_strict, cand_tolerant):
                fails = reader.validate(out['schema'], out['doc'])
                migration_cells.append({'direction': D3_NEW, 'reader': reader.name, 'fixture': out['id'],
                                        'observed': 'reject' if fails else 'accept', 'failures': fails})
        domain_consumers = [c for c in consumers if c.get('enrolled') and c.get('domain_checks')]
        base_ids = corpus['bundles'][corpus['default_bundle']]
        migrated_bundle = {kind: migrated_docs[rid] for kind, rid in base_ids.items()}
        for consumer in domain_consumers:
            for direction, bundle in ((D3_OLD, migrated_bundle), (D3_NEW, out_bundle)):
                fails = run_domain(consumer['domain_checks'], bundle, expectations)
                domain_cell = {'direction': direction, 'reader': consumer['id'] + ':domain',
                         'fixture': candidate['id'] + ':bundle',
                         'observed': 'reject' if fails else 'accept', 'failures': fails}
                # A check that compared nothing in either bundle leaves the migration unshown, so
                # the cell carries the gap and the migration does not pass. The candidate outputs
                # were already gap-checked in D2, so only the migrated records add to the report.
                gaps = bundle_gaps(consumer, bundle, direction)
                if gaps:
                    domain_cell['gaps'] = gaps
                    if bundle is migrated_bundle:
                        domain_gaps += gaps
                migration_cells.append(domain_cell)
        migration_result = {
            'description': migration.get('description', ''),
            'passed': all(c['observed'] == 'accept' and not c.get('gaps') for c in migration_cells),
            'cells': migration_cells,
        }

    failing_readers = sorted({c['consumer'] for c in failed})
    affected = sorted({c['consumer'] for c in failed if c['direction'] == D2})
    if not failed:
        classification = 'compatible'
    elif candidate.get('breaking') and migration_result and not any(
            c['observed'] == 'reject' for c in migration_result['cells']):
        # A migration that only has coverage gaps has not failed: the gaps below make the
        # candidate unverified, while migration.passed stays false.
        classification = 'intentionally-breaking-with-migration'
    else:
        classification = 'incompatible'

    # A verdict needs evidence: every change must be exercised in both directions and every
    # enrolled consumer must have read at least one candidate output. A detected incompatibility
    # stands on its own; anything that would otherwise pass becomes unverified.
    gaps = uncovered_changes(baseline_schemas, cand_schemas,
                             sorted({r['schema'] for r in records.values()}),
                             sorted({o['schema'] for o in outputs}))
    # A narrowing no stored record happens to hit would still reject records outside the corpus.
    # Only a D1 failure at the same schema object shows it; an unrelated failure, such as the
    # rename a declared break migrates, does not vouch for it.
    d1_failed = [c for c in failed if c['direction'] == D1]
    gaps += [f'{n[2]}: narrows what v1 records may contain, and no baseline record shows the effect ({D1})'
             for n in narrowing_changes(baseline_schemas, cand_schemas) if not shown_by(n, d1_failed)]
    baseline_files = baseline_files or {}
    cand_files = candidate.get('schema_files', baseline_files)
    gaps += [f'{name}: changed, and the checker does not evaluate this file'
             for name in sorted(set(baseline_files) | set(cand_files))
             if baseline_files.get(name) != cand_files.get(name)]
    schemas_changed = bool(gaps) or not _json_equal(cand_schemas, baseline_schemas)
    # A domain check that found nothing to compare is no evidence of a passing read.
    gaps += domain_gaps
    exercised = {c['consumer'] for c in cells if c['direction'] == D2}
    gaps += [f'{c["id"]}: no candidate output was read ({D2})'
             for c in consumers if c.get('enrolled') and c['id'] not in exercised]
    ignored = candidate.get('ignored_outputs', [])
    # Ignored outputs whose schema the package has were producer-checked above, and per-definition
    # coverage already fails any change their schemas reach. Only outputs with no schema at all
    # stay unchecked, so only they keep a schema change from reading as compatible.
    unchecked = [o['id'].split(':', 1)[-1] for o in candidate.get('extra_outputs', []) if o['schema'] not in cand_schemas]
    if schemas_changed and unchecked:
        gaps.append('outputs not checked against any schema in the package: ' + ', '.join(unchecked))
    setup = None
    if gaps and classification != 'incompatible':
        classification = 'unverified'
        setup = {'code': 'uncovered-change', 'detail': '; '.join(gaps)}

    return {
        'id': candidate['id'],
        'description': candidate.get('description', ''),
        'version_pair': f'{baseline_rev} -> {candidate_rev}',
        'classification': classification,
        'producer_only': producer_only,
        'affected_consumers': affected,
        'failing_readers': failing_readers,
        'failing_directions': sorted({c['direction'] for c in failed}),
        'failure_types': sorted({f['failure_type'] for c in failed for f in c['failures']}),
        'migration': migration_result,
        'coverage_gaps': gaps,
        'ignored_outputs': ignored,
        **({'setup': setup} if setup else {}),
        'cells': cells,
    }


def run(corpus_path=DEFAULT_CORPUS, baseline_dir=DEFAULT_BASELINE, candidate_ids=None, candidate_dir=None):
    """Return the evidence document. Setup problems are reported, never classified as compatible."""
    corpus_path = Path(corpus_path)
    report = {
        'tool': 'scripts/check_contract_compatibility.py',
        'corpus': None,
        'baseline': None,
        'consumers': [],
        'diagnostics': [],
        'candidates': [],
    }
    try:
        corpus_bytes = corpus_path.read_bytes()
    except FileNotFoundError:
        report['diagnostics'].append({'code': 'fixture-unavailable', 'detail': f'missing {shown(corpus_path)}'})
        return report
    try:
        corpus = json.loads(corpus_bytes)
        report['corpus'] = {'path': corpus_path.name, 'version': corpus['corpus_version'], 'sha256': sha256_bytes(corpus_bytes)}
    except (json.JSONDecodeError, UnicodeDecodeError, KeyError, TypeError) as exc:
        report['diagnostics'].append({'code': 'fixture-invalid', 'detail': f'unreadable corpus: {exc!r}'})
        return report
    try:
        return _run(report, corpus, baseline_dir, candidate_ids, candidate_dir)
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        report['diagnostics'].append({'code': 'fixture-invalid', 'detail': f'corpus is missing or has a malformed field: {exc!r}'})
        return report


def _run(report, corpus, baseline_dir, candidate_ids, candidate_dir):
    try:
        baseline = verify_baseline(baseline_dir, corpus['baseline'])
        report['baseline'] = dict(baseline, path=corpus['baseline']['path'], commit=corpus['baseline']['commit'])
        baseline_schemas = load_schemas(Path(baseline_dir) / 'schemas')
        baseline_files = load_schema_files(Path(baseline_dir) / 'schemas')
        records = resolve_records(corpus, baseline_dir)
        check_fixtures(corpus, records, baseline_schemas)
    except SetupError as exc:
        report['diagnostics'].append({'code': exc.code, 'detail': exc.detail})
        return report

    consumers = []
    for consumer in corpus['consumers']:
        consumer = dict(consumer)
        status = 'enrolled' if consumer.get('enrolled') else 'unsupported'
        if consumer.get('enrolled'):
            stale = check_pin(consumer, baseline)
            if stale:
                report['diagnostics'].append(stale)
                consumer['enrolled'] = False
                status = 'unverified (stale pin)'
        consumers.append(consumer)
        report['consumers'].append({'id': consumer['id'], 'status': status, 'reader': consumer.get('reader'),
                                    'models': consumer.get('models'), 'revision': (consumer.get('pin') or {}).get('commit'),
                                    'owner': consumer.get('owner'), 'note': consumer.get('note')})
    stale_pins = any(d['code'] == 'stale-pin' for d in report['diagnostics'])

    if candidate_dir is not None:
        try:
            candidates = [load_candidate_dir(candidate_dir)]
        except SetupError as exc:
            report['diagnostics'].append({'code': exc.code, 'detail': exc.detail})
            return report
    else:
        candidates = [c for c in corpus['candidates'] if not candidate_ids or c['id'] in candidate_ids]
        unknown = set(candidate_ids or ()) - {c['id'] for c in candidates}
        for cid in sorted(unknown):
            report['diagnostics'].append({'code': 'fixture-unavailable', 'detail': f'unknown candidate {cid}'})
        if not candidates and not unknown:
            report['diagnostics'].append({'code': 'fixture-invalid', 'detail': 'the corpus has no candidates to evaluate'})

    for candidate in candidates:
        try:
            result = evaluate_candidate(corpus, candidate, baseline_schemas, records, consumers, baseline, baseline_files)
        except Exception as exc:  # noqa: BLE001 - every failure here is a setup problem, never a verdict
            code, detail = ((exc.code, exc.detail) if isinstance(exc, SetupError)
                            else ('invalid-candidate', f'candidate could not be evaluated: {exc!r}'))
            result = {'id': candidate.get('id', '?'), 'description': candidate.get('description', ''),
                      'classification': 'unverified', 'setup': {'code': code, 'detail': detail},
                      'cells': []}
        if stale_pins and result['classification'] == 'compatible':
            # A consumer we could not exercise never contributes to a compatible verdict.
            result['classification'] = 'unverified'
            result['setup'] = {'code': 'stale-pin', 'detail': 'an enrolled consumer pin is stale'}
        result['expected_classification'] = candidate.get('expected_classification')
        report['candidates'].append(result)
    return report


def load_candidate_dir(directory):
    directory = Path(directory)
    schemas = load_schemas(directory / 'schemas')
    files = load_schema_files(directory / 'schemas')
    outputs = []
    extra = []
    ignored = []
    examples = directory / 'examples'
    for path in sorted(p for p in examples.glob('*.json') if p.is_file()) if examples.is_dir() else []:
        doc = load_json(path, 'invalid-candidate')
        schema = SAMPLE_SCHEMAS.get(path.name)
        if schema is None:
            ignored.append(path.name)
            extra.append({'id': f'candidate:{path.name}', 'kind': path.stem,
                          'schema': f'{path.stem}.schema.json', 'doc': doc})
            continue
        outputs.append({'id': f'candidate:{path.name}', 'kind': path.stem, 'schema': schema, 'doc': doc})
    manifest = directory / 'IMPORT_MANIFEST.json'
    version = 'candidate'
    if manifest.is_file():
        data = load_json(manifest, 'invalid-candidate')
        version = data.get('contract_version', 'candidate') if isinstance(data, dict) else 'candidate'
    return {'id': f'dir:{directory.name}', 'description': f'staged candidate package {directory.name}',
            'version': version, 'schemas': schemas, 'schema_files': files, 'outputs': outputs,
            'extra_outputs': extra, 'ignored_outputs': ignored}


SAMPLE_SCHEMAS = {
    'build.json': 'build.schema.json',
    'event.json': 'event.schema.json',
    'resource-estimate.json': 'resource-estimate.schema.json',
    'ruleset.json': 'ruleset.schema.json',
    'dependency-graph.json': 'dependency-graph.schema.json',
    'cost-estimate.json': 'cost-estimate.schema.json',
    'pricebook.json': 'pricebook.schema.json',
    'catalog.json': 'catalog-snapshot.schema.json',
    'deployment-manifest.json': 'deployment-manifest.schema.json',
    'quality-evaluation-run.json': 'quality-evaluation-run.schema.json',
    'evaluation-report.json': 'evaluation-report.schema.json',
}


# ---------------------------------------------------------------- output

def exit_status(report, candidate_dir=None):
    # Any setup problem (including a stale pin or an unexercised change) is exit 2, even when
    # the resulting classification happens to match the corpus expectation.
    if report['baseline'] is None or report['diagnostics'] or any(c.get('setup') for c in report['candidates']):
        return 2
    if candidate_dir is not None:
        return 0 if report['candidates'][0]['classification'] == 'compatible' else 1
    return 0 if all(c['classification'] == c.get('expected_classification') for c in report['candidates']) else 1


def render_summary(report):
    lines = []
    if report['baseline']:
        b = report['baseline']
        lines.append(f'Baseline {b["path"]} {b["version"]} (manifest {b["manifest_sha256"][:12]}, schemas {b["schemas_sha256"][:12]})')
    for consumer in report['consumers']:
        lines.append(f'Consumer {consumer["id"]}: {consumer["status"]}')
    for diag in report['diagnostics']:
        lines.append(f'SETUP {diag["code"]}: {diag["detail"]}')
    lines.append('')
    lines.append('| Candidate | Version pair | Classification | Expected | Producer-only | Failing directions | Affected consumers | Failure types |')
    lines.append('| --- | --- | --- | --- | --- | --- | --- | --- |')
    for c in report['candidates']:
        lines.append('| {id} | {vp} | {cls} | {exp} | {po} | {dirs} | {aff} | {ft} |'.format(
            id=c['id'], vp=c.get('version_pair', ''), cls=c['classification'],
            exp=c.get('expected_classification') or '-', po=c.get('producer_only', '-'),
            dirs=', '.join(c.get('failing_directions', [])) or '-',
            aff=', '.join(c.get('affected_consumers', [])) or '-',
            ft=', '.join(c.get('failure_types', [])) or (c['setup']['code'] if c.get('setup') else '-')))
    for c in report['candidates']:
        for cell in c.get('cells', []):
            if cell['observed'] == cell['expected']:
                continue
            first = cell['failures'][0]
            lines.append(f'- {c["id"]} [{cell["direction"]}] {cell["consumer"]}@{cell["consumer_revision"]} '
                         f'{cell["fixture"]}: {first["failure_type"]} at {first["instance_path"]}'
                         f'{" (" + first["schema_path"] + ")" if "schema_path" in first else ""}: {first["message"]}')
        if c.get('setup'):
            lines.append(f'- {c["id"]} SETUP {c["setup"]["code"]}: {c["setup"]["detail"]}')
    return '\n'.join(lines)


EXIT_MEANINGS = {
    0: 'Every result matches its expectation, or the staged candidate is compatible.',
    1: 'At least one result differs from its expectation, or the staged candidate is not compatible.',
    2: 'A setup problem was reported (stale pin, missing or invalid fixture, unexercised change). '
       'No result from this run counts as compatible evidence.',
}


SOURCE_FIELDS = (
    ('revision', 'Research revision under review'),
    ('base_revision', 'Merged into base'),
    ('tested_revision', 'Tested commit'),
    ('tested_tree', 'Tested tree'),
)


def render_job_summary(report, status):
    """Markdown for a CI job summary: the outcome first, then the same matrix as stdout."""
    counts = {}
    for c in report['candidates']:
        counts[c['classification']] = counts.get(c['classification'], 0) + 1
    lines = ['## Contract compatibility (advisory)', '',
             f'Exit {status}: {EXIT_MEANINGS[status]}', '']
    source = report.get('source', {})
    for key, label in SOURCE_FIELDS:
        if key in source:
            lines.append(f'- {label}: `{source[key]}`')
    lines.append('- Classifications: ' + (', '.join(f'{k} {counts[k]}' for k in CLASSIFICATIONS if k in counts) or 'none'))
    lines.append('')
    lines.append('Advisory only: this job is not a required check. The consumer readers are Python models; '
                 'the real website decoder, generated types and `tsc` are not run here (#590), '
                 'so website results stay unverified. The full evidence is the `compatibility-evidence` artifact.')
    lines.append('')
    # The stdout header lines (baseline, consumers, setup) become list items so Markdown keeps them apart.
    body = render_summary(report).split('\n')
    split = body.index('') if '' in body else 0
    lines.extend(f'- {line}' for line in body[:split])
    lines.extend(body[split:])
    return '\n'.join(lines) + '\n'


def object_id(value):
    if not re.fullmatch(r'[0-9a-f]{40}', value):
        raise argparse.ArgumentTypeError('expected a full 40-character lowercase SHA')
    return value


def source_record(args, parser):
    """The checkout provenance, or None. Every field needs the head, and the checked-out commit
    and its tree go together. A base is only meaningful for a test merge; without one the
    checked-out commit is the head itself (a push run)."""
    if (args.tested_revision is None) != (args.tested_tree is None):
        parser.error('--tested-revision and --tested-tree must be given together')
    if args.base_revision and not args.tested_revision:
        parser.error('--base-revision needs --tested-revision and --tested-tree')
    if (args.tested_revision or args.base_revision) and not args.source_revision:
        parser.error('--base-revision, --tested-revision and --tested-tree need --source-revision')
    if args.tested_revision and not args.base_revision and args.tested_revision != args.source_revision:
        parser.error('without --base-revision the tested commit must be the --source-revision itself')
    if not args.source_revision:
        return None
    source = {'revision': args.source_revision}
    for key in ('base_revision', 'tested_revision', 'tested_tree'):
        if getattr(args, key):
            source[key] = getattr(args, key)
    return source


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--corpus', type=Path, default=DEFAULT_CORPUS)
    parser.add_argument('--baseline', type=Path, default=DEFAULT_BASELINE)
    parser.add_argument('--candidate', action='append', dest='candidates', help='candidate id from the corpus (repeatable)')
    parser.add_argument('--candidate-dir', type=Path, help='staged candidate package with schemas/ and optional examples/')
    parser.add_argument('--json', type=Path, help='write the evidence document here')
    parser.add_argument('--summary', type=Path, help='append a Markdown job summary here (e.g. $GITHUB_STEP_SUMMARY)')
    parser.add_argument('--source-revision', type=object_id,
                        help='full commit SHA under review (a pull request head), recorded as source.revision')
    parser.add_argument('--base-revision', type=object_id,
                        help='for a test merge: the base commit it merged into, recorded as source.base_revision')
    parser.add_argument('--tested-revision', type=object_id,
                        help='the commit actually checked out (a test merge on a pull request), recorded as source.tested_revision')
    parser.add_argument('--tested-tree', type=object_id,
                        help='the tree of that commit, recorded as source.tested_tree')
    args = parser.parse_args(argv)
    source = source_record(args, parser)
    report = run(args.corpus, args.baseline, args.candidates, args.candidate_dir)
    if source:
        report['source'] = source
    status = exit_status(report, args.candidate_dir)
    if args.json:
        args.json.write_text(json.dumps(report, indent=2, sort_keys=True) + '\n')
    if args.summary:
        with args.summary.open('a', encoding='utf-8') as handle:
            handle.write(render_job_summary(report, status))
    print(render_summary(report))
    return status


if __name__ == '__main__':
    sys.exit(main())
