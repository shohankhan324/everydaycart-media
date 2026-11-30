"""Everyday Cart Reel for 30 Nov: "3 big things in one small case": Oraimo SpaceBuds Lite (Official), 1,310 Tk.
Flat palette: emerald + lilac + cream + tomato. Bangla hook in the first second ("ছোট্ট কেসে ৩টা বড় সুবিধা") over a big
flat "3" and the earbuds bouncing in, then a 3, 2, 1 countdown of listing facts only (up to 40 hours with case,
Sound360 spatial audio, AI call noise cancellation), a spec strip (Bluetooth 5.4, 10 mm driver, IPX4), the price card,
a "how many hours of music a day" comment prompt and the end card. Original 124 BPM drive track in key 1. About 21 s."""

import os as _os
_R = _os.path.dirname(_os.path.abspath(__file__)); _T = _os.path.dirname(_R)

import os, sys, math
from PIL import Image, ImageDraw
sys.path.insert(0, _T); sys.path.insert(0, _R)
from mega import T, TB, P, pill, bg, wipe, logo, disc, put, rgba, f, ease, back, clamp, HQ, WHITE
import reels9 as R9
from reels9 import end_card
import drive as DR

W, H = 1080, 1920
R9.OUT = _R + "/out/out1130/"; os.makedirs(R9.OUT, exist_ok=True)
B = DR.B
EMER = (12, 104, 78); EMER2 = (22, 120, 92); LILAC = (196, 170, 255); CREAM = (255, 248, 236); TOMATO = (250, 92, 70)
INK = (18, 24, 30); LEMON = (255, 226, 96)
EB = "13.png"


def grid(d, t, col):
    off = (t * 36) % 120
    for x in range(-120, W + 120, 120): d.line((x + off, 0, x + off, H), fill=rgba(col), width=6)
    for y in range(-120, H + 120, 120): d.line((0, y + off, W, y + off), fill=rgba(col), width=6)


def bignum(n, col, edge, size=520):
    t = T(n, f("Poppins-Bold.ttf", size), col)
    c = Image.new("RGBA", (t.width + 30, t.height + 30), (0, 0, 0, 0))
    s = T(n, f("Poppins-Bold.ttf", size), edge); c.alpha_composite(s, (22, 22)); c.alpha_composite(t, (0, 0))
    return c


