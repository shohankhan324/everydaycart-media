"""Queue 30 Nov 2026 posts (5 images, NEW style set 25, + 1 Reel). Exactly 5 hashtags each, no dashes."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
D = "2026-11-30"
B = "posts/batch-2026-11-30/"
POSTS = [
 dict(slug="awei-ka5-20w-bluetooth-speaker-every-adda", time="11:30", type="image", media=[B + "01_awei_ka5_speaker.jpg"], cat="speaker", brand="awei", cap=
"""🔊 20W portable Bluetooth speaker with IPX5 waterproofing, 2400mAh battery and Bluetooth 5.3: Awei KA5, 2,525৳

Awei KA5 20W Portable Bluetooth Speaker
আড্ডা জমাতে ২০ ওয়াটের ব্লুটুথ স্পিকার।

✔️ 10W x 2 output power
✔️ 2400mAh battery
✔️ 7.5 to 8 hours playback (at 70% volume)
✔️ IPX5 waterproof
✔️ Bluetooth 5.3

💰 Price: 2,525৳ (regular 2,849৳)

Rooftop, picnic or room: where does your speaker go first? 👇
"""),
 dict(slug="wide-neck-baby-feeder-easy-fill-easy-clean", time="13:30", type="image", media=[B + "02_wide_neck_feeder.jpg"], cat="babyfeed", brand=None, cap=
"""🍼 Wide neck baby feeder, BPA free, with a soft anti colic silicone nipple: easy to fill and easy to clean, 450৳

Wide Neck Baby Feeder
নরম নিপলের বেবি ফিডার, ভরা আর পরিষ্কার করা দুটোই সহজ।

✔️ Soft anti colic silicone nipple
✔️ BPA free, food grade PP
✔️ Wide neck for easy filling and cleaning

💰 Price: 450৳ (regular 700৳)

Tag a new mom or dad who needs this 💕
"""),
 dict(slug="big-mac-1000ml-thermos-cup-hot-tea-winter", time="16:30", type="image", media=[B + "03_big_mac_cup.jpg"], cat="tumbler", brand=None, cap=
"""☕ 1000 ml thermos cup in 316 stainless steel with handle and straw for hot tea and coffee all winter, 1,000৳

Big Mac 316 Stainless Steel Thermos Cup, 1000 ml
শীতে গরম চা কফির জন্য বড় থার্মোস কাপ।

✔️ 316 stainless steel
✔️ 1000 ml capacity
✔️ Handle and straw
✔️ Leak resistant lid

💰 Price: 1,000৳ (regular 1,300৳)

Tea or coffee in your cup this winter? ☕👇
"""),
 dict(slug="reel-oraimo-spacebuds-lite-3-big-things", time="18:30", type="reel", cover_ms=1800,
      media=["videos/2026-11-30/1830_reel-oraimo-spacebuds-lite-3-big-things.mp4"], cat="earbuds", brand="oraimo", cap=
"""🎧 Wireless earbuds with up to 40 hours of music with the case, Sound360 and AI call noise cancellation: Oraimo SpaceBuds Lite, 1,310৳

3 big things in one small case
ছোট্ট কেসে ৩টা বড় সুবিধা, অফিসিয়াল ওরাইমো ইয়ারবাড।

Oraimo SpaceBuds Lite (Official)
✔️ Up to 40 hours playtime with case
✔️ Sound360 spatial audio
✔️ AI call noise cancellation
✔️ Bluetooth 5.4, 10 mm driver
✔️ IPX4 water resistant

💰 Price: 1,310৳ (regular 1,496৳)

How many hours of music a day? Comment A (1 to 2), B (3 to 5) or C (5+) 👇
"""),
 dict(slug="elephant-plush-18-inch-send-a-hug-gift", time="20:00", type="image", media=[B + "04_elephant_plush.jpg"], cat="toys", brand=None, tags=["#OnlineShopBD", "#GiftShopBD", "#SoftToys", "#KidsGift", "#Dhaka"], cap=
"""🐘 Elephant plush soft toy, 18 inch, super soft and huggable: a sweet gift for kids and loved ones, 750৳

617 Elephant Plush Soft Toy (18 inch)
ছোট্ট সোনার জন্য নরম তুলতুলে হাতির সফট টয়, মিষ্টি একটা উপহার।

✔️ 18 inch size
✔️ Super soft and huggable
✔️ A sweet gift for kids and loved ones

💰 Price: 750৳ (regular 1,100৳)

Who gets this hug from you? Tag them 🤗👇
"""),
 dict(slug="portable-bbq-grill-winter-night-rooftop", time="21:30", type="image", media=[B + "05_bbq_grill.jpg"], cat="bbq", brand=None, cap=
"""🔥 Portable BBQ grill machine with adjustable charcoal tray and manual air blower for winter rooftop BBQ nights, 5,500৳

Portable BBQ Grill Machine
শীতের রাতে ছাদে বারবিকিউ পার্টির জন্য পোর্টেবল বারবিকিউ গ্রিল।

✔️ Durable steel body
✔️ Adjustable charcoal tray
✔️ Manual air blower for heat control
✔️ For picnics, camping and rooftop BBQ

💰 Price: 5,500৳ (regular 9,500৳)

Chicken, beef or fish on your grill first? 🍢👇
"""),
]
q = json.load(open("scheduler/queue.json")); ids = {e["id"] for e in q}; sets = []
for p in POSTS:
    pid = f"{D}-{p['slug']}"; assert pid not in ids, pid
    tags = p.get("tags") or pick(p["cat"], brand=p["brand"], seed=pid, extra=p.get("extra"))  # override only with library tags
    sets.append(tuple(sorted(tags)))
    cap = retag(p["cap"].rstrip() + "\n\n" + CTA, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap and "#EverydayCart" not in cap and "#Reels" not in cap
    for m in p["media"]: assert os.path.exists(m), m
    e = {"id": pid, "time": f"{D}T{p['time']}:00+06:00", "type": p["type"], "media": p["media"], "caption": cap, "networks": ["facebook", "instagram"]}
    if "cover_ms" in p: e["cover_ms"] = p["cover_ms"]
    q.append(e); print(pid, tags)
assert len(set(sets)) == len(sets)
q.sort(key=lambda e: e["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
