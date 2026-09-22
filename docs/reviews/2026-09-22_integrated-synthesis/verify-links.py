"""Kontrollér syntesens kildehenvisninger og bevar tidligere adgangsforsøg.

Genbrug pilotens GET-/filformatkontrol. Titelord er ikke en faglig vurdering;
den særskilte kildelog beskriver, hvilke resultater der faktisk blev læst.
"""
import concurrent.futures
import datetime
import importlib.util
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
helper_path = HERE.parent / "2026-09-22_learning-pilot" / "verify-sources.py"
# Audit-scriptet skal ikke oprette kompilerede Python-filer i kildemapperne.
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("pilot_verifier", helper_path)
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)

manifest = json.loads((HERE / "source-records.json").read_text(encoding="utf-8"))
log_path = HERE / "local-verification.json"
log = json.loads(log_path.read_text(encoding="utf-8"))
chapter = (ROOT / "knowledge/discussion.qmd").read_text(encoding="utf-8")
urls = set(re.findall(r"\]\((https://[^\s)]+)\)", chapter))
sources = {url: source for source in manifest["sources"] for url in source["urls"]}
assert urls <= sources.keys(), "En kilde-URL mangler i kildeloggen."

def verified(record):
    return (record.get("status") == 200 and not record.get("challenge_detected")
            and bool(record.get("identity_terms_found"))
            and all(record["identity_terms_found"].values()))

# Genbrug dagens vellykkede tekniske kontrol; undgå unødige gentagne forespørgsler.
checked = {record["requested_url"]: record for record in log["url_checks"]
           if verified(record)}
missing = sorted(urls - checked.keys())
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    records = list(pool.map(lambda url: helper.inspect_url(sources[url], url), missing))
log["url_checks"].extend(records)
for record in records:
    checked[record["requested_url"]] = record
log["selected_links_checked_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
log["selected_links"] = [{"url": url, "verified_identity_and_http": verified(checked[url])}
                         for url in sorted(urls)]
log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for item in log["selected_links"]:
    print("VERIFIED" if item["verified_identity_and_http"] else "ACCESS NOT VERIFIED", item["url"])
