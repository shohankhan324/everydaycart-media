"""Everyday Cart daily batch, 10 Dec 2026. NEW style set 35 (render_styles35: BS retro arcade screen, BT echo type poster).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
from PIL import Image
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles35 import TEMPLATES35 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-10")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)


def pink_tumbler():
    """Only the pastel pink tumbler (the store listing names the pastel pink design)."""
    t = im(FL + "hgt_tumbler.png"); t = t.crop((440 * t.width // 935, 0, t.width, t.height))
    return t.crop(t.getbbox())


POSTS = [
    ("BT", dict(out="01_oraimo_watch_5_lite", img=HQ + "02.png", tag="CALLING SMART WATCH", head=["Take every call", "right from your wrist"],
                title="Oraimo Watch 5 Lite Smart Watch (Official)", bn="হাতেই কল ধরুন অফিসিয়াল ওরাইমো স্মার্ট ওয়াচে",
                feats=['2.01" HD display', "HD voice in calls", "IP68 dust and water resistant", "Up to 7 days battery"],
                price=1650, regular=1870, chip=["105+", "sports modes"], word="WATCH", rows=4, wsize=330, solid_row=0,
                bg=(255, 196, 64), ink=(30, 28, 60), acc=(30, 28, 60), h1c=(30, 28, 60), h2c=(220, 64, 54),
                line=(255, 238, 190), solid=(30, 28, 60), tagc=(30, 28, 60), floor=(232, 160, 40),
                pcx=560, maxw=470, maxh=560, fw=210, pricec=(255, 255, 255), bandc=(240, 80, 70), prx=205, pry=720, pang=-7,
                chipc=(240, 80, 70), sx=905, sy=560, sang=9, cardacc=(240, 80, 70), tick=(240, 80, 70), bnc=(200, 60, 50))),
    ("BS", dict(out="02_baby_bottles_collection", tag="BABY FEEDERS", head=["Baby bottles,", "all at Tk 450"],
                title="Minitree 120 ml, Minitree Tritan 7 oz, Wide Neck Feeder", bn="সোনামণির জন্য পছন্দের বেবি ফিডার বেছে নিন",
                feats=["Minitree: easy grip handles", "Tritan 7 oz: BPA free", "Wide neck: anti colic nipple", "Order online or inbox"],
                items=[dict(img=HQ + "22.png", name="Minitree 120 ml", price=450, regular=600, mw=280, mh=300, boxc=(255, 255, 255)),
                       dict(img=HQ + "08.png", name="Tritan 7 oz", price=450, regular=650, mw=300, mh=300, boxc=(255, 255, 255)),
                       dict(img=FL + "wide_neck_feeder_bottle.png", name="Wide Neck Feeder", price=450, regular=700, mw=230, mh=340, boxc=(255, 255, 255))],
                screen_title="CHOOSE YOUR BOTTLE", stdx=80,
                bg=(255, 176, 204), ink=(70, 30, 80), acc=(70, 30, 80), h1c=(70, 30, 80), h2c=(200, 40, 120), tagc=(70, 30, 80),
                screen=(196, 232, 255), frame=(70, 30, 80), shadow=(200, 110, 150), titlec=(255, 214, 80), hud=(70, 30, 80),
                grass=(120, 210, 140), brick=(240, 140, 150), clouds=[(110, 330, 9), (590, 410, 8)], bw=270,
                bnc=(170, 50, 120), tick=(170, 50, 120), cardacc=(170, 50, 120))),
    ("BT", dict(out="03_have_a_good_time_tumbler", img="PINK", tag="THERMAL TUMBLER", head=["Hot tea for class", "and office days"],
                title="Have a Good Time Insulated Steel Thermal Tumbler, Pastel Pink", bn="শীতে গরম চায়ের সঙ্গী স্টিলের টাম্বলার",
                feats=["Insulated stainless steel", "Secure lid", "Convenient carry handle", "Stylish pastel pink"],
                price=1000, regular=1200, chip=["750 ml", "capacity"], word="TEA", rows=3, wsize=330, solid_row=2,
                bg=(22, 120, 120), ink=(16, 40, 44), acc=(255, 214, 110), h1c=(255, 255, 255), h2c=(255, 214, 110),
                line=(110, 190, 186), solid=(255, 214, 110), tagc=(255, 214, 110), floor=(14, 92, 92),
                pcx=600, maxw=360, maxh=600, fw=170, pricec=(255, 255, 255), bandc=(240, 110, 130), prx=230, pry=700, pang=-6,
                chipc=(240, 110, 130), sx=900, sy=470, sang=9, cardacc=(22, 120, 120), tick=(22, 120, 120), bnc=(22, 110, 110))),
    ("BS", dict(out="04_oraimo_spacebuds_lite", img=HQ + "13.png", tag="WIRELESS EARBUDS", head=["Level up your music:", "up to 40 hours of play"],
                title="Oraimo SpaceBuds Lite (Official)", bn="লম্বা ব্যাটারির অফিসিয়াল ওরাইমো ইয়ারবাড",
                feats=["Sound360 spatial audio", "AI call noise cancellation", "10mm driver", "Bluetooth 5.4, IPX4"],
                price=1310, regular=1496, chip=["40 hrs", "with case"],
                bg=(26, 24, 64), ink=(18, 16, 40), acc=(120, 230, 160), h1c=(255, 255, 255), h2c=(120, 230, 160), tagc=(120, 230, 160),
                screen=(255, 214, 120), frame=(18, 16, 40), shadow=(70, 60, 150), hud=(18, 16, 40), cloud=(255, 245, 225),
                grass=(80, 190, 120), brick=(230, 110, 70), coins=[(540, 470), (582, 410), (625, 360)],
                clouds=[(100, 380, 9), (400, 330, 7)],
                pcx=340, maxw=420, maxh=430, bx=690, bw=300, chipc=(120, 230, 160), startc=(240, 70, 110),
                bnc=(60, 50, 160), tick=(60, 50, 160), cardacc=(60, 50, 160))),
    ("BT", dict(out="05_portable_bbq_grill", img=HQ + "27.png", tag="BBQ GRILL", head=["Winter nights call", "for a rooftop BBQ"],
                title="Portable BBQ Grill Machine", bn="শীতের রাতে ছাদে বারবিকিউ জমাতে পোর্টেবল গ্রিল",
                feats=["Durable steel body", "Adjustable charcoal tray", "Manual air blower", "For picnics and camping"],
                price=5500, regular=9500, chip=["Air", "blower"], word="BBQ", rows=3, wsize=330, solid_row=1,
                bg=(255, 232, 184), ink=(34, 30, 44), acc=(232, 84, 44), h1c=(34, 30, 44), h2c=(232, 84, 44),
                line=(240, 168, 110), solid=(255, 112, 60), tagc=(34, 30, 44), floor=(236, 196, 140),
                pcx=570, maxw=520, maxh=540, fw=240, pricec=(255, 255, 255), bandc=(34, 30, 44), prx=195, pry=395, pang=-7,
                chipc=(40, 44, 96), sx=925, sy=395, sang=9, cardacc=(255, 112, 60), tick=(240, 96, 44), bnc=(200, 70, 30))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if p.get("img") == "PINK": p["img"] = pink_tumbler()
        elif "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
