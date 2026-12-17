"""Style set 42 (added 17 Dec 2026):
CG shopping cart poster (a big flat side view shopping cart with a wire grid basket, the product riding in the basket,
speed lines behind, the price on a swallowtail flag flying from a pole at the back of the cart, one spec in a round
badge; collection mode puts up to three products in the basket, each with its own price pill on the basket front),
CH phone shop screen poster (a flat phone showing an online shop product card: address pill with everydaycart.online,
product tile, name, price with struck regular, an Order now button and a flat pointer; a spec tile and an inbox chat
bubble float beside it; collection mode lists up to three product rows on the screen).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw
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


def _crop(pr):
    return pr.crop(pr.getbbox())


def _scale_of(pr, mw, mh):
    return min(mw / pr.width, mh / pr.height)


def _dots(d, bg, ink, y0, y1, step=54, r=4, amt=.08):
    c = mix(bg, ink, amt)
    for j, y in enumerate(range(int(y0), int(y1), step)):
        for x in range(20 + (step // 2 if j % 2 else 0), W0, step):
            d.ellipse(P(x - r, y - r, x + r, y + r), fill=c)


def _flag(d, px, top, w, h, col, ink, p, label="PRICE"):
    """Swallowtail flag flying to the right of a pole at px; price inside."""
    notch = 40
    def poly(o):
        return P(px + o, top + o, px + w + o, top + o, px + w - notch + o, top + h / 2 + o, px + w + o, top + h + o, px + o, top + h + o)
    d.polygon(poly(9), fill=ink)
    d.polygon(poly(0), fill=col, outline=ink, width=int(4 * S))
    tc = _on(col); sub = mix(tc, col, .35)
    cx = px + (w - notch) / 2 + 4
    lab = p.get("flag_label", label)
    d.text(P(cx, top + 40), lab, font=f("Poppins-Bold.ttf", 22), fill=sub, anchor="mm")
    pt = tk(p["price"])
    d.text(P(cx, top + h / 2 + 4), pt, font=fit(d, pt, "Poppins-Bold.ttf", 54, w - notch - 30), fill=tc, anchor="mm")
    reg = p.get("regular")
    if reg and reg > p["price"]:
        rt = "Regular " + tk(reg); rfo = f("Poppins-Medium.ttf", 20); rw = d.textlength(rt, font=rfo) / S
        strike(d, cx - rw / 2, top + h - 50, rt, rfo, sub)


def _badge(d, cx, cy, r, col, ink, lines):
    d.ellipse(P(cx - r + 8, cy - r + 9, cx + r + 8, cy + r + 9), fill=ink)
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=col, outline=ink, width=int(4 * S))
    d.ellipse(P(cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12), outline=mix(col, ink, .3), width=int(2 * S))
    tc = _on(col)
    d.text(P(cx, cy - r * .12), lines[0], font=fit(d, lines[0], "Poppins-Bold.ttf", r * .5, r * 1.45), fill=tc, anchor="mm")
    d.text(P(cx, cy + r * .38), lines[1], font=fit(d, lines[1], "Poppins-Bold.ttf", r * .2, r * 1.4), fill=tc, anchor="mm")


# ---------------- Template CG: shopping cart poster ----------------
def template_cg(p):
    bg = p.get("bg", (255, 236, 214)); ink = p.get("ink", (30, 28, 46)); acc = p.get("acc", (255, 196, 70))
    cart = p.get("cart", (240, 90, 90)); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", ink), p.get("h2c", cart), W0 - 100, size=p.get("hs", 56))
    _dots(d, bg, ink, top + 30, CY - 20)
    items = p.get("items")
    # cart geometry
    bx0, bx1 = p.get("bx0", 150), p.get("bx1", 800)          # basket top edge
    bt = p.get("basket_top", 600); bb = p.get("basket_bot", 840)
    ins = 60                                                    # bottom inset
    gy = CY - 52                                                # ground
    wr = 34
    # halo behind products
    hx = (bx0 + bx1) / 2; hy = bt - 60
    hr = p.get("halo_r", 250)
    d.ellipse(P(hx - hr, hy - hr, hx + hr, hy + hr), fill=p.get("halo", mix(bg, WHITE, .55)))
    # speed lines (left of the basket)
    for k, (yy, ln) in enumerate(((bt + 50, 110), (bt + 110, 80), (bt + 170, 120))):
        x1 = bx0 - 30 - k * 6; d.rounded_rectangle(P(x1 - ln, yy, x1, yy + 16), radius=8 * S, fill=mix(bg, ink, .22))
    # flag pole (behind basket) at the back right
    px = bx1 - 40; ptop = top + 40
    d.rectangle(P(px - 6, ptop, px + 6, bt + 10), fill=ink)
    d.ellipse(P(px - 14, ptop - 22, px + 14, ptop + 6), fill=acc, outline=ink, width=int(3 * S))
    # basket back panel
    back = mix(cart, bg, .55)
    d.polygon(P(bx0, bt, bx1, bt, bx1 - ins, bb, bx0 + ins, bb), fill=back)
    # products
    if items:
        n = len(items); x0, x1 = bx0 + 40, bx1 - 40; cw = (x1 - x0) / n
        for i, it in enumerate(items):
            cx = x0 + cw * (i + .5)
            pr = _crop(it["img"]); mw = min(it.get("mw", 999), cw - 12); mh = it.get("mh", 380)
            sc = _scale_of(pr, mw, mh)
            _put_c(img, pr, cx + it.get("pdx", 0), bt + it.get("sink", 70) - pr.height * sc / 2, mw, mh)
    else:
        pr = _crop(p["img"]); mw = p.get("maxw", 460); mh = p.get("maxh", 430)
        sc = _scale_of(pr, mw, mh)
        _put_c(img, pr, hx + p.get("pdx", 0), bt + p.get("sink", 80) - pr.height * sc / 2, mw, mh)
    d = ImageDraw.Draw(img)
    # basket front: solid panel + wire grid
    d.polygon(P(bx0 + 10, bt + 12, bx1 + 10, bt + 12, bx1 - ins + 10, bb + 12, bx0 + ins + 10, bb + 12), fill=ink)
    d.polygon(P(bx0, bt, bx1, bt, bx1 - ins, bb, bx0 + ins, bb), fill=cart, outline=ink, width=int(5 * S))
    wire = mix(cart, ink, .35)
    nv = 9
    for k in range(1, nv):
        t = k / nv
        xa = bx0 + (bx1 - bx0) * t; xb = bx0 + ins + (bx1 - bx0 - 2 * ins) * t
        d.line(P(xa, bt + 24, xb, bb - 4), fill=wire, width=int(4 * S))
    for k in range(1, 4):
        t = k / 4; yy = bt + (bb - bt) * t
        xl = bx0 + ins * t; xr = bx1 - ins * t
        d.line(P(xl + 4, yy, xr - 4, yy), fill=wire, width=int(4 * S))
    # top rim
    d.rounded_rectangle(P(bx0 - 14, bt - 8, bx1 + 14, bt + 20), radius=14 * S, fill=p.get("rim", ink))
    # handle (left)
    hx0, hy0 = bx0 - 80, bt - 110
    d.line(P(bx0 - 6, bt + 6, hx0 + 20, hy0 + 20), fill=ink, width=int(16 * S))
    d.rounded_rectangle(P(hx0 - 30, hy0 - 6, hx0 + 50, hy0 + 30), radius=18 * S, fill=acc, outline=ink, width=int(4 * S))
    # chassis + wheels
    fy = bb + 50
    d.line(P(bx0 + ins + 10, bb, bx0 + ins - 10, fy), fill=ink, width=int(12 * S))
    d.line(P(bx1 - ins - 10, bb, bx1 - ins + 10, fy), fill=ink, width=int(12 * S))
    d.line(P(bx0 + ins - 40, fy, bx1 - ins + 30, fy), fill=ink, width=int(12 * S))
    for wx in (bx0 + ins + 10, bx1 - ins - 10):
        wy = gy - wr
        d.ellipse(P(wx - wr, wy - wr, wx + wr, wy + wr), fill=ink)
        d.ellipse(P(wx - wr * .45, wy - wr * .45, wx + wr * .45, wy + wr * .45), fill=acc)
        d.line(P(wx, fy, wx, wy - wr + 4), fill=ink, width=int(10 * S))
    d.rounded_rectangle(P(40, gy, W0 - 40, gy + 8), radius=4 * S, fill=mix(bg, ink, .3))
    # price pills (collection) on the basket front
    if items:
        n = len(items); x0, x1 = bx0 + 40, bx1 - 40; cw = (x1 - x0) / n
        for i, it in enumerate(items):
            cx = x0 + cw * (i + .5); ly = bt + 48
            lt = it["name"]; lf = fit(d, lt, "Poppins-Bold.ttf", 20, cw - 22); lw = d.textlength(lt, font=lf) / S
            d.rounded_rectangle(P(cx - lw / 2 - 14, ly, cx + lw / 2 + 14, ly + 36), radius=10 * S, fill=WHITE, outline=ink, width=int(3 * S))
            d.text(P(cx, ly + 18), lt, font=lf, fill=ink, anchor="mm")
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 28); pw = d.textlength(pt, font=pf) / S
            py = ly + 48; pc = it.get("pillc", acc)
            d.rounded_rectangle(P(cx - pw / 2 - 16, py + 5, cx + pw / 2 + 22, py + 51), radius=23 * S, fill=ink)
            d.rounded_rectangle(P(cx - pw / 2 - 18, py, cx + pw / 2 + 18, py + 46), radius=23 * S, fill=pc, outline=ink, width=int(3 * S))
            d.text(P(cx, py + 23), pt, font=pf, fill=_on(pc), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 17); rw = d.textlength(rt, font=rfo) / S
                d.rounded_rectangle(P(cx - rw / 2 - 10, py + 56, cx + rw / 2 + 10, py + 84), radius=8 * S, fill=WHITE)
                strike(d, cx - rw / 2, py + 59, rt, rfo, mix(ink, WHITE, .3))
    # flag with price
    FW, FH = p.get("flag_w", 300), p.get("flag_h", 200)
    fx = min(px + 6, W0 - 46 - FW)
    _flag(d, fx, ptop + 6, FW, FH, p.get("flagc", acc), ink, p, label=p.get("flag_label", "FROM" if items else "PRICE"))
    if p.get("chip"):
        _badge(d, p.get("bx", 170), p.get("by", top + 150), p.get("br", 92), p.get("chipc", WHITE), ink, p["chip"])
    _card(d, p, bg, ink, p.get("cardacc", cart), CY)
    return rf.finish(img, p["out"])


# ---------------- Template CH: phone shop screen poster ----------------
def _lock(d, x, y, col):
    d.arc(P(x - 7, y - 14, x + 7, y + 2), start=180, end=360, fill=col, width=int(3 * S))
    d.rounded_rectangle(P(x - 10, y - 5, x + 10, y + 11), radius=3 * S, fill=col)


def _pointer(d, x, y, col, ink, s=1.0):
    pts = [(0, 0), (0, 62), (15, 48), (27, 74), (39, 68), (27, 43), (47, 42)]
    def tr(o): return P(*[v for (a, b) in pts for v in (x + a * s + o, y + b * s + o)])
    d.polygon(tr(6), fill=ink)
    d.polygon(tr(0), fill=col, outline=ink, width=int(3 * S))


def _bubble(d, box, col, ink, text, sub=None):
    x0, y0, x1, y1 = box
    _shadow_rr(d, box, 28, col, ink, 4, (9, 10))
    d.polygon(P(x0 + 50, y1 - 2, x0 + 30, y1 + 36, x0 + 92, y1 - 2), fill=col)
    d.line(P(x0 + 50, y1, x0 + 30, y1 + 36, x0 + 92, y1 - 1), fill=ink, width=int(4 * S))
    tc = _on(col); cx = (x0 + x1) / 2
    if sub:
        d.text(P(cx, (y0 + y1) / 2 - 18), text, font=fit(d, text, "Poppins-Bold.ttf", 30, x1 - x0 - 40), fill=tc, anchor="mm")
        d.text(P(cx, (y0 + y1) / 2 + 22), sub, font=fit(d, sub, "Poppins-Medium.ttf", 22, x1 - x0 - 40), fill=mix(tc, col, .25), anchor="mm")
    else:
        d.text(P(cx, (y0 + y1) / 2), text, font=fit(d, text, "Poppins-Bold.ttf", 30, x1 - x0 - 40), fill=tc, anchor="mm")


def template_ch(p):
    bg = p.get("bg", (226, 236, 255)); ink = p.get("ink", (22, 26, 48)); acc = p.get("acc", (255, 120, 80))
    scr = p.get("screen", WHITE); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", ink), p.get("h2c", acc), W0 - 100, size=p.get("hs", 56))
    # big background shapes
    d.ellipse(P(W0 - 360, top + 120, W0 + 160, top + 640), fill=p.get("blob", mix(bg, WHITE, .45)))
    for (sx, sy, sr, c) in ((620, top + 60, 14, acc), (W0 - 70, CY - 120, 11, p.get("h2c", acc)), (70, CY - 70, 10, acc)):
        d.rectangle(P(sx - sr, sy - 3, sx + sr, sy + 3), fill=c); d.rectangle(P(sx - 3, sy - sr, sx + 3, sy + sr), fill=c)
    # phone
    x0, x1 = p.get("ph_x0", 86), p.get("ph_x1", 590); y0 = top + 34; y1 = CY - 30
    d.rounded_rectangle(P(x0 + 14, y0 + 16, x1 + 14, y1 + 16), radius=56 * S, fill=mix(bg, ink, .35))
    d.rounded_rectangle(P(x0, y0, x1, y1), radius=56 * S, fill=p.get("body", ink))
    sx0, sy0, sx1, sy1 = x0 + 18, y0 + 18, x1 - 18, y1 - 18
    d.rounded_rectangle(P(sx0, sy0, sx1, sy1), radius=40 * S, fill=scr)
    cxp = (x0 + x1) / 2
    d.rounded_rectangle(P(cxp - 60, sy0 + 12, cxp + 60, sy0 + 40), radius=14 * S, fill=p.get("body", ink))
    # address pill
    ay = sy0 + 58
    d.rounded_rectangle(P(sx0 + 22, ay, sx1 - 22, ay + 50), radius=25 * S, fill=mix(scr, ink, .07))
    _lock(d, sx0 + 52, ay + 22, mix(scr, ink, .55))
    d.text(P(sx0 + 74, ay + 25), "everydaycart.online", font=f("Poppins-Medium.ttf", 22), fill=mix(scr, ink, .7), anchor="lm")
    items = p.get("items")
    btn_y1 = sy1 - 26; btn_y0 = btn_y1 - 66
    btnc = p.get("btnc", acc)
    if items:
        hy = ay + 74
        d.text(P(sx0 + 26, hy), p.get("list_title", "Picks for you"), font=fit(d, p.get("list_title", "Picks for you"), "Poppins-Bold.ttf", 28, sx1 - sx0 - 52), fill=ink, anchor="la")
        ry = hy + 52; rh = (btn_y0 - 18 - ry) / len(items)
        for i, it in enumerate(items):
            r0 = ry + rh * i; r1 = r0 + rh - 14
            d.rounded_rectangle(P(sx0 + 20, r0, sx1 - 20, r1), radius=20 * S, fill=mix(scr, it.get("tile", acc), .16))
            ts = r1 - r0 - 20
            d.rounded_rectangle(P(sx0 + 30, r0 + 10, sx0 + 30 + ts, r1 - 10), radius=16 * S, fill=it.get("tile", acc))
            _put_c(img, _crop(it["img"]), sx0 + 30 + ts / 2, (r0 + r1) / 2, ts - 18, ts - 14)
            d = ImageDraw.Draw(img)
            tx = sx0 + 30 + ts + 18; tw = sx1 - 30 - tx
            d.text(P(tx, r0 + 18), it["name"], font=fit(d, it["name"], "Poppins-Bold.ttf", 23, tw), fill=ink, anchor="la")
            if it.get("sub"):
                d.text(P(tx, r0 + 50), it["sub"], font=fit(d, it["sub"], "Poppins-Medium.ttf", 18, tw), fill=mix(ink, scr, .4), anchor="la")
            pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 30)
            d.text(P(tx, r1 - 16), pt, font=pf, fill=p.get("pricec", ink), anchor="ld")
            if it.get("regular") and it["regular"] > it["price"]:
                pw = d.textlength(pt, font=pf) / S
                strike(d, tx + pw + 12, r1 - 40, tk(it["regular"]), f("Poppins-Medium.ttf", 18), mix(ink, scr, .45))
    else:
        ty0 = ay + 72; ty1 = p.get("tile_y1", btn_y0 - 150)
        tile = p.get("tile", mix(acc, WHITE, .7))
        d.rounded_rectangle(P(sx0 + 22, ty0, sx1 - 22, ty1), radius=26 * S, fill=tile)
        tcx = (sx0 + sx1) / 2; tcy = (ty0 + ty1) / 2
        rr = min(sx1 - sx0 - 44, ty1 - ty0) * .40
        d.ellipse(P(tcx - rr, tcy - rr, tcx + rr, tcy + rr), fill=mix(tile, WHITE, .45))
        _put_c(img, _crop(p["img"]), tcx + p.get("pdx", 0), tcy + p.get("pdy", 0), p.get("maxw", sx1 - sx0 - 90), p.get("maxh", ty1 - ty0 - 40))
        d = ImageDraw.Draw(img)
        # dots (gallery indicator)
        for k in range(3):
            c = ink if k == 0 else mix(tile, ink, .25); dx = tcx - 24 + k * 24
            d.ellipse(P(dx - 6, ty1 - 26, dx + 6, ty1 - 14), fill=c)
        nm = p.get("short", p["title"])
        d.text(P(sx0 + 28, ty1 + 18), nm, font=fit(d, nm, "Poppins-Bold.ttf", 27, sx1 - sx0 - 56), fill=ink, anchor="la")
        pt = tk(p["price"]); pf = fit(d, pt, "Poppins-Bold.ttf", 50, 260)
        d.text(P(sx0 + 28, ty1 + 120), pt, font=pf, fill=p.get("pricec", ink), anchor="ls")
        if p.get("regular") and p["regular"] > p["price"]:
            pw = d.textlength(pt, font=pf) / S
            strike(d, sx0 + 28 + pw + 16, ty1 + 84, tk(p["regular"]), f("Poppins-Medium.ttf", 24), mix(ink, scr, .45))
            # struck regular already shows the difference: no percentage or offer badge
    # order button
    d.rounded_rectangle(P(sx0 + 24, btn_y0 + 6, sx1 - 24, btn_y1 + 6), radius=33 * S, fill=ink)
    d.rounded_rectangle(P(sx0 + 24, btn_y0, sx1 - 24, btn_y1), radius=33 * S, fill=btnc, outline=ink, width=int(3 * S))
    d.text(P(cxp, (btn_y0 + btn_y1) / 2), "Order now", font=f("Poppins-Bold.ttf", 28), fill=_on(btnc), anchor="mm")
    _pointer(d, cxp + 120, btn_y0 + 26, WHITE, ink, 1.0)
    # right column: spec tile + inbox bubble
    rx0, rx1 = x1 + 46, W0 - 44; rcx = (rx0 + rx1) / 2
    if p.get("chip"):
        _spec_tile(d, rcx, top + 150, rx1 - rx0, 170, p.get("chipc", acc), ink, p["chip"])
    if p.get("chip2"):
        _spec_tile(d, rcx, top + 360, rx1 - rx0, 170, p.get("chip2c", WHITE), ink, p["chip2"])
    by0 = p.get("bubble_y", CY - 290)
    _bubble(d, (rx0, by0, rx1, by0 + 130), p.get("bubblec", WHITE), ink, "Inbox us", "to place your order")
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES42 = {"CG": template_cg, "CH": template_ch}
