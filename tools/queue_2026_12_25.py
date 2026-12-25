"""Queue 25 Dec 2026 image posts (product first PF/PG). No Reels (owner request 2 Dec 2026).
20:00 = top demand item (Premium Thermal Tumbler 860 ml)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-25"; B = "posts/batch-2026-12-25/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
posts = [
 ("proove-intro-pro-tws-earbuds-led-case-product-first", "11:30", "01_proove_intro_pro.jpg", "earbuds", "proove", None,
  "🎧 TWS wireless earbuds with an LED display charging case, Transparent ENC for clear calls and Bluetooth 5.4: Proove Intro Pro, 2,300৳\n\n"
  "Proove Intro Pro (APP) Black TWS (Official)\nকেসের ডিসপ্লেতেই দেখে নিন ইয়ারবাডের চার্জ কত আছে।\n\n"
  "✔️ LED display charging case\n✔️ Transparent ENC for clear calls\n✔️ 13mm driver, powerful sound\n✔️ Bluetooth 5.4, touch control\n✔️ Up to 6 hours playback\n\n"
  "💰 Price: 2,300৳\n\nMusic, calls or online classes: what will you use them for? 👇\n\n" + CTA),
 ("minitree-duckbill-mumpot-280ml-product-first", "13:30", "02_minitree_mumpot.jpg", "babyfeed", "minitree", None,
  "🍼 Baby mumpot (sippy cup) 280 ml with a soft duckbill spout and two easy grip handles, pink or sky blue: Minitree Mumpot, 400৳\n\n"
  "Minitree Duckbill Mumpot 280 ml\nসোনামণির পানি খাওয়া সহজ করতে নরম স্পাউটের মাম্পট।\n\n"
  "✔️ Soft duckbill spout\n✔️ Two easy grip handles\n✔️ 280 ml capacity\n✔️ Pink or sky blue\n✔️ For babies 3+ months\n\n"
  "💰 Price: 400৳ (regular 550৳)\n\nPink or sky blue for your little one? 💕👇\n\n" + CTA),
 ("gift-picks-teddy-bear-colmi-p81-spacebuds-lite", "16:30", "03_gift_picks.jpg", "gift", None, None,
  "🎁 Gift ideas for loved ones: 22 inch big teddy bear, COLMI P81 calling smartwatch and Oraimo SpaceBuds Lite wireless earbuds\n\n"
  "Gift picks for loved ones\nপ্রিয়জনের জন্য উপহার বেছে নিন: টেডি বিয়ার, স্মার্ট ওয়াচ বা ইয়ারবাড।\n\n"
  "1️⃣ 22\" Big Teddy Bear\n✔️ 22 inch big size\n✔️ Super soft premium plush\n💰 1,150৳ (regular 2,000৳)\n\n"
  "2️⃣ COLMI P81 Calling Smartwatch\n✔️ Bluetooth calling, 1.9 inch HD display\n✔️ 100+ sports modes, IP68\n💰 1,350৳ (regular 1,540৳)\n\n"
  "3️⃣ Oraimo SpaceBuds Lite (Official)\n✔️ Up to 40 hours playtime with case\n✔️ AI call noise cancellation, Bluetooth 5.4\n💰 1,310৳ (regular 1,496৳)\n\n"
  "Who would you gift: 1, 2 or 3? Tag them 👇\n\n" + CTA),
 ("premium-thermal-tumbler-860ml-top-demand", "20:00", "04_premium_thermal_tumbler_860ml.jpg", "tumbler", None, None,
  "🥤 Thermal tumbler 860 ml with double wall vacuum insulation, reusable straw and side handle for winter tea and coffee, 800৳\n\n"
  "Premium Thermal Tumbler 860 ml\nশীতের চা কফি সাথে রাখুন ৮৬০ মিলি থার্মাল টাম্বলারে।\n\n"
  "✔️ 860 ml capacity\n✔️ Double wall vacuum insulation\n✔️ Reusable straw included\n✔️ Leak resistant lid\n✔️ Comfortable side handle\n\n"
  "💰 Price: 800৳ (regular 1,200৳)\n📩 Inbox us for available colours\n\nTea, coffee or hot water: what fills your tumbler this winter? ☕👇\n\n" + CTA),
 ("forkan-trolley-luggage-holiday-trip-product-first", "21:30", "05_forkan_luggage.jpg", "travel", None, None,
  "🧳 Hard shell trolley luggage with smooth 360° spinner wheels, 20 and 24 inch sizes, from 4,000৳\n\n"
  "FORKAN Premium Hard Shell Trolley Luggage\nছুটির ভ্রমণের জন্য মজবুত ট্রলি ব্যাগ।\n\n"
  "✔️ Durable hard shell body\n✔️ Smooth 360° spinner wheels\n✔️ Spacious interior\n✔️ Lightweight design\n✔️ 20 inch and 24 inch sizes\n\n"
  "💰 Price: from 4,000৳ (regular 5,500৳)\n📩 Inbox us for available sizes and colours\n\nPlanning a trip this winter? Where to? 👇\n\n" + CTA),
]
q = json.load(open("scheduler/queue.json"))
assert not any(e["time"].startswith(D) and e["id"] != f"{D}-christmas" for e in q)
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
