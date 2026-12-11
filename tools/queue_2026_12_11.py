"""Queue 11 Dec 2026 image posts (style set 36). No Reels (owner request 2 Dec 2026)."""
import json, os, re
from hashtags import pick, retag

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = "2026-12-11"; B = f"posts/batch-{D}/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"

posts = [
    ("11:30", "awei-t108-earbuds-under-1000-enc-playing-card", "01_awei_t108_earbuds.jpg", ("earbuds", "awei"),
     """🎧 Wireless earbuds under 1,000৳ with ENC for clear calls, 13mm drivers and up to 20 hours with the case: Awei T108, 950৳

Awei T108 Wireless Earbuds (Official), Black
কম দামে ক্লিয়ার কলের অফিসিয়াল ইয়ারবাড।

✔️ ENC for clear calls
✔️ 13mm driver
✔️ Up to 6 hours (buds) and 20 hours with the case
✔️ Bluetooth 5.3, USB Type-C

💰 Price: 950৳ (regular 1,199৳)

Calls or music: what do you use your earbuds for most? 👇"""),
    ("13:30", "baby-care-kit-10-pc-minitree-mumpot-playing-cards", "02_baby_care_kit_mumpot.jpg", ("baby", "minitree"),
     """👶 New baby essentials from 400৳: 10 piece baby care kit and Minitree duckbill Mumpot 280 ml, both in pink or sky blue

New baby essentials
নতুন বাবুর জন্য বেবি কেয়ার কিট আর মাম্পট।

1️⃣ 10 Pc Baby Care Kit
✔️ Nail care tools, hair brush and comb
✔️ Thermometer and nasal aspirator
✔️ Compact, organized box, a lovely gift for new parents 🎁
💰 480৳ (regular 650৳)

2️⃣ Minitree Duckbill Mumpot 280 ml
✔️ Soft duckbill spout, two easy grip handles
✔️ Playful cartoon design
✔️ For babies 3+ months
💰 400৳ (regular 550৳)

Pink or sky blue for your little one? Comment below 💕"""),
    ("16:30", "insulated-lunch-box-2-6l-snow-globe-hot-lunch", "03_insulated_lunch_box.jpg", ("lunchbox", None),
     """🍱 Insulated lunch box 2.6L with food grade stainless steel interior, keeps meals hot or cold for up to 12 hours, 3,000৳

Premium 3 Layer Stainless Steel Insulated Lunch Box
অফিসে গরম খাবার নিতে স্টিলের লাঞ্চ বক্স।

✔️ Keeps meals hot or cold for up to 12 hours
✔️ 2.6L large capacity
✔️ Food grade stainless steel interior
✔️ Leak proof design
✔️ Easy carry handle
✔️ For work, school, travel and picnics

💰 Price: 3,000৳ (regular 4,500৳)

What is your favourite winter lunch: khichuri or rice and curry? 👇"""),
    ("20:00", "oraimo-necklace-lite-neckband-30-hours-playing-card", "04_oraimo_necklace_lite.jpg", ("neckband", "oraimo"),
     """🎧 Wireless neckband with up to 30 hours playtime, ENC noise cancellation in calls and dual device connectivity: Oraimo Necklace Lite, 1,300৳

Oraimo Necklace Lite ENC Wireless Neckband (Official)
সারাদিন গান শুনুন ওরাইমো নেকব্যান্ডে।

✔️ Up to 30 hours playtime
✔️ ENC noise cancellation in calls
✔️ Dual device connectivity
✔️ Call vibration alert
✔️ 220mAh battery

💰 Price: 1,300৳ (regular 1,485৳)

Neckband or earbuds: which team are you? 👇"""),
    ("21:30", "big-teddy-bear-22-inch-snow-globe-winter-hug", "05_big_teddy_bear.jpg", ("toys", None),
     """🧸 22 inch big teddy bear, super soft premium plush, a warm winter gift for kids or someone special, 1,150৳

22" Big Teddy Bear
শীতের রাতে প্রিয়জনকে দিন বড় টেডি বিয়ার।

✔️ 22 inch big size
✔️ Super soft premium plush
✔️ Perfect for cuddling and decorating
✔️ A lovely gift for any special occasion

💰 Price: 1,150৳ (regular 2,000৳)

Who deserves a big soft hug this winter? Tag them 👇"""),
]

qp = os.path.join(ROOT, "scheduler/queue.json")
q = json.load(open(qp, encoding="utf-8"))
ids = {e["id"] for e in q}
sets = set()
for t, slug, fn, (cat, brand), body in posts:
    pid = f"{D}-{slug}"
    tags = pick(cat, brand=brand, seed=pid)
    cap = retag(body + "\n\n" + CTA, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap, pid
    assert "#EverydayCart" not in cap and "#Reels" not in cap
    assert os.path.exists(os.path.join(ROOT, B + fn)), fn
    sets.add(tuple(sorted(tags)))
    if pid in ids: continue
    q.append({"id": pid, "time": f"{D}T{t}:00+06:00", "type": "image", "media": [B + fn], "caption": cap,
              "networks": ["facebook", "instagram"]})
    print(t, pid, " ".join(tags))
assert len(sets) == len(posts)
json.dump(q, open(qp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
