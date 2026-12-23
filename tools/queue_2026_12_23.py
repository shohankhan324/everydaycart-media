"""Queue 23 Dec 2026 image posts (product first PF/PG). No Reels (owner request 2 Dec 2026).
20:00 = top demand item (Big Mac 316 Stainless Steel Thermos Cup 1000 ml)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-23"; B = "posts/batch-2026-12-23/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
posts = [
 ("oraimo-spacebuds-neo-plus-earbuds-product-first", "11:30", "01_oraimo_spacebuds_neo_plus.jpg", "earbuds", "oraimo", None,
  "🎧 Wireless earbuds with Sound360 spatial audio, low latency game mode, 2 noise reducing mics and up to 30 hours battery: Oraimo SpaceBuds Neo+, 1,940৳\n\n"
  "Oraimo SpaceBuds Neo+ (Official), Off-White\nগেম, গান আর কলের জন্য অফিসিয়াল ইয়ারবাড।\n\n"
  "✔️ Sound360 spatial audio\n✔️ Low latency game mode\n✔️ 2 noise reducing mics for clear calls\n✔️ Up to 30 hours battery life\n✔️ Bluetooth 5.4, IPX4 water resistant\n\n"
  "💰 Price: 1,940৳ (regular 2,189৳)\n\nWhich game would you play first with game mode on? 🎮👇\n\n" + CTA),
 ("baby-toilet-seat-reducer-handles-product-first", "13:30", "02_baby_toilet_seat_reducer.jpg", "baby", None, None,
  "🚽 Baby toilet seat reducer for potty training with soft cushion, secure handles and splash guard, for 18 months and above, 800৳\n\n"
  "Soft Cushioned Baby Toilet Seat Reducer with Handles\nপটি ট্রেনিংয়ের জন্য নরম বেবি টয়লেট সিট।\n\n"
  "✔️ Soft cushioned seat\n✔️ Secure handles to hold on\n✔️ Splash guard\n✔️ Waterproof, easy to clean surface\n✔️ For 18 months and above\n\n"
  "💰 Price: 800৳ (regular 1,000৳)\n\nParents, at what age did potty training start at your home? 💕👇\n\n" + CTA),
 ("winter-kitchen-picks-water-pot-lunch-box-bbq-grill", "16:30", "03_winter_kitchen_picks.jpg", "kitchen", None, None,
  "🍽️ Winter kitchen picks: insulated stainless steel water pot (tea jug), 2.6L insulated lunch box and portable BBQ grill machine, from 1,000৳\n\n"
  "Winter kitchen picks\nশীতের জন্য চায়ের জগ, লাঞ্চ বক্স আর বারবিকিউ গ্রিল।\n\n"
  "1️⃣ Stainless Steel Water Pot\n✔️ Double wall insulated interior\n✔️ Leak proof lid, ergonomic handle\n💰 1,000৳ (regular 1,400৳)\n\n"
  "2️⃣ Premium 3 Layer Insulated Lunch Box, 2.6L\n✔️ Keeps meals hot or cold for up to 12 hours\n✔️ Food grade stainless steel interior, leak proof\n💰 3,000৳ (regular 4,500৳)\n\n"
  "3️⃣ Portable BBQ Grill Machine\n✔️ Durable steel body, adjustable charcoal tray\n✔️ Manual air blower for heat control\n💰 5,500৳ (regular 9,500৳)\n\n"
  "Tea, tiffin or BBQ: which one does your winter need? Comment 1, 2 or 3 👇\n\n" + CTA),
 ("big-mac-thermos-cup-1000ml-top-demand", "20:00", "04_big_mac_thermos_cup_1000ml.jpg", "tumbler", None, None,
  "☕ Big 1000 ml thermal tumbler (thermos cup) in 316 stainless steel with handle and straw: Big Mac Thermos Cup, 1,000৳\n\n"
  "Big Mac 316 Stainless Steel Thermos Cup (1000 ml)\nশীতে গরম চায়ের জন্য বড় সাইজের ফ্লাস্ক কাপ।\n\n"
  "✔️ 316 stainless steel\n✔️ 1000 ml large capacity\n✔️ Handle and straw\n✔️ Leak resistant lid\n\n"
  "💰 Price: 1,000৳ (regular 1,300৳)\n📩 Inbox us for available colours\n\nTea, coffee or water: what would you fill it with? 👇\n\n" + CTA),
 ("portable-rechargeable-massage-gun-product-first", "21:30", "05_massage_gun.jpg", "massage", None, None,
  "💆 Portable rechargeable massage gun with 4 interchangeable heads, powerful yet quiet motor and lightweight design, 850৳\n\n"
  "Portable Rechargeable Massage Gun\nক্লান্ত পেশির আরামে রিচার্জেবল ম্যাসাজ গান।\n\n"
  "✔️ 4 interchangeable massage heads\n✔️ Powerful yet quiet motor\n✔️ Lightweight ergonomic design\n✔️ Rechargeable, use at home or on the go\n✔️ For gym, office workers and everyday relaxation\n\n"
  "💰 Price: 850৳ (regular 1,200৳)\n\nGym days or long office hours: who needs this most? 👇\n\n" + CTA),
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
