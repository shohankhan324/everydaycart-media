# Everyday Cart daily posting runbook

The owner (Engr Md Shohan Khan) wants Everyday Cart's Facebook Page and Instagram (@everydaycart.bd) to get
**4 to 5 high-quality image posts every day** (no Reels for now: on 2 Dec 2026 the owner said "For now don't make any reels for everyday cart, just post images"; skip every Reel step below until he says otherwise) (reduced from 8 to 10 on 8 Nov 2026 because too many posts a day
were splitting reach; fewer, more attractive posts reach more people), prepared and scheduled
automatically without waiting for his approval. Posts publish themselves through `scheduler/` (GitHub Actions + Meta
Graph API): adding entries to `scheduler/queue.json` and pushing to `main` is all that is needed.

## Hard rules (from the owner)

- **Product first design (owner, 17 Dec 2026: "focus on product mainly so people can easily understand").** Use
  `tools/render_product.py` (PF single, PG collection; example `tools/pf_2026_12_17.py`) for every post: the product big
  and centred on a plain soft background, clear product name on top, one short benefit line, a big price badge, three
  short feature chips, the Bangla line and the order bar. No scenes or props (carts, phones, machines, boards) that
  compete with the product. "A different design every day" now means different colours and products, not new gimmicks.
- **One top demand item every day (owner, 17 Dec 2026).** One of the daily posts (the 20:00 peak slot) is always a
  product with the most views and demand. Use the list in `posts/top_demand.json` (rotate through it, still in stock);
  refresh it from Metricool post reach, link clicks and comments when those numbers become meaningful.

- **Flat designs only**, no 3D. Top-notch, clean finishing: look at every rendered image close up before queueing.
- **Logo on every post and Reel**, small, in a corner (the toolkit templates already do this). Since 10 Nov 2026 the logo is
  the "everydaycart" wordmark in `tools/assets/logo.png`; never use the old bag logo (`logo_old.png`).
- **A different design every day**: never reuse the previous day's style set (see `posts/style_log.json`).
- **Only in-stock products** (`is_in_stock` true in `products/products.json`), and only colours that are in stock.
- **Prices exactly as on the store.** Run the `sync-products.yml` workflow first (`gh workflow run sync-products.yml`,
  wait for it, `git pull`). Show a regular (struck) price only when it is known from earlier captions or the store.
- **Captions**: hook line with an emoji, product name, ✔️ feature lines, `💰 Price: X৳ (regular Y৳)`, then exactly
  `⚡ Limited stock available!\n🛒 Order now: everydaycart.online\n📩 Or inbox us to place your order`, then the hashtag
  line. **No em dashes or en dashes anywhere** (assert this in code).
- **Hashtags: exactly 5 per post, from `tools/hashtags.py`** (`pick(category, brand=..., seed=post_id)` then
  `retag(caption, tags)`; assert `len(re.findall(r'#\w+', caption)) == 5`). Instagram caps captions at 5 hashtags since
  Dec 2025 and posts with more lose reach; Facebook also works best with 3 to 5. Mix: 1 BD shopping tag + 1 BD category
  tag + 2 product/brand tags people search + 1 location tag. Rotate (seeded by post id) so no two posts share the same set.
  No #EverydayCart, #Reels, #Explore or other generic tags. For a product type not in the library, add it to `CAT`.
- **Reach**: the first line is what people see before "more", so make it a keyword-rich hook naming the product type
  (e.g. "🎧 Wireless earbuds under 1,000৳ with clear calls"), not just a generic line. Add one short, natural Bangla line
  that uses the Bangla search word for the product (e.g. ইয়ারবাড, স্মার্ট ওয়াচ, ফ্লাস্ক, বেবি ফিডার). Ask a question
  or give a reason to comment on some posts. Reels get the most reach: hook in the first 1 to 2 seconds.
- Never invent features, claims (e.g. hours a bottle keeps heat), reviews, discounts or offers. Use only what the store
  listing or earlier captions in `scheduler/queue.json` say. Offers, discounts, coupons and sale posts (e.g. the 11.11 draft in
  `posts/drafts/`) need the owner's approval: never queue them yourself.
- **No posts for Hindu festivals or observances.** Bangladesh national days and international days are fine; the
  weekly occasion reminder task handles those separately.
- Original music only (the synth tracks in `tools/make_music.py` and `tools/reels/drive.py`). No copyrighted songs, no
  stock photos of real people, no AI-generated people.

## Daily procedure

1. `git pull`. Check `scheduler/queue.json` for entries already dated today; if today already has 5+ posts, stop.
2. Refresh product data (sync workflow above). Pick products **not featured in the last 2 to 3 days** (check queue ids),
   mixing categories: gadgets (earbuds, watches, speakers, neckband), thermal bottles, baby care, home and gifts.
   One or two collection posts (several products in one image) per day are good.
