"""Queue 8 Dec 2026 posts (5 images, NEW style set 33, no Reels per owner). Exactly 5 hashtags each, no dashes."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
D = "2026-12-08"
B = "posts/batch-2026-12-08/"
POSTS = [
 dict(slug="colmi-p81-calling-smartwatch-phone-stays-in-pocket", time="11:30", type="image", media=[B + "01_colmi_p81_watch.jpg"], cat="smartwatch", brand="colmi", cap=
"""⌚ Calling smart watch with Bluetooth calling, 1.9 inch HD display and IP68 water resistance: COLMI P81, 1,350৳

COLMI P81 Calling Smartwatch
ফোন পকেটে রেখেই কল ধরুন স্মার্ট ওয়াচে।

✔️ Bluetooth calling
✔️ 1.9 inch HD display
✔️ 100+ sports modes
✔️ IP68 water resistance
✔️ 300mAh battery

💰 Price: 1,350৳ (regular 1,540৳)

Where do you miss calls the most: bike, bazar or office? 👇
"""),
 dict(slug="kodomo-baby-care-rickshaw-lotion-powder-toothpaste-toothbrush", time="13:30", type="image", media=[B + "02_kodomo_baby_care.jpg"], cat="baby", brand="kodomo", cap=
"""🧴 Kodomo baby care from 200৳: extra mild baby lotion powder 180 ml, sugar free kids toothpaste and soft kids toothbrush

Gentle care for little ones
শিশুর যত্নে কোডোমো বেবি লোশন পাউডার, টুথপেস্ট আর টুথব্রাশ।

1️⃣ Kodomo Baby Lotion Powder, Extra Mild 180 ml
✔️ Goes on as lotion, dries to soft powder
✔️ Dust free, absorbs moisture, from 0+ months
💰 720৳ (regular 880৳)

2️⃣ Kodomo Baby Toothpaste
✔️ 1000 ppm fluoride + xylitol, sugar free
✔️ Orange cream flavour, for kids 0.5+ years
💰 280৳ (regular 400৳)

3️⃣ Kodomo Toothbrush
✔️ Soft, gentle bristles
✔️ For 0.5 to 3 years, child friendly handle
💰 200৳ (regular 400৳)

Which one does your little one need first? Comment 1, 2 or 3 👇
"""),
 dict(slug="premium-thermal-tumbler-860ml-straw-rainbow", time="16:30", type="image", media=[B + "03_premium_thermal_tumbler.jpg"], cat="tumbler", brand=None, cap=
"""🥤 Thermal tumbler 860 ml with reusable straw, double wall vacuum insulation and side handle for winter tea and coffee, 800৳

Premium Thermal Tumbler 860 ml
শীতের চা কফির জন্য ৮৬০ মিলি থার্মাল টাম্বলার।

✔️ 860 ml capacity
✔️ Double wall vacuum insulation
✔️ Reusable straw included
✔️ Leak resistant lid
✔️ Comfortable side handle

💰 Price: 800৳ (regular 1,200৳)
📩 Inbox us for available colours

Cha or coffee: what goes in your tumbler first? ☕👇
"""),
 dict(slug="awei-t88-earbuds-budget-big-on-features-rickshaw", time="20:00", type="image", media=[B + "04_awei_t88_earbuds.jpg"], cat="earbuds", brand="awei", cap=
"""🎧 Budget wireless earbuds under 1,000৳ with ANC support, IPX6 water resistance and Bluetooth 5.4: Awei T88, 990৳

Awei T88 Wireless Earbuds, Black
কম দামে ভালো ইয়ারবাড, এখন মাত্র ৯৯০ টাকায়।

✔️ ANC support
✔️ 10mm driver unit
✔️ IPX6 water resistant
✔️ Bluetooth 5.4, touch control
✔️ 1 hour fast charging

💰 Price: 990৳ (regular 1,450৳)

Music, calls or online classes: what do you use earbuds for most? 👇
"""),
 dict(slug="forkan-trolley-luggage-winter-tour-ready-rainbow", time="21:30", type="image", media=[B + "05_forkan_trolley_luggage.jpg"], cat="travel", brand=None, cap=
"""🧳 Hard shell trolley luggage with smooth 360° spinner wheels, lightweight and spacious, 20 and 24 inch sizes, from 4,000৳

FORKAN Premium Hard Shell Trolley Luggage
শীতের ট্যুরে মজবুত ট্রলি ব্যাগ সাথে নিন।

✔️ Durable hard shell body
✔️ Smooth 360° spinner wheels
✔️ Spacious interior
✔️ Lightweight design
✔️ 20 inch and 24 inch sizes

💰 Price: from 4,000৳ (regular 5,500৳)
📩 Inbox us for available sizes and colours

Planning a winter trip? Tag the friend who always overpacks 😄👇
"""),
]

if __name__ == "__main__":
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    qp = os.path.join(root, "scheduler", "queue.json")
    q = json.load(open(qp, encoding="utf-8"))
    ids = {e["id"] for e in q}
    sets = set()
    for p in POSTS:
        pid = f"{D}-{p['slug']}"
        cap = p["cap"].rstrip() + "\n\n" + CTA
        tags = pick(p["cat"], brand=p["brand"], seed=pid)
        cap = retag(cap, tags)
        assert len(re.findall(r"#\w+", cap)) == 5, cap
        assert "—" not in cap and "–" not in cap, pid
        assert "#EverydayCart" not in cap and "#Reels" not in cap
        assert tuple(tags) not in sets; sets.add(tuple(tags))
        for m in p["media"]: assert os.path.exists(os.path.join(root, m)), m
        if pid in ids: continue
        q.append({"id": pid, "time": f"{D}T{p['time']}:00+06:00", "type": p["type"], "media": p["media"],
                  "caption": cap, "networks": ["facebook", "instagram"]})
        print(pid, tags)
    json.dump(q, open(qp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
