"""Free calculators at /tools/. Each one is a page of the book made into its own tool. Run after build_book.py.
The math lives in public/assets/tools.js, the look in public/assets/tools.css."""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v2 as B, build_book as K
from html import escape as e
PDF_URL = "/downloads/websites-that-sell.pdf"
TV = "1"  # bump when tools.js, tools.css change after publishing
IDEAS = len(re.findall(r"(?m)^## ", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "book.txt"), encoding="utf-8").read()))

def fld(k, label, v, unit=""):
    u = f'<i>{unit}</i>' if unit else ""
    return f'<label class="tl-f"><span>{label}</span><span class="tl-i{" has-u" if unit else ""}"><input type="number" inputmode="decimal" min="0" step="any" data-i="{k}" value="{v}">{u}</span></label>'
def row(k, label, v): return f'<p class="tl-r"><span>{label}</span><output data-o="{k}">{v}</output></p>'
def big(k, label, v): return f'<p class="tl-k">{label}</p><output class="tl-big" data-o="{k}">{v}</output>'

TOOLS = [
 dict(slug="break-even-roas-calculator", key="roas", art="order80", name="Break even ROAS calculator", short="Break even ROAS",
  h1='Break even <span class="a">ROAS</span> calculator', card="What one order really leaves you, and the ROAS your ads must beat.",
  title="Break Even ROAS Calculator | Free, With Profit per Order",
  desc="Free break even ROAS calculator for online stores. Enter order value, product cost, shipping and fees to see what you keep per order and the ROAS your ads must beat.",
  lead="See what one order really leaves you, and the ROAS your ads must beat before you earn a cent.",
  ins=fld("p", "One order is worth", 80) + fld("c", "The product costs you", 24) + fld("s", "Shipping and packing", 10) + fld("f", "Fees and returns", 6),
  out=big("roas", "Your break even ROAS", "2.00") + row("keep", "You keep per order", "40.00") + row("margin", "Your margin before ads", "50%") + row("cpa", "Most you can pay for one order", "40.00"),
  say="You keep 40.00 from each 80.00 order before ads. Below a ROAS of 2.00 your ads lose money.",
  how=["What you keep = order value, minus the product cost, minus shipping and packing, minus fees and returns.", "Break even ROAS = order value / what you keep."],
  ex="An $80 order with a $24 product cost, $10 for shipping and $6 in fees leaves you $40. 80 / 40 = 2. So every $1 of ads must bring back $2 in sales, only to break even.",
  do=[("Judge ads on what you keep", "Most dashboards show sales. Your bank account only sees what is left after costs. I call that your keep number."),
      ("Set your real target", "Break even is the floor, not the goal. Add the profit you want on top and use that as your ROAS target."),
      ("Raise the keep number first", "A higher order value or a lower shipping cost moves your break even ROAS more than any ad setting.")],
  faq=[("What is break even ROAS?", "Break even ROAS is the return on ad spend at which your ads neither make nor lose money. Below it, every order from ads costs you more than it leaves you."),
       ("How do I calculate break even ROAS?", "Divide the order value by what you keep from that order before ads. If an $80 order leaves you $40, your break even ROAS is 2."),
       ("What is a good ROAS for an online store?", "There is no single good number. A store that keeps 60% of each order breaks even at 1.67. A store that keeps 20% needs 5. Work out your own number first."),
       ("Should I count customers who order again?", "This calculator looks at the first order only. If many customers order again, you can accept a lower ROAS on the first order. The customer lifetime value calculator shows how much lower.")],
  svc=("/services/meta-ads/", "Meta ads")),
 dict(slug="max-cpc-calculator", key="cpc", art="click", name="Max CPC calculator", short="Max cost per click",
  h1='Max <span class="a">CPC</span> calculator', card="The most you can pay for one click before your ads lose money.",
  title="Max CPC Calculator | What You Can Pay for a Click",
  desc="Free max CPC calculator. Enter your conversion rate and what you keep per order to see the most you can pay for one click before your ads lose money.",
  lead="The most you can pay for one click before your ads lose money on the first order.",
  hint='<p class="tl-hint">Not sure what you keep per order? Work it out with the <a href="/tools/break-even-roas-calculator/">break even ROAS calculator</a>.</p>',
  ins=fld("cr", "Visitors who buy", 2, "%") + fld("keep_", "You keep per order", 40),
  out=big("cpc", "Most you can pay for a click", "0.80") + row("cpc2", "If one more in 100 would buy", "1.20") + row("cpa", "Most you can pay for one order", "40.00"),
  say="One visitor is worth 0.80 to you. Pay more than that for a click and you lose money on the first order.",
  how=["Max CPC = the share of visitors who buy x what you keep per order."],
  ex="If 2 of 100 visitors buy and each order leaves you $40, one visitor is worth 80 cents. 0.02 x 40 = 0.80.",
  do=[("Compare it with what you pay now", "Open your ad account and look at your real cost per click. If it is above this number, the ads lose money on the first order."),
      ("Fix the page before the bid", "Make the page better so 3 of 100 buy, and the same click is worth $1.20. This is why the website comes before the ads."),
      ("Use your own numbers per channel", "Visitors from search, social and email buy at different rates. Run the calculator once for each.")],
  faq=[("What is max CPC?", "Max CPC is the highest cost per click at which an ad still breaks even on the first order. It depends on two things: how many visitors buy, and what one order leaves you."),
       ("How do I calculate my break even cost per click?", "Multiply your conversion rate by what you keep per order. With a 2% conversion rate and $40 kept per order, the break even cost per click is $0.80."),
       ("Why is my cost per click higher than my max CPC?", "Either the clicks are too expensive or too few visitors buy. You can lower the bid, find a cheaper audience, raise the conversion rate, or raise what you keep per order.")],
  svc=("/services/meta-ads/", "Meta ads")),
 dict(slug="discount-break-even-calculator", key="discount", art="discount", name="Discount break even calculator", short="Discount break even",
  h1='Discount <span class="a">break even</span> calculator', card="How many more orders a discount needs to earn the same money.",
  title="Discount Break Even Calculator | Extra Sales You Need",
  desc="Free discount break even calculator. See how many more orders a 10%, 20% or 30% discount needs before it earns the same money as full price.",
  lead="How many more orders a discount needs before it earns the same money as full price.",
  hint='<p class="tl-hint">Not sure what you keep per order? Work it out with the <a href="/tools/break-even-roas-calculator/">break even ROAS calculator</a>.</p>',
  ins=fld("p", "One order is worth", 80) + fld("keep_", "You keep per order", 40) + fld("d", "Your discount", 20, "%"),
  out=big("dmore", "More orders needed to earn the same", "67%") + row("dkeep", "You keep after the discount", "24.00") + row("dper", "Orders needed for every 100 now", "167"),
  say="A 20% discount takes 16.00 out of the 40.00 you keep. You need 67% more orders to earn the same money.",
  how=["Keep after the discount = what you keep per order, minus the discount in money.", "More orders needed = old keep number / new keep number, minus 1."],
  ex="20% off an $80 order is $16. All of it comes out of the $40 you keep, so you keep $24. 40 / 24 = 1.67. You need 67% more orders to earn the same.",
  do=[("A discount is paid from profit", "The price drops by 20%. Your profit on that order drops by 40%. The costs stay the same."),
      ("Check your last sale", "Did orders really go up by the number above? If not, the sale cost you money."),
      ("Try a smaller cut or a threshold", "A 10% discount needs far fewer extra orders than 20%. Free shipping above a set order value can lift the order instead of cutting it.")],
  faq=[("How many more sales do I need to break even on a discount?", "Divide what you keep per order at full price by what you keep after the discount, then take away 1. If you keep $40 at full price and $24 after the discount, you need 67% more orders."),
       ("Does a 20% discount need 20% more sales?", "No. When you keep half of the price, a 20% discount needs 67% more orders. The thinner your margin, the more orders you need."),
       ("When does a discount make sense?", "When it brings customers who order again, clears stock you must sell, or when the extra orders really pass the number in this calculator. Discounts can work. But they are paid from profit, not from price.")],
  svc=("/services/shopify-development/", "Shopify development")),
 dict(slug="ecommerce-funnel-calculator", key="leak", art="leakfind", name="Ecommerce funnel calculator", short="Funnel leak finder",
  h1='Ecommerce <span class="a">funnel</span> calculator', card="Find the step of your store that loses the most buyers.",
  title="Ecommerce Funnel Calculator | Find Your Biggest Leak",
  desc="Free ecommerce funnel calculator. Enter visitors, carts, checkouts and orders to see your add to cart, checkout and conversion rates, and which step leaks the most.",
  lead="Type in one month of numbers and see which step of your store loses the most buyers.",
  ins=fld("fv", "Visitors", 10000) + fld("fa", "Added to cart", 600) + fld("fc", "Reached checkout", 300) + fld("fo", "Orders", 150),
  out='<p class="tl-k">Your three steps</p><div class="tl-steps">' + "".join(f'<div class="tl-st" data-st="{j}"><output data-o="l{j+1}">{v}</output><span>{t}</span><small>Usual: {u}</small></div>' for j, (v, t, u) in enumerate((("6%", "add to cart", "7%"), ("50%", "of carts reach checkout", "46%"), ("50%", "of checkouts pay", "46%")))) + "</div>" + row("conv", "Conversion rate", "1.5%"),
  say="Your biggest drop is before the cart. Start with the product page.",
  how=["Add to cart rate = carts / visitors.", "Checkout rate = checkouts / carts.", "Payment rate = orders / checkouts.", "Conversion rate = orders / visitors."],
  ex="In a 2026 benchmark of 530 Shopify stores, the middle store turned about 7% of visits into carts, 46% of carts into checkouts and 46% of checkouts into orders. The calculator marks the step where you are furthest below.",
  do=[("Fix from the bottom up", "People in your checkout already want to buy. A leak there is the cheapest one to close."),
      ("Look at phones and desktops separately", "One number for both hides the problem. Run the calculator once for each."),
      ("Then watch, do not guess", "Open recordings of visits that reached the leaking step and did not go on. Watch twenty.")],
  faq=[("What is a good add to cart rate?", "In a 2026 benchmark of 530 Shopify stores, the middle store saw about 7 of 100 visits add something to the cart. Your own rate depends on your price, your traffic and your product."),
       ("What is a good ecommerce conversion rate?", "In the same benchmark the three steps multiply to about 1.5 orders for every 100 visits. Use it as a rough line, not as a target."),
       ("Where do I find these numbers in Shopify?", "Open Analytics in your Shopify admin and look for the online store conversion rate report. It shows sessions, added to cart, reached checkout and sessions converted.")],
  svc=("/services/shopify-development/", "Shopify development")),
 dict(slug="ab-test-sample-size-calculator", key="test", art="crowd", name="A/B test sample size calculator", short="A/B test sample size",
  h1='A/B test <span class="a">sample size</span> calculator', card="How many visitors and months a test needs before it proves anything.",
  title="A/B Test Sample Size Calculator | Visitors and Months",
  desc="Free A/B test sample size calculator. Enter your visitors, conversion rate and the lift you hope for to see how many visitors and months one test needs.",
  lead="How many visitors you need, and how many months it takes, before a test can prove anything.",
  ins=fld("fv", "Visitors a month", 10000) + fld("cr", "Visitors who buy", 2, "%") + fld("lift", "Lift you hope for", 10, "%"),
  out=big("tn", "Visitors needed for each version", "78,400") + row("tt", "Visitors for the whole test", "156,800") + row("tm", "Time for one test", "15.7 months"),
  say="This test is too slow for your store. Fix clear problems and compare before and after.",
  how=["Visitors for each version = 16 x p x (1 - p) / (the change you want to see)².", "p is the share of visitors who buy. The 16 is the common shortcut for 80% power and 95% confidence."],
  ex="Say 2 of 100 visitors buy and you hope for 10% more. The change you want to see is 0.2 points. 16 x 0.02 x 0.98 / 0.002² = 78,400 visitors for each version.",
  do=[("Choose the end date before you start", "Stopping at the first good moment can make you wrong up to 26% of the time, not 5%."),
      ("Test big changes only", "A 10% lift needs about four times the visitors of a 20% lift. Small stores should test offers and pages, not button colors."),
      ("Too slow? Fix, watch, ask", "Repair what is broken, watch five people buy, and ask buyers what almost stopped them. None of this needs a test.")],
  faq=[("How long should an A/B test run?", "Until it reaches the number of visitors you planned, and for full weeks, so that every weekday is counted. Decide the end date before you start."),
       ("Can a small store run A/B tests?", "Often not on small changes. With 10,000 visitors a month and 2 of 100 buying, proving a 10% lift takes more than a year. Bigger changes need fewer visitors."),
       ("What does the 16 in the formula mean?", "It is a shortcut that covers 80% power and 95% confidence for a test with two versions. Exact tools give slightly different numbers.")],
  svc=("/services/conversion-rate-optimisation/", "Conversion rate optimization")),
 dict(slug="customer-lifetime-value-calculator", key="value", art="second", name="Customer lifetime value calculator", short="Customer lifetime value",
  h1='Customer <span class="a">lifetime value</span> calculator', card="What a new customer is worth in the first year.",
  title="Customer Lifetime Value Calculator for Online Stores",
  desc="Free customer lifetime value calculator for online stores. See what one new customer is worth in the first year and the most you can pay to win one.",
  lead="What one new customer is worth to your store in the first year, and the most you can pay to win one.",
  hint='<p class="tl-hint">Not sure what you keep per order? Work it out with the <a href="/tools/break-even-roas-calculator/">break even ROAS calculator</a>.</p>',
  ins=fld("keep_", "You keep per order", 40) + fld("rr", "Of 100 new customers, how many order again in a year", 20) + fld("xo", "Extra orders each of them places", 1),
  out=big("lv", "One new customer is worth, in the first year", "48.00") + row("lv1", "From the first order", "40.00") + row("lv2", "From repeat orders", "8.00") + row("cac", "Most you can pay to win a customer", "48.00"),
  say="20 of 100 customers come back, so each new customer is worth 48.00 in the first year, not 40.00.",
  how=["First year value = what you keep per order x (1 + the share who order again x their extra orders)."],
  ex="You keep $40 per order and 20 of 100 new customers order once more within a year. 40 x (1 + 0.2 x 1) = 48. One new customer is worth $48, not $40.",
  do=[("Win the second order early", "When a second order comes, it comes early. A reminder after four months is mostly too late."),
      ("Do not spend the whole value", "The number above is break even over a year, and you wait a year to get it back. Most stores should pay less."),
      ("Raise the repeat rate", "Going from 20 to 30 repeat buyers in 100 lifts the value of every new customer from 48 to 52, with no extra ad spend.")],
  faq=[("What is customer lifetime value?", "Customer lifetime value is the money one customer leaves you over the whole time they buy from you. This calculator counts the first year only, which is the part you can measure."),
       ("How is this different from a full LTV formula?", "It is careful on purpose. It counts one year and uses what you keep, not what you sell. Longer formulas look better on paper but depend on guesses about years you have not seen yet."),
       ("What is a good repeat purchase rate?", "In one data set of Shopify stores, about one first time buyer in five ordered again within a year. Check your own number in your store reports.")],
  svc=("/services/ecommerce-marketing/", "Ecommerce marketing")),
]
BY = {t["key"]: t for t in TOOLS}
def url(t): return f'/tools/{t["slug"]}/'
def card(t): return f'<a class="tl-card" href="{url(t)}"><em>{TOOLS.index(t) + 1:02d}</em><b>{e(t["short"])}</b><span>{e(t["card"])}</span><u>Open the calculator</u></a>'
lead_form = B.lead_form
COVER = f'<img src="/assets/booklet-websites-that-sell-600.webp" srcset="/assets/booklet-websites-that-sell-600.webp 600w, /assets/booklet-websites-that-sell.webp 1200w" sizes="(max-width: 900px) 240px, 340px" width="1200" height="1350" alt="Websites That Sell, a free book by Fazal bin Mahmood" loading="lazy">'
def book_band():
    return f'''<section class="ld-band" aria-labelledby="bookh"><div class="wrap ld-grid"><a class="ld-cover" href="/book/">{COVER}</a>
<div class="ld-copy"><p class="eyebrow">From my free book</p><h2 id="bookh">This calculator is one page of Websites That Sell</h2><p>{IDEAS} ideas on design, pricing, checkout, funnels and SEO for online stores. Small drawings, simple words and your own numbers.</p>
{lead_form(1)}<p class="ld-alt"><a href="/book/">Or read the book online, free and with no sign up</a></p></div></div></section>'''
def shell(path, title, desc, body, ld):
    css = f'<link rel="stylesheet" href="/assets/tools.css?v={TV}"><link rel="stylesheet" href="/assets/lead.css?v={B.LV}">'
    out = B.head(path, title, desc, ld, og="/assets/booklet-websites-that-sell.webp", ogalt="Free ecommerce calculators by Fazal bin Mahmood", extra_css=css) + "\n<body>\n" + B.header("/tools/") + f'\n<main id="main">\n{body}\n</main>\n' + B.footer(book=False) + f'<script src="/assets/tools.js?v={TV}" defer></script>\n</body></html>\n'
    B.write(path, out)
