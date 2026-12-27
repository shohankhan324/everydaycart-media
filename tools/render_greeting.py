"""Everyday Cart flat occasion greeting cards and offer drafts (no 3D, logo small in a corner)."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
import render_flat as rf
from render_flat import P, f, fit, S, W, H, W0, H0, SAGE, SAGE_L, ROSE, INK, MUTE, CREAM, load_logo

GOLD = (226, 170, 84); GOLD_L = (246, 214, 150); ROSE_D = (138, 88, 88); ROSE_L = (240, 222, 219)


def centered(d, y, text, name, size, maxw, fill):
    ft = fit(d, text, name, size, maxw); tw = d.textlength(text, font=ft) / S
    d.text(P(540 - tw / 2, y), text, font=ft, fill=fill); return ft


def glow(img, cx, cy, r, color, alpha):
    L = Image.new("RGBA", img.size, color + (0,))
    ImageDraw.Draw(L).ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=color + (alpha,))
    return Image.alpha_composite(img, L.filter(ImageFilter.GaussianBlur(r * 0.45 * S)))


def diya(img, cx, cy, sc=1.0, body=ROSE, rim=ROSE_D):
    """Flat diya: bowl, rim band, dotted pattern, teardrop flame."""
    img = glow(img, cx + 170 * sc * 1.14, cy - 70 * sc, 80 * sc, GOLD_L, 170)
    d = ImageDraw.Draw(img)
    w, h = 170 * sc, 70 * sc
    # bowl (half ellipse) + spout
    d.pieslice(P(cx - w, cy - h, cx + w, cy + h), 0, 180, fill=body)
    d.polygon([P(cx + w * 0.78, cy), P(cx + w * 1.18, cy - 22 * sc), P(cx + w * 0.92, cy + 26 * sc)], fill=body)
    d.rounded_rectangle(P(cx - w - 6 * sc, cy - 10 * sc, cx + w + 6 * sc, cy + 10 * sc), radius=10 * sc * S, fill=rim)
    for i in range(-3, 4):
        x = cx + i * 38 * sc
        d.ellipse(P(x - 7 * sc, cy + 30 * sc - 7 * sc, x + 7 * sc, cy + 30 * sc + 7 * sc), fill=GOLD_L)
    # base
    d.rounded_rectangle(P(cx - 60 * sc, cy + h - 6 * sc, cx + 60 * sc, cy + h + 14 * sc), radius=8 * sc * S, fill=rim)
    # flame: upright teardrop on the spout tip
    fx, fy = cx + w * 1.14, cy - 19 * sc
    d.line([P(fx, fy), P(fx, fy - 18 * sc)], fill=INK, width=int(4 * sc * S))
    def drop(bx, by, r, hgt, fill):
        d.ellipse(P(bx - r, by - r, bx + r, by + r), fill=fill)
        a = math.asin(r / hgt) if hgt > r else 0.9
        d.polygon([P(bx - r * math.cos(a), by - r * math.sin(a)), P(bx, by - hgt), P(bx + r * math.cos(a), by - r * math.sin(a))], fill=fill)
    drop(fx, fy - 50 * sc, 30 * sc, 84 * sc, GOLD)
    drop(fx, fy - 40 * sc, 15 * sc, 46 * sc, (255, 240, 205))
    return img


def sparkle(d, x, y, r, fill):
    d.polygon([P(x, y - r), P(x + r * 0.28, y - r * 0.28), P(x + r, y), P(x + r * 0.28, y + r * 0.28),
               P(x, y + r), P(x - r * 0.28, y + r * 0.28), P(x - r, y), P(x - r * 0.28, y - r * 0.28)], fill=fill)


def dipaboli(out):
    img = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(img)
    # sage top band with hanging string of small lamps
    d.rectangle(P(0, 0, W0, 470), fill=SAGE)
    d.ellipse(P(-200, 330, W0 + 200, 610), fill=SAGE)
    lg = load_logo(190)
    # string lights
    for i in range(9):
        x = 90 + i * 112.5; y = 120 + 34 * math.sin(i / 8 * math.pi)
        d.line(P(x, 0, x, y), fill=(140, 160, 134), width=2 * S)
        img = glow(img, x, y + 6, 26, GOLD_L, 150); d = ImageDraw.Draw(img)
        d.ellipse(P(x - 11, y - 4, x + 11, y + 20), fill=GOLD)
    for (x, y, r) in [(150, 290, 12), (930, 270, 14), (90, 450, 8), (990, 430, 9), (540, 245, 9)]:
        sparkle(d, x, y, r, GOLD_L)
    # title on sage
    centered(d, 330, "Shubho Dipaboli", "Poppins-Bold.ttf", 78, 900, "white")
    centered(d, 438, "Happy Shyama Puja & Diwali", "Poppins-Medium.ttf", 32, 900, (232, 240, 228))
    # central diya on cream
    img = diya(img, 500, 830, 1.25); d = ImageDraw.Draw(img)
    for (x, y, r) in [(220, 700, 16), (870, 640, 12), (180, 900, 9), (900, 880, 10)]:
        sparkle(d, x, y, r, (236, 196, 130))
    # message
    msg = ["May the light of every lamp fill your home", "with peace, joy and togetherness."]
    y = 1000
    for l in msg:
        centered(d, y, l, "Poppins-Regular.ttf", 32, 960, INK); y += 50
    centered(d, y + 22, "With warm wishes from Everyday Cart", "Poppins-Medium.ttf", 27, 900, ROSE)
    # footer: small logo bottom-left, URL bottom-right
    d.rectangle(P(0, 1236, W0, H0), fill=(255, 255, 255))
    d.line(P(0, 1236, W0, 1236), fill=ROSE_L, width=3 * S)
    img.alpha_composite(lg, (44 * S, int((1293 - lg.height / S / 2) * S)))
    uf = f("Poppins-Medium.ttf", 25); u = "everydaycart.online"; uw = d.textlength(u, font=uf) / S
    d.text(P(1036 - uw, 1275), u, font=uf, fill=ROSE_D)
    return rf.finish(img, out)


def r10(x): return int(round(x / 10.0)) * 10


def offer_teaser(out, items, pct, code, dates, big="11.11", big_size=230, big_y=150, sub="SHOPPING FESTIVAL",
                 head=SAGE, tag="MEGA SALE"):
    """Offer announcement card: big flat headline, % off, coupon chip, product strip."""
    img = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(img)
    d.rectangle(P(0, 0, W0, 760), fill=head)
    for (x, y, r) in [(110, 190, 14), (960, 170, 12), (180, 620, 9), (930, 600, 10), (80, 420, 7), (1000, 420, 8)]:
        sparkle(d, x, y, r, GOLD_L)
    lg = load_logo(190)
    d.rounded_rectangle(P(36, 32, 36 + lg.width / S + 24, 32 + lg.height / S + 20), radius=16 * S, fill=(255, 255, 255))
    img.alpha_composite(lg, (48 * S, 42 * S)); d = ImageDraw.Draw(img)
    rf.tag_pill(d, W0 - 48, 48, tag, ROSE, "white")
    if isinstance(big, str): big = [big]
    yy = big_y
    for line in big:
        centered(d, yy, line, "Poppins-Bold.ttf", big_size, 900, "white"); yy += big_size * 1.12
    centered(d, 440, sub, "Poppins-Medium.ttf", 40, 900, SAGE_L)
    # discount ribbon
    t = f"Extra {pct}% OFF"; ft = f("Poppins-Bold.ttf", 64); tw = d.textlength(t, font=ft) / S
    d.rounded_rectangle(P(540 - tw / 2 - 44, 520, 540 + tw / 2 + 44, 618), radius=49 * S, fill=ROSE)
    d.text(P(540 - tw / 2, 526), t, font=ft, fill="white")
    centered(d, 650, dates, "Poppins-Medium.ttf", 30, 900, "white")
    # coupon chip
    ct = "Use code"; cf = f("Poppins-Medium.ttf", 28); kf = f("Poppins-Bold.ttf", 34)
    w1 = d.textlength(ct, font=cf) / S; w2 = d.textlength(code, font=kf) / S; tot = w1 + 18 + w2 + 56
    x0 = 540 - tot / 2
    d.rounded_rectangle(P(x0, 796, x0 + tot, 866), radius=35 * S, fill=(255, 255, 255), outline=ROSE, width=3 * S)
    d.text(P(x0 + 28, 812), ct, font=cf, fill=MUTE); d.text(P(x0 + 28 + w1 + 18, 806), code, font=kf, fill=ROSE)
    # product strip
    n = len(items); cw = 230; g = 18; sx = 540 - (n * cw + (n - 1) * g) / 2
    for i, it in enumerate(items):
        x = sx + i * (cw + g); box = (x, 900, x + cw, 1160)
        img = rf.card_shadow(img, box, 24, alpha=28, blur=12, dy=6); d = ImageDraw.Draw(img)
        d.rounded_rectangle(P(*box), radius=24 * S, fill="white")
        d.ellipse(P(x + cw / 2 - 82, 934, x + cw / 2 + 82, 1098), fill=it.get("accent", (238, 243, 235)))
        img = rf.place(img, it["img"], x + cw / 2, 1016, 180, 150, floor=False); d = ImageDraw.Draw(img)
        nf = fit(d, it["short"], "Poppins-Medium.ttf", 21, cw - 24); nw = d.textlength(it["short"], font=nf) / S
        d.text(P(x + cw / 2 - nw / 2, 1112), it["short"], font=nf, fill=INK)
    d.rectangle(P(0, 1200, W0, H0), fill=SAGE)
    centered(d, 1222, "Order at everydaycart.online", "Poppins-Bold.ttf", 34, 960, "white")
    centered(d, 1280, "Limited stock  •  Inbox us to order", "Poppins-Medium.ttf", 24, 960, SAGE_L)
    return rf.finish(img, out)


def offer_grid(out, items, pct, code, dates, tag="11.11 SALE", title=None, word="Extra "):
    p = dict(out=out, tag=tag, title=title or f"11.11 Deals: {word}{pct}% OFF", sub=f"Code {code}  •  {dates}",
             items=[dict(img=it["img"], name=it["name"], price=r10(it["price"] * (100 - pct) / 100), regular=it["price"],
                         accent=it.get("accent", (238, 243, 235))) for it in items],
             foot=f"Use code {code}  •  Inbox us to order")
    return rf.template_c(p)


def offer_11_11():
    HQ = rf.HQ; FL = rf.FL; im = rf.im
    items = [dict(img=im(HQ + "02.png"), name="Oraimo Watch 5 Lite", short="Watch 5 Lite", price=1650, accent=(232, 238, 229)),
             dict(img=im(HQ + "12.png"), name="Oraimo SpaceBuds Neo+", short="SpaceBuds Neo+", price=1940, accent=(241, 235, 228)),
             dict(img=im(HQ + "01.png"), name="Oraimo SpaceBox Speaker", short="SpaceBox Speaker", price=1841, accent=(230, 236, 242)),
             dict(img=im(FL + "hgt_tumbler.png"), name="Have Good Time Tumbler", short="HGT Tumbler", price=1000, accent=(246, 228, 230))]
    offer_teaser("01_11_11_teaser", items, 11, "EC1111", "10 to 12 November")
    offer_grid("02_11_11_deals", items, 11, "EC1111", "10 to 12 Nov")


def offer_black_friday():
    """Black Friday 2026 (Fri 27 Nov) offer draft: flat 15% off, code ECBF15, 27 to 30 Nov."""
    HQ = rf.HQ; im = rf.im
    items = [dict(img=im(HQ + "09.png"), name="COLMI P81 Calling Smartwatch", short="COLMI P81", price=1350, accent=(232, 238, 229)),
             dict(img=im(HQ + "14.png"), name="Awei KA5 20W Speaker", short="Awei KA5 Speaker", price=2525, accent=(250, 238, 205)),
             dict(img=im(HQ + "15.png"), name="Big Mac Thermos Cup", short="Big Mac Cup", price=1000, accent=(226, 236, 244)),
             dict(img=im(HQ + "06.png"), name="22\" Big Teddy Bear", short="22\" Teddy Bear", price=1150, accent=(246, 228, 230))]
    BF_HEAD = (52, 68, 50)
    offer_teaser("01_black_friday_teaser", items, 15, "ECBF15", "27 to 30 November", big=["BLACK", "FRIDAY"], big_size=120,
                 big_y=135, sub="WEEKEND SALE", head=BF_HEAD, tag="BLACK FRIDAY")
    offer_grid("02_black_friday_deals", items, 15, "ECBF15", "27 to 30 Nov", tag="BLACK FRIDAY",
               title="Black Friday: 15% OFF", word="")


BD_GREEN = (0, 106, 78); BD_RED = (244, 42, 65)


def bd_flag(img, x, y, w, wave=0.0):
    """Flat Bangladesh flag (10:6, red disc offset toward hoist) on a slim pole."""
    d = ImageDraw.Draw(img); h = w * 0.6
    d.rounded_rectangle(P(x - 14, y - 26, x - 2, y + h + 110), radius=6 * S, fill=(150, 140, 132))
    d.rounded_rectangle(P(x - 44, y + h + 104, x + 28, y + h + 122), radius=9 * S, fill=(150, 140, 132))
    d.ellipse(P(x - 20, y - 40, x + 4, y - 16), fill=GOLD)
    d.rectangle(P(x, y, x + w, y + h), fill=BD_GREEN)
    r = w * 0.2; cx = x + w * 0.45; cy = y + h / 2
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=BD_RED)
    return img


def armed_forces_day(out):
    img = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(img)
    d.rectangle(P(0, 0, W0, 430), fill=SAGE)
    d.ellipse(P(-220, 300, W0 + 220, 560), fill=SAGE)
    lg = load_logo(170)
    d.rounded_rectangle(P(36, 32, 36 + lg.width / S + 24, 32 + lg.height / S + 20), radius=16 * S, fill=(255, 255, 255))
    img.alpha_composite(lg, (48 * S, 42 * S)); d = ImageDraw.Draw(img)
    centered(d, 175, "21 November", "Poppins-Medium.ttf", 36, 900, SAGE_L)
    centered(d, 230, "Armed Forces Day", "Poppins-Bold.ttf", 84, 940, "white")
    centered(d, 347, "Sashastra Bahini Dibosh", "Poppins-Medium.ttf", 32, 900, (232, 240, 228))
    # flag with three service bands below (Army, Navy, Air Force), all flat
    img = bd_flag(img, 382, 630, 330); d = ImageDraw.Draw(img)
    labels = [("Army", (88, 110, 80)), ("Navy", (44, 62, 102)), ("Air Force", (92, 150, 196))]
    bw, g = 250, 26; sx = 540 - (3 * bw + 2 * g) / 2
    for i, (t, c) in enumerate(labels):
        x = sx + i * (bw + g)
        d.rounded_rectangle(P(x, 960, x + bw, 1024), radius=32 * S, fill=c)
        ft = f("Poppins-SemiBold.ttf", 28) if os.path.exists(rf.G + "Poppins-SemiBold.ttf") else f("Poppins-Bold.ttf", 28)
        tw = d.textlength(t, font=ft) / S; d.text(P(x + bw / 2 - tw / 2, 974), t, font=ft, fill="white")
    for (x, y, r) in [(170, 650, 14), (910, 620, 12), (140, 860, 9), (940, 860, 10)]:
        sparkle(d, x, y, r, GOLD)
    y = 1068
    for l in ["Saluting the courage, sacrifice and service", "of our Army, Navy and Air Force."]:
        centered(d, y, l, "Poppins-Regular.ttf", 32, 960, INK); y += 48
    centered(d, y + 14, "With respect from Everyday Cart", "Poppins-Medium.ttf", 26, 900, ROSE)
    d.rectangle(P(0, 1250, W0, H0), fill=(255, 255, 255))
    d.line(P(0, 1250, W0, 1250), fill=ROSE_L, width=3 * S)
    uf = f("Poppins-Medium.ttf", 25); u = "everydaycart.online"; uw = d.textlength(u, font=uf) / S
    d.text(P(540 - uw / 2, 1283), u, font=uf, fill=ROSE_D)
    return rf.finish(img, out)


def open_book(img, cx, cy, sc=1.0):
    """Flat open book with page lines and a quill pen resting on it."""
    d = ImageDraw.Draw(img)
    w, h = 300 * sc, 190 * sc
    # cover (rose) slightly larger than pages
    d.polygon([P(cx, cy + 14 * sc), P(cx - w - 16 * sc, cy - 6 * sc), P(cx - w - 16 * sc, cy - h - 2 * sc),
               P(cx, cy - h + 22 * sc), P(cx + w + 16 * sc, cy - h - 2 * sc), P(cx + w + 16 * sc, cy - 6 * sc)], fill=ROSE_D)
    # pages
    d.polygon([P(cx, cy), P(cx - w, cy - 20 * sc), P(cx - w, cy - h - 16 * sc), P(cx, cy - h + 6 * sc)], fill=(255, 255, 255))
    d.polygon([P(cx, cy), P(cx + w, cy - 20 * sc), P(cx + w, cy - h - 16 * sc), P(cx, cy - h + 6 * sc)], fill=(250, 244, 238))
    d.line([P(cx, cy), P(cx, cy - h + 6 * sc)], fill=ROSE_L, width=int(3 * sc * S))
    # text lines on pages
    for i in range(6):
        yo = cy - h + 30 * sc + i * 24 * sc
        for side in (-1, 1):
            x1 = cx + side * 34 * sc; x2 = cx + side * (w - 34 * sc)
            ln = 0.72 if i == 5 else 1.0
            xa, xb = sorted([x1, x1 + (x2 - x1) * ln])
            d.rounded_rectangle(P(xa, yo, xb, yo + 7 * sc), radius=3 * S, fill=(214, 222, 210))
    # quill: long leaf shape leaning across the right page
    qx, qy = cx + 150 * sc, cy - 40 * sc
    ang = math.radians(-58); L = 300 * sc; wq = 30 * sc
    tipx, tipy = qx, qy
    topx, topy = qx + L * math.cos(ang), qy + L * math.sin(ang)
    mx, my = (tipx + topx) / 2, (tipy + topy) / 2
    nx, ny = -math.sin(ang), math.cos(ang)
    pts = []
    for t in [i / 20 for i in range(21)]:
        x = tipx + (topx - tipx) * t; y = tipy + (topy - tipy) * t; k = math.sin(math.pi * min(1, t * 1.15)) * wq
        pts.append((x + nx * k, y + ny * k))
    for t in [i / 20 for i in range(20, -1, -1)]:
        x = tipx + (topx - tipx) * t; y = tipy + (topy - tipy) * t; k = math.sin(math.pi * min(1, t * 1.15)) * wq * 0.55
        pts.append((x - nx * k, y - ny * k))
    d.polygon([P(*p) for p in pts], fill=SAGE)
    d.line([P(tipx, tipy), P(topx, topy)], fill=(70, 90, 66), width=int(3 * sc * S))
    d.ellipse(P(tipx - 6 * sc, tipy - 6 * sc, tipx + 6 * sc, tipy + 6 * sc), fill=INK)
    return img


def rokeya_day(out):
    """Begum Rokeya Day (9 Dec): respectful greeting, no selling."""
    img = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(img)
    d.rectangle(P(0, 0, W0, 430), fill=SAGE)
    d.ellipse(P(-220, 300, W0 + 220, 560), fill=SAGE)
    lg = load_logo(170)
    d.rounded_rectangle(P(36, 32, 36 + lg.width / S + 24, 32 + lg.height / S + 20), radius=16 * S, fill=(255, 255, 255))
    img.alpha_composite(lg, (48 * S, 42 * S)); d = ImageDraw.Draw(img)
    centered(d, 175, "9 December", "Poppins-Medium.ttf", 36, 900, SAGE_L)
    centered(d, 230, "Begum Rokeya Day", "Poppins-Bold.ttf", 84, 940, "white")
    centered(d, 347, "Rokeya Dibosh", "Poppins-Medium.ttf", 32, 900, (232, 240, 228))
    d.ellipse(P(540 - 340, 790 - 200, 540 + 340, 790 + 195), fill=(240, 232, 226))
    img = open_book(img, 540, 920, 1.0); d = ImageDraw.Draw(img)
    for (x, y, r) in [(170, 640, 14), (910, 600, 12), (140, 880, 9), (950, 900, 10), (330, 610, 8)]:
        sparkle(d, x, y, r, GOLD)
    y = 1010
    for l in ["Remembering Begum Rokeya, pioneer of", "women's education and rights in Bengal.",
              "May her light of learning guide us always."]:
        centered(d, y, l, "Poppins-Regular.ttf", 31, 960, INK); y += 46
    centered(d, y + 12, "With respect from Everyday Cart", "Poppins-Medium.ttf", 26, 900, ROSE)
    d.rectangle(P(0, 1250, W0, H0), fill=(255, 255, 255))
    d.line(P(0, 1250, W0, 1250), fill=ROSE_L, width=3 * S)
    uf = f("Poppins-Medium.ttf", 25); u = "everydaycart.online"; uw = d.textlength(u, font=uf) / S
    d.text(P(540 - uw / 2, 1283), u, font=uf, fill=ROSE_D)
    return rf.finish(img, out)


def offer_12_12():
    """12.12 Year-End Sale 2026 (Sat 12 Dec) offer draft: extra 12% off, code EC1212, 11 to 13 Dec."""
    HQ = rf.HQ; im = rf.im
    items = [dict(img=im(HQ + "13.png"), name="Oraimo SpaceBuds Lite", short="SpaceBuds Lite", price=1310, accent=(232, 238, 229)),
             dict(img=im(HQ + "05.png"), name="Forkan Trolley Luggage", short="Forkan Luggage", price=4000, accent=(246, 228, 230)),
             dict(img=im(HQ + "27.png"), name="Portable BBQ Grill", short="BBQ Grill", price=5500, accent=(250, 238, 205)),
             dict(img=im(HQ + "31.png"), name="Massage Gun", short="Massage Gun", price=850, accent=(226, 236, 244))]
    offer_teaser("01_12_12_teaser", items, 12, "EC1212", "11 to 13 December", big="12.12", sub="YEAR-END SALE",
                 tag="12.12 SALE")
    offer_grid("02_12_12_deals", items, 12, "EC1212", "11 to 13 Dec", tag="12.12 SALE", title="12.12 Deals: Extra 12% OFF",
               word="Extra ")


def _header(img, date, title, sub, band=SAGE, sub_fill=(232, 240, 228), date_fill=SAGE_L, title_size=84):
    d = ImageDraw.Draw(img)
    d.rectangle(P(0, 0, W0, 430), fill=band)
    d.ellipse(P(-220, 300, W0 + 220, 560), fill=band)
    lg = load_logo(170)
    d.rounded_rectangle(P(36, 32, 36 + lg.width / S + 24, 32 + lg.height / S + 20), radius=16 * S, fill=(255, 255, 255))
    img.alpha_composite(lg, (48 * S, 42 * S)); d = ImageDraw.Draw(img)
    centered(d, 175, date, "Poppins-Medium.ttf", 36, 900, date_fill)
    centered(d, 230, title, "Poppins-Bold.ttf", title_size, 940, "white")
    centered(d, 347, sub, "Poppins-Medium.ttf", 32, 900, sub_fill)
    return img


def _footer(img, msg, sign, y=1040, step=46, size=31):
    d = ImageDraw.Draw(img)
    for l in msg:
        centered(d, y, l, "Poppins-Regular.ttf", size, 960, INK); y += step
    centered(d, y + 12, sign, "Poppins-Medium.ttf", 26, 900, ROSE)
    d.rectangle(P(0, 1250, W0, H0), fill=(255, 255, 255))
    d.line(P(0, 1250, W0, 1250), fill=ROSE_L, width=3 * S)
    uf = f("Poppins-Medium.ttf", 25); u = "everydaycart.online"; uw = d.textlength(u, font=uf) / S
    d.text(P(540 - uw / 2, 1283), u, font=uf, fill=ROSE_D)
    return img


def flower(d, cx, cy, r, petal, centre):
    for k in range(5):
        a = math.radians(k * 72 - 90); px, py = cx + r * 0.62 * math.cos(a), cy + r * 0.62 * math.sin(a)
        d.ellipse(P(px - r * 0.48, py - r * 0.48, px + r * 0.48, py + r * 0.48), fill=petal)
    d.ellipse(P(cx - r * 0.32, cy - r * 0.32, cx + r * 0.32, cy + r * 0.32), fill=centre)


def candle(img, cx, base, h=230, w=86):
    img = glow(img, cx, base - h - 60, 95, GOLD_L, 160); d = ImageDraw.Draw(img)
    d.rounded_rectangle(P(cx - w / 2, base - h, cx + w / 2, base), radius=14 * S, fill=(255, 255, 255))
    d.rounded_rectangle(P(cx - w / 2, base - h, cx - w / 2 + 18, base), radius=9 * S, fill=(236, 228, 220))
    d.ellipse(P(cx - w / 2, base - h - 12, cx + w / 2, base - h + 12), fill=(246, 240, 234))
    d.line([P(cx, base - h), P(cx, base - h - 22)], fill=INK, width=int(4 * S))
    fy = base - h - 30
    def drop(bx, by, r, hgt, fill):
        d.ellipse(P(bx - r, by - r, bx + r, by + r), fill=fill)
        a = math.asin(r / hgt)
        d.polygon([P(bx - r * math.cos(a), by - r * math.sin(a)), P(bx, by - hgt), P(bx + r * math.cos(a), by - r * math.sin(a))], fill=fill)
    drop(cx, fy - 22, 26, 80, GOLD); drop(cx, fy - 14, 13, 44, (255, 240, 205))
    return img


def intellectuals_day(out):
    """Martyred Intellectuals Day (14 Dec): solemn, no selling, no 'happy'."""
    MUTED = (70, 84, 68)
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    img = _header(img, "14 December", "Martyred Intellectuals Day", "Shaheed Buddhijibi Dibosh", band=MUTED,
                  date_fill=(200, 212, 196), sub_fill=(220, 228, 216), title_size=66)
    d = ImageDraw.Draw(img)
    d.ellipse(P(540 - 330, 800 - 190, 540 + 330, 800 + 190), fill=(240, 232, 226))
    # ground line and candles
    d.rounded_rectangle(P(270, 930, 810, 950), radius=10 * S, fill=(214, 204, 196))
    img = candle(img, 440, 930, 170, 70); img = candle(img, 540, 930, 240, 86); img = candle(img, 640, 930, 170, 70)
    d = ImageDraw.Draw(img)
    for (x, y, r) in [(330, 928, 34), (750, 928, 34), (290, 940, 24), (790, 940, 24)]:
        flower(d, x, y, r, (196, 62, 66), GOLD)
    img = _footer(img, ["We remember with deep respect the teachers,", "writers, doctors and thinkers we lost in 1971.",
                        "Their sacrifice lights our way."], "In remembrance, Everyday Cart", y=1010)
    return rf.finish(img, out)


def victory_day(out):
    """Victory Day (16 Dec): proud and respectful, no selling."""
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    img = _header(img, "16 December", "Victory Day", "Mohan Bijoy Dibosh", band=BD_GREEN, date_fill=(190, 226, 210),
                  sub_fill=(214, 238, 226), title_size=92)
    d = ImageDraw.Draw(img)
    d.ellipse(P(540 - 340, 790 - 200, 540 + 340, 790 + 195), fill=(240, 232, 226))
    img = bd_flag(img, 382, 610, 330); d = ImageDraw.Draw(img)
    for (x, y, r) in [(170, 640, 14), (910, 610, 12), (140, 880, 9), (950, 880, 10), (300, 600, 8)]:
        sparkle(d, x, y, r, GOLD)
    for (x, y, r) in [(250, 912, 30), (830, 912, 30), (205, 930, 20), (875, 930, 20)]:
        flower(d, x, y, r, BD_RED, GOLD)
    img = _footer(img, ["Saluting the freedom fighters and martyrs", "of 1971 who gave us our independence.",
                        "Happy Victory Day, Bangladesh!"], "With pride and respect from Everyday Cart", y=1022)
    return rf.finish(img, out)


def xmas_tree(img, cx, base, sc=1.0):
    """Flat Christmas tree: three sage tiers, trunk, gold star, rose and gold baubles."""
    img = glow(img, cx, base - 570 * sc, 80 * sc, GOLD_L, 150); d = ImageDraw.Draw(img)
    d.rounded_rectangle(P(cx - 30 * sc, base - 70 * sc, cx + 30 * sc, base), radius=8 * S, fill=(150, 110, 90))
    tiers = [(base - 60, 250, 190, SAGE), (base - 200, 200, 170, (110, 134, 103)), (base - 330, 150, 170, (124, 148, 116))]
    for (yb, hw, h, col) in tiers:
        yb = base - (base - yb) * sc; d.polygon([P(cx - hw * sc, yb), P(cx + hw * sc, yb), P(cx, yb - h * sc - 60 * sc)], fill=col)
    # garland dots
    for (yb, hw, h, col) in tiers[:2]:
        for k in range(1, 6):
            t = k / 6; x = cx - hw * sc * 0.8 + 1.6 * hw * sc * 0.8 * t; y = base - (base - yb) * sc - 30 * sc - 26 * sc * math.sin(t * math.pi)
            d.ellipse(P(x - 6 * sc, y - 6 * sc, x + 6 * sc, y + 6 * sc), fill=GOLD_L)
    for (x, y, c) in [(-120, -110, ROSE), (95, -95, GOLD), (-40, -150, (210, 120, 120)), (60, -260, ROSE),
                      (-75, -270, GOLD), (10, -385, ROSE), (150, -60, ROSE_D), (-170, -70, GOLD)]:
        r = 17 * sc; d.ellipse(P(cx + x * sc - r, base + y * sc - r, cx + x * sc + r, base + y * sc + r), fill=c)
    sparkle(d, cx, base - 570 * sc, 46 * sc, GOLD)
    return img


def gift_box(d, x, y, w, h, body, ribbon):
    d.rounded_rectangle(P(x, y, x + w, y + h), radius=8 * S, fill=body)
    d.rounded_rectangle(P(x - 8, y - 4, x + w + 8, y + 26), radius=8 * S, fill=body)
    d.rectangle(P(x + w / 2 - 10, y - 4, x + w / 2 + 10, y + h), fill=ribbon)
    d.ellipse(P(x + w / 2 - 38, y - 34, x + w / 2 - 4, y), fill=ribbon)
    d.ellipse(P(x + w / 2 + 4, y - 34, x + w / 2 + 38, y), fill=ribbon)


def christmas(out):
    """Christmas (25 Dec): warm greeting, no hard selling."""
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    img = _header(img, "25 December", "Merry Christmas", "Shubho Boro Din", band=ROSE, date_fill=(246, 222, 218),
                  sub_fill=(252, 236, 232), title_size=88)
    d = ImageDraw.Draw(img)
    for (x, y, r) in [(120, 120, 10), (960, 140, 12), (110, 420, 7), (970, 420, 8)]:
        sparkle(d, x, y, r, (255, 236, 200))
    d.ellipse(P(540 - 340, 790 - 200, 540 + 340, 790 + 195), fill=(240, 232, 226))
    img = xmas_tree(img, 540, 975, 0.68); d = ImageDraw.Draw(img)
    gift_box(d, 250, 880, 110, 85, ROSE, GOLD_L)
    gift_box(d, 735, 900, 95, 65, SAGE, (255, 255, 255))
    gift_box(d, 840, 915, 70, 50, GOLD, ROSE_D)
    for (x, y, r) in [(170, 640, 14), (910, 610, 12), (150, 860, 9), (960, 820, 10)]:
        sparkle(d, x, y, r, GOLD)
    img = _footer(img, ["Wishing you and your family a joyful Christmas,", "filled with love, peace and togetherness."],
                  "With warm wishes from Everyday Cart", y=1040)
    return rf.finish(img, out)


def firework(d, cx, cy, r, col, n=14):
    """Flat firework burst: radiating rounded strokes with dot tips."""
    for k in range(n):
        a = math.radians(k * 360 / n)
        x1, y1 = cx + r * 0.32 * math.cos(a), cy + r * 0.32 * math.sin(a)
        x2, y2 = cx + r * 0.86 * math.cos(a), cy + r * 0.86 * math.sin(a)
        d.line([P(x1, y1), P(x2, y2)], fill=col, width=int(7 * S))
        d.ellipse(P(x2 - 6, y2 - 6, x2 + 6, y2 + 6), fill=col)
        tx, ty = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse(P(tx - 4, ty - 4, tx + 4, ty + 4), fill=col)


def balloon(d, cx, cy, rx, ry, col, hi):
    d.line([P(cx, cy + ry + 10), P(cx - 12, cy + ry + 70), P(cx + 6, cy + ry + 130)], fill=(180, 168, 160), width=int(3 * S))
    d.polygon([P(cx - 9, cy + ry + 14), P(cx + 9, cy + ry + 14), P(cx, cy + ry - 2)], fill=col)
    d.ellipse(P(cx - rx, cy - ry, cx + rx, cy + ry), fill=col)
    d.ellipse(P(cx - rx * 0.55, cy - ry * 0.65, cx - rx * 0.2, cy - ry * 0.2), fill=hi)


def new_year(out):
    """New Year's Day (1 Jan 2027): cheerful greeting with thanks, no selling on the card."""
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    img = _header(img, "1 January 2027", "Happy New Year", "Welcome 2027", band=SAGE, title_size=88)
    d = ImageDraw.Draw(img)
    for (x, y, r) in [(120, 120, 10), (960, 140, 12), (110, 420, 7), (970, 420, 8)]:
        sparkle(d, x, y, r, (255, 244, 214))
    d.ellipse(P(540 - 350, 790 - 205, 540 + 350, 790 + 200), fill=(240, 232, 226))
    firework(d, 305, 665, 90, GOLD); firework(d, 780, 660, 80, ROSE, 12); firework(d, 545, 640, 48, SAGE, 10)
    # big 2027
    ft = f("Poppins-Bold.ttf", 210); t = "2027"; tw = d.textlength(t, font=ft) / S
    d.text(P(540 - tw / 2 + 6, 700 + 6), t, font=ft, fill=(222, 206, 198))
    d.text(P(540 - tw / 2, 700), t, font=ft, fill=ROSE_D)
    balloon(d, 175, 760, 46, 58, ROSE, (232, 190, 188)); balloon(d, 905, 770, 42, 54, SAGE, (170, 190, 164))
    import random; rnd = random.Random(27)
    for _ in range(46):
        x = rnd.uniform(220, 860); y = rnd.uniform(770, 975)
        if 520 < y < 920 and 300 < x < 780: continue
        c = rnd.choice([GOLD, ROSE, SAGE, GOLD_L, ROSE_D]); s = rnd.uniform(5, 9)
        if rnd.random() < 0.5: d.ellipse(P(x - s, y - s, x + s, y + s), fill=c)
        else: d.rounded_rectangle(P(x - s * 1.4, y - s * 0.6, x + s * 1.4, y + s * 0.6), radius=3 * S, fill=c)
    img = _footer(img, ["Thank you for shopping with us in 2026.", "Wishing you a happy, healthy and successful 2027!"],
                  "With warm wishes from Everyday Cart", y=1040)
    return rf.finish(img, out)


