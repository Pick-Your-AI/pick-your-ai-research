"""Checks that INDEX.md table entries resolve in the tracked tree with no duplicate paths."""

from __future__ import annotations

import posixpath
import re
import sys
import unittest
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import check_docs  # noqa: E402

INDEX = ROOT / "INDEX.md"
SEPARATOR_RE = re.compile(r"^\|\s*:?-{1,}:?(?:\s*\|\s*:?-{1,}:?)*\s*\|?\s*$")


def strip_inline_code(line: str) -> str:
    """Remove CommonMark inline code spans using matching backtick run lengths."""
    out: list[str] = []
    i = 0
    n = len(line)
    while i < n:
        if line[i] != "`":
            out.append(line[i])
            i += 1
            continue
        run_len = 1
        while i + run_len < n and line[i + run_len] == "`":
            run_len += 1
        j = i + run_len
        matched_end = -1
        while j < n:
            if line[j] != "`":
                j += 1
                continue
            close_len = 1
            while j + close_len < n and line[j + close_len] == "`":
                close_len += 1
            if close_len == run_len:
                matched_end = j + close_len
                break
            j += close_len
        if matched_end != -1:
            i = matched_end
        else:
            out.append(line[i : i + run_len])
            i += run_len
    return "".join(out)


def normalize_local_target(raw_target: str) -> str | None:
    """Return normalized local path for a link target, or None if skipped."""
    if check_docs.SKIP.match(raw_target):
        return None
    rel = raw_target.split("#", 1)[0].split("?", 1)[0].strip()
    if not rel:
        return None
    return posixpath.normpath(urllib.parse.unquote(rel))


def validate_index_markdown(text: str, tracked: set[str]) -> list[str]:
    """Validate INDEX.md table rows, normalized duplicate paths, and tracked-file targets."""
    errors: list[str] = []
    seen_paths: set[str] = set()
    in_table = False
    after_separator = False
    data_rows = 0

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

        data_rows += 1
        first_cell = stripped[1:].split("|", 1)[0].strip()
        match = check_docs.LINK.match(first_cell)
        if not match:
            errors.append(f"INDEX.md:{lineno}: table data row missing leading Markdown link")
            continue

        raw_lead = match.group(1) or match.group(2)
        normalized = normalize_local_target(raw_lead)
        if normalized is not None:
            if normalized.startswith("../") or posixpath.isabs(raw_lead.lstrip("<")):
                errors.append(f"INDEX.md:{lineno}: escaping link target: {raw_lead}")
                continue
            if normalized in seen_paths:
                errors.append(f"INDEX.md:{lineno}: duplicate normalized path: {normalized}")
            seen_paths.add(normalized)
            if normalized not in tracked:
                errors.append(f"INDEX.md:{lineno}: target not in tracked tree: {normalized}")

        cleaned_row = strip_inline_code(stripped)
        for _, raw_target in check_docs.link_targets(cleaned_row):
            normalized_rel = normalize_local_target(raw_target)
            if normalized_rel is None:
                continue
            if normalized_rel not in tracked:
                errors.append(f"INDEX.md:{lineno}: link not in tracked tree: {normalized_rel}")

    if data_rows == 0:
        errors.append("INDEX.md: no table data rows found")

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
        cleaned_intro = "\n".join(
            strip_inline_code(line) for _, line in check_docs.unfenced_lines(intro)
        )
        for _, raw_target in check_docs.link_targets(cleaned_intro):
            normalized_rel = normalize_local_target(raw_target)
            if normalized_rel is None:
                continue
            self.assertIn(normalized_rel, tracked)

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

    def test_double_backtick_inline_code_ignored_while_real_link_checked(self) -> None:
        valid_sample = (
            "| Definition source | What |\n"
            "| --- | --- |\n"
            "| [README.md](README.md) | ``[fake](nonexistent.md)`` and ``see `[fake](nope.md)` `` plus [INDEX.md](INDEX.md) |\n"
        )
        self.assertEqual(validate_index_markdown(valid_sample, {"README.md", "INDEX.md"}), [])

        invalid_sample = (
            "| Definition source | What |\n"
            "| --- | --- |\n"
            "| [README.md](README.md) | ``[fake](nonexistent.md)`` and [missing.md](missing.md) |\n"
        )
        errors = validate_index_markdown(invalid_sample, {"README.md"})
        self.assertEqual(errors, ["INDEX.md:3: link not in tracked tree: missing.md"])

    def test_single_dash_gfm_separator_validates_rows(self) -> None:
        sample = (
            "| Definition source | What |\n"
            "| - | - |\n"
            "| [missing.md](missing.md) | Broken |\n"
        )
        errors = validate_index_markdown(sample, {"README.md"})
        self.assertTrue(any("target not in tracked tree: missing.md" in e for e in errors), errors)

    def test_zero_data_rows_fails(self) -> None:
        sample = "| Definition source | What |\n| --- | --- |\n"
        errors = validate_index_markdown(sample, {"README.md"})
        self.assertIn("INDEX.md: no table data rows found", errors)


if __name__ == "__main__":
    unittest.main()
