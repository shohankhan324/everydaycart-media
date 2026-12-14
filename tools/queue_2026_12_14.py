"""Queue the 14 Dec 2026 image posts (5 hashtags each, no dashes)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
B = "posts/batch-2026-12-14/"
POSTS = [
("2026-12-14-oraimo-spacebuds-neo-plus-earbuds-postage-stamp", "11:30", B + "01_oraimo_spacebuds_neo.jpg", "earbuds", "oraimo",
"""🎧 Oraimo wireless earbuds with Sound360 spatial audio, low latency game mode and up to 30 hours battery, 1,940৳

Oraimo SpaceBuds Neo+ (Official), Off-White
গেম গান আর কলের জন্য একটাই ইয়ারবাড।

✔️ Sound360 spatial audio
✔️ Low latency game mode
✔️ 2 noise reducing mics for clear calls
✔️ Up to 30 hours battery life
✔️ Bluetooth 5.4, IPX4 water resistant

💰 Price: 1,940৳ (regular 2,189৳)

What do you use earbuds for most: games, music or calls? 👇"""),
("2026-12-14-minitree-tritan-baby-bottle-handles-7oz-gift-tag", "13:30", B + "02_minitree_tritan_bottle.jpg", "babyfeed", "minitree",
"""🍼 BPA free Tritan baby bottle with easy grip handles, 210 ml (7 oz), for babies 3+ months, 450৳

Minitree Tritan Baby Bottle with Handles (7 oz)
ছোট্ট হাতে ধরার মতো হ্যান্ডেলসহ বেবি ফিডার।

✔️ BPA free Tritan
✔️ 210 ml (7 oz) capacity
✔️ Soft nipple
✔️ Easy grip handles
✔️ Lightweight and durable
✔️ For babies 3+ months

💰 Price: 450৳ (regular 650৳)

Parents, is your little one learning to hold the bottle yet? 💕👇"""),
("2026-12-14-winter-trip-luggage-umbrella-led-bottle-stamps", "16:30", B + "03_trip_ready_collection.jpg", "travel", None,
"""🧳 Winter trip packing list: hard shell trolley luggage from 4,000৳, auto folding umbrella 900৳ and Smart LED temperature bottle 350৳

Packing for a winter trip? Three things to take
শীতের ট্যুরে ট্রলি ব্যাগ ছাতা আর ফ্লাস্ক সাথে নিন।

1️⃣ FORKAN Premium Hard Shell Trolley Luggage
✔️ Smooth 360° spinner wheels, lightweight
✔️ 20 inch and 24 inch sizes
💰 From 4,000৳ (regular 5,500৳)

2️⃣ Full Automatic Folding Umbrella
✔️ One press to open and close
✔️ Dual purpose for sun and rain
💰 900৳ (regular 1,400৳)

3️⃣ Smart LED Temperature Bottle, 500 ml
✔️ LED temperature display on the lid
✔️ Double wall insulation, Black and White
💰 350৳ (regular 700৳)

📩 Inbox us for available luggage sizes and colours

Where is your next winter trip? Comment below 👇"""),
("2026-12-14-awei-ka5-20w-bluetooth-speaker-gift-tag", "20:00", B + "04_awei_ka5_speaker.jpg", "speaker", "awei",
"""🔊 20W portable Bluetooth speaker with IPX5 waterproofing and a 2400mAh battery: Awei KA5, 2,525৳

Awei KA5 20W Portable Bluetooth Speaker
শীতের রাতের আড্ডা জমাতে ২০ ওয়াটের ব্লুটুথ স্পিকার।

✔️ 10W x 2 output power
✔️ 2400mAh battery
✔️ 7.5 to 8 hours playback (at 70% volume)
✔️ IPX5 waterproof
✔️ Bluetooth 5.3

💰 Price: 2,525৳ (regular 2,849৳)

Which song plays first at your winter adda? 🎶👇"""),
("2026-12-14-portable-massage-gun-4-heads-postage-stamp", "21:30", B + "05_massage_gun.jpg", "massage", None,
"""💆 Portable rechargeable massage gun with 4 interchangeable heads and a powerful yet quiet motor, 850৳

Portable Rechargeable Massage Gun
ঘরে বসেই আরামের জন্য রিচার্জেবল ম্যাসাজ গান।

✔️ 4 interchangeable massage heads
✔️ Powerful yet quiet motor
✔️ Lightweight ergonomic design
✔️ Rechargeable and portable

💰 Price: 850৳ (regular 1,200৳)

Gym days or long office days: when would you use it? 👇"""),
]
q = json.load(open("scheduler/queue.json"))
have = {p["id"] for p in q}
sets = []
for pid, hm, media, cat, brand, body in POSTS:
    assert os.path.exists(media), media
    tags = pick(cat, brand=brand, seed=pid)
    cap = retag(body + "\n\n" + CTA, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap
    assert "#EverydayCart" not in cap
    sets.append(tuple(tags))
    if pid in have: continue
    q.append({"id": pid, "time": f"2026-12-14T{hm}:00+06:00", "type": "image", "media": [media], "caption": cap,
              "networks": ["facebook", "instagram"]})
    print(pid, tags)
assert len(set(sets)) == len(sets)
q.sort(key=lambda p: p["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
