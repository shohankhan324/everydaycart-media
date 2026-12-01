"""Everyday Cart Reel for 1 Dec 2026: "3 things for your winter office bag" countdown.
Insulated Lunch Box 2.6L (3,000 Tk), Premium Thermal Tumbler 860 ml (800 Tk), Have a Good Time Tumbler 750 ml (1,000 Tk).
Flat palette: navy + mustard + coral + sky + cream. Bangla hook in the first second ("শীতের অফিস ব্যাগে এই ৩টা") with the
three products popping in, then one scene per product with listing facts only, a price lineup, a "which one first"
comment prompt and the end card. Original drive track in key 3. About 22 s."""

import os as _os
_R = _os.path.dirname(_os.path.abspath(__file__)); _T = _os.path.dirname(_R)

import os, sys, math
from PIL import Image, ImageDraw
sys.path.insert(0, _T); sys.path.insert(0, _R)
from mega import T, TB, P, pill, bg, wipe, logo, disc, put, rgba, f, ease, back, clamp, HQ, FL, WHITE
import reels9 as R9
from reels9 import end_card
import drive as DR

W, H = 1080, 1920
R9.OUT = _R + "/out/out1201/"; os.makedirs(R9.OUT, exist_ok=True)
B = DR.B
NAVY = (22, 36, 84); NAVY2 = (32, 48, 100); MUST = (255, 192, 54); CORAL = (255, 104, 92); SKY = (140, 200, 255)
CREAM = (255, 246, 232); INK = (16, 20, 36)
ITEMS = [  # file, folder, short name, price, bn, facts, scene colour, number colour
    ("26.png", HQ, "Insulated Lunch Box 2.6L", 3000, "অফিসে গরম খাবারের লাঞ্চ বক্স",
     ["Hot or cold up to 12 hours", "3 layer stainless steel"], CORAL, MUST),
    ("16.png", HQ, "Thermal Tumbler 860 ml", 800, "চা কফির জন্য বড় থার্মাল টাম্বলার",
     ["Double wall vacuum insulation", "Handle, straw, leak resistant lid"], (40, 140, 120), MUST),
    ("hgt_tumbler.png", FL, "Have a Good Time 750 ml", 1000, "অফিস ভার্সিটি আর ট্যুরের টাম্বলার",
     ["Insulated stainless steel", "Secure lid and carry handle"], (120, 90, 200), SKY),
]


def snow(d, t, col):
    for i in range(46):
        x = (i * 211 + 40 * math.sin(t + i)) % W; y = (i * 137 + t * (60 + (i % 5) * 18)) % H; r = 5 + (i % 4) * 3
        d.ellipse((x - r, y - r, x + r, y + r), fill=rgba(col))


def bignum(n, col, edge, size=420):
    t = T(n, f("Poppins-Bold.ttf", size), col)
    c = Image.new("RGBA", (t.width + 30, t.height + 30), (0, 0, 0, 0))
    c.alpha_composite(T(n, f("Poppins-Bold.ttf", size), edge), (22, 22)); c.alpha_composite(t, (0, 0)); return c


