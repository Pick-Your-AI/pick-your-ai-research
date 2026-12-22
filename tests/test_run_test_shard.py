"""Tests for deterministic unittest sharding in scripts/run_test_shard.py."""

import unittest
from pathlib import Path

from scripts.run_test_shard import iter_tests, select_shard


class _DummyCase(unittest.TestCase):
    def test_one(self) -> None:
        pass

    def test_two(self) -> None:
        pass


class RunTestShardTests(unittest.TestCase):
    def test_select_shard_partitions_without_overlap_or_gaps(self) -> None:
        items = [f"t{i}" for i in range(15)]
        shards = [select_shard(items, idx, 4) for idx in range(1, 5)]
        flattened = [item for shard in shards for item in shard]
        self.assertEqual(len(flattened), len(items))
        self.assertEqual(set(flattened), set(items))

    def test_select_shard_rejects_invalid_bounds(self) -> None:
        with self.assertRaises(ValueError):
            select_shard(["a"], 1, 0)
        with self.assertRaises(ValueError):
            select_shard(["a"], 0, 2)
        with self.assertRaises(ValueError):
            select_shard(["a"], 3, 2)

    def test_iter_tests_flattens_nested_suites(self) -> None:
        c1 = _DummyCase("test_one")
        c2 = _DummyCase("test_two")
        nested = unittest.TestSuite([unittest.TestSuite([c1]), c2])
        self.assertEqual(iter_tests(nested), [c1, c2])

    def test_discovered_contracts_tests_partition_deterministically(self) -> None:
        contracts_tests = Path(__file__).resolve().parents[1] / "contracts" / "v1" / "tests"
        suite = unittest.TestLoader().discover(start_dir=str(contracts_tests))
        all_ids = sorted(case.id() for case in iter_tests(suite))
        self.assertGreater(len(all_ids), 0)
        shards = [select_shard(all_ids, idx, 4) for idx in range(1, 5)]
        combined = [cid for shard in shards for cid in shard]
        self.assertEqual(len(combined), len(all_ids))
        self.assertEqual(set(combined), set(all_ids))


if __name__ == "__main__":
    unittest.main()
