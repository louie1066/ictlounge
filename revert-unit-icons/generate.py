#!/usr/bin/env python3
"""Fixwise site generator.

Reads guides.csv and writes a complete static site to build/:
one page per guide, paginated category pages, the home page,
search-index.json and sitemap.xml.

Run:  python3 generate.py

Only rows with status "published" are built. The build stops with a
list of problems if a published row is incomplete, so nothing broken
or unchecked goes live.
"""

import csv
import hashlib
import html
import json
import math
import re
import shutil
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote

ROOT =Path(__file__).resolve().parent
CSV_FILE = ROOT / "guides.csv"
LAYOUT_FILE = ROOT / "templates" / "layout.html"
LESSON_DIR = ROOT / "content" / "lessons"   # teaching lessons converted from the old site
LESSONS_FILE = LESSON_DIR / "lessons.json"
OUT_DIR = ROOT / "build"
SITE_URL = "https://fixwise-guides.netlify.app"  # replace with your real domain

PAGE_SIZE = 12                      # guides per category page
LATEST_COUNT = 6                    # guides shown on the home page
SAFETY_CATEGORIES = set()  # add a category key here if its guides need a safety warning and a recorded check

# ICT Lounge courses. Each key is the course_key used in content/lessons/lessons.json.
CATEGORIES = {
    "ks3-ict": ("KS3", "Key Stage 3 ICT units for Years 7 to 9"),
    "igcse-ict": ("IGCSE ICT", "IGCSE Information Communication Technology: theory notes and practical guides"),
    "igcse-cs": ("IGCSE Computer Science", "Cambridge IGCSE Computer Science 0478: the syllabus topics, one at a time"),
}
# The header and phone menu. Each course lists its sections and each section lists its topics (units).
# A topic links to its first built lesson, or to its heading on the course page until the lesson exists.
MENU = {
    "ks3-ict": [
        ("Year 7", ["Esafety Presentation", "Spreadsheet Modelling", "Desktop Publishing", "Movie Making"]),
        ("Year 8", ["Web Design", "History of Computers", "Computer Components", "EV3 Robotics"]),
        ("Year 9", ["Blogging", "Whodunit Database", "Vlogging", "Advanced PowerPoint"]),
    ],
    "igcse-ict": [
        ("Theory", ["Types of Computers", "Input and Output", "Storage Devices", "Computer Networks",
                    "Effects of Using ICT", "ICT Applications", "Systems Life Cycle", "Safety and Security",
                    "Audience", "Communication"]),
        ("Practical", ["File Management", "Images", "Layout", "Styles", "Proofing", "Graphs and Charts",
                       "Document Production", "Data Manipulation", "Presentations", "Data Analysis",
                       "Website Authoring"]),
    ],
    "igcse-cs": [
        ("Paper 1: Computer Systems", ["Data Representation", "Data Transmission", "Hardware", "Software",
                                       "The Internet and its Uses", "Automated and Emerging Technologies"]),
        ("Paper 2: Algorithms, Programming and Logic", ["Algorithm Design and Problem-solving", "Programming",
                                                        "Databases", "Boolean Logic"]),
    ],
}
# The Fixwise how-to guides (guides.csv) are not part of ICT Lounge. Set to True to build them again.
GUIDES_ENABLED = False

def _load_site_settings():
    """Read site.json (contact email and similar settings) so personal details are not hard-coded here."""
    path = ROOT / "site.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


SITE_SETTINGS = _load_site_settings()
CONTACT_EMAIL = SITE_SETTINGS.get("contact_email", "")  # set in site.json

# Static pages: (file name in pages/ without .html, page title, meta description)
PAGES = [
    ("about", "About us", "About ICT Lounge and how the lessons are organised."),
    ("contact", "Contact us", "Send ICT Lounge a question, a correction or a suggestion."),
    ("privacy", "Privacy policy", "How ICT Lounge handles personal information."),
    ("terms", "Terms of use", "Terms for using the ICT Lounge lessons."),
    ("licence", "Licence", "Who owns the ICT Lounge lessons and how they may be used."),
]