def offer_year_end():
    """Year-End / New Year 2027 offer draft: extra 10% off, code ECNY27, 25 to 31 Dec 2026."""
    HQ = rf.HQ; im = rf.im
    items = [dict(img=im(HQ + "03.png"), name="Proove Intro Pro ANC Earbuds", short="Proove Intro Pro", price=2300, accent=(232, 238, 229)),
             dict(img=im(HQ + "04.png"), name="Oraimo Necklace Lite", short="Necklace Lite", price=1300, accent=(226, 236, 244)),
             dict(img=im(HQ + "10.png"), name="Awei T108 Earbuds", short="Awei T108", price=950, accent=(250, 238, 205)),
             dict(img=im(HQ + "06.png"), name="22\" Big Teddy Bear", short="22\" Teddy Bear", price=1150, accent=(246, 228, 230))]
    offer_teaser("01_year_end_teaser", items, 10, "ECNY27", "25 to 31 December", big=["BYE 2026", "HELLO 2027"],
                 big_size=104, big_y=140, sub="YEAR-END SALE", tag="NEW YEAR")
    offer_grid("02_year_end_deals", items, 10, "ECNY27", "25 to 31 Dec", tag="YEAR-END SALE",
               title="Year-End Deals: Extra 10% OFF", word="Extra ")


