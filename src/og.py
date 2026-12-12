# Image generator for Amazioo: share images (Open Graph, 1200x630) and step diagrams (SVG) for blog posts.
# Output is deterministic and cached by input hash, so unchanged images are not rewritten.
import hashlib, json, html
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).parent
F_BOLD = str(HERE / "fonts" / "InterDisplay-ExtraBold.otf")
F_MED = str(HERE / "fonts" / "Inter-Medium.otf")
F_MONO = str(HERE / "fonts" / "DejaVuSansMono.ttf")
CACHE_FILE = HERE / ".og-cache.json"
W, H = 1200, 630
NIGHT = (7, 7, 15)
SKY = (91, 184, 232)

def _hex(c):
    c = c.lstrip("#"); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))

_cache = json.loads(CACHE_FILE.read_text()) if CACHE_FILE.exists() else {}
def save_cache():
    CACHE_FILE.write_text(json.dumps(_cache, indent=0, sort_keys=True))

def _wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

_logo = None
def _get_logo(root):
    global _logo
    if _logo is None:
        _logo = Image.open(root / "assets" / "logo-icon.png").convert("RGBA").resize((54, 54), Image.LANCZOS)
    return _logo

def make_og(root, out_rel, title, label, glyph, color, tag="amazioo.com"):
    """Write a 1200x630 JPEG share image to root/out_rel. Returns out_rel."""
    key = hashlib.sha1(json.dumps([title, label, glyph, color, tag, 4]).encode()).hexdigest()
    out = root / out_rel
    if _cache.get(out_rel) == key and out.exists(): return out_rel
    col = _hex(color)
    img = Image.new("RGB", (W, H), NIGHT)
    # glow
    glow = Image.new("RGB", (W, H), NIGHT)
    gd = ImageDraw.Draw(glow)
    gd.ellipse((W - 560, -300, W + 260, 420), fill=tuple(int(c * .55) for c in col))
    gd.ellipse((-260, H - 160, 420, H + 360), fill=tuple(int(c * .28) for c in col))
    img = glow.filter(ImageFilter.GaussianBlur(150))
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, W, 40): d.line([(x, 0), (x, H)], fill=(255, 255, 255, 12))
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill=(255, 255, 255, 12))
    # outlined glyph
    gsize = 240 if len(glyph) <= 3 else 190
    gf = ImageFont.truetype(F_BOLD, gsize)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    gw = ld.textlength(glyph, font=gf)
    ld.text((W - gw - 48, H - gsize - 30), glyph, font=gf, fill=(0, 0, 0, 0), stroke_width=3, stroke_fill=col + (170,))
    img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")
    # label pill
    mf = ImageFont.truetype(F_MONO, 22)
    lab = label.upper()
    lw = d.textlength(lab, font=mf)
    d.rounded_rectangle((64, 64, 64 + lw + 40, 64 + 46), radius=23, fill=(255, 255, 255, 14), outline=col + (200,), width=2)
    d.text((84, 75), lab, font=mf, fill=(255, 255, 255, 235))
    # title
    size = 74
    while True:
        tf = ImageFont.truetype(F_BOLD, size)
        lines = _wrap(d, title, tf, W - 64 - 300 if size > 60 else W - 64 - 200)
        if len(lines) <= 3 or size <= 46: break
        size -= 4
    lines = lines[:4]
    y = 150
    for ln in lines:
        d.text((64, y), ln, font=tf, fill=(255, 255, 255, 255))
        y += int(size * 1.12)
    # brand row
    logo = _get_logo(root)
    img.paste(logo, (64, H - 64 - 54), logo)
    bf = ImageFont.truetype(F_BOLD, 38)
    d.text((130, H - 64 - 48), "amazioo", font=bf, fill=(255, 255, 255, 255))
    dot_x = 130 + d.textlength("amazioo", font=bf)
    d.text((dot_x, H - 64 - 48), ".", font=bf, fill=SKY + (255,))
    tf2 = ImageFont.truetype(F_MED, 24)
    d.text((dot_x + 30, H - 64 - 38), tag, font=tf2, fill=(255, 255, 255, 150))
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "JPEG", quality=84, progressive=True)
    _cache[out_rel] = key
    return out_rel

