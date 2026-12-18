"""Lav private, sporbare Markdown-læsekopier med lokale PDF- og billedreferencer.

Originaler ændres aldrig. Standardpipeline bevarer tekst frem for at omskrive den.
Sider, figurudsnit og struktureret JSON gør usikre tabeller/formler kontrollerbare.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import html
import importlib.metadata
import json
import logging
import os
from pathlib import Path
import re
import sys
import time
import unicodedata
from urllib.parse import quote, unquote, urlsplit
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RUNTIME = Path(os.environ.get('USERPROFILE', str(Path.home()))) / '.cache/t1d-literature'
FORMAT_VERSION = 4
CSS = '''body{font:17px/1.6 system-ui,sans-serif;color:#203444;background:#edf1f1;margin:0}
main{max-width:1080px;margin:auto;padding:2rem;background:#fff}a{color:#00686c}
img{max-width:100%;height:auto}table{display:block;overflow:auto;border-collapse:collapse;font-size:.88rem}
td,th{border:1px solid #bbc9cd;padding:.3rem .5rem}pre{white-space:pre-wrap}code{overflow-wrap:anywhere}
.notice{background:#fff5d7;padding:1rem}.page{border-top:3px solid #52878a;margin-top:3rem;padding-top:1rem}
.links{display:flex;gap:1rem;flex-wrap:wrap}h1{font-size:1.8rem}h2{font-size:1.35rem}
details{margin:1rem 0}input{font:inherit;padding:.5rem;width:90%}li{margin:.5rem 0}
@media print{main{padding:0}.page{break-before:page}.links,.notice{display:none}}'''


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def safe_stem(stem):
    ascii_name = unicodedata.normalize('NFKD', stem).encode('ascii', 'ignore').decode()
    return re.sub(r'[^A-Za-z0-9_-]+', '_', ascii_name).strip('_')[:100] or 'article'


def relative_url(path, folder):
    return quote(Path(os.path.relpath(path, folder)).as_posix(), safe='/.-_')


def unlink_bare_web_hosts(markdown):
    """Bevar www-adresser som tekst; gæt ikke protokol eller lav falske lokale links."""
    def plain(match):
        label, url = match.groups()
        return label if label == url else f'{label} ({url})'
    return re.sub(r'\[([^\]\n]+)\]\((www\.[^)\s]+)\)', plain, markdown, flags=re.IGNORECASE)


def reader_pdf_paths(reader):
    """Resolve local PDF links without relying on another computer's absolute paths."""
    class Links(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.paths = []
        def handle_starttag(self, tag, attrs):
            for key, value in attrs:
                if tag == 'a' and key == 'href' and value:
                    url = urlsplit(value)
                    if not url.scheme and not url.netloc and unquote(url.path).lower().endswith('.pdf'):
                        self.paths.append((reader.parent / unquote(url.path)).resolve())
    parser = Links()
    parser.feed(reader.read_text(encoding='utf-8-sig'))
    return list(dict.fromkeys(parser.paths))


def sources(scope, problems=None):
    # Nye modtagelsesregistre skal virke uden at hardkode endnu en dato i værktøjet.
    # Ukendte filer må gerne udtrækkes, men får ikke bibliografisk godkendelse.
    problems = problems if problems is not None else []
    known, conflicts = {}, set()
    for register_path in sorted((ROOT / 'private-literature').glob('intake-*.json')):
        try:
            records = read_json(register_path)['records']
            for record in records:
                if record.get('archive_status') != 'canonical_reading_copy':
                    continue
                fingerprint = record['sha256']
                previous = known.get(fingerprint)
                if previous and any(previous.get(key) != record.get(key) for key in ('title', 'doi')):
                    conflicts.add(fingerprint)
                    problems.append({'path': str(register_path), 'error': 'Conflicting bibliographic identity for ' + fingerprint})
                elif previous:
                    previous['destinations'] = list(dict.fromkeys(previous.get('destinations', []) + record.get('destinations', [])))
                else:
                    known[fingerprint] = dict(record)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            problems.append({'path': str(register_path), 'error': 'Unreadable intake register: ' + str(exc)})
    paths = [Path(path) for record in known.values() for path in record.get('destinations', [])]
    if scope == 'all-pdfs':
        paths += [p for p in (ROOT / 'private-literature/articles').glob('*') if p.suffix.lower() == '.pdf']
        sibling = ROOT.parent / 'Diabetes Simulator - Virtuel udforskning af din virkelighed/docs/references'
        paths += [p for p in sibling.glob('*') if p.suffix.lower() == '.pdf']
    grouped, missing = {}, []
    expected_by_path = {str(Path(path)): record['sha256'] for record in known.values()
                        for path in record.get('destinations', [])}
    for path in dict.fromkeys(paths):
        if path.suffix.lower() != '.pdf':
            continue
        try:
            fingerprint = sha256(path)
        except OSError as exc:
            missing.append({'path': str(path), 'error': str(exc)})
            continue
        if fingerprint in grouped:
            if str(path) not in grouped[fingerprint]['aliases']:
                grouped[fingerprint]['aliases'].append(str(path))
            continue
        source = known.get(fingerprint, {}) if fingerprint not in conflicts else {}
        grouped[fingerprint] = {
            'path': str(path), 'sha256': fingerprint,
            'title': source.get('title', 'Unverified file: ' + path.name), 'doi': source.get('doi'),
            'identity_status': 'intake_identity_checked' if source else 'not_verified_by_converter',
            'aliases': source.get('destinations', [str(path)]),
        }
    # A stale machine-specific alias is not a missing article when identical bytes
    # were found in the current canonical directories. Preserve intake history.
    problems.extend(item for item in missing if expected_by_path.get(item['path']) not in grouped)
    if scope == 'pilot':
        pilot = read_json(Path(__file__).with_name('pilot.json'))['articles']
        order = {r['filename']: i for i, r in enumerate(pilot)}
        grouped = {k: v for k, v in grouped.items() if Path(v['path']).name in order}
        return sorted(grouped.values(), key=lambda r: order[Path(r['path']).name])
    return list(grouped.values())


def runtime_settings(runtime):
    # Modeller hentes først ved behov; artikler sendes ikke til downloadserverne.
    os.environ['HF_HOME'] = str(runtime / 'models/huggingface')
    os.environ['TORCH_HOME'] = str(runtime / 'models/torch')
    os.environ['HF_HUB_DISABLE_TELEMETRY'] = '1'
    os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING'] = '1'
    os.environ['DO_NOT_TRACK'] = '1'


def make_converter(device, ocr_backend='onnxruntime'):
    from docling.datamodel.accelerator_options import AcceleratorDevice, AcceleratorOptions
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions, RapidOcrOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption
    options = PdfPipelineOptions()
    options.accelerator_options = AcceleratorOptions(device=AcceleratorDevice(device), num_threads=4)
    options.do_ocr = True
    options.ocr_options = RapidOcrOptions(backend=ocr_backend, rapidocr_params={
        'EngineConfig.onnxruntime.use_cuda': False,
        **({'Det.use_cuda': False, 'Cls.use_cuda': False, 'Rec.use_cuda': False} if ocr_backend == 'onnxruntime' else {})})
    options.do_table_structure = True
    options.generate_page_images = True
    options.generate_picture_images = True
    options.images_scale = 2.0
    options.enable_remote_services = False
    options.allow_external_plugins = False
    return DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=options)})


