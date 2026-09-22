"""Targeted local source retrieval and identity evidence for the sustainability revision.

This records technical access and extracts text; a human/agent must still inspect the
article and determine whether a claim is supported. No build or shared register is changed.
"""
import argparse
import hashlib
import json
import io
import re
import html
from pathlib import Path
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent

SOURCES = [
    ("pappa2023", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10658692/fullTextXML", "Pappa 2023 - DIA-KARLOTTA Clinical Workflow.xml", ["DIA-KARLOTTA", "Pappa"]),
    ("novak2024", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11109855/fullTextXML", "Novak 2024 - MyDiabetic Participatory Development.xml", ["MyDiabetic", "Novak"]),
    ("stenov2021", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8363400/fullTextXML", "Stenov 2021 - Analogue Diabetes Game Realist Evaluation.xml", ["Testing an analogue game", "Stenov"]),
    ("braithwaite2020", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7265014/fullTextXML", None, ["Built to last", "Braithwaite"]),
    ("zurynski2023", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10641997/fullTextXML", None, ["Built to last", "Zurynski"]),
    ("kabore2022", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9742266/fullTextXML", None, ["Barriers and facilitators", "1014375"]),
    ("taschuk2017", "https://doi.org/10.1371/journal.pcbi.1005412", None, ["Ten simple rules", "Taschuk"]),
    ("fair4rs2022", "https://doi.org/10.15497/RDA00068", None, ["FAIR", "Research Software"]),
    ("druskat2021", "https://arxiv.org/abs/2103.06681", None, ["Research Software Sustainability", "Druskat"]),
    ("borg2026", "https://doi.org/10.1007/s10664-026-10889-1", None, ["Echoes of AI", "Borg"]),
    ("becker2025", "https://arxiv.org/pdf/2507.09089", "Becker 2025 - Early AI Experienced Developer Productivity.pdf", ["Measuring", "Becker"]),
    ("reinders2024", "https://pure.tue.nl/ws/portalfiles/portal/338845590/1-s2.0-S0168822724007435-main.pdf", None, ["Reinders", "111833"]),
]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("ids", nargs="*")
    args = parser.parse_args()
    prior = HERE / "local-access.json"
    records = json.loads(prior.read_text(encoding="utf-8")) if prior.exists() else []
    for ident, url, filename, terms in SOURCES:
        if args.ids and ident not in args.ids:
            continue
        record = {"id": ident, "attempt_date": "2026-09-22", "requested_url": url}
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (local academic reference verification)"})
            try:
                response = urllib.request.urlopen(request, timeout=45)
            except urllib.error.HTTPError as error:
                response = error
            data = response.read()
            record.update(status=response.status, final_url=response.url, content_type=response.headers.get("Content-Type"), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            if data.startswith(b"%PDF"):
                doc = PdfReader(io.BytesIO(data))
                text = "\n".join(page.extract_text() for page in doc.pages)
                record["pages"] = len(doc.pages)
                record["format"] = "pdf"
            else:
                decoded = data.decode("utf-8", errors="replace")
                if "<article-title>" in decoded:
                    text = " ".join(ET.fromstring(data).itertext())
                    record["format"] = "xml"
                else:
                    text = html.unescape(re.sub("<[^>]+>", " ", re.sub(r"<(script|style)[\s\S]*?</\1>", "", decoded)))
                    text = re.sub(r"\s+", " ", text)
                    record["format"] = "html"
            record["identity_matches"] = {term: term.casefold() in text.casefold() for term in terms}
            record["opening_excerpt"] = text[:1800]
            record["text_length"] = len(text)
            record["challenge"] = any(term in text[:3000].casefold() for term in ["client challenge", "checking your browser", "verify you are human"])
            technical_match = response.status == 200 and all(record["identity_matches"].values()) and not record["challenge"]
            record["technical_identity_candidate"] = technical_match
            if filename and technical_match and ((record["format"] == "pdf" and len(text) > 5000) or (record["format"] == "xml" and b"<body" in data)):
                dest = ROOT / "private-literature" / "articles" / filename
                dest.write_bytes(data)
                record["retained_path"] = str(dest.relative_to(ROOT)).replace("\\", "/")
                record["fulltext_retained_requires_reading"] = True
        except Exception as error:
            record["error"] = str(error)
        records = [existing for existing in records if existing["id"] != ident] + [record]
        prior.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(record, ensure_ascii=True), flush=True)

if __name__ == "__main__":
    main()
