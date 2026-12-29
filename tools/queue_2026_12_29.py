"""Queue 29 Dec 2026 image posts (no Reels)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-29"; B = "posts/batch-2026-12-29/"
TAIL = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
POSTS = [
 ("11:30", "colmi-p81-calling-smartwatch-bluetooth-calls-product-first", "01_colmi_p81.jpg", "smartwatch", "colmi",
  """⌚ Calling smart watch under 1,500৳ with Bluetooth calling, 1.9 inch HD display and IP68: COLMI P81, 1,350৳

COLMI P81 Calling Smartwatch
ফোন পকেটে রেখেই কল ধরুন এই স্মার্ট ওয়াচে।

✔️ Bluetooth calling
✔️ 1.9 inch HD display
✔️ 100+ sports modes
✔️ IP68 water resistance
✔️ 300mAh battery

💰 Price: 1,350৳ (regular 1,540৳)

New year goal: more steps or fewer missed calls? 👇"""),
 ("13:30", "little-ones-picks-teddy-bear-elephant-toy-minitree-mumpot", "02_soft_toy_baby_picks.jpg", "toys", None,
  """🧸 Soft toys and baby mumpot for little ones from 400৳: 22 inch teddy bear, 18 inch elephant plush toy and Minitree duckbill mumpot

Little Ones Picks
সোনামণির জন্য টেডি বিয়ার, সফট টয় আর মাম্পট।

1️⃣ 22" Big Teddy Bear
✔️ 22 inch big size
✔️ Super soft premium plush
💰 1,150৳ (regular 2,000৳)

2️⃣ 617 Elephant Plush Soft Toy
✔️ 18 inch size
✔️ Super soft and huggable
💰 750৳ (regular 1,100৳)

3️⃣ Minitree Duckbill Mumpot 280 ml
✔️ Soft duckbill spout, two easy grip handles
✔️ Pink or sky blue, for babies 3+ months
💰 400৳ (regular 550৳)

Which one would your little one pick: 1, 2 or 3? 👇"""),
 ("16:30", "portable-massage-gun-4-heads-rechargeable-product-first", "03_massage_gun.jpg", "massage", None,
  """💆 Portable rechargeable massage gun with 4 interchangeable heads and a quiet motor, for home, office or gym: 850৳

Portable Rechargeable Massage Gun
সারাদিনের ক্লান্তি দূর করতে রিচার্জেবল ম্যাসাজ গান।

✔️ 4 interchangeable massage heads
✔️ Powerful yet quiet motor
✔️ Lightweight ergonomic design
✔️ Rechargeable, use at home or on the go

💰 Price: 850৳ (regular 1,200৳)

Neck, shoulders or legs: where would you use it first? 👇"""),
 ("20:00", "big-mac-thermos-cup-1000ml-316-steel-top-demand", "04_big_mac_thermos_cup_1000ml.jpg", "tumbler", None,
  """☕ Big 1000 ml thermos cup (thermal tumbler) in 316 stainless steel with handle and straw: Big Mac Thermos Cup, 1,000৳

Big Mac 316 Stainless Steel Thermos Cup (1000 ml)
শীতে গরম চা কফির জন্য বড় সাইজের ফ্লাস্ক কাপ।

✔️ 316 stainless steel
✔️ 1000 ml large capacity
✔️ Handle and straw
✔️ Leak resistant lid

💰 Price: 1,000৳ (regular 1,300৳)
📩 Inbox us for available colours

How many cups of tea do you drink on a winter day? ☕👇"""),
 ("21:30", "oraimo-spacebuds-lite-40-hours-earbuds-product-first", "05_oraimo_spacebuds_lite.jpg", "earbuds", "oraimo",
  """🎧 Wireless earbuds with up to 40 hours playtime (with case), AI call noise cancellation and Bluetooth 5.4: Oraimo SpaceBuds Lite, 1,310৳

Oraimo SpaceBuds Lite (Official)
লম্বা জার্নিতে গান শুনুন অফিসিয়াল ওরাইমো ইয়ারবাডে।

✔️ Up to 40 hours playtime with case
✔️ AI call noise cancellation
✔️ Bluetooth 5.4

💰 Price: 1,310৳ (regular 1,496৳)

What do you listen to on the way home: music, podcasts or waz? 👇"""),
]
q = json.load(open("scheduler/queue.json"))
ids = {p["id"] for p in q}; sets = []
assert not [p for p in q if p["time"].startswith(D)]
for t, slug, f, cat, brand, body in POSTS:
    pid = f"{D}-{slug}"
    assert pid not in ids and os.path.exists(B + f)
    tags = pick(cat, brand=brand, seed=pid)
    cap = retag(body + "\n\n" + TAIL, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap and "#EverydayCart" not in cap and "#Reels" not in cap
    assert tuple(tags) not in sets; sets.append(tuple(tags))
    q.append({"id": pid, "time": f"{D}T{t}:00+06:00", "type": "image", "media": [B + f], "caption": cap,
              "networks": ["facebook", "instagram"]})
    print(t, pid, tags)
q.sort(key=lambda p: p["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
