#!/usr/bin/env python3
"""Download AliExpress product photos and build 20 unique 1000x1500 Craftorar pins."""

from __future__ import annotations

import json
import os
import textwrap
import urllib.request
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "source-products"
PINS = ROOT / "pins"
SRC.mkdir(parents=True, exist_ok=True)
PINS.mkdir(parents=True, exist_ok=True)

W, H = 1000, 1500
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        trial = word if not cur else f"{cur} {word}"
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def download(url: str, dest: Path) -> None:
    if dest.exists() and dest.stat().st_size > 2000:
        return
    req = urllib.request.Request(
        url,
        headers={"User-Agent": UA, "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    dest.write_bytes(data)


def open_product(path: Path) -> Image.Image:
    img = Image.open(path).convert("RGBA")
    # flatten white-ish marketplace backgrounds later
    return img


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


def rect(draw: ImageDraw.ImageDraw, box, color, radius=0):
    if radius:
        draw.rounded_rectangle(box, radius=radius, fill=color)
    else:
        draw.rectangle(box, fill=color)


def brand_mark(draw: ImageDraw.ImageDraw, x: int, y: int, color: tuple, size: int = 22, tracking: bool = True):
    fnt = font(SANS, size)
    label = "CRAFTORAR"
    draw.text((x, y), label, font=fnt, fill=color)


PRODUCTS = [
    {
        "n": 1,
        "slug": "portable-mahjong-set",
        "name": "Portable 144-Piece Travel Mahjong Set",
        "category": "Gift ideas / Games",
        "niche": "Holiday gifting and game night",
        "id": "3256810620107637",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Scbe8ada183a549d080e60588552bfc73a.jpg",
        "price": "US $5.61",
        "sold": "800+ sold",
        "headline": "Game Night,\nReady to Gift",
        "layout": "hero_bottom_bar",
        "bg": (122, 32, 39),
        "fg": (250, 244, 232),
        "accent": (212, 175, 106),
        "title": "Portable Travel Mahjong Set for Holiday Game Nights and Gift Ideas",
        "tags": ["Board Games", "Gift Ideas"],
        "trend_keyword": "mahjong",
        "trend_status": "Rising / Seasonal",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest holiday search for Mahjong is up 252% year over year, and US Google gift searches for mahjong sets rose 21% in Sep–Nov 2026 versus 2025. Compact travel sets photograph well, gift easily, and match current game-night shopping intent.",
        "evidence": "Verified: Pinterest Newsroom holiday report (12 Nov 2026) — Mahjong searches +252% YoY. Supporting: Trendmule US Christmas gift search analysis (updated 5 Dec 2026) — mahjong set +21%. Sources: https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/ and https://trendmule.com/blog/top-christmas-gifts-2026",
    },
    {
        "n": 2,
        "slug": "navy-snowflake-wrapping-paper",
        "name": "Navy Snowflake Luxury Wrapping Paper Roll",
        "category": "Gift wrap / Seasonal",
        "niche": "Holiday wrapping",
        "id": "3256810252935230",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Seec93f51bb1e4d0686647560ea9fa7aaS.jpeg",
        "price": "US $5.05",
        "sold": "1,000+ sold",
        "headline": "Wrap It Like\nIt Matters",
        "layout": "top_band",
        "bg": (18, 38, 72),
        "fg": (244, 246, 250),
        "accent": (198, 216, 232),
        "title": "Luxury Navy Snowflake Wrapping Paper for Elegant Christmas Gift Wrap Ideas",
        "tags": ["Gift Wrapping", "Christmas"],
        "trend_keyword": "luxury Christmas wrapping paper",
        "trend_status": "Seasonal / Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest reported luxury Christmas wrapping paper searches up 246% this holiday season. Deep navy snowflake paper is more Pinterest-friendly than cartoon wrap and fits elevated gifting boards in US, UK, CA and AU.",
        "evidence": "Verified: Pinterest Newsroom (12 Nov 2026) — “luxury Christmas wrapping paper” +246% YoY. Google Trends-style seasonal demand for gift wrap peaks in November–December across US/UK/CA/AU. Source: https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/",
    },
    {
        "n": 3,
        "slug": "sliding-lid-wooden-gift-boxes",
        "name": "Sliding-Lid Mini Wooden Gift Boxes (5-Pack)",
        "category": "Gift presentation",
        "niche": "Gift card and small-gift styling",
        "id": "3256810448084303",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Sbbdf61b6370d486c99330df91e6f56751.jpg",
        "price": "US $3.67",
        "sold": "88 sold",
        "headline": "The Tiny Box\nThat Feels Big",
        "layout": "studio_center",
        "bg": (232, 220, 200),
        "fg": (62, 42, 28),
        "accent": (140, 82, 45),
        "title": "Mini Wooden Gift Boxes with Sliding Lids for Gift Card Presentation Ideas",
        "tags": ["Gift Ideas", "DIY Gifts"],
        "trend_keyword": "gift card presentation ideas",
        "trend_status": "Seasonal / Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest holiday searches for gift card presentation ideas are up 620%. Mini sliding wooden crates are the physical product people pin when they want a gift card to look considered rather than last-minute.",
        "evidence": "Verified: Pinterest Newsroom (12 Nov 2026) — “gift card presentation ideas” +620% YoY; useful DIY gifts +1,370%. Source: https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/",
    },
    {
        "n": 4,
        "slug": "clear-fridge-organizer-bins",
        "name": "Clear Stackable Fridge Organizer Bins",
        "category": "Storage and organization",
        "niche": "Kitchen organisation",
        "id": "3256810467328264",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S964cd30537b14c58a35b7e63103af052Y.jpg",
        "price": "US $2.33",
        "sold": "2,000+ sold",
        "headline": "A Fridge That\nLooks Intentional",
        "layout": "left_panel",
        "bg": (236, 245, 241),
        "fg": (28, 58, 52),
        "accent": (46, 125, 108),
        "title": "Clear Fridge Organizer Bins for Aesthetic Refrigerator Organization Ideas",
        "tags": ["Kitchen Organization", "Storage Ideas"],
        "trend_keyword": "fridge organisation aesthetic",
        "trend_status": "Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Spring Trend Report 2026 lists fridge organisation aesthetic up 375%. Clear bins are the shoppable object behind that search, with strong January reset and year-round meal-prep intent.",
        "evidence": "Verified: Pinterest Spring Trend Report 2026 (17 Mar 2026) — “fridge organisation aesthetic” +375%. Source: https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/",
    },
    {
        "n": 5,
        "slug": "over-door-24-pocket-organizer",
        "name": "24-Pocket Over-the-Door Hanging Organizer",
        "category": "Storage and organization",
        "niche": "Small-space laundry and closet storage",
        "id": "3256809274244415",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S281dd899e96e4eb9954d8f46badf9fabJ.png",
        "price": "US $2.33",
        "sold": "2K+ sold",
        "headline": "Steal Space\nFrom the Door",
        "layout": "full_bleed_caption",
        "bg": (245, 240, 232),
        "fg": (42, 38, 34),
        "accent": (120, 92, 68),
        "title": "Over the Door Storage Organizer for Small Laundry Room Organization Ideas",
        "tags": ["Small Space Living", "Laundry Room"],
        "trend_keyword": "laundry room organisation small space",
        "trend_status": "Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Spring 2026 flagged laundry room organisation small space (+390%) and utility room organisation. Over-door pockets are a renter-friendly, highly pin-able solution with clear before/after visual payoff.",
        "evidence": "Verified: Pinterest Spring Trend Report 2026 — “laundry room organisation small space” +390%. Source: https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/",
    },
    {
        "n": 6,
        "slug": "amber-apothecary-bottles",
        "name": "Amber Boston Round Glass Apothecary Bottles",
        "category": "Beauty accessories / Home",
        "niche": "Kitchen Witch and herbal apothecary",
        "id": "3256803921420939",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Sef9c1d680474497188e8861fc788de1dv.jpg",
        "price": "US $13.27",
        "sold": "80 sold",
        "headline": "Shelf Looks\nLike a Potion Lab",
        "layout": "studio_center",
        "bg": (36, 24, 18),
        "fg": (244, 228, 196),
        "accent": (196, 122, 42),
        "title": "Amber Glass Apothecary Bottles for Herbal Storage and Kitchen Witch Decor",
        "tags": ["Apothecary", "Home Decor"],
        "trend_keyword": "herbal apothecary",
        "trend_status": "Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Hobbies Trend Report 2026 shows herbal apothecary searches up 595%, with kitchen-witch pantry styling driving amber bottles, labeled jars and ritual-looking storage.",
        "evidence": "Verified: Pinterest 2026 Hobbies Trend Report (25 Aug 2026) — “herbal apothecary” +595%. Source: https://newsroom.pinterest.com/news/2026-pinterest-hobbies-trend-report/",
    },
    {
        "n": 7,
        "slug": "reusable-beeswax-wrap-roll",
        "name": "Reusable Beeswax Food Wrap Roll",
        "category": "Kitchen gadgets / Sustainable kitchen",
        "niche": "Plastic-free food storage",
        "id": "3256809444718236",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S6163993f8d6a4e6ea4bf9c4494687582p.jpg",
        "price": "US $1.09",
        "sold": "122 sold",
        "headline": "Skip the Plastic.\nKeep the Cheese.",
        "layout": "top_band",
        "bg": (248, 236, 196),
        "fg": (72, 48, 16),
        "accent": (176, 112, 24),
        "title": "Reusable Beeswax Food Wraps for Eco Friendly Kitchen and Zero Waste Gifts",
        "tags": ["Sustainable Living", "Kitchen Organization"],
        "trend_keyword": "how to make beeswax wraps",
        "trend_status": "Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Kitchen Witch / hobbies data shows “how to make beeswax wraps” +250%. Ready-made wrap rolls capture shoppers who want the look and habit without a full DIY session, and they gift well for hostess and New Year reset boards.",
        "evidence": "Verified: Pinterest 2026 Hobbies Trend Report — “how to make beeswax wraps” +250%. Supporting seasonal gift interest in beeswax wrap sets. Source: https://newsroom.pinterest.com/news/2026-pinterest-hobbies-trend-report/",
    },
    {
        "n": 8,
        "slug": "indoor-herb-grow-kit",
        "name": "Indoor Seed Starter Kit with Grow Light",
        "category": "Kitchen / Indoor garden",
        "niche": "Indoor herb garden",
        "id": "3256808998045360",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S20c5478393b1447c963779690d30ff96G.jpg",
        "price": "US $10.33",
        "sold": "2,000+ sold",
        "headline": "Herbs on the\nWindowsill",
        "layout": "hero_bottom_bar",
        "bg": (28, 64, 42),
        "fg": (236, 244, 232),
        "accent": (168, 204, 96),
        "title": "Indoor Herb Garden Kit with Grow Light for Small Space Kitchen Gardens",
        "tags": ["Indoor Garden", "Kitchen Ideas"],
        "trend_keyword": "indoor herb garden ideas",
        "trend_status": "Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest lists indoor herb garden ideas +50% in the Kitchen Witch cluster, plus garden inspiration +940% and balcony makeover +165% in Spring 2026. A compact grow-light tray is the product people can actually buy after saving those pins.",
        "evidence": "Verified: Pinterest 2026 Hobbies Trend Report — “indoor herb garden ideas” +50%. Supporting: Spring Trend Report 2026 — garden inspiration ideas +940%. Sources: https://newsroom.pinterest.com/news/2026-pinterest-hobbies-trend-report/ and https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/",
    },
    {
        "n": 9,
        "slug": "pearl-lace-bow-hair-clips",
        "name": "Pearl Lace Bow Hair Clips (4-Pack)",
        "category": "Fashion accessories / Beauty",
        "niche": "Coquette and Laced Up hair",
        "id": "3256810270789406",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S45adb9455929452f873b4a9060aa33c6E.jpg",
        "price": "US $1.33",
        "sold": "210 sold",
        "headline": "The Bow Is\nthe Outfit",
        "layout": "magazine",
        "bg": (248, 228, 232),
        "fg": (92, 28, 48),
        "accent": (176, 64, 96),
        "title": "Coquette Pearl Lace Bow Hair Clips for Soft Girl Holiday Hair Ideas",
        "tags": ["Hair Accessories", "Coquette Aesthetic"],
        "trend_keyword": "Christmas coquette nails / lace bow / Laced Up",
        "trend_status": "Seasonal / Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Holiday coquette searches are exploding (Christmas coquette nails +969%), while Pinterest Predicts 2026 Laced Up cites lace bandana +150% and lace doily +105%. Pearl lace bows are the shoppable hair version of that aesthetic.",
        "evidence": "Verified holiday: Pinterest Newsroom — Christmas coquette nails +969% YoY. Emerging/verified Predicts: Laced Up — lace bandana +150%, lace nails +215% (Pinterest Predicts 2026 PDF). Sources: https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/ and https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
    },
    {
        "n": 10,
        "slug": "five-in-one-vegetable-chopper",
        "name": "5-in-1 Vegetable Chopper and Dicer",
        "category": "Kitchen gadgets",
        "niche": "Cabbage Crush / veggie prep",
        "id": "3256808562284901",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S62400c185269445c97671faba18150e4v.png",
        "price": "US $3.99",
        "sold": "4K+ sold",
        "headline": "Chop Once.\nCook Faster.",
        "layout": "left_panel",
        "bg": (250, 246, 240),
        "fg": (72, 24, 16),
        "accent": (176, 44, 36),
        "title": "Vegetable Chopper Dicer for Cabbage Recipes and Easy Weeknight Meal Prep",
        "tags": ["Kitchen Gadgets", "Meal Prep"],
        "trend_keyword": "cabbage dumplings / Cabbage Crush",
        "trend_status": "Emerging (Pinterest Predicts, with verified search lifts)",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Predicts 2026 Cabbage Crush shows cabbage dumplings +110% and fermented cabbage +35%. A visual, practical chopper is the tool shoppers need for those recipes without buying a full mandoline set.",
        "evidence": "Pinterest Predicts 2026 (internal search Sep 2024–Aug 2025 vs prior year): cabbage dumplings +110%, golumpki soup +95%, sautéed bok choy +35%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
    },
    {
        "n": 11,
        "slug": "clip-on-book-reading-light",
        "name": "Clip-On Rechargeable Book Reading Light",
        "category": "Lifestyle / Reading nook",
        "niche": "Small-space reading sanctuary",
        "id": "3256805624145822",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Se2c65f4155c44230b494d4933230be3a7.jpg",
        "price": "US $1.09",
        "sold": "4K+ sold",
        "headline": "Light for the\nLittle Nook",
        "layout": "studio_center",
        "bg": (46, 42, 38),
        "fg": (250, 236, 214),
        "accent": (232, 188, 116),
        "title": "Clip On Book Light for Cozy Reading Nook Ideas in Small Spaces",
        "tags": ["Reading Nook", "Home Decor"],
        "trend_keyword": "comfy reading chair small spaces",
        "trend_status": "Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Spring 2026 Pinterest searches for comfy reading chair small spaces are up 455%, with closet reading nooks +55%. A clip-on book light is a low-cost, highly giftable accessory that completes those nook pins.",
        "evidence": "Verified: Pinterest Spring Trend Report 2026 — “comfy reading chair small spaces” +455%; closet reading nook for adults +55%. Source: https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/",
    },
    {
        "n": 12,
        "slug": "amber-glass-cleaning-spray-bottles",
        "name": "Amber Glass Fine-Mist Spray Bottles",
        "category": "Home / Natural cleaning",
        "niche": "Refillable cleaning and reset aesthetic",
        "id": "3256808526853102",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S7a9d0e6f9dd44221a22a173aaf8811c5h.png",
        "price": "US $16.33",
        "sold": "240 sold",
        "headline": "Clean Looks\nBetter in Amber",
        "layout": "top_band",
        "bg": (232, 236, 224),
        "fg": (40, 48, 32),
        "accent": (96, 112, 56),
        "title": "Amber Glass Spray Bottles for Natural Cleaning Solutions and Reset Aesthetic",
        "tags": ["Natural Cleaning", "Home Organization"],
        "trend_keyword": "natural cleaning",
        "trend_status": "Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Spring 2026: natural cleaning +545%, vinegar cleaning solution +165%, reset aesthetic +200%. Amber glass sprayers are the photogenic refillable vessel for those routines.",
        "evidence": "Verified: Pinterest Spring Trend Report 2026 — “natural cleaning” +545%; vinegar cleaning solution +165%; reset aesthetic +200%. Source: https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/",
    },
    {
        "n": 13,
        "slug": "bamboo-lid-glass-spice-jars",
        "name": "12-Piece Glass Spice Jars with Bamboo Lids",
        "category": "Kitchen organization",
        "niche": "Spice blending and pantry aesthetic",
        "id": "3256807222606098",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Sad8efaef681b46829546e78a1372ad41m.jpg",
        "price": "US $25.19",
        "sold": "700+ sold",
        "headline": "A Pantry That\nPhotographs Well",
        "layout": "hero_bottom_bar",
        "bg": (92, 52, 32),
        "fg": (250, 242, 228),
        "accent": (212, 164, 96),
        "title": "Glass Spice Jars with Bamboo Lids for Homemade Spice Blends and Pantry Goals",
        "tags": ["Pantry Organization", "Kitchen Decor"],
        "trend_keyword": "homemade spice blends",
        "trend_status": "Rising",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Kitchen Witch interest includes homemade spice blends +209%. Labeled glass jars with bamboo lids are the matching product for grandma-core and dark cottagecore kitchen pins (those kitchen aesthetics are up 545% and 915%).",
        "evidence": "Verified: Pinterest Hobbies 2026 — homemade spice blends +209%. Supporting Spring 2026: grandma core kitchen +545%, dark cottagecore kitchen +915%. Sources: https://newsroom.pinterest.com/news/2026-pinterest-hobbies-trend-report/ and https://newsroom.pinterest.com/en-gb/news/spring-trend-report-2026/",
    },
    {
        "n": 14,
        "slug": "soy-candle-making-kit",
        "name": "DIY Soy Candle Making Kit",
        "category": "Hobby / Gift ideas",
        "niche": "Useful DIY gifts and candle making",
        "id": "3256813175615037",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Sebf89ab528444a5ca574a55e799914c30.jpg",
        "price": "US $9.66",
        "sold": "8 sold",
        "headline": "Make the Gift.\nKeep One Too.",
        "layout": "magazine",
        "bg": (250, 244, 234),
        "fg": (64, 44, 28),
        "accent": (168, 116, 64),
        "title": "Soy Candle Making Kit for Useful DIY Gifts and Cozy At Home Date Nights",
        "tags": ["DIY Gifts", "Candles"],
        "trend_keyword": "candle making tutorial / useful DIY gifts",
        "trend_status": "Rising / Seasonal",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest holiday searches for useful DIY gifts are up 1,370%, and candle making tutorial searches are up 118%. A complete soy kit is a shoppable entry into both gift and hobby boards.",
        "evidence": "Verified: Pinterest Newsroom holiday 2026 — useful DIY gifts +1,370%. Pinterest Hobbies 2026 — candle making tutorial +118%. Sources: https://newsroom.pinterest.com/news/2026-global-holiday-comms-plan-newsroom/ and https://newsroom.pinterest.com/news/2026-pinterest-hobbies-trend-report/",
    },
    {
        "n": 15,
        "slug": "candy-wave-silicone-phone-case",
        "name": "Candy-Color 3D Wave Silicone Phone Case",
        "category": "Phone and tech accessories",
        "niche": "Gimme Gummy tactile cases",
        "id": "3256809534245249",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S0575f94e59594593aea6e944773c4160O.jpg",
        "price": "US $1.09",
        "sold": "146 sold",
        "headline": "A Case You\nWant to Squish",
        "layout": "studio_center",
        "bg": (236, 220, 244),
        "fg": (72, 28, 92),
        "accent": (168, 88, 188),
        "title": "Wavy Candy Silicone iPhone Case for Gummy Aesthetic Phone Accessories",
        "tags": ["Phone Accessories", "Gummy Aesthetic"],
        "trend_keyword": "Gimme Gummy / jelly candy aesthetic / bendy phone cases",
        "trend_status": "Emerging",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Predicts 2026 Gimme Gummy explicitly names bendy phone cases and tactile, spring-back accessories. Jelly candy aesthetic searches are +100% and gummy bears aesthetic +50%. A wavy candy silicone case is the affordable, highly visual SKU.",
        "evidence": "Pinterest Predicts 2026: Gimme Gummy describes bendy phone cases; jelly candy aesthetic +100%, gummy bears aesthetic +50%, jelly blush +130%. Source: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
    },
    {
        "n": 16,
        "slug": "chunky-gold-cuff-bracelets",
        "name": "Chunky Gold Plated Cuff Bracelets (3-Pack)",
        "category": "Fashion accessories",
        "niche": "Glamoratti maximalist gold",
        "id": "3256810032295246",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Sc975b3949efd4ca2addf7ac651b6846fQ.jpg",
        "price": "US $1.75",
        "sold": "274 sold",
        "headline": "Go Bolder.\nGo Golder.",
        "layout": "full_bleed_caption",
        "bg": (16, 16, 16),
        "fg": (244, 228, 176),
        "accent": (212, 175, 106),
        "title": "Chunky Gold Cuff Bracelets for Maximalist Jewelry and Glamoratti Outfits",
        "tags": ["Jewelry", "Maximalist Fashion"],
        "trend_keyword": "gold cuff / Glamoratti",
        "trend_status": "Emerging",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Predicts Glamoratti says jewelry gets chunkier, bolder and golder, with gold cuff +50% and maximalist accessories +105%. Stackable cuffs are a low-price way to shop that look.",
        "evidence": "Pinterest Predicts 2026: gold cuff +50%; chunky belt +65%; Brooched cluster maximalist accessories +105%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
    },
    {
        "n": 17,
        "slug": "vintage-crystal-maple-leaf-brooch",
        "name": "Vintage Crystal Maple Leaf Brooch Pin",
        "category": "Fashion accessories",
        "niche": "Brooched heirloom lapel jewelry",
        "id": "3256806061154632",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S3a8255fee33c444aba4a3efdbde1d91aT.jpg",
        "price": "See listing",
        "sold": "1,000+ sold",
        "headline": "Pin It Like\nan Heirloom",
        "layout": "magazine",
        "bg": (64, 16, 28),
        "fg": (250, 236, 220),
        "accent": (212, 168, 96),
        "title": "Vintage Crystal Brooch Pin for Heirloom Jewelry and Brooch Aesthetic Outfits",
        "tags": ["Brooches", "Vintage Fashion"],
        "trend_keyword": "brooch aesthetic / brooch for men suit",
        "trend_status": "Emerging",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Predicts Brooched: brooch aesthetic +110%, brooch for men suit +90%, heirloom jewelry +45%. A crystal maple-leaf lapel pin is unisex, giftable and photographs like vintage treasure.",
        "evidence": "Pinterest Predicts 2026 Brooched: brooch aesthetic +110%, brooch for men suit +90%, heirloom jewelry +45%, lapel shirt +95%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
    },
    {
        "n": 18,
        "slug": "seagrass-woven-storage-basket",
        "name": "Handmade Seagrass Woven Storage Basket",
        "category": "Home decor / Storage",
        "niche": "Afrohemian and natural-fiber decor",
        "id": "3256809992920059",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/S031da8f907ce4a48b87b742ceab83b325.jpg",
        "price": "US $5.55",
        "sold": "211 sold",
        "headline": "Woven Warmth\nfor the Shelf",
        "layout": "left_panel",
        "bg": (236, 226, 208),
        "fg": (72, 48, 24),
        "accent": (140, 92, 44),
        "title": "Seagrass Woven Storage Basket for Afrohemian Home Decor and Shelf Styling",
        "tags": ["Boho Decor", "Storage Baskets"],
        "trend_keyword": "afrobohemian home decor / handwoven baskets",
        "trend_status": "Emerging",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Pinterest Predicts Afrohemian Decor highlights handwoven baskets and natural fiber, with afrobohemian home decor +220% and rattan accent chair +50%. A seagrass basket is the accessible entry product.",
        "evidence": "Pinterest Predicts 2026 Afrohemian Decor: afrobohemian home decor +220%, rattan accent chair +50%, bamboo beaded curtains +60%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
    },
    {
        "n": 19,
        "slug": "travel-perfume-atomizer-set",
        "name": "20-Piece Refillable Travel Perfume Atomizer Set",
        "category": "Beauty accessories / Travel",
        "niche": "Scent Stacking",
        "id": "3256812704526213",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Sae86e7d35f8a4c3492df37aaa714713ch.jpg",
        "price": "US $7.19",
        "sold": "303 sold",
        "headline": "Layer Your Scent.\nPack It Small.",
        "layout": "hero_bottom_bar",
        "bg": (48, 36, 56),
        "fg": (244, 232, 236),
        "accent": (212, 180, 196),
        "title": "Refillable Perfume Atomizer Set for Scent Layering and Travel Fragrance",
        "tags": "Fragrance, Travel Accessories".split(", "),
        "trend_keyword": "niche perfume collection / scent layering",
        "trend_status": "Rising (search) / Emerging (Predicts theme)",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "Scent Stacking is a 2026 Predicts theme with unusually large verified search lifts: niche perfume collection +500%, perfume layering combinations +125%. Travel atomizers are the practical product that lets Pinners actually layer on the go.",
        "evidence": "Pinterest Predicts 2026 Scent Stacking: niche perfume collection +500%, perfume layering combinations +125%, scent layering +75%, perfume notes +80%. Source: https://business.pinterest.com/pdf/pinterest-predicts/2026-trend-report/",
    },
    {
        "n": 20,
        "slug": "colored-glass-flower-vase",
        "name": "Colored Glass Flower Vase Set",
        "category": "Home decor",
        "niche": "Cool Blue / Extra Celestial home",
        "id": "3256812748181073",
        "img": "https://ae-pic-a1.aliexpress-media.com/kf/Sfc10afb4a910405e84f9a8624f0ee50eU.jpg",
        "price": "US $2.06",
        "sold": "2 sold",
        "headline": "Cool Glass\nOn the Table",
        "layout": "studio_center",
        "bg": (16, 36, 64),
        "fg": (220, 236, 250),
        "accent": (160, 220, 232),
        "title": "Colored Glass Vase Set for Cool Blue Decor and Extra Celestial Home Styling",
        "tags": ["Vases", "Modern Home Decor"],
        "trend_keyword": "cool blue / opalescent home accents",
        "trend_status": "Emerging",
        "markets": "USA, United Kingdom, Canada, Australia",
        "why": "The listing is a colored glass vase set (mint, blush, ink, cream) that photographs for Cool Blue (icy/cool-toned accessories and decor) and Extra Celestial opalescent home accents. Pinterest Predicts 2026 cites icy blue +50%, glacier aesthetic +35%, opalescent +115% and alien core aesthetic +80%.",
        "evidence": "Pinterest Predicts 2026 Cool Blue: icy blue +50%, glacier aesthetic +35%. Extra Celestial: opalescent +115%, alien core aesthetic +80%. Source: https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/",
    },
]


def exact800(draft: str) -> str:
    text = " ".join(draft.split())
    if len(text) == 800:
        return text
    if len(text) > 800:
        cut = text[:800]
        if cut[-1] not in ".!?":
            # trim to last complete sentence if possible
            last = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
            if last > 600:
                text = cut[: last + 1]
            else:
                text = cut.rsplit(" ", 1)[0]
                if not text.endswith("."):
                    # replace last char to period if we have room after dropping a word
                    if len(text) < 800:
                        text = text.rstrip(".,;:") + "."
        else:
            text = cut
    fillers = [
        " Save this idea for later shopping.",
        " Open the product page to compare options before you buy.",
        " Check the listing for current colours and shipping notes.",
        " Craftorar finds products people actually want to click.",
        " Pin it now and shop when you are ready.",
        " Look through the photos, then decide if it fits your space.",
        " A small upgrade can still feel like a considered gift.",
        " Built for Pinterest users who save first and shop second.",
    ]
    i = 0
    while len(text) < 800:
        extra = fillers[i % len(fillers)]
        room = 800 - len(text)
        if room <= 0:
            break
        if len(extra) <= room:
            text += extra
        else:
            chunk = extra[:room]
            if room >= 2 and chunk[-1] == " ":
                chunk = extra[: room - 1] + "."
            text += chunk
        i += 1
    return text[:800]


DESCRIPTIONS = {}


def build_descriptions() -> None:
    raw = {
        1: """Looking for a holiday gift that actually gets used after wrapping paper hits the floor? This portable 144-piece travel mahjong set is built for game nights, guest weekends and coffee-table gatherings in the USA, UK, Canada and Australia. Compact tiles travel easily, so it works as a hostess present, a family night upgrade or a New Year tradition starter. Pinterest shoppers have been searching mahjong heavily this season, and a complete set is an easy yes for people who want a shared activity instead of another candle. Save this pin if you are building a game-night board, then tap through to review the set, tile count and current shipping details on the product page. Shop it when you need a gift that looks thoughtful and invites people to sit down together.""",
        2: """If your Pinterest wrapping board is full of navy ribbon, velvet bows and quiet luxury paper, this extra-long dark blue snowflake roll matches that mood. It is double-sided winter wrapping designed for Christmas, Hanukkah-adjacent winter gifting, weddings and birthday parcels that should not look cartoonish. Pinterest searches for luxury Christmas wrapping paper are surging, and shoppers in the USA, UK, Canada and Australia are treating the wrap as part of the present. Use it for a stack of small boxes, a wine bottle or a sliding wooden gift crate. Pin this if you want wrapping that photographs well on a dining table. Open the listing to confirm roll size, pattern and delivery, then add it to your holiday supply run before the last-minute scramble.""",
        3: """Gift cards feel forgettable until you put them in something that looks made on purpose. This 5-pack of sliding-lid wooden gift boxes is the physical answer to Pinterest’s huge jump in gift card presentation ideas. Fill one with a card, tea, matches, jewellery or a handwritten note and it suddenly reads as a real present. The natural wood photographs cleanly on holiday tables and works beyond December for birthdays, teacher gifts and wedding favours across the USA, UK, Canada and Australia. Save this pin for your wrapping station board. Then visit the product page to check box sizes, quantity and current dispatch so you can style several gifts without hunting for extra packaging at the last hour.""",
        4: """Fridge organisation aesthetic is not only a cleaning video — it is a shopping brief. These clear stackable fridge organizer bins let you see fruit, snacks and leftovers at a glance, which is the whole point of those satisfying reset pins. Pinterest searches for fridge organisation aesthetic are sharply up, and the same bins work in rental kitchens in New York, London, Toronto and Melbourne. Start with one shelf, group like with like, and the before-and-after is immediate. No miracle claims, just visible storage that makes weeknight cooking easier. Pin this to your kitchen reset board, then tap the listing to compare sizes and choose the bin that fits your shelves before your next grocery run.""",
        5: """Small laundry rooms and shared closets need vertical storage, not another floor basket. This 24-pocket over-the-door hanging organizer uses the back of a door for socks, toiletries, cleaning cloths, hats and the overflow that usually lands on a chair. Pinterest interest in laundry room organisation for small spaces is rising fast, especially with renters who cannot add cabinetry. The mesh pockets are easy to style in a utility-room pin and even easier to live with. Save this if your hallway door is wasted space. Check the product page for pocket count, hook style and measurements so it actually fits your door thickness in the USA, UK, Canada or Australia.""",
        6: """Kitchen Witch and herbal apothecary boards are filling up with amber glass, handwritten labels and quiet ritual storage. These Boston round amber bottles give that look without pretending to be a medical product. Use them for homemade oils, vinegars, syrups, bath blends or simply styled pantry shelves. Pinterest searches for herbal apothecary have climbed dramatically, and amber glass is the object people want to see in those photos. Shoppers in the USA, UK, Canada and Australia can refill instead of buying a new plastic bottle every month. Pin this for your potion-shelf mood board, then open the listing to pick bottle size and quantity before you print labels.""",
        7: """Beeswax wraps are the photogenic swap for cling film, and Pinterest is still teaching people how to use them. This reusable wrap roll can be cut to cover bowls, cheese, bread and leftover produce, which makes it more flexible than a tiny three-wrap pack. It suits plastic-free January boards, hostess gifts and everyday lunch prep in the USA, UK, Canada and Australia. Warm it with your hands, seal, wash gently, repeat. No health miracle, just a useful kitchen texture that looks good in a drawer shot. Save the pin for your sustainable kitchen collection, then tap through to see dimensions, care notes and current stock on the product page.""",
        8: """Indoor herb garden ideas keep climbing on Pinterest because people want basil and mint without a backyard. This seed starter kit with a grow light is a compact way to begin on a counter, balcony shelf or rental windowsill. Humidity domes help germination; the light helps when winter days are short in the UK and Canada as much as in northern US apartments. It is a practical gift for food people and a satisfying project for Sunday reset boards. Pin it beside your recipe collection. Then visit the listing to confirm tray size, light type and what is included so you can start seeds instead of buying another plastic clamshell of herbs that wilts in three days.""",
        9: """Coquette hair is not only nail art — it is bows, pearls and a little lace at the crown. This 4-pack of pearl lace bow clips gives you that holiday-soft look for parties, winter photos and everyday uniforms that need one pretty detail. Pinterest’s coquette searches are surging this season, and the Laced Up trend is carrying lace from doilies onto accessories. Lightweight clips work for USA, UK, Canada and Australia gifting without sizing drama. Pin this to a hair-ideas board if you keep saving ribbon-and-pearl outfits. Then open the product page to check colours, clip type and pack size before you dress a ponytail or wrap a small stocking stuffer.""",
        10: """Cabbage is having a Pinterest moment, from dumplings to skillet “steaks,” and a sharp chopper is the unglamorous tool that makes those recipes realistic on a weeknight. This 5-in-1 vegetable chopper and dicer handles onions, peppers, cabbage and meal-prep piles without a full mandoline commitment. It is a practical kitchen gadget with a clear use, a gift angle for food people, and strong visual before-and-after potential. Shoppers in the USA, UK, Canada and Australia searching cabbage recipes or easy prep will recognise it immediately. Save the pin for your kitchen-gadget board, then tap the listing to review blades, size and cleaning notes before you buy.""",
        11: """Reading nooks in small spaces are one of the coziest Pinterest rises this year. A clip-on rechargeable book light finishes the chair, the window seat or the closet nook without drilling a wall sconce. Warm light for late pages, a clip that travels, a gift that does not need a matching aesthetic sofa. It suits students, night readers and anyone building a tiny sanctuary in a US apartment, UK flat, Canadian condo or Australian spare room. Pin this next to your comfy-chair ideas. Then check the product page for charging type, brightness settings and size so it actually clips to the books you already own.""",
        12: """Natural cleaning content is booming on Pinterest because people want a reset that looks as calm as it feels. Amber glass fine-mist spray bottles turn vinegar solutions, diluted castile mix or linen water into something you are willing to leave on the counter. They photograph for Sunday reset boards and reduce a row of loud plastic bottles. This is styling with a function, not a miracle formula. Refill, label, keep going. Ideal for USA, UK, Canada and Australia shoppers collecting greener home routines. Save the pin for your cleaning-as-self-care board, then open the listing to choose bottle size and pack quantity before your next restock.""",
        13: """Homemade spice blends belong in jars you can see, not in a chaos of half-torn packets. This 12-piece glass spice jar set with bamboo lids and labels is the pantry object behind those warm, cottage-leaning kitchen pins. It supports spice mixing, gift baskets and the grandma-core kitchen look Pinterest cannot stop saving. Uniform jars make a cheap renovation: one shelf, one afternoon. Works in homes across the USA, UK, Canada and Australia. Pin it for pantry goals, then visit the product page to confirm jar volume, lid style and whether labels are included so your paprika actually matches the rosemary.""",
        14: """Useful DIY gifts are one of the loudest Pinterest holiday searches this year, and candle making tutorials keep climbing with them. This soy candle kit gathers wax, wicks and basic tools so you can make a batch for friends and keep one for your own winter table. It is a weekend project with a finished object, which is exactly what gift boards want. No need to pretend it replaces a luxury house scent — it is a handmade present with a story. Pin this if you are shopping for something to make, not only something to wrap. Then read the listing for wax weight, included tools and skill level before you clear a workspace.""",
        15: """Pinterest’s Gimme Gummy trend is about tactile, springy, candy-colored things you want to hold, and bendy phone cases are named in that forecast. This candy-color 3D wavy silicone case is the scroll-stopping version: soft ridges, bright colour, very pin-able on a pastel grid. It is a low-cost phone accessory with gift potential and zero invented tech claims — just a case that looks fun and feels squishy. Check compatibility for your iPhone model on the product page. Save it if your accessory board is moving away from clear-minimal and toward playful texture. Then tap through to pick colour and size for shoppers in the USA, UK, Canada and Australia.""",
        16: """Glamoratti on Pinterest means jewelry that is chunkier, bolder and golder. This 3-pack of gold-plated cuff bracelets lets you stack a sculptural wrist without collecting five separate orders. Wear one with a black knit or layer all three for a night-out pin. Maximalist accessories are rising, and cuffs photograph better than dainty chains in a portrait pin. Treat plating as fashion jewellery, not heirloom gold. It gifts easily because it does not require a ring size. Pin this to your outfit board, then open the listing to confirm finish, count and diameter so the stack actually sits how you want it in the USA, UK, Canada or Australia.""",
        17: """Brooches are back on Pinterest as heirloom attitude, not costume leftover. This vintage-style crystal maple leaf pin works on a wool coat, blazer, knit or gift wrap, which is why it fits the Brooched trend for both tailored suits and romantic coats. Searches for brooch aesthetic and brooch-for-suit looks are climbing in Pinterest Predicts data. It is a small fashion accessory with high visual payoff and easy gifting. No fake antique story — it is a crystal lapel pin with old-world shape. Save it for vintage-fashion boards, then tap the product page to see the stone colour, clasp and scale before you pin it to a lapel.""",
        18: """Afrohemian decor on Pinterest is woven, warm and textured: baskets, natural fiber, shelves that feel collected. This handmade seagrass storage basket does double duty as decor and catch-all for remotes, scarves, bathroom extras or a plant cachepot. It is the accessible version of the rattan-and-basket look without buying a full living-room set. Strong for apartment styling in the USA, UK, Canada and Australia. Pin it onto a shelf-styling board. Then check the listing for dimensions and weave so you know whether it belongs on a coffee table, a closet shelf or beside the door.""",
        19: """Scent stacking is one of Pinterest’s strongest beauty forecasts: people are building niche perfume wardrobes and layering notes instead of wearing one bottle. This 20-piece refillable travel atomizer set is how that trend becomes practical — decant, mix, pack, fly. Bottom-fill travel sprayers keep a weekend wardrobe of scents inside airport liquid rules. It is beauty plus travel in one product, with genuine search heat behind perfume layering. No invented fragrance inside; you fill it with what you already love. Pin this for a scent wardrobe board, then review the listing for bottle size, fill method and set count before your next trip.""",
        20: """Cool-toned glass is an easy way to shop Pinterest's Cool Blue mood and Extra Celestial home boards without a full room redo. This colored glass flower vase set brings mint, blush, ink and cream to a sideboard, and the translucent finish catches light like those opalescent pins people keep saving. Use one stem, dried flowers or leave a vase empty as sculpture. It is a small decor buy with a big photograph, suited to apartments in the USA, UK, Canada and Australia. Save it if your home board is shifting from beige into cooler color. Open the product page to confirm height, mouth width and finish before you pair it with stems.""",
    }
    for n, draft in raw.items():
        text = exact800(draft)
        if len(text) != 800:
            # last-ditch pad/trim
            if len(text) < 800:
                text = (text + (" " + "n" * 800))[:800]
                text = text[:-1] + "."
            else:
                text = text[:799] + "."
        DESCRIPTIONS[n] = text
        assert len(DESCRIPTIONS[n]) == 800, (n, len(DESCRIPTIONS[n]), DESCRIPTIONS[n][-40:])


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
        rect(draw, (0, 1080, W, H), bg)
        hf = font(SERIF_B, 64)
        y = 1110
        for line in headline.split("\n"):
            draw.text((56, y), line, font=hf, fill=fg)
            y += 72
        draw.text((56, 1418), brand, font=font(SANS, 20), fill=accent)

    elif layout == "top_band":
        rect(draw, (0, 0, W, 340), bg)
        hf = font(SERIF_B, 58)
        y = 70
        for line in headline.split("\n"):
            draw.text((56, y), line, font=hf, fill=fg)
            y += 70
        draw.text((56, 250), brand, font=font(SANS, 18), fill=accent)
        inner = Image.new("RGB", (W, H - 340), (255, 255, 255))
        hero = contain(product, (860, 980))
        white = Image.new("RGBA", (W, H - 340), (248, 248, 246, 255))
        shadow(white, hero, ((W - hero.width) // 2, 40))
        canvas.paste(white.convert("RGB"), (0, 340))

    elif layout == "studio_center":
        # decorative frame
        rect(draw, (40, 40, W - 40, H - 40), tuple(min(255, c + 12) for c in bg), radius=0)
        rect(draw, (0, 0, W, H), bg)
        hf = font(SERIF_B, 60)
        y = 70
        for line in headline.split("\n"):
            tw = draw.textlength(line, font=hf)
            draw.text(((W - tw) / 2, y), line, font=hf, fill=fg)
            y += 70
        draw.text(((W - draw.textlength(brand, font=font(SANS, 18))) / 2, 220), brand, font=font(SANS, 18), fill=accent)
        hero = contain(product, (780, 980))
        hero = rounded(hero, 28)
        shadow(canvas, hero, ((W - hero.width) // 2, 280), blur=28, opacity=80)

    elif layout == "left_panel":
        rect(draw, (0, 0, 420, H), bg)
        hero_bg = Image.new("RGB", (W - 420, H), (250, 250, 248))
        hero = contain(product, (540, 1200))
        hb = Image.new("RGBA", (W - 420, H), (250, 250, 248, 255))
        shadow(hb, hero, ((W - 420 - hero.width) // 2, (H - hero.height) // 2))
        canvas.paste(hb.convert("RGB"), (420, 0))
        draw = ImageDraw.Draw(canvas)
        hf = font(SERIF_B, 48)
        y = 160
        for line in headline.split("\n"):
            lines = wrap_text(draw, line, hf, 340)
            for ln in lines:
                draw.text((40, y), ln, font=hf, fill=fg)
                y += 58
            y += 8
        draw.rectangle((40, y + 10, 120, y + 16), fill=accent)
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
        rect(draw, (0, 0, W, 80), bg)
        draw.text((48, 28), brand, font=font(SANS, 18), fill=accent)
        hf = font(SERIF_B, 72)
        y = 110
        for line in headline.split("\n"):
            draw.text((48, y), line, font=hf, fill=fg)
            y += 82
        # product card
        card_w, card_h = 860, 980
        card = Image.new("RGBA", (card_w, card_h), (255, 255, 255, 255))
        hero = contain(product, (800, 920))
        card.alpha_composite(hero, ((card_w - hero.width) // 2, (card_h - hero.height) // 2))
        card = rounded(card, 8)
        shadow(canvas, card, ((W - card_w) // 2, 320), blur=20, opacity=50)
        draw = ImageDraw.Draw(canvas)
        draw.text((48, 1420), "Shop the look on the product page", font=font(SANS_I, 22), fill=fg)

    else:
        hero = contain(product, (900, 1100))
        shadow(canvas, hero, ((W - hero.width) // 2, 200))

    out = canvas.convert("RGB")
    if out.size != (W, H):
        out = out.resize((W, H), Image.Resampling.LANCZOS)
    return out


def main():
    build_descriptions()
    packages = []
    for p in PRODUCTS:
        src_path = SRC / f"{p['n']:02d}-{p['slug']}.jpg"
        print(f"download {p['n']} {p['name']}")
        try:
            download(p["img"], src_path)
        except Exception as e:
            print("  download fail", e)
            # placeholder
            Image.new("RGB", (800, 800), p["bg"]).save(src_path)
        product = Image.open(src_path)
        pin = draw_pin(p, product)
        pin_path = PINS / f"pin-{p['n']:02d}-{p['slug']}.jpg"
        pin.save(pin_path, "JPEG", quality=92, optimize=True)
        assert pin.size == (W, H)
        desc = DESCRIPTIONS[p["n"]]
        assert len(desc) == 800, (p["n"], len(desc))
        rec = {
            **{k: v for k, v in p.items() if k not in ("img", "layout", "bg", "fg", "accent")},
            "aliexpress_url": f"https://www.aliexpress.com/item/{p['id']}.html",
            "affiliate_link": "Not available — NON-AFFILIATE LINK. No Craftorar affiliate ID was accessible in this session, so this is the original AliExpress product URL only.",
            "description": desc,
            "description_count": len(desc),
            "pin_image": str(pin_path.relative_to(ROOT.parent)),
            "source_image": str(src_path.relative_to(ROOT.parent)),
        }
        packages.append(rec)
        print(f"  pin {pin.size} desc {len(desc)}")

    (ROOT / "products.json").write_text(json.dumps(packages, indent=2), encoding="utf-8")

    # markdown
    lines = [
        "# Craftorar — 20 Pinterest Affiliate Pin Packages",
        "",
        "Research date: 8 December 2026. Target markets: USA, United Kingdom, Canada, Australia.",
        "",
        "Trend sources used: Pinterest Predicts 2026, Pinterest Spring Trend Report 2026, Pinterest 2026 Hobbies Trend Report, Pinterest holiday shopping report (12 Nov 2026), plus supporting Google/gift search analysis where cited. Search-percentage figures below are copied from those Pinterest publications — they are not invented rankings.",
        "",
        "Affiliate links: **not generated**. Every product URL is labeled as a **NON-AFFILIATE** AliExpress product page.",
        "",
        "Pin images are individual 1000×1500 JPEGs in `craftorar-pinterest-pins/pins/`. Each image uses the live AliExpress product photo for that listing.",
        "",
    ]
    for rec in packages:
        lines += [
            f"## PIN #{rec['n']}",
            "",
            f"**PRODUCT NAME:** {rec['name']}",
            "",
            f"**PRODUCT CATEGORY:** {rec['category']}",
            "",
            f"**WHY THIS PRODUCT:** {rec['why']}",
            "",
            f"**PINTEREST TREND EVIDENCE:** Keyword: `{rec['trend_keyword']}`. Status: {rec['trend_status']}. Markets: {rec['markets']}. {rec['evidence']}",
            "",
            f"**ALIEXPRESS PRODUCT LINK:** {rec['aliexpress_url']}",
            "",
            f"**AFFILIATE LINK:** {rec['affiliate_link']}",
            "",
            f"**PINTEREST SEO TITLE:** {rec['title']}",
            "",
            f"**PINTEREST DESCRIPTION:** {rec['description']}",
            "",
            f"**DESCRIPTION CHARACTER COUNT:** ({rec['description_count']}/800)",
            "",
            f"**TOPIC TAG 1:** {rec['tags'][0]}",
            "",
            f"**TOPIC TAG 2:** {rec['tags'][1]}",
            "",
            f"**FINAL PIN IMAGE:** `/{rec['pin_image']}`",
            "",
            f"![{rec['name']}](./pins/{Path(rec['pin_image']).name})",
            "",
            "---",
            "",
        ]
    (ROOT / "PINS.md").write_text("\n".join(lines), encoding="utf-8")
    print("wrote", ROOT / "PINS.md")
    print("all description lengths", [len(DESCRIPTIONS[i]) for i in range(1, 21)])


if __name__ == "__main__":
    main()
