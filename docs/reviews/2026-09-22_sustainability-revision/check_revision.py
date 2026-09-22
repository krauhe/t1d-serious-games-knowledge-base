"""Read-only checks of this bounded revision; print JSON for the retained audit."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AUDIT = Path(__file__).resolve().parent
files = sorted((ROOT / "knowledge/sustainability").glob("*.qmd"))
records = json.loads((AUDIT / "local-access.json").read_text(encoding="utf-8"))
verified_urls = {record["requested_url"] for record in records
                 if record["status"] == 200 and record["technical_identity_candidate"]
                 and not record["challenge"]}
links, missing, unchecked = [], [], []
for path in files:
    text = path.read_text(encoding="utf-8")
    for number, line in enumerate(text.splitlines(), 1):
        for target in re.findall(r"\]\(([^)]+)\)", line):
            if target.startswith("https://"):
                if target not in verified_urls:
                    unchecked.append({"path": str(path.relative_to(ROOT)), "line": number, "url": target})
                continue
            base, _, anchor = target.partition("#")
            resolved = (path.parent / base).resolve() if base else path
            item = {"path": str(path.relative_to(ROOT)), "line": number, "target": target,
                    "exists": resolved.is_file(), "anchor": anchor or None}
            links.append(item)
            if not resolved.is_file():
                missing.append(item)
for artifact in AUDIT.glob("*.json"):
    json.loads(artifact.read_text(encoding="utf-8-sig"))
print(json.dumps({"date": "2026-09-22", "chapters": [str(p.relative_to(ROOT)) for p in files],
                  "json_parse": "pass", "verified_external_urls": len(verified_urls),
                  "unchecked_external_links": unchecked, "missing_internal_files": missing,
                  "internal_links": links,
                  "limitations": "Internal file existence only; final anchor/rendered-site verification and build belong to root integration. URL identity/HTTP results are the actual recorded retrievals, not rerun by this script."}, indent=2))
