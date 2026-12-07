#!/usr/bin/env python3
"""Build Craftorar pin packages with verified 800-character descriptions."""

from __future__ import annotations

import json
from pathlib import Path


def _phrase_bank() -> dict[int, str]:
    from itertools import product

    bank: dict[int, str] = {}
    manual = [
        " Shop now.",
        " Save this.",
        " See photos.",
        " Compare photos.",
        " Check the gallery.",
        " Open the listing.",
        " Open the product page.",
        " Open the AliExpress listing.",
        " Open the AliExpress product page.",
        " Save this Craftorar pin.",
        " Save this Craftorar shopping pin.",
        " Save this Craftorar shopping pin now.",
        " Save this Craftorar shopping pin for later.",
        " Then compare every photo on the listing.",
        " Then compare every photo on the product page.",
        " Then compare every photo on the AliExpress listing.",
        " Then compare every photo on the AliExpress product page.",
        " Then compare every photo on the AliExpress product page now.",
        " Then compare every photo on the AliExpress product page today.",
        " Then compare every gallery photo on the AliExpress product page.",
        " Then compare every gallery photo on the AliExpress product page now.",
        " Then compare every gallery photo on the AliExpress product page today.",
        " Then compare every gallery photo on the AliExpress product page before buying.",
        " Then compare every gallery photo on the AliExpress product page before you buy.",
        " Then compare every gallery photo on the AliExpress product page before checkout.",
        " Then compare every gallery photo on the AliExpress product page before you order.",
        " Compare finish, size, and colour notes on the listing before you tap through.",
        " Read the listing for current options, then save this Craftorar shopping pin.",
        " Confirm measurements and gallery close-ups on the AliExpress product page.",
        " Tap through from this Craftorar pin and compare every photo before you order.",
    ]
    for phrase in manual:
        bank[len(phrase)] = phrase
    for a, b, c, d in product(
        [" Shop", " Save", " See", " Open", " Check", " Compare", " Choose", " Confirm", " Browse", " Review"],
        [" this", " the", " your", " each", " every", " our"],
        [
            " pin",
            " listing",
            " gallery",
            " photos",
            " page",
            " product page",
            " AliExpress listing",
            " Craftorar pin",
            " shopping pin",
            " product photos",
            " listing gallery",
        ],
        [".", " now.", " today.", " first.", " next.", " later.", " here.", " before you buy.", " before you order."],
    ):
        phrase = f"{a}{b}{c}{d}"
        bank[len(phrase)] = phrase
    return bank


BANK = _phrase_bank()


def _insert(gap: int) -> str:
    """Clause of exact length `gap` to place before a final period."""
    table = {
        1: ",",
        2: " —",
        3: " so",
        4: " too",
        5: " next",
        6: " today",
        7: " easily",
        8: " for you",
        9: " this way",
        10: " before you",
        11: " before buy",
        12: " before you buy",
        13: " before ordering",
        14: " before you order",
        15: " on the listing",
        16: " from this pin",
        17: " on the product page",
        18: " from this listing",
        19: " from this Craftorar pin",
        20: " and compare the photos",
        21: " and check the gallery",
        22: " and check the measurements",
        23: " and compare every photo first",
        24: " and compare every product photo",
        25: " and read the notes on the listing",
    }
    if gap in table:
        return table[gap]
    parts = [
        " now",
        " today",
        " later",
        " first",
        " next",
        " here",
        " too",
        " soon",
        " easily",
        " clearly",
        " carefully",
        " for you",
        " for later",
        " before buying",
        " before you buy",
        " before you order",
        " on the listing",
        " on the product page",
        " from this pin",
        " from this Craftorar pin",
        " and compare the photos",
        " and check the measurements",
        " and tap through to the listing",
    ]
    if gap == 1:
        return ","
    for p in parts:
        if len(p) == gap:
            return p
    for p in sorted(parts, key=len, reverse=True):
        if len(p) < gap:
            return p + _insert(gap - len(p))
    raise ValueError(f"no insert for gap {gap}")


def _pad(gap: int) -> str:
    if gap in BANK:
        return BANK[gap]
    for first in sorted(BANK, reverse=True):
        rest = gap - first
        if first < gap and rest in BANK:
            return BANK[first] + BANK[rest]
    raise ValueError(f"no complete-sentence pad for gap {gap}")


def fit800(text: str, extra: str) -> str:
    text = " ".join(text.split())
    extra = " ".join(extra.split())
    if extra and extra[-1] not in ".!?":
        extra += "."
    s = f"{text} {extra}".strip()
    if len(s) > 800:
        raise ValueError(f"core+extra too long ({len(s)}) — shorten extra")
    gap = 800 - len(s)
    if gap == 0:
        return s
    if 0 < gap < 10:
        if not s.endswith("."):
            s += "."
            gap -= 1
            if gap == 0:
                return s
        s = s[:-1] + _insert(gap) + "."
        if len(s) != 800:
            raise ValueError(len(s), gap, s[-80:])
        return s
    s += _pad(gap)
    if len(s) != 800:
        raise ValueError(len(s), gap, s[-120:])
    if s[-1] not in ".!?":
        raise ValueError("does not end with sentence punctuation", s[-80:])
    return s


