"""Move every inner page (services, guides, projects, blog posts, legal, 404) onto the v2 shell.
Reads each page from the live branch (git show mirror-live-v29:<path>) so reruns always start from the original.
Run from the repo root: python3 -I tools/convert_inner.py"""
import json, re, subprocess, sys, os
sys.path.insert(0, "tools")
import build_v2 as B

BASE = "757ea4f"  # the original live pages. A fixed commit, so reruns still work after the redesign goes live
V2_BUILT = {"public/index.html", "public/services/index.html", "public/free-audit/index.html", "public/guides/index.html",
            "public/about/index.html", "public/reviews/index.html", "public/blog/index.html", "public/contact/index.html"}
files = subprocess.run(["git", "ls-tree", "-r", "--name-only", BASE, "public"], capture_output=True, text=True, check=True).stdout.split()
files = [f for f in files if f.endswith(".html") and f not in V2_BUILT and not f.startswith("public/blog/page/")]
REMOVED = ["hire-shopify-developer-pakistan", "sell-internationally-pakistan-shopify", "shopify-payment-gateways-pakistan"]  # deleted guides, redirected in public/_redirects
files = [f for f in files if f.split("/")[-2] not in REMOVED]

def orig(path):
    return subprocess.run(["git", "show", f"{BASE}:{path}"], capture_output=True, text=True, check=True).stdout

def fix_schema(raw):
    d = json.loads(raw)
    for n in d.get("@graph", []):
        if n.get("@type") == "Person": n.clear(); n.update(B.PERSON)
        if n.get("@type") == "Organization": n.clear(); n.update(B.ORG)
        if "areaServed" in n: n["areaServed"] = "Worldwide"
    return json.dumps(d, ensure_ascii=False, separators=(",", ":"))

COPY_FIXES = [
    ("Work remotely with a Lahore-based specialist serving businesses in the United States and Pakistan, with support from Xylo Solutions.",
     "Work remotely with a specialist who serves clients worldwide, with support from Xylo Solutions."),
]

NAMES = {"agency partnerships": "agency partnership", "custom website development": "custom website", "ecommerce marketing": "ecommerce marketing",
         "meta ads &amp; digital marketing": "Meta ads", "seo services": "SEO", "ui/ux design": "UI/UX design", "website design": "website design",
         "web development": "web development", "custom shopify features": "custom Shopify"}
def card_text(t):
    t = re.sub(r"^[^:<]{2,40}: ", "", t)  # the card title already says the name
    return t[:1].upper() + t[1:]
