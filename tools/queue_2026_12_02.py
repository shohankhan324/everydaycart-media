"""Queue 2 Dec 2026 posts (5 images, NEW style set 27, no Reels per owner). Exactly 5 hashtags each, no dashes."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
D = "2026-12-02"
B = "posts/batch-2026-12-02/"
POSTS = [
 dict(slug="oraimo-watch-5-lite-calling-smartwatch-take-calls-wrist", time="11:30", type="image", media=[B + "01_oraimo_watch_5_lite.jpg"], cat="smartwatch", brand="oraimo", cap=
"""⌚ Calling smart watch with a 2.01" HD display, HD voice calls, IP68 and up to 7 days battery: Oraimo Watch 5 Lite, 1,650৳

Oraimo Watch 5 Lite Smart Watch (Official)
ফোন পকেটেই থাকুক, কল ধরুন স্মার্ট ওয়াচে।

✔️ 2.01" HD display
✔️ HD voice in calls
✔️ AI generated watch faces
✔️ IP68 dust and water resistance
✔️ 105+ sports modes
✔️ Up to 7 days battery life

💰 Price: 1,650৳ (regular 1,870৳)

Would you take calls from your wrist or keep the phone in hand? 👇
"""),
 dict(slug="minitree-baby-bottles-mumpot-first-bottles-first-sips", time="13:30", type="image", media=[B + "02_minitree_baby_bottles.jpg"], cat="babyfeed", brand="minitree", cap=
"""🍼 Minitree baby feeding bottles and duckbill sippy cup from 400৳: Tritan bottle 7 oz, 120 ml feeding bottle and Mumpot 280 ml

First bottles, first sips
ছোট্ট সোনার জন্য মিনিট্রি বেবি ফিডার আর মাম্পট।

1️⃣ Minitree Tritan Baby Bottle (7 oz)
✔️ BPA free Tritan, 210 ml
✔️ Soft nipple and easy grip handles
✔️ For babies 3+ months
💰 450৳ (regular 650৳)

2️⃣ Minitree 120 ml Baby Feeding Bottle
✔️ Training bottle with ergonomic handles
✔️ Easy grip textured body, nipple cover
✔️ For babies 6+ months
💰 450৳ (regular 600৳)

3️⃣ Minitree Duckbill Mumpot 280 ml
✔️ Soft duckbill spout, two easy grip handles
✔️ For babies 3+ months, Pink or Sky Blue
💰 400৳ (regular 550৳)

Which one does your little one need now? Comment 1, 2 or 3 👇
"""),
 dict(slug="portable-massage-gun-long-day-relax-at-home", time="16:30", type="image", media=[B + "03_massage_gun.jpg"], cat="massage", brand=None, cap=
"""💆 Rechargeable massage gun with 4 interchangeable heads and a quiet motor, portable and lightweight for home, office or gym, 850৳

Portable Rechargeable Massage Gun
লম্বা দিনের পর ঘরেই ম্যাসাজ গানে আরাম নিন।

✔️ 4 interchangeable massage heads
✔️ Powerful yet quiet motor
✔️ Lightweight, ergonomic design
✔️ Rechargeable and portable

💰 Price: 850৳ (regular 1,200৳)

After office or after gym: when do you need it most? 👇
"""),
 dict(slug="big-teddy-bear-22-inch-send-a-soft-hug", time="20:00", type="image", media=[B + "04_big_teddy_bear.jpg"], cat="toys", brand=None, cap=
"""🧸 22 inch big teddy bear, super soft premium plush, a cuddly gift for kids or someone special, 1,150৳

22" Big Teddy Bear
প্রিয়জনকে বড় টেডি বিয়ার উপহার দিন।

✔️ 22 inch big size
✔️ Super soft premium plush
✔️ Perfect for cuddling and decorating
✔️ A lovely gift for any special occasion

💰 Price: 1,150৳ (regular 2,000৳)

Who would you send this big hug to? Tag them 👇
"""),
 dict(slug="oraimo-necklace-lite-neckband-30-hours-music-calls", time="21:30", type="image", media=[B + "05_oraimo_necklace_lite.jpg"], cat="neckband", brand="oraimo", cap=
"""🎧 Wireless neckband with up to 30 hours playtime, ENC for clear calls and dual device connectivity: Oraimo Necklace Lite, 1,300৳

Oraimo Necklace Lite ENC Wireless Neckband (Official)
সারাদিন গান আর কলের জন্য হালকা নেকব্যান্ড।

✔️ Up to 30 hours playtime
✔️ ENC noise cancellation in calls
✔️ Dual device connectivity
✔️ Call vibration alert

💰 Price: 1,300৳ (regular 1,485৳)

Neckband or earbuds: which do you wear all day? 👇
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
