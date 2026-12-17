"""17 Dec 2026: product first redo of the 21:30 post (owner feedback), plus two samples of the new look."""
import os, sys
import render_flat as rf
from render_flat import im, HQ
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-17")) + "/"
POSTS = [
 ("PF", dict(out="05_silent_alarm_clock_pf", img=HQ + "07.png", tag="ALARM CLOCK", name="Silent Alarm Clock",
             sub="No ticking sound, quiet nights", bn="টিকটিক শব্দ ছাড়া শান্ত ঘুমের অ্যালার্ম ঘড়ি",
             feats=["No ticking", "Quartz movement", "Classic design"], price=500, regular=800,
             bg=(236, 230, 255), acc=(108, 76, 196), ink=(30, 22, 56), maxw=560, maxh=600, pdy=-10)),
 ("PF", dict(out="sample_colmi_p81_pf", img=HQ + "09.png", tag="SMART WATCH", name="COLMI P81 Calling Smartwatch",
             sub="Take calls right from your wrist", bn="ফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে",
             feats=["Bluetooth calling", "1.9\" HD display", "IP68"], price=1350, regular=1540,
             bg=(226, 244, 236), acc=(214, 66, 58), ink=(20, 34, 30), maxw=600, maxh=620, sx=-40)),
 ("PG", dict(out="sample_flasks_pg", tag="THERMAL FLASKS", name="Winter Thermal Flasks",
             sub="Keep your tea hot: pick your size", bn="শীতে গরম চায়ের জন্য পছন্দের ফ্লাস্ক বেছে নিন",
             items=[dict(img=HQ + "17.png", name="Thermal Bottle", sub="316 steel, 700 ml", price=800, regular=1100, mh=500),
                    dict(img=HQ + "16.png", name="Thermal Tumbler", sub="With straw, 860 ml", price=800, regular=1200, mh=440),
                    dict(img=HQ + "15.png", name="Big Mac Cup", sub="With handle, 1000 ml", price=1000, regular=1300, mh=520)],
             bg=(255, 241, 214), acc=(22, 120, 116), ink=(34, 30, 24))),
]
for k, p in POSTS:
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []): it["img"] = im(it["img"])
    T[k](p)
