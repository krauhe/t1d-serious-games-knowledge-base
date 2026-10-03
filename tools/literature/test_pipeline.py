"""Modeluafhængige test af tekstudtræk fra lange dokumenter og integritetskontrol."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from pypdf import PdfWriter

from tools.literature import convert
from tools.literature.verify import verify


class StubPage:
    def __init__(self, text: str):
        self.text = text

    def extract_text(self):
        return self.text


class StubReader:
    def __init__(self, texts):
        self.pages = [StubPage(text) for text in texts]


class NativeLargeDocumentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='native verifier test ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.output = self.root / 'derived output'
        self.pdf = self.root / 'source article.pdf'
        writer = PdfWriter()
        writer.add_blank_page(width=612, height=792)
        writer.add_blank_page(width=612, height=792)
        with self.pdf.open('wb') as handle:
            writer.write(handle)
        self.source_hash = hashlib.sha256(self.pdf.read_bytes()).hexdigest()
        self.source = {
            'path': str(self.pdf),
            'sha256': self.source_hash,
            'title': 'Synthetic long article',
            'doi': None,
            'identity_status': 'not_verified_by_converter',
            'aliases': [str(self.pdf)],
        }
        self.reader = StubReader(['First page native text.', 'Second page text with β-glucose.'])
        self.settings = {'format_version': 4, 'pipeline': 'standard', 'ocr': 'rapidocr-torch'}

    def build_derivative(self):
        return convert.native_large_document(self.source, self.output, self.settings, self.reader)

    def test_metadata_text_pages_source_hash_links_and_verifier(self):
        info = self.build_derivative()
        article_dir = self.output / self.source_hash[:16]
        main_markdown = article_dir / 'source_article.md'
        markdown = main_markdown.read_text(encoding='utf-8')

        self.assertEqual(info['settings']['pipeline'], 'native-text-large-document')
        self.assertEqual(info['settings']['ocr'], 'none')
        self.assertEqual(info['settings']['device'], 'cpu')
        self.assertFalse(info['page_images_rendered'])
        self.assertEqual(info['page_count'], 2)
        self.assertEqual(info['quality_status'], 'native_text_only_not_verified')
        self.assertEqual(info['source']['sha256'], self.source_hash)
        self.assertEqual(convert.sha256(self.pdf), self.source_hash)
        self.assertEqual(info['artifact_sha256']['source_article.md'], convert.sha256(main_markdown))
        self.assertEqual(markdown.count('## PDF page '), 2)
        self.assertIn('## PDF page 1', markdown)
        self.assertIn('## PDF page 2', markdown)
        self.assertIn('../source%20article.pdf#page=1', markdown)
        self.assertIn('native_text_only_no_layout_ocr_or_figure_extraction', info['warnings'])

        convert.write_index(self.output)
        compact_index = json.loads((self.output / 'index.json').read_text(encoding='utf-8'))
        self.assertEqual(compact_index[0]['text_status'], 'machine_extracted_unverified')
        self.assertNotIn('artifact_sha256', compact_index[0])
        report = verify(self.output)
        self.assertFalse(report['errors'], report['errors'])
        self.assertEqual(report['totals']['conversions'], 1)
        self.assertEqual(report['totals']['source_aliases_verified'], 1)
        self.assertEqual(report['totals']['png_files_verified'], 0)
        self.assertEqual(report['totals']['local_links_checked'], 6)
        self.assertGreaterEqual(len(report['warnings']), 1)  # Identitet og tekstlag er oplysende status, ikke filfejl.

    def test_matching_manifest_reuses_cached_derivative(self):
        first = self.build_derivative()
        second = self.build_derivative()
        self.assertNotIn('cached', first)
        self.assertTrue(second['cached'])
        self.assertEqual(first['directory'], second['directory'])

    def test_changed_artifact_refuses_cache_reuse(self):
        info = self.build_derivative()
        article_dir = self.output / info['directory']
        markdown_path = article_dir / 'source_article.md'
        markdown_path.write_text(markdown_path.read_text(encoding='utf-8') + '\nlocal edit\n', encoding='utf-8')
        with self.assertRaisesRegex(RuntimeError, 'requires inspection'):
            self.build_derivative()

    def test_partial_output_refuses_to_overwrite(self):
        partial = self.output / self.source_hash[:16]
        partial.mkdir(parents=True)
        (partial / 'unfinished.tmp').write_text('partial', encoding='utf-8')
        with self.assertRaisesRegex(RuntimeError, 'Partial derivative'):
            self.build_derivative()

    def test_verifier_detects_missing_artifact(self):
        info = self.build_derivative()
        convert.write_index(self.output)
        (self.output / info['directory'] / 'source_article.md').unlink()
        report = verify(self.output)
        self.assertTrue(report['errors'])
        self.assertIn('artifact_missing', {error['code'] for error in report['errors']})
        self.assertIn('local_link_missing', {error['code'] for error in report['errors']})

    def test_verifier_detects_artifact_hash_mismatch(self):
        info = self.build_derivative()
        convert.write_index(self.output)
        markdown_path = self.output / info['directory'] / 'source_article.md'
        markdown_path.write_text(markdown_path.read_text(encoding='utf-8') + '\nchanged bytes\n', encoding='utf-8')
        report = verify(self.output)
        self.assertTrue(report['errors'])
        self.assertIn('artifact_hash_mismatch', {error['code'] for error in report['errors']})


if __name__ == '__main__':
    unittest.main()
