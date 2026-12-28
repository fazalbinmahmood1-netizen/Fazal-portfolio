"""Hand drawn sketches for the book, made in code. The lettering is our own single stroke hand, so there is no font licence to worry about."""
import math, random
INK, HONEY, SOFT, PAPER = "#1c1917", "#ecc885", "#b9aa93", "#fffdf8"
# marker colors for the drawings: soft ones to fill, strong ones for lines. No orange.
RED, GREEN, BLUE, LILAC, PINK = "#f29a94", "#9ad6a6", "#9cc6f2", "#cdb9f0", "#f6b3d0"
RED2, GREEN2, BLUE2, LILAC2 = "#d6453d", "#2e9a57", "#2f72cf", "#7d5bd0"
# each glyph: width, then strokes of x,y points. y 0 is the cap line, 10 the base line. "~" in front means smooth curve
G = {
"A": (7, "0,10 3.4,0 7,10|1.5,6.6 5.6,6.3"), "B": (6, "0.4,0 0.3,10|~0.4,0 4.4,0.2 5.2,2.4 3.6,4.6 0.5,4.8|~0.5,4.8 4.9,5 5.9,7.4 4.2,9.8 0.3,10"),
"C": (6.4, "~6,1.6 4,0 1.4,1.4 0.2,5 1.4,8.8 4,10 6.2,8.6"), "D": (6.6, "0.4,0 0.3,10|~0.3,0 4.4,0.8 6.5,4.6 4.8,8.8 0.3,10"),
"E": (5.4, "5,0.1 0.4,0 0.3,10 5.3,9.9|0.4,4.9 4.2,4.7"), "F": (5.2, "5.1,0 0.4,0.1 0.3,10|0.4,5 4.2,4.8"),
"G": (6.8, "~6.2,1.6 4,0 1.4,1.3 0.2,5 1.4,8.8 4,10 6.3,8.6 6.5,5.8|3.8,5.8 6.6,5.7"), "H": (6.4, "0.4,0 0.3,10|6.1,0 6.2,10|0.4,5 6.1,4.8"),
"I": (1.4, "0.7,0 0.7,10"), "J": (5, "~4.6,0 4.7,6.6 3.6,9.6 1.6,9.8 0.2,8"), "K": (6, "0.4,0 0.3,10|5.6,0 0.5,5.6|2.2,4.2 6,10"),
"L": (5, "0.4,0 0.3,10 4.9,9.8"), "M": (8, "0.2,10 0.8,0 4,6.6 7.2,0 7.9,10"), "N": (6.6, "0.3,10 0.4,0 6.2,10 6.3,0"),
"O": (7.2, "~3.6,0 1,1.4 0.1,5 1.2,8.7 3.7,10 6.2,8.6 7.1,5 6,1.3 3.4,0"), "P": (5.8, "0.4,0 0.3,10|~0.4,0 4.6,0.2 5.7,2.8 4.2,5.4 0.4,5.6"),
"Q": (7.2, "~3.6,0 1,1.4 0.1,5 1.2,8.7 3.7,10 6.2,8.6 7.1,5 6,1.3 3.4,0|4.4,7 7.2,10.6"), "R": (6, "0.4,0 0.3,10|~0.4,0 4.6,0.2 5.6,2.6 4.2,5 0.4,5.3|2.6,5.2 6,10"),
"S": (5.8, "~5.4,1.4 3,0 0.7,1.4 1,3.8 4.6,5.7 5.6,7.8 3.6,9.9 0.3,8.6"), "T": (6, "0,0.2 6,0|3,0.1 2.9,10"),
"U": (6.4, "~0.4,0 0.3,6.6 1.4,9.4 3.4,10 5.4,9.2 6.1,6.4 6.1,0"), "V": (6.6, "0,0 3.3,10 6.6,0"), "W": (9, "0,0 2.2,10 4.5,3 6.8,10 9,0"),
"X": (6.2, "0.2,0 6,10|6,0 0,10"), "Y": (6.2, "0,0 3.1,5 6.2,0|3.1,5 3,10"), "Z": (6, "0.3,0.1 5.8,0 0.2,10 6,9.8"),
"0": (6, "~3,0 0.8,1.6 0.2,5 0.9,8.6 3,10 5.1,8.5 5.8,5 5.1,1.5 2.8,0"), "1": (3, "0.2,2 1.9,0 1.8,10"), "2": (5.8, "~0.4,2.2 1.6,0.3 4,0.1 5.4,2 4.6,4.6 0.2,10|0.2,10 5.8,9.7"),
"3": (5.6, "~0.4,1 3,0 5,1.6 4.6,3.8 2.2,4.7|~2.2,4.7 5,5.2 5.5,7.6 3.6,9.9 0.2,9"), "4": (6.2, "4.4,10 4.5,0 0.1,7 6.2,6.8"),
"5": (5.6, "5.2,0 1,0.1 0.6,4.4|~0.6,4.4 3.4,3.7 5.4,5.8 5,8.6 2.6,10 0.2,9"), "6": (5.8, "~4.8,0.3 1.8,2.4 0.3,6.4 1.4,9.4 3.4,10 5.4,8.6 5.2,5.8 3,4.8 0.6,6.6"),
"7": (5.6, "0.1,0.1 5.6,0 2,10"), "8": (5.8, "~3,4.6 0.9,3 1.2,0.8 3,0 4.8,0.9 4.9,3 3,4.6 0.6,6.6 0.8,9 3,10 5.2,9 5.2,6.6 3,4.6"),
"9": (5.8, "~5.2,3.4 3.2,5.2 0.8,4.2 0.6,1.6 2.6,0 4.8,0.9 5.3,3.4 4.6,7 2.8,10"),
".": (1.2, "0.4,9.5 0.7,9.9"), ",": (1.4, "0.8,9.2 0.3,11.4"), "!": (1.4, "0.8,0 0.7,6.8|0.6,9.5 0.8,9.9"), "?": (5, "~0.2,1.8 1.8,0 4.2,0.6 4.6,2.8 2.5,4.8 2.3,6.9|2.2,9.5 2.4,9.9"),
"+": (5.4, "2.7,2.8 2.7,8|0.1,5.5 5.4,5.3"), "-": (4, "0.2,5.4 3.8,5.3"), "=": (5, "0.1,4 5,3.8|0.1,7 5,6.8"), "%": (7.4, "6.6,0 0.8,10|~1.6,0.4 0.2,1.8 1.6,3.4 3,1.8 1.5,0.4|~5.8,6.6 4.4,8.2 5.8,9.8 7.2,8.2 5.7,6.6"),
"$": (5.8, "~5.4,2 3,0.8 0.8,2.2 1,4 4.6,5.8 5.5,7.6 3.6,9.2 0.3,8.2|2.9,-0.8 2.8,10.8"), ":": (1.2, "0.5,3.6 0.7,4|0.5,8.4 0.7,8.8"), "'": (1, "0.6,0 0.4,2.4"), "/": (4.6, "4.4,-0.4 0.2,10.4"),
"(": (2.6, "~2.4,-0.6 0.6,2.6 0.6,7.4 2.4,10.8"), ")": (2.6, "~0.2,-0.6 2,2.6 2,7.4 0.2,10.8"), "&": (6.8, "~6.4,10 1.6,3.4 1.6,0.9 3.2,0 4.4,1.4 3.4,3.6 0.6,6.4 0.8,9.2 3,10 6.2,6"), "#": (6.4, "2.2,0.4 1.2,9.8|5.2,0.4 4.2,9.8|0.4,3.5 6.4,3.3|0,6.8 6,6.6"), "*": (4, "2,1 2,5|0.3,2 3.7,4|3.7,2 0.3,4"),
}
def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")
def curve(p):
    d = f"M{n(p[0][0])} {n(p[0][1])}"
    for i in range(len(p) - 1):
        a, b, c, e = p[max(i-1, 0)], p[i], p[i+1], p[min(i+2, len(p)-1)]
        d += f"C{n(b[0]+(c[0]-a[0])/6)} {n(b[1]+(c[1]-a[1])/6)} {n(c[0]-(e[0]-b[0])/6)} {n(c[1]-(e[1]-b[1])/6)} {n(c[0])} {n(c[1])}"
    return d
