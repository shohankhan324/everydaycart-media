"""Everyday Cart daily batch, 29 Nov 2026. NEW style set 24 (render_styles24: AW cosy window poster, AX comic strip poster).
5 image posts + 1 Reel."""
import os, sys
import render_flat as rf
from render_flat import im, HQ
from render_styles24 import TEMPLATES24 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-11-29")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("AW", dict(out="01_colmi_p81_watch", img=HQ + "09.png", tag="SMART WATCH", head=["Good morning walk,", "calls on your wrist"],
                title="COLMI P81 Calling Smartwatch", bn="সকালের হাঁটায় ফোন পকেটে কল ধরুন ঘড়িতেই",
                feats=["1.9 inch HD display", "Bluetooth calling", "100+ sports modes", "IP68 water resistance"],
                price=1350, regular=1540, maxw=330, maxh=420,
                bg=(255, 222, 196), ink=(30, 34, 52), acc=(232, 86, 64), sky=(160, 216, 255), curtain=(40, 132, 120),
                band=(255, 206, 86), h2c=(232, 86, 64), tick=(40, 132, 120), bnc=(40, 132, 120), card_fill=(255, 250, 238))),
    ("AX", dict(out="02_baby_toilet_seat", img=HQ + "28.png", tag="BABY CARE", p1=["Potty training", "feels too big?"],
                cap1="POTTY TIME...", p2=["COMFY!", "SOFT CUSHION SEAT"], name_box="Baby Toilet Seat Reducer",
                title="Soft Cushioned Baby Toilet Seat Reducer with Handles", bn="বাচ্চার পটি ট্রেনিং সহজ করতে নরম টয়লেট সিট",
                feats=["Soft cushioned seat", "Secure handles", "Splash guard", "For 18 months and above"],
                price=800, regular=1000, maxw=470, maxh=420, ox=.36,
                bg=(178, 226, 255), ink=(26, 30, 56), acc=(244, 92, 130), pb=(120, 96, 220), pc=(255, 206, 96),
                burst=(255, 240, 150), p2c=(120, 96, 220), pricec=(244, 92, 130), tick=(244, 92, 130), bnc=(120, 96, 220))),
    ("AW", dict(out="03_winter_flask_duo", tag="WINTER FLASKS", head=["Hot tea all afternoon,", "pick your flask"],
                title="316 Steel Thermal Bottle 700 ml and Smart LED Bottle 500 ml", bn="শীতে গরম চায়ের জন্য পছন্দের ফ্লাস্ক",
                items=[dict(img=HQ + "17.png", name="Thermal Bottle 700 ml", price=800, mh=450),
                       dict(img=HQ + "19.png", name="LED Bottle 500 ml", price=350, mh=420)],
                feats=["316 stainless steel", "Safety lock lid", "LED temperature display", "Black and White LED bottle"],
                bg=(84, 52, 44), ink=(30, 20, 18), acc=(255, 176, 72), sky=(255, 190, 140), sun=(255, 236, 170), curtain=(214, 84, 64),
                band=(255, 214, 120), frame=(255, 246, 232), h2c=(255, 196, 110), tick=(214, 84, 64), bnc=(214, 84, 64),
                stripe=(94, 60, 50), rod=(40, 26, 22))),
    ("AX", dict(out="04_oraimo_spacebox", img=HQ + "01.png", tag="BLUETOOTH SPEAKER", p1=["Winter night adda", "too quiet?"],
                cap1="SATURDAY NIGHT...", p2=["BOOM!", "LIGHTS AND BASS ON"], name_box="Oraimo SpaceBox (Official)",
                title="Oraimo SpaceBox Portable Bluetooth Speaker", bn="আড্ডা জমাতে লাইট শো সহ ব্লুটুথ স্পিকার",
                feats=["Personalized light show", "Thumping bass", "8W output, 45mm driver", "1800mAh battery"],
                price=1841, regular=2299, maxw=520, maxh=300, ox=.38, sy=760,
                bg=(46, 26, 84), ink=(16, 12, 30), acc=(255, 96, 160), pb=(0, 186, 170), pc=(255, 214, 64),
                burst=(255, 255, 255), p2c=(255, 96, 160), pricec=(255, 96, 160), tick=(120, 70, 220), bnc=(120, 70, 220),
                h2c=(255, 96, 160))),
    ("AW", dict(out="05_steel_water_pot", img=HQ + "32.png", tag="WINTER TEA", head=["Cold night,", "hot tea on the table"],
                night=True, moon_xy=(390, 440), stars=[(560, 390, 14), (690, 470, 10), (820, 380, 12), (880, 560, 11), (620, 560, 8)], title="Stainless Steel Water Pot, Double Wall Insulated", bn="শীতের রাতে গরম চায়ের জন্য স্টিলের জগ",
                feats=["Double wall insulated", "Leak proof lid", "Ergonomic handle", "Modern matte finish"],
                price=1000, regular=1400, maxw=300, maxh=420,
                bg=(26, 40, 74), ink=(14, 18, 34), acc=(255, 190, 92), sky=(14, 22, 52), curtain=(150, 96, 200),
                band=(255, 214, 120), frame=(236, 240, 255), h2c=(255, 200, 110), tick=(26, 40, 74), bnc=(150, 96, 200),
                stripe=(32, 48, 84), rod=(236, 240, 255), card_fill=(255, 214, 120), cdx=-24)),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
