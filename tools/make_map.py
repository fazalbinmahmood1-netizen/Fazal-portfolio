"""Build assets/world-map.svg from world-atlas countries-110m topojson.
Usage: python3 -I tools/make_map.py <countries-110m.json> <out.svg>"""
import json, sys
SERVED = {"United States of America","Canada","Mexico","Bahamas","Brazil","Uruguay","South Africa",
 "Kenya","Morocco","Spain","France","Belgium","Denmark","United Kingdom","Ireland","Germany","Austria",
 "Italy","Poland","Sweden","Turkey","Albania","Hungary","Saudi Arabia","Egypt","India","Qatar","Israel","Netherlands","United Arab Emirates",
 "Australia","Japan","Portugal","Switzerland","Lithuania","Kuwait"}
# too small for the 110m data: drawn as small markers at their real coordinates
POINTS = {"Singapore": (103.82, 1.35), "Maldives": (73.51, 4.18)}
d = json.load(open(sys.argv[1]))
sx, sy = d["transform"]["scale"]; tx, ty = d["transform"]["translate"]
arcs = []
for a in d["arcs"]:
    x = y = 0; pts = []
    for dx, dy in a:
        x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
    arcs.append(pts)
W, TOP, BOT = 1000, 84, -57
H = (TOP - BOT) / 360 * W
def proj(p):
    lon, lat = p
    return ((lon + 180) / 360 * W, (TOP - lat) / 360 * W)
def ring(r):
    pts = []
    for i in r:
        seg = arcs[i] if i >= 0 else arcs[~i][::-1]
        pts.extend(seg if not pts else seg[1:])
    q = [proj(p) for p in pts]
    out = []; last = None
    for x, y in q:
        c = (round(x, 1), round(y, 1))
        if c != last: out.append(c); last = c
    if len(out) < 3: return ""
    return "M" + "L".join(f"{x:g},{y:g}" for x, y in out) + "Z"
paths = []; found = set()
for g in d["objects"]["countries"]["geometries"]:
    name = g["properties"]["name"]
    if name == "Antarctica" or g.get("type") is None: continue
    polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
    dstr = "".join(ring(r) for poly in polys for r in poly)
    on = name in SERVED
    if on: found.add(name)
    label = "United States" if name.startswith("United States") else name
    attr = f' class="on" data-name="{label}"' if on else ""
    paths.append(f'<path{attr} d="{dstr}"/>')
for name, p in POINTS.items():
    x, y = proj(p); R = 1.4
    paths.append(f'<path class="on" data-name="{name}" d="M{x-R:.1f},{y:.1f}a{R},{R} 0 1,0 {2*R},0a{R},{R} 0 1,0 -{2*R},0Z"/>')
missing = SERVED - found
assert not missing, missing
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" role="img" '
       f'aria-labelledby="map-title"><title id="map-title">Countries where Fazal bin Mahmood has clients</title>'
       + "".join(paths) + "</svg>")
open(sys.argv[2], "w").write(svg)
print(len(svg), "bytes,", len(found), "countries")
