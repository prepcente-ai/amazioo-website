# Blog (blog.amazioo.com) helpers and page builder.
# Run with exec() inside build.py, so it uses build.py globals: e, json, _re, ROOT, SRC, GUIDES, svc_by_id, card,
# num_of, head, header, footer, footer_services, footer_blog, VER, kb_json, CONFIG, BLOG_BASE, BLOG_URL.
# Helpers are defined first (service pages use blog_cards); build_blog_pages() writes the blog later in build.py.
import shutil as _sh

BLOG_TOPICS = {
    "amazon-account": {"name": "Amazon account health", "short": "Account health", "color": "#7B86F0", "glyph": "POA", "main": "account-reinstatement",
                       "services": ["account-reinstatement", "section-3"],
                       "blurb": "Suspensions, deactivations, appeals and plans of action: what Amazon wants and how to get your account back."},
    "selling-on-amazon": {"name": "Selling on Amazon", "short": "Selling on Amazon", "color": "#5BB8E8", "glyph": "FBA", "main": "brand-approval",
                          "services": ["brand-approval", "amazon-wholesale", "amazon-private-label", "amazon-online-arbitrage", "amazon-ppc", "listing-optimization"],
                          "blurb": "Ungating, wholesale, private label, listings and PPC: how to grow a profitable Amazon business."},
    "company-formation": {"name": "US LLC and UK LTD", "short": "US LLC & UK LTD", "color": "#4C8FE0", "glyph": "LLC", "main": "us-llc",
                          "services": ["us-llc", "uk-ltd", "bank-account", "physical-bank-account", "company-id-verification", "us-address", "paypal"],
                          "blurb": "Forming a US or UK company from abroad, getting an EIN, opening bank accounts and staying compliant."},
    "tax": {"name": "Tax and compliance", "short": "Tax", "color": "#38B2A6", "glyph": "VAT", "main": "uk-vat",
            "services": ["uk-vat", "irs-tax-filing", "sales-tax"],
            "blurb": "UK VAT, US sales tax and IRS filings for ecommerce sellers, in plain words."},
    "trademark": {"name": "Trademark and brand", "short": "Trademark", "color": "#9A8CFF", "glyph": "TM", "main": "trademark-registration",
                  "services": ["trademark-registration", "brand-registration"],
                  "blurb": "Protecting your brand: trademarks, Amazon Brand Registry and what they unlock."},
    "marketplaces": {"name": "Walmart and other marketplaces", "short": "Marketplaces", "color": "#E0A458", "glyph": "WMT", "main": "walmart",
                     "services": ["walmart", "ebay", "etsy", "shopify", "tiktok-shop", "woocommerce"],
                     "blurb": "Walmart, Shopify, eBay, Etsy and TikTok Shop: selling beyond Amazon."},
}
BLOG_TOPICS = {k: v for k, v in BLOG_TOPICS.items()}
_svc_topic = {sid: tid for tid, t in BLOG_TOPICS.items() for sid in t["services"]}
POPULAR = ["us-llc", "uk-ltd", "trademark-registration", "account-reinstatement", "brand-approval", "amazon-wholesale"]

def topic_desc(b):
    # Meta description 120-158 chars (Ahrefs: "too short" under ~110)
    for suf in (" Free, practical guides from Amazioo for Amazon and ecommerce sellers in the US and UK.", " Free, practical guides from Amazioo for Amazon and online sellers.", " Practical guides from Amazioo."):
        if len(b) < 120 and len(b + suf) <= 158: return b + suf
    return b

def post_topic(g):
    if g.get("topic") in BLOG_TOPICS: return g["topic"]
    for sid in g.get("services", []):
        if sid in _svc_topic: return _svc_topic[sid]
    return "selling-on-amazon"
for _g in GUIDES:
    _g["tid"] = post_topic(_g)
    _g["url"] = f'{BLOG_BASE}/{_g["slug"]}.html'

def fmt_date(d):
    import datetime as _dt
    try: return _dt.date.fromisoformat(d).strftime("%-d %b %Y")
    except Exception: return d

