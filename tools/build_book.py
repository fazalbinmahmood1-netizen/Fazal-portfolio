"""The free book at /book/. Words live in tools/content/book.txt, drawings in tools/book_art.py. Run after build_v2.py."""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v2 as B, book_art
from build_v2 import e
BV = "3"
TITLE = "Websites That Sell"
PROOF = {"proven": "Strong proof", "good": "Good sign", "weak": "One test only", "rule": "Working rule", "mine": "My clients"}
SAID = book_art.build(os.path.join(B.ROOT, "assets", "book"))
def rich(t): return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(t))
def art(k, h):
    words = ", ".join(w.capitalize() for w in SAID[k] if len(w) > 1)
    return f'<img class="bk-art" src="/assets/book/{k}.svg?v={BV}" width="400" height="200" alt="{e("Hand drawn sketch: " + h + (". Labels: " + words if words else ""))}" loading="lazy">'
def parse():
    ch = []; idea = None
    for ln in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "book.txt"), encoding="utf-8").read().split("\n"):
        if not ln.strip(): continue
        if ln.startswith("# "): t, line, k = ln[2:].split(" | "); ch.append(dict(t=t, line=line, art=k, ideas=[], recap=[], todo=[], quiz=None)); idea = None
        elif ln.startswith("## "): t, pr, k = ln[3:].split(" | "); idea = dict(t=t, proof=pr, art=k, body=[], tip="", src=[]); ch[-1]["ideas"].append(idea)
        elif ln.startswith("? "): ch[-1]["quiz"] = ln[2:].split(" | ")
        elif ln.startswith("= "): ch[-1]["recap"].append(ln[2:])
        elif ln.startswith("+ "): ch[-1]["todo"].append(ln[2:])
        elif ln.startswith("> "): idea["tip"] = ln[2:]
        elif ln.startswith("@ "): idea["src"].append(ln[2:].split(" | "))
        else: idea["body"].append(ln)
    return ch
SOURCES = False  # the source lines stay in book.txt for our own fact checks, they are not printed
PDF = False  # tools/book_pdf.py sets this: the same pages, made to work on paper
def fld(k, label, v, unit="", step="any"):
    if PDF: return f'<label><span>{label}</span><b class="bk-box"></b>{f"<i>{unit}</i>" if unit else ""}</label>'
    return f'<label><span>{label}</span><input type="number" inputmode="decimal" min="0" step="{step}" data-i="{k}" value="{v}" aria-label="{label}">{f"<i>{unit}</i>" if unit else ""}</label>'
def outp(k, label, v, big=""):
    if PDF: return f'<p class="bk-co{" big" if big else ""}"><span>{label}</span><b class="bk-box"></b></p>'
    return f'<p class="bk-co{" big" if big else ""}"><span>{label}</span><output data-o="{k}">{v}</output></p>'