def text_tokens(text):
    return Counter(re.findall(r'[a-z0-9]+', text.lower()))


class ConversionWarnings(logging.Handler):
    """Bevar modeladvarsler, især om udeladte tabelceller, i artikelens metadata."""
    def __init__(self):
        super().__init__(level=logging.WARNING)
        self.messages = []

    def emit(self, record):
        self.messages.append(record.getMessage())


def original_crop(item, document):
    """Lidt margen bevarer prikker, accenter og indeks ved modellens beskæringskant."""
    if not item.prov:
        return None
    prov = item.prov[0]
    page = document.pages.get(prov.page_no)
    if page is None or page.image is None:
        return None
    image = page.image.pil_image
    box = prov.bbox.to_top_left_origin(page.size.height).scale_to_size(old_size=page.size, new_size=page.image.size)
    left, top, right, bottom = box.as_tuple()
    margin = 8
    return image.crop((max(0, left - margin), max(0, top - margin), min(image.width, right + margin), min(image.height, bottom + margin)))


def page_check(source_text, markdown):
    # Diagnostik, ikke bevis for korrekt OCR: billedbaserede sider kan mangle tekstlag.
    source = text_tokens(source_text)
    target = text_tokens(markdown)
    denominator = sum(source.values())
    recall = sum((source & target).values()) / denominator if denominator else None
    ratio = sum(target.values()) / denominator if denominator else None
    warnings = []
    if denominator < 20:
        warnings.append('source_text_sparse_or_unavailable_ocr_unverified')
    if denominator > 100 and recall < 0.70:
        warnings.append('low_overlap_with_existing_pdf_text')
    if denominator > 100 and ratio > 2.0:
        warnings.append('possible_repetition_or_layout_duplication')
    if not markdown.strip():
        warnings.append('no_markdown_text_check_page_image')
    return {'source_tokens': denominator, 'output_tokens': sum(target.values()),
            'token_recall': round(recall, 3) if recall is not None else None,
            'length_ratio': round(ratio, 3) if ratio is not None else None, 'warnings': warnings}


