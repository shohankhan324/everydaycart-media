"""Queue 4 Dec 2026 posts (5 images, NEW style set 29, no Reels per owner). Exactly 5 hashtags each, no dashes."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
D = "2026-12-04"
B = "posts/batch-2026-12-04/"
POSTS = [
 dict(slug="colmi-p81-calling-smartwatch-cold-morning-walk", time="11:30", type="image", media=[B + "01_colmi_p81_watch.jpg"], cat="smartwatch", brand="colmi", cap=
"""⌚ Calling smart watch with 1.9 inch HD display, Bluetooth calling, 100+ sports modes and IP68 water resistance: COLMI P81, 1,350৳

COLMI P81 Calling Smartwatch
শীতের সকালের হাঁটায় ফোন পকেটে রেখে কল ধরুন স্মার্ট ওয়াচেই।

✔️ 1.9 inch HD display
✔️ Bluetooth calling
✔️ 100+ sports modes
✔️ IP68 water resistance
✔️ 300mAh battery

💰 Price: 1,350৳ (regular 1,540৳)

Do you still go for a walk on cold winter mornings? 🌫️👇
"""),
 dict(slug="baby-toilet-seat-reducer-potty-training-without-fear", time="13:30", type="image", media=[B + "02_baby_toilet_seat.jpg"], cat="baby", brand=None, cap=
"""🚽 Baby toilet seat reducer with soft cushion, secure handles and splash guard to make potty training easier, 800৳

Soft Cushioned Baby Toilet Seat Reducer with Handles
বাচ্চার পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট।

✔️ Soft cushioned seat
✔️ Secure handles to hold on
✔️ Splash guard
✔️ Waterproof, easy to clean
✔️ For 18 months and above

💰 Price: 800৳ (regular 1,000৳)

Parents, at what age did you start potty training? Share your tips 💕👇
"""),
 dict(slug="winter-flask-trio-thermal-bottle-big-mac-cup-tumbler", time="16:30", type="image", media=[B + "03_winter_flask_trio.jpg"], cat="bottle", brand=None, cap=
"""☕ Winter flasks for hot tea and coffee from 800৳: thermal bottle 700 ml, Big Mac thermos cup 1000 ml and premium thermal tumbler 860 ml

Hot tea all day, pick your flask
শীতে গরম চা কফির জন্য পছন্দের ফ্লাস্ক বেছে নিন।

1️⃣ 316 Stainless Steel Thermal Bottle, 700 ml
✔️ 316 stainless steel
✔️ Safety lock lid
💰 800৳ (regular 1,100৳)

2️⃣ Big Mac 316 Stainless Steel Thermos Cup, 1000 ml
✔️ 316 stainless steel
✔️ Handle and straw, leak resistant lid
💰 1,000৳ (regular 1,300৳)

3️⃣ Premium Thermal Tumbler, 860 ml
✔️ Double wall vacuum insulation
✔️ Reusable straw, leak resistant lid, side handle
💰 800৳ (regular 1,200৳)

Which one is yours this winter? Comment 1, 2 or 3 👇
"""),
 dict(slug="awei-t88-earbuds-under-1000-anc-ipx6", time="20:00", type="image", media=[B + "04_awei_t88_earbuds.jpg"], cat="earbuds", brand="awei", cap=
"""🎧 Wireless earbuds under 1,000৳ with ANC support, IPX6 water resistance and Bluetooth 5.4: Awei T88, 990৳

Awei T88 Wireless Earbuds, Black
কম দামে ভালো ইয়ারবাড খুঁজছেন? দাম মাত্র ৯৯০ টাকা।

✔️ ANC support
✔️ 10mm driver unit
✔️ IPX6 water resistant
✔️ Bluetooth 5.4, touch control
✔️ 1 hour fast charging

💰 Price: 990৳ (regular 1,450৳)

What is your budget for earbuds? Tell us below 👇
"""),
 dict(slug="elephant-plush-18-inch-cosy-winter-hugs", time="21:30", type="image", media=[B + "05_elephant_plush.jpg"], cat="toys", brand=None, extra="#KidsGift", cap=
"""🐘 Elephant plush soft toy, 18 inch, super soft and huggable: a sweet winter gift for kids and loved ones, 750৳

617 Elephant Plush Soft Toy (18 inch)
ছোট্ট সোনার জন্য নরম তুলতুলে হাতির সফট টয়, মিষ্টি একটা উপহার।

✔️ 18 inch size
✔️ Super soft and huggable
✔️ A sweet gift for kids and loved ones

💰 Price: 750৳ (regular 1,100৳)

Who would you give this cosy hug to? Tag them 🤗👇
"""),
]
q = json.load(open("scheduler/queue.json")); ids = {e["id"] for e in q}; sets = []
for p in POSTS:
    pid = f"{D}-{p['slug']}"; assert pid not in ids, pid
    tags = pick(p["cat"], brand=p["brand"], seed=pid, extra=p.get("extra"))
    sets.append(tuple(sorted(tags)))
    cap = retag(p["cap"].rstrip() + "\n\n" + CTA, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap and "#EverydayCart" not in cap and "#Reels" not in cap
    for m in p["media"]: assert os.path.exists(m), m
    e = {"id": pid, "time": f"{D}T{p['time']}:00+06:00", "type": p["type"], "media": p["media"], "caption": cap, "networks": ["facebook", "instagram"]}
    q.append(e); print(pid, tags)
assert len(set(sets)) == len(sets)
q.sort(key=lambda e: e["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
