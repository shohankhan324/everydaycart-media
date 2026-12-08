"""Everyday Cart daily batch, 8 Dec 2026. NEW style set 33 (render_styles33: BO rickshaw art panel, BP retro rainbow arches).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles33 import TEMPLATES33 as T, RED, YEL, GRN, PNK, BLU
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-08")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BP", dict(out="01_colmi_p81_watch", img=HQ + "09.png", tag="CALLING SMART WATCH", head=["Calls on your wrist,", "phone stays in pocket"],
                title="COLMI P81 Calling Smartwatch", bn="ফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে",
                feats=["Bluetooth calling", "1.9 inch HD display", "100+ sports modes", "IP68 water resistance"],
                price=1350, regular=1540, chip=["1.9 inch", "HD display"], dark=True,
                bg=(28, 34, 78), ink=(20, 22, 44), acc=(255, 210, 90), h1c=(255, 255, 255), h2c=(255, 210, 90), tagc=(255, 210, 90),
                bands=[(240, 96, 72), (255, 150, 60), (255, 210, 90), (130, 210, 180)], innerc=(46, 56, 112),
                badge=(255, 210, 90), stripe=(200, 60, 50), sparkc=(255, 210, 90), chipc=(255, 255, 255),
                maxw=440, maxh=500, pcy=716, bnc=(40, 60, 150), tick=(40, 60, 150), cardacc=(40, 60, 150))),
    ("BO", dict(out="02_kodomo_baby_care", tag="BABY CARE", head=["Gentle care for", "little ones"],
                title="Kodomo Baby Lotion Powder, Toothpaste and Toothbrush", bn="শিশুর যত্নে কোডোমো লোশন পাউডার টুথপেস্ট আর টুথব্রাশ",
                feats=["Extra mild lotion powder", "Sugar free kids toothpaste", "Soft bristle toothbrush", "Order online or inbox"],
                items=[dict(img=FL + "kodomo_lotion.png", name="Lotion Powder", sub="Extra mild, 180 ml", price=720, regular=880, disc=(214, 238, 252)),
                       dict(img=FL + "kodomo_paste.png", name="Kids Toothpaste", sub="Sugar free, orange", price=280, regular=400, ang=62, mw=280, mh=280, disc=(255, 226, 214)),
                       dict(img=FL + "kodomo_brush.png", name="Kids Toothbrush", sub="Soft bristles", price=200, regular=400, ang=-18, mh=260, disc=(214, 240, 222))],
                borders=[BLU, RED, GRN], bg=(232, 86, 140), acc=YEL, ink=(36, 24, 48), h2c=(255, 236, 150),
                flowers=[(YEL, RED, WHITE := (255, 255, 255)), (WHITE, (255, 170, 60), RED)], leaf=(30, 140, 90),
                bnc=(200, 50, 110), tick=(220, 70, 130), cardacc=(220, 70, 130))),
    ("BP", dict(out="03_premium_thermal_tumbler", img=HQ + "16.png", tag="THERMAL TUMBLER", head=["Big winter sips,", "860 ml with a straw"],
                title="Premium Thermal Tumbler 860 ml", bn="শীতের চা কফির জন্য ৮৬০ মিলি থার্মাল টাম্বলার",
                feats=["Double wall vacuum insulation", "Reusable straw included", "Leak resistant lid", "Comfortable side handle"],
                price=800, regular=1200, chip=["860 ml", "capacity"],
                bg=(255, 238, 220), ink=(36, 26, 52), acc=(110, 80, 190), h2c=(110, 80, 190), tagc=(110, 80, 190),
                bands=[(110, 80, 190), (176, 156, 236), (245, 120, 100), (255, 205, 100)], innerc=(255, 250, 242),
                badge=(110, 80, 190), stripe=(255, 205, 100), sparkc=(245, 120, 100), chipc=(255, 205, 100),
                maxw=470, maxh=540, pcy=712, bnc=(110, 80, 190), tick=(110, 80, 190), cardacc=(110, 80, 190))),
    ("BO", dict(out="04_awei_t88_earbuds", img=HQ + "11.png", tag="WIRELESS EARBUDS", head=["Budget earbuds,", "big on features"],
                title="Awei T88 Wireless Earbuds, Black", bn="কম দামে ভালো ইয়ারবাড এখন মাত্র ৯৯০ টাকায়",
                feats=["ANC support", "IPX6 water resistant", "Bluetooth 5.4, touch control", "1 hour fast charging"],
                price=990, regular=1450, chip=["ANC", "support"], maxh=420, maxw=380,
                bg=(14, 96, 100), acc=YEL, ink=(18, 26, 34), border=RED, scallop=YEL, inner=(255, 246, 226),
                petal=PNK, face=(255, 255, 255), chipc=YEL, h2c=YEL,
                flowers=[(PNK, YEL, RED), (YEL, RED, (255, 255, 255))], leaf=(40, 170, 100),
                bnc=(14, 96, 100), tick=(14, 96, 100), cardacc=(14, 96, 100))),
    ("BP", dict(out="05_forkan_trolley_luggage", img=HQ + "05.png", tag="TROLLEY LUGGAGE", head=["Winter tour ready,", "pack in style"],
                title="FORKAN Premium Hard Shell Trolley Luggage", bn="শীতের ট্যুরে মজবুত ট্রলি ব্যাগ সাথে নিন",
                feats=["Durable hard shell body", "Smooth 360° spinner wheels", "Spacious and lightweight", "20 and 24 inch sizes"],
                price=4000, regular=5500, plabel="FROM", chip=["360°", "spinner wheels"],
                bg=(198, 228, 248), ink=(20, 34, 64), acc=(250, 130, 60), h2c=(30, 70, 150), tagc=(30, 70, 150),
                bands=[(30, 70, 150), (250, 130, 60), (255, 205, 90), (255, 255, 255)], innerc=(235, 246, 255),
                badge=(30, 70, 150), stripe=(255, 205, 90), sparkc=(250, 130, 60), chipc=(255, 205, 90),
                maxw=380, maxh=560, pcy=706, bnc=(30, 70, 150), tick=(30, 70, 150), cardacc=(30, 70, 150))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
