"""Everyday Cart daily batch, 1 Dec 2026. NEW style set 26 (render_styles26: BA split-flap board poster, BB tear-off calendar poster).
5 image posts + 1 Reel."""
import os, sys
import render_flat as rf
from render_flat import im, HQ
from render_styles26 import TEMPLATES26 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-01")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BA", dict(out="01_awei_t108_earbuds", img=HQ + "10.png", tag="WIRELESS EARBUDS", flap="CLEAR CALLS",
                sub="ENC earbuds under 1,000 Tk", head=["", ""],
                title="Awei T108 Wireless Earbuds (Official), Black", bn="কম দামে ক্লিয়ার কলের ইয়ারবাড",
                feats=["ENC for clear calls", "13mm drivers", "Up to 20 hours with case", "Bluetooth 5.3, Type C"],
                specs=[("Calls", "ENC for clear calls"), ("Battery", "6h buds, 20h with case"), ("Connect", "Bluetooth 5.3, Type C")],
                price=950, regular=1199, maxw=380, maxh=360, name_box="Awei T108",
                bg=(16, 24, 52), acc=(255, 206, 60), panel=(116, 186, 255), flapc=(255, 206, 60),
                bnc=(40, 70, 170), tick=(40, 70, 170), cardacc=(40, 70, 170))),
    ("BB", dict(out="02_baby_care_kit", img=HQ + "21.png", tag="NEWBORN CARE", head=["Newborn care,", "all in one box"],
                title="10 Pc Baby Care Kit (Pink and Sky Blue)", bn="নবজাতকের যত্নে ১০ পিসের বেবি কেয়ার কিট",
                feats=["Nail care tools", "Hair brush and comb", "Thermometer", "Nasal aspirator"],
                price=480, regular=650, maxw=560, maxh=420, dx=10, rk=1.04, name_box="10 Pc Baby Care Kit",
                bg=(255, 200, 218), ink=(44, 30, 60), acc=(232, 76, 120), band=(96, 164, 236), markc=(232, 76, 120),
                h2c=(232, 76, 120), bnc=(96, 70, 190), tick=(232, 76, 120))),
    ("BA", dict(out="03_thermal_bottle_600", img=HQ + "18.png", tag="WINTER BOTTLE", flap="WINTER SIPS",
                sub="600 ml thermal bottle with straw", head=["", ""],
                title="Premium Thermal Water Bottle, 600 ml", bn="শীতে সাথে রাখুন ৬০০ মিলি থার্মাল ফ্লাস্ক",
                feats=["Leak proof flip top lid", "Built in straw", "Comfortable side handle", "600 ml capacity"],
                specs=[("Lid", "Leak proof flip top"), ("Sip", "Built in straw"), ("Carry", "Comfortable side handle")],
                price=800, regular=1250, maxw=300, maxh=440, name_box="Thermal Bottle 600 ml",
                bg=(14, 54, 60), acc=(255, 146, 72), panel=(255, 146, 72), flapc=(255, 214, 160), disc=(255, 226, 200),
                dotc=(255, 206, 90), bnc=(200, 90, 30), tick=(14, 110, 120), cardacc=(14, 110, 120))),
    ("BB", dict(out="04_trolley_luggage", img=HQ + "05.png", tag="TRAVEL", head=["Tour season is here,", "pack in style"],
                title="FORKAN Premium Hard Shell Trolley Luggage", bn="শীতের ট্যুরে মজবুত ট্রলি ব্যাগ সাথে নিন",
                feats=["Durable hard shell body", "Smooth 360° spinner wheels", "Spacious, lightweight", "20 and 24 inch sizes"],
                price=4000, regular=5500, plabel="FROM", maxw=330, maxh=420, name_box="FORKAN Trolley",
                bg=(150, 206, 246), ink=(20, 30, 60), acc=(255, 128, 50), band=(28, 50, 112), markc=(255, 110, 40),
                h2c=(28, 50, 112), bnc=(28, 50, 112), tick=(255, 110, 40), shadow=(28, 50, 112))),
    ("BA", dict(out="05_oraimo_spacebuds_neo", img=HQ + "12.png", tag="GAMING EARBUDS", flap="GAME MODE",
                sub="Low latency earbuds, 30h battery", head=["", ""],
                title="Oraimo SpaceBuds Neo+ (Official), Off White", bn="গেম আর গানের জন্য অফিসিয়াল ওরাইমো ইয়ারবাড",
                feats=["Low latency game mode", "Sound360 spatial audio", "2 noise reducing mics", "Bluetooth 5.4, IPX4"],
                specs=[("Audio", "Sound360 spatial audio"), ("Battery", "Up to 30 hours"), ("Connect", "Bluetooth 5.4, IPX4")],
                price=1940, regular=2189, maxw=400, maxh=380, name_box="Oraimo SpaceBuds Neo+",
                bg=(30, 18, 52), acc=(255, 92, 168), panel=(176, 146, 255), flapc=(255, 120, 190), disc=(232, 222, 255),
                dotc=(120, 240, 200), bnc=(120, 60, 200), tick=(120, 60, 200), cardacc=(120, 60, 200))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        T[kind](p)
