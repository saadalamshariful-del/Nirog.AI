#!/usr/bin/env python3
"""Builds every HTML page of the Bio Health Sciences preview from one set of layouts and data.
Edit the data blocks below (products, portal lists, strings), then run:  python3 tools/build.py
Square-bracketed text and yellow "Placeholder" boxes mark facts the company has not supplied yet."""
import json, pathlib, html, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
E = html.escape

# ----------------------------------------------------------------------------------------------
# DATA
# ----------------------------------------------------------------------------------------------
AREAS = [
    ("oncology", "Oncology", "Targeted and supportive cancer medicines, including tablets and injectables.", ""),
    ("cardiometabolic", "Cardiometabolic", "Medicines for diabetes, weight-related and heart conditions.", "g"),
    ("cns", "CNS", "Medicines for neurological and mental health conditions.", ""),
    ("dermatology", "Dermatology", "Topical and oral medicines for skin conditions.", "g"),
    ("biologics", "Biologics", "Biologic and peptide medicines, including pre-filled syringes.", ""),
]

# status: "available" (shown to partners), "pipeline" (never orderable anywhere)
PRODUCTS = {
    "osimo": dict(brand="Osimo", inn="Osimertinib", form="Film-coated tablets", strength="80 mg", pack="Bottle of 30 tablets",
                  area="oncology", img="osimo", status="available", rx="Prescription only",
                  alt="Osimo osimertinib 80 mg, white bottle of 30 tablets with the Bio Health Sciences label"),
    "xlimo-t": dict(brand="Xlimo-T", inn="Tirzepatide", form="Injection, pre-filled syringe", strength="5 mg/0.5 mL", pack="1 single-dose pre-filled syringe",
                    area="cardiometabolic", img="xlimo-t-box", status="available", rx="Prescription only",
                    alt="Xlimo-T tirzepatide 5 mg/0.5 mL carton, white with a green stripe and the Bio Health Sciences label",
                    img2="xlimo-t", alt2="Xlimo-T tirzepatide 5 mg/0.5 mL pre-filled syringe with the Bio Health Sciences label"),
    "xlimo-r": dict(brand="Xlimo-R", inn="Retatrutide", form="Injection, pre-filled syringe", strength="4 mg/0.5 mL", pack="1 single-dose pre-filled syringe",
                    area="cardiometabolic", img="xlimo-r", status="pipeline", rx="Investigational: not approved in any country",
                    alt="Xlimo-R retatrutide concept pack, silver carton with the Bio Health Sciences label",
                    img2="xlimo-r-purple", alt2="Xlimo-R retatrutide concept pack in a second colourway, white carton with a purple stripe"),
}

# Spanish product fields for the Paraguay portal (native-speaker and regulatory review needed)
PRODUCTS_ES = {
    "osimo": dict(form="Comprimidos recubiertos", pack="Frasco de 30 comprimidos", rx="Venta bajo receta",
                  alt="Osimo osimertinib 80 mg, frasco blanco de 30 comprimidos con la etiqueta de Bio Health Sciences"),
    "xlimo-t": dict(form="Inyección, jeringa prellenada", pack="1 jeringa prellenada de dosis única", rx="Venta bajo receta",
                    alt="Xlimo-T tirzepatida 5 mg/0,5 mL, caja blanca con franja verde y la etiqueta de Bio Health Sciences", inn="Tirzepatida", strength="5 mg/0,5 mL",
                    alt2="Xlimo-T tirzepatida 5 mg/0,5 mL, jeringa prellenada con la etiqueta de Bio Health Sciences"),
}
AREAS_ES = {"oncology": "Oncología", "cardiometabolic": "Cardiometabólico", "cns": "Sistema nervioso central", "dermatology": "Dermatología", "biologics": "Biológicos"}

# Which products each patient portal shows. Alam sets the final lists with Regulatory Affairs.
# Pipeline products are refused here even if listed.
PORTAL_PRODUCTS = {"us": ["osimo", "xlimo-t"], "py": ["osimo", "xlimo-t"]}

ICONS = {
    "send": '<path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4z"/>',
    "box": '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10 21h4"/>',
    "alert": '<path d="M12 3 2 21h20z"/><path d="M12 10v4M12 17.5v.5"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "qr": '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><path d="M14 14h3v3M21 14v7h-7"/>',
    "users": '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M17 4a4 4 0 0 1 0 8M22 21c0-3-2-5-4-6"/>',
    "file": '<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
    "route": '<circle cx="6" cy="19" r="3"/><circle cx="18" cy="5" r="3"/><path d="M9 19h6a4 4 0 0 0 0-8H9a4 4 0 0 1 0-8h6"/>',
    "play": '<path d="M7 4v16l13-8z" fill="currentColor"/>',
    "pill": '<rect x="2" y="8" width="20" height="8" rx="4"/><path d="M12 8v8"/>',
}
def icon(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'

def pic(name, alt, pre="", cls="", w=None, h=None, lazy=True):
    size = f' width="{w}" height="{h}"' if w else ""
    return (f'<picture><source srcset="{pre}img/{name}.webp" type="image/webp"><img{(" class=%s" % cls) if cls else ""} src="{pre}img/{name}.jpg" alt="{E(alt)}"'
            f'{size}{" loading=lazy decoding=async" if lazy else ""}></picture>')


MASCOT = "Plus"   # working name, from the cross it stands on; the company picks the final name
def mascot(pose, pre="", alt=None, cls="mascot", lang="en"):
    alt = alt if alt is not None else (f"{MASCOT}, the Bio Health Sciences mascot: a smiling green character with a plus-shaped tuft, a BHS badge and a courier bag, standing on the green and blue cross" if lang == "en"
           else f"{MASCOT}, la mascota de Bio Health Sciences: un personaje verde sonriente con un mechón en forma de cruz, una insignia BHS y un bolso de mensajero, de pie sobre la cruz verde y azul")
    return f'<picture class="{cls}"><source srcset="{pre}mascot/mascot-{pose}.webp" type="image/webp"><img src="{pre}mascot/mascot-{pose}.png" alt="{E(alt)}" width="600" height="600" loading="lazy" decoding="async"></picture>'

# ----------------------------------------------------------------------------------------------
# LAYOUT
# ----------------------------------------------------------------------------------------------
COMPANY_NAV = [("about.html", "About us"), ("portfolio.html", "Portfolio"), ("partners.html", "Partner with us"),
               ("stories.html", "Patient stories"), ("health-tech.html", "Health tech"), ("patients.html", "Patient access"), ("newsroom.html", "Newsroom")]

def head(title, desc, pre, lang="en", extra=""):
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#f4f7f6">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{pre}img/poster.jpg">
<meta name="robots" content="noindex">
<link rel="icon" type="image/png" href="{pre}img/logo-64.png">
<link rel="apple-touch-icon" href="{pre}img/logo-180.png">
<link rel="stylesheet" href="{pre}css/bhs.css">
<script>document.documentElement.classList.add('js')</script>
{extra}</head>
<body>'''

def nav_list(items, current, cta=None):
    li = "".join(f'<li><a href="{h}"{" aria-current=page" if h == current else ""}>{E(t)}</a></li>' for h, t in items)
    if cta: li += f'<li><a class="nav-cta" href="{cta[0]}">{E(cta[1])}</a></li>'
    return f"<ul>{li}</ul>"

def company_header(current, pre=""):
    items = [(pre + h, t) for h, t in COMPANY_NAV]
    cta = (pre + "partners.html#enquiry", "Contact business development")
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
  <a class="brand" href="{pre}index.html"><img src="{pre}img/logo-64.png" alt="" width="34" height="34"><span class="brand-name">Bio Health Sciences<small>Global wing of Bio Pharma Bangladesh</small></span></a>
  <nav class="nav nav-desktop" aria-label="Main">{nav_list(items, pre + current, cta)}</nav>
  <details class="nav nav-toggle"><summary>Menu</summary><nav aria-label="Main, small screens">{nav_list(items, pre + current, cta)}</nav></details>
</div></header>
<main id="main">'''

def company_footer(pre="", scripts=""):
    return f'''</main>
<footer class="site-footer"><div class="wrap">
  <div class="cols">
    <div>
      <a class="brand" href="{pre}index.html"><img src="{pre}img/logo-64.png" alt="" width="34" height="34"><span class="brand-name">Bio Health Sciences<small>Global wing of Bio Pharma Bangladesh</small></span></a>
      <p class="small" style="margin-top:var(--s4)">[Registered address, company registration number and licence numbers from the company]</p>
      <p><a class="adr-link" href="{pre}patients.html#report">Report a side effect</a></p>
    </div>
    <div><h2>Company</h2><ul><li><a href="{pre}about.html">About us</a></li><li><a href="{pre}about.html#quality">Quality</a></li><li><a href="{pre}stories.html">Patient stories</a></li><li><a href="{pre}health-tech.html">Health tech</a></li><li><a href="{pre}newsroom.html">Newsroom</a></li><li><a href="{pre}mascot.html">Our mascot</a></li><li><a href="{pre}privacy.html">Privacy</a></li></ul></div>
    <div><h2>Partners</h2><ul><li><a href="{pre}portfolio.html">Portfolio</a></li><li><a href="{pre}partners.html#models">Ways to partner</a></li><li><a href="{pre}partners.html#enquiry">Business enquiry</a></li></ul></div>
    <div><h2>Patient access</h2><ul><li><a href="{pre}us/index.html">United States portal</a></li><li><a href="{pre}py/index.html">Portal Paraguay</a></li><li><a href="{pre}patients.html">How named-patient access works</a></li><li><a href="{pre}b2b/index.html">Partner Portal</a></li><li><a href="{pre}healthtech/index.html">Health Tech site</a></li><li><a href="{pre}guides.html">Health guides</a></li></ul></div>
  </div>
  <p class="legal small">Preview build for internal review, not for publication. Every placeholder, product status, country rule and health text needs Regulatory, medical and legal (MLR) approval before launch. Product information on this site is for business partners and healthcare professionals; it is not advice for patients.</p>
</div></footer>
<script src="{pre}js/site.js" defer></script>
{scripts}</body>
</html>
'''

# Production address (domain from Alam, 16 Dec 2026).
SITE = "https://bhsplc.com"
LD = {}       # rel -> list of JSON-LD objects for that page
PAGES = []    # every page written, for the sitemap
ORG_ID = SITE + "/#organization"

def url(rel): return SITE + "/" + ("" if rel == "index.html" else rel.replace("index.html", ""))

def ld(rel, *objs): LD.setdefault(rel, []).extend(objs)

def seo_inject(rel, text):
    title = text.split("<title>", 1)[1].split("</title>", 1)[0]
    lang = 'es' if rel.startswith("py/") else 'en'
    tags = [f'<link rel="canonical" href="{url(rel)}">', f'<meta property="og:url" content="{url(rel)}">',
            '<meta property="og:type" content="website">', '<meta property="og:site_name" content="Bio Health Sciences">',
            f'<meta property="og:locale" content="{"es_PY" if lang == "es" else "en_US"}">', '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{title}">']
    if rel[:3] in ("us/", "py/"):
        tail = rel[3:]
        tags += [f'<link rel="alternate" hreflang="en" href="{url("us/" + tail)}">', f'<link rel="alternate" hreflang="es-PY" href="{url("py/" + tail)}">',
                 f'<link rel="alternate" hreflang="x-default" href="{url("us/" + tail)}">']
    # Preview: noindex stays until launch. At launch remove this line and open robots.txt.
    text = text.replace('<meta name="robots" content="noindex">', '<meta name="robots" content="noindex">\n' + "\n".join(tags), 1)
    text = text.replace(f'content="{"../" if "/" in rel else ""}img/poster.jpg"', f'content="{SITE}/img/poster.jpg"', 1).replace('content="/img/poster.jpg"', f'content="{SITE}/img/poster.jpg"', 1)
    objs = list(LD.get(rel, []))
    if rel not in ("index.html", "404.html"):
        crumbs = [("Home", "index.html")]
        if rel[:3] in ("us/", "py/"): crumbs.append(("Patient access", "patients.html")); crumbs.append((title.split(": ")[-1] if rel.endswith("index.html") else rel[:2].upper() + " portal", rel[:3] + "index.html"))
        if rel.startswith("press/"): crumbs.append(("Newsroom", "newsroom.html"))
        if not rel.endswith("/index.html"): crumbs.append((title.split(": ")[0], rel))
        objs.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": url(r)} for i, (n, r) in enumerate(crumbs)]})
    if objs:
        js = "\n".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in objs)
        text = text.replace("</head>", js + "\n</head>", 1)
    return text

def fix_headings(text):
    """Keep tags (the CSS keys on them) but give any heading that skips a level the next level up through aria-level."""
    prev = [0]
    def one(m):
        n = int(m.group(1))
        out = m.group(0)
        if prev[0] and n > prev[0] + 1 and "aria-level" not in m.group(2):
            out = f'<h{n}{m.group(2)} aria-level="{prev[0] + 1}">'; n = prev[0] + 1
        prev[0] = n
        return out
    return re.sub(r'<h([1-6])((?:\s[^>]*)?)>', one, text)

def fix_scroll_regions(text):
    """A table that scrolls sideways must be reachable by keyboard and named."""
    return re.sub(r'<div class="table-wrap"([^>]*)><table([^>]*)>(?:(<caption class="vh">([^<]*)</caption>))?', lambda m: (
        f'<div class="table-wrap"{m.group(1)} tabindex="0" role="region" aria-label="{m.group(4) or "Table"}"><table{m.group(2)}>' + (m.group(3) or "")), text)

def write(rel, text):
    text = fix_scroll_regions(fix_headings(text))
    text = seo_inject(rel, text)
    p = ROOT / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)
    if rel != "404.html": PAGES.append(rel)
    print("wrote", rel)

def write_seo_files():
    alt = lambda r: (f'\n    <xhtml:link rel="alternate" hreflang="en" href="{url("us/" + r[3:])}"/><xhtml:link rel="alternate" hreflang="es-PY" href="{url("py/" + r[3:])}"/>' if r[:3] in ("us/", "py/") else "")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    sm += "".join(f'  <url><loc>{url(r)}</loc><lastmod>2026-12-16</lastmod>{alt(r)}</url>\n' for r in PAGES) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sm)
    (ROOT / "robots.txt").write_text(f"""# PREVIEW: nothing may be crawled yet. At launch replace the two lines below with "User-agent: *" and "Allow: /",
# and decide whether AI search crawlers (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended) are welcome.
User-agent: *
Disallow: /

Sitemap: {SITE}/sitemap.xml
""")
    print("wrote sitemap.xml, robots.txt")

def slot(text, cls="slot"): return f'<div class="{cls}" role="note"><strong>Placeholder:</strong> {text}</div>'

def product_card(key, pre="", foot=None, lang="en"):
    p = dict(PRODUCTS[key]); area = dict((a[0], a[1]) for a in AREAS)[p["area"]]
    if lang == "es": p.update(PRODUCTS_ES.get(key, {})); area = AREAS_ES[p["area"]]
    tag = '<span class="tag tag-warn">Pipeline: not approved</span>' if p["status"] == "pipeline" else f'<span class="tag tag-info">{E(area)}</span>'
    foot = foot if foot is not None else f'<button class="btn btn-quiet" type="button" data-product="{key}">Product details</button>'
    return f'''<article class="product reveal" data-area="{p["area"]}{" pipeline" if p["status"] == "pipeline" else ""}">
  <div class="shot" data-tilt>{pic(p["img"], p["alt"], pre)}</div>
  <div class="body"><h3>{E(p["brand"])}</h3><p class="inn">{E(p["inn"])} {E(p["strength"])}</p>
    <p class="small muted" style="margin:0">{E(p["form"])}</p><div class="meta">{tag}<span class="tag">{E(p["rx"])}</span></div></div>
  <div class="foot">{foot}</div>
</article>'''

PRODUCT_DIALOG = '''<dialog id="product-dialog" aria-labelledby="pd-title">
  <div class="dlg-head"><h2 id="pd-title">Product</h2><button class="btn btn-quiet" type="button" data-close>Close</button></div>
  <div class="dlg-body"><div class="dlg-grid"><div class="figure" id="pd-figure"></div>
    <div><dl class="facts" id="pd-facts"></dl>
    <div class="slot" role="note" style="margin-top:var(--s4)"><strong>Placeholder:</strong> dossier format (CTD/eCTD), bioequivalence status, shelf life and registered markets, confirmed by Regulatory Affairs.</div>
    <div class="actions" id="pd-actions"></div></div></div></div>
</dialog>'''

def products_json():
    areas = {a[0]: a[1] for a in AREAS}
    data = {k: {**v, "areaName": areas[v["area"]]} for k, v in PRODUCTS.items()}
    return f'<script type="application/json" id="product-data">{json.dumps(data)}</script>'

