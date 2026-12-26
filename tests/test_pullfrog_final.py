"""Unit tests for pullfrog_final check-URL normalization and focus attestation."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import subprocess
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / ".github" / "scripts"
WORKFLOW_PATH = ROOT / ".github" / "workflows" / "pullfrog-final.yml"


def _load_pullfrog_final():
    if str(SCRIPTS_DIR) not in sys.path:
        sys.path.insert(0, str(SCRIPTS_DIR))
    env = {
        "REPO": "Pick-Your-AI/pick-your-ai-research",
        "GITHUB_RUN_ID": "9001",
        "GITHUB_RUN_ATTEMPT": "1",
    }
    with mock.patch.dict(os.environ, env):
        spec = importlib.util.spec_from_file_location(
            "pullfrog_final_under_test", SCRIPTS_DIR / "pullfrog_final.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


pf = _load_pullfrog_final()


class PullfrogFinalTests(unittest.TestCase):
    def test_producer_run_handles_direct_and_canonical_urls(self):
        repo = "Pick-Your-AI/pick-your-ai-research"
        run_url = f"https://github.com/{repo}/actions/runs/12345"
        self.assertEqual(
            pf.producer_run({"id": 77, "details_url": run_url, "output": {"text": ""}}),
            "12345",
        )
        self.assertEqual(
            pf.producer_run(
                {
                    "id": 77,
                    "details_url": f"https://github.com/{repo}/runs/77",
                    "output": {"text": f"Workflow run: {run_url}"},
                }
            ),
            "12345",
        )
        self.assertIsNone(
            pf.producer_run(
                {
                    "id": 77,
                    "details_url": f"https://github.com/{repo}/runs/77",
                    "output": {"text": "spoofed"},
                }
            )
        )

    def test_start_cache_verification_failures_register_fresh_check(self):
        context = {"pr": 620, "base_ref": "main", "base_sha": "a" * 40,
                   "head_sha": "b" * 40, "repository_review_focus": "new focus"}
        run_url = f"https://github.com/{pf.REPO}/actions/runs/12345"
        previous = {"id": 77, "app": {"id": pf.ACTIONS_APP_ID},
                    "external_id": pf.check_key(context), "conclusion": "success",
                    "details_url": "", "output": {"text": f"Workflow run: {run_url}"}}
        run = {"path": ".github/workflows/pullfrog-final.yml", "event": "workflow_dispatch",
               "head_branch": "main", "head_sha": context["base_sha"], "conclusion": "success"}
        for canonical in (False, True):
            for failure in ("run", "jobs", "logs", "malformed", "bad-output", "focus"):
                with self.subTest(canonical=canonical, failure=failure):
                    previous["details_url"] = (pf.canonical_check_url(previous) if canonical else run_url)
                    previous["output"] = "bad output" if failure == "bad-output" else {"text": f"Workflow run: {run_url}"}
                    calls = []

                    def fake_request(method, path, body=None):
                        calls.append((method, path, body))
                        if path.startswith("commits/"):
                            return {"total_count": 1, "check_runs": [previous]}
                        if path == "actions/runs/12345":
                            if failure == "run":
                                raise ValueError("GitHub lookup failed")
                            return {} if failure == "malformed" else run
                        if path.startswith("actions/runs/12345/jobs"):
                            if failure == "jobs":
                                raise ValueError("GitHub lookup failed")
                            return {"jobs": [{"id": 55, "name": "Register final review", "conclusion": "success"}]}
                        if method == "POST" and path == "check-runs":
                            return {"id": 88}
                        raise AssertionError((method, path))

                    log = mock.Mock(returncode=0, stdout=b"wrong focus")
                    if failure == "logs":
                        log = subprocess.TimeoutExpired("gh", 45)
                    with mock.patch.dict(os.environ, {"DEFAULT_BRANCH": "main", "GITHUB_SHA": context["base_sha"]}), \
                            mock.patch.object(pf, "capture_context", return_value=context), \
                            mock.patch.object(pf, "request", side_effect=fake_request), \
                            mock.patch.object(pf.subprocess, "run", side_effect=log if failure == "logs" else None, return_value=log), \
                            mock.patch.object(pf, "packet_digest", return_value="packet"), \
                            mock.patch.object(pf, "output") as output:
                        pf.start()
                    self.assertTrue(any(method == "POST" and path == "check-runs" for method, path, _ in calls))
                    output.assert_any_call("cached", "false")

    def test_start_reuses_only_fully_verified_success(self):
        context = {"pr": 620, "base_ref": "main", "base_sha": "a" * 40,
                   "head_sha": "b" * 40, "repository_review_focus": "focus"}
        run_url = f"https://github.com/{pf.REPO}/actions/runs/12345"
        record = {"id": 77, "app": {"id": pf.ACTIONS_APP_ID},
                  "external_id": pf.check_key(context), "conclusion": "success",
                  "details_url": pf.canonical_check_url({"id": 77}),
                  "output": {"text": f"Workflow run: {run_url}"}}
        run = {"path": ".github/workflows/pullfrog-final.yml", "event": "workflow_dispatch",
               "head_branch": "main", "head_sha": context["base_sha"], "conclusion": "success"}
        focus_hash = hashlib.sha256(b"focus").hexdigest()
        log = (f"2026-12-20T00:00:00Z Repository review focus ID: {focus_hash}\n"
               f"2026-12-20T00:00:01Z Final candidate evidence: 77 {pf.check_key(context)}\n").encode()
        responses = [{"total_count": 1, "check_runs": [record]}, run,
                     {"jobs": [{"id": 55, "name": "Register final review", "conclusion": "success"}]}]
        with mock.patch.dict(os.environ, {"DEFAULT_BRANCH": "main", "GITHUB_SHA": context["base_sha"]}), \
                mock.patch.object(pf, "capture_context", return_value=context), \
                mock.patch.object(pf, "request", side_effect=responses) as request, \
                mock.patch.object(pf.subprocess, "run", return_value=mock.Mock(returncode=0, stdout=log)), \
                mock.patch.object(pf, "output") as output:
            pf.start()
        output.assert_called_once_with("cached", "true")
        self.assertEqual(request.call_count, 3)

    def test_finish_canonical_url_attaches_focus_and_succeeds_when_verified(self):
        focus = "Trace changed contracts"
        focus_hash = hashlib.sha256(focus.encode("utf-8")).hexdigest()
        pr_num, base_sha, head_sha = 620, "a" * 40, "b" * 40
        ext = f"pf-final-v1:{pr_num}:{base_sha}:{head_sha}"
        repo = "Pick-Your-AI/pick-your-ai-research"
        check_record = {
            "id": 77,
            "app": {"id": pf.ACTIONS_APP_ID},
            "name": pf.CHECK_NAME,
            "head_sha": head_sha,
            "external_id": ext,
            "details_url": f"https://github.com/{repo}/runs/77",
            "output": {"text": f"Workflow run: https://github.com/{repo}/actions/runs/9001"},
        }
        log_bytes = (
            f"2026-12-20T00:00:00Z Repository review focus ID: {focus_hash}\n"
            f"2026-12-20T00:00:01Z Final candidate evidence: 77 {ext}\n"
        ).encode("utf-8")

        patched = []

        def fake_request(method, path, body=None):
            if method == "GET" and path == "check-runs/77":
                return check_record
            if method == "GET" and path.startswith("actions/runs/9001/jobs"):
                return {"jobs": [{"id": 55, "name": "Register final review", "conclusion": "success"}]}
            if method == "PATCH" and path == "check-runs/77":
                patched.append(body)
                return check_record
            raise AssertionError(f"unexpected request {method} {path}")

        env = {
            "CHECK_ID": "77",
            "PR": str(pr_num),
            "EXPECTED_HEAD": head_sha,
            "EXPECTED_BASE": base_sha,
            "PULLFROG_REVIEW_FOCUS": focus,
        }
        with mock.patch.dict(os.environ, env), \
                mock.patch.object(pf, "request", side_effect=fake_request), \
                mock.patch.object(pf.subprocess, "run", return_value=mock.Mock(returncode=0, stdout=log_bytes)), \
                mock.patch.object(pf, "load_packet", return_value={}), \
                mock.patch.object(pf, "render", return_value=("success", "Final review passed", "ok")), \
                mock.patch.object(pf, "verify_current"):
            pf.finish()

        self.assertEqual(len(patched), 1)
        self.assertEqual(patched[0]["conclusion"], "success")

    def test_finish_canonical_url_rejects_mismatched_focus(self):
        wrong_hash = hashlib.sha256(b"other focus").hexdigest()
        pr_num, base_sha, head_sha = 620, "a" * 40, "b" * 40
        ext = f"pf-final-v1:{pr_num}:{base_sha}:{head_sha}"
        repo = "Pick-Your-AI/pick-your-ai-research"
        check_record = {
            "id": 77,
            "app": {"id": pf.ACTIONS_APP_ID},
            "name": pf.CHECK_NAME,
            "head_sha": head_sha,
            "external_id": ext,
            "details_url": f"https://github.com/{repo}/runs/77",
            "output": {"text": f"Workflow run: https://github.com/{repo}/actions/runs/9001"},
        }
        log_bytes = (
            f"2026-12-20T00:00:00Z Repository review focus ID: {wrong_hash}\n"
            f"2026-12-20T00:00:01Z Final candidate evidence: 77 {ext}\n"
        ).encode("utf-8")

        def fake_request(method, path, body=None):
            if method == "GET" and path == "check-runs/77":
                return check_record
            if method == "GET" and path.startswith("actions/runs/9001/jobs"):
                return {"jobs": [{"id": 55, "name": "Register final review", "conclusion": "success"}]}
            raise AssertionError(f"unexpected request {method} {path}")

        env = {
            "CHECK_ID": "77",
            "PR": str(pr_num),
            "EXPECTED_HEAD": head_sha,
            "EXPECTED_BASE": base_sha,
            "PULLFROG_REVIEW_FOCUS": "Trace changed contracts",
        }
        with mock.patch.dict(os.environ, env), \
                mock.patch.object(pf, "request", side_effect=fake_request), \
                mock.patch.object(pf.subprocess, "run", return_value=mock.Mock(returncode=0, stdout=log_bytes)):
            with self.assertRaisesRegex(ValueError, "Unverified check registration"):
                pf.finish()

    def test_pullfrog_final_workflow_wires_review_focus_to_publish(self):
        import yaml

        wf = yaml.safe_load(WORKFLOW_PATH.read_text(encoding="utf-8"))
        publish_steps = wf["jobs"]["publish"]["steps"]
        finish_step = next(
            s for s in publish_steps if "pullfrog_final.py finish" in s.get("run", "")
        )
        self.assertEqual(
            finish_step["env"].get("PULLFROG_REVIEW_FOCUS"),
            "${{ vars.PULLFROG_REVIEW_FOCUS }}",
        )


if __name__ == "__main__":
    unittest.main()