# Tool icons for the "What you need" list. The first rule whose words appear (at the start of a
# word) in the tool's name wins, so list specific tools before general ones. A tool that matches
# nothing is shown as text only. Icons live in images/tools/ (drawn by scripts/make_tool_icons.py).
TOOL_ICONS = [
    # v96: icons for tools that had none.
    (("flat surface",), "table"),
    (("name and address",), "address"),
    (("shaded spot",), "shade"),
    (("warm airy room",), "airy-room"),
    (("football socks",), "football-socks"),
    (("exercise mat",), "exercise-mat"),
    (("hoop",), "hoop"),
    # v84: Christmas and Life Hacks tools. First, so these exact phrases win.
    (("carving board",), "carving-board"),
    (("heatproof board",), "chopping-board"),
    (("carving knife",), "knife"),
    (("sharp knife",), "knife"),
    (("white or pale card",), "plain-card"),
    (("rolling pin",), "rolling-pin"),
    (("pastry brush",), "pastry-brush"),
    (("baking tray",), "baking-tray"),
    (("muffin tin",), "muffin-tin"),
    (("pudding tin",), "muffin-tin"),
    (("baking parchment",), "parchment"),
    (("baking paper",), "parchment"),
    (("foil",), "foil"),
    (("cling film",), "cling-film"),
    (("pastry cutter",), "pastry-cutter"),
    (("teaspoon",), "spoon"),
    (("zester",), "grater"),
    (("pudding basin",), "pudding-basin"),
    (("lidded pan",), "pan"),
    (("steamer",), "plate"),
    (("drinking glass",), "glass"),
    (("butter knife",), "knife"),
    (("butter",), "butter"),
    (("good light",), "light"),
    (("airy place",), "window"),
    (("hot shower",), "shower"),
    (("felt or rubber pads",), "pad"),
    (("rug pad",), "pad"),
    (("broom",), "broom"),
    (("ice cream tub",), "tub"),
    (("hanger",), "hanger"),
    (("hose reel",), "watering-can"),
    (("hook",), "hook"),
    (("kitchen paper",), "kitchen-roll"),
    (("kitchen roll",), "kitchen-roll"),
    (("yorkshire pudding tin",), "muffin-tin"),
    # Car guides (wiper blades, tyre pressure). First, because "blade" and "tyre" would otherwise match an earlier rule.
    # No tool in an earlier guide uses either phrase, so no existing icon changes.
    (("wiper",), "wiper"),
    (("pressure gauge",), "pressure-gauge"),
    (("allen",), "allen-key"),
    (("screwdriver",), "screwdriver"),
    (("toothbrush",), "toothbrush"),
    (("paint",), "paintbrush"),
    (("brush", "broom", "vacuum", "mop"), "brush"),
    (("glove",), "gloves"),
    (("plunger",), "plunger"),
    (("pump",), "pump"),
    (("drill",), "drill"),
    (("clamp",), "clamp"),
    (("mallet", "hammer"), "mallet"),
    (("sandpaper",), "sandpaper"),
    (("tape measure", "ruler"), "tape-measure"),
    (("scraper", "putty knife", "knife", "blade"), "scraper"),
    (("screw", "bolt", "nail"), "screws"),
    (("glue",), "glue"),
    (("filler", "silicone", "sealant", "caulk"), "tube"),
    (("scissor",), "scissors"),
    (("spanner", "wrench"), "spanner"),
    (("pliers",), "pliers"),
    (("torch", "flashlight"), "torch"),
    (("goggles", "glasses"), "goggles"),
    (("shoes", "boots"), "boot"),
    (("trowel", "spade", "fork"), "trowel"),
    (("watering can", "hose", "sprinkler"), "watering-can"),
    (("pot", "potting", "compost", "mulch", "soil", "plant", "leaves", "seeds", "bulbs", "lawn", "herb"), "plant-pot"),
    (("bucket",), "bucket"),
    (("spirit level", "level"), "spirit-level"),
    (("lever",), "lever"),
    (("lock",), "lock"),
    (("phone", "mobile", "hotspot", "charger"), "phone"),
    (("hdmi",), "hdmi-cable"),  # before the computer rule, since "A cable that fits your computer, such as HDMI" also matches "computer"
    (("computer", "laptop", "windows", "email", "browser", "cloud", "password manager", "tablet", "device"), "computer"),
    (("pen", "marker", "crayon", "chalk", "label"), "pencil"),
    (("sheet",), "sheet"),
    (("cloth", "towel", "duster", "rag", "sponge", "microfibre"), "cloth"),
    (("tape",), "tape"),
    (("bowl", "tray", "container", "cool box", "bag"), "bowl"),
    (("candle",), "candle"),
    (("bicarbonate", "salt", "powder", "soda"), "box"),
    (("detergent", "washing-up", "soap", "vinegar", "cleaner", "polish", "spray", "liquid", "bleach", "oil", "lubricant", "wax", "bottle"), "bottle"),
    (("water", "ice"), "drop"),
    # Added later. These come last so they never change a tool that already had an icon.
    (("thermometer",), "thermometer"),
    (("timer",), "timer"),
    (("spoon", "spatula"), "spoon"),
    (("saucepan", "frying pan", "large pan"), "pan"),
    (("sieve", "colander"), "sieve"),
    (("chopping",), "chopping-board"),
    (("fish net",), "net"),
    (("wi-fi", "router"), "wifi"),
    (("google account",), "account"),
    (("google photos", "smartphone"), "phone"),
    (("files you",), "file"),
    (("monitor",), "monitor"),  # was "computer"; only the set-up-second-monitor guide uses this word
    (("a bin",), "bin"),
    (("lemon",), "lemon"),
    (("whetstone", "sharpening"), "whetstone"),
    (("newspaper", "white paper"), "paper"),
    (("rubber band", "elastic band", "string", "twine", "strap"), "string"),
    (("pinecone",), "pinecone"),  # before "pin", so "pin" does not match it
    (("washing line", "tumble dryer"), "washing-line"),
    (("tennis ball", "dryer ball"), "balls"),
    (("cupboard",), "cupboard"),
    (("corner brace",), "brace"),
    (("dry sand",), "sand"),
    (("siphon",), "siphon"),
    (("measuring cup",), "measuring-cup"),
    (("detector",), "detector"),
    (("wall hook",), "hook"),
    (("wedge",), "wedge"),
    (("cardboard tube",), "cardboard-tube"),
    (("pin",), "pin"),
    (("squeegee",), "squeegee"),
    (("felt pad", "coaster", "kneeling"), "pad"),
    (("saw", "secateurs"), "saw"),
    (("fridge",), "fridge"),
    (("washing machine",), "washing-machine"),
    (("jug",), "jug"),
    (("radiator key",), "key"),
    (("replacement", "inner tube"), "washer"),
    (("bamboo",), "cane"),
    (("wooden box", "pallet"), "crate"),
    (("degreaser", "ammonia", "isopropyl", "methylated", "food colouring", "toothpaste"), "bottle"),
    # Cars, Study, Laundry and Money guides (icons drawn in scripts/make_tool_icons.py).
    (("20p", "coin"), "coin"),
    (("tread", "depth gauge"), "gauge"),
    (("handbook", "notebook", "lined paper"), "book"),
    (("funnel",), "funnel"),
    (("spare wheel", "tyre"), "tyre"),
    (("car jack",), "jack"),
    (("wheel brace", "wheel nut"), "wheel-brace"),
    (("chock",), "chocks"),
    (("triangle",), "triangle"),
    (("hi-vis", "vest"), "vest"),
    (("index card", "flashcard"), "cards"),
    (("calendar", "planner"), "calendar"),
    (("highlighter",), "highlighter"),
    (("needle",), "needle"),
    (("thread",), "thread"),
    (("button",), "button"),
    (("calculator",), "calculator"),
    (("boxes", "envelope"), "box"),
    (("statement", "payslip", "contract", "documents"), "file"),
    # Life Hacks guides.
    (("jar",), "jar"),
    (("zip",), "zip"),
    (("pouch",), "pouch"),
    (("electric fan", "usb fan"), "fan"),
    (("suitcase",), "suitcase"),
    (("earphones", "headphones"), "headphones"),
    (("bread",), "bread"),
    # Newer guides (v55): icons for tools that had none. Added at the end, so nothing above changes.
    (("onion",), "onion"),
    (("garlic",), "garlic"),
    (("egg",), "egg"),
    (("mango",), "mango"),
    (("pomegranate",), "pomegranate"),
    (("sugar",), "sugar"),
    (("cooker",), "cooker"),
    (("dustpan",), "dustpan"),
    (("tweezers",), "tweezers"),
    (("plaster",), "plaster"),
    (("eraser",), "eraser"),
    (("dental floss",), "floss"),
    (("cotton bud",), "cotton-bud"),
    (("t-shirt", "shirt"), "shirt"),
    (("tie",), "tie"),
    (("necklace",), "necklace"),
    (("charging cable",), "cable"),
    (("wall socket",), "socket"),
    (("bank card", "plastic card", "payment card"), "card"),  # "payment card" added so it does not match "car" below
    (("car$",), "car"),  # "$" = whole word only, so carving, carrot and cardboard do not get the car icon
    (("vase",), "vase"),
    (("foil", "cling film"), "foil"),
    (("banana",), "banana"),
    (("apple",), "apple"),
    (("avocado",), "avocado"),
    (("plate",), "plate"),
    (("baking paper", "wrapping paper"), "paper"),
    (("furniture pad",), "pad"),
    (("gift box",), "box"),
    (("tube of",), "tube"),
    (("alcohol", "shaving foam", "flower food"), "bottle"),
    # Cooking recipes (v56). Added at the end, so no existing tool changes its icon.
    (("whisk",), "whisk"),
    (("masher",), "masher"),
    (("grater",), "grater"),
    (("loaf tin",), "loaf-tin"),
    (("baking tin", "roasting tin"), "baking-tray"),
    (("wire rack", "cooling rack"), "rack"),
    (("skewer",), "skewer"),
    (("food processor", "blender"), "blender"),
    (("kitchen paper", "kitchen roll"), "paper"),
    # Keyboard shortcuts guide. Last, so "A computer keyboard" in any other guide keeps the computer icon.
    (("keyboard",), "keyboard"),
    # Jump-start and key fob guides (v59). Last, so no earlier tool changes its icon (no earlier tool mentions either word).
    (("jump lead",), "jump-leads"),
    (("battery",), "battery"),
    # Sports guides (v70). Last, so no earlier tool changes its icon. "Wire rack" and "Shirt with a collar" still match their earlier rules first.
    (("snooker cue",), "cue"),
    (("cue-tip", "cue tip"), "chalk-cube"),
    (("snooker table",), "snooker-table"),
    (("bench",), "bench"),
    (("safety arms", "power rack", "squat rack"), "power-rack"),
    (("barbell",), "barbell"),
    (("collars",), "collar"),
    (("spotter",), "spotter"),
    # More Sports guides (v72). Last, so no earlier tool changes its icon. "Tape measure", "pump" and "shoes" still match their earlier rules first.
    (("racket",), "racket"),
    (("badminton net",), "net"),
    (("shin pad",), "shin-pad"),
    (("basketball",), "basketball"),
]
NO_TOOLS = {"none", "no tools needed"}  # always shown as plain text, with no icon

# tool_icons.json: exact tool name (lower case) -> icon file name, for tools where the keyword rules above
# would guess wrong. Add a line there instead of changing the rules, so older guides never change by accident.
_overrides_file = ROOT / "tool_icons.json"
TOOL_ICON_OVERRIDES = (
    {k.lower().strip(): v for k, v in json.loads(_overrides_file.read_text(encoding="utf-8")).items()}
    if _overrides_file.exists() else {}
)

ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VIDEO_URL_PATTERN = re.compile(r"^https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}$")
REQUIRED_FIELDS = ["id", "category", "title", "summary", "steps"]
DIFFICULTIES = ("Easy", "Medium", "Hard")  # allowed values for the optional difficulty column
PHOTO_SIZE = (1200, 800)  # every recipe photo is made at this size by scripts/prepare_photo.py
PHOTO_PATTERN = re.compile(r"^photos/[a-z0-9]+(-[a-z0-9]+)*\.webp$")


# ---------- Helpers ----------

def esc(text):
    """Escape text so it is safe to place inside HTML."""
    return html.escape(text or "", quote=True)


def rich(text):
    """Like esc(), but text between `backticks` becomes a <code> chip (for typed commands in steps and fixes)."""
    parts = (text or "").split("`")
    return "".join(f"<code>{esc(p)}</code>" if i % 2 else esc(p) for i, p in enumerate(parts))


def plain(text):
    """The text without its `backticks`, for places that cannot show a code chip (search data, structured data)."""
    return (text or "").replace("`", "")


def split_list(value):
    """Split a '|' separated cell into a list, dropping empty items."""
    return [item.strip() for item in (value or "").split("|") if item.strip()]


# A sentence ends with . ! or ? followed by a space and a capital, digit or opening bracket.
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9(\"])")


def split_sentences(value):
    """Split a '|' separated cell into one item per sentence, so each safety point gets its own bullet."""
    return [s.strip() for item in split_list(value) for s in SENTENCE_END.split(item) if s.strip()]


def split_videos(value):
    """The videos in video_url or video_title: one item, or several separated by ';;'."""
    return [item.strip() for item in (value or "").split(";;") if item.strip()]


def split_slots(value):
    """Split a '|' separated cell but keep empty items, so each item lines up with a step."""
    return [item.strip() for item in (value or "").split("|")] if (value or "").strip() else []


def slot_files(slot):
    """The image files in one step_images slot. A step can have more than one diagram: separate the file names with ';'."""
    return [name.strip() for name in (slot or "").split(";") if name.strip()]


def slot_alts(slot):
    """The alt texts in one step_image_alts slot, one per file, in the same order. Separate them with ';;'."""
    return [text.strip() for text in (slot or "").split(";;")]


