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

import sys as _sys; _sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent / 'src'))
from service_seo import SEO as SERVICE_SEO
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
    "cpu": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 9h6v6H9z"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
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
  <h3><a href="services/{e(svc["id"])}.html" class="svc__link">{e(svc["title"])}</a></h3>
  <p class="svc__desc">{e(svc["desc"])}</p>{chips}
  <div class="svc__foot">
    <a href="contact.html?service={e(svc["id"])}" class="btn btn--dark btn--sm">Get quote</a>
    <a href="services/{e(svc["id"])}.html" class="arrow" aria-label="Read more about {e(svc["title"])}">{ARROW}{ARROW}</a>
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
# Blog link: set "blog_url" in src/config.json (e.g. https://blog.amazioo.com/) once the subdomain is live; until then the on-site blog is used.
BLOG_URL = json.loads((SRC / "config.json").read_text()).get("blog_url", "").strip() or "guides/index.html"
_fb = []
for _gf in (SRC / "guides").glob("*.md"):
    _m = json.loads(re.sub(r"^<!--|-->$", "", _gf.read_text().split("\n", 1)[0].strip()))
    if not _m.get("draft"): _fb.append((_m["date"], _gf.stem, _m["title"]))
_fb.sort(reverse=True)
footer_blog = "".join(f'<li><a href="guides/{e(sl)}.html">{e(t.split(":")[0].split("?")[0])}</a></li>' for d, sl, t in _fb[:5]) + f'<li><a href="{e(BLOG_URL)}" class="footer__all">All blog posts →</a></li>'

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

CONFIG = json.loads((SRC / "config.json").read_text())
BASE = "https://amazioo.com"
URLS = []
header = (SRC / "partials" / "header.html").read_text()
footer = (SRC / "partials" / "footer.html").read_text()
head = (SRC / "partials" / "head.html").read_text()

for page in sorted((SRC / "pages").glob("*.html")):
    raw = page.read_text()
    meta_line, body = raw.split("\n", 1)
    meta = json.loads(re.sub(r"^<!--|-->$", "", meta_line.strip()))
    canon = BASE + "/" + ("" if page.stem == "index" else page.name)
    URLS.append((canon, "1.0" if page.stem == "index" else "0.8"))
    out = head.replace("{{TITLE}}", e(meta["title"])).replace("{{DESCRIPTION}}", e(meta["description"])).replace("{{BODY_CLASS}}", meta.get("body", "")).replace("{{CANONICAL}}", canon)
    out += header.replace(f'data-page="{page.stem}"', f'data-page="{page.stem}" aria-current="page"') + body + footer
    for k, v in {"SERVICES_HOME": home_cards, "SERVICES_ALL": services_all, "CATEGORY_NAV": cat_nav,
                 "SERVICE_OPTIONS": options, "FOOTER_SERVICES": footer_services, "FOOTER_BLOG": footer_blog, "SERVICE_COUNT": str(len(all_services)), "VER": VER, "FAQ_ITEMS": faq_items, "FAQ_SCHEMA": faq_schema, "LOGOS": logos,
                 "ORBIT_INNER": orbit_inner, "ORBIT_OUTER": orbit_outer, "GALLERY": gallery, "KB_JSON": kb_json, "LOG_URL": CONFIG.get("log_url", ""), "GA_ID": CONFIG.get("ga_id", "")}.items():
        out = out.replace("{{" + k + "}}", v)
    out = out.replace("{{ROOT}}", "")
    if page.stem == "404":
        import re as _r
        out = _r.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/|data:)', r'\1="/', out).replace('content="index, follow, max-image-preview:large"', 'content="noindex"')
    (ROOT / page.name).write_text(out)
    print("built", page.name)

# ---------- Guides (articles): open to Google, not shown in the header ----------
import markdown as _md, math as _math
GUIDES = []
(SRC / "guides").mkdir(exist_ok=True)
for gf in sorted((SRC / "guides").glob("*.md")):
    graw = gf.read_text()
    gmeta_line, gbody = graw.split("\n", 1)
    gm = json.loads(re.sub(r"^<!--|-->$", "", gmeta_line.strip()))
    if gm.get("draft"): continue
    gm["slug"] = gf.stem
    gm["html"] = _md.markdown(gbody, extensions=["tables", "sane_lists"])
    gm["minutes"] = max(3, _math.ceil(len(re.findall(r"\w+", gbody)) / 220))
    GUIDES.append(gm)
