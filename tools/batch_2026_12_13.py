"""Everyday Cart daily batch, 13 Dec 2026. NEW style set 38 (render_styles38: BY terrazzo tile poster, BZ city map pin poster).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles38 import TEMPLATES38 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-13")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BZ", dict(out="01_colmi_p81_watch", img=HQ + "09.png", tag="CALLING SMART WATCH", head=["Out in the city?", "Take calls on your wrist"],
                title="COLMI P81 Calling Smartwatch", bn="ফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে",
                feats=["Bluetooth calling", "1.9 inch HD display", "100+ sports modes", "IP68 water resistance"],
                price=1350, regular=1540, chip=["IP68", "water resistant"],
                band=(24, 40, 84), h2c=(255, 206, 84), tagc=(255, 206, 84), pinc=(236, 84, 64), pricec=(255, 206, 84),
                chipc=(24, 40, 84), route=(24, 40, 84), cardacc=(24, 40, 84), tick=(24, 40, 84), bnc=(24, 40, 84))),
    ("BY", dict(out="02_baby_toilet_seat", img=HQ + "28.png", tag="POTTY TRAINING", head=["Big kid potty time:", "soft seat, secure handles"],
                title="Soft Cushioned Baby Toilet Seat Reducer with Handles", bn="পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট",
                feats=["Soft cushioned seat", "Secure handles to hold on", "Splash guard", "Waterproof, easy to clean"],
                price=800, regular=1000, chip=["18M+", "age"],
                bg=(253, 228, 222), ink=(36, 30, 52), acc=(226, 84, 130), h1c=(36, 30, 52), h2c=(214, 70, 120), tagc=(36, 30, 52),
                rim=(120, 180, 240), pricec=(240, 110, 150), chipc=(255, 206, 84), seed=21,
                cardacc=(214, 70, 120), tick=(214, 70, 120), bnc=(200, 60, 110))),
    ("BY", dict(out="03_winter_flask_tiles", tag="WINTER FLASKS", head=["Hot tea all day:", "three winter flasks"],
                title="316 Bottle 700 ml, Premium Tumbler 860 ml, Big Mac Cup 1000 ml", bn="শীতে গরম চায়ের জন্য পছন্দের ফ্লাস্ক বেছে নিন",
                feats=["316 stainless steel bottle and cup", "Tumbler: reusable straw", "Big Mac cup: handle and straw", "Bottle: safety lock lid"],
                items=[dict(img=HQ + "17.png", name="Bottle 700 ml", price=800, regular=1100, rim=(255, 196, 70), mw=190, mh=440),
                       dict(img=HQ + "16.png", name="Tumbler 860 ml", price=800, regular=1200, rim=(110, 200, 190), mw=250, mh=420),
                       dict(img=HQ + "15.png", name="Big Mac Cup 1000 ml", price=1000, regular=1300, rim=(250, 150, 120), mw=250, mh=430)],
                bg=(150, 66, 44), ink=(36, 22, 18), acc=(255, 206, 84), h1c=(255, 255, 255), h2c=(255, 206, 84), tagc=(255, 206, 84),
                chips=[(255, 206, 84), (255, 240, 220), (110, 200, 190), (250, 150, 120)], chipamt=.38, seed=33,
                cardacc=(150, 66, 44), tick=(150, 66, 44), bnc=(150, 66, 44))),
    ("BZ", dict(out="04_awei_t88_earbuds", img=HQ + "11.png", tag="WIRELESS EARBUDS", head=["Under Tk 1,000 earbuds", "for every city ride"],
                title="Awei T88 Wireless Earbuds, Black", bn="মাত্র ৯৯০ টাকায় ওয়্যারলেস ইয়ারবাড",
                feats=["ANC support", "10mm driver unit", "IPX6 water resistant", "Bluetooth 5.4, touch control"],
                price=990, regular=1450, chip=["IPX6", "water resistant"],
                land=(40, 44, 58), street=(78, 84, 104), casing=(30, 33, 44), park=(44, 70, 62), water=(40, 64, 104),
                dash=(150, 140, 90), ink=(14, 14, 20), band=(18, 18, 24), h2c=(190, 230, 60), tagc=(190, 230, 60),
                pinc=(190, 230, 60), pricec=(255, 100, 160), chipc=(255, 100, 160), route=(255, 255, 255),
                compass_bg=(255, 255, 255), cardacc=(60, 64, 90), tick=(60, 64, 90), bnc=(60, 64, 90))),
    ("BY", dict(out="05_elephant_plush", img=HQ + "25.png", tag="SOFT TOY GIFT", head=["A soft hug that", "says it for you"],
                title="617 Elephant Plush Soft Toy (18 inch)", bn="প্রিয় ছোট্ট মানুষের জন্য নরম তুলতুলে হাতির সফট টয়",
                feats=["18 inch size", "Super soft and huggable", "Sweet gift for kids"],
                price=750, regular=1100, chip=["18 inch", "size"],
                bg=(255, 238, 190), ink=(40, 32, 60), acc=(120, 90, 200), h1c=(40, 32, 60), h2c=(120, 90, 200), tagc=(40, 32, 60),
                rim=(180, 150, 230), pricec=(110, 170, 240), chipc=(240, 110, 150), seed=55,
                cardacc=(120, 90, 200), tick=(120, 90, 200), bnc=(110, 80, 190))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
