"""Maintain the trusted final review check. Invoked only by the default-branch workflow."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time


CHECK_NAME = "Pullfrog / Final merge review"
ACTIONS_APP_ID = 15368
PIN = "4aeccc0c8870c753276f7abe6a646b3cec818780"
JOBS = {
    "astra": ("Final specialist / Astra", r"openai/gpt-[0-9]+(?:\.[0-9]+)*-astra", "openai/gpt-astra"),
    "opus": ("Final specialist / Opus", r"anthropic/claude-opus-[0-9]+(?:-[0-9]+)*", "anthropic/claude-opus"),
    "lead": ("Verify final findings", r"deepseek/deepseek-flash", "deepseek/deepseek-flash"),
}
REPORT_LIMIT = 32000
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


def verified_previous_check(record, run_id, c):
    jobs = request("GET", f"actions/runs/{run_id}/jobs?per_page=100")["jobs"]
    entries = [j for j in jobs if j["name"] == "Register final review" and j["conclusion"] == "success"]
    if len(entries) != 1:
        return False
    response = subprocess.run(["gh", "api", f"repos/{REPO}/actions/jobs/{entries[0]['id']}/logs"],
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=45)
    marker = f"Final candidate evidence: {record['id']} {check_key(c)}"
    return response.returncode == 0 and any(
        re.fullmatch(r"\d{4}-\d{2}-\d{2}T[0-9:.]+Z " + re.escape(marker), line)
        for line in response.stdout.decode("utf-8", errors="replace").splitlines()
    )


def start():
    c = capture_context()
    require(c["base_ref"] == os.environ["DEFAULT_BRANCH"], "Final review requires the default target branch")
    require(c["base_sha"] == os.environ["GITHUB_SHA"], "The default branch changed after dispatch")
    ext = check_key(c)
    existing = request("GET", f"commits/{c['head_sha']}/check-runs?check_name=Pullfrog%20%2F%20Final%20merge%20review&filter=all&per_page=100")
    for check in existing["check_runs"]:
        if check["app"]["id"] != ACTIONS_APP_ID or check["external_id"] != ext or check["conclusion"] != "success":
            continue
        prior = re.fullmatch(re.escape(f"https://github.com/{REPO}/actions/runs/") + r"(\d+)", check["details_url"] or "")
        if prior:
            previous_run = request("GET", f"actions/runs/{prior.group(1)}")
            if (previous_run["path"] == ".github/workflows/pullfrog-final.yml"
                    and previous_run["event"] == "workflow_dispatch"
                    and previous_run["head_branch"] == c["base_ref"]
                    and previous_run["head_sha"] == c["base_sha"]
                    and previous_run["conclusion"] == "success"
                    and verified_previous_check(check, prior.group(1), c)):
                output("cached", "true")
                return
    check = request("POST", "check-runs", {"name": CHECK_NAME, "head_sha": c["head_sha"],
                    "external_id": ext, "status": "in_progress", "details_url": RUN_URL})
    print(f"Final candidate evidence: {check['id']} {ext}")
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
    require(isinstance(findings, list) and len(findings) <= 20, "Invalid specialist findings")
    require(result["verdict"] in {"clear", "block", "incomplete"}, "Unknown specialist verdict")
    if result["verdict"] == "clear":
        require(not findings, "Clear review contains blocking findings")
    if result["verdict"] == "block":
        require(bool(findings), "Blocked review has no supporting findings")
    for finding in findings:
        require(finding["path"] in c["files"] and type(finding["line"]) is int and finding["line"] > 0,
                "Finding is not anchored to a changed file")
        require(isinstance(finding["evidence"], str) and 12 <= len(finding["evidence"].strip()) <= 800,
                "Missing concrete evidence")
    return findings


def combined(c):
    results = {}
    findings = {}
    for role in ("astra", "opus"):
        result = report_from(role.upper() + "_RESULT")
        for index, item in enumerate(check_specialist(result, c), 1):
            findings[f"{role}-{index}"] = item
        require(result["verdict"] != "incomplete", "One specialist review was incomplete")
        results[role] = result
    return results, findings


def attest_roles(roles):
    jobs = request("GET", f"actions/runs/{RUN}/attempts/{ATTEMPT}/jobs?per_page=100")["jobs"]
    for role in roles:
        name, concrete, alias = JOBS[role]
        matched = [j for j in jobs if j["name"] == name]
        require(len(matched) == 1 and matched[0]["conclusion"] == "success", "Missing completed model job")
        path = f"repos/{REPO}/actions/jobs/{matched[0]['id']}/logs"
        for trial in range(8):
            response = subprocess.run(["gh", "api", path], stdout=subprocess.PIPE,
                                      stderr=subprocess.DEVNULL, timeout=45)
            if response.returncode == 0 and response.stdout:
                break
            if trial != 7:
                time.sleep(8)
        require(response.returncode == 0 and response.stdout, "GitHub has not supplied model evidence")
        lines = response.stdout.decode("utf-8", errors="replace").splitlines()
        strip_stamp = re.compile(r"^\d{4}-\d{2}-\d{2}T[0-9:.]+Z ")
        records = [strip_stamp.sub("", line) for line in lines]
        begin = f"##[group]Run pullfrog/pullfrog@{PIN}"
        require(begin in records, "Missing trusted Pullfrog step")
        records = records[records.index(begin) + 1:]
        # The first model banner is emitted by the runtime before the agent starts.
        # Never satisfy an identity predicate with later model-authored transcript text.
        banner = next((r for r in records if r.startswith("» model:")), "")
        pattern = r"» model:\s+" + concrete + r"(?: \(resolved from " + re.escape(alias) + r"\))?"
        require(re.fullmatch(pattern, banner), f"No verified {role} model response")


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
    require(role in JOBS and RUN.isdigit() and ATTEMPT.isdigit(), "Unexpected review identity")
    return Path("/dev/shm") / f"pullfrog-final-{RUN}-{ATTEMPT}-{role}"


def stage_evidence(c, specialists=None):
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
            "lines": pages, "expected": JOBS[os.environ["ROLE"]][1]}
    plugins = root / ".opencode" / "plugins"
    plugins.mkdir(parents=True)
    (plugins / "final-scope.js").write_text(GUARD.replace("__CONFIG__", json.dumps(conf)))
    policies = [{"action":"tool.use","resource":"*","effect":"deny"},
                {"action":"tool.use","resource":"pullfrog_set_output:*","effect":"allow"}]
    for name in pages:
        policies.append({"action":"tool.use","resource":f"read:*/{name}","effect":"allow"})
        policies.append({"action":"tool.use","resource":f"read:{name}","effect":"allow"})
    (root / "opencode.json").write_text(json.dumps({"policies":policies}))
    return pages


def prepare():
    c = capture_context()
    specialists = None
    if os.environ["ROLE"] == "lead":
        attest_roles(("astra", "opus"))
        results, findings = combined(c)
        specialists = {"reports": results, "findings": findings}
    stage_evidence(c, specialists)


def compact():
    stage = stage_directory()
    c = json.loads((stage / "raw-context.json").read_text())
    r = report_from("RAW_RESULT")
    receipt = json.loads((stage / "receipt.json").read_text())
    require(re.fullmatch(JOBS[os.environ["ROLE"]][1], receipt["model"])
            and receipt["tools"] == ["pullfrog_set_output", "read"]
            and receipt["result"] == r, "Missing or inconsistent runtime review evidence")
    require(r["verdict"] == "incomplete" or 0 < receipt["pages"] == receipt["covered"],
            "The review omitted part of the candidate")
    identity(r, c)
    if os.environ["ROLE"] != "lead":
        check_specialist(r, c)
    output("report", json.dumps(r, separators=(",", ":"), ensure_ascii=True))


def render(c):
    require(os.environ["MODEL_JOBS_OK"] == "true", "One or more review jobs did not finish")
    attest_roles(("lead",))
    _, findings = combined(c)
    lead = report_from("LEAD_RESULT")
    identity(lead, c)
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
    blockers = [(findings[k], v) for k, v in assessed.items() if v["decision"] == "confirmed"]
    if blockers or lead["verdict"] == "block":
        # Plain text in the check, with no PR comment or provider diagnostics.
        lines = [f"{item['path']}:{item['line']} — {v['evidence']}" for item, v in blockers]
        if lead["verdict"] == "block":
            lines.append(lead["summary"])
        return "failure", "Changes requested", "\n\n".join(lines)[:8000]
    return "success", "Final review passed", "GPT Astra and Claude Opus completed independent reviews. DeepSeek verified the findings."


def finish():
    cid = os.environ["CHECK_ID"]
    require(cid.isdigit(), "Missing check ID")
    head, base = os.environ["EXPECTED_HEAD"], os.environ["EXPECTED_BASE"]
    check = request("GET", f"check-runs/{cid}")
    require(check["app"]["id"] == ACTIONS_APP_ID and check["name"] == CHECK_NAME and check["head_sha"] == head
            and check["details_url"] == RUN_URL
            and check["external_id"] == f"pf-final-v1:{int(os.environ['PR'])}:{base}:{head}",
            "Check identity mismatch")
    try:
        c = capture_context()
        conclusion, title, summary = render(c)
        verify_current()
    except (KeyError, ValueError, TypeError, OSError, subprocess.SubprocessError):
        conclusion, title, summary = "failure", "Final review incomplete", "A complete review is required for the current candidate."
    request("PATCH", f"check-runs/{cid}", {"status":"completed", "conclusion": conclusion,
                  "output":{"title":title, "summary":summary}})
    require(conclusion == "success", title)


if __name__ == "__main__":
    commands = {"start": start, "prepare": prepare, "compact": compact, "finish": finish}
    try:
        commands[sys.argv[1]]()
    except (IndexError, KeyError, ValueError, TypeError, OSError, subprocess.SubprocessError) as exc:
        # GitHub receives no PR comment; operational detail here is deliberately minimal.
        print(f"Final review did not complete ({type(exc).__name__}).", file=sys.stderr)
        sys.exit(1)