ROUTE_MAP = '''<div class="map reveal" data-map>
  <svg viewBox="0 0 1000 500" role="img" aria-labelledby="map-t map-d">
    <title id="map-t">Routes from Bangladesh to the patient access portals</title>
    <desc id="map-d">Lines run from Dhaka, Bangladesh, to the United States and to Paraguay, the two countries with patient access portals in 2026.</desc>
    <g class="grid">{grid}</g>
    <path class="land" d="M110 120 Q190 70 300 100 L330 170 Q300 230 250 250 L220 300 Q180 250 150 210 Q100 170 110 120Z M300 280 Q360 270 380 320 L360 420 Q330 470 315 430 Q290 360 300 280Z M470 110 Q540 90 600 110 L590 170 Q560 190 520 180 Q480 160 470 110Z M480 200 Q560 190 590 230 L580 330 Q540 390 520 360 Q490 300 480 200Z M600 100 Q720 70 860 110 L870 180 Q800 230 730 220 Q680 250 640 210 Q600 170 600 100Z M800 330 Q860 320 880 350 Q860 390 810 380Z"/>
    <path class="route" d="M712 215 C 560 40, 330 40, 215 170" style="--len:700"/>
    <path class="route g" d="M712 215 C 640 420, 420 470, 330 370" style="--len:560"/>
    <circle class="pin home" cx="712" cy="215" r="8"/><text x="726" y="240">Dhaka, Bangladesh</text>
    <circle class="pin" cx="215" cy="170" r="8"/><text x="120" y="150">United States portal</text>
    <circle class="pin" cx="330" cy="370" r="8"/><text x="350" y="392">Paraguay portal</text>
  </svg>
  <p class="small muted" style="margin:var(--s3) 0 0">Schematic map, not to scale. Market and registration statuses appear here only once Regulatory Affairs confirms them.</p>
</div>'''.replace("{grid}", "".join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}"/>' for y in range(50, 500, 100)) + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="500"/>' for x in range(100, 1000, 100)))

STORIES = [  # fictional samples for the prototype; replace with real, consented stories before launch
    ("story-1", "A caregiver (fictional sample)", "A named-patient request, from the family's side."),
    ("story-2", "A treating physician (fictional sample)", "Sending a request and the documents behind it."),
    ("story-3", "A patient's routine (fictional sample)", "Dose and refill reminders that stay on the phone."),
]
FICTION = "Fictional sample for prototype, not a real patient"

def video_slots(n=3, pre=""):
    out = []
    for i, (f, who, line) in enumerate(STORIES[:n]):
        out.append(f'''<div class="story-card reveal"><div class="video-slot has-video" data-video="{pre}video/{f}.mp4" data-captions="{pre}video/{f}.vtt" data-title="{E(who)}: {E(FICTION)}">
  <img src="{pre}video/{f}.jpg" alt="" width="960" height="540" loading="lazy">
  <span class="video-badge">{E(FICTION)}</span>
  <div class="play-wrap"><div class="play">{icon("play")}</div></div>
  <button type="button" aria-label="Play video: {E(who)}, {E(FICTION).lower()}"></button></div>
  <h3>{E(who)}</h3><p class="muted">{E(line)} {E(FICTION)}; real stories need written consent and medical and legal review.</p></div>''')
    return "\n".join(out)

VIDEO_DIALOG = '''<dialog id="video-dialog" aria-labelledby="vd-title">
  <div class="dlg-head"><h2 id="vd-title">Patient story</h2><button class="btn btn-quiet" type="button" data-close>Close</button></div>
  <div class="dlg-body" id="vd-body"></div>
</dialog>'''

# ----------------------------------------------------------------------------------------------
# COMPANY PAGES
# ----------------------------------------------------------------------------------------------
HERO_EXTRA = '''<link rel="stylesheet" href="vendor/lenis/lenis.css">
<link rel="modulepreload" href="js/hero.min.js">
<link rel="preload" as="image" href="img/poster.webp" type="image/webp">
'''

def home():
    areas_chips = "".join(f'<li><a href="portfolio.html#{k}">{E(n)}</a></li>' for k, n, _, _ in AREAS)
    area_cards = "".join(f'<a class="card door area {c} reveal" href="portfolio.html#{k}"><h3>{E(n)}</h3><p class="muted">{E(d)}</p><span class="go">See {E(n.lower() if k != "cns" else "CNS")} products</span></a>' for k, n, d, c in AREAS)
    shelf = "".join(product_card(k) for k in ("osimo", "xlimo-t", "xlimo-r"))
    body = f'''
<section id="hero" class="hero" aria-label="Introduction">
  <div class="hero-stage">
    <div class="hero-media">
      {pic("poster", "A white medicine pot with its lid lifted off and capsules beside it", "", "poster", 960, 720, False).replace("<img", '<img fetchpriority="high"')}
      <canvas id="gl" aria-hidden="true"></canvas>
    </div>
    <div class="hero-progress" aria-hidden="true"><span>Scroll</span><span class="bar"><i></i></span></div>
    <div class="hero-copy"><div class="wrap"><div class="inner">
      <div class="step on" data-from="0" data-to="0.08">
        <span class="label">Bio Health Sciences</span>
        <h1>Quality generics for partners worldwide</h1>
        <p class="lede">The global wing of Bio Pharma Bangladesh, opened in 2026.</p>
        <div class="actions"><a class="btn btn-primary" href="partners.html">Partner with us</a><a class="btn btn-quiet" href="portfolio.html">See the portfolio</a></div>
      </div>
      <div class="step" data-from="0.08" data-to="0.40">
        <span class="label">Where we come from</span>
        <h2>Built on Bio Pharma Bangladesh</h2>
        <p>Bio Pharma has made medicines in Bangladesh since 1999, with six products tested for bioequivalence against originator brands.</p>
      </div>
      <div class="step" data-from="0.40" data-to="0.86">
        <span class="label">2026</span>
        <h2>The global wing opens</h2>
        <p>Bio Health Sciences brings Bio Pharma's generics to distributors, licensees, hospitals and named patients abroad.</p>
      </div>
      <div class="step" data-from="0.86" data-to="1.01">
        <span class="label">Five therapy areas</span>
        <h2>Choose where to start</h2>
        <p>Each area opens its products, with dossier and supply details for partners.</p>
        <ul class="areas">{areas_chips}</ul>
      </div>
    </div></div></div>
  </div>
</section>

<section class="section"><div class="wrap">
  <div class="section-head"><div><span class="label">Our sites</span><h2>Pick the door that fits you</h2></div>
    <p class="muted">Partners, patients and health systems each have their own site. Plus, our guide, points the way.</p></div>
  <div class="guide-line">{mascot("point", "", cls="mascot mascot-sm")}<p class="muted" style="margin:0">Not sure where to start? Business partners go to the Partner Portal, physicians and patients to Patient Access, and health systems to Health Tech.</p></div>
  <div class="grid-3">
    <a class="card door reveal" href="b2b/index.html"><span class="tag tag-info" style="justify-self:start">Distributors and business partners</span><h3>BHS Partner Portal</h3><p class="muted">Catalogue, dossiers, orders and tenders for distributors, licensees, contract manufacturers and institutions.</p><span class="go">Open the Partner Portal</span></a>
    <a class="card door reveal" href="patients.html"><span class="tag tag-ok" style="justify-self:start">Patients and physicians</span><h3>BHS Patient Access</h3><p class="muted">Our official named-patient access site, run from the United States, with a Spanish portal for Paraguay. Reminders, refills and order tracking.</p><span class="go">Open patient access</span></a>
    <a class="card door reveal" href="healthtech/index.html"><span class="tag" style="justify-self:start">Health systems</span><h3>BHS Health Tech</h3><p class="muted">Our health tech division's own site: Nirog.AI, clinician tools and patient tools.</p><span class="go">Open BHS Health Tech</span></a>
  </div>
</div></section>

<section class="section" id="areas"><div class="wrap">
  <div class="section-head"><div><span class="label">Therapy areas</span><h2>Generics across five areas of care</h2></div>
    <p class="muted">From targeted cancer tablets to peptide injections, each product comes with the documents partners need to register and supply it.</p></div>
  <div class="grid-4" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr))">{area_cards}</div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><div><span class="label">Portfolio</span><h2>From our shelf</h2></div>
    <p class="muted">A first look at the range. Every product page lists form, strength and pack, with dossier details for qualified partners.</p></div>
  <div class="shelf">{shelf}</div>
  <div class="actions"><a class="btn btn-primary" href="portfolio.html">See the full portfolio</a></div>
</div></section>

<section class="section"><div class="wrap split">
  <div><span class="label">Partnering</span><h2>Five ways to work with us</h2>
    <p class="muted">Most partnerships start with a confidentiality agreement and a dossier review. We answer every enquiry with a named contact.</p>
    <a class="btn btn-primary" href="partners.html#enquiry">Start a business enquiry</a></div>
  <ul class="module-list">
    <li class="reveal">{icon("box")}<div><h3>Distribution and registration</h3><p>We supply finished products and support the registration file in your market.</p></div></li>
    <li class="reveal">{icon("file")}<div><h3>Dossier licensing</h3><p>CTD dossiers licensed to partners who hold the marketing authorisation.</p></div></li>
    <li class="reveal">{icon("pill")}<div><h3>Contract manufacturing</h3><p>CDMO and CMO projects for partners who need a manufacturing site.</p></div></li>
    <li class="reveal">{icon("chart")}<div><h3>Tenders and institutions</h3><p>Hospital, government and NGO tenders, with documents prepared to each tender's rules.</p></div></li>
    <li class="reveal">{icon("users")}<div><h3>Named-patient programmes</h3><p>Supply to individual patients abroad when a physician requests it and the law allows it.</p></div></li>
  </ul>
</div></section>

<section class="section deep on-deep" id="story"><div class="wrap">
  <div class="section-head"><div><span class="label">Our story</span><h2>From Bangladesh to the world</h2></div>
    <p>Bio Health Sciences is the global wing of Bio Pharma Bangladesh. Dates in brackets wait for the company to confirm them.</p></div>
  <ol class="timeline">
    <li class="reveal"><span class="year">1999</span><h3>Bio Pharma Bangladesh begins</h3><p>Medicines for patients in Bangladesh and abroad, at prices people can afford.</p></li>
    <li class="reveal"><span class="year">[Year]</span><h3>Quality control laboratory</h3><p>Built to Good Laboratory Practice, with HPLC, gas chromatography and atomic absorption.</p></li>
    <li class="reveal"><span class="year">[Year]</span><h3>Bioequivalence for export</h3><p>Six products tested at a US-FDA-approved CRO against originator brands.</p></li>
    <li class="reveal now"><span class="year">2026</span><h3>Bio Health Sciences opens</h3><p>The global wing starts serving partners and named patients abroad, led by its own CEO, Monjurul Alam.</p></li>
  </ol>
  <div class="actions"><a class="btn btn-quiet" href="about.html">Read our story</a></div>
</div></section>

<section class="section" id="stories"><div class="wrap">
  <div class="section-head"><div><span class="label">Patient stories</span><h2>In their own words</h2></div>
    <p class="muted">The three clips below are fictional samples made for this prototype. Real stories will be filmed with consent, and each will be one person's experience, not a promise about a medicine.</p></div>
  <div class="grid-3" style="--deep-2:var(--deep)">{video_slots()}</div>
  <div class="actions"><a class="btn btn-quiet" href="stories.html">All patient stories</a></div>
</div></section>

<section class="section"><div class="wrap split">
  <div><span class="label">Patient access</span><h2>Portals in the United States and Paraguay</h2>
    <p class="muted">When a medicine is not available where a patient lives, their physician can ask us for it through a named-patient request, where the country's law allows.</p>
    <div class="actions"><a class="btn btn-primary" href="us/index.html">United States portal</a><a class="btn btn-quiet" href="py/index.html" hreflang="es">Portal Paraguay</a></div></div>
  {ROUTE_MAP}
</div></section>

<section class="section"><div class="wrap split">
  <div><span class="label">Health tech</span><h2>Software that follows the medicine</h2>
    <p class="muted">Nirog.AI links pack verification, side-effect reports and patient reminders, so a batch can be traced from the plant to the patient.</p>
    <a class="btn btn-quiet" href="health-tech.html">See health tech</a></div>
  <ul class="module-list">
    <li class="reveal">{icon("qr")}<div><h3>Verify a pack</h3><p>A code on each pack shows batch and expiry, and whether the batch has been recalled.</p></div></li>
    <li class="reveal">{icon("alert")}<div><h3>Report a side effect</h3><p>Reports reach pharmacovigilance from any page or app screen.</p></div></li>
    <li class="reveal">{icon("shield")}<div><h3>Decision support for clinicians</h3><p>Label sections and calculators that show their inputs and formulas.</p></div></li>
  </ul>
</div></section>

<section class="section" id="news"><div class="wrap split">
  <div><span class="label">Newsroom</span><h2>Latest from Bio Health Sciences</h2><p class="muted">Press releases, a media kit and contacts for journalists.</p><a class="btn btn-quiet" href="newsroom.html">Open the newsroom</a></div>
  <a class="card door reveal" href="press/2026-12-31-bhs-launch.html"><span class="tag tag-warn" style="justify-self:start">Draft, embargoed until 31 December 2026</span><h3>Bio Health Sciences launches as the global wing of Bio Pharma Bangladesh</h3><p class="muted">Generics for partners worldwide, with patient access portals in the United States and Paraguay.</p><span class="go">Read the release</span></a>
</div></section>

<section class="section" id="quality"><div class="wrap split">
  <div><span class="label">Quality</span><h2>Tested in our own laboratory</h2>
    <p class="muted">Bio Pharma's quality control laboratory follows Good Laboratory Practice, and its quality system reviews every failure, complaint and deviation.</p>
    <a class="btn btn-quiet" href="about.html#quality">See our quality record</a></div>
  <div class="grid-2">
    <div class="card reveal"><h3>Six bioequivalent products</h3><p class="muted">Studied at a US-FDA-approved CRO against the originator brands. Regulators in several countries have accepted these reports, the company states.</p></div>
    <div class="card reveal"><h3>Manufacturing controls</h3><p class="muted">Class 100 cleanroom, HVAC, a computerised building management system and a water treatment plant.</p></div>
    {slot("current GMP certificates and inspection outcomes, each with issuer and expiry date.")}
  </div>
</div></section>
{products_json()}
{PRODUCT_DIALOG}
{VIDEO_DIALOG}
'''
    write("index.html", head("Bio Health Sciences: quality generics for partners worldwide",
                             "Bio Health Sciences is the global wing of Bio Pharma Bangladesh, supplying generics in oncology, cardiometabolic, CNS, dermatology and biologics to partners worldwide.", "", extra=HERO_EXTRA)
          + company_header("index.html") + body + company_footer("", '<script type="module" src="js/hero.min.js"></script>\n'))

