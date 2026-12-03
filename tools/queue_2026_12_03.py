"""Queue 3 Dec 2026 posts (5 images, NEW style set 28, no Reels per owner). Exactly 5 hashtags each, no dashes."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
D = "2026-12-03"
B = "posts/batch-2026-12-03/"
POSTS = [
 dict(slug="proove-intro-pro-earbuds-led-display-case-battery-check", time="11:30", type="image", media=[B + "01_proove_intro_pro.jpg"], cat="earbuds", brand="proove", cap=
"""🎧 Wireless earbuds with an LED display charging case, Transparent ENC for clear calls and Bluetooth 5.4: Proove Intro Pro, 2,300৳

Proove Intro Pro (APP) Black TWS (Official)
ইয়ারবাডের চার্জ কত আছে দেখুন কেসের ডিসপ্লেতেই।

✔️ 13mm driver, powerful sound
✔️ Transparent ENC for clear calls
✔️ Bluetooth 5.4, touch control
✔️ LED display charging case
✔️ Up to 6 hours playback

💰 Price: 2,300৳

How often do you forget to charge your earbuds? Be honest 😄👇
"""),
 dict(slug="kodomo-baby-care-facts-lotion-powder-toothpaste-toothbrush", time="13:30", type="image", media=[B + "02_kodomo_baby_care.jpg"], cat="baby", brand="kodomo", cap=
"""🧴 Kodomo baby care from 200৳: extra mild baby lotion powder 180 ml, sugar free kids toothpaste and soft baby toothbrush

Gentle care, every single day
বেবি কেয়ারে কোডোমো লোশন পাউডার, টুথপেস্ট আর টুথব্রাশ।

1️⃣ Kodomo Baby Lotion Powder, Extra Mild 180 ml
✔️ Goes on as lotion, dries to soft powder
✔️ Dust free, absorbs moisture, from 0+ months
💰 720৳ (regular 880৳)

2️⃣ Kodomo Toothbrush
✔️ Soft, gentle bristles
✔️ For 0.5 to 3 years, child friendly handle
💰 200৳ (regular 400৳)

3️⃣ Kodomo Baby Toothpaste
✔️ 1000 ppm fluoride + xylitol, sugar free
✔️ Orange cream flavour, for kids 0.5+ years
💰 280৳ (regular 400৳)

Which one is on your shopping list? Comment 1, 2 or 3 👇
"""),
 dict(slug="smart-led-temperature-bottle-500ml-check-the-lid", time="16:30", type="image", media=[B + "03_smart_led_bottle.jpg"], cat="bottle", brand=None, cap=
"""🌡️ Smart thermal flask with LED temperature display on the lid, 500 ml double wall stainless steel, Black and White, 350৳

Smart LED Temperature Bottle (500 ml)
ঢাকনাতেই তাপমাত্রা দেখায় এই স্মার্ট ফ্লাস্ক।

✔️ LED temperature display on the lid
✔️ Double wall insulation
✔️ 500 ml stainless steel
✔️ Slim and travel friendly
✔️ Colours: Black and White

💰 Price: 350৳ (regular 700৳)

Tea or coffee in your flask this winter? ☕👇
"""),
 dict(slug="oraimo-spacebox-speaker-facts-light-show-bass", time="20:00", type="image", media=[B + "04_oraimo_spacebox.jpg"], cat="speaker", brand="oraimo", cap=
"""🔊 Portable Bluetooth speaker with a personalized light show, thumping bass, 8W output and 1800mAh battery: Oraimo SpaceBox, 1,841৳

Oraimo SpaceBox Portable Bluetooth Speaker (Official)
শীতের রাতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার।

✔️ Personalized light show
✔️ Thumping bass
✔️ 8W audio output, 45mm driver
✔️ 1800mAh battery

💰 Price: 1,841৳ (regular 2,299৳)

Rooftop adda or room party: where does it play first? 🎶👇
"""),
 dict(slug="silent-alarm-clock-silent-nights-no-tick-tock", time="21:30", type="image", media=[B + "05_silent_alarm_clock.jpg"], cat="clock", brand=None, cap=
"""⏰ Silent alarm clock with no ticking sound, precise quartz movement and a classic twin bell design for your bedside, 500৳

Silent Alarm Clock
টিকটিক শব্দহীন অ্যালার্ম ঘড়িতে শান্তির ঘুম।

✔️ Non ticking, silent operation
✔️ Precise quartz movement
✔️ Classic twin bell design
✔️ Elegant bedside decor

💰 Price: 500৳ (regular 800৳)

Does a ticking clock keep you awake too? Good night 🌙
"""),
]
q = json.load(open("scheduler/queue.json")); ids = {e["id"] for e in q}; sets = []
for p in POSTS:
    pid = f"{D}-{p['slug']}"; assert pid not in ids, pid
    tags = pick(p["cat"], brand=p["brand"], seed=pid)
    sets.append(tuple(sorted(tags)))
    cap = retag(p["cap"].rstrip() + "\n\n" + CTA, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap and "#EverydayCart" not in cap and "#Reels" not in cap
    for m in p["media"]: assert os.path.exists(m), m
    e = {"id": pid, "time": f"{D}T{p['time']}:00+06:00", "type": p["type"], "media": p["media"], "caption": cap, "networks": ["facebook", "instagram"]}
    q.append(e); print(pid, tags)
assert len(set(sets)) == len(sets)
q.sort(key=lambda e: e["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)
