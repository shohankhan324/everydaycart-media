"""27 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Premium Thermal Water Bottle 600 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-27")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_oraimo_spacebuds_neo_plus", img=HQ + "12.png", tag="WIRELESS EARBUDS", name="Oraimo SpaceBuds Neo+",
             sub="Spatial sound for games, music and calls", bn="গেম গান আর কলের জন্য অফিসিয়াল ইয়ারবাড",
             feats=["Sound360 audio", "Game mode", "Up to 30 hrs"], price=1940, regular=2189,
             bg=(238, 234, 250), disc=(216, 208, 244), acc=(92, 58, 184), ink=(28, 22, 56), maxw=580, maxh=560, sx=-50)),
 ("PG", dict(out="02_newborn_baby_picks", tag="BABY CARE", name="Newborn Baby Picks",
             sub="Care kit and feeder bottles for your little one", bn="নতুন বাবুর জন্য বেবি কেয়ার কিট আর বেবি ফিডার",
             items=[dict(img=FL + "baby_kit_stack.png", name="10 Pc Care Kit", sub="Pink or sky blue", price=480, regular=650, mh=460),
                    dict(img=HQ + "22.png", name="Minitree 120 ml", sub="Easy grip handles", price=450, regular=600, mh=460),
                    dict(img=FL + "wide_neck_feeder_bottle.png", name="Wide Neck Feeder", sub="Anti colic nipple", price=450, regular=700, mh=440)],
             bg=(255, 238, 230), card=(255, 255, 255), acc=(222, 76, 112), ink=(56, 30, 40))),
 ("PF", dict(out="03_insulated_lunch_box", img=HQ + "26.png", tag="LUNCH BOX", name="Insulated Lunch Box 2.6L",
             sub="Hot or cold meals for up to 12 hours", bn="শীতের দুপুরে অফিসে গরম খাবারের লাঞ্চ বক্স",
             feats=["2.6L capacity", "Steel interior", "Leak proof"], price=3000, regular=4500,
             bg=(226, 244, 240), disc=(196, 230, 222), acc=(204, 82, 30), ink=(20, 40, 36), maxw=580, maxh=520, sx=-70, pdy=-20)),
 ("PF", dict(out="04_premium_thermal_bottle", img=HQ + "18.png", tag="THERMAL BOTTLE", name="Premium Thermal Bottle 600 ml",
             sub="Built in straw and easy side handle", bn="অফিস বা ক্লাসে সাথে রাখুন স্ট্র সহ থার্মাল ফ্লাস্ক",
             feats=["600 ml", "Leak proof lid", "Built in straw"], price=800, regular=1250,
             bg=(230, 240, 252), disc=(202, 222, 248), acc=(220, 70, 50), ink=(20, 30, 56), maxw=540, maxh=640, sx=-60)),
 ("PF", dict(out="05_portable_bbq_grill", img=HQ + "27.png", tag="BBQ GRILL", name="Portable BBQ Grill Machine",
             sub="For rooftop BBQ nights this winter", bn="শীতের রাতে ছাদে বারবিকিউর জন্য পোর্টেবল গ্রিল",
             feats=["Steel body", "Charcoal tray", "Air blower"], price=5500, regular=9500,
             bg=(250, 240, 214), disc=(244, 222, 170), acc=(168, 36, 44), ink=(44, 28, 20), maxw=580, maxh=500, sx=-70, pdy=-30)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []):
        it["img"] = im(it["img"])
    T[k](p)
