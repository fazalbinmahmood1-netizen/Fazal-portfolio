"""The free book at /book/. Words live in tools/content/book.txt, drawings in tools/book_art.py. Run after build_v2.py."""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v2 as B, book_art
from build_v2 import e
BV = "1"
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
        if ln.startswith("# "): t, line, k = ln[2:].split(" | "); ch.append(dict(t=t, line=line, art=k, ideas=[], recap=[], todo=[])); idea = None
        elif ln.startswith("## "): t, pr, k = ln[3:].split(" | "); idea = dict(t=t, proof=pr, art=k, body=[], tip="", src=[]); ch[-1]["ideas"].append(idea)
        elif ln.startswith("= "): ch[-1]["recap"].append(ln[2:])
        elif ln.startswith("+ "): ch[-1]["todo"].append(ln[2:])
        elif ln.startswith("> "): idea["tip"] = ln[2:]
        elif ln.startswith("@ "): idea["src"].append(ln[2:].split(" | "))
        else: idea["body"].append(ln)
    return ch
def body_html(lines):
    out = []; kind = None; buf = []
    def flush():
        nonlocal buf, kind
        if kind == "wb": out.append('<ul class="bk-wb">' + "".join(f'<li class="{"bad" if a == "W" else "ok"}"><b>{"Weak" if a == "W" else "Better"}</b><span>{rich(t)}</span></li>' for a, t in buf) + "</ul>")
        if kind == "ol": out.append('<ol class="bk-ol">' + "".join(f"<li>{rich(t)}</li>" for t in buf) + "</ol>")
        if kind == "r": out.append('<table class="bk-res"><thead><tr><th>Store</th><th>Conversion rate</th><th>Measured</th></tr></thead><tbody>' + "".join(f"<tr><td>{e(a)}</td><td><b>{e(b)}</b></td><td>{e(c)}</td></tr>" for a, b, c in buf) + "</tbody></table>")
        buf = []; kind = None
    for ln in lines:
        k, v = ("wb", (ln[0], ln[3:])) if re.match(r"[WB]: ", ln) else ("ol", ln.split(". ", 1)[1]) if re.match(r"\d\. ", ln) else ("r", ln[3:].split(" | ")) if ln.startswith("R: ") else ("p", ln)
        if k != kind: flush()
        if k == "p": out.append(f"<p>{rich(ln)}</p>")
        else: kind = k; buf.append(v)
    flush(); return "".join(out)
