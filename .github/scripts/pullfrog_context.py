"""Collect inert, revision-bound evidence for a Pullfrog review workflow."""

import argparse
import base64
from fnmatch import fnmatchcase
import hashlib
import json
import os
import struct
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
from xml.parsers import expat


MAX_DIFF_BYTES = 12_000_000
MAX_CONTEXT_BYTES = 512_000
CHUNK_BYTES = 8_000
FINAL_CHECK = "Pullfrog / Final merge review"


# Mirrors the area selectors in the website's existing pullfrog-specialists.yml.
WEBSITE_AREAS = {
    "security": ("src/*", "public/*.js", "index.html", "public/.htaccess", "package.json",
                 "package-lock.json", "vite.config.ts", "scripts/*"),
    "ci-infra": (".github/workflows/*", ".github/dependabot.yml", "scripts/*", "public/.htaccess",
                 "vite.config.ts", "package.json", "*playwright*.ts", "tsconfig*.json",
                 ".brand-check.yml", "tests/e2e-live/*", "eslint.config.js", ".prettier*"),
    "frontend-a11y": ("src/*.tsx", "src/*.ts", "src/*.css", "index.html", "public/*"),
    "data-contracts": ("contracts/*", "src/contracts/*", "src/domain/*", "src/data/*", "src/lib/*",
                       "scripts/contracts.mjs", "src/features/builder/*", "src/components/status.tsx",
                       "src/app/queries.ts", "src/app/builder-context.tsx",
                       "tests/unit/*contract*", "tests/unit/evaluator-parity*"),
    "docs": ("*.md", "docs/*"),
}


def repository_review_focus():
    value = os.environ.get("PULLFROG_REVIEW_FOCUS", "")
    plain = "".join(char if char.isprintable() else " " for char in value)
    return " ".join(plain.split())[:1200].rstrip()


def focus_digest(focus):
    return hashlib.sha256(focus.encode("utf-8")).hexdigest()


def logged_review(log, receipt, focus):
    # Both lines are emitted by the trusted Python step. An older job lacking
    # a focus receipt cannot establish equivalence with the current settings.
    expected = {receipt, "Repository review focus ID: " + focus_digest(focus)}
    for row in log.decode("utf-8", errors="replace").splitlines():
        match = re.fullmatch(r"\d{4}-\d{2}-\d{2}T[0-9:.]+Z (.+)", row)
        if match:
            expected.discard(match[1])
    return not expected


class Unready(Exception):
    """The request is not eligible or its candidate has changed."""


