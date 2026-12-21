"""Queue 21 Dec 2026 image posts (product first PF/PG). No Reels (owner request 2 Dec 2026).
20:00 = top demand item (Premium Thermal Water Bottle 600 ml)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-21"; B = "posts/batch-2026-12-21/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
posts = [
 ("colmi-p81-calling-smartwatch-product-first", "11:30", "01_colmi_p81.jpg", "smartwatch", "colmi", None,
  "⌚ Calling smartwatch with 1.9 inch HD display, Bluetooth calling and 100+ sports modes: COLMI P81, 1,350৳\n\n"
  "COLMI P81 Calling Smartwatch\nফোন পকেটে রেখেই কল ধরুন এই স্মার্ট ওয়াচে।\n\n"
  "✔️ Bluetooth calling\n✔️ 1.9 inch HD display\n✔️ 100+ sports modes\n✔️ IP68 water resistance\n✔️ 300mAh battery\n\n"
  "💰 Price: 1,350৳ (regular 1,540৳)\n\nCalls, steps or sports: what would you use it for most? 👇\n\n" + CTA),
 ("baby-care-basics-kit-kodomo-lotion-powder-toothbrush", "13:30", "02_baby_care_basics.jpg", "baby", "kodomo", None,
  "👶 Baby care products from 200৳: 10 piece baby care kit, Kodomo baby lotion powder 180 ml and soft Kodomo toothbrush\n\n"
  "Baby care basics\nসোনামণির প্রতিদিনের যত্নে বেবি কেয়ার কিট, লোশন পাউডার আর টুথব্রাশ।\n\n"
  "1️⃣ 10 Pc Baby Care Kit\n✔️ Tools for hair care, nail care and temperature checking\n✔️ Compact and organized\n💰 480৳ (regular 650৳)\n\n"
  "2️⃣ Kodomo Baby Lotion Powder 180 ml\n✔️ Dust free, applies as lotion and dries to soft powder\n✔️ Extra Mild, for 0+ months\n💰 720৳ (regular 880৳)\n\n"
  "3️⃣ Kodomo Toothbrush\n✔️ Soft, gentle bristles\n✔️ For 0.5 to 3 years, child friendly handle\n💰 200৳ (regular 400৳)\n\n"
  "Which one does your little one need? Comment 1, 2 or 3 👇\n\n" + CTA),
 ("forkan-trolley-luggage-winter-trip-product-first", "16:30", "03_forkan_luggage.jpg", "travel", None, None,
  "🧳 Trolley luggage with a durable hard shell and smooth 360° spinner wheels, 20 and 24 inch sizes, from 4,000৳\n\n"
  "FORKAN Premium Hard Shell Trolley Luggage\nশীতের ছুটিতে ভ্রমণের জন্য মজবুত ট্রলি ব্যাগ।\n\n"
  "✔️ Durable hard shell body\n✔️ Smooth 360° spinner wheels\n✔️ Spacious interior\n✔️ Lightweight design\n✔️ 20 inch and 24 inch sizes\n\n"
  "💰 Price: from 4,000৳ (regular 5,500৳)\n📩 Inbox us for available sizes and colours\n\nCox's Bazar, Sylhet or Sajek: where to this winter? 👇\n\n" + CTA),
 ("premium-thermal-water-bottle-600ml-top-demand", "20:00", "04_premium_thermal_bottle.jpg", "bottle", None, None,
  "🥤 Thermal water bottle 600 ml with a built in straw, leak proof flip top lid and comfortable side handle, 800৳\n\n"
  "Premium Thermal Water Bottle (600 ml)\nঅফিস বা ক্লাসে সাথে রাখুন স্ট্র সহ থার্মাল ফ্লাস্ক।\n\n"
  "✔️ 600 ml capacity\n✔️ Leak proof flip top lid\n✔️ Built in straw\n✔️ Comfortable side handle\n\n"
  "💰 Price: 800৳ (regular 1,250৳)\n\nOffice, class or travel: where will you take yours? 👇\n\n" + CTA),
 ("big-teddy-bear-22-inch-product-first", "21:30", "05_big_teddy_bear.jpg", "toys", None, "#TeddyBear",
  "🧸 Big teddy bear, 22 inch super soft premium plush, a lovely gift for kids or someone special, 1,150৳\n\n"
  '22" Big Teddy Bear\nপ্রিয়জনকে উপহার দিন নরম বড় টেডি বিয়ার।\n\n'
  "✔️ 22 inch big size\n✔️ Super soft premium plush\n✔️ Perfect for cuddling and decorating\n✔️ A lovely gift for any special occasion\n\n"
  "💰 Price: 1,150৳ (regular 2,000৳)\n\nWhat would you name this teddy? 🐻👇\n\n" + CTA),
]
q = json.load(open("scheduler/queue.json"))
assert not any(e["time"].startswith(D) for e in q)
sets = set(); new = []
for slug, t, img, cat, brand, extra, cap in posts:
    pid = f"{D}-{slug}"
    tags = pick(cat, brand=brand, seed=pid, extra=extra)
    cap = retag(cap, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, (pid, tags)
    assert "—" not in cap and "–" not in cap
    assert "#EverydayCart" not in cap and "#Reels" not in cap
    assert CTA in cap and os.path.exists(B + img)
    assert tuple(sorted(tags)) not in sets; sets.add(tuple(sorted(tags)))
    new.append({"id": pid, "time": f"{D}T{t}:00+06:00", "type": "image", "media": [B + img], "caption": cap,
                "networks": ["facebook", "instagram"]})
    print(pid, tags)
q += new; q.sort(key=lambda e: e["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
