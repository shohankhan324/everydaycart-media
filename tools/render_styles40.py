"""Style set 40 (added 15 Dec 2026):
CC vending machine poster (flat vending machine with a marquee sign, a glass window with flat glare stripes, the product
standing on a spiral coil shelf with a slot label, a side panel with a dark price display, a keypad and one spec tile,
a pickup flap at the bottom; collection mode fills the window with up to three slots, each with its own price label),
CD paper cut winter night (dusk sky with flat stars, layered paper cut hills with solid offset shadows and pine trees,
the product on a flat round pedestal, the price inside a big full moon with halo rings, one spec on a flat cloud).
Flat only (no gradients, no blur, no 3D), Poppins + Hind Siliguri, small logo chip in a corner."""
import math, random
from PIL import Image, ImageDraw, ImageChops
import render_flat as rf
from render_flat import P, f, fit, tk, S, W, H, W0, H0
from render_styles4 import logo_chip, mix, strike
from render_styles19 import _on
from render_styles20 import _tagpill
from render_styles23 import _card
from render_styles31 import _headline
from render_styles37 import _put_c, _price_text, _lum
from render_styles38 import _shadow_rr, _spec_tile

WHITE = (255, 255, 255)


# ---------------- Template CC: vending machine poster ----------------
def _coil(d, x0, x1, y, col, ink):
    """Flat spring coil seen from the front: a back strand and a front strand as two sine lines on a shelf bar."""
    per = 30.0; amp = 10; yc = y - 10
    back = [v for x in range(int(x0), int(x1) + 1, 2) for v in (x, yc - amp * math.sin((x - x0) / per * 2 * math.pi + math.pi))]
    front = [v for x in range(int(x0), int(x1) + 1, 2) for v in (x, yc - amp * math.sin((x - x0) / per * 2 * math.pi))]
    d.line(P(*back), fill=mix(col, ink, .35), width=int(3 * S), joint="curve")
    d.line(P(*front), fill=col, width=int(5 * S), joint="curve")
    d.rectangle(P(x0 - 6, y + 4, x1 + 6, y + 16), fill=ink)


def _display(d, x0, y0, x1, y1, ink, lcd, p):
    _shadow_rr(d, (x0, y0, x1, y1), 18, ink, ink, 4, (0, 0))
    d.rounded_rectangle(P(x0 + 12, y0 + 12, x1 - 12, y1 - 12), radius=12 * S, fill=mix(ink, lcd, .12))
    cx = (x0 + x1) / 2; h = y1 - y0
    lab = p.get("disp_label", "PRICE")
    d.text(P(cx, y0 + h * .24), lab, font=f("Poppins-Bold.ttf", 19), fill=lcd, anchor="mm")
    pt = p.get("disp_text") or tk(p["price"])
    d.text(P(cx, y0 + h * .52), pt, font=fit(d, pt, "Poppins-Bold.ttf", 44, x1 - x0 - 46), fill=lcd, anchor="mm")
    sub = p.get("disp_sub")
    reg = p.get("regular")
    if sub:
        d.text(P(cx, y0 + h * .79), sub, font=fit(d, sub, "Poppins-Medium.ttf", 18, x1 - x0 - 46), fill=mix(lcd, ink, .3), anchor="mm")
    elif reg and reg > p["price"]:
        rt = "Regular " + tk(reg); rfo = f("Poppins-Medium.ttf", 18); rw = d.textlength(rt, font=rfo) / S
        strike(d, cx - rw / 2, y0 + h * .73, rt, rfo, mix(lcd, ink, .3))


