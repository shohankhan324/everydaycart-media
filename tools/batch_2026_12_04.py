"""Everyday Cart daily batch, 4 Dec 2026. NEW style set 29 (render_styles29: BG winter knit poster, BH bubble cluster poster).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles29 import TEMPLATES29 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-04")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BG", dict(out="01_colmi_p81_watch", img=HQ + "09.png", tag="CALLING SMART WATCH", head=["Cold morning walk?", "Calls on your wrist"],
                title="COLMI P81 Calling Smartwatch", bn="শীতের সকালের হাঁটায় কল ধরুন স্মার্ট ওয়াচেই",
                feats=["1.9 inch HD display", "Bluetooth calling", "100+ sports modes", "IP68 water resistant"],
                specs=[("Display", "1.9 inch HD"), ("Calls", "Bluetooth calling"), ("Sports", "100+ modes"), ("Water", "IP68")],
                price=1350, regular=1540, maxh=440, maxw=400,
                bg=(30, 46, 92), band=(250, 242, 226), acc=(244, 186, 60), m1=(30, 46, 92), m2=(226, 92, 70),
                disc=(58, 78, 128), pricec=(30, 46, 92), stitch=(226, 92, 70), h2c=(244, 186, 60),
                bnc=(30, 46, 92), tick=(226, 92, 70), cardacc=(226, 92, 70))),
    ("BH", dict(out="02_baby_toilet_seat", img=HQ + "28.png", tag="POTTY TRAINING", head=["Potty training", "without the fear"],
                title="Soft Cushioned Baby Toilet Seat Reducer with Handles", bn="বাচ্চার পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট",
                feats=["Soft cushioned seat", "Secure handles", "Splash guard", "For 18 months+"],
                bubbles=[("Soft", "cushion seat"), ("Handles", "to hold on"), ("Splash", "guard")],
                price=800, regular=1000, maxw=430, maxh=380, dy=10,
                bg=(206, 238, 226), ink=(28, 40, 56), acc=(236, 88, 128), disc=(255, 255, 255),
                bcols=[(255, 214, 96), (186, 170, 250), (255, 176, 150)], confetti=[(255, 255, 255), (120, 180, 160)],
                h2c=(214, 64, 108), bnc=(200, 56, 100), tick=(236, 88, 128), cardacc=(236, 88, 128))),
    ("BG", dict(out="03_winter_flask_trio", tag="WINTER FLASKS", head=["Hot tea all day,", "pick your flask"],
                title="Thermal Bottle 700 ml, Big Mac Cup 1000 ml, Premium Tumbler 860 ml", bn="শীতে গরম চা কফির জন্য পছন্দের ফ্লাস্ক বেছে নিন",
                feats=["700 ml, 1000 ml, 860 ml", "Handle and straw", "Safety lock lid bottle", "From Tk 800"],
                items=[dict(img=HQ + "17.png", name="Thermal Bottle 700 ml", price=800, regular=1100, mh=380, mw=170),
                       dict(img=HQ + "15.png", name="Big Mac Cup 1000 ml", price=1000, regular=1300, mh=400, mw=250),
                       dict(img=HQ + "16.png", name="Tumbler 860 ml", price=800, regular=1200, mh=360, mw=290)],
                bg=(120, 52, 40), band=(252, 240, 222), acc=(255, 196, 120), m1=(120, 52, 40), m2=(40, 120, 120),
                disc=(146, 76, 62), pricec=(160, 60, 40), stitch=(40, 120, 120), h2c=(255, 196, 120),
                bnc=(150, 56, 36), tick=(40, 120, 120), cardacc=(40, 120, 120))),
    ("BH", dict(out="04_awei_t88_earbuds", img=HQ + "11.png", tag="WIRELESS EARBUDS", head=["Earbuds under", "Tk 1,000? Yes"],
                title="Awei T88 Wireless Earbuds, Black", bn="কম দামে ভালো ইয়ারবাড খুঁজছেন?",
                feats=["ANC support", "IPX6 water resistant", "Bluetooth 5.4", "1 hour fast charging"],
                bubbles=[("ANC", "support"), ("IPX6", "water resistant"), ("BT 5.4", "touch control")],
                price=990, regular=1450, maxw=420, maxh=400,
                bg=(40, 32, 96), ink=(18, 16, 40), acc=(255, 214, 70), disc=(236, 232, 255),
                bcols=[(186, 240, 90), (255, 120, 170), (110, 220, 250)], confetti=[(255, 214, 70), (120, 110, 200)],
                h2c=(186, 240, 90), bnc=(70, 50, 170), tick=(70, 50, 170), cardacc=(70, 50, 170))),
    ("BG", dict(out="05_elephant_plush", img=HQ + "25.png", tag="SOFT TOY GIFT", head=["Cosy winter hugs,", "18 inches of soft"],
                title="617 Elephant Plush Soft Toy (18 inch)", bn="ছোট্ট সোনার জন্য নরম তুলতুলে হাতির সফট টয়",
                feats=["18 inch size", "Super soft", "Huggable", "Sweet gift idea"],
                specs=[("Size", "18 inch"), ("Feel", "Super soft"), ("Best for", "Kids and loved ones")],
                plabel="GIFT PRICE", price=750, regular=1100, maxh=450, maxw=400,
                bg=(92, 50, 110), band=(255, 238, 244), acc=(255, 160, 196), m1=(92, 50, 110), m2=(110, 190, 200),
                disc=(118, 76, 138), pricec=(92, 50, 110), stitch=(230, 100, 150), h2c=(255, 160, 196),
                bnc=(120, 50, 130), tick=(230, 100, 150), cardacc=(230, 100, 150))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
