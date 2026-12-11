"""Everyday Cart daily batch, 11 Dec 2026. NEW style set 36 (render_styles36: BU playing card poster, BV snow globe poster).
5 image posts, no Reels (owner request 2 Dec 2026)."""
import os, sys
import render_flat as rf
from render_flat import im, HQ, FL
from render_styles36 import TEMPLATES36 as T
rf.OUTDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "posts", "batch-2026-12-11")) + "/"
os.makedirs(rf.OUTDIR, exist_ok=True)

POSTS = [
    ("BU", dict(out="01_awei_t108_earbuds", img=HQ + "10.png", tag="WIRELESS EARBUDS", head=["Clear calls, ace sound:", "earbuds under Tk 1,000"],
                title="Awei T108 Wireless Earbuds (Official), Black", bn="কম দামে ক্লিয়ার কলের অফিসিয়াল ইয়ারবাড",
                feats=["ENC for clear calls", "13mm driver", "Up to 20 hours with case", "Bluetooth 5.3, Type-C"],
                price=950, regular=1199, chip=["20 hrs", "with case"], rank="A", suit="spade",
                bg=(34, 66, 170), ink=(20, 22, 44), acc=(255, 206, 60), h1c=(255, 255, 255), h2c=(255, 206, 60), tagc=(255, 206, 60),
                suitc=(20, 22, 44), edge=(34, 66, 170), back1=(255, 206, 60), back2=(240, 84, 84),
                pricec=(240, 84, 84), chipc=(255, 206, 60), cardacc=(34, 66, 170), tick=(34, 66, 170), bnc=(34, 66, 170))),
    ("BU", dict(out="02_baby_care_kit_mumpot", tag="BABY CARE", head=["New baby essentials,", "from Tk 400"],
                title="10 Pc Baby Care Kit and Minitree Duckbill Mumpot 280 ml", bn="নতুন বাবুর জন্য বেবি কেয়ার কিট আর মাম্পট",
                feats=["Kit: nail care and thermometer", "Kit: hair brush and comb", "Mumpot: soft duckbill spout", "Both in pink or sky blue"],
                items=[dict(img=FL + "baby_kit_stack.png", name="10 Pc Baby Care Kit", price=480, regular=650, rank="A", suit="heart",
                            suitc=(230, 70, 120), edge=(255, 160, 190), pillc=(230, 70, 120), mw=300, mh=330),
                       dict(img=HQ + "20.png", name="Minitree Mumpot 280 ml", price=400, regular=550, rank="K", suit="diamond",
                            suitc=(40, 140, 220), edge=(140, 200, 245), pillc=(40, 140, 220), mw=380, mh=340, pdy=0)],
                xs=[300, 780], cw=420, ch=600, angs=[6, -6],
                chip=["2 colours", "pink or sky"], qx=540, qy=888, qr=96, chipc=(255, 206, 80),
                bg=(255, 186, 210), ink=(70, 30, 70), acc=(230, 70, 120), h1c=(70, 30, 70), h2c=(200, 40, 110), tagc=(70, 30, 70),
                latc=(255, 204, 222), cardacc=(200, 40, 110), tick=(200, 40, 110), bnc=(190, 40, 110))),
    ("BV", dict(out="03_insulated_lunch_box", img=HQ + "26.png", tag="INSULATED LUNCH BOX", head=["Cold outside,", "hot lunch inside"],
                title="Premium 3 Layer Stainless Steel Insulated Lunch Box", bn="অফিসে গরম খাবার নিতে স্টিলের লাঞ্চ বক্স",
                feats=["Hot or cold up to 12 hours", "2.6L large capacity", "Food grade steel interior", "Leak proof, carry handle"],
                price=3000, regular=4500, chip=["2.6L", "capacity"], chip2=["12 hrs", "hot or cold"], maxw=330, maxh=330, sink=40,
                bg=(20, 96, 112), ink=(14, 34, 44), acc=(255, 210, 100), h1c=(255, 255, 255), h2c=(255, 210, 100), tagc=(255, 210, 100),
                glass=(190, 232, 236), base=(232, 96, 70), plate=(255, 222, 130), chipc=(255, 210, 100), chip2c=(255, 255, 255),
                seed=11, cardacc=(20, 96, 112), tick=(20, 96, 112), bnc=(20, 96, 112))),
    ("BU", dict(out="04_oraimo_necklace_lite", img=HQ + "04.png", tag="WIRELESS NECKBAND", head=["The king of all day music:", "up to 30 hours"],
                title="Oraimo Necklace Lite ENC Wireless Neckband (Official)", bn="সারাদিন গান শুনুন ওরাইমো নেকব্যান্ডে",
                feats=["ENC noise cancellation in calls", "Dual device connectivity", "Call vibration alert", "220mAh battery"],
                price=1300, regular=1485, chip=["30 hrs", "playtime"], rank="K", suit="club", maxh=440,
                bg=(18, 104, 74), ink=(14, 30, 26), acc=(255, 150, 170), h1c=(255, 255, 255), h2c=(255, 196, 90), tagc=(255, 196, 90),
                suitc=(14, 30, 26), edge=(18, 104, 74), back1=(255, 150, 170), back2=(255, 196, 90),
                pricec=(236, 80, 110), chipc=(255, 196, 90), cardacc=(18, 104, 74), tick=(18, 104, 74), bnc=(18, 104, 74))),
    ("BV", dict(out="05_big_teddy_bear", img=HQ + "06.png", tag="SOFT TOY GIFT", head=["A big soft hug", "for winter nights"],
                title='22" Big Teddy Bear', bn="শীতের রাতে প্রিয়জনকে দিন বড় টেডি বিয়ার",
                feats=["22 inch big size", "Super soft premium plush", "Perfect for cuddling", "A lovely gift for anyone"],
                price=1150, regular=2000, chip=["22 inch", "big size"], chip2=["Super", "soft plush"], maxw=380, maxh=400, sink=60,
                bg=(44, 42, 104), ink=(20, 18, 44), acc=(255, 160, 190), h1c=(255, 255, 255), h2c=(255, 160, 190), tagc=(255, 160, 190),
                glass=(206, 214, 250), base=(240, 110, 150), plate=(255, 226, 140), chipc=(255, 160, 190), chip2c=(255, 226, 140),
                seed=21, cardacc=(70, 60, 160), tick=(70, 60, 160), bnc=(70, 60, 160))),
]

if __name__ == "__main__":
    keys = sys.argv[1:]
    for kind, p in POSTS:
        if keys and p["out"][:2] not in keys: continue
        if "img" in p and isinstance(p["img"], str): p["img"] = im(p["img"])
        for it in p.get("items", []):
            if isinstance(it["img"], str): it["img"] = im(it["img"])
        T[kind](p)
