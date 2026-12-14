"""Everyday Cart daily batch, 14 Dec 2026. NEW style set 39 (render_styles39: CA postage stamp poster, CB gift tag poster).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles39 import TEMPLATES39 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-14")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("CA", dict(out="01_oraimo_spacebuds_neo", img=HQ + "12.png", tag="WIRELESS EARBUDS", head=["Games, music and calls:", "one pair of earbuds"],
                title="Oraimo SpaceBuds Neo+ (Official), Off-White", bn="গেম গান আর কলের জন্য একটাই ইয়ারবাড",
                feats=["Sound360 spatial audio", "Low latency game mode", "Up to 30 hours battery", "Bluetooth 5.4, IPX4"],
                price=1940, regular=2189, chip=["30H", "battery life"], sname="SpaceBuds Neo+",
                bg=(226, 236, 250), ink=(22, 30, 62), acc=(40, 82, 170), h1c=(22, 30, 62), h2c=(214, 58, 64), tagc=(22, 30, 62),
                panel=(40, 82, 170), pricec=(255, 196, 70), chipc=(214, 58, 64), maxh=470,
                cardacc=(40, 82, 170), tick=(40, 82, 170), bnc=(40, 82, 170))),
    ("CB", dict(out="02_minitree_tritan_bottle", img=HQ + "08.png", tag="BABY FEEDER", head=["Little hands can hold it:", "Tritan bottle with handles"],
                title="Minitree Tritan Baby Bottle with Handles (7 oz)", bn="ছোট্ট হাতে ধরার মতো হ্যান্ডেলসহ বেবি ফিডার",
                feats=["BPA free Tritan", "210 ml (7 oz)", "Soft nipple, easy grip handles", "For babies 3+ months"],
                price=450, regular=650, chip=["210 ml", "7 oz"],
                paper=(150, 200, 236), band=(255, 244, 236), ink=(34, 30, 64), acc=(150, 110, 220), h1c=(34, 30, 64), h2c=(226, 84, 140),
                tagc=(150, 110, 220), ribbon=(255, 150, 180), tagcol=(255, 226, 150), pricec=(150, 110, 220), disc=(200, 170, 240),
                chipc=(255, 255, 255), maxh=520, cardacc=(150, 110, 220), tick=(150, 110, 220), bnc=(140, 90, 210))),
    ("CA", dict(out="03_trip_ready_collection", tag="TRAVEL PICKS", head=["Packing for a winter trip?", "three things to take"],
                title="Trolley Luggage, Folding Umbrella, Smart LED Temperature Bottle", bn="শীতের ট্যুরে ট্রলি ব্যাগ ছাতা আর ফ্লাস্ক সাথে নিন",
                feats=["Luggage: 360° spinner wheels", "Luggage: 20 and 24 inch", "Umbrella: one press open and close", "Bottle: LED temperature display"],
                items=[dict(img=HQ + "05.png", name="Trolley Luggage", pre="From ", price=4000, regular=5500, panel=(40, 82, 170), pillc=(255, 196, 70), mh=380),
                       dict(img=HQ + "23.png", name="Auto Umbrella", price=900, regular=1400, panel=(214, 58, 64), pillc=(255, 196, 70), mh=390),
                       dict(img=HQ + "19.png", name="LED Bottle 500 ml", price=350, regular=700, panel=(30, 140, 120), pillc=(255, 196, 70), mw=230, mh=360)],
                bg=(252, 238, 214), ink=(30, 30, 44), acc=(214, 58, 64), h1c=(30, 30, 44), h2c=(214, 58, 64), tagc=(40, 82, 170),
                cardacc=(214, 58, 64), tick=(214, 58, 64), bnc=(200, 50, 56))),
    ("CB", dict(out="04_awei_ka5_speaker", img=HQ + "14.png", tag="BLUETOOTH SPEAKER", head=["Winter night adda?", "bring 20W of sound"],
                title="Awei KA5 20W Portable Bluetooth Speaker", bn="শীতের রাতের আড্ডা জমাতে ২০ ওয়াটের ব্লুটুথ স্পিকার",
                feats=["10W x 2 output power", "2400mAh battery", "7.5 to 8 hours playback (70% volume)", "IPX5 waterproof, Bluetooth 5.3"],
                price=2525, regular=2849, chip=["20W", "output"],
                paper=(26, 64, 60), band=(16, 18, 24), ink=(12, 14, 18), acc=(255, 214, 40), h1c=(255, 255, 255), h2c=(255, 214, 40),
                tagc=(255, 214, 40), ribbon=(230, 60, 60), tagcol=(255, 214, 40), pricec=(255, 214, 40), disc=(255, 214, 40),
                dotc=(120, 200, 160), dotamt=.25, chipc=(230, 60, 60), maxh=540, cardacc=(26, 64, 60), tick=(26, 64, 60), bnc=(26, 64, 60))),
    ("CA", dict(out="05_massage_gun", img=HQ + "31.png", tag="MASSAGE GUN", head=["Sore after the gym", "or a long office day?"],
                title="Portable Rechargeable Massage Gun", bn="ঘরে বসেই আরামের জন্য রিচার্জেবল ম্যাসাজ গান",
                feats=["4 interchangeable massage heads", "Powerful yet quiet motor", "Lightweight ergonomic design", "Rechargeable, portable"],
                price=850, regular=1200, chip=["4", "massage heads"], sname="Massage Gun", qang=5,
                bg=(255, 232, 214), ink=(36, 24, 30), acc=(240, 96, 60), h1c=(36, 24, 30), h2c=(226, 80, 50), tagc=(36, 24, 30),
                panel=(255, 170, 120), pricec=(46, 150, 140), chipc=(46, 150, 140), maxw=470,
                cardacc=(226, 80, 50), tick=(226, 80, 50), bnc=(210, 70, 40))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
