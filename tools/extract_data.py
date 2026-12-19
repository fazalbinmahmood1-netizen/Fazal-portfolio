"""Collect real site content into tools/data.json for the v2 page builder."""
import re, json, html, glob, os
P = "public"
def meta(path):
    h = open(path, encoding="utf-8").read()
    g = lambda pat: html.unescape(re.sub(r"<[^>]+>", "", (re.search(pat, h, re.S) or [None, ""])[1])).strip()
    return {"title": g(r"<title>(.*?)</title>"), "desc": g(r'<meta name="description" content="([^"]*)"'),
            "h1": g(r"<h1[^>]*>(.*?)</h1>"), "img": g(r'<meta property="og:image" content="https://fazalbinmahmood.com([^"]*)"'),
            "date": g(r'"datePublished":"([^"]+)"')}
data = {}
h = open(f"{P}/reviews/index.html", encoding="utf-8").read()
revs = []
for c in re.findall(r'<li class="review-card">(.*?)</li>', h, re.S):
    text = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<blockquote>(.*?)</blockquote>", c, re.S).group(1))).strip()
    who = re.search(r'<p>([^<]+)<span>([^<]+?) · Fiverr review</span>', c)
    st = re.search(r'Rated ([\d.]+) out of 5', c); stars = st.group(1) if st else '5'
    revs.append({"user": html.unescape(who.group(1)), "country": html.unescape(who.group(2)), "text": text, "stars": float(stars)})
data["reviews"] = revs
for kind in ["services", "guides", "projects", "blog"]:
    items = []
    for d in sorted(glob.glob(f"{P}/{kind}/*/index.html")):
        slug = d.split("/")[-2]
        if slug == "page": continue
        m = meta(d); m["slug"] = slug; m["url"] = f"/{kind}/{slug}/"; items.append(m)
    data[kind] = items
json.dump(data, open("tools/data.json", "w"), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in data.items()})
