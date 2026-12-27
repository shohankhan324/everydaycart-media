"""Queue 27 Dec 2026 image posts (no Reels)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-27"; B = "posts/batch-2026-12-27/"
TAIL = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
POSTS = [
 ("11:30", "oraimo-spacebuds-neo-plus-spatial-audio-earbuds-product-first", "01_oraimo_spacebuds_neo_plus.jpg", "earbuds", "oraimo",
  """🎧 Wireless earbuds with Sound360 spatial audio, low latency game mode and up to 30 hours battery: Oraimo SpaceBuds Neo+, 1,940৳

Oraimo SpaceBuds Neo+ (Official), Off-White
গেম, গান আর কলের জন্য অফিসিয়াল ইয়ারবাড।

✔️ Sound360 spatial audio
✔️ Low latency game mode
✔️ 2 noise reducing mics for clear calls
✔️ Up to 30 hours battery life
✔️ Bluetooth 5.4, IPX4 water resistant

💰 Price: 1,940৳ (regular 2,189৳)

Music, games or calls: what do you use your earbuds for most? 👇"""),
 ("13:30", "newborn-baby-picks-care-kit-minitree-120ml-wide-neck-feeder", "02_newborn_baby_picks.jpg", "baby", "minitree",
  """👶 Newborn baby essentials from 450৳: 10 piece baby care kit, Minitree 120 ml feeding bottle and wide neck anti colic baby feeder

Newborn Baby Picks
নতুন বাবুর জন্য বেবি কেয়ার কিট আর বেবি ফিডার।

1️⃣ 10 Pc Baby Care Kit (pink or sky blue)
✔️ Nail care tools, hair brush and comb
✔️ Thermometer and nasal aspirator
💰 480৳ (regular 650৳)

2️⃣ Minitree Baby Feeding Bottle, 120 ml
✔️ Easy grip handles, for babies 6+ months
💰 450৳ (regular 600৳)

3️⃣ Wide Neck Baby Feeder
✔️ BPA free, soft anti colic silicone nipple, easy to clean
💰 450৳ (regular 700৳)

A lovely gift for new parents too 🎁 Which one do you need: 1, 2 or 3? 💕👇"""),
 ("16:30", "insulated-lunch-box-2-6l-hot-office-lunch-product-first", "03_insulated_lunch_box.jpg", "lunchbox", None,
  """🍱 Insulated lunch box 2.6L that keeps meals hot or cold for up to 12 hours, food grade stainless steel interior, 3,000৳

Premium 3 Layer Stainless Steel Insulated Lunch Box
শীতের দুপুরে অফিসে গরম খাবারের জন্য স্টিলের লাঞ্চ বক্স।

✔️ Keeps meals hot or cold for up to 12 hours
✔️ 2.6L large capacity
✔️ Food grade stainless steel interior
✔️ Leak proof design
✔️ Easy carry handle

💰 Price: 3,000৳ (regular 4,500৳)

Rice and curry or khichuri: what goes in your tiffin this winter? 👇"""),
 ("20:00", "premium-thermal-water-bottle-600ml-straw-top-demand", "04_premium_thermal_bottle.jpg", "bottle", None,
  """🥤 Thermal water bottle 600 ml with built in straw, leak proof flip top lid and comfortable side handle, 800৳

Premium Thermal Water Bottle (600 ml)
অফিস বা ক্লাসে সাথে রাখুন স্ট্র সহ থার্মাল ফ্লাস্ক।

✔️ 600 ml capacity
✔️ Leak proof flip top lid
✔️ Built in straw
✔️ Comfortable side handle

💰 Price: 800৳ (regular 1,250৳)

Tea, coffee or warm water: what will you fill it with? 👇"""),
 ("21:30", "portable-bbq-grill-machine-rooftop-winter-product-first", "05_portable_bbq_grill.jpg", "bbq", None,
  """🔥 Portable BBQ grill machine with durable steel body, adjustable charcoal tray and manual air blower for rooftop BBQ nights, 5,500৳

Portable BBQ Grill Machine
শীতের রাতে ছাদে বারবিকিউর জন্য পোর্টেবল গ্রিল।

✔️ Durable steel body
✔️ Adjustable charcoal tray
✔️ Manual air blower for heat control
✔️ For picnics, camping and rooftop BBQ

💰 Price: 5,500৳ (regular 9,500৳)

New year night on the rooftop: chicken, kebab or fish? 🍢👇"""),
]
q = json.load(open("scheduler/queue.json"))
ids = {p["id"] for p in q}; sets = []
for t, slug, f, cat, brand, body in POSTS:
    pid = f"{D}-{slug}"
    assert pid not in ids and os.path.exists(B + f)
    tags = pick(cat, brand=brand, seed=pid)
    cap = retag(body + "\n\n" + TAIL, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap and "#EverydayCart" not in cap
    assert tuple(tags) not in sets; sets.append(tuple(tags))
    q.append({"id": pid, "time": f"{D}T{t}:00+06:00", "type": "image", "media": [B + f], "caption": cap,
              "networks": ["facebook", "instagram"]})
    print(t, pid, tags)
q.sort(key=lambda p: p["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
