"""Style set 31 (added 6 Dec 2026):
BK ludo board poster (solid colour with a soft dot pattern; a flat 15 x 15 ludo board with four coloured home yards,
token circles, arm cells, coloured home columns and safe stars; the product sits on a big white medallion over the
centre with a solid offset shadow, a tilted flat dice sits on the board edge and the price is a big round "token"
in the lower right corner with the struck regular price inside),
BL folk art frame (Bangladeshi rickshaw art inspired, flat only: a cream panel with a scalloped outer edge, two
painted border bands with a dot and diamond motif, petal flowers in the corners; the product sits on a medallion
ringed with petals and the price is on a notched ribbon; collection mode draws three small petal medallions with
names and price pills).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _put, _tagpill
from render_styles23 import _card
from render_styles16 import _paste_c

WHITE = (255, 255, 255)


def _dots(d, col, y1, step=54, r=3):
    for x in range(27, W0, step):
        for y in range(20, int(y1), step):
            d.ellipse(P(x - r, y - r, x + r, y + r), fill=col)


def _headline(d, p, x, y, c1, c2, maxw, center=False, size=62):
    h1, h2 = p["head"]; hf = f("Poppins-Bold.ttf", p.get("hsize", size))
    for l in (h1, h2): hf = fit(d, l, "Poppins-Bold.ttf", hf.size / S, maxw)
    lh = hf.size / S * 1.08
    a = "ma" if center else "la"
    d.text(P(x, y), h1, font=hf, fill=c1, anchor=a)
    d.text(P(x, y + lh), h2, font=hf, fill=c2, anchor=a)
    return y + 2 * lh


def _star(d, cx, cy, r, col):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * .45; a = -math.pi / 2 + math.pi * k / 5
        pts += [cx + rr * math.cos(a), cy + rr * math.sin(a)]
    d.polygon(P(*pts), fill=col)


# ---------------- Template BK: ludo board poster ----------------
def _dice(img, cx, cy, s, ang, ink, face=5):
    pad = 20; L = Image.new("RGBA", P(s + 2 * pad + 12, s + 2 * pad + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle(P(pad + 9, pad + 10, pad + s + 9, pad + s + 10), radius=s * .2 * S, fill=ink)
    d.rounded_rectangle(P(pad, pad, pad + s, pad + s), radius=s * .2 * S, fill=WHITE, outline=ink, width=int(4 * S))
    q = s / 4; pr = s * .085
    spots = {5: [(1, 1), (3, 1), (2, 2), (1, 3), (3, 3)], 6: [(1, 1), (3, 1), (1, 2), (3, 2), (1, 3), (3, 3)]}[face]
    for (i, j) in spots:
        x, y = pad + q * i, pad + q * j
        d.ellipse(P(x - pr, y - pr, x + pr, y + pr), fill=ink)
    _paste_c(img, L.rotate(ang, expand=True, resample=Image.BICUBIC), cx, cy)


def template_bk(p):
    bg = p.get("bg", (30, 60, 120)); ink = p.get("ink", (28, 30, 46)); acc = p.get("acc", (255, 200, 60))
    homes = p.get("homes", [(232, 70, 70), (60, 170, 90), (250, 200, 50), (50, 120, 220)])
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    _dots(d, mix(bg, WHITE, .12), CY)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, acc, _on(acc), size=20)
    _headline(d, p, 48, 100, WHITE, p.get("h2c", acc), W0 - 100, size=56)
    Sd = p.get("side", 720); bx = (W0 - Sd) / 2; by = p.get("board_y", 268); c = Sd / 15
    line = mix(ink, WHITE, .55)

    def cell(i, j, col):
        d.rectangle(P(bx + i * c, by + j * c, bx + (i + 1) * c, by + (j + 1) * c), fill=col, outline=line, width=int(1.5 * S))

    d.rectangle(P(bx + 14, by + 16, bx + Sd + 14, by + Sd + 16), fill=mix(bg, ink, .6))
    d.rectangle(P(bx, by, bx + Sd, by + Sd), fill=WHITE)
    # arms: plain cells
    for i in range(6, 9):
        for j in list(range(0, 6)) + list(range(9, 15)):
            cell(i, j, WHITE); cell(j, i, WHITE)
    # home columns + start cells (TL=0, TR=1, BR=2, BL=3)
    for k in range(1, 6):
        cell(7, k, homes[1]); cell(14 - k, 7, homes[2]); cell(7, 14 - k, homes[3]); cell(k, 7, homes[0])
    cell(8, 1, homes[1]); cell(13, 8, homes[2]); cell(6, 13, homes[3]); cell(1, 6, homes[0])
    for (i, j) in ((6, 2), (12, 6), (8, 12), (2, 8)):
        _star(d, bx + (i + .5) * c, by + (j + .5) * c, c * .36, mix(ink, WHITE, .62))
    # home yards
    for k, (hx, hy) in enumerate(((0, 0), (9, 0), (9, 9), (0, 9))):
        x0, y0 = bx + hx * c, by + hy * c
        d.rectangle(P(x0, y0, x0 + 6 * c, y0 + 6 * c), fill=homes[k], outline=line, width=int(1.5 * S))
        d.rounded_rectangle(P(x0 + c, y0 + c, x0 + 5 * c, y0 + 5 * c), radius=c * .5 * S, fill=WHITE)
        for (u, v) in ((2, 2), (4, 2), (2, 4), (4, 4)):
            tx, ty = x0 + u * c, y0 + v * c
            d.ellipse(P(tx - c * .62, ty - c * .62, tx + c * .62, ty + c * .62), fill=homes[k])
            d.ellipse(P(tx - c * .26, ty - c * .26, tx + c * .26, ty + c * .26), fill=mix(homes[k], WHITE, .55))
    # centre triangles
    cx0, cy0 = bx + 6 * c, by + 6 * c; m = (bx + 7.5 * c, by + 7.5 * c)
    for k, tri in enumerate((((cx0, cy0 + 3 * c), (cx0, cy0)),          # left -> homes[0]
                             ((cx0, cy0), (cx0 + 3 * c, cy0)),          # top  -> homes[1]
                             ((cx0 + 3 * c, cy0), (cx0 + 3 * c, cy0 + 3 * c)),
                             ((cx0 + 3 * c, cy0 + 3 * c), (cx0, cy0 + 3 * c)))):
        d.polygon(P(*tri[0], *tri[1], *m), fill=homes[k])
    d.rectangle(P(bx, by, bx + Sd, by + Sd), outline=ink, width=int(5 * S))
    # product medallion
    mcx, mcy = bx + Sd / 2, by + Sd / 2; r = p.get("med_r", Sd * .315)
    d.ellipse(P(mcx - r + 12, mcy - r + 14, mcx + r + 12, mcy + r + 14), fill=ink)
    d.ellipse(P(mcx - r, mcy - r, mcx + r, mcy + r), fill=WHITE, outline=ink, width=int(5 * S))
    d.ellipse(P(mcx - r + 16, mcy - r + 16, mcx + r - 16, mcy + r - 16), fill=p.get("disc", mix(acc, WHITE, .78)))
    _put(img, p["img"], mcx + p.get("dx", 0), mcy + p.get("dy", 0), p.get("maxw", r * 1.62), p.get("maxh", r * 1.62), p.get("ang", 0))
    # dice on the upper left edge
    _dice(img, bx - 6, by + p.get("dice_y", 120), 104, p.get("dice_ang", -14), ink)
    d = ImageDraw.Draw(img)
    # price token
    tr = p.get("tok_r", 124); tx, ty = bx + Sd - 8, by + Sd - tr - 6
    tok = p.get("tok", acc); tc = _on(tok)
    d.ellipse(P(tx - tr + 10, ty - tr + 12, tx + tr + 10, ty + tr + 12), fill=ink)
    d.ellipse(P(tx - tr, ty - tr, tx + tr, ty + tr), fill=tok, outline=ink, width=int(5 * S))
    d.ellipse(P(tx - tr + 14, ty - tr + 14, tx + tr - 14, ty + tr - 14), outline=tc, width=int(3 * S))
    d.text(P(tx, ty - 46), p.get("plabel", "ONLY"), font=f("Poppins-Bold.ttf", 19), fill=tc, anchor="mm")
    pt = tk(p["price"]); d.text(P(tx, ty + 2), pt, font=fit(d, pt, "Poppins-Bold.ttf", 50, tr * 2 - 56), fill=tc, anchor="mm")
    if p.get("regular") and p["regular"] > p["price"]:
        rt = "Regular " + tk(p["regular"]); rfo = fit(d, rt, "Poppins-Medium.ttf", 21, tr * 2 - 70)
        rw = d.textlength(rt, font=rfo) / S
        strike(d, tx - rw / 2, ty + 34, rt, rfo, tc)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BL: folk art frame ----------------
def _flower(d, cx, cy, r, petal, centre, n=6):
    for k in range(n):
        a = 2 * math.pi * k / n; px, py = cx + r * .55 * math.cos(a), cy + r * .55 * math.sin(a)
        d.ellipse(P(px - r * .42, py - r * .42, px + r * .42, py + r * .42), fill=petal)
    d.ellipse(P(cx - r * .34, cy - r * .34, cx + r * .34, cy + r * .34), fill=centre)
    d.ellipse(P(cx - r * .13, cy - r * .13, cx + r * .13, cy + r * .13), fill=petal)


def _petal_ring(img, cx, cy, r, col, n=26, plen=34, pw=20):
    L = Image.new("RGBA", P(2 * (r + plen) + 40, 2 * (r + plen) + 40), (0, 0, 0, 0))
    c = (r + plen) + 20
    for k in range(n):
        PL = Image.new("RGBA", P(pw, plen * 2), (0, 0, 0, 0)); pd = ImageDraw.Draw(PL)
        pd.ellipse(P(0, 0, pw, plen * 2), fill=col)
        a = 360 * k / n
        R = PL.rotate(-a, expand=True, resample=Image.BICUBIC)
        rad = math.radians(a - 90); px, py = c + (r + plen * .2) * math.cos(rad), c + (r + plen * .2) * math.sin(rad)
        L.alpha_composite(R, (int(px * S - R.width / 2), int(py * S - R.height / 2)))
    _paste_c(img, L, cx, cy)


def _ribbon(d, cx, cy, w, h, fill, fold, text, tc, size=44):
    x0, x1 = cx - w / 2, cx + w / 2
    n = h * .38
    for s, xe in ((-1, x0), (1, x1)):
        xa = xe + s * 46
        d.polygon(P(xe - s * 10, cy - h / 2 + 14, xa, cy - h / 2 + 14, xa - s * n, cy + 14, xa, cy + h / 2 + 14, xe - s * 10, cy + h / 2 + 14), fill=fold)
    d.rectangle(P(x0, cy - h / 2, x1, cy + h / 2), fill=fill)
    d.rectangle(P(x0 + 8, cy - h / 2 + 8, x1 - 8, cy + h / 2 - 8), outline=tc, width=int(2 * S))
    d.text(P(cx, cy + 1), text, font=fit(d, text, "Poppins-Bold.ttf", size, w - 50), fill=tc, anchor="mm")


def template_bl(p):
    bg = p.get("bg", (190, 30, 90)); paper = p.get("paper", (255, 248, 230)); ink = p.get("ink", (34, 28, 40))
    acc = p.get("acc", (20, 140, 130)); band = p.get("band", (250, 190, 40)); band2 = p.get("band2", acc)
    motif = p.get("motif", [(230, 50, 90), (20, 140, 130), (40, 70, 160)])
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 46, 108, W0 - 46, CY - 26
    # scalloped outer edge
    sr = 15; sc = p.get("scallop", band)
    nx = int((x1 - x0) / (2 * sr)); stx = (x1 - x0) / nx
    for i in range(nx + 1):
        for yy in (y0, y1):
            xx = x0 + i * stx; d.ellipse(P(xx - sr, yy - sr, xx + sr, yy + sr), fill=sc)
    ny = int((y1 - y0) / (2 * sr)); sty = (y1 - y0) / ny
    for j in range(ny + 1):
        for xx in (x0, x1):
            yy = y0 + j * sty; d.ellipse(P(xx - sr, yy - sr, xx + sr, yy + sr), fill=sc)
    d.rectangle(P(x0, y0, x1, y1), fill=paper)
    # band 1 (solid) and band 2 (motif)
    b1 = 12; d.rectangle(P(x0 + b1, y0 + b1, x1 - b1, y1 - b1), outline=band2, width=int(12 * S))
    i0 = 34; i1 = 62
    d.rectangle(P(x0 + i0, y0 + i0, x1 - i0, y1 - i0), fill=band)
    d.rectangle(P(x0 + i1, y0 + i1, x1 - i1, y1 - i1), fill=paper)
    mid = (i0 + i1) / 2; k = 0
    def motif_at(x, y, k):
        col = motif[k % len(motif)]
        if k % 2 == 0: d.ellipse(P(x - 7, y - 7, x + 7, y + 7), fill=col)
        else: d.polygon(P(x, y - 9, x + 9, y, x, y + 9, x - 9, y), fill=col)
    step = 36
    for i, xx in enumerate(range(int(x0 + mid + 50), int(x1 - mid - 40), step)):
        motif_at(xx, y0 + mid, i); motif_at(xx, y1 - mid, i + 1)
    for i, yy in enumerate(range(int(y0 + mid + 50), int(y1 - mid - 40), step)):
        motif_at(x0 + mid, yy, i); motif_at(x1 - mid, yy, i + 1)
    for (fx, fy) in ((x0 + mid, y0 + mid), (x1 - mid, y0 + mid), (x0 + mid, y1 - mid), (x1 - mid, y1 - mid)):
        _flower(d, fx, fy, 40, p.get("petal", motif[0]), p.get("fcentre", band2))
    # thin inner line
    d.rectangle(P(x0 + i1 + 10, y0 + i1 + 10, x1 - i1 - 10, y1 - i1 - 10), outline=mix(band2, paper, .45), width=int(2 * S))
    logo_chip(img, 40, 22, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 30, ink, WHITE, size=20)
    top = _headline(d, p, W0 / 2, y0 + i1 + 34, ink, p.get("h2c", bg), x1 - x0 - 2 * i1 - 90, center=True, size=58)
    # small flowers beside the headline
    inner_b = y1 - i1 - 20
    items = p.get("items")
    if items:
        n = len(items); xs = p.get("xs", [W0 / 2 + (i - (n - 1) / 2) * 300 for i in range(n)])
        r = p.get("r", 104); mcy = p.get("mcy", top + r + 30)
        for it, cx in zip(items, xs):
            _petal_ring(img, cx, mcy, r, it.get("petal", p.get("ring", band)), n=22, plen=26, pw=16)
            d = ImageDraw.Draw(img)
            d.ellipse(P(cx - r, mcy - r, cx + r, mcy + r), fill=it.get("disc", WHITE), outline=ink, width=int(3 * S))
            _put(img, it["img"], cx + it.get("dx", 0), mcy + it.get("dy", 0), it.get("mw", r * 1.7), it.get("mh", r * 1.7))
            d = ImageDraw.Draw(img)
            ny0 = mcy + r + 52
            d.text(P(cx, ny0), it["name"], font=fit(d, it["name"], "Poppins-Bold.ttf", 27, 270), fill=ink, anchor="mm")
            if it.get("sub"):
                d.text(P(cx, ny0 + 32), it["sub"], font=fit(d, it["sub"], "Poppins-Medium.ttf", 20, 270), fill=mix(ink, paper, .35), anchor="mm")
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 30); pw = d.textlength(pt, font=pf) / S
            py = ny0 + 80; pc = it.get("pc", bg)
            d.rounded_rectangle(P(cx - pw / 2 - 22, py - 25, cx + pw / 2 + 22, py + 25), radius=25 * S, fill=pc)
            d.text(P(cx, py), pt, font=pf, fill=_on(pc), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
                strike(d, cx - rw / 2, py + 34, rt, rfo, mix(ink, paper, .4))
        if p.get("ribbon"):
            _ribbon(d, W0 / 2, inner_b - 48, p.get("rib_w", 420), 72, p.get("rib", bg), mix(p.get("rib", bg), ink, .4), p["ribbon"], WHITE, 36)
    else:
        r = p.get("r", 196)
        mcy = p.get("mcy", top + r + 42)
        _petal_ring(img, W0 / 2, mcy, r, p.get("ring", band), n=30, plen=36, pw=22)
        d = ImageDraw.Draw(img)
        d.ellipse(P(W0 / 2 - r, mcy - r, W0 / 2 + r, mcy + r), fill=p.get("disc", WHITE), outline=ink, width=int(4 * S))
        d.ellipse(P(W0 / 2 - r + 14, mcy - r + 14, W0 / 2 + r - 14, mcy + r - 14), outline=mix(acc, WHITE, .3), width=int(3 * S))
        _put(img, p["img"], W0 / 2 + p.get("dx", 0), mcy + p.get("dy", 0), p.get("maxw", r * 1.62), p.get("maxh", r * 1.62), p.get("ang", 0))
        d = ImageDraw.Draw(img)
        # side flowers
        for sx in (-1, 1):
            _flower(d, W0 / 2 + sx * (r + 120), mcy + 40, 34, p.get("petal2", motif[1]), band)
            _flower(d, W0 / 2 + sx * (r + 92), mcy - 90, 22, p.get("petal", motif[0]), band)
        ry = mcy + r + 62
        _ribbon(d, W0 / 2, ry, p.get("rib_w", 380), 86, p.get("rib", bg), mix(p.get("rib", bg), ink, .4), tk(p["price"]), WHITE, 50)
        if p.get("regular") and p["regular"] > p["price"]:
            rt = "Regular " + tk(p["regular"]); rfo = f("Poppins-Medium.ttf", 21); rw = d.textlength(rt, font=rfo) / S
            strike(d, W0 / 2 - rw / 2, ry + 50, rt, rfo, mix(ink, paper, .3))
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES31 = {"BK": template_bk, "BL": template_bl}
