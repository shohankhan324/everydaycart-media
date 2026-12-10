"""Style set 35 (added 10 Dec 2026):
BS retro arcade screen (a chunky game console screen with stepped pixel corners and a flat offset shadow, pixel clouds,
pixel coins and a brick ground strip; the product stands on the ground like a game hero, the price sits in a pixel
"score" box, one feature in a yellow pixel power-up block and a small "ORDER NOW" start button; collection mode is a
"choose your player" screen with three products, each with its own pixel name and price box),
BT echo type poster (a huge word stacked four times down the poster, three rows as outlines and one row solid, the
product standing big in front of it on a flat floor, a tilted price label and a round feature sticker; collection mode
lines up three products in front of the word with a name and price pill under each).
Flat only (no gradients, no blur in the final art, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _stand, _tagpill, _scaled
from render_styles23 import _card
from render_styles16 import _paste_c
from render_styles31 import _headline
from render_styles34 import _round_sticker

WHITE = (255, 255, 255)

HEART = ["0110110", "1111111", "1111111", "0111110", "0011100", "0001000"]
CLOUD = ["00011100000", "00111110000", "01111111110", "11111111111", "11111111111"]
COIN = ["0111110", "1122211", "1121211", "1121211", "1121211", "1122211", "0111110"]


def _bitmap(d, rows, x, y, px, cols):
    """Draw a pixel bitmap; '1' uses cols[0], '2' uses cols[1]."""
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch == "0": continue
            c = cols[int(ch) - 1]
            d.rectangle(P(x + i * px, y + j * px, x + (i + 1) * px, y + (j + 1) * px), fill=c)


def _pixbox(d, x0, y0, x1, y1, fill, edge, step=8, shadow=None, sh=8):
    """Rectangle with stepped (pixel) corners, an `edge` border and an optional flat offset shadow."""
    def shape(a0, b0, a1, b1, col):
        s = step
        d.rectangle(P(a0 + 2 * s, b0, a1 - 2 * s, b1), fill=col)
        d.rectangle(P(a0 + s, b0 + s, a1 - s, b1 - s), fill=col)
        d.rectangle(P(a0, b0 + 2 * s, a1, b1 - 2 * s), fill=col)
    if shadow: shape(x0 + sh, y0 + sh, x1 + sh, y1 + sh, shadow)
    shape(x0, y0, x1, y1, edge)
    b = step * .75
    shape(x0 + b, y0 + b, x1 - b, y1 - b, fill)


def _score(d, x0, y0, w, h, fill, ink, edge, price, regular, label="PRICE", big=50):
    _pixbox(d, x0, y0, x0 + w, y0 + h, fill, edge, step=8, shadow=ink, sh=8)
    tc = _on(fill); cx = x0 + w / 2
    reg = regular and regular > price
    d.text(P(cx, y0 + 34), label, font=f("Poppins-Bold.ttf", 20), fill=mix(tc, fill, .25), anchor="mm")
    pt = tk(price)
    d.text(P(cx, y0 + (h * .52 if reg else h * .6)), pt, font=fit(d, pt, "Poppins-Bold.ttf", big, w - 40), fill=tc, anchor="mm")
    if reg:
        rt = "Regular " + tk(regular); rfo = fit(d, rt, "Poppins-Medium.ttf", big * .36, w - 50); rw = d.textlength(rt, font=rfo) / S
        strike(d, cx - rw / 2, y0 + h - 26 - big * .45, rt, rfo, tc)


# ---------------- Template BS: retro arcade screen ----------------
def template_bs(p):
    bg = p.get("bg", (40, 30, 80)); ink = p.get("ink", (20, 16, 40)); acc = p.get("acc", (255, 200, 60))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    # pixel sparkles on the background
    sp = mix(bg, WHITE, .22)
    for (x, y, s) in p.get("bgpix", [(960, 140, 8), (1010, 200, 6), (700, 150, 6), (30, 960, 8), (1050, 980, 6)]):
        d.rectangle(P(x - s, y - s / 3, x + s, y + s / 3), fill=sp); d.rectangle(P(x - s / 3, y - s, x + s / 3, y + s), fill=sp)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", acc), _on(p.get("tagc", acc)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", WHITE), p.get("h2c", acc), W0 - 100, size=56)
    # console screen
    sx0, sy0, sx1, sy1 = 44, top + 28, W0 - 44, CY - 34
    frame = p.get("frame", ink); scr = p.get("screen", (150, 210, 255))
    _pixbox(d, sx0, sy0, sx1, sy1, scr, frame, step=14, shadow=p.get("shadow", mix(bg, ink, .55)), sh=12)
    ix0, iy0, ix1, iy1 = sx0 + 14, sy0 + 14, sx1 - 14, sy1 - 14
    # pixel clouds
    cc = p.get("cloud", WHITE)
    for (x, y, px) in p.get("clouds", [(ix0 + 40, iy0 + 120, 10), (ix0 + 330, iy0 + 60, 8)]):
        _bitmap(d, CLOUD, x, y, px, [cc])
    # HUD: hearts + label
    hud = p.get("hud", ink)
    d.text(P(ix0 + 28, iy0 + 34), p.get("player", "1UP"), font=f("Poppins-Bold.ttf", 24), fill=hud, anchor="lm")
    for k in range(3):
        _bitmap(d, HEART, ix0 + 92 + k * 46, iy0 + 22, 5, [p.get("heart", (240, 70, 90))])
    # ground: brick strip
    gy = iy1 - p.get("ground_h", 92)
    gtop = p.get("grass", (90, 200, 90)); brick = p.get("brick", (200, 110, 60)); mortar = mix(brick, ink, .35)
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    gd.rectangle(P(ix0 - 20, gy, ix1 + 20, iy1 + 20), fill=brick)
    gd.rectangle(P(ix0 - 20, gy, ix1 + 20, gy + 18), fill=gtop)
    gd.rectangle(P(ix0 - 20, gy + 18, ix1 + 20, gy + 24), fill=mix(gtop, ink, .3))
    bh = 34; row = 0; y = gy + 24
    while y < iy1:
        gd.line(P(ix0 - 20, y, ix1 + 20, y), fill=mortar, width=int(3 * S))
        x = ix0 + (0 if row % 2 == 0 else 45)
        while x < ix1:
            gd.line(P(x, y, x, min(y + bh, iy1 + 20)), fill=mortar, width=int(3 * S)); x += 90
        y += bh; row += 1
    M = Image.new("RGBA", (W, H), (0, 0, 0, 0)); md = ImageDraw.Draw(M)
    b = 14 * .75
    _pixbox(md, sx0 + b, sy0 + b, sx1 - b, sy1 - b, (255, 255, 255), (255, 255, 255), step=14)
    G.putalpha(Image.composite(G.getchannel("A"), Image.new("L", (W, H), 0), M.getchannel("A")))
    img.alpha_composite(G); d = ImageDraw.Draw(img)
    items = p.get("items")
    if items:
        n = len(items); xs = p.get("xs", [ix0 + (ix1 - ix0) * (i + .5) / n for i in range(n)])
        title = p.get("screen_title", "CHOOSE YOUR PLAYER")
        tf = fit(d, title, "Poppins-Bold.ttf", 34, ix1 - ix0 - 360)
        tw = d.textlength(title, font=tf) / S; tcx = (ix0 + ix1) / 2 + p.get("stdx", 90)
        _pixbox(d, tcx - tw / 2 - 26, iy0 + 12, tcx + tw / 2 + 26, iy0 + 64, p.get("titlec", acc), ink, step=6, shadow=ink, sh=6)
        d.text(P(tcx, iy0 + 38), title, font=tf, fill=_on(p.get("titlec", acc)), anchor="mm")
        for i, it in enumerate(items):
            _, ph = _stand(img, it["img"], xs[i] + it.get("dx", 0), gy + 4, it.get("mw", 230), it.get("mh", 300))
            d = ImageDraw.Draw(img)
            bw, bh2 = p.get("bw", 250), 120; by0 = max(p.get("by", iy0 + 96), gy + 4 - ph - 56 - bh2)
            bc = it.get("boxc", WHITE)
            _pixbox(d, xs[i] - bw / 2, by0, xs[i] + bw / 2, by0 + bh2, bc, ink, step=6, shadow=ink, sh=6)
            tc = _on(bc)
            nm = it["name"]
            d.text(P(xs[i], by0 + 30), nm, font=fit(d, nm, "Poppins-Bold.ttf", 22, bw - 30), fill=mix(tc, bc, .2), anchor="mm")
            pt = tk(it["price"]); d.text(P(xs[i], by0 + 68), pt, font=fit(d, pt, "Poppins-Bold.ttf", 36, bw - 30), fill=tc, anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = fit(d, rt, "Poppins-Medium.ttf", 17, bw - 40); rw = d.textlength(rt, font=rfo) / S
                strike(d, xs[i] - rw / 2, by0 + 88, rt, rfo, tc)
            # pixel down arrow towards the product
            ax, ay = xs[i], by0 + bh2 + 14
            for k in range(4):
                d.rectangle(P(ax - (4 - k) * 6, ay + k * 6, ax + (4 - k) * 6, ay + (k + 1) * 6), fill=it.get("arrow", ink))
            # player label on the ground
            lab = f"P{i + 1}"
            d.text(P(xs[i], gy + 58), lab, font=f("Poppins-Bold.ttf", 26), fill=WHITE, anchor="mm")
    else:
        cx = p.get("pcx", 360)
        # coins arc
        for (x, y) in p.get("coins", []):
            _bitmap(d, COIN, x, y, 6, [p.get("coin", (255, 200, 40)), mix(p.get("coin", (255, 200, 40)), ink, .3)])
        _stand(img, p["img"], cx, gy + p.get("sink", 4), p.get("maxw", 480), p.get("maxh", 520))
        d = ImageDraw.Draw(img)
        bx = p.get("bx", 690); by = p.get("by", iy0 + 70)
        _score(d, bx, by, p.get("bw", 300), 200, p.get("scorec", WHITE), ink, ink, p["price"], p.get("regular"), label=p.get("plabel", "PRICE"))
        if p.get("chip"):
            qx, qy, qw, qh = bx + p.get("qdx", 30), by + 236, p.get("qw", 240), 150
            qc = p.get("chipc", acc)
            _pixbox(d, qx, qy, qx + qw, qy + qh, qc, ink, step=8, shadow=ink, sh=8)
            for (rx, ry) in ((qx + 18, qy + 18), (qx + qw - 26, qy + 18), (qx + 18, qy + qh - 26), (qx + qw - 26, qy + qh - 26)):
                d.rectangle(P(rx, ry, rx + 8, ry + 8), fill=mix(qc, ink, .35))
            tc = _on(qc)
            d.text(P(qx + qw / 2, qy + qh / 2 - 18), p["chip"][0], font=fit(d, p["chip"][0], "Poppins-Bold.ttf", 44, qw - 50), fill=tc, anchor="mm")
            d.text(P(qx + qw / 2, qy + qh / 2 + 30), p["chip"][1], font=fit(d, p["chip"][1], "Poppins-Bold.ttf", 24, qw - 50), fill=tc, anchor="mm")
        # start button
        st = p.get("start", "ORDER NOW"); sf = f("Poppins-Bold.ttf", 22); stw = d.textlength(st, font=sf) / S
        bx1 = ix1 - 26; bx0 = bx1 - stw - 76; byy = gy - 76
        _pixbox(d, bx0, byy, bx1, byy + 52, p.get("startc", (240, 70, 90)), ink, step=6, shadow=ink, sh=6)
        tcol = _on(p.get("startc", (240, 70, 90)))
        tx = bx0 + 24
        d.polygon(P(tx, byy + 16, tx, byy + 36, tx + 16, byy + 26), fill=tcol)
        d.text(P(tx + 28, byy + 27), st, font=sf, fill=tcol, anchor="lm")
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BT: echo type poster ----------------
def _echo_layer(word, y0, rows, size, solid_row, line, solid, maxw):
    """Draw the echo word on its own transparent layer so outline rows stay hollow."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    ft = fit(d, word, "Poppins-Bold.ttf", size, maxw)
    bb = d.textbbox((0, 0), word, font=ft)
    capw = (bb[2] - bb[0]) / S; caph = (bb[3] - bb[1]) / S
    step = caph * 1.08
    sw = max(2, int(3.4 * S))
    for r in range(rows):
        y = y0 + r * step; x = (W0 - capw) / 2 - bb[0] / S
        if r == solid_row:
            d.text(P(x, y - bb[1] / S), word, font=ft, fill=solid + (255,))
        else:
            O = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(O)
            od.text(P(x, y - bb[1] / S), word, font=ft, fill=line + (255,), stroke_width=sw, stroke_fill=line + (255,))
            inner = Image.new("L", (W, H), 0); ImageDraw.Draw(inner).text(P(x, y - bb[1] / S), word, font=ft, fill=255)
            a = O.getchannel("A"); a = Image.composite(Image.new("L", (W, H), 0), a, inner); O.putalpha(a)
            L.alpha_composite(O)
    return L, y0 + rows * step


