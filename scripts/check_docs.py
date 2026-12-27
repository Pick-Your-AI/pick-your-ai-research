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
BLOCKQUOTE_MARKER = re.compile(r"^ {0,3}> ?")
LIST_MARKER = re.compile(r"^( {0,3})([-+*]|(\d{1,9})[.)])(?:( +)(.*)|)$")
ATX_HEADING_OPEN = re.compile(r"^ {0,3}#{1,6}(?: +|$)")
SETEXT_UNDERLINE = re.compile(r"^ {0,3}(?:=+|-+) *$")
FENCE_OPEN = re.compile(r"^( {0,3})(`{3,}|~{3,})(.*)$")
FENCE_CLOSE = re.compile(r"^( {0,3})(`{3,}|~{3,}) *$")
THEMATIC_BREAK = re.compile(r"^ {0,3}(?:(?:\* *){3,}|(?:- *){3,}|(?:_ *){3,})$")
TABLE_DELIM_CELL = re.compile(r"^ *:?-+:? *$")
ANCHOR_TAG = re.compile(r"""<a\s((?:[^>"']|"[^"]*"|'[^']*')*)>""", re.I)
HTML_ATTR = re.compile(
    r"""([a-zA-Z_:][\w:.-]*)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'<>`]+)))?"""
)
CONFLICT = re.compile(r"^(?:<{7}|>{7})(?: |$)")


def tracked_files(root: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(root), "ls-files"], check=True,
                         capture_output=True, text=True).stdout
    return [line for line in out.splitlines() if line]


def _match_containers(
    expanded: str, containers: list[tuple[str, int, bool]]
) -> tuple[list[tuple[str, int, bool]], str]:
    """Match open CommonMark blockquote/list containers against a tab-expanded line."""
    pos = 0
    matched: list[tuple[str, int, bool]] = []
    for kind, req_indent, saw_content in containers:
        rest = expanded[pos:]
        if kind == "quote":
            m = BLOCKQUOTE_MARKER.match(rest)
            if not m:
                break
            pos += m.end()
            matched.append((kind, req_indent, True))
        else:
            if not rest.strip():
                if not saw_content:
                    break
                pos = len(expanded)
                matched.append((kind, req_indent, True))
                continue
            spaces = len(rest) - len(rest.lstrip(" "))
            if spaces < req_indent:
                break
            pos += req_indent
            matched.append((kind, req_indent, True))
    return matched, expanded[pos:]


def _parse_list_marker(
    rest: str, interrupting_para: bool
) -> tuple[int, bool, str] | None:
    """Parse a CommonMark list marker at the start of a tab-expanded line slice."""
    m = LIST_MARKER.match(rest)
    if not m:
        return None
    leading, marker, digits, spaces, after = (
        m.group(1), m.group(2), m.group(3), m.group(4) or "", m.group(5) or ""
    )
    is_empty = not after.strip()
    if interrupting_para:
        if is_empty:
            return None
        if digits is not None and int(digits) != 1:
            return None
    base = len(leading) + len(marker)
    if is_empty:
        return base + 1, False, ""
    if len(spaces) >= 5:
        return base + 1, True, spaces[1:] + after
    return base + len(spaces), True, after


def _open_fence(rest: str) -> tuple[str, int] | None:
    """Return (fence_char, fence_len) if `rest` opens a CommonMark fenced code block."""
    m = FENCE_OPEN.match(rest)
    if not m:
        return None
    marker, info = m.group(2), m.group(3)
    if marker[0] == "`" and "`" in info:
        return None
    return marker[0], len(marker)


def _unescaped_pipes(text: str) -> list[int]:
    return [
        i for i, ch in enumerate(text)
        if ch == "|" and (i == 0 or text[i - 1] != "\\")
    ]


def _split_table_cells(text: str) -> list[str]:
    s = text.strip()
    pipes = _unescaped_pipes(s)
    start = 1 if pipes and pipes[0] == 0 else 0
    end = len(s) - 1 if pipes and pipes[-1] == len(s) - 1 and len(s) - 1 >= start else len(s)
    inner_pipes = [p for p in pipes if start <= p < end]
    cells: list[str] = []
    pos = start
    for p in inner_pipes:
        cells.append(s[pos:p])
        pos = p + 1
    cells.append(s[pos:end])
    return cells


def _table_delimiter_count(rest: str) -> int:
    """Return column count if `rest` is a valid GFM table delimiter row, else 0."""
    if rest.startswith("    "):
        return 0
    if _parse_list_marker(rest, interrupting_para=True) is not None:
        return 0
    s = rest.strip()
    if not _unescaped_pipes(s):
        return 0
    cells = _split_table_cells(s)
    if not cells or not all(TABLE_DELIM_CELL.match(cell) for cell in cells):
        return 0
    return len(cells)