def crescent(d, cx, cy, r, col, bg=None, off=0.34):
    """True crescent drawn through a mask (no background-coloured cut-out disc)."""
    img = d._image
    m = Image.new("L", img.size, 0); md = ImageDraw.Draw(m)
    md.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=255)
    ox = cx + r * off; oy = cy - r * off * 0.55; rr = r * 0.86
    md.ellipse(P(ox - rr, oy - rr, ox + rr, oy + rr), fill=0)
    img.paste(Image.new("RGBA", img.size, col + (255,)), (0, 0), m)


def lantern(img, x, top, y, col, sc=1.0):
    img = glow(img, x, y + 40 * sc, 46 * sc, GOLD_L, 150); d = ImageDraw.Draw(img)
    d.line([P(x, top), P(x, y)], fill=(176, 166, 158), width=int(2 * S))
    d.polygon([P(x - 16 * sc, y + 12 * sc), P(x, y - 4 * sc), P(x + 16 * sc, y + 12 * sc)], fill=col)
    d.rounded_rectangle(P(x - 22 * sc, y + 12 * sc, x + 22 * sc, y + 70 * sc), radius=8 * S, fill=col)
    d.rounded_rectangle(P(x - 13 * sc, y + 22 * sc, x + 13 * sc, y + 60 * sc), radius=6 * S, fill=GOLD_L)
    d.polygon([P(x - 22 * sc, y + 70 * sc), P(x + 22 * sc, y + 70 * sc), P(x, y + 88 * sc)], fill=col)
    return img


