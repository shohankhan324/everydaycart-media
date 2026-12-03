"""Style set 28 (added 3 Dec 2026):
BE retro TV poster (solid colour poster with flat wavy stripes, a big flat retro TV set with two antennas: the rounded
screen shows the product on a spotlight disc with a small "NOW SHOWING" pill, the side panel has a flat channel display
with the price, struck regular price, three spec rows, two dial knobs and speaker grill slots; bold left aligned
headline above, rounded info card with Bangla line, title and tick chips below),
BF product facts label poster (left: product on a big flat disc with an offset ring and sparkles, right: a white
"Product Facts" label styled like a food facts panel with heavy and thin rules, spec rows and a big price row;
collection mode stacks two or three products on the left and lists each item with its price on the label).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _lum, _on
from render_styles20 import _put, _stand, _tagpill
from render_styles23 import _headline, _card, _sparkle

WHITE = (255, 255, 255)


def _waves(d, bg, y0, y1, col, step=64, amp=10, width=5):
    for k, y in enumerate(range(int(y0), int(y1), step)):
        pts = [P(x, y + amp * math.sin(x / 70 + k * .9)) for x in range(-10, W0 + 11, 8)]
        d.line(pts, fill=col, width=int(width * S), joint="curve")


# ---------------- Template BE: retro TV poster ----------------
def template_be(p):
    bg = p.get("bg", (250, 214, 90)); ink = p.get("ink", (28, 26, 36)); acc = p.get("acc", (236, 80, 60))
    tv = p.get("tv", acc); scr = p.get("screen", (214, 236, 246)); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    _waves(d, bg, 300, CY, mix(bg, WHITE if _lum(bg) < 140 else ink, .07), step=58)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, ink if _lum(bg) > 140 else acc, WHITE if _lum(bg) > 140 else _on(acc), size=20)
    p.setdefault("hsize", 66)
    top = _headline(d, p, bg, ink if _lum(bg) > 140 else WHITE, y=104)
    # TV body
    x0, y0, x1, y1 = 52, max(top + 64, 340), W0 - 52, CY - 64
    ow = 6
    # antennas from the top right
    ax, ay = 820, y0
    for ex, ey in ((735, top + 26), (950, top + 8)):
        d.line(P(ax, ay, ex, ey), fill=ink, width=7 * S)
        d.ellipse(P(ex - 12, ey - 12, ex + 12, ey + 12), fill=p.get("knob", WHITE), outline=ink, width=4 * S)
    d.ellipse(P(ax - 36, ay - 28, ax + 36, ay + 28), fill=ink)
    # legs
    for lx in (170, W0 - 170):
        d.polygon(P(lx - 30, y1 - 6, lx + 30, y1 - 6, lx + 18, y1 + 34, lx - 18, y1 + 34), fill=ink)
    d.rounded_rectangle(P(x0 - ow, y0 - ow, x1 + ow, y1 + ow), radius=52 * S, fill=ink)
    d.rounded_rectangle(P(x0, y0, x1, y1), radius=46 * S, fill=tv)
    # screen
    sx0, sy0, sx1, sy1 = x0 + 34, y0 + 34, 690, y1 - 34
    d.rounded_rectangle(P(sx0 - ow, sy0 - ow, sx1 + ow, sy1 + ow), radius=64 * S, fill=ink)
    d.rounded_rectangle(P(sx0, sy0, sx1, sy1), radius=58 * S, fill=scr)
    for yy in range(int(sy0 + 30), int(sy1 - 20), 22):
        d.line(P(sx0 + 30, yy, sx1 - 30, yy), fill=mix(scr, ink, .035), width=2 * S)
    scx, scy = (sx0 + sx1) / 2, (sy0 + sy1) / 2 + 14
    r = min(sx1 - sx0, sy1 - sy0) * .36
    d.ellipse(P(scx - r, scy - r, scx + r, scy + r), fill=p.get("disc", mix(scr, WHITE, .6)))
    # screen glare (flat)
    d.arc(P(sx0 + 22, sy0 + 22, sx0 + 150, sy0 + 150), 190, 260, fill=mix(scr, WHITE, .7), width=8 * S)
    _put(img, p["img"], scx + p.get("dx", 0), scy + p.get("dy", 0), p.get("maxw", (sx1 - sx0) * .78), p.get("maxh", (sy1 - sy0) * .74), p.get("ang", 0))
    d = ImageDraw.Draw(img)
    # NOW SHOWING pill
    pt_ = p.get("onair", "NOW SHOWING"); pf = f("Poppins-Bold.ttf", 18); pw = d.textlength(pt_, font=pf) / S + 56
    d.rounded_rectangle(P(sx0 + 30, sy0 + 26, sx0 + 30 + pw, sy0 + 64), radius=19 * S, fill=ink)
    d.ellipse(P(sx0 + 44, sy0 + 38, sx0 + 58, sy0 + 52), fill=p.get("dot", (255, 70, 70)))
    d.text(P(sx0 + 68, sy0 + 45), pt_, font=pf, fill=WHITE, anchor="lm")
    # side panel
    px0, px1 = sx1 + 36, x1 - 30
    on = _on(tv) if _lum(tv) < 150 else ink
    # channel display
    cy0 = sy0
    d.rounded_rectangle(P(px0, cy0, px1, cy0 + 150), radius=20 * S, fill=ink)
    d.text(P((px0 + px1) / 2, cy0 + 30), p.get("plabel", "PRICE"), font=f("Poppins-Bold.ttf", 18), fill=mix(ink, WHITE, .55), anchor="mm")
    ptxt = tk(p["price"]); d.text(P((px0 + px1) / 2, cy0 + 82), ptxt, font=fit(d, ptxt, "Poppins-Bold.ttf", 48, px1 - px0 - 30), fill=p.get("lcd", (255, 214, 80)), anchor="mm")
    if p.get("regular") and p["regular"] > p["price"]:
        rt = "Regular " + tk(p["regular"]); rfo = fit(d, rt, "Poppins-Medium.ttf", 19, px1 - px0 - 30)
        rw = d.textlength(rt, font=rfo) / S; strike(d, (px0 + px1) / 2 - rw / 2, cy0 + 112, rt, rfo, mix(ink, WHITE, .6))
    # spec rows
    y = cy0 + 178
    for k, v in p.get("specs", [])[:3]:
        d.text(P(px0 + 2, y), k.upper(), font=f("Poppins-Bold.ttf", 15), fill=mix(on, tv, .3))
        d.text(P(px0 + 2, y + 20), v, font=fit(d, v, "Poppins-Bold.ttf", 23, px1 - px0 - 4), fill=on)
        y += 62
    # knobs
    ky = y + 46
    for i, kx in enumerate((px0 + 50, px1 - 50)):
        kr = 34
        d.ellipse(P(kx - kr - 5, ky - kr - 5, kx + kr + 5, ky + kr + 5), fill=ink)
        d.ellipse(P(kx - kr, ky - kr, kx + kr, ky + kr), fill=p.get("knob", WHITE))
        a = math.radians((-60, 35)[i]); d.line(P(kx, ky, kx + math.cos(a) * kr * .75, ky + math.sin(a) * kr * .75), fill=ink, width=6 * S)
    # grill
    gy = ky + 62
    while gy < sy1 - 6:
        d.rounded_rectangle(P(px0 + 6, gy, px1 - 6, gy + 9), radius=4 * S, fill=mix(tv, ink, .45)); gy += 22
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BF: product facts label poster ----------------
def template_bf(p):
    bg = p.get("bg", (210, 236, 222)); ink = p.get("ink", (22, 22, 28)); acc = p.get("acc", (40, 150, 100))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, ink if _lum(bg) > 140 else acc, WHITE if _lum(bg) > 140 else _on(acc), size=20)
    p.setdefault("hsize", 66)
    top = _headline(d, p, bg, ink if _lum(bg) > 140 else WHITE, y=104)
    zone0, zone1 = top + 40, CY - 34
    # label on the right
    lx0, lx1 = p.get("label_x", 596), W0 - 44
    ly0, ly1 = zone0, zone1
    d.rectangle(P(lx0 + 12, ly0 + 12, lx1 + 12, ly1 + 12), fill=ink)
    d.rectangle(P(lx0, ly0, lx1, ly1), fill=WHITE, outline=ink, width=5 * S)
    ix0, ix1 = lx0 + 24, lx1 - 24
    y = ly0 + 16
    d.text(P(ix0, y), p.get("label_title", "Product Facts"), font=fit(d, p.get("label_title", "Product Facts"), "Poppins-Bold.ttf", 46, ix1 - ix0), fill=ink); y += 64
    sub = p.get("label_sub", "")
    if sub: d.text(P(ix0, y), sub, font=fit(d, sub, "Poppins-Medium.ttf", 20, ix1 - ix0), fill=ink); y += 32
    d.rectangle(P(ix0, y, ix1, y + 14), fill=ink); y += 26
    items = p.get("items")
    if items:
        rh = (ly1 - 20 - y) / len(items)
        for i, it in enumerate(items):
            d.text(P(ix0, y + 6), it["name"], font=fit(d, it["name"], "Poppins-Bold.ttf", 28, ix1 - ix0), fill=ink)
            d.text(P(ix0, y + 46), it.get("sub", ""), font=fit(d, it.get("sub", ""), "Poppins-Medium.ttf", 20, ix1 - ix0), fill=mix(ink, WHITE, .4))
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 42)
            d.text(P(ix1, y + rh - 26), pt, font=pf, fill=it.get("pc", acc), anchor="rs")
            if it.get("regular"):
                rt = tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 20)
                strike(d, ix0, y + rh - 52, "Regular " + rt, rfo, mix(ink, WHITE, .45))
            y += rh
            if i < len(items) - 1: d.rectangle(P(ix0, y - 6, ix1, y - 3), fill=ink)
    else:
        specs = p.get("specs", [])
        rh = max(40, min(66, (ly1 - y - 210) / max(1, len(specs))))
        for k, v in specs:
            d.text(P(ix0, y + rh / 2 - 6), k, font=f("Poppins-Bold.ttf", 24), fill=ink, anchor="lm")
            vf = fit(d, v, "Poppins-Medium.ttf", 24, (ix1 - ix0) * .62)
            d.text(P(ix1, y + rh / 2 - 6), v, font=vf, fill=ink, anchor="rm")
            y += rh; d.rectangle(P(ix0, y - 6, ix1, y - 4), fill=ink)
        y += 6; d.rectangle(P(ix0, y, ix1, y + 8), fill=ink); y += 22
        d.text(P(ix0, y + 6), "Price", font=f("Poppins-Bold.ttf", 30), fill=ink)
        pt = tk(p["price"]); d.text(P(ix1, y - 2), pt, font=fit(d, pt, "Poppins-Bold.ttf", 52, (ix1 - ix0) * .66), fill=acc, anchor="ra")
        y += 70
        if p.get("regular") and p["regular"] > p["price"]:
            rt = "Regular " + tk(p["regular"]); rfo = f("Poppins-Medium.ttf", 21); rw = d.textlength(rt, font=rfo) / S
            strike(d, ix1 - rw, y, rt, rfo, mix(ink, WHITE, .45)); y += 38
        d.rectangle(P(ix0, y, ix1, y + 14), fill=ink); y += 28
        foot = p.get("label_foot", "")
        if foot and y < ly1 - 40:
            d.text(P(ix0, y), foot, font=fit(d, foot, "Poppins-Medium.ttf", 19, ix1 - ix0), fill=ink)
    # product side
    pcx = (40 + lx0) / 2 - 6; pcy = (zone0 + zone1) / 2 + 10
    r = min(lx0 - 70, zone1 - zone0) * .44
    ring = p.get("ring", ink if _lum(bg) > 140 else WHITE)
    d.ellipse(P(pcx - r + 18, pcy - r + 18, pcx + r + 18, pcy + r + 18), outline=ring, width=4 * S)
    d.ellipse(P(pcx - r, pcy - r, pcx + r, pcy + r), fill=p.get("disc", mix(bg, WHITE, .55)))
    for sx, sy, sr in ((pcx - r - 6, pcy - r + 40, 22), (pcx + r - 30, zone0 + 6, 16), (pcx - r + 30, pcy + r + 4, 14)):
        _sparkle(d, sx, sy, sr, acc)
    if items:
        for it in items:
            _put(img, it["img"], pcx + it.get("x", 0), pcy + it.get("y", 0), it.get("mw", 200), it.get("mh", 300), it.get("ang", 0))
    else:
        _put(img, p["img"], pcx + p.get("dx", 0), pcy + p.get("dy", 0), p.get("maxw", r * 1.7), p.get("maxh", r * 1.9), p.get("ang", 0))
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES28 = {"BE": template_be, "BF": template_bf}