def svc_name(t): return NAMES.get(t, t.replace("shopify", "Shopify").replace("seo", "SEO"))
RX_FIXES = [
    (r"My practical walkthrough for finding friction on a smaller screen\.", "My practical walkthrough for reviewing your website on a phone, so you can find and fix the friction that stops visitors from buying."),
    # service pages
    (r"How we take your ([^<]*?) project forward", lambda m: f"How your {svc_name(m.group(1))} project works"),
    (r"What your ([^<]*?) scope can include", lambda m: f"What your {svc_name(m.group(1))} project can include"),
    (r">compare website and marketing services</a> if your brief", ">Compare website and marketing services</a> if your brief"),
    (r'Read the (<a href="/guides/shopify-wellness-store-design-examples/">)Shopify design for wellness brands</a>', r"Read my guide to \1Shopify design for wellness brands</a>"),
    (r'Read the (<a href="/guides/shopify-meta-pixel-duplicate-purchase-events/">)diagnosing duplicate', r"Read my guide to \1diagnosing duplicate"),
    (r'Read the (<a href="/guides/shopify-cycling-accessories-store-examples/">)', r"See my \1"),
    (r"Fazal bin Mahmood brings 7 years of experience\.", "I have worked on websites and marketing since 2019."),
    (r" ?These are experience figures, not a promise of a particular sales result\.", ""),
    (r"Fazal bin Mahmood brings 7 years of experience to website development and interface design\.", "I have worked on website development and interface design since 2019."),
    (r"Fazal bin Mahmood brings 7 years of experience to website and interface work\.", "I have worked on websites and interfaces since 2019."),
    (r"With 7 years of experience, I approach", "I have done this work since 2019, and I approach"),
    (r" ?Those are background credentials, not a forecast of[^.<]*\.", ""),
    # notes to self that read like behind the scenes
    (r"<figcaption[^>]*>[^<]*not a claim of measured results\.?</figcaption>", "<figcaption>Project by Xylo Solutions</figcaption>"),
    (r" ?Practical checks for a similar brief, not measured results\.", ""),
    (r" ?These are planning checks for a similar brief, not a claim that[^.<]*\.", ""),
    (r" ?The agency showcase is the source for this project and its visuals\.", ""),
    (r"These are my design observations, not a claim of measured sales or conversion results\.", "These are my design observations."),
    (r"It is part of our agency portfolio; the work is presented here with that attribution\.", "It is part of our agency portfolio."),
    (r" ?These are considerations for a new brief; the agency showcase documents the published project\.", ""),
    (r"The full Xylo Solutions showcase provides the original project context and visuals\. I do not attach revenue or conversion figures where verified measurements are not available\.", "See the full project and its visuals on the Xylo Solutions website."),
    (r" ?I do not attach revenue or conversion figures where verified measurements are not available\.", ""),
    (r" ?The project description and linked platform documentation were checked in November 2026; no revenue, conversion or safety outcome is inferred\.", ""),
    (r"This is a hypothetical content arrangement, not a claim about a particular merchant[’']s products\.", "This is an example."),
    (r" ?These are practical planning recommendations, not observations about an unverified merchant store\.", ""),
    (r" ?It is not a claim that this project had duplicate tracking events or that a tracking repair produced a particular advertising result\.", ""),
    (r" ?It is not evidence of a particular conversion increase or of the effectiveness of any supplement\.", ""),
    (r"These are the documented project facts; the following analysis is guidance for brands facing similar decisions, not a report of measured sales outcomes\.", "The notes below are guidance for brands facing similar decisions."),
    (r"Project examples are presented with their agency attribution\.", "Project examples are work delivered through Xylo Solutions."),
    (r"You can explore the portfolio from the homepage\.", "Go back to the homepage, or see my services and projects."),
    (r"<p>\s*</p>", ""),
    # one name for the blog, and no second author box
    (r">Insights</a>", ">Blog</a>"), (r'"name":"Insights"', '"name":"Blog"'),
    (r'<section><aside class="author-note">\s*<h2[^>]*>[^<]*</h2><p>.*?</p>(.*?)</aside></section>', r"\1"),
    (r'<aside class="author-note">\s*<h2[^>]*>[^<]*</h2><p>.*?</p>(.*?)</aside>', r"\1"),
]

