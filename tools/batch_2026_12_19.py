"""19 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Premium Thermal Tumbler 860 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-19")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)
POSTS = [
 ("PF", dict(out="01_oraimo_watch_5_lite", img=HQ + "02.png", tag="CALLING SMART WATCH", name="Oraimo Watch 5 Lite",
             sub="Take calls right from your wrist", bn="হাতেই কল ধরুন অফিসিয়াল ওরাইমো স্মার্ট ওয়াচে",
             feats=["HD voice calls", "IP68", "7 days battery"], price=1650, regular=1870,
             bg=(255, 245, 216), disc=(250, 226, 160), acc=(14, 118, 126), ink=(22, 36, 40), maxw=560, maxh=600, sx=-40)),
 ("PG", dict(out="02_baby_feeder_bottles", tag="BABY FEEDER", name="Baby Feeder Bottles",
             sub="Pick the right one for your little one", bn="সোনামণির জন্য পছন্দের বেবি ফিডার বেছে নিন",
             items=[dict(img=HQ + "22.png", name="Minitree 120 ml", sub="Easy grip handles", price=450, regular=600, mh=440),
                    dict(img=HQ + "08.png", name="Tritan 7 oz", sub="BPA free, handles", price=450, regular=650, mh=440),
                    dict(img=FL + "wide_neck_feeder_bottle.png", name="Wide Neck Feeder", sub="Anti colic nipple", price=450, regular=700, mh=330, pdy=20)],
             bg=(224, 239, 252), acc=(222, 84, 136), ink=(26, 36, 64))),
 ("PF", dict(out="03_portable_bbq_grill", img=HQ + "27.png", tag="BBQ GRILL", name="Portable BBQ Grill Machine",
             sub="For rooftop BBQ nights this winter", bn="শীতের রাতে ছাদে বারবিকিউর জন্য পোর্টেবল গ্রিল",
             feats=["Steel body", "Charcoal tray", "Air blower"], price=5500, regular=9500,
             bg=(247, 236, 222), disc=(240, 214, 186), acc=(220, 92, 30), ink=(40, 28, 20), maxw=580, maxh=500, sx=-70, pdy=-30)),
 ("PF", dict(out="04_premium_thermal_tumbler_860ml", img=HQ + "16.png", tag="THERMAL TUMBLER", name="Premium Thermal Tumbler 860 ml",
             sub="Your winter tea and coffee on the go", bn="শীতের চা কফির জন্য ৮৬০ মিলি থার্মাল টাম্বলার",
             feats=["860 ml", "Vacuum insulated", "Straw + handle"], price=800, regular=1200,
             bg=(238, 233, 252), disc=(220, 210, 246), acc=(96, 60, 176), ink=(30, 24, 56), maxw=540, maxh=600, sx=-70)),
 ("PF", dict(out="05_awei_t88_earbuds", img=HQ + "11.png", tag="WIRELESS EARBUDS", name="Awei T88 Wireless Earbuds",
             sub="Earbuds under 1,000 Tk with ANC support", bn="মাত্র ৯৯০ টাকায় ওয়্যারলেস ইয়ারবাড",
             feats=["ANC support", "IPX6", "Bluetooth 5.4"], price=990, regular=1450,
             bg=(255, 233, 226), disc=(252, 208, 196), acc=(214, 56, 66), ink=(28, 30, 52), maxw=560, maxh=580, sx=-40)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []): it["img"] = im(it["img"])
    T[k](p)
