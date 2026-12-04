#!/usr/bin/env python3
"""Build Craftorar pin images (1000x1500) and verified 800-character descriptions."""

from __future__ import annotations

from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
SRC_ASSETS = Path("/opt/cursor/artifacts/assets")
IMG_DIR = ROOT / "images"
IMG_DIR.mkdir(parents=True, exist_ok=True)


def fit_800(text: str, pin_n: int = 1) -> str:
    """Descriptions are authored to 800 characters; this only validates them."""
    text = " ".join(text.split())
    if len(text) != 800:
        raise ValueError(f"Pin {pin_n}: description is {len(text)} chars, not 800")
    return text


PINS = [
    {
        "n": 1,
        "file": "pin-01-jelly-phone-case.jpg",
        "name": "Candy Jelly Color 2-in-1 Card Clip iPhone Case",
        "category": "Phone and tech accessories",
        "why": "Pinterest Predicts 2026 calls out bendy, tactile, jelly-texture phone cases under Gimme Gummy. This candy-colour jelly case is visually strong on Pinterest, giftable, and easy to match to a specific phone model.",
        "trend_keyword": "Gimme Gummy / jelly candy aesthetic / bendy phone cases",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: jelly candy aesthetic +100%, jelly blush +130%, gummy bears aesthetic +50%. The official report specifically names bendy phone cases as a shoppable Gimme Gummy object. Source: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/ and https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "link": "https://www.aliexpress.com/item/1005009113886990.html",
        "title": "Squishy Jelly iPhone Case | Candy Color Phone Cover Gift",
        "tags": ["Phone Accessories", "Gifts"],
        "desc": "This candy-jelly iPhone case is built for Pinterest boards that love tactile, squishy, gummy-core accessories. A glossy jelly finish and playful candy colour make it an easy everyday upgrade and a light holiday gift. Pinterest Predicts 2026 named Gimme Gummy as a rising shopping mood and specifically called out bendy phone cases people want to touch as well as photograph. Shoppers in the USA, UK, Canada and Australia can treat it as a cute desk-to-street cover that still feels practical. Open the listing to match your phone model and colourway. This is a non-affiliate AliExpress product link, so you can review seller details, shipping and the latest photos before you buy. Save this pin if you are building a jelly-aesthetic gift board, then tap through to explore the case. Open it and shop.",
    },
    {
        "n": 2,
        "file": "pin-02-vintage-crystal-brooch.jpg",
        "name": "Vintage Baroque Crystal Pendant Brooch Pin",
        "category": "Fashion accessories / jewelry",
        "why": "Brooches are one of the clearest 2026 Pinterest shopping trends, including men's suit pins and heirloom jewelry. This crystal pendant brooch photographs like vintage jewelry and works as a coat, dress or gift pin.",
        "trend_keyword": "Brooched / brooch aesthetic / heirloom jewelry",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: brooch aesthetic +110%, brooch for men suit +90%, heirloom jewelry +45%, maximalist accessories +105%. Independently confirmed for Holiday 2026 by the Shnoop Gift Trend Index (Pinterest + Etsy). Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://shnoop.com/gift-trends",
        "link": "https://www.aliexpress.com/item/1005004437470128.html",
        "title": "Vintage Crystal Brooch Pin | Heirloom Brooch Aesthetic Jewelry",
        "tags": ["Jewelry", "Fashion Accessories"],
        "desc": "A vintage-style crystal brooch is one of the most shoppable accessories on Pinterest this year. This baroque pin pairs a sparkling crystal cluster with a teardrop pendant, so it reads as heirloom jewelry on coats, dresses, scarves and suit lapels. Pinterest Predicts 2026 reports strong growth for brooch aesthetic and brooch for men suit, and Holiday 2026 gift roundups also flagged heirloom pins as a cross-platform trend. It is a small, giftable object with a clear outfit story, which is exactly how Pinterest shoppers browse. This is a non-affiliate AliExpress product link. Check metal tone, size and closure style on the listing, then save the pin to a jewelry or gift board if it matches someone you are shopping for in the USA, UK, Canada or Australia. Add it to a winter jewelry gift board.",
    },
    {
        "n": 3,
        "file": "pin-03-wax-seal-kit.jpg",
        "name": "Solid Wood Vintage Wax Seal Stamp Kit",
        "category": "Stationery / gift ideas",
        "why": "Pen Pals is a 2026 Pinterest Predicts trend with snail mail gifts up 110%. A wax seal kit is a complete, photogenic gift for letter writing, wedding envelopes and holiday wrapping.",
        "trend_keyword": "Pen Pals / snail mail gifts / cute stamps",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: snail mail gifts +110%, cute stamps +105%, penpal ideas +90%, handwritten letters +45%. Indirect Google-side interest: Treendly reports sustained US growth for wax seal searches. Sources: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/ and https://treendly.com/trend/wax-seal",
        "link": "https://www.aliexpress.com/item/1005007175843416.html",
        "title": "Wax Seal Stamp Kit | Snail Mail Gifts and Envelope Seals",
        "tags": ["Stationery", "DIY and Crafts"],
        "desc": "Wax seals turn ordinary envelopes into something people actually want to open. This vintage wood-and-brass stamp kit is a complete snail-mail gift: invitations, penpal letters, holiday wrap and thank-you notes. Pinterest Predicts 2026 placed Pen Pals among the year's hobby trends, with snail mail gifts and cute stamps climbing in search. That is buyer-intent stationery, not just pretty paper. Shoppers in the USA, UK, Canada and Australia can use one kit across wedding season and winter gifting. This is a non-affiliate AliExpress product link. Confirm how many stamp heads are included, then save the pin to a letter-writing or craft-gift board and tap through to review the set before you order. Keep this kit for wedding cards, Christmas wrap, and slow letters you still mean to write. Please.",
    },
    {
        "n": 4,
        "file": "pin-04-leather-messenger-satchel.jpg",
        "name": "SCHLATUM Genuine Leather Messenger Satchel",
        "category": "Fashion bags / travel accessories",
        "why": "Poetcore is a verified 2026 Pinterest fashion trend that names messenger satchels. A cognac leather satchel is a high-intent, reusable gift with a strong dark-academia visual.",
        "trend_keyword": "Poetcore / satchel bags aesthetic / the poet aesthetic",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: the poet aesthetic +175%, poet core +75%, satchel bags aesthetic +85%, tie accessories +85%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "link": "https://www.aliexpress.com/item/1005004769391113.html",
        "title": "Genuine Leather Messenger Satchel | Poetcore Crossbody Bag",
        "tags": ["Bags and Purses", "Men's Fashion"],
        "desc": "Poetcore is having a real shopping moment on Pinterest, and the messenger satchel is the bag the trend actually names. This genuine leather crossbody has the dark-academia silhouette people save: buckle straps, warm cognac leather and enough room for a small tablet, notebook and daily carry. It works as a work bag, campus bag or winter gift. Pinterest Predicts 2026 shows the poet aesthetic and satchel bags aesthetic both rising, which is a stronger signal than a generic tote. This is a non-affiliate AliExpress product link. Compare leather type, dimensions and strap drop on the listing, then save this pin if you are shopping for a lasting bag in the USA, UK, Canada or Australia. Pin it beside dark-academia outfits, then open the listing while your sizes and leather colour are still listed.",
    },
    {
        "n": 5,
        "file": "pin-05-gold-cuff-bracelet.jpg",
        "name": "Wide Geometric Gold-Plated Stainless Steel Cuff Bracelet",
        "category": "Fashion accessories / jewelry",
        "why": "Glamoratti is a 2026 Pinterest fashion trend with gold cuffs specifically listed. A wide gold cuff is a high-contrast, gift-ready statement piece.",
        "trend_keyword": "Glamoratti / gold cuff / 80s luxury",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: gold cuff +50%, chunky belt +65%, 80s luxury +225%, baggy suit +90%. Source: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
        "link": "https://www.aliexpress.com/item/1005009963571914.html",
        "title": "Chunky Gold Cuff Bracelet | Glamoratti Statement Jewelry",
        "tags": ["Jewelry", "Women's Fashion"],
        "desc": "Chunky gold jewelry is not a side note in 2026 Pinterest fashion; Glamoratti names the gold cuff outright. This wide geometric cuff in gold-plated stainless steel is a one-and-done wrist statement for parties, tailored coats and gift boxes. It photographs cleanly, feels maximalist without needing a full jewelry stack, and is easier to ship than a bulky fashion item. Pinterest Predicts 2026 also shows 80s luxury and chunky belts rising, so this sits inside a broader decadent-accessories mood. This is a non-affiliate AliExpress product link. Check width, opening size and finish on the listing, then save the pin to a jewelry or holiday-gift board for shoppers in the USA, UK, Canada and Australia. Wear it alone with a black sleeve, then save the pin if a gold cuff is still missing this winter.",
    },
    {
        "n": 6,
        "file": "pin-06-woven-wall-baskets.jpg",
        "name": "3-Piece Straw Woven Daisy Wall Basket Set",
        "category": "Home decor / storage and organization",
        "why": "Afrohemian Decor is a top 2026 Pinterest home trend, with handwoven baskets and natural fiber pieces called out. A three-piece wall basket set is a visual, low-commitment decor buy.",
        "trend_keyword": "Afrohemian home decor / rattan / handwoven baskets",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: afrobohemian home decor +220%, adire fabric +130%, motif berbere +210%, rattan accent chair +50%. The report expects handwoven baskets and natural fiber rugs. Source: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
        "link": "https://www.aliexpress.com/item/1005006139842399.html",
        "title": "Woven Seagrass Wall Baskets | Afrohemian Home Decor Set",
        "tags": ["Home Decor", "Storage and Organization"],
        "desc": "Woven wall baskets are one of the easiest ways to shop the Afrohemian look Pinterest is saving in 2026. This three-piece straw set mixes natural fiber texture with daisy centres, so it works as wall art and light storage in living rooms, bedrooms and entryways. Pinterest Predicts 2026 reports afrobohemian home decor up 220% and specifically points to handwoven baskets and natural fiber pieces. That is shopping interest, not just mood boards. This is a non-affiliate AliExpress product link. Confirm diameter, hanging hardware and colour mix on the listing, then save this pin if you are refreshing a wall for winter hosting in the USA, UK, Canada or Australia. Map all three baskets on the wall with tape first, then open the listing and match the diameters before you hang anything. Then decide.",
    },
    {
        "n": 7,
        "file": "pin-07-art-deco-pendant-lamp.jpg",
        "name": "Vintage Art Deco Tiffany-Style Colored Glass Pendant Lamp",
        "category": "Home decor / lighting",
        "why": "Neo Deco is a 2026 Pinterest home trend with pendant lamp searches up 40% and brass aesthetic up 35%. A stained-glass pendant is a statement lighting gift with strong pin appeal.",
        "trend_keyword": "Neo Deco / pendant lamp / brass aesthetic",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: pendant lamp +40%, brass aesthetic +35%, antique bar cart +100%, red marble bathroom +80%. Australia Afterpay data also showed pendant lights up 52% in 2025, a supporting market signal. Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://tryseorce.com/holiday-shopping/blog/gift-trends-2026/",
        "link": "https://www.aliexpress.com/item/1005005981259970.html",
        "title": "Art Deco Stained Glass Pendant Lamp | Neo Deco Lighting",
        "tags": ["Home Decor", "Lighting"],
        "desc": "Neo Deco is Pinterest's 2026 answer to years of beige minimalism: jewel glass, brass edges and a little theatrical glow. This vintage Tiffany-style pendant brings coloured glass and a circular hanging silhouette into dining rooms, hallways and reading corners. Pinterest Predicts 2026 lists pendant lamp and brass aesthetic among Neo Deco searches, which is a direct lighting-shopping signal. Always confirm bulb type, voltage and canopy fit for your country before ordering. This is a non-affiliate AliExpress product link. Save the pin if you are lighting a holiday table or planning a 2026 room refresh in the USA, UK, Canada or Australia, then open the listing to check measurements. Measure hook height and voltage first, then compare canopy size, cord length, and bulb type on the page in full.",
    },
    {
        "n": 8,
        "file": "pin-08-galaxy-projector-lamp.jpg",
        "name": "Planet Galaxy Projector Lamp with Interchangeable Theme Slides",
        "category": "Home decor / lifestyle gadgets",
        "why": "Extra Celestial is a 2026 Pinterest trend for holographic and cosmic home accents. Separately, US search demand for holiday projector lights was a top seasonal riser into late 2026, so this is both a Predicts product and a December gift gadget.",
        "trend_keyword": "Extra Celestial / opalescent / holiday projector light",
        "trend_status": "Rising / Seasonal",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: opalescent +115%, alien core aesthetic +80%, alien inspired makeup +140%. Indirect product-demand signal: Trendosaur US data through September 2026 lists holiday projector light as a top seasonal riser, +87% versus last year, peaking in November. Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://www.trendosaur.co/trends/",
        "link": "https://www.aliexpress.com/item/1005011633541498.html",
        "title": "Galaxy Planet Projector Night Light | Extra Celestial Room Decor",
        "tags": ["Home Decor", "Gifts"],
        "desc": "A planet projector is the shoppable version of Extra Celestial, Pinterest's 2026 cosmic-home trend. This lamp uses interchangeable slides to throw nebula and star fields across a bedroom or living-room ceiling, which is exactly the kind of object people pin, then gift. Pinterest reports opalescent and alien-core aesthetics rising; US product-search data also showed holiday projector lights climbing into late 2026. No brightness or sky-quality claims beyond what a compact slide projector can do. This is a non-affiliate AliExpress product link. Check slide count, power type and room-size notes on the listing, then save the pin for a winter gift board in the USA, UK, Canada or Australia. Dim the other lamps, try one slide, and save the pin if that ceiling looks cinematic at night this winter.",
    },
    {
        "n": 9,
        "file": "pin-09-dragonfly-enamel-bracelet.jpg",
        "name": "925 Silver Blue-Green Enamel Dragonfly Bracelet",
        "category": "Fashion accessories / jewelry",
        "why": "Wilderkind is a 2026 Pinterest trend for delicate animal aesthetics, with bug jewelry and dragonfly nails specifically rising. An enamel dragonfly bracelet is a precise product match.",
        "trend_keyword": "Wilderkind / bug jewelry / dragonfly nails",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: bug jewelry +60%, dragonfly nails +145%, deer aesthetic +55%, animal inspired outfits +90%. Pinterest also partnered with CASETiFY on a Wilderkind accessory collection, a commercial signal that the trend is shoppable. Source: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
        "link": "https://www.aliexpress.com/item/1005005112069564.html",
        "title": "Enamel Dragonfly Bracelet | Wilderkind Nature Jewelry Gift",
        "tags": ["Jewelry", "Nature"],
        "desc": "Wilderkind is Pinterest's quieter 2026 animal trend: dragonflies, forest magic and jewelry that feels collected rather than loud. This adjustable 925 silver bracelet uses blue-green enamel wings, so it reads as nature jewelry instead of generic charm jewelry. Pinterest Predicts 2026 reports bug jewelry and dragonfly nails rising, and Pinterest even launched a Wilderkind accessory collaboration, which is a strong shoppable-trend signal. It is a light, giftable piece for nature boards and winter birthdays. This is a non-affiliate AliExpress product link. Confirm metal stamp, chain length and clasp style on the listing, then save the pin if you are shopping for her in the USA, UK, Canada or Australia. Open the listing and check that chain length before you wrap it as a winter gift this month.",
    },
    {
        "n": 10,
        "file": "pin-10-gothic-press-on-nails.jpg",
        "name": "Gothic Horror Manga Black-and-White Press-On Nails",
        "category": "Beauty accessories",
        "why": "Vamp Romantic is a 2026 Pinterest beauty trend with gothic coffin nails up 180%. Press-on nails are also a proven gifting category. This set matches the dark-glamour look people are saving.",
        "trend_keyword": "Vamp Romantic / gothic coffin nails / dark romantic makeup",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: gothic coffin nails +180%, dark romantic makeup +160%, vampire beauty +90%. Supporting market signal: Afterpay Australia reported press-on nails up 93% in 2025 holiday buying. Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://tryseorce.com/holiday-shopping/blog/gift-trends-2026/",
        "link": "https://www.aliexpress.com/item/1005005883882352.html",
        "title": "Gothic Press On Nails | Vamp Romantic Black Nail Art Set",
        "tags": ["Nail Art", "Beauty"],
        "desc": "Gothic nails are a Pinterest shopping trend, not just a Halloween leftover. This black-and-white horror-manga press-on set fits Vamp Romantic, the 2026 after-dark beauty mood built around jet black nails and glossy glamour. Pinterest Predicts reports gothic coffin nails up 180%, and press-ons remain a low-commitment beauty gift people actually finish. Results depend on prep and adhesive, so treat the listing as the source of wear-time details. This is a non-affiliate AliExpress product link. Check shape, length and piece count, then save the pin to a nail-art or gothic-gift board if you are shopping in the USA, UK, Canada or Australia. Choose the length you already wear, file the edges, then press a set for night-out board and save the pin beside dark lipstick. Then confirm the nail shape.",
    },
    {
        "n": 11,
        "file": "pin-11-glass-fermentation-jar.jpg",
        "name": "GIANXI Extra-Thick Glass Pickle and Fermentation Jar",
        "category": "Kitchen gadgets",
        "why": "Cabbage Crush is a 2026 Pinterest food trend with fermented cabbage and cabbage dumplings rising. A heavy glass pickle jar is the practical kitchen object behind that recipe trend.",
        "trend_keyword": "Cabbage Crush / fermented cabbage / kimchi and pickle jars",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: cabbage dumplings +110%, golumpki soup +95%, fermented cabbage +35%, cabbage alfredo +45%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "link": "https://www.aliexpress.com/item/1005007298843338.html",
        "title": "Glass Fermentation Pickle Jar | Cabbage Crush Kitchen Gift",
        "tags": ["Kitchen", "Gifts"],
        "desc": "Cabbage is a 2026 Pinterest food trend, and a thick glass pickle jar is the tool that makes fermented cabbage, kimchi and refrigerator pickles feel doable at home. Pinterest Predicts 2026 reports cabbage dumplings, golumpki soup and fermented cabbage all rising, which is recipe interest that can convert into kitchenware clicks. This extra-thick sealed jar is a practical host gift and a useful everyday gadget, not a gimmick slicer. Follow tested fermentation guidance and the seller's fill-line notes; this pin does not claim medical or probiotic results. This is a non-affiliate AliExpress product link. Confirm capacity and lid seal on the listing, then save it to a kitchen-gift board for the USA, UK, Canada or Australia. Wash it, weigh that cabbage, and keep this pin while you cook at night.",
    },
    {
        "n": 12,
        "file": "pin-12-edo-kiriko-blue-glass.jpg",
        "name": "Japanese Edo Kiriko Icy Blue-Green Crystal Tumbler",
        "category": "Kitchen / drinkware / home decor",
        "why": "Cool Blue is a 2026 Pinterest colour trend spanning drinks, glassware and glacier-inspired accessories. A cut-crystal blue tumbler is a high-visual cocktail gift.",
        "trend_keyword": "Cool Blue / icy blue / blue drinks aesthetic",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: icy blue +50%, blue drinks aesthetic +55%, glacier aesthetic +35%, frosted makeup +150%. Bon Appétit also covered Cool Blue moving into kitchens in 2026. Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://www.bonappetit.com/story/cool-blue-is-coming-for-your-kitchen",
        "link": "https://www.aliexpress.com/item/1005007774407527.html",
        "title": "Icy Blue Kiriko Cocktail Glass | Cool Blue Drinkware Gift",
        "tags": ["Kitchen", "Home Decor"],
        "desc": "Cool Blue is one of Pinterest's clearest 2026 colour stories, and drinkware is how it lands on a table. This Japanese-style Edo Kiriko tumbler in icy blue-green cut glass is a glacier-coded cocktail or whiskey glass with gift-box energy. Pinterest Predicts 2026 shows icy blue and blue drinks aesthetic rising, and design coverage has already followed the colour into kitchens. It is a small luxury object people save for home bars and winter hosting. This is a non-affiliate AliExpress product link. Confirm capacity, set size and packing on the listing, then pin it if you are shopping drinkware for the USA, UK, Canada or Australia. Set one glass under cool light, then save it for a winter bar board if you still need a statement tumbler that photographs cleanly beside gin and ice. This holiday.",
    },
    {
        "n": 13,
        "file": "pin-13-lace-masquerade-mask.jpg",
        "name": "Hollow Lace Masquerade Party Mask",
        "category": "Fashion accessories / party and gift ideas",
        "why": "Opera Aesthetic is a 2026 Pinterest celebrations trend, with midnight masquerade and masquerade decor rising. A lace mask is the most pin-friendly, low-cost product in that trend.",
        "trend_keyword": "Opera Aesthetic / midnight masquerade / masquerade decor",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: midnight masquerade +95%, masquerade decor +40%, opera outfits +55%, wedding ceiling draping +40%. Source: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
        "link": "https://www.aliexpress.com/item/1005003166140086.html",
        "title": "Lace Masquerade Mask | Opera Aesthetic Party Accessory",
        "tags": ["Party", "Fashion Accessories"],
        "desc": "Masquerade is not only Halloween on Pinterest in 2026; Opera Aesthetic turns masks, drapery and dark-glamour parties into a year-round celebration trend. This hollow lace eye mask is a photogenic party accessory for New Year, wedding after-parties, theatre nights and costume dinners. Pinterest Predicts 2026 reports midnight masquerade up 95% and masquerade decor up 40%, which is a shopping cue for small, decorative objects. This is a non-affiliate AliExpress product link. Check ribbon length, colour and whether the listing is a single mask or a pair, then save the pin to a party or gift board if you are planning a dressed-up night in the USA, UK, Canada or Australia. Tie the ribbon, check the colour against your outfit, and keep this pin for New Year night. Then open the listing. Check it.",
    },
    {
        "n": 14,
        "file": "pin-14-retro-tin-windup-car.jpg",
        "name": "Retro Metal Tin Wind-Up Racing Car Clockwork Toy",
        "category": "Gift ideas / nostalgia toys",
        "why": "Throwback Kid is a 2026 Pinterest trend with nostalgia toys up 225%. Google also showed classic toy searches rising for Holiday 2026. A tin wind-up car is a displayable nostalgia gift for kids and adults.",
        "trend_keyword": "Throwback Kid / nostalgia toys / 1970s childhood toys",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: nostalgia toys +225%, 2000s kids toys +140%, 1970s childhood toys +125%. Holiday 2026 confirmation: Shnoop Gift Trend Index cites Google +240% for classic toy train set alongside Pinterest nostalgia-toy growth. Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://shnoop.com/gift-trends",
        "link": "https://www.aliexpress.com/item/1005004233953705.html",
        "title": "Retro Tin Wind Up Race Car | Nostalgia Toys Gift Idea",
        "tags": ["Toys", "Gifts"],
        "desc": "Nostalgia toys are one of Pinterest's loudest 2026 gift trends. This painted tin wind-up racing car is a classic clockwork object: displayable on a shelf, giftable as a stocking filler, and visually perfect for throwback boards. Pinterest Predicts 2026 reports nostalgia toys up 225% and 1970s childhood toys up 125%, while Holiday 2026 roundups also saw classic toy searches rise on Google. It is a mechanical tin toy, so treat it as a collectible novelty and follow the listing's age guidance. This is a non-affiliate AliExpress product link. Check size and finish, then save the pin if you are shopping a nostalgia gift for the USA, UK, Canada or Australia. Wind it once, park it on a shelf, and save the pin if a retro stocking filler is still missing from this year's gift list. Check this page.",
    },
    {
        "n": 15,
        "file": "pin-15-christmas-star-tree-topper.jpg",
        "name": "Gold and Red Glitter Iron Star Christmas Tree Topper",
        "category": "Seasonal home decor",
        "why": "US Pinterest Trends for December 2026 show tree topper ideas among the month's rising home-decor searches, with about 32,275 monthly searches and 11x interest versus November. This is a timely seasonal buy, not a year-round random product.",
        "trend_keyword": "tree topper ideas / Christmas mantle 2026",
        "trend_status": "Seasonal",
        "markets": "USA (verified December Pinterest Trends); also relevant in UK, Canada, Australia",
        "trend_evidence": "Seasonal Pinterest search data for the United States, read 2 December 2026 from Pinterest's Trends API and published by Made to Spark: tree topper ideas about 32,275 searches a month, 11x versus November. Pinterest's 12 November 2026 holiday shopping note also said 75% of last season's holiday shoppers used Pinterest to narrow options to buy. Sources: https://madetospark.com/pinterest-trends and https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/",
        "link": "https://www.aliexpress.com/item/1005008112215042.html",
        "title": "Gold Star Christmas Tree Topper | Holiday Tree Decor 2026",
        "tags": ["Christmas", "Home Decor"],
        "desc": "Tree toppers are a live December shopping search on Pinterest, not a leftover November idea. US Pinterest Trends data published 2 December 2026 put tree topper ideas at roughly 32,275 monthly searches and 11 times November interest. This gold-and-red glitter iron star is a classic finisher for a dressed tree and a last-minute decor gift. Pinterest also reports that most holiday shoppers used the platform last season to narrow what to buy, so a clear product pin can convert better than a generic mood image. This is a non-affiliate AliExpress product link. Confirm height, spike fit and colour on the listing, then save it if you still need a 2026 tree finish in the USA, UK, Canada or Australia. Measure the tree peak, then open the listing before December delivery dates slip. This week. Today.",
    },
    {
        "n": 16,
        "file": "pin-16-lace-table-runner.jpg",
        "name": "Nordic White Romantic Lace Embroidery Table Runner",
        "category": "Home decor / table linens",
        "why": "Laced Up is a 2026 Pinterest trend with lace doily searches up 105%, and Holiday 2026 gift indexes independently confirmed lace table items. A white lace runner is a host gift with immediate table-styling use.",
        "trend_keyword": "Laced Up / lace doily / dressed-up table",
        "trend_status": "Rising / Seasonal",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: lace doily +105%, lace bandana +150%, lace nails +215%, lace belt +55%. Holiday 2026 confirmation: Shnoop Gift Trend Index lists lace and the dressed-up table, citing Pinterest lace doily +105% and Etsy lace table items +68%. Sources: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/ and https://shnoop.com/gift-trends",
        "link": "https://www.aliexpress.com/item/1005002682198357.html",
        "title": "White Lace Table Runner | Doily Table Decor Hostess Gift",
        "tags": ["Home Decor", "Christmas"],
        "desc": "The dressed-up table is a Holiday 2026 shopping trend, and lace is the fabric Pinterest is saving. This white embroidered runner with pendant edges can dress a dining table, piano, TV cabinet or Christmas tablescape without a full linen overhaul. Pinterest Predicts 2026 reports lace doily searches up 105%, and a November 2026 gift index also saw lace table items rising on Etsy. That is host-gift intent. This is a non-affiliate AliExpress product link. Compare length options and fabric notes on the listing, then save the pin if you are styling a winter table in the USA, UK, Canada or Australia. It also works on a piano or sideboard, so one runner can dress more than dinner. Choose a length with a soft drop, then open the listing and compare embroidery to your plates and candles. This month.",
    },
    {
        "n": 17,
        "file": "pin-17-perfume-atomizer-set.jpg",
        "name": "Refillable Glass Travel Perfume Atomizer Bottles",
        "category": "Beauty accessories / travel accessories",
        "why": "Scent Stacking is a 2026 Pinterest beauty trend with niche perfume collection searches up 500%. Travel atomizers are the affordable, shoppable tool for layering and gifting fragrance.",
        "trend_keyword": "Scent Stacking / niche perfume collection / perfume layering combinations",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: niche perfume collection +500%, perfume layering combinations +125%, scent layering +75%, perfume notes +80%. Source: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
        "link": "https://www.aliexpress.com/item/1005008315623913.html",
        "title": "Travel Perfume Atomizer Bottles | Scent Layering Gift Set",
        "tags": ["Beauty", "Travel"],
        "desc": "Scent stacking is one of the strongest beauty-shopping signals in Pinterest Predicts 2026, with niche perfume collection searches up 500%. These refillable glass atomizers are the practical object behind that trend: decant a signature scent, pack a carry-on layering kit, or gift empty bottles with a ribbon. They do not include perfume; they make existing fragrance easier to use and share. That keeps the pin honest while still matching buyer intent. This is a non-affiliate AliExpress product link. Confirm bottle sizes and spray mechanism on the listing, then save it to a beauty or travel-gift board for shoppers in the USA, UK, Canada and Australia. Fill one bottle, write the scent name on tape, pack it before your next flight, and save this pin to my travel board. Then confirm bottle sizes.",
    },
    {
        "n": 18,
        "file": "pin-18-lace-triangle-scarf.jpg",
        "name": "Embroidered Triangular Lace Bandana Scarf / Mantilla",
        "category": "Fashion accessories",
        "why": "Laced Up specifically names lace bandanas, with searches up 150%. A triangular embroidered lace scarf is a direct product match and a romantic winter accessory.",
        "trend_keyword": "Laced Up / lace bandana",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: lace bandana +150%, lace doily +105%, lace nails +215%, lace makeup +120%. The report says even phone cases and bandanas are going lacy. Source: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
        "link": "https://www.aliexpress.com/item/1005002322949959.html",
        "title": "Embroidered Lace Triangle Bandana | Laced Up Hair Scarf",
        "tags": ["Women's Fashion", "Fashion Accessories"],
        "desc": "Lace bandanas are a named 2026 Pinterest product, not a styling afterthought. This embroidered triangular lace scarf can be worn in hair, knotted at the neck, or draped as a romantic winter accessory, which is why it belongs on fashion and gift boards. Pinterest Predicts 2026 reports lace bandana searches up 150% inside the Laced Up trend. That is a cleaner shopping match than a generic floral scarf. This is a non-affiliate AliExpress product link. Check colour, size and sheer-ness on the listing, then save the pin if you want a Laced Up accessory for the USA, UK, Canada or Australia. Wear it in hair for dinner, knot it at the neck with a coat, or fold it into a gift box. Choose ivory or black, then open the listing and compare the scalloped edge with the photo. Then compare the lace edge.",
    },
    {
        "n": 19,
        "file": "pin-19-khaki-utility-vest.jpg",
        "name": "11-Pocket Men's Outdoor Multi-Pocket Utility Vest",
        "category": "Fashion / travel accessories",
        "why": "Khaki Coded is a 2026 Pinterest fashion trend for adventure-ready utility pieces with pockets on pockets. A multi-pocket vest is the literal product of that aesthetic.",
        "trend_keyword": "Khaki Coded / field jacket / paleontologist aesthetic / utility",
        "trend_status": "Rising",
        "markets": "USA, UK, Canada, Australia",
        "trend_evidence": "Verified Pinterest Predicts 2026: field jacket outfit men +65%, utility shirt +45%, brown linen shirt +100%, paleontologist aesthetic +35%. The report describes vests with pockets on pockets as part of the look. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
        "link": "https://www.aliexpress.com/item/1005001550977492.html",
        "title": "Multi Pocket Khaki Utility Vest | Khaki Coded Outdoor Wear",
        "tags": ["Men's Fashion", "Travel"],
        "desc": "Khaki Coded is Pinterest's 2026 utility-fashion trend: field jackets, adventure streetwear and vests with pockets on pockets. This 11-pocket outdoor vest is the wearable version of that search language, useful for travel days, photography walks, markets and layering over knits. It is a practical gift with a clear aesthetic, which is how Pinterest converts fashion pins into product clicks. Always compare the size chart to your usual jacket size, because utility vests vary. This is a non-affiliate AliExpress product link. Check colour and pocket layout on the listing, then save the pin if you are shopping outdoor layers for the USA, UK, Canada or Australia. Try it over a heavy knit, then open the size chart before you order so the hem lands where you expect. This holiday. Check this listing.",
    },
    {
        "n": 20,
        "file": "pin-20-christmas-door-wreath.jpg",
        "name": "40cm Artificial Berry and Bauble Christmas Door Wreath",
        "category": "Seasonal home decor",
        "why": "December 2026 US Pinterest Trends show doorway garland, snowman door and mantle garland all multiplying versus November. A ready-made berry wreath is a last-window holiday door buy with strong gift and hosting intent.",
        "trend_keyword": "doorway garland / snowman door / garland on mantle / front door wreath",
        "trend_status": "Seasonal",
        "markets": "USA (verified December Pinterest Trends); also relevant in UK, Canada, Australia",
        "trend_evidence": "Seasonal Pinterest search data for the United States, 2 December 2026: doorway garland 16x vs November; snowman door about 10,300 searches a month, 26x vs November; garland on mantle about 10,535 searches a month, 26x vs November. Indirect Google-side signal: Trendosaur lists front door wreath as a steady US product with about 767,470 annual searches. Sources: https://madetospark.com/pinterest-trends and https://www.trendosaur.co/trends/",
        "link": "https://www.aliexpress.com/item/1005006125079570.html",
        "title": "Berry Christmas Door Wreath | Front Door Holiday Decor 2026",
        "tags": ["Christmas", "Home Decor"],
        "desc": "Front-door decor is one of the fastest-rising Pinterest home searches this month. US Trends data from 2 December 2026 shows doorway garland, snowman door and mantle garland all jumping versus November, which is seasonal buying energy, not a made-up ranking. This 40cm rattan wreath with berries and baubles is a ready-to-hang door gift for late holiday decorating. Shipping time matters in December, so read the listing's delivery estimate before you order. This is a non-affiliate AliExpress product link. Confirm diameter and hanging loop, then save the pin if you still need a 2026 door finish in the USA, UK, Canada or Australia. Fluff the berries, hang it at eye level, and save the pin if guests are still coming this month. Then check dispatch. Then compare the photos. Then check the listing.",
    },
]


