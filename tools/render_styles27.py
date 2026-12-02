"""Style set 27 (added 2 Dec 2026):
BC big number poster (Swiss grid layout: solid colour with thin flat grid lines, bold left aligned two line headline,
the price written as a giant flat numeral across the middle with the product overlapping it, a flat round "Tk"
sticker, numbered 01/02/03 spec rows in a side column, rounded info card with Bangla line, title and tick chips below),
BD hanging tags poster (solid colour with flat confetti, a sagging flat string across the top with little wooden clips,
big rounded price tags with punched holes hang from it: one big tag holding the product with a small rotated price tag
beside it, or in collection mode two or three tags each holding a product, its short name and price; bold centred
headline, rounded info card with Bangla line, title and tick chips below).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math, random
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _lum, _on
from render_styles20 import _put, _tagpill, _stand
from render_styles23 import _headline, _card

WHITE = (255, 255, 255)


# ---------------- Template BC: big number poster ----------------
def template_bc(p):
    bg = p.get("bg", (246, 240, 228)); ink = p.get("ink", (24, 24, 32)); acc = p.get("acc", (236, 80, 50))
    num = p.get("numc", acc); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    gl = mix(bg, ink, .07) if _lum(bg) > 140 else mix(bg, WHITE, .07)
    for x in range(48, W0, 82): d.line(P(x, 0, x, CY - 10), fill=gl, width=2 * S)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, ink if _lum(bg) > 140 else acc, WHITE if _lum(bg) > 140 else _on(acc), size=20)
    top = _headline(d, p, bg, ink if _lum(bg) > 140 else WHITE, y=110)
    # thick accent rule under headline
    d.rectangle(P(48, top + 14, 220, top + 26), fill=acc)
    # giant numeral
    ntxt = f"{p['price']:,}"
    zone0, zone1 = top + 50, CY - 40
    nf = fit(d, ntxt, "Poppins-Bold.ttf", 330, p.get("num_w", 620))
    nh = nf.size / S
    base = zone1 - 6
    d.text(P(44, base), ntxt, font=nf, fill=num, anchor="ls")
    nw = d.textlength(ntxt, font=nf) / S
    # product stands on the numeral, its lower part overlapping the digits
    pcx = p.get("pcx", 44 + nw / 2)
    foot = base - nh * p.get("overlap", .42)
    if p.get("disc"):
        r = p.get("disc_r", 150); dcy = foot - p.get("disc_dy", 170)
        d.ellipse(P(pcx - r, dcy - r, pcx + r, dcy + r), fill=p["disc"])
    _stand(img, p["img"], pcx + p.get("dx", 0), foot + p.get("dy", 0), p.get("maxw", 440), min(p.get("maxh", 440), foot - zone0 + 10))
    d = ImageDraw.Draw(img)
    # Tk sticker at the end of the numeral
    sr = 44; sx = min(44 + nw + 8 + sr, 680); sy = base - nh * .62
    d.ellipse(P(sx - sr, sy - sr, sx + sr, sy + sr), fill=acc)
    d.text(P(sx, sy + 2), "Tk", font=f("Poppins-Bold.ttf", 34), fill=_on(acc) if _lum(acc) < 150 else ink, anchor="mm")
    # side column
    cx0, cx1 = 740, W0 - 40
    y = zone0 + 6
    lc = mix(ink, bg, .35) if _lum(bg) > 140 else mix(WHITE, bg, .3)
    tc = ink if _lum(bg) > 140 else WHITE
    d.text(P(cx0, y), p.get("plabel", "PRICE"), font=f("Poppins-Bold.ttf", 20), fill=lc); y += 32
    pt = tk(p["price"]); d.text(P(cx0, y), pt, font=fit(d, pt, "Poppins-Bold.ttf", 46, cx1 - cx0), fill=acc if p.get("pacc", True) else tc); y += 62
    if p.get("regular") and p["regular"] > p["price"]:
        strike(d, cx0 + 2, y, "Regular " + tk(p["regular"]), f("Poppins-Medium.ttf", 21), lc); y += 46
    d.line(P(cx0, y, cx1, y), fill=tc, width=3 * S); y += 22
    specs = p.get("specs", []); rh = (zone1 - y) / max(1, len(specs))
    for i, (k, v) in enumerate(specs):
        d.text(P(cx0, y + 4), f"0{i + 1}", font=f("Poppins-Bold.ttf", 28), fill=acc)
        d.text(P(cx0 + 52, y + 8), k.upper(), font=f("Poppins-Bold.ttf", 17), fill=lc)
        vf = fit(d, v, "Poppins-Bold.ttf", 25, cx1 - cx0 - 52)
        d.text(P(cx0 + 52, y + 34), v, font=vf, fill=tc)
        y += rh
        if i < len(specs) - 1: d.line(P(cx0, y - 14, cx1, y - 14), fill=gl if _lum(bg) > 140 else mix(bg, WHITE, .18), width=2 * S)
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


# ---------------- Template BD: hanging tags poster ----------------
def _tag_layer(w, h, fill, hole_c, string_c):
    pad = 10
    L = Image.new("RGBA", P(w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    n = min(56, w * .2)
    pts = [(pad + n, pad), (pad + w - n, pad), (pad + w, pad + n), (pad + w, pad + h), (pad, pad + h), (pad, pad + n)]
    d.polygon([P(*q) for q in pts], fill=fill)
    # round bottom corners with small discs overlay trick: draw rounded rect for lower part
    d.rounded_rectangle(P(pad, pad + n, pad + w, pad + h), radius=26 * S, fill=fill)
    hx, hy, hr = pad + w / 2, pad + 30, 13
    d.ellipse(P(hx - hr - 6, hy - hr - 6, hx + hr + 6, hy + hr + 6), fill=mix(fill, string_c, .25))
    d.ellipse(P(hx - hr, hy - hr, hx + hr, hy + hr), fill=hole_c)
    return L, pad


def _string_y(x, x0, x1, y0, sag):
    t = (x - x0) / (x1 - x0)
    return y0 + sag * 4 * t * (1 - t)


def template_bd(p):
    bg = p.get("bg", (40, 70, 160)); ink = p.get("ink", (26, 24, 40)); acc = p.get("acc", (255, 200, 60))
    string_c = p.get("stringc", WHITE); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    rnd = random.Random(p["out"])
    conf = p.get("confetti", [mix(bg, WHITE, .3), acc])
    for _ in range(46):
        x, y = rnd.uniform(20, W0 - 20), rnd.uniform(20, CY - 20); c = rnd.choice(conf); s = rnd.uniform(5, 10)
        if abs(x - W0 / 2) < 330 and 80 < y < 280: continue          # headline
        if not p.get("items") and x > 680 and y > 640: continue      # spec lines under the price tag
        if x < 240 and y < 90: continue                              # logo chip
        if rnd.random() < .5: d.ellipse(P(x - s, y - s, x + s, y + s), fill=c)
        else:
            a = rnd.uniform(0, math.pi); dx, dy = math.cos(a) * s * 1.6, math.sin(a) * s * 1.6
            d.line(P(x - dx, y - dy, x + dx, y + dy), fill=c, width=int(5 * S))
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, acc, _on(acc), size=20)
    hf = f("Poppins-Bold.ttf", p.get("hsize", 66))
    for l in p["head"]: hf = fit(d, l, "Poppins-Bold.ttf", hf.size / S, W0 - 110)
    lh = hf.size / S * 1.05; y = 108
    d.text(P(W0 / 2, y), p["head"][0], font=hf, fill=WHITE, anchor="mt")
    d.text(P(W0 / 2, y + lh), p["head"][1], font=hf, fill=p.get("h2c", acc), anchor="mt")
    y0 = y + 2 * lh + 34
    x0, x1, sag = -20, W0 + 20, p.get("sag", 60)
    pts = [P(x, _string_y(x, x0, x1, y0, sag)) for x in range(x0, x1 + 1, 10)]
    d.line(pts, fill=string_c, width=4 * S)
    tagc = p.get("tagc", WHITE); clip = p.get("clipc", (214, 160, 96))
    items = p.get("items")
    bottom = CY - 36

    def hang(cx, w, h, ang, top_gap):
        sy = _string_y(cx, x0, x1, y0, sag)
        L, pad = _tag_layer(w, h, tagc, bg, string_c)
        return L, pad, sy

    if items:
        n = len(items); slot = (W0 - 80) / n; w = slot - 30; h = bottom - (y0 + sag + 50)
        for i, it in enumerate(items):
            cx = 40 + slot * (i + .5); sy = _string_y(cx, x0, x1, y0, sag)
            ty = sy + 46; ang = (-3, 2, -2)[i % 3] if n == 3 else (-3, 3)[i % 2]
            L, pad = _tag_layer(w, h - (ty - (y0 + sag + 50)), tagc, bg, string_c)
            dl = ImageDraw.Draw(L); lw, lhh = L.width / S, L.height / S
            r = w * .40; pcy = pad + 60 + r + 6
            dl.ellipse(P(lw / 2 - r, pcy - r, lw / 2 + r, pcy + r), fill=it.get("disc", mix(acc, WHITE, .7)))
            _put(L, it["img"], lw / 2, pcy + it.get("dy", 0), it.get("maxw", w * .78), it.get("maxh", r * 2.1))
            dl = ImageDraw.Draw(L)
            ny = pcy + r + 30
            nf = fit(dl, it["name"], "Poppins-Bold.ttf", 27, w - 30)
            dl.text(P(lw / 2, ny), it["name"], font=nf, fill=ink, anchor="mt")
            if it.get("sub"):
                sf = fit(dl, it["sub"], "Poppins-Medium.ttf", 21, w - 30)
                dl.text(P(lw / 2, ny + 38), it["sub"], font=sf, fill=mix(ink, tagc, .4), anchor="mt")
            pyb = pad + lhh - 2 * pad - 30
            pt = tk(it["price"]); pf = fit(dl, pt, "Poppins-Bold.ttf", 44, w - 50)
            bw = dl.textlength(pt, font=pf) / S + 40
            dl.rounded_rectangle(P(lw / 2 - bw / 2, pyb - 112, lw / 2 + bw / 2, pyb - 50), radius=31 * S, fill=it.get("pc", acc))
            dl.text(P(lw / 2, pyb - 81), pt, font=pf, fill=_on(it.get("pc", acc)), anchor="mm")
            if it.get("regular"):
                rt = "Regular " + tk(it["regular"]); rfo = fit(dl, rt, "Poppins-Medium.ttf", 20, w - 40)
                rw = dl.textlength(rt, font=rfo) / S; strike(dl, lw / 2 - rw / 2, pyb - 32, rt, rfo, mix(ink, tagc, .35))
            Lr = L.rotate(ang, expand=True, resample=Image.BICUBIC)
            # tag top hole is at (lw/2, pad+30) before rotation; place so hole sits about 46 below string
            img.alpha_composite(Lr, (int(cx * S - Lr.width / 2), int((ty - 30 - pad) * S - (Lr.height - L.height) / 2)))
            d = ImageDraw.Draw(img)
            d.line(P(cx, sy, cx, ty), fill=string_c, width=3 * S)
            d.rounded_rectangle(P(cx - 9, sy - 22, cx + 9, sy + 18), radius=4 * S, fill=clip)
            d.line(P(cx, sy - 18, cx, sy + 14), fill=mix(clip, ink, .35), width=2 * S)
    else:
        # one big tag left of centre, small price tag on the right
        cx = p.get("tag_cx", 400); w = p.get("tag_w", 560)
        sy = _string_y(cx, x0, x1, y0, sag); ty = sy + 44; h = bottom - ty
        L, pad = _tag_layer(w, h, tagc, bg, string_c); dl = ImageDraw.Draw(L); lw, lhh = L.width / S, L.height / S
        r = min(w, h) * .38; pcy = pad + 70 + (h - 70 - 80) / 2
        dl.ellipse(P(lw / 2 - r, pcy - r, lw / 2 + r, pcy + r), fill=p.get("disc", mix(acc, WHITE, .65)))
        _put(L, p["img"], lw / 2 + p.get("dx", 0), pcy + p.get("dy", 0), p.get("maxw", w * .8), p.get("maxh", h * .66))
        dl = ImageDraw.Draw(L)
        nm = p.get("name_box", "")
        nf = fit(dl, nm, "Poppins-Bold.ttf", 28, w - 60); nw = dl.textlength(nm, font=nf) / S + 44
        dl.rounded_rectangle(P(lw / 2 - nw / 2, lhh - pad - 74, lw / 2 + nw / 2, lhh - pad - 26), radius=24 * S, fill=ink)
        dl.text(P(lw / 2, lhh - pad - 50), nm, font=nf, fill=WHITE, anchor="mm")
        Lr = L.rotate(p.get("ang_tag", -2), expand=True, resample=Image.BICUBIC)
        img.alpha_composite(Lr, (int(cx * S - Lr.width / 2), int((ty - 30 - pad) * S - (Lr.height - L.height) / 2)))
        d = ImageDraw.Draw(img)
        d.line(P(cx, sy, cx, ty), fill=string_c, width=3 * S)
        d.rounded_rectangle(P(cx - 9, sy - 22, cx + 9, sy + 18), radius=4 * S, fill=clip)
        # small price tag
        px = p.get("ptag_cx", 860); pw2, ph2 = 300, 330
        psy = _string_y(px, x0, x1, y0, sag); pty = psy + 70
        pc = p.get("ptagc", acc)
        L2, pad2 = _tag_layer(pw2, ph2, pc, bg, string_c); d2 = ImageDraw.Draw(L2); l2w = L2.width / S
        oc = _on(pc) if _lum(pc) < 150 else ink
        d2.text(P(l2w / 2, pad2 + 78), p.get("plabel", "ONLY"), font=f("Poppins-Bold.ttf", 24), fill=oc, anchor="mm")
        pt = tk(p["price"]); d2.text(P(l2w / 2, pad2 + 140), pt, font=fit(d2, pt, "Poppins-Bold.ttf", 60, pw2 - 40), fill=oc, anchor="mm")
        if p.get("regular") and p["regular"] > p["price"]:
            rt = "Regular " + tk(p["regular"]); rfo = fit(d2, rt, "Poppins-Medium.ttf", 22, pw2 - 40)
            rw = d2.textlength(rt, font=rfo) / S; strike(d2, l2w / 2 - rw / 2, pad2 + 196, rt, rfo, oc)
        d2.line(P(pad2 + 30, pad2 + 240, pad2 + pw2 - 30, pad2 + 240), fill=mix(pc, oc, .35), width=2 * S)
        sub = p.get("ptag_sub", "")
        if sub: d2.text(P(l2w / 2, pad2 + 280), sub, font=fit(d2, sub, "Poppins-Bold.ttf", 24, pw2 - 40), fill=oc, anchor="mm")
        L2r = L2.rotate(p.get("ang_ptag", 6), expand=True, resample=Image.BICUBIC)
        img.alpha_composite(L2r, (int(px * S - L2r.width / 2), int((pty - 30 - pad2) * S - (L2r.height - L2.height) / 2)))
        d = ImageDraw.Draw(img)
        d.line(P(px, psy, px, pty), fill=string_c, width=3 * S)
        d.rounded_rectangle(P(px - 9, psy - 22, px + 9, psy + 18), radius=4 * S, fill=clip)
        # specs under price tag
        specs = p.get("specs", [])
        sy2 = pty + ph2 + 40
        for k, v in specs:
            if sy2 > bottom - 30: break
            d.ellipse(P(px - 150, sy2 - 8, px - 134, sy2 + 8), fill=acc)
            vf = fit(d, v, "Poppins-Bold.ttf", 25, 270)
            d.text(P(px - 122, sy2), v, font=vf, fill=WHITE, anchor="lm"); sy2 += 46
    _card(d, p, bg, ink, p.get("cardacc", acc), CY)
    return rf.finish(img, p["out"])


TEMPLATES27 = {"BC": template_bc, "BD": template_bd}