def mosque(d, cx, base, col, win):
    # main hall
    d.rectangle(P(cx - 230, base - 150, cx + 230, base), fill=col)
    # central dome with drum and finial
    d.rectangle(P(cx - 105, base - 200, cx + 105, base - 150), fill=col)
    d.pieslice(P(cx - 120, base - 330, cx + 120, base - 90), 180, 360, fill=col)
    d.polygon([P(cx - 34, base - 300), P(cx, base - 345), P(cx + 34, base - 300)], fill=col)
    d.line([P(cx, base - 345), P(cx, base - 378)], fill=col, width=int(5 * S))
    crescent(d, cx, base - 392, 15, GOLD, (240, 232, 226), off=0.42)
    # small side domes
    for sx in (-160, 160):
        d.pieslice(P(cx + sx - 52, base - 200, cx + sx + 52, base - 100), 180, 360, fill=col)
    # minarets
    for mx in (-290, 290):
        d.rectangle(P(cx + mx - 22, base - 330, cx + mx + 22, base), fill=col)
        d.rounded_rectangle(P(cx + mx - 32, base - 250, cx + mx + 32, base - 234), radius=6 * S, fill=col)
        d.polygon([P(cx + mx - 26, base - 330), P(cx + mx, base - 392), P(cx + mx + 26, base - 330)], fill=col)
    # arched doors and windows
    def arch(x, y, w, h, c):
        d.rectangle(P(x - w / 2, y - h + w / 2, x + w / 2, y), fill=c)
        d.pieslice(P(x - w / 2, y - h, x + w / 2, y - h + w), 180, 360, fill=c)
    arch(cx, base, 74, 112, win)
    for ax in (-150, -88, 88, 150):
        arch(cx + ax, base - 40, 36, 66, win)
    d.rectangle(P(cx - 320, base, cx + 320, base + 14), fill=ROSE_D)