def native_large_document(source, out_root, settings, reader):
    """Udtræk store bøger sidevis uden at holde hundredvis af GPU-sidebilleder i RAM.

    Dette er kun tekstlaget. Figurer, scanninger og tabeller læses i original-PDF'en.
    Den særskilte pipeline-status forhindrer forveksling med layout/OCR-udtrækket.
    """
    target = out_root / source['sha256'][:16]
    metadata_path = target / 'conversion.json'
    native_settings = settings | {'pipeline': 'native-text-large-document', 'ocr': 'none', 'device': 'cpu'}
    if metadata_path.exists():
        existing = read_json(metadata_path)
        if existing['settings'] == native_settings and existing['source']['sha256'] == source['sha256']:
            if existing.get('artifact_sha256') and all((target / name).is_file() and sha256(target / name) == fingerprint for name, fingerprint in existing['artifact_sha256'].items()):
                return existing | {'cached': True}
        raise RuntimeError(f'Existing large-document derivative requires inspection: {target}')
    if target.exists():
        raise RuntimeError(f'Partial derivative exists; inspect before retrying: {target}')
    started = time.monotonic()
    target.mkdir(parents=True)
    source_path = Path(source['path'])
    notice = 'Text-layer-only extraction for a long document. No OCR, figure detection or table reconstruction was performed. Read figures, equations and missing/scanned text in the original PDF.'
    markdown = [f"# {source['title']}", '', notice, '', f"Source SHA-256: `{source['sha256']}`", '']
    sections, checks = [], []
    for number, page in enumerate(reader.pages, 1):
        try:
            text = page.extract_text() or ''
        except Exception:
            text = ''
        url = relative_url(source_path, target) + f'#page={number}'
        check = page_check(text, text)
        # Ingen selv-sammenligning fremstilles som en præcisionsmåling.
        check['token_recall'] = None
        check['length_ratio'] = None
        check['pdf_page'] = number
        check['warnings'].append('native_text_only_no_layout_ocr_or_figure_extraction')
        checks.append(check)
        markdown.extend([f'## PDF page {number}', '', f'[Original PDF page {number}]({url})', '', text or '[No text extracted: consult the original PDF page.]', ''])
        sections.append(f'<section class="page" id="page-{number}"><h2>PDF page {number}</h2><a href="{html.escape(url)}">Original PDF page {number}</a><pre>{html.escape(text or "No text extracted: consult the original PDF page.")}</pre></section>')
    md_name = safe_stem(source_path.stem) + '.md'
    (target / md_name).write_text('\n'.join(markdown), encoding='utf-8')
    (target / 'reader.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{html.escape(source["title"])}</title><style>{CSS}</style><main><a href="../index.html">Literature index</a><h1>{html.escape(source["title"])}</h1><p class="notice">{notice}</p>{"".join(sections)}</main></html>', encoding='utf-8')
    assert sha256(source_path) == source['sha256'], 'Source changed during conversion'
    artifacts = [md_name, 'reader.html']
    info = {'source': source, 'settings': native_settings, 'converted_at': datetime.now(timezone.utc).isoformat(),
            'directory': target.name, 'elapsed_seconds': round(time.monotonic() - started, 2),
            'page_count': len(reader.pages), 'page_images_rendered': False,
            'figures': [], 'formulas': [], 'tables': [], 'missing_figures': [],
            'page_checks': checks, 'quality_status': 'native_text_only_not_verified',
            'converter_warnings': [], 'tables_image_only': False, 'layout_reused_from': None,
            'warnings': sorted({w for check in checks for w in check['warnings']}),
            'artifacts': artifacts, 'artifact_sha256': {name: sha256(target / name) for name in artifacts}}
    metadata_path.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding='utf-8')
    return info


