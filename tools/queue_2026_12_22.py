"""Queue 22 Dec 2026 image posts (product first PF/PG). No Reels (owner request 2 Dec 2026).
20:00 = top demand item (Smart LED Temperature Bottle 500 ml)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-22"; B = "posts/batch-2026-12-22/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
posts = [
 ("oraimo-spacebox-bluetooth-speaker-product-first", "11:30", "01_oraimo_spacebox.jpg", "speaker", "oraimo", None,
  "🔊 Portable Bluetooth speaker with a personalized light show, thumping bass and 8W output: Oraimo SpaceBox, 1,841৳\n\n"
  "Oraimo SpaceBox Portable Bluetooth Speaker (Official)\nশীতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার।\n\n"
  "✔️ Personalized light show\n✔️ Thumping bass\n✔️ 8W audio output, 45mm driver\n✔️ 1800mAh battery\n\n"
  "💰 Price: 1,841৳ (regular 2,299৳)\n\nWhich song plays first at your winter adda? 🎶👇\n\n" + CTA),
 ("minitree-120ml-baby-feeding-bottle-product-first", "13:30", "02_minitree_120ml.jpg", "babyfeed", "minitree", None,
  "🍼 Baby feeding bottle 120 ml with ergonomic handles and an easy grip textured body, for babies 6+ months: Minitree, 450৳\n\n"
  "Minitree 120 ml Baby Feeding Bottle\nছোট্ট হাতে নিজে ধরে খাওয়া শেখার বেবি ফিডার।\n\n"
  "✔️ 120 ml training bottle\n✔️ Ergonomic easy grip handles\n✔️ Easy grip textured body\n✔️ Protective nipple cover\n✔️ Lightweight, for babies 6+ months\n\n"
  "💰 Price: 450৳ (regular 600৳)\n\nIs your little one learning to hold the bottle yet? 💕👇\n\n" + CTA),
 ("home-helpers-auto-umbrella-silent-alarm-clock-cleaning-gloves", "16:30", "03_home_helpers.jpg", "home", None, None,
  "🏠 Home essentials from 200৳: full automatic folding umbrella, silent alarm clock and waterproof cleaning gloves\n\n"
  "Everyday home helpers\nঘরের জন্য দরকারি ছাতা, অ্যালার্ম ঘড়ি আর ক্লিনিং গ্লাভস।\n\n"
  "1️⃣ Full Automatic Folding Umbrella\n✔️ One press to open and close\n✔️ Dual purpose for sun and rain\n💰 900৳ (regular 1,400৳)\n\n"
  "2️⃣ Silent Alarm Clock\n✔️ Non ticking, silent operation\n✔️ Precise quartz movement, classic design\n💰 500৳ (regular 800৳)\n\n"
  "3️⃣ Premium Cleaning Gloves\n✔️ Waterproof soft rubber\n✔️ Long floral cuffs keep sleeves dry\n💰 200৳ (regular 400৳)\n\n"
  "Which one does your home need first? Comment 1, 2 or 3 👇\n\n" + CTA),
 ("smart-led-temperature-bottle-500ml-top-demand", "20:00", "04_smart_led_bottle.jpg", "bottle", None, None,
  "🌡️ Smart thermal flask with LED temperature display on the lid, 500 ml double wall stainless steel, Black and White, 350৳\n\n"
  "Smart LED Temperature Bottle (500 ml)\nঢাকনাতেই তাপমাত্রা দেখায় এই স্মার্ট ফ্লাস্ক।\n\n"
  "✔️ LED temperature display on the lid\n✔️ Double wall insulation\n✔️ 500 ml stainless steel\n✔️ Slim and travel friendly\n✔️ Colours: Black and White\n\n"
  "💰 Price: 350৳ (regular 700৳)\n\nBlack or White: which one would you pick? ☕👇\n\n" + CTA),
 ("awei-t108-enc-earbuds-under-1000-product-first", "21:30", "05_awei_t108.jpg", "earbuds", "awei", None,
  "🎧 Wireless earbuds under 1,000৳ with ENC for clear calls, 13mm drivers and up to 20 hours with the case: Awei T108, 950৳\n\n"
  "Awei T108 Wireless Earbuds (Official), Black\nকম দামে ক্লিয়ার কলের অফিসিয়াল ইয়ারবাড।\n\n"
  "✔️ ENC for clear calls\n✔️ 13mm driver\n✔️ Up to 6 hours (buds) and 20 hours with the case\n✔️ Bluetooth 5.3, USB Type-C\n\n"
  "💰 Price: 950৳ (regular 1,199৳)\n\nCalls or music: what do you use your earbuds for most? 👇\n\n" + CTA),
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