def steps_svg(title, steps, color):
    """Vertical roadmap diagram as an SVG string. steps: list of short strings."""
    e = lambda s: html.escape(s, quote=True)
    row, top, w = 78, 92, 760
    h = top + row * len(steps) + 40
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t">',
             f'<title id="t">{e(title)}</title>',
             f'<rect width="{w}" height="{h}" rx="28" fill="#07070f"/>',
             f'<defs><radialGradient id="g" cx="90%" cy="0%" r="70%"><stop offset="0" stop-color="{color}" stop-opacity=".45"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
             f'<pattern id="p" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#fff" stroke-opacity=".05"/></pattern></defs>',
             f'<rect width="{w}" height="{h}" rx="28" fill="url(#p)"/><rect width="{w}" height="{h}" rx="28" fill="url(#g)"/>',
             f'<text x="40" y="52" font-family="JetBrains Mono,DejaVu Sans Mono,monospace" font-size="14" letter-spacing="2" fill="{color}">THE STEPS AT A GLANCE</text>',
             f'<line x1="64" y1="{top + 22}" x2="64" y2="{top + row * (len(steps) - 1) + 22}" stroke="{color}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="4 6"/>']
    for i, s in enumerate(steps):
        y = top + row * i
        parts.append(f'<rect x="96" y="{y - 8}" width="{w - 136}" height="60" rx="16" fill="#ffffff" fill-opacity=".06" stroke="#ffffff" stroke-opacity=".12"/>')
        parts.append(f'<circle cx="64" cy="{y + 22}" r="20" fill="#07070f" stroke="{color}" stroke-width="2"/>')
        parts.append(f'<text x="64" y="{y + 28}" text-anchor="middle" font-family="Plus Jakarta Sans,Inter,Arial,sans-serif" font-weight="800" font-size="16" fill="#fff">{i + 1}</text>')
        parts.append(f'<text x="120" y="{y + 28}" font-family="Plus Jakarta Sans,Inter,Arial,sans-serif" font-weight="700" font-size="19" fill="#fff">{e(s)}</text>')
    parts.append(f'<text x="{w - 40}" y="{h - 18}" text-anchor="end" font-family="Plus Jakarta Sans,Inter,Arial,sans-serif" font-weight="800" font-size="16" fill="#fff" fill-opacity=".6">amazioo<tspan fill="#5BB8E8">.</tspan> blog</text>')
    parts.append("</svg>")
    return "\n".join(parts)

def make_service_card(root, out_rel, title, label, glyph, color, points):
    """1200x720 WebP visual for a service page: title, up to 4 included points, outlined glyph."""
    key = hashlib.sha1(json.dumps(["card", title, label, glyph, color, points, 2]).encode()).hexdigest()
    out = root / out_rel
    if _cache.get(out_rel) == key and out.exists(): return out_rel
    CW, CH = 1200, 720
    col = _hex(color)
    glow = Image.new("RGB", (CW, CH), NIGHT)
    gd = ImageDraw.Draw(glow)
    gd.ellipse((CW - 560, -320, CW + 260, 440), fill=tuple(int(c * .55) for c in col))
    gd.ellipse((-300, CH - 180, 420, CH + 380), fill=tuple(int(c * .25) for c in col))
    img = glow.filter(ImageFilter.GaussianBlur(150)).convert("RGBA")
    layer = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for x in range(0, CW, 40): d.line([(x, 0), (x, CH)], fill=(255, 255, 255, 12))
    for y in range(0, CH, 40): d.line([(0, y), (CW, y)], fill=(255, 255, 255, 12))
    gsize = 250 if len(glyph) <= 3 else 200
    gf = ImageFont.truetype(F_BOLD, gsize)
    gw = d.textlength(glyph, font=gf)
    d.text((CW - gw - 50, CH - gsize - 40), glyph, font=gf, fill=(0, 0, 0, 0), stroke_width=3, stroke_fill=col + (150,))
    mf = ImageFont.truetype(F_MONO, 22)
    lab = label.upper()
    lw = d.textlength(lab, font=mf)
    d.rounded_rectangle((64, 60, 64 + lw + 40, 106), radius=23, fill=(255, 255, 255, 14), outline=col + (200,), width=2)
    d.text((84, 71), lab, font=mf, fill=(255, 255, 255, 235))
    tf = ImageFont.truetype(F_BOLD, 60)
    tl = _wrap(d, title, tf, CW - 128)[:2]
    y = 140
    for ln in tl:
        d.text((64, y), ln, font=tf, fill=(255, 255, 255, 255)); y += 68
    pf = ImageFont.truetype(F_MED, 30)
    y += 34
    for pt in points[:4]:
        lines = _wrap(d, pt, pf, CW - 64 - 70 - 260)[:2]
        d.ellipse((64, y + 2, 64 + 36, y + 38), outline=col + (255,), width=3)
        d.line([(74, y + 21), (80, y + 28), (92, y + 13)], fill=col + (255,), width=4)
        for ln in lines:
            d.text((120, y), ln, font=pf, fill=(255, 255, 255, 225)); y += 38
        y += 22
    logo = _get_logo(root).resize((44, 44), Image.LANCZOS)
    bf = ImageFont.truetype(F_BOLD, 32)
    d.text((118, CH - 60 - 40), "amazioo", font=bf, fill=(255, 255, 255, 255))
    dx = 118 + d.textlength("amazioo", font=bf)
    d.text((dx, CH - 60 - 40), ".", font=bf, fill=SKY + (255,))
    img = Image.alpha_composite(img, layer)
    img.alpha_composite(logo, (64, CH - 60 - 44))
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, "WEBP", quality=80, method=4)
    _cache[out_rel] = key
    return out_rel
