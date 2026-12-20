"""20 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Have a Good Time Insulated Steel Thermal Tumbler 750 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-20")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)


def pink_tumbler():
    """Only the pastel pink tumbler (the store listing names the pastel pink design)."""
    t = im(FL + "hgt_tumbler.png"); t = t.crop((440 * t.width // 935, 0, t.width, t.height))
    return t.crop(t.getbbox())


POSTS = [
 ("PF", dict(out="01_proove_intro_pro", img=HQ + "03.png", tag="WIRELESS EARBUDS", name="Proove Intro Pro Earbuds",
             sub="The case shows how much charge is left", bn="এলইডি ডিসপ্লে কেসসহ প্রুভ ইয়ারবাড",
             feats=["LED display case", "ENC calls", "Bluetooth 5.4"], price=2300,
             bg=(226, 240, 236), disc=(200, 228, 220), acc=(20, 110, 96), ink=(20, 36, 34), maxw=520, maxh=560, sx=-80)),
 ("PF", dict(out="02_minitree_mumpot", img=HQ + "20.png", tag="BABY MUMPOT", name="Minitree Duckbill Mumpot 280 ml",
             sub="Soft spout and two easy grip handles", bn="সোনামণির জন্য নরম স্পাউটের মাম্পট",
             feats=["280 ml", "Soft duckbill spout", "3+ months"], price=400, regular=550,
             bg=(255, 238, 242), disc=(252, 214, 224), acc=(70, 140, 214), ink=(30, 36, 64), maxw=560, maxh=580, sx=-40)),
 ("PF", dict(out="03_insulated_lunch_box", img=HQ + "26.png", tag="LUNCH BOX", name="Insulated Lunch Box 2.6L",
             sub="Hot lunch at the office this winter", bn="অফিসে গরম খাবারের জন্য স্টিলের লাঞ্চ বক্স",
             feats=["2.6L capacity", "Steel interior", "Leak proof"], price=3000, regular=4500,
             bg=(240, 242, 222), disc=(222, 228, 190), acc=(196, 70, 40), ink=(36, 36, 24), maxw=540, maxh=560, sx=-80)),
 ("PF", dict(out="04_have_a_good_time_tumbler", img=None, tag="THERMAL TUMBLER", name="Have a Good Time Tumbler 750 ml",
             sub="Pastel pink tumbler for winter tea", bn="শীতের চায়ের জন্য পিংক থার্মাল টাম্বলার",
             feats=["750 ml", "Insulated steel", "Carry handle"], price=1000, regular=1200,
             bg=(228, 236, 252), disc=(206, 220, 248), acc=(220, 78, 128), ink=(28, 32, 60), maxw=520, maxh=620, sx=-70)),
 ("PG", dict(out="05_wireless_audio_picks", tag="WIRELESS AUDIO", name="Wireless Audio Picks",
             sub="Earbuds, neckband or speaker: pick yours", bn="আপনার পছন্দের ইয়ারবাড নেকব্যান্ড বা স্পিকার",
             items=[dict(img=HQ + "13.png", name="SpaceBuds Lite", sub="Up to 40 h with case", price=1310, regular=1496, mh=420),
                    dict(img=HQ + "04.png", name="Necklace Lite", sub="Up to 30 h playtime", price=1300, regular=1485, mh=420),
                    dict(img=HQ + "14.png", name="Awei KA5 20W", sub="IPX5 speaker", price=2525, regular=2849, mh=420)],
             bg=(255, 243, 214), card=(255, 255, 255), acc=(236, 96, 40), ink=(30, 34, 62))),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = pink_tumbler() if p["img"] is None else im(p["img"])
    for it in p.get("items", []): it["img"] = im(it["img"])
    T[k](p)
