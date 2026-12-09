#!/usr/bin/env python3
"""Check the review draft: links, SEO tags, schema, and required placeholders."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = [
    ROOT / "index.html",
    ROOT / "services" / "index.html",
    ROOT / "ai-team" / "index.html",
    ROOT / "about" / "index.html",
    ROOT / "contact" / "index.html",
    ROOT / "404.html",
]
REQUIRED = ["[EMAIL]", "[PHONE]", "[BOOKING LINK]", "[PRICE TBD]", "REPLACE-WITH-YOUR-DOMAIN.example"]
PAGES = {"index.html", "services/index.html", "ai-team/index.html", "about/index.html", "contact/index.html"}
errors = []


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def resolve(page: Path, href: str) -> Path | None:
    if href.startswith(("http://", "https://", "mailto:", "tel:")):
        return None
    href = href.split("#", 1)[0]
    if href in ("", "."):
        return page
    if href.endswith("/"):
        href += "index.html"
    return (page.parent / href).resolve()


for page in HTML:
    text = page.read_text(encoding="utf-8")
    if text.count("<h1") != 1:
        errors.append(f"{rel(page)} should have exactly one h1")
    if 'lang="en"' not in text:
        errors.append(f"{rel(page)} missing lang")
    for attr in ("description", "og:title", "og:description", "og:image"):
        if attr not in text:
            errors.append(f"{rel(page)} missing {attr}")
    match = re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)
    if not match:
        errors.append(f"{rel(page)} missing JSON-LD")
        continue
    try:
        data = json.loads(match.group(1))
    except json.JSONDecodeError as exc:
        errors.append(f"{rel(page)} JSON-LD: {exc}")
        continue
    types = []
    for node in data.get("@graph", []):
        kind = node.get("@type")
        types.extend(kind if isinstance(kind, list) else [kind])
        if "LocalBusiness" in (kind if isinstance(kind, list) else [kind]):
            locality = node.get("address", {}).get("addressLocality")
            region = node.get("address", {}).get("addressRegion")
            if locality != "Lehi" or region != "UT":
                errors.append(f"{rel(page)} schema address is {locality}, {region}")
    if "LocalBusiness" not in types or "ProfessionalService" not in types:
        errors.append(f"{rel(page)} schema types {types}")
    for href in re.findall(r'(?:href|src)="([^"]+)"', text):
        if href.startswith(("http://", "https://", "mailto:", "tel:")):
            if "REPLACE-WITH-YOUR-DOMAIN.example" in href or "schema.org" in href:
                continue
            errors.append(f"{rel(page)} unexpected external URL {href}")
            continue
        target = resolve(page, href)
        if target is None:
            continue
        if not target.exists():
            errors.append(f"{rel(page)} broken link {href}")

blob = "\n".join(page.read_text(encoding="utf-8") for page in HTML)
for token in REQUIRED:
    if token not in blob:
        errors.append(f"missing placeholder {token}")
if "Client stories coming soon" not in blob:
    errors.append("missing client-stories placeholder")
if 'action=""' not in (ROOT / "contact" / "index.html").read_text(encoding="utf-8"):
    errors.append("contact form action should stay empty")

sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
for name in PAGES:
    loc = "https://REPLACE-WITH-YOUR-DOMAIN.example/" if name == "index.html" else "https://REPLACE-WITH-YOUR-DOMAIN.example/" + name.replace("index.html", "")
    if loc not in sitemap:
        errors.append(f"sitemap missing {loc}")
if "404.html" in sitemap:
    errors.append("sitemap should not list 404")
robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
if "Sitemap:" not in robots or "Disallow: /" not in robots:
    errors.append("robots.txt is missing Disallow or Sitemap")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"ok: {len(HTML)} pages, schema, links, placeholders, sitemap, robots")
