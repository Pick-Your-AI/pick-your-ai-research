#!/usr/bin/env python3
"""Check single-line inline Markdown links, heading anchors, and line hygiene.

Checks tracked ``*.md`` and ``llms.txt`` files for:
- single-line inline links (``[label](target)``, ``![alt](target)``, and
  ``href``/``src`` attributes) whose relative or own-repo ``blob|tree/main``
  targets resolve inside the repository;
- ``#anchor`` fragments against ATX headings (``#``..``######``) and HTML
  ``<a id/name>`` anchors in the target Markdown file;
- trailing whitespace and merge-conflict markers on each line.

Supported-syntax limits: line-wrapped link labels or targets, linked-image
destinations (``[![alt](img)](url)``), reference-style links, setext headings,
and some GitHub slug forms (such as non-ASCII stripping or complex inline
formatting) are not covered, and a Markdown hard break is flagged as trailing
whitespace. Links to other hosts and other repositories are not fetched. Uses
only the Python standard library. Exit 0 when clean, 1 when not.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

LINK = re.compile(r"!?\[[^\]]*\]\(\s*(?:<([^<>\n]+)>|([^)\s]+))(?:\s+\"[^\"]*\")?\s*\)")
HREF = re.compile(r"""(?:href|src)=["']([^"']+)["']""")
SKIP = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)
LINE_ANCHOR = re.compile(r"^L\d+(?:C\d+)?(?:-L\d+(?:C\d+)?)?$")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)")
CONFLICT = re.compile(r"^(?:<{7}|>{7})(?: |$)")


def tracked_files(root: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(root), "ls-files"], check=True,
                         capture_output=True, text=True).stdout
    return [line for line in out.splitlines() if line]


def slug(text: str) -> str:
    """GitHub heading anchor: lower case, drop punctuation, spaces to '-'."""
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("`", "").strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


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


def anchors(path: Path) -> set[str]:
    found: set[str] = set()
    seen: dict[str, int] = {}
    for _, line in unfenced_lines(path.read_text(encoding="utf-8")):
        m = HEADING.match(line)
        if not m:
            continue
        base = slug(m.group(2))
        n = seen.get(base, 0)
        seen[base] = n + 1
        found.add(base if n == 0 else f"{base}-{n}")
    for m in re.finditer(r"""<a\s+(?:name|id)=["']([^"']+)["']""",
                         path.read_text(encoding="utf-8")):
        found.add(m.group(1))
    return found


def link_targets(text: str):
    for number, line in unfenced_lines(text):
        stripped = re.sub(r"`[^`]*`", "", line)
        for m in LINK.finditer(stripped):
            yield number, m.group(1) or m.group(2)
        for m in HREF.finditer(stripped):
            yield number, m.group(1)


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
