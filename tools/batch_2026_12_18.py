"""18 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): 316 Stainless Steel Thermal Bottle 700 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-18")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)
POSTS = [
 ("PF", dict(out="01_oraimo_spacebuds_neo_plus", img=HQ + "12.png", tag="WIRELESS EARBUDS", name="Oraimo SpaceBuds Neo+",
             sub="One pair for games, music and calls", bn="গেম গান আর কলের জন্য একটাই ইয়ারবাড",
             feats=["Sound360 audio", "Game mode", "Up to 30 hrs"], price=1940, regular=2189,
             bg=(228, 234, 248), disc=(196, 208, 236), acc=(44, 72, 178), ink=(20, 26, 56), maxw=580, maxh=560, sx=-50)),
 ("PF", dict(out="02_baby_toilet_seat_reducer", img=HQ + "28.png", tag="POTTY TRAINING", name="Baby Toilet Seat Reducer",
             sub="Soft seat with handles for little ones", bn="বাচ্চার পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট",
             feats=["Soft cushion", "Secure handles", "Splash guard"], price=800, regular=1000,
             bg=(255, 234, 240), acc=(212, 64, 116), ink=(56, 20, 36), maxw=600, maxh=590, sx=-40)),
 ("PG", dict(out="03_gift_ideas_under_1000", tag="GIFT IDEAS", name="3 Gift Ideas Under 1,000 Tk",
             sub="Soft toy, massage gun or earbuds", bn="প্রিয়জনের জন্য পছন্দের উপহার বেছে নিন",
             items=[dict(img=HQ + "25.png", name="Elephant Plush", sub="Soft toy, 18 inch", price=750, regular=1100, mh=480),
                    dict(img=HQ + "31.png", name="Massage Gun", sub="4 massage heads", price=850, regular=1200, mh=480),
                    dict(img=HQ + "10.png", name="Awei T108", sub="ENC earbuds", price=950, regular=1199, mh=420)],
             bg=(220, 242, 234), acc=(18, 124, 96), ink=(18, 40, 34))),
 ("PF", dict(out="04_316_thermal_bottle_700ml", img=HQ + "17.png", tag="THERMAL FLASK", name="316 Steel Thermal Bottle 700 ml",
             sub="Carry your winter tea anywhere", bn="শীতে সাথে রাখুন নিজের থার্মাল ফ্লাস্ক বোতল",
             feats=["316 steel", "700 ml", "Safety lock lid"], price=800, regular=1100,
             bg=(224, 240, 250), acc=(222, 74, 52), ink=(22, 34, 48), maxw=560, maxh=640, sx=-30)),
 ("PF", dict(out="05_stainless_steel_water_pot", img=HQ + "32.png", tag="TEA JUG", name="Stainless Steel Water Pot",
             sub="Serve hot tea at home or office", bn="শীতের সন্ধ্যায় গরম চায়ের জন্য স্টিলের জগ",
             feats=["Double wall", "Leak proof lid", "Matte finish"], price=1000, regular=1400,
             bg=(255, 237, 224), acc=(30, 52, 112), ink=(36, 28, 24), maxw=600, maxh=620, sx=-30)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []): it["img"] = im(it["img"])
    T[k](p)
