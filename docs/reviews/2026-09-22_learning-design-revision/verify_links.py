"""Locally retrieve chapter URLs; keep technical results distinct from source appraisal."""
import concurrent.futures
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request
from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent

def retrieve(url):
    row = {"requested_url": url, "attempted_at": datetime.now(timezone.utc).isoformat()}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 scientific-source-verification"})
        with urllib.request.urlopen(req, timeout=25) as response:
            body = response.read()
            row.update(status=response.status, final_url=response.url, bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
        if body.startswith(b"%PDF-"):
            pdf = PdfReader(io.BytesIO(body))
            content = " ".join(page.extract_text() for page in pdf.pages[:2])
            row.update(format="pdf", page_count=len(pdf.pages))
        else:
            content = body.decode("utf-8", errors="replace")
            content = re.sub(r"<(script|style)[\s\S]*?</\1>", "", content)
            content = re.sub(r"<[^>]+>", " ", content)
            row.update(format="xml" if b"<article" in body[:1000] else "html-or-text")
        row["identity_excerpt"] = re.sub(r"\s+", " ", content)[:2200]
        row["automated_challenge_flag"] = any(term in content.lower()[:10000] for term in ("checking your browser", "verify you are human", "just a moment", "enable javascript and cookies"))
    except Exception as exc:
        row["error"] = str(exc)
    return row

paths = list((ROOT / "knowledge/design").glob("*.qmd")) + [ROOT / "knowledge/human-factors/onboarding-and-accessibility.qmd"]
urls = sorted({url.rstrip(")") for path in paths for url in re.findall(r"\]\((https?://[^\s]+)\)", path.read_text(encoding="utf-8"))} | {
    "https://games.jmir.org/2022/1/e33955/",
    "https://games.jmir.org/2024/1/e49478/",
    "https://www.upgrade.chemnet.edu.au/sites/default/files/files/Blooms_taxonomy_2002_Krathwohl.pdf",
    "https://pure.rug.nl/ws/portalfiles/portal/81069469/Meta_analysis_of_inquiry_based_learning_Effects_of_guidance.pdf",
    "https://vbn.aau.dk/files/466499190/PDF_1_.pdf",
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11109855/fullTextXML",
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8482308/fullTextXML",
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10107478/fullTextXML",
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10483731/fullTextXML",
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4505990/fullTextXML",
    "https://selfdeterminationtheory.org/wp-content/uploads/2020/05/2020_NtoumanisEtAl_MetaAnalysisHealth.pdf",
    "https://scheibehenne.de/ScheibehenneGreifenederTodd2010.pdf",
    "https://chernev.com/wp-content/uploads/2017/02/ChoiceOverload_JCP_2015.pdf",
})
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    rows = list(pool.map(retrieve, urls))
(OUT / "local-link-verification.json").write_text(json.dumps({"scope": "All exact external citation URLs in the five owned chapters; technical retrieval is not claim verification", "results": rows}, ensure_ascii=False, indent=2), encoding="utf-8")
for row in rows:
    print(json.dumps({key: value for key, value in row.items() if key not in ("identity_excerpt", "sha256")}, ensure_ascii=False))
