#!/usr/bin/env python3
"""Builds the static pages from src/.

Run:  python3 build.py

- src/services.json  : every service (edit here, then rebuild)
- src/partials/*.html: shared header and footer
- src/pages/*.html   : page bodies; first line is a JSON block with title/description

Placeholders inside pages:
  {{SERVICES_HOME}}     homepage service cards (services marked "home": true)
  {{SERVICES_ALL}}      every category with its service cards
  {{CATEGORY_NAV}}      chips linking to each category
  {{SERVICE_OPTIONS}}   <option> list for the quote form
  {{FOOTER_SERVICES}}   footer links
"""
import hashlib, html, json, pathlib, re

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
data = json.loads((SRC / "services.json").read_text())

ICONS = {
    "amazon": '<path d="M4 15c4.5 3 11.5 3 16 0"/><path d="M17 13l3 2-1 3.5"/><path d="M8 11V6a4 4 0 0 1 8 0v5"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "store": '<path d="M4 9l1.5-5h13L20 9"/><path d="M4 9h16v2a3 3 0 0 1-5.3 2 3 3 0 0 1-5.4 0A3 3 0 0 1 4 11z"/><path d="M5 13v7h14v-7"/>',
    "badge": '<circle cx="12" cy="9" r="5"/><path d="M9 13.5L8 21l4-2 4 2-1-7.5"/>',
    "megaphone": '<path d="M4 10v4h3l8 4V6L7 10z"/><path d="M18 9a4 4 0 0 1 0 6"/>',
    "pen": '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
    "building": '<path d="M4 21V5l8-2v18"/><path d="M12 9h8v12"/><path d="M7 8h2M7 12h2M7 16h2M15 13h2M15 17h2"/>',
    "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
    "truck": '<path d="M3 6h11v10H3z"/><path d="M14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
}
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def icon(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICONS.get(name, ICONS["store"]) + "</svg>")


e = lambda s: html.escape(str(s), quote=True)


def card(svc, cat, num):
    chips = "".join(f"<li>{e(c)}</li>" for c in svc.get("chips", []))
    chips = f'<ul class="svc__chips">{chips}</ul>' if chips else ""
    return f'''<article class="svc reveal" id="{e(svc["id"])}">
  <div class="svc__top"><span class="svc__icon">{icon(cat["icon"])}</span><span class="svc__num">{num:02d}</span></div>
  <span class="svc__cat">{e(cat["title"])}</span>
  <h3>{e(svc["title"])}</h3>
  <p class="svc__desc">{e(svc["desc"])}</p>{chips}
  <div class="svc__foot">
    <a href="contact.html?service={e(svc["id"])}" class="btn btn--dark btn--sm">Get quote</a>
    <a href="services.html#{e(svc["id"])}" class="arrow" aria-label="More about {e(svc["title"])}">{ARROW}{ARROW}</a>
  </div>
</article>'''


all_services = [(s, c) for c in data["categories"] for s in c["services"]]
home_cards = "\n".join(card(s, c, i + 1) for i, (s, c) in enumerate([x for x in all_services if x[0].get("home")]))

blocks, n = [], 0
for c in data["categories"]:
    cards = []
    for s in c["services"]:
        n += 1
        cards.append(card(s, c, n))
    blocks.append(f'''<section class="svc-cat" id="cat-{e(c["id"])}">
  <div class="svc-cat__head reveal"><span class="svc-cat__icon">{icon(c["icon"])}</span><div><h2>{e(c["title"])}</h2><p>{e(c["blurb"])}</p></div></div>
  <div class="svc-grid">{"".join(cards)}</div>
</section>''')
services_all = "\n".join(blocks)
cat_nav = "".join(f'<a href="#cat-{e(c["id"])}">{e(c["title"])}</a>' for c in data["categories"])
options = '<option value="">Choose a service</option>' + "".join(
    f'<optgroup label="{e(c["title"])}">' + "".join(f'<option value="{e(s["id"])}">{e(s["title"])}</option>' for s in c["services"]) + "</optgroup>"
    for c in data["categories"]) + '<option value="other">Something else</option>'
footer_services = "".join(f'<li><a href="services.html#cat-{e(c["id"])}">{e(c["title"])}</a></li>' for c in data["categories"])

VER = hashlib.md5((ROOT / "css/style.css").read_bytes() + (ROOT / "js/main.js").read_bytes() + (ROOT / "js/assistant.js").read_bytes()).hexdigest()[:8]
faqs = json.loads((SRC / "faqs.json").read_text())
faq_items = "".join(f'<details class="reveal"><summary>{e(f["q"])}</summary><p>{e(f["a"])}</p></details>' for f in faqs)
faq_schema = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in faqs]})

