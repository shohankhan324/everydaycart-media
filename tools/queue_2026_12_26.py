"""Queue 26 Dec 2026 image posts (no Reels, owner 2 Dec 2026)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-26"; B = f"posts/batch-{D}/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
P = [
 ("11:30", "oraimo-spacebox-bluetooth-speaker-light-show-product-first", "01_oraimo_spacebox.jpg", "speaker", "oraimo",
  """🔊 Portable Bluetooth speaker with a colourful light show, thumping bass and 8W sound: Oraimo SpaceBox, 1,841৳

Oraimo SpaceBox Portable Bluetooth Speaker (Official)
শীতের রাতের আড্ডায় জমুক এই ব্লুটুথ স্পিকারে।

✔️ Personalized light show
✔️ Thumping bass, 45mm driver
✔️ 8W audio output
✔️ 1800mAh battery

💰 Price: 1,841৳ (regular 2,299৳)

What is on your winter night playlist? 🎶👇"""),
 ("13:30", "kodomo-baby-care-picks-lotion-powder-toothpaste-toothbrush", "02_kodomo_baby_care.jpg", "baby", "kodomo",
  """👶 Kodomo baby care products from 200৳: baby lotion powder 180 ml, sugar free baby toothpaste and soft baby toothbrush

Kodomo Baby Care Picks
সোনামণির ত্বক আর দাঁতের যত্নে কোডোমো বেবি লোশন আর টুথপেস্ট।

1️⃣ Kodomo Baby Lotion Powder 180 ml
✔️ Dust free, applies as lotion and dries to soft powder
✔️ Extra Mild, for 0+ months
💰 720৳ (regular 880৳)

2️⃣ Kodomo Baby Toothpaste, Orange
✔️ 1000 ppm Fluoride + Xylitol, sugar free
✔️ For kids aged 0.5+ years
💰 280৳ (regular 400৳)

3️⃣ Kodomo Toothbrush
✔️ Soft, gentle bristles, child friendly handle
✔️ For 0.5 to 3 years
💰 200৳ (regular 400৳)

Which one does your little one need? Comment 1, 2 or 3 👇"""),
 ("16:30", "stainless-steel-water-pot-tea-jug-product-first", "03_steel_water_pot.jpg", "kitchen", None,
  """🫖 Insulated stainless steel water pot (tea jug) with a double wall, leak proof lid and easy grip handle, 1,000৳

Stainless Steel Water Pot
শীতের সকালে গরম চা রাখুন স্টিলের জগে।

✔️ Double wall insulated interior
✔️ Leak proof lid
✔️ Ergonomic handle, modern matte finish
✔️ For tea, coffee, milk, juice or water at home and office

💰 Price: 1,000৳ (regular 1,400৳)"""),
 ("20:00", "have-a-good-time-thermal-tumbler-750ml-top-demand", "04_have_a_good_time_tumbler.jpg", "tumbler", None,
  """☕ 750 ml insulated stainless steel thermal tumbler in pastel pink with a secure lid and carry handle: Have a Good Time Tumbler, 1,000৳

Have a Good Time Insulated Steel Thermal Tumbler, Pastel Pink
অফিস বা ক্লাসে সাথে রাখুন পিংক থার্মাল টাম্বলার।

✔️ 750 ml capacity
✔️ Insulated stainless steel
✔️ Secure lid
✔️ Convenient carry handle
✔️ For work, university and travel

💰 Price: 1,000৳ (regular 1,200৳)

Tea or coffee: what will you fill it with? ☕👇"""),
 ("21:30", "awei-t108-enc-earbuds-under-1000-product-first", "05_awei_t108.jpg", "earbuds", "awei",
  """🎧 Wireless earbuds under 1,000৳ with ENC for clear calls, Bluetooth 5.3 and up to 20 hours with the case: Awei T108, 950৳

Awei T108 Wireless Earbuds (Official), Black
কম দামে ক্লিয়ার কলের অফিসিয়াল ইয়ারবাড।

✔️ ENC for clear calls
✔️ 13mm driver
✔️ Up to 6 hours (buds) and 20 hours with the case
✔️ Bluetooth 5.3, USB Type-C

💰 Price: 950৳ (regular 1,199৳)"""),
]
q = json.load(open("scheduler/queue.json"))
ids = {e["id"] for e in q}
for t, slug, f, cat, brand, body in P:
    pid = f"{D}-{slug}"
    assert os.path.exists(B + f), f
    cap = retag(body + "\n\n" + CTA, pick(cat, brand=brand, seed=pid))
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "\u2014" not in cap and "\u2013" not in cap
    assert "#EverydayCart" not in cap and "#Reels" not in cap
    if pid in ids: continue
    q.append({"id": pid, "time": f"{D}T{t}:00+06:00", "type": "image", "media": [B + f], "caption": cap,
              "networks": ["facebook", "instagram"]})
    print(t, pid, cap.splitlines()[-1])
q.sort(key=lambda e: e["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
