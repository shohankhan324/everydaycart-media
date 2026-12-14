"""Style set 39 (added 14 Dec 2026):
CA postage stamp poster (airmail striped frame round the canvas, the product on a big perforated postage stamp with a
coloured inner panel, a name strip in the stamp's bottom margin, the price inside a round postmark with wavy cancel
lines, one spec on a small tilted stamp; collection mode stands three stamps side by side, each with a price pill),
CB gift tag poster (solid headline band like a box lid, wrapping paper below with a flat dot pattern and a vertical
ribbon with a bow, the product on a big kraft style hang tag tied to the bow with string, the price on a round tag
hanging from the bow, one spec on a small label).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _tagpill
from render_styles23 import _card
from render_styles31 import _headline
from render_styles37 import _put_c, _price_text, _lum
from render_styles38 import _shadow_rr, _spec_tile, _bez

WHITE = (255, 255, 255)
AIR = [(214, 58, 64), (255, 255, 255), (40, 82, 170), (255, 255, 255)]


# ---------------- shared ----------------
def _perf_mask(w, h, step=30, hr=9):
    """L-mode mask (canvas units w x h, at S scale) of a stamp with perforated edges."""
    m = Image.new("L", P(w, h), 0); d = ImageDraw.Draw(m)
    d.rectangle(P(0, 0, w, h), fill=255)
    nx = max(3, round(w / step)); ny = max(3, round(h / step))
    for i in range(nx):
        x = (i + .5) * w / nx
        for y in (0, h): d.ellipse(P(x - hr, y - hr, x + hr, y + hr), fill=0)
    for j in range(ny):
        y = (j + .5) * h / ny
        for x in (0, w): d.ellipse(P(x - hr, y - hr, x + hr, y + hr), fill=0)
    return m


def _paste_mask(img, mask, col, x, y):
    lay = Image.new("RGBA", mask.size, col + (255,))
    lay.putalpha(mask)
    img.alpha_composite(lay, (int(x * S), int(y * S)))


def _stamp(img, x0, y0, w, h, panel, ink, prod=None, name=None, mw=None, mh=None, pdy=0, bottom=74, paper=WHITE,
           off=(12, 14), namec=None):
    """Perforated stamp with flat offset shadow; returns the panel box."""
    m = _perf_mask(w, h)
    _paste_mask(img, m, ink, x0 + off[0], y0 + off[1])
    _paste_mask(img, m, paper, x0, y0)
    d = ImageDraw.Draw(img)
    mg = 28
    px0, py0, px1, py1 = x0 + mg, y0 + mg, x0 + w - mg, y0 + h - bottom
    d.rectangle(P(px0, py0, px1, py1), fill=panel)
    d.rectangle(P(px0 + 10, py0 + 10, px1 - 10, py1 - 10), outline=mix(panel, WHITE, .45), width=int(3 * S))
    cx, cy = (px0 + px1) / 2, (py0 + py1) / 2
    r = min(px1 - px0, py1 - py0) * .40
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=mix(panel, WHITE, .28))
    if prod is not None:
        _put_c(img, prod, cx, cy + pdy, mw or (px1 - px0) * .84, mh or (py1 - py0) * .84)
        d = ImageDraw.Draw(img)
    if name:
        ny = (py1 + y0 + h) / 2
        d.text(P(cx, ny), name, font=fit(d, name, "Poppins-Bold.ttf", 30, w - 70), fill=namec or ink, anchor="mm")
    return (px0, py0, px1, py1)


def _airmail(d, w=16, seg=46):
    """Diagonal red, white and blue airmail stripes round the canvas edge."""
    k = 0
    for x in range(-seg, W0 + seg, seg):
        c = AIR[k % 4]; k += 1
        for (ya, yb) in ((0, w), (H0 - w, H0)):
            d.polygon(P(x, yb, x + seg, yb, x + seg + w, ya, x + w, ya), fill=c)
    k = 0
    for y in range(-seg, H0 + seg, seg):
        c = AIR[k % 4]; k += 1
        for (xa, xb) in ((0, w), (W0 - w, W0)):
            d.polygon(P(xa, y + w, xa, y + seg + w, xb, y + seg, xb, y), fill=c)


def _postmark(d, cx, cy, r, col, ink, price, regular, waves=True):
    if waves:
        for k in range(5):
            yy = cy - r * .5 + k * r * .25
            pts = []
            for x in range(int(cx), W0 + 20, 6):
                pts += [x, yy + 7 * math.sin((x - cx) / 16)]
            d.line(P(*pts), fill=ink, width=int(4 * S))
    d.ellipse(P(cx - r + 10, cy - r + 12, cx + r + 10, cy + r + 12), fill=ink)
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=col, outline=ink, width=int(5 * S))
    ri = r * .86
    d.ellipse(P(cx - ri, cy - ri, cx + ri, cy + ri), outline=_on(col) if _lum(col) < 140 else ink, width=int(3 * S))
    rc = r * .74
    d.ellipse(P(cx - rc, cy - rc, cx + rc, cy + rc), fill=WHITE)
    # small ticks between the rings, like a dated cancel
    for a in range(0, 360, 30):
        t = math.radians(a); r0, r1 = r * .77, r * .83
        d.line(P(cx + r0 * math.cos(t), cy + r0 * math.sin(t), cx + r1 * math.cos(t), cy + r1 * math.sin(t)),
               fill=ink, width=int(3 * S))
    _price_text(d, cx, cy, rc * .96, price, regular, ink, col if _lum(col) < 160 else ink)


def _mini_stamp(img, cx, cy, w, h, col, ink, lines, ang=-6):
    pad = 40
    L = Image.new("RGBA", P(w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    m = _perf_mask(w, h, step=26, hr=7)
    _paste_mask(L, m, ink, pad + 8, pad + 10)
    _paste_mask(L, m, WHITE, pad, pad)
    d = ImageDraw.Draw(L)
    d.rectangle(P(pad + 16, pad + 16, pad + w - 16, pad + h - 16), fill=col)
    tc = _on(col)
    d.text(P(pad + w / 2, pad + h * .42), lines[0], font=fit(d, lines[0], "Poppins-Bold.ttf", h * .3, w - 50), fill=tc, anchor="mm")
    d.text(P(pad + w / 2, pad + h * .72), lines[1], font=fit(d, lines[1], "Poppins-Bold.ttf", h * .15, w - 50), fill=tc, anchor="mm")
    L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(cx * S - L.width / 2), int(cy * S - L.height / 2)))


# ---------------- Template CA: postage stamp poster ----------------
def template_ca(p):
    bg = p.get("bg", (250, 240, 224)); ink = p.get("ink", (30, 30, 44)); acc = p.get("acc", (214, 58, 64))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    _airmail(d)
    logo_chip(img, 40, 32, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 40, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 50, 110, p.get("h1c", ink), p.get("h2c", acc), W0 - 100, size=56)
    items = p.get("items")
    if items:
        n = len(items); sw = p.get("sw", 296); gap = p.get("gap", 34)
        xs = [W0 / 2 + (i - (n - 1) / 2) * (sw + gap) for i in range(n)]
        y0 = top + p.get("tdy", 36); y1 = CY - p.get("tbot", 120)
        for i, it in enumerate(items):
            x = xs[i]
            _stamp(img, x - sw / 2, y0, sw, y1 - y0, it.get("panel", acc), ink, it["img"], it["name"],
                   it.get("mw"), it.get("mh"), it.get("pdy", 0), bottom=82)
            d = ImageDraw.Draw(img)
            pt = it.get("pre", "") + tk(it["price"]); pf = f("Poppins-Bold.ttf", 33 if not it.get("pre") else 29); pw = d.textlength(pt, font=pf) / S
            py = y1 + 26; pc = it.get("pillc", it.get("panel", acc))
            d.rounded_rectangle(P(x - pw / 2 - 26 + 6, py - 28 + 7, x + pw / 2 + 26 + 6, py + 28 + 7), radius=28 * S, fill=ink)
            d.rounded_rectangle(P(x - pw / 2 - 26, py - 28, x + pw / 2 + 26, py + 28), radius=28 * S, fill=pc, outline=ink, width=int(3 * S))
            d.text(P(x, py), pt, font=pf, fill=_on(pc), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
                rx, ry = x - rw / 2, py + 40
                d.rounded_rectangle(P(rx - 12, ry - 5, rx + rw + 12, ry + 27), radius=13 * S, fill=WHITE)
                strike(d, rx, ry, rt, rfo, mix(ink, WHITE, .3))
    else:
        x0 = p.get("sx", 50); sw = p.get("sw", 580); y0 = top + p.get("tdy", 34); y1 = CY - p.get("tbot", 46)
        _stamp(img, x0, y0, sw, y1 - y0, p.get("panel", acc), ink, p["img"], p.get("sname"),
               p.get("maxw"), p.get("maxh"), p.get("pdy", 0), bottom=86, namec=p.get("namec"))
        d = ImageDraw.Draw(img)
        px = p.get("prx", 856); py = p.get("pry", y0 + 190); pr_ = p.get("pr", 162)
        _postmark(d, px, py, pr_, p.get("pricec", acc), ink, p["price"], p.get("regular"))
        if p.get("chip"):
            _mini_stamp(img, px, p.get("qy", py + pr_ + 190), p.get("qw", 290), p.get("qh", 190), p.get("chipc", ink), ink,
                        p["chip"], p.get("qang", -6))
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template CB: gift tag poster ----------------
def _loop_pts(cx, cy, dirn, rx, ry, rot):
    pts = []; t0 = math.radians(rot * dirn)
    for k in range(48):
        a = 2 * math.pi * k / 48
        ex, ey = rx * math.cos(a) + dirn * rx * .92, ry * math.sin(a)
        pts += [cx + ex * math.cos(t0) - ey * math.sin(t0), cy + ex * math.sin(t0) + ey * math.cos(t0)]
    return pts


def _bow(d, cx, cy, col, ink, s=1.0):
    dark = mix(col, ink, .25)
    for dirn in (-1, 1):  # tails
        d.polygon(P(cx, cy, cx + dirn * 34 * s, cy + 120 * s, cx + dirn * 74 * s, cy + 104 * s, cx + dirn * 18 * s, cy - 4),
                  fill=dark, outline=ink, width=int(4 * S))
    for dirn in (-1, 1):  # loops
        d.polygon(P(*_loop_pts(cx, cy, dirn, 66 * s, 40 * s, -22)), fill=col, outline=ink, width=int(4 * S))
        d.polygon(P(*_loop_pts(cx + dirn * 14 * s, cy, dirn, 34 * s, 16 * s, -22)), fill=dark)
    d.rounded_rectangle(P(cx - 26 * s, cy - 26 * s, cx + 26 * s, cy + 26 * s), radius=12 * S, fill=col, outline=ink, width=int(4 * S))


def _string(d, a, c, b, ink, w=5):
    pts = _bez(a, c, b, 60)
    d.line(P(*[v for q in pts for v in q]), fill=ink, width=int(w * S), joint="curve")


def template_cb(p):
    paper = p.get("paper", (236, 72, 96)); ink = p.get("ink", (34, 24, 40)); acc = p.get("acc", (255, 206, 84))
    band = p.get("band", ink); rib = p.get("ribbon", (255, 206, 84)); CY = p.get("card_y", 1010)
    BH = p.get("band_h", 262)
    img = Image.new("RGBA", (W, H), paper + (255,)); d = ImageDraw.Draw(img)
    dot = mix(paper, p.get("dotc", WHITE), p.get("dotamt", .22))
    for j, y in enumerate(range(BH + 30, CY + 40, 64)):
        for x in range(30 + (j % 2) * 32, W0, 64):
            d.ellipse(P(x - 7, y - 7, x + 7, y + 7), fill=dot)
    rx = p.get("rx", 872); rw = p.get("rw", 74)
    d.rectangle(P(rx - rw / 2, BH, rx + rw / 2, CY + 40), fill=rib)
    d.line(P(rx - rw / 2, BH, rx - rw / 2, CY + 40), fill=ink, width=int(4 * S))
    d.line(P(rx + rw / 2, BH, rx + rw / 2, CY + 40), fill=ink, width=int(4 * S))
    d.rectangle(P(0, 0, W0, BH), fill=band)
    d.line(P(0, BH, W0, BH), fill=ink, width=int(5 * S))
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", acc), _on(p.get("tagc", acc)), size=20)
    _headline(d, p, 48, 104, p.get("h1c", WHITE), p.get("h2c", acc), W0 - 100, size=56)
    bx, by = rx, BH + p.get("bow_dy", 92)
    # big hang tag
    x0 = p.get("tx", 52); x1 = x0 + p.get("tw", 590); y0 = BH + p.get("tdy", 58); y1 = CY - p.get("tbot", 40)
    cxt = (x0 + x1) / 2; cut = 86
    shape = lambda o: [x0 + o[0], y0 + cut + o[1], x0 + cut + o[0], y0 + o[1], x1 - cut + o[0], y0 + o[1],
                       x1 + o[0], y0 + cut + o[1], x1 + o[0], y1 + o[1], x0 + o[0], y1 + o[1]]
    tagc = p.get("tagcol", (222, 186, 140))
    d.polygon(P(*shape((12, 14))), fill=ink)
    d.polygon(P(*shape((0, 0))), fill=tagc, outline=ink, width=int(5 * S))
    ey = y0 + 58
    fx0, fy0, fx1, fy1 = x0 + 28, y0 + 110, x1 - 28, y1 - 28
    face = p.get("face", WHITE)
    d.rounded_rectangle(P(fx0, fy0, fx1, fy1), radius=26 * S, fill=face)
    d.rounded_rectangle(P(fx0 + 12, fy0 + 12, fx1 - 12, fy1 - 12), radius=20 * S, outline=mix(face, tagc, .6), width=int(3 * S))
    cx, cy = cxt, (fy0 + fy1) / 2
    dr = min(fx1 - fx0, fy1 - fy0) * .40
    d.ellipse(P(cx - dr, cy - dr, cx + dr, cy + dr), fill=mix(face, p.get("disc", rib), .22))
    _put_c(img, p["img"], cx + p.get("pdx", 0), cy + p.get("pdy", 0), p.get("maxw", fx1 - fx0 - 70), p.get("maxh", fy1 - fy0 - 70))
    d = ImageDraw.Draw(img)
    # eyelet + string to the bow
    d.ellipse(P(cxt - 26, ey - 26, cxt + 26, ey + 26), fill=mix(tagc, WHITE, .5), outline=ink, width=int(4 * S))
    d.ellipse(P(cxt - 12, ey - 12, cxt + 12, ey + 12), fill=paper, outline=ink, width=int(3 * S))
    _string(d, (cxt, ey - 4), ((cxt + bx) / 2, ey - 120), (bx - 10, by + 6), ink)
    # price tag hanging from the bow
    pr_ = p.get("pr", 150); pcy = p.get("pry", by + 290)
    _string(d, (bx + 8, by + 10), (bx + 40, (by + pcy) / 2), (bx, pcy - pr_ + 34), ink)
    pc = p.get("pricec", acc)
    d.ellipse(P(bx - pr_ + 10, pcy - pr_ + 12, bx + pr_ + 10, pcy + pr_ + 12), fill=ink)
    d.ellipse(P(bx - pr_, pcy - pr_, bx + pr_, pcy + pr_), fill=pc, outline=ink, width=int(5 * S))
    d.ellipse(P(bx - 13, pcy - pr_ + 20, bx + 13, pcy - pr_ + 46), fill=paper, outline=ink, width=int(3 * S))
    rc = pr_ * .74
    d.ellipse(P(bx - rc, pcy - rc + 14, bx + rc, pcy + rc + 14), fill=WHITE)
    _price_text(d, bx, pcy + 14, rc * .96, p["price"], p.get("regular"), ink, pc if _lum(pc) < 160 else ink)
    _bow(d, bx, by, rib, ink)
    if p.get("chip"):
        _spec_tile(d, bx, p.get("qy", pcy + pr_ + 120), p.get("qw", 280), p.get("qh", 140), p.get("chipc", WHITE), ink, p["chip"])
    d = ImageDraw.Draw(img)
    _card(d, p, paper, ink, p.get("cardacc", band), CY)
    return rf.finish(img, p["out"])


TEMPLATES39 = {"CA": template_ca, "CB": template_cb}