def crumbs(trail): return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(f'<a href="{u}">{e(n)}</a>' if u else f'<span aria-current="page">{e(n)}</span>' for n, u in trail) + "</nav>"

def build_tool(t):
    path = url(t)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    others = "".join(card(o) for o in TOOLS if o is not t)
    body = f'''<section class="band tl-hero" aria-labelledby="h1"><div class="wrap">{crumbs([("Home", "/"), ("Free tools", "/tools/"), (t["name"], "")])}
<p class="eyebrow">Free calculator. No sign up.</p><h1 id="h1" class="display">{t["h1"]}</h1><p class="tl-lead">{e(t["lead"])}</p></div></section>
<section class="tl-main" aria-label="Calculator"><div class="wrap"><div class="tl-calc" data-calc="{t["key"]}"><div class="tl-in"><p class="tl-k">Your numbers</p><div class="tl-fs n{t["ins"].count("<label")}">{t["ins"]}</div><p class="tl-note"><span>Any currency works. Your numbers stay on this device.</span><button type="button" data-reset>Reset</button></p>{t.get("hint", "")}</div>
<div class="tl-out" aria-live="polite">{t["out"]}<p class="tl-say" data-o="say">{e(t["say"])}</p></div></div></div></section>
<section class="sec tl-how" aria-labelledby="how"><div class="wrap tl-two"><div><h2 id="how" class="tl-h2">How it is calculated</h2>{"".join(f'<p class="tl-fx">{e(x)}</p>' for x in t["how"])}<h3 class="tl-h3">An example</h3><p>{e(t["ex"])}</p></div>
<figure class="tl-fig"><img src="/assets/book/{t["art"]}.svg?v={K.BV}" width="400" height="200" alt="Hand drawn sketch from the book for the {e(t["name"].lower())}" loading="lazy"><figcaption>A page from my book, Websites That Sell</figcaption></figure></div></section>
<section class="sec sec-grey" aria-labelledby="do"><div class="wrap"><h2 id="do" class="tl-h2">What to do with your number</h2><ol class="tl-do">{"".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in t["do"])}</ol>
<p class="tl-svc">Want me to look at your numbers with you? <a href="/free-audit/">Get a free 15 minute audit</a>, or see how I help with <a href="{t["svc"][0]}">{e(t["svc"][1])}</a>.</p></div></section>
{book_band()}
<section class="sec faq-sec" aria-labelledby="faq"><div class="wrap"><div class="faq"><h2 id="faq">Questions about this calculator</h2>{faq}</div></div></section>
<section class="sec sec-grey" aria-labelledby="more"><div class="wrap"><h2 id="more" class="tl-h2">More free calculators</h2><div class="tl-cards">{others}</div></div></section>'''
    app = {"@type": "WebApplication", "@id": f"{B.SITE}{path}#app", "name": t["name"], "url": B.SITE + path, "description": t["desc"], "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
           "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": {"@id": f"{B.SITE}/#person"}, "isPartOf": {"@id": f"{B.SITE}/book/#book"}}
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    ld = B.schema(path, t["title"], t["desc"], extra=[app, faq_ld], trail=[("Home", "/"), ("Free tools", "/tools/"), (t["name"], path)])
    shell(path, t["title"], t["desc"], body, ld)

