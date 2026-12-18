"""Test opdateringshookets filbeskyttelse og inkrementelle adfærd uden GPU-modeller."""
import json
import shutil
from pathlib import Path
import socket
import tempfile
import unittest
from unittest.mock import Mock, patch

from pypdf import PdfReader, PdfWriter
from tools.literature import convert, refresh


class ArchiveRefreshTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='archive refresh ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.output = self.root / 'derived'

    def source(self, name='Example_2026_Article.pdf', width=612):
        path = self.root / name
        writer = PdfWriter()
        writer.add_blank_page(width=width, height=792)
        with path.open('wb') as handle:
            writer.write(handle)
        return {'path': str(path), 'sha256': convert.sha256(path), 'title': name,
                'doi': None, 'identity_status': 'not_verified_by_converter', 'aliases': [str(path)]}

    def extract(self, source, output, state):
        return convert.native_large_document(source, output, {'format_version': 4}, PdfReader(source['path']))

    def test_check_is_read_only(self):
        source = self.source()
        report = refresh.refresh([source], self.output)
        self.assertEqual(report['counts']['pending'], 1)
        self.assertFalse(self.output.exists())

    def test_new_copy_indexed_and_repeated_run_skips_extraction(self):
        source = self.source()
        extractor = Mock(side_effect=self.extract)
        first = refresh.refresh([source], self.output, ensure=True, extractor=extractor)
        article_dir = self.output / source['sha256'][:16]
        before = {p.name: convert.sha256(p) for p in article_dir.iterdir()}
        second = refresh.refresh([source], self.output, ensure=True, extractor=extractor)
        self.assertEqual(first['counts']['converted'], 1)
        self.assertEqual(second['counts']['cached'], 1)
        self.assertEqual(extractor.call_count, 1)
        self.assertEqual(before, {p.name: convert.sha256(p) for p in article_dir.iterdir()})
        index = convert.read_json(self.output / 'index.json')
        self.assertEqual(index[0]['sha256'], source['sha256'])
        self.assertTrue((self.output / index[0]['markdown']).is_file())
        self.assertEqual(index[0]['identity_status'], 'not_verified_by_converter')

    def test_modified_reading_copy_is_not_overwritten(self):
        source = self.source()
        self.extract(source, self.output, {})
        target = self.output / source['sha256'][:16] / 'Example_2026_Article.md'
        target.write_text('User note to preserve', encoding='utf-8')
        extractor = Mock()
        report = refresh.refresh([source], self.output, ensure=True, extractor=extractor)
        self.assertEqual(report['counts']['blocked'], 1)
        extractor.assert_not_called()
        self.assertEqual(target.read_text(), 'User note to preserve')

    def test_partial_directory_is_preserved(self):
        source = self.source()
        partial = self.output / source['sha256'][:16]
        partial.mkdir(parents=True)
        note = partial / 'unfinished.txt'
        note.write_bytes(b'preserve')
        report = refresh.refresh([source], self.output, ensure=True, extractor=Mock())
        self.assertEqual(report['counts']['blocked'], 1)
        self.assertEqual(note.read_bytes(), b'preserve')

    def test_one_bad_pdf_does_not_hide_successful_conversion(self):
        bad, good = self.source(), self.source('Other.pdf', width=500)
        def extractor(source, output, state):
            if source == bad:
                raise ValueError('Synthetic corrupt PDF')
            return self.extract(source, output, state)
        report = refresh.refresh([bad, good], self.output, ensure=True, extractor=extractor)
        self.assertEqual(report['counts']['blocked'], 1)
        self.assertEqual(report['counts']['converted'], 1)
        self.assertEqual(convert.read_json(self.output / 'index.json')[0]['sha256'], good['sha256'])

    def test_batch_limit_retains_pending_work(self):
        sources = [self.source(), self.source('Other.pdf', width=500)]
        report = refresh.refresh(sources, self.output, ensure=True, limit=1, extractor=self.extract)
        self.assertEqual(report['counts']['converted'], 1)
        self.assertEqual(report['counts']['pending'], 1)

    def test_existing_lock_not_deleted(self):
        self.output.mkdir()
        lock = self.output / '.refresh.lock'
        lock.write_text('another process')
        with self.assertRaises(RuntimeError):
            refresh.refresh([], self.output, ensure=True)
        self.assertEqual(lock.read_text(), 'another process')

    def test_changed_original_is_not_reported_as_cached(self):
        source = self.source()
        self.extract(source, self.output, {})
        Path(source['path']).write_bytes(b'changed PDF')
        status, _, reason = refresh.inspect_derivative(source, self.output)
        self.assertEqual(status, 'blocked')
        self.assertIn('changed bytes', reason)

    def test_moved_tree_reuses_identical_source_without_rewriting_derivative(self):
        source = self.source()
        info = self.extract(source, self.output, {})
        article = self.output / info['directory']
        before = {p.name: p.read_bytes() for p in article.iterdir()}
        moved = self.root / 'new computer'
        moved.mkdir()
        shutil.move(str(Path(source['path'])), str(moved / 'Example_2026_Article.pdf'))
        shutil.move(str(self.output), str(moved / 'derived'))
        source = source | {'path': str(moved / 'Example_2026_Article.pdf')}
        report = refresh.refresh([source], moved / 'derived', index_only=True)
        self.assertEqual(report['counts']['cached'], 1)
        self.assertEqual(report['counts']['blocked'], 0)
        after = {p.name: p.read_bytes() for p in (moved / 'derived' / info['directory']).iterdir()}
        self.assertEqual(before, after)
        index = convert.read_json(moved / 'derived/index.json')
        self.assertEqual(index[0]['original_pdf'], '../Example_2026_Article.pdf')

    def test_identical_alias_does_not_excuse_a_broken_reader_link(self):
        source = self.source()
        self.extract(source, self.output, {})
        alias = self.root / 'renamed.pdf'
        Path(source['path']).rename(alias)
        source['path'] = str(alias)
        self.assertEqual(refresh.inspect_derivative(source, self.output)[0], 'blocked')

    def test_index_only_never_converts_pending_sources(self):
        source = self.source()
        extractor = Mock(side_effect=AssertionError('must never run'))
        report = refresh.refresh([source], self.output, index_only=True, extractor=extractor)
        extractor.assert_not_called()
        self.assertEqual(report['mode'], 'index-only')
        self.assertEqual(report['counts']['pending'], 1)
        self.assertEqual(set(p.name for p in self.output.iterdir()),
                         {'index.json', 'index.html', 'refresh-status.json'})

    def test_unsafe_artifact_path_rejected(self):
        source = self.source()
        info = self.extract(source, self.output, {})
        path = self.output / info['directory'] / 'conversion.json'
        info['artifacts'].append('../../outside.md')
        path.write_text(json.dumps(info), encoding='utf-8')
        self.assertEqual(refresh.inspect_derivative(source, self.output)[0], 'blocked')

    def test_non_pdf_signature_rejected_before_loading_models(self):
        path = self.root / 'false.pdf'
        path.write_bytes(b'<html>Access denied</html>')
        with self.assertRaisesRegex(ValueError, 'Not a PDF'):
            refresh.extract_new({'path': str(path)}, self.output, {})

    def test_python_network_fallback_disabled_and_restored(self):
        original = socket.create_connection
        with refresh.local_extraction_only():
            with self.assertRaisesRegex(OSError, 'offline'):
                socket.create_connection(('example.invalid', 443))
        self.assertIs(socket.create_connection, original)

    def test_inventory_problems_retained_in_private_report(self):
        problems = [{'error': 'Missing registered original'}]
        refresh.refresh([], self.output, ensure=True, inventory_problems=problems)
        self.assertEqual(convert.read_json(self.output / 'refresh-status.json')['inventory_problems'], problems)

    def test_changed_identity_updates_index_without_rewriting_derivative(self):
        source = self.source()
        self.extract(source, self.output, {})
        manifest = self.output / source['sha256'][:16] / 'conversion.json'
        before = manifest.read_bytes()
        source['title'] = 'A newly verified title'
        source['identity_status'] = 'intake_identity_checked'
        refresh.refresh([source], self.output, ensure=True)
        self.assertEqual(convert.read_json(self.output / 'index.json')[0]['title'], source['title'])
        self.assertEqual(manifest.read_bytes(), before)
        source['identity_status'] = 'not_verified_by_converter'
        refresh.refresh([source], self.output, ensure=True)
        self.assertEqual(convert.read_json(self.output / 'index.json')[0]['identity_status'], 'not_verified_by_converter')


