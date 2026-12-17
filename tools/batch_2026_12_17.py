"""Everyday Cart daily batch, 17 Dec 2026. NEW style set 42 (render_styles42: CG shopping cart poster, CH phone shop
screen poster). 5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles42 import TEMPLATES42 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-17")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("CG", dict(out="01_colmi_p81", img=HQ + "09.png", tag="CALLING SMARTWATCH", head=["Take calls on your wrist", "phone stays in the pocket"],
                title="COLMI P81 Calling Smartwatch", bn="ফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে",
                feats=["Bluetooth calling", "1.9 inch HD display", "100+ sports modes", "IP68 water resistance"],
                price=1350, regular=1540, chip=["1.9\"", "HD display"], bg=(222, 244, 232), ink=(20, 36, 32), acc=(255, 204, 64),
                cart=(236, 92, 84), flagc=(255, 204, 64), chipc=(255, 255, 255), h2c=(214, 70, 62), tagc=(20, 36, 32),
                cardacc=(214, 70, 62), tick=(214, 70, 62), bnc=(196, 56, 50), maxw=340, maxh=380, sink=55)),
    ("CH", dict(out="02_kodomo_lotion_powder", img=FL + "kodomo_lotion.png", tag="BABY CARE", head=["Goes on as lotion", "dries to soft powder"],
                title="Kodomo Baby Lotion Powder Extra Mild 180 ml", short="Kodomo Lotion Powder 180 ml",
                bn="শিশুর নরম ত্বকের যত্নে কোডোমো বেবি লোশন পাউডার",
                feats=["Lotion that dries to powder", "Dust free formula", "Helps prevent rash", "Extra mild, from 0+ months"],
                price=720, regular=880, chip=["0+", "months"], chip2=["180", "ml bottle"], bg=(255, 230, 238), ink=(52, 30, 56),
                acc=(226, 74, 128), tile=(196, 230, 250), btnc=(226, 74, 128), chipc=(120, 196, 240), chip2c=(255, 255, 255),
                h2c=(214, 62, 118), tagc=(214, 62, 118), cardacc=(214, 62, 118), tick=(214, 62, 118), bnc=(196, 50, 104), maxh=280, pdy=-14)),
    ("CG", dict(out="03_winter_flask_cart", tag="THERMAL FLASKS", head=["A cart full of flasks", "for hot winter tea"],
                title="316 Bottle 700 ml, Premium Tumbler 860 ml, Big Mac Cup 1000 ml", bn="শীতের সকালে গরম চায়ের ফ্লাস্ক বেছে নিন",
                feats=["Bottle: safety lock lid", "Tumbler: vacuum insulated", "316 steel bottle and cup", "Big Mac: handle and straw"],
                items=[dict(img=HQ + "17.png", name="Bottle 700 ml", price=800, regular=1100, mw=150, mh=360, sink=60, pillc=(255, 150, 80)),
                       dict(img=HQ + "16.png", name="Tumbler 860 ml", price=800, regular=1200, mw=260, mh=330, sink=60, pdx=-6, pillc=(190, 160, 240)),
                       dict(img=HQ + "15.png", name="Big Mac 1000 ml", price=1000, regular=1300, mw=200, mh=370, sink=60, pdx=-28, pillc=(150, 205, 245))],
                price=800, flag_label="FROM", bg=(255, 240, 204), ink=(36, 30, 24), acc=(255, 140, 70), cart=(28, 140, 136),
                flagc=(255, 140, 70), h2c=(22, 120, 116), tagc=(22, 120, 116), cardacc=(22, 120, 116), tick=(22, 120, 116),
                bnc=(18, 106, 102), bx0=140, bx1=820, basket_top=610, halo_r=270)),
    ("CH", dict(out="04_oraimo_spacebox", img=HQ + "01.png", tag="BLUETOOTH SPEAKER", head=["Lights on, bass up", "for winter night adda"],
                title="Oraimo SpaceBox Portable Bluetooth Speaker (Official)", short="Oraimo SpaceBox Speaker",
                bn="শীতের রাতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার",
                feats=["Personalized light show", "Thumping bass", "8W output, 45mm driver", "1800mAh battery"],
                price=1841, regular=2299, chip=["8W", "audio output"], chip2=["1800", "mAh battery"], bg=(32, 36, 82), ink=(14, 14, 30),
                acc=(255, 190, 70), tile=(52, 58, 120), body=(10, 10, 22), btnc=(255, 190, 70), chipc=(255, 190, 70),
                chip2c=(140, 220, 210), h1c=(255, 255, 255), h2c=(255, 190, 70), tagc=(255, 190, 70), cardacc=(90, 80, 200),
                tick=(90, 80, 200), bnc=(80, 66, 190), maxw=370, maxh=230, pdy=-8, blob=(48, 54, 112))),
    ("CG", dict(out="05_silent_alarm_clock", img=HQ + "07.png", tag="ALARM CLOCK", head=["No ticking at night", "just quiet sleep"],
                title="Silent Alarm Clock", bn="টিকটিক শব্দ ছাড়া শান্ত ঘুমের অ্যালার্ম ঘড়ি",
                feats=["Silent, non ticking", "Precise quartz movement", "Classic, elegant design", "Accurate timekeeping"],
                price=500, regular=800, chip=["Silent", "no ticking"], bg=(234, 226, 255), ink=(34, 24, 60), acc=(255, 212, 100),
                cart=(122, 92, 206), flagc=(255, 212, 100), chipc=(255, 255, 255), h2c=(108, 76, 196), tagc=(34, 24, 60),
                cardacc=(108, 76, 196), tick=(108, 76, 196), bnc=(96, 64, 184), maxw=360, maxh=380, sink=50)),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