def calcs(): return {
"keep": ("Try it with your numbers", fld("p", "One order is worth", 80) + fld("c", "The product costs you", 24) + fld("s", "Shipping and packing", 10) + fld("f", "Fees and returns", 6), outp("keep", "You keep per order", "40.00", 1) + '<p class="bk-cn">Any currency works. The book remembers your numbers on this device.</p>'),
"click": ("Try it with your numbers", fld("cr", "Visitors who buy", 2, "%") + fld("keep_", "You keep per order", 40), outp("cpc", "The most you can pay for one click", "0.80", 1) + outp("cpc2", "If one more in 100 would buy", "1.20")),
"discount": ("Try your next discount", fld("p", "One order is worth", 80) + fld("keep_", "You keep per order", 40) + fld("d", "Your discount", 20, "%"), outp("dkeep", "You keep after the discount", "24.00") + outp("dmore", "More orders needed to earn the same", "67%", 1)),
"leak": ("Find your biggest leak. Use one month.", fld("fv", "Visitors", 10000, step=1) + fld("fa", "Added to cart", 600, step=1) + fld("fc", "Checkouts", 300, step=1) + fld("fo", "Orders", 150, step=1), outp("l1", "add to cart", "6%") + outp("l2", "of carts reach checkout", "50%") + outp("l3", "of checkouts pay", "50%") + '<p class="bk-cv" data-o="lmsg">Your biggest drop is before the cart. Start with the product page.</p>'),
"test": ("Can your store prove it?", fld("fv", "Visitors a month", 10000, step=1) + fld("cr", "Who buy", 2, "%") + fld("lift", "Hoped lift", 10, "%"), outp("tn", "Visitors needed for each version", "78,400") + outp("tm", "How long one test would take", "15.7 months", 1)),
"value": ("What is a new customer worth?", fld("keep_", "You keep per order", 40) + fld("rr", "Of 100 new customers, how many reorder in a year", 20, step=1), outp("lv", "One new customer is worth, in the first year", "48.00", 1) + '<p class="bk-cn">Pay more than this to win a customer and you lose money.</p>'),
}
HOW = {
"keep": "Order value, minus the product cost, minus shipping and packing, minus fees and returns.",
"click": "Your keep number x the share of visitors who buy. With 2 in 100 and 40 kept, that is 0.02 x 40.",
"discount": "Keep number after the discount = keep number minus the discount in money. Orders needed = old keep number / new keep number. 40 / 24 = 1.67, so 67% more.",
"leak": "Carts / visitors. Checkouts / carts. Orders / checkouts. The middle store in the benchmark gets about 7%, 46% and 46%. Start with the step where you are furthest below.",
"value": "Keep number x (1 + the share who order again). With 20 in 100 and 40 kept, that is 40 x 1.2.",
}
def sheet(k):
    """A calculator as a paper worksheet: the same boxes, empty, with the way to work it out."""
    t, a, b = calcs()[k]
    if k == "test":
        rows = "".join(f"<tr><td>{x} in 100</td><td><b>{y}</b></td></tr>" for x, y in ((1, "158,400"), (2, "78,400"), (3, "51,700"), (5, "30,400")))
        return f'<div class="bk-calc bk-ws"><p class="bk-ck">Can your store prove a 10% lift?</p><table class="bk-wt"><thead><tr><th>Visitors who buy</th><th>Visitors needed for each version</th></tr></thead><tbody>{rows}</tbody></table><div class="bk-cr"><p class="bk-co"><span>My visitors in a month</span><b class="bk-box"></b></p><p class="bk-co big"><span>Months one test would take</span><b class="bk-box"></b></p></div><p class="bk-cf">Months = visitors needed x 2 / your visitors in a month.</p></div>'
    b = re.sub(r'<p class="bk-c[nv]".*?</p>', "", b)
    return f'<div class="bk-calc bk-ws" data-calc="{k}"><p class="bk-ck">{t.replace("Try it with your numbers", "Write in your own numbers").replace("Try your next discount", "Work out your next discount")}</p><div class="bk-ci">{a}</div><div class="bk-cr">{b}</div><p class="bk-cf">{HOW[k]}</p></div>'
def calc(k):
    if PDF: return sheet(k)
    t, a, b = calcs()[k]; return f'<div class="bk-calc" data-calc="{k}"><p class="bk-ck">{t}</p><div class="bk-ci">{a}</div><div class="bk-cr" aria-live="polite">{b}</div></div>'