def template_cc(p):
    bg = p.get("bg", (255, 236, 200)); ink = p.get("ink", (26, 28, 44)); acc = p.get("acc", (255, 196, 60))
    body = p.get("body", (226, 64, 70)); lcd = p.get("lcd", (150, 255, 170)); CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    # faint plus pattern
    pc = mix(bg, ink, .07)
    for j, y in enumerate(range(270, CY + 60, 56)):
        for x in range(28 + (j % 2) * 28, W0, 56):
            d.rectangle(P(x - 7, y - 2, x + 7, y + 2), fill=pc); d.rectangle(P(x - 2, y - 7, x + 2, y + 7), fill=pc)
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", ink), _on(p.get("tagc", ink)), size=20)
    top = _headline(d, p, 48, 104, p.get("h1c", ink), p.get("h2c", body), W0 - 100, size=p.get("hs", 54))
    # machine body
    mx0, mx1 = 44, W0 - 50; my0 = top + p.get("mdy", 26); my1 = CY - 26
    _shadow_rr(d, (mx0, my0, mx1, my1), 34, body, ink, 5, (12, 14))
    # marquee sign
    sy0, sy1 = my0 + 22, my0 + 78
    sc = p.get("signc", acc)
    d.rounded_rectangle(P(mx0 + 26, sy0, mx1 - 26, sy1), radius=16 * S, fill=sc, outline=ink, width=int(4 * S))
    st = p.get("sign", "EVERYDAY PICKS")
    d.text(P((mx0 + mx1) / 2, (sy0 + sy1) / 2), st, font=fit(d, st, "Poppins-Bold.ttf", 30, mx1 - mx0 - 120), fill=_on(sc), anchor="mm")
    for xx in (mx0 + 50, mx1 - 50):
        d.ellipse(P(xx - 9, (sy0 + sy1) / 2 - 9, xx + 9, (sy0 + sy1) / 2 + 9), fill=WHITE, outline=ink, width=int(3 * S))
    # window
    PW = p.get("panel_w", 250)
    wx0, wx1 = mx0 + 26, mx1 - PW - 44; wy0 = sy1 + 22; wy1 = my1 - 112
    glass = p.get("glass", mix(body, WHITE, .80))
    d.rounded_rectangle(P(wx0, wy0, wx1, wy1), radius=18 * S, fill=glass, outline=ink, width=int(5 * S))
    gl = mix(glass, WHITE, .55)
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    for gx, gw in ((wx0 + 150, 46), (wx0 + 220, 18)):
        gd.polygon(P(gx, wy0, gx + gw, wy0, gx + gw - 140, wy1, gx - 140, wy1), fill=gl + (255,))
    M = Image.new("L", (W, H), 0)
    ImageDraw.Draw(M).rounded_rectangle(P(wx0 + 5, wy0 + 5, wx1 - 5, wy1 - 5), radius=14 * S, fill=255)
    G.putalpha(ImageChops.multiply(G.getchannel("A"), M))
    img.alpha_composite(G)
    d = ImageDraw.Draw(img)
    items = p.get("items")
    coilc = p.get("coilc", mix(ink, WHITE, .45))
    if items:
        n = len(items); cw = (wx1 - wx0) / n
        shelf = wy1 - 96
        for i, it in enumerate(items):
            c0 = wx0 + i * cw; cx = c0 + cw / 2
            if i: d.line(P(c0, wy0 + 4, c0, wy1 - 4), fill=mix(glass, ink, .25), width=int(4 * S))
            _coil(d, c0 + 22, c0 + cw - 22, shelf, coilc, ink)
            mh = min(it.get("mh", 999), shelf - wy0 - 44); mw = min(it.get("mw", 999), cw - 28)
            pr = it["img"]; pr = pr.crop(pr.getbbox()); sc_ = min(mw / pr.width, mh / pr.height)
            _put_c(img, pr, cx, shelf - 20 - pr.height * sc_ / 2 + it.get("pdy", 0), mw, mh)
            d = ImageDraw.Draw(img)
            # slot label with name + price pill
            lt = it["name"]; ly = shelf + 26
            d.rounded_rectangle(P(c0 + 14, ly, c0 + cw - 14, ly + 36), radius=8 * S, fill=WHITE, outline=ink, width=int(3 * S))
            d.text(P(cx, ly + 18), lt, font=fit(d, lt, "Poppins-Bold.ttf", 19, cw - 46), fill=ink, anchor="mm")
            pt = it.get("pre", "") + tk(it["price"]); pf = f("Poppins-Bold.ttf", 25); pw = d.textlength(pt, font=pf) / S
            py = ly + 46; pcol = it.get("pillc", acc)
            d.rounded_rectangle(P(cx - pw / 2 - 16, py, cx + pw / 2 + 16, py + 40), radius=20 * S, fill=pcol, outline=ink, width=int(3 * S))
            d.text(P(cx, py + 20), pt, font=pf, fill=_on(pcol), anchor="mm")
            if it.get("regular") and it["regular"] > it["price"]:
                rt = "Regular " + tk(it["regular"]); rfo = f("Poppins-Medium.ttf", 16); rw = d.textlength(rt, font=rfo) / S
                strike(d, cx - rw / 2, py + 44, rt, rfo, mix(ink, WHITE, .3))
    else:
        shelf = wy1 - 70
        _coil(d, wx0 + 40, wx1 - 40, shelf, coilc, ink)
        cx = (wx0 + wx1) / 2
        r = min(wx1 - wx0, shelf - wy0) * .40
        cyd = (wy0 + shelf) / 2
        d.ellipse(P(cx - r, cyd - r, cx + r, cyd + r), fill=mix(glass, p.get("disc", acc), .35))
        mw = min(p.get("maxw", 999), wx1 - wx0 - 80); mh = min(p.get("maxh", 999), shelf - wy0 - 46)
        pr = p["img"]; pr = pr.crop(pr.getbbox()); sc_ = min(mw / pr.width, mh / pr.height)
        _put_c(img, pr, cx + p.get("pdx", 0), shelf - 20 - pr.height * sc_ / 2 + p.get("pdy", 0), mw, mh)
        d = ImageDraw.Draw(img)
        lt = p.get("slot", "A1"); lf = f("Poppins-Bold.ttf", 22); lw = d.textlength(lt, font=lf) / S
        d.rounded_rectangle(P(cx - lw / 2 - 18, shelf + 24, cx + lw / 2 + 18, shelf + 58), radius=8 * S, fill=WHITE, outline=ink, width=int(3 * S))
        d.text(P(cx, shelf + 41), lt, font=lf, fill=ink, anchor="mm")
    # side panel
    px0, px1 = mx1 - PW - 22, mx1 - 26
    d.rounded_rectangle(P(px0, wy0, px1, wy1), radius=18 * S, fill=mix(body, ink, .18), outline=ink, width=int(4 * S))
    _display(d, px0 + 14, wy0 + 16, px1 - 14, wy0 + 196, ink, lcd, p)
    # keypad 3 x 3
    kx0, ky0 = px0 + 30, wy0 + 222; ks = (px1 - px0 - 60 - 2 * 14) / 3
    for j in range(3):
        for i in range(3):
            x = kx0 + i * (ks + 14); y = ky0 + j * (ks * .62 + 12)
            d.rounded_rectangle(P(x, y + 4, x + ks, y + ks * .62 + 4), radius=10 * S, fill=ink)
            d.rounded_rectangle(P(x, y, x + ks, y + ks * .62), radius=10 * S, fill=WHITE, outline=ink, width=int(3 * S))
            d.text(P(x + ks / 2, y + ks * .31), str(j * 3 + i + 1), font=f("Poppins-Bold.ttf", 20), fill=ink, anchor="mm")
    kend = ky0 + 3 * (ks * .62 + 12)
    if p.get("chip"):
        ch = p.get("qh", 132)
        cyc = (kend + wy1) / 2 + 4
        ch = min(ch, wy1 - kend - 30)
        _spec_tile(d, (px0 + px1) / 2 - 4, cyc, px1 - px0 - 46, ch, p.get("chipc", acc), ink, p["chip"])
    # pickup flap
    fy0, fy1 = my1 - 90, my1 - 26
    d.rounded_rectangle(P(wx0, fy0, wx1, fy1), radius=14 * S, fill=ink)
    d.rounded_rectangle(P(wx0 + 12, fy0 + 10, wx1 - 12, fy1 - 10), radius=10 * S, fill=mix(ink, WHITE, .2))
    d.text(P((wx0 + wx1) / 2, (fy0 + fy1) / 2), "PUSH", font=f("Poppins-Bold.ttf", 22), fill=mix(ink, WHITE, .65), anchor="mm")
    # coin slot
    d.rounded_rectangle(P(px0, fy0, px1, fy1), radius=14 * S, fill=mix(body, ink, .18), outline=ink, width=int(4 * S))
    ccx = (px0 + px1) / 2
    d.rounded_rectangle(P(ccx - 8, fy0 + 14, ccx + 8, fy1 - 14), radius=6 * S, fill=ink)
    d = ImageDraw.Draw(img)
    _card(d, p, bg, ink, p.get("cardacc", body), CY)
    return rf.finish(img, p["out"])


