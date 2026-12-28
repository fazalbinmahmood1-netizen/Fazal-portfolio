"""The drawings in the book. One idea per drawing, black marker line, honey plus a few soft colors that carry meaning."""
from sketch import *
import math
A = {}
def art(f): A[f.__name__.strip("_")] = f; return f
def S(seed, h=200): return Sketch(400, h, seed)
@art
def money(s):
    s.browser(30, 45, 130, 105); s.star(95, 90, 16); s.words(55, 122, 80, 2); s.arrow(175, 98, 225, 98)
    s.curve((255, 70), (245, 110), (262, 150), (320, 155), (345, 120), (335, 70)); s.line((255, 70), (335, 70)); s.text(296, 120, "$", 24); 
    for x, y in ((282, 172), (300, 184), (318, 174)): s.circle(x, y, 6, GREEN, 2)
    s.text(95, 30, "PRETTY", 13); s.text(296, 52, "LEAKING", 13, c=RED2)
@art
def dials(s):
    for x, t, a in ((70, "VISITORS", -.6), (200, "BUYERS", .2), (330, "ORDER VALUE", .8)):
        s.circle(x, 80, 40, {70: BLUE, 200: HONEY, 330: GREEN}[x]); s.line((x, 80), (x+28*math.sin(a), 80-28*math.cos(a)), w=4); s.circle(x, 80, 3, INK)
        for k in range(-2, 3): s.line((x+44*math.sin(k*.6), 80-44*math.cos(k*.6)), (x+51*math.sin(k*.6), 80-51*math.cos(k*.6)))
        s.text(x, 148, t, 12)
    s.text(135, 86, "X", 15); s.text(265, 86, "X", 15); s.text(200, 186, "= SALES", 18)
@art
def order80(s):
    x = 25
    for w, t, l, f in ((95, "$24", "PRODUCT", PINK), (45, "$10", "SHIP", BLUE), (32, "$6", "FEES", LILAC), (170, "$40", "YOU KEEP", GREEN)):
        s.rect(x, 80, w, 50, f); s.text(x+w/2, 112, t, 13 if w > 40 else 10); s.text(x+w/2, 154, l, 11 if w > 40 else 9); x += w + 2
    s.text(200, 40, "ONE $80 ORDER", 17); s.line((25, 62), (25, 54), (368, 54), (368, 62))