3. Cutouts live in `tools/cutouts/hq/NN.png` (and `cutouts/flat/`). For a product without a cutout, add a job to
   `tools/prep_hq.py` (rembg `isnet-general-use`; `big()` for small photos) and run it. Inspect the cutout on a dark
   background before using it.
4. Images: write `tools/batch_YYYY_MM_DD.py` following the latest one. Style sets:
   set 1 = `render_flat` A/B/C, set 2 = `render_styles` D/E/F, set 3 = `render_styles3` G/H, set 4 = `render_styles4` I/J, set 5 = `render_styles5` K/L, set 6 = `render_styles6` M/N, set 7 = `render_styles7` O/P, set 8 = `render_styles8` Q/R, set 9 = `render_styles9` S/T, set 10 = `render_styles10` U/V, set 11 = `render_styles11` W/X, set 12 = `render_styles12` Y/Z, set 13 = `render_styles13` AA/AB, set 14 = `render_styles14` AC/AD, set 15 = `render_styles15` AE/AF, set 16 = `render_styles16` AG/AH, set 17 = `render_styles17` AI/AJ, set 18 = `render_styles18` AK/AL, set 19 = `render_styles19` AM/AN, set 20 = `render_styles20` AO/AP, set 21 = `render_styles21` AQ/AR, set 22 = `render_styles22` AS/AT, set 23 = `render_styles23` AU/AV, set 24 = `render_styles24` AW/AX, set 25 = `render_styles25` AY/AZ, set 26 = `render_styles26` BA/BB, set 31 = `render_styles31` BK/BL (ludo board, folk art frame), set 32 = `render_styles32` BM/BN (kantha quilt, jigsaw puzzle), set 33 = `render_styles33` BO/BP (rickshaw art panel, retro rainbow arches), set 34 = `render_styles34` BQ/BR (market stall awning, die-cut sticker sheet), set 35 = `render_styles35` BS/BT (retro arcade screen, echo type poster), set 36 = `render_styles36` BU/BV (playing card poster with poker chips, snow globe poster), set 37 = `render_styles37` BW/BX (fairy lights night poster with hanging ornaments, honeycomb hexagon poster), set 38 = `render_styles38` BY/BZ (terrazzo tile poster, city map pin poster), set 39 = `render_styles39` CA/CB (postage stamp poster with airmail frame, gift tag poster with ribbon bow), set 40 = `render_styles40` CC/CD (vending machine poster with slot collection mode, paper cut winter night with price in the moon), set 41 = `render_styles41` CE/CF (gingham picnic poster with bunting and plate collection mode, dial gauge poster with price knob tab), set 42 = `render_styles42` CG/CH (shopping cart poster with price flag and basket collection mode, phone shop screen poster with product card and list collection mode) (Bangla line on the image via Hind Siliguri; avoid commas inside Bangla strings on images, the Bengali font has no comma glyph, and draw a trailing `?` in Poppins as `template_v` does). Rotate so today differs
   from yesterday; log it in `posts/style_log.json`. Add a new set when the owner may be tired of these.
   Output to `posts/batch-YYYY-MM-DD/`. Render, then view a contact sheet and fix any overflow, tiny product or clash.
5. Reels (1 every day): reuse and vary the engines in `tools/reels/` (`reels9.py`: guess the price,
   this or that, Bangla POV, unboxing, under 1,000, gift guide, top 5, good night; `anim.py`: day story, cart fill,
   product drop, Bangla winter). Change products, colours and hooks every time. Bangla text uses `TB()` (Hind Siliguri).
   1080x1920, 30 fps, 10 to 25 s, music muxed. Check sample frames before queueing. Save to `videos/YYYY-MM-DD/`.
6. Schedule at peak times, Dhaka time (+06:00): about 11:30, 13:30, 16:30, 18:30 (Reel), 20:00 and 21:30 (skip one
   image slot on 4-post days), alternating categories,
   Reels between image posts. Queue entry: `{"id": "YYYY-MM-DD-slug", "time": "YYYY-MM-DDTHH:MM:00+06:00",
   "type": "image"|"carousel"|"reel", "media": ["repo/path"], "caption": "...", "networks": ["facebook","instagram"]}`
   plus `"cover_ms"` for Reels. If the run starts late, start the first slot at least 20 minutes from now.
7. Commit (images, videos, queue, style log, new scripts) and push to `main`. Wait about a minute, `git pull`, and read
   `scheduler/last_run.log`: it must say `Upcoming: N` and name today's first post. If a post from yesterday shows an
   error in `scheduler/state.json`, note it in the summary.
8. Finish with a short summary for the owner: a table of today's times and posts, any Reels, and anything that needs
   his attention (e.g. a product out of stock, a price that changed, a failed post).
