"""Run a deterministic shard of a Python unittest suite."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path
import sys
import unittest


def iter_tests(suite: unittest.TestSuite) -> list[unittest.TestCase]:
    """Flatten a unittest TestSuite tree into individual TestCase instances."""
    cases: list[unittest.TestCase] = []
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            cases.extend(iter_tests(item))
        else:
            cases.append(item)
    return cases


def select_shard(items: Sequence[object], shard_index: int, shard_count: int) -> list[object]:
    """Return the 1-based shard_index slice out of shard_count for items."""
    if shard_count < 1:
        raise ValueError("shard_count must be at least 1")
    if shard_index < 1 or shard_index > shard_count:
        raise ValueError("shard_index must be between 1 and shard_count")
    return [item for idx, item in enumerate(items) if idx % shard_count == shard_index - 1]


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run one deterministic shard of unittest tests.")
    parser.add_argument("--start-dir", default="tests", help="Root directory for test discovery.")
    parser.add_argument("--shard-index", type=int, required=True, help="1-based shard index.")
    parser.add_argument("--shard-count", type=int, required=True, help="Total number of shards.")
    parser.add_argument("-v", "--verbose", action="count", default=2, help="Test runner verbosity.")
    args = parser.parse_args(argv)

    repo_root = str(Path(__file__).resolve().parents[1])
    if repo_root not in sys.path:
        sys.path.insert(0, repo_root)

    loader = unittest.TestLoader()
    discovered = loader.discover(start_dir=args.start_dir)
    if loader.errors:
        for err in loader.errors:
            print(err, file=sys.stderr)
        return 1

    all_tests = sorted(iter_tests(discovered), key=lambda case: case.id())
    if not all_tests:
        print(f"No tests discovered under {args.start_dir!r}", file=sys.stderr)
        return 1

    selected = select_shard(all_tests, args.shard_index, args.shard_count)
    print(
        f"Shard {args.shard_index}/{args.shard_count}: "
        f"running {len(selected)} of {len(all_tests)} discovered tests",
        flush=True,
    )
    suite = unittest.TestSuite(selected)
    result = unittest.TextTestRunner(verbosity=args.verbose).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
