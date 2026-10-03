"""Saml auditens sporbarhed uden at ændre vidensbankens kildetekster.

Genbruger inventar, kildehash og de afgrænsede agentrapporter. En gennemlæst
side mærkes ikke som fuldt kildeverificeret. Fysiologiens allerede gennemførte
audit markeres som genbrug, så fund og kilder ikke dobbelttælles.
"""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SIM = ROOT.parent / "Diabetes Simulator - Virtuel udforskning af din virkelighed"

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

inventory = read(HERE / "inventory.json")
coverage = []
for row in inventory["sources"]:
    name = row["path"]
    if "/physiology/reference/" in name:
        mode, owner = "prior_same_day_upstream_reading_plus_exact_snapshot_check", "BG audit reused; root integration"
    elif name.startswith("knowledge/games/") or name.startswith("knowledge/comparisons/"):
        mode, owner = "complete_source_reading", "games"
    elif name.startswith("knowledge/design/") or name.startswith("knowledge/human-factors/"):
        mode, owner = "complete_source_reading", "learning"
    elif name in ["index.qmd", "knowledge/discussion.qmd"] or name.startswith("knowledge/sustainability/"):
        mode, owner = "complete_source_reading", "synthesis"
    else:
        mode, owner = "complete_source_reading", "root"
    coverage.append({"path":name,"sha256":row["sha256"],"words":row["words"],"content_review":mode,"reviewer":owner,"evidence_review":"selected claims only; see domain ledger; not every citation newly appraised"})
write(HERE / "coverage.json", {"date":"2026-10-03","documents":coverage,"additional_relocation_sources":["knowledge/games/catalogue.qmd","knowledge/games/profiles.qmd"],"catalogue_coverage":"games-coverage.json","rendered_body_check":"render-consistency.json"})

mapping = {"FS01":["25"],"FS02":["25"],"FS03":["27"],"FS04":["27"],"FS05":["4"],"FS06":["3"],"MA01":["5"],"MA02":["6"],"MA03":["6"],"MA04":["7"],"MA05":["10"],"MA06":["10"],"MA07":["10"],"RH01":["13"],"RH02":["12","13"],"RH03":["14"],"RH04":["14"],"RH05":["15"],"RH06":["18"],"RH07":["18"],"RH08":["16"],"EM01":["20"],"EM02":["22"],"EM03":["26"],"EM04":["26"],"EM05":["29"],"EM06":["21"]}
manifest = read(ROOT / "docs/reviews/2026-09-16_physiology-restoration/coverage.json")
sections = {row["id"]:row["output"] for row in manifest["sections"]}
upstream = SIM / "docs/reviews/2026-10-03_bg-science-evidence-audit"
mapped = []
for path in upstream.glob("*-claims.json"):
    for claim in read(path).get("claims",[]):
        if claim["id"] in mapping:
            mapped.append({"id":claim["id"],"kb_sources":[sections[s] for s in mapping[claim["id"]]],"upstream_ledger":path.name,"upstream_claim":claim,"verification":"reused same-day BG audit; exact transferred snapshot confirmed; not a new independent claim check"})
assert len(mapped) == 27
write(HERE / "physiology-map.json", {"canonical_raw_sha256":hashlib.sha256((SIM / "docs/BG-SCIENCE.md").read_bytes()).hexdigest(),"canonical_normalised_sha256":manifest["source_sha256"],"canonical_version":manifest["source_version"],"upstream_audit":"T1D Simulator/docs/reviews/2026-10-03_codex_bg-science-evidence-audit.md","findings":mapped})

# Offentlige metadata må ikke indeholde lange rå uddrag fra myndighedssider.
access_path = HERE / "local-regulatory-access.json"
access = read(access_path)
private = ROOT / "private-literature/2026-10-03-kb-audit"
if any("identity_excerpt" in row for row in access):
    write(private / "raw-access.json", access)
for row in access:
    row.pop("identity_excerpt",None)
    row["semantic_status"] = "failed: empty HTTP202 response" if row.get("bytes") == 0 else "identity checked against retained original and/or current article body; selected claim depth in regulatory-claims.json"
write(access_path, access)

# Gem de to anvendte HTML-versioner som daterede, kanoniske læsekopier.
intake=[]
for key,title,filename in [
    ("FDA-QMSR","Overview of Device Regulation","FDA_2026_OverviewDeviceRegulation-20261003.html"),
    ("FDA-DeNovo","De Novo Classification Request","FDA_2026_DeNovoClassificationRequest-20261003.html")
]:
    row=next(row for row in access if row["id"]==key)
    original=ROOT/row["candidate_path"]
    destination=ROOT/"private-literature/articles"/filename
    content=original.read_bytes()
    assert hashlib.sha256(content).hexdigest()==row["sha256"]
    if destination.exists():
        assert destination.read_bytes()==content
    else:
        destination.write_bytes(content)
    intake.append({"archive_status":"canonical_reading_copy","sha256":row["sha256"],"title":title,"doi":None,"pmid":None,"publication_year":None,"version":"Official webpage captured3October2026; not an inferred publication date","destinations":[str(destination)],"raw_original_path":str(original),"retrieved_at":"2026-10-03","retrieval_route":row["url"],"identity_check_basis":"Root inspected title and substantive original HTML body","scientific_appraisal":"Selected regulatory statements checked, not all webpage content"})
write(ROOT/"private-literature/intake-2026-10-03-kb-audit.json",{"records":intake})

for claim in read(HERE/"regulatory-claims.json")["claims"]:
    source=ROOT/claim["source_path"]
    assert hashlib.sha256(source.read_bytes()).hexdigest()==claim["source_sha256"]
    record={**claim,"source_path":str(source),"checked_at":"2026-10-03","used_in":["docs/reviews/2026-10-03_scientific-content-audit/root-findings.md"],"support_status":"partial" if claim["id"]=="R01" else "supported"}
    write(ROOT/"private-literature/verified-claims"/claim["source_sha256"]/("KB-"+claim["id"]+".json"),record)

changed=[]
for row in inventory["sources"]:
    if hashlib.sha256((ROOT/row["path"]).read_bytes()).hexdigest()!=row["sha256"]:
        changed.append(row["path"])
write(HERE/"source-integrity.json",{"date":"2026-10-03","inventoried_document_count":len(inventory["sources"]),"changed_documents":changed,"chapters_changed_by_audit":False,"game_data_sha256":hashlib.sha256((ROOT/"data/games.json").read_bytes()).hexdigest(),"study_data_sha256":hashlib.sha256((ROOT/"data/studies.json").read_bytes()).hexdigest()})
print(json.dumps({"coverage":len(coverage),"mapped_upstream_findings":len(mapped),"changed_documents":changed,"retained_html_versions":len(intake)}))
