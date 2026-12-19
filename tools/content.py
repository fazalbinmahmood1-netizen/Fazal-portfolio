"""Long form copy for services, projects, project stories and guides. Text lives in tools/content/*.md.
Only confirmed facts: project details come from the published Xylo Solutions case pages, results from Fazal (RESULTS in build_v2)."""
import re, html, json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content")
e = lambda s: html.escape(str(s), quote=True)
UPDATED = "2026-12-19"
FIRST = "2026-11-13"                       # first publish date of the stories and early guides, from the git history
NO_DATE = {"meta-ads-landing-page-checklist", "ui-ux-design-handoff", "website-redesign-brief"}  # first publish date unknown: show only the update
NEW_GUIDES = ["website-cost", "website-timeline", "shopify-vs-woocommerce"]
MONTHS = "January February March April May June July August September October November December".split()
def nice(d): y, m, dd = d.split("-"); return f"{MONTHS[int(m) - 1]} {int(dd)}, {y}"
def published(slug): return None if slug in NO_DATE else UPDATED if slug in NEW_GUIDES else FIRST

def load(name):
    out = {}
    for block in re.split(r"^@@ ", open(os.path.join(D, name), encoding="utf-8").read(), flags=re.M)[1:]:
        top, body = block.split("\n", 1)
        f = [x.strip() for x in top.split(" | ")]
        if top.rstrip().endswith("|"): f[-1] = f[-1].rstrip("| ")
        out[f[0]] = (f[1:], body.strip())
    return out
PROJECTS = load("projects.md"); SERVICES = load("services.md"); GUIDES = load("guides.md")
STORIES = {**load("stories1.md"), **load("stories2.md")}
PRICES = {  # visible on the same page, source: xylosolutions.com/audit and /white-label (Dec 2026)
 "shopify-redesign": [("Store Fix", 450, 0), ("Conversion Rebuild", 650, 0), ("Growth Funnel", 1200, 1)],
 "agency-partnerships": [("Trial task", 99, 0), ("Hours bank, 50 hours a month", 1000, 0), ("Dedicated developer, 160 hours a month", 1500, 0)]}
def offers(slug):
    o = []
    for name, p, frm in PRICES[slug]:
        spec = {"@type": "PriceSpecification", "priceCurrency": "USD", **({"minPrice": p} if frm else {"price": p})}
        o.append({"@type": "Offer", "name": name, "priceSpecification": spec} if frm else {"@type": "Offer", "name": name, "price": p, "priceCurrency": "USD"})
    return o
FAQS = json.load(open(os.path.join(D, "faqs.json"), encoding="utf-8"))

def inline(t):
    def link(m):
        ext = ' rel="noopener"' if m[2].startswith("http") else ""
        return f'<a href="{m[2]}"{ext}>{m[1]}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, e(t))
def plain(h): return html.unescape(re.sub(r"<[^>]+>", "", h))

