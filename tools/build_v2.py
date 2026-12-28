"""Build the v2 (Dan Martell layout) pages of fazalbinmahmood.com.
Run from the repo root: python3 -I tools/build_v2.py
Content rules: only confirmed facts (see tools/data.json and FACTS). No dashes in visible copy."""
import json, html, os, re, math, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C
from collections import Counter, OrderedDict

ROOT = "public"
SITE = "https://fazalbinmahmood.com"
V = "20261229-v26a"
LV = "3"  # lead.js and lead.css: bump here and in lead.js when either changes after publishing
AV = "2"  # audit.js and audit.css
CAL = "fazalbinmahmood/free-audit"  # Fazal's Cal.com link, like "fazalbinmahmood/free-audit". Empty: the form says he will email to agree a time
DATA = json.load(open("tools/data.json", encoding="utf-8"))
e = lambda s: html.escape(str(s), quote=True)

FACTS = dict(projects="700+", rating="4.9", reviews="239", countries="30+", since="2019", agency_years="3")
SOCIAL = OrderedDict([
    ("LinkedIn", "https://www.linkedin.com/in/fazalbinmahmood"),
    ("Fiverr", "https://www.fiverr.com/sellers/fazalbm"),
    ("Instagram", "https://www.instagram.com/fazal.scales/"),
    ("Behance", "https://www.behance.net/fazalmahmood4"),
    ("Dribbble", "https://dribbble.com/FazalMahmood"),
])
COUNTRIES = ["United States", "Canada", "Mexico", "Bahamas", "Brazil", "Uruguay", "United Kingdom", "Ireland",
             "France", "Spain", "Portugal", "Belgium", "Netherlands", "Germany", "Switzerland", "Denmark", "Sweden", "Poland", "Lithuania", "Austria",
             "Italy", "Hungary", "Albania", "Turkey", "Morocco", "Egypt", "Kenya", "South Africa", "Saudi Arabia",
             "Qatar", "Kuwait", "United Arab Emirates", "Israel", "India", "Maldives", "Singapore", "Japan", "Australia"]

ICON = {
 "LinkedIn": '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zM9.5 9.75h3.8v1.5h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1v5.45h-4v-4.83c0-1.15-.02-2.63-1.6-2.63-1.6 0-1.85 1.25-1.85 2.55v4.91h-4z"/></svg>',
 "Fiverr": '<svg viewBox="0 0 24 24"><text x="2.5" y="18.5" font-size="17" font-weight="700" font-family="Arial,sans-serif">fi</text></svg>',
 "Instagram": '<svg viewBox="0 0 24 24"><path d="M12 7.3A4.7 4.7 0 1 0 12 16.7 4.7 4.7 0 0 0 12 7.3zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM12 4.6c2.4 0 2.7 0 3.6.1 2.4.1 3.6 1.3 3.7 3.7.1.9.1 1.2.1 3.6s0 2.7-.1 3.6c-.1 2.4-1.3 3.6-3.7 3.7-.9.1-1.2.1-3.6.1s-2.7 0-3.6-.1c-2.4-.1-3.6-1.3-3.7-3.7-.1-.9-.1-1.2-.1-3.6s0-2.7.1-3.6C4.8 6 6 4.8 8.4 4.7c.9-.1 1.2-.1 3.6-.1zM12 3c-2.4 0-2.8 0-3.7.1C5 3.2 3.2 5 3.1 8.3 3 9.2 3 9.6 3 12s0 2.8.1 3.7c.1 3.3 1.9 5.1 5.2 5.2.9.1 1.3.1 3.7.1s2.8 0 3.7-.1c3.3-.1 5.1-1.9 5.2-5.2.1-.9.1-1.3.1-3.7s0-2.8-.1-3.7C20.8 5 19 3.2 15.7 3.1 14.8 3 14.4 3 12 3z"/></svg>',
 "Behance": '<svg viewBox="0 0 24 24"><path d="M8.2 11.3c.9-.4 1.4-1.1 1.4-2.1 0-2-1.5-2.7-3.4-2.7H1v11h5.4c2 0 3.9-1 3.9-3.2 0-1.4-.7-2.5-2.1-3zM3.4 8.4h2.3c.9 0 1.7.2 1.7 1.2 0 .9-.6 1.3-1.5 1.3H3.4zm2.6 7.2H3.4v-3h2.6c1.1 0 1.8.4 1.8 1.6s-.8 1.4-1.8 1.4zM15 7.5h5v1.3h-5zm7 6.7c0-2.4-1.4-4.4-4-4.4-2.5 0-4.2 1.9-4.2 4.3 0 2.5 1.6 4.3 4.2 4.3 1.9 0 3.2-.9 3.8-2.7h-1.9c-.2.7-1.1 1-1.8 1-1.4 0-2.1-.8-2.1-2.2H22zm-6-1.1c.1-1.1.8-1.8 2-1.8 1.1 0 1.7.7 1.8 1.8z"/></svg>',
 "Dribbble": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.6 4.6a8.5 8.5 0 0 1 1.9 5.3c-.3-.1-3.1-.6-5.9-.3l-.7-1.6c3.1-1.3 4.5-3.1 4.7-3.4zM12 3.5c2.2 0 4.1.8 5.6 2.1-.2.2-1.5 2-4.5 3.1A44.6 44.6 0 0 0 9.9 3.8c.7-.2 1.4-.3 2.1-.3zM8.3 4.4a52 52 0 0 1 3.2 4.9c-4 1.1-7.5 1-7.9 1a8.6 8.6 0 0 1 4.7-5.9zM3.5 12v-.3c.4 0 4.6.1 8.9-1.2l.7 1.5c-4.4 1.2-6.8 5.2-7 5.6A8.5 8.5 0 0 1 3.5 12zm8.5 8.5c-2 0-3.8-.7-5.2-1.8.2-.3 1.9-3.6 6.8-5.3 1.2 3.2 1.7 5.9 1.9 6.6-1.1.3-2.3.5-3.5.5zm5-1.5c-.1-.5-.6-3.1-1.7-6.3 2.6-.4 4.9.3 5.2.4a8.5 8.5 0 0 1-3.5 5.9z"/></svg>',
}
CARET = '<svg class="caret" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>'

SERVICES = [  # (slug, short name, group)
 ("web-development", "Web Development", "Build"), ("web-design", "Website Design", "Design"),
 ("shopify-development", "Shopify Development", "Build"), ("shopify-redesign", "Shopify Redesign", "Design"),
 ("ui-ux-design", "UI/UX Design", "Design"), ("custom-development", "Custom Website Development", "Build"),
 ("custom-functionality", "Custom Shopify Features", "Build"), ("shopify-migration", "Shopify Migration", "Build"),
 ("conversion-rate-optimisation", "Conversion Rate Optimisation", "Grow"), ("meta-ads", "Meta Ads", "Grow"),
 ("ecommerce-marketing", "Ecommerce Marketing", "Grow"), ("seo", "SEO", "Grow"),
 ("shopify-seo", "Shopify SEO", "Grow"), ("agency-partnerships", "Agency Partnerships", "Partner")]
SVC = {s["slug"]: s for s in DATA["services"]}
# new copy wins over the old values in data.json
for g in DATA["guides"]:
    if g["slug"] in C.GUIDES: f = C.GUIDES[g["slug"]][0]; g.update(h1=f[0], title=C.title_for(f[1]), desc=f[2])
DATA["guides"] = [dict(slug=s, url=f"/guides/{s}/", h1=C.GUIDES[s][0][0], title=C.title_for(C.GUIDES[s][0][1]), desc=C.GUIDES[s][0][2], img="", date=C.UPDATED) for s in C.NEW_GUIDES] + DATA["guides"]
for b in DATA["blog"]:
    k = b["slug"].replace("-project-story", "")
    if b["slug"].endswith("-project-story"): f = C.STORIES[k][0]; b.update(h1=f[0], title=C.title_for(f[0]), desc=f[1])
GUIDE = {g["slug"]: g for g in DATA["guides"]}
PROJ = {p["slug"]: p for p in DATA["projects"]}
GIMG_POOL = ["elira-vogue-firenze", "luvrili", "glowing-flames", "marwa-jewels", "niviru-perfumes", "outstanding-nutrition", "echocalm", "dreamfield-linen", "papier-wallpaper", "oqba-perfumes", "yaro-nutrition", "sparkx-ebikes", "purevara", "zera"]
GIMG = {"mobile-store-review": "luvrili", "one-hour-ecommerce-ux-audit": "glowing-flames", "personalised-product-flow": "marwa-jewels", "shopify-cycling-accessories-store-examples": "weflex", "shopify-meta-pixel-duplicate-purchase-events": "genius-auto-care", "shopify-personalised-gift-merchandising": "apollo-untold", "shopify-redesign-checklist": "oqba-perfumes", "shopify-supplement-product-page-checklist": "yaro-nutrition", "shopify-wellness-store-design-examples": "echocalm", "store-speed-checklist": "purevara", "woocommerce-shopify-seo-migration": "zera", "website-cost": "niviru-perfumes", "website-timeline": "papier-wallpaper", "shopify-vs-woocommerce": "sparkx-ebikes", "shopify-website-cost": "elira-vogue-firenze", "wix-to-shopify": "ezy-hydration", "figma-to-shopify": "bentbox-comics", "small-business-website-cost": "supreme-herbal-solutions", "web-designer-cost": "aura-by-karima", "website-redesign-rfp": "dreamfield-linen", "shopify-conversion-rate": "svasth", "multiple-shopify-stores": "luvrili", "squarespace-to-shopify": "zera", "hire-shopify-freelancer": "vida-nutrition", "launch-shopify-store": "roamstead", "etsy-to-shopify": "yatkovski-jewelry", "landing-page-cost": "vermeil-secret", "bigcommerce-to-shopify": "outstanding-nutrition", "shopify-maintenance": "genius-auto-care"}  # one fixed photo per guide
def gimg(g, size=""):
    if g["slug"] in GIMG: return img(GIMG[g["slug"]], size)
    i = [x["slug"] for x in DATA["guides"]].index(g["slug"])
    return img(GIMG_POOL[i % len(GIMG_POOL)], size)
def pname(slug): return re.sub(r"\s+website project$", "", PROJ[slug]["h1"])
def img(slug, size=""): return f"/assets/work/{slug}{('-' + size) if size else ''}.webp"

# ---------------------------------------------------------------- schema
PERSON = {"@type": "Person", "@id": f"{SITE}/#person", "name": "Fazal bin Mahmood", "alternateName": "Fazal Mahmood",
  "image": {"@type": "ImageObject", "url": f"{SITE}/assets/fazal-bin-mahmood.jpg", "width": 720, "height": 720},
  "url": f"{SITE}/about/", "jobTitle": ["Web Developer", "Digital Marketer"],
  "description": "Web developer and marketer helping brands scale with websites that sell and marketing that brings the right customers. Doing this work since 2019. Founder of Xylo Solutions.",
  "sameAs": [u for u in SOCIAL.values() if u], "worksFor": {"@id": f"{SITE}/#organization"},
  "knowsAbout": ["Web development", "Web design", "UI/UX design", "Shopify", "Custom website development", "SEO", "Meta advertising", "Ecommerce marketing", "Conversion rate optimisation"]}
