#!/usr/bin/env python3
"""Check Markdown links, heading anchors, and line hygiene.

Checks tracked ``*.md`` and ``llms.txt`` files for:
- links (``[label](target)``, ``![alt](target)``, ``[label]: target``, and
  ``href``/``src`` attributes) whose relative or own-repo ``blob|tree/main``
  targets resolve inside the repository;
- ``#anchor`` fragments against headings and HTML ``<a id/name>`` anchors in the
  target Markdown file;
- trailing whitespace and merge-conflict markers on each line.

Markdown is parsed with markdown-it-py (see ``requirements-research.txt``), so
links, headings and anchors in code or comments do not count, as on GitHub.
Supported-syntax limits: headings written as raw HTML (``<h2>``) and a few GitHub
slug forms (such as emoji variation selectors) are not covered, and a Markdown
hard break is flagged as trailing whitespace. Links to other hosts and other
repositories are not fetched. Exit 0 when clean, 1 when not.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import urllib.parse
from html.parser import HTMLParser
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.rules_block import reference
from markdown_it.rules_inline import html_inline, image, link

# LINK and unfenced_lines() read the table in INDEX.md line by line (tests/test_vocab_index.py).
LINK = re.compile(r"!?\[[^\]]*\]\(\s*(?:<([^<>\n]+)>|([^)\s]+))(?:\s+\"[^\"]*\")?\s*\)")
SKIP = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)
LINE_ANCHOR = re.compile(r"^L\d+(?:C\d+)?(?:-L\d+(?:C\d+)?)?$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)")
CONFLICT = re.compile(r"^(?:<{7}|>{7})(?: |$)")


def tracked_files(root: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(root), "ls-files"], check=True,
                         capture_output=True, text=True).stdout
    return [line for line in out.splitlines() if line]


def unfenced_lines(text: str):
    """Yield source line numbers and text outside Markdown code fences."""
    opener = None
    for number, line in enumerate(text.splitlines(), 1):
        fence = FENCE.match(line)
        if opener is not None:
            if fence and fence.group(1).startswith(opener) and not fence.group(2).strip():
                opener = None
        elif fence and (fence.group(1)[0] != "`" or "`" not in fence.group(2)):
            opener = fence.group(1)
        else:
            yield number, line


def located(rule):
    """Make an inline rule note in its tokens which part of the text they come from."""
    def wrapped(state, silent):
        start, known = state.pos, len(state.tokens)
        matched = rule(state, silent)
        for token in state.tokens[known:]:
            token.meta.setdefault("span", (start, state.pos))
        return matched
    return wrapped


def definition(state, line, *rest):
    """Read "[label]: target", but not "[^1]: text", which is a footnote on GitHub."""
    start = state.bMarks[line] + state.tShift[line]
    return not state.src.startswith("[^", start) and reference(state, line, *rest)


MARKDOWN = MarkdownIt("commonmark", {"store_labels": True}).enable("table")
MARKDOWN.normalizeLink = lambda url: url  # report each target as it is written
MARKDOWN.block.ruler.at("reference", definition)
for rule in (html_inline, image, link):
    MARKDOWN.inline.ruler.at(rule.__name__, located(rule))


class Tags(HTMLParser):
    """Find the link targets and <a> names in raw HTML that starts on the given line."""

    def __init__(self, source: str, line: int) -> None:
        super().__init__()
        self.lineno = line  # the parser's own line counter, which getpos() returns
        self.found: list[tuple[int, str, str]] = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if value and name in ("href", "src"):
                self.found.append((self.getpos()[0], "link", value))
            elif value and tag == "a" and name in ("id", "name"):
                self.found.append((self.getpos()[0], "id", value))


def scan(text: str) -> list[tuple[int, str, str]]:
    """List the (line number, kind, value) of each "link" target, <a> "id" and "heading"."""
    found: list[tuple[int, str, str]] = []

    def add_link(target: str, line: int, source: str) -> None:
        """Add a link whose source starts on the given line; its target may be further down."""
        found.append((line + source[:source.rfind(target)].count("\n"), "link", target))

    env: dict = {}
    blocks = MARKDOWN.parse(text, env)
    for opening, block in zip([None, *blocks], blocks):
        if block.type == "html_block":
            found += Tags(block.content, block.map[0] + 1).found
        elif block.type == "inline":
            for token in block.children:
                start, stop = token.meta.get("span", (0, 0))
                line = block.map[0] + 1 + block.content.count("\n", 0, start)
                target = token.attrs.get("href") or token.attrs.get("src")
                if token.type == "html_inline":
                    found += Tags(token.content, line).found
                elif target and token.markup != "autolink" and "label" not in token.meta:
                    # "[text][label]" counts where the label is defined.
                    add_link(target, line, block.content[start:stop])
            if opening.type == "heading_open":
                words = [t.content for t in block.children if t.type in ("text", "code_inline")]
                found.append((block.map[0] + 1, "heading", "".join(words)))
    lines = text.split("\n")
    for defined in env.get("references", {}).values():
        first, last = defined["map"]
        add_link(defined["href"], first + 1, "\n".join(lines[first:last]))
    return sorted(found, key=lambda item: item[0])


def slug(text: str) -> str:
    """GitHub heading anchor: lower case, drop punctuation, spaces to '-'."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def anchors(path: Path) -> set[str]:
    found: set[str] = set()
    seen: dict[str, int] = {}
    for _, kind, value in scan(path.read_text(encoding="utf-8")):
        if kind == "id":
            found.add(value.lower())
        elif kind == "heading" and (base := slug(value)):
            n = seen.get(base, 0)
            seen[base] = n + 1
            found.add(base if n == 0 else f"{base}-{n}")
    return found


