"""Style set 26 (added 1 Dec 2026):
BA split-flap board poster (dark departure board background with faint flat row lines, the hook spelled out in flat
split-flap tiles (each letter on its own tile with a split line), a second headline line under it, a rounded colour
panel on the left with a big flat disc holding the product, a "board" column on the right with the price in split-flap
digits, the struck regular price and short spec rows with flat status chips, rounded info card with Bangla line, title
and tick chips below),
BB tear-off calendar poster (solid colour with a flat dot pattern, big white calendar sheet with a solid offset shadow,
flat ring binding loops, a coloured month band, the product on a pale disc on the sheet, the price written inside a flat
"marked date" ring, a mini month grid with today's date filled, torn paper edge of the previous sheet peeking above,
headline above, rounded info card with Bangla line, title and tick chips below).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import calendar
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _lum, _on
from render_styles20 import _put, _tagpill
from render_styles23 import _headline, _card

WHITE = (255, 255, 255)


# ---------------- Template BA: split-flap board poster ----------------
def _flaps(d, text, x0, y, tw, th, tile, ch, gap=6, font_k=.78):
    """Draw text as split-flap tiles starting at x0. Spaces become empty gaps. Returns end x."""
    ft = f("Poppins-Bold.ttf", th * font_k * .82)
    x = x0
    for c in text:
        if c == " ":
            x += tw * .45; continue
        if c in ",.":
            d.text(P(x + tw * .14, y + th * .86), c, font=ft, fill=ch, anchor="ms"); x += tw * .28 + gap; continue
        d.rounded_rectangle(P(x, y, x + tw, y + th), radius=max(4, tw * .12) * S, fill=tile)
        d.text(P(x + tw / 2, y + th / 2 + th * .02), c, font=ft, fill=ch, anchor="mm")
        d.line(P(x, y + th / 2, x + tw, y + th / 2), fill=mix(tile, (0, 0, 0), .45), width=max(2, int(2.5 * S)))
        x += tw + gap
    return x - gap


def _flap_width(text, tw, gap=6):
    return sum(tw * .45 if c == " " else tw * .28 + gap if c in ",." else tw + gap for c in text) - gap


def template_ba(p):
    bg = p.get("bg", (24, 28, 36)); ink = p.get("ink", (20, 22, 30)); acc = p.get("acc", (255, 196, 56))
    tile = p.get("tile", mix(bg, (0, 0, 0), .35)); ch = p.get("flapc", acc)
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    for y in range(0, H0, 46): d.line(P(0, y, W0, y), fill=mix(bg, WHITE, .04), width=2 * S)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, acc, _on(acc), size=20)
    # hook in split-flap tiles
    hook = p["flap"].upper(); n = len(hook)
    tw = min(70, (W0 - 96) / (n - hook.count(" ") * .55) - 6); th = tw * 1.36
    fw = _flap_width(hook, tw); fx = (W0 - fw) / 2; fy = 116
    _flaps(d, hook, fx, fy, tw, th, tile, ch)
    sub = p["sub"]; sf = fit(d, sub, "Poppins-Bold.ttf", 46, W0 - 110)
    d.text(P(W0 / 2, fy + th + 22), sub, font=sf, fill=p.get("subc", WHITE), anchor="mt")
    top = fy + th + 22 + sf.size / S + 34
    # left product panel
    px0, px1, py0, py1 = 40, 610, top, CY - 30
    pan = p.get("panel", acc)
    d.rounded_rectangle(P(px0, py0, px1, py1), radius=34 * S, fill=pan)
    cx, cy = (px0 + px1) / 2, (py0 + py1) / 2 + p.get("disc_dy", 0)
    r = min(px1 - px0, py1 - py0) * .40
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=p.get("disc", mix(pan, WHITE, .45)))
    # flat sparkle dots on panel
    for (sx, sy, sr) in ((px0 + 46, py0 + 46, 9), (px1 - 50, py0 + 70, 6), (px0 + 70, py1 - 60, 6), (px1 - 46, py1 - 46, 10)):
        d.ellipse(P(sx - sr, sy - sr, sx + sr, sy + sr), fill=mix(pan, WHITE, .6))
    _put(img, p["img"], cx + p.get("dx", 0), cy + p.get("dy", 0), p.get("maxw", 420), p.get("maxh", 420), p.get("ang", 0))
    d = ImageDraw.Draw(img)
    # name chip at panel bottom
    nm = p.get("name_box", "")
    if nm:
        nf = fit(d, nm, "Poppins-Bold.ttf", 25, px1 - px0 - 80); nw = d.textlength(nm, font=nf) / S + 40
        d.rounded_rectangle(P(cx - nw / 2, py1 - 66, cx + nw / 2, py1 - 22), radius=22 * S, fill=bg)
        d.text(P(cx, py1 - 44), nm, font=nf, fill=WHITE, anchor="mm")
    # right board column
    bx0, bx1 = 636, W0 - 40
    d.rounded_rectangle(P(bx0, py0, bx1, py1), radius=26 * S, fill=mix(bg, WHITE, .07))
    lab = f("Poppins-Bold.ttf", 21); y = py0 + 30
    d.text(P(bx0 + 26, y), p.get("plabel", "PRICE TODAY"), font=lab, fill=mix(bg, WHITE, .6))
    y += 40
    ptxt = f"{p['price']:,}"
    ptw = min(56, (bx1 - bx0 - 52 - 52) / (len(ptxt) - ptxt.count(',') * .7) - 5); pth = ptw * 1.38
    ex = _flaps(d, ptxt, bx0 + 26, y, ptw, pth, tile, p.get("pricec", WHITE), gap=5)
    d.text(P(ex + 10, y + pth - 6), "Tk", font=f("Poppins-Bold.ttf", 30), fill=p.get("pricec", WHITE), anchor="ls")
    y += pth + 14
    if p.get("regular") and p["regular"] > p["price"]:
        rt = "Regular " + tk(p["regular"]); strike(d, bx0 + 28, y, rt, f("Poppins-Medium.ttf", 22), mix(bg, WHITE, .6))
        y += 44
    d.line(P(bx0 + 24, y, bx1 - 24, y), fill=mix(bg, WHITE, .16), width=2 * S); y += 22
    specs = p.get("specs", [])
    rows = max(1, len(specs)); rh = (py1 - 20 - y) / rows
    for i, (k, v) in enumerate(specs):
        yc = y + rh / 2
        d.text(P(bx0 + 26, yc - 20), k.upper(), font=f("Poppins-Bold.ttf", 18), fill=mix(bg, WHITE, .5), anchor="ls")
        vf = fit(d, v, "Poppins-Bold.ttf", 29, bx1 - bx0 - 70)
        d.text(P(bx0 + 26, yc + 22), v, font=vf, fill=WHITE, anchor="ls")
        d.rounded_rectangle(P(bx1 - 62, yc - 38, bx1 - 24, yc - 22), radius=8 * S, fill=p.get("dotc", (90, 220, 140)))
        if i < rows - 1: d.line(P(bx0 + 24, y + rh, bx1 - 24, y + rh), fill=mix(bg, WHITE, .12), width=2 * S)
        y += rh
    _card(d, p, mix(bg, pan, .55), ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BB: tear-off calendar poster ----------------
def template_bb(p):
    bg = p.get("bg", (255, 214, 120)); ink = p.get("ink", (30, 26, 40)); acc = p.get("acc", (226, 64, 64))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    dc = mix(bg, WHITE, .28) if _lum(bg) < 190 else mix(bg, ink, .07)
    for j, y in enumerate(range(20, H0, 52)):
        for x in range(20 + (26 if j % 2 else 0), W0, 52): d.ellipse(P(x - 4, y - 4, x + 4, y + 4), fill=dc)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, ink, WHITE, size=20)
    top = _headline(d, p, bg, ink, y=108) + 40
    sx0, sx1, sy0, sy1 = 60, W0 - 60, top + 22, CY - 34
    paper = p.get("paper", WHITE); band = p.get("band", acc)
    # previous torn sheet peeking above (zigzag bottom)
    zy = sy0 + 6
    d.rectangle(P(sx0 + 10, sy0 - 26, sx1 - 10, zy), fill=mix(paper, bg, .35))
    pts = [P(sx0 + 10, zy)]; x = sx0 + 10; k = 0
    while x < sx1 - 10:
        x = min(x + 18, sx1 - 10); k += 1; pts.append(P(x, zy + (10 if k % 2 else 0)))
    pts += [P(sx1 - 10, sy0 - 26), P(sx0 + 10, sy0 - 26)]
    d.polygon(pts, fill=mix(paper, bg, .35))
    # sheet with offset shadow
    d.rounded_rectangle(P(sx0 + 14, sy0 + 16, sx1 + 14, sy1 + 16), radius=24 * S, fill=p.get("shadow", mix(bg, ink, .35)))
    d.rounded_rectangle(P(sx0, sy0, sx1, sy1), radius=24 * S, fill=paper)
    bh = 96
    d.rounded_rectangle(P(sx0, sy0, sx1, sy0 + bh), radius=24 * S, fill=band)
    d.rectangle(P(sx0, sy0 + bh - 30, sx1, sy0 + bh), fill=band)
    mon, yr = p.get("month", "DECEMBER"), p.get("year", "2026")
    d.text(P(sx0 + 36, sy0 + bh / 2 + 8), mon, font=f("Poppins-Bold.ttf", 46), fill=_on(band), anchor="lm")
    d.text(P(sx1 - 36, sy0 + bh / 2 + 8), yr, font=f("Poppins-Bold.ttf", 38), fill=_on(band), anchor="rm")
    # ring binding
    for i in range(7):
        rx = sx0 + 80 + i * (sx1 - sx0 - 160) / 6
        d.ellipse(P(rx - 13, sy0 + 12, rx + 13, sy0 + 38), fill=mix(band, ink, .55))
        d.rounded_rectangle(P(rx - 6, sy0 - 34, rx + 6, sy0 + 26), radius=6 * S, fill=p.get("ringc", (70, 74, 86)))
    # product
    by0 = sy0 + bh
    pcx, pcy = sx0 + (sx1 - sx0) * .38, (by0 + sy1) / 2 + p.get("dy0", 0)
    r = min((sx1 - sx0) * .34, (sy1 - by0) * .44) * p.get('rk', 1)
    d.ellipse(P(pcx - r, pcy - r, pcx + r, pcy + r), fill=p.get("disc", mix(band, WHITE, .82)))
    _put(img, p["img"], pcx + p.get("dx", 0), pcy + p.get("dy", 0), p.get("maxw", 400), p.get("maxh", 400), p.get("ang", 0))
    d = ImageDraw.Draw(img)
    # marked date price ring
    rx, ry, rr = sx1 - 170, by0 + 128, 112
    mk = p.get("markc", acc)
    d.ellipse(P(rx - rr, ry - rr, rx + rr, ry + rr), fill=p.get("markfill", mix(mk, WHITE, .86)))
    d.ellipse(P(rx - rr, ry - rr, rx + rr, ry + rr), outline=mk, width=8 * S)
    d.arc(P(rx - rr - 12, ry - rr - 6, rx + rr + 10, ry + rr + 12), 200, 330, fill=mk, width=5 * S)
    d.text(P(rx, ry - 52), p.get("plabel", "ONLY"), font=f("Poppins-Bold.ttf", 21), fill=ink, anchor="mm")
    pt = tk(p["price"]); d.text(P(rx, ry - 6), pt, font=fit(d, pt, "Poppins-Bold.ttf", 50, rr * 1.7), fill=mk if _lum(mk) < 170 else ink, anchor="mm")
    if p.get("regular") and p["regular"] > p["price"]:
        rt = "Regular " + tk(p["regular"]); rfo = fit(d, rt, "Poppins-Medium.ttf", 19, rr * 1.5); rw = d.textlength(rt, font=rfo) / S
        strike(d, rx - rw / 2, ry + 34, rt, rfo, ink)
    # mini month grid
    gy = ry + rr + 34; cw = 40; gx = sx1 - 30 - 7 * cw
    yy, mm, today = p.get("ymd", (2026, 12, 1))
    hf = f("Poppins-Bold.ttf", 17); nf = f("Poppins-Medium.ttf", 17)
    for i, wd in enumerate("SMTWTFS"):
        d.text(P(gx + cw * i + cw / 2, gy), wd, font=hf, fill=mix(ink, paper, .45), anchor="mm")
    first = (calendar.weekday(yy, mm, 1) + 1) % 7; ndays = calendar.monthrange(yy, mm)[1]
    rows = (first + ndays + 6) // 7; ch = min(36, (sy1 - 26 - gy - 22) / rows)
    for day in range(1, ndays + 1):
        k = first + day - 1; cxx = gx + cw * (k % 7) + cw / 2; cyy = gy + 30 + ch * (k // 7)
        if day == today:
            d.ellipse(P(cxx - 16, cyy - 16, cxx + 16, cyy + 16), fill=mk)
            d.text(P(cxx, cyy), str(day), font=hf, fill=_on(mk), anchor="mm")
        else:
            d.text(P(cxx, cyy), str(day), font=nf, fill=ink, anchor="mm")
    # name strip bottom left of sheet
    nm = p.get("name_box", "")
    if nm:
        nf2 = fit(d, nm, "Poppins-Bold.ttf", 26, (sx1 - sx0) * .6); nw = d.textlength(nm, font=nf2) / S + 40
        d.rounded_rectangle(P(pcx - nw / 2, sy1 - 62, pcx + nw / 2, sy1 - 18), radius=22 * S, fill=ink)
        d.text(P(pcx, sy1 - 40), nm, font=nf2, fill=WHITE, anchor="mm")
    _card(d, p, bg, ink, acc, CY)
    return rf.finish(img, p["out"])


TEMPLATES26 = {"BA": template_ba, "BB": template_bb}
