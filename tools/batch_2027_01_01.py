"""1 Jan 2027 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Have a Good Time Insulated Steel Thermal Tumbler 750 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2027-01-01")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)


def pink_tumbler():
    """Only the pastel pink tumbler (the store listing names the pastel pink design)."""
    t = im(FL + "hgt_tumbler.png"); t = t.crop((440 * t.width // 935, 0, t.width, t.height))
    return t.crop(t.getbbox())


POSTS = [
 ("PF", dict(out="01_awei_t88_earbuds", img=HQ + "11.png", tag="WIRELESS EARBUDS", name="Awei T88 Wireless Earbuds",
             sub="Earbuds under 1,000 Tk with ANC support", bn="মাত্র ৯৯০ টাকায় ওয়্যারলেস ইয়ারবাড",
             feats=["ANC support", "IPX6", "Bluetooth 5.4"], price=990, regular=1450,
             bg=(246, 238, 224), disc=(236, 220, 192), acc=(30, 80, 190), ink=(36, 30, 24), maxw=560, maxh=580, sx=-40)),
 ("PG", dict(out="02_home_helpers", tag="HOME ESSENTIALS", name="Everyday Home Helpers",
             sub="Tea jug, umbrella and cleaning gloves", bn="ঘরের কাজে দরকারি স্টিলের জগ আর ছাতা",
             items=[dict(img=HQ + "32.png", name="Steel Water Pot", sub="Double wall, leak proof", price=1000, regular=1400, mh=480),
                    dict(img=HQ + "23.png", name="Auto Umbrella", sub="One press open and close", price=900, regular=1400, mh=500),
                    dict(img=HQ + "29.png", name="Cleaning Gloves", sub="Waterproof, long cuffs", price=200, regular=400, mh=480)],
             bg=(230, 244, 234), card=(255, 255, 255), acc=(222, 84, 64), ink=(22, 42, 30))),
 ("PF", dict(out="03_oraimo_necklace_lite", img=HQ + "04.png", tag="WIRELESS NECKBAND", name="Oraimo Necklace Lite",
             sub="Music all day with up to 30 hours playtime", bn="সারাদিন গান শুনুন ওরাইমো নেকব্যান্ডে",
             feats=["30h playtime", "ENC in calls", "Dual device"], price=1300, regular=1485,
             bg=(240, 234, 252), disc=(222, 212, 246), acc=(18, 120, 110), ink=(30, 24, 56), maxw=600, maxh=560, sx=-50)),
 ("PF", dict(out="04_have_a_good_time_tumbler", img=None, tag="THERMAL TUMBLER", name="Have a Good Time Tumbler 750 ml",
             sub="Your winter tea and coffee on the go", bn="অফিস বা ক্লাসে সাথে রাখুন পিংক থার্মাল টাম্বলার",
             feats=["750 ml", "Insulated steel", "Carry handle"], price=1000, regular=1200,
             bg=(234, 240, 250), disc=(210, 222, 244), acc=(200, 56, 110), ink=(24, 30, 56), maxw=520, maxh=620, sx=-70)),
 ("PF", dict(out="05_minitree_120ml", img=HQ + "22.png", tag="BABY FEEDER", name="Minitree 120 ml Feeding Bottle",
             sub="Easy grip handles for little hands", bn="ছোট্ট হাতে ধরার মতো বেবি ফিডার",
             feats=["Easy grip handles", "Nipple cover", "6+ months"], price=450, regular=600,
             bg=(226, 246, 246), disc=(198, 234, 234), acc=(226, 86, 60), ink=(22, 44, 48), maxw=640, maxh=480, sx=-50)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = pink_tumbler() if p["img"] is None else im(p["img"])
    for it in p.get("items", []):
        it["img"] = im(it["img"])
    T[k](p)
