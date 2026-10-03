"""Ret kun bare www-værter, der fejlagtigt blev til lokale links i afledte læsekopier.

Originale PDF'er røres ikke. Hashes kontrolleres før rettelsen og opdateres bagefter.
"""
import argparse
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re

from convert import ROOT, read_json, sha256, unlink_bare_web_hosts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if not args.output.resolve().is_relative_to((ROOT / 'private-literature').resolve()):
        parser.error('Only private reading derivatives may be normalised')
    changed = []
    for metadata_path in args.output.glob('*/conversion.json'):
        info = read_json(metadata_path)
        replacements = {}
        for name in info['artifacts']:
            if not (name.endswith('.md') or name == 'reader.html'):
                continue
            path = (metadata_path.parent / name).resolve()
            if not path.is_relative_to(metadata_path.parent.resolve()):
                raise RuntimeError('Artifact path escapes its directory')
            before = path.read_text(encoding='utf-8')
            if name.endswith('.md'):
                after = unlink_bare_web_hosts(before)
            else:
                def plain(match):
                    url, label = match.groups()
                    return label if html.unescape(label) == html.unescape(url) else f'{label} ({url})'
                after = re.sub(r'<a href="(www\.[^"]+)">(.*?)</a>', plain, before, flags=re.IGNORECASE)
            if after != before:
                if sha256(path) != info['artifact_sha256'][name]:
                    raise RuntimeError(f'Artifact was already modified: {path}')
                replacements[name] = after
        if not replacements:
            continue
        if sha256(Path(info['source']['path'])) != info['source']['sha256']:
            raise RuntimeError('Original PDF changed; do not normalise this derivative')
        for name, after in replacements.items():
            path = metadata_path.parent / name
            path.write_text(after, encoding='utf-8')
            info['artifact_sha256'][name] = sha256(path)
        info.setdefault('formatting_normalizations', []).append({
            'action': 'bare_www_hosts_preserved_as_text_not_local_links',
            'date': datetime.now(timezone.utc).isoformat(), 'artifacts': list(replacements)})
        metadata_path.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding='utf-8')
        changed.append({'directory': info['directory'], 'artifacts': list(replacements)})
    print(json.dumps(changed, indent=2))


if __name__ == '__main__':
    main()
