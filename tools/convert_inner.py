"""Move every inner page (services, guides, projects, blog posts, legal, 404) onto the v2 shell.
Reads each page from the live branch (git show mirror-live-v29:<path>) so reruns always start from the original.
Run from the repo root: python3 -I tools/convert_inner.py"""
import html, json, re, subprocess, sys, os
sys.path.insert(0, "tools")
import build_v2 as B
import content as C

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

e = B.e
LABEL = {}
def label(u):
    """Visible link text for an internal page."""
    k, slug = u.strip("/").split("/")
    if k == "guides": return B.GUIDE[slug]["h1"]
    if k == "services": return C.SVC_NAME[slug] + " service"
    if k == "projects": return B.pname(slug) + " project"
    return next(b["h1"] for b in B.DATA["blog"] if b["slug"] == slug)
def links(urls, title="Keep reading"):
    return f'<nav class="more-links" aria-label="{e(title)}"><h2>{e(title)}</h2><ul>' + "".join(f'<li><a href="{u}">{e(label(u))}</a></li>' for u in urls) + "</ul></nav>"
def picture(slug, alt, lazy=False):
    return (f'<img class="article-image" src="/assets/work/{slug}.webp" alt="{e(alt)}" width="1000" height="649" srcset="/assets/work/{slug}-480.webp 480w, /assets/work/{slug}-720.webp 720w, /assets/work/{slug}.webp 1000w" sizes="(max-width: 1100px) 90vw, 1000px"' + (' loading="lazy"' if lazy else "") + ">")
def byline(slug):
    d = C.published(slug)
    when = [f'Published <time datetime="{d}">{C.nice(d)}</time>'] if d else []
    u = C.updated(slug)
    if d != u: when.append(f'Updated <time datetime="{u}">{C.nice(u)}</time>')
    return '<p class="blog-byline">By Fazal bin Mahmood · ' + " · ".join(when) + "</p>"
def article_ld(kind, path, h1, desc, image, slug):
    a = {"@type": kind, "headline": h1, "description": desc, "mainEntityOfPage": B.SITE + path, "author": {"@id": f"{B.SITE}/#person"}, "publisher": {"@id": f"{B.SITE}/#person"}, "image": B.SITE + image, "dateModified": C.updated(slug)}
    if C.published(slug): a["datePublished"] = C.published(slug)
    return a
def rewrite(section, slug):
    """New copy for this page, or None. Returns title, desc, h1, lead html, body html, schema json."""
    path = f"/{section}/{slug}/"
    if section == "projects" and slug in C.PROJECTS:
        (h1, desc, kind, work, plat), body = C.PROJECTS[slug]
        name = B.pname(slug); title = C.title_for(h1); lead, main, _ = C.render(body)
        facts = [("Client", name), ("What they sell", kind), ("Our work", work)] + ([("Platform", "Shopify")] if plat else [])
        q = C.QUOTES.get(slug)
        i = main.rfind("<h2>")
        quote = f'<blockquote class="cq"><p>{e(q[0])}</p><footer>{e(q[1])}</footer></blockquote>' if q else ""
        sv = C.services_for(slug)
        rel = [f"/blog/{slug}-project-story/"] + ([f"/guides/{C.NICHE_GUIDE[slug]}/"] if slug in C.NICHE_GUIDE else []) + [f"/services/{x}/" for x in sv]
        inner = (picture(slug, f"{name} website designed by Xylo Solutions") + B.result_box(slug) + '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{e(b)}</dd></div>" for a, b in facts) + "</dl>"
                 + main[:i] + quote + main[i:]
                 + f'<p><a class="btn" href="/contact/">Discuss your project</a></p><p>See the full visuals on <a href="https://xylosolutions.com/work/{slug}" rel="noopener">the Xylo Solutions project page</a>.</p>'
                 + links(rel, "Learn from this project") + links([f"/projects/{x}/" for x in C.near(slug)], "Related projects"))
        work_ld = {"@type": "CreativeWork", "@id": f"{B.SITE}{path}#work", "name": f"{name} website", "about": kind, "description": desc, "image": B.SITE + B.img(slug), "creator": {"@id": f"{B.SITE}/#organization"}, "url": B.SITE + path}
        return title, desc, h1, lead, inner, B.schema(path, title, desc, "WebPage", [work_ld], [("Home", "/"), ("Projects", "/projects/"), (name, path)]), name
    if section == "blog" and slug.endswith("-project-story"):
        k = slug[:-14]; (h1, desc), body = C.STORIES[k]
        title = C.title_for(h1); short, main, _ = C.render(body)
        rel = [f"/projects/{k}/"] + [f"/blog/{x}-project-story/" for x in C.near(k, 2)] + ([f"/guides/{C.NICHE_GUIDE[k]}/"] if k in C.NICHE_GUIDE else []) + [f"/services/{C.services_for(k)[1]}/"]
        inner = (byline(slug) + f'<aside class="short"><h2>Short answer</h2><p>{short}</p></aside>' + picture(k, f"{B.pname(k)} website designed by Xylo Solutions")
                 + f'<p class="caption">From our work on <a href="/projects/{k}/">{e(B.pname(k))}</a></p>' + main + '<p><a class="btn" href="/free-audit/">Get my free audit</a></p>' + links(rel))
        return title, desc, h1, e(desc), inner, B.schema(path, title, desc, "WebPage", [article_ld("BlogPosting", path, h1, desc, B.img(k), slug)], [("Home", "/"), ("Blog", "/blog/"), (h1, path)]), h1
    if section == "guides" and slug in C.GUIDES:
        (h1, t, desc, sv), body = C.GUIDES[slug]
        title = C.title_for(t); short, main, faq = C.render(body); g = B.GUIDE[slug]
        rel = C.GUIDE_LINKS[slug] + [f"/services/{x.strip()}/" for x in sv.replace("services:", "").split(",")]
        inner = (byline(slug) + f'<aside class="short"><h2>Short answer</h2><p>{short}</p></aside>' + picture(B.GIMG[slug], f"{B.pname(B.GIMG[slug])} website by Xylo Solutions, shown as an example")
                 + '<p class="caption">Project by Xylo Solutions</p>' + main + C.faq_html(faq, "Common questions") + '<p><a class="btn" href="/free-audit/">Get my free audit</a></p>' + links(rel))
        return title, desc, h1, e(desc), inner, B.schema(path, title, desc, "WebPage", [article_ld("Article", path, h1, desc, B.gimg(g), slug), C.faq_ld(faq, path)], [("Home", "/"), ("Guides", "/guides/"), (h1, path)]), h1
    if section == "services" and slug in C.SERVICES:
        (pj, ln), body = C.SERVICES[slug]
        lead, main, faq = C.render(body); name = C.SVC_NAME[slug]
        inner = (main, pj.split(","), [f'<a href="{u}">{e(label(u))}</a>' for u in ln.split(",")])
        return None, None, None, lead, inner, faq, None
    return None

