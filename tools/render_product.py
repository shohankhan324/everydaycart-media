"""Product first templates (added 17 Dec 2026 after owner feedback: "focus on product mainly so people can easily
understand"). The product is the hero: big, centred, on a plain soft background. Clear product name on top, one short
benefit line, a big price badge, three short feature chips, a Bangla line and a clear order bar. No scenes, props or
gimmicks that compete with the product.

PF: single product.   PG: collection (2 or 3 products side by side, each with name and price).
Vary colours (bg / acc) every day instead of inventing new decorations.
Flat only, Poppins + Hind Siliguri, small logo chip in a corner."""
from PIL import Image, ImageDraw
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles16 import _bnq
from render_styles37 import _put_c

WHITE = (255, 255, 255)


def _top(img, p, ink, acc):
    d = ImageDraw.Draw(img)
    logo_chip(img, 36, 26, 112, fill=WHITE); d = ImageDraw.Draw(img)
    # category pill
    t = p["tag"]; tf = f("Poppins-Bold.ttf", 20); tw = d.textlength(t, font=tf) / S
    d.rounded_rectangle(P(W0 - 40 - tw - 40, 34, W0 - 40, 80), radius=23 * S, fill=acc)
    d.text(P(W0 - 60 - tw, 57), t, font=tf, fill=_on(acc), anchor="lm")
    # product name + one benefit line, centred
    name = p["name"] if "name" in p else p["title"]
    d.text(P(W0 / 2, 148), name, font=fit(d, name, "Poppins-Bold.ttf", p.get("ns", 58), W0 - 100), fill=ink, anchor="mm")
    sub = p["sub"]
    d.text(P(W0 / 2, 212), sub, font=fit(d, sub, "Poppins-Bold.ttf", 32, W0 - 120), fill=p.get("subc", acc), anchor="mm")
    return d


def _chips(d, feats, y, ink, acc, card):
    n = len(feats); gap = 16; x0 = 40; cw = (W0 - 2 * x0 - gap * (n - 1)) / n
    for i, t in enumerate(feats):
        cx0 = x0 + i * (cw + gap)
        d.rounded_rectangle(P(cx0, y, cx0 + cw, y + 92), radius=22 * S, fill=card)
        d.ellipse(P(cx0 + 18, y + 30, cx0 + 50, y + 62), fill=acc)
        d.line(P(cx0 + 26, y + 46, cx0 + 33, y + 54, cx0 + 44, y + 38), fill=_on(acc), width=int(4 * S), joint="curve")
        tf = fit(d, t, "Poppins-Bold.ttf", 25, cw - 76)
        d.text(P(cx0 + 62, y + 46), t, font=tf, fill=ink, anchor="lm")


def _bottom(d, p, ink, acc, bnc):
    _bnq(d, W0 / 2, 1172, p["bn"], 36, W0 - 100, bnc, anchor="mm")
    y0, y1 = 1222, 1310
    d.rounded_rectangle(P(40, y0, W0 - 40, y1), radius=44 * S, fill=ink)
    t = "Order: everydaycart.online  |  Inbox us"
    d.text(P(W0 / 2, (y0 + y1) / 2), t, font=fit(d, t, "Poppins-Bold.ttf", 32, W0 - 140), fill=WHITE, anchor="mm")


def template_pf(p):
    bg = p.get("bg", (240, 244, 248)); ink = p.get("ink", (24, 28, 40)); acc = p.get("acc", (230, 70, 60))
    img = Image.new("RGBA", (W, H), bg + (255,)); d = _top(img, p, ink, acc)
    # product stage: one large soft circle, product as big as possible
    cx, cy = W0 / 2 + p.get("sx", 0), 610
    r = 360
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=p.get("disc", mix(bg, WHITE, .65)))
    _put_c(img, p["img"].crop(p["img"].getbbox()), cx + p.get("pdx", 0), cy + p.get("pdy", 0), p.get("maxw", 640), p.get("maxh", 640))
    d = ImageDraw.Draw(img)
    # price badge, bottom right of the stage
    bx, by, br = p.get("bx", W0 - 190), p.get("by", 870), 145
    d.ellipse(P(bx - br, by - br, bx + br, by + br), fill=WHITE)
    d.ellipse(P(bx - br + 10, by - br + 10, bx + br - 10, by + br - 10), fill=acc)
    tc = _on(acc); reg = p.get("regular") and p["regular"] > p["price"]
    pt = tk(p["price"])
    d.text(P(bx, by - (62 if reg else 46)), p.get("plabel", "PRICE"), font=f("Poppins-Bold.ttf", 22), fill=mix(tc, acc, .25), anchor="mm")
    d.text(P(bx, by - (2 if reg else 8)), pt, font=fit(d, pt, "Poppins-Bold.ttf", 60, br * 1.65), fill=tc, anchor="mm")
    if reg:
        rt = tk(p["regular"]); rfo = f("Poppins-Medium.ttf", 26); rw = d.textlength(rt, font=rfo) / S
        strike(d, bx - rw / 2, by + 44, rt, rfo, mix(tc, acc, .3))
    _chips(d, p["feats"][:3], 1040, ink, acc, p.get("card", WHITE))
    _bottom(d, p, ink, acc, p.get("bnc", acc))
    return rf.finish(img, p["out"])


def template_pg(p):
    bg = p.get("bg", (240, 244, 248)); ink = p.get("ink", (24, 28, 40)); acc = p.get("acc", (230, 70, 60))
    img = Image.new("RGBA", (W, H), bg + (255,)); d = _top(img, p, ink, acc)
    items = p["items"]; n = len(items); gap = 18; x0 = 40
    cw = (W0 - 2 * x0 - gap * (n - 1)) / n; y0, y1 = 262, 1120
    for i, it in enumerate(items):
        cx0 = x0 + i * (cw + gap); cx = cx0 + cw / 2
        d.rounded_rectangle(P(cx0, y0, cx0 + cw, y1), radius=30 * S, fill=p.get("card", WHITE))
        # product area
        _put_c(img, it["img"].crop(it["img"].getbbox()), cx + it.get("pdx", 0), y0 + 300 + it.get("pdy", 0), it.get("mw", cw - 40), it.get("mh", 520))
        d = ImageDraw.Draw(img)
        ny = y0 + 600
        d.text(P(cx, ny), it["name"], font=fit(d, it["name"], "Poppins-Bold.ttf", 30, cw - 30), fill=ink, anchor="mm")
        if it.get("sub"):
            d.text(P(cx, ny + 42), it["sub"], font=fit(d, it["sub"], "Poppins-Medium.ttf", 23, cw - 30), fill=mix(ink, WHITE, .4), anchor="mm")
        pt = tk(it["price"]); pf = f("Poppins-Bold.ttf", 40); pw = d.textlength(pt, font=pf) / S
        py = ny + 84; pc = it.get("pillc", acc)
        d.rounded_rectangle(P(cx - pw / 2 - 24, py, cx + pw / 2 + 24, py + 68), radius=34 * S, fill=pc)
        d.text(P(cx, py + 34), pt, font=pf, fill=_on(pc), anchor="mm")
        if it.get("regular") and it["regular"] > it["price"]:
            rt = tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 23); rw = d.textlength(rt, font=rfo) / S
            strike(d, cx - rw / 2, py + 82, rt, rfo, mix(ink, WHITE, .45))
    _bottom(d, p, ink, acc, p.get("bnc", acc))
    return rf.finish(img, p["out"])


TEMPLATES_PF = {"PF": template_pf, "PG": template_pg}