def _starts_gfm_table(
    lines: list[str],
    index: int,
    containers: list[tuple[str, int, bool]],
    header_rest: str,
) -> bool:
    """Return True if `lines[index]` and `lines[index + 1]` begin a GFM table."""
    if index + 1 >= len(lines):
        return False
    next_matched, next_rest = _match_containers(
        lines[index + 1].expandtabs(4), containers
    )
    if len(next_matched) != len(containers):
        return False
    delim_cols = _table_delimiter_count(next_rest)
    return bool(delim_cols and len(_split_table_cells(header_rest)) == delim_cols)


def _open_line_blocks(
    rest: str, all_matched: bool, in_para: bool
) -> tuple[list[tuple[str, int, bool]], str, str | None, tuple[str, int] | None]:
    """Parse newly opened containers and any leaf block marker from `rest`."""
    new_containers: list[tuple[str, int, bool]] = []
    cur = rest
    interrupting_para = all_matched and in_para
    while True:
        if not cur.strip():
            return new_containers, cur, "blank", None
        if cur.startswith("    "):
            if new_containers or not in_para:
                return new_containers, cur, "indented", None
            return new_containers, cur, None, None
        m = BLOCKQUOTE_MARKER.match(cur)
        if m:
            new_containers.append(("quote", 0, True))
            cur = cur[m.end():]
            interrupting_para = False
            continue
        if THEMATIC_BREAK.match(cur):
            return new_containers, cur, "break", None
        parsed_list = _parse_list_marker(cur, interrupting_para)
        if parsed_list is not None:
            req_indent, saw_content, cur = parsed_list
            new_containers.append(("list", req_indent, saw_content))
            interrupting_para = False
            continue
        opened_fence = _open_fence(cur)
        if opened_fence is not None:
            return new_containers, cur, "fence", opened_fence
        if ATX_HEADING_OPEN.match(cur):
            return new_containers, cur, "heading", None
        if all_matched and not new_containers and in_para and SETEXT_UNDERLINE.match(cur):
            return new_containers, cur, "setext", None
        return new_containers, cur, None, None


def strip_inline_code(text: str) -> str:
    """Replace CommonMark inline code spans with spaces while preserving newlines."""
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n and text[i + 1] in ("\\", "`"):
            out.append(text[i : i + 2])
            i += 2
            continue
        if ch != "`":
            out.append(ch)
            i += 1
            continue
        end = i
        while end < n and text[end] == "`":
            end += 1
        tick_len = end - i
        j = end
        close_end = -1
        while j < n:
            if text[j] == "`":
                k = j
                while k < n and text[k] == "`":
                    k += 1
                if k - j == tick_len:
                    close_end = k
                    break
                j = k
            else:
                j += 1
        if close_end != -1:
            newlines = text.count("\n", i, close_end)
            out.append("\n".join(" " for _ in range(newlines + 1)))
            i = close_end
        else:
            out.append(text[i:end])
            i = end
    return "".join(out)


def _strip_table_row_inline_code(line: str) -> str:
    """Strip inline code spans within each cell of a GFM table row."""
    pipes = _unescaped_pipes(line)
    if not pipes:
        return strip_inline_code(line)
    parts: list[str] = []
    pos = 0
    for p in pipes:
        parts.append(strip_inline_code(line[pos:p]))
        parts.append("|")
        pos = p + 1
    parts.append(strip_inline_code(line[pos:]))
    return "".join(parts)


def _scan_blocks(text: str):
    """Yield (block_kind, entries) outside CommonMark fenced code blocks.

    Each entry is (1-based line_number, raw_line, container_stripped_text).
    block_kind is ``"para"``, ``"table_row"``, or ``"leaf"``.
    """
    lines = text.splitlines()
    buf: list[tuple[int, str, str]] = []
    containers: list[tuple[str, int, bool]] = []
    fence: tuple[str, int] | None = None
    in_para = False
    in_table = False
    table_delim_pending = False

    def flush():
        if buf:
            chunk = list(buf)
            buf.clear()
            return ("para", chunk)
        return None

    for i, raw_line in enumerate(lines):
        number = i + 1
        expanded = raw_line.expandtabs(4)
        matched, rest = _match_containers(expanded, containers)
        all_matched = len(matched) == len(containers)

        if fence is not None:
            if all_matched:
                containers = matched
                fence_char, fence_len = fence
                m = FENCE_CLOSE.match(rest)
                if m and m.group(2)[0] == fence_char and len(m.group(2)) >= fence_len:
                    fence = None
                continue
            containers = matched
            fence = None
            in_para = False
            all_matched = True

        if in_table:
            if table_delim_pending:
                table_delim_pending = False
                containers = matched
                yield ("leaf", [(number, raw_line, rest)])
                continue
            if all_matched and rest.strip():
                new_c, _cur, leaf_kind, _f = _open_line_blocks(
                    rest, all_matched=True, in_para=False
                )
                if not new_c and leaf_kind is None:
                    containers = matched
                    yield ("table_row", [(number, raw_line, rest)])
                    continue
            in_table = False
            containers = matched
            all_matched = True

        if not rest.strip():
            flushed = flush()
            if flushed is not None:
                yield flushed
            containers = matched
            in_para = False
            yield ("leaf", [(number, raw_line, rest)])
            continue

        new_containers, cur_rest, leaf_kind, opened_fence = _open_line_blocks(
            rest, all_matched, in_para
        )
        if leaf_kind == "fence":
            flushed = flush()
            if flushed is not None:
                yield flushed
            containers = matched + new_containers
            fence = opened_fence
            in_para = False
            continue

        if (leaf_kind is None
                and (all_matched or new_containers or not in_para)
                and _starts_gfm_table(lines, i, matched + new_containers, cur_rest)):
            flushed = flush()
            if flushed is not None:
                yield flushed
            containers = matched + new_containers
            in_para = False
            in_table = True
            table_delim_pending = True
            yield ("table_row", [(number, raw_line, cur_rest)])
            continue

        if leaf_kind == "setext":
            flushed = flush()
            if flushed is not None:
                yield flushed
            containers = matched
            in_para = False
            yield ("leaf", [(number, raw_line, cur_rest)])
        elif leaf_kind is not None:
            flushed = flush()
            if flushed is not None:
                yield flushed
            containers = matched + new_containers
            in_para = False
            yield ("leaf", [(number, raw_line, cur_rest)])
        elif new_containers:
            flushed = flush()
            if flushed is not None:
                yield flushed
            containers = matched + new_containers
            in_para = True
            buf.append((number, raw_line, cur_rest))
        elif all_matched:
            containers = matched
            in_para = True
            buf.append((number, raw_line, cur_rest))
        elif in_para:
            buf.append((number, raw_line, cur_rest))
        else:
            flushed = flush()
            if flushed is not None:
                yield flushed
            containers = matched
            in_para = True
            buf.append((number, raw_line, cur_rest))

    flushed = flush()
    if flushed is not None:
        yield flushed


