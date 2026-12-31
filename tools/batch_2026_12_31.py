"""31 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Premium Thermal Tumbler 860 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-31")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_awei_t108", img=HQ + "10.png", tag="WIRELESS EARBUDS", name="Awei T108 Earbuds",
             sub="Clear calls with ENC under 1,000 taka", bn="কম দামে ক্লিয়ার কলের অফিসিয়াল ইয়ারবাড",
             feats=["ENC calls", "Bluetooth 5.3", "20h with case"], price=950, regular=1199,
             bg=(226, 242, 236), disc=(198, 228, 216), acc=(200, 60, 90), ink=(20, 40, 34), maxw=560, maxh=600, sx=-50)),
 ("PG", dict(out="02_baby_care_starter_picks", tag="BABY CARE", name="Baby Care Starter Picks",
             sub="Care kit, feeder and soft toothbrush", bn="সোনামণির যত্নে বেবি কেয়ার কিট আর বেবি ফিডার",
             items=[dict(img=FL + "baby_kit_stack.png", name="10 Pc Care Kit", sub="Pink or sky blue", price=480, regular=650, mh=460),
                    dict(img=FL + "wide_neck_feeder_bottle.png", name="Wide Neck Feeder", sub="Anti colic nipple", price=450, regular=700, mh=440),
                    dict(img=FL + "kodomo_brush.png", name="Toothbrush", sub="For 0.5 to 3 years", price=200, regular=400, mh=460)],
             bg=(232, 242, 255), card=(255, 255, 255), acc=(236, 110, 40), ink=(24, 36, 66))),
 ("PF", dict(out="03_insulated_lunch_box", img=HQ + "26.png", tag="LUNCH BOX", name="Insulated Lunch Box 2.6L",
             sub="Hot or cold meals for up to 12 hours", bn="অফিসে গরম খাবারের জন্য স্টিলের লাঞ্চ বক্স",
             feats=["2.6L capacity", "Steel interior", "Leak proof"], price=3000, regular=4500,
             bg=(252, 240, 232), disc=(244, 220, 204), acc=(28, 110, 90), ink=(50, 32, 24), maxw=580, maxh=520, sx=-70, pdy=-20)),
 ("PF", dict(out="04_premium_thermal_tumbler_860ml", img=HQ + "16b.png", tag="THERMAL TUMBLER", name="Premium Thermal Tumbler 860 ml",
             sub="Big tumbler with straw and side handle", bn="শীতের চা কফি সাথে রাখুন থার্মাল টাম্বলারে",
             feats=["860 ml", "Vacuum insulated", "Straw + handle"], price=800, regular=1200,
             bg=(236, 240, 250), disc=(210, 218, 242), acc=(196, 40, 60), ink=(24, 28, 52), maxw=540, maxh=600, sx=-70)),
 ("PF", dict(out="05_oraimo_watch_5_lite", img=HQ + "02.png", tag="CALLING SMART WATCH", name="Oraimo Watch 5 Lite",
             sub="Answer calls on your wrist with HD voice", bn="ফোন ব্যাগে থাকলেও কল ধরুন স্মার্ট ওয়াচে",
             feats=["2.01 inch display", "IP68", "7 days battery"], price=1650, regular=1870,
             bg=(255, 246, 220), disc=(250, 230, 176), acc=(30, 60, 120), ink=(40, 34, 20), maxw=560, maxh=600, sx=-40)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []):
        it["img"] = im(it["img"][4:]).rotate(90, expand=True) if it["img"].startswith("ROT:") else im(it["img"])
        if it.pop("half", None):   # one feeder only so it is big enough in the card
            g = it["img"]; g = g.crop(g.getbbox()); it["img"] = g.crop((0, 0, g.width // 2, g.height))
    T[k](p)