class Sketch:
    def __init__(s, w=400, h=240, seed=1): s.w, s.h, s.o, s.t, s.r = w, h, [], [], random.Random(seed)
    def j(s, a=1.2): return s.r.uniform(-a, a)
    def path(s, d, w=2.4, c=INK, fill="none", dash="", op=1):
        s.o.append(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}"' + (f' stroke-dasharray="{dash}"' if dash else "") + (f' opacity="{op}"' if op != 1 else "") + "/>"); return s
    def line(s, *pts, w=2.4, c=INK, k=1.2, dash="", close=False):
        """A slightly wobbly line through the points."""
        p = list(pts) + ([pts[0]] if close else []); d = ""
        for a, b in zip(p, p[1:]):
            L = math.hypot(b[0]-a[0], b[1]-a[1]); q = min(k, L / 30)
            m1 = (a[0]+(b[0]-a[0])*.35+s.j(q), a[1]+(b[1]-a[1])*.35+s.j(q)); m2 = (a[0]+(b[0]-a[0])*.7+s.j(q), a[1]+(b[1]-a[1])*.7+s.j(q))
            d += f"M{n(a[0]+s.j(q*.5))} {n(a[1]+s.j(q*.5))}C{n(m1[0])} {n(m1[1])} {n(m2[0])} {n(m2[1])} {n(b[0]+s.j(q*.5))} {n(b[1]+s.j(q*.5))}"
        return s.path(d, w, c, dash=dash)
    def curve(s, *pts, w=2.4, c=INK, fill="none", dash=""): return s.path(curve([(x+s.j(.5), y+s.j(.5)) for x, y in pts]), w, c, fill, dash)
    def fill(s, *pts, c=HONEY, op=1):
        """Marker fill, a little off the outline on purpose."""
        return s.path("M" + "L".join(f"{n(x+s.j(2))} {n(y+s.j(2))}" for x, y in pts) + "Z", 0, "none", c, op=op)
    def rect(s, x, y, w, h, f=None, t=2.4, c=INK, dash=""):
        if f: s.fill((x+3, y+3), (x+w+2, y+2), (x+w+2, y+h+2), (x+2, y+h+3), c=f)
        return s.line((x, y), (x+w, y), (x+w, y+h), (x, y+h), w=t, c=c, close=True, dash=dash)
    def circle(s, x, y, r, f=None, t=2.4, c=INK, ry=None):
        ry = ry or r
        if f: s.o.append(f'<ellipse cx="{n(x+2)}" cy="{n(y+2)}" rx="{n(r)}" ry="{n(ry)}" fill="{f}" stroke="none"/>')
        p = [(x+r*(1+s.j(.03))*math.cos(a), y+ry*(1+s.j(.03))*math.sin(a)) for a in (i*math.pi/6 - 1.2 for i in range(13))]
        return s.path(curve(p), t, c)
    def arrow(s, x1, y1, x2, y2, w=2.4, c=INK, bend=0, head=9):
        mx, my = (x1+x2)/2 - (y2-y1)*bend, (y1+y2)/2 + (x2-x1)*bend
        s.curve((x1, y1), (mx, my), (x2, y2), w=w, c=c); a = math.atan2(y2-my, x2-mx)
        return s.path("".join(f"M{n(x2)} {n(y2)}L{n(x2-head*math.cos(a+d))} {n(y2-head*math.sin(a+d))}" for d in (.5, -.5)), w, c)
    def width(s, t, z): return sum((G[c][0] + 2.1 if c in G else 4.4) for c in t.upper()) * z / 10 - .21*z
    def text(s, x, y, t, z=13, a="m", c=INK, w=None):
        """Hand lettering. y is the base line, z the letter height, a = l, m or r."""
        L = t.split("/n"); s.t.append(t)
        for k, ln in enumerate(L):
            W = s.width(ln, z); X = x - (W/2 if a == "m" else W if a == "r" else 0); Y = y + k*z*1.65; d = ""
            for ch in ln.upper():
                if ch not in G: X += 4.4*z/10; continue
                gw, st = G[ch]; dy = s.j(.35)*z/13
                for q in st.split("|"):
                    sm = q[0] == "~"; P = [tuple(map(float, u.split(","))) for u in q.lstrip("~").split()]
                    P = [(X+(px+s.j(.22))*z/10, Y-z+(py+s.j(.22))*z/10+dy) for px, py in P]
                    d += curve(P) if sm else "M" + "L".join(f"{n(a_)} {n(b_)}" for a_, b_ in P)
                X += (gw+2.1)*z/10
            s.path(d, w or round(max(1.5, z*.135), 1), c)
        return s
    def mark(s, x, y, w, h=12, c=HONEY): return s.fill((x, y), (x+w, y-2), (x+w+3, y+h), (x+2, y+h+1), c=c)
    def man(s, x, y, z=1, mood="", arms="down", f=None):
        """Stick figure standing with feet at x, y. About 70 high at z=1."""
        hy = y-60*z; s.circle(x, hy, 10*z, f); s.line((x, hy+10*z), (x, y-22*z)); s.line((x, y-22*z), (x-9*z, y)); s.line((x, y-22*z), (x+9*z, y)); sh = hy+19*z
        A = dict(down=((-11, 20), (11, 20)), up=((-14, -16), (14, -16)), point=((-11, 20), (20, -4)), hold=((14, 8), (16, 2)), shrug=((-15, 4), (15, 4)), left=((-20, -4), (11, 20)))[arms]
        for ax, ay in A: s.line((x, sh), (x+ax*z, sh+ay*z))
        if mood:
            for ex in (-3.4, 3.4): s.o.append(f'<circle cx="{n(x+ex*z)}" cy="{n(hy-2*z)}" r="1.4" fill="{INK}" stroke="none"/>')
            m = dict(happy=[(-4, 2.6), (0, 5.4), (4, 2.6)], sad=[(-4, 6), (0, 3), (4, 6)], flat=[(-4, 4), (0, 4), (4, 4)])[mood]; s.path(curve([(x+a*z, hy+b*z) for a, b in m]), 1.8)
        return s
    def phone(s, x, y, w=62, h=112, f=PAPER):
        s.fill((x, y), (x+w, y), (x+w, y+h), (x, y+h), c=f); r = 8
        s.path(f"M{x+r} {y}L{x+w-r} {y+n0(s)}Q{x+w} {y} {x+w} {y+r}L{x+w+n0(s)} {y+h-r}Q{x+w} {y+h} {x+w-r} {y+h}L{x+r} {y+h+n0(s)}Q{x} {y+h} {x} {y+h-r}L{x+n0(s)} {y+r}Q{x} {y} {x+r} {y}"); return s.line((x+w*.38, y+6), (x+w*.62, y+6), w=2)
    def browser(s, x, y, w=150, h=110, f=PAPER):
        s.rect(x, y, w, h, f); s.line((x, y+13), (x+w, y+13), w=1.8)
        for i in range(3): s.circle(x+8+i*8, y+6.8, 2, t=1.4)
        return s
    def words(s, x, y, w, k=3, g=9, c=SOFT, t=3):
        for i in range(k): s.line((x, y+i*g), (x+w*(1 if i < k-1 else .62)-s.r.uniform(0, w*.1), y+i*g), w=t, c=c)
        return s
    def btn(s, x, y, w=54, h=18, t="BUY", f=HONEY, z=9): s.rect(x, y, w, h, f, 2); return s.text(x+w/2, y+h/2+z/2, t, z) if t else s
    def tick(s, x, y, z=1, c=GREEN2): return s.line((x, y), (x+5*z, y+6*z), (x+15*z, y-9*z), w=3, c=c)
    def cross(s, x, y, z=1, c=RED2): return s.line((x, y), (x+11*z, y+11*z), w=3, c=c).line((x+11*z, y), (x, y+11*z), w=3, c=c)
    def bottle(s, x, y, z=1, f=HONEY): s.rect(x-10*z, y-30*z, 20*z, 30*z, f, 2.2); s.rect(x-5*z, y-39*z, 10*z, 9*z, None, 2.2); return s.line((x-6*z, y-17*z), (x+6*z, y-17*z), w=2)
    def star(s, x, y, r=8, f=HONEY):
        p = [(x+(r if i % 2 == 0 else r*.45)*math.sin(i*math.pi/5), y-(r if i % 2 == 0 else r*.45)*math.cos(i*math.pi/5)) for i in range(10)]
        if f: s.fill(*p, c=f)
        return s.line(*p, w=1.8, k=.4, close=True)
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" fill="none" stroke-linecap="round" stroke-linejoin="round">{"".join(s.o)}</svg>'
def n0(s): return round(s.j(.8), 1)
