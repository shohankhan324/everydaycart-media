"""Style set 24 (added 29 Nov 2026):
AW cosy window poster (flat striped wallpaper, a big window with a curtain rod and two flat curtains held by tie backs,
day mode shows a sun and flat clouds, night mode a crescent moon and sparkle stars; the product stands on the window
sill, a tilted price card hangs from a nail on the frame by two strings, left aligned headline above, rounded info
card with Bangla line, title and tick chips below; collection mode stands two or three products on the sill, each with
a name and price chip on the sill front),
AX comic strip poster (flat halftone dot background, three comic panels with thick ink borders and solid offset
shadows: a speech bubble panel with the problem, a jagged burst panel with the answer, and a wide panel with flat
action rays behind the product, a caption box with the product name and a starburst price; info card below).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, wrap, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles16 import _paste_c
from render_styles19 import _lum, _on
from render_styles20 import _tagpill, _stand
from render_styles23 import _sparkle, _headline, _card

WHITE = (255, 255, 255)


def _bez(p0, p1, p2, n=24):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]


def _poly(d, pts, **kw):
    d.polygon([P(x, y) for x, y in pts], **kw)


def _cloud(d, x, y, s, col):
    for dx, dy, r in ((0, 0, .5), (.45, -.25, .55), (.95, 0, .45)):
        d.ellipse(P(x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s), fill=col)
    d.rounded_rectangle(P(x - .5 * s, y - .05 * s, x + 1.4 * s, y + .5 * s), radius=.25 * s * S, fill=col)


def _curtain(d, x_out, x_in, top, bot, tie_y, col, fold, band, left=True):
    """Flat curtain: straight outer edge, inner edge pulled in at the tie back."""
    sgn = 1 if left else -1
    pull = x_out + sgn * 46
    inner = _bez((x_in, top), (x_in, tie_y - 120), (pull, tie_y)) + _bez((pull, tie_y), (pull + sgn * 30, tie_y + 90), (x_in - sgn * 20, bot))[1:]
    _poly(d, [(x_out, top)] + inner + [(x_out, bot)], fill=col)
    for k in (.33, .66):
        xi = x_out + (x_in - x_out) * k; xp = x_out + (pull - x_out) * k
        line = _bez((xi, top + 8), (xi, tie_y - 120), (xp, tie_y)) + _bez((xp, tie_y), (xp + sgn * 20, tie_y + 90), (x_out + (x_in - sgn * 20 - x_out) * k, bot - 6))[1:]
        d.line([P(x, y) for x, y in line], fill=fold, width=3 * S, joint="curve")
    bx0, bx1 = sorted((x_out - sgn * 6, pull + sgn * 14))
    d.rounded_rectangle(P(bx0, tie_y - 16, bx1, tie_y + 16), radius=10 * S, fill=band)


def _price_card(img, cx, cy, w, h, ang, fill, ink, acc, price, regular, label, nail):
    pad = 30
    L = Image.new("RGBA", P(w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle(P(pad + 10, pad + 12, pad + w + 10, pad + h + 12), radius=22 * S, fill=ink)
    d.rounded_rectangle(P(pad, pad, pad + w, pad + h), radius=22 * S, fill=fill)
    d.rounded_rectangle(P(pad + 12, pad + 12, pad + w - 12, pad + h - 12), radius=14 * S, outline=mix(fill, ink, .35), width=2 * S)
    tc = _on(fill)
    d.ellipse(P(pad + w / 2 - 9, pad + 22, pad + w / 2 + 9, pad + 40), fill=mix(fill, ink, .5))
    d.text(P(pad + w / 2, pad + h * .34), label, font=f("Poppins-Bold.ttf", 22), fill=acc if _lum(fill) < 150 else ink, anchor="mm")
    pt = tk(price)
    d.text(P(pad + w / 2, pad + h * .58), pt, font=fit(d, pt, "Poppins-Bold.ttf", 54, w - 44), fill=tc, anchor="mm")
    if regular and regular > price:
        rt = "Regular " + tk(regular); rfo = fit(d, rt, "Poppins-Medium.ttf", 21, w - 50); rw = d.textlength(rt, font=rfo) / S
        strike(d, pad + w / 2 - rw / 2, pad + h * .76, rt, rfo, tc)
    lay = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    # strings from the nail to the hole
    a = math.radians(-ang); hx, hy = 0, -h / 2 + 31
    tx = cx + hx * math.cos(a) - hy * math.sin(a); ty = cy + hx * math.sin(a) + hy * math.cos(a)
    d0 = ImageDraw.Draw(img)
    d0.line(P(nail[0], nail[1], tx, ty), fill=ink, width=3 * S)
    _paste_c(img, lay, cx, cy)
    d0 = ImageDraw.Draw(img)
    d0.ellipse(P(nail[0] - 10, nail[1] - 10, nail[0] + 10, nail[1] + 10), fill=ink)
    d0.ellipse(P(nail[0] - 4, nail[1] - 4, nail[0] + 4, nail[1] + 4), fill=mix(ink, WHITE, .5))


# ---------------- Template AW: cosy window poster ----------------
def template_aw(p):
    bg = p.get("bg", (246, 226, 200)); ink = p.get("ink", (34, 28, 40)); acc = p.get("acc", (226, 84, 70))
    night = p.get("night", False)
    sky = p.get("sky", (36, 44, 96) if night else (150, 212, 250)); frame = p.get("frame", WHITE)
    cur = p.get("curtain", acc); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    stripe = p.get("stripe", mix(bg, WHITE, .14) if _lum(bg) < 200 else mix(bg, ink, .05))
    for x in range(0, W0, 72): d.rectangle(P(x, 0, x + 30, H0), fill=stripe)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, ink, WHITE, size=20)
    top = _headline(d, p, bg, ink, y=108) + 34
    wx0, wx1 = 150, W0 - 150; wy0 = top + 26; sill = CY - 70; fw = 22
    # window frame + sky
    d.rectangle(P(wx0 + 12, wy0 + 14, wx1 + 12, sill + 14), fill=mix(bg, ink, .25))
    d.rectangle(P(wx0, wy0, wx1, sill), fill=frame)
    gx0, gy0, gx1, gy1 = wx0 + fw, wy0 + fw, wx1 - fw, sill
    d.rectangle(P(gx0, gy0, gx1, gy1), fill=sky)
    if night:
        mx, my, mr = p.get("moon_xy", (gx1 - 120, gy0 + 100)) + (56,)
        d.ellipse(P(mx - mr, my - mr, mx + mr, my + mr), fill=p.get("moon", (255, 230, 150)))
        d.ellipse(P(mx - mr + 30, my - mr - 14, mx + mr + 30, my + mr - 14), fill=sky)
        for (sx, sy, sr) in p.get("stars", [(gx0 + 70, gy0 + 70, 16), (gx0 + 200, gy0 + 150, 10), (gx1 - 240, gy0 + 60, 12),
                                             (gx0 + 120, gy0 + 270, 9), (gx1 - 70, gy0 + 250, 11), (gx0 + 330, gy0 + 60, 8)]):
            _sparkle(d, sx, sy, sr, p.get("star", (255, 240, 190)))
    else:
        sx_, sy_, sr_ = gx1 - 120, gy0 + 104, 58
        d.ellipse(P(sx_ - sr_ - 22, sy_ - sr_ - 22, sx_ + sr_ + 22, sy_ + sr_ + 22), fill=mix(sky, (255, 236, 160), .45))
        d.ellipse(P(sx_ - sr_, sy_ - sr_, sx_ + sr_, sy_ + sr_), fill=p.get("sun", (255, 208, 70)))
        _cloud(d, gx0 + 70, gy0 + 90, 80, WHITE); _cloud(d, gx1 - 330, gy0 + 230, 60, mix(sky, WHITE, .7))
    # muntins
    mc = frame; mxc = (wx0 + wx1) / 2; myc = gy0 + (gy1 - gy0) * .42
    d.rectangle(P(mxc - 7, gy0, mxc + 7, gy1), fill=mc); d.rectangle(P(gx0, myc - 7, gx1, myc + 7), fill=mc)
    # curtains + rod
    rod_y = wy0 - 18; tie = wy0 + (sill - wy0) * .58
    _curtain(d, wx0 - 60, wx0 + 120, rod_y + 8, sill - 4, tie, cur, mix(cur, ink, .22), p.get("band", WHITE), True)
    _curtain(d, wx1 + 60, wx1 - 120, rod_y + 8, sill - 4, tie, cur, mix(cur, ink, .22), p.get("band", WHITE), False)
    rodc = p.get("rod", ink)
    d.rounded_rectangle(P(wx0 - 90, rod_y - 8, wx1 + 90, rod_y + 8), radius=8 * S, fill=rodc)
    for kx in (wx0 - 92, wx1 + 92): d.ellipse(P(kx - 16, rod_y - 16, kx + 16, rod_y + 16), fill=rodc)
    for k in range(9):
        rx = wx0 - 50 + k * 22 if k < 5 else wx1 + 50 - (k - 5) * 22
        d.ellipse(P(rx - 9, rod_y - 4, rx + 9, rod_y + 14), outline=rodc, width=3 * S)
    # sill
    sc = p.get("sill", mix(frame, ink, .12))
    d.rectangle(P(wx0 - 70, sill - 4, wx1 + 70, sill + 14), fill=frame)
    d.rectangle(P(wx0 - 56, sill + 14, wx1 + 56, sill + 52), fill=sc)
    items = p.get("items")
    if items:
        n = len(items); xs = p.get("xs", [gx0 + (gx1 - gx0) * (i + .5) / n for i in range(n)])
        for k, it in enumerate(items):
            mw, mh = it.get("mw", (gx1 - gx0) / n - 40), it.get("mh", sill - gy0 - 70)
            _stand(img, it["img"], xs[k], sill + 2, mw, mh)
        d = ImageDraw.Draw(img)
        for k, it in enumerate(items):
            t = it["name"] + "  " + tk(it["price"]); cf = fit(d, t, "Poppins-Bold.ttf", 21, (wx1 - wx0) / n - 10)
            tw = d.textlength(t, font=cf) / S
            pc = it.get("chip", acc)
            d.rounded_rectangle(P(xs[k] - tw / 2 - 18, sill + 16, xs[k] + tw / 2 + 18, sill + 50), radius=17 * S, fill=pc)
            d.text(P(xs[k], sill + 33), t, font=cf, fill=_on(pc), anchor="mm")
    else:
        pcx = p.get("pcx", gx0 + (gx1 - gx0) * .36)
        _stand(img, p["img"], pcx, sill + 2 + p.get("dy", 0), p.get("maxw", 420), p.get("maxh", sill - gy0 - 60))
        nail = (p.get("nx", gx1 - 150), gy0 + 18 if not p.get("nail_y") else p["nail_y"])
        _price_card(img, nail[0] + p.get("cdx", 0), p.get("cy", (gy0 + sill) / 2 + 60), p.get("cw", 250), p.get("ch", 210), p.get("cang", 6),
                    p.get("card_fill", (255, 250, 238)), ink, acc, p["price"], p.get("regular"), p.get("plabel", "ONLY"), nail)
        d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, acc, CY)
    return rf.finish(img, p["out"])


# ---------------- Template AX: comic strip poster ----------------
def _panel(img, box, fill, ink, bw=7, off=12):
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box
    d.rectangle(P(x0 + off, y0 + off, x1 + off, y1 + off), fill=ink)
    d.rectangle(P(x0, y0, x1, y1), fill=ink)
    d.rectangle(P(x0 + bw, y0 + bw, x1 - bw, y1 - bw), fill=fill)


def _burst(d, cx, cy, r, n, fill, ink, ratio=.78, rot=0, outline=6):
    pts = []
    for k in range(2 * n):
        rr = r if k % 2 == 0 else r * ratio; t = math.pi * k / n + rot
        pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t)))
    _poly(d, [(x + 10, y + 12) for x, y in pts], fill=ink)
    _poly(d, pts, fill=fill, outline=ink, width=outline * S)


def _dots(d, box, col, step=26, r=5):
    x0, y0, x1, y1 = box; row = 0; y = y0 + step / 2
    while y < y1:
        x = x0 + step / 2 + (step / 2 if row % 2 else 0)
        while x < x1:
            d.ellipse(P(x - r, y - r, x + r, y + r), fill=col); x += step
        y += step * .87; row += 1


def template_ax(p):
    bg = p.get("bg", (255, 214, 64)); ink = p.get("ink", (22, 20, 30)); acc = p.get("acc", (230, 50, 70))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    _dots(d, (0, 0, W0, H0), mix(bg, WHITE, .22) if _lum(bg) < 200 else mix(bg, ink, .07), 30, 4)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, ink, WHITE, size=20)
    # panel 1: speech bubble problem
    A = (40, 112, 560, 420); B = (580, 112, W0 - 52, 420); C = (40, 440, W0 - 52, CY - 34)
    _panel(img, A, p.get("pa", WHITE), ink); _panel(img, B, p.get("pb", acc), ink); _panel(img, C, p.get("pc", (120, 200, 255)), ink)
    d = ImageDraw.Draw(img)
    # caption box panel 1
    cap1 = p.get("cap1", "MEANWHILE...")
    cf = f("Poppins-Bold.ttf", 20); cw = d.textlength(cap1, font=cf) / S + 30
    d.rectangle(P(A[0] + 7, A[1] + 7, A[0] + 7 + cw, A[1] + 47), fill=p.get("capc", (255, 236, 120)))
    d.line(P(A[0] + 7, A[1] + 47, A[0] + 7 + cw, A[1] + 47), fill=ink, width=4 * S)
    d.line(P(A[0] + 7 + cw, A[1] + 7, A[0] + 7 + cw, A[1] + 47), fill=ink, width=4 * S)
    d.text(P(A[0] + 22, A[1] + 27), cap1, font=cf, fill=ink, anchor="lm")
    bx0, by0, bx1, by1 = A[0] + 34, A[1] + 70, A[2] - 34, A[3] - 60
    tail = [(bx0 + 70, by1 - 12), (bx0 + 40, A[3] - 22), (bx0 + 140, by1 - 6)]
    _poly(d, tail, fill=WHITE, outline=ink, width=5 * S)
    d.rounded_rectangle(P(bx0, by0, bx1, by1), radius=60 * S, fill=WHITE, outline=ink, width=5 * S)
    _poly(d, [(tail[0][0] + 6, by1 - 8), (tail[2][0] - 8, by1 - 6), (tail[0][0] + 20, by1 - 2)], fill=WHITE)
    d.line(P(tail[0][0] + 4, by1 - 2.5, tail[2][0] - 4, by1 - 2.5), fill=WHITE, width=5 * S)
    lines = p["p1"]
    tf = f("Poppins-Bold.ttf", 40)
    for l in lines: tf = fit(d, l, "Poppins-Bold.ttf", tf.size / S, bx1 - bx0 - 60)
    lh = tf.size / S * 1.1; ty = (by0 + by1) / 2 - lh * (len(lines) - 1) / 2
    for i, l in enumerate(lines):
        d.text(P((bx0 + bx1) / 2, ty + i * lh), l, font=tf, fill=ink if i == 0 else p.get("p1c", acc), anchor="mm")
    # panel 2: burst answer
    bcx, bcy = (B[0] + B[2]) / 2, (B[1] + B[3]) / 2
    pbc = p.get("pb", acc)
    R = Image.new("RGBA", P(B[2] - B[0] - 14, B[3] - B[1] - 14), (0, 0, 0, 0)); rd = ImageDraw.Draw(R)
    rcx, rcy = (B[2] - B[0] - 14) / 2, (B[3] - B[1] - 14) / 2
    for i in range(16):
        t0 = math.radians(i * 22.5); t1 = math.radians(i * 22.5 + 9)
        rd.polygon(P(rcx, rcy, rcx + 600 * math.cos(t0), rcy + 600 * math.sin(t0), rcx + 600 * math.cos(t1), rcy + 600 * math.sin(t1)), fill=mix(pbc, WHITE, .18) + (255,))
    img.alpha_composite(R, (int((B[0] + 7) * S), int((B[1] + 7) * S))); d = ImageDraw.Draw(img)
    _burst(d, bcx, bcy, 132, 14, p.get("burst", (255, 236, 120)), ink, .74, .1)
    w1, w2 = p["p2"]
    f1 = fit(d, w1, "Poppins-Bold.ttf", 48, 168)
    d.text(P(bcx, bcy - 14), w1, font=f1, fill=ink, anchor="mm")
    f2 = fit(d, w2, "Poppins-Bold.ttf", 22, B[2] - B[0] - 60); tw2 = d.textlength(w2, font=f2) / S + 34
    d.rectangle(P(B[2] - 7 - tw2, B[3] - 51, B[2] - 7, B[3] - 7), fill=p.get("capc", (255, 236, 120)))
    d.line(P(B[2] - 7 - tw2, B[3] - 51, B[2] - 7, B[3] - 51), fill=ink, width=4 * S)
    d.line(P(B[2] - 7 - tw2, B[3] - 51, B[2] - 7 - tw2, B[3] - 7), fill=ink, width=4 * S)
    d.text(P(B[2] - 7 - tw2 / 2, B[3] - 29), w2, font=f2, fill=ink, anchor="mm")
    # panel 3: action rays + product
    pc = p.get("pc", (120, 200, 255))
    cw_, ch_ = C[2] - C[0] - 14, C[3] - C[1] - 14
    R = Image.new("RGBA", P(cw_, ch_), (0, 0, 0, 0)); rd = ImageDraw.Draw(R)
    ocx, ocy = cw_ * p.get("ox", .4), ch_ * .52
    for i in range(24):
        t0 = math.radians(i * 15); t1 = math.radians(i * 15 + 5)
        rd.polygon(P(ocx, ocy, ocx + 1200 * math.cos(t0), ocy + 1200 * math.sin(t0), ocx + 1200 * math.cos(t1), ocy + 1200 * math.sin(t1)), fill=mix(pc, WHITE, .3) + (255,))
    img.alpha_composite(R, (int((C[0] + 7) * S), int((C[1] + 7) * S))); d = ImageDraw.Draw(img)
    pcx, pcy = C[0] + 7 + ocx, C[1] + 7 + ocy
    rr = min(ch_ * .40, 220)
    d.ellipse(P(pcx - rr, pcy - rr, pcx + rr, pcy + rr), fill=p.get("disc", WHITE), outline=ink, width=5 * S)
    from render_styles20 import _put
    _put(img, p["img"], pcx + p.get("dx", 0), pcy + p.get("dy", 0), p.get("maxw", 520), p.get("maxh", ch_ - 70), p.get("ang", 0))
    d = ImageDraw.Draw(img)
    # caption box with product short name
    nm = p.get("name_box", "")
    if nm:
        nf = fit(d, nm, "Poppins-Bold.ttf", 24, 420); nw = d.textlength(nm, font=nf) / S + 34
        d.rectangle(P(C[0] + 7, C[1] + 7, C[0] + 7 + nw, C[1] + 53), fill=p.get("capc", (255, 236, 120)))
        d.line(P(C[0] + 7, C[1] + 53, C[0] + 7 + nw, C[1] + 53), fill=ink, width=4 * S)
        d.line(P(C[0] + 7 + nw, C[1] + 7, C[0] + 7 + nw, C[1] + 53), fill=ink, width=4 * S)
        d.text(P(C[0] + 24, C[1] + 30), nm, font=nf, fill=ink, anchor="lm")
    # starburst price
    sx, sy, sr = p.get("sx", C[2] - 180), p.get("sy", (C[1] + C[3]) / 2 + 40), p.get("sr", 150)
    _burst(d, sx, sy, sr, 18, p.get("pricec", acc), ink, .84, .05)
    tc = _on(p.get("pricec", acc))
    d.text(P(sx, sy - sr * .36), p.get("plabel", "ONLY"), font=f("Poppins-Bold.ttf", 22), fill=tc, anchor="mm")
    pt = tk(p["price"]); d.text(P(sx, sy + 2), pt, font=fit(d, pt, "Poppins-Bold.ttf", 52, sr * 1.36), fill=tc, anchor="mm")
    if p.get("regular") and p["regular"] > p["price"]:
        rt = "Regular " + tk(p["regular"]); rfo = fit(d, rt, "Poppins-Medium.ttf", 19, sr * 1.15); rw = d.textlength(rt, font=rfo) / S
        strike(d, sx - rw / 2, sy + sr * .3, rt, rfo, tc)
    _card(d, p, bg, ink, acc, CY)
    return rf.finish(img, p["out"])


TEMPLATES24 = {"AW": template_aw, "AX": template_ax}
