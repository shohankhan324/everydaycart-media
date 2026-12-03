"""Everyday Cart daily batch, 3 Dec 2026. NEW style set 28 (render_styles28: BE retro TV poster, BF product facts label).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles28 import TEMPLATES28 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-03")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BE", dict(out="01_proove_intro_pro", img=HQ + "03.png", tag="WIRELESS EARBUDS", head=["Battery check?", "It's on the case"],
                title="Proove Intro Pro (APP) Black TWS (Official)", bn="ইয়ারবাডের চার্জ দেখুন কেসের ডিসপ্লেতেই",
                feats=["13mm driver", "Transparent ENC", "Bluetooth 5.4", "LED display case"],
                specs=[("Calls", "Transparent ENC"), ("Bluetooth", "Version 5.4"), ("Case", "LED display")],
                price=2300, maxh=400, maxw=420,
                bg=(252, 214, 84), ink=(28, 26, 36), acc=(226, 72, 52), tv=(226, 72, 52), screen=(206, 232, 248),
                disc=(240, 248, 255), bnc=(190, 50, 36), tick=(190, 50, 36), cardacc=(190, 50, 36))),
    ("BF", dict(out="02_kodomo_baby_care", tag="BABY CARE", head=["Gentle care,", "every single day"],
                title="Kodomo Baby Lotion Powder, Toothpaste and Toothbrush", bn="বেবি কেয়ারে কোডোমো লোশন পাউডার টুথপেস্ট আর ব্রাশ",
                feats=["Extra mild 180 ml", "Sugar free toothpaste", "Soft bristles", "From Tk 200"],
                label_title="Baby Care Facts", label_sub="Kodomo, for little ones",
                items=[dict(img=FL + "kodomo_lotion.png", name="Lotion Powder 180 ml", sub="Extra mild, 0+ months", price=720, regular=880,
                            x=-62, y=-30, mw=200, mh=340, pc=(40, 120, 200)),
                       dict(img=FL + "kodomo_brush.png", name="Kids Toothbrush", sub="Soft bristles, 0.5 to 3 years", price=200, regular=400,
                            x=110, y=-40, mw=170, mh=300, pc=(40, 150, 90)),
                       dict(img=FL + "kodomo_paste.png", name="Kids Toothpaste", sub="Orange cream, sugar free", price=280, regular=400,
                            x=10, y=150, mw=380, mh=120, ang=4, pc=(232, 80, 50))],
                bg=(186, 222, 250), ink=(24, 30, 60), acc=(236, 76, 130), disc=(255, 255, 255), ring=(24, 30, 60),
                bnc=(200, 50, 110), tick=(200, 50, 110), cardacc=(200, 50, 110))),
    ("BE", dict(out="03_smart_led_bottle", img=HQ + "19.png", tag="SMART FLASK", head=["Hot tea?", "Check the lid first"],
                title="Smart LED Temperature Bottle (500 ml)", bn="ঢাকনাতেই তাপমাত্রা দেখায় এই স্মার্ট ফ্লাস্ক",
                feats=["LED temperature lid", "Double wall", "500 ml steel", "Black and White"],
                specs=[("Lid", "LED temperature"), ("Body", "Double wall steel"), ("Colours", "Black, White")],
                price=350, regular=700, maxh=430, maxw=360,
                bg=(14, 76, 84), ink=(18, 26, 30), acc=(255, 140, 70), tv=(150, 224, 198), screen=(255, 238, 214),
                disc=(255, 250, 242), lcd=(255, 160, 90), knob=(255, 238, 214),
                bnc=(14, 100, 108), tick=(14, 100, 108), cardacc=(14, 100, 108))),
    ("BF", dict(out="04_oraimo_spacebox", img=HQ + "01.png", tag="BLUETOOTH SPEAKER", head=["Winter adda,", "lights and bass on"],
                title="Oraimo SpaceBox Portable Bluetooth Speaker (Official)", bn="শীতের রাতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার",
                feats=["Light show", "Thumping bass", "8W output", "1800mAh battery"],
                label_sub="Oraimo SpaceBox (Official)",
                specs=[("Light", "Personalized show"), ("Sound", "Thumping bass"), ("Output", "8W"), ("Driver", "45mm"), ("Battery", "1800mAh")],
                price=1841, regular=2299, maxw=420, maxh=290, ang=8,
                bg=(64, 38, 128), ink=(22, 18, 40), acc=(120, 60, 220), disc=(214, 200, 250), ring=(200, 240, 80),
                bnc=(100, 50, 190), tick=(100, 50, 190), cardacc=(100, 50, 190), h2c=(200, 240, 80))),
    ("BE", dict(out="05_silent_alarm_clock", img=HQ + "07.png", tag="ALARM CLOCK", head=["Silent nights,", "no tick tock"],
                title="Silent Alarm Clock", bn="টিকটিক শব্দহীন অ্যালার্ম ঘড়িতে শান্তির ঘুম",
                feats=["Non ticking", "Quartz movement", "Twin bell design", "Bedside decor"],
                specs=[("Sound", "Non ticking"), ("Movement", "Precise quartz"), ("Design", "Classic twin bell")],
                price=500, regular=800, onair="GOOD NIGHT", maxh=420, maxw=360,
                bg=(24, 30, 68), ink=(16, 18, 36), acc=(255, 200, 70), tv=(255, 186, 150), screen=(226, 218, 250),
                disc=(246, 242, 255), lcd=(255, 210, 90), dot=(255, 200, 70), h2c=(255, 200, 70),
                bnc=(60, 60, 140), tick=(60, 60, 140), cardacc=(60, 60, 140))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
