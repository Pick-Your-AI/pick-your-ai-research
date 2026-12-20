"""hardware-kinds/0.1.0 research proposal: constraints, evaluation, projection and the v1 gap it closes."""
import copy
import json
from pathlib import Path
import sys
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tests'))
sys.path.insert(0, str(ROOT / 'contracts/v1/reference'))
import t0_hardware_kinds_prototype as hk  # noqa: E402
from evaluate import Evaluator  # noqa: E402
from validate_payload import REGISTRY  # noqa: E402

V1 = ROOT / 'contracts/v1'


def items():
    doc = json.loads((ROOT / 'tests/fixtures/t0-hardware-kinds.json').read_text(encoding='utf-8'))
    return [{**copy.deepcopy(doc['defaults']), **item} for item in doc['items']]


def pick(rows, item_id):
    return next(r for r in rows if r['id'] == item_id)


def plan(hardware_id, charges, required, backends=('vulkan', 'qnn'), precision='fp16', **extra):
    pools = {p for p, _, _ in charges}
    return {'hardware_id': hardware_id, 'runtime_backends': list(backends), 'precision': precision, 'required_gb': required,
            'charges': [{'pool': p, 'processing_unit': e, 'gb': g} for p, e, g in charges],
            'reserved_gb': extra.pop('reserved_gb', {p: 0 for p in pools}), **extra}


class Base(unittest.TestCase):
    def result(self, p, rows=None):
        return hk.evaluate(rows or items(), p)

    def outcome(self, report, rule, subject=None):
        found = {f['outcome'] for f in report['findings'] if f['rule'] == rule and subject in (None, f['subject'])}
        self.assertEqual(len(found), 1, report)
        return found.pop()


class FrozenV1Gap(unittest.TestCase):
    """Pins what the unmodified contract does today. v1 is frozen, so these must stay true."""

    def setUp(self):
        self.load = lambda name: json.loads((V1 / name).read_text(encoding='utf-8'))
        self.build, self.catalog = self.load('examples/build.json'), self.load('examples/catalog.json')

    def v1(self, required, per_device):
        need = self.load('examples/resource-estimate.json')
        for e in need['estimates']:
            e['value'] = str(required if e['metric'] == 'inference.estimated_required_vram_gb' else per_device)
        return Evaluator(self.build, self.catalog, self.load('baseline/core-ruleset.json'),
                         cost_estimate=self.load('examples/cost-estimate.json'), resource_estimate=need).evaluate()

    def row(self, rows, kind):
        return next(r for r in rows if r['kind'] == kind)

    def test_v1_accepts_one_shared_pool_counted_twice(self):
        gpu = self.row(self.catalog['items'], 'accelerator')
        gpu['spec']['vram_gb'] = 32
        self.assertEqual(self.v1(48, 24)['result'], 'invalid')
        npu = copy.deepcopy(gpu)
        npu['id'], npu['spec']['accelerator_type'] = 'cat.accelerator.npu', 'npu'
        self.catalog['items'].append(npu)
        selection = copy.deepcopy(self.row(self.build['selections'], 'accelerator'))
        selection.update(id='sel_npu', role='npu', catalog_item_id=npu['id'])
        self.build['selections'].append(selection)
        self.assertEqual(self.v1(48, 24)['result'], 'valid')

    def test_v1_matches_two_unrelated_other_backends(self):
        for kind in ('accelerator', 'inference_engine', 'training_framework'):
            self.row(self.catalog['items'], kind)['spec']['backends'] = ['other']
        rule = next(f for f in self.v1(20, 20)['findings'] if f['rule_id'] == 'rule.engine.accelerator.backend')
        self.assertEqual(rule['outcome'], 'pass')

    def test_v1_requires_an_accelerator_for_self_hosting(self):
        self.build['selections'] = [s for s in self.build['selections'] if s['kind'] != 'accelerator']
        failed = {f['rule_id'] for f in self.v1(20, 20)['findings'] if f['outcome'] == 'fail'}
        self.assertIn('rule.selfhost.requires.infrastructure', failed)


