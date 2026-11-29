"""Everyday Cart Reel for 29 Nov: "Hello? Can you hear me?": Proove Intro Pro (APP) Black TWS (Official), 2,300 Tk.
Flat palette: deep teal + coral + butter, cream cards. Bangla hook in the first second ("হ্যালো? শুনতে পাচ্ছেন?") over a
flat call bubble with jumpy sound bars, the earbuds drop onto a disc, Transparent ENC pill, a checklist with only listing
facts (13mm driver, Transparent ENC for clear calls, Bluetooth 5.4 with touch control, LED display charging case, up to
6 hours playback), the price card, a "calls or music" comment prompt, end card. Original 124 BPM drive track in key 3.
About 21 s."""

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
R9.OUT = _R + "/out/out1129/"; os.makedirs(R9.OUT, exist_ok=True)
B = DR.B
TEAL = (10, 72, 84); TEAL2 = (20, 92, 104); CORAL = (255, 112, 88); BUTTER = (255, 222, 110); CREAM = (255, 247, 236)
INK = (16, 22, 28); MINT = (150, 232, 210); GREY = (120, 130, 136)
EB = "03.png"


def dots(d, t, col):
    off = (t * 40) % 90
    for j in range(-1, 23):
        for i in range(-1, 13):
            x = i * 90 + (45 if j % 2 else 0) + off; y = j * 90 + off
            d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=rgba(col))


def bars(img, cx, cy, t, col, n=11, calm=False):
    d = ImageDraw.Draw(img); gap = 46
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * gap
        if calm: h = 40 + 70 * abs(math.sin(i * .7 + t * 3)) * (1 - abs(i - (n - 1) / 2) / n)
        else: h = 30 + 150 * abs(math.sin(i * 1.9 + t * 9.0) * math.cos(i * .8 + t * 5.3))
        d.rounded_rectangle((x - 14, cy - h / 2, x + 14, cy + h / 2), radius=14, fill=rgba(col))