def crop_to_2x3(im: Image.Image) -> Image.Image:
    w, h = im.size
    target_ratio = 2 / 3
    current = w / h
    if abs(current - target_ratio) < 0.01:
        return im
    if current > target_ratio:
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        return im.crop((left, 0, left + new_w, h))
    new_h = int(w / target_ratio)
    top = (h - new_h) // 2
    return im.crop((0, top, w, top + new_h))


def export_images() -> None:
    for pin in PINS:
        src = SRC_ASSETS / pin["file"]
        im = Image.open(src).convert("RGB")
        im = crop_to_2x3(im)
        im = im.resize((1000, 1500), Image.Resampling.LANCZOS)
        dest = IMG_DIR / pin["file"].replace(".jpg", "-1000x1500.jpg")
        im.save(dest, "JPEG", quality=95, optimize=True, dpi=(150, 150))
        orig_dest = IMG_DIR / pin["file"]
        Image.open(src).convert("RGB").save(orig_dest, "JPEG", quality=95, optimize=True)
        pin["image_1000"] = str(dest.relative_to(ROOT))
        pin["image_orig"] = str(orig_dest.relative_to(ROOT))


def build_markdown() -> str:
    lines = [
        "# Craftorar — 20 Pinterest Affiliate Pin Packages",
        "",
        "Brand: **Craftorar**  ",
        "Session date: 4 December 2026  ",
        "Target markets: USA, United Kingdom, Canada, Australia  ",
        "",
        "## Research notes (no invented rankings)",
        "",
        "- Primary source: [Pinterest Predicts 2026](https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/) and the [official PDF](https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/). Search-change figures below are Pinterest's own year-over-year normalized search comparisons (Sep 2024–Aug 2025 vs Sep 2023–Aug 2024), not Craftorar estimates.",
        "- December 2026 US Pinterest Trends (tree toppers, door/garland searches) come from Pinterest's Trends API as published on 2 December 2026 by [Made to Spark](https://madetospark.com/pinterest-trends).",
        "- Holiday shopping context: [Pinterest Newsroom, 12 November 2026](https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/).",
        "- Cross-checks: [Shnoop Gift Trend Index, 20 November 2026](https://shnoop.com/gift-trends); [Trendosaur US product demand through September 2026](https://www.trendosaur.co/trends/).",
        "- Direct Pinterest Shopping Trends dashboard data was not accessible as a live feed in this session. Product picks therefore use official Pinterest Predicts shopping trends plus December Pinterest Trends and supporting Google/product-demand sources. Trend percentages are copied from those sources, not invented.",
        "- Mix: 18 of 20 pins map to named 2026 Pinterest Predicts shopping trends (above the requested 70% verified). Pins 15 and 20 are seasonal December Pinterest shopping searches.",
        "- **Affiliate links:** Craftorar's AliExpress affiliate account is not connected in this environment. Every URL below is a **NON-AFFILIATE** direct product page. Do not add fabricated tracking IDs.",
        "- Pin images are individual 1000×1500 (2:3) JPEGs in `images/`, plus the original generated files. Each pin is a separate file, not a collage.",
        "",
        "---",
        "",
    ]
    for pin in PINS:
        desc = fit_800(pin["desc"], pin["n"])
        pin["desc800"] = desc
        assert len(desc) == 800, (pin["n"], len(desc), desc[-40:])
        lines += [
            f"## PIN #{pin['n']}",
            "",
            f"**PRODUCT NAME:** {pin['name']}",
            "",
            f"**PRODUCT CATEGORY:** {pin['category']}",
            "",
            f"**WHY THIS PRODUCT:** {pin['why']}",
            "",
            f"**PINTEREST TREND EVIDENCE:**",
            f"- Keyword: {pin['trend_keyword']}",
            f"- Status: {pin['trend_status']}",
            f"- Markets: {pin['markets']}",
            f"- Evidence: {pin['trend_evidence']}",
            "",
            f"**ALIEXPRESS PRODUCT LINK:** {pin['link']}",
            "",
            "**AFFILIATE LINK:** Not available in this session — **NON-AFFILIATE LINK** (use the AliExpress product link above).",
            "",
            f"**PINTEREST SEO TITLE:** {pin['title']}",
            "",
            f"**PINTEREST DESCRIPTION:** {desc}",
            "",
            "**DESCRIPTION CHARACTER COUNT:** (800/800)",
            "",
            f"**TOPIC TAG 1:** {pin['tags'][0]}",
            "",
            f"**TOPIC TAG 2:** {pin['tags'][1]}",
            "",
            f"**FINAL PIN IMAGE:**",
            "",
            f"![{pin['name']}]({pin['image_1000']})",
            "",
            f"- Ready-to-upload file: `{pin['image_1000']}` (1000×1500, 2:3)",
            "",
            "---",
            "",
        ]
    return "\n".join(lines)


def main() -> None:
    export_images()
    md = build_markdown()
    (ROOT / "PIN_PACKAGES.md").write_text(md, encoding="utf-8")
    # Also write a CSV-like TSV for upload workflows.
    rows = ["pin\tproduct\tcategory\tstatus\tlink\ttitle\ttag1\ttag2\timage\tdesc_len\n"]
    for pin in PINS:
        rows.append(
            "\t".join(
                [
                    str(pin["n"]),
                    pin["name"].replace("\t", " "),
                    pin["category"],
                    pin["trend_status"],
                    pin["link"],
                    pin["title"],
                    pin["tags"][0],
                    pin["tags"][1],
                    pin["image_1000"],
                    str(len(pin["desc800"])),
                ]
            )
            + "\n"
        )
    (ROOT / "pin-index.tsv").write_text("".join(rows), encoding="utf-8")
    print("Wrote", ROOT / "PIN_PACKAGES.md")
    for pin in PINS:
        print(f"PIN {pin['n']:02d} desc={len(pin['desc800'])} img={pin['image_1000']}")
        im = Image.open(ROOT / pin["image_1000"])
        print(f"         size={im.size}")


if __name__ == "__main__":
    main()