def card(w, h, fill, edge, shadow):
    c = Image.new("RGBA", (w + 18, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((16, 18, w + 16, h + 18), radius=44, fill=rgba(shadow))
    d.rounded_rectangle((0, 0, w, h), radius=44, fill=rgba(fill), outline=rgba(edge), width=7)
    return c


def p_hook(t, b, prev):
    img = bg(NAVY); d = ImageDraw.Draw(img); snow(d, t, NAVY2)
    k1 = (t - .03) / .22
    if k1 > 0: put(img, TB("শীতের অফিস ব্যাগে এই ৩টা", 700, 84, WHITE), W / 2, 270, scale=1.25 - .25 * ease(k1), a=clamp(k1 * 2))
    k2 = back((t - .4) / .3)
    if k2 > 0: put(img, pill("YOUR WINTER OFFICE BAG", 52, MUST, INK, padx=44), W / 2, 410, scale=k2, rot=-2)
    for i, (fn, fol, *_r) in enumerate(ITEMS):
        kk = back((t - .15 - .22 * i) / .35)
        if kk <= 0: continue
        x = W / 2 + (i - 1) * 330; y = 960 + (i == 1) * -80 + 12 * math.sin(t * 3 + i)
        disc(img, x, y, 178 * kk, (CORAL, CREAM, SKY)[i])
        put(img, P(fn, 300, 320, fol), x, y, scale=kk, rot=(-6, 0, 6)[i])
    k3 = back((t - 1.2) / .3)
    if k3 > 0: put(img, T("Lunch, tea and coffee sorted", f("Poppins-Bold.ttf", 64), WHITE), W / 2, 1420, scale=k3)
    k4 = back((t - 1.6) / .3)
    if k4 > 0: put(img, pill("1  2  3", 70, CORAL, WHITE, padx=60), W / 2, 1600, scale=k4, rot=2)
    logo(img); return img


def item_scene(i):
    fn_, fol, name, price, bn, facts, col, numc = ITEMS[i]

    def fn(t, b, prev):
        img = bg(col); d = ImageDraw.Draw(img); snow(d, t, tuple(min(255, c + 22) for c in col))
        kn = back(t / .3)
        if kn > 0: put(img, bignum(str(i + 1), numc, INK), 230, 560, scale=kn, rot=-5)
        kd = back((t - .1) / .4)
        if kd > 0: disc(img, 700, 620, 280 * kd, CREAM)
        put(img, P(fn_, 440, 440, fol), 700, 620 + 10 * math.sin(t * 3), scale=back((t - .2) / .4), rot=3 * math.sin(t * 2))
        kc = back((t - .35) / .35)
        if kc > 0:
            c = card(960, 640, CREAM, INK, INK)
            ht = T(name, f("Poppins-Bold.ttf", 64 if len(name) < 24 else 56), INK); c.alpha_composite(ht, (480 - ht.width // 2, 44))
            bt = TB(bn, 700, 60, col if sum(col) < 450 else INK); c.alpha_composite(bt, (480 - bt.width // 2, 140))
            for j, fx in enumerate(facts):
                ft = T("✓ " + fx if False else fx, f("Poppins-Bold.ttf", 44), INK)
                yy = 262 + j * 92; dd = ImageDraw.Draw(c)
                dd.ellipse((70, yy + ft.height // 2 - 20, 110, yy + ft.height // 2 + 20), fill=rgba(col))
                dd.line((80, yy + ft.height // 2, 88, yy + ft.height // 2 + 9, 101, yy + ft.height // 2 - 9), fill=rgba(WHITE), width=6)
                c.alpha_composite(ft, (130, yy))
            pt = T(f"Tk {price:,}", f("Poppins-Bold.ttf", 84), CORAL if i != 0 else NAVY); c.alpha_composite(pt, (480 - pt.width // 2, 470))
            put(img, c, W / 2, 1360, scale=kc, rot=-1.5)
        for j in range(3):
            on = j == i; cc = numc if on else tuple(min(255, c + 40) for c in col)
            dd = ImageDraw.Draw(img); x = W / 2 + (j - 1) * 130; r = 46 if on else 34
            dd.ellipse((x - r, 1790 - r, x + r, 1790 + r), fill=rgba(cc), outline=rgba(INK), width=6)
            nt = T(str(j + 1), f("Poppins-Bold.ttf", 52 if on else 38), INK); img.alpha_composite(nt, (int(x - nt.width / 2), int(1790 - nt.height / 2)))
        logo(img); return wipe(img, prev, t, col)
    return fn


def p_lineup(t, b, prev):
    img = bg(CREAM)
    put(img, TB("দাম এক নজরে", 700, 110, INK), W / 2, 250, scale=back(t / .3))
    put(img, T("Prices at a glance", f("Poppins-Bold.ttf", 60), CORAL), W / 2, 380, scale=back((t - .1) / .3))
    for i, (fn_, fol, name, price, *_r) in enumerate(ITEMS):
        kk = back((t - .3 - .3 * i) / .35)
        if kk <= 0: continue
        col = ITEMS[i][6]; c = card(920, 340, col, INK, INK); cd = ImageDraw.Draw(c)
        cd.ellipse((40, 40, 300, 300), fill=rgba(CREAM))
        sp = P(fn_, 220, 230, fol); c.alpha_composite(sp, (170 - sp.width // 2, 170 - sp.height // 2))
        nt = T(name, f("Poppins-Bold.ttf", 40 if len(name) < 24 else 36), WHITE); c.alpha_composite(nt, (340, 80))
        pt = T(f"Tk {price:,}", f("Poppins-Bold.ttf", 92), ITEMS[i][7]); c.alpha_composite(pt, (340, 150))
        put(img, c, W / 2, 680 + i * 390, scale=kk, rot=(-1.5, 1.5, -1)[i])
    logo(img); return wipe(img, prev, t, CREAM)


def p_ask(t, b, prev):
    img = bg(NAVY); d = ImageDraw.Draw(img); snow(d, t, NAVY2)
    put(img, TB("কোনটা আগে নেবেন", 700, 96, WHITE), W / 2, 300, scale=back(t / .3))
    put(img, T("Which one goes in your bag first?", f("Poppins-Bold.ttf", 52), MUST), W / 2, 430, scale=back((t - .1) / .3))
    for i, (fn_, fol, *_r) in enumerate(ITEMS):
        kk = back((t - .3 - .25 * i) / .3)
        if kk <= 0: continue
        c = card(300, 420, ITEMS[i][6], INK, INK)
        sp = P(fn_, 220, 230, fol); c.alpha_composite(sp, (150 - sp.width // 2, 140 - sp.height // 2))
        lt = T(str(i + 1), f("Poppins-Bold.ttf", 120), ITEMS[i][7]); c.alpha_composite(lt, (150 - lt.width // 2, 270))
        put(img, c, W / 2 + (i - 1) * 330, 960, scale=kk, rot=(-3, 2, -2)[i])
    kc = back((t - 1.3) / .35)
    if kc > 0: put(img, pill("COMMENT 1, 2 OR 3", 60, CORAL, WHITE, padx=54), W / 2, 1340, scale=kc, rot=-2)
    kb = back((t - 1.7) / .35)
    if kb > 0: put(img, TB("কমেন্টে জানান", 700, 80, MUST), W / 2, 1510, scale=kb)
    logo(img); return wipe(img, prev, t, NAVY)


REELS = [
    dict(id="reel-winter-office-bag-lunch-box-tumblers", time="18:30", music=("drive", 3), b=B, cover=1700,
         scenes=[(p_hook, 6), (item_scene(0), 7), (item_scene(1), 7), (item_scene(2), 7), (p_lineup, 7), (p_ask, 6),
                 (end_card([("26.png", HQ), ("16.png", HQ), ("hgt_tumbler.png", FL)], NAVY, MUST, "Warm lunch, hot sips."), 6)]),
]

if __name__ == "__main__":
    mode = sys.argv[1]
    for r in REELS:
        if mode == "preview":
            parts, starts, total = R9.build(r, True); print(r["id"], round(total, 1)); shots = []
            for (fn, dur), st in zip(parts, starts):
                for fr in (.15, .5, .95): shots.append(fn(min(dur * fr, dur - .1)).convert("RGB"))
            cols = 6; rows = math.ceil(len(shots) / cols); sheet = Image.new("RGB", (cols * 270, rows * 480), "white")
            for i, s_ in enumerate(shots): sheet.paste(s_.resize((270, 480), Image.LANCZOS), ((i % cols) * 270, (i // cols) * 480))
            sheet.save(sys.argv[2], quality=86)
        else:
            R9.build(r)