class GitHub:
    def __init__(self, repository, number, token):
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", repository) or number < 1:
            raise ValueError("Invalid repository or pull request")
        self.repository = repository
        self.number = number
        self.token = token
        self.path = f"/repos/{repository}"

    def request(self, path, query=None, data=None):
        uri = "https://api.github.com" + path
        if query:
            uri += "?" + urlencode(query)
        req = Request(uri, headers={
            "Authorization": "Bearer " + self.token,
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "pullfrog-review-context",
        }, data=json.dumps(data).encode() if data else None)
        try:
            with urlopen(req, timeout=45) as response:
                return json.load(response)
        except HTTPError as exc:
            raise RuntimeError(f"GitHub returned HTTP {exc.code} for {path}") from None

    def pages(self, path, key=None, **query):
        for page in range(1, 21):
            data = self.request(self.path + path, query | {"page": page, "per_page": 100})
            batch = data[key] if key else data
            yield from batch
            if len(batch) < 100:
                return
        raise ValueError("GitHub evidence exceeds the pagination limit")

    def pull(self):
        pr = self.request(self.path + f"/pulls/{self.number}")
        if pr["state"] != "open" or pr["draft"]:
            raise Unready("The pull request is closed or in draft")
        return pr

    def linked_issues(self):
        owner, name = self.repository.split("/")
        query = """
        query($owner:String!, $name:String!, $number:Int!, $after:String) {
          repository(owner:$owner,name:$name) {
            pullRequest(number:$number) {
              closingIssuesReferences(first:50,after:$after) {
                pageInfo { hasNextPage endCursor }
                nodes { number repository { nameWithOwner } }
              }
            }
          }
        }"""
        variables = dict(owner=owner, name=name, number=self.number, after=None)
        result = []
        for _ in range(10):
            data = self.request("/graphql", data={"query": query, "variables": variables})
            if data.get("errors"):
                raise ValueError("GitHub could not verify linked issues")
            linked = data["data"]["repository"]["pullRequest"]["closingIssuesReferences"]
            # A closing reference can target another repository. Resolve issue
            # bodies exclusively through this repository, regardless of token access.
            numbers = [int(node["number"]) for node in linked["nodes"]
                       if node["repository"]["nameWithOwner"].casefold() == self.repository.casefold()]
            if numbers:
                projection = " ".join(f"i{n}:issue(number:{n}){{number title body}}" for n in numbers)
                detail = self.request("/graphql", data={
                    "query": "query($owner:String!,$name:String!){repository(owner:$owner,name:$name){"
                             + projection + "}}",
                    "variables": {"owner":owner,"name":name},
                })
                if detail.get("errors") or not detail["data"]["repository"]:
                    raise ValueError("GitHub could not verify same-repository issue details")
                for n in numbers:
                    issue = detail["data"]["repository"].get(f"i{n}")
                    if not issue or issue["number"] != n:
                        raise ValueError("A linked issue changed during evidence collection")
                    result.append({**issue, "repository":{"nameWithOwner":self.repository}})
            if not linked["pageInfo"]["hasNextPage"]:
                return result
            variables["after"] = linked["pageInfo"]["endCursor"]
        raise ValueError("Too many linked issues")

    def playbooks(self, pr, paths):
        if (self.repository.casefold() != "pick-your-ai/pick-your-ai-website"
                or pr["base"]["ref"] != pr["base"]["repo"]["default_branch"]):
            return []
        base = pr["base"]["sha"]
        result = []
        for area, patterns in WEBSITE_AREAS.items():
            source = f".github/pullfrog/{area}-review.md"
            include = patterns + (source, ".github/workflows/pullfrog-specialists.yml")
            if not any(fnmatchcase(path, pattern) for path in paths for pattern in include):
                continue
            obj = self.request(self.path + "/contents/" + source, {"ref":base})
            if obj.get("type") != "file" or obj.get("encoding") != "base64" or obj["size"] > 16_384:
                raise ValueError("Cannot verify the website's trusted reviewer checklist")
            markdown = base64.b64decode(obj["content"]).decode("utf-8")
            section = re.search(r"^## What to check[ \t]*\n(.*?)(?=^## |\Z)", markdown, flags=re.M | re.S)
            checks = [line[2:].strip() for line in section[1].splitlines() if line.startswith("- ")] if section else []
            if not checks or any(len(json.dumps(check)) > 1200 for check in checks):
                raise ValueError("Cannot read the website's scoped checklist within the review budget")
            result.append({"area":area, "source":source, "base_sha":base, "checklist":checks})
        return result

    def snapshot(self, final):
        pr = self.pull()
        head, ref = pr["head"]["sha"], pr["base"]["ref"]
        # The PR object's base.sha can lag the branch even after GitHub rebuilds
        # its test merge. The branch ref is authoritative for a currently mergeable candidate.
        base = self.request(self.path + "/git/ref/heads/" + quote(ref, safe="/"))["object"]["sha"]
        pr["base"]["sha"] = base
        for name, sha in [("EXPECTED_HEAD", head), ("EXPECTED_BASE", base)]:
            if os.environ.get(name) and sha != os.environ[name]:
                raise Unready("The requested pull request revision changed")
            if not re.fullmatch(r"[a-f0-9]{40}", sha):
                raise ValueError("Invalid revision returned by GitHub")
        ci = []
        if final:
            actor = os.environ.get("ACTOR") or os.environ["GITHUB_ACTOR"]
            permission = self.request(self.path + f"/collaborators/{quote(actor, safe='')}/permission")
            if permission["permission"] not in ("admin", "write", "maintain"):
                raise Unready("A maintainer must request the final review")
            if ref != pr["base"]["repo"]["default_branch"]:
                raise Unready("The final review targets the protected default branch")
            candidate = pr["merge_commit_sha"]
            if pr.get("mergeable") is not True or not candidate:
                raise Unready("GitHub has not verified a mergeable candidate")
            parents = self.request(self.path + "/git/commits/" + candidate)["parents"]
            if [p["sha"] for p in parents] != [base, head]:
                raise Unready("The merge candidate has changed")
            ci = self.ci_status([head, candidate])
        return pr, ci

    def ci_status(self, revisions):
        result = []
        # Required checks can attach to the head or to GitHub's test merge revision.
        for sha in dict.fromkeys(revisions):
            for check in self.pages("/commits/" + sha + "/check-runs", "check_runs", filter="latest"):
                if check["name"] == FINAL_CHECK:
                    continue
                state = check["conclusion"] if check["status"] == "completed" else check["status"]
                result.append({"sha": sha, "name": check["name"], "state": state})
            seen = set()
            for status in self.pages("/commits/" + sha + "/statuses"):
                name = status["context"]
                if name == FINAL_CHECK or name in seen:
                    continue
                seen.add(name)
                result.append({"sha": sha, "name": name, "state": status["state"]})
        if not any(c["state"] == "success" for c in result):
            raise Unready("There is no successful CI evidence for this candidate")
        if any(c["state"] not in {"success", "neutral", "skipped"} for c in result):
            raise Unready("CI has unfinished or unsuccessful checks")
        return result

    def prior_routine_head(self, pr, focus):
        before = os.environ.get("PRIOR_HEAD", "")
        if not re.fullmatch(r"[a-f0-9]{40}", before) or before == pr["head"]["sha"]:
            return None
        label = f"PR #{self.number} reviewed against {pr['base']['sha']}"
        expected_url = re.compile(re.escape(f"https://github.com/{self.repository}/actions/runs/") + r"(\d+)/?$")
        for item in self.pages("/commits/" + before + "/statuses"):
            if item["context"] != "Pullfrog / Routine review":
                continue
            run_id = expected_url.fullmatch(item.get("target_url") or "")
            if (item["state"] != "success" or item["description"] != label
                    or (item.get("creator") or {}).get("login") != "github-actions[bot]" or not run_id):
                return None
            if self.verified_publication(run_id[1], pr, before, focus):
                return before
            return None
        return None

    def verified_publication(self, run_id, pr, before, focus):
        # All Actions workflows share the same status creator. Accept an incremental
        # baseline only after the trusted publisher attests this exact PR, head and base.
        # Older runs and expired logs fall back to a full review.
        try:
            run = self.request(self.path + "/actions/runs/" + run_id)
            if (run["conclusion"] != "success" or run["path"] != ".github/workflows/pullfrog-routine.yml"
                    or run["event"] not in {"pull_request_target", "workflow_dispatch"}
                    or run["head_sha"] != pr["base"]["sha"]):
                return False
            jobs = self.request(self.path + f"/actions/runs/{run_id}/attempts/{int(run['run_attempt'])}/jobs",
                                {"per_page":100})["jobs"]
            matches = [j for j in jobs if j["name"] == "publish" and j["conclusion"] == "success"]
            if len(matches) != 1:
                return False
            log = subprocess.run(["gh", "api", "--allow-escape-sequences", f"repos/{self.repository}/actions/jobs/{int(matches[0]['id'])}/logs"],
                                 stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=30,
                                 env=os.environ | {"GH_TOKEN":self.token})
            if log.returncode:
                return False
            receipt = f"Pullfrog routine published: pr={self.number} head={before} base={pr['base']['sha']}"
            return logged_review(log.stdout, receipt, focus)
        except (RuntimeError, OSError, ValueError, KeyError, subprocess.SubprocessError):
            return False

    def discussions(self, paths, final):
        # Only submitted review evidence is relevant. Empty approval records and
        # dismissed feedback should not crowd out the actual code under review.
        reviews = {}
        for r in self.pages(f"/pulls/{self.number}/reviews"):
            if r.get("state") in {"PENDING", "DISMISSED"} or not (r.get("body") or "").strip():
                continue
            key = (r["state"], r["body"])
            reviews[key] = {k:r.get(k) for k in ("state", "body", "commit_id", "submitted_at")}
        comments = []
        for c in self.pages(f"/pulls/{self.number}/comments"):
            if not (c.get("body") or "").strip() or (not final and c.get("path") not in paths):
                continue
            comments.append({k:c.get(k) for k in ("path", "line", "body", "commit_id", "in_reply_to_id")})
        return list(reviews.values()), comments