ORG = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Xylo Solutions", "alternateName": "Xylosolutions",
  "url": "https://xylosolutions.com/", "sameAs": ["https://www.linkedin.com/company/xylosolutions"], "founder": {"@id": f"{SITE}/#person"},
  "description": "Web development and digital marketing agency that helps brands scale, running for 3 years with 700+ projects delivered."}
WEBSITE = {"@type": "WebSite", "@id": f"{SITE}/#website", "name": "Fazal bin Mahmood", "url": f"{SITE}/", "publisher": {"@id": f"{SITE}/#person"}}
def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(trail)]}
def schema(path, title, desc, ptype="WebPage", extra=(), trail=None):
    page = {"@type": ptype, "@id": f"{SITE}{path}#webpage", "url": SITE + path, "name": title, "description": desc,
            "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": f"{SITE}/#person"}, "inLanguage": "en"}
    g = [PERSON, ORG, WEBSITE, page] + list(extra)
    if trail: g.append(crumbs_ld(trail))
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":"))

# ---------------------------------------------------------------- shell
def head(path, title, desc, ld, og="/assets/fazal-bin-mahmood.jpg", ogalt="Fazal bin Mahmood", extra_css=""):
    t, dsc = e(title), e(desc)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title><meta name="description" content="{dsc}"><link rel="canonical" href="{SITE}{path}">