SI = "https://cdn.jsdelivr.net/npm/simple-icons@9.21.0/icons/"
PLATFORMS = [("amazon", "Amazon"), ("walmart", "Walmart"), ("ebay", "eBay"), ("etsy", "Etsy"), ("shopify", "Shopify"),
             ("tiktok", "TikTok Shop"), ("woocommerce", "WooCommerce"), ("facebook", "Facebook"), ("instagram", "Instagram"), ("paypal", "PayPal")]
logo_items = "".join(f'<figure class="logo"><img src="{SI}{k}.svg" alt="{e(n)} logo" width="40" height="40" loading="lazy"><figcaption>{e(n)}</figcaption></figure>' for k, n in PLATFORMS)
logos = logo_items + logo_items.replace('alt="', 'aria-hidden="true" alt="')
orbit_inner = "".join(f'<span class="orb-chip" style="--i:{i};--n:4"><img src="{SI}{k}.svg" alt="{e(n)}"></span>' for i, (k, n) in enumerate(PLATFORMS[:4]))
orbit_outer = "".join(f'<span class="orb-chip" style="--i:{i};--n:6"><img src="{SI}{k}.svg" alt="{e(n)}"></span>' for i, (k, n) in enumerate(PLATFORMS[4:]))

GALLERY_IDS = ["1522071820081-009f0129c71c", "1568992687947-868a62a9f521", "1603201667141-5a2d4c673378", "1573164574572-cb89e39749b4",
    "1522202176988-66273c2fd55f", "1557804506-669a67965ba0", "1579389083046-e3df9c2b3325", "1556761175-b413da4baf72",
    "1572021335469-31706a17aaef", "1606836591695-4d58a73eba1e", "1541746972996-4e0b0f43e02a", "1681949287382-052ea3954a51",
    "1603201667230-bd139210db18", "1559136555-9303baea8ebd", "1603195827187-459ab02554a0", "1568992688065-536aad8a12f6",
    "1690378820474-b468b8ee64d3", "1573164574511-73c773193279", "1553028826-f4804a6dba3b", "1681949103006-70066fb25dfe",
    "1579389083395-4507e98b5e67", "1633113214698-485cdb2f56fd", "1516321318423-f06f85e504b3", "1758691737124-05c5bffe46f0"]
COLS = [1, 14, 28, 58, 72, 86]
gal = []
for i, pid in enumerate(GALLERY_IDS):
    col = COLS[i % 6]
    row = i // 6
    top = -30 + row * 48 + (i * 37 % 22)
    width = [15, 11, 13, 12, 16, 10][i % 6] if col not in (28, 58) else 10
    speed = [1.0, 1.6, 0.7, 1.3, 0.9, 1.8][(i + row) % 6]
    gal.append(f'<img src="https://images.unsplash.com/photo-{pid}?w=480&q=70&auto=format&fit=crop" style="--l:{col}%;--t:{top}%;--w:{width}vw;--s:{speed}" alt="" loading="lazy">')
gallery = "\n".join(gal)

kb = {"services": [{"id": s["id"], "title": s["title"], "desc": s["desc"], "cat": c["title"], "kw": s.get("kw", [])} for s, c in all_services],
      "faqs": faqs}
kb_json = json.dumps(kb, ensure_ascii=False).replace("</", "<\\/")

header = (SRC / "partials" / "header.html").read_text()
footer = (SRC / "partials" / "footer.html").read_text()
head = (SRC / "partials" / "head.html").read_text()

for page in sorted((SRC / "pages").glob("*.html")):
    raw = page.read_text()
    meta_line, body = raw.split("\n", 1)
    meta = json.loads(re.sub(r"^<!--|-->$", "", meta_line.strip()))
    out = head.replace("{{TITLE}}", e(meta["title"])).replace("{{DESCRIPTION}}", e(meta["description"])).replace("{{BODY_CLASS}}", meta.get("body", ""))
    out += header.replace(f'data-page="{page.stem}"', f'data-page="{page.stem}" aria-current="page"') + body + footer
    for k, v in {"SERVICES_HOME": home_cards, "SERVICES_ALL": services_all, "CATEGORY_NAV": cat_nav,
                 "SERVICE_OPTIONS": options, "FOOTER_SERVICES": footer_services, "SERVICE_COUNT": str(len(all_services)), "VER": VER, "FAQ_ITEMS": faq_items, "FAQ_SCHEMA": faq_schema, "LOGOS": logos,
                 "ORBIT_INNER": orbit_inner, "ORBIT_OUTER": orbit_outer, "GALLERY": gallery, "KB_JSON": kb_json}.items():
        out = out.replace("{{" + k + "}}", v)
    (ROOT / page.name).write_text(out)
    print("built", page.name)
