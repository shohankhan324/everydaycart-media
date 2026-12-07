"""Style set 32 (added 7 Dec 2026):
BM kantha quilt poster (nakshi kantha inspired, flat only: a stitched header band, a patchwork of solid fabric patches
with running-stitch borders and small stitched flowers, the product on a big round patch ringed by running stitches and
the price on a tilted sewn-on label with stitched edges),
BN jigsaw puzzle poster (solid colour with small scattered puzzle pieces; the product sits in a big white jigsaw piece
with knobs and sockets and a solid offset shadow, and the price is a second, interlocking accent piece; collection mode
fits three pieces together in a row, each with its product, name and price).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw, ImageFilter
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _put, _tagpill
from render_styles23 import _card
from render_styles16 import _paste_c
from render_styles31 import _headline

WHITE = (255, 255, 255)


# ---------------- stitch helpers ----------------
def _dash_line(d, x0, y0, x1, y1, col, dash=14, gap=9, w=3):
    L = math.hypot(x1 - x0, y1 - y0)
    if L == 0: return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L; t = 0
    while t < L:
        e = min(t + dash, L)
        d.line(P(x0 + ux * t, y0 + uy * t, x0 + ux * e, y0 + uy * e), fill=col, width=int(w * S))
        t += dash + gap


def _dash_rect(d, x0, y0, x1, y1, col, **k):
    _dash_line(d, x0, y0, x1, y0, col, **k); _dash_line(d, x1, y0, x1, y1, col, **k)
    _dash_line(d, x1, y1, x0, y1, col, **k); _dash_line(d, x0, y1, x0, y0, col, **k)


def _dash_circle(d, cx, cy, r, col, dash=14, gap=9, w=3):
    n = max(8, int(2 * math.pi * r / (dash + gap)))
    for k in range(n):
        a0 = 2 * math.pi * k / n; a1 = a0 + 2 * math.pi * dash / (dash + gap) / n
        pts = []
        for j in range(5):
            a = a0 + (a1 - a0) * j / 4; pts += [cx + r * math.cos(a), cy + r * math.sin(a)]
        d.line(P(*pts), fill=col, width=int(w * S))


def _stitch_flower(d, cx, cy, r, col, centre, w=3):
    for k in range(6):
        a = 2 * math.pi * k / 6
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        _dash_line(d, cx + r * .3 * math.cos(a), cy + r * .3 * math.sin(a), x1, y1, col, dash=8, gap=6, w=w)
        d.ellipse(P(x1 - 4, y1 - 4, x1 + 4, y1 + 4), fill=col)
    d.ellipse(P(cx - r * .2, cy - r * .2, cx + r * .2, cy + r * .2), fill=centre)


# ---------------- Template BM: kantha quilt poster ----------------
def template_bm(p):
    bg = p.get("bg", (30, 50, 100)); ink = p.get("ink", (28, 28, 44)); acc = p.get("acc", (255, 200, 70))
    patches = p.get("patches", [(220, 90, 110), (250, 200, 80), (80, 160, 150), (240, 150, 100)])
    thread = p.get("thread", WHITE)
    CY = p.get("card_y", 1010); HB = p.get("head_b", 262)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    # patchwork between the header band and the card
    cols, rows = 4, 4; y0 = HB; gh = (CY + 30 - y0) / rows; gw = W0 / cols
    k = 0
    for j in range(rows):
        for i in range(cols):
            col = patches[(i * 3 + j * 2 + (j % 2)) % len(patches)]
            x0_, y0_ = i * gw, y0 + j * gh
            d.rectangle(P(x0_, y0_, x0_ + gw, y0_ + gh), fill=col)
            tc = mix(col, thread, .55)
            _dash_rect(d, x0_ + 12, y0_ + 12, x0_ + gw - 12, y0_ + gh - 12, tc, dash=12, gap=8, w=2.6)
            if (i + j) % 2 == 0:
                _stitch_flower(d, x0_ + gw / 2, y0_ + gh / 2, 26, tc, mix(col, ink, .25), w=2.6)
            else:
                for q in (-1, 1):   # little stitched leaves
                    _dash_line(d, x0_ + gw / 2 - 30, y0_ + gh / 2 + q * 14, x0_ + gw / 2 + 30, y0_ + gh / 2 - q * 14, tc, dash=8, gap=6, w=2.6)
    # seams between patches
    for i in range(1, cols): d.line(P(i * gw, y0, i * gw, CY + 30), fill=mix(bg, ink, .3), width=int(3 * S))
    for j in range(1, rows): d.line(P(0, y0 + j * gh, W0, y0 + j * gh), fill=mix(bg, ink, .3), width=int(3 * S))
    # header band
    d.rectangle(P(0, 0, W0, HB), fill=bg)
    _dash_line(d, 24, HB - 18, W0 - 24, HB - 18, mix(bg, thread, .6), dash=16, gap=10, w=3)
    d.rectangle(P(0, HB, W0, HB + 8), fill=acc)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, acc, _on(acc), size=20)
    _headline(d, p, 48, 106, WHITE, p.get("h2c", acc), W0 - 100, size=56)
    # big round patch
    mcx, mcy = p.get("mcx", W0 / 2 - 40), p.get("mcy", (HB + CY) / 2 - 6); r = p.get("r", 300)
    d.ellipse(P(mcx - r + 12, mcy - r + 14, mcx + r + 12, mcy + r + 14), fill=mix(bg, ink, .45))
    d.ellipse(P(mcx - r, mcy - r, mcx + r, mcy + r), fill=p.get("disc", (255, 250, 240)))
    d.ellipse(P(mcx - r + 10, mcy - r + 10, mcx + r - 10, mcy + r - 10), fill=p.get("disc2", mix(acc, WHITE, .72)))
    _dash_circle(d, mcx, mcy, r - 22, p.get("ringc", mix(bg, WHITE, .2)), dash=13, gap=9, w=3)
    _dash_circle(d, mcx, mcy, r - 38, p.get("ringc2", mix(acc, ink, .2)), dash=6, gap=8, w=2.4)
    _put(img, p["img"], mcx + p.get("dx", 0), mcy + p.get("dy", 0), p.get("maxw", r * 1.42), p.get("maxh", r * 1.42), p.get("ang", 0))
    # sewn-on price label (tilted)
    lw, lh = p.get("lab_w", 300), p.get("lab_h", 176); pad = 24
    L = Image.new("RGBA", P(lw + 2 * pad, lh + 2 * pad), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    lab = p.get("lab", acc); lc = _on(lab)
    ld.rounded_rectangle(P(pad + 9, pad + 11, pad + lw + 9, pad + lh + 11), radius=18 * S, fill=ink)
    ld.rounded_rectangle(P(pad, pad, pad + lw, pad + lh), radius=18 * S, fill=lab)
    _dash_rect(ld, pad + 12, pad + 12, pad + lw - 12, pad + lh - 12, mix(lab, lc, .6), dash=10, gap=7, w=2.6)
    ld.text(P(pad + lw / 2, pad + 42), p.get("plabel", "ONLY"), font=f("Poppins-Bold.ttf", 19), fill=lc, anchor="mm")
    pt = tk(p["price"]); ld.text(P(pad + lw / 2, pad + lh / 2 + 4), pt, font=fit(ld, pt, "Poppins-Bold.ttf", 52, lw - 60), fill=lc, anchor="mm")
    if p.get("regular") and p["regular"] > p["price"]:
        rt = "Regular " + tk(p["regular"]); rfo = fit(ld, rt, "Poppins-Medium.ttf", 21, lw - 70); rw = ld.textlength(rt, font=rfo) / S
        strike(ld, pad + lw / 2 - rw / 2, pad + lh - 54, rt, rfo, lc)
    _paste_c(img, L.rotate(p.get("lab_ang", 7), expand=True, resample=Image.BICUBIC), p.get("lab_x", W0 - 210), p.get("lab_y", CY - 150))
    d = ImageDraw.Draw(img)
    d.rectangle(P(0, CY - 10, W0, H0), fill=bg)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BN: jigsaw puzzle poster ----------------
def _piece_mask(w, h, sides, k=None, kpos=.5):
    """sides: dict top/right/bottom/left -> 1 knob out, -1 socket in, 0 flat; kpos = knob position down the left/right sides."""
    k = k or min(w, h) * .2; m = k * 1.05
    Wm, Hm = w + 2 * m, h + 2 * m
    M = Image.new("L", P(Wm, Hm), 0); d = ImageDraw.Draw(M)
    d.rounded_rectangle(P(m, m, m + w, m + h), radius=14 * S, fill=255)
    cen = {"top": (m + w / 2, m), "bottom": (m + w / 2, m + h), "left": (m, m + h * kpos), "right": (m + w, m + h * kpos)}
    out = {"top": (0, -1), "bottom": (0, 1), "left": (-1, 0), "right": (1, 0)}
    r = k / 2
    for s, v in sides.items():
        if not v: continue
        cx, cy = cen[s]; dx, dy = out[s]
        cx += dx * r * .72 * v; cy += dy * r * .72 * v
        d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=255 if v > 0 else 0)
        if v > 0:   # neck
            nx, ny = cen[s]
            if dx: d.rectangle(P(min(nx, cx), cy - r * .5, max(nx, cx), cy + r * .5), fill=255)
            else: d.rectangle(P(cx - r * .5, min(ny, cy), cx + r * .5, max(ny, cy)), fill=255)
    return M, m


def _piece(img, cx, cy, w, h, sides, fill, ink, shadow=(12, 14), border=5, ang=0, k=None, kpos=.5):
    """Paste a flat jigsaw piece whose body is centred at (cx, cy). Returns the body box."""
    M, m = _piece_mask(w, h, sides, k, kpos)
    pad = 30; Wm, Hm = M.size
    L = Image.new("RGBA", (Wm + 2 * pad * S, Hm + 2 * pad * S), (0, 0, 0, 0))
    Mp = Image.new("L", L.size, 0); Mp.paste(M, (pad * S, pad * S))
    big = Mp.filter(ImageFilter.MaxFilter(int(border * S) * 2 + 1)) if border else Mp
    sh = Image.new("L", L.size, 0); sh.paste(big, (int(shadow[0] * S), int(shadow[1] * S)))
    L.paste(Image.new("RGBA", L.size, ink + (255,)), (0, 0), sh)
    L.paste(Image.new("RGBA", L.size, ink + (255,)), (0, 0), big)
    L.paste(Image.new("RGBA", L.size, fill + (255,)), (0, 0), Mp)
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    # body centre of the layer = layer centre (mask is symmetric around the body), shadow shifts slightly
    _paste_c(img, L, cx + shadow[0] / 2 * 0, cy)
    return (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


def _scatter(d, bg, ink, CY):
    col = mix(bg, WHITE, .14)
    for (x, y, s, a) in ((70, 300, 44, 0), (1010, 250, 40, 1), (60, 760, 38, 1), (1020, 640, 46, 0), (980, 930, 34, 1), (120, 960, 30, 0)):
        if y > CY - 30: continue
        d.rounded_rectangle(P(x - s / 2, y - s / 2, x + s / 2, y + s / 2), radius=5 * S, fill=col)
        r = s * .2
        if a: d.ellipse(P(x + s / 2 - r * .3, y - r, x + s / 2 + r * 1.7, y + r), fill=col); d.ellipse(P(x - r, y - s / 2 - r * 1.7, x + r, y - s / 2 + r * .3), fill=col)
        else: d.ellipse(P(x - r, y + s / 2 - r * .3, x + r, y + s / 2 + r * 1.7), fill=col); d.ellipse(P(x - s / 2 - r * 1.7, y - r, x - s / 2 + r * .3, y + r), fill=col)


def template_bn(p):
    bg = p.get("bg", (40, 70, 180)); ink = p.get("ink", (24, 26, 44)); acc = p.get("acc", (255, 214, 64))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    _scatter(d, bg, ink, CY)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, acc, _on(acc), size=20)
    top = _headline(d, p, 48, 106, WHITE, p.get("h2c", acc), W0 - 100, size=56)
    items = p.get("items")
    if items:
        n = len(items); pw, ph = p.get("pw", 322), p.get("ph", 540); gap = 0
        x_start = W0 / 2 - (n * pw) / 2 + pw / 2; pcy = p.get("pcy", top + 100 + ph / 2)
        dr = pw * .36; dtop = pcy - ph / 2 + 34; py_rel = 34 + 2 * dr + 42 + 84 + 12
        kp = py_rel / ph
        fills = p.get("fills", [WHITE] * n)
        for i, it in reversed(list(enumerate(items))):   # right to left: each knob sits over its neighbour's socket
            cx = x_start + i * pw
            sides = {"top": (1 if i % 2 == 0 else -1), "bottom": (-1 if i % 2 == 0 else 1),
                     "left": (0 if i == 0 else -1), "right": (0 if i == n - 1 else 1)}
            _piece(img, cx, pcy, pw - 4, ph, sides, fills[i], ink, border=4, k=72, kpos=kp)
        d = ImageDraw.Draw(img)
        for i, it in enumerate(items):
            cx = x_start + i * pw; fl = fills[i]
            dcy = dtop + dr
            d.ellipse(P(cx - dr, dcy - dr, cx + dr, dcy + dr), fill=it.get("disc", mix(acc, WHITE, .7)))
            _put(img, it["img"], cx + it.get("dx", 0), dcy + it.get("dy", 0), it.get("mw", dr * 1.85), it.get("mh", dr * 1.85))
            d = ImageDraw.Draw(img)
            ny = dcy + dr + 42
            d.text(P(cx, ny), it["name"], font=fit(d, it["name"], "Poppins-Bold.ttf", 27, pw - 50), fill=ink, anchor="mm")
            if it.get("sub"):
                d.text(P(cx, ny + 32), it["sub"], font=fit(d, it["sub"], "Poppins-Medium.ttf", 19, pw - 50), fill=mix(ink, fl, .4), anchor="mm")
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 31); tw = d.textlength(pt, font=pf) / S
            py = ny + 84 + 12; pc = it.get("pc", bg)
            d.rounded_rectangle(P(cx - tw / 2 - 22, py - 26, cx + tw / 2 + 22, py + 26), radius=26 * S, fill=pc)
            d.text(P(cx, py), pt, font=pf, fill=_on(pc), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
                strike(d, cx - rw / 2, py + 36, rt, rfo, mix(ink, fl, .4))
    else:
        pw, ph = p.get("pw", 560), p.get("ph", 560); pcx = p.get("pcx", W0 / 2 - 110); pcy = p.get("pcy", 620)
        _piece(img, pcx, pcy, pw, ph, {"top": 1, "right": -1, "bottom": -1, "left": 1}, WHITE, ink, k=118)
        d = ImageDraw.Draw(img)
        r = pw * .43
        d.ellipse(P(pcx - r, pcy - r, pcx + r, pcy + r), fill=p.get("disc", mix(acc, WHITE, .7)))
        _put(img, p["img"], pcx + p.get("dx", 0), pcy + p.get("dy", 0), p.get("maxw", r * 1.7), p.get("maxh", r * 1.7), p.get("ang", 0))
        # price piece, fitting into the right socket
        qw, qh = p.get("qw", 300), p.get("qh", 250); qcx = pcx + pw / 2 + qw / 2 + 4; qcy = p.get("qcy", pcy + 40)
        tok = p.get("tok", acc); tc = _on(tok)
        _piece(img, qcx, qcy, qw, qh, {"top": 0, "right": 0, "bottom": 1, "left": 1}, tok, ink, k=118, kpos=.5 - 40 / qh)
        d = ImageDraw.Draw(img)
        d.text(P(qcx, qcy - 70), p.get("plabel", "ONLY"), font=f("Poppins-Bold.ttf", 21), fill=tc, anchor="mm")
        pt = tk(p["price"]); d.text(P(qcx, qcy - 8), pt, font=fit(d, pt, "Poppins-Bold.ttf", 56, qw - 50), fill=tc, anchor="mm")
        if p.get("regular") and p["regular"] > p["price"]:
            rt = "Regular " + tk(p["regular"]); rfo = fit(d, rt, "Poppins-Medium.ttf", 22, qw - 60); rw = d.textlength(rt, font=rfo) / S
            strike(d, qcx - rw / 2, qcy + 40, rt, rfo, tc)
        elif p.get("pnote"):
            d.text(P(qcx, qcy + 56), p["pnote"], font=fit(d, p["pnote"], "Poppins-Medium.ttf", 22, qw - 50), fill=tc, anchor="mm")
        # small feature piece above it
        if p.get("chip"):
            ccx, ccy = qcx + p.get("chip_dx", 26), p.get("chip_y", pcy - 215)
            cf = p.get("chipc", mix(bg, WHITE, .85))
            _piece(img, ccx, ccy, 230, 150, {"top": 0, "right": 0, "bottom": 1, "left": 0}, cf, ink, k=60, border=4)
            d = ImageDraw.Draw(img)
            for li, t in enumerate(p["chip"]):
                d.text(P(ccx, ccy - 20 + li * 40), t, font=fit(d, t, "Poppins-Bold.ttf", 28 if li == 0 else 21, 190), fill=ink, anchor="mm")
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES32 = {"BM": template_bm, "BN": template_bn}