SOURCE_SUFFIXES = {
    ".c", ".cc", ".cpp", ".cs", ".go", ".h", ".hpp", ".java", ".js", ".jsx", ".kt",
    ".kts", ".m", ".mm", ".php", ".py", ".rb", ".rs", ".scala", ".sh", ".sql",
    ".swift", ".ts", ".tsx", ".yaml", ".yml", ".vue", ".svelte", ".gql", ".graphql", ".proto",
}
GENERIC_NAMES = {"__init__", "index", "main", "app", "test", "tests", "spec", "lib", "utils", "config"}
DECLARATION = re.compile(r"\b(?:def|class|function|func|interface|enum|struct|trait|fn|type|export const)\s+([a-zA-Z_]\w{2,70})")


def related_sources(git, changes, sections):
    # Rank filenames using tree metadata; inspect only a small set of relevant source blobs.
    changed = {entry["path"] for entry in changes}
    stems, symbols, directories = set(), set(), set()
    for entry, section in zip(changes, sections):
        path = PurePosixPath(entry["path"])
        if path.suffix.lower() not in SOURCE_SUFFIXES | {".json", ".toml", ".html", ".css", ".xml"}:
            continue
        directories.add(path.parent)
        if len(path.stem) >= 3 and path.stem.lower() not in GENERIC_NAMES:
            stems.add(path.stem)
        for line in section.splitlines():
            if line.startswith(("+", "-")) and not line.startswith(("+++", "---")):
                symbols.update(DECLARATION.findall(line[:1500]))
    if not directories:
        return [], []
    terms = sorted(stems | symbols, key=lambda s: (-len(s), s))[:48]
    if not terms:
        return [], ["No module or declaration name distinguished a direct consumer."]
    term_pattern = re.compile(r"(?<![A-Za-z0-9_])(?:" + "|".join(re.escape(s) for s in terms) + r")(?![A-Za-z0-9_])")
    ranked = []
    raw_tree = git("ls-tree", "-r", "-z", "refs/heads/candidate")
    for line in raw_tree.split(b"\0"):
        if not line:
            continue
        meta, raw_path = line.split(b"\t", 1)
        mode, kind, oid = meta.decode("ascii").split()
        path = PurePosixPath(raw_path.decode("utf-8"))
        if mode not in ("100644", "100755") or kind != "blob" or str(path) in changed or path.suffix.lower() not in SOURCE_SUFFIXES:
            continue
        if any(part in {".git", "node_modules", "vendor", "build", "dist", "target", "fixtures", "generated"} for part in path.parts):
            continue
        low = str(path).lower()
        test = bool(re.search(r"(?:^|[/_.-])(tests?|specs?|__tests__)(?:[/_.-]|$)|(?:test|spec)\.",low))
        named = any(stem.lower() in low for stem in stems)
        adjacent = path.parent in directories
        if named or adjacent or test:
            ranked.append((-(4*named + 2*adjacent + test), str(path), oid, named and test))
    snippets = []
    selected = sorted(ranked)[:36]
    if selected:
        # Request the selected blobs as Git's lazy fetch does. Advertising the
        # commits in a partial clone can incorrectly imply we have their blobs.
        git("-c", "fetch.negotiationAlgorithm=noop", "fetch", "--quiet",
            "--no-tags", "--no-recurse-submodules", "--no-write-fetch-head",
            "--filter=blob:none", "origin", *sorted({item[2] for item in selected}), fetch=True)
    for _, path, oid, named_test in selected:
        if int(git("cat-file", "-s", oid, fetch=True)) > 180_000:
            continue
        data = git("cat-file", "blob", oid, fetch=True)
        if b"\0" in data:
            continue
        lines = data.decode("utf-8", errors="replace").splitlines()
        found = [i for i, line in enumerate(lines) if term_pattern.search(line[:2500])]
        if not found and named_test:
            found = [i for i,line in enumerate(lines) if re.search(r"\b(test\w*|describe|it)\s*\(", line)]
        if not found:
            continue
        # One concrete occurrence + surrounding statements per selected file; references, not proof.
        line = found[0]
        start, stop = max(0, line-4), min(len(lines),line+5)
        sample = lines[start:stop]
        if any(len(s) > 1200 for s in sample):
            continue
        snippets.append({"path":path, "start_line":start + 1, "end_line":stop,
                         "matched_line":line + 1, "lines":sample})
        if len(snippets) >= 12:
            break
    return snippets, ["Related source is a bounded sample of untouched tests, caller references and imports. "
                      "If a material contractual or behavioral claim requires a missing caller or test, mark that part incomplete."]