def cover(g, big=False):
    t = BLOG_TOPICS[g["tid"]]
    glyph = g.get("glyph") or t["glyph"]
    return (f'<div class="bcover{" bcover--big" if big else ""}" style="--tc:{t["color"]}" aria-hidden="true">'
            f'<span class="bcover__tag">{e(t["short"])}</span><span class="bcover__glyph">{e(glyph)}</span>'
            f'<span class="bcover__brand">amazioo<b>.</b> blog</span></div>')

def post_card(g, extra=""):
    t = BLOG_TOPICS[g["tid"]]
    txt = (g["title"] + " " + g["description"] + " " + g.get("keyword", "") + " " + t["name"]).lower()
    return (f'<a class="bpost reveal{extra}" href="{g["url"]}" data-topic="{g["tid"]}" data-text="{e(txt)}">{cover(g)}'
            f'<div class="bpost__body"><span class="bpost__meta"><i style="background:{t["color"]}"></i>{e(t["short"])} · {g["minutes"]} min read</span>'
            f'<h3>{e(g["title"])}</h3><p>{e(g["description"])}</p><span class="bpost__go">Read article <span aria-hidden="true">→</span></span></div></a>')

def blog_cards(items):
    return "".join(post_card(g) for g in items)

def to_blog(html_text):
    t = _re.sub(r'href="(?:\.\./|/)?guides/(?:index\.html)?"', f'href="{BLOG_URL}"', html_text)
    t = _re.sub(r'href="(?:\.\./|/)?guides/([^"]+)"', lambda m: f'href="{BLOG_BASE}/{m.group(1)}"', t)
    t = t.replace('href="index.html"', 'href="https://amazioo.com/"')
    return _re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/|data:)', r'\1="https://amazioo.com/', t)

def blog_render(title, desc, canon, body, cls="page-blog", noindex=False, og_type="website", og_img=None):
    out = head.replace("{{TITLE}}", e(title)).replace("{{DESCRIPTION}}", e(desc)).replace("{{BODY_CLASS}}", "page-guide page-blog " + cls).replace("{{CANONICAL}}", canon)
    hdr = header.replace('      <a href="contact.html" data-page="contact">Contact</a>', f'      <a href="{BLOG_URL}" aria-current="page">Blog</a>\n      <a href="contact.html" data-page="contact">Contact</a>', 1)
    hdr = hdr.replace('    <a href="contact.html">Contact</a>', f'    <a href="{BLOG_URL}">Blog</a>\n    <a href="contact.html">Contact</a>', 1)
    hdr = hdr.replace('<span>amazioo<b>.</b></span>', '<span>amazioo<b>.</b></span><span class="nav__blogtag">Blog</span>', 1)
    out += '<div class="bprogress" aria-hidden="true"><span></span></div>' + hdr + body + footer
    for k, v in {"FOOTER_SERVICES": footer_services, "FOOTER_BLOG_COL": f'<div><h2 class="footer__h">Latest articles</h2><ul class="footer__blog">{footer_blog}</ul></div>', "VER": VER, "KB_JSON": kb_json, "LOG_URL": CONFIG.get("log_url", ""), "GA_ID": CONFIG.get("ga_id", "")}.items():
        out = out.replace("{{" + k + "}}", v)
    out = out.replace("</body>", f'<script src="https://amazioo.com/js/blog.js?v={VER}" defer></script>\n</body>', 1)
    if noindex: out = _re.sub(r'<meta name="robots"[^>]*>', '<meta name="robots" content="noindex">', out)
    if og_img: out = out.replace(OG_DEFAULT, f'content="{og_img}"')
    if og_type != "website": out = out.replace('<meta property="og:type" content="website">', f'<meta property="og:type" content="{og_type}">')
    return to_blog(out).replace("{{ROOT}}", "https://amazioo.com/")

def _slugify(s):
    return _re.sub(r"[^a-z0-9]+", "-", _re.sub(r"<[^>]+>", "", s).lower()).strip("-")[:60]

def svc_box(sid):
    s, c = svc_by_id[sid]
    return (f'<aside class="bsvc-box"><span class="eyebrow">Need this done for you?</span><h3>{e(s["title"])}</h3><p>{e(s["desc"])}</p>'
            f'<div class="bsvc-box__ctas"><a class="btn btn--dark btn--sm" href="contact.html?service={e(sid)}">Get a free quote</a>'
            f'<a class="btn btn--ghost btn--sm" href="https://wa.me/13072076782?text={e("Hi Amazioo, I read your article and need help with " + s["title"])}" target="_blank" rel="noopener">WhatsApp us</a>'
            f'<a class="bsvc-box__more" href="services/{e(sid)}.html">See the service →</a></div></aside>')