def new_head(head, title, desc, path, image, ld):
    for a, b in ((r"<title>.*?</title>", f"<title>{e(title)}</title>"), (r'(<meta name="description" content=")[^"]*', None), (r'(<meta (?:property="og|name="twitter):title" content=")[^"]*', title), (r'(<meta (?:property="og|name="twitter):description" content=")[^"]*', desc)):
        if a.startswith("<title"): head = re.sub(a, lambda m: b, head, flags=re.S)
        else: head = re.sub(a, lambda m, v=(b or desc): m.group(1) + e(v), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + B.SITE + path, head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + B.SITE + path, head)
    if image: head = re.sub(r'(<meta (?:property="og|name="twitter):image" content=")[^"]*', lambda m: m.group(1) + B.SITE + image, head)
    return re.sub(r'(<script type="application/ld\+json" id="site-schema">).*?(</script>)', lambda m: m.group(1) + ld + m.group(2), head, flags=re.S)

def convert(path, source=None):
    h = orig(source or path)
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
    slug = path.split("/")[2] if path.count("/") > 2 else ""
    new = rewrite(section, slug)
    if new:
        title, desc, nh1, lead2, inner, ld, crumb = new
        lead_html = f"<p>{lead2}</p>"
        if section == "services":   # keep the title, description and h1 that are already indexed, replace the copy and the questions
            def swap(m):
                d = json.loads(m.group(1)); d["@graph"] = [n for n in d["@graph"] if n.get("@type") != "FAQPage"] + [C.faq_ld(ld, f"/services/{slug}/")]
                for n in d["@graph"]:
                    if n.get("@type") == "Service" and slug in C.PRICES: n["offers"] = C.offers(slug)
                return f'<script type="application/ld+json" id="site-schema">{json.dumps(d, ensure_ascii=False, separators=(",", ":"))}</script>'
            head = re.sub(r'<script type="application/ld\+json" id="site-schema">(.*?)</script>', swap, head, flags=re.S)
            if slug in C.SVC_DESC:
                old = html.unescape(re.search(r'<meta name="description" content="([^"]*)', head).group(1)); nd = C.SVC_DESC[slug]
                head = head.replace(json.dumps(old, ensure_ascii=False), json.dumps(nd, ensure_ascii=False)).replace(f'content="{e(old)}"', f'content="{e(nd)}"')
                head = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*', lambda m: m.group(1) + e(nd), head)
            if slug in C.SVC_TITLE:
                t = e(C.title_for(C.SVC_TITLE[slug]))
                head = re.sub(r"<title>.*?</title>", lambda m: f"<title>{t}</title>", head, flags=re.S)
                head = re.sub(r'(<meta (?:property="og|name="twitter):title" content=")[^"]*', lambda m: m.group(1) + t, head)
        else:
            h1 = f"<h1>{e(nh1)}</h1>"
            image = B.gimg(B.GUIDE[slug]) if section == "guides" else B.img(slug.replace("-project-story", ""))
            head = new_head(head, title, desc, f"/{section}/{slug}/", image, ld)
            trail = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/{section}/">{section.title()}</a><span aria-hidden="true">/</span><span aria-current="page">{e(crumb)}</span></nav>'
    elif section in ("blog", "guides") and slug in {**C.ARTICLE_LINKS, **C.GUIDE_LINKS}:
        if slug in C.META:
            t, d0 = C.META[slug]
            old = html.unescape(re.search(r'<meta name="description" content="([^"]*)', head).group(1))
            ld0 = re.search(r'<script type="application/ld\+json" id="site-schema">(.*?)</script>', head, re.S).group(1).replace(json.dumps(old, ensure_ascii=False), json.dumps(d0))
            head = new_head(head, t, d0, f"/{section}/{slug}/", None, ld0)
        if section == "blog":
            inner = re.sub(r"([a-z])\.([A-Z][a-z])", r"\1. \2", inner)   # two sentences were joined without a space
            inner = re.sub(r'<p class="blog-byline">.*?</p>', byline(slug), inner, count=1, flags=re.S)
            def dates(m):
                d = json.loads(m.group(1))
                for n in d["@graph"]:
                    if n.get("@type") == "BlogPosting":
                        n["dateModified"] = C.updated(slug)
                        if C.published(slug): n["datePublished"] = C.published(slug)
                return f'<script type="application/ld+json" id="site-schema">{json.dumps(d, ensure_ascii=False, separators=(",", ":"))}</script>'
            head = re.sub(r'<script type="application/ld\+json" id="site-schema">(.*?)</script>', dates, head, flags=re.S)
        else: inner = re.sub(r"· (\d+) November 2026", r'· Published <time datetime="2026-11-\1">November \1, 2026</time>', inner)
        if section == "guides" and slug in C.CHANGED:
            u = C.updated(slug)
            inner = re.sub(r'(<p class="blog-byline">.*?)</p>', lambda m: m.group(1) + f' · Updated <time datetime="{u}">{C.nice(u)}</time></p>', inner, count=1, flags=re.S)
            head = re.sub(r'"dateModified":"[^"]*"', f'"dateModified":"{u}"', head)
        if slug in C.EXTRA:
            i = inner.find("<h2>Write findings another person can reproduce") if section == "guides" else inner.rfind('<a class="btn"'); assert i > 0, slug
            inner = inner[:i] + C.render(C.EXTRA[slug])[1] + inner[i:]
        inner += links(C.ARTICLE_LINKS.get(slug) or C.GUIDE_LINKS[slug])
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
        body_main = "" if section == "services" and slug in C.SERVICES else f'<section class="art-band">{trail}{h1}{lead_html}</section><div class="prose">{inner}</div>'
        if section in ("guides", "blog"):
            body_main += ('<section class="author-box"><div class="in"><img src="/assets/fazal-bin-mahmood-480.jpg" width="84" height="84" alt="Fazal bin Mahmood" loading="lazy">'
                          '<div><b>Written by Fazal bin Mahmood</b><p>Web developer and marketer since 2019 and founder of Xylo Solutions. <a href="/about/" style="color:inherit">Read my story</a>.</p></div></div></section>')
    is_service = section == "services" and slug in C.SERVICES
    if is_service:
        h1 = re.sub(r"<h1[^>]*>", '<h1 id="h1">', h1, count=1)
        body_main = B.service_page(slug, h1, trail, lead2, inner[0], ld, inner[1], inner[2])
        head += B.AUDIT_CSS
    elif path != "public/404.html":
        body_main += ('<section class="end-cta on-dark"><div class="wrap"><h2 class="display"><span>Want a second opinion?</span><span class="a">Get a free website audit.</span></h2>'
                      '<div class="actions"><a class="btn" href="/free-audit/">Get my free audit</a></div></div></section>')
    out = head + "</head>\n<body>\n" + B.header(cur) + f'\n<main id="main">\n{body_main}\n</main>\n' + B.footer() + (B.AUDIT_JS if is_service else "") + "\n</body></html>\n"
    for a, b in RX_FIXES: out = re.sub(a, b, out)  # again, now that the old data-cms attributes are gone
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(B.polish(out))

for f in files:
    convert(f)
for s in C.NEW_GUIDES: convert(f"public/guides/{s}/index.html", "public/guides/store-speed-checklist/index.html")
print("converted", len(files) + len(C.NEW_GUIDES), "pages")
