"""The drawings in the book. One idea per drawing, black marker line, one honey accent."""
from sketch import *
import math
A = {}
def art(f): A[f.__name__.strip("_")] = f; return f
def S(seed, h=200): return Sketch(400, h, seed)
@art
def money(s):
    s.browser(30, 45, 130, 105); s.star(95, 90, 16); s.words(55, 122, 80, 2); s.arrow(175, 98, 225, 98)
    s.curve((255, 70), (245, 110), (262, 150), (320, 155), (345, 120), (335, 70)); s.line((255, 70), (335, 70)); s.text(296, 120, "$", 24); 
    for x, y in ((282, 172), (300, 184), (318, 174)): s.circle(x, y, 6, HONEY, 2)
    s.text(95, 30, "PRETTY", 13); s.text(296, 52, "LEAKING", 13)
@art
def dials(s):
    for x, t, a in ((70, "VISITORS", -.6), (200, "BUYERS", .2), (330, "ORDER VALUE", .8)):
        s.circle(x, 80, 40, HONEY if x == 200 else None); s.line((x, 80), (x+28*math.sin(a), 80-28*math.cos(a)), w=4); s.circle(x, 80, 3, INK)
        for k in range(-2, 3): s.line((x+44*math.sin(k*.6), 80-44*math.cos(k*.6)), (x+51*math.sin(k*.6), 80-51*math.cos(k*.6)))
        s.text(x, 148, t, 12)
    s.text(135, 86, "X", 15); s.text(265, 86, "X", 15); s.text(200, 186, "= SALES", 18)
@art
def order80(s):
    x = 25
    for w, t, l, f in ((95, "$24", "PRODUCT", None), (45, "$10", "SHIP", None), (32, "$6", "FEES", None), (170, "$40", "YOU KEEP", HONEY)):
        s.rect(x, 80, w, 50, f); s.text(x+w/2, 112, t, 13 if w > 40 else 10); s.text(x+w/2, 154, l, 11 if w > 40 else 9); x += w + 2
    s.text(200, 40, "ONE $80 ORDER", 17); s.line((25, 62), (25, 54), (368, 54), (368, 62))
