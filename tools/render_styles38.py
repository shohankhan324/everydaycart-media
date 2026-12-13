"""Style set 38 (added 13 Dec 2026):
BY terrazzo tile poster (light or rich colour scattered with flat terrazzo chips, the product on a big rounded tile with a
coloured rim, a thick ink outline and a solid offset shadow, the price on a round coaster with a dashed inner ring, one
spec on a small offset tile; collection mode stands three tiles side by side, each with its product, name and a price
pill on its lower edge),
BZ city map pin poster (solid headline band, a flat street map below with parks, a river and streets, the product
inside a big map pin with an ink outline and offset shadow, a dashed route from the pin to a price callout label, one
spec on a round marker, a small flat compass).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math, random
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _tagpill
from render_styles23 import _card
from render_styles31 import _headline
from render_styles37 import _put_c, _price_text, _lum

WHITE = (255, 255, 255)


def _shadow_rr(d, box, r, fill, ink, w=5, off=(11, 13)):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(P(x0 + off[0], y0 + off[1], x1 + off[0], y1 + off[1]), radius=r * S, fill=ink)
    d.rounded_rectangle(P(x0, y0, x1, y1), radius=r * S, fill=fill, outline=ink, width=int(w * S))


def _spec_tile(d, cx, cy, w, h, col, ink, lines):
    _shadow_rr(d, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 26, col, ink, 4, (9, 10))
    tc = _on(col)
    d.text(P(cx, cy - h * .12), lines[0], font=fit(d, lines[0], "Poppins-Bold.ttf", h * .36, w - 36), fill=tc, anchor="mm")
    d.text(P(cx, cy + h * .25), lines[1], font=fit(d, lines[1], "Poppins-Bold.ttf", h * .17, w - 36), fill=tc, anchor="mm")


# ---------------- Template BY: terrazzo tile poster ----------------
CHIPS = [(240, 110, 150), (110, 170, 240), (255, 196, 70), (90, 190, 160), (150, 120, 220)]


def _terrazzo(d, bg, y0, y1, seed, cols, n=150, amt=.5, avoid=()):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(-10, W0 + 10), rnd.uniform(y0, y1)
        if any(a[0] < x < a[2] and a[1] < y < a[3] for a in avoid): continue
        r = rnd.choice((5, 6, 7, 8, 9, 10, 12, 14, 17)); k = rnd.randint(5, 7)
        angs = sorted(rnd.uniform(0, 2 * math.pi) for _ in range(k))
        pts = []
        for a in angs:
            rr = r * rnd.uniform(.6, 1.0); pts += [x + rr * math.cos(a), y + rr * math.sin(a)]
        d.polygon(P(*pts), fill=mix(bg, rnd.choice(cols), amt))


def _coaster(d, cx, cy, r, col, ink, price, regular):
    d.ellipse(P(cx - r + 11, cy - r + 13, cx + r + 11, cy + r + 13), fill=ink)
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=col, outline=ink, width=int(5 * S))
    rd = r * .89
    for k in range(24):
        a0 = k * 15
        d.arc(P(cx - rd, cy - rd, cx + rd, cy + rd), a0, a0 + 8, fill=WHITE, width=int(3 * S))
    rc = r * .76
    d.ellipse(P(cx - rc, cy - rc, cx + rc, cy + rc), fill=WHITE)
    _price_text(d, cx, cy, rc * .96, price, regular, ink, col if _lum(col) < 200 else ink)


def template_by(p):
    bg = p.get("bg", (252, 226, 220)); ink = p.get("ink", (30, 28, 40)); acc = p.get("acc", (240, 110, 150))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    _terrazzo(d, bg, 0, CY - 6, p.get("seed", 4), p.get("chips", CHIPS), p.get("nchips", 170), p.get("chipamt", .5),
              avoid=[(30, 18, 1050, 238)])
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", ink), p.get("h2c", acc), W0 - 100, size=56)
    rim = p.get("rim", acc); face = p.get("face", WHITE)
    items = p.get("items")
    if items:
        n = len(items); tw = p.get("tw", 300); gap = p.get("gap", 30)
        xs = [W0 / 2 + (i - (n - 1) / 2) * (tw + gap) for i in range(n)]
        y0 = top + p.get("tdy", 40); y1 = CY - p.get("tbot", 112)
        for i, it in enumerate(items):
            x = xs[i]; c = it.get("rim", rim)
            _shadow_rr(d, (x - tw / 2, y0, x + tw / 2, y1), 40, c, ink, 5)
            d.rounded_rectangle(P(x - tw / 2 + 18, y0 + 18, x + tw / 2 - 18, y1 - 18), radius=26 * S, fill=face)
            dr = tw * .36; dcy = y0 + (y1 - y0) * .42
            d.ellipse(P(x - dr, dcy - dr, x + dr, dcy + dr), fill=mix(face, c, .2))
            _put_c(img, it["img"], x, dcy + it.get("pdy", 0), it.get("mw", tw * .8), it.get("mh", (y1 - y0) * .6)); d = ImageDraw.Draw(img)
            ny = y1 - 78
            d.text(P(x, ny), it["name"], font=fit(d, it["name"], "Poppins-Bold.ttf", 25, tw - 50), fill=ink, anchor="mm")
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 33); pw = d.textlength(pt, font=pf) / S
            py = y1
            d.rounded_rectangle(P(x - pw / 2 - 26 + 6, py - 28 + 7, x + pw / 2 + 26 + 6, py + 28 + 7), radius=28 * S, fill=ink)
            d.rounded_rectangle(P(x - pw / 2 - 26, py - 28, x + pw / 2 + 26, py + 28), radius=28 * S, fill=it.get("pillc", c), outline=ink, width=int(3 * S))
            d.text(P(x, py), pt, font=pf, fill=_on(it.get("pillc", c)), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
                rx, ry = x - rw / 2, py + 44
                d.rounded_rectangle(P(rx - 12, ry - 5, rx + rw + 12, ry + 27), radius=13 * S, fill=WHITE)
                strike(d, rx, ry, rt, rfo, mix(ink, WHITE, .3))
    else:
        x0 = p.get("tx", 56); tw = p.get("tw", 560); y0 = top + p.get("tdy", 36); y1 = CY - p.get("tbot", 44)
        _shadow_rr(d, (x0, y0, x0 + tw, y1), 48, rim, ink, 5)
        d.rounded_rectangle(P(x0 + 24, y0 + 24, x0 + tw - 24, y1 - 24), radius=32 * S, fill=face)
        cx = x0 + tw / 2; cy = (y0 + y1) / 2 + p.get("dy", 0); dr = p.get("dr", tw * .38)
        d.ellipse(P(cx - dr, cy - dr, cx + dr, cy + dr), fill=mix(face, rim, .18))
        _put_c(img, p["img"], cx + p.get("pdx", 0), cy + p.get("pdy", 0), p.get("maxw", tw - 110), p.get("maxh", y1 - y0 - 110))
        d = ImageDraw.Draw(img)
        px = p.get("prx", 846); py = p.get("pry", y0 + 236); pr_ = p.get("pr", 158)
        _coaster(d, px, py, pr_, p.get("pricec", acc), ink, p["price"], p.get("regular"))
        if p.get("chip"):
            _spec_tile(d, px, p.get("qy", py + pr_ + 158), p.get("qw", 300), p.get("qh", 150), p.get("chipc", ink), ink, p["chip"])
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BZ: city map pin poster ----------------
def _bez(a, c, b, n=80):
    return [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * b[0],
             (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * b[1]) for t in [i / n for i in range(n + 1)]]


def _map(d, land, y0, y1, p):
    park = p.get("park", mix(land, (90, 190, 120), .3)); water = p.get("water", mix(land, (90, 160, 240), .35))
    street = p.get("street", WHITE); casing = p.get("casing", mix(land, (0, 0, 0), .08))
    for (a, b, c, e) in p.get("parks", [(40, 640, 250, 840), (600, 300, 860, 420), (880, 880, 1060, 1000)]):
        d.rounded_rectangle(P(a, b, c, e), radius=26 * S, fill=park)
        rnd = random.Random(a + b)
        for _ in range(4):
            tx, ty = rnd.uniform(a + 24, c - 24), rnd.uniform(b + 24, e - 24)
            d.ellipse(P(tx - 13, ty - 13, tx + 13, ty + 13), fill=mix(park, (40, 120, 70), .25))
    riv = [(x, p.get("river_y", 760) + 60 * math.sin(x / 190)) for x in range(-40, W0 + 60, 10)]
    poly = [v for (x, y) in riv for v in (x, y - 34)] + [v for (x, y) in reversed(riv) for v in (x, y + 34)]
    d.polygon(P(*poly), fill=water)
    for xx in p.get("vstreets", [150, 540, 790, 1000]):
        d.line(P(xx, y0, xx, y1), fill=casing, width=int(32 * S))
    for yy in p.get("hstreets", [420, 640, 920]):
        d.line(P(0, yy, W0, yy), fill=casing, width=int(32 * S))
    av = p.get("avenue", (0, 1000, W0, 380))
    d.line(P(*av), fill=casing, width=int(46 * S))
    for xx in p.get("vstreets", [150, 540, 790, 1000]):
        d.line(P(xx, y0, xx, y1), fill=street, width=int(24 * S))
    for yy in p.get("hstreets", [420, 640, 920]):
        d.line(P(0, yy, W0, yy), fill=street, width=int(24 * S))
    d.line(P(*av), fill=street, width=int(38 * S))
    mx0, my0, mx1, my1 = av; L = math.hypot(mx1 - mx0, my1 - my0)
    for k in range(0, int(L), 46):
        t0, t1 = k / L, min(1, (k + 22) / L)
        d.line(P(mx0 + (mx1 - mx0) * t0, my0 + (my1 - my0) * t0, mx0 + (mx1 - mx0) * t1, my0 + (my1 - my0) * t1),
               fill=p.get("dash", mix(street, (255, 196, 70), .7)), width=int(4 * S))


def _teardrop(cx, cy, R, tip):
    dist = tip - cy; th = math.acos(R / dist)
    return [cx - R * math.sin(th), cy + R * math.cos(th), cx, tip, cx + R * math.sin(th), cy + R * math.cos(th)]


def _pin(d, cx, cy, R, col, ink, tip_k=1.55):
    tip = cy + R * tip_k
    for (ox, oy, rr, c, tp) in [(12, 14, R + 5, ink, tip + 8), (0, 0, R + 5, ink, tip + 8), (0, 0, R, col, tip)]:
        d.ellipse(P(cx + ox - rr, cy + oy - rr, cx + ox + rr, cy + oy + rr), fill=c)
        pts = _teardrop(cx + ox, cy + oy, rr, tp + oy)
        d.polygon(P(*pts), fill=c)
    return tip + 8


def _callout(d, cx, cy, w, h, col, ink, price, regular, label="PRICE"):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    tipy = y1 + 44
    d.polygon(P(cx - 30 + 11, y1 - 4 + 13, cx + 30 + 11, y1 - 4 + 13, cx + 11, tipy + 13), fill=ink)
    _shadow_rr(d, (x0, y0, x1, y1), 26, WHITE, ink, 5)
    d.polygon(P(cx - 30, y1 - 4, cx + 30, y1 - 4, cx, tipy), fill=WHITE)
    d.line(P(cx - 34, y1 - 1, cx, tipy + 4, cx + 34, y1 - 1), fill=ink, width=int(5 * S), joint="curve")
    d.rounded_rectangle(P(x0 + 14, y0 + 14, x1 - 14, y0 + 62), radius=16 * S, fill=col)
    d.text(P(cx, y0 + 38), label, font=f("Poppins-Bold.ttf", 24), fill=_on(col), anchor="mm")
    reg = regular and regular > price
    pt = tk(price)
    d.text(P(cx, y0 + 62 + (h - 62) * (.38 if reg else .5)), pt, font=fit(d, pt, "Poppins-Bold.ttf", 64, w - 48), fill=ink, anchor="mm")
    if reg:
        rt = "Regular " + tk(regular); rfo = f("Poppins-Medium.ttf", 22); rw = d.textlength(rt, font=rfo) / S
        strike(d, cx - rw / 2, y1 - 46, rt, rfo, mix(ink, WHITE, .35))
    return tipy


def _compass(d, cx, cy, r, ink, col, bgc, nc=None):
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=bgc, outline=ink, width=int(3 * S))
    d.polygon(P(cx, cy - r * .78, cx + r * .24, cy, cx - r * .24, cy), fill=col)
    d.polygon(P(cx, cy + r * .78, cx + r * .24, cy, cx - r * .24, cy), fill=ink)
    d.text(P(cx, cy - r - 18), "N", font=f("Poppins-Bold.ttf", 22), fill=nc or ink, anchor="mm")


def template_bz(p):
    land = p.get("land", (238, 234, 222)); ink = p.get("ink", (24, 28, 44)); acc = p.get("acc", (255, 206, 84))
    band = p.get("band", (24, 40, 84)); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), land + (255,)); d = ImageDraw.Draw(img)
    BH = p.get("band_h", 262)
    _map(d, land, BH, CY + 40, p)
    d.rectangle(P(0, 0, W0, BH), fill=band)
    d.line(P(0, BH, W0, BH), fill=ink, width=int(5 * S))
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", acc), _on(p.get("tagc", acc)), size=20)
    _headline(d, p, 48, 104, p.get("h1c", WHITE), p.get("h2c", acc), W0 - 100, size=56)
    cx, cy, R = p.get("pcx", 370), p.get("pcy", BH + 268), p.get("R", 218)
    pinc = p.get("pinc", (236, 84, 64))
    # route first so the pin and callout sit on top of it
    ox, oy = p.get("prx", 848), p.get("pry", 470)
    tip = cy + R * 1.55 + 8
    end = (ox, oy + p.get("ph", 236) / 2 + 52)
    pts = _bez((cx, tip), p.get("ctrl", (640, tip + 40)), end)
    rc = p.get("route", ink)
    on = True; acc_len = 0
    for a, b in zip(pts, pts[1:]):
        seg = math.hypot(b[0] - a[0], b[1] - a[1]); acc_len += seg
        if on: d.line(P(a[0], a[1], b[0], b[1]), fill=rc, width=int(8 * S))
        if acc_len > 22: on = not on; acc_len = 0
    d.ellipse(P(cx - 46, tip - 15, cx + 46, tip + 15), fill=mix(land, ink, .35))
    d.ellipse(P(end[0] - 13, end[1] - 13, end[0] + 13, end[1] + 13), fill=pinc, outline=ink, width=int(4 * S))
    _pin(d, cx, cy, R, pinc, ink)
    face = p.get("face", WHITE)
    d.ellipse(P(cx - R + 24, cy - R + 24, cx + R - 24, cy + R - 24), fill=face)
    d.ellipse(P(cx - R * .7, cy - R * .7, cx + R * .7, cy + R * .7), fill=mix(face, pinc, .12))
    _put_c(img, p["img"], cx + p.get("pdx", 0), cy + p.get("pdy", 0), p.get("maxw", R * 1.42), p.get("maxh", R * 1.42))
    d = ImageDraw.Draw(img)
    _callout(d, ox, oy, p.get("pw", 340), p.get("ph", 236), p.get("pricec", acc), ink, p["price"], p.get("regular"))
    if p.get("chip"):
        qx, qy, qr = p.get("qx", 930), p.get("qy", 850), p.get("qr", 92)
        qc = p.get("chipc", WHITE)
        d.ellipse(P(qx - qr + 9, qy - qr + 10, qx + qr + 9, qy + qr + 10), fill=ink)
        d.ellipse(P(qx - qr, qy - qr, qx + qr, qy + qr), fill=qc, outline=ink, width=int(4 * S))
        tc = _on(qc)
        d.text(P(qx, qy - qr * .14), p["chip"][0], font=fit(d, p["chip"][0], "Poppins-Bold.ttf", qr * .46, qr * 1.5), fill=tc, anchor="mm")
        d.text(P(qx, qy + qr * .34), p["chip"][1], font=fit(d, p["chip"][1], "Poppins-Bold.ttf", qr * .22, qr * 1.4), fill=tc, anchor="mm")
    if p.get("compass", True):
        cxy = p.get("compass_xy", (84, BH + 92))
        _compass(d, cxy[0], cxy[1], 34, ink, pinc, p.get("compass_bg", WHITE), _on(land, ink))
    d = ImageDraw.Draw(img)
    _card(d, p, land, ink, p.get("cardacc", band), CY)
    return rf.finish(img, p["out"])


TEMPLATES38 = {"BY": template_by, "BZ": template_bz}
