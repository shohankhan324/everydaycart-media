"""Everyday Cart daily batch, 9 Dec 2026. NEW style set 34 (render_styles34: BQ market stall awning, BR die-cut sticker sheet).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles34 import TEMPLATES34 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-09")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BR", dict(out="01_oraimo_spacebuds_neo_plus", img=HQ + "12.png", tag="WIRELESS EARBUDS", head=["Games, music, calls:", "stick with one pair"],
                title="Oraimo SpaceBuds Neo+ (Official), Off-White", bn="গান গেম আর কলের জন্য অফিসিয়াল ওরাইমো ইয়ারবাড",
                feats=["Sound360 spatial audio", "Low latency game mode", "Up to 30 hours battery", "Bluetooth 5.4, IPX4"],
                price=1940, regular=2189, chip=["30 hrs", "battery life"],
                bg=(255, 214, 226), sheet=(255, 244, 248), ink=(40, 28, 60), acc=(124, 70, 210), h2c=(124, 70, 210),
                tagc=(124, 70, 210), pricec=(124, 70, 210), chipc=(255, 206, 70), maxw=470, maxh=520, pcx=440, pcy=640, ang=-7,
                prx=858, pry=420, cx=872, cy=772,
                doodles=[("star", 985, 610, 30, (255, 206, 70), 12), ("heart", 105, 905, 30, (240, 90, 130), -14),
                         ("bolt", 640, 920, 34, (120, 190, 255), 10), ("dot", 110, 300, 16, (130, 220, 170), 0)],
                bnc=(124, 70, 210), tick=(124, 70, 210), cardacc=(124, 70, 210))),
    ("BQ", dict(out="02_baby_toilet_seat", img=HQ + "28.png", tag="POTTY TRAINING", head=["Potty training,", "one brave step at a time"],
                title="Soft Cushioned Baby Toilet Seat Reducer with Handles", bn="বাচ্চার পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট",
                feats=["Soft cushioned seat", "Secure handles to hold on", "Splash guard, easy to clean", "For 18 months and above"],
                price=800, regular=1000, chip=["18 mo+", "age"],
                bg=(214, 236, 250), wall=(240, 249, 255), ink=(26, 40, 70), acc=(40, 110, 200), h2c=(40, 110, 200), tagc=(40, 110, 200),
                awning=[(40, 110, 200), (255, 255, 255)], post=(30, 80, 150), wood=(238, 176, 110),
                bunting=[(255, 196, 70), (240, 110, 130), (110, 200, 160)],
                tagcol=(255, 196, 70), chipc=(240, 110, 130), pcx=380, maxw=540, maxh=420, tx=862, ty=555, sy=815, sx=930, sang=8,
                bnc=(40, 110, 200), tick=(40, 110, 200), cardacc=(40, 110, 200))),
    ("BQ", dict(out="03_winter_flask_stall", tag="WINTER FLASKS", head=["Hot tea all day,", "pick your flask"],
                title="Winter flasks: 316 bottle, Big Mac cup, Smart LED bottle", bn="শীতে গরম চা কফির জন্য পছন্দের ফ্লাস্ক বেছে নিন",
                feats=["316 stainless steel bottle and cup", "Big Mac cup with handle and straw", "LED temperature display lid", "Order online or inbox"],
                items=[dict(img=HQ + "17.png", name="Bottle 700 ml", price=800, regular=1100, mw=150, mh=325),
                       dict(img=HQ + "15.png", name="Big Mac Cup 1000 ml", price=1000, regular=1300, mw=250, mh=325),
                       dict(img=HQ + "19.png", name="LED Bottle 500 ml", price=350, regular=700, mw=230, mh=300)],
                xs=[230, 540, 850],
                bg=(32, 52, 46), wall=(250, 240, 222), ink=(22, 30, 28), acc=(232, 92, 58), h1c=(255, 255, 255), h2c=(255, 196, 90),
                tagc=(255, 196, 90), awning=[(232, 92, 58), (250, 240, 222)], post=(120, 60, 40), wood=(170, 104, 62),
                tagcol=(255, 196, 90), counter_y=880, ah=58, an=12, tyo=100, th=136,
                bnc=(200, 70, 40), tick=(200, 70, 40), cardacc=(200, 70, 40))),
    ("BR", dict(out="04_elephant_plush", img=HQ + "25.png", tag="SOFT TOY GIFT", head=["The softest", "winter hug"],
                title="617 Elephant Plush Soft Toy, 18 inch", bn="ছোট্ট সোনার জন্য নরম তুলতুলে হাতির সফট টয়",
                feats=["18 inch size", "Super soft and huggable", "A sweet gift for kids", "Order online or inbox"],
                price=750, regular=1100, chip=["18 inch", "soft toy"],
                bg=(198, 232, 214), sheet=(242, 252, 246), ink=(28, 48, 44), acc=(238, 104, 92), h2c=(238, 104, 92),
                tagc=(28, 110, 90), pricec=(238, 104, 92), chipc=(255, 214, 90), maxw=470, maxh=560, pcx=440, pcy=650, ang=5,
                prx=870, pry=430, cx=870, cy=780,
                doodles=[("heart", 985, 615, 32, (240, 110, 150), 10), ("star", 110, 910, 30, (255, 200, 60), -10),
                         ("dot", 650, 925, 18, (110, 170, 240), 0), ("heart", 120, 300, 22, (238, 104, 92), -12)],
                bnc=(28, 110, 90), tick=(28, 110, 90), cardacc=(28, 110, 90))),
    ("BQ", dict(out="05_awei_ka5_speaker", img=HQ + "14.png", tag="BLUETOOTH SPEAKER", head=["Winter night adda?", "Bring 20W sound"],
                title="Awei KA5 20W Portable Bluetooth Speaker", bn="শীতের রাতের আড্ডা জমাতে ২০ ওয়াটের ব্লুটুথ স্পিকার",
                feats=["10W x 2 output power", "2400mAh battery", "IPX5 waterproof", "Bluetooth 5.3"],
                price=2525, regular=2849, chip=["20W", "output"],
                bg=(26, 30, 64), wall=(44, 52, 104), ink=(14, 16, 34), acc=(255, 196, 60), h1c=(255, 255, 255), h2c=(255, 196, 60),
                tagc=(255, 196, 60), awning=[(255, 196, 60), (240, 84, 96)], post=(240, 84, 96), wood=(120, 86, 170),
                bunting=[(255, 255, 255), (120, 210, 255), (255, 196, 60)],
                tagcol=(255, 255, 255), chipc=(120, 210, 255), pcx=390, maxw=340, maxh=440, tx=862, ty=555, sx=930, sy=815, sang=8,
                bnc=(60, 70, 160), tick=(60, 70, 160), cardacc=(60, 70, 160))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
