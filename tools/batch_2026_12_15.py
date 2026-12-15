"""Everyday Cart daily batch, 15 Dec 2026. NEW style set 40 (render_styles40: CC vending machine poster, CD paper cut
winter night). 5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles40 import TEMPLATES40 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-15")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)


def pink_tumbler():
    """Only the pastel pink tumbler (the store listing names the pastel pink design)."""
    t = im(FL + "hgt_tumbler.png"); t = t.crop((440 * t.width // 935, 0, t.width, t.height))
    return t.crop(t.getbbox())


POSTS = [
    ("CC", dict(out="01_oraimo_watch_5_lite", img=HQ + "02.png", tag="CALLING SMART WATCH", head=["Phone deep in your bag?", "take the call on your wrist"],
                title="Oraimo Watch 5 Lite Smart Watch (Official)", bn="ব্যাগে ফোন থাকলেও হাতেই কল ধরুন স্মার্ট ওয়াচে",
                feats=["HD voice in calls", "2.01\" HD display", "IP68 dust and water resistance", "105+ sports modes, 7 days battery"],
                price=1650, regular=1870, chip=["7 days", "battery life"], sign="SMART WATCH", slot="A1  Watch 5 Lite",
                bg=(212, 232, 255), ink=(20, 26, 56), acc=(255, 200, 50), body=(46, 92, 220), h1c=(20, 26, 56), h2c=(46, 92, 220),
                tagc=(20, 26, 56), signc=(255, 200, 50), chipc=(255, 200, 50), disc=(255, 200, 50), lcd=(140, 255, 190), maxh=500,
                cardacc=(46, 92, 220), tick=(46, 92, 220), bnc=(46, 92, 220))),
    ("CC", dict(out="02_baby_feeding_picks", tag="BABY FEEDING", head=["Choose a feeder for your baby:", "three picks from Tk 400"],
                title="Minitree 120 ml Bottle, Minitree Mumpot 280 ml, Wide Neck Baby Feeder", bn="বেবি ফিডার আর মাম্পট থেকে পছন্দেরটা বেছে নিন",
                feats=["120 ml: ergonomic handles, 6+ months", "Mumpot: duckbill spout, 3+ months", "Mumpot: pink or sky blue", "Wide neck: anti colic nipple, BPA free"],
                items=[dict(img=HQ + "22.png", name="A1  Minitree 120 ml", price=450, regular=600, mw=250),
                       dict(img=HQ + "20.png", name="A2  Mumpot 280 ml", price=400, regular=550, mw=250),
                       dict(img=FL + "wide_neck_feeder_bottle.png", name="A3  Wide Neck Feeder", price=450, regular=700, mw=200, mh=215)],
                price=400, disp_label="PRICES FROM", disp_sub="Pick A1 A2 or A3", chip=["3", "baby picks"], sign="BABY FEEDING CORNER",
                bg=(255, 228, 236), ink=(48, 30, 60), acc=(255, 214, 90), body=(84, 190, 170), glass=(236, 250, 246),
                h1c=(48, 30, 60), h2c=(226, 80, 130), tagc=(226, 80, 130), signc=(255, 255, 255), chipc=(255, 140, 170),
                lcd=(255, 214, 90), cardacc=(226, 80, 130), tick=(84, 170, 150), bnc=(214, 70, 120))),
    ("CD", dict(out="03_have_a_good_time_tumbler", tag="THERMAL TUMBLER", head=["Tea on a winter evening?", "carry it in pastel pink"],
                title="Have a Good Time Insulated Steel Thermal Tumbler, Pastel Pink", bn="শীতের সন্ধ্যার চায়ের জন্য পিংক টাম্বলার",
                feats=["750 ml capacity", "Insulated stainless steel", "Secure lid", "Convenient carry handle"],
                price=1000, regular=1200, chip=["750 ml", "capacity"],
                sky=(34, 36, 88), ink=(20, 18, 44), acc=(255, 196, 120), moon=(255, 240, 206),
                hills=[(64, 58, 126), (98, 78, 160), (150, 104, 186), (255, 206, 220)], hill_y=[610, 700, 790, 900],
                pedestal=(255, 255, 255), maxh=500, maxw=330, cx=360, chipc=(255, 255, 255), tagc=(255, 150, 180),
                h2c=(255, 170, 200), cardacc=(220, 80, 130), tick=(220, 80, 130), bnc=(200, 60, 120))),
    ("CC", dict(out="04_oraimo_spacebuds_lite", img=HQ + "13.png", tag="WIRELESS EARBUDS", head=["Long bus ride home?", "up to 40 hours with the case"],
                title="Oraimo SpaceBuds Lite (Official)", bn="লম্বা জার্নিতে গান শুনুন অফিসিয়াল ওরাইমো ইয়ারবাডে",
                feats=["Up to 40 hours playtime with case", "Sound360 spatial audio", "AI call noise cancellation", "10mm driver, BT 5.4, IPX4"],
                price=1310, regular=1496, chip=["40H", "with case"], sign="WIRELESS EARBUDS", slot="B2  SpaceBuds Lite",
                bg=(255, 244, 196), ink=(28, 24, 20), acc=(30, 30, 30), body=(255, 120, 60), glass=(255, 236, 222),
                h1c=(28, 24, 20), h2c=(236, 90, 40), tagc=(28, 24, 20), signc=(28, 24, 20), chipc=(28, 24, 20), disc=(255, 170, 120),
                lcd=(255, 214, 80), maxh=470, cardacc=(236, 90, 40), tick=(236, 90, 40), bnc=(220, 80, 30))),
    ("CD", dict(out="05_portable_bbq_grill", img=HQ + "27.png", tag="BBQ GRILL", head=["Rooftop BBQ night", "with friends this winter?"],
                title="Portable BBQ Grill Machine", bn="শীতের রাতে ছাদে বারবিকিউ পার্টির জন্য পোর্টেবল গ্রিল",
                feats=["Durable steel body", "Adjustable charcoal tray", "Manual air blower for heat control", "For picnics, camping and rooftop BBQ"],
                price=5500, regular=9500, chip=["Steel", "durable body"],
                sky=(20, 64, 82), ink=(12, 24, 30), acc=(255, 170, 70), moon=(255, 236, 190), seed=11, ph=1.1,
                hills=[(28, 92, 104), (40, 120, 120), (66, 150, 132), (236, 246, 226)], hill_y=[620, 710, 800, 905],
                pedestal=(255, 196, 120), maxh=430, maxw=470, cx=360, chipc=(255, 170, 70), tagc=(255, 170, 70),
                h2c=(255, 190, 100), cardacc=(28, 110, 116), tick=(28, 110, 116), bnc=(24, 100, 106))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if p["out"].startswith("03"): p["img"] = pink_tumbler()
        elif "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
