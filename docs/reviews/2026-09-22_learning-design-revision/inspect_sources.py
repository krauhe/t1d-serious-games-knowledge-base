"""Read selected local full-text pages or sections without modifying the collection."""

import argparse
from pathlib import Path
import sys

from pypdf import PdfReader
import re
from html import unescape
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding="utf-8")
parser = argparse.ArgumentParser()
parser.add_argument("filename")
parser.add_argument("--pages", default="")
parser.add_argument("--match", default="")
args = parser.parse_args()
path = Path("private-literature/articles") / args.filename
if path.suffix.lower() == ".pdf":
    document = PdfReader(path).pages
    selection = set()
    for part in args.pages.split(","):
        if not part:
            continue
        ends = [int(value) for value in part.split("-")]
        selection.update(range(ends[0], ends[-1] + 1))
    for number, page in enumerate(document, 1):
        content = page.extract_text()
        if (not selection or number in selection) and (not args.match or args.match.lower() in content.lower()):
            print(f"\nPAGE {number}/{len(document)}\n{content}")
else:
    raw = path.read_text(encoding="utf-8")
    blocks = re.findall(r"<(?:p|title|article-title|table-wrap|h[1-6])(?:\s[^>]*)?>[\s\S]*?</(?:p|title|article-title|table-wrap|h[1-6])>", raw)
    for item in blocks:
        content = unescape(re.sub(r"<[^>]+>", " ", item))
        if not args.match or args.match.lower() in content.lower():
            print(content)
