"""Klargør 30 vanskelige PDF-sider til en separat, privat konverteringstest.

Scriptet kalder ingen cloudmodel. Det fastlåser kilder, sidevalg og lokale
baselines, så en senere sammenligning ikke udvælger sider efter GPT-resultatet.
Originaler og eksisterende konverteringer læses kun og ændres aldrig.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re

from PIL import Image, ImageDraw
import pypdfium2 as pdfium

try:
    from .convert import ROOT, read_json, relative_url, sha256
except ImportError:  # Direkte scriptkørsel uden pakke-kontekst.
    from convert import ROOT, read_json, relative_url, sha256


# Sidetal er PDF-sekvensnumre, ikke tidsskriftets trykte sidetal.
# Kendte svagheder indgår bevidst; dette er ikke en tilfældig biblioteksprøve.
SELECTION = [
    ('DallaMan_2014_UVAPadovaT1DSimulator.pdf', [6, 7, 8], 'tables; equations; subscripts'),
    ('Somogyi_1959_InsulinDosageCarbohydrateUtilization.pdf', [2, 3, 4], 'historical tables; graphs; print'),
    ('VanCauter_1991_CircadianRhythmicityAndSleep.pdf', [5, 6, 7], 'merged cells; footnotes; multi-panel figures'),
    ('Reinders_2026_SugarVitaSeriousGameRCT.pdf', [4, 5, 6], 'reading order; screenshot; results tables'),
    ('Cahill_1959_RW_BloodGlucoseLiver.pdf', [3, 12, 13], 'historical print; diagrams; missing text'),
    ('Gerich_2001_RW_RenalGluconeogenesis.pdf', [3, 5, 6], 'three columns; units; tables and figures'),
    ('Frid_2016_InsulinDeliveryRecommendations.pdf', [3, 6, 12], 'dense columns; recommendation hierarchy'),
    ('Hovorka_2004_NonlinearMPC.pdf', [3, 4, 5], 'mathematical model; notation; scientific layout'),
    ('AlAhdab_2021_GlucoseInsulinMedicationsLifestyleT2D.pdf', [3, 6, 12], 'equations; tables; diagrams'),
    ('Sorensen_1985_GlucoseMetabolismThesis.pdf', [50, 100, 300], 'scanned thesis; absent text layer'),
]


def page_section(markdown: str, number: int) -> str:
    """Bevar den præcise sideblok uden at omskrive baseline-teksten."""
    match = re.search(rf'^## PDF page {number}\s*\n(.*?)(?=^## PDF page \d+\s*$|\Z)',
                      markdown, flags=re.MULTILINE | re.DOTALL)
    if match is None:
        raise ValueError(f'Missing baseline page {number}')
    return match.group(1).strip()


def prepare(output: Path) -> dict:
    private_root = (ROOT / 'private-literature').resolve()
    output = output.resolve()
    if not output.is_relative_to(private_root):
        raise ValueError('Benchmark outputs must stay in private-literature')
    if output.exists():
        raise FileExistsError('Refusing to replace an existing benchmark')
    index_root = private_root / 'derived/docling-torch-v4'
    index = read_json(index_root / 'index.json')
    sources = []
    # Kontrollér samtlige kilder før første output, inklusive hash og sideantal.
    for filename, numbers, difficulty in SELECTION:
        matches = []
        for record in index:
            metadata_path = index_root / record['metadata']
            metadata = read_json(metadata_path)
            if Path(metadata['source']['path']).name == filename:
                matches.append((record, metadata_path, metadata))
        if len(matches) != 1:
            raise ValueError(f'Expected one source: {filename}; found {len(matches)}')
        record, metadata_path, metadata = matches[0]
        original = Path(metadata['source']['path'])
        if sha256(original) != record['sha256']:
            raise ValueError(f'Original changed: {filename}')
        if max(numbers) > record['page_count']:
            raise ValueError(f'Invalid page selection: {filename}')
        baseline = index_root / record['markdown']
        expected = metadata['artifact_sha256'][baseline.name]
        if sha256(baseline) != expected:
            raise ValueError(f'Baseline changed: {baseline}')
        sources.append((filename, numbers, difficulty, record, metadata_path, metadata, baseline))

    output.mkdir(parents=True)
    entries = []
    sections = []
    for filename, numbers, difficulty, record, metadata_path, metadata, baseline in sources:
        baseline_text = baseline.read_text(encoding='utf-8')
        original = Path(metadata['source']['path'])
        for number in numbers:
            sample_id = f'S{len(entries) + 1:02d}'
            page_image = metadata_path.parent / 'pages' / f'page-{number:04d}.png'
            if page_image.exists():
                if sha256(page_image) != metadata['artifact_sha256'][f'pages/page-{number:04d}.png']:
                    raise ValueError(f'Page image changed: {page_image}')
            else:
                # Store dokumenter har ingen eksisterende sidebilleder.
                # Render kun de valgte sider, uden OCR og uden at redigere PDF'en.
                page_image = output / f'{sample_id}-original.png'
                with pdfium.PdfDocument(str(original)) as document:
                    page = document[number - 1]
                    bitmap = page.render(scale=2)
                    bitmap.to_pil().save(page_image)
                    bitmap.close()
                    page.close()
            page_baseline = page_section(baseline_text, number)
            (output / f'{sample_id}-local.md').write_text(page_baseline + '\n', encoding='utf-8')
            entry = {
                'sample_id': sample_id, 'filename': filename, 'pdf_page': number,
                'difficulty': difficulty, 'source_sha256': record['sha256'],
                'identity_status': record['identity_status'],
                'original_pdf': relative_url(original, output),
                'original_page_image': relative_url(page_image, output),
                'page_image_sha256': sha256(page_image),
                'baseline_full_markdown': relative_url(baseline, output),
                'baseline_page_markdown': f'{sample_id}-local.md',
                'baseline_page_sha256': sha256(output / f'{sample_id}-local.md'),
                'baseline_pipeline': metadata['settings']['pipeline'],
                'local_page_checks': next(item for item in metadata['page_checks'] if item['pdf_page'] == number),
                'cloud_status': 'not_run', 'quality_assessment': 'pending',
            }
            entries.append(entry)
            sections.append(
                f'<section><h2>{sample_id}: {html.escape(filename)} - PDF page {number}</h2>'
                f'<p>{html.escape(difficulty)}</p>'
                f'<p><a href="{entry["original_pdf"]}#page={number}">Original PDF</a> | '
                f'<a href="{entry["original_page_image"]}">Full-size page</a> | '
                f'<a href="{entry["baseline_full_markdown"]}">Complete local baseline</a></p>'
                f'<img loading="lazy" src="{entry["original_page_image"]}" alt="Original page {number}">'
                f'<details><summary>Local extraction (not verified)</summary>'
                f'<pre>{html.escape(page_baseline)}</pre></details></section>')
        if sha256(original) != record['sha256']:
            raise ValueError('Source changed during preparation')

    # Kontaktark viser kun sidevalg/layout; de er ikke præcise korrekturvisninger.
    for start in range(0, len(entries), 6):
        sheet = Image.new('RGB', (1500, 1440), 'white')
        draw = ImageDraw.Draw(sheet)
        for offset, entry in enumerate(entries[start:start + 6]):
            from urllib.parse import unquote
            image_path = (output / unquote(entry['original_page_image'])).resolve()
            with Image.open(image_path) as page_image:
                thumb = page_image.convert('RGB')
                thumb.thumbnail((490, 655))
                x, y = (offset % 3) * 500, (offset // 3) * 720
                sheet.paste(thumb, (x, y + 40))
                draw.text((x + 5, y + 5), f'{entry["sample_id"]} | PDF {entry["pdf_page"]} | {entry["filename"][:43]}', fill='black')
        sheet.save(output / f'contact-{start // 6 + 1}.png')

    manifest = {
        'prepared_at': datetime.now(timezone.utc).isoformat(),
        'status': 'prepared_not_cloud_tested',
        'selection': 'purposive_difficult_pages_not_population_representative',
        'sample_count': len(entries), 'work_count': len(sources),
        'cloud_pages_completed': 0, 'api_calls_made': 0,
        'execution_route': 'not_selected',
        'candidate_model': None,
        'actual_token_usage': None,
        'assessment_design': {
            'reference': 'Original PDF page, not extracted native text or another model',
            'dimensions': ['body_text_coverage', 'reading_order', 'numeric_values_and_units',
                           'table_row_column_association', 'equation_symbols', 'captions',
                           'unsupported_additions', 'uncertainty_marking'],
            'separate_outcomes': ['faithful_machine_readable_content', 'retained_original_image'],
            'local_modes': 'Report standard layout/OCR separately from three native-only scanned pages',
            'before_scoring': 'Inspect all selected pages at full size and predefine checkable blocks/cells/symbols',
            'cost': 'Record usage/latency only if actually exposed; separate subscription quotas, API tariffs and measured charges',
            'retries': 'No silent retries; log failed/partial calls and stop when remaining budget cannot cover another request',
        },
        'samples': entries,
    }
    (output / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (output / 'index.html').write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        '<title>30 difficult PDF pages - benchmark preparation</title>'
        '<style>body{font:16px/1.5 system-ui;background:#edf1f1;color:#203444;margin:2rem auto;max-width:1100px}'
        'section{background:white;padding:1.5rem;margin:2rem 0}h2{overflow-wrap:anywhere;font-size:1.1rem}'
        'img{max-width:100%}pre{white-space:pre-wrap;overflow-wrap:anywhere}a{color:#00686c}</style>'
        '<h1>30 difficult PDF pages</h1><p>Prepared only. No cloud transcription, comparative accuracy result, '
        'or API charge exists yet. Selected pages are deliberately difficult, not representative of the entire library.</p>'
        + ''.join(sections) + '</html>', encoding='utf-8')
    return {'output': str(output), 'sample_count': len(entries), 'status': manifest['status']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    arguments = parser.parse_args()
    print(json.dumps(prepare(arguments.output), indent=2))
