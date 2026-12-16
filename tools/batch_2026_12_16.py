"""Everyday Cart daily batch, 16 Dec 2026. NEW style set 41 (render_styles41: CE gingham picnic poster, CF dial gauge
poster). 5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles41 import TEMPLATES41 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-16")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("CF", dict(out="01_proove_intro_pro", img=HQ + "03.png", tag="WIRELESS EARBUDS", head=["Battery low or full?", "the case shows the charge"],
                title="Proove Intro Pro (APP) Black TWS (Official)", bn="ইয়ারবাডের চার্জ দেখুন কেসের ডিসপ্লেতেই",
                feats=["LED display charging case", "Transparent ENC for clear calls", "13mm driver, powerful sound", "Bluetooth 5.4, touch control"],
                price=2300, chip=["LED", "display case"], bg=(214, 236, 255), ink=(18, 26, 56), acc=(46, 96, 230),
                arc=(46, 96, 230), tabc=(255, 206, 70), chipc=(255, 255, 255), face=(255, 255, 255), h2c=(46, 96, 230),
                tagc=(18, 26, 56), cardacc=(46, 96, 230), tick=(46, 96, 230), bnc=(36, 80, 200), sweep=250)),
    ("CE", dict(out="02_baby_care_basics", tag="BABY CARE", head=["Baby care basics", "on one picnic cloth"],
                title="10 Pc Baby Care Kit, Kodomo Toothpaste, Kodomo Toothbrush", bn="নতুন বাবুর যত্নে বেবি কেয়ার কিট আর কোডোমো টুথপেস্ট",
                feats=["Kit: nail care tools, hair brush and comb", "Kit: thermometer and nasal aspirator", "Toothpaste: sugar free, with xylitol", "Toothbrush: soft bristles, 0.5 to 3 years"],
                items=[dict(img=FL + "baby_kit_stack.png", name="10 Pc Care Kit", price=480, regular=650, mw=270, mh=360, pillc=(255, 150, 180)),
                       dict(img=FL + "kodomo_paste.png", name="Kodomo Toothpaste", price=280, regular=400, mw=290, mh=230, pdy=0, pillc=(255, 206, 90)),
                       dict(img=FL + "kodomo_brush.png", name="Kodomo Toothbrush", price=200, regular=400, mw=250, mh=330, pillc=(120, 200, 240))],
                price=200, bg=(255, 232, 240), ink=(52, 32, 60), check=(120, 190, 240), h2c=(220, 80, 130), tagc=(220, 80, 130),
                flags=[(255, 150, 180), (255, 206, 90), (120, 200, 240), (150, 210, 170)], cardacc=(220, 80, 130), tick=(220, 80, 130), bnc=(200, 60, 120))),
    ("CF", dict(out="03_insulated_lunch_box", img=HQ + "26.png", tag="INSULATED LUNCH BOX", head=["Winter office lunch?", "keep it hot till noon"],
                title="Premium 3 Layer Stainless Steel Insulated Lunch Box", bn="শীতের দুপুরে অফিসে গরম খাবারের লাঞ্চ বক্স",
                feats=["Keeps meals hot or cold up to 12 hours", "2.6L large capacity", "Food grade stainless steel interior", "Leak proof, easy carry handle"],
                price=3000, regular=4500, chip=["2.6L", "capacity"], bg=(255, 226, 206), ink=(44, 26, 20), acc=(226, 84, 40),
                arc=(226, 84, 40), tabc=(30, 110, 110), chipc=(255, 206, 90), h2c=(210, 70, 30), tagc=(44, 26, 20),
                cardacc=(30, 110, 110), tick=(30, 110, 110), bnc=(24, 100, 100), sweep=200, maxw=380, maxh=380)),
    ("CE", dict(out="04_oraimo_necklace_lite", img=HQ + "04.png", tag="WIRELESS NECKBAND", head=["Music from breakfast", "to bedtime: up to 30 hours"],
                title="Oraimo Necklace Lite ENC Wireless Neckband (Official)", bn="সারাদিন গান শুনুন ওরাইমো নেকব্যান্ডে",
                feats=["Up to 30 hours playtime", "ENC noise cancellation in calls", "Dual device connectivity", "Call vibration alert, 220mAh battery"],
                price=1300, regular=1485, chip=["30H", "playtime"], bg=(222, 246, 232), ink=(16, 44, 36), check=(40, 150, 110),
                bannerc=(255, 206, 70), chipc=(40, 150, 110), h2c=(30, 130, 95), tagc=(16, 44, 36), plate=(255, 255, 255),
                cardacc=(30, 130, 95), tick=(30, 130, 95), bnc=(24, 110, 80), maxw=440, maxh=440)),
    ("CF", dict(out="05_big_teddy_bear", img=HQ + "06.png", tag="SOFT TOY GIFT", head=["Gift a big soft hug", "on a cold winter night"],
                title="22\" Big Teddy Bear", bn="শীতের রাতে প্রিয়জনকে দিন বড় টেডি বিয়ার",
                feats=["22 inch big size", "Super soft premium plush", "For cuddling and decorating", "A lovely gift for special occasions"],
                price=1150, regular=2000, chip=["22\"", "big size"], bg=(46, 34, 86), ink=(18, 12, 40), acc=(255, 150, 190),
                arc=(255, 150, 190), tabc=(255, 214, 110), chipc=(255, 150, 190), face=(255, 246, 236), rim=(120, 96, 190),
                h1c=(255, 255, 255), h2c=(255, 170, 205), tagc=(255, 150, 190), cardacc=(120, 80, 190), tick=(120, 80, 190),
                bnc=(110, 70, 180), sweep=270)),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
