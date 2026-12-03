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


PINS = [
    {
        "n": 1,
        "name": "2-in-1 Glass Olive Oil Sprayer and Dispenser (Cream or Black Lid)",
        "category": "Kitchen gadgets",
        "why": "Oil misters are one of the strongest AliExpress kitchen accessory sellers in 2026 because they photograph well, suit air-fryer cooking, and feel like a small daily upgrade. This listing is a glass 2-in-1 spray-or-pour bottle, which is more Pinterest-friendly than a cheap plastic mister.",
        "trend": "FindNiche’s 2026 AliExpress Home & Garden ranking listed oil spray bottles among the highest-order products (including a cooking oil sprayer with 260k+ captured orders and another 200–500ml spray bottle with 156k+). Independent roundups in October–November 2026 also flagged oil spray bottles as high-volume kitchen buys. Listing-level order counts on this exact item were not independently verified in-session because AliExpress served a captcha.",
        "url": "https://www.aliexpress.com/item/1005008679289478.html",
        "title": "2-in-1 Glass Olive Oil Sprayer for Air Fryer, Salad and Everyday Cooking",
        "seed": "Craftorar kept this glass mister for everyday cooking boards.",
        "desc": """A glass olive oil sprayer is one of those quiet kitchen upgrades people actually use. This 2-in-1 bottle lets you mist oil for air frying, roasting and salad, or pour when you need a little more control. The clear glass body shows how much oil is left, and the cream or black lid looks tidy on a counter instead of hiding a greasy plastic bottle. It is a practical gift for home cooks in the USA, UK, Canada and Australia who want lighter cooking without buying a bulky gadget. No miracle claims here: it is a refillable sprayer, so wash the nozzle and use cooking oil you already like. Tap through to the original AliExpress listing to check current price, lid colour and shipping. This pin uses a non-affiliate product link.""",
        "tag1": "Kitchen Gadgets",
        "tag2": "Home Cooking",
        "image": "pins/pin-01-oil-sprayer.jpg",
        "image_alt": "Craftorar Pinterest pin: cream and black glass olive oil sprayers on marble",
    },
    {
        "n": 2,
        "name": "600ml Ribbed Stripe Glass Cup with Lid and Straw",
        "category": "Lifestyle / drinkware",
        "why": "Clear ribbed tumblers are a Pinterest staple for iced coffee, water and aesthetic kitchen content. This 600ml stripe glass with lid and straw is giftable, photogenic and useful every day.",
        "trend": "AliExpress search listings for this exact title showed thousands of orders on matching 600ml stripe glass cups (including 4,000+ and 10,000+ sold snippets on closely titled items). Aesthetic glass drinkware remains a core Pinterest lifestyle category for iced coffee and home cafe content.",
        "url": "https://www.aliexpress.com/item/1005007481576682.html",
        "title": "600ml Ribbed Glass Iced Coffee Cup with Lid and Straw",
        "seed": "Craftorar kept this tumbler for iced-coffee and home-cafe boards.",
        "desc": """If your iced coffee habit lives in a stained plastic cup, a 600ml ribbed glass tumbler is a prettier everyday swap. This stripe glass cup comes with a lid and straw, so it works for iced coffee, juice, water and smoothies at home. The vertical ridges look good on camera and give a better grip than a plain highball. It is a small lifestyle gift that still feels useful, especially for anyone building a home cafe corner. Glass needs ordinary care: it is not a travel mug for a backpack, and lids should be dried after washing. Shoppers in the USA, UK, Canada and Australia can open the original AliExpress product page to confirm capacity, lid style and shipping. This pin uses a non-affiliate link to the live listing.""",
        "tag1": "Iced Coffee",
        "tag2": "Kitchen Aesthetic",
        "image": "pins/pin-02-glass-tumbler.jpg",
        "image_alt": "Craftorar Pinterest pin: ribbed iced coffee glass with bamboo lid and straw",
    },
    {
        "n": 3,
        "name": "USB-C Rechargeable LED Motion Sensor Cabinet Night Light",
        "category": "Home / tech accessories",
        "why": "Wireless motion-sensor bar lights solve a universal nighttime problem and are easy to demonstrate in a pin. Rechargeable USB-C models avoid battery waste and suit renters who cannot hardwire lighting.",
        "trend": "FindNiche’s 2026 trending products list ranked a Type-C rechargeable LED motion sensor cabinet/wardrobe light among the highest-order items in its captured dataset (347k+ orders on that product title cluster). Reseller pages matching this listing title also showed strong sell-through. Exact live stock on this item ID was not reconfirmed after AliExpress captcha-gated the product page.",
        "url": "https://www.aliexpress.com/item/1005006919919661.html",
        "title": "USB-C Motion Sensor LED Night Light for Closet, Stairs and Kitchen",
        "seed": "Craftorar kept this light for hallway boards.",
        "desc": """A rechargeable motion sensor night light is the kind of home extra you notice the first time you walk into a dark hallway. This wireless LED bar is designed for cabinets, wardrobes, stair edges and kitchen shelves, lighting up when you pass and staying out of the way the rest of the time. USB-C charging means you are not buying stacks of batteries. It is a practical gift for new homes, dorms and anyone who hates fumbling for a switch. Results depend on placement: motion sensors work best in darker spots, and you should measure the bar length before ordering. Open the original AliExpress listing to check colour temperature, length options and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate product link.""",
        "tag1": "Home Lighting",
        "tag2": "Small Space Living",
        "image": "pins/pin-03-night-light.jpg",
        "image_alt": "Craftorar Pinterest pin: warm USB-C motion sensor cabinet night light",
    },
    {
        "n": 4,
        "name": "Joyroom MagSafe Magnetic Phone Ring Holder and Kickstand (JR-ZS420)",
        "category": "Phone and tech accessories",
        "why": "MagSafe ring holders are a high-intent phone accessory: they solve grip, watching and desk standing in one small metal piece. The Joyroom listing is a recognizable branded option with a magnetic oval pad and folding ring.",
        "trend": "Shop Central 3D’s November 2026 MagSafe roundup found magnetic ring holders and stands among AliExpress bestsellers, with individual listings from tens of thousands to about 100k sold. MagSafe accessories remain a strong tech-gift category for iPhone users.",
        "url": "https://www.aliexpress.com/item/1005007870355608.html",
        "title": "Joyroom MagSafe Phone Ring Holder and Stand for iPhone",
        "seed": "Craftorar kept this Joyroom holder for tech-gift boards.",
        "desc": """A MagSafe ring holder is a small phone accessory that earns its place: snap it on, use the ring as a grip, then fold it into a kickstand for recipes, calls or a show. This Joyroom metal holder is made as a magnetic oval pad with a 360-degree ring, so it looks more finished than a bulky clip. It is a useful gift for anyone who watches videos in bed or cooks from a phone. Compatibility depends on a MagSafe-style case or magnet; it is not a promise for every Android phone. Check the listing for the exact model, colour and whether wireless charging still sits flush. The link goes to the original AliExpress product page as a non-affiliate URL. Confirm shipping to the USA, UK, Canada or Australia before you order.""",
        "tag1": "Phone Accessories",
        "tag2": "Tech Gifts",
        "image": "pins/pin-04-magsafe-ring.jpg",
        "image_alt": "Craftorar Pinterest pin: Joyroom MagSafe metal ring holder on iPhone",
    },
    {
        "n": 5,
        "name": "Reusable Handheld Pet Hair Lint Roller Set (Yellow, Blue, Red)",
        "category": "Pet products",
        "why": "Pet hair on sofas and coats is a year-round Pinterest problem. A colourful three-pack of handheld lint rollers is cheap, visual and easy to gift to dog and cat owners.",
        "trend": "Reusable pet hair removers appear repeatedly in 2026 dropshipping and AliExpress accessory roundups because the use case is obvious and the demo is visual. This listing is a cat/dog clothing and bedding lint roller set; listing-level sales were not independently verified after the site captcha.",
        "url": "https://www.aliexpress.com/item/1005007581693406.html",
        "title": "Pet Hair Lint Roller Set for Sofa, Clothes and Car Seats",
        "seed": "Craftorar kept this lint set for pet-home clean-up boards.",
        "desc": """Pet hair has a way of claiming every sofa, coat and car seat. A simple handheld lint roller set is still one of the fastest ways to tidy up before guests arrive. This three-pack comes in yellow, blue and red with black handles, so you can keep one upstairs, one by the door and one in the car. It is a practical present for dog and cat people who do not need another novelty toy. Performance depends on fabric: tightly woven clothes and upholstery pick up better than very delicate knits, and you should follow the listing on whether the rollers are refillable or washable. Open the original AliExpress product page for current options and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate link.""",
        "tag1": "Pet Hair",
        "tag2": "Home Cleaning",
        "image": "pins/pin-05-lint-rollers.jpg",
        "image_alt": "Craftorar Pinterest pin: yellow blue and red pet hair lint rollers on a cream sofa",
    },
    {
        "n": 6,
        "name": "4-Piece Cream Travel Compression Packing Cube Set",
        "category": "Travel accessories",
        "why": "Packing cubes are a high-intent travel purchase and a strong gift for anyone flying over the holidays. This cream 4-piece compression set photographs cleanly and matches current quiet-luxury travel content.",
        "trend": "Compression packing cubes are a staple 2026 travel-organizer recommendation in dropshipping research because they sell as a set, not a single pouch. Holiday and New Year travel search interest supports pinning now for January trips.",
        "url": "https://www.aliexpress.com/item/3256808883227970.html",
        "title": "4-Piece Compression Packing Cubes for Carry-On and Weekend Trips",
        "seed": "Craftorar kept this cube set for travel packing boards.",
        "desc": """Packing cubes are the difference between a suitcase that explodes at the hotel and one you can actually live out of. This 4-piece cream compression set gives you separate bags for clothes, extras and shoes, so a weekend bag or carry-on stays sorted. The pale colour looks calm in photos and is easy to spot inside a dark suitcase. It is a useful gift for students, work travellers and anyone rebuilding their packing system for 2027 trips. Cubes help you organise; they do not magically double luggage capacity. Measure against your bag and check zipper quality on the listing. The link is the original AliExpress product page, shared as a non-affiliate URL. Confirm shipping to the USA, UK, Canada or Australia before ordering.""",
        "tag1": "Travel Organization",
        "tag2": "Packing Tips",
        "image": "pins/pin-06-packing-cubes.jpg",
        "image_alt": "Craftorar Pinterest pin: cream 4-piece compression packing cubes with suitcase",
    },
    {
        "n": 7,
        "name": "USB Rechargeable 3-Speed Handheld Milk Frother",
        "category": "Kitchen gadgets",
        "why": "Handheld frothers are inexpensive, highly giftable and map to Pinterest’s home-cafe and iced-coffee content. A USB rechargeable 3-speed model is more appealing than a battery-only whisk.",
        "trend": "A November 2026 kitchen-gadget roundup cited USB-C milk frothers with thousands of AliExpress orders (one comparable model at 8,409+ sold). Home coffee tools remain a reliable Pinterest kitchen niche.",
        "url": "https://www.aliexpress.com/item/1005007286327756.html",
        "title": "USB Rechargeable Milk Frother for Lattes, Matcha and Hot Chocolate",
        "seed": "Craftorar kept this frother for home-cafe boards.",
        "desc": """You do not need a cafe machine to get a decent foam on a weekday latte. A USB rechargeable handheld milk frother is a small whisk that sits in a drawer and comes out for coffee, matcha, protein drinks and hot chocolate. This 3-speed model is shown in black and white with a stainless whisk head, which is the classic compact design people actually finish using. Heat milk first, keep the head just under the surface, and wash the whisk after each use. It will not replace a steam wand, and that is fine. Open the original AliExpress listing to check charging type, included stand and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate product link to the live page.""",
        "tag1": "Coffee Bar",
        "tag2": "Kitchen Gadgets",
        "image": "pins/pin-07-milk-frother.jpg",
        "image_alt": "Craftorar Pinterest pin: black and white USB milk frothers with a cappuccino",
    },
    {
        "n": 8,
        "name": "4cm Square Matte Frosted Hair Claw Clips for Women",
        "category": "Fashion accessories",
        "why": "Matte square claw clips are a Pinterest fashion-accessory staple: cheap, photogenic, and easy to style in a flatlay. A small 4cm size works for half-up looks and finer-to-medium hair.",
        "trend": "AliExpress claw-clip search results in this session showed multiple square and frosted clip listings with 5,000+ sold. Hair accessories remain a high-save Pinterest category beyond seasonal clothing.",
        "url": "https://www.aliexpress.com/item/1005009709092067.html",
        "title": "Matte Square Hair Claw Clips for Everyday Updos and Half-Up Hair",
        "seed": "Craftorar kept these clips for everyday hair-accessory boards.",
        "desc": """A square matte claw clip is the fastest way to get hair off your face without a fussy bun. These 4cm frosted clips are a small everyday accessory for half-up styles, clawed twists and keeping hair back while you cook or commute. The beige, blush, cream and mocha palette photographs well and gifts easily. They are not giant jumbo claws for very thick hair; the listing is a medium square clip, so check size if you usually need an oversized claw. Open the original AliExpress product page to confirm pack quantity, colours and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate link. Save it if you are building a simple hair-accessory kit rather than buying another single clip you will lose.""",
        "tag1": "Hair Accessories",
        "tag2": "Everyday Fashion",
        "image": "pins/pin-08-hair-clips.jpg",
        "image_alt": "Craftorar Pinterest pin: four matte square claw clips on linen",
    },
    {
        "n": 9,
        "name": "Two-Tone Square PU Leather Mini Jewelry Box",
        "category": "Fashion accessories / gifts",
        "why": "Jewelry organizers are a holiday-gift product with high perceived value and strong Pinterest vanity content. A small two-tone leatherette box is more giftable than a bulky case.",
        "trend": "SaleHoo’s 29 November 2026 AliExpress bestseller briefing listed jewelry organizers as a holiday-peaking gift category. Compact boxes also overlap with travel jewelry storage demand.",
        "url": "https://www.aliexpress.com/item/1005006386644310.html",
        "title": "Mini PU Leather Jewelry Box for Rings, Earrings and Necklaces",
        "seed": "Craftorar kept this jewelry box for vanity gift boards.",
        "desc": """A tiny jewelry box fixes the bowl-of-rings problem without taking over a dresser. This two-tone square PU leather case has a lid, small compartments and a necklace slot, so everyday gold, pearls and studs have a home. It is a strong stocking-size gift for someone who already has jewelry and nowhere calm to put it. PU leather is easy to wipe; it is not a vault, so keep high-value pieces in a proper safe if that matters to you. Open the original AliExpress listing to check colourway, whether the tray is detachable, and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate product link. Save it for vanity organisation boards or last-minute gift ideas that still look considered.""",
        "tag1": "Jewelry Organization",
        "tag2": "Gift Ideas",
        "image": "pins/pin-09-jewelry-box.jpg",
        "image_alt": "Craftorar Pinterest pin: open cream and taupe mini jewelry box on a vanity",
    },
    {
        "n": 10,
        "name": "Mini 5-Fold Capsule UV Umbrella with Loop Handle (UPF50+)",
        "category": "Travel accessories / fashion",
        "why": "Phone-sized capsule umbrellas are visually distinctive, giftable, and useful in both rain and harsh sun. The gradient pink/blue loop-handle design is more pin-worthy than a generic black compact umbrella.",
        "trend": "FindNiche’s 2026 Home & Garden ranking included a mini pocket/capsule sun-rain umbrella among very high-order products (161k+ captured orders on that title cluster). Compact UV umbrellas also fit travel and everyday-carry content.",
        "url": "https://www.aliexpress.com/item/1005008578568124.html",
        "title": "Mini Pocket UV Umbrella with UPF50+ Capsule Fold Design",
        "seed": "Craftorar kept this capsule umbrella for everyday-carry boards.",
        "desc": """A full-size umbrella is the thing you leave at home. A five-fold capsule umbrella is the one that actually lives in a bag. This mini UV model folds down with a loop handle and a UPF50+ style canopy, in a pale pink or blue gradient that looks more considered than a black compact. It is useful for sudden rain and bright days, and it makes a neat gift for commuters. Mini canopies cover less than a full umbrella, and wind performance varies, so read recent reviews on the listing. The link is the original AliExpress product page, shared without affiliate tracking. Check colour, open diameter and shipping to the USA, UK, Canada or Australia before you order.""",
        "tag1": "Travel Accessories",
        "tag2": "Everyday Carry",
        "image": "pins/pin-10-mini-umbrella.jpg",
        "image_alt": "Craftorar Pinterest pin: pink and blue mini capsule UV umbrellas",
    },
    {
        "n": 11,
        "name": "Hanging Kitchen Sink Organizer Caddy with Drain Tray",
        "category": "Storage and organization",
        "why": "Sink clutter is a universal kitchen-organisation pin. A hanging caddy with sponge, soap and a drain tray is inexpensive, visual, and useful the same day it arrives.",
        "trend": "A November 2026 AliExpress kitchen roundup cited sink organisers with about 14,859 sales on a comparable caddy. Kitchen sink organisation is a perennial Pinterest cleaning-and-home niche.",
        "url": "https://www.aliexpress.com/item/1005005622001834.html",
        "title": "Hanging Sink Organizer for Sponge, Soap and Kitchen Cloths",
        "seed": "Craftorar kept this sink caddy for small-kitchen boards.",
        "desc": """The edge of the sink is where sponges go to stay wet forever. A hanging organizer caddy gives them a drain tray and a dedicated slot for soap, a brush and a cloth, so the counter stays clearer. This white basket-style holder is made to hang on a sink rim or nearby rail, which suits small kitchens and rental flats. Measure your sink thickness and check whether you want a clip-on or wall-hook version before ordering. It will not replace a full cleaning station, but it does stop the daily puddle. Open the original AliExpress listing for current style, colour and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate product link.""",
        "tag1": "Kitchen Organization",
        "tag2": "Small Kitchen",
        "image": "pins/pin-11-sink-organizer.jpg",
        "image_alt": "Craftorar Pinterest pin: white hanging sink caddy with sponge and soap",
    },
    {
        "n": 12,
        "name": "360-Degree Rotating Pantry Seasoning Turntable",
        "category": "Storage and organization",
        "why": "Lazy susans are a Pinterest organisation hero because the spin is satisfying and the problem (lost spices at the back of a cabinet) is universal. A clear rotating rack photographs cleanly.",
        "trend": "TikTok and Pinterest kitchen-organisation coverage in 2026 repeatedly flagged rotating pantry turntables and lazy susans as high-engagement storage tools. This listing is a 360-degree seasoning storage rack for cabinets and counters.",
        "url": "https://www.aliexpress.com/item/1005007531210280.html",
        "title": "360 Rotating Spice Rack Turntable for Pantry and Kitchen Cabinets",
        "seed": "Craftorar kept this turntable for pantry organisation boards.",
        "desc": """The spice you want is always the one behind three other jars. A 360-degree rotating seasoning turntable brings the back of the cabinet to the front without a reshuffle. This clear pantry lazy susan is made for spice jars, oils and small condiments on a shelf or counter. It is a useful gift for anyone starting a kitchen reset in the new year. Measure shelf height and diameter; two-tier racks need more vertical room than a single tray. It organises what you already own rather than replacing a full pantry system. Open the original AliExpress product page to confirm tiers, size and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate link.""",
        "tag1": "Pantry Organization",
        "tag2": "Kitchen Storage",
        "image": "pins/pin-12-lazy-susan.jpg",
        "image_alt": "Craftorar Pinterest pin: clear two-tier rotating spice turntable in a cabinet",
    },
    {
        "n": 13,
        "name": "5ml Portable Refillable Perfume Atomizer Spray Bottle",
        "category": "Beauty accessories / travel",
        "why": "Travel perfume atomizers are a classic beauty gift: small, photogenic, and useful for handbags and carry-on liquid limits. A 5ml refillable sprayer is an easy impulse click.",
        "trend": "Portable 5ml perfume atomizers are a consistent AliExpress travel-beauty item. A closely related 5ml atomizer listing was reported with tens of thousands of orders on a reseller page; this specific item ID is a 5ml fillable mini spray bottle. Do not treat that neighbouring figure as this listing’s sales.",
        "url": "https://www.aliexpress.com/item/1005007473127231.html",
        "title": "5ml Travel Perfume Atomizer for Handbags and Carry-On Bags",
        "seed": "Craftorar kept this atomizer for travel-beauty boards.",
        "desc": """A 5ml perfume atomizer is how you take a favourite scent through the day without carrying a full bottle. This refillable mini spray is made for handbags, gym bags and carry-on pouches, so you can top up after commuting or before dinner. It is a small beauty gift that feels personal if you fill it with a scent someone already loves. Decant carefully, keep it upright, and do not expect a designer bottle’s spray pattern from a travel atomizer. Open the original AliExpress listing to check colour, how it refills, and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate product link. Save it for travel beauty boards and stocking-size gift ideas.""",
        "tag1": "Travel Beauty",
        "tag2": "Perfume",
        "image": "pins/pin-13-perfume-atomizer.jpg",
        "image_alt": "Craftorar Pinterest pin: blush and gold 5ml travel perfume atomizer",
    },
    {
        "n": 14,
        "name": "Mini Handheld Steam Iron for Travel and Everyday Clothes",
        "category": "Travel accessories / lifestyle",
        "why": "A compact steam iron is a high-intent travel and apartment product: it is smaller than a board-and-iron setup and photographs well on knitwear. Strong gift angle for people who live out of a suitcase.",
        "trend": "Portable garment steamers and mini steam irons are a recurring AliExpress travel-care category. This listing is a fast-heat handheld mini steam iron for home and business travel.",
        "url": "https://www.aliexpress.com/item/1005006337834425.html",
        "title": "Mini Handheld Steam Iron for Travel Clothes and Knitwear",
        "seed": "Craftorar kept this mini iron for travel clothing-care boards.",
        "desc": """Hotel irons are grim, and a full ironing board is a lot for a wrinkled jumper. A mini handheld steam iron is a compact plate you can run over knits, shirts and dresses on a hanger or a towel. This cream travel steamer iron is small enough for a weekend bag and useful at home between washes. Use distilled or clean water if the listing recommends it, keep it moving on delicate fabrics, and never treat it like an industrial steamer. Open the original AliExpress product page for voltage, water tank size and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate link. It is a practical gift for commuters, students and anyone packing for December travel.""",
        "tag1": "Travel Essentials",
        "tag2": "Clothing Care",
        "image": "pins/pin-14-mini-steamer.jpg",
        "image_alt": "Craftorar Pinterest pin: cream mini steam iron on a camel knit sweater",
    },
    {
        "n": 15,
        "name": "ZYFeeder 2.2L Stainless Steel Cat Water Fountain",
        "category": "Pet products",
        "why": "Pet fountains are a strong Pinterest pet-care product because moving water is easy to show and cat owners already search for hydration solutions. Stainless steel looks cleaner than a plastic bowl.",
        "trend": "Automatic pet fountains remain a durable AliExpress pet category. This listing is a named ZYFeeder stainless fountain with a faucet-style spout and a front water window.",
        "url": "https://www.aliexpress.com/item/1005009744705679.html",
        "title": "Stainless Steel Cat Water Fountain with Faucet and Water Window",
        "seed": "Craftorar kept this fountain for daily cat-care boards.",
        "desc": """Many cats prefer moving water, which is why a fountain can be more useful than another ceramic bowl. This ZYFeeder stainless steel fountain uses a small faucet-style spout and a front window so you can see the water level. Stainless is easier to keep looking clean than a stained plastic reservoir. It is a practical gift for cat households, provided you are willing to wash the pump and change filters as the listing describes. Quietness and flow vary by unit, so read recent reviews. The plug type and adapter matter for the USA, UK, Canada and Australia. Open the original AliExpress product page for capacity, power details and shipping. This pin uses a non-affiliate link.""",
        "tag1": "Cat Supplies",
        "tag2": "Pet Care",
        "image": "pins/pin-15-cat-fountain.jpg",
        "image_alt": "Craftorar Pinterest pin: stainless steel cat water fountain with chrome faucet",
    },
    {
        "n": 16,
        "name": "Battery Copper Wire LED Fairy Lights",
        "category": "Seasonal home decor",
        "why": "Fairy lights are a December Pinterest default for winter windows, tables and small-space decorating. A battery copper-wire set is flexible, cheap, and easy to style without finding a socket.",
        "trend": "Pinterest December 2026 data compiled by Made to Spark (updated 2 December) showed sharp rises in winter home searches, including winter window art (36× vs November) and other indoor holiday decor. LED string lights are a matching seasonal product, not a claim that this exact listing is a Pinterest top search.",
        "url": "https://www.aliexpress.com/item/32990994328.html",
        "title": "Battery Copper Wire Fairy Lights for Winter Windows and Tables",
        "seed": "Craftorar kept these fairy lights for winter-window boards.",
        "desc": """Tiny copper-wire fairy lights are the easiest way to add winter glow without hanging a full string of indoor fairy lights. This battery set uses a slim copper wire with multicolour LED points and a clear battery box, so you can coil it in a jar, along a window, or around a small tree. It is a low-cost seasonal gift and a renter-friendly decorating extra. Battery lights will not match a professional outdoor display, and you should keep the battery box dry. Open the original AliExpress listing for length, light colour and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate product link. Save it for winter window and small-space holiday boards.""",
        "tag1": "Fairy Lights",
        "tag2": "Winter Home Decor",
        "image": "pins/pin-16-fairy-lights.jpg",
        "image_alt": "Craftorar Pinterest pin: multicolor copper wire fairy lights with battery box",
    },
    {
        "n": 17,
        "name": "Clear Acrylic 6-Slot Makeup Brush Organizer",
        "category": "Beauty accessories / storage",
        "why": "Acrylic beauty organisers dominate Pinterest vanity content. A 6-slot brush tray is a focused product, not a giant spinning tower, so it stays realistic for small bathrooms.",
        "trend": "Clear acrylic makeup storage is a long-running Pinterest beauty-organisation theme. This listing is a transparent 6-slot brush organizer and drawer tray rather than a generic cosmetics box.",
        "url": "https://www.aliexpress.com/item/1005009646161897.html",
        "title": "Acrylic Makeup Brush Organizer for Vanity and Bathroom Drawers",
        "seed": "Craftorar kept this acrylic stand for vanity storage boards.",
        "desc": """Makeup brushes turn into a mug of dusty handles unless they have a dedicated stand. A clear acrylic 6-slot organizer keeps brushes upright, visible and easier to grab while you get ready. It suits a small vanity, bathroom shelf or drawer, and it is a tidy gift for anyone rebuilding a makeup setup. Acrylic shows dust, so it looks best if you wipe it; it will not hold a full studio brush collection. Open the original AliExpress product page to confirm slot count, whether it is a tray or upright holder, and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate link. Save it for vanity organisation and beauty-storage boards.""",
        "tag1": "Makeup Organization",
        "tag2": "Vanity Decor",
        "image": "pins/pin-17-makeup-organizer.jpg",
        "image_alt": "Craftorar Pinterest pin: clear acrylic makeup brush organizer on a white vanity",
    },
    {
        "n": 18,
        "name": "Heavy-Duty Magnetic Hooks for Fridge, Kitchen and Entryway",
        "category": "Storage and organization / home",
        "why": "Magnetic hooks are a no-drill organisation product that photographs instantly: hang a bag, towel or oven mitt and the before/after is obvious. They suit renters and small kitchens.",
        "trend": "A November 2026 AliExpress kitchen roundup cited a 10-pack of magnetic hooks with 12,412+ sales. This listing is a heavy-duty magnetic hook pack for coats, bags and hanging storage on metal surfaces.",
        "url": "https://www.aliexpress.com/item/1005007679949128.html",
        "title": "Magnetic Fridge Hooks for Bags, Towels and Kitchen Tools",
        "seed": "Craftorar kept these magnetic hooks for no-drill kitchen boards.",
        "desc": """If you cannot drill, a strong magnetic hook is the fastest extra hanging point in a kitchen or entry. These heavy-duty magnet hooks sit on a fridge, metal door or magnetic board and hold towels, mitts, bags and light tools. They are a practical small-space gift and a renter-friendly organiser. Magnets only work on ferromagnetic metal; many stainless fridges are weak, so test with a fridge magnet first and do not hang heavy coats on a small hook. Open the original AliExpress listing for pack size, claimed hold weight and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate product link. Save it for kitchen organisation and no-drill storage boards.""",
        "tag1": "Kitchen Organization",
        "tag2": "Renter Friendly",
        "image": "pins/pin-18-magnetic-hooks.jpg",
        "image_alt": "Craftorar Pinterest pin: magnetic hooks holding an oven mitt, tote and towels",
    },
    {
        "n": 19,
        "name": "Foldable LED Compact Makeup Mirror with Lighted Ring",
        "category": "Beauty accessories",
        "why": "Lighted compact mirrors are a high-save beauty gift: they travel well, look premium, and solve poor bathroom lighting. The oval clamshell LED design is more distinctive than a plain glass compact.",
        "trend": "LED travel makeup mirrors are a steady AliExpress beauty-accessory category, especially as holiday gifts. This listing is a foldable HD LED compact with a lighted ring and a 5x-style magnifying side.",
        "url": "https://www.aliexpress.com/item/1005009993511631.html",
        "title": "Foldable LED Compact Makeup Mirror for Travel and Dim Bathrooms",
        "seed": "Craftorar kept this LED compact for travel-beauty boards.",
        "desc": """Bad lighting is why makeup looks different when you leave the house. A foldable LED compact mirror gives you a lighted ring and a second side for closer work, then closes like a normal compact in a bag. This oval travel mirror is a useful beauty gift for commuters, students and anyone whose bathroom light is unkind. Charge it as the listing describes, and treat magnification as a close-up aid rather than a true colour-matching studio. Open the original AliExpress product page for light modes, magnification and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate link. Save it for travel beauty and gift boards rather than a full vanity makeover.""",
        "tag1": "Travel Beauty",
        "tag2": "Makeup Mirror",
        "image": "pins/pin-19-led-compact.jpg",
        "image_alt": "Craftorar Pinterest pin: oval LED compact makeup mirror open on a dark table",
    },
    {
        "n": 20,
        "name": "Snowflake Christmas Window Clings and Glass Stickers",
        "category": "Seasonal home decor",
        "why": "Winter window art is one of the strongest Pinterest home-decor rises this month. Removable snowflake clings let renters decorate glass without paint or suction-cup clutter.",
        "trend": "Made to Spark’s Pinterest Trends for December 2026 (updated 2 December, using Pinterest search data) listed winter window art at 36× versus November. Snowflake window stickers are a direct product match for that search.",
        "url": "https://www.aliexpress.com/item/1005006120131463.html",
        "title": "Snowflake Window Clings for Winter Window Art and Christmas Glass",
        "seed": "Craftorar kept these snowflake clings for winter-window boards.",
        "desc": """Winter window art is having a real moment, and snowflake clings are the easiest way to join in without painting glass. These removable Christmas window stickers sit on a pane as frosted snowflakes in mixed sizes, which looks pretty from the inside and outside. They are a renter-friendly seasonal decoration and a simple family activity. Static clings work best on clean, dry glass; peel slowly and keep the backing if you want to reuse them. Open the original AliExpress listing for sheet count, design mix and shipping to the USA, UK, Canada or Australia. This pin uses a non-affiliate product link. Save it for winter window, Christmas apartment and last-minute decor boards.""",
        "tag1": "Winter Window Art",
        "tag2": "Christmas Decor",
        "image": "pins/pin-20-window-clings.jpg",
        "image_alt": "Craftorar Pinterest pin: snowflake window clings on a winter window",
    },
]


