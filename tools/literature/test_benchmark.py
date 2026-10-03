"""Test af benchmark-udvalg, sidegrænser og beskyttelse mod overskrivning."""
from pathlib import Path
import tempfile
import unittest

from tools.literature import prepare_benchmark as benchmark


class BenchmarkTests(unittest.TestCase):
    def test_fixed_selection_has_thirty_unique_pages(self):
        pairs = [(name, page) for name, pages, _ in benchmark.SELECTION for page in pages]
        self.assertEqual(len(pairs), 30)
        self.assertEqual(len(set(pairs)), 30)
        self.assertEqual(len({name for name, _ in pairs}), 10)

    def test_section_does_not_include_next_page(self):
        text = '# Work\n\n## PDF page 1\nalpha\n\n## PDF page 2\nbeta\n'
        self.assertEqual(benchmark.page_section(text, 1), 'alpha')
        self.assertEqual(benchmark.page_section(text, 2), 'beta')

    def test_page_number_is_not_a_prefix(self):
        text = '## PDF page 10\nten\n\n## PDF page 1\none\n'
        self.assertEqual(benchmark.page_section(text, 1), 'one')

    def test_missing_page_is_an_error(self):
        with self.assertRaises(ValueError):
            benchmark.page_section('## PDF page 2\ntext', 1)

    def test_output_must_be_private(self):
        with self.assertRaises(ValueError):
            benchmark.prepare(benchmark.ROOT / 'public-benchmark')

    def test_existing_directory_is_never_replaced(self):
        # Midlertidig mappe slettes af standardbiblioteket efter testen.
        # Produktionsoriginaler og eksisterende benchmark-filer berøres ikke.
        with tempfile.TemporaryDirectory(prefix='benchmark-guard-') as temp:
            from unittest.mock import patch
            task_root = Path(temp)
            private = task_root / 'private-literature'
            private.mkdir()
            with patch.object(benchmark, 'ROOT', task_root):
                with self.assertRaises(FileExistsError):
                    benchmark.prepare(private)


class AssessmentValidationTests(unittest.TestCase):
    def setUp(self):
        from tools.literature.finalize_benchmark import validate_scores
        self.validate = validate_scores
        self.samples = [{'sample_id': f'S{i:02d}'} for i in range(1, 31)]
        self.checkpoints = {'pages': {row['sample_id']: ['check'] * 4 for row in self.samples}}
        self.evaluation = {'pages': {row['sample_id']: {'local': ['pass'] * 4, 'cloud': ['pass'] * 4}
                                     for row in self.samples}}

    def test_complete_assessment_accepted(self):
        self.validate(self.samples, self.checkpoints, self.evaluation)

    def test_unknown_grade_rejected(self):
        self.evaluation['pages']['S01']['cloud'][0] = 'looks_fine'
        with self.assertRaises(ValueError):
            self.validate(self.samples, self.checkpoints, self.evaluation)

    def test_missing_assessment_rejected(self):
        self.evaluation['pages'].pop('S30')
        with self.assertRaises(ValueError):
            self.validate(self.samples, self.checkpoints, self.evaluation)

    def test_duplicate_samples_rejected(self):
        self.samples[-1] = self.samples[0]
        with self.assertRaises(ValueError):
            self.validate(self.samples, self.checkpoints, self.evaluation)


if __name__ == '__main__':
    unittest.main()
