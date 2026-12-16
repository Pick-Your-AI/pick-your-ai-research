"""Checks that INDEX.md table entries resolve locally and contain no duplicate paths."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "INDEX.md"
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#\s]+)")


class ResearchVocabIndexTests(unittest.TestCase):
    def test_index_table_rows_resolve_and_have_no_duplicates(self) -> None:
        text = INDEX.read_text(encoding="utf-8")
        rows = [line for line in text.splitlines() if line.startswith("| [")]
        self.assertGreater(len(rows), 20)
        seen_paths: list[str] = []
        for row in rows:
            links = [
                match.group(1)
                for match in LINK_RE.finditer(row)
                if not match.group(1).startswith(("http://", "https://"))
            ]
            self.assertGreater(len(links), 0, f"table row missing local link: {row}")
            for rel in links:
                target = (ROOT / rel).resolve()
                self.assertTrue(target.is_relative_to(ROOT), f"escaping link: {rel}")
                self.assertTrue(target.exists(), f"missing INDEX.md target: {rel}")
                seen_paths.append(rel)
        self.assertEqual(len(seen_paths), len(set(seen_paths)), "duplicate paths in INDEX.md")

    def test_top_intro_links_resolve(self) -> None:
        text = INDEX.read_text(encoding="utf-8")
        intro = text.split("| Definition source |", 1)[0]
        for rel in LINK_RE.findall(intro):
            if rel.startswith(("http://", "https://")):
                continue
            target = (ROOT / rel).resolve()
            self.assertTrue(target.is_relative_to(ROOT), f"escaping intro link: {rel}")
            self.assertTrue(target.exists(), f"missing intro target: {rel}")


if __name__ == "__main__":
    unittest.main()
