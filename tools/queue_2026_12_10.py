"""Queue 10 Dec 2026 image posts (style set 35). No Reels (owner request 2 Dec 2026)."""
import json, os, re
from hashtags import pick, retag

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = "2026-12-10"; B = f"posts/batch-{D}/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"

posts = [
    ("11:30", "oraimo-watch-5-lite-calling-smartwatch-echo-wrist-calls", "01_oraimo_watch_5_lite.jpg", ("smartwatch", "oraimo"),
     """⌚ Calling smart watch with HD voice calls, 2.01" HD display, IP68 and up to 7 days battery: Oraimo Watch 5 Lite, 1,650৳

Oraimo Watch 5 Lite Smart Watch (Official)
হাতেই কল ধরুন অফিসিয়াল ওরাইমো স্মার্ট ওয়াচে।

✔️ HD voice in calls
✔️ 2.01" HD display
✔️ AI generated watch faces
✔️ IP68 dust and water resistance
✔️ 105+ sports modes
✔️ Up to 7 days battery life

💰 Price: 1,650৳ (regular 1,870৳)

Which sports mode would you try first? 👇"""),
    ("13:30", "baby-feeding-bottles-450-minitree-120ml-tritan-wide-neck-arcade", "02_baby_bottles_collection.jpg", ("babyfeed", "minitree"),
     """🍼 Baby feeding bottles, all at 450৳: Minitree 120 ml training bottle, Minitree Tritan 7 oz bottle and Wide Neck Baby Feeder

Baby bottles, all at 450৳
সোনামণির জন্য পছন্দের বেবি ফিডার বেছে নিন।

1️⃣ Minitree 120 ml Baby Feeding Bottle
✔️ Training bottle with ergonomic handles
✔️ Easy grip textured body, nipple cover
✔️ For babies 6+ months
💰 450৳ (regular 600৳)

2️⃣ Minitree Tritan Baby Bottle (7 oz)
✔️ BPA free Tritan, 210 ml
✔️ Soft nipple and easy grip handles
✔️ For babies 3+ months
💰 450৳ (regular 650৳)

3️⃣ Wide Neck Baby Feeder
✔️ Soft anti colic silicone nipple
✔️ BPA free, food grade PP
✔️ Wide neck for easy filling and cleaning
💰 450৳ (regular 700৳)

Choose your bottle: comment 1, 2 or 3 👇"""),
    ("16:30", "have-a-good-time-thermal-tumbler-750ml-echo-tea", "03_have_a_good_time_tumbler.jpg", ("tumbler", None),
     """☕ 750 ml insulated stainless steel tumbler with a secure lid and carry handle for hot tea on class and office days: Have a Good Time Tumbler, 1,000৳

Have a Good Time Insulated Steel Thermal Tumbler, Pastel Pink
শীতে গরম চায়ের সঙ্গী স্টিলের টাম্বলার।

✔️ 750 ml capacity
✔️ Insulated stainless steel
✔️ Secure lid
✔️ Convenient carry handle
✔️ Stylish pastel pink design

💰 Price: 1,000৳ (regular 1,200৳)

Milk tea or red tea: what goes in yours? ☕👇"""),
    ("20:00", "oraimo-spacebuds-lite-earbuds-40-hours-arcade", "04_oraimo_spacebuds_lite.jpg", ("earbuds", "oraimo"),
     """🎧 Wireless earbuds with up to 40 hours playtime with case, Sound360 spatial audio and AI call noise cancellation: Oraimo SpaceBuds Lite, 1,310৳

Oraimo SpaceBuds Lite (Official)
লম্বা ব্যাটারির অফিসিয়াল ওরাইমো ইয়ারবাড।

✔️ Up to 40 hours playtime with case
✔️ Sound360 spatial audio
✔️ AI call noise cancellation
✔️ 10mm driver
✔️ Bluetooth 5.4, IPX4 waterproof

💰 Price: 1,310৳ (regular 1,496৳)

Level up: what is on your playlist tonight? 🎶👇"""),
    ("21:30", "portable-bbq-grill-echo-rooftop-winter-nights", "05_portable_bbq_grill.jpg", ("bbq", None),
     """🔥 Portable BBQ grill machine with steel body, adjustable charcoal tray and manual air blower for rooftop BBQ on winter nights, 5,500৳

Portable BBQ Grill Machine
শীতের রাতে ছাদে বারবিকিউ জমাতে পোর্টেবল গ্রিল।

✔️ Durable steel body
✔️ Adjustable charcoal tray
✔️ Manual air blower for heat control
✔️ For picnics, camping and rooftop BBQ

💰 Price: 5,500৳ (regular 9,500৳)

Chicken or beef on your first BBQ night? 🍢👇"""),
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