def body_html(lines):
    out = []; kind = None; buf = []
    def flush():
        nonlocal buf, kind
        if kind == "wb": out.append('<ul class="bk-wb">' + "".join(f'<li class="{"bad" if a == "W" else "ok"}"><b>{"Weak" if a == "W" else "Better"}</b><span>{rich(t)}</span></li>' for a, t in buf) + "</ul>")
        if kind == "ol": out.append('<ol class="bk-ol">' + "".join(f"<li>{rich(t)}</li>" for t in buf) + "</ol>")
        if kind == "k": out.append('<dl class="bk-key">' + "".join(f"<dt>{rich(a)}</dt><dd>{rich(b)}</dd>" for a, b in buf) + "</dl>")
        if kind == "r": out.append('<table class="bk-res"><thead><tr><th>Store</th><th>Conversion rate</th><th>Measured</th></tr></thead><tbody>' + "".join(f"<tr><td>{e(a)}</td><td><b>{e(b)}</b></td><td>{e(c)}</td></tr>" for a, b, c in buf) + "</tbody></table>")
        buf = []; kind = None
    for ln in lines:
        k, v = ("wb", (ln[0], ln[3:])) if re.match(r"[WB]: ", ln) else ("ol", ln.split(". ", 1)[1]) if re.match(r"\d\. ", ln) else ("r", ln[3:].split(" | ")) if ln.startswith("R: ") else ("k", ln[3:].split(" | ")) if ln.startswith("K: ") else ("c", ln[1:]) if ln.startswith("!") else ("p", ln)
        if k != kind: flush()
        if k == "p": out.append(f"<p>{rich(ln)}</p>")
        elif k == "c": out.append(calc(v))
        else: kind = k; buf.append(v)
    flush(); return "".join(out)