GUIDES.sort(key=lambda g: g["date"], reverse=True)
svc_by_id = {s["id"]: (s, c) for s, c in all_services}
for g in GUIDES:
    bad = [x for x in g.get("services", []) if x not in svc_by_id]
    if bad: raise SystemExit(f"guide {g['slug']}: unknown service ids {bad}")

def guide_links(items, prefix):
    return "".join(f'<a class="guide-card reveal" href="{prefix}{e(g["slug"])}.html"><span class="guide-card__meta">{e(g["date"])} · {g["minutes"]} min read</span><h3>{e(g["title"])}</h3><p>{e(g["description"])}</p><span class="guide-card__go">Read guide →</span></a>' for g in items)

# ---------- One page per service ----------
import importlib.util, re as _re
spec = importlib.util.spec_from_file_location("details", SRC / "details.py"); details = importlib.util.module_from_spec(spec); spec.loader.exec_module(details)
_sx = importlib.util.spec_from_file_location("details_extra", SRC / "details_extra.py"); _dx = importlib.util.module_from_spec(_sx); _sx.loader.exec_module(_dx)
for _k, _v in _dx.X.items():
    _d = details.D[_k]
    _d["need"] = _v.get("need", []); _d["more"] = _v.get("more", [])
    _d["faqs"] = list(_d["faqs"]) + [f for f in _v.get("faqs", []) if f not in _d["faqs"]]
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
(ROOT / "services").mkdir(exist_ok=True)
def to_sub(html_text):
    return _re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/|data:)', r'\1="../', html_text)
def need_html(d):
    if not d.get("need"): return ""
    items = "".join(f'<li class="reveal {["from-left","from-bottom","from-right"][i % 3]}"><span>{CHECK}</span>{e(it)}</li>' for i, it in enumerate(d["need"]))
    return f'''<section class="section sd-included sd-need"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">What we need from you</span><h2>Have these ready and we can start straight away.</h2></div><ul class="sd-list">{items}</ul></div></section>'''
def more_html(d, s):
    if not d.get("more"): return ""
    blocks = "".join(f'<div class="sd-more__item reveal"><h3>{e(h)}</h3><p>{e(t)}</p></div>' for h, t in d["more"])
    return f'''<section class="section sd-more"><div class="wrap wrap--narrow"><div class="sec-head reveal"><span class="eyebrow">Good to know</span><h2>{e(s["title"])}: the details that matter</h2></div>{blocks}</div></section>'''
def related_guides(sid):
    rel = [g for g in GUIDES if sid in g.get("services", [])]
    gs = (rel + [g for g in GUIDES if g not in rel])[:6]
    if not gs: return ""
    return f'''<section class="section guides-rel"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">From our blog</span><h2>Learn more before you start</h2></div><div class="guide-grid">{guide_links(gs, "guides/")}</div><div class="blog-cta reveal"><a href="{e(BLOG_URL)}" class="btn btn--dark blog-cta__btn">Read more on the Amazioo blog →</a></div></div></section>'''
