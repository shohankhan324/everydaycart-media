"""Queue 17 Dec 2026 image posts (style set 42). No Reels (owner request 2 Dec 2026)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-17"; B = "posts/batch-2026-12-17/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
posts = [
 ("colmi-p81-calling-smartwatch-shopping-cart", "11:30", "01_colmi_p81.jpg", "smartwatch", "colmi", None,
  "⌚ Calling smart watch with Bluetooth calling, 1.9 inch HD display and IP68 water resistance: COLMI P81, 1,350৳\n\n"
  "COLMI P81 Calling Smartwatch\nফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে।\n\n"
  "✔️ Bluetooth calling\n✔️ 1.9 inch HD display\n✔️ 100+ sports modes\n✔️ IP68 water resistance\n✔️ 300mAh battery\n\n"
  "💰 Price: 1,350৳ (regular 1,540৳)\n\nWhich call do you never want to miss? 👇\n\n" + CTA),
 ("kodomo-baby-lotion-powder-180ml-phone-shop", "13:30", "02_kodomo_lotion_powder.jpg", "baby", "kodomo", None,
  "🧴 Baby lotion powder that goes on as lotion and dries to soft powder: Kodomo Extra Mild 180 ml, 720৳\n\n"
  "Kodomo Baby Lotion Powder, Extra Mild 180 ml\nশিশুর নরম ত্বকের যত্নে কোডোমো বেবি লোশন পাউডার।\n\n"
  "✔️ Goes on as lotion, dries to soft powder\n✔️ Dust free formula\n✔️ Absorbs moisture, helps prevent rash\n✔️ Keeps sensitive skin dry and comfortable\n✔️ Suitable from 0+ months\n\n"
  "💰 Price: 720৳ (regular 880৳)\n\n" + CTA),
 ("winter-flask-cart-316-bottle-tumbler-860ml-big-mac-cup", "16:30", "03_winter_flask_cart.jpg", "bottle", None, None,
  "☕ Thermal flasks for hot winter tea from 800৳: 316 steel thermal bottle 700 ml, premium thermal tumbler 860 ml and Big Mac thermos cup 1000 ml\n\n"
  "A cart full of winter flasks\nশীতের সকালে গরম চায়ের ফ্লাস্ক বেছে নিন।\n\n"
  "1️⃣ 316 Stainless Steel Thermal Bottle, 700 ml\n✔️ 316 stainless steel\n✔️ Safety lock lid\n💰 800৳ (regular 1,100৳)\n\n"
  "2️⃣ Premium Thermal Tumbler, 860 ml\n✔️ Double wall vacuum insulation\n✔️ Reusable straw, side handle, leak resistant lid\n💰 800৳ (regular 1,200৳)\n\n"
  "3️⃣ Big Mac 316 Stainless Steel Thermos Cup, 1000 ml\n✔️ 316 stainless steel\n✔️ Handle and straw\n💰 1,000৳ (regular 1,300৳)\n\n"
  "📩 Inbox us for available colours\n\nWhich one goes in your cart: 1, 2 or 3? 👇\n\n" + CTA),
 ("oraimo-spacebox-speaker-light-show-phone-shop", "20:00", "04_oraimo_spacebox.jpg", "speaker", "oraimo", None,
  "🔊 Portable Bluetooth speaker with a personalized light show, thumping bass and 8W output: Oraimo SpaceBox, 1,841৳\n\n"
  "Oraimo SpaceBox Portable Bluetooth Speaker (Official)\nশীতের রাতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার।\n\n"
  "✔️ Personalized light show\n✔️ Thumping bass\n✔️ 8W audio output, 45mm driver\n✔️ 1800mAh battery\n\n"
  "💰 Price: 1,841৳ (regular 2,299৳)\n\nWhat plays first at your winter adda? 🎶👇\n\n" + CTA),
 ("silent-alarm-clock-non-ticking-shopping-cart", "21:30", "05_silent_alarm_clock.jpg", "clock", None, None,
  "⏰ Silent alarm clock with no ticking sound and precise quartz movement for quiet nights: 500৳\n\n"
  "Silent Alarm Clock\nটিকটিক শব্দ ছাড়া শান্ত ঘুমের অ্যালার্ম ঘড়ি।\n\n"
  "✔️ Silent, non ticking operation\n✔️ Precise quartz movement\n✔️ Classic, elegant design\n✔️ Peaceful, accurate timekeeping\n\n"
  "💰 Price: 500৳ (regular 800৳)\n\nLight sleeper at home? Tag them 👇\n\n" + CTA),
]
q = json.load(open("scheduler/queue.json"))
assert not any(e["time"].startswith(D) for e in q)
sets = set()
new = []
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
