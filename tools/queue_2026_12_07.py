"""Queue 7 Dec 2026 posts (5 images, NEW style set 32, no Reels per owner). Exactly 5 hashtags each, no dashes."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hashtags import pick, retag
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
D = "2026-12-07"
B = "posts/batch-2026-12-07/"
POSTS = [
 dict(slug="proove-intro-pro-earbuds-missing-piece-commute", time="11:30", type="image", media=[B + "01_proove_intro_pro.jpg"], cat="earbuds", brand="proove", cap=
"""🎧 Wireless earbuds with an LED display charging case, Transparent ENC for clear calls and Bluetooth 5.4: Proove Intro Pro, 2,300৳

Proove Intro Pro (APP) Black TWS (Official)
ইয়ারবাডের চার্জ কত আছে দেখুন কেসের ডিসপ্লেতেই।

✔️ 13mm driver, powerful sound
✔️ Transparent ENC for clear calls
✔️ Bluetooth 5.4, touch control
✔️ LED display charging case
✔️ Up to 6 hours playback

💰 Price: 2,300৳

Bus, CNG or bike: how do you get to work every day? 👇
"""),
 dict(slug="baby-care-kit-10-pc-stitched-with-love-kantha", time="13:30", type="image", media=[B + "02_baby_care_kit.jpg"], cat="baby", brand=None, cap=
"""👶 10 piece baby care kit for newborns with nail care tools, hair brush, comb, thermometer and nasal aspirator in one box, 480৳

10 Pc Baby Care Kit (Pink and Sky Blue)
নবজাতকের যত্নে দরকারি সব এক বক্সে, ১০ পিসের বেবি কেয়ার কিট।

✔️ Nail care tools
✔️ Hair brush and comb
✔️ Thermometer
✔️ Nasal aspirator
✔️ Compact, organized box, a lovely gift for new parents 🎁

💰 Price: 480৳ (regular 650৳)

Gifting a new mom soon? Tag her 💕
"""),
 dict(slug="stainless-steel-water-pot-hot-tea-all-evening-puzzle", time="16:30", type="image", media=[B + "03_stainless_water_pot.jpg"], cat="kitchen", brand=None, cap=
"""☕ Insulated stainless steel water pot with double wall interior and leak proof lid for hot tea on winter evenings, 1,000৳

Stainless Steel Water Pot
শীতের সন্ধ্যায় গরম চায়ের জন্য স্টিলের জগ।

✔️ Double wall insulated interior
✔️ Leak proof lid
✔️ Ergonomic handle
✔️ Modern matte finish
✔️ For tea, coffee, milk, juice or water at home, office or gatherings

💰 Price: 1,000৳ (regular 1,400৳)

How many cups of cha in your evening adda? ☕👇
"""),
 dict(slug="oraimo-spacebox-speaker-winter-nights-kantha", time="20:00", type="image", media=[B + "04_oraimo_spacebox.jpg"], cat="speaker", brand="oraimo", cap=
"""🔊 Portable Bluetooth speaker with a personalized light show, thumping bass, 8W output and 1800mAh battery: Oraimo SpaceBox, 1,841৳

Oraimo SpaceBox Portable Bluetooth Speaker (Official)
শীতের রাতের আড্ডায় রঙিন আলোর ব্লুটুথ স্পিকার।

✔️ Personalized light show
✔️ Thumping bass
✔️ 8W audio output, 45mm driver
✔️ 1800mAh battery

💰 Price: 1,841৳ (regular 2,299৳)

What is the first song on your winter night playlist? 🎶👇
"""),
 dict(slug="gift-ideas-teddy-bear-massage-gun-silent-alarm-clock-puzzle", time="21:30", type="image", media=[B + "05_gift_puzzle_collection.jpg"], cat="gift", brand=None, cap=
"""🎁 Gift ideas from 500৳: 22 inch big teddy bear, rechargeable massage gun and silent alarm clock

Gifts that fit just right
প্রিয়জনের জন্য পছন্দের উপহার বেছে নিন।

1️⃣ 22" Big Teddy Bear
✔️ 22 inch, super soft premium plush
✔️ Perfect for cuddling and gifting
💰 1,150৳ (regular 2,000৳)

2️⃣ Portable Rechargeable Massage Gun
✔️ 4 interchangeable massage heads
✔️ Powerful yet quiet motor, lightweight
💰 850৳ (regular 1,200৳)

3️⃣ Silent Alarm Clock
✔️ Non ticking, silent operation
✔️ Precise quartz movement, classic design
💰 500৳ (regular 800৳)

Which gift fits your person? Comment 1, 2 or 3 👇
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