ABOUT_BOX = ('<section class="babout reveal"><img src="assets/umar-farooq-2-sq.jpg" alt="Umar Farooq, Founder and CEO of Amazioo Limited" width="96" height="96" loading="lazy">'
             '<div><span class="eyebrow">Written by the Amazioo team</span><h3>Amazioo Limited</h3>'
             '<p>Amazioo helps ecommerce sellers in the USA, the UK and Pakistan with Amazon accounts, brand approvals, US LLC and UK LTD formation, trademarks, tax and marketplaces. '
             'The company was founded by Umar Farooq, Founder and CEO, more than six years ago.</p>'
             '<div class="babout__links"><a href="about.html">About Amazioo</a><a href="https://www.linkedin.com/in/umar-farooq-685153454/" target="_blank" rel="noopener">Umar Farooq on LinkedIn</a>'
             '<a href="contact.html?service=one-to-one-call">Book a free call</a></div></div></section>')

def cta_band(title="Stuck on something? Talk to Amazioo for free.", text="Tell us where you are stuck. We reply with honest advice and a clear price, usually the same day."):
    return f'''<section class="section cta-band"><div class="wrap cta-band__inner reveal"><div><span class="eyebrow eyebrow--dark">Need a hand?</span><h2>{e(title)}</h2><p>{e(text)}</p></div>
<div class="bcta-btns"><a href="contact.html" class="btn btn--light">Get a free quote</a><a href="https://wa.me/13072076782" target="_blank" rel="noopener" class="btn btn--outline-light">WhatsApp us</a></div></div></section>'''

def chips(active=None):
    out = [f'<a class="bchip{" is-on" if active is None else ""}" href="{BLOG_URL}" data-filter="all">All posts</a>']
    for tid, t in BLOG_TOPICS.items():
        if not any(g["tid"] == tid for g in GUIDES): continue
        out.append(f'<a class="bchip{" is-on" if active == tid else ""}" href="{BLOG_BASE}/topics/{tid}.html" data-filter="{tid}"><i style="background:{t["color"]}"></i>{e(t["short"])}</a>')
    return "".join(out)

