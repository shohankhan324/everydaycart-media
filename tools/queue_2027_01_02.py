"""Queue 2 Jan 2027 image posts (no Reels). Top demand (20:00): Premium Thermal Water Bottle 600 ml.
Store sync failing (Store API returns no products); prices from the last synced products.json and earlier captions."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hashtags import pick, retag
D = "2027-01-02"; B = "posts/batch-2027-01-02/"
TAIL = "⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order"
POSTS = [
 ("11:30", "oraimo-spacebuds-neo-plus-spatial-audio-earbuds-product-first", "01_oraimo_spacebuds_neo_plus.jpg", "earbuds", "oraimo",
  """🎧 Wireless earbuds with Sound360 spatial audio, low latency game mode and up to 30 hours battery: Oraimo SpaceBuds Neo+, 1,940৳

Oraimo SpaceBuds Neo+ (Official), Off-White
গেম, গান আর কলের জন্য অফিসিয়াল ইয়ারবাড।

✔️ Sound360 spatial audio
✔️ Low latency game mode
✔️ 2 noise reducing mics for clear calls
✔️ Up to 30 hours battery life
✔️ Bluetooth 5.4, IPX4 water resistant

💰 Price: 1,940৳ (regular 2,189৳)"""),
 ("13:30", "baby-toilet-seat-reducer-soft-cushion-handles-product-first", "02_baby_toilet_seat_reducer.jpg", "baby", None,
  """🚽 Baby toilet seat reducer with soft cushion, secure handles and splash guard for easy potty training, 18 months and above: 800৳

Soft Cushioned Baby Toilet Seat Reducer with Handles
পটি ট্রেনিং সহজ করতে নরম বেবি টয়লেট সিট।

✔️ Soft cushioned seat
✔️ Secure handles to hold on
✔️ Splash guard
✔️ Waterproof, easy to clean surface
✔️ For 18 months and above

💰 Price: 800৳ (regular 1,000৳)

Parents, at what age did your little one start potty training? 👇"""),
 ("16:30", "weekend-home-picks-silent-alarm-clock-elephant-plush-bbq-grill", "03_weekend_picks.jpg", "home", "#AlarmClock",
  """🏠 Weekend home picks from 500৳: silent alarm clock with no ticking, 18 inch elephant plush soft toy and portable BBQ grill machine

Weekend Home Picks
ঘুম, খেলা আর ছাদের বারবিকিউর জন্য দরকারি জিনিস।

1️⃣ Silent Alarm Clock
✔️ Non ticking, silent quartz movement
✔️ Classic twin bell design
💰 500৳ (regular 800৳)

2️⃣ 617 Elephant Plush Soft Toy
✔️ 18 inch size
✔️ Super soft and huggable
💰 750৳ (regular 1,100৳)

3️⃣ Portable BBQ Grill Machine
✔️ Durable steel body, adjustable charcoal tray
✔️ Manual air blower for heat control
💰 5,500৳ (regular 9,500৳)

Which one is on your list this weekend: 1, 2 or 3? 👇"""),
 ("20:00", "premium-thermal-water-bottle-600ml-straw-top-demand", "04_premium_thermal_bottle.jpg", "bottle", None,
  """🥤 Thermal water bottle 600 ml with built in straw, leak proof flip top lid and comfortable side handle: 800৳

Premium Thermal Water Bottle (600 ml)
অফিস বা ক্লাসে সাথে রাখুন স্ট্র সহ থার্মাল ফ্লাস্ক।

✔️ 600 ml capacity
✔️ Leak proof flip top lid
✔️ Built in straw
✔️ Comfortable side handle

💰 Price: 800৳ (regular 1,250৳)

Winter mornings: hot tea or warm water in your bottle? ☕👇"""),
 ("21:30", "colmi-p81-calling-smartwatch-1-9-inch-product-first", "05_colmi_p81.jpg", "smartwatch", "colmi",
  """⌚ Calling smart watch under 1,500৳ with Bluetooth calling, 1.9 inch HD display and IP68: COLMI P81, 1,350৳

COLMI P81 Calling Smartwatch
ফোন পকেটে রেখেই কল ধরুন এই স্মার্ট ওয়াচে।

✔️ Bluetooth calling
✔️ 1.9 inch HD display
✔️ 100+ sports modes
✔️ IP68 water resistance
✔️ 300mAh battery

💰 Price: 1,350৳ (regular 1,540৳)"""),
]
q = json.load(open("scheduler/queue.json"))
ids = {p["id"] for p in q}; sets = []
assert [p["id"] for p in q if p["time"].startswith(D)] == []
for t, slug, f, cat, brand, body in POSTS:
    pid = f"{D}-{slug}"
    assert pid not in ids and os.path.exists(B + f)
    tags = pick(cat, extra=brand, seed=pid) if (brand or "").startswith("#") else pick(cat, brand=brand, seed=pid)
    cap = retag(body + "\n\n" + TAIL, tags)
    assert len(re.findall(r"#\w+", cap)) == 5, cap
    assert "—" not in cap and "–" not in cap and "#EverydayCart" not in cap and "#Reels" not in cap
    assert tuple(tags) not in sets; sets.append(tuple(tags))
    q.append({"id": pid, "time": f"{D}T{t}:00+06:00", "type": "image", "media": [B + f], "caption": cap,
              "networks": ["facebook", "instagram"]})
    print(t, pid, tags)
q.sort(key=lambda p: p["time"])
json.dump(q, open("scheduler/queue.json", "w"), ensure_ascii=False, indent=2)

td = json.load(open("posts/top_demand.json"))
td["last_featured"][D] = 328
json.dump(td, open("posts/top_demand.json", "w"), ensure_ascii=False, indent=2)
sl = json.load(open("posts/style_log.json"))
key = [k for k, v in sl.items() if isinstance(v, dict) and "2027-01-01" in v][0]
sl[key][D] = ("PF/PG product first (render_product); sage+rust Oraimo SpaceBuds Neo+, lavender+teal baby toilet seat reducer, "
              "apricot cream+cobalt PG weekend home picks (silent alarm clock, elephant plush, BBQ grill), ice blue+orange "
              "Premium Thermal Bottle 600 ml (top demand, 20:00), blush+navy COLMI P81. No Reel (owner: images only for now)")
json.dump(sl, open("posts/style_log.json", "w"), ensure_ascii=False, indent=2)
