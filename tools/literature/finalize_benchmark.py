"""Saml en afsluttet, privat transskriptionstest uden at ændre forsøgets output.

Originaler, baseline og cloudtransskriptioner er skrivebeskyttede input til dette
script. Kun benchmarkets metadata og læsevisning genereres igen. Scriptet laver
ingen modelkald og tildeler ingen kvalitetskarakterer; vurderingen læses fra den
eksplicitte, manuelt udfyldte evaluation.json.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
from urllib.parse import unquote

from markdown_it import MarkdownIt

try:
    from .convert import ROOT, read_json, sha256
except ImportError:
    from convert import ROOT, read_json, sha256


VALID_SCORES = {'pass', 'partial', 'fail', 'absent', 'image_only', 'source_ambiguous'}


def validate_scores(samples, checkpoints, evaluation):
    """Afvis manglende/ukendte sider og vurderinger før nogen filændring."""
    ids = {sample['sample_id'] for sample in samples}
    if len(ids) != 30 or len(samples) != 30:
        raise ValueError('Expected exactly 30 unique samples')
    if ids != set(checkpoints['pages']) or ids != set(evaluation['pages']):
        raise ValueError('Assessment, checkpoint and sample IDs differ')
    for sample_id in ids:
        if len(checkpoints['pages'][sample_id]) != 4:
            raise ValueError('Expected four predefined checkpoints per page')
        for method in ('local', 'cloud'):
            grades = evaluation['pages'][sample_id][method]
            if len(grades) != 4 or any(item not in VALID_SCORES for item in grades):
                raise ValueError(f'Invalid scores for {sample_id}/{method}')


def finish(folder: Path):
    folder = folder.resolve()
    if not folder.is_relative_to((ROOT / 'private-literature').resolve()):
        raise ValueError('Keep benchmark output in private-literature')
    manifest_path = folder / 'manifest.json'
    manifest = read_json(manifest_path)
    samples = manifest['samples']
    checkpoints = read_json(folder / 'checkpoints.json')
    evaluation = read_json(folder / 'evaluation.json')
    context = read_json(folder / 'run-context.json')
    validate_scores(samples, checkpoints, evaluation)
    sections, metrics = [], []
    totals = {group: {method: Counter() for method in ('local', 'cloud')}
              for group in ('all', 'standard', 'native_only')}
    originals_checked = set()
    output_paths = []
    for sample in samples:
        sample_id = sample['sample_id']
        if not re.fullmatch(r'S\d{2}', sample_id):
            raise ValueError('Invalid sample ID')
        # URL-kodning skal fjernes før opslag på Windows-filsystemet.
        for field, digest in (('original_pdf', 'source_sha256'),
                              ('original_page_image', 'page_image_sha256'),
                              ('baseline_page_markdown', 'baseline_page_sha256')):
            target = (folder / unquote(sample[field])).resolve()
            if sha256(target) != sample[digest]:
                raise ValueError(f'Changed input: {sample_id}/{field}')
            if field == 'original_pdf':
                originals_checked.add(str(target))
        full_baseline = folder / unquote(sample['baseline_full_markdown'])
        if not full_baseline.is_file():
            raise ValueError('Missing complete baseline')
        candidates = [folder / 'cloud' / f'{sample_id}.md',
                      folder / 'root/cloud' / f'{sample_id}.md']
        matches = [path for path in candidates if path.is_file()]
        if len(matches) != 1:
            raise ValueError(f'Expected one first-pass output: {sample_id}')
        cloud_path = matches[0]
        output_paths.append(cloud_path)
        cloud_text = cloud_path.read_text(encoding='utf-8')
        local_text = (folder / sample['baseline_page_markdown']).read_text(encoding='utf-8')
        cloud_url = cloud_path.relative_to(folder).as_posix()
        sample.update(cloud_status='first_pass_completed_unverified_candidate',
                      cloud_markdown=cloud_url, cloud_sha256=sha256(cloud_path),
                      quality_assessment='targeted_audit_completed_not_full_page_validation')
        item = {'sample_id': sample_id, 'utf8_bytes': cloud_path.stat().st_size,
                'unicode_characters': len(cloud_text),
                'whitespace_delimited_items': len(cloud_text.split())}
        metrics.append(item)
        group = 'standard' if sample['baseline_pipeline'] == 'standard' else 'native_only'
        grade = evaluation['pages'][sample_id]
        for method in ('local', 'cloud'):
            for aggregate in ('all', group):
                totals[aggregate][method].update(grade[method])
        esc = html.escape
        rows = ''.join(f'<tr><td>{i+1}. {esc(criterion)}</td>'
                       f'<td>{grade["local"][i]}</td><td>{grade["cloud"][i]}</td></tr>'
                       for i, criterion in enumerate(checkpoints['pages'][sample_id]))
        notes = ''.join(f'<li>{esc(note)}</li>' for note in grade['notes'])
        sections.append(
            f'<section id="{sample_id}"><h2>{sample_id} · {esc(sample["filename"])} · PDF {sample["pdf_page"]}</h2>'
            f'<p><a href="{sample["original_pdf"]}#page={sample["pdf_page"]}">Original PDF</a> · '
            f'<a href="{sample["original_page_image"]}">Original page image</a> · '
            f'<a href="{sample["baseline_full_markdown"]}">Complete local baseline</a> · '
            f'<a href="{cloud_url}">First-pass Luna Markdown</a></p>'
            '<div class="table-wrap"><table><thead><tr><th>Predefined check</th><th>Local</th><th>Luna</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><ul>{notes}</ul>'
            f'<details><summary>Compare raw Markdown</summary><div class="compare">'
            f'<div><h3>Local snapshot</h3><pre>{esc(local_text)}</pre></div>'
            f'<div><h3>Luna first pass</h3><pre>{esc(cloud_text)}</pre></div></div></details>'
            f'<details><summary>View original page</summary><a href="{sample["original_page_image"]}">'
            f'<img loading="lazy" src="{sample["original_page_image"]}" alt="{sample_id} original page"></a></details></section>')

    # Sammenhold summeringen med den oprindeligt nedskrevne vurdering.
    if totals != evaluation['counts']:
        raise ValueError('Recorded and recomputed score counts differ')
    total_metrics = {key: sum(item[key] for item in metrics)
                     for key in ('utf8_bytes', 'unicode_characters', 'whitespace_delimited_items')}
    results = {'completed_at': datetime.now(timezone.utc).isoformat(),
               'pages': 30, 'works': len(originals_checked), 'counts': totals,
               'output_metrics': total_metrics, 'per_page_output_metrics': metrics,
               'actual_model_tokens': None, 'separate_api_charge_usd': 0,
               'baseline_modes': {'standard': 27, 'native_only_no_OCR': 3},
               'validation': 'Original PDF, page-image and baseline-snapshot hashes checked; all30 cloud files present'}
    archive = folder / 'preparation-manifest.json'
    if not archive.exists():
        archive.write_bytes(manifest_path.read_bytes())
    # Fjern felter fra det tidligere API-forslag i den aktive status, men bevar
    # dem i preparation-manifest.json som historik. De var aldrig et API-run.
    for key in ('candidate_model', 'proposed_budget_usd', 'budget_approval',
                'pricing_checked_date', 'standard_usd_per_million_tokens',
                'pricing_source', 'cloud_requests_completed', 'article_count', 'api_cost_usd'):
        manifest.pop(key, None)
    manifest.update(status='completed_targeted_audit', model='gpt-6-luna',
                    reasoning_effort='medium', work_count=len(originals_checked),
                    execution_route=context['execution_route'], cloud_pages_completed=30,
                    api_calls_made=0, separate_api_charge_usd=0, actual_token_usage=None,
                    evaluation='evaluation.json', results='results.json')
    for name, obj in (('manifest.json', manifest), ('results.json', results)):
        (folder / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

    css = '''body{font:17px/1.6 system-ui;background:#edf1f1;color:#203444;margin:0}
main{max-width:1250px;margin:auto;padding:2rem}section,article{background:white;padding:1.5rem;margin:2rem 0;border-radius:12px}
h1{font-size:2rem}h2{font-size:1.2rem;overflow-wrap:anywhere}a{color:#00686c}nav{display:flex;flex-wrap:wrap;gap:.8rem}
table{border-collapse:collapse;width:100%;font-size:.88rem}td,th{border:1px solid #bbc9cd;padding:.4rem;text-align:left}
.table-wrap{overflow:auto}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.85rem}img{max-width:100%;height:auto}
.compare{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem}.compare>div{min-width:0}summary{cursor:pointer;padding:.5rem}
@media(max-width:800px){.compare{grid-template-columns:1fr}main{padding:1rem}}@media print{body{background:white}details{display:none}}'''
    def document(title, body):
        return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1">'
                f'<title>{html.escape(title)}</title><style>{css}</style></head><body><main>{body}</main></body></html>')
    navigation = '<nav>' + ''.join(f'<a href="#{sample["sample_id"]}">{sample["sample_id"]}</a>' for sample in samples) + '</nav>'
    (folder / 'index.html').write_text(document('30-page extraction comparison',
        '<h1>30-page extraction comparison</h1><p><a href="REPORT.html">Read findings and costs</a></p>'
        '<p>First-pass candidates, not verified replacements. Counts measure predefined checkpoints, not whole-page accuracy. '
        'S29 check2 has a documented unit correction; see the page note. Raw baseline links belong to the original baseline directory.</p>'
        + navigation + ''.join(sections)), encoding='utf-8')
    renderer = MarkdownIt('commonmark', {'html': False}).enable('table')
    report_html = renderer.render((folder / 'REPORT.md').read_text(encoding='utf-8'))
    (folder / 'REPORT.html').write_text(document('PDF conversion benchmark', '<article>'+report_html+'</article>'), encoding='utf-8')
    # Efterkontrol: hverken originaler eller transskriptioner må ændres under eksport.
    for sample, output in zip(samples, output_paths):
        if sha256(output) != sample['cloud_sha256']:
            raise ValueError('Cloud output changed during report generation')
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    result = finish(args.folder)
    print(json.dumps({key: result[key] for key in ('pages', 'works', 'counts', 'output_metrics', 'validation')}, indent=2))
