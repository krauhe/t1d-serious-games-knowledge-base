"""Acquire the identified public institutional inquiry-learning review, preserving provenance."""
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import urllib.request
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]
URL = "https://pure.rug.nl/ws/portalfiles/portal/81069469/Meta_analysis_of_inquiry_based_learning_Effects_of_guidance.pdf"
record = {"requested_url": URL, "attempted_at": datetime.now(timezone.utc).isoformat()}
try:
    with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as response:
        body = response.read()
        record.update(status=response.status, final_url=response.url, bytes=len(body))
    if not body.startswith(b"%PDF-"):
        raise ValueError("Not a PDF")
    document = PdfReader(io.BytesIO(body))
    text = document.pages[0].extract_text()
    record.update(identity_excerpt=text[:3500], pages=len(document.pages), sha256=hashlib.sha256(body).hexdigest())
    if "lazonder" not in text.lower() or "guidance" not in text.lower():
        raise ValueError("First-page identity did not match")
    path = ROOT / "private-literature/articles/Lazonder 2016 - RW - Inquiry Learning Guidance.pdf"
    if path.exists():
        raise ValueError("Existing file preserved; acquisition stopped")
    path.write_bytes(body)
    record["file"] = str(path.relative_to(ROOT))
except Exception as error:
    record["error"] = str(error)
Path(__file__).with_name("inquiry-acquisition.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
print(json.dumps(record, indent=2))
