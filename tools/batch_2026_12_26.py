"""26 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Have a Good Time Insulated Steel Thermal Tumbler 750 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-26")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)


def pink_tumbler():
    """Only the pastel pink tumbler (the store listing names the pastel pink design)."""
    t = im(FL + "hgt_tumbler.png"); t = t.crop((440 * t.width // 935, 0, t.width, t.height))
    return t.crop(t.getbbox())


POSTS = [
 ("PF", dict(out="01_oraimo_spacebox", img=HQ + "01.png", tag="BLUETOOTH SPEAKER", name="Oraimo SpaceBox Speaker",
             sub="Light show and thumping bass in your hand", bn="শীতের রাতের আড্ডায় জমুক ব্লুটুথ স্পিকারে",
             feats=["Light show", "8W output", "1800mAh battery"], price=1841, regular=2299,
             bg=(228, 238, 252), disc=(204, 220, 246), acc=(196, 40, 112), ink=(24, 28, 60), maxw=600, maxh=400, sx=-70, pdy=-40)),
 ("PG", dict(out="02_kodomo_baby_care", tag="BABY CARE", name="Kodomo Baby Care Picks",
             sub="Soft skin and healthy little teeth", bn="সোনামণির ত্বক আর দাঁতের যত্নে কোডোমো",
             items=[dict(img=FL + "kodomo_lotion.png", name="Lotion Powder", sub="180 ml, 0+ months", price=720, regular=880, mh=460),
                    dict(img="ROT:" + FL + "kodomo_paste.png", name="Baby Toothpaste", sub="Sugar free, orange", price=280, regular=400, mh=480),
                    dict(img=FL + "kodomo_brush.png", name="Toothbrush", sub="For 0.5 to 3 years", price=200, regular=400, mh=460)],
             bg=(240, 234, 252), card=(255, 255, 255), acc=(116, 64, 196), ink=(36, 28, 64))),
 ("PF", dict(out="03_steel_water_pot", img=HQ + "32.png", tag="TEA JUG", name="Stainless Steel Water Pot",
             sub="Serve hot tea to the whole family", bn="শীতের সকালে গরম চা রাখুন স্টিলের জগে",
             feats=["Double wall", "Leak proof lid", "Easy grip handle"], price=1000, regular=1400,
             bg=(248, 240, 226), disc=(236, 222, 194), acc=(18, 108, 120), ink=(40, 32, 24), maxw=560, maxh=600, sx=-70)),
 ("PF", dict(out="04_have_a_good_time_tumbler", img=None, tag="THERMAL TUMBLER", name="Have a Good Time Tumbler 750 ml",
             sub="Your winter tea and coffee on the go", bn="অফিস বা ক্লাসে সাথে রাখুন পিংক থার্মাল টাম্বলার",
             feats=["750 ml", "Insulated steel", "Carry handle"], price=1000, regular=1200,
             bg=(234, 247, 240), disc=(208, 236, 220), acc=(212, 66, 116), ink=(24, 44, 36), maxw=520, maxh=620, sx=-70)),
 ("PF", dict(out="05_awei_t108", img=HQ + "10.png", tag="WIRELESS EARBUDS", name="Awei T108 Earbuds",
             sub="Clear calls with ENC under 1,000 taka", bn="কম দামে ক্লিয়ার কলের অফিসিয়াল ইয়ারবাড",
             feats=["ENC calls", "Bluetooth 5.3", "20h with case"], price=950, regular=1199,
             bg=(255, 236, 222), disc=(252, 214, 190), acc=(40, 72, 180), ink=(30, 30, 56), maxw=560, maxh=600, sx=-50)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = pink_tumbler() if p["img"] is None else im(p["img"])
    for it in p.get("items", []):
        it["img"] = im(it["img"][4:]).rotate(90, expand=True) if it["img"].startswith("ROT:") else im(it["img"])
    T[k](p)
