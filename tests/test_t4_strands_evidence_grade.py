"""A95 and A96 (Strands Agents pinned Python source) must each state the #41 evidence grade."""
from pathlib import Path
import re
import unittest

DOC = Path(__file__).parents[1] / 'research/T4-agents-integrations/agent-framework.md'
GRADE = 'Primary documentation, source checked / unverified'


def section(text, heading_prefix):
    match = re.search(r'^### ' + re.escape(heading_prefix) + r'.*?(?=^### |\Z)', text, re.M | re.S)
    if not match:
        raise AssertionError(f'missing section {heading_prefix!r}')
    return match.group(0)


class StrandsEvidenceGradeTests(unittest.TestCase):
    def setUp(self):
        self.text = DOC.read_text(encoding='utf-8')

    def test_a95_and_a96_state_the_41_grade(self):
        for prefix in ('A95:', 'A96:'):
            with self.subTest(section=prefix):
                body = section(self.text, prefix)
                self.assertIn(GRADE, body)
                self.assertIn('#41', body)

    def test_a96_does_not_claim_verified(self):
        body = section(self.text, 'A96:')
        self.assertNotRegex(body, r'\*\*verified\*\*')


if __name__ == '__main__':
    unittest.main()
