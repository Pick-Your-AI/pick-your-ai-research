"""Maintain the trusted final review check. Invoked only by the default-branch workflow."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


CHECK_NAME = "Pullfrog / Final merge review"
ACTIONS_APP_ID = 15368
PIN = "4aeccc0c8870c753276f7abe6a646b3cec818780"
JOBS = {
    "astra": ("Final specialist / Astra", r"openai/gpt-[0-9]+(?:\.[0-9]+)*-astra", "openai/gpt-astra"),
    "opus": ("Final specialist / Opus", r"anthropic/claude-opus-[0-9]+(?:-[0-9]+)*", "anthropic/claude-opus"),
    "lead": ("Verify final findings", r"deepseek/deepseek-flash", "deepseek/deepseek-flash"),
}
REPORT_LIMIT = 120_000
REPO = os.environ["REPO"]
RUN = os.environ["GITHUB_RUN_ID"]
ATTEMPT = os.environ["GITHUB_RUN_ATTEMPT"]
RUN_URL = f"https://github.com/{REPO}/actions/runs/{RUN}"
CONTEXT = Path("review/context.json")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def request(method, path, body=None):
    cmd = ["gh", "api", "--method", method, f"repos/{REPO}/{path}"]
    if body is not None:
        cmd.extend(["--input", "-"])
    result = subprocess.run(cmd, input=json.dumps(body) if body is not None else None,
                            text=True, capture_output=True, timeout=45)
    require(result.returncode == 0, "GitHub could not verify or update the final review")
    return json.loads(result.stdout)


def capture_context():
    CONTEXT.parent.mkdir(exist_ok=True)
    subprocess.run([sys.executable, ".github/scripts/pullfrog_context.py", "--mode", "final",
                    "--output", str(CONTEXT)], check=True)
    return json.loads(CONTEXT.read_text())


def verify_current():
    subprocess.run([sys.executable, ".github/scripts/pullfrog_context.py", "--mode", "final",
                    "--verify-snapshot", str(CONTEXT)], check=True)


def output(key, value):
    # All values produced here are scalars without newlines or compact, escaped JSON.
    require("\n" not in value and "\r" not in value, "Invalid output")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
        stream.write(f"{key}={value}\n")


def check_key(context):
    return f"pf-final-v1:{context['pr']}:{context['base_sha']}:{context['head_sha']}"


def canonical_check_url(record):
    return f"https://github.com/{REPO}/runs/{record['id']}"


def producer_run(record):
    # Actions may replace the supplied details_url with a link to the check
    # itself. Keep an explicit run locator in the output for that representation.
    details = record.get("details_url") or ""
    text = (record.get("output") or {}).get("text") or ""
    prefix = f"https://github.com/{REPO}/actions/runs/"
    direct = re.fullmatch(re.escape(prefix) + r"([0-9]+)", details)
    if direct and (not text or text == f"Workflow run: {details}"):
        return direct.group(1)
    if details == canonical_check_url(record):
        locator = re.fullmatch(re.escape("Workflow run: " + prefix) + r"([0-9]+)", text)
        if locator:
            return locator.group(1)
    return None


def verified_previous_check(record, run_id, c):
    from pullfrog_context import logged_review

    jobs = request("GET", f"actions/runs/{run_id}/jobs?per_page=100")["jobs"]
    entries = [j for j in jobs if j["name"] == "Register final review" and j["conclusion"] == "success"]
    if len(entries) != 1:
        return False
    response = subprocess.run(["gh", "api", "--allow-escape-sequences", f"repos/{REPO}/actions/jobs/{entries[0]['id']}/logs"],
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=45)
    marker = f"Final candidate evidence: {record['id']} {check_key(c)}"
    return response.returncode == 0 and logged_review(response.stdout, marker, c.get("repository_review_focus", ""))


def start():
    from pullfrog_context import focus_digest
    c = capture_context()
    require(c["base_ref"] == os.environ["DEFAULT_BRANCH"], "Final review requires the default target branch")
    require(c["base_sha"] == os.environ["GITHUB_SHA"], "The default branch changed after dispatch")
    ext = check_key(c)
    existing = request("GET", f"commits/{c['head_sha']}/check-runs?check_name=Pullfrog%20%2F%20Final%20merge%20review&filter=all&per_page=100")
    # GitHub evaluates the latest check from this app. An older success cannot
    # satisfy a fresh dispatch after a later failure or cancellation.
    check = max((entry for entry in existing["check_runs"] if entry["app"]["id"] == ACTIONS_APP_ID),
                key=lambda entry: entry["id"], default=None)
    if (existing["total_count"] == len(existing["check_runs"]) and check
            and check["external_id"] == ext and check["conclusion"] == "success"):
        cached = False
        try:
            prior = producer_run(check)
            if prior:
                previous_run = request("GET", f"actions/runs/{prior}")
                if (previous_run["path"] == ".github/workflows/pullfrog-final.yml"
                        and previous_run["event"] == "workflow_dispatch"
                        and previous_run["head_branch"] == c["base_ref"]
                        and previous_run["head_sha"] == c["base_sha"]
                        and previous_run["conclusion"] == "success"
                        and verified_previous_check(check, prior, c)):
                    cached = True
        except (ValueError, KeyError, TypeError, AttributeError, OSError, subprocess.SubprocessError):
            # A prior result is optional; an unverifiable one cannot be reused.
            pass
        if cached:
            output("cached", "true")
            return
    check = request("POST", "check-runs", {"name": CHECK_NAME, "head_sha": c["head_sha"],
                    "external_id": ext, "status": "in_progress", "details_url": RUN_URL,
                    "output": {"title": "Final review in progress", "summary": "Reviewing this candidate.",
                               "text": f"Workflow run: {RUN_URL}"}})
    print(f"Repository review focus ID: {focus_digest(c.get('repository_review_focus', ''))}")
    print(f"Final candidate evidence: {check['id']} {ext}")
    output("packet_digest", packet_digest())
    output("check_id", str(check["id"]))
    output("head", c["head_sha"])
    output("base", c["base_sha"])
    output("cached", "false")


def report_from(name):
    raw = os.environ[name]
    require(0 < len(raw.encode()) <= REPORT_LIMIT, "Missing or oversized specialist result")
    return json.loads(raw)


def identity(result, c):
    require(isinstance(result, dict) and result["head_sha"] == c["head_sha"]
            and result["base_sha"] == c["base_sha"], "Review result is for a different candidate")


def check_specialist(result, c):
    identity(result, c)
    findings = result["findings"]
    require(isinstance(findings, list) and len(findings) <= 12, "Invalid specialist findings")
    require(result["verdict"] in {"clear", "block", "incomplete"}, "Unknown specialist verdict")
    if result["verdict"] == "clear":
        require(not findings, "Clear review contains blocking findings")
    if result["verdict"] == "block":
        require(bool(findings), "Blocked review has no supporting findings")
    check_anchors(findings, c)
    return findings


def check_anchors(findings, c):
    inventory = {entry["path"]: entry["changed_lines"] for entry in c["file_inventory"]}
    for finding in findings:
        ranges = inventory.get(finding["path"])
        line = finding["line"]
        require(ranges is not None and type(line) is int and
                (any(first <= line <= last for first, last in ranges) or (not ranges and line == 0)),
                "Finding is not anchored to a change in the reviewed merge tree")
        require(isinstance(finding["evidence"], str) and 12 <= len(finding["evidence"].strip()) <= 800,
                "Missing concrete evidence")


def attested_report(name, role, c):
    report = report_from(name)
    require(report["role"] == role and re.fullmatch(JOBS[role][1], report["model"])
            and report["packet_digest"] == os.environ["EXPECTED_PACKET"],
            "Model receipt or review evidence does not match this job")
    identity(report["result"], c)
    return report["result"]


def combined(c):
    results = {}
    findings = {}
    for role in ("astra", "opus"):
        result = attested_report(role.upper() + "_RESULT", role, c)
        for index, item in enumerate(check_specialist(result, c), 1):
            findings[f"{role}-{index}"] = item
        require(result["verdict"] != "incomplete", "One specialist review was incomplete")
        results[role] = result
    return results, findings


def packet_digest():
    # Framed filenames and file hashes bind the manifest and its evidence shards.
    digest = hashlib.sha256()
    for path in sorted(CONTEXT.parent.iterdir()):
        require(not path.is_symlink() and path.is_file() and
                (path.name == CONTEXT.name or re.fullmatch(r"evidence-[0-9]{4}\.txt", path.name)),
                "Unexpected evidence file")
        digest.update(path.name.encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def load_packet():
    require(packet_digest() == os.environ["EXPECTED_PACKET"], "Review evidence changed")
    c = json.loads(CONTEXT.read_text())
    require(c["repository"] == REPO and c["pr"] == int(os.environ["PR"])
            and c["head_sha"] == os.environ["EXPECTED_HEAD"] and c["base_sha"] == os.environ["EXPECTED_BASE"],
            "The evidence is for another candidate")
    return c


# The provider sees exactly two tools. The registry transform removes the rest,
# the policy denies them independently, and hooks refuse any unexpected call.
# This is the OpenCode V2 plugin contract pinned by Pullfrog v0.1.193.
GUARD = r"""
import fs from "node:fs";
import path from "node:path";
const conf = __CONFIG__;
const names = new Set(conf.pages);
const exposed = new Set(["read", "pullfrog_set_output"]);
const seen = new Set();
let armed = false;
let model;
function page(input) {
  const inputPath = input?.path ?? input?.filePath;
  if (typeof inputPath !== "string") throw new Error("Use a candidate evidence path.");
  const actual = fs.realpathSync(path.resolve(conf.dir, inputPath));
  const name = path.basename(actual);
  if (actual !== path.join(conf.dir, name) || !names.has(name))
    throw new Error("Only candidate evidence is readable.");
  if ((input.offset !== undefined && input.offset > 1) ||
      (input.limit !== undefined && input.limit < conf.lines[name]))
    throw new Error("Read the complete evidence page without a line range.");
  return name;
}
export default {
  id: "final-merge-review-scope",
  async setup(ctx) {
    await ctx.tool.transform(editor => {
      for (const t of editor.list()) if (!exposed.has(t.id)) editor.remove(t.id);
      // The MCP defaults to code mode in V2. Expose only this validated output
      // tool directly; the general execute tool is never available.
      editor.update("pullfrog_set_output", t => { t.options = {...t.options, codemode: false}; });
    });
    for (const kind of ["context", "generate", "compaction"]) {
      await ctx.session.hook(kind, e => {
        for (const t of Object.keys(e.tools)) if (!exposed.has(t)) delete e.tools[t];
        if (kind === "compaction" || Object.keys(e.tools).length === 0) return;
        const id = e.model.providerID + "/" + e.model.id;
        if (!new RegExp("^" + conf.expected + "$").test(id))
          throw new Error("Unexpected final reviewer model.");
        if (!Object.hasOwn(e.tools, "read") || !Object.hasOwn(e.tools, "pullfrog_set_output"))
          throw new Error("The final review tool contract is unavailable.");
        if (!armed) {
          for (const name of conf.pages) fs.copyFileSync(path.join(conf.stage, name), path.join(conf.dir, name), fs.constants.COPYFILE_EXCL);
          armed = true;
        }
        model = id;
      });
    }
    await ctx.tool.hook("execute.before", e => {
      if (!armed || !exposed.has(e.tool)) throw new Error("Tool outside the final review scope.");
      if (e.tool === "read") page(e.input);
      if (e.tool === "pullfrog_set_output" && seen.size !== names.size && e.input?.verdict !== "incomplete")
        throw new Error("Read every candidate evidence page before reporting a complete review.");
    });
    await ctx.tool.hook("execute.after", e => {
      if (e.status !== "completed") return;
      if (e.tool === "read") seen.add(page(e.input));
      if (e.tool === "pullfrog_set_output")
        fs.writeFileSync(path.join(conf.stage, "receipt.json"), JSON.stringify({model, tools:[...exposed].sort(), covered:seen.size, pages:names.size, result:e.input}), {mode:0o600});
    });
  },
};
"""


def stage_directory():
    role = os.environ["ROLE"]
    require((role in JOBS or re.fullmatch(r"routine(?:-[a-z0-9-]{1,48})?", role))
            and RUN.isdigit() and ATTEMPT.isdigit(), "Unexpected review identity")
    return Path("/dev/shm") / f"pullfrog-final-{RUN}-{ATTEMPT}-{role}"


def stage_evidence(c, specialists=None, *, expected_model=None):
    stage = stage_directory()
    stage.mkdir(mode=0o700, exist_ok=False)
    shutil.move(CONTEXT, stage / "raw-context.json")
    root = CONTEXT.parent.resolve()
    documents = [("Candidate metadata and issue context", json.dumps(
        {k: v for k, v in c.items() if k != "diff"}, indent=2, ensure_ascii=False))]
    if c.get("diff"):
        documents.append(("Candidate diff", c["diff"]))
    for name in c.get("evidence_files", []):
        require(re.fullmatch(r"evidence-[0-9]{4}\.txt", name), "Invalid evidence filename")
        path = root / name
        require(path.is_file() and not path.is_symlink(), "Missing evidence")
        documents.append((name, path.read_text()))
        path.unlink()
    if specialists is not None:
        documents.append(("Independent specialist findings", json.dumps(specialists, indent=2, ensure_ascii=False)))
    pages = {}
    lines = []
    size = 0
    def flush():
        nonlocal lines, size
        if lines:
            name = f"page-{len(pages)+1:04d}.txt"
            (stage / name).write_text("\n".join(lines) + "\n")
            pages[name] = len(lines)
            lines, size = [], 0
    for label, text in documents:
        for line in [f"--- {label} ---", *text.splitlines()]:
            # The native reader truncates long individual lines, even in small files.
            for piece in ([line[i:i+900] for i in range(0, len(line), 900)] or [""]):
                length = len(piece.encode()) + 1
                if size + length > 28000 or len(lines) >= 600:
                    flush()
                lines.append(piece)
                size += length
    flush()
    index = ["Candidate evidence. Read each listed page completely.", *pages.keys()]
    (stage / "index.txt").write_text("\n".join(index) + "\n")
    pages["index.txt"] = len(index)
    conf = {"dir": str(root), "stage": str(stage), "pages": list(pages),
            "lines": pages, "expected": expected_model or JOBS[os.environ["ROLE"]][1]}
    plugins = root / ".opencode" / "plugins"
    plugins.mkdir(parents=True)
    (plugins / "final-scope.js").write_text(GUARD.replace("__CONFIG__", json.dumps(conf)))
    policies = [{"action":"tool.use","resource":"*","effect":"deny"},
                {"action":"tool.use","resource":"pullfrog_set_output:*","effect":"allow"}]
    for name in pages:
        policies.append({"action":"tool.use","resource":f"read:*/{name}","effect":"allow"})
        policies.append({"action":"tool.use","resource":f"read:{name}","effect":"allow"})
    (root / "opencode.json").write_text(json.dumps({"policies":policies}))
    # Pullfrog reads untracked files as unpushed work and asks the model to push
    # them, which can replace a finished review with "incomplete".
    exclude = Path(".git/info/exclude")
    exclude.parent.mkdir(exist_ok=True)
    with exclude.open("a", encoding="utf-8") as handle:
        handle.write("\n/review/\n/.github/scripts/__pycache__/\n")
    return pages


def prepare():
    c = load_packet()
    verify_current()
    specialists = None
    if os.environ["ROLE"] == "lead":
        results, findings = combined(c)
        specialists = {"reports": results, "findings": findings}
    stage_evidence(c, specialists)


def verify_guard_receipt(result, expected_model):
    receipt = json.loads((stage_directory() / "receipt.json").read_text())
    require(re.fullmatch(expected_model, receipt["model"])
            and receipt["tools"] == ["pullfrog_set_output", "read"]
            and receipt["result"] == result, "Missing or inconsistent runtime review evidence")
    require(result.get("verdict") == "incomplete" or 0 < receipt["pages"] == receipt["covered"],
            "The review omitted part of the candidate")
    return receipt["model"]


def compact():
    role = os.environ["ROLE"]
    c = json.loads((stage_directory() / "raw-context.json").read_text())
    r = report_from("RAW_RESULT")
    model = verify_guard_receipt(r, JOBS[role][1])
    identity(r, c)
    if os.environ["ROLE"] != "lead":
        check_specialist(r, c)
    # The controller was freshly loaded from the trusted commit in this job.
    # These outputs are consumed only via declared, successful job dependencies.
    report = {"role": role, "model": model, "packet_digest": os.environ["EXPECTED_PACKET"], "result": r}
    output("report", json.dumps(report, separators=(",", ":"), ensure_ascii=False))


def render(c):
    require(os.environ["MODEL_JOBS_OK"] == "true", "One or more review jobs did not finish")
    _, findings = combined(c)
    lead = attested_report("LEAD_RESULT", "lead", c)
    require(lead["verdict"] in {"clear", "block"} and isinstance(lead["assessments"], list),
            "The verification was incomplete")
    assessed = {}
    for item in lead["assessments"]:
        key = item["finding_id"]
        require(key in findings and key not in assessed and item["decision"] in {"confirmed", "refuted"},
                "Invalid assessment of specialist findings")
        require(12 <= len(item["evidence"].strip()) <= 800, "Missing supporting evidence in final review")
        assessed[key] = item
    require(findings.keys() == assessed.keys(), "A specialist finding was not verified")
    blockers = [findings[k] | {"evidence": v["evidence"]} for k, v in assessed.items() if v["decision"] == "confirmed"]
    additional = lead["additional_blockers"]
    require(isinstance(additional, list) and len(additional) <= 12, "Invalid additional findings")
    check_anchors(additional, c)
    blockers.extend(additional)
    require((lead["verdict"] == "block") == bool(blockers), "The final verdict disagrees with its evidence")
    if blockers:
        # Agent-written evidence stays in the workflow summary. Check output
        # contains only a fixed verdict, so a provider message cannot notify the PR.
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
            print("### Confirmed final review findings", file=summary)
            for item in blockers:
                path = json.dumps(item["path"], ensure_ascii=True)
                evidence = " ".join(item["evidence"].split())
                print(f"\n    {path} (merge-tree line {item['line'] or 'file-level'}): {evidence}", file=summary)
        return "failure", "Changes requested", f"{len(blockers)} confirmed code finding(s). See the final workflow summary."
    return "success", "Final review passed", "GPT Astra and Claude Opus completed independent reviews. DeepSeek verified the findings."


def finish():
    cid = os.environ["CHECK_ID"]
    require(cid.isdigit(), "Missing check ID")
    head, base = os.environ["EXPECTED_HEAD"], os.environ["EXPECTED_BASE"]
    check = request("GET", f"check-runs/{cid}")
    candidate = {"pr": int(os.environ["PR"]), "base_sha": base, "head_sha": head}
    require(check["id"] == int(cid) and check["app"]["id"] == ACTIONS_APP_ID
            and check["name"] == CHECK_NAME and check["head_sha"] == head
            and check["external_id"] == check_key(candidate), "Check identity mismatch")
    owner = producer_run(check)
    if check.get("details_url") == RUN_URL:
        require(owner == RUN, "Check belongs to another workflow run")
    elif check.get("details_url") == canonical_check_url(check):
        # When GitHub normalizes details_url to the canonical check URL, mutable
        # output.text alone cannot prove ownership; always require trusted
        # register-job log attestation alongside any present run locator.
        if owner is not None:
            require(owner == RUN, "Check belongs to another workflow run")
        from pullfrog_context import repository_review_focus

        candidate["repository_review_focus"] = repository_review_focus()
        require(verified_previous_check(check, RUN, candidate), "Unverified check registration")
    else:
        raise ValueError("Check belongs to another workflow run")
    try:
        c = load_packet()
        conclusion, title, summary = render(c)
        verify_current()
    except (KeyError, ValueError, TypeError, OSError, subprocess.SubprocessError):
        conclusion, title, summary = "failure", "Final review incomplete", "A complete review is required for the current candidate."
    request("PATCH", f"check-runs/{cid}", {"status":"completed", "conclusion": conclusion,
                  "output":{"title":title, "summary":summary, "text":f"Workflow run: {RUN_URL}"}})
    require(conclusion == "success", title)


if __name__ == "__main__":
    commands = {"start": start, "prepare": prepare, "compact": compact, "finish": finish}
    try:
        commands[sys.argv[1]]()
    except (IndexError, KeyError, ValueError, TypeError, OSError, subprocess.SubprocessError) as exc:
        # GitHub receives no PR comment; operational detail here is deliberately minimal.
        print(f"Final review did not complete ({type(exc).__name__}).", file=sys.stderr)
        sys.exit(1)
