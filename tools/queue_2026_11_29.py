"""Queue 29 Nov 2026 posts (5 images, NEW style set 24, + 1 Reel). Exactly 5 hashtags each, no dashes."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
D = "2026-11-29"
B = "posts/batch-2026-11-29/"
POSTS = [
 dict(slug="colmi-p81-calling-smartwatch-morning-walk", time="11:30", type="image", media=[B + "01_colmi_p81_watch.jpg"], cat="smartwatch", brand="colmi", cap=
"""⌚ Calling smart watch for morning walks with 1.9 inch HD display, Bluetooth calling, 100+ sports modes and IP68, 1,350৳

COLMI P81 Calling Smartwatch
সকালের হাঁটায় ফোন পকেটে রেখে কল ধরুন স্মার্ট ওয়াচেই।

✔️ 1.9 inch HD display
✔️ Bluetooth calling
✔️ 100+ sports modes
✔️ IP68 water resistance
✔️ 300mAh battery

💰 Price: 1,350৳ (regular 1,540৳)

Morning walk or evening walk: when do you step out? 👇
"""),
 dict(slug="baby-toilet-seat-reducer-comfy-potty-training", time="13:30", type="image", media=[B + "02_baby_toilet_seat.jpg"], cat="baby", brand=None, cap=
"""🚽 Baby toilet seat reducer with soft cushion, secure handles and splash guard for comfy potty training, 800৳

Soft Cushioned Baby Toilet Seat Reducer with Handles
বাচ্চার পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট।

✔️ Soft cushioned seat
✔️ Secure handles to hold on
✔️ Splash guard
✔️ Waterproof, easy to clean
✔️ For 18 months and above

💰 Price: 800৳ (regular 1,000৳)

Tag a parent who is starting potty training soon 💕
"""),
 dict(slug="winter-flasks-316-thermal-bottle-led-bottle", time="16:30", type="image", media=[B + "03_winter_flask_duo.jpg"], cat="bottle", brand=None, cap=
"""☕ Thermal bottle 700 ml (800৳) and smart LED temperature bottle 500 ml (350৳) for hot winter tea and coffee

Hot tea all afternoon, pick your flask
শীতে গরম চায়ের জন্য পছন্দের ফ্লাস্ক বেছে নিন।

1️⃣ 316 Stainless Steel Thermal Bottle, 700 ml
✔️ 316 stainless steel
✔️ Safety lock lid
💰 800৳ (regular 1,100৳)

2️⃣ Smart LED Temperature Bottle, 500 ml
✔️ LED temperature display on the lid
✔️ Double wall insulation, stainless steel
✔️ Black and White
💰 350৳ (regular 700৳)

Which one goes in your bag? Comment 1 or 2 👇
"""),
 dict(slug="reel-proove-intro-pro-hello-clear-calls", time="18:30", type="reel", cover_ms=1500,
      media=["videos/2026-11-29/1830_reel-proove-intro-pro-hello-clear-calls.mp4"], cat="earbuds", brand="proove", cap=
"""🎧 Wireless earbuds with Transparent ENC for clear calls, 13mm driver and LED display case: Proove Intro Pro, 2,300৳

Hello? Can you hear me? Now they can.
জ্যাম বা অফিসে, ইয়ারবাডে কল হবে পরিষ্কার।

Proove Intro Pro (APP) Black TWS (Official)
✔️ 13mm driver, powerful sound
✔️ Transparent ENC for clear calls
✔️ Bluetooth 5.4, touch control
✔️ LED display charging case
✔️ Up to 6 hours playback

💰 Price: 2,300৳

Calls or music: what do you use earbuds for most? Comment 1 or 2 👇
"""),
 dict(slug="oraimo-spacebox-speaker-light-show-adda", time="20:00", type="image", media=[B + "04_oraimo_spacebox.jpg"], cat="speaker", brand="oraimo", cap=
"""🔊 Portable Bluetooth speaker with a personalized light show, thumping bass and 1800mAh battery for winter night adda, 1,841৳

Oraimo SpaceBox Portable Bluetooth Speaker (Official)
আড্ডা জমাতে লাইট শো সহ ব্লুটুথ স্পিকার।

✔️ Personalized light show
✔️ Thumping bass
✔️ 8W audio output, 45mm driver
✔️ 1800mAh battery

💰 Price: 1,841৳ (regular 2,299৳)

What is your winter adda song tonight? 🎶👇
"""),
 dict(slug="steel-water-pot-hot-tea-cold-night", time="21:30", type="image", media=[B + "05_steel_water_pot.jpg"], cat="kitchen", brand=None, cap=
"""☕ Insulated stainless steel water pot with double wall interior and leak proof lid for hot tea on cold nights, 1,000৳

Stainless Steel Water Pot
শীতের রাতে গরম চায়ের জন্য স্টিলের জগ।

✔️ Double wall insulated interior
✔️ Leak proof lid
✔️ Ergonomic handle
✔️ Modern matte finish
✔️ For tea, coffee, milk or water at home and office

💰 Price: 1,000৳ (regular 1,400৳)

Cha or coffee before bed? Good night 🌙
"""),
]
q = json.load(open("scheduler/queue.json")); ids = {e["id"] for e in q}; sets = []
for p in POSTS:
    pid = f"{D}-{p['slug']}"; assert pid not in ids, pid
    tags = pick(p["cat"], brand=p["brand"], seed=pid, extra=p.get("extra")); sets.append(tuple(sorted(tags)))
    cap = retag(p["cap"].rstrip() + "\n\n" + CTA, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap and "#EverydayCart" not in cap and "#Reels" not in cap
    for m in p["media"]: assert os.path.exists(m), m
    e = {"id": pid, "time": f"{D}T{p['time']}:00+06:00", "type": p["type"], "media": p["media"], "caption": cap, "networks": ["facebook", "instagram"]}
    if "cover_ms" in p: e["cover_ms"] = p["cover_ms"]
    q.append(e); print(pid, tags)
assert len(set(sets)) == len(sets)
q.sort(key=lambda e: e["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