def link_targets(text: str) -> list[tuple[int, str]]:
    return [(number, value) for number, kind, value in scan(text) if kind == "link"]


def check(root: Path, repo: str) -> list[str]:
    root = root.resolve()
    files = tracked_files(root)
    tracked = set(files)
    own = re.compile(r"^https://github\.com/" + re.escape(repo)
                     + r"/(?:blob|tree)/main/([^?#]*)(?:\?[^#]*)?(#.*)?$", re.I)
    errors: list[str] = []
    cache: dict[Path, set[str]] = {}

    def exists(target: Path) -> bool:
        rel = target.relative_to(root).as_posix() if target != root else ""
        return (rel == "" or rel in tracked
                or any(f.startswith(rel.rstrip("/") + "/") for f in files))

    for name in files:
        if not (name.endswith(".md") or name == "llms.txt"):
            continue
        path = root / name
        text = path.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), 1):
            if line != line.rstrip():
                errors.append(f"{name}:{number}: trailing whitespace")
            if CONFLICT.match(line):
                errors.append(f"{name}:{number}: merge-conflict marker")
        for number, url in link_targets(text):
            fragment = ""
            m = own.match(url)
            if m:
                rel, fragment = m.group(1), (m.group(2) or "")
                target = (root / urllib.parse.unquote(rel)).resolve()
            elif SKIP.match(url):
                continue
            else:
                rel, _, fragment = url.partition("#")
                fragment = "#" + fragment if fragment else ""
                rel = urllib.parse.unquote(rel.split("?")[0])
                if not rel:
                    target = path
                elif rel.startswith("/"):
                    target = (root / rel.lstrip("/")).resolve()
                else:
                    target = (path.parent / rel).resolve()
            try:
                target.relative_to(root)
            except ValueError:
                errors.append(f"{name}:{number}: link leaves the repository: {url}")
                continue
            if not exists(target):
                errors.append(f"{name}:{number}: missing link target: {url}")
                continue
            anchor = urllib.parse.unquote(fragment[1:]) if fragment else ""
            if (anchor and target.suffix.lower() == ".md" and target.is_file()
                    and not LINE_ANCHOR.match(anchor)):
                if target not in cache:
                    cache[target] = anchors(target)
                if anchor.lower() not in cache[target]:
                    errors.append(f"{name}:{number}: missing heading anchor: {url}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=".", type=Path)
    parser.add_argument("--repo", required=True,
                        help="owner/name of this repository on github.com")
    args = parser.parse_args(argv)
    errors = check(args.root, args.repo)
    for line in errors:
        print(line)
    print(f"{len(errors)} problem(s)", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
