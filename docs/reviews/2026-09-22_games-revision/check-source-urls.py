"""Read-only HTTP checks for the concrete scholarly URLs used by this revision.

Results are technical evidence, not a substitute for inspecting source content.
Run with Python UTF-8 output and redirect nothing: JSON is printed for the audit.
"""
import concurrent.futures
import json
import re
import urllib.error
import urllib.request
from html import unescape

SOURCES = [
    ("Novak2024", "https://doi.org/10.2196/49478", "MyDiabetic"),
    ("Ebrahimpour2015", "https://doi.org/10.5812/ijp.25(3)2015.427", "Distress"),
    ("Ebrahimpour2015_PMC", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4505990/", "Distress"),
    ("CalleBustos2017", "https://doi.org/10.1371/journal.pone.0184645", "augmented reality"),
    ("Atitallah2025", "https://doi.org/10.1177/30502225251357044", "DiaPed"),
    ("MartinAvila2025", "https://doi.org/10.3389/fendo.2025.1668398", "emoTICare"),
    ("Norlev2022design", "https://doi.org/10.2196/33955", "Distance Communication"),
    ("Baghaei2016", "https://doi.org/10.1089/g4h.2015.0038", "Diabetic Mario"),
    ("Reinders2024", "https://doi.org/10.1016/j.diabres.2024.111833", "Serious digital games"),
    ("Yao2024", "https://doi.org/10.2196/43574", "Glycemic Control"),
    ("Guan2026", "https://doi.org/10.1186/s12887-026-07142-5", "gamified interventions"),
    ("Brown1997", "https://pubmed.ncbi.nlm.nih.gov/9183781/", "Educational video game"),
    ("Brown1997_publisher", "https://doi.org/10.3109/14639239709089835", "Educational video game"),
    ("Wu2024", "https://pubmed.ncbi.nlm.nih.gov/38935014/", "resilience"),
    ("Wu2024_publisher", "https://www.sciencedirect.com/science/article/pii/S0891524524001391", "resilience"),
    ("Tinmaz2025", "https://pubmed.ncbi.nlm.nih.gov/39904003/", "video animation"),
    ("Tinmaz2025_publisher", "https://doi.org/10.1016/j.pedn.2025.01.023", "video animation"),
    ("DAprile2019", "https://link.springer.com/article/10.1007/s10758-017-9344-x", "Empowerment"),
    ("Ahmadi2025", "https://doi.org/10.1177/19322968231223759", "Gaming the System"),
    ("Gu2026", "https://doi.org/10.1038/s41598-025-30114-1", "Narrative-driven"),
    ("DAprile2019_DOI", "https://doi.org/10.1007/s10758-017-9344-x", "Empowerment"),
    ("Wu2024_DOI", "https://doi.org/10.1016/j.pedhc.2024.05.009", "resilience"),
    ("Brown1997_EuropePMC", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:9183781%20AND%20SRC:MED&format=json&resultType=core", "Educational video game"),
    ("Wu2024_EuropePMC", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38935014%20AND%20SRC:MED&format=json&resultType=core", "resilience"),
    ("Tinmaz2025_EuropePMC", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39904003%20AND%20SRC:MED&format=json&resultType=core", "video animation"),
]


def check(source):
    key, url, identity = source
    result = {"source": key, "requested_url": url, "expected_identity": identity}
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 scholarly-source-identity-check"})
        with urllib.request.urlopen(request, timeout=20) as response:
            content = response.read(5_000_000).decode("utf-8", errors="replace")
            result.update(status=response.status, final_url=response.url, bytes_read=len(content))
        title = re.search(r"<title[^>]*>(.*?)</title>", content, re.I | re.S)
        result["title"] = unescape(re.sub(r"<[^>]+>", " ", title.group(1))).strip() if title else None
        clean = unescape(re.sub(r"<[^>]+>", " ", content))
        clean = " ".join(clean.split())
        at = clean.lower().find(identity.lower())
        result["identity_term_found"] = at >= 0
        result["identity_context"] = clean[max(0, at - 80):at + 500] if at >= 0 else clean[:300]
        result["full_text_acquired"] = False
    except Exception as error:
        result.update(status=getattr(error, "code", None), error=str(error), full_text_acquired=False)
    return result


with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    print(json.dumps({"checked_on": "2026-09-22", "method": "Local Windows Python urllib GET with redirects; title and identity context inspected separately", "results": list(pool.map(check, SOURCES))}, ensure_ascii=False, indent=2))
