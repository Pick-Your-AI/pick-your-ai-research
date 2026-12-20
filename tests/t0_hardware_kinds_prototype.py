"""Research prototype for hardware-kinds/0.1.0: chip, module and system.

Unaccepted proposal. It validates items, evaluates one explicit placement, and projects
what contracts/v1 can represent. It reads no vendor data and is not a capacity estimator.
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / 'research/T0-configuration/hardware-kinds/v0.1.0.schema.json'
CHILD_KINDS = {'chip_ref': 'chip', 'module_ref': 'module'}

# contracts/v1 spec_accelerator enums. A value without a v1 equivalent is withheld, never 'other'.
V1_TYPES = {'gpu', 'tpu', 'npu', 'cpu'}
V1_BACKENDS = {'cuda', 'rocm', 'oneapi', 'metal', 'tpu', 'cpu'}
V1_PRECISIONS = ('fp32', 'tf32', 'bf16', 'fp16', 'fp8', 'int8', 'int4')


def schema_errors(item) -> list[str]:
    validator = Draft202012Validator(json.loads(SCHEMA_PATH.read_text(encoding='utf-8')), format_checker=FormatChecker())
    return sorted(f"/{'/'.join(map(str, e.absolute_path))}: {e.message}" for e in validator.iter_errors(item))


# ---------- catalog checks a JSON Schema cannot express ----------
def catalog_errors(items: list[dict]) -> list[str]:
    """Schema errors first; cross-record checks run only on a catalog that has the right shape."""
    errors = [f"{item.get('id') if isinstance(item, dict) else item!r}: {e}" for item in items for e in schema_errors(item)]
    if errors:
        return errors
    by_id, aliases = {}, {}
    for item in items:
        if item['id'] in by_id:
            errors.append(f"{item['id']}: duplicate id")
        by_id[item['id']] = item
        for alias in item.get('aliases', []):
            key = (alias['scheme'], alias['value'])
            if key in aliases:
                errors.append(f"{item['id']}: alias {alias['value']} already belongs to {aliases[key]}")
            aliases[key] = item['id']
    for item in items:
        spec = item['spec']
        for field, key in (('components', 'component_id'), ('processing_units', 'processing_unit_id'), ('memory_pools', 'pool_id')):
            seen = [x[key] for x in spec.get(field, [])]
            errors += [f"{item['id']}: duplicate {key} {x}" for x in sorted({x for x in seen if seen.count(x) > 1})]
        for component in spec.get('components', []):
            for field, kind in CHILD_KINDS.items():
                if field in component and by_id.get(component[field], {}).get('kind') != kind:
                    errors.append(f"{item['id']}: {field} {component[field]} does not resolve to a {kind}")
        for unit in spec.get('processing_units', []):
            if 'precisions' in unit:
                extra = {t['precision'] for t in unit.get('throughput', [])} - set(unit['precisions']) - {'unspecified'}
                errors += [f"{item['id']}: throughput for unlisted precision {p}" for p in sorted(extra)]
    if errors:
        return errors
    for item in items:
        units, _ = expand(by_id, item['id'])
        for pool in item['spec'].get('memory_pools', []):
            largest = pool.get('capacity_gb') or max(pool.get('capacity_options_gb', [0])) or None
            names = [a['processing_unit'] for a in pool['access']]
            errors += [f"{item['id']}: pool {pool['pool_id']} lists {n} twice" for n in sorted({n for n in names if names.count(n) > 1})]
            for access in pool['access']:
                if access['processing_unit'] not in units:
                    errors.append(f"{item['id']}: pool {pool['pool_id']} names missing processing unit {access['processing_unit']}")
                if largest is not None and access.get('max_addressable_gb', 0) > largest:
                    errors.append(f"{item['id']}: {access['processing_unit']} cannot address more than pool {pool['pool_id']} holds")
    return errors


def expand(by_id: dict, item_id: str, prefix: str = '') -> tuple[dict, dict]:
    """All processing units and pools of one item, keyed by path. Each physical part appears exactly once."""
    spec = by_id[item_id]['spec']
    units = {prefix + e['processing_unit_id']: e for e in spec.get('processing_units', [])}
    pools = {}
    for component in spec.get('components', []):
        child = component.get('chip_ref') or component.get('module_ref')
        child_units, child_pools = expand(by_id, child, f"{prefix}{component['component_id']}.")
        units.update(child_units)
        pools.update(child_pools)
    for pool in spec.get('memory_pools', []):
        pools[prefix + pool['pool_id']] = {
            **pool, 'limits': {prefix + a['processing_unit']: a.get('max_addressable_gb') for a in pool['access']}}
    return units, pools


# ---------- evaluation ----------
def gb(value, name: str) -> Decimal:
    if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
        raise ValueError(f'{name} must be a number')
    try:
        number = Decimal(str(value))
    except InvalidOperation:
        raise ValueError(f'{name} must be a number') from None
    if not number.is_finite() or number < 0:
        raise ValueError(f'{name} must be finite and not negative')
    return number


def membership(wanted: set, listed) -> str:
    """Absence from a list is unknown, not a failure: no list here is marked complete (CD-3)."""
    return 'unknown' if listed is None or not wanted & set(listed) else 'pass'


def evaluate(items: list[dict], plan: dict) -> dict:
    """Check one explicit placement plan.

    plan: hardware_id; runtime_backends; precision; required_gb;
          charges [{pool, processing_unit, gb}]  each stored byte range once, as in CD-2;
          reserved_gb {pool: gb}        memory already in use, stated per pool (0 is explicit);
          pool_capacity_gb {pool: gb}   the chosen size where a pool has capacity options.
    """
    problems = catalog_errors(items)
    if problems:
        raise ValueError('invalid catalog: ' + '; '.join(problems))
    by_id = {i['id']: i for i in items}
    units, pools = expand(by_id, plan['hardware_id'])
    reserved, chosen = plan.get('reserved_gb', {}), plan.get('pool_capacity_gb', {})
    charges = [(c['pool'], c['processing_unit'], gb(c['gb'], 'charge')) for c in plan['charges']]
    if not charges:
        raise ValueError('a plan needs at least one charge')
    for name in sorted({p for p, _, _ in charges} | set(reserved) | set(chosen)):
        if name not in pools:
            raise ValueError(f'unknown pool {name}')
    for pool, unit, _ in charges:
        if unit not in units:
            raise ValueError(f'unknown processing unit {unit}')
    findings = []

    def add(rule, subject, outcome, why):
        findings.append({'rule': rule, 'subject': subject, 'outcome': outcome, 'why': why})

    for path in sorted({e for _, e, _ in charges}):
        unit = units[path]
        add('processing_unit.backend', path, membership(set(plan['runtime_backends']), unit.get('backends')), 'a shared backend must be listed')
        add('processing_unit.precision', path, membership({plan['precision']}, unit.get('precisions')), 'the precision must be listed')

    placed = sum((amount for _, _, amount in charges), Decimal(0))
    required = gb(plan['required_gb'], 'required_gb')
    add('memory.placed', plan['hardware_id'], 'pass' if placed >= required else 'fail', f'{placed} GB placed, {required} GB required')

    for name in sorted({p for p, _, _ in charges}):
        pool = pools[name]
        used = sum((a for p, _, a in charges if p == name), Decimal(0))
        options = pool.get('capacity_options_gb')
        if name in chosen:
            size = gb(chosen[name], 'pool_capacity_gb')
            allowed = options if options else [pool.get('capacity_gb')]
            if size not in {Decimal(str(x)) for x in allowed if x is not None}:
                raise ValueError(f'{name} is not offered with {size} GB')
        else:
            size = Decimal(str(pool['capacity_gb'])) if 'capacity_gb' in pool else None
        held = gb(reserved[name], 'reserved_gb') if name in reserved else None
        if size is None:
            outcome = 'unknown'
        elif used + (held or 0) > size:
            outcome = 'fail'
        else:
            outcome = 'unknown' if held is None else 'pass'
        add('memory.pool', name, outcome, f'{used} GB used, {held if held is not None else "unknown"} GB reserved, {size if size is not None else "unknown"} GB capacity')
        for path in sorted({e for p, e, _ in charges if p == name}):
            if path not in pool['limits']:
                add('memory.access', f'{name} <- {path}', 'fail', 'this processing unit has no access to this pool')
                continue
            limit, share = pool['limits'][path], sum((a for p, e, a in charges if p == name and e == path), Decimal(0))
            if limit is not None:
                add('memory.processing_unit_limit', f'{name} <- {path}', 'pass' if share <= Decimal(str(limit)) else 'fail', f'{share} GB of {limit} GB addressable')

    root = by_id[plan['hardware_id']]
    modules = [(root['id'], root)] if root['kind'] == 'module' else [
        (c['component_id'], by_id[c['module_ref']]) for c in root['spec'].get('components', []) if 'module_ref' in c]
    for name, module in modules:
        cooling = module['spec'].get('cooling')
        airflow = root['spec'].get('provides_chassis_airflow') if root['kind'] == 'system' else None
        if cooling is None:
            outcome = 'unknown'
        elif not cooling['requires_chassis_airflow']:
            outcome = 'pass'
        else:
            outcome = {True: 'pass', False: 'fail', None: 'unknown'}[airflow]
        add('module.cooling', name, outcome, 'a module that depends on chassis airflow needs a system that provides it')

    outcomes = {f['outcome'] for f in findings}
    result = 'invalid' if 'fail' in outcomes else 'indeterminate' if 'unknown' in outcomes else 'valid'
    return {'result': result, 'findings': findings}


# ---------- contracts/v1 ----------
def project_v1(items: list[dict], item_id: str) -> dict:
    """A v1 accelerator spec for a module with one processing unit and its own memory, or the reasons it is withheld."""
    by_id = {i['id']: i for i in items}
    item = by_id[item_id]
    units, pools = expand(by_id, item_id)
    legacy = next((a['value'] for a in item.get('aliases', []) if a['scheme'] == 'research.v1_id'), None)
    reasons = []
    if item['kind'] != 'module':
        reasons.append(f"a {item['kind']} is not a v1 accelerator")
    if len(units) != 1:
        reasons.append(f'v1 describes one processing unit, this has {len(units)}')
    if len(pools) != 1 or 'capacity_gb' not in next(iter(pools.values()), {}):
        reasons.append('v1 vram_gb needs one pool with one fixed size')
    if legacy is None:
        reasons.append('no existing v1 id is recorded')
    unit = next(iter(units.values()))
    if unit['type'] not in V1_TYPES:
        reasons.append(f"v1 has no accelerator_type {unit['type']}")
    backends = [b for b in unit.get('backends', []) if b in V1_BACKENDS]
    precisions = [p for p in V1_PRECISIONS if p in unit.get('precisions', [])]
    if not backends:
        reasons.append('v1 cannot name any known backend')
    if not precisions:
        reasons.append('v1 cannot name any known precision')
    if reasons:
        return {'id': legacy, 'spec': None, 'withheld': reasons}
    spec = {'accelerator_type': unit['type'], 'vendor': item['spec']['vendor'], 'model_name': item['spec']['model_name'],
            'vram_gb': next(iter(pools.values()))['capacity_gb'], 'backends': backends, 'precisions': precisions}
    if 'rated_power_w' in item['spec']:
        spec['rated_power_w'] = item['spec']['rated_power_w']
    if item['spec'].get('host_interface', {}).get('bus') == 'pcie':
        spec['interconnect'] = 'pcie'
    return {'id': legacy, 'spec': spec, 'withheld': []}
