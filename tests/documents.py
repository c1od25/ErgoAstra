"""Offline checks for the contributor guides and third-party inventory."""
import csv
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


docs = Path("doc")
pages = [docs / "README.md", Path("AGENTS.md")]
for name in ("DEVELOPMENT", "ARCHITECTURE", "AI_DEVELOPMENT", "TESTING",
             "CREDITS", "THIRD_PARTY_LICENSES"):
    pages.extend(docs / (name + suffix) for suffix in (".md", ".zh-CN.md"))
for name in ("README", "CONTRIBUTING"):
    pages.extend(Path(name + suffix) for suffix in (".md", ".zh-CN.md"))
for page in pages:
    text = page.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        link = urlsplit(target)
        if link.scheme or link.netloc or not link.path:
            continue
        if not (page.parent / unquote(link.path)).exists():
            raise SystemExit(f"{page}: missing target {target}")

with (docs / "DEPENDENCIES.csv").open(encoding="utf-8", newline="") as src:
    rows = csv.reader(src)
    if next(rows, []) != ["lock", "component", "version_or_commit", "license_or_review_note", "source"]:
        raise SystemExit("Unexpected dependency inventory header")
    seen = set()
    for line, row in enumerate(rows, 2):
        if len(row) != 5 or not all(value.strip() for value in row) or tuple(row) in seen:
            raise SystemExit(f"Invalid or duplicate dependency at line {line}")
        seen.add(tuple(row))
    if not seen:
        raise SystemExit("Empty inventory")
print(f"Checked {len(pages)} pages and {len(seen)} inventory entries")
