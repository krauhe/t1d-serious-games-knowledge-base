"""Opdatér kun manglende læsekopier; kald før arkivbrug og efter artikelarkivering.

Ingen baggrundstjeneste, cloud-kald eller automatisk videnskabelig godkendelse.
Eksisterende originaler og afledninger bevares. --check er helt læsende.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager, nullcontext
from datetime import datetime, timezone
import importlib.metadata
import json
import os
from pathlib import Path
import socket
import sys

try:
    from . import convert
except ImportError:
    import convert


def inspect_derivative(source, output):
    """Kontrollér opslagsteksterne, ikke samtlige figurpixels på hver arkivåbning."""
    target = output / source['sha256'][:16]
    manifest = target / 'conversion.json'
    if not target.exists():
        return 'pending', None, None
    try:
        info = convert.read_json(manifest)
        if info['source']['sha256'] != source['sha256']:
            raise ValueError('Source hash mismatch or directory-name collision')
        if info['directory'] != target.name:
            raise ValueError('Manifest directory mismatch')
        artifacts, hashes = info['artifacts'], info['artifact_sha256']
        main_md = [name for name in artifacts if name.endswith('.md') and name != 'native-text.md']
        if not main_md or 'reader.html' not in artifacts or not info.get('page_count'):
            raise ValueError('Incomplete reading derivative')
        # Stier i metadata må ikke få kontrollen til at læse uden for afledningen.
        for name in artifacts:
            item = (target / name).resolve()
            if not item.is_relative_to(target.resolve()) or not item.is_file():
                raise ValueError('Missing or unsafe artifact: ' + name)
        for name in [*main_md, 'reader.html', *(['native-text.md'] if 'native-text.md' in artifacts else [])]:
            if name not in hashes or convert.sha256(target / name) != hashes[name]:
                raise ValueError('Reading artifact changed: ' + name)
        # Et ændret originalfilnavn må ikke efterlade læseren med et forkert PDF-link.
        original = Path(info['source']['path'])
        if original.is_file() and convert.sha256(original) != source['sha256']:
            raise ValueError('Original PDF link is missing or points to changed bytes')
        # Relative reader links survive a moved checkout. Accept relocation only
        # after every local PDF link resolves to exactly the recorded bytes.
        linked_originals = convert.reader_pdf_paths(target / 'reader.html')
        if not linked_originals or any(not p.is_file() or convert.sha256(p) != source['sha256']
                                       for p in linked_originals):
            raise ValueError('Original PDF link is missing or points to changed bytes')
        current_source = Path(source['path'])
        if not current_source.is_file() or convert.sha256(current_source) != source['sha256']:
            raise ValueError('Scanned original changed after inventory')
        # Indekset skal afspejle nutidige identitetsregistre uden at omskrive
        # den historiske konverteringsmanifest eller dens læsetekst.
        info = dict(info)
        info['source'] = info['source'] | {key: source[key] for key in
            ('title', 'doi', 'identity_status', 'aliases')}
        info['source']['path'] = str(linked_originals[0])
        return 'cached', info, None
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return 'blocked', None, str(exc)


def scan(sources, output):
    rows, ready = [], []
    for source in sources:
        status, info, reason = inspect_derivative(source, output)
        rows.append({'source': source, 'status': status, 'reason': reason})
        if info:
            ready.append(info)
    return rows, ready


@contextmanager
def refresh_lock(output):
    """Kun denne proces må fjerne sin egen lås; en efterladt lås kræver inspektion."""
    output.mkdir(parents=True, exist_ok=True)
    lock = output / '.refresh.lock'
    try:
        handle = lock.open('x', encoding='utf-8')
    except FileExistsError as exc:
        raise RuntimeError(f'Another refresh may be running. Inspect, do not blindly remove: {lock}') from exc
    try:
        with handle:
            json.dump({'pid': os.getpid(), 'started_at': datetime.now(timezone.utc).isoformat()}, handle)
        yield
    finally:
        lock.unlink()


@contextmanager
def local_extraction_only():
    """Stop bibliotekernes Python-netværksfallback; dette er ikke en OS-sandbox."""
    def deny_network(*args, **kwargs):
        raise OSError('Archive refresh is offline; missing model weights require separate setup')
    targets = [(socket, 'getaddrinfo'), (socket, 'create_connection'),
               (socket.socket, 'connect'), (socket.socket, 'connect_ex'), (socket.socket, 'sendto')]
    saved = [(owner, name, getattr(owner, name)) for owner, name in targets]
    try:
        for owner, name, _ in saved:
            setattr(owner, name, deny_network)
        yield
    finally:
        for owner, name, original in saved:
            setattr(owner, name, original)


def extract_new(source, output, state):
    """Genbrug den kendte lokale konvertering, og indlæs GPU-modeller kun ved behov."""
    from pypdf import PdfReader
    path = Path(source['path'])
    with path.open('rb') as handle:
        if not handle.read(1024).lstrip().startswith(b'%PDF-'):
            raise ValueError('Not a PDF; possible error page or incomplete download')
    before = path.stat()
    if convert.sha256(path) != source['sha256']:
        raise ValueError('Source changed since inventory; wait for download/Dropbox completion')
    reader = PdfReader(str(path))
    if reader.is_encrypted or not reader.pages:
        raise ValueError('Encrypted or empty PDF; inspect manually')
    if 'settings' not in state:
        convert.runtime_settings(state['runtime'])
        # Opdateringskommandoen må ikke starte netværksdownloads af modeller.
        os.environ['HF_HUB_OFFLINE'] = '1'
        state['settings'] = {'format_version': convert.FORMAT_VERSION, 'pipeline': 'standard',
            'ocr': 'rapidocr-torch', 'device': 'cuda', 'images_scale': 2.0,
            'versions': {p: importlib.metadata.version(p) for p in ['docling', 'docling-core', 'torch', 'rapidocr', 'pypdf', 'fonttools']}}
    with local_extraction_only():
        if len(reader.pages) > 80:
            info = convert.native_large_document(source, output, state['settings'], reader)
        else:
            if 'converter' not in state:
                state['converter'] = convert.make_converter('cuda', 'torch')
            info = convert.convert_one(source, state['converter'], output, state['settings'], quality_notes=state['quality_notes'])
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns) or convert.sha256(path) != source['sha256']:
        raise ValueError('Original changed during extraction; candidate requires inspection')
    return info


def refresh(sources, output, *, ensure=False, index_only=False, limit=10, runtime=None, quality_notes=None,
            extractor=extract_new, inventory_problems=None):
    """Afgrænset batch. Fejl på én artikel må ikke overskrive eller blokere andre."""
    if limit < 1:
        raise ValueError('limit must be positive')
    if ensure and index_only:
        raise ValueError('ensure and index_only are mutually exclusive')
    converted = []
    write = ensure or index_only
    with refresh_lock(output) if write else nullcontext():
        rows, ready = scan(sources, output)
        if ensure:
            state = {'runtime': runtime or convert.DEFAULT_RUNTIME, 'quality_notes': quality_notes or {}}
            attempts = 0
            for row in rows:
                if row['status'] != 'pending' or attempts >= limit:
                    continue
                attempts += 1
                source = row['source']
                print('Converting: ' + Path(source['path']).name, file=sys.stderr, flush=True)
                try:
                    extractor(source, output, state)
                    status, info, reason = inspect_derivative(source, output)
                    if status != 'cached':
                        raise ValueError(reason or 'Converter did not create a complete derivative')
                    row['status'] = 'converted'
                    ready.append(info)
                    converted.append(source['sha256'])
                except Exception as exc:
                    row['status'], row['reason'] = 'blocked', str(exc)
        if write:
            # Index-only never loads extraction dependencies or creates article directories.
            convert.write_index(output, ready)
        counts = {status: sum(row['status'] == status for row in rows) for status in ['cached', 'converted', 'pending', 'blocked']}
        report = {'checked_at': datetime.now(timezone.utc).isoformat(), 'mode': 'ensure' if ensure else ('index-only' if index_only else 'check'),
            'counts': counts, 'converted_hashes': converted,
            'inventory_problems': inventory_problems or [], 'index': str(output / 'index.json'),
            'verification_scope': 'Source hashes, artifact existence and reading-text hashes; not full image integrity or scientific appraisal.',
            'needs_attention': [row for row in rows if row['status'] in {'pending', 'blocked'}]}
        if write:
            # Den private rapport indeholder kildestier; den hører aldrig til på websitet.
            (output / 'refresh-status.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--check', action='store_true', help='Read-only inventory (default)')
    modes.add_argument('--index-only', action='store_true', help='Refresh only index/status files; never convert articles')
    modes.add_argument('--ensure', action='store_true', help='Create missing derivatives, then refresh the private index')
    parser.add_argument('--limit', type=int, default=10, help='Maximum new PDFs per run; pending remainder is reported')
    parser.add_argument('--runtime', type=Path, default=convert.DEFAULT_RUNTIME)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error('--limit must be positive')
    problems = []
    sources = convert.sources('all-pdfs', problems)
    notes = convert.ROOT / 'private-literature/derived/pilot-quality-notes.json'
    output = convert.ROOT / 'private-literature/derived/docling-torch-v4'
    try:
        report = refresh(sources, output, ensure=args.ensure, index_only=args.index_only, limit=args.limit, runtime=args.runtime,
                         quality_notes=convert.read_json(notes) if notes.exists() else {}, inventory_problems=problems)
    except (OSError, ValueError, RuntimeError) as exc:
        print(json.dumps({'status': 'blocked', 'error': str(exc)}))
        return 2
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 2 if report['counts']['blocked'] or problems else (1 if report['counts']['pending'] else 0)


if __name__ == '__main__':
    sys.exit(main())