BOX = '<i class="bk-cb"></i>'
def pages():
    ch = parse(); ideas = sum(len(c["ideas"]) for c in ch); pg = []; no = lambda: len(pg) + 1
    def add(cls, inner, id_="", chap=""): pg.append(f'<article class="pg {cls}"{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""} data-c="{e(chap)}"><div class="pgi">{inner}</div><footer class="pgf"><span>{e(chap or TITLE)}</span><span>{no()}</span></footer></article>')
    add("pg-title", f'<p class="bk-k">A free book by</p><p class="bk-by">Fazal bin Mahmood</p><h2>Websites<br>that sell</h2><p>Design, conversion, funnels and SEO for online stores. Small drawings, simple words, and your own numbers.</p>{art("path", "The ad, the page and the email keep the same promise")}', "start")
    add("", f'''<h2>Read this first</h2><p>I build websites and run marketing for online brands. I have done it since {B.FACTS["since"]}, on more than {B.FACTS["projects"].replace("+", "")} projects.</p>
<p>Most advice about websites is copied from other advice. So this book goes back to the original tests, studies and official documents, and keeps what a store owner can use.</p>
<p>Some famous tips did not survive. You will see which ones.</p>
<h3>How sure can you be?</h3><p>Every idea has a small label.</p><dl class="bk-key"><dt>Strong proof</dt><dd>A large test, or an official document</dd><dt>Good sign</dt><dd>One good study, or research from one market</dd><dt>One test only</dt><dd>Interesting. Try it yourself first</dd><dt>Working rule</dt><dd>Simple math or craft. No study needed</dd><dt>My clients</dt><dd>Numbers from stores I worked on</dd></dl>''')
    toc = "".join(f'<li><a href="#ch-{i+1}"><span>{e(c["t"])}</span></a></li>' for i, c in enumerate(ch))
    add("pg-toc", f'<h2>Contents</h2><ol class="bk-toc">{toc}</ol>', "contents")
    add("", f'''<h2>How to use it</h2><p>One page, one idea. One drawing to remember it by. One thing to try.</p><p>This book also asks you to do things.</p>
<dl class="bk-key bk-how"><dt>True or myth?</dt><dd>Each chapter opens with a question. Guess before you read. You remember more that way.</dd><dt>Your numbers</dt><dd>{"Some pages have a small worksheet. Write your own numbers into it." if PDF else "Some pages have a small calculator. Type your own numbers into it."}</dd><dt>Your score</dt><dd>Each chapter ends with a few boxes. Tick what your store already does. {"The last pages help you add it up and see where to start." if PDF else "The last pages add it up and tell you where to start."}</dd></dl>
<p>You do not have to read it in order. Go to the chapter that hurts the most.</p>{'<p class="bk-note">There is an online edition too. Its pages do the math for you: <a href="/book/">fazalbinmahmood.com/book</a></p>' if PDF else ""}''')
    parts = [""]
    for i, c in enumerate(ch, 1):
        name = f'{i}. {c["t"]}'
        qz = ans = ""
        if c["quiz"]:
            qs, qa, qx = c["quiz"]; ans = f'<div class="bk-ans"><p class="bk-qk">True or myth? The answer</p><p><b>{"Myth." if qa == "myth" else "True."}</b> {rich(qx)}</p></div>' if PDF else ""
            qz = f'<div class="bk-q"><p class="bk-qk">Before you read: true or myth?</p><p class="bk-qs">{e(qs)}</p><p class="bk-qp"><span><i class="bk-cb"></i>True</span><span><i class="bk-cb"></i>Myth</span></p><p class="bk-qn">The answer is on the last page of this chapter.</p></div>' if PDF else f'<div class="bk-q" data-q="{i}" data-a="{qa}"><p class="bk-qk">Before you read: true or myth?</p><p class="bk-qs">{e(qs)}</p><div class="bk-qb"><button type="button" data-v="true">True</button><button type="button" data-v="myth">Myth</button></div><p class="bk-qa"><b>{"Myth." if qa == "myth" else "True."}</b>{rich(qx)}</p></div>'
        add("pg-open", f'<p class="bk-n">Chapter {i}</p><h2>{e(c["t"])}</h2><p class="bk-line">{e(c["line"])}</p>{art(c["art"], c["t"])}{qz}', f"ch-{i}", name)
        for d in c["ideas"]:
            pic = "" if d["art"] == "results" else art(d["art"], d["t"])
            src = f'<p class="bk-src">{"Sources" if len(d["src"]) > 1 else "Source"}: ' + ". ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in d["src"]) + "</p>" if d["src"] and SOURCES else ""
            tip = f'<p class="bk-tip"><b>Try this</b>{rich(d["tip"])}</p>' if d["tip"] else ""
            add("", f'<p class="bk-proof p-{d["proof"]}">{PROOF[d["proof"]]}</p><h3 class="bk-h">{e(d["t"])}</h3>{pic}{body_html(d["body"])}{tip}{src}', "", name)
        todo = "".join("<li><label>" + (BOX if PDF else f'<input type="checkbox" data-k="{i}-{j}">') + f"<span>{e(x)}</span></label></li>" for j, x in enumerate(c["todo"]))
        add("pg-recap", f'<h3 class="bk-h">Chapter {i} in short</h3><ul class="bk-short">{"".join(f"<li>{e(x)}</li>" for x in c["recap"])}</ul><h4>Score your store</h4><p class="bk-dn">Tick what is already true. What is left is your to do list.</p><ul class="bk-do">{todo}</ul>{ans}', "", name)
    if PDF:
        rows = "".join(f'<li><span>{i}. {e(c["t"])}</span><b class="bk-box"></b><em>of {len(c["todo"])}</em></li>' for i, c in enumerate(ch, 1))
        add("pg-score", f'<h2>Your store score</h2><p class="bk-ss">Count your ticks for each chapter and write them here.</p><ul class="bk-sp">{rows}<li class="tot"><span>All together</span><b class="bk-box"></b><em>of {sum(len(c["todo"]) for c in ch)}</em></li></ul><p class="bk-sw"><b>Start with the chapter where you ticked the least.</b> Do its open boxes first. Then look at your numbers again next month.</p>', "score")
    else: add("pg-score", '<h2>Your store score</h2><div class="bk-score"><p class="bk-ss">Tick the boxes at the end of each chapter. This page adds them up and shows you which chapter to start with.</p></div>', "score")
    aud = '<p class="bk-note">fazalbinmahmood.com/free-audit</p>' if PDF else ""
    pdf = "" if PDF else '<p class="bk-note"><a href="/book/#pdf" data-pdf>Get this book as a PDF</a></p>'
    add("pg-end", f'<h2>Now go and fix one thing</h2>{art("signature", "Now go build")}<p>Do not try to do all of it. Pick the chapter that hurts the most, do its short list, and look at your numbers again next month.</p><p>Want a second pair of eyes? Send me your website. I will show you what I would fix first. It is free.</p><p><a class="btn" href="/free-audit/">Get my free audit</a></p>{aud}{pdf}<p class="bk-note">Facts were checked in December 2026. Rules and tools change, so check again before a big decision. Every store is different.</p>', "end")
    return ch, pg, ideas
