"""Queue 20 Dec 2026 image posts (product first PF/PG). No Reels (owner request 2 Dec 2026).
20:00 = top demand item (Have a Good Time Insulated Steel Thermal Tumbler 750 ml)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-20"; B = "posts/batch-2026-12-20/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
posts = [
 ("proove-intro-pro-earbuds-led-case-product-first", "11:30", "01_proove_intro_pro.jpg", "earbuds", "proove", None,
  "🎧 Wireless earbuds with an LED display charging case, Transparent ENC for clear calls and Bluetooth 5.4: Proove Intro Pro, 2,300৳\n\n"
  "Proove Intro Pro (APP) Black TWS (Official)\nকেসের ডিসপ্লেতেই দেখুন ইয়ারবাডের চার্জ কত আছে।\n\n"
  "✔️ LED display charging case\n✔️ Transparent ENC for clear calls\n✔️ 13mm driver, powerful sound\n✔️ Bluetooth 5.4, touch control\n✔️ Up to 6 hours playback\n\n"
  "💰 Price: 2,300৳\n\nDo you check your earbuds' charge before leaving home? 👇\n\n" + CTA),
 ("minitree-duckbill-mumpot-280ml-product-first", "13:30", "02_minitree_mumpot.jpg", "babyfeed", "minitree", None,
  "🍼 Baby mumpot (sippy cup) 280 ml with a soft duckbill spout and two easy grip handles, pink or sky blue: Minitree Mumpot, 400৳\n\n"
  "Minitree Duckbill Mumpot 280 ml\nসোনামণির পানি খাওয়া সহজ করতে নরম স্পাউটের মাম্পট।\n\n"
  "✔️ Soft duckbill spout\n✔️ Two easy grip handles\n✔️ 280 ml capacity\n✔️ Pink or sky blue\n✔️ For babies 3+ months\n\n"
  "💰 Price: 400৳ (regular 550৳)\n\nPink or sky blue for your little one? 💕👇\n\n" + CTA),
 ("insulated-lunch-box-2-6l-product-first", "16:30", "03_insulated_lunch_box.jpg", "lunchbox", None, None,
  "🍱 Insulated lunch box 2.6L with food grade stainless steel interior, keeps meals hot or cold for up to 12 hours, 3,000৳\n\n"
  "Premium 3 Layer Stainless Steel Insulated Lunch Box\nশীতের দুপুরে অফিসে গরম খাবারের জন্য স্টিলের লাঞ্চ বক্স।\n\n"
  "✔️ Keeps meals hot or cold for up to 12 hours\n✔️ 2.6L large capacity\n✔️ Food grade stainless steel interior\n✔️ Leak proof design\n✔️ Easy carry handle\n\n"
  "💰 Price: 3,000৳ (regular 4,500৳)\n\nWhat's in your tiffin tomorrow? 👇\n\n" + CTA),
 ("have-a-good-time-thermal-tumbler-750ml-top-demand", "20:00", "04_have_a_good_time_tumbler.jpg", "tumbler", None, None,
  "☕ 750 ml insulated stainless steel thermal tumbler in pastel pink with a secure lid and carry handle: Have a Good Time Tumbler, 1,000৳\n\n"
  "Have a Good Time Insulated Steel Thermal Tumbler, Pastel Pink\nশীতের চা কফি সাথে রাখুন পিংক থার্মাল টাম্বলারে।\n\n"
  "✔️ 750 ml capacity\n✔️ Insulated stainless steel\n✔️ Secure lid\n✔️ Convenient carry handle\n✔️ For work, university and travel\n\n"
  "💰 Price: 1,000৳ (regular 1,200৳)\n\nCha or coffee: what goes in yours? ☕👇\n\n" + CTA),
 ("wireless-audio-picks-spacebuds-lite-necklace-lite-awei-ka5", "21:30", "05_wireless_audio_picks.jpg", "earbuds", "oraimo", "#BluetoothSpeaker",
  "🎧 Wireless audio picks: Oraimo SpaceBuds Lite earbuds, Oraimo Necklace Lite neckband and Awei KA5 20W Bluetooth speaker\n\n"
  "Earbuds, neckband or speaker: pick yours\nআপনার পছন্দের ইয়ারবাড, নেকব্যান্ড বা ব্লুটুথ স্পিকার বেছে নিন।\n\n"
  "1️⃣ Oraimo SpaceBuds Lite (Official)\n✔️ Up to 40 hours playtime with case\n✔️ AI call noise cancellation, Bluetooth 5.4\n💰 1,310৳ (regular 1,496৳)\n\n"
  "2️⃣ Oraimo Necklace Lite ENC Wireless Neckband (Official)\n✔️ Up to 30 hours playtime\n✔️ ENC noise cancellation in calls\n💰 1,300৳ (regular 1,485৳)\n\n"
  "3️⃣ Awei KA5 20W Portable Bluetooth Speaker\n✔️ 10W x 2 output, 2400mAh battery\n✔️ IPX5 waterproof, Bluetooth 5.3\n💰 2,525৳ (regular 2,849৳)\n\n"
  "Which one is yours: 1, 2 or 3? 👇\n\n" + CTA),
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
