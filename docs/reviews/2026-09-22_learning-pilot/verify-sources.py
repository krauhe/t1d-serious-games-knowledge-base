"""Kontrollér pilotens præcise kilde-URL'er fra den lokale pc og registrér filhashes.

Scriptet genbruger eksisterende artikler. Det gemmer kun en teknisk JSON-log;
titelord er en identitetskontrol, ikke automatisk validering af faglige påstande.
"""
import concurrent.futures
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def inspect_url(source, url):
    result = {"id": source["id"], "requested_url": url}
    try:
        # Almindelig GET med TLS-kontrol; ingen omgåelse af login eller challenges.
        with urllib.request.urlopen(url, timeout=30) as response:
            body = response.read()
            result.update(status=response.status, final_url=response.url,
                          bytes=len(body), content_type=response.headers.get("Content-Type"),
                          sha256=hashlib.sha256(body).hexdigest())
        if body.startswith(b"%PDF"):
            extracted = subprocess.run(["pdftotext", "-", "-"], input=body,
                                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
            plain = extracted.stdout.decode("utf-8", "replace")
            result["format"] = "pdf"
        elif b"<article" in body[:2000]:
            plain = " ".join(ET.fromstring(body).itertext())
            result["format"] = "article_xml"
        else:
            plain = body.decode("utf-8", "replace")
            result["format"] = "html_or_other"
        normalised = " ".join(plain.lower().split())
        result["identity_terms_found"] = {term: term in normalised for term in source["identity_terms"]}
        result["challenge_detected"] = any(term in normalised[:20000] for term in
                                            ("just a moment", "checking your browser", "verify you are human"))
        result["opening_excerpt"] = " ".join(plain.split())[:650] if result["format"] != "html_or_other" else None
    except urllib.error.HTTPError as error:
        result.update(status=error.code, final_url=error.url, error=str(error))
    except Exception as error:
        result.update(status=None, error=str(error))
    return result


def main():
    manifest = json.loads((HERE / "source-records.json").read_text(encoding="utf-8"))
    local = []
    for source in manifest["sources"]:
        article = ROOT / source["file"]
        local.append({"id": source["id"], "path": source["file"], "bytes": article.stat().st_size,
                      "sha256": hashlib.sha256(article.read_bytes()).hexdigest()})
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(inspect_url, source, url)
                   for source in manifest["sources"] for url in source["urls"]]
        remote = [future.result() for future in futures]
    result = {"checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "method": "Local ordinary HTTP GET with redirects and TLS verification; full-text signature/extraction and identity-term checks; source reading logged separately.",
              "local_files": local, "url_checks": remote}
    (HERE / "local-verification.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    for entry in remote:
        print(entry["id"], entry.get("status"), entry.get("format"), entry.get("identity_terms_found", entry.get("error")))


if __name__ == "__main__":
    main()