def convert(path):
    h = orig(path)
    for a, b in COPY_FIXES: h = h.replace(a, b)
    for a, b in RX_FIXES: h = re.sub(a, b, h)
    h = re.sub(r'[^.>]*Read the <a href="/guides/(?:' + "|".join(REMOVED) + r')/">[^<]*</a>[^.<]*\.', "", h)
    head = h[:h.find("</head>")]
    # keep SEO tags, swap styles and fonts
    head = re.sub(r'<link rel="preload"[^>]*font[^>]*>', "", head)
    head = re.sub(r'<link rel="stylesheet"[^>]*>', "", head)
    head = re.sub(r'<style id="cms-theme">.*?</style>', "", head, flags=re.S)  # old theme overrode the fonts and ink colour
    head = re.sub(r'<script type="application/ld\+json" id="site-schema">(.*?)</script>',
                  lambda m: f'<script type="application/ld+json" id="site-schema">{fix_schema(m.group(1))}</script>', head, flags=re.S)
    head = head.replace('<meta name="theme-color" content="#000000">',
        f'<meta name="theme-color" content="#12100e"><link rel="preload" href="/assets/fonts/anton-400.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/roboto.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/v2.css?v={B.V}">')
    head = re.sub(r'<script[^>]*src="/assets/app\.min\.js[^>]*></script>', "", head)  # old site script: needs the old menu and stops with an error
    if "v2.css" not in head: raise SystemExit(f"no theme-color anchor in {path}")
    main = h[h.find("<main"): h.find("</main>") + 7]
    crumbs = re.search(r'<nav class="breadcrumbs"[^>]*><ol>(.*?)</ol></nav>', main, re.S)
    trail = ""
    if crumbs:
        items = re.findall(r"<li>(.*?)</li>", crumbs.group(1), re.S)
        trail = '<nav class="crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(items) + "</nav>"
    inner = re.search(r'<(?:article|div) class="container article">(.*)</(?:article|div)></main>', main, re.S).group(1)
    h1 = re.search(r"<h1[^>]*>.*?</h1>", inner, re.S).group(0)
    inner = inner.replace(h1, "", 1)
    lead = re.search(r'<p class="lead"[^>]*>.*?</p>', inner, re.S)
    lead_html = ""
    if lead:
        inner = inner.replace(lead.group(0), "", 1)
        lead_html = re.sub(r'<p class="lead"', "<p", lead.group(0))
    inner = re.sub(r'<p class="content-note"[^>]*>.*?</p>', "", inner, flags=re.S)  # no behind-the-scenes notes
    inner = inner.replace('class="button solid"', 'class="btn"').replace('class="button"', 'class="btn-outline"')
    inner = re.sub(r"\s(?:data-cms|data-reveal)=\"[^\"]*\"", "", inner)
    h1 = re.sub(r"\s(?:data-cms)=\"[^\"]*\"", "", h1)
    lead_html = re.sub(r"\s(?:data-cms)=\"[^\"]*\"", "", lead_html)
    section = path.split("/")[1] if path.count("/") > 1 else ""
    cur = f"/{section}/" if section in ("services", "guides", "projects", "blog") else ""
    if path == "public/projects/index.html":
        cards = re.findall(r'<article class="project-card[^"]*">(.*?)</article>', inner, re.S)
        out = []
        for c in cards:
            href = re.search(r'href="([^"]+)"', c).group(1)
            im = re.search(r"<img[^>]*>", c).group(0)
            tag = re.search(r'<span class="tag">([^<]*)</span>', c)
            name = re.sub(r"<[^>]+>", "", re.search(r"<h2[^>]*>(.*?)</h2>", c, re.S).group(1))
            p = re.search(r"<p[^>]*>(.*?)</p>", c, re.S)
            im = re.sub(r'\sdata-cms="[^"]*"', "", im)
            out.append(f'<article class="bcard2"><a class="th" href="{href}" tabindex="-1" aria-hidden="true">{im}</a>'
                       f'<span class="badge">{(tag.group(1).title() if tag else "Project")}</span><div class="tx"><h2><a href="{href}">{name}</a></h2>'
                       f'<p>{card_text(p.group(1)) if p else ""}</p><a class="rm" href="{href}">View project »</a></div></article>')
        body_main = f'<section class="art-band">{trail}{h1}{lead_html}</section><section class="blog-sec"><div class="wrap"><div class="bgrid">{"".join(out)}</div></div></section>'
    else:
        body_main = f'<section class="art-band">{trail}{h1}{lead_html}</section><div class="prose">{inner}</div>'
        if section == "projects":
            body_main = body_main.replace('<p class="caption">Agency website portfolio · Xylo Solutions</p>', '<p class="caption">Agency website portfolio · Xylo Solutions</p>' + B.result_box(path.split("/")[2]), 1)
        if section in ("guides", "blog"):
            body_main += ('<section class="author-box"><div class="in"><img src="/assets/fazal-bin-mahmood-480.jpg" width="84" height="84" alt="Fazal bin Mahmood" loading="lazy">'
                          '<div><b>Written by Fazal bin Mahmood</b><p>Web developer and marketer since 2019 and founder of Xylo Solutions. <a href="/about/" style="color:inherit">Read my story</a>.</p></div></div></section>')
    if path != "public/404.html":
        body_main += ('<section class="end-cta on-dark"><div class="wrap"><h2 class="display"><span>Want a second opinion?</span><span class="a">Get a free website audit.</span></h2>'
                      '<div class="actions"><a class="btn" href="/free-audit/">Get my free audit</a></div></div></section>')
    out = head + "</head>\n<body>\n" + B.header(cur) + f'\n<main id="main">\n{body_main}\n</main>\n' + B.footer() + "\n</body></html>\n"
    for a, b in RX_FIXES: out = re.sub(a, b, out)  # again, now that the old data-cms attributes are gone
    open(path, "w", encoding="utf-8").write(B.polish(out))

for f in files:
    convert(f)
print("converted", len(files), "pages")