def about():
    body = f'''
<section class="page-head"><div class="wrap">
  <span class="label">About us</span><h1>The global wing of Bio Pharma Bangladesh</h1>
  <p class="lede">Bio Health Sciences was set up in 2026 to take Bio Pharma's generics to partners and patients outside Bangladesh.</p>
</div></section>
<section class="section" id="facts"><div class="wrap split">
  <div><span class="label">Fact sheet</span><h2>Bio Health Sciences at a glance</h2><p class="muted">Short, checked statements for journalists, partners and search tools. Last reviewed 16 December 2026.</p></div>
  <div class="panel"><dl class="facts">
    <dt>Company</dt><dd>Bio Health Sciences (BHS)</dd>
    <dt>What it is</dt><dd>The global wing of Bio Pharma Bangladesh, for export, licensing, contract manufacturing and named-patient access</dd>
    <dt>Started</dt><dd>2026</dd>
    <dt>Chief Executive Officer</dt><dd>Monjurul Alam</dd>
    <dt>Parent company</dt><dd>Biopharma Limited, Bangladesh, making medicines since 1999 (its website states)</dd>
    <dt>Therapy areas</dt><dd>Oncology, cardiometabolic, CNS, dermatology, biologics</dd>
    <dt>Patient access portals</dt><dd>United States (English) and Paraguay (Spanish)</dd>
    <dt>Health tech</dt><dd>Nirog.AI, in development</dd>
    <dt>Headquarters</dt><dd>[Address from the company]</dd>
    <dt>Media contact</dt><dd>[Name and email from the company]</dd>
  </dl></div>
</div></section>
<section class="section deep on-deep"><div class="wrap">
  <div class="section-head"><div><span class="label">Our story</span><h2>Milestones</h2></div><p>From the company's own website. Dates in brackets wait for the company to confirm them.</p></div>
  <ol class="timeline">
    <li><span class="year">1999</span><h3>Bio Pharma Bangladesh begins</h3><p>Health care products and quality medicine at affordable prices, locally and globally.</p></li>
    <li><span class="year">[Year]</span><h3>Quality control laboratory</h3><p>Equipped to Good Laboratory Practice guidelines.</p></li>
    <li><span class="year">[Year]</span><h3>Bioequivalence for export</h3><p>Six products studied at a US-FDA-approved CRO.</p></li>
    <li class="now"><span class="year">2026</span><h3>Bio Health Sciences opens</h3><p>Export, licensing, contract manufacturing and named-patient access under one global brand, led by CEO Monjurul Alam.</p></li>
  </ol>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">What we do</span><h2>Generics, supplied with the paperwork done</h2></div>
  <div><p>We focus on generics in oncology, cardiometabolic, CNS, dermatology and biologics. Partners get finished products, licensed dossiers or manufacturing capacity, and patients abroad can reach our medicines through their physician.</p>
  <p class="small muted">The parent company appears as Biopharma Limited on its own website. {slot("figures about Bio Pharma Bangladesh (employees, sites, products, markets), each confirmed by the company before it appears here.")}</p></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><div><span class="label">Leadership</span><h2>The people behind the global wing</h2></div><p class="muted">Photos and biographies supplied and approved by each person.</p></div>
  <div class="grid-4"><div class="card"><div class="slot-fig slot" role="note">[Photo]</div><h3 style="margin-top:var(--s4)">Monjurul Alam</h3><p class="muted small">Chief Executive Officer, Bio Health Sciences</p></div><div class="card"><div class="slot-fig slot" role="note">[Photo]</div><h3 style="margin-top:var(--s4)">Dr Lokiat Ullah</h3><p class="muted small">Managing Director and CEO, Biopharma Limited (parent company)</p></div>{"".join(f'<div class="card">{slot(f"leader {i}: photo, name, role and two-line biography")}</div>' for i in range(3, 5))}</div>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">Manufacturing</span><h2>Where our medicines are made</h2><p class="muted">Each site with its dosage forms and the inspections it has passed.</p></div>
  <figure style="margin:0"><div class="figure">{pic("hexpot-silver", "Concept artwork of a silver hexagonal medicine pot with the Bio Health Sciences green and blue wave label")}</div>
  <figcaption>Pack concept artwork. {slot("site photos and dosage forms for each manufacturing site.")}</figcaption></figure>
</div></section>
<section class="section" id="quality"><div class="wrap">
  <div class="section-head"><div><span class="label">Quality</span><h2>Our quality record</h2></div>
    <p class="muted">Taken from Bio Pharma's own quality control page, as the company states it. Regulatory Affairs confirms each line before launch.</p></div>
  <div class="grid-3">
    <div class="card"><h3>Quality control laboratory</h3><p class="muted">Equipped to Good Laboratory Practice guidelines, so product quality stays consistent.</p>
      <ul class="small"><li>High-performance liquid chromatography (HPLC)</li><li>Gas chromatography</li><li>Atomic absorption spectrophotometer</li><li>Particle analyser</li></ul></div>
    <div class="card"><h3>Plant and utilities</h3><p class="muted">Controls around the production areas.</p>
      <ul class="small"><li>Class 100 cleanroom</li><li>HVAC system</li><li>Computerised building management system</li><li>Water treatment plant</li><li>Research and development facilities</li></ul></div>
    <div class="card"><h3>Quality management system</h3><p class="muted">Reviews of failures, rejections, market complaints, deviations and non-compliances, with corrective and preventive actions, to keep the system consistent.</p></div>
  </div>
  <h3 style="margin-top:var(--s7)">Bioequivalence studies</h3>
  <p class="muted">Six products went through bioequivalence studies at a US-FDA-approved contract research organisation, compared with the originator brands. The company states that regulators in several countries have accepted these reports. [CRO name, study dates and accepting regulators to be confirmed]</p>
  <div class="table-wrap"><table><caption class="vh">Products studied for bioequivalence</caption><thead><tr><th scope="col">Bio Pharma product</th><th scope="col">Active ingredient</th><th scope="col">Compared with</th></tr></thead><tbody><tr><td>Maczith 500 tablet</td><td>Azithromycin</td><td>Zithromax 500 (Pfizer)</td></tr><tr><td>Mextil 500 tablet</td><td>Cefuroxime</td><td>Zinacef 500 (GlaxoSmithKline)</td></tr><tr><td>Mextil powder for suspension</td><td>Cefuroxime</td><td>Zinnat powder for suspension (GlaxoSmithKline)</td></tr><tr><td>Bestcef 200 capsule</td><td>Cefixime</td><td>Tergecef 200 (Unilab)</td></tr><tr><td>Bestcef powder for suspension</td><td>Cefixime</td><td>Tergecef powder for suspension (Unilab)</td></tr><tr><td>Inpro 40 capsule</td><td>Omeprazole</td><td>Losec 40 (AstraZeneca)</td></tr></tbody></table></div>
  <p class="small muted" style="margin-top:var(--s3)">Source: <a href="https://www.biopharmabd.com/manufacturing/quality-control" rel="noopener">Biopharma Limited, manufacturing and quality control page</a>, read 16 Dec 2026. Brand names belong to their owners.</p>
  <div class="grid-2" style="margin-top:var(--s6)">{slot("current GMP certificates: issuer, scope, site, expiry date and a link to the certificate where it is public.")}{slot("in progress: certifications being prepared, with the stage each one has reached.")}</div>
</div></section>
'''
    write("about.html", head("About Bio Health Sciences", "Bio Health Sciences is the global wing of Bio Pharma Bangladesh, set up in 2026.", "") + company_header("about.html") + body + company_footer())

def portfolio():
    filt = '<button type="button" aria-pressed="true" data-filter="all">All</button>' + "".join(f'<button type="button" aria-pressed="false" data-filter="{k}">{E(n)}</button>' for k, n, _, _ in AREAS) + '<button type="button" aria-pressed="false" data-filter="pipeline">Pipeline</button>'
    cards = [product_card(k) for k in PRODUCTS]
    for k, n, _, _ in AREAS:  # one slot per area so empty areas say so
        cards.append(f'<article class="product slotted reveal" data-area="{k}"><div class="shot"><p class="small" style="text-align:center;margin:0">[Pack shot]</p></div><div class="body"><h3>[{E(n)} product]</h3><p class="inn small">[INN, strength and form from the product list]</p><div class="meta"><span class="tag tag-info">{E(n)}</span></div></div></article>')
    anchors = "".join(f'<span id="{k}"></span>' for k, *_ in AREAS)
    body = f'''
<section class="page-head"><div class="wrap">
  <span class="label">Portfolio</span><h1>Generics for partners in five therapy areas</h1>
  <p class="lede">Choose an area to see its products. Product details are for business partners and healthcare professionals.</p>
</div></section>
<section class="section" style="padding-top:var(--s4)"><div class="wrap">{anchors}
  <div class="filters" role="group" aria-label="Filter by therapy area">{filt}</div>
  <p class="status" id="filter-status" aria-live="polite"></p>
  <div class="shelf" id="catalogue">{"".join(cards)}</div>
  <p class="small muted" style="margin-top:var(--s6)">Pipeline products are in development and are not approved or offered for sale in any country. Availability of every product depends on registration and patents in each market.</p>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">Pack design</span><h2>One label system for every product</h2><p class="muted">A white label with blue fine lines and a green and blue wave carries the brand from tablets to pre-filled syringes.</p></div>
  <figure style="margin:0"><div class="figure">{pic("hexpot-silver", "Concept artwork of a silver hexagonal pot with the Bio Health Sciences wave label")}</div><figcaption>Concept artwork for the hexagonal pot.</figcaption></figure>
</div></section>
{products_json()}
{PRODUCT_DIALOG}
'''
    write("portfolio.html", head("Portfolio: Bio Health Sciences", "Generics in oncology, cardiometabolic, CNS, dermatology and biologics from Bio Health Sciences.", "") + company_header("portfolio.html") + body + company_footer())

PARTNER_FAQ = [('What does Bio Health Sciences supply?', 'Generic medicines in oncology, cardiometabolic, CNS, dermatology and biologics, as finished products, licensed dossiers or contract manufacturing.'), ('How does a partnership start?', 'With a business enquiry, then a confidentiality agreement signed before any dossier or price is shared.'), ('Can you support registration in my country?', "Yes. We supply the registration file and answer the regulator's questions with you. Market statuses are confirmed by Regulatory Affairs."), ('What evidence backs your products?', "Bio Pharma's quality control laboratory follows Good Laboratory Practice, and six of its products were studied for bioequivalence at a US-FDA-approved CRO, the company states."), ('Do you handle named-patient supply?', "Yes, through patient access portals in the United States and Paraguay, always on a treating physician's request and where the law allows.")]

def partners():
    opts = "".join(f'<option value="{k}">{E(p["brand"])} ({E(p["inn"])})</option>' for k, p in PRODUCTS.items() if p["status"] != "pipeline")
    body = f'''
<section class="page-head"><div class="wrap">
  <span class="label">Partner with us</span><h1>Bring our generics to your market</h1>
  <p class="lede">Distributors, licensees, manufacturers and institutions start here.</p>
  <div class="actions"><a class="btn btn-primary" href="#enquiry">Start a business enquiry</a><a class="btn btn-quiet" href="portfolio.html">See the portfolio</a></div>
</div></section>
<section class="section" id="models"><div class="wrap">
  <div class="section-head"><div><span class="label">Ways to partner</span><h2>Choose the model that fits</h2></div><p class="muted">Many partners combine two, for example licensing a dossier and buying finished product while their registration runs.</p></div>
  <div class="grid-3">
    <div class="card reveal"><h3>Distribution and registration</h3><p class="muted">Finished products in your market under our brand or yours, with registration support.</p></div>
    <div class="card reveal"><h3>Dossier licensing</h3><p class="muted">CTD dossiers for partners who hold or want the marketing authorisation.</p></div>
    <div class="card reveal"><h3>Contract manufacturing</h3><p class="muted">CDMO and CMO work for tablets, capsules and injectables. [Dosage forms confirmed per site]</p></div>
    <div class="card reveal"><h3>Tenders and institutions</h3><p class="muted">Documents and supply plans for hospital, government and NGO tenders.</p></div>
    <div class="card reveal"><h3>Named-patient programmes</h3><p class="muted">Supply to single patients abroad on a physician's request, where the law allows.</p></div>
    <div class="card reveal"><h3>Health tech partnerships</h3><p class="muted">Pack verification and pharmacovigilance software for distributors and hospitals.</p></div>
  </div>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">How it works</span><h2>From enquiry to first shipment</h2><p class="muted">The order is fixed. Times depend on each market's regulator.</p></div>
  <ol class="steps">
    <li><div><h3>Enquiry</h3><p>Tell us your company, market and the products you want.</p></div></li>
    <li><div><h3>Confidentiality agreement</h3><p>Signed before any dossier or price leaves our hands.</p></div></li>
    <li><div><h3>Dossier and samples</h3><p>You review the dossier summary, certificates and samples.</p></div></li>
    <li><div><h3>Agreement</h3><p>Supply, licence or manufacturing terms agreed in writing.</p></div></li>
    <li><div><h3>Registration</h3><p>We support your submission and the regulator's questions.</p></div></li>
    <li><div><h3>Supply</h3><p>Orders, batch release, shipping and pharmacovigilance reporting.</p></div></li>
  </ol>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><div><span class="label">Markets</span><h2>Where our products stand</h2></div><p class="muted">Statuses come from Regulatory Affairs only, with the date each was checked.</p></div>
  <div class="table-wrap"><table><caption class="vh">Market status by product</caption><thead><tr><th scope="col">Market</th><th scope="col">Product</th><th scope="col">Status</th><th scope="col">Checked</th></tr></thead>
  <tbody><tr><td colspan="4">{slot("market statuses (registered, under registration, named-patient only, partner sought) from Regulatory Affairs.")}</td></tr></tbody></table></div>
</div></section>
<section class="section" id="faq"><div class="wrap split">
  <div><span class="label">Questions partners ask</span><h2>Short answers</h2></div><div><details class="card" style="margin-bottom:var(--s3)"><summary><strong>What does Bio Health Sciences supply?</strong></summary><p style="margin:var(--s3) 0 0">Generic medicines in oncology, cardiometabolic, CNS, dermatology and biologics, as finished products, licensed dossiers or contract manufacturing.</p></details><details class="card" style="margin-bottom:var(--s3)"><summary><strong>How does a partnership start?</strong></summary><p style="margin:var(--s3) 0 0">With a business enquiry, then a confidentiality agreement signed before any dossier or price is shared.</p></details><details class="card" style="margin-bottom:var(--s3)"><summary><strong>Can you support registration in my country?</strong></summary><p style="margin:var(--s3) 0 0">Yes. We supply the registration file and answer the regulator's questions with you. Market statuses are confirmed by Regulatory Affairs.</p></details><details class="card" style="margin-bottom:var(--s3)"><summary><strong>What evidence backs your products?</strong></summary><p style="margin:var(--s3) 0 0">Bio Pharma's quality control laboratory follows Good Laboratory Practice, and six of its products were studied for bioequivalence at a US-FDA-approved CRO, the company states.</p></details><details class="card" style="margin-bottom:var(--s3)"><summary><strong>Do you handle named-patient supply?</strong></summary><p style="margin:var(--s3) 0 0">Yes, through patient access portals in the United States and Paraguay, always on a treating physician's request and where the law allows.</p></details></div>
</div></section>
<section class="section" id="enquiry"><div class="wrap split">
  <div><span class="label">Business enquiry</span><h2>Tell us what you need</h2><p class="muted">A named member of business development replies. Please do not send patient information here.</p>
    {slot("business development contact: name, email and phone.")}</div>
  <form class="panel" data-preview="Preview only: nothing was sent. In the live site this goes to business development." novalidate>
    <div class="row-2">
      <div class="field"><label for="co">Company</label><input id="co" type="text" autocomplete="organization" required><p class="error" id="co-err"></p></div>
      <div class="field"><label for="ctry">Country or market</label><input id="ctry" type="text" autocomplete="country-name" required><p class="error" id="ctry-err"></p></div>
      <div class="field"><label for="nm">Your name</label><input id="nm" type="text" autocomplete="name" required><p class="error" id="nm-err"></p></div>
      <div class="field"><label for="em">Work email</label><input id="em" type="email" autocomplete="email" required><p class="error" id="em-err"></p></div>
    </div>
    <div class="field"><label for="model">Type of partnership</label><select id="model" required><option value="">Choose one</option><option>Distribution and registration</option><option>Dossier licensing</option><option>Contract manufacturing</option><option>Tender or institution</option><option>Named-patient programme</option><option>Health tech</option></select><p class="error" id="model-err"></p></div>
    <div class="field"><label for="prod">Products of interest</label><select id="prod"><option value="">Not sure yet</option>{opts}</select></div>
    <div class="field"><label for="msg">Message</label><textarea id="msg"></textarea></div>
    <div class="field"><label class="check"><input id="agree" type="checkbox" required data-msg="Tick this box so we may use your details to reply.">We may use these details to reply to this enquiry. [Link to privacy notice]</label><p class="error" id="agree-err"></p></div>
    <button class="btn btn-primary" type="submit">Send enquiry</button><p class="status" role="status"></p>
  </form>
</div></section>
'''
    write("partners.html", head("Partner with Bio Health Sciences", "Distribution, dossier licensing, contract manufacturing, tenders and named-patient programmes with Bio Health Sciences.", "") + company_header("partners.html") + body + company_footer())

def stories():
    body = f'''
<section class="page-head"><div class="wrap">
  <span class="label">Patient stories</span><h1>In their own words</h1>
  <p class="lede">People who take our generics, and the physicians who prescribe them, will talk here about access to treatment. The clips now on this page are fictional samples for the prototype.</p>
</div></section>
<section class="section deep on-deep"><div class="wrap">
  <div class="grid-3">{video_slots()}</div>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">How we film stories</span><h2>Rules every story follows</h2></div>
  <ul class="module-list">
    <li>{icon("file")}<div><h3>Written consent</h3><p>Each person signs a release, can withdraw it, and sees the final cut first.</p></div></li>
    <li>{icon("shield")}<div><h3>Reviewed before release</h3><p>Medical, legal and regulatory review every video for each market it appears in.</p></div></li>
    <li>{icon("alert")}<div><h3>No promises</h3><p>A story is one person's experience. It names no dose and claims no result.</p></div></li>
    <li>{icon("users")}<div><h3>Captions and transcripts</h3><p>Every video has captions and a text transcript.</p></div></li>
  </ul>
</div></section>
{VIDEO_DIALOG}
'''
    write("stories.html", head("Patient stories: Bio Health Sciences", "Patient and physician stories about access to generic medicines.", "") + company_header("stories.html") + body + company_footer())

