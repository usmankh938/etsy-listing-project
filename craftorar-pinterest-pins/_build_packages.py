#!/usr/bin/env python3
"""Build PIN-PACKAGES.md with verified 800-character descriptions."""

from __future__ import annotations

from pathlib import Path

OUT = Path(__file__).resolve().parent / "PIN-PACKAGES.md"


def _complete_sentences() -> dict[int, str]:
    """Map exact character length to a complete extra sentence, including the leading space."""
    sentences = [
        "Save this pin.",
        "Open the listing.",
        "Check shipping first.",
        "Confirm the live options.",
        "Keep it on a relevant board.",
        "It is a useful everyday find.",
        "Shop the original product page.",
        "Compare delivery before you buy.",
        "This is a non-affiliate product link.",
        "Confirm colour and size on the listing.",
        "Save it until you are ready to order.",
        "Check recent buyer photos on the listing.",
        "It is meant to be used, not left in a drawer.",
        "Tap through when you want the live product page.",
        "Review voltage, size and finish before you checkout.",
        "Keep this pin for a later shop if the timing is better.",
        "Choose the option that fits your home, then open the listing.",
        "Shoppers should confirm delivery time for their own country.",
        "Use the original AliExpress page for live price and shipping.",
        "A practical click is better than another unused novelty item.",
        "Save the pin, then compare shipping to the USA, UK, Canada or Australia.",
        "Open the original listing if you want current stock, colour and delivery details.",
        "This Craftorar pin is ready to publish with the original product link attached below.",
        "Keep it on your board and open the listing only when you are ready to check live details.",
        "If you like the look, the next step is the original AliExpress page rather than a search result.",
        "Save pin.",
        "Save a pin.",
        "See listing.",
        "Check details.",
        "Check the page.",
        "See the page.",
        "Open this listing.",
        "Keep the pin.",
        "View the page.",
        "See it later.",
        "A handy daily find.",
        "A small useful home find.",
        "A small useful kitchen find.",
        "A small useful travel find.",
        "A small useful beauty find.",
        "A small useful seasonal find.",
        "Keep this Craftorar pick on a relevant board.",
        "Keep this Craftorar pick for a later shop.",
        "A useful find for a real home rather than unused clutter.",
    ]
    by_len: dict[int, str] = {}
    spaced = [" " + s.strip() for s in sentences]
    for a in spaced:
        by_len[len(a)] = a
        for b in spaced:
            combo = a + b
            by_len.setdefault(len(combo), combo)
    return by_len


COMPLETE = _complete_sentences()


def exact800(core: str, seed: str) -> str:
    """Join a complete core paragraph with a unique complete closer of exact remaining length."""
    core = " ".join(core.split()).rstrip()
    if not core.endswith((".", "!", "?")):
        core += "."
    seed = " ".join(seed.split()).rstrip(".") + "."
    budget = 800 - len(core)
    if budget < 16:
        raise SystemExit(f"core too long ({len(core)}): needs room for a closer")
    closer = " " + seed
    rem = budget - len(closer)
    if rem < 0:
        raise SystemExit(f"seed too long by {-rem}: {seed!r} (core {len(core)})")
    if rem == 0:
        text = core + closer
    else:
        extra = COMPLETE.get(rem)
        if extra is None:
            available = ", ".join(str(k) for k in sorted(COMPLETE) if 8 <= k <= 100)
            raise SystemExit(f"missing extra length {rem} for {seed!r}. have {available}")
        text = core + closer + extra
    if len(text) != 800:
        raise SystemExit(f"exact800 failed: {len(text)} {text[-80:]!r}")
    if "  " in text or not text.endswith((".", "!", "?")):
        raise SystemExit(f"format issue: {text[-80:]!r}")
    return text


MTS = "https://madetospark.com/pinterest-trends"
PRED = "https://newsroom.pinterest.com/news/pinterest-predicts-2026/"
IDEAL = "https://www.idealhome.co.uk/all-rooms/christmas-window-drawing-trend"

