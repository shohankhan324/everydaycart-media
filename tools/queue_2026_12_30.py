"""Queue 30 Dec 2026 image posts (no Reels)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-30"; B = "posts/batch-2026-12-30/"
TAIL = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
POSTS = [
 ("11:30", "proove-intro-pro-tws-earbuds-led-display-case-product-first", "01_proove_intro_pro.jpg", "earbuds", "proove",
  """🎧 TWS wireless earbuds with an LED display charging case, ENC for clear calls and Bluetooth 5.4: Proove Intro Pro, 2,300৳

Proove Intro Pro (APP) Black TWS (Official)
কেসের ডিসপ্লেতেই দেখে নিন ইয়ারবাডের চার্জ কত আছে।

✔️ LED display charging case
✔️ Transparent ENC for clear calls
✔️ 13mm driver, powerful sound
✔️ Bluetooth 5.4, touch control
✔️ Up to 6 hours playback

💰 Price: 2,300৳

Do you check your earbuds battery before leaving home? 👇"""),
 ("13:30", "baby-feeding-care-picks-minitree-tritan-kodomo-lotion-toothpaste", "02_baby_feeding_care_picks.jpg", "baby", None,
  """🍼 Baby feeding and care products from 280৳: Minitree Tritan baby bottle with handles, Kodomo baby lotion powder 180 ml and Kodomo sugar free baby toothpaste

Baby Feeding and Care Picks
সোনামণির জন্য বেবি ফিডার, লোশন পাউডার আর টুথপেস্ট।

1️⃣ Minitree Tritan Baby Bottle with Handles (7 oz)
✔️ BPA free Tritan, easy grip handles
✔️ 210 ml, for babies 3+ months
💰 450৳ (regular 650৳)

2️⃣ Kodomo Baby Lotion Powder 180 ml
✔️ Dust free, applies as lotion and dries to soft powder
✔️ Extra Mild, for 0+ months
💰 720৳ (regular 880৳)

3️⃣ Kodomo Baby Toothpaste, Orange
✔️ 1000 ppm Fluoride + Xylitol, sugar free
✔️ For kids aged 0.5+ years
💰 280৳ (regular 400৳)

Which one does your little one need? Comment 1, 2 or 3 👇"""),
 ("16:30", "forkan-trolley-luggage-new-year-trip-product-first", "03_forkan_luggage.jpg", "travel", None,
  """🧳 Hard shell trolley luggage with smooth 360° spinner wheels, 20 and 24 inch sizes, from 4,000৳

FORKAN Premium Hard Shell Trolley Luggage
নতুন বছরের ভ্রমণের জন্য মজবুত ট্রলি ব্যাগ।

✔️ Durable hard shell body
✔️ Smooth 360° spinner wheels
✔️ Spacious interior
✔️ Lightweight design
✔️ 20 inch and 24 inch sizes

💰 Price: from 4,000৳ (regular 5,500৳)
📩 Inbox us for available sizes and colours

First trip of 2027: where are you going? 👇"""),
 ("20:00", "316-steel-thermal-bottle-700ml-top-demand", "04_316_thermal_bottle_700ml.jpg", "bottle", None,
  """☕ 700 ml thermal flask bottle in 316 stainless steel with a safety lock lid and carry handle: 316 Steel Thermal Bottle, 800৳

316 Stainless Steel Thermal Bottle (700 ml)
শীতে গরম চা সাথে রাখুন নিজের থার্মাল ফ্লাস্কে।

✔️ 316 stainless steel
✔️ 700 ml capacity
✔️ Safety lock lid
✔️ Easy carry handle

💰 Price: 800৳ (regular 1,100৳)
📩 Inbox us for available colours

Tea, coffee or hot water: what goes in your flask this winter? 👇"""),
 ("21:30", "oraimo-spacebox-speaker-new-year-night-product-first", "05_oraimo_spacebox.jpg", "speaker", "oraimo",
  """🔊 Portable Bluetooth speaker with a colourful light show, thumping bass and 8W sound for new year night: Oraimo SpaceBox, 1,841৳

Oraimo SpaceBox Portable Bluetooth Speaker (Official)
নতুন বছরের রাতের আড্ডা জমুক এই ব্লুটুথ স্পিকারে।

✔️ Personalized light show
✔️ Thumping bass, 45mm driver
✔️ 8W audio output
✔️ 1800mAh battery

💰 Price: 1,841৳ (regular 2,299৳)

Which song will you play first in 2027? 🎶👇"""),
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