<meta name="theme-color" content="#12100e"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/anton-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/roboto.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/v2.css?v={V}">{extra_css}
<meta property="og:type" content="website"><meta property="og:site_name" content="Fazal bin Mahmood"><meta property="og:locale" content="en_US">
<meta property="og:title" content="{t}"><meta property="og:description" content="{dsc}"><meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{og}"><meta property="og:image:alt" content="{e(ogalt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{dsc}"><meta name="twitter:image" content="{SITE}{og}">
<script type="application/ld+json" id="site-schema">{ld}</script>
</head>'''

def header(cur=""):
    def a(href, label, cls=""):
        ac = ' aria-current="page"' if href == cur else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{href}"{c}{ac}>{label}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="header">
<a class="topbar" href="/free-audit/"><span>Get a free 15 minute website audit<span class="hide-tb"> and find what stops visitors from buying</span>. <span class="nw">Online, no obligation.</span></span><span class="chip">Book my free audit</span></a>
<div class="nav"><a class="logo" href="/" aria-label="Fazal bin Mahmood home"><img src="/assets/fazal-signature.webp" width="1042" height="237" alt="Fazal bin Mahmood"></a>
<div class="nav-right"><nav aria-label="Main"><ul class="menu">
<li><button type="button" aria-haspopup="true" aria-expanded="false">What I Do {CARET}</button><div class="drop">{a("/services/", "Services")}{a("/free-audit/", "Free Audit")}{a("/guides/", "Guides")}{a("/tools/", "Free Tools")}{a("/projects/", "Projects")}<a class="ext" href="https://xylosolutions.com/">Xylo Solutions</a></div></li>
<li><button type="button" aria-haspopup="true" aria-expanded="false">About {CARET}</button><div class="drop">{a("/about/", "My Story")}{a("/reviews/", "Reviews")}{a("/blog/", "Blog")}</div></li>
<li>{a("/services/", "Services")}</li>
<li>{a("/free-audit/", "Free Audit", "hot")}</li>
</ul></nav><a class="nav-cta" href="/free-audit/">Book my free audit</a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false"><svg class="b" viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><svg class="x" viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
</div></div></header>'''

def lead_form(i):
    """Same form as in public/assets/lead.js. Without JavaScript it posts to /api/book."""
    return f'''<form class="ld-form" action="/api/book" method="post" novalidate><label class="sr" for="ld-s{i}">Your email address</label>
<div class="ld-row"><input id="ld-s{i}" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" placeholder="you@yourstore.com" required><button type="submit">Get the PDF</button></div>
<input class="ld-hp" name="company" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="ld-err" role="alert" hidden></p><p class="ld-fine">It downloads right away. I may email you about the book and my work. No spam. <a href="/privacy/">Privacy</a></p></form>'''

def footer_book():
    """The free book offer at the top of the footer. The button opens the PDF sign-up in lead.js."""
    return '''<section class="f-book" aria-labelledby="f-book"><a class="f-cover" href="/book/" tabindex="-1" aria-hidden="true"><img src="/assets/booklet-websites-that-sell-600.webp" width="600" height="675" alt="" loading="lazy"></a>
<div class="f-bcopy"><p class="micro">Free book by Fazal bin Mahmood</p><h2 id="f-book">Websites That Sell</h2><p>What really works in store design, conversion, funnels and SEO. With worksheets for your own numbers.</p></div>
<div class="f-bact"><a class="btn" href="/book/#pdf" data-pdf>Get the free book</a><a class="f-read" href="/book/">Or read it online</a></div></section>
'''

def footer(book=True):
    soc = "".join(f'<a href="{u}" rel="me noopener" aria-label="{n}">{ICON[n]}</a>' for n, u in SOCIAL.items() if u)
    li = lambda items: "".join(f'<li><a href="{h}">{t}</a></li>' for t, h in items)
    return f'''<footer class="footer">
{footer_book() if book else ""}<div class="f-brand"><img src="/assets/fazal-signature.webp" width="1042" height="237" alt="Fazal bin Mahmood" loading="lazy"><div><b>Fazal bin Mahmood</b><span>Websites that sell. Marketing that scales.</span></div></div>
<form class="f-form" action="/free-audit/#audit" method="get"><label class="sr" for="f-site">Your website address</label><input id="f-site" name="website" type="text" inputmode="url" placeholder="yourwebsite.com" autocomplete="url"><button type="submit">Book my free audit</button></form>
<div class="f-dir">
<div><h2>Services</h2><ul>{li([("Web Development", "/services/web-development/"), ("Shopify Development", "/services/shopify-development/"), ("Website Design", "/services/web-design/"), ("Meta Ads", "/services/meta-ads/"), ("SEO", "/services/seo/"), ("All services", "/services/")])}</ul></div>
<div><h2>Explore</h2><ul>{li([("Free Audit", "/free-audit/"), ("Projects", "/projects/"), ("Guides", "/guides/"), ("Free Tools", "/tools/"), ("Free Book", "/book/"), ("Blog", "/blog/"), ("Reviews", "/reviews/")])}</ul></div>
<div><h2>About</h2><ul>{li([("My Story", "/about/"), ("Work with me", "/contact/"), ("Xylo Solutions", "https://xylosolutions.com/"), ("Agency partners", "/services/agency-partnerships/")])}</ul></div>
<div><h2>Connect</h2><div class="social">{soc}</div><p>Email <a href="mailto:info@xylosolutions.com">info@xylosolutions.com</a></p></div>
</div>
<div class="f-legal"><span>© 2026 Fazal bin Mahmood. Founder of Xylo Solutions.</span><nav aria-label="Legal"><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/sitemap.xml">Sitemap</a></nav></div>
</footer>
<script src="/assets/v2.js?v={V}" defer></script><script src="/assets/lead.js?v={LV}" defer></script>'''

def page(path, title, desc, body, cur="", ld=None, og=None, ogalt=None, scripts="", extra_css=""):
    ld = ld or schema(path, title, desc)
    kw = {"extra_css": extra_css}
    if og: kw["og"] = og
    if ogalt: kw["ogalt"] = ogalt
    out = head(path, title, desc, ld, **kw) + "\n<body>\n" + header(cur) + f'\n<main id="main">\n{body}\n</main>\n' + footer() + scripts + "\n</body></html>\n"
    write(path, out)

# ---------------------------------------------------------------- final text polish, shared with convert_inner.py
US = dict(optimisation="optimization", personalised="personalized", personalisation="personalization", personalise="personalize", jewellery="jewelry",
          enquiry="inquiry", enquiries="inquiries", enquire="inquire", enquiring="inquiring", catalogue="catalog", behaviour="behavior",
          organisation="organization", organised="organized", organising="organizing", organise="organize", prioritise="prioritize",
          prioritised="prioritized", prioritises="prioritizes", prioritising="prioritizing", recognise="recognize", itemised="itemized",
          unauthorised="unauthorized", colour="color", colours="colors", flavour="flavor", flavours="flavors")
US_RE = re.compile(r"(?<![\w/\-.#@])(" + "|".join(sorted(US, key=len, reverse=True)) + r")(?![\w/]|-[a-z]+-|-[a-z]+[/\"])", re.I)
def _us(m):
    w = US[m.group(1).lower()]
    return w.capitalize() if m.group(1)[0].isupper() else w
CLIENT_WORDS = [r["text"] for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json"), encoding="utf-8"))["reviews"] if US_RE.search(r["text"])]
# Real width in pixels of the full size project pictures (all others are 1000). Raise PV when a picture file changes.
WORK_W = {"oqba-perfumes": 1600, "outstanding-nutrition": 1600, "glowing-flames": 1600, "zera": 1600, "niviru-perfumes": 1600, "svasth": 1600, "purevara": 1215, "genius-auto-care": 1600, "aura-by-karima": 1600, "luvrili": 1470, "elira-vogue-firenze": 1420, "echocalm": 1600, "weflex": 1390, "sparkx-ebikes": 1398, "bentbox-comics": 1600, "dreamfield-linen": 1386, "apollo-untold": 1386, "ezy-hydration": 1386}
PV = "2"
def sharp(h):
    """Give every project picture its real sizes, so each screen loads one that is sharp enough."""
    def tag(m):
        t = m.group(2)
        if "srcset" in t: return m.group(0)
        s = re.search(r'src="/assets/work/([a-z-]+?)(-720)?\.webp', t)
        if not s: return m.group(0)
        b, small = f"/assets/work/{s.group(1)}", s.group(2)
        crop = re.search(r'class="bg"|height|aspect-ratio|op-photo|tile', m.group(1))
        sizes = ("(max-width: 767px) 210vw, 1200px" if crop else "(max-width: 767px) 92vw, 600px") if small else "(max-width: 767px) 210vw, 1300px"
        return m.group(1) + t.replace("<img ", f'<img srcset="{b}-720.webp 720w, {b}.webp 1000w" sizes="{sizes}" ', 1)
    h = re.sub(r"(<[^<>]*>\s*)(<img [^>]*/assets/work/[^>]*>)", tag, h)
    h = re.sub(r"(/assets/work/([a-z-]+?)(?:-480|-720|-960|-xl)?\.webp)(?:\?v=\w+)?", r"\1?v=" + PV, h)
    return re.sub(r"(/assets/work/([a-z-]+?)\.webp\?v=\w+) 1000w", lambda m: f"{m.group(1)} {WORK_W.get(m.group(2), 1000)}w", h)

def polish(h):
    """American spelling, no full stop at the end of headings, no dashes in number ranges. Client words are never changed."""
    keep = {}
    for i, t in enumerate(CLIENT_WORDS):
        for v in {t, e(t), json.dumps(t, ensure_ascii=False)[1:-1]}:
            if v in h: k = f"\x00{i}:{len(keep)}\x00"; keep[k] = v; h = h.replace(v, k)
    h = US_RE.sub(_us, h)
    h = re.sub(r"(?<![A-Z])(?<!BusinessArc)\.((?:</(?:span|b|em|strong|a)>)*\s*</h[1-3]>)", r"\1", h)
    h = re.sub(r">([^<>]*)<", lambda m: ">" + re.sub(r"(\$?\d[\d,]*)–(\$?\d)", r"\1 to \2", m.group(1)) + "<", h)
    h = h.replace(" — Xylo Solutions", " | Xylo Solutions")
    h = h.replace("Get My Free Website Audit", "Book my free audit").replace("Get my free audit", "Book my free audit").replace("/contact/#audit", "/free-audit/#audit")
    for k, v in keep.items(): h = h.replace(k, v)
    return sharp(h)

def write(path, text):
    text = polish(text)
    f = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(text)
    print("wrote", f)

# ---------------------------------------------------------------- shared blocks
def stats_strip():
    s = [(FACTS["projects"], "Projects<br>delivered"), (FACTS["rating"] + "★", f"From {FACTS['reviews']}<br>Fiverr reviews"),
         (FACTS["countries"], "Countries<br>served"), (FACTS["since"], "Building and<br>marketing since")]
    return '<div class="stats-strip"><ul class="wrap stats">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in s) + "</ul></div>"

# Client results supplied by Fazal on 2026-12-19, all measured after a redesign. Change them only with new figures from him.
RESULTS = [  # project page (or None), client, kind of store, conversion rate lift, measured after, extra line
    ("sparkx-ebikes", "SparkX eBikes", "Electric bikes", "34%", "4 weeks", "Average order value up by $150"),
    ("niviru-perfumes", "NIVIRU Perfumes", "Fragrance", "32%", "2 months", ""),
    ("yatkovski-jewelry", "Yatkovski Jewelry", "Luxury jewelry", "27%", "1 month", ""),
    ("oqba-perfumes", "OQBA Perfumes", "Fragrance", "25%", "3 weeks", ""),
    (None, "Inner Light Sauna", "Saunas", "12%", "2 weeks", "Speed score up from 62 to 86"),
]
def results_band():
    def card(slug, name, kind, up, after, extra):
        t = f'<a href="/projects/{slug}/">{e(name)}</a>' if slug else f'<a href="https://xylosolutions.com/work/inner-light-sauna" target="_blank" rel="noopener">{e(name)}</a>'
        x = f'<p class="res-x">{e(extra)}</p>' if extra else ""
        return f'<li><p class="res-n">+{up}</p><div><p class="res-l">Conversion rate</p><h3>{t}</h3><p class="res-t"><span>{e(kind)}</span><span class="dot" aria-hidden="true"> · </span><span>{after} after the redesign</span></p>{x}</div></li>'
    return f'''<section id="results" class="band res" aria-labelledby="resh"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Client results</p><h2 id="resh" class="display">More visitors<br><span class="a">became customers</span></h2></div>
<p>How much the conversion rate grew for five brands after we redesigned their websites.</p></div>
<ul class="res-grid">{"".join(card(*x) for x in RESULTS)}</ul><p class="disclaimer">Every store is different, so your results may vary.</p></div></section>'''
def result_box(slug):
    """The same figure on the client's own project page."""
    for s, name, kind, up, after, extra in RESULTS:
        if s == slug:
            x = f'<p class="res-t">{e(extra)}</p>' if extra else ""
            return f'<div class="res-box"><p class="res-n">+{up}</p><div><p class="res-l">Conversion rate</p><p class="res-t">{after[:1].upper() + after[1:]} after the redesign</p>{x}</div></div>'
    return ""

BOOKS = {"Websites that sell": "websites-that-sell", "Redesign checklist": "redesign-checklist", "Speed checklist": "speed-checklist", "UX audit": "ux-audit"}
BOOKJS = '<script src="/assets/book.js?v=3" defer></script>'  # opens /book/ as a book over the page
def book(title, cls=""):
    """The 3D booklet with Fazal on the cover, rendered in Blender."""
    b = f"/assets/booklet-{BOOKS[title]}"
    if "sm" in cls: return f'<img class="bk3 sm" src="{b}-240.webp" width="240" height="270" alt="" loading="lazy">'
    return f'<img class="bk3" src="{b}.webp" srcset="{b}-600.webp 600w, {b}.webp 1200w" sizes="(max-width: 767px) 300px, 460px" width="1200" height="1350" alt="{e(title)} booklet by Fazal bin Mahmood" loading="lazy">'

REV = DATA["reviews"]
TOP = REV[:42]  # hand picked: used on Home, Services, Contact and the spotlight
def words(t): return len(t.split())
def stars(r): return "★★★★★" if r["stars"] >= 5 else "★★★★☆"
def who(r, role=None):
    return f'<div class="who"><span class="av" aria-hidden="true">{e(r["user"][0])}</span><span><b>{e(r["user"])}</b><em>{e(role or r["country"] + " · Fiverr review")}</em></span></div>'
def pick(lo, hi, n, skip=()):
    out, seen = [], set(skip)
    for r in TOP:
        if r["stars"] >= 5 and lo <= words(r["text"]) <= hi and r["user"] not in seen:
            out.append(r); seen.add(r["user"])
        if len(out) == n: break
    return out

def marquee(cards, dur="128s", cls="", label="Client reviews"):
    lst = "".join(f"<li>{c}</li>" for c in cards)
    return (f'<div class="marquee {cls}" role="region" aria-label="{label}" tabindex="0"><div class="track" style="--dur:{dur}">'
            f'<ul>{lst}</ul><ul aria-hidden="true">{lst}</ul></div></div>')

def faq_block(key, title):
    items = C.FAQS[key]
    return f'<section class="sec sec-grey faq-sec" aria-labelledby="faq"><div class="wrap"><div class="faq"><h2 id="faq">{e(title)}</h2>' + "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in items) + "</div></div></section>"

def first_line(t, n=11):
    t = re.sub(r"^[^\w(]+", "", t)  # drop leading stars and emoji
    s = re.split(r"(?<=[.!?])\s", t.strip())[0]
    w = s.split()
    return (" ".join(w[:n]).rstrip(",.;:") + "…") if len(w) > n else s

# ---------------------------------------------------------------- free audit form, reviews and work cards
AUDIT_CSS = f'<link rel="stylesheet" href="/assets/audit.css?v={AV}">'
AUDIT_JS = f'<script src="/assets/audit.js?v={AV}" defer></script>'
BUDGETS = [("under500", "Under $500"), ("500-1500", "$500 to $1,500"), ("1500-3000", "$1,500 to $3,000"), ("3000plus", "$3,000+"), ("unsure", "Not sure yet")]
def audit_card(page, h="h2"):
    """Name, email, website and budget. After sending, public/assets/audit.js shows the calendar in the same card."""
    sub = "Step 1 of 2. Next, you pick a time for the call." if CAL else "Takes less than a minute. I reply within one business day to agree a time."
    def f(name, label, attrs, cls=""): return f'<div class="au-f{cls}"><label for="audit-{name}">{label}</label><input id="audit-{name}" name="{name}" {attrs} required aria-describedby="audit-{name}-e"><p class="au-e" id="audit-{name}-e" role="alert"></p></div>'
    opts = "".join(f'<option value="{v}">{e(n)}</option>' for v, n in BUDGETS)
    return f'''<div class="au-card" id="audit"><div class="au-head"><{h}>Book your free audit</{h}><p class="au-sub">{sub}</p></div>
<form class="au-form" action="/api/leads" method="post" data-page="{page}" data-cal="{e(CAL)}">
{f("name", "Your name", 'type="text" autocomplete="name" maxlength="100"')}
{f("email", "Email", 'type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="254" placeholder="you@yourstore.com"')}
{f("website", "Your website", 'type="text" inputmode="url" autocomplete="url" autocapitalize="off" spellcheck="false" maxlength="2048" placeholder="yourstore.com"', " w")}
<div class="au-f w"><label for="audit-budget">Project budget (USD)</label><select id="audit-budget" name="budget" required aria-describedby="audit-budget-e"><option value="">Choose a range</option>{opts}</select><p class="au-e" id="audit-budget-e" role="alert"></p></div>
<input class="au-hp" name="website_confirm" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="btn" type="submit">{"Continue to pick a time" if CAL else "Book my free audit"}</button><p class="au-status" role="alert"></p>
<p class="au-fine">Free, with no obligation. By sending this you agree that I can contact you about your audit. <a href="/privacy/">Privacy</a></p>
<noscript><p class="au-fine">This form needs JavaScript. You can also email <a href="mailto:info@xylosolutions.com">info@xylosolutions.com</a>.</p></noscript></form>
<div class="au-next" aria-live="polite" hidden></div></div>'''
def rate_line():
    return f'<a class="au-rate" href="/reviews/"><b>{FACTS["rating"]}<i>★</i></b><span>From {FACTS["reviews"]} Fiverr reviews by store owners, founders and agencies</span></a>'
def review_cards(users):
    out = ""
    for u in users:
        r = next(x for x in TOP if x["user"] == u)
        out += f'<li><figure><p class="st" aria-label="{r["stars"]:g} out of 5 stars">★★★★★</p><blockquote>{e(r["text"])}</blockquote><figcaption>{who(r)}</figcaption></figure></li>' if r["stars"] >= 5 else ""
    return f'<ul class="rq" tabindex="0" aria-label="Client reviews">{out}</ul>'
def work_cards(slugs, light=False):
    """Project pictures. The client result is shown where Fazal supplied one."""
    res = {x[0]: x for x in RESULTS}; out = ""; any_res = False
    for s in slugs:
        x = res.get(s); any_res = any_res or bool(x)
        kind = x[2] if x else C.PROJECTS[s][0][2]
        big = f'<span class="big">+{x[3]}</span>' if x else ""
        ds = f"Conversion rate, {x[4]} after the redesign" if x else kind[:1].upper() + kind[1:]
        out += f'<li><a href="/projects/{s}/"><span class="pic"><img src="{img(s, "720")}" width="720" height="467" alt="{e(pname(s))} website by Xylo Solutions" loading="lazy"></span><span class="tx">{big}<span class="nm">{e(pname(s))}</span><span class="ds">{e(ds)}</span></span></a></li>'
    note = '<p class="wk-note">Every store is different, so your results may vary.</p>' if any_res else ""
    return f'<div class="{"on-light" if light else ""}"><ul class="wk" style="--n:{len(slugs)}">{out}</ul>{note}</div>'

def result_strip():
    """The confirmed client results as a row of numbers."""
    li = "".join(f'<li><a href="/projects/{s}/"><b>+{v}</b><span>{e(n)}</span><small>{e(after)} after the redesign</small></a></li>' for s, n, _, v, after, _x in RESULTS if s)
    return f'<section class="sv-nums" aria-labelledby="nums"><div class="wrap"><h2 id="nums">Conversion rate growth after our store redesigns</h2><ul>{li}</ul><p>Every store is different, so your results may vary.</p></div></section>'
SV_GET = {"web-development": "What I build for you", "web-design": "What the design work includes", "shopify-development": "What your store gets", "shopify-redesign": "What we redesign",
          "ui-ux-design": "What you receive", "custom-development": "What you get", "custom-functionality": "What I build", "shopify-migration": "What is included", "conversion-rate-optimisation": "What you get",
          "meta-ads": "What I handle", "ecommerce-marketing": "What the work covers", "seo": "What the SEO work includes", "shopify-seo": "What I work on", "agency-partnerships": "What we can take on"}
_SHOP, _DES, _DEV, _GROW = ["jacobmullerr", "collinmnewman", "Marwa"], ["nacho_o", "acotghlst", "nichole420"], ["soheilj", "jherm5", "willhodgkins"], ["Khan", "Mango Ecom", "jkrone"]
SV_REV = {"web-development": _DEV, "custom-development": _DEV, "web-design": _DES, "ui-ux-design": _DES, "meta-ads": _GROW, "ecommerce-marketing": _GROW, "seo": _GROW, "agency-partnerships": _GROW}
SV_FROM = {"web-development": ("$500", "Websites start from"), "web-design": ("$500", "Websites start from"), "shopify-development": ("$700", "Shopify stores start from")}
def service_page(slug, h1, trail, lead, main, faq, projects, helpful):
    """Work first: project picture, results, what you get, projects, reviews, details, price, questions, form."""
    parts = re.split(r'<h2(?: id="prices")?>(.*?)</h2>', main); assert not parts[0].strip(), slug
    secs = list(zip(parts[1::2], parts[2::2])); has_table = 'id="prices"' in main
    i = next(k for k, (h, _) in enumerate(secs) if html.unescape(h) == SV_GET[slug]); get = secs.pop(i)
    price = None
    if has_table and slug in ("shopify-redesign", "agency-partnerships"): price = secs.pop(next(k for k, (h, _) in enumerate(secs) if "prices" in h.lower()))
    secs = [x for x in secs if not x[0].startswith("Results from")]  # the same numbers are on the project cards
    won = {x[0] for x in RESULTS}; merged = sum(p in won for p in projects) >= 2
    if merged:  # only projects with a confirmed result under this heading, the others stay linked below
        helpful = helpful + [f'<a href="/projects/{p}/">{e(pname(p))} project</a>' for p in projects if p not in won]
        projects = [p for p in projects if p in won] + [x[0] for x in RESULTS if x[0] and x[0] not in projects]
    def body_of(x):
        x = x.replace("<ul>", '<ul class="sv-list">')
        hs = re.split(r"<h3>(.*?)</h3>", x)
        if len(hs) == 7 and all(re.fullmatch(r"(?:<p>.*?</p>)+", c, re.S) for c in hs[2::2]):
            cards = "".join(f'<article><i aria-hidden="true">{n}</i><h3>{re.sub(r"^[0-9]+[.] ", "", a)}</h3>{b}</article>' for n, (a, b) in enumerate(zip(hs[1::2], hs[2::2]), 1))
            return hs[0] + f'<div class="sv-steps">{cards}</div>'
        return x
    def row(h, x, extra=""): return f'<section class="sv-row{"" if h == get[0] else " dots"}"{extra}><h2>{h}</h2><div class="sv-c">{body_of(x)}</div></section>'
    rows = ""; case = False
    for h, x in secs:
        m = re.search(r'href="/projects/([a-z0-9-]+)/"', x)
        if m and not case and re.fullmatch(r"(?:<p>.*?</p>)+", x, re.S):
            case = True; s = m[1]
            rows += f'<section class="sv-case"><a class="pic" href="/projects/{s}/" tabindex="-1" aria-hidden="true"><img src="{img(s)}" width="1000" height="649" alt="" loading="lazy"></a><div class="tx"><h2>{h}</h2>{x}</div></section>'
        else: rows += row(h, x)
    if slug in SV_FROM:
        n, k = SV_FROM[slug]; cost = f'<div class="sv-cost"><div><p class="k">{k}</p><p class="n">{n}</p></div><p class="d">The price depends on the pages, features and content you need. You get a fixed price in writing before any paid work starts.</p><a class="btn" href="#audit">Book my free audit</a></div>'
        hero_price = f'<p class="sv-price">{k} <b>{n} USD</b></p>'
    elif price:
        cost = row(price[0], price[1], ' id="prices"'); hero_price = f'<p class="sv-price">{"Redesign packages from <b>$450 USD</b>" if slug == "shopify-redesign" else "Trial task <b>$99 USD</b>"}. <a class="op-link" href="#prices">See prices</a></p>'
    else:
        cost = '<div class="sv-cost"><div><p class="k">What it costs</p><p class="n w">A fixed price in writing</p></div><p class="d">Every project here is different. I look at your website first, then send you the scope and one fixed price. Paid work starts only after you agree.</p><a class="btn" href="#audit">Book my free audit</a></div>'
        hero_price = '<p class="sv-price">You get a <b>fixed price in writing</b> before any paid work starts</p>'
    name = C.SVC_NAME[slug]
    shown = re.search(r'class="sv-case"><a class="pic" href="/projects/([a-z0-9-]+)/', rows)
    top = next(p for p in projects if not shown or p != shown[1])  # not the same picture twice
    work = f'''<section class="band" id="work" aria-labelledby="work-h"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">{"Real client results" if merged else "My work"}</p><h2 id="work-h" class="display">{"Stores we <span class='a'>redesigned</span>" if merged else "Projects <span class='a'>like yours</span>"}</h2></div>
<p>{"What these projects share is the method: find the question that stops the buyer, then answer it on the right page." if merged else "Open a project to see what the brand needed and what we designed."}</p></div>
{work_cards(projects)}<div class="actions"><a class="tlink" href="/projects/">See all projects</a></div></div></section>'''
    what = f'<section class="sv-body"><div class="wrap">{row(*get)}</div></section>'
    qs = "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in faq)
    def li(us): return "".join(f"<li>{x}</li>" for x in us)
    return f'''<section class="op svc sv-hero" aria-labelledby="h1"><div class="op-photo"><img src="{img(top)}" width="1000" height="649" alt="{e(pname(top))} website by Xylo Solutions" fetchpriority="high"></div>
<div class="op-words">{trail}{h1}<p class="op-intro">{lead}</p>{hero_price}
<div class="op-actions"><a class="op-btn hero-cta" href="#audit">Book my free audit</a><a class="op-link" href="#work">See my work</a></div>{rate_line()}</div></section>
{(work + what) if merged else (result_strip() + what + work)}
<section class="sec sec-grey" aria-labelledby="said"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">What my clients say</p><h2 id="said" class="display">{FACTS["rating"]} stars from<br><span class="a">{FACTS["reviews"]} reviews</span></h2></div><p>Real reviews from my Fiverr profile.</p></div>
{review_cards(SV_REV.get(slug, _SHOP))}<p class="sv-more"><a class="btn-outline" href="/reviews/">Read all reviews</a></p></div></section>
<section class="sv-body"><div class="wrap">{rows}{cost}<div class="faq"><h2>{e(name)} questions</h2>{qs}</div></div></section>
<section class="sv-end" aria-labelledby="end"><div class="wrap"><div><h2 class="t" id="end"><span>Let me look</span><span class="a">at your website</span></h2>
<p class="au-lead">A 15 minute call with me about your website. Then I send you the 3 most important fixes in writing.</p>
<ul class="au-get"><li>I review your website before we talk</li><li>You get your top 3 fixes by email</li><li>Yours to keep, whether or not we work together</li></ul></div>
{audit_card(slug)}</div></section>
<nav class="sv-links" aria-label="Helpful reading"><div class="wrap"><h2>Helpful reading</h2><ul>{li(helpful)}</ul></div></nav>'''

# ================================================================= HOME
def build_home():
    title = "Fazal bin Mahmood | Web Developer & Marketer Helping Brands Scale"
    desc = "Fazal bin Mahmood (Fazal Mahmood) helps brands scale with websites that sell and marketing that brings the right customers. Founder of Xylo Solutions."
    mq = pick(15, 60, 10)
    qcards = [f'<article class="qcard"><p class="fig">5.0<small>★</small></p><p class="micro">Fiverr review · {e(r["country"])}</p><blockquote>{e(r["text"])}</blockquote>{who(r, r["country"])}</article>' for r in mq]
    clist = "".join(f'<li><button type="button">{e(c)}</button></li>' for c in COUNTRIES)
    posts = [GUIDE["shopify-redesign-checklist"], GUIDE["store-speed-checklist"], GUIDE["mobile-store-review"]]
    post_html = "".join(f'<a class="post" href="{g["url"]}"><div class="img ph"><img src="{gimg(g, "720")}" width="720" height="467" alt="" loading="lazy"></div><div class="pb"><span class="micro">Guide</span><h3>{e(g["h1"])}</h3><div class="meta"><span>Free guide</span><b>Read now</b></div></div></a>' for g in posts)
    body = f'''<section class="hero-home" aria-labelledby="h1">
<div class="hero-photo"><picture><source media="(max-width: 767px)" srcset="/assets/fazal-bin-mahmood-hero-phone-780.webp 780w, /assets/fazal-bin-mahmood-hero-phone-1290.webp 1290w" sizes="100vw" width="1290" height="1058"><img src="/assets/fazal-bin-mahmood-hero-1920.webp" srcset="/assets/fazal-bin-mahmood-hero-1280.webp 1280w, /assets/fazal-bin-mahmood-hero-1920.webp 1920w, /assets/fazal-bin-mahmood-hero-2680.webp 2680w" sizes="(max-width: 1023px) 118vw, 1220px" width="2680" height="1000" alt="Fazal bin Mahmood working on his laptop" fetchpriority="high"></picture></div>
<div class="wrap"><p class="hero-label">Web developer and marketer</p>
<h1 id="h1" class="display"><span class="l1">Websites that</span> <span class="a">sell.</span></h1>
<p class="hero-sub">I’m Fazal bin Mahmood. I build websites and run marketing that brings you the right customers.</p>
<div class="hero-row"><a class="btn hero-cta" href="/free-audit/">Book my free audit</a>
<a class="hero-book" href="/book/#pdf" data-pdf><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6.5C10 5 7 4.5 3.5 4.7v13.6c3.5-.2 6.5.3 8.5 1.8 2-1.5 5-2 8.5-1.8V4.7C17 4.5 14 5 12 6.5zm0 0v13.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>Get my free book</a></div></div></section>
{stats_strip()}
<section class="sec" aria-labelledby="what">
<div class="wrap"><div class="sec-head"><div><p class="eyebrow">What I can do for you</p><h2 id="what" class="display">Everything your brand<br>needs to grow online</h2></div>
<p>Websites, Shopify stores and marketing that work together. Pick what you need now, or let me plan the whole journey from first click to sale.</p></div>
<div class="bento">
<article class="bcard light span2"><div class="bg"><img src="{img("purevara")}" width="1000" height="649" alt="Purevara store designed and built by Xylo Solutions" loading="lazy"></div><div class="mark">Design &amp; Build</div><div class="body"><span class="micro">Websites · Shopify · Custom builds</span><h3>Store design and development</h3><p>A fast, clear website or Shopify store your team can manage, built to turn visitors into buyers.</p><div class="actions"><a class="btn btn-sm" href="/services/">Explore services</a><a class="tlink dark" href="/projects/">See projects</a></div></div></article>
<article class="bcard"><div class="bg"><img src="{img("outstanding-nutrition", "720")}" width="720" height="467" alt="" loading="lazy"></div><div class="mark">Marketing</div><div class="body"><span class="micro">Meta ads · SEO · CRO</span><h3>Marketing and ads</h3><p>Bring the right customers and send them to pages that sell.</p><div class="actions"><a class="btn btn-sm" href="/services/meta-ads/">Meta ads</a><a class="tlink" href="/services/seo/">SEO</a></div></div></article>
<article class="bcard"><div class="bg"><img src="{img("zera", "720")}" width="720" height="467" alt="" loading="lazy"></div><div class="mark">Partners</div><div class="body"><span class="micro">White label</span><h3>Agency partners</h3><p>You keep the client relationship. I handle the agreed build quietly in the background, on time and to your standard.</p><div class="actions"><a class="btn btn-sm" href="/services/agency-partnerships/">Partner with me</a></div></div></article>
<article class="bcard span2"><div class="bg"><img src="{img("glowing-flames")}" width="1000" height="649" alt="" loading="lazy"></div><div class="mark"><img src="/assets/xylo-logo.webp" width="600" height="120" alt="Xylo Solutions" loading="lazy"></div><div class="body"><span class="micro">My agency · {FACTS["agency_years"]} years · {FACTS["projects"]} projects</span><h3>Xylo Solutions</h3><p>For bigger projects, my agency brings design, development and marketing under one roof, with me involved from start to finish.</p><div class="actions"><a class="btn btn-sm" href="https://xylosolutions.com/">Visit Xylo Solutions</a><a class="tlink" href="/projects/">Agency projects</a></div></div></article>
</div><p class="swipe">Swipe for more →</p></div></section>
<section class="band" aria-labelledby="proof"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Real client results</p><h2 id="proof" class="display">Better websites<br><span class="a">More customers</span></h2></div>
<p>How much the conversion rate grew after we redesigned these stores.</p></div>
{work_cards([x[0] for x in RESULTS if x[0]])}
<div class="actions"><a class="btn" href="/free-audit/">Book my free audit</a><a class="tlink" href="/projects/">See all projects</a></div></div></section>
<section class="sec sec-grey" aria-labelledby="story">
<div class="wrap story"><div class="photo ph">{photo("portrait", 1048, 1310, "Fazal bin Mahmood, web developer and marketer", "(max-width: 1023px) 92vw, 560px")}</div>
<div><p class="eyebrow">My story</p><h2 id="story" class="display">Why I do<br>this work</h2>
<div class="copy" style="margin-top:26px">
<p>I have built websites since {FACTS["since"]}, and I kept seeing the same problem. A nice website with no plan to bring visitors, or good ads that sent people to a page that did not sell. <b>Design, development and marketing have to work together.</b></p>
<p>So I founded Xylo Solutions. In {FACTS["agency_years"]} years we have delivered {FACTS["projects"]} projects for brands in {FACTS["countries"]} countries. <b>I still stay close to every project.</b></p>
</div><div class="actions"><a class="btn" href="/about/">Read my story</a></div></div></div></section>
<section class="sec" aria-labelledby="reviews">
<div class="wrap"><div class="sec-head"><div><p class="eyebrow">What my clients say</p><h2 id="reviews" class="display">{FACTS["rating"]} stars from<br><span class="a">{FACTS["reviews"]} reviews</span></h2></div>
<p>Store owners, founders and agencies on what it is like to work with me.</p></div></div>
<div class="marquee-wrap">{marquee(qcards)}
<div class="wrap mq-foot"><p>Reviews from my Fiverr profile.</p><div><button class="pause" type="button" aria-pressed="false" aria-label="Pause reviews"><svg class="pz" viewBox="0 0 24 24"><path d="M7 5h3v14H7zM14 5h3v14h-3z" fill="currentColor"/></svg><svg class="play" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="currentColor"/></svg></button><a class="btn-outline" href="/reviews/">Read all reviews</a></div></div></div>
</section>
<section class="sec sec-mint" aria-labelledby="guide">
<div class="wrap feature"><div class="copy"><p class="eyebrow">Free book</p><h2 id="guide" class="display">Websites<br>that sell</h2>
<p>What really works in store design, conversion, funnels and SEO. Small ideas, simple drawings and your own numbers.</p>
<p>Enter your email and I will give you the whole book as a PDF, with worksheets for your own numbers.</p>
<div class="ld-light">{lead_form("h")}</div>
<p class="ld-or">Or <a href="/book/" data-book>open the book and read it here</a>. No sign up.</p>
<div class="related"><a href="/guides/one-hour-ecommerce-ux-audit/" aria-hidden="true" tabindex="-1">{book("UX audit", cls="sm")}</a><div><span class="micro muted">Also free</span><b>One hour ecommerce UX audit</b><p>Find the friction in your store in one focused hour.</p><a class="tlink dark" href="/guides/one-hour-ecommerce-ux-audit/">Read the guide</a></div></div></div>
<a class="stage" href="/book/" data-book aria-label="Open the free book, Websites That Sell">{book("Websites that sell")}</a></div></section>
<section class="band" aria-labelledby="world">
<div class="wrap"><p class="eyebrow">Worldwide</p><h2 id="world" class="display">Clients in<br><span class="a">{FACTS["countries"]} countries</span></h2>
<div class="band-body"><div><div class="map" data-map><div class="map-inner map-ph"></div></div><button class="ctog" type="button" aria-expanded="false" aria-controls="countries">See all {len(COUNTRIES)} countries</button><ul class="countries" id="countries" aria-label="Countries where I have clients">{clist}</ul></div>
<div><p class="intro">From the United States to Australia, brands trust me with their websites and marketing. Here is how every project works.</p>
<div class="pillars"><div class="pillar"><i>01</i><div><h3>Plan before we build</h3><p>We agree the goal, scope, budget and timeline before any work starts.</p></div></div>
<div class="pillar"><i>02</i><div><h3>Design and develop</h3><p>A responsive website, Shopify store or custom build with clear review points.</p></div></div>
<div class="pillar"><i>03</i><div><h3>Test and launch</h3><p>We check mobile, speed and the key buying journeys before you go live.</p></div></div></div>
<div class="actions"><a class="btn" href="/free-audit/">Book my free audit</a><a class="tlink" href="/projects/">See projects</a></div></div></div></div></section>
{faq_block("home", "Questions people ask me")}
<section class="sec" aria-labelledby="learn">
<div class="wrap"><div class="sec-head"><div><p class="eyebrow">Free guides</p><h2 id="learn" class="display">Learn what makes<br>websites sell</h2></div>
<p>Short, practical checklists for store owners and founders. Fix the biggest problems on your website first.</p></div>
<div class="posts">{post_html}</div><p class="swipe">Swipe for more →</p>
<div class="cta-card"><img class="bm" src="/assets/fazal-signature.webp" width="1042" height="237" alt="" loading="lazy">
<div><div class="brand"><img src="/assets/fazal-signature.webp" width="1042" height="237" alt="" loading="lazy"></div><span class="micro">Free website audit</span><h3>Find out what is stopping your visitors from buying</h3></div>
<div><p>Book a free 15 minute call. I review your website, then send you the 3 most important fixes in writing, whether or not we work together.</p><a class="btn" href="/free-audit/">Book my free audit</a></div></div>
</div></section>'''
    page("/", title, desc, body, ld=schema("/", title, desc, extra=[C.faq_ld(C.FAQS["home"], "/")]), scripts=BOOKJS, extra_css=f'<link rel="stylesheet" href="/assets/lead.css?v={LV}">' + AUDIT_CSS)

# ================================================================= SERVICES
def build_services():
    title = "Website, Shopify & Marketing Services | Fazal bin Mahmood"
    desc = "Web development, Shopify, UI/UX design, SEO and Meta ads services by Fazal bin Mahmood (Fazal Mahmood). 700+ projects delivered. Start with a free audit."
    tiles = ["purevara", "zera", "oqba-perfumes", "svasth", "outstanding-nutrition", "yatkovski-jewelry"]
    tile_html = "".join(f'<a class="tile" href="/projects/{s}/"><img src="{img(s, "720")}" width="720" height="467" alt="" loading="lazy"><span class="go">{ARROW}</span><span class="cap">{e(pname(s))}<small>Design and development</small></span></a>' for s in tiles)
    def scard(i, slug, name, grp):
        return f'<li><article class="quote"><p class="q-fig">{i:02d}</p><p class="q-label">{grp}</p><h3><a href="/services/{slug}/">{e(name)}</a></h3><p>{e(SVC[slug]["h1"])}</p><div class="who" style="border:0;padding-top:0"><a class="tlink dark" href="/services/{slug}/">Explore {e(name)}</a></div></article></li>'
    rows = [SERVICES[0:6], SERVICES[6:12], SERVICES[12:]]
    revs = pick(20, 60, 4, skip=[r["user"] for r in pick(15, 60, 10)])
    rev_cards = "".join(f'<li><figure class="quote plain"><blockquote>{e(r["text"])}</blockquote><figcaption class="who"><span class="av" aria-hidden="true">{e(r["user"][0])}</span><span><b>{e(r["user"])}</b><em>{e(r["country"])}</em></span></figcaption></figure></li>' for r in revs)
    def qrow(items, start):
        return '<div class="qrow"><ul class="qgrid">' + "".join(scard(start + i, *s) for i, s in enumerate(items)) + '</ul></div><p class="swipe">Swipe for more →</p>'
    body = f'''<section class="op svc" aria-labelledby="h1"><div class="op-photo"><img src="/assets/work/oqba-perfumes-xl.webp" srcset="/assets/work/oqba-perfumes-720.webp 720w, /assets/work/oqba-perfumes.webp 1600w, /assets/work/oqba-perfumes-xl.webp 2200w" sizes="(max-width: 767px) 150vw, 1100px" width="2200" height="1428" alt="" fetchpriority="high"></div>
<div class="op-words"><p class="op-eyebrow">Website and marketing services</p><h1 id="h1"><span>Websites, stores</span> <span>and marketing</span> <span>that sell.</span></h1>
<p class="op-intro">I design and build websites and Shopify stores, then bring the right customers with SEO and Meta ads. Through Xylo Solutions, we have delivered {FACTS["projects"]} projects for brands in {FACTS["countries"]} countries.</p>
<div class="op-actions"><a class="op-btn" href="/free-audit/">Book my free audit</a><a class="op-link" href="/reviews/">See client reviews</a></div></div></section>
{stats_strip()}
<section class="sec" aria-labelledby="work">
<div class="wrap"><div class="sec-head"><div><p class="eyebrow">Selected work from Xylo Solutions</p><h2 id="work" class="display">Real stores<br><span class="a">Real launches</span></h2></div>
<p>A few of the brands we have designed and built for. Tap a project to see the details.</p></div>
<div class="vgrid">{tile_html}</div></div></section>
{results_band()}
<section id="services" class="sec sec-grey" aria-labelledby="svc">
<div class="wrap"><div class="sec-head"><div><p class="eyebrow">Everything I can help with</p><h2 id="svc" class="display">{len(SERVICES)} services<br><span class="a">One goal</span></h2></div>
<p>Pick one service, or combine them around one brief. You do not need to know the platform first.</p></div>
{qrow(rows[0], 1)}
<div class="pull"><p class="display">Not sure where to start? <span class="a">Most brands begin with a free audit</span></p><a class="btn" href="/free-audit/">Book my free audit</a></div>
{qrow(rows[1], 7)}
<div class="pull"><p class="display">A website that looks good is not enough. <span class="a">It has to bring customers and turn them into sales</span></p><a class="btn" href="/free-audit/">Book my free audit</a></div>
<div class="qrow"><ul class="qgrid">{"".join(scard(13 + i, *s) for i, s in enumerate(rows[2]))}{rev_cards}</ul></div><p class="swipe">Swipe for more →</p>
<p class="disclaimer">Reviews from my Fiverr profile.</p></div></section>
<section id="work-with-me" class="end-cta on-dark" aria-labelledby="end">
<div class="wrap"><h2 id="end" class="display"><span>Ready to grow?</span><span class="a">Let’s find your next win.</span></h2>
<div class="actions"><a class="btn" href="/free-audit/">Book my free audit</a></div>
<p class="legal">The free audit is a 15 minute call to review your website and goals. It is an initial review, not a full technical audit or a promise of results. Paid work starts only after we agree a separate scope, price and schedule.</p></div></section>'''
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/services/{s}/", "name": n} for i, (s, n, g) in enumerate(SERVICES)]
    ld = schema("/services/", title, desc, "CollectionPage", [{"@type": "ItemList", "itemListElement": items}], [("Home", "/"), ("Services", "/services/")])
    page("/services/", title, desc, body, "/services/", ld=ld, og=img("oqba-perfumes"), ogalt="Website design work from Xylo Solutions")

# ================================================================= FREE AUDIT
AUDIT_FAQ = [
 ("Is the website audit really free?", "Yes. The call and the written fixes are free, and there is no obligation to buy anything."),
 ("What do I get?", "A 15 minute call about your website, then an email from me with the 3 most important fixes, in order. You can do them yourself, give them to your developer or ask me."),
 ("How long does the audit take?", "The call takes 15 minutes. I review your website before we talk so we can use the time well."),
 ("What do I need to bring?", "Your website address and the one thing you want more visitors to do, like buy, book or enquire."),
 ("Who runs the audit?", "I do. You talk to me, Fazal bin Mahmood, not a sales team."),
 ("Why do you ask about my budget?", "So the fixes I suggest are realistic for you. If you do not know yet, choose Not sure yet."),
 ("What happens after the call?", "You get your 3 fixes by email. If you want my help, I send a scope and price. Paid work starts only after you agree to it."),
]
AUDIT_REV = ["jacobmullerr", "collinmnewman", "Marwa"]
def build_audit():
    title = "Free Website Audit | Fazal bin Mahmood"
    desc = "Get a free 15 minute website audit with Fazal bin Mahmood (Fazal Mahmood). A call about your website, then the 3 most important fixes in writing. No obligation."
    steps = [("Your goal", "Start here", "What you want more visitors to do: buy, book or enquire."),
             ("First impression", "Design and message", "Can a new visitor tell in a few seconds what you sell and if it is right for them?"),
             ("Mobile journey", "UX and checkout", "Can a visitor on a phone find, choose and pay without friction?"),
             ("Speed and SEO", "Technical basics", "Quick checks on load speed, page titles and how Google sees your site."),
             ("Ads and landing pages", "Marketing", "Do your ads send people to a page that matches the offer?"),
             ("Your top 3 fixes", "Action plan", "The 3 changes I would make first, in order, sent to you by email.")]
    rows = "".join(f'<article class="erow"><div class="etag"><small>Step</small><b>{i:02d}</b></div><div class="edet"><h3>{e(t)}</h3><p class="when">{e(w)}</p><p class="where"><b>What I check</b>{e(d)}</p></div></article>' for i, (t, w, d) in enumerate(steps, 1))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in AUDIT_FAQ)
    body = f'''<section class="au-hero" aria-labelledby="h1"><div class="wrap"><div><p class="eb">Free website audit</p>
<h1 id="h1"><span>Find out what stops</span> <span class="a">your visitors from buying</span></h1>
<p class="au-lead">A 15 minute call with me about your website. Then I send you the 3 most important fixes in writing.</p>
<ul class="au-get"><li>I review your website before we talk</li><li>You get your top 3 fixes by email</li><li>Yours to keep, whether or not we work together</li></ul>
{rate_line()}</div>
{audit_card("free-audit")}</div></section>
<section class="sec sec-grey" aria-labelledby="said"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">What my clients say</p><h2 id="said" class="display">{FACTS["rating"]} stars from<br><span class="a">{FACTS["reviews"]} reviews</span></h2></div><p>Real reviews from my Fiverr profile.</p></div>
{review_cards(AUDIT_REV)}<p class="sv-more"><a class="btn-outline" href="/reviews/">Read all reviews</a></p></div></section>
<section class="listing" aria-labelledby="look">
<div class="rows"><h2 id="look" class="sr">What I look at on your free audit</h2>
<p class="month">What I look at</p>{rows}
<div class="center-cta"><a class="btn" href="#audit">Book my free audit</a></div>
<div class="faq"><h2>Questions about the free audit</h2>{faq}</div>
<div class="center-cta"><a class="btn" href="#audit">Book my free audit</a></div></div></section>'''
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in AUDIT_FAQ]}
    ld = schema("/free-audit/", title, desc, extra=[faq_ld], trail=[("Home", "/"), ("Free Audit", "/free-audit/")])
    page("/free-audit/", title, desc, body, "/free-audit/", ld=ld, og=img("purevara"), scripts=AUDIT_JS, extra_css=AUDIT_CSS)
    f = os.path.join(ROOT, "free-audit", "index.html"); h = open(f, encoding="utf-8").read()
    h = re.sub(r'<a class="topbar".*?</a>', "", h, count=1, flags=re.S).replace('<a class="nav-cta" href="/free-audit/">', '<a class="nav-cta" href="#audit">')
    open(f, "w", encoding="utf-8").write(h)