def slug(text: str) -> str:
    """GitHub heading anchor: lower case, drop punctuation, spaces to '-'."""
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("`", "").strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def unfenced_lines(text: str):
    """Yield source line numbers and text outside Markdown code fences."""
    for _, entries in _scan_blocks(text):
        for number, raw_line, _ in entries:
            yield number, raw_line


def _extract_html_anchors(text: str, found: set[str]) -> None:
    for tag in ANCHOR_TAG.finditer(text):
        for attr in HTML_ATTR.finditer(tag.group(1)):
            if attr.group(1).lower() in ("id", "name"):
                val = attr.group(2) or attr.group(3) or attr.group(4) or ""
                if val:
                    found.add(val.lower())


def anchors(path: Path) -> set[str]:
    found: set[str] = set()
    seen: dict[str, int] = {}
    text = path.read_text(encoding="utf-8")
    raw_para_buf: list[str] = []
    last_para_line: int | None = None

    def flush_raw_para() -> None:
        if raw_para_buf:
            _extract_html_anchors("\n".join(raw_para_buf), found)
            raw_para_buf.clear()

    for kind, entries in _scan_blocks(text):
        for _, raw_line, _ in entries:
            m = HEADING.match(raw_line)
            if m:
                base = slug(m.group(2))
                n = seen.get(base, 0)
                seen[base] = n + 1
                found.add(base if n == 0 else f"{base}-{n}")
        first_line = entries[0][0]
        starts_with_gt = entries[0][1].lstrip(" \t").startswith(">")
        if kind == "para":
            stripped_raw = strip_inline_code("\n".join(raw for _, raw, _ in entries))
            if (last_para_line is not None
                    and first_line == last_para_line + 1
                    and starts_with_gt):
                raw_para_buf.append(stripped_raw)
            else:
                flush_raw_para()
                raw_para_buf.append(stripped_raw)
            last_para_line = entries[-1][0]
            if starts_with_gt:
                stripped_content = strip_inline_code("\n".join(c for _, _, c in entries))
                _extract_html_anchors(stripped_content, found)
        else:
            if kind == "table_row":
                stripped = "\n".join(
                    _strip_table_row_inline_code(raw) for _, raw, _ in entries
                )
            else:
                stripped = strip_inline_code("\n".join(raw for _, raw, _ in entries))
            if (kind == "leaf"
                    and last_para_line is not None
                    and first_line == last_para_line + 1
                    and starts_with_gt):
                raw_para_buf.append(stripped)
                flush_raw_para()
            else:
                flush_raw_para()
                _extract_html_anchors(stripped, found)
            last_para_line = None
    flush_raw_para()
    return found


def link_targets(text: str):
    for kind, entries in _scan_blocks(text):
        if kind == "table_row":
            for number, raw_line, _ in entries:
                stripped = _strip_table_row_inline_code(raw_line)
                for m in LINK.finditer(stripped):
                    yield number, m.group(1) or m.group(2)
                for m in HREF.finditer(stripped):
                    yield number, m.group(1)
        elif kind == "para":
            stripped = strip_inline_code("\n".join(raw for _, raw, _ in entries))
            for (number, _, _), line in zip(entries, stripped.split("\n")):
                for m in LINK.finditer(line):
                    yield number, m.group(1) or m.group(2)
                for m in HREF.finditer(line):
                    yield number, m.group(1)
        else:
            for number, raw_line, _ in entries:
                stripped = strip_inline_code(raw_line)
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
