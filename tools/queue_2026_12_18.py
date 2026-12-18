"""Queue 18 Dec 2026 image posts (product first PF/PG). No Reels (owner request 2 Dec 2026).
20:00 = top demand item (316 Stainless Steel Thermal Bottle 700 ml)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-18"; B = "posts/batch-2026-12-18/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
posts = [
 ("oraimo-spacebuds-neo-plus-earbuds-product-first", "11:30", "01_oraimo_spacebuds_neo_plus.jpg", "earbuds", "oraimo", None,
  "🎧 Wireless earbuds for games, music and calls with Sound360 spatial audio, low latency game mode and up to 30 hours battery: Oraimo SpaceBuds Neo+, 1,940৳\n\n"
  "Oraimo SpaceBuds Neo+ (Official), Off-White\nগেম গান আর কলের জন্য একটাই ইয়ারবাড।\n\n"
  "✔️ Sound360 spatial audio\n✔️ Low latency game mode\n✔️ 2 noise reducing mics for clear calls\n✔️ Up to 30 hours battery life\n✔️ Bluetooth 5.4, IPX4 water resistant\n\n"
  "💰 Price: 1,940৳ (regular 2,189৳)\n\nGames, music or calls: what would you use them for most? 👇\n\n" + CTA),
 ("baby-toilet-seat-reducer-handles-product-first", "13:30", "02_baby_toilet_seat_reducer.jpg", "baby", None, None,
  "🚽 Baby toilet seat reducer with soft cushion, secure handles and splash guard for potty training, 800৳\n\n"
  "Soft Cushioned Baby Toilet Seat Reducer with Handles\nবাচ্চার পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট।\n\n"
  "✔️ Soft cushioned seat\n✔️ Secure handles to hold on\n✔️ Splash guard\n✔️ Waterproof, easy to clean\n✔️ For 18 months and above\n\n"
  "💰 Price: 800৳ (regular 1,000৳)\n\nParents, share your best potty training tip 💕👇\n\n" + CTA),
 ("gift-ideas-under-1000-elephant-plush-massage-gun-awei-t108", "16:30", "03_gift_ideas_under_1000.jpg", "gift", None, None,
  "🎁 Gift ideas under 1,000৳: 18 inch elephant plush soft toy, rechargeable massage gun and Awei T108 wireless earbuds\n\n"
  "3 gift ideas under 1,000৳\nপ্রিয়জনের জন্য পছন্দের উপহার বেছে নিন।\n\n"
  "1️⃣ 617 Elephant Plush Soft Toy (18 inch)\n✔️ Super soft and huggable\n💰 750৳ (regular 1,100৳)\n\n"
  "2️⃣ Portable Rechargeable Massage Gun\n✔️ 4 interchangeable massage heads\n✔️ Powerful yet quiet motor, lightweight\n💰 850৳ (regular 1,200৳)\n\n"
  "3️⃣ Awei T108 Wireless Earbuds (Official), Black\n✔️ ENC for clear calls, 13mm drivers\n✔️ Up to 20 hours with the case\n💰 950৳ (regular 1,199৳)\n\n"
  "Who is the gift for? Comment 1, 2 or 3 👇\n\n" + CTA),
 ("316-steel-thermal-bottle-700ml-top-demand", "20:00", "04_316_thermal_bottle_700ml.jpg", "bottle", None, None,
  "☕ 700 ml thermal flask bottle in 316 stainless steel with a safety lock lid and carry handle for winter tea, 800৳\n\n"
  "316 Stainless Steel Thermal Bottle, 700 ml\nশীতে সাথে রাখুন নিজের থার্মাল ফ্লাস্ক বোতল।\n\n"
  "✔️ 316 stainless steel\n✔️ 700 ml water capacity\n✔️ Safety lock lid\n✔️ Easy carry handle\n\n"
  "💰 Price: 800৳ (regular 1,100৳)\n\nTea or coffee: what goes in your flask? ☕👇\n\n" + CTA),
 ("stainless-steel-water-pot-tea-jug-product-first", "21:30", "05_stainless_steel_water_pot.jpg", "kitchen", None, None,
  "☕ Insulated stainless steel water pot (tea jug) with double wall interior and leak proof lid for hot tea at home or office, 1,000৳\n\n"
  "Stainless Steel Water Pot\nশীতের সন্ধ্যায় গরম চায়ের জন্য স্টিলের জগ।\n\n"
  "✔️ Double wall insulated interior\n✔️ Leak proof lid\n✔️ Ergonomic handle\n✔️ Modern matte finish\n✔️ For tea, coffee, milk, juice or water\n\n"
  "💰 Price: 1,000৳ (regular 1,400৳)\n\nHow many cups of cha in your evening adda? 👇\n\n" + CTA),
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
