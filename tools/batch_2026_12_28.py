"""28 Dec 2026 image posts, product first (render_product PF/PG). No Reels (owner, 2 Dec 2026).
Top demand item (20:00): Smart LED Temperature Bottle 500 ml (posts/top_demand.json rotation)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_product import TEMPLATES_PF as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-28")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
 ("PF", dict(out="01_awei_ka5_speaker", img=HQ + "14.png", tag="BLUETOOTH SPEAKER", name="Awei KA5 20W Speaker",
             sub="Big stereo sound for every adda", bn="নতুন বছরের আড্ডা জমাতে ব্লুটুথ স্পিকার",
             feats=["20W stereo", "IPX5", "Up to 8 hrs"], price=2525, regular=2849,
             bg=(236, 240, 248), disc=(210, 218, 238), acc=(214, 52, 66), ink=(22, 26, 48), maxw=600, maxh=540, sx=-50)),
 ("PF", dict(out="02_baby_toilet_seat_reducer", img=HQ + "28.png", tag="POTTY TRAINING", name="Baby Toilet Seat Reducer",
             sub="Soft seat and handles for little ones", bn="পটি ট্রেনিং সহজ করতে বেবি টয়লেট সিট",
             feats=["Soft cushion", "Secure handles", "18+ months"], price=800, regular=1000,
             bg=(232, 246, 250), disc=(200, 232, 242), acc=(236, 112, 60), ink=(22, 40, 52), maxw=600, maxh=590, sx=-40)),
 ("PG", dict(out="03_gadget_gift_picks", tag="GADGET GIFTS", name="New Year Gadget Picks",
             sub="Smart watch, earbuds or neckband", bn="নতুন বছরে প্রিয়জনকে স্মার্ট ওয়াচ বা ইয়ারবাড",
             items=[dict(img=HQ + "02.png", name="Oraimo Watch 5 Lite", sub="Calling smart watch", price=1650, regular=1870, mh=420),
                    dict(img=HQ + "11.png", name="Awei T88", sub="ANC support, IPX6", price=990, regular=1450, mh=420),
                    dict(img=HQ + "04.png", name="Necklace Lite", sub="Up to 30 h playtime", price=1300, regular=1485, mh=420)],
             bg=(240, 236, 252), card=(255, 255, 255), acc=(96, 64, 200), ink=(28, 22, 58))),
 ("PF", dict(out="04_smart_led_bottle", img=HQ + "19.png", tag="THERMAL FLASK", name="Smart LED Temperature Bottle",
             sub="Check the temperature on the lid", bn="ঢাকনায় তাপমাত্রা দেখায় স্মার্ট থার্মাল ফ্লাস্ক",
             feats=["LED display", "Double wall", "500 ml"], price=350, regular=700,
             bg=(228, 242, 236), disc=(196, 226, 212), acc=(204, 64, 44), ink=(20, 40, 32), maxw=500, maxh=600, sx=-80, pdy=-30)),
 ("PF", dict(out="05_silent_alarm_clock", img=HQ + "07.png", tag="ALARM CLOCK", name="Silent Alarm Clock",
             sub="No ticking sound for peaceful sleep", bn="শান্ত ঘুমের জন্য টিকটিক শব্দহীন অ্যালার্ম ঘড়ি",
             feats=["Non ticking", "Quartz movement", "Classic design"], price=500, regular=800,
             bg=(252, 240, 226), disc=(246, 220, 192), acc=(30, 92, 140), ink=(46, 32, 22), maxw=560, maxh=560, sx=-50)),
]
sel = sys.argv[1:]
for i, (k, p) in enumerate(POSTS, 1):
    if sel and str(i) not in sel: continue
    if "img" in p: p["img"] = im(p["img"])
    for it in p.get("items", []):
        it["img"] = im(it["img"])
    T[k](p)
