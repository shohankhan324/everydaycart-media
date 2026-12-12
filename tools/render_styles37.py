"""Style set 37 (added 12 Dec 2026):
BW fairy lights night poster (deep night colour with flat star dots, a sagging string of flat fairy light bulbs with
flat halo circles across the top, the product on a big cream disc ringed by two tonal halo rings, the price on a round
flat ornament hanging from the light string, one feature on a smaller ornament; collection mode lines up three discs,
each with its product, name and price pill),
BX honeycomb poster (light colour with a faint hexagon outline grid, the product in a big white hexagon with a coloured
rim, a thick ink outline and a solid offset shadow, the price in an accent hexagon and one feature in a smaller hexagon,
small flat hex confetti; collection mode tiles three hexagons in a honeycomb, each with its product, name and a price
pill on its lower edge).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math, random
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _tagpill, _scaled
from render_styles23 import _card
from render_styles16 import _paste_c
from render_styles31 import _headline

WHITE = (255, 255, 255)


def _put_c(img, prod, cx, cy, mw, mh):
    pr = _scaled(prod, mw, mh)
    img.alpha_composite(pr, (int(cx * S - pr.width / 2), int(cy * S - pr.height / 2)))


def _price_text(d, cx, cy, rc, price, regular, ink, col, label="PRICE", lab_col=None):
    """Label, price and struck regular price centred in a circle-ish area of radius rc."""
    reg = regular and regular > price
    d.text(P(cx, cy - rc * .5), label, font=f("Poppins-Bold.ttf", rc * .2), fill=lab_col or col, anchor="mm")
    pt = tk(price)
    d.text(P(cx, cy + (0 if reg else rc * .1)), pt, font=fit(d, pt, "Poppins-Bold.ttf", rc * .44, rc * 1.62), fill=ink, anchor="mm")
    if reg:
        rt = "Regular " + tk(regular); rfo = fit(d, rt, "Poppins-Medium.ttf", rc * .17, rc * 1.4); rw = d.textlength(rt, font=rfo) / S
        strike(d, cx - rw / 2, cy + rc * .34, rt, rfo, mix(ink, WHITE, .35))


# ---------------- Template BW: fairy lights night poster ----------------
BULBS = [(255, 206, 84), (255, 120, 140), (110, 210, 190), (140, 170, 255), (255, 160, 90)]


def _string_y(x, y0, sag, period=None):
    """Two sagging swags across the width."""
    period = period or W0 / 2
    t = (x % period) / period
    return y0 + sag * 4 * t * (1 - t)


def _lights(d, bg, y0, sag, ink, cols, step=64, period=None):
    pts = [(x, _string_y(x, y0, sag, period)) for x in range(-10, W0 + 12, 6)]
    for a, b in zip(pts, pts[1:]):
        d.line(P(a[0], a[1], b[0], b[1]), fill=ink, width=int(3 * S))
    k = 0
    for x in range(20, W0, step):
        y = _string_y(x, y0, sag, period); c = cols[k % len(cols)]; k += 1
        halo = mix(bg, c, .22)
        d.ellipse(P(x - 26, y + 10 - 26 + 14, x + 26, y + 10 + 26 + 14), fill=halo)
        d.rounded_rectangle(P(x - 6, y - 2, x + 6, y + 12), radius=3 * S, fill=mix(ink, WHITE, .25))
        d.ellipse(P(x - 11, y + 10, x + 11, y + 40), fill=c)
        d.ellipse(P(x - 5, y + 16, x - 1, y + 24), fill=mix(c, WHITE, .6))


def _ornament(img, cx, cy, r, col, ink, hook_y, cap=(236, 196, 90), price=None, regular=None, lines=None,
              label="PRICE", inner=WHITE):
    d = ImageDraw.Draw(img)
    d.line(P(cx, hook_y, cx, cy - r - 16), fill=mix(ink, WHITE, .55), width=int(3 * S))
    d.ellipse(P(cx - r + 10, cy - r + 12, cx + r + 10, cy + r + 12), fill=ink)
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=col, outline=ink, width=int(4 * S))
    # flat band stripes on the bauble
    d.arc(P(cx - r * .84, cy - r * .84, cx + r * .84, cy + r * .84), 0, 360, fill=mix(col, WHITE, .35), width=int(6 * S))
    d.rounded_rectangle(P(cx - r * .26, cy - r - 22, cx + r * .26, cy - r + 6), radius=6 * S, fill=cap, outline=ink, width=int(3 * S))
    d.ellipse(P(cx - 9, cy - r - 36, cx + 9, cy - r - 18), outline=ink, width=int(3 * S))
    rc = r * .68
    d.ellipse(P(cx - rc, cy - rc, cx + rc, cy + rc), fill=inner)
    if price is not None:
        _price_text(d, cx, cy, rc, price, regular, ink, col if _lum(col) < 200 else ink)
    elif lines:
        d.text(P(cx, cy - rc * .18), lines[0], font=fit(d, lines[0], "Poppins-Bold.ttf", rc * .5, rc * 1.62), fill=ink, anchor="mm")
        d.text(P(cx, cy + rc * .4), lines[1], font=fit(d, lines[1], "Poppins-Bold.ttf", rc * .25, rc * 1.5), fill=mix(col, ink, .5), anchor="mm")


def _lum(c): return .299 * c[0] + .587 * c[1] + .114 * c[2]


def _halo_disc(d, cx, cy, R, bg, acc, disc):
    d.ellipse(P(cx - R * 1.32, cy - R * 1.32, cx + R * 1.32, cy + R * 1.32), fill=mix(bg, acc, .14))
    d.ellipse(P(cx - R * 1.15, cy - R * 1.15, cx + R * 1.15, cy + R * 1.15), fill=mix(bg, acc, .28))
    d.ellipse(P(cx - R, cy - R, cx + R, cy + R), fill=disc)


def template_bw(p):
    bg = p.get("bg", (22, 28, 64)); ink = p.get("ink", (16, 18, 40)); acc = p.get("acc", (255, 206, 84))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    rnd = random.Random(p.get("seed", 5)); star = mix(bg, WHITE, .35)
    for _ in range(p.get("nstars", 46)):
        x, y = rnd.uniform(14, W0 - 14), rnd.uniform(250, CY - 30); r = rnd.choice((2, 3, 3, 4))
        d.ellipse(P(x - r, y - r, x + r, y + r), fill=star)
    for (x, y, r) in p.get("sparks", [(70, 560, 14), (1036, 952, 10), (48, 930, 10)]):
        d.polygon(P(x, y - r * 2, x + r * .45, y - r * .45, x + r * 2, y, x + r * .45, y + r * .45, x, y + r * 2,
                    x - r * .45, y + r * .45, x - r * 2, y, x - r * .45, y - r * .45), fill=mix(bg, WHITE, .55))
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", acc), _on(p.get("tagc", acc)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", WHITE), p.get("h2c", acc), W0 - 100, size=56)
    sy = top + p.get("string_dy", 6); sag = p.get("sag", 54)
    cols = p.get("bulbs", BULBS)
    disc = p.get("disc", (252, 244, 226))
    items = p.get("items")
    if items:
        n = len(items); R = p.get("R", 150)
        xs = p.get("xs", [W0 / 2 + (i - (n - 1) / 2) * 340 for i in range(n)])
        cy = p.get("dcy", sy + 120 + R * 1.32)
        for i, it in enumerate(items):
            x = xs[i]; c = it.get("ring", acc)
            _halo_disc(d, x, cy, R, bg, c, disc)
            _put_c(img, it["img"], x, cy + it.get("pdy", 0), it.get("mw", R * 1.55), it.get("mh", R * 1.6)); d = ImageDraw.Draw(img)
            ny = cy + R * 1.32 + 30
            d.text(P(x, ny), it["name"], font=fit(d, it["name"], "Poppins-Bold.ttf", 27, 320), fill=WHITE, anchor="mm")
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 34); pw = d.textlength(pt, font=pf) / S
            pc = it.get("pillc", c)
            d.rounded_rectangle(P(x - pw / 2 - 26 + 6, ny + 28 + 7, x + pw / 2 + 26 + 6, ny + 84 + 7), radius=28 * S, fill=ink)
            d.rounded_rectangle(P(x - pw / 2 - 26, ny + 28, x + pw / 2 + 26, ny + 84), radius=28 * S, fill=pc)
            d.text(P(x, ny + 56), pt, font=pf, fill=_on(pc), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 19); rw = d.textlength(rt, font=rfo) / S
                strike(d, x - rw / 2, ny + 94, rt, rfo, mix(bg, WHITE, .6))
        _lights(d, bg, sy, sag, mix(bg, WHITE, .5), cols, period=p.get("period"))
    else:
        R = p.get("R", 250); cx = p.get("dcx", 400); cy = p.get("dcy", sy + 120 + R * 1.25)
        _halo_disc(d, cx, cy, R, bg, p.get("ring", acc), disc)
        _put_c(img, p["img"], cx + p.get("pdx", 0), cy + p.get("pdy", 0), p.get("maxw", R * 1.6), p.get("maxh", R * 1.6))
        d = ImageDraw.Draw(img)
        _lights(d, bg, sy, sag, mix(bg, WHITE, .5), cols, period=p.get("period"))
        ox = p.get("prx", 868)
        _ornament(img, ox, p.get("pry", sy + 250), p.get("pr", 140), p.get("pricec", (240, 84, 110)), ink,
                  _string_y(ox, sy, sag, p.get("period")) + 14, price=p["price"], regular=p.get("regular"),
                  label=p.get("plabel", "PRICE"))
        if p.get("chip"):
            pry, pr_ = p.get("pry", sy + 250), p.get("pr", 140)
            qr = p.get("qr", 96); qy = p.get("qy", pry + pr_ + 74 + qr)
            _ornament(img, ox, qy, qr, p.get("chipc", acc), ink, pry + pr_ + 10, lines=p["chip"])
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BX: honeycomb poster ----------------
def _hexpts(cx, cy, r, rot=0):
    pts = []
    for k in range(6):
        a = math.radians(60 * k + rot)
        pts += [cx + r * math.cos(a), cy + r * math.sin(a)]
    return pts


def _hex(d, cx, cy, r, fill, ink=None, w=4, shadow=None, rot=0):
    if shadow:
        d.polygon(P(*_hexpts(cx + 11, cy + 13, r, rot)), fill=shadow)
    d.polygon(P(*_hexpts(cx, cy, r, rot)), fill=fill)
    if ink:
        pts = _hexpts(cx, cy, r, rot); pts += pts[:2]
        d.line(P(*pts), fill=ink, width=int(w * S), joint="curve")


def _hexgrid(d, bg, y0, y1, r=58, col=None):
    col = col or mix(bg, (0, 0, 0), .07)
    dx = 1.5 * r; dy = math.sqrt(3) * r
    for i in range(-1, int(W0 / dx) + 2):
        for j in range(-1, int((y1 - y0) / dy) + 2):
            cx = i * dx; cy = y0 + j * dy + (dy / 2 if i % 2 else 0)
            pts = _hexpts(cx, cy, r); pts += pts[:2]
            d.line(P(*pts), fill=col, width=int(2 * S))


def template_bx(p):
    bg = p.get("bg", (255, 232, 160)); ink = p.get("ink", (34, 30, 40)); acc = p.get("acc", (240, 120, 60))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    _hexgrid(d, bg, 0, CY, p.get("gr", 58), p.get("gridc"))
    for (x, y, r, c) in p.get("confetti", []):
        _hex(d, x, y, r, c)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", ink), p.get("h2c", acc), W0 - 100, size=56)
    rim = p.get("rim", acc); face = p.get("face", WHITE)
    items = p.get("items")
    if items:
        r = p.get("hr", 196)
        y1 = top + p.get("hdy", 28) + r * .87
        pos = p.get("pos", [(W0 / 2 - 1.54 * r, y1), (W0 / 2, y1 + r * .93), (W0 / 2 + 1.54 * r - 10, y1)])
        for i, it in enumerate(items):
            x, y = pos[i]; c = it.get("rim", rim)
            _hex(d, x, y, r, c, ink, 4, shadow=ink)
            _hex(d, x, y, r - 20, face)
            _put_c(img, it["img"], x, y - 34 + it.get("pdy", 0), it.get("mw", r * 1.25), it.get("mh", r * 1.1)); d = ImageDraw.Draw(img)
            ny = y + r * .62
            d.text(P(x, ny), it["name"], font=fit(d, it["name"], "Poppins-Bold.ttf", 24, r * .98), fill=ink, anchor="mm")
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 32); pw = d.textlength(pt, font=pf) / S
            py = y + r * .87 + 6
            d.rounded_rectangle(P(x - pw / 2 - 24 + 6, py - 26 + 7, x + pw / 2 + 24 + 6, py + 26 + 7), radius=26 * S, fill=ink)
            d.rounded_rectangle(P(x - pw / 2 - 24, py - 26, x + pw / 2 + 24, py + 26), radius=26 * S, fill=c, outline=ink, width=int(3 * S))
            d.text(P(x, py), pt, font=pf, fill=_on(c), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
                rx, ry = it.get("regxy", (x - rw / 2, py + 36))
                d.rounded_rectangle(P(rx - 10, ry - 4, rx + rw + 10, ry + 26), radius=12 * S, fill=WHITE)
                strike(d, rx, ry, rt, rfo, mix(ink, WHITE, .3))
        if p.get("chip"):
            qx, qy, qr = p.get("qx", 900), p.get("qy", top + 60), p.get("qr", 92)
            _hex(d, qx, qy, qr, p.get("chipc", ink), ink, 4, shadow=ink, rot=30)
            tc = _on(p.get("chipc", ink))
            d.text(P(qx, qy - qr * .16), p["chip"][0], font=fit(d, p["chip"][0], "Poppins-Bold.ttf", qr * .42, qr * 1.4), fill=tc, anchor="mm")
            d.text(P(qx, qy + qr * .3), p["chip"][1], font=fit(d, p["chip"][1], "Poppins-Bold.ttf", qr * .21, qr * 1.3), fill=tc, anchor="mm")
    else:
        r = p.get("hr", 300); cx = p.get("hcx", 420); cy = p.get("hcy", top + 40 + r * .87)
        _hex(d, cx, cy, r, rim, ink, 5, shadow=ink)
        _hex(d, cx, cy, r - 26, face)
        _hex(d, cx, cy, r * .62, mix(face, rim, .14))
        _put_c(img, p["img"], cx + p.get("pdx", 0), cy + p.get("pdy", 0), p.get("maxw", r * 1.4), p.get("maxh", r * 1.36))
        d = ImageDraw.Draw(img)
        pc = p.get("pricec", ink); px, py, pr_ = p.get("prx", 860), p.get("pry", top + 150), p.get("pr", 150)
        _hex(d, px, py, pr_, pc, ink, 5, shadow=ink, rot=30)
        _hex(d, px, py, pr_ * .8, WHITE, rot=30)
        _price_text(d, px, py, pr_ * .74, p["price"], p.get("regular"), ink, pc if _lum(pc) < 200 else ink)
        if p.get("chip"):
            qx, qy, qr = p.get("qx", 900), p.get("qy", top + 470), p.get("qr", 104)
            qc = p.get("chipc", acc)
            _hex(d, qx, qy, qr, qc, ink, 4, shadow=ink, rot=30)
            tc = _on(qc)
            d.text(P(qx, qy - qr * .16), p["chip"][0], font=fit(d, p["chip"][0], "Poppins-Bold.ttf", qr * .42, qr * 1.4), fill=tc, anchor="mm")
            d.text(P(qx, qy + qr * .3), p["chip"][1], font=fit(d, p["chip"][1], "Poppins-Bold.ttf", qr * .21, qr * 1.3), fill=tc, anchor="mm")
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES37 = {"BW": template_bw, "BX": template_bx}
