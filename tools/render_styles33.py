"""Style set 33 (added 8 Dec 2026):
BO rickshaw art panel (inspired by Bangladeshi rickshaw art, flat only: a tall arched panel with a thick border ringed by
alternating coloured dots, a scalloped inner arch, layered flat flowers and leaves in the corners, a triangle fringe
under the panel, the product on a round disc and the price in a big flower medallion; collection mode lines up three
smaller arched panels, each with its product, name and price pill),
BP retro rainbow arches (four bold concentric rainbow bands rising from the info card, flat sparkles and dots, the
product standing big in the middle, a tilted rounded price badge with a stripe and a small feature pill).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _put, _tagpill
from render_styles23 import _card, _sparkle
from render_styles16 import _paste_c
from render_styles31 import _headline

WHITE = (255, 255, 255)
RED, YEL, GRN, PNK, BLU = (222, 44, 64), (255, 202, 40), (34, 160, 96), (240, 76, 150), (40, 112, 214)


# ---------------- flat rickshaw-art motifs ----------------
def _flower(d, cx, cy, r, petal, mid, dot, n=8):
    pr = r * .40
    for k in range(n):
        a = 2 * math.pi * k / n
        x, y = cx + r * .60 * math.cos(a), cy + r * .60 * math.sin(a)
        d.ellipse(P(x - pr, y - pr, x + pr, y + pr), fill=petal)
    d.ellipse(P(cx - r * .55, cy - r * .55, cx + r * .55, cy + r * .55), fill=mid)
    d.ellipse(P(cx - r * .24, cy - r * .24, cx + r * .24, cy + r * .24), fill=dot)


def _leaf(d, cx, cy, L, wd, ang, col, vein=None):
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    pts = []
    for j in range(21):
        t = j / 20; w_ = math.sin(math.pi * t) * wd / 2
        pts += [cx + ux * L * t + nx * w_, cy + uy * L * t + ny * w_]
    for j in range(20, -1, -1):
        t = j / 20; w_ = math.sin(math.pi * t) * wd / 2
        pts += [cx + ux * L * t - nx * w_, cy + uy * L * t - ny * w_]
    d.polygon(P(*pts), fill=col)
    if vein: d.line(P(cx, cy, cx + ux * L * .85, cy + uy * L * .85), fill=vein, width=int(2.5 * S))


def _bouquet(d, cx, cy, s, cols, leaf, ang0=0):
    for k, a in enumerate((-150, -30, 90)):
        _leaf(d, cx, cy, s * 1.25, s * .5, a + ang0, leaf, mix(leaf, WHITE, .35))
    _flower(d, cx, cy, s * .62, cols[0], cols[1], cols[2])


def _arch_mask(x0, y0, x1, y1):
    w = x1 - x0; r = w / 2
    M = Image.new("L", (W, H), 0); md = ImageDraw.Draw(M)
    md.ellipse(P(x0, y0, x1, y0 + w), fill=255); md.rectangle(P(x0, y0 + r, x1, y1), fill=255)
    return M


def _arch(img, x0, y0, x1, y1, fill):
    img.paste(Image.new("RGBA", img.size, fill + (255,)), (0, 0), _arch_mask(x0, y0, x1, y1))


def _arch_path(x0, y0, x1, y1, step):
    """Points along the arch outline: left side up, arch over, right side down."""
    w = x1 - x0; r = w / 2; cx, cy = x0 + r, y0 + r; pts = []
    n = max(2, int((y1 - cy) / step))
    for j in range(n, 0, -1): pts.append((x0, cy + (y1 - cy) * j / n))
    m = max(4, int(math.pi * r / step))
    for j in range(m + 1):
        a = math.pi + math.pi * j / m; pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    for j in range(1, n + 1): pts.append((x1, cy + (y1 - cy) * j / n))
    return pts


def _rickshaw_panel(img, x0, y0, x1, y1, p, ink, bw=26, inner=None, dots=None, fringe=True, scale=1.0):
    """Arched panel: ink offset shadow, thick border with dots, scalloped inner arch, triangle fringe."""
    border = p.get("border", RED); inner = inner or p.get("inner", (255, 246, 226))
    dots = dots or p.get("dots", [YEL, WHITE, GRN, PNK])
    sh = 12 * scale
    _arch(img, x0 - bw + sh, y0 - bw + sh, x1 + bw + sh, y1 + bw + sh, ink)
    _arch(img, x0 - bw, y0 - bw, x1 + bw, y1 + bw, border)
    d = ImageDraw.Draw(img)
    rr = bw * .26
    for k, (x, y) in enumerate(_arch_path(x0 - bw / 2, y0 - bw / 2, x1 + bw / 2, y1 + bw / 2, bw * 1.25)[1:-1]):
        c = dots[k % len(dots)]; d.ellipse(P(x - rr, y - rr, x + rr, y + rr), fill=c)
    _arch(img, x0, y0, x1, y1, p.get("scallop", YEL))
    # scallops: small circles of the inner colour along an inset arch, then fill inset
    ins = 16 * scale; d = ImageDraw.Draw(img)
    sr = 13 * scale
    for (x, y) in _arch_path(x0 + ins, y0 + ins, x1 - ins, y1 + 40, sr * 1.7):
        if y > y1 - sr * 2.2: continue
        d.ellipse(P(x - sr, y - sr, x + sr, y + sr), fill=inner)
    _arch(img, x0 + ins, y0 + ins, x1 - ins, y1, inner)
    d = ImageDraw.Draw(img)
    if fringe:
        tw = 34 * scale; n = int((x1 - x0 + 2 * bw) / tw); tw = (x1 - x0 + 2 * bw) / n
        fc = p.get("fringe", [YEL, PNK, GRN, BLU])
        for k in range(n):
            tx = x0 - bw + k * tw
            d.polygon(P(tx, y1 + bw, tx + tw, y1 + bw, tx + tw / 2, y1 + bw + tw * 1.05), fill=fc[k % len(fc)])
    return d


def _medallion(img, cx, cy, r, petal, face, ink, price, regular=None, label="ONLY", ang=0, ring=WHITE):
    pad = 30; sz = 2 * r + 2 * pad
    L = Image.new("RGBA", P(sz + 14, sz + 14), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = sz / 2
    n = 14; pr = r * .26
    for ox, oy, col in ((10, 12, ink), (0, 0, petal)):
        for k in range(n):
            a = 2 * math.pi * k / n; x, y = c + ox + (r - pr * .9) * math.cos(a), c + oy + (r - pr * .9) * math.sin(a)
            d.ellipse(P(x - pr, y - pr, x + pr, y + pr), fill=col)
        d.ellipse(P(c + ox - r * .86, c + oy - r * .86, c + ox + r * .86, c + oy + r * .86), fill=col)
    d.ellipse(P(c - r * .74, c - r * .74, c + r * .74, c + r * .74), fill=face)
    d.ellipse(P(c - r * .70, c - r * .70, c + r * .70, c + r * .70), outline=ring if ring else _on(face), width=int(2.4 * S))
    tc = _on(face)
    d.text(P(c, c - r * .38), label, font=f("Poppins-Bold.ttf", r * .14), fill=tc, anchor="mm")
    pt = tk(price); d.text(P(c, c - r * .08), pt, font=fit(d, pt, "Poppins-Bold.ttf", r * .32, r * 1.1), fill=tc, anchor="mm")
    if regular and regular > price:
        rt = "Regular " + tk(regular); rfo = fit(d, rt, "Poppins-Medium.ttf", r * .12, r * .9); rw = d.textlength(rt, font=rfo) / S
        strike(d, c - rw / 2, c + r * .16, rt, rfo, tc)
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    _paste_c(img, L, cx + 5, cy + 6)


# ---------------- Template BO: rickshaw art panel ----------------
def template_bo(p):
    bg = p.get("bg", (20, 110, 110)); ink = p.get("ink", (24, 26, 40)); acc = p.get("acc", YEL)
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    # faint flat background dots
    dc = mix(bg, WHITE, .1)
    for j in range(9):
        for i in range(12):
            if (i + j) % 2: continue
            x, y = 45 + i * 90, 290 + j * 82
            if y > CY - 30: continue
            d.ellipse(P(x - 5, y - 5, x + 5, y + 5), fill=dc)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, acc, _on(acc), size=20)
    top = _headline(d, p, 48, 106, WHITE, p.get("h2c", acc), W0 - 100, size=56)
    items = p.get("items")
    if items:
        n = len(items); pw = p.get("pw", 296); gap = p.get("gap", 44); y0 = p.get("py0", top + 62); y1 = CY - 78
        xs = W0 / 2 - (n * pw + (n - 1) * gap) / 2
        borders = p.get("borders", [RED, BLU, GRN]); inners = p.get("inners", [(255, 246, 226)] * n)
        for i, it in enumerate(items):
            x0 = xs + i * (pw + gap); x1 = x0 + pw; cx = (x0 + x1) / 2
            q = dict(p); q["border"] = borders[i % len(borders)]; q["scallop"] = it.get("scallop", YEL)
            d = _rickshaw_panel(img, x0, y0, x1, y1, q, ink, bw=18, inner=inners[i % len(inners)], scale=.75, fringe=False)
            ny = y1 - 140
            dr = min(pw * .45, (ny - 60 - (y0 + 50)) / 2); dcy = (y0 + 50 + ny - 60) / 2
            d.ellipse(P(cx - dr, dcy - dr, cx + dr, dcy + dr), fill=it.get("disc", mix(q["border"], WHITE, .78)))
            _put(img, it["img"], cx + it.get("dx", 0), dcy + it.get("dy", 0), it.get("mw", dr * 1.7), it.get("mh", dr * 2.0), it.get("ang", 0))
            d = ImageDraw.Draw(img)
            ny = y1 - 150
            d.text(P(cx, ny), it["name"], font=fit(d, it["name"], "Poppins-Bold.ttf", 27, pw - 30), fill=ink, anchor="mm")
            if it.get("sub"):
                d.text(P(cx, ny + 32), it["sub"], font=fit(d, it["sub"], "Poppins-Medium.ttf", 19, pw - 30), fill=mix(ink, WHITE, .35), anchor="mm")
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 30); tw = d.textlength(pt, font=pf) / S
            py = ny + 84; pc = q["border"]
            d.rounded_rectangle(P(cx - tw / 2 - 22, py - 25, cx + tw / 2 + 22, py + 25), radius=25 * S, fill=pc)
            d.text(P(cx, py), pt, font=pf, fill=_on(pc), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
                strike(d, cx - rw / 2, py + 33, rt, rfo, mix(ink, WHITE, .35))
        # small flowers between panels and at the ends
        fl = p.get("flowers", [(PNK, YEL, RED), (YEL, RED, WHITE)])
        for i in range(n + 1):
            x = xs - gap / 2 + i * (pw + gap); y = y1 + 22 - (0 if i % 2 else 34)
            if x < 30 or x > W0 - 30: x = min(max(x, 40), W0 - 40)
            _bouquet(d, x, y, 30, fl[i % len(fl)], p.get("leaf", GRN))
    else:
        x0, x1 = p.get("px0", 74), p.get("px1", 706); y0 = p.get("py0", top + 58); y1 = CY - 92
        d = _rickshaw_panel(img, x0, y0, x1, y1, p, ink)
        cx = (x0 + x1) / 2; cy = p.get("pcy", (y0 + y1) / 2 + 30); r = p.get("r", 250)
        d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=p.get("disc", mix(p.get("border", RED), WHITE, .8)))
        d.ellipse(P(cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14), outline=p.get("border", RED), width=int(3 * S))
        # corner bouquets inside the panel
        fl = p.get("flowers", [(PNK, YEL, RED), (YEL, RED, WHITE)])
        _bouquet(d, x0 + 64, y1 - 60, 34, fl[0], p.get("leaf", GRN), ang0=-20)
        _bouquet(d, x1 - 64, y1 - 60, 34, fl[1], p.get("leaf", GRN), ang0=20)
        _put(img, p["img"], cx + p.get("dx", 0), cy + p.get("dy", 0), p.get("maxw", r * 1.75), p.get("maxh", r * 1.9), p.get("ang", 0))
        d = ImageDraw.Draw(img)
        # price medallion and feature pill on the right
        mx = p.get("mx", 888); my = p.get("my", top + 250)
        _medallion(img, mx, my, p.get("mr", 150), p.get("petal", PNK), p.get("face", WHITE), ink, p["price"], p.get("regular"),
                   ring=p.get("ring", p.get("petal", PNK)), ang=p.get("mang", -6))
        d = ImageDraw.Draw(img)
        if p.get("chip"):
            cyc = p.get("chip_y", my + 270); cw = 236
            cc = p.get("chipc", acc)
            d.rounded_rectangle(P(mx - cw / 2 + 9, cyc - 62 + 11, mx + cw / 2 + 9, cyc + 62 + 11), radius=24 * S, fill=ink)
            d.rounded_rectangle(P(mx - cw / 2, cyc - 62, mx + cw / 2, cyc + 62), radius=24 * S, fill=cc)
            for li, t in enumerate(p["chip"]):
                d.text(P(mx, cyc - 22 + li * 44), t, font=fit(d, t, "Poppins-Bold.ttf", 34 if li == 0 else 22, cw - 36), fill=_on(cc), anchor="mm")
        _bouquet(d, mx, p.get("bq_y", CY - 70), 40, fl[0], p.get("leaf", GRN))
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BP: retro rainbow arches ----------------
def template_bp(p):
    bg = p.get("bg", (255, 244, 226)); ink = p.get("ink", (30, 28, 44)); acc = p.get("acc", (240, 110, 60))
    CY = p.get("card_y", 1010)
    bands = p.get("bands", [(240, 110, 60), (255, 190, 70), (120, 190, 160), (60, 120, 170)])
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    acx = p.get("acx", W0 / 2); base = CY + 40
    R0 = p.get("R0", 500); bw = p.get("bw", 58)
    for k, col in enumerate(bands):
        r = R0 - k * bw
        d.ellipse(P(acx - r, base - r, acx + r, base + r), fill=col)
    r = R0 - len(bands) * bw
    d.ellipse(P(acx - r, base - r, acx + r, base + r), fill=p.get("innerc", mix(bg, WHITE, .5)))
    # thin outline ring outside the arches
    d.ellipse(P(acx - R0 - 22, base - R0 - 22, acx + R0 + 22, base + R0 + 22), outline=mix(bg, ink, .25), width=int(3 * S))
    # sparkles and dots
    sp = p.get("spark", mix(bg, ink, .35) if p.get("dark") is None else WHITE)
    for (x, y, s) in p.get("sparks", ((90, 330, 26), (1030, 470, 20), (150, 560, 16), (960, 610, 18), (70, 800, 20))):
        _sparkle(d, x, y, s, p.get("sparkc", acc))
    for (x, y) in ((230, 300), (880, 470), (110, 680), (990, 860)):
        d.ellipse(P(x - 7, y - 7, x + 7, y + 7), fill=sp)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 106, p.get("h1c", ink), p.get("h2c", acc), W0 - 100, size=58)
    d.rectangle(P(0, CY + 30, W0, H0), fill=bg)
    # product
    _put(img, p["img"], acx + p.get("dx", 0), p.get("pcy", 700) + p.get("dy", 0), p.get("maxw", 460), p.get("maxh", 520), p.get("ang", 0))
    d = ImageDraw.Draw(img)
    # tilted price badge
    bwid, bh = p.get("bw2", 300), p.get("bh", 206); pad = 26
    L = Image.new("RGBA", P(bwid + 2 * pad + 12, bh + 2 * pad + 12), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    bc = p.get("badge", ink); tc = _on(bc); stc = p.get("stripe", acc)
    ld.rounded_rectangle(P(pad + 10, pad + 12, pad + bwid + 10, pad + bh + 12), radius=bh / 2 * S, fill=mix(ink, bg, .0))
    ld.rounded_rectangle(P(pad, pad, pad + bwid, pad + bh), radius=bh / 2 * S, fill=bc)
    ld.rounded_rectangle(P(pad + 10, pad + 10, pad + bwid - 10, pad + bh - 10), radius=(bh / 2 - 10) * S, outline=stc, width=int(3 * S))
    ld.text(P(pad + bwid / 2, pad + 46), p.get("plabel", "ONLY"), font=f("Poppins-Bold.ttf", 19), fill=stc, anchor="mm")
    pt = tk(p["price"]); ld.text(P(pad + bwid / 2, pad + bh / 2 + 4), pt, font=fit(ld, pt, "Poppins-Bold.ttf", 54, bwid - 70), fill=tc, anchor="mm")
    if p.get("regular") and p["regular"] > p["price"]:
        rt = "Regular " + tk(p["regular"]); rfo = fit(ld, rt, "Poppins-Medium.ttf", 19, bwid - 140); rw = ld.textlength(rt, font=rfo) / S
        strike(ld, pad + bwid / 2 - rw / 2, pad + bh - 62, rt, rfo, tc)
    elif p.get("pnote"):
        ld.text(P(pad + bwid / 2, pad + bh - 46), p["pnote"], font=fit(ld, p["pnote"], "Poppins-Medium.ttf", 20, bwid - 90), fill=tc, anchor="mm")
    _paste_c(img, L.rotate(p.get("bang", 8), expand=True, resample=Image.BICUBIC), p.get("bx", 862), p.get("by", top + 120))
    d = ImageDraw.Draw(img)
    # feature pill on the left
    if p.get("chip"):
        cx, cy = p.get("cx", 190), p.get("cy", 520); cw, ch = 250, 112; cc = p.get("chipc", WHITE)
        L = Image.new("RGBA", P(cw + 60, ch + 60), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.rounded_rectangle(P(30 + 8, 30 + 10, 30 + cw + 8, 30 + ch + 10), radius=ch / 2 * S, fill=ink)
        ld.rounded_rectangle(P(30, 30, 30 + cw, 30 + ch), radius=ch / 2 * S, fill=cc, outline=ink, width=int(3 * S))
        for li, t in enumerate(p["chip"]):
            ld.text(P(30 + cw / 2, 30 + ch / 2 - 18 + li * 38), t, font=fit(ld, t, "Poppins-Bold.ttf", 30 if li == 0 else 20, cw - 50), fill=_on(cc), anchor="mm")
        _paste_c(img, L.rotate(p.get("cang", -7), expand=True, resample=Image.BICUBIC), cx, cy)
        d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES33 = {"BO": template_bo, "BP": template_bp}