def card(w, h, fill, edge, shadow):
    c = Image.new("RGBA", (w + 18, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((16, 18, w + 16, h + 18), radius=44, fill=rgba(shadow))
    d.rounded_rectangle((0, 0, w, h), radius=44, fill=rgba(fill), outline=rgba(edge), width=7)
    return c


def p_hook(t, b, prev):
    img = bg(EMER); d = ImageDraw.Draw(img)
    grid(d, t, EMER2)
    k = back(t / .3)
    if k > 0: put(img, bignum("3", LEMON, INK, 440), W / 2, 690, scale=k, rot=-4)
    kb = (t - .2) / .4
    if kb > 0:
        y = 1240 - 60 * abs(math.sin(clamp(kb) * math.pi * 1.5)) * (1 - clamp(kb))
        disc(img, W / 2, 1220, 250 * back(kb), CREAM)
        put(img, P(EB, 420, 380), W / 2, y - 20, scale=back(kb))
    k1 = (t - .05) / .22
    if k1 > 0: put(img, TB("ছোট্ট কেসে ৩টা বড় সুবিধা", 700, 84, WHITE), W / 2, 260, scale=1.25 - .25 * ease(k1), a=clamp(k1 * 2))
    k2 = back((t - .5) / .3)
    if k2 > 0: put(img, pill("3 BIG THINGS, 1 SMALL CASE", 50, LILAC, INK, padx=44), W / 2, 400, scale=k2, rot=-2)
    k3 = back((t - 1.3) / .3)
    if k3 > 0: put(img, T("Oraimo SpaceBuds Lite", f("Poppins-Bold.ttf", 76), WHITE), W / 2, 1600, scale=k3)
    logo(img); return img


def count_scene(num, head, bn, sub, col, numc):
    def fn(t, b, prev):
        img = bg(col); d = ImageDraw.Draw(img)
        grid(d, t, tuple(min(255, c + 16) for c in col))
        kn = back(t / .3)
        if kn > 0: put(img, bignum(num, numc, INK, 400), 250, 600, scale=kn, rot=-5)
        kd = back((t - .1) / .4)
        if kd > 0: disc(img, 740, 640, 260 * kd, CREAM)
        put(img, P(EB, 400, 360), 740, 640 + 10 * math.sin(t * 3), scale=back((t - .2) / .4), rot=4 * math.sin(t * 2))
        kc = back((t - .35) / .35)
        if kc > 0:
            c = card(940, 460, CREAM, INK, INK); cd = ImageDraw.Draw(c)
            ht = T(head, f("Poppins-Bold.ttf", 76 if len(head) < 18 else 62), INK); c.alpha_composite(ht, (470 - ht.width // 2, 60))
            bt = TB(bn, 700, 62, EMER); c.alpha_composite(bt, (470 - bt.width // 2, 200))
            st = T(sub, f("Poppins-Bold.ttf", 44), TOMATO); c.alpha_composite(st, (470 - st.width // 2, 340))
            put(img, c, W / 2, 1300, scale=kc, rot=-1.5)
        for j, n in enumerate("321"):
            on = n == num; cc = numc if on else tuple(min(255, c + 40) for c in col)
            dd = ImageDraw.Draw(img); x = W / 2 + (j - 1) * 130; r = 46 if on else 34
            dd.ellipse((x - r, 1700 - r, x + r, 1700 + r), fill=rgba(cc), outline=rgba(INK), width=6)
            nt = T(n, f("Poppins-Bold.ttf", 52 if on else 38), INK); img.alpha_composite(nt, (int(x - nt.width / 2), int(1700 - nt.height / 2)))
        logo(img); return wipe(img, prev, t, col)
    return fn


SPECS = [("Bluetooth 5.4", LEMON), ("10 mm driver", LILAC), ("IPX4 water resistant", (150, 232, 200))]


def p_specs(t, b, prev):
    img = bg(INK); d = ImageDraw.Draw(img)
    grid(d, t, (30, 38, 46))
    put(img, T("And more", f("Poppins-Bold.ttf", 100), WHITE), W / 2, 250, scale=back(t / .3))
    put(img, TB("আরও যা পাচ্ছেন", 700, 70, LEMON), W / 2, 380, scale=back((t - .1) / .3))
    kd = back((t - .1) / .4)
    if kd > 0: disc(img, W / 2, 720, 210 * kd, EMER)
    put(img, P(EB, 330, 300), W / 2, 720 + 8 * math.sin(t * 3), scale=kd)
    for i, (txt, col) in enumerate(SPECS):
        kk = back((t - .5 - .35 * i) / .3)
        if kk <= 0: continue
        put(img, pill(txt, 64, col, INK, padx=60), W / 2, 1160 + i * 210, scale=kk, rot=(-2, 2, -1)[i])
    logo(img); return wipe(img, prev, t, INK)


def p_price(t, b, prev):
    img = bg(LILAC); d = ImageDraw.Draw(img)
    grid(d, t, (208, 186, 255))
    put(img, TB("দাম কত?", 700, 120, INK), W / 2, 230, scale=back(t / .3))
    kd = back(t / .4); disc(img, W / 2, 640, 270 * kd, CREAM)
    put(img, P(EB, 420, 380), W / 2, 650 + 8 * math.sin(t * 3), scale=kd)
    c = Image.new("RGBA", (820, 400), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((16, 20, 819, 399), radius=56, fill=rgba(INK))
    cd.rounded_rectangle((0, 0, 803, 379), radius=56, fill=rgba(CREAM), outline=rgba(INK), width=8)
    lt = T("OFFICIAL  |  ONLY", f("Poppins-Bold.ttf", 44), EMER); c.alpha_composite(lt, (402 - lt.width // 2, 30))
    pt = T("Tk 1,310", f("Poppins-Bold.ttf", 150), INK); c.alpha_composite(pt, (402 - pt.width // 2, 88))
    rt = T("Regular Tk 1,496", f("Poppins-Medium.ttf", 44), (120, 120, 130)); c.alpha_composite(rt, (402 - rt.width // 2, 268))
    cd.line((402 - rt.width // 2 - 6, 268 + rt.height // 2 - 10, 402 + rt.width // 2 + 6, 268 + rt.height // 2 - 10), fill=rgba(TOMATO), width=6)
    put(img, c, W / 2, 1260, scale=back((t - .3) / .4), rot=-2)
    kc = back((t - 1.2) / .35)
    if kc > 0: put(img, TB("দাম ১,৩১০ টাকা", 700, 90, INK), W / 2, 1580, scale=kc)
    logo(img); return wipe(img, prev, t, LILAC)


HRS = [("1 to 2", TOMATO, "A"), ("3 to 5", LEMON, "B"), ("5+", (150, 232, 200), "C")]


def p_ask(t, b, prev):
    img = bg(CREAM)
    put(img, TB("দিনে কত ঘণ্টা গান শোনেন", 700, 80, INK), W / 2, 260, scale=back(t / .3))
    put(img, T("Hours of music a day?", f("Poppins-Bold.ttf", 58), EMER), W / 2, 370, scale=back((t - .1) / .3))
    put(img, P(EB, 380, 340), W / 2, 640 + 10 * math.sin(t * 3), scale=back((t - .1) / .4))
    for i, (txt, col, let) in enumerate(HRS):
        kk = back((t - .4 - .3 * i) / .3)
        if kk <= 0: continue
        c = card(290, 300, col, INK, INK)
        lt = T(let, f("Poppins-Bold.ttf", 120), INK); c.alpha_composite(lt, (145 - lt.width // 2, 20))
        tt = T(txt, f("Poppins-Bold.ttf", 50), INK); c.alpha_composite(tt, (145 - tt.width // 2, 196))
        put(img, c, W / 2 + (i - 1) * 320, 1060, scale=kk, rot=(-3, 2, -2)[i])
    kc = back((t - 1.4) / .35)
    if kc > 0: put(img, pill("COMMENT A, B OR C", 56, EMER, WHITE, padx=50), W / 2, 1400, scale=kc, rot=-2)
    kb = back((t - 1.8) / .35)
    if kb > 0: put(img, TB("কমেন্টে জানান", 700, 76, TOMATO), W / 2, 1560, scale=kb)
    logo(img); return wipe(img, prev, t, CREAM)


REELS = [
    dict(id="reel-oraimo-spacebuds-lite-3-big-things", time="18:30", music=("drive", 1), b=B, cover=1800,
         scenes=[(p_hook, 6), (count_scene("3", "Up to 40 hours", "কেসসহ ৪০ ঘণ্টা পর্যন্ত গান", "playtime with the case", TOMATO, LEMON), 6),
                 (count_scene("2", "Sound360", "চারপাশ জুড়ে গানের সাউন্ড", "spatial audio", EMER, LILAC), 6),
                 (count_scene("1", "AI call noise", "কলে আশেপাশের শব্দ কম", "cancellation for calls", (98, 70, 190), LEMON), 6),
                 (p_specs, 6), (p_price, 7), (p_ask, 7),
                 (end_card([(EB, HQ), ("14.png", HQ), ("10.png", HQ)], EMER, LEMON, "Small case, big sound."), 6)]),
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
