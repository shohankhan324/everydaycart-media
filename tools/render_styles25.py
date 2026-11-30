"""Style set 25 (added 30 Nov 2026):
AY Bauhaus tile poster (left aligned headline, a 4 x 3 grid of flat geometric tiles in the post palette: quarter circles,
half circles, dots, stripes and solid blocks; the product sits on a big white disc with a solid offset shadow over the
grid, a round price disc on the right, a small name strip under the disc; info card below),
AZ postage stamp poster (a big flat postage stamp with perforated edges, slightly tilted, an inner colour panel with a
flat sunburst and the product, the price printed as the stamp value, a name strip on the stamp; on the right a round
postmark with the price, flat wavy cancel lines running over the stamp corner and two feature stickers; info card below).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, wrap, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles16 import _paste_c
from render_styles19 import _lum, _on
from render_styles20 import _tagpill, _put
from render_styles23 import _headline, _card

WHITE = (255, 255, 255)


# ---------------- Template AY: Bauhaus tile poster ----------------
def _tile(d, x0, y0, x1, y1, kind, a, b):
    """One flat tile: background a, shape b."""
    w, h = x1 - x0, y1 - y0; r = min(w, h)
    d.rectangle(P(x0, y0, x1, y1), fill=a)
    if kind == "q_tl": d.pieslice(P(x0 - r, y0 - r, x0 + r, y0 + r), 0, 90, fill=b)
    elif kind == "q_br": d.pieslice(P(x1 - r, y1 - r, x1 + r, y1 + r), 180, 270, fill=b)
    elif kind == "q_tr": d.pieslice(P(x1 - r, y0 - r, x1 + r, y0 + r), 90, 180, fill=b)
    elif kind == "q_bl": d.pieslice(P(x0 - r, y1 - r, x0 + r, y1 + r), 270, 360, fill=b)
    elif kind == "half_t": d.pieslice(P(x0, y0 - w / 2, x1, y0 + w / 2), 0, 180, fill=b)
    elif kind == "half_b": d.pieslice(P(x0, y1 - w / 2, x1, y1 + w / 2), 180, 360, fill=b)
    elif kind == "dot":
        cx, cy, rr = (x0 + x1) / 2, (y0 + y1) / 2, r * .32
        d.ellipse(P(cx - rr, cy - rr, cx + rr, cy + rr), fill=b)
    elif kind == "stripes":
        n = 5; sh = h / (2 * n)
        for k in range(n): d.rectangle(P(x0, y0 + (2 * k + .5) * sh, x1, y0 + (2 * k + 1.5) * sh), fill=b)
    elif kind == "ring":
        cx, cy, rr = (x0 + x1) / 2, (y0 + y1) / 2, r * .38
        d.ellipse(P(cx - rr, cy - rr, cx + rr, cy + rr), outline=b, width=int(22 * S))
    elif kind == "tri":
        d.polygon([P(x0, y1), P(x1, y1), P(x1, y0)], fill=b)


AY_KINDS = ["q_br", "stripes", "half_b", "q_bl", "dot", "solid", "ring", "q_tl", "tri", "q_tr", "half_t", "dot"]


def template_ay(p):
    bg = p.get("bg", (248, 240, 224)); ink = p.get("ink", (24, 24, 36)); acc = p.get("acc", (230, 70, 60))
    cols = p.get("cols", [(240, 190, 60), (40, 90, 170), (230, 70, 60), (248, 240, 224)])
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, ink, WHITE, size=20)
    top = _headline(d, p, bg, ink, y=108) + 26
    gx0, gx1, gy0, gy1 = 40, W0 - 40, top, CY - 30
    nc, nr = 4, 3; tw, th = (gx1 - gx0) / nc, (gy1 - gy0) / nr
    kinds = p.get("kinds", AY_KINDS); seed = p.get("seed", 0)
    for j in range(nr):
        for i in range(nc):
            k = j * nc + i
            a = cols[(k + seed) % len(cols)]; b = cols[(k * 3 + 1 + seed) % len(cols)]
            if b == a: b = cols[(k * 3 + 2 + seed) % len(cols)]
            kind = kinds[(k + seed) % len(kinds)]
            x0, y0 = gx0 + i * tw, gy0 + j * th
            if kind == "solid": d.rectangle(P(x0, y0, x0 + tw, y0 + th), fill=a)
            else: _tile(d, x0, y0, x0 + tw, y0 + th, kind, a, b)
    # thin ink grid lines for the poster feel
    for i in range(1, nc): d.line(P(gx0 + i * tw, gy0, gx0 + i * tw, gy1), fill=ink, width=3 * S)
    for j in range(1, nr): d.line(P(gx0, gy0 + j * th, gx1, gy0 + j * th), fill=ink, width=3 * S)
    d.rectangle(P(gx0, gy0, gx1, gy1), outline=ink, width=5 * S)
    # product disc
    cx, cy, r = p.get("dcx", gx0 + tw * 1.55), p.get("dcy", (gy0 + gy1) / 2 - 10), p.get("dr", 268)
    d.ellipse(P(cx - r + 14, cy - r + 16, cx + r + 14, cy + r + 16), fill=ink)
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=p.get("disc", WHITE), outline=ink, width=5 * S)
    _put(img, p["img"], cx + p.get("dx", 0), cy + p.get("dy", 0), p.get("maxw", 400), p.get("maxh", 400), p.get("ang", 0))
    d = ImageDraw.Draw(img)
    # name strip under disc
    nm = p.get("name_box", "")
    if nm:
        nf = fit(d, nm, "Poppins-Bold.ttf", 26, 500); nw = d.textlength(nm, font=nf) / S + 44
        sy = cy + r - 18
        d.rectangle(P(cx - nw / 2 + 8, sy + 8, cx + nw / 2 + 8, sy + 58), fill=ink)
        d.rectangle(P(cx - nw / 2, sy, cx + nw / 2, sy + 50), fill=p.get("namec", cols[0]), outline=ink, width=4 * S)
        d.text(P(cx, sy + 25), nm, font=nf, fill=_on(p.get("namec", cols[0])), anchor="mm")
    # price disc
    px, py, pr = p.get("px", gx1 - tw * .78), p.get("py", gy0 + th * 1.0), p.get("pr", 138)
    pc = p.get("pricec", acc)
    d.ellipse(P(px - pr + 10, py - pr + 12, px + pr + 10, py + pr + 12), fill=ink)
    d.ellipse(P(px - pr, py - pr, px + pr, py + pr), fill=pc, outline=ink, width=5 * S)
    tc = _on(pc)
    d.text(P(px, py - pr * .44), p.get("plabel", "ONLY"), font=f("Poppins-Bold.ttf", 24), fill=tc, anchor="mm")
    pt = tk(p["price"]); d.text(P(px, py), pt, font=fit(d, pt, "Poppins-Bold.ttf", 54, pr * 1.6), fill=tc, anchor="mm")
    if p.get("regular") and p["regular"] > p["price"]:
        rt = "Regular " + tk(p["regular"]); rfo = fit(d, rt, "Poppins-Medium.ttf", 20, pr * 1.3); rw = d.textlength(rt, font=rfo) / S
        strike(d, px - rw / 2, py + pr * .38, rt, rfo, tc)
    _card(d, p, bg, ink, acc, CY)
    return rf.finish(img, p["out"])


# ---------------- Template AZ: postage stamp poster ----------------
def _stamp(prod, w, h, paper, panel, ray, ink, acc, price, name, p):
    pad = 40; perf = 15; step = 42
    L = Image.new("RGBA", P(w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, y0, x1, y1 = pad, pad, pad + w, pad + h
    # solid offset shadow, then paper
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for (D, col) in ((sd, p.get("_shadow", ink)), (d, paper)):
        off = 14 if D is sd else 0
        D.rectangle(P(x0 + off, y0 + off, x1 + off, y1 + off), fill=col)
    # perforation: punch circles along edges (on both layers)
    for (lay, off) in ((sh, 14), (L, 0)):
        dd = ImageDraw.Draw(lay)
        nx = int(w // step); ny = int(h // step)
        for k in range(nx + 1):
            x = x0 + off + (w - nx * step) / 2 + k * step
            for y in (y0 + off, y1 + off): dd.ellipse(P(x - perf, y - perf, x + perf, y + perf), fill=(0, 0, 0, 0))
        for k in range(ny + 1):
            y = y0 + off + (h - ny * step) / 2 + k * step
            for x in (x0 + off, x1 + off): dd.ellipse(P(x - perf, y - perf, x + perf, y + perf), fill=(0, 0, 0, 0))
    sh.alpha_composite(L); L = sh; d = ImageDraw.Draw(L)
    m = 40; ix0, iy0, ix1, iy1 = x0 + m, y0 + m, x1 - m, y1 - m - 70
    d.rectangle(P(ix0, iy0, ix1, iy1), fill=panel)
    # flat sunburst inside the panel
    R = Image.new("RGBA", P(ix1 - ix0, iy1 - iy0), (0, 0, 0, 0)); rd = ImageDraw.Draw(R)
    rcx, rcy = (ix1 - ix0) / 2, (iy1 - iy0) * .56
    for i in range(18):
        t0 = math.radians(i * 20); t1 = math.radians(i * 20 + 10)
        rd.polygon(P(rcx, rcy, rcx + 900 * math.cos(t0), rcy + 900 * math.sin(t0), rcx + 900 * math.cos(t1), rcy + 900 * math.sin(t1)), fill=ray + (255,))
    L.alpha_composite(R, (int(ix0 * S), int(iy0 * S))); d = ImageDraw.Draw(L)
    cr = min(ix1 - ix0, iy1 - iy0) * .36
    d.ellipse(P(ix0 + rcx - cr, iy0 + rcy - cr, ix0 + rcx + cr, iy0 + rcy + cr), fill=p.get("sun", mix(panel, WHITE, .55)))
    d.rectangle(P(ix0, iy0, ix1, iy1), outline=ink, width=4 * S)
    _put(L, prod, ix0 + rcx + p.get("dx", 0), iy0 + rcy + p.get("dy", 0), p.get("maxw", (ix1 - ix0) * .8), p.get("maxh", (iy1 - iy0) * .72), p.get("pang", 0))
    d = ImageDraw.Draw(L)
    # stamp value top left
    vt = p.get("stamp", tk(price)); vf = f("Poppins-Bold.ttf", 34 if "stamp" in p else 44); vw = d.textlength(vt, font=vf) / S + 30
    d.rectangle(P(ix0, iy0, ix0 + vw, iy0 + 64), fill=paper)
    d.line(P(ix0 + vw, iy0, ix0 + vw, iy0 + 64), fill=ink, width=4 * S); d.line(P(ix0, iy0 + 64, ix0 + vw, iy0 + 64), fill=ink, width=4 * S)
    d.text(P(ix0 + 15, iy0 + 33), vt, font=vf, fill=acc if _lum(acc) < 170 else ink, anchor="lm")
    # name strip at the bottom of the stamp
    nf = fit(d, name, "Poppins-Bold.ttf", 30, w - 2 * m)
    d.text(P(pad + w / 2, iy1 + 38), name, font=nf, fill=ink, anchor="mm")
    return L


def _postmark(d, cx, cy, r, ink, price, regular, label, wave_to):
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), outline=ink, width=6 * S)
    d.ellipse(P(cx - r + 16, cy - r + 16, cx + r - 16, cy + r - 16), outline=ink, width=3 * S)
    # wavy cancel lines running left over the stamp corner
    for k in (-1, 0, 1):
        yy = cy + k * 34; pts = []
        x = cx - r - 8
        while x > wave_to:
            pts.append(P(x, yy + 10 * math.sin((x - cx) / 22)))
            x -= 6
        if len(pts) > 1: d.line(pts, fill=ink, width=5 * S, joint="curve")
    d.text(P(cx, cy - r * .46), label, font=f("Poppins-Bold.ttf", 24), fill=ink, anchor="mm")
    pt = tk(price); d.text(P(cx, cy + 2), pt, font=fit(d, pt, "Poppins-Bold.ttf", 52, r * 1.55), fill=ink, anchor="mm")
    if regular and regular > price:
        rt = "Regular " + tk(regular); rfo = fit(d, rt, "Poppins-Medium.ttf", 20, r * 1.3); rw = d.textlength(rt, font=rfo) / S
        strike(d, cx - rw / 2, cy + r * .42, rt, rfo, ink)


def _sticker(img, cx, cy, text, fill, ink, ang, w=230):
    pad = 20; d0 = ImageDraw.Draw(img)
    lines = wrap(d0, text, "Poppins-Bold.ttf", 25, w - 36, 2)
    ft, ls = lines; lh = ft.size / S * 1.12; h = 34 + lh * len(ls)
    L = Image.new("RGBA", P(w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle(P(pad + 8, pad + 10, pad + w + 8, pad + h + 10), radius=26 * S, fill=ink)
    d.rounded_rectangle(P(pad, pad, pad + w, pad + h), radius=26 * S, fill=fill, outline=ink, width=4 * S)
    for i, l in enumerate(ls):
        d.text(P(pad + w / 2, pad + 17 + lh * (i + .5)), l, font=ft, fill=_on(fill), anchor="mm")
    _paste_c(img, L.rotate(ang, expand=True, resample=Image.BICUBIC), cx, cy)


def template_az(p):
    bg = p.get("bg", (190, 226, 214)); ink = p.get("ink", (24, 30, 40)); acc = p.get("acc", (226, 76, 70))
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    # flat diagonal hatch on the background
    hc = mix(bg, WHITE, .2) if _lum(bg) < 200 else mix(bg, ink, .05)
    for x in range(-H0, W0, 64): d.line(P(x, H0, x + H0, 0), fill=hc, width=14 * S)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, ink, WHITE, size=20)
    top = _headline(d, p, bg, ink, y=108) + 30
    p["_shadow"] = mix(bg, ink, .4)
    sw, shh = p.get("sw", 600), CY - 40 - top - 30
    L = _stamp(p["img"], sw, shh, p.get("paper", WHITE), p.get("panel", acc), p.get("ray", mix(p.get("panel", acc), WHITE, .2)),
               ink, acc, p["price"], p.get("name_box", ""), p)
    lay = L.rotate(p.get("ang", 2.5), expand=True, resample=Image.BICUBIC)
    scx, scy = 56 + sw / 2, top + 15 + shh / 2
    _paste_c(img, lay, scx, scy); d = ImageDraw.Draw(img)
    mx, my, mr = p.get("mx", W0 - 186), p.get("my", top + 140), p.get("mr", 140)
    _postmark(d, mx, my, mr, p.get("markc", ink), p["price"], p.get("regular"), p.get("plabel", "ONLY"), scx + sw * .18)
    st = p.get("stickers", p.get("feats", [])[:2]); sc = p.get("stickc", [(255, 214, 90), WHITE])
    for i, t in enumerate(st):
        _sticker(img, W0 - 186 + (12 if i else -6), my + mr + 120 + i * 175, t, sc[i % len(sc)], ink, (-5, 4)[i % 2])
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, acc, CY)
    return rf.finish(img, p["out"])


TEMPLATES25 = {"AY": template_ay, "AZ": template_az}