class Schema(unittest.TestCase):
    def test_schema_is_valid_and_every_fixture_passes(self):
        Draft202012Validator.check_schema(json.loads(hk.SCHEMA_PATH.read_text(encoding='utf-8')))
        self.assertEqual(hk.catalog_errors(items()), [])

    def test_every_object_is_closed(self):
        def walk(node, where):
            if isinstance(node, dict):
                if 'properties' in node and node.get('type') == 'object':
                    self.assertIs(node.get('additionalProperties'), False, where)
                for key, value in node.items():
                    walk(value, f'{where}/{key}')
            elif isinstance(node, list):
                for i, value in enumerate(node):
                    walk(value, f'{where}/{i}')
        walk(json.loads(hk.SCHEMA_PATH.read_text(encoding='utf-8')), '')

    def test_rejected_shapes(self):
        soc, card, pc = 'fixture.chip.soc', 'fixture.module.gpu-axial', 'fixture.system.mini-pc'
        usb = 'fixture.module.usb-npu'
        cases = {
            'retired kind': (card, lambda i: i.update(kind='accelerator')),
            'flat vram field': (card, lambda i: i['spec'].update(vram_gb=24)),
            'unknown top-level field': (card, lambda i: i.update(note='x')),
            'chip without processing units': (soc, lambda i: i['spec'].update(processing_units=[])),
            'catch-all backend': (soc, lambda i: i['spec']['processing_units'][0].update(backends=['other'])),
            'empty list instead of absent': (soc, lambda i: i['spec']['processing_units'][0].update(backends=[])),
            'integer rate in TFLOPS': (card.replace('module.gpu-axial', 'chip.gpu'), lambda i: i['spec']['processing_units'][0]['throughput'][0].update(precision='int8')),
            'blank architecture': (soc, lambda i: i['spec']['processing_units'][0].update(architecture=' ')),
            'architecture on a module': (card, lambda i: i['spec'].update(architecture='X')),
            'zero capacity': (pc, lambda i: i['spec']['memory_pools'][0].update(capacity_gb=0)),
            'fixed and optional capacity': (pc, lambda i: i['spec']['memory_pools'][0].update(capacity_options_gb=[32, 64])),
            'one capacity option': ('fixture.system.phone', lambda i: i['spec']['memory_pools'][0].update(capacity_options_gb=[12])),
            'pool nobody can use': (pc, lambda i: i['spec']['memory_pools'][0].update(access=[])),
            'fan card needing chassis airflow': (card, lambda i: i['spec']['cooling'].update(requires_chassis_airflow=True)),
            'passive card silent on airflow': (card, lambda i: i['spec'].update(cooling={'style': 'passive'})),
            'USB stick on PCIe': (usb, lambda i: i['spec'].update(host_interface={'bus': 'pcie'})),
            'slot width on a USB stick': (usb, lambda i: i['spec'].update(slot_width=1)),
            'component that is chip and module': (pc, lambda i: i['spec']['components'][0].update(module_ref=card)),
            'component that is neither': (pc, lambda i: i['spec']['components'][0].pop('chip_ref')),
            'module inside a module': (card, lambda i: i['spec']['components'][0].update(module_ref=usb)),
            'unverified without a source': (card, lambda i: i['provenance'][0].update(verification_status='unverified')),
            'date without a time': (card, lambda i: i.update(updated_at='2026-12-19')),
        }
        for name, (item_id, change) in cases.items():
            with self.subTest(name):
                item = pick(items(), item_id)
                self.assertEqual(hk.schema_errors(item), [])
                change(item)
                self.assertNotEqual(hk.schema_errors(item), [])

    def test_architecture_is_optional_and_never_implies_support(self):
        rows = items()
        unit = pick(rows, 'fixture.chip.soc')['spec']['processing_units'][0]
        unit.pop('architecture', None)
        self.assertEqual(hk.catalog_errors(rows), [])
        unit.update(architecture='Any design')
        unit.pop('backends')
        report = hk.evaluate(rows, plan('fixture.system.mini-pc', [('ram', 'soc.cpu', 1)], 1, backends=('cpu',), precision='int8'))
        self.assertIn('unknown', {f['outcome'] for f in report['findings'] if f['rule'] == 'processing_unit.backend'})

    def test_rejected_references(self):
        card, pc, soc = 'fixture.module.gpu-axial', 'fixture.system.mini-pc', 'fixture.chip.soc'
        cases = {
            'does not resolve': (card, lambda i: i['spec']['components'][0].update(chip_ref='fixture.chip.none')),
            'does not resolve to a chip': (card, lambda i: i['spec']['components'][0].update(chip_ref=pc)),
            'names missing processing unit': (pc, lambda i: i['spec']['memory_pools'][0]['access'][0].update(processing_unit='soc.dsp')),
            'cannot address more': (pc, lambda i: i['spec']['memory_pools'][0]['access'][0].update(max_addressable_gb=33)),
            'twice': (pc, lambda i: i['spec']['memory_pools'][0]['access'].append({'processing_unit': 'soc.cpu', 'max_addressable_gb': 1})),
            'duplicate processing_unit_id': (soc, lambda i: i['spec']['processing_units'][1].update(processing_unit_id='cpu')),
            'duplicate pool_id': (pc, lambda i: i['spec']['memory_pools'].append({'pool_id': 'ram', 'access': [{'processing_unit': 'soc.cpu'}]})),
            'unlisted precision': (soc, lambda i: i['spec']['processing_units'][2]['throughput'][0].update(precision='int16')),
            'already belongs': (pc, lambda i: i.update(aliases=[{'scheme': 'research.v1_id', 'value': 'fixture-gpu-24gb'}])),
            'duplicate id': (pc, lambda i: i.update(id='fixture.system.phone')),
        }
        for message, (item_id, change) in cases.items():
            with self.subTest(message):
                rows = items()
                change(pick(rows, item_id))
                self.assertTrue(any(message in e for e in hk.catalog_errors(rows)), hk.catalog_errors(rows))


