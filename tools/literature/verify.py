"""Uafhængig integritetskontrol af lokale PDF-konverteringsafledninger."""
from __future__ import annotations

import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from PIL import Image
from pypdf import PdfReader

try:
    from .convert import reader_pdf_paths
except ImportError:
    from convert import reader_pdf_paths


def sha256(path: Path) -> str:
    """Beregn SHA-256 uden at indlæse hele filen i hukommelsen."""
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


class LocalReferenceParser(HTMLParser):
    """Saml lokale href/src-referencer fra de to HTML-indeksniveauer."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.references: list[tuple[str, str]] = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in {'href', 'src'} and value is not None:
                self.references.append((key, value))


def contained_path(base: Path, relative_name: str) -> Path | None:
    """Afvis manifeststier, der forsøger at gå uden for artikelmappen."""
    candidate = (base / relative_name).resolve()
    try:
        candidate.relative_to(base.resolve())
    except ValueError:
        return None
    return candidate


def add_error(report, code, message, **details):
    report['errors'].append({'code': code, 'message': message, **details})


def add_warning(report, code, message, **details):
    report['warnings'].append({'code': code, 'message': message, **details})


def check_html_links(html_path: Path, root: Path, report):
    """Kontrollér lokale href/src-links; fjern ikke fragmenter fra målstien."""
    try:
        parser = LocalReferenceParser()
        parser.feed(html_path.read_text(encoding='utf-8-sig'))
    except Exception as exc:
        add_error(report, 'html_unreadable', f'HTML kan ikke læses: {html_path}', error=str(exc))
        return

    for attribute, raw_url in parser.references:
        split = urlsplit(raw_url)
        if split.scheme or split.netloc:
            report['totals']['remote_links'] += 1
            continue
        # Et rent fragment peger på et element i samme HTML-dokument.
        if not split.path:
            continue
        report['totals']['local_links_checked'] += 1
        decoded_path = unquote(split.path)
        target = (html_path.parent / decoded_path).resolve()
        if not target.exists():
            add_error(report, 'local_link_missing', f'Lokal HTML-reference mangler: {raw_url}',
                      html=str(html_path.relative_to(root)), attribute=attribute,
                      resolved_path=str(target))


def verify(output_directory: Path) -> dict:
    """Kontrollér manifest, inputkopier og de lokale afledte filer."""
    root = output_directory.resolve()
    report = {
        'output_directory': str(root),
        'totals': {
            'conversions': 0, 'artifacts_listed': 0, 'artifacts_verified': 0,
            'source_aliases_present': 0, 'source_aliases_missing': 0,
            'source_aliases_verified': 0, 'png_files_verified': 0,
            'json_files_parsed': 0, 'local_links_checked': 0, 'remote_links': 0,
        },
        'errors': [], 'warnings': [],
    }

    if not root.is_dir():
        add_error(report, 'output_directory_missing', 'Output-mappen findes ikke.', path=str(root))
        return report

    # Parse alle JSON-filer, også det samlede indeks og seneste kørselsstatus.
    for json_path in sorted(root.rglob('*.json')):
        try:
            json.loads(json_path.read_text(encoding='utf-8-sig'))
            report['totals']['json_files_parsed'] += 1
        except Exception as exc:
            add_error(report, 'json_invalid', f'JSON kan ikke parses: {json_path}', error=str(exc))

    index_html = root / 'index.html'
    if index_html.is_file():
        check_html_links(index_html, root, report)
    else:
        add_error(report, 'index_html_missing', 'Hovedindeksets index.html mangler.')

    manifests = sorted(root.glob('*/conversion.json'))
    report['totals']['conversions'] = len(manifests)
    if not manifests:
        add_error(report, 'no_conversion_manifests', 'Ingen conversion.json-manifester blev fundet.')

    for manifest_path in manifests:
        article_dir = manifest_path.parent.resolve()
        try:
            info = json.loads(manifest_path.read_text(encoding='utf-8-sig'))
        except Exception:
            # JSON-fejlen er allerede registreret i den fælles JSON-gennemgang.
            continue
        context = {'directory': article_dir.name}
        source = info.get('source') or {}
        expected_source_hash = source.get('sha256')
        if source.get('identity_status') != 'intake_identity_checked':
            add_warning(report, 'source_identity_unverified',
                        'Bibliografisk identitet er ikke verificeret af intake-registret.', **context)
        if not isinstance(expected_source_hash, str) or not re.fullmatch(r'[0-9a-fA-F]{64}', expected_source_hash):
            add_error(report, 'source_hash_missing', 'Kildens SHA-256 mangler eller er ugyldig.', **context)

        # Kontrollér hver kendt kopi, men tillad at en historisk aliassti mangler.
        source_aliases = source.get('aliases') or []
        if not isinstance(source_aliases, list):
            source_aliases = [source_aliases]
        aliases = list(dict.fromkeys([*source_aliases, source['path']] if source.get('path') else source_aliases))
        reader_path = article_dir / 'reader.html'
        if reader_path.is_file():
            try:
                aliases = list(dict.fromkeys([*aliases, *map(str, reader_pdf_paths(reader_path))]))
            except (OSError, ValueError) as exc:
                add_error(report, 'reader_unreadable', 'Cannot resolve the reader original-PDF links.',
                          error=str(exc), **context)
        available_sources = []
        for alias in aliases:
            if not alias:
                continue
            source_path = Path(alias)
            if not source_path.is_file():
                report['totals']['source_aliases_missing'] += 1
                add_warning(report, 'source_alias_missing', 'En registreret PDF-alias findes ikke lokalt.',
                            alias=str(alias), **context)
                continue
            report['totals']['source_aliases_present'] += 1
            actual_hash = sha256(source_path)
            if expected_source_hash and actual_hash.lower() != expected_source_hash.lower():
                add_error(report, 'source_hash_mismatch', 'PDF-aliasens SHA-256 afviger fra konverteringsmanifestet.',
                          alias=str(source_path), expected=expected_source_hash, actual=actual_hash, **context)
            else:
                report['totals']['source_aliases_verified'] += 1
                available_sources.append(source_path)

        if not available_sources:
            add_warning(report, 'source_pdf_unavailable',
                        'Ingen verificeret PDF-alias er tilgængelig; sidetal kan ikke sammenholdes.', **context)
        else:
            try:
                actual_pages = len(PdfReader(str(available_sources[0])).pages)
                if actual_pages != info.get('page_count'):
                    add_error(report, 'page_count_mismatch', 'Manifestets sidetal afviger fra PDF-filen.',
                              expected=actual_pages, actual=info.get('page_count'), **context)
            except Exception as exc:
                add_error(report, 'pdf_unreadable', 'PDF-filen kan ikke læses af pypdf.',
                          path=str(available_sources[0]), error=str(exc), **context)

        # OCR- og udtræksadvarsler er faglige kontrolpunkter, ikke filintegritetsfejl.
        page_warning_pages: dict[str, list[int]] = {}
        for page_check in info.get('page_checks', []):
            page_number = page_check.get('pdf_page')
            for warning_code in page_check.get('warnings', []):
                page_warning_pages.setdefault(str(warning_code), []).append(page_number)
        for warning_code, pages in sorted(page_warning_pages.items()):
            add_warning(report, 'extraction_' + warning_code,
                        'Conversion manifest contains an OCR/extraction warning.',
                        pdf_pages=pages, **context)
        for warning_text in info.get('converter_warnings', []):
            add_warning(report, 'converter_warning', str(warning_text), **context)

        # Sørg for at listen over artefakter og hash-manifestet beskriver samme filer.
        artifacts = info.get('artifacts')
        artifact_hashes = info.get('artifact_sha256')
        if not isinstance(artifacts, list) or not isinstance(artifact_hashes, dict):
            add_error(report, 'artifact_manifest_missing', 'Artefaktlisten eller dens SHA-256-manifest mangler.', **context)
            artifacts, artifact_hashes = [], {}
        listed = set(artifacts)
        hashed = set(artifact_hashes)
        report['totals']['artifacts_listed'] += len(artifacts)
        for name in sorted(listed - hashed):
            add_error(report, 'artifact_hash_missing', 'Artefakt mangler SHA-256 i manifestet.', artifact=name, **context)
        for name in sorted(hashed - listed):
            add_error(report, 'artifact_not_listed', 'SHA-256-manifestet indeholder et ikke-listet artefakt.', artifact=name, **context)
        for name in artifacts:
            if not isinstance(name, str):
                add_error(report, 'artifact_path_invalid', 'Artefaktsti skal være tekst.', artifact=repr(name), **context)
                continue
            artifact_path = contained_path(article_dir, name)
            if artifact_path is None:
                add_error(report, 'artifact_path_escape', 'Artefaktsti peger uden for artikelmappen.', artifact=name, **context)
                continue
            if not artifact_path.is_file():
                add_error(report, 'artifact_missing', 'Manifestført artefakt mangler på disk.', artifact=name, **context)
                continue
            if name in artifact_hashes:
                try:
                    actual_hash = sha256(artifact_path)
                    if actual_hash != artifact_hashes[name]:
                        add_error(report, 'artifact_hash_mismatch', 'Artefaktets SHA-256 afviger fra manifestet.',
                                  artifact=name, expected=artifact_hashes[name], actual=actual_hash, **context)
                    else:
                        report['totals']['artifacts_verified'] += 1
                except Exception as exc:
                    add_error(report, 'artifact_unreadable', 'Artefakt kan ikke hashes.',
                              artifact=name, error=str(exc), **context)

        # Sidetælling og PNG-integritet kontrolleres uafhængigt af JSON-listen.
        expected_pages = info.get('page_count')
        page_pngs = sorted((article_dir / 'pages').glob('page-*.png'))
        native_only = info.get('settings', {}).get('pipeline') == 'native-text-large-document' and info.get('page_images_rendered') is False
        if native_only:
            add_warning(report, 'native_text_only', 'Langt dokument: figurer og scanninger skal læses i original-PDF; ingen sidebilleder forventes.', **context)
        if not native_only and len(page_pngs) != expected_pages:
            add_error(report, 'page_png_count_mismatch', 'Antallet af sidebilleder afviger fra manifestets sidetal.',
                      expected=expected_pages, actual=len(page_pngs), **context)
        for png_path in sorted(article_dir.rglob('*.png')):
            try:
                with Image.open(png_path) as image:
                    image.verify()
                report['totals']['png_files_verified'] += 1
            except Exception as exc:
                add_error(report, 'png_invalid', 'PNG-filen kan ikke valideres.',
                          path=str(png_path.relative_to(article_dir)), error=str(exc), **context)

        # native-text.md er et hjælpelag; hovedfilen er konverteringens øvrige Markdown.
        markdown_files = [name for name in artifacts
                          if isinstance(name, str) and name.lower().endswith('.md')
                          and Path(name).name.lower() != 'native-text.md']
        if not markdown_files:
            add_error(report, 'main_markdown_missing', 'Hoved-Markdown mangler.', **context)
        else:
            markdown_path = contained_path(article_dir, markdown_files[0])
            try:
                markdown = markdown_path.read_text(encoding='utf-8-sig')
                seen = [int(number) for number in re.findall(r'^## PDF page (\d+)\s*$', markdown, re.MULTILINE)]
                wanted = list(range(1, expected_pages + 1)) if isinstance(expected_pages, int) else []
                if seen != wanted:
                    add_error(report, 'markdown_page_coverage_mismatch',
                              'Hoved-Markdowns PDF page-overskrifter dækker ikke sidetallene præcist én gang.',
                              artifact=markdown_files[0], expected_pages=wanted, actual_pages=seen, **context)
            except Exception as exc:
                add_error(report, 'markdown_unreadable', 'Hoved-Markdown kan ikke læses.',
                          artifact=markdown_files[0], error=str(exc), **context)

        reader_html = article_dir / 'reader.html'
        if reader_html.is_file():
            check_html_links(reader_html, root, report)
        else:
            add_error(report, 'reader_html_missing', 'Artikelvisningens reader.html mangler.', **context)

    return report


def main() -> int:
    parser = argparse.ArgumentParser(description='Kontrollér integriteten af lokale PDF-konverteringsafledninger.')
    parser.add_argument('output_directory', type=Path, help='Outputmappe med index.html og artikelmapper')
    args = parser.parse_args()
    report = verify(args.output_directory)
    report['ok'] = not report['errors']
    # ASCII-escaped JSON undgår forkerte tegn i Windows-terminaler med ældre tegntabeller.
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0 if report['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