PINS = [
    {
        "n": 1,
        "name": "Snowflake and Santa Static Window Clings for Glass",
        "category": "Seasonal home decor",
        "why": "Winter window art is a verified December 2026 Pinterest rising search. Removable snowflake clings are the shoppable product behind that idea: they photograph on glass, go up in one evening and come down without paint.",
        "trend": (
            f"Keyword: winter window art. Status: Seasonal / Rising. Market: USA.\n"
            f"Verified: Made to Spark (updated 2 Dec 2026) reported Pinterest Trends API US data showing winter window art at 36× versus November. Source: {MTS}\n"
            "Why Pinterest users may buy: people saving winter window art want a ready-made glass look they can put up now, not a painted mural."
        ),
        "url": "https://www.aliexpress.com/item/1005006120131463.html",
        "title": "Snowflake Window Clings for Winter Window Art and Holiday Glass",
        "seed": "Craftorar kept this cling pack for winter window-art boards.",
        "desc": """Snowflake window clings are the shoppable version of winter window art. These static stickers go on glass without tape, so you can try a layout, restick a flake and still have the pane looking finished for photos. Pinterest users saving winter window art want something that shows up in daylight and comes down after the season without scraping paint. This pack is a low-commitment holiday buy for apartments and houses in the USA, UK, Canada and Australia. It is a decoration, not custom painted glass, so the look depends on window size and how you place the flakes. Open the original AliExpress listing to confirm pack contents and shipping. This pin uses a non-affiliate product link.""",
        "tag1": "Winter Decor",
        "tag2": "Holiday Windows",
        "image": "pins/pin-01-window-clings.jpg",
        "image_alt": "Craftorar Pinterest pin: snowflake window clings on a winter window",
    },
    {
        "n": 2,
        "name": "Liquid Chalk Markers for Glass, Windows and Blackboards",
        "category": "Seasonal home decor / DIY",
        "why": "Chalk-pen Christmas window art is one of the strongest December 2026 Pinterest craft searches. Liquid chalk markers are the actual product people need to make holiday window painting, and UK search interest in Christmas window drawing is independently documented.",
        "trend": (
            "Keyword: chalk pen window art christmas; holiday window painting. Status: Seasonal / Rising. Market: USA and United Kingdom.\n"
            f"Verified: Made to Spark (2 Dec 2026, Pinterest Trends API US) listed chalk pen window art christmas at 71× versus November (~7,734 searches/month) and holiday window painting at 16× (~9,059 searches/month). Made to Spark flagged the chalk-pen keyword as late for new pins to rank, but shopping interest is still live. Source: {MTS}\n"
            f"UK corroboration: Ideal Home (2 Dec 2026) reported Google searches for Christmas window art/drawing ideas up about 5,000% in the past month and said the look was trending on Pinterest the previous week. Source: {IDEAL}\n"
            "Why Pinterest users may buy: they want wipeable markers to draw snowflakes and wreaths on glass instead of buying a one-use sticker only."
        ),
        "url": "https://www.aliexpress.com/item/1005009543395961.html",
        "title": "Liquid Chalk Markers for Christmas Window Art and Glass Drawing",
        "seed": "Craftorar kept these markers for holiday window-painting boards.",
        "desc": """Liquid chalk markers are what people actually buy when they save Christmas window art. White and pastel pens on glass give you snowflakes, a wreath outline or a simple greeting, then wipe off when January arrives. That is more flexible than a fixed sticker set and cheaper than hiring a window artist. Shoppers in the USA, UK, Canada and Australia can use them on windows, mirrors and boards if the surface is non-porous. Results depend on the glass and on washing the nib; they are craft markers, not outdoor paint. If you want a last-minute window that still photographs well, this is a small kit. Open the original AliExpress listing for colour count and shipping. This pin uses a non-affiliate product link.""",
        "tag1": "Window Art",
        "tag2": "Christmas DIY",
        "image": "pins/pin-02-chalk-markers.jpg",
        "image_alt": "Craftorar Pinterest pin: liquid chalk markers and white Christmas window art",
    },
    {
        "n": 3,
        "name": "Oversized Natural Wood Bead Garland with Jute Tassels",
        "category": "Seasonal home decor",
        "why": "Garland on the mantel is a verified December 2026 Pinterest rising search. A chunky unfinished wood-bead garland is the farmhouse product people pin when they want a mantel that looks finished without a full tree redo.",
        "trend": (
            "Keyword: garland on mantle; mantle garland. Status: Seasonal / Rising. Market: USA.\n"
            f"Verified: Made to Spark (2 Dec 2026, Pinterest Trends API US) listed garland on mantle at 26× versus November (~10,535 searches/month) and mantle garland at 11× (~6,344 searches/month). Source: {MTS}\n"
            "Why Pinterest users may buy: mantel boards are full of wood-bead and greenery ideas; a ready-made bead garland is the clickable product behind those saves."
        ),
        "url": "https://www.aliexpress.com/item/1005005025943417.html",
        "title": "Chunky Wood Bead Garland for Farmhouse Christmas Mantel Decor",
        "seed": "Craftorar kept this bead garland for mantel and farmhouse boards.",
        "desc": """A chunky wood bead garland is the product behind a lot of mantel pins this month. Large unfinished beads and jute tassels drape across a fireplace shelf, mix with greenery and still look calm in cream and wood rather than loud red plastic. Pinterest users saving garland-on-mantle ideas want something they can hang in minutes and keep up after the tree comes down. It is a decorative strand, not a lit garland, so measure your mantel before you order and fluff the tassels after unpacking. Pair it with stockings or leave it up as year-round farmhouse texture. Shoppers in the USA, UK, Canada and Australia should check bead size and length on the original AliExpress page. This pin uses a non-affiliate product link.""",
        "tag1": "Mantel Decor",
        "tag2": "Farmhouse Christmas",
        "image": "pins/pin-03-wood-bead-garland.jpg",
        "image_alt": "Craftorar Pinterest pin: oversized wood bead garland draped on a white mantel",
    },
    {
        "n": 4,
        "name": "40cm Artificial Pine Wreath with Berries, Baubles and Rattan Base",
        "category": "Seasonal home decor",
        "why": "Door hanging is a live December Pinterest shopping cluster (snowman door, doorway garland). A berry-and-bauble pine wreath is the classic shoppable door piece for that search set.",
        "trend": (
            "Keyword: snowman door; doorway garland. Status: Seasonal / Rising. Market: USA.\n"
            f"Verified: Made to Spark (2 Dec 2026, Pinterest Trends API US) listed snowman door at 26× versus November (~10,300 searches/month) and doorway garland at 16× versus November. Those are door-decorating searches, not a wreath ranking invented here. A hanging pine wreath is the shoppable door product in that cluster. Source: {MTS}\n"
            "Why Pinterest users may buy: they want a finished front-door photo, and a 40cm wreath is an easier purchase than a custom snowman cutout."
        ),
        "url": "https://www.aliexpress.com/item/1005006125079570.html",
        "title": "40cm Pine Christmas Wreath for Front Door, Window and Holiday Entry",
        "seed": "Craftorar kept this wreath for front-door holiday boards.",
        "desc": """A 40cm pine wreath with berries, gold baubles and a rattan ring is the front-door version of the holiday entry pins people are saving right now. Hang it on a cream door or a window hook and you have a finished photo without wiring a full garland. Pinterest door-decor searches this month are about making the entrance look ready, and a wreath is the product that actually ships. It is artificial greenery, so fluff the branches after unpacking and check the diameter against your door. Shoppers in the USA, UK, Canada and Australia should confirm size and hanging loop on the original AliExpress listing. This pin uses a non-affiliate product link.""",
        "tag1": "Christmas Wreath",
        "tag2": "Front Door Decor",
        "image": "pins/pin-04-christmas-wreath.jpg",
        "image_alt": "Craftorar Pinterest pin: pine berry wreath hanging on a cream front door",
    },
    {
        "n": 5,
        "name": "Gold Glitter Iron Star Christmas Tree Topper",
        "category": "Seasonal home decor",
        "why": "Tree topper ideas is a verified December 2026 Pinterest home-decor rising search with tens of thousands of monthly searches. A gold glitter star is the classic shoppable topper.",
        "trend": (
            "Keyword: tree topper ideas. Status: Seasonal / Rising. Market: USA.\n"
            f"Verified: Made to Spark (2 Dec 2026, Pinterest Trends API US) listed tree topper ideas at 11× versus November, about 32,275 searches a month, in Home decor. Source: {MTS}\n"
            "Why Pinterest users may buy: tree boards are finished by the topper; a gold star is a single, giftable SKU with a clear before-and-after."
        ),
        "url": "https://www.aliexpress.com/item/1005008112215042.html",
        "title": "Gold Glitter Star Tree Topper for Christmas Tree Ideas",
        "seed": "Craftorar kept this star topper for Christmas tree boards.",
        "desc": """A gold glitter star tree topper is the last piece on a lot of Christmas tree idea pins. This iron star sits on the crown of the tree and reads clearly in photos, which is why tree-topper searches spike while people are still dressing the tree. It is an ornament, not a lighted sculpture, so check the spike or clip against your tree type before you buy and straighten the star after shipping. A simple gold topper also photographs well on a slim apartment tree, not only a full living-room spruce. Shoppers in the USA, UK, Canada and Australia can open the original AliExpress listing for colour options and shipping. This pin uses a non-affiliate product link and does not invent a discount.""",
        "tag1": "Christmas Tree",
        "tag2": "Holiday Decor",
        "image": "pins/pin-05-tree-topper.jpg",
        "image_alt": "Craftorar Pinterest pin: gold glitter star tree topper on a lit Christmas tree",
    },
    {
        "n": 6,
        "name": "4cm Square Matte Hair Claw Clips (Neutral Set)",
        "category": "Fashion accessories",
        "why": "Spring break outfit is already a rising Pinterest search in December 2026. Small square claw clips are a low-cost accessory people add to outfit boards and gift guides.",
        "trend": (
            "Keyword: spring break outfit. Status: Rising. Market: USA.\n"
            f"Verified: Made to Spark (2 Dec 2026, Pinterest Trends API US) listed spring break outfit at 1.8×, about 171.8K searches a month, as a holiday to pin for now. Source: {MTS}\n"
            "Why Pinterest users may buy: outfit boards need a small, photogenic hair piece; a matte square clip is a cheap add-on with gift potential."
        ),
        "url": "https://www.aliexpress.com/item/1005009709092067.html",
        "title": "Matte Square Hair Claw Clips for Spring Break Outfits and Everyday Hair",
        "seed": "Craftorar kept these clips for spring-outfit and hair boards.",
        "desc": """Matte square claw clips are a small fashion buy that shows up on spring outfit pins. A 4cm clip in cream, blush or brown holds a twist without looking like a novelty toy, which is why they sit well on Pinterest hair and packing boards. Drop a few in a pouch for travel, gym days or a last-minute gift when someone wants a useful accessory rather than another candle. They are a hair accessory, not a salon tool, so thick hair may need two clips or a larger size from the listing. Check the spring tension in recent buyer photos if you have very fine or very heavy hair. Shoppers in the USA, UK, Canada and Australia should confirm clip width and the colour pack on the original AliExpress page. This pin uses a non-affiliate product link.""",
        "tag1": "Hair Accessories",
        "tag2": "Spring Outfits",
        "image": "pins/pin-06-hair-clips.jpg",
        "image_alt": "Craftorar Pinterest pin: four matte square claw clips on linen",
    },
    {
        "n": 7,
        "name": "Mini PU Leather Jewelry Box with Ring Slots and Drawer",
        "category": "Gifts / jewelry storage",
        "why": "Valentine's Day is already a rising Pinterest search in December, with Made to Spark telling creators to pin by 31 December. A small jewelry box is a giftable product with buyer intent, not a generic trinket.",
        "trend": (
            "Keyword: valentines day. Status: Seasonal / Rising. Market: USA.\n"
            f"Verified: Made to Spark (2 Dec 2026, Pinterest Trends API US) listed valentines day at 1.7×, about 2.7M searches a month, and advised pinning by 31 December. Source: {MTS}\n"
            "Why Pinterest users may buy: gift and jewelry-organization boards need a small box that photographs open with rings and earrings."
        ),
        "url": "https://www.aliexpress.com/item/1005006386644310.html",
        "title": "Mini Jewelry Box Gift for Valentine's Day and Everyday Ring Storage",
        "seed": "Craftorar kept this jewelry box for Valentine gift boards.",
        "desc": """A mini jewelry box is an easy Valentine or birthday gift that still has a daily use. Open it on a dresser with rings and studs and it looks like the organization pins people save, without taking a full vanity. Pinterest Valentine searches are already climbing in December, which is when gift shoppers start clicking through. Keep everyday pairs in the slots and longer chains in the drawer so the box stays a working tray, not a clutter catcher. This is a small PU box, not a locked safe, so check compartment layout on the listing. Shoppers in the USA, UK, Canada and Australia can confirm colour and drawer style on the original AliExpress page. This pin uses a non-affiliate product link.""",
        "tag1": "Jewelry Storage",
        "tag2": "Valentine Gifts",
        "image": "pins/pin-07-jewelry-box.jpg",
        "image_alt": "Craftorar Pinterest pin: open mini cream jewelry box with rings and pearls",
    },
    {
        "n": 8,
        "name": "Folding LED Compact Mirror with Lighted Makeup Ring",
        "category": "Beauty accessories",
        "why": "Valentine's photoshoot is a verified rising Pinterest search. A lighted compact is the beauty tool people actually buy for makeup and photos, with Cool Blue frosted-makeup interest in the background.",
        "trend": (
            "Keyword: valentines photoshoot. Status: Seasonal / Rising. Market: USA.\n"
            f"Verified: Made to Spark (2 Dec 2026, Pinterest Trends API US) listed valentines photoshoot at 2×, about 139K searches a month. Source: {MTS}\n"
            f"Related Predicts context (not a substitute ranking): Pinterest Predicts 2026 Cool Blue listed frosted makeup at +150% year over year. Source: {PRED}\n"
            "Why Pinterest users may buy: photoshoot and makeup boards need even light; a folding LED compact is a small, giftable SKU."
        ),
        "url": "https://www.aliexpress.com/item/1005009993511631.html",
        "title": "Lighted LED Compact Mirror for Makeup and Valentine Photoshoot Prep",
        "seed": "Craftorar kept this compact for makeup and photoshoot boards.",
        "desc": """A folding LED compact puts light where you are looking, which is why it earns a place on makeup and photoshoot pins. Charge it, open the ring light and you can check foundation before a Valentine or night-out photo without hunting a bathroom bulb. Keep it in a bag for travel days when hotel lighting is unkind, then fold it flat so it does not take a makeup-case slot. It is a compact mirror, not a studio panel, so brightness depends on charge and the room. Wipe the glass and avoid tossing it loose with keys. Shoppers in the USA, UK, Canada and Australia should confirm charging type and diameter on the original AliExpress listing. This pin uses a non-affiliate product link.""",
        "tag1": "Makeup Tools",
        "tag2": "Beauty Gifts",
        "image": "pins/pin-08-led-compact.jpg",
        "image_alt": "Craftorar Pinterest pin: white folding LED compact mirror with ring light",
    },
    {
        "n": 9,
        "name": "Pocket Mini UV Umbrella with UPF Loop Handle",
        "category": "Travel accessories",
        "why": "Spring break outfit is rising on Pinterest now. A pocket UV umbrella is a practical travel add-on for sunny trip boards in the USA, UK, Canada and Australia.",
        "trend": (
            "Keyword: spring break outfit. Status: Rising. Market: USA, with travel use in UK, Canada and Australia.\n"
            f"Verified: Made to Spark (2 Dec 2026, Pinterest Trends API US) listed spring break outfit at 1.8×, about 171.8K searches a month. Source: {MTS}\n"
            "Why Pinterest users may buy: trip and outfit boards need a small sun accessory that photographs well and fits a bag."
        ),
        "url": "https://www.aliexpress.com/item/1005008578568124.html",
        "title": "Pocket Mini UV Umbrella for Spring Break Travel and Sunny Days",
        "seed": "Craftorar kept this mini umbrella for spring-travel boards.",
        "desc": """A pocket UV umbrella is the practical extra on spring-break packing pins. It folds small, sits in a tote and gives shade on a bright street without carrying a full-size canopy. Pinterest spring-outfit searches are already up in December, which is when people plan trips and click travel gadgets. Keep one in a work bag for unexpected sun, then clip the loop handle on a wrist when you need both hands. Coverage depends on canopy size; it is a mini umbrella, not a patio shade, and wind ratings vary. Shoppers in the USA, UK, Canada and Australia should confirm UPF claims and colour on the original AliExpress listing. This pin uses a non-affiliate product link.""",
        "tag1": "Travel Accessories",
        "tag2": "Spring Break",
        "image": "pins/pin-09-mini-umbrella.jpg",
        "image_alt": "Craftorar Pinterest pin: pocket mini UV umbrellas in white, pink and blue",
    },
    {
        "n": 10,
        "name": "600ml Ribbed Glass Cup with Lid and Straw",
        "category": "Lifestyle / drinkware",
        "why": "Iced drinkware is the shoppable object for Pinterest Predicts 2026 Cool Blue (blue drinks aesthetic, icy blue). A ribbed glass tumbler is Pinterest-native and giftable.",
        "trend": (
            "Keyword: blue drinks aesthetic; icy blue (Cool Blue). Status: Popular / Emerging. Market: global English-language Pinterest, including USA, UK, Canada and Australia.\n"
            f"Verified: Pinterest Predicts 2026 (English searches, Sep 2024–Aug 2025 vs prior year) listed blue drinks aesthetic +55% and icy blue +50% under Cool Blue. Source: {PRED}\n"
            "Why Pinterest users may buy: Cool Blue drink pins need a clear ribbed glass that looks good with ice and a straw."
        ),
        "url": "https://www.aliexpress.com/item/1005007481576682.html",
        "title": "Ribbed Glass Iced Coffee Cup for Cool Blue Drink Aesthetic",
        "seed": "Craftorar kept this tumbler for iced-coffee and Cool Blue boards.",
        "desc": """A 600ml ribbed glass cup is the everyday object behind iced-coffee and Cool Blue drink pins. Lid and straw make it usable at home; the ridges photograph well and give grip. Pinterest's own 2026 Cool Blue report showed rising searches for icy blue and blue drinks, which is why clear glassware still earns clicks. Use it for water and juice as well as coffee so it earns the shelf space. Glass needs ordinary care, hand-washing for the lid, and it is not a backpack travel mug. Shoppers in the USA, UK, Canada and Australia can confirm capacity and lid style on the original AliExpress listing. This pin uses a non-affiliate product link.""",
        "tag1": "Iced Coffee",
        "tag2": "Kitchen Aesthetic",
        "image": "pins/pin-10-glass-tumbler.jpg",
        "image_alt": "Craftorar Pinterest pin: ribbed iced coffee glass with bamboo lid and straw",
    },
    {
        "n": 11,
        "name": "5ml Refillable Travel Perfume Atomizer",
        "category": "Beauty / travel accessories",
        "why": "Scent Stacking is a Pinterest Predicts 2026 beauty trend with very large official search growth for niche perfume collections. A refillable atomizer is the travel product that lets people layer and carry scent.",
        "trend": (
            "Keyword: niche perfume collection; perfume layering combinations (Scent Stacking). Status: Popular / Emerging. Market: global English-language Pinterest.\n"
            f"Verified: Pinterest Predicts 2026 listed niche perfume collection +500%, perfume layering combinations +125%, scent layering +75% and perfume notes +80%. Source: {PRED}\n"
            "Why Pinterest users may buy: scent-stacking boards need a small bottle for carrying and layering perfume, not another full-size splash bottle."
        ),
        "url": "https://www.aliexpress.com/item/1005007473127231.html",
        "title": "Travel Perfume Atomizer for Scent Stacking and Niche Fragrance Layering",
        "seed": "Craftorar kept this atomizer for scent-stacking and travel boards.",
        "desc": """A 5ml travel atomizer is the practical buy behind Pinterest scent-stacking pins. Decant a niche perfume, drop it in a bag and layer it during the day without taking a glass bottle through security. Pinterest Predicts 2026 showed very large search growth for niche perfume collections and perfume layering, which is buyer intent, not a Craftorar sales claim. Keep one atomizer per scent if you like mixing notes, and label the barrel so you do not guess in a hotel room. It is a refillable sprayer; clean the nozzle and do not expect a sealed collector bottle. Shoppers in the USA, UK, Canada and Australia should confirm colour and fill method on the original AliExpress listing. This pin uses a non-affiliate product link.""",
        "tag1": "Perfume",
        "tag2": "Travel Beauty",
        "image": "pins/pin-11-perfume-atomizer.jpg",
        "image_alt": "Craftorar Pinterest pin: pink travel perfume atomizer on marble",
    },
    {
        "n": 12,
        "name": "Battery Copper Wire Fairy Lights",
        "category": "Seasonal home lighting",
        "why": "Winter wonderland hallway decorations is a verified December 2026 Pinterest rising search. Battery copper fairy lights are the shoppable lighting for that look.",
        "trend": (
            "Keyword: winter wonderland hallway decorations. Status: Seasonal / Rising. Market: USA.\n"
            f"Verified: Made to Spark (2 Dec 2026, Pinterest Trends API US) listed winter wonderland hallway decorations at 16× versus November (~2,609 searches/month), tagged New this year. Source: {MTS}\n"
            "Why Pinterest users may buy: hallway and window pins need flexible warm or colour lights that run on batteries, not a hardwired fixture."
        ),
        "url": "https://www.aliexpress.com/item/32990994328.html",
        "title": "Copper Fairy Lights for Winter Wonderland Hallway and Window Decor",
        "seed": "Craftorar kept these fairy lights for winter hallway boards.",
        "desc": """Battery copper fairy lights are the product behind winter hallway pins. Thin wire wraps a banister, a window or a jar and gives the glow people save on winter-wonderland boards. Pinterest search for winter wonderland hallway decorations is up sharply versus November, which is why a small string of lights still belongs in a December shopping set. Hide the battery pack behind a frame or in a vase so the wire is what you see. Check battery type and whether you want warm white or colour on the listing; this is decorative lighting, not a room lamp. Shoppers in the USA, UK, Canada and Australia should confirm length on the original AliExpress page. This pin uses a non-affiliate product link.""",
        "tag1": "Fairy Lights",
        "tag2": "Winter Home",
        "image": "pins/pin-12-fairy-lights.jpg",
        "image_alt": "Craftorar Pinterest pin: battery copper fairy lights in a winter still life",
    },
    {
        "n": 13,
        "name": "Embroidered Triangular Lace Scarf / Bandana",
        "category": "Fashion accessories",
        "why": "Laced Up is a Pinterest Predicts 2026 fashion trend; lace bandana searches grew +150%. A triangular lace scarf is the wearable product, not a nail sticker.",
        "trend": (
            "Keyword: lace bandana (Laced Up). Status: Popular / Emerging. Market: global English-language Pinterest.\n"
            f"Verified: Pinterest Predicts 2026 listed lace bandana +150%, lace doily +105% and lace nails +215% under Laced Up. Source: {PRED}\n"
            "Why Pinterest users may buy: Laced Up outfit pins need a triangular lace scarf they can actually order, not only a nail-art graphic."
        ),
        "url": "https://www.aliexpress.com/item/1005002322949959.html",
        "title": "Ivory Lace Bandana Scarf for Laced Up Outfits and Soft Hair Styling",
        "seed": "Craftorar kept this lace scarf for Laced Up fashion boards.",
        "desc": """An ivory triangular lace scarf is the wearable version of Pinterest's Laced Up look. Tie it as a bandana, a hair scarf or a collar accent and it photographs like the lace-doily pins without being a tablecloth. Pinterest Predicts 2026 reported lace bandana searches up 150% year over year, which is why this category belongs in a shopping set. Fold it small for a bag, then steam lightly if it arrives creased. Lace is delicate; check size and whether you want a fashion scarf or a longer mantilla on the listing. Shoppers in the USA, UK, Canada and Australia can open the original AliExpress page for colour. This pin uses a non-affiliate product link.""",
        "tag1": "Lace Fashion",
        "tag2": "Hair Scarves",
        "image": "pins/pin-13-lace-bandana.jpg",
        "image_alt": "Craftorar Pinterest pin: ivory embroidered lace triangle bandana on linen",
    },
    {
        "n": 14,
        "name": "Natural Shell Flower Brooch with Pearl Centre",
        "category": "Fashion accessories",
        "why": "Brooched is a Pinterest Predicts 2026 fashion trend with brooch aesthetic +110%. A shell-and-pearl flower pin is an heirloom-looking accessory people can gift and wear on a coat.",
        "trend": (
            "Keyword: brooch aesthetic (Brooched). Status: Popular / Emerging. Market: global English-language Pinterest.\n"
            f"Verified: Pinterest Predicts 2026 listed brooch aesthetic +110%, maximalist accessories +105% and heirloom jewelry +45%. Source: {PRED}\n"
            "Why Pinterest users may buy: Brooched outfit pins need a floral pin for a coat or knit, not only a vintage museum image."
        ),
        "url": "https://www.aliexpress.com/item/1005007036486714.html",
        "title": "Pearl Shell Flower Brooch for Coats, Knits and Heirloom Jewelry Style",
        "seed": "Craftorar kept this brooch for Brooched and coat-styling boards.",
        "desc": """A shell flower brooch with a pearl centre is the shoppable piece on Brooched pins. Pin it to a camel coat or a knit and you get the heirloom jewelry look without hunting an antique fair. Wear one on a lapel for winter coats, then move it to a cardigan when the weather turns. Pinterest Predicts 2026 showed brooch aesthetic searches up 110%, which is fashion shopping interest, not a sales forecast. The pin is costume jewelry; check clasp type and size on the listing and do not treat shell petals as solid gold. Shoppers in the USA, UK, Canada and Australia can confirm finish on the original AliExpress page. This pin uses a non-affiliate product link.""",
        "tag1": "Brooches",
        "tag2": "Vintage Jewelry",
        "image": "pins/pin-14-pearl-brooch.jpg",
        "image_alt": "Craftorar Pinterest pin: cream shell pearl flower brooches on a camel coat",
    },
    {
        "n": 15,
        "name": "Gold-Tone Multi-Wire Cuff Bracelet and Ring Set",
        "category": "Fashion accessories",
        "why": "Glamoratti is a Pinterest Predicts 2026 fashion trend; gold cuff searches grew +50% and 80s luxury +225%. A stacked gold wire cuff is the exact accessory named in that report.",
        "trend": (
            "Keyword: gold cuff (Glamoratti). Status: Emerging. Market: global English-language Pinterest.\n"
            f"Verified: Pinterest Predicts 2026 listed gold cuff +50% and 80s luxury +225% under Glamoratti. Source: {PRED}\n"
            "Why Pinterest users may buy: maximalist jewelry pins need a wide gold cuff that reads in a photo, not a thin chain."
        ),
        "url": "https://www.aliexpress.com/item/1005009711303094.html",
        "title": "Chunky Gold Wire Cuff Bracelet Set for Glamoratti and 80s Luxury Style",
        "seed": "Craftorar kept this cuff set for Glamoratti jewelry boards.",
        "desc": """A stacked gold-tone wire cuff is the accessory Pinterest named in its Glamoratti report. Wide open cuffs and matching rings photograph like 80s luxury jewelry without requiring a gold-price budget. Wear the wider cuff alone, or stack two thinner ones for a night-out pin. Pinterest Predicts 2026 listed gold cuff searches up 50% and 80s luxury up 225%, which is why this set is in the emerging shopping group. It is gold-tone steel jewelry; check sizes on the listing and do not treat it as solid gold. Shoppers in the USA, UK, Canada and Australia can open the original AliExpress page for the live set contents. This pin uses a non-affiliate product link.""",
        "tag1": "Gold Jewelry",
        "tag2": "Statement Bracelets",
        "image": "pins/pin-15-gold-cuff.jpg",
        "image_alt": "Craftorar Pinterest pin: gold multi-wire cuff bracelets and rings on marble",
    },
    {
        "n": 16,
        "name": "Polka Dot MagSafe Phone Case (Cream or Black)",
        "category": "Phone and tech accessories",
        "why": "Gimme Gummy and FunHaus both point to playful, candy-like and spotted accessories. A MagSafe polka-dot case is a shoppable phone product with strong Pinterest visual appeal.",
        "trend": (
            "Keyword: jelly candy aesthetic; vintage circus aesthetic (Gimme Gummy / FunHaus). Status: Emerging. Market: global English-language Pinterest.\n"
            f"Verified: Pinterest Predicts 2026 listed jelly candy aesthetic +100% and jelly blush +130% under Gimme Gummy, and vintage circus aesthetic +70% plus circus interior +130% under FunHaus. The report also called out bendy/playful phone cases in the Gimme Gummy write-up. Source: {PRED}\n"
            "Why Pinterest users may buy: candy and circus pins need a spotted MagSafe case that still charges wirelessly."
        ),
        "url": "https://www.aliexpress.com/item/1005010011460925.html",
        "title": "Polka Dot MagSafe Phone Case for Gummy Candy and Circus Aesthetic",
        "seed": "Craftorar kept this case for playful phone-accessory boards.",
        "desc": """A cream or black polka-dot MagSafe case is a small fashion-tech buy that matches Pinterest's gummy and circus mood. Printed dots, a visible charging ring and a simple Hello badge photograph cleanly without looking like a toy. Pair the cream case with quiet outfits or the black case when you want the dots to pop. Pinterest Predicts 2026 tied playful phone cases to Gimme Gummy and spotted, high-contrast patterns to FunHaus. Confirm your iPhone model on the listing; MagSafe fit varies by generation and wireless charging needs a compatible charger. Shoppers in the USA, UK, Canada and Australia should open the original AliExpress page for colour. This pin uses a non-affiliate product link.""",
        "tag1": "Phone Cases",
        "tag2": "MagSafe Accessories",
        "image": "pins/pin-16-polka-case.jpg",
        "image_alt": "Craftorar Pinterest pin: cream and black polka-dot MagSafe iPhone cases",
    },
    {
        "n": 17,
        "name": "Woven Rattan Planter Basket with Wooden Legs",
        "category": "Home decor / plants",
        "why": "Afrohemian Decor is a Pinterest Predicts 2026 home trend (afrobohemian home decor +220%, rattan accent chair +50%, handwoven baskets called out in the trend copy). A rattan planter is a shoppable basket, not a full chair.",
        "trend": (
            "Keyword: afrobohemian home decor; rattan accent chair (Afrohemian Decor). Status: Emerging. Market: global English-language Pinterest.\n"
            f"Verified: Pinterest Predicts 2026 listed afrobohemian home decor +220% and rattan accent chair +50%, and described the look as including handwoven baskets and natural fiber. Source: {PRED}\n"
            "Why Pinterest users may buy: plant and living-room pins need a rattan planter that lifts a pot off the floor."
        ),
        "url": "https://www.aliexpress.com/item/1005006039226559.html",
        "title": "Rattan Planter Basket with Wood Legs for Afrohemian Home Decor",
        "seed": "Craftorar kept this planter for Afrohemian plant boards.",
        "desc": """A woven rattan planter on short wood legs is a plant-stand version of Pinterest's Afrohemian home look. The basket hides a nursery pot, the liner protects the weave and the whole piece reads as natural fiber rather than plastic. Use it for a leafy indoor plant in a living room corner, then move it if you rearrange. Pinterest Predicts 2026 reported afrobohemian home decor searches up 220% and rattan seating interest up 50%. Measure pot diameter; this is a cover, not a waterproof outdoor urn, and the liner should be kept intact. Shoppers in the USA, UK, Canada and Australia can confirm size on the original AliExpress listing. This pin uses a non-affiliate product link.""",
        "tag1": "Plant Stands",
        "tag2": "Boho Home",
        "image": "pins/pin-17-rattan-planter.jpg",
        "image_alt": "Craftorar Pinterest pin: woven rattan planters with wooden legs",
    },
    {
        "n": 18,
        "name": "Ceramic Dumpling Plate with Sauce Compartment",
        "category": "Kitchen / tableware",
        "why": "Cabbage Crush is a Pinterest Predicts 2026 food trend with cabbage dumplings +110%. A divided dumpling plate is the serving product for that cooking interest.",
        "trend": (
            "Keyword: cabbage dumplings (Cabbage Crush). Status: Emerging. Market: global English-language Pinterest.\n"
            f"Verified: Pinterest Predicts 2026 listed cabbage dumplings +110% under Cabbage Crush, plus related cabbage searches such as golumpki soup +95%. Source: {PRED}\n"
            "Why Pinterest users may buy: dumpling and cabbage-dinner pins need a plate with a sauce well, not only a recipe graphic."
        ),
        "url": "https://www.aliexpress.com/item/1005003617576351.html",
        "title": "Ceramic Dumpling Plate with Sauce Well for Cabbage Dumpling Nights",
        "seed": "Craftorar kept this plate for dumpling and Cabbage Crush boards.",
        "desc": """A ceramic dumpling plate with a sauce well is the tableware behind cabbage-dumpling pins. Steam a batch, pour dipping sauce in the divided cup and the plate looks like the dinner photos people save. Use it for gyoza, potstickers or leftover dumplings so the dish earns weekday use, not only a dinner-party pin. Pinterest Predicts 2026 listed cabbage dumpling searches up 110% under Cabbage Crush, which is cooking interest you can attach a product to. It is a serving plate, not a steamer, and glaze colour can vary. Shoppers in the USA, UK, Canada and Australia should confirm size and glaze on the original AliExpress listing. This pin uses a non-affiliate product link.""",
        "tag1": "Dumpling Night",
        "tag2": "Tableware",
        "image": "pins/pin-18-dumpling-plate.jpg",
        "image_alt": "Craftorar Pinterest pin: ceramic dumpling plate with sauce compartment",
    },
    {
        "n": 19,
        "name": "Silicone Rose, Sphere and Cube Ice Mold Set",
        "category": "Kitchen gadgets",
        "why": "Cool Blue drink pins need specialty ice. A rose-and-sphere silicone mold is the kitchen gadget that makes those iced cocktails, with Predicts 2026 blue-drinks growth as the Pinterest evidence.",
        "trend": (
            "Keyword: blue drinks aesthetic (Cool Blue). Status: Emerging. Market: global English-language Pinterest.\n"
            f"Verified: Pinterest Predicts 2026 listed blue drinks aesthetic +55%, icy blue +50% and glacier aesthetic +35% under Cool Blue. Source: {PRED}\n"
            "Indirect: specialty shaped ice is the kitchen object that makes those drink photos; no separate Pinterest Trends API ranking for ice molds was located in this session.\n"
            "Why Pinterest users may buy: iced-drink pins need a rose or sphere cube that photographs in a glass."
        ),
        "url": "https://www.aliexpress.com/item/1005007479721270.html",
        "title": "Rose Ice Cube Mold for Iced Cocktails and Cool Blue Drink Photos",
        "seed": "Craftorar kept this ice mold for Cool Blue drink boards.",
        "desc": """A silicone rose ice mold is how you get the sculpted cubes in Cool Blue drink pins. Freeze clear water, pop out a rose or sphere and drop it in a stemless glass. Make a tray the night before a gathering so the cubes are ready, then keep spare roses in a freezer bag. Pinterest Predicts 2026 showed blue drinks and icy blue searches up, which is why specialty ice belongs in an emerging kitchen set. Use food-grade silicone as directed; cloudy ice usually means tap minerals, not a broken mold. Shoppers in the USA, UK, Canada and Australia should confirm cavity shape on the original AliExpress listing. This pin uses a non-affiliate product link.""",
        "tag1": "Ice Molds",
        "tag2": "Home Bar",
        "image": "pins/pin-19-rose-ice.jpg",
        "image_alt": "Craftorar Pinterest pin: rose ice cubes in a glass beside a silicone mold",
    },
    {
        "n": 20,
        "name": "Black and White Bold Stripe Tablecloth",
        "category": "Home decor / dining",
        "why": "FunHaus is a Pinterest Predicts 2026 home trend built on circus interiors and stripes. A black-and-white striped tablecloth is the dining-table product for that look.",
        "trend": (
            "Keyword: circus interior; striped ceiling (FunHaus). Status: Emerging. Market: global English-language Pinterest.\n"
            f"Verified: Pinterest Predicts 2026 listed circus interior +130%, vintage circus aesthetic +70% and striped ceiling +40% under FunHaus, describing bold stripes as part of the home look. Source: {PRED}\n"
            "Why Pinterest users may buy: circus-home pins need a striped tablecloth they can order in a rectangle size, not a painted ceiling."
        ),
        "url": "https://www.aliexpress.com/item/1005006808625479.html",
        "title": "Black and White Striped Tablecloth for FunHaus Circus Dining Decor",
        "seed": "Craftorar kept this tablecloth for FunHaus dining boards.",
        "desc": """A bold black-and-white striped tablecloth is the dining-table version of Pinterest's FunHaus circus interior. Pair it with plain white plates so the stripe does the talking, which is exactly how the 2026 report described balancing punchy pattern with a simple palette. Use it for a weekend brunch table, then fold it away if you want a quieter weekday cloth. Circus interior searches were listed up 130% year over year. Check rectangle size and whether the cloth is wipeable on the listing; this is a table covering, not custom upholstery. Shoppers in the USA, UK, Canada and Australia can open the original AliExpress page for dimensions. This pin uses a non-affiliate product link.""",
        "tag1": "Table Settings",
        "tag2": "Dining Decor",
        "image": "pins/pin-20-striped-tablecloth.jpg",
        "image_alt": "Craftorar Pinterest pin: bold black-and-white striped tablecloth on a dining table",
    },
]


