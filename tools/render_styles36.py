"""Style set 36 (added 11 Dec 2026):
BU playing card poster (a big white playing card with a rank letter and a flat suit symbol in two corners, the product
in the middle of the card, two coloured cards fanned behind it; the price sits on a flat poker chip and one feature on a
smaller chip; collection mode deals a fanned hand of cards, one product per card with its own name and price),
BV snow globe poster (a flat snow globe with a snowy mound inside, the product standing in it, flat snow falling around,
a coloured base with a price nameplate and a round feature sticker).
Flat only (no gradients, no blur in the final art, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math, random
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


# ---------------- suit symbols ----------------
def _suit(d, kind, cx, cy, s, col):
    """Flat suit symbol of size s (about its height), centred at (cx, cy)."""
    if kind == "diamond":
        d.polygon(P(cx, cy - s / 2, cx + s * .38, cy, cx, cy + s / 2, cx - s * .38, cy), fill=col)
        return
    if kind in ("heart", "spade"):
        r = s * .27; sg = 1 if kind == "heart" else -1
        cyc = cy - sg * s * .16
        d.ellipse(P(cx - 2 * r, cyc - r, cx, cyc + r), fill=col)
        d.ellipse(P(cx, cyc - r, cx + 2 * r, cyc + r), fill=col)
        d.polygon(P(cx - 2 * r + 1, cyc + sg * r * .35, cx + 2 * r - 1, cyc + sg * r * .35, cx, cy + sg * s * .5), fill=col)
        if kind == "spade":
            d.polygon(P(cx, cy + s * .05, cx + s * .16, cy + s * .5, cx - s * .16, cy + s * .5), fill=col)
        return
    # club
    r = s * .19
    for (dx, dy) in ((0, -s * .22), (-s * .21, s * .06), (s * .21, s * .06)):
        d.ellipse(P(cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r), fill=col)
    d.polygon(P(cx, cy, cx + s * .15, cy + s * .5, cx - s * .15, cy + s * .5), fill=col)


def _lattice(d, bg, top, bottom, step=60, col=None):
    col = col or mix(bg, WHITE, .1)
    for k in range(-30, 40):
        x = k * step
        d.line(P(x, top, x + (bottom - top), bottom), fill=col, width=int(2 * S))
        d.line(P(x, bottom, x + (bottom - top), top), fill=col, width=int(2 * S))


def _card_layer(w, h, face, ink, edge, rank=None, suit=None, suitc=None, prod=None, pmw=None, pmh=None, pdy=0,
                name=None, price=None, regular=None, pillc=None):
    pad = 30
    L = Image.new("RGBA", P(w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, y0, x1, y1 = pad, pad, pad + w, pad + h
    d.rounded_rectangle(P(x0 + 12, y0 + 14, x1 + 12, y1 + 14), radius=30 * S, fill=ink)
    d.rounded_rectangle(P(x0, y0, x1, y1), radius=30 * S, fill=face, outline=ink, width=int(4 * S))
    if edge:
        d.rounded_rectangle(P(x0 + 20, y0 + 20, x1 - 20, y1 - 20), radius=18 * S, outline=edge, width=int(3 * S))
    if rank:
        rs = w * .13
        for flip in ((False,) if name else (False, True)):
            C = Image.new("RGBA", P(rs * 1.3, rs * 2.3), (0, 0, 0, 0)); cd = ImageDraw.Draw(C)
            cd.text(P(rs * .65, rs * .55), rank, font=f("Poppins-Bold.ttf", rs), fill=suitc, anchor="mm")
            _suit(cd, suit, rs * .65, rs * 1.55, rs * .72, suitc)
            if flip: C = C.rotate(180)
            px = x0 + 26 if not flip else x1 - 26 - C.width / S
            py = y0 + 22 if not flip else y1 - 22 - C.height / S
            L.alpha_composite(C, (int(px * S), int(py * S)))
    d = ImageDraw.Draw(L)
    if prod is not None:
        cy = (y0 + y1) / 2 + pdy - (54 if name else 0)
        pr = _scaled(prod, pmw or w * .74, pmh or h * .62)
        L.alpha_composite(pr, (int((x0 + w / 2) * S - pr.width / 2), int(cy * S - pr.height / 2)))
        d = ImageDraw.Draw(L)
    if name:
        cx = x0 + w / 2
        ny = y1 - 150
        d.text(P(cx, ny), name, font=fit(d, name, "Poppins-Bold.ttf", 28, w - 80), fill=ink, anchor="mm")
        pt = tk(price); pf = fit(d, pt, "Poppins-Bold.ttf", 40, w - 120); pw = d.textlength(pt, font=pf) / S
        d.rounded_rectangle(P(cx - pw / 2 - 26, ny + 26, cx + pw / 2 + 26, ny + 86), radius=30 * S, fill=pillc)
        d.text(P(cx, ny + 56), pt, font=pf, fill=_on(pillc), anchor="mm")
        if regular and regular > price:
            rt = "Regular " + tk(regular); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
            strike(d, cx - rw / 2, ny + 94, rt, rfo, mix(ink, face, .3))
    return L


def _chip(img, cx, cy, r, col, ink, lines=None, price=None, regular=None, label="PRICE", ang=0):
    """Flat poker chip: coloured disc, white rim notches, dashed inner ring, white centre with text."""
    pad = 24; sz = 2 * r + 2 * pad + 14
    L = Image.new("RGBA", P(sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = sz / 2
    d.ellipse(P(c - r + 8, c - r + 10, c + r + 8, c + r + 10), fill=ink)
    d.ellipse(P(c - r, c - r, c + r, c + r), fill=col, outline=ink, width=int(3 * S))
    # rim notches
    for k in range(8):
        a = math.pi * 2 * k / 8 + math.pi / 8
        pts = []
        for (da, rr) in ((-.17, r - 3), (.17, r - 3), (.13, r * .78), (-.13, r * .78)):
            pts += [c + rr * math.cos(a + da), c + rr * math.sin(a + da)]
        d.polygon(P(*pts), fill=WHITE)
    ri = r * .7
    for k in range(24):
        a0 = 360 * k / 24; d.arc(P(c - ri, c - ri, c + ri, c + ri), a0, a0 + 8, fill=WHITE, width=int(4 * S))
    rc = r * .6
    d.ellipse(P(c - rc, c - rc, c + rc, c + rc), fill=WHITE)
    if price is not None:
        reg = regular and regular > price
        d.text(P(c, c - rc * .5), label, font=f("Poppins-Bold.ttf", rc * .2), fill=col, anchor="mm")
        pt = tk(price); d.text(P(c, c + (0 if reg else rc * .1)), pt, font=fit(d, pt, "Poppins-Bold.ttf", rc * .42, rc * 1.7), fill=ink, anchor="mm")
        if reg:
            rt = "Regular " + tk(regular); rfo = fit(d, rt, "Poppins-Medium.ttf", rc * .16, rc * 1.4); rw = d.textlength(rt, font=rfo) / S
            strike(d, c - rw / 2, c + rc * .34, rt, rfo, mix(ink, WHITE, .3))
    elif lines:
        d.text(P(c, c - rc * .2), lines[0], font=fit(d, lines[0], "Poppins-Bold.ttf", rc * .48, rc * 1.6), fill=ink, anchor="mm")
        d.text(P(c, c + rc * .38), lines[1], font=fit(d, lines[1], "Poppins-Bold.ttf", rc * .24, rc * 1.5), fill=mix(col, ink, .45), anchor="mm")
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    _paste_c(img, L, cx, cy)


# ---------------- Template BU: playing card poster ----------------
def template_bu(p):
    bg = p.get("bg", (30, 60, 140)); ink = p.get("ink", (22, 22, 36)); acc = p.get("acc", (255, 200, 60))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    _lattice(d, bg, 0, CY, p.get("lat", 64), p.get("latc"))
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", acc), _on(p.get("tagc", acc)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", WHITE), p.get("h2c", acc), W0 - 100, size=56)
    face = p.get("face", WHITE); suitc = p.get("suitc", (220, 50, 60))
    items = p.get("items")
    if items:
        n = len(items); cw, ch = p.get("cw", 420), p.get("ch", 600)
        xs = p.get("xs"); angs = p.get("angs", [8, -8] if n == 2 else [9, 0, -9])
        ys = p.get("ys", [top + 40 + ch / 2 + (abs(a) * 3) for a in angs])
        for i, it in enumerate(items):
            L = _card_layer(cw, ch, face, ink, it.get("edge", suitc), it.get("rank", "A"), it.get("suit", "heart"),
                            it.get("suitc", suitc), it["img"], it.get("mw", cw * .74), it.get("mh", ch * .5), it.get("pdy", 0),
                            it["name"], it["price"], it.get("regular"), it.get("pillc", acc))
            _paste_c(img, L.rotate(angs[i], expand=True, resample=Image.BICUBIC), xs[i], ys[i])
        if p.get("chip"):
            _chip(img, p.get("qx", W0 / 2), p.get("qy", CY - 90), p.get("qr", 92), p.get("chipc", acc), ink, lines=p["chip"], ang=p.get("qang", -8))
    else:
        cw, ch = p.get("cw", 470), p.get("ch", 650)
        ccx, ccy = p.get("ccx", 400), p.get("ccy", top + 30 + ch / 2 + 8)
        for k, (col, a, dx) in enumerate(((p.get("back2", mix(acc, WHITE, .2)), 15, 70), (p.get("back1", acc), 7, 34))):
            B = _card_layer(cw, ch, col, ink, mix(col, WHITE, .45))
            _paste_c(img, B.rotate(-a, expand=True, resample=Image.BICUBIC), ccx + dx, ccy + 6)
        L = _card_layer(cw, ch, face, ink, p.get("edge", suitc), p.get("rank", "A"), p.get("suit", "heart"), suitc,
                        p["img"], p.get("maxw", cw * .74), p.get("maxh", ch * .62), p.get("pdy", 0))
        _paste_c(img, L.rotate(p.get("cang", 3), expand=True, resample=Image.BICUBIC), ccx, ccy)
        _chip(img, p.get("prx", 850), p.get("pry", top + 210), p.get("pr", 160), p.get("pricec", (220, 50, 60)), ink,
              price=p["price"], regular=p.get("regular"), label=p.get("plabel", "PRICE"), ang=p.get("pang", 6))
        if p.get("chip"):
            _chip(img, p.get("qx", 890), p.get("qy", top + 520), p.get("qr", 112), p.get("chipc", acc), ink, lines=p["chip"], ang=p.get("qang", -8))
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BV: snow globe poster ----------------
def _flake(d, cx, cy, r, col, w=3):
    for k in range(6):
        a = math.pi * k / 3
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line(P(cx, cy, x1, y1), fill=col, width=int(w * S))
        for t in (.55,):
            bx, by = cx + r * t * math.cos(a), cy + r * t * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.pi / 4
                d.line(P(bx, by, bx + r * .3 * math.cos(b), by + r * .3 * math.sin(b)), fill=col, width=int(w * S))


def template_bv(p):
    bg = p.get("bg", (30, 40, 90)); ink = p.get("ink", (22, 22, 36)); acc = p.get("acc", (255, 200, 60))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    rnd = random.Random(p.get("seed", 7)); snow = p.get("snow", mix(bg, WHITE, .55))
    for _ in range(p.get("ndots", 70)):
        x, y = rnd.uniform(10, W0 - 10), rnd.uniform(p.get("dot_y0", 262), CY - 20); r = rnd.choice((3, 4, 5, 6))
        d.ellipse(P(x - r, y - r, x + r, y + r), fill=snow)
    for (x, y, r) in p.get("flakes", [(80, 420, 26), (1000, 300, 22), (990, 860, 30), (70, 900, 20)]):
        _flake(d, x, y, r, snow)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", acc), _on(p.get("tagc", acc)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", WHITE), p.get("h2c", acc), W0 - 100, size=56)
    R = p.get("R", 285); gcx = p.get("gcx", 440); gcy = p.get("gcy", top + 32 + R)
    glass = p.get("glass", mix(bg, WHITE, .6)); base = p.get("base", (200, 70, 60))
    # globe interior on its own layer, clipped to the circle
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    gd.rectangle(P(gcx - R, gcy - R, gcx + R, gcy + R), fill=glass)
    gd.ellipse(P(gcx - R * .55, gcy - R * .55, gcx + R * .55, gcy + R * .55), fill=mix(glass, WHITE, .3))
    my = gcy + R * p.get("mound", .52)
    gd.ellipse(P(gcx - R * 1.3, my, gcx + R * 1.3, my + R * 1.2), fill=WHITE)
    gr = random.Random(p.get("seed", 7) + 1); gs = p.get("gsnow", WHITE)
    for _ in range(26):
        a = gr.uniform(0, 2 * math.pi); rr = R * math.sqrt(gr.uniform(0, 1)) * .92
        x, y = gcx + rr * math.cos(a), gcy + rr * math.sin(a); r = gr.choice((4, 5, 6))
        if y < my - 10: gd.ellipse(P(x - r, y - r, x + r, y + r), fill=gs)
    _stand(G, p["img"], gcx + p.get("pdx", 0), my + p.get("sink", 36), p.get("maxw", R * 1.3), p.get("maxh", R * 1.38))
    gd = ImageDraw.Draw(G)
    M = Image.new("L", (W, H), 0); ImageDraw.Draw(M).ellipse(P(gcx - R, gcy - R, gcx + R, gcy + R), fill=255)
    G.putalpha(Image.composite(G.getchannel("A"), Image.new("L", (W, H), 0), M))
    bw0 = R * 1.25; bw1 = R * 1.55; by0 = gcy + R * .78; by1 = by0 + p.get("bh", 150)
    d.polygon(P(gcx - bw0 / 2 + 10, by0 + 10, gcx + bw0 / 2 + 10, by0 + 10, gcx + bw1 / 2 + 10, by1 + 10, gcx - bw1 / 2 + 10, by1 + 10), fill=ink)
    # globe shadow ring + glass
    d.ellipse(P(gcx - R + 10, gcy - R + 12, gcx + R + 10, gcy + R + 12), fill=ink)
    img.alpha_composite(G); d = ImageDraw.Draw(img)
    d.ellipse(P(gcx - R, gcy - R, gcx + R, gcy + R), outline=ink, width=int(5 * S))
    d.ellipse(P(gcx - R + 9, gcy - R + 9, gcx + R - 9, gcy + R - 9), outline=WHITE, width=int(5 * S))
    # glass highlight
    hr = R * .8
    d.arc(P(gcx - hr, gcy - hr, gcx + hr, gcy + hr), 200, 248, fill=WHITE, width=int(14 * S))
    d.ellipse(P(gcx - hr * .62 - 10, gcy - hr * .86 - 10, gcx - hr * .62 + 10, gcy - hr * .86 + 10), fill=WHITE)
    d.polygon(P(gcx - bw0 / 2, by0, gcx + bw0 / 2, by0, gcx + bw1 / 2, by1, gcx - bw1 / 2, by1), fill=base, outline=ink, width=int(4 * S))
    # collar where the globe meets the base
    cw = R * 1.3
    d.rounded_rectangle(P(gcx - cw / 2, by0 - 18, gcx + cw / 2, by0 + 22), radius=12 * S, fill=mix(base, ink, .25), outline=ink, width=int(4 * S))
    # nameplate with the price
    plc = p.get("plate", (255, 224, 120)); ny = (by0 + 22 + by1) / 2 + 2
    reg = p.get("regular") and p["regular"] > p["price"]
    pw = R * 1.05; ph = 96 if reg else 76
    d.rounded_rectangle(P(gcx - pw / 2, ny - ph / 2, gcx + pw / 2, ny + ph / 2), radius=16 * S, fill=plc, outline=ink, width=int(3 * S))
    pt = tk(p["price"])
    d.text(P(gcx, ny - (14 if reg else 0)), pt, font=fit(d, pt, "Poppins-Bold.ttf", 46, pw - 40), fill=_on(plc), anchor="mm")
    if reg:
        rt = "Regular " + tk(p["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
        strike(d, gcx - rw / 2, ny + 18, rt, rfo, mix(_on(plc), plc, .25))
    if p.get("chip"):
        _round_sticker(img, p.get("sx", 880), p.get("sy", top + 150), p.get("sr", 112), p.get("chipc", acc), ink, p["chip"],
                       ang=p.get("sang", 8), sizes=p.get("ssizes", (38, 22)))
    if p.get("chip2"):
        _round_sticker(img, p.get("s2x", 900), p.get("s2y", top + 440), p.get("s2r", 96), p.get("chip2c", WHITE), ink, p["chip2"],
                       ang=p.get("s2ang", -7), sizes=p.get("s2sizes", (32, 20)))
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES36 = {"BU": template_bu, "BV": template_bv}