def build_hub():
    title = "Free Ecommerce Calculators | ROAS, CPC, Discount, LTV"
    desc = "Six free ecommerce calculators by Fazal bin Mahmood: break even ROAS, max CPC, discount break even, funnel leaks, A/B test sample size and customer lifetime value."
    body = f'''<section class="band tl-hero hub" aria-labelledby="h1"><div class="wrap">{crumbs([("Home", "/"), ("Free tools", "")])}
<p class="eyebrow">Free tools. No sign up.</p><h1 id="h1" class="display">Free <span class="a">ecommerce</span> calculators</h1><p class="tl-lead">Six small calculators from my free book, Websites That Sell. Type in your own numbers. They stay on your device.</p></div></section>
<section class="tl-main hub" aria-label="Calculators"><div class="wrap"><div class="tl-cards big">{"".join(card(t) for t in TOOLS)}</div></div></section>
<section class="sec sec-grey" aria-labelledby="order"><div class="wrap"><h2 id="order" class="tl-h2">Use them in this order</h2><ol class="tl-do">
<li><h3>Start with what you keep</h3><p>The <a href="{url(BY["roas"])}">break even ROAS calculator</a> gives you your keep number. The other calculators use it.</p></li>
<li><h3>Then check your ads and offers</h3><p>See what a click may cost with the <a href="{url(BY["cpc"])}">max CPC calculator</a>, and what a sale really costs with the <a href="{url(BY["discount"])}">discount break even calculator</a>.</p></li>
<li><h3>Then find the leak</h3><p>The <a href="{url(BY["leak"])}">funnel calculator</a> shows which step loses the most buyers. The <a href="{url(BY["test"])}">sample size calculator</a> tells you if you can test a fix, and the <a href="{url(BY["value"])}">lifetime value calculator</a> shows what a new customer is worth.</p></li></ol></div></section>
{book_band()}'''
    lst = {"@type": "ItemList", "name": "Free ecommerce calculators", "itemListElement": [{"@type": "ListItem", "position": i, "name": t["name"], "url": B.SITE + url(t)} for i, t in enumerate(TOOLS, 1)]}
    ld = B.schema("/tools/", title, desc, "CollectionPage", [lst], [("Home", "/"), ("Free tools", "/tools/")])
    shell("/tools/", title, desc, body, ld)