_SIZE_CACHE = {}


def img_size(filename):
    """Return width and height attributes for an image in images/, read from the SVG viewBox.

    Setting them lets the browser reserve the space before the image loads, so the page does not jump."""
    if filename not in _SIZE_CACHE:
        attrs = ""
        path = ROOT / "images" / filename
        if path.exists() and path.suffix == ".svg":
            match = re.search(r'viewBox="[\d.]+ [\d.]+ ([\d.]+) ([\d.]+)"', path.read_text(encoding="utf-8")[:600])
            if match:
                attrs = f' width="{round(float(match.group(1)))}" height="{round(float(match.group(2)))}"'
        _SIZE_CACHE[filename] = attrs
    return _SIZE_CACHE[filename]


def share_image(guide_id=None):
    """URL of the 1200x630 PNG used for link previews, or "" if none has been made yet.

    Social sites do not draw SVG, so scripts/make_share_images.py makes a PNG per guide."""
    for name in ([guide_id] if guide_id else []) + ["default"]:
        if (ROOT / "images" / "share" / f"{name}.png").exists():
            return f"{SITE_URL}/images/share/{name}.png"
    return ""


def tool_icon(name):
    """Return the icon file name (without .svg) for a tool, or "" if it has no icon.

    A tool that matches no rule is shown as text only, so every icon on the site means something."""
    text = name.lower().strip()
    if text in NO_TOOLS:
        return ""
    if text in TOOL_ICON_OVERRIDES:  # an exact name in tool_icons.json always wins over the keyword rules
        return TOOL_ICON_OVERRIDES[text]
    for words, icon in TOOL_ICONS:
        if any(re.search(r"\b" + re.escape(word.rstrip("$")) + (r"\b" if word.endswith("$") else ""), text) for word in words):
            return icon
    return ""


def write(path, text):
    """Create the folder if needed, then write the file as UTF-8."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


# ---------- Reading and checking the CSV ----------

def read_guides(include_drafts=False):
    """Return (guides in CSV order, list of problems found).

    By default only published rows are returned. include_drafts=True (used by --preview)
    also returns drafts, so they can be reviewed in a preview build.
    """
    if not GUIDES_ENABLED:
        return [], []
    guides, errors = [], []
    seen_ids = set()

    with CSV_FILE.open(encoding="utf-8", newline="") as f:
        for line_no, raw in enumerate(csv.DictReader(f), start=2):
            row = {key: (value or "").strip() for key, value in raw.items()}
            if not include_drafts and row.get("status", "").lower() != "published":
                continue  # drafts are skipped, not checked

            where = f"guides.csv line {line_no} ({row.get('id') or 'no id'})"
            for field in REQUIRED_FIELDS:
                if not row.get(field):
                    errors.append(f"{where}: '{field}' is empty")

            if row.get("id"):
                if not ID_PATTERN.match(row["id"]):
                    errors.append(f"{where}: id must be lowercase words joined by hyphens")
                if row["id"] in seen_ids:
                    errors.append(f"{where}: duplicate id")
                seen_ids.add(row["id"])

            category = row.get("category", "")
            if category and category not in CATEGORIES:
                errors.append(f"{where}: unknown category '{category}'")

            if category in SAFETY_CATEGORIES:
                if not row.get("safety"):
                    errors.append(f"{where}: this category needs a safety warning")
                if not row.get("safety_checked"):
                    errors.append(f"{where}: this category needs safety_checked before publishing")

            if row.get("image"):
                if not row.get("image_alt"):
                    errors.append(f"{where}: image needs image_alt text")
                if not (ROOT / "images" / row["image"]).exists():
                    errors.append(f"{where}: images/{row['image']} not found")

            # Recipes: a guide with ingredients needs servings. A photo needs alt text and a credit
            # (the photographer and licence, or "Own photo"), and must be a 1200x800 WebP in images/photos/.
            if row.get("ingredients") and not row.get("servings"):
                errors.append(f"{where}: a recipe with ingredients needs servings")
            if row.get("photo"):
                if not PHOTO_PATTERN.match(row["photo"]):
                    errors.append(f"{where}: photo must look like photos/name.webp")
                elif not (ROOT / "images" / row["photo"]).exists():
                    errors.append(f"{where}: images/{row['photo']} not found")
                if not row.get("photo_alt"):
                    errors.append(f"{where}: photo needs photo_alt text")
                if not row.get("photo_credit"):
                    errors.append(f"{where}: photo needs photo_credit (photographer and licence, or 'Own photo')")

            # Step diagrams: step_images and step_image_alts line up with steps, one slot per step.
            # Leave a slot empty (two "|" in a row) for a step with no diagram.
            step_images = split_slots(row.get("step_images"))
            step_alts = split_slots(row.get("step_image_alts"))
            if step_images or step_alts:
                step_count = len(split_list(row.get("steps")))
                if len(step_images) != step_count:
                    errors.append(f"{where}: step_images needs {step_count} slots (one per step), found {len(step_images)}")
                if len(step_alts) != step_count:
                    errors.append(f"{where}: step_image_alts needs {step_count} slots (one per step), found {len(step_alts)}")
                for number, slot in enumerate(step_images, start=1):
                    files = slot_files(slot)
                    if not files:
                        continue
                    for name in files:
                        if not (ROOT / "images" / name).exists():
                            errors.append(f"{where}: step {number} image images/{name} not found")
                    alts = slot_alts(step_alts[number - 1]) if number <= len(step_alts) else []
                    if len(alts) != len(files) or not all(alts):
                        errors.append(f"{where}: step {number} has {len(files)} image(s) and needs one alt text for each in step_image_alts (separate several with ;;)")

            # Optional video: a plain link to a YouTube video, with the title shown as the link text.
            # More than one video: separate the links with ';;' in video_url and the titles with ';;' in video_title, same order.
            # (Not '|', because a YouTube title can contain a '|'.)
            video_urls = split_videos(row.get("video_url"))
            video_titles = split_videos(row.get("video_title"))
            if video_urls:
                for video_url in video_urls:
                    if not VIDEO_URL_PATTERN.match(video_url):
                        errors.append(f"{where}: video_url must look like https://www.youtube.com/watch?v=VIDEO_ID")
                if len(video_titles) != len(video_urls):
                    errors.append(f"{where}: needs one video_title for each video_url ({len(video_urls)} link(s), {len(video_titles)} title(s))")

            # Optional extras: time ("About 20 minutes"), difficulty (Easy, Medium or Hard) and
            # troubleshooting ("If this happens::do this" items separated by "|").
            difficulty = row.get("difficulty", "")
            if difficulty and difficulty not in DIFFICULTIES:
                errors.append(f"{where}: difficulty must be one of {', '.join(DIFFICULTIES)}")
            for item in split_list(row.get("troubleshooting")):
                if "::" not in item or not all(part.strip() for part in item.split("::", 1)):
                    errors.append(f"{where}: each troubleshooting item must look like 'Problem::fix'")

            # Optional related guide(s): "guide-id::why to use it" items separated by "|".
            for item in split_list(row.get("related")):
                if "::" not in item or not all(part.strip() for part in item.split("::", 1)):
                    errors.append(f"{where}: each related item must look like 'guide-id::note'")

            guides.append(row)

    known_ids = {row["id"] for row in guides}
    for row in guides:
        for item in split_list(row.get("related")):
            if "::" in item and item.split("::", 1)[0].strip() not in known_ids:
                errors.append(f"guides.csv ({row['id']}): related guide '{item.split('::', 1)[0].strip()}' is not a published guide")

    return guides, errors


# ---------- Shared parts ----------

def nav_chip(href, label, active):
    current = ' aria-current="page"' if active else ""
    return f'<a class="nav-chip" href="{href}"{current}>{esc(label)}</a>'


def drawer_link(href, label, active, extra=""):
    """One link in the phone slide-in menu. extra adds a class, e.g. " drawer-sub" for a link inside a group."""
    current = ' aria-current="page"' if active else ""
    return f'<a class="drawer-link{extra}" href="{href}"{current}>{esc(label)}</a>'


CHEVRON = ('<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" '
           'stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')


# Where each menu topic links. main() fills this in with topic_targets() before any page is written.
NAV_TARGETS = {}


def slug(text):
    """Anchor and unit name from a title, e.g. "Types of Computers" becomes "types-of-computers"."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def topic_targets(lessons, preview):
    """Map (course key, topic slug) to a link under the site root: the first built lesson of the topic,
    or the topic's heading on the course page."""
    targets = {}
    for key, sections in MENU.items():
        for _, topics in sections:
            for topic in topics:
                targets[(key, slug(topic))] = f"{key}/index.html#{slug(topic)}"
    done = set()
    for item in sorted(lessons, key=lambda i: i["order"]):
        pair = (item["course_key"], item["unit"])
        if pair in targets and pair not in done and lesson_link(item, preview):
            targets[pair] = f"lessons/{item['id']}.html"
            done.add(pair)
    return targets