def build():
    ch = parse(); ideas = sum(len(c["ideas"]) for c in ch); pg = []; no = lambda: len(pg) + 1
    def add(cls, inner, id_="", chap=""): pg.append(f'<article class="pg {cls}"{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""} data-c="{e(chap)}"><div class="pgi">{inner}</div><footer class="pgf"><span>{e(chap or TITLE)}</span><span>{no()}</span></footer></article>')
    add("pg-title", f'<p class="bk-k">A free book by</p><p class="bk-by">Fazal bin Mahmood</p><h2>Websites<br>that sell</h2><p>Design, conversion, funnels and SEO for online stores, in small drawings and simple words.</p>{art("path", "The ad, the page and the email keep the same promise")}', "start")
    add("", f'''<h2>Read this first</h2><p>I build websites and run marketing for online brands. I have done it since {B.FACTS["since"]}, on more than {B.FACTS["projects"].replace("+", "")} projects.</p>
<p>Most advice about websites is copied from other advice. So this book goes back to the original tests, studies and official documents, and keeps what a store owner can use.</p>
<p>Some famous tips did not survive. You will see which ones.</p>
<h3>How sure can you be?</h3><p>Every idea has a small label.</p><dl class="bk-key"><dt>Strong proof</dt><dd>A large test, or an official document</dd><dt>Good sign</dt><dd>One good study, or research from one market</dd><dt>One test only</dt><dd>Interesting. Try it yourself first</dd><dt>Working rule</dt><dd>Simple math or craft. No study needed</dd><dt>My clients</dt><dd>Numbers from stores I worked on</dd></dl>''')
    toc = "".join(f'<li><a href="#ch-{i+1}"><span>{e(c["t"])}</span></a></li>' for i, c in enumerate(ch))
    add("pg-toc", f'<h2>Contents</h2><ol class="bk-toc">{toc}</ol>', "contents")
    add("", '''<h2>How to use it</h2><p>One page, one idea. One drawing to remember it by. One thing to try.</p><p>You do not have to read it in order. Go to the chapter that hurts the most.</p>
<ul class="bk-go"><li><b>Visitors come but nobody buys?</b><span>Chapters 2, 6 and 7</span></li><li><b>Carts are full but orders are not?</b><span>Chapter 8</span></li><li><b>Ads are too expensive?</b><span>Chapters 1 and 9</span></li><li><b>Google does not show you?</b><span>Chapters 11 and 12</span></li><li><b>Planning a redesign?</b><span>Chapter 14</span></li></ul><p>Each chapter ends with a short list. Tick what you finish. The book remembers it on this device.</p>''')
    parts = [""]
    for i, c in enumerate(ch, 1):
        name = f'{i}. {c["t"]}'
        add("pg-open", f'<p class="bk-n">Chapter {i}</p><h2>{e(c["t"])}</h2><p class="bk-line">{e(c["line"])}</p>{art(c["art"], c["t"])}', f"ch-{i}", name)
        for d in c["ideas"]:
            pic = "" if d["art"] == "results" else art(d["art"], d["t"])
            src = f'<p class="bk-src">{"Sources" if len(d["src"]) > 1 else "Source"}: ' + ". ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in d["src"]) + "</p>" if d["src"] else ""
            tip = f'<p class="bk-tip"><b>Try this</b>{rich(d["tip"])}</p>' if d["tip"] else ""
            add("", f'<p class="bk-proof p-{d["proof"]}">{PROOF[d["proof"]]}</p><h3 class="bk-h">{e(d["t"])}</h3>{pic}{body_html(d["body"])}{tip}{src}', "", name)
        add("pg-recap", f'<h3 class="bk-h">Chapter {i} in short</h3><ul class="bk-short">{"".join(f"<li>{e(x)}</li>" for x in c["recap"])}</ul><h4>Do this now</h4><ul class="bk-do">{"".join(f"<li><label><input type={chr(34)}checkbox{chr(34)} data-k={chr(34)}{i}-{j}{chr(34)}><span>{e(x)}</span></label></li>" for j, x in enumerate(c["todo"]))}</ul>', "", name)
    myths = [("A red button sells more", "Color changes moved revenue by 0.0% on average", 3), ("Design for the F pattern", "People read like that when the page guides them badly", 4), ("People do not scroll", "They do, but each screen gets less attention", 2),
             ("Send the cart email in one hour", "In a real test it lost sales. A day later won", 9), ("Free shipping always pays", "For everyone, it brought orders but not profit", 8), ("Aim for perfect 5.0 reviews", "Buying peaked between 4.0 and 4.7", 6),
             ("Ask Google again and again", "Repeating the request does nothing", 11), ("You need llms.txt for AI", "Google ignores it and most files are never opened", 13)]
    add("pg-myths", '<h2>Eight tips to stop repeating</h2><ul class="bk-myth">' + "".join(f'<li><s>{e(a)}</s><span>{e(b)}. <a href="#ch-{n}">Chapter {n}</a></span></li>' for a, b, n in myths) + "</ul>", "myths")
    add("pg-end", f'<h2>Now go and fix one thing</h2>{art("signature", "Now go build")}<p>Do not try to do all of it. Pick the chapter that hurts the most, do its short list, and look at your numbers again next month.</p><p>Want a second pair of eyes? Send me your website. I will show you what I would fix first. It is free.</p><p><a class="btn" href="/free-audit/">Get my free audit</a></p><p class="bk-note">Facts and links were checked in December 2026. Rules and tools change, so check the source before a big decision. Every store is different.</p>', "end")
    desc = f"Free book by Fazal bin Mahmood on websites that sell: hero, color, type, product photos, cart, checkout, funnels and SEO. {ideas} ideas with sources."
    title = "Websites That Sell | Free Ecommerce Design, CRO & SEO Book"
    n = len(pg)
    body = f'''<section class="band bk-hero" aria-labelledby="h1"><div class="wrap"><a class="bk-cover" href="#start" data-book aria-label="Open the book">{B.book("Websites that sell").replace(' loading="lazy"', ' fetchpriority="high"')}</a>
<div><p class="eyebrow">Free book. No sign up.</p><h1 id="h1" class="display">Websites<br><span class="a">that sell</span></h1>
<p class="bk-lead">What really works in store design, conversion, funnels and SEO. {ideas} small ideas with simple drawings, and the source where there is a study behind it.</p>
<div class="actions"><a class="btn" href="#start" data-book>Open the book</a><a class="tlink" href="#contents">Read it as a page</a></div>
<p class="bk-meta">{len(ch)} chapters. {n} short pages. Written by Fazal bin Mahmood.</p></div></div></section>
<div id="book" class="bk-flat" data-cover="/assets/book-cover.webp?v={BV}">{"".join(pg)}</div>'''
    hp = [{"@type": "Chapter", "position": i, "name": c["t"], "description": c["line"], "url": f"{B.SITE}/book/#ch-{i}"} for i, c in enumerate(ch, 1)]
    bk = {"@type": "Book", "@id": f"{B.SITE}/book/#book", "name": TITLE, "url": f"{B.SITE}/book/", "description": desc, "bookFormat": "https://schema.org/EBook", "numberOfPages": n, "inLanguage": "en", "isAccessibleForFree": True, "datePublished": "2026-12-28",
          "author": {"@id": f"{B.SITE}/#person"}, "image": f"{B.SITE}/assets/booklet-websites-that-sell.webp", "about": ["Ecommerce website design", "Conversion rate optimization", "Sales funnels", "Ecommerce SEO"], "hasPart": hp}
    ld = B.schema("/book/", title, desc, "WebPage", [bk], [("Home", "/"), ("Guides", "/guides/"), (TITLE, "/book/")])
    out = B.head("/book/", title, desc, ld, og="/assets/booklet-websites-that-sell.webp", ogalt="Websites That Sell, a free book by Fazal bin Mahmood", extra_css=f'<link rel="stylesheet" href="/assets/book.css?v={BV}">') + "\n<body>\n" + B.header("/guides/") + f'\n<main id="main">\n{body}\n</main>\n' + B.footer() + f'<script src="/assets/book.js?v={BV}" defer></script>\n</body></html>\n'
    B.write("/book/", out); print("pages", n, "ideas", ideas)
if __name__ == "__main__": build()
