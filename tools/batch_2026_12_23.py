"""23 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Big Mac 316 Stainless Steel Thermos Cup 1000 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-23")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_oraimo_spacebuds_neo_plus", img=HQ + "12.png", tag="WIRELESS EARBUDS", name="Oraimo SpaceBuds Neo+",
             sub="Spatial sound for games, music and calls", bn="গেম গান আর কলের জন্য অফিসিয়াল ইয়ারবাড",
             feats=["Sound360 audio", "Game mode", "Up to 30 hrs"], price=1940, regular=2189,
             bg=(220, 242, 246), disc=(190, 226, 234), acc=(16, 96, 128), ink=(16, 34, 48), maxw=580, maxh=560, sx=-50)),
 ("PF", dict(out="02_baby_toilet_seat_reducer", img=HQ + "28.png", tag="POTTY TRAINING", name="Baby Toilet Seat Reducer",
             sub="Soft cushioned seat with secure handles", bn="পটি ট্রেনিংয়ের জন্য নরম বেবি টয়লেট সিট",
             feats=["Soft cushion", "Secure handles", "Splash guard"], price=800, regular=1000,
             bg=(255, 244, 212), disc=(252, 228, 170), acc=(226, 90, 60), ink=(52, 36, 24), maxw=600, maxh=590, sx=-40)),
 ("PG", dict(out="03_winter_kitchen_picks", tag="KITCHEN PICKS", name="Winter Kitchen Picks",
             sub="Hot tea, warm lunch and BBQ nights", bn="শীতের জন্য চায়ের জগ লাঞ্চ বক্স আর বারবিকিউ গ্রিল",
             items=[dict(img=HQ + "32.png", name="Steel Water Pot", sub="Double wall, leak proof", price=1000, regular=1400, mh=480),
                    dict(img=HQ + "26.png", name="Lunch Box 2.6L", sub="Insulated, steel inside", price=3000, regular=4500, mh=440),
                    dict(img=HQ + "27.png", name="BBQ Grill", sub="With air blower", price=5500, regular=9500, mh=440)],
             bg=(228, 240, 228), acc=(196, 70, 42), ink=(26, 40, 30))),
 ("PF", dict(out="04_big_mac_thermos_cup_1000ml", img=HQ + "15.png", tag="THERMAL FLASK", name="Big Mac Thermos Cup 1000 ml",
             sub="Big 316 steel cup with handle and straw", bn="শীতে গরম চায়ের জন্য বড় ফ্লাস্ক কাপ",
             feats=["316 steel", "Handle and straw", "1000 ml"], price=1000, regular=1300,
             bg=(226, 236, 250), disc=(196, 214, 242), acc=(228, 92, 40), ink=(22, 30, 52), maxw=520, maxh=620, sx=-60)),
 ("PF", dict(out="05_massage_gun", img=HQ + "31.png", tag="MASSAGE GUN", name="Portable Massage Gun",
             sub="Ease sore muscles at home or on the go", bn="ক্লান্ত পেশির আরামে রিচার্জেবল ম্যাসাজ গান",
             feats=["4 massage heads", "Quiet motor", "Rechargeable"], price=850, regular=1200,
             bg=(240, 236, 230), disc=(226, 216, 204), acc=(20, 120, 110), ink=(34, 32, 30), maxw=580, maxh=560, sx=-50)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []): it["img"] = im(it["img"])
    T[k](p)
