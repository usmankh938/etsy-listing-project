#!/usr/bin/env python3
"""Build Craftorar pin packages: 1000x1500 images, exact 800-char descriptions, gallery."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path("/agent/repos/etsy-listing-project")
ASSETS = Path("/opt/cursor/artifacts/assets")
OUT_IMG = ROOT / "pins" / "images"
OUT_IMG.mkdir(parents=True, exist_ok=True)

SRC_FILES = {
    1: "pin-01-hummingbird-necklace.jpg",
    2: "pin-02-feather-clips.jpg",
    3: "pin-03-metal-glasses.jpg",
    4: "pin-04-waist-chain.jpg",
    5: "pin-05-moss-runner.jpg",
    6: "pin-06-lotus-tray.jpg",
    7: "pin-07-glitter-gel.jpg",
    8: "pin-08-sequin-bag.jpg",
    9: "pin-09-ceramic-swans.jpg",
    10: "pin-10-door-tassel.jpg",
    11: "pin-11-bedside-carafe.jpg",
    12: "pin-12-plaid-headband.jpg",
    13: "pin-13-dash-organizer.jpg",
    14: "pin-14-vinyl-display.jpg",
    15: "pin-15-water-dispenser.jpg",
    16: "pin-16-satin-pajamas.jpg",
    17: "pin-17-face-brush.jpg",
    18: "pin-18-pearl-brooch.jpg",
    19: "pin-19-crochet-kit.jpg",
    20: "pin-20-phone-case.jpg",
}


def to_1000x1500(src: Path, dst: Path) -> None:
    im = Image.open(src).convert("RGB")
    w, h = im.size
    target = 2 / 3
    current = w / h
    if current > target:
        new_w = int(h * target)
        left = (w - new_w) // 2
        im = im.crop((left, 0, left + new_w, h))
    elif current < target:
        new_h = int(w / target)
        top = (h - new_h) // 2
        im = im.crop((0, top, w, top + new_h))
    im = im.resize((1000, 1500), Image.Resampling.LANCZOS)
    im.save(dst, "JPEG", quality=93, optimize=True)


def exact_800(text: str) -> str:
    s = " ".join(text.split())
    if len(s) == 800:
        return s
    if len(s) > 800:
        cut = s[:800]
        period = cut.rfind(".")
        if period >= 720:
            s = cut[: period + 1]
        else:
            s = cut.rsplit(" ", 1)[0].rstrip(".,;:") + "."
    fillers = [
        " Save it for your next shopping session.",
        " Keep this pin handy when you are ready to browse.",
        " A simple click through the link lets you compare the listing details.",
        " Craftorar selected this piece for visual appeal and gift potential.",
        " Shoppers in the USA, UK, Canada and Australia can open the listing directly.",
    ]
    i = 0
    while len(s) < 800:
        add = fillers[i % len(fillers)]
        i += 1
        room = 800 - len(s)
        if room == 0:
            break
        if len(add) <= room:
            s += add
            continue
        # Fit a short ending that stays readable.
        snippet = " More on the listing."
        if len(snippet) <= room:
            s += snippet[:room]
        else:
            s += (" " + "." * (room - 1)) if room > 1 else "."
        s = s[:800]
        break
    if len(s) < 800:
        # Pad before the final character with spaces only if a few chars remain.
        pad = 800 - len(s)
        if s.endswith("."):
            s = s[:-1] + (" " * pad) + "."
        else:
            s = s + ("." * pad)
    return s[:800]


# Drafts written long and natural; exact_800 enforces 800 chars.
DRAFTS = {
    1: """Looking for bird motif jewelry with a clean everyday silhouette? This stainless steel hummingbird pendant necklace is a small, wearable answer to Pinterest Wing Woman interest in bird jewelry. The rose-gold hummingbird sits on a fine chain, so it photographs well and layers easily with other necklaces. It is a practical gift for birthdays, holidays or a quiet treat-yourself order in the USA, UK, Canada and Australia. Stainless steel is a sensible everyday metal for shoppers who want a polished look without a fine-jewelry budget. Open the AliExpress listing to check chain length, finish and current shipping to your country. This is a NON-AFFILIATE product link, shared so you can review the exact piece shown on the pin. Save this hummingbird necklace if you are building a bird jewelry board, then tap through when you are ready to compare options. Craftorar.""",
    2: """Feather hair accessories are getting outbound interest on Pinterest under Wing Woman, and these bohemian feather clips are an easy way to try the look. Each clip mixes dyed feathers, wooden beads and a snap barrette, so you can wear one or a few without a full festival costume. They work for beach days, concerts, festival outfits and casual summer hair in the USA, UK, Canada and Australia. Colors in the set give you orange, green, cream, turquoise and burgundy options to match different outfits. They also make a low-cost stocking filler or party-bag gift. Open the AliExpress listing to confirm clip type, length and pack details before you buy. This is a NON-AFFILIATE product link to the exact feather hair clips on the pin. Save it to a hair accessories board, then click through when you want to shop. Craftorar selected this piece for visual appeal and gift potential.""",
    3: """Thin metal frame glasses are a named Cyber Grime search on Pinterest Predicts 2027, and this rimless square pair is a wearable take on that sharp, metallic look. The silver metal temples and clear lenses keep the profile light, which suits everyday outfits, office days and photo-friendly street style. Shoppers in the USA, UK, Canada and Australia who want the thin-frame trend without a boutique price can review lens options and sizing on the listing. These are fashion glasses with an anti-blue-light claim on the product page, so read the listing details rather than treating them as prescription eyewear unless the seller confirms that option. Open the AliExpress page to check measurements, lens type and shipping. This is a NON-AFFILIATE product link matching the glasses on the pin. Save it if you are collecting metal frame glasses ideas. Craftorar.""",
    4: """Waist beads and hip accessories are among the strongest Back Story searches on Pinterest Predicts 2027, and this double-layer gold waist chain is a shoppable version of that look. One strand is a beaded chain; the other is a flat herringbone snake chain, so it sits like jewelry rather than a bulky belt. Wear it over a crop top, a slip dress, swimwear or high-waist trousers. It is a strong gift for summer holidays, festivals and going-out outfits across the USA, UK, Canada and Australia. Open the AliExpress listing to confirm length, clasp and metal finish, because fit matters on a waist chain. This is a NON-AFFILIATE product link to the exact beaded waist chain shown. Save the pin to a body jewelry or summer outfit board, then tap through when you are ready to check sizes. Craftorar found this piece for Pinterest shopping interest and a clear visual.""",
    5: """Moss Boss on Pinterest Predicts 2027 points to moody green tablescapes, including outbound interest in moss table runners. This dark green faux moss runner gives you that forest texture without watering live moss. Use it down a dining table, on a console, or as a wedding and party centerpiece base in the USA, UK, Canada and Australia. The 30 by 120 centimetre roll is easy to style with candles, ceramics or simple greenery. It is a practical home decor buy for hosts who want a Pinterest-looking table without a florist budget. Open the AliExpress listing to confirm size, material and how the runner is packed. This is a NON-AFFILIATE product link for the moss table runner on the pin. Save it to a tablescape or swamp-green decor board, then click through to compare the listing photos with this pin. Craftorar.""",
    6: """Pinterest outbound clicks for ceramic lily pad trays jumped in the Moss Boss forecast, and these lotus-leaf ceramic dishes are a close, useful match. Each dish has a petal rim and a glaze in sage, blush, cream, teal or navy, so they work as jewelry trays, sauce dishes or small serving plates. They are the kind of object Pinterest users save for tablescapes and then actually buy as a hostess gift. Shoppers in the USA, UK, Canada and Australia can use them for sushi, dips, rings or keys. Open the AliExpress listing to see which colors are in stock and how many pieces you receive. This is a NON-AFFILIATE product link to the lotus leaf tray shown. Save the pin if you are collecting mossy, pond-side ceramics, then tap through to review dimensions. Craftorar selected this tray for trend fit and everyday usefulness.""",
    7: """Pixiedusted on Pinterest Predicts 2027 includes strong outbound interest in holographic glitter gel and fairy glitter nails. This six-color holographic glitter gel kit is made for nail art at home, with chunky sparkle in teal, aqua, pink, magenta, olive and champagne. It is a visual, saveable beauty product for Gen Z and millennial boards in the USA, UK, Canada and Australia. Read the listing for curing method, because UV gel needs the right lamp and is not a wash-off face glitter. Open AliExpress to confirm colors, volume and whether a lamp is required. This is a NON-AFFILIATE product link matching the glitter gel on the pin. No wear-time promises beyond what the seller states. Save it to a fairy nails or sparkle beauty board, then click through when you want to shop the kit. Craftorar.""",
    8: """Beaded sequin bags are being saved under Pixiedusted, and extra evening accessories sit inside Extradressed on Pinterest Predicts 2027. This silver sequin beaded evening clutch has a twisted sequin handle and starburst floral beadwork, so it reads as a statement bag in photos. It is a gift-friendly piece for weddings, parties, winter formals and New Year plans in the USA, UK, Canada and Australia. Check the listing for size, strap options and lining before you buy, because evening bags vary in how much they actually hold. This is a NON-AFFILIATE AliExpress product link for the exact bag on the pin. Save it if you are building a sparkle accessories board, then open the listing to compare photos, price and shipping. Craftorar chose it for Pinterest visual appeal and a clear going-out shopping intent.""",
    9: """Swan Affair is a Pinterest Predicts 2027 party and decor trend, with outbound clicks on white ceramic swans and saves on swan trinket dishes. This ceramic swan pair — one glossy white, one glossy black — is a compact shelf object that still photographs like a statement. Use them on a mantel, a wedding dessert table, a bathroom tray or a guest-room dresser in the USA, UK, Canada and Australia. They make a simple housewarming or host gift without looking like filler decor. Open the AliExpress listing to confirm size, whether you receive one swan or the pair, and packing details. This is a NON-AFFILIATE product link matching the figurines on the pin. Save it to a swan aesthetic or tablescape board, then tap through to shop. Craftorar.""",
    10: """Room Service on Pinterest Predicts 2027 names door tassels as a rising search, with hotel-like bedrooms as the wider idea. This black rope cabinet door tassel is a small upgrade you hang on a knob, closet key or guest-room door. It is the kind of detail people save from hotel photos and then look for at home in the USA, UK, Canada and Australia. The striped spherical head and long fringe give it a tailored, not crafty, look. Open the AliExpress listing to check length, color options and how it attaches. This is a NON-AFFILIATE product link to the door tassel on the pin. Save it to a hotel-at-home or hardware styling board, then click through when you want to add one to a cabinet or door. Craftorar picked it for a specific Pinterest shopping keyword and a clean photo.""",
    11: """Bedside carafes are a Room Service save on Pinterest Predicts 2027, and this ribbed glass carafe with a tumbler lid is a hotel-nightstand classic. Keep water by the bed, on a guest tray or on a bathroom vanity. The colored glass options — amber, cobalt, green and smoke — give you a pop of color without busy pattern. It is a strong housewarming and guest-room gift for shoppers in the USA, UK, Canada and Australia. Open the AliExpress listing to confirm capacity, heat resistance notes and whether the tumbler is included. This is a NON-AFFILIATE product link for the bedside carafe set on the pin. Save it if you are planning a hotel-like bedroom, then tap through to compare colors and shipping. Craftorar.""",
    12: """Plaidstruck is a major Pinterest Predicts 2027 print story, and outbound clicks on plaid headbands are especially strong. This knotted tartan headband is a low-commitment way to wear the trend in hair, not only in clothes. The wide twist works for winter outfits, holiday photos and everyday preppy looks in the USA, UK, Canada and Australia. Choose a red, green or dark check to match coats and knitwear. Open the AliExpress listing to confirm fabric, width and stretch. This is a NON-AFFILIATE product link matching the plaid headbands on the pin. Save it to a winter accessories or tartan board, then click through when you are ready to pick a color. Craftorar selected this piece because Pinterest shoppers are already clicking plaid headbands.""",
    13: """DetourCore on Pinterest Predicts 2027 includes outbound interest in car dashboard organizers for road-trip setups. This silicone dashboard storage tray sits behind a car screen and holds cards, lip balm, coins or a phone cable so they stop sliding. It is a useful travel accessory for commuters and weekend drivers in the USA, UK, Canada and Australia. Fit varies by vehicle, so open the AliExpress listing and match the shape to your dashboard before you order. This pin shows the tray style, not a guarantee for every car model. This is a NON-AFFILIATE product link. Save it to a road trip or car organization board, then tap through to read the fit notes. Craftorar included it as a practical Pinterest travel product with a clear job to do.""",
    14: """Hard Copy on Pinterest Predicts 2027 is about displaying physical media, with rising searches for magazine and vinyl display. These wooden wall ledges hold 12-inch LP covers so a record collection becomes a room feature. They suit music corners, rental-friendly gallery walls and gift lists in the USA, UK, Canada and Australia. Open the AliExpress listing to confirm how many shelves arrive, the wood tone and mounting hardware. This is a NON-AFFILIATE product link for the vinyl display shelves on the pin. Save it if you are building a physical media aesthetic board, then click through to check measurements against your wall. Craftorar chose this because analog display is a shoppable home storage idea, not only a mood board.""",
    15: """Elixir Era on Pinterest Predicts 2027 calls out outbound clicks on infused water dispensers. This glass beverage dispenser with a tap is built for citrus, herb and fruit water on a counter or party table. It photographs well, which helps on Pinterest, and it has a real daily use in warm weather and guest hosting across the USA, UK, Canada and Australia. Open the AliExpress listing for capacity, tap quality and whether glasses are included, because bundle contents can vary. This is a NON-AFFILIATE product link matching the infused water dispenser on the pin. Save it to a hydration aesthetic or kitchen gadget board, then tap through to review the current offer. Craftorar.""",
    16: """Slumber Squads on Pinterest Predicts 2027 is driven by searches for matching pajamas for friends and grown-up sleepovers. This black satin pajama set with white piping looks like a hotel lounge uniform and works as a gift, a matching-set idea or everyday sleepwear. Shoppers in the USA, UK, Canada and Australia can wear it for at-home nights, travel and holiday mornings. Open the AliExpress listing to check size chart, fabric content and color options. Satin sleepwear can run small, so read reviews on the listing. This is a NON-AFFILIATE product link for the pajama set on the pin. Save it to a slumber party or loungewear board, then click through when you are ready to compare sizes. Craftorar picked it for a high-intent Pinterest pajama search.""",
    17: """Google’s Holiday 100 list flagged lymphatic sculpting face brushes as a breakout gift search, and Pinterest beauty boards already treat face tools as shoppable. This crescent lymphatic contour brush combines bristles with rounded massage nubs for a dry-brush or oil-glide routine. It is a compact beauty accessory for a nightstand or travel bag in the USA, UK, Canada and Australia. It is a tool, not a medical device, and results vary. Open the AliExpress listing for materials and care notes. This is a NON-AFFILIATE product link matching the brush on the pin. Save it to a spa-at-home board, then tap through to read the seller details before you buy. Craftorar included it as a gift-friendly beauty tool with documented shopping interest.""",
    18: """Brooch aesthetic and heirloom-style pins were a Pinterest Predicts 2026 jewelry story, and they still make sense as a seasonal gift. This baroque rhinestone brooch has a red crystal center, faux pearls and antique-gold filigree, so it reads vintage without needing an antique budget. Pin it on a coat, blazer, scarf or knit in the USA, UK, Canada and Australia. It is a small gift with a strong photo, which is what Pinterest shopping pins need. Open the AliExpress listing to confirm size, pin back and color. This is a NON-AFFILIATE product link for the brooch on the pin. Save it to a vintage jewelry or gift ideas board, then click through to shop the exact piece. Craftorar.""",
    19: """Hobby Hangs on Pinterest Predicts 2027 includes outbound interest in beginner crochet kits for analog craft nights. This animal crochet starter kit packs yarn, a hook and chubby amigurumi-style projects, so it is a complete gift rather than a loose supplies bundle. It suits craft nights, rainy weekends and beginner makers in the USA, UK, Canada and Australia. Open the AliExpress listing to see which animals are included and whether the kit is truly beginner-rated. This is a NON-AFFILIATE product link matching the crochet kit on the pin. Save it to a craft night or handmade gift board, then tap through to check contents. Craftorar chose it because Pinterest users are looking for kits they can start the same week they save the pin.""",
    20: """Pinterest Predicts 2026 named Gimme Gummy as a tactile trend, including bendy phone cases. This candy-color liquid silicone iPhone case is a soft, squishy everyday cover in navy, red, yellow, blue, white, black, mint and pink. It is a low-cost tech accessory with strong product photography for Pinterest shoppers in the USA, UK, Canada and Australia. Open the AliExpress listing to match your phone model, because case listings often cover many generations. This is a NON-AFFILIATE product link for the silicone cases on the pin. Save it to a phone accessories or candy-color board, then click through to select the right size. Craftorar included it as an emerging, Pinterest-friendly gadget with a clear everyday use.""",
}


def main() -> None:
    selected = json.loads((ROOT / "pins" / "selected_products.json").read_text())
    by_slot = {int(p["slot"]): p for p in selected}

    meta = {
        1: {
            "name": "Stainless Steel Hummingbird Pendant Necklace",
            "category": "Fashion accessories",
            "niche": "Jewelry",
            "why": "Maps to Pinterest Predicts 2027 Wing Woman outbound interest in bird motif jewelry. Visual, giftable, everyday wearable.",
            "trend_keyword": "bird motif jewelry / Wing Woman",
            "trend_status": "Emerging",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Wing Woman lists outbound clicks for bird motif jewelry +75% and feather hair accessory +30%. Source: Pinterest Newsroom, 8 Dec 2026.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Hummingbird Pendant Necklace for Everyday Bird Jewelry",
            "tags": ["Bird jewelry", "Gold necklaces"],
        },
        2: {
            "name": "Bohemian Feather Hair Clips with Wooden Beads",
            "category": "Beauty accessories",
            "niche": "Hair accessories",
            "why": "Direct match to Wing Woman outbound interest in feather hair accessories. Colorful, Pinterest-friendly, low price gift.",
            "trend_keyword": "feather hair accessory / Wing Woman",
            "trend_status": "Emerging",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Wing Woman: outbound clicks for feather hair accessory +30%; searches for pigeon hair +65% and feathered lashes saves +115% show bird/feather beauty interest.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Boho Feather Hair Clips for Festival and Everyday Hair",
            "tags": ["Hair accessories", "Festival fashion"],
        },
        3: {
            "name": "Rimless Square Thin Metal Frame Glasses",
            "category": "Fashion accessories",
            "niche": "Eyewear",
            "why": "Named Cyber Grime product search: thin metal frame glasses. Strong shopping intent, photogenic accessory.",
            "trend_keyword": "thin metal frame glasses / Cyber Grime",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Cyber Grime: searches for thin metal frame glasses +140%. Outbound clicks also include metallic silver hoop earrings +255%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Thin Metal Frame Glasses for a Clean Cyber Minimal Look",
            "tags": ["Metal frame glasses", "Minimalist fashion"],
        },
        4: {
            "name": "Double Layer Gold Beaded Waist Chain",
            "category": "Fashion accessories",
            "niche": "Body jewelry",
            "why": "Back Story is a high-intent shopping trend (waist beads +435% searches). This chain is a wearable, giftable version.",
            "trend_keyword": "waist beads / beaded waist chain / Back Story",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Back Story: searches for waist beads designs +435%; hip accessories +105%. Outbound clicks: beaded waist chain +50%; dangling waist chain saves +260%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Gold Beaded Waist Chain for Summer and Going-Out Outfits",
            "tags": ["Waist chain", "Body jewelry"],
        },
        5: {
            "name": "Dark Green Faux Moss Table Runner",
            "category": "Home decor",
            "niche": "Tablescapes",
            "why": "Moss Boss explicitly names moss table runners as an outbound shopping idea. High visual save potential.",
            "trend_keyword": "dried moss table runner / Moss Boss",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Moss Boss: outbound clicks for dried moss table runner +95% and ceramic lily pad tray +375%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Faux Moss Table Runner for Moody Green Tablescapes",
            "tags": ["Table runners", "Forest home decor"],
        },
        6: {
            "name": "Ceramic Lotus Leaf Jewelry and Sauce Tray",
            "category": "Home decor",
            "niche": "Tabletop ceramics",
            "why": "Closest shoppable match to ceramic lily pad tray, which has very high outbound clicks in Moss Boss.",
            "trend_keyword": "ceramic lily pad tray / lotus leaf dish / Moss Boss",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Moss Boss: outbound clicks for ceramic lily pad tray +375%. Lotus-leaf dishes are the practical tabletop form of that search.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Lotus Leaf Ceramic Tray for Jewelry and Tablescapes",
            "tags": ["Ceramic trays", "Tablescape ideas"],
        },
        7: {
            "name": "Six-Color Holographic Glitter Gel Nail Kit",
            "category": "Beauty accessories",
            "niche": "Nail art",
            "why": "Pixiedusted outbound clicks name holographic glitter gel and fairy glitter nails. Highly visual beauty product.",
            "trend_keyword": "holographic glitter gel / fairy glitter nails / Pixiedusted",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Pixiedusted: outbound clicks for holographic glitter gel +275% and fairy glitter nails +155%. Searches for whimsical fairy aesthetic +315%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Holographic Glitter Gel Kit for Fairy Sparkle Nails",
            "tags": ["Glitter nails", "Fairy aesthetic"],
        },
        8: {
            "name": "Silver Sequin Beaded Evening Clutch",
            "category": "Fashion accessories",
            "niche": "Evening bags",
            "why": "Pixiedusted saves include beaded sequined bags; Extradressed is about extra going-out accessories. High gift and event intent.",
            "trend_keyword": "beaded sequined bag / Extradressed / Pixiedusted",
            "trend_status": "Emerging",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Pixiedusted: saves for beaded sequined bag +60%. Extradressed describes beaded clutches and extra evening styling.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Silver Sequin Beaded Clutch for Weddings and Parties",
            "tags": ["Evening bags", "Sequin accessories"],
        },
        9: {
            "name": "White and Black Ceramic Swan Figurines",
            "category": "Home decor",
            "niche": "Sculptural decor",
            "why": "Swan Affair lists white ceramic swan outbound clicks and swan trinket dish saves. Strong party and gift visual.",
            "trend_keyword": "white ceramic swan / Swan Affair",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Swan Affair: outbound clicks for white ceramic swan +235%; saves for swan trinket dish +75% and swan mirror aesthetic +355%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Ceramic Swan Figurines for Swan Affair Home Decor",
            "tags": ["Ceramic decor", "Swan aesthetic"],
        },
        10: {
            "name": "Black Rope Cabinet Door Tassel",
            "category": "Home decor",
            "niche": "Hotel-at-home details",
            "why": "Room Service names door tassel as a +215% search. Small, photogenic, easy affiliate click.",
            "trend_keyword": "door tassel / Room Service / hotel like bedroom",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Room Service: searches for door tassel +215%; hotel like bedroom +70%; saves for nightstand tray +45% and bedside carafe +220%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Hotel Door Tassel for a Quiet Bedroom Upgrade",
            "tags": ["Hotel bedroom", "Home accents"],
        },
        11: {
            "name": "Ribbed Glass Bedside Carafe with Tumbler",
            "category": "Kitchen gadgets",
            "niche": "Bedroom drinkware",
            "why": "Bedside carafe is a named Room Service save (+220%). Useful gift with hotel-bedroom styling.",
            "trend_keyword": "bedside carafe / Room Service",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Room Service: saves for bedside carafe +220%; searches for hotel like bedroom +70%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Glass Bedside Carafe Set for a Hotel-Like Nightstand",
            "tags": ["Bedside carafe", "Guest room ideas"],
        },
        12: {
            "name": "Knotted Tartan Plaid Headband",
            "category": "Fashion accessories",
            "niche": "Hair accessories",
            "why": "Plaidstruck outbound clicks for plaid headband +380%. Seasonal plus year-ahead print trend.",
            "trend_keyword": "plaid headband / Plaidstruck",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Plaidstruck: outbound clicks for plaid headband +380%; searches for plaid aesthetic +50% and how to do plaid nails +130%. Retail Insider also flagged plaid as a 2027 centre-stage print.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Plaid Headband for Plaidstruck Winter Outfits",
            "tags": ["Plaid accessories", "Winter hair"],
        },
        13: {
            "name": "Silicone Car Dashboard Storage Tray",
            "category": "Travel accessories",
            "niche": "Car organization",
            "why": "DetourCore outbound clicks include car dashboard organizer +115%. Practical road-trip product.",
            "trend_keyword": "car dashboard organizer / DetourCore",
            "trend_status": "Emerging",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 DetourCore: outbound clicks for car dashboard organizer +115% and travel map stickers +175%. Searches for travel car aesthetic +40%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Car Dashboard Organizer Tray for Road Trip Days",
            "tags": ["Car organization", "Road trip essentials"],
        },
        14: {
            "name": "Wooden Vinyl Record Wall Display Shelves",
            "category": "Storage and organization",
            "niche": "Physical media display",
            "why": "Hard Copy is about analog collections on display. Vinyl wall ledges are a shoppable storage object.",
            "trend_keyword": "physical media aesthetic / vinyl record display / Hard Copy",
            "trend_status": "Emerging",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Hard Copy: searches for physical media aesthetic +65%, magazine display +35%, dvd collection +50%. Outbound clicks for vinyl record turntable +165%. The Spruce coverage also notes retro tech aesthetic +190%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Vinyl Record Wall Shelves for a Hard Copy Music Corner",
            "tags": ["Vinyl storage", "Music room decor"],
        },
        15: {
            "name": "Glass Fruit Infused Water Dispenser with Tap",
            "category": "Kitchen gadgets",
            "niche": "Hydration",
            "why": "Elixir Era names infused water dispenser outbound clicks +105%. Highly visual kitchen product.",
            "trend_keyword": "infused water dispenser / Elixir Era",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Elixir Era: outbound clicks for infused water dispenser +105%; saves for infused ice cubes +165%; searches for hydration aesthetic +60%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Infused Water Dispenser for Pretty Everyday Hydration",
            "tags": ["Infused water", "Kitchen drinkware"],
        },
        16: {
            "name": "Black Satin Pajama Set with White Piping",
            "category": "Lifestyle products",
            "niche": "Sleepwear",
            "why": "Slumber Squads searches for matching pjs for friends +340%. High gift and save intent.",
            "trend_keyword": "matching pjs for friends / Slumber Squads",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Slumber Squads: searches for matching pjs for friends +340%; grown up slumber party +55%. Saves for adult sleepover +240%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Satin Pajama Set for Grown-Up Slumber Squad Nights",
            "tags": ["Satin pajamas", "Sleepover ideas"],
        },
        17: {
            "name": "Lymphatic Contour Face Brush",
            "category": "Beauty accessories",
            "niche": "Facial tools",
            "why": "Google Holiday 100 2026 listed lymphatic sculpting face brush as a +400% gift search. Complements Pinterest spa-at-home saving.",
            "trend_keyword": "lymphatic sculpting face brush",
            "trend_status": "Rising",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Google Holiday 100 (9 Nov 2026): search interest in lymphatic sculpting face brush spiked 400%. Indirect Pinterest support: Room Service and beauty-tool boards, plus spa-at-home saving behavior. This row is Google-verified shopping interest, not a Pinterest Predicts ranking.",
            "source": "https://blog.google/products-and-platforms/products/shopping/holiday-100-gift-guide-2026/",
            "title": "Lymphatic Face Brush for a Simple Spa-at-Home Routine",
            "tags": ["Facial massage tools", "Spa at home"],
        },
        18: {
            "name": "Baroque Rhinestone and Pearl Brooch",
            "category": "Fashion accessories",
            "niche": "Vintage jewelry",
            "why": "Pinterest Predicts 2026 brooch aesthetic remains a gift-season jewelry idea, confirmed again in 2026 holiday gift indexes.",
            "trend_keyword": "brooch aesthetic / heirloom jewelry",
            "trend_status": "Popular",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2026: brooch aesthetic +110%; brooch for men suit +90%; heirloom jewelry +45%. Shnoop Gift Trend Index (Nov 2026) listed brooches as a multi-source holiday gift trend.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
            "title": "Vintage Pearl Brooch for Coats, Scarves and Gift Lists",
            "tags": ["Vintage brooches", "Heirloom jewelry"],
        },
        19: {
            "name": "Beginner Animal Crochet Kit",
            "category": "Gift ideas",
            "niche": "Craft kits",
            "why": "Hobby Hangs outbound interest in beginner crochet kits. Complete kit is more shoppable than loose yarn.",
            "trend_keyword": "beginner crochet kit / Hobby Hangs",
            "trend_status": "Emerging",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2027 Hobby Hangs: outbound clicks for beginner crochet kit +40% and painting party kit +150%. Searches for cozy hobbies aesthetic +130% and craft night aesthetic +70%.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-2027/",
            "title": "Beginner Crochet Kit for Cozy Craft Night Plans",
            "tags": ["Crochet kits", "Craft night"],
        },
        20: {
            "name": "Candy Color Liquid Silicone iPhone Case",
            "category": "Phone and tech accessories",
            "niche": "Phone cases",
            "why": "Pinterest Predicts 2026 Gimme Gummy named bendy phone cases. Soft candy-color silicone is the shoppable form.",
            "trend_keyword": "bendy phone cases / Gimme Gummy / candy color phone case",
            "trend_status": "Emerging",
            "markets": "USA, UK, Canada, Australia",
            "trend_evidence": "Pinterest Predicts 2026 Gimme Gummy: the report names bendy phone cases as part of a gummy/tactile 2026 look, with jelly blush +130% and jelly candy aesthetic +100% as related searches. This is an emerging carryover, not a 2027 Predicts ranking.",
            "source": "https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
            "title": "Candy Color Silicone Phone Case with a Soft Gummy Finish",
            "tags": ["Phone cases", "Candy color aesthetic"],
        },
    }

    packages = []
    for n in range(1, 21):
        product = by_slot[n]
        info = meta[n]
        desc = exact_800(DRAFTS[n])
        if len(desc) != 800:
            raise SystemExit(f"Pin {n} description is {len(desc)} chars")
        src = ASSETS / SRC_FILES[n]
        dst = OUT_IMG / f"pin-{n:02d}.jpg"
        to_1000x1500(src, dst)
        w, h = Image.open(dst).size
        if (w, h) != (1000, 1500):
            raise SystemExit(f"Pin {n} image is {w}x{h}")
        packages.append(
            {
                "number": n,
                "name": info["name"],
                "category": info["category"],
                "niche": info["niche"],
                "why": info["why"],
                "trend_keyword": info["trend_keyword"],
                "trend_status": info["trend_status"],
                "markets": info["markets"],
                "trend_evidence": info["trend_evidence"],
                "source": info["source"],
                "aliexpress_title": product["title"],
                "aliexpress_url": product["url"],
                "price_at_research": product.get("price") or "See listing",
                "affiliate_link": "Not available — NON-AFFILIATE LINK. No Craftorar affiliate tracking ID was generated.",
                "link_label": "NON-AFFILIATE LINK",
                "title": info["title"],
                "description": desc,
                "description_count": 800,
                "topic_tag_1": info["tags"][0],
                "topic_tag_2": info["tags"][1],
                "image": f"pins/images/pin-{n:02d}.jpg",
                "product_id": product["id"],
            }
        )

    (ROOT / "pins" / "pin-packages.json").write_text(json.dumps(packages, indent=2))
    print("Wrote", len(packages), "packages")
    for p in packages:
        print(f"#{p['number']:02d} {p['description_count']} {p['image']} {p['name'][:50]}")


if __name__ == "__main__":
    main()