def shab_e_meraj(out):
    """Shab-e-Meraj (night of 5 Jan 2027): respectful greeting, no selling."""
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    img = _header(img, "Night of 5 January", "Shab-e-Meraj", "Laylat al-Mi'raj  \u2022  27 Rajab 1448", band=SAGE, title_size=90)
    d = ImageDraw.Draw(img)
    for (x, y, r) in [(120, 120, 10), (960, 150, 12), (110, 420, 7), (970, 420, 8)]:
        sparkle(d, x, y, r, (255, 244, 214))
    BG = (240, 232, 226)
    d.ellipse(P(540 - 360, 800 - 215, 540 + 360, 800 + 205), fill=BG)
    img = glow(img, 690, 690, 70, GOLD_L, 110); d = ImageDraw.Draw(img)
    crescent(d, 690, 690, 50, GOLD)
    for (x, y, r) in [(340, 650, 13), (780, 790, 9), (395, 740, 8), (612, 628, 7), (150, 860, 9), (930, 870, 8)]:
        sparkle(d, x, y, r, GOLD)
    mosque(d, 540, 985, SAGE, (232, 240, 228))
    for (x, y, c) in [(175, 640, ROSE), (905, 610, ROSE_D)]:
        img = lantern(img, x, 560, y, c, 1.0)
    img = _footer(img, ["May this blessed night bring peace, mercy", "and blessings to you and your family."],
                  "With respect from Everyday Cart", y=1050)
    return rf.finish(img, out)