# ================================================================= GUIDES
def build_guides():
    title = "Free Website & Shopify Guides | Fazal bin Mahmood"
    desc = "Free practical guides by Fazal bin Mahmood (Fazal Mahmood) on Shopify, website speed, costs, moving stores and SEO. Simple checklists you can use today."
    feat = [("shopify-redesign-checklist", "Redesign checklist", "Plan a redesign that protects your sales.", "Most redesigns fail because they start with looks, not with the buying journey.", "This checklist turns a redesign into a focused project you can brief, review and test before launch."),
            ("store-speed-checklist", "Speed checklist", "Make your website faster without losing features.", "Slow pages cost you visitors before they see your offer.", "Follow these steps to remove loading work while keeping the features your customers use.")]
    def prow(i, f):
        slug, short, sub, t1, t2 = f
        g = GUIDE[slug]
        eb = '<p class="eyebrow">Featured guide</p>' if i == 0 else ""
        cls = "" if i == 0 else " flip"
        return f'<article class="prow{cls}"><a class="art" href="{g["url"]}" aria-label="{e(g["h1"])}">{book(short)}</a><div class="rcopy">{eb}<h3 class="display">{e(g["h1"])}</h3><p class="sub">{e(sub)}</p><div class="rt"><p>{e(t1)}</p><p>{e(t2)}</p></div><div class="actions"><a class="btn" href="{g["url"]}">Read the guide</a></div></div></article>'
    cards = "".join(f'<article class="bcard2"><a class="th" href="{g["url"]}" tabindex="-1" aria-hidden="true"><img src="{gimg(g, "720")}" width="720" height="467" alt="" loading="lazy"></a><span class="badge">Guide</span><div class="tx"><h2><a href="{g["url"]}">{e(g["h1"])}</a></h2><p>{e(re.sub(r" (?:Request|Get) a free (?:website )?audit(?: of your store)?[.]$", "", re.sub(r",? (?:and|then) request a free (?:website )?audit[.]$", ".", g["desc"])))}</p><a class="rm" href="{g["url"]}">Read more »</a></div></article>' for g in DATA["guides"])
    body = f'''<section class="hero-split on-dark" aria-labelledby="h1">
<figure class="media"><img src="/assets/work/niviru-perfumes-xl.webp" srcset="/assets/work/niviru-perfumes-720.webp 720w, /assets/work/niviru-perfumes.webp 1600w, /assets/work/niviru-perfumes-xl.webp 1880w" sizes="(max-width: 767px) 150vw, 1100px" width="1880" height="1220" alt="" fetchpriority="high"></figure>
<div class="wrap"><div class="hc"><p class="eyebrow hero-eyebrow">Free guides for store owners</p>
<h1 id="h1" class="display"><span>Practical</span><span class="a">guides</span></h1>
<p class="sub">Simple checklists to make your website faster, clearer and better at selling.</p>
<p class="meta"><span>{len(DATA["guides"])} free guides. No sign up.</span><strong>Written by Fazal bin Mahmood.</strong></p>
<div class="actions"><a class="btn" href="#all">Browse the guides</a><a class="tlink" href="/free-audit/">Get a free audit</a></div></div></div></section>
<section class="about-sec" aria-label="About the guides"><div class="wrap">
<div class="lead"><p><strong>Each guide is a short, practical checklist you can use today.</strong> Pick a topic, follow the steps and fix the biggest problems on your website first.</p><a class="tlink dark" href="/free-audit/">Or get a free audit</a></div>
<div class="pair"><div class="p ph">{photo("bookshelf", 1200, 1800, "Fazal bin Mahmood standing next to a bookshelf", "(max-width: 767px) 92vw, 400px")}</div><div class="l ph"><img src="{img("oqba-perfumes")}" width="1000" height="649" alt="" loading="lazy"></div></div>
<aside class="ws on-dark"><p><strong>Want me to look at your website instead?</strong> Book a free 15 minute audit call. <span class="nw">Online.</span> <span class="nw">No obligation.</span></p><a class="btn" href="/free-audit/">Book my free audit</a></aside>
</div></section>
<section class="sec" aria-labelledby="bookh"><div class="wrap"><article class="prow"><a class="art" href="/book/" data-book aria-label="Open the free book, Websites That Sell">{book("Websites that sell")}</a><div class="rcopy"><p class="eyebrow">Free book</p><h2 id="bookh" class="display">Websites that sell</h2><p class="sub">Design, conversion, funnels and SEO in one book.</p><div class="rt"><p>One idea on every page, with a drawing to remember it by.</p><p>It goes back to the original studies and keeps what a store owner can use. Some famous tips did not survive.</p></div><div class="actions"><a class="btn" href="/book/" data-book>Open the book</a></div></div></article></div></section>
<section class="sec sec-mint" aria-labelledby="feat"><div class="wrap"><div class="sec-head"><h2 id="feat" class="display">Start with<br>these two</h2><p>The two guides that fix the most common problems I see.</p></div>{prow(0, feat[0])}</div></section>
<section class="sec" aria-label="Speed checklist"><div class="wrap">{prow(1, feat[1])}</div></section>
<section id="all" class="sec sec-grey" aria-labelledby="allh"><div class="wrap"><div class="sec-head"><h2 id="allh" class="display">All<br>guides</h2><p>Shopify, UX, speed, SEO migration and ads tracking.</p></div><div class="bgrid">{cards}</div></div></section>'''
    items = [{"@type": "ListItem", "position": i + 1, "url": SITE + g["url"], "name": g["h1"]} for i, g in enumerate(DATA["guides"])]
    ld = schema("/guides/", title, desc, "CollectionPage", [{"@type": "ItemList", "itemListElement": items}], [("Home", "/"), ("Guides", "/guides/")])
    page("/guides/", title, desc, body, "/guides/", ld=ld, og=img("niviru-perfumes"), scripts=BOOKJS)

