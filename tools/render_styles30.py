"""Style set 30 (added 5 Dec 2026):
BI blueprint spec sheet (deep blueprint blue with a flat two level grid, white line work: the product on a dashed
circle with corner crop marks and leader lines out to three outlined spec callouts numbered 01 to 03, a technical
title block in the lower right that holds the price and struck regular price; collection mode draws two or three
blueprint cells, each with crop marks, the product, its name and a title block strip with the price),
BJ notebook page poster (solid desk colour, a big ruled notebook page with a red margin line, spiral rings along the
top and a solid offset shadow; the headline is written on the page with a flat highlighter band behind line two,
the product is taped onto the page on a soft circle, checkbox feature list on the ruled lines, and the price is
circled twice with a marker plus a small doodle arrow).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, wrap, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _lum, _on
from render_styles20 import _put, _tagpill
from render_styles23 import _card
from render_styles16 import _paste_c

WHITE = (255, 255, 255)


# ---------------- shared helpers ----------------
def _dashed_line(d, ax, ay, bx, by, col, dash=12, gap=8, width=3):
    L = math.hypot(bx - ax, by - ay)
    if L < 1: return
    ux, uy = (bx - ax) / L, (by - ay) / L; t = 0
    while t < L:
        e = min(L, t + dash)
        d.line(P(ax + ux * t, ay + uy * t, ax + ux * e, ay + uy * e), fill=col, width=int(width * S))
        t += dash + gap


def _dashed_circle(d, cx, cy, r, col, n=56, width=3):
    for i in range(n):
        a0 = 360 * i / n
        d.arc(P(cx - r, cy - r, cx + r, cy + r), a0, a0 + 360 / n * .55, fill=col, width=int(width * S))


def _crop_marks(d, x0, y0, x1, y1, col, L=26, width=3):
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line(P(x, y, x + sx * L, y), fill=col, width=int(width * S))
        d.line(P(x, y, x, y + sy * L), fill=col, width=int(width * S))


def _grid(d, y0, y1, minor, major, step=30):
    for x in range(0, W0 + 1, step):
        d.line(P(x, y0, x, y1), fill=major if x % (step * 5) == 0 else minor, width=int((2 if x % (step * 5) == 0 else 1) * S))
    for y in range(int(y0), int(y1) + 1, step):
        d.line(P(0, y, W0, y), fill=major if (y - y0) % (step * 5) == 0 else minor, width=int((2 if (y - y0) % (step * 5) == 0 else 1) * S))


def _bp_headline(d, p, line, acc, y):
    h1, h2 = p["head"]; hf = f("Poppins-Bold.ttf", p.get("hsize", 66))
    for l in (h1, h2): hf = fit(d, l, "Poppins-Bold.ttf", hf.size / S, W0 - 110)
    lh = hf.size / S * 1.06
    d.text(P(48, y), h1, font=hf, fill=line)
    d.text(P(48, y + lh), h2, font=hf, fill=acc)
    return y + 2 * lh


# ---------------- Template BI: blueprint spec sheet ----------------
def template_bi(p):
    bg = p.get("bg", (22, 58, 120)); acc = p.get("acc", (255, 210, 80)); line = p.get("line", WHITE)
    ink = p.get("ink", (22, 26, 40)); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    _grid(d, 0, CY, mix(bg, WHITE, .07), mix(bg, WHITE, .14))
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, acc, _on(acc), size=20)
    top = _bp_headline(d, p, line, acc, 104)
    thin = mix(bg, line, .75)
    z0, z1 = top + 30, CY - 34
    items = p.get("items")
    if items:
        n = len(items); gap = 18; cw = (W0 - 80 - gap * (n - 1)) / n
        for i, it in enumerate(items):
            x0 = 40 + i * (cw + gap); x1 = x0 + cw; cx = (x0 + x1) / 2
            d.rectangle(P(x0, z0, x1, z1), outline=thin, width=2 * S)
            _crop_marks(d, x0 + 10, z0 + 10, x1 - 10, z1 - 10, line, L=22)
            d.text(P(x0 + 20, z0 + 34), f"FIG. {i + 1:02d}", font=f("Poppins-Bold.ttf", 16), fill=acc, anchor="lm")
            sb0 = z1 - 176
            pcy = (z0 + 50 + sb0) / 2
            r = min(cw * .46, (sb0 - z0 - 60) / 2)
            _dashed_circle(d, cx, pcy, r, thin, n=44, width=2)
            d.line(P(cx - r - 14, pcy, cx + r + 14, pcy), fill=mix(bg, line, .35), width=1 * S)
            d.line(P(cx, pcy - r - 14, cx, pcy + r + 14), fill=mix(bg, line, .35), width=1 * S)
            _put(img, it["img"], cx + it.get("dx", 0), pcy + it.get("dy", 0), it.get("mw", cw * .94), it.get("mh", r * 2.3))
            d = ImageDraw.Draw(img)
            # title block strip
            d.rectangle(P(x0 + 24, sb0, x1 - 24, z1 - 30), fill=bg, outline=line, width=2 * S)
            d.line(P(x0 + 24, sb0 + 52, x1 - 24, sb0 + 52), fill=line, width=2 * S)
            nm = it["name"]
            d.text(P(cx, sb0 + 27), nm, font=fit(d, nm, "Poppins-Bold.ttf", 22, cw - 50), fill=line, anchor="mm")
            pt = tk(it["price"])
            d.text(P(cx, sb0 + 86), pt, font=fit(d, pt, "Poppins-Bold.ttf", 38, cw - 50), fill=acc, anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
                strike(d, cx - rw / 2, sb0 + 108, rt, rfo, mix(bg, line, .7))
    else:
        # product zone on the left
        lx1 = p.get("split", 600)
        pcx = (40 + lx1) / 2 + p.get("pcx_off", 0); pcy = (z0 + z1) / 2
        r = min((lx1 - 60) / 2, (z1 - z0) / 2 - 6)
        _crop_marks(d, pcx - r - 8, pcy - r - 8, pcx + r + 8, pcy + r + 8, line, L=30)
        _dashed_circle(d, pcx, pcy, r - 10, thin, n=60, width=3)
        d.ellipse(P(pcx - r * .70, pcy - r * .70, pcx + r * .70, pcy + r * .70), outline=mix(bg, line, .3), width=2 * S)
        d.line(P(pcx - r - 20, pcy, pcx + r + 20, pcy), fill=mix(bg, line, .3), width=1 * S)
        d.line(P(pcx, pcy - r - 20, pcx, pcy + r + 20), fill=mix(bg, line, .3), width=1 * S)
        pw, ph = _put(img, p["img"], pcx + p.get("dx", 0), pcy + p.get("dy", 0), p.get("maxw", r * 1.55), p.get("maxh", r * 1.8), p.get("ang", 0))
        d = ImageDraw.Draw(img)
        # callouts on the right
        rx0, rx1 = lx1 + 34, W0 - 40
        calls = p["callouts"][:3]
        tb_h = 214
        cy0, cy1 = z0 + 4, z1 - tb_h - 22
        ch = (cy1 - cy0 - 14 * (len(calls) - 1)) / len(calls)
        anchors = p.get("anchors", [(pcx + pw * .30, pcy - ph * .30), (pcx + pw * .40, pcy), (pcx + pw * .30, pcy + ph * .30)])
        for i, (k, v) in enumerate(calls):
            y0 = cy0 + i * (ch + 14); y1 = y0 + ch; ym = (y0 + y1) / 2
            d.rectangle(P(rx0, y0, rx1, y1), fill=bg, outline=line, width=2 * S)
            d.rectangle(P(rx0, y0, rx0 + 56, y1), fill=acc)
            d.text(P(rx0 + 28, ym), f"{i + 1:02d}", font=f("Poppins-Bold.ttf", 20), fill=_on(acc), anchor="mm")
            tx0 = rx0 + 72; tw = rx1 - tx0 - 14
            d.text(P(tx0, ym - 17), k.upper(), font=fit(d, k.upper(), "Poppins-Bold.ttf", 15, tw), fill=mix(bg, line, .62), anchor="lm")
            d.text(P(tx0, ym + 13), v, font=fit(d, v, "Poppins-Bold.ttf", 27, tw), fill=line, anchor="lm")
            ax, ay = anchors[i]
            _dashed_line(d, ax, ay, rx0 - 8, ym, line, dash=10, gap=7, width=2)
            d.ellipse(P(ax - 7, ay - 7, ax + 7, ay + 7), fill=acc, outline=bg, width=2 * S)
            d.ellipse(P(rx0 - 13, ym - 5, rx0 - 3, ym + 5), fill=line)
        # title block
        ty0, ty1 = z1 - tb_h, z1
        d.rectangle(P(rx0, ty0, rx1, ty1), fill=bg, outline=line, width=3 * S)
        d.line(P(rx0, ty0 + 48, rx1, ty0 + 48), fill=line, width=2 * S)
        d.line(P(rx0 + (rx1 - rx0) * .5, ty0, rx0 + (rx1 - rx0) * .5, ty0 + 48), fill=line, width=2 * S)
        d.text(P(rx0 + 16, ty0 + 24), p.get("model", "MODEL"), font=fit(d, p.get("model", "MODEL"), "Poppins-Bold.ttf", 17, (rx1 - rx0) * .5 - 28), fill=line, anchor="lm")
        d.text(P(rx0 + (rx1 - rx0) * .5 + 16, ty0 + 24), "SHEET 1 OF 1", font=f("Poppins-Medium.ttf", 15), fill=mix(bg, line, .62), anchor="lm")
        d.text(P(rx0 + 18, ty0 + 72), p.get("plabel", "PRICE"), font=f("Poppins-Bold.ttf", 17), fill=acc, anchor="lm")
        pt = tk(p["price"])
        d.text(P(rx0 + 16, ty0 + 122), pt, font=fit(d, pt, "Poppins-Bold.ttf", 62, rx1 - rx0 - 36), fill=line, anchor="lm")
        if p.get("regular") and p["regular"] > p["price"]:
            rt = "Regular " + tk(p["regular"]); rfo = f("Poppins-Medium.ttf", 21)
            strike(d, rx0 + 18, ty0 + 160, rt, rfo, mix(bg, line, .7))
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BJ: notebook page poster ----------------
def _tape(img, cx, cy, w, h, ang, col):
    T = Image.new("RGBA", P(w + 20, h + 20), (0, 0, 0, 0)); td = ImageDraw.Draw(T)
    td.rectangle(P(10, 10, 10 + w, 10 + h), fill=col + (215,))
    # zigzag torn ends
    for yy in range(0, int(h), 10):
        td.polygon(P(10, 10 + yy, 15, 15 + yy, 10, 20 + yy), fill=(0, 0, 0, 0))
        td.polygon(P(10 + w, 10 + yy, 5 + w, 15 + yy, 10 + w, 20 + yy), fill=(0, 0, 0, 0))
    _paste_c(img, T.rotate(ang, expand=True, resample=Image.BICUBIC), cx, cy)


def _marker_ellipse(d, box, col, width=6):
    x0, y0, x1, y1 = box
    d.ellipse(P(x0, y0, x1, y1), outline=col, width=int(width * S))
    d.ellipse(P(x0 + 8, y0 - 6, x1 - 4, y1 - 2), outline=col, width=int(width * .6 * S))


def template_bj(p):
    desk = p.get("bg", (250, 206, 120)); paper = p.get("paper", (255, 253, 246)); ink = p.get("ink", (30, 36, 60))
    acc = p.get("acc", (232, 76, 92)); hl = p.get("hl", (255, 226, 80)); rule = p.get("rule", (190, 214, 240))
    margin = p.get("margin", (240, 120, 130)); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), desk + (255,)); d = ImageDraw.Draw(img)
    # flat desk doodles: small dots
    dc = mix(desk, WHITE, .3)
    for x in range(30, W0, 60):
        for y in range(20, CY, 60):
            d.ellipse(P(x - 3, y - 3, x + 3, y + 3), fill=dc)
    # page
    px0, py0, px1, py1 = 40, 112, W0 - 40, CY - 28
    d.rounded_rectangle(P(px0 + 14, py0 + 16, px1 + 14, py1 + 16), radius=22 * S, fill=mix(desk, ink, .55))
    d.rounded_rectangle(P(px0, py0, px1, py1), radius=22 * S, fill=paper)
    # ruled lines + margin
    lh = 52; first = py0 + 92
    y = first
    while y < py1 - 16:
        d.line(P(px0 + 10, y, px1 - 10, y), fill=rule, width=2 * S); y += lh
    mx = px0 + 86
    d.line(P(mx, py0 + 40, mx, py1 - 8), fill=margin, width=3 * S)
    d.line(P(mx + 6, py0 + 40, mx + 6, py1 - 8), fill=margin, width=1 * S)
    # spiral rings
    for x in range(px0 + 56, px1 - 30, 58):
        d.ellipse(P(x - 11, py0 + 18, x + 11, py0 + 40), fill=mix(desk, ink, .55))
        d.rounded_rectangle(P(x - 5, py0 - 22, x + 5, py0 + 34), radius=5 * S, fill=p.get("ring", (150, 156, 170)))
    logo_chip(img, 40, 22, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 30, ink, WHITE, size=20)
    # headline on the page
    h1, h2 = p["head"]; hf = f("Poppins-Bold.ttf", p.get("hsize", 58))
    for l in (h1, h2): hf = fit(d, l, "Poppins-Bold.ttf", hf.size / S, px1 - mx - 60)
    hx = mx + 26; hy = first - hf.size / S * .96
    d.text(P(hx, hy), h1, font=hf, fill=ink)
    w2 = d.textlength(h2, font=hf) / S; y2 = hy + lh * 1.25
    d.polygon(P(hx - 8, y2 + hf.size / S * .42, hx + w2 + 12, y2 + hf.size / S * .34, hx + w2 + 8, y2 + hf.size / S * 1.08, hx - 12, y2 + hf.size / S * 1.14), fill=hl)
    d.text(P(hx, y2), h2, font=hf, fill=p.get("h2c", ink))
    top = y2 + hf.size / S * 1.25
    # product taped on the right
    zr0, zr1 = top + 14, py1 - 24
    pcx = p.get("pcx", 770); pcy = (zr0 + zr1) / 2 + p.get("pcy_off", 0)
    r = min(px1 - pcx - 36, (zr1 - zr0) / 2)
    d.ellipse(P(pcx - r, pcy - r, pcx + r, pcy + r), fill=p.get("disc", mix(acc, WHITE, .78)))
    _put(img, p["img"], pcx + p.get("dx", 0), pcy + p.get("dy", 0), p.get("maxw", r * 1.95), p.get("maxh", r * 1.95), p.get("ang", 0))
    _tape(img, pcx - r * .62, pcy - r * .80, 150, 42, 32, p.get("tape", mix(acc, WHITE, .35)))
    _tape(img, pcx + r * .66, pcy + r * .78, 150, 42, 28, p.get("tape2", mix(hl, WHITE, .1)))
    d = ImageDraw.Draw(img)
    # checkbox list on the ruled lines (left of product)
    lx0 = mx + 26; lx1 = pcx - r - 16
    yy = first + lh * p.get("list_row", 4)
    for fe in p.get("checks", p.get("feats", []))[:4]:
        bs = 30; by = yy - lh / 2 - bs / 2 + 2
        d.rounded_rectangle(P(lx0, by, lx0 + bs, by + bs), radius=5 * S, outline=ink, width=3 * S)
        d.line(P(lx0 + 6, by + 15, lx0 + 13, by + 24, lx0 + 34, by - 6), fill=acc, width=int(5 * S), joint="curve")
        d.text(P(lx0 + bs + 16, by + bs / 2), fe, font=fit(d, fe, "Poppins-Medium.ttf", 28, lx1 - lx0 - bs - 20), fill=ink, anchor="lm")
        yy += lh
    # price circled with marker
    pyc = max(yy + lh * .9, p.get("price_y", py1 - 150))
    pt = tk(p["price"]); pf = fit(d, pt, "Poppins-Bold.ttf", 56, lx1 - lx0 - 70)
    pw = d.textlength(pt, font=pf) / S
    pxc = lx0 + 30 + pw / 2
    d.text(P(lx0 + 2, pyc - 64), p.get("plabel", "only"), font=f("Poppins-Bold.ttf", 22), fill=acc)
    d.text(P(pxc, pyc), pt, font=pf, fill=ink, anchor="mm")
    _marker_ellipse(d, (pxc - pw / 2 - 30, pyc - 46, pxc + pw / 2 + 30, pyc + 44), acc)
    if p.get("regular") and p["regular"] > p["price"]:
        rt = "Regular " + tk(p["regular"]); rfo = f("Poppins-Medium.ttf", 21)
        strike(d, lx0 + 8, pyc + 56, rt, rfo, mix(ink, paper, .45))
    # doodle arrow from price toward product
    ax0, ay0 = pxc + pw / 2 + 40, pyc - 10
    ax1, ay1 = pcx - r * .78, pcy + r * .25
    if ax1 - ax0 > 50:
        mxp, myp = (ax0 + ax1) / 2, min(ay0, ay1) - 40
        pts = []
        for i in range(21):
            t = i / 20
            pts += [(1 - t) ** 2 * ax0 + 2 * (1 - t) * t * mxp + t * t * ax1, (1 - t) ** 2 * ay0 + 2 * (1 - t) * t * myp + t * t * ay1]
        d.line(P(*pts), fill=acc, width=int(4 * S), joint="curve")
        ang = math.atan2(ay1 - pts[-3], ax1 - pts[-4])
        for s in (-1, 1):
            a = ang + math.pi + s * .5
            d.line(P(ax1, ay1, ax1 + 20 * math.cos(a), ay1 + 20 * math.sin(a)), fill=acc, width=int(4 * S))
    _card(d, p, desk, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES30 = {"BI": template_bi, "BJ": template_bj}
