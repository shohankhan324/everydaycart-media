"""2 Jan 2027 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Premium Thermal Water Bottle 600 ml (posts/top_demand.json rotation).
Store sync failing since 27 Dec (Store API returns no products); prices from the last products.json."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2027-01-02")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_oraimo_spacebuds_neo_plus", img=HQ + "12.png", tag="WIRELESS EARBUDS", name="Oraimo SpaceBuds Neo+",
             sub="Spatial audio earbuds with game mode", bn="গেম গান আর কলের জন্য অফিসিয়াল ইয়ারবাড",
             feats=["Spatial audio", "Game mode", "30h battery"], price=1940, regular=2189,
             bg=(236, 242, 236), disc=(214, 230, 216), acc=(196, 70, 40), ink=(26, 40, 30), maxw=580, maxh=560, sx=-40)),
 ("PF", dict(out="02_baby_toilet_seat_reducer", img=HQ + "28.png", tag="POTTY TRAINING", name="Baby Toilet Seat Reducer",
             sub="Soft seat with handles for easy potty training", bn="পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট",
             feats=["Soft cushion", "Secure handles", "18+ months"], price=800, regular=1000,
             bg=(240, 236, 252), disc=(224, 216, 246), acc=(0, 130, 150), ink=(34, 28, 60), maxw=600, maxh=560, sx=-40)),
 ("PG", dict(out="03_weekend_picks", tag="WEEKEND PICKS", name="Weekend Home Picks",
             sub="Quiet sleep, soft hugs and BBQ nights", bn="ঘুম খেলা আর ছাদের বারবিকিউর জন্য",
             items=[dict(img=HQ + "07.png", name="Silent Alarm Clock", sub="No ticking sound", price=500, regular=800, mh=440),
                    dict(img=HQ + "25.png", name="Elephant Plush", sub="18 inch soft toy", price=750, regular=1100, mh=460),
                    dict(img=HQ + "27.png", name="BBQ Grill", sub="With air blower", price=5500, regular=9500, mh=440)],
             bg=(252, 240, 226), card=(255, 255, 255), acc=(40, 90, 170), ink=(48, 32, 20))),
 ("PF", dict(out="04_premium_thermal_bottle", img=HQ + "18.png", tag="THERMAL BOTTLE", name="Premium Thermal Bottle 600 ml",
             sub="Built in straw and leak proof flip lid", bn="অফিস বা ক্লাসে সাথে রাখুন স্ট্র সহ থার্মাল ফ্লাস্ক",
             feats=["600 ml", "Built in straw", "Leak proof lid"], price=800, regular=1250,
             bg=(230, 240, 248), disc=(206, 224, 242), acc=(214, 110, 20), ink=(20, 34, 56), maxw=520, maxh=620, sx=-70)),
 ("PF", dict(out="05_colmi_p81", img=HQ + "09.png", tag="SMART WATCH", name="COLMI P81 Calling Smartwatch",
             sub="Take calls right from your wrist", bn="ফোন পকেটে রেখেই কল ধরুন এই স্মার্ট ওয়াচে",
             feats=["Bluetooth calls", "1.9 inch HD", "IP68"], price=1350, regular=1540,
             bg=(250, 236, 238), disc=(242, 214, 220), acc=(30, 60, 140), ink=(50, 24, 32), maxw=560, maxh=580, sx=-40)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []):
        it["img"] = im(it["img"])
    T[k](p)