def asset_signature(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n") and data[12:16] == b"IHDR" and len(data) >= 24:
        return {"type":"png", "width":int.from_bytes(data[16:20], "big"), "height":int.from_bytes(data[20:24], "big")}
    if data.startswith((b"GIF87a", b"GIF89a")) and len(data) >= 10:
        width, height = struct.unpack("<HH", data[6:10])
        return {"type":"gif", "width":width, "height":height}
    if data.startswith(b"\xff\xd8\xff"):
        return {"type":"jpeg"}
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return {"type":"webp"}
    if data[:4] == b"\x00\x00\x01\x00":
        return {"type":"ico"}
    return {"type":"unknown"}


def summarize_geometry(raw):
    # Only the literal numeric d/points attribute on an actual SVG geometry element is replaced.
    # Expat gives byte offsets into the original XML, so comments, CSS, script, labels, URLs,
    # other attributes, namespace declarations and processing instructions remain byte-for-byte.
    if re.search(br"<!\s*(?:DOCTYPE|ENTITY)", raw, re.I):
        return raw, 0
    parser = expat.ParserCreate(namespace_separator="}")
    spans = []
    attr = re.compile(br"""(?:^|\s)([\w:.-]+)\s*=\s*(["'])(.*?)\2""", re.S)
    tag = re.compile(br"""<(?:[^>"']+|"[^"]*"|'[^']*')*>""")
    numeric_path = re.compile(br"[0-9+.,\seE/MmZzLlHhVvCcSsQqTtAa-]+")
    numeric_points = re.compile(br"[0-9+.,\seE-]+")
    def start(name, _attributes):
        if name not in ("http://www.w3.org/2000/svg}path", "http://www.w3.org/2000/svg}polygon",
                        "http://www.w3.org/2000/svg}polyline"):
            return
        begin = parser.CurrentByteIndex
        opening = tag.match(raw, begin)
        if not opening:
            return
        field = b"d" if name.endswith("}path") else b"points"
        grammar = numeric_path if field == b"d" else numeric_points
        for match in attr.finditer(raw, begin, opening.end()):
            value = match.group(3)
            if match.group(1) == field and len(value) > 160 and grammar.fullmatch(value):
                spans.append(match.span(3))
    parser.StartElementHandler = start
    try:
        parser.Parse(raw, True)
    except expat.ExpatError:
        return raw, 0
    fragments, end = [], 0
    for first, last in spans:
        fragments.extend([raw[end:first], b"[numeric rendering geometry]"])
        end = last
    fragments.append(raw[end:])
    return b"".join(fragments), len(spans)


def changed_line_ranges(section):
    """Return inclusive added-line ranges in the original new-side source file."""
    ranges = []
    current = None
    for line in section.split("\n"):
        if line.startswith("@@ "):
            hunk = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@", line)
            if not hunk:
                raise ValueError("Invalid Git patch hunk")
            current = int(hunk[1])
        elif current is not None and line.startswith("+"):
            if ranges and ranges[-1][1] + 1 == current:
                ranges[-1][1] = current
            else:
                ranges.append([current, current])
            current += 1
        elif current is not None and line.startswith(" "):
            current += 1
    return ranges


def compact_svg(section, entry, git, git_env):
    # A minified SVG is typically one line. Splitting losslessly into literal XML tokens
    # lets Git omit unchanged spans without hiding edits to attributes, scripts or text.
    if not entry["path"].lower().endswith(".svg") or len(section) < 40_000:
        return section
    if not all(ref and ref["mode"] == "100644" and ref.get("bytes", 0) <= 16_000_000
               for ref in (entry["old"], entry["new"])):
        return section
    source = str(PurePosixPath(entry["path"]).with_suffix(".mmd"))
    generated = (entry["path"].startswith("docs/") and
                 bool(git("ls-tree", "-z", "refs/heads/candidate", "--", source)))
    geometry = {}
    with tempfile.TemporaryDirectory(prefix="review-svg-") as td:
        paths = []
        for side in ("old", "new"):
            raw = git("cat-file", "blob", entry[side]["id"], fetch=True)
            if generated:
                raw, geometry[side] = summarize_geometry(raw)
            text = raw.decode("utf-8")
            if len(text.splitlines()) > 8:
                return section
            dest = Path(td) / (side+".tokens")
            with dest.open("w", encoding="ascii") as stream:
                for token in re.finditer(r"""\s+|[<>="'/]|[^\s<>="'/]+""", text):
                    value = token.group()
                    for off in range(0, len(value), 256):
                        print(json.dumps(value[off:off+256], ensure_ascii=True), file=stream)
            paths.append(str(dest))
        proc = subprocess.run(["git", "diff", "--no-index", "--no-ext-diff", "--no-textconv",
                               "--no-color", "--unified=8", "--", *paths], cwd=td, env=git_env,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=60)
        if proc.returncode not in (0, 1):
            raise RuntimeError("Cannot verify minified asset token changes")
        result = proc.stdout.decode("ascii")
        raw_hunk = section.find("\n@@")
        mapped_hunk = result.find("\n@@")
        if raw_hunk < 0 or len(result) >= len(section):
            return section
        if any(geometry.values()):
            entry["render_source"] = source
            entry["numeric_geometry_fields"] = geometry
        if mapped_hunk < 0:
            if not any(geometry.values()):
                return section
            entry["representation"] = "Only summarized numeric geometry differs; all other literal SVG tokens match."
            return section[:raw_hunk] + "\nGenerated numeric rendering geometry changed. See file_inventory.\n"
        entry["representation"] = ("Lossless SVG token diff: each hunk line represents an original literal token fragment, "
                                   "including whitespace. Hunk coordinates count token fragments, not original source lines.")
        if any(geometry.values()):
            entry["representation"] += (" Long numeric path/point geometry in this generated diagram is summarized, "
                                        "with source path, field counts and blob identities in file_inventory.")
        return section[:raw_hunk] + result[mapped_hunk:]


def split_evidence(output, context):
    # Every shard is individually readable by tools with line and byte ceilings.
    # Each JSON string is a literal fragment; concatenating decoded lines/parts is lossless.
    names = []
    def store(value):
        def encode(fragment):
            line = json.dumps(fragment, ensure_ascii=True)
            if len(line) <= 1200:
                yield line + "\n"
            else:
                half = len(fragment) // 2
                yield from encode(fragment[:half])
                yield from encode(fragment[half:])
        parts, group, size = [], [], 0
        def flush():
            nonlocal group, size
            name = f"evidence-{len(names)+1:04d}.txt"
            if len(names) >= MAX_CONTEXT_BYTES // CHUNK_BYTES:
                raise ValueError("The complete review needs more than 64 evidence pages. Split the change or review the oversized material separately before retrying.")
            (output.parent/name).write_text("".join(group), encoding="ascii")
            names.append(name)
            parts.append(name)
            group, size = [], 0
        for fragment in value.splitlines(keepends=True):
            for line in encode(fragment):
                if size + len(line) > CHUNK_BYTES:
                    flush()
                group.append(line)
                size += len(line)
        if group:
            flush()
        return parts

    diff = context["diff"]
    context["diff_parts"] = []
    if len(json.dumps(diff)) > 1200:
        context["diff_parts"] = store(diff)
        context["diff"] = "Complete patch in diff_parts, in order."
    def externalize(item):
        if isinstance(item, dict):
            return {k:externalize(v) for k,v in item.items()}
        if isinstance(item, list):
            return [externalize(v) for v in item]
        if isinstance(item, str) and len(json.dumps(item)) > 1200:
            return {"text_parts":store(item)}
        return item

    # Keep code-facing identity fields and filename list exact.
    for field in ("body", "title", "issues", "prior_reviews", "review_comments", "related_sources"):
        context[field] = externalize(context[field])
    if any(len(json.dumps(path)) > 1400 for path in context["files"]):
        raise ValueError("A changed filename cannot be represented safely in the review manifest")
    context["evidence_files"] = names
    context["evidence_format"] = ("Read the complete diff or all listed diff_parts; read relevant text_parts in order. "
                                  "In evidence-*.txt each physical line is one JSON string fragment; concatenate decoded fragments without separators.")
    encoded = json.dumps(context, ensure_ascii=True, indent=2)
    packet_size = len(encoded) + sum((output.parent/name).stat().st_size for name in names)
    if packet_size > MAX_CONTEXT_BYTES:
        raise ValueError("The complete review packet exceeds 512 KB. Split the change or review the oversized material separately before retrying.")
    output.write_text(encoded, encoding="ascii")


def evidence_diff(client, pr, prior=None, final=False):
    # A fresh bare repository contains no PR checkout, hooks, local diff drivers or submodules.
    # Pass authentication only to fetch, scoped to github.com, with no token in argv or on disk.
    git_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k not in ("GH_TOKEN", "GITHUB_TOKEN")}
    git_env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0")
    auth = base64.b64encode(("x-access-token:" + client.token).encode()).decode()
    fetch_env = git_env | {"GIT_CONFIG_COUNT":"1", "GIT_CONFIG_KEY_0":"http.https://github.com/.extraheader",
                           "GIT_CONFIG_VALUE_0":"Authorization: Basic " + auth}
    with tempfile.TemporaryDirectory(prefix="review-evidence-") as directory:
        def git(*args, fetch=False, optional=False):
            proc = subprocess.run(["git", "-C", directory, *args], stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, timeout=180, env=fetch_env if fetch else git_env)
            if proc.returncode:
                if optional:
                    return b""
                raise RuntimeError("Git could not collect revision-bound evidence")
            return proc.stdout
        git("init", "--bare", "--quiet")
        url = "https://github.com/" + client.repository + ".git"
        git("remote", "add", "origin", url)
        git("config", "remote.origin.promisor", "true")
        git("config", "remote.origin.partialclonefilter", "blob:none")
        # GitHub tests a synthetic merge commit. A clean merge may use caller or
        # contract changes already on the base but absent from the PR head.
        review_sha = pr["merge_commit_sha"] if final else pr["head"]["sha"]
        pr_ref = f"refs/pull/{client.number}"
        refs = [f"+refs/heads/{pr['base']['ref']}:refs/heads/base",
                f"+{pr_ref}/{'merge' if final else 'head'}:refs/heads/candidate"]
        if final:
            refs.append(f"+{pr_ref}/head:refs/heads/pr-head")
        for depth in (128, 1024, 8192):
            git("fetch", "--quiet", "--no-tags", "--no-recurse-submodules", "--filter=blob:none", f"--depth={depth}", "origin", *refs, fetch=True)
            if (git("rev-parse", "refs/heads/base").decode().strip() != pr["base"]["sha"]
                    or git("rev-parse", "refs/heads/candidate").decode().strip() != review_sha):
                raise Unready("The pull request changed during evidence collection")
            if final:
                if (git("rev-parse", "refs/heads/pr-head").decode().strip() != pr["head"]["sha"]
                        or git("show", "-s", "--format=%P", review_sha).decode().split()
                        != [pr["base"]["sha"], pr["head"]["sha"]]):
                    raise Unready("The tested merge candidate changed during evidence collection")
                ancestor = pr["base"]["sha"]
                break
            ancestor = git("merge-base", "refs/heads/base", "refs/heads/candidate", optional=True).decode().strip()
            if ancestor:
                break
        else:
            raise ValueError("Cannot verify a common ancestor within the history window")
        start = ancestor
        if prior and not final:
            def is_ancestor(first, second):
                return subprocess.run(["git", "-C", directory, "merge-base", "--is-ancestor", first, second],
                                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                      env=git_env, timeout=30).returncode == 0
            if is_ancestor(ancestor, prior) and is_ancestor(prior, "refs/heads/candidate"):
                start = prior
        delta = (start, "refs/heads/candidate", "--")
        raw = git("diff", "--raw", "--no-abbrev", "--no-renames", "-z", *delta).rstrip(b"\0").split(b"\0")
        changes = []
        for metadata, path in zip(raw[::2], raw[1::2]):
            old_mode, new_mode, old_oid, new_oid, status = metadata.decode("ascii").removeprefix(":").split()
            def object_ref(mode, oid):
                return {"mode": mode, "id": oid} if mode != "000000" else None
            changes.append({"path":path.decode("utf-8"), "status":status,
                            "old":object_ref(old_mode, old_oid), "new":object_ref(new_mode, new_oid)})
        # Limit in-memory patch size; large textual diffs below the cap are sharded for individual reads.
        with tempfile.TemporaryFile() as patch:
            proc = subprocess.run(["git", "-C", directory, "diff", "--no-ext-diff", "--no-textconv",
                                   "--no-color", "--no-renames", "--full-index", "--unified=12", *delta], stdout=patch,
                                  stderr=subprocess.DEVNULL, env=fetch_env, timeout=120)
            if proc.returncode:
                raise RuntimeError("Git could not read every object in the requested diff")
            if patch.tell() > 64_000_000:
                raise ValueError(f"The complete {patch.tell()}-byte diff exceeds the review evidence budget")
            patch.seek(0)
            text = patch.read().decode("utf-8", errors="strict")
        # Diff has already prefetched necessary objects from the partial clone; request their sizes together.
        blobs = sorted({ref["id"] for c in changes for ref in (c["old"],c["new"])
                        if ref and ref["mode"] in ("100644", "100755", "120000")})
        sizes = subprocess.run(["git","-C",directory,"cat-file","--batch-check=%(objectname) %(objectsize)"],
                               input="".join(oid+"\n" for oid in blobs).encode("ascii"), stdout=subprocess.PIPE,
                               stderr=subprocess.DEVNULL, env=fetch_env, timeout=150, check=True).stdout
        by_oid = {line.split()[0]: int(line.split()[1]) for line in sizes.decode("ascii").splitlines()}
        for c in changes:
            for ref in (c["old"], c["new"]):
                if ref and ref["id"] in by_oid:
                    ref["bytes"] = by_oid[ref["id"]]
        sections = [part for part in re.split(r"(?=^diff --git )", text, flags=re.M) if part]
        if len(sections) != len(changes):
            raise ValueError("Patch coverage differs from changed object inventory")
        for entry, section in zip(changes, sections):
            entry["changed_lines"] = changed_line_ranges(section)
        sections = [compact_svg(section, entry, git, git_env) for entry, section in zip(changes, sections)]
        text = "".join(sections)
        if len(text.encode("utf-8")) > MAX_DIFF_BYTES:
            raise ValueError("The complete material diff exceeds the review evidence budget")
        assets = []
        for entry, section in zip(changes, sections):
            if not re.search(r"^Binary files .* differ$", section, flags=re.M):
                continue
            path = PurePosixPath(entry["path"])
            wanted = {".jpg":"jpeg", ".jpeg":"jpeg", ".png":"png", ".ico":"ico",
                      ".webp":"webp", ".gif":"gif"}.get(path.suffix.lower())
            metadata = {}
            for side in ("old", "new"):
                ref = entry[side]
                if not ref:
                    continue
                if wanted and ref["mode"] == "100644":
                    proc = subprocess.Popen(["git","-C",directory,"cat-file","blob",ref["id"]],
                                            stderr=subprocess.DEVNULL, stdout=subprocess.PIPE, env=fetch_env)
                    try:
                        header = proc.stdout.read(32)
                    finally:
                        proc.stdout.close()
                        proc.wait(timeout=30)
                    metadata[side] = asset_signature(header)
                else:
                    metadata[side] = {"type":"unknown"}
            passive = bool(wanted) and all(item["type"] == wanted for item in metadata.values())
            if final and not passive:
                raise ValueError("Final evidence cannot verify an opaque or executable binary change")
            assets.append({"path":str(path), "old":metadata.get("old"), "new":metadata.get("new"),
                           "verified_raster_format":passive})
        snippets, limitations = related_sources(git, changes, sections)
        if any("render_source" in c for c in changes):
            limitations.append("For generated Mermaid documentation SVGs, long numeric path/point drawing instructions are summarized. Labels, URLs, code and other attributes are preserved. Visual fidelity requires separate evidence if material to the issue.")
        if assets:
            limitations.append("Raster asset references, blob sizes, signatures and identifiers are supplied. Pixels and visual design are unverified. If acceptance depends on visual content or encoding behavior, return incomplete.")
        return changes, text, ancestor, start, snippets, limitations, assets


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--mode", choices=["routine", "final"], required=True)
    target = args.add_mutually_exclusive_group(required=True)
    target.add_argument("--output", type=Path)
    target.add_argument("--verify-snapshot", type=Path)
    options = args.parse_args()
    final = options.mode == "final"
    client = GitHub(os.environ["REPO"], int(os.environ["PR"]), os.environ["GH_TOKEN"])
    pr, ci = client.snapshot(final)
    revisions = dict(repository=client.repository, pr=client.number, head_sha=pr["head"]["sha"],
                     base_sha=pr["base"]["sha"], base_ref=pr["base"]["ref"])
    if final:
        revisions["merge_sha"] = pr["merge_commit_sha"]
    revisions["evidence_sha"] = revisions.get("merge_sha", revisions["head_sha"])
    if options.verify_snapshot:
        snapshot = json.loads(options.verify_snapshot.read_text())
        if any(snapshot.get(k) != v for k, v in revisions.items()):
            raise Unready("The reviewed revisions have changed")
        return
    focus = repository_review_focus()
    prior = None if final else client.prior_routine_head(pr, focus)
    changes, diff, ancestor, start, snippets, limitations, assets = evidence_diff(client, pr, prior, final)
    paths = [entry["path"] for entry in changes]
    review_paths = set(paths) | {snippet["path"] for snippet in snippets}
    reviews, comments = client.discussions(review_paths, final)
    context = revisions | dict(title=pr["title"], body=pr["body"] or "", files=paths, diff=diff,
                               merge_base=ancestor, diff_base=start, incremental=start != ancestor, issues=client.linked_issues(),
                               review_comments=comments, prior_reviews=reviews, ci=ci, file_inventory=changes,
                               repository_review_focus=focus, trusted_playbooks=client.playbooks(pr, paths),
                               related_sources=snippets, binary_assets=assets, evidence_limits=limitations + [
                                   "Issue details are limited to linked issues in the target repository."
                               ])
    split_evidence(options.output, context)


if __name__ == "__main__":
    try:
        main()
    except Unready as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(78)
    except (RuntimeError, ValueError, KeyError, OSError, subprocess.SubprocessError) as exc:
        # Only controlled exception text; do not emit raw objects, credentials or pull request data.
        print(str(exc) if type(exc) in (RuntimeError, ValueError) else "GitHub review context unavailable", file=sys.stderr)
        sys.exit(1)
