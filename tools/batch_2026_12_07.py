"""Everyday Cart daily batch, 7 Dec 2026. NEW style set 32 (render_styles32: BM kantha quilt poster, BN jigsaw puzzle).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles32 import TEMPLATES32 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-07")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BN", dict(out="01_proove_intro_pro", img=HQ + "03.png", tag="WIRELESS EARBUDS", head=["The missing piece", "of your commute"],
                title="Proove Intro Pro (APP) Black TWS (Official)", bn="ইয়ারবাডের চার্জ কত আছে দেখুন কেসের ডিসপ্লেতেই",
                feats=["Transparent ENC for clear calls", "Bluetooth 5.4, touch control", "LED display charging case", "Up to 6 hours playback"],
                price=2300, chip=["13mm", "driver"], pnote="Official product",
                bg=(36, 72, 190), acc=(255, 214, 64), ink=(20, 24, 48), disc=(226, 234, 255),
                h2c=(255, 214, 64), tok=(255, 214, 64), bnc=(36, 72, 190), tick=(36, 72, 190), cardacc=(36, 72, 190))),
    ("BM", dict(out="02_baby_care_kit", img=FL + "baby_kit_stack.png", tag="NEWBORN CARE", head=["Stitched with love,", "packed in one box"],
                title="10 Pc Baby Care Kit (Pink and Sky Blue)", bn="নবজাতকের যত্নে ১০ পিসের বেবি কেয়ার কিট",
                feats=["Nail care tools", "Hair brush and comb", "Thermometer", "Nasal aspirator"],
                price=480, regular=650, maxh=430, maxw=380, r=272, mcx=430, dy=4,
                bg=(232, 104, 140), acc=(120, 196, 236), ink=(48, 34, 60), thread=(255, 255, 255),
                patches=[(255, 196, 212), (190, 226, 246), (255, 228, 160), (204, 236, 214)],
                disc=(255, 255, 255), disc2=(255, 238, 244), ringc=(232, 104, 140), ringc2=(120, 196, 236),
                lab=(48, 120, 190), lab_x=875, lab_y=820, h2c=(255, 236, 160),
                bnc=(200, 70, 110), tick=(232, 104, 140), cardacc=(232, 104, 140))),
    ("BN", dict(out="03_stainless_water_pot", img=HQ + "32.png", tag="WINTER TEA TIME", head=["Hot tea all evening?", "This fits right in"],
                title="Stainless Steel Water Pot", bn="শীতের সন্ধ্যায় গরম চায়ের জন্য স্টিলের জগ",
                feats=["Double wall insulated interior", "Leak proof lid", "Ergonomic handle", "Modern matte finish"],
                price=1000, regular=1400, chip=["Leak proof", "lid"], maxh=420,
                bg=(196, 92, 60), acc=(30, 120, 120), ink=(40, 26, 22), disc=(255, 232, 214),
                h2c=(255, 222, 170), tok=(30, 120, 120), bnc=(170, 70, 40), tick=(196, 92, 60), cardacc=(196, 92, 60))),
    ("BM", dict(out="04_oraimo_spacebox", img=HQ + "01.png", tag="BLUETOOTH SPEAKER", head=["Winter nights,", "lights and music"],
                title="Oraimo SpaceBox Portable Bluetooth Speaker (Official)", bn="শীতের রাতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার",
                feats=["Personalized light show", "Thumping bass", "8W output, 45mm driver", "1800mAh battery"],
                price=1841, regular=2299, maxw=470, maxh=300, r=280, mcx=440,
                bg=(34, 30, 80), acc=(240, 80, 160), ink=(20, 18, 40), thread=(255, 240, 200),
                patches=[(64, 54, 140), (40, 110, 140), (120, 50, 120), (50, 70, 150)],
                disc=(255, 246, 230), disc2=(230, 226, 255), ringc=(240, 80, 160), ringc2=(60, 160, 200),
                lab=(255, 200, 70), lab_x=875, lab_y=840, h2c=(255, 200, 70),
                bnc=(60, 50, 140), tick=(120, 60, 190), cardacc=(120, 60, 190))),
    ("BN", dict(out="05_gift_puzzle_collection", tag="GIFT IDEAS", head=["Gifts that fit", "just right"],
                title="Teddy Bear, Massage Gun and Silent Alarm Clock", bn="প্রিয়জনের জন্য পছন্দের উপহার বেছে নিন",
                feats=["22 inch super soft teddy", "Massage gun, 4 heads", "Silent, non ticking clock", "Order online or inbox"],
                items=[dict(img=HQ + "06.png", name="Big Teddy Bear", sub="22 inch, super soft", price=1150, regular=2000, pc=(170, 40, 90), disc=(255, 226, 236)),
                       dict(img=HQ + "31.png", name="Massage Gun", sub="4 massage heads", price=850, regular=1200, pc=(20, 110, 100), disc=(214, 242, 236)),
                       dict(img=HQ + "07.png", name="Silent Alarm Clock", sub="No ticking sound", price=500, regular=800, pc=(200, 110, 20), disc=(255, 236, 200))],
                fills=[(255, 255, 255), (255, 250, 228), (255, 255, 255)],
                bg=(26, 90, 70), acc=(255, 206, 84), ink=(18, 32, 28), h2c=(255, 206, 84),
                bnc=(26, 90, 70), tick=(26, 90, 70), cardacc=(26, 90, 70))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
