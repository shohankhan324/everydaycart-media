"""Queue 6 Dec 2026 posts (5 images, NEW style set 31, no Reels per owner). Exactly 5 hashtags each, no dashes."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
D = "2026-12-06"
B = "posts/batch-2026-12-06/"
POSTS = [
 dict(slug="oraimo-watch-5-lite-calling-smartwatch-your-move", time="11:30", type="image", media=[B + "01_oraimo_watch_5_lite.jpg"], cat="smartwatch", brand="oraimo", cap=
"""⌚ Calling smart watch with 2.01" HD display, HD voice calls, IP68 and up to 7 days battery: Oraimo Watch 5 Lite, 1,650৳

Oraimo Watch 5 Lite Smart Watch (Official)
ফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে।

✔️ 2.01" HD display
✔️ HD voice in calls
✔️ AI generated watch faces
✔️ IP68 dust and water resistance
✔️ 105+ sports modes
✔️ Up to 7 days battery life

💰 Price: 1,650৳ (regular 1,870৳)

Your move: which watch face would you pick first? 👇
"""),
 dict(slug="minitree-baby-feeding-bottles-mumpot-little-hands-first-sips", time="13:30", type="image", media=[B + "02_minitree_feeding_collection.jpg"], cat="babyfeed", brand="minitree", cap=
"""🍼 Minitree baby feeding bottles and duckbill mumpot from 400৳: Tritan bottle 7 oz, 120 ml training bottle and Mumpot 280 ml

Little hands, first sips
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

Which one fits your little one right now? Comment 1, 2 or 3 👇
"""),
 dict(slug="have-a-good-time-thermal-tumbler-750ml-tea-break", time="16:30", type="image", media=[B + "03_have_a_good_time_tumbler.jpg"], cat="tumbler", brand=None, cap=
"""☕ Insulated stainless steel tumbler 750 ml for hot tea and coffee, with secure lid and carry handle: Have a Good Time Tumbler, 1,000৳

Have a Good Time Insulated Steel Thermal Tumbler, Pastel Pink
শীতে গরম চা কফির জন্য স্টিলের টাম্বলার।

✔️ 750 ml capacity
✔️ Insulated stainless steel
✔️ Secure lid
✔️ Convenient carry handle
✔️ For work, university, travel and outdoor days

💰 Price: 1,000৳ (regular 1,200৳)

Tea or coffee in your tumbler this winter? ☕👇
"""),
 dict(slug="oraimo-necklace-lite-neckband-30-hours-folk-frame", time="20:00", type="image", media=[B + "04_oraimo_necklace_lite.jpg"], cat="neckband", brand="oraimo", cap=
"""🎧 Wireless neckband with up to 30 hours playtime, ENC for clear calls and dual device connectivity: Oraimo Necklace Lite, 1,300৳

Oraimo Necklace Lite ENC Wireless Neckband (Official)
সারাদিন গান আর কলের জন্য হালকা নেকব্যান্ড।

✔️ Up to 30 hours playtime
✔️ ENC noise cancellation in calls
✔️ Dual device connectivity
✔️ Call vibration alert
✔️ 220mAh battery

💰 Price: 1,300৳ (regular 1,485৳)

What do you listen to most: music, podcasts or calls? 👇
"""),
 dict(slug="portable-bbq-grill-ludo-adda-rooftop-night", time="21:30", type="image", media=[B + "05_portable_bbq_grill.jpg"], cat="bbq", brand=None, cap=
"""🔥 Portable BBQ grill machine with adjustable charcoal tray and manual air blower for winter rooftop BBQ nights, 5,500৳

Portable BBQ Grill Machine
শীতের রাতে ছাদে বারবিকিউ পার্টির জন্য পোর্টেবল বারবিকিউ গ্রিল।

✔️ Durable steel body
✔️ Adjustable charcoal tray
✔️ Manual air blower for heat control
✔️ For picnics, camping and rooftop BBQ

💰 Price: 5,500৳ (regular 9,500৳)

Ludo or cards while the BBQ is on the grill? 🎲👇
"""),
]

q = json.load(open("scheduler/queue.json"))
assert not any(e["time"].startswith(D) for e in q), "today already queued"
sets = set()
for p in POSTS:
    pid = f"{D}-{p['slug']}"
    tags = pick(p["cat"], brand=p["brand"], seed=pid)
    cap = retag(p["cap"].rstrip() + "\n\n" + CTA, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap, pid
    assert "#EverydayCart" not in cap and "#Reels" not in cap
    assert tuple(sorted(tags)) not in sets; sets.add(tuple(sorted(tags)))
    for m in p["media"]: assert os.path.exists(m), m
    q.append({"id": pid, "time": f"{D}T{p['time']}:00+06:00", "type": p["type"], "media": p["media"],
              "caption": cap, "networks": ["facebook", "instagram"]})
    print(pid, tags)
q.sort(key=lambda e: e["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
print("queued", len(POSTS))