def render(body, faq_title="Common questions"):
    """Small markdown: ## ###, - and 1. lists, | tables, ? question | answer. Returns (first paragraph, html, faq list)."""
    out, faq, first, buf, kind = [], [], None, [], None
    def flush():
        nonlocal buf, kind
        if kind == "ul": out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in buf) + "</ul>")
        if kind == "ol": out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in buf) + "</ol>")
        if kind == "tb":
            rows = [[c.strip() for c in x.strip()[1:-1].split("|")] for x in buf]
            out.append('<div class="tbl" tabindex="0" role="region" aria-label="Table"><table><thead><tr>' + "".join(f'<th scope="col">{inline(c) or "Topic"}</th>' for c in rows[0]) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join((f'<th scope="row">{inline(c)}</th>' if i == 0 else f"<td>{inline(c)}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows[1:]) + "</tbody></table></div>")
        buf, kind = [], None
    for ln in body.split("\n"):
        k = "ul" if ln.startswith("- ") else "ol" if re.match(r"\d+\. ", ln) else "tb" if ln.startswith("|") else None
        if k != kind: flush()
        if k: kind = k; buf.append(ln if k == "tb" else re.sub(r"^(?:- |\d+\. )", "", ln)); continue
        if not ln.strip(): continue
        if ln.startswith("### "): out.append(f"<h3>{inline(ln[4:])}</h3>")
        elif ln.startswith("## "): out.append(f"<h2>{inline(ln[3:])}</h2>")
        elif ln.startswith("? "): q, a = ln[2:].split(" | ", 1); faq.append((q.strip(), inline(a.strip())))
        elif first is None: first = inline(ln)
        else: out.append(f"<p>{inline(ln)}</p>")
    flush()
    out = [x.replace("<h2>", '<h2 id="prices">', 1) if "prices" in x.lower() and x.startswith("<h2>") else x for x in out]
    return first, "".join(out), faq
def faq_html(faq, title):
    return f'<section class="qa"><h2>{e(title)}</h2>' + "".join(f'<details class="service-faq"><summary>{e(q)}</summary><p>{a}</p></details>' for q, a in faq) + "</section>"
def faq_ld(faq, path):
    return {"@type": "FAQPage", "@id": f"https://fazalbinmahmood.com{path}#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]}

def title_for(h1):
    for tail in (" | Fazal bin Mahmood", " | Fazal"):
        if len(h1 + tail) <= 62: return h1 + tail
    return h1

# ---------------------------------------------------------------- how pages connect
NICHE = [["apollo-untold", "marwa-jewels", "yatkovski-jewelry"], ["niviru-perfumes", "oqba-perfumes", "purevara"],
         ["svasth", "vida-nutrition", "yaro-nutrition", "outstanding-nutrition", "supreme-herbal-solutions"], ["zera", "aura-by-karima", "melanated-love", "echocalm"],
         ["elira-vogue-firenze", "roamstead", "vermeil-secret"], ["sparkx-ebikes", "weflex", "genius-auto-care"],
         ["dreamfield-linen", "papier-wallpaper", "glowing-flames"], ["luvrili", "ezy-hydration"], ["bentbox-comics", "the-diver-guy"]]
FLAT = [s for g in NICHE for s in g]
def near(slug, n=3):
    g = next(x for x in NICHE if slug in x); i = g.index(slug); r = g[i + 1:] + g[:i]
    j = FLAT.index(slug)
    for k in range(1, len(FLAT)):
        s = FLAT[(j + k) % len(FLAT)]
        if s != slug and s not in r: r.append(s)
    return r[:n]
SVC_NAME = {"web-development": "Web development", "web-design": "Website design", "shopify-development": "Shopify development", "shopify-redesign": "Shopify redesign", "ui-ux-design": "UI/UX design",
            "custom-development": "Custom website development", "custom-functionality": "Custom Shopify features", "shopify-migration": "Shopify migration", "conversion-rate-optimisation": "Conversion rate optimization",
            "meta-ads": "Meta ads", "ecommerce-marketing": "Ecommerce marketing", "seo": "SEO", "shopify-seo": "Shopify SEO", "agency-partnerships": "Agency partnerships"}
CYCLE = [("shopify-redesign", "conversion-rate-optimisation"), ("shopify-development", "shopify-seo"), ("ui-ux-design", "shopify-redesign"), ("shopify-redesign", "ecommerce-marketing"), ("shopify-seo", "web-design"), ("conversion-rate-optimisation", "meta-ads")]
SPECIAL = {"the-diver-guy": ("web-development", "web-design"), "outstanding-nutrition": ("custom-development", "shopify-migration"), "echocalm": ("conversion-rate-optimisation", "ui-ux-design"), "melanated-love": ("meta-ads", "web-design"),
           "yaro-nutrition": ("meta-ads", "ecommerce-marketing"), "purevara": ("shopify-redesign", "custom-functionality")}
def services_for(slug): return SPECIAL.get(slug) or CYCLE[FLAT.index(slug) % len(CYCLE)]
NICHE_GUIDE = {"svasth": "shopify-supplement-product-page-checklist", "vida-nutrition": "shopify-supplement-product-page-checklist", "yaro-nutrition": "shopify-supplement-product-page-checklist", "outstanding-nutrition": "shopify-supplement-product-page-checklist",
               "supreme-herbal-solutions": "shopify-supplement-product-page-checklist", "weflex": "shopify-cycling-accessories-store-examples", "sparkx-ebikes": "shopify-cycling-accessories-store-examples", "purevara": "shopify-wellness-store-design-examples",
               "echocalm": "shopify-wellness-store-design-examples", "zera": "shopify-wellness-store-design-examples", "oqba-perfumes": "shopify-personalised-gift-merchandising", "apollo-untold": "shopify-personalised-gift-merchandising", "marwa-jewels": "personalised-product-flow",
               "yatkovski-jewelry": "personalised-product-flow", "niviru-perfumes": "shopify-redesign-checklist", "elira-vogue-firenze": "mobile-store-review", "luvrili": "mobile-store-review", "dreamfield-linen": "mobile-store-review", "the-diver-guy": "website-cost",
               "bentbox-comics": "one-hour-ecommerce-ux-audit", "glowing-flames": "one-hour-ecommerce-ux-audit", "papier-wallpaper": "store-speed-checklist"}
ARTICLE_LINKS = {  # the eight service notes
 "conversion-focused-product-pages": ["/guides/shopify-supplement-product-page-checklist/", "/blog/svasth-project-story/", "/services/conversion-rate-optimisation/"],
 "ecommerce-marketing-storefront": ["/blog/meta-ads-landing-page-checklist/", "/blog/elira-vogue-firenze-project-story/", "/services/ecommerce-marketing/"],
 "meta-ads-landing-page-checklist": ["/guides/shopify-meta-pixel-duplicate-purchase-events/", "/blog/yaro-nutrition-project-story/", "/services/meta-ads/"],
 "planning-shopify-migration": ["/guides/woocommerce-shopify-seo-migration/", "/guides/shopify-vs-woocommerce/", "/services/shopify-migration/"],
 "shopify-seo-foundations": ["/guides/woocommerce-shopify-seo-migration/", "/blog/roamstead-project-story/", "/services/shopify-seo/"],
 "shopify-storefront-design": ["/guides/shopify-redesign-checklist/", "/blog/glowing-flames-project-story/", "/services/shopify-development/"],
 "ui-ux-design-handoff": ["/blog/website-redesign-brief/", "/guides/website-timeline/", "/services/ui-ux-design/"],
 "website-redesign-brief": ["/guides/website-cost/", "/blog/shopify-storefront-design/", "/services/web-design/"]}
GUIDE_LINKS = {
 "website-cost": ["/guides/website-timeline/", "/guides/shopify-vs-woocommerce/", "/blog/website-redesign-brief/"], "website-timeline": ["/guides/website-cost/", "/blog/website-redesign-brief/", "/blog/ui-ux-design-handoff/"],
 "shopify-vs-woocommerce": ["/guides/woocommerce-shopify-seo-migration/", "/guides/website-cost/", "/blog/planning-shopify-migration/"], "store-speed-checklist": ["/guides/mobile-store-review/", "/guides/one-hour-ecommerce-ux-audit/", "/blog/shopify-seo-foundations/"],
 "mobile-store-review": ["/guides/one-hour-ecommerce-ux-audit/", "/guides/store-speed-checklist/", "/blog/marwa-jewels-project-story/"], "personalised-product-flow": ["/guides/shopify-personalised-gift-merchandising/", "/blog/apollo-untold-project-story/", "/blog/conversion-focused-product-pages/"],
 "shopify-redesign-checklist": ["/guides/one-hour-ecommerce-ux-audit/", "/blog/website-redesign-brief/", "/blog/shopify-storefront-design/"], "one-hour-ecommerce-ux-audit": ["/guides/mobile-store-review/", "/guides/shopify-redesign-checklist/", "/services/conversion-rate-optimisation/"],
 "shopify-cycling-accessories-store-examples": ["/blog/weflex-project-story/", "/blog/sparkx-ebikes-project-story/", "/services/shopify-redesign/"], "shopify-meta-pixel-duplicate-purchase-events": ["/blog/meta-ads-landing-page-checklist/", "/blog/ecommerce-marketing-storefront/", "/services/meta-ads/"],
 "shopify-personalised-gift-merchandising": ["/guides/personalised-product-flow/", "/blog/oqba-perfumes-project-story/", "/services/custom-functionality/"], "shopify-supplement-product-page-checklist": ["/blog/svasth-project-story/", "/blog/vida-nutrition-project-story/", "/services/conversion-rate-optimisation/"],
 "shopify-wellness-store-design-examples": ["/blog/purevara-project-story/", "/blog/echocalm-project-story/", "/services/shopify-development/"], "woocommerce-shopify-seo-migration": ["/guides/shopify-vs-woocommerce/", "/blog/planning-shopify-migration/", "/services/shopify-migration/"]}
QUOTES = {  # published on the client's Xylo Solutions case page
 "aura-by-karima": ("Amazing work! Very professional, fast, and attentive to every detail. The result was beyond my expectations.", "Aura by Karima, United Arab Emirates"),
 "bentbox-comics": ("They went above and beyond and wanted to make sure the website was as perfect as possible! Really appreciate the hard work!", "BentBox Comics, United States"),
 "marwa-jewels": ("An exceptional job redesigning our website. They accommodated complex requests and consistently went above and beyond to ensure everything was done perfectly.", "Marwa, Australia"),
 "yaro-nutrition": ("They communicated clearly the entire time and gave updates frequently. They also completed the project much sooner than the delivery date.", "Yaro Nutrition, United States"),
 "yatkovski-jewelry": ("Excellent work and smooth experience. They built our Shopify website exactly as we wanted: clean, fast, and professional. Communication was clear, delivery was on time, and every request was handled quickly.", "Yatkovski Jewelry, Israel")}
META = {  # the eight service notes: full title and description
 "conversion-focused-product-pages": ("Product Pages: Clarity First | Fazal bin Mahmood", "How to review a product page before adding more features: what buyers need to know, in which order, and what to remove."),
 "ecommerce-marketing-storefront": ("Connect Meta Ads and Your Storefront | Fazal bin Mahmood", "Why the page behind a Facebook or Instagram ad matters as much as the ad, and how to review both as one customer journey."),
 "meta-ads-landing-page-checklist": ("Meta Ads Landing Page Checklist | Fazal bin Mahmood", "A checklist to review your landing page before you launch a Facebook or Instagram campaign: message, offer, form and tracking."),
 "planning-shopify-migration": ("Planning a Shopify Migration | Fazal bin Mahmood", "The content, URL and customer decisions to settle before you move your store to Shopify, from a developer who plans migrations."),
 "shopify-storefront-design": ("Planning a Shopify Storefront | Fazal bin Mahmood", "How to plan a Shopify storefront that connects product content, interface design and a build your team can maintain."),
 "ui-ux-design-handoff": ("From UI/UX Design to a Working Website | Fazal bin Mahmood", "What to include in a UI/UX design handoff so developers can build the website correctly: states, spacing, content and review points."),
 "website-redesign-brief": ("Write a Better Website Redesign Brief | Fazal bin Mahmood", "The questions that turn a broad website redesign request into a focused brief with a clear goal, scope and priorities.")}