@art
def click(s):
    for i in range(20): s.circle(40+(i % 10)*17, 55+(i//10)*22, 5.5, GREEN if i in (4, 13) else None, 1.8)
    s.text(116, 120, "2 IN 100 BUY", 13); s.arrow(222, 65, 262, 65); s.rect(280, 36, 90, 56, HONEY); s.text(325, 72, "80C", 20); s.text(325, 120, "PER CLICK", 13); s.text(200, 172, "2% X $40 = $0.80", 16)
@art
def discount(s):
    s.text(105, 28, "FULL PRICE", 13); s.text(295, 28, "20% OFF", 13)
    s.rect(75, 45, 60, 110, GREEN); s.text(105, 108, "$40", 16); s.rect(265, 89, 60, 66, HONEY); s.text(295, 130, "$24", 16); s.rect(265, 45, 60, 44, RED, 1.8, dash="6 6"); s.text(295, 73, "GONE", 9.5); s.arrow(155, 90, 245, 90); s.text(200, 186, "67% MORE ORDERS NEEDED", 14)
@art
def hero(s):
    s.browser(115, 25, 170, 120); s.text(200, 72, "YOU ARE IN", 12); s.text(200, 93, "THE RIGHT PLACE", 12); s.btn(170, 108, 60, 20, "YES"); s.man(60, 180, 1.15, "happy", "point"); s.man(340, 180, 1.15, "happy", "up", GREEN)
@art
def heroes(s):
    for i, t in enumerate(("PRODUCT", "CATALOG", "SERVICE", "LUXURY")):
        x = 16+i*95; s.phone(x+10, 22, 66, 124); s.text(x+43, 172, t, 11.5)
    s.bottle(59, 92, 1); s.btn(38, 112, 42, 15, "BUY", z=8)
    for a in range(2):
        for b in range(3): s.rect(130+a*26, 54+b*26, 20, 18, [BLUE, PINK, GREEN, LILAC, HONEY, None][a*3+b], 1.8)
    s.line((130, 43), (176, 43), w=4, c=SOFT); s.circle(249, 62, 12, BLUE); s.words(228, 86, 42, 3, 8); s.btn(228, 116, 42, 15, "TALK", z=8); s.bottle(344, 106, 1.25)
@art
def tent(s):
    s.browser(20, 25, 150, 105); s.line((35, 120), (75, 60), (100, 95), (120, 70), (155, 120)); s.circle(140, 55, 8, HONEY); s.text(95, 160, "TENTS?", 15, c=RED2); s.browser(230, 25, 150, 105); s.rect(285, 62, 60, 22, BLUE); s.line((285, 84), (262, 84), (262, 72), (285, 66)); s.circle(280, 90, 7); s.circle(328, 90, 7); s.text(305, 118, "TRUCK COVERS", 11); s.text(305, 160, "AH! GOT IT", 15, c=GREEN2); s.arrow(182, 80, 218, 80)
@art
def candle(s):
    for i, (t, f) in enumerate((("57%", BLUE), ("17%", "#cfe2f8"), ("7%", "#ebf3fc"))): s.rect(140, 20+i*56, 120, 52, f); s.text(200, 54+i*56, t, 16)
    s.text(75, 52, "SCREEN 1", 12); s.text(75, 108, "SCREEN 2", 12); s.text(75, 164, "SCREEN 3", 12); s.arrow(300, 30, 300, 175); s.text(345, 100, "TIME", 12); s.text(345, 122, "SPENT", 12)
@art
def apples(s):
    def ap(x, y, f): s.circle(x, y, 17, f); s.line((x, y-16), (x+4, y-27), w=2.6)
    for i in range(5): ap(40+i*36, 90, RED if i == 2 else "#dcd6c8")
    for i in range(4): ap(258+i*36, 90, RED)
    s.text(112, 140, "STANDS OUT", 14); s.text(312, 140, "DISAPPEARS", 14); s.text(200, 184, "SAME APPLE. DIFFERENT PILE.", 13)
@art
def pots(s):
    for i, t in enumerate(("PAGE", "BOX", "TEXT", "SOFT", "LINE", "ACTION")):
        f = ["#f5f3f1", "#fff", "#5a524a", "#a89f93", "#ddd6ca", HONEY][i]; x = 14+i*64; y = 62 if i == 5 else 80; h = 70 if i == 5 else 52; s.rect(x, y, 46, h, f); s.line((x-3, y), (x+49, y), w=4); s.text(x+24, 158, t, 10.5)
    s.text(334, 34, "ONLY", 12); s.text(334, 52, "BUTTONS", 12)
@art
def blur(s):
    s.browser(20, 25, 150, 125); s.rect(35, 50, 60, 60, BLUE); s.words(106, 56, 52, 4); s.btn(106, 98, 52, 18, "BUY"); s.words(35, 124, 110, 2, 10); s.arrow(185, 88, 220, 88)
    s.rect(235, 25, 145, 125, "#f1ece2", 2); s.circle(290, 80, 30, BLUE, 0); s.o.append(f'<ellipse cx="348" cy="110" rx="24" ry="9" fill="{HONEY}" stroke="none"/>'); s.text(95, 182, "YOUR PAGE", 13); s.text(308, 182, "WHAT THEY SEE", 13)
@art
def ladder(s):
    x = 30
    for z in (18, 23, 28, 35, 44, 55): s.text(x+z*.35, 150, "A", z*1.05, w=z*.11+1); s.text(x+z*.35, 178, str(z), 11); x += z*.75+26
    s.line((24, 158), (380, 158)); s.text(200, 30, "X 1.25 EVERY STEP", 14)
@art
def expensive(s):
    s.line((40, 165), (40, 60), (170, 60), (170, 165), close=True); s.line((230, 165), (230, 60), (360, 60), (360, 165), close=True)
    for i in range(12): s.bottle(58+(i % 6)*19, 104+(i//6)*50, .6, [RED, BLUE, HONEY, PINK, LILAC, GREEN][(i*5) % 6])
    s.bottle(295, 150, 1.6); s.text(105, 42, "SALE SALE SALE", 12); s.text(295, 42, "ONE THING", 13)
@art
def windows(s):
    s.btn(40, 40, 60, 24, "BUY"); s.rect(115, 38, 54, 28, BLUE, 4); s.text(142, 57, "BUY", 11); s.circle(72, 98, 32, PINK, 1.6, ry=13); s.text(72, 103, "BUY", 9); s.rect(115, 84, 54, 28, None, 1.6, dash="4 4"); s.text(142, 104, "BUY", 13)
    for i in range(4): s.btn(240+(i % 2)*72, 40+(i//2)*44, 58, 28, "BUY", z=11)
    s.text(105, 156, "4 STYLES", 14); s.text(306, 156, "1 STYLE", 14); s.cross(98, 172); s.tick(296, 186)
@art
def camera(s):
    s.rect(60, 70, 120, 78, BLUE); s.circle(120, 108, 26, PAPER); s.circle(120, 108, 14); s.rect(82, 54, 34, 16); s.arrow(195, 108, 235, 108); s.bottle(300, 150, 1.8)
    for x, y, t in ((262, 60, "HOW BIG?"), (345, 88, "HEAVY?"), (300, 182, "WHAT IS INSIDE?")): s.text(x, y, t, 11.5)
@art
def questions(s):
    for i, t in enumerate(("WHAT", "IN USE", "SIZE", "FEEL", "WHY", "BACK", "BOX")):
        x = 22+(i % 4)*92 + (46 if i > 3 else 0); y = 20+(i//4)*88; s.rect(x, y, 74, 56, [PAPER, BLUE, PAPER, PINK, GREEN, LILAC, PAPER][i]); s.text(x+37, y+74, t, 11)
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
    s.rect(40, 35, 130, 90, BLUE); s.line((92, 60), (92, 100), (124, 80), close=True, w=3); s.text(105, 152, "ONE VIDEO", 13); s.arrow(185, 65, 235, 50); s.arrow(185, 95, 235, 120)
    s.rect(248, 28, 126, 46, PAPER); s.text(311, 50, "THE DRESS", 11); s.text(311, 68, "+14.5%", 13); s.rect(248, 98, 126, 46, GREEN); s.text(311, 120, "THE BAG", 11); s.text(311, 138, "+28.3%", 13); s.text(200, 184, "SHOW THEM TOGETHER", 14)
@art
def fivestars(s):
    s.line((40, 160), (370, 160)); s.line((40, 160), (40, 25)); s.curve((42, 158), (80, 100), (125, 66), (200, 52), (290, 46), (365, 43), w=4, c=BLUE2); s.circle(125, 66, 8, HONEY); s.line((125, 76), (125, 158), dash="5 6", w=1.8); s.text(125, 182, "5 REVIEWS", 12.5); s.text(330, 182, "500", 12.5); s.text(245, 104, "MOST OF THE TRUST", 12); s.text(245, 124, "COMES EARLY", 12)
@art
def paintbtn(s):
    s.browser(120, 20, 160, 140); s.text(200, 62, "WEAK OFFER", 13, c=RED2); s.text(200, 86, "NO PRICE", 13, c=RED2); s.text(200, 110, "NO PROOF", 13, c=RED2); s.btn(165, 124, 70, 24, "BUY"); s.man(60, 180, 1.15, "happy", "hold", BLUE); s.line((78, 124), (110, 136), (160, 136), w=3); s.text(334, 88, "NOT THE", 12); s.text(334, 108, "BUTTON", 12); s.arrow(326, 118, 246, 136, bend=-.2)
@art
def leak(s):
    s.line((60, 40), (340, 40)); s.line((60, 40), (175, 130), (175, 170)); s.line((340, 40), (225, 130), (225, 170))
    for i in range(12): s.circle(105+(i*47) % 190, 55+(i % 3)*18, 5, BLUE if i % 3 == 0 else None, 1.8)
    for x, y, u in ((105, 78, -1), (292, 78, 1), (152, 116, -1)): s.arrow(x, y, x+u*46, y+26, c=RED2)
    s.circle(200, 184, 6, GREEN); s.text(55, 140, "FEES", 12); s.text(345, 134, "ACCOUNT", 12); s.text(85, 172, "FORMS", 12)
@art
def hurdles(s):
    s.line((20, 150), (385, 150))
    for i in range(8): x = 88+i*37; f = i in (2, 4, 6); s.line((x, 150), (x, 112), dash="4 5" if f else ""); s.line((x-10, 112), (x+10, 112), w=5, c=RED2 if f else INK)
    s.man(42, 148, 1, "flat", "down", BLUE); s.text(200, 44, "EVERY BOX IS A JUMP", 14); s.text(236, 180, "TAKE SOME AWAY", 13); s.arrow(162, 100, 162, 72); s.arrow(236, 100, 236, 72); s.arrow(310, 100, 310, 72)
@art
def truck(s):
    s.rect(60, 60, 120, 66, GREEN); s.text(120, 102, "FREE", 20); s.line((180, 80), (214, 80), (230, 104), (230, 126), (180, 126)); s.circle(95, 132, 13, PAPER); s.circle(200, 132, 13, PAPER); s.rect(268, 84, 104, 18); s.fill((270, 86), (340, 86), (340, 100), (270, 100)); s.text(320, 70, "$12 TO GO", 12.5); s.text(320, 126, "ALMOST", 11); s.line((20, 148), (380, 148))
@art
def fees(s):
    s.rect(45, 30, 110, 130); s.text(100, 62, "$100", 17); s.line((58, 76), (142, 76)); s.text(100, 104, "+ $25 FEE", 12, c=RED2); s.text(100, 140, "SURPRISE!", 12, c=RED2); s.rect(245, 30, 110, 130, GREEN); s.text(300, 84, "$125", 22); s.text(300, 116, "ALL IN", 13); s.text(100, 186, "ONE SALE", 13); s.text(300, 186, "A CUSTOMER", 13)
@art
def path(s):
    s.rect(24, 70, 80, 60, HONEY); s.text(64, 106, "AD", 18); s.browser(150, 62, 100, 76, BLUE); s.text(200, 112, "PAGE", 15); s.rect(296, 70, 80, 60, PINK); s.line((296, 70), (336, 104), (376, 70)); s.text(336, 156, "EMAIL", 13); s.arrow(110, 100, 144, 100); s.arrow(256, 100, 290, 100); s.text(200, 36, "SAME PROMISE ALL THE WAY", 14); s.line((40, 170), (360, 170), dash="8 8")
@art
def bridge(s):
    s.line((20, 130), (120, 130), (120, 175)); s.line((280, 175), (280, 130), (380, 130)); s.text(70, 160, "AD", 14); s.text(330, 160, "PAGE", 14); s.curve((120, 130), (200, 112), (280, 130), w=3.4)
    for x in range(135, 280, 18): s.line((x, 121), (x, 131), w=2)
    s.man(180, 116, 1, "happy", "point", BLUE); s.text(200, 36, "SAME WORDS ARE THE BRIDGE", 14)
    s.fill((120, 131), (280, 131), (280, 138), (120, 138))
@art
def clock(s):
    for x, t, r, u in ((105, "1 HOUR", "FEWER SALES", 0), (295, "1 DAY", "MORE SALES", 1)):
        s.circle(x, 80, 42, GREEN if u else RED); s.line((x, 80), (x, 52), w=3.4); s.line((x, 80), (x+(20 if not u else 0.1), 80+(0 if not u else -18)), w=3.4); s.text(x, 150, t, 15); s.text(x, 176, r, 12)
    s.cross(160, 40, 1.2); s.tick(346, 52, 1.2)
@art
def timer(s):
    for x, t, l in ((105, "00:00", "THEN..."), (295, "23:59", "AGAIN?")): s.rect(x-60, 55, 120, 50, RED if x > 200 else PAPER); s.text(x, 90, t, 22); s.text(x, 134, l, 14)
    s.arrow(175, 80, 225, 80); s.text(200, 176, "NOBODY BELIEVES IT TWICE", 13)
@art
def runner(s):
    s.circle(250, 50, 12, BLUE); s.line((246, 62), (228, 104)); s.line((228, 104), (258, 124), (246, 154)); s.line((228, 104), (204, 130), (176, 124)); s.line((242, 74), (268, 88), (286, 74)); s.line((242, 74), (214, 78), (204, 96)); [s.line((90+i*8, 60+i*26), (165-i*8, 60+i*26), w=2, c=SOFT) for i in range(4)]; s.line((40, 160), (370, 160)); s.text(335, 62, "GO!", 18, c=GREEN2)
@art
def shop3(s):
    s.line((40, 135), (40, 55), (110, 55), (110, 135)); s.fill((42, 56), (78, 68), (78, 134), (42, 134), c=BLUE); s.line((40, 55), (80, 68), (80, 135)); s.man(200, 135, 1.05, "happy", "up", GREEN); s.text(200, 36, "HELLO!", 12); s.rect(290, 55, 80, 80); s.line((290, 95), (370, 95)); s.bottle(310, 94, .75); s.bottle(345, 94, .75); s.bottle(327, 134, .75)
    for x, t, u in ((75, "OPENS", "2.5 SEC"), (200, "ANSWERS", "0.2 SEC"), (330, "STAYS STILL", "0.1")): s.text(x, 162, t, 11.5); s.text(x, 184, u, 12.5)
@art
def star(s):
    s.line((150, 150), (150, 40), (360, 40), (360, 150)); s.line((130, 150), (380, 150), w=3.4); [s.man(200+i*50, 148, .9, "flat", "down", BLUE) for i in range(3)]; s.man(70, 178, 1.2, "sad", "shrug", HONEY); s.star(70, 78, 11); s.text(72, 50, "THE HERO", 12); s.text(255, 28, "THE EXTRAS", 12)
@art
def backpack(s):
    s.man(290, 175, 1.5, "sad", "shrug"); 
    for i, t in enumerate(("CHAT", "POPUP", "REVIEWS", "DELETED LAST YEAR")): s.rect(80, 128-i*32, 185, 28, [BLUE, LILAC, PINK, RED][i]); s.text(172, 148-i*32, t, 11.5)
@art
def gate(s):
    s.line((130, 165), (130, 50), (270, 50), (270, 165)); [s.line((130+i*20, 52), (130+i*20, 165)) for i in range(1, 7)]; s.line((130, 105), (270, 105)); s.circle(200, 112, 12, HONEY); s.text(200, 36, "GOOGLE", 16); s.man(60, 172, 1.15, "sad", "shrug"); s.text(60, 84, "MY PAGE", 11.5); s.line((20, 168), (380, 168))
@art
def gates(s):
    for i, t in enumerate(("CRAWLED", "INDEXED", "SHOWN")): x = 60+i*120; s.line((x, 140), (x, 60), (x+50, 60), (x+50, 140)); s.text(x+25, 166, t, 12); s.text(x+25, 46, str(i+1), 15); s.arrow(x-32, 105, x-6, 105) if i else s.arrow(22, 105, 52, 105)
    s.fill((62, 62), (110, 62), (110, 140), (62, 140), c=BLUE); s.fill((182, 62), (230, 62), (230, 140), (182, 140), c=LILAC); s.fill((302, 62), (350, 62), (350, 140), (302, 140), c=GREEN); s.star(325, 102, 13, PAPER)
@art
def searchbox(s):
    s.rect(40, 55, 150, 36); s.text(100, 80, "SEARCH", 13); s.circle(168, 71, 8); s.line((174, 78), (181, 86)); s.text(115, 122, "GOOGLE CANNOT TYPE", 11); s.cross(108, 138, 1.3); s.rect(240, 45, 60, 26, HONEY); s.text(270, 64, "LINK", 12); s.arrow(306, 58, 336, 58); s.rect(342, 40, 36, 36); s.bottle(360, 72, .75); s.text(310, 122, "GOOGLE CAN FOLLOW", 11); s.tick(300, 152, 1.3)
@art
def twenty(s):
    [s.rect(30+(i % 8)*17, 45+(i//8)*21, 12, 15, None, 1.5) for i in range(40)]; s.text(95, 176, "2,000 COPIES", 13); s.arrow(185, 95, 225, 95); s.rect(250, 40, 100, 105, HONEY); s.words(264, 60, 70, 3, 11, INK); s.text(300, 112, "NOT FOR", 11); s.text(300, 130, "YOU IF...", 11); s.text(300, 176, "20 GREAT PAGES", 13)
@art
def answer(s):
    for i, (w, t) in enumerate(((120, "ANSWER"), (190, "PROOF"), (260, "NOT FOR"), (330, "DETAILS"))): s.rect(200-w/2, 22+i*40, w, 34, [HONEY, BLUE, PINK, LILAC][i]); s.text(200, 46+i*40, t, 13)
@art
def bin(s):
    s.line((160, 90), (172, 170), (238, 170), (250, 90)); s.line((150, 90), (260, 90), w=3.4); [s.line((183+i*18, 102), (186+i*14, 160), w=1.8) for i in range(3)]
    for x, y, t in ((75, 40, "LLMS.TXT"), (205, 34, "FAQ SCHEMA"), (330, 48, "MAGIC AI TAGS")): s.text(x, y, t, 12)
    s.arrow(100, 52, 172, 80, c=RED2); s.arrow(205, 44, 205, 80, c=RED2); s.arrow(300, 58, 238, 82, c=RED2)
@art
def bridge2(s):
    s.browser(20, 60, 100, 76); s.words(32, 88, 74, 4, 10); s.text(70, 160, "OLD", 14); s.browser(280, 60, 100, 76, GREEN); s.text(330, 108, "NEW", 15); s.curve((124, 120), (200, 96), (276, 120), w=3.4); [s.line((140+i*20, 112-(3-abs(3-i))*3), (140+i*20, 122), w=1.8) for i in range(7)]; s.man(200, 104, .8, "happy", "point"); s.text(330, 160, "SAME VISITORS", 12)
@art
def treasure(s):
    s.rect(140, 90, 120, 62, HONEY); s.curve((140, 90), (150, 62), (200, 54), (250, 62), (260, 90)); s.rect(190, 84, 20, 20, PAPER); s.text(200, 180, "YOUR 50 BEST PAGES", 14); s.man(70, 160, 1.15, "happy", "point", BLUE); s.text(330, 90, "SAVE", 13); s.text(330, 112, "FIRST", 13)
@art
def address(s):
    for x, t, f in ((90, "OLD HOUSE", BLUE), (310, "NEW HOUSE", GREEN)): s.rect(x-42, 80, 84, 60, f); s.line((x-52, 82), (x, 40), (x+52, 82)); s.rect(x-10, 106, 20, 34, PAPER); s.text(x, 98, "NO. 7", 10); s.text(x, 168, t, 12.5)
    s.text(200, 110, "=", 24)
@art
def scissors(s):
    s.phone(150, 20, 80, 150); s.words(162, 48, 56, 5, 10); s.line((140, 104), (330, 104), dash="7 7", c=RED2); s.words(162, 122, 56, 4, 10, "#e3ddd0"); s.circle(330, 86, 9, RED); s.circle(330, 122, 9, RED); s.line((322, 90), (262, 114)); s.line((322, 118), (262, 94)); s.text(75, 72, "GOOGLE", 12); s.text(75, 90, "SEES THIS", 12); s.text(75, 132, "THIS IS", 12); s.text(75, 150, "GONE", 12)
@art
def crowd(s):
    s.rect(40, 40, 130, 100, BLUE); s.rect(230, 40, 130, 100, LILAC); s.text(105, 30, "VERSION A", 12); s.text(295, 30, "VERSION B", 12); s.text(105, 100, "78,400", 19); s.text(295, 100, "78,400", 19); s.text(105, 124, "VISITORS", 11); s.text(295, 124, "VISITORS", 11); s.text(200, 180, "TO PROVE A 10% LIFT", 14)
@art
def fwa(s):
    for x, t in ((75, "FIX"), (200, "WATCH"), (325, "ASK")): s.circle(x, 85, 44, {75: HONEY, 200: BLUE, 325: GREEN}[x]); s.text(x, 160, t, 16)
    s.line((55, 105), (85, 75), w=7); s.curve((82, 62), (98, 62), (100, 80), (88, 82), (78, 72), w=3); s.circle(200, 85, 26, PAPER, ry=15); s.circle(200, 85, 8, INK); s.text(325, 98, "?", 30); s.arrow(125, 85, 148, 85); s.arrow(250, 85, 273, 85)
@art
def signature(s): s.man(200, 170, 1.6, "happy", "up", HONEY); s.text(200, 40, "NOW GO BUILD", 16)
@art
def find(s):
    s.phone(162, 16, 78, 158); s.rect(172, 34, 58, 15, None, 1.8); s.circle(222, 41, 3.4, t=1.4)
    for i, f in enumerate((BLUE, GREEN, HONEY, PINK)): s.rect(172+(i % 2)*31, 58+(i//2)*32, 27, 26, f, 1.8)
    s.words(172, 132, 58, 2, 10); s.man(72, 182, 1.15, "flat", "shrug"); s.text(72, 44, "WHERE IS IT?", 12); s.man(330, 182, 1.15, "happy", "up", GREEN); s.text(330, 44, "FOUND IT", 12)
@art
def phones(s):
    s.phone(36, 22, 80, 156, BLUE); s.text(76, 96, "77%", 18); s.text(76, 120, "OF VISITS", 9)
    for y, t, w, f in ((40, "VISITS ON PHONES", 77, BLUE), (112, "HOLIDAY ORDERS", 56.4, GREEN)):
        s.text(160, y, t, 11.5, "l"); s.fill((160, y+10), (160+w*2.1, y+10), (160+w*2.1, y+38), (160, y+38), c=f); s.rect(160, y+10, 210, 28); s.text(168, y+30, f"{w:g}%", 12, "l")
@art
def thumbmap(s):
    s.phone(68, 14, 84, 150); s.fill((72, 18), (148, 18), (148, 58), (72, 58), c=RED); s.fill((72, 58), (148, 58), (148, 108), (72, 108), c=HONEY); s.fill((72, 108), (148, 108), (148, 160), (72, 160), c=GREEN)
    s.line((56, 22), (164, 158), w=4.5, c=RED2); s.line((164, 22), (56, 158), w=4.5, c=RED2)
    s.phone(248, 14, 84, 150); s.circle(290, 90, 28, GREEN); s.text(290, 95, "BEST", 10.5)
    for x, y in ((260, 28), (320, 28), (260, 150), (320, 150)): s.circle(x, y, 7, RED, 1.6)
    s.text(110, 188, "THE OLD PICTURE", 11.5); s.text(290, 188, "THE CENTER WINS", 11.5)
@art
def menu(s):
    for x in (68, 248):
        s.phone(x, 14, 88, 144)
        for i in range(3): s.line((x+11, 32+i*6), (x+27, 32+i*6), w=2.4)
    s.words(80, 62, 64, 5, 13, "#e3ddd0")
    for i, f in enumerate((BLUE, GREEN, PINK)): s.rect(257+i*25, 54, 21, 15, f, 1.6)
    s.words(260, 86, 64, 4, 13, "#e3ddd0"); s.text(112, 184, "HIDDEN: 57%", 12.5); s.text(292, 184, "VISIBLE: 86%", 12.5)
@art
def searchret(s):
    s.rect(40, 30, 230, 42, PAPER); s.text(58, 60, "RETURNS", 16, "l"); s.circle(244, 49, 9, BLUE); s.line((251, 56), (260, 66), w=3.4)
    s.rect(40, 88, 230, 56, RED); s.text(155, 124, "NO GOOD RESULT", 14); s.man(330, 180, 1.15, "sad", "shrug"); s.text(155, 178, "2 IN 3 STORES STRUGGLE", 12)
@art
def loadmore(s):
    s.phone(50, 10, 96, 180)
    for i in range(4): s.rect(61+(i % 2)*39, 26+(i//2)*42, 34, 34, [BLUE, PINK, GREEN, LILAC][i], 1.6)
    s.btn(62, 114, 72, 20, "LOAD MORE", z=7.5); s.line((62, 150), (134, 150), w=1.8, c=SOFT); s.text(98, 172, "FOOTER", 8.5)
    s.arrow(350, 70, 200, 70, c=BLUE2, bend=-.28, w=3.2); s.text(278, 34, "BACK", 15); s.text(278, 122, "SAME PLACE", 12.5); s.tick(266, 158, 1.3)
@art
def three(s):
    s.btn(120, 76, 160, 46, "ADD TO CART", z=14)
    for x, y, t, f in ((84, 36, "TOTAL COST?", BLUE), (322, 36, "WHEN?", GREEN), (200, 172, "CAN I RETURN IT?", PINK)):
        w = s.width(t, 11)+20; s.rect(x-w/2, y-17, w, 26, f, 1.8); s.text(x, y+1, t, 11)
    s.arrow(104, 50, 138, 72); s.arrow(304, 50, 264, 72); s.arrow(200, 152, 200, 127)
@art
def seals(s):
    for x in (26, 222): s.rect(x, 22, 152, 118, PAPER); s.rect(x+12, 34, 128, 24, None, 1.8); s.text(x+76, 51, "CARD NUMBER", 8.5)
    for i in range(2): s.circle(82+i*42, 98, 16, GREEN); s.tick(74+i*42, 99, .9, INK)
    for i in range(8): s.circle(246+(i % 4)*35, 80+(i//4)*34, 13, [HONEY, RED, BLUE, LILAC][(i+i//4) % 4], 1.8)
    s.text(102, 172, "TWO: SAFE", 13); s.text(298, 172, "TEN: IS THIS REAL?", 12)
@art
def paylater(s):
    s.rect(24, 52, 92, 62, HONEY); s.text(70, 94, "$80", 22); s.arrow(128, 84, 164, 84)
    for i in range(4): s.circle(196+i*50, 84, 21, GREEN); s.text(196+i*50, 90, "$20", 10.5)
    s.text(271, 38, "4 PAYMENTS", 13); s.text(70, 146, "MORE ORDERS", 11); s.rect(212, 132, 118, 32, RED, 1.8); s.text(271, 154, "THE FEE IS YOURS", 9.5)
@art
def loop(s):
    s.circle(100, 90, 40, BLUE); s.text(100, 96, "LOOK", 14); s.circle(226, 90, 40, LILAC); s.text(226, 95, "COMPARE", 11)
    s.arrow(124, 44, 202, 44, bend=-.32); s.arrow(202, 136, 124, 136, bend=-.32); s.arrow(270, 90, 314, 90, c=GREEN2, w=3.6); s.rect(318, 70, 64, 40, GREEN); s.text(350, 96, "BUY", 15); s.text(180, 186, "ROUND AND ROUND, THEN OUT", 12)
@art
def dashboard(s):
    s.browser(26, 26, 150, 112); s.text(101, 70, "SALES FROM ADS", 9.5); s.text(101, 116, "30", 34); s.arrow(188, 82, 224, 82)
    s.rect(236, 26, 140, 112, PAPER)
    for i in range(30): s.circle(254+(i % 10)*11.6, 48+(i//10)*17, 4.4, GREEN if i < 10 else None, 1.4)
    s.text(306, 122, "10 WERE EXTRA", 10.5); s.text(101, 170, "THE DASHBOARD", 12.5); s.text(306, 170, "A REAL TEST", 12.5)
@art
def second(s):
    s.fill((44, 84), (222, 84), (222, 124), (44, 124), c=GREEN); s.fill((276, 84), (374, 84), (374, 124), (276, 124), c=RED); s.line((28, 104), (378, 104), w=3)
    for x, t in ((44, "DAY 0"), (222, "DAY 57"), (276, "DAY 90")): s.line((x, 92), (x, 116), w=3); s.text(x, 146, t, 10.5)
    s.circle(44, 58, 15, HONEY); s.text(44, 64, "1", 14); s.text(146, 66, "WIN ORDER 2 HERE", 11.5); s.text(326, 66, "MOSTLY GONE", 10.5); s.text(200, 186, "ONLY 1 IN 5 COMES BACK", 13)
@art
def watch(s):
    s.phone(214, 16, 88, 156); s.words(226, 40, 64, 3, 11, "#e3ddd0"); s.btn(226, 84, 64, 20, "BUY"); s.circle(258, 134, 15, RED, 1.8)
    s.man(88, 182, 1.2, "happy", "hold", BLUE); s.circle(132, 106, 17, None, 3); s.line((120, 120), (110, 132), w=5)
    s.text(96, 36, "WHERE DO THEY", 11.5); s.text(96, 56, "GET STUCK?", 11.5); s.text(350, 140, "HERE", 12.5); s.arrow(330, 134, 280, 134, c=RED2)
@art
def leakfind(s):
    for i, (t, w, f, l) in enumerate((("1,000 VISITS", 250, BLUE, "930 LEAVE"), ("70 CARTS", 132, LILAC, "38 LEAVE"), ("32 CHECKOUTS", 118, HONEY, "17 LEAVE"), ("15 ORDERS", 92, GREEN, ""))):
        y = 10+i*47; s.rect(20, y, w, 32, f); s.text(30, y+22, t, 10.5, "l")
        if l: s.text(20+w+16, y+22, l, 10.5, "l", c=RED2); s.arrow(20+w/2, y+34, 20+w/2, y+44, head=6)
@art
def hover(s):
    s.browser(24, 14, 352, 138); s.curve((60, 78), (88, 58), (116, 78), (88, 98), (60, 78)); s.circle(88, 78, 9, BLUE); s.circle(88, 78, 3, INK); s.text(88, 124, "THE EYE", 10.5)
    P = [(306, 70), (306, 104), (314, 96), (321, 111), (327, 108), (320, 94), (331, 93)]; s.fill(*P, c=HONEY); s.line(*P, close=True, w=2.2, k=.3); s.text(318, 136, "THE MOUSE", 10.5)
    s.line((124, 80), (294, 86), dash="6 8", w=2, c=RED2); s.text(208, 68, "233 PIXELS APART", 11, c=RED2); s.text(200, 184, "CLOSE ONLY WHEN IT CLICKS", 12)
@art
def cliff(s):
    s.line((36, 24), (36, 158), (378, 158)); s.curve((40, 42), (100, 50), (160, 62), (214, 74), w=3.6, c=GREEN2); s.line((214, 74), (217, 138), w=3.6, c=RED2); s.curve((217, 138), (290, 144), (372, 148), w=3.6)
    s.text(122, 34, "A SLOPE IS NORMAL", 11.5, c=GREEN2); s.text(308, 92, "A CLIFF IS NOT", 11.5, c=RED2); s.arrow(262, 100, 226, 110, c=RED2); s.text(206, 184, "HOW FAR DOWN THE PAGE", 11)
@art
def recordings(s):
    for i in range(10):
        x, y = 30+(i % 5)*46, 34+(i//5)*46; s.rect(x, y, 38, 32, BLUE if i % 2 == 0 else None, 1.8); s.line((x+15, y+9), (x+26, y+16), (x+15, y+23), close=True, w=1.8, k=.3)
    s.text(326, 80, "20", 38); s.text(326, 108, "THEN STOP", 11.5); s.text(140, 156, "ONE QUESTION. ONE FILTER.", 11.5)
@art
def tabs(s):
    s.browser(20, 20, 164, 124)
    for i, (t, f) in enumerate((("INFO", HONEY), ("SIZE", None), ("REVIEWS", None))): s.rect(30+i*49, 46, 46, 18, f, 1.8); s.text(53+i*49, 59, t, 7.5, c=INK if f else SOFT)
    s.words(34, 80, 136, 4, 13); s.rect(222, 14, 158, 138, PAPER)
    for i, (t, f) in enumerate((("INFO", BLUE), ("SIZE", GREEN), ("REVIEWS", PINK))): s.rect(232, 22+i*43, 138, 16, f, 1.8); s.text(240, 34+i*43, t, 7.5, "l"); s.words(234, 46+i*43, 130, 2, 8)
    s.text(102, 172, "IN TABS: MISSED", 11.5, c=RED2); s.text(301, 178, "ON THE PAGE: SEEN", 11.5, c=GREEN2)
@art
def offer(s):
    P = [(36, 100), (78, 54), (176, 54), (176, 146), (78, 146)]; s.fill(*P, c=HONEY); s.line(*P, close=True); s.circle(72, 100, 6, PAPER, 2); s.text(130, 112, "$49", 26)
    for i, t in enumerate(("REAL PRICE", "REAL STOCK", "EASY RETURNS")): s.tick(214, 62+i*40, 1.15); s.text(246, 69+i*40, t, 13.5, "l")
@art
def digit(s):
    for x, t, f, c in ((104, "$5.00", RED, RED2), (296, "$4.99", GREEN, GREEN2)):
        s.rect(x-70, 40, 140, 78, PAPER); W = s.width(t, 27); X = x-W/2+(G["$"][0]+2.1)*2.7+G[t[1]][0]*1.35; s.circle(X, 81, 21, f, 1.8, c=c); s.text(x, 92, t, 27)
    s.arrow(186, 80, 214, 80); s.text(200, 150, "ONE CENT LESS", 13); s.text(200, 178, "FEELS LIKE 20", 15)
@art
def wasprice(s):
    s.rect(34, 30, 150, 116, PAPER); s.text(109, 70, "$120", 21, c=SOFT); s.line((70, 60), (148, 66), w=3.4, c=RED2); s.text(109, 122, "$79", 31)
    s.rect(232, 30, 134, 116, BLUE); s.line((232, 56), (366, 56)); s.line((262, 22), (262, 38), w=4); s.line((336, 22), (336, 38), w=4); s.text(299, 92, "30 DAYS", 17); s.text(299, 124, "LOWEST PRICE", 10.5)
    s.text(109, 176, "EVER SOLD AT $120?", 11.5, c=RED2); s.text(299, 176, "THE EU RULE", 11.5)
@art
def returns(s):
    for x, t, f in ((104, "SHORT WINDOW", RED), (296, "LONG WINDOW", GREEN)): s.rect(x-34, 82, 68, 54, f); s.line((x-34, 100), (x+34, 100)); s.line((x, 82), (x, 100)); s.text(x, 176, t, 12.5)
    s.arrow(142, 74, 66, 74, c=RED2, bend=-.5, w=3.2); s.text(104, 30, "DECIDE NOW?", 11.5, c=RED2); s.man(356, 136, .95, "happy", "down", GREEN); s.text(296, 44, "NO RUSH.", 12.5, c=GREEN2); s.text(296, 66, "KEPT IT.", 12.5, c=GREEN2)
@art
def simple(s):
    s.rect(28, 20, 286, 52, PAPER); s.text(171, 53, "ELEVATE YOUR RITUAL", 14.5, c=SOFT); s.cross(338, 40, 1.3); s.rect(28, 92, 286, 52, GREEN); s.text(171, 125, "COFFEE THAT IS EASY TO DRINK", 12); s.tick(334, 122, 1.3); s.text(200, 176, "READERS PICK THE SIMPLE ONE", 12.5)
# drawings of ideas that were cut from the book: not written, but kept here so every other drawing keeps its number and its lines
OFF = {"dials", "heroes", "pots", "ladder", "size", "fees", "answer", "phones"}
def build(out):
    import os; os.makedirs(out, exist_ok=True); said = {}
    for i, (k, f) in enumerate(A.items()):
        if k in OFF: continue
        s = S(i+11); f(s); open(f"{out}/{k}.svg", "w").write(s.svg()); said[k] = s.t
    return said
if __name__ == "__main__": print(len(build("public/assets/book")))
