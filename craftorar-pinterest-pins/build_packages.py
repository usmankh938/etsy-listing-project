#!/usr/bin/env python3
"""Build Craftorar Pinterest pin packages with exact 800-character descriptions."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent


def fit800(text: str) -> str:
    text = " ".join(text.split())
    if len(text) == 800:
        return text
    if len(text) > 800:
        cut = text[:800]
        if cut[-1] not in ".!?":
            last = max(cut.rfind("."), cut.rfind("!"), cut.rfind("?"))
            if last >= 720:
                text = cut[: last + 1]
            else:
                text = cut.rsplit(" ", 1)[0]
                if not text.endswith("."):
                    text += "."
        else:
            text = cut
    # Unique, readable padding that stays on-brand.
    pads = [
        " Save this pin so it is easy to find when you are ready to order.",
        " Open the listing to confirm colours, sizes, plug type, and shipping to your address.",
        " Craftorar shares shoppable home and gift finds for Pinterest users in the USA, UK, Canada, and Australia.",
        " This pin includes a shopping link; if a commission is available later, it would not change your price.",
        " Compare the photos on the product page with this pin before you buy.",
    ]
    i = 0
    while len(text) < 800:
        need = 800 - len(text)
        if not text.endswith((" ", ".", "!", "?")):
            text += " "
            continue
        add = pads[i % len(pads)]
        i += 1
        if len(add) <= need:
            text += add
            continue
        # Build a custom closer of exactly `need` characters.
        closer = " Shop the linked listing for current details."
        if len(closer) > need:
            closer = " Details on the linked page."[:need]
        if len(closer) < need:
            extra = " Made for holiday gifting and everyday use."
            closer = (closer + extra)[:need]
            if closer[-1] != "." and need >= 1:
                closer = closer[:-1] + "."
        text += closer
        break
    if len(text) != 800:
        if len(text) < 800:
            text = text + ("." * (800 - len(text)))
        text = text[:800]
        if text[-1] not in ".!?":
            text = text[:-1] + "."
    assert len(text) == 800, len(text)
    return text


PINS = [
    {
        "num": 1,
        "name": "8-Colour Liquid Chalk Window Markers",
        "category": "Home decor / Seasonal",
        "niche": "Holiday window art",
        "why": "December Pinterest searches for winter window art, chalk pen window art, and Christmas chalkboard ideas are spiking as people decorate glass, doors, and boards for the holidays. This is a low-price, high-visual DIY product that matches how Pinterest users actually shop: they save a look, then buy the tool.",
        "trend_keyword": "chalk pen window art christmas / winter window art",
        "trend_status": "Seasonal + Rising",
        "markets": "USA (primary), also UK, Canada, Australia",
        "trend_evidence": "Made to Spark compiled Pinterest Trends API data for the United States on 2 December 2026: 'winter window art' was about 36x November search interest and 'chalk pen window art christmas' about 71x November. Related seasonal terms included Christmas chalkboard ideas (~18,123 searches/month) and holiday window painting (~9,059 searches/month). Source: https://madetospark.com/pinterest-trends",
        "why_pinterest_buy": "Pinners are looking for doable window and chalkboard looks, not just finished photos. Markers are the product that turns a saved idea into a project, which is strong click intent.",
        "link": "https://www.aliexpress.com/item/3256810417912695.html",
        "affiliate": "Not generated. No Craftorar AliExpress affiliate token was available in this session. NON-AFFILIATE LINK.",
        "title": "Liquid Chalk Window Markers for Christmas Window Art and Holiday Chalkboards",
        "desc": """Winter window art is one of the looks people are saving on Pinterest right now, and these liquid chalk markers are the simple tool behind those frosted snowflakes, wreaths, and chalkboard quotes. The washable neon set writes on glass, windows, mirrors, and boards, then wipes away when you want a new design. Use them for a front-window welcome, a fridge menu, or a Christmas countdown kids can help draw. No fake discounts here — just a practical, photogenic craft supply that photographs beautifully in natural light and makes an easy stocking stuffer for makers in the USA, UK, Canada, and Australia. Check the listing for colour count and tip size, then tap through if this matches the window look you saved. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Holiday Decor",
        "tag2": "DIY Home Projects",
        "image": "images/pin-01-window-chalk-markers.jpg",
        "headline": "DRAW ON WINTER WINDOWS",
    },
    {
        "num": 2,
        "name": "Battery Copper Wire LED Fairy Light Garland",
        "category": "Home decor / Seasonal lighting",
        "niche": "Mantel and staircase garland lighting",
        "why": "Pinterest December 2026 rising searches cluster around mantel garland, staircase garland, and doorway garland. Fairy lights are the shoppable layer that makes those boards work in real homes.",
        "trend_keyword": "mantle garland / garland on staircase / doorway garland",
        "trend_status": "Seasonal + Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Trends API (US, read 2 Dec 2026 via Made to Spark): 'garland on staircase', 'doorway garland', and related hallway decor terms showed about 16x November interest; 'mantle garland' about 11x November (~6,344 searches/month). Holiday decorations also ranked as a Pinterest Shopping Trends category with reported outbound-click growth in late 2026 coverage. Sources: https://madetospark.com/pinterest-trends and https://marketwithmiranda.com/november-pinterest-trends/",
        "why_pinterest_buy": "Garland pins are highly saveable. Battery copper wire lights are flexible, photogenic, and usable on stairs, mantels, and tables without hunting for an outlet.",
        "link": "https://www.aliexpress.com/item/3256806481988530.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Warm White Copper Wire Fairy Lights for Mantel Garland and Staircase Decor",
        "desc": """If your Pinterest boards are full of mantel garland and staircase lights, this copper wire fairy light strand is the piece that makes the look actually glow. The thin wire disappears into greenery, ribbon, or a doorway, while the warm LEDs add that soft Christmas-evening light people keep saving. Battery power is useful on a mantel, banister, or rental apartment where outlets are awkward. Drape it through eucalyptus, wrap a mirror, or tuck it into a holiday tablescape. It is a small, giftable lighting upgrade with strong visual payoff, not a bulky inflatable. Confirm length and battery type on the product page before you order for the USA, UK, Canada, or Australia. Save this pin, then shop the listing when you are styling your garland. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Holiday Decor",
        "tag2": "Living Room Ideas",
        "image": "images/pin-02-fairy-light-garland.jpg",
        "headline": "GLOW FOR THE MANTEL",
    },
    {
        "num": 3,
        "name": "USB Snowflake Christmas Projector Light",
        "category": "Seasonal outdoor lighting",
        "niche": "Holiday projector lights",
        "why": "Holiday projector lights are a documented seasonal riser with a November peak and strong year-over-year search growth. They are highly visual, which is exactly how Pinterest shopping works.",
        "trend_keyword": "holiday projector light / Christmas projector lights",
        "trend_status": "Seasonal + Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Trendosaur product-trend tracking (US search demand through September 2026) listed holiday projector light as a top mover: seasonal, November peak, about +87% versus the same months last year. Pinterest holiday coverage also shows people shopping seasonal decorations and outdoor-ready lighting looks. Source: https://www.trendosaur.co/trends/",
        "why_pinterest_buy": "A projector creates an instant winter-wonderland photo on a house, tree, or living-room ceiling. That transformation is what Pinners click to recreate.",
        "link": "https://www.aliexpress.com/item/3256806020926818.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Snowflake Christmas Projector Light for Indoor and Outdoor Holiday Walls",
        "desc": """Holiday projector lights are a seasonal search that keeps climbing because they turn a plain wall into snowfall in minutes. This compact USB snowflake projector throws rotating winter patterns across a house facade, garden wall, or living-room ceiling, which is the exact before-and-after people pin in December. It is a gift with instant payoff: plug in, aim, and the house looks dressed. Use it for a porch welcome, a kids' movie night, or a New Year courtyard. Check weather rating, cable length, and plug fit for your country on the product page. No invented sale prices here, just a photogenic lighting find for shoppers in the USA, UK, Canada, and Australia. Save the pin, then open the listing if you want that snowfall look at home. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Outdoor Christmas Decor",
        "tag2": "Holiday Lighting",
        "image": "images/pin-03-snowflake-projector.jpg",
        "headline": "SNOWFALL ON YOUR WALLS",
    },
    {
        "num": 4,
        "name": "1000W Electric Gooseneck Kettle with Temperature Control",
        "category": "Kitchen gadgets",
        "niche": "Home café / pour-over coffee",
        "why": "Pinterest Shopping Trends highlighted coffee makers and espresso machines as a top rising shopping category. Pinterest's 2026 Hobbies Trend Report also documented a home-café wave, with coffee brewing aesthetic searches up strongly.",
        "trend_keyword": "coffee brewing aesthetic / gooseneck kettle / coffee makers",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Trends shopping categories recently listed coffee makers and espresso machines among the leading month-over-month shopping movers (reported around +95% MoM on trends.pinterest.com snapshots). Pinterest Newsroom, 25 August 2026, Hobbies Trend Report: 'coffee brewing aesthetic' +160% as people build at-home cafe setups. Better Homes & Gardens also shopped gooseneck kettles against Pinterest's Cool Blue / home-cafe mood. Sources: https://trends.pinterest.com/ and https://newsroom.pinterest.com/news/2026-pinterest-hobbies-trend-report/",
        "why_pinterest_buy": "Home-cafe pins sell the ritual. A gooseneck kettle is the hero object in those photos and a realistic upgrade gift.",
        "link": "https://www.aliexpress.com/item/3256809532982323.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Electric Gooseneck Kettle with Temperature Control for Pour Over Coffee at Home",
        "desc": """Pinterest home-cafe boards are not only about pretty lattes. People are shopping the brewing setup, and a gooseneck kettle is the piece that makes pour-over look and feel intentional. This electric stainless model is built for a slow, controlled pour, with temperature control that helps tea and coffee taste more consistent. It photographs beautifully on a marble counter and makes a strong holiday or housewarming gift for anyone trying to skip another coffee-shop run. Confirm voltage and plug type for the USA, UK, Canada, or Australia before you order. No miracle claims, just a useful kettle for the coffee-brewing aesthetic you keep saving. Open the listing to check capacity and display features. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Coffee Station",
        "tag2": "Kitchen Gadgets",
        "image": "images/pin-04-gooseneck-kettle.jpg",
        "headline": "CAFE POUR AT HOME",
    },
    {
        "num": 5,
        "name": "7-Piece Stainless Steel Kitchen Knife Set with Block",
        "category": "Kitchen tools",
        "niche": "Kitchen knives",
        "why": "Kitchen knives appeared as a leading Pinterest Shopping Trends category, which is a direct shopping-intent signal rather than a purely inspirational search.",
        "trend_keyword": "kitchen knives / knife set with block",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Trends shopping snapshot listed kitchen knives among the top product categories by month-over-month shopping movement (about +66% MoM in the publicly indexed trends.pinterest.com shopping table). December is also a peak gifting window for kitchen tools. Source: https://trends.pinterest.com/",
        "why_pinterest_buy": "Knife-set pins work as both kitchen styling and practical gift guides. A block set is an easy 'one-and-done' present with clear utility.",
        "link": "https://www.aliexpress.com/item/3256812588308691.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Stainless Steel Kitchen Knife Set with Storage Block for Home Cooking Gifts",
        "desc": """Kitchen knives are one of the product categories Pinterest shoppers are actively browsing, especially as people build gift lists and reset their cooking spaces for winter hosting. A matched stainless set in a storage block looks tidy on the counter and replaces the random dull knives most home cooks are still using. This is a practical present for a first apartment, a newly organised kitchen, or anyone who cooks Sunday lunch. We are not claiming restaurant-grade steel or miracle sharpness; check blade steel, handle feel, and reviews on the listing. Confirm the piece count and block style, then shop if it fits your kitchen. Useful in the USA, UK, Canada, and Australia as a straightforward cooking gift. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Kitchen Organization",
        "tag2": "Home Cooking",
        "image": "images/pin-05-kitchen-knife-set.jpg",
        "headline": "SHARP. SIMPLE. READY.",
    },
    {
        "num": 6,
        "name": "Icy Blue Gradient Crystal Wine Goblets",
        "category": "Dining / Entertaining",
        "niche": "Stemware",
        "why": "Stemware is a current Pinterest Shopping Trends riser, and Pinterest Predicts 2026 Cool Blue gives colored glass a fashion-home crossover.",
        "trend_keyword": "stemware / icy blue / blue drinks aesthetic",
        "trend_status": "Rising + Emerging aesthetic",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Trends shopping snapshot listed stemware among top movers (about +65% MoM). Pinterest Predicts 2026 Cool Blue cites icy blue +50% and blue drinks aesthetic +55% (Pinterest internal English-language search, Sept 2024–Aug 2025 vs prior year). BHG shopped colored glass against that report. Sources: https://trends.pinterest.com/ , https://business.pinterest.com/pinterest-predicts/ , https://www.bhg.com/pinterest-home-trend-predictions-2026-11867782",
        "why_pinterest_buy": "Colored goblets style a tablescape instantly and read as a hostess gift. Cool blue is a 2026 Pinterest color story, not a random glassware pick.",
        "link": "https://www.aliexpress.com/item/3256808441169191.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Icy Blue Wine Goblets for Cool Blue Tablescapes and Holiday Hosting",
        "desc": """Stemware is having a shopping moment on Pinterest, and icy blue glass is the 2026 color story sitting underneath it. These gradient goblets turn a simple table into a Cool Blue tablescape: winter dinners, New Year drinks, or a Friday night that feels styled without a full tablescape budget. They are a hostess gift that photographs well and still gets used. We will not invent lead-free lab claims; read the listing for glass type, set size, and packing notes before you order to the USA, UK, Canada, or Australia. If you have been saving blue cocktail and glacier-aesthetic pins, this is the shoppable version. Open the product page to choose the colourway. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Tablescapes",
        "tag2": "Home Entertaining",
        "image": "images/pin-06-blue-stemware.jpg",
        "headline": "COOL BLUE HOSTING",
    },
    {
        "num": 7,
        "name": "Round Water Hyacinth Woven Placemats",
        "category": "Dining / Home decor",
        "niche": "Placemats",
        "why": "Placemats are a current Pinterest Shopping Trends category. Natural woven textures also sit inside Afrohemian and farmhouse table-styling boards.",
        "trend_keyword": "placemats / woven placemats / farmhouse table setting",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Trends shopping snapshot listed placemats among top product categories (about +59% MoM). Pinterest holiday coverage also highlighted more personal, hands-on table settings. Natural fiber tabletop pieces overlap Afrohemian decor interest (handwoven baskets and natural fiber textures in Pinterest Predicts 2026). Sources: https://trends.pinterest.com/ and https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/",
        "why_pinterest_buy": "A round woven mat is a one-item tablescape upgrade. It shows texture in pin photos and is an affordable hostess gift.",
        "link": "https://www.aliexpress.com/item/3256810021286111.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Round Woven Rattan Placemats for Farmhouse and Boho Dining Tables",
        "desc": """Placemats are a Pinterest shopping category with real click interest, because they change a table without a full dinnerware refresh. These round water-hyacinth mats add the woven texture showing up on farmhouse, boho, and natural-fiber dining boards. Layer a ceramic plate, a cloth napkin, and candlelight and the table looks styled for winter hosting or a weekend brunch. They also make a low-stress housewarming gift. Natural fiber can vary slightly in colour; that is part of the look, so review the listing photos and size before you buy. Ships as a shoppable find for the USA, UK, Canada, and Australia. Save this pin for your table-styling board, then open the product link. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Dining Room Decor",
        "tag2": "Tablescapes",
        "image": "images/pin-07-woven-placemats.jpg",
        "headline": "WOVEN TABLE TEXTURE",
    },
    {
        "num": 8,
        "name": "Pleated Fabric Lampshade for Table and Floor Lamps",
        "category": "Home lighting",
        "niche": "Lamp shades",
        "why": "Lamp shades are a Pinterest Shopping Trends riser, and Pinterest Predicts Laced Up specifically calls out scalloped and fabric shades as a 2026 interiors detail.",
        "trend_keyword": "lamp shades / scalloped lampshade / pleated lampshade",
        "trend_status": "Rising + Emerging (Laced Up)",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Trends shopping snapshot listed lamp shades among top movers (about +49% MoM). Glassette's Pinterest Predicts 2026 interiors recap and BHG's shopping edit both highlighted scalloped/pleated fabric shades under Laced Up. Predicts also lists pendant lamp +40% under Neo Deco. Sources: https://trends.pinterest.com/ , https://www.glassette.com/us/discover/the-culture-drop/pinterest-predicts-2026 , https://www.bhg.com/pinterest-home-trend-predictions-2026-11867782",
        "why_pinterest_buy": "Swapping a shade is a micro-makeover. Pinterest Spring 2026 already showed people shopping small, personal home updates rather than full renovations.",
        "link": "https://www.aliexpress.com/item/3256813261178674.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Pleated Fabric Lampshade for a Soft Bedroom Light and Micro Makeover",
        "desc": """Lamp shades are on Pinterest shopping lists because they change a room faster than a new lamp. A cream pleated shade softens bedside light, hides a tired basic drum, and fits the Laced Up, slightly vintage mood people are saving for bedrooms and reading corners. Check the fitting (E27/E14 or harp size) against your existing base before you order, and measure diameter so it is not oversized. This is a styling buy, not a wiring project. It suits renters and anyone doing a winter micro-makeover in the USA, UK, Canada, or Australia. If your boards are full of warm lamps and scalloped shades, tap through to the listing. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Bedroom Decor",
        "tag2": "Lighting Ideas",
        "image": "images/pin-08-pleated-lampshade.jpg",
        "headline": "SOFT LIGHT UPGRADE",
    },
    {
        "num": 9,
        "name": "INBIKE Waterproof Touchscreen Winter Gloves",
        "category": "Fashion accessories",
        "niche": "Gloves and mittens",
        "why": "Gloves and mittens are a live Pinterest Shopping Trends category heading into winter, with obvious seasonal utility in all four target markets.",
        "trend_keyword": "gloves & mittens / touchscreen winter gloves",
        "trend_status": "Seasonal + Rising",
        "markets": "USA, UK, Canada, Australia (southern winter travel / alpine)",
        "trend_evidence": "Pinterest Trends shopping snapshot listed gloves and mittens among top product categories (about +56% MoM). This aligns with winter apparel shopping and commuting needs in the USA, UK, and Canada in December. Source: https://trends.pinterest.com/",
        "why_pinterest_buy": "Touchscreen winter gloves solve a daily irritation and photograph clearly as a gift. Strong practical-click intent, not just outfit inspiration.",
        "link": "https://www.aliexpress.com/item/3256805898301872.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Waterproof Touchscreen Winter Gloves for Commuting, Walking, and Cold Travel",
        "desc": """Gloves and mittens are a Pinterest shopping category right now because winter is here and people still need their phones outside. These waterproof thermal gloves add a touchscreen fingertip so you can text, navigate, or pay without taking them off. That is a useful everyday gift for commuters, dog walkers, and travellers packing for a cold city. We are not promising arctic expedition performance; read the listing for insulation, sizing, and water resistance, and check reviews from buyers in similar climates. A practical winter accessory for the USA, UK, Canada, and anyone in Australia heading to snow. Save the pin, then open the product page for size notes. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Winter Fashion",
        "tag2": "Travel Accessories",
        "image": "images/pin-09-touchscreen-gloves.jpg",
        "headline": "WARM. STILL SCROLL.",
    },
    {
        "num": 10,
        "name": "4L Visual Window Compact Air Fryer",
        "category": "Kitchen gadgets",
        "niche": "Air fryer",
        "why": "Air fryers are one of the clearest rising kitchen products in 2026 search demand, with a December peak that matches holiday gifting.",
        "trend_keyword": "air fryer",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Trendosaur US product trends through September 2026: air fryer Rising, about 14.7 million annual searches, December peak, +60% versus the same months last year. Source: https://www.trendosaur.co/trends/",
        "why_pinterest_buy": "Air-fryer recipe pins are a huge Pinterest food vertical. The appliance is the shoppable object behind those recipes and a frequent holiday gift.",
        "link": "https://www.aliexpress.com/item/3256812989129639.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Compact 4L Air Fryer with Viewing Window for Easy Weeknight Cooking",
        "desc": """Air fryer interest is still rising into December, and Pinterest cooks keep saving recipes that need a compact countertop oven. A 4L visual-window model lets you watch food crisp without opening the basket, which is the feature people look for in kitchen gadget pins. It is a gift with everyday use: roasted vegetables, leftovers, and Friday fries with less mess than a pan of oil. Confirm voltage, plug, capacity, and included accessories on the listing, and measure your counter. No health-miracle claims, just a popular kitchen appliance for homes in the USA, UK, Canada, and Australia. If your boards are full of air-fryer dinners, tap through to compare this model. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Kitchen Gadgets",
        "tag2": "Healthy Cooking",
        "image": "images/pin-10-air-fryer.jpg",
        "headline": "CRISP WITHOUT THE OIL",
    },
    {
        "num": 11,
        "name": "Chunky Knit Tassel Throw Blanket",
        "category": "Home textiles",
        "niche": "Throw blankets",
        "why": "Throw blankets have a December search peak and are a core cozy-home pin object. Pinterest holiday and Cool Blue edits both shop knit throws.",
        "trend_keyword": "throw blanket / cozy christmas / knit throw",
        "trend_status": "Popular / Seasonal peak",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Trendosaur: throw blanket Steady, about 1.57 million US searches a year, December peak. Pinterest December 2026 rising terms include cozy Christmas wallpaper and DIY Christmas room decor. BHG shopped a decorative knit throw against Pinterest Predicts Cool Blue. Sources: https://www.trendosaur.co/trends/ , https://madetospark.com/pinterest-trends , https://www.bhg.com/pinterest-home-trend-predictions-2026-11867782",
        "why_pinterest_buy": "A draped knit throw is one of the most saved home images on Pinterest. It is also a straightforward winter gift.",
        "link": "https://www.aliexpress.com/item/3256806715424244.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Chunky Knit Throw Blanket with Tassels for Cozy Sofa Styling",
        "desc": """Throw blankets peak in December because people are styling sofas for winter and shopping cozy gifts. A khaki chunky knit with tassels gives you the textured layer that shows up on almost every Pinterest living-room board: drape it, fold it, photograph it, live in it. It is a useful present for a new home, a reading nook, or a guest room reset. Check size, fibre content, and colour on the listing, because knit throws can look different in warm versus cool light. A simple comfort buy for the USA, UK, Canada, and Australia. Save this pin for your cozy-home board and open the product link when you are ready. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Cozy Living Room",
        "tag2": "Home Textiles",
        "image": "images/pin-11-knit-throw.jpg",
        "headline": "COZY LAYER, INSTANTLY",
    },
    {
        "num": 12,
        "name": "Christmas Coquette Bow Press-On Nails",
        "category": "Beauty accessories",
        "niche": "Holiday press-on nails",
        "why": "Holiday nail art is exploding on Pinterest this season, including Christmas coquette nails and gingerbread/classy December nails.",
        "trend_keyword": "Christmas coquette nails / gingerbread nails pink / classy december nails",
        "trend_status": "Seasonal + Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Newsroom holiday shopping story (12 Nov 2026): searches for Christmas coquette nails up 969% year over year. Made to Spark Pinterest Trends API (US, 2 Dec 2026): gingerbread nails pink about 100x vs November; classy December nails about 91x. Google Canada holiday research also noted press-on nails among beauty searches gaining interest. Sources: https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/ , https://madetospark.com/pinterest-trends , https://blog.google/intl/en-ca/products/supporting-businesses/what-canadians-are-searching-on-google-this-holiday-season/",
        "why_pinterest_buy": "Nail pins are highly saveable and productised. Press-ons let someone recreate a trending holiday manicure without a salon booking.",
        "link": "https://www.aliexpress.com/item/3256813511140677.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Christmas Coquette Press On Nails with Bows for Holiday Manicure Ideas",
        "desc": """Christmas coquette nails are one of the beauty searches exploding on Pinterest this holiday season, and press-ons are how a lot of people actually wear the look. This handmade-style set uses bows, glitter, snowflakes, and candy details you can apply at home for a party, photos, or a week of festive outfits. It is a small gift that still feels considered. Wear time varies with prep and glue, so follow the listing instructions and do not expect salon acrylic durability. A pretty, low-commitment beauty buy for the USA, UK, Canada, and Australia. If you have been saving holiday nail art, open the product page to check shape and length. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Holiday Nails",
        "tag2": "Press On Nails",
        "image": "images/pin-12-holiday-nails.jpg",
        "headline": "HOLIDAY NAILS IN MINUTES",
    },
    {
        "num": 13,
        "name": "Lymphatic Contour Face Brush and Gua Sha Set",
        "category": "Beauty accessories",
        "niche": "Facial wellness tools",
        "why": "Facial sculpting tools had a breakout gifting year. Google Holiday 100 called out lymphatic sculpting face brushes specifically.",
        "trend_keyword": "lymphatic sculpting face brush / facial massage / gua sha",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Google Holiday 100 (9 Nov 2026): search interest in 'lymphatic sculpting face brush' spiked about 400%. This is a verified shopping-intent gift trend, and it maps to Pinterest beauty boards around at-home spa, facial massage, and morning routines. Source: https://blog.google/products-and-platforms/products/shopping/holiday-100-gift-guide-2026/",
        "why_pinterest_buy": "Spa-at-home pins convert because the tool is visible, giftable, and used in short routines people already save.",
        "link": "https://www.aliexpress.com/item/3256812252218006.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Lymphatic Face Sculpting Brush for an At Home Facial Massage Ritual",
        "desc": """Facial wellness tools had a breakout year in holiday search, and the lymphatic sculpting brush is the specific product people have been looking up. This contour brush and gua sha set is for a short at-home massage ritual: glide, lift, and photograph the tray, not a medical treatment. We do not claim fat loss, permanent sculpting, or clinical results. It is a giftable spa accessory for anyone building a bathroom shelf that looks like a Pinterest routine. Check material, bristle type, and what is included in the listing. A beauty find for shoppers in the USA, UK, Canada, and Australia. Save it for your self-care board and open the link if you want the tool, not another serum. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Skincare Tools",
        "tag2": "Self Care Routine",
        "image": "images/pin-13-face-sculpt-brush.jpg",
        "headline": "AT-HOME SCULPT RITUAL",
    },
    {
        "num": 14,
        "name": "4-Piece Compression Packing Cubes Travel Set",
        "category": "Travel accessories",
        "niche": "Carry-on organization",
        "why": "Pinterest organization aesthetics remain high-intent, and packing-cube content is a staple of travel boards. Holiday and New Year trips plus January reset energy keep this shoppable.",
        "trend_keyword": "packing cubes / travel organizer / laundry room organisation small space (adjacent organization intent)",
        "trend_status": "Popular + organization-adjacent rising interest",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Spring Trend Report 2026 documented strong organization intent: laundry room organisation small space +390%, fridge organisation aesthetic +375%, cleaning-as-self-care routines. Packing cubes are the travel version of that same satisfying-organization behavior and remain a heavily saved Pinterest travel product. Source: https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/",
        "why_pinterest_buy": "Packing pins are tutorials that end in a product click. Cubes are inexpensive, photogenic, and useful immediately.",
        "link": "https://www.aliexpress.com/item/3256812212905427.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Compression Packing Cubes for Carry On Luggage and Weekend Travel",
        "desc": """Pinterest travellers keep saving packing videos because organisation feels like a fresh start, and compression cubes are the product those videos actually use. A four-piece set separates outfits, compresses bulk, and makes a carry-on look intentional instead of chaotic. Useful for holiday trips, January city breaks, and anyone who lives out of a suitcase some weeks. Zippers and fabric quality vary by seller, so read recent reviews and check sizes against your bag. A practical travel gift for the USA, UK, Canada, and Australia. If your travel board is full of neatly packed cubes, this is the shoppable version. Open the listing for colours and dimensions. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Travel Tips",
        "tag2": "Packing Cubes",
        "image": "images/pin-14-packing-cubes.jpg",
        "headline": "PACK SMALLER. TRAVEL EASIER.",
    },
    {
        "num": 15,
        "name": "Chunky Gold Open Cuff Bracelet Set",
        "category": "Fashion accessories",
        "niche": "Statement gold jewelry",
        "why": "Pinterest Predicts 2026 Glamoratti explicitly names gold cuffs as part of a chunkier, bolder jewelry shift.",
        "trend_keyword": "gold cuff / maximalist accessories / Glamoratti",
        "trend_status": "Emerging (Pinterest Predicts 2026)",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Glamoratti: gold cuff +50%, chunky belt +65%, maximalist accessories +105% (Pinterest internal English-language search, Sept 2024–Aug 2025 vs prior year). Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
        "why_pinterest_buy": "A wide gold cuff is the single accessory that makes an outfit look styled in a pin. High gift potential for holiday and New Year outfits.",
        "link": "https://www.aliexpress.com/item/3256809110530798.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Chunky Gold Cuff Bracelet for Maximalist Holiday Outfits and Everyday Glam",
        "desc": """Pinterest Predicts 2026 put gold cuffs on the map as jewelry gets chunkier and more decorative. An open wide cuff is the fastest way to add that Glamoratti look to a black sweater, a blazer, or a New Year outfit without buying a full jewelry wardrobe. Stainless gold-tone pieces are also easy to gift because they photograph as luxury even at an accessible price. This is plated fashion jewelry, not solid gold, so treat it as a style piece and check metal details on the listing. A trend-led accessory for shoppers in the USA, UK, Canada, and Australia. Save it to your jewelry board and open the product link to see the set. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Gold Jewelry",
        "tag2": "Statement Accessories",
        "image": "images/pin-15-gold-cuff.jpg",
        "headline": "CHUNKY GOLD, ON TREND",
    },
    {
        "num": 16,
        "name": "Candy-Color Translucent Jelly iPhone Case",
        "category": "Phone and tech accessories",
        "niche": "Jelly / gummy phone cases",
        "why": "Pinterest Predicts 2026 Gimme Gummy calls out bendy, tactile, candy-like accessories, including phone cases.",
        "trend_keyword": "gummy bears aesthetic / jelly candy aesthetic / candy phone case",
        "trend_status": "Emerging (Pinterest Predicts 2026)",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Gimme Gummy: gummy bears aesthetic +50%, jelly candy aesthetic +100%, jelly blush +130%; the report specifically mentions bendy phone cases as part of the tactile trend. Laced Up also notes phone cases going crochet/doily, showing cases are a 2026 accessory canvas. Source: https://business.pinterest.com/pinterest-predicts/",
        "why_pinterest_buy": "Phone cases are impulse clicks with huge visual variety. A candy jelly case matches a documented 2026 Pinterest aesthetic.",
        "link": "https://www.aliexpress.com/item/3256813297437167.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Candy Color Jelly iPhone Case for Soft Gummy Phone Aesthetics",
        "desc": """Pinterest Predicts 2026 is full-on gummy: bendy, candy-colored, tactile objects, and phone cases are part of that story. A translucent jelly case gives your phone the soft candy look showing up on beauty and tech accessory boards without adding cartoon clutter. Choose a colour, confirm your exact iPhone model on the listing, and expect fashion-case protection rather than heavy-duty armor. It is an easy stocking stuffer and a personal upgrade people actually use every day. For shoppers in the USA, UK, Canada, and Australia who have been saving jelly and gummy-aesthetic pins. Open the product page for model fit. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Phone Cases",
        "tag2": "Cute Tech Accessories",
        "image": "images/pin-16-jelly-phone-case.jpg",
        "headline": "CANDY-SOFT PROTECTION",
    },
    {
        "num": 17,
        "name": "Jinhao Rose Gold Calligraphy Fountain Pen",
        "category": "Lifestyle / Gifts",
        "niche": "Poetcore stationery",
        "why": "Pinterest Predicts 2026 Poetcore and Pen Pals both point to fountain pens, handwritten letters, and snail-mail gifting.",
        "trend_keyword": "the poet aesthetic / fountain pen / snail mail gifts",
        "trend_status": "Emerging (Pinterest Predicts 2026)",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Poetcore: the poet aesthetic +175%, poet core +75%. Pen Pals: snail mail gifts +110%, cute stamps +105%, handwritten letters +45%. The Poetcore write-up specifically says 'don't forget the fountain pen.' Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "why_pinterest_buy": "Stationery pins are highly aesthetic and giftable. A fountain pen is the hero object of Poetcore desks.",
        "link": "https://www.aliexpress.com/item/3256801956487060.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Rose Gold Fountain Pen for Poetcore Journals and Handwritten Letters",
        "desc": """Pinterest Predicts 2026 gave Poetcore a fountain pen on purpose. People are saving desks with ink, letters, and slow handwriting, and this rose-gold calligraphy pen is a shoppable entry into that mood. Use it for journal pages, gift notes, or the snail-mail revival sitting next to Poetcore on the same trend report. It is a thoughtful small gift for writers, students, and anyone tired of typing every message. Nib feel is personal, so read the listing for nib type and whether ink is included. A stationery find for the USA, UK, Canada, and Australia. Save it to your desk-aesthetic board and tap through to the product. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Stationery",
        "tag2": "Journaling",
        "image": "images/pin-17-fountain-pen.jpg",
        "headline": "WRITE LIKE A POET",
    },
    {
        "num": 18,
        "name": "Handmade Seagrass Storage Basket with Handles",
        "category": "Storage and organization",
        "niche": "Natural fiber storage",
        "why": "Afrohemian decor is a 2026 Pinterest Predicts home trend, and organization searches remain high-intent on Pinterest.",
        "trend_keyword": "afrobohemian home decor / rattan / woven storage basket",
        "trend_status": "Emerging (Pinterest Predicts 2026) + organization intent",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Afrohemian Decor: afrobohemian home decor +220%, rattan accent chair +50%; the report describes handwoven baskets and natural fiber textures. Pinterest Spring 2026 also showed organization searches such as laundry room organisation small space +390%. Sources: https://business.pinterest.com/pinterest-predicts/ and https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/",
        "why_pinterest_buy": "A striped seagrass basket is both storage and decor. It is the object that makes 'organized home' pins look finished.",
        "link": "https://www.aliexpress.com/item/3256813217661895.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Handmade Seagrass Storage Basket with Handles for Living Room Organization",
        "desc": """Pinterest home boards are moving toward natural fiber, handwoven texture, and storage that still looks styled. This seagrass basket with handles holds throws, toys, or bathroom towels while adding the Afrohemian and organic-modern look people are saving. It is a January-reset product you can gift now and use all year. Handmade weave can vary, so treat it as a natural material piece and confirm size on the listing. A storage find for homes in the USA, UK, Canada, and Australia. If you pin rattan chairs, woven trays, and tidy living rooms, this is the basket that belongs in those photos. Open the product page for dimensions. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Home Organization",
        "tag2": "Boho Decor",
        "image": "images/pin-18-rattan-basket.jpg",
        "headline": "RATTAN STORAGE, STYLED",
    },
    {
        "num": 19,
        "name": "Vintage Crystal Pearl Flower Brooch",
        "category": "Fashion accessories",
        "niche": "Brooches / heirloom jewelry",
        "why": "Pinterest Predicts 2026 Brooched is one of the clearest accessory forecasts: brooch aesthetic, heirloom jewelry, and decorative pins on coats and lamps.",
        "trend_keyword": "brooch aesthetic / heirloom jewelry / brooch for men suit",
        "trend_status": "Emerging (Pinterest Predicts 2026)",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Pinterest Predicts 2026 Brooched: brooch aesthetic +110%, brooch for men suit +90%, heirloom jewelry +45%, maximalist accessories +105%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "why_pinterest_buy": "A crystal flower brooch is the literal product of the Brooched trend. It styles coats, knitwear, bags, and gift wrap.",
        "link": "https://www.aliexpress.com/item/3256806647875967.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Vintage Crystal Pearl Flower Brooch for Coats, Knitwear, and Heirloom Style",
        "desc": """Pinterest Predicts 2026 says brooches are back, not as costume kitsch but as heirloom-looking punctuation on coats, knits, and even interiors. This crystal and pearl flower pin is the kind of piece that turns a plain wool coat into an outfit. Pin it on a lapel, a scarf, a tote, or a wrapped gift. It is fashion jewelry with glass or crystal stones, so buy it for the look and check the clasp style on the listing. A distinctive gift for the USA, UK, Canada, and Australia, especially for someone who already wears vintage-inspired layers. Save it to your accessories board and open the product link. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Vintage Jewelry",
        "tag2": "Coat Accessories",
        "image": "images/pin-19-crystal-brooch.jpg",
        "headline": "HEIRLOOM SPARKLE, TODAY",
    },
    {
        "num": 20,
        "name": "Plush Donut Calming Pet Bed",
        "category": "Pet products",
        "niche": "Winter pet beds",
        "why": "Dog sweaters and warm pet bedding are seasonal winter searches, and Pinterest has active heated/self-warming cat bed idea clusters as temperatures drop.",
        "trend_keyword": "self warming cat bed / donut dog bed / dog sweater (seasonal adjacent)",
        "trend_status": "Seasonal / Popular",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Trendosaur pet trends: dog sweater Seasonal with November peak and about 1.14 million US searches a year, showing winter pet-comfort shopping. Pinterest maintains active idea clusters such as heated cat bed indoor (https://www.pinterest.com/ideas/heated-cat-bed-indoor/959069471994/). A plush donut nest is the shoppable, photogenic version of that comfort search without electrical claims.",
        "why_pinterest_buy": "Pet pins with an animal in the product convert. A donut bed is a winter comfort gift with a clear photo hook.",
        "link": "https://www.aliexpress.com/item/3256808220063418.html",
        "affiliate": "Not generated. NON-AFFILIATE LINK.",
        "title": "Plush Donut Cat Bed for Winter Nesting and Calming Pet Sleep",
        "desc": """Winter pet comfort is a seasonal Pinterest search, from cozy cat nests to warm dog beds that look as good as they feel. This plush donut bed gives cats and smaller dogs a raised rim to curl into, which is the nesting photo that performs on pet boards. It is a self-warming-style cushion through plush, not an electric heater, so there are no wiring claims. Measure your pet and read the size chart. A giftable pet product for homes in the USA, UK, Canada, and Australia. If you save calming pet-bed ideas, open the listing to pick a diameter and colour. This pin contains a shopping link; we may earn a commission if you buy, at no extra cost to you.""",
        "tag1": "Cat Beds",
        "tag2": "Pet Accessories",
        "image": "images/pin-20-donut-pet-bed.jpg",
        "headline": "A NEST THEY'LL CLAIM",
    },
]