def topic_url(root, key, topic):
    """Link for one topic in the header or the phone menu."""
    return root + NAV_TARGETS.get((key, slug(topic)), f"{key}/index.html#{slug(topic)}")


def nav_group(root, key, nav_active):
    """One course in the tablet and larger header: a button that opens a panel of its sections and topics.

    Without JavaScript the button is hidden and the links sit in the row, so every topic stays reachable."""
    name = CATEGORIES[key][0]
    current = " is-current" if nav_active == key else ""
    panel = [nav_chip(f"{root}{key}/index.html", f"All {name}", nav_active == key)]
    for heading, topics in MENU.get(key, []):
        panel.append(f'<span class="nav-panel-label">{esc(heading)}</span>')
        panel += [nav_chip(topic_url(root, key, topic), topic, False) for topic in topics]
    return (f'<div class="nav-group">'
            f'<button class="nav-chip nav-group-btn{current}" type="button" aria-expanded="false" '
            f'aria-controls="nav-group-{key}"><span>{esc(name)}</span>{CHEVRON}</button>'
            f'<div class="nav-group-panel" id="nav-group-{key}">{"".join(panel)}</div></div>')


def drawer_group(root, key, nav_active):
    """One course in the phone menu. Each section is a nested <details>, so it opens and closes with no JavaScript."""
    name = CATEGORIES[key][0]
    opened = " open" if nav_active == key else ""
    inner = [drawer_link(f"{root}{key}/index.html", f"All {name}", nav_active == key, " drawer-sub")]
    for heading, topics in MENU.get(key, []):
        links = "".join(drawer_link(topic_url(root, key, topic), topic, False, " drawer-sub drawer-topic")
                        for topic in topics)
        inner.append(f'<details class="drawer-section"><summary class="drawer-link drawer-sub drawer-section-summary">'
                     f'{esc(heading)}</summary>{links}</details>')
    return (f'<details class="drawer-group"{opened}><summary class="drawer-link drawer-group-summary">'
            f'{esc(name)}</summary>{"".join(inner)}</details>')


# The CSS and JavaScript links in the layout get "?v=<fingerprint>" added. The fingerprint changes
# whenever a file in css/ or js/ (or guides.csv, which makes the search index) changes, so browsers
# fetch the new file instead of reusing an old cached copy (a stale theme.js or styles.css was
# showing the old header on some phones).
ASSET_LINK = re.compile(r'((?:href|src)="\{\{root\}\}(?:css|js)/[A-Za-z0-9_.-]+\.(?:css|js))"')


@lru_cache(maxsize=None)
def asset_version():
    digest = hashlib.md5()
    for folder in ("css", "js"):
        for file in sorted((ROOT / folder).glob("*")):
            if file.is_file():
                digest.update(file.name.encode("utf-8"))
                digest.update(file.read_bytes())
    digest.update(CSV_FILE.read_bytes())
    return digest.hexdigest()[:8]


def render_page(template, *, root, title, description, nav_active, content, path=None, extra_head="",
                image="", og_type="website"):
    """Fill the layout template. root is "" on the home page and "../" elsewhere.

    path is the page's address relative to SITE_URL, used for the canonical link.
    extra_head is any additional markup for the <head>, such as structured data."""
    head = extra_head
    if path is not None:
        head = f'<link rel="canonical" href="{SITE_URL}/{path}">\n  ' + head
        # Link-preview tags (Open Graph and Twitter), so shared links show a title and picture.
        social = [
            ("og:type", og_type), ("og:site_name", "ICT Lounge"), ("og:title", title),
            ("og:description", description), ("og:url", f"{SITE_URL}/{path}"),
        ]
        if image:
            social += [("og:image", image), ("og:image:width", "1200"),
                       ("og:image:height", "630"), ("og:image:alt", title)]
        head += "\n  ".join(f'<meta property="{k}" content="{esc(v)}">' for k, v in social)
        head += f'\n  <meta name="twitter:card" content="{"summary_large_image" if image else "summary"}">'
        if image:
            head += f'\n  <meta name="twitter:image" content="{esc(image)}">'
        head += "\n  "
    nav = [nav_chip(f"{root}index.html", "Home", nav_active == "home")]
    nav += [nav_group(root, key, nav_active) for key in CATEGORIES]
    drawer = [drawer_link(f"{root}index.html", "Home", nav_active == "home")]
    drawer += [drawer_group(root, key, nav_active) for key in CATEGORIES]
    replacements = {
        "{{root}}": root,
        "{{drawer_nav}}": "\n      ".join(drawer),
        "{{title}}": esc(title),
        "{{description}}": esc(description),
        "{{head_extra}}": head,
        "{{nav}}": "\n      ".join(nav),
        "{{year}}": str(date.today().year),
        "{{content}}": content,  # last, so nothing inside the content gets replaced
    }
    page = ASSET_LINK.sub(lambda m: f'{m.group(1)}?v={asset_version()}"', template)
    for placeholder, value in replacements.items():
        page = page.replace(placeholder, value)
    return page


def card(guide, root):
    """One guide card. root is the path back to the site root."""
    category_name = CATEGORIES[guide["category"]][0]
    return (
        f'<a class="card card-link guide-card" href="{root}guides/{esc(guide["id"])}.html">'
        f'<p class="card-label">{esc(category_name)}</p>'
        f'<h3 class="card-title">{esc(guide["title"])}</h3>'
        f'<p class="card-text">{esc(guide["summary"])}</p>'
        "</a>"
    )


# ---------- Page builders ----------

# The "Print this guide" button: a small printer icon and text.
PRINT_BUTTON = ('<button type="button" class="print-btn">'
                '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
                '<path d="M7 9V3h10v6M7 17H4v-7h16v7h-3M7 14h10v7H7z" fill="none" stroke="currentColor" '
                'stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg>Print this guide</button>')

# Solid block arrows for the Previous and Next guide boxes. Decorative: the link text says the same thing.
ARROW_LEFT = ('<svg class="guide-nav-arrow" viewBox="0 0 32 32" width="40" height="40" aria-hidden="true" focusable="false">'
              '<path d="M14 2 2 16l12 14v-8h16v-12H14z" fill="currentColor"/></svg>')
ARROW_RIGHT = ('<svg class="guide-nav-arrow" viewBox="0 0 32 32" width="40" height="40" aria-hidden="true" focusable="false">'
               '<path d="M18 2l12 14-12 14v-8H2v-12h16z" fill="currentColor"/></svg>')


