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

    def test_mixed_case_html_anchors_match_case_insensitively(self):
        target = (
            "<a id=\"CES-2027\"></a>\n"
            "<a name='FooBar'></a>\n"
            "<A ID=\"UpperTag\"></A>\n"
            "<a class=\"anchor\" id=\"WithClass\"></a>\n"
            "<a id=\"FirstId\" name=\"SecondName\"></a>\n"
            "<a id=BareMixed></a>\n"
            "## Section <a id=\"InlineAnchor\"></a>\n"
            "## Heading `<a id=\"HeadingCodeAnchor\"></a>`\n"
            "<a href=\"g.md?id='NotAnAnchor'\">link</a>\n"
            "<a data-id=\"NotAnAnchor2\"></a>\n"
            "`<a id=\"code-span-anchor\"></a>`\n"
            "``<a id=\"double-tick-anchor\"></a>``\n"
            "```html\n"
            "<a id=\"fenced-anchor\"></a>\n"
            "```\n"
        )
        readme = (
            "[1](g.md#CES-2027) [2](g.md#ces-2027) "
            "[3](g.md#FooBar) [4](g.md#foobar) "
            "[5](g.md#uppertag) [6](g.md#UpperTag) "
            "[7](g.md#withclass) [8](g.md#firstid) [9](g.md#secondname) "
            "[10](g.md#baremixed) [11](g.md#section) "
            "[12](g.md#inlineanchor) [13](g.md#InlineAnchor)\n"
            "[b1](g.md#notananchor) [b2](g.md#notananchor2) "
            "[b3](g.md#code-span-anchor) [b4](g.md#double-tick-anchor) "
            "[b5](g.md#fenced-anchor) [b6](g.md#headingcodeanchor)\n"
        )
        errors = self.run_check({"README.md": readme, "g.md": target})
        self.assertEqual(errors, [
            "README.md:2: missing heading anchor: g.md#notananchor",
            "README.md:2: missing heading anchor: g.md#notananchor2",
            "README.md:2: missing heading anchor: g.md#code-span-anchor",
            "README.md:2: missing heading anchor: g.md#double-tick-anchor",
            "README.md:2: missing heading anchor: g.md#fenced-anchor",
            "README.md:2: missing heading anchor: g.md#headingcodeanchor",
        ])

    def test_multiline_html_anchor_tags_are_collected_and_scoped(self):
        target = (
            "<a\n"
            "  id=\"MultiLine\"></a>\n"
            "<A\n"
            "  class=\"anchor\"\n"
            "  NAME=\"MultiUpper\"\n"
            "></A>\n"
            "<a\n"
            "  id=\"BackToBack1\"\n"
            "></a>\n"
            "<a\n"
            "  id=\"BackToBack2\"\n"
            "></a>\n"
            "<a\n"
            "  id=\"LoneGt\"\n"
            ">\n"
            "</a>\n"
            "<a\n"
            "  href=\"g.md?id='NotAnchor'\"\n"
            "  id=\"AfterHref\"\n"
            ">link</a>\n"
            "> <a\n"
            ">   id=\"QuotedMulti\"></a>\n"
            "- <a\n"
            "  id=\"ListMulti\"></a>\n"
            "- <a\n"
            "  id=\"ListClosedOnOwnLine\"\n"
            "  ></a>\n\n"
            "| Col 1 | Col 2 |\n"
            "| --- | --- |\n"
            "| stray ` | <a id=\"TableAnchor\"></a> |\n\n"
            "Code `<a\n"
            "  id=\"in-code\"></a>` span\n"
            "```html\n"
            "<a\n"
            "  id=\"in-fence\"></a>\n"
            "```\n"
            "Compare x <a in math.\n\n"
            "Later paragraph mentions id=\"across-blank\" and y > 0.\n"
            "Compare y <a in math.\n"
            "# Next id=\"across-heading\" >\n"
            "Compare z <a in math.\n"
            "- item id=\"across-list\" >\n"
            "Compare w <a in math.\n"
            "> quote id=\"across-quote\" >\n"
        )
        readme = (
            "[1](g.md#MultiLine) [2](g.md#multiline) "
            "[3](g.md#multiupper) [4](g.md#backtoback1) [5](g.md#backtoback2) "
            "[6](g.md#lonegt) [7](g.md#AfterHref) [8](g.md#afterhref) "
            "[9](g.md#quotedmulti) [10](g.md#listmulti) "
            "[11](g.md#listclosedonownline) [12](g.md#tableanchor)\n"
            "[b1](g.md#notanchor) [b2](g.md#in-code) "
            "[b3](g.md#in-fence) [b4](g.md#across-blank) "
            "[b5](g.md#across-heading) [b6](g.md#across-list) "
            "[b7](g.md#across-quote)\n"
        )
        errors = self.run_check({"README.md": readme, "g.md": target})
        self.assertEqual(errors, [
            "README.md:2: missing heading anchor: g.md#notanchor",
            "README.md:2: missing heading anchor: g.md#in-code",
            "README.md:2: missing heading anchor: g.md#in-fence",
            "README.md:2: missing heading anchor: g.md#across-blank",
            "README.md:2: missing heading anchor: g.md#across-heading",
            "README.md:2: missing heading anchor: g.md#across-list",
            "README.md:2: missing heading anchor: g.md#across-quote",
        ])

    def test_multi_backtick_inline_code_is_ignored(self):
        doc = (
            "``[fake1](missing1.md)``\n"
            "``use `ticks` and [fake2](missing2.md)``\n"
            "``use ```triple``` and [fake3](missing3.md)``\n"
            "text ```[fake4](missing4.md)``` more\n"
            "``<a href=\"missing5.md\">x</a>``\n"
            "``[fake6](missing6.md)`` and [real](broken.md)\n"
        )
        errors = self.run_check({"README.md": doc})
        self.assertEqual(errors, ["README.md:6: missing link target: broken.md"])

    def test_inline_code_unmatched_backticks_escapes_and_link_text(self):
        doc = (
            "Use `` then [real1](missing1.md) and `[ignored](nope1.md)`\n\n"
            "\\`[real2](missing2.md)`\n\n"
            "\\\\`[ignored](nope2.md)`\n\n"
            "`path\\` and [real3](missing3.md)\n\n"
            "[`code`](missing4.md) and [`` `code` ``](missing5.md)\n\n"
            "[not-a-link]`code`(missing6.md)\n"
        )
        errors = self.run_check({"README.md": doc})
        self.assertEqual(errors, [
            "README.md:1: missing link target: missing1.md",
            "README.md:3: missing link target: missing2.md",
            "README.md:7: missing link target: missing3.md",
            "README.md:9: missing link target: missing4.md",
            "README.md:9: missing link target: missing5.md",
        ])

    def test_leading_inline_triple_backticks_do_not_open_fence(self):
        doc = (
            "```inline```\n"
            "```[fake](nope.md)``` and [same-line](missing1.md)\n"
            "[later](missing2.md)\n"
            "````quad````\n"
            "~~~ ```\n"
            "[inside-tilde](nope2.md)\n"
            "~~~\n"
            "## Heading After Inline\n"
            "[ok](#heading-after-inline)\n"
        )
        errors = self.run_check({"README.md": doc})
        self.assertEqual(errors, [
            "README.md:2: missing link target: missing1.md",
            "README.md:3: missing link target: missing2.md",
        ])

    def test_multiline_inline_code_spans_and_paragraph_interruption_rules(self):
        doc = (
            "See `wrapped\n"
            "[fake1](missing1.md)` and [real1](broken1.md)\n\n"
            "Run ``echo `hi`\n"
            "| [fake2](missing2.md)\n"
            "done``\n"
            "[real2](broken2.md)\n\n"
            "Run `tool\n"
            "| [fake3](missing3.md) |\n"
            "done`\n\n"
            "Run `tool\n"
            "2. [fake4](missing4.md)\n"
            "done`\n\n"
            "Run `tool\n"
            "2) [fake5](missing5.md)\n"
            "done`\n\n"
            "Run `tool\n"
            "1.\n"
            "[fake6](missing6.md)`\n\n"
            "Run `tool\n"
            "+\n"
            "[fake7](missing7.md)`\n\n"
            "Run `tool\n"
            "| a | [fake8](missing8.md) |\n"
            "| --- |\n"
            "done`\n\n"
            "Run `stray1\n"
            "1. [real3](broken3.md) `ok`\n\n"
            "Run `stray2\n"
            "1) [real4](broken4.md) `ok`\n\n"
            "2. item `stray3\n"
            "3. [real5](broken5.md) `ok`\n\n"
            "| Col 1 | Col 2 |\n"
            "| --- | --- |\n"
            "| stray ` | [real6](broken6.md) `ok` |\n"
            "| `x \\| [fake9](missing9.md)` | [real7](broken7.md) |\n\n"
            "Intro `stray4\n"
            "| Col 1 | Col 2 |\n"
            "| --- | --- |\n"
            "| [real8](broken8.md) | `ok` |\n\n"
            "> Run `tool\n"
            "> [fake10](missing10.md)\n"
            "> done`\n"
            ">\n"
            "> stray `\n"
            ">\n"
            "> [real9](broken9.md) `ok`\n\n"
            "> - outer\n"
            ">   - inner\n"
            ">\n"
            ">     ```markdown\n"
            ">     [fenced](nope.md)\n"
            ">     ```\n"
            ">\n"
            ">     Paragraph with `wrapped\n"
            ">     [fake11](missing11.md)` and [real10](broken10.md)\n"
        )
        errors = self.run_check({"README.md": doc})
        self.assertEqual(errors, [
            "README.md:2: missing link target: broken1.md",
            "README.md:7: missing link target: broken2.md",
            "README.md:35: missing link target: broken3.md",
            "README.md:38: missing link target: broken4.md",
            "README.md:41: missing link target: broken5.md",
            "README.md:45: missing link target: broken6.md",
            "README.md:46: missing link target: broken7.md",
            "README.md:51: missing link target: broken8.md",
            "README.md:59: missing link target: broken9.md",
            "README.md:69: missing link target: broken10.md",
        ])

    def test_closing_fence_indentation_relative_to_containers(self):
        doc = (
            " ```markdown\n"
            "    ```\n"
            "[still-top1](missing1.md)\n"
            " ```\n"
            "[real1](broken1.md)\n"
            "  ```markdown\n"
            "\t```\n"
            "[still-top2](missing2.md)\n"
            "```\n"
            "[real2](broken2.md)\n"
            "- item1\n\n"
            "  ```markdown\n"
            "  [inside1](missing3.md)\n"
            "    ```\n"
            "  [real3](broken3.md)\n\n"
            "- item2\n\n"
            "  ```markdown\n"
            "  [inside2](missing4.md)\n"
            "     ```\n"
            "  [real4](broken4.md)\n\n"
            "- item3\n\n"
            "  ```markdown\n"
            "  [inside3](missing5.md)\n"
            "      ```\n"
            "  [still-inside](missing6.md)\n"
            "  ```\n"
            "  [real5](broken5.md)\n\n"
            "- item4\n\n"
            "  ```markdown\n"
            "  [inside4](missing7.md)\n"
            "\t```\n"
            "  [real6](broken6.md)\n\n"
            "- outer\n"
            "  - inner\n\n"
            "    ```markdown\n"
            "    [inside5](missing8.md)\n"
            "      ```\n"
            "    [real7](broken7.md)\n\n"
            "- ```markdown\n"
            "  [inside6](missing9.md)\n"
            "    ```\n"
            "  [real8](broken8.md)\n\n"
            "- unclosed\n\n"
            "  ```markdown\n"
            "  [inside7](missing10.md)\n\n"
            "[real9](broken9.md)\n\n"
            "> ```markdown\n"
            "> [inside8](missing11.md)\n"
            ">     ```\n"
            "> [still-quoted](missing12.md)\n"
            ">   ```\n"
            "> [real10](broken10.md)\n\n"
            "> - quoted-list\n"
            ">\n"
            ">   ```markdown\n"
            ">   [inside9](missing13.md)\n"
            ">     ```\n"
            ">   [real11](broken11.md)\n\n"
            "| a | b |\n"
            "| --- | --- |\n"
            "| 1 | 2 |\n"
            "2. after-table\n\n"
            "   ```markdown\n"
            "   [inside10](missing14.md)\n"
            "     ```\n"
            "   [real12](broken12.md)\n"
        )
        errors = self.run_check({"README.md": doc})
        self.assertEqual(errors, [
            "README.md:5: missing link target: broken1.md",
            "README.md:10: missing link target: broken2.md",
            "README.md:16: missing link target: broken3.md",
            "README.md:23: missing link target: broken4.md",
            "README.md:32: missing link target: broken5.md",
            "README.md:39: missing link target: broken6.md",
            "README.md:47: missing link target: broken7.md",
            "README.md:52: missing link target: broken8.md",
            "README.md:59: missing link target: broken9.md",
            "README.md:66: missing link target: broken10.md",
            "README.md:73: missing link target: broken11.md",
            "README.md:83: missing link target: broken12.md",
        ])


class RepositoryDocsTests(unittest.TestCase):
    def test_repository_links_anchors_and_whitespace(self):
        if not (ROOT / ".git").exists():
            self.skipTest("needs a git checkout")
        errors = check_docs.check(ROOT, REPO)
        self.assertEqual(errors, [], "\n" + "\n".join(errors))


if __name__ == "__main__":
    unittest.main()