num_of = {s["id"]: i + 1 for i, (s, c) in enumerate(all_services)}
missing = []
for s, c in all_services:
    d = details.D.get(s["id"])
    if not d:
        missing.append(s["id"]); continue
    steps = details.STEPS.get(c["id"], details.STEPS["consultation"])
    related = [x for x in c["services"] if x["id"] != s["id"]][:3]
    if len(related) < 3:
        related += [x for x, cc in all_services if x.get("home") and x["id"] != s["id"] and x not in related][:3 - len(related)]
    rel_cards = "".join(card(x, next(cc for xx, cc in all_services if xx is x), num_of[x["id"]]) for x in related)
    body = f'''
<section class="phero phero--svc">
  <canvas class="net" aria-hidden="true"></canvas>
  <div class="phero__inner">
    <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="services.html">Services</a><span>/</span><a href="services.html#cat-{e(c["id"])}">{e(c["title"])}</a></nav>
    <span class="eyebrow eyebrow--dark reveal">{e(c["title"])}</span>
    <h1 class="reveal">{e(s["title"])}</h1>
    <p class="reveal">{e(s["desc"])}</p>
    <div class="hero__ctas reveal">
      <a href="contact.html?service={e(s["id"])}" class="btn btn--light">Get a quote</a>
      <a href="https://wa.me/13072076782?text={e("Hi Amazioo, I'm interested in " + s["title"])}" target="_blank" rel="noopener" class="btn btn--outline-light">Ask on WhatsApp</a>
    </div>
  </div>
</section>

<section class="section sd-overview">
  <div class="wrap sd-overview__wrap">
    <div class="sd-overview__copy">
      <span class="eyebrow reveal from-left">Overview</span>
      <h2 class="reveal from-left">What is {e(s["title"])}?</h2>
      {"".join(f'<p class="reveal from-left">{e(pp)}</p>' for pp in d["intro"])}
    </div>
    <aside class="sd-card reveal from-right">
      <span class="svc__icon">{icon(c["icon"])}</span>
      <h3>Get a quote for {e(s["title"])}</h3>
      <p>Free consultation. Tell us your budget and goals and we'll reply with a plan and a clear price.</p>
      <a href="contact.html?service={e(s["id"])}" class="btn btn--dark btn--block">Get a quote</a>
      <a href="https://wa.me/13072076782?text={e("Hi Amazioo, I'm interested in " + s["title"])}" target="_blank" rel="noopener" class="btn btn--ghost btn--block">WhatsApp us</a>
      <a href="mailto:info@amazioo.com?subject={e("Quote: " + s["title"])}" class="sd-card__mail">info@amazioo.com</a>
    </aside>
  </div>
</section>

<section class="section sd-included">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">What's included</span>
      <h2>We handle it A to Z.</h2>
      <p>Everything below is part of our {e(s["title"])} service. Need something extra? Just ask.</p>
    </div>
    <ul class="sd-list">{"".join(f'<li class="reveal {["from-left","from-bottom","from-right"][i % 3]}"><span>{CHECK}</span>{e(it)}</li>' for i, it in enumerate(d["included"]))}</ul>
  </div>
</section>

{need_html(d)}
{more_html(d, s)}
<section class="section stack-sec">
  <div class="wrap stack">
    <div class="stack__head">
      <span class="eyebrow">How it works</span>
      <h2>Four clear steps.</h2>
      <p>No confusion and no surprises. Here's how {e(s["title"])} works with Amazioo.</p>
      <a href="contact.html?service={e(s["id"])}" class="btn btn--dark">Start with a free call</a>
    </div>
    <ol class="stack__list">{"".join(f'<li class="stack__item"><div class="scard"><span class="scard__n">Step {i+1:02d}</span><h3>{e(t)}</h3><p>{e(x)}</p></div></li>' for i, (t, x) in enumerate(steps))}</ol>
  </div>
</section>

<section class="section sd-who">
  <div class="wrap">
    <div class="sec-head reveal"><span class="eyebrow">Who it's for</span><h2>Is this right for you?</h2></div>
    <div class="sd-who__grid">{"".join(f'<div class="value reveal {["from-left","from-bottom","from-right"][i % 3]}"><b>{e(w)}</b></div>' for i, w in enumerate(d["who"]))}</div>
  </div>
</section>

<section class="section faq" data-glow="lg">
  <div class="wrap wrap--narrow">
    <div class="sec-head reveal"><span class="eyebrow">FAQ</span><h2>Questions about {e(s["title"])}</h2></div>
    <div class="faq__list">{"".join(f'<details class="reveal"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in d["faqs"])}</div>
  </div>
</section>

{related_guides(s["id"])}
<section class="section services sd-related">
  <div class="wrap">
    <div class="sec-head reveal"><span class="eyebrow">Related services</span><h2>You might also need</h2></div>
    <div class="svc-grid">{rel_cards}</div>
    <div class="center-cta reveal"><a href="services.html" class="btn btn--dark">View all {len(all_services)} services</a></div>
  </div>
</section>

<section class="section cta-band">
  <div class="wrap cta-band__inner reveal">
    <div><span class="eyebrow eyebrow--dark">Ready to start?</span><h2>Let's talk about {e(s["title"])}.</h2><p>Free consultation, honest advice and a clear price.</p></div>
    <a href="contact.html?service={e(s["id"])}" class="btn btn--light">Get a quote</a>
  </div>
</section>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "Service", "name": s["title"], "description": s["desc"], "serviceType": c["title"], "provider": {"@type": "Organization", "name": "Amazioo Limited", "email": "info@amazioo.com"}})}</script>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faqs"]]})}</script>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": BASE + "/services.html"}, {"@type": "ListItem", "position": 3, "name": s["title"], "item": f"{BASE}/services/{s['id']}.html"}]})}</script>
'''
    title = f'{s["title"]} | Amazioo Limited'
    desc = (s["desc"] + " " + d["intro"][0])[:155].rsplit(" ", 1)[0] + "…"
    if s["id"] in SERVICE_SEO:
        title, desc = SERVICE_SEO[s["id"]]
    canon = f'{BASE}/services/{s["id"]}.html'
    URLS.append((canon, "0.7"))
    out = head.replace("{{TITLE}}", e(title)).replace("{{DESCRIPTION}}", e(desc)).replace("{{BODY_CLASS}}", "page-service").replace("{{CANONICAL}}", canon)
    out += header.replace('data-page="services"', 'data-page="services" aria-current="page"') + body + footer
    for k, v in {"FOOTER_SERVICES": footer_services, "FOOTER_BLOG": footer_blog, "VER": VER, "KB_JSON": kb_json, "LOG_URL": CONFIG.get("log_url", ""), "GA_ID": CONFIG.get("ga_id", "")}.items():
        out = out.replace("{{" + k + "}}", v)
    out = to_sub(out).replace("{{ROOT}}", "../")
    (ROOT / "services" / f'{s["id"]}.html').write_text(out)