# ---------------- Template CD: paper cut winter night ----------------
def _sparkle(d, x, y, r, col):
    d.polygon(P(x, y - r, x + r * .26, y - r * .26, x + r, y, x + r * .26, y + r * .26, x, y + r,
                x - r * .26, y + r * .26, x - r, y, x - r * .26, y - r * .26), fill=col)


def _pine(d, x, base, h, col):
    w = h * .5
    for k in range(3):
        t = base - k * h * .26
        d.polygon(P(x - w * (1 - k * .22), t, x + w * (1 - k * .22), t, x, t - h * .48), fill=col)
    d.rectangle(P(x - h * .05, base, x + h * .05, base + h * .1), fill=col)


def _hill(d, y, amp, per, ph, col, shadow, off=12):
    pts = [(x, y + amp * math.sin(x / per + ph) + amp * .4 * math.sin(x / (per * .43) + ph * 2)) for x in range(-20, W0 + 30, 10)]
    for c, o in ((shadow, off), (col, 0)):
        poly = [v for (x, yy) in pts for v in (x, yy + o)] + [W0 + 30, H0 + 20, -20, H0 + 20]
        d.polygon(P(*poly), fill=c)
    return pts


def _cloud(d, cx, cy, w, h, col, ink, lines):
    r = h * .42
    blobs = [(cx - w * .3, cy + h * .08, r * .9), (cx - w * .05, cy - h * .12, r * 1.15), (cx + w * .25, cy + h * .02, r)]
    for (x, y, rr) in blobs:
        d.ellipse(P(x - rr + 8, y - rr + 10, x + rr + 8, y + rr + 10), fill=ink)
    d.rounded_rectangle(P(cx - w / 2 + 8, cy + 10, cx + w / 2 + 8, cy + h / 2 + 10), radius=h * .25 * S, fill=ink)
    for (x, y, rr) in blobs:
        d.ellipse(P(x - rr, y - rr, x + rr, y + rr), fill=col)
    d.rounded_rectangle(P(cx - w / 2, cy, cx + w / 2, cy + h / 2), radius=h * .25 * S, fill=col)
    tc = _on(col)
    d.text(P(cx, cy - h * .02), lines[0], font=fit(d, lines[0], "Poppins-Bold.ttf", h * .34, w - 60), fill=tc, anchor="mm")
    d.text(P(cx, cy + h * .3), lines[1], font=fit(d, lines[1], "Poppins-Bold.ttf", h * .17, w - 60), fill=tc, anchor="mm")