def template_bt(p):
    bg = p.get("bg", (255, 120, 80)); ink = p.get("ink", (30, 24, 40)); acc = p.get("acc", (255, 230, 90))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", _on(bg)), p.get("h2c", acc), W0 - 100, size=56)
    L, _ = _echo_layer(p["word"], p.get("wy", top + 34), p.get("rows", 4), p.get("wsize", 330), p.get("solid_row", 3),
                       p.get("line", mix(bg, WHITE, .45)), p.get("solid", acc), p.get("wmaxw", W0 - 70))
    img.alpha_composite(L); d = ImageDraw.Draw(img)
    floor_y = p.get("floor_y", CY - 70)
    fl = p.get("floor", mix(bg, ink, .22))
    items = p.get("items")
    if items:
        n = len(items); xs = p.get("xs", [W0 * (i + 1) / (n + 1) for i in range(n)])
        for i, it in enumerate(items):
            fw = it.get("fw", 120)
            d.ellipse(P(xs[i] - fw, floor_y - 16, xs[i] + fw, floor_y + 16), fill=fl)
            _stand(img, it["img"], xs[i] + it.get("dx", 0), floor_y + 6, it.get("mw", 260), it.get("mh", 400))
            d = ImageDraw.Draw(img)
        for i, it in enumerate(items):
            nm = it["name"]; pt = tk(it["price"])
            nf = fit(d, nm, "Poppins-Bold.ttf", 22, 290); pf = f("Poppins-Bold.ttf", 30)
            w = max(d.textlength(nm, font=nf), d.textlength(pt, font=pf)) / S + 44
            y0 = p.get("pill_y", floor_y + 24)
            d.rounded_rectangle(P(xs[i] - w / 2 + 6, y0 + 7, xs[i] + w / 2 + 6, y0 + 89), radius=20 * S, fill=ink)
            d.rounded_rectangle(P(xs[i] - w / 2, y0, xs[i] + w / 2, y0 + 82), radius=20 * S, fill=it.get("pillc", WHITE))
            d.text(P(xs[i], y0 + 24), nm, font=nf, fill=ink, anchor="mm")
            d.text(P(xs[i], y0 + 57), pt, font=pf, fill=it.get("pricec", p.get("pricec", ink)), anchor="mm")
        if p.get("chip"):
            _round_sticker(img, p.get("sx", 940), p.get("sy", top + 60), p.get("sr", 96), p.get("chipc", WHITE), ink, p["chip"], ang=p.get("sang", 10), sizes=(32, 19))
    else:
        cx = p.get("pcx", 540); fw = p.get("fw", 230)
        d.ellipse(P(cx - fw, floor_y - 26, cx + fw, floor_y + 26), fill=fl)
        _stand(img, p["img"], cx, floor_y + p.get("sink", 8), p.get("maxw", 520), p.get("maxh", 600))
        # tilted price label
        lw, lh = p.get("lw", 300), 176
        pad = 30
        Lp = Image.new("RGBA", P(lw + 2 * pad + 12, lh + 2 * pad + 12), (0, 0, 0, 0)); ld = ImageDraw.Draw(Lp)
        pc = p.get("pricec", WHITE)
        ld.rounded_rectangle(P(pad + 10, pad + 12, pad + lw + 10, pad + lh + 12), radius=22 * S, fill=ink)
        ld.rounded_rectangle(P(pad, pad, pad + lw, pad + lh), radius=22 * S, fill=pc)
        ld.rounded_rectangle(P(pad, pad, pad + lw, pad + 46), radius=22 * S, fill=p.get("bandc", ink))
        ld.rectangle(P(pad, pad + 24, pad + lw, pad + 46), fill=p.get("bandc", ink))
        ld.text(P(pad + lw / 2, pad + 24), p.get("plabel", "ONLY"), font=f("Poppins-Bold.ttf", 21), fill=_on(p.get("bandc", ink)), anchor="mm")
        reg = p.get("regular") and p["regular"] > p["price"]
        pt = tk(p["price"]); tc = _on(pc) if pc != WHITE else ink
        ld.text(P(pad + lw / 2, pad + (90 if reg else 110)), pt, font=fit(ld, pt, "Poppins-Bold.ttf", 54, lw - 36), fill=p.get("ptext", tc), anchor="mm")
        if reg:
            rt = "Regular " + tk(p["regular"]); rfo = fit(ld, rt, "Poppins-Medium.ttf", 20, lw - 50); rw = ld.textlength(rt, font=rfo) / S
            strike(ld, pad + lw / 2 - rw / 2, pad + 130, rt, rfo, tc)
        Lp = Lp.rotate(p.get("pang", -7), expand=True, resample=Image.BICUBIC)
        _paste_c(img, Lp, p.get("prx", 210), p.get("pry", 760))
        if p.get("chip"):
            _round_sticker(img, p.get("sx", 880), p.get("sy", 470), p.get("sr", 100), p.get("chipc", WHITE), ink, p["chip"], ang=p.get("sang", 9), sizes=(34, 20))
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", ink), CY)
    return rf.finish(img, p["out"])


TEMPLATES35 = {"BS": template_bs, "BT": template_bt}