def offer_winter_ny():
    """New Year Winter Deals draft: extra 10% off, code ECWIN27, 1 to 7 Jan 2027."""
    HQ = rf.HQ; im = rf.im
    items = [dict(img=im(HQ + "26.png"), name="Insulated Lunch Box 2.6L", short="Lunch Box 2.6L", price=3000, accent=(246, 236, 222)),
             dict(img=im(HQ + "32.png"), name="Steel Water Pot", short="Steel Water Pot", price=1000, accent=(226, 236, 244)),
             dict(img=im(HQ + "18.png"), name="Thermal Bottle 600 ml", short="Thermal Bottle", price=800, accent=(232, 238, 229)),
             dict(img=im(HQ + "27.png"), name="Portable BBQ Grill", short="BBQ Grill", price=5500, accent=(246, 228, 230))]
    offer_teaser("01_winter_deals_teaser", items, 10, "ECWIN27", "1 to 7 January 2027", big=["WINTER", "DEALS"],
                 big_size=120, big_y=135, sub="NEW YEAR WEEK SALE", tag="NEW YEAR")
    offer_grid("02_winter_deals_grid", items, 10, "ECWIN27", "1 to 7 Jan", tag="WINTER DEALS",
               title="Winter Deals: Extra 10% OFF", word="Extra ")