def convert_one(source, converter, out_root, settings, reuse_layout=None, quality_notes=None):
    from docling_core.types.doc import ImageRefMode, DoclingDocument
    from markdown_it import MarkdownIt
    from pypdf import PdfReader

    path = Path(source['path'])
    # Kort hashmappe undgår Windows' lange stier og deles af identiske PDF-kopier.
    target = out_root / source['sha256'][:16]
    article_notes = (quality_notes or {}).get(source['sha256'], {})
    metadata_path = target / 'conversion.json'
    if metadata_path.exists():
        existing = read_json(metadata_path)
        if existing['source']['sha256'] == source['sha256'] and existing['settings'] == settings and existing.get('quality_notes', {}) == article_notes:
            if existing.get('artifact_sha256') and all((target / name).exists() and sha256(target / name) == fingerprint for name, fingerprint in existing['artifact_sha256'].items()):
                return existing | {'cached': True, 'directory': target.name}
        raise RuntimeError(f'Existing derivative requires a new output directory, not overwrite: {target}')
    if target.exists():
        raise RuntimeError(f'Partial derivative exists; inspect it before retrying: {target}')
    started = time.monotonic()
    warning_log = ConversionWarnings()
    reused_from = None
    old_metadata = reuse_layout / source['sha256'][:16] / 'conversion.json' if reuse_layout else None
    if old_metadata and old_metadata.exists():
        old = read_json(old_metadata)
        assert old['source']['sha256'] == source['sha256']
        assert old['settings']['pipeline'] == 'standard'
        # Genbrug kun layout fra den samme faktiske ekstraktionsopsætning.
        assert all(old['settings'][key] == settings[key] for key in ('ocr', 'device', 'images_scale', 'versions'))
        assert old.get('artifact_sha256'), 'Cached layout has no integrity manifest'
        assert all(sha256(old_metadata.parent / name) == fingerprint for name, fingerprint in old['artifact_sha256'].items())
        document = DoclingDocument.load_from_json(old_metadata.parent / 'document.json')
        # På Windows kan et C:/-billede genindlæses som en ukendt URL-protokol.
        # Brug de hash-kontrollerede lokale PNG-filer eksplicit, aldrig netværks-URI'er.
        from PIL import Image
        from docling_core.types.doc import ImageRef
        for number, page in document.pages.items():
            with Image.open(old_metadata.parent / 'pages' / f'page-{number:04}.png') as page_image:
                page.image = ImageRef.from_pil(page_image.copy(), dpi=round(72 * settings['images_scale']))
        saved_figures = {figure['item_ref']: figure['path'] for figure in old['figures']}
        for picture in document.pictures:
            picture.image = None
            if picture.self_ref in saved_figures:
                with Image.open(old_metadata.parent / saved_figures[picture.self_ref]) as figure_image:
                    picture.image = ImageRef.from_pil(figure_image.copy(), dpi=round(72 * settings['images_scale']))
        warning_log.messages = old.get('converter_warnings', [])
        reused_from = str(old_metadata)
    else:
        logging.getLogger().addHandler(warning_log)
        try:
            result = converter.convert(path)
        finally:
            logging.getLogger().removeHandler(warning_log)
        status = result.status.value
        if status != 'success':
            raise RuntimeError(f'Docling conversion status {status}: {result.errors}')
        document = result.document
    warning_log.messages += article_notes.get('converter_warnings', [])
    table_loss_reported = article_notes.get('tables_image_only', False) or any('dropped' in message.lower() and ('table' in message.lower() or 'cell' in message.lower()) for message in warning_log.messages)
    reader = PdfReader(path)
    page_count = len(reader.pages)
    if set(document.pages) != set(range(1, page_count + 1)):
        raise RuntimeError('PDF/Docling page coverage differs')
    target.mkdir(parents=True)
    (target / 'pages').mkdir()
    (target / 'figures').mkdir()
    (target / 'formulas').mkdir()
    (target / 'tables').mkdir()
    # Uændret strukturelt udtræk; Markdown er en læsevenlig afledning af dette.
    document.save_as_json(target / 'document.json', image_mode=ImageRefMode.REFERENCED)
    figure_info = []
    missing_figures = []
    formula_info, table_info = [], []
    for index, picture in enumerate(document.pictures, 1):
        image = picture.get_image(document)
        if image is None:
            missing_figures.append({'item_ref': picture.self_ref, 'pages': sorted({p.page_no for p in picture.prov})})
            continue
        image_path = target / 'figures' / f'figure-{index:03}.png'
        image.save(image_path)
        figure_info.append({'item_ref': picture.self_ref, 'path': image_path.relative_to(target).as_posix(),
                            'pages': sorted({p.page_no for p in picture.prov}),
                            'caption': picture.caption_text(document)})
    # Formeludsnit bevarer symbolerne uden at lade en model gætte LaTeX-koden.
    for item, _ in document.iterate_items():
        if item.label.value != 'formula':
            continue
        image = original_crop(item, document)
        if image is not None:
            image_path = target / 'formulas' / f'formula-{len(formula_info) + 1:03}.png'
            image.save(image_path)
            formula_info.append({'item_ref': item.self_ref, 'path': image_path.relative_to(target).as_posix(),
                                 'pages': sorted({p.page_no for p in item.prov}), 'text_decoded': bool(item.text.strip())})
    for index, table in enumerate(document.tables, 1):
        image = original_crop(table, document)
        if image is not None:
            image_path = target / 'tables' / f'table-{index:03}.png'
            image.save(image_path)
            table_info.append({'item_ref': table.self_ref, 'path': image_path.relative_to(target).as_posix(),
                               'pages': sorted({p.page_no for p in table.prov})})
    markdown = [f"# {source['title']}", '',
                f"Source SHA-256: `{source['sha256']}`", '',
                f"[Original PDF]({relative_url(path, target)})", '',
                'Machine-extracted reading copy. Reading order, omissions and OCR errors remain possible. Check numeric tables, equations and graph interpretation against the linked original pages. No graph data have been inferred.', '',
                '[Independent PDF text-layer extraction](native-text.md) (may also contain reading-order and encoding errors).', '']
    native_markdown = [f"# Independent PDF text-layer extraction: {source['title']}", '',
                       'Uncorrected pypdf extraction, not a verified transcription. Use alongside the structured reading copy and original page images.', '']
    renderer = MarkdownIt('commonmark', {'html': False}).enable('table')
    html_pages, checks = [], []
    for number, page in sorted(document.pages.items()):
        page_path = target / 'pages' / f'page-{number:04}.png'
        page.image.pil_image.save(page_path)
        export_labels = None
        if table_loss_reported:
            from docling_core.types.doc import DocItemLabel
            export_labels = set(DocItemLabel) - {DocItemLabel.TABLE}
        page_markdown = document.export_to_markdown(page_no=number, image_mode=ImageRefMode.PLACEHOLDER, labels=export_labels)
        undecoded = [f for f in formula_info if number in f['pages'] and not f['text_decoded']]
        formula_marker = '<!-- formula-not-decoded -->'
        had_undecoded_formulas = formula_marker in page_markdown
        if page_markdown.count(formula_marker) == len(undecoded):
            for formula in undecoded:
                page_markdown = page_markdown.replace(formula_marker, f"![Original equation image; verify against PDF page {number}]({formula['path']})", 1)
        elif had_undecoded_formulas:
            page_markdown = page_markdown.replace(formula_marker, '[Equation not transcribed: consult the original page.]')
        # Figurer linkes eksplicit nedenfor; undgå tomme billedpladsholdere i læseteksten.
        page_markdown = unlink_bare_web_hosts(page_markdown.replace('<!-- image -->', '').strip())
        try:
            original_text = reader.pages[number - 1].extract_text() or ''
        except Exception:
            original_text = ''
        check = page_check(original_text, page_markdown)
        page_tables = [table for table in table_info if number in table['pages']]
        if page_tables:
            check['warnings'].append('table_cell_loss_reported_original_image_used' if table_loss_reported else 'table_extraction_unverified_check_original_image')
        if had_undecoded_formulas:
            check['warnings'].append('equations_preserved_as_images_not_machine_verified')
        if any(number in figure['pages'] for figure in missing_figures):
            check['warnings'].append('detected_figure_image_unavailable_see_original')
        check['pdf_page'] = number
        check['manual_notes'] = article_notes.get('pages', {}).get(str(number), [])
        checks.append(check)
        original_url = relative_url(path, target) + f'#page={number}'
        image_url = page_path.relative_to(target).as_posix()
        links = f'[PDF page {number}]({original_url}) · [Rendered original page]({image_url})'
        native_markdown.extend([f'## PDF page {number}', '', links, '', original_text, ''])
        section = [f'## PDF page {number}', '', links, '', page_markdown, '']
        if check['manual_notes']:
            section[4:4] = ['Manual extraction review: ' + ' '.join(check['manual_notes']), '']
        if check['warnings']:
            section[4:4] = ['Extraction checks: ' + ', '.join(check['warnings']) + '.', '']
        for figure in figure_info:
            if number in figure['pages']:
                section += [f"![Original figure, PDF page {number}]({figure['path']})", '', figure['caption'], '']
        for table in page_tables:
            if table_loss_reported:
                section += [f"![Original table; unreliable text reconstruction omitted]({table['path']})", '']
            else:
                section += [f"[Original table image for checking numeric cells]({table['path']})", '']
        markdown.extend(section)
        native_panel = f'<details><summary>Independent PDF text-layer extraction for this page</summary><pre>{html.escape(original_text or "No usable text layer. Inspect the original page image.")}</pre></details>'
        html_pages.append(f'<section class="page" id="page-{number}">{renderer.render(chr(10).join(section))}{native_panel}</section>')
    md_name = safe_stem(path.stem) + '.md'
    (target / md_name).write_text('\n'.join(markdown), encoding='utf-8')
    (target / 'native-text.md').write_text('\n'.join(native_markdown), encoding='utf-8')
    html_doc = f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{html.escape(source["title"])}</title><style>{CSS}</style><main><p><a href="../index.html">Literature index</a></p><h1>{html.escape(source["title"])}</h1><p class="notice">Machine-extracted reading derivative. Reading order, omissions and OCR errors remain possible. Original PDF pages remain authoritative. An independent text-layer extraction is available below each page. No graph values have been inferred.</p>{"".join(html_pages)}</main></html>'
    (target / 'reader.html').write_text(html_doc, encoding='utf-8')
    assert sha256(path) == source['sha256'], 'Source PDF changed during conversion'
    info = {'source': source, 'settings': settings, 'converted_at': datetime.now(timezone.utc).isoformat(),
            'directory': target.name, 'elapsed_seconds': round(time.monotonic() - started, 2),
            'page_count': page_count, 'figures': figure_info, 'formulas': formula_info, 'tables': table_info,
            'missing_figures': missing_figures, 'page_checks': checks,
            'quality_status': 'machine_extracted_not_fully_verified',
            'converter_warnings': warning_log.messages, 'tables_image_only': table_loss_reported,
            'quality_notes': article_notes,
            'layout_reused_from': reused_from,
            'warnings': sorted({w for check in checks for w in check['warnings']}),
            'artifacts': [p.relative_to(target).as_posix() for p in target.rglob('*') if p.is_file()]}
    info['artifact_sha256'] = {name: sha256(target / name) for name in info['artifacts']}
    metadata_path.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding='utf-8')
    return info


