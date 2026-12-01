"""Queue 1 Dec 2026 posts (5 images, NEW style set 26, + 1 Reel). Exactly 5 hashtags each, no dashes."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
D = "2026-12-01"
B = "posts/batch-2026-12-01/"
POSTS = [
 dict(slug="awei-t108-enc-earbuds-under-1000-clear-calls", time="11:30", type="image", media=[B + "01_awei_t108_earbuds.jpg"], cat="earbuds", brand="awei", cap=
"""🎧 ENC wireless earbuds under 1,000৳ for clear calls, 13mm drivers and up to 20 hours with the case: Awei T108, 950৳

Awei T108 Wireless Earbuds (Official), Black
কম দামে ক্লিয়ার কলের ইয়ারবাড খুঁজছেন? এটাই আপনার জন্য।

✔️ ENC for clear calls
✔️ 13mm drivers
✔️ Up to 6 hours playback, 20 hours with the case
✔️ Bluetooth 5.3 with USB Type C charging

💰 Price: 950৳ (regular 1,199৳)

Calls or music: what do you use earbuds for most? 👇
"""),
 dict(slug="baby-care-kit-10-pc-newborn-all-in-one-box", time="13:30", type="image", media=[B + "02_baby_care_kit.jpg"], cat="baby", brand=None, cap=
"""👶 10 piece baby care kit for newborns with nail care tools, hair brush, comb, thermometer and nasal aspirator in one box, 480৳

10 Pc Baby Care Kit (Pink and Sky Blue)
নবজাতকের যত্নে দরকারি সব এক বক্সে, ১০ পিসের বেবি কেয়ার কিট।

✔️ Nail care tools
✔️ Hair brush and comb
✔️ Thermometer
✔️ Nasal aspirator
✔️ Compact box, a lovely gift for new parents 🎁

💰 Price: 480৳ (regular 650৳)

Pink or sky blue for your little one? Comment below 💕
"""),
 dict(slug="thermal-water-bottle-600ml-straw-winter-sips", time="16:30", type="image", media=[B + "03_thermal_bottle_600.jpg"], cat="bottle", brand=None, cap=
"""☕ 600 ml thermal water bottle with built in straw, leak proof flip top lid and side handle for winter sips, 800৳

Premium Thermal Water Bottle, 600 ml
শীতে সাথে রাখুন ৬০০ মিলি থার্মাল ফ্লাস্ক।

✔️ Leak proof flip top lid
✔️ Built in straw
✔️ Comfortable side handle
✔️ 600 ml capacity

💰 Price: 800৳ (regular 1,250৳)

Tea, coffee or warm water: what goes in your bottle? 👇
"""),
 dict(slug="reel-winter-office-bag-lunch-box-tumblers", time="18:30", type="reel", cover_ms=1700,
      media=["videos/2026-12-01/1830_reel-winter-office-bag-lunch-box-tumblers.mp4"], cat="lunchbox", brand=None, cap=
"""🍱 Insulated lunch box 2.6L and thermal tumblers for your winter office bag: lunch box 3,000৳, tumblers from 800৳

3 things for your winter office bag
শীতের অফিস ব্যাগে লাঞ্চ বক্স আর টাম্বলার।

1️⃣ Insulated Lunch Box 2.6L, 3 layer stainless steel
✔️ Keeps meals hot or cold for up to 12 hours
💰 3,000৳ (regular 4,500৳)

2️⃣ Premium Thermal Tumbler 860 ml
✔️ Double wall vacuum insulation
✔️ Handle, reusable straw, leak resistant lid
💰 800৳ (regular 1,200৳)

3️⃣ Have a Good Time Tumbler 750 ml
✔️ Insulated stainless steel
✔️ Secure lid and carry handle
💰 1,000৳ (regular 1,200৳)

Which one goes in your bag first? Comment 1, 2 or 3 👇
"""),
 dict(slug="forkan-trolley-luggage-tour-season-pack-in-style", time="20:00", type="image", media=[B + "04_trolley_luggage.jpg"], cat="travel", brand=None, cap=
"""🧳 Hard shell trolley luggage with smooth 360° spinner wheels, lightweight and spacious, 20 and 24 inch sizes, from 4,000৳

FORKAN Premium Hard Shell Trolley Luggage
শীতের ট্যুরে মজবুত ট্রলি ব্যাগ সাথে নিন।

✔️ Durable hard shell body
✔️ Smooth 360° spinner wheels
✔️ Spacious interior
✔️ Lightweight design
✔️ 20 inch and 24 inch sizes

💰 Price: from 4,000৳ (regular 5,500৳)
📩 Inbox us for available sizes and colours

Cox's Bazar, Sylhet or Sajek: where is your winter tour? 👇
"""),
 dict(slug="oraimo-spacebuds-neo-plus-game-mode-30h", time="21:30", type="image", media=[B + "05_oraimo_spacebuds_neo.jpg"], cat="earbuds", brand="oraimo", cap=
"""🎮 Gaming earbuds with low latency game mode, Sound360 spatial audio and up to 30 hours battery: Oraimo SpaceBuds Neo+, 1,940৳

Oraimo SpaceBuds Neo+ (Official), Off White
গেম আর গানের জন্য অফিসিয়াল ওরাইমো ইয়ারবাড।

✔️ Low latency game mode
✔️ Sound360 spatial audio
✔️ 2 noise reducing mics for clear calls
✔️ Up to 30 hours battery life
✔️ Bluetooth 5.4, IPX4 water resistant

💰 Price: 1,940৳ (regular 2,189৳)

Night gaming or night music? Tell us 🎧👇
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