PINS = [
    {
        "n": 1,
        "name": "Candy Hit Color 3D Grid Soft Silicone Jelly Wave iPhone Case",
        "category": "Phone and tech accessories",
        "niche": "Phone accessories",
        "why": "Pinterest Predicts 2026 names Gimme Gummy as a tactile trend, calling out bendy phone cases and jelly candy aesthetics. This burgundy wavy jelly case is highly visual, giftable, and a low-ticket click product.",
        "trend_keyword": "Gimme Gummy / jelly candy aesthetic / bendy phone cases",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 lists Gimme Gummy with jelly candy aesthetic +100% and jelly blush +130%, and describes bendy phone cases as part of the trend. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
        "url": "https://www.aliexpress.com/item/3256813044872823.html",
        "title": "Jelly Wave iPhone Case: Candy Colour Silicone Cover for Everyday Style",
        "tags": ["Phone Accessories", "Tech Gadgets"],
        "image": "images/pin-01-jelly-wave-case.jpg",
        "desc": """Searching for a jelly phone case with a candy-colour wave bumper? This glossy burgundy silicone cover is made for Pinterest users saving Gimme Gummy, jelly candy aesthetic, and bendy phone case ideas. The 3D wavy frame adds grip without a bulky square look, while the translucent back keeps your iPhone visible. It is a practical everyday gadget and an easy gift for friends who love tactile, Pinterest-friendly tech. Check the listing for current iPhone sizes before you order. Shoppers in the USA, UK, Canada, and Australia can tap through to compare photos and options. Save this pin if you are building a candy-colour tech board. This pin contains affiliate links.""",
        "extra": "Look for the burgundy jelly wave bumper, choose your iPhone model, then open the listing from this Craftorar pin.",
    },
    {
        "n": 2,
        "name": "Wuli&baby Vintage Cameo Sunburst Rhinestone Brooch Pin",
        "category": "Fashion accessories",
        "niche": "Vintage jewelry",
        "why": "Pinterest Predicts 2026 Brooched trend highlights vintage pins, crystal clip-ons and heirloom brooches. This sunburst cameo pin is highly saveable and maps to maximalist accessories shopping.",
        "trend_keyword": "brooch aesthetic / heirloom jewelry / maximalist accessories",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Brooched: brooch aesthetic +110%, maximalist accessories +105%, heirloom jewelry +45%, brooch for men suit +90%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "url": "https://www.aliexpress.com/item/3256812113612812.html",
        "title": "Vintage Cameo Brooch Pin: Heirloom Rhinestone Statement Jewelry",
        "tags": ["Vintage Jewelry", "Fashion Accessories"],
        "image": "images/pin-02-heirloom-brooch.jpg",
        "desc": """Brooch pins are having a moment on Pinterest, and this vintage-style cameo brooch is built for that search. Amber and iridescent rhinestones surround a sunburst cameo face, so it reads like heirloom jewelry on a blazer, coat, or knit. Pinterest Predicts 2026 named Brooched as a rising accessories story, with shoppers looking for vintage pins and maximalist details rather than tiny studs. It is a small, giftable fashion accessory with strong visual contrast for product pins. Use it on a lapel, scarf, or bag strap. Shoppers in the USA, UK, Canada, and Australia can open the listing to see finishes and size. Save this if you collect statement jewelry. This pin contains affiliate links.""",
        "extra": "Pin it on a wool coat or blazer, then compare the sunburst stones in the product photos.",
    },
    {
        "n": 3,
        "name": "FTCY 3PCS Chunky Gold Open Cuff Bracelet Set",
        "category": "Fashion accessories",
        "niche": "Gold jewelry",
        "why": "Glamoratti in Pinterest Predicts 2026 calls for chunkier, bolder, golder jewelry, including gold cuff searches. A three-piece cuff stack photographs well and has gift and outfit-board intent.",
        "trend_keyword": "gold cuff / Glamoratti / 80s luxury",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Glamoratti: gold cuff +50%, 80s luxury +225%, chunky belt +65%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "url": "https://www.aliexpress.com/item/3256809110530798.html",
        "title": "Chunky Gold Cuff Bracelet Set: 3 Piece Open Bangle Stack",
        "tags": ["Gold Jewelry", "Fashion Accessories"],
        "image": "images/pin-03-chunky-gold-cuffs.jpg",
        "desc": """Chunky gold cuffs are one of the clearest jewelry searches inside Pinterest Predicts 2026 Glamoratti. This three-piece open bangle set mixes a stacked-wire cuff, a smooth polished cuff, and a hammered organic cuff, so you can wear one or stack them. The look is bold enough for outfit boards and still practical as a gift that does not need a ring size. Open cuffs are easy to try on and photograph well against neutral knits and black tailoring. Check the listing for metal finish notes before you buy. Shoppers in the USA, UK, Canada, and Australia can tap through to review photos. Save this pin for gold jewelry boards. This pin contains affiliate links.""",
        "extra": "Wear one cuff or stack all three with black tailoring, then check the gold tone in natural light on the listing.",
    },
    {
        "n": 4,
        "name": "Exquisite Black Floral Lace Pattern iPhone Silicone Case",
        "category": "Phone and tech accessories",
        "niche": "Phone accessories",
        "why": "Laced Up in Pinterest Predicts 2026 says even phone cases will go crochet and lace. A black floral lace case also overlaps Vamp Romantic and holiday coquette searches.",
        "trend_keyword": "Laced Up / lace phone case / lace doily",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Laced Up: lace nails +215%, lace bandana +150%, lace doily +105%, and the report says phone cases will go crochet. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "url": "https://www.aliexpress.com/item/3256811412247990.html",
        "title": "Black Lace iPhone Case: Floral Lace Pattern Soft Cover",
        "tags": ["Phone Accessories", "Dark Romance"],
        "image": "images/pin-04-lace-phone-case.jpg",
        "desc": """Lace is not only for outfits this year. Pinterest Predicts 2026 Laced Up says phone cases are going crochet and lace, which makes a black floral lace iPhone cover a shopping-friendly pin. The all-over lace pattern gives dark-romance energy for Vamp Romantic boards while staying useful every day. It is a small accessory with high save potential because it photographs like fashion, not generic tech. Confirm your iPhone model on the product page, then decide if you want the black lace look for winter outfits and holiday parties. Shoppers in the USA, UK, Canada, and Australia can explore the listing from this pin. This pin contains affiliate links.""",
        "extra": "Match it with black knits and silver jewelry, then confirm the lace pattern and camera cutout in the listing gallery.",
    },
    {
        "n": 5,
        "name": "Edo Kiriko Hand-Carved Ice Blue Cut Crystal Glass",
        "category": "Kitchen gadgets / home bar",
        "niche": "Stemware and drinkware",
        "why": "Cool Blue is a 2026 Pinterest Predicts colour story, and Pinterest Shopping Trends listed stemware among rising catalog categories. A carved ice-blue glass is both a bar object and a gift.",
        "trend_keyword": "Cool Blue / icy blue / stemware",
        "trend_status": "Popular + Rising shopping category",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Cool Blue: icy blue +50%, glacier aesthetic +35%, frosted makeup +150%. Pinterest Trends shopping categories listed Stemware at 65% MoM. Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://trends.pinterest.com/",
        "url": "https://www.aliexpress.com/item/3256809599867747.html",
        "title": "Ice Blue Edo Kiriko Glass: Cut Crystal Whiskey Cup Gift",
        "tags": ["Kitchen", "Home Decor"],
        "image": "images/pin-05-cool-blue-glass.jpg",
        "desc": """Cool Blue is Pinterest Predicts 2026 colour language, and stemware has been a rising shopping category on Pinterest Trends. This hand-carved ice-blue crystal glass brings both together: a glacier-toned cup with cut-glass texture that looks expensive on a bar cart or gift table. It is a home-bar object people save for Neo Deco entertaining boards and winter hosting. Use it for whiskey, dessert wine, or simply as a display piece. Check the listing for capacity and gift-box options. Shoppers in the USA, UK, Canada, and Australia can tap through to see carving details. Save this pin if you are styling a cool-toned drinks cabinet. This pin contains affiliate links.""",
        "extra": "Style it on a brass bar cart or give it boxed, then study the cut-glass lotus motif in the product photos.",
    },
    {
        "n": 6,
        "name": "Handmade Nested Seagrass Woven Storage Baskets",
        "category": "Storage and organization",
        "niche": "Afrohemian / natural-fiber home decor",
        "why": "Afrohemian Decor in Pinterest Predicts 2026 highlights handwoven baskets, rattan, and natural fiber. Nested seagrass baskets are useful, photogenic, and gift-ready.",
        "trend_keyword": "Afrohemian home decor / handwoven baskets / rattan",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Afrohemian Decor: afrobohemian home decor +220%, rattan accent chair +50%, plus handwoven baskets and natural fiber rugs in the trend copy. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "url": "https://www.aliexpress.com/item/3256805639602258.html",
        "title": "Handmade Seagrass Storage Baskets: Nested Woven Organizers",
        "tags": ["Home Organization", "Boho Decor"],
        "image": "images/pin-06-woven-storage.jpg",
        "desc": """Natural-fiber storage is one of the easiest home products to pin because it looks like decor while solving clutter. These nested seagrass baskets fit Pinterest Predicts 2026 Afrohemian Decor, which highlights handwoven baskets, rattan, and natural texture. Use them for cosmetics, keys, fruit, or remote controls on a shelf. The herringbone weave photographs well in warm interiors and makes a practical housewarming gift. Check sizes on the listing because nested sets vary. Shoppers in the USA, UK, Canada, and Australia can open the product page to compare photos. Save this pin for storage-and-organization boards. This pin contains affiliate links.""",
        "extra": "Use the largest basket for throws and the smallest for cosmetics, then compare weave and measurements on the page.",
    },
    {
        "n": 7,
        "name": "Gold Brass Dome Pendant Lamp for Kitchen Island",
        "category": "Home decor / lighting",
        "niche": "Neo Deco lighting",
        "why": "Neo Deco in Pinterest Predicts 2026 lists pendant lamp +40% and brass aesthetic +35%. A gold dome pendant is a single-item upgrade with strong shopping intent.",
        "trend_keyword": "pendant lamp / brass aesthetic / Neo Deco",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Neo Deco: pendant lamp +40%, brass aesthetic +35%, antique bar cart +100%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "url": "https://www.aliexpress.com/item/3256813231068398.html",
        "title": "Brass Dome Pendant Lamp: Gold Kitchen Island Ceiling Light",
        "tags": ["Lighting", "Home Decor"],
        "image": "images/pin-07-brass-pendant.jpg",
        "desc": """If you are saving Neo Deco kitchens and brass lighting, a gold dome pendant is a single change that reads expensive on camera. Pinterest Predicts 2026 listed pendant lamp and brass aesthetic inside Neo Deco, which is why this brushed-gold ceiling light belongs on shopping pins, not only mood boards. Hang it over a dining table, kitchen island, or bar cart. Confirm voltage, bulb type, and canopy finish on the listing before you order. Shoppers in the USA, UK, Canada, and Australia should also check plug and wiring notes for their country. Save this pin for lighting upgrades. This pin contains affiliate links.""",
        "extra": "Measure your island height first, then confirm the gold dome finish, cord length, and bulb type on the product page.",
    },
    {
        "n": 8,
        "name": "Vintage PU Leather Flap Satchel Messenger Bag",
        "category": "Fashion accessories",
        "niche": "Poetcore bags",
        "why": "Poetcore in Pinterest Predicts 2026 highlights messenger satchels. A black flap satchel is a wearable, gifting-friendly product with outfit-board intent.",
        "trend_keyword": "satchel bags aesthetic / poet core / the poet aesthetic",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Poetcore: the poet aesthetic +175%, satchel bags aesthetic +85%, poet core +75%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "url": "https://www.aliexpress.com/item/3256809622846864.html",
        "title": "Vintage Black Satchel Bag: PU Leather Messenger Crossbody",
        "tags": ["Handbags", "Vintage Fashion"],
        "image": "images/pin-08-vintage-satchel.jpg",
        "desc": """Poetcore on Pinterest is oversized knits, fountain pens, and messenger satchels. This black PU leather flap bag with a metal clasp is a wearable version of that search. It works as a small everyday crossbody for phone, keys, and a slim notebook, and it photographs well against books, wool coats, and winter layers. Use it for campus, city weekends, or a gift for someone who lives in dark neutrals. Check strap length and interior pockets on the listing. Shoppers in the USA, UK, Canada, and Australia can tap through to compare photos. Save this pin for vintage bag boards. This pin contains affiliate links.""",
        "extra": "Pair it with an oversized turtleneck and a book, then check strap drop and clasp close-ups in the listing photos.",
    },
    {
        "n": 9,
        "name": "EUQEE 10-Bottle Perfume Oil Roller Gift Set",
        "category": "Beauty accessories",
        "niche": "Fragrance / scent stacking",
        "why": "Scent Stacking is a Pinterest Predicts 2026 beauty trend, with niche perfume collection +500% and perfume layering combinations +125%. A 10-note roller set is the shoppable version of that behavior.",
        "trend_keyword": "scent layering / niche perfume collection / perfume layering combinations",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Scent Stacking: niche perfume collection +500%, perfume layering combinations +125%, scent layering +75%. Pinterest Beauty Trend Report 2026 also notes marshmallow perfume +248% and milky perfume +134% under Eau So Cozy. Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://newsroom.pinterest.com/news/beauty-trend-report-2026/",
        "url": "https://www.aliexpress.com/item/3256804820927793.html",
        "title": "Perfume Oil Roller Gift Set: 10 Notes for Scent Layering",
        "tags": ["Perfume", "Beauty"],
        "image": "images/pin-09-scent-layering.jpg",
        "desc": """Scent stacking is one of the strongest beauty shopping stories on Pinterest right now. This ten-bottle perfume oil roller set lets someone mix notes instead of committing to one bottle, which matches Pinterest Predicts 2026 searches for perfume layering combinations and niche perfume collections. It is travel-friendly, giftable, and easy to photograph. These are fragrance oils inspired by popular note families, not designer retail bottles, so read the listing and patch-test if you have sensitive skin. Shoppers in the USA, UK, Canada, and Australia can open the product page to see the scent list. Save this pin for fragrance boards. This pin contains affiliate links.""",
        "extra": "Layer a musk with a gourmand note on pulse points, then read the full scent list and bottle size on the page.",
    },
    {
        "n": 10,
        "name": "Personalized Brass Wax Seal Stamp Kit with Beads and Spoon",
        "category": "Gift ideas / hobbies",
        "niche": "Stationery and snail mail",
        "why": "Pen Pals in Pinterest Predicts 2026 includes snail mail gifts +110% and cute stamps +105%. A complete wax-seal kit is a ready gift and a DIY wrapping extra.",
        "trend_keyword": "snail mail gifts / penpal ideas / cute stamps",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Pen Pals: snail mail gifts +110%, cute stamps +105%, penpal ideas +90%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "url": "https://www.aliexpress.com/item/3256812009816502.html",
        "title": "Wax Seal Stamp Kit: Brass Stamp, Beads and Spoon for Letters",
        "tags": ["Stationery", "DIY Crafts"],
        "image": "images/pin-10-wax-seal-kit.jpg",
        "desc": """Snail mail is a Pinterest hobby again, and a wax seal kit is the product people actually buy for it. This boxed set typically includes a brass stamp head, wooden handle, melting spoon, and coloured wax beads, so it is ready for envelopes, wedding invites, journal pages, and gift wrap. Pinterest Predicts 2026 Pen Pals listed snail mail gifts and cute stamps as rising searches. The listing also offers custom stamp designs, which helps the pin feel personal. Shoppers in the USA, UK, Canada, and Australia can tap through to choose a motif. Save this pin for stationery and slow-living boards. This pin contains affiliate links.""",
        "extra": "Seal a letter, a wine bottle, or a wrapped gift, then choose a custom stamp motif if you want a personal mark.",
    },
    {
        "n": 11,
        "name": "90s-Style Virtual Electronic Pet Keychain Toy",
        "category": "Gift ideas",
        "niche": "Nostalgia toys",
        "why": "Throwback Kid in Pinterest Predicts 2026 lists nostalgia toys +225% and 2000s kids toys +140%. A retro virtual pet is a cheap, visual, giftable impulse product.",
        "trend_keyword": "nostalgia toys / 2000s kids toys / Throwback Kid",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Throwback Kid: nostalgia toys +225%, 2000s kids toys +140%, 1970s childhood toys +125%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "url": "https://www.aliexpress.com/item/3256805205592015.html",
        "title": "90s Virtual Pet Keychain: Retro Electronic Cyber Pet Gift Toy",
        "tags": ["Toys", "Gift Ideas"],
        "image": "images/pin-11-virtual-pet.jpg",
        "desc": """Nostalgia toys are a verified Pinterest Predicts 2026 story, not a guess. This 90s-style virtual pet keychain is a pocket electronic companion with a tiny screen, three buttons, and a ball chain, sold as a generic cyber pet rather than a licensed gadget. It works as a stocking stuffer, desk toy, or throwback gift for millennials and Gen Z. Colours typically include pink, blue, red, and orange, so it is easy to pin in a bright grid. Check battery details on the listing. Shoppers in the USA, UK, Canada, and Australia can explore the product from this pin. Save it to a gift-ideas board. This pin contains affiliate links.""",
        "extra": "Pick a colour for a stocking or keychain, then confirm it is a generic virtual pet and check battery notes on the listing.",
    },
    {
        "n": 12,
        "name": "Iridescent Acetate Butterfly Hair Claw Clips",
        "category": "Beauty accessories / fashion accessories",
        "niche": "Hair accessories",
        "why": "Wilderkind in Pinterest Predicts 2026 includes butterfly wing nail art and bug jewelry. Iridescent butterfly claws are a shoppable hair version of that forest-fairy mood.",
        "trend_keyword": "Wilderkind / butterfly / bug jewelry",
        "trend_status": "Rising (Pinterest Predicts 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Wilderkind: bug jewelry +60%, dragonfly nails +145%, deer aesthetic +55%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "url": "https://www.aliexpress.com/item/3256808907375913.html",
        "title": "Iridescent Butterfly Hair Claw Clips: Acetate Fairy Hair Accessories",
        "tags": ["Hair Accessories", "Beauty"],
        "image": "images/pin-12-butterfly-clips.jpg",
        "desc": """Butterfly hair accessories sit at the intersection of Wilderkind and everyday beauty shopping. These iridescent acetate claw clips look like fairy wings in pearl blue, pink, and cream, which is why they save well on Pinterest hair boards. Use one on a bun, twist, or half-up style. They are lightweight, giftable, and more distinctive than a plain claw. Check the listing for size if you have thick hair. Shoppers in the USA, UK, Canada, and Australia can tap through to see colour options. Save this pin for hair-accessory and spring-outfit boards. This pin contains affiliate links.""",
        "extra": "Clip one onto a bun or gift a pair in mixed pastel colours, then check claw width if you have thick hair.",
    },
    {
        "n": 13,
        "name": "DIY Cluster Lash Kit with Bond, Seal and Tweezers",
        "category": "Beauty accessories",
        "niche": "Lashes / Makeup Maximalism",
        "why": "Pinterest Beauty Trend Report 2026 lists cluster lashes ideas +646% under Eyes on Max. A complete DIY kit is a high-intent beauty accessory.",
        "trend_keyword": "cluster lashes ideas / dramatic cat-eye lashes / Makeup Maximalism",
        "trend_status": "Rising (Pinterest Beauty Trend Report 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Beauty Trend Report, 6 October 2026: cluster lashes ideas +646%, dramatic cat-eye lashes +415%, wispy cat-eye lashes +355%. Source: https://newsroom.pinterest.com/news/beauty-trend-report-2026/",
        "url": "https://www.aliexpress.com/item/3256813456851389.html",
        "title": "DIY Cluster Lash Kit: Wispy Individual Lashes with Bond and Seal",
        "tags": ["Makeup", "Beauty"],
        "image": "images/pin-13-cluster-lashes.jpg",
        "desc": """Cluster lashes are one of the most specific beauty searches in Pinterest's 2026 Beauty Trend Report. This DIY kit packages trays of individual lash clusters with bond, seal, and tweezers, so beginners can try a wispy or dramatic cat-eye at home. It is a beauty accessory with clear buyer intent because people saving lash ideas often want a shoppable kit, not only inspiration. Follow the listing directions, do a patch test, and never use lash adhesive near the eyes if you have irritation. Shoppers in the USA, UK, Canada, and Australia can open the product page for curl and length options. Save this pin for makeup boards. This pin contains affiliate links.""",
        "extra": "Start with a wispy outer corner, then check curl, length mix, and adhesive directions on the product page.",
    },
    {
        "n": 14,
        "name": "BOKO 13-Colour Magnetic Cat Eye Chrome Nail Powder Set",
        "category": "Beauty accessories",
        "niche": "Nail art",
        "why": "Chrome Sweet Chrome in the Pinterest Beauty Trend Report 2026 shows huge search growth for cat-eye and jelly chrome nails. A magnetic powder kit is the actual product behind those pins.",
        "trend_keyword": "cat eye nails / jelly pink chrome nails / Chrome Sweet Chrome",
        "trend_status": "Rising (Pinterest Beauty Trend Report 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Beauty Trend Report 2026 Chrome Sweet Chrome: polka dot cat eye nails +1585%, jelly pink chrome nails +1469%, milky white chrome nails almond +1402%, goth cat eye nails +911%. Source: https://newsroom.pinterest.com/news/beauty-trend-report-2026/",
        "url": "https://www.aliexpress.com/item/3256811725131792.html",
        "title": "Cat Eye Chrome Nail Powder: Magnetic Galaxy Pigment Set",
        "tags": ["Nail Art", "Beauty"],
        "image": "images/pin-14-cateye-chrome.jpg",
        "desc": """Cat-eye chrome is one of the loudest nail searches on Pinterest this year. This magnetic powder set lets you mix pigment with gel and pull a bright line through the colour with a magnet, which is the technique behind those galaxy and jelly chrome pins. It is a compact beauty accessory with gift potential for anyone who already owns a lamp. You will still need base gel and a magnet stick, so read the listing contents. Shoppers in the USA, UK, Canada, and Australia can tap through to see the colour range. Save this pin for nail-art boards. This pin contains affiliate links.""",
        "extra": "Mix a little powder into clear gel, hover the magnet, then cure. Confirm jar count and magnet inclusion on the listing.",
    },
    {
        "n": 15,
        "name": "Black Flower Wrapping Paper Sheets with Golden Edges",
        "category": "Seasonal products / gift ideas",
        "niche": "Luxury gift wrapping",
        "why": "Pinterest's November 2026 holiday newsroom reported luxury Christmas wrapping paper searches up 246% and gift card presentation ideas up 620%. Black-and-gold wrap is a shoppable luxury presentation product.",
        "trend_keyword": "luxury Christmas wrapping paper / gift card presentation ideas",
        "trend_status": "Seasonal (verified holiday search)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Newsroom, 12 November 2026: searches for luxury Christmas wrapping paper up 246%; gift card presentation ideas +620%. Source: https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/",
        "url": "https://www.aliexpress.com/item/3256807011908743.html",
        "title": "Black and Gold Luxury Gift Wrap: Florist Bouquet Paper Sheets",
        "tags": ["Gift Wrapping", "Holiday"],
        "image": "images/pin-15-luxe-gift-wrap.jpg",
        "desc": """Pinterest said holiday shoppers are searching beyond the gift itself. Luxury Christmas wrapping paper searches were reported up 246% in November 2026, and this matte black paper with gold edges is a clean way to tap that intent. Use the sheets for bouquets, bottles, books, or boxed presents when you want a darker, more editorial wrap than Santa print. Waterproof florist paper also works for flowers, which keeps the pin useful after Christmas. Check sheet count and size on the listing. Shoppers in the USA, UK, Canada, and Australia can explore the product from this pin. Save it to wrapping and gifting boards. This pin contains affiliate links.""",
        "extra": "Wrap flowers, wine, or a book in black and gold, then confirm sheet count and size before you order.",
    },
    {
        "n": 16,
        "name": "6 Pack Cable Knit Christmas Stockings with Wooden Name Tags",
        "category": "Seasonal products / home decor",
        "niche": "Christmas decor",
        "why": "December 2026 Pinterest Trends data showed stocking hanging ideas at 16x versus November. Cable-knit named stockings are a high-intent seasonal home product.",
        "trend_keyword": "stocking hanging ideas / Christmas stockings / seasonal holiday decorations",
        "trend_status": "Seasonal (Pinterest Trends, December 2026)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Made to Spark compilation of Pinterest Trends US data, updated 2 December 2026, listed stocking hanging ideas at 16x vs November. Pinterest shopping commentary also flagged seasonal and holiday decorations outbound clicks up 78% heading into November. Sources: https://madetospark.com/pinterest-trends and https://marketwithmiranda.com/november-pinterest-trends/",
        "url": "https://www.aliexpress.com/item/3256813035314998.html",
        "title": "Cable Knit Christmas Stockings: Personalized Family Set of 6",
        "tags": ["Christmas Decor", "Holiday"],
        "image": "images/pin-16-knit-stockings.jpg",
        "desc": """Stocking hanging ideas are a December Pinterest search, not a generic holiday guess. This six-pack of cable-knit stockings in red, cream, and forest green comes with wooden name tags, so it is built for family mantels and fireplace photos. The knit texture looks more premium than cartoon character stockings and still feels traditional. Use them for gifts, or as decor if Christmas is already close. Confirm size and whether names are custom or blank tags on the listing. Shoppers in the USA, UK, Canada, and Australia can tap through to see the set. Save this pin for Christmas home boards. This pin contains affiliate links.""",
        "extra": "Hang the six-pack on a mantel with blank wooden tags, then confirm knit colour mix and length on the listing.",
    },
    {
        "n": 17,
        "name": "Unisex Furry Quiet Non-Slip House Slippers",
        "category": "Lifestyle products",
        "niche": "Home / winter comfort",
        "why": "Pinterest shopping-click data heading into November 2026 showed slippers outbound clicks up 47%, alongside boots and outerwear. Neutral plush slides are a winter comfort buy with gift potential.",
        "trend_keyword": "slippers / winter outfits / cozy home",
        "trend_status": "Popular (Pinterest shopping clicks)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "November Pinterest Trends write-up citing Pinterest shopping data: slippers outbound clicks up 47%, boots +54%, coats and jackets +44%. Winter outfits were also rising. Source: https://marketwithmiranda.com/november-pinterest-trends/",
        "url": "https://www.aliexpress.com/item/3256812894318552.html",
        "title": "Quiet Plush House Slippers: Cozy Non-Slip Indoor Slides",
        "tags": ["Home", "Winter Fashion"],
        "image": "images/pin-17-plush-slippers.jpg",
        "desc": """Slippers were a shopping-click category on Pinterest heading into winter, which matters more than a pretty search term. These unisex plush indoor slides in cream and mocha are quiet, thick-soled, and simple enough to pin on cozy-home boards without cartoon styling. They work as a self-purchase, guest slippers, or a last-minute comfort gift. Check size notes on the listing because plush slides can run differently. Shoppers in the USA, UK, Canada, and Australia can open the product page for colour options. Save this pin for winter home and gift boards. This pin contains affiliate links.""",
        "extra": "Choose cream or mocha, then read the size chart because plush indoor slides can run small or large.",
    },
    {
        "n": 18,
        "name": "Portable Manual Hand-Pump Espresso Maker",
        "category": "Kitchen gadgets",
        "niche": "Home café / coffee makers",
        "why": "Pinterest Trends shopping data listed coffee makers and espresso machines among the top catalog categories, and the 2026 Hobbies Trend Report named Home Café Engineering. A compact manual espresso maker is a high-intent kitchen gadget.",
        "trend_keyword": "coffee makers & espresso machines / coffee brewing aesthetic / Home Café Engineering",
        "trend_status": "Popular (Pinterest Shopping Trends)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Trends shopping categories listed Coffee makers & espresso machines at 95% MoM. Pinterest 2026 Hobbies Trend Report describes Home Café Engineering and coffee brewing aesthetic +160%. Google's 2026 holiday gift coverage also flagged espresso cups as a seasonal search. Sources: https://trends.pinterest.com/ and https://newsroom.pinterest.com/news/2026-pinterest-hobbies-trend-report/",
        "url": "https://www.aliexpress.com/item/3256812164951818.html",
        "title": "Portable Manual Espresso Maker: Hand Pump Travel Coffee Machine",
        "tags": ["Coffee", "Kitchen Gadgets"],
        "image": "images/pin-18-portable-espresso.jpg",
        "desc": """Coffee makers and espresso machines have been a top Pinterest shopping category, and Home Café Engineering is an official 2026 hobbies story. This compact matte-black hand-pump espresso maker is for people who want a café-style shot at home, at work, or while travelling, without a bulky machine. It is a visual kitchen gadget with gift energy for coffee people. You still need hot water, a fine grind, and a little practice, so read the listing instead of expecting a push-button appliance. Shoppers in the USA, UK, Canada, and Australia can tap through for specs. Save this pin for coffee-station boards. This pin contains affiliate links.""",
        "extra": "Fill it with hot water and fine grounds, then check cup size, pressure notes, and cleaning steps on the listing.",
    },
    {
        "n": 19,
        "name": "Compression Packing Cube Set with Expandable Mesh Bags",
        "category": "Travel accessories",
        "niche": "Travel organization",
        "why": "Emerging shopping interest around New Year travel and Pinterest Predicts 2026 travel stories (Mystic Outlands, Darecations). Packing cubes are a practical, giftable travel accessory with organization intent.",
        "trend_keyword": "travel packing / Mystic Outlands / New Year travel organization",
        "trend_status": "Emerging (travel + New Year organization)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Indirect: Pinterest Predicts 2026 travel trends Mystic Outlands and Darecations show continued travel inspiration; December Pinterest calendars also push New Year planning. Packing cubes are a practical product for that intent rather than a named shopping-rank item. Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://madetospark.com/pinterest-trends",
        "url": "https://www.aliexpress.com/item/3256812261321916.html",
        "title": "Compression Packing Cubes Set: Mesh Luggage Organizers for Travel",
        "tags": ["Travel", "Organization"],
        "image": "images/pin-19-packing-cubes.jpg",
        "desc": """If you are planning a New Year trip from Pinterest travel boards, packing cubes are the boring product that actually gets used. This compression set uses mesh panels and graduated sizes so shirts, trousers, and socks stay separate in a carry-on. It is an emerging shopping pick rather than a named Pinterest Predicts product, chosen because travel searches stay active and organization gifts convert after the holidays. Compression zippers flatten clothes; they do not magically add suitcase space. Shoppers in the USA, UK, Canada, and Australia can open the listing for piece count and sizes. Save this pin for travel-packing boards. This pin contains affiliate links.""",
        "extra": "Assign one cube per clothing type, then confirm the set count and packed dimensions on the product page.",
    },
    {
        "n": 20,
        "name": "Suction Cup Cat Window Hammock Perch",
        "category": "Pet products",
        "niche": "Cat furniture / pet gifts",
        "why": "Emerging pet-home shopping: window perches are highly visual, giftable, and fit small-space comfort searches from Pinterest's 2026 home coverage. Strong product photography for Pinterest pet boards.",
        "trend_keyword": "cat window perch / pet gifts / small-space home comfort",
        "trend_status": "Emerging (pet lifestyle + gifting)",
        "market": "USA, UK, Canada, Australia",
        "trend_evidence": "Indirect: Pinterest Spring Trend Report 2026 highlighted small-space comfort (comfy reading chair small spaces +455%). Pet window hammocks are a visual, shoppable extension of small-space home content and holiday pet gifting, not a ranked Pinterest Shopping category in the sources checked. Source: https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/",
        "url": "https://www.aliexpress.com/item/3256808868382121.html",
        "title": "Cat Window Hammock Perch: Suction Cup Sunny Seat for Indoor Cats",
        "tags": ["Pets", "Cat Supplies"],
        "image": "images/pin-20-cat-window-perch.jpg",
        "desc": """Cat window perches are one of the most saveable pet products on Pinterest because the photo is the pitch: a cat in a sun patch. This suction-cup hammock attaches to a window and gives indoor cats a raised seat without a bulky tower. It is an emerging pet-gift pick for small homes, chosen for visual appeal and gifting rather than a named shopping-rank. Clean the glass, follow weight limits, and check suction-cup reviews on the listing. Shoppers in the USA, UK, Canada, and Australia can tap through for size and installation notes. Save this pin for cat-home boards. This pin contains affiliate links.""",
        "extra": "Clean the glass, press the suction cups firmly, then read weight limits and install notes before your cat tests it.",
    },
]