def sitemap():
    p = os.path.join(B.ROOT, "sitemap.xml"); s = open(p, encoding="utf-8").read(); day = "2026-12-28"
    for u in ["/tools/"] + [url(t) for t in TOOLS]:
        loc = f"<loc>{B.SITE}{u}</loc>"
        if loc not in s: s = s.replace("</urlset>", f"<url>{loc}<lastmod>{day}</lastmod></url></urlset>")
    s = re.sub(r"(<loc>" + re.escape(B.SITE) + r"/book/</loc><lastmod>)[^<]*", r"\g<1>" + day, s)
    open(p, "w", encoding="utf-8").write(s)

def build_thanks():
    """Where the form lands without JavaScript. Not in the sitemap, not for search engines."""
    title = "Your PDF Is Ready | Websites That Sell"; desc = "Download the PDF of Websites That Sell, the free book by Fazal bin Mahmood."
    body = f'''<section class="ld-band" aria-labelledby="h1"><div class="wrap ld-grid"><span class="ld-cover">{COVER.replace(' loading="lazy"', "")}</span>
<div class="ld-copy"><p class="eyebrow">Free PDF</p><h1 id="h1" class="ld-h1">Your PDF is ready</h1><p>The whole book, with worksheets for your own numbers and a score sheet for your store.</p>
<a class="ld-dl" href="{PDF_URL}" download="Websites That Sell by Fazal bin Mahmood.pdf">Download the PDF</a><p class="ld-next">Want me to look at your store? <a href="/free-audit/">Get a free 15 minute audit</a></p></div></div></section>'''
    css = f'<meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/lead.css?v={B.LV}">'
    out = B.head("/book/pdf/", title, desc, B.schema("/book/pdf/", title, desc), og="/assets/booklet-websites-that-sell.webp", ogalt="Websites That Sell, a free book by Fazal bin Mahmood", extra_css=css) + "\n<body>\n" + B.header("/guides/") + f'\n<main id="main">\n{body}\n</main>\n' + B.footer(book=False) + "\n</body></html>\n"
    B.write("/book/pdf/", out)