print("service pages:", len(all_services) - len(missing), "missing details:", missing)


# ---------- Guide pages ----------
(ROOT / "guides").mkdir(exist_ok=True)
for old in (ROOT / "guides").glob("*.html"):
    old.unlink()
def render(title, desc, canon, body, cls):
    out = head.replace("{{TITLE}}", e(title)).replace("{{DESCRIPTION}}", e(desc)).replace("{{BODY_CLASS}}", cls).replace("{{CANONICAL}}", canon)
    out += header + body + footer
    for k, v in {"FOOTER_SERVICES": footer_services, "FOOTER_BLOG": footer_blog, "VER": VER, "KB_JSON": kb_json, "LOG_URL": CONFIG.get("log_url", ""), "GA_ID": CONFIG.get("ga_id", "")}.items():
        out = out.replace("{{" + k + "}}", v)
    return to_sub(out).replace("{{ROOT}}", "../")
for g in GUIDES:
    canon = f'{BASE}/guides/{g["slug"]}.html'
    URLS.append((canon, "0.6"))
    svc_cards = "".join(card(svc_by_id[x][0], svc_by_id[x][1], num_of[x]) for x in g.get("services", []))
    more = [x for x in GUIDES if x is not g][:3]
    faqs_g = g.get("faqs", [])
    faq_html = (f'<section class="section faq"><div class="wrap wrap--narrow"><div class="sec-head reveal"><span class="eyebrow">FAQ</span><h2>Common questions</h2></div><div class="faq__list">'
                + "".join(f'<details class="reveal"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs_g) + '</div></div></section>') if faqs_g else ""
    schema = [{"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["description"], "datePublished": g["date"], "dateModified": g.get("updated", g["date"]),
               "author": {"@type": "Organization", "name": "Amazioo Limited", "url": BASE + "/"}, "publisher": {"@type": "Organization", "name": "Amazioo Limited", "logo": {"@type": "ImageObject", "url": BASE + "/assets/favicon-512.png"}},
               "mainEntityOfPage": canon, "inLanguage": "en"},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                  {"@type": "ListItem", "position": 2, "name": "Guides", "item": BASE + "/guides/"},
                  {"@type": "ListItem", "position": 3, "name": g["title"], "item": canon}]}]
    if faqs_g:
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs_g]})
    body = f'''
<section class="phero phero--guide">
  <canvas class="net" aria-hidden="true"></canvas>
  <div class="phero__inner">
    <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="guides/">Guides</a></nav>
    <h1 class="reveal">{e(g["title"])}</h1>
    <p class="reveal">{e(g["description"])}</p>
    <p class="guide-meta reveal">Amazioo team · {e(g["date"])} · {g["minutes"]} min read</p>
  </div>
</section>
<section class="section guide-body">
  <article class="wrap wrap--narrow prose">{g["html"]}</article>
</section>
{faq_html}
{f'<section class="section services sd-related"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">How we can help</span><h2>Let us handle it for you</h2></div><div class="svc-grid">{svc_cards}</div></div></section>' if svc_cards else ""}
{f'<section class="section guides-rel"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">More guides</span><h2>Keep reading</h2></div><div class="guide-grid">{guide_links(more, "guides/")}</div></div></section>' if more else ""}
<section class="section cta-band">
  <div class="wrap cta-band__inner reveal">
    <div><span class="eyebrow eyebrow--dark">Need a hand?</span><h2>Talk to Amazioo for free.</h2><p>Tell us where you are stuck. We'll reply with honest advice and a clear price.</p></div>
    <a href="contact.html" class="btn btn--light">Get a free quote</a>
  </div>
</section>
{"".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in schema)}
'''
    (ROOT / "guides" / f'{g["slug"]}.html').write_text(render(g["title"] + " | Amazioo", g["description"], canon, body, "page-guide"))
