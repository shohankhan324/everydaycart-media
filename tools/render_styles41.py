"""Style set 41 (added 16 Dec 2026):
CE gingham picnic poster (a gingham check cloth with a scalloped hem, a string of flat bunting flags across the top,
the product on a flat plate, the price on a big swallowtail banner hanging from the bunting, one spec tile; collection
mode puts up to three plates on the cloth, each with a name label and its own price pill),
CF dial gauge poster (a big round gauge with minute ticks and a coloured arc, the product in the middle, the price on a
knob tab beside the dial, one spec in a small round sub dial).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw, ImageChops
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _tagpill
from render_styles23 import _card
from render_styles31 import _headline
from render_styles37 import _put_c, _price_text
from render_styles38 import _shadow_rr, _spec_tile

WHITE = (255, 255, 255)
FLAGS = [(255, 196, 70), (240, 100, 120), (90, 180, 230), (110, 200, 150), (255, 140, 80)]


# ---------------- Template CE: gingham picnic poster ----------------
def _gingham(img, box, base, col, step=44):
    x0, y0, x1, y1 = box
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    a = 110
    for x in range(int(x0), int(x1), step * 2):
        d.rectangle(P(x, y0, min(x + step, x1), y1), fill=col + (a,))
    L2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(L2)
    for y in range(int(y0), int(y1), step * 2):
        d2.rectangle(P(x0, y, x1, min(y + step, y1)), fill=col + (a,))
    img.alpha_composite(L); img.alpha_composite(L2)


def _cloth(img, box, base, col, ink, r=26):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img)
    # shadow + scalloped hem
    sr = 22; n = int((x1 - x0) / (2 * sr))
    sx = (x1 - x0) / n
    for c, o in ((ink, (10, 12)), (base, (0, 0))):
        d.rectangle(P(x0 + o[0], y0 + o[1], x1 + o[0], y1 + o[1]), fill=c)
        for i in range(n):
            cx = x0 + sx * (i + .5) + o[0]
            d.ellipse(P(cx - sx / 2, y1 - sr + o[1], cx + sx / 2, y1 + sr + o[1]), fill=c)
    M = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    _gingham(M, (x0, y0, x1, y1 + sr), base, col)
    mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
    md.rectangle(P(x0, y0, x1, y1), fill=255)
    for i in range(n):
        cx = x0 + sx * (i + .5); md.ellipse(P(cx - sx / 2, y1 - sr, cx + sx / 2, y1 + sr), fill=255)
    M.putalpha(ImageChops.darker(M.getchannel("A"), mask))
    img.alpha_composite(M)


def _bunting(d, x0, x1, y, sag, ink, cols, size=46, skip=()):
    pts = [(x, y + sag * math.sin(math.pi * (x - x0) / (x1 - x0))) for x in range(int(x0), int(x1) + 1, 6)]
    d.line(P(*[v for pt in pts for v in pt]), fill=ink, width=int(3 * S), joint="curve")
    k = 0; x = x0 + 30
    while x < x1 - 30:
        yy = y + sag * math.sin(math.pi * (x - x0) / (x1 - x0))
        if not any(a <= x <= b for a, b in skip):
            c = cols[k % len(cols)]
            d.polygon(P(x - size / 2 + 4, yy + 4, x + size / 2 + 4, yy + 4, x + 4, yy + size * 1.1 + 4), fill=ink)
            d.polygon(P(x - size / 2, yy, x + size / 2, yy, x, yy + size * 1.1), fill=c)
            k += 1
        x += size + 14
    return lambda xx: y + sag * math.sin(math.pi * (xx - x0) / (x1 - x0))


def _banner(d, cx, top, w, h, col, ink, p, label="PRICE"):
    notch = 34
    def poly(o):
        return P(cx - w / 2 + o, top + o, cx + w / 2 + o, top + o, cx + w / 2 + o, top + h + o,
                 cx + o, top + h - notch + o, cx - w / 2 + o, top + h + o)
    d.polygon(poly(9), fill=ink)
    d.polygon(poly(0), fill=col, outline=ink, width=int(4 * S))
    d.rectangle(P(cx - w / 2 - 14, top - 10, cx + w / 2 + 14, top + 10), fill=ink)
    tc = _on(col); sub = mix(tc, col, .35)
    lab = p.get("banner_label", label)
    d.text(P(cx, top + 48), lab, font=f("Poppins-Bold.ttf", 22), fill=sub, anchor="mm")
    pt = (p.get("pre", "") + tk(p["price"]))
    d.text(P(cx, top + 104), pt, font=fit(d, pt, "Poppins-Bold.ttf", 52, w - 36), fill=tc, anchor="mm")
    reg = p.get("regular")
    if p.get("banner_sub"):
        s = p["banner_sub"]
        d.text(P(cx, top + 156), s, font=fit(d, s, "Poppins-Medium.ttf", 20, w - 40), fill=sub, anchor="mm")
    elif reg and reg > p["price"]:
        rt = "Regular " + tk(reg); rfo = f("Poppins-Medium.ttf", 20); rw = d.textlength(rt, font=rfo) / S
        strike(d, cx - rw / 2, top + 144, rt, rfo, sub)


def _plate(d, cx, cy, r, col, ink):
    d.ellipse(P(cx - r + 8, cy - r * .36 + 10, cx + r + 8, cy + r * .36 + 10), fill=ink)
    d.ellipse(P(cx - r, cy - r * .36, cx + r, cy + r * .36), fill=col, outline=ink, width=int(4 * S))
    ri = r * .72
    d.ellipse(P(cx - ri, cy - r * .36 * .72, cx + ri, cy + r * .36 * .72), outline=mix(col, ink, .22), width=int(3 * S))


def template_ce(p):
    bg = p.get("bg", (255, 240, 214)); ink = p.get("ink", (30, 30, 46)); acc = p.get("acc", (255, 196, 70))
    check = p.get("check", (226, 70, 80)); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", ink), p.get("h2c", check), W0 - 100, size=p.get("hs", 56))
    # cloth
    cy0 = top + 34; cy1 = CY - 52
    _cloth(img, (44, cy0, W0 - 54, cy1), p.get("cloth", WHITE), check, ink)
    d = ImageDraw.Draw(img)
    items = p.get("items")
    BW = p.get("banner_w", 250); bx = W0 - 54 - 36 - BW / 2
    by = _bunting(d, 44, W0 - 54, cy0 + 16, 34, ink, p.get("flags", FLAGS), skip=((bx - BW / 2 - 10, bx + BW / 2 + 10),) if not items else ())
    if items:
        n = len(items); x0, x1 = 70, W0 - 80; cw = (x1 - x0) / n
        ptop = cy0 + p.get('ptop', 100); plate_y = cy1 - p.get('plate_dy', 175)
        for i, it in enumerate(items):
            cx = x0 + cw * (i + .5)
            _plate(d, cx, plate_y, cw * .44, it.get("plate", WHITE), ink)
            mh = min(it.get("mh", 999), plate_y - ptop); mw = min(it.get("mw", 999), cw - 40)
            pr = it["img"]; pr = pr.crop(pr.getbbox()); sc_ = min(mw / pr.width, mh / pr.height)
            _put_c(img, pr, cx, plate_y + 4 - pr.height * sc_ / 2 + it.get("pdy", 0), mw, mh)
            d = ImageDraw.Draw(img)
            lt = it["name"]; ly = plate_y + 52
            lf = fit(d, lt, "Poppins-Bold.ttf", 21, cw - 40); lw = d.textlength(lt, font=lf) / S
            d.rounded_rectangle(P(cx - lw / 2 - 16, ly, cx + lw / 2 + 16, ly + 38), radius=10 * S, fill=WHITE, outline=ink, width=int(3 * S))
            d.text(P(cx, ly + 19), lt, font=lf, fill=ink, anchor="mm")
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 26); pw = d.textlength(pt, font=pf) / S
            py = ly + 48; pc = it.get("pillc", acc)
            d.rounded_rectangle(P(cx - pw / 2 - 18, py + 4, cx + pw / 2 + 22, py + 46), radius=21 * S, fill=ink)
            d.rounded_rectangle(P(cx - pw / 2 - 18, py, cx + pw / 2 + 18, py + 42), radius=21 * S, fill=pc, outline=ink, width=int(3 * S))
            d.text(P(cx, py + 21), pt, font=pf, fill=_on(pc), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 17); rw = d.textlength(rt, font=rfo) / S
                d.rounded_rectangle(P(cx - rw / 2 - 10, py + 48, cx + rw / 2 + 10, py + 74), radius=8 * S, fill=WHITE)
                strike(d, cx - rw / 2, py + 50, rt, rfo, mix(ink, WHITE, .3))
    else:
        cx = p.get("cx", 360); plate_y = cy1 - p.get("plate_dy", 110); r = p.get("plate_r", 270)
        _plate(d, cx, plate_y, r, p.get("plate", WHITE), ink)
        mw = p.get("maxw", 440); mh = min(p.get("maxh", 520), plate_y - cy0 - 100)
        pr = p["img"]; pr = pr.crop(pr.getbbox()); sc_ = min(mw / pr.width, mh / pr.height)
        _put_c(img, pr, cx + p.get("pdx", 0), plate_y + 6 - pr.height * sc_ / 2 + p.get("pdy", 0), mw, mh)
        d = ImageDraw.Draw(img)
        btop = by(bx) + 2
        _banner(d, bx, btop, BW, 210, p.get("bannerc", acc), ink, p)
        if p.get("chip"):
            _spec_tile(d, bx - 4, btop + 210 + 40 + 75, BW - 10, 150, p.get("chipc", check), ink, p["chip"])
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", check), CY)
    return rf.finish(img, p["out"])


# ---------------- Template CF: dial gauge poster ----------------
def _ticks(d, cx, cy, r, ink, n=60):
    for k in range(n):
        a = -math.pi / 2 + 2 * math.pi * k / n
        long = k % 5 == 0; L = 26 if long else 13
        d.line(P(cx + (r - L) * math.cos(a), cy + (r - L) * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a)),
               fill=ink, width=int((5 if long else 3) * S))


def template_cf(p):
    bg = p.get("bg", (226, 240, 255)); ink = p.get("ink", (22, 26, 48)); acc = p.get("acc", (255, 120, 80))
    face = p.get("face", WHITE); arc = p.get("arc", acc); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    # faint concentric rings background
    rc = mix(bg, ink, .06)
    gx, gy = p.get("dx", 400), None
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", ink), p.get("h2c", acc), W0 - 100, size=p.get("hs", 56))
    R = p.get("R", min(320, (CY - 40 - top - 40) / 2)); cx = gx; cy = top + 30 + R + p.get("ddy", 0)
    RL = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(RL)
    for k in range(1, 6):
        rr = R + 40 * k
        rd.ellipse(P(cx - rr, cy - rr, cx + rr, cy + rr), outline=rc + (255,), width=int(3 * S))
    rd.rectangle(P(0, 0, W0, top + 14), fill=(0, 0, 0, 0))
    img.alpha_composite(RL); d = ImageDraw.Draw(img)
    # dial body
    d.ellipse(P(cx - R + 12, cy - R + 14, cx + R + 12, cy + R + 14), fill=ink)
    d.ellipse(P(cx - R, cy - R, cx + R, cy + R), fill=p.get("rim", mix(bg, ink, .12)), outline=ink, width=int(5 * S))
    Ri = R - 30
    d.ellipse(P(cx - Ri, cy - Ri, cx + Ri, cy + Ri), fill=face, outline=ink, width=int(4 * S))
    # coloured arc (gauge fill) from 135 deg sweeping 230 deg
    Ra = Ri - 16
    d.arc(P(cx - Ra, cy - Ra, cx + Ra, cy + Ra), start=135, end=135 + p.get("sweep", 230), fill=arc, width=int(22 * S))
    d.arc(P(cx - Ra, cy - Ra, cx + Ra, cy + Ra), start=135 + p.get("sweep", 230), end=405, fill=mix(face, ink, .1), width=int(22 * S))
    _ticks(d, cx, cy, Ra - 22, mix(face, ink, .6))
    # product
    mw = p.get("maxw", Ri * 1.25); mh = p.get("maxh", Ri * 1.25)
    _put_c(img, p["img"].crop(p["img"].getbbox()), cx + p.get("pdx", 0), cy + p.get("pdy", 0), mw, mh)
    d = ImageDraw.Draw(img)
    # knob tab with price (right)
    tx0, tx1 = cx + R - 40, W0 - 46; ty0 = cy + p.get("tab_dy", 30); ty1 = ty0 + 250
    tabc = p.get("tabc", acc)
    d.line(P(cx + R - 10, ty0 + 40, tx0 + 20, ty0 + 40), fill=ink, width=int(8 * S))
    _shadow_rr(d, (tx0, ty0, tx1, ty1), 30, tabc, ink, 5, (10, 12))
    tcx = (tx0 + tx1) / 2; tc = _on(tabc)
    rcx = min((tx1 - tx0) * .46, 150)
    _price_text(d, tcx, ty0 + 128, rcx, p["price"], p.get("regular"), tc, mix(tc, tabc, .3))
    # sub dial spec (upper right)
    if p.get("chip"):
        sr = p.get("sr", 108); sx = p.get("sx", (tx0 + tx1) / 2 + 6); sy = ty0 - sr - 34
        d.ellipse(P(sx - sr + 9, sy - sr + 10, sx + sr + 9, sy + sr + 10), fill=ink)
        sc = p.get("chipc", WHITE)
        d.ellipse(P(sx - sr, sy - sr, sx + sr, sy + sr), fill=sc, outline=ink, width=int(4 * S))
        _ticks(d, sx, sy, sr - 10, mix(sc, ink, .35), n=24)
        l0, l1 = p["chip"]; t2 = _on(sc)
        d.text(P(sx, sy - 8), l0, font=fit(d, l0, "Poppins-Bold.ttf", sr * .44, sr * 1.35), fill=t2, anchor="mm")
        d.text(P(sx, sy + sr * .36), l1, font=fit(d, l1, "Poppins-Bold.ttf", sr * .19, sr * 1.3), fill=t2, anchor="mm")
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES41 = {"CE": template_ce, "CF": template_cf}
