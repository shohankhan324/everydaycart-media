"""24 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): 316 Stainless Steel Thermal Bottle 700 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-24")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_oraimo_watch_5_lite", img=HQ + "02.png", tag="CALLING SMART WATCH", name="Oraimo Watch 5 Lite",
             sub="Answer calls on your wrist with HD voice", bn="অফিসিয়াল ওরাইমো স্মার্ট ওয়াচ এখন হাতের কাছে",
             feats=["2.01 inch display", "IP68", "7 days battery"], price=1650, regular=1870,
             bg=(232, 238, 252), disc=(204, 216, 246), acc=(40, 70, 170), ink=(20, 26, 54), maxw=560, maxh=600, sx=-40)),
 ("PF", dict(out="02_minitree_tritan_bottle_7oz", img=HQ + "08.png", tag="BABY FEEDER", name="Minitree Tritan Baby Bottle 7 oz",
             sub="Easy grip handles for little hands", bn="ছোট্ট হাতে ধরার মতো হ্যান্ডেলসহ বেবি ফিডার",
             feats=["BPA free Tritan", "210 ml", "3+ months"], price=450, regular=650,
             bg=(234, 246, 236), disc=(206, 234, 212), acc=(232, 112, 140), ink=(30, 44, 36), maxw=560, maxh=590, sx=-40)),
 ("PF", dict(out="03_elephant_plush_soft_toy", img=HQ + "25.png", tag="SOFT TOY GIFT", name="Elephant Plush Soft Toy",
             sub="An 18 inch soft hug for little ones", bn="ছোট্ট সোনামণির জন্য নরম হাতির সফট টয়",
             feats=["18 inch size", "Super soft", "Sweet gift"], price=750, regular=1100,
             bg=(250, 236, 242), disc=(244, 212, 226), acc=(120, 80, 170), ink=(46, 30, 50), maxw=600, maxh=600, sx=-40)),
 ("PF", dict(out="04_316_thermal_bottle_700ml", img=HQ + "17.png", tag="THERMAL FLASK", name="316 Steel Thermal Bottle 700 ml",
             sub="Hot tea on the go this winter", bn="শীতে গরম চা সাথে রাখুন থার্মাল ফ্লাস্কে",
             feats=["316 steel", "700 ml", "Safety lock lid"], price=800, regular=1100,
             bg=(232, 244, 238), disc=(200, 228, 214), acc=(200, 60, 50), ink=(20, 40, 34), maxw=560, maxh=640, sx=-30)),
 ("PG", dict(out="05_wireless_sound_picks", tag="WIRELESS AUDIO", name="Wireless Sound Picks",
             sub="Earbuds, neckband or speaker: pick yours", bn="ইয়ারবাড নেকব্যান্ড না স্পিকার আপনার পছন্দ কোনটা",
             items=[dict(img=HQ + "11.png", name="Awei T88", sub="ANC support, IPX6", price=990, regular=1450, mh=420),
                    dict(img=HQ + "04.png", name="Necklace Lite", sub="Up to 30 h playtime", price=1300, regular=1485, mh=420),
                    dict(img=HQ + "14.png", name="Awei KA5 20W", sub="IPX5 speaker", price=2525, regular=2849, mh=420)],
             bg=(226, 240, 246), card=(255, 255, 255), acc=(20, 110, 140), ink=(20, 34, 52))),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []): it["img"] = im(it["img"])
    T[k](p)
