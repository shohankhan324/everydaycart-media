"""Everyday Cart daily batch, 2 Dec 2026. NEW style set 27 (render_styles27: BC big number poster, BD hanging tags poster).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ
from render_styles27 import TEMPLATES27 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-02")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BC", dict(out="01_oraimo_watch_5_lite", img=HQ + "02.png", tag="SMART WATCH", head=["Take calls", "from your wrist"],
                title="Oraimo Watch 5 Lite Smart Watch (Official)", bn="ফোন পকেটেই থাকুক কল ধরুন স্মার্ট ওয়াচে",
                feats=['2.01" HD display', "HD voice calls", "IP68", "Up to 7 days battery"],
                specs=[("Display", '2.01" HD'), ("Sports", "105+ sports modes"), ("Battery", "Up to 7 days")],
                price=1650, regular=1870, maxw=330, maxh=390,
                bg=(18, 30, 64), ink=(20, 26, 48), acc=(255, 196, 64), numc=(70, 110, 220), disc=(236, 240, 255), disc_r=185, disc_dy=180,
                bnc=(36, 60, 150), tick=(36, 60, 150), cardacc=(36, 60, 150))),
    ("BD", dict(out="02_minitree_baby_bottles", tag="BABY FEEDING", head=["First bottles,", "first sips"],
                title="Minitree Baby Bottles and Duckbill Mumpot", bn="ছোট্ট সোনার জন্য মিনিট্রি বেবি ফিডার আর মাম্পট",
                feats=["BPA free Tritan bottle", "Easy grip handles", "Soft duckbill spout", "From Tk 400"],
                items=[dict(img=HQ + "08.png", name="Tritan Bottle", sub="7 oz, 3+ months", price=450, regular=650,
                            disc=(255, 214, 226), pc=(236, 82, 132)),
                       dict(img=HQ + "22.png", name="Feeding Bottle", sub="120 ml, 6+ months", price=450, regular=600,
                            disc=(222, 236, 205), pc=(70, 150, 90)),
                       dict(img=HQ + "20.png", name="Duckbill Mumpot", sub="280 ml, 3+ months", price=400, regular=550,
                            disc=(206, 236, 244), pc=(40, 140, 190))],
                bg=(120, 190, 236), ink=(34, 30, 60), acc=(255, 120, 160), h2c=(34, 40, 110), stringc=(255, 255, 255),
                confetti=[(170, 216, 246), (255, 236, 150), (255, 190, 210)],
                bnc=(200, 60, 110), tick=(200, 60, 110), cardacc=(200, 60, 110))),
    ("BC", dict(out="03_massage_gun", img=HQ + "31.png", tag="RELAX AT HOME", head=["Long day?", "Relax at home"],
                title="Portable Rechargeable Massage Gun", bn="লম্বা দিনের পর ঘরেই ম্যাসাজ গানে আরাম",
                feats=["4 massage heads", "Quiet motor", "Lightweight", "Rechargeable"],
                specs=[("Heads", "4 interchangeable"), ("Motor", "Powerful yet quiet"), ("Carry", "Rechargeable, portable")],
                price=850, regular=1200, maxw=460, maxh=380, ang=-6,
                bg=(255, 232, 200), ink=(30, 26, 36), acc=(232, 84, 44), numc=(255, 150, 96),
                bnc=(200, 70, 30), tick=(200, 70, 30), cardacc=(200, 70, 30))),
    ("BD", dict(out="04_big_teddy_bear", img=HQ + "06.png", tag="GIFT", head=["Send a big,", "soft hug"],
                title='22" Big Teddy Bear', bn="প্রিয়জনের জন্য বড় টেডি বিয়ার উপহার",
                feats=["22 inch big size", "Super soft plush", "Great for cuddling", "A lovely gift"],
                specs=[("", "22 inch big size"), ("", "Super soft plush"), ("", "Cuddle or decorate")],
                price=1150, regular=2000, name_box='22" Big Teddy Bear', ptag_sub="22 INCH", maxh=470,
                bg=(150, 40, 70), ink=(50, 24, 34), acc=(255, 196, 120), h2c=(255, 196, 120), ptagc=(255, 196, 120),
                disc=(255, 226, 232), confetti=[(186, 76, 104), (255, 196, 120), (255, 160, 180)],
                bnc=(170, 40, 80), tick=(170, 40, 80), cardacc=(170, 40, 80))),
    ("BC", dict(out="05_oraimo_necklace_lite", img=HQ + "04.png", tag="WIRELESS NECKBAND", head=["30 hours of", "music and calls"],
                title="Oraimo Necklace Lite ENC Wireless Neckband (Official)", bn="সারাদিন গান আর কলের জন্য হালকা নেকব্যান্ড",
                feats=["Up to 30 hours", "ENC for calls", "Dual device", "Call vibration"],
                specs=[("Playtime", "Up to 30 hours"), ("Calls", "ENC noise cancellation"), ("Connect", "Dual device")],
                price=1300, regular=1485, maxw=330, maxh=420,
                bg=(14, 70, 62), ink=(16, 36, 34), acc=(120, 240, 190), numc=(44, 150, 124), disc=(226, 248, 238), disc_r=190, disc_dy=190,
                bnc=(14, 110, 90), tick=(14, 110, 90), cardacc=(14, 110, 90))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