def guide_content(guide, guides=()):
    """Body of one guide page: warning, image, tools, then numbered steps, then related guides.

    guides is the list of all guides being built, used to find related ones."""
    category_name = CATEGORIES[guide["category"]][0]
    # The same breadcrumb is shown at the top of the guide and again at the bottom.
    crumb = (f'<a href="../index.html">Home</a> / '
             f'<a href="../{guide["category"]}/index.html">{esc(category_name)}</a>')
    parts = [
        '<article class="guide">',
        f'<p class="breadcrumb">{crumb}</p>',
        f'<h1>{esc(guide["title"])}</h1>',
        f'<p class="lead">{esc(guide["summary"])}</p>',
    ]

    # Time and difficulty, shown as one short line under the summary when either is filled in.
    meta = []
    if guide.get("time"):
        meta.append(f'<span><strong>Time:</strong> {esc(guide["time"])}</span>')
    if guide.get("difficulty"):
        meta.append(f'<span><strong>Difficulty:</strong> {esc(guide["difficulty"])}</span>')
    if guide.get("servings"):
        meta.append(f'<span><strong>Serves:</strong> {esc(guide["servings"])}</span>')
    # The Print button sits at the right end of this line; css/js reveal it only when JavaScript runs.
    parts.append(f'<p class="guide-meta">{"".join(meta)}{PRINT_BUTTON}</p>')

    safety = split_sentences(guide["safety"])  # one bullet per sentence
    if safety:
        items = "".join(f"<li>{esc(item)}</li>" for item in safety)
        parts.append(f'<section class="warning"><h2>Safety first</h2><ul>{items}</ul></section>')

    # A related guide, shown as a short box under the safety warning: "guide-id::note" items in the CSV.
    by_id = {g["id"]: g for g in guides}
    see_also = []
    for item in split_list(guide.get("related")):
        rid, note = (part.strip() for part in item.split("::", 1))
        if rid in by_id:
            see_also.append(f'<li><a href="{esc(rid)}.html">{esc(by_id[rid]["title"])}</a> {esc(note)}</li>')
    if see_also:
        parts.append(f'<aside class="see-also"><h2>Related guide</h2><ul>{"".join(see_also)}</ul></aside>')

    # A recipe photo, when there is one, is the main picture at the top of the page. The main
    # diagram then loads lazily underneath it.
    if guide.get("photo"):
        width, height = PHOTO_SIZE
        parts.append(
            f'<figure class="hero-figure photo-figure"><img src="../images/{esc(guide["photo"])}" '
            f'alt="{esc(guide["photo_alt"])}" width="{width}" height="{height}" fetchpriority="high">'
            f'<figcaption>Photo: {esc(guide["photo_credit"])}</figcaption></figure>'
        )
    if guide.get("image"):
        priority = 'loading="lazy"' if guide.get("photo") else 'fetchpriority="high"'
        parts.append(
            f'<figure class="hero-figure"><img src="../images/{esc(guide["image"])}" '
            f'alt="{esc(guide["image_alt"])}"{img_size(guide["image"])} {priority}></figure>'
        )

    # Recipes: the ingredients come before the tools and the steps.
    ingredients = split_list(guide.get("ingredients"))
    if ingredients:
        items = "".join(f"<li>{esc(item)}</li>" for item in ingredients)
        parts.append(f'<h2>Ingredients</h2><ul class="ingredients">{items}</ul>')

    tools = split_list(guide["tools"])
    if tools:
        items = []
        for item in tools:
            icon = tool_icon(item)
            if icon:  # the icon is decorative: the tool's name next to it says the same thing
                items.append(
                    f'<li><img class="tool-icon" src="../images/tools/{icon}.svg" alt="" '
                    f'width="32" height="32" loading="lazy"><span>{esc(item)}</span></li>'
                )
            else:
                items.append(f"<li><span>{esc(item)}</span></li>")
        parts.append(f'<h2>What you need</h2><ul class="tools">{"".join(items)}</ul>')

    step_images = split_slots(guide.get("step_images"))
    step_alts = split_slots(guide.get("step_image_alts"))
    items = []
    for index, step in enumerate(split_list(guide["steps"])):
        figure = ""
        if index < len(step_images) and step_images[index]:
            # One figure per image: most steps have one diagram, a few have two (files separated by ";").
            figure = "".join(
                f'<figure class="step-figure"><img src="../images/{esc(name)}" '
                f'alt="{esc(alt)}"{img_size(name)} loading="lazy" decoding="async"></figure>'
                for name, alt in zip(slot_files(step_images[index]), slot_alts(step_alts[index]))
            )
        items.append(f"<li><p>{rich(step)}</p>{figure}</li>")
    parts.append(f'<h2>Steps</h2><ol class="steps">{"".join(items)}</ol>')

    # "If it did not work": each item is "Problem::fix" in the CSV.
    fixes = []
    for item in split_list(guide.get("troubleshooting")):
        problem, fix = (part.strip() for part in item.split("::", 1))
        fixes.append(f"<li><strong>{esc(problem)}</strong> {rich(fix)}</li>")
    if fixes:
        parts.append(f'<section class="troubleshoot"><h2>If it did not work</h2><ul>{"".join(fixes)}</ul></section>')

    # A link only, not an embedded player, so the page loads nothing from YouTube
    # and sets no cookies until the visitor chooses to follow the link.
    video_urls = split_videos(guide.get("video_url"))
    if video_urls:
        video_titles = split_videos(guide.get("video_title"))
        links = "".join(
            f'<p><a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(title)}</a></p>'
            for url, title in zip(video_urls, video_titles)
        )
        note = ("Opens YouTube in a new tab. This video is made by someone else, not by Fixwise, and may differ from the steps above."
                if len(video_urls) == 1 else
                "Opens YouTube in a new tab. These videos are made by other people, not by Fixwise, and may differ from the steps above.")
        video_icon = ('<svg class="video-icon" viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" focusable="false">'
                      '<rect x="2" y="5" width="15" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2"/>'
                      '<path d="M17 10.2l5-2.8v9.2l-5-2.8z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'
                      '<path d="M8 9.5v5l4.3-2.5z" fill="currentColor"/></svg>')
        parts.append(f'<section class="video"><h2 class="video-title">Watch a video{video_icon}</h2>{links}<p class="video-note">{note}</p></section>')

    # "Report a problem": goes to the contact page with the topic already chosen and the guide's name filled in.
    parts.append(
        '<p class="report-link">Spotted a mistake or something unclear? '
        f'<a href="../contact.html?topic=report-a-problem&amp;guide={quote(guide["title"])}">Report a problem</a>.</p>'
    )

    # (safety_checked is still required for safety categories, but it is no longer shown on the page.)
    parts.append("</article>")

    # Related guides: up to four others from the same category (the next ones in CSV order,
    # wrapping round), so visitors and search engines can move between guides.
    same = [g for g in guides if g["category"] == guide["category"]]
    position = next((i for i, g in enumerate(same) if g["id"] == guide["id"]), 0)
    related = [same[(position + step) % len(same)] for step in range(1, min(5, len(same)))]
    # Previous and Next guide in the same category (in CSV order). No link at either end of the list.
    prev_guide = same[position - 1] if position > 0 else None
    next_guide = same[position + 1] if position + 1 < len(same) else None
    if prev_guide or next_guide:
        links = []
        if prev_guide:
            links.append(f'<a class="guide-nav-link guide-nav-prev" href="{esc(prev_guide["id"])}.html" rel="prev">'
                         f'{ARROW_LEFT}<span class="guide-nav-text"><span class="guide-nav-label">Previous guide</span>'
                         f'<span class="guide-nav-title">{esc(prev_guide["title"])}</span></span></a>')
        if next_guide:
            links.append(f'<a class="guide-nav-link guide-nav-next" href="{esc(next_guide["id"])}.html" rel="next">'
                         f'<span class="guide-nav-text"><span class="guide-nav-label">Next guide</span>'
                         f'<span class="guide-nav-title">{esc(next_guide["title"])}</span></span>{ARROW_RIGHT}</a>')
        parts.append(f'<nav class="guide-nav" aria-label="More guides in {esc(category_name)}">{"".join(links)}</nav>')
    if related:
        parts.append(
            f'<section class="related"><h2 class="section-title">More in {esc(category_name)}</h2>'
            '<div class="grid">' + "".join(card(g, "../") for g in related) + "</div></section>"
        )
    # The bottom breadcrumb comes last, so it sits just above the page footer.
    parts.append(f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>')
    return "".join(parts)


# Chevron icons for the Previous and Next links. They are decorative: the link's aria-label names it.
CHEVRON_LEFT = ('<svg class="pager-icon" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false">'
                '<path d="M10 2 4 8l6 6" fill="none" stroke="currentColor" stroke-width="2.5" '
                'stroke-linecap="square"/></svg>')
CHEVRON_RIGHT = ('<svg class="pager-icon" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false">'
                 '<path d="m6 2 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.5" '
                 'stroke-linecap="square"/></svg>')


def pager_html(number, total):
    """Page links for a category. The same numbered pager is shown above and below the cards."""
    if total <= 1:
        return ""

    def url(n):
        return "index.html" if n == 1 else f"page-{n}.html"

    # Page numbers to show: all of them when there are few, otherwise the first,
    # the last and the pages next to the current one, with "..." for the gaps.
    if total <= 7:
        shown = list(range(1, total + 1))
    else:
        shown = sorted({1, total, number - 1, number, number + 1} & set(range(1, total + 1)))

    links = []
    if number > 1:
        links.append(f'<a class="nav-chip pager-arrow" href="{url(number - 1)}" aria-label="Previous page">{CHEVRON_LEFT}</a>')
    previous = 0
    for n in shown:
        if n - previous > 1:
            links.append('<span class="pager-gap" aria-hidden="true">...</span>')
        if n == number:
            links.append(f'<span class="nav-chip" aria-current="page" aria-label="Page {n}, current page">{n}</span>')
        else:
            links.append(f'<a class="nav-chip" href="{url(n)}" aria-label="Page {n}">{n}</a>')
        previous = n
    if number < total:
        links.append(f'<a class="nav-chip pager-arrow" href="{url(number + 1)}" aria-label="Next page">{CHEVRON_RIGHT}</a>')
    return f'<nav class="pager" aria-label="Pages">{"".join(links)}</nav>'


def category_icon(key, root, size=48):
    """The category's pixel icon (images/categories/<key>.svg). Decorative, so it has no alt text.
    The icon is drawn on a 16-pixel grid, so sizes of 32, 48 and 64 keep every pixel sharp."""
    return (f'<img class="category-icon" src="{root}images/categories/{key}.svg" alt="" '
            f'width="{size}" height="{size}">')


def category_pages(key, guides, lessons=(), preview=False):
    """Return (filename, content) for each page of one category.

    With guides switched off, each course gets one page that lists its units and lessons."""
    if not GUIDES_ENABLED:
        return [("index.html", course_content(key, lessons, preview))]
    name, description = CATEGORIES[key]
    total = max(1, math.ceil(len(guides) / PAGE_SIZE))
    pages = []
    for number in range(1, total + 1):
        chunk = guides[(number - 1) * PAGE_SIZE : number * PAGE_SIZE]
        filename = "index.html" if number == 1 else f"page-{number}.html"
        if chunk:
            body = '<div class="grid">' + "".join(card(g, "../") for g in chunk) + "</div>"
        else:
            body = '<p class="lead">No guides yet. Check back soon.</p>'
        # Upper and lower breadcrumb, the same style as on guide pages (the current page is not a link).
        crumb = f'<a href="../index.html">Home</a> / <span aria-current="page">{esc(name)}</span>'
        content = (
            f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
            f'<section class="intro"><h1>{esc(name)}</h1>'
            f'<p class="lead">{esc(description)}</p></section>'
            f"{pager_html(number, total)}{body}{pager_html(number, total)}"
            f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>'
        )
        pages.append((filename, content))
    return pages


def load_lessons():
    """The teaching lessons from content/lessons/lessons.json (empty list if the file is missing)."""
    return json.loads(LESSONS_FILE.read_text(encoding="utf-8")) if LESSONS_FILE.exists() else []


def lesson_link(item, preview):
    """Link to a lesson only when its page is built: published ones, or any in the preview."""
    return item["migrated"] and (preview or item.get("status") == "published")


def lesson_neighbours(lesson, lessons, preview):
    """The built lessons before and after this one, in menu order across the course (None at either end)."""
    order = [slug(topic) for _, topics in MENU.get(lesson["course_key"], []) for topic in topics]
    built = [i for i in lessons if i["course_key"] == lesson["course_key"] and lesson_link(i, preview)]
    built.sort(key=lambda i: (order.index(i["unit"]) if i["unit"] in order else len(order), i["order"]))
    ids = [i["id"] for i in built]
    if lesson["id"] not in ids:
        return None, None
    pos = ids.index(lesson["id"])
    return (built[pos - 1] if pos > 0 else None), (built[pos + 1] if pos < len(built) - 1 else None)


def lesson_pager(lesson, lessons, preview):
    """Previous and next lesson buttons."""
    prev, nxt = lesson_neighbours(lesson, lessons, preview)
    links = []
    if prev:
        links.append(f'<a class="guide-nav-link guide-nav-prev" href="{esc(prev["id"])}.html" rel="prev">'
                     f'{ARROW_LEFT}<span class="guide-nav-text"><span class="guide-nav-label">Previous lesson</span>'
                     f'<span class="guide-nav-title">{esc(prev["title"])}</span></span></a>')
    if nxt:
        links.append(f'<a class="guide-nav-link guide-nav-next" href="{esc(nxt["id"])}.html" rel="next">'
                     f'<span class="guide-nav-text"><span class="guide-nav-label">Next lesson</span>'
                     f'<span class="guide-nav-title">{esc(nxt["title"])}</span></span>{ARROW_RIGHT}</a>')
    if not links:
        return ""
    return f'<nav class="guide-nav" aria-label="Previous and next lessons">{"".join(links)}</nav>'


def lesson_end(lesson, lessons, preview):
    """End of the topic: the lesson's place among the built lessons of its unit (a green bar), then the next lesson.
    Lessons not yet written are left out of the count, so the percentage only moves when a lesson is published."""
    unit = [i["id"] for i in lessons if i["unit"] == lesson["unit"] and i["course_key"] == lesson["course_key"]
            and lesson_link(i, preview)]
    if lesson["id"] not in unit:
        return ""
    place, total = unit.index(lesson["id"]) + 1, len(unit)
    pct = round(place / total * 100)
    _, nxt = lesson_neighbours(lesson, lessons, preview)
    next_text = (f'<p>When you are ready, click the <strong>Next</strong> button below to move on to '
                 f'<strong>{esc(nxt["title"])}</strong>.</p>') if nxt else ""
    return (
        '<section class="lesson-end">'
        '<h3 class="end-title">End of the topic</h3>'
        f'<p>You\'ve completed the topic: lesson {place} of {total} published in this unit, and already <strong>{pct}%</strong> '
        f'of the way through. Keep it up!</p>'
        f'<div class="progress" role="progressbar" aria-label="Progress through this unit" aria-valuemin="0" '
        f'aria-valuemax="100" aria-valuenow="{pct}"><div class="progress-bar" style="width:{pct}%">{pct}%</div></div>'
        f'{next_text}</section>'
    )


# Icons for the unit cards: simple outline drawings in a 40 by 40 box, drawn in code (no image files).
ICON_PATHS = {
    "monitor": '<rect x="5" y="7" width="30" height="20" rx="2"/><path d="M15 33h10M20 27v6"/>',
    "keyboard": '<rect x="4" y="11" width="32" height="18" rx="2"/><path d="M9 16h2M15 16h2M21 16h2M27 16h2M10 22h20"/>',
    "disk": '<ellipse cx="20" cy="10" rx="13" ry="5"/><path d="M7 10v20c0 2.8 5.8 5 13 5s13-2.2 13-5V10M7 20c0 2.8 5.8 5 13 5s13-2.2 13-5"/>',
    "network": '<circle cx="20" cy="9" r="4"/><circle cx="9" cy="31" r="4"/><circle cx="31" cy="31" r="4"/><path d="M20 13v6M20 19l-8 8M20 19l8 8"/>',
    "globe": '<circle cx="20" cy="20" r="13"/><ellipse cx="20" cy="20" rx="6" ry="13"/><path d="M7 20h26"/>',
    "lock": '<rect x="9" y="18" width="22" height="16" rx="2"/><path d="M14 18v-5a6 6 0 0 1 12 0v5"/>',
    "shield": '<path d="M20 5l12 4v9c0 8-5 13-12 16-7-3-12-8-12-16V9z"/>',
    "folder": '<path d="M5 12a2 2 0 0 1 2-2h8l3 3h15a2 2 0 0 1 2 2v15a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2z"/>',
    "image": '<rect x="5" y="8" width="30" height="24" rx="2"/><circle cx="14" cy="16" r="3"/><path d="M5 28l9-8 6 6 4-4 11 10"/>',
    "table": '<rect x="5" y="8" width="30" height="24"/><path d="M5 16h30M5 24h30M15 8v24M25 8v24"/>',
    "chart": '<path d="M6 34h28"/><rect x="9" y="22" width="5" height="10"/><rect x="18" y="14" width="5" height="18"/><rect x="27" y="8" width="5" height="24"/>',
    "document": '<path d="M11 5h13l8 8v22H11z"/><path d="M24 5v8h8M16 21h12M16 26h12M16 31h8"/>',
    "layout": '<rect x="5" y="7" width="30" height="26" rx="2"/><path d="M5 14h30M16 14v19"/>',
    "check": '<path d="M7 21l8 8L33 11"/>',
    "slides": '<rect x="5" y="7" width="30" height="20" rx="2"/><path d="M20 27v6M13 34h14M17 13l7 4-7 4z"/>',
    "chip": '<rect x="11" y="11" width="18" height="18" rx="2"/><path d="M16 5v6M24 5v6M16 29v6M24 29v6M5 16h6M5 24h6M29 16h6M29 24h6"/>',
    "gear": '<circle cx="20" cy="20" r="10"/><circle cx="20" cy="20" r="4"/><path d="M20 6v4M20 30v4M6 20h4M30 20h4M10 10l3 3M27 27l3 3M10 30l3-3M27 13l3-3"/>',
    "robot": '<rect x="9" y="13" width="22" height="18" rx="3"/><path d="M20 6v7M15 31v3M25 31v3M16 20h0M24 20h0"/>',
    "code": '<path d="M14 12l-8 8 8 8M26 12l8 8-8 8M22 8l-4 24"/>',
    "database": '<ellipse cx="20" cy="11" rx="12" ry="5"/><path d="M8 11v18c0 2.8 5.4 5 12 5s12-2.2 12-5V11M8 20c0 2.8 5.4 5 12 5s12-2.2 12-5"/>',
    "transfer": '<path d="M6 14h24l-6-6M34 26H10l6 6"/>',
    "clock": '<circle cx="20" cy="20" r="13"/><path d="M20 12v8l6 4"/>',
    "film": '<rect x="6" y="9" width="28" height="22" rx="2"/><path d="M6 15h4M6 25h4M30 15h4M30 25h4M14 9v22M26 9v22"/>',
    "speech": '<path d="M7 9h26v18H18l-7 6v-6H7z"/>',
    "people": '<circle cx="15" cy="15" r="5"/><circle cx="27" cy="16" r="4"/><path d="M6 33c0-6 4-9 9-9s9 3 9 9M24 33c0-4 2-6 5-6s6 2 6 6"/>',
    "pencil": '<path d="M8 32l3-9L28 6l6 6L17 29z"/><path d="M24 10l6 6"/>',
    "camera": '<rect x="5" y="12" width="20" height="16" rx="2"/><path d="M25 18l10-5v14l-10-5"/>',
    "scales": '<path d="M20 7v26M11 33h18M8 12h24"/><path d="M8 12l-4 9h8zM32 12l-4 9h8z"/>',
    "star": '<path d="M20 5l4.5 9.5L35 16l-7.5 7 2 10L20 28l-9.5 5 2-10L5 16l10.5-1.5z"/>',
    "window": '<rect x="5" y="7" width="30" height="26" rx="2"/><path d="M5 14h30M12 21h16M12 27h10"/>',
    "apps": '<rect x="6" y="6" width="11" height="11" rx="2"/><rect x="23" y="6" width="11" height="11" rx="2"/><rect x="6" y="23" width="11" height="11" rx="2"/><rect x="23" y="23" width="11" height="11" rx="2"/>',
    "magnifier": '<circle cx="18" cy="18" r="10"/><path d="M26 26l8 8"/>',
    "flow": '<rect x="13" y="5" width="14" height="8" rx="2"/><rect x="5" y="27" width="12" height="8" rx="2"/><rect x="23" y="27" width="12" height="8" rx="2"/><path d="M20 13v6M11 27v-4h18v4"/>',
    "logic": '<path d="M8 10h12c6 0 10 4 10 10s-4 10-10 10H8zM4 15h4M4 25h4M30 20h6"/>',
    "binary": '<text x="20" y="25" text-anchor="middle" font-size="12" font-family="monospace" fill="currentColor" stroke="none">1010</text>',
    "aa": '<text x="20" y="27" text-anchor="middle" font-size="16" font-family="Verdana, sans-serif" fill="currentColor" stroke="none">Aa</text>',
    "inout": '<path d="M6 20h14M14 14l6 6-6 6M34 20H20M26 14l-6 6 6 6"/>',
    "input": '<path d="M6 20h14M14 14l6 6-6 6M34 20H20M26 14l-6 6 6 6"/>',
}
UNIT_ICONS = {
    "types-of-computers": "monitor", "input-and-output": "inout", "storage-devices": "disk",
    "computer-networks": "network", "effects-of-using-ict": "scales", "ict-applications": "apps",
    "systems-life-cycle": "gear", "safety-and-security": "shield", "audience": "people",
    "communication": "speech", "file-management": "folder", "images": "image", "layout": "layout",
    "styles": "aa", "proofing": "check", "graphs-and-charts": "chart", "document-production": "document",
    "data-manipulation": "table", "presentations": "slides", "data-analysis": "chart",
    "website-authoring": "globe", "esafety-presentation": "lock", "spreadsheet-modelling": "table",
    "desktop-publishing": "document", "movie-making": "film", "web-design": "globe",
    "history-of-computers": "clock", "computer-components": "chip", "ev3-robotics": "robot",
    "blogging": "pencil", "whodunit-database": "magnifier", "vlogging": "camera",
    "advanced-powerpoint": "slides", "data-representation": "binary", "data-transmission": "transfer",
    "hardware": "chip", "software": "window", "the-internet-and-its-uses": "globe",
    "automated-and-emerging-technologies": "star", "algorithm-design-and-problem-solving": "flow",
    "programming": "code", "databases": "database", "boolean-logic": "logic",
}


def unit_icon(unit_slug):
    """The icon for a unit card, as inline SVG. Units with no icon of their own get a document drawing."""
    body = ICON_PATHS.get(UNIT_ICONS.get(unit_slug, "document"), ICON_PATHS["document"])
    return (f'<svg class="unit-icon-svg" viewBox="0 0 40 40" width="40" height="40" aria-hidden="true" '
            f'focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round">{body}</svg>')


def unit_card(key, topic, lessons, preview):
    """One unit card on a course page. It links to the unit's first lesson once that is built;
    until then it says "Coming soon" and is not a link."""
    unit = slug(topic)
    built = [i for i in lessons if i["course_key"] == key and i["unit"] == unit and lesson_link(i, preview)]
    label = f"{len(built)} lesson{'' if len(built) == 1 else 's'} ready" if built else "Coming soon"
    head = (f'<div class="card-head"><span class="unit-icon">{unit_icon(unit)}</span>'
            f'<div><p class="card-label">{label}</p><h3 class="card-title">{esc(topic)}</h3></div></div>')
    if built:
        return f'<a class="card card-link" id="{unit}" href="../lessons/{esc(built[0]["id"])}.html">{head}</a>'
    return f'<div class="card card-static" id="{unit}">{head}</div>'


def course_content(key, lessons, preview=False):
    """Course page: the course name, then each section as a grid of unit cards with an icon."""
    name, description = CATEGORIES[key]
    crumb = f'<a href="../index.html">Home</a> / <span aria-current="page">{esc(name)}</span>'
    sections = []
    for heading, topics in MENU.get(key, []):
        cards = "".join(unit_card(key, topic, lessons, preview) for topic in topics)
        sections.append(f'<section class="course-section"><h2 class="section-title">{esc(heading)}</h2>'
                        f'<div class="grid">{cards}</div></section>')
    body = "".join(sections) or '<p class="lead">No lessons yet. Check back soon.</p>'
    return (
        f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
        f'<section class="intro"><h1>{esc(name)}</h1><p class="lead">{esc(description)}</p></section>'
        f'{body}'
        f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>'
    )


def home_content(lessons=()):
    """Home page: the courses. The wording is a placeholder until the site text is written."""
    cards = []
    for key, (name, description) in CATEGORIES.items():
        count = sum(1 for item in lessons if item["course_key"] == key and item["migrated"])
        cards.append(
            f'<a class="card card-link" href="{key}/index.html">'
            f'<div class="card-head"><div><p class="card-label">{f"{count} lesson{'' if count == 1 else 's'} ready" if count else "Coming soon"}</p>'
            f'<h3 class="card-title">{esc(name)}</h3></div></div>'
            f'<p class="card-text">{esc(description)}</p></a>'
        )
    return (
        '<section class="intro"><h1>ICT Lounge</h1>'
        '<p class="lead">Computing and ICT lessons and notes for secondary students.</p></section>'
        '<h2 class="section-title">Courses</h2>'
        f'<div class="grid">{"".join(cards)}</div>'
    )


def static_pages():
    """Yield (slug, title, description, content) for each page listed in PAGES."""
    for slug, title, description in PAGES:
        text = (ROOT / "pages" / f"{slug}.html").read_text(encoding="utf-8")
        yield slug, title, description, text.replace("{{email}}", esc(CONTACT_EMAIL))


def sitemap_content(guides, lessons=(), preview=False):
    """Visitor-facing site map, built from the same data as the rest of the site."""
    page_links = "".join(
        f'<li><a href="{slug}.html">{esc(title)}</a></li>' for slug, title, _ in PAGES
    )
    sections = []
    for key, (name, _) in CATEGORIES.items():
        items = "".join(
            f'<li><a href="lessons/{esc(item["id"])}.html">{esc(item["title"])}</a></li>'
            for item in lessons if item["course_key"] == key and lesson_link(item, preview)
        ) or "<li>No lessons yet</li>"
        sections.append(f'<li><a href="{key}/index.html">{esc(name)}</a><ul>{items}</ul></li>')
    return (
        '<h1>Site map</h1><p class="lead">Every page on ICT Lounge.</p>'
        '<h2 class="section-title">Pages</h2>'
        '<ul class="sitemap"><li><a href="index.html">Home</a></li>'
        f'{page_links}<li><a href="sitemap.html">Site map</a></li></ul>'
        '<h2 class="section-title">Courses and lessons</h2>'
        f'<ul class="sitemap">{"".join(sections)}</ul>'
    )


# ---------- Index and sitemap ----------

def time_minutes(text):
    """Turn the free-text time column into a number of minutes for the search filter, or None if it has no number.

    Uses the first length of time in the text, and the longer end of a range ("30 to 60 minutes" is 60), so a guide
    never appears under a shorter time than it really takes. "1 hour 15 minutes" is 75."""
    t = (text or "").lower()
    if "to a day" in t:
        return 1440
    m = re.search(r"(\d+)\s*hours?\s*(?:and\s*)?(\d+)\s*minutes?", t)
    if m:
        return int(m.group(1)) * 60 + int(m.group(2))
    m = re.search(r"(\d+)(?:\s*to\s*(\d+))?\s*(second|minute|hour|day|week)", t)
    if m:
        unit = {"second": 1 / 60, "minute": 1, "hour": 60, "day": 1440, "week": 10080}[m.group(3)]
        return max(1, round(int(m.group(2) or m.group(1)) * unit))
    if "hour" in t:  # "A few hours", "Several hours to overnight"
        return 180
    return None


def search_records(guides):
    return [
        {
            "id": g["id"],
            "title": g["title"],
            "summary": g["summary"],
            "category": CATEGORIES[g["category"]][0],
            "difficulty": g.get("difficulty", ""),  # used by the search filters; "" when the guide has none
            "minutes": time_minutes(g.get("time")),  # used by the time filter; None when there is no time
            "tools": split_list(g["tools"]),
            "ingredients": split_list(g.get("ingredients")),
            "href": f"guides/{g['id']}.html",
        }
        for g in guides
    ]


def step_json(position, text, images):
    """One HowToStep: a short name (the first sentence), the full text and, if the step has a diagram, its image."""
    text = plain(text)   # structured data has no code chips
    name = re.split(r"(?<=[.!?])\s", text, maxsplit=1)[0].rstrip(".")
    step = {"@type": "HowToStep", "position": position, "name": name[:110], "text": text}
    if position - 1 < len(images) and slot_files(images[position - 1]):
        step["image"] = f"{SITE_URL}/images/{slot_files(images[position - 1])[0]}"   # the first diagram of the step
    return step


def howto_json_ld(guide):
    """schema.org HowTo markup, so search engines can understand the guide's steps."""
    images = split_slots(guide.get("step_images"))
    data = {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": guide["title"],
        "description": guide["summary"],
        "step": [
            step_json(n, text, images)
            for n, text in enumerate(split_list(guide["steps"]), 1)
        ],
    }
    tools = split_list(guide["tools"])
    if tools:
        data["tool"] = [{"@type": "HowToTool", "name": name} for name in tools]
    if guide.get("image"):
        data["image"] = share_image(guide["id"]) or f"{SITE_URL}/images/{guide['image']}"
    text = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{text}</script>'


def recipe_json_ld(guide):
    """schema.org Recipe markup, used instead of HowTo for a guide that has ingredients.

    Google only shows a recipe result when there is a photo, so the image is left out when the recipe has none."""
    images = split_slots(guide.get("step_images"))
    data = {
        "@context": "https://schema.org",
        "@type": "Recipe",
        "name": guide["title"],
        "description": guide["summary"],
        "author": {"@type": "Organization", "name": "ICT Lounge"},
        "recipeYield": guide["servings"],
        "recipeIngredient": split_list(guide["ingredients"]),
        "recipeInstructions": [
            step_json(n, text, images)
            for n, text in enumerate(split_list(guide["steps"]), 1)
        ],
    }
    if guide.get("photo"):
        data["image"] = f"{SITE_URL}/images/{guide['photo']}"
    text = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{text}</script>'


def sitemap_xml(paths, page_images=None):
    """page_images maps a page path to the image files on it, listed as image sitemap entries."""
    page_images = page_images or {}
    rows = ""
    for path in paths:
        pics = "".join(
            f"<image:image><image:loc>{SITE_URL}/images/{esc(name)}</image:loc></image:image>"
            for name in page_images.get(path, [])
        )
        rows += f"  <url><loc>{SITE_URL}/{path}</loc>{pics}</url>\n"
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"{rows}</urlset>\n"
    )


