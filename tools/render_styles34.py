"""Style set 34 (added 9 Dec 2026):
BQ market stall awning (a striped shop awning with a scalloped edge across the top, a flat wooden counter, the product
standing big on the counter, a price tag hanging on a string from the awning and a round feature sticker; collection mode
lines up three products on the counter, each with its own small hanging tag),
BR die-cut sticker sheet (the product turned into a big die-cut sticker with a thick white edge and a flat offset shadow,
tilted on a pastel dotted sheet, a round price sticker, a starburst feature sticker and small flat doodle stickers).
Flat only (no gradients, no blur in the final art, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw, ImageFilter
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _put, _stand, _tagpill, _scaled
from render_styles23 import _card, _sparkle
from render_styles16 import _paste_c
from render_styles31 import _headline, _star

WHITE = (255, 255, 255)


# ---------------- shared bits ----------------
def _hang_tag(img, cx, top, cy, w, h, col, ink, price, regular=None, label="ONLY", ang=0, string=None, big=54):
    """Luggage style tag (rounded rect with a punched hole) hanging on a string from (cx, top)."""
    d = ImageDraw.Draw(img)
    d.line(P(cx, top, cx, cy - h / 2 + 22), fill=string or ink, width=int(3 * S))
    pad = 30
    L = Image.new("RGBA", P(w + 2 * pad + 12, h + 2 * pad + 12), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    x0, y0 = pad, pad
    ld.rounded_rectangle(P(x0 + 9, y0 + 11, x0 + w + 9, y0 + h + 11), radius=26 * S, fill=ink)
    ld.rounded_rectangle(P(x0, y0, x0 + w, y0 + h), radius=26 * S, fill=col)
    ld.rounded_rectangle(P(x0 + 10, y0 + 10, x0 + w - 10, y0 + h - 10), radius=19 * S, outline=_on(col), width=int(2 * S))
    hx, hy = x0 + w / 2, y0 + 24
    ld.ellipse(P(hx - 11, hy - 11, hx + 11, hy + 11), fill=mix(col, ink, .25))
    ld.ellipse(P(hx - 6, hy - 6, hx + 6, hy + 6), fill=ink)
    tc = _on(col)
    reg = regular and regular > price
    ld.text(P(hx, y0 + 52 + big * .05), label, font=f("Poppins-Bold.ttf", big * .30), fill=tc, anchor="mm")
    pt = tk(price); py = y0 + (h * .56 if reg else h * .62)
    ld.text(P(hx, py), pt, font=fit(ld, pt, "Poppins-Bold.ttf", big, w - 40), fill=tc, anchor="mm")
    if reg:
        rt = "Regular " + tk(regular); rfo = fit(ld, rt, "Poppins-Medium.ttf", big * .32, w - 56); rw = ld.textlength(rt, font=rfo) / S
        strike(ld, hx - rw / 2, y0 + h - 22 - big * .42, rt, rfo, tc)
    # knock the hole out so the background shows through
    _paste_c(img, L, cx, cy)


def _round_sticker(img, cx, cy, r, col, ink, lines, ang=0, edge=WHITE, sizes=(34, 20)):
    pad = 24; sz = 2 * r + 2 * pad + 14
    L = Image.new("RGBA", P(sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = sz / 2
    d.ellipse(P(c - r + 8, c - r + 10, c + r + 8, c + r + 10), fill=ink)
    d.ellipse(P(c - r, c - r, c + r, c + r), fill=edge)
    d.ellipse(P(c - r + 12, c - r + 12, c + r - 12, c + r - 12), fill=col)
    tc = _on(col); n = len(lines); lh = sizes[0] * 1.05
    y = c - (lh * (n - 1)) / 2
    for i, t in enumerate(lines):
        s = sizes[0] if i == 0 else sizes[1]
        d.text(P(c, y + i * lh - (0 if i == 0 else (sizes[0] - sizes[1]) * .35)), t, font=fit(d, t, "Poppins-Bold.ttf", s, 2 * r - 46), fill=tc, anchor="mm")
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    _paste_c(img, L, cx, cy)


# ---------------- Template BQ: market stall awning ----------------
def _awning(img, y0, y1, cols, n=9, ink=(30, 30, 40), rod=None):
    d = ImageDraw.Draw(img)
    sw = W0 / n; sr = sw / 2
    # shadow strip, then stripes with scalloped bottoms
    d.rectangle(P(0, y0, W0, y1 + 10), fill=mix(ink, WHITE, .0))
    for i in range(n):
        x = i * sw; c = cols[i % len(cols)]
        d.rectangle(P(x, y0, x + sw + 1, y1), fill=c)
        d.ellipse(P(x, y1 - sr, x + sw, y1 + sr), fill=c)
    # cover the ink below except the scallop shadow look
    for i in range(n):
        x = i * sw
        d.line(P(x, y0, x, y1), fill=mix(cols[i % len(cols)], ink, .12), width=int(1 * S))
    if rod:
        d.rounded_rectangle(P(-10, y0 - 16, W0 + 10, y0 + 6), radius=11 * S, fill=rod)
    return y1 + sr


def template_bq(p):
    bg = p.get("bg", (255, 240, 220)); ink = p.get("ink", (34, 30, 44)); acc = p.get("acc", (230, 80, 60))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", ink), p.get("h2c", acc), W0 - 100, size=56)
    # stall back wall (flat panel with soft vertical planks)
    ay0 = top + 34
    wall = p.get("wall", mix(bg, WHITE, .45))
    d.rectangle(P(56, ay0, W0 - 56, CY - 40), fill=wall)
    pk = mix(wall, ink, .06)
    for i in range(1, 9):
        x = 56 + i * (W0 - 112) / 9; d.line(P(x, ay0 + 80, x, CY - 120), fill=pk, width=int(2 * S))
    # posts
    post = p.get("post", mix(acc, ink, .35))
    d.rectangle(P(40, ay0, 72, CY - 40), fill=post); d.rectangle(P(W0 - 72, ay0, W0 - 40, CY - 40), fill=post)
    # awning
    acols = p.get("awning", [acc, WHITE])
    a_bot = _awning(img, ay0, ay0 + p.get("ah", 86), acols, n=p.get("an", 9), ink=ink, rod=p.get("rod", post))
    d = ImageDraw.Draw(img)
    # bunting under the awning
    bc = p.get("bunting")
    if bc:
        by = a_bot + 14; n = 12; seg = (W0 - 160) / n
        d.line(P(80, by, W0 - 80, by), fill=ink, width=int(2 * S))
        for i in range(n):
            x = 80 + i * seg
            d.polygon(P(x + 6, by, x + seg - 6, by, x + seg / 2, by + 34), fill=bc[i % len(bc)])
    # counter (flat wood): top lip + front with planks
    ct = p.get("counter_y", CY - 150)
    wood = p.get("wood", (196, 128, 76)); woodd = mix(wood, ink, .25)
    items = p.get("items")
    if items:
        n = len(items); xs = p.get("xs", [W0 * (i + 1) / (n + 1) for i in range(n)])
        for i, it in enumerate(items):
            _stand(img, it["img"], xs[i] + it.get("dx", 0), ct + 6, it.get("mw", 250), it.get("mh", 380))
    else:
        cx = p.get("pcx", 430)
        _stand(img, p["img"], cx, ct + p.get("sink", 6), p.get("maxw", 470), p.get("maxh", 520))
    d = ImageDraw.Draw(img)
    d.rectangle(P(30, ct, W0 - 30, ct + 26), fill=mix(wood, WHITE, .15))
    d.rectangle(P(30, ct + 26, W0 - 30, CY - 10), fill=wood)
    for x in range(30 + 90, W0 - 30, 150):
        d.line(P(x, ct + 34, x, CY - 18), fill=woodd, width=int(3 * S))
    d.line(P(30, ct + 26, W0 - 30, ct + 26), fill=woodd, width=int(3 * S))
    # price tags
    tagc = p.get("tagcol", (255, 214, 90))
    if items:
        for i, it in enumerate(items):
            tx = xs[i] + it.get("tdx", 0); ty = it.get("ty", a_bot + p.get("tyo", 120))
            _hang_tag(img, tx, a_bot - 6, ty, p.get("tw", 200), p.get("th", 150), it.get("tagcol", tagc), ink, it["price"], it.get("regular"),
                      label=it.get("label", "ONLY"), big=40)
            dd = ImageDraw.Draw(img)
            nm = it["name"]; nf = fit(dd, nm, "Poppins-Bold.ttf", 24, 300)
            tw = dd.textlength(nm, font=nf) / S
            ny = ct + 64
            dd.rounded_rectangle(P(xs[i] - tw / 2 - 18, ny - 22, xs[i] + tw / 2 + 18, ny + 22), radius=22 * S, fill=WHITE)
            dd.text(P(xs[i], ny), nm, font=nf, fill=ink, anchor="mm")
    else:
        tx = p.get("tx", 850)
        _hang_tag(img, tx, a_bot - 6, p.get("ty", a_bot + 190), 270, 220, tagc, ink, p["price"], p.get("regular"),
                  label=p.get("plabel", "ONLY"), big=58)
        if p.get("chip"):
            _round_sticker(img, p.get("sx", tx), p.get("sy", ct - 110), 92, p.get("chipc", acc), ink, p["chip"], ang=p.get("sang", -8))
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BR: die-cut sticker sheet ----------------
def _diecut(prod, maxw, maxh, edge=WHITE, ink=(30, 30, 40), border=16, ang=0):
    pr = _scaled(prod, maxw, maxh)
    b = int(border * S); pad = b + int(20 * S)
    base = Image.new("RGBA", (pr.width + 2 * pad, pr.height + 2 * pad), (0, 0, 0, 0))
    base.alpha_composite(pr, (pad, pad))
    a = base.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    # grow the silhouette by `border`: blur then threshold gives a smooth rounded outline
    grown = a.filter(ImageFilter.GaussianBlur(b * .55)).point(lambda v: 255 if v > 8 else 0)
    grown = grown.filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 127 else 0)
    grown = grown.filter(ImageFilter.SMOOTH_MORE)
    off = int(10 * S)
    L = Image.new("RGBA", (base.width + off, base.height + off), (0, 0, 0, 0))
    L.paste(Image.new("RGBA", base.size, ink + (255,)), (off, off), grown)
    L.paste(Image.new("RGBA", base.size, edge + (255,)), (0, 0), grown)
    L.alpha_composite(base, (0, 0))
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    return L


def _paste_px(img, L, cx, cy):
    img.alpha_composite(L, (int(cx * S - L.width / 2), int(cy * S - L.height / 2)))


def _starburst(img, cx, cy, r, col, ink, lines, ang=0, edge=WHITE, n=12, sizes=(32, 19)):
    pad = 30; sz = 2 * r + 2 * pad
    L = Image.new("RGBA", P(sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = sz / 2
    def pts(rr, ox=0, oy=0):
        out = []
        for k in range(2 * n):
            q = rr if k % 2 == 0 else rr * .80; a = math.pi * k / n
            out += [c + ox + q * math.cos(a), c + oy + q * math.sin(a)]
        return P(*out)
    d.polygon(pts(r, 8, 10), fill=ink); d.polygon(pts(r), fill=edge); d.polygon(pts(r - 12), fill=col)
    tc = _on(col); lh = sizes[0] * 1.08; y = c - lh * (len(lines) - 1) / 2
    for i, t in enumerate(lines):
        d.text(P(c, y + i * lh), t, font=fit(d, t, "Poppins-Bold.ttf", sizes[0] if i == 0 else sizes[1], r * 1.25), fill=tc, anchor="mm")
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    _paste_c(img, L, cx, cy)


def _doodle(img, kind, cx, cy, s, col, ink, ang=0):
    pad = 20; sz = 2 * s + 2 * pad
    L = Image.new("RGBA", P(sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = sz / 2
    if kind == "heart":
        def hp(r, ox=0, oy=0):
            out = []
            for k in range(60):
                t = 2 * math.pi * k / 60
                x = 16 * math.sin(t) ** 3; y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
                out += [c + ox + x * r / 17, c + oy + y * r / 17]
            return P(*out)
        d.polygon(hp(s, 5, 6), fill=ink)
        d.polygon(hp(s, 0, 0), fill=WHITE); d.polygon(hp(s - 8, 0, 0), fill=col)
    elif kind == "star":
        _star(d, c + 5, c + 6, s, ink); _star(d, c, c, s, WHITE); _star(d, c, c, s - 9, col)
    elif kind == "bolt":
        def bp(k, ox=0, oy=0):
            q = [(0.15, -1), (-0.55, 0.12), (-0.02, 0.12), (-0.2, 1), (0.6, -0.2), (0.05, -0.2), (0.35, -1)]
            return P(*sum([[c + ox + x * k, c + oy + y * k] for x, y in q], []))
        d.polygon(bp(s, 5, 6), fill=ink); d.polygon(bp(s), fill=WHITE); d.polygon(bp(s * .78), fill=col)
    elif kind == "dot":
        d.ellipse(P(c - s + 5, c - s + 6, c + s + 5, c + s + 6), fill=ink); d.ellipse(P(c - s, c - s, c + s, c + s), fill=WHITE)
        d.ellipse(P(c - s + 8, c - s + 8, c + s - 8, c + s - 8), fill=col)
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    _paste_c(img, L, cx, cy)


def template_br(p):
    bg = p.get("bg", (226, 240, 255)); ink = p.get("ink", (30, 32, 52)); acc = p.get("acc", (255, 110, 90))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    # sticker sheet: rounded paper with a dotted cut line and dot grid
    sheet = p.get("sheet", mix(bg, WHITE, .55))
    sx0, sy0, sx1, sy1 = 34, 196, W0 - 34, CY - 26
    d.rounded_rectangle(P(sx0 + 8, sy0 + 10, sx1 + 8, sy1 + 10), radius=36 * S, fill=mix(bg, ink, .18))
    d.rounded_rectangle(P(sx0, sy0, sx1, sy1), radius=36 * S, fill=sheet)
    gc = mix(sheet, ink, .12)
    for y in range(int(sy0 + 40), int(sy1 - 20), 46):
        for x in range(int(sx0 + 40), int(sx1 - 20), 46):
            d.ellipse(P(x - 2.4, y - 2.4, x + 2.4, y + 2.4), fill=gc)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    # headline as a white label sticker on the sheet edge
    h1, h2 = p["head"]; hf = f("Poppins-Bold.ttf", p.get("hsize", 52))
    for l in (h1, h2): hf = fit(d, l, "Poppins-Bold.ttf", hf.size / S, W0 - 200)
    lh = hf.size / S * 1.1; tw = max(d.textlength(h1, font=hf), d.textlength(h2, font=hf)) / S
    hx0, hy0 = 48, 100; hw, hh = tw + 56, 2 * lh + 34
    L = Image.new("RGBA", P(hw + 60, hh + 60), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rounded_rectangle(P(30 + 8, 30 + 10, 30 + hw + 8, 30 + hh + 10), radius=26 * S, fill=ink)
    ld.rounded_rectangle(P(30, 30, 30 + hw, 30 + hh), radius=26 * S, fill=WHITE)
    ld.rounded_rectangle(P(30 + 9, 30 + 9, 30 + hw - 9, 30 + hh - 9), radius=19 * S, fill=p.get("labelc", WHITE), outline=mix(WHITE, ink, .15), width=int(2 * S))
    ld.text(P(30 + 28, 30 + 17), h1, font=hf, fill=p.get("h1c", ink))
    ld.text(P(30 + 28, 30 + 17 + lh), h2, font=hf, fill=p.get("h2c", acc))
    L = L.rotate(p.get("hang", -2), expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, (int((hx0 - 30) * S), int((hy0 - 30) * S)))
    d = ImageDraw.Draw(img)
    # doodles
    dc = p.get("doodles", [("star", 980, 300, 34, (255, 200, 60), 12), ("heart", 100, 900, 32, acc, -14),
                           ("bolt", 990, 900, 40, (120, 200, 255), 10), ("dot", 120, 470, 18, (130, 220, 170), 0)])
    for kind, x, y, s, col, a in dc:
        _doodle(img, kind, x, y, s, col, ink, a)
    items = p.get("items")
    if items:
        for it in items:
            L = _diecut(it["img"], it.get("mw", 260), it.get("mh", 360), ink=ink, border=it.get("border", 13), ang=it.get("ang", 0))
            _paste_px(img, L, it["cx"], it["cy"])
            _round_sticker(img, it["px"], it["py"], it.get("pr", 74), it.get("pc", acc), ink,
                           [tk(it["price"]), it["name"]], ang=it.get("pang", 8), sizes=(30, 16))
    else:
        L = _diecut(p["img"], p.get("maxw", 520), p.get("maxh", 600), ink=ink, border=p.get("border", 18), ang=p.get("ang", -6))
        _paste_px(img, L, p.get("pcx", 470), p.get("pcy", 640))
        lines = [tk(p["price"])]
        lab = p.get("plabel", "ONLY")
        pc = p.get("pricec", acc)
        # price sticker: label, price, struck regular
        r = p.get("pr", 128); cx, cy = p.get("prx", 870), p.get("pry", 470)
        pad = 24; sz = 2 * r + 2 * pad + 14
        Lp = Image.new("RGBA", P(sz, sz), (0, 0, 0, 0)); ld = ImageDraw.Draw(Lp); c = sz / 2
        ld.ellipse(P(c - r + 8, c - r + 10, c + r + 8, c + r + 10), fill=ink)
        ld.ellipse(P(c - r, c - r, c + r, c + r), fill=WHITE)
        ld.ellipse(P(c - r + 12, c - r + 12, c + r - 12, c + r - 12), fill=pc)
        tc = _on(pc)
        ld.text(P(c, c - r * .42), lab, font=f("Poppins-Bold.ttf", r * .16), fill=tc, anchor="mm")
        ld.text(P(c, c - r * .04), lines[0], font=fit(ld, lines[0], "Poppins-Bold.ttf", r * .40, r * 1.5), fill=tc, anchor="mm")
        if p.get("regular") and p["regular"] > p["price"]:
            rt = "Regular " + tk(p["regular"]); rfo = fit(ld, rt, "Poppins-Medium.ttf", r * .15, r * 1.2); rw = ld.textlength(rt, font=rfo) / S
            strike(ld, c - rw / 2, c + r * .26, rt, rfo, tc)
        Lp = Lp.rotate(p.get("pang", 9), expand=True, resample=Image.BICUBIC)
        _paste_c(img, Lp, cx, cy)
        if p.get("chip"):
            _starburst(img, p.get("cx", 880), p.get("cy", 770), p.get("cr", 108), p.get("chipc", (255, 210, 70)), ink, p["chip"], ang=p.get("cang", -10))
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES34 = {"BQ": template_bq, "BR": template_br}