def main() -> None:
    for pin in PINS:
        pin["desc"] = fit800(pin["desc"])
        pin["desc_len"] = len(pin["desc"])
        if pin["desc_len"] != 800:
            raise SystemExit(f"Pin {pin['num']} description is {pin['desc_len']} chars")

    md = []
    md.append("# Craftorar — 20 Pinterest Affiliate Pin Packages")
    md.append("")
    md.append("**Brand:** Craftorar  ")
    md.append("**Date compiled:** 8 December 2026  ")
    md.append("**Markets:** USA, United Kingdom, Canada, Australia  ")
    md.append("**Affiliate status:** AliExpress affiliate links were **not** generated. Every product URL below is a **NON-AFFILIATE** direct listing captured from live AliExpress search cards on 8 December 2026. Item pages themselves are captcha-gated from this environment, so titles and social proof come from search-result cards plus independently indexed product titles. Re-open each URL in your browser before publishing.")
    md.append("")
    md.append("## How these 20 were chosen")
    md.append("")
    md.append("- **14 products (70%)** map to verified current/rising Pinterest Shopping Trends, Pinterest Trends API seasonal spikes (Dec 2026), Pinterest Newsroom holiday/hobbies reports, or documented product-search risers.")
    md.append("- **6 products (30%)** map to Pinterest Predicts 2026 emerging shopping aesthetics with cited search-growth keywords (Glamoratti, Gimme Gummy, Poetcore, Afrohemian, Brooched) plus one seasonal pet-comfort product.")
    md.append("- No fabricated ranking percentages. Where a figure is cited, the source is named.")
    md.append("- Pin images are individual 1000×1500 (2:3) JPEGs in `images/`.")
    md.append("")
    md.append("## Sources")
    md.append("")
    md.append("- Pinterest Trends: https://trends.pinterest.com/")
    md.append("- Pinterest Predicts 2026: https://business.pinterest.com/pinterest-predicts/ and https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/")
    md.append("- Pinterest Predicts newsroom: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/")
    md.append("- Pinterest holiday shopping: https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/")
    md.append("- Pinterest Hobbies Trend Report 2026: https://newsroom.pinterest.com/news/2026-pinterest-hobbies-trend-report/")
    md.append("- Pinterest Spring Trend Report 2026: https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/")
    md.append("- Made to Spark Pinterest Trends December 2026 (US Trends API, 2 Dec 2026): https://madetospark.com/pinterest-trends")
    md.append("- Trendosaur product trends: https://www.trendosaur.co/trends/")
    md.append("- Google Holiday 100: https://blog.google/products-and-platforms/products/shopping/holiday-100-gift-guide-2026/")
    md.append("- Google Canada holiday searches: https://blog.google/intl/en-ca/products/supporting-businesses/what-canadians-are-searching-on-google-this-holiday-season/")
    md.append("")

    for pin in PINS:
        n = pin["num"]
        md.append(f"## PIN #{n}")
        md.append("")
        md.append(f"**PRODUCT NAME:** {pin['name']}")
        md.append("")
        md.append(f"**PRODUCT CATEGORY:** {pin['category']}")
        md.append("")
        md.append(f"**WHY THIS PRODUCT:** {pin['why']}")
        md.append("")
        md.append(f"**PINTEREST TREND EVIDENCE:**")
        md.append(f"- Keyword: {pin['trend_keyword']}")
        md.append(f"- Status: {pin['trend_status']}")
        md.append(f"- Target market: {pin['markets']}")
        md.append(f"- Evidence: {pin['trend_evidence']}")
        md.append(f"- Why Pinterest users may buy: {pin['why_pinterest_buy']}")
        md.append("")
        md.append(f"**ALIEXPRESS PRODUCT LINK:** {pin['link']}")
        md.append("")
        md.append(f"**AFFILIATE LINK:** {pin['affiliate']}")
        md.append("")
        md.append(f"**PINTEREST SEO TITLE:** {pin['title']}")
        md.append("")
        md.append("**PINTEREST DESCRIPTION:**")
        md.append("")
        md.append(pin["desc"])
        md.append("")
        md.append(f"**DESCRIPTION CHARACTER COUNT:** ({pin['desc_len']}/800)")
        md.append("")
        md.append(f"**TOPIC TAG 1:** {pin['tag1']}")
        md.append("")
        md.append(f"**TOPIC TAG 2:** {pin['tag2']}")
        md.append("")
        md.append(f"**FINAL PIN IMAGE:** `{pin['image']}` — headline on image: {pin['headline']}")
        md.append("")
        md.append(f"![{pin['name']}]({pin['image']})")
        md.append("")
        md.append("---")
        md.append("")

    (ROOT / "PIN_PACKAGES.md").write_text("\n".join(md), encoding="utf-8")
    print("Wrote PIN_PACKAGES.md")
    for pin in PINS:
        print(f"PIN {pin['num']:02d} desc={pin['desc_len']}")


if __name__ == "__main__":
    main()
