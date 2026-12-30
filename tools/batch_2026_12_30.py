"""30 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): 316 Stainless Steel Thermal Bottle 700 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-30")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_proove_intro_pro", img=HQ + "03.png", tag="TWS EARBUDS", name="Proove Intro Pro Earbuds",
             sub="Check the battery right on the case", bn="কেসের ডিসপ্লেতেই দেখুন ইয়ারবাডের চার্জ",
             feats=["LED display case", "ENC calls", "Bluetooth 5.4"], price=2300,
             bg=(230, 244, 248), disc=(200, 228, 238), acc=(226, 84, 40), ink=(18, 36, 48), maxw=520, maxh=560, sx=-80)),
 ("PG", dict(out="02_baby_feeding_care_picks", tag="BABY PICKS", name="Baby Feeding and Care Picks",
             sub="Feeder, lotion powder and toothpaste", bn="সোনামণির জন্য বেবি ফিডার লোশন আর টুথপেস্ট",
             items=[dict(img=HQ + "08.png", name="Minitree Tritan", sub="7 oz feeder, handles", price=450, regular=650, mh=470, half="left"),
                    dict(img=FL + "kodomo_lotion.png", name="Lotion Powder", sub="Kodomo 180 ml", price=720, regular=880, mh=460),
                    dict(img="ROT:" + FL + "kodomo_paste.png", name="Baby Toothpaste", sub="Kodomo, sugar free", price=280, regular=400, mh=480)],
             bg=(255, 238, 240), card=(255, 255, 255), acc=(20, 130, 120), ink=(56, 26, 36))),
 ("PF", dict(out="03_forkan_luggage", img=HQ + "05.png", tag="TROLLEY LUGGAGE", name="Forkan Trolley Luggage",
             sub="Hard shell bag with smooth spinner wheels", bn="নতুন বছরের ভ্রমণে মজবুত ট্রলি ব্যাগ",
             feats=["360° wheels", "Hard shell", "20 & 24 inch"], price=4000, regular=5500, plabel="FROM",
             bg=(238, 244, 230), disc=(214, 230, 200), acc=(30, 70, 150), ink=(30, 40, 26), maxw=560, maxh=650, sx=-70)),
 ("PF", dict(out="04_316_thermal_bottle_700ml", img=HQ + "17.png", tag="THERMAL FLASK", name="316 Steel Thermal Bottle 700 ml",
             sub="Hot tea with you all winter day", bn="শীতে গরম চা সাথে রাখুন থার্মাল ফ্লাস্কে",
             feats=["316 steel", "700 ml", "Safety lock lid"], price=800, regular=1100,
             bg=(250, 238, 230), disc=(240, 214, 200), acc=(22, 92, 150), ink=(48, 30, 24), maxw=560, maxh=640, sx=-30)),
 ("PF", dict(out="05_oraimo_spacebox", img=HQ + "01.png", tag="BLUETOOTH SPEAKER", name="Oraimo SpaceBox Speaker",
             sub="Light show and thumping bass for new year night", bn="নতুন বছরের রাতের আড্ডায় ব্লুটুথ স্পিকার",
             feats=["Light show", "8W output", "1800mAh battery"], price=1841, regular=2299,
             bg=(236, 232, 250), disc=(216, 208, 242), acc=(212, 112, 10), ink=(30, 24, 60), maxw=600, maxh=400, sx=-70, pdy=-40)),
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
