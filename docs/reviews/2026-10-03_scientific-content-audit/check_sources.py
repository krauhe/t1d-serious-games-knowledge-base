"""Afgrænset lokal kildekontrol til audit; ændrer ikke kapitler eller originalsæt.

Henter kun offentlige myndighedskilder. Svar gemmes som kandidater i den
ignorerede arbejdsmappe. HTTP-status er ikke en faglig identitetskontrol.
"""
import concurrent.futures
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from pypdf import PdfReader
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "private-literature/2026-10-03-kb-audit"
URLS = {
    "MDR-consolidated": "https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02017R0745-20260719",
    "MDR-consolidated-html": "https://eur-lex.europa.eu/eli/reg/2017/745/2026-07-19/eng",
    "FDA-CDS": "https://www.fda.gov/media/109618/download",
    "FDA-software": "https://www.fda.gov/media/80958/download",
    "MDCG-qualification": "https://health.ec.europa.eu/document/download/b45335c5-1679-4c71-a91c-fc7a4d37f12b_en?filename=md_mdcg_2019_11_guidance_qualification_classification_software_en.pdf",
    "MDCG-evaluation": "https://health.ec.europa.eu/system/files/2020-09/md_mdcg_2020_1_guidance_clinic_eva_md_software_en_0.pdf",
    "FDA-EndeavorRx": "https://www.accessdata.fda.gov/cdrh_docs/reviews/DEN200026.pdf",
    "FDA-QMSR": "https://www.fda.gov/medical-devices/device-advice-comprehensive-regulatory-assistance/overview-device-regulation",
    "FDA-DeNovo": "https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/de-novo-classification-request",
}

def inspect(item):
    key, url = item
    row = {"id": key, "url": url, "checked_at": datetime.now(timezone.utc).isoformat()}
    try:
        with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0 scientific-source-verification"}), timeout=25) as response:
            body = response.read()
            row.update(status=response.status, final_url=response.url, bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
        if body.startswith(b"%PDF"):
            reader = PdfReader(io.BytesIO(body))
            row.update(format="pdf", pages=len(reader.pages), identity_excerpt=" ".join((reader.pages[0].extract_text() or "").split())[:1800])
            extension = ".pdf"
        else:
            soup = BeautifulSoup(body, "html.parser")
            row.update(format="html", title=soup.title.get_text(" ", strip=True) if soup.title else None)
            for element in soup(["script", "style", "nav"]):
                element.decompose()
            row["identity_excerpt"] = soup.get_text(" ", strip=True)[:2200]
            extension = ".html"
        if body:
            candidate = OUT / (key + extension)
            if not candidate.exists():
                candidate.write_bytes(body)
            row["candidate_path"] = candidate.relative_to(ROOT).as_posix()
        row["semantic_status"] = "pending manual inspection; status alone is insufficient"
    except Exception as error:
        row["error"] = str(error)
        if isinstance(error, HTTPError):
            row["status"] = error.code
    return row

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(inspect, URLS.items()))
    (OUT / "raw-access.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    target = Path(__file__).with_name("local-regulatory-access.json")
    public_rows = [{k: v for k, v in row.items() if k != "identity_excerpt"} for row in rows]
    target.write_text(json.dumps(public_rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(rows, ensure_ascii=False, indent=2))