def bubble(w, h, fill, edge):
    c = Image.new("RGBA", (w + 20, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((12, 14, w + 12, h + 14), radius=70, fill=rgba(edge))
    d.polygon([(110, h - 6), (70, h + 70), (210, h - 6)], fill=rgba(edge))
    d.rounded_rectangle((0, 0, w, h), radius=70, fill=rgba(fill), outline=rgba(edge), width=8)
    d.polygon([(104, h - 8), (66, h + 58), (198, h - 8)], fill=rgba(fill))
    d.line([(104, h - 4), (66, h + 58), (198, h - 4)], fill=rgba(edge), width=8, joint="curve")
    d.line([(112, h - 4), (190, h - 4)], fill=rgba(fill), width=10)
    return c


def p_hook(t, b, prev):
    img = bg(TEAL); d = ImageDraw.Draw(img)
    dots(d, t, TEAL2)
    kb = back(t / .25)
    if kb > 0: put(img, bubble(900, 360, CREAM, INK), W / 2, 560, scale=kb, rot=-2)
    k1 = (t - .05) / .22
    if k1 > 0: put(img, TB("হ্যালো? শুনতে পাচ্ছেন", 700, 82, INK), W / 2, 520, scale=1.3 - .3 * ease(k1), a=clamp(k1 * 2))
    k2 = (t - .35) / .22
    if k2 > 0: put(img, T("Hello? Can you hear me?", f("Poppins-Bold.ttf", 54), CORAL), W / 2, 640, a=clamp(k2 * 2))
    bars(img, W / 2, 1060, t, CORAL)
    kk = back((t - 1.1) / .3)
    if kk > 0: put(img, pill("NOISY CALLS?", 66, BUTTER, INK, padx=54), W / 2, 1360, scale=kk, rot=-3)
    kk2 = back((t - 1.6) / .3)
    if kk2 > 0: put(img, TB("এবার কল হবে পরিষ্কার", 700, 82, WHITE), W / 2, 1560, scale=kk2)
    logo(img); return img


def p_reveal(t, b, prev):
    img = bg(CORAL); d = ImageDraw.Draw(img)
    dots(d, t, (255, 132, 110))
    km = back(t / .4)
    if km > 0: disc(img, W / 2, 880, 400 * km, CREAM)
    drop = clamp(t / .45); y = 180 + 700 * ease(drop) - (40 * math.sin(clamp((t - .45) / .35) * math.pi) if t > .45 else 0)
    put(img, P(EB, 600, 600), W / 2, y, rot=-6 * (1 - drop))
    kt = back((t - .7) / .35)
    if kt > 0: put(img, T("Proove Intro Pro", f("Poppins-Bold.ttf", 110), INK), W / 2, 1420, scale=kt)
    ks = back((t - 1.0) / .35)
    if ks > 0: put(img, TB("স্টাইলিশ ওয়্যারলেস ইয়ারবাড", 700, 72, WHITE), W / 2, 1560, scale=ks)
    ko = back((t - 1.3) / .35)
    if ko > 0: put(img, pill("TRANSPARENT ENC", 48, TEAL, WHITE, padx=42), W / 2, 1710, scale=ko, rot=-2)
    logo(img); return wipe(img, prev, t, CORAL)


CHECK = [("13mm driver, powerful sound", BUTTER), ("Transparent ENC, clear calls", CORAL), ("Bluetooth 5.4, touch control", MINT),
         ("LED display charging case", BUTTER), ("Up to 6 hours playback", CORAL)]


def p_check(t, b, prev):
    img = bg(TEAL); d = ImageDraw.Draw(img)
    dots(d, t, TEAL2)
    put(img, T("Why it's clear", f("Poppins-Bold.ttf", 92), WHITE), W / 2, 220, scale=back(t / .35))
    put(img, TB("কল আর গান দুটোই পরিষ্কার", 700, 64, BUTTER), W / 2, 340, scale=back((t - .15) / .35))
    kd = back((t - .1) / .4)
    if kd > 0: disc(img, W / 2, 590, 180 * kd, BUTTER)
    put(img, P(EB, 290, 280), W / 2, 590 + 8 * math.sin(t * 3), scale=back((t - .2) / .4), rot=3 * math.sin(t * 2))
    for i, (txt, col) in enumerate(CHECK):
        st = .5 + .42 * i; kk = back((t - st) / .32)
        if kk <= 0: continue
        card = Image.new("RGBA", (940, 150), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((10, 12, 939, 149), radius=34, fill=rgba(col))
        cd.rounded_rectangle((0, 0, 929, 137), radius=34, fill=rgba(CREAM), outline=rgba(INK), width=6)
        cd.ellipse((30, 26, 116, 112), fill=rgba(col), outline=rgba(INK), width=5)
        tick = clamp((t - st - .2) / .2)
        if tick > 0:
            pts = [(50, 70), (68, 90), (98, 50)]
            if tick < .5: pts = pts[:2]
            cd.line(pts, fill=rgba(INK), width=11, joint="curve")
        tt = T(txt, f("Poppins-Bold.ttf", 48), INK); card.alpha_composite(tt, (140, 69 - tt.height // 2))
        put(img, card, W / 2, 870 + i * 175, scale=kk, rot=(-1.5 if i % 2 == 0 else 1.5))
    logo(img); return wipe(img, prev, t, TEAL)


def p_price(t, b, prev):
    img = bg(BUTTER); d = ImageDraw.Draw(img)
    dots(d, t, (255, 232, 150))
    put(img, TB("দাম কত?", 700, 120, INK), W / 2, 230, scale=back(t / .3))
    kd = back(t / .4); disc(img, W / 2, 640, 280 * kd, TEAL)
    put(img, P(EB, 420, 400), W / 2, 650 + 8 * math.sin(t * 3), scale=kd)
    bars(img, W / 2, 1000, t, CORAL, n=9, calm=True)
    card = Image.new("RGBA", (800, 330), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle((16, 20, 799, 329), radius=56, fill=rgba(INK))
    cd.rounded_rectangle((0, 0, 783, 309), radius=56, fill=rgba(CREAM), outline=rgba(INK), width=8)
    lt = T("OFFICIAL  |  ONLY", f("Poppins-Bold.ttf", 44), CORAL); card.alpha_composite(lt, (392 - lt.width // 2, 34))
    pt = T("Tk 2,300", f("Poppins-Bold.ttf", 150), INK); card.alpha_composite(pt, (392 - pt.width // 2, 100))
    put(img, card, W / 2, 1260, scale=back((t - .3) / .4), rot=-2)
    kc = back((t - 1.2) / .35)
    if kc > 0: put(img, TB("দাম ২,৩০০ টাকা", 700, 90, INK), W / 2, 1560, scale=kc)
    logo(img); return wipe(img, prev, t, BUTTER)


USES = [("Calls", CORAL, "1"), ("Music", MINT, "2")]


def p_uses(t, b, prev):
    img = bg(CREAM)
    put(img, TB("কলের জন্য নাকি গানের জন্য", 700, 80, INK), W / 2, 260, scale=back(t / .3))
    put(img, P(EB, 420, 400), W / 2, 620 + 10 * math.sin(t * 3), scale=back((t - .1) / .4))
    for i, (txt, col, num) in enumerate(USES):
        st = .4 + .35 * i; kk = back((t - st) / .3)
        if kk <= 0: continue
        card = Image.new("RGBA", (340, 320), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((10, 12, 339, 319), radius=40, fill=rgba(INK))
        cd.rounded_rectangle((0, 0, 329, 307), radius=40, fill=rgba(col), outline=rgba(INK), width=6)
        nt = T(num, f("Poppins-Bold.ttf", 130), INK); card.alpha_composite(nt, (165 - nt.width // 2, 36))
        tt = T(txt, f("Poppins-Bold.ttf", 54), INK); card.alpha_composite(tt, (165 - tt.width // 2, 200))
        put(img, card, W / 2 + (-210 if i == 0 else 210), 1110, scale=kk, rot=(-3, 3)[i])
    kc = back((t - 1.4) / .35)
    if kc > 0: put(img, pill("COMMENT 1 OR 2", 56, TEAL, WHITE, padx=50), W / 2, 1440, scale=kc, rot=-2)
    kb = back((t - 1.8) / .35)
    if kb > 0: put(img, TB("কমেন্টে জানান", 700, 76, CORAL), W / 2, 1600, scale=kb)
    logo(img); return wipe(img, prev, t, CREAM)


REELS = [
    dict(id="reel-proove-intro-pro-hello-clear-calls", time="18:30", music=("drive", 3), b=B, cover=1500,
         scenes=[(p_hook, 5), (p_reveal, 7), (p_check, 10), (p_price, 7), (p_uses, 7),
                 (end_card([(EB, HQ), ("09.png", HQ), ("01.png", HQ)], TEAL, BUTTER, "Clear calls, clean style."), 7)]),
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