PDFBAND = '''<section id="pdf" class="ld-band slim" aria-labelledby="pdfh"><div class="wrap ld-grid"><div class="ld-copy"><p class="eyebrow">Free PDF</p><h2 id="pdfh">Take the book with you</h2><p>The whole book as a PDF, with worksheets for your own numbers and a score sheet for your store.</p></div>
<form class="ld-form" action="/api/book" method="post" novalidate><label class="sr" for="ld-s0">Your email address</label>
<div class="ld-row"><input id="ld-s0" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" placeholder="you@yourstore.com" required><button type="submit">Get the PDF</button></div>
<input class="ld-hp" name="company" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="ld-err" role="alert" hidden></p><p class="ld-fine">It downloads right away. I may email you about the book and my work. No spam. <a href="/privacy/">Privacy</a></p></form></div></section>'''
def build():
    ch, pg, ideas = pages()
    desc = f"Free book by Fazal bin Mahmood on websites that sell: design, product pages, pricing, checkout, funnels, heatmaps and SEO. {ideas} ideas with drawings, calculators and a store score."
    title = "Websites That Sell | Free Ecommerce Design, CRO & SEO Book"
    n = len(pg)
    body = f'''<section class="band bk-hero" aria-labelledby="h1"><div class="wrap"><a class="bk-cover" href="#start" data-book aria-label="Open the book">{B.book("Websites that sell").replace(' loading="lazy"', ' fetchpriority="high"')}</a>
<div><p class="eyebrow">Free book. No sign up.</p><h1 id="h1" class="display">Websites<br><span class="a">that sell</span></h1>
<p class="bk-lead">What really works in store design, conversion, funnels and SEO. {ideas} small ideas with simple drawings and calculators for your own numbers.</p>
<div class="actions"><a class="btn" href="#start" data-book>Open the book</a><a class="tlink" href="#contents">Read it as a page</a><a class="tlink" href="#pdf" data-pdf>Get the PDF</a></div>
<p class="bk-meta">{len(ch)} chapters. {n} short pages. Written by Fazal bin Mahmood.</p></div></div></section>
{PDFBAND}
<div id="book" class="bk-flat" data-cover="/assets/book-cover.webp?v={BV}">{"".join(pg)}</div>'''
    hp = [{"@type": "Chapter", "position": i, "name": c["t"], "description": c["line"], "url": f"{B.SITE}/book/#ch-{i}"} for i, c in enumerate(ch, 1)]
    bk = {"@type": "Book", "@id": f"{B.SITE}/book/#book", "name": TITLE, "url": f"{B.SITE}/book/", "description": desc, "bookFormat": "https://schema.org/EBook", "numberOfPages": n, "inLanguage": "en", "isAccessibleForFree": True, "datePublished": "2026-12-28",
          "author": {"@id": f"{B.SITE}/#person"}, "image": f"{B.SITE}/assets/booklet-websites-that-sell.webp", "about": ["Ecommerce website design", "Conversion rate optimization", "Sales funnels", "Ecommerce SEO"], "hasPart": hp}
    ld = B.schema("/book/", title, desc, "WebPage", [bk], [("Home", "/"), ("Guides", "/guides/"), (TITLE, "/book/")])
    out = B.head("/book/", title, desc, ld, og="/assets/booklet-websites-that-sell.webp", ogalt="Websites That Sell, a free book by Fazal bin Mahmood", extra_css=f'<link rel="stylesheet" href="/assets/book.css?v={BV}"><link rel="stylesheet" href="/assets/lead.css?v=1">') + "\n<body>\n" + B.header("/guides/") + f'\n<main id="main">\n{body}\n</main>\n' + B.footer() + f'<script src="/assets/book.js?v={BV}" defer></script><script src="/assets/lead.js?v=1" defer></script>\n</body></html>\n'
    B.write("/book/", out); print("pages", n, "ideas", ideas)
if __name__ == "__main__": build()