# ---------- Build ----------

def lesson_content(lesson, lessons, preview=False):
    """Body of one teaching lesson: breadcrumb, title, summary, key words, the converted lesson body,
    and an "In this unit" box. The box sits in a sticky right column on desktop (see the lesson
    layout in styles.css). lessons is the full list, used to build the unit's list of lessons."""
    body = (LESSON_DIR / "body" / f"{lesson['id']}.html").read_text(encoding="utf-8").replace("{{root}}", "../")
    unit_items = []
    for item in lessons:
        if item["unit"] != lesson["unit"]:
            continue
        if item["id"] == lesson["id"]:
            unit_items.append(f'<li><span class="unit-current" aria-current="page">{esc(item["title"])}</span></li>')
        elif item["migrated"] and (preview or item.get("status") == "published"):
            unit_items.append(f'<li><a href="{esc(item["id"])}.html">{esc(item["title"])}</a></li>')
        else:
            unit_items.append(f'<li><span class="unit-todo">{esc(item["title"])}</span></li>')
    crumb = f'<a href="../index.html">Home</a> / {esc(lesson["course"])} / {esc(lesson["unit_title"])}'
    keywords = ""
    if lesson.get("keywords"):
        keywords = (f'<div class="keywords"><p><strong>Key words:</strong> {esc(lesson["keywords"])}</p></div>')
    return (
        '<div class="lesson-layout">\n'
        '<article class="lesson">\n'
        f'<p class="breadcrumb">{crumb}</p>\n'
        f'<h1>{esc(lesson["title"])}</h1>\n'
        f'<p class="lead">{esc(lesson["summary"])}</p>\n'
        f'{keywords}\n{body}\n{lesson_end(lesson, lessons, preview)}\n{lesson_pager(lesson, lessons, preview)}\n'
        '</article>\n'
        '<aside class="lesson-side" aria-labelledby="unit-box-title">\n'
        '<div class="unit-box">\n'
        '<h2 class="unit-box-title" id="unit-box-title">In this unit</h2>\n'
        f'<p class="unit-name">{esc(lesson["unit_title"])}</p>\n'
        f'<ol class="unit-list">{"".join(unit_items)}</ol>\n'
        '</div>\n'
        '</aside>\n'
        '</div>'
    )


