"""Everyday Cart daily batch, 12 Dec 2026. NEW style set 37 (render_styles37: BW fairy lights night poster, BX honeycomb poster).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles37 import TEMPLATES37 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-12")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BW", dict(out="01_proove_intro_pro", img=HQ + "03.png", tag="WIRELESS EARBUDS", head=["Check the charge", "right on the case"],
                title="Proove Intro Pro (APP) Black TWS (Official)", bn="ইয়ারবাডের চার্জ দেখুন কেসের ডিসপ্লেতেই",
                feats=["Transparent ENC for clear calls", "13mm driver, powerful sound", "Bluetooth 5.4, touch control", "Up to 6 hours playback"],
                price=2300, chip=["LED", "display case"], R=255, dcx=400, maxw=400, maxh=420,
                bg=(20, 26, 62), ink=(12, 14, 34), acc=(255, 206, 84), h1c=(255, 255, 255), h2c=(255, 206, 84), tagc=(255, 206, 84),
                ring=(120, 140, 255), pricec=(240, 90, 110), pry=500, prx=884, chipc=(110, 210, 190), seed=3,
                cardacc=(40, 56, 140), tick=(40, 56, 140), bnc=(40, 56, 140))),
    ("BX", dict(out="02_kodomo_baby_care", tag="BABY CARE", head=["Gentle care for little", "ones, from Tk 200"],
                title="Kodomo Baby Lotion Powder, Toothpaste and Toothbrush", bn="শিশুর যত্নে কোডোমো লোশন পাউডার টুথপেস্ট ও টুথব্রাশ",
                feats=["Lotion powder: dust free", "Toothpaste: sugar free, xylitol", "Brush: soft, gentle bristles", "Brush: for 0.5 to 3 years"],
                hr=198, hdy=62,
                items=[dict(img=FL + "kodomo_lotion.png", name="Lotion Powder 180 ml", price=720, regular=880, rim=(90, 170, 235), mw=200, mh=225, pdy=6),
                       dict(img=FL + "kodomo_paste.png", name="Kodomo Toothpaste", price=280, regular=400, rim=(255, 150, 60), mw=318, mh=200, pdy=24),
                       dict(img=FL + "kodomo_brush.png", name="Kodomo Toothbrush", price=200, regular=400, rim=(240, 110, 150), mw=250, mh=212, pdy=10)],
                bg=(198, 236, 222), ink=(26, 48, 56), acc=(20, 130, 110), h1c=(26, 48, 56), h2c=(20, 130, 110), tagc=(26, 48, 56),
                confetti=[(1010, 300, 22, (255, 150, 60)), (70, 860, 18, (90, 170, 235)), (1000, 860, 26, (240, 110, 150))],
                cardacc=(20, 130, 110), tick=(20, 130, 110), bnc=(20, 120, 100))),
    ("BX", dict(out="03_premium_thermal_bottle", img=HQ + "18.png", tag="THERMAL BOTTLE", head=["Sip easy all winter:", "600 ml with a straw"],
                title="Premium Thermal Water Bottle (600 ml)", bn="শীতে সাথে রাখুন স্ট্র সহ থার্মাল ফ্লাস্ক",
                feats=["600 ml capacity", "Leak proof flip top lid", "Built in straw", "Comfortable side handle"],
                price=800, regular=1250, chip=["600 ml", "capacity"], hr=322, hcy=582, maxw=390, maxh=470, pry=420, qy=760,
                bg=(178, 214, 248), ink=(22, 34, 66), acc=(236, 92, 78), h1c=(22, 34, 66), h2c=(214, 70, 60), tagc=(22, 34, 66),
                rim=(236, 92, 78), face=(255, 248, 238), pricec=(22, 34, 66), chipc=(255, 206, 84),
                confetti=[(1010, 920, 22, (236, 92, 78)), (60, 940, 16, (255, 206, 84))],
                cardacc=(40, 80, 160), tick=(40, 80, 160), bnc=(40, 80, 160))),
    ("BW", dict(out="04_oraimo_spacebox", img=HQ + "01.png", tag="BLUETOOTH SPEAKER", head=["Light up winter nights", "with your playlist"],
                title="Oraimo SpaceBox Portable Bluetooth Speaker (Official)", bn="শীতের রাতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার",
                feats=["Personalized light show", "Thumping bass", "8W output, 45mm driver", "1800mAh battery"],
                price=1841, regular=2299, chip=["8W", "output"], R=250, dcx=410, maxw=480, maxh=340,
                bg=(46, 26, 82), ink=(20, 12, 40), acc=(255, 140, 190), h1c=(255, 255, 255), h2c=(255, 160, 200), tagc=(255, 160, 200),
                ring=(200, 120, 255), pricec=(255, 206, 84), pry=500, prx=884, chipc=(110, 210, 190), seed=9,
                cardacc=(90, 50, 160), tick=(90, 50, 160), bnc=(90, 50, 160))),
    ("BW", dict(out="05_home_helpers", tag="HOME HELPERS", head=["Small home helpers", "from Tk 200"],
                title="Steel Water Pot, Silent Alarm Clock, Cleaning Gloves", bn="ঘরের কাজে দরকারি তিনটি জিনিস এক জায়গায়",
                feats=["Pot: double wall insulated", "Pot: leak proof lid", "Clock: silent, non ticking", "Gloves: waterproof soft rubber"],
                R=150, dcy=590,
                items=[dict(img=HQ + "32.png", name="Steel Water Pot", price=1000, regular=1400, ring=(255, 255, 255), pillc=(140, 190, 255)),
                       dict(img=HQ + "07.png", name="Silent Alarm Clock", price=500, regular=800, ring=(255, 255, 255), pillc=(255, 206, 84)),
                       dict(img=HQ + "29.png", name="Cleaning Gloves", price=200, regular=400, ring=(255, 255, 255), pillc=(255, 140, 170))],
                bg=(16, 62, 70), ink=(8, 30, 34), acc=(255, 206, 84), h1c=(255, 255, 255), h2c=(255, 206, 84), tagc=(255, 206, 84),
                seed=12, cardacc=(16, 100, 110), tick=(16, 100, 110), bnc=(16, 100, 110))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
