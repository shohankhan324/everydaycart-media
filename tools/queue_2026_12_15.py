"""Queue the 15 Dec 2026 image posts (5 hashtags each, no dashes)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
B = "posts/batch-2026-12-15/"
POSTS = [
("2026-12-15-oraimo-watch-5-lite-calling-smartwatch-vending-machine", "11:30", B + "01_oraimo_watch_5_lite.jpg", "smartwatch", "oraimo",
"""⌚ Calling smart watch with HD voice calls, 2.01" HD display, IP68 and up to 7 days battery: Oraimo Watch 5 Lite, 1,650৳

Oraimo Watch 5 Lite Smart Watch (Official)
ব্যাগে ফোন থাকলেও হাতেই কল ধরুন স্মার্ট ওয়াচে।

✔️ HD voice in calls
✔️ 2.01" HD display
✔️ AI generated watch faces
✔️ IP68 dust and water resistance
✔️ 105+ sports modes
✔️ Up to 7 days battery life

💰 Price: 1,650৳ (regular 1,870৳)

Where is your phone right now: pocket, bag or desk? 👇"""),
("2026-12-15-baby-feeding-picks-minitree-120ml-mumpot-wide-neck-vending", "13:30", B + "02_baby_feeding_picks.jpg", "babyfeed", "minitree",
"""🍼 Baby feeding picks from 400৳: Minitree 120 ml training bottle, Minitree duckbill Mumpot 280 ml and Wide Neck Baby Feeder

Choose a feeder for your baby
বেবি ফিডার আর মাম্পট থেকে পছন্দেরটা বেছে নিন।

A1️⃣ Minitree 120 ml Baby Feeding Bottle
✔️ Training bottle with ergonomic handles
✔️ Easy grip textured body, nipple cover
✔️ For babies 6+ months
💰 450৳ (regular 600৳)

A2️⃣ Minitree Duckbill Mumpot 280 ml
✔️ Soft duckbill spout, two easy grip handles
✔️ Pink or sky blue, for babies 3+ months
💰 400৳ (regular 550৳)

A3️⃣ Wide Neck Baby Feeder
✔️ Soft anti colic silicone nipple
✔️ BPA free, food grade PP
✔️ Wide neck for easy filling and cleaning
💰 450৳ (regular 700৳)

Which slot would you pick: A1, A2 or A3? 👇"""),
("2026-12-15-have-a-good-time-tumbler-750ml-paper-cut-winter-night", "16:30", B + "03_have_a_good_time_tumbler.jpg", "tumbler", None,
"""☕ 750 ml insulated stainless steel tumbler in pastel pink with a secure lid and carry handle: Have a Good Time Tumbler, 1,000৳

Have a Good Time Insulated Steel Thermal Tumbler, Pastel Pink
শীতের সন্ধ্যার চায়ের জন্য পিংক টাম্বলার।

✔️ 750 ml capacity
✔️ Insulated stainless steel
✔️ Secure lid
✔️ Convenient carry handle
✔️ For work, university and travel

💰 Price: 1,000৳ (regular 1,200৳)

Evening tea or coffee: what goes in yours? ☕👇"""),
("2026-12-15-oraimo-spacebuds-lite-earbuds-40-hours-vending-machine", "20:00", B + "04_oraimo_spacebuds_lite.jpg", "earbuds", "oraimo",
"""🎧 Wireless earbuds with up to 40 hours playtime with case, Sound360 spatial audio and AI call noise cancellation: Oraimo SpaceBuds Lite, 1,310৳

Oraimo SpaceBuds Lite (Official)
লম্বা জার্নিতে গান শুনুন অফিসিয়াল ওরাইমো ইয়ারবাডে।

✔️ Up to 40 hours playtime with case
✔️ Sound360 spatial audio
✔️ AI call noise cancellation
✔️ 10mm driver
✔️ Bluetooth 5.4, IPX4 waterproof

💰 Price: 1,310৳ (regular 1,496৳)

Music, podcast or calls: what keeps you company on the ride home? 🚌👇"""),
("2026-12-15-portable-bbq-grill-paper-cut-winter-rooftop", "21:30", B + "05_portable_bbq_grill.jpg", "bbq", None,
"""🔥 Portable BBQ grill machine with steel body, adjustable charcoal tray and manual air blower for rooftop BBQ nights, 5,500৳

Portable BBQ Grill Machine
শীতের রাতে ছাদে বারবিকিউ পার্টির জন্য পোর্টেবল গ্রিল।

✔️ Durable steel body
✔️ Adjustable charcoal tray
✔️ Manual air blower for heat control
✔️ For picnics, camping and rooftop BBQ

💰 Price: 5,500৳ (regular 9,500৳)

Tag the friend who brings the chicken to your BBQ night 🍢👇"""),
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
    assert "#EverydayCart" not in cap and "#Reels" not in cap
    sets.append(tuple(tags))
    if pid in have: continue
    q.append({"id": pid, "time": f"2026-12-15T{hm}:00+06:00", "type": "image", "media": [media], "caption": cap,
              "networks": ["facebook", "instagram"]})
    print(pid, tags)
assert len(set(sets)) == len(sets)
q.sort(key=lambda p: p["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
