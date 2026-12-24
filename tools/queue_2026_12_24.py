"""Queue 24 Dec 2026 image posts (no Reels, owner 2 Dec 2026)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
ROOT = os.path.join(os.path.dirname(__file__), "..")
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
B = "posts/batch-2026-12-24/"
POSTS = [
 ("2026-12-24-oraimo-watch-5-lite-calling-smartwatch-product-first", "11:30", "01_oraimo_watch_5_lite.jpg", "smartwatch", "oraimo",
  "⌚ Calling smart watch with HD voice calls, 2.01 inch display, IP68 and 7 days battery: Oraimo Watch 5 Lite, 1,650৳\n\n"
  "Oraimo Watch 5 Lite Smart Watch (Official)\nফোন ব্যাগে থাকলেও কল ধরুন অফিসিয়াল স্মার্ট ওয়াচে।\n\n"
  "✔️ HD voice in calls\n✔️ 2.01 inch TFT HD display\n✔️ AI generated watch faces\n✔️ IP68 dust and water resistance\n✔️ 105+ sports modes, 7 days battery life\n\n"
  "💰 Price: 1,650৳ (regular 1,870৳)\n\n" + CTA),
 ("2026-12-24-minitree-tritan-baby-bottle-7oz-product-first", "13:30", "02_minitree_tritan_bottle_7oz.jpg", "babyfeed", "minitree",
  "🍼 BPA free Tritan baby feeding bottle with easy grip handles, 210 ml (7 oz) for 3+ months: Minitree Tritan Baby Bottle, 450৳\n\n"
  "Minitree Tritan Baby Bottle with Handles (7 oz)\nছোট্ট হাতে ধরার মতো হ্যান্ডেলসহ বেবি ফিডার।\n\n"
  "✔️ BPA free Tritan, lightweight and durable\n✔️ Soft nipple\n✔️ Easy grip handles\n✔️ 210 ml (7 oz) capacity\n✔️ For babies 3+ months\n\n"
  "💰 Price: 450৳ (regular 650৳)\n\n" + CTA),
 ("2026-12-24-elephant-plush-soft-toy-18-inch-product-first", "16:30", "03_elephant_plush_soft_toy.jpg", "toys", None,
  "🐘 Soft toy gift for kids: 18 inch elephant plush stuffed animal, super soft and huggable, 750৳\n\n"
  "617 Elephant Plush Soft Toy (18 inch)\nছোট্ট সোনামণির জন্য নরম তুলতুলে হাতির সফট টয়।\n\n"
  "✔️ 18 inch size\n✔️ Super soft and huggable\n✔️ Sweet gift for kids\n\n"
  "💰 Price: 750৳ (regular 1,100৳)\n\nWho would you gift this little elephant to? 👇\n\n" + CTA),
 ("2026-12-24-316-thermal-bottle-700ml-top-demand", "20:00", "04_316_thermal_bottle_700ml.jpg", "bottle", None,
  "☕ 700 ml thermal bottle (thermos flask) in 316 stainless steel with safety lock lid: 316 Steel Thermal Bottle, 800৳\n\n"
  "316 Stainless Steel Thermal Bottle (700 ml)\nশীতে গরম চা সাথে রাখুন নিজের থার্মাল ফ্লাস্কে।\n\n"
  "✔️ 316 stainless steel\n✔️ 700 ml capacity\n✔️ Safety lock lid\n\n"
  "💰 Price: 800৳ (regular 1,100৳)\n📩 Inbox us for available colours\n\nTea, coffee or hot water: what goes in your flask this winter? 👇\n\n" + CTA),
 ("2026-12-24-wireless-sound-picks-awei-t88-necklace-lite-awei-ka5", "21:30", "05_wireless_sound_picks.jpg", "earbuds", "#BluetoothSpeaker",
  "🎧 Wireless earbuds, neckband or Bluetooth speaker: Awei T88, Oraimo Necklace Lite and Awei KA5 20W, from 990৳\n\n"
  "Wireless sound picks\nইয়ারবাড, নেকব্যান্ড না স্পিকার: আপনার পছন্দ কোনটা?\n\n"
  "1️⃣ Awei T88 Wireless Earbuds\n✔️ ANC support, IPX6 waterproof\n✔️ Bluetooth 5.4, touch controls\n💰 990৳ (regular 1,450৳)\n\n"
  "2️⃣ Oraimo Necklace Lite Wireless Neckband (Official)\n✔️ Up to 30 hours playtime\n✔️ Noise cancellation in calls, dual device connectivity\n💰 1,300৳ (regular 1,485৳)\n\n"
  "3️⃣ Awei KA5 20W Portable Bluetooth Speaker\n✔️ 10W x 2 output, Bluetooth 5.3\n✔️ IPX5 waterproof, 7.5 to 8 h playback at 70% volume\n💰 2,525৳ (regular 2,849৳)\n\n"
  "Which one fits you best? Comment 1, 2 or 3 👇\n\n" + CTA),
]
qp = os.path.join(ROOT, "scheduler/queue.json"); q = json.load(open(qp))
ids = {e["id"] for e in q}; sets = set()
for pid, t, f, cat, brand, cap in POSTS:
    tags = pick(cat, brand=brand, seed=pid) if not (brand or "").startswith("#") else pick(cat, seed=pid, extra=brand); cap = retag(cap, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, pid
    assert "\u2014" not in cap and "\u2013" not in cap, pid
    assert "#EverydayCart" not in cap and "#Reels" not in cap
    assert tuple(tags) not in sets; sets.add(tuple(tags))
    assert os.path.exists(os.path.join(ROOT, B + f))
    if pid in ids: continue
    q.append({"id": pid, "time": f"2026-12-24T{t}:00+06:00", "type": "image", "media": [B + f], "caption": cap,
              "networks": ["facebook", "instagram"]})
    print(t, tags)
q.sort(key=lambda e: e["time"])
json.dump(q, open(qp, "w"), ensure_ascii=False, indent=2); open(qp, "a").write("\n")
