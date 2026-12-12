#!/usr/bin/env python3
"""Offline SEO check for the built site. Run after `python3 build.py`:

    python3 seo_check.py            # prints a report, exit 1 if there are errors

Checks every built page for: title and description length, one <h1>, canonical,
image alt text, broken internal links, duplicate titles/descriptions, and that
every indexable page is in sitemap.xml.
"""
import html.parser, pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).parent
BASE = "https://amazioo.com"
SKIP_DIRS = {"src", ".git", "node_modules"}


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.desc, self.canon, self.robots = "", None, None, ""
        self.h1 = 0
        self.links, self.imgs_no_alt = [], 0
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self._in_title = True
        elif tag == "meta" and a.get("name") == "description": self.desc = a.get("content", "")
        elif tag == "meta" and a.get("name") == "robots": self.robots = a.get("content", "")
        elif tag == "link" and a.get("rel") == "canonical": self.canon = a.get("href")
        elif tag == "h1": self.h1 += 1
        elif tag == "a" and a.get("href"): self.links.append(a["href"])
        elif tag == "img" and "alt" not in a: self.imgs_no_alt += 1

    def handle_endtag(self, tag):
        if tag == "title": self._in_title = False

    def handle_data(self, data):
        if self._in_title: self.title += data


pages = [p for p in ROOT.rglob("*.html") if not (set(p.relative_to(ROOT).parts) & SKIP_DIRS) and not p.name.startswith("google")]
sitemap = set(re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text()))
BLOG = "https://blog.amazioo.com"
if (ROOT / "blog" / "sitemap.xml").exists():
    sitemap |= set(re.findall(r"<loc>(.*?)</loc>", (ROOT / "blog" / "sitemap.xml").read_text()))
def local_path(u):
    """Map an absolute amazioo.com or blog URL to a file in the repo (None for other sites)."""
    for base, folder in ((BLOG, "blog/"), (BASE, "")):
        if u.startswith(base + "/") or u == base:
            path = urllib.parse.urlsplit(u).path.lstrip("/")
            path = folder + (path or "index.html")
            return path + "index.html" if path.endswith("/") else path
    return None
errors, warns, titles, descs = [], [], {}, {}

for p in sorted(pages):
    rel = p.relative_to(ROOT).as_posix()
    pg = Page(); pg.feed(p.read_text())
    noindex = "noindex" in pg.robots
    t, d = pg.title.strip(), (pg.desc or "").strip()
    if not t: errors.append(f"{rel}: missing <title>")
    elif not 25 <= len(t) <= 70: warns.append(f"{rel}: title is {len(t)} chars (aim 30-65): {t}")
    if not d: errors.append(f"{rel}: missing meta description")
    elif not 70 <= len(d) <= 165: warns.append(f"{rel}: description is {len(d)} chars (aim 70-160)")
    if pg.h1 != 1: errors.append(f"{rel}: has {pg.h1} <h1> tags (need exactly 1)")
    if not noindex:
        if not pg.canon: errors.append(f"{rel}: missing canonical")
        elif pg.canon not in sitemap: errors.append(f"{rel}: canonical {pg.canon} not in sitemap.xml")
        titles.setdefault(t, []).append(rel); descs.setdefault(d, []).append(rel)
    if pg.imgs_no_alt: warns.append(f"{rel}: {pg.imgs_no_alt} image(s) without alt")
    for href in pg.links:
        lp = local_path(href) if href.startswith("http") else None
        if lp:
            if not (ROOT / lp).exists(): errors.append(f"{rel}: broken link -> {href}")
            continue
        if re.match(r"^(https?:|mailto:|tel:|#|javascript:)", href): continue
        path = urllib.parse.urlsplit(href).path
        if not path: continue
        target = (ROOT / path.lstrip("/")) if path.startswith("/") else (p.parent / path)
        if target.is_dir(): target = target / "index.html"
        if not target.resolve().exists(): errors.append(f"{rel}: broken link -> {href}")

for t, ps in titles.items():
    if len(ps) > 1: errors.append(f"duplicate title on {', '.join(ps)}: {t}")
for d, ps in descs.items():
    if len(ps) > 1 and d: warns.append(f"duplicate description on {', '.join(ps)}")
for u in sitemap:
    path = local_path(u) or ""
    if not (ROOT / path).exists(): errors.append(f"sitemap URL has no file: {u}")

print(f"Checked {len(pages)} pages, {len(sitemap)} sitemap URLs")
print(f"\nERRORS ({len(errors)})"); [print("  -", e) for e in errors]
print(f"\nWARNINGS ({len(warns)})"); [print("  -", w) for w in warns]
sys.exit(1 if errors else 0)
