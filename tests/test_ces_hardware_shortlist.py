"""Offline consistency checks for the dated CES hardware evidence tables."""
from collections import Counter
from pathlib import Path
import re
import unittest


NOTE = Path(__file__).resolve().parents[1] / 'research/ces-2027/hardware-shortlist.md'


def mapping_ids(rows):
    # A family label such as C1/C2 does not identify either individual system.
    return Counter(row.split()[0] for row in rows if re.match(r'C\d+', row))


class HardwareShortlistTests(unittest.TestCase):
    def test_candidate_dispositions_and_sources_resolve(self):
        lines = NOTE.read_text(encoding='utf-8').splitlines()
        rows = [[cell.strip() for cell in line.strip('|').split('|')]
                for line in lines if line.startswith('|')]
        candidates = [row for row in rows if re.fullmatch(r'C\d+', row[0]) and len(row) == 7]
        ids = {row[0] for row in candidates}
        self.assertTrue(ids)
        self.assertEqual(len(ids), len(candidates))
        mappings = mapping_ids(row[0] for row in rows if len(row) == 3)
        self.assertEqual(mappings, Counter(ids))
        sources = Counter(row[0] for row in rows if re.fullmatch(r'S\d+', row[0]))
        for candidate in candidates:
            for source in candidate[-1].split(','):
                self.assertEqual(sources[source.strip()], 1, (candidate[0], source))

    def test_shared_family_does_not_supply_two_system_mappings(self):
        expected = Counter(['C1', 'C2'])
        self.assertNotEqual(mapping_ids(['C1/C2 synthetic family']), expected)
        self.assertEqual(mapping_ids(['C1 synthetic host', 'C2 synthetic module']), expected)
