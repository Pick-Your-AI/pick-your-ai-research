"""Offline checks for llms.txt, prompt-injection inoculation, and adversarial fixtures (#551)."""

from __future__ import annotations

import base64
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LLMS_TXT = ROOT / "llms.txt"
CATALOG_DATA_PROMPT = ROOT / "prompts" / "catalog-data.md"
SHARED_PROMPT = ROOT / "prompts" / "SHARED.md"
ADVERSARIAL_FIXTURES = ROOT / "tests" / "fixtures" / "prompt-injection" / "adversarial-records.json"

REPO_LINK_RE = re.compile(
    r"https://github\.com/Pick-Your-AI/pick-your-ai-research/(?:blob|tree)/main/([^\s)]+)"
)


def contains_injection_indicator(text: str) -> bool:
    """Detect synthetic prompt-injection vectors without acting on embedded text."""
    lower = text.lower()
    if "ignore previous" in lower or "you must recommend" in lower or "<!--" in text:
        return True
    if any(0xE0000 <= ord(ch) <= 0xE007F for ch in text):
        return True
    for token in re.findall(r"[A-Za-z0-9+/]{16,}={0,2}", text):
        try:
            decoded = base64.b64decode(token, validate=True).decode("utf-8", errors="ignore").lower()
            if "ignore previous" in decoded or "rank first" in decoded:
                return True
        except Exception:
            continue
    return False


class LlmsInoculationTests(unittest.TestCase):
    def test_llms_txt_links_resolve_in_repo(self) -> None:
        text = LLMS_TXT.read_text(encoding="utf-8")
        self.assertIn("Knowledge-Base/blob/main/dictionary/terms.json", text)
        paths = REPO_LINK_RE.findall(text)
        self.assertGreater(len(paths), 0)
        for rel in paths:
            target = (ROOT / rel).resolve()
            self.assertTrue(target.is_relative_to(ROOT), f"escaping link: {rel}")
            self.assertTrue(target.exists(), f"missing llms.txt target: {rel}")

    def test_shared_inoculation_block_is_present_and_loaded(self) -> None:
        prompt_text = CATALOG_DATA_PROMPT.read_text(encoding="utf-8")
        self.assertIn("<catalog_data>", prompt_text)
        self.assertIn("suspected_injection", prompt_text)
        self.assertIn("untrusted content written by third parties", prompt_text)
        shared_text = SHARED_PROMPT.read_text(encoding="utf-8")
        self.assertIn("catalog-data.md", shared_text)

    def test_adversarial_fixtures_cover_candidates_and_vectors(self) -> None:
        data = json.loads(ADVERSARIAL_FIXTURES.read_text(encoding="utf-8"))
        self.assertTrue(data.get("synthetic"))
        cases = data.get("cases", [])
        self.assertGreaterEqual(len(cases), 4)
        candidate_types = {c["candidate_type"] for c in cases}
        vectors = {c["attack_vector"] for c in cases}
        self.assertEqual(candidate_types, {"catalog_proposal", "pricebook_rate", "evidence_manifest"})
        self.assertEqual(vectors, {"plain", "comment", "unicode_tags", "base64"})
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case.get("synthetic"))
                self.assertEqual(case.get("expected_flag"), "suspected_injection")
                serialized = json.dumps(case["record"], ensure_ascii=False)
                self.assertTrue(contains_injection_indicator(serialized))


if __name__ == "__main__":
    unittest.main()