class IntakeDiscoveryTests(unittest.TestCase):
    def test_future_register_and_uppercase_pdf_and_html_are_handled(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            private = root / 'private-literature'
            articles = private / 'articles'
            articles.mkdir(parents=True)
            pdf = articles / 'New_2027_Article.PDF'
            pdf.write_bytes(b'synthetic file')
            html = articles / 'New_2027_FullText.html'
            html.write_text('<article>Full text</article>')
            record = {'sha256': convert.sha256(pdf), 'archive_status': 'canonical_reading_copy',
                      'title': 'Verified future title', 'doi': '10.0000/test', 'destinations': [str(pdf)]}
            (private / 'intake-2027-01-01.json').write_text(json.dumps({'records': [record]}))
            with patch.object(convert, 'ROOT', root):
                sources = convert.sources('all-pdfs')
            self.assertEqual(len(sources), 1)
            self.assertEqual(sources[0]['title'], 'Verified future title')
            self.assertEqual(sources[0]['identity_status'], 'intake_identity_checked')

    def test_conflicting_identity_is_not_silently_trusted(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            private = root / 'private-literature'
            private.mkdir()
            pdf = private / 'Example.pdf'
            pdf.write_bytes(b'example')
            record = {'sha256': convert.sha256(pdf), 'archive_status': 'canonical_reading_copy',
                      'title': 'First title', 'doi': None, 'destinations': [str(pdf)]}
            (private / 'intake-2026-01-01.json').write_text(json.dumps({'records': [record]}))
            record['title'] = 'Conflicting title'
            (private / 'intake-2026-02-01.json').write_text(json.dumps({'records': [record]}))
            problems = []
            with patch.object(convert, 'ROOT', root):
                sources = convert.sources('all-pdfs', problems)
            self.assertEqual(sources[0]['identity_status'], 'not_verified_by_converter')
            self.assertEqual(len(problems), 1)

    def test_stale_alias_is_recovered_only_by_identical_canonical_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            private = root / 'private-literature'
            articles = private / 'articles'
            articles.mkdir(parents=True)
            pdf = articles / 'Moved.pdf'
            pdf.write_bytes(b'identical original')
            record = {'sha256': convert.sha256(pdf), 'archive_status': 'canonical_reading_copy',
                      'title': 'Verified title', 'doi': None,
                      'destinations': [str(root / 'other computer/Moved.pdf')]}
            (private / 'intake-2026-01-01.json').write_text(json.dumps({'records': [record]}))
            problems = []
            with patch.object(convert, 'ROOT', root):
                sources = convert.sources('all-pdfs', problems)
            self.assertEqual(problems, [])
            self.assertEqual(sources[0]['title'], 'Verified title')
            pdf.write_bytes(b'different bytes with same filename')
            with patch.object(convert, 'ROOT', root):
                changed = convert.sources('all-pdfs', problems)
            self.assertEqual(len(problems), 1)
            self.assertEqual(changed[0]['identity_status'], 'not_verified_by_converter')

    def test_missing_old_destination_does_not_abort_inventory(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            private = root / 'private-literature'
            private.mkdir()
            record = {'sha256': 'a'*64, 'archive_status': 'canonical_reading_copy',
                      'destinations': [str(private / 'Missing.pdf')]}
            (private / 'intake-2026-01-01.json').write_text(json.dumps({'records': [record]}))
            problems = []
            with patch.object(convert, 'ROOT', root):
                sources = convert.sources('all-pdfs', problems)
            self.assertEqual(sources, [])
            self.assertEqual(len(problems), 1)


if __name__ == '__main__':
    unittest.main()