PRIV = '<h2>The free book as a PDF</h2><p>When you ask for the PDF of my book, I collect your email address. I may email you about the book and my work. You can ask me to stop, or to delete your address, at any time by emailing <a href="mailto:info@xylosolutions.com">info@xylosolutions.com</a>.</p>'
def extras():
    p = os.path.join(B.ROOT, "privacy", "index.html"); s = open(p, encoding="utf-8").read()
    if "The free book as a PDF" not in s:
        assert "<h2>How your request is used</h2>" in s
        open(p, "w", encoding="utf-8").write(s.replace("<h2>How your request is used</h2>", PRIV + "<h2>How your request is used</h2>", 1))
    p = os.path.join(B.ROOT, "privacy", "index.html"); s = open(p, encoding="utf-8").read()
    def sw(a, b):
        nonlocal s
        if b not in s: assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
    sw("I collect your name, email address, chosen service and budget range, plus your website and phone number if you provide them.", "I collect your name, email address, website and budget range.")
    sw("This site does not use marketing tracking or advertising cookies.", "This site does not use marketing tracking or advertising cookies. I count visits, button clicks and form requests as daily totals, with the website that sent the visitor and the country. This uses no cookies, and I do not store your IP address or anything that identifies you with these totals. If your browser sends a Do Not Track or Global Privacy Control signal, your visit is not counted.")
    if B.CAL: sw("<h2>Cookies and hosting</h2>", '<h2>Booking a call</h2><p>After you send the audit form, you can pick a time in a calendar by Cal.com. Your name and email are passed to Cal.com to make the booking, and Cal.com may use its own cookies. See the <a href="https://cal.com/privacy" rel="noopener">Cal.com privacy policy</a>.</p><h2>Cookies and hosting</h2>')
    open(p, "w", encoding="utf-8").write(s)
    p = os.path.join(B.ROOT, "terms", "index.html"); s = open(p, encoding="utf-8").read()
    sw("The audit is a free 15-minute conversation about your website and goals.", "The audit is a free 15 minute conversation about your website and goals, followed by an email with the 3 fixes I think matter most.")
    if B.CAL: sw("Sending a request does not create a confirmed appointment or require you to buy services. We will agree a suitable time directly.", "Sending a request does not require you to buy services. Your appointment is confirmed when you pick a time in the calendar.")
    open(p, "w", encoding="utf-8").write(s)
    p = os.path.join(B.ROOT, "_headers"); s = open(p, encoding="utf-8").read()
    if "/downloads/*" not in s: open(p, "a", encoding="utf-8").write("\n# The PDF of the book is given for an email address. Keep the file out of search results.\n/downloads/*\n  X-Robots-Tag: noindex\n")
    p = os.path.join(B.ROOT, "llms.txt"); s = open(p, encoding="utf-8").read()
    if "## Free tools" not in s:
        block = "\n## Free tools\n\n" + f"- [Free ecommerce calculators]({B.SITE}/tools/): six calculators from the book Websites That Sell\n" + "".join(f"- [{t['name']}]({B.SITE}{url(t)}): {t['card']}\n" for t in TOOLS)
        open(p, "w", encoding="utf-8").write(s.rstrip("\n") + "\n" + block)

def build():
    for t in TOOLS: build_tool(t)
    build_hub(); build_thanks(); sitemap(); extras(); print("tools", len(TOOLS) + 1)
if __name__ == "__main__": build()