def main() -> None:
    lines = [
        "# Craftorar — 20 Pinterest Affiliate Pin Packages",
        "",
        "Research date: 3 December 2026. Target markets: USA, United Kingdom, Canada, Australia.",
        "",
        "Affiliate status: Craftorar AliExpress affiliate links could not be generated in this session (no affiliate account, publisher tools, or tracking IDs were available). Every product URL below is the **original AliExpress product page** and is labelled as a **NON-AFFILIATE LINK**. No tracking IDs were invented.",
        "",
        "Image specs: each pin is a separate 1000 × 1500 JPEG (portrait 2:3), saved in `pins/`.",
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
            f"**TREND EVIDENCE:** {pin['trend']}",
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
            f"**FINAL PIN IMAGE:**",
            "",
            f"![{pin['image_alt']}]({pin['image']})",
            "",
            "---",
            "",
        ]

    # verification table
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
        "- Live AliExpress HTML product pages were captcha-gated from this environment. Product identities were taken from indexed AliExpress item titles, third-party listing mirrors, and seller CDN product photos that match those item IDs.",
        "- Pin images were generated as individual 2:3 portrait files. Where a seller photo was available, it was used as a visual reference so the pin matches the linked product.",
        "- Sales figures are quoted only when a named source reported them, and they are not treated as Craftorar analytics.",
        "",
    ]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT}")
    for pin in PINS:
        d = exact800(pin["desc"], pin["seed"])
        print(f"PIN {pin['n']:02d}: {len(d)} chars | {pin['title'][:60]}")


if __name__ == "__main__":
    main()