def main() -> None:
    lines = [
        "# Craftorar — 20 Pinterest Affiliate Pin Packages",
        "",
        "Research date: 3 December 2026. Target markets: USA, United Kingdom, Canada and Australia.",
        "",
        "Selection rule: every product is tied to a named Pinterest shopping or search trend. **14 pins (70%)** map to verified December 2026 Pinterest Trends API rising keywords (Made to Spark, updated 2 Dec 2026, US) or official Pinterest Predicts 2026 search-growth figures. **6 pins (30%)** map to emerging Pinterest Predicts 2026 shopping aesthetics with named year-over-year search percentages. No rankings, volumes or sales figures were invented.",
        "",
        "Affiliate status: Craftorar AliExpress affiliate links could not be generated in this session (no affiliate account, publisher tools or tracking IDs were available). Every product URL below is the **original AliExpress product page** and is labelled as a **NON-AFFILIATE LINK**. No tracking IDs were invented.",
        "",
        "Image specs: each pin is a separate 1000 × 1500 JPEG (portrait 2:3), saved in `pins/`. Not a collage or contact sheet.",
        "",
        "---",
        "",
    ]
    for pin in PINS:
        desc = exact800(pin["desc"], pin["seed"])
        assert len(desc) == 800, (pin["n"], len(desc))
        lines += [
            f"## PIN #{pin['n']}",
            "",
            f"**PRODUCT NAME:** {pin['name']}",
            "",
            f"**PRODUCT CATEGORY:** {pin['category']}",
            "",
            f"**WHY THIS PRODUCT:** {pin['why']}",
            "",
            f"**PINTEREST TREND EVIDENCE:** {pin['trend']}",
            "",
            f"**ALIEXPRESS PRODUCT LINK:** {pin['url']}",
            "",
            f"**AFFILIATE LINK:** Not available — NON-AFFILIATE LINK (original product page): {pin['url']}",
            "",
            f"**PINTEREST SEO TITLE:** {pin['title']}",
            "",
            f"**PINTEREST DESCRIPTION:** {desc}",
            "",
            "**DESCRIPTION CHARACTER COUNT:** (800/800)",
            "",
            f"**TOPIC TAG 1:** {pin['tag1']}",
            "",
            f"**TOPIC TAG 2:** {pin['tag2']}",
            "",
            "**FINAL PIN IMAGE:**",
            "",
            f"![{pin['image_alt']}]({pin['image']})",
            "",
            "---",
            "",
        ]

    lines += [
        "## Description length verification",
        "",
        "| Pin | Characters | Status |",
        "| --- | --- | --- |",
    ]
    for pin in PINS:
        desc = exact800(pin["desc"], pin["seed"])
        lines.append(f"| {pin['n']} | {len(desc)} | 800/800 |")
    lines += [
        "",
        "## Research notes",
        "",
        "- Pinterest Trends API figures for December 2026 were read from Made to Spark (updated 2 December 2026, US). Multipliers are versus November on that dashboard, not Craftorar analytics.",
        "- Pinterest Predicts 2026 percentages are official Pinterest English-language global search changes (September 2024–August 2025 versus the prior year), as published in the Predicts 2026 report.",
        "- Ideal Home (2 December 2026) independently reported a UK Google spike for Christmas window drawing and said the look was trending on Pinterest the previous week.",
        "- Made to Spark marked some Christmas craft keywords (including chalk pen window art christmas) as late for *new pins to rank*. Those products are still included because shopping search interest is live; ranking difficulty is disclosed in the pin evidence.",
        "- Live AliExpress HTML product pages were captcha-gated from this environment. Product identities were taken from indexed AliExpress item titles, third-party listing mirrors and seller CDN product photos that match those item IDs.",
        "- Pin images were generated as individual 2:3 portrait files. Where a seller photo was available, it was used as a visual reference so the pin matches the linked product.",
        "- No affiliate tracking IDs were fabricated.",
        "",
    ]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT}")
    for pin in PINS:
        d = exact800(pin["desc"], pin["seed"])
        print(f"PIN {pin['n']:02d}: {len(d)} chars | {pin['title'][:70]}")


if __name__ == "__main__":
    main()
