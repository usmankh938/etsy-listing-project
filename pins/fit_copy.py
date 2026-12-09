#!/usr/bin/env python3
"""Write 20 unique readable Pinterest descriptions of exactly 800 characters."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path("/agent/repos/etsy-listing-project")

# Cores without a Craftorar closer. Closers below are sized to land on 800.
CORES = {
    1: """Looking for bird motif jewelry with a clean everyday silhouette? This stainless steel hummingbird pendant necklace is a wearable answer to Pinterest Wing Woman interest in bird jewelry. The rose-gold hummingbird sits on a fine chain, so it photographs well and layers easily. It is a practical gift for birthdays, holidays or a treat-yourself order in the USA, UK, Canada and Australia. Stainless steel is a sensible everyday metal if you want a polished look without a fine-jewelry budget. Open the AliExpress listing to check chain length, finish and shipping. This is a NON-AFFILIATE product link, so you can review the exact piece shown on the pin. Save this hummingbird necklace to a bird jewelry board, then tap through when you are ready to compare options.""",
    2: """Feather hair accessories are getting outbound interest on Pinterest under Wing Woman, and these bohemian feather clips are an easy way to try the look. Each clip mixes dyed feathers, wooden beads and a snap barrette, so you can wear one or a few without a full festival costume. They work for beach days, concerts and casual summer hair in the USA, UK, Canada and Australia. Colors in the set include orange, green, cream, turquoise and burgundy. They also make a low-cost stocking filler or party-bag gift. Open the AliExpress listing to confirm clip type, length and pack details before you buy. This is a NON-AFFILIATE product link to the exact feather hair clips on the pin. Save it to a hair accessories board, then click through when you want to shop.""",
    3: """Thin metal frame glasses are a named Cyber Grime search on Pinterest Predicts 2027, and this rimless square pair is a wearable take on that sharp metallic look. The silver temples and clear lenses keep the profile light for everyday outfits, office days and street-style photos. Shoppers in the USA, UK, Canada and Australia can review lens options and sizing on the listing. These are fashion glasses with an anti-blue-light claim on the product page, so read the details rather than treating them as prescription eyewear unless the seller confirms that option. Open the AliExpress page to check measurements, lens type and shipping. This is a NON-AFFILIATE product link matching the glasses on the pin. Save it if you are collecting metal frame glasses ideas.""",
    4: """Waist beads and hip accessories are among the strongest Back Story searches on Pinterest Predicts 2027, and this double-layer gold waist chain is a shoppable version of that look. One strand is a beaded chain; the other is a flat herringbone snake chain, so it sits like jewelry rather than a bulky belt. Wear it over a crop top, a slip dress, swimwear or high-waist trousers. It is a strong gift for summer holidays, festivals and going-out outfits across the USA, UK, Canada and Australia. Open the AliExpress listing to confirm length, clasp and metal finish, because fit matters on a waist chain. This is a NON-AFFILIATE product link to the exact beaded waist chain shown. Save the pin to a body jewelry board, then tap through to check sizes.""",
    5: """Moss Boss on Pinterest Predicts 2027 points to moody green tablescapes, including outbound interest in moss table runners. This dark green faux moss runner gives you forest texture without watering live moss. Use it down a dining table, on a console, or as a wedding and party centerpiece base in the USA, UK, Canada and Australia. The 30 by 120 centimetre roll is easy to style with candles, ceramics or simple greenery. It is a practical home decor buy for hosts who want a Pinterest-looking table without a florist budget. Open the AliExpress listing to confirm size, material and packing. This is a NON-AFFILIATE product link for the moss table runner on the pin. Save it to a tablescape board, then compare the listing photos.""",
    6: """Pinterest outbound clicks for ceramic lily pad trays jumped in the Moss Boss forecast, and these lotus-leaf ceramic dishes are a close, useful match. Each dish has a petal rim and a glaze in sage, blush, cream, teal or navy, so they work as jewelry trays, sauce dishes or small serving plates. They are the kind of object Pinterest users save for tablescapes and then buy as a hostess gift. Shoppers in the USA, UK, Canada and Australia can use them for sushi, dips, rings or keys. Open the AliExpress listing to see which colors are in stock and how many pieces you receive. This is a NON-AFFILIATE product link to the lotus leaf tray shown. Save the pin if you are collecting pond-side ceramics, then tap through to review dimensions.""",
    7: """Pixiedusted on Pinterest Predicts 2027 includes strong outbound interest in holographic glitter gel and fairy glitter nails. This six-color holographic glitter gel kit is made for nail art at home, with chunky sparkle in teal, aqua, pink, magenta, olive and champagne. It is a visual beauty product for boards in the USA, UK, Canada and Australia. Read the listing for curing method, because UV gel needs the right lamp and is not a wash-off face glitter. Open AliExpress to confirm colors, volume and whether a lamp is required. This is a NON-AFFILIATE product link matching the glitter gel on the pin. No wear-time promises beyond what the seller states. Save it to a fairy nails board, then click through when you want to shop the kit.""",
    8: """Beaded sequin bags are being saved under Pixiedusted, and extra evening accessories sit inside Extradressed on Pinterest Predicts 2027. This silver sequin beaded evening clutch has a twisted sequin handle and starburst floral beadwork, so it reads as a statement bag in photos. It is a gift-friendly piece for weddings, parties, winter formals and New Year plans in the USA, UK, Canada and Australia. Check the listing for size, strap options and lining before you buy, because evening bags vary in how much they hold. This is a NON-AFFILIATE AliExpress product link for the exact bag on the pin. Save it to a sparkle accessories board, then open the listing to compare photos, price and shipping.""",
    9: """Swan Affair is a Pinterest Predicts 2027 party and decor trend, with outbound clicks on white ceramic swans and saves on swan trinket dishes. This ceramic swan pair — one glossy white, one glossy black — is a compact shelf object that still photographs like a statement. Use them on a mantel, a wedding dessert table, a bathroom tray or a guest-room dresser in the USA, UK, Canada and Australia. They make a simple housewarming or host gift without looking like filler decor. Open the AliExpress listing to confirm size, whether you receive one swan or the pair, and packing details. This is a NON-AFFILIATE product link matching the figurines on the pin. Save it to a swan aesthetic board, then tap through to shop.""",
    10: """Room Service on Pinterest Predicts 2027 names door tassels as a rising search, with hotel-like bedrooms as the wider idea. This black rope cabinet door tassel is a small upgrade you hang on a knob, closet key or guest-room door. It is the kind of detail people save from hotel photos and then look for at home in the USA, UK, Canada and Australia. The striped spherical head and long fringe give it a tailored, not crafty, look. Open the AliExpress listing to check length, color options and how it attaches. This is a NON-AFFILIATE product link to the door tassel on the pin. Save it to a hotel-at-home board, then click through when you want to add one to a cabinet or door.""",
    11: """Bedside carafes are a Room Service save on Pinterest Predicts 2027, and this ribbed glass carafe with a tumbler lid is a hotel-nightstand classic. Keep water by the bed, on a guest tray or on a bathroom vanity. The colored glass options — amber, cobalt, green and smoke — give you a pop of color without busy pattern. It is a strong housewarming and guest-room gift for shoppers in the USA, UK, Canada and Australia. Open the AliExpress listing to confirm capacity, heat resistance notes and whether the tumbler is included. This is a NON-AFFILIATE product link for the bedside carafe set on the pin. Save it if you are planning a hotel-like bedroom, then tap through to compare colors and shipping.""",
    12: """Plaidstruck is a major Pinterest Predicts 2027 print story, and outbound clicks on plaid headbands are especially strong. This knotted tartan headband is a low-commitment way to wear the trend in hair, not only in clothes. The wide twist works for winter outfits, holiday photos and everyday preppy looks in the USA, UK, Canada and Australia. Choose a red, green or dark check to match coats and knitwear. Open the AliExpress listing to confirm fabric, width and stretch. This is a NON-AFFILIATE product link matching the plaid headbands on the pin. Save it to a winter accessories or tartan board, then click through when you are ready to pick a color.""",
    13: """DetourCore on Pinterest Predicts 2027 includes outbound interest in car dashboard organizers for road-trip setups. This silicone dashboard storage tray sits behind a car screen and holds cards, lip balm, coins or a phone cable so they stop sliding. It is a useful travel accessory for commuters and weekend drivers in the USA, UK, Canada and Australia. Fit varies by vehicle, so open the AliExpress listing and match the shape to your dashboard before you order. This pin shows the tray style, not a guarantee for every car model. This is a NON-AFFILIATE product link. Save it to a road trip or car organization board, then tap through to read the fit notes.""",
    14: """Hard Copy on Pinterest Predicts 2027 is about displaying physical media, with rising searches for magazine and vinyl display. These wooden wall ledges hold 12-inch LP covers so a record collection becomes a room feature. They suit music corners, rental-friendly gallery walls and gift lists in the USA, UK, Canada and Australia. Open the AliExpress listing to confirm how many shelves arrive, the wood tone and mounting hardware. This is a NON-AFFILIATE product link for the vinyl display shelves on the pin. Save it if you are building a physical media aesthetic board, then click through to check measurements against your wall.""",
    15: """Elixir Era on Pinterest Predicts 2027 calls out outbound clicks on infused water dispensers. This glass beverage dispenser with a tap is built for citrus, herb and fruit water on a counter or party table. It photographs well, which helps on Pinterest, and it has a real daily use in warm weather and guest hosting across the USA, UK, Canada and Australia. Open the AliExpress listing for capacity, tap quality and whether glasses are included, because bundle contents can vary. This is a NON-AFFILIATE product link matching the infused water dispenser on the pin. Save it to a hydration aesthetic or kitchen gadget board, then tap through to review the current offer.""",
    16: """Slumber Squads on Pinterest Predicts 2027 is driven by searches for matching pajamas for friends and grown-up sleepovers. This black satin pajama set with white piping looks like a hotel lounge uniform and works as a gift, a matching-set idea or everyday sleepwear. Shoppers in the USA, UK, Canada and Australia can wear it for at-home nights, travel and holiday mornings. Open the AliExpress listing to check size chart, fabric content and color options. Satin sleepwear can run small, so read reviews on the listing. This is a NON-AFFILIATE product link for the pajama set on the pin. Save it to a slumber party or loungewear board, then click through when you are ready to compare sizes.""",
    17: """Google’s Holiday 100 list flagged lymphatic sculpting face brushes as a breakout gift search, and Pinterest beauty boards already treat face tools as shoppable. This crescent lymphatic contour brush combines bristles with rounded massage nubs for a dry-brush or oil-glide routine. It is a compact beauty accessory for a nightstand or travel bag in the USA, UK, Canada and Australia. It is a tool, not a medical device, and results vary. Open the AliExpress listing for materials and care notes. This is a NON-AFFILIATE product link matching the brush on the pin. Save it to a spa-at-home board, then tap through to read the seller details before you buy.""",
    18: """Brooch aesthetic and heirloom-style pins were a Pinterest Predicts 2026 jewelry story, and they still make sense as a seasonal gift. This baroque rhinestone brooch has a red crystal center, faux pearls and antique-gold filigree, so it reads vintage without needing an antique budget. Pin it on a coat, blazer, scarf or knit in the USA, UK, Canada and Australia. It is a small gift with a strong photo, which is what Pinterest shopping pins need. Open the AliExpress listing to confirm size, pin back and color. This is a NON-AFFILIATE product link for the brooch on the pin. Save it to a vintage jewelry or gift ideas board, then click through to shop the exact piece.""",
    19: """Hobby Hangs on Pinterest Predicts 2027 includes outbound interest in beginner crochet kits for analog craft nights. This animal crochet starter kit packs yarn, a hook and chubby amigurumi-style projects, so it is a complete gift rather than a loose supplies bundle. It suits craft nights, rainy weekends and beginner makers in the USA, UK, Canada and Australia. Open the AliExpress listing to see which animals are included and whether the kit is truly beginner-rated. This is a NON-AFFILIATE product link matching the crochet kit on the pin. Save it to a craft night or handmade gift board, then tap through to check contents.""",
    20: """Pinterest Predicts 2026 named Gimme Gummy as a tactile trend, including bendy phone cases. This candy-color liquid silicone iPhone case is a soft, squishy everyday cover in navy, red, yellow, blue, white, black, mint and pink. It is a low-cost tech accessory with strong product photography for Pinterest shoppers in the USA, UK, Canada and Australia. Open the AliExpress listing to match your phone model, because case listings often cover many generations. This is a NON-AFFILIATE product link for the silicone cases on the pin. Save it to a phone accessories or candy-color board, then click through to select the right size.""",
}


def normalize(s: str) -> str:
    return " ".join(s.split())


def closer_for(n: int, need: int) -> str:
    """Return a unique closer of exactly `need` characters, including the leading space."""
    drafts = {
        1: " Craftorar chose this hummingbird necklace for bird-jewelry boards.",
        2: " Craftorar picked these feather clips for festival hair and small gifts.",
        3: " Craftorar saved these thin metal frames for Cyber Grime shoppers.",
        4: " Craftorar listed this gold waist chain because Back Story clicks are already happening.",
        5: " Craftorar added this moss runner for hosts who want a buyable forest-green tablescape this season.",
        6: " Craftorar chose these lotus dishes as a practical lily-pad tray for jewelry and hosting.",
        7: " Craftorar added this holographic glitter gel kit for fairy-nail boards that are ready to shop.",
        8: " Craftorar selected this silver sequin clutch for weddings, parties and sparkle-accessory boards that want a statement bag they can actually order.",
        9: " Craftorar chose these ceramic swans for Swan Affair decor boards and compact housewarming gifts that still photograph beautifully.",
        10: " Craftorar picked this black door tassel as a small hotel-at-home detail people save from bedroom photos and then want to hang on a real cabinet or guest-room door.",
        11: " Craftorar added this ribbed bedside carafe for hotel-bedroom boards that need a nightstand object with a daily use, not only a pretty still life.",
        12: " Craftorar chose this knotted plaid headband because Plaidstruck outbound clicks are already landing on hair accessories, which makes it a strong seasonal shopping pin for winter outfits.",
        13: " Craftorar included this silicone dashboard tray as a DetourCore road-trip product with a simple job: keep small items from sliding while you drive, then let shoppers check fit on the listing.",
        14: " Craftorar chose these wooden vinyl ledges for Hard Copy rooms that need a shoppable record display, not only a mood board, so analog collections can live on the wall in a rental-friendly way.",
        15: " Craftorar added this glass infused-water dispenser for Elixir Era hydration boards that want a countertop piece they can use for citrus water, party drinks and everyday hosting.",
        16: " Craftorar picked this black satin pajama set for Slumber Squad gift ideas, matching-pajama searches and hotel-lounge sleepwear that still feels like a present.",
        17: " Craftorar included this lymphatic contour brush as a spa-at-home gift tool with documented holiday shopping interest, while staying honest that it is a beauty tool, not a medical device.",
        18: " Craftorar chose this baroque pearl brooch for heirloom-jewelry boards and small seasonal gifts that look expensive in a photo and still sit at an approachable AliExpress price.",
        19: " Craftorar added this beginner animal crochet kit for Hobby Hangs craft nights that need a complete starter set, so the save can turn into a weekend project instead of a loose-yarn wishlist.",
        20: " Craftorar included this candy-color silicone phone case as an emerging Gimme Gummy accessory: soft, photogenic and useful every day once you match the listing to your phone model.",
    }
    c = drafts[n]
    if not c.startswith(" "):
        c = " " + c
    c = normalize(c)
    if not c.startswith(" "):
        c = " " + c
    # Adjust to exact length by adding or removing readable words at the end.
    if len(c) > need:
        words = c.split()
        while len(" " + " ".join(words)) > need and len(words) > 4:
            words = words[:-1]
        c = " " + " ".join(words)
        if not c.endswith("."):
            if len(c) + 1 <= need:
                c += "."
            else:
                c = c.rsplit(" ", 1)[0] + "."
                if not c.startswith(" "):
                    c = " " + c
        # If still long, crop last words more aggressively.
        while len(c) > need:
            c = c.rsplit(" ", 1)[0]
            if not c.endswith("."):
                c += "."
            if not c.startswith(" "):
                c = " " + c
    extras = [
        " today",
        " this week",
        " this season",
        " for later",
        " for gifting",
        " for your board",
        " when you shop",
        " after you save it",
        " if it fits your style",
        " while the listing is live",
        " with the product shown on the pin",
        " so the pin and listing match",
        " because the click should be qualified",
        " from this Craftorar shopping session",
    ]
    guard = 0
    while len(c) < need and guard < 40:
        guard += 1
        room = need - len(c)
        placed = False
        for e in sorted(extras, key=len, reverse=True):
            if len(e) + (0 if c.endswith(".") else 1) <= room:
                if c.endswith("."):
                    cand = c[:-1] + e + "."
                else:
                    cand = c + e
                    if not cand.endswith("."):
                        cand += "."
                if len(cand) <= need:
                    c = cand
                    placed = True
                    if len(c) == need:
                        return c
                    break
        if placed:
            continue
        # Add a short complete sentence if there is room.
        short = [
            " Save it.",
            " Open it.",
            " Pin it now.",
            " Keep the link.",
            " Review shipping first.",
            " Check the size notes.",
            " Compare listing photos.",
        ]
        for s in short:
            cand = c + (" " if not s.startswith(" ") else "") + s.lstrip()
            # s already has leading space in some
            if not s.startswith(" "):
                cand = c + " " + s
            else:
                cand = c + s
            if len(cand) == need:
                return cand
            if len(cand) < need:
                c = cand
                placed = True
                break
        if not placed:
            break
    if len(c) != need:
        raise ValueError(f"pin {n}: closer {len(c)} != {need} {c!r}")
    return c


def main() -> None:
    out = {}
    for n, core in CORES.items():
        core = normalize(core)
        need = 800 - len(core)
        if need <= 1:
            raise SystemExit(f"core {n} too long: {len(core)}")
        closer = closer_for(n, need)
        text = core + closer
        if len(text) != 800:
            raise SystemExit(f"pin {n} is {len(text)}")
        if "  " in text:
            raise SystemExit(f"pin {n} double space")
        out[n] = text
        print(f"{n:02d} 800 | {closer}")
    path = ROOT / "pins" / "pin-packages.json"
    pkgs = json.loads(path.read_text())
    for p in pkgs:
        p["description"] = out[p["number"]]
        p["description_count"] = 800
    path.write_text(json.dumps(pkgs, indent=2) + "\n")
    print("saved")


if __name__ == "__main__":
    main()
