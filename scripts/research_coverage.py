"""Reproduce bounded repository coverage counts, not evidence acceptance."""
import argparse
from collections import Counter
import hashlib
import json
import sys
from pathlib import Path

from validate_research import intake_json

ROOT = Path(__file__).resolve().parents[1]
STATUSES = ('Exercised', 'Documented', 'Unsupported', 'Unknown')


def nonblank_text(value):
    return isinstance(value, str) and bool(value.strip())


def record_ids(rows, label, *, nonempty=False):
    if not isinstance(rows, list) or (nonempty and not rows):
        raise ValueError(f'{label} must be {"a nonempty" if nonempty else "an"} array')
    ids = []
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or not nonblank_text(row.get('id')):
            raise ValueError(f'{label} rows must be objects with nonblank string IDs')
        identity = row['id']
        if identity in seen:
            raise ValueError(f'duplicate {label} ID: {identity!r}')
        seen.add(identity)
        ids.append(identity)
    return ids


def proposal_paths(root, folder):
    directory = root / folder
    if not directory.is_dir():
        raise ValueError(f'{folder}: expected an existing proposal directory')
    return sorted(directory.rglob('*.json'))


def snapshot(root):
    inputs = {}

    def read(path):
        raw = (root / path).read_bytes()
        inputs[path] = hashlib.sha256(raw).hexdigest()
        return intake_json(raw.decode('utf-8'))

    kinds = read('contracts/v1/schemas/component-registry.json')['kinds']
    if not isinstance(kinds, dict) or not kinds:
        raise ValueError('kinds must be a nonempty mapping')
    for kind, definition in kinds.items():
        if not nonblank_text(kind):
            raise ValueError('kind names must be nonblank strings')
        if (not isinstance(definition, dict) or
                any(not nonblank_text(definition.get(field))
                    for field in ('tier', 'cardinality', 'activation', 'notes'))):
            raise ValueError(f'{kind}: kind definition requires nonblank tier, cardinality, activation and notes')
    counts = dict.fromkeys(kinds, 0)
    for path in proposal_paths(root, 'catalog/proposals'):
        item = read(path.relative_to(root).as_posix())
        if item['kind'] not in counts:
            raise ValueError(f'{path.name}: unknown catalog kind')
        counts[item['kind']] += 1

    pricebooks = rates = 0
    for path in proposal_paths(root, 'pricing/proposals'):
        book = read(path.relative_to(root).as_posix())
        record_ids(book['rates'], f'{path.name}: rate')
        pricebooks += 1
        rates += len(book['rates'])

    competitors = read('research/market/competitors.json')
    product_ids = record_ids(competitors, 'market product', nonempty=True)
    features = read('research/market/features.json')
    feature_ids = features['definitions']
    if not isinstance(feature_ids, dict) or not feature_ids:
        raise ValueError('feature definitions must be a nonempty mapping')
    if any(not nonblank_text(key) or not nonblank_text(description)
           for key, description in feature_ids.items()):
        raise ValueError('feature definitions require nonblank string IDs and descriptions')
    expected = {(product, feature) for product in product_ids for feature in feature_ids}
    observed = set()
    totals = Counter(dict.fromkeys(STATUSES, 0))
    for cell in features['cells']:
        pair = (cell['product_id'], cell['feature'])
        if pair not in expected or pair in observed:
            raise ValueError(f'unknown or duplicate market cell: {pair}')
        status = cell['status']
        if status not in STATUSES:
            raise ValueError(f'unknown market status: {status!r}')
        observed.add(pair)
        totals[status] += 1
    if observed != expected:
        raise ValueError('missing market cells; coverage denominator is incomplete')

    return {
        'format': 'research-coverage-snapshot-v1',
        'scope': 'Local proposal files and recorded market cells only; not all AI resources.',
        'catalog': {
            'canonical_kind_count': len(kinds),
            'proposal_count': sum(counts.values()),
            'kinds_with_proposals': sum(value > 0 for value in counts.values()),
            'proposals_by_kind': counts,
        },
        'pricing': {'pricebook_count': pricebooks, 'rate_count': rates},
        'market': {
            'product_count': len(product_ids),
            'feature_count': len(feature_ids),
            'cell_count': len(observed),
            'cells_by_status': dict(totals),
        },
        'unmeasured': [
            'Global ecosystem denominator and deduplicated entity coverage',
            'Claim accuracy, independent measurements and current source freshness',
            'Receiving-owner review, per-use publication eligibility and website delivery',
        ],
        'input_sha256': dict(sorted(inputs.items())),
    }


def render(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + '\n'


def changed_inputs(recorded, current):
    """Name input paths whose recorded hash was added, removed or changed."""
    if not isinstance(recorded, dict):
        return []
    return sorted(path for path in recorded.keys() | current.keys()
                  if recorded.get(path) != current.get(path))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    destination = parser.add_mutually_exclusive_group()
    destination.add_argument('--output', type=Path, help='write the snapshot as UTF-8 with LF line endings')
    destination.add_argument('--check', type=Path, help='fail if this snapshot differs from current inputs')
    args = parser.parse_args(argv)
    try:
        current = snapshot(ROOT)
        output = render(current)
        data = output.encode('utf-8')
        if args.check:
            committed = args.check.read_bytes()
            if committed != data:
                try:
                    recorded = json.loads(committed).get('input_sha256')
                except (ValueError, AttributeError):
                    recorded = None
                paths = changed_inputs(recorded, current['input_sha256'])
                shown = ', '.join(paths[:10])
                more = f' and {len(paths) - 10} more' if len(paths) > 10 else ''
                detail = f'; changed inputs: {shown}{more}' if paths else ''
                raise ValueError('coverage snapshot differs; regenerate and review '
                                 f'input changes{detail}')
            print('Coverage snapshot matches local inputs; evidence acceptance is unmeasured.')
        elif args.output:
            args.output.write_bytes(data)
        elif hasattr(sys.stdout, 'buffer'):
            sys.stdout.buffer.write(data)
        else:
            sys.stdout.write(output)
    except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
        parser.exit(1, f'Coverage error: {exc}\n')


if __name__ == '__main__':
    main()
