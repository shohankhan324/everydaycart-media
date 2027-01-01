"""Queue 1 Jan 2027 image posts (no Reels). Top demand (20:00): Have a Good Time Tumbler 750 ml.
The 09:00 new year greeting (occasion task) is already in the queue and is left as it is."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2027-01-01"; B = "posts/batch-2027-01-01/"
TAIL = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
POSTS = [
 ("11:30", "awei-t88-anc-earbuds-under-1000-product-first", "01_awei_t88_earbuds.jpg", "earbuds", "awei",
  """🎧 Wireless earbuds under 1,000৳ with ANC support, IPX6 water resistance and Bluetooth 5.4: Awei T88, only 990৳

Awei T88 Wireless Earbuds, Black
মাত্র ৯৯০ টাকায় ওয়্যারলেস ইয়ারবাড দিয়ে শুরু হোক নতুন বছর।

✔️ ANC support and noise reduction
✔️ 10mm driver unit
✔️ IPX6 water resistant
✔️ Bluetooth 5.4, touch controls, voice assistant
✔️ 1 hour fast charging

💰 Price: 990৳ (regular 1,450৳)"""),
 ("13:30", "home-helpers-water-pot-auto-umbrella-cleaning-gloves", "02_home_helpers.jpg", "home", None,
  """🏠 Home essentials from 200৳: insulated steel water pot (tea jug), full automatic folding umbrella and waterproof cleaning gloves

Everyday Home Helpers
ঘরের কাজে দরকারি স্টিলের জগ, ছাতা আর ক্লিনিং গ্লাভস।

1️⃣ Stainless Steel Water Pot
✔️ Double wall insulated, leak proof lid
✔️ For tea, coffee, milk or water
💰 1,000৳ (regular 1,400৳)

2️⃣ Full Automatic Folding Umbrella
✔️ One press to open and close
✔️ Dual purpose for sun and rain
💰 900৳ (regular 1,400৳)

3️⃣ Premium Cleaning Gloves
✔️ Waterproof soft rubber
✔️ Long floral cuffs keep sleeves dry
💰 200৳ (regular 400৳)

Which one does your home need first? Comment 1, 2 or 3 👇"""),
 ("16:30", "oraimo-necklace-lite-neckband-30-hours-product-first", "03_oraimo_necklace_lite.jpg", "neckband", "oraimo",
  """🎶 Wireless neckband with up to 30 hours playtime, noise cancellation in calls and dual device connectivity: Oraimo Necklace Lite, 1,300৳

Oraimo Necklace Lite ENC Wireless Neckband (Official)
সারাদিন গান শুনুন অফিসিয়াল ওরাইমো নেকব্যান্ডে।

✔️ Up to 30 hours playtime
✔️ Noise cancellation in calls
✔️ Call vibration alert
✔️ Dual device connectivity
✔️ 220mAh battery

💰 Price: 1,300৳ (regular 1,485৳)"""),
 ("20:00", "have-a-good-time-thermal-tumbler-750ml-top-demand", "04_have_a_good_time_tumbler.jpg", "tumbler", None,
  """☕ 750 ml insulated stainless steel thermal tumbler in pastel pink with a secure lid and carry handle: Have a Good Time Tumbler, 1,000৳

Have a Good Time Insulated Steel Thermal Tumbler, Pastel Pink
শীতে অফিস বা ক্লাসে সাথে রাখুন পিংক থার্মাল টাম্বলার।

✔️ 750 ml capacity
✔️ Insulated stainless steel
✔️ Secure lid
✔️ Convenient carry handle
✔️ For work, university and travel

💰 Price: 1,000৳ (regular 1,200৳)

First cup of 2027: tea or coffee? ☕👇"""),
 ("21:30", "minitree-120ml-baby-feeding-bottle-handles-product-first", "05_minitree_120ml.jpg", "babyfeed", "minitree",
  """🍼 Baby feeding bottle 120 ml with easy grip handles and a protective nipple cover, for babies 6+ months: Minitree, 450৳

Minitree Baby Feeding Bottle, 120 ml
ছোট্ট হাতে ধরার মতো হ্যান্ডেলসহ বেবি ফিডার।

✔️ Ergonomic easy grip handles
✔️ Textured body, lightweight design
✔️ Protective nipple cover
✔️ Helps babies learn to hold and drink on their own
✔️ For 6 months and up

💰 Price: 450৳ (regular 600৳)
📩 Inbox us for available colours"""),
]
q = json.load(open("scheduler/queue.json"))
ids = {p["id"] for p in q}; sets = []
assert [p["id"] for p in q if p["time"].startswith(D)] == ["2027-01-01-new-year"]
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