# ================================================================= MY STORY
def photo(n, w, h, alt, sizes, extra=' loading="lazy"'):
    b = f"/assets/fazal-bin-mahmood-{n}"
    return f'<img src="{b}.webp" srcset="{b}-720.webp 720w, {b}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{extra}>'

def build_story():
    title = "My Story | Fazal bin Mahmood, also known as Fazal Mahmood"
    desc = "The story of Fazal bin Mahmood (Fazal Mahmood): web developer and marketer since 2019, founder of Xylo Solutions, with 700+ projects in 30+ countries."
    body = f'''<section class="op about" aria-labelledby="h1"><div class="op-photo"><img src="/assets/fazal-cutout.webp?v=3" width="720" height="720" alt="Fazal bin Mahmood" fetchpriority="high"></div>
<div class="op-words"><p class="op-eyebrow">My story</p><h1 id="h1"><span>Hey,</span> <span>I’m Fazal.</span></h1><p class="op-intro">I build websites that sell and marketing that brings the right customers. Here is how I got here.</p><div class="op-actions"><a class="op-btn" href="#my-story">Read my story</a></div></div></section>
<section class="chap dark first" id="my-story"><div class="cin">
<div><h2 class="ch-h"><span>I’m <b>Fazal bin Mahmood.</b></span> <span>I build websites that <b>sell</b></span></h2><div class="ch-img hide-m">{photo("founder", 1080, 1080, "Fazal bin Mahmood, web developer and founder of Xylo Solutions", "563px")}</div></div>
<div class="ch-b"><p>You may know me as <b>Fazal Mahmood.</b></p><p>I am a web developer and marketer.</p><p>I help brands scale.</p><p>With websites that sell.</p><p>And marketing that brings the right customers.</p><p>I started learning this work in <b>{FACTS["since"]}.</b></p><p>Design first. Then development.</p><p>Then SEO and Meta ads.</p><p>Because a website on its own was never enough.</p><p>Today I run <a href="https://xylosolutions.com/">Xylo Solutions</a>, my web development and marketing agency.</p><p>We have delivered <b>{FACTS["projects"]} projects.</b></p><p>For brands in <b>{FACTS["countries"]} countries.</b></p><p>And clients rate the work <b>{FACTS["rating"]} out of 5</b> on Fiverr.</p></div>
</div></section>
<section class="chap dark"><div class="cin">
<div><h2 class="ch-h">Looks are <b>not enough</b></h2><div class="ch-b"><p>A good looking page still needs to work.</p><p>A fast website still needs to explain the offer.</p><p>A good ad still needs a page that sells.</p><p>I saw this again and again.</p><p>Beautiful stores with no visitors.</p><p>Busy ads sending people to slow, confusing pages.</p><p>So I learned all three.</p><p><b>Design. Development. Marketing.</b></p><p>Now I connect them on every project.</p></div></div>
<div class="stack"><div class="ch-img" style="aspect-ratio:1.41"><img src="{img("outstanding-nutrition", "720")}" width="720" height="467" alt="" loading="lazy"></div><div class="ch-img" style="aspect-ratio:1.69"><img src="{img("zera", "720")}" width="720" height="467" alt="" loading="lazy"></div></div>
</div></section>
<section class="chap light"><div class="cin reverse-m">
<div class="stack"><div class="ch-img" style="aspect-ratio:1.69">{photo("evening", 1121, 665, "Fazal bin Mahmood sitting on the back of a pickup truck in the evening", "(max-width: 767px) 92vw, 563px")}</div><div class="ch-img" style="aspect-ratio:1.69"><img src="{img("glowing-flames", "720")}" width="720" height="467" alt="" loading="lazy"></div></div>
<div><h2 class="ch-h">Why I founded <a href="https://xylosolutions.com/"><b>Xylo Solutions</b></a></h2><div class="ch-b"><p>I wanted design, development and marketing in one conversation.</p><p>So I built a team around it.</p><p>We have been running for <b>{FACTS["agency_years"]} years.</b></p><p>We have delivered <b>{FACTS["projects"]} projects.</b></p><p>You still work with me directly.</p><p>My team helps deliver the agreed work.</p></div></div>
</div></section>
<section class="chap light"><div class="cin">
<div><h2 class="ch-h">How I <b>work with you</b></h2><div class="ch-b"><p>Every project starts with your goal, not the platform. We agree the scope, budget and timeline first. Then I plan the customer journey, design it, and build it as a <a href="/services/web-development/">website</a>, a <a href="/services/shopify-development/">Shopify store</a> or a <a href="/services/custom-development/">custom build</a>. Before launch we test mobile, speed and the key buying journeys. After launch, <a href="/services/seo/">SEO</a> and <a href="/services/meta-ads/">Meta ads</a> bring the right people in. You get plain answers and clear review points the whole way.</p></div></div>
<div class="stack"><div class="ch-img" style="height:300px">{photo("working-on-laptop", 1200, 672, "Fazal bin Mahmood typing on a laptop at a small table", "(max-width: 767px) 150vw, 563px")}</div><div class="ch-img" style="height:300px"><img src="{img("oqba-perfumes", "720")}" width="720" height="467" alt="" loading="lazy"></div></div>
</div></section>
<section class="chap light"><div class="cin reverse-m">
<div class="ch-img" style="height:500px"><img src="{img("svasth")}" width="1000" height="649" alt="" loading="lazy"></div>
<div><h2 class="ch-h">What <b>clients say</b></h2><div class="ch-b"><p>{FACTS["rating"]} out of 5.</p><p>From <b>{FACTS["reviews"]} reviews</b> on Fiverr.</p><p>From the United States to Australia.</p><p>Store owners, founders and agencies.</p><p>I am proud of every one of them.</p><p><a href="/reviews/">Read what they say →</a></p></div></div>
</div></section>
{faq_block("about", "Questions about me")}
<section class="promo"><div class="cin">
<div class="ch-img"><img src="{img("papier-wallpaper", "720")}" width="720" height="467" alt="" loading="lazy"></div>
<div><p class="pk">Free 15 minute website audit</p><h2 class="ch-h"><a href="/free-audit/">Get your free audit</a></h2><p>Tell me about your website and your goal. I will review it, then send you the 3 most important fixes in writing, whether or not we work together.</p><a class="btn-pill" href="/free-audit/">Book my free audit</a></div>
</div></section>'''
    ld = schema("/about/", title, desc, "ProfilePage", [C.faq_ld(C.FAQS["about"], "/about/")], trail=[("Home", "/"), ("My Story", "/about/")])
    ld = ld.replace('"about":{"@id":"https://fazalbinmahmood.com/#person"}', '"mainEntity":{"@id":"https://fazalbinmahmood.com/#person"}')
    page("/about/", title, desc, body, "/about/", ld=ld)

