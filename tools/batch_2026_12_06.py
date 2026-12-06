"""Everyday Cart daily batch, 6 Dec 2026. NEW style set 31 (render_styles31: BK ludo board poster, BL folk art frame).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import numpy as np
from PIL import Image
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles31 import TEMPLATES31 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-06")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)


def pink_tumbler():
    """The store lists the Have a Good Time tumbler in pastel pink only: keep the right (pink) tumbler of the cutout."""
    a = im(FL + "hgt_tumbler.png"); al = np.asarray(a)[..., 3]
    cols = al.max(axis=0) > 20; w = a.width
    mid = w // 2
    gap = [x for x in range(int(w * .35), int(w * .65)) if not cols[x]]
    cut = gap[len(gap) // 2] if gap else mid
    b = a.crop((cut, 0, w, a.height))
    return b.crop(b.getbbox())


POSTS = [
    ("BK", dict(out="01_oraimo_watch_5_lite", img=HQ + "02.png", tag="SMART WATCH", head=["Your move:", "take calls on your wrist"],
                title="Oraimo Watch 5 Lite Smart Watch (Official)", bn="ফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে",
                feats=["2.01\" HD display", "HD voice in calls", "IP68 dust and water resistance", "Up to 7 days battery"],
                price=1650, regular=1870,
                bg=(26, 54, 110), acc=(255, 204, 64), ink=(24, 28, 48), disc=(222, 234, 252),
                homes=[(236, 76, 76), (52, 168, 96), (252, 200, 50), (64, 128, 232)], tok=(236, 76, 76),
                bnc=(26, 54, 110), tick=(26, 54, 110), cardacc=(26, 54, 110))),
    ("BL", dict(out="02_minitree_feeding_collection", tag="BABY FEEDING", head=["Little hands,", "first sips"],
                title="Minitree Baby Bottles and Duckbill Mumpot", bn="ছোট্ট সোনার জন্য মিনিট্রি বেবি ফিডার আর মাম্পট",
                feats=["BPA free Tritan bottle, 7 oz", "120 ml training bottle", "Soft duckbill spout mumpot", "Easy grip handles"],
                items=[dict(img=HQ + "08.png", name="Tritan Bottle", sub="7 oz, 3+ months", price=450, regular=650,
                            petal=(255, 182, 206), pc=(226, 70, 130)),
                       dict(img=HQ + "22.png", name="Feeding Bottle", sub="120 ml, 6+ months", price=450, regular=600,
                            petal=(186, 224, 160), pc=(60, 140, 80)),
                       dict(img=HQ + "20.png", name="Duckbill Mumpot", sub="280 ml, 3+ months", price=400, regular=550,
                            petal=(170, 214, 240), pc=(36, 130, 190))],
                ribbon="From Tk 400", rib=(226, 70, 130), rib_w=380, r=116,
                bg=(250, 150, 170), paper=(255, 250, 238), ink=(40, 32, 60), acc=(36, 130, 190), band=(255, 214, 110),
                band2=(36, 130, 190), motif=[(226, 70, 130), (36, 130, 190), (60, 140, 80)], scallop=(255, 255, 255),
                h2c=(226, 70, 130), petal=(226, 70, 130), fcentre=(255, 214, 110),
                bnc=(200, 52, 110), tick=(226, 70, 130), cardacc=(226, 70, 130))),
    ("BK", dict(out="03_have_a_good_time_tumbler", img="PINK", tag="WINTER TUMBLER", head=["Tea break?", "Your turn to sip"],
                title="Have a Good Time Insulated Steel Thermal Tumbler (750 ml)", bn="শীতে গরম চা কফির জন্য স্টিলের টাম্বলার",
                feats=["750 ml capacity", "Insulated stainless steel", "Secure lid", "Convenient carry handle"],
                price=1000, regular=1200, maxw=300, maxh=360,
                bg=(150, 54, 84), acc=(255, 196, 120), ink=(40, 24, 36), disc=(255, 226, 232),
                homes=[(244, 120, 150), (64, 170, 160), (255, 196, 90), (120, 100, 210)], tok=(64, 170, 160),
                h2c=(255, 196, 200), bnc=(150, 54, 84), tick=(150, 54, 84), cardacc=(150, 54, 84))),
    ("BL", dict(out="04_oraimo_necklace_lite", img=HQ + "04.png", tag="WIRELESS NECKBAND", head=["Music and calls", "for 30 hours"],
                title="Oraimo Necklace Lite ENC Wireless Neckband (Official)", bn="সারাদিন গান আর কলের জন্য হালকা নেকব্যান্ড",
                feats=["Up to 30 hours playtime", "ENC noise cancellation in calls", "Dual device connectivity", "Call vibration alert"],
                price=1300, regular=1485, r=184, maxw=300, maxh=330,
                bg=(16, 110, 104), paper=(255, 248, 232), ink=(30, 32, 44), acc=(232, 64, 96), band=(255, 200, 60),
                band2=(232, 64, 96), motif=[(232, 64, 96), (16, 110, 104), (60, 70, 170)], scallop=(255, 200, 60),
                ring=(255, 200, 60), disc=(214, 240, 236), rib=(232, 64, 96), h2c=(16, 110, 104),
                petal=(232, 64, 96), petal2=(60, 70, 170), fcentre=(255, 200, 60),
                bnc=(16, 110, 104), tick=(16, 110, 104), cardacc=(16, 110, 104))),
    ("BK", dict(out="05_portable_bbq_grill", img=HQ + "27.png", tag="ROOFTOP BBQ", head=["Ludo, adda and", "a rooftop BBQ night"],
                title="Portable BBQ Grill Machine", bn="শীতের রাতে ছাদে বারবিকিউ পার্টির জন্য পোর্টেবল গ্রিল",
                feats=["Durable steel body", "Adjustable charcoal tray", "Manual air blower for heat", "For picnics and rooftop BBQ"],
                price=5500, regular=9500, maxw=330, maxh=330, dy=4,
                bg=(34, 30, 70), acc=(255, 150, 60), ink=(22, 20, 36), disc=(255, 230, 200),
                homes=[(240, 96, 60), (70, 176, 130), (255, 206, 70), (90, 120, 230)], tok=(255, 150, 60),
                h2c=(255, 190, 110), bnc=(34, 30, 70), tick=(220, 100, 40), cardacc=(220, 100, 40))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if p.get("img") == "PINK": p["img"] = pink_tumbler()
        elif "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
