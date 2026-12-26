import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('closing', Path(__file__).parents[1] / 'scripts/check_closing_directives.py')
closing = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(closing)


class ClosingDirectivesTests(unittest.TestCase):
    def test_partial_refs(self):
        self.assertEqual(closing.check_text('Refs #34, #35. Issues remain open.'), [])

    def test_closure_requires_explicit_allowlist(self):
        self.assertTrue(closing.check_text('Closes #34'))
        self.assertEqual(closing.check_text('Closes #34', ['#34']), [])

    def test_all_keywords_case_and_colon(self):
        for word in ['close', 'closes', 'closed', 'fix', 'fixes', 'fixed', 'resolve', 'resolves', 'resolved']:
            with self.subTest(word=word):
                self.assertTrue(closing.check_text(word.upper() + ': #34'))
                self.assertEqual(closing.check_text(word.upper() + ': #34', ['#34']), [])

    def test_negated_closure_is_never_allowlisted(self):
        for text in ['does not close #34', 'Never fixes #34', 'This does not resolve #34']:
            self.assertTrue(closing.check_text(text, ['#34']))

    def test_ranges_and_lists_require_separate_explicit_lines(self):
        for text in ['Closes #34–#39', 'Closes #34-39', 'Closes #34, #35']:
            self.assertTrue(closing.check_text(text, ['#34', '#35']))
        self.assertEqual(closing.check_text('Closes #34\nFixes #35', ['#34', '#35']), [])

    def test_cross_repository_and_url_targets(self):
        for target in ['owner/repo#34', 'https://github.com/owner/repo/issues/34']:
            self.assertTrue(closing.check_text('Fixes ' + target))
            self.assertEqual(closing.check_text('Fixes ' + target, [target]), [])
            self.assertTrue(closing.check_text('Fixes ' + target, ['#34']))

    def test_quotes_code_and_markdown_are_conservatively_flagged(self):
        for text in ['> Closes #34', '`Closes #34`', '**Closes** #34', '_Closes_ #34', '__Closes__ #34', 'Closes: `#34`']:
            self.assertTrue(closing.check_text(text, ['#34']))

    def test_multiline_keyword_and_target(self):
        self.assertTrue(closing.check_text('does not close\n#34', ['#34']))

    def test_report_line_numbers(self):
        self.assertEqual(closing.check_text('Refs #1\nDo not close #34'), [(2, '#34')])

    def test_ordinary_prose_without_reference(self):
        self.assertEqual(closing.check_text('Close the review loop; fixed formatting.'), [])

    def test_adjacent_negation_or_range_cannot_be_allowlisted(self):
        for text in ['does not\nclose #34', 'Closes #34\n–#39', 'Closes #34\nthrough #39']:
            self.assertTrue(closing.check_text(text, ['#34']))
        self.assertEqual(closing.check_text('Accepted evidence.\n\nCloses #34', ['#34']), [])

    def test_link_wrappers_are_flagged(self):
        for text in ['Closes [#34](https://github.com/owner/repo/issues/34)',
                     'Closes <https://github.com/owner/repo/issues/34>']:
            self.assertTrue(closing.check_text(text))

    def test_fenced_directives_are_not_standalone(self):
        self.assertTrue(closing.check_text('```\nCloses #34\n```', ['#34']))

    def test_blank_lines_do_not_end_fenced_context(self):
        for fence in ['```', '~~~', '```text', '~~~text']:
            with self.subTest(fence=fence):
                text = f'{fence}\n\nCloses #34\n\n{fence[:3]}'
                self.assertEqual(closing.check_text(text, ['#34']), [(3, '#34')])

    def test_indented_directives_are_not_plain_lines(self):
        for indentation in [' ', '   ', '    ', '\t']:
            with self.subTest(indentation=indentation):
                self.assertTrue(closing.check_text(indentation + 'Closes #34', ['#34']))

    def test_mismatched_or_short_fence_does_not_end_context(self):
        for closing_fence in ['~~~', '```', '````not-a-close']:
            with self.subTest(closing_fence=closing_fence):
                text = f'````\n\n{closing_fence}\n\nCloses #34'
                self.assertEqual(closing.check_text(text, ['#34']), [(5, '#34')])

    def test_unclosed_fence_keeps_later_paragraphs_protected(self):
        text = '```text\n\nExample.\n\nCloses #34\n\nFixes #35'
        self.assertEqual(closing.check_text(text, ['#34', '#35']), [(5, '#34'), (7, '#35')])

    def test_closed_fence_allows_later_plain_directive(self):
        text = '  ~~~text\n\nCloses #34\n\n  ~~~~\n\nFixes #35'
        self.assertEqual(closing.check_text(text, ['#34', '#35']), [(3, '#34')])

    def test_crlf_isolated_directive_paragraphs_are_allowlisted(self):
        pr_body = (
            '## Research contribution\r\n'
            '\r\n'
            '- [x] Ran the validation commands\r\n'
            '\r\n'
            '<!-- reviewer note -->\r\n'
            '\r\n'
            'Closes #34   \r\n'
            'Fixes #35\t\r\n'
        )
        self.assertEqual(closing.check_text(pr_body, ['#34', '#35']), [])
        self.assertEqual(closing.check_text(pr_body), [(7, '#34'), (8, '#35')])
        self.assertEqual(closing.check_text('Closes #34\r\n\r\nAccepted evidence.\r\n', ['#34']), [])
        self.assertEqual(closing.check_text('Accepted evidence.\r\n \t \r\nCloses #34\r\n', ['#34']), [])

    def test_crlf_fenced_and_mixed_paragraphs_preserve_protection_and_line_numbers(self):
        closed_fence = '  ~~~text\r\n\r\nCloses #34\r\n\r\n  ~~~~\r\n\r\nFixes #35\r\n'
        self.assertEqual(closing.check_text(closed_fence, ['#34', '#35']), [(3, '#34')])

        unclosed_fence = '```text\r\n\r\nExample.\r\n\r\nCloses #34\r\n\r\nFixes #35\r\n'
        self.assertEqual(closing.check_text(unclosed_fence, ['#34', '#35']), [(5, '#34'), (7, '#35')])

        negated_then_allowed = 'Accepted.\r\n\r\nDoes not close #34\r\n\r\nFixes #35\r\n'
        self.assertEqual(closing.check_text(negated_then_allowed, ['#34', '#35']), [(3, '#34')])

        bullet_then_allowed = '## Summary\r\n\r\n- Closes #34\r\n\r\nFixes #35\r\n'
        self.assertEqual(closing.check_text(bullet_then_allowed, ['#34', '#35']), [(3, '#34')])

        self.assertEqual(closing.check_text('<!-- comment -->\r\nCloses #34\r\n', ['#34']), [(2, '#34')])
        self.assertEqual(closing.check_text('<!--\r\nCloses #34\r\n-->\r\n', ['#34']), [(2, '#34')])
        self.assertEqual(closing.check_text('does not\r\nclose #34', ['#34']), [(2, '#34')])
        self.assertEqual(closing.check_text('does not close\r\n#34', ['#34']), [(1, '#34')])
        self.assertEqual(closing.check_text('Closes #34\r\nthrough #39', ['#34']), [(1, '#34')])

    def test_multiple_blank_lines_and_leading_or_trailing_blank_lines(self):
        for text, expected_line in [
            ('Accepted evidence.\n\n\nCloses #34', 4),
            ('Accepted evidence.\r\n\r\n\r\nCloses #34', 4),
            ('Accepted evidence.\r\n \r\n\t\r\nCloses #34\r\n', 4),
            ('\r\nCloses #34\r\n', 2),
            ('Closes #34\r\n   \r\n', 1),
        ]:
            with self.subTest(text=text):
                self.assertEqual(closing.check_text(text, ['#34']), [])
                self.assertEqual(closing.check_text(text), [(expected_line, '#34')])

    def test_cr_only_and_mixed_line_endings(self):
        self.assertEqual(closing.check_text('Accepted evidence.\r\rCloses #34', ['#34']), [])
        self.assertEqual(closing.check_text('Refs #1\rDo not close #34'), [(2, '#34')])
        mixed = '## Summary\r\n\r\nAccepted.\n\nCloses #34\r\nFixes #35\r'
        self.assertEqual(closing.check_text(mixed, ['#34', '#35']), [])
        self.assertEqual(
            closing.fenced_lines('```text\r\n\r\nCloses #34\r\n\r\n```\r\n\r\nFixes #35\r\n'),
            {1, 2, 3, 4, 5},
        )
        self.assertEqual(
            closing.fenced_lines('```text\r\rCloses #34\r\r```\r\rFixes #35\r'),
            {1, 2, 3, 4, 5},
        )

    def test_cr_and_non_lf_line_separators_cannot_bypass_fence_protection(self):
        cr_before_fence = 'a\rb\rc\rd\n\n```\n\nCloses #34\n\n```'
        self.assertEqual(closing.check_text(cr_before_fence, ['#34']), [(8, '#34')])

        for sep in ['\u2028', '\u2029', '\x85', '\x0b', '\x0c']:
            with self.subTest(sep=repr(sep)):
                text = f'a{sep}b{sep}c{sep}d\n\n```\n\nCloses #34\n\n```'
                self.assertEqual(closing.check_text(text, ['#34']), [(5, '#34')])
                self.assertEqual(closing.check_text(f'Closes #34{sep}Fixes #35', ['#34', '#35']),
                                 [(1, '#34'), (1, '#35')])
                self.assertEqual(closing.check_text(f'Closes{sep}#34', ['#34']), [(1, '#34')])

    def test_cli_main_handles_crlf_files(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ok_path = Path(tmpdir) / 'ok-pr-body.txt'
            ok_path.write_bytes(b'Accepted evidence.\r\n\r\n\r\nCloses #34\r\nFixes #35\r\n')
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                code = closing.main([str(ok_path), '--allow', '#34', '--allow', '#35'])
            self.assertEqual(code, 0)
            self.assertIn('Text check passed', stdout.getvalue())

            bad_path = Path(tmpdir) / 'fenced-pr-body.txt'
            bad_path.write_bytes(
                'a\u2028b\u2028c\u2028d\r\n\r\n```\r\n\r\nCloses #34\r\n\r\n```\r\n'.encode('utf-8')
            )
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                code = closing.main([str(bad_path), '--allow', '#34'])
            self.assertEqual(code, 1)
            self.assertIn(f'{bad_path}:5: review closing directive for #34', stdout.getvalue())