if __name__ == "__main__":
    rf.OUTDIR = sys.argv[1] if len(sys.argv) > 1 else rf.OUTDIR
    os.makedirs(rf.OUTDIR, exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == "1111": offer_11_11()
    elif len(sys.argv) > 2 and sys.argv[2] == "bf": offer_black_friday()
    elif len(sys.argv) > 2 and sys.argv[2] == "afd": armed_forces_day("2026-11-21-armed-forces-day")
    elif len(sys.argv) > 2 and sys.argv[2] == "rokeya": rokeya_day("2026-12-09-begum-rokeya-day")
    elif len(sys.argv) > 2 and sys.argv[2] == "1212": offer_12_12()
    elif len(sys.argv) > 2 and sys.argv[2] == "intellectuals": intellectuals_day("2026-12-14-martyred-intellectuals-day")
    elif len(sys.argv) > 2 and sys.argv[2] == "victory": victory_day("2026-12-16-victory-day")
    elif len(sys.argv) > 2 and sys.argv[2] == "xmas": christmas("2026-12-25-christmas")
    elif len(sys.argv) > 2 and sys.argv[2] == "yearend": offer_year_end()
    elif len(sys.argv) > 2 and sys.argv[2] == "newyear": new_year("2027-01-01-new-year")
    elif len(sys.argv) > 2 and sys.argv[2] == "meraj": shab_e_meraj("2027-01-05-shab-e-meraj")
    elif len(sys.argv) > 2 and sys.argv[2] == "winter": offer_winter_ny()
    else: print("usage: render_greeting.py OUTDIR 1111|bf|afd|rokeya|1212")