def template_cd(p):
    sky = p.get("sky", (36, 40, 92)); ink = p.get("ink", (18, 18, 40)); acc = p.get("acc", (255, 214, 120))
    hills = p.get("hills", [(70, 70, 140), (96, 90, 170), (130, 110, 190), (176, 150, 214)])
    CY = p.get("card_y", 1010)
    img = Image.new("RGBA", (W, H), sky + (255,)); d = ImageDraw.Draw(img)
    rnd = random.Random(p.get("seed", 7))
    for _ in range(p.get("nstars", 40)):
        x, y = rnd.uniform(20, W0 - 20), rnd.uniform(250, 640)
        if rnd.random() < .3: _sparkle(d, x, y, rnd.choice((8, 10, 12)), mix(sky, WHITE, .75))
        else:
            r = rnd.choice((2, 3, 3, 4)); d.ellipse(P(x - r, y - r, x + r, y + r), fill=mix(sky, WHITE, .5))
    logo_chip(img, 40, 26, 104, fill=WHITE); d = ImageDraw.Draw(img)
    _tagpill(d, p["tag"], W0 - 40, 34, p.get("tagc", acc), _on(p.get("tagc", acc)), size=20)
    _headline(d, p, 48, 104, p.get("h1c", WHITE), p.get("h2c", acc), W0 - 100, size=p.get("hs", 56))
    # moon with price
    mx, my, mr = p.get("mx", 828), p.get("my", 420), p.get("mr", 150)
    for k, t in ((1.42, .10), (1.22, .2)):
        d.ellipse(P(mx - mr * k, my - mr * k, mx + mr * k, my + mr * k), fill=mix(sky, acc, t))
    moon = p.get("moon", (255, 240, 200))
    d.ellipse(P(mx - mr, my - mr, mx + mr, my + mr), fill=moon)
    ri = mr * .9
    d.ellipse(P(mx - ri, my - ri, mx + ri, my + ri), outline=mix(moon, acc, .55), width=int(3 * S))
    _price_text(d, mx, my + 6, mr * .86, p["price"], p.get("regular"), ink, p.get("pricelab", mix(ink, sky, .3)))
    # paper hills, back to front
    ys = p.get("hill_y", [600, 700, 800, 900])
    shadows = [mix(h, ink, .45) for h in hills]
    trees = p.get("treec", None)
    for i, (y, col) in enumerate(zip(ys, hills)):
        pts = _hill(d, y, 22 - i * 3, 120 + i * 30, i * 1.7 + p.get("ph", 0), col, shadows[i])
        if i < 2:
            tc = trees[i] if trees else mix(col, ink, .35)
            for (tx, th) in p.get("trees", [(90, 90), (150, 120), (560, 80), (980, 110), (1030, 80)])[i::2]:
                yy = min(yy for (x, yy) in pts if abs(x - tx) < 12)
                _pine(d, tx, yy + 14, th, tc)
    d = ImageDraw.Draw(img)
    # pedestal + product
    cx = p.get("cx", 360); base = p.get("base", CY - 60); pw = p.get("pw", 400); ph_ = 60
    pc = p.get("pedestal", (255, 255, 255))
    d.rectangle(P(cx - pw / 2, base - ph_, cx + pw / 2, base), fill=mix(pc, ink, .18))
    d.ellipse(P(cx - pw / 2, base - 26, cx + pw / 2, base + 26), fill=mix(pc, ink, .18))
    d.ellipse(P(cx - pw / 2, base - ph_ - 26, cx + pw / 2, base - ph_ + 26), fill=pc, outline=mix(pc, ink, .3), width=int(3 * S))
    mw = p.get("maxw", 460); mh = p.get("maxh", 520)
    pr = p["img"]; pr = pr.crop(pr.getbbox()); sc_ = min(mw / pr.width, mh / pr.height)
    _put_c(img, pr, cx + p.get("pdx", 0), base - ph_ - 6 - pr.height * sc_ / 2 + p.get("pdy", 0), mw, mh)
    d = ImageDraw.Draw(img)
    if p.get("chip"):
        _cloud(d, p.get("qx", 840), p.get("qy", my + mr + 150), p.get("qw", 280), p.get("qh", 140), p.get("chipc", WHITE), ink, p["chip"])
    _card(d, p, hills[-1], ink, p.get("cardacc", sky), CY)
    return rf.finish(img, p["out"])


TEMPLATES40 = {"CC": template_cc, "CD": template_cd}
