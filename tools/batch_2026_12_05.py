"""Everyday Cart daily batch, 5 Dec 2026. NEW style set 30 (render_styles30: BI blueprint spec sheet, BJ notebook page).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
from PIL import Image
import render_flat as rf
from render_flat import im, HQ
from render_styles30 import TEMPLATES30 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-05")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BI", dict(out="01_earbuds_trio", tag="WIRELESS EARBUDS", head=["Earbuds for every", "budget, pick yours"],
                title="Awei T108, Oraimo SpaceBuds Lite, Oraimo SpaceBuds Neo+", bn="আপনার বাজেটে কোন ইয়ারবাড নেবেন?",
                feats=["T108: ENC for clear calls", "Lite: up to 40 h with case", "Neo+: low latency game mode", "Official Awei and Oraimo"],
                items=[dict(img=HQ + "10.png", name="Awei T108", price=950, regular=1199),
                       dict(img=HQ + "13.png", name="SpaceBuds Lite", price=1310, regular=1496),
                       dict(img=HQ + "12.png", name="SpaceBuds Neo+", price=1940, regular=2189)],
                bg=(22, 58, 120), acc=(255, 210, 80), bnc=(22, 58, 120), tick=(22, 58, 120), cardacc=(22, 58, 120))),
    ("BJ", dict(out="02_wide_neck_feeder", img=HQ + "30.png", tag="BABY FEEDER", head=["Easy to fill,", "easy to clean"],
                title="Wide Neck Baby Feeder", bn="নরম নিপলের বেবি ফিডার সহজেই পরিষ্কার করা যায়",
                checks=["Soft anti colic nipple", "BPA free", "Food grade PP", "Wide neck"],
                feats=["Soft anti colic nipple", "BPA free, food grade PP", "Wide neck for easy filling", "Easy to clean"],
                price=450, regular=700, pcx=760,
                bg=(178, 216, 244), acc=(228, 72, 120), hl=(255, 214, 228), ink=(30, 40, 70),
                bnc=(200, 52, 100), tick=(228, 72, 120), cardacc=(228, 72, 120))),
    ("BJ", dict(out="03_premium_thermal_bottle", img=HQ + "18.png", tag="THERMAL BOTTLE", head=["Sip easy,", "carry easy"],
                title="Premium Thermal Water Bottle (600 ml)", bn="শীতে সাথে রাখুন স্ট্র সহ থার্মাল ফ্লাস্ক",
                checks=["600 ml capacity", "Leak proof flip lid", "Built in straw", "Side handle"],
                feats=["600 ml capacity", "Leak proof flip top lid", "Built in straw", "Comfortable side handle"],
                price=800, regular=1250, pcx=780, disc=(206, 232, 236),
                bg=(234, 132, 92), acc=(20, 120, 130), hl=(255, 214, 120), ink=(32, 36, 52), tape=(120, 200, 200),
                bnc=(20, 110, 120), tick=(20, 120, 130), cardacc=(20, 120, 130))),
    ("BI", dict(out="04_awei_ka5_speaker", img=HQ + "14.png", tag="BLUETOOTH SPEAKER", head=["Rooftop adda?", "Bring 20W sound"],
                title="Awei KA5 20W Portable Bluetooth Speaker", bn="আড্ডা জমাতে ২০ ওয়াটের ব্লুটুথ স্পিকার",
                feats=["10W x 2 output power", "2400mAh battery", "IPX5 waterproof", "Bluetooth 5.3"],
                callouts=[("Output", "20W (10W x 2)"), ("Battery", "2400mAh"), ("Water", "IPX5 waterproof")],
                model="AWEI KA5", price=2525, regular=2849, ang=-8, anchors=[(425, 445), (400, 610), (330, 815)],
                bg=(16, 70, 78), acc=(255, 214, 60), bnc=(16, 70, 78), tick=(16, 70, 78), cardacc=(16, 70, 78))),
    ("BJ", dict(out="05_insulated_lunch_box", img=HQ + "26.png", tag="LUNCH BOX", head=["Pack tomorrow's", "lunch tonight"],
                title="Premium 3 Layer Stainless Steel Insulated Lunch Box", bn="শীতে অফিসে গরম খাবারের জন্য লাঞ্চ বক্স",
                checks=["2.6L capacity", "Hot or cold 12 h", "Steel interior", "Leak proof"],
                feats=["Hot or cold up to 12 hours", "2.6L large capacity", "Food grade stainless steel", "Leak proof design"],
                price=3000, regular=4500, pcx=780,
                bg=(40, 50, 96), acc=(240, 112, 56), hl=(255, 222, 120), ink=(30, 34, 60), disc=(255, 228, 200),
                bnc=(40, 50, 96), tick=(240, 112, 56), cardacc=(240, 112, 56))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        if p["out"].startswith("01"):
            # Neo+ source photo has a soft white haze above the case: drop faint alpha so it reads clean on dark blue
            import numpy as np
            it = p["items"][2]; a = np.asarray(it["img"]).copy()
            al = a[..., 3]; al[al < 170] = 0; a[..., 3] = al
            it["img"] = Image.fromarray(a, "RGBA")
        T[kind](p)
