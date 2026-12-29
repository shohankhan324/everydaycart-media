"""29 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Big Mac 316 Stainless Steel Thermos Cup 1000 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-29")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_colmi_p81", img=HQ + "09.png", tag="SMART WATCH", name="COLMI P81 Calling Smartwatch",
             sub="Answer calls right from your wrist", bn="ফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে",
             feats=["Bluetooth calling", "1.9\" HD display", "IP68"], price=1350, regular=1540,
             bg=(228, 246, 238), disc=(198, 232, 216), acc=(200, 40, 110), ink=(20, 40, 34), maxw=600, maxh=620, sx=-50)),
 ("PG", dict(out="02_soft_toy_baby_picks", tag="KIDS PICKS", name="Little Ones Picks",
             sub="Soft toys and a sippy mumpot for kids", bn="সোনামণির জন্য টেডি বিয়ার সফট টয় আর মাম্পট",
             items=[dict(img=HQ + "06.png", name="22 inch Teddy", sub="Super soft plush", price=1150, regular=2000, mh=440),
                    dict(img=HQ + "25.png", name="Elephant Toy", sub="18 inch soft hug", price=750, regular=1100, mh=440),
                    dict(img=HQ + "20.png", name="Minitree Mumpot", sub="280 ml, pink or sky blue", price=400, regular=550, mh=420, half="left")],
             bg=(232, 242, 255), card=(255, 255, 255), acc=(240, 120, 40), ink=(26, 34, 64))),
 ("PF", dict(out="03_massage_gun", img=HQ + "31.png", tag="MASSAGE GUN", name="Portable Massage Gun",
             sub="Relax tired muscles after a long day", bn="সারাদিনের ক্লান্তি দূর করতে ম্যাসাজ গান",
             feats=["4 massage heads", "Quiet motor", "Rechargeable"], price=850, regular=1200,
             bg=(246, 236, 250), disc=(232, 214, 242), acc=(26, 110, 150), ink=(36, 26, 48), maxw=580, maxh=560, sx=-50)),
 ("PF", dict(out="04_big_mac_thermos_cup_1000ml", img=HQ + "15.png", tag="THERMAL FLASK", name="Big Mac Thermos Cup 1000 ml",
             sub="Big 316 steel cup with handle and straw", bn="শীতে গরম চা কফির জন্য বড় ফ্লাস্ক কাপ",
             feats=["316 steel", "Handle and straw", "1000 ml"], price=1000, regular=1300,
             bg=(255, 242, 226), disc=(252, 222, 190), acc=(24, 96, 180), ink=(44, 30, 20), maxw=520, maxh=620, sx=-60)),
 ("PF", dict(out="05_oraimo_spacebuds_lite", img=HQ + "13.png", tag="WIRELESS EARBUDS", name="Oraimo SpaceBuds Lite",
             sub="Long battery for long journeys", bn="লম্বা ব্যাটারির অফিসিয়াল ওরাইমো ইয়ারবাড",
             feats=["40 hrs with case", "AI call ENC", "Bluetooth 5.4"], price=1310, regular=1496,
             bg=(236, 238, 244), disc=(214, 218, 232), acc=(0, 150, 120), ink=(22, 26, 40), maxw=600, maxh=560, sx=-50)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []):
        it["img"] = im(it["img"])
        if it.pop("half", None):   # one mumpot only so it is big enough in the card
            g = it["img"]; g = g.crop(g.getbbox()); it["img"] = g.crop((0, 0, g.width // 2, g.height))
    T[k](p)