# ================================================================= REVIEWS
REGION = {"United States": "us", "Canada": "ca", "United Kingdom": "uk", "Australia": "au",
          "Qatar": "me", "Israel": "me", "United Arab Emirates": "me", "Netherlands": "eu", "Germany": "eu", "Poland": "eu", "Kuwait": "me", "Saudi Arabia": "me", "Egypt": "me",
          **{c: "eu" for c in ("Spain", "Italy", "Lithuania", "Sweden", "Belgium", "Portugal", "Austria", "Switzerland", "Denmark", "France", "Hungary", "Albania")}}
def build_reviews():
    title = "Fazal bin Mahmood Reviews: 4.9 Stars from 239 Fiverr Clients"
    desc = "Read real client reviews of Fazal bin Mahmood (Fazal Mahmood): rated 4.9 out of 5 from 239 reviews on Fiverr by store owners, founders and agencies."
    def card(r, h="h3"):
        """One review as a plain card: rating, the client's words, who said it. No photos, they were never of the client."""
        lg = f' lang="{r["lang"]}"' if r.get("lang") else ""
        long = len(r["text"]) > 260
        more = f'<button class="rmore" type="button" aria-label="Read the full review from {e(r["user"])}">Read full review</button>' if long else ""
        return (f'<article class="rcard{" long" if long else ""}" data-cat="{REGION.get(r["country"], "more")}" data-stars="{stars(r)}">'
                f'<p class="rs"><span aria-hidden="true">{stars(r)}</span> <b>{r["stars"]:.1f}</b><span class="vh"> out of 5</span></p>'
                f'<blockquote{lg}>{e(r["text"])}</blockquote>{more}'
                f'<div class="rw"><span class="av" aria-hidden="true">{e(r["user"][0].upper())}</span><div><{h}>{e(r["user"])}</{h}><span class="rc">{e(r["country"])}</span></div></div></article>')
    spot = sorted([r for r in TOP if r["stars"] >= 5], key=lambda r: -words(r["text"]))
    seen, sp = set(), []
    for r in spot:
        if r["country"] not in seen: sp.append(r); seen.add(r["country"])
        if len(sp) == 7: break
    voices, sp = sp[4:6], sp[:4]
    feat = voices + sp  # already shown at the top, so the list starts with different ones
    listed = [r for r in TOP if r not in feat] + feat + REV[42:]
    assert len(listed) == len(REV)
    cnt = Counter(REGION.get(r["country"], "more") for r in REV)
    flt = [("all", "All", len(REV)), ("us", "United States", cnt["us"]), ("ca", "Canada", cnt["ca"]), ("uk", "United Kingdom", cnt["uk"]),
           ("eu", "Europe", cnt["eu"]), ("me", "Middle East", cnt["me"]), ("au", "Australia", cnt["au"]), ("more", "More countries", cnt["more"])]
    btns = "".join(f'<button type="button" data-f="{k}" aria-pressed="{str(k == "all").lower()}">{n}</button>' for k, n, c in flt if c)
    body = f'''<section class="op proof" aria-labelledby="h1">
<div class="op-words"><p class="op-eyebrow">Client reviews</p><h1 id="h1" class="op-h"><span>What clients</span> <span>say about me.</span></h1>
<p class="op-intro">Store owners, founders and agencies rate my work {FACTS["rating"]} out of 5 from {FACTS["reviews"]} reviews on Fiverr.</p>
<div class="op-actions"><a class="op-btn" href="#all">Browse client reviews</a></div></div>
<div class="op-quotes">{"".join(card(r, "p") for r in voices)}</div></section>
<section class="rv-band" aria-label="Client spotlight"><div class="spot" data-label="Client spotlight"><h2 class="sr">Client spotlight</h2><div class="spot-cards">{"".join(card(r) for r in sp)}</div></div></section>
<section class="rv-list" aria-labelledby="all"><div class="rv-in"><h2 id="all" class="rv-h">{FACTS["rating"]} stars from {FACTS["reviews"]} reviews</h2>
<p class="rv-sub">Every written review rated 4 stars or higher, in my clients’ own words. <a href="https://www.fiverr.com/fazalbm" rel="noopener" target="_blank">See all {FACTS["reviews"]} on Fiverr</a></p>
<div class="filters" role="group" aria-label="Filter reviews by country">{btns}</div>
<p class="rcount" aria-live="polite"></p>
<div class="rcards">{"".join(card(r) for r in listed)}</div>
<div class="more"><button type="button">Show more reviews</button></div></div></section>
<dialog class="rv" aria-label="Client review"><div class="in"><button class="close" type="button" aria-label="Close">×</button><p class="stars"></p><blockquote></blockquote><div class="who"><span class="av"></span><span><b></b><em></em></span></div></div></dialog>'''
    ld = schema("/reviews/", title, desc, trail=[("Home", "/"), ("Reviews", "/reviews/")])
    page("/reviews/", title, desc, body, "/reviews/", ld=ld)
