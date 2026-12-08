#!/usr/bin/env python3
"""Build 20 unique 1000x1500 Craftorar mask/costume Pinterest pins."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "source-products"
PINS = ROOT / "pins"
SRC.mkdir(parents=True, exist_ok=True)
PINS.mkdir(parents=True, exist_ok=True)

W, H = 1000, 1500
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

AFFILIATE = (
    "Not available — NON-AFFILIATE LINK. No Craftorar affiliate ID was accessible "
    "in this session, so this is the original AliExpress product URL only."
)


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def contain(img: Image.Image, box: tuple[int, int]) -> Image.Image:
    img = img.convert("RGBA")
    img.thumbnail(box, Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", box, (0, 0, 0, 0))
    x = (box[0] - img.width) // 2
    y = (box[1] - img.height) // 2
    canvas.paste(img, (x, y), img)
    return canvas


def cover(img: Image.Image, box: tuple[int, int]) -> Image.Image:
    tw, th = box
    src = img.convert("RGB")
    sw, sh = src.size
    scale = max(tw / sw, th / sh)
    nw, nh = int(sw * scale), int(sh * scale)
    src = src.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return src.crop((left, top, left + tw, top + th))


def rounded(img: Image.Image, radius: int) -> Image.Image:
    img = img.convert("RGBA")
    mask = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0, 0, img.width, img.height), radius=radius, fill=255)
    out = img.copy()
    out.putalpha(mask)
    return out


def shadow(base: Image.Image, subject: Image.Image, xy: tuple[int, int], blur: int = 24, opacity: int = 70) -> None:
    sh = Image.new("RGBA", (subject.width + blur * 4, subject.height + blur * 4), (0, 0, 0, 0))
    blob = Image.new("RGBA", subject.size, (0, 0, 0, opacity))
    if subject.mode == "RGBA":
        blob.putalpha(subject.split()[-1].point(lambda p: int(p * opacity / 255)))
    sh.paste(blob, (blur * 2, blur * 2), blob)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh, (xy[0] - blur * 2 + 8, xy[1] - blur * 2 + 14))
    if subject.mode == "RGBA":
        base.alpha_composite(subject, xy)
    else:
        base.paste(subject.convert("RGBA"), xy)


def crop_frac(img: Image.Image, box: tuple[float, float, float, float]) -> Image.Image:
    w, h = img.size
    l, t, r, b = box
    return img.crop((int(w * l), int(h * t), int(w * r), int(h * b)))


PRODUCTS = [
    {
        "n": 1,
        "slug": "plush-cat-fox-fursuit-head",
        "name": "Plush Cat and Fox Fursuit Head Mask",
        "cluster": "Furry & Cosplay",
        "keyword": "fursuit head",
        "id": "3256807619315664",
        "price": "US $28.31",
        "sold": "772 sold",
        "shipping": "Free shipping shown on AliExpress search",
        "headline": "A Fursona\nYou Can Wear",
        "layout": "studio_center",
        "crop": (0.0, 0.14, 1.0, 0.84),
        "bg": (246, 238, 232),
        "fg": (48, 28, 22),
        "accent": (176, 72, 48),
        "title": "Plush Cat Fox Fursuit Head Mask for Furry Cosplay and Fursona Ideas",
        "tags": ["Cosplay", "Furry Art"],
        "description": (
            "Looking for a furry mask that photographs like a finished fursona without a custom commission waitlist? "
            "This plush cat-and-fox fursuit head mask is a ready-to-wear entry into fursuit ideas for conventions, "
            "Halloween and character photos in the USA, UK, Canada and Australia. Several colourways mean you can "
            "match a pink, orange, black or grey persona. It is a costume prop, not a professional performance suit. "
            "Save this pin to a furry costume board, then open the listing to confirm size, visibility and the colour "
            "you actually want. Craftorar. This is a non-affiliate AliExpress product link."
        ),
    },
    {
        "n": 2,
        "slug": "kemono-husky-fursuit-head",
        "name": "In-Stock Kemono Husky Fursuit Head",
        "cluster": "Furry & Cosplay",
        "keyword": "kemono fursuit",
        "id": "3256807427204915",
        "price": "US $306.59",
        "sold": "87 sold",
        "shipping": "See listing for shipping",
        "headline": "Kemono Head,\nReady to Wear",
        "layout": "full_bleed_caption",
        "crop": None,
        "bg": (24, 28, 36),
        "fg": (244, 246, 250),
        "accent": (140, 188, 232),
        "title": "Kemono Husky Fursuit Head for Full Head Furry Cosplay Costumes",
        "tags": ["Cosplay", "Fursuit"],
        "description": (
            "Kemono fursuit heads are the big-eye, toony look Pinterest furry boards keep saving. This in-stock husky-style "
            "kemono head is a full costume piece for people who want a finished fursuit head rather than a foam base. "
            "The listing price is higher than a plush party mask because it is a built head, so check photos, inner lining "
            "and shipping to the USA, UK, Canada or Australia before you commit. Pin it if your fursona board is all "
            "kemono faces. Then read the product page for current colour, size notes and dispatch. Craftorar. Non-affiliate link."
        ),
    },
    {
        "n": 3,
        "slug": "kigurumi-cat-furry-head",
        "name": "Kigurumi Cat Furry Cosplay Head Mask",
        "cluster": "Furry & Cosplay",
        "keyword": "kigurumi furry",
        "id": "3256809769086604",
        "price": "US $11.15",
        "sold": "218 sold",
        "shipping": "See listing for shipping",
        "headline": "Kig Head\nfor the Meet",
        "layout": "full_bleed_caption",
        "crop": (0.12, 0.05, 0.88, 0.95),
        "bg": (20, 72, 72),
        "fg": (232, 252, 248),
        "accent": (164, 232, 220),
        "title": "Kigurumi Furry Cat Head Mask for Kig Cosplay and Furry Costume Ideas",
        "tags": ["Kigurumi", "Cosplay"],
        "description": (
            "Kigurumi furry heads sit between doll-like kig and a cat fursona, which is why they keep showing up in "
            "fursuit idea saves. This kigurumi cat head mask is a lighter, more affordable way to try that look for "
            "outdoor photos, meetups and costume days. It is a party and cosplay headset, not a custom resin kig. "
            "Shoppers in the USA, UK, Canada and Australia should confirm eye visibility, inner padding and colour "
            "on the listing, because kig heads vary a lot in photos. Save it to a kigurumi fursuit board, then tap "
            "through. Craftorar. Non-affiliate AliExpress URL."
        ),
    },
    {
        "n": 4,
        "slug": "capybara-kigurumi-onesie",
        "name": "Adult Capybara Kigurumi Onesie",
        "cluster": "Furry & Cosplay",
        "keyword": "kigurumi fursuit",
        "id": "3256809968881195",
        "price": "US $10.03",
        "sold": "800+ sold",
        "shipping": "See listing for shipping",
        "headline": "The Onesie\nEveryone Gets",
        "layout": "studio_center",
        "crop": (0.08, 0.02, 0.72, 0.98),
        "bg": (236, 214, 186),
        "fg": (72, 40, 24),
        "accent": (140, 76, 36),
        "title": "Capybara Kigurumi Onesie for Adult Animal Cosplay and Cozy Costume Nights",
        "tags": ["Onesies", "Cosplay"],
        "description": (
            "Kigurumi onesies are the easy furry costume: no head build, just a zip and a hood. This adult capybara "
            "kigurumi sleep-suit is a flannel one-piece for movie nights, conventions and animal cosplay in the USA, "
            "UK, Canada and Australia. It sold in the hundreds on AliExpress because it is cheap, photogenic and gift-able. "
            "Check the size chart on the listing; these run like loungewear, not a tailored fursuit. Pin it next to your "
            "kigurumi fursuit ideas, then open the product page for colour and sizing. Craftorar. Non-affiliate link."
        ),
    },
    {
        "n": 5,
        "slug": "squeaky-fursuit-paw-gloves",
        "name": "Squeaky Plush Fursuit Paw Gloves",
        "cluster": "Furry & Cosplay",
        "keyword": "fursuit ideas",
        "id": "3256812124626787",
        "price": "US $11.69",
        "sold": "246 sold",
        "shipping": "See listing for shipping",
        "headline": "Paws Make\nthe Costume",
        "layout": "studio_center",
        "crop": (0.12, 0.18, 0.88, 0.88),
        "bg": (250, 236, 240),
        "fg": (48, 24, 32),
        "accent": (196, 80, 112),
        "title": "Squeaky Fursuit Paw Gloves for Furry Costume Accessories and Cosplay Ideas",
        "tags": ["Fursuit", "Cosplay Accessories"],
        "description": (
            "Fursuit ideas are not only heads. Paw gloves are the accessory that makes a partial feel finished in photos. "
            "These plush fursuit paws include squeakers and pink pads, which is why they show up on therian and furry "
            "costume boards. They are a costume glove, not a professional suit hand. Confirm size, claw length and whether "
            "you want kids or adult fit on the AliExpress listing before you order to the USA, UK, Canada or Australia. "
            "Save the pin, then tap the product page. Craftorar. Non-affiliate product URL."
        ),
    },
    {
        "n": 6,
        "slug": "lion-kigurumi-onesie",
        "name": "Lion Animal Kigurumi Cosplay Onesie",
        "cluster": "Furry & Cosplay",
        "keyword": "furry costume",
        "id": "3256806950172600",
        "price": "US $9.69",
        "sold": "263 sold",
        "shipping": "See listing for shipping",
        "headline": "Lion Suit,\nZero Sewing",
        "layout": "studio_center",
        "crop": (0.50, 0.0, 1.0, 0.98),
        "bg": (120, 64, 24),
        "fg": (255, 236, 210),
        "accent": (232, 176, 88),
        "title": "Lion Kigurumi Onesie for Adult Furry Costume and Animal Cosplay Parties",
        "tags": ["Animal Costumes", "Onesies"],
        "description": (
            "A lion kigurumi is a classic furry costume that still reads clearly on a Pinterest grid. This animal onesie "
            "is a zipper lounge suit with a hooded mane for carnival, Halloween and cosplay nights. The listing also offers "
            "kids sizing, so adults should match the size chart on the product page rather than guessing. It is fleece "
            "costumewear, not a full fursuit. Pin it if you want an easy lion look for the USA, UK, Canada or Australia, "
            "then confirm measurements before you buy. Craftorar. Non-affiliate AliExpress link."
        ),
    },
    {
        "n": 7,
        "slug": "app-led-transforming-mask",
        "name": "App-Controlled Programmable LED Face Mask",
        "cluster": "LED & Fashion Masks",
        "keyword": "LED face mask",
        "id": "3256808574006645",
        "price": "US $46.27",
        "sold": "700+ sold",
        "shipping": "See listing for shipping",
        "headline": "Program\nthe Face",
        "layout": "studio_center",
        "crop": (0.32, 0.04, 0.99, 0.78),
        "bg": (8, 10, 18),
        "fg": (210, 230, 255),
        "accent": (80, 140, 255),
        "title": "Programmable LED Face Mask with App Control for Rave and Halloween Looks",
        "tags": ["LED Masks", "Halloween Costumes"],
        "description": (
            "LED face mask searches on Pinterest are split between raves and Halloween, and this one is the party version: "
            "a programmable LED panel you control from an app, not a skincare device. AliExpress search showed 700+ sold "
            "at about US $46. It is a costume light-up mask. Check battery, app compatibility and brightness on the listing "
            "before a USA, UK, Canada or Australia event. Save it to a cool masks board if you want faces that move, then "
            "open the product page. Craftorar. This pin uses a non-affiliate AliExpress URL."
        ),
    },
    {
        "n": 8,
        "slug": "neon-el-purge-mask",
        "name": "Wireless Neon EL LED Purge Mask",
        "cluster": "LED & Fashion Masks",
        "keyword": "LED mask",
        "id": "3256807271401413",
        "price": "US $1.09",
        "sold": "4,000+ sold",
        "shipping": "See listing for shipping",
        "headline": "Neon Face,\nDark Room",
        "layout": "full_bleed_caption",
        "crop": (0.12, 0.0, 0.88, 0.72),
        "bg": (12, 8, 24),
        "fg": (255, 120, 200),
        "accent": (80, 220, 255),
        "title": "Neon LED Purge Mask for Halloween Cosplay and Glow in the Dark Parties",
        "tags": ["Halloween Masks", "LED Masks"],
        "description": (
            "If you want an LED mask that still costs like a party prop, this wireless neon EL purge mask is the volume "
            "seller: 4,000+ sold on AliExpress at a search price around US $1.09. It is a glow-in-the-dark Halloween and "
            "masquerade costume mask, not a beauty device and not a ski mask. Colourways vary, so pick the wire colour on "
            "the listing. Pin it for Halloween masks and cool masks boards in the USA, UK, Canada and Australia, then "
            "confirm battery type and fit. Craftorar. Non-affiliate product link."
        ),
    },
    {
        "n": 9,
        "slug": "neon-led-fox-mask",
        "name": "Neon Light-Up LED Fox Cosplay Mask",
        "cluster": "LED & Fashion Masks",
        "keyword": "LED mask",
        "id": "2255800917893586",
        "price": "US $10.44",
        "sold": "109 sold",
        "shipping": "See listing for shipping",
        "headline": "Fox Face,\nNeon Line",
        "layout": "full_bleed_caption",
        "crop": (0.0, 0.0, 1.0, 1.0),
        "bg": (8, 16, 40),
        "fg": (255, 80, 140),
        "accent": (80, 220, 255),
        "title": "Neon LED Fox Mask for Anime Cosplay Halloween Parties and Cool Mask Design",
        "tags": ["LED Masks", "Anime Cosplay"],
        "description": (
            "LED fox masks sit at the overlap of anime cosplay, cat mask energy and rave lighting. This neon light-up fox "
            "mask is a half-face costume piece with EL-style lines, sold as a Halloween party mask. It is not a furry "
            "fursuit head and not a red-light therapy mask. Check colour, strap and whether the listing is a single mask "
            "or a mix before you order to the USA, UK, Canada or Australia. Save it to a cool masks or LED mask board, "
            "then open the product page. Craftorar. Non-affiliate AliExpress URL."
        ),
    },
    {
        "n": 10,
        "slug": "lace-masquerade-eye-mask",
        "name": "Hollow Lace Rhinestone Masquerade Mask",
        "cluster": "LED & Fashion Masks",
        "keyword": "masquerade mask",
        "id": "3256808940248066",
        "price": "See listing",
        "sold": "1,000+ sold",
        "shipping": "See listing for shipping",
        "headline": "Lace for\nthe Ball",
        "layout": "magazine",
        "crop": (0.05, 0.18, 0.95, 0.82),
        "bg": (28, 20, 24),
        "fg": (250, 236, 230),
        "accent": (212, 175, 140),
        "title": "Lace Masquerade Mask for Venetian Balls Proms and Baile de Mascaras Looks",
        "tags": ["Masquerade", "Prom Accessories"],
        "description": (
            "Masquerade and baile de máscaras pins still want filigree, ribbon ties and a little sparkle, not a ski mask. "
            "This hollow lace rhinestone eye mask is a classic half-face masquerade accessory with 1,000+ sold on AliExpress. "
            "Search results showed a welcome-gift promo instead of a standard sale price, so confirm the live price on the "
            "listing. It is a party mask for prom, carnival and costume nights in the USA, UK, Canada and Australia. Pin it "
            "to a masquerade board, then check colour (black or gold) before you buy. Craftorar. Non-affiliate link."
        ),
    },
    {
        "n": 11,
        "slug": "rhinestone-wolf-masquerade-mask",
        "name": "Rhinestone Wolf Half-Face Masquerade Mask",
        "cluster": "LED & Fashion Masks",
        "keyword": "baile de máscaras",
        "id": "3256812028788194",
        "price": "US $1.56",
        "sold": "377 sold",
        "shipping": "See listing for shipping",
        "headline": "Wolf at\nthe Ball",
        "layout": "studio_center",
        "fill": "cover",
        "crop": (0.705, 0.705, 0.995, 0.995),
        "bg": (18, 16, 20),
        "fg": (244, 228, 196),
        "accent": (212, 168, 72),
        "title": "Rhinestone Wolf Masquerade Mask for Costume Balls and Baile de Mascaras",
        "tags": ["Masquerade", "Costume Accessories"],
        "description": (
            "For baile de máscaras and costume balls that want an animal face without a full fursuit, a rhinestone wolf "
            "half-mask is the Pinterest object: gold and silver, wearable with a suit, cheap enough to gift. AliExpress "
            "search showed about US $1.56 and 377 sold. The marketplace lifestyle photo is dressed up; the pin uses the "
            "actual mask pair from the listing. Confirm finish and strap on the product page for USA, UK, Canada and "
            "Australia shipping. Save it beside Venetian lace, not ski gear. Craftorar. Non-affiliate URL."
        ),
    },
    {
        "n": 12,
        "slug": "black-ski-mask-balaclava",
        "name": "Black Full-Face Ski Mask Balaclava",
        "cluster": "LED & Fashion Masks",
        "keyword": "ski mask",
        "id": "3256808325372647",
        "price": "See listing",
        "sold": "10,000+ sold",
        "shipping": "See listing for shipping",
        "headline": "Full Face,\nCold Air",
        "layout": "studio_center",
        "crop": (0.18, 0.12, 0.82, 0.92),
        "bg": (18, 18, 20),
        "fg": (236, 236, 238),
        "accent": (160, 160, 168),
        "title": "Black Ski Mask Balaclava for Winter Sports Cycling and Full Face Cover",
        "tags": ["Ski Gear", "Winter Accessories"],
        "description": (
            "Ski mask searches are outdoor and commuting, not masquerade. This black full-face balaclava is a breathable "
            "ski and cycling cover with 10,000+ sold on AliExpress. Search did not expose a standard sale price on this "
            "card, so check the live listing. It is a winter sports accessory, not a Halloween costume and not a lace ball "
            "mask. Pin it for ski mask and cold-weather boards in the USA, UK, Canada and Australia, then confirm fabric "
            "weight and whether you are buying a single or a pack. Craftorar. Non-affiliate AliExpress link."
        ),
    },
    {
        "n": 13,
        "slug": "diy-therian-cat-mask-kit",
        "name": "DIY Therian Cat Mask Kit",
        "cluster": "LED & Fashion Masks",
        "keyword": "cat mask",
        "id": "3256808917864964",
        "price": "US $13.03",
        "sold": "424 sold",
        "shipping": "See listing for shipping",
        "headline": "Paint Your\nCat Mask",
        "layout": "studio_center",
        "fill": "cover",
        "crop": (0.30, 0.18, 0.70, 0.48),
        "bg": (255, 244, 232),
        "fg": (92, 44, 16),
        "accent": (196, 92, 28),
        "title": "DIY Therian Cat Mask Kit for Hand Painted Cat Masks and Cosplay Crafts",
        "tags": ["Cat Masks", "DIY Costumes"],
        "description": (
            "Cat mask is a Pinterest craft keyword as much as a finished costume. This DIY therian cat mask kit includes "
            "blank half-face bases plus fur and mesh so you can paint your own. AliExpress search showed about US $13.03 "
            "and 424 sold. It is a craft kit, not a pre-made fursuit head. Check whether you are buying a 3-set or 6-set "
            "on the listing before it ships to the USA, UK, Canada or Australia. Save it to a cat mask or fursuit ideas "
            "board, then open the product page for contents. Craftorar. Non-affiliate URL."
        ),
    },
    {
        "n": 14,
        "slug": "rockbros-ice-silk-sun-mask",
        "name": "ROCKBROS Ice Silk Cycling Sun Mask",
        "cluster": "LED & Fashion Masks",
        "keyword": "sun mask",
        "id": "3256808354520900",
        "price": "US $5.33",
        "sold": "5,000+ sold",
        "shipping": "See listing for shipping",
        "headline": "Sun Mask\nfor the Ride",
        "layout": "left_panel",
        "crop": (0.18, 0.02, 0.82, 0.98),
        "bg": (16, 28, 24),
        "fg": (232, 244, 236),
        "accent": (140, 196, 160),
        "title": "Ice Silk Sun Mask for Cycling Hiking and UV Face Protection Outdoors",
        "tags": ["Cycling Gear", "Sun Protection"],
        "description": (
            "Sun mask on Pinterest is outdoor face cover, not Halloween. This ROCKBROS ice-silk cycling sun mask is a "
            "lightweight full-face cover for rides, hikes and bright days, with 5,000+ sold and a search price around "
            "US $5.33. It is sun and wind protection, not a masquerade accessory and not a ski fleece. Check UPF claims "
            "and size on the listing rather than assuming medical-grade coverage. Pin it for sun mask boards in the USA, "
            "UK, Canada and Australia, then tap through. Craftorar. Non-affiliate AliExpress product page."
        ),
    },
    {
        "n": 15,
        "slug": "cyberpunk-led-shinobi-mask",
        "name": "Cyberpunk LED Shinobi Cosplay Mask",
        "cluster": "LED & Fashion Masks",
        "keyword": "cool masks",
        "id": "3256805486375307",
        "price": "US $18.71",
        "sold": "123 sold",
        "shipping": "See listing for shipping",
        "headline": "Cyber Face,\nNight City",
        "layout": "full_bleed_caption",
        "crop": (0.0, 0.0, 0.62, 1.0),
        "bg": (16, 0, 8),
        "fg": (255, 80, 80),
        "accent": (255, 200, 80),
        "title": "Cyberpunk LED Shinobi Mask for Cool Mask Design and Cosplay Photos",
        "tags": ["Cyberpunk", "Cosplay"],
        "description": (
            "Cool masks and mask design boards love a silhouette you can clock in one scroll. This cyberpunk LED shinobi "
            "mask with pipe-dread detailing is a performance and photoshoot piece, not a ski balaclava and not a therapy "
            "mask. Search showed about US $18.71 and 123 sold. Lighting colours on the listing vary, so pick the style "
            "you actually want. Save it if your Pinterest is rave, techwear and Halloween in the USA, UK, Canada and "
            "Australia, then read the product page for battery and fit. Craftorar. Non-affiliate link."
        ),
    },
    {
        "n": 16,
        "slug": "japanese-kitsune-fox-mask",
        "name": "Japanese Kitsune Fox Half-Face Mask",
        "cluster": "LED & Fashion Masks",
        "keyword": "cat mask",
        "id": "3256807686040671",
        "price": "US $1.09",
        "sold": "74 sold",
        "shipping": "See listing for shipping",
        "headline": "Kitsune,\nHalf Face",
        "layout": "full_bleed_caption",
        "crop": (0.0, 0.0, 0.36, 0.42),
        "bg": (120, 16, 24),
        "fg": (255, 244, 236),
        "accent": (232, 196, 140),
        "title": "Japanese Kitsune Fox Mask for Anime Cosplay Cat Mask and Festival Looks",
        "tags": ["Japanese Fashion", "Cosplay"],
        "description": (
            "Kitsune fox masks are the cat-mask cousin Pinterest already knows from anime, festivals and masquerade. "
            "This PVC half-face Japanese fox mask is a painted costume prop at a search price around US $1.09. Sales are "
            "modest (74 sold in search), so treat it as a style buy and check the exact paint style on the listing, because "
            "the thumbnail shows many colourways. It is not a fursuit head. Pin it for cat mask and cool mask design boards "
            "in the USA, UK, Canada and Australia. Craftorar. Non-affiliate AliExpress URL."
        ),
    },
    {
        "n": 17,
        "slug": "silicone-led-therapy-mask",
        "name": "7-Color Silicone LED Skincare Face Mask",
        "cluster": "Beauty & Lifestyle",
        "keyword": "red light therapy mask",
        "id": "3256808372843374",
        "price": "US $45.99",
        "sold": "89 sold",
        "shipping": "Free shipping shown on AliExpress search",
        "headline": "Light Mask,\nAt Home",
        "layout": "studio_center",
        "crop": (0.50, 0.14, 0.98, 0.74),
        "bg": (244, 248, 246),
        "fg": (28, 64, 56),
        "accent": (64, 140, 120),
        "title": "Silicone LED Light Therapy Face Mask for At Home Red Light Skincare",
        "tags": ["Skincare Tools", "LED Therapy"],
        "description": (
            "Red light therapy mask is a beauty search, not a costume LED. This flexible silicone 7-colour LED face mask "
            "is sold as an at-home skincare device, with a search price around US $45.99 and 89 sold. It is not a medical "
            "treatment and not a Halloween rave mask. Read the listing for LED colours, charge time and how it sits on the "
            "face before you order to the USA, UK, Canada or Australia. Save it to a skincare tools board, then open the "
            "product page. Craftorar. Non-affiliate AliExpress product link."
        ),
    },
    {
        "n": 18,
        "slug": "copozz-full-face-snorkel",
        "name": "COPOZZ Full-Face Snorkel Mask",
        "cluster": "Beauty & Lifestyle",
        "keyword": "snorkel",
        "id": "3256806780085664",
        "price": "US $22.59",
        "sold": "1K+ sold",
        "shipping": "Free shipping shown on AliExpress search",
        "headline": "See More\nUnderwater",
        "layout": "studio_center",
        "crop": None,
        "bg": (220, 236, 244),
        "fg": (8, 40, 64),
        "accent": (16, 96, 140),
        "title": "COPOZZ Full Face Snorkel Mask for Adult Snorkeling and Panoramic Ocean Views",
        "tags": ["Snorkeling", "Beach Gear"],
        "description": (
            "Snorkel is its own Pinterest shopping lane: travel, beach gear, not Halloween. This COPOZZ full-face snorkel "
            "mask is a panoramic adult snorkeling mask with 1K+ sold and a search price around US $22.59. Full-face snorkels "
            "need a correct size, so use the listing chart rather than guessing. It is water sports equipment, not a costume "
            "mask. Pin it for snorkel and travel boards in the USA, UK, Canada and Australia, then confirm size and dry-top "
            "details on the product page. Craftorar. Non-affiliate link."
        ),
    },
    {
        "n": 19,
        "slug": "centella-collagen-sheet-masks",
        "name": "Centella Collagen Sheet Face Mask Set",
        "cluster": "Beauty & Lifestyle",
        "keyword": "mask",
        "id": "3256811889008784",
        "price": "US $3.19",
        "sold": "1K+ sold",
        "shipping": "See listing for shipping",
        "headline": "Sheet Masks,\nSoft Light",
        "layout": "top_band",
        "crop": None,
        "bg": (232, 244, 236),
        "fg": (36, 64, 52),
        "accent": (96, 148, 120),
        "title": "Centella Collagen Sheet Masks for Hydrating Skincare and Face Mask Nights",
        "tags": ["Sheet Masks", "Skincare"],
        "description": (
            "Sometimes the keyword is simply mask, and on beauty boards that means sheet masks, not costumes. This "
            "centella, collagen, vitamin C and hyaluronic sheet-mask set is a hydrating facial mask pack with 1K+ sold "
            "and a search price around US $3.19. It is skincare, not LED therapy and not a party mask. Ingredients and "
            "pack counts vary by option, so read the listing. Pin it for a quiet face-mask night in the USA, UK, Canada "
            "or Australia, then choose the pack size on the product page. Craftorar. Non-affiliate AliExpress URL."
        ),
    },
    {
        "n": 20,
        "slug": "mulberry-silk-sleep-mask",
        "name": "Padded Mulberry Silk Sleep Eye Mask",
        "cluster": "Beauty & Lifestyle",
        "keyword": "mask",
        "id": "3256807636162114",
        "price": "US $2.99",
        "sold": "10,000+ sold",
        "shipping": "See listing for shipping",
        "headline": "Dark for\nthe Flight",
        "layout": "studio_center",
        "crop": (0.04, 0.18, 0.96, 0.86),
        "bg": (28, 40, 72),
        "fg": (232, 236, 248),
        "accent": (176, 188, 220),
        "title": "Mulberry Silk Sleep Mask for Travel Blackout Nights and Soft Eye Cover",
        "tags": ["Sleep Accessories", "Travel Essentials"],
        "description": (
            "Lifestyle mask searches include sleep, not only costumes. This padded mulberry silk sleep eye mask is a "
            "light-blocking travel shade with 10,000+ sold and a search price around US $2.99. It is a sleep accessory, "
            "not a skincare LED and not a masquerade piece. Fabric labels on marketplaces vary, so read the listing if "
            "you need a specific silk weight. Pin it for travel and sleep boards in the USA, UK, Canada and Australia, "
            "then confirm colour on the product page. Craftorar. Non-affiliate product link."
        ),
    },
]


def draw_pin(p: dict, product: Image.Image) -> Image.Image:
    layout = p["layout"]
    bg, fg, accent = tuple(p["bg"]), tuple(p["fg"]), tuple(p["accent"])
    canvas = Image.new("RGBA", (W, H), bg + (255,))
    draw = ImageDraw.Draw(canvas)
    headline = p["headline"]
    brand = "CRAFTORAR"

    if layout == "hero_bottom_bar":
        hero = cover(product.convert("RGB"), (W, 1080))
        canvas.paste(hero, (0, 0))
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        for i in range(420):
            a = int(220 * (i / 420))
            od.line([(0, 1080 - 180 + i), (W, 1080 - 180 + i)], fill=bg + (min(a, 255),))
        canvas = Image.alpha_composite(canvas, overlay)
        draw = ImageDraw.Draw(canvas)
        draw.rectangle((0, 1080, W, H), fill=bg)
        hf = font(SERIF_B, 64)
        y = 1110
        for line in headline.split("\n"):
            draw.text((56, y), line, font=hf, fill=fg)
            y += 72
        draw.text((56, 1418), brand, font=font(SANS, 20), fill=accent)

    elif layout == "top_band":
        draw.rectangle((0, 0, W, 340), fill=bg)
        hf = font(SERIF_B, 58)
        y = 70
        for line in headline.split("\n"):
            draw.text((56, y), line, font=hf, fill=fg)
            y += 70
        draw.text((56, 250), brand, font=font(SANS, 18), fill=accent)
        panel = Image.new("RGBA", (W, H - 340), (248, 248, 246, 255))
        fitted = contain(product.convert("RGBA"), (860, 980))
        white_fit = Image.new("RGBA", fitted.size, (255, 255, 255, 255))
        white_fit.alpha_composite(fitted)
        shadow(panel, white_fit, ((W - white_fit.width) // 2, 40))
        canvas.paste(panel.convert("RGB"), (0, 340))

    elif layout == "studio_center":
        hf = font(SERIF_B, 60)
        y = 70
        for line in headline.split("\n"):
            tw = draw.textlength(line, font=hf)
            draw.text(((W - tw) / 2, y), line, font=hf, fill=fg)
            y += 70
        draw.text(((W - draw.textlength(brand, font=font(SANS, 18))) / 2, 220), brand, font=font(SANS, 18), fill=accent)
        card_w, card_h = 840, 1040
        card = Image.new("RGBA", (card_w, card_h), (255, 255, 255, 255))
        if p.get("fill") == "cover":
            fitted = cover(product.convert("RGB"), (800, 1000)).convert("RGBA")
        else:
            fitted = contain(product.convert("RGBA"), (800, 1000))
        card.alpha_composite(fitted, ((card_w - fitted.width) // 2, (card_h - fitted.height) // 2))
        card = rounded(card, 28)
        shadow(canvas, card, ((W - card_w) // 2, 280), blur=28, opacity=70)

    elif layout == "left_panel":
        draw.rectangle((0, 0, 420, H), fill=bg)
        hero = contain(product, (540, 1200))
        hb = Image.new("RGBA", (W - 420, H), (250, 250, 248, 255))
        shadow(hb, hero, ((W - 420 - hero.width) // 2, (H - hero.height) // 2))
        canvas.paste(hb.convert("RGB"), (420, 0))
        draw = ImageDraw.Draw(canvas)
        hf = font(SERIF_B, 48)
        y = 180
        for line in headline.split("\n"):
            draw.text((40, y), line, font=hf, fill=fg)
            y += 62
        draw.rectangle((40, y + 16, 120, y + 22), fill=accent)
        draw.text((40, 1380), brand, font=font(SANS, 18), fill=accent)

    elif layout == "full_bleed_caption":
        hero = cover(product.convert("RGB"), (W, H))
        canvas.paste(hero, (0, 0))
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        for i in range(520):
            a = int(200 * (i / 520))
            od.line([(0, H - 520 + i), (W, H - 520 + i)], fill=bg + (min(230, a + 40),))
        canvas = Image.alpha_composite(canvas.convert("RGBA"), overlay)
        draw = ImageDraw.Draw(canvas)
        hf = font(SERIF_B, 62)
        y = 1080
        for line in headline.split("\n"):
            draw.text((56, y), line, font=hf, fill=fg)
            y += 72
        draw.text((56, 1410), brand, font=font(SANS, 20), fill=accent)

    elif layout == "magazine":
        draw.rectangle((0, 0, W, 80), fill=bg)
        draw.text((48, 28), brand, font=font(SANS, 18), fill=accent)
        hf = font(SERIF_B, 72)
        y = 110
        for line in headline.split("\n"):
            draw.text((48, y), line, font=hf, fill=fg)
            y += 82
        card_w, card_h = 860, 980
        card = Image.new("RGBA", (card_w, card_h), (255, 255, 255, 255))
        hero = cover(product.convert("RGB"), (820, 940)).convert("RGBA")
        card.alpha_composite(hero, ((card_w - hero.width) // 2, (card_h - hero.height) // 2))
        card = rounded(card, 8)
        shadow(canvas, card, ((W - card_w) // 2, 320), blur=20, opacity=50)
        draw = ImageDraw.Draw(canvas)
        draw.text((48, 1420), "Shop the listing for colours and fit", font=font(SANS_I, 22), fill=fg)

    else:
        hero = contain(product, (900, 1100))
        shadow(canvas, hero, ((W - hero.width) // 2, 200))

    out = canvas.convert("RGB")
    if out.size != (W, H):
        out = out.resize((W, H), Image.Resampling.LANCZOS)
    return out


def main() -> None:
    packages = []
    for p in PRODUCTS:
        src_path = SRC / f"{p['n']:02d}-{p['id']}.jpg"
        product = Image.open(src_path).convert("RGB")
        if p.get("crop"):
            product = crop_frac(product, p["crop"])
        pin = draw_pin(p, product)
        pin_path = PINS / f"pin-{p['n']:02d}-{p['slug']}.jpg"
        pin.save(pin_path, "JPEG", quality=92, optimize=True)
        assert pin.size == (W, H), pin.size
        rec = {
            "n": p["n"],
            "slug": p["slug"],
            "name": p["name"],
            "cluster": p["cluster"],
            "keyword": p["keyword"],
            "id": p["id"],
            "price": p["price"],
            "sold": p["sold"],
            "shipping": p["shipping"],
            "title": p["title"],
            "tags": p["tags"],
            "description": p["description"],
            "description_count": len(p["description"]),
            "aliexpress_url": f"https://www.aliexpress.com/item/{p['id']}.html",
            "affiliate_link": AFFILIATE,
            "pin_image": f"craftorar-mask-pins/pins/{pin_path.name}",
            "source_image": f"craftorar-mask-pins/source-products/{src_path.name}",
        }
        packages.append(rec)
        print(f"pin {p['n']:02d} {pin.size} desc={len(p['description'])} {p['name']}")

    (ROOT / "products.json").write_text(json.dumps(packages, indent=2), encoding="utf-8")

    lines = [
        "# Craftorar — 20 Mask & Costume Pinterest Affiliate Pins",
        "",
        "Research date: 8 December 2026. Target markets: USA, United Kingdom, Canada, Australia.",
        "",
        "Keyword clusters kept separate: furry/cosplay, LED/fashion/Halloween/ski/masquerade, and beauty/lifestyle (red light therapy, snorkel, sheet masks, sleep masks). Costume LED masks are not mixed with skincare LED. Ski masks are not mixed with masquerade. Snorkel is not mixed with Halloween.",
        "",
        "Products were pulled from live AliExpress wholesale search JSON on 8 December 2026. Prices and sold counts are search-card figures from that scrape, not invented rankings. Two listings (lace masquerade, black ski balaclava) showed sold counts but no standard sale price in search — those prices are labeled See listing.",
        "",
        "Affiliate links: **not generated**. Every URL is a **NON-AFFILIATE** AliExpress product page.",
        "",
        "Pin images are individual 1000×1500 JPEGs in `pins/`, built from the live listing photos. Collage thumbnails were cropped so each pin features the actual product.",
        "",
    ]
    for rec in packages:
        lines += [
            f"## PIN #{rec['n']}",
            "",
            f"**PIN NUMBER:** {rec['n']}",
            "",
            f"**PRODUCT NAME:** {rec['name']}",
            "",
            f"**KEYWORD:** {rec['keyword']}",
            "",
            f"**ALIEXPRESS PRODUCT LINK:** {rec['aliexpress_url']}",
            "",
            f"**PRODUCT PRICE:** {rec['price']} · {rec['sold']} · {rec['shipping']}",
            "",
            f"**PINTEREST SEO TITLE:** {rec['title']}",
            "",
            f"**PINTEREST DESCRIPTION:** {rec['description']}",
            "",
            f"**TWO TOPIC TAGS:** {rec['tags'][0]} · {rec['tags'][1]}",
            "",
            f"**AFFILIATE LINK:** {rec['affiliate_link']}",
            "",
            f"**FINISHED PORTRAIT PIN IMAGE:**",
            "",
            f"![{rec['name']}](./pins/{Path(rec['pin_image']).name})",
            "",
            "---",
            "",
        ]
    (ROOT / "PINS.md").write_text("\n".join(lines), encoding="utf-8")
    print("wrote", ROOT / "PINS.md")


if __name__ == "__main__":
    main()
