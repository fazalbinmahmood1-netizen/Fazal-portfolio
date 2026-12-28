"""The PDF edition of the book. Same words and drawings as /book/, made to work on paper:
calculators become worksheets, the quiz answer moves to the end of the chapter, the score is filled in by hand.
Needs the local preview on http://localhost:8765 (serving public/). Run: python3 -I tools/book_pdf.py [out.pdf]"""
import os, sys, re, json, time, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v2 as B, build_book as K
from cdp import Chrome
HOST = "http://localhost:8765"; W, H = 576, 768  # 6 x 8 inches, the shape of the cover
CSS = """
@page{size:6in 8in;margin:0}
*{-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{margin:0;padding:0;background:#fffdf8;color:#1c1917}
body::before,body::after{display:none!important}
.cov{width:6in;height:8in;break-after:page;background:#1c1917;overflow:hidden}.cov img{width:100%;height:100%;object-fit:cover;display:block}
.pg{width:6in;height:8in;box-sizing:border-box;display:flex;flex-direction:column;break-after:page;break-inside:avoid;overflow:hidden;background:#fffdf8;font-size:var(--fs,18px)}
.pg:last-child{break-after:auto}
.pg .pgi{flex:1;min-height:0;overflow:hidden;padding:.58in .62in .04in}
.pg .pgf{padding:.1in .62in .3in}
.pg-open .pgi,.pg-title .pgi,.pg-end .pgi{display:flex;flex-direction:column;justify-content:center}
.pg-title .pgi{align-items:center}
.pg .bk-art{max-width:23em}
.bk-box{display:inline-block;box-sizing:border-box;min-width:4.4em;height:1.95em;border:1.5px solid #1c1917;border-radius:.4em;background:#fff;vertical-align:middle}
.bk-ws .bk-ci label{font-size:.74em}.bk-ws .bk-ci .bk-box{width:100%;height:2.3em}
.pg .bk-ws .bk-co{align-items:center;margin:0 0 .3em}
.pg .bk-ws .bk-co.big .bk-box{min-width:6.2em;height:2.3em;border-width:2px;box-shadow:3px 3px 0 #bfe6c7}
.pg .bk-cf{font:400 .68em/1.42 Inter,Roboto,Arial,sans-serif;color:var(--ps);margin:.55em 0 0;border-top:1.5px dashed #cfc7b8;padding-top:.45em}
.bk-calc[data-calc=leak] .bk-ci{grid-template-columns:repeat(4,1fr)}
.bk-calc[data-calc=leak] .bk-co .bk-box{width:100%;height:2.6em;margin-bottom:.25em}
.bk-wt{width:100%;border-collapse:collapse;font-size:.8em;margin:0 0 .2em}.bk-wt th{font-weight:600;font-size:.86em;text-align:left;color:var(--ps);padding:0 0 .3em}.pg .bk-wt td{border-top:1px solid #e4ddcf;padding:.24em 0;color:#1c1917;background:none}.pg .bk-wt th{background:none}.bk-wt td b{font-variant-numeric:tabular-nums}
.bk-cb{display:inline-block;box-sizing:border-box;width:1.2em;height:1.2em;border:1.8px solid #1c1917;border-radius:.25em;background:#fff;flex:none;margin-top:.12em}
.pg .bk-qp{display:flex;gap:1.8em;font:700 .95em/1.3 Inter,Roboto,Arial,sans-serif;margin:.25em 0 .5em}.bk-qp span{display:flex;gap:.5em;align-items:center}.bk-qp .bk-cb{margin:0}
.pg .bk-qn{font:400 .74em/1.4 Inter,Roboto,Arial,sans-serif;color:var(--ps);margin:0}
.bk-ans{border:2px solid #1c1917;border-radius:.7em;padding:.6em .85em .65em;margin:1.1em 0 0;background:#fff;box-shadow:4px 4px 0 #cdb9f0;font-size:.9em;line-height:1.42}.pg .bk-ans p{margin:0}.pg .bk-ans .bk-qk{margin:0 0 .25em}
.bk-do label{cursor:default}
.bk-sp li{display:grid;grid-template-columns:1fr 3.6em 2.6em;gap:.6em;align-items:center;border-top:1px solid #e4ddcf;padding:.24em 0;font:500 .8em/1.25 Inter,Roboto,Arial,sans-serif}.bk-sp .bk-box{min-width:0;width:100%;height:1.75em}.bk-sp em{font-style:normal;color:var(--ps)}
.bk-sp .tot{font-weight:800;border-top:2px solid #1c1917;padding-top:.4em}.bk-sp .tot .bk-box{border-width:2px;box-shadow:3px 3px 0 #bfe6c7}
"""
FIT = """(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.complete||new Promise(r=>{i.onload=i.onerror=r})));
const out=[];document.querySelectorAll('.pg').forEach((p,n)=>{const b=p.querySelector('.pgi');let f=18,a=1;const fits=()=>b.scrollHeight<=b.clientHeight+1,set=()=>{p.style.setProperty('--fs',f+'px');p.style.setProperty('--a',a)};set();
while(!fits()&&f>16){f-=.25;set()}while(!fits()&&a>.62){a-=.04;set()}while(!fits()&&f>13){f-=.25;set()}
out.push([n+1,f,b.scrollHeight-b.clientHeight,b.scrollWidth-b.clientWidth,(p.querySelector('h2,h3')||{}).textContent,[...p.querySelectorAll('img')].every(i=>i.naturalWidth>0)])});return JSON.stringify(out)})()"""
def html():
    K.PDF = True; ch, pg, ideas = K.pages(); K.PDF = False
    body = "".join(pg).replace(' loading="lazy"', "").replace('href="/', f'href="{B.SITE}/').replace(' target="_blank" rel="noopener"', "")
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{K.TITLE}, by Fazal bin Mahmood</title><meta name="author" content="Fazal bin Mahmood">
<link rel="stylesheet" href="/assets/v2.css?v={B.V}"><link rel="stylesheet" href="/assets/book.css?v={K.BV}"><style>{CSS}</style></head>
<body><div class="cov"><img src="/assets/book-cover.webp?v={K.BV}" alt="{K.TITLE}, a free book by Fazal bin Mahmood"></div>{body}</body></html>''', len(pg)
def make(out, shots=""):
    doc, n = html(); tmp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public", "_bookpdf.html"); open(tmp, "w", encoding="utf-8").write(doc)
    c = Chrome()
    try:
        s = c.page(W, H, False); c.send("Emulation.setEmulatedMedia", s, media="print"); c.goto(s, HOST + "/_bookpdf.html")
        fit = json.loads(c.js(s, FIT)); small = [x for x in fit if x[1] < 15]; over = [x for x in fit if x[2] > 1 or x[3] > 1]; broken = [x for x in fit if not x[5]]
        print("pages", n + 1, "smallest text", min(x[1] for x in fit), "under 15px", [(x[0], x[1], x[4]) for x in small], "overflow", [(x[0], x[2], x[3], x[4]) for x in over], "broken images", broken)
        if shots:
            for i in [int(x) for x in shots.split(",")]: c.shot(s, f"{out}.p{i}.png", i * H, H, W, 1.6)
        d = c.send("Page.printToPDF", s, printBackground=True, preferCSSPageSize=True, generateDocumentOutline=True, generateTaggedPDF=True)
        open(out, "wb").write(base64.b64decode(d["data"])); print("wrote", out, os.path.getsize(out) // 1024, "KB")
    finally:
        c.close(); os.remove(tmp)
if __name__ == "__main__":
    make(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "Websites That Sell by Fazal bin Mahmood.pdf"), sys.argv[2] if len(sys.argv) > 2 else "")
