"""21 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Premium Thermal Water Bottle 600 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-21")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_colmi_p81", img=HQ + "09.png", tag="SMART WATCH", name="COLMI P81 Calling Smartwatch",
             sub="Take calls right from your wrist", bn="ফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে",
             feats=["Bluetooth calling", "1.9\" HD display", "IP68"], price=1350, regular=1540,
             bg=(255, 236, 224), disc=(255, 216, 196), acc=(28, 84, 160), ink=(24, 30, 52), maxw=600, maxh=620, sx=-50)),
 ("PG", dict(out="02_baby_care_basics", tag="BABY CARE", name="Baby Care Basics",
             sub="Everyday care for your little one", bn="সোনামণির প্রতিদিনের যত্নে বেবি কেয়ার পণ্য",
             items=[dict(img=FL + "baby_kit_stack.png", name="10 Pc Baby Care Kit", sub="Pink or blue box", price=480, regular=650, mh=460),
                    dict(img=FL + "kodomo_lotion.png", name="Kodomo Lotion", sub="Lotion powder, 180 ml", price=720, regular=880, mh=460),
                    dict(img=FL + "kodomo_brush.png", name="Kodomo Toothbrush", sub="For 0.5 to 3 years", price=200, regular=400, mh=460)],
             bg=(222, 242, 250), acc=(226, 84, 120), ink=(26, 40, 70))),
 ("PF", dict(out="03_forkan_luggage", img=HQ + "05.png", tag="TROLLEY LUGGAGE", name="Forkan Trolley Luggage",
             sub="Hard shell bag for your winter trip", bn="শীতের ভ্রমণের জন্য মজবুত ট্রলি ব্যাগ",
             feats=["360° wheels", "Hard shell", "20 & 24 inch"], price=4000, regular=5500, plabel="FROM",
             bg=(224, 240, 232), disc=(198, 226, 212), acc=(24, 104, 84), ink=(20, 40, 36), maxw=560, maxh=650, sx=-70)),
 ("PF", dict(out="04_premium_thermal_bottle", img=HQ + "18.png", tag="THERMAL BOTTLE", name="Premium Thermal Bottle 600 ml",
             sub="Built in straw and easy side handle", bn="শীতে সাথে রাখুন স্ট্র সহ থার্মাল ফ্লাস্ক",
             feats=["600 ml", "Leak proof lid", "Built in straw"], price=800, regular=1250,
             bg=(255, 240, 204), disc=(255, 214, 134), acc=(196, 52, 60), ink=(48, 26, 30), maxw=540, maxh=660, sx=-60)),
 ("PF", dict(out="05_big_teddy_bear", img=HQ + "06.png", tag="SOFT TOYS", name="22 Inch Big Teddy Bear",
             sub="Super soft plush, ready to cuddle", bn="প্রিয়জনের জন্য নরম বড় টেডি বিয়ার",
             feats=["22 inch size", "Super soft", "Lovely gift"], price=1150, regular=2000,
             bg=(238, 228, 248), disc=(222, 204, 240), acc=(122, 58, 148), ink=(44, 26, 62), maxw=600, maxh=640, sx=-50)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []): it["img"] = im(it["img"])
    T[k](p)
