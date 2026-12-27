"""Tests for scripts/check_docs.py and a docs check of this repository."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_docs  # noqa: E402

REPO = "Pick-Your-AI/pick-your-ai-research"
ROOT = Path(__file__).resolve().parents[1]


def make_repo(files):
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    return tmp, root


class CheckDocsTests(unittest.TestCase):
    def run_check(self, files):
        tmp, root = make_repo(files)
        self.addCleanup(tmp.cleanup)
        return check_docs.check(root, REPO)

    def test_clean_repository_passes(self):
        errors = self.run_check({
            "README.md": "# Title\n\nSee [guide](docs/guide.md#first-step) and [top](#title).\n",
            "docs/guide.md": "## First step\n\nBack to [README](../README.md).\n",
        })
        self.assertEqual(errors, [])

    def test_missing_relative_target_fails(self):
        errors = self.run_check({"README.md": "[gone](docs/missing.md)\n"})
        self.assertEqual(errors, ["README.md:1: missing link target: docs/missing.md"])

    def test_untracked_file_does_not_count(self):
        tmp, root = make_repo({"README.md": "[later](later.md)\n"})
        self.addCleanup(tmp.cleanup)
        (root / "later.md").write_text("# Later\n", encoding="utf-8")
        self.assertEqual(check_docs.check(root, REPO),
                         ["README.md:1: missing link target: later.md"])

    def test_missing_heading_anchor_fails(self):
        errors = self.run_check({
            "README.md": "[x](guide.md#old-name)\n",
            "guide.md": "## New name\n",
        })
        self.assertEqual(errors, ["README.md:1: missing heading anchor: guide.md#old-name"])

    def test_anchor_slug_rules(self):
        errors = self.run_check({
            "README.md": ("[a](g.md#plan--2026-10-18) [b](g.md#issue-2-pilot) "
                          "[c](g.md#notes-1) [d](g.md#L3-L5) [e](g.md#custom)\n"),
            "g.md": ("## Plan — 2026-10-18\n## Issue #2: `pilot`\n## Notes\n"
                     "## Notes\n<a id=\"custom\"></a>\n```\n## not a heading\n```\n"),
        })
        self.assertEqual(errors, [])

    def test_own_github_link_resolves_locally(self):
        errors = self.run_check({
            "llms.txt": (f"- [ok](https://github.com/{REPO}/blob/main/README.md)\n"
                         f"- [bad](https://github.com/{REPO}/blob/main/NOPE.md)\n"
                         "- [other](https://github.com/Pick-Your-AI/other/blob/main/NOPE.md)\n"),
            "README.md": "# Readme\n",
        })
        self.assertEqual(errors, [f"llms.txt:2: missing link target: https://github.com/{REPO}/blob/main/NOPE.md"])

    def test_links_in_code_are_ignored(self):
        errors = self.run_check({
            "README.md": "`[x](nope.md)`\n\n```\n[y](nope.md)\n```\n",
        })
        self.assertEqual(errors, [])

    def test_whitespace_and_conflict_markers_fail(self):
        errors = self.run_check({"README.md": "text  \n<<<<<<< HEAD\n"})
        self.assertEqual(errors, ["README.md:1: trailing whitespace",
                                  "README.md:2: merge-conflict marker"])

    def test_angle_bracket_target_with_space_is_checked(self):
        errors = self.run_check({
            "README.md": "[ok](<docs/my guide.md>) [bad](<docs/no such.md>)\n",
            "docs/my guide.md": "# Guide\n",
        })
        self.assertEqual(errors, ["README.md:1: missing link target: docs/no such.md"])

    def test_indented_fence_in_list_is_ignored(self):
        errors = self.run_check({
            "README.md": "- step\n\n    ```\n    [x](nope.md)\n    ```\n",
        })
        self.assertEqual(errors, [])

    def test_only_matching_fences_end_code_blocks(self):
        for opener, inner, closer in (
            ("```", "~~~", "```"),
            ("~~~", "```", "~~~"),
            ("````", "```", "````"),
            ("~~~~", "~~~", "~~~~~"),
            ("```", "```python", "````"),
        ):
            with self.subTest(opener=opener, inner=inner, closer=closer):
                errors = self.run_check({
                    "README.md": ("[hidden](#hidden) [visible](#visible)\n"
                                  f"{opener}markdown\n{inner}\n"
                                  "## Hidden\n[example](example.md)\n"
                                  f"{closer}\n"
                                  "## Visible\n[broken](missing.md)\n"),
                })
                self.assertEqual(errors, [
                    "README.md:1: missing heading anchor: #hidden",
                    "README.md:8: missing link target: missing.md",
                ])

    def test_backtick_info_string_rejects_backticks_per_commonmark(self):
        errors = self.run_check({
            "README.md": ("```python `not-a-fence`\n"
                          "[checked](missing.md)\n"
                          "~~~python `valid-tilde-fence`\n"
                          "[ignored](missing.md)\n"
                          "~~~\n"),
        })
        self.assertEqual(errors, ["README.md:2: missing link target: missing.md"])

    def test_html_anchors_inside_code_fences_are_ignored_while_outside_anchors_work(self):
        errors = self.run_check({
            "README.md": ("[fenced-id](g.md#fenced-id) [fenced-name](g.md#fenced-name) "
                          "[real-id](g.md#real-id) [real-name](g.md#real-name)\n"),
            "g.md": ("```\n<a id=\"fenced-id\"></a>\n<a name=\"fenced-name\"></a>\n```\n"
                     "<a id=\"real-id\"></a>\n<a name=\"real-name\"></a>\n"),
        })
        self.assertEqual(errors, [
            "README.md:1: missing heading anchor: g.md#fenced-id",
            "README.md:1: missing heading anchor: g.md#fenced-name",
        ])

        ok_errors = self.run_check({
            "README.md": "[real-id](g.md#real-id) [real-name](g.md#real-name)\n",
            "g.md": ("```\n<a id=\"fenced-id\"></a>\n```\n"
                     "<a id=\"real-id\"></a>\n<a name=\"real-name\"></a>\n"),
        })
        self.assertEqual(ok_errors, [])

    def test_link_outside_repository_fails(self):
        errors = self.run_check({"README.md": "[up](../outside.md)\n"})
        self.assertEqual(errors, ["README.md:1: link leaves the repository: ../outside.md"])

    def test_only_links_that_github_renders_are_checked(self):
        for name, text, expected in (
            ("closing fence indented in a list item",
             "- x\n\n  ```\n      ```\n  [a](no.md)\n     ```\n  [b](yes.md)\n", [(7, "yes.md")]),
            ("fence that ends with its quote", "> ```\n> [a](no.md)\n\n[b](yes.md)\n", [(4, "yes.md")]),
            ("indented code", "x\n\n    [a](no.md)\n\n- y\n\n    [b](yes.md)\n", [(7, "yes.md")]),
            ("double backticks", "``[a](no.md) ` [b](no.md)`` [c](yes.md)\n", [(1, "yes.md")]),
            ("code span over two lines", "`x\n[a](no.md)` [b](yes.md)\n", [(2, "yes.md")]),
            ("escaped backtick", "\\`[a](yes.md)`\n", [(1, "yes.md")]),
            ("code spans in table cells",
             "| a | b |\n| - | - |\n| ` | [a](yes.md) ` |\n| `x \\| [b](no.md)` | y |\n", [(3, "yes.md")]),
            ("item 2 cannot interrupt a paragraph", "a `x\n2. [b](no.md)`\n", []),
            ("comment", "<!-- [a](no.md)\n\n<a href='no.md'> -->\n[b](yes.md)\n", [(4, "yes.md")]),
            ("HTML in a block and in a paragraph",
             'x\n\n<p>\n<img src="yes.svg">\n</p>\n\ny\n<a href="yes.md">z</a>\n',
             [(4, "yes.svg"), (8, "yes.md")]),
            ("wrapped links", "[a\nb](yes.md) [c](\nyes.md)\n", [(2, "yes.md"), (3, "yes.md")]),
            ("badge", "[![a](yes.svg)](yes.md)\n", [(1, "yes.md"), (1, "yes.svg")]),
            ("reference definition, not a footnote",
             "[a][b] [^1]\n\n[b]: yes.md 'title'\n\n[^1]: no\n", [(3, "yes.md")]),
            ("parentheses in a target", "[a](yes(1).md)\n", [(1, "yes(1).md")]),
        ):
            with self.subTest(name):
                self.assertEqual(list(check_docs.link_targets(text)), expected)

    def test_only_anchors_that_github_renders_are_found(self):
        for name, text, found, missing in (
            ("upper case", '<a id="CES-2027"></a> <A class="x" NAME=Second></A>\n',
             ["CES-2027", "ces-2027", "second"], []),
            ("tag over two lines", '<a\n  id="split"></a>\n', ["split"], []),
            ("closing > read as a quote", '<a\n  id="split"\n></a>\n', [], ["split"]),
            ("other attributes and tags, code and comments",
             '<a data-id="a" href="?id=\'b\'"></a> <b id="c"></b> \\<a id="d"></a> `<a id="e"></a>`\n\n'
             '    <a id="f"></a>\n\n```\n<a id="g"></a>\n## H\n```\n<!-- <a id="i"></a> -->\n',
             [], ["a", "b", "c", "d", "e", "f", "g", "h", "i"]),
            ("underlined, quoted and listed headings",
             "One\n===\n\n> ## Two\n\n- # Three\n", ["one", "two", "three"], []),
            ("anchor in a heading", '## <a id="X"></a>One\n\n<a id="Y"></a>Two\n---\n',
             ["x", "one", "y", "two"], []),
            ("markup in a heading",
             "## [A](g.md) `x_1` _y_ &amp; ![no](g.md)z\n", ["a-x_1-y--z"], []),
        ):
            with self.subTest(name):
                links = "".join(f"[x](g.md#{anchor})\n" for anchor in found + missing)
                errors = self.run_check({"README.md": links, "g.md": text})
                self.assertEqual([error.rpartition("#")[2] for error in errors], missing)


class RepositoryDocsTests(unittest.TestCase):
    def test_repository_links_anchors_and_whitespace(self):
        if not (ROOT / ".git").exists():
            self.skipTest("needs a git checkout")
        errors = check_docs.check(ROOT, REPO)
        self.assertEqual(errors, [], "\n" + "\n".join(errors))


if __name__ == "__main__":
    unittest.main()
