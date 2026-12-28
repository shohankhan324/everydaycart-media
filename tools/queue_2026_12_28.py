"""Queue 28 Dec 2026 image posts (no Reels)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2026-12-28"; B = "posts/batch-2026-12-28/"
TAIL = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
POSTS = [
 ("11:30", "awei-ka5-20w-bluetooth-speaker-new-year-adda-product-first", "01_awei_ka5_speaker.jpg", "speaker", "awei",
  """🔊 20W portable Bluetooth speaker with stereo sound, IPX5 waterproofing and up to 8 hours playback: Awei KA5, 2,525৳

Awei KA5 20W Portable Bluetooth Speaker
নতুন বছরের আড্ডা জমাতে ২০ ওয়াটের ব্লুটুথ স্পিকার।

✔️ 10W x 2 stereo output
✔️ 2400mAh battery
✔️ 7.5 to 8 hours playback (at 70% volume)
✔️ IPX5 waterproof
✔️ Bluetooth 5.3

💰 Price: 2,525৳ (regular 2,849৳)

Which song plays first on new year night? 🎶👇"""),
 ("13:30", "baby-toilet-seat-reducer-potty-training-product-first", "02_baby_toilet_seat_reducer.jpg", "baby", None,
  """🚽 Baby toilet seat reducer with soft cushion, secure handles and splash guard for easy potty training, 18 months and above, 800৳

Soft Cushioned Baby Toilet Seat Reducer with Handles
পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট।

✔️ Soft cushioned seat
✔️ Secure handles to hold on
✔️ Splash guard
✔️ Waterproof, easy to clean surface
✔️ For 18 months and above

💰 Price: 800৳ (regular 1,000৳)

Parents, any potty training tip that worked for you? 💕👇"""),
 ("16:30", "new-year-gadget-picks-oraimo-watch-5-lite-awei-t88-necklace-lite", "03_gadget_gift_picks.jpg", "gadgets", None,
  """🎁 New year gadget gifts from 990৳: Oraimo Watch 5 Lite calling smart watch, Awei T88 wireless earbuds and Oraimo Necklace Lite neckband

New Year Gadget Picks
নতুন বছরে প্রিয়জনকে দিন স্মার্ট ওয়াচ বা ইয়ারবাড।

1️⃣ Oraimo Watch 5 Lite Smart Watch (Official)
✔️ HD voice calls, 2.01 inch HD display
✔️ IP68, 7 days battery life
💰 1,650৳ (regular 1,870৳)

2️⃣ Awei T88 Wireless Earbuds
✔️ ANC support, IPX6 waterproof
✔️ Bluetooth 5.4, touch controls
💰 990৳ (regular 1,450৳)

3️⃣ Oraimo Necklace Lite Wireless Neckband (Official)
✔️ Up to 30 hours playtime
✔️ Noise cancellation in calls, dual device connectivity
💰 1,300৳ (regular 1,485৳)

Who are you gifting this new year? Comment 1, 2 or 3 👇"""),
 ("20:00", "smart-led-temperature-bottle-500ml-top-demand", "04_smart_led_bottle.jpg", "bottle", None,
  """🌡️ Smart thermal flask with LED temperature display on the lid, 500 ml double wall stainless steel, Black and White, only 350৳

Smart LED Temperature Bottle (500 ml)
ঢাকনাতেই তাপমাত্রা দেখায় এই স্মার্ট থার্মাল ফ্লাস্ক।

✔️ LED temperature display on the lid
✔️ Double wall insulation
✔️ 500 ml stainless steel
✔️ Slim and travel friendly
✔️ Colours: Black and White

💰 Price: 350৳ (regular 700৳)

Tea, coffee or warm water: what goes in yours this winter? ☕👇"""),
 ("21:30", "silent-alarm-clock-no-ticking-product-first", "05_silent_alarm_clock.jpg", "clock", None,
  """⏰ Silent alarm clock with non ticking quartz movement and classic twin bell design for peaceful sleep, 500৳

Silent Alarm Clock
শান্ত ঘুমের জন্য টিকটিক শব্দহীন অ্যালার্ম ঘড়ি।

✔️ Non ticking, silent operation
✔️ Precise quartz movement
✔️ Classic design for bedroom or study table

💰 Price: 500৳ (regular 800৳)

New year plan: waking up early? Tell us your alarm time ⏰👇"""),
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