class Evaluation(Base):
    PC = 'fixture.system.mini-pc'

    def test_shared_pool_is_counted_once(self):
        """The case v1 accepts: a 32 GB pool, a GPU and an NPU, and a 48 GB model."""
        report = self.result(plan(self.PC, [('ram', 'soc.gpu', 24), ('ram', 'soc.npu', 24)], 48, precision='fp16'))
        self.assertEqual(report['result'], 'invalid')
        self.assertEqual(self.outcome(report, 'memory.pool'), 'fail')

    def test_fit_needs_a_stated_reserve(self):
        charges = [('ram', 'soc.gpu', 20)]
        self.assertEqual(self.result(plan(self.PC, charges, 20, reserved_gb={'ram': 8}))['result'], 'valid')
        self.assertEqual(self.result(plan(self.PC, charges, 20, reserved_gb={'ram': 13}))['result'], 'invalid')
        self.assertEqual(self.result(plan(self.PC, charges, 20, reserved_gb={}))['result'], 'indeterminate')

    def test_processing_unit_limit_inside_a_shared_pool(self):
        report = self.result(plan(self.PC, [('ram', 'soc.gpu', 25)], 25))
        self.assertEqual(self.outcome(report, 'memory.pool'), 'pass')
        self.assertEqual(self.outcome(report, 'memory.processing_unit_limit'), 'fail')

    def test_unplaced_memory_fails(self):
        self.assertEqual(self.outcome(self.result(plan(self.PC, [('ram', 'soc.gpu', 10)], 20)), 'memory.placed'), 'fail')

    def test_capacity_option_must_be_chosen(self):
        phone, charges = 'fixture.system.phone', [('ram', 'soc.npu', 10)]
        known = dict(backends=('qnn',), precision='int4')
        self.assertEqual(self.result(plan(phone, charges, 10, **known))['result'], 'indeterminate')
        self.assertEqual(self.result(plan(phone, charges, 10, pool_capacity_gb={'ram': 16}, **known))['result'], 'valid')
        with self.assertRaisesRegex(ValueError, 'not offered'):
            self.result(plan(phone, charges, 10, pool_capacity_gb={'ram': 24}, **known))

    def test_cpu_only_self_hosting_is_possible(self):
        report = self.result(plan('fixture.system.cpu-server', [('ram', 'cpu0.cpu', 200)], 200, backends=('cpu',), precision='bf16'))
        self.assertEqual(report['result'], 'valid')

    def test_separate_memories_are_not_one_pool(self):
        duo = 'fixture.module.dual-gpu'
        run = lambda charges: self.result(plan(duo, charges, 40, backends=('cuda',)))  # noqa: E731
        self.assertEqual(self.outcome(run([('vram0', 'chip0.gpu', 40)]), 'memory.pool'), 'fail')
        self.assertEqual(self.outcome(run([('vram0', 'chip0.gpu', 20), ('vram1', 'chip0.gpu', 20)]), 'memory.access', 'vram1 <- chip0.gpu'), 'fail')
        self.assertEqual(self.outcome(run([('vram0', 'chip0.gpu', 20), ('vram1', 'chip1.gpu', 20)]), 'memory.pool'), 'pass')

    def test_eight_gpu_server(self):
        charges = [(f'gpu{i}.chip.hbm', f'gpu{i}.chip.gpu', 90) for i in range(8)]
        report = self.result(plan('fixture.system.gpu-server', charges, 720, backends=('cuda',), precision='bf16'))
        self.assertEqual(report['result'], 'valid', report)

    def test_rack_of_superchip_modules(self):
        """A rack-scale product: 36 modules, each with one CPU and two GPUs, and no merged memory."""
        rows = items()
        rack = copy.deepcopy(pick(rows, 'fixture.system.gpu-server'))
        rack['id'], rack['spec']['system_type'] = 'fixture.system.rack', 'rack'
        rack['spec'].pop('memory_pools')  # the server's own memory; here every pool belongs to a module or chip
        rack['spec']['components'] = [{'component_id': f'm{i}', 'module_ref': 'fixture.module.superchip'} for i in range(36)]
        rows.append(rack)
        self.assertEqual(hk.catalog_errors(rows), [])
        units, pools = hk.expand({r['id']: r for r in rows}, rack['id'])
        types = [u['type'] for u in units.values()]
        self.assertEqual((types.count('cpu'), types.count('gpu'), len(pools)), (36, 72, 108))
        fits = plan(rack['id'], [('m35.gpu1.hbm', 'm35.gpu1.gpu', 90)], 90, backends=('cuda',), precision='bf16')
        self.assertEqual(self.result(fits, rows)['result'], 'valid')
        too_big = plan(rack['id'], [('m0.gpu0.hbm', 'm0.gpu0.gpu', 180)], 180, backends=('cuda',), precision='bf16')
        self.assertEqual(self.result(too_big, rows)['result'], 'invalid')

    def test_passive_card_needs_airflow(self):
        def run(hardware_id, pool, unit):
            return self.outcome(self.result(plan(hardware_id, [(pool, unit, 10)], 10, backends=('cuda',))), 'module.cooling')
        self.assertEqual(run('fixture.system.tower-passive', 'gpu0.vram', 'gpu0.chip.gpu'), 'fail')
        self.assertEqual(run('fixture.module.gpu-passive', 'vram', 'chip.gpu'), 'unknown')
        self.assertEqual(run('fixture.module.gpu-axial', 'vram', 'chip.gpu'), 'pass')

    def test_unlisted_support_is_unknown(self):
        report = self.result(plan(self.PC, [('ram', 'soc.gpu', 1)], 1, backends=('cuda',), precision='fp8'))
        self.assertEqual(self.outcome(report, 'processing_unit.backend'), 'unknown')
        self.assertEqual(self.outcome(report, 'processing_unit.precision'), 'unknown')

    def test_bad_plans_are_refused(self):
        good = plan(self.PC, [('ram', 'soc.gpu', 1)], 1)
        for change in ({'charges': []}, {'charges': [{'pool': 'x', 'processing_unit': 'soc.gpu', 'gb': 1}]},
                       {'charges': [{'pool': 'ram', 'processing_unit': 'x', 'gb': 1}]}, {'required_gb': -1}, {'required_gb': 'NaN'},
                       {'required_gb': True}, {'reserved_gb': {'x': 1}}):
            with self.subTest(change), self.assertRaises(ValueError):
                self.result({**good, **change})


class Projection(unittest.TestCase):
    def test_dedicated_card_projects_to_a_valid_v1_item(self):
        projected = hk.project_v1(items(), 'fixture.module.gpu-axial')
        self.assertEqual(projected['withheld'], [])
        v1 = next(i for i in json.loads((V1 / 'examples/catalog.json').read_text(encoding='utf-8'))['items'] if i['kind'] == 'accelerator')
        v1.update(id=projected['id'], spec=projected['spec'])
        schema = json.loads((V1 / 'schemas/catalog-item.schema.json').read_text(encoding='utf-8'))
        self.assertEqual([e.message for e in Draft202012Validator(schema, registry=REGISTRY).iter_errors(v1)], [])

    def test_everything_else_is_withheld_with_a_reason(self):
        for item in items():
            if item['id'] != 'fixture.module.gpu-axial':
                projected = hk.project_v1(items(), item['id'])
                self.assertIsNone(projected['spec'], item['id'])
                self.assertTrue(projected['withheld'], item['id'])


if __name__ == '__main__':
    unittest.main()