if GUIDES:
    URLS.append((BASE + "/guides/", "0.5"))
    body = f'''
<section class="phero"><canvas class="net" aria-hidden="true"></canvas><div class="phero__inner">
  <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span>Guides</span></nav>
  <h1 class="reveal">Ecommerce guides</h1>
  <p class="reveal">Practical answers for Amazon, marketplace, company and tax questions, from the Amazioo team.</p>
</div></section>
<section class="section guides-rel"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">All guides</span><h2>Answers to the questions sellers ask us most</h2><p>Each guide explains one problem step by step: what it means, what to do, and the mistakes to avoid. Written by the Amazioo team for sellers in the USA, the UK and Pakistan.</p></div><div class="guide-grid">{guide_links(GUIDES, "guides/")}</div></div></section>
'''
    (ROOT / "guides" / "index.html").write_text(render("Ecommerce Guides for Amazon & Online Sellers | Amazioo", "Practical guides on Amazon accounts, marketplaces, US LLC and UK LTD, tax and 3PL from the Amazioo team.", BASE + "/guides/", body, "page-guide"))
print("guides:", len(GUIDES))

# ---------- sitemap + robots ----------
import datetime
today = datetime.date.today().isoformat()
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, pr in URLS:
    if u.endswith("/404.html"): continue
    sm.append(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>")
sm.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n")
llms = ["# Amazioo Limited", "", "> Amazioo Limited helps ecommerce sellers in the USA, the UK and Pakistan: Amazon account management, brand approval and reinstatement, Walmart, Shopify, eBay, Etsy and TikTok Shop, trademark, US LLC and UK LTD formation, banking, US and UK tax, 3PL in the UK, USA, UAE and Germany, and AI automation. Founder and CEO: Umar Farooq. Contact: info@amazioo.com, +1 307-207-6782, WhatsApp https://wa.me/13072076782.", "", "## Main pages", f"- [Home]({BASE}/): overview of all services", f"- [About]({BASE}/about.html): company story, founder and values", f"- [All services]({BASE}/services.html): the full list of {len(all_services)} services", f"- [Contact and quote]({BASE}/contact.html): offices and quote form", ""]
for c in data["categories"]:
    llms.append(f"## {c['title']}")
    for sv in c["services"]:
        llms.append(f"- [{sv['title']}]({BASE}/services/{sv['id']}.html): {sv['desc']}")
    llms.append("")
if GUIDES:
    llms.append("## Guides")
    for g in GUIDES:
        llms.append(f"- [{g['title']}]({BASE}/guides/{g['slug']}.html): {g['description']}")
    llms.append("")
(ROOT / "llms.txt").write_text("\n".join(llms))
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {BASE}/sitemap.xml\n")
print("sitemap urls:", len(URLS))