def main():
    # "python3 generate.py --preview" builds drafts too, into build-preview/ (never published as the live site).
    global OUT_DIR
    preview = "--preview" in sys.argv
    if preview:
        OUT_DIR = ROOT / "build-preview"

    guides, errors = read_guides(include_drafts=preview)
    if errors:
        print("Build stopped. Fix these rows in guides.csv:")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)

    template = LAYOUT_FILE.read_text(encoding="utf-8")
    lessons = load_lessons()
    NAV_TARGETS.update(topic_targets(lessons, preview))

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir()
    for folder in ("css", "js", "images"):  # copy static files if the folder exists
        if (ROOT / folder).exists():
            shutil.copytree(ROOT / folder, OUT_DIR / folder)

    paths = [""]  # sitemap entries, relative to SITE_URL
    page_images = {}  # page path -> image files on that page, for the image sitemap

    write(OUT_DIR / "index.html", render_page(
        template, root="", title="ICT Lounge",
        description="Computing and ICT lessons and notes for secondary students.",
        nav_active="home", content=home_content(lessons), path="", image=share_image(),
    ))

    page_count = 1
    for key, (name, description) in CATEGORIES.items():
        in_category = [g for g in guides if g["category"] == key]
        for filename, content in category_pages(key, in_category, lessons, preview):
            write(OUT_DIR / key / filename, render_page(
                template, root="../", title=f"{name} | ICT Lounge",
                description=description, nav_active=key, content=content,
                path=f"{key}/" if filename == "index.html" else f"{key}/{filename}",
            ))
            paths.append(f"{key}/" if filename == "index.html" else f"{key}/{filename}")
            page_count += 1

    for guide in guides:
        write(OUT_DIR / "guides" / f"{guide['id']}.html", render_page(
            template, root="../", title=f"{guide['title']} | ICT Lounge",
            description=guide["summary"], nav_active=guide["category"],
            content=guide_content(guide, guides), path=f"guides/{guide['id']}.html",
            extra_head=recipe_json_ld(guide) if guide.get("ingredients") else howto_json_ld(guide),
            image=share_image(guide["id"]), og_type="article",
        ))
        paths.append(f"guides/{guide['id']}.html")
        page_images[f"guides/{guide['id']}.html"] = [
            name for name in [guide.get("photo"), guide.get("image")]
            + [f for slot in split_slots(guide.get("step_images")) for f in slot_files(slot)] if name
        ]
        page_count += 1

    # Teaching lessons (content/lessons). Only lessons whose body has been converted are built.
    for lesson in lessons:
        if not lesson["migrated"] or (lesson.get("status") != "published" and not preview):
            continue
        write(OUT_DIR / "lessons" / f"{lesson['id']}.html", render_page(
            template, root="../", title=f"{lesson['title']} | ICT Lounge",
            description=lesson["summary"], nav_active=lesson["course_key"],
            content=lesson_content(lesson, lessons, preview), path=f"lessons/{lesson['id']}.html",
        ))
        paths.append(f"lessons/{lesson['id']}.html")
        page_count += 1
    if any(lesson.get("status") == "published" or preview for lesson in lessons if lesson["migrated"]) \
            and (LESSON_DIR / "images").exists():
        shutil.copytree(LESSON_DIR / "images", OUT_DIR / "images" / "lessons")  # only when a lesson page uses them

    # Static pages from pages/, plus the visitor-facing site map.
    for slug, title, description, content in static_pages():
        write(OUT_DIR / f"{slug}.html", render_page(
            template, root="", title=f"{title} | ICT Lounge",
            description=description, nav_active="", content=content, path=f"{slug}.html",
        ))
        paths.append(f"{slug}.html")
        page_count += 1

    write(OUT_DIR / "sitemap.html", render_page(
        template, root="", title="Site map | ICT Lounge",
        description="Every page on ICT Lounge.", nav_active="",
        content=sitemap_content(guides, lessons, preview), path="sitemap.html",
    ))
    paths.append("sitemap.html")
    page_count += 1

    # Search index, loaded by js/search.js. Written as a script file so it also works when opened from disk.
    write(OUT_DIR / "js" / "search-index.js",
          "window.FIXWISE_SEARCH = " + json.dumps(search_records(guides), ensure_ascii=False) + ";\n")
    write(OUT_DIR / "sitemap.xml", sitemap_xml(paths, page_images))
    # Tells search engines they may crawl everything, and where the sitemap is.
    write(OUT_DIR / "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")

    print(f"Built {len(guides)} guide(s) and {page_count} page(s) plus search index and sitemap in {OUT_DIR.name}/" + (" (PREVIEW: includes drafts, do not upload)" if preview else ""))


if __name__ == "__main__":
    main()