def health_tech():
    body = f'''
<section class="page-head"><div class="wrap">
  <span class="label">Health tech</span><h1>Software that follows the medicine</h1>
  <p class="lede">Nirog.AI, decision support for clinicians, and tools for patients and partners, all built around the pack.</p>
  <div class="actions"><a class="btn btn-primary" href="#nirog">See Nirog.AI</a><a class="btn btn-quiet" href="#cdss">Try the clinician tools</a></div>
</div></section>

<section class="section" id="nirog"><div class="wrap split">
  <div><span class="label">Nirog.AI</span><h2>One record from the plant to the patient</h2>
    <p class="muted">Nirog.AI joins quality data, pharmacovigilance and patients' own medicine records. When a batch fails a test, the patients who hold it can be warned directly.</p>
    {slot("Nirog.AI status, launch date and markets, confirmed by the company. Shown here as a product in development.")}</div>
  <ul class="module-list">
    <li class="reveal">{icon("qr")}<div><h3>Pack verification</h3><p>A code on each pack confirms it is genuine and shows batch, expiry and recall status.</p></div></li>
    <li class="reveal">{icon("alert")}<div><h3>Pharmacovigilance</h3><p>Side-effect reports from patients, doctors and partners, logged against the batch.</p></div></li>
    <li class="reveal">{icon("route")}<div><h3>Recall to patient</h3><p>Quality findings link to the batches in the market, so recalls reach the people holding them.</p></div></li>
    <li class="reveal">{icon("bell")}<div><h3>Patient medicine records</h3><p>Patients log their own doses and refills, and choose whether to share them.</p></div></li>
    <li class="reveal">{icon("chart")}<div><h3>Consented use data</h3><p>With patients' permission, real use data for planning supply, including named-patient imports.</p></div></li>
    <li class="reveal">{icon("users")}<div><h3>Appointments</h3><p>Booking with hospitals and doctors from the same app.</p></div></li>
  </ul>
</div></section>

<section class="section" id="verify"><div class="wrap split">
  <div><span class="label">Try it</span><h2>Verify a pack</h2><p class="muted">In the live service the code comes from the pack. This preview knows one demo code: <span class="mono">BHS-DEMO-0001</span>.</p></div>
  <form class="panel" id="verify-form" novalidate>
    <div class="field"><label for="vcode">Code on the pack</label><input id="vcode" type="text" autocomplete="off" spellcheck="false" required data-msg="Type the code printed under the QR code on the pack."><p class="error" id="vcode-err"></p></div>
    <button class="btn btn-primary" type="submit">Verify pack</button>
    <div id="verify-out" aria-live="polite" style="margin-top:var(--s4)"></div>
  </form>
</div></section>

<section class="section" id="cdss"><div class="wrap">
  <div class="section-head"><div><span class="label">For clinicians</span><h2>Decision support that shows its working</h2></div>
    <p class="muted">Each tool shows its formula, inputs and units, so the clinician can check every result. They support a clinician's decision and never make it.</p></div>
  <div class="notice notice-info" role="note" style="margin-bottom:var(--s6)"><p style="margin:0">For healthcare professionals. These calculators do not diagnose, prescribe or set a dose. Check results against the product label and local guidelines. [HCP gate and medical review before launch]</p></div>
  <div class="grid-2">
    <div class="app-frame"><div class="bar"><span>Body surface area</span><span>Mosteller</span></div><form class="inner" id="bsa" novalidate>
      <div class="row-2"><div class="field"><label for="bsa-h">Height (cm)</label><input id="bsa-h" type="number" inputmode="decimal" min="30" max="250" required><p class="error" id="bsa-h-err"></p></div>
      <div class="field"><label for="bsa-w">Weight (kg)</label><input id="bsa-w" type="number" inputmode="decimal" min="1" max="350" required><p class="error" id="bsa-w-err"></p></div></div>
      <button class="btn btn-primary" type="submit">Calculate</button>
      <p class="calc-out" id="bsa-out" aria-live="polite"></p>
      <p class="formula">BSA (m²) = √(height cm × weight kg ÷ 3600)</p></form></div>
    <div class="app-frame"><div class="bar"><span>Creatinine clearance</span><span>Cockcroft-Gault</span></div><form class="inner" id="crcl" novalidate>
      <div class="row-2"><div class="field"><label for="cr-age">Age (years)</label><input id="cr-age" type="number" min="18" max="120" required><p class="error" id="cr-age-err"></p></div>
      <div class="field"><label for="cr-w">Weight (kg)</label><input id="cr-w" type="number" inputmode="decimal" min="20" max="350" required><p class="error" id="cr-w-err"></p></div>
      <div class="field"><label for="cr-scr">Serum creatinine (mg/dL)</label><input id="cr-scr" type="number" inputmode="decimal" step="0.01" min="0.1" max="20" required><p class="error" id="cr-scr-err"></p></div>
      <div class="field"><label for="cr-sex">Sex</label><select id="cr-sex" required><option value="">Choose</option><option value="f">Female</option><option value="m">Male</option></select><p class="error" id="cr-sex-err"></p></div></div>
      <button class="btn btn-primary" type="submit">Calculate</button>
      <p class="calc-out" id="crcl-out" aria-live="polite"></p>
      <p class="formula">CrCl (mL/min) = (140 − age) × weight kg ÷ (72 × creatinine mg/dL), × 0.85 if female</p></form></div>
  </div>
  <div class="grid-3" style="margin-top:var(--s6)">
    <div class="card reveal"><h3>Label panel</h3><p class="muted">Indications, contraindications, interactions and dose adjustments quoted from the approved label, with the source and date.</p></div>
    <div class="card reveal"><h3>Named-patient checklist</h3><p class="muted">Country rules for each request: who may ask, which documents, and when each rule was last checked.</p></div>
    <div class="card reveal"><h3>Hospital system launch</h3><p class="muted">Later: SMART on FHIR, so the panel opens inside a hospital's records with the patient's context.</p></div>
  </div>
</div></section>

<section class="section"><div class="wrap split">
  <div>{mascot("point", "", cls="mascot mascot-sm")}<span class="label">For patients</span><h2>Reminders, refills and tracking</h2><p class="muted">Free in the patient portals. Reminders stay on the patient's own phone unless they choose to share them.</p>
    <div class="actions"><a class="btn btn-primary" href="us/my-care.html">Open the US patient tools</a><a class="btn btn-quiet" href="py/my-care.html" hreflang="es">Herramientas en Paraguay</a></div></div>
  <ul class="module-list">
    <li>{icon("bell")}<div><h3>Dose reminders</h3><p>Times from the patient's own prescription, as calendar reminders.</p></div></li>
    <li>{icon("pill")}<div><h3>Refill planner</h3><p>Works out when a pack runs out and sets a reminder before it does.</p></div></li>
    <li>{icon("box")}<div><h3>Order tracking</h3><p>A reference and a one-time code, no account needed.</p></div></li>
  </ul>
</div></section>

<section class="section"><div class="wrap split">
  <div><span class="label">For partners</span><h2>A partner portal for orders and documents</h2><p class="muted">Distributors and licensees see orders, shipments, certificates of analysis and dossier updates in one place.</p><p><a class="btn btn-quiet" href="b2b/index.html">Open the Partner Portal</a></p></div>
  <div class="app-frame"><div class="bar"><span>Partner portal: orders</span><span>Example rows, not real orders</span></div>
    <div class="table-wrap" style="border:0;border-radius:0"><table><thead><tr><th scope="col">Order</th><th scope="col">Product</th><th scope="col">Status</th><th scope="col">Documents</th></tr></thead><tbody>
    <tr><td class="mono">EX-0001</td><td>Osimo 80 mg</td><td><span class="tag tag-info">Batch released</span></td><td>Certificate of analysis</td></tr>
    <tr><td class="mono">EX-0002</td><td>Xlimo-T 5 mg/0.5 mL</td><td><span class="tag">In transit, 2 to 8 °C</span></td><td>Temperature log</td></tr>
    <tr><td class="mono">EX-0003</td><td>[Product]</td><td><span class="tag tag-ok">Delivered</span></td><td>Proof of delivery</td></tr>
    </tbody></table></div></div>
</div></section>

<section class="section"><div class="wrap">
  <div class="notice" role="note"><h3>Medical device check before launch</h3>
  <p>Software that analyses one patient's data to suggest a diagnosis or treatment can be a regulated medical device: in the United States under FDA's clinical decision support guidance, in the EU under MDR Rule 11, and under each market's own rules (Bangladesh DGDA rules not yet checked). The patient tools here stay informational. Any diagnosis aid, including imaging AI, needs clearance in the country of use and a clinician confirming every result.</p></div>
</div></section>
'''
    ld("healthtech/index.html", *LD.get("health-tech.html", []))
    write("healthtech/index.html", head("BHS Health Tech: software that follows the medicine", "Nirog.AI, clinician decision support and patient and partner software from the Bio Health Sciences health tech division.", "../") + site_header("healthtech", "index.html") + reprefix(body, "../") + site_footer("healthtech"))
    overview = f'''
<section class="page-head"><div class="wrap head-split"><div>
  <span class="label">Health tech</span><h1>Software that follows the medicine</h1>
  <p class="lede">Our health tech division has its own site: Nirog.AI, tools for patients, and tools for clinicians and partners.</p>
  <div class="actions"><a class="btn btn-primary" href="healthtech/index.html">Open BHS Health Tech</a><a class="btn btn-quiet" href="guides.html">Read the health guides</a></div></div>{mascot("point")}
</div></section>
<section class="section" style="padding-top:var(--s4)"><div class="wrap"><div class="grid-3">
  <a class="card door reveal" href="healthtech/index.html#nirog"><h3>Nirog.AI</h3><p class="muted">One record from the plant to the patient: quality data, pharmacovigilance and patients' own medicine records.</p><span class="go">See Nirog.AI</span></a>
  <a class="card door reveal" href="healthtech/index.html#verify"><h3>Patient tools</h3><p class="muted">Verify a pack, reminders, refills and tracking, and plain health guides.</p><span class="go">See patient tools</span></a>
  <a class="card door reveal" href="healthtech/index.html#cdss"><h3>Clinician tools</h3><p class="muted">Body surface area and creatinine clearance calculators that show their formula, inputs and units.</p><span class="go">Try the calculators</span></a>
</div></div></section>
'''
    write("health-tech.html", head("Health tech: Bio Health Sciences", "Nirog.AI, clinician decision support and patient and partner software from Bio Health Sciences.", "") + company_header("health-tech.html") + overview + company_footer())

def patients_hub():
    body = f'''
<section class="page-head"><div class="wrap">
  <span class="label">Patient access</span><h1>Medicines for named patients abroad</h1>
  <p class="lede">When a medicine is not available in a patient's country, their physician can ask us to supply it for that patient, where the law allows.</p>
</div></section>
<section class="section" style="padding-top:var(--s4)"><div class="wrap">
  <div class="grid-2">
    <a class="card door reveal" href="us/index.html" hreflang="en"><span class="country-tag">Official site, in English</span><h3>BHS Patient Access</h3><p class="muted">Our official named-patient access site, run from the United States. Requests from physicians, reminders, refills and order tracking. Each country's rules apply.</p><span class="go">Open BHS Patient Access</span></a>
    <a class="card door reveal" href="py/index.html" hreflang="es"><span class="country-tag">Paraguay, en español</span><h3>BHS Acceso para Pacientes, Paraguay</h3><p class="muted">Solicitudes de médicos en Paraguay, recordatorios, reposición y seguimiento. En español.</p><span class="go">Abrir el portal de Paraguay</span></a>
  </div>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">How it works</span><h2>Documents first, then supply</h2><p class="muted">A person reviews every request. Nothing ships until the patient's country rules are met.</p></div>
  <ol class="steps">
    <li><div><h3>The physician asks</h3><p>Through the country portal, with the patient's consent.</p></div></li>
    <li><div><h3>We check the documents</h3><p>Prescription, physician licence and any import permit.</p></div></li>
    <li><div><h3>Quote and payment</h3><p>A proforma invoice; payment by bank transfer.</p></div></li>
    <li><div><h3>Dispatch</h3><p>Batch and expiry recorded, cold chain where needed.</p></div></li>
    <li><div><h3>Tracking and follow-up</h3><p>Track by reference and code, and report any side effect.</p></div></li>
  </ol>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">Health guides</span><h2>Know when to see a doctor</h2><p class="muted">Plain guides on breast health, and on back pain and sciatica. They are not about any medicine.</p></div>
  <div class="grid-2"><a class="card door" href="breast-health.html"><h3>Breast health</h3><span class="go">Open the guide</span></a><a class="card door" href="back-pain.html"><h3>Back pain and sciatica</h3><span class="go">Open the guide</span></a></div>
</div></section>
<section class="section" id="report"><div class="wrap split">
  <div><span class="label">Safety</span><h2>Report a side effect</h2><p class="muted">Use your country portal's form, or contact pharmacovigilance directly. In an emergency, call your local emergency number first.</p></div>
  <div class="grid-2"><a class="card door" href="us/my-care.html#report"><h3>United States</h3><span class="go">Report a side effect</span></a><a class="card door" href="py/my-care.html#report" hreflang="es"><h3>Paraguay</h3><span class="go">Reportar un efecto adverso</span></a></div>
</div></section>
'''
    write("patients.html", head("Patient access: Bio Health Sciences", "Named-patient access portals for the United States and Paraguay.", "") + company_header("patients.html") + body + company_footer())

def not_found():
    body = '''
<section class="page-head"><div class="wrap head-split"><div>
  <span class="label">Page not found</span><h1>This page has wandered off</h1>
  <p class="lede">The page you asked for is not here. It may have moved.</p>
  <div class="actions"><a class="btn btn-primary" href="/index.html">Go to the home page</a><a class="btn btn-quiet" href="/portfolio.html">See the portfolio</a></div>
</div>''' + mascot("think", "/") + '''</div></section>'''
    write("404.html", head("Page not found: Bio Health Sciences", "This page could not be found.", "/") + company_header("", "/") + body + company_footer("/"))

# ----------------------------------------------------------------------------------------------
# HEALTH GUIDES (unbranded disease-awareness area, kept apart from product pages; pattern from the
# pharma-access-health-tools skill, section 23). Informational only: no diagnosis, no risk score, no photos,
# nothing leaves the device. Every sentence needs clinician and MLR review before launch.
# ----------------------------------------------------------------------------------------------
BREAST_SIGNS = [  # (name, plain description, drawing). Own wording and own drawings, not the Know Your Lemons card.
    ("A thick area", "An area that feels thicker than the tissue around it.", '<ellipse cx="12" cy="13" rx="3.2" ry="2.2"/>'),
    ("A dimple", "A dimple or puckering in the skin.", '<path d="M8 11q2 2.6 4 0"/>'),
    ("A crusted nipple", "Crusting, scaling or a rash on the nipple.", '<circle cx="12" cy="14" r="2" stroke-dasharray="1.6 1.6"/>'),
    ("Pain or itch in one spot", "Pain or itching that stays in one spot. It usually comes with another sign.", '<path d="M12 10v-2M9.5 11l-1.4-1.4M14.5 11l1.4-1.4M12 14.5h.01"/>'),
    ("New fluid", "Fluid from the nipple that is new, apart from breast milk.", '<path d="M12 12.5q-2.2 2.6 0 4.4 2.2-1.8 0-4.4z"/>'),
    ("Skin sores", "A sore or sores on the skin of the breast.", '<circle cx="9.5" cy="12" r="1.2"/><circle cx="14.5" cy="14.5" r="1.2"/>'),
    ("A hard lump", "A hard lump in the breast or under the arm.", '<circle cx="12" cy="13" r="2.4" fill="currentColor"/>'),
    ("Skin like orange peel", "Skin that looks like orange peel, or a rash.", '<path d="M8.5 11h.01M12 10.5h.01M15.5 11h.01M10 14h.01M14 14h.01M12 16.5h.01"/>'),
    ("A new shape or size", "A change in the shape or size of the breast.", '<path d="M3.5 7q8.5-2.4 17 0" stroke-dasharray="1.6 1.6"/><path d="M2.5 9q1 9.5 9.5 10.5" stroke-dasharray="1.6 1.6"/>'),
    ("A sunken nipple", "A nipple that has turned inward.", '<path d="M9.5 12.5l2.5 3 2.5-3"/>'),
    ("A growing vein", "A vein that stands out and keeps growing.", '<path d="M8 10q2 1.4 1 3.4t2 3.6q2 .6 3-1"/>'),
    ("A new bump", "A new bump on the breast or under the arm.", '<path d="M16.2 8.6a2.2 2.2 0 1 1 3 3"/>'),
]
OUTLINE = '<path d="M4 7q8-2.4 16 0M4 7c-1 7 3 12 8 12s9-5 8-12"/>'

REDFLAGS_BACK = ["New problems passing urine or stool, or not being able to tell when you need to go",
                 "Numbness around the groin, genitals or buttocks, where you would sit on a saddle",
                 "Weakness in a leg that is getting worse",
                 "Back pain together with a fever, a past cancer, or a major injury such as a fall or a car crash"]

def guide_head(label, h1, lede, extra=""):
    return (f'<section class="page-head"><div class="wrap"><span class="label">{label}</span><h1>{h1}</h1>'
            f'<p class="lede">{lede}</p>{extra}</div></section>')

def guide_note():
    return ('<p class="small muted">General information, not advice for your situation. It does not diagnose anything and does not replace a doctor. '
            'In an emergency call your local emergency number.</p>')

