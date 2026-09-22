"""Retrieve candidate regulatory sources and record technical access, not claim support.

Files are retained privately only when they contain a PDF or substantial HTML.
The reviewer must inspect identity and relevant provisions separately.
"""

from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
from urllib.request import urlopen
from urllib.error import URLError

ROOT = Path(__file__).resolve().parents[3]
ARTICLE_DIR = ROOT / "private-literature" / "articles"
SOURCES = [
    ("MDR consolidated 2026", "https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02017R0745-20260719", "EU 2026 - MDR consolidated 19 July.pdf"),
    ("MDR consolidated HTML", "https://eur-lex.europa.eu/eli/reg/2017/745/2026-07-19/eng", "EU 2026 - MDR consolidated 19 July.html"),
    ("GDPR", "https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng", "EU 2016 - General Data Protection Regulation.html"),
    ("US statute 360j", "https://uscode.house.gov/view.xhtml?req=%28title%3A21+section%3A360j+edition%3Aprelim%29", "US Congress 2026 - 21 USC 360j.html"),
    ("EndeavorRx regulatory decision", "https://www.accessdata.fda.gov/cdrh_docs/reviews/DEN200026.pdf", "FDA 2020 - EndeavorRx De Novo Decision Summary.pdf"),
    ("Largent lifecycle review", "https://link.springer.com/article/10.1186/s44247-024-00098-5", "Largent 2024 - RW - Ethical Regulatory Product Lifecycle.html"),
    ("Largent lifecycle PDF", "https://link.springer.com/content/pdf/10.1186/s44247-024-00098-5.pdf", "Largent 2024 - RW - Ethical Regulatory Product Lifecycle.pdf"),
]

if __name__ == "__main__":
    ARTICLE_DIR.mkdir(parents=True, exist_ok=True)
    records = []
    for label, url, filename in SOURCES:
        record = {"label": label, "requested_url": url, "attempt_date": datetime.now(timezone.utc).isoformat()}
        try:
            with urlopen(url, timeout=35) as response:
                data = response.read()
                record.update(status=response.status, final_url=response.url,
                              bytes=len(data), content_type=response.headers.get("content-type"))
            is_pdf = data.startswith(b"%PDF-")
            text = data.decode("utf-8", errors="replace") if not is_pdf else ""
            challenge = any(s in text.lower() for s in ["<title>client challenge", "<title>just a moment", "<title>access denied"])
            candidate = 200 <= record["status"] < 300 and not challenge and (is_pdf or (len(data) > 20000 and "<html" in text.lower()))
            record["candidate_retained"] = candidate
            record["semantic_verification"] = "pending reviewer inspection" if candidate else "no valid full-text candidate retained"
            if candidate:
                destination = ARTICLE_DIR / filename
                # Never overwrite a different pre-existing reading copy.
                if destination.exists() and destination.read_bytes() != data:
                    destination = destination.with_name(destination.stem + " - retrieved 2026-09-22" + destination.suffix)
                destination.write_bytes(data)
                record.update(local_path=destination.relative_to(ROOT).as_posix(), sha256=hashlib.sha256(data).hexdigest())
        except (URLError, TimeoutError) as error:
            record.update(error=str(error), candidate_retained=False)
        records.append(record)
        print(json.dumps(record, ensure_ascii=False), flush=True)
    (Path(__file__).parent / "acquisition.json").write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