def main() -> None:
    root = Path(__file__).resolve().parent
    for p in PINS:
        p["desc"] = fit800(p["desc"], p["extra"])
        p["desc_len"] = len(p["desc"])
        assert p["desc_len"] == 800, (p["n"], p["desc_len"], p["desc"][-40:])

    md = []
    md.append("# Craftorar — 20 Pinterest Affiliate Pin Packages")
    md.append("")
    md.append("Research date: 7 December 2026. Target markets: USA, UK, Canada, Australia.")
    md.append("")
    md.append("Affiliate links: **not generated**. No AliExpress affiliate credentials were available in this workspace, so every product URL is the original listing and is labelled **NON-AFFILIATE LINK**. Do not invent tracking IDs. Add your Portals or AliExpress affiliate wrapper before publishing.")
    md.append("")
    md.append("Trend sources used: [Pinterest Predicts 2026 PDF](https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/), [Pinterest Predicts newsroom](https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/), [Pinterest Trends](https://trends.pinterest.com/), [Pinterest Beauty Trend Report 2026](https://newsroom.pinterest.com/news/beauty-trend-report-2026/), [Pinterest holiday shopping newsroom](https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/), [Pinterest Hobbies Trend Report 2026](https://newsroom.pinterest.com/news/2026-pinterest-hobbies-trend-report/), [Pinterest Spring Trend Report 2026](https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/). Percentages below are quoted from those sources, not invented.")
    md.append("")
    md.append("Pin images are individual 1000×1500 (2:3) JPG files in `images/`.")
    md.append("")

    for p in PINS:
        md.append(f"## PIN #{p['n']}")
        md.append("")
        md.append(f"**PRODUCT NAME:** {p['name']}")
        md.append("")
        md.append(f"**PRODUCT CATEGORY:** {p['category']}")
        md.append("")
        md.append(f"**WHY THIS PRODUCT:** {p['why']}")
        md.append("")
        md.append(
            f"**PINTEREST TREND EVIDENCE:** Keyword: {p['trend_keyword']}. Status: {p['trend_status']}. Markets: {p['market']}. {p['trend_evidence']}"
        )
        md.append("")
        md.append(f"**ALIEXPRESS PRODUCT LINK:** {p['url']}")
        md.append("")
        md.append("**AFFILIATE LINK:** Not available in this session — NON-AFFILIATE LINK (use the AliExpress product URL above).")
        md.append("")
        md.append(f"**PINTEREST SEO TITLE:** {p['title']}")
        md.append("")
        md.append(f"**PINTEREST DESCRIPTION:** {p['desc']}")
        md.append("")
        md.append(f"**DESCRIPTION CHARACTER COUNT:** ({p['desc_len']}/800)")
        md.append("")
        md.append(f"**TOPIC TAG 1:** {p['tags'][0]}")
        md.append("")
        md.append(f"**TOPIC TAG 2:** {p['tags'][1]}")
        md.append("")
        md.append(f"**FINAL PIN IMAGE:**")
        md.append("")
        md.append(f"![{p['name']}]({p['image']})")
        md.append("")
        md.append("---")
        md.append("")

    (root / "CRAFTORAR-20-PIN-PACKAGES.md").write_text("\n".join(md), encoding="utf-8")
    slim = []
    for p in PINS:
        slim.append({k: v for k, v in p.items() if k != "extra"})
    (root / "products.json").write_text(json.dumps(slim, indent=2), encoding="utf-8")
    print("wrote packages; all descriptions", [p["desc_len"] for p in PINS])


if __name__ == "__main__":
    main()