PROJ_ORDER = [p["slug"] for p in DATA["projects"]]

# ================================================================= BLOG INDEX
def build_blog():
    posts = DATA["blog"]
    stories = [p for p in posts if p["slug"].endswith("-project-story")]
    arts = [p for p in posts if not p["slug"].endswith("-project-story")]
    ordered = arts + stories
    per = 9
    pages = math.ceil(len(ordered) / per)
    for n in range(1, pages + 1):
        chunk = ordered[(n - 1) * per: n * per]
        path = "/blog/" if n == 1 else f"/blog/page/{n}/"
        title = "Blog | Fazal bin Mahmood" + ("" if n == 1 else f" | Page {n}")
        desc = "Articles and project stories by Fazal bin Mahmood (Fazal Mahmood) on web design, Shopify, SEO and ecommerce marketing." + ("" if n == 1 else f" Page {n}.")
        def card(p):
            if p["img"].endswith("/purevara.webp") and not p["slug"].startswith("purevara"):
                p = dict(p, img=img(GIMG_POOL[ordered.index(p) % len(GIMG_POOL)]))
            badge = "Project story" if p["slug"].endswith("-project-story") else "Article"
            return (f'<article class="jcard"><a class="th" href="{p["url"]}" tabindex="-1" aria-hidden="true"><img src="{p["img"] or img("purevara")}" width="1000" height="563" alt="" loading="lazy"></a>'
                    f'<div class="jmeta"><span>{badge}</span><span>{C.nice(C.published(p["slug"])) if C.published(p["slug"]) else "Updated " + C.nice(C.UPDATED)}</span></div><h2><a href="{p["url"]}">{e(p["h1"])}</a></h2><p>{e(p["desc"])}</p><a class="jmore" href="{p["url"]}">Read article ↗</a></article>')
        pager = ""
        if n > 1: pager += f'<a class="pn" href="{"/blog/" if n == 2 else f"/blog/page/{n - 1}/"}">« Previous</a>'
        pager += "".join((f'<span aria-current="page"><span class="sr">Page </span>{i}</span>' if i == n else f'<a href="{"/blog/" if i == 1 else f"/blog/page/{i}/"}"><span class="sr">Page </span>{i}</a>') for i in range(1, pages + 1))
        if n < pages: pager += f'<a class="pn" href="/blog/page/{n + 1}/">Next »</a>'
        cur_attr = ' aria-current="page"' if n == 1 else ""
        body = f'''<section class="jhead"><div class="jwords"><p class="jeye">The blog{"" if n == 1 else f" · Page {n}"}</p><h1><span>Growth</span> <span>insights.</span></h1></div>
<nav class="jtopics" aria-label="Blog sections"><a href="/blog/"{cur_attr}>All</a><a href="/guides/">Guides</a><a href="/projects/">Projects</a><a href="/services/">Services</a><a href="/reviews/">Reviews</a><a href="/free-audit/">Free audit</a></nav></section>
<section class="jlist"><div class="jgrid">{"".join(card(p) for p in chunk)}</div><nav class="jpager" aria-label="Blog pages">{pager}</nav></section>'''
        trail = [("Home", "/"), ("Blog", "/blog/")] + ([] if n == 1 else [(f"Page {n}", path)])
        page(path, title, desc, body, "/blog/", ld=schema(path, title, desc, "CollectionPage", trail=trail))

