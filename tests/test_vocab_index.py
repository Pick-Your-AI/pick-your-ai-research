"""Checks that INDEX.md table entries resolve in the tracked tree with no duplicate paths."""

from __future__ import annotations

import posixpath
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import check_docs  # noqa: E402

INDEX = ROOT / "INDEX.md"
LEADING_LINK_RE = re.compile(r"^\|\s*\[[^\]]+\]\(([^)#\s]+)")
SEPARATOR_RE = re.compile(r"^\|\s*:?-{3,}:?\s*\|")
INLINE_CODE_RE = re.compile(r"`[^`]*`")


def validate_index_markdown(text: str, tracked: set[str]) -> list[str]:
    """Validate INDEX.md table rows, normalized duplicate paths, and tracked-file targets."""
    errors: list[str] = []
    seen_paths: set[str] = set()
    in_table = False
    after_separator = False

    for lineno, line in check_docs.unfenced_lines(text):
        stripped = line.strip()
        if not stripped.startswith("|"):
            in_table = False
            after_separator = False
            continue

        if SEPARATOR_RE.match(stripped):
            if in_table:
                after_separator = True
            continue

        if not in_table:
            in_table = True
            after_separator = False
            continue

        if not after_separator:
            continue

        match = LEADING_LINK_RE.match(stripped)
        if not match:
            errors.append(f"INDEX.md:{lineno}: table data row missing leading Markdown link")
            continue

        target = match.group(1)
        if not target.startswith(("http://", "https://")):
            normalized = posixpath.normpath(target)
            if normalized.startswith("../") or posixpath.isabs(target):
                errors.append(f"INDEX.md:{lineno}: escaping link target: {target}")
                continue
            if normalized in seen_paths:
                errors.append(f"INDEX.md:{lineno}: duplicate normalized path: {normalized}")
            seen_paths.add(normalized)
            if normalized not in tracked:
                errors.append(f"INDEX.md:{lineno}: target not in tracked tree: {normalized}")

        cleaned_row = INLINE_CODE_RE.sub("", stripped)
        for _, raw_target in check_docs.link_targets(cleaned_row):
            rel = raw_target.split("#", 1)[0].strip()
            if not rel or rel.startswith(("http://", "https://")):
                continue
            normalized_rel = posixpath.normpath(rel)
            if normalized_rel not in tracked:
                errors.append(f"INDEX.md:{lineno}: link not in tracked tree: {normalized_rel}")

    return errors


class ResearchVocabIndexTests(unittest.TestCase):
    def test_live_index_table_rows_resolve_against_tracked_tree(self) -> None:
        text = INDEX.read_text(encoding="utf-8")
        tracked = set(check_docs.tracked_files(ROOT))
        self.assertEqual(validate_index_markdown(text, tracked), [])

    def test_top_intro_links_resolve(self) -> None:
        text = INDEX.read_text(encoding="utf-8")
        tracked = set(check_docs.tracked_files(ROOT))
        intro = text.split("| Definition source |", 1)[0]
        for _, raw_target in check_docs.link_targets(intro):
            rel = raw_target.split("#", 1)[0].strip()
            if not rel or rel.startswith(("http://", "https://")):
                continue
            self.assertIn(posixpath.normpath(rel), tracked)

    def test_malformed_table_row_without_leading_link_fails(self) -> None:
        sample = "| Definition source | What |\n| --- | --- |\n| plain text without link | desc |\n"
        errors = validate_index_markdown(sample, {"README.md"})
        self.assertTrue(any("missing leading Markdown link" in e for e in errors), errors)

    def test_equivalent_duplicate_paths_fail(self) -> None:
        sample = (
            "| Definition source | What |\n"
            "| --- | --- |\n"
            "| [README.md](README.md) | First |\n"
            "| [./README.md](./README.md) | Duplicate |\n"
        )
        errors = validate_index_markdown(sample, {"README.md"})
        self.assertTrue(any("duplicate normalized path: README.md" in e for e in errors), errors)

    def test_inline_code_and_fenced_markdown_examples_ignored(self) -> None:
        sample = (
            "| Definition source | What |\n"
            "| --- | --- |\n"
            "| [README.md](README.md) | Example `[fake](nonexistent.md)` in prose |\n"
            "```\n"
            "| [fake](nonexistent.md) | fenced |\n"
            "```\n"
        )
        self.assertEqual(validate_index_markdown(sample, {"README.md"}), [])


if __name__ == "__main__":
    unittest.main()
