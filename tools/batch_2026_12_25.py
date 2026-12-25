"""25 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Premium Thermal Tumbler 860 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-25")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_proove_intro_pro", img=HQ + "03.png", tag="TWS EARBUDS", name="Proove Intro Pro Earbuds",
             sub="See the battery level right on the case", bn="কেসের ডিসপ্লেতেই দেখুন চার্জ কত আছে",
             feats=["LED display case", "ENC calls", "Bluetooth 5.4"], price=2300,
             bg=(255, 240, 226), disc=(252, 220, 196), acc=(30, 40, 70), ink=(26, 28, 44), maxw=520, maxh=560, sx=-80)),
 ("PF", dict(out="02_minitree_mumpot", img=HQ + "20.png", tag="BABY MUMPOT", name="Minitree Duckbill Mumpot 280 ml",
             sub="Easy sipping with a soft duckbill spout", bn="সোনামণির পানি খাওয়া সহজ করে এই মাম্পট",
             feats=["280 ml", "2 grip handles", "3+ months"], price=400, regular=550,
             bg=(230, 244, 252), disc=(204, 230, 248), acc=(226, 88, 128), ink=(28, 36, 60), maxw=640, maxh=640, sx=-40)),
 ("PG", dict(out="03_gift_picks", tag="GIFT IDEAS", name="Gift Picks for Loved Ones",
             sub="A soft hug, a smart watch or earbuds", bn="প্রিয়জনের জন্য উপহার বেছে নিন এখান থেকে",
             items=[dict(img=HQ + "06.png", name="22 inch Teddy", sub="Super soft plush", price=1150, regular=2000, mh=440),
                    dict(img=HQ + "09.png", name="COLMI P81", sub="Calling smartwatch", price=1350, regular=1540, mh=420),
                    dict(img=HQ + "13.png", name="SpaceBuds Lite", sub="Up to 40 h with case", price=1310, regular=1496, mh=400)],
             bg=(250, 232, 232), card=(255, 255, 255), acc=(176, 40, 56), ink=(48, 22, 30))),
 ("PF", dict(out="04_premium_thermal_tumbler_860ml", img=HQ + "16.png", tag="THERMAL TUMBLER", name="Premium Thermal Tumbler 860 ml",
             sub="Big tumbler with straw and side handle", bn="শীতের চা কফি সাথে রাখুন থার্মাল টাম্বলারে",
             feats=["860 ml", "Vacuum insulated", "Straw + handle"], price=800, regular=1200,
             bg=(255, 244, 214), disc=(250, 226, 170), acc=(20, 96, 120), ink=(30, 34, 40), maxw=540, maxh=600, sx=-70)),
 ("PF", dict(out="05_forkan_luggage", img=HQ + "05.png", tag="TROLLEY LUGGAGE", name="Forkan Trolley Luggage",
             sub="Hard shell bag with smooth spinner wheels", bn="ছুটির ভ্রমণে সঙ্গী হোক মজবুত ট্রলি ব্যাগ",
             feats=["360° wheels", "Hard shell", "20 & 24 inch"], price=4000, regular=5500, plabel="FROM",
             bg=(236, 236, 246), disc=(214, 214, 238), acc=(232, 104, 40), ink=(30, 30, 54), maxw=560, maxh=650, sx=-70)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []): it["img"] = im(it["img"])
    T[k](p)