# ================================================================= CONTACT (standalone)
def build_contact():
    title = "Work with Fazal bin Mahmood | Free Website Audit"
    desc = "Work with Fazal bin Mahmood (Fazal Mahmood). Share your website to get a free 15 minute audit call and the 3 most important fixes in writing."
    pool = [r for r in TOP if r["stars"] >= 5 and 6 <= words(r["text"]) <= 34]
    rows = [[f'<article class="ccard"><blockquote>{e(r["text"])}</blockquote>{who(r, r["country"])}</article>' for r in pool[k::4]] for k in range(4)]
    ld = schema("/contact/", title, desc, "ContactPage", trail=[("Home", "/"), ("Work with me", "/contact/")])
    html_ = head("/contact/", title, desc, ld, extra_css=AUDIT_CSS) + f'''
<body class="ct"><a class="skip" href="#main">Skip to content</a><header class="header sr"></header>
<main id="main">
<section class="ct-hero"><div class="cw">
<a class="ct-logo" href="/" aria-label="Fazal bin Mahmood home"><img src="/assets/fazal-signature.webp" width="1042" height="237" alt="Fazal bin Mahmood"></a>
<h1>Let’s grow your brand. <span>It starts with a free audit.</span></h1>
<p class="ct-sub">Share your website. I will review it, talk you through it and send you the 3 most important fixes.</p>
<div class="vsl"><div class="box">{photo("founder", 1080, 1080, "Fazal bin Mahmood smiling with his arms crossed", "(max-width: 767px) 92vw, 450px", ' fetchpriority="high"')}<div><b>Hi, I’m Fazal</b><p>Web developer and marketer since {FACTS["since"]}. Founder of Xylo Solutions. {FACTS["projects"]} projects for brands in {FACTS["countries"]} countries.</p></div></div></div>
<div class="ct-form">{audit_card("contact")}</div></div></section>
<section class="ct-proof" aria-labelledby="proof"><div class="ct-head cw"><p class="ct-k">Client reviews</p><h2 id="proof">{FACTS["rating"]} stars from {FACTS["reviews"]} reviews</h2></div>
<div class="marquee-wrap mq-rows">{"".join(marquee(row, d, "rev" if k % 2 else "") for k, (row, d) in enumerate(zip(rows, ("90s", "100s", "84s", "96s"))))}</div></section>
<section class="ct-steps" aria-labelledby="how"><div class="cw"><div class="ct-head"><p class="ct-k">How it works</p><h2 id="how">Three simple steps</h2></div>
<ol class="steps"><li><h3>Share your website</h3><p>Fill in the short form with your website and budget range{", then pick a time" if CAL else ""}.</p></li><li><h3>I review it</h3><p>I look at your website before we talk{"" if CAL else " and reply within one business day to agree a time"}.</p></li><li><h3>Get your top 3 fixes</h3><p>We talk for 15 minutes, then I email you the 3 most important fixes, whether or not we work together.</p></li></ol></div></section>
<section class="ct-close"><div class="cw"><h2>Your next win is <span>one call away.</span></h2><p>No pressure and no obligation. Just a clear look at what would help your website sell more.</p><a class="cbtn xl" href="#audit">Book my free audit</a></div></section>
</main>
<footer class="ct-foot"><div class="cw"><a href="/"><img src="/assets/fazal-signature.webp" width="1042" height="237" alt="Fazal bin Mahmood" loading="lazy"></a>
<p>© 2026 Fazal bin Mahmood. Prefer email? <a href="mailto:info@xylosolutions.com">info@xylosolutions.com</a> · <a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a></p>
<small>The free audit is an initial review, not a full technical audit or a promise of commercial results. Your request does not commit you to a project. Paid work starts only after you agree a separate scope, price and schedule.</small></div></footer>
<script src="/assets/v2.js?v={V}" defer></script>{AUDIT_JS}
</body></html>
'''
    write("/contact/", html_)

if __name__ == "__main__":
    build_contact()
    build_home(); build_services(); build_audit(); build_guides(); build_story(); build_reviews(); build_blog()
