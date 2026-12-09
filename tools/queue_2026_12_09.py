"""Queue 9 Dec 2026 image posts (style set 34). No Reels (owner request 2 Dec 2026)."""
import json, os, re
from hashtags import pick, retag

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = "2026-12-09"; B = f"posts/batch-{D}/"
CTA = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"

posts = [
    ("11:30", "oraimo-spacebuds-neo-plus-sticker-games-music-calls", "01_oraimo_spacebuds_neo_plus.jpg", ("earbuds", "oraimo"),
     """🎧 Oraimo wireless earbuds for games, music and calls: Sound360 spatial audio, low latency game mode and up to 30 hours battery, 1,940৳

Oraimo SpaceBuds Neo+ (Official), Off-White
গেম গান আর কলের জন্য একটাই ইয়ারবাড।

✔️ Sound360 spatial audio
✔️ Low latency game mode
✔️ 2 noise reducing mics for clear calls
✔️ Up to 30 hours battery life
✔️ Bluetooth 5.4, IPX4 water resistant

💰 Price: 1,940৳ (regular 2,189৳)

Gaming, music or calls: which one would you use them for most? 👇"""),
    ("13:30", "baby-toilet-seat-reducer-stall-one-brave-step", "02_baby_toilet_seat.jpg", ("baby", None),
     """🚽 Baby toilet seat reducer with soft cushion, secure handles and splash guard for easier potty training, 800৳

Soft Cushioned Baby Toilet Seat Reducer with Handles
বাচ্চার পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট।

✔️ Soft cushioned seat
✔️ Secure handles to hold on
✔️ Splash guard
✔️ Waterproof, easy to clean
✔️ For 18 months and above

💰 Price: 800৳ (regular 1,000৳)

Parents, what helped your little one most with potty training? Share your tips 💕👇"""),
    ("16:30", "winter-flask-stall-316-bottle-big-mac-cup-led-bottle", "03_winter_flask_stall.jpg", ("bottle", None),
     """☕ Winter flasks for hot tea and coffee from 350৳: 316 steel thermal bottle 700 ml, Big Mac thermos cup 1000 ml and Smart LED temperature bottle 500 ml

Hot tea all day, pick your flask
শীতে গরম চা কফির জন্য পছন্দের ফ্লাস্ক বেছে নিন।

1️⃣ 316 Stainless Steel Thermal Bottle, 700 ml
✔️ 316 stainless steel
✔️ Safety lock lid
💰 800৳ (regular 1,100৳)

2️⃣ Big Mac 316 Stainless Steel Thermos Cup, 1000 ml
✔️ 316 stainless steel
✔️ Handle and straw, leak resistant lid
💰 1,000৳ (regular 1,300৳)

3️⃣ Smart LED Temperature Bottle, 500 ml
✔️ LED temperature display on the lid
✔️ Double wall insulation, Black and White
💰 350৳ (regular 700৳)

Which one goes in your bag this winter? Comment 1, 2 or 3 👇"""),
    ("20:00", "elephant-plush-18-inch-sticker-softest-winter-hug", "04_elephant_plush.jpg", ("toys", None),
     """🐘 Elephant plush soft toy, 18 inch, super soft and huggable: a sweet winter gift for kids and loved ones, 750৳

617 Elephant Plush Soft Toy (18 inch)
ছোট্ট সোনার জন্য নরম তুলতুলে হাতির সফট টয়, মিষ্টি একটা উপহার।

✔️ 18 inch size
✔️ Super soft and huggable
✔️ A sweet gift for kids and loved ones

💰 Price: 750৳ (regular 1,100৳)

Who would you gift this soft hug to? Tag them 🤗👇"""),
    ("21:30", "awei-ka5-20w-bluetooth-speaker-stall-winter-night-adda", "05_awei_ka5_speaker.jpg", ("speaker", "awei"),
     """🔊 20W portable Bluetooth speaker with IPX5 waterproofing and a 2400mAh battery: Awei KA5, 2,525৳

Awei KA5 20W Portable Bluetooth Speaker
শীতের রাতের আড্ডা জমাতে ২০ ওয়াটের ব্লুটুথ স্পিকার।

✔️ 10W x 2 output power
✔️ 2400mAh battery
✔️ 7.5 to 8 hours playback (at 70% volume)
✔️ IPX5 waterproof
✔️ Bluetooth 5.3

💰 Price: 2,525৳ (regular 2,849৳)

What song starts your winter night adda? 👇"""),
]

qp = os.path.join(ROOT, "scheduler/queue.json")
q = json.load(open(qp, encoding="utf-8"))
ids = {e["id"] for e in q}
sets = set()
for t, slug, fn, (cat, brand), body in posts:
    pid = f"{D}-{slug}"
    tags = pick(cat, brand=brand, seed=pid)
    cap = retag(body + "\n\n" + CTA, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap, pid
    assert "#EverydayCart" not in cap and "#Reels" not in cap
    assert os.path.exists(os.path.join(ROOT, B + fn)), fn
    sets.add(tuple(sorted(tags)))
    if pid in ids: continue
    q.append({"id": pid, "time": f"{D}T{t}:00+06:00", "type": "image", "media": [B + fn], "caption": cap,
              "networks": ["facebook", "instagram"]})
    print(t, pid, " ".join(tags))
assert len(sets) == len(posts)
json.dump(q, open(qp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
