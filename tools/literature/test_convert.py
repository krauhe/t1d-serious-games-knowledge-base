"""Regressionstest af lokale hjælpefunktioner uden at indlæse dokumentmodeller."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


CONVERT_PATH = Path(__file__).with_name('convert.py')
SPEC = importlib.util.spec_from_file_location('literature_convert', CONVERT_PATH)
convert = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(convert)


class SafeStemTests(unittest.TestCase):
    def test_safe_stem_removes_non_ascii_and_normalizes_separators(self):
        self.assertEqual(convert.safe_stem('Ångström & glucose — notes'), 'Angstrom_glucose_notes')

    def test_safe_stem_truncates_to_one_hundred_characters(self):
        result = convert.safe_stem('a' * 125)
        self.assertEqual(len(result), 100)
        self.assertEqual(result, 'a' * 100)

    def test_safe_stem_uses_fallback_for_empty_ascii_result(self):
        self.assertEqual(convert.safe_stem('東京'), 'article')


class RelativeUrlTests(unittest.TestCase):
    def test_unqualified_web_host_is_plain_text(self):
        self.assertEqual(convert.unlink_bare_web_hosts('[www.example.org](www.example.org)'), 'www.example.org')
        self.assertEqual(convert.unlink_bare_web_hosts('[Journal](www.example.org)'), 'Journal (www.example.org)')

    def test_normal_links_are_unchanged(self):
        source = '[Page](pages/page-0001.png) [Journal](https://example.org)'
        self.assertEqual(convert.unlink_bare_web_hosts(source), source)

    def test_relative_url_escapes_spaces_and_hashes_but_keeps_path_separators(self):
        with tempfile.TemporaryDirectory(prefix='literature url ') as temporary:
            root = Path(temporary)
            folder = root / 'output folder'
            source = root / 'source #1' / 'paper # draft.pdf'
            folder.mkdir()
            source.parent.mkdir()
            source.touch()

            url = convert.relative_url(source, folder)

        self.assertEqual(url, '../source%20%231/paper%20%23%20draft.pdf')


class PageCheckTests(unittest.TestCase):
    def test_empty_source_and_empty_markdown_reports_no_text_and_unavailable_recall(self):
        check = convert.page_check('', '')
        self.assertEqual(check['source_tokens'], 0)
        self.assertIsNone(check['token_recall'])
        self.assertIn('no_markdown_text_check_page_image', check['warnings'])

    def test_sparse_source_does_not_trigger_large_page_overlap_threshold(self):
        check = convert.page_check('one two three four five', 'unrelated words')
        self.assertEqual(check['source_tokens'], 5)
        self.assertEqual(check['token_recall'], 0.0)
        self.assertIn('source_text_sparse_or_unavailable_ocr_unverified', check['warnings'])
        self.assertNotIn('low_overlap_with_existing_pdf_text', check['warnings'])

    def test_substantial_text_loss_is_flagged(self):
        source = ' '.join(['glucose'] * 120 + ['insulin'] * 20)
        check = convert.page_check(source, 'glucose glucose glucose')
        self.assertLess(check['token_recall'], 0.70)
        self.assertIn('low_overlap_with_existing_pdf_text', check['warnings'])

    def test_repeated_output_is_flagged_by_length_ratio(self):
        source = ' '.join(['glucose'] * 110)
        markdown = ' '.join(['glucose'] * 230)
        check = convert.page_check(source, markdown)
        self.assertGreater(check['length_ratio'], 2.0)
        self.assertIn('possible_repetition_or_layout_duplication', check['warnings'])


class HashAndSourceTests(unittest.TestCase):
    def test_sha256_matches_standard_digest(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / 'paper.pdf'
            path.write_bytes(b'local pdf bytes')
            self.assertEqual(convert.sha256(path), hashlib.sha256(b'local pdf bytes').hexdigest())

    def test_sources_deduplicates_identical_pdf_copies_and_keeps_aliases(self):
        with tempfile.TemporaryDirectory(prefix='literature sources ') as temporary:
            root = Path(temporary) / 'knowledge base'
            article_dir = root / 'private-literature' / 'articles'
            reference_dir = root.parent / 'Diabetes Simulator - Virtuel udforskning af din virkelighed' / 'docs' / 'references'
            article_dir.mkdir(parents=True)
            reference_dir.mkdir(parents=True)
            first = article_dir / 'Canonical_Paper.pdf'
            duplicate = reference_dir / 'Duplicate_Name.pdf'
            content = b'identical local article fixture'
            first.write_bytes(content)
            duplicate.write_bytes(content)
            digest = hashlib.sha256(content).hexdigest()

            register = root / 'private-literature' / 'intake-2026-10-03.json'
            register.write_text(json.dumps({'records': [{
                'sha256': digest,
                'archive_status': 'canonical_reading_copy',
                'title': 'Canonical title',
                'doi': '10.0000/example',
                'destinations': [str(first), str(duplicate)],
            }]}), encoding='utf-8')

            with patch.object(convert, 'ROOT', root):
                sources = convert.sources('all-pdfs')

        self.assertEqual(len(sources), 1)
        self.assertEqual(sources[0]['sha256'], digest)
        self.assertEqual(Path(sources[0]['path']).name, 'Canonical_Paper.pdf')
        self.assertEqual(sources[0]['title'], 'Canonical title')
        self.assertCountEqual(sources[0]['aliases'], [str(first), str(duplicate)])


if __name__ == '__main__':
    unittest.main()
