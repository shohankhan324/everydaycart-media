"""Queue 31 Dec 2026 image posts (no Reels). Top demand (20:00): Premium Thermal Tumbler 860 ml."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-31"; B = "posts/batch-2026-12-31/"
TAIL = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
POSTS = [
 ("11:30", "awei-t108-enc-earbuds-under-1000-product-first", "01_awei_t108.jpg", "earbuds", "awei",
  """🎧 Budget wireless earbuds with ENC for clear calls, Bluetooth 5.3 and up to 20 hours with the case: Awei T108, only 950৳

Awei T108 Wireless Earbuds (Official), Black
কম দামে ক্লিয়ার কলের অফিসিয়াল ইয়ারবাড।

✔️ ENC for clear calls
✔️ 13mm driver
✔️ Up to 6 hours (buds) and 20 hours with the case
✔️ Bluetooth 5.3, USB Type-C

💰 Price: 950৳ (regular 1,199৳)"""),
 ("13:30", "baby-care-starter-picks-care-kit-wide-neck-feeder-kodomo-toothbrush", "02_baby_care_starter_picks.jpg", "baby", None,
  """👶 Baby care essentials from 200৳: 10 piece baby care kit, wide neck anti colic baby feeder and Kodomo soft baby toothbrush

Baby Care Starter Picks
সোনামণির যত্নে বেবি কেয়ার কিট, বেবি ফিডার আর নরম টুথব্রাশ।

1️⃣ 10 Pc Baby Care Kit (pink or sky blue)
✔️ Nail care tools, hair brush and comb
✔️ Thermometer and nasal aspirator
💰 480৳ (regular 650৳)

2️⃣ Wide Neck Baby Feeder
✔️ BPA free, soft anti colic silicone nipple, easy to clean
💰 450৳ (regular 700৳)

3️⃣ Kodomo Toothbrush
✔️ Soft, gentle bristles, child friendly handle
✔️ For 0.5 to 3 years
💰 200৳ (regular 400৳)

Which one do you need for your little one: 1, 2 or 3? 💕👇"""),
 ("16:30", "insulated-lunch-box-2-6l-steel-tiffin-product-first", "03_insulated_lunch_box.jpg", "lunchbox", None,
  """🍱 Steel insulated lunch box 2.6L that keeps meals hot or cold for up to 12 hours, leak proof with carry handle, 3,000৳

Premium 3 Layer Stainless Steel Insulated Lunch Box
অফিসে দুপুরে গরম খাবারের জন্য স্টিলের লাঞ্চ বক্স।

✔️ Keeps meals hot or cold for up to 12 hours
✔️ 2.6L large capacity
✔️ Food grade stainless steel interior
✔️ Leak proof design
✔️ Easy carry handle

💰 Price: 3,000৳ (regular 4,500৳)"""),
 ("20:00", "premium-thermal-tumbler-860ml-straw-handle-top-demand", "04_premium_thermal_tumbler_860ml.jpg", "tumbler", None,
  """🥤 Thermal tumbler 860 ml with double wall vacuum insulation, reusable straw and side handle for hot tea and coffee, 800৳

Premium Thermal Tumbler 860 ml
শীতের চা কফি সাথে রাখুন ৮৬০ মিলি থার্মাল টাম্বলারে।

✔️ 860 ml capacity
✔️ Double wall vacuum insulation
✔️ Reusable straw included
✔️ Leak resistant lid
✔️ Comfortable side handle

💰 Price: 800৳ (regular 1,200৳)
📩 Inbox us for available colours

Tea or coffee for the last night of 2026? ☕👇"""),
 ("21:30", "oraimo-watch-5-lite-calling-smartwatch-product-first", "05_oraimo_watch_5_lite.jpg", "smartwatch", "oraimo",
  """⌚ Calling smart watch with HD voice calls, 2.01 inch display, IP68 and 7 days battery: Oraimo Watch 5 Lite, 1,650৳

Oraimo Watch 5 Lite Smart Watch (Official)
ফোন ব্যাগে থাকলেও কল ধরুন অফিসিয়াল স্মার্ট ওয়াচে।

✔️ HD voice in calls
✔️ 2.01 inch TFT HD display
✔️ AI generated watch faces
✔️ IP68 dust and water resistance
✔️ 105+ sports modes, 7 days battery life

💰 Price: 1,650৳ (regular 1,870৳)

Start 2027 with more steps? Which sports mode would you use first? 👇"""),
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
