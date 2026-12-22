"""22 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Smart LED Temperature Bottle 500 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-22")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_oraimo_spacebox", img=HQ + "01.png", tag="BLUETOOTH SPEAKER", name="Oraimo SpaceBox Speaker",
             sub="Colourful light show with deep bass", bn="শীতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার",
             feats=["Light show", "Thumping bass", "8W output"], price=1841, regular=2299,
             bg=(232, 236, 248), disc=(208, 214, 240), acc=(96, 64, 200), ink=(26, 24, 56), maxw=600, maxh=400, sx=-70, pdy=-40)),
 ("PF", dict(out="02_minitree_120ml", img=HQ + "22.png", tag="BABY FEEDER", name="Minitree 120 ml Feeding Bottle",
             sub="Easy grip handles for little hands", bn="ছোট্ট হাতে ধরার মতো বেবি ফিডার",
             feats=["Easy grip handles", "Nipple cover", "6+ months"], price=450, regular=600,
             bg=(255, 234, 238), disc=(252, 212, 222), acc=(34, 132, 100), ink=(30, 40, 44), maxw=640, maxh=480, sx=-50)),
 ("PG", dict(out="03_home_helpers", tag="HOME ESSENTIALS", name="Everyday Home Helpers",
             sub="Handy picks for every home", bn="ঘরের জন্য দরকারি ছাতা অ্যালার্ম ঘড়ি আর গ্লাভস",
             items=[dict(img=HQ + "23.png", name="Auto Umbrella", sub="One press open and close", price=900, regular=1400, mh=500),
                    dict(img=HQ + "07.png", name="Silent Alarm Clock", sub="No ticking sound", price=500, regular=800, mh=440),
                    dict(img=HQ + "29.png", name="Cleaning Gloves", sub="Waterproof, long cuffs", price=200, regular=400, mh=480)],
             bg=(222, 238, 252), acc=(226, 92, 52), ink=(22, 36, 60))),
 ("PF", dict(out="04_smart_led_bottle", img=HQ + "19.png", tag="THERMAL FLASK", name="Smart LED Temperature Bottle",
             sub="See the temperature right on the lid", bn="ঢাকনাতেই তাপমাত্রা দেখায় স্মার্ট ফ্লাস্ক",
             feats=["LED display", "Double wall", "500 ml"], price=350, regular=700,
             bg=(255, 234, 216), disc=(255, 208, 172), acc=(18, 112, 122), ink=(40, 30, 26), maxw=500, maxh=600, sx=-80, pdy=-30)),
 ("PF", dict(out="05_awei_t108", img=HQ + "10.png", tag="WIRELESS EARBUDS", name="Awei T108 Earbuds",
             sub="ENC for clear calls on the go", bn="কম দামে ক্লিয়ার কলের ইয়ারবাড",
             feats=["ENC calls", "13mm driver", "20h with case"], price=950, regular=1199,
             bg=(224, 244, 232), disc=(198, 232, 212), acc=(214, 64, 52), ink=(22, 40, 32), maxw=560, maxh=600, sx=-50)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []): it["img"] = im(it["img"])
    T[k](p)