def write_index(out_root, records=None):
    records = records if records is not None else [read_json(p) for p in out_root.glob('*/conversion.json')]
    alternatives_path = out_root.parent / 'reading-alternatives.json'
    alternatives = read_json(alternatives_path) if alternatives_path.exists() else {}
    by_hash = {record['source']['sha256']: record for record in records}
    rows, compact_records = [], []
    for r in sorted(records, key=lambda r: r['source']['title'].lower()):
        folder = r['directory']
        md = next(name for name in r['artifacts'] if name.endswith('.md') and name != 'native-text.md')
        mode = 'PDF text layer only' if r['settings']['pipeline'] == 'native-text-large-document' else 'Text and original images'
        has_text = any(check['output_tokens'] > 0 for check in r['page_checks'])
        if not has_text:
            mode = 'No extracted text; consult original PDF or related reading copy'
        pdf_url = relative_url(Path(r['source']['path']), out_root)
        compact_records.append({
            'title': r['source']['title'], 'doi': r['source'].get('doi'),
            'sha256': r['source']['sha256'], 'identity_status': r['source']['identity_status'],
            'original_pdf': pdf_url, 'markdown': f'{folder}/{md}',
            'reader': f'{folder}/reader.html', 'metadata': f'{folder}/conversion.json',
            'page_count': r['page_count'], 'pipeline': r['settings']['pipeline'],
            'text_status': 'machine_extracted_unverified' if has_text else 'no_extracted_text',
            'figure_count': len(r['figures']), 'warning_type_count': len(r['warnings'])})
        alternative = alternatives.get(r['source']['sha256'])
        related_link = ''
        if alternative and alternative['alternate_sha256'] in by_hash:
            related = by_hash[alternative['alternate_sha256']]
            related_url = related['directory'] + '/reader.html'
            compact_records[-1]['related_reading_copy'] = alternative | {'reader': related_url}
            related_link = f' <a href="{quote(related_url)}">{html.escape(alternative["label"])}</a> (page mapping unverified).'
        rows.append(f'<li><a href="{quote(folder)}/reader.html">{html.escape(r["source"]["title"])}</a> — {r["page_count"]} pages; <a href="{quote(folder)}/{quote(md)}">Markdown</a>; <a href="{html.escape(pdf_url)}">Original PDF</a>; {mode}; {len(r["figures"])} figure images; {len(r["warnings"])} warning types.</li>')
        if related_link:
            rows[-1] = rows[-1].replace('</li>', related_link + '</li>')
    content = f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Local literature reading copies</title><style>{CSS}</style><main><h1>Local literature reading copies</h1><p>Searchable derivatives, not replacements for the original PDFs. Each page links to its source and a rendered image.</p><input id="filter" type="search" placeholder="Filter article titles" aria-label="Filter article titles"><ol>{"".join(rows)}</ol></main><script>document.getElementById("filter").addEventListener("input",function(){{for(const row of document.querySelectorAll("li"))row.hidden=!row.textContent.toLowerCase().includes(this.value.toLowerCase())}})</script></html>'
    (out_root / 'index.html').write_text(content, encoding='utf-8')
    # Det kompakte indeks er til opslag; tusindvis af hashes og sidechecks læses kun ved behov.
    (out_root / 'index.json').write_text(json.dumps(compact_records, ensure_ascii=False, indent=2), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--scope', choices=['pilot', 'verified-intake', 'all-pdfs'], default='pilot')
    parser.add_argument('--device', choices=['cuda', 'cpu'], default='cuda')
    parser.add_argument('--ocr-backend', choices=['onnxruntime', 'torch'], default='torch')
    parser.add_argument('--runtime', type=Path, default=DEFAULT_RUNTIME)
    parser.add_argument('--output', type=Path, default=ROOT / 'private-literature/derived/docling-torch-v4')
    parser.add_argument('--only', help='Exact input filename for a single-article test')
    parser.add_argument('--native-over-pages', type=int, default=80, help='Use labelled PDF text-layer extraction for longer documents; 0 disables this limit')
    parser.add_argument('--reuse-layout', type=Path, help='Private earlier output with verified artifact hashes; re-export without repeated inference')
    default_notes = ROOT / 'private-literature/derived/pilot-quality-notes.json'
    parser.add_argument('--quality-notes', type=Path, default=default_notes if default_notes.exists() else None,
                        help='Private, manually verified QA annotations keyed by source SHA-256; uses existing local pilot notes by default')
    parser.add_argument('--list', action='store_true', help='Inventory only; no model imports/downloads')
    args = parser.parse_args()
    if not args.output.resolve().is_relative_to((ROOT / 'private-literature').resolve()):
        parser.error('Reading derivatives must remain under private-literature/')
    if args.reuse_layout and not args.reuse_layout.resolve().is_relative_to((ROOT / 'private-literature').resolve()):
        parser.error('Reused layouts must be from the private literature collection')
    selected = sources(args.scope)
    if args.only:
        selected = [s for s in selected if Path(s['path']).name == args.only]
        if len(selected) != 1:
            parser.error('--only must match exactly one selected source')
    if args.list:
        print(json.dumps(selected, ensure_ascii=False, indent=2))
        return
    runtime_settings(args.runtime)
    args.output.mkdir(parents=True, exist_ok=True)
    settings = {'format_version': FORMAT_VERSION, 'pipeline': 'standard', 'ocr': 'rapidocr-' + args.ocr_backend,
                'device': args.device, 'images_scale': 2.0,
                'versions': {p: importlib.metadata.version(p) for p in ['docling', 'docling-core', 'torch', 'rapidocr', 'pypdf', 'fonttools']}}
    converter = make_converter(args.device, args.ocr_backend)
    failures = []
    quality_notes = read_json(args.quality_notes) if args.quality_notes else {}
    for index, source in enumerate(selected, 1):
        print(f'[{index}/{len(selected)}] {Path(source["path"]).name}', flush=True)
        try:
            from pypdf import PdfReader
            source_reader = PdfReader(source['path'])
            if args.native_over_pages > 0 and len(source_reader.pages) > args.native_over_pages:
                info = native_large_document(source, args.output, settings, source_reader)
            else:
                info = convert_one(source, converter, args.output, settings, args.reuse_layout, quality_notes)
            print(json.dumps({'pages': info['page_count'], 'seconds': info['elapsed_seconds'], 'warnings': info['warnings'], 'cached': info.get('cached', False)}), flush=True)
        except Exception as exc:
            failure = {'source': source, 'error': str(exc)}
            failures.append(failure)
            print(json.dumps(failure, ensure_ascii=False), flush=True)
        write_index(args.output)
    (args.output / 'last-run.json').write_text(json.dumps({'scope': args.scope, 'selected': len(selected), 'failures': failures}, ensure_ascii=False, indent=2), encoding='utf-8')
    if failures:
        sys.exit(1)


if __name__ == '__main__':
    main()