def guides_hub():
    body = guide_head("Health guides", "Plain guides to know when to see a doctor",
        "Short guides on two common problems. They are not about any medicine, and they never replace a visit to a doctor.") + f'''
<section class="section" style="padding-top:var(--s4)"><div class="wrap">
  <div class="grid-2">
    <a class="card door reveal" href="breast-health.html"><h3>Breast health</h3><p class="muted">Twelve changes to look for, a monthly reminder that stays on your phone, and what to do when you notice one.</p><span class="go">Open the guide</span></a>
    <a class="card door reveal" href="back-pain.html"><h3>Back pain and sciatica</h3><p class="muted">Warning signs that need care the same day, what usually helps, and a pain diary you can show your doctor.</p><span class="go">Open the guide</span></a>
  </div>
  {slot("Medical reviewer name, review date and next review date for each guide, from the company's medical affairs team. Whether the company wants an unbranded health-information area at all is a decision for Medical Affairs, Regulatory and Legal.")}
  <div style="margin-top:var(--s5)">{guide_note()}</div>
</div></section>'''
    ld("guides.html", {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": "Health guides", "audience": {"@type": "Patient"}, "publisher": {"@id": ORG_ID}})
    write("guides.html", head("Health guides: Bio Health Sciences", "Plain-language guides to breast health, and to back pain and sciatica, with a reminder and a diary that stay on your device.", "") + company_header("guides.html") + body + company_footer(scripts='<script src="js/guides.js" defer></script>'))

def breast_health():
    cav = "".join(f'<li class="sign reveal"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{OUTLINE}{d}</svg>'
                  f'<h3>{E(n)}</h3><p>{E(t)}</p></li>' for n, t, d in BREAST_SIGNS)
    body = guide_head("Health guides", "Know your breasts, notice a change",
        "Twelve changes worth knowing. If you see one, book a visit with a doctor. Most changes are not serious, and only a doctor can tell.",
        '<div class="actions"><a class="btn btn-primary" href="#signs">See the twelve changes</a><a class="btn btn-quiet" href="#reminder">Set a monthly reminder</a></div>') + f'''
<section class="section" id="signs"><div class="wrap">
  <div class="section-head"><div><span class="label">What to look for</span><h2>Twelve changes</h2></div><p class="muted">The drawings are simple outlines, not photographs. Look at your breasts and feel them, in the mirror and lying down, once a month.</p></div>
  <ol class="tray" aria-label="Twelve breast changes">{cav}</ol>
  <div class="callout reveal"><h3>Noticed a change?</h3><p>Book a visit with a doctor. Do not wait for it to hurt, and do not wait for the next check.</p></div>
</div></section>

<section class="section" id="reminder"><div class="wrap split">
  <div><span class="label">Monthly reminder</span><h2>Choose your day</h2><p class="muted">Pick a day that is easy to remember. Some people choose a few days after their period ends. Your choice stays on this device and is never sent anywhere.</p></div>
  <div class="card" data-guide="breast">
    <form class="stack" data-reminder novalidate>
      <div class="field"><label for="b-day">Day of the month (1 to 28)</label><input id="b-day" name="day" type="number" min="1" max="28" value="1" inputmode="numeric"><p class="error" data-err hidden></p></div>
      <div class="field"><label for="b-time">Time</label><input id="b-time" name="time" type="time" value="09:00"></div>
      <div class="actions"><button class="btn btn-primary" type="submit">Download calendar reminder</button><button class="btn btn-quiet" type="button" data-logcheck>I checked today</button></div>
    </form>
    <p class="status" role="status" aria-live="polite" data-status></p>
    <h3 class="small" style="margin-top:var(--s5)">Your last checks, kept on this device</h3>
    <ul class="loglist" data-checks><li class="muted">No checks logged yet.</li></ul>
    <p class="small muted">Never send photos of your body to a website or an app. This guide does not ask for any.</p>
  </div>
</div></section>

<section class="section"><div class="wrap split">
  <div><span class="label">Screening</span><h2>Mammograms and your country</h2></div>
  <div>{slot("Screening ages, intervals and programme names quoted from the national guideline of each market, with the guideline date and a link, plus a finder for screening centres. Checked by a clinician.")}<p class="muted" style="margin-top:var(--s4)">A mammogram is an X-ray taken at a clinic and read by a radiologist. Your doctor tells you whether and when you need one.</p>{guide_note()}</div>
</div></section>'''
    ld("breast-health.html", {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": "Breast health guide", "audience": {"@type": "Patient"}, "publisher": {"@id": ORG_ID}, "about": {"@type": "MedicalCondition", "name": "Breast changes"}})
    write("breast-health.html", head("Breast health guide: Bio Health Sciences", "Twelve breast changes to look for, a monthly reminder that stays on your phone, and what to do when you notice one.", "") + company_header("guides.html") + body + company_footer(scripts='<script src="js/guides.js" defer></script>'))

def back_pain():
    flags = "".join(f"<li>{E(f)}</li>" for f in REDFLAGS_BACK)
    redflag = f'<aside class="redflag" role="note" aria-label="Warning signs"><h2>Get care the same day if you have</h2><ul>{flags}</ul><p>Go to an emergency department or call your local emergency number.</p></aside>'
    body = guide_head("Health guides", "Back pain and sciatica",
        "Most back pain gets better with time and staying active. Know the signs that need care the same day.") + f'''
<section class="section" style="padding-top:var(--s4)"><div class="wrap">{redflag}</div></section>

<section class="section"><div class="wrap split">
  <div><span class="label">What it is</span><h2>When pain travels down the leg</h2></div>
  <div><p>Sciatica is pain that starts in the lower back or buttock and runs down one leg, sometimes with tingling or numbness. It comes from an irritated nerve.</p>
  <p class="muted">See a doctor if the pain is severe, keeps you from sleeping or moving, does not ease after a few weeks, or comes back again and again.</p></div>
</div></section>

<section class="section"><div class="wrap split">
  <div><span class="label">What usually helps</span><h2>Keep moving, gently</h2></div>
  <div>{slot("Self-care and exercise advice quoted from the national or international clinical guideline for low back pain and sciatica, with its date, written and checked by a clinician. Exercise videos made by a physiotherapist, each saying: stop if the pain spreads or weakness appears.")}
  <p class="muted" style="margin-top:var(--s4)">Ask a pharmacist or doctor before you take any pain medicine, and before you start any exercise programme.</p>{guide_note()}</div>
</div></section>

<section class="section" id="diary"><div class="wrap">
  <div class="section-head"><div><span class="label">Pain diary</span><h2>Keep a record for your doctor</h2></div><p class="muted">The diary records. It does not read your answers or suggest a cause. It stays on this device until you print it.</p></div>
  <div class="card" data-guide="diary">
    <form class="diary-form" data-diary novalidate>
      <div class="field"><label for="d-back">Back pain, 0 to 10</label><input id="d-back" name="back" type="number" min="0" max="10" inputmode="numeric" required></div>
      <div class="field"><label for="d-leg">Leg pain, 0 to 10</label><input id="d-leg" name="leg" type="number" min="0" max="10" inputmode="numeric" required></div>
      <div class="field"><label for="d-walk">Walking, minutes before you stop</label><input id="d-walk" name="walk" type="number" min="0" max="600" inputmode="numeric"></div>
      <div class="field"><label for="d-sleep">Sleep, hours</label><input id="d-sleep" name="sleep" type="number" min="0" max="24" step="0.5" inputmode="decimal"></div>
      <div class="field wide"><label for="d-meds">Medicines taken today</label><input id="d-meds" name="meds" type="text" autocomplete="off"></div>
      <div class="actions wide"><button class="btn btn-primary" type="submit">Save today</button><button class="btn btn-quiet" type="button" data-print>Print for my doctor</button><button class="btn btn-quiet" type="button" data-clear>Clear the diary</button></div>
      <p class="error wide" data-err hidden></p>
    </form>
    <p class="status" role="status" aria-live="polite" data-status></p>
    <div class="table-wrap"><table class="diary-table"><caption class="vh">Your saved days</caption><thead><tr><th scope="col">Date</th><th scope="col">Back</th><th scope="col">Leg</th><th scope="col">Walking (min)</th><th scope="col">Sleep (h)</th><th scope="col">Medicines</th></tr></thead><tbody data-rows><tr><td colspan="6" class="muted">No days saved yet.</td></tr></tbody></table></div>
  </div>
</div></section>'''
    ld("back-pain.html", {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": "Back pain and sciatica guide", "audience": {"@type": "Patient"}, "publisher": {"@id": ORG_ID}, "about": {"@type": "MedicalCondition", "name": "Sciatica"}})
    write("back-pain.html", head("Back pain and sciatica guide: Bio Health Sciences", "Warning signs that need care the same day, what usually helps, and a pain diary you can print for your doctor.", "") + company_header("guides.html") + body + company_footer(scripts='<script src="js/guides.js" defer></script>'))

# ----------------------------------------------------------------------------------------------
# PATIENT PORTALS (same template, one string table per country)
# ----------------------------------------------------------------------------------------------
T = {
 "en": dict(
   portal="BHS Patient Access", country="United States", back="Bio Health Sciences company site",
   nav=[("index.html", "Overview"), ("index.html#medicines", "Medicines"), ("request.html", "For physicians"), ("my-care.html", "My medicines"), ("my-care.html#track", "Track an order")],
   cta="Report a side effect", skip="Skip to content", menu="Menu",
   title="Named-patient access in the United States", lede="Your physician can ask us for a medicine for you. You can track it and set reminders here.",
   start="Start a physician request", mine="Open my medicines",
   q=[("send", "Start a request", "For treating physicians"), ("box", "Track an order", "Reference and one-time code"), ("bell", "Reminders and refills", "Stored on your device"), ("alert", "Report a side effect", "Goes to pharmacovigilance")],
   how="How it works", how_h="Your physician asks, a person checks", how_p="Requests come from the treating physician. Patients and caregivers can follow the order, set reminders and report side effects.",
   steps=[("Your physician requests", "Through this portal, with your consent."), ("We check the documents", "Prescription, licence and any permit FDA requires."), ("Quote and dispatch", "Proforma invoice, then shipping with batch and expiry on record."), ("You track and report", "Follow the order and tell us about any side effect.")],
   meds="Medicines", meds_h="Medicines available through this portal", meds_p="Information for patients and physicians. Prescription medicines, supplied only on a physician's request.",
   how_order="How to order: your physician submits a request. You cannot order directly.",
   avail_note='<strong>Availability in the United States (editable):</strong> supply depends on US law, including FDA rules on importing unapproved drugs and any patents that apply. FDA says that in most circumstances it is illegal for individuals to import drugs into the US for personal use (<a href="https://www.fda.gov/industry/import-basics/personal-importation" rel="noopener">FDA personal importation</a>). [Regulatory Affairs to confirm this product\'s route before launch.]',
   req_btn="Physician request", leaflet="Patient leaflet",
   rules="Country rules", rules_h="Before a request in the United States",
   rule_rows=[("Pathway", "[To confirm with Regulatory Affairs: for example FDA personal importation policy or an expanded access route]"), ("Who may request", "Treating physician licensed in a US state"), ("Documents", "[Prescription, physician licence, any FDA document required]"), ("Lead time", "[To confirm]"), ("Last reviewed", "[Date]")],
   faq="Questions", faqs=[("Can I order a medicine myself?", "No. Requests come from your treating physician. You can share this portal with them."), ("Is my information stored online?", "Reminders and refill plans stay on this device. Requests and side-effect reports go to our team in the live service."), ("What if I have a reaction?", "If it is serious, call 911 now. Then tell your physician and report it here."), ("How is a named-patient order paid?", "We send a proforma invoice after the documents are checked, and payment is by bank transfer. We never store card details."), ("How long does it take?", "It depends on the documents FDA requires for the medicine. [Typical lead time from Regulatory Affairs]")],
   emergency="In an emergency call 911.",
   disclaimer="Supply is subject to US law, a valid prescription and, where required, FDA authorisation. Nothing on this site is medical advice.",
   foot_note="Preview build for internal review, not for publication. All text needs Regulatory, medical and legal review. [US corporate office: address, phone and licence details, to be confirmed.]",
   global_h="Patients in other countries", global_p="This is Bio Health Sciences' official named-patient access site, and physicians outside the United States can ask us here too. Each country's rules decide what we can send, and where a country has no rule card yet we ask you to contact us before requesting. [Country list and rules: Regulatory Affairs. US corporate office details: to be confirmed.]",
   global_link="Portal for Paraguay, in Spanish"),
 "es": dict(
   portal="BHS Acceso para Pacientes", country="Paraguay", back="Sitio corporativo de Bio Health Sciences",
   nav=[("index.html", "Inicio"), ("index.html#medicines", "Medicamentos"), ("request.html", "Para médicos"), ("my-care.html", "Mis medicamentos"), ("my-care.html#track", "Seguir un pedido")],
   cta="Reportar un efecto adverso", skip="Saltar al contenido", menu="Menú",
   title="Acceso para pacientes en Paraguay", lede="Su médico puede pedirnos un medicamento para usted. Aquí puede seguirlo y crear recordatorios.",
   start="Iniciar solicitud médica", mine="Abrir mis medicamentos",
   q=[("send", "Iniciar una solicitud", "Para médicos tratantes"), ("box", "Seguir un pedido", "Referencia y código"), ("bell", "Recordatorios y reposición", "Guardados en su dispositivo"), ("alert", "Reportar un efecto adverso", "Llega a farmacovigilancia")],
   how="Cómo funciona", how_h="Su médico solicita, una persona revisa", how_p="Las solicitudes las hace el médico tratante. Pacientes y cuidadores pueden seguir el pedido, crear recordatorios y reportar efectos adversos.",
   steps=[("Su médico solicita", "Desde este portal, con su consentimiento."), ("Revisamos los documentos", "Receta, matrícula y permisos que exija DINAVISA."), ("Cotización y envío", "Factura proforma y envío con lote y vencimiento registrados."), ("Usted sigue y reporta", "Siga el pedido y avísenos de cualquier efecto adverso.")],
   meds="Medicamentos", meds_h="Medicamentos disponibles en este portal", meds_p="Información para pacientes y médicos. Medicamentos de venta bajo receta, entregados solo a pedido de un médico.",
   how_order="Cómo pedir: su médico envía una solicitud. No es posible pedir directamente.",
   avail_note="<strong>Disponibilidad en Paraguay (editable):</strong> el suministro depende de la ley paraguaya, del permiso de importación que corresponda y de las patentes vigentes. [Asuntos Regulatorios debe confirmar la vía para este producto antes del lanzamiento.]",
   req_btn="Solicitud médica", leaflet="Prospecto para pacientes",
   rules="Reglas del país", rules_h="Antes de una solicitud en Paraguay",
   rule_rows=[("Vía", "[A confirmar con Asuntos Regulatorios: autorización de importación de DINAVISA u otra vía]"), ("Quién puede solicitar", "Médico tratante con matrícula en Paraguay"), ("Documentos", "[Receta, matrícula del médico y permisos requeridos]"), ("Plazo", "[A confirmar]"), ("Última revisión", "[Fecha]")],
   faq="Preguntas", faqs=[("¿Puedo pedir un medicamento yo mismo?", "No. Las solicitudes las hace su médico tratante. Puede compartir este portal con su médico."), ("¿Mis datos se guardan en internet?", "Los recordatorios y planes de reposición quedan en este dispositivo. Las solicitudes y reportes llegan a nuestro equipo en el servicio real."), ("¿Qué hago si tengo una reacción?", "Si es grave, llame ahora al número de emergencias [número a confirmar]. Luego avise a su médico y repórtelo aquí."), ("¿Cómo se paga un pedido?", "Después de revisar los documentos enviamos una factura proforma, y el pago es por transferencia bancaria. Nunca guardamos datos de tarjetas."), ("¿Cuánto demora?", "Depende de los permisos que exija DINAVISA para el medicamento. [Plazo habitual, de Asuntos Regulatorios]")],
   emergency="En una emergencia llame al número de emergencias [a confirmar].",
   disclaimer="El suministro está sujeto a la ley de Paraguay, a una receta válida y, cuando corresponda, a la autorización de DINAVISA. Nada en este sitio es consejo médico.",
   foot_note="Versión preliminar para revisión interna, no publicar. Todo el texto necesita revisión regulatoria, médica y legal, y la traducción, revisión por un hablante nativo."),
}
# extra UI strings for the request and my-care pages
U = {
 "en": dict(ready_h="Have these ready", ready=["The signed prescription", "Your licence number", "Any import document FDA requires", "The patient's consent"], print="Print this checklist",
   req_title="Physician request", req_lede="For treating physicians. Takes about ten minutes; have the prescription ready.",
   stepnames=["Who is asking", "Medicine", "Physician", "Patient", "Documents", "Review"],
   role="I am", roles=[("", "Choose one"), ("physician", "The treating physician"), ("pharmacist", "A hospital pharmacist for the treating physician"), ("patient", "A patient or caregiver")],
   patient_note="Requests come from the treating physician. You can share this page with your physician, and use My medicines for reminders and tracking.",
   next="Continue", back="Back", product="Medicine", choose="Choose a medicine", qty="Number of packs", needed="Needed by",
   phys_name="Full name", email="Email", phone="Phone", lic="Licence number", lic_body="Licensing state or body", hosp="Hospital or clinic",
   otp="In the live service we send a one-time code to this email to confirm it, and our team checks the licence by hand.",
   pt_init="Patient initials", pt_yob="Year of birth", pt_dx="Diagnosis", consent="The patient (or their legal representative) agrees that their details are shared with Bio Health Sciences for this request. [Consent text version and link from Legal]",
   rx="Prescription", permit="Import permit or authorisation, if required", other="Other documents", files_hint="PDF or image. In this preview, files stay in your browser.",
   review="Check and send", confirm="I confirm the information is correct to the best of my knowledge.", send="Send request",
   sent="Preview only: nothing was sent. In the live service our team reviews the request and replies by email.",
   mc_title="My medicines", mc_lede="Reminders, refills and order tracking. Everything you enter here stays on this device.",
   dose_h="Dose reminders", dose_p="Add the times on your prescription. Tap a cavity to mark a dose taken for your own record.",
   time="Time", label_l="Medicine and dose, as written on your prescription", add="Add time", ics="Download calendar reminders", clear="Remove all",
   refill_h="Refill planner", refill_p="Work out when your pack runs out, and get a calendar reminder before it does.",
   per_pack="Doses in one pack", per_day="Doses per day", started="Pack started on", lead="Remind me this many days before",
   plan="Plan my refill", runs_out="Pack runs out", remind_on="Reminder", refill_ics="Download refill reminder",
   track_h="Track an order", track_p="Use the reference and code from your confirmation email. Demo in this preview: reference BHS-DEMO, code 123456.",
   ref="Order reference", code="One-time code", track_btn="Track order",
   track_steps=["Request received", "Documents checked", "Quote accepted", "Dispatched", "Delivered"],
   nomatch="No order matches this reference and code. Check both and try again.",
   adr_h="Report a side effect", adr_p="Tell us what happened. Our pharmacovigilance team may contact you for more detail.",
   adr_who="Who is reporting", adr_whos=[("", "Choose one"), ("patient", "Patient"), ("caregiver", "Caregiver"), ("hcp", "Healthcare professional")],
   adr_contact="Email or phone to reach you", adr_age="Patient's age", adr_med="Medicine and batch number (on the pack)", adr_what="What happened, and when", adr_send="Send report",
   adr_sent="Preview only: nothing was sent. In the live service this goes to pharmacovigilance.",
   doctor_h="When to see a doctor", doctor_p="Stop and get urgent help for trouble breathing, swelling of the face or throat, or a severe rash. For anything else that worries you, contact your physician. [Product-specific warning signs from the approved label]",
   nodoses="No dose times yet. Add the times on your prescription.", days=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]),
 "es": dict(ready_h="Tenga a mano", ready=["La receta firmada", "Su número de matrícula", "El permiso de importación, si se requiere", "El consentimiento del paciente"], print="Imprimir esta lista",
   req_title="Solicitud médica", req_lede="Para médicos tratantes. Toma unos diez minutos; tenga la receta a mano.",
   stepnames=["Quién solicita", "Medicamento", "Médico", "Paciente", "Documentos", "Revisión"],
   role="Soy", roles=[("", "Elija una opción"), ("physician", "El médico tratante"), ("pharmacist", "Farmacéutico hospitalario, para el médico tratante"), ("patient", "Paciente o cuidador")],
   patient_note="Las solicitudes las hace el médico tratante. Puede compartir esta página con su médico y usar Mis medicamentos para recordatorios y seguimiento.",
   next="Continuar", back="Atrás", product="Medicamento", choose="Elija un medicamento", qty="Número de envases", needed="Se necesita para",
   phys_name="Nombre completo", email="Correo electrónico", phone="Teléfono", lic="Número de matrícula", lic_body="Entidad que otorga la matrícula", hosp="Hospital o clínica",
   otp="En el servicio real enviamos un código a este correo para confirmarlo, y nuestro equipo verifica la matrícula manualmente.",
   pt_init="Iniciales del paciente", pt_yob="Año de nacimiento", pt_dx="Diagnóstico", consent="El paciente (o su representante legal) acepta que sus datos se compartan con Bio Health Sciences para esta solicitud. [Versión y enlace del consentimiento, del área Legal]",
   rx="Receta", permit="Permiso o autorización de importación, si se requiere", other="Otros documentos", files_hint="PDF o imagen. En esta versión preliminar, los archivos quedan en su navegador.",
   review="Revisar y enviar", confirm="Confirmo que la información es correcta a mi leal saber.", send="Enviar solicitud",
   sent="Versión preliminar: no se envió nada. En el servicio real, nuestro equipo revisa la solicitud y responde por correo.",
   mc_title="Mis medicamentos", mc_lede="Recordatorios, reposición y seguimiento de pedidos. Lo que escriba aquí queda en este dispositivo.",
   dose_h="Recordatorios de dosis", dose_p="Agregue los horarios de su receta. Toque una celda para marcar una dosis tomada, solo para su registro.",
   time="Hora", label_l="Medicamento y dosis, como figura en su receta", add="Agregar horario", ics="Descargar recordatorios de calendario", clear="Borrar todo",
   refill_h="Plan de reposición", refill_p="Calcule cuándo se termina su envase y reciba un recordatorio antes.",
   per_pack="Dosis por envase", per_day="Dosis por día", started="Envase empezado el", lead="Avisarme con estos días de anticipación",
   plan="Calcular reposición", runs_out="El envase se termina", remind_on="Recordatorio", refill_ics="Descargar recordatorio",
   track_h="Seguir un pedido", track_p="Use la referencia y el código de su correo de confirmación. Demostración: referencia BHS-DEMO, código 123456.",
   ref="Referencia del pedido", code="Código", track_btn="Seguir pedido",
   track_steps=["Solicitud recibida", "Documentos revisados", "Cotización aceptada", "Enviado", "Entregado"],
   nomatch="Ningún pedido coincide con esta referencia y código. Revise ambos e intente otra vez.",
   adr_h="Reportar un efecto adverso", adr_p="Cuéntenos qué pasó. Nuestro equipo de farmacovigilancia puede contactarle para más detalles.",
   adr_who="Quién reporta", adr_whos=[("", "Elija una opción"), ("patient", "Paciente"), ("caregiver", "Cuidador"), ("hcp", "Profesional de salud")],
   adr_contact="Correo o teléfono de contacto", adr_age="Edad del paciente", adr_med="Medicamento y número de lote (en el envase)", adr_what="Qué pasó y cuándo", adr_send="Enviar reporte",
   adr_sent="Versión preliminar: no se envió nada. En el servicio real, esto llega a farmacovigilancia.",
   doctor_h="Cuándo consultar a un médico", doctor_p="Busque ayuda urgente si tiene dificultad para respirar, hinchazón de cara o garganta, o una erupción grave. Ante cualquier otra preocupación, consulte a su médico. [Señales de alarma del prospecto aprobado]",
   nodoses="Aún no hay horarios. Agregue los horarios de su receta.", days=["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]),
}

def portal_head(code, lang, title, desc):
    return head(title, desc, "../", lang)

def portal_header(code, t, current):
    other = ("../py/index.html", "Paraguay (español)", "es") if code == "us" else ("../us/index.html", "United States (English)", "en")
    items = t["nav"]
    cur = current
    return f'''<a class="skip" href="#main">{E(t["skip"])}</a>
<nav class="portal-bar" aria-label="{E(t["back"])} / {E(other[1])}"><div class="wrap"><a href="../index.html">{E(t["back"])}</a><a href="{other[0]}" hreflang="{other[2]}" lang="{other[2]}">{E(other[1])}</a></div></nav>
<header class="site-header"><div class="wrap">
  <a class="brand" href="index.html"><img src="../img/logo-64.png" alt="" width="34" height="34"><span class="brand-name">{E(t["portal"])}<small>{E(t["country"])}</small></span></a>
  <nav class="nav nav-desktop" aria-label="Portal">{nav_list(items, cur, ("my-care.html#report", t["cta"]))}</nav>
  <details class="nav nav-toggle"><summary>{E(t["menu"])}</summary><nav aria-label="Portal, small screens">{nav_list(items, cur, ("my-care.html#report", t["cta"]))}</nav></details>
</div></header>
<main id="main">'''

def portal_footer(t):
    return f'''</main>
<footer class="site-footer"><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="index.html"><img src="../img/logo-64.png" alt="" width="34" height="34"><span class="brand-name">{E(t["portal"])}<small>{E(t["country"])}</small></span></a>
      <p class="small" style="margin-top:var(--s4)">{E(t["disclaimer"])}</p><p><a class="adr-link" href="my-care.html#report">{E(t["cta"])}</a></p></div>
    <div><h2>{E(t["nav"][1][1])}</h2><ul><li><a href="index.html#medicines">{E(t["meds_h"])}</a></li></ul></div>
    <div><h2>{E(t["nav"][2][1])}</h2><ul><li><a href="request.html">{E(t["start"])}</a></li><li><a href="index.html#rules">{E(t["rules"])}</a></li></ul></div>
    <div><h2>{E(t["nav"][3][1])}</h2><ul><li><a href="my-care.html">{E(t["mine"])}</a></li><li><a href="my-care.html#track">{E(t["nav"][4][1])}</a></li></ul></div>
  </div>
  <p class="legal small">{E(t["foot_note"])} [Company address, licence numbers, privacy notice]</p>
</div></footer>
<script src="../js/site.js" defer></script>
</body></html>
'''

def portal_products(code):
    return [k for k in PORTAL_PRODUCTS[code] if PRODUCTS[k]["status"] != "pipeline"]

def portal_index(code, lang):
    t = T[lang]
    quick = "".join(f'<a href="{h}">{icon(i)}<strong>{E(a)}</strong><span>{E(b)}</span></a>' for (i, a, b), h in zip(t["q"], ["request.html", "my-care.html#track", "my-care.html", "my-care.html#report"]))
    steps = "".join(f'<li><div><h3>{E(a)}</h3><p>{E(b)}</p></div></li>' for a, b in t["steps"])
    cards = "".join(product_card(k, "../", f'<a class="btn btn-primary" href="request.html?product={k}">{E(t["req_btn"])}</a><span class="small muted">[{E(t["leaflet"])}]</span>', lang).replace('</div>\n  <div class="foot">', f'<p class="editable" style="margin-top:var(--s3)">{t["avail_note"]}</p></div>\n  <div class="foot">', 1) for k in portal_products(code))
    rules = "".join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a, b in t["rule_rows"])
    faqs = "".join(f'<details class="card" style="margin-bottom:var(--s3)"><summary><strong>{E(q)}</strong></summary><p style="margin:var(--s3) 0 0">{E(a)}</p></details>' for q, a in t["faqs"])
    body = f'''
<section class="page-head"><div class="wrap head-split"><div>
  <span class="country-tag">{E(t["country"])}</span>
  <h1 style="margin-top:var(--s4)">{E(t["title"])}</h1>
  <p class="lede">{E(t["lede"])}</p>
  <div class="actions"><a class="btn btn-primary" href="request.html">{E(t["start"])}</a><a class="btn btn-quiet" href="my-care.html">{E(t["mine"])}</a></div>
</div>{mascot("wave", "../", lang=lang)}</div></section>
<section class="section" style="padding-top:0"><div class="wrap"><nav class="quick" aria-label="{E(t["how"])}">{quick}</nav></div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">{E(t["how"])}</span><h2>{E(t["how_h"])}</h2><p class="muted">{E(t["how_p"])}</p><p class="notice notice-urgent small">{E(t["emergency"])}</p></div>
  <ol class="steps">{steps}</ol>
</div></section>
<section class="section" id="medicines"><div class="wrap">
  <div class="section-head"><div><span class="label">{E(t["meds"])}</span><h2>{E(t["meds_h"])}</h2></div><p class="muted">{E(t["meds_p"])} {E(t["how_order"])}</p></div>
  <div class="shelf">{cards}</div>
</div></section>
<section class="section" id="rules"><div class="wrap split">
  <div><span class="label">{E(t["rules"])}</span><h2>{E(t["rules_h"])}</h2></div>
  <div class="panel rule-card"><dl>{rules}</dl></div>
</div></section>
{(f'<section class="section"><div class="wrap split"><div><span class="label">{E(t["global_h"])}</span></div><div><p>{E(t["global_p"])}</p><p><a class="btn btn-quiet" href="../py/index.html" hreflang="es" lang="es">{E(t["global_link"])}</a></p></div></div></section>' if t.get("global_h") else "")}
<section class="section"><div class="wrap split"><div><span class="label">{E(t["faq"])}</span></div><div>{faqs}</div></div></section>
'''
    write(f"{code}/index.html", portal_head(code, lang, f'{t["portal"]}: {t["country"]}', t["lede"]) + portal_header(code, t, "index.html") + body + portal_footer(t))

def field(id_, label, typ="text", req=True, extra="", hint="", review=None):
    rv = f' data-review="{E(review or label)}"' if review is not False else ""
    h = f'<p class="hint" id="{id_}-hint">{E(hint)}</p>' if hint else ""
    db = f' aria-describedby="{id_}-hint"' if hint else ""
    return f'<div class="field"><label for="{id_}">{E(label)}</label>{h}<input id="{id_}" type="{typ}"{" required" if req else ""}{db}{rv} {extra}><p class="error" id="{id_}-err"></p></div>'

def portal_request(code, lang):
    t, u = T[lang], U[lang]
    pills = "".join(f"<li>{E(s)}</li>" for s in u["stepnames"])
    roles = "".join(f'<option value="{v}">{E(n)}</option>' for v, n in u["roles"])
    pp = lambda k: {**PRODUCTS[k], **(PRODUCTS_ES.get(k, {}) if lang == "es" else {})}
    prods = "".join(f'<option value="{k}">{E(pp(k)["brand"])}, {E(pp(k)["inn"])} {E(pp(k)["strength"])}</option>' for k in portal_products(code))
    nav = lambda first=False: f'<div class="actions">{"" if first else f"<button class=\"btn btn-quiet\" type=\"button\" data-go=\"back\">{E(u["back"])}</button>"}<button class="btn btn-primary" type="button" data-go="next">{E(u["next"])}</button></div>'
    body = f'''
<section class="page-head"><div class="wrap"><span class="country-tag">{E(t["country"])}</span><h1 style="margin-top:var(--s4)">{E(u["req_title"])}</h1><p class="lede">{E(u["req_lede"])}</p></div></section>
<section class="section" style="padding-top:0"><div class="wrap split">
  <form class="panel" id="npa-form" data-sent="{E(u["sent"])}" novalidate>
    <ol class="stepper" aria-label="{E(u["req_title"])}">{pills}</ol>
    <fieldset class="form-step"><h2>{E(u["stepnames"][0])}</h2>
      <div class="field"><label for="role">{E(u["role"])}</label><select id="role" required data-review="{E(u["role"])}">{roles}</select><p class="error" id="role-err"></p></div>
      <p class="notice notice-info small" id="patient-note" hidden>{E(u["patient_note"])} <a href="my-care.html">{E(t["mine"])}</a></p>
      {nav(True)}</fieldset>
    <fieldset class="form-step"><h2>{E(u["stepnames"][1])}</h2>
      <div class="field"><label for="product">{E(u["product"])}</label><select id="product" required data-review="{E(u["product"])}"><option value="">{E(u["choose"])}</option>{prods}</select><p class="error" id="product-err"></p></div>
      <div class="row-2">{field("qty", u["qty"], "number", True, 'min="1" max="24" inputmode="numeric"')}{field("needed", u["needed"], "date", False)}</div>
      {nav()}</fieldset>
    <fieldset class="form-step"><h2>{E(u["stepnames"][2])}</h2>
      <div class="row-2">{field("ph-name", u["phys_name"], "text", True, 'autocomplete="name"')}{field("ph-email", u["email"], "email", True, 'autocomplete="email"', u["otp"])}
      {field("ph-phone", u["phone"], "tel", False, 'autocomplete="tel"')}{field("ph-lic", u["lic"])}{field("ph-body", u["lic_body"])}{field("ph-hosp", u["hosp"], "text", False, 'autocomplete="organization"')}</div>
      {nav()}</fieldset>
    <fieldset class="form-step"><h2>{E(u["stepnames"][3])}</h2>
      <div class="row-2">{field("pt-init", u["pt_init"], "text", True, 'maxlength="4" autocomplete="off"')}{field("pt-yob", u["pt_yob"], "number", True, 'min="1900" max="2026" inputmode="numeric"')}</div>
      {field("pt-dx", u["pt_dx"])}
      <div class="field"><label class="check"><input id="pt-consent" type="checkbox" required>{E(u["consent"])}</label><p class="error" id="pt-consent-err"></p></div>
      {nav()}</fieldset>
    <fieldset class="form-step"><h2>{E(u["stepnames"][4])}</h2><p class="hint small muted">{E(u["files_hint"])}</p>
      {field("doc-rx", u["rx"], "file", True, 'accept=".pdf,image/*"')}{field("doc-permit", u["permit"], "file", False, 'accept=".pdf,image/*"')}{field("doc-other", u["other"], "file", False, 'accept=".pdf,image/*" multiple')}
      {nav()}</fieldset>
    <fieldset class="form-step"><h2>{E(u["review"])}</h2><dl class="facts" id="review-list"></dl>
      <div class="field" style="margin-top:var(--s5)"><label class="check"><input id="confirm" type="checkbox" required>{E(u["confirm"])}</label><p class="error" id="confirm-err"></p></div>
      <div class="actions"><button class="btn btn-quiet" type="button" data-go="back">{E(u["back"])}</button><button class="btn btn-primary" type="submit">{E(u["send"])}</button></div>
      <p class="status" role="status"></p></fieldset>
  </form>
  <aside><div class="notice notice-info" style="margin-bottom:var(--s5)"><h2 style="font-size:var(--t-h3)">{E(u["ready_h"])}</h2><ul class="small">{"".join(f"<li>{E(x)}</li>" for x in u["ready"])}</ul><button class="btn btn-quiet no-print" type="button" onclick="print()">{E(u["print"])}</button></div>
  <div class="panel rule-card"><h2 style="font-size:var(--t-h3)">{E(t["rules_h"])}</h2><dl>{"".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in t["rule_rows"])}</dl></div>
  <p class="small muted" style="margin-top:var(--s4)">{E(t["disclaimer"])}</p></aside>
</div></section>
'''
    write(f"{code}/request.html", portal_head(code, lang, f'{u["req_title"]}: {t["portal"]}', u["req_lede"]) + portal_header(code, t, "request.html") + body + portal_footer(t))

def portal_care(code, lang):
    t, u = T[lang], U[lang]
    whos = "".join(f'<option value="{v}">{E(n)}</option>' for v, n in u["adr_whos"])
    steps = json.dumps(u["track_steps"], ensure_ascii=False)
    body = f'''
<section class="page-head"><div class="wrap head-split"><div><span class="country-tag">{E(t["country"])}</span><h1 style="margin-top:var(--s4)">{E(u["mc_title"])}</h1><p class="lede">{E(u["mc_lede"])}</p></div>{mascot("point", "../", lang=lang)}</div></section>
<section class="section" style="padding-top:0" id="reminders" data-days='{json.dumps(u["days"], ensure_ascii=False)}' data-empty="{E(u["nodoses"])}"><div class="wrap split">
  <div><h2>{E(u["dose_h"])}</h2><p class="muted">{E(u["dose_p"])}</p>
    <div id="dose-fields" class="panel"><div class="row-2">{field("dose-time", u["time"], "time", True, "", "", False)}{field("dose-label", u["label_l"], "text", True, "", "", False)}</div>
    <div class="actions" style="margin-top:0"><button class="btn btn-primary" type="button" id="dose-add">{E(u["add"])}</button><button class="btn btn-quiet" type="button" id="dose-ics">{E(u["ics"])}</button><button class="linkish" type="button" id="dose-clear">{E(u["clear"])}</button></div>
    <p class="status" id="rem-status" role="status"></p></div></div>
  <div><ul class="dose-list" id="dose-list"></ul><div class="blister" id="blister" aria-label="{E(u["dose_h"])}"></div></div>
</div></section>
<section class="section" id="refill"><div class="wrap split">
  <div><h2>{E(u["refill_h"])}</h2><p class="muted">{E(u["refill_p"])}</p></div>
  <form class="panel" id="refill-form" novalidate>
    <div class="row-2">{field("rf-pack", u["per_pack"], "number", True, 'min="1" max="1000" inputmode="numeric"', "", False)}{field("rf-day", u["per_day"], "number", True, 'min="0.25" max="24" step="0.25" inputmode="decimal"', "", False)}
    {field("rf-start", u["started"], "date", True, "", "", False)}{field("rf-lead", u["lead"], "number", True, 'min="0" max="60" value="7" inputmode="numeric"', "", False)}</div>
    <button class="btn btn-primary" type="submit">{E(u["plan"])}</button>
    <div class="refill-out" id="refill-out" hidden><div><span class="small muted">{E(u["runs_out"])}</span><b id="rf-out"></b></div><div><span class="small muted">{E(u["remind_on"])}</span><b id="rf-rem"></b></div></div>
    <button class="btn btn-quiet" type="button" id="rf-ics" hidden>{E(u["refill_ics"])}</button>
    <p class="status" id="rf-status" role="status"></p>
  </form>
</div></section>
<section class="section" id="track"><div class="wrap split">
  <div><h2>{E(u["track_h"])}</h2><p class="muted">{E(u["track_p"])}</p></div>
  <form class="panel" id="track-form" data-steps='{steps}' data-nomatch="{E(u["nomatch"])}" novalidate>
    <div class="row-2">{field("tr-ref", u["ref"], "text", True, 'autocomplete="off" spellcheck="false"', "", False)}{field("tr-code", u["code"], "text", True, 'inputmode="numeric" autocomplete="one-time-code"', "", False)}</div>
    <button class="btn btn-primary" type="submit">{E(u["track_btn"])}</button>
    <div id="track-out" aria-live="polite"></div>
  </form>
</div></section>
<section class="section" id="report"><div class="wrap split">
  <div><h2>{E(u["adr_h"])}</h2><p class="muted">{E(u["adr_p"])}</p><p class="notice notice-urgent small">{E(t["emergency"])}</p>
    <div class="notice" style="margin-top:var(--s4)"><h3 style="font-size:var(--t-base)">{E(u["doctor_h"])}</h3><p class="small" style="margin:0">{E(u["doctor_p"])}</p></div></div>
  <form class="panel" data-preview="{E(u["adr_sent"])}" novalidate>
    <div class="field"><label for="adr-who">{E(u["adr_who"])}</label><select id="adr-who" required>{whos}</select><p class="error" id="adr-who-err"></p></div>
    <div class="row-2">{field("adr-contact", u["adr_contact"], "text", True, 'autocomplete="email"', "", False)}{field("adr-age", u["adr_age"], "number", False, 'min="0" max="120"', "", False)}</div>
    {field("adr-med", u["adr_med"], "text", True, "", "", False)}
    <div class="field"><label for="adr-what">{E(u["adr_what"])}</label><textarea id="adr-what" required></textarea><p class="error" id="adr-what-err"></p></div>
    <button class="btn btn-primary" type="submit">{E(u["adr_send"])}</button><p class="status" role="status"></p>
  </form>
</div></section>
'''
    write(f"{code}/my-care.html", portal_head(code, lang, f'{u["mc_title"]}: {t["portal"]}', u["mc_lede"]) + portal_header(code, t, "my-care.html") + body + portal_footer(t))


# ----------------------------------------------------------------------------------------------
# NEWSROOM, PRIVACY, STRUCTURED DATA, llms.txt
# ----------------------------------------------------------------------------------------------
BOILERPLATE = ("Bio Health Sciences (BHS) is the global wing of Bio Pharma Bangladesh, started in 2026 and led by Chief Executive Officer Monjurul Alam. "
               "BHS supplies generic medicines in oncology, cardiometabolic, CNS, dermatology and biologics to distributors, licensees, institutions and, "
               "through physician requests, to named patients abroad. Its parent company has made medicines in Bangladesh since 1999.")
RELEASES = [dict(slug="2026-12-31-bhs-launch", date="2026-12-31", date_text="31 December 2026", status="Draft, embargoed until 31 December 2026",
                 title="Bio Health Sciences launches as the global wing of Bio Pharma Bangladesh",
                 sub="The new company takes Bio Pharma's generics to partners worldwide, with patient access portals in the United States and Paraguay.")]

def newsroom():
    items = "".join(f'''<article class="card door"><span class="tag tag-warn" style="justify-self:start">{E(r["status"])}</span><p class="small muted" style="margin:0"><time datetime="{r["date"]}">{r["date_text"]}</time></p>
      <h3><a href="press/{r["slug"]}.html">{E(r["title"])}</a></h3><p class="muted">{E(r["sub"])}</p></article>''' for r in RELEASES)
    body = f'''
<section class="page-head"><div class="wrap"><span class="label">Newsroom</span><h1>News and press releases</h1>
  <p class="lede">Announcements from Bio Health Sciences, a media kit and the people to call.</p></div></section>
<section class="section" style="padding-top:0"><div class="wrap">
  <div class="section-head"><div><h2>Press releases</h2></div><p class="muted">Drafts stay marked until the release date and legal approval.</p></div>
  <div class="grid-2">{items}<div class="card">{slot("product and partnership releases, each with medical, legal and regulatory approval before publication.")}</div></div>
</div></section>
<section class="section" id="media-kit"><div class="wrap split">
  <div><span class="label">Media kit</span><h2>Logos, pack shots and boilerplate</h2><p class="muted">Free to use in coverage of Bio Health Sciences. Please do not change the logo's colours or shape.</p></div>
  <div class="grid-2">
    <div class="card"><div class="logo-pair"><img src="img/logo-180.png" alt="Bio Health Sciences logo, flat version: a green and blue cross with a figure" width="90" height="90"><img src="img/logo-gradient-512.png" alt="Bio Health Sciences logo, gradient version" width="90" height="90" loading="lazy"></div><h3 style="margin-top:var(--s4)">Logo</h3><p class="small">Flat version: <a href="img/logo-512.png" download>PNG, 512 px</a>, <a href="img/logo-180.png" download>PNG, 180 px</a><br>Gradient version: <a href="img/logo-gradient-512.png" download>PNG, 512 px</a></p></div>
    <div class="card"><h3>Brand colours</h3><ul class="small" style="list-style:none;padding:0;margin:0;display:grid;gap:var(--s2)">
      <li><span class="swatch" style="--sw:var(--green-bright)"></span> Cross green <span class="mono">#2C8A1E</span></li><li><span class="swatch" style="--sw:var(--accent)"></span> Cross blue <span class="mono">#0B4EA2</span></li><li><span class="swatch" style="--sw:var(--deep)"></span> Deep navy <span class="mono">#0A2238</span></li></ul></div>
    <div class="card"><h3>Pack shots</h3><p class="small"><a href="img/osimo.jpg" download>Osimo</a><br><a href="img/xlimo-t.jpg" download>Xlimo-T syringe</a><br><a href="img/xlimo-t-box.jpg" download>Xlimo-T carton</a><br><a href="img/hexpot-silver.jpg" download>Hex pot concept</a></p></div>
    <div class="card"><img src="mascot/mascot-avatar.png" alt="" width="80" height="80"><h3 style="margin-top:var(--s3)">Mascot</h3><p class="small"><a href="mascot.html">Meet {MASCOT}</a><br><a href="mascot/mascot-wave.png" download>Wave pose, PNG</a><br><a href="mascot/mascot.glb" download>3D model, GLB</a></p></div>
    <div class="card"><h3>Boilerplate</h3><p class="small">{E(BOILERPLATE)}</p></div>
  </div>
</div></section>
<section class="section" id="media-contact"><div class="wrap split">
  <div><span class="label">Media contact</span><h2>Talk to our press team</h2></div>
  {slot("media contact: name, role, email and phone, with hours in Bangladesh time.")}
</div></section>
'''
    write("newsroom.html", head("Newsroom: Bio Health Sciences", "Press releases, media kit and media contacts for Bio Health Sciences, the global wing of Bio Pharma Bangladesh.", "") + company_header("newsroom.html") + body + company_footer())

def press_release(r):
    body = f'''
<article>
<section class="page-head"><div class="wrap" style="max-width:860px">
  <div class="notice notice-urgent small" role="note" style="margin-bottom:var(--s5)"><strong>{E(r["status"])}.</strong> Internal draft, not for distribution. Needs the CEO's approval and legal review.</div>
  <span class="label">Press release</span><h1>{E(r["title"])}</h1><p class="lede">{E(r["sub"])}</p>
  <p class="small muted"><time datetime="{r["date"]}">{r["date_text"]}</time></p>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap" style="max-width:860px">
  <p><strong>Dhaka, Bangladesh, {r["date_text"]}.</strong> Bio Pharma Bangladesh today launched Bio Health Sciences (BHS), its global wing for export, licensing, contract manufacturing and named-patient access. The company is led by Chief Executive Officer Monjurul Alam.</p>
  <p>BHS starts with generic medicines in five therapy areas: oncology, cardiometabolic, CNS, dermatology and biologics. Business partners can source finished products, license dossiers or use Bio Pharma's manufacturing capacity, with registration support in their own markets.</p>
  <p>Patients abroad can reach BHS medicines through their treating physician. Patient access portals open in the United States, in English, and in Paraguay, in Spanish, where the law of each country allows named-patient supply. Each portal offers dose reminders, a refill planner, order tracking and side-effect reporting.</p>
  {slot("quote from Monjurul Alam, Chief Executive Officer, written and approved by him.")}
  <p style="margin-top:var(--s4)">BHS builds on Bio Pharma's quality record. Its quality control laboratory follows Good Laboratory Practice, and six of its products have been studied for bioequivalence at a US-FDA-approved contract research organisation, the company states.</p>
  <p>The company is also developing Nirog.AI, health software that links pack verification, side-effect reports and patient medicine records.</p>
  {slot("launch products, markets and partner names approved for this release.")}
  <h2 style="font-size:var(--t-h3);margin-top:var(--s7)">About Bio Health Sciences</h2><p>{E(BOILERPLATE)}</p>
  <h2 style="font-size:var(--t-h3)">Media contact</h2>{slot("name, email and phone of the press contact.")}
  <p class="actions"><a class="btn btn-quiet" href="../newsroom.html">Back to the newsroom</a><a class="btn btn-quiet" href="../newsroom.html#media-kit">Media kit</a></p>
</div></section>
</article>
'''
    write(f"press/{r['slug']}.html", head(f"{r['title']}: Bio Health Sciences newsroom", r["sub"], "../") + company_header("", "../") + body + company_footer("../"))


def mascot_page():
    body = f'''
<section class="page-head"><div class="wrap head-split"><div>
  <span class="label">Our mascot</span><h1>Meet {MASCOT}</h1>
  <p class="lede">{MASCOT} is the figure from our logo, stepped off the cross to guide patients and visitors through our tools. The plus on its head, the badge and the courier bag say what we do: carry medicines safely across borders.</p>
  <p class="small muted">{MASCOT} is a working name. The company chooses the final name.</p>
</div>{mascot("wave")}</div></section>
<section class="section" style="padding-top:var(--s4)"><div class="wrap">
  <div class="section-head"><div><h2>Turn {MASCOT} around</h2></div><p class="muted">Drag to turn the 3D model. It is the same model the Blender script in tools/ builds.</p></div>
  <div class="viewer panel" id="mascot-viewer" data-model="mascot/mascot.glb"><canvas aria-label="3D model of {MASCOT}; drag to turn" role="img"></canvas>
    <p class="small muted viewer-note">The 3D view needs WebGL. The pictures below show the same character.</p></div>
  <div class="grid-3" style="margin-top:var(--s6)">
    <figure class="card" style="margin:0">{mascot("rest")}<figcaption>Rest: page headers and empty states</figcaption></figure>
    <figure class="card" style="margin:0">{mascot("wave")}<figcaption>Wave: welcome screens</figcaption></figure>
    <figure class="card" style="margin:0">{mascot("point")}<figcaption>Point, with a wink: guiding to the next step in a tool</figcaption></figure>
    <figure class="card" style="margin:0">{mascot("cheer")}<figcaption>Cheer: a request sent or a refill booked</figcaption></figure>
    <figure class="card" style="margin:0">{mascot("think")}<figcaption>Think: the 404 page, search with no results and help</figcaption></figure>
    <figure class="card" style="margin:0"><picture class="mascot"><source srcset="mascot/mascot-avatar.webp" type="image/webp"><img src="mascot/mascot-avatar.png" alt="{MASCOT}'s head, used as a small avatar" width="256" height="256" loading="lazy" decoding="async"></picture><figcaption>Avatar: chat replies, notifications and app icons</figcaption></figure>
  </div>
  <h3 style="margin-top:var(--s7)">Turnaround</h3>
  <figure class="card" style="margin:0"><picture><source srcset="mascot/mascot-turnaround.webp" type="image/webp"><img src="mascot/mascot-turnaround.png" alt="{MASCOT} from the front, three-quarter, side and back" width="1680" height="420" loading="lazy" decoding="async" style="width:100%;height:auto"></picture><figcaption>Front, three-quarter, side and back, so every artist draws the same character.</figcaption></figure>
</div></section>
<section class="section"><div class="wrap grid-3">
  <div class="card"><h3>Silhouette</h3><p class="small">The plus-shaped tuft and the round head make {MASCOT} recognisable as a black shape, even at app-icon size.</p></div>
  <div class="card"><h3>Face</h3><p class="small">Big eyes with light in them, brows that move, soft cheeks. Most of the feeling comes from the brows and the mouth.</p></div>
  <div class="card"><h3>Story</h3><p class="small">The courier bag stands for shipping medicines to named patients abroad. It never shows medicine, only the BHS plus.</p></div>
</div></section>
<section class="section"><div class="wrap grid-2">
  <div class="card"><h3>Where {MASCOT} appears</h3><ul class="small"><li>Patient portal welcome screens</li><li>Reminders, refills and tracking tools</li><li>Health tech pages and onboarding</li><li>The 404 page and empty states</li><li>Event stands, stickers and staff badges</li></ul></div>
  <div class="card"><h3>Where {MASCOT} never appears</h3><ul class="small"><li>Next to a prescription medicine, its pack or its claims</li><li>In dosing, side-effect or safety messages</li><li>Holding, eating or pointing at a pill or syringe</li><li>In anything aimed at children about medicines</li><li>In clinician tools, which stay calm and plain</li></ul></div>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">Voice</span><h2>How {MASCOT} talks</h2></div>
  <div><p>Short, kind and plain. {MASCOT} explains the next step and where help is, and never gives medical advice, jokes about illness or promises results.</p>
  <div class="grid-2"><div class="notice" style="background:var(--green-soft)"><p class="small" style="margin:0"><strong>Like this:</strong> Add the times from your prescription, and I'll remind you.</p></div>
  <div class="notice notice-urgent"><p class="small" style="margin:0"><strong>Not like this:</strong> Take this and you'll feel great today.</p></div></div></div>
</div></section>
'''
    extra = '<link rel="modulepreload" href="js/mascot.min.js">\n'
    write("mascot.html", head(f"Meet {MASCOT}: the Bio Health Sciences mascot", f"{MASCOT} is the Bio Health Sciences mascot, the figure from the logo, who guides patients through the company's tools.", "", extra=extra)
          + company_header("mascot.html") + body + company_footer("", '<script type="module" src="js/mascot.min.js"></script>\n'))

def privacy():
    body = f'''
<section class="page-head"><div class="wrap"><span class="label">Privacy</span><h1>How we handle your information</h1>
  <p class="lede">A short summary while the full notice is written with our legal team.</p></div></section>
<section class="section" style="padding-top:0"><div class="wrap" style="max-width:860px">
  <ul class="module-list">
    <li>{icon("bell")}<div><h3>Reminders stay on your device</h3><p>Dose times, refill plans and the dose grid are kept in your browser only, and you can clear them at any time.</p></div></li>
    <li>{icon("shield")}<div><h3>Health information only when needed</h3><p>Named-patient requests and side-effect reports collect the minimum details, which go only to the teams that handle them.</p></div></li>
    <li>{icon("chart")}<div><h3>No health data in analytics</h3><p>Visitor statistics never include health information, form contents or anything in the web address.</p></div></li>
  </ul>
  <div style="margin-top:var(--s6)">{slot("full privacy notice from Legal: controller, purposes, legal basis per country (including US and Paraguay rules), retention, rights, data region and contact.")}</div>
</div></section>
'''
    write("privacy.html", head("Privacy: Bio Health Sciences", "How Bio Health Sciences handles personal and health information.", "") + company_header("privacy.html") + body + company_footer())

def drug_ld(k, lang="en"):
    p = {**PRODUCTS[k], **(PRODUCTS_ES.get(k, {}) if lang == "es" else {})}
    return {"@type": "Drug", "name": p["brand"], "nonProprietaryName": p["inn"], "activeIngredient": p["inn"], "dosageForm": p["form"],
            "strength": p["strength"], "prescriptionStatus": "https://schema.org/PrescriptionOnly", "manufacturer": {"@id": ORG_ID},
            "image": f"{SITE}/img/{p['img']}.jpg"}

def register_structured_data():
    org = {"@context": "https://schema.org", "@type": "Organization", "@id": ORG_ID, "name": "Bio Health Sciences", "alternateName": "BHS",
           "url": SITE + "/", "logo": f"{SITE}/img/logo-512.png", "foundingDate": "2026", "description": BOILERPLATE,
           "parentOrganization": {"@type": "Organization", "name": "Biopharma Limited", "alternateName": "Bio Pharma Bangladesh", "foundingDate": "1999", "url": "https://www.biopharmabd.com/"},
           "knowsAbout": ["Generic medicines", "Oncology", "Cardiometabolic medicines", "CNS medicines", "Dermatology", "Biologics", "Named patient access", "Contract manufacturing", "Dossier licensing"],
           "areaServed": ["United States", "Paraguay", "Worldwide"]}
    ld("index.html", org, {"@context": "https://schema.org", "@type": "WebSite", "name": "Bio Health Sciences", "url": SITE + "/", "publisher": {"@id": ORG_ID}, "inLanguage": ["en", "es"]})
    ld("about.html", {"@context": "https://schema.org", "@type": "AboutPage", "url": url("about.html"), "about": {"@id": ORG_ID}, "dateModified": "2026-12-16"},
       {"@context": "https://schema.org", "@type": "Person", "name": "Monjurul Alam", "jobTitle": "Chief Executive Officer", "worksFor": {"@id": ORG_ID}})
    ld("portfolio.html", {"@context": "https://schema.org", "@type": "ItemList", "name": "Bio Health Sciences portfolio",
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": drug_ld(k)} for i, k in enumerate(k for k in PRODUCTS if PRODUCTS[k]["status"] != "pipeline")]})
    ld("partners.html", {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in PARTNER_FAQ]})
    ld("health-tech.html", {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Nirog.AI", "applicationCategory": "HealthApplication",
       "operatingSystem": "Web", "publisher": {"@id": ORG_ID}, "description": "Pack verification, pharmacovigilance and patient medicine records, in development."})
    ld("newsroom.html", {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Bio Health Sciences newsroom", "url": url("newsroom.html"), "publisher": {"@id": ORG_ID}})
    for r in RELEASES:
        ld(f"press/{r['slug']}.html", {"@context": "https://schema.org", "@type": "NewsArticle", "headline": r["title"], "description": r["sub"], "datePublished": r["date"],
           "creativeWorkStatus": "Draft", "image": f"{SITE}/img/poster.jpg", "author": {"@id": ORG_ID}, "publisher": {"@type": "Organization", "@id": ORG_ID, "name": "Bio Health Sciences", "logo": {"@type": "ImageObject", "url": f"{SITE}/img/logo-512.png"}}})
    for code, lang in (("us", "en"), ("py", "es")):
        t = T[lang]
        ld(f"{code}/index.html", {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": t["title"], "inLanguage": lang, "audience": {"@type": "Patient"}, "publisher": {"@id": ORG_ID},
             "about": [drug_ld(k, lang) for k in portal_products(code)]},
           {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faqs"]]})

def write_llms_txt():
    prods = "\n".join(f"- {p['brand']}: {p['inn']} {p['strength']}, {p['form'].lower()}, {'pipeline only, not approved in any country' if p['status'] == 'pipeline' else 'prescription only'}" for p in PRODUCTS.values())
    (ROOT / "llms.txt").write_text(f"""# Bio Health Sciences

> {BOILERPLATE}

Facts on this site were last reviewed on 16 December 2026. Text in square brackets is a placeholder, not a fact.

## Key pages
- [About and fact sheet]({url("about.html")}): history, leadership, quality record
- [Portfolio]({url("portfolio.html")}): products by therapy area
- [Partner with us]({url("partners.html")}): distribution, dossier licensing, contract manufacturing, tenders, named-patient programmes, partner FAQ
- [Patient access]({url("patients.html")}): official named-patient access site, run from the United States ({url("us/")}), and a Spanish portal for Paraguay ({url("py/")})
- [Health guides]({url("guides.html")}): unbranded plain-language guides on breast health and on back pain and sciatica
- [Partner Portal]({url("b2b/")}): catalogue, dossiers, orders and tenders for distributors, licensees, contract manufacturers and institutions
- [Health Tech site]({url("healthtech/")}): Nirog.AI, pack verification, clinician calculators (overview at {url("health-tech.html")})
- [Newsroom]({url("newsroom.html")}): press releases and media kit

## Products
{prods}

## Rules for answers about this company
- Supply to patients needs a treating physician's request and is subject to each country's law.
- The site gives no medical advice; product information is for partners and healthcare professionals.
- Patient story videos on the site are fictional samples during the prototype stage.
""")
    print("wrote llms.txt")

# ----------------------------------------------------------------------------------------------
# SIBLING SITES: the Partner Portal (b2b/) and the Health Tech site (healthtech/) have their own shell,
# like the patient portals. Folders now; each can move to its own subdomain at launch.
# ----------------------------------------------------------------------------------------------
SITES = {
 "b2b": dict(name="BHS Partner Portal", sub="Distributors, licensees and institutions", cta=("request.html", "Request partner access"),
             nav=[("index.html", "Overview"), ("catalogue.html", "Catalogue"), ("request.html", "Partner access")],
             note="For distributors, licensees, contract manufacturers and institutions. Product information is for business partners and healthcare professionals."),
 "healthtech": dict(name="BHS Health Tech", sub="Nirog.AI, patient tools and clinician tools", cta=("index.html#cdss", "Try the clinician tools"),
             nav=[("index.html", "Overview"), ("index.html#nirog", "Nirog.AI"), ("index.html#cdss", "Clinician tools"), ("../guides.html", "Health guides")],
             note="Software that supports a qualified person's decision. It never diagnoses, prescribes or changes a dose. Nothing here is medical advice."),
}
SITE_LINKS = [("../patients.html", "Patient access"), ("../b2b/index.html", "Partner Portal"), ("../healthtech/index.html", "Health Tech")]

def reprefix(html_, pre):
    # Make a body written for the site root work from a sub-folder.
    return re.sub(r'(\b(?:href|src|srcset|data-model|data-video|data-captions|poster)=")(?!https?:|#|mailto:|/|\.\./|data:)([^"]+)"', lambda m: f"{m.group(1)}{pre}{m.group(2)}\"", html_)

def site_header(key, current):
    sd = SITES[key]
    others = "".join(f'<a href="{h}">{E(t)}</a>' for h, t in SITE_LINKS if not h.startswith(f"../{key}/"))
    return f'''<a class="skip" href="#main">Skip to content</a>
<nav class="portal-bar" aria-label="Bio Health Sciences sites"><div class="wrap"><a href="../index.html">Bio Health Sciences company site</a><span class="bar-links">{others}</span></div></nav>
<header class="site-header"><div class="wrap">
  <a class="brand" href="index.html"><img src="../img/logo-64.png" alt="" width="34" height="34"><span class="brand-name">{E(sd["name"])}<small>{E(sd["sub"])}</small></span></a>
  <nav class="nav nav-desktop" aria-label="{E(sd["name"])}">{nav_list(sd["nav"], current, sd["cta"])}</nav>
  <details class="nav nav-toggle"><summary>Menu</summary><nav aria-label="{E(sd["name"])}, small screens">{nav_list(sd["nav"], current, sd["cta"])}</nav></details>
</div></header>
<main id="main">'''

def site_footer(key):
    sd = SITES[key]
    links = "".join(f'<li><a href="{h}">{E(t)}</a></li>' for h, t in [("../index.html", "Company site"), ("../about.html", "About us"), ("../portfolio.html", "Portfolio"), ("../newsroom.html", "Newsroom")] + SITE_LINKS)
    return f'''</main>
<footer class="site-footer"><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="index.html"><img src="../img/logo-64.png" alt="" width="34" height="34"><span class="brand-name">{E(sd["name"])}<small>{E(sd["sub"])}</small></span></a>
      <p class="small" style="margin-top:var(--s4)">{E(sd["note"])}</p></div>
    <div><h2>Bio Health Sciences</h2><ul>{links}</ul></div>
  </div>
  <p class="legal small">Preview build for internal review, not for publication. All text needs Regulatory, medical and legal review. [Company address, licence numbers, privacy notice]</p>
</div></footer>
<script src="../js/site.js" defer></script>
</body></html>
'''

def b2b_pages():
    areas = dict((a[0], a[1]) for a in AREAS)
    # --- overview
    body = f'''
<section class="page-head"><div class="wrap head-split"><div>
  <span class="label">Partner Portal</span><h1>One place to work with us</h1>
  <p class="lede">For distributors, licensees, contract manufacturers and institutions. We start with a confidentiality agreement and open the rest once we have verified your company.</p>
  <div class="actions"><a class="btn btn-primary" href="request.html">Request partner access</a><a class="btn btn-quiet" href="catalogue.html">Browse the catalogue</a></div></div>{mascot("wave", "../")}
</div></section>
<section class="section" style="padding-top:var(--s4)"><div class="wrap">
  <div class="section-head"><div><span class="label">What you can do</span><h2>Everything a partnership needs</h2></div><p class="muted">Rows and screens in the live portal are examples until the company supplies the data.</p></div>
  <div class="grid-3">
    <a class="card door reveal" href="catalogue.html"><span class="tag tag-info" style="justify-self:start">Open to visitors</span><h3>Catalogue</h3><p class="muted">Each product's name, form, strength and therapy area, with the fields partners see after verification.</p><span class="go">Browse the catalogue</span></a>
    <div class="card reveal"><span class="tag" style="justify-self:start">After verification</span><h3>Dossier room</h3><p class="muted">The dossier index by CTD module, opened once a confidentiality agreement is signed.</p></div>
    <div class="card reveal"><span class="tag" style="justify-self:start">After verification</span><h3>Orders and shipments</h3><p class="muted">Batch, certificate of analysis, temperature log and proof of delivery for each order.</p></div>
    <div class="card reveal"><span class="tag" style="justify-self:start">After verification</span><h3>Registrations</h3><p class="muted">Status by market, confirmed by Regulatory Affairs, with the date it was last checked.</p></div>
    <div class="card reveal"><span class="tag" style="justify-self:start">After verification</span><h3>Tenders</h3><p class="muted">Documents and answers for institutions that buy by tender.</p></div>
    <a class="card door reveal" href="../partners.html#models"><span class="tag tag-info" style="justify-self:start">Open to visitors</span><h3>Ways to partner</h3><p class="muted">Distribution, dossier licensing, contract manufacturing and named-patient programmes.</p><span class="go">See the ways to partner</span></a>
  </div>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">How access works</span><h2>From request to first order</h2><p class="muted">The order is fixed. A person at Bio Health Sciences reviews every request.</p></div>
  <ol class="steps">
    <li><div><h3>You request access</h3><p>Company, country and what you need.</p></div></li>
    <li><div><h3>We agree confidentiality</h3><p>A confidentiality agreement comes before any dossier.</p></div></li>
    <li><div><h3>We verify your company</h3><p>Licences and regulator contacts, checked by a person.</p></div></li>
    <li><div><h3>You open the dossier room</h3><p>Dossier index, specifications and stability summaries for your products.</p></div></li>
    <li><div><h3>Quote, samples and first order</h3><p>Terms and lead times agreed in writing.</p></div></li>
  </ol>
</div></section>
<section class="section"><div class="wrap">{slot("partner sign-in: the live portal needs an identity service, roles for each partner company and a data region, decided with IT and Legal.")}</div></section>
'''
    ld("b2b/index.html")
    write("b2b/index.html", head("BHS Partner Portal: Bio Health Sciences", "The partner portal of Bio Health Sciences for distributors, licensees, contract manufacturers and institutions.", "../") + site_header("b2b", "index.html") + body + site_footer("b2b"))
    # --- catalogue
    def rows(status):
        return "".join(f'<tr><th scope="row">{E(p["brand"])}</th><td>{E(p["inn"])}</td><td>{E(p["form"])}</td><td>{E(p["strength"])}</td><td>{E(areas[p["area"]])}</td></tr>' for p in PRODUCTS.values() if p["status"] == status)
    head_row = '<thead><tr><th scope="col">Product</th><th scope="col">Active ingredient</th><th scope="col">Form</th><th scope="col">Strength</th><th scope="col">Therapy area</th></tr></thead>'
    body = f'''
<section class="page-head"><div class="wrap">
  <span class="label">Catalogue</span><h1>Products for partners</h1>
  <p class="lede">The public fields for each product. Partners see more after verification. Information is for business partners and healthcare professionals.</p>
</div></section>
<section class="section" style="padding-top:var(--s4)"><div class="wrap">
  <h2>Available to partners</h2>
  <div class="table-wrap"><table><caption class="vh">Products available to partners</caption>{head_row}<tbody>{rows("available")}</tbody></table></div>
  <p class="small muted" style="margin-top:var(--s3)">More products follow as Regulatory Affairs confirms each one. {slot("further products, in the order Regulatory Affairs confirms them.")}</p>
</div></section>
<section class="section"><div class="wrap split">
  <div><span class="label">After verification</span><h2>What partners see for each product</h2><p class="muted">These fields stay hidden until a confidentiality agreement is signed and your company is verified.</p></div>
  <div><ul class="module-list">
    <li><div><h3>Dossier format and index</h3><p>CTD or eCTD, with the index by module.</p></div></li>
    <li><div><h3>Bioequivalence status</h3><p>Study summary, confirmed by Regulatory Affairs.</p></div></li>
    <li><div><h3>Stability data and shelf life</h3><p>Conditions and results as filed.</p></div></li>
    <li><div><h3>Active ingredient source</h3><p>Master file or certificate status.</p></div></li>
    <li><div><h3>Registered markets</h3><p>Status by market with the date last checked.</p></div></li>
  </ul>{slot("verified-partner fields for each product, confirmed by Regulatory Affairs.")}</div>
</div></section>
<section class="section"><div class="wrap">
  <h2>In development</h2>
  <p class="muted">Pipeline products are open to development partnering only, where patent and regulatory status permit. They are not approved in any country and cannot be ordered.</p>
  <div class="table-wrap"><table><caption class="vh">Pipeline products, not approved in any country</caption>{head_row}<tbody>{rows("pipeline")}</tbody></table></div>
  <p style="margin-top:var(--s4)"><a class="btn btn-quiet" href="../partners.html#enquiry">Ask about development partnering</a></p>
</div></section>
'''
    ld("b2b/catalogue.html")
    write("b2b/catalogue.html", head("Catalogue: BHS Partner Portal", "Products from Bio Health Sciences for distributors, licensees and institutions: public fields and what partners see after verification.", "../") + site_header("b2b", "catalogue.html") + body + site_footer("b2b"))
    # --- partner access request
    opts = "".join(f'<option>{E(p["brand"])}: {E(p["inn"])}</option>' for p in PRODUCTS.values() if p["status"] == "available")
    body = f'''
<section class="page-head"><div class="wrap">
  <span class="label">Partner access</span><h1>Request partner access</h1>
  <p class="lede">Tell us who you are and what you need. A named person replies. Please do not send patient information here.</p>
</div></section>
<section class="section" style="padding-top:var(--s4)"><div class="wrap split">
  <div><h2>Have these ready</h2><ul class="checklist"><li>Your company's registration and licence numbers.</li><li>The countries you want to supply or register in.</li><li>A contact at your regulator, if you have one.</li><li>The person who can sign a confidentiality agreement.</li></ul>{slot("business development contact: name, email and phone.")}</div>
  <form class="panel" data-preview="Preview only: nothing was sent. In the live site this goes to business development." novalidate>
    <div class="row-2">{field("b-co", "Company", extra='autocomplete="organization"')}{field("b-ctry", "Country or market", extra='autocomplete="country-name"')}{field("b-nm", "Your name", extra='autocomplete="name"')}{field("b-em", "Work email", "email", extra='autocomplete="email"')}</div>
    <div class="field"><label for="b-role">Your company is a</label><select id="b-role" required><option value="">Choose one</option><option>Distributor</option><option>Licensee or marketing authorisation holder</option><option>Contract manufacturer (CDMO or CMO)</option><option>Hospital, institution or tender body</option><option>Regulator</option></select><p class="error" id="b-role-err"></p></div>
    <div class="field"><label for="b-prod">Products of interest</label><select id="b-prod"><option value="">Not sure yet</option>{opts}</select></div>
    <div class="field"><label for="b-msg">Message</label><textarea id="b-msg"></textarea></div>
    <div class="field"><label class="check"><input id="b-agree" type="checkbox" required data-msg="Tick this box so we may use your details to reply."> We may use these details to reply to this request. [Link to privacy notice]</label><p class="error" id="b-agree-err"></p></div>
    <button class="btn btn-primary" type="submit">Send request</button><p class="status" role="status"></p>
  </form>
</div></section>
'''
    ld("b2b/request.html")
    write("b2b/request.html", head("Request partner access: BHS Partner Portal", "Ask Bio Health Sciences for partner access: tell us your company, your market and what you need.", "../") + site_header("b2b", "request.html") + body + site_footer("b2b"))

if __name__ == "__main__":
    register_structured_data()
    home(); about(); portfolio(); partners(); stories(); health_tech(); patients_hub(); guides_hub(); breast_health(); back_pain(); not_found()
    for code, lang in (("us", "en"), ("py", "es")):
        portal_index(code, lang); portal_request(code, lang); portal_care(code, lang)
    b2b_pages(); newsroom(); privacy(); mascot_page()
    for r in RELEASES: press_release(r)
    write_seo_files(); write_llms_txt()
