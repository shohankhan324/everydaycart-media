"""Style set 29 (added 4 Dec 2026):
BG winter knit poster (solid sweater colour with a soft flat knit V stitch texture, a fair isle band with diamond
motifs and zigzag edges under the headline, product on a big disc with a dashed stitch ring, and a sewn on label
patch with a dashed stitch border holding the price, struck regular price and spec rows; collection mode lines up
two or three products, each with its own sewn price tag),
BH bubble cluster poster (product on a big outlined circle, three to four colourful feature bubbles with bold ink
outlines around it, a scalloped price badge, floating ring and dot confetti).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _lum, _on
from render_styles20 import _put, _tagpill
from render_styles23 import _headline, _card, _sparkle

WHITE = (255, 255, 255)


# ---------------- knit helpers ----------------
def _stitches(d, y0, y1, col, cw=26, ch=24):
    for r, y in enumerate(range(int(y0), int(y1), ch)):
        off = 0
        for x in range(-cw, W0 + cw, cw):
            xx = x + off
            d.line(P(xx + 3, y + 2, xx + cw / 2, y + ch - 4), fill=col, width=int(6 * S))
            d.line(P(xx + cw - 3, y + 2, xx + cw / 2, y + ch - 4), fill=col, width=int(6 * S))


MOTIF = ["....x.......",
         "...xxx...x..",
         "..xx.xx.xxx.",
         "...xxx...x..",
         "....x......."]


def _fairisle(d, y0, band, ink1, ink2, cell=12):
    h = len(MOTIF) * cell + 40
    d.rectangle(P(0, y0, W0, y0 + h), fill=band)
    # zigzag edges
    for x in range(0, W0 + 24, 24):
        d.polygon(P(x, y0, x + 24, y0, x + 12, y0 + 12), fill=ink2)
        d.polygon(P(x, y0 + h, x + 24, y0 + h, x + 12, y0 + h - 12), fill=ink2)
    my = y0 + 20
    w = len(MOTIF[0]) * cell
    x = -cell * 2
    while x < W0:
        for r, row in enumerate(MOTIF):
            for c, ch in enumerate(row):
                if ch == "x":
                    col = ink1 if c < 8 else ink2
                    d.rectangle(P(x + c * cell + 1, my + r * cell + 1, x + (c + 1) * cell - 1, my + (r + 1) * cell - 1), fill=col)
        x += w
    return y0 + h


def _dash_ring(d, cx, cy, r, col, n=48, width=5):
    for i in range(n):
        a0 = 2 * math.pi * i / n; a1 = a0 + 2 * math.pi / n * .55
        d.arc(P(cx - r, cy - r, cx + r, cy + r), math.degrees(a0), math.degrees(a1), fill=col, width=int(width * S))


def _dash_rect(d, x0, y0, x1, y1, col, dash=16, gap=10, width=4):
    def seg(ax, ay, bx, by):
        L = math.hypot(bx - ax, by - ay); n = int(L // (dash + gap))
        ux, uy = (bx - ax) / L, (by - ay) / L
        s = (L - n * (dash + gap) + gap) / 2
        for i in range(n):
            t0 = s + i * (dash + gap)
            d.line(P(ax + ux * t0, ay + uy * t0, ax + ux * (t0 + dash), ay + uy * (t0 + dash)), fill=col, width=int(width * S))
    seg(x0, y0, x1, y0); seg(x1, y0, x1, y1); seg(x1, y1, x0, y1); seg(x0, y1, x0, y0)


def _patch(d, x0, y0, x1, y1, fill, stitch, shadow):
    d.rounded_rectangle(P(x0 + 10, y0 + 10, x1 + 10, y1 + 10), radius=26 * S, fill=shadow)
    d.rounded_rectangle(P(x0, y0, x1, y1), radius=26 * S, fill=fill)
    _dash_rect(d, x0 + 14, y0 + 14, x1 - 14, y1 - 14, stitch)


# ---------------- Template BG: winter knit poster ----------------
def template_bg(p):
    bg = p.get("bg", (30, 44, 84)); ink = p.get("ink", (24, 26, 36)); acc = p.get("acc", (238, 176, 52))
    band = p.get("band", (250, 242, 226)); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    hc = _on(bg)
    _stitches(d, 0, CY, mix(bg, WHITE if _lum(bg) < 140 else ink, .06))
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, acc if _lum(bg) < 140 else ink, _on(acc) if _lum(bg) < 140 else WHITE, size=20)
    p.setdefault("hsize", 66)
    top = _headline(d, p, bg, p.get("h2c", acc), y=104)
    by1 = _fairisle(d, top + 22, band, p.get("m1", bg), p.get("m2", acc))
    z0, z1 = by1 + 26, CY - 30
    stitch = p.get("stitch", mix(acc, ink, .15))
    items = p.get("items")
    if items:
        n = len(items); cw = (W0 - 60) / n
        for i, it in enumerate(items):
            cx = 30 + cw * (i + .5)
            th = 150; ty0 = z1 - th; pcy = (z0 + ty0) / 2 + 4
            r = min(cw * .44, (ty0 - z0) * .46)
            d.ellipse(P(cx - r, pcy - r, cx + r, pcy + r), fill=p.get("disc", mix(bg, WHITE, .16)))
            _dash_ring(d, cx, pcy, r - 12, mix(p.get("disc", mix(bg, WHITE, .16)), WHITE, .55), n=40, width=4)
            _put(img, it["img"], cx + it.get("dx", 0), pcy + it.get("dy", 0), it.get("mw", cw * .8), it.get("mh", (ty0 - z0) * .95), it.get("ang", 0))
            d = ImageDraw.Draw(img)
            tx0, tx1 = cx - cw / 2 + 12, cx + cw / 2 - 12
            _patch(d, tx0, ty0, tx1, z1, band, stitch, mix(bg, ink, .45))
            nm = it["name"]
            d.text(P(cx, ty0 + 40), nm, font=fit(d, nm, "Poppins-Bold.ttf", 23, tx1 - tx0 - 40), fill=ink, anchor="mm")
            pt = tk(it["price"]); d.text(P(cx, ty0 + 84), pt, font=fit(d, pt, "Poppins-Bold.ttf", 38, tx1 - tx0 - 40), fill=it.get("pc", p.get("pricec", ink)), anchor="mm")
            if it.get("regular"):
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
                strike(d, cx - rw / 2, ty0 + 108, rt, rfo, mix(ink, WHITE, .45))
    else:
        lx0, lx1 = p.get("label_x", 616), W0 - 44
        pcx = (30 + lx0) / 2; pcy = (z0 + z1) / 2
        r = min((lx0 - 50) / 2, (z1 - z0) / 2)
        disc = p.get("disc", mix(bg, WHITE, .16))
        d.ellipse(P(pcx - r, pcy - r, pcx + r, pcy + r), fill=disc)
        _dash_ring(d, pcx, pcy, r - 14, mix(disc, WHITE, .55))
        for sx, sy, sr in ((pcx - r + 20, z0 + 30, 20), (pcx + r - 10, z1 - 40, 16)):
            _sparkle(d, sx, sy, sr, acc)
        _put(img, p["img"], pcx + p.get("dx", 0), pcy + p.get("dy", 0), p.get("maxw", r * 1.6), p.get("maxh", r * 1.75), p.get("ang", 0))
        d = ImageDraw.Draw(img)
        ly0, ly1 = z0 + 30, z1 - 20
        _patch(d, lx0, ly0, lx1, ly1, band, stitch, mix(bg, ink, .45))
        ix0, ix1 = lx0 + 40, lx1 - 40
        y = ly0 + 46
        d.text(P(ix0, y), p.get("plabel", "WARM PRICE"), font=f("Poppins-Bold.ttf", 18), fill=mix(ink, band, .4)); y += 30
        pt = tk(p["price"]); d.text(P(ix0, y), pt, font=fit(d, pt, "Poppins-Bold.ttf", 56, ix1 - ix0), fill=p.get("pricec", ink)); y += 76
        if p.get("regular") and p["regular"] > p["price"]:
            rt = "Regular " + tk(p["regular"]); strike(d, ix0, y, rt, f("Poppins-Medium.ttf", 21), mix(ink, WHITE, .45)); y += 40
        y += 6
        for i in range(0, int(ix1 - ix0), 22):
            d.line(P(ix0 + i, y, ix0 + i + 12, y), fill=stitch, width=4 * S)
        y += 24
        rh = min(78, (ly1 - 40 - y) / max(1, len(p.get("specs", []))))
        for k, v in p.get("specs", []):
            d.text(P(ix0, y), k.upper(), font=f("Poppins-Bold.ttf", 15), fill=mix(ink, band, .4))
            d.text(P(ix0, y + 20), v, font=fit(d, v, "Poppins-Bold.ttf", 25, ix1 - ix0), fill=ink)
            y += rh
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BH: bubble cluster poster ----------------
def _scallop(d, cx, cy, r, fill, n=20, amp=.07):
    pts = []
    for i in range(240):
        a = 2 * math.pi * i / 240
        rr = r * (1 + amp * math.cos(n * a))
        pts += [cx + rr * math.cos(a), cy + rr * math.sin(a)]
    d.polygon(P(*pts), fill=fill)


def template_bh(p):
    bg = p.get("bg", (190, 226, 248)); ink = p.get("ink", (24, 28, 48)); acc = p.get("acc", (236, 84, 120))
    CY = p.get("card_y", 1010); ow = 5
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    # confetti
    conf = p.get("confetti", [mix(bg, WHITE, .5), mix(bg, ink, .12)])
    for i, (x, y, r) in enumerate(((90, 400, 14), (990, 330, 18), (70, 880, 20), (1010, 930, 12), (560, 300, 10), (180, 600, 8), (930, 640, 9))):
        if i % 2: d.ellipse(P(x - r, y - r, x + r, y + r), outline=conf[1], width=4 * S)
        else: d.ellipse(P(x - r, y - r, x + r, y + r), fill=conf[0])
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, ink, WHITE, size=20)
    p.setdefault("hsize", 66)
    top = _headline(d, p, bg, p.get("h2c", acc if _lum(acc) < 170 else ink), y=104)
    z0, z1 = top + 30, CY - 26
    cx, cy = p.get("cx", 470), (z0 + z1) / 2 + p.get("cyo", 0)
    r = min(300, (z1 - z0) / 2 - 10)
    d.ellipse(P(cx - r + 16, cy - r + 16, cx + r + 16, cy + r + 16), fill=ink)
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=p.get("disc", WHITE), outline=ink, width=ow * S)
    _put(img, p["img"], cx + p.get("dx", 0), cy + p.get("dy", 0), p.get("maxw", r * 1.5), p.get("maxh", r * 1.55), p.get("ang", 0))
    d = ImageDraw.Draw(img)
    cols = p.get("bcols", [(255, 214, 90), (140, 220, 190), (200, 180, 255), (255, 170, 140)])
    spots = p.get("spots", [(860, z0 + 110, 118), (905, cy + 40, 104), (128, z1 - 128, 98)])
    for i, (b, (bx, by, br)) in enumerate(zip(p["bubbles"], spots)):
        c = cols[i % len(cols)]
        d.ellipse(P(bx - br + 8, by - br + 8, bx + br + 8, by + br + 8), fill=ink)
        d.ellipse(P(bx - br, by - br, bx + br, by + br), fill=c, outline=ink, width=4 * S)
        l1, l2 = b
        f1 = fit(d, l1, "Poppins-Bold.ttf", 34, br * 1.55); f2 = fit(d, l2, "Poppins-Medium.ttf", 22, br * 1.55)
        d.text(P(bx, by - 14), l1, font=f1, fill=_on(c), anchor="mm")
        d.text(P(bx, by + 24), l2, font=f2, fill=_on(c), anchor="mm")
    # price badge
    px, py, pr = p.get("price_at", (cx + r * .62, z1 - 118, 108))
    _scallop(d, px + 8, py + 8, pr, ink)
    _scallop(d, px, py, pr, acc)
    d.ellipse(P(px - pr * .8, py - pr * .8, px + pr * .8, py + pr * .8), outline=mix(acc, WHITE, .45), width=3 * S)
    pt = tk(p["price"]); on = _on(acc)
    d.text(P(px, py - 34), "ONLY", font=f("Poppins-Bold.ttf", 17), fill=on, anchor="mm")
    d.text(P(px, py + 4), pt, font=fit(d, pt, "Poppins-Bold.ttf", 40, pr * 1.5), fill=on, anchor="mm")
    if p.get("regular") and p["regular"] > p["price"]:
        rt = tk(p["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
        strike(d, px - rw / 2, py + 30, rt, rfo, mix(on, acc, .3))
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES29 = {"BG": template_bg, "BH": template_bh}
