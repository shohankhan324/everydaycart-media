"""Everyday Cart daily batch, 30 Nov 2026. NEW style set 25 (render_styles25: AY Bauhaus tile poster, AZ postage stamp poster).
5 image posts + 1 Reel."""
import os, sys
import render_flat as rf
from render_flat import im, HQ
from render_styles25 import TEMPLATES25 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-11-30")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("AY", dict(out="01_awei_ka5_speaker", img=HQ + "14.png", tag="BLUETOOTH SPEAKER", head=["20W of sound", "for every adda"],
                title="Awei KA5 20W Portable Bluetooth Speaker", bn="আড্ডা জমাতে ২০ ওয়াটের ব্লুটুথ স্পিকার",
                feats=["10W x 2 output power", "2400mAh battery", "IPX5 waterproof", "Bluetooth 5.3"],
                price=2525, regular=2849, maxw=380, maxh=380, name_box="Awei KA5 20W",
                bg=(250, 242, 226), ink=(22, 24, 40), acc=(232, 72, 56), h2c=(232, 72, 56),
                cols=[(255, 196, 56), (36, 84, 168), (232, 72, 56), (250, 242, 226)], namec=(255, 196, 56),
                pricec=(36, 84, 168), tick=(36, 84, 168), bnc=(36, 84, 168))),
    ("AZ", dict(out="02_wide_neck_feeder", img=HQ + "30.png", tag="BABY FEEDING", head=["Easy to fill,", "easy to clean"],
                title="Wide Neck Baby Feeder, BPA Free", bn="নরম নিপলের বেবি ফিডার ভরা আর পরিষ্কার সহজ",
                feats=["Soft anti colic nipple", "BPA free, food grade PP", "Wide neck, easy filling", "Easy to clean"],
                stickers=["Soft anti colic nipple", "BPA free"], name_box="Wide Neck Baby Feeder", stamp="BABY CARE",
                price=450, regular=700, maxh=440, maxw=370,
                bg=(255, 214, 226), ink=(40, 30, 60), acc=(236, 88, 136), panel=(150, 206, 255), ray=(178, 222, 255),
                sun=(255, 250, 236), h2c=(236, 88, 136), stickc=[(255, 230, 120), (255, 255, 255)], tick=(236, 88, 136),
                bnc=(120, 90, 200), markc=(40, 30, 60))),
    ("AY", dict(out="03_big_mac_cup", img=HQ + "15.png", tag="WINTER CUP", head=["1 litre of hot tea,", "handle and straw"],
                title="Big Mac 316 Stainless Steel Thermos Cup, 1000 ml", bn="শীতে গরম চা কফির জন্য বড় থার্মোস কাপ",
                feats=["316 stainless steel", "1000 ml capacity", "Handle and straw", "Leak resistant lid"],
                price=1000, regular=1300, maxw=330, maxh=420, name_box="Big Mac Cup 1000 ml", seed=5,
                bg=(30, 44, 70), ink=(14, 18, 30), acc=(255, 150, 70), h2c=(255, 176, 96),
                cols=[(255, 150, 70), (90, 170, 220), (244, 232, 210), (52, 72, 110)], namec=(244, 232, 210),
                pricec=(255, 150, 70), tick=(52, 72, 110), bnc=(214, 96, 40), card=(255, 250, 240))),
    ("AZ", dict(out="04_elephant_plush", img=HQ + "25.png", tag="SOFT TOY GIFT", head=["Send a hug,", "18 inches of soft"],
                title="617 Elephant Plush Soft Toy, 18 inch", bn="ছোট্ট সোনার জন্য নরম তুলতুলে হাতির সফট টয়",
                feats=["18 inch size", "Super soft and huggable", "Sweet gift for kids", "Gift for loved ones"],
                stickers=["18 inch size", "Super soft and huggable"], name_box="Elephant Plush, 18 inch", stamp="GIFT",
                price=750, regular=1100, maxh=430, maxw=440, ang=-2.5,
                bg=(255, 226, 150), ink=(40, 28, 50), acc=(126, 92, 210), panel=(255, 160, 190), ray=(255, 186, 208),
                sun=(255, 244, 248), h2c=(126, 92, 210), stickc=[(150, 220, 200), (255, 255, 255)], tick=(126, 92, 210),
                bnc=(126, 92, 210))),
    ("AY", dict(out="05_bbq_grill", img=HQ + "27.png", tag="ROOFTOP BBQ", head=["Winter night,", "rooftop BBQ time"],
                title="Portable BBQ Grill Machine", bn="শীতের রাতে ছাদে বারবিকিউ পার্টির জন্য গ্রিল",
                feats=["Durable steel body", "Adjustable charcoal tray", "Manual air blower", "Picnic, camping, rooftop"],
                price=5500, regular=9500, maxw=430, maxh=400, name_box="Portable BBQ Grill", seed=2,
                kinds=["dot", "q_tr", "stripes", "q_bl", "half_t", "solid", "q_br", "ring", "tri", "dot", "q_tl", "half_b"],
                bg=(26, 22, 40), ink=(10, 8, 18), acc=(255, 112, 52), h2c=(255, 196, 64),
                cols=[(255, 112, 52), (255, 196, 64), (70, 52, 110), (240, 228, 214)], namec=(255, 196, 64),
                pricec=(255, 112, 52), tick=(255, 112, 52), bnc=(214, 80, 30), card=(255, 248, 238))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        T[kind](p)
