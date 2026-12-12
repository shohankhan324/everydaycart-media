"""Queue 12 Dec 2026 image posts (style set 37). No Reels (owner request 2 Dec 2026)."""
import json, os, re
from hashtags import pick, retag

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = "2026-12-12"; B = f"posts/batch-{D}/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"

posts = [
    ("11:30", "proove-intro-pro-earbuds-led-case-fairy-lights", "01_proove_intro_pro.jpg", ("earbuds", "proove"),
     """🎧 Wireless earbuds with an LED display charging case, Transparent ENC for clear calls and Bluetooth 5.4: Proove Intro Pro, 2,300৳

Proove Intro Pro (APP) Black TWS (Official)
ইয়ারবাডের চার্জ দেখুন কেসের ডিসপ্লেতেই।

✔️ 13mm driver, powerful sound
✔️ Transparent ENC for clear calls
✔️ Bluetooth 5.4, touch control
✔️ LED display charging case
✔️ Up to 6 hours playback

💰 Price: 2,300৳

Do you check your earbuds' battery before leaving home? 👇"""),
    ("13:30", "kodomo-baby-care-honeycomb-lotion-powder-toothpaste-toothbrush", "02_kodomo_baby_care.jpg", ("baby", "kodomo"),
     """🧴 Kodomo baby care from 200৳: extra mild baby lotion powder 180 ml, sugar free kids toothpaste and soft kids toothbrush

Gentle care for little ones
শিশুর যত্নে কোডোমো বেবি লোশন পাউডার, টুথপেস্ট আর টুথব্রাশ।

1️⃣ Kodomo Baby Lotion Powder, Extra Mild 180 ml
✔️ Goes on as lotion, dries to soft powder
✔️ Dust free, absorbs moisture, from 0+ months
💰 720৳ (regular 880৳)

2️⃣ Kodomo Baby Toothpaste
✔️ 1000 ppm fluoride + xylitol, sugar free
✔️ Orange cream flavour, for kids 0.5+ years
💰 280৳ (regular 400৳)

3️⃣ Kodomo Toothbrush
✔️ Soft, gentle bristles
✔️ For 0.5 to 3 years, child friendly handle
💰 200৳ (regular 400৳)

Which one does your little one need first? Comment 1, 2 or 3 👇"""),
    ("16:30", "premium-thermal-water-bottle-600ml-straw-honeycomb", "03_premium_thermal_bottle.jpg", ("bottle", None),
     """🥤 Thermal water bottle 600 ml with a built in straw, leak proof flip top lid and side handle, 800৳

Premium Thermal Water Bottle (600 ml)
শীতে সাথে রাখুন স্ট্র সহ থার্মাল ফ্লাস্ক।

✔️ 600 ml capacity
✔️ Leak proof flip top lid
✔️ Built in straw
✔️ Comfortable side handle

💰 Price: 800৳ (regular 1,250৳)

Straw or open sip: how do you like your bottle? 👇"""),
    ("20:00", "oraimo-spacebox-speaker-fairy-lights-winter-playlist", "04_oraimo_spacebox.jpg", ("speaker", "oraimo"),
     """🔊 Portable Bluetooth speaker with a personalized light show, thumping bass, 8W output and 1800mAh battery: Oraimo SpaceBox, 1,841৳

Oraimo SpaceBox Portable Bluetooth Speaker (Official)
শীতের রাতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার।

✔️ Personalized light show
✔️ Thumping bass
✔️ 8W audio output, 45mm driver
✔️ 1800mAh battery

💰 Price: 1,841৳ (regular 2,299৳)

Which song lights up your winter nights? 🎶👇"""),
    ("21:30", "home-helpers-water-pot-silent-alarm-clock-cleaning-gloves-fairy-lights", "05_home_helpers.jpg", ("home", None),
     """🏠 Home essentials from 200৳: insulated steel water pot, silent alarm clock and waterproof cleaning gloves

Small home helpers
ঘরের কাজে দরকারি স্টিলের জগ, অ্যালার্ম ঘড়ি আর ক্লিনিং গ্লাভস।

1️⃣ Stainless Steel Water Pot
✔️ Double wall insulated interior
✔️ Leak proof lid, ergonomic handle
💰 1,000৳ (regular 1,400৳)

2️⃣ Silent Alarm Clock
✔️ Non ticking, silent operation
✔️ Precise quartz movement, classic design
💰 500৳ (regular 800৳)

3️⃣ Premium Cleaning Gloves
✔️ Waterproof soft rubber
✔️ Long floral cuffs keep sleeves dry
💰 200৳ (regular 400৳)

Which one does your home need first? Comment 1, 2 or 3 👇"""),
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