def build_blog_pages():
    global BLOG_DIR, BLOG_URLS
    _sh.rmtree(ROOT / "guides", ignore_errors=True)
    BLOG_DIR = ROOT / "blog"
    BLOG_DIR.mkdir(exist_ok=True)
    for _p in BLOG_DIR.iterdir():
        if _p.name in ("og", "img"): continue
        _sh.rmtree(_p) if _p.is_dir() else _p.unlink()
    (BLOG_DIR / "topics").mkdir(parents=True)
    (BLOG_DIR / "img").mkdir(exist_ok=True)
    BLOG_URLS = [(BLOG_URL, "1.0")]
    if not GUIDES: return
    used = [tid for tid in BLOG_TOPICS if any(g["tid"] == tid for g in GUIDES)]

    # ----- home -----
    feat, rest = GUIDES[0], GUIDES[1:]
    ft = BLOG_TOPICS[feat["tid"]]
    topic_tiles = "".join(
        f'<a class="btopic reveal" href="{BLOG_BASE}/topics/{tid}.html" style="--tc:{BLOG_TOPICS[tid]["color"]}"><span class="btopic__glyph">{e(BLOG_TOPICS[tid]["glyph"])}</span>'
        f'<h3>{e(BLOG_TOPICS[tid]["name"])}</h3><p>{e(BLOG_TOPICS[tid]["blurb"])}</p><span class="btopic__n">{sum(1 for g in GUIDES if g["tid"] == tid)} article{"s" if sum(1 for g in GUIDES if g["tid"] == tid) != 1 else ""} →</span></a>'
        for tid in used)
    popular = "".join(card(svc_by_id[x][0], svc_by_id[x][1], num_of[x]) for x in POPULAR if x in svc_by_id)
    body = f'''
<section class="phero bhero"><canvas class="net" aria-hidden="true"></canvas><div class="phero__inner">
  <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="index.html">amazioo.com</a><span>/</span><span>Blog</span></nav>
  <h1 class="reveal">The Amazioo <span class="grad">Blog</span></h1>
  <p class="reveal">Plain answers for Amazon sellers and online founders: account health, brand approval, US LLC and UK LTD, trademarks, tax and marketplaces.</p>
  <form class="bsearch reveal" role="search" onsubmit="return false"><label class="sr-only" for="bq">Search the blog</label>
    <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M20 20l-4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
    <input id="bq" type="search" placeholder="Search articles, e.g. reinstatement, EIN, VAT" autocomplete="off"></form>
</div></section>
<div class="bchips-wrap"><div class="wrap bchips" role="tablist" aria-label="Topics">{chips()}</div></div>
<section class="section bfeat-sec"><div class="wrap">
  <a class="bfeat reveal" href="{feat["url"]}">{cover(feat, big=True)}<div class="bfeat__body"><span class="eyebrow">Latest article</span>
    <span class="bpost__meta"><i style="background:{ft["color"]}"></i>{e(ft["short"])} · {fmt_date(feat["date"])} · {feat["minutes"]} min read</span>
    <h2>{e(feat["title"])}</h2><p>{e(feat["description"])}</p><span class="btn btn--dark btn--sm">Read the article →</span></div></a>
</div></section>
<section class="section bgrid-sec"><div class="wrap">
  <div class="bgrid-head"><div><span class="eyebrow">All articles</span><h2>Answers to the questions sellers ask us most</h2></div><p class="bcount" aria-live="polite"><b id="bcount">{len(GUIDES)}</b> articles</p></div>
  <div class="bgrid" id="bgrid">{blog_cards(GUIDES)}</div>
  <p class="bempty" id="bempty" hidden>No article matches that yet. Ask us on <a href="https://wa.me/13072076782" target="_blank" rel="noopener">WhatsApp</a> and we will answer, and maybe write about it next.</p>
</div></section>
<section class="section btopics-sec"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Browse by topic</span><h2>Pick what you are working on</h2></div><div class="btopics">{topic_tiles}</div></div></section>
<section class="section services bpop-sec"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Rather have it done for you?</span><h2>Popular Amazioo services</h2><p>Everything we write about, we also do for clients every week.</p></div><div class="svc-grid">{popular}</div>
<div class="center-cta"><a class="btn btn--dark" href="services.html">See all services</a></div></div></section>
{cta_band()}
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "Blog", "name": "The Amazioo Blog", "url": BLOG_URL, "publisher": {"@type": "Organization", "name": "Amazioo Limited", "url": "https://amazioo.com/"}, "blogPost": [{"@type": "BlogPosting", "headline": g["title"], "url": g["url"], "datePublished": g["date"]} for g in GUIDES]})}</script>
'''
    (BLOG_DIR / "index.html").write_text(blog_render("Amazioo Blog: Amazon, US LLC, UK LTD and Trademark Guides",
        "Practical articles from Amazioo on Amazon account health, brand approval, US LLC and UK LTD formation, trademarks, tax and marketplaces.", BLOG_URL, body, "page-blog-home",
        og_img=BLOG_BASE + "/" + OG.make_og(ROOT, "blog/og/home.jpg", "Plain answers for Amazon sellers and online founders", "The Amazioo Blog", "BLOG", "#5BB8E8", "blog.amazioo.com")[5:]))

    # ----- topic pages -----
    for tid in used:
        t = BLOG_TOPICS[tid]
        posts = [g for g in GUIDES if g["tid"] == tid]
        canon = f"{BLOG_BASE}/topics/{tid}.html"
        BLOG_URLS.append((canon, "0.6"))
        svcs = "".join(card(svc_by_id[x][0], svc_by_id[x][1], num_of[x]) for x in t["services"][:3] if x in svc_by_id)
        body = f'''
<section class="phero bhero bhero--topic" style="--tc:{t["color"]}"><canvas class="net" aria-hidden="true"></canvas><div class="phero__inner">
  <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="index.html">amazioo.com</a><span>/</span><a href="{BLOG_URL}">Blog</a><span>/</span><span>{e(t["name"])}</span></nav>
  <span class="btopic__glyph btopic__glyph--hero reveal">{e(t["glyph"])}</span>
  <h1 class="reveal">{e(t["name"])}</h1><p class="reveal">{e(t["blurb"])}</p>
</div></section>
<div class="bchips-wrap"><div class="wrap bchips">{chips(tid)}</div></div>
<section class="section bgrid-sec"><div class="wrap"><div class="bgrid">{blog_cards(posts)}</div></div></section>
<section class="section services bpop-sec"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">How we can help</span><h2>{e(t["name"])} services</h2></div><div class="svc-grid">{svcs}</div></div></section>
{cta_band()}
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Blog", "item": BLOG_URL}, {"@type": "ListItem", "position": 2, "name": t["name"], "item": canon}]})}</script>
'''
        (BLOG_DIR / "topics" / f"{tid}.html").write_text(blog_render(f'{t["name"]}: Articles | Amazioo Blog', topic_desc(t["blurb"]), canon, body, "page-blog-topic",
            og_img=BLOG_BASE + "/" + OG.make_og(ROOT, f"blog/og/topic-{tid}.jpg", t["name"], "Amazioo Blog topic", t["glyph"], t["color"], "blog.amazioo.com")[5:]))

    # ----- posts -----
    for g in GUIDES:
        t = BLOG_TOPICS[g["tid"]]
        canon = g["url"]
        BLOG_URLS.append((canon, "0.8"))
        html = g["html"]
        toc = []
        def _h2(m):
            sid = _slugify(m.group(1)) or f"s{len(toc)+1}"
            toc.append((sid, _re.sub(r"<[^>]+>", "", m.group(1))))
            return f'<h2 id="{sid}">{m.group(1)}</h2>'
        html = _re.sub(r"<h2>(.*?)</h2>", _h2, html)
        og_url = BLOG_BASE + "/" + OG.make_og(ROOT, f'blog/og/{g["slug"]}.jpg', g["title"], t["short"], g.get("glyph") or t["glyph"], t["color"], "blog.amazioo.com")[5:]
        steps = [m.group(1).strip() for m in (_re.match(r"^(?:Step\s*)?\d+[.:]\s*(.+)$", txt) for _sid, txt in toc) if m]
        if len(steps) >= 3:
            (BLOG_DIR / "img" / f'{g["slug"]}-steps.svg').write_text(OG.steps_svg(g["title"] + ": the steps at a glance", steps, t["color"]))
            alt = g["title"] + ". The steps at a glance: " + "; ".join(f"{i+1}. {x}" for i, x in enumerate(steps))
            fig = (f'<figure class="bfig"><img src="{BLOG_BASE}/img/{g["slug"]}-steps.svg" alt="{e(alt)}" width="760" height="{92 + 78 * len(steps) + 40}" loading="lazy" decoding="async">'
                   f'<figcaption>The steps at a glance. Each one is explained below.</figcaption></figure>')
            i_h2 = html.find("<h2 ")
            html = html[:i_h2] + fig + html[i_h2:] if i_h2 > -1 else fig + html
        main_sid = next((x for x in g.get("services", []) if x in svc_by_id), t["main"])
        box = svc_box(main_sid)
        parts = html.split("<h2 ")
        if len(parts) >= 4: html = "<h2 ".join(parts[:3]) + box + "<h2 " + "<h2 ".join(parts[3:])
        else: html = html + box
        toc_html = "".join(f'<li><a href="#{sid}">{e(txt)}</a></li>' for sid, txt in toc)
        s_main = svc_by_id[main_sid][0]
        side = f'''<aside class="bside">
  {f'<nav class="btoc" aria-label="On this page"><span class="btoc__h">On this page</span><ol>{toc_html}</ol></nav>' if toc else ""}
  <div class="bside__svc" style="--tc:{t["color"]}"><span class="btopic__glyph">{e(t["glyph"])}</span><h3>{e(s_main["title"])}</h3><p>{e(s_main["desc"])}</p>
    <a class="btn btn--light btn--sm btn--block" href="contact.html?service={e(main_sid)}">Get a free quote</a>
    <a class="btn btn--outline-light btn--sm btn--block" href="https://wa.me/13072076782?text={e("Hi Amazioo, I need help with " + s_main["title"])}" target="_blank" rel="noopener">WhatsApp us</a></div>
</aside>'''
        faqs_g = g.get("faqs", [])
        faq_html = (f'<section class="section faq"><div class="wrap wrap--narrow"><div class="sec-head reveal"><span class="eyebrow">FAQ</span><h2>Common questions</h2></div><div class="faq__list">'
                    + "".join(f'<details class="reveal"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs_g) + '</div></div></section>') if faqs_g else ""
        svc_cards = "".join(card(svc_by_id[x][0], svc_by_id[x][1], num_of[x]) for x in g.get("services", []) if x in svc_by_id)
        same = [x for x in GUIDES if x is not g and x["tid"] == g["tid"]]
        more = (same + [x for x in GUIDES if x is not g and x not in same])[:3]
        upd = g.get("updated")
        schema = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": g["title"], "description": g["description"], "datePublished": g["date"], "dateModified": upd or g["date"],
                   "author": {"@type": "Organization", "name": "Amazioo Limited", "url": "https://amazioo.com/"},
                   "publisher": {"@type": "Organization", "name": "Amazioo Limited", "logo": {"@type": "ImageObject", "url": "https://amazioo.com/assets/favicon-512.png"}},
                   "mainEntityOfPage": canon, "inLanguage": "en", "articleSection": t["name"], "image": og_url},
                  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": 1, "name": "Blog", "item": BLOG_URL},
                      {"@type": "ListItem", "position": 2, "name": t["name"], "item": f"{BLOG_BASE}/topics/{g['tid']}.html"},
                      {"@type": "ListItem", "position": 3, "name": g["title"], "item": canon}]}]
        if faqs_g:
            schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs_g]})
        body = f'''
<section class="phero phero--guide bhero bhero--post" style="--tc:{t["color"]}"><canvas class="net" aria-hidden="true"></canvas><div class="phero__inner">
  <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{BLOG_URL}">Blog</a><span>/</span><a href="{BLOG_BASE}/topics/{g["tid"]}.html">{e(t["name"])}</a></nav>
  <h1 class="reveal">{e(g["title"])}</h1>
  <p class="reveal">{e(g["description"])}</p>
  <p class="bmeta reveal"><span>By the Amazioo team</span><span>{fmt_date(g["date"])}</span>{f"<span>Updated {fmt_date(upd)}</span>" if upd else ""}<span>{g["minutes"]} min read</span></p>
</div></section>
<section class="section bpost-sec"><div class="wrap bpost-layout">
  <article class="prose bprose">{html}{ABOUT_BOX}</article>
  {side}
</div></section>
{faq_html}
{f'<section class="section services sd-related"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">How we can help</span><h2>Let us handle it for you</h2></div><div class="svc-grid">{svc_cards}</div></div></section>' if svc_cards else ""}
{f'<section class="section bgrid-sec"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Keep reading</span><h2>More from the blog</h2></div><div class="bgrid">{blog_cards(more)}</div></div></section>' if more else ""}
{cta_band()}
{"".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in schema)}
'''
        (BLOG_DIR / f'{g["slug"]}.html').write_text(blog_render(g["title"] + (" | Amazioo Blog" if len(g["title"]) <= 50 else " | Amazioo"), g["description"], canon, body, "page-blog-post", og_type="article", og_img=og_url))

    # ----- 404 -----
    nf = f'''<section class="phero bhero"><canvas class="net" aria-hidden="true"></canvas><div class="phero__inner"><h1 class="reveal">This article took a wrong turn.</h1>
<p class="reveal">The page you asked for is not here. Try the latest articles below or go back to the blog.</p>
<p class="reveal" style="margin-top:28px;pointer-events:auto"><a class="btn btn--light" href="{BLOG_URL}">Blog home</a> <a class="btn btn--outline-light" href="index.html">amazioo.com</a></p></div></section>
<section class="section bgrid-sec"><div class="wrap"><div class="bgrid">{blog_cards(GUIDES[:6])}</div></div></section>'''
    (BLOG_DIR / "404.html").write_text(blog_render("Page not found | Amazioo Blog", "This page could not be found. Browse the latest Amazioo articles or go back to the blog home page.", BLOG_URL + "404.html", nf, noindex=True))
    print("blog pages:", len(BLOG_URLS))