@art
def click(s):
    for i in range(20): s.circle(40+(i % 10)*17, 55+(i//10)*22, 5.5, HONEY if i in (4, 13) else None, 1.8)
    s.text(116, 120, "2 IN 100 BUY", 13); s.arrow(222, 65, 262, 65); s.rect(280, 36, 90, 56, HONEY); s.text(325, 72, "80C", 20); s.text(325, 120, "PER CLICK", 13); s.text(200, 172, "2% X $40 = $0.80", 16)
@art
def discount(s):
    s.text(105, 28, "FULL PRICE", 13); s.text(295, 28, "20% OFF", 13)
    s.rect(75, 45, 60, 110, HONEY); s.text(105, 108, "$40", 16); s.rect(265, 89, 60, 66, HONEY); s.text(295, 130, "$24", 16); s.rect(265, 45, 60, 44, None, 1.8, dash="6 6"); s.arrow(155, 90, 245, 90); s.text(200, 186, "67% MORE ORDERS NEEDED", 14)
@art
def hero(s):
    s.browser(115, 25, 170, 120); s.text(200, 72, "YOU ARE IN", 12); s.text(200, 93, "THE RIGHT PLACE", 12); s.btn(170, 108, 60, 20, "YES"); s.man(60, 180, 1.15, "happy", "point"); s.man(340, 180, 1.15, "happy", "up", HONEY)
@art
def heroes(s):
    for i, t in enumerate(("PRODUCT", "CATALOG", "SERVICE", "LUXURY")):
        x = 16+i*95; s.phone(x+10, 22, 66, 124); s.text(x+43, 172, t, 11.5)
    s.bottle(59, 92, 1); s.btn(38, 112, 42, 15, "BUY", z=8)
    for a in range(2):
        for b in range(3): s.rect(130+a*26, 54+b*26, 20, 18, HONEY if (a, b) == (0, 0) else None, 1.8)
    s.line((130, 43), (176, 43), w=4, c=SOFT); s.circle(249, 62, 12, HONEY); s.words(228, 86, 42, 3, 8); s.btn(228, 116, 42, 15, "TALK", z=8); s.bottle(344, 106, 1.25)
@art
def tent(s):
    s.browser(20, 25, 150, 105); s.line((35, 120), (75, 60), (100, 95), (120, 70), (155, 120)); s.circle(140, 55, 8, HONEY); s.text(95, 160, "TENTS?", 15); s.browser(230, 25, 150, 105); s.rect(285, 62, 60, 22, HONEY); s.line((285, 84), (262, 84), (262, 72), (285, 66)); s.circle(280, 90, 7); s.circle(328, 90, 7); s.text(305, 118, "TRUCK COVERS", 11); s.text(305, 160, "AH! GOT IT", 15); s.arrow(182, 80, 218, 80)
@art
def slider(s):
    for i in range(4): s.man(150+i*62, 165, 1, "sad" if i else "happy", "down" if i else "hold", None if i else HONEY)
    s.line((108, 165), (108, 108)); s.circle(108, 100, 7, INK); s.text(72, 60, "SLIDE 1!", 14); s.text(275, 72, "2, 3 AND 4 WAIT", 13)
@art
def candle(s):
    for i, (t, f) in enumerate((("57%", HONEY), ("17%", "#f3dfb6"), ("7%", "#f9efda"))): s.rect(140, 20+i*56, 120, 52, f); s.text(200, 54+i*56, t, 16)
    s.text(75, 52, "SCREEN 1", 12); s.text(75, 108, "SCREEN 2", 12); s.text(75, 164, "SCREEN 3", 12); s.arrow(300, 30, 300, 175); s.text(345, 100, "TIME", 12); s.text(345, 122, "SPENT", 12)
@art
def paint(s):
    s.man(75, 180, 1.2, "happy", "hold"); s.line((94, 120), (128, 92), w=4); s.curve((128, 92), (142, 78), (138, 96), (126, 98), fill=HONEY)
    for i, t in enumerate(("QUIET", "QUIET", "LOUD")): s.rect(180+i*68, 95, 52, 58, HONEY if i == 2 else "#e8e2d6"); s.line((180+i*68, 104), (232+i*68, 104)); s.text(206+i*68, 178, t, 11.5)
@art
def apples(s):
    def ap(x, y, f): s.circle(x, y, 17, f); s.line((x, y-16), (x+4, y-27), w=2.6)
    for i in range(5): ap(40+i*36, 90, HONEY if i == 2 else "#dcd6c8")
    for i in range(4): ap(258+i*36, 90, HONEY)
    s.text(112, 140, "STANDS OUT", 14); s.text(312, 140, "DISAPPEARS", 14); s.text(200, 184, "SAME APPLE. DIFFERENT PILE.", 13)
@art
def pots(s):
    for i, t in enumerate(("PAGE", "BOX", "TEXT", "SOFT", "LINE", "ACTION")):
        f = ["#f5f3f1", "#fff", "#5a524a", "#a89f93", "#ddd6ca", HONEY][i]; x = 14+i*64; y = 62 if i == 5 else 80; h = 70 if i == 5 else 52; s.rect(x, y, 46, h, f); s.line((x-3, y), (x+49, y), w=4); s.text(x+24, 158, t, 10.5)
    s.text(334, 34, "ONLY", 12); s.text(334, 52, "BUTTONS", 12)
@art
def squint(s):
    s.rect(30, 50, 150, 54, HONEY); s.text(107, 86, "BUY NOW", 18, c="#fffdf8"); s.rect(220, 50, 150, 54, HONEY); s.text(297, 86, "BUY NOW", 18); s.text(105, 140, "1.6 TO 1", 15); s.text(295, 140, "11 TO 1", 15); s.cross(99, 160, 1.2); s.tick(285, 172, 1.2)
@art
def calm(s):
    s.browser(20, 25, 150, 110); s.browser(230, 25, 150, 110)
    for i in range(9): s.rect(28+(i % 3)*47, 46+(i//3)*29, 38, 20, [HONEY, "#cfc4b2", None][i % 3], 1.8)
    for i in range(3): s.star(45+i*48, 125, 6)
    s.bottle(305, 105, 1.3); s.words(270, 118, 70, 1); s.text(95, 170, "BUSY", 15); s.text(305, 170, "CALM", 15)
@art
def order(s):
    s.browser(120, 20, 160, 150); s.rect(140, 46, 120, 40, HONEY); s.words(140, 104, 120, 2, 9); s.btn(140, 134, 60, 20, "BUY"); 
    for y, t in ((66, "1"), (108, "2"), (145, "3")): s.circle(330, y, 14, HONEY if t == "1" else None); s.text(330, y+7, t, 14); s.arrow(312, y, 288 if t != "3" else 210, y)
    s.man(60, 175, 1.1, "happy")
@art
def blur(s):
    s.browser(20, 25, 150, 125); s.rect(35, 50, 60, 60, HONEY); s.words(106, 56, 52, 4); s.btn(106, 98, 52, 18, "BUY"); s.words(35, 124, 110, 2, 10); s.arrow(185, 88, 220, 88)
    s.rect(235, 25, 145, 125, "#f1ece2", 2); s.circle(290, 80, 30, HONEY, 0); s.o.append(f'<ellipse cx="348" cy="110" rx="24" ry="9" fill="{HONEY}" stroke="none"/>'); s.text(95, 182, "YOUR PAGE", 13); s.text(308, 182, "WHAT THEY SEE", 13)
@art
def fpattern(s):
    s.rect(50, 20, 110, 135, PAPER); s.words(60, 34, 90, 12, 10, "#ddd6ca"); s.fill((56, 28), (74, 28), (74, 148), (56, 148), op=.8); s.fill((56, 28), (152, 28), (152, 44), (56, 44), op=.8); s.fill((56, 72), (128, 72), (128, 88), (56, 88), op=.8); s.text(105, 182, "LOST", 14)
    s.rect(240, 20, 110, 135, PAPER)
    for y in (32, 74, 116): s.mark(250, y-4, 80, 12); s.line((252, y+3), (326, y+3), w=5); s.words(250, y+16, 88, 2, 9, "#ddd6ca")
    s.text(295, 182, "GUIDED", 14); s.curve((362, 36), (378, 56), (362, 76)); s.arrow(362, 78, 362, 118, bend=-.35)
@art
def ladder(s):
    x = 30
    for z in (18, 23, 28, 35, 44, 55): s.text(x+z*.35, 150, "A", z*1.05, w=z*.11+1); s.text(x+z*.35, 178, str(z), 11); x += z*.75+26
    s.line((24, 158), (380, 158)); s.text(200, 30, "X 1.25 EVERY STEP", 14)
@art
def arm(s):
    s.man(90, 175, 1.3, "sad"); s.line((90, 120), (190, 108)); s.phone(190, 80, 34, 60); s.words(196, 98, 22, 4, 6, INK, 1.2); s.text(110, 30, "TOO SMALL", 14); s.man(300, 175, 1.3, "happy"); s.line((300, 120), (326, 112)); s.phone(328, 78, 40, 70); s.words(335, 98, 26, 3, 12, INK, 3.4); s.text(310, 30, "EASY", 14)
@art
def dots(s):
    for i in range(12): s.circle(48+(i % 4)*30, 50+(i//4)*32, 6, None, 2)
    for g, (x, y) in enumerate(((235, 48), (325, 66), (262, 112))):
        for k in range(4): s.circle(x+(k % 2)*17, y+(k//2)*17, 6, HONEY if g == 1 else "#e3ddd0", 2)
    s.text(93, 168, "12 THINGS", 14); s.text(295, 168, "3 GROUPS", 14); s.arrow(165, 82, 205, 82)
@art
def expensive(s):
    s.line((40, 165), (40, 60), (170, 60), (170, 165), close=True); s.line((230, 165), (230, 60), (360, 60), (360, 165), close=True)
    for i in range(12): s.bottle(58+(i % 6)*19, 104+(i//6)*50, .6, [HONEY, "#cfc4b2", None][i % 3])
    s.bottle(295, 150, 1.6); s.text(105, 42, "SALE SALE SALE", 12); s.text(295, 42, "ONE THING", 13)
@art
def windows(s):
    s.btn(40, 40, 60, 24, "BUY"); s.rect(115, 38, 54, 28, "#cfc4b2", 4); s.text(142, 57, "BUY", 11); s.circle(70, 95, 15, HONEY, ry=13, r=32) if False else s.circle(72, 98, 32, None, 1.6, ry=13); s.text(72, 103, "BUY", 9); s.rect(115, 84, 54, 28, None, 1.6, dash="4 4"); s.text(142, 104, "BUY", 13)
    for i in range(4): s.btn(240+(i % 2)*72, 40+(i//2)*44, 58, 28, "BUY", z=11)
    s.text(105, 156, "4 STYLES", 14); s.text(306, 156, "1 STYLE", 14); s.cross(98, 172); s.tick(296, 186)
@art
def ring(s):
    s.rect(24, 50, 150, 95)
    for i in range(18): s.circle(44+(i % 6)*22, 72+(i//6)*26, 8, None, 1.8); s.o.append(f'<circle cx="{44+(i%6)*22}" cy="{63+(i//6)*26}" r="2.6" fill="{INK}" stroke="none"/>')
    s.rect(226, 50, 150, 95); s.circle(301, 104, 20, None, 3); s.line((292, 76), (301, 64), (310, 76), (301, 87), close=True); s.fill((292, 76), (301, 64), (310, 76), (301, 87)); s.text(99, 176, "ONE OF MANY", 13); s.text(301, 176, "THE ONE", 13)
@art
def tshirt(s):
    s.man(105, 150, 1.4, "happy", f=HONEY); s.star(105, 34, 9); s.text(105, 180, "FAMOUS + PLAIN = COOL", 10.5); s.man(300, 150, 1.4, "flat"); s.text(300, 48, "?", 18); s.text(300, 180, "UNKNOWN + PLAIN = WHO?", 10.5)
@art
def snail(s):
    s.line((25, 120), (375, 120), w=3)
    for i in range(6): s.line((40+i*62, 114), (40+i*62, 126)); s.text(40+i*62, 148, f"0.{i}", 11)
    s.tick(94, 100, 1.2); s.text(103, 72, "TICK", 11); s.rect(172, 70, 46, 34, HONEY); s.text(196, 60, "MENU", 11); s.circle(352, 92, 14, HONEY); s.circle(352, 92, 6); s.curve((336, 108), (322, 108), (318, 96)); s.line((334, 108), (372, 108)); s.text(346, 66, "TOO SLOW", 11); s.text(200, 180, "SECONDS", 12)
@art
def camera(s):
    s.rect(60, 70, 120, 78, HONEY); s.circle(120, 108, 26, PAPER); s.circle(120, 108, 14); s.rect(82, 54, 34, 16); s.arrow(195, 108, 235, 108); s.bottle(300, 150, 1.8)
    for x, y, t in ((262, 60, "HOW BIG?"), (345, 88, "HEAVY?"), (300, 182, "WHAT IS INSIDE?")): s.text(x, y, t, 11.5)
@art
def questions(s):
    for i, t in enumerate(("WHAT", "IN USE", "SIZE", "FEEL", "WHY", "BACK", "BOX")):
        x = 22+(i % 4)*92 + (46 if i > 3 else 0); y = 20+(i//4)*88; s.rect(x, y, 74, 56, HONEY if i == 2 else PAPER); s.text(x+37, y+74, t, 11)
        cx, cy = x+37, y+48
        if i == 0: s.bottle(cx, cy, 1)
        elif i == 1: s.bottle(cx+13, cy, .8); s.circle(cx-14, y+18, 7); s.line((cx-14, y+25), (cx-14, cy)); s.line((cx-14, y+32), (cx+4, y+36))
        elif i == 2: s.bottle(cx-12, cy, .8); s.line((cx+10, y+10), (cx+10, cy), w=3); [s.line((cx+10, y+12+k*9), (cx+17, y+12+k*9), w=1.6) for k in range(5)]
        elif i == 3: s.circle(cx, y+28, 20); [s.line((cx-14+k*7, y+16), (cx-10+k*7, y+40), w=1.6) for k in range(4)]
        elif i == 4: s.bottle(cx-14, cy, .9); s.arrow(cx+24, y+18, cx, y+26); s.words(cx+4, y+12, 24, 1)
        elif i == 5: s.bottle(cx, cy, 1, "#cfc4b2"); s.arrow(cx-22, y+22, cx+22, y+22, bend=.35)
        else: s.bottle(cx-18, cy, .6); s.rect(cx-6, y+30, 14, 17); s.circle(cx+22, y+40, 7)
@art
def size(s):
    s.bottle(100, 150, 2.2); s.text(100, 40, "HOW BIG?", 14); s.bottle(290, 140, 1.1); s.curve((250, 150), (262, 128), (280, 122)); s.curve((330, 150), (322, 126), (302, 120)); s.curve((250, 150), (258, 172), (322, 172), (330, 150)); s.line((258, 162), (252, 192)); s.line((322, 162), (328, 192)); s.text(290, 60, "AH. THIS BIG.", 14); s.arrow(165, 105, 220, 105)
@art
def video(s):
    s.rect(40, 35, 130, 90, HONEY); s.line((92, 60), (92, 100), (124, 80), close=True, w=3); s.text(105, 152, "ONE VIDEO", 13); s.arrow(185, 65, 235, 50); s.arrow(185, 95, 235, 120)
    s.rect(248, 28, 126, 46, PAPER); s.text(311, 50, "THE DRESS", 11); s.text(311, 68, "+14.5%", 13); s.rect(248, 98, 126, 46, HONEY); s.text(311, 120, "THE BAG", 11); s.text(311, 138, "+28.3%", 13); s.text(200, 184, "SHOW THEM TOGETHER", 14)
@art
def fivestars(s):
    s.line((40, 160), (370, 160)); s.line((40, 160), (40, 25)); s.curve((42, 158), (80, 100), (125, 66), (200, 52), (290, 46), (365, 43), w=4); s.circle(125, 66, 8, HONEY); s.line((125, 76), (125, 158), dash="5 6", w=1.8); s.text(125, 182, "5 REVIEWS", 12.5); s.text(330, 182, "500", 12.5); s.text(245, 104, "MOST OF THE TRUST", 12); s.text(245, 124, "COMES EARLY", 12)
@art
def button(s):
    s.btn(130, 80, 140, 50, "PRESS ME", z=16); s.man(65, 178, 1.3, "flat", "shrug"); s.text(66, 58, "AND THEN?", 13); s.arrow(285, 105, 330, 105); s.text(357, 114, "?", 28)
@art
def paintbtn(s):
    s.browser(120, 20, 160, 140); s.text(200, 62, "WEAK OFFER", 13); s.text(200, 86, "NO PRICE", 13); s.text(200, 110, "NO PROOF", 13); s.btn(165, 124, 70, 24, "BUY"); s.man(60, 180, 1.15, "happy", "hold"); s.line((78, 124), (110, 136), (160, 136), w=3); s.text(334, 88, "NOT THE", 12); s.text(334, 108, "BUTTON", 12); s.arrow(326, 118, 246, 136, bend=-.2)
@art
def date(s):
    s.man(55, 130, 1.1, "sad"); s.man(110, 130, 1.1, "happy", "up", HONEY); s.text(83, 160, "10 SECONDS IN", 11); s.text(83, 40, "MARRY ME?", 13); s.man(290, 130, 1.1, "happy"); s.man(335, 130, 1.1, "happy", f=HONEY); s.text(312, 40, "COFFEE?", 13); s.text(312, 160, "BETTER START", 11)
@art
def clicks(s):
    s.text(105, 30, "BUTTON A", 13); s.text(295, 30, "BUTTON B", 13); s.rect(70, 45, 26, 105, "#ddd6ca"); s.rect(112, 105, 26, 45, HONEY); s.rect(260, 85, 26, 65, "#ddd6ca"); s.rect(302, 60, 26, 90, HONEY); s.text(83, 172, "CLICKS", 10); s.text(128, 186, "ORDERS", 10); s.text(270, 172, "CLICKS", 10); s.text(318, 186, "ORDERS", 10); s.star(350, 58, 10)
@art
def thumb(s):
    for i, (z, t) in enumerate(((20, "24"), (36, "44"), (42, "48"))): x = 75+i*125; s.rect(x-z, 85-z, z*2, z*2, HONEY if i == 2 else None); s.circle(x, 88, 28, None, 2, ry=36); s.text(x, 166, t, 15)
    s.text(200, 192, "PIXELS", 11)
@art
def leak(s):
    s.line((60, 40), (340, 40)); s.line((60, 40), (175, 130), (175, 170)); s.line((340, 40), (225, 130), (225, 170))
    for i in range(12): s.circle(105+(i*47) % 190, 55+(i % 3)*18, 5, HONEY if i % 3 == 0 else None, 1.8)
    for x, y, u in ((105, 78, -1), (292, 78, 1), (152, 116, -1)): s.arrow(x, y, x+u*46, y+26)
    s.circle(200, 184, 6, HONEY); s.text(55, 140, "FEES", 12); s.text(345, 134, "ACCOUNT", 12); s.text(85, 172, "FORMS", 12)
@art
def calendar(s):
    s.rect(35, 40, 140, 80); s.text(105, 76, "3 TO 5", 15); s.text(105, 102, "DAYS", 15); s.text(105, 152, "HMM. MATH.", 13); s.rect(230, 45, 130, 80, HONEY); s.line((230, 66), (360, 66)); s.line((258, 38), (258, 52), w=4); s.line((332, 38), (332, 52), w=4); s.text(295, 104, "TUESDAY", 16); s.text(295, 152, "GREAT.", 13)
@art
def hurdles(s):
    s.line((20, 150), (385, 150))
    for i in range(8): x = 88+i*37; f = i in (2, 4, 6); s.line((x, 150), (x, 112), dash="4 5" if f else ""); s.line((x-10, 112), (x+10, 112), w=5, c=HONEY if f else INK)
    s.man(42, 148, 1, "flat"); s.text(200, 44, "EVERY BOX IS A JUMP", 14); s.text(236, 180, "TAKE SOME AWAY", 13); s.arrow(162, 100, 162, 72); s.arrow(236, 100, 236, 72); s.arrow(310, 100, 310, 72)
@art
def guest(s):
    s.rect(50, 45, 90, 120); s.text(95, 82, "MAKE AN", 11); s.text(95, 102, "ACCOUNT", 11); s.circle(95, 128, 8); s.rect(86, 128, 18, 14, INK); s.line((250, 165), (250, 45), (340, 45), (340, 165)); s.fill((250, 45), (290, 58), (290, 165), (250, 165)); s.line((250, 45), (290, 58), (290, 165)); s.text(296, 32, "GUESTS", 14); s.man(195, 170, 1.15, "happy", "point"); s.line((20, 166), (380, 166))
@art
def truck(s):
    s.rect(60, 60, 120, 66, HONEY); s.text(120, 102, "FREE", 20); s.line((180, 80), (214, 80), (230, 104), (230, 126), (180, 126)); s.circle(95, 132, 13, PAPER); s.circle(200, 132, 13, PAPER); s.rect(268, 84, 104, 18); s.fill((270, 86), (340, 86), (340, 100), (270, 100)); s.text(320, 70, "$12 TO GO", 12.5); s.text(320, 126, "ALMOST", 11); s.line((20, 148), (380, 148))
@art
def fees(s):
    s.rect(45, 30, 110, 130); s.text(100, 62, "$100", 17); s.line((58, 76), (142, 76)); s.text(100, 104, "+ $25 FEE", 12); s.text(100, 140, "SURPRISE!", 12); s.rect(245, 30, 110, 130, HONEY); s.text(300, 84, "$125", 22); s.text(300, 116, "ALL IN", 13); s.text(100, 186, "ONE SALE", 13); s.text(300, 186, "A CUSTOMER", 13)
@art
def path(s):
    s.rect(24, 70, 80, 60, HONEY); s.text(64, 106, "AD", 18); s.browser(150, 62, 100, 76); s.text(200, 112, "PAGE", 15); s.rect(296, 70, 80, 60); s.line((296, 70), (336, 104), (376, 70)); s.text(336, 156, "EMAIL", 13); s.arrow(110, 100, 144, 100); s.arrow(256, 100, 290, 100); s.text(200, 36, "SAME PROMISE ALL THE WAY", 14); s.line((40, 170), (360, 170), dash="8 8")
@art
def bridge(s):
    s.line((20, 130), (120, 130), (120, 175)); s.line((280, 175), (280, 130), (380, 130)); s.text(70, 160, "AD", 14); s.text(330, 160, "PAGE", 14); s.curve((120, 130), (200, 112), (280, 130), w=3.4)
    for x in range(135, 280, 18): s.line((x, 121), (x, 131), w=2)
    s.man(180, 116, 1, "happy", "point"); s.text(200, 36, "SAME WORDS ARE THE BRIDGE", 14)
    s.fill((120, 131), (280, 131), (280, 138), (120, 138))
@art
def fork(s):
    s.line((180, 190), (180, 130), (80, 70)); s.line((222, 190), (222, 130), (322, 70)); s.line((112, 58), (201, 108), (290, 58)); s.text(80, 40, "STORY PAGE", 13); s.text(322, 40, "PRODUCT PAGE", 13); s.text(60, 110, "STRANGERS", 11.5); s.text(342, 110, "FRIENDS", 11.5); s.circle(201, 150, 9, HONEY)
@art
def clock(s):
    for x, t, r, u in ((105, "1 HOUR", "FEWER SALES", 0), (295, "1 DAY", "MORE SALES", 1)):
        s.circle(x, 80, 42, HONEY if u else None); s.line((x, 80), (x, 52), w=3.4); s.line((x, 80), (x+(20 if not u else 0.1), 80+(0 if not u else -18)), w=3.4); s.text(x, 150, t, 15); s.text(x, 176, r, 12)
    s.cross(160, 40, 1.2); s.tick(346, 52, 1.2)
@art
def bundle(s):
    s.bottle(60, 120, 1.1); s.bottle(100, 120, 1.1, "#ddd6ca"); s.bottle(140, 120, 1.1, None); s.text(100, 150, "ONE BY ONE", 13); s.text(200, 100, "+", 24); s.rect(250, 70, 110, 52); s.bottle(278, 112, .9); s.bottle(305, 112, .9, "#ddd6ca"); s.bottle(332, 112, .9, None); s.line((250, 90), (360, 90), w=5, c=HONEY); s.text(305, 150, "TOGETHER", 13); s.text(200, 186, "OFFER BOTH", 15)
@art
def timer(s):
    for x, t, l in ((105, "00:00", "THEN..."), (295, "23:59", "AGAIN?")): s.rect(x-60, 55, 120, 50, HONEY if x > 200 else PAPER); s.text(x, 90, t, 22); s.text(x, 134, l, 14)
    s.arrow(175, 80, 225, 80); s.text(200, 176, "NOBODY BELIEVES IT TWICE", 13)
@art
def runner(s):
    s.circle(250, 50, 12, HONEY); s.line((246, 62), (228, 104)); s.line((228, 104), (258, 124), (246, 154)); s.line((228, 104), (204, 130), (176, 124)); s.line((242, 74), (268, 88), (286, 74)); s.line((242, 74), (214, 78), (204, 96)); [s.line((90+i*8, 60+i*26), (165-i*8, 60+i*26), w=2, c=SOFT) for i in range(4)]; s.line((40, 160), (370, 160)); s.text(335, 62, "GO!", 18)
@art
def shop3(s):
    s.line((40, 135), (40, 55), (110, 55), (110, 135)); s.fill((42, 56), (78, 68), (78, 134), (42, 134)); s.line((40, 55), (80, 68), (80, 135)); s.man(200, 135, 1.05, "happy", "up", HONEY); s.text(200, 36, "HELLO!", 12); s.rect(290, 55, 80, 80); s.line((290, 95), (370, 95)); s.bottle(310, 94, .75); s.bottle(345, 94, .75); s.bottle(327, 134, .75)
    for x, t, u in ((75, "OPENS", "2.5 SEC"), (200, "ANSWERS", "0.2 SEC"), (330, "STAYS STILL", "0.1")): s.text(x, 162, t, 11.5); s.text(x, 184, u, 12.5)
@art
def star(s):
    s.line((150, 150), (150, 40), (360, 40), (360, 150)); s.line((130, 150), (380, 150), w=3.4); [s.man(200+i*50, 148, .9, "flat") for i in range(3)]; s.man(70, 178, 1.2, "sad", "shrug", HONEY); s.star(70, 78, 11); s.text(72, 50, "THE HERO", 12); s.text(255, 28, "THE EXTRAS", 12)
@art
def piano(s):
    s.line((60, 60), (190, 60), (190, 96), (60, 96), close=True, w=3); s.fill((62, 82), (190, 82), (190, 96), (62, 96)); [s.line((60+i*13, 82), (60+i*13, 96), w=1.6) for i in range(1, 10)]; s.line((70, 96), (70, 135)); s.line((180, 96), (180, 135)); s.text(125, 44, "4,000 PX", 14); s.arrow(210, 90, 260, 90); s.rect(285, 82, 64, 32, HONEY); s.line((280, 82), (354, 82), w=4); s.text(317, 62, "400 PX", 14); s.text(200, 176, "IT WILL NOT FIT BETTER", 13)
@art
def backpack(s):
    s.man(290, 175, 1.5, "sad", "shrug"); 
    for i, t in enumerate(("CHAT", "POPUP", "REVIEWS", "DELETED LAST YEAR")): s.rect(80, 128-i*32, 185, 28, HONEY if i == 3 else PAPER); s.text(172, 148-i*32, t, 11.5)
@art
def gate(s):
    s.line((130, 165), (130, 50), (270, 50), (270, 165)); [s.line((130+i*20, 52), (130+i*20, 165)) for i in range(1, 7)]; s.line((130, 105), (270, 105)); s.circle(200, 112, 12, HONEY); s.text(200, 36, "GOOGLE", 16); s.man(60, 172, 1.15, "sad", "shrug"); s.text(60, 84, "MY PAGE", 11.5); s.line((20, 168), (380, 168))
@art
def gates(s):
    for i, t in enumerate(("CRAWLED", "INDEXED", "SHOWN")): x = 60+i*120; s.line((x, 140), (x, 60), (x+50, 60), (x+50, 140)); s.text(x+25, 166, t, 12); s.text(x+25, 46, str(i+1), 15); s.arrow(x-32, 105, x-6, 105) if i else s.arrow(22, 105, 52, 105)
    s.fill((302, 62), (350, 62), (350, 140), (302, 140)); s.star(325, 102, 13, PAPER)
@art
def twodoors(s):
    s.browser(40, 40, 110, 80); s.text(95, 90, "?", 26); s.text(95, 148, "DISCOVERED", 12.5); s.text(95, 172, "NOT VISITED YET", 11); s.browser(250, 40, 110, 80); s.words(262, 66, 84, 4, 10); s.cross(330, 88, 1.7); s.text(305, 148, "CRAWLED", 12.5); s.text(305, 172, "VISITED. SAID NO.", 11); s.fill((262, 104), (320, 104), (320, 112), (262, 112))
@art
def bell(s):
    s.man(90, 172, 1.3, "flat", "point"); s.circle(150, 118, 13, HONEY); s.circle(150, 118, 5, INK); s.text(152, 82, "DING DING", 12); [s.man(230+i*42, 172, .95) for i in range(4)]; s.text(294, 80, "THE LINE", 13); s.line((20, 176), (385, 176))
@art
def searchbox(s):
    s.rect(40, 55, 150, 36); s.text(100, 80, "SEARCH", 13); s.circle(168, 71, 8); s.line((174, 78), (181, 86)); s.text(115, 122, "GOOGLE CANNOT TYPE", 11); s.cross(108, 138, 1.3); s.rect(240, 45, 60, 26, HONEY); s.text(270, 64, "LINK", 12); s.arrow(306, 58, 336, 58); s.rect(342, 40, 36, 36); s.bottle(360, 72, .75); s.text(310, 122, "GOOGLE CAN FOLLOW", 11); s.tick(300, 152, 1.3)
@art
def onoff(s):
    s.browser(130, 50, 140, 96); s.words(146, 80, 100, 3, 11); s.btn(146, 116, 50, 18); s.text(200, 36, "ON PAGE: CLEAR", 13)
    for x, y in ((50, 70), (50, 130), (350, 70), (350, 130)): s.circle(x, y, 16, HONEY); s.arrow(x+(20 if x < 200 else -20), y, 124 if x < 200 else 276, y+(6 if y < 100 else -6))
    s.text(200, 180, "OFF PAGE: TRUSTED", 13)
@art
def net(s):
    s.text(100, 32, "LINEN DRESSES", 13); s.text(305, 32, "THE EXACT NAME", 13); s.curve((40, 60), (60, 130), (100, 145), (140, 130), (160, 60)); s.line((40, 60), (160, 60)); [s.line((40+i*24, 60), (62+i*17, 128+(i % 3)*4), w=1.6) for i in range(6)]; [s.line((160-i*24, 60), (138-i*17, 128), w=1.6) for i in range(6)]; s.line((290, 50), (290, 110)); s.curve((290, 110), (292, 134), (310, 130), (312, 112)); s.circle(330, 100, 12, HONEY); s.text(100, 178, "COLLECTION", 13); s.text(305, 178, "PRODUCT", 13)
@art
def title(s):
    s.rect(30, 40, 340, 34, PAPER); s.fill((32, 42), (262, 42), (262, 72), (32, 72)); s.line((262, 34), (262, 82), w=3.4); s.text(146, 64, "LINEN DRESSES FOR SUMMER", 11.5); s.text(314, 64, "BUY NOW", 10, c=SOFT); s.text(146, 104, "ABOUT 55 LETTERS", 13); s.text(322, 104, "CUT", 13); s.text(200, 150, "TITLE = MAIN HEADING", 15); s.tick(190, 182, 1.3)
@art
def twenty(s):
    [s.rect(30+(i % 8)*17, 45+(i//8)*21, 12, 15, None, 1.5) for i in range(40)]; s.text(95, 176, "2,000 COPIES", 13); s.arrow(185, 95, 225, 95); s.rect(250, 40, 100, 105, HONEY); s.words(264, 60, 70, 3, 11, INK); s.text(300, 112, "NOT FOR", 11); s.text(300, 130, "YOU IF...", 11); s.text(300, 176, "20 GREAT PAGES", 13)
@art
def gift(s):
    s.rect(40, 80, 60, 50, HONEY); s.line((70, 80), (70, 130)); s.curve((70, 80), (52, 62), (50, 78), (70, 80)); s.curve((70, 80), (88, 62), (90, 78), (70, 80)); s.text(130, 114, "=", 18); s.circle(172, 104, 14, None, 3.4, ry=9); s.circle(194, 104, 14, None, 3.4, ry=9); s.text(120, 160, "MARK IT SPONSORED", 11.5); s.man(270, 150, 1.05, "happy", "point"); s.man(345, 150, 1.05, "happy", "left"); s.text(308, 176, "REAL PARTNERS", 12); s.text(308, 60, "OUR STORES", 11)
@art
def soldout(s):
    s.rect(140, 20, 120, 36, HONEY); s.text(200, 44, "SOLD OUT", 14)
    for x, t, u in ((70, "COMING BACK", "KEEP IT"), (200, "NEW VERSION", "REDIRECT"), (330, "GONE", "LET IT END")): s.arrow(200+(x-200)*.35, 62, x, 98); s.text(x, 122, t, 11); s.rect(x-54, 134, 108, 34); s.text(x, 156, u, 12)
@art
def robot(s):
    s.rect(230, 60, 80, 60, HONEY); s.circle(253, 86, 7, PAPER); s.circle(287, 86, 7, PAPER); s.line((256, 106), (284, 106), w=3); s.line((270, 60), (270, 42)); s.circle(270, 38, 4, INK); s.rect(244, 124, 52, 40); s.man(90, 166, 1.2, "happy", "point"); s.text(118, 56, "WHAT SHOULD I BUY?", 12); s.text(350, 98, "THIS!", 13)
@art
def ticket(s):
    s.rect(110, 60, 180, 80, HONEY); s.line((235, 60), (235, 140), dash="5 6"); s.text(172, 96, "INDEXED", 16); s.text(172, 122, "PAGE", 14); s.text(262, 108, "OK", 15); s.text(200, 36, "ADMIT ONE", 14); s.text(200, 174, "NO TICKET, NO AI ANSWER", 13)
@art
def answer(s):
    for i, (w, t) in enumerate(((120, "ANSWER"), (190, "PROOF"), (260, "NOT FOR"), (330, "DETAILS"))): s.rect(200-w/2, 22+i*40, w, 34, HONEY if i == 0 else PAPER); s.text(200, 46+i*40, t, 13)
@art
def doorman(s):
    s.line((200, 165), (200, 50), (270, 50), (270, 165)); s.text(235, 38, "WELCOME", 13); s.man(170, 165, 1.3, "flat", "left"); s.text(155, 60, "NO ROBOTS", 11.5); s.rect(60, 92, 44, 34, HONEY); s.circle(73, 107, 4); s.circle(91, 107, 4); s.rect(68, 130, 28, 30); s.text(330, 100, "YOUR", 12); s.text(330, 120, "STORE", 12); s.line((20, 166), (380, 166))
@art
def bin(s):
    s.line((160, 90), (172, 170), (238, 170), (250, 90)); s.line((150, 90), (260, 90), w=3.4); [s.line((183+i*18, 102), (186+i*14, 160), w=1.8) for i in range(3)]
    for x, y, t in ((75, 40, "LLMS.TXT"), (205, 34, "FAQ SCHEMA"), (330, 48, "MAGIC AI TAGS")): s.text(x, y, t, 12)
    s.arrow(100, 52, 172, 80); s.arrow(205, 44, 205, 80); s.arrow(300, 58, 238, 82)
@art
def bridge2(s):
    s.browser(20, 60, 100, 76); s.words(32, 88, 74, 4, 10); s.text(70, 160, "OLD", 14); s.browser(280, 60, 100, 76, HONEY); s.text(330, 108, "NEW", 15); s.curve((124, 120), (200, 96), (276, 120), w=3.4); [s.line((140+i*20, 112-(3-abs(3-i))*3), (140+i*20, 122), w=1.8) for i in range(7)]; s.man(200, 104, .8, "happy", "point"); s.text(330, 160, "SAME VISITORS", 12)
@art
def treasure(s):
    s.rect(140, 90, 120, 62, HONEY); s.curve((140, 90), (150, 62), (200, 54), (250, 62), (260, 90)); s.rect(190, 84, 20, 20, PAPER); s.text(200, 180, "YOUR 50 BEST PAGES", 14); s.man(70, 160, 1.15, "happy", "point"); s.text(330, 90, "SAVE", 13); s.text(330, 112, "FIRST", 13)
@art
def address(s):
    for x, t, f in ((90, "OLD HOUSE", None), (310, "NEW HOUSE", HONEY)): s.rect(x-42, 80, 84, 60, f); s.line((x-52, 82), (x, 40), (x+52, 82)); s.rect(x-10, 106, 20, 34, PAPER); s.text(x, 98, "NO. 7", 10); s.text(x, 168, t, 12.5)
    s.text(200, 110, "=", 24)
@art
def scissors(s):
    s.phone(150, 20, 80, 150); s.words(162, 48, 56, 5, 10); s.line((140, 104), (330, 104), dash="7 7"); s.words(162, 122, 56, 4, 10, "#e3ddd0"); s.circle(330, 86, 9, HONEY); s.circle(330, 122, 9, HONEY); s.line((322, 90), (262, 114)); s.line((322, 118), (262, 94)); s.text(75, 72, "GOOGLE", 12); s.text(75, 90, "SEES THIS", 12); s.text(75, 132, "THIS IS", 12); s.text(75, 150, "GONE", 12)
@art
def small(s):
    s.man(70, 170, 1.1, "happy", "hold", HONEY); s.circle(110, 104, 14); s.line((102, 116), (92, 126), w=4); s.text(85, 60, "LOOK CLOSER", 12); [s.man(200+(i % 6)*32, 110+(i//6)*62, .7) for i in range(12)]; s.text(280, 46, "BIG STORES COUNT", 12)
@art
def crowd(s):
    s.rect(40, 40, 130, 100, PAPER); s.rect(230, 40, 130, 100, HONEY); s.text(105, 30, "VERSION A", 12); s.text(295, 30, "VERSION B", 12); s.text(105, 100, "78,400", 19); s.text(295, 100, "78,400", 19); s.text(105, 124, "VISITORS", 11); s.text(295, 124, "VISITORS", 11); s.text(200, 180, "TO PROVE A 10% LIFT", 14)
@art
def coin(s):
    s.line((40, 160), (375, 160)); s.line((40, 160), (40, 30)); s.line((40, 120), (375, 120), dash="6 7", w=1.8, c=SOFT); s.curve((45, 110), (70, 45), (95, 90), (120, 60), (155, 100), (200, 105), (250, 116), (310, 118), (372, 119), w=3.4); s.circle(70, 45, 7, HONEY); s.text(130, 36, "WE WON!", 13); s.text(320, 100, "OH.", 13); s.text(205, 184, "TIME", 12)
@art
def fwa(s):
    for x, t in ((75, "FIX"), (200, "WATCH"), (325, "ASK")): s.circle(x, 85, 44, HONEY if x == 200 else None); s.text(x, 160, t, 16)
    s.line((55, 105), (85, 75), w=7); s.curve((82, 62), (98, 62), (100, 80), (88, 82), (78, 72), w=3); s.circle(200, 85, 26, PAPER, ry=15); s.circle(200, 85, 8, INK); s.text(325, 98, "?", 30); s.arrow(125, 85, 148, 85); s.arrow(250, 85, 273, 85)
@art
def signature(s): s.man(200, 170, 1.6, "happy", "up", HONEY); s.text(200, 40, "NOW GO BUILD", 16)
def build(out):
    import os; os.makedirs(out, exist_ok=True); said = {}
    for i, (k, f) in enumerate(A.items()): s = S(i+11); f(s); open(f"{out}/{k}.svg", "w").write(s.svg()); said[k] = s.t
    return said
if __name__ == "__main__": print(len(build("public/assets/book")))
