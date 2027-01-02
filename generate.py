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

import base64
import csv
import hashlib
import html
import importlib
import json
import random
import math
import posixpath
import re
import shutil
import subprocess
import sys
import urllib.parse
from datetime import date, datetime
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote, unquote, urljoin

ROOT =Path(__file__).resolve().parent
CSV_FILE = ROOT / "guides.csv"
LAYOUT_FILE = ROOT / "templates" / "layout.html"
LESSON_DIR = ROOT / "content" / "lessons"   # teaching lessons converted from the old site
LESSONS_FILE = LESSON_DIR / "lessons.json"
OUT_DIR = ROOT / "build"
SITE_URL = "https://computelounge.com"  # live address: GitHub Pages custom domain (see CNAME written at build)

PAGE_SIZE = 12                      # guides per category page
LATEST_COUNT = 6                    # guides shown on the home page
SAFETY_CATEGORIES = set()  # add a category key here if its guides need a safety warning and a recorded check

# Compute Lounge courses. Each key is the course_key used in content/lessons/lessons.json.
CATEGORIES = {
    "ks3-ict": ("KS3", "Key Stage 3 ICT units for Years 7 to 9"),
    "igcse-ict": ("IGCSE ICT", "IGCSE Information Communication Technology: theory notes and practical guides"),
    "igcse-cs": ("IGCSE Computer Science", "Cambridge IGCSE Computer Science 0478: the syllabus topics, one at a time"),
}
# Courses hidden from visitors while Mark checks them. Their pages still build, so the direct address works (with noindex),
# but no menu, home page link, search, site map or Live Quiz Maker points to them. Empty the set to show them again.
HIDDEN_COURSES = {"igcse-cs",
                  # Non-basic coding courses (25 Dec 2026)
                  "logo-course-2", "html-course-2", "sql-course-2", "sql-course-3", "php-course-2", "python-course-2",
                  "logic-course-2", "flowchart-course-2",
                  # Tobbo parts 3 and 4, and every Excel course except Excel Basic (25 Dec 2026)
                  "blocks-course-3", "blocks-course-4", "excel-igcse", "excel-advanced", "excel-expert",
                  # PowerPoint, Word and Access Intermediate (26 Dec 2026)
                  "powerpoint-igcse", "word-igcse", "access-igcse", "word-advanced", "access-advanced", "powerpoint-advanced", "powerpoint-expert", "access-expert", "word-expert",
                  # Data Analysis Intermediate (26 Dec 2026)
                  "data-course-2",
                  # Data Analysis Advanced (30 Dec 2026)
                  "data-course-3",
                  # Command Prompt (27 Dec 2026)
                  "cmd-course", "cmd-course-2", "cmd-course-3",
                  # C++ (2 Jan 2027): the lessons are still to be written
                  "cpp-course", "cpp-course-2", "cpp-course-3",
                  # Linux Intermediate and Advanced, hidden until Mark has checked them (Linux Basic is public since 2 Jan 2027)
                  "linux-course-2", "linux-course-3",
                  # Windows 11 (27 Dec 2026)
                  "windows-course",
                  # Computer Essentials (was Computer Basics) (27 Dec 2026)
                  "computer-course", "computer-course-2", "computer-course-3",
                  # Artificial Intelligence (27 Dec 2026)
                  "ai-course",
                  # Clackety Intermediate and Advanced, hidden until Mark has checked them (29 Dec 2026)
                  "clackety-course-2", "clackety-course-3",
                  # 3D Design Intermediate and Advanced, hidden until Mark has checked them (31 Dec 2026)
                  "cad-course-2", "cad-course-3",
                  # Chatbots Basic, hidden until Mark has checked it (31 Dec 2026)
                  "chatbot-course",
                  # Chatbots Intermediate, hidden until Mark has checked it (31 Dec 2026)
                  "chatbot-course-2",
                  # Chatbots Advanced, hidden until Mark has checked it (31 Dec 2026)
                  "chatbot-course-3",
                  # Electronics Basic, hidden until Mark has checked it (1 Jan 2027)
                  "electronics-course"}
SOON_COURSES = HIDDEN_COURSES - {"igcse-cs"}   # listed in the menus as "Coming soon", with no link (27 Dec 2026)
HIDDEN_LIST_PAGE = "hidden-courses.html"   # Mark's private list of the hidden courses; nothing links to it
CPP_TEST_PAGE = "cpp-test.html"   # Hidden page to test the C++ engine on real devices (js/cpp-test.js). Delete when the C++ Editor is published
SHOWN_COURSES = [key for key in CATEGORIES if key not in HIDDEN_COURSES]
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
# The Fixwise how-to guides (guides.csv) are not part of Compute Lounge. Set to True to build them again.
GUIDES_ENABLED = False

def _load_site_settings():
    """Read site.json (contact email and similar settings) so personal details are not hard-coded here."""
    path = ROOT / "site.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


SITE_SETTINGS = _load_site_settings()
CONTACT_EMAIL = SITE_SETTINGS.get("contact_email", "")  # set in site.json

# Static pages: (file name in pages/ without .html, page title, meta description)
PAGES = [
    ("about", "About us", "About Compute Lounge, who the lessons are for, how they are organised by course and unit, and how to use them."),
    ("contact", "Contact us", "Contact Compute Lounge to send a question, report a mistake in a lesson, or suggest a topic you would like to see added."),
    ("privacy", "Privacy policy", "The Compute Lounge privacy policy: what information the site collects, how it is used and how you can contact us about it."),
    ("terms", "Terms of use", "The terms of use for Compute Lounge: how you may use the lessons, what is not allowed and the limits of our responsibility."),
    ("licence", "Licence", "Who owns the Compute Lounge lessons and pictures, and how teachers and students may use them."),
    ("image-credits", "Image credits", "Who made the pictures used in Compute Lounge lessons, with the licence and original source for each image."),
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


# Links to a folder's index page use the folder address ("../" or "../ks3-ict/"), never
# "index.html". Both addresses show the same page, so using only one avoids duplicate URLs.
INDEX_LINK = re.compile(r'href="((?:[^"#?:/]+/|\.\./)*)index\.html((?:#[^"]*)?)"')


def folder_links(html):
    """Turn href="../index.html#x" into href="../#x" and href="index.html" into href="./"."""
    return INDEX_LINK.sub(lambda m: f'href="{m.group(1) or "./"}{m.group(2)}"', html)


SIDE_COLUMN = re.compile(r'<aside class="(lesson-side[^"]*)"[^>]*>\n')


def add_explore_row(path, text):
    """Put a closed "Explore the Site" row at the top of a right-hand column (desktop only, css .explore-row).
    Left out on course landing pages (course-side: the full Explore card is already there) and coding lessons (pc-side),
    except the 3D Design lessons, where Mark asked for it (26 Dec 2026)."""
    found = SIDE_COLUMN.search(text)
    if not found:
        return text
    classes = found.group(1).split()
    here = path.relative_to(OUT_DIR).as_posix()
    if "course-side" in classes or ("pc-side" in classes and "pc-side--home" not in classes and not here.startswith("cad-course")):
        return text
    row = ('<details class="explore-row">\n<summary>Explore the Site</summary>\n'
           + explore_groups(here=here, root="../" * here.count("/")) + '\n</details>\n')
    return text[:found.end()] + row + text[found.end():]


@lru_cache(maxsize=None)
def hidden_lesson_pages():
    """The addresses of the lesson pages of hidden courses."""
    return frozenset(f"lessons/{i['id']}.html" for i in load_lessons() if i["course_key"] in HIDDEN_COURSES)


def is_hidden(href):
    """True for the address (from the site root) of a page that belongs to a hidden course."""
    href = href.split("#")[0]
    return href == HIDDEN_LIST_PAGE or href.split("/")[0] in HIDDEN_COURSES or href in hidden_lesson_pages()


def drop_hidden_links(path, text):
    """On pages that stay visible, remove links to hidden pages: a list item that starts with one goes (and its list and
    "Learn how it works" heading, if nothing is left); a link inside a sentence stays as plain words."""
    page = path.relative_to(OUT_DIR).as_posix()
    if not HIDDEN_COURSES or is_hidden(page):
        return text

    def hidden(href):
        return ":" not in href and not href.startswith("#") and is_hidden(posixpath.normpath(posixpath.join(posixpath.dirname(page), href)))

    text = re.sub(r'<li><a href="([^"]*)"[^>]*>(?:(?!</li>).)*</li>\s*', lambda m: "" if hidden(m[1]) else m[0], text, flags=re.S)
    text = re.sub(r'(?:<h2>Learn how it works</h2>\s*)?(?:<p>These lessons explain[^<]*</p>\s*)?<ul>\s*</ul>\s*', "", text)
    # A "Next course" button to a hidden course goes altogether (its class comes before its href).
    text = re.sub(r'<a class="quiz-button[^"]*" href="([^"]*)"[^>]*>(?:(?!</a>).)*</a>', lambda m: "" if hidden(m[1]) else m[0], text, flags=re.S)
    return re.sub(r'<a href="([^"]*)"[^>]*>(.*?)</a>', lambda m: m[2] if hidden(m[1]) else m[0], text, flags=re.S)


def write(path, text):
    """Create the folder if needed, then write the file as UTF-8."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".html":
        text = folder_links(drop_hidden_links(path, add_explore_row(path, credit_links(text))))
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

TITLE_SUFFIX = " | Compute Lounge"


def search_title(title):
    """The <title> text. Search results show about 60 characters, so a long title loses its " | Compute Lounge" ending
    (the page's own title is the part people search for). Short titles keep it."""
    if len(title) > 62 and title.endswith(TITLE_SUFFIX):
        title = title[:-len(TITLE_SUFFIX)]
    # Still too long: drop the course or series label at the end, one rule at a time, until it fits in 65 characters.
    for rule in TITLE_TRIMS:
        if len(title) <= 65:
            break
        title = rule.sub("", title)
    return title

TITLE_TRIMS = [re.compile(p) for p in (
    r",\s*Coding for Ages \d+ to \d+$",                                      # ", Coding for Ages 6 to 7" (Tobbo courses)
    r"\s\|\s(?:Computing|Gaming) History Timeline$",                           # " | Computing History Timeline"
    r"\s\|\s(?:HTML and CSS Advanced|Python Intermediate|Logo Intermediate)$",  # " | Python Intermediate" (notes pages)
    r":\s[^:|]+? Section \d+$",                                                # ": HTML and CSS Advanced Section 8"
)]

def nav_chip(href, label, active):
    current = ' aria-current="page"' if active else ""
    return f'<a class="nav-chip" href="{href}"{current}>{esc(label)}</a>'


# Tooltips for the header menu buttons and the rows down the left of each menu panel (Mark, 22 Dec 2026).
# Keyed by the words on the link. A new menu or row needs a line here, or it has no tooltip.
HEADER_TIPS = {
    "School Lessons": "School lessons for KS3, IGCSE ICT and IGCSE Computer Science",
    "Coding Courses": "Step by step coding courses, from block coding to Python",
    "Computer Skills": "Excel, Word, PowerPoint and Access courses, step by step",
    "News": "Weekly technology, AI and gaming news",
    "Blog": "Articles on computing history, gaming history and best-selling games",
    "Tools": "Free online tools for PDFs, numbers, code, images, video and colour",
    "Game Vault": "Open source games you can play in your browser",
    "Guides": "Free and paid PDF guides",
    "KS3": "KS3 ICT lessons for younger secondary students",
    "IGCSE ICT": "IGCSE ICT lessons, unit by unit",
    "IGCSE Computer Science": "IGCSE Computer Science lessons, unit by unit",
    "Starter Coding": "First steps in coding: block coding and Logo",
    "Web Coding": "Build web pages with HTML, CSS and JavaScript",
    "Programming": "Learn to program with Python, or in 1980s BASIC",
    "Computer Science": "How computers make decisions: logic gates and flowcharts",
    "Spreadsheets": "Excel courses from beginner to advanced",
    "Word Processing": "Word course for beginners",
    "Presentations": "PowerPoint courses: beginner and IGCSE ICT",
    "Databases": "Access course for beginners",
    "All Blog Posts": "Every blog article, grouped by category",
    "All Guides": "Every free guide, grouped by category",
    "Coding": "Guides for making programs with blocks",
    "Web Design": "Build a website with HTML and CSS, step by step",
    "3D Design": "Build 3D models in your browser, step by step",
    "Artificial Intelligence": "Guides to using free AI chat tools",
    "Computer and Gaming History": "Stories of the computers, companies and games that made history",
    "Historical Timelines": "Computing and gaming history, shown in date order",
    "Video Game Articles": "Top 10 best-selling games and other game articles",
    "PDF tools": "Merge, split, edit, compress, convert and protect PDF files",
    "Classroom and revision tools": "Name picker, group maker, live quizzes, flash cards and revision games",
    "Coding and logic tools": "Block coding, code editors, flowcharts, logic circuits and truth tables",
    "Number, data and code tools": "Convert numbers and text, make practice data, and use Morse code and ciphers",
    "Design and media tools": "Pick colours, make 3D shapes, CVs and QR codes, and convert images, video and e-books",
}
HEADER_TIP_LINK = re.compile(r'<(a|button) (class="(?:nav-chip nav-group-btn|nav-split-tab)[^"]*"[^>]*)>(.*?)</\1>', re.S)


def header_tips(nav_html):
    """Adds a title (tooltip) to each menu button and left-hand row that has a line in HEADER_TIPS."""
    def add(match):
        tag, attrs, inner = match.groups()
        label = " ".join(html.unescape(re.sub(r"<svg.*?</svg>|<[^>]+>", " ", inner, flags=re.S)).split())
        tip = HEADER_TIPS.get(label)
        return f'<{tag} {attrs} title="{esc(tip)}">{inner}</{tag}>' if tip else match.group(0)
    return HEADER_TIP_LINK.sub(add, nav_html)


def drawer_link(href, label, active, extra=""):
    """One link in the phone slide-in menu. extra adds a class, e.g. " drawer-sub" for a link inside a group."""
    current = ' aria-current="page"' if active else ""
    return f'<a class="drawer-link{extra}" href="{href}"{current}>{esc(label)}</a>'


# Icon for each main row of the phone menu (24 x 24 stroke paths). The colour of each row is set in styles.css
# (.drawer-group--courses and so on). Site Information has its row in templates/layout.html.
DRAWER_ICONS = {
    "guides": "M6 3h9l4 4v14H6zM15 3v4h4M9 12h7M9 16h7",
    "home": "M4 11l8-7 8 7v9h-5.5v-6h-5v6H4z",
    "courses": "M12 5L2 10l10 5 10-5zM6 12.2V17c2 1.6 4 2.2 6 2.2s4-.6 6-2.2v-4.8",
    "coding": "M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16",
    "skills": "M3 5h18v11H3zM9 20h6M12 16v4",
    "news": "M4 5h13v14H6a2 2 0 0 1-2-2zM17 9h3v8a2 2 0 0 1-2 2M7.5 9h6M7.5 12.5h6M7.5 16h4",
    "blog": "M4 20l1-4L16 5l3 3L8 19zM14 7l3 3M13 20h7",
    "tools": "M15 6a4 4 0 0 0-5 5l-6 6 3 3 6-6a4 4 0 0 0 5-5l-2.5 2.5-3-3z",
    "games": "M6 8h12a4 4 0 0 1 4 4v2a3 3 0 0 1-5.5 1.6L15.5 14h-7l-1 1.6A3 3 0 0 1 2 14v-2a4 4 0 0 1 4-4zM7 10v3M5.5 11.5h3M16 11.5h.01M18 13h.01",
}


def drawer_icon(key):
    return (f'<span class="drawer-icon"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{DRAWER_ICONS[key]}"/></svg></span>')


def drawer_main(key, label, inner):
    """One main row of the phone menu (icon, name, arrow) that opens to show its links. Every row starts closed."""
    return (f'<details class="drawer-group drawer-group--{key}"><summary class="drawer-link drawer-group-summary">{drawer_icon(key)}'
            f'<span>{esc(label)}</span></summary><div class="drawer-list">{inner}</div></details>')


def drawer_sublist(label, inner):
    """A list inside a main row that opens and closes on its own, e.g. Web Coding inside Coding Courses."""
    return (f'<details class="drawer-section"><summary class="drawer-link drawer-sub drawer-section-summary"><span>{esc(label)}</span></summary>'
            f'<div class="drawer-list">{inner}</div></details>')


CHEVRON = ('<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" '
           'stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')


# Where each menu topic links. main() fills this in with topic_targets() before any page is written.
NAV_TARGETS = {}
# Unit overview page for each topic that has one (and a built lesson). main() fills this in with overview_targets().
OVERVIEW_TARGETS = {}
# Number of built lessons for each (course key, topic slug). main() fills this in; the header School Lessons panel shows it.
UNIT_LESSON_COUNT = {}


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
                targets[(key, slug(topic))] = (f"{key}/{slug(topic)}.html" if unit_has_overview(slug(topic))
                                               else f"{key}/index.html#{slug(topic)}")
    done = set()
    for item in sorted(lessons, key=lambda i: i["order"]):
        pair = (item["course_key"], item["unit"])
        if pair in targets and pair not in done and lesson_link(item, preview):
            targets[pair] = f"lessons/{item['id']}.html"
            done.add(pair)
    return targets


def overview_targets(lessons, preview):
    """Map (course key, topic slug) to the unit overview page, for each unit that has an overview page
    (a unit with no lessons yet, such as the practical units, still gets its overview page)."""
    return {(key, slug(topic)): f"{key}/{slug(topic)}.html"
            for key, sections in MENU.items() for _, topics in sections for topic in topics
            if unit_has_overview(slug(topic))}


def topic_url(root, key, topic):
    """Link for one topic in the header or the phone menu."""
    return root + NAV_TARGETS.get((key, slug(topic)), f"{key}/index.html#{slug(topic)}")


def desktop_topic_url(root, key, topic):
    """Link for one topic in the header panel and the phone menu: the unit overview page when the unit has one,
    otherwise the same link as topic_url."""
    target = OVERVIEW_TARGETS.get((key, slug(topic)))
    return root + target if target else topic_url(root, key, topic)


SPLIT_ARROW = ('<svg class="nav-split-arrow" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false">'
               '<path d="M9 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
               'stroke-linejoin="round"/></svg>')


def split_panel(panel_id, panel_class, items, list_class="", foot="", hrefs=None, grouped=()):
    """A header panel with two columns on desktop: a row (tab) for each item on the left, with an arrow, and the
    selected item's links on the right. items: (id, label, active, body_html). The first item is selected when none is
    active. Tablets and browsers without JavaScript show every item's links in the columns, as before (css nav-split).
    hrefs: optional {item id: address}. A row with an address is a link (hover or focus still shows its list on the
    right; a click follows the link); a row without one is a button.
    grouped: ids of rows whose right side shows a heading for each group of cards (like the PDF Tools row) instead of one grid."""
    if items and not any(active for _, _, active, _ in items):
        items = [(i, l, n == 0, b) for n, (i, l, _, b) in enumerate(items)]
    tabs, lists = [], []
    for item_id, label, active, body in items:
        on = " is-active" if active else ""
        href = (hrefs or {}).get(item_id)
        opener = (f'<a class="nav-split-tab{on}" href="{href}"' if href else f'<button class="nav-split-tab{on}" type="button"')
        tabs.append(f'{opener} aria-expanded="{"true" if active else "false"}" '
                    f'aria-controls="{item_id}"><span>{esc(label)}</span>{SPLIT_ARROW}</{"a" if href else "button"}>')
        extra = (" " + list_class) if list_class else ""
        if list_class and (item_id == "nav-tools-pdf" or item_id in grouped):
            extra += " nav-split-list--pdf"
        lists.append(f'<div class="nav-split-list{on}{extra}" id="{item_id}">{body}</div>')
    return (f'<div class="nav-group-panel {panel_class}" id="{panel_id}">'
            f'<div class="nav-tool-cols"><div class="nav-split-tabs">{"".join(tabs)}</div>'
            f'<div class="nav-split-lists">{"".join(lists)}</div></div>{foot}</div>')


def courses_nav_group(root, nav_active):
    """The School Lessons entry in the tablet and larger header: one button that opens a panel. On desktop the panel has a row
    for each course on the left (with an arrow); hovering or clicking one shows its sections and topics on the right.
    Each topic is a card with its unit icon and the number of built lessons."""
    current = " is-current" if nav_active in CATEGORIES else ""
    items = []
    for key in SHOWN_COURSES:
        course = CATEGORIES[key][0].replace("Computer Science", "CS")   # short in the section headings
        sections = []
        for heading, topics in MENU.get(key, []):
            cards = []
            for topic in topics:
                count = UNIT_LESSON_COUNT.get((key, slug(topic)), 0)
                blurb = f"{count} lesson{'s' if count != 1 else ''}" if count else "Coming soon"
                cards.append(
                    f'<a class="nav-chip nav-tool nav-unit" href="{desktop_topic_url(root, key, topic)}">'
                    f'{unit_icon(slug(topic), root)}'
                    f'<span class="nav-tool-text"><span class="nav-tool-name">{esc(topic)}</span>'
                    f'<span class="nav-tool-blurb">{blurb}</span></span></a>')
            sections.append(f'<div class="nav-tool-group"><p class="nav-tool-heading">{esc(course)} · {esc(heading)}</p>{"".join(cards)}</div>')
        if any(p["course_key"] == key for p in PAPERS):
            # Inside the first column (under Theory), which is the shorter one, so it shows without scrolling.
            sections[0] = sections[0].removesuffix('</div>') + (f'<p class="nav-tool-heading">{esc(course)} · Exam Practice</p>'
                            f'<a class="nav-chip nav-tool nav-unit" href="{root}{key}/{PAPER_OVERVIEW}">{unit_icon(slug(PAPER_CARD), root)}'
                            f'<span class="nav-tool-text"><span class="nav-tool-name">{PAPER_CARD}</span>'
                            f'<span class="nav-tool-blurb">Paper 1 (Theory)</span></span></a></div>')
        if theory_list(key):
            sets = len({p["set"] for p in theory_list(key)})
            sections[0] = sections[0].removesuffix('</div>') + (f'<p class="nav-tool-heading">{esc(course)} · Exam Practice</p>'
                            f'<a class="nav-chip nav-tool nav-unit" href="{root}{key}/{THEORY_PAGE}">{unit_icon("past-paper-practice", root)}'
                            f'<span class="nav-tool-text"><span class="nav-tool-name">{THEORY_CARD}</span>'
                            f'<span class="nav-tool-blurb">{sets} set{"" if sets == 1 else "s"}</span></span></a></div>')
        if mind_maps(key):
            sections[0] = sections[0].removesuffix('</div>') + (f'<p class="nav-tool-heading">{esc(course)} · Revision</p>'
                            f'<a class="nav-chip nav-tool nav-unit" href="{root}{key}/{MIND_PAGE}">{unit_icon("mind-maps", root)}'
                            f'<span class="nav-tool-text"><span class="nav-tool-name">{MIND_CARD}</span>'
                            f'<span class="nav-tool-blurb">{len(mind_maps(key))} units</span></span></a></div>')
        items.append((f"nav-course-{key}", CATEGORIES[key][0], nav_active == key, "".join(sections)))
    foot = "".join(nav_chip(f"{root}{key}/index.html", f"All {CATEGORIES[key][0]}", nav_active == key) for key in SHOWN_COURSES)
    return (f'<div class="nav-group nav-group--wide">'
            f'<button class="nav-chip nav-group-btn{current}" type="button" aria-expanded="false" '
            f'aria-controls="nav-group-courses"><span>School Lessons</span>{CHEVRON}</button>'
            + split_panel("nav-group-courses", "nav-group-panel--mega nav-group-panel--split", items,
                          foot=f'<div class="nav-mega-foot">{foot}</div>',
                          hrefs={f"nav-course-{key}": f"{root}{key}/index.html" for key in SHOWN_COURSES})
            + '</div>')


# The Coding Courses entry in the header: a dropdown with a card for each HTML and Python course (same style as the Blog and Tools panels).
# A course is listed only once its content exists. Icons are 24x24 stroke paths drawn by .tool-ico.
PYTHON_CARDS = [
    ("blocks-course", "Code with Tobbo", "Block coding for ages 4 to 5",
     "M3 6h8v5H3zM13 6h8v5h-8zM3 13h8v5H3zM14 15.5h6M17 12.5v6"),
    ("blocks-course-2", "Tobbo's Coding Quest", "Block coding for ages 6 to 7",
     "M3 4h8v5H3zM6 9v3h9M15 9h6v6h-6zM6 12v4h3M9 15h6v5H9z"),
    ("blocks-course-3", "Tobbo's Polar Expedition", "Block coding for ages 8 to 9",
     "M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18zM12 7l3 8-3-2-3 2z"),
    ("blocks-course-4", "Tobbo's Game Workshop", "Make games with blocks for ages 9 to 10",
     "M7 7h10a5 5 0 0 1 5 5v2a3 3 0 0 1-5.5 1.6L15.5 14h-7l-1 1.6A3 3 0 0 1 2 14v-2a5 5 0 0 1 5-5zM7.5 9v3M6 10.5h3M16 10.5h2"),
    ("clackety-course", "Clackety Basic", "Build an animated show with blocks, ages 10 and up",
     "M4 3h3l1 1.5h3L12 3h8v5h-8l-1 1.5H8L7 8H4zM4 8v5h3l1 1.5h3l1-1.5h5V8M4 13v6h3l1 1.5h3l1-1.5h8v-6h-4"),
    ("clackety-course-2", "Clackety Intermediate", "Make a rocket game with blocks",
     "M4 3h3l1 1.5h3L12 3h8v5h-8l-1 1.5H8L7 8H4zM4 8v5h3l1 1.5h3l1-1.5h5V8M4 13v6h3l1 1.5h3l1-1.5h8v-6h-4"),
    ("clackety-course-3", "Clackety Advanced", "Lists, clones and your own blocks",
     "M4 3h3l1 1.5h3L12 3h8v5h-8l-1 1.5H8L7 8H4zM4 8v5h3l1 1.5h3l1-1.5h5V8M4 13v6h3l1 1.5h3l1-1.5h8v-6h-4"),
    ("logo-course", "Logo Basic", "Draw shapes and patterns with the turtle",
     "M12 3c-3 0-5 3-5 6.5S9 16 12 16s5-3 5-6.5S15 3 12 3zM7 9H4M20 9h-3M8 15l-2 3M16 15l2 3M12 16v5"),
    ("logo-course-2", "Logo Intermediate", "Algorithms, logic, lists and games",
     "M4 5h7v5H4zM13 14h7v5h-7zM7.5 10v6.5H13M16.5 14V8.5H11"),
    ("html-course", "HTML Basic", "Build your first web pages",
     "M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"),
    ("css-course", "CSS Basic", "Colour and style your web pages",
     "M6 4h12a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zM8 9h8M8 12.5h4M14.5 15.5a1.5 1.5 0 1 0 3 0a1.5 1.5 0 1 0-3 0"),
    ("html-course-2", "HTML and CSS Advanced", "Style a whole website with CSS",
     "M4 4h16v16H4zM4 9h16M9 9v11M12.5 13h4M12.5 16.5h4"),
    ("markdown-course", "Markdown Basic", "Format text the easy way",
     "M4 5h16a1.5 1.5 0 0 1 1.5 1.5v11A1.5 1.5 0 0 1 20 19H4a1.5 1.5 0 0 1-1.5-1.5v-11A1.5 1.5 0 0 1 4 5zM6 15.5v-7l3 3.5 3-3.5v7M17 8.5v7M14.8 13.3l2.2 2.2 2.2-2.2"),
    ("js-course", "JavaScript Basic", "Make web pages do things",
     "M4 4h16v16H4zM10 9v6.5a2 2 0 0 1-4 0M17.5 9.5a2 2 0 0 0-3.5 1c0 2.5 4 1.5 4 4a2 2 0 0 1-3.8 1"),
    ("sql-course", "SQL Basic", "Ask questions of data",
     "M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3zM4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"),
    ("sql-course-2", "SQL Intermediate", "Group rows and join tables",
     "M4 5c0-1.1 2.7-2 6-2s6 .9 6 2-2.7 2-6 2-6-.9-6-2zM4 5v11c0 1.1 2.7 2 6 2M16 5v5M4 10.5c0 1.1 2.7 2 6 2M14 14h7v7h-7zM14 17.5h7"),
    ("sql-course-3", "SQL Advanced", "Build big reports in small steps",
     "M3 5c0-1.1 2.5-2 5.5-2s5.5.9 5.5 2-2.5 2-5.5 2S3 6.1 3 5zM3 5v11c0 1.1 2.5 2 5.5 2M14 5v3.5M3 10.5c0 1.1 2.5 2 5.5 2M13 21v-4M17 21v-7M21 21V11"),
    ("php-course", "PHP Basic", "Pages that build themselves",
     "M3 4h18v7H3zM3 13h18v7H3zM6.5 7.5h1M6.5 16.5h1M11 7.5h6.5M11 16.5h6.5"),
    ("php-course-2", "PHP and SQL", "Pages that remember",
     "M3 3h18v6H3zM6.5 6h1M11 6h6.5M12 9v3M6 14.5c0-1.4 2.7-2.5 6-2.5s6 1.1 6 2.5-2.7 2.5-6 2.5-6-1.1-6-2.5zM6 14.5V19c0 1.4 2.7 2.5 6 2.5s6-1.1 6-2.5v-4.5"),
    ("python-course", "Python Basic", "Learn Python by drawing with the turtle",
     "M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"),
    ("python-course-2", "Python Intermediate", "Real projects and Cambridge pseudocode",
     "M3 5h18v14H3zM7 10l3 2-3 2M12 15h5"),
    ("chatbot-course", "Chatbots Basic", "Build a bot that talks back, in Python",
     "M4 4h16v12H11l-5 4v-4H4zM9 9v2M15 9v2M9.5 13h5"),
    ("chatbot-course-2", "Chatbots Intermediate", "A smarter bot: scores, conversations and memory",
     "M4 4h16v12H11l-5 4v-4H4zM9 9v2M15 9v2M9.5 13h5"),
    ("chatbot-course-3", "Chatbots Advanced", "Give your bot an AI brain, with safety checks",
     "M4 4h16v12H11l-5 4v-4H4zM9 9v2M15 9v2M9.5 13h5"),
    ("basic-course", "Code Like It's 1982", "Build an 8-bit space game in BASIC",
     "M3 4h18v12H3zM7 20h10M12 16v4M12 6.5l3 5.5H9z"),
    ("logic-course", "Logic Gates Basic", "Build circuits that decide",
     "M2 9h5M2 15h5M7 5h5a7 7 0 0 1 0 14H7zM19 12h3"),
    ("logic-course-2", "Logic Gates Advanced", "All six gates for GCSE and IGCSE",
     "M1.5 9h4M1.5 15h4M5.5 5h5a7 7 0 0 1 0 14h-5zM21.5 12a2 2 0 1 0-4 0 2 2 0 0 0 4 0zM21.5 12h1.5"),
    ("flowchart-course", "Flowcharts Basic", "Draw your steps, then run them",
     "M8 2h8v4H8zM12 6v3M12 9l5 4-5 4-5-4zM12 17v2M8 19h8v3H8z"),
    ("flowchart-course-2", "Flowcharts Advanced", "Algorithms for IGCSE and GCSE",
     "M8 2h8v5H8zM12 7v5M4 16v-4h16v4M1.5 16h5v5h-5zM9.5 16h5v5h-5zM17.5 16h5v5h-5zM12 12v4"),
]


def python_courses(soon=False):
    """The built courses. soon: also the hidden ones that the menus list as "Coming soon"."""
    built = {"python-course": PYCOURSE, "python-course-2": PYCOURSE2, "chatbot-course": CHATCOURSE, "chatbot-course-2": CHATCOURSE2, "chatbot-course-3": CHATCOURSE3, "html-course": HTMLCOURSE, "css-course": CSSCOURSE, "html-course-2": HTMLCOURSE2, "markdown-course": MDCOURSE, "js-course": JSCOURSE, "sql-course": SQLCOURSE, "sql-course-2": SQLCOURSE2, "sql-course-3": SQLCOURSE3, "php-course": PHPCOURSE, "php-course-2": PHPCOURSE2, "logo-course": LOGOCOURSE,
             "logo-course-2": LOGOCOURSE2, "logic-course": LOGICCOURSE, "logic-course-2": LOGICCOURSE2, "flowchart-course": FLOWCOURSE, "flowchart-course-2": FLOWCOURSE2, "basic-course": BASICCOURSE, "blocks-course": BLOCKSCOURSE, "blocks-course-2": BLOCKSCOURSE2, "blocks-course-3": BLOCKSCOURSE3, "blocks-course-4": BLOCKSCOURSE4, "clackety-course": CLACKCOURSE, "clackety-course-2": CLACKCOURSE2, "clackety-course-3": CLACKCOURSE3}
    return [(key, label, blurb, icon) for key, label, blurb, icon in PYTHON_CARDS if built.get(key) and key not in (HIDDEN_COURSES - SOON_COURSES if soon else HIDDEN_COURSES)]


# The Coding Courses menu is split into three headings, each with its two courses.
# Each heading has sub-headings (like the PDF Tools groups in the Tools menu), shown on the right of the desktop panel.
COURSE_SUBGROUPS = [
    ("Starter Coding", [("Block coding", ("blocks-course", "blocks-course-2", "blocks-course-3", "blocks-course-4", "clackety-course", "clackety-course-2", "clackety-course-3")), ("Logo", ("logo-course", "logo-course-2"))]),
    ("Web Coding", [("HTML and CSS", ("html-course", "css-course", "html-course-2")), ("Markdown", ("markdown-course",)), ("JavaScript", ("js-course",)), ("Databases", ("sql-course", "sql-course-2", "sql-course-3")), ("PHP", ("php-course", "php-course-2"))]),
    ("Programming", [("Python", ("python-course", "python-course-2")), ("Chatbots", ("chatbot-course", "chatbot-course-2", "chatbot-course-3")), ("BASIC", ("basic-course",))]),
    ("Computer Science", [("Logic Gates", ("logic-course", "logic-course-2")), ("Flowcharts", ("flowchart-course", "flowchart-course-2"))]),
]
COURSE_GROUPS = [(heading, tuple(k for _, keys in subs for k in keys)) for heading, subs in COURSE_SUBGROUPS]


def course_groups(soon=False):
    """[(heading, [(key, label, blurb, icon), ...]), ...] for the built courses; a heading with no built course is left out."""
    cards = {card[0]: card for card in python_courses(soon)}
    groups = [(heading, [cards[key] for key in keys if key in cards]) for heading, keys in COURSE_GROUPS]
    return [(heading, items) for heading, items in groups if items]


def menu_card(root, key, label, blurb, icon, live, current):
    """One course card in a header panel. A course that is not ready says "Coming soon" and is not a link."""
    inner = (f'<svg class="tool-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{icon}"/></svg>'
             f'<span class="nav-tool-text"><span class="nav-tool-name">{esc(label)}</span><span class="nav-tool-blurb">{esc(blurb if live else "Coming soon")}</span></span>')
    if not live:
        return f'<span class="nav-chip nav-tool nav-tool--soon">{inner}</span>'
    mark = ' aria-current="page"' if current else ""
    return f'<a class="nav-chip nav-tool" href="{root}{key}/index.html"{mark}>{inner}</a>'


def drawer_course(root, key, label, live, current):
    """One course in the phone menu."""
    if not live:
        return f'<span class="drawer-link drawer-sub drawer-soon">{esc(label)}: coming soon</span>'
    return drawer_link(f"{root}{key}/index.html", label, current, " drawer-sub")


def python_nav_group(root, nav_active):
    """The Coding Courses entry in the tablet and larger header, in the same split style as the School Lessons and Tools panels.
    On desktop the left column has a row for each kind of course (Starter Coding, Web Coding, Programming, Computer Science); hovering or
    clicking a row shows its course cards on the right. Tablets and browsers without JavaScript show every group in columns."""
    keys = [key for _, items in course_groups(True) for key, _, _, _ in items]
    current = " is-current" if nav_active in keys else ""
    items = []
    built = {card[0]: card for card in python_courses(True)}
    for heading, cards in course_groups(True):
        body = ""
        for sub, sub_keys in dict(COURSE_SUBGROUPS)[heading]:
            sub_cards = [built[key] for key in sub_keys if key in built]
            if sub_cards:
                body += (f'<div class="nav-tool-group"><p class="nav-tool-heading">{esc(sub)}</p>'
                         + "".join(menu_card(root, key, label, blurb, icon, key not in SOON_COURSES, nav_active == key) for key, label, blurb, icon in sub_cards)
                         + '</div>')
        items.append((f"nav-coding-{slug(heading)}", heading, any(nav_active == key for key, _, _, _ in cards), body))
    return (f'<div class="nav-group nav-group--wide">'
            f'<button class="nav-chip nav-group-btn{current}" type="button" aria-expanded="false" '
            f'aria-controls="nav-group-python"><span>Coding Courses</span>{CHEVRON}</button>'
            + split_panel("nav-group-python", "nav-group-panel--tools nav-group-panel--split", items, list_class="nav-split-list--tools",
                          grouped=tuple(item[0] for item in items))
            + '</div>')


def python_drawer_group(root, nav_active):
    """The Coding Courses entry in the phone menu: a list that opens for each kind of course."""
    return drawer_main("coding", "Coding Courses", "".join(
        drawer_sublist(heading, "".join(drawer_course(root, key, label, key not in SOON_COURSES, nav_active == key) for key, label, _, _ in items))
        for heading, items in course_groups(True)))


# The Computer Skills entry in the header (Excel Basic, 20 Dec 2026): office courses, one heading per program. A course with
# content is a link; a course not built yet is shown as "Coming soon" (not a link), so visitors can see what is planned.
SKILLS_CARDS = {
    "excel-course": ("Excel Basic", "Spreadsheets for beginners",
                     "M4 4h16v16H4zM4 9h16M4 14h16M10 4v16"),
    "excel-igcse": ("Excel Intermediate (for IGCSE ICT)", "Exam-style spreadsheets (Unit 20)",
                    "M4 4h16v16H4zM4 9h16M4 14h16M10 4v16M14 11.5l2 2 3.5-4"),
    "excel-advanced": ("Excel Advanced (for A-Level IT)", "Bigger workbooks, analysis and models",
                       "M4 4h16v16H4zM4 9h16M10 4v16M13 17l2.5-3 2 1.5 2-3"),
    "excel-expert": ("Excel Expert (for Professionals)", "Tables, automation and expert tools",
                     "M4 4h16v16H4zM4 9h16M10 4v16M15 11.5l1 2 2.2.3-1.6 1.5.4 2.2-2-1-2 1 .4-2.2-1.6-1.5 2.2-.3z"),
    "word-course": ("Word Basic", "Word processing for beginners",
                    "M6 3h9l4 4v14H6zM15 3v4h4M9 11h7M9 14.5h7M9 18h4"),
    "word-igcse": ("Word Intermediate (for IGCSE ICT)", "Exam-style documents (Unit 17)",
                   "M6 3h9l4 4v14H6zM15 3v4h4M9 10h3M9 13h3M9 16h3M13.5 14.5l1.5 1.5 2.5-3"),
    "word-advanced": ("Word Advanced (for A-Level IT)", "Mail merge and long documents",
                      "M6 3h9l4 4v14H6zM15 3v4h4M9 11h7v5H9zM9 11l3.5 3 3.5-3"),
    "word-expert": ("Word Expert (for Professionals)", "Styles, themes, indexes and macros",
                    "M6 3h9l4 4v14H6zM15 3v4h4M12.5 10l1.1 2.3 2.5.3-1.8 1.7.5 2.5-2.3-1.2-2.3 1.2.5-2.5-1.8-1.7 2.5-.3z"),
    "powerpoint-course": ("PowerPoint Basic", "Presentations for beginners",
                          "M3 4h18v12H3zM12 16v4M8 20h8M7 8h6M7 11.5h9"),
    "powerpoint-igcse": ("PowerPoint Intermediate (for IGCSE ICT)", "Exam-style presentations (Unit 19)",
                         "M3 4h18v12H3zM12 16v4M8 20h8M7 8h5M7 11.5h3M13.5 10.5l2 2 3.5-4"),
    "powerpoint-advanced": ("PowerPoint Advanced (Level 3)", "Design, data and interactive shows",
                            "M3 4h18v12H3zM12 16v4M8 20h8M6.5 13V9.5M10 13V7M13.5 13v-2.5M15.5 8.5l1.5-1.5 1.5 1.5"),
    "powerpoint-expert": ("PowerPoint Expert (for Professionals)", "Brand, data stories, triggers and VBA",
                          "M3 4h18v12H3zM12 16v4M8 20h8M12 6.5l1.1 2.3 2.5.3-1.8 1.7.5 2.5-2.3-1.2-2.3 1.2.5-2.5L8.4 9.1l2.5-.3z"),
    "access-course": ("Access Basic", "Databases for beginners",
                      "M12 3c4 0 7 1.1 7 2.6S16 8.2 12 8.2 5 7.1 5 5.6 8 3 12 3zM5 5.6v12.8C5 19.9 8 21 12 21s7-1.1 7-2.6V5.6M5 12c0 1.5 3 2.6 7 2.6s7-1.1 7-2.6"),
    "access-igcse": ("Access Intermediate (for IGCSE ICT)", "Exam-style databases (Unit 18)",
                     "M12 3c4 0 7 1.1 7 2.6S16 8.2 12 8.2 5 7.1 5 5.6 8 3 12 3zM5 5.6v12.8C5 19.9 8 21 12 21M19 5.6V11M13.5 16.5l2.5 2.5 4.5-5"),
    "access-advanced": ("Access Advanced (for A-Level IT)", "Design, query and build (9626)",
                     "M12 3c4 0 7 1.1 7 2.6S16 8.2 12 8.2 5 7.1 5 5.6 8 3 12 3zM5 5.6v12.8C5 19.9 8 21 12 21M19 5.6V11M13.5 16.5l2.5 2.5 4.5-5"),
    "access-expert": ("Access Expert (for Professionals)", "Build, share and protect (MO-500)",
                      "M12 3c4 0 7 1.1 7 2.6S16 8.2 12 8.2 5 7.1 5 5.6 8 3 12 3zM5 5.6v12.8C5 19.9 8 21 12 21M19 5.6V10M16.5 12.5l1.2 2.5 2.8.3-2 1.9.5 2.8-2.5-1.4-2.5 1.4.5-2.8-2-1.9 2.8-.3z"),
    "cad-course": ("3D Design Basic", "Design objects and 3D print them",
                   "M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9"),
    "cad-course-2": ("3D Design Intermediate", "Make parts that fit together",
                     "M4 11h16v9H4zM3 6h18v4H3zM12 13v4"),
    "cad-course-3": ("3D Design Advanced", "Design parts that move",
                     "M12 8.5a3.5 3.5 0 1 0 0 7a3.5 3.5 0 1 0 0-7M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.2 2.2M16.2 16.2l2.2 2.2M5.6 18.4l2.2-2.2M16.2 7.8l2.2-2.2"),
    "electronics-course": ("Electronics Basic", "Build and test real circuits",
                           "M2 12h7M9 5v14M14 8.5v7M14 12h8"),
    "data-course": ("Data Analysis Basic", "Find answers with Excel",
                    "M4 20h16M6 20v-6M10 20V9M14 20v-4M18 20V5M5 9l4-4 4 4 5-5"),
    "data-course-2": ("Data Analysis Intermediate", "SQL and statistics",
                      "M4 20h16M6 20v-5M10 20v-9M14 20v-5M18 20v-8M9 3c3 0 5 .8 5 1.8S12 6.6 9 6.6 4 5.8 4 4.8 6 3 9 3zM4 4.8v3.4C4 9.2 6 10 9 10s5-.8 5-1.8V4.8"),
    "data-course-3": ("Data Analysis Advanced", "Python and pandas",
                      "M4 20h16M6 20v-5M10 20v-9M14 20v-5M18 20v-8M9 3c3 0 5 .8 5 1.8S12 6.6 9 6.6 4 5.8 4 4.8 6 3 9 3zM4 4.8v3.4C4 9.2 6 10 9 10s5-.8 5-1.8V4.8"),
    "cmd-course": ("Command Prompt Basic", "Take control of your PC",
                   "M3 4h18v16H3zM7 9l3 3-3 3M12.5 15H17"),
    "cmd-course-2": ("Command Prompt Intermediate", "Find and fix", "M3 4h18v16H3zM7 9l3 3-3 3M12.5 15H17"),
    "cmd-course-3": ("Command Prompt Advanced", "Write batch files", "M3 4h18v16H3zM7 9l3 3-3 3M12.5 15H17"),
    "linux-course": ("Linux Basic", "Your first commands", "M3 4h18v16H3zM6 8l3 3-3 3M11 14h3M17 8v8"),
    "linux-course-2": ("Linux Intermediate", "Search, connect and protect", "M3 4h18v16H3zM6 8l3 3-3 3M11 14h3M17 8v8"),
    "linux-course-3": ("Linux Advanced", "Run it, script it, automate it", "M3 4h18v16H3zM6 8l3 3-3 3M11 14h3M17 8v8"),
    "windows-course": ("Windows 11", "Know your PC",
                       "M3 4h18v12H3zM12 16v4M8 20h8M7 7h8v6H7zM7 9h8"),
    "computer-course": ("Computer Essentials Basic", "Start from zero", "M3 4h18v12H3zM8 20h8M12 16v4M9 10l2 2 4-4"),
    "computer-course-2": ("Computer Essentials Intermediate", "Look after your PC", "M3 4h18v12H3zM8 20h8M12 16v4M9 10l2 2 4-4"),
    "computer-course-3": ("Computer Essentials Advanced", "Become a power user", "M3 4h18v12H3zM8 20h8M12 16v4M9 10l2 2 4-4"),
    "ai-course": ("AI Basics", "Think, prompt, check",
                  "M4 4h16v12H10l-5 4v-4H4zM9 8.5v3M15 8.5v3"),
}
SKILLS_GROUPS = [
    ("Computer Essentials", ("computer-course", "computer-course-2", "computer-course-3"), "Computer Essentials"),
    ("Spreadsheets", ("excel-course", "excel-igcse", "excel-advanced", "excel-expert"), "Excel"),
    ("Word Processing", ("word-course", "word-igcse", "word-advanced", "word-expert"), "Word"),
    ("Presentations", ("powerpoint-course", "powerpoint-igcse", "powerpoint-advanced", "powerpoint-expert"), "PowerPoint"),
    ("Databases", ("access-course", "access-igcse", "access-advanced", "access-expert"), "Access"),
    ("Data Analysis", ("data-course", "data-course-2", "data-course-3"), "Data Analysis"),
    ("3D Design", ("cad-course", "cad-course-2", "cad-course-3"), "CAD"),
    ("Electronics", ("electronics-course",), "Electronics"),
    ("Windows", ("windows-course",), "Windows"),
    ("Command Prompt", ("cmd-course", "cmd-course-2", "cmd-course-3"), "Command Prompt"),
    ("Linux", ("linux-course", "linux-course-2", "linux-course-3"), "Linux"),
    ("Artificial Intelligence", ("ai-course",), "AI"),
]
SOON_ICON = "M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18zM12 7v5l3 2"


def skills_groups():
    """[(heading, program, [(key, label, blurb, icon, built), ...]), ...]: a heading with no built course gets one "Coming soon" card."""
    built = {"excel-course": EXCELCOURSE, "excel-igcse": EXCELCOURSE2, "excel-advanced": EXCELCOURSE3, "excel-expert": EXCELCOURSE4, "word-course": WORDCOURSE, "word-igcse": WORDCOURSE2, "word-advanced": WORDCOURSE3, "word-expert": WORDCOURSE4, "powerpoint-course": PPTCOURSE, "powerpoint-igcse": PPTCOURSE2, "powerpoint-advanced": PPTCOURSE3, "powerpoint-expert": PPTCOURSE4, "access-course": ACCESSCOURSE, "access-igcse": ACCESSCOURSE2, "access-advanced": ACCESSCOURSE3, "access-expert": ACCESSCOURSE4, "cad-course": CADCOURSE, "cad-course-2": CADCOURSE2, "cad-course-3": CADCOURSE3, "electronics-course": ELECCOURSE, "data-course": DATACOURSE, "data-course-2": DATACOURSE2, "data-course-3": DATACOURSE3, "cmd-course": CMDCOURSE, "cmd-course-2": CMDCOURSE2, "cmd-course-3": CMDCOURSE3, "linux-course": LINUXCOURSE, "linux-course-2": LINUXCOURSE2, "linux-course-3": LINUXCOURSE3, "windows-course": WINCOURSE, "computer-course": PCBCOURSE, "computer-course-2": PCBCOURSE2, "computer-course-3": PCBCOURSE3, "ai-course": AICOURSE}
    out = []
    for heading, keys, program in SKILLS_GROUPS:
        cards = [(key,) + SKILLS_CARDS[key] + (bool(built.get(key)) and key not in HIDDEN_COURSES,) for key in keys]
        out.append((heading, program, cards or [("", f"{program} Basic", "Coming soon", SOON_ICON, False)]))
    return out


def skills_nav_group(root, nav_active):
    """The Computer Skills entry in the tablet and larger header, in the same split style as the Coding Courses panel."""
    current = " is-current" if nav_active in SKILLS_CARDS else ""
    items = []
    for heading, program, cards in skills_groups():
        body = f'<div class="nav-tool-group"><p class="nav-tool-heading">{esc(heading) + ("" if program == heading else f" ({esc(program)})")}</p>'
        body += "".join(menu_card(root, key, label, blurb, icon, live, nav_active == key) for key, label, blurb, icon, live in cards)
        items.append((f"nav-skills-{slug(heading)}", heading, any(nav_active == c[0] for c in cards), body + '</div>'))
    return (f'<div class="nav-group nav-group--wide">'
            f'<button class="nav-chip nav-group-btn{current}" type="button" aria-expanded="false" '
            f'aria-controls="nav-group-skills"><span>Computer Skills</span>{CHEVRON}</button>'
            + split_panel("nav-group-skills", "nav-group-panel--tools nav-group-panel--split", items, list_class="nav-split-list--tools nav-split-list--stack")
            + '</div>')


def skills_drawer_group(root, nav_active):
    """The Computer Skills entry in the phone menu: a list that opens for each program, with its courses (or "coming soon")."""
    return drawer_main("skills", "Computer Skills", "".join(
        drawer_sublist(heading if program == heading else f"{heading} ({program})",
                       "".join(drawer_course(root, key, label, live, nav_active == key) for key, label, _, _, live in cards))
        for heading, program, cards in skills_groups()))


def drawer_group(root, key, nav_active):
    """One course in the phone menu, nested inside the School Lessons group. Each section is a list that opens inside it."""
    name = CATEGORIES[key][0]
    inner = [drawer_link(f"{root}{key}/index.html", f"All {name}", nav_active == key, " drawer-sub")]
    for heading, topics in MENU.get(key, []):
        links = "".join(drawer_link(desktop_topic_url(root, key, topic), topic, False, " drawer-sub")
                        for topic in topics)
        inner.append(drawer_sublist(heading, links))
    if any(p["course_key"] == key for p in PAPERS):
        inner.append(drawer_link(f"{root}{key}/{PAPER_OVERVIEW}", PAPER_CARD, False, " drawer-sub drawer-exam"))
    if theory_list(key):
        inner.append(drawer_link(f"{root}{key}/{THEORY_PAGE}", THEORY_CARD, False, " drawer-sub drawer-exam"))
    if mind_maps(key):
        inner.append(drawer_link(f"{root}{key}/{MIND_PAGE}", MIND_CARD, False, " drawer-sub drawer-exam"))
    return drawer_sublist(name, "".join(inner))


def courses_drawer_group(root, nav_active):
    """The School Lessons entry in the phone menu: one group holding KS3, IGCSE ICT and IGCSE Computer Science, as the header does on tablets."""
    return drawer_main("courses", "School Lessons", "".join(drawer_group(root, key, nav_active) for key in SHOWN_COURSES))


# The CSS and JavaScript links in the layout get "?v=<fingerprint>" added. The fingerprint changes
# whenever a file in css/ or js/ (or guides.csv, which makes the search index) changes, so browsers
# fetch the new file instead of reusing an old cached copy (a stale theme.js or styles.css was
# showing the old header on some phones).
ASSET_LINK = re.compile(r'((?:href|src)="\{\{root\}\}(?:css|js)/[A-Za-z0-9_.-]+\.(?:css|js))"')
# Scripts and stylesheets a page adds in its own <head> (quiz, calculator, bit tables, PDF tools): they get the same "?v=" fingerprint, so a
# visitor's browser fetches the new file after a change instead of running a cached old copy.
PAGE_SCRIPT = re.compile(r'((?:src|href)="(?:\.\./)*(?:js|css)/[A-Za-z0-9_./-]+\.(?:js|css))"')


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


@lru_cache(maxsize=None)
def search_version():
    """Fingerprint for js/search-index.js: changes when any content file, guides.csv or the CSS/JS changes, so
    browsers and Cloudflare fetch the new search data instead of an old cached copy (js/search.js adds it as ?v=)."""
    digest = hashlib.md5(asset_version().encode("ascii"))
    for file in sorted((ROOT / "content").rglob("*")):
        if file.is_file():
            digest.update(str(file.relative_to(ROOT)).encode("utf-8"))
            digest.update(file.read_bytes())
    return digest.hexdigest()[:8]


# ---------- Search-engine helpers (descriptions, structured data, image size and alt text) ----------

def meta_description(text, limit=160):
    """A meta description of at most `limit` characters, which search results show in full.

    Keeps whole sentences while they fit. If the first sentence alone is too long, cuts at a word and adds "..."."""
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    out = ""
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        candidate = f"{out} {sentence}".strip()
        if len(candidate) > limit:
            break
        out = candidate
    if len(out) >= 90:
        return out
    return text[: limit - 3].rsplit(" ", 1)[0].rstrip(" ,;:-") + "..."


def breadcrumb_json_ld(content, path):
    """schema.org BreadcrumbList built from the page's own breadcrumb (the first <p class="breadcrumb">), or ""."""
    m = re.search(r'<p class="breadcrumb[^"]*">(.*?)</p>', content, re.S)
    if not m:
        return ""
    page_url = f"{SITE_URL}/{path}"
    items = []
    for part in m.group(1).split(" / "):
        full = re.search(r'<span class="crumb-full">(.*?)</span>', part, re.S)
        name = html.unescape(re.sub(r"<[^>]+>", "", full.group(1) if full else part)).strip()
        link = re.search(r'href="([^"]*)"', part)
        url = page_url
        if link:
            url = urljoin(page_url, link.group(1)).split("#")[0]
            url = re.sub(r"index\.html$", "", url)
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": name, "item": url})
    if len(items) < 2:
        return ""
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n  '


def lesson_json_ld(lesson, description):
    """schema.org LearningResource markup for a lesson."""
    data = {
        "@context": "https://schema.org",
        "@type": "LearningResource",
        "name": lesson["title"],
        "description": description,
        "url": f"{SITE_URL}/lessons/{lesson['id']}.html",
        "inLanguage": "en",
        "learningResourceType": "Summary" if lesson.get("is_summary") else "Lesson",
        "educationalLevel": "IGCSE",
        "isPartOf": {"@type": "Course", "name": lesson["course"]},
        "publisher": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/"},
    }
    if lesson_updated(lesson):
        data["dateModified"] = lesson_updated(lesson)
    if lesson.get("keywords"):
        data["keywords"] = lesson["keywords"]
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n  '


def site_json_ld():
    """schema.org WebSite and Organization markup for the home page, as one @graph. The @ids let other markup point at them."""
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebSite", "@id": f"{SITE_URL}/#website", "name": "Compute Lounge", "alternateName": "ComputeLounge", "url": f"{SITE_URL}/", "inLanguage": "en",
             "publisher": {"@id": f"{SITE_URL}/#organization"}},
            {"@type": "Organization", "@id": f"{SITE_URL}/#organization", "name": "Compute Lounge", "alternateName": "ComputeLounge", "url": f"{SITE_URL}/",
             "logo": f"{SITE_URL}/images/brand/computelounge-logo-light.svg"},
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n  '


SVG_SIZE = re.compile(r'viewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"')
_size_cache = {}


def image_size(file):
    """(width, height) in pixels of a built image file, or None if it cannot be read."""
    if file in _size_cache:
        return _size_cache[file]
    size = None
    try:
        if file.suffix.lower() == ".svg":
            m = SVG_SIZE.search(file.read_text(encoding="utf-8", errors="ignore")[:2000])
            if m:
                size = (round(float(m.group(1))), round(float(m.group(2))))
        else:
            from PIL import Image
            with Image.open(file) as im:
                size = im.size
    except Exception:
        size = None
    _size_cache[file] = size
    return size


IMG_TAG = re.compile(r"<img\b[^>]*>")
FIGURE = re.compile(r"<figure\b[^>]*>.*?</figure>", re.S)
HEADING = re.compile(r"<h[23]\b[^>]*>(.*?)</h[23]>", re.S)


# The diagrams of these courses were redrawn with the same file names (26 Dec 2026). "?v=" changes with the picture, so a browser that kept the old one gets the new one.
REDRAWN = re.compile(r'(src|href)="((?:\.\./)*images/(?:logic|flowchart)-course(?:-2)?/[a-z0-9-]+\.svg)"')


@lru_cache(maxsize=None)
def picture_version(file):
    return hashlib.md5(file.read_bytes()).hexdigest()[:8] if file.is_file() else ""


def plain_text(markup):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", markup))).strip()


def finish_page_images(page_file):
    """After the build: add width and height to every <img> (stops the page jumping while pictures load) and
    replace the generic alt text "Lesson picture" with the picture's caption, or else its section heading."""
    text = page_file.read_text(encoding="utf-8")

    def sized(match):
        tag = match.group(0)
        if "width=" in tag and "height=" in tag:
            return tag
        src = re.search(r'src="([^"?#]+)', tag)
        if not src or src.group(1).startswith(("http:", "https:", "data:")):
            return tag
        size = image_size((page_file.parent / src.group(1)).resolve())
        if not size:
            return tag
        return tag[:-1].rstrip("/").rstrip() + f' width="{size[0]}" height="{size[1]}">'

    def described(figure):
        block = figure.group(0)
        if 'alt="Lesson picture"' not in block:
            return block
        caption = re.search(r"<figcaption>(.*?)</figcaption>", block, re.S)
        alt = plain_text(caption.group(1)) if caption else ""
        if not alt:
            headings = HEADING.findall(text[: figure.start()])
            title = re.search(r"<h1\b[^>]*>(.*?)</h1>", text, re.S)
            title = plain_text(title.group(1)) if title else ""
            if headings:
                heading = plain_text(headings[-1]).rstrip(".:")
                alt = heading if heading == title or not title else f"{title}: {heading}"
        return block.replace('alt="Lesson picture"', f'alt="{esc(alt)}"') if alt else block

    text = FIGURE.sub(described, text)
    text = IMG_TAG.sub(sized, text)
    text = REDRAWN.sub(lambda m: f'{m[1]}="{m[2]}?v={picture_version((page_file.parent / m[2]).resolve())}"', text)
    page_file.write_text(text, encoding="utf-8")


# ---------- Share buttons ----------
# Simple line icons for the share menu. They are decorative: the link text names each option.
SHARE_ICONS = {
    "copy": '<path d="M10 13a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1M14 11a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>',
    "email": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "whatsapp": '<path d="M4 20l1.3-3.9A8 8 0 1 1 8.1 18.7z"/>',
    "facebook": '<path d="M14 8h2V5h-2a3 3 0 0 0-3 3v2H9v3h2v6h3v-6h2l.5-3H14V8z"/>',
    "x": '<path d="M4 4l16 16M20 4L4 20"/>',
    "telegram": '<path d="M21 4L3 11l6 2 2 6 3-4 5 4z"/>',
}


def share_icon(name):
    return (f'<svg class="share-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{SHARE_ICONS[name]}</svg>')


def share_bar(root, path, title):
    """The Share button and its menu, beside the page title in the same style as the colour converter's button.
    On a phone the button opens the browser's own share sheet (js/share.js). Elsewhere it opens a menu: Copy link,
    Email, WhatsApp, Facebook, X and Telegram. Each service option is a plain link to that service."""
    from urllib.parse import quote
    url = f"{SITE_URL}/{path}"
    qu = quote(url, safe="")
    qt = quote(title, safe="")
    slug = re.sub(r"[^a-z0-9]+", "-", path.lower()).strip("-")
    links = [
        ("email", "Email", f"mailto:?subject={qt}&body={qu}", False),
        ("whatsapp", "WhatsApp", f"https://wa.me/?text={quote(title + ' ' + url, safe='')}", True),
        ("facebook", "Facebook", f"https://www.facebook.com/sharer/sharer.php?u={qu}", True),
        ("x", "X", f"https://x.com/intent/post?url={qu}&text={qt}", True),
        ("telegram", "Telegram", f"https://t.me/share/url?url={qu}&text={qt}", True),
    ]
    items = [f'<li><button type="button" class="share-item" data-share-copy>{share_icon("copy")}<span>Copy link</span></button></li>']
    new_tab_attrs = ' target="_blank" rel="noopener"'
    for key, label, href, new_tab in links:
        attrs = new_tab_attrs if new_tab else ""
        items.append(f'<li><a class="share-item" href="{esc(href)}"{attrs}>{share_icon(key)}<span>{label}</span></a></li>')
    return (
        f'<div class="tool-share share" data-share-widget data-share-url="{esc(url)}" data-share-title="{esc(title)}">'
        f'<button type="button" class="cc-share-btn" data-share-open aria-label="Share this page" aria-expanded="false" aria-controls="share-{slug}">'
        f'{SHARE_ICON}<span>Share</span></button>'
        f'<ul class="share-menu" id="share-{slug}" hidden data-share-menu>{"".join(items)}</ul>'
        f'<script src="{root}js/share.js?v={asset_version()}" defer></script>'
        '</div>'
    )


NAV_TITLE_MAX = 24   # fits one line of a Previous / Next button on desktop, two on a phone
NAV_TITLE = re.compile(r'<span class="guide-nav-title">(.*?)</span>', re.S)


def nav_title(match):
    """Shortens a long title on a Previous / Next button. The full title stays as a tooltip."""
    full = html.unescape(match.group(1))
    # A top 10 article is named by its console only, whatever follows "Games" ("in the USA", "(US Sales)").
    short = re.sub(r"^The (?:10 )?(?:Best-Selling|Biggest) (?:10 )?(.+?) Games\b.*$", r"\1", full)
    if len(short) > NAV_TITLE_MAX:
        short = re.sub(r"\s*\([^)]*\)", "", short)
    test = " test" if short.endswith(": test") else ""
    if len(short) > NAV_TITLE_MAX:
        short = short.removesuffix(": test")
        head = short.split(":")[0]
        short = head if ":" in short and len(head) >= 4 else short
        room = NAV_TITLE_MAX - len(test)
        if len(short) > room:
            words = short[:room].split(" ")[:-1]   # whole words only, leaving room for the dots
            while words and words[-1].strip(",:;").lower() in {"a", "an", "and", "as", "at", "for", "from", "in", "of", "on", "or", "the", "to", "with", "&", "-"}:
                words.pop()
            short = (" ".join(words).rstrip(",:;") or short[:room - 1]) + "\u2026"
        short += test
    if short == full:
        return match.group(0)
    return f'<span class="guide-nav-title" title="{esc(full)}">{esc(short)}</span>'


def course_name(slug_name):
    """The name of an online course ("SQL Basic") from its folder ("sql-course"), or "" for any other page."""
    return next((c["crumb"] for c in PYCOURSES if c and c["slug"] == slug_name), "")


def share_picture(path, nav_active):
    """URL of a page's own link-preview picture, or "" if it has none. A school lesson or unit has one of its own
    (images/share/lessons/<id>.jpg, images/share/units/<course>-<unit>.jpg); a lesson in an online course uses its course's
    picture (images/share/courses/<course>.jpg). They are made by scripts/make_lesson_share_images.py."""
    names = []
    match = re.fullmatch(r"([a-z0-9-]+)/([a-z0-9-]+)\.html", path or "")
    if match:
        names.append(f"lessons/{match.group(2)}" if match.group(1) == "lessons" else f"units/{match.group(1)}-{match.group(2)}")
    names.append(f"courses/{nav_active}")
    return next((f"{SITE_URL}/images/share/{n}.jpg" for n in names if (ROOT / "images" / "share" / f"{n}.jpg").exists()), "")


def webp_pictures(content):
    """Lesson photos: use the smaller WebP copy (same name, made by scripts/make_lesson_webp.py) when there is one."""
    return re.sub(r'(images/lessons/)([^"\'\s?]+)\.jpe?g(?=["\'\s?])',
                  lambda m: f"{m.group(1)}{m.group(2)}.webp" if (LESSON_DIR / "images" / f"{m.group(2)}.webp").exists() else m.group(0), content)


def exam_title(title, course_key, kind):
    """A page title that names the exam: "Hardware and Software: IGCSE ICT 0417 Notes". Titles that already have a colon or
    a question mark take a bar instead of a second colon. Other courses keep the plain title."""
    exam = {"igcse-ict": "IGCSE ICT 0417", "igcse-cs": "IGCSE Computer Science 0478"}.get(course_key)
    title = title.replace(" (continued)", " Part 2").removesuffix(TITLE_SUFFIX)
    if not exam:
        return title
    return f"{title}{' | ' if ':' in title or '?' in title else ': '}{exam} {kind}"


def unit_number(key, topic):
    """The syllabus unit number of a topic: its place in the course menu (theory 1 to 10, then practical from 11)."""
    return [t for _, topics in MENU.get(key, []) for t in topics].index(topic) + 1


def render_page(template, *, root, title, description, nav_active, content, path=None, extra_head="",
                image="", og_type="website", image_size=("1200", "630"), share=False):
    """Fill the layout template. root is "" on the home page and "../" elsewhere.

    path is the page's address relative to SITE_URL, used for the canonical link.
    extra_head is any additional markup for the <head>, such as structured data."""
    description = meta_description(description)
    if len(description) < 70:   # a very short summary gets a second sentence that names the course section, so no two courses share it
        section = re.search(r": ([^:|]+? Section \d+)(?: \| Compute Lounge)?$", title)
        course = section.group(1) if section else course_name(nav_active)
        description += f" A free {course} lesson with practice on the page." if course else " A free, step-by-step lesson on Compute Lounge."
    content = webp_pictures(content)
    image = image or share_picture(path, nav_active) or share_image()
    head = extra_head
    if nav_active in HIDDEN_COURSES:
        head = '<meta name="robots" content="noindex">\n  ' + head
    if path is not None:
        head = f'<link rel="canonical" href="{SITE_URL}/{path}">\n  ' + breadcrumb_json_ld(content, path) + head
        # Link-preview tags (Open Graph and Twitter), so shared links show a title and picture.
        social = [
            ("og:type", og_type), ("og:site_name", "Compute Lounge"), ("og:title", title),
            ("og:description", description), ("og:url", f"{SITE_URL}/{path}"),
        ]
        if image:
            social += [("og:image", image), ("og:image:width", image_size[0]),
                       ("og:image:height", image_size[1]), ("og:image:alt", title)]
        head += "\n  ".join(f'<meta property="{k}" content="{esc(v)}">' for k, v in social)
        head += f'\n  <meta name="twitter:card" content="{"summary_large_image" if image else "summary"}">'
        if image:
            head += f'\n  <meta name="twitter:image" content="{esc(image)}">'
        head += "\n  "
    # No Home chip in the desktop and tablet bar: the logo links to the home page. The phone menu (drawer) keeps Home.
    nav = [courses_nav_group(root, nav_active)]
    nav += [python_nav_group(root, nav_active)] if PYCOURSE else []
    nav += [skills_nav_group(root, nav_active)] if (EXCELCOURSE or EXCELCOURSE2 or EXCELCOURSE3 or EXCELCOURSE4 or WORDCOURSE or PPTCOURSE or ACCESSCOURSE) else []
    nav += [news_nav_group(root, nav_active)] if LIVE_SECTIONS else []
    nav += [blog_nav_group(root, nav_active)] if BLOG["posts"] else []
    nav += [tools_nav_group(root, nav_active)] if TOOLS else []
    nav += [games_nav_group(root, nav_active)] if GAMES else []
    nav += [guides_nav_group(root, nav_active)]
    drawer = [drawer_link(f"{root}index.html", "Home", nav_active == "home", " drawer-home").replace(">Home<", f">{drawer_icon('home')}<span>Home</span><")]
    drawer += [courses_drawer_group(root, nav_active)]
    drawer += [python_drawer_group(root, nav_active)] if PYCOURSE else []
    drawer += [skills_drawer_group(root, nav_active)] if (EXCELCOURSE or EXCELCOURSE2 or EXCELCOURSE3 or EXCELCOURSE4 or WORDCOURSE or PPTCOURSE or ACCESSCOURSE) else []
    drawer += [news_drawer_group(root, nav_active)] if LIVE_SECTIONS else []
    drawer += [blog_drawer_group(root, nav_active)] if BLOG["posts"] else []
    drawer += [tools_drawer_group(root, nav_active)] if TOOLS else []
    drawer += [games_drawer_group(root, nav_active)] if GAMES else []
    drawer += [guides_drawer_group(root, nav_active)]
    head = PAGE_SCRIPT.sub(lambda m: f'{m.group(1)}?v={asset_version()}"', head)
    if share and path is not None:
        # The Share button sits beside the page's first heading (the page title), in the same row.
        share_html = share_bar(root, path, title.split(" | ")[0])
        content = re.sub(r"<h1[^>]*>.*?</h1>", lambda m: ('<div class="tool-head-row">' + m.group(0) + share_html + '</div>\n'
                   '<p class="cc-share-msg" data-share-status role="status" aria-live="polite"></p>'),
                         content, count=1, flags=re.S)
    content = NAV_TITLE.sub(nav_title, content)
    replacements = {
        "{{root}}": root,
        "{{search_v}}": search_version(),
        "{{drawer_nav}}": "\n      ".join(drawer),
        "{{title}}": esc(search_title(title)),
        "{{description}}": esc(description),
        "{{head_extra}}": head,
        "{{nav}}": header_tips("\n      ".join(nav)),
        "{{year}}": str(date.today().year),
        "{{content}}": content,  # last, so nothing inside the content gets replaced
    }
    if 'class="lx' in content:   # the home page and the landing pages have their own stylesheet and heading font
        template = template.replace('<link rel="stylesheet" href="{{root}}css/styles.css">',
                                    '<link rel="preload" href="{{root}}css/fonts/lounge-display.woff2" as="font" type="font/woff2" crossorigin>\n'
                                    '  <link rel="stylesheet" href="{{root}}css/styles.css">\n  <link rel="stylesheet" href="{{root}}css/landing.css">')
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

# Line arrows for the Previous and Next buttons. The head and the stem are separate, so the stem can stretch on hover
# (css/styles.css, "Previous and Next buttons"). Decorative: the link text says the same thing.
ARROW_LEFT = ('<svg class="guide-nav-arrow" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false">'
              '<path class="arrow-stem" d="M20 12H5"/><path class="arrow-head" d="M11 5.5 4.5 12l6.5 6.5"/></svg>')
ARROW_RIGHT = ('<svg class="guide-nav-arrow" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false">'
               '<path class="arrow-stem" d="M4 12h15"/><path class="arrow-head" d="M13 5.5l6.5 6.5-6.5 6.5"/></svg>')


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
            f'alt="{esc(guide["photo_alt"])}" width="{width}" height="{height}" fetchpriority="high">' +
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
    if not LESSONS_FILE.exists():
        return []
    items = json.loads(LESSONS_FILE.read_text(encoding="utf-8"))
    # Menus list lessons in array order, so keep each unit's lessons in their "order" sequence.
    return sorted(items, key=lambda i: (i["course_key"], i["unit"], i["order"]))


# ---------- Unit tests (content/tests) ----------
# One file per unit, content/tests/<unit>.json, becomes a multiple choice test page (lessons/<unit>-test.html).
# The test is added to the unit's list of lessons as its last item, so the Previous / Next buttons, the
# "In this unit" box, the unit overview, the course page, the site map and search all list it after the last lesson.
# A question is either {"q", "correct", "wrong": [3 answers], "explain", "lesson"} (four options, shuffled at
# build time) or {"q", "tf": true/false, "explain", "lesson"} (True / False). "lesson" is the id of the lesson
# the answer comes from; the feedback links to it. js/quiz.js marks the test.
TEST_DIR = ROOT / "content" / "tests"
TEST_TITLE = "Multiple choice test"
TEST_MAX = 25


def load_tests(lessons):
    """Test pages as extra items for the lesson list (empty when content/tests is missing)."""
    tests = []
    if not TEST_DIR.exists():
        return tests
    for path in sorted(TEST_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        unit = data["unit"]
        unit_lessons = [i for i in lessons if i["unit"] == unit and not i.get("hidden")]
        if not unit_lessons:
            sys.exit(f"Build stopped. {path.name}: no lessons in unit {unit}")
        ids = {i["id"]: i for i in unit_lessons}
        sets = [data["questions"]] + ([data["questions_b"]] if data.get("questions_b") else [])
        questions = sets[0]
        problems = []
        seen = set()
        for set_no, qs in enumerate(sets):
            name = "" if len(sets) == 1 else f"set {'AB'[set_no]} "
            if not 1 <= len(qs) <= TEST_MAX:
                problems.append(f"{name}needs 1 to {TEST_MAX} questions, has {len(qs)}")
            for n, q in enumerate(qs, 1):
                where = f"{name}question {n}"
                if not q.get("q") or not q.get("explain"):
                    problems.append(f"{where}: needs q and explain")
                if q.get("q") in seen:
                    problems.append(f"{where}: the same question appears twice")
                seen.add(q.get("q"))
                if "tf" in q:
                    if not isinstance(q["tf"], bool):
                        problems.append(f"{where}: tf must be true or false")
                elif not q.get("correct") or len(q.get("wrong", [])) != 3:
                    problems.append(f"{where}: needs correct and three wrong answers (or tf)")
                elif q["correct"] in q["wrong"] or len(set(q["wrong"])) != 3:
                    problems.append(f"{where}: answers must all be different")
                if q.get("lesson") not in ids:
                    problems.append(f"{where}: lesson '{q.get('lesson')}' is not a lesson in {unit}")
        if problems:
            sys.exit(f"Build stopped. {path.name}: " + "; ".join(problems))
        first = unit_lessons[0]
        tests.append({
            "id": f"{unit}-test", "is_test": True, "unit": unit, "course_key": first["course_key"],
            "course": first["course"], "unit_title": first["unit_title"],
            "unit_short": first.get("unit_short", first["unit_title"]),
            "migrated": True, "status": "published", "order": max(i["order"] for i in unit_lessons) + 2,   # +1 is the unit summary
            "title": TEST_TITLE, "title_short": "Test", "keywords": "",
            "short": f"{len(questions)} questions on the lessons in this unit. Choose one answer for each, then press Submit to see your score.",
            "summary": (f"A {len(questions)}-question multiple choice test on {first['unit_title']} for {first['course']}, "
                        "with your score and feedback on every answer."),
            "questions": questions, "sets": sets, "lessons": ids, "intro": data.get("intro", ""),
        })
    return tests


# ---------- Unit summaries (content/summaries) ----------
# One file per unit, content/summaries/<unit>.json, becomes a one-page summary (lessons/<unit>-summary.html).
# It is listed after the unit's last lesson and just before the unit test, so every menu, the Previous / Next
# buttons, the unit overview, the course page, the site map and search pick it up like a lesson.
#   {"unit": "types-of-computers",
#    "sections": [{"heading": "Computer systems", "points": ["<strong>Lead</strong>: text", ...]}, ...],
#    "keywords": [["Key word", "Very short meaning."], ...]}
# "points" are HTML (so lead-ins can be bold). The key words table is sorted A to Z when the page is built.
SUMMARY_DIR = ROOT / "content" / "summaries"
SUMMARY_TITLE = "Unit summary"


def load_summaries(lessons):
    """Summary pages as extra items for the lesson list (empty when content/summaries is missing)."""
    summaries = []
    if not SUMMARY_DIR.exists():
        return summaries
    for path in sorted(SUMMARY_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        unit = data["unit"]
        unit_lessons = [i for i in lessons if i["unit"] == unit and not i.get("hidden")]
        if not unit_lessons:
            sys.exit(f"Build stopped. {path.name}: no lessons in unit {unit}")
        problems = []
        if not data.get("sections"):
            problems.append("needs at least one section")
        for n, sec in enumerate(data.get("sections", []), 1):
            if not sec.get("heading") or not sec.get("points"):
                problems.append(f"section {n} needs a heading and points")
        terms = [k[0].lower() for k in data.get("keywords", [])]
        if not terms:
            problems.append("needs a keywords table")
        if len(set(terms)) != len(terms):
            problems.append("a key word appears twice")
        if any(len(k) != 2 or not k[0].strip() or not k[1].strip() for k in data.get("keywords", [])):
            problems.append("every key word needs a term and a meaning")
        if problems:
            sys.exit(f"Build stopped. {path.name}: " + "; ".join(problems))
        first = unit_lessons[0]
        summaries.append({
            "id": f"{unit}-summary", "is_summary": True, "unit": unit, "course_key": first["course_key"],
            "course": first["course"], "unit_title": first["unit_title"],
            "unit_short": first.get("unit_short", first["unit_title"]),
            "migrated": True, "status": "published", "order": max(i["order"] for i in unit_lessons) + 1,
            "title": SUMMARY_TITLE, "title_short": "Summary", "keywords": "",
            "short": "The key points from every lesson in this unit on one page, with a table of key words and their meanings.",
            "summary": (f"A one-page summary of {first['unit_title']} for {first['course']}: the key points from every lesson "
                        f"and a table of {len(terms)} key words with short meanings, for quick revision."),
            "data": data,
        })
    return summaries


def summary_body(data):
    """Lesson-style body for a summary page: one h2 section per lesson topic, then the key words table.
    All the topic sections share one white card, split by the h2 dividing line (Mark, 19 Dec 2026): every topic heading
    after the first is marked summary-joined, so wrap_cards() does not start a new card there. Key words keep their own card."""
    parts = []
    for n, sec in enumerate(data["sections"]):
        items = "".join(f"<li>{p}</li>\n" for p in sec["points"])
        joined = ' class="summary-joined"' if n else ""
        parts.append(f'<h2{joined}>{esc(sec["heading"])}</h2>\n<ul>\n{items}</ul>\n')
    rows = "".join(f'<tr><td><strong>{esc(term)}</strong></td><td>{esc(meaning)}</td></tr>\n'
                   for term, meaning in sorted(data["keywords"], key=lambda k: k[0].lower()))
    parts.append('<h2>Key words</h2>\n<div class="table-wrap"><table class="lesson-table lesson-table--kw">\n'
                 '<thead><tr><th>Key word</th><th>Meaning</th></tr></thead>\n'
                 f'<tbody>\n{rows}</tbody>\n</table></div>\n')
    return "".join(parts)


def answer_slots(sizes, seed, fixed):
    """The position (0 = A) of the correct answer for each question in a set. Questions in `fixed` (True or
    False questions) always have their slot given there: True is A, False is B. The other positions are chosen so
    that each letter is used about equally often and no letter appears three times in a row. Same seed, same result."""
    rng = random.Random(seed)
    used = [0, 0, 0, 0]
    slots = []
    for size, fix in zip(sizes, fixed):
        if fix is not None:
            slots.append(fix)
            used[fix] += 1
            continue
        recent = slots[-2:]
        choices = [k for k in range(size) if not (len(recent) == 2 and recent == [k, k])]
        rng.shuffle(choices)
        pick = min(choices, key=lambda k: used[k])
        used[pick] += 1
        slots.append(pick)
    return slots


def test_options(q, slot):
    """The answers for one question in display order, with the correct one at position slot (see answer_slots).
    The wrong answers keep a fixed order, shuffled by the question text, so the order is the same on every build."""
    if "tf" in q:
        correct, wrong = ("True", ["False"]) if q["tf"] else ("False", ["True"])
    else:
        correct = q["correct"]
        wrong = list(q["wrong"])
        random.Random(hashlib.sha256(q["q"].encode("utf-8")).hexdigest()).shuffle(wrong)
    options = wrong[:]
    options.insert(slot, correct)
    return options, slot


def quiz_form(cards, keys, new_link="", attrs=""):
    """The form around the question cards, the Submit button, the (hidden until marked) results card and the answer key.
    Used by the unit tests and the past papers. attrs: extra attributes for the form, read by js/quiz.js."""
    data = base64.b64encode(json.dumps(keys, ensure_ascii=False).encode("utf-8")).decode("ascii")
    return (
        f'<form class="quiz" id="quiz" novalidate{attrs}>\n'
        '<div class="quiz-card">\n' + cards + '\n'
        '<div class="quiz-actions"><p class="quiz-status" role="status" aria-live="polite"></p>'
        '<button type="submit" class="quiz-button quiz-submit">Submit answers</button></div>\n'
        '</div>\n</form>\n'
        '<div class="quiz-result" id="quiz-result" hidden tabindex="-1" aria-live="polite">\n'
        '<h2>Your result</h2>\n<p class="quiz-score"></p>\n'
        '<div class="progress" role="progressbar" aria-label="Your score" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">'
        '<div class="progress-bar" style="width:0%">0%</div></div>\n'
        '<p class="quiz-message"></p>\n<p class="quiz-review"><a href="#quiz" class="quiz-review-link">Review</a> your first wrong answer, or scroll up to see the correct answer and the lesson to revise for each question.</p>\n'
        f'<div class="quiz-buttons"><button type="button" class="quiz-button quiz-retry">Try the test again</button>{new_link}</div>\n'
        '</div>\n'
        '</div>\n'
        f'<script type="application/json" id="quiz-key">"{data}"</script>'
    )


def test_body(test):
    """The question cards, the Submit button and the (hidden until marked) results card for a test page.
    A unit can have two sets of questions (questions and questions_b in its JSON file). Both are on the page;
    the second is hidden until the visitor presses "New questions" on the result card.
    The answer key and feedback sit in a base64 JSON block (one list per set) that js/quiz.js reads."""
    sets = test["sets"]
    keys = []
    groups = []
    for set_no, qs in enumerate(sets):
        prefix = "q" if set_no == 0 else "b"
        key = []
        cards = []
        total = len(qs)
        slots = answer_slots([2 if "tf" in q else 4 for q in qs],
                             hashlib.sha256((json.dumps(qs, sort_keys=True) + str(set_no)).encode("utf-8")).hexdigest(),
                             [(0 if q["tf"] else 1) if "tf" in q else None for q in qs])
        for n, q in enumerate(qs, 1):
            options, answer = test_options(q, slots[n - 1])
            lesson = test["lessons"][q["lesson"]]
            key.append({"a": answer, "text": options[answer], "explain": q["explain"],
                        "lesson": lesson["title"], "href": f'{lesson["id"]}.html'})
            kind = "True or false" if "tf" in q else "Choose one answer"
            opts = "".join(
                f'<li><label class="quiz-option"><input type="radio" name="{prefix}{n}" value="{k}">'
                f'<span class="quiz-letter" aria-hidden="true">{"AB"[k] if "tf" in q else "ABCD"[k]}</span>'
                f'<span class="quiz-text">{esc(text)}</span></label></li>'
                for k, text in enumerate(options))
            cards.append(
                f'<fieldset class="quiz-q" id="{prefix}{n}" data-q="{n - 1}">'
                f'<legend><span class="quiz-num">Question {n} of {total}</span>'
                f'<span class="quiz-ask">{esc(q["q"])}</span></legend>'
                f'<p class="quiz-kind">{kind}</p><ul class="quiz-options">{opts}</ul>'
                f'<div class="quiz-feedback" hidden></div></fieldset>')
        keys.append(key)
        label = (f'<p class="quiz-set-label">Question set {set_no + 1} of {len(sets)}</p>\n'
                 if len(sets) > 1 else "")
        hidden = " hidden" if set_no else ""
        groups.append(f'<div class="quiz-set" data-set="{set_no}"{hidden}>\n{label}' + "\n".join(cards) + '\n</div>')
    total = len(sets[0])
    # Link to the other question set, shown under the result. Its text is set by js/quiz.js after marking.
    # The other question set is a button beside "Try the test again". Hidden until the test is marked (js/quiz.js).
    new_link = ('<button type="button" class="quiz-button quiz-new" hidden>Try Question set 2</button>'
                if len(sets) > 1 else "")
    new_text = (' or switch between <strong>Question set 1</strong> and <strong>Question set 2</strong> above the questions'
                if len(sets) > 1 else "")
    picker = ('<div class="quiz-set-picker" role="group" aria-label="Choose a question set">'
              '<button type="button" class="quiz-button quiz-pick" data-set="0" aria-pressed="true">Question set 1</button>'
              '<button type="button" class="quiz-button quiz-pick" data-set="1" aria-pressed="false">Question set 2</button>'
              '</div>\n') if len(sets) > 1 else ""
    return (
        '<div class="quiz-page">\n'
        '<div class="quiz-intro">\n<h2>How the test works</h2>\n'
        + (f'<p>{esc(test["intro"])}</p>\n' if test.get("intro") else "") +
        f'<p>There are {total} questions, taken from the lessons in this unit. Most have four possible answers and '
        'some are True or False. Only one answer is correct for each question.</p>\n'
        '<p>Choose your answers, then press <strong>Submit answers</strong> at the bottom. You will see your score, '
        f'the correct answer for every question and the lesson to revise. You can then try the test again{new_text}.</p>\n'
        '<noscript><p class="quiz-noscript">The test needs JavaScript to mark your answers.</p></noscript>\n'
        '</div>\n' + quiz_form(picker + "\n".join(groups), keys, new_link)
    )


# ---------- Past paper practice (content/past-papers) ----------
# One file per paper, content/past-papers/<paper>.json, becomes lessons/<course>-<paper>-test.html and a link in the
# "Past Paper Practice" card on the course page. The drawings of a paper are HTML files in content/past-papers/<paper>/.
# See content/past-papers/README.md for the format. The page uses the unit test cards, js/quiz.js and the .quiz- styles.
PAPER_DIR = ROOT / "content" / "past-papers"
# Off since 29 Dec 2026 while the Cambridge copyright question is open: no paper pages, overview, card, menu links,
# search or sitemap entries. The files in content/past-papers stay. True puts them all back.
PAPERS_LIVE = False
PAPER_CARD = "Past Paper Practice"
PAPERS = []   # filled by main()
# Landing screen of the card: <course>/past-paper-practice.html, text in content/past-papers/overview.html.
PAPER_OVERVIEW = "past-paper-practice.html"
PAPER_OVERVIEW_TITLE = "Paper 1 (Theory) Past Paper Questions"
PAPER_SYLLABUS_NOTE = ("Some tests contain questions from older editions of the syllabus, so they may differ slightly from what the "
                       "current syllabus asks for. Most of the questions are still useful for practice.")


def revise_targets(lessons, key):
    """What a question can point to in its "lesson" field: ({lesson id: title}, {unit slug: title}) of one course."""
    ids = {i["id"]: i["title"] for i in lessons if i["course_key"] == key and lesson_link(i, False)}
    units = {slug(t): t for _, topics in MENU.get(key, []) for t in topics if unit_has_overview(slug(t))}
    return ids, units


def known_target(ref, ids, units):
    return (ref[5:] in units) if ref.startswith("unit:") else (ref in ids)


def question_problems(questions, scenes, draw_dir, ids, units):
    """What is wrong with multiple choice and tick table questions (past papers and theory questions), one line each."""
    problems = []
    for q in questions:
        where = f'{q.get("no", "?")} "{q.get("q", "")[:40]}"'
        if not (q.get("no") and q.get("q") and q.get("explain")):
            problems.append(f"{where}: needs no, q and explain")
        if "rows" in q:
            width = len(q.get("columns", []))
            if width not in (2, 3) or any(len(r) != 2 or r[1] not in range(width) for r in q["rows"]):
                problems.append(f"{where}: a tick table needs two or three columns, and rows of [text, column number from 0]")
            if q.get("marks", 2) not in (2, len(q["rows"])):
                problems.append(f"{where}: marks must be 2, or 1 for each row")
        elif "pick" in q:
            if not q["pick"] or not set(q["pick"]) < set(q.get("items", [])):
                problems.append(f"{where}: every text in pick must also be in items")
        elif "tf" not in q and (not q.get("correct") or len({q["correct"], *q.get("wrong", [])}) != 4 or len(q["wrong"]) != 3):
            problems.append(f"{where}: needs correct and three different wrong answers")
        if q.get("scene") and q["scene"] not in scenes:
            problems.append(f"{where}: no scene {q['scene']}")
        problems += [f"{where}: no file {draw_dir.name}/{name}.html" for name in q.get("show", [])
                     if not (draw_dir / f"{name}.html").exists()]
        ref = q.get("lesson", "")
        if not known_target(ref, ids, units):
            problems.append(f"{where}: '{ref}' is not a published lesson or a unit page")
    return problems


def load_papers(lessons):
    """The past papers, newest year first. The build stops if a question breaks the format."""
    papers = []
    for path in sorted(PAPER_DIR.glob("*.json")) if PAPER_DIR.exists() else []:
        data = json.loads(path.read_text(encoding="utf-8"))
        key = data["course_key"]
        ids, units = revise_targets(lessons, key)
        problems = question_problems(data["questions"], data.get("scenes", {}), PAPER_DIR / path.stem, ids, units)
        if problems:
            sys.exit(f"Build stopped. {path.name}: " + "; ".join(problems))
        papers.append({**data, "stem": path.stem, "url": f"lessons/{key}-{path.stem}-test.html", "lessons": ids, "units": units})
    for p in papers:
        p["solved_url"] = f'lessons/{p["course_key"]}-{p["stem"]}-solved.html'
    return sorted(papers, key=lambda p: (-p["year"], p["paper"], p["stem"]))


def paper_marks(paper):
    """Total marks for a paper (see question_marks)."""
    return sum(question_marks(q) for q in paper["questions"])


def question_marks(q):
    """2 for a tick table, unless "marks" says 1 for each row; 1 for each item to pick; 1 for any other question."""
    return q.get("marks", 2) if "rows" in q else len(q["pick"]) if "pick" in q else 1


def paper_marking(paper):
    """The sentence on the page that explains how the marks are given. It only mentions the kinds of table in this paper."""
    qs = paper["questions"]
    if all(question_marks(q) == 2 for q in qs if "rows" in q) and not any("pick" in q for q in qs):
        return ("Each question is worth 1 mark and each tick table is worth 2: four correct ticks earn 2 marks, and two or three earn 1 mark.")
    return ("Each multiple choice question is worth 1 mark. A tick table is worth 2 marks (four correct ticks earn 2 marks, and two or "
            "three earn 1 mark), unless it says 1 mark for each correct tick.")


def paper_summary(paper):
    """The meta description and search text of a past paper page."""
    return (f'Practise {CATEGORIES[paper["course_key"]][0]} {paper["paper"]} from {paper["year"]} online: every question as multiple choice '
            "or a tick table, with your score and feedback on each answer.")


def paper_solved_summary(paper):
    """The meta description and search text of a solved past paper page."""
    return (f'{CATEGORIES[paper["course_key"]][0]} {paper["paper"]} from {paper["year"]} solved: every question with the correct '
            "answer and a short explanation.")


def revise_link(ref, source):
    """(title, address from lessons/) of the lesson or unit page in a "lesson" field. source holds "lessons" and "units"."""
    if ref.startswith("unit:"):
        return source["units"][ref[5:]], f'../{source["course_key"]}/{ref[5:]}.html'
    return source["lessons"][ref], f"{ref}.html"


def paper_question(q, n, slot, part, first_scene, paper, solved=False):
    """One question card and its entry in the answer key. part: (place, number of questions with the same paper number).
    solved: the card shows the right answer and the explanation, and nothing can be changed."""
    title, href = revise_link(q["lesson"], paper)
    entry = {"explain": q["explain"], "lesson": title, "href": href}
    each = ". 1 mark for each correct tick"
    kind = "Tick one box in each row" + (each if q.get("marks", 2) != 2 else "") if "rows" in q else f'Tick {len(q["pick"])} boxes{each}' if "pick" in q else "True or false" if "tf" in q else "Choose one answer"
    if part[1] > 1:
        kind = f"Point {part[0]} of {part[1]}. {kind}"
    stem = ""
    if q.get("scene"):
        text = "".join(f"<p>{t}</p>" for t in paper["scenes"][q["scene"]])
        # The scenario is shown in full the first time, then folded away in the questions that share it.
        stem = (f'<div class="pp-scene">{text}</div>' if first_scene
                else f'<details class="pp-scene"><summary>Read the scenario again</summary>{text}</details>')
    draw_dir = paper.get("dir") or PAPER_DIR / paper["stem"]
    stem += "".join((draw_dir / f"{name}.html").read_text(encoding="utf-8") for name in q.get("show", []))
    if "rows" in q:
        entry["rows"] = [r[1] for r in q["rows"]]
        entry["m"] = question_marks(q)
        heads = "".join(f'<th scope="col">{esc(c)} <span aria-hidden="true">(&#10003;)</span></th>' for c in q["columns"])
        rows = "".join(
            f'<tr data-row="{r}"><th scope="row">{esc(text)}</th>' + "".join(
                f'<td><label class="pp-tick{" is-answer" if solved and c == right else ""}"><input type="radio" name="q{n}-{r}" value="{c}" '
                f'aria-label="{esc(text)} {esc(col)}"{(" checked" if c == right else "") + " disabled" if solved else ""}></label></td>'
                for c, col in enumerate(q["columns"])) + "</tr>"
            for r, (text, right) in enumerate(q["rows"]))
        wide = " pp-ticks--3" if len(q["columns"]) == 3 else ""
        answers = (f'<table class="lesson-table pp-ticks{wide}"><thead><tr><td></td>{heads}</tr></thead><tbody>{rows}</tbody></table>')
    elif "pick" in q:
        # One column of tick boxes. js/quiz.js stops the visitor ticking more than the number asked for (data-pick).
        entry["pick"] = [k for k, text in enumerate(q["items"]) if text in q["pick"]]
        rows = "".join(
            f'<tr data-row="{k}"><th scope="row">{esc(text)}</th><td><label class="pp-tick{" is-answer" if solved and k in entry["pick"] else ""}">'
            f'<input type="checkbox" name="q{n}" value="{k}" aria-label="{esc(text)}"{(" checked" if k in entry["pick"] else "") + " disabled" if solved else ""}></label></td></tr>'
            for k, text in enumerate(q["items"]))
        answers = (f'<table class="lesson-table pp-ticks" data-pick="{len(q["pick"])}"><thead><tr><td></td><th scope="col">Tick '
                   f'<span aria-hidden="true">(&#10003;)</span></th></tr></thead><tbody>{rows}</tbody></table>')
    else:
        options, answer = test_options(q, slot)
        entry.update({"a": answer, "text": options[answer]})
        answers = '<ul class="quiz-options">' + "".join(
            f'<li><label class="quiz-option{" is-answer" if solved and k == answer else ""}"><input type="radio" name="q{n}" value="{k}"'
            f'{(" checked" if k == answer else "") + " disabled" if solved else ""}>'
            f'<span class="quiz-letter" aria-hidden="true">{"ABCD"[k]}</span><span class="quiz-text">{esc(text)}</span></label></li>'
            for k, text in enumerate(options)) + "</ul>"
    feedback = (f'<div class="quiz-feedback"><p>{esc(q["explain"])}</p><p>Revise: <a href="{href}">{esc(title)}</a></p></div>'
                if solved else '<div class="quiz-feedback" hidden></div>')
    return (f'<fieldset class="quiz-q" id="q{n}" data-q="{n - 1}">'
            f'<legend><span class="quiz-num">Question {esc(q["no"])}</span>'
            f'<span class="quiz-ask" data-no="{esc(q["no"])}">{esc(q["q"])}</span></legend>'
            f'<p class="quiz-kind">{kind}</p>{stem}{answers}{feedback}</fieldset>'), entry


def paper_cards(paper, solved=False):
    """Every question card of a paper (or of a theory multiple choice test) and the answer key."""
    qs = paper["questions"]
    slots = answer_slots([4] * len(qs), hashlib.sha256(json.dumps(qs, sort_keys=True).encode("utf-8")).hexdigest(),
                         [0 if "rows" in q or "pick" in q else (0 if q["tf"] else 1) if "tf" in q else None for q in qs])
    counts = {no: sum(1 for q in qs if q["no"] == no) for no in {q["no"] for q in qs}}
    used, scenes, cards, answers = {}, set(), [], []
    for n, q in enumerate(qs, 1):
        used[q["no"]] = used.get(q["no"], 0) + 1
        card, entry = paper_question(q, n, slots[n - 1], (used[q["no"]], counts[q["no"]]), q.get("scene") not in scenes, paper, solved)
        scenes.add(q.get("scene"))
        cards.append(card)
        answers.append(entry)
    return cards, answers


def paper_content(paper, lessons, preview, solved=False):
    """A past paper page, laid out like a unit test page: one white card, then the course menu and the list of papers.
    solved: the same paper with every answer shown, for reading after the test."""
    key = paper["course_key"]
    course = CATEGORIES[key][0]
    cards, answers = paper_cards(paper, solved)
    crumb = (f'<a href="../index.html">Home</a> / <a href="../{key}/index.html"><span class="crumb-full">{esc(course)}</span>'
             f'<span class="crumb-short">{esc(course.replace("IGCSE ", ""))}</span></a> / <a href="../{key}/{PAPER_OVERVIEW}">'
             f'<span class="crumb-full">{PAPER_CARD}</span><span class="crumb-short">Past papers</span></a> / {esc(paper["title"])}{" Solved" if solved else ""}')
    name = paper["title"] + (" Solved" if solved else "")
    paper_id = esc(f'{key}-{paper["stem"]}')   # joins the test and its solved page: js/quiz.js saves the answer order under this name
    if solved:
        intro = ('<div class="quiz-intro">\n<p>Every question from the paper with the correct answer marked and a short explanation. '
                 f'<a href="../{paper["url"]}">Take the test</a> first if you have not tried it yet.</p>\n'
                 '<p class="pp-order-note" hidden>The answers have the same letters and order as the last time you opened the test in this browser.</p>\n</div>\n')
        main = intro + '<div class="quiz" data-paper="' + paper_id + '">\n<div class="quiz-card">\n' + "\n".join(cards) + '\n</div>\n</div>\n</div>\n'
        lead = "The solved paper: check your answers and see why each one is right."
    else:
        main = ('<div class="quiz-intro">\n<h2>How the test works</h2>\n'
                '<p>The questions are in the same order as the paper and keep its numbers. A question worth several marks is split into points, '
                'so you will see some numbers more than once. Only one answer is correct for each question.</p>\n'
                f'<p>The test is out of {paper_marks(paper)}. {paper_marking(paper)}</p>\n'
                '<p>Choose your answers, then press <strong>Submit answers</strong> at the bottom. You will see your score, the correct answer for '
                'every question and the lesson or unit to revise. You can then try the test again.</p>\n'
                '<noscript><p class="quiz-noscript">The test needs JavaScript to mark your answers.</p></noscript>\n</div>\n'
                + quiz_form("\n".join(cards), [answers], attrs=f' data-paper="{paper_id}"')
                + f'\n<p><a href="../{paper["solved_url"]}">See the solved paper with all the answers</a></p>\n')
        lead = "Every question from the paper, as multiple choice or a tick table. Answer them all, then press Submit to see your score."
    here = '<li class="is-test"><span class="unit-current" aria-current="page"><span class="unit-title">{}</span></span></li>'
    link = '<li class="is-test"><a href="../{}"><span class="unit-title">{}</span></a></li>'
    rows = "".join(here.format(esc(p["title"])) if p is paper else link.format(p["url"], esc(p["title"]))
                   for p in PAPERS if p["course_key"] == key) if not solved else "".join(
        link.format(p["url"], esc(p["title"])) for p in PAPERS if p["course_key"] == key)
    return (
        '<div class="lesson-layout">\n<article class="lesson">\n<section class="lesson-card lesson-head">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n<h1>{esc(course)} Past Paper Practice: {esc(name)}</h1>\n'
        f'<p class="lead">{lead}</p>\n'
        f'<p class="lesson-byline">{esc(paper["source"])}</p>\n<p class="view-count" data-view-count hidden></p>\n'
        '<div class="quiz-page">\n' + main +
        '</section>\n<section class="lesson-card lesson-foot">\n'
        f'<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n</section>\n</article>\n'
        '<aside class="lesson-side" aria-labelledby="unit-box-title">\n'
        f'{quick_links({"course_key": key, "unit": ""}, lessons, preview)}'
        f'<div class="unit-box">\n<h2 class="unit-box-title" id="unit-box-title">Past papers</h2>\n<ul class="unit-list">{rows}</ul>\n'
        f'<p class="unit-back unit-back--course"><a href="../{key}/index.html"><span class="unit-back-arrow" aria-hidden="true">&larr;</span> '
        f'{esc(course)} main page</a></p>\n{mind_back(key)}</div>\n</aside>\n</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>'
    )


def paper_years(papers):
    """The years of the papers for page text: "2016 to 2019", or one year on its own."""
    years = sorted({p["year"] for p in papers})
    return f"{years[0]} to {years[-1]}" if len(years) > 1 else str(years[0])


def paper_overview(key, lessons, preview):
    """The landing screen for the past paper tests, laid out like a unit overview page: title, picture and text,
    then one row for each test and solved paper, with the list of papers on the right.
    Returns (description, content, structured data for the <head>)."""
    papers = [p for p in PAPERS if p["course_key"] == key]
    course = CATEGORIES[key][0]
    crumb = (f'<a href="../index.html">Home</a> / <a href="index.html"><span class="crumb-full">{esc(course)}</span>'
             f'<span class="crumb-short">{esc(course.replace("IGCSE ", ""))}</span></a> / <span aria-current="page">'
             f'<span class="crumb-full">{PAPER_CARD}</span><span class="crumb-short">Past papers</span></span>')
    body = (PAPER_DIR / "overview.html").read_text(encoding="utf-8").replace("{{syllabus_note}}", PAPER_SYLLABUS_NOTE)
    hero = ('<div class="unit-hero"><img src="../images/units/past-paper-practice-overview.svg" alt="Illustration of an exam past '
            'paper with multiple choice answers A to D, tick boxes, a pencil and a green tick." width="480" height="360"></div>')
    rows = "".join(
        f'<li class="is-paper-test"><a href="../{p["url"]}">{esc(p["title"])} test ({paper_marks(p)} marks)</a></li>'
        f'<li class="is-test"><a href="../{p["solved_url"]}">{esc(p["title"])} solved answers</a></li>' for p in papers)
    side_rows = "".join(f'<li class="is-test"><a href="../{p["url"]}"><span class="unit-title">{esc(p["title"])}</span></a></li>'
                        for p in papers)
    content = (
        '<div class="lesson-layout">\n<article class="lesson">\n<section class="lesson-card lesson-head">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n<h1>{PAPER_OVERVIEW_TITLE}</h1>\n{hero}{body}</section>\n'
        f'<section class="lesson-card">\n<h2>Choose a paper</h2>\n<p>{esc(course)} Paper 1 (Theory) past papers from {paper_years(papers)}. '
        f'Revise first with the <a href="index.html">{esc(course)} lessons and unit tests</a>.</p>\n<ul class="unit-lessons">{rows}</ul>\n'
        f'<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n</section>\n</article>\n'
        '<aside class="lesson-side" aria-labelledby="unit-box-title">\n'
        f'{quick_links({"course_key": key, "unit": ""}, lessons, preview)}'
        f'<div class="unit-box">\n<h2 class="unit-box-title" id="unit-box-title">Past papers</h2>\n<ul class="unit-list">{side_rows}</ul>\n'
        f'<p class="unit-back unit-back--course"><a href="index.html"><span class="unit-back-arrow" aria-hidden="true">&larr;</span> '
        f'{esc(course)} main page</a></p>\n{mind_back(key)}</div>\n</aside>\n</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>'
    )
    description = (f"{course} Paper 1 (Theory) past papers {paper_years(papers)} as online multiple choice tests, "
                   "with your score, feedback and solved answers for each paper.")
    url = f"{SITE_URL}/{key}/{PAPER_OVERVIEW}"
    entries = [(f'{course} {p["title"]}{suffix}', p[field]) for p in papers
               for suffix, field in (("", "url"), (" solved", "solved_url"))]
    data = {"@context": "https://schema.org", "@type": "CollectionPage", "name": PAPER_OVERVIEW_TITLE, "url": url,
            "description": description, "inLanguage": "en-GB", "isAccessibleForFree": True, "educationalLevel": course,
            "publisher": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/"},
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": n, "name": name, "url": f"{SITE_URL}/{page}"}
                for n, (name, page) in enumerate(entries, 1)]}}
    head = f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'
    return description, content, head


def papers_section(key):
    """The "Past Paper Practice" card on a course page: the same open-and-close card as a unit, with one link for each paper."""
    papers = [p for p in PAPERS if p["course_key"] == key]
    if not papers:
        return ""
    unit = slug(PAPER_CARD)
    links = f'<li><a href="{PAPER_OVERVIEW}">Overview</a></li>' + "".join(f'<li class="is-paper-test"><a href="../{p["url"]}">{esc(p["title"])}</a></li>'
                    f'<li class="is-test"><a href="../{p["solved_url"]}">{esc(p["title"])} Solved</a></li>' for p in papers)
    return (f'<section class="course-section"><h2 class="section-title">Exam Practice</h2><p class="section-note">{PAPER_SYLLABUS_NOTE}</p><div class="grid"><div class="card card-unit" id="{unit}">'
            f'<h3 class="unit-heading"><button type="button" class="card-toggle" aria-expanded="false" aria-controls="{unit}-lessons">'
            f'<span class="unit-icon">{unit_icon(unit)}</span><span class="unit-text"><span class="card-title">{PAPER_CARD}</span>'
            f'<span class="card-label">{len(papers)} paper{"" if len(papers) == 1 else "s"}</span></span>'
            f'<span class="unit-toggle" aria-hidden="true"></span></button></h3>'
            f'<div class="unit-panel" id="{unit}-lessons"><ul class="unit-lessons">{links}</ul></div></div></div></section>')


# ---------- Theory questions (content/theory-questions) ----------
# One file per set, content/theory-questions/set-<n>.json, becomes four pages in lessons/: a multiple choice test and an
# exam style (written answer) test, each with a solved page. See content/theory-questions/README.md for the format.
THEORY_DIR = ROOT / "content" / "theory-questions"
THEORY_CARD = "Theory Questions"
THEORY_ID = "theory-questions"   # id of the card on the course page, so menu links can open it
THEORY_PAGE = "theory-questions.html"   # landing page with every set, in the course folder
THEORY_BYLINE = "Original questions written for Compute Lounge. Not made or endorsed by Cambridge."
THEORY_NOTE = "New questions written for Compute Lounge, as multiple choice and written answers, each with a solved page."
THEORY_MC_COUNT, THEORY_EXAM_MARKS = 40, 80
THEORY = []   # filled by main()
PART_FIELDS = ("word", "q", "marks", "points", "asks", "model", "why", "mistake", "lesson")


def key_word_match(word, text):
    """The first whole-word, any-case match of an exam key word in a question, or None."""
    return re.search(rf"(?<!\w){re.escape(word)}(?!\w)", text, re.I)


def exam_problems(data, draw_dir, ids, units):
    """What is wrong with the exam style questions of a set, one line each."""
    problems, texts, used, total = [], set(), set(), 0
    keywords = data["keywords"]
    for question in data["exam_style"]["questions"]:
        no = question.get("no", "")
        if not (isinstance(no, str) and no and question.get("parts")):
            problems.append(f"exam style question {no or '?'}: needs no (text) and parts")
            continue
        problems += [f"exam style question {no}: no file {draw_dir.name}/{name}.html" for name in question.get("show", [])
                     if not (draw_dir / f"{name}.html").exists()]
        for part in question["parts"]:
            where = f'exam style question {no}{part.get("no", "")} "{part.get("q", "")[:40]}"'
            missing = [f for f in PART_FIELDS if not part.get(f)]
            if missing:
                problems.append(f"{where}: needs {', '.join(missing)}")
                continue
            word, marks, model = part["word"], part["marks"], part["model"]
            used.add(word)
            if part["q"] in texts:
                problems.append(f"{where}: the same question text is used twice")
            texts.add(part["q"])
            if word not in keywords:
                problems.append(f"{where}: key word '{word}' is not in keywords")
            if not key_word_match(word, part["q"]):
                problems.append(f"{where}: key word '{word}' is not in the question")
            if not (isinstance(marks, int) and marks > 0):
                problems.append(f"{where}: marks must be a whole number above 0")
                continue
            total += marks
            if len(part["points"]) < marks or len(set(part["points"])) != len(part["points"]):
                problems.append(f"{where}: needs at least {marks} different marking points")
            if any(len(m) != 2 or not isinstance(m[1], int) or m[1] < 0 for m in model) or sum(m[1] for m in model) != marks:
                problems.append(f"{where}: model must be [sentence, marks] pairs that add up to {marks}")
            if not known_target(part["lesson"], ids, units):
                problems.append(f"{where}: '{part['lesson']}' is not a published lesson or a unit page")
    problems += [f"keyword '{word}' is not used by any exam style question" for word in keywords if word not in used]
    if total != THEORY_EXAM_MARKS:
        problems.append(f"exam style questions add up to {total} marks, not {THEORY_EXAM_MARKS}")
    return problems


def theory_pages(n, key):
    """The four pages of a set, in the order they are listed everywhere."""
    course = CATEGORIES[key][0]
    pages = []
    for style, label in (("multiple-choice", "Multiple Choice"), ("exam-style", "Exam Style")):
        for solved in (False, True):
            name = f"{THEORY_CARD} {n}: {label}" + (" Solved" if solved else "")
            if style == "multiple-choice":
                description = (f"Answers to {course} {THEORY_CARD} {n} multiple choice: every question with the correct answer "
                               "and a short explanation." if solved else
                               f"{course} {THEORY_CARD} {n}: {THEORY_MC_COUNT} original multiple choice questions to answer online, "
                               "with your score and feedback.")
                keywords = "multiple choice, exam practice" + (", solved, answers" if solved else "")
            else:
                description = (f"Model answers for {course} {THEORY_CARD} {n} exam style, with key words, marks explained and "
                               "common mistakes." if solved else
                               f"{course} {THEORY_CARD} {n} exam style: {THEORY_EXAM_MARKS} marks of original written questions "
                               "with marking points to check your answers.")
                keywords = "exam style, key words, exam practice" + (", solved, model answers" if solved else ", marking points")
            pages.append({"set": n, "course_key": key, "style": style, "solved": solved, "name": name,
                          "url": f'lessons/{key}-{THEORY_ID}-{n}-{style}{"-solved" if solved else ""}.html',
                          "description": description, "keywords": keywords})
    return pages


def load_theory(lessons):
    """The sets of theory questions, set 1 first. The build stops if a question breaks the format."""
    sets = []
    for path in sorted(THEORY_DIR.glob("set-*.json")) if THEORY_DIR.exists() else []:
        data = json.loads(path.read_text(encoding="utf-8"))
        problems = [f"missing {f}" for f in ("course_key", "set", "keywords", "multiple_choice", "exam_style") if f not in data]
        if not problems:
            key, n, mc = data["course_key"], data["set"], data["multiple_choice"]
            if path.name != f"set-{n}.json":
                problems.append(f'"set" is {n}, so the file must be set-{n}.json')
            ids, units = revise_targets(lessons, key)
            draw_dir = THEORY_DIR / path.stem
            questions = mc["questions"]
            problems += question_problems(questions, mc.get("scenes", {}), draw_dir, ids, units)
            if len(questions) != THEORY_MC_COUNT:
                problems.append(f"multiple choice has {len(questions)} questions, not {THEORY_MC_COUNT}")
            texts = [q.get("q") for q in questions]
            problems += [f'multiple choice: the same question is used twice: "{t[:40]}"' for t in set(texts) if t and texts.count(t) > 1]
            problems += exam_problems(data, draw_dir, ids, units)
        if problems:
            sys.exit(f"Build stopped. {path.name}: " + "; ".join(problems))
        pages = theory_pages(n, key)
        source = {"course_key": key, "lessons": ids, "units": units, "dir": draw_dir}
        # The multiple choice test uses the past paper question cards, so it takes the same fields as a paper.
        paper = {**source, "stem": f"{THEORY_ID}-{n}", "questions": questions, "scenes": mc.get("scenes", {}),
                 "url": pages[0]["url"], "solved_url": pages[1]["url"]}
        sets.append({**source, "set": n, "keywords": data["keywords"], "exam": data["exam_style"]["questions"],
                     "paper": paper, "pages": pages})
    return sorted(sets, key=lambda item: item["set"])


def theory_list(key=None):
    """Every theory questions page of one course (or of all courses), in menu order."""
    return [page for item in THEORY if key in (None, item["course_key"]) for page in item["pages"]]


def theory_label(page):
    """"Multiple Choice", "Multiple Choice Solved" and so on: the page name without "Theory Questions 3: "."""
    return page["name"].split(": ", 1)[1]


def theory_side_menu(page):
    """The box beside a test: the four pages of this set, then a numbered button for each set (it opens the same kind of page)."""
    pages = theory_list(page["course_key"])
    rows = "".join(
        f'<li><span class="unit-current" aria-current="page"><span class="unit-title">{theory_label(p)}</span></span></li>' if p["url"] == page["url"] else
        f'<li><a href="../{p["url"]}"><span class="unit-title">{theory_label(p)}</span></a></li>'
        for p in pages if p["set"] == page["set"])
    sets = "".join(
        f'<li><span class="tq-set" aria-current="true"><span class="visually-hidden">Set </span>{p["set"]}</span></li>' if p["set"] == page["set"] else
        f'<li><a class="tq-set" href="../{p["url"]}"><span class="visually-hidden">Set </span>{p["set"]}</a></li>'
        for p in pages if theory_label(p) == theory_label(page))
    return (f'<ul class="unit-list">{rows}</ul>\n<h3 class="tq-more">Choose a set</h3>\n<ul class="tq-sets">{sets}</ul>\n'
            f'<p class="tq-all"><a href="../{page["course_key"]}/{THEORY_PAGE}">See all the sets</a></p>\n')


def theory_table(key, extra=""):
    """Every set in one table: a row for each set, with the test and its solved page under Multiple choice and Exam style.
    Used on the landing page and, smaller (extra=" tq-table--card"), in the card on the course page."""
    def cell(test, solved):
        return (f'<td><span class="tq-links"><a class="tq-test" href="../{test["url"]}">Test<span class="visually-hidden">: {esc(test["name"])}</span></a>'
                f'<a class="tq-solved" href="../{solved["url"]}">Solved<span class="visually-hidden">: {esc(test["name"])}</span></a></span></td>')
    rows = "".join(f'<tr><th scope="row"><span class="tq-word">Set </span>{i["set"]}</th>{cell(*i["pages"][:2])}{cell(*i["pages"][2:])}</tr>' for i in THEORY if i["course_key"] == key)
    return (f'<table class="tq-table{extra}"><thead><tr><th scope="col">Set</th><th scope="col">Multiple choice</th>'
            f'<th scope="col">Exam style</th></tr></thead><tbody>{rows}</tbody></table>')


def theory_page(key, lessons, preview):
    """The Theory Questions landing page, in the style of the mind maps page. Returns (description, content, structured data)."""
    course, sets = CATEGORIES[key][0], [i for i in THEORY if i["course_key"] == key]
    crumb = f'<a href="../index.html">Home</a> / <a href="index.html">{esc(course)}</a> / <span aria-current="page">{THEORY_CARD}</span>'
    content = (
        '<div class="lesson-layout course-layout">\n<article class="lesson">\n<div class="course-card course-card--tiles">'
        f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
        f'<section class="intro"><h1>{esc(course)} {THEORY_CARD}</h1>'
        f'<p class="lead no-clamp">Practise the theory units with {len(sets)} sets of original questions. Each set has a multiple choice test and an '
        'exam style test on the same skills. Take a test first, then open its solved page to check your answers.</p>'
        f'<p class="lesson-byline">{THEORY_BYLINE}</p></section>'
        f'<section class="course-section"><h2 class="section-title">Choose a set</h2>{theory_table(key)}</section>'
        '<section class="course-section"><h2 class="section-title">Which test should I take?</h2><ul>'
        f'<li><strong>Multiple choice:</strong> {THEORY_MC_COUNT} questions, marked for you, with your score and the lesson to revise.</li>'
        f'<li><strong>Exam style:</strong> {THEORY_EXAM_MARKS} marks of written answers. You type your answers and tick the marking points you made.</li>'
        '<li><strong>Solved:</strong> every answer explained. The exam style pages also show model answers and common mistakes.</li></ul>'
        f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p></section></div>\n</article>\n'
        '<aside class="lesson-side page-side" aria-label="Course and site links">\n'
        f'{quick_links({"course_key": key, "unit": ""}, lessons, preview)}{explore_card(inside=f"{key}/index.html")}</aside>\n</div>\n')
    description = (f"Free {course} 0417 theory practice: {len(sets)} sets of original questions, each with a multiple choice test, "
                   "an exam style test and solved answers.")
    data = {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{course} {THEORY_CARD}", "url": f"{SITE_URL}/{key}/{THEORY_PAGE}",
            "description": description, "inLanguage": "en-GB", "isAccessibleForFree": True, "educationalLevel": course,
            "publisher": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/"},
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": n, "name": p["name"], "url": f"{SITE_URL}/{p['url']}"}
                for n, p in enumerate((p for p in theory_list(key) if not p["solved"]), 1)]}}
    return description, content, f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def theory_layout(page, lead, main, lessons, preview, extra=""):
    """A theory questions page, laid out like a past paper page: one white card, then the course menu and the list of tests."""
    key = page["course_key"]
    course = CATEGORIES[key][0]
    crumb = (f'<a href="../index.html">Home</a> / <a href="../{key}/index.html"><span class="crumb-full">{esc(course)}</span>'
             f'<span class="crumb-short">{esc(course.replace("IGCSE ", ""))}</span></a> / <a href="../{key}/{THEORY_PAGE}"><span class="crumb-full">{THEORY_CARD}</span>'
             f'<span class="crumb-short">Theory</span></a> / <span aria-current="page"><span class="crumb-full">Set {page["set"]}: {theory_label(page)}</span>'
             f'<span class="crumb-short">Set {page["set"]}</span></span>')
    return (
        f'<div class="lesson-layout">\n<article class="lesson{extra}">\n<section class="lesson-card lesson-head">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n<h1>{esc(course)} {esc(page["name"])}</h1>\n'
        f'<p class="lead">{lead}</p>\n'
        f'<p class="lesson-byline">{THEORY_BYLINE}</p>\n'
        '<div class="quiz-page">\n' + main +
        '</section>\n<section class="lesson-card lesson-foot">\n'
        f'<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n</section>\n</article>\n'
        '<aside class="lesson-side" aria-labelledby="unit-box-title">\n'
        f'{quick_links({"course_key": key, "unit": ""}, lessons, preview)}'
        f'<div class="unit-box">\n<h2 class="unit-box-title" id="unit-box-title">Theory Questions {page["set"]}</h2>\n'
        f'{theory_side_menu(page)}'
        f'<p class="unit-back unit-back--course"><a href="../{key}/index.html"><span class="unit-back-arrow" aria-hidden="true">&larr;</span> '
        f'{esc(course)} main page</a></p>\n{mind_back(key)}</div>\n</aside>\n</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>'
    )


def theory_choice_content(item, page, lessons, preview):
    """The multiple choice test of a set, or its solved page. The same cards and scripts as a past paper."""
    paper = item["paper"]
    cards, answers = paper_cards(paper, page["solved"])
    paper_id = esc(f'{item["course_key"]}-{paper["stem"]}')   # joins the test and its solved page (saved answer order)
    if page["solved"]:
        main = ('<div class="quiz-intro">\n<p>Every question with the correct answer marked and a short explanation. '
                f'<a href="../{paper["url"]}">Take the test</a> first if you have not tried it yet.</p>\n'
                '<p class="pp-order-note" hidden>The answers have the same letters and order as the last time you opened the test in this browser.</p>\n</div>\n'
                f'<div class="quiz" data-paper="{paper_id}">\n<div class="quiz-card">\n' + "\n".join(cards) + '\n</div>\n</div>\n</div>\n')
        lead = "The solved test: check your answers and see why each one is right."
    else:
        tables = any("rows" in q or "pick" in q for q in paper["questions"])
        only = "Only one answer is correct for each question, unless it asks you to tick boxes." if tables else "Only one answer is correct for each question."
        marking = paper_marking(paper) if tables else "Each question is worth 1 mark."
        main = ('<div class="quiz-intro">\n<h2>How the test works</h2>\n'
                f'<p>There are {len(cards)} questions. {only}</p>\n'
                f'<p>The test is out of {paper_marks(paper)}. {marking}</p>\n'
                '<p>Choose your answers, then press <strong>Submit answers</strong> at the bottom. You will see your score, the correct answer for '
                'every question and the lesson or unit to revise. You can then try the test again.</p>\n'
                '<noscript><p class="quiz-noscript">The test needs JavaScript to mark your answers.</p></noscript>\n</div>\n'
                + quiz_form("\n".join(cards), [answers], attrs=f' data-paper="{paper_id}"')
                + f'\n<p><a href="../{paper["solved_url"]}">See the solved test with all the answers</a></p>\n')
        lead = f"{len(cards)} multiple choice questions. Answer them all, then press Submit to see your score."
    return theory_layout(page, lead, main, lessons, preview)


def key_words_box(item):
    rows = "".join(f'<div><dt>{esc(word)}</dt><dd>{esc(meaning)}</dd></div>' for word, meaning in item["keywords"].items())
    return f'<section class="ex-words">\n<h2>Exam key words</h2>\n<dl>{rows}</dl>\n</section>\n'


def exam_question_line(part):
    """The question of a part with its key word marked, and the marks on the right in square brackets."""
    text, found = part["q"], key_word_match(part["word"], part["q"])
    body = (esc(text[:found.start()]) + f'<strong class="ex-word">{esc(found.group())}</strong>' + esc(text[found.end():]))
    number = f'<span class="ex-partno">{esc(part["no"])}</span> ' if part.get("no") else ""
    marks = part["marks"]
    return (f'<div class="ex-ask"><p>{number}{body}</p><p class="ex-marks"><span aria-hidden="true">[{marks}]</span>'
            f'<span class="visually-hidden">{marks} mark{"" if marks == 1 else "s"}</span></p></div>')


def exam_part(item, question, part, pid, solved):
    """One part of an exam style question: the answer box and marking points, or (solved) the worked answer."""
    name = esc(f'{question["no"]}{part.get("no", "")}')
    marks = part["marks"]
    if solved:
        title, href = revise_link(part["lesson"], item)
        lines = "".join(
            f'<li class="{"is-mark" if got else "is-link"}">{esc(text)}'
            + (f' <span class="ex-badge">{got} mark{"" if got == 1 else "s"}</span>' if got else "") + '</li>'
            for text, got in part["model"])
        return (f'<div class="ex-part">{exam_question_line(part)}'
                f'<div class="ex-block"><h3>Key word: {esc(part["word"])}</h3><p>{esc(part["asks"])}</p></div>'
                f'<div class="ex-block ex-model"><h3>Model answer</h3><ul>{lines}</ul></div>'
                f'<div class="ex-block"><h3>Why it earns the marks</h3><p>{esc(part["why"])}</p></div>'
                f'<div class="ex-block ex-mistake"><h3>Common mistake</h3><p>{esc(part["mistake"])}</p></div>'
                f'<p class="ex-revise">Revise: <a href="{href}">{esc(title)}</a></p></div>')
    # A tick is saved under a fingerprint of its point, so it stays on the right point if the list is edited.
    points = "".join(
        f'<li><label><input type="checkbox" value="{hashlib.sha256(text.encode("utf-8")).hexdigest()[:8]}"><span>{esc(text)}</span></label></li>'
        for text in part["points"])
    cap = f'<p class="ex-cap">Up to {marks} mark{"" if marks == 1 else "s"}</p>' if len(part["points"]) > marks else ""
    ruled = "<span></span>" * max(2, marks * 2)
    return (f'<div class="ex-part" data-part="{pid}" data-marks="{marks}">{exam_question_line(part)}'
            f'<label class="ex-label" for="{pid}-answer">Your answer to question {name}</label>'
            f'<textarea class="ex-answer" id="{pid}-answer" rows="{marks + 1}"></textarea>'
            f'<div class="ex-lines" aria-hidden="true">{ruled}</div>'
            f'<p class="ex-tools"><button type="button" class="quiz-button pdf-secondary ex-show" aria-expanded="false" aria-controls="{pid}-points" hidden>'
            f'<span class="ex-show-text">Show marking points</span><span class="visually-hidden"> for question {name}</span></button></p>'
            f'<div class="ex-points" id="{pid}-points" hidden><fieldset><legend>Tick each point you made</legend><ul>{points}</ul></fieldset>'
            f'{cap}<p class="ex-score" role="status" aria-live="polite">0 of {marks} mark{"" if marks == 1 else "s"}</p></div></div>')


def theory_exam_content(item, page, lessons, preview):
    """The exam style test of a set, or its solved page."""
    solved = page["solved"]
    test_url, solved_url = item["pages"][2]["url"], item["pages"][3]["url"]
    cards = []
    for question in item["exam"]:
        drawings = "".join((item["dir"] / f"{name}.html").read_text(encoding="utf-8") for name in question.get("show", []))
        parts = "".join(
            exam_part(item, question, part, "p" + hashlib.sha256(part["q"].encode("utf-8")).hexdigest()[:8], solved)
            for part in question["parts"])
        cards.append(f'<section class="ex-card"><h2>Question {esc(question["no"])}</h2>'
                     f'<div class="ex-context">{question.get("context", "")}{drawings}</div>{parts}</section>')
    body = key_words_box(item) + '<div class="ex-list">\n' + "\n".join(cards) + '\n</div>\n'
    if solved:
        main = ('<div class="quiz-intro">\n<p>Every question with a model answer, the marks it earns and a common mistake to avoid. '
                f'<a href="../{test_url}">Try the questions</a> first if you have not done them yet.</p>\n</div>\n'
                + body + '</div>\n')
        lead = "Model answers: see what each key word asks for and where the marks come from."
    else:
        main = ('<div class="quiz-intro ex-intro">\n<h2>How it works</h2>\n'
                f'<p>The questions are worth {THEORY_EXAM_MARKS} marks. In the exam you would have 1 hour 30 minutes. The number in square '
                'brackets shows the marks for each part.</p>\n'
                '<p>Type your answer, press <strong>Show marking points</strong> and tick each point you made. Your total is at the bottom.</p>\n'
                '<p>Your answers and ticks are saved in this browser only.</p>\n'
                f'<noscript><p class="quiz-noscript">Marking your answers needs JavaScript. You can still read the questions, then check the '
                f'<a href="../{solved_url}">solved page</a>.</p></noscript>\n</div>\n'
                + body +
                '<section class="ex-total" data-exam="' + esc(f'{item["course_key"]}-{THEORY_ID}-{item["set"]}') + '" hidden>\n'
                '<h2>Your total</h2>\n'
                f'<p class="quiz-score"><strong>You gave yourself 0 of {THEORY_EXAM_MARKS} marks</strong></p>\n'
                '<div class="progress" role="progressbar" aria-label="Your marks" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">'
                '<div class="progress-bar" style="width:0%">0%</div></div>\n'
                '<p class="ex-unchecked"></p>\n'
                '<div class="quiz-buttons"><button type="button" class="quiz-button pdf-secondary ex-clear">Clear all answers</button>'
                '<button type="button" class="quiz-button ex-print">Print the questions</button></div>\n'
                '</section>\n'
                f'<p><a href="../{solved_url}">See the solved page with model answers</a></p>\n</div>\n')
        lead = "Written answer questions. Answer each part, then mark yourself."
    return theory_layout(page, lead, main, lessons, preview, " ex-page")


def theory_section(key):
    """The "Theory Questions" card on a course page: the same open-and-close card as a unit."""
    pages = theory_list(key)
    if not pages:
        return ""
    count = len({p["set"] for p in pages})
    return (f'<section class="course-section"><h2 class="section-title">Exam Practice</h2><p class="section-note">{THEORY_NOTE}</p>'
            f'<div class="grid"><div class="card card-unit" id="{THEORY_ID}">'
            f'<h3 class="unit-heading"><button type="button" class="card-toggle" aria-expanded="false" aria-controls="{THEORY_ID}-lessons">'
            f'<span class="unit-icon">{unit_icon("past-paper-practice")}</span><span class="unit-text"><span class="card-title">{THEORY_CARD}</span>'
            f'<span class="card-label">{count} set{"" if count == 1 else "s"}</span></span>'
            f'<span class="unit-toggle" aria-hidden="true"></span></button></h3>'
            f'<div class="unit-panel" id="{THEORY_ID}-lessons"><div class="tq-panel">{theory_table(key, " tq-table--card")}'
            f'<p class="tq-all"><a href="{THEORY_PAGE}">About these tests</a></p></div></div></div></div></section>')


# ---------- Mind maps (files/mind-maps and images/mind-maps, made by scripts/make_mind_maps.py) ----------
# IGCSE ICT only. A unit gets its links when both its PDF and its thumbnail exist, so a missing map never leaves a broken link.
# The landing page is igcse-ict/mind-maps.html. The PDFs open in a new tab, in the browser's own viewer.
MIND_COURSE = "igcse-ict"
MIND_PAGE = "mind-maps.html"
MIND_CARD = "Mind Maps"
MIND_ALL = "files/mind-maps/all-units-mind-maps.pdf"
MIND_NOTE = "One mind map for each theory unit, to view on screen or print for revision."
NEW_TAB = 'target="_blank" rel="noopener"'


def mind_map(key, unit):
    """The mind map of a unit (id such as "types-of-computers"): {"number", "pdf", "thumb"}, or None when it has none."""
    topics = [slug(t) for _, names in MENU.get(key, []) for t in names]
    if key != MIND_COURSE or unit not in topics:
        return None
    n = topics.index(unit) + 1
    pdf, thumb = f"files/mind-maps/unit-{n}-mind-map.pdf", f"images/mind-maps/unit-{n}-mind-map.webp"
    return {"number": n, "pdf": pdf, "thumb": thumb} if (ROOT / pdf).exists() and (ROOT / thumb).exists() else None


def mind_maps(key):
    """Every mind map of a course, in unit order (empty for a course without any)."""
    maps = [mind_map(key, slug(t)) for _, names in MENU.get(key, []) for t in names]
    return [m for m in maps if m]


def mind_section(key):
    """The "Mind Maps" card on the course page: the same card as Theory Questions, but a plain link to the landing page."""
    maps = mind_maps(key)
    if not maps:
        return ""
    return (f'<section class="course-section"><h2 class="section-title">Revision</h2><p class="section-note">{MIND_NOTE}</p>'
            f'<div class="grid"><a class="card card-link" id="mind-maps" href="{MIND_PAGE}"><div class="card-head">'
            f'<span class="unit-icon">{unit_icon("mind-maps")}</span><div><h3 class="card-title">{MIND_CARD}</h3>'
            f'<p class="card-label">{len(maps)} unit{"" if len(maps) == 1 else "s"}</p></div></div></a></div></section>')


def mind_back(key):
    """"Mind Maps" button under the "main page" link of the right column box (phones and tablets; hidden on desktop)."""
    if not mind_maps(key):
        return ""
    return f'<p class="unit-back unit-back--course"><a href="../{key}/{MIND_PAGE}">{MIND_CARD}</a></p>\n'


# ---------- Unit summary videos (files/videos and images/videos; titles and descriptions in content/units/videos.json) ----------
# IGCSE ICT only. A video gets its player and links when its file, its poster picture and its entry in videos.json all exist.
# Keep each video under 25 MB (Cloudflare's limit for one file) and give a changed video a new file name ("file" in videos.json).
# A unit with a long video has a list of entries in videos.json, each with its "part" number.
# "hidden": true keeps an entry off the pages (no player, links or search markup); the file can still be opened by its address.
UNIT_VIDEOS = json.loads((ROOT / "content" / "units" / "videos.json").read_text(encoding="utf-8"))


def unit_videos(key, unit):
    """The summary videos of a unit, in part order: each videos.json entry plus {"number", "file", "poster", "label",
    "anchor"}. [] when it has none."""
    topics = [slug(t) for _, names in MENU.get(key, []) for t in names]
    if key != MIND_COURSE or unit not in topics or unit not in UNIT_VIDEOS:
        return []
    n = topics.index(unit) + 1
    entries = UNIT_VIDEOS[unit] if isinstance(UNIT_VIDEOS[unit], list) else [UNIT_VIDEOS[unit]]
    videos = []
    for entry in entries:
        part = entry.get("part")
        stem = f"unit-{n}-summary-video" + (f"-part-{part}" if part else "")
        found = {**entry, "number": n, "file": "files/videos/" + entry.get("file", f"{stem}.mp4"),
                 "poster": f"images/videos/{stem}.webp", "label": f" Part {part}" if part else "",
                 "anchor": "summary-video" + (f"-part-{part}" if part and part > 1 else "")}
        if not entry.get("hidden") and (ROOT / found["file"]).exists() and (ROOT / found["poster"]).exists():
            videos.append(found)
    return videos


def unit_video_player(video):
    """The video under its own heading in the "Study for this unit" card. Nothing but the poster loads until Play is pressed."""
    return (f'<h3 id="{video["anchor"]}">Unit {video["number"]} Summary Video{video["label"]}</h3>\n'
            f'<video class="unit-video" controls playsinline preload="none" width="1920" height="1080" poster="../{video["poster"]}" '
            f'aria-label="{esc(video["name"])}">\n<source src="../{video["file"]}" type="video/mp4">\n'
            f'<a href="../{video["file"]}">Watch the video</a>\n</video>\n')


def unit_video_json_ld(video):
    """schema.org VideoObject markup, so Google can show the video in its results."""
    data = {"@context": "https://schema.org", "@type": "VideoObject", "name": video["name"], "description": video["description"],
            "thumbnailUrl": [f'{SITE_URL}/{video["poster"]}'], "uploadDate": video["uploaded"], "duration": video["duration"],
            "contentUrl": f'{SITE_URL}/{video["file"]}', "inLanguage": "en", "isFamilyFriendly": True,
            "publisher": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/"}}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n  '


def unit_revision_links(key, unit, built):
    """The unit's revision links for the "Study for this unit" card: (Summary Notes and Mind Map, Summary Test), as two
    strings so the quiz sits between them. A part the unit does not have is "". IGCSE ICT only."""
    summary = next((i for i in built if i.get("is_summary")), None)
    test = next((i for i in built if i.get("is_test")), None)
    found = mind_map(key, unit)
    links, after = [], ""
    if key != MIND_COURSE:
        return "", ""
    if summary:
        links.append(f'<a class="quiz-button pdf-secondary" href="../lessons/{esc(summary["id"])}.html">Summary Notes</a>')
    if found:
        links.append(f'<a class="quiz-button pdf-secondary" href="../{found["pdf"]}" {NEW_TAB}>Mind Map</a>')
    for video in unit_videos(key, unit):
        links.append(f'<a class="quiz-button pdf-secondary" href="../{video["file"]}" {NEW_TAB}>Summary Video{video["label"]}</a>')
    if test:
        after = f'<a class="quiz-button pdf-secondary" href="../lessons/{esc(test["id"])}.html">Summary Test</a>'
    return "".join(links), after


def mind_terms():
    """Terms of use shown under the mind maps; in line with the site's Terms of use and Licence pages."""
    return (
        '<section class="course-section"><h2 class="section-title">Terms of use for the mind maps</h2>'
        '<p>These mind maps are free for everyone who wants to learn. They belong to Compute Lounge. By opening, '
        'downloading or printing them, you agree to these terms.</p>'
        '<h3>You may</h3><ul><li>view, download and print them for your own study</li>'
        '<li>use them when you teach in a school or college</li>'
        '<li>give printed or digital copies to your own students, free of charge</li>'
        '<li>link to this page.</li></ul>'
        '<h3>You may not, unless we have agreed first</h3><ul><li>sell them or charge people to see them</li>'
        '<li>upload them to other websites or publish them again</li>'
        '<li>change them and share the changed copy</li>'
        '<li>remove, cover or crop the Compute Lounge logo</li>'
        '<li>present them as your own work.</li></ul>'
        '<p>The mind maps are a revision aid. We check them carefully, but cannot promise they are complete or up to '
        'date, so always check the current Cambridge syllabus. Compute Lounge is not part of or endorsed by Cambridge.</p>'
        '<p>See also our <a href="../terms.html">Terms of use</a> and <a href="../licence.html">Licence</a>. '
        'To ask for permission, email <a href="mailto:info@computelounge.com">info@computelounge.com</a>.</p></section>')


def mind_page(key, lessons, preview):
    """The mind maps landing page, in the style of the course page. Returns (description, content, structured data)."""
    course, maps = CATEGORIES[key][0], mind_maps(key)
    crumb = (f'<a href="../index.html">Home</a> / <a href="index.html">{esc(course)}</a> / <span aria-current="page">{MIND_CARD}</span>')
    tiles = "".join(
        f'<li><a class="mind-thumb" href="../{m["pdf"]}" {NEW_TAB}><img src="../{m["thumb"]}" alt="Unit {m["number"]} Mind Map" '
        f'width="640" height="453"{"" if n < 4 else " loading=\"lazy\""} decoding="async"></a>'
        f'<a class="mind-link" href="../{m["pdf"]}" {NEW_TAB}>Unit {m["number"]} Mind Map</a></li>' for n, m in enumerate(maps))
    everything = (f'<p class="quiz-buttons"><a class="quiz-button" href="../{MIND_ALL}" {NEW_TAB}>Open all the mind maps in one PDF</a></p>'
                  if (ROOT / MIND_ALL).exists() else "")
    content = (
        '<div class="lesson-layout course-layout">\n<article class="lesson">\n<div class="course-card course-card--tiles">'
        f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
        f'<section class="intro"><h1>{esc(course)} {MIND_CARD}</h1>'
        '<p class="lead no-clamp">Each mind map shows the key points of one theory unit on a page or two, so you can revise the whole unit at a '
        f'glance. Choose a unit to open its mind map in a new tab, then read it on screen or print it.</p>{everything}</section>'
        f'<section class="course-section"><h2 class="section-title">Choose a unit</h2><ul class="mind-grid">{tiles}</ul></section>{mind_terms()}'
        f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p></div>\n</article>\n'
        '<aside class="lesson-side page-side" aria-label="Course and site links">\n'
        f'{quick_links({"course_key": key, "unit": ""}, lessons, preview, here=MIND_PAGE)}{explore_card(inside=f"{key}/index.html")}</aside>\n</div>\n')
    description = (f"Free {course} 0417 mind maps for theory units {maps[0]['number']} to {maps[-1]['number']}. "
                   "Open or print a PDF of the key points in each unit for quick revision.")
    url = f"{SITE_URL}/{key}/{MIND_PAGE}"
    data = {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{course} {MIND_CARD}", "url": url,
            "description": description, "inLanguage": "en-GB", "isAccessibleForFree": True, "educationalLevel": course,
            "publisher": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/"},
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": n, "name": f"Unit {m['number']} Mind Map", "url": f"{SITE_URL}/{m['pdf']}"}
                for n, m in enumerate(maps, 1)]}}
    return description, content, f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def li_open(item):
    """Opening <li> for a lesson in a menu list. A test gets class "is-test", which styles.css shows as a light green row."""
    return '<li class="is-test">' if item.get("is_test") else "<li>"


def nav_label(item, word):
    """Label on a Previous / Next button: "Unit test" for a test page, "Unit summary" for a summary page, otherwise "<word> lesson"."""
    if item.get("is_summary"):
        return "Unit summary"
    return "Unit test" if item.get("is_test") else f"{word} lesson"


def lesson_link(item, preview):
    """Link to a lesson only when its page is built: published ones, or any in the preview."""
    return item["migrated"] and not item.get("hidden") and (preview or item.get("status") == "published")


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
                     f'{ARROW_LEFT}<span class="guide-nav-text"><span class="guide-nav-label">{nav_label(prev, "Previous")}</span>'
                     f'<span class="guide-nav-title">{esc(prev["title"])}</span></span></a>')
    if nxt:
        links.append(f'<a class="guide-nav-link guide-nav-next" href="{esc(nxt["id"])}.html" rel="next">'
                     f'<span class="guide-nav-text"><span class="guide-nav-label">{nav_label(nxt, "Next")}</span>'
                     f'<span class="guide-nav-title">{esc(nxt["title"])}</span></span>{ARROW_RIGHT}</a>')
    if not links:
        return ""
    return f'<nav class="guide-nav" aria-label="Previous and next lessons">{"".join(links)}</nav>'


def lesson_end(lesson, lessons, preview):
    """End of the topic: the lesson's place among the built lessons of its unit (a green bar), then the next lesson.
    Lessons not yet written are left out of the count, so the percentage only moves when a lesson is published."""
    if lesson.get("is_test") or lesson.get("is_summary"):
        return ""
    unit = [i["id"] for i in lessons if i["unit"] == lesson["unit"] and i["course_key"] == lesson["course_key"]
            and lesson_link(i, preview) and not i.get("is_test") and not i.get("is_summary")]
    if lesson["id"] not in unit:
        return ""
    place, total = unit.index(lesson["id"]) + 1, len(unit)
    pct = round(place / total * 100 / 5) * 5  # rounded to the nearest 5%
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


# Icons for the unit cards: one pixel icon per unit, images/units/<unit slug>.svg (drawn by
# scripts/make_unit_icons.py in the same 16 pixel style as the category icons).
UNIT_ICON_FALLBACK = "document"   # images/units/document.svg: used when a unit has no icon file of its own


def unit_icon(unit_slug, root="../"):
    """The icon for a unit card: an <img> of images/units/<unit slug>.svg. Decorative, so it has no alt text.
    A unit with no icon file gets the generic document icon."""
    name = unit_slug if (ROOT / "images" / "units" / f"{unit_slug}.svg").exists() else UNIT_ICON_FALLBACK
    return (f'<img class="unit-icon-svg" src="{root}images/units/{name}.svg" alt="" '
            f'width="40" height="40">')


UNIT_DIR = ROOT / "content" / "units"
# Drawn overview picture for each unit page: {unit slug: {"file": name in images/units, "alt": alt text}}.
UNIT_IMAGES = (json.loads((UNIT_DIR / "images.json").read_text(encoding="utf-8"))
               if (UNIT_DIR / "images.json").exists() else {})


def unit_slug(topic):
    """Unit id from a menu topic name (the same rule as slug(), kept outside main() so its names stay global)."""
    return slug(topic)


def unit_has_overview(unit):
    """A unit gets an overview page when content/units/<unit>.html exists (the lead paragraph text)."""
    return (UNIT_DIR / f"{unit}.html").exists()


def unit_neighbours(key, unit, lessons, preview):
    """Previous and next unit (slug, title) in menu order, counting only units that get an overview page."""
    order = []
    for _, topics in MENU.get(key, []):
        for topic in topics:
            u = slug(topic)
            built = [i for i in lessons if i["course_key"] == key and i["unit"] == u and lesson_link(i, preview)]
            if unit_has_overview(u):
                order.append((u, built[0]["unit_title"] if built else topic))
    pos = [u for u, _ in order].index(unit)
    return (order[pos - 1] if pos > 0 else None), (order[pos + 1] if pos + 1 < len(order) else None)


def unit_pager_lessons(key, unit, lessons, preview):
    """For a unit overview page: (previous, next) lessons. Next is the unit's first built lesson, and
    Previous is the last built lesson of the nearest earlier unit that has one. If this unit has no built
    lesson yet, Next moves on to the next unit that has one. Either is None at the ends of the course."""
    order = [slug(topic) for _, topics in MENU.get(key, []) for topic in topics]
    if unit not in order:
        return None, None

    def built(u):
        return sorted((i for i in lessons if i["course_key"] == key and i["unit"] == u and lesson_link(i, preview)),
                      key=lambda i: i["order"])

    pos = order.index(unit)
    here = built(unit)
    nxt = here[0] if here else next((b[0] for b in (built(u) for u in order[pos + 1:]) if b), None)
    prev = next((b[-1] for b in (built(u) for u in reversed(order[:pos])) if b), None)
    return prev, nxt


def unit_list_html(items, current_at=None):
    """The "In this unit" list. On desktop (css v303) a list of more than ten items (lessons, summary and test) shows its first half
    and a button for the rest; js/main.js toggles it. A list whose current lesson is past the first half
    starts open."""
    n = len(items)
    if n <= 10:
        return f'<ol class="unit-list">{"".join(items)}</ol>\n'
    shown = (n + 1) // 2
    is_open = current_at is not None and current_at >= shown
    marked = [s.replace("<li>", '<li class="unit-more">', 1) if k >= shown else s for k, s in enumerate(items)]
    more = f"Show {n - shown} more lessons"
    less = "Show fewer lessons"
    return (f'<div class="unit-collapsible{" is-open" if is_open else ""}">'
            f'<ol class="unit-list" id="unit-list">{"".join(marked)}</ol>'
            f'<button type="button" class="unit-more-btn" aria-controls="unit-list" '
            f'aria-expanded="{"true" if is_open else "false"}" data-more="{more}" data-less="{less}">'
            f'{less if is_open else more}</button></div>\n')


# Short unit names for the phone breadcrumb of units that have no lesson yet (lessons.json carries unit_short once they do).
UNIT_SHORT = {"graphs-and-charts": "Graphs", "document-production": "Documents", "data-manipulation": "Data",
              "data-analysis": "Analysis", "website-authoring": "Websites", "file-management": "Files",
              # IGCSE Computer Science units
              "data-transmission": "Transmission", "hardware": "Hardware", "software": "Software",
              "the-internet-and-its-uses": "Internet", "automated-and-emerging-technologies": "Automation",
              "algorithm-design-and-problem-solving": "Algorithms", "programming": "Programming",
              "databases": "Databases", "boolean-logic": "Logic"}
# Shown in the "In this unit" box of a unit overview page that has no lessons yet.
UNIT_EMPTY = '<p class="unit-empty">Lessons for this unit are coming soon.</p>\n'


def unit_booklet(unit):
    """The booklet settings for a unit (content/units/<unit>-booklet.json), or None when the unit has no booklet."""
    f = UNIT_DIR / f"{unit}-booklet.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def booklet_card(unit, free=False):
    """The "booklet and files" card of a unit page (content/units/<unit>-booklet.json), shown under the heading card.
    Left: a page viewer of the free preview pages, then locked white pages. Only the preview pages exist on the site, so the
    rest of the booklet cannot be read or downloaded. Right: what the booklet holds, the price and the two buy buttons.
    Below a dividing line: the free zip of practice files. A unit whose pages, price, files or links are not ready yet has
    empty values in its json, and the card shows "coming soon" and "Available soon" placeholders (no viewer, no script).
    A buy button whose link is empty shows as "Available soon". The viewer is a scrolling row of pages that works without
    JavaScript; js/booklet-preview.js adds the arrows, the page counter, the thumbnails and full screen."""
    f = UNIT_DIR / f"{unit}-booklet.json"
    if not f.exists():
        return ""
    b = json.loads(f.read_text(encoding="utf-8"))
    n, total, folder = b["preview_pages"], b["pages_total"], b["folder"]
    has_preview = n > 0
    files_label = b.get("files_label") or "Download practice files"
    def buy(label, url, extra=""):
        if url:
            return f'<a class="quiz-button bk-buy{extra}" href="{esc(url)}" rel="noopener" target="_blank">{label}</a>'
        return f'<span class="quiz-button bk-buy bk-soon{extra}" aria-disabled="true">{label}<small>Available soon</small></span>'
    if has_preview:
        pages = "".join(
            f'<li class="bk-page" id="bk-page-{i}"><img src="../{folder}/page-{i:02d}.webp" width="900" height="1273" '
            f'alt="{esc(b["page_alts"][i - 1])}"{"" if i == 1 else " loading=\"lazy\""}></li>' for i in range(1, n + 1))
        locked = "".join(
            f'<li class="bk-page bk-locked" id="bk-page-{n + k}"><div class="bk-lock"><span class="bk-lock-icon" aria-hidden="true">{LOCK_ICON}</span>'
            f'<p class="bk-lock-title">Pages {n + 1} to {total}</p><p>The rest of the booklet is in the full version.</p></div></li>' for k in (1, 2) if not free)
        thumbs = "".join(
            f'<li><button type="button" class="bk-thumb" data-page="{i}" aria-label="Go to page {i}"><img src="../{folder}/thumb-{i:02d}.webp" '
            f'width="120" height="170" alt="" loading="lazy"></button></li>' for i in range(1, n + 1))
        viewer = (
            '<div class="bk-viewer" data-booklet-viewer>\n'
            f'<ol class="bk-strip" tabindex="0" aria-label="{"Preview" if free else "Free preview"} pages of the booklet">{pages}{locked}</ol>\n'
            f'<p class="bk-bar"><button type="button" class="bk-arrow bk-prev" aria-label="Previous page" hidden>{ARROW_LEFT}</button>'
            f'<span class="bk-count" role="status" aria-live="polite">{"Preview" if free else "Free preview"}: pages 1 to {n} of {total}</span>'
            f'<button type="button" class="bk-arrow bk-next" aria-label="Next page" hidden>{ARROW_RIGHT}</button>'
            '<button type="button" class="bk-full" hidden>Full screen</button></p>\n'
            f'<ul class="bk-thumbs" aria-label="Page thumbnails" hidden>{thumbs}</ul>\n'
            '</div>\n')
    elif free:
        viewer = ""
    else:
        viewer = ('<div class="bk-viewer bk-viewer--empty">\n'
                  '<div class="bk-placeholder"><p class="bk-placeholder-title">Free preview coming soon</p>'
                  '<p>The first pages of the booklet will show here.</p></div>\n</div>\n')
    info = f'<p class="bk-intro">{esc(b["intro"] or "The step by step booklet for this unit is coming soon.")}</p>\n'
    if free:
        info += '<p class="bk-price"><span class="bk-price-amount">Free</span> <span class="bk-price-note">PDF download</span></p>\n'
    elif b["price"]:
        info += f'<p class="bk-price"><span class="bk-price-amount">{esc(b["price"])}</span> <span class="bk-price-note">one-off, PDF download</span></p>\n'
    else:
        info += '<p class="bk-price"><span class="bk-price-soon">Price coming soon</span></p>\n'
    if not free:
        info += f'<p class="bk-buttons">{buy("Buy on our site", b["shop_url"])}{buy("Buy on Etsy", b["etsy_url"], " pdf-secondary") if b["etsy_url"] else ""}</p>\n'
    if has_preview:
        info += f'<p class="bk-preview-note"><strong>{"Preview" if free else "Free preview"}:</strong> pages 1 to {n}. {esc(b["preview_text"])}</p>\n'
    if b["points"]:
        info += '<ul class="bk-points">' + "".join(f"<li>{esc(p)}</li>" for p in b["points"]) + '</ul>\n'
    if b["zip"]:
        download = (f'<a class="quiz-button" href="../{esc(b["zip"])}" download="{esc(b["zip_name"])}">'
                    f'Download {esc(b["zip_name"])} <small>({esc(b["zip_size"])})</small></a>')
    else:
        download = f'<span class="quiz-button bk-buy bk-soon" aria-disabled="true">{esc(files_label)}<small>Available soon</small></span>'
    files = (f'<div class="bk-files" id="bk-files">\n<h3>{esc(b.get("files_heading") or "Free practice files")}</h3>\n'
             f'<p>{esc(b["files_text"] or "Practice files for this unit are coming soon.")}</p>\n'
             f'<p class="bk-buttons">{download}</p>\n</div>\n')
    return (
        '<section class="lesson-card unit-booklet" id="booklet" aria-labelledby="bk-title">\n'
        f'<h2 id="bk-title">{esc(b["title"])}</h2>\n'
        '<div class="bk-layout">\n'
        f'{viewer}'
        '<div class="bk-info">\n'
        f'{info}'
        '</div>\n'
        '</div>\n'
        f'{files}'
        + (f'<script src="../js/booklet-preview.js?v={asset_version()}" defer></script>\n' if has_preview else "")
        + '</section>\n'
    )


LOCK_ICON = ('<svg viewBox="0 0 24 24" width="40" height="40" focusable="false"><path fill="currentColor" d="M12 2a5 5 0 0 0-5 5v3H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8a2 2 0 0 0-2-2h-1V7a5 5 0 0 0-5-5zm-3 8V7a3 3 0 0 1 6 0v3H9z"/></svg>')


# Paid PDF guides (content/shop/guides.json). Each one has a booklet file, content/units/<id>-booklet.json.
def shop_guides():
    f = ROOT / "content" / "shop" / "guides.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []


def shown_guides(kind=None):
    """The PDF guides that visitors can see (not "hidden" in content/shop/guides.json). kind: "free" or "paid"."""
    return [g for g in shop_guides() if not g.get("hidden") and (kind is None or g["kind"] == kind)]


def web_guide_url(guide, part):
    """File name of one page of a web guide. The first page (Start) keeps the guide's own address."""
    return f'{guide["id"]}{"-" + part["slug"] if part["slug"] else ""}.html'


def web_guide_menu(guide, current):
    """The row above and below the guide text: < Start, Project 1 ... >. Same look and phone behaviour as the image credits menu.
    When the links do not fit in the row, js/guides.js swaps < and > for buttons that scroll it."""
    parts = guide["web"]["pages"]
    start = max(0, min(current - 1, len(parts) - 3))

    def arrow(index, sign, word, rel):
        if 0 <= index < len(parts):
            return (f'<a class="credit-arrow" rel="{rel}" href="{web_guide_url(guide, parts[index])}" '
                    f'aria-label="{word} page: {esc(parts[index]["title"])}">{sign}</a>')
        return f'<span class="credit-arrow is-off" aria-hidden="true">{sign}</span>'

    rows = ""
    for n, part in enumerate(parts):
        far = "" if start <= n < start + 3 else ' class="is-far"'
        rows += (f'<li{far}><span aria-current="page">{esc(part["label"])}</span></li>' if n == current
                 else f'<li{far}><a href="{web_guide_url(guide, part)}" title="{esc(part["title"])}">{esc(part["label"])}</a></li>')
    contents = f'<p><a href="{guide["id"]}.html#projects">All {guide["web"].get("unit", "project")}s</a></p>'
    return (f'<nav class="credit-units sg-menu" aria-label="Pages of this guide"><div class="credit-row">{arrow(current - 1, "&lt;", "Previous", "prev")}'
            f'<ul>{rows}</ul>{arrow(current + 1, "&gt;", "Next", "next")}</div>{contents}</nav>\n')


def web_guide_related(web):
    """The line that links the basic and the intermediate guide ("related" in content/shop/guides.json, with [text](address) links)."""
    return '<p class="sg-related">' + re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', esc(web["related"])) + "</p>\n"


def guide_new_tabs(text, guide):
    """Links that leave a web guide (tools, courses, other guides, other websites) open in a new tab, so the reader keeps their place.
    Links to the guide's own pages, jump links and downloads stay as they are."""
    own = {web_guide_url(guide, p) for p in guide["web"]["pages"]} | {""}

    def link(m):
        attrs, words = m.groups()
        href = re.search(r'\bhref="([^"]*)"', attrs)
        if not href or href.group(1).split("#")[0] in own or re.search(r"\s(download|target)\b", re.sub(r'"[^"]*"', "", attrs)) or href.group(1).startswith("mailto:") or href.group(1).endswith(".zip"):
            return m.group(0)
        attrs = re.sub(r'\srel="[^"]*"', "", attrs)
        return f'<a{attrs} {NEW_TAB}>{words}<span class="visually-hidden"> (opens in a new tab)</span></a>'

    return re.sub(r"<a(\s[^>]*)>(.*?)</a>", link, text, flags=re.S)


def web_guide_page(guide, number):
    """One page of a guide that is read on the site ("web" in content/shop/guides.json). The text comes from
    content/guides/<id>/, made from the PDF by scripts/make_web_guide.py."""
    web, part = guide["web"], guide["web"]["pages"][number]
    body = (ROOT / "content" / "guides" / guide["id"] / f'{part["slug"] or "start"}.html').read_text(encoding="utf-8")
    pdf = f'<a class="sg-pdf" href="../{esc(web["pdf"])}" download>Download the PDF</a>'
    crumb = '<a href="../index.html">Home</a> / <a href="index.html">Guides</a> / '
    if part["slug"]:
        crumb += f'<a href="{guide["id"]}.html">{esc(guide["title"])}</a> / <span aria-current="page">{esc(part["title"])}</span>'
        head = (f'<p class="sg-kicker">{esc(part["label"])} · {esc(part["kind"])}</p>\n<h1>{esc(part["title"])}</h1>\n<p class="lead no-clamp">{esc(part["summary"])}</p>\n'
                f'<p>Part of the free guide {esc(guide["title"])}. Prefer paper? {pdf} (free, {esc(web["pdf_note"])}).</p>\n')
    else:
        crumb += f'<span aria-current="page">{esc(guide["title"])}</span>'
        head = (f'<h1>{esc(guide["title"])}</h1>\n<p class="lead no-clamp">{esc(web["intro"])}</p>\n'
                f'<p><strong>This guide is free.</strong> Read it here, one {web.get("unit", "project")} at a time, or {pdf.replace("Download", "download", 1)} ({esc(web["pdf_note"])}). {esc(web["terms"])}</p>\n'
                + (web_guide_related(web) if web.get("related") else ""))
        cards = "".join(
            f'<li><a href="{web_guide_url(guide, p)}">'
            + (f'<img src="../images/guides/{guide["id"]}/{p["slug"]}-finished.webp" alt="" width="800" height="500" loading="lazy" decoding="async">' if web.get("card_pictures", True) else "")
            + f'<span class="sg-card-label">{esc(p["label"])}</span><span class="sg-card-title">{esc(p["title"])}</span><span class="sg-card-kind">{esc(p["kind"])}</span></a></li>'
            for p in web["pages"] if p["slug"])
        body = (f'<h2 id="projects">{esc(web.get("contents_heading", "The five projects"))}</h2>\n<p>{esc(web["contents_note"])}</p>\n<ul class="sg-cards">{cards}</ul>\n'
                f'<h2>{esc(part["title"])}</h2>\n{body}')
    if web.get("related") and number == len(web["pages"]) - 1:   # the last project leads to the guide of the next level
        body += web_guide_related(web)
    if web.get("demo") and number in (0, len(web["pages"]) - 1):   # first and last page: the website that the guide builds
        head += (f'<p><a href="../{esc(web["demo"])}" target="_blank" rel="noopener"><strong>See the finished website</strong></a> (opens in a new tab)</p>\n')
    head, body = guide_new_tabs(head, guide), guide_new_tabs(body, guide)
    menu = web_guide_menu(guide, number)
    return ('<div class="lesson-layout">\n<article class="lesson">\n<section class="lesson-card sg-guide">\n'
            f'<p class="breadcrumb breadcrumb--top">{crumb}</p>\n{head}{menu}{body}{menu}<p class="breadcrumb breadcrumb--bottom">{crumb}</p>\n'
            f'</section>\n</article>\n<aside class="lesson-side" aria-label="Explore the site">\n{explore_card()}</aside>\n</div>')


# The categories on the Guides page: each free guide names one ("category" in content/shop/guides.json).
GUIDE_CATEGORIES = {
    "coding": ("Coding", "images/guides/five-silly-programs/tocks-giant-sneeze-finished.webp", "A cartoon floppy disk character mid-sneeze under a night sky",
               "Make games, music and animations. Start by snapping blocks together, then type real Python."),
    "web-design": ("Web Design", "images/guides/build-your-first-website/margins-finished.webp", "A web page with a dark green heading above a photo of raised garden beds",
                   "Build your own website with HTML and CSS, then make it interactive with JavaScript, one small step at a time."),
    "3d-design": ("3D Design", "images/guides/five-3d-models/racing-car-finished.webp", "A red racing car model with a blue cabin and a yellow rear wing",
                  "Build models from simple shapes in your browser. Start with the basic guide, then go on to the intermediate and advanced ones."),
    "artificial-intelligence": ("Artificial Intelligence", "images/guides/make-it-with-ai/cover-800.webp", "The cover of the guide Make It with AI",
                                "Learn to use free AI chat tools well, one step at a time."),
}


# Guides menu: an icon for each category row and its cards.
GUIDE_ICONS = {
    "all": "M6 3h9l4 4v14H6zM15 3v4h4M9 12h7M9 16h7",
    "coding": "M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16",
    "web-design": "M3 5h18v14H3zM3 9h18M6 7h.01M9 7h.01M7 12.5h4v3.5H7zM14 12.5h3.5M14 16h3.5",
    "3d-design": "M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9",
    "artificial-intelligence": "M11 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2zM18 16v5M15.5 18.5h5",
}


def guide_menu_groups():
    """[(category key, name, free guides), ...] for the Guides menu, leaving out empty categories."""
    free = shown_guides("free")
    groups = [(key, info[0], [g for g in free if g.get("category") == key]) for key, info in GUIDE_CATEGORIES.items()]
    return [g for g in groups if g[2]]


def guide_card(href, key, title, blurb):
    return (f'<a class="nav-chip nav-tool" href="{href}"><svg class="tool-ico" viewBox="0 0 24 24" aria-hidden="true" '
            f'focusable="false"><path d="{GUIDE_ICONS[key]}"/></svg><span class="nav-tool-text"><span class="nav-tool-name">{esc(title)}</span>'
            f'<span class="nav-tool-blurb">{esc(blurb)}</span></span></a>')


def guides_nav_group(root, nav_active):
    """The Guides entry in the tablet and larger header, in the same split style as the Blog panel: an "All Guides" row,
    then a row for each category."""
    current = " is-current" if nav_active == "guides" else ""
    group = lambda heading, cards: f'<div class="nav-tool-group"><p class="nav-tool-heading">{esc(heading)}</p>{"".join(cards)}</div>'
    rows = [(key, name, [guide_card(f'{root}guides/{g["id"]}.html', key, g["title"], g["menu_blurb"]) for g in guides])
            for key, name, guides in guide_menu_groups()]
    every = group("All Guides", [guide_card(f"{root}guides/index.html", "all", "All Guides", "Read online or print as PDFs")])
    every += "".join(group(name, cards).replace('class="nav-tool-group"', 'class="nav-tool-group nav-blog-dup"', 1)
                     for _, name, cards in rows)
    items = [("nav-guides-all", "All Guides", True, every)]
    items += [(f"nav-guides-{key}", name, False, group(name, cards)) for key, name, cards in rows]
    hrefs = {"nav-guides-all": f"{root}guides/index.html"}
    hrefs.update({f"nav-guides-{key}": f"{root}guides/index.html#{key}" for key, _, _ in rows})
    return (f'<div class="nav-group nav-group--wide">'
            f'<button class="nav-chip nav-group-btn{current}" type="button" aria-expanded="false" '
            f'aria-controls="nav-group-guides"><span>Guides</span>{CHEVRON}</button>'
            + split_panel("nav-group-guides", "nav-group-panel--tools nav-group-panel--split", items,
                          list_class="nav-split-list--tools nav-split-list--stack", hrefs=hrefs, grouped=("nav-guides-all",))
            + '</div>')


def guides_drawer_group(root, nav_active):
    """The Guides entry in the phone menu: All Guides, then a list that opens for each category."""
    inner = [drawer_link(f"{root}guides/index.html", "All Guides", nav_active == "guides", " drawer-sub")]
    for _, name, guides in guide_menu_groups():
        inner.append(drawer_sublist(name, "".join(drawer_link(f'{root}guides/{g["id"]}.html', g["title"], False, " drawer-sub") for g in guides)))
    return drawer_main("guides", "Guides", "".join(inner))


def guides_index():
    """guides/index.html: laid out like the Blog page (band, tabs, category cards, then the guides of each category)."""
    crumb = '<a href="../index.html">Home</a> / <span aria-current="page">Guides</span>'
    free = shown_guides("free")
    groups = [(key, *info, [g for g in free if g.get("category") == key]) for key, info in GUIDE_CATEGORIES.items()]
    groups = [g for g in groups if g[-1]]
    paid = shown_guides("paid")
    card = lambda g: story_card(f'{g["id"]}.html', g["image"], g["image_alt"], g["title"], f'{g["level"]} · {g["tag"]}' if g.get("level") else g["tag"], g["summary"], "../")
    listing = lambda items: f'<div class="stories stories--grid">{"".join(map(card, items))}</div>'
    tabs = landing_tabs([("#categories", "All guides", len(free) + len(paid), True)]
                        + [(f"#{key}", name, len(items), False) for key, name, *_, items in groups]
                        + [("#paid", "Paid guides", len(paid), False)], "Guide categories")
    categories = shelf_cards([(f"#{key}", image, alt, name, plural(len(items), "guide"), text) for key, name, image, alt, text, items in groups], "../")
    sections = ('<section class="lx-sec lx-sec--paper" id="categories" aria-labelledby="guide-cats"><div class="lx-in"><h2 id="guide-cats">Categories</h2>'
                f'<div class="shelves">{categories}</div></div></section>')
    for key, name, *_, items in groups:
        sections += (f'<section class="lx-sec lx-guides" id="{key}" aria-labelledby="{key}-title"><div class="lx-in"><h2 id="{key}-title"><span class="cat {SHELF_CLASS[name]}">{esc(name)} guides</span></h2>'
                     f'{listing(items)}</div></section>')
    sections += ('<section class="lx-sec lx-guides" id="paid" aria-labelledby="paid-title"><div class="lx-in"><h2 id="paid-title">Paid guides</h2>'
                 + (listing(paid) if paid else '<p class="lx-note">Paid guides are coming soon.</p>') + '</div></section>')
    band = landing_band(crumb, "Guides", "Free guides to read online or print as PDFs, so you can work through them at your own pace. The online lessons stay free.",
                        "images/guides/guides-hero.svg", "An open guide book with coding blocks on one page and an AI chat on the other")
    side = f'<aside class="lesson-side" aria-label="Explore the site">\n{explore_card()}</aside>\n'
    return landing_page(crumb, band + tabs, sections, side)


def shop_page(guide=None):
    """guides/index.html (guide=None) or the selling page of one guide."""
    if not guide:
        return guides_index()
    title = guide["title"]
    crumb = f'<a href="../index.html">Home</a> / <a href="index.html">Guides</a> / <span aria-current="page">{esc(title)}</span>'
    free = guide["kind"] == "free"
    body = booklet_card(guide["id"], free) + ('' if free else '<section class="lesson-card"><p>One purchase is for one person. For class or school use, '
                                              '<a href="../contact.html">contact us</a>.</p></section>\n')
    return ('<div class="lesson-layout">\n<article class="lesson">\n<section class="lesson-card lesson-head">\n'
            f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n<h1>{esc(title)}</h1>\n<p class="lead no-clamp">{esc(guide["summary"])}</p>\n</section>\n'
            f'{body}</article>\n<aside class="lesson-side" aria-label="Explore the site">\n{explore_card()}</aside>\n</div>')


def unit_tools_card(key, topic, built):
    """The "Study for this unit" card: Summary Notes, Mind Map, the quiz (with this unit ticked), Summary Test and the past
    paper builder, in the order a student would use them. "" if the unit has none of them."""
    notes, test = unit_revision_links(key, slug(topic), built)
    quiz = paper = ""
    if key == "igcse-ict" and (ROOT / "content" / "tests" / f"{slug(topic)}.json").exists():
        query = f"part={key}&unit={urllib.parse.quote(topic)}"
        quiz = f'<a class="quiz-button pdf-secondary" href="../tools/blast-off-quiz.html?{esc(query)}">Play a quiz on this unit</a>'
        paper = '<a class="quiz-button pdf-secondary" href="../tools/past-paper-finder.html">Build a topic past paper</a>'
    links = notes + quiz + test + paper
    if not links:
        return ""
    player = "".join(unit_video_player(video) for video in unit_videos(key, slug(topic)))
    return f'<section class="lesson-card unit-practise">\n<h2>Study for this unit</h2>\n<p class="quiz-buttons">{links}</p>\n{player}</section>\n'


# Units with the "Lessons in this Unit" drop-down, the floating Summary card and the closed course row (all theory units, 1 Jan 2027).
LESSON_MENU_UNITS = {"types-of-computers", "input-and-output", "storage-devices", "computer-networks", "effects-of-using-ict",
                     "ict-applications", "systems-life-cycle", "safety-and-security", "audience", "communication"}


def unit_jump(unit, built, back):
    """"Lessons in this Unit" above "Study for this unit": the same drop-down card as on the course page, open when the
    page loads (js/main.js closes and opens it). Shown only below 1024px, in place of the "In this unit" box."""
    if unit not in LESSON_MENU_UNITS or not built:
        return ""
    rows, n = [], 0
    for i in built:
        number = ""
        if not i.get("is_test") and not i.get("is_summary"):
            n += 1
            number = f"{n}. "
        rows.append(f'{li_open(i)}<a href="../lessons/{esc(i["id"])}.html">{number}{esc(i["title"])}</a></li>')
    return (f'<div class="course-card course-card--tiles unit-jump"><div class="card card-unit is-open">\n'
            f'<h2 class="unit-heading"><button type="button" class="card-toggle" aria-expanded="true" aria-controls="unit-jump-lessons">'
            f'<span class="unit-icon">{unit_icon(unit)}</span><span class="unit-text"><span class="card-title">Lessons in this Unit</span>'
            f'<span class="card-label">{n} lesson{"" if n == 1 else "s"}</span></span>'
            f'<span class="unit-toggle" aria-hidden="true"></span></button></h2>\n'
            f'<div class="unit-panel" id="unit-jump-lessons"><ul class="unit-lessons">{"".join(rows)}</ul>{back}</div>\n'
            f'</div></div>\n')


def lesson_summary_panel(lesson, lessons):
    """The floating "Summary" button and panel on a lesson page: a short summary of this lesson and the ones before it,
    grouped by lesson, from content/cheat_sheets/<unit>.json ({lesson id: [[heading, [points]]]}). The summaries are
    written from the lesson pages, so update them when a lesson changes. Uses the popover attribute, so no script."""
    source = ROOT / "content" / "cheat_sheets" / f'{lesson["unit"]}.json'
    if lesson["unit"] not in LESSON_MENU_UNITS or lesson.get("is_test") or lesson.get("is_summary") or not source.exists():
        return ""
    sheets = json.loads(source.read_text(encoding="utf-8"))
    unit_lessons = [i for i in lessons if i["course_key"] == lesson["course_key"] and i["unit"] == lesson["unit"]
                    and not i.get("hidden") and not i.get("is_test") and not i.get("is_summary")]
    groups = []
    for n, item in enumerate(unit_lessons, 1):
        here = item["id"] == lesson["id"]
        topics = "".join(f'<h3 class="kw-topic">{esc(head)}</h3><ul>{"".join(f"<li>{esc(point)}</li>" for point in points)}</ul>'
                         for head, points in sheets.get(item["id"], []))
        if topics:
            groups.append(f'<details class="kw-group"{" open" if here else ""}><summary>{n}. {esc(item["title"])}</summary>'
                          f'{topics}</details>')
        if here:
            break
    if not groups:
        return ""
    return (f'<button type="button" class="calc-fab kw-fab" popovertarget="kw-panel">{PC_CHEAT_ICON}<span>Summary</span></button>\n'
            '<div class="unit-box calc-panel kw-panel" id="kw-panel" popover role="dialog" aria-labelledby="kw-panel-title">\n'
            '<div class="calc-panel-head"><h2 class="unit-box-title" id="kw-panel-title">Summary so far</h2>'
            '<button type="button" class="calc-close" popovertarget="kw-panel" popovertargetaction="hide" aria-label="Close the summary">×</button></div>\n'
            f'{"".join(groups)}\n</div>\n')


def unit_page(key, topic, lessons, preview):
    """Overview page for one unit: breadcrumb, title, lead text from content/units, and the list of its
    built lessons. Returns (page_title, description, content) or None when the unit has no built lessons."""
    unit = slug(topic)
    built = [i for i in lessons if i["course_key"] == key and i["unit"] == unit and lesson_link(i, preview)]
    if not unit_has_overview(unit):
        return None
    body = (UNIT_DIR / f"{unit}.html").read_text(encoding="utf-8").replace("{{root}}", "../")
    lead = re.search(r'<p class="lead[^"]*">(.*?)</p>', body, re.S)   # class may add no-clamp (full text on phones)
    description = html.unescape(re.sub(r"<[^>]+>", "", lead.group(1))).strip() if lead else topic
    if len(description) < 90:
        description += f" Lessons, notes and syllabus requirements for {name}."
    unit_title = built[0]["unit_title"] if built else topic
    name = CATEGORIES[key][0]
    # Same full/short names as the lesson breadcrumb: full names on desktop, short names on one line on phones.
    def crumb_text(full, short):
        return f'<span class="crumb-full">{esc(full)}</span><span class="crumb-short">{esc(short)}</span>'
    course_short = {"IGCSE ICT": "ICT", "IGCSE Computer Science": "CS"}.get(name, name)
    unit_short = built[0].get("unit_short", unit_title) if built else UNIT_SHORT.get(unit, unit_title)
    crumb = (f'<a href="../index.html">Home</a> / <a href="index.html">{crumb_text(name, course_short)}</a> / '
             f'<span aria-current="page">{crumb_text(unit_title, unit_short)}</span>')
    # Each lesson keeps its place number in the unit (counting lessons not built yet), the same number as on the lesson pages.
    unit_all = [i for i in lessons if i["course_key"] == key and i["unit"] == unit and not i.get("hidden")]
    def place(i):
        return next((n for n, x in enumerate(unit_all, 1) if x["id"] == i["id"]), 0)
    link_items = [f'{li_open(i)}<a href="../lessons/{esc(i["id"])}.html"><span class="unit-num" aria-hidden="true">{place(i)}</span>'
                  f'<span class="unit-title">{esc(i["title"])}</span></a></li>' for i in built]
    # Layout: text | unit picture | lessons box. On desktop the picture sits to the right of the text; on phones it
    # fills the width under the text (see the unit overview block in styles.css). The drawn overview picture and its
    # alt text come from content/units/images.json; a unit without one falls back to its small pixel icon.
    hero = ""
    drawn = UNIT_IMAGES.get(unit)
    if drawn and (ROOT / "images" / "units" / drawn["file"]).exists():
        # "mobile": false in images.json hides the picture on phones and tablets (css .unit-hero--desktop)
        hero_class = "unit-hero" if drawn.get("mobile", True) else "unit-hero unit-hero--desktop"
        hero = (f'<div class="{hero_class}"><img src="../images/units/{esc(drawn["file"])}" alt="{esc(drawn["alt"])}" '
                f'width="480" height="360"></div>')
    elif (ROOT / "images" / "units" / f"{unit}.svg").exists():
        hero = (f'<div class="unit-hero unit-hero--icon"><img src="../images/units/{unit}.svg" alt="" '
                f'width="200" height="200"></div>')
    # Syllabus requirements for the unit (content/units/<unit>-syllabus.html), shown under a dividing line
    # below the text and picture. Its h2 carries the line (.lesson h2 in styles.css).
    # Previous goes to the last lesson of the previous unit, and Next to the first lesson of this unit.
    prev_lesson, next_lesson = unit_pager_lessons(key, unit, lessons, preview)
    pager = ""
    if prev_lesson or next_lesson:
        # Same Previous / Next boxes as the lesson pages (guide-nav styles).
        pl = (f'<a class="guide-nav-link guide-nav-prev" href="../lessons/{esc(prev_lesson["id"])}.html" rel="prev">{ARROW_LEFT}'
              f'<span class="guide-nav-text"><span class="guide-nav-label">{nav_label(prev_lesson, "Previous")}</span>'
              f'<span class="guide-nav-title">{esc(prev_lesson["unit_title"] + ": test" if prev_lesson.get("is_test") else prev_lesson["title"])}</span></span></a>') if prev_lesson else ""
        nl = (f'<a class="guide-nav-link guide-nav-next" href="../lessons/{esc(next_lesson["id"])}.html" rel="next">'
              f'<span class="guide-nav-text"><span class="guide-nav-label">{nav_label(next_lesson, "Next")}</span>'
              f'<span class="guide-nav-title">{esc(next_lesson["title"])}</span></span>{ARROW_RIGHT}</a>') if next_lesson else ""
        pager = f'<nav class="guide-nav unit-pager" aria-label="Previous and next lesson">{pl}{nl}</nav>'
    syllabus_file = UNIT_DIR / f"{unit}-syllabus.html"
    syllabus = (f'<section class="lesson-card unit-syllabus">'
                f'{syllabus_file.read_text(encoding="utf-8").replace("{{root}}", "../")}</section>'
                if syllabus_file.exists() else "")
    # Same layout as a lesson page: white cards on the left (desktop) and the course menu and unit box on
    # the right. The picture follows the lead paragraph so it floats beside the text on desktop.
    intro = hero + body  # the picture starts the card, so on desktop it floats at the top right beside the heading and lead
    back = f'<p class="unit-back"><a href="index.html"><span class="unit-back-arrow" aria-hidden="true">&larr;</span> All {esc(name)} units</a></p>\n'
    if link_items:
        box = ('<div class="unit-box">\n'
               '<h2 class="unit-box-title" id="unit-box-title">In this unit</h2>\n'
               f'{unit_list_html(link_items)}'
               f'{back}'
               '</div>\n')
        side_class = "lesson-side"
    else:
        # No lessons yet: the "Explore the Site" card replaces the empty "In this unit" box (Mark, 22 Dec 2026).
        # On phones it is ordered after the syllabus (css .unit-side-explore).
        box = explore_card(inside=f"{key}/index.html")
        side_class = "lesson-side unit-side-explore"
    side = (
        f'<aside class="{side_class}" aria-label="Explore the site">\n'
        f'{quick_links({"course_key": key, "unit": unit}, lessons, preview)}'
        f'{box}'
        '</aside>\n'
    )
    foot = (f'<section class="lesson-card lesson-foot">\n{pager}\n'
            f'<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n</section>\n') if pager else ""
    content = (
        '<div class="lesson-layout">\n'
        f'<article class="lesson{" tablet-pics" if unit in TABLET_PICTURE_UNITS else ""}">\n'
        '<section class="lesson-card lesson-head">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n'
        f'<h1>{esc(unit_title)}</h1>\n'
        f'{intro}\n'
        '</section>\n'
        f'{booklet_card(unit)}'
        f'{unit_jump(unit, built, back)}'
        f'{unit_tools_card(key, topic, built)}'
        f'{syllabus}\n'
        f'{foot}'
        '</article>\n'
        f'{side}'
        '</div>\n'
        f'<p class="breadcrumb breadcrumb--bottom lesson-crumb lesson-crumb--page">{crumb}</p>'
    )
    return unit_title, description, content


# Shorter names for the unit cards on the course landing pages, so every card fits its title on one line (the same size as the
# IGCSE ICT and KS3 cards). Only the card shows the short name; the unit page, side menus and lessons keep the full unit name.
CARD_NAMES = {
    "the-internet-and-its-uses": "The Internet",
    "automated-and-emerging-technologies": "Emerging Tech",
    "algorithm-design-and-problem-solving": "Algorithm Design",
}


def unit_card(key, topic, lessons, preview):
    """One unit card on a course page. A unit with built lessons is a collapsible card: the head is a
    button, and its list of lesson links slides open under it (js/main.js). A unit with no built
    lessons yet says "Coming soon" and is not clickable."""
    unit = slug(topic)
    built = [i for i in lessons if i["course_key"] == key and i["unit"] == unit and lesson_link(i, preview)]
    count = sum(1 for i in built if not i.get("is_test") and not i.get("is_summary"))
    label = f"{count} lesson{'' if count == 1 else 's'}" if built else "Coming soon"
    short = CARD_NAMES.get(unit, topic)                       # the name shown on the card
    tip = f' title="{esc(topic)}"' if short != topic else ""   # the full name shows as a tooltip when the card name is shorter
    if not built and not unit_has_overview(unit):
        head = (f'<div class="card-head"><span class="unit-icon">{unit_icon(unit)}</span>'
                f'<div><h3 class="card-title">{esc(short)}</h3><p class="card-label">{label}</p></div></div>')
        return f'<div class="card card-static" id="{unit}"{tip}>{head}</div>'
    # IGCSE ICT theory units: the lessons are numbered (1. Computer Systems), with the same numbers as on the unit and lesson pages.
    numbers = {}
    if key == "igcse-ict" and topic in dict(MENU[key])["Theory"]:
        in_unit = [i for i in lessons if i["course_key"] == key and i["unit"] == unit and not i.get("hidden")]
        numbers = {i["id"]: f"{n}. " for n, i in enumerate(in_unit, 1) if not i.get("is_test") and not i.get("is_summary")}
    rows = [f'{li_open(i)}<a href="../lessons/{esc(i["id"])}.html">{numbers.get(i["id"], "")}{esc(i["title"])}</a></li>' for i in built]
    videos = unit_videos(key, unit)
    if videos:   # straight after the summary
        at = next((n for n, i in enumerate(built, 1) if i.get("is_summary")), len(rows))
        rows[at:at] = [f'<li><a href="{unit}.html#{v["anchor"]}">Unit Summary Video{v["label"]}</a></li>' for v in videos]
        built = built[:at] + [{}] * len(videos) + built[at:]   # keeps the places in step for the mind map below
    found = mind_map(key, unit)
    if found:   # after the summary, before the test
        at = next((n for n, i in enumerate(built) if i.get("is_test")), len(rows))
        rows.insert(at, f'<li><a href="../{found["pdf"]}" {NEW_TAB}>Mind map</a></li>')
    links = "".join(rows)
    if unit_has_overview(unit):
        # A unit with a booklet: the overview link goes to the top of its page, then links to the booklet and its files.
        booklet = unit_booklet(unit)
        extra = ""
        if booklet:
            extra = (f'<li><a href="{unit}.html#booklet">Step by Step Book</a></li>'
                     f'<li><a href="{unit}.html#bk-files">{esc(booklet["files_label"])}</a></li>')
        overview = f'{unit}.html#top' if booklet else f'{unit}.html'
        links = f'<li><a href="{overview}">Unit overview</a></li>' + extra + links
    return (
        f'<div class="card card-unit" id="{unit}"{tip}>'
        f'<h3 class="unit-heading"><button type="button" class="card-toggle" aria-expanded="false" '
        f'aria-controls="{unit}-lessons"><span class="unit-icon">{unit_icon(unit)}</span>'
        f'<span class="unit-text"><span class="card-title">{esc(short)}</span>'
        f'<span class="card-label">{label}</span></span>'
        f'<span class="unit-toggle" aria-hidden="true"></span></button></h3>'
        f'<div class="unit-panel" id="{unit}-lessons"><ul class="unit-lessons">{links}</ul></div>'
        f'</div>'
    )


def course_content(key, lessons, preview=False):
    """Course page: the course name, then each section as a grid of unit cards with an icon."""
    name, description = CATEGORIES[key]
    crumb = f'<a href="../index.html">Home</a> / <span aria-current="page">{esc(name)}</span>'
    sections = []
    for heading, topics in MENU.get(key, []):
        cards = "".join(unit_card(key, topic, lessons, preview) for topic in topics)
        sections.append(f'<section class="course-section"><h2 class="section-title">{esc(heading)}</h2>'
                        f'<div class="grid">{cards}</div></section>')
    if mind_section(key):
        sections.append(mind_section(key))
    if papers_section(key):
        sections.append(papers_section(key))
    if theory_section(key):
        sections.append(theory_section(key))
    bottom = f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>'
    if sections:
        # The bottom breadcrumb sits inside the last section card (Mark, 20 Dec 2026).
        sections[-1] = sections[-1][:-len("</section>")] + bottom + "</section>"
        body = "".join(sections)
    else:
        body = f'<p class="lead">No lessons yet. Check back soon.</p>{bottom}'
    return (
        '<div class="lesson-layout course-layout">\n<article class="lesson">\n'
        f'<div class="course-card course-card--tiles{" course-card--numbered" if key == "igcse-ict" else ""}">'
        f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
        f'<section class="intro"><h1>{esc(name)}</h1>{home_carousel("../")}<p class="lead">{esc(description)}</p>{course_intro(key)}</section>'
        f'{body}'
        f'</div>\n</article>\n{course_side(key)}</div>\n'
    )


def course_intro(key):
    """The longer introduction (COURSE_INTRO) as paragraphs under the one-line description."""
    return "".join(f'<p class="course-intro">{text}</p>' for text in COURSE_INTRO.get(key, ()))


def soon_row(label):
    return f'<li><span class="unit-todo">{esc(label)}: coming soon</span></li>'


def explore_groups(here="", inside="", root="../"):
    """The FOOTER_EXPLORE links as <details> groups. The arguments are those of explore_card()."""
    groups = []
    for heading, links in FOOTER_EXPLORE:
        links = [(label, href) for label, href in links if href.split("/")[0] not in HIDDEN_COURSES - SOON_COURSES]
        links = [(label, href) for label, href in links   # a news section is linked only once it has a weekly page
                 if href.split("/")[0] not in NEWS_SECTIONS or href.split("/")[0] in LIVE_SECTIONS]
        rows = "".join(
            f'<li><span class="unit-current" aria-current="page">{esc(label)}</span></li>' if href == here
            else soon_row(label) if href.split("/")[0] in SOON_COURSES
            else f'<li><a href="{root}{href}">{esc(label)}</a></li>' for label, href in links)
        opened = " open" if any(href in (here, inside) for _, href in links) else ""
        groups.append(f'<details class="explore-group"{opened}><summary>{esc(heading)}</summary><ul class="unit-list">{rows}</ul></details>')
    return "\n".join(groups)


def explore_card(here="", inside="", root="../", sticky=False):
    """The "Explore the Site" card: the FOOTER_EXPLORE groups, each a <details> that opens and closes (js/main.js slides it and
    keeps one open at a time). here: the address of the page itself, shown but not linked. inside: the address of the section
    the page belongs to, still a link. The group that holds either one starts open. root: the path back to the site root.
    sticky: the card stays on screen on desktop."""
    sticky_class = " news-box--sticky" if sticky else ""
    return (f'<div class="unit-box news-box{sticky_class} explore-box">\n'
            '<h2 class="unit-box-title" id="explore-box-title">Explore the Site</h2>\n'
            + explore_groups(here, inside, root) + '\n</div>\n')


def more_courses_card(here):
    """The "More courses" card on a coding or office course home page: the courses in the same FOOTER_EXPLORE group (the course
    being viewed is shown but not linked). It scrolls away; the "Course sections" card under it is the sticky one."""
    page = f"{here}/index.html"
    links = next((links for _, links in FOOTER_EXPLORE if any(href == page for _, href in links)), [])
    if not links:
        return ""
    def rows(items):
        return "".join(
            f'<li><span class="unit-current" aria-current="page">{esc(label)}</span></li>' if href == page
            else soon_row(label) if here not in HIDDEN_COURSES and href.split("/")[0] in SOON_COURSES
            else f'<li><a href="../{href}">{esc(label)}</a></li>' for label, href in items)

    if here not in HIDDEN_COURSES:
        links = [(label, href) for label, href in links if href.split("/")[0] not in HIDDEN_COURSES - SOON_COURSES]
    addresses = dict((href, label) for label, href in links)
    groups = [(heading, [(addresses[f"{k}/index.html"], f"{k}/index.html") for k in keys if f"{k}/index.html" in addresses])
              for heading, keys, _ in SKILLS_GROUPS]
    if any(href == page for _, items in groups for _, href in items):
        # Computer Skills: the same open-and-close groups as the Explore the Site card; this course's group starts open.
        body = "\n".join(
            f'<details class="explore-group"{" open" if any(href == page for _, href in items) else ""}>'
            f'<summary>{esc(heading)}</summary><ul class="unit-list">{rows(items)}</ul></details>'
            for heading, items in groups if items)
    else:
        body = f'<ul class="unit-list">{rows(links)}</ul>'
    return ('<div class="unit-box news-box">\n<h2 class="unit-box-title" id="more-courses-title">More courses</h2>\n'
            f'{body}\n</div>\n')


def course_side(key):
    """Right-hand column beside a course landing page (KS3, IGCSE ICT, IGCSE CS): one sticky card, "Explore the Site"
    (the site links). Mark removed the Theory / Practical / Year cards on 19 Dec 2026. The course being viewed is shown but
    not linked."""
    card = explore_card(f"{key}/index.html", sticky=True)
    return f'<aside class="lesson-side page-side course-side" aria-label="Explore the site">\n{card}</aside>\n'


# Longer introduction on each course landing page (Mark, 19 Dec 2026), shown under the carousel and the one-line description.
# Each item is a paragraph of trusted HTML. Keep these true to what is built: units not built yet are said to be coming soon.
COURSE_INTRO = {
    "ks3-ict": (
        "Key Stage 3 covers Years 7 to 9, the first three years of secondary school. This is where students move from simply "
        "using computers to understanding how they work and what they can make with them. The course has three years with four "
        "units in each, so a class can work through one unit at a time.",
        "Year 7 starts with staying safe online, then moves on to spreadsheet modelling, desktop publishing and movie making. "
        "Year 8 covers web design, the history of computers, computer components and EV3 robotics. Year 9 finishes with blogging, "
        "a whodunit database, vlogging and advanced PowerPoint. The units are being added one at a time, so every unit is marked "
        "Coming soon for now. Each one will have short lessons with clear explanations and pictures that teachers can use in class "
        "and students can work through alone.",
        'Key Stage 3 is also a good warm-up for the next step. The skills carry straight over to <a href="../igcse-ict/index.html">'
        'IGCSE ICT</a> and <a href="../igcse-cs/index.html">IGCSE Computer Science</a>.',
    ),
    "igcse-ict": (
        "IGCSE ICT is the Cambridge 0417 course on Information and Communication Technology, usually taken in the last two years of "
        "secondary school. It has two sides. Theory is about how technology works and how it is used in the real world. Practical is "
        "about doing real jobs with software, such as managing files, editing pictures, building spreadsheets and databases, and "
        "making websites. The exam tests both, so this page keeps them in two sections.",
        "The ten theory units run from types of computers and input and output devices through storage, networks, the effects of "
        "using ICT, ICT applications, the systems life cycle, safety and security, audience and communication. Every lesson uses short "
        "sections, labelled diagrams and key words that are explained the first time they appear. Most units also have a one-page "
        "summary with a key words table and two sets of multiple choice questions, so students can check what they know. The eleven "
        "practical units are on the way and are marked Coming soon.",
    ),
    "igcse-cs": (
        "Cambridge IGCSE Computer Science (0478) teaches how computers work and how to write programs that solve problems. The course "
        "has two papers. Paper 1 is Computer Systems: how data is stored and sent, how hardware and software work, the internet, and "
        "new technologies such as automation. Paper 2 is Algorithms, Programming and Logic: planning a solution, writing code, "
        "databases and Boolean logic.",
        "The lessons follow the syllabus order, in plain English and with new diagrams. Data Representation is ready first. It starts "
        "with binary and hexadecimal, then moves on to how computers store text, sound and pictures, with interactive tables where you "
        "click to see the numbers change. The other units are marked Coming soon and will be added next. To practise for Paper 2, try "
        'the <a href="../python-course-2/index.html">Python Intermediate course</a>, where every program sits next to the Cambridge '
        "pseudocode.",
    ),
}


# Home page picture carousel (v316). One tuple per slide, in display order:
# (file in images/home/, width, height, alt text, caption shown in the top-right box, object-position for the crop).
# The pictures are cropped to a wide letterbox shape by CSS, so object-position says which part stays in view.
HOME_SLIDES = (
    ("carousel-1-keyboard.webp", 1600, 1067,
     "Close-up of a black laptop keyboard with blue backlit keys", "Resources for the technology subjects", "50% 50%"),
    ("carousel-2-computer-room.webp", 1600, 1066,
     "Students sitting at computers in a classroom while a teacher stands at the front", "Learn to apply practical skills", "50% 40%"),
    ("carousel-3-motherboard.webp", 1600, 1068,
     "Open processor socket on a computer motherboard, with the metal lever raised and the gold contact pins visible", "Discover how computers function", "45% 50%"),
    ("carousel-4-exam.webp", 1600, 1200,
     "Students sitting at desks in an exam room, one writing with a pen", "Sit and pass theory examinations", "50% 85%"),
    ("carousel-5-coding.webp", 1600, 1059,
     "Close-up of a laptop screen showing lines of code while a person types on the keyboard", "Coding tutorials", "50% 40%"),
)
CAROUSEL_ARROW = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false">'
                  '<path d="{d}" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" '
                  'stroke-linejoin="round"/></svg>')


def home_image_url(name):
    """images/home/<name>?v=<fingerprint>. The fingerprint changes when the picture changes, so a browser
    that cached the old picture under the same file name fetches the new one."""
    digest = hashlib.md5((ROOT / "images" / "home" / name).read_bytes()).hexdigest()[:8]
    return f"images/home/{name}?v={digest}"


def home_carousel(root=""):
    """The picture carousel under the home page intro. Without JavaScript it shows the first picture only;
    js/carousel.js adds the 5 second rotation, the arrows and the pause button."""
    total = len(HOME_SLIDES)
    slides = []
    for number, (file, width, height, alt, caption, position) in enumerate(HOME_SLIDES, start=1):
        first = number == 1
        small = file.replace(".webp", "-800.webp")  # phone-sized copy, chosen by the browser (srcset)
        loading = 'fetchpriority="high"' if first else 'loading="lazy"'  # the first picture is the one seen on load
        slides.append(
            f'<div class="carousel-slide{" is-active" if first else ""}" role="group" aria-roledescription="slide" '
            f'aria-label="{number} of {total}">'
            f'<img src="{root}{home_image_url(file)}" srcset="{root}{home_image_url(small)} 800w, {root}{home_image_url(file)} 1600w" '
            f'sizes="(max-width: 1100px) 100vw, 1170px" width="{width}" height="{height}" alt="{esc(alt)}" {loading} '
            f'decoding="async" style="object-position:{position}">'
            f'<p class="carousel-caption">{esc(caption)}</p></div>'
        )
    prev_icon = CAROUSEL_ARROW.format(d="M15 4 L7 12 L15 20")
    next_icon = CAROUSEL_ARROW.format(d="M9 4 L17 12 L9 20")
    return (
        '<section class="carousel" data-carousel aria-roledescription="carousel" aria-label="ComputeLounge subjects">'
        f'<div class="carousel-viewport" aria-live="off">{"".join(slides)}</div>'
        f'<button type="button" class="carousel-btn carousel-prev" aria-label="Previous picture">{prev_icon}</button>'
        f'<button type="button" class="carousel-btn carousel-next" aria-label="Next picture">{next_icon}</button>'
        '<button type="button" class="carousel-btn carousel-toggle" aria-label="Pause the slideshow">'
        '<svg class="icon-pause" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false">'
        '<path d="M8 5 V19 M16 5 V19" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/></svg>'
        '<svg class="icon-play" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false">'
        '<path d="M8 4.5 L19 12 L8 19.5 Z" fill="currentColor"/></svg></button>'
        f'<script src="{root}js/carousel.js?v={asset_version()}" defer></script>'
        '</section>'
    )


# ---------- Home page and landing pages (22 Dec 2026): css/landing.css ----------
def plural(n, word):
    return f"{n} {word}{'' if n == 1 else 's'}"


# Questions and answers at the foot of the home page (plain text, so they also read well to search engines).
HOME_FAQ = (
    ("Is Compute Lounge free to use?",
     "Yes, all of it. The lessons, tests, summaries, Python courses and tools are free, and you don't need an account to start."),
    ("Which exams do the lessons follow?",
     "The IGCSE lessons follow the Cambridge 0417 (ICT) and 0478 (Computer Science) syllabuses. Each unit lists the syllabus points it covers, so you can check you have not missed anything."),
    ("Can teachers use the resources in class?",
     "Yes, please do. Put a lesson on the projector, set a test as homework or use the Name Picker to choose who answers. Check the licence page before you copy or share anything, though."),
    ("Are my files safe when I use the tools?",
     "Yes. The tools run in your browser, so when you merge a PDF or run some code, the work stays on your own device. Nothing gets uploaded to a server."),
    ("Do I need to install anything to learn Python?",
     "Nope. Both Python courses and the Python Editor run in the browser, so a laptop, Chromebook or tablet is all you need."),
)


# Short lines for the course list on the home page (one sentence each).
HOME_COURSE_LINES = {
    "blocks-course": "Tap picture blocks to guide Tobbo the Penguin. Every instruction is spoken. Ages 4 to 5.",
    "blocks-course-2": "Bigger snowy maps with repeats, choices and counting. Ages 6 to 7.",
    "blocks-course-3": "Turn Tobbo left and right and steer across the ice, one step closer to typed code. Ages 8 to 9.",
    "blocks-course-4": "Make your own games with blocks, test them and play them. Ages 9 to 10.",
    "clackety-course": "Learn block programming from zero and build an animated show. Ages 10 and up.",
    "clackety-course-2": "Build a rocket game with a score, decisions and messages.",
    "clackety-course-3": "Build two games with lists, clones and your own blocks.",
    "logo-course": "Type simple commands, watch the turtle draw, and build up to stars and spirals.",
    "logo-course-2": "Algorithms, flowcharts, decisions and loops, for ages 10 to 14 and adults.",
    "html-course": "Build your own web pages from the first tag, with a live preview.",
    "css-course": "The HTML is ready for you. Add the colours, fonts, boxes and layout.",
    "html-course-2": "Tables, forms, page layout and a whole website that works on a phone.",
    "markdown-course": "Type plain text with a few small marks and see a neat page. No coding needed.",
    "js-course": "Learn to program in the console, then make web pages react to clicks.",
    "sql-course": "Ask a database real questions, from 40 games up to 100,000 orders.",
    "sql-course-2": "Group rows and join tables to answer bigger questions on 100,000 orders.",
    "sql-course-3": "Name the steps of a long query, and make a report that shows the quiet months too.",
    "php-course": "Write code that runs on a server and builds a web page. Ages 12 and up.",
    "php-course-2": "Join PHP to a database, so your pages can remember games, messages and people.",
    "python-course": "Start from nothing and learn by drawing with the Python turtle. Ages 12 and up.",
    "python-course-2": "Real projects, with Cambridge pseudocode beside every program.",
    "chatbot-course": "Know a little Python? Build a chatbot with its own rules, jokes and personality. Ages 12 and up.",
    "chatbot-course-2": "Finished Chatbots Basic? Give your bot better matching, longer conversations and a memory. Ages 12 and up.",
    "chatbot-course-3": "Finished Chatbots Intermediate? Give your bot a pretend AI brain, a memory for the chat and safety checks. Ages 12 and up.",
    "basic-course": "Learn the language of 1980s home computers and build a space shooter. Ages 12 and up.",
    "logic-course": "Join AND, OR and NOT gates, tap the switches and see the lamp light up. Ages 11 and up.",
    "logic-course-2": "Add NAND, NOR and XOR, and name six hidden gates. For GCSE and IGCSE Computer Science.",
    "flowchart-course": "Draw everyday jobs step by step, then watch your flowchart run. Ages 11 and up.",
    "flowchart-course-2": "Plan, draw and test algorithms, with structure diagrams and pseudocode. For IGCSE and GCSE.",
    "excel-course": "Never used a spreadsheet? Practise on the page, with instant checks.",
    "excel-igcse": "Models, lookups and CSV files, with tasks in the style of the exam.",
    "excel-advanced": "Several sheets, protection and grid formulas, for A-Level IT and adults.",
    "excel-expert": "Excel Tables and expert tools for people who use Excel at work.",
    "word-course": "New to Word? Type on a page like Word's, with instant checks.",
    "word-igcse": "House styles, columns and tables, with tasks in the style of the exam.",
    "word-advanced": "Mail merge, long documents, comments and forms, with tasks in the style of the exam.",
    "word-expert": "Compare, wildcards, themes, indexes, forms and macros for work.",
    "powerpoint-course": "New to PowerPoint? Make slides and run the show, with instant checks.",
    "powerpoint-igcse": "Text files, master slides and charts, with tasks in the style of the exam.",
    "powerpoint-advanced": "Templates, SmartArt, linked data, Morph and custom shows.",
    "powerpoint-expert": "Briefs, brand templates, data stories, triggers and VBA for work.",
    "access-course": "New to databases? Work in tables like Access has, with instant checks.",
    "access-igcse": "Import, search and report, with tasks in the style of the exam.",
    "access-advanced": "Design databases, write smarter queries and build menus.",
    "access-expert": "SQL, macros, VBA, and safe databases for a whole office.",
    "cad-course": "Design a phone stand and other objects in 3D, then get them ready for a 3D printer. Ages 11 and up.",
    "cad-course-2": "Make a pen block, a sign, a wall hook and a box with a lid that fits.",
    "cad-course-3": "Make a lantern, gears, a ball in a cage and a box with a working hinge.",
    "electronics-course": "Build battery circuits on a virtual bench, from a door alarm to a night light that fades. Ages 11 and up.",
    "cmd-course": "Type your first commands, move around folders and manage files.",
    "cmd-course-2": "Work on many files at once, search their words and check a PC and its network.",
    "cmd-course-3": "Write batch files with variables, loops and menus to do whole jobs.",
    "linux-course": "Type your first Linux commands, move around folders and manage files.",
    "linux-course-2": "Search files, join commands with pipes, set permissions and make backups.",
    "linux-course-3": "Look after services and networks, and write shell scripts that run by themselves.",
    "windows-course": "Use the desktop, files, settings and apps with confidence, and fix common problems.",
    "computer-course": "Never used a computer? Start here: the parts, setting up, the mouse, files, the internet and staying safe.",
    "computer-course-2": "Upgrade a PC safely, back up files, speed Windows up, secure your Wi-Fi, remove malware and fix faults.",
    "computer-course-3": "Use system tools, repair Windows by command, make USB start-up sticks, shrink videos and automate backups.",
    "ai-course": "Learn how AI works, write clear prompts and check the answers. Practise with a pretend AI. Ages 12 and up.",
    "data-course": "Clean, sort and chart real-looking data in a spreadsheet, and answer questions with it. Ages 13 and up.",
    "data-course-2": "Ask a database of 100,000 bike trips clear questions with SQL, then check your answers with statistics. Ages 13 and up.",
    "data-course-3": "Use Python and pandas to clean, explore and chart 100,000 bike trips, and test your ideas. Ages 13 and up.",
}
# The eight bars on the home page: the colours of the bars in the logo, spread over eight steps.
HOME_BIT_COLOURS = ("#ff4d4d", "#ff7b00", "#ffb000", "#ffe600", "#9bef2f", "#00f566", "#00f5b4", "#00f0ff")
HOME_BIT_START = 67   # the byte without JavaScript: 67 is C, for Compute Lounge (js/home-bits.js picks a random one on each load)


def home_bits():
    """The working byte in the home page hero. Each bar is a switch (js/home-bits.js); the numbers below follow the bars.
    Without JavaScript it shows the starting byte."""
    bars = ""
    for k, colour in enumerate(HOME_BIT_COLOURS):
        worth = 128 >> k
        on = bool(HOME_BIT_START & worth)
        bars += (f'<button type="button" class="bit" data-worth="{worth}" aria-pressed="{str(on).lower()}" aria-label="Bit worth {worth}" '
                 f'style="--bit:{colour};--k:{k}"><span class="bit-slot"><span class="bit-bar"></span></span>'
                 f'<span class="bit-digit" aria-hidden="true">{int(on)}</span><span class="bit-worth" aria-hidden="true">{worth}</span></button>')
    return ('<div class="bits" data-bits>'
            '<p class="bits-lead">Tap the bars. Each one is a bit, and eight bits make a byte.</p>'
            f'<div class="bits-row" role="group" aria-label="Eight bits you can switch on and off">{bars}</div>'
            '<dl class="bits-out" aria-live="polite">'
            f'<div><dt>Denary</dt><dd data-bits-den>{HOME_BIT_START}</dd></div>'
            f'<div><dt>Hexadecimal</dt><dd data-bits-hex>{HOME_BIT_START:02X}</dd></div>'
            f'<div><dt>Character</dt><dd data-bits-chr>{chr(HOME_BIT_START)}</dd></div></dl>'
            + ('' if "igcse-cs" in HIDDEN_COURSES else '<p class="bits-more"><a href="lessons/binary-and-denary.html">See how binary works</a></p>') + '</div>'
            f'<script src="js/home-bits.js?v={asset_version()}" defer></script>')


def home_photo_tile(href, slide, title, label, text, cls=""):
    """One school course on the home page: a photo from HOME_SLIDES under a slate shade, with the text on top of it."""
    file, width, height, alt, _, position = HOME_SLIDES[slide]
    small = file.replace(".webp", "-800.webp")
    return (f'<a class="photo-tile{" " + cls if cls else ""}" href="{href}">'
            f'<img src="{home_image_url(small)}" srcset="{home_image_url(small)} 800w, {home_image_url(file)} 1600w" '
            f'sizes="(max-width: 767px) 100vw, 720px" width="{width}" height="{height}" alt="{esc(alt)}" loading="lazy" decoding="async" '
            f'style="object-position:{position}">'
            f'<span class="photo-tile-body"><span class="photo-tile-title" role="heading" aria-level="3">{esc(title)}</span>'
            f'<span class="photo-tile-label">{esc(label)}</span><span class="photo-tile-text">{esc(text)}</span></span></a>')


def home_course_list(lesson_counts):
    """(coding, science, skills): the coding courses in the header menu's groups, its Computer Science courses, and the office courses."""
    groups = [(heading, [(key, label, icon) for key, label, _, icon in items]) for heading, items in course_groups() if heading != "Computer Science"]
    built = {card[0]: (card[0], card[1], card[3]) for card in python_courses()}
    science = [(sub, [built[k] for k in keys if k in built]) for sub, keys in dict(COURSE_SUBGROUPS)["Computer Science"]]
    science = [(sub, items) for sub, items in science if items]
    office = [(key, SKILLS_CARDS[key][0], SKILLS_CARDS[key][2]) for key, course in (("excel-course", EXCELCOURSE), ("excel-igcse", EXCELCOURSE2), ("excel-advanced", EXCELCOURSE3), ("excel-expert", EXCELCOURSE4), ("word-course", WORDCOURSE), ("word-igcse", WORDCOURSE2), ("word-advanced", WORDCOURSE3), ("word-expert", WORDCOURSE4), ("powerpoint-course", PPTCOURSE), ("powerpoint-igcse", PPTCOURSE2), ("powerpoint-advanced", PPTCOURSE3), ("powerpoint-expert", PPTCOURSE4), ("access-course", ACCESSCOURSE), ("access-igcse", ACCESSCOURSE2), ("access-advanced", ACCESSCOURSE3), ("access-expert", ACCESSCOURSE4), ("cad-course", CADCOURSE), ("cad-course-2", CADCOURSE2), ("cad-course-3", CADCOURSE3), ("electronics-course", ELECCOURSE), ("cmd-course", CMDCOURSE), ("cmd-course-2", CMDCOURSE2), ("cmd-course-3", CMDCOURSE3), ("linux-course", LINUXCOURSE), ("linux-course-2", LINUXCOURSE2), ("linux-course-3", LINUXCOURSE3), ("windows-course", WINCOURSE), ("computer-course", PCBCOURSE), ("computer-course-2", PCBCOURSE2), ("computer-course-3", PCBCOURSE3), ("ai-course", AICOURSE), ("data-course", DATACOURSE), ("data-course-2", DATACOURSE2), ("data-course-3", DATACOURSE3)) if course and key not in HIDDEN_COURSES]
    by_key = {row[0]: row for row in office}
    skills = [(program, [by_key[k] for k in keys if k in by_key]) for _, keys, program in SKILLS_GROUPS]
    skills = [(program, items) for program, items in skills if items]
    out = []   # one block per heading
    for heading, items in groups + science + skills:
        rows = "".join(
            f'<li><a class="course-row" href="{key}/index.html">'
            f'<svg class="lx-ico" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false"><path d="{icon}"/></svg>'
            f'<span class="course-row-name">{esc(label)}</span><span class="course-row-count">{esc(lesson_counts[key])}</span>'
            f'<span class="course-row-text">{esc(HOME_COURSE_LINES.get(key, ""))}</span></a></li>' for key, label, icon in items)
        out.append(f'<div class="course-group"><h3>{esc(heading)}</h3><ul>{rows}</ul></div>')
    wrap = lambda blocks: f'<div class="course-groups">{"".join(blocks[:2])}<div class="course-col">{"".join(blocks[2:])}</div></div>'
    cut = len(groups) + len(science)
    return wrap(out[:len(groups)]), wrap(out[len(groups):cut]) if science else "", wrap(out[cut:]) if skills else ""


def home_content(lessons=(), news=()):
    """Home page (22 Dec 2026): a hero with a working byte, the school courses as photo tiles, every other course as a list,
    popular tools, the newest news and articles, who the site is for, how lessons are made, about, questions and a last call to action.
    Styles: css/landing.css. The numbers are counted from the site data on every build."""
    built = [i for i in lessons if i.get("migrated") and not i.get("is_test") and not i.get("is_summary")]
    by_course = {key: sum(1 for i in built if i["course_key"] == key) for key in CATEGORIES}
    tests = sum(1 for i in lessons if i.get("migrated") and i.get("is_test"))
    summaries = sum(1 for i in lessons if i.get("migrated") and i.get("is_summary"))
    stepped = {"python-course": PYCOURSE, "python-course-2": PYCOURSE2, "chatbot-course": CHATCOURSE, "chatbot-course-2": CHATCOURSE2, "chatbot-course-3": CHATCOURSE3, "html-course": HTMLCOURSE, "css-course": CSSCOURSE,
               "html-course-2": HTMLCOURSE2, "markdown-course": MDCOURSE, "js-course": JSCOURSE, "sql-course": SQLCOURSE, "sql-course-2": SQLCOURSE2, "sql-course-3": SQLCOURSE3, "php-course": PHPCOURSE, "php-course-2": PHPCOURSE2, "logo-course": LOGOCOURSE,
               "logo-course-2": LOGOCOURSE2, "logic-course": LOGICCOURSE, "logic-course-2": LOGICCOURSE2, "flowchart-course": FLOWCOURSE, "flowchart-course-2": FLOWCOURSE2, "basic-course": BASICCOURSE, "excel-course": EXCELCOURSE, "excel-igcse": EXCELCOURSE2, "excel-advanced": EXCELCOURSE3, "excel-expert": EXCELCOURSE4, "word-course": WORDCOURSE, "word-igcse": WORDCOURSE2, "word-advanced": WORDCOURSE3, "word-expert": WORDCOURSE4, "powerpoint-course": PPTCOURSE, "powerpoint-igcse": PPTCOURSE2, "powerpoint-advanced": PPTCOURSE3, "powerpoint-expert": PPTCOURSE4, "access-course": ACCESSCOURSE, "access-igcse": ACCESSCOURSE2, "access-advanced": ACCESSCOURSE3, "access-expert": ACCESSCOURSE4, "cad-course": CADCOURSE, "cad-course-2": CADCOURSE2, "cad-course-3": CADCOURSE3, "electronics-course": ELECCOURSE, "clackety-course": CLACKCOURSE, "clackety-course-2": CLACKCOURSE2, "clackety-course-3": CLACKCOURSE3, "data-course": DATACOURSE, "data-course-2": DATACOURSE2, "data-course-3": DATACOURSE3, "cmd-course": CMDCOURSE, "cmd-course-2": CMDCOURSE2, "cmd-course-3": CMDCOURSE3, "linux-course": LINUXCOURSE, "linux-course-2": LINUXCOURSE2, "linux-course-3": LINUXCOURSE3, "windows-course": WINCOURSE, "computer-course": PCBCOURSE, "computer-course-2": PCBCOURSE2, "computer-course-3": PCBCOURSE3, "ai-course": AICOURSE}
    puzzles = {"blocks-course": BLOCKSCOURSE, "blocks-course-2": BLOCKSCOURSE2, "blocks-course-3": BLOCKSCOURSE3, "blocks-course-4": BLOCKSCOURSE4}
    count = {key: sum(len(s.get("lessons", [])) for s in course.get("sections", [])) for key, course in stepped.items() if course}
    labels = {key: plural(n, "lesson") if n else "Coming soon" for key, n in count.items()}
    labels.update({key: plural(sum(len(s["puzzles"]) for s in course["sections"]), "puzzle") for key, course in puzzles.items() if course})
    lesson_total = sum(by_course[k] for k in SHOWN_COURSES) + sum(n for key, n in count.items() if key not in HIDDEN_COURSES)   # only what visitors can see
    course_total = len(SHOWN_COURSES) + sum(key not in HIDDEN_COURSES for key in labels)
    tool_count = len(TOOLS)
    course_label = lambda n: plural(n, "lesson") if n else "Coming soon"

    hero = (
        '<section class="lx-band home-hero" aria-labelledby="home-title"><div class="lx-in home-hero-grid"><div>'
        '<h1 id="home-title">Learn ICT, Computer Science and coding, one clear lesson at a time</h1>'
        '<p class="lx-lead">Free lessons for Cambridge IGCSE ICT, Computer Science courses on logic gates and flowcharts, '
        'and coding courses for ages 4 to adult. '
        'Every unit has diagrams, a short summary and a quick test.</p>'
        '<div class="lx-cta"><a class="lx-btn lx-btn--main" href="igcse-ict/index.html">Start IGCSE ICT</a>'
        + ('' if "igcse-cs" in HIDDEN_COURSES else '<a class="lx-btn" href="igcse-cs/index.html">Start Computer Science</a>') + '</div>'
        f'<p class="home-count"><strong>{lesson_total}</strong> lessons, <strong>{course_total}</strong> courses, <strong>{tool_count}</strong> tools '
        f'and <strong>{tests}</strong> unit tests. All free, with no account.</p></div>{home_bits()}</div></section>')

    school = (
        home_photo_tile("igcse-ict/index.html", 1, "IGCSE ICT", course_label(by_course["igcse-ict"]),
                        "All ten theory units of the Cambridge 0417 syllabus, from types of computers right through to networks and online safety.", "photo-tile--wide")
        + ('' if "igcse-cs" in HIDDEN_COURSES else
           home_photo_tile("igcse-cs/index.html", 2, "IGCSE Computer Science", course_label(by_course["igcse-cs"]),
                           "Binary and hexadecimal, then how computers store text, sound and pictures, with interactive tables to click."))
        + home_photo_tile("ks3-ict/index.html", 0, "Key Stage 3 ICT", course_label(by_course["ks3-ict"]),
                          "Years 7 to 9 projects such as spreadsheet modelling, web design and databases.")
        + home_photo_tile("igcse-ict/index.html", 3, "Revision and unit tests", f"{plural(tests, 'test')}, {summaries} summaries",
                          "A one-page summary and two sets of questions for each IGCSE ICT unit. You see your score straight away.", "photo-tile--wide"))

    by_id = {t["id"]: t for t in TOOLS}
    popular = [by_id[i] for i in ("python-editor", "number-base-converter", "merge-pdf", "logic-gate-simulator",
                                  "truth-table", "name-picker", "html-css-js-editor", "colour-converter") if i in by_id]
    tool_html = "".join(
        f'<a class="tool-link" href="tools/{t["id"]}.html">'
        + (f'<svg class="lx-ico" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false"><path d="{TOOL_ICONS[t["id"]]}"/></svg>' if t["id"] in TOOL_ICONS else "")
        + f'<span>{esc(t["title"])}</span></a>' for t in popular)

    audiences = (
        ("For students",
         "Go at your own pace. Each lesson is split into short sections with clear headings and key words. When you finish, try the unit test. It shows you exactly which bits to go over again.",
         ("Lessons follow the syllabus order", "Instant feedback on every test", "Works on phones, tablets and laptops")),
        ("For teachers",
         "Show a lesson on the projector, set a unit test as homework, or let the Past Paper Question Builder pull out the questions that match a topic, then print them as one paper.",
         ("Ready-made lessons and tests", "Name Picker for classroom questions", "Booklet and PDF tools for printing")),
        ("For parents and self-learners",
         "Maybe you are helping a child with homework, or you want to learn to code yourself. The beginner courses assume no prior knowledge, and each new idea gets a picture and a small task.",
         ("No account or sign-up needed", "Plain English, key terms explained", "Code runs in the browser")),
    )
    audience_html = "".join(
        f'<div class="aud"><h3>{esc(title)}</h3><p>{esc(text)}</p><ul>' + "".join(f'<li>{esc(p)}</li>' for p in points) + '</ul></div>'
        for title, text, points in audiences)
    method = (
        ("Built around the syllabus", "The IGCSE lessons start from the Cambridge syllabus, so they cover what the exam asks for. If a topic is not on the syllabus, it is not in the lesson."),
        ("Written in plain English", "Short sentences and everyday words. Key terms get a quick explanation the first time they show up."),
        ("Explained with pictures", "Most topics have a labelled diagram drawn for the site. Seeing how a network or a circuit fits together makes it far easier to remember."),
        ("Checked and updated", "Numbers, dates and product details get checked against current sources. When technology changes, pages are updated."),
    )
    method_html = "".join(f'<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in method)
    faq_html = "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in HOME_FAQ)

    coding, science, skills = home_course_list(labels)
    if science:
        science = ('<section class="lx-sec" aria-labelledby="home-science"><div class="lx-in"><div class="lx-head"><h2 id="home-science">Think Like a Computer</h2>'
                   '<p>Logic gates and flowcharts: the thinking behind Computer Science, with diagrams you can try out.</p></div>'
                   f'{science}</div></section>')
    if skills:
        skills = ('<section class="lx-sec lx-sec--paper" aria-labelledby="home-skills"><div class="lx-in"><div class="lx-head"><h2 id="home-skills">Computer Skills</h2>'
                  '<p>Excel, Word, PowerPoint and Access, step by step, for school, work and home.</p></div>'
                  f'{skills}</div></section>')

    return (
        f'<div class="lx lx-home">{hero}'
        '<section class="lx-sec" aria-labelledby="home-lessons"><div class="lx-in"><div class="lx-head"><h2 id="home-lessons">School lessons, Key Stage 3 to IGCSE</h2>'
        '<p>Every course is split into units, and every unit into short lessons you can get through in one sitting.</p></div>'
        f'<div class="photo-tiles">{school}</div></div></section>'
        '<section class="lx-sec lx-sec--paper" aria-labelledby="home-coding"><div class="lx-in"><div class="lx-head"><h2 id="home-coding">Learn to code, step by step</h2>'
        '<p>Picture blocks and Logo are the gentlest start, HTML builds web pages, and Python leads towards IGCSE Computer Science. Every course runs in your browser.</p></div>'
        f'{coding}</div></section>{science}{skills}'
        '<section class="lx-sec lx-sec--tint" aria-labelledby="home-tools"><div class="lx-in home-tools"><div class="lx-head"><h2 id="home-tools">Free online tools</h2>'
        '<p>Merge or split a PDF, convert between binary and hexadecimal, try out some Python, or pick a name out of a hat in class. It all runs in your browser, so your files stay with you.</p>'
        f'<a class="lx-btn lx-btn--solid" href="tools/index.html">See all {tool_count} tools</a></div><div class="tool-links">{tool_html}</div></div></section>'
        '<section class="lx-sec lx-sec--paper" aria-labelledby="home-latest"><div class="lx-in"><div class="lx-head"><h2 id="home-latest">New on Compute Lounge</h2>'
        '<p>Weekly tech, AI and gaming news, and longer stories about how computers and video games began.</p></div>'
        f'{home_latest(news)}</div></section>'
        '<section class="lx-sec" aria-labelledby="home-who"><div class="lx-in"><div class="lx-head"><h2 id="home-who">Built for the classroom, useful at home</h2></div>'
        f'<div class="auds">{audience_html}</div></div></section>'
        '<section class="lx-sec lx-sec--paper" aria-labelledby="home-about"><div class="lx-in home-about"><div class="home-about-text"><h2 id="home-about">What Compute Lounge offers</h2>'
        '<p>Free lessons for IGCSE ICT and Computer Science, coding courses from picture blocks to Python, computer skills courses, unit tests, summaries and online tools. There is also weekly tech, AI and gaming news, and articles on the history of computers and video games.</p>'
        '<p>The aim is to help people understand computing rather than just cram for it. Corrections and suggestions are welcome.</p>'
        '<p class="home-about-links"><a class="lx-text" href="about.html">About Compute Lounge</a><a class="lx-text" href="contact.html">Contact us</a></p></div>'
        f'<div class="method">{method_html}</div></div></section>'
        f'<section class="lx-sec" aria-labelledby="home-faq"><div class="lx-in home-faq"><h2 id="home-faq">Common questions</h2><div>{faq_html}</div></div></section>'
        '<section class="lx-band home-final" aria-labelledby="home-final"><div class="lx-in"><h2 id="home-final">Pick a course and open the first lesson</h2>'
        '<div class="lx-cta"><a class="lx-btn lx-btn--main" href="igcse-ict/index.html">IGCSE ICT</a>'
        + ('' if "igcse-cs" in HIDDEN_COURSES else '<a class="lx-btn" href="igcse-cs/index.html">IGCSE Computer Science</a>') +
        '<a class="lx-btn" href="python-course/index.html">Python Basic</a></div></div></section></div>'
    )


def home_latest(news):
    """Home page: the newest article of the Blog as the lead story, then the newest week of each news section and the newest
    article of the other blog categories, then a link to each section."""
    posts = BLOG["posts"]
    side = []
    for key, items in news:
        if items:
            image, alt = news_photo(items[0]) or (NEWS_SECTIONS[key]["image"], NEWS_SECTIONS[key]["image_alt"])
            side.append(story_card(f'{key}/{items[0]["id"]}.html', image, alt, items[0]["title"], "", items[0]["summary"], kind="row"))
    seen = {posts[0]["category"]} if posts else set()
    for p in posts[1:]:
        if p["category"] not in seen:
            seen.add(p["category"])
            side.append(story_card(blog_url(p), p["image"], p["image_alt"], p["title"], blog_label(p), p["summary"], kind="row"))
    lead = story_card(blog_url(posts[0]), posts[0]["image"], posts[0]["image_alt"], posts[0]["title"], blog_label(posts[0]), posts[0]["summary"], kind="lead") if posts else ""
    links = [(f"{key}/index.html", NEWS_SECTIONS[key]["label"], "Every week") for key, items in news if items]
    for key, category in BLOG_CATEGORIES.items():
        if key in series_only():
            continue
        n = landing_count(key)
        if n:
            landing = key == VGA_LANDING["category"]
            links.append((vga_landing_url("") if landing else f"blog/{key}/index.html", VGA_LANDING["label"] if landing else category["label"], plural(n, "article")))
    links += [(timeline_url(tl), tl["title"], plural(len(tl["entries"]), "development")) for tl in live_timelines()]
    links += [(f"{GAME_VAULT_DIR}/index.html", GAME_VAULT_NAME, plural(len(GAMES), "game") + " to play")] if GAMES else []
    rows = "".join(f'<a class="section-link" href="{href}"><span>{esc(name)}</span><small>{esc(note)}</small></a>' for href, name, note in links)
    return f'<div class="stories stories--home">{lead}<div class="stories-side">{"".join(side)}</div></div><div class="section-links">{rows}</div>'


def news_photo(item):
    """(image path from the site root, alt text) of the first photo on a weekly news page, or None if it only has drawings."""
    m = re.search(r'<img[^>]*src="\{\{root\}\}(images/[^"]+\.webp)"[^>]*>', item["body"])
    if not m:
        return None
    alt = re.search(r'alt="([^"]*)"', m.group(0))
    return m.group(1), html.unescape(alt.group(1)) if alt else ""


def parent_label(key):
    """The landing page an article belongs to: both game series count as Video Game Articles (Mark, 22 Dec 2026)."""
    return VGA_LANDING["label"] if key in VGA_SERIES else BLOG_CATEGORIES[key]["label"]


def landing_count(key):
    """Articles under one landing page (Video Game Articles counts every series)."""
    keys = VGA_SERIES if key == VGA_LANDING["category"] else (key,)
    return sum(1 for p in BLOG["posts"] if p["category"] in keys)


def blog_label(post):
    return f'{parent_label(post["category"])}, {post["minutes"]} min read'


def keep_hyphens(text):
    """Keeps a short hyphenated word such as Best-Selling on one line in a heading."""
    return re.sub(r"\b[A-Za-z0-9]{2,8}-[A-Za-z]{2,8}\b", r'<span class="lx-nb">\g<0></span>', text)


# Grid cards: the category (or date) and the reading time on a line each, with a colour for each blog category.
CARD_META = re.compile(r"^(.*), (\d+ min read)$")
CARD_CATEGORY_CLASS = {"Computing History": "cat cat--computing", "Gaming History": "cat cat--gaming", "Video Game Articles": "cat cat--top10"}


def card_meta(meta):
    match = CARD_META.match(meta)
    if not match:
        return f'<p class="story-meta">{esc(meta)}</p>'
    first, minutes = match.groups()
    name = f' class="{CARD_CATEGORY_CLASS[first]}"' if first in CARD_CATEGORY_CLASS else ""
    return f'<p class="story-meta"><span{name}>{esc(first)}</span><span>{minutes}</span></p>'


def story_card(href, image, alt, title, meta, text, root="", kind="card", level=3, day=None):
    """One news week or article: photo, title, one line of details, summary. The whole card is the link.
    kind: "card" (grid), "lead" (large, photo beside the text) or "row" (small photo on the left).
    A week with no photo shows its date on a slate tile instead (day)."""
    picture = (f'<img src="{root}{image}" alt="{esc(alt)}" width="1200" height="900" loading="lazy" decoding="async">' if image else
               f'<span class="story-day" aria-hidden="true"><b>{day.day}</b>{day.strftime("%B")}</span>')
    short, tip = title, ""
    if kind == "card":   # two lines in the grid: the long endings go, the full title stays as a tooltip
        short = re.sub(r" of All Time$| \(US Sales\)$| in the USA$", "", title)
        tip = f' title="{esc(title)}"'
    details = card_meta(meta) if meta else ""
    return (f'<article class="story story--{kind}"><div class="story-pic">{picture}</div><div class="story-body">'
            f'<h{level} class="story-title"><a href="{href}"{tip}>{keep_hyphens(esc(short))}</a></h{level}>'
            + details + f'<p class="story-text">{esc(text)}</p></div></article>')


def landing_band(crumb, title, intro, image="", alt="", caption="", root="../", extra="", whole=False):
    """The top of a section landing page: a full-width slate band with the breadcrumb, title and introduction, and the section's photo
    cut to the slant of the logo bars. whole=True is for a product photo on a white background: it is shown complete, not cropped. `intro`, `caption` and `extra` are our own HTML."""
    figure = (f'<figure class="lx-hero-pic{" lx-hero-pic--whole" if whole else ""}"><img src="{root}{image}" alt="{esc(alt)}" width="1200" height="900" fetchpriority="high">' +
              (f'<figcaption>{caption}</figcaption>' if caption else "") + '</figure>') if image else ""
    return (f'<section class="lx-band lx-hero{"" if image else " lx-hero--plain"}"><div class="lx-in lx-hero-grid"><div class="lx-hero-text"><p class="breadcrumb lesson-crumb">{crumb}</p>'
            f'<h1>{esc(title)}</h1><p class="lx-lead">{intro}</p>{extra}</div>{figure}</div></section>')


def landing_page(crumb, top, sections, side, pager="", side_class=""):
    """A whole landing page: the band and tabs, then the same two columns as a lesson page: one white card per section and a bottom
    card on the left, the sticky side card on the right (desktop). The bottom breadcrumb is in the bottom card on desktop and
    under the page on phones and tablets, as on lesson pages."""
    return (f'<div class="lx lx-top">{top}</div>\n<div class="lesson-layout{side_class}">\n<div class="lx lx-main">{sections}'
            f'<div class="lx-foot{"" if pager else " lx-foot--crumb"}">{pager}<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p></div></div>\n{side}</div>\n'
            f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>')


def landing_tabs(items, label):
    """The section links under the band on phones and tablets, in rows that wrap: (href, name, count, is current).
    Hidden from 1024px, where the side card holds the same links."""
    rows = "".join(f'<a class="lx-tab" href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if here else ""}>{esc(name)}'
                   + (f' <span class="lx-tab-n">{n}</span>' if n else "") + '</a>' for href, name, n, here in items)
    return f'<nav class="lx-tabs" aria-label="{label}"><div class="lx-in">{rows}</div></nav>'


def blog_tabs(current=None, prefix=""):
    """Tabs for the Blog pages: all articles, each category and each timeline, with the number of pages in each."""
    items = [(f"{prefix}index.html", "All articles", len(BLOG["posts"]), current is None)]
    for key, category in BLOG_CATEGORIES.items():
        if key in series_only():
            continue
        landing = key == VGA_LANDING["category"]
        items.append((f'{prefix}{VGA_LANDING["slug"] if landing else key}/index.html', VGA_LANDING["label"] if landing else category["label"],
                      landing_count(key), current in ((*VGA_SERIES, VGA_LANDING["slug"]) if landing else (key,))))
    items += [(f'{prefix}{tl["slug"]}/index.html', tl["title"], len(tl["entries"]), current == tl["slug"]) for tl in live_timelines()]
    return landing_tabs(items, "Blog sections")


PHONE_VISIBLE = 6   # cards shown on phones before "Show more" (the same number is in css/landing.css, .stories--fold)
LIST_SPLIT_AT = 36        # a longer list is split: the Blog into pages, news by year
LIST_PAGE_SIZE = 24      # cards on each of those pages


def story_grid(cards, visible, more, less):
    """A grid of story cards with a "Show more" button: after `visible` cards, or PHONE_VISIBLE on phones.
    Every card is in the page; js/main.js hides the extra ones, so without JavaScript they all show."""
    out = f'<div class="stories stories--grid">{"".join(cards)}</div>'
    if len(cards) > PHONE_VISIBLE:
        only = " lx-more-btn--phone" if len(cards) <= visible else ""
        out += f'<button type="button" class="lx-more-btn{only}" aria-expanded="false" data-more="{more}" data-less="{less}" hidden>{more}</button>'
    return out


def page_links(links, label):
    """The row of links under a split list: (href, text, is current)."""
    out = "".join(f'<a href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if here else ""}>{text}</a>' for href, text, here in links)
    return f'<nav class="lx-pages" aria-label="{label}">{out}</nav>'


def blog_page_count(posts, lead=True):
    """How many pages a Blog list needs: 1 until it passes LIST_SPLIT_AT cards."""
    n = len(posts) - (1 if lead else 0)
    return -(-n // LIST_PAGE_SIZE) if n > LIST_SPLIT_AT else 1


def with_breadcrumbs(title, body):
    """Home / page name above and below a footer page, in the same style as the course pages."""
    crumb = f'<a href="index.html">Home</a> / <span aria-current="page">{esc(title)}</span>'
    return (f'<p class="breadcrumb breadcrumb--top">{crumb}</p>\n{body}\n'
            f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>')


def static_card(title, inner, side):
    """Footer page (About, Contact, Privacy, Licence, Terms, Site map): the top and bottom breadcrumbs sit
    inside the white lesson card, as the bottom breadcrumb does on course pages. `side` is the links column."""
    crumb = f'<a href="index.html">Home</a> / <span aria-current="page">{esc(title)}</span>'
    return ('<div class="lesson-layout">\n<article class="lesson">\n<section class="lesson-card">\n'
            f'<p class="breadcrumb breadcrumb--top">{crumb}</p>\n{inner}\n'
            f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>\n'
            '</section>\n</article>\n' + side + '</div>')


# The Game Vault section (see the Game Vault block further down). The name, address and introduction are set here, so renaming the section means changing this one place.
GAME_VAULT_NAME = "Game Vault"
GAME_VAULT_DIR = "games"          # folder of the section on the site: games/index.html, games/<id>.html
GAME_VAULT_INTRO = ("A home for classic open source games, kept playable in your browser. Each game page explains the story, "
                    "how to win, who made it and when, and then the game itself runs right underneath.")
GAMES_DIR = ROOT / "content" / "games"
GAMES = []   # filled by main() from content/games/games.json: [{"id", "title", "blurb", "summary", "description", "body", ...}]


# Links in the "Explore the Site" card, in collapsible groups (paths from the site root). Add a new course or section here.
FOOTER_EXPLORE = [
    ("School Lessons", [
        ("KS3 ICT", "ks3-ict/index.html"),
        ("IGCSE ICT", "igcse-ict/index.html"),
        ("IGCSE Computer Science", "igcse-cs/index.html"),
    ]),
    ("Starter Coding", [
        ("Code with Tobbo", "blocks-course/index.html"),
        ("Tobbo's Coding Quest", "blocks-course-2/index.html"),
        ("Tobbo's Polar Expedition", "blocks-course-3/index.html"),
        ("Tobbo's Game Workshop", "blocks-course-4/index.html"),
        ("Clackety Basic", "clackety-course/index.html"),
        ("Clackety Intermediate", "clackety-course-2/index.html"),
        ("Clackety Advanced", "clackety-course-3/index.html"),
        ("Logo Basic", "logo-course/index.html"),
        ("Logo Intermediate", "logo-course-2/index.html"),
    ]),
    ("Web Coding", [
        ("HTML Basic", "html-course/index.html"),
        ("CSS Basic", "css-course/index.html"),
        ("HTML and CSS Advanced", "html-course-2/index.html"),
        ("Markdown Basic", "markdown-course/index.html"),
        ("JavaScript Basic", "js-course/index.html"),
        ("SQL Basic", "sql-course/index.html"),
        ("SQL Intermediate", "sql-course-2/index.html"),
        ("SQL Advanced", "sql-course-3/index.html"),
        ("PHP Basic", "php-course/index.html"),
        ("PHP and SQL", "php-course-2/index.html"),
    ]),
    ("Programming and Logic", [
        ("Python Basic", "python-course/index.html"),
        ("Python Intermediate", "python-course-2/index.html"),
        ("Chatbots Basic", "chatbot-course/index.html"),
        ("Chatbots Intermediate", "chatbot-course-2/index.html"),
        ("Chatbots Advanced", "chatbot-course-3/index.html"),
        ("Code Like It's 1982", "basic-course/index.html"),
        ("Logic Gates Basic", "logic-course/index.html"),
        ("Logic Gates Advanced", "logic-course-2/index.html"),
        ("Flowcharts Basic", "flowchart-course/index.html"),
        ("Flowcharts Advanced", "flowchart-course-2/index.html"),
    ]),
    ("Computer Skills", [
        ("Excel Basic", "excel-course/index.html"),
        ("Excel for IGCSE ICT", "excel-igcse/index.html"),
        ("Excel Advanced", "excel-advanced/index.html"),
        ("Excel Expert", "excel-expert/index.html"),
        ("Word Basic", "word-course/index.html"),
        ("Word for IGCSE ICT", "word-igcse/index.html"),
        ("Word for A-Level IT", "word-advanced/index.html"),
        ("Word Expert", "word-expert/index.html"),
        ("PowerPoint Basic", "powerpoint-course/index.html"),
        ("PowerPoint for IGCSE ICT", "powerpoint-igcse/index.html"),
        ("PowerPoint Advanced", "powerpoint-advanced/index.html"),
        ("PowerPoint Expert", "powerpoint-expert/index.html"),
        ("Access Basic", "access-course/index.html"),
        ("Access for IGCSE ICT", "access-igcse/index.html"),
        ("Access Advanced", "access-advanced/index.html"),
        ("Access Expert", "access-expert/index.html"),
        ("Data Analysis Basic", "data-course/index.html"),
        ("Data Analysis Intermediate", "data-course-2/index.html"),
        ("Data Analysis Advanced", "data-course-3/index.html"),
        ("3D Design Basic", "cad-course/index.html"),
        ("3D Design Intermediate", "cad-course-2/index.html"),
        ("3D Design Advanced", "cad-course-3/index.html"),
        ("Electronics Basic", "electronics-course/index.html"),
        ("Computer Essentials Basic", "computer-course/index.html"),
        ("Computer Essentials Intermediate", "computer-course-2/index.html"),
        ("Computer Essentials Advanced", "computer-course-3/index.html"),
        ("Windows 11", "windows-course/index.html"),
        ("Command Prompt Basic", "cmd-course/index.html"),
        ("Command Prompt Intermediate", "cmd-course-2/index.html"),
        ("Command Prompt Advanced", "cmd-course-3/index.html"),
        ("Linux Basic", "linux-course/index.html"),
        ("Linux Intermediate", "linux-course-2/index.html"),
        ("Linux Advanced", "linux-course-3/index.html"),
        ("Artificial Intelligence", "ai-course/index.html"),
    ]),
    ("News and Blog", [
        ("Tech News", "news/index.html"),
        ("AI News", "ai-news/index.html"),
        ("Gaming News", "gaming/index.html"),
        ("Blog", "blog/index.html"),
    ]),
    ("Tools and Games", [
        ("Tools", "tools/index.html"),
        (GAME_VAULT_NAME, f"{GAME_VAULT_DIR}/index.html"),
        ("PDF Guides", "guides/index.html"),
    ]),
]


def jump_card(anchors):
    """The "Jump to" card on the site map: the FOOTER_EXPLORE groups again, but each link goes to that course or section in the
    list on this page. anchors: the folders that have a place in the list (id "map-<folder>"); any other link is left out."""
    groups = []
    for heading, links in FOOTER_EXPLORE:
        rows = "".join(f'<li><a href="#map-{href.split("/")[0]}">{esc(label)}</a></li>'
                       for label, href in links if href.split("/")[0] in anchors)
        if rows:
            groups.append(f'<details class="explore-group"{"" if groups else " open"}><summary>{esc(heading)}</summary>'
                          f'<ul class="unit-list">{rows}</ul></details>')
    return ('<div class="unit-box news-box news-box--sticky jump-box">\n'
            '<h2 class="unit-box-title" id="jump-box-title">Jump to</h2>\n' + "\n".join(groups) + '\n</div>\n')


def static_side(current_slug, jump=""):
    """Right-hand column beside a footer page: the footer pages (current one not linked) and the main sections.
    jump: the site map's "Jump to" card. It is then the sticky card, and the footer pages card above it scrolls away."""
    rows = "".join(
        f'<li><span class="unit-current" aria-current="page">{esc(title)}</span></li>' if slug == current_slug
        else f'<li><a href="{slug}.html">{esc(title)}</a></li>'
        for slug, title, _ in PAGES) + '<li><a href="sitemap.html">Site map</a></li>'
    return (f'<aside class="lesson-side page-side {"map-side" if jump else "static-side"}" aria-label="Page menus">\n'
            '<div class="unit-box news-box">\n<h2 class="unit-box-title" id="page-box-title">Compute Lounge</h2>\n'
            f'<ul class="unit-list">{rows}</ul>\n</div>\n{jump}{explore_card(root="")}</aside>\n')


CREDIT_HEADING = re.compile(r'<h2 class="section-title"(?: id="([^"]+)")?>IGCSE ICT Unit (\d+): ')


def credit_units():
    """Split pages/image-credits.html into units, so it stays the one place where credits are added.

    Returns (intro, {unit number: sections html}, {lesson id: unit number})."""
    text = (ROOT / "pages" / "image-credits.html").read_text(encoding="utf-8")
    parts = re.split(r'(?=<h2 class="section-title")', text)
    intro, units, lessons = parts[0], {}, {}
    for part in parts[1:]:
        found = CREDIT_HEADING.match(part)
        if not found:   # a heading that belongs to no ICT unit stays on the main page
            intro += part
            continue
        number = int(found.group(2))
        units[number] = units.get(number, "") + part
        if found.group(1):
            lessons[found.group(1)] = number
    return intro, dict(sorted(units.items())), lessons


def credit_page_name(number):
    return f"image-credits-unit-{number}"


def credit_unit_names():
    """{unit number: unit title}, taken from the lessons listed under each unit's credits."""
    titles = {item["id"]: item["unit_title"]
              for item in json.loads((ROOT / "content" / "lessons" / "lessons.json").read_text(encoding="utf-8"))}
    _, _, lessons = credit_units()
    return {number: titles[lesson] for lesson, number in lessons.items() if lesson in titles}


def credit_index(names):
    """The main credits page: a plain bulleted list of links to each unit's page."""
    rows = "".join(f'<li><a href="{credit_page_name(n)}.html">Unit {n}: {esc(names[n])}</a></li>' for n in names)
    return f'<ul>{rows}</ul>\n'


def credit_menu(names, current):
    """One row: a previous button, the unit links, a next button. Same look and scrolling row as the
    web guide menu (.sg-menu in css/guides.css, js/guides.js)."""
    numbers = list(names)
    at = numbers.index(current)
    start = max(0, min(at - 1, len(numbers) - 3))
    near = numbers[start:start + 3]

    def arrow(index, sign, word):
        if 0 <= index < len(numbers):
            n = numbers[index]
            return (f'<a class="credit-arrow" href="{credit_page_name(n)}.html" '
                    f'aria-label="{word} unit: Unit {n}, {esc(names[n])}">{sign}</a>')
        return f'<span class="credit-arrow is-off" aria-hidden="true">{sign}</span>'

    rows = ""
    for n in numbers:
        far = "" if n in near else ' class="is-far"'
        label = f"Unit {n}"
        rows += (f'<li{far}><span aria-current="page">{label}</span></li>' if n == current
                 else f'<li{far}><a href="{credit_page_name(n)}.html" title="{esc(names[n])}">{label}</a></li>')
    return ('<nav class="credit-units sg-menu" aria-label="Image credits by unit"><div class="credit-row">'
            f'{arrow(at - 1, "&lt;", "Previous")}<ul>{rows}</ul>{arrow(at + 1, "&gt;", "Next")}</div>'
            '<p><a href="image-credits.html">All units</a></p></nav>\n')


def credit_links(text):
    """Point each lesson's "Image credits" link at its section on the unit's page."""
    lessons = credit_units()[2]
    return re.sub(r'image-credits\.html#([\w-]+)',
                  lambda m: f"{credit_page_name(lessons[m[1]])}.html#{m[1]}" if m[1] in lessons else m[0], text)


def static_pages():
    """Yield (slug, title, description, content) for each page listed in PAGES.

    Each page sits in a white lesson card, with the links column on the right (as on lessons and articles)."""
    for slug, title, description in PAGES:
        text = (ROOT / "pages" / f"{slug}.html").read_text(encoding="utf-8")
        body = text.replace("{{email}}", esc(CONTACT_EMAIL))
        if slug != "image-credits":
            yield slug, title, description, static_card(title, body, static_side(slug))
            continue
        intro, units, _ = credit_units()
        names = credit_unit_names()
        yield slug, title, description, static_card(title, intro + credit_index(names), static_side(slug))
        for number, sections in units.items():
            heading = f"Image credits: IGCSE ICT Unit {number}"
            menu = credit_menu(names, number)
            lead = (f'<h1>{heading}</h1>\n<p class="lead">Who made the pictures used in the {esc(names[number])} lessons, '
                    'and the licence for each one.</p>\n')
            yield (credit_page_name(number), heading,
                   f"Picture authors, licences and original sources for the IGCSE ICT Unit {number} lessons, {names[number]}, on Compute Lounge.",
                   static_card(heading, lead + menu + sections + menu, static_side("")))


def sitemap_content(guides, lessons=(), preview=False, news=()):
    """Visitor-facing site map, built from the same data as the rest of the site."""
    page_links = "".join(
        f'<li><a href="{slug}.html">{esc(title)}</a></li>' for slug, title, _ in PAGES
    )
    sections = []
    for key, (name, _) in CATEGORIES.items():
        if key in HIDDEN_COURSES:
            continue
        # Sections and units follow the menu order, as on the course page. Under each unit come
        # its overview page (when built) and then its built lessons, in lesson order.
        groups = []
        for heading, topics in MENU.get(key, []):
            units = []
            for topic in topics:
                unit = unit_slug(topic)
                has_overview = unit_page(key, topic, lessons, preview) is not None
                unit_href = f"{key}/{unit}.html" if has_overview else f"{key}/index.html#{unit}"
                # The unit title already links to the unit overview page, so no separate link is listed.
                lesson_items = "".join(
                    f'{li_open(item)}<a href="lessons/{esc(item["id"])}.html">{esc(item["title"])}</a></li>'
                    for item in lessons
                    if item["course_key"] == key and item["unit"] == unit and lesson_link(item, preview)
                )
                nested = f'<ul>{lesson_items}</ul>' if lesson_items else ""
                units.append(f'<li><a href="{unit_href}">{esc(topic)}</a>{nested}</li>')
            groups.append(f'<li>{esc(heading)}<ul>{"".join(units)}</ul></li>')
        paper_links = "".join(f'<li><a href="{key}/{PAPER_OVERVIEW}">Overview</a></li>' for p in PAPERS[:1] if p["course_key"] == key) + "".join(f'<li class="is-test"><a href="{p["url"]}">{esc(p["title"])}</a></li>'
                              f'<li class="is-test"><a href="{p["solved_url"]}">{esc(p["title"])} Solved</a></li>'
                              for p in PAPERS if p["course_key"] == key)
        if paper_links:
            groups.append(f'<li>{PAPER_CARD}<ul>{paper_links}</ul></li>')
        if mind_maps(key):
            groups.append(f'<li><a href="{key}/{MIND_PAGE}">{MIND_CARD}</a></li>')
        theory_links = "".join(f'<li class="is-test"><a href="{p["url"]}">{esc(p["name"])}</a></li>' for p in theory_list(key))
        if theory_links:
            groups.append(f'<li><a href="{key}/{THEORY_PAGE}">{THEORY_CARD}</a><ul>{theory_links}</ul></li>')
        items = "".join(groups) or "<li>No lessons yet</li>"
        sections.append(f'<li><a href="{key}/index.html">{esc(name)}</a><ul>{items}</ul></li>')
    school = len(sections)  # the school lessons come first and get their own heading
    # News sections: the index page, then each weekly page (newest first).
    for key, items in news:
        weeks = "".join(f'<li><a href="{key}/{item["id"]}.html">{esc(long_date(item["date"]))}</a></li>' for item in items)
        sections.append(f'<li><a href="{key}/index.html">{NEWS_SECTIONS[key]["label"]}</a>{f"<ul>{weeks}</ul>" if weeks else ""}</li>')
    if BLOG["posts"]:
        categories = ""
        for key, category in BLOG_CATEGORIES.items():
            titles = "".join(f'<li><a href="blog/{key}/{p["id"]}.html">{esc(p["title"])}</a></li>'
                             for p in BLOG["posts"] if p["category"] == key)
            item = f'<li><a href="blog/{key}/index.html">{esc(category["label"])}</a>{f"<ul>{titles}</ul>" if titles else ""}</li>'
            if key == VGA_LANDING["category"]:
                item = f'<li><a href="{vga_landing_url()}">{VGA_LANDING["label"]}</a><ul>{item}</ul></li>'
            categories += item
        for tl in live_timelines():
            steps = "".join(f'<li><a href="{timeline_url(tl, e)}">{esc(e["title"])} ({esc(e["date_label"])})</a></li>' for e in tl["entries"])
            categories += f'<li><a href="{timeline_url(tl)}">{tl["title"]}</a><ul>{steps}</ul></li>'
        sections.append(f'<li><a href="blog/index.html">Blog</a><ul>{categories}</ul></li>')
    for course in PYCOURSES:
        if not course or course["slug"] in HIDDEN_COURSES:
            continue
        groups = "".join(
            f'<li>Section {sec["number"]}: {esc(sec["title"])}<ul>'
            + "".join(f'<li><a href="{course["slug"]}/{l["id"]}.html">{esc(l["title"])}</a></li>' for l in sec["lessons"]) + '</ul></li>'
            for sec in course["sections"] if sec["lessons"])
        sections.append(f'<li><a href="{course["slug"]}/index.html">{esc(course["crumb"])}</a><ul>{groups}</ul></li>')
    for bc in (BLOCKSCOURSE, BLOCKSCOURSE2, BLOCKSCOURSE3, BLOCKSCOURSE4):
        if not bc or bc["slug"] in HIDDEN_COURSES:
            continue
        items = "".join(f'<li><a href="{bc["slug"]}/{s["id"]}.html">Section {s["number"]}: {esc(s["title"])}</a></li>' for s in bc_built(bc))
        sections.append(f'<li><a href="{bc["slug"]}/index.html">{esc(bc["crumb"])}</a>{f"<ul>{items}</ul>" if items else ""}</li>')
    if TOOLS:
        items = "".join(f'<li><a href="tools/{tool["id"]}.html">{esc(tool["title"])}</a></li>' for tool in TOOLS)
        sections.append(f'<li><a href="tools/index.html">Tools</a><ul>{items}</ul></li>')
    if GAMES:
        items = "".join(f'<li><a href="{GAME_VAULT_DIR}/{g["id"]}.html">{esc(g["title"])}</a></li>' for g in GAMES)
        sections.append(f'<li><a href="{GAME_VAULT_DIR}/index.html">{esc(GAME_VAULT_NAME)}</a><ul>{items}</ul></li>')
    items = "".join(
        f'<li><a href="guides/{g["id"]}.html">{esc(g["title"])}</a>'
        + ("<ul>" + "".join(f'<li><a href="guides/{web_guide_url(g, p)}">{esc(p["title"])}</a></li>' for p in g["web"]["pages"] if p["slug"]) + "</ul>" if g.get("web") else "")
        + "</li>" for g in shown_guides())
    sections.append(f'<li><a href="guides/index.html">PDF Guides</a>{f"<ul>{items}</ul>" if items else ""}</li>')
    # Each course or section gets an id from its folder (map-news, map-python-course), for the "Jump to" card.
    anchors = [re.match(r'<li><a href="([^/"]+)/index\.html"', item).group(1) for item in sections]
    sections = [item.replace("<li>", f'<li id="map-{folder}">', 1) for folder, item in zip(anchors, sections)]
    # Same as the About us and licence pages: one white lesson card holding the whole page.
    return static_card("Site map", (
        '<h1>Site map</h1><p class="lead">Every page on Compute Lounge.</p>'
        '<h2 class="section-title">Pages</h2>'
        '<ul class="sitemap"><li><a href="index.html">Home</a></li>'
        f'{page_links}<li><a href="sitemap.html">Site map</a></li></ul>'
        '<h2 class="section-title">School Lessons</h2>'
        f'<ul class="sitemap">{"".join(sections[:school])}</ul>\n'
        '<h2 class="section-title">Courses, news and tools</h2>'
        f'<ul class="sitemap">{"".join(sections[school:])}</ul>\n'
    ), static_side(None, jump_card(anchors)))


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


def search_records(guides, lessons=(), preview=False, news=()):
    """Records for the site search (js/search.js): every built lesson, unit overview, course page, test, news week,
    blog article and information page.

    Each record is split into sections ("s"): [heading level, heading text, section text], in page order. Level 0 is
    the text before the first heading, 2 an h2 and 3 an h3. The search scores a match in the title (the page's h1)
    highest, then an h2, then an h3, then the text, and opens the page at the best matching section. "area" is the
    part of the site the record belongs to, used by the filter buttons above the results."""
    records = []
    # Menu topic name for each unit slug, so the unit filter shows the same names as the menu.
    topic_of = {(key, slug(t)): t for key, secs in MENU.items() for _, topics in secs for t in topics}
    SKIP_SECTIONS = {"sources", "picture credits"}   # lists of links, not content worth opening a page at

    def text_of(markup):
        """Plain text with a space where each tag was, so table cells do not run together."""
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup))).strip()

    def sections_of(markup):
        markup = re.sub(r"<(script|style|figcaption)[^>]*>.*?</\1>", " ", markup, flags=re.S)
        parts = re.split(r"(<h[23]\b[^>]*>.*?</h[23]>)", markup, flags=re.S)
        out, level, head, buf = [], 0, "", parts[0]
        for i in range(1, len(parts) + 1, 2):
            text = text_of(buf)
            # Pictures and some boxes have a phone copy and a desktop copy, so an identical section is kept once.
            if (text or head) and head.lower() not in SKIP_SECTIONS and [level, head, text[:5000]] not in out:
                out.append([level, head, text[:5000]])
            if i < len(parts):
                level = int(parts[i][2])
                head = plain_text(re.sub(r"<[^>]+>", "", re.sub(r"^<h[23][^>]*>|</h[23]>$", "", parts[i])))
                buf = parts[i + 1] if i + 1 < len(parts) else ""
        return out

    def record(type_, area, title, href, summary="", course="", unit="", keywords="", body=""):
        return {"type": type_, "area": area, "title": title, "course": course, "unit": unit, "summary": summary,
                "keywords": keywords, "href": href, "s": sections_of(body) if body else []}

    for key, (name, description) in CATEGORIES.items():
        records.append(record("Course", "lessons", name, f"{key}/index.html", description, course=name))
    for key, secs in MENU.items():
        for _, topics in secs:
            for topic in topics:
                page = unit_page(key, topic, lessons, preview)
                if page is None:
                    continue
                records.append(record("Unit overview", "lessons", topic, f"{key}/{unit_slug(topic)}.html", page[1],
                                      CATEGORIES[key][0], topic, body=page[2]))
    for lesson in lessons:
        if not lesson_link(lesson, preview):
            continue
        body_file = LESSON_DIR / "body" / f"{lesson['id']}.html"
        body = body_file.read_text(encoding="utf-8") if body_file.exists() else ""
        if lesson.get("is_summary"):
            body = summary_body(lesson["data"])
        test = lesson.get("is_test")
        summary = lesson.get("is_summary")
        records.append(record(
            "Test" if test else "Summary" if summary else "Lesson", "tests" if test else "lessons",
            f"{lesson['unit_title']}: {lesson['title']}" if test or summary else lesson["title"], f"lessons/{lesson['id']}.html",
            lesson.get("summary", ""), CATEGORIES[lesson["course_key"]][0],
            topic_of.get((lesson["course_key"], lesson["unit"]), lesson.get("unit_title", "")),
            lesson.get("keywords", ""), body))
    for key in sorted({p["course_key"] for p in PAPERS}):
        records.append(record("Page", "pages", f"{PAPER_CARD}: {PAPER_OVERVIEW_TITLE}", f"{key}/{PAPER_OVERVIEW}",
                              PAPER_SYLLABUS_NOTE, CATEGORIES[key][0], PAPER_CARD, "past paper, exam practice, overview"))
    for p in PAPERS:
        records.append(record("Test", "tests", f'{PAPER_CARD}: {p["title"]}', p["url"], paper_summary(p),
                              CATEGORIES[p["course_key"]][0], PAPER_CARD, "past paper, exam practice, mark scheme"))
        records.append(record("Test", "tests", f'{PAPER_CARD}: {p["title"]} Solved', p["solved_url"], paper_solved_summary(p),
                              CATEGORIES[p["course_key"]][0], PAPER_CARD, "past paper, solved, answers"))
    for key in CATEGORIES:
        if mind_maps(key):
            records.append(record("Page", "pages", f"{CATEGORIES[key][0]} {MIND_CARD}", f"{key}/{MIND_PAGE}", MIND_NOTE,
                                  CATEGORIES[key][0], MIND_CARD, "mind map, revision, summary, printable"))
        if theory_list(key):
            records.append(record("Page", "pages", f"{CATEGORIES[key][0]} {THEORY_CARD}", f"{key}/{THEORY_PAGE}", THEORY_NOTE,
                                  CATEGORIES[key][0], THEORY_CARD, "exam practice, multiple choice, exam style, solved"))
    for p in theory_list():
        records.append(record("Test", "tests", p["name"], p["url"], p["description"],
                              CATEGORIES[p["course_key"]][0], THEORY_CARD, p["keywords"]))
    # Information pages (About us, Contact us and so on) can be found by name, but have no filter button.
    for slug_, title, description in PAGES:
        records.append(record("Page", "pages", title, f"{slug_}.html", description))
    # News sections: the index page and each weekly page. The area is the section key (news, ai-news or gaming).
    for key, items in news:
        records.append(record("News", key, NEWS_SECTIONS[key]["label"], f"{key}/index.html", NEWS_SECTIONS[key]["search"]))
        for item in items:
            records.append(record("News", key, item["title"], f"{key}/{item['id']}.html", item["summary"], body=item["body"]))
    # Blog: the index, each category page and each article.
    if BLOG["posts"]:
        records.append(record("Blog", "blog", "Blog", "blog/index.html", BLOG_INTRO_SHORT))
        records.append(record("Blog", "blog", VGA_LANDING["label"], vga_landing_url(), VGA_LANDING["description"],
                              unit=VGA_LANDING["label"]))
        for heading, group_page in BLOG_GROUP_PAGES.items():
            records.append(record("Blog", "blog", heading, blog_group_url(heading), group_page["description"], unit=heading))
        for key, category in BLOG_CATEGORIES.items():
            records.append(record("Blog", "blog", category["label"], f"blog/{key}/index.html", category["description"],
                                  unit=VGA_LANDING["label"] if key == VGA_LANDING["category"] else category["label"]))
        for post in BLOG["posts"]:
            records.append(record("Blog", "blog", post["title"], f"blog/{post['category']}/{post['id']}.html", post["summary"],
                                  unit=parent_label(post["category"]), keywords=post.get("keywords", ""),
                                  body=post["body"]))
    for tl in live_timelines():
        records.append(record("Blog", "blog", tl["title"], timeline_url(tl), tl["summary"], unit=tl["title"]))
        for e in tl["entries"]:
            records.append(record("Blog", "blog", f'{e["title"]} ({e["date_label"]})', timeline_url(tl, e), e["summary"],
                                  unit=tl["title"], body=e["body"]))
    # Python Course: the landing page and each lesson (its steps as the searchable text).
    # Both courses share one "python-course" search area; Course 2 units are named "Course 2, Section N".
    for course in PYCOURSES:
        if not course:
            continue
        folder, where = course["slug"], {"python-course": "Python Basic, ", "clackety-course": "Clackety Basic, ", "clackety-course-2": "Clackety Intermediate, ", "clackety-course-3": "Clackety Advanced, ", "python-course-2": "Python Intermediate, ", "chatbot-course": "Chatbots Basic, ", "chatbot-course-2": "Chatbots Intermediate, ", "chatbot-course-3": "Chatbots Advanced, ", "html-course": "HTML Basic, ", "css-course": "CSS Basic, ", "html-course-2": "HTML and CSS Advanced, ", "markdown-course": "Markdown Basic, ", "js-course": "JavaScript Basic, ", "logo-course": "Logo Basic, ", "logo-course-2": "Logo Intermediate, ", "logic-course": "Logic Gates Basic, ", "logic-course-2": "Logic Gates Advanced, ", "flowchart-course": "Flowcharts Basic, ", "flowchart-course-2": "Flowcharts Advanced, ", "basic-course": "Code Like It's 1982, ", "excel-course": "Excel Basic, ", "excel-igcse": "Excel for IGCSE ICT, ", "excel-advanced": "Excel Advanced, ", "excel-expert": "Excel Expert, ", "word-course": "Word Basic, ", "word-igcse": "Word for IGCSE ICT, ", "word-advanced": "Word for A-Level IT, ", "word-expert": "Word Expert, ", "powerpoint-course": "PowerPoint Basic, ", "powerpoint-igcse": "PowerPoint for IGCSE ICT, ", "powerpoint-advanced": "PowerPoint Advanced, ", "powerpoint-expert": "PowerPoint Expert, ", "access-course": "Access Basic, ", "access-igcse": "Access for IGCSE ICT, ", "access-advanced": "Access Advanced, ", "access-expert": "Access Expert, ", "cad-course": "3D Design Basic, ", "cad-course-2": "3D Design Intermediate, ", "cad-course-3": "3D Design Advanced, ", "electronics-course": "Electronics Basic, ", "clackety-course": "Code with Clackety, ", "cmd-course": "Command Prompt Basic, ", "cmd-course-2": "Command Prompt Intermediate, ", "cmd-course-3": "Command Prompt Advanced, ", "linux-course": "Linux Basic, ", "linux-course-2": "Linux Intermediate, ", "linux-course-3": "Linux Advanced, ", "windows-course": "Windows 11, ", "computer-course": "Computer Essentials Basic, ", "computer-course-2": "Computer Essentials Intermediate, ", "computer-course-3": "Computer Essentials Advanced, ", "ai-course": "Artificial Intelligence, ", "data-course": "Data Analysis Basic, ", "data-course-2": "Data Analysis Intermediate, ", "data-course-3": "Data Analysis Advanced, ", "sql-course": "SQL Basic, ", "sql-course-2": "SQL Intermediate, ", "sql-course-3": "SQL Advanced, ", "php-course": "PHP Basic, ", "php-course-2": "PHP and SQL, "}.get(course["slug"], "")
        records.append(record("Course", "python-course", course["crumb"], f"{folder}/index.html", course["intro"]))
        for section, lesson in pc_lessons(course):
            records.append(record("Course", "python-course", lesson["title"], f"{folder}/{lesson['id']}.html", lesson["summary"],
                                  unit=f"{where}Section {section['number']}: {section['title']}",
                                  body="".join(pc_step_html(lesson, n, st) for n, st in enumerate(lesson["steps"], 1))))
        for section in course["sections"]:
            if section.get("notes_data"):
                records.append(record("Course", "python-course", section["notes_data"]["title"], f"{folder}/{pc_notes_href(section)}",
                                      section["notes_data"]["summary"], unit=f"{where}Section {section['number']}: {section['title']}",
                                      body=pycourse_notes_content(section)))
    # Code with Tobbo: the landing page and each section page (spoken instructions and the Grown-up corner).
    for bc in (BLOCKSCOURSE, BLOCKSCOURSE2, BLOCKSCOURSE3, BLOCKSCOURSE4):
        if not bc:
            continue
        records.append(record("Course", "python-course", bc["crumb"], f'{bc["slug"]}/index.html', bc["intro"]))
        for sec in bc_built(bc):
            records.append(record("Course", "python-course", f'{sec["title"]} ({bc["title"]})', f'{bc["slug"]}/{sec["id"]}.html', sec["summary"],
                                  unit=f'{bc["title"]}, Section {sec["number"]}: {sec["title"]}', body=bc_section_text(sec)))
    # Tools: the landing page and each tool.
    if TOOLS:
        records.append(record("Tool", "tools", "Tools", "tools/index.html", TOOLS_INTRO))
        for tool in TOOLS:
            records.append(record("Tool", "tools", tool["title"], f"tools/{tool['id']}.html", tool["summary"], body=tool["body"]))
    # Game Vault: the landing page and each game.
    if GAMES:
        records.append(record("Game", GAME_VAULT_DIR, GAME_VAULT_NAME, f"{GAME_VAULT_DIR}/index.html", GAME_VAULT_INTRO))
        for game in GAMES:
            records.append(record("Game", GAME_VAULT_DIR, game["title"], f"{GAME_VAULT_DIR}/{game['id']}.html", game["summary"], body=game["body"]))
    if shown_guides():
        records.append(record("Guide", "lessons", "PDF Guides", "guides/index.html", "Free and paid PDF guides."))
        for g in shown_guides():
            records.append(record("Guide", "lessons", g["title"], f"guides/{g['id']}.html", g["summary"]))
            records += [record("Guide", "lessons", p["title"], f"guides/{web_guide_url(g, p)}", p["summary"], g["title"])
                        for p in (g["web"]["pages"] if g.get("web") else []) if p["slug"]]
    for g in guides:
        r = record("Guide", "lessons", g["title"], f"guides/{g['id']}.html", g["summary"], CATEGORIES[g["category"]][0],
                   keywords=", ".join(split_list(g["tools"])))
        r["s"] = [[0, "", " ".join(split_list(g.get("ingredients")))]]
        records.append(r)
    return records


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
        "author": {"@type": "Organization", "name": "Compute Lounge"},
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


LASTMOD = {}   # page path -> date of its last real change (YYYY-MM-DD), filled in while the pages are written


def iso_date(value):
    """A date as YYYY-MM-DD from a date, an ISO string or text such as "4th Dec 2026"; None when it cannot be read."""
    if not value:
        return None
    if hasattr(value, "isoformat"):
        return value.isoformat()[:10]
    text = re.sub(r"(?<=\d)(st|nd|rd|th)\b", "", str(value).strip())
    for pattern, chunk in (("%Y-%m-%d", text[:10]), ("%d %b %Y", text), ("%d %B %Y", text)):
        try:
            return datetime.strptime(chunk, pattern).date().isoformat()
        except ValueError:
            continue
    return None


@lru_cache(maxsize=None)
def git_file_dates():
    """The date of the last commit that changed each file under content/, read from git ({file: "YYYY-MM-DD"}).
    Returns {} when git is missing or the history is shallow, because a shallow copy gives every file the same date."""
    try:
        run = lambda *args: subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        if run("rev-parse", "--is-shallow-repository").strip() != "false":
            return {}
        log = run("log", "--no-renames", "--format=@%cs", "--name-only", "--", "content")
    except (OSError, subprocess.CalledProcessError):
        return {}
    dates, day = {}, ""
    for line in log.splitlines():   # newest commit first, so the first date seen for a file is its latest
        if line.startswith("@"):
            day = line[1:]
        elif line and line not in dates:
            dates[line] = day
    return dates


def add_git_lastmod(paths):
    """Give pages that have no date yet a <lastmod> from git: tool and game pages from their own file, course lesson
    pages from the section or notes file that holds them, course home pages from the newest file in the course.
    A page that cannot be matched to a file is left without a date (a wrong date would be ignored)."""
    dates = git_file_dates()
    if not dates:
        return
    def ids_in(node, found):
        if isinstance(node, dict):
            for key, value in node.items():
                if key in ("id", "slug") and isinstance(value, str):
                    found.add(value)
                ids_in(value, found)
        elif isinstance(node, list):
            for item in node:
                ids_in(item, found)
    sources = {}   # course folder -> {page name without .html: content file}
    def course_sources(top):
        if top not in sources:
            sources[top] = {}
            for path in sorted((ROOT / "content" / top).glob("*.json")):
                found = set()
                try:
                    ids_in(json.loads(path.read_text(encoding="utf-8")), found)
                except ValueError:
                    continue
                for name in found:
                    sources[top].setdefault(name, f"content/{top}/{path.name}")
        return sources[top]
    for page in paths:
        if LASTMOD.get(page) or "/" not in page:
            continue
        top, _, rest = page.partition("/")
        stem = rest[:-5] if rest.endswith(".html") else rest
        if top in ("tools", "games") and stem and stem != "index":
            source = f"content/{top}/{stem}.html"
        elif stem in ("", "index"):
            source = max((f for f in dates if f.startswith(f"content/{top}/")), key=lambda f: dates[f], default="")
        else:
            notes = re.fullmatch(r"section-(\d+)-notes", stem)
            quiz = re.fullmatch(r"section-(\d+)-quiz-and-project", stem)
            source = (f"content/{top}/notes-{notes.group(1)}.json" if notes
                      else f"content/{top}/section-{quiz.group(1)}.json" if quiz
                      else course_sources(top).get(stem, ""))
        if dates.get(source):
            LASTMOD[page] = dates[source]


def sitemap_xml(paths, page_images=None):
    """page_images maps a page path to the image files on it, listed as image sitemap entries.
    Pages with a known change date in LASTMOD get a <lastmod>; the others have none (a made-up date would be ignored)."""
    page_images = page_images or {}
    rows = ""
    for path in paths:
        pics = "".join(
            f"<image:image><image:loc>{SITE_URL}/images/{esc(name)}</image:loc></image:image>"
            for name in page_images.get(path, [])
        )
        # Dates before 2026 are the old site's dates on migrated lessons, not changes to these pages, so they are left out.
        # A date in the future is capped at today, since Google ignores a sitemap whose dates it cannot trust.
        stamp = f"<lastmod>{min(LASTMOD[path], date.today().isoformat())}</lastmod>" if LASTMOD.get(path, "") >= "2026-01-01" else ""
        rows += f"  <url><loc>{SITE_URL}/{path}</loc>{stamp}{pics}</url>\n"
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"{rows}</urlset>\n"
    )


def not_found_content():
    """Body of the 404 page: a short message and links to the main parts of the site."""
    links = [("IGCSE ICT lessons", "igcse-ict/index.html"), ("IGCSE Computer Science lessons", "igcse-cs/index.html"),
             ("Key Stage 3 ICT", "ks3-ict/index.html"), ("Python Basic course", "python-course/index.html"),
             ("Free online tools", "tools/index.html"), ("Site map", "sitemap.html")]
    items = "".join(f'<li><a href="{href}">{esc(label)}</a></li>' for label, href in links if href.split("/")[0] not in HIDDEN_COURSES)
    return ('<div class="lesson-layout">\n<article class="lesson">\n<section class="lesson-card">\n<h1>Page not found</h1>\n'
            '<p class="lead">Sorry, that page does not exist. It may have moved, or the address may have a typo.</p>\n'
            f'<h2 class="section-title">Try one of these</h2>\n<ul>{items}</ul>\n'
            '<p><a href="index.html">Go to the home page</a></p>\n</section>\n</article>\n</div>')


# ---------- Build ----------

# A picture marked lesson-figure--solo is never grouped with the pictures next to it: it gets its own group, so a wide labelled diagram keeps the full width.
FIGURE_RUN = re.compile(
    r'(?:<figure class="lesson-figure(?![^"]*lesson-figure--solo)[^"]*">.*?</figure>\s*)+'
    r'|<figure class="lesson-figure[^"]*lesson-figure--solo[^"]*">.*?</figure>\s*',
    re.S,
)


def group_figures(html):
    """Wrap each run of consecutive lesson pictures in a div, so the phone layout can put two per row (styles.css, v173)."""
    return FIGURE_RUN.sub(lambda m: '<div class="figure-group">\n' + m.group(0).rstrip() + '\n</div>\n', html)


def lift_leads(html):
    """Desktop: a picture marked lesson-figure--lead is moved into its own group just after the next h2 (the
    card's heading), so it floats beside the first line of body text. Its phone copy stays where it is."""
    pat = re.compile(r'<figure class="lesson-figure[^"]*lesson-figure--lead".*?</figure>\n', re.S)
    for m in reversed(list(pat.finditer(html))):
        fig = m.group(0)
        html = html[:m.start()] + html[m.end():]
        j = html.find('<h2', m.start())
        end_of_h2 = html.find('\n', html.find('</h2>', j)) + 1  # the line break after the heading
        html = html[:end_of_h2] + '<div class="figure-group">\n' + fig + '</div>\n' + html[end_of_h2:]
    return html


def wrap_cards(html):
    """Desktop: each part of the lesson body goes in its own white card. A part is the text before the first
    h2, or an h2 with everything up to the next h2 (styles.css, .lesson-card). Phones ignore the card class."""
    parts = re.split(r'(?=<h2[\s>])(?!<h2 class="summary-joined")', html)   # summary-joined: same card as the heading before it
    carry = ""
    cards = []
    for i, p in enumerate(parts):
        p = carry + p
        carry = ""
        # A picture marked lesson-figure--lead at the end of a part moves to the start of the next card (desktop: top line of the card).
        m = re.search(r'<div class="figure-group">\n<figure class="lesson-figure[^"]*lesson-figure--lead"[^\n]*</figure>\n</div>\n?\s*$', p)
        if m and i + 1 < len(parts):
            carry = m.group(0)
            p = p[:m.start()]
        cards.append(p)
    return "".join(f'<section class="lesson-card">\n{p.strip()}\n</section>\n' for p in cards if p.strip())


def quick_links(lesson, lessons, preview, here=""):
    """Desktop only: a list of the course main page and every unit of the course, in menu order, at the top
    of the right column. The unit being read is marked with aria-current. here: MIND_PAGE on the mind maps page itself."""
    key = lesson["course_key"]
    items = [f'<li><a href="../{esc(key)}/index.html">{esc(CATEGORIES[key][0])} Main Page</a></li>']
    if mind_maps(key):
        items.append(f'<li><a href="../{esc(key)}/{MIND_PAGE}"{" aria-current=\"page\"" if here == MIND_PAGE else ""}>{MIND_CARD}</a></li>')
    names = {}
    for item in lessons:
        if item["course_key"] == key:
            names.setdefault(item["unit"], item["unit_title"])
    order = [unit_slug(t) for _, topics in MENU.get(key, []) for t in topics]
    for _, topics in MENU.get(key, []):
        for t in topics:
            if unit_has_overview(unit_slug(t)):
                names.setdefault(unit_slug(t), t)
    order += [u for u in names if u not in order]
    for unit in order:
        if unit not in names:
            continue
        target = f'{unit}.html' if unit_has_overview(unit) else f'index.html#{esc(unit)}'
        if unit == lesson["unit"]:
            items.append(f'<li><a href="../{esc(key)}/{target}" aria-current="page">{esc(names[unit])}</a></li>')
        else:
            items.append(f'<li><a href="../{esc(key)}/{target}">{esc(names[unit])}</a></li>')
    # Theory units: the list is a closed row, like "Explore the Site", so the page's own menus show on load.
    if lesson["unit"] in LESSON_MENU_UNITS:
        rows = "".join(items).replace(' aria-current="page"', ' aria-current="page" class="unit-current"')
        return (f'<details class="explore-row course-row">\n<summary>{esc(CATEGORIES[key][0])}</summary>\n'
                f'<nav aria-label="Course and units"><ul class="unit-list">{rows}</ul></nav>\n</details>\n')
    return (f'<nav class="quick-links" aria-label="Course and units">'
            f'<h2 class="quick-links-title">{esc(CATEGORIES[key][0])}</h2><ul>{"".join(items)}</ul></nav>\n')


EXAMPLE_PARA = re.compile(r'<p>((?:<strong>)?For example\b(?:</strong>)?.*?)</p>', re.S)


BOLD_EXAMPLE = re.compile(r'(?<!<strong>)For example(?=\s*[:\-])')


def example_boxes(html):
    """v174: a paragraph that starts "For example" is shown in the blue card (callout-blue).
    v231: every "For example:" or "For example -" on the site is bold ("For example" only)."""
    html = BOLD_EXAMPLE.sub('<strong>For example</strong>', html)
    out, last = [], 0
    for m in EXAMPLE_PARA.finditer(html):
        out.append(html[last:m.start()])
        # A paragraph already inside a callout (source: <aside class="callout callout-blue"><p>For example...) keeps
        # its own card. Wrapping it again gave two blue cards, one inside the other, and a double left line.
        if re.search(r'<aside class="callout[^"]*">\s*$', html[:m.start()]):
            out.append(m.group(0))
        else:
            out.append('<aside class="callout callout-blue"><p>' + m.group(1) + '</p></aside>')
        last = m.end()
    out.append(html[last:])
    return ''.join(out)


CALLOUT_CARD = re.compile(r'(<h2[^>]*>\s*Lesson Objectives\s*</h2>\s*)?<aside class="callout callout-(yellow|blue)( callout-example)?">(\s*<p>(?:<strong>)?For example)?', re.I)


def callout_chips(html):
    """Lesson cards in the key word card style (Mark, 18 Dec 2026): yellow cards get a "Definition" label, blue cards
    a "Note" label, or "Example" when they start "For example" or have the class callout-example. The Lesson Objectives card is left as it is."""
    def card(m):
        if m.group(1):
            return m.group(0)
        label = "Definition" if m.group(2) == "yellow" else ("Example" if m.group(3) or m.group(4) else "Note")
        return (f'<aside class="callout callout-{m.group(2)} callout-card"><span class="callout-chip">{label}'
                f'<span class="visually-hidden">: </span></span>' + (m.group(4) or ""))
    return CALLOUT_CARD.sub(card, html)


def lesson_activity_script(lesson):
    """A lesson body with in-page activities (data-activity) loads js/activity.js, which marks them."""
    if lesson.get("is_test") or lesson.get("is_summary"):
        return ""
    body = LESSON_DIR / "body" / f"{lesson['id']}.html"
    text = body.read_text(encoding="utf-8")
    scripts = '<script src="../js/activity.js" defer></script>' if "data-activity" in text else ""
    # v: tables marked lesson-table--bits (binary place values) load js/bits.js, which makes the bits clickable.
    if "lesson-table--bits" in text:
        scripts += '<script src="../js/bits.js" defer></script>'
    # The character code explorer (data-charcodes, Character Sets lesson) loads js/charcodes.js.
    if "data-charcodes" in text:
        scripts += f'<script src="../js/charcodes.js?v={asset_version()}" defer></script>'
    # The sound sliders (data-soundwave, Representing Sound lesson) load js/soundwave.js.
    if "data-soundwave" in text:
        scripts += f'<script src="../js/soundwave.js?v={asset_version()}" defer></script>'
    # The pixel grid (data-pixelgrid, Representing Images lesson) loads js/pixelgrid.js.
    if "data-pixelgrid" in text:
        scripts += f'<script src="../js/pixelgrid.js?v={asset_version()}" defer></script>'
    # The storage unit converter (data-storageunits, Measuring Data Storage lesson) loads js/storageunits.js.
    if "data-storageunits" in text:
        scripts += f'<script src="../js/storageunits.js?v={asset_version()}" defer></script>'
    # The file size tool (data-filesize, Calculating File Sizes lesson) loads js/filesize.js.
    if "data-filesize" in text:
        scripts += f'<script src="../js/filesize.js?v={asset_version()}" defer></script>'
    # The picture compression tool (data-lossy, Lossy Compression lesson) loads js/lossy.js.
    if "data-lossy" in text:
        scripts += f'<script src="../js/lossy.js?v={asset_version()}" defer></script>'
    # The RLE picture tool (data-rle, Lossless Compression lesson) loads js/rle.js.
    if "data-rle" in text:
        scripts += f'<script src="../js/rle.js?v={asset_version()}" defer></script>'
    # Lessons flagged "calculator" in lessons.json get the floating calculator (see calculator_card).
    if lesson.get("calculator"):
        scripts += '<script src="../js/calculator.js" defer></script>'
    return scripts


def calculator_card():
    """The floating calculator (lessons flagged "calculator" in lessons.json): a "Calculator" button fixed at the
    bottom-right of the screen opens a panel with a plain four-function calculator and working notes, driven by
    js/calculator.js. It floats so it stays on screen however long the "In this unit" list is. The activities'
    links to #calculator open the panel."""
    keys = [("clear", "C", "calc-fn"), ("back", "\u232b", "calc-fn"), ("/", "\u00f7", "calc-op"), ("*", "\u00d7", "calc-op"),
            ("7", "7", ""), ("8", "8", ""), ("9", "9", ""), ("-", "\u2212", "calc-op"),
            ("4", "4", ""), ("5", "5", ""), ("6", "6", ""), ("+", "+", "calc-op"),
            ("1", "1", ""), ("2", "2", ""), ("3", "3", ""), ("=", "=", "calc-eq"),
            ("0", "0", "calc-zero"), (".", ".", "")]
    names = {"clear": "Clear", "back": "Delete last digit", "/": "Divide", "*": "Multiply", "-": "Minus", "+": "Plus",
             "=": "Equals", ".": "Decimal point"}
    buttons = "".join(
        f'<button type="button" class="calc-key {cls}" data-key="{k}" aria-label="{names.get(k, k)}">{label}</button>'
        for k, label, cls in keys)
    icon = ('<svg class="calc-fab-icon" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false">'
            '<rect x="4" y="2" width="16" height="20" rx="2" fill="none" stroke="currentColor" stroke-width="2"/>'
            '<rect x="7" y="5" width="10" height="4" rx="1" fill="currentColor"/>'
            '<g fill="currentColor"><circle cx="8.5" cy="13" r="1.2"/><circle cx="12" cy="13" r="1.2"/><circle cx="15.5" cy="13" r="1.2"/>'
            '<circle cx="8.5" cy="17.5" r="1.2"/><circle cx="12" cy="17.5" r="1.2"/><circle cx="15.5" cy="17.5" r="1.2"/></g></svg>')
    return (
        f'<button type="button" class="calc-fab" aria-controls="calculator" aria-expanded="false">{icon}'
        '<span class="calc-fab-label">Calculator</span></button>\n'
        '<div class="unit-box calculator-card calc-panel" id="calculator" role="group" aria-labelledby="calculator-title" hidden>\n'
        '<div class="calc-panel-head"><h2 class="unit-box-title" id="calculator-title">Calculator</h2>'
        '<button type="button" class="calc-close" aria-label="Close the calculator">\u00d7</button></div>\n'
        '<div class="calculator-body">\n'
        '<div class="calc-screen"><p class="calc-history">&nbsp;</p><p class="calc-display" role="status" aria-live="polite">0</p></div>\n'
        f'<div class="calc-keys">{buttons}</div>\n'
        '<p class="calculator-warning"><strong>Calculators are not allowed in the exam.</strong></p>\n'
        '<details class="calc-notes">\n'
        '<summary class="calc-notes-label"><span class="calc-notes-closed">Click to open working notes</span><span class="calc-notes-open">Working notes</span></summary>\n'
        '<label class="visually-hidden" for="calc-notes">Working notes</label>\n'
        '<textarea id="calc-notes" class="calc-notes-text" rows="3" spellcheck="false"></textarea>\n'
        '<button type="button" class="calc-notes-save" data-save-notes>Download notes as .txt</button>\n'
        '</details>\n'
        '</div>\n'
        '</div>\n'
    )


def on_page_card(body, min_rows=2):
    """The "On this page" card on an IGCSE lesson or unit summary: a link to each h2 section, in page order. It is the last card
    in the right column, so it is the sticky one (desktop only, css .onpage-box). Returns (body with an id on each linked h2, card).
    A "(continued)" heading belongs to the section before it, so it gets no link. A page with fewer than min_rows sections has no card."""
    rows, used = [], set()

    def mark(m):
        label = re.sub(r"<[^>]+>", "", m.group(2)).strip().rstrip(":")
        if not label or re.search(r"\(continued\)", label, re.I):
            return m.group(0)
        base = anchor = "sec-" + slug(html.unescape(label))
        n = 2
        while anchor in used:
            anchor, n = f"{base}-{n}", n + 1
        used.add(anchor)
        rows.append(f'<li><a href="#{anchor}">{label}</a></li>')
        return f'<h2 id="{anchor}"{m.group(1)}>{m.group(2)}</h2>'

    marked = re.sub(r"<h2((?:\s[^>]*)?)>(.*?)</h2>", mark, body, flags=re.S)
    if len(rows) < min_rows:
        return body, ""
    return marked, ('<nav class="unit-box onpage-box" aria-labelledby="onpage-title">\n'
                    '<h2 class="unit-box-title" id="onpage-title">On this page</h2>\n'
                    f'<ul class="unit-list">{"".join(rows)}</ul>\n</nav>\n')


def lesson_updated(lesson):
    """The date (YYYY-MM-DD) of the last change to a lesson's own file, from git, or "" when it is not known."""
    folder = "tests/{}.json" if lesson.get("is_test") else "summaries/{}.json" if lesson.get("is_summary") else "lessons/body/{}.html"
    return git_file_dates().get("content/" + folder.format(lesson["unit"] if lesson.get("is_test") or lesson.get("is_summary") else lesson["id"]), "")


def lesson_byline(lesson):
    """Who wrote the page and when it last changed, under the summary. IGCSE ICT pages only."""
    if lesson["course_key"] != "igcse-ict":
        return ""
    day = lesson_updated(lesson)
    when = f' Updated <time datetime="{day}">{long_date(date.fromisoformat(day))}</time>.' if day else ""
    return f'<p class="lesson-byline">Written and checked by a practising IT teacher.{when}</p>\n'


# Units whose pictures follow the desktop layout on tablets too (css .tablet-pics). Unit 1 was the trial (30 Dec 2026); Unit 2 added 31 Dec 2026.
TABLET_PICTURE_UNITS = {"types-of-computers", "input-and-output"}


def lesson_content(lesson, lessons, preview=False):
    """Body of one teaching lesson: breadcrumb, title, summary, key words, the converted lesson body,
    and the right column: course units, "In this unit" and "On this page". On desktop the last card is sticky (see the
    lesson layout in styles.css). lessons is the full list, used to build the unit's list of lessons."""
    if lesson.get("is_test"):
        body = ""
    elif lesson.get("is_summary"):
        body = summary_body(lesson["data"])
    else:
        body = (LESSON_DIR / "body" / f"{lesson['id']}.html").read_text(encoding="utf-8").replace("{{root}}", "../")
    # The "Lesson Objectives" section goes in the header card (after a dividing line), not in its own card.
    parts = [p for p in re.split(r'(?=<h2[\s>])', lift_leads(group_figures(callout_chips(example_boxes(body))))) if p.strip()]
    objectives = ""
    if parts and re.match(r'<h2[^>]*>\s*Lesson Objectives\s*</h2>', parts[0], re.I):
        first = parts.pop(0)
        # A lead picture at the end of the Lesson Objectives part belongs to the first section card, not the header card.
        lead = re.search(r'<div class="figure-group">\n<figure class="lesson-figure[^"]*lesson-figure--lead"[^\n]*</figure>\n</div>\n?\s*$', first)
        if lead and parts:
            parts[0] = lead.group(0) + parts[0]
            first = first[:lead.start()]
        objectives = f'<div class="lesson-objectives">\n{first.strip()}\n</div>\n'
    body = test_body(lesson) if lesson.get("is_test") else wrap_cards("".join(parts))
    head_body = body if lesson.get("is_test") else ""   # test: inside the header card
    # lesson: its own cards after the header, and the "On this page" card (a test is one card, so it has none)
    tail_body, on_page = ("", "") if lesson.get("is_test") else on_page_card(body, 1 if lesson["course_key"] == "igcse-ict" else 2)   # every IGCSE ICT lesson has the two cards
    unit_items = []
    place_no = 0
    for item in lessons:
        if item["unit"] != lesson["unit"] or item.get("hidden"):
            continue  # "hidden" lessons are left out of every menu (their pages still build)
        place_no += 1
        num = f'<span class="unit-num" aria-hidden="true">{place_no}</span><span class="unit-title">{esc(item["title"])}</span>'
        if item["id"] == lesson["id"]:
            unit_items.append(f'{li_open(item)}<span class="unit-current" aria-current="page">{num}</span></li>')
        elif item["migrated"] and (preview or item.get("status") == "published"):
            unit_items.append(f'{li_open(item)}<a href="{esc(item["id"])}.html">{num}</a></li>')
        else:
            unit_items.append(f'<li><span class="unit-todo">{num}</span></li>')
    current_at = next((k for k, text in enumerate(unit_items) if "unit-current" in text), None)
    # Breadcrumb: Home / course / unit / lesson. The course and unit link to their sections on the
    # course page; the lesson is the current page, so it is not a link. On desktop the full names are
    # shown; on phones (see .lesson-crumb in styles.css) the short names are shown so the line fits.
    def crumb_text(full, short):
        return f'<span class="crumb-full">{esc(full)}</span><span class="crumb-short">{esc(short)}</span>'
    course_pages = {"IGCSE ICT": "igcse-ict", "IGCSE Computer Science": "igcse-cs"}
    course_page = course_pages.get(lesson["course"])
    course_short = {"IGCSE ICT": "ICT", "IGCSE Computer Science": "CS"}.get(lesson["course"], lesson["course"])
    course_crumb = crumb_text(lesson["course"], course_short)
    unit_crumb = crumb_text(lesson["unit_title"], lesson.get("unit_short", lesson["unit_title"]))
    if course_page:
        course_crumb = f'<a href="../{course_page}/index.html">{course_crumb}</a>'
        unit_target = f'{lesson["unit"]}.html' if unit_has_overview(lesson["unit"]) else f'index.html#{esc(lesson["unit"])}'
        unit_crumb = f'<a href="../{course_page}/{unit_target}">{unit_crumb}</a>'
    lesson_crumb = crumb_text(lesson["title"], lesson.get("title_short", lesson["title"]))
    # Link back to the course main page at the bottom of the "In this unit" box (hidden on desktop, where the course menu card has it).
    unit_back = (f'<p class="unit-back unit-back--course"><a href="../{course_page}/index.html"><span class="unit-back-arrow" aria-hidden="true">&larr;</span> '
                 f'{esc(lesson["course"])} main page</a></p>\n{mind_back(course_page)}') if course_page else ""
    crumb = f'<a href="../index.html">Home</a> / {course_crumb} / {unit_crumb} / {lesson_crumb}'
    # Summary pages get a "Print this summary" button (same button and script as guide pages; the print styles hide it).
    summary_print = (f'<p class="summary-tools">{PRINT_BUTTON.replace("Print this guide", "Print this summary")}</p>\n'
                     if lesson.get("is_summary") else "")
    keywords = ""
    if lesson.get("keywords"):
        # A collapsible box with a "Key words (n) +" heading line. It is closed on every page load, and the
        # visitor's choice is not remembered between lessons.
        count = len([w for w in lesson["keywords"].split(",") if w.strip(" .")])
        keywords = (f'<details class="keywords"><summary><strong>Key words</strong> <span class="kw-count">({count})</span></summary>'
                    f'<p>{esc(lesson["keywords"])}</p></details>')
    stacked = bool(on_page) and lesson["course_key"] == "igcse-ict"
    return (
        '<div class="lesson-layout">\n'
        f'<article class="lesson{" tablet-pics" if lesson["unit"] in TABLET_PICTURE_UNITS else ""}">\n'
        '<section class="lesson-card lesson-head">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n'
        f'<h1>{esc(lesson["unit_title"] + ": Multiple Choice Test" if lesson.get("is_test") else lesson["unit_title"] + ": Unit Summary" if lesson.get("is_summary") else lesson["title"])}</h1>\n'
        # The short one-line summary is shown on the page; the full summary stays for the meta description,
        # structured data and search.
        f'<p class="lead">{esc(lesson.get("short") or lesson["summary"])}</p>\n'
        f'{lesson_byline(lesson)}'
        f'{summary_print}'
        # Every page is counted (js/views.js), but of the lesson pages only unit tests show the number.
        f'{"<p class=\"view-count\" data-view-count hidden></p>" + chr(10) if lesson.get("is_test") else ""}'
        # A test's questions sit inside the header card, so the page is one white card. Lessons keep their body in their own cards.
        f'{keywords}\n{objectives}{head_body}</section>\n'
        f'{tail_body}\n'
        # End of the topic, the pager and a breadcrumb sit in one card on desktop (the breadcrumb copy is for desktop only).
        '<section class="lesson-card lesson-foot">\n'
        f'{lesson_end(lesson, lessons, preview)}\n{lesson_pager(lesson, lessons, preview)}\n'
        f'<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n'
        '</section>\n'
        '</article>\n'
        f'{lesson_summary_panel(lesson, lessons)}'
        '<aside class="lesson-side" aria-labelledby="unit-box-title">\n'
        f'{quick_links(lesson, lessons, preview)}'
        # IGCSE ICT: "On this page" then "In this unit", in one wrapper so both stick to the screen together (desktop).
        f'{"<div class=\"side-stack\">" + chr(10) + on_page if stacked else ""}'
        '<div class="unit-box">\n'
        '<h2 class="unit-box-title" id="unit-box-title">In this unit</h2>\n'
        f'{unit_list_html(unit_items, current_at)}'
        f'{unit_back}'
        '</div>\n'
        f'{"</div>" + chr(10) if stacked else ""}'
        f'{"" if stacked else on_page}'
        '</aside>\n'
        '</div>\n'
        # The calculator floats (fixed position), so it sits outside the side column.
        f'{calculator_card() if lesson.get("calculator") else ""}'
        # Bottom copy of the breadcrumb, just above the page footer (same as guide pages).
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>'
    )


# ---------- Tech News (content/news) ----------
# One source file per week, named by its date: content/news/2026-12-13.html. The file starts with a
# <!--news {"title": ..., "summary": ..., "start": ..., "end": ...} --> comment, then one
# <section class="news-story"> per story (h2 headline, optional h3, paragraphs, a source line, one <figure>).
# generate.py builds news/index.html and news/<date>.html from these files, newest first, so the index
# never needs editing by hand. See content/news/README.md for the exact format.
NEWS_DIR = ROOT / "content" / "news"
NEWS_INDEX_LATEST = 12   # weeks shown with their summary on a section home page before the "Show more weeks" fold
NEWS_VISIBLE = 12   # weeks shown in the News archive card before the "Show more weeks" fold
NEWS_META = re.compile(r"\A\s*<!--news\s*(\{.*?\})\s*-->", re.S)
NEWS_STORY = re.compile(r'<section class="news-story">(.*?)</section>', re.S)
NEWS_FIGURE = re.compile(r'<figure class="lesson-figure">.*?</figure>', re.S)
NEWS_FILE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Tech News, AI News and Gaming News use the same file format and the same layout. Each has its own folder, address and wording.
NEWS_SECTIONS = {
    "news": {
        "dir": ROOT / "content" / "news", "label": "Tech News", "folder": "content/news",
        "description": "A short weekly summary of the main technology stories, written in plain English, with a link to the original report for every story.",
        "intro": "A short weekly summary of the main technology stories, written in plain English. Each week covers artificial intelligence, cybersecurity, education technology and computer hardware, so you can keep up without reading dozens of sites. Every story is checked against its source, the stories that reach the most people come first, and each one links to the original report so you can read more. A new page is added every week.",
        "search": "A short weekly summary of the main technology stories, with a link to the original source for each one.",
        "image": "images/news/section-tech-sycamore.webp",
        "image_alt": "A Google Sycamore quantum processor chip in its silver metal holder, with the Google and Sycamore names engraved on it",
        "image_caption": 'Photo: Coldupnorth, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener noreferrer">CC BY-SA 4.0<span class="visually-hidden"> (opens in a new tab)</span></a>, via <a href="https://commons.wikimedia.org/wiki/File:Sycamore_Quantum_Chip.jpg" target="_blank" rel="noopener noreferrer">Wikimedia Commons<span class="visually-hidden"> (opens in a new tab)</span></a>',
    },
    "ai-news": {
        "dir": ROOT / "content" / "ai-news", "label": "AI News", "folder": "content/ai-news",
        "description": "A short weekly summary of the main artificial intelligence stories, written in plain English, with a link to the original report for every story.",
        "intro": "A short weekly summary of the main artificial intelligence stories, written in plain English. Each week covers new AI models and tools, research, AI in education, safety and law, business and chips, and everyday uses. Every story is checked against its source, the stories that reach the most people come first, and each one links to the original report so you can read more. A new page is added every week.",
        "search": "A short weekly summary of the main artificial intelligence stories, with a link to the original source for each one.",
        "image": "images/ai-news/section-ai-news.webp",
        "image_alt": "Server racks in a data centre behind mesh doors, with orange and blue network cables and rows of green lights",
        "image_caption": 'Photo: <a href="https://unsplash.com/@tvick" target="_blank" rel="noopener noreferrer">Taylor Vick<span class="visually-hidden"> (opens in a new tab)</span></a>, <a href="https://unsplash.com/license" target="_blank" rel="noopener noreferrer">Unsplash License<span class="visually-hidden"> (opens in a new tab)</span></a>, via <a href="https://unsplash.com/photos/cable-network-M5tzZtFCOfs" target="_blank" rel="noopener noreferrer">Unsplash<span class="visually-hidden"> (opens in a new tab)</span></a>',
    },
    "gaming": {
        "dir": ROOT / "content" / "gaming", "label": "Gaming News", "folder": "content/gaming",
        "description": "A short weekly summary of the main gaming stories, written in plain English, with a link to the original report for every story.",
        "intro": "A short weekly summary of the main gaming stories, written in plain English. Each week covers PC, console and mobile games, new releases and delays, gaming hardware, the games industry, esports, and retro and indie news. Every story is checked against its source, the stories that reach the most players come first, and each one links to the original report so you can read more. A new page is added every week.",
        "search": "A short weekly summary of the main gaming stories, with a link to the original source for each one.",
        "image": "images/gaming/section-gaming-mega-drive-white-2.webp",
        "image_whole": True,   # white background: show the whole console
        "image_alt": "A black Sega Mega Drive games console with its controller, on a white background",
        "image_caption": 'Photo: Evan-Amos, public domain, via <a href="https://commons.wikimedia.org/wiki/File:Sega-Mega-Drive-JP-Mk1-Console-Set.jpg" target="_blank" rel="noopener noreferrer">Wikimedia Commons<span class="visually-hidden"> (opens in a new tab)</span></a>',
    },
}
LIVE_SECTIONS = {"news"}   # sections shown in menus, on the home page and in the site map. AI News and Gaming join once their first page exists.


def long_date(day):
    """13 December 2026 (written here so it does not depend on the computer's date settings)."""
    return f"{day.day} {day.strftime('%B %Y')}"


def load_news(key="news"):
    """The weekly pages of one news section (content/news, content/ai-news or content/gaming), newest first.
    The build stops with a message if a file is wrong."""
    section = NEWS_SECTIONS[key]
    items = []
    for file in sorted(section["dir"].glob("*.html")) if section["dir"].exists() else []:
        name = f"{section['folder']}/{file.name}"
        if not NEWS_FILE.match(file.stem):
            sys.exit(f"Build stopped. {name}: the file name must be a date such as 2026-12-13.html")
        text = file.read_text(encoding="utf-8")
        found = NEWS_META.match(text)
        if not found:
            sys.exit(f'Build stopped. {name}: the file must start with a <!--news {{"title": ..., "summary": ..., "start": ..., "end": ...}} --> comment')
        try:
            meta = json.loads(found.group(1))
            day, start, end = (date.fromisoformat(v) for v in (file.stem, meta["start"], meta["end"]))
            title, summary = meta["title"].strip(), meta["summary"].strip()
        except (ValueError, KeyError) as error:
            sys.exit(f"Build stopped. {name}: the <!--news --> comment is not valid ({error})")
        body = text[found.end():]
        if "callout" in body:
            sys.exit(f"Build stopped. {name}: news pages do not use callout cards. Use a <p class=\"news-caveat\"> for a caveat, and quotation marks with italic for a definition")
        stories = NEWS_STORY.findall(body)
        if not title or not summary or not stories:
            sys.exit(f"Build stopped. {name}: it needs a title, a summary and at least one <section class=\"news-story\">")
        for story in stories:
            if len(NEWS_FIGURE.findall(story)) != 1 or 'alt="' not in story or 'href="https://' not in story:
                sys.exit(f"Build stopped. {name}: every story needs exactly one picture with alt text, and a source link starting https://")
            figure = NEWS_FIGURE.search(story).group(0)
            if not re.search(r'src="[^"]+\.svg"', figure) and "Photo:" not in figure:
                sys.exit(f"Build stopped. {name}: a photo needs a credit in its caption, such as Photo: Name, CC BY 4.0, via Wikimedia Commons")
        items.append({"id": file.stem, "date": day, "start": start, "end": end, "title": title,
                      "summary": summary, "body": body})
    return sorted(items, key=lambda i: i["date"], reverse=True)


def news_cards(body, root):
    """Each story becomes a white card (the same .lesson-card as lesson sections). The picture is written once in the
    source. Two copies are made: on desktop (1024px and up) one sits just under the story heading and floats in the
    right third beside the text; on phones and tablets the other goes after the last paragraph, full width."""
    cards = []
    for number, story in enumerate(NEWS_STORY.findall(body), 1):
        figure = NEWS_FIGURE.search(story).group(0)
        text = story.replace(figure, "").strip()
        desktop = figure.replace('class="lesson-figure"', 'class="lesson-figure lesson-figure--desktop"', 1)
        phone = figure.replace('class="lesson-figure"', 'class="lesson-figure lesson-figure--phone is-wide"', 1)
        text = re.sub(r"</h2>", lambda m: f'</h2>\n<div class="figure-group">\n{desktop}\n</div>', text, count=1)
        cards.append(f'<section class="lesson-card news-card" id="story-{number}">\n{text}\n<div class="figure-group">\n{phone}\n</div>\n</section>')
    return "\n".join(cards).replace("{{root}}", root)


def news_story_titles(body):
    """(anchor id, headline) for each story on a weekly page, in order. The ids match the ones news_cards() writes."""
    return [(f"story-{n}", re.search(r"<h2>(.*?)</h2>", story, re.S).group(1)) for n, story in enumerate(NEWS_STORY.findall(body), 1)]


def news_side(items, current=None, stories=(), label="Tech News", index=False, others=()):
    """The right-hand column of a weekly page: two separate cards.
    1. "News archive" (first): a link to every weekly page, newest first, grouped under month headings. The newest
       NEWS_VISIBLE weeks show; the rest sit under "Show more weeks", grouped by year (one <details> per year),
       so it works without JavaScript and stays short as the weeks grow. It scrolls away with the page.
    2. "This week's stories" (last): the headlines of this page, as links. This is the sticky card (the lesson-page
       .unit-box), so it stays in view while the reader moves down the page. A sticky card must be the last one in the
       column, otherwise the cards after it slide up underneath it.
    index=True is the section landing page: the archive is the only card, so it is the sticky one, and its last line links to
    the other news sections (`others`: (href, name) pairs)."""
    def row(item):
        d = item["date"]
        label = esc(f"{d.day} {d.strftime('%B')}")   # the month heading above gives the year
        if item["id"] == current:
            return f'<li><span class="unit-current" aria-current="page">{label}</span></li>'
        return f'<li><a href="{item["id"]}.html">{label}</a></li>'

    def by_month(chunk):
        """Month heading plus a list for each run of weeks in the same month (the list is newest first)."""
        out, last = [], None
        for item in chunk:
            key = (item["date"].year, item["date"].month)
            if key != last:
                out.append("</ul>" if last else "")
                out.append(f'<h3 class="news-side-heading">{item["date"].strftime("%B %Y")}</h3>\n<ul class="unit-list">')
                last = key
            out.append(row(item))
        out.append("</ul>" if last else "")
        return "\n".join(part for part in out if part)

    shown, older = items[:NEWS_VISIBLE], items[NEWS_VISIBLE:]
    more = ""
    if older:
        years = []
        for item in older:
            if not years or years[-1][0] != item["date"].year:
                years.append((item["date"].year, []))
            years[-1][1].append(item)
        year_blocks = "".join(
            f'<details class="news-year"{" open" if any(i["id"] == current for i in chunk) else ""}>'
            f'<summary>{year}</summary>{by_month(chunk)}</details>' for year, chunk in years)
        opened = " open" if any(i["id"] == current for i in older) else ""   # open if this page is an older one
        more = (f'<details class="news-more"{opened}><summary><span class="news-more-open">Show more weeks</span>'
                f'<span class="news-more-close">Show fewer weeks</span></summary>{year_blocks}</details>')
    week_card = ""
    if stories:
        links = "".join(f'<li><a href="#{anchor}">{title}</a></li>' for anchor, title in stories)
        week_card = ('<div class="unit-box news-week-box">\n'
                     '<h2 class="unit-box-title" id="news-week-title">This week\'s stories</h2>\n'
                     f'<ul class="unit-list news-stories">{links}</ul>\n</div>\n')
    back = ("".join(f'<p class="unit-back"><a href="{href}">{name}</a></p>\n' for href, name in others) if index
            else f'<p class="unit-back"><a href="index.html">All {label}</a></p>\n')
    return (
        f'<aside class="lesson-side" aria-label="{label} menus">\n'
        f'<div class="unit-box news-box{" news-box--sticky" if index else ""}">\n'
        '<h2 class="unit-box-title" id="unit-box-title">News archive</h2>\n'
        f'{by_month(shown)}\n{more}\n'
        f'{back}'
        '</div>\n'
        f'{week_card}'
        '</aside>\n'
    )


def news_page_content(item, items, key="news"):
    """One weekly page: the same lesson layout as a lesson page (left cards, sticky right card)."""
    label = NEWS_SECTIONS[key]["label"]
    crumb = f'<a href="../index.html">Home</a> / <a href="index.html">{label}</a> / <span aria-current="page">{esc(long_date(item["date"]))}</span>'
    pos = items.index(item)
    newer, older = (items[pos - 1] if pos > 0 else None), (items[pos + 1] if pos < len(items) - 1 else None)
    links = []
    if older:
        links.append(f'<a class="guide-nav-link guide-nav-prev" href="{older["id"]}.html" rel="prev">'
                     f'{ARROW_LEFT}<span class="guide-nav-text"><span class="guide-nav-label">Older news</span>'
                     f'<span class="guide-nav-title">{esc(long_date(older["date"]))}</span></span></a>')
    if newer:
        links.append(f'<a class="guide-nav-link guide-nav-next" href="{newer["id"]}.html" rel="next">'
                     f'<span class="guide-nav-text"><span class="guide-nav-label">Newer news</span>'
                     f'<span class="guide-nav-title">{esc(long_date(newer["date"]))}</span></span>{ARROW_RIGHT}</a>')
    pager = f'<nav class="guide-nav" aria-label="Older and newer news">{"".join(links)}</nav>' if links else ""
    return (
        '<div class="lesson-layout">\n'
        '<article class="lesson">\n'
        '<section class="lesson-card lesson-head">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n'
        f'<h1>{esc(item["title"])}</h1>\n'
        f'<p class="lead no-clamp">{esc(item["summary"])}</p>\n'
        f'<p class="news-note">Covers <strong>{esc(long_date(item["start"]))} to {esc(long_date(item["end"]))}</strong>. '
        'Each story is written in our own words and links to the original report, so read the source for the full details.</p>\n'
        '<p class="view-count" data-view-count hidden></p>\n'
        '</section>\n'
        f'{news_cards(item["body"], "../")}\n'
        '<section class="lesson-card lesson-foot">\n'
        f'{pager}\n'
        f'<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n'
        '</section>\n'
        '</article>\n'
        f'{news_side(items, item["id"], news_story_titles(item["body"]), label)}'
        '</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>'
    )


def news_index_content(items, key="news", year=None):
    """The landing page of a news section: the band, the newest week with its headlines, the earlier weeks as cards.
    The side card lists every week by date (News archive).
    Past LIST_SPLIT_AT older weeks it links to a page per year; year=N builds that page (every week of the year)."""
    section = NEWS_SECTIONS[key]
    label = section["label"]
    crumb = f'<a href="../index.html">Home</a> / <span aria-current="page">{label}</span>'
    tabs = landing_tabs([(f"../{k}/index.html", NEWS_SECTIONS[k]["label"], 0, k == key) for k in NEWS_SECTIONS if k in LIVE_SECTIONS], "News sections")
    if not items:
        body = '<section class="lx-sec"><div class="lx-in"><p class="lx-note">The first weekly summary is coming soon.</p></div></section>'
    else:
        split = len(items) - 1 > LIST_SPLIT_AT
        years = sorted({i["date"].year for i in items}, reverse=True)
        year_links = page_links([(f"{y}.html", f"All {y}", y == year) for y in years]
                                + ([("index.html", "Latest", False)] if year else []), "News by year") if split else ""
        first = items[0]
        image, alt = news_photo(first) or (section["image"], section["image_alt"])
        headlines = "".join(f'<li><a href="{first["id"]}.html#{anchor}">{title}</a></li>' for anchor, title in news_story_titles(first["body"]))
        cards = []
        older = [i for i in items if i["date"].year == year] if year else items[1:LIST_PAGE_SIZE + 1] if split else items[1:]
        for item in older:
            photo = news_photo(item) or ("", "")
            cards.append(story_card(f'{item["id"]}.html', photo[0], photo[1], item["title"],
                                    f'{long_date(item["start"])} to {long_date(item["end"])}', item["summary"], "../", day=item["date"]))
        if year:
            body = (f'<section class="lx-sec" aria-labelledby="news-year"><div class="lx-in"><h2 id="news-year">{label}: {year}</h2>'
                    f'<div class="stories stories--grid">{"".join(cards)}</div>{year_links}</div></section>')
        else:
            body = (
            '<section class="lx-sec" aria-labelledby="news-latest"><div class="lx-in"><h2 id="news-latest">Latest articles</h2>'
            f'<article class="week-lead"><a class="week-lead-pic" href="{first["id"]}.html" tabindex="-1" aria-hidden="true"><img src="../{image}" alt="{esc(alt)}" width="1200" height="900"></a>'
            f'<div class="week-lead-body"><h3 class="story-title"><a href="{first["id"]}.html">{esc(first["title"])}</a></h3>'
            f'<p class="story-meta">{esc(long_date(first["start"]))} to {esc(long_date(first["end"]))}</p>'
            f'<ul class="headlines">{headlines}</ul></div></article>'
            + (story_grid(cards, NEWS_INDEX_LATEST, "Show more weeks", "Show fewer weeks") if cards else "") + year_links + '</div></section>')
    others = [(f"../{k}/index.html", NEWS_SECTIONS[k]["label"]) for k in NEWS_SECTIONS if k in LIVE_SECTIONS and k != key]
    return landing_page(crumb, f'{landing_band(crumb, label, section["intro"], section["image"], section["image_alt"], section["image_caption"], whole=section.get("image_whole", False))}'
                        f'{tabs}', body, news_side(items, None, (), label, index=True, others=others), "" if year else landing_pager(news_pager(key)))


def news_json_ld(item, key="news"):
    """schema.org Article markup for a weekly news page."""
    data = {
        "@context": "https://schema.org", "@type": "Article", "headline": item["title"],
        "description": meta_description(item["summary"]), "inLanguage": "en",
        "datePublished": item["date"].isoformat(), "dateModified": item["date"].isoformat(),
        "mainEntityOfPage": f"{SITE_URL}/{key}/{item['id']}.html",
        "author": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/"},
        "publisher": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/"},
    }
    if share_image():
        data["image"] = share_image()
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n  '

# ---------- Blog ----------
# Articles live in content/blog/<category>/<slug>.html (see content/blog/README.md). Each file starts with a
# <!--blog {...}--> comment holding valid JSON. The Blog menu, the index, one page per category and the article
# pages are all built from these files. Nothing under build/ is edited by hand.
BLOG_DIR = ROOT / "content" / "blog"
BLOG_META = re.compile(r"\A\s*<!--blog\s*(\{.*?\})\s*-->", re.S)
BLOG_FIGURE = re.compile(r'<figure class="lesson-figure(?: genre-art)?"[^>]*>.*?</figure>', re.S)   # [^>]* allows a data-layout marker
BLOG_H2 = re.compile(r'<h2(?: id="([^"]*)")?>(.*?)</h2>', re.S)   # groups: id (or empty), heading text
BLOG_SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
BLOG_INTRO = ("Articles about the history of computing and gaming, written in plain English, with the sources and picture "
              "credits listed at the end of every article. Choose a category to start reading.")
BLOG_INTRO_SHORT = "Articles on computing history and gaming history, with sources and picture credits for each one."
# Add a category here (and a folder under content/blog/) to give the Blog menu another entry.
BLOG_CATEGORIES = {
    "computing-history": {
        "timeline": "computing-history-timeline",   # linked under the articles once it has entries
        "label": "Computing History",
        "description": "How computers, networks and software developed, told as clear stories with their sources.",
        "menu_blurb": "How computers, networks and software developed",   # header menu card (2 lines at most)
        "intro": "How computers, networks and software developed, told as clear stories. Every article lists its sources and the credit for every picture.",
        "body": [
            "Computing history is the story of machines that began as room-sized calculators and became the phones, laptops and servers we use every day. The articles here follow the people, companies and inventions behind that change, from early electronic computers and the first commercial machines to the networks and software that connect them today.",
            "Each article is written for a general audience, with no background needed. Technical terms are explained when they first appear, and every article lists its sources, so you can check the facts and read further.",
            "New articles are added every week, so this collection will keep growing.",
        ],
        "image": "images/blog/computing-history-zx-spectrum.webp",
        "image_whole": True,   # white background: show the whole computer
        "image_alt": "A black ZX Spectrum home computer with its rubber keyboard and a rainbow stripe, photographed on a white background",
        "image_caption": 'Photo: Bill Bertram, <a href="https://creativecommons.org/licenses/by-sa/2.5" target="_blank" rel="noopener noreferrer">CC BY-SA 2.5<span class="visually-hidden"> (opens in a new tab)</span></a>, via <a href="https://commons.wikimedia.org/wiki/File:ZXSpectrum48k.jpg" target="_blank" rel="noopener noreferrer">Wikimedia Commons<span class="visually-hidden"> (opens in a new tab)</span></a>',
    },
    "gaming-history": {
        "label": "Gaming History",
        "description": "The companies, consoles and games that shaped video gaming, including the retro classics.",
        "menu_blurb": "The companies, consoles and games that shaped gaming",   # header menu card (2 lines at most)
        "intro": "The companies, consoles and games that shaped video gaming, from the first arcade machines to retro classics. Every article lists its sources and the credit for every picture.",
        "body": [
            "Video games grew from simple experiments into a major entertainment industry. The articles here look at the companies, consoles and games that shaped that story, from the first arcade machines and home consoles to the retro classics that many players still remember.",
            "Each article is written for a general audience, with no background needed. Technical terms are explained as they appear, and every article lists its sources, so you can check the facts and read further.",
            "New articles are added every week, so this collection will keep growing.",
        ],
        "timeline": "gaming-history-timeline",   # linked under the articles once it has entries
        "image": "images/blog/gaming-history-arcade-cabinets.webp",
        "image_alt": "Several upright arcade cabinets in a row against a yellow wall, including a Pong cabinet on the left, with a Rush'n Attack cabinet beside it",
        "image_caption": 'Photo: Rob Boudon, <a href="https://creativecommons.org/licenses/by/2.0" target="_blank" rel="noopener noreferrer">CC BY 2.0<span class="visually-hidden"> (opens in a new tab)</span></a>, via <a href="https://commons.wikimedia.org/wiki/File:Four_Arcade_Games.jpg" target="_blank" rel="noopener noreferrer">Wikimedia Commons<span class="visually-hidden"> (opens in a new tab)</span></a>',
    },    "video-game-articles": {
        "label": "Top 10 Bestselling Games",
        "description": "The ten best-selling games on each classic console, one article for each console, plus the best sellers of all time.",
        "menu_blurb": "The ten best-selling games on each classic console",   # header menu card (2 lines at most)
        "intro": "The ten best-selling games on each classic console: what they were, who made them, how well they sold and what players and magazines thought of them. Every article lists its sources and the credit for every picture.",
        "body": [
            "Each article is a top-10 list for one classic console, from the Sega Master System to the PlayStation, and one more covers every console together. Each game has its own section covering its release, its makers, the kind of game it is, its sales and its reviews.",
            "Sales figures for games from the 1980s and 1990s are not always exact. Some count copies sold to shops rather than to players, and some include copies packed in the box with the console. Each article explains how its figures were counted and says where sources disagree.",
        ],
        "image": "images/blog/vga-landing-ps2-games.webp",
        "image_size": (720, 540),   # 4:3 photo: width and height attributes must match the file
        "image_third": True,   # picture takes one third of the card from 768px (Mark, 20 Dec 2026)
        "image_alt": "Several PlayStation 2 game cases lying on a table, with Ace Combat The Belkan War and Burnout 2 Point of Impact in the middle",
        "image_caption": 'Photo: <a href="https://unsplash.com/@dmjdenise" target="_blank" rel="noopener noreferrer">Denise Jans<span class="visually-hidden"> (opens in a new tab)</span></a>, <a href="https://unsplash.com/license" target="_blank" rel="noopener noreferrer">Unsplash License<span class="visually-hidden"> (opens in a new tab)</span></a>, cropped, via <a href="https://unsplash.com/photos/a-pile-of-video-games-sitting-on-top-of-a-table-zvRgcCx8Nvs" target="_blank" rel="noopener noreferrer">Unsplash<span class="visually-hidden"> (opens in a new tab)</span></a>',
    },
    "highest-grossing-games": {   # second Video Game Articles series (Mark, 22 Dec 2026); articles to be written later
        "label": "Highest Grossing Video Games",
        "description": "A series on the video games that have earned the most money, with the figures and their sources.",
        "menu_blurb": "The video games that have earned the most money",
        "intro": "The video games that have earned the most money, how they earned it and where the figures come from. Every article lists its sources and the credit for every picture.",
        "body": [
            "This series looks at the video games that have earned the most money. Sales of copies are only part of the story, because many games also earn from arcade coins or from spending inside the game.",
        ],
        "image": "images/blog/arcade-games-space-invaders.webp",
        "image_alt": 'A dark upright arcade cabinet with two joysticks and coloured buttons, its screen showing rows of blue Space Invaders aliens above four green shields',
        "image_caption": 'Space Invaders running in an upright arcade cabinet. Photo: Scalleja, <a href="https://creativecommons.org/licenses/by-sa/2.0" target="_blank" rel="noopener noreferrer">CC BY-SA 2.0<span class="visually-hidden"> (opens in a new tab)</span></a>, via <a href="https://commons.wikimedia.org/wiki/File:Space_Invader_Cabinet.jpg" target="_blank" rel="noopener noreferrer">Wikimedia Commons<span class="visually-hidden"> (opens in a new tab)</span></a>',
    },
    "games-that-made-history": {   # third Video Game Articles series: influential arcade games and famous flops (24 Dec 2026)
        "label": "Games That Made History",
        "description": "A series on the video games that changed gaming, for better or worse: the ones everybody copied and the famous flops.",
        "menu_blurb": "The games everybody copied, and the famous flops",
        "intro": "The video games that changed gaming, for better or worse: what they were, what happened to them and what they left behind. Every article lists its sources and the credit for every picture.",
        "body": [
            "Some games matter because they sold millions. Others matter because everyone copied them, or because they failed so badly that the whole industry learned from it. This series tells their stories, ten at a time.",
        ],
        "image": "images/blog/vga-hist-pac-man.webp",
        "image_size": (400, 300),   # 4:3 photo: width and height attributes must match the file
        "image_alt": "People in the dark watching a Pac-Man maze shown several feet tall on a blue wall",
        "image_caption": 'Pac-Man at The Art of Video Games exhibition. Photo: Blake Patterson, <a href="https://creativecommons.org/licenses/by/2.0" target="_blank" rel="noopener noreferrer">CC BY 2.0<span class="visually-hidden"> (opens in a new tab)</span></a>, cropped, via <a href="https://commons.wikimedia.org/wiki/File:The_Art_of_Video_Games_2012_(6848237506).jpg" target="_blank" rel="noopener noreferrer">Wikimedia Commons<span class="visually-hidden"> (opens in a new tab)</span></a>',
    },
}
# The Video Game Articles landing page (Mark, 21 Dec 2026): a level above the "video-game-articles" category, which is now
# called Top 10 Bestselling Games. The articles keep their addresses (blog/video-game-articles/...); this page is blog/video-games/.
VGA_LANDING = {
    "slug": "video-games",
    "category": "video-game-articles",
    "label": "Video Game Articles",
    "description": "Articles about the games themselves: top-10 lists of the best-selling games on classic consoles, with more articles to come.",
    "menu_blurb": "Top-10 lists and the classic games behind them",
    "intro": "Articles about the games themselves: what they were, who made them, how well they sold and what players and magazines thought of them. Every article lists its sources and the credit for every picture.",
    "body": [
        "The first series is Top 10 Bestselling Games: one article for each classic console, listing its ten best-selling games with their release dates, makers, sales and reviews.",
        "More articles about the games themselves will be added here over time.",
    ],
    "image": "images/blog/vga-landing-nintendo-power.webp",
    "image_size": (720, 540),
    "image_third": True,
    "image_alt": "Rows of Nintendo Power magazines in plastic wrap lying on a table, with a yellow cover showing Mario in front",
    "image_caption": 'Photo: <a href="https://unsplash.com/@diggdomino" target="_blank" rel="noopener noreferrer">Aaron Douglas<span class="visually-hidden"> (opens in a new tab)</span></a>, <a href="https://unsplash.com/license" target="_blank" rel="noopener noreferrer">Unsplash License<span class="visually-hidden"> (opens in a new tab)</span></a>, cropped, via <a href="https://unsplash.com/photos/many-vintage-nintendo-power-magazines-displayed-on-a-table-q-IBGOMoNpQ" target="_blank" rel="noopener noreferrer">Unsplash<span class="visually-hidden"> (opens in a new tab)</span></a>',
}
# The console cards on the Top 10 Bestselling Games page, in this order (Mark, 21 Dec 2026). A new top-10 article not listed here is added at the end.
VGA_CONSOLES = [("biggest-master-system-games", "Sega Master System"), ("best-selling-mega-drive-games", "Sega Mega Drive"),
                ("best-selling-nes-games", "Nintendo NES"), ("best-selling-snes-games", "Super Nintendo"),
                ("best-selling-game-boy-games", "Game Boy"), ("best-selling-nintendo-64-games", "Nintendo 64"),
                ("best-selling-playstation-1-games", "PlayStation 1"),
                ("best-selling-playstation-2-games", "PlayStation 2"),
                ("best-selling-gamecube-games", "GameCube"),
                ("best-selling-game-gear-games", "Game Gear"),
                ("best-selling-sega-saturn-games", "Sega Saturn"),
                ("best-selling-dreamcast-games", "Dreamcast"),
                ("best-selling-atari-2600-games", "Atari 2600"),
                ("biggest-pc-engine-games", "PC Engine"),
                ("best-selling-video-games-of-all-time", "All-Time Best Sellers")]   # every console together, kept last (Mark, 24 Dec 2026)
# Card photo used instead of the article's own top picture (file, alt text). Mark, 21 Dec 2026.
VGA_CARD_IMAGES = {
    "best-selling-mega-drive-games": ("images/blog/vga-card-mega-drive.webp",
                                      "A black Sega Mega Drive console with 16-BIT in gold letters on top and a black three-button controller beside it"),
}


VGA_SERIES = ("video-game-articles", "highest-grossing-games", "games-that-made-history")   # series shown on the Video Game Articles page


def series_only():
    """Series listed only on the Video Game Articles page, not as landing pages of their own."""
    return set(VGA_SERIES) - {VGA_LANDING["category"]}


def vga_landing_url(root=""):
    return f'{root}blog/{VGA_LANDING["slug"]}/index.html'


def vga_crumb_mid(key):
    """The extra breadcrumb level for the Top 10 Bestselling Games category and its articles (pages at blog/<key>/)."""
    return f'<a href="../{VGA_LANDING["slug"]}/index.html">{VGA_LANDING["label"]}</a> / ' if key in VGA_SERIES else ""


# Previous / Next on the section landing pages, in header menu order: (rel, label, title, href from that page).
def news_pager(key):
    """Previous / next on a news section page: Home, then each news section that is live (NEWS_SECTIONS order), then Blog."""
    chain = ([("Home", "../index.html")]
             + [(NEWS_SECTIONS[k]["label"], f"../{k}/index.html") for k in NEWS_SECTIONS if k in LIVE_SECTIONS]
             + [("Blog", "../blog/index.html")])
    at = chain.index((NEWS_SECTIONS[key]["label"], f"../{key}/index.html"))
    return [("prev", "Previous", *chain[at - 1]), ("next", "Next", *chain[at + 1])]


BLOG_PAGER = [("prev", "Previous", "Gaming News", "../gaming/index.html"), ("next", "Next", "Computing History", "computing-history/index.html")]
HISTORY_PAGERS = {
    "computing-history": [("prev", "Previous", "Blog", "../index.html"), ("next", "Next", "Gaming History", "../gaming-history/index.html")],
    "gaming-history": [("prev", "Previous", "Computing History", "../computing-history/index.html"), ("next", "Next", "Video Game Articles", "../video-games/index.html")],
}


def landing_pager(links):
    """Previous / next buttons at the foot of a landing page. `links` holds (rel, label, title, href) tuples."""
    buttons = []
    for rel, label, title, href in links:
        text = f'<span class="guide-nav-text"><span class="guide-nav-label">{label}</span><span class="guide-nav-title">{esc(title)}</span></span>'
        if rel == "prev":
            buttons.append(f'<a class="guide-nav-link guide-nav-prev" href="{href}" rel="prev">{ARROW_LEFT}{text}</a>')
        else:
            buttons.append(f'<a class="guide-nav-link guide-nav-next" href="{href}" rel="next">{text}{ARROW_RIGHT}</a>')
    return f'<nav class="guide-nav" aria-label="Previous and next pages">{"".join(buttons)}</nav>\n' if buttons else ""


def vga_series_card(key):
    """One series on the Video Game Articles page: picture, label, number of articles and a button."""
    category = BLOG_CATEGORIES[key]
    n = sum(1 for p in BLOG["posts"] if p["category"] == key)
    count = f"A series of {plural(n, 'article')}" if n else "A series, first article coming soon"
    if key == VGA_LANDING["category"]:
        count += ", one for each console and one for all time"
    href = f"../{key}/index.html"
    return ('<div class="series">'
            f'<a class="series-pic" href="{href}" tabindex="-1" aria-hidden="true"><img src="../../{category["image"]}" alt="" width="720" height="540"></a>'
            f'<div class="series-body"><p class="story-meta"><span class="cat cat--top10">Article series</span></p><h2 id="series-{key}"><a href="{href}">{esc(category["label"])}</a></h2>'
            f'<p class="story-meta">{count}</p><p>{esc(category["description"])}</p>'
            f'<a class="lx-btn lx-btn--solid" href="{href}">{"See the whole series" if n else "See the series"}</a></div></div>')


def vga_landing_content():
    crumb = f'<a href="../../index.html">Home</a> / <a href="../index.html">Blog</a> / <span aria-current="page">{VGA_LANDING["label"]}</span>'
    cards = ('<section class="lx-sec" aria-label="Article series"><div class="lx-in"><div class="series-grid">'
             f'{"".join(vga_series_card(key) for key in VGA_SERIES)}</div></div></section>')
    return landing_page(
        crumb, f'{landing_band(crumb, VGA_LANDING["label"], esc(VGA_LANDING["intro"]), VGA_LANDING["image"], VGA_LANDING["image_alt"], VGA_LANDING["image_caption"], "../../")}'
        f'{blog_tabs(VGA_LANDING["slug"], "../")}',
        cards, blog_side(VGA_LANDING["slug"], "../"), side_class=" lx-layout--blog"
    )


GENRE_ART_CATEGORIES = set()   # no category may use drawn SVG genre scenes any more (Mark, 20 Dec 2026: photos only)
BLOG = {"posts": []}   # filled by main(): every article, newest first. The menus, home page, site map and search read it.


def load_blog():
    """Every article under content/blog, newest first. The build stops with a message if a file is wrong."""
    posts = []
    for key in BLOG_CATEGORIES:
        folder = BLOG_DIR / key
        for file in sorted(folder.glob("*.html")) if folder.exists() else []:
            name = f"content/blog/{key}/{file.name}"
            if not BLOG_SLUG.match(file.stem):
                sys.exit(f"Build stopped. {name}: the file name must be lower-case words joined by hyphens, such as history-of-atari.html")
            text = file.read_text(encoding="utf-8")
            found = BLOG_META.match(text)
            if not found:
                sys.exit(f'Build stopped. {name}: the file must start with a <!--blog {{"title": ..., "summary": ..., "published": "YYYY-MM-DD", "image": ...}} --> comment')
            try:
                meta = json.loads(found.group(1))
                published = date.fromisoformat(meta["published"])
                updated = date.fromisoformat(meta.get("updated", meta["published"]))
                title, summary, image = meta["title"].strip(), meta["summary"].strip(), meta["image"].strip()
            except (ValueError, KeyError) as error:
                sys.exit(f"Build stopped. {name}: the <!--blog --> comment is not valid ({error})")
            body = text[found.end():]
            if not title or not summary or len(title) > 70 or not 90 <= len(summary) <= 170:
                sys.exit(f"Build stopped. {name}: the title must be 1 to 70 characters and the summary 90 to 170 characters (it becomes the search-result description)")
            if not (ROOT / image).exists() or not image.startswith("images/blog/") or image.endswith(".svg"):
                sys.exit(f"Build stopped. {name}: image must be a photo file under images/blog/ (no drawn SVG pictures in the blog)")
            # Drawn SVG is blocked in blog articles, except small icons marked class="ghost-icon" (Mark's override, 10 Dec 2026).
            body_no_icons = re.sub(r'<svg class="ghost-icon".*?</svg>', '', body, flags=re.S)
            # Mark's request (19 Dec 2026): Video Game Articles may also use original genre scenes drawn by ComputeLounge,
            # as SVG files in images/blog/genre/, in a figure marked class="lesson-figure genre-art" (no game characters).
            if key in GENRE_ART_CATEGORIES:
                body_no_icons = re.sub(r'<figure class="lesson-figure genre-art"[^>]*>.*?</figure>', '', body_no_icons, flags=re.S)
            if "<svg" in body_no_icons or re.search(r'src="[^"]+\.svg"', body_no_icons):
                sys.exit(f"Build stopped. {name}: blog articles use photos, not drawn SVG pictures")
            figures = BLOG_FIGURE.findall(body)
            if not figures:
                sys.exit(f"Build stopped. {name}: an article needs at least one picture")
            for figure in figures:
                if "genre-art" in figure and key in GENRE_ART_CATEGORIES:
                    if not re.search(r'alt="[^"]{25,}"', figure) or "Illustration:" not in figure or not re.search(r'src="[^"]*images/blog/genre/[a-z0-9-]+\.svg"', figure):
                        sys.exit(f"Build stopped. {name}: a genre illustration needs alt text of 25+ characters, an 'Illustration:' caption and an SVG from images/blog/genre/")
                    continue
                if not re.search(r'alt="[^"]{25,}"', figure) or not re.search(r"(Photo|Image):", figure) or "https://" not in figure:
                    sys.exit(f"Build stopped. {name}: every picture needs alt text of at least 25 characters and a caption crediting the photo (Photo: Name, licence, via Wikimedia Commons) with links")
            if 'id="sources"' not in body or body.count("<li id=\"src-") < 3:
                sys.exit(f'Build stopped. {name}: the article needs a Sources list: <h2 id="sources">Sources</h2> and an <ol> of <li id="src-1"> ... items')
            for cited in set(re.findall(r'href="#src-(\d+)"', body)):
                if f'id="src-{cited}"' not in body:
                    sys.exit(f"Build stopped. {name}: the citation [{cited}] has no matching source in the Sources list")
            body = BLOG_H2.sub(lambda m: m.group(0) if m.group(1) else f'<h2 id="{slug(plain_text(m.group(2)))}">{m.group(2)}</h2>', body)
            words = len(re.sub(r"<[^>]+>", " ", body).split())
            posts.append({"id": file.stem, "category": key, "title": title, "summary": summary, "image": image,
                          "image_alt": meta.get("image_alt", title), "published": published, "updated": updated,
                          "keywords": meta.get("keywords", ""), "body": body, "words": words,
                          "minutes": max(1, round(words / 200))})
    return sorted(posts, key=lambda p: (p["published"], p["title"]), reverse=True)


def blog_url(post):
    return f"blog/{post['category']}/{post['id']}.html"


BLOG_ICONS = {
    "all": "M12 6.5C10.5 5 8 4.5 4 4.5v13c4 0 6.5.5 8 2 1.5-1.5 4-2 8-2v-13c-4 0-6.5.5-8 2zM12 6.5v13",
    "computing-history": "M3 12a9 9 0 1 0 3-6.7M3 4v4h4M12 7v5l3 2",
    "computing-history-timeline": "M2 12h20M5 12V8M10 12v4M15 12V8M20 12v4M5 6.5h.01M10 17.5h.01M15 6.5h.01M20 17.5h.01",
    "gaming-history-timeline": "M2 20h20M6 20v-2M12 20v2M18 20v-2M7 5h10a3 3 0 0 1 3 3v1.5a2.5 2.5 0 0 1-4.6 1.4L14.5 10h-5l-.9 0.9A2.5 2.5 0 0 1 4 9.5V8a3 3 0 0 1 3-3zM8.5 6.5v3M7 8h3M15.5 7.5h.01M17 9h.01",
    "video-game-articles": "M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0zM7 6H4v1a3 3 0 0 0 3 3M17 6h3v1a3 3 0 0 1-3 3",
    "gaming-history": "M6 8h12a4 4 0 0 1 4 4v2a3 3 0 0 1-5.5 1.6L15.5 14h-7l-1 1.6A3 3 0 0 1 2 14v-2a4 4 0 0 1 4-4zM7 10.5v3M5.5 12h3M16 11.5h.01M18 13h.01",
    # The News menu cards: a chip for Tech News, a spark for AI News, the same game controller as Gaming History for Gaming News.
    "news": "M9 3v2M15 3v2M9 19v2M15 19v2M3 9h2M3 15h2M19 9h2M19 15h2M7 5h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM9 9h6v6H9z",
    "ai-news": "M10 3l1.8 5.2L17 10l-5.2 1.8L10 17l-1.8-5.2L3 10l5.2-1.8zM18 15v6M15 18h6",
    "gaming": "M6 8h12a4 4 0 0 1 4 4v2a3 3 0 0 1-5.5 1.6L15.5 14h-7l-1 1.6A3 3 0 0 1 2 14v-2a4 4 0 0 1 4-4zM7 10.5v3M5.5 12h3M16 11.5h.01M18 13h.01",
}


def blog_card(href, key, title, blurb):
    icon = BLOG_ICONS.get(key, BLOG_ICONS["all"])
    return (f'<a class="nav-chip nav-tool" href="{href}"><svg class="tool-ico" viewBox="0 0 24 24" aria-hidden="true" '
            f'focusable="false"><path d="{icon}"/></svg><span class="nav-tool-text"><span class="nav-tool-name">{esc(title)}</span>'
            f'<span class="nav-tool-blurb">{esc(blurb)}</span></span></a>')


# The Blog menu rows (header panel and phone menu). Each row lists blog category keys; "timelines" means every live timeline.
# A category that does not exist yet, or has no articles, is left out, and a row with nothing in it is left out
# (Video Game Articles shows once a "video-game-articles" category is added to BLOG_CATEGORIES and has an article).
BLOG_MENU_ROWS = [
    ("Computer and Gaming History", ("computing-history", "gaming-history")),
    ("Historical Timelines", ("timelines",)),
    ("Video Game Articles", ("video-game-articles",)),
]


def blog_menu_rows(root):
    """[(row heading, [(href, icon key, title, blurb), ...]), ...] for the Blog menu, leaving out empty rows."""
    with_posts = {post["category"] for post in BLOG["posts"]}
    rows = []
    for heading, keys in BLOG_MENU_ROWS:
        links = []
        for key in keys:
            if key == "timelines":
                links += [(f"{root}{timeline_url(tl)}", tl["slug"], tl["title"], tl["menu_blurb"]) for tl in live_timelines()]
            elif key in BLOG_CATEGORIES and key in with_posts:
                links.append((f"{root}blog/{key}/index.html", key, BLOG_CATEGORIES[key]["label"],
                              BLOG_CATEGORIES[key].get("menu_blurb", BLOG_CATEGORIES[key]["description"])))
        if links:
            rows.append((heading, links))
    return rows


def blog_nav_group(root, nav_active):
    """The Blog entry in the tablet and larger header, in the same split style as the School Lessons and Tools panels.
    On desktop the left column has an "All Blog Posts" row (a link to the Blog page; on the right, a card for the Blog
    page, then every category and timeline landing page under a heading for its group, like PDF Tools) and a row for each group in BLOG_MENU_ROWS. Tablets and browsers
    without JavaScript show every group in columns; the repeated cards in the All Blog Posts group are hidden there."""
    current = " is-current" if nav_active == "blog" else ""
    rows = blog_menu_rows(root)
    group = lambda heading, cards: f'<div class="nav-tool-group"><p class="nav-tool-heading">{esc(heading)}</p>{"".join(cards)}</div>'
    # All Blog Posts: the Blog page card, then a heading for each group (the same headings as the rows) with its cards.
    # The headed groups repeat the rows' cards for the desktop panel only, so tablets and no-JavaScript show each link once.
    every = group("All Blog Posts", [blog_card(f"{root}blog/index.html", "all", "All Blog", "Every article, newest first")])
    every += "".join(group(heading, [blog_card(*link) for link in links]).replace('class="nav-tool-group"', 'class="nav-tool-group nav-blog-dup"', 1)
                     for heading, links in rows)
    items = [("nav-blog-all", "All Blog Posts", True, every)]
    items += [(f"nav-blog-{slug(heading)}", heading, False, group(heading, [blog_card(*link) for link in links]))
              for heading, links in rows]
    # Each row is also a link to its own landing page (BLOG_GROUP_PAGES, or the Video Game Articles page)
    hrefs = {"nav-blog-all": f"{root}blog/index.html"}
    for heading, links in rows:
        hrefs[f"nav-blog-{slug(heading)}"] = f"{root}blog/index.html"   # a row with no page of its own goes to the Blog page
        if heading in BLOG_GROUP_PAGES:
            hrefs[f"nav-blog-{slug(heading)}"] = blog_group_url(heading, root)
        if heading == VGA_LANDING["label"]:   # the row on the left goes to the Video Game Articles page, its card (Top 10 Bestselling Games) to that page (Mark, 21 Dec 2026)
            hrefs[f"nav-blog-{slug(heading)}"] = vga_landing_url(root)
    return (f'<div class="nav-group nav-group--wide">'
            f'<button class="nav-chip nav-group-btn{current}" type="button" aria-expanded="false" '
            f'aria-controls="nav-group-blog"><span>Blog</span>{CHEVRON}</button>'
            + split_panel("nav-group-blog", "nav-group-panel--tools nav-group-panel--split", items,
                          list_class="nav-split-list--tools nav-split-list--stack", hrefs=hrefs, grouped=("nav-blog-all",))
            + '</div>')


def blog_drawer_group(root, nav_active):
    """The Blog entry in the phone menu: All Blog Posts, then a list that opens for each group. A group with its own page has that link first."""
    inner = [drawer_link(f"{root}blog/index.html", "All Blog Posts", False, " drawer-sub")]
    for heading, links in blog_menu_rows(root):
        rows = []
        if heading == VGA_LANDING["label"]:
            rows.append(drawer_link(vga_landing_url(root), f"All {heading}", False, " drawer-sub"))
        if heading in BLOG_GROUP_PAGES:
            rows.append(drawer_link(blog_group_url(heading, root), f"All {heading}", False, " drawer-sub"))
        rows += [drawer_link(href, title, False, " drawer-sub") for href, _, title, _ in links]
        inner.append(drawer_sublist(heading, "".join(rows)))
    return drawer_main("blog", "Blog", "".join(inner))


# One line under each News menu name (the Tech News, AI News and Gaming News cards in the header panel).
NEWS_MENU_BLURBS = {
    "news": "Weekly technology stories in plain English",
    "ai-news": "Weekly AI stories in plain English",
    "gaming": "Weekly gaming stories in plain English",
}


def news_nav_group(root, nav_active):
    """The News entry in the tablet and larger header: a button that opens a panel with a card for each news section
    (Tech News, AI News, Gaming News), in the same style as the Blog panel."""
    current = " is-current" if nav_active in NEWS_SECTIONS else ""
    panel = [blog_card(f"{root}{key}/index.html", key, NEWS_SECTIONS[key]["label"], NEWS_MENU_BLURBS[key])
             for key in NEWS_SECTIONS if key in LIVE_SECTIONS]
    return (f'<div class="nav-group">'
            f'<button class="nav-chip nav-group-btn{current}" type="button" aria-expanded="false" '
            f'aria-controls="nav-group-news"><span>News</span>{CHEVRON}</button>'
            f'<div class="nav-group-panel nav-group-panel--list" id="nav-group-news">{"".join(panel)}</div></div>')


def news_drawer_group(root, nav_active):
    """The News entry in the phone menu: a closed group with a link for each news section."""
    inner = [drawer_link(f"{root}{key}/index.html", NEWS_SECTIONS[key]["label"], nav_active == key, " drawer-sub")
             for key in NEWS_SECTIONS if key in LIVE_SECTIONS]
    return drawer_main("news", "News", "".join(inner))


# ---------- Game Vault: a section that keeps old open source games playable in the browser ----------
# The section name, the header label and the address are set here, so renaming the section later means changing this one place.

# Menu icon for each game (a 24 x 24 stroke path, same style as the other menus). "all" is the game controller.
GAME_ICONS = {
    "all": BLOG_ICONS["gaming"],
    "colossal-cave-adventure": "M9 3h6M10 3v2M14 3v2M8 7h8l1 3v8a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2v-8zM7 10h10M10 13h4M10 16h4",
    "zork-1": "M4 10a4 4 0 0 1 8 0v5H4zM8 6h9a4 4 0 0 1 4 4v5h-9M12 15v6M15 10V6h3",   # a mailbox with its flag up
    "play-against-deep-blue": "M6 3h3v2h2V3h2v2h2V3h3v4l-2 2v6h2v3H6v-3h2v-6L6 7zM4 20h16",   # a chess rook (castle) on its base
}
BLOG_ICONS.update(GAME_ICONS)   # blog_card() looks icons up in BLOG_ICONS, so the Game Vault cards can share it


def load_games():
    """Games listed in content/games/games.json, each with its page body from content/games/<id>.html."""
    listing = GAMES_DIR / "games.json"
    if not listing.exists():
        return []
    games = json.loads(listing.read_text(encoding="utf-8"))
    for game in games:
        game["body"] = (GAMES_DIR / f"{game['id']}.html").read_text(encoding="utf-8")
    return games


def games_nav_group(root, nav_active):
    """The Game Vault entry in the tablet and larger header: a button that opens a panel with a card for each game
    (same panel style as the Blog and News menus)."""
    current = " is-current" if nav_active == "games" else ""
    panel = [blog_card(f"{root}{GAME_VAULT_DIR}/index.html", "all", f"All of the {GAME_VAULT_NAME}", "Every game in the collection")]
    panel += [blog_card(f"{root}{GAME_VAULT_DIR}/{g['id']}.html", g["id"], g["title"], g["blurb"]) for g in GAMES]
    return (f'<div class="nav-group">'
            f'<button class="nav-chip nav-group-btn{current}" type="button" aria-expanded="false" '
            f'aria-controls="nav-group-games"><span>{esc(GAME_VAULT_NAME)}</span>{CHEVRON}</button>'
            f'<div class="nav-group-panel nav-group-panel--list" id="nav-group-games">{"".join(panel)}</div></div>')


def games_drawer_group(root, nav_active):
    """The Game Vault entry in the phone menu: a closed group with a link to the section and to each game."""
    inner = [drawer_link(f"{root}{GAME_VAULT_DIR}/index.html", f"All of the {GAME_VAULT_NAME}", False, " drawer-sub")]
    inner += [drawer_link(f"{root}{GAME_VAULT_DIR}/{g['id']}.html", g["title"], False, " drawer-sub") for g in GAMES]
    return drawer_main("games", GAME_VAULT_NAME, "".join(inner))


def games_index_content():
    """The Game Vault landing page: one card for the title and introduction, then a card for each game."""
    crumb = f'<a href="../index.html">Home</a> / <span aria-current="page">{esc(GAME_VAULT_NAME)}</span>'
    cards = "".join(
        f'<a class="card card-link" href="{g["id"]}.html"><div class="card-head"><div>'
        f'<p class="card-label">{esc(g["tag"])} &middot; {esc(g["year"])}</p>'
        f'<h3 class="card-title">{esc(g["title"])}</h3></div></div>'
        f'<p class="card-text">{esc(g["card_text"])}</p></a>' for g in GAMES)
    return (
        '<div class="course-card course-card--split tools-intro">'
        f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
        f'<section class="intro"><h1>{esc(GAME_VAULT_NAME)}</h1><p class="lead">{esc(GAME_VAULT_INTRO)}</p></section></div>'
        '<div class="course-card course-card--split tools-cat"><h2 class="section-title">Games you can play now</h2>'
        f'<div class="grid">{cards}</div></div>'
        '<div class="course-card course-card--split tools-cat"><h2 class="section-title">About the collection</h2>'
        '<p>The Game Vault is for games that people shared freely and that deserve to stay playable. Every game here is open source, '
        'which means its authors allow it to be copied and played. Each page gives credit to the people who made the game and shows its licence.</p>'
        '<p>The games run inside the page. Nothing is installed, nothing is sent to a server and you do not need an account.</p>'
        f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p></div>')


def game_page_content(game):
    """One game page: a card with the breadcrumb, title and summary, then the information and the game (content/games/<id>.html)."""
    crumb = (f'<a href="../index.html">Home</a> / <a href="index.html">{esc(GAME_VAULT_NAME)}</a> / '
             f'<span aria-current="page">{esc(game["title"])}</span>')
    return (
        '<div class="gv-layout">\n<article class="lesson">\n'
        '<section class="lesson-card lesson-head tool-card gv-card">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n'
        f'<h1>{esc(game["title"])}</h1>\n'
        f'<p class="lead no-clamp">{esc(game["summary"])}</p>\n'
        f'<hr class="tool-divider">\n{game["body"]}\n<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n</section>\n'
        '</article>\n</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>')


def game_json_ld(game):
    """schema.org VideoGame markup for a game page."""
    data = {"@context": "https://schema.org", "@type": "VideoGame", "name": game["title"],
            "url": f"{SITE_URL}/{GAME_VAULT_DIR}/{game['id']}.html", "description": game["description"],
            "genre": game["tag"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
            "applicationCategory": "Game", "operatingSystem": "Any (runs in a web browser)",
            "inLanguage": "en-GB", "datePublished": game["year"],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": "Compute Lounge"}}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n  '


def game_scripts(game):
    """The stylesheets and scripts of a game page, in order: the game's styles (css/) first, then its scripts (js/),
    where the game engine comes before the page's player. Both lists are optional."""
    styles = "".join(f'<link rel="stylesheet" href="../css/{name}">\n  ' for name in game.get("styles", []))
    scripts = "".join(f'<script src="../js/{name}" defer></script>\n  ' for name in game.get("scripts", []))
    return styles + scripts



# ---------- Code with Tobbo (/blocks-course/): block coding for ages 4 to 5 (plan: project doc claude/blocks-course-plan.md) ----------
# Children tap picture blocks (arrows, present, repeat) to make Tobbo the Penguin's code, then press Go. The game runs in
# js/blocks-course.js; each section page holds its puzzles as JSON. content/blocks-course/course.json lists the sections;
# a section with no "file" is shown as Coming soon. Every puzzle is checked here when the site is built: its solution
# must reach the goal and its starter blocks must not (bc_simulate is the same rules as simulate() in js/blocks-course.js).
BLOCKSCOURSE = {}
BLOCKSCOURSE2 = {}     # Tobbo's Coding Quest (/blocks-course-2/), ages 6 to 7: same engine, limits from its course.json
BLOCKSCOURSE3 = {}     # Tobbo's Polar Expedition (/blocks-course-3/), ages 8 to 9: same engine; Tobbo turns ("facing" puzzles)
BLOCKSCOURSE4 = {}     # Tobbo's Game Workshop (/blocks-course-4/), ages 9 to 10: the child makes games ("kind": "game", js/blocks-game.js)
BC_DIR = ROOT / "content" / "blocks-course"
# Limits a course can raise in its course.json ("max_grid", "repeat_max", "nest", "max_blocks"). Code with Tobbo uses these.
BC_DEFAULTS = {"max_grid": 6, "repeat_max": 9, "nest": 0, "max_blocks": 14}
BC_RULES = dict(BC_DEFAULTS)        # the limits of the course being loaded (set by load_blocks_course)
BC_MOVES = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
BC_CODE_BLOCKS = set(BC_MOVES) | {"gift", "repeat", "magic"}   # "magic": run the puzzle's own move (routine), Tobbo's Coding Quest Section 3
# Tobbo's Coding Quest Section 4: "if" blocks. Puzzle JSON {"if": "right", "see": "snowman", "do": [...]}: when the next
# square that way holds the thing, Tobbo does the blocks inside. The palette block is "if-snowman" or "if-gift".
BC_IF_SEE = {"snowman", "gift"}
BC_CODE_BLOCKS |= {"if-" + s for s in BC_IF_SEE}
# Tobbo's Coding Quest Section 5: a counter. "count" adds one to it; {"repeat": "counter", "do": [...]} repeats its inside as
# many times as the counter says (palette block "repeat-counter"). A puzzle with "count": "gift" also needs the counter
# to match the presents Tobbo picked up at the end.
BC_CODE_BLOCKS |= {"count", "repeat-counter"}
# Tobbo's Polar Expedition: a puzzle with "facing" (up, right, down or left) is a turning puzzle. "forward" goes one square
# the way Tobbo faces; the turn blocks turn Tobbo a quarter turn on the spot. Such a puzzle has no up/down/left/right blocks.
BC_CLOCK = ["up", "right", "down", "left"]
BC_TURNS = {"turn-left": 3, "turn-right": 1}
BC_CODE_BLOCKS |= {"forward"} | set(BC_TURNS)
# Section 2: {"until": "snowman", "do": [...]} asks, does the inside and asks again until the answer is yes: a snowman ahead,
# the edge of the snow ahead, or Tobbo is at the tree (palette blocks "until-snowman", "until-edge", "until-tree").
# In turning puzzles an if block looks ahead and has an else: {"if": "ahead", "see": "snowman", "do": [...], "else": [...]}.
BC_UNTIL_SEE = {"snowman", "edge", "tree"}
BC_AHEAD_SEE = BC_IF_SEE | {"edge"}
BC_CODE_BLOCKS |= {"until-" + s for s in BC_UNTIL_SEE} | {"if-edge"}
BC_MOST_CHECKS = 1000      # repeat until: more questions than this in one run counts as "never stops" (MOST_CHECKS in the JS)
# Section 4: the magic move with a number. {"magic": 3} in Tobbo's code gives the move the number 3; {"repeat": "number", "do": [...]}
# in the move repeats that many times (palette blocks "magic-number" and "repeat-number", always together).
BC_CODE_BLOCKS |= {"magic-number", "repeat-number"}
BC_MOST_NUMBER = 8         # the biggest number a move can be given (mostFor in the JS)
# Section 5: a puzzle (or each of its maps) with "power": 3 has a power number that starts at 3 (0 to 9). power-up adds one, power-down
# takes one away; {"until": "zero"} and {"if": "ahead", "see": "zero"} ask if the power is 0 (palette blocks "until-zero" and "if-zero").
BC_POWER = {"power-up": 1, "power-down": -1}
BC_MOST_POWER = 9          # MOST_POWER in the JS
BC_UNTIL_SEE |= {"zero"}
BC_AHEAD_SEE |= {"zero"}
BC_CODE_BLOCKS |= set(BC_POWER) | {"until-zero", "if-zero"}
# Section 5 event puzzles: action blocks and the picture that does each one ("sky" = the whole board). Same as ACTION in the JS.
BC_ACTIONS = {"jump": "pip", "dance": "pip", "sing": "pip", "ring": "bell", "lights": "tree", "snow": "sky"}
BC_EVENTS = {"pip", "bell", "tree", "snowman"}        # things a child can tap to run their code
BC_NUMBER_BLOCKS = {"score": {"score-up", "if-score", "win"}, "lives": {"lose-life", "if-lives", "game-over"}, "dice": {"roll", "if-dice"}}     # Tobbo's Game Workshop Sections 3 and 4
BC_TWO = {"if-and": "two", "if-or": "two", "if-not": "not"}      # Section 5: two questions in one if block, or one question turned round; the puzzle's "ask" says what they are about
BC_RANDOM = {"new-gift", "roll"}      # Section 4: blocks that use random numbers
BC_BLOCKS = BC_CODE_BLOCKS | set(BC_ACTIONS) | {"back-to-start", "score-up", "lose-life", "win", "game-over"} | BC_RANDOM     # only in games (js/blocks-game.js)
BC_THINGS = {"snowman", "ice", "star", "bell"}       # snowman and ice block the way; a star is a bonus; a bell is for events
BC_STICKERS = {"hat", "snowflake", "magnifier", "tree", "bell", "medal",
               "compass", "loops", "magic", "signpost", "abacus", "sleigh",     # Tobbo's Coding Quest
               "turn", "flag", "fork", "dial", "power", "mountain",     # Tobbo's Polar Expedition
               "gamepad", "seal", "trophy", "dice", "switches", "toolbox"}     # Tobbo's Game Workshop


def bc_kids(block):
    """Every block inside a box: an if / else has two lists; a magic block with a number has none."""
    return block.get("do", []) + block.get("else", [])


def bc_flatten(program, routine=None, num=0):
    """The blocks in the order they run: a repeat block runs its inside n times; a magic block runs the routine.
    num: the number the magic move was given (a magic block with a number is a "call" step too, as in the JS)."""
    out = []
    for block in program:
        if isinstance(block, dict) and "if" in block:    # static view (blocks used): the if block, then its inside once
            out += ["if-" + block["see"]] + bc_flatten(bc_kids(block), routine)
        elif isinstance(block, dict) and "until" in block:
            out += ["until-" + block["until"]] + bc_flatten(block["do"], routine)
        elif isinstance(block, dict) and block.get("repeat") == "counter":    # static view: the block, then its inside once
            out += ["repeat-counter"] + bc_flatten(block["do"], routine)
        elif isinstance(block, dict) and "magic" in block:
            out += ["call"] + bc_flatten(routine or [], None, block["magic"])
        elif isinstance(block, dict):
            for _ in range(num if block["repeat"] == "number" else block["repeat"]):
                out += bc_flatten(block["do"], routine, num)
        elif block == "magic":
            out += bc_flatten(routine or [])
        else:
            out.append(block)
    return out


def bc_dicts(program):
    """Every box (repeat, repeat until, if) in a program, inner ones too."""
    return [d for b in program if isinstance(b, dict) for d in [b] + bc_dicts(bc_kids(b))]


def bc_uses_magic(program):
    return any("magic" in b or bc_uses_magic(bc_kids(b)) if isinstance(b, dict) else b == "magic" for b in program)


def bc_uses_if(program):
    """True for programs that run block by block: with an if, a repeat until or a repeat counter block (Section 5)."""
    return any(isinstance(b, dict) and ("if" in b or "until" in b or b.get("repeat") == "counter" or bc_uses_if(bc_kids(b))) for b in program)


def bc_used(program):
    """Every palette block a program needs: block names, "repeat" for a repeat, "if-snowman" / "if-gift" for an if."""
    out = set()
    for b in program:
        if isinstance(b, dict):
            out |= {"if-" + b["see"] if "if" in b else "until-" + b["until"] if "until" in b
                    else "magic-number" if "magic" in b else {"counter": "repeat-counter", "number": "repeat-number"}.get(b["repeat"], "repeat")} | bc_used(bc_kids(b))
        else:
            out.add(b)
    return out


def bc_boards(puzzle):
    """Section 4: a puzzle with "boards" (2 or 3 maps) is played on each map: the shared fields plus the map's own
    presents, things and tree. Same as boardOf() in js/blocks-course.js. A puzzle without boards is one map."""
    if not puzzle.get("boards"):
        return [puzzle]
    base = {k: v for k, v in puzzle.items() if k != "boards"}
    return [{**base, "presents": [], "things": [], "tree": None, **board} for board in puzzle["boards"]]


def bc_count(program):
    """How many blocks a child placed (a repeat block counts as one, plus the blocks inside it)."""
    return sum(1 + bc_count(bc_kids(b)) if isinstance(b, dict) else 1 for b in program)


def bc_simulate(puzzle, program, routine=None):
    """(True, "") when the program brings Tobbo to the goal, else (False, reason). Same rules as js/blocks-course.js.
    routine: the blocks of the child's magic move (Section 3 of Tobbo's Coding Quest)."""
    x, y = puzzle["pip"]
    cols, rows = puzzle["cols"], puzzle["rows"]
    presents = [tuple(p) for p in puzzle.get("presents", [])]
    blocked = {tuple(t["at"]) for t in puzzle.get("things", []) if t["type"] in ("snowman", "ice")}
    autopick = "gift" not in puzzle["blocks"]
    got = set()
    counter, num = puzzle.get("power", 0), 0        # num: the number the magic move was given
    face = puzzle.get("facing")
    if bc_uses_magic(program) and not routine:
        return False, "nomagic"

    def step(op):
        """Do one block; "" when it worked, else why Tobbo stopped."""
        nonlocal x, y, counter, face
        if op == "count":
            counter += 1
        elif op in BC_POWER:
            if not 0 <= counter + BC_POWER[op] <= BC_MOST_POWER:
                return "full" if counter else "nopower"
            counter += BC_POWER[op]
        elif op in BC_TURNS:
            face = BC_CLOCK[(BC_CLOCK.index(face) + BC_TURNS[op]) % 4]
        elif op in BC_MOVES or op == "forward":
            way = face if op == "forward" else op
            nx, ny = x + BC_MOVES[way][0], y + BC_MOVES[way][1]
            if not (0 <= nx < cols and 0 <= ny < rows):
                return "edge"
            if (nx, ny) in blocked:
                return "bump"
            x, y = nx, ny
            if autopick and (x, y) in presents:
                got.add((x, y))
        elif op == "gift":
            if (x, y) not in presents or (x, y) in got:
                return "nogift"
            got.add((x, y))
        return ""

    snowmen = {tuple(t["at"]) for t in puzzle.get("things", []) if t["type"] == "snowman"}
    checks = 0

    def sees(see, look):
        """One question about a square ("tree" asks about Tobbo's own square)."""
        if see == "edge":
            return not (0 <= look[0] < cols and 0 <= look[1] < rows)
        if see == "zero":
            return counter == 0
        if see == "tree":
            return bool(puzzle.get("tree")) and (x, y) == tuple(puzzle["tree"])
        return look in snowmen if see == "snowman" else look in presents and look not in got

    def until(b):
        """Repeat until: back in the same place, facing the same way with nothing new, means it can never stop."""
        nonlocal checks
        seen = set()
        while not sees(b["until"], (x + BC_MOVES[face][0], y + BC_MOVES[face][1])):
            now = (x, y, face, len(got), counter)
            if now in seen:
                return "forever"
            checks += 1
            if checks > BC_MOST_CHECKS:
                return "forever"
            seen.add(now)
            why = walk(b["do"])
            if why:
                return why
        return ""

    def walk(prog):
        """Programs with "if" run block by block, because the answer depends on where Tobbo is at that moment."""
        nonlocal num
        for b in prog:
            if isinstance(b, dict) and "if" in b:
                way = face if b["if"] == "ahead" else b["if"]
                look = (x + BC_MOVES[way][0], y + BC_MOVES[way][1])
                why = walk(b["do"] if sees(b["see"], look) else b.get("else", []))
            elif isinstance(b, dict) and "until" in b:
                why = until(b)
            elif isinstance(b, dict) and "magic" in b:
                num = b["magic"]
                why = walk(routine or [])
            elif isinstance(b, dict):
                times = {"counter": counter, "number": num}.get(b["repeat"], b["repeat"])     # the counter is read when the repeat starts
                why = next((w for _ in range(times) for w in [walk(b["do"])] if w), "")
            elif b == "magic":
                why = walk(routine or [])
            else:
                why = step(b)
            if why:
                return why
        return ""
    if bc_uses_if(program) or bc_uses_magic(program) and bc_uses_if(routine):     # the question can also be inside the magic move
        why = walk(program)
        if why:
            return False, why
    else:
        steps = bc_flatten(program, routine)
        if not steps:
            return False, "empty"
        for op in steps:
            why = step(op)
            if why:
                return False, why
    if len(got) < len(presents):
        return False, "notyet"
    if puzzle.get("count") == "gift" and counter != len(got):
        return False, "miscount"
    if puzzle.get("tree") and (x, y) != tuple(puzzle["tree"]):
        return False, "notree"
    return True, ""


def bc_program(raw, where, depth=1, routine=False):
    """Puzzle JSON writes a repeat as {"repeat": 3, "do": [...]}; check every block name, the repeat number and how deep
    repeats go inside each other (the course's "nest"; 0 = no limit). A routine cannot hold a magic block (no loops)."""
    out, most, nest = [], BC_RULES["repeat_max"], BC_RULES["nest"]
    for block in raw:
        if isinstance(block, dict) and ("until" in block or block.get("if") == "ahead"):     # turning puzzles (Tobbo's Polar Expedition)
            if "until" in block and (set(block) != {"until", "do"} or block["until"] not in BC_UNTIL_SEE):
                raise SystemExit(f"{where}: a repeat until block needs \"until\" ({sorted(BC_UNTIL_SEE)}) and \"do\"")
            if "if" in block and (set(block) != {"if", "see", "do", "else"} or block["see"] not in BC_AHEAD_SEE):
                raise SystemExit(f"{where}: an if / else block needs \"if\": \"ahead\", \"see\" ({sorted(BC_AHEAD_SEE)}), \"do\" and \"else\"")
            if nest and depth > nest:
                raise SystemExit(f"{where}: blocks go only {nest} deep inside each other")
            out.append({**block, **{k: bc_program(block[k], where, depth + 1, routine) for k in ("do", "else") if k in block}})
        elif isinstance(block, dict) and block.get("if") == "number" and "ask" in block:     # two questions, or one turned round (Tobbo's Game Workshop Section 5)
            ask, n = block["ask"], block["n"]
            if set(block) != {"if", "see", "ask", "n", "do"} or "if-" + block["see"] not in BC_TWO or len(ask) != len(n) or len(set(ask)) != (1 if block["see"] == "not" else 2) or len(ask) > 2 \
                    or any(s not in BC_NUMBER_BLOCKS or k not in range(10 if s == "score" else 6) for s, k in zip(ask, n)) or nest and depth > nest:
                raise SystemExit(f"{where}: an and / or question needs \"ask\" (two of score, lives and dice; one for not), \"n\" (a number for each) and \"do\", and goes only {nest} deep")
            out.append({**block, "do": bc_program(block["do"], where, depth + 1, routine)})
        elif isinstance(block, dict) and block.get("if") == "number":     # a question about the score or the lives (js/blocks-game.js)
            if set(block) != {"if", "see", "n", "do"} or block["see"] not in BC_NUMBER_BLOCKS or block["n"] not in range(10 if block["see"] == "score" else 6) or nest and depth > nest:
                raise SystemExit(f"{where}: a number question needs \"see\" (score, lives or dice), \"n\" (0 to 9, lives and dice 0 to 5) and \"do\", and goes only {nest} deep")
            out.append({**block, "do": bc_program(block["do"], where, depth + 1, routine)})
        elif isinstance(block, dict) and "if" in block:     # an if block sits inside others like a repeat (same nest limit)
            if set(block) != {"if", "see", "do"} or block["if"] not in BC_MOVES or block["see"] not in BC_IF_SEE:
                raise SystemExit(f"{where}: an if block needs \"if\" (up, down, left or right), \"see\" ({sorted(BC_IF_SEE)}) and \"do\"")
            if nest and depth > nest:
                raise SystemExit(f"{where}: blocks go only {nest} deep inside each other")
            out.append({"if": block["if"], "see": block["see"], "do": bc_program(block["do"], where, depth + 1, routine)})
        elif isinstance(block, dict) and "magic" in block:     # my move with a number (Tobbo's Polar Expedition Section 4)
            if routine or set(block) != {"magic"} or not isinstance(block["magic"], int) or not 2 <= block["magic"] <= BC_MOST_NUMBER:
                raise SystemExit(f"{where}: a magic move with a number is {{\"magic\": 2 to {BC_MOST_NUMBER}}}, in Tobbo's code only")
            out.append(block)
        elif isinstance(block, dict):
            if set(block) != {"repeat", "do"} or not (block["repeat"] == "counter" or routine and block["repeat"] == "number" or isinstance(block["repeat"], int) and 2 <= block["repeat"] <= most):
                raise SystemExit(f"{where}: a repeat block needs \"repeat\" (2 to {most}, \"counter\", or \"number\" in a magic move) and \"do\"")
            if nest and depth > nest:
                raise SystemExit(f"{where}: repeats go only {nest} deep inside each other")
            out.append({"repeat": block["repeat"], "do": bc_program(block["do"], where, depth + 1, routine)})
        elif routine and block == "magic":
            raise SystemExit(f"{where}: the magic move cannot use itself")
        elif block in BC_BLOCKS - {"repeat", "repeat-counter", "repeat-number", "magic-number"} - {b for b in BC_CODE_BLOCKS if b.startswith(("if-", "until-"))}:
            out.append(block)
        else:
            raise SystemExit(f"{where}: unknown block {block!r}")
    return out


def bc_simulate_event(puzzle, src, script):
    """(True, "") when tapping src runs the right actions. Same rules as simulateEvent() in js/blocks-course.js."""
    run = bc_flatten(script)
    if not run:
        return False, "empty"
    if puzzle.get("free"):
        return True, ""
    want = bc_flatten(puzzle["solution"].get(src, []))
    if run[:len(want)] != want[:len(run)] or len(run) > len(want):
        return False, "wrong"
    if len(run) < len(want):
        return False, "missing"
    return True, ""


def bc_check_event_puzzle(puzzle, where):
    """Event puzzles: every thing to tap is on the grid, every action's picture is there, the solution works, the starter does not."""
    events = puzzle.get("events") or []
    if not events or not set(events) <= BC_EVENTS or len(set(events)) != len(events):
        raise SystemExit(f"{where}: \"events\" lists things to tap, from {sorted(BC_EVENTS)}")
    types = {t["type"] for t in puzzle.get("things", [])}
    on_grid = {"pip"} | types | ({"tree"} if puzzle.get("tree") else set()) | {"sky"}
    missing = [e for e in events if e not in on_grid]
    if missing:
        raise SystemExit(f"{where}: {missing} can be tapped but is not on the grid")
    if any(b not in set(BC_ACTIONS) | {"repeat"} for b in puzzle["blocks"]):
        raise SystemExit(f"{where}: event puzzles use action blocks {sorted(BC_ACTIONS)} and repeat")
    for b in puzzle["blocks"]:
        if b in BC_ACTIONS and BC_ACTIONS[b] not in on_grid:
            raise SystemExit(f"{where}: the {b} block needs a {BC_ACTIONS[b]} on the grid")
    raw = puzzle.get("solution")
    if not isinstance(raw, dict) or set(raw) != set(events):
        raise SystemExit(f"{where}: \"solution\" needs one list of blocks for each thing in \"events\"")
    solution = {src: bc_program(raw[src], where) for src in events}
    start = {src: bc_program((puzzle.get("start") or {}).get(src, []), where) for src in events}
    used = set()
    for prog in solution.values():
        used |= set(bc_flatten(prog)) | ({"repeat"} if any(isinstance(b, dict) for b in prog) else set())
    if not used <= set(puzzle["blocks"]):
        raise SystemExit(f"{where}: the solution uses a block the child does not have")
    checked = dict(puzzle, solution=solution)
    for src in events:
        ok, why = bc_simulate_event(checked, src, solution[src])
        if not ok:
            raise SystemExit(f"{where}: the solution for {src} does not work ({why})")
    if all(bc_simulate_event(checked, src, start[src])[0] for src in events):
        raise SystemExit(f"{where}: the starter blocks already solve the puzzle")


# ---------- Tobbo's Game Workshop: "kind": "game" (rules and format: the comment at the top of js/blocks-game.js) ----------
BC_KEYS = {"key-up", "key-down", "key-left", "key-right", "key-star"}
BC_GAME_CARDS = BC_KEYS | {"beat", "meet", "get"}     # the seal's card (one block on each beat), "when Tobbo meets the seal" and "when I get a {gift}"


def bc_game_begin(puzzle, play=None):
    """(Tobbo's square, what is still on the snow, the seal's square or None, how many beats have gone, score, lives, "won" / "lost" / "",
    the dice, and the random numbers of the dice and of the new presents, or None). play: the number of the test play (its start number is in "seeds")."""
    seed = puzzle["seeds"][play or 0] if puzzle.get("seeds") else puzzle.get("seed")
    luck = (None, None) if seed is None else (seed, (seed * 31 + 7) % 65536)
    return tuple(puzzle["pip"]), frozenset(tuple(p) for p in puzzle.get("presents", [])), tuple(puzzle["seal"]) if puzzle.get("seal") else None, 0, puzzle.get("score"), puzzle.get("lives"), "", puzzle.get("dice"), *luck


def bc_game_move(puzzle, at, op, first):
    """One block from a square: (reason, square). Same as move() in js/blocks-game.js."""
    if op == "back-to-start":
        return "", tuple(first)
    if op not in BC_MOVES:              # an action such as dance stays on the square
        return "", at
    x, y = at[0] + BC_MOVES[op][0], at[1] + BC_MOVES[op][1]
    if not (0 <= x < puzzle["cols"] and 0 <= y < puzzle["rows"]):
        return "edge", at
    if [x, y] in [list(t["at"]) for t in puzzle.get("things", []) if t["type"] in ("snowman", "ice")]:
        return "bump", at
    return "", (x, y)


def bc_game_free(puzzle, at, left=frozenset(), seal=None):
    """The squares with nothing on them, row by row: a new present can come on any of these. Same as free() in js/blocks-game.js."""
    full = {at, seal} | left | {tuple(t["at"]) for t in puzzle.get("things", [])} | ({tuple(puzzle["tree"])} if puzzle.get("tree") else set())
    return [(x, y) for y in range(puzzle["rows"]) for x in range(puzzle["cols"]) if (x, y) not in full]


def bc_game_card(puzzle, now, program, meets=False, get=None):
    """Runs a card. Returns (reason, now, met); meets: stop on the seal's square; get: the card that runs when Tobbo gets a present.
    Same as runCard() in js/blocks-game.js."""
    at, left, seal, beats, score, lives, over, dice, dice_seed, gift_seed = now
    met, why = False, "" if bc_flatten(program) else "empty"

    def asks(b):
        if "ask" in b:
            answers = [asks({"see": s, "n": n}) for s, n in zip(b["ask"], b["n"])]
            return not answers[0] if b["see"] == "not" else all(answers) if b["see"] == "and" else any(answers)
        return lives == b["n"] if b["see"] == "lives" else {"score": score, "dice": dice}[b["see"]] > b["n"]

    def run(blocks):
        """False: the card stops here."""
        for b in blocks:
            if not isinstance(b, dict):
                go = one(b)
            elif "if" in b:
                go = not asks(b) or run(b["do"])
            else:
                go = all(run(b["do"]) for _ in range(b["repeat"]))
            if not go:
                return False
        return True

    def one(op):
        nonlocal at, left, score, lives, over, met, why, dice, dice_seed, gift_seed
        why, new = bc_game_move(puzzle, at, op, puzzle["pip"])
        if why:
            return False
        if op == "score-up":
            score += 1
        elif op == "lose-life":
            lives = max(0, lives - 1)
        elif op == "roll":
            dice_seed = (dice_seed * 75 + 74) % 65537
            dice = dice_seed % 6 + 1
        elif op == "new-gift":
            free = bc_game_free(puzzle, at, left, seal)
            if free:
                gift_seed = (gift_seed * 75 + 74) % 65537
                left = left | {free[gift_seed % len(free)]}
        elif op in ("win", "game-over"):
            over = "won" if op == "win" else "lost"
            return False
        if new == at:
            return True
        at, got = new, new in left
        left = left - {new}
        if got and get and not run(get):
            return False
        met = meets and at == seal
        return not met
    run(program)
    return why, (at, left, seal, beats, score, lives, over, dice, dice_seed, gift_seed), met


def bc_game_step(puzzle, now, src, cards):
    """One tap ("key-up" ...) or one "beat". Returns (reason, now, met, reason of the meeting card, now after it).
    Same as tap() and beat() in js/blocks-game.js."""
    program, meet, get = cards.get(src) or [], cards.get("meet"), cards.get("get")
    if src != "beat":
        why, now, met = bc_game_card(puzzle, now, program, meet is not None, get)
    elif not bc_flatten(program):
        why, met = "empty", False
    else:
        (at, left, seal, beats, *numbers), ops = now, bc_flatten(program)
        why, new = bc_game_move(puzzle, seal, ops[beats % len(ops)], puzzle["seal"])
        now, met = (at, left, new, beats + 1, *numbers), meet is not None and new != seal and new == at
    then, after = bc_game_card(puzzle, now, meet, False, get)[:2] if met else ("", now)
    return why, now, met, then, after


def bc_game_goal(puzzle, now):
    """A game with the win block is won by that block, the others by getting everything."""
    if "win" in puzzle["blocks"]:
        return now[6] == "won"
    return not now[6] and not now[1] and (not puzzle.get("tree") or now[0] == tuple(puzzle["tree"]))


def bc_game_differs(a, b):
    """What is not as it should be, or "". Same as differs() in js/blocks-game.js."""
    if a[6] != b[6]:
        return "over"
    if not a[6] and ((a[0], a[2]) != (b[0], b[2]) or a[9] is None and len(a[1]) != len(b[1])):
        return "wrong"
    if not a[6] and a[9] is not None and a[1] != b[1]:      # a game with random numbers: the same presents on the snow
        return "gift"
    return "score" if a[4] != b[4] else "lives" if a[5] != b[5] else "dice" if a[7] != b[7] else ""


def bc_game_test(puzzle, scripts):
    """(True, "") when every test play works: after each tap and beat, Tobbo and the seal are where the solution puts them.
    An "own" card is always right. Same as test() in js/blocks-game.js."""
    own = puzzle.get("own", [])
    if any(not bc_flatten(scripts[src]) for src in own):
        return False, "empty"
    right = {**puzzle["solution"], **{src: scripts[src] for src in own}}
    for i, play in enumerate(puzzle["plays"]):
        a = b = bc_game_begin(puzzle, i)
        for src in play:
            why, mid, met, then, a = bc_game_step(puzzle, a, src, scripts)
            why2, mid2, met2, then2, b = bc_game_step(puzzle, b, src, right)
            if why and not why2:
                return False, why
            if bc_game_differs(mid, mid2) or met != met2:
                return False, bc_game_differs(mid, mid2) or "wrong"
            if then and not then2:
                return False, then
            if met and bc_game_differs(a, b):
                return False, bc_game_differs(a, b)
    return True, ""


def bc_one_less(program):
    """Every program with one block taken away (blocks inside a repeat too)."""
    out = [program[:i] + program[i + 1:] for i in range(len(program))]
    for i, b in enumerate(program):
        if isinstance(b, dict):
            out += [program[:i] + [{**b, "do": inner}] + program[i + 1:] for inner in bc_one_less(b["do"])]
    return out


def bc_other_numbers(program):
    """Every program with the number of one question changed by one, or with "or" in the place of "and" (and the other way round)."""
    out = []
    for i, b in enumerate(program):
        if isinstance(b, dict):
            changed = [{**b, "do": inner} for inner in bc_other_numbers(b["do"])]
            if "ask" in b:
                changed += [{**b, "n": b["n"][:k] + [n + d] + b["n"][k + 1:]} for k, n in enumerate(b["n"]) for d in (-1, 1) if n + d >= 0]
                changed += [{**b, "see": {"and": "or", "or": "and"}[b["see"]]}] if b["see"] != "not" else []
            else:
                changed += [{**b, "n": n} for n in (b["n"] - 1, b["n"] + 1) if n >= 0] if "n" in b else []
            out += [program[:i] + [c] + program[i + 1:] for c in changed]
    return out


def bc_check_game(puzzle, where):
    """A game can be won, its test plays use every button, and they fail for the starter and for code with one block missing."""
    events, own = puzzle.get("events") or [], puzzle.get("own", [])
    if not events or not set(events) <= BC_GAME_CARDS or len(set(events)) != len(events) or not set(own) <= set(events):
        raise SystemExit(f"{where}: \"events\" lists the cards, from {sorted(BC_GAME_CARDS)}, and \"own\" is some of them")
    if puzzle.get("into", events[0]) not in events:
        raise SystemExit(f"{where}: \"into\" is the button whose card gets the first new blocks")
    if {"beat", "meet"} & set(events) and not puzzle.get("seal") or puzzle.get("seal") and "beat" not in events:
        raise SystemExit(f"{where}: a seal has a \"beat\" card, and the beat and meet cards need a \"seal\" on the grid")
    for key in ("tip", "win", "play"):
        if not puzzle.get(key):
            raise SystemExit(f"{where}: a game needs \"{key}\"")
    numbers = set().union(*(blocks for k, blocks in BC_NUMBER_BLOCKS.items() if k in puzzle))
    two = {b for b in puzzle["blocks"] if b in BC_TWO}      # Section 5
    ask = puzzle.get("ask", {})
    if set(ask) != {BC_TWO[b] for b in two} or any(s not in puzzle or s not in BC_NUMBER_BLOCKS for a in ask.values() for s in a) \
            or any("ask" in b and b["ask"] != ask.get(BC_TWO["if-" + b["see"]]) for k in ("solution", "start") for p in (puzzle.get(k) or {}).values() for b in bc_dicts(p)):
        raise SystemExit(f"{where}: and / or / not blocks need \"ask\" in the puzzle ({{\"two\": [\"score\", \"dice\"], \"not\": [\"dice\"]}}), and every such block asks about the same things")
    numbers = numbers | two
    ready = puzzle.get("ready", [])
    if not set(ready) <= set(events) - set(own) or any(puzzle["solution"].get(src) != (puzzle.get("start") or {}).get(src) for src in ready):
        raise SystemExit(f"{where}: a \"ready\" card has the same blocks in \"start\" and \"solution\"")
    if numbers and "beat" in set(events) - set(ready):
        raise SystemExit(f"{where}: in a game with a score or lives the seal's card is \"ready\" (the seal has no number blocks)")
    random = BC_RANDOM & set(puzzle["blocks"])
    if puzzle.get("dice", 0) or bool(random) != ("seeds" in puzzle) or random and not (len(puzzle["seeds"]) == len(puzzle.get("plays") or []) and all(s in range(65536) for s in puzzle["seeds"])):
        raise SystemExit(f"{where}: a dice starts at 0, and a game with random numbers (only) has \"seeds\": a start number (0 to 65535) for each test play")
    if "new-gift" in random:           # a new present can come anywhere, so Tobbo can walk to every free square, and the win block ends the game
        ways = [BC_MOVES[k[4:]] for k in events if k[4:] in BC_MOVES]
        squares, reach, todo = {tuple(puzzle["pip"]), *bc_game_free(puzzle, tuple(puzzle["pip"]))}, set(), [tuple(puzzle["pip"])]
        while todo:
            x, y = todo.pop()
            if (x, y) in squares - reach:
                reach.add((x, y))
                todo += [(x + a, y + b) for a, b in ways]
        if "win" not in puzzle["blocks"] or "get" not in events or reach != squares or any((-a, -b) not in ways for a, b in ways):
            raise SystemExit(f"{where}: the new present block needs a get card, the win block, and buttons that reach every square and back")
        numbers = numbers | {"new-gift"}
    if not set(puzzle["blocks"]) <= set(BC_MOVES) | {"repeat"} | numbers | ({"jump", "dance", "sing"} if own else set()) | ({"back-to-start"} if "meet" in events else set()):
        raise SystemExit(f"{where}: a game uses arrow blocks and repeat (and jump, dance and sing when it has an \"own\" card)")
    if not puzzle.get("presents"):
        raise SystemExit(f"{where}: a game needs at least one present to get")
    solution = {src: bc_program(puzzle["solution"].get(src, []), where) for src in events}
    start = {src: bc_program((puzzle.get("start") or {}).get(src, []), where) for src in events}
    if set(puzzle["solution"]) != set(events) or not set(puzzle.get("start") or {}) <= set(events):
        raise SystemExit(f"{where}: \"solution\" needs one list of blocks for each button")
    if any(bc_count(p) > BC_RULES["max_blocks"] for p in [*solution.values(), *start.values()]):
        raise SystemExit(f"{where}: more than {BC_RULES['max_blocks']} blocks in one card")
    if not set().union(*(bc_used(cards[src]) for cards in (solution, start) for src in set(events) - set(ready))) <= set(puzzle["blocks"]):
        raise SystemExit(f"{where}: the solution or the starter uses a block the child does not have")
    plays = puzzle.get("plays") or []
    if not 1 <= len(plays) <= 3 or {s for taps in plays for s in taps} - {"beat"} != set(events) - set(own) - {"beat", "meet", "get"} or "beat" in events and not any("beat" in taps for taps in plays):
        raise SystemExit(f"{where}: \"plays\" is 1 to 3 lists of taps that use every button (not the \"own\" ones), and the beat if there is one")
    puzzle = {**puzzle, "solution": solution}
    won = meeting = False
    for n, taps in enumerate(plays):
        now = bc_game_begin(puzzle, n)
        for src in taps:
            if now[6]:
                raise SystemExit(f"{where}: a test play goes on after the game is over")
            why, _, met, then, now = bc_game_step(puzzle, now, src, solution)
            meeting = meeting or met
            if why or then:
                raise SystemExit(f"{where}: the solution does not work in a test play ({src}: {why})")
        won = won or bc_game_goal(puzzle, now)
    if "meet" in events and not meeting:
        raise SystemExit(f"{where}: Tobbo and the seal must meet in one test play")
    if not won:
        raise SystemExit(f"{where}: one test play must win the game, so the child knows it can be won")
    if not bc_game_test(puzzle, solution)[0]:
        raise SystemExit(f"{where}: the solution does not work")
    if bc_game_test(puzzle, start)[0]:
        raise SystemExit(f"{where}: the starter blocks already solve the puzzle")
    for src in set(events) - set(own) - set(ready):
        if any(bc_game_test(puzzle, {**solution, src: less})[0] for less in bc_one_less(solution[src]) + bc_other_numbers(solution[src])):
            raise SystemExit(f"{where}: the test plays also work with a block missing from {src}, or another number")


def bc_check_make(puzzle, where):
    """Section 6, "make": a game of the child's own ("game"), only the snow of a game ("snow", with an "example" of the child's snow), or the game
    as real code ("code"). There is no right answer to test: js/blocks-game.js checks the child's code and looks for a way to win (faults and findWin).
    Here: the cards that are ready are right, and a game that comes with its own cards can be won."""
    arrows, kind, start = ["key-up", "key-left", "key-right", "key-down"], puzzle["make"], puzzle.get("start") or {}
    if kind not in ("game", "snow", "code") or any(not puzzle.get(k) for k in ("tip", "win", "play")) or kind != "code" and not puzzle.get("solve"):
        raise SystemExit(f"{where}: \"make\" is game, snow or code, and needs \"tip\", \"win\", \"play\" and (not for code) \"solve\"")
    if puzzle.get("events") != (["get"] if kind == "game" else ["get", "meet", "beat"]) + arrows or puzzle.get("ready") != (arrows if kind == "game" else puzzle["events"]) \
            or set(start) != set(puzzle["ready"]) or any(start[k] != [k[4:]] for k in arrows) or not set(puzzle["blocks"]) <= BC_BLOCKS.union(BC_TWO, *BC_NUMBER_BLOCKS.values()):
        raise SystemExit(f"{where}: a make puzzle has the arrow cards ready, and snow and code have every card ready")
    if kind == "game":
        if any(puzzle.get(k) for k in ("presents", "things", "seal")):
            raise SystemExit(f"{where}: a game of the child's own starts with only Tobbo on the snow")
        return
    game, cards = {**puzzle, **puzzle.get("example", {})}, {k: bc_program(v, where) for k, v in start.items()}
    todo, seen = [bc_game_begin(game)], set()
    while todo and not any(bc_game_goal(game, now) for now in todo):       # every tap and beat, until one way wins
        todo = [bc_game_step(game, now, src, cards)[-1] for now in todo for src in [*arrows, "beat"]]
        new = {(now[:3], now[3] % len(bc_flatten(cards["beat"])), now[4:7]): now for now in todo if now[6] != "lost"}
        todo = [now for k, now in new.items() if k not in seen]
        seen |= set(new)
    if not todo:
        raise SystemExit(f"{where}: nobody can win this game")


def bc_check_game_lesson(lesson, where):
    """A lesson about buttons: one map, "events" and "program" (the cards). "tap" is one button or a list of taps."""
    if not (lesson.get("title") and lesson.get("steps") and set(lesson.get("events") or ["?"]) <= BC_GAME_CARDS) or "boards" in lesson:
        raise SystemExit(f"{where}: a lesson about buttons needs a title, steps and events, and has one map")
    bc_check_lesson_steps(lesson, [lesson], where, set(BC_MOVES))
    places = [lesson["pip"]] + lesson.get("presents", []) + [t["at"] for t in lesson.get("things", [])] + ([lesson["seal"]] if lesson.get("seal") else [])
    if {"beat", "meet"} & set(lesson["events"]) and not lesson.get("seal"):
        raise SystemExit(f"{where} lesson: the beat and meet cards need a \"seal\"")
    if len({tuple(p) for p in places}) != len(places) or not all(0 <= x < lesson["cols"] and 0 <= y < lesson["rows"] for x, y in places):
        raise SystemExit(f"{where} lesson: something is outside the grid or on top of something else")
    for n, step in enumerate(lesson["steps"], 1):
        cards = {src: bc_program(p, where) for src, p in step.get("program", lesson["program"]).items()}
        acts = [k for k in ("run", "try", "ask") if k in step]
        taps = [step["tap"]] if isinstance(step.get("tap"), str) else step.get("tap", [])
        if set(cards) != set(lesson["events"]) or len(acts) > 1 or bool(acts) != bool(taps) or acts and not step.get("end") or "try" in step and not isinstance(step["tap"], str):
            raise SystemExit(f"{where} lesson step {n}: every button has a card, and run, try or ask (only one) needs \"tap\" and \"end\"")
        if step.get("point") and step["point"].split(".")[0] not in lesson["events"] + [k for k in BC_NUMBER_BLOCKS if k in lesson]:
            raise SystemExit(f"{where} lesson step {n}: \"point\" is a card or a block in it, like key-up or key-up.0, or the score or the lives")
        if any(bc_used(p) & blocks for p in cards.values() for k, blocks in BC_NUMBER_BLOCKS.items() if k not in lesson):
            raise SystemExit(f"{where} lesson step {n}: blocks about the score or the lives need \"score\" or \"lives\" in the lesson")
        if any(s not in lesson for p in cards.values() for b in bc_dicts(p) for s in b.get("ask", [])):
            raise SystemExit(f"{where} lesson step {n}: a question is about something the lesson does not have")
        if (lesson.get("seed") is None) == any(bc_used(p) & BC_RANDOM for q in [lesson, *lesson["steps"]] for p in q.get("program", {}).values()):
            raise SystemExit(f"{where} lesson: random blocks (only) need a \"seed\" in the lesson")
        now = bc_game_begin({**lesson, **{k: step[k] for k in ("seed",) if k in step}})
        for src in taps:
            why, _, _, then, now = bc_game_step(lesson, now, src, cards)
            if why or then:
                raise SystemExit(f"{where} lesson step {n}: the tap on {src} does not work ({why})")


def bc_check_free_puzzle(puzzle, kind, where):
    """Section 6. "path": Tobbo walks anywhere on the snow (any arrows win if Tobbo stays on the snow).
    "build": the child puts one present and up to "snowmen" snowmen on the snow, then a grown-up writes the code.
    A build puzzle has an "example" (presents and things) that its solution must solve, so the rules are still checked.
    Tobbo's Coding Quest: these may offer the magic block too (then the solution uses a "routine" at least twice).
    "reveal": the child's own path code shown as real code (same board as an earlier path puzzle, checked in
    load_blocks_course); its solution and routine are the code shown when the child has no saved path code.
    Tobbo's Polar Expedition: with "facing" they use forward, turns, repeat and my move with a number, and "build" may also offer
    repeat until snowman / edge and up to 10 snowmen (enough for a maze)."""
    facing = bool(puzzle.get("facing"))
    allowed = {"forward", "repeat", "magic-number", "repeat-number"} | set(BC_TURNS) if facing else set(BC_MOVES) | {"repeat", "magic"}
    if facing and kind == "build":
        allowed |= {"until-snowman", "until-edge"}
    if puzzle.get("presents") or puzzle.get("tree") or puzzle.get("things"):
        raise SystemExit(f"{where}: a {kind} puzzle starts with only Tobbo on the snow")
    if not set(puzzle["blocks"]) <= allowed:
        raise SystemExit(f"{where}: a {kind} puzzle uses only {sorted(allowed)}")
    if kind == "reveal" and "start" in puzzle:
        raise SystemExit(f"{where}: a reveal step shows code, so it has no starter blocks")
    if kind in ("path", "reveal"):
        bc_check_puzzle({**puzzle, "kind": "code"}, where, need_present=False)
        return
    if not puzzle.get("solve"):
        raise SystemExit(f"{where}: missing \"solve\" (what to say when the grown-up's turn starts)")
    most, ex = puzzle.get("snowmen", 3), puzzle.get("example") or {}
    if not 1 <= most <= (10 if facing else 4):
        raise SystemExit(f"{where}: \"snowmen\" is 1 to 4 (10 with \"facing\")")
    if len(ex.get("presents", [])) != 1 or any(t["type"] != "snowman" for t in ex.get("things", [])) or len(ex.get("things", [])) > most:
        raise SystemExit(f"{where}: the example has one present and up to {most} snowmen")
    bc_check_puzzle({**puzzle, "kind": "code", "presents": ex["presents"], "things": ex.get("things", [])}, where)


def bc_check_puzzle(puzzle, where, need_present=True):
    """Stop the build if a puzzle cannot be played as written."""
    for key in ("id", "say"):
        if not puzzle.get(key):
            raise SystemExit(f"{where}: missing \"{key}\"")
    kind = puzzle.get("kind", "code")
    if kind not in ("code", "hello", "event", "path", "build", "reveal", "game"):
        raise SystemExit(f"{where}: kind is code, hello, event, path, build, reveal or game")
    if kind == "hello":
        return
    if kind in ("path", "build", "reveal"):
        return bc_check_free_puzzle(puzzle, kind, where)
    cols, rows, big = puzzle["cols"], puzzle["rows"], BC_RULES["max_grid"]
    if not (1 <= cols <= big and 1 <= rows <= big):
        raise SystemExit(f"{where}: the grid is 1 to {big} squares each way")
    inside = lambda p: 0 <= p[0] < cols and 0 <= p[1] < rows
    # Section 4: "boards" holds 2 or 3 maps (each with its own presents, things and tree); everything else is shared
    if "boards" in puzzle:
        if kind != "code" or not 2 <= len(puzzle["boards"]) <= 3 or any(k in puzzle for k in ("presents", "things", "tree")):
            raise SystemExit(f"{where}: \"boards\" holds 2 or 3 maps, and the maps hold the presents, things and tree")
        own = {"presents", "things", "tree"} | ({"pip", "facing", "power"} if puzzle.get("facing") else set())     # turning puzzles: Tobbo can start in another place on each map
        if any(not set(b) <= own for b in puzzle["boards"]):
            raise SystemExit(f"{where}: a map can only have {sorted(own)}")
        if any(b.get("facing", "up") not in BC_CLOCK for b in puzzle["boards"]):
            raise SystemExit(f"{where}: a map's \"facing\" is up, right, down or left")
        if "until-tree" in puzzle["blocks"] and not all(b.get("tree") for b in puzzle["boards"]):
            raise SystemExit(f"{where}: the until tree block needs a tree on every map")
    elif any(b.startswith(("if-", "until-")) for b in puzzle.get("blocks", [])) and "example" not in puzzle and kind != "game":     # (a build puzzle: the child makes the map)
        raise SystemExit(f"{where}: an if or repeat until puzzle needs \"boards\" (one program for 2 or 3 maps)")
    maps = bc_boards(puzzle)
    for n, board in enumerate(maps, 1):
        at = f"{where}{f' map {n}' if len(maps) > 1 else ''}"
        places = [board["pip"]] + board.get("presents", []) + ([board["tree"]] if board.get("tree") else []) + ([board["seal"]] if board.get("seal") else []) + [t["at"] for t in board.get("things", [])]
        if not all(inside(p) for p in places):
            raise SystemExit(f"{at}: something is outside the grid")
        if len({tuple(p) for p in places}) != len(places):
            raise SystemExit(f"{at}: two things are on the same square")
        if any(t["type"] not in BC_THINGS for t in board.get("things", [])):
            raise SystemExit(f"{at}: things can be {sorted(BC_THINGS)}")
        if len(maps) > 1 and not board.get("presents") and not board.get("tree"):
            raise SystemExit(f"{at}: every map needs a present or a tree to go to")
    powers = [board.get("power") for board in maps]
    if any(b in BC_POWER or b.endswith("-zero") for b in puzzle.get("blocks", [])) != any(n is not None for n in powers) \
            or any(n is not None for n in powers) and not all(isinstance(n, int) and 0 <= n <= BC_MOST_POWER for n in powers):
        raise SystemExit(f"{where}: power blocks need \"power\" (0 to {BC_MOST_POWER}) in the puzzle or on every map, and the other way round")
    if kind == "event":
        return bc_check_event_puzzle(puzzle, where)
    if kind == "game":
        return (bc_check_make if puzzle.get("make") else bc_check_game)(puzzle, where)
    if need_present and len(maps) == 1 and not puzzle.get("presents"):
        raise SystemExit(f"{where}: every puzzle needs at least one present")
    if any(t["type"] not in BC_THINGS for t in puzzle.get("things", [])):
        raise SystemExit(f"{where}: things can be {sorted(BC_THINGS)}")
    if any(b not in BC_CODE_BLOCKS for b in puzzle["blocks"]):
        raise SystemExit(f"{where}: unknown block in \"blocks\" (action blocks are only for event puzzles)")
    turning = {"forward", "if-edge", "if-zero"} | set(BC_POWER) | set(BC_TURNS) | {"until-" + s for s in BC_UNTIL_SEE}
    if puzzle.get("facing"):
        if puzzle["facing"] not in BC_CLOCK or "forward" not in puzzle["blocks"] or set(puzzle["blocks"]) & set(BC_MOVES):
            raise SystemExit(f"{where}: \"facing\" is up, right, down or left, with the forward block and no arrow blocks")
    elif set(puzzle["blocks"]) & turning:
        raise SystemExit(f"{where}: forward, turn and repeat until blocks need \"facing\" (the way Tobbo looks at the start)")
    solution = bc_program(puzzle["solution"], where)
    start = bc_program(puzzle.get("start", []), where)
    if puzzle.get("into") == "routine":
        if "magic" not in puzzle["blocks"]:
            raise SystemExit(f"{where}: \"into\": \"routine\" (the pink box) needs the magic block")
    elif "into" in puzzle and not (puzzle["into"] in range(len(start)) and isinstance(start[puzzle["into"]], dict) and "repeat" in start[puzzle["into"]]):
        raise SystemExit(f"{where}: \"into\" is \"routine\", or the place (from 0) of a repeat block in \"start\"")
    # Magic move puzzles: "routine" is the move in the solution, "start_routine" the move the child starts with
    numbered = "magic-number" in puzzle["blocks"]
    magic = "magic" in puzzle["blocks"] or numbered
    if not magic and ("routine" in puzzle or "start_routine" in puzzle):
        raise SystemExit(f"{where}: \"routine\" needs the magic block in \"blocks\"")
    routine = bc_program(puzzle.get("routine", []), where, routine=True)
    start_routine = bc_program(puzzle.get("start_routine", []), where, routine=True)
    if magic and (not routine or bc_flatten(solution, ["*"]).count("*") < 2):
        raise SystemExit(f"{where}: a magic move puzzle needs a \"routine\" that the solution uses at least twice")
    # A move with a number: the two blocks come together, never with the plain magic block, and the solution gives 2 or more different numbers
    if numbered != ("repeat-number" in puzzle["blocks"]) or numbered and ("magic" in puzzle["blocks"] or not puzzle.get("facing")
            or "repeat-number" not in bc_used(routine) or len({b["magic"] for b in bc_dicts(solution) if "magic" in b}) < 2):
        raise SystemExit(f"{where}: a move with a number needs magic-number and repeat-number (not magic), \"facing\", and two different numbers in the solution")

    ifs = [b for p in (solution, start, routine, start_routine) for b in bc_dicts(p) if "if" in b]
    if any((b["if"] == "ahead") != bool(puzzle.get("facing")) for b in ifs):
        raise SystemExit(f"{where}: an if block looks \"ahead\" in puzzles with \"facing\", and up, down, left or right in the others")
    used = bc_used(solution) | bc_used(routine)
    if not used <= set(puzzle["blocks"]):
        raise SystemExit(f"{where}: the solution uses a block the child does not have")
    # Section 5: "count": "gift" needs the add one block; a repeat counter block needs add one blocks to count with
    if puzzle.get("count") not in (None, "gift") or (puzzle.get("count") and "count" not in puzzle["blocks"]):
        raise SystemExit(f"{where}: \"count\" is \"gift\" and needs the count block")
    if "repeat-counter" in puzzle["blocks"] and "count" not in puzzle["blocks"]:
        raise SystemExit(f"{where}: the repeat counter block needs the count block too")
    if max(bc_count(solution) + bc_count(routine), bc_count(start) + bc_count(start_routine)) > BC_RULES["max_blocks"]:
        raise SystemExit(f"{where}: more than {BC_RULES['max_blocks']} blocks (the most a child can place)")
    for n, board in enumerate(maps, 1):          # the solution wins on every map; the starter must fail on one
        ok, why = bc_simulate(board, solution, routine)
        if not ok:
            raise SystemExit(f"{where}: the solution does not work{f' on map {n}' if len(maps) > 1 else ''} ({why})")
    if all(bc_simulate(board, start, start_routine)[0] for board in maps):
        raise SystemExit(f"{where}: the starter blocks already solve the puzzle")


def bc_check_lesson_steps(lesson, maps, where, pictures):
    """Each step has words and a map that exists; a question has answers (words or pictures), right, yes and no."""
    for n, step in enumerate(lesson["steps"], 1):
        if not step.get("say") or not 0 <= step.get("map", 0) < len(maps):
            raise SystemExit(f"{where} lesson step {n}: needs \"say\", and a map that exists")
        if "ask" in step and not (len(step["ask"]) >= 2 and 0 <= step.get("right", -1) < len(step["ask"]) and step.get("yes") and step.get("no")):
            raise SystemExit(f"{where} lesson step {n}: a question needs 2 or more answers, right, yes and no")
        for a in step.get("ask", []):         # an answer is words, or a picture: {"dots": 3} or {"block": "up"}
            if not (isinstance(a, str) or set(a) == {"dots"} and a["dots"] in range(1, 11) or set(a) == {"block"} and a["block"] in pictures):
                raise SystemExit(f"{where} lesson step {n}: answer {a!r} is not words, dots (1 to 10) or one of the blocks {sorted(pictures)}")


def bc_check_event_lesson(lesson, where):
    """A lesson about "When I tap" cards (Code with Tobbo Section 5). "events" and "program" are the cards, one map, and "tap" is the
    thing that is tapped: by Tobbo ("run"), after a question ("ask"), or by the child ("try")."""
    if not (lesson.get("title") and lesson.get("steps") and lesson.get("events")) or "boards" in lesson:
        raise SystemExit(f"{where}: a lesson about cards needs a title, steps and events, and has one map")
    bc_check_lesson_steps(lesson, [lesson], where, set(BC_ACTIONS))
    places = [lesson["pip"]] + [t["at"] for t in lesson.get("things", [])] + ([lesson["tree"]] if lesson.get("tree") else [])
    if len({tuple(p) for p in places}) != len(places) or not all(0 <= x < lesson["cols"] and 0 <= y < lesson["rows"] for x, y in places):
        raise SystemExit(f"{where} lesson: something is outside the grid or on top of something else")
    for n, step in enumerate(lesson["steps"], 1):
        cards = step.get("program", lesson["program"])
        bc_check_event_puzzle({**lesson, "blocks": sorted({b for blocks in cards.values() for b in blocks}), "solution": cards}, f"{where} lesson step {n}")
        acts = [k for k in ("run", "try", "ask") if k in step]
        if len(acts) > 1 or bool(acts) != ("tap" in step) or acts and (step["tap"] not in lesson["events"] or not step.get("end")):
            raise SystemExit(f"{where} lesson step {n}: run, try or ask (only one) needs \"tap\" (a thing in \"events\") and \"end\"")
        if step.get("point") and step["point"].split(".")[0] not in lesson["events"]:
            raise SystemExit(f"{where} lesson step {n}: \"point\" is a card or a block in it, like pip or pip.0")


def bc_check_lesson(puzzle, where):
    """A puzzle's "lesson" (Tobbo's Polar Expedition: "Watch Tobbo" before the puzzle). Its program must work on every map a step shows."""
    lesson = puzzle["lesson"]
    if puzzle.get("kind") == "event":
        return bc_check_event_lesson(lesson, where)
    if puzzle.get("kind") == "game":
        return bc_check_game_lesson(lesson, where)
    if not (lesson.get("title") and lesson.get("steps") and 2 <= len(lesson.get("boards", [])) <= 3) or (lesson.get("facing") in BC_CLOCK) != bool(puzzle.get("facing")):
        raise SystemExit(f"{where}: a lesson needs a title, steps, 2 or 3 boards, and facing when the puzzle has it")
    if lesson.get("tell") not in (None, "turns", "repeat", "count", "until", "move", "power"):
        raise SystemExit(f"{where}: a lesson's \"tell\" is turns, repeat, count, until, move or power")
    program = bc_program(lesson["program"], where)
    routine = bc_program(lesson.get("routine", []), where, routine=True)      # a lesson about the magic move (with or without a number)
    if bool(routine) != bc_uses_magic(program) or bc_uses_if(routine):
        raise SystemExit(f"{where}: a lesson's \"routine\" is for a program with the magic move, and has no questions in it")
    uses = lambda p: bc_used(p) | (bc_used(routine) if bc_uses_magic(p) else set())      # a program's blocks, with the ones in its magic move
    if any(("power" in b) != any("power" in m for m in bc_boards(puzzle)) for b in lesson["boards"]):
        raise SystemExit(f"{where}: lesson maps have \"power\" when the puzzle has it (the power box is on screen), and only then")
    # A step can show its own "program" (Code with Tobbo: the long way first, then the short way); the others show the lesson's
    programs = [bc_program(step["program"], where) if "program" in step else program for step in lesson["steps"]]
    if any(("gift" in uses(p)) != ("gift" in uses(program)) and not step.get("oops") or bc_uses_magic(p) and not routine for p, step in zip(programs, lesson["steps"])):
        raise SystemExit(f"{where}: a step's own program uses pick up when the lesson's program does, and only then")
    if any({"count", "repeat-counter"} & bc_used(p) for p in programs) and "count" not in puzzle["blocks"]:
        raise SystemExit(f"{where}: a lesson that counts needs a puzzle with the count block (then the counter box is on screen)")
    maps = bc_boards({**lesson, "blocks": sorted(uses(program))})
    bc_check_lesson_steps(lesson, maps, where, {*BC_MOVES, "gift"})
    for n, board in enumerate(maps, 1):
        places = [board["pip"]] + board["presents"] + ([board["tree"]] if board["tree"] else []) + [t["at"] for t in board["things"]]
        if len({tuple(p) for p in places}) != len(places) or not all(0 <= x < lesson["cols"] and 0 <= y < lesson["rows"] for x, y in places):
            raise SystemExit(f"{where} lesson map {n}: something is outside the grid or on top of something else")
        shown = [(p, bool(step.get("oops"))) for p, step in zip(programs, lesson["steps"]) if step.get("map", 0) == n - 1]     # "oops": a step whose program must go wrong
        ok, why = next(((False, w or "an oops step must go wrong") for (o, w), oops in ((bc_simulate(board, p, routine), oops) for p, oops in shown) if o == oops), (bool(shown), "no step shows this map"))
        if not ok:
            raise SystemExit(f"{where} lesson: the program does not work on map {n} ({why})")


def load_blocks_course(slug="blocks-course"):
    """content/<slug>/course.json plus each section file that exists. Every puzzle is checked with the course's limits."""
    folder = ROOT / "content" / slug
    listing = folder / "course.json"
    if not listing.exists():
        return {}
    course = json.loads(listing.read_text(encoding="utf-8"))
    if course.get("slug") != slug:
        raise SystemExit(f"{listing}: \"slug\" must be {slug!r}")
    BC_RULES.clear()
    BC_RULES.update({k: course.get(k, v) for k, v in BC_DEFAULTS.items()})
    seen = set()
    for section in course["sections"]:
        if section["sticker"] not in BC_STICKERS:
            raise SystemExit(f"{slug} section {section['number']}: unknown sticker")
        section["puzzles"], section["grownups"] = [], {}
        if not section.get("file"):
            continue
        data = json.loads((folder / section["file"]).read_text(encoding="utf-8"))
        for n, puzzle in enumerate(data["puzzles"], 1):
            where = f"{slug} {section['file']} puzzle {n}"
            if puzzle.get("id") in seen:
                raise SystemExit(f"{where}: id {puzzle.get('id')!r} is used twice")
            seen.add(puzzle.get("id"))
            bc_check_puzzle(puzzle, where)
            if "lesson" in puzzle:
                bc_check_lesson(puzzle, where)
            # a reveal step shows the code of an earlier free path puzzle, so it needs the same board
            if puzzle.get("kind") == "reveal" and not any(q.get("kind") == "path" and all(q.get(k) == puzzle.get(k) for k in ("cols", "rows", "pip", "facing"))
                                                          for q in data["puzzles"][:n - 1]):
                raise SystemExit(f"{where}: a reveal step comes after a path puzzle with the same board")
        section["puzzles"], section["grownups"] = data["puzzles"], data["grownups"]
        if data.get("certificate"):
            section["certificate"] = data["certificate"]
    BC_RULES.clear()
    BC_RULES.update(BC_DEFAULTS)
    return course


def bc_built(course=None):
    return [s for s in (course or BLOCKSCOURSE).get("sections", []) if s["puzzles"]]


def bc_sticker_slots(course, cls="bc-stickers", label="Sticker book"):
    """The sticker book: one slot per section; js/blocks-course.js draws each sticker, in colour once it is earned."""
    return (f'<ul class="{cls}" aria-label="{label}">'
            + "".join(f'<li class="bc-sticker-slot" data-bc-sticker="{s["sticker"]}" data-bc-section="{s["number"]}">'
                      f'<span class="bc-sticker-art" aria-hidden="true"></span>'
                      f'<span class="bc-sticker-name">{esc(s["title"])}</span></li>' for s in course["sections"])
            + '</ul>')


def bc_grownups_menu():
    """Settings for grown-ups (voice, sounds, Christmas extras) and the progress file buttons, filled by js/blocks-course.js."""
    return ('<details class="xl-selfcheck bc-grownups" data-bc-grownups><summary><h3>Grown-ups: settings and progress</h3></summary>'
            '<div class="bc-grownups-body"></div></details>')


def bc_side(course):
    """Right-hand column on a Code with Tobbo / Tobbo's Coding Quest landing page: a card of the Starter Coding courses (the course
    being viewed is shown but not linked), then a sticky "Course sections" card with a link to each built section.
    The sections card is hidden on phones (the section cards are right there); css .bc-side."""
    here = course["slug"]
    starter = next((items for heading, items in course_groups() if heading == "Starter Coding"), [])
    courses = "".join(
        f'<li><span class="unit-current" aria-current="page">{esc(label)}</span></li>' if key == here
        else f'<li><a href="../{key}/index.html">{esc(label)}</a></li>' for key, label, _, _ in starter)
    sections = "".join(
        f'<li><a href="{s["id"]}.html">{s["number"]}. {esc(s["title"])}</a></li>' if s["puzzles"]
        else f'<li><span class="unit-current">{s["number"]}. {esc(s["title"])} (coming soon)</span></li>'
        for s in course["sections"])
    return (f'<aside class="lesson-side page-side bc-side" aria-label="{esc(course["crumb"])} menu">\n'
            '<div class="unit-box news-box bc-side-courses">\n'
            '<h2 class="unit-box-title" id="bc-side-courses-title">Starter Coding courses</h2>\n'
            f'<ul class="unit-list">{courses}</ul>\n</div>\n'
            '<div class="unit-box news-box news-box--sticky bc-side-sections">\n'
            '<h2 class="unit-box-title" id="bc-side-sections-title">Course sections</h2>\n'
            f'<ul class="unit-list">{sections}</ul>\n</div>\n</aside>\n')


def blocks_index_content(course):
    """Landing page: who it is for, a big Start button, the sticker book, the sections and notes for grown-ups."""
    crumb = f'<a href="../index.html">Home</a> / <span aria-current="page">{esc(course["crumb"])}</span>'
    first = bc_built(course)[0]["id"] if bc_built(course) else ""
    cards = []
    for s in course["sections"]:
        count = len(s["puzzles"])
        ids = ",".join(p["id"] for p in s["puzzles"])
        status = (f'<p class="bc-section-progress" data-bc-section-progress="{s["number"]}" data-ids="{ids}">{plural(count, "puzzle")}</p>'
                  if count else '<p class="pc-soon">Coming soon</p>')
        head = (f'<span class="bc-section-num" aria-hidden="true">{s["number"]}</span>'
                f'<span class="bc-section-text"><span class="bc-section-title">Section {s["number"]}: {esc(s["title"])}</span>'
                f'<span class="bc-section-summary">{esc(s["summary"])}</span>{status}</span>')
        pic = s.get("picture")        # optional section picture, right of the text on desktop only (css .bc-section-pic)
        figure = ""
        if pic:
            figure = (f'<span class="bc-section-pic"><img src="../images/{esc(pic["src"])}" alt="{esc(pic["alt"])}" '
                     f'width="{pic["width"]}" height="{pic["height"]}" loading="lazy" decoding="async"></span>')
        card = (f'<a class="bc-section-card" href="{s["id"]}.html">{head}</a>' if count
                else f'<div class="bc-section-card bc-section-card--soon">{head}</div>')
        cards.append(f'<li class="bc-has-pic">{card}{figure}</li>' if figure else f'<li>{card}</li>')
    how = "".join(f"<li>{item}</li>" for item in course["how"])
    return (
        f'{bc_page_open(course)}\n'
        '<div class="lesson-layout">\n<article class="lesson">\n'
        '<div class="course-card course-card--split bc-home">'
        f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
        '<section class="bc-hero"><div class="bc-hero-text">'
        f'<h1>{esc(course["title"])}</h1><p class="lead">{esc(course["intro"])}</p>'
        + (f'<p class="quiz-buttons"><a class="bc-big-button" data-bc-start-link href="{first}.html">Start playing</a></p>' if first else "")
        + '</div><div class="bc-hero-pip" data-bc-pip' + (' data-bc-calm' if course.get("calm_snow") else '') + ' aria-hidden="true"></div></section>'
        '<h2 class="section-title">Sticker book</h2>'
        '<p>Finish every puzzle in a section to win its sticker.</p>'
        f'{bc_sticker_slots(course)}'
        '<h2 class="section-title">Sections</h2>'
        f'<ol class="bc-sections">{"".join(cards)}</ol>'
        '<h2 class="section-title">For grown-ups</h2>'
        f'<ul class="pc-how">{how}</ul>'
        '<aside class="callout callout-red pc-progress-warning"><p><strong>Progress:</strong> stars, stickers and where your child got to are saved automatically in this web browser, on this device. '
        'Use <strong>Save progress</strong> below to keep a copy, and <strong>Load progress</strong> to carry on using another device.</p></aside>'
        f'{bc_grownups_menu()}'
        f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>'
        '</div>\n</article>\n'
        f'{bc_side(course)}</div>\n</div>')


def bc_page_open(course):
    """The page wrapper: js/blocks-course.js reads the course slug and name from it, so each course saves on its own."""
    return f'<div class="bc-page" data-bc-course="{esc(course["slug"])}" data-bc-name="{esc(course["title"])}">'


def bc_grownup_corner(section):
    """Notes for the grown-up under the game: what the child learns, words to use, how to help, and a printable activity."""
    g = section["grownups"]
    words = "".join(f'<li><strong>{esc(w)}:</strong> {esc(m)}</li>' for w, m in g["words"])
    tips = "".join(f'<li>{esc(t)}</li>' for t in g["help"])
    act = g["activity"]
    steps = "".join(f'<li>{esc(t)}</li>' for t in act["steps"])
    return (
        '<section class="bc-card bc-corner" aria-labelledby="bc-corner-title">'
        '<h2 id="bc-corner-title">Grown-up corner</h2>'
        f'<h3>What your child is learning</h3><p>{esc(g["learn"])}</p>'
        f'<h3>Words to use</h3><ul>{words}</ul>'
        f'<h3>How to help</h3><ul>{tips}</ul></section>'
        '<section class="bc-card bc-activity" data-bc-activity aria-labelledby="bc-activity-title">'
        f'<h2 id="bc-activity-title">Away from the screen: {esc(act["title"])}</h2>'
        f'<p><strong>You need:</strong> {esc(act["need"])}</p>'
        f'<ol>{steps}</ol>'
        f'<p class="bc-activity-why">{esc(act["why"])}</p>'
        '<p class="quiz-buttons bc-no-print"><button type="button" class="quiz-button" data-bc-print>Print this activity</button></p></section>')


def blocks_section_content(course, section):
    """One section page: the game (js/blocks-course.js reads the JSON in the page), then the Grown-up corner."""
    crumb = (f'<a href="../index.html">Home</a> / <a href="index.html">{esc(course["crumb"])}</a> / '
             f'<span aria-current="page">Section {section["number"]}: {esc(section["title"])}</span>')
    built = bc_built(course)
    later = [s for s in built if s["number"] > section["number"]]
    data = {"course": course["slug"], "section": section["number"], "title": section["title"], "sticker": section["sticker"],
            "next": f'{later[0]["id"]}.html' if later else "", "home": "index.html", "puzzles": section["puzzles"],
            "certificate": bool(section.get("certificate"))}
    for k in ("repeat_max", "nest", "max_blocks", "reorder", "scroll_to_board", "help", "calm_snow", "words", "guide"):     # a course's own limits and settings for the game (Code with Tobbo has none)
        if k in course:
            data[k] = course[k]
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return (
        f'{bc_page_open(course)}\n'
        '<div class="course-card course-card--split bc-one">'
        f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
        f'<h1>Section {section["number"]}: {esc(section["title"])}</h1>'
        f'<p class="lead">{esc(section["summary"])}</p>\n'
        f'<div class="bc-app" data-bc-app><script type="application/json" data-bc-data>{payload}</script>'
        '<noscript><p>This game needs JavaScript. Please turn it on in your browser.</p></noscript></div>\n'
        f'{bc_certificate(section, course)}'
        f'{bc_grownups_menu()}\n'
        f'{bc_grownup_corner(section)}\n'
        f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>'
        '</div>\n</div>')


def bc_certificate(section, course=None):
    """Last section only: the "I am a coder!" certificate, locked until the section sticker is won. js/blocks-course.js
    shows it and fills in Tobbo, the date and the child's own snow path as real code; it prints on its own.
    "stickers": true (Tobbo's Coding Quest) puts the course's stickers on it too."""
    cert = section.get("certificate")
    if not cert:
        return ""
    return (
        f'<section class="bc-card bc-cert" data-bc-cert data-bc-section="{section["number"]}" aria-labelledby="bc-cert-title">'
        '<h2 id="bc-cert-title">Certificate</h2>'
        '<p class="bc-cert-locked" data-bc-cert-locked>Finish all the puzzles in this section to win the certificate.</p>'
        '<div class="bc-cert-paper" data-bc-cert-paper hidden>'
        '<div class="bc-cert-pip" data-bc-pip aria-hidden="true"></div>'
        '<p class="bc-cert-big">I am a coder!</p>'
        '<p class="bc-cert-name"><input type="text" maxlength="30" autocomplete="off" aria-label="Your child\'s name (not saved)" placeholder="Name"></p>'
        f'<p>{esc(cert["text"])}</p>'
        + (bc_sticker_slots(course, "bc-stickers bc-cert-stickers", "My stickers") if cert.get("stickers") and course else "") +
        '<div data-bc-cert-code-box><p class="bc-cert-code-title">My real code:</p><pre class="bc-realcode" data-bc-cert-code></pre></div>'
        '<p data-bc-cert-date></p></div>'
        '<p class="quiz-buttons bc-no-print" data-bc-cert-buttons hidden>'
        '<button type="button" class="quiz-button" data-bc-print-cert>Print the certificate</button>'
        '<button type="button" class="quiz-button pdf-secondary" data-bc-cert-hear>Hear it</button></p>'
        f'<p>{esc(cert["next"])} <a href="{cert["link"]}">{esc(cert["link_text"])}</a>.</p></section>\n')


def blocks_json_ld(course):
    """schema.org Course markup for the landing page."""
    data = {
        "@context": "https://schema.org", "@type": "Course", "name": course["page_title"], "description": course["description"],
        "inLanguage": "en", "educationalLevel": "Beginner", "isAccessibleForFree": True,
        "teaches": course.get("teaches", "First programming ideas: instructions, sequence, debugging, loops and events, with picture blocks"),
        "audience": {"@type": "EducationalAudience", "educationalRole": "student",
                     "audienceType": course.get("audience", "Children aged 4 to 5 with a grown-up")},
        "provider": {"@type": "Organization", "name": "Compute Lounge", "sameAs": SITE_URL},
        "offers": {"@type": "Offer", "category": "Free", "price": 0, "priceCurrency": "USD"},
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT3H"},
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n  '


def blocks_scripts(course):
    game = '<script src="../js/blocks-game.js" defer></script>\n  ' if course.get("game") else ""      # before blocks-course.js, which starts the page
    return '<script src="../js/confirm-dialog.js" defer></script>\n  ' + game + '<script src="../js/blocks-course.js" defer></script>\n  '


def bc_section_text(section):
    """Plain text of a section for the site search: the spoken instructions and the Grown-up corner."""
    g = section["grownups"]
    parts = [t for p in section["puzzles"] for t in [s["say"] for s in p.get("lesson", {}).get("steps", [])] + [p["say"]]] + [g["learn"]] + [f"{w}: {m}" for w, m in g["words"]] + g["help"]
    parts += [g["activity"]["title"], g["activity"]["need"]] + g["activity"]["steps"]
    parts = [p.replace("{gift}", "present").replace("{home}", "Christmas tree") for p in parts]
    return "<p>" + "</p><p>".join(esc(p) for p in parts) + "</p>"


def blog_categories_card(prefix="", current="", sticky=False):
    """The Blog categories card in the right-hand column of the Blog landing pages (sticky there) and the timeline pages:
    every category and timeline with its number of pages. `current` is the section being viewed."""
    rows = []
    links = []
    for key, category in BLOG_CATEGORIES.items():
        landing = key == VGA_LANDING["category"]   # shown as Video Game Articles, linking to its landing page
        if key in series_only():
            continue
        links.append((VGA_LANDING["slug"] if landing else key, VGA_LANDING["label"] if landing else category["label"],
                      landing_count(key)))
        if landing:   # the series you are in has a row of its own, under Video Game Articles
            shown = VGA_SERIES if current == VGA_LANDING["slug"] else (current,) if current in VGA_SERIES else ()
            links += [(k, BLOG_CATEGORIES[k]["label"], sum(1 for p in BLOG["posts"] if p["category"] == k))
                      for k in shown if current != VGA_LANDING["slug"] or k == key]
    links += [(tl["slug"], tl["title"], len(tl["entries"])) for tl in live_timelines()]
    for folder, name, count in links:
        label = f'{esc(name)} ({count or "soon"})'
        rows.append(f'<li><span class="unit-current" aria-current="page">{label}</span></li>' if folder == current
                    else f'<li><a href="{prefix}{folder}/index.html">{label}</a></li>')
    back = f'<p class="unit-back"><a href="{prefix}index.html">All Blog</a></p>\n' if prefix else ""
    return (f'<div class="unit-box news-box{" news-box--sticky" if sticky else ""}">\n<h2 class="unit-box-title" id="blog-box-title">Blog categories</h2>\n'
            f'<ul class="unit-list">{"".join(rows)}</ul>\n{back}</div>\n')


def blog_side(current="", prefix=""):
    """The right-hand column of a Blog landing page. Hidden on phones and tablets, where the tabs hold the same links."""
    return f'<aside class="lesson-side" aria-label="Blog menu">\n{blog_categories_card(prefix, current, sticky=True)}</aside>\n'


# Short texts for the cards under "Categories" on the Blog page, so that each fits three lines.
# Blog page category names use the same colours as the tags on the article cards.
def category_tag(name):
    """The coloured landing page name on an article or timeline page."""
    return f'<span class="cat {SHELF_CLASS.get(name, 'cat--computing')}">{esc(name)}</span>'

SHELF_CLASS = {"Computing History": "cat--computing", "Computing History Timeline": "cat--computing-tl",
               "Gaming History": "cat--gaming", "Gaming History Timeline": "cat--gaming-tl",
               "Video Game Articles": "cat--top10",
               # Guides page categories: their own colours, not the blog ones.
               "Coding": "cat--guide-code", "Web Design": "cat--guide-web", "3D Design": "cat--guide-3d", "Artificial Intelligence": "cat--guide-ai"}
SHELF_TEXT = {
    "computing-history": "How computers, networks and software developed, with sources for each story.",
    "gaming-history": "The companies, consoles and games that shaped video gaming, then and now.",
    "video-games": "Top-10 lists of the best-selling games on classic consoles, with more on the way.",
    "computing-history-timeline": "From a notched bone to AI: the major steps, with one short page for each.",
    "gaming-history-timeline": "From a 1947 patent to today's consoles, with one short page for each moment.",
}


def shelf_cards(sections, root, prefix=""):
    """The picture cards for categories and timelines: (href, image, alt, name, count, text) each."""
    return "".join(
        f'<a class="shelf" href="{prefix}{href}"><span class="story-pic"><img src="{root}{image}" alt="{esc(alt)}" width="1200" height="900" loading="lazy" decoding="async"></span>'
        f'<span class="shelf-name" role="heading" aria-level="3"><span class="cat {SHELF_CLASS.get(name, 'cat--computing')}">{esc(name)}</span></span><span class="story-meta">{esc(n)}</span><span class="shelf-text">{esc(text)}</span></a>'
        for href, image, alt, name, n, text in ((h, i, a, m, c, SHELF_TEXT.get(h.split("/")[0], t)) for h, i, a, m, c, t in sections))


# Landing pages for Blog menu rows that have their own page. Keyed by the row heading in BLOG_MENU_ROWS.
BLOG_GROUP_PAGES = {
    "Historical Timelines": {
        "slug": "timelines",
        "description": "Interactive timelines of computing and gaming history, with one short page for each key development and its sources.",
        "intro": "See the big moments in order. Each timeline has one short page for each development, with its sources and picture credit.",
    },
}


def blog_group_url(heading, root=""):
    return f'{root}blog/{BLOG_GROUP_PAGES[heading]["slug"]}/index.html'


def blog_group_content(heading):
    """The landing page for one Blog menu row: the band, then a picture card for each section in the row."""
    page = BLOG_GROUP_PAGES[heading]
    crumb = f'<a href="../../index.html">Home</a> / <a href="../index.html">Blog</a> / <span aria-current="page">{heading}</span>'
    sections, hero, whole = [], None, False
    for key in dict(BLOG_MENU_ROWS)[heading]:
        if key == "timelines":
            for tl in live_timelines():
                pic = timeline_picture(tl)
                sections.append((f'{tl["slug"]}/index.html', pic["image"], pic["image_alt"], tl["title"], plural(len(tl["entries"]), "development"), tl["summary"]))
                hero = hero or (pic["image"], pic["image_alt"], re.search(r"<figcaption>(.*?)</figcaption>", pic["body"], re.S).group(1))
        else:
            category = BLOG_CATEGORIES[key]
            n = sum(1 for p in BLOG["posts"] if p["category"] == key)
            sections.append((f"{key}/index.html", category["image"], category["image_alt"], category["label"], plural(n, "article"), category["description"]))
            hero = hero or (category["image"], category["image_alt"], category["image_caption"])
            whole = whole or category.get("image_whole", False)
    return landing_page(
        crumb, f'{landing_band(crumb, heading, esc(page["intro"]), *hero, "../../", whole=whole)}{blog_tabs(prefix="../")}',
        f'<section class="lx-sec lx-sec--paper" aria-labelledby="blog-group"><div class="lx-in"><h2 id="blog-group">Choose a section</h2>'
        f'<div class="shelves">{shelf_cards(sections, "../../", "../")}</div></div></section>',
        blog_side(prefix="../"), side_class=" lx-layout--blog"
    )


def blog_index_content(page_no=1):
    crumb = '<a href="../index.html">Home</a> / <span aria-current="page">Blog</span>'
    sections = []   # (href, image, alt, name, count, text) for each category and timeline
    for key, category in BLOG_CATEGORIES.items():
        if key in series_only():
            continue
        page = VGA_LANDING if key == VGA_LANDING["category"] else category
        n = landing_count(key)
        sections.append((f'{page.get("slug", key)}/index.html', page["image"], page["image_alt"], page["label"], plural(n, "article") if n else "Coming soon", page["description"]))
    for tl in live_timelines():
        pic = timeline_picture(tl)
        sections.append((f'{tl["slug"]}/index.html', pic["image"], pic["image_alt"], tl["title"], plural(len(tl["entries"]), "development"), tl["summary"]))
    categories = shelf_cards(sections, "../")
    hero = next((p for p in BLOG["posts"] if p["id"] == BLOG_HERO["post"]), BLOG["posts"][0])
    caption = f'Pictured: {BLOG_HERO["caption"]}, from <a href="{blog_url(hero).removeprefix("blog/")}">{esc(hero["title"])}</a>'
    return landing_page(
        crumb, f'{landing_band(crumb, "Blog", BLOG_INTRO, BLOG_HERO["image"], BLOG_HERO["alt"], caption)}'
        f'{blog_tabs()}',
        f'<section class="lx-sec lx-sec--paper" id="categories" aria-labelledby="blog-cats"><div class="lx-in"><h2 id="blog-cats">Categories</h2><div class="shelves">{categories}</div></div></section>'
        f'<section class="lx-sec" aria-labelledby="blog-latest"><div class="lx-in"><h2 id="blog-latest">Latest articles</h2>{blog_stories(BLOG["posts"], "../", lambda p: blog_url(p).removeprefix("blog/"), page=page_no)}</div></section>',
        blog_side(), landing_pager(BLOG_PAGER), side_class=" lx-layout--blog"
    )


# The photo at the top of the Blog page: from one of our own articles, which carries the full credit and licence.
BLOG_HERO = {"post": "the-bbc-micro-and-the-zx-spectrum", "image": "images/blog/bbc-spectrum-keys.webp",
             "alt": "The keyboard of a BBC Micro home computer, with black keys and a row of red function keys along the top",
             "caption": "a BBC Micro"}
BLOG_VISIBLE = 12   # article cards shown before the "Show more articles" fold (12 fills rows of 4 or 3)


def blog_stories(posts, root, href, meta=None, lead=True, page=1):
    """The newest article large (lead), then the others as cards. lead=False: every article is a card."""
    meta = meta or blog_label
    card = lambda p, kind: story_card(href(p), p["image"], p["image_alt"], p["title"], meta(p), p["summary"], root, kind)
    top, rest = (card(posts[0], "lead"), posts[1:]) if lead else ("", posts)
    pages = blog_page_count(posts, lead)
    if pages == 1:
        return top + (story_grid([card(p, "card") for p in rest], BLOG_VISIBLE, "Show more articles", "Show fewer articles") if rest else "")
    name = lambda n: "index.html" if n == 1 else f"page-{n}.html"
    links = [(name(n), str(n), n == page) for n in range(1, pages + 1)]
    if page > 1:
        links.insert(0, (name(page - 1), "Previous", False))
    if page < pages:
        links.append((name(page + 1), "Next", False))
    cards = "".join(card(p, "card") for p in rest[(page - 1) * LIST_PAGE_SIZE:page * LIST_PAGE_SIZE])
    return (top if page == 1 else "") + f'<div class="stories stories--grid">{cards}</div>' + page_links(links, "Article pages")


def blog_category_content(key, page=1):
    category = BLOG_CATEGORIES[key]
    crumb = f'<a href="../../index.html">Home</a> / <a href="../index.html">Blog</a> / {vga_crumb_mid(key)}<span aria-current="page">{esc(category["label"])}</span>'
    posts = [p for p in BLOG["posts"] if p["category"] == key]
    top10 = key == VGA_LANDING["category"]
    if not posts:
        listing = '<p class="lx-note">The first article in this category is coming soon.</p>'
    else:
        if top10:   # the Mega Drive card keeps its own picture
            posts = [dict(x, image=VGA_CARD_IMAGES[x["id"]][0], image_alt=VGA_CARD_IMAGES[x["id"]][1]) if x["id"] in VGA_CARD_IMAGES else x for x in posts]
        listing = blog_stories(posts, "../../", lambda p: f'{p["id"]}.html', lambda p: f'{long_date(p["published"])}, {p["minutes"]} min read', lead=False, page=page)
    timeline = next((tl for tl in live_timelines() if tl["slug"] == category.get("timeline")), None)
    link = ""
    if timeline:
        pic = timeline_picture(timeline)
        link = (f'<a class="timeline-link" href="../{timeline["slug"]}/index.html"><img src="../../{pic["image"]}" alt="{esc(pic["image_alt"])}" width="1200" height="900" loading="lazy" decoding="async">'
                f'<span><span class="timeline-link-name">See the {esc(timeline["title"])}</span><span>{esc(timeline["menu_blurb"])}, with {plural(len(timeline["entries"]), "short page")} to read.</span></span></a>')
    foot_links = list(HISTORY_PAGERS.get(key, ()))
    if key in VGA_SERIES and not top10:
        foot_links.append(("prev", "Previous", VGA_LANDING["label"], vga_landing_url("../../")))
    if top10:   # previous = the Video Game Articles page above it, next = the first console article
        foot_links.append(("prev", "Previous", VGA_LANDING["label"], vga_landing_url("../../")))
        first = next((p for i, _ in VGA_CONSOLES for p in posts if p["id"] == i), None)
        if first:
            foot_links.append(("next", "Next", first["title"], f'{first["id"]}.html'))
    about = "".join(f"<p>{esc(text)}</p>" for text in category.get("body", []))
    return landing_page(
        crumb, f'{landing_band(crumb, category["label"], esc(category["intro"]), category["image"], category["image_alt"], category["image_caption"], "../../", whole=category.get("image_whole", False))}'
        f'{blog_tabs(key, "../")}',
        f'<section class="lx-sec" aria-labelledby="cat-articles"><div class="lx-in"><h2 id="cat-articles">Articles</h2>{listing}{link}</div></section>'
        f'<section class="lx-sec lx-sec--paper" aria-labelledby="cat-about"><div class="lx-in about-cols"><h2 id="cat-about">About these articles</h2><div>{about}</div></div></section>',
        blog_side(key, "../"), landing_pager(foot_links), " lx-layout--blog"
    )


def article_contents_html(items):
    """The "In this article" list. A list of more than 10 sections shows the first 8 and a button for the rest
    (desktop, same collapse as "In this unit": css .unit-collapsible and the click handler in js/main.js).
    Without JavaScript, or on phones and tablets, every section shows."""
    n = len(items)
    if n <= 10:
        return f'<ul class="unit-list news-stories">{"".join(items)}</ul>\n'
    shown = 8
    marked = [s.replace("<li>", '<li class="unit-more">', 1) if k >= shown else s for k, s in enumerate(items)]
    more, less = f"Show {n - shown} more sections", "Show fewer sections"
    return (f'<div class="unit-collapsible">'
            f'<ul class="unit-list news-stories" id="article-contents">{"".join(marked)}</ul>'
            f'<button type="button" class="unit-more-btn" aria-controls="article-contents" '
            f'aria-expanded="false" data-more="{more}" data-less="{less}">{more}</button></div>\n')

BLOG_FLOAT_MIN = 800   # characters of text a picture needs beside it to float right (about its own height of text)


def _blog_text_len(html):
    return len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip())


def _blog_override(figure):
    """The per-picture marker from the source file: data-layout="float" or "block", or None if the picture has none."""
    m = re.search(r'data-layout="(float|block)"', figure)
    return m.group(1) if m else None


def _blog_alone(tokens, figs, k):
    """True when picture k is the only picture in its section (no heading between it and the neighbouring pictures)."""
    i = figs[k]
    before = k == 0 or "<h2" in tokens[i - 1]
    after = k + 1 == len(figs) or "<h2" in tokens[figs[k + 1] - 1]
    return before and after


def arrange_blog_figures(body):
    """Decides how each blog picture sits, from the text around it (the source files are never changed).
    - Enough text after it (BLOG_FLOAT_MIN characters, up to the next picture or heading): it floats right beside the text.
    - Not enough text: it is a half-width picture on its own row between paragraphs (class lesson-figure--block).
    - Two pictures in the same section where the first has too little text: they share one row, side by side
      (<div class="blog-figure-row">), at the first picture's place.
    css/styles.css ("Blog") sets the look; phones keep their single column."""
    tokens, pos = [], 0   # alternating text and picture pieces: text, fig, text, fig, ... text
    for m in BLOG_FIGURE.finditer(body):
        tokens += [body[pos:m.start()], m.group(0)]
        pos = m.end()
    tokens.append(body[pos:])
    mark = lambda fig, cls: fig.replace('class="lesson-figure', f'class="lesson-figure {cls}', 1)   # also genre-art figures
    figs = list(range(1, len(tokens), 2))
    k = 0
    while k < len(figs):
        i = figs[k]
        override = _blog_override(tokens[i])   # data-layout="float" or "block" in the source overrides the rule
        beside = _blog_text_len(re.split(r"<h2\b", tokens[i + 1], 1)[0])
        if override == "float" or (override is None and beside >= BLOG_FLOAT_MIN):
            k += 1
            continue
        if override == "block":
            tokens[i] = mark(tokens[i], "lesson-figure--block")
            k += 1
            continue
        if override is None and _blog_alone(tokens, figs, k):
            k += 1   # a single picture in its section always floats right, even with little text beside it
            continue
        same_section = k + 1 < len(figs) and "<h2" not in tokens[i + 1]
        if same_section:
            j = figs[k + 1]
            tokens[i] = f'<div class="blog-figure-row">{mark(tokens[i], "lesson-figure--row")}{mark(tokens[j], "lesson-figure--row")}</div>'
            tokens[j] = ""
            k += 2
        else:
            tokens[i] = mark(tokens[i], "lesson-figure--block")
            k += 1
    return "".join(tokens)


def blog_picture_warnings(posts):
    """Warnings for check.py: pictures with too little text beside them (BLOG_FLOAT_MIN) that will sit on their own row."""
    out = []
    for post in posts:
        body = post["body"]
        figs = list(BLOG_FIGURE.finditer(body))
        for n, m in enumerate(figs):
            end = figs[n + 1].start() if n + 1 < len(figs) else len(body)
            beside = _blog_text_len(re.split(r"<h2\b", body[m.end():end], 1)[0])
            before = n == 0 or "<h2" in body[figs[n - 1].end():m.start()]
            after = n + 1 == len(figs) or "<h2" in body[m.end():figs[n + 1].start()]
            alone = before and after   # a single picture in its section floats right, so it gets no warning
            if _blog_override(m.group(0)) is None and beside < BLOG_FLOAT_MIN and not alone:
                out.append(f"{post['category']}/{post['id']}: picture {n + 1} has {beside} characters of text beside it "
                           f"(needs {BLOG_FLOAT_MIN} to float right); it sits on its own row")
    return out

MAGAZINE_CATEGORIES = set(VGA_SERIES)   # blog categories whose numbered game sections get the magazine layout
VGA_FACTS = ("Play it today", "Price at launch", "Music", "Speedrun record")   # the "Fast facts" box (2 x 2)
VGA_FACT_CLASS = {"Play it today": "play", "Price at launch": "price", "Music": "music", "Speedrun record": "speed"}   # one colour each


def magazine_games(body):
    """Mark's request (20 Dec 2026): the Video Game Articles looked bare, so each numbered game section ("1. Title: 40 million
    copies") is laid out like a magazine feature. Only wrappers are added, so the article text is never changed:
    - header: big rank number, the heading and the picture side by side;
    - story: the five main parts (release, kind of game, sales, reception, why it matters) in two columns;
    - "Did you know?": a highlighted box; "Play it today", "Price at launch", "Music", "Speedrun record": a Fast facts box.
    css/styles.css ("Video Game Articles") sets the look; phones keep one column. Runs after arrange_blog_figures."""
    table_wrap = '<div class="table-wrap">' in body
    if table_wrap:   # "Top 10 table" links land on the table itself, not the heading under the page header (Mark, 20 Dec 2026)
        body = body.replace('<div class="table-wrap">', '<div class="table-wrap" id="top-10-table">', 1)
    pieces = re.split(r"(?=<h2\b)", body)
    out = []
    # names for the "Previous game / Next game" links (Mark, 20 Dec 2026); tags removed so no link nests in another
    game_names = {int(n): re.sub(r"<[^>]+>", "", t).rpartition(": ")[0] or re.sub(r"<[^>]+>", "", t)
                  for n, t in re.findall(r"<h2[^>]*>(\d+)\. (.*?)</h2>", body, re.S)}
    first_h2 = re.search(r'<h2 id="([^"]+)"', body)
    table_id = first_h2.group(1) if first_h2 else ""
    if table_wrap:
        table_id = "top-10-table"
    for piece in pieces:
        # arrange_blog_figures puts neighbouring pictures in a side-by-side row; here each picture is placed by the game layout instead
        piece = re.sub(r'<div class="blog-figure-row">(.*?)</div>', r"\1", piece, flags=re.S).replace(" lesson-figure--row", "")
        m = re.match(r'(<h2[^>]*>(\d+)\. .*?</h2>)\s*((?:<figure\b.*?</figure>\s*)*)(.*)$', piece, re.S)
        if not m:
            out.append(piece)
            continue
        heading, rank, figures, rest = m.group(1), m.group(2), m.group(3) or "", m.group(4)
        # a game can have more than one picture (Mark, 20 Dec 2026): the first sits in the header, the others follow it in their own box
        pics = re.findall(r"<figure\b.*?</figure>", figures, re.S)
        figure = pics[0] if pics else ""
        extra = f'<div class="vga-extra">{"".join(pics[1:])}</div>' if len(pics) > 1 else ""
        # One number only (Mark, 20 Dec 2026): the number, the name and the copies sold are three parts of the h2,
        # the copies on their own line under the name. The words are the same as the source heading.
        hm = re.match(r'(<h2[^>]*>)\d+\. (.*?)</h2>', heading, re.S)
        name, _, copies = hm.group(2).rpartition(": ")
        if not name:   # a heading with no ": " (such as "4. Fantasy Zone") is all name, with no copies line
            name, copies = copies, ""
        heading = (f'{hm.group(1)}<span class="vga-num">{rank}</span> <span class="vga-name">{name}</span>'
                   + (f' <span class="vga-copies">{copies}</span>' if copies else "") + '</h2>')
        parts = re.split(r"(?=<h3>)", rest)
        lead = parts[0]   # anything before the first h3 (normally empty)
        story, did, facts = [], "", []
        for part in parts[1:]:
            name = re.match(r"<h3>(.*?)</h3>", part, re.S).group(1)
            if name == "Did you know?":
                did = f'<div class="vga-did">{part.strip()}</div>'
            elif name in VGA_FACTS:
                plain = re.sub(r"<[^>]+>", "", part)
                if name == "Price at launch" and "no reliable record" in plain and len(plain) < 120:
                    continue   # a tile that only says no price is known is left out (Mark, 20 Dec 2026); tiles with other facts stay
                facts.append(f'<div class="vga-fact vga-fact--{VGA_FACT_CLASS[name]}">{part.strip()}</div>')
            else:
                story.append(f'<div class="vga-part">{part.strip()}</div>')
        out.append(
            f'<section class="vga-game">\n<div class="vga-head">'
            f'<div class="vga-title">{heading}</div>{figure}</div>{extra}\n{lead}'
            f'<div class="vga-story">{"".join(story)}</div>\n{did}\n'
            + (f'<div class="vga-facts" role="group" aria-label="Fast facts">{"".join(facts)}</div>\n' if facts else "")
            + vga_game_nav(int(rank), game_names, table_id)
            + '</section>\n')
    return "".join(out)


def vga_game_nav(rank, names, table_id):
    """Links at the end of each game: previous game and back to the top 10 table (no link to the next game, Mark, 20 Dec 2026)."""
    links = []   # only the Top 10 table link, on the left: no previous or next game links (Mark, 20 Dec 2026)
    if table_id:
        links.append(f'<a class="vga-nav-top" href="#{table_id}"><span aria-hidden="true">&uarr;</span> Top 10 table</a>')
    return f'<nav class="vga-nav" aria-label="Game {rank} navigation">{"".join(links)}</nav>\n' if links else ""


SERIES_ORDER = {"video-game-articles": [i for i, _ in VGA_CONSOLES]}   # pager follows the console card order (Mark, 21 Dec 2026)
STICKY_CATEGORY_CARD = set(VGA_SERIES)   # blog categories whose article list is the sticky right-hand card


def blog_post_content(post):
    """One article: the lesson layout (cards on the left, sticky "In this article" card on the right).
    Pictures are written once in the source, next to the text they belong to. They float right on tablets and
    larger and sit full width on phones (css/styles.css, "Blog")."""
    category = BLOG_CATEGORIES[post["category"]]
    crumb = (f'<a href="../../index.html">Home</a> / <a href="../index.html">Blog</a> / {vga_crumb_mid(post["category"])}'
             f'<a href="index.html">{esc(category["label"])}</a> / <span aria-current="page">{esc(post["title"])}</span>')
    same = [p for p in BLOG["posts"] if p["category"] == post["category"]]
    pos = same.index(post)
    newer, older = (same[pos - 1] if pos > 0 else None), (same[pos + 1] if pos < len(same) - 1 else None)
    links = []
    if older:
        links.append(f'<a class="guide-nav-link guide-nav-prev" href="{older["id"]}.html" rel="prev">{ARROW_LEFT}'
                     f'<span class="guide-nav-text"><span class="guide-nav-label">Older article</span>'
                     f'<span class="guide-nav-title">{esc(older["title"])}</span></span></a>')
    if newer:
        links.append(f'<a class="guide-nav-link guide-nav-next" href="{newer["id"]}.html" rel="next">'
                     f'<span class="guide-nav-text"><span class="guide-nav-label">Newer article</span>'
                     f'<span class="guide-nav-title">{esc(newer["title"])}</span></span>{ARROW_RIGHT}</a>')
    pager = f'<nav class="guide-nav" aria-label="Older and newer articles">{"".join(links)}</nav>' if links else ""
    series = SERIES_ORDER.get(post["category"])
    if series and post["id"] in series:
        # Mark's request (20 Dec 2026): the top 10 pages go through the consoles in a fixed order, not by date
        by_id = {p["id"]: p for p in same}
        k = series.index(post["id"])
        prev_post = by_id.get(series[k - 1]) if k > 0 else None
        next_post = by_id.get(series[k + 1]) if k < len(series) - 1 else None
        links = []
        if prev_post:
            links.append(f'<a class="guide-nav-link guide-nav-prev" href="{prev_post["id"]}.html" rel="prev">{ARROW_LEFT}'
                         f'<span class="guide-nav-text"><span class="guide-nav-label">Previous</span>'
                         f'<span class="guide-nav-title">{esc(prev_post["title"])}</span></span></a>')
        else:   # the first console article goes back to the Top 10 main page (Mark, 22 Dec 2026)
            links.append(f'<a class="guide-nav-link guide-nav-prev" href="index.html" rel="prev">{ARROW_LEFT}'
                         f'<span class="guide-nav-text"><span class="guide-nav-label">Previous</span>'
                         f'<span class="guide-nav-title">{esc(category["label"])}</span></span></a>')
        if next_post:
            links.append(f'<a class="guide-nav-link guide-nav-next" href="{next_post["id"]}.html" rel="next">'
                         f'<span class="guide-nav-text"><span class="guide-nav-label">Next</span>'
                         f'<span class="guide-nav-title">{esc(next_post["title"])}</span></span>{ARROW_RIGHT}</a>')
        pager = f'<nav class="guide-nav" aria-label="Previous and next console">{"".join(links)}</nav>' if links else ""
    body = arrange_blog_figures(post["body"].replace("{{root}}", "../../"))
    magazine = post["category"] in MAGAZINE_CATEGORIES
    if magazine:
        body = magazine_games(body)
    first = [True]

    def lazy(match):   # every picture after the first loads lazily; the first is the one at the top of the page
        if first[0]:
            first[0] = False
            return match.group(0)
        return match.group(0).replace("<img ", '<img loading="lazy" decoding="async" ', 1)
    body = re.sub(r"<img\b[^>]*>", lazy, body)
    updated = (f' &middot; Updated {esc(long_date(post["updated"]))}' if post["updated"] != post["published"] else "")
    rows = "".join(
        f'<li><span class="unit-current" aria-current="page">{esc(p["title"])}</span></li>' if p is post
        else f'<li><a href="{p["id"]}.html">{esc(p["title"])}</a></li>' for p in same)
    contents = article_contents_html([f'<li><a href="#{hid}">{re.sub(r"<[^>]+>", "", h)}</a></li>' for hid, h in BLOG_H2.findall(post["body"])])   # tags removed: a heading's own link would nest inside this one
    side = ('<aside class="lesson-side" aria-label="Article menus">\n'
            f'<div class="unit-box news-box">\n<h2 class="unit-box-title" id="unit-box-title">{esc(category["label"])}</h2>\n'
            f'<ul class="unit-list">{rows}</ul>\n<p class="unit-back"><a href="index.html">All {esc(category["label"])}</a></p>\n</div>\n'
            '<div class="unit-box news-week-box blog-toc">\n<h2 class="unit-box-title" id="news-week-title">In this article</h2>\n'
            f'{contents}</div>\n</aside>\n')
    if post["category"] in STICKY_CATEGORY_CARD:
        # Mark's request (19 Dec 2026): on these articles the list of the category's other posts is the sticky card.
        # "In this article" comes first and scrolls away (desktop only); the category card is last, so it sticks.
        side = ('<aside class="lesson-side" aria-label="Article menus">\n'
                '<div class="unit-box news-box news-week-box blog-toc">\n<h2 class="unit-box-title" id="news-week-title">In this article</h2>\n'
                f'{contents}</div>\n'
                f'<div class="unit-box news-box news-box--sticky">\n<h2 class="unit-box-title" id="unit-box-title">{esc(category["label"])}</h2>\n'
                f'<ul class="unit-list">{rows}</ul>\n<p class="unit-back"><a href="index.html">All {esc(category["label"])}</a></p>\n</div>\n</aside>\n')
    intro_html, games_html = body, ""
    if magazine and '<section class="vga-game">' in body:
        cut = body.index('<section class="vga-game">')
        intro_html, games_html = body[:cut], body[cut:]
    return (
        '<div class="lesson-layout">\n<article class="lesson">\n'
        '<section class="lesson-card blog-article">\n'
        '<header class="lesson-head">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n<h1>{esc(post["title"])}</h1>\n'
        f'<p class="lead no-clamp">{esc(post["summary"])}</p>\n'
        f'<p class="blog-meta">{category_tag(parent_label(post["category"]))} Published {esc(long_date(post["published"]))}{updated} &middot; <strong class="blog-read">{post["minutes"]} min read</strong></p>\n'
        '<p class="view-count" data-view-count hidden></p>\n</header>\n'
        f'<div class="blog-body{" blog-body--mag" if magazine else ""}">\n{intro_html}\n</div>\n'
        f'</section>\n'
        # Video Game Articles (Mark, 20 Dec 2026): the ten games are their own card between the intro card and the links card
        + (f'<section class="lesson-card blog-article blog-article--games">\n<div class="blog-body blog-body--mag">\n{games_html}\n</div>\n</section>\n' if games_html else "")
        +
        # the pager and breadcrumb sit in their own card, as on news articles (Mark, 20 Dec 2026)
        f'<section class="lesson-card lesson-foot">\n{pager}\n<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n</section>\n'
        f'</article>\n{side}</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>'
    )


def blog_json_ld(post):
    """schema.org BlogPosting markup (headline, image, dates and author, as Google's article guidance asks)."""
    data = {
        "@context": "https://schema.org", "@type": "BlogPosting", "headline": post["title"],
        "description": meta_description(post["summary"]), "inLanguage": "en",
        "image": [f"{SITE_URL}/{post['image']}"],
        "datePublished": post["published"].isoformat(), "dateModified": post["updated"].isoformat(),
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{SITE_URL}/{blog_url(post)}"},
        "articleSection": BLOG_CATEGORIES[post["category"]]["label"], "wordCount": post["words"],
        "author": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/"},
        "publisher": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/",
                      "logo": {"@type": "ImageObject", "url": f"{SITE_URL}/images/brand/computelounge-logo-light.svg"}},
    }
    if post["keywords"]:
        data["keywords"] = post["keywords"]
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n  '


# ---------- Timelines (content/blog/<slug>/, one folder per timeline in TIMELINES) ----------
# Each timeline is a blog section of short pages, one per development, plus an intro page with a scrollable timeline.
# Each entry file starts with <!--timeline {"title", "date_label", "sort_year", "era", "summary", "image", "image_alt",
# "published"} -->, then its description paragraphs, one <figure class="lesson-figure"> and a Sources list.
# The page puts the description on the left and the picture on the right (desktop); phones show them one under the other.
# The planned list of every development is in plan.csv in the same folder (Mark's batches).
# To add a timeline: add a dict to TIMELINES (menus, Blog index, site map and search follow this order), an icon in
# BLOG_ICONS under the same slug, and the folder content/blog/<slug>/ with timeline.json, plan.csv and the entry files.
# A timeline with no entry files is not built or linked anywhere.
TIMELINE_META = re.compile(r"\A\s*<!--timeline\s*(\{.*?\})\s*-->", re.S)
TIMELINES = [
    {"slug": "computing-history-timeline", "title": "Computing History Timeline",
     "summary": ("From a notched bone to artificial intelligence: the major steps in how people counted, calculated "
                 "and built computers, with one short page for each."),
     "menu_blurb": "Major developments in computing, oldest first",
     "page_title": "From the Ishango Bone to Today",          # added after the title in the intro page's <title>
     "picture": "antikythera-mechanism",                      # the entry whose photo stands for the whole timeline
     "aria_label": "Timeline of computing developments"},     # read out for the scrollable timeline
    {"slug": "gaming-history-timeline", "title": "Gaming History Timeline",
     "summary": ("From a 1947 patent for a screen-based shooting game to today's consoles and phones: the major moments "
                 "in video games, with one short page for each."),
     "menu_blurb": "Major moments in video games, oldest first",
     "page_title": "From the First Screen Games to Today",
     "picture": "pac-man",
     "aria_label": "Timeline of video game history"},
]
for _tl in TIMELINES:   # filled by main() through load_timeline()
    _tl.update(entries=[], eras=[], intro=[], dir=BLOG_DIR / _tl["slug"])


def live_timelines():
    """The timelines that have at least one entry, in TIMELINES order."""
    return [tl for tl in TIMELINES if tl["entries"]]


def load_timeline(tl):
    """Every entry of one timeline, oldest first, plus its eras and intro from timeline.json.
    The build stops with a message if a file is wrong."""
    setup = tl["dir"] / "timeline.json"
    if not setup.exists():
        return {"entries": [], "eras": [], "intro": []}
    config = json.loads(setup.read_text(encoding="utf-8"))
    eras = config["eras"]
    era_keys = {e["key"] for e in eras}
    entries = []
    for file in sorted(tl["dir"].glob("*.html")):
        name = f"content/blog/{tl['slug']}/{file.name}"
        text = file.read_text(encoding="utf-8")
        found = TIMELINE_META.match(text)
        if not found or not BLOG_SLUG.match(file.stem):
            sys.exit(f"Build stopped. {name}: the file must start with a <!--timeline {{...}} --> comment and have a lower-case hyphenated name")
        try:
            meta = json.loads(found.group(1))
            entry = {"id": file.stem, "title": meta["title"].strip(), "date_label": meta["date_label"].strip(),
                     "sort_year": float(meta["sort_year"]), "era": meta["era"], "summary": meta["summary"].strip(),
                     "image": meta["image"].strip(), "image_alt": meta["image_alt"].strip(),
                     "published": date.fromisoformat(meta["published"]),
                     "updated": date.fromisoformat(meta.get("updated", meta["published"])),
                     "read_more": meta.get("read_more", "")}
        except (ValueError, KeyError) as error:
            sys.exit(f"Build stopped. {name}: the <!--timeline --> comment is not valid ({error})")
        body = text[found.end():]
        if entry["era"] not in era_keys:
            sys.exit(f"Build stopped. {name}: era must be one of {sorted(era_keys)}")
        if len(entry["title"]) > 70 or not 90 <= len(entry["summary"]) <= 170:
            sys.exit(f"Build stopped. {name}: the title must be 1 to 70 characters and the summary 90 to 170 characters")
        if not (ROOT / entry["image"]).exists() or not entry["image"].startswith("images/blog/") or len(entry["image_alt"]) < 25:
            sys.exit(f"Build stopped. {name}: image must be a photo under images/blog/ with alt text of 25+ characters")
        figures = BLOG_FIGURE.findall(body)
        if len(figures) != 1 or "Photo:" not in figures[0] or "https://" not in figures[0]:
            sys.exit(f"Build stopped. {name}: an entry needs exactly one picture with a Photo: credit and links")
        if 'id="sources"' not in body or body.count('<li id="src-') < 2:
            sys.exit(f'Build stopped. {name}: an entry needs a Sources list with at least 2 items (<h2 id="sources">)')
        for cited in set(re.findall(r'href="#src-(\d+)"', body)):
            if f'id="src-{cited}"' not in body:
                sys.exit(f"Build stopped. {name}: the citation [{cited}] has no matching source")
        entry["body"] = body
        entries.append(entry)
    entries.sort(key=lambda e: e["sort_year"])
    return {"entries": entries, "eras": eras, "intro": config.get("intro", [])}


def timeline_url(tl, entry=None):
    return f"blog/{tl['slug']}/" + (f'{entry["id"]}.html' if entry else "index.html")


def timeline_picture(tl):
    """The entry whose photo is used for the timeline on landing pages ("picture" in TIMELINES, or the first entry)."""
    return next((e for e in tl["entries"] if e["id"] == tl.get("picture")), tl["entries"][0])


def timeline_graphic(tl, prefix=""):
    """The scrollable timeline: one point per entry, oldest on the left, cards alternating above and below the line
    (one side on phones), with a band per era underneath. js/timeline.js adds the arrow buttons, era jumps and dragging.
    Without JavaScript it is a plain list of links that scrolls sideways."""
    eras = {e["key"]: e for e in tl["eras"]}
    items, bands = [], []
    for k, e in enumerate(tl["entries"]):
        era = eras[e["era"]]
        items.append(
            f'<li class="tl-item" style="--tl-h:{era["hue"]}" data-era="{e["era"]}" data-year="{e["sort_year"]}">'
            f'<a class="tl-card" href="{prefix}{e["id"]}.html">'
            f'<img src="{prefix}../../{e["image"]}" alt="" width="1200" height="900"{' loading="lazy"' if k >= 8 else ''} decoding="async">'
            f'<span class="tl-date">{esc(e["date_label"])}</span><span class="tl-name">{esc(e["title"])}</span></a>'
            f'<span class="tl-dot" aria-hidden="true"></span></li>')
    used = []
    for e in tl["entries"]:
        if not used or used[-1][0] != e["era"]:
            used.append([e["era"], 0])
        used[-1][1] += 1
    for key, count in used:
        era = eras[key]
        bands.append(f'<li class="tl-band" style="--tl-h:{era["hue"]};--tl-n:{count}">'
                     f'<span class="tl-band-name">{esc(era["label"])}</span><span class="tl-band-years">{esc(era["years"])}</span></li>')
    chips = "".join(f'<button type="button" class="tl-era-chip" style="--tl-h:{eras[k]["hue"]}" data-era-jump="{k}">{esc(eras[k]["label"])}</button>'
                    for k, _ in used)
    return (
        '<div class="tl" data-timeline>\n'
        f'<div class="tl-top"><div class="tl-eras" role="group" aria-label="Jump to an era">{chips}</div>'
        '<div class="tl-arrows"><button type="button" class="tl-arrow" data-tl-prev aria-label="Scroll the timeline back in time">&#8592;</button>'
        '<button type="button" class="tl-arrow" data-tl-next aria-label="Scroll the timeline forward in time">&#8594;</button></div></div>\n'
        f'<div class="tl-viewport" data-tl-viewport tabindex="0" aria-label="{tl["aria_label"]}, oldest on the left. Scroll sideways to see more.">\n'
        f'<div class="tl-inner" style="--tl-count:{len(items)}"><ol class="tl-track">{"".join(items)}</ol>\n'
        f'<ol class="tl-bands" aria-hidden="true">{"".join(bands)}</ol></div>\n'
        '</div>\n<p class="tl-hint"><span class="tl-hint-scroll">Drag or swipe the timeline, or use the arrows. Select a development to read about it.</span><span class="tl-hint-snake">Follow the line from left to right, then back from right to left on the next row. Select a development to read about it.</span></p>\n</div>\n')


def timeline_side(tl, current=None):
    rows = "".join(
        f'<li><span class="unit-current" aria-current="page"><span class="tl-side-date">{esc(e["date_label"])}</span> {esc(e["title"])}</span></li>'
        if e is current else
        f'<li><a href="{e["id"]}.html"><span class="tl-side-date">{esc(e["date_label"])}</span> {esc(e["title"])}</a></li>'
        for e in tl["entries"])
    back = '<p class="unit-back"><a href="index.html">See the whole timeline</a></p>\n' if current else ""
    return ('<aside class="lesson-side" aria-label="Blog and timeline menu">\n'
            f'{blog_categories_card("../", "" if current else tl["slug"])}'
            '<div class="unit-box news-box news-box--sticky tl-side-box">\n'
            f'<h2 class="unit-box-title" id="unit-box-title">{tl["title"]}</h2>\n'
            f'<ol class="unit-list tl-side">{rows}</ol>\n{back}</div>\n</aside>\n')


def timeline_index_foot(tl, crumb):
    """The bottom card of the timeline index: button links (back to the Blog, start at the first development) and the breadcrumbs,
    in the same style as the Earlier and Later boxes on each development page."""
    first = tl["entries"][0]
    pager = ('<nav class="guide-nav" aria-label="Blog and first development">'
             f'<a class="guide-nav-link guide-nav-prev" href="../index.html">{ARROW_LEFT}'
             '<span class="guide-nav-text"><span class="guide-nav-label">Back to</span><span class="guide-nav-title">The Blog</span></span></a>'
             f'<a class="guide-nav-link guide-nav-next" href="{first["id"]}.html">'
             f'<span class="guide-nav-text"><span class="guide-nav-label">Start here</span>'
             f'<span class="guide-nav-title">{esc(first["title"])}</span></span>{ARROW_RIGHT}</a></nav>')
    return ('<section class="lesson-card blog-article tl-index-foot">\n<footer class="lesson-foot">\n'
            f'{pager}\n<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n</footer>\n</section>\n')


def timeline_index_content(tl):
    crumb = (f'<a href="../../index.html">Home</a> / <a href="../index.html">Blog</a> / '
             f'<span aria-current="page">{tl["title"]}</span>')
    paragraphs = "".join(f'<p>{text}</p>\n' for text in tl["intro"])   # our own HTML from timeline.json
    pic = timeline_picture(tl)
    band = landing_band(crumb, tl["title"], esc(tl["summary"]), pic["image"], pic["image_alt"],
                        f'Pictured: <a href="{pic["id"]}.html">{esc(pic["title"])}</a>, {esc(pic["date_label"])}', "../../")
    return (
        f'<div class="lx lx-top">{band}{blog_tabs(tl["slug"], "../")}</div>\n'
        '<div class="lesson-layout">\n<article class="lesson">\n'
        f'<section class="lesson-card lesson-head">\n{paragraphs}</section>\n'
        f'<section class="lesson-card tl-card-wrap"><h2 class="news-list-title">The timeline</h2>\n{timeline_graphic(tl)}</section>\n'
        f'{timeline_index_foot(tl, crumb)}'
        '</article>\n'
        f'{timeline_side(tl)}'
        '</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>'
    )


def timeline_entry_content(tl, entry):
    entries = tl["entries"]
    pos = entries.index(entry)
    era = {e["key"]: e for e in tl["eras"]}[entry["era"]]
    crumb = (f'<a href="../../index.html">Home</a> / <a href="../index.html">Blog</a> / '
             f'<a href="index.html">{tl["title"]}</a> / <span aria-current="page">{esc(entry["title"])}</span>')
    body = entry["body"].replace("{{root}}", "../../")
    figure = BLOG_FIGURE.search(body).group(0)
    text, _, rest = body.partition(figure)
    sources = rest.strip()
    links = []
    if pos > 0:
        e = entries[pos - 1]
        links.append(f'<a class="guide-nav-link guide-nav-prev" href="{e["id"]}.html" rel="prev">{ARROW_LEFT}'
                     f'<span class="guide-nav-text"><span class="guide-nav-label">Earlier: {esc(e["date_label"])}</span>'
                     f'<span class="guide-nav-title">{esc(e["title"])}</span></span></a>')
    if pos < len(entries) - 1:
        e = entries[pos + 1]
        links.append(f'<a class="guide-nav-link guide-nav-next" href="{e["id"]}.html" rel="next">'
                     f'<span class="guide-nav-text"><span class="guide-nav-label">Later: {esc(e["date_label"])}</span>'
                     f'<span class="guide-nav-title">{esc(e["title"])}</span></span>{ARROW_RIGHT}</a>')
    if pos == 0:   # the first development has no "Earlier" box, so that place holds a button back to the main timeline
        links.insert(0, f'<a class="guide-nav-link guide-nav-prev tl-back-btn" href="index.html">{ARROW_LEFT}'
                        f'<span class="guide-nav-text"><span class="guide-nav-label">Back to</span>'
                        f'<span class="guide-nav-title">The main timeline</span></span></a>')
    pager = f'<nav class="guide-nav" aria-label="Earlier and later developments">{"".join(links)}</nav>' if links else ""
    more = ""
    if entry["read_more"]:   # a full blog article on the same subject, such as blog/computing-history/colossus.html
        more = f'<p class="tl-more"><a href="../../{entry["read_more"]}">Read the full article</a></p>\n'
    return (
        '<div class="lesson-layout">\n<article class="lesson">\n'
        f'<section class="lesson-card blog-article tl-entry" style="--tl-h:{era["hue"]}">\n'
        '<header class="lesson-head">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n'
        f'<p class="tl-entry-meta">{category_tag(tl["title"])}<span class="tl-entry-date">{esc(entry["date_label"])}</span>'
        f'<span class="tl-entry-era">{esc(era["label"])}</span><span class="tl-entry-pos">{pos + 1} of {len(entries)}</span></p>\n'
        f'<h1>{esc(entry["title"])}</h1>\n</header>\n'
        f'<div class="tl-entry-grid">\n<div class="tl-entry-text">\n{text.strip()}\n{more}<p class="tl-back"><a href="index.html">Back to the {tl["title"]}</a></p>\n</div>\n{figure}\n</div>\n'
        f'<div class="tl-entry-sources">\n{sources}\n</div>\n'
        f'<footer class="lesson-foot">\n{pager}\n<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n</footer>\n'
        '</section>\n</article>\n'
        f'{timeline_side(tl, entry)}'
        '</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>'
    )


def timeline_json_ld(tl, entry):
    data = {
        "@context": "https://schema.org", "@type": "Article", "headline": f'{entry["title"]} ({entry["date_label"]})',
        "description": meta_description(entry["summary"]), "inLanguage": "en",
        "image": [f"{SITE_URL}/{entry['image']}"],
        "datePublished": entry["published"].isoformat(), "dateModified": entry["updated"].isoformat(),
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{SITE_URL}/{timeline_url(tl, entry)}"},
        "isPartOf": {"@type": "CreativeWorkSeries", "name": tl["title"], "url": f"{SITE_URL}/{timeline_url(tl)}"},
        "author": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/"},
        "publisher": {"@type": "Organization", "name": "Compute Lounge", "url": f"{SITE_URL}/",
                      "logo": {"@type": "ImageObject", "url": f"{SITE_URL}/images/brand/computelounge-logo-light.svg"}},
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n  '


def timeline_index_json_ld(tl):
    data = {"@context": "https://schema.org", "@type": "ItemList", "name": tl["title"],
            "itemListOrder": "https://schema.org/ItemListOrderAscending",
            "itemListElement": [{"@type": "ListItem", "position": k, "name": f'{e["title"]} ({e["date_label"]})',
                                 "url": f"{SITE_URL}/{timeline_url(tl, e)}"} for k, e in enumerate(tl["entries"], 1)]}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n  '


# ---------- Tools (PDF tools that run in the visitor's browser) ----------

TOOLS_DIR = ROOT / "content" / "tools"
TOOLS = []   # filled by main() from content/tools/tools.json: [{"id", "title", "summary", "description", "body"}]
TOOLS_INTRO = ("Free tools for working with PDF files, for converting numbers, such as binary, hexadecimal and text codes, for writing web pages and Python programs, and for making practice data. "
               "Each one runs in your own browser, so your files and numbers are never uploaded. The one exception is Live Quiz Maker, which holds a live game on our server until it ends.")

# One small line icon for each tool (24 x 24, drawn with strokes like the Edit PDF toolbar). A tool without an entry here is shown without an icon.
TOOL_ICONS = {
    "merge-pdf": "M3 3h7v7H3zM14 3h7v7h-7zM6.5 10v3H17.5v-3M12 13v3M7 16h10v5H7z",
    "split-pdf": "M5 3h14v6H5zM5 15h14v6H5zM2 12h4M10 12h4M18 12h4",
    "organise-pdf": "M3 4h7v7H3zM14 4h7v7h-7zM3 15h7v5H3zM14 15h7v5h-7z",
    "booklet-pdf": "M3 5h18v14H3zM12 5v14M9 9h6M9 15h6",
    "edit-pdf": "M4 20l1-4L16 5l3 3L8 19zM14 7l3 3",
    "page-numbers": "M5 3h14v18H5zM10 17h4",
    "header-footer": "M5 3h14v18H5zM5 8h14M5 16h14M8 5.5h5M8 18.5h8",
    "add-watermark": "M5 3h14v18H5zM8 16l8-8M8 11l5-5M11 18l5-5",
    "crop-pdf": "M7 2v15h15M2 7h15v15",
    "pdf-properties": "M5 3h14v18H5zM8 8h8M8 12h8M8 16h4",
    "compress-pdf": "M5 3h14v18H5zM12 6v4M10 8l2 2 2-2M12 18v-4M10 16l2-2 2 2",
    "fill-forms": "M5 3h14v18H5zM8 8h3v3H8zM13 9h3M8 15h3v3H8zM13 16h3",
    "protect-pdf": "M5 11h14v10H5zM8 11V7a4 4 0 0 1 8 0v4M12 15v3",
    "unlock-pdf": "M5 11h14v10H5zM8 11V7a4 4 0 0 1 7.5-1.5M12 15v3",
    "images-to-pdf": "M3 4h18v16H3zM3 16l5-5 4 4 3-3 6 6M8.5 7.5a1.5 1.5 0 1 0 .01 0z",
    "file-to-pdf": "M6 2h9l5 5v15H6zM15 2v5h5M13 18v-7M10 14l3-3 3 3",
    "text-extractor": "M5 3h14v18H5zM8 7h8M8 11h8M8 15h5M2 8V3h3M22 16v5h-3",
    "pdf-to-images": "M3 3h8v11H3zM5.5 7h3M5.5 10h3M13 10h8v11h-8zM13 18l3-3 2 2 1-1 2 2M12 6h5M15 4l2 2-2 2",
    "number-base-converter": "M3 4h8v6H3zM13 14h8v6h-8zM7 10v3a2 2 0 0 0 2 2h2M9.5 13l2 2-2 2",
    "twos-complement-converter": "M3 6h8v12H3zM13 6h8v12h-8zM5 12h4M17 9v6M15 12h4",
    "text-to-binary-converter": "M3 4h8v8H3zM5.5 10L7 6l1.5 4M5.8 9h2.4M14 6h7M14 10h7M3 16h18M3 20h12",
    "base64": "M4 7h7v10H4zM13 7h7v10h-7zM11 12h2M7 10v4M17 10v4",
    "caesar-cipher": "M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3M18 3v4h-4M6 21v-4h4M9 10l1.5 4 1.5-4M12 14l1.5-4 1.5 4",
    "morse-code": "M3 12h3M9 12h1.5M13 12h4M20 12h.01M7 8v8M14 8v8",
    "html-css-js-editor": "M3 4h18v16H3zM3 9h18M9 12l-2 2 2 2M15 12l2 2-2 2M13 11l-2 6",
    "python-editor": "M3 4h18v16H3zM3 9h18M6 12l3 2-3 2M11 17h6",
    "cpp-editor": "M3 4h18v16H3zM3 9h18M9.5 12.5a2.5 2.5 0 1 0 0 4M11.5 14.5h3M13 13v3M16 14.5h3M17.500 13v3",
    "linux-terminal": "M3 4h18v16H3zM6 8l3 3-3 3M11 14h3M17 8v8",
    "clackety": "M4 3h3l1 1.5h3L12 3h8v5h-8l-1 1.5H8L7 8H4zM4 8v5h3l1 1.5h3l1-1.5h5V8M4 13v6h3l1 1.5h3l1-1.5h8v-6h-4",
    "markdown-editor": "M3 5h18v14H3zM6 15V9l3 3 3-3v6M17 9v6M15 13l2 2 2-2",
    "flowchart-creator": "M8 2h8v4H8zM12 6v3M12 9l5 4-5 4-5-4zM12 17v2M8 19h8v3H8zM17 13h4v7.5h-5",
    "random-data-generator": "M3 4h18v16H3zM3 9h18M3 14.5h18M9 4v16M15 4v16",
    "colour-converter": "M12 3.5l6 7a6 6 0 1 1-12 0z",
    "accessible-colour-finder": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 3v18M12 7a5 5 0 0 1 0 10",
    "name-picker": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM10 8.5l5.5 3.5-5.5 3.5z",
    "group-maker": "M3 4h8v7H3zM13 4h8v7h-8zM3 13h8v7H3zM13 13h8v7h-8zM5 7.5h4M15 7.5h4M5 16.5h4M15 16.5h4",
    "snakes-and-ladders": "M4 21V5M10 21V5M4 9h6M4 13h6M4 17h6M20 5.500a2 2 0 1 0-4 0c0 3.500 4.500 3 4.500 6.500S15 15 15 18a3 3 0 0 0 5 2",
    "penalty-shootout": "M2 19V5h20v14M12 10a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 12.500l1.500 1.100-.6 1.800h-1.800l-.6-1.800z",
    "archery-quiz": "M11 5a8 8 0 1 0 8 8M11 9a4 4 0 1 0 4 4M11 13l8-8M19 5V2l-3 3v3h3l3-3z",
    "flash-cards": "M3 8h13v12H3zM7 8V4h14v12h-5M6.5 12h6M6.5 16h4",
    "blast-off-quiz": "M12 2.5c3.5 3 4.500 7 4 11l-1.500 3h-5L8 13.500c-.5-4 .5-8 4-11zM12 7.500a1.500 1.500 0 1 0 .01 0zM8 12l-3.500 4.500 4 0M16 12l3.500 4.500-4 0M10.500 19l1.500 3 1.500-3",
    "past-paper-finder": "M5 3h9l4 4v5M14 3v4h4M5 3v18h7M8 9h6M8 12h4M16 13a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7zM18.5 18.5l2.5 2.5",
    "logic-gate-simulator": "M2 9h5M2 15h5M7 5h5a7 7 0 0 1 0 14H7zM19 12h3",
    "truth-table": "M3 4h18v16H3zM3 9h18M9 4v16M5 6.5h2M11 6.5h2M5 12.5h2M5 16.5h2M14 11v3M14 15.5v3M17 11v3M17 15.5v3",
    "file-size-calculator": "M5 3h10l4 4v14H5zM15 3v4h4M8 17v-3M11.5 17v-6M15 17v-4",
    "image-converter": "M3 4h12v10H3zM3 12l3.5-3.5L10 12l2-2 3 3M10 18h11M18 15l3 3-3 3",
    "video-converter": "M3 5h18v14H3zM7 5v14M17 5v14M3 9h4M3 15h4M17 9h4M17 15h4M10.5 9.5v5l4-2.5z",
    "ebook-converter": "M5 3h11v18H5zM8 7h5M8 10h5M8 13h3M18 8l3 3-3 3M21 11h-7",
    "cv-maker": "M5 3h14v18H5zM8 6.5h4v4H8zM14.5 7H16M14.5 10H16M8 14h8M8 17.5h5",
    "3d-designer": "M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9",
    "image-to-stl": "M3 3h10v8H3zM3 9l3-3 3 3 2-1.500 2 1.500M16 6h3v4M17 8l2 2 2-2M14 13l6 3v4l-6 2-6-2v-4zM8 16l6 2 6-2M14 18v4",
    "qr-code-generator": "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM5.5 5.5h2v2h-2zM16.5 5.5h2v2h-2zM5.5 16.5h2v2h-2zM14 14h3v3h-3zM19 14h2M14 19h2M18 18h3v3h-3z",
}


def tool_icon(tool, extra=""):
    """The tool's icon as inline SVG (the colour follows the text), or an empty string."""
    path = TOOL_ICONS.get(tool["id"])
    if not path:
        return ""
    return (f'<svg class="tool-ico{extra}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<path d="{path}"/></svg>')


def tool_groups():
    """The tools in groups, as [(group name, [tools])]. Groups and tools keep the order they have in tools.json."""
    groups = {}
    for tool in TOOLS:
        groups.setdefault(tool.get("group", "More tools"), []).append(tool)
    return list(groups.items())


def load_tools():
    """Tools listed in content/tools/tools.json, each with its page body from content/tools/<id>.html."""
    listing = TOOLS_DIR / "tools.json"
    if not listing.exists():
        return []
    tools = json.loads(listing.read_text(encoding="utf-8"))
    for tool in tools:
        tool["body"] = (TOOLS_DIR / f"{tool['id']}.html").read_text(encoding="utf-8")
    return tools


# Sub-headings for the rows of the desktop Tools menu (like the PDF groups). Two for each row, so they sit side by side.
TOOL_SUBGROUPS = {
    "Classroom and revision tools": [("In the classroom", ("name-picker", "group-maker", "blast-off-quiz")),
                                     ("Revision", ("flash-cards", "past-paper-finder", "snakes-and-ladders", "penalty-shootout", "archery-quiz"))],
    "Coding and logic tools": [("Code editors", ("clackety", "python-editor", "cpp-editor", "linux-terminal", "html-css-js-editor", "markdown-editor")),
                               ("Logic and flowcharts", ("flowchart-creator", "logic-gate-simulator", "truth-table"))],
    "Number, data and code tools": [("Numbers and data", ("number-base-converter", "twos-complement-converter", "file-size-calculator", "random-data-generator")),
                                    ("Text codes", ("text-to-binary-converter", "morse-code", "caesar-cipher", "base64"))],
    "Design and media tools": [("Design and make", ("colour-converter", "accessible-colour-finder", "3d-designer", "image-to-stl", "cv-maker", "qr-code-generator")),
                               ("Convert media", ("image-converter", "video-converter", "ebook-converter"))],
}


def tool_subgroups(group, tools):
    """[(sub-heading, [tools])] for one menu row. A tool not named in TOOL_SUBGROUPS is shown under "More"."""
    by_id = {tool["id"]: tool for tool in tools}
    subs = [(sub, [by_id.pop(i) for i in ids if i in by_id]) for sub, ids in TOOL_SUBGROUPS.get(group, [])]
    if by_id:
        subs.append(("More" if subs else group, list(by_id.values())))
    return [(sub, items) for sub, items in subs if items]


def tools_nav_group(root, nav_active):
    """The Tools entry in the tablet and larger header: a button that opens a panel. On desktop the panel has a row on the
    left for each part of the menu, and the selected row's tools show on the right. All the PDF tool groups are one row,
    "PDF Tools", with a heading for each PDF group on the right. The other groups each have their own row, with the
    sub-headings from TOOL_SUBGROUPS."""
    current = " is-current" if nav_active == "tools" else ""

    def group_block(group, tools):
        links = "".join(
            f'<a class="nav-chip nav-tool" href="{root}tools/{tool["id"]}.html">{tool_icon(tool)}'
            f'<span class="nav-tool-text"><span class="nav-tool-name">{esc(tool["title"])}</span>'
            f'<span class="nav-tool-blurb">{esc(tool.get("blurb", ""))}</span></span></a>' for tool in tools)
        return f'<div class="nav-tool-group"><p class="nav-tool-heading">{esc(group)}</p>{links}</div>'

    pdf_groups = [(g, t) for g, t in tool_groups() if all(tool.get("pdf", True) for tool in t)]
    other_groups = [(g, t) for g, t in tool_groups() if not all(tool.get("pdf", True) for tool in t)]
    items = []
    if pdf_groups:
        body = "".join(group_block(g, t) for g, t in pdf_groups)
        items.append(("nav-tools-pdf", "PDF tools", True, body))
    for number, (group, tools) in enumerate(other_groups, 1):
        body = "".join(group_block(sub, t) for sub, t in tool_subgroups(group, tools))
        items.append((f"nav-tools-{number}", group, False, body))
    all_tools = nav_chip(f"{root}tools/index.html", "All tools", nav_active == "tools")
    # Each row is also a link to its category on the Tools landing page (the id is set in tools_index_content)
    hrefs = {"nav-tools-pdf": f"{root}tools/index.html#{slug('PDF Tools')}"}
    for number, (group, _) in enumerate(other_groups, 1):
        hrefs[f"nav-tools-{number}"] = f"{root}tools/index.html#{slug(group)}"
    return (f'<div class="nav-group nav-group--wide">'
            f'<button class="nav-chip nav-group-btn{current}" type="button" aria-expanded="false" '
            f'aria-controls="nav-group-tools"><span>Tools</span>{CHEVRON}</button>'
            + split_panel("nav-group-tools", "nav-group-panel--tools nav-group-panel--split", items,
                          list_class="nav-split-list--tools",
                          foot=f'<div class="nav-mega-foot">{all_tools}</div>', hrefs=hrefs,
                          grouped=tuple(item[0] for item in items))
            + '</div>')


def tools_drawer_group(root, nav_active):
    """The Tools entry in the phone menu. The PDF tool groups sit inside one "PDF Tools" section; the other groups
    (tools with "pdf": false in tools.json) sit at the top level. Each group is a collapsible section, with no separate heading line."""
    inner = [drawer_link(f"{root}tools/index.html", "All Tools", False, " drawer-sub")]
    pdf_groups = []
    for group, tools in tool_groups():
        links = "".join(drawer_link(f"{root}tools/{tool['id']}.html", tool["title"], False, " drawer-sub") for tool in tools)
        if all(tool.get("pdf", True) for tool in tools):
            pdf_groups.append(drawer_sublist(group, links))
        else:
            inner.append(drawer_sublist(group, links))
    if pdf_groups:
        inner.insert(1, drawer_sublist("PDF tools", "".join(pdf_groups)))
    return drawer_main("tools", "Tools", "".join(inner))


TOOLS_SIDE_VISIBLE = 6   # a card with more tool links than this shows this many, and a button for the rest (like "In this unit")


def tools_side_card(title, groups, current, card_id, sticky=False, subheadings=False):
    """One right-hand card for the tool pages: a title, then the tools of one or more groups as links (the current tool is
    not linked). A card with more than TOOLS_SIDE_VISIBLE links is collapsible, in the same style as the "In this unit"
    list on lesson pages: the first links show and a button (js/main.js) shows the rest. A card whose current tool is
    in the hidden part starts open. Group sub-headings (PDF Tools only) that have no visible link are hidden with the rest."""
    ids = [tool["id"] for _, tools in groups for tool in tools]
    total = len(ids)
    collapsible = total > TOOLS_SIDE_VISIBLE
    is_open = collapsible and current in ids and ids.index(current) >= TOOLS_SIDE_VISIBLE
    n, body = 0, []
    for group, tools in groups:
        first, rows = n, []
        for tool in tools:
            more = ' class="unit-more"' if collapsible and n >= TOOLS_SIDE_VISIBLE else ""
            if tool["id"] == current:
                rows.append(f'<li{more}><span class="unit-current" aria-current="page">{esc(tool["title"])}</span></li>')
            else:
                rows.append(f'<li{more}><a href="{tool["id"]}.html">{esc(tool["title"])}</a></li>')
            n += 1
        if subheadings:
            hide = " unit-more" if collapsible and first >= TOOLS_SIDE_VISIBLE else ""
            body.append(f'<h3 class="tools-side-heading{hide}">{esc(group)}</h3>')
        body.append(f'<ul class="unit-list">{"".join(rows)}</ul>')
    inner = "".join(body)
    if collapsible:
        more_text = f"Show {total - TOOLS_SIDE_VISIBLE} more tool{'s' if total - TOOLS_SIDE_VISIBLE > 1 else ''}"
        less_text = "Show fewer tools"
        inner = (f'<div class="unit-collapsible{" is-open" if is_open else ""}"><div id="{card_id}-list">{inner}</div>'
                 f'<button type="button" class="unit-more-btn" aria-controls="{card_id}-list" '
                 f'aria-expanded="{"true" if is_open else "false"}" data-more="{more_text}" data-less="{less_text}">'
                 f'{less_text if is_open else more_text}</button></div>')
    return (f'<div class="unit-box news-box{" news-box--sticky" if sticky else ""}">\n'
            f'<h2 class="unit-box-title" id="{card_id}-title">{esc(title)}</h2>\n{inner}\n</div>\n')


def tool_categories():
    """The categories of the Tools menu in order, as [(title, anchor, groups, is_pdf)]. All the PDF groups are one category,
    "PDF Tools"; every other group is a category of its own. The anchor is the id of the category on the Tools landing page."""
    pdf_groups = [(g, t) for g, t in tool_groups() if all(tool.get("pdf", True) for tool in t)]
    other_groups = [(g, t) for g, t in tool_groups() if not all(tool.get("pdf", True) for tool in t)]
    cats = [("PDF tools", slug("PDF Tools"), pdf_groups, True)] if pdf_groups else []
    return cats + [(group, slug(group), [(group, tools)], False) for group, tools in other_groups]


def tools_side(current=None):
    """Right-hand column beside every tool page: three cards.
    1. Tool categories: a link to each category's place on the Tools landing page. It scrolls away with the page.
    2. The category of the tool being viewed, with a link to each tool in it (the current tool is not linked). This is the
    sticky card. A card with more than six links is collapsible.
    3. Explore the Site, on phones only, so it comes after the menus of the tool itself. It is hidden from 768px up
    (css .explore-box), so nothing slides under the sticky card."""
    cats = tool_categories()
    rows = "".join(f'<li><a href="index.html#{anchor}">{esc(title)}</a></li>' for title, anchor, _, _ in cats)
    cards = ('<div class="unit-box news-box">\n<h2 class="unit-box-title" id="tools-cats-title">Tool categories</h2>\n'
             f'<ul class="unit-list">{rows}</ul>\n</div>\n')
    for title, _, groups, is_pdf in cats:
        if any(tool["id"] == current for _, tools in groups for tool in tools):
            cards += tools_side_card(title, groups, current, "tools-current", sticky=True, subheadings=is_pdf)
            break
    cards += explore_card(inside="tools/index.html")
    return f'<aside class="lesson-side page-side tools-side" aria-label="Tools menus">\n{cards}</aside>\n'


def tools_home_side():
    """Right-hand column on the Tools landing page: "Explore the Site" (scrolls away), then "Tool categories", which jumps to a
    section of the page and is the sticky card. The jump list is for desktop only (css .jump-box)."""
    rows = "".join(f'<li><a href="#{anchor}">{esc(title)}</a></li>' for title, anchor, _, _ in tool_categories())
    return ('<aside class="lesson-side page-side tools-home-side" aria-label="Tools menus">\n'
            f'{explore_card("tools/index.html")}'
            '<div class="unit-box news-box news-box--sticky jump-box">\n'
            '<h2 class="unit-box-title" id="tools-cats-title">Tool categories</h2>\n'
            f'<ul class="unit-list">{rows}</ul>\n</div>\n</aside>\n')


def tool_card(tool):
    """One tool card on the Tools landing page: the same card as a unit on the IGCSE course pages (icon, title, then the one-line description).
    The icon is images/pdf-tools/<tool id>.svg (drawn by scripts/make_pdf_tool_icons.py)."""
    icon = tool["id"] if (ROOT / "images" / "pdf-tools" / f'{tool["id"]}.svg').exists() else UNIT_ICON_FALLBACK
    folder = "pdf-tools" if icon == tool["id"] else "units"
    return (f'<a class="card card-link" href="{tool["id"]}.html"><div class="card-head">'
            f'<span class="unit-icon"><img class="unit-icon-svg" src="../images/{folder}/{icon}.svg" alt="" width="40" height="40"></span>'
            f'<div><h3 class="card-title">{esc(tool["title"])}</h3><p class="card-label">{esc(tool["blurb"])}</p></div></div></a>')


def tools_index_content():
    """The Tools landing page, built like the course landing pages (course_content): one white card with the breadcrumb, title
    and introduction, then a section for each category with the tool tiles (home page tile style, .course-card--tiles), and
    the menus on the right (tools_home_side). The PDF groups sit under one "PDF Tools" section with a
    small heading for each group. Each section has an id (#pdf-tools, #coding-and-logic-tools ...) that the header Tools menu and
    the phone menu link to."""
    crumb = '<a href="../index.html">Home</a> / <span aria-current="page">Tools</span>'
    pdf_groups = [(g, t) for g, t in tool_groups() if all(tool.get("pdf", True) for tool in t)]
    other_groups = [(g, t) for g, t in tool_groups() if not all(tool.get("pdf", True) for tool in t)]
    sections = []
    if pdf_groups:
        inner = "".join(
            f'<h3 class="section-subtitle">{esc(group)}</h3><div class="grid">{"".join(tool_card(tool) for tool in tools)}</div>'
            for group, tools in pdf_groups)
        sections.append(f'<section class="course-section tools-cat" id="{slug("PDF Tools")}">'
                        f'<h2 class="section-title">PDF tools</h2>{inner}</section>')
    for group, tools in other_groups:
        sections.append(f'<section class="course-section tools-cat" id="{slug(group)}"><h2 class="section-title">{esc(group)}</h2>'
                        f'<div class="grid">{"".join(tool_card(tool) for tool in tools)}</div></section>')
    return (
        '<div class="lesson-layout course-layout">\n<article class="lesson">\n'
        '<div class="course-card course-card--tiles">'
        f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
        f'<section class="intro"><h1>Tools</h1><p class="lead">{esc(TOOLS_INTRO)}</p></section>'
        f'{"".join(sections)}'
        f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>'
        '</div>\n</article>\n'
        f'{tools_home_side()}</div>\n'
    )


SHARE_ICON = ('<svg class="tool-share-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
              '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/>'
              '<path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>')


# Course questions that only make sense beside their lesson. Live Quiz Maker leaves them out.
QUIZ_SET_SKIP = re.compile(r"\b(this (course|site|case)|than by 100 here|(the|this) shop|shop database|yellow Fix this box|Where does the language name go|"
                           r"Why is total = 0 inside|The question and the buttons are empty|"
                           r"(games|customers|orders|order_items|flat_orders|staff|visits) table|(FROM|points at the) games)\b", re.I)


QUIZ_ALL_OF = re.compile(r"^(all|none|both|neither|either|any) of (the above|these|them)\b", re.I)   # the same words as ALL_OF in js/quiz-builder.js


def quiz_set_row(ask, right, wrong, explain, secs=0):
    """One ready-made question for Live Quiz Maker, or None if it does not fit on the game screen.
    q = question, c = right answer, w = wrong answers (none for True or False), e = why, s = seconds, for questions that need working out,
    z = has an answer such as "All of these", so Snakes and Ladders leaves it out."""
    row = {"q": ask, "c": right, "e": explain or ""}
    if {right, *wrong} != {"True", "False"}:
        row["w"] = wrong
    if secs:
        row["s"] = secs
    if len(wrong) == 3 and any(QUIZ_ALL_OF.search(a) for a in [right, *wrong]):
        row["z"] = 1
    fits = len(ask) <= 240 and all(len(a) <= 120 for a in [right, *wrong])
    same = {a.strip() if len(a.strip()) <= 3 else a.strip().lower() for a in [right, *wrong]}   # short ones keep capitals: BB, Bb and bb are different genotypes
    return row if fits and len(same) == len(wrong) + 1 else None   # js/quiz-builder.js problem() uses the same rule


def quiz_set_tests(course_key):
    """The unit tests of one school course, in menu order: [(unit, rows)]. A new file in content/tests joins by itself."""
    out = []
    for _, topics in MENU[course_key]:
        for topic in topics:
            path = ROOT / "content" / "tests" / (topic.lower().replace(" ", "-") + ".json")
            if path.exists():
                test = json.loads(path.read_text(encoding="utf-8"))
                out.append((topic, [quiz_set_row(q["q"], *((str(q["tf"]), [str(not q["tf"])]) if "tf" in q else (q["correct"], q["wrong"])), q.get("explain"))
                                    for q in test["questions"] + test.get("questions_b", [])]))
    return out


def quiz_set_cs_lessons():
    """The IGCSE Computer Science lesson activities (scripts/cs_lessons/<lesson>_data.py): [(lesson, rows)]."""
    folder, out = ROOT / "scripts" / "cs_lessons", []
    sys.path.insert(0, str(folder))
    for lesson in json.loads(LESSONS_FILE.read_text(encoding="utf-8")):
        name = lesson["id"].replace("-", "_") + "_data"
        if lesson.get("course_key") == "igcse-cs" and lesson.get("status") == "published" and (folder / f"{name}.py").exists():
            rows = []
            for q in (q for activity in importlib.import_module(name).ACTIVITIES for q in activity["items"]):
                right, wrong = (str(q["tf"]), [str(not q["tf"])]) if "tf" in q else (q["correct"], q["wrong"])
                rows.append(quiz_set_row(q["ask"] + (" " + q["code"] if q.get("code") else ""), right, wrong, q["explain"], 60 if q.get("code") else 0))
            out.append((lesson["title"], rows))
    sys.path.remove(str(folder))
    return out


def quiz_set_extra(slug):
    """Extra questions for a course with few of its own, used only in the quizzes and Flash Card Builder: {section number: rows},
    from content/quiz-banks/courses/<course>.txt ("# 2" starts the questions for section 2). The lessons do not change."""
    path, out = ROOT / "content" / "quiz-banks" / "courses" / f"{slug}.txt", {}
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        if line.startswith("# "):
            rows = out.setdefault(int(line[2:]), [])
        elif line and not line.startswith(";"):
            fields = line.split("|")
            if len(fields) != 7 or fields[5] not in tuple("ABCD"):
                sys.exit(f"Extra quiz questions, {slug}: check the line: {line}")
            ask, *options, letter, explain = fields
            right = "ABCD".index(letter)
            row = quiz_set_row(ask, options[right], options[:right] + options[right + 1:], explain)
            if not row:
                sys.exit(f"Extra quiz questions, {slug}: too long or two answers the same: {ask}")
            rows.append(row)
    return out


def quiz_set_course(slug):
    """The quick questions of one online course, section by section: [(section, rows)]. Questions about a program, sheet, page
    or circuit shown beside them are left out, because the game shows only words.
    The course's extra questions (quiz_set_extra) are added at the end of their section."""
    folder, out, extra = ROOT / "content" / slug, [], quiz_set_extra(slug)
    for number, section in enumerate(json.loads((folder / "course.json").read_text(encoding="utf-8"))["sections"], 1):
        rows = []
        for lesson in json.loads((folder / section["file"]).read_text(encoding="utf-8"))["lessons"] if section.get("file") else []:
            for step in lesson["steps"]:
                if step["type"] != "quiz" or set(step) - {"type", "ask", "options", "answer", "explain", "pos", "title", "remember", "project"} or QUIZ_SET_SKIP.search(step["ask"]):
                    continue
                words = [step["ask"], *step["options"], step["explain"]]
                if slug in ("css-course", "html-course-2"):   # these two mark code words with tags, which the game would show as text
                    words = [html.unescape(re.sub(r"<code>(.*?)</code>", r"\1", w)) if "</code>" in w else w for w in words]
                    words[0] = re.sub(r"<strong>(\w.*?)</strong>", r"\1", words[0])
                if slug.startswith("sql-"):   # an ER line typed as &lt;
                    words = [html.unescape(w) for w in words]
                ask, *options, explain = words
                rows.append(quiz_set_row(ask, options[step["answer"]], [o for k, o in enumerate(options) if k != step["answer"]], explain))
        out.append((f"{number}. {section['title']}", rows + extra.pop(number, [])))
    if extra:
        sys.exit(f"Extra quiz questions, {slug}: no section {list(extra)[0]}")
    return out


# Subjects with their own question bank (content/quiz-banks/<key>.txt): (key, name, level, subject, syllabus and exam years).
# General knowledge has no level or syllabus, so those two are empty.
QUIZ_BANKS = [("igcse-biology", "IGCSE Biology", "gcse", "biology", "Cambridge 0610, exams 2026 to 2028"),
              ("ks3-science", "KS3 Science", "ks3", "science", ""),
              ("igcse-geography", "IGCSE Geography", "gcse", "geography", "Cambridge 0460, exams 2027 to 2029"),
              ("ks3-geography", "KS3 Geography", "ks3", "geography", ""),
              ("ks3-history", "KS3 History", "ks3", "history", ""),
              ("general-knowledge", "General knowledge", "", "general", "")]


def quiz_set_bank(key):
    """One question bank, topic by topic: [(topic, rows)]. A Supplement (Extended only) question is marked "x", for "Core only"."""
    out, category = [], ""
    for line in (ROOT / "content" / "quiz-banks" / f"{key}.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            out.append((line[2:].replace(" ", ". ", 1), []))
            category = ""
        elif line.startswith("~ "):   # the category shown with the questions that follow, when the topic's own name is too wide
            category = line[2:]
        elif line and not line.startswith((";", "= ")):   # "= group" lines are read by quiz_bank_headings()
            fields = line.split("|")
            level = fields.pop() if len(fields) == 8 and fields[-1] in ("E", "M", "H") else ""   # difficulty, if the bank has it
            if len(fields) == 7:   # no syllabus: the line has no Core or Supplement letter and no syllabus point
                fields = ["C", fields[0][:50], *fields]
            tier, point, ask, *options, letter, explain = fields
            if tier not in ("C", "S") or len(options) != 4 or letter not in tuple("ABCD"):
                sys.exit(f"Quiz bank {key}: check the line for syllabus point {point}: {ask}")
            right = "ABCD".index(letter)
            row = quiz_set_row(ask, options[right], options[:right] + options[right + 1:], explain)
            if not row:
                sys.exit(f"Quiz bank {key}: too long or two answers the same: {ask}")
            if tier == "S":
                row["x"] = 1
            if level:
                row["l"] = level
            if category:
                row["k"] = category
            out[-1][1].append(row)
    return out


def quiz_bank_headings(key, names):
    """The heading over each topic of a question bank in the tick list, from its "= group" lines: one for each unit name, or [] if the bank has none."""
    path, group, found = ROOT / "content" / "quiz-banks" / f"{key}.txt", "", {}
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        if line.startswith("= "):
            group = line[2:]
        elif line.startswith("# "):
            found[line[2:].replace(" ", ". ", 1)] = group
    return [found.get(name, "") for name in names] if group else []


def quiz_set_groups():
    """The parts of the site with ready-made questions, for Live Quiz Maker and Flash Card Builder: [(heading, [(key, name, read)])],
    where read() gives [(unit, rows)], the level and subject of each part, and the syllabus notes. Hidden courses are left out."""
    groups = [("School courses", [(key, label, lambda key=key: quiz_set_tests(key) + (quiz_set_cs_lessons() if key == "igcse-cs" else []))
                                  for key, label in (("igcse-ict", "IGCSE ICT"), ("igcse-cs", "IGCSE Computer Science"), ("ks3-ict", "KS3 ICT")) if key not in HIDDEN_COURSES])]
    groups += [(heading, [(key, label, lambda key=key: quiz_set_course(key)) for key, label, *_ in cards if not key.startswith("blocks-")]) for heading, cards in course_groups()]
    groups.append(("Computer Skills", [(key, SKILLS_CARDS[key][0], lambda key=key: quiz_set_course(key)) for _, keys, _ in SKILLS_GROUPS for key in keys if key not in HIDDEN_COURSES]))
    for at, heading, general in ((1, "Science, Geography and History", False), (len(groups) + 1, "General knowledge", True)):
        groups.insert(at, (heading, [(key, label, lambda key=key: quiz_set_bank(key)) for key, label, _, subject, _ in QUIZ_BANKS if (subject == "general") == general]))
    # Level and subject of each part, for the two boxes on the page. The online courses have no school level.
    tags = {"igcse-ict": ("gcse", "computing"), "igcse-cs": ("gcse", "computing"), "ks3-ict": ("ks3", "computing")}
    tags.update({key: (level, subject) for key, _, level, subject, _ in QUIZ_BANKS})
    notes = {key: note for key, *_, note in QUIZ_BANKS if note}
    return groups, tags, notes


def write_blast_off(template_dir):
    """Live Quiz Maker: the players' page (/play/, from content/play/index.html) and the ready-made questions, one JSON file for
    each part of the site (tools/quiz-sets/<part>.json): [{"n": unit, lesson or section, "qs": [quiz_set_row, ...]}, ...].
    A part is listed on the page as soon as it has questions, so KS3 ICT appears with its first unit test."""
    write(OUT_DIR / "play" / "index.html", (template_dir / "index.html").read_text(encoding="utf-8").replace("{{version}}", asset_version()))
    groups, tags, notes = quiz_set_groups()
    index = []
    for heading, parts in groups:
        for key, label, read in parts:
            units, seen = [], set()
            for name, rows in read():
                rows = [r for r in rows if r and not ((r["q"], r["c"]) in seen or seen.add((r["q"], r["c"])))]   # the same question is used once
                if rows:
                    units.append({"n": name, "qs": rows})
            if units:
                write(OUT_DIR / "tools" / "quiz-sets" / f"{key}.json", json.dumps(units, ensure_ascii=False, separators=(",", ":")))
                level, subject = tags.get(key, ("", "computing"))
                part = {"k": key, "p": label, "l": level, "s": subject, "u": [[u["n"], len(u["qs"])] for u in units]}
                four = [[q for q in u["qs"] if len(q.get("w", [])) == 3 and "z" not in q] for u in units]
                part["f"] = [[len(qs), sum("x" not in q for q in qs)] for qs in four]   # with four answers (all, Core only), for Snakes and Ladders
                if key not in tags:   # an online or computer skills course is ticked whole, under this heading
                    part["h"] = heading
                if key in notes:   # the syllabus is shown, and each unit also says how many of its questions are Core
                    part["note"] = notes[key]
                    part["u"] = [[u["n"], len(u["qs"]), sum("x" not in q for q in u["qs"])] for u in units]
                if headings := quiz_bank_headings(key, [u["n"] for u in units]):
                    part["g"] = headings
                index.append(part)
    write(OUT_DIR / "tools" / "quiz-sets" / "units.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")))   # every unit's name and number of questions, for the filter on the page
    bodies = {tool["id"]: tool for tool in TOOLS}
    for key in {"snakes-and-ladders", "penalty-shootout", "archery-quiz"} & set(bodies):   # the board game, the penalty game and the archery game share the builder
        bodies[key]["body"] = bodies[key]["body"].replace("{{quiz_builder}}", board_game_builder(bodies["blast-off-quiz"]["body"]))
    for key in {"blast-off-quiz", "snakes-and-ladders", "penalty-shootout", "archery-quiz"} & set(bodies):   # the stylesheet's version, on the tool page
        bodies[key]["body"] = bodies[key]["body"].replace("{{version}}", asset_version())


def board_game_builder(body):
    """Steps 1 and 2 of Live Quiz Maker (content/tools/blast-off-quiz.html) for the Snakes and Ladders page, so both pages share one
    question builder. Only the parts named here differ. The build stops if one of them has changed on the quiz page."""
    start, end = body.find('<section class="bb-panel" aria-labelledby="bb-step1">'), body.find('<section class="bb-panel bb-play"')
    part = body[start:end]
    swaps = [
        (r'<div class="bb-panel" data-mine-save hidden>.*?</div>\n<p class="bb-saved".*?</div>\n', ""),   # teacher sign in only
        (r'<button type="button" role="tab" id="bb-tab-notes".*?</button>\n', ""),
        (r'<div id="bb-pane-notes".*?(?=<input type="file" data-csv-file)', ""),
        (r"Quiz name", "Name of your question set"),
        (r">Name, save or open this quiz<", ">Name, save or open these questions<"),
        (r">General knowledge quiz</button>", ">Add general knowledge</button>"),
        (r"up to 30\. The", "up to 100. The"),
        (r"<option>30</option></select>", "<option>30</option><option>50</option><option>100</option></select>"),
        (r"<p>Add your own questions from a spreadsheet saved as CSV\.</p>",
         "<p>Add questions from a CSV, TXT, Word, PDF, Excel, PowerPoint or Markdown file. The file is read in your browser and is not uploaded. "
         "Wrong answers can be missing: the game suggests them for you to check.</p>"),
        (r"Import a CSV file", "Choose a file"),
        (r"Download the CSV template</button>", 'Download the CSV template</button>\n<button type="button" class="quiz-button pdf-secondary" data-open-saved>Open saved questions</button>'),
        (r'accept="\.csv,\.tsv,[^"]*" hidden aria-label="Import questions from a CSV file"',
         'accept=".csv,.txt,.docx,.pdf,.xlsx,.pptx,.md" hidden aria-label="Import questions from a file"'),
        (r">Save the quiz<", ">Save the questions<"), (r">Clear the quiz<", ">Clear the questions<"), (r">Bring back my last quiz<", ">Bring back my last questions<"),
        (r'aria-label="Quiz file"', 'aria-label="Question file"'),
        (r"before you play, and edit any that need it\.</p>\n", 'before you play, and edit any that need it.</p>\n<div class="sl-fill" data-fill hidden></div>\n'),
        (r'Press a question to change it, or write your own\.', "Press a question to change it, or write your own. Every question needs four answers. Type at least the right one, and the game can suggest the rest."),
    ]
    for find, put in swaps:
        part, n = re.subn(find, lambda m: put, part, flags=re.S)
        if start < 0 or end < 0 or n != 1:
            sys.exit(f"Snakes and Ladders: board_game_builder() cannot find {find!r} in blast-off-quiz.html")
    return part


# Questions that only make sense beside their answers ("Which of these is an input device?") are no use on a flash card.
CARD_SKIP = re.compile(r"\b(which|what|who|where) (one )?of (these|the)\b|\b(these|following|above|below|statement|sentence)\b|^(which|what) (is|are) (true|false|right|correct|wrong|best)\b|"
                       r"^which (is|are|one|two|three|pair|list|option|answer|line|example|set|group|order|formula|code)\b|\bnot\b", re.I)
CARD_SKIP_BACK = re.compile(r"\b(all|none|both|neither|either) (of|the)\b|\bboth\b.*\band\b", re.I)
CARD_FRONT, CARD_BACK = 15, 40   # the most words on each side of a ready-made flash card


def card_text(s):
    """Words for a flash card: course terms can hold tags and entities."""
    return " ".join(html.unescape(re.sub(r"</?(strong|em|code|b|i|span|kbd|sub|sup|br)\b[^>]*>", "", s or "")).split())


def card_terms(key):
    """The key terms of one part of the site: {unit or section: [[term, meaning], ...]}. IGCSE ICT uses the key words of its unit
    summaries (content/summaries), and a course uses the word cards in its lessons."""
    out = {}
    if key in MENU:
        for _, topics in MENU[key]:
            for topic in topics:
                path = ROOT / "content" / "summaries" / (topic.lower().replace(" ", "-") + ".json")
                if path.exists() and key == "igcse-ict":
                    out[topic] = json.loads(path.read_text(encoding="utf-8")).get("keywords", [])
    elif (ROOT / "content" / key / "course.json").exists():
        folder = ROOT / "content" / key
        for number, section in enumerate(json.loads((folder / "course.json").read_text(encoding="utf-8"))["sections"], 1):
            if section.get("file"):
                lessons = json.loads((folder / section["file"]).read_text(encoding="utf-8")).get("lessons", [])
                out[f"{number}. {section['title']}"] = [[t["word"], t["say"]] for lesson in lessons for step in lesson.get("steps", []) for t in step.get("terms", [])]
    return {unit: [[card_text(a), card_text(b)] for a, b in rows] for unit, rows in out.items()}


def write_card_sets():
    """Flash Card Builder: ready-made cards, one JSON file for each part of the site (tools/card-sets/<part>.json):
    [{"n": unit, "t": [[term, meaning], ...], "q": [[question, answer, 1 for Supplement], ...]}, ...], and units.json with each
    unit's [name, questions, Core questions, terms]. They come from the same files as the quiz questions and the lessons, so new
    questions and key words join by themselves."""
    groups, tags, notes = quiz_set_groups()
    index = []
    short = lambda front, back: front and back and len(front.split()) <= CARD_FRONT and len(back.split()) <= CARD_BACK
    for heading, parts in groups:
        for key, label, read in parts:
            terms, questions, seen, units = card_terms(key), dict(read()), set(), []
            for name in [*terms, *(n for n in questions if n not in terms)] if key not in MENU else [t for _, topics in MENU[key] for t in topics if t in terms or t in questions] + [n for n in questions if n not in terms]:
                if any(u["n"] == name for u in units):
                    continue
                unit = {"n": name, "t": [], "q": []}
                for front, back in terms.get(name, []):
                    if short(front, back) and front.lower() not in seen:
                        seen.add(front.lower())
                        unit["t"].append([front, back])
                for r in questions.get(name, []):
                    if r and "w" in r and short(r["q"], r["c"]) and not CARD_SKIP.search(r["q"]) and not CARD_SKIP_BACK.search(r["c"]) and r["q"].lower() not in seen:
                        seen.add(r["q"].lower())
                        unit["q"].append([r["q"], r["c"]] + ([1] if r.get("x") else []))
                if unit["t"] or unit["q"]:
                    units.append(unit)
            if units:
                write(OUT_DIR / "tools" / "card-sets" / f"{key}.json", json.dumps(units, ensure_ascii=False, separators=(",", ":")))
                level, subject = tags.get(key, ("", "computing"))
                part = {"k": key, "p": label, "l": level, "s": subject,
                        "u": [[u["n"], len(u["q"]), sum(len(q) < 3 for q in u["q"]), len(u["t"])] for u in units]}
                if key not in tags:
                    part["h"] = heading
                if key in notes:
                    part["note"] = notes[key]
                if headings := quiz_bank_headings(key, [u["n"] for u in units]):
                    part["g"] = headings
                index.append(part)
    write(OUT_DIR / "tools" / "card-sets" / "units.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")))
    for tool in TOOLS:
        if tool["id"] == "flash-cards":
            tool["body"] = tool["body"].replace("{{version}}", asset_version())


# Clackety Block Coding: a finished app of plain files in clackety/ (refreshed by scripts/sync_clackety.sh), served at
# /clackety/. Its tool page is content/tools/clackety.html. The files are copied as they are, except two changes to its
# index.html: a canonical link to the tool page, and "?v=<fingerprint>" on its scripts and stylesheets.
CLACKETY_DIR = ROOT / "clackety"
CLACKETY_ASSET = re.compile(r'((?:src|href)="(?:css|js|vendor|assets|content)/[^"?#]+\.(?:js|css))"')


def write_clackety():
    """Copy the app to build/clackety/. The fingerprint changes when any of its files changes, so a browser never runs
    old scripts with a new page. Called last in main(), so no page rewriting or site counting touches the app."""
    out = OUT_DIR / "clackety"
    shutil.copytree(CLACKETY_DIR, out)
    digest = hashlib.md5()
    for file in sorted(CLACKETY_DIR.rglob("*"), key=lambda f: f.relative_to(CLACKETY_DIR).as_posix()):
        if file.is_file():
            digest.update(file.relative_to(CLACKETY_DIR).as_posix().encode("utf-8"))
            digest.update(file.read_bytes())
    version = digest.hexdigest()[:8]
    page = (out / "index.html").read_bytes().decode("utf-8")
    if "</title>" not in page:
        sys.exit("clackety/index.html: no </title> to put the canonical link after")
    page = page.replace("</title>", f'</title>\n  <link rel="canonical" href="{SITE_URL}/tools/clackety.html">', 1)
    page = CLACKETY_ASSET.sub(lambda m: f'{m.group(1)}?v={version}"', page)
    (out / "index.html").write_bytes(page.encode("utf-8"))


# File to PDF Converter: its code, libraries and fonts are in file-to-pdf/, used by the tool page tools/file-to-pdf.html.
def write_file_to_pdf():
    shutil.copytree(ROOT / "file-to-pdf", OUT_DIR / "file-to-pdf")


def tool_heading(tool):
    """The tool's title. A tool with "share": true in tools.json gets a Share button at its right, and the
    share messages and link box (filled in by the tool's script) sit under the title row."""
    h1 = f'<h1>{esc(tool["title"])}</h1>'
    if not tool.get("share"):
        return h1 + "\n"
    return ('<div class="tool-head">\n<div class="tool-head-row">' + h1 +
            '<div class="tool-share" data-share-row hidden>'
            '<button type="button" class="cc-share-btn" data-share aria-label="Share this tool">' + SHARE_ICON +
            '<span>Share</span></button></div></div>\n'
            '<p class="cc-share-msg" data-share-msg role="status" aria-live="polite"></p>\n'
            '<div class="cc-share-box" data-share-box hidden>'
            '<label class="cc-label" for="cc-share-url">Page link (press Ctrl+C to copy it)</label>'
            '<input type="text" id="cc-share-url" class="cc-input" data-share-url value="" readonly>'
            '</div>\n</div>\n')


def tool_page_content(tool):
    """One tool page: one card with the breadcrumb, title and summary, a dividing line, then the tool and its notes."""
    crumb = f'<a href="../index.html">Home</a> / <a href="index.html">Tools</a> / <span aria-current="page">{esc(tool["title"])}</span>'
    return (
        '<div class="lesson-layout">\n<article class="lesson">\n'
        '<section class="lesson-card lesson-head tool-card">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n'
        f'{tool_heading(tool)}'
        f'<p class="lead no-clamp">{esc(tool["summary"])}</p>\n'
        f'<hr class="tool-divider">\n{tool["body"]}\n<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n</section>\n'
        '</article>\n'
        f'{tools_side(tool["id"])}'
        '</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>'
    )


def tool_json_ld(tool):
    """schema.org WebApplication markup for a tool page."""
    data = {"@context": "https://schema.org", "@type": "WebApplication", "name": tool["title"],
            "url": f"{SITE_URL}/tools/{tool['id']}.html", "description": tool["description"],
            "applicationCategory": tool.get("app_category", "UtilitiesApplication"), "operatingSystem": "Any (runs in a web browser)",
            "browserRequirements": "Requires JavaScript",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": "Compute Lounge"}}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n  '


TOOL_SCRIPTS = ('<script src="../js/vendor/pdf-lib.min.js" defer></script>\n  '
                '<script src="../js/pdf-tools.js" defer></script>\n  ')


def tool_scripts(tool):
    """Scripts for one tool page: pdf-lib, then the tool's own scripts from tools.json ("scripts", e.g. pdf-edit.js),
    then pdf-tools.js. The tool's scripts come first so they can register their starter before pdf-tools.js starts the boxes.
    A tool with "pdf": false (the number tools) loads only its own scripts."""
    if tool.get("app"):   # the converter's code and libraries are in file-to-pdf/, loaded as a module
        digest = hashlib.md5(b"".join(f.read_bytes() for f in sorted((ROOT / tool["id"] / "js").rglob("*.js")))).hexdigest()[:8]
        return f'<script type="module" src="../{tool["id"]}/js/app.js?v={digest}"></script>\n  '
    own = ("".join(f'<link rel="stylesheet" href="../css/{name}">\n  ' for name in tool.get("styles", []))   # "styles": the Linux Terminal
           + "".join(f'<script src="../js/{name}" defer></script>\n  ' for name in tool.get("scripts", [])))
    if tool.get("pdf", True) is False or tool.get("own"):   # "own": a PDF Tools page that needs only its own script
        return own
    return TOOL_SCRIPTS.replace('<script src="../js/pdf-tools.js"', own + '<script src="../js/pdf-tools.js"', 1)


# ---------- Python Course (content/python-course) ----------
# A standalone course section at /python-course/. course.json lists every section (title and summary); a section with a
# "file" has been written, and its lessons come from that JSON file. Each lesson is a list of steps that js/py-course.js
# shows one at a time, like a phone app course: "learn" (text, an optional picture and example code with Try it),
# "quiz" (multiple choice, four options or True/False), "fill" (code with gaps filled by tapping word tiles) and
# "code" (a task in the editor: Run, Submit, Save, Upload; Submit runs the program and checks it, see js/py-course.js).
# Without JavaScript every step is shown in order, with the quiz answers hidden.
# Two courses share this code. Course 1 (turtle graphics) is at /python-course/ and Course 2 ("Python for Real Projects", text
# output, Cambridge pseudocode beside the Python) is at /python-course-2/. Each course dict gets "slug" (its folder and URL),
# "nav" (the nav_active value), "crumb" (its short name in breadcrumbs), "store" and "app" (the browser storage key and the
# Save progress file id, read by js/py-course.js from the script tag's data-course), and every section gets "course".
PYCOURSE = {}    # Course 1, filled by main() from load_pycourse()
PYCOURSE2 = {}   # Course 2
# Chatbots Basic "Build a Bot That Talks Back" (/chatbot-course/, 31 Dec 2026): the Python player with text output. Its "vfiles" can hold a second program,
# such as starter_rules.py, which the learner's program imports. scripts/make_chatbot_course.py writes the lessons.
CHATCOURSE = {}
# Chatbots Intermediate (/chatbot-course-2/, 31 Dec 2026): the same player; scripts/make_chatbot2_course.py writes the lessons.
CHATCOURSE2 = {}
# Chatbots Advanced (/chatbot-course-3/, 31 Dec 2026): the same player; scripts/make_chatbot3_course.py writes the lessons.
CHATCOURSE3 = {}
# HTML Course 1 (/html-course/) uses the same lesson player. Its "lang" is "html": example code and task editors show a live
# preview of the web page instead of running Python (js/html-course.js), and its code tasks use the HTML_CHECK_TYPES below.
HTMLCOURSE = {}
# HTML Course 2 "Advanced HTML and CSS" (/html-course-2/): the same editor, plus file tabs (a website of several files), preview
# width buttons, a form catcher, CSS help and Download ZIP (js/html-course.js turns these on for data-course="html-course-2").
HTMLCOURSE2 = {}
# CSS Basic "Style Your Web Pages" (/css-course/): the HTML Course 2 editor with "css_first" (course.json): styles.css opens first
# and index.html is locked, a Goal preview shows the finished page, colour values show a swatch, and hover_rule checks :hover rules.
CSSCOURSE = {}
# Markdown Basic "Format Text the Easy Way" (/markdown-course/, 22 Dec 2026): the HTML course editor (js/html-course.js) in Markdown mode, with "lang"
# "md". The learner types page.md; js/md-run.js turns it into the page in the preview (markdown-it, js/vendor/markdown-it), finds marks that did not
# work, and marks tasks with the MD_CHECK_TYPES below. Example code boxes wrap (PC_WRAP), as Markdown is normal writing.
MDCOURSE = {}
# JavaScript Basic "Make Web Pages Do Things" (/js-course/): the same editor (js/html-course.js) running JavaScript with js/js-run.js.
# Its "lang" is "js". A code step with no "files" is console mode: the code is script.js, run in a Web Worker, its console.log
# lines shown in a Console panel. A step with "files" (styles.css and script.js) is page mode: the code is index.html (given and
# locked, like styles.css), script.js opens first, and the page runs in a preview that allows scripts but is not the site's origin.
JSCOURSE = {}
# The Logo Course "Draw with Logo" (/logo-course/) also uses the same lesson player. Its "lang" is "logo": example code and task
# editors draw with a turtle on a canvas (js/logo-course.js), and its code tasks use the LOGO_CHECK_TYPES below.
LOGOCOURSE = {}
# Logo Course 2 "Think Like a Programmer with Logo" (/logo-course-2/): the same editor and checks, plus text output, typed answers,
# key presses and the Logo Course 2 check types below. Cambridge pseudocode can sit beside the Logo ("pseudo"), as in Python Course 2.
LOGOCOURSE2 = {}
# Excel Basic "Spreadsheets for Beginners" (/excel-course/): the same lesson player with "lang" "sheet". Code steps are spreadsheet
# tasks (js/excel-course.js): "sheet" gives the starting cells, "solution" lines like "B6: =SUM(B2:B5)", and checks are the
# SHEET_CHECK_TYPES below. Learn steps can show a "sheet" to try, and any step can have an "excel" box (ribbon path and shortcuts).
EXCELCOURSE = {}
# Excel for IGCSE ICT "Exam-style spreadsheets" (/excel-igcse/, 22 Dec 2026): the same lesson player and spreadsheet engine as Excel Basic
# ("lang" "sheet"), with original data and tasks in the style of the IGCSE ICT (0417) spreadsheet exam. A sheet can also have "insdel": true
# (Insert and Delete Row and Column buttons), "csv": "NAME.CSV" (a CSV file just opened, with Save As .xlsx; check file_type) or
# "names": true (named cells and ranges, see SHEET_CHECK_TYPES). "other": {"name": "Prices", "tab": "Orders", "cells": ...} adds a second
# sheet (or, with a name that ends in .csv, another file) to look things up in, as Prices!$A$2:$C$5.
EXCELCOURSE2 = {}
# Excel Advanced "for A-Level IT" (/excel-advanced/, 22 Dec 2026): the same player and engine, for Cambridge 9626 and adults. Its pages also load
# js/excel-advanced.js, which adds the sheet options "adv" (f4, freeze, notes, protect, book, input, dates), "state" and a second sheet that can be
# changed ("other" with "edit": true). The options, solution lines and checks are listed at the top of that file.
EXCELCOURSE3 = {}
# Excel Expert "for Professionals" (/excel-expert/, 23 Dec 2026): the same player and engine, for the topics of the Excel Expert exam (MO-211) and tools for
# work. Its pages also load js/excel-tables.js (Excel Tables and structured references: "adv": ["tables"], "tables": {...}; see the top of that file)
# js/excel-entry.js (Fill Series, Flash Fill, number format codes and the Rules Manager) js/excel-team.js (links, calculation, edit ranges, Consolidate) and js/excel-arrays.js
# (formulas that work on whole ranges and spill, D2#, FILTER, SORT, SORTBY, UNIQUE, SEQUENCE and RANDARRAY) and js/excel-functions.js (SWITCH, LET, LAMBDA,
# named functions, TODAY, NOW, WORKDAY and NETWORKDAYS) and js/excel-audit.js (tracer arrows, Evaluate Formula, green triangles, Watch Window and circular references) and js/excel-whatif.js (Scenario Manager and Data Tables).
EXCELCOURSE4 = {}
# Word Basic "Word Processing for Beginners" (/word-course/, 22 Dec 2026): the same lesson player with "lang" "word". Code steps are pages to
# type on (js/word-course.js): "doc" gives the starting paragraphs, "solution" is the finished page (one line for each paragraph), and checks
# are the WORD_CHECK_TYPES below. Learn steps can show a "doc" to try, and any step can have a "word" box (ribbon path and shortcuts).
WORDCOURSE = {}
# PowerPoint Basic "Presentations for Beginners" (/powerpoint-course/, 22 Dec 2026): the same lesson player with "lang" "slides". Code steps are slides
# to work on (js/powerpoint-course.js, which also needs js/word-course.js): "deck" gives the starting slides, "solution" is the finished presentation as
# lines, and checks are the SLIDE_CHECK_TYPES below. Learn steps can show a "deck" to try, and any step can have a "powerpoint" box.
PPTCOURSE = {}
# PowerPoint for IGCSE ICT "Presentations the Exam Way" (/powerpoint-igcse/, 25 Dec 2026): the same player and slide editor, with original data and tasks in the style of the
# presentation task of IGCSE ICT (0417) Paper 2. Its pages also load js/powerpoint-igcse.js: a deck can have "files" to import with Slides from Outline (see ppt_file_problem()), a
# step or a notes topic can show a "file", and the check "source" compares the slides with the file.
PPTCOURSE2 = {}
# PowerPoint Advanced "Design, Data and Interactive Shows" (/powerpoint-advanced/, 26 Dec 2026): the same player and slide editor, plus js/powerpoint-advanced.js and css/powerpoint-advanced.css.
# A deck can have "adv" (the boxes with more settings) and "ad" (settings that are already made); a slide and an object can have "ad" too. The checks: PPT_ADV_CHECKS. scripts/powerpoint_advanced_lib.py writes the lessons.
PPTCOURSE3 = {}
# PowerPoint Expert "Presentations for Professionals" (/powerpoint-expert/, 26 Dec 2026): PowerPoint Advanced plus js/powerpoint-expert.js and css/powerpoint-expert.css, which add more boxes, objects and
# the checks PPT_EXP_CHECKS. js/powerpoint-vba.js runs a small part of VBA. scripts/powerpoint_expert_lib.py writes the lessons.
PPTCOURSE4 = {}
# Word for IGCSE ICT "Documents the Exam Way" (/word-igcse/, 26 Dec 2026): the same player and page as Word Basic, with original data and tasks in the style of the document task of
# IGCSE ICT (0417) Paper 2. Its pages also load js/word-igcse.js (see the content format at its top). A task has "finish" (the finished page) and "solution" (the steps in words);
# a quiz can show a page with "view". scripts/word_igcse_lib.py writes them, and scripts/test_word_igcse_tasks.js tests every task.
WORDCOURSE2 = {}
# Word for A-Level IT "Mail Merge and Long Documents" (/word-advanced/, 26 Dec 2026): the same player and page, for Cambridge 9626 (mail merge) and work. Its pages load js/word-igcse.js
# and then js/word-advanced.js (fields, lists of data, the merge: see the content format at its top). scripts/word_advanced_lib.py writes its sections.
WORDCOURSE3 = {}
# Word Expert "Documents for Professionals" (/word-expert/, 26 Dec 2026): Word Advanced plus js/word-expert.js (Microsoft's MO-111 skills) and js/word-vba.js (macros). scripts/word_expert_lib.py writes its sections.
WORDCOURSE4 = {}
WORD_FLOW_COURSES = ("word-igcse", "word-advanced", "word-expert")   # their tasks have "finish", and js/word-igcse.js draws their pages
# Access Basic "Databases for Beginners" (/access-course/, 24 Dec 2026): the same lesson player with "lang" "database". Code steps are databases to work in
# (js/access-course.js): "base" gives the starting tables, "solution" is a list of steps, and checks are the BASE_CHECK_TYPES below. Learn steps can show a
# "base" to try, questions show its tables, and any step can have an "access" box.
ACCESSCOURSE = {}
# Access Intermediate "Databases the Exam Way" (/access-igcse/, 26 Dec 2026): the same player and database, plus js/access-igcse.js
ACCESSCOURSE2 = {}
# Access Advanced "Design and Build Databases" (/access-advanced/, 26 Dec 2026): the same player and database, with the files in ACC3_SCRIPTS. "adv": true in a base turns on
# the parts of js/access-advanced.js, and a base with a "board" is a design board (js/access-design.js): an ERD, a normalisation board or a data dictionary.
ACCESSCOURSE3 = {}
# Access Expert "Databases for Professionals" (/access-expert/, 26 Dec 2026): the same player, with its own window (js/access-expert.js, which lists the content format) for a base with a "lab".
# The pages load only the files in ACC4_SCRIPTS: Access SQL, macros and a small part of VBA run on the page.
ACCESSCOURSE4 = {}
ACC4_SCRIPTS = tuple(f"access-{n}.js" for n in ("sql", "expert", "layout", "query", "macro", "vba", "share") if (ROOT / "js" / f"access-{n}.js").exists())
ACC3_SCRIPTS = ("access-igcse.js", "access-advanced.js", "access-window.js", "access-design.js")
# SQL Basic "Ask Questions of Data" (/sql-course/): the HTML course editor (js/html-course.js) in SQL mode, with "lang" "sql".
# Queries run in SQLite (sql.js, js/vendor/sqljs) inside a Web Worker (js/sql-worker.js, js/sql-run.js), on a copy of a shop
# database in files/sql-course (made by scripts/make_shop_db.py). A step's "db" picks the file (default shop-small). Code steps
# have "starter", "solution" and SQL_CHECK_TYPES checks; Submit runs the learner's query and the solution on fresh copies and compares.
SQLCOURSE = {}
# SQL Intermediate "Group and Join Your Data" (/sql-course-2/): the same editor, engine and shop files as SQL Basic. Two more database
# names (SQL_DBS): "shop-small-fk" is shop-small with foreign keys switched on, and "shop-visits" is one table of 1,000,000 rows (250,000
# on phones) that js/sql-worker.js makes on the page, for indexes.
SQLCOURSE2 = {}
# SQL Advanced "Reports, Trends and Smart Queries" (/sql-course-3/): the same editor, engine and shop files again. Marking stops at
# 250,000 rows (MARK_CAP in js/sql-worker.js), because a recursive query with no stopping rule never ends.
SQLCOURSE3 = {}
# PHP Basic "Pages That Build Themselves" (/php-course/, 25 Dec 2026): the same editor (js/html-course.js) in PHP mode, with "lang" "php". The code is
# index.php. Real PHP 8.5 (js/vendor/php, made by scripts/make_php_engine.py) runs it in a Web Worker (js/php-run.js, js/php-worker.js), and the
# preview has two views, Page and HTML sent. Checks are the PHP_CHECK_TYPES below. Code lines stay under 30 characters (phones).
PHPCOURSE = {}
# PHP and SQL "Pages That Remember" (/php-course-2/, 25 Dec 2026): the same editor and engine as PHP Basic, with SQLite inside PHP (PDO). Every Run starts with a
# fresh copy of files/sql-course/shop-small.db, called shop.db, and the preview has a third view, Database. Its pages load js/sql-run.js too, for the help with SQL mistakes.
PHPCOURSE2 = {}
# Logic Gates Basic "Build Circuits That Decide" (/logic-course/, 23 Dec 2026): the same lesson player with "lang" "logic" (js/logic-course.js, which needs
# js/logic-expression.js). Code steps are circuits to build: "logic" gives the switches, the gate buttons, a starting circuit and the answer, and checks are
# the LOGIC_CHECK_TYPES. Any step can show a "circuit", a "table" step is a truth table to tap in and a "write" step is an expression to write.
LOGICCOURSE = {}
# Logic Gates Advanced (/logic-course-2/, 23 Dec 2026): the same player and board with all six gates, to the standard of Cambridge IGCSE Computer Science 0478,
# topic 10. Its start page has a "Check what you know" quiz on Basic.
LOGICCOURSE2 = {}
# Flowcharts Basic "Draw It, Run It" (/flowchart-course/, 24 Dec 2026): "lang" "flow" (js/flowchart-course.js, with the board of the Flowchart Creator). Any step
# can show a "watch", "grow" or "chart" (see pc_flowart), and code steps are flowcharts to draw: "flow" gives the answer and what Submit tests.
FLOWCOURSE = {}
# Flowcharts Advanced (/flowchart-course-2/, 25 Dec 2026): the same player and board, for topic 7 of Cambridge IGCSE Computer Science 0478. New steps: "tree" (a structure
# diagram, with boxes to fill in), "sort" (put each part in its group) and "stages" (write the stages of a search or a sort). A flowchart can have a "sub": a subroutine with its own flowchart beside it.
FLOWCOURSE2 = {}
# Code Like It's 1982 (/basic-course/, 24 Dec 2026): 1980s BASIC with "lang" "basic". js/basic-run.js is the language, js/basic-screen.js the screen and
# js/basic-course.js the editor and the checks (BASIC_CHECK_TYPES below). "typein": true on a code step: the learner types one line at a time, as in 1982.
# course.json "game" puts the finished game (content/basic-course/star-rescue.bas) on the start page.
BASICCOURSE = {}
# 3D Design Basic "Make It Real" (/cad-course/, 26 Dec 2026): "lang" "cad". js/cad-course.js puts the real 3D CAD Designer (js/cad-*.js, its page code from
# content/tools/3d-designer.html) in the code steps and marks the design. "cad" on a code step: "start" and "answer" (short lists of shapes), "stand" (the stage of
# the phone stand, which carries on from the learner's own work). Learn steps can have "demo": "dims" (1D, 2D, 3D sliders) or "layers" (a print, layer by layer).
CADCOURSE = {}
CADCOURSE2 = {}   # 3D Design Intermediate and Advanced (31 Dec 2026): the same tool and lesson player (scripts/make_cad_course2.py and make_cad_course3.py)
CADCOURSE3 = {}
# Electronics Basic (/electronics-course/, 1 Jan 2027): "lang" "elec". js/circuit-solve.js works out the volts and amps, js/circuit-bench.js draws the board and
# js/electronics-course.js shows the numbered steps and marks the circuit. "elec" on a code step is explained at the top of js/electronics-course.js.
# course.json "kit" is the parts list on the start page (pc_kit); "planned" on a section lists its lessons until they are written.
ELECCOURSE = {}
# Code with Clackety (/clackety-course/, 28 Dec 2026): "lang" "clack". js/clackety-course.js puts the site's Clackety tool (clackety/, in a frame) in the code
# steps and marks the project. "clack" on a code step: the names of the "start" and "answer" projects in files/clackety-course (made by
# scripts/make_clackety_projects.js), the "sprite" on show and the "allowed" blocks. scripts/make_clackety_course.py writes the lessons.
CLACKCOURSE = {}
CLACKCOURSE2 = {}
CLACKCOURSE3 = {}
# Command Prompt Basic, Intermediate and Advanced (/cmd-course/, -2 and -3; one course until 29 Dec 2026): "lang" "cmd". js/cmd-run.js is the pretend PC, js/cmd-course.js the
# terminal, Notepad and checks (CMD_CHECK_TYPES below). "cmd" on a step: how the pretend PC starts ("start", "add", "remove", "edit", "file", "run", "inputs").
CMDCOURSE = {}
CMDCOURSE2 = {}
CMDCOURSE3 = {}
# Linux Basic, Intermediate and Advanced (/linux-course/, -2 and -3, 2 Jan 2027): "lang" "linux". js/linux-run.js (with linux-files, -text, -system, -help and
# -mark) is the pretend Ubuntu computer, js/linux-term.js its window, js/linux-course.js the editor. "cmd" on a step: how the computer starts, as for the
# Command Prompt. Every task can also be opened in the Linux Terminal tool (tools/linux-terminal.html#task=...): linux_tasks() writes them to one file.
LINUXCOURSE = {}
LINUXCOURSE2 = {}
LINUXCOURSE3 = {}
# Windows 11 (/windows-course/, 27 Dec 2026): "lang" "win". js/win-run.js is the practice PC, js/win-course.js (with win-files, win-settings and
# win-apps) the desktop and checks (WIN_CHECK_TYPES below). "win" on a step: how the practice PC starts; a task also has "do" (the solution).
WINCOURSE = {}
# Computer Essentials (was Computer Basics) (/computer-course/, 27 Dec 2026): "lang" "win" too, plus the activities of js/pc-lab.js ("win": {"lab": ...}).
PCBCOURSE = {}
# Computer Essentials (was Computer Basics) Intermediate (/computer-course-2/, 28 Dec 2026): the same engine and activities, with its own progress.
PCBCOURSE2 = {}
# Computer Essentials (was Computer Basics) Advanced (/computer-course-3/, 29 Dec 2026): the same again.
PCBCOURSE3 = {}
# Artificial Intelligence "Think, Prompt, Check" (/ai-course/, 27 Dec 2026): "lang" "ai". js/ai-run.js (with js/ai-topics.js) is Nibble, the scripted practice
# AI; js/ai-course.js the chat window, labs and checks (AI_CHECK_TYPES below). "ai" on a step: how Nibble or the lab starts.
AICOURSE = {}
# Data Analysis Basic "Find Answers with Excel" (/data-course/, 26 Dec 2026): the same player and spreadsheet as the Excel courses ("lang" "sheet"). Its pages load the files in DATA_SCRIPTS:
# pivot tables with slicers, histograms and scatter charts, and js/data-sheet.js (MEDIAN, MODE.SNGL, PROPER, TEXT). scripts/data_course_lib.py writes the lessons.
DATACOURSE = {}
# Data Analysis Intermediate "SQL and Statistics" (/data-course-2/): the SQL editor and engine of the SQL courses ("lang" "sql"), with its own database "bikes"
# (files/data-course-2/bikes.db.gz, scripts/make_bikes_db.py), read only and downloaded once like shop-large. Sections 4, 7 and 9 use small databases
# (files/sql-course/bikes-messy.db, bikes-survey.db and bikes-etl.db, scripts/make_bikes_small_dbs.py). Learn steps can have a "demo": a picture to change (js/data-stats.js).
DATACOURSE2 = {}
# Data Analysis Advanced "Python and pandas" (/data-course-3/): "lang" "data". js/data-cells.js (window.DataCourse) is the editor: a data page of cells that runs
# real Python (js/data-python.js, js/data-worker.js). A line "# Cell 2" in "code", "starter" or "solution" starts the next cell. "db" (section or lesson) names the CSV files
# of files/data-course-3/ that the code can open, with spaces between them (months/2026-07.csv for one in a folder). Checks (DATA_CHECK_TYPES): "runs"; "py" with "test", a Python expression that must be
# true after every cell has run (_out is the printed text, _last the value on the last line); "code_has" and "code_lacks" with "pattern".
DATACOURSE3 = {}
DATA_CHECK_TYPES = {"runs": None, "py": "test", "code_has": "pattern", "code_lacks": "pattern"}
DATA_SCRIPTS = ("excel-pivot.js", "excel-charts.js", "excel-goalseek.js", "excel-pivot-plus.js", "excel-pivot-dash.js", "excel-expert-charts.js", "data-sheet.js", "excel-advanced.js")
# C++ Basic, Intermediate and Advanced (/cpp-course/, -2 and -3): "lang" "cpp". js/cpp-course.js is the editor and Submit, js/cpp-run.js the compiler (the same
# as in tools/cpp-editor.html) and js/cpp-help.js the error help. Tasks are written as in the Python courses, with the CPP_CHECK_TYPES below.
# Plan: claude/cpp-course-plan.md in the project. Test lesson: scripts/cpp_engine/sample-course (scripts/test_cpp_course.py), not part of the site.
CPPCOURSE = {}
CPPCOURSE2 = {}
CPPCOURSE3 = {}
PYCOURSES = [CPPCOURSE, CPPCOURSE2, CPPCOURSE3, CLACKCOURSE2, CLACKCOURSE3, LOGOCOURSE, LOGOCOURSE2, HTMLCOURSE, CSSCOURSE, HTMLCOURSE2, MDCOURSE, JSCOURSE, SQLCOURSE, SQLCOURSE2, SQLCOURSE3, PHPCOURSE, PHPCOURSE2, PYCOURSE, PYCOURSE2, CHATCOURSE, CHATCOURSE2, CHATCOURSE3, EXCELCOURSE, EXCELCOURSE2, EXCELCOURSE3, EXCELCOURSE4, WORDCOURSE, WORDCOURSE2, WORDCOURSE3, WORDCOURSE4, PPTCOURSE, PPTCOURSE2, PPTCOURSE3, PPTCOURSE4, ACCESSCOURSE, ACCESSCOURSE2, ACCESSCOURSE3, ACCESSCOURSE4, LOGICCOURSE, LOGICCOURSE2, FLOWCOURSE, FLOWCOURSE2, BASICCOURSE, CADCOURSE, CADCOURSE2, CADCOURSE3, ELECCOURSE, CLACKCOURSE, DATACOURSE, DATACOURSE2, DATACOURSE3, CMDCOURSE, CMDCOURSE2, CMDCOURSE3, LINUXCOURSE, LINUXCOURSE2, LINUXCOURSE3, WINCOURSE, PCBCOURSE, PCBCOURSE2, PCBCOURSE3, AICOURSE]
PC_COURSE_SETUP = {
    "cpp-course": {"nav": "cpp-course", "crumb": "C++ Basic", "store": "computelounge-cppcourse-v1",
                   "app": "computelounge-cpp-course", "script_course": "cpp-course", "lang": "cpp"},
    "cpp-course-2": {"nav": "cpp-course-2", "crumb": "C++ Intermediate", "store": "computelounge-cppcourse2-v1",
                     "app": "computelounge-cpp-course-2", "script_course": "cpp-course-2", "lang": "cpp"},
    "cpp-course-3": {"nav": "cpp-course-3", "crumb": "C++ Advanced", "store": "computelounge-cppcourse3-v1",
                     "app": "computelounge-cpp-course-3", "script_course": "cpp-course-3", "lang": "cpp"},
    "python-course": {"nav": "python-course", "crumb": "Python Basic", "store": "computelounge-pycourse-v1",
                      "app": "computelounge-python-course", "script_course": "", "lang": "python"},
    "python-course-2": {"nav": "python-course-2", "crumb": "Python Intermediate", "store": "computelounge-pycourse2-v1",
                        "app": "computelounge-python-course-2", "script_course": "python-course-2", "lang": "python"},
    "chatbot-course": {"nav": "chatbot-course", "crumb": "Chatbots Basic", "store": "computelounge-chatbotcourse-v1",
                       "app": "computelounge-chatbot-course", "script_course": "chatbot-course", "lang": "python"},
    "chatbot-course-2": {"nav": "chatbot-course-2", "crumb": "Chatbots Intermediate", "store": "computelounge-chatbotcourse2-v1",
                         "app": "computelounge-chatbot-course-2", "script_course": "chatbot-course-2", "lang": "python"},
    "chatbot-course-3": {"nav": "chatbot-course-3", "crumb": "Chatbots Advanced", "store": "computelounge-chatbotcourse3-v1",
                         "app": "computelounge-chatbot-course-3", "script_course": "chatbot-course-3", "lang": "python"},
    "html-course": {"nav": "html-course", "crumb": "HTML Basic", "store": "computelounge-htmlcourse-v1",
                    "app": "computelounge-html-course", "script_course": "html-course", "lang": "html"},
    "html-course-2": {"nav": "html-course-2", "crumb": "HTML and CSS Advanced", "store": "computelounge-htmlcourse2-v1",
                      "app": "computelounge-html-course-2", "script_course": "html-course-2", "lang": "html"},
    "css-course": {"nav": "css-course", "crumb": "CSS Basic", "store": "computelounge-csscourse-v1",
                   "app": "computelounge-css-course", "script_course": "css-course", "lang": "html"},
    "markdown-course": {"nav": "markdown-course", "crumb": "Markdown Basic", "store": "computelounge-mdcourse-v1",
                        "app": "computelounge-markdown-course", "script_course": "markdown-course", "lang": "md"},
    "js-course": {"nav": "js-course", "crumb": "JavaScript Basic", "store": "computelounge-jscourse-v1",
                  "app": "computelounge-js-course", "script_course": "js-course", "lang": "js"},
    "basic-course": {"nav": "basic-course", "crumb": "Code Like It's 1982", "store": "computelounge-basiccourse-v1",
                     "app": "computelounge-basic-course", "script_course": "basic-course", "lang": "basic"},
    "logo-course": {"nav": "logo-course", "crumb": "Logo Basic", "store": "computelounge-logocourse-v1",
                    "app": "computelounge-logo-course", "script_course": "logo-course", "lang": "logo"},
    "logo-course-2": {"nav": "logo-course-2", "crumb": "Logo Intermediate", "store": "computelounge-logocourse2-v1",
                      "app": "computelounge-logo-course-2", "script_course": "logo-course-2", "lang": "logo"},
    "sql-course": {"nav": "sql-course", "crumb": "SQL Basic", "store": "computelounge-sqlcourse-v1",
                   "app": "computelounge-sql-course", "script_course": "sql-course", "lang": "sql"},
    "sql-course-2": {"nav": "sql-course-2", "crumb": "SQL Intermediate", "store": "computelounge-sqlcourse2-v1",
                     "app": "computelounge-sql-course-2", "script_course": "sql-course-2", "lang": "sql"},
    "sql-course-3": {"nav": "sql-course-3", "crumb": "SQL Advanced", "store": "computelounge-sqlcourse3-v1",
                     "app": "computelounge-sql-course-3", "script_course": "sql-course-3", "lang": "sql"},
    "php-course": {"nav": "php-course", "crumb": "PHP Basic", "store": "computelounge-phpcourse-v1",
                   "app": "computelounge-php-course", "script_course": "php-course", "lang": "php"},
    "php-course-2": {"nav": "php-course-2", "crumb": "PHP and SQL", "store": "computelounge-phpcourse2-v1",
                     "app": "computelounge-php-course-2", "script_course": "php-course-2", "lang": "php"},
    "excel-course": {"nav": "excel-course", "crumb": "Excel Basic", "store": "computelounge-excelcourse-v1",
                     "app": "computelounge-excel-course", "script_course": "excel-course", "lang": "sheet"},
    "excel-igcse": {"nav": "excel-igcse", "crumb": "Excel for IGCSE ICT", "store": "computelounge-excelcourse2-v1",
                    "app": "computelounge-excel-igcse", "script_course": "excel-igcse", "lang": "sheet"},
    "excel-advanced": {"nav": "excel-advanced", "crumb": "Excel Advanced", "store": "computelounge-excelcourse3-v1",
                       "app": "computelounge-excel-advanced", "script_course": "excel-advanced", "lang": "sheet"},
    "excel-expert": {"nav": "excel-expert", "crumb": "Excel Expert", "store": "computelounge-excelcourse4-v1",
                     "app": "computelounge-excel-expert", "script_course": "excel-expert", "lang": "sheet"},
    "logic-course": {"nav": "logic-course", "crumb": "Logic Gates Basic", "store": "computelounge-logicgates-v1",
                     "app": "computelounge-logic-course", "script_course": "logic-course", "lang": "logic"},
    "logic-course-2": {"nav": "logic-course-2", "crumb": "Logic Gates Advanced", "store": "computelounge-logicgates-v2",
                       "app": "computelounge-logic-course-2", "script_course": "logic-course-2", "lang": "logic"},
    "flowchart-course": {"nav": "flowchart-course", "crumb": "Flowcharts Basic", "store": "computelounge-flowcharts-v1",
                         "app": "computelounge-flowchart-course", "script_course": "flowchart-course", "lang": "flow"},
    "flowchart-course-2": {"nav": "flowchart-course-2", "crumb": "Flowcharts Advanced", "store": "computelounge-flowcharts-v2",
                           "app": "computelounge-flowchart-course-2", "script_course": "flowchart-course-2", "lang": "flow"},
    "word-course": {"nav": "word-course", "crumb": "Word Basic", "store": "computelounge-wordcourse-v1",
                    "app": "computelounge-word-course", "script_course": "word-course", "lang": "word"},
    "word-igcse": {"nav": "word-igcse", "crumb": "Word for IGCSE ICT", "store": "computelounge-wordcourse2-v1",
                   "app": "computelounge-word-igcse", "script_course": "word-igcse", "lang": "word"},
    "word-advanced": {"nav": "word-advanced", "crumb": "Word for A-Level IT", "store": "computelounge-wordcourse3-v1",
                      "app": "computelounge-word-advanced", "script_course": "word-advanced", "lang": "word"},
    "word-expert": {"nav": "word-expert", "crumb": "Word Expert", "store": "computelounge-wordcourse4-v1",
                    "app": "computelounge-word-expert", "script_course": "word-expert", "lang": "word"},
    "powerpoint-course": {"nav": "powerpoint-course", "crumb": "PowerPoint Basic", "store": "computelounge-powerpointcourse-v1",
                          "app": "computelounge-powerpoint-course", "script_course": "powerpoint-course", "lang": "slides"},
    "powerpoint-igcse": {"nav": "powerpoint-igcse", "crumb": "PowerPoint for IGCSE ICT", "store": "computelounge-powerpointcourse2-v1",
                         "app": "computelounge-powerpoint-igcse", "script_course": "powerpoint-igcse", "lang": "slides"},
    "powerpoint-advanced": {"nav": "powerpoint-advanced", "crumb": "PowerPoint Advanced", "store": "computelounge-powerpointcourse3-v1",
                            "app": "computelounge-powerpoint-advanced", "script_course": "powerpoint-advanced", "lang": "slides"},
    "powerpoint-expert": {"nav": "powerpoint-expert", "crumb": "PowerPoint Expert", "store": "computelounge-powerpointcourse4-v1",
                          "app": "computelounge-powerpoint-expert", "script_course": "powerpoint-expert", "lang": "slides"},
    "access-course": {"nav": "access-course", "crumb": "Access Basic", "store": "computelounge-accesscourse-v1",
                      "app": "computelounge-access-course", "script_course": "access-course", "lang": "database"},
    "access-igcse": {"nav": "access-igcse", "crumb": "Access for IGCSE ICT", "store": "computelounge-accesscourse2-v1",
                     "app": "computelounge-access-igcse", "script_course": "access-igcse", "lang": "database"},
    "access-advanced": {"nav": "access-advanced", "crumb": "Access Advanced", "store": "computelounge-accesscourse3-v1",
                        "app": "computelounge-access-advanced", "script_course": "access-advanced", "lang": "database"},
    "access-expert": {"nav": "access-expert", "crumb": "Access Expert", "store": "computelounge-accesscourse4-v1",
                      "app": "computelounge-access-expert", "script_course": "access-expert", "lang": "database"},
    "cad-course": {"nav": "cad-course", "crumb": "3D Design Basic", "store": "computelounge-cadcourse-v1",
                   "app": "computelounge-cad-course", "script_course": "cad-course", "lang": "cad"},
    "cad-course-2": {"nav": "cad-course-2", "crumb": "3D Design Intermediate", "store": "computelounge-cadcourse2-v1",
                     "app": "computelounge-cad-course-2", "script_course": "cad-course-2", "lang": "cad"},
    "cad-course-3": {"nav": "cad-course-3", "crumb": "3D Design Advanced", "store": "computelounge-cadcourse3-v1",
                     "app": "computelounge-cad-course-3", "script_course": "cad-course-3", "lang": "cad"},
    "electronics-course": {"nav": "electronics-course", "crumb": "Electronics Basic", "store": "computelounge-electronicscourse-v1",
                           "app": "computelounge-electronics-course", "script_course": "electronics-course", "lang": "elec"},
    "clackety-course": {"nav": "clackety-course", "crumb": "Clackety Basic", "store": "computelounge-clacketycourse-v1",
                        "app": "computelounge-clackety-course", "script_course": "clackety-course", "lang": "clack"},
    "clackety-course-2": {"nav": "clackety-course-2", "crumb": "Clackety Intermediate", "store": "computelounge-clacketycourse2-v1",
                          "app": "computelounge-clackety-course-2", "script_course": "clackety-course-2", "lang": "clack"},
    "clackety-course-3": {"nav": "clackety-course-3", "crumb": "Clackety Advanced", "store": "computelounge-clacketycourse3-v1",
                          "app": "computelounge-clackety-course-3", "script_course": "clackety-course-3", "lang": "clack"},
    "cmd-course": {"nav": "cmd-course", "crumb": "Command Prompt Basic", "store": "computelounge-cmdcourse-v1",
                   "app": "computelounge-cmd-course", "script_course": "cmd-course", "lang": "cmd"},
    "cmd-course-2": {"nav": "cmd-course-2", "crumb": "Command Prompt Intermediate", "store": "computelounge-cmdcourse2-v1",
                     "app": "computelounge-cmd-course-2", "script_course": "cmd-course-2", "lang": "cmd"},
    "cmd-course-3": {"nav": "cmd-course-3", "crumb": "Command Prompt Advanced", "store": "computelounge-cmdcourse3-v1",
                     "app": "computelounge-cmd-course-3", "script_course": "cmd-course-3", "lang": "cmd"},
    "linux-course": {"nav": "linux-course", "crumb": "Linux Basic", "store": "computelounge-linuxcourse-v1",
                     "app": "computelounge-linux-course", "script_course": "linux-course", "lang": "linux"},
    "linux-course-2": {"nav": "linux-course-2", "crumb": "Linux Intermediate", "store": "computelounge-linuxcourse2-v1",
                       "app": "computelounge-linux-course-2", "script_course": "linux-course-2", "lang": "linux"},
    "linux-course-3": {"nav": "linux-course-3", "crumb": "Linux Advanced", "store": "computelounge-linuxcourse3-v1",
                       "app": "computelounge-linux-course-3", "script_course": "linux-course-3", "lang": "linux"},
    "windows-course": {"nav": "windows-course", "crumb": "Windows 11", "store": "computelounge-windowscourse-v1",
                       "app": "computelounge-windows-course", "script_course": "windows-course", "lang": "win"},
    "computer-course": {"nav": "computer-course", "crumb": "Computer Essentials Basic", "store": "computelounge-computercourse-v1",
                        "app": "computelounge-computer-course", "script_course": "computer-course", "lang": "win"},
    "computer-course-2": {"nav": "computer-course-2", "crumb": "Computer Essentials Intermediate", "store": "computelounge-computercourse2-v1",
                          "app": "computelounge-computer-course-2", "script_course": "computer-course-2", "lang": "win"},
    "computer-course-3": {"nav": "computer-course-3", "crumb": "Computer Essentials Advanced", "store": "computelounge-computercourse3-v1",
                          "app": "computelounge-computer-course-3", "script_course": "computer-course-3", "lang": "win"},
    "ai-course": {"nav": "ai-course", "crumb": "Artificial Intelligence", "store": "computelounge-aicourse-v1",
                  "app": "computelounge-ai-course", "script_course": "ai-course", "lang": "ai"},
    "data-course": {"nav": "data-course", "crumb": "Data Analysis Basic", "store": "computelounge-datacourse-v1",
                    "app": "computelounge-data-course", "script_course": "data-course", "lang": "sheet"},
    "data-course-2": {"nav": "data-course-2", "crumb": "Data Analysis Intermediate", "store": "computelounge-datacourse2-v1",
                      "app": "computelounge-data-course-2", "script_course": "data-course-2", "lang": "sql"},
    "data-course-3": {"nav": "data-course-3", "crumb": "Data Analysis Advanced", "store": "computelounge-datacourse3-v1",
                      "app": "computelounge-data-course-3", "script_course": "data-course-3", "lang": "data"},
}
PC_STEP_TYPES = {"learn", "quiz", "fill", "code", "trace", "table", "write", "tree", "sort", "stages"}   # table and write: Logic Gates only. tree, sort and stages: Flowcharts Advanced only
# "trace" (engine item F, Python Course 2 Section 6 on): a trace table to fill in. "columns" names the variables (and OUTPUT),
# "rows" holds the right value for every cell: "" for a cell that must be left empty, null for a cell shown blank with no box,
# and the first "given" rows (default 0) are shown filled in as a start. Check marks each box green or red (see initTrace in js/py-course.js).
PC_CHECK_TYPES = {"output_lines", "output_has", "output_lacks", "code_has", "code_lacks", "call", "file_has",
                  "length", "shape", "colours", "used", "segments"}
# HTML tasks (js/html-course.js): code_has / code_lacks look at the code as typed; "has" counts the elements that match a CSS
# selector in the finished page (min, max, and text the element must contain); "valid" passes when "Check your code" finds no problem;
# "style" reads the style the browser gives an element (selector, prop, then is / changed / contains / min and max).
HTML_CHECK_TYPES = {"code_has", "code_lacks", "has", "valid", "style",
                    # HTML Course 2 (see runChecks in js/html-course.js): css_rule (a selector has a property, and a value, in a <style>
                    # block or a .css file), computed (as style, on the page with its stylesheets), at_width (computed at a width in px),
                    # attr (an element has an attribute, such as colspan="2"), count (at least / at most so many elements),
                    # file_link (the page links to a stylesheet with a relative path), meta (a named metatag, or charset, with content)
                    "css_rule", "computed", "at_width", "attr", "count", "file_link", "meta",
                    # CSS Basic: hover_rule (the selector has a :hover rule with prop, and value / contains if given; "over" names
                    # what to point at in the preview hint, such as "the button")
                    "hover_rule"}
# Logo tasks (js/logo-course.js): lines (straight lines drawn: min, max, len), shape (same drawing as "code" or as the task's
# "trace", with "move" to allow it anywhere and "extra" to allow more lines), ends_at (x, y, heading), closed (back at the start
# of the first line), colours (min different pen colours, or one "colour"), pen_size (min), fills (min, and "inside" [x1 y1 x2 y2]: where the fill must start), label (text), bg,
# proc (name, inputs, used), code_has / code_lacks and valid (runs with no mistake).
# Logo Course 2 adds: output (the printed text: "lines" in order, or "has" / "lacks"; capitals, spaces and most punctuation do not
# matter), reports (procedure "name" gives back the right answer for each of "cases": [[inputs], answer]), uses_loop (a WHILE,
# UNTIL, FOR, FOREACH or FOREVER loop ran; "kind" picks one or a list), list_used (the program works with a list) and with_input
# (runs the code again typing "inputs" and pressing "keys", then needs every check in "checks" to pass on that run).
LOGO_CHECK_TYPES = {"code_has", "code_lacks", "valid", "lines", "shape", "ends_at", "closed", "colours", "pen_size", "fills",
                    "label", "bg", "proc", "output", "reports", "uses_loop", "list_used", "with_input"}
LOGO_LOOPS = {"WHILE", "UNTIL", "FOR", "FOREACH", "FOREVER"}
# JavaScript Basic tasks (js/js-run.js): output (console lines: "lines" in order, "has" or "lacks"; capitals, spaces and most
# punctuation do not matter), uses (the code uses a "word" such as let, for, if, function, Math.random, or one of "any"; min),
# no_var, runs (no error), code_has / code_lacks (comments left out), and in page mode dom_text (selector: "is" or "has" text),
# dom_style (selector, prop: "is" or "contains"), dom_count (selector, min, max, text), dom_class (selector: "has" or "lacks" a class),
# click_then (clicks "click", "times" times, waits "wait" ms, then needs every check in "checks"), input_then (types each of
# "inputs" [{selector, value}], then clicks "click" if given or presses "key", then "checks"). Each click_then and input_then
# runs on its own fresh copy of the page.
JS_CHECK_TYPES = {"output", "uses", "no_var", "runs", "code_has", "code_lacks", "dom_text", "dom_style", "dom_count", "dom_class",
                  "click_then", "input_then"}
JS_INNER_CHECKS = {"output", "runs", "dom_text", "dom_style", "dom_count", "dom_class"}
# Excel Basic tasks (js/excel-course.js, runChecks): value (the cell's result "is" a number, text or true/false; "tol"; "formula": true
# if it must be a formula), uses_function (the cell's formula uses "name", such as SUM), uses_refs (a formula with at least "min"
# cell references and no typed numbers, except those in "allow"), absolute_ref (the formula uses "ref" as $E$1, never as E1),
# text (the cell holds this text: "is", "" for empty, or "has"), format (every cell in "cell", such as B2 or A1:D1, has the formats in
# "is": see SHEET_FORMAT_KEYS). A "sheet" with "fill": true shows Copy, Paste, Fill down and Fill right buttons; "ribbon": true shows the
# mini ribbon (Font, Alignment, Number); "fmt" gives starting formats; solution lines like "Format A1:D1: Bold, Centre" apply formats.
# Section 6: sorted (the data rows in "cell", such as A2:D9, are in order "by" a column letter, "order" "asc" or "desc", and every row
# is still a whole row of the starting table; "formats": true checks the formats moved too) and filtered (filter arrows on the top row
# of "cell", such as A1:D9; with "where" the rows that show are exactly {"col", "in": [values]}, {"col", "op", "value"} or "all").
# A "sheet" with "sort": true shows the Sort & Filter group and an Undo button, "filter" starts with filter arrows, and solution lines
# like "Sort A2:D9 by C: Smallest to Largest" or "Filter A1:D9 by B: Comedy" sort and filter.
# Section 7: chart (the sheet has a chart: "kind" (column, bar, line or pie, or a list), "range" such as A1:B8, "title", "x" and "y" (true for
# any title but Excel's placeholder, or text the title must contain) and "legend" / "labels" (true or false)). A "sheet" with "charts": true
# shows the Charts and Chart Design groups, "chart" starts with a chart, and lines like "Chart A1:B8: Line" or "Chart title: Rain" make it.
# Section 8: cond_format (the range "cell", such as C2:C7, has a Highlight Cells Rule: "rule" gt, lt or eq, "value" a number or text,
# "style" red, yellow or green if it matters, "only": true when the range must have no other rule). A "sheet" with "cond": true shows the
# Conditional Formatting group, "cf" starts with rules, and lines like "Highlight C2:C7: less than 5 (red)" or "Clear rules" make them.
# Excel Advanced, Section 4: "adv": ["rules"] adds New Rule; a cond_format check with "rule": "formula" takes the model formula in "value" and changes to test in "try".
# Excel for IGCSE ICT: file_type ("is": "xlsx": a "csv" sheet was saved with Save As .xlsx); named_range (the name "name" refers to exactly
# the cells in "refers", such as B2:B9) and uses_name (the formula in "cell" uses the name "name"). A sheet with "names": true shows Define Name,
# Name Manager and Undo and lets the Name Box name cells, "named": {"Sold": "B2:B9"} starts with names, and solution lines like
# "Name B2:B9 as Sold" or "Delete name Sold" make them.
# Section 7: a sheet with "sort" and "custom": true has Text Filters, two tests joined by And or Or, and Add Level in the Sort box ("Filter A1:E9 by D:
# between 10 and 20", "Filter A1:E9 by B: begins with K", "Sort A2:E9 by B: A to Z, then by D: Largest to Smallest"); a sorted check takes "then":
# [{"by", "order"}] and a filtered check's "where" takes "join", "op2" and "value2", or a list of tests that must all pass. "valid": true adds the Data
# Tools group, "dv" starts with rules, lines like "Validate C2:C7: whole number between 1 and 8" and "Error alert C2:C7 (stop): ..." make them, and
# validation checks them ("is": {"type": "list", "items": [...]} or {"type": "whole", "op": "between", "a": 1, "b": 8}, with "style" and "msg": true).
SHEET_CHECK_TYPES = {"value", "uses_function", "uses_refs", "absolute_ref", "text", "format", "sorted", "filtered", "chart", "cond_format", "file_type",
                     "named_range", "uses_name", "validation", "page", "layout", "readable", "printed"}
SHEET_ADV_CHECKS = {"uses_ref", "uses_sheet", "values", "shown", "frozen", "note", "no_note", "unlocked", "sheet_protected", "workbook_protected", "sheet_name", "input_message", "no_formulas", "groups", "rows_shown",
                    "pivot_fields", "pivot_values", "pivot_shows", "pivot_cell", "pivot_source", "pivot_format", "pivot_fresh", "pivot_chart",   # the pivot checks: see js/excel-pivot.js
                    "pivot_group", "pivot_calc", "pivot_as", "pivot_name",   # Excel Expert, Section 7: see js/excel-pivot-plus.js
                    "pivot_slicer", "pivot_open", "pivot_details",   # Excel Expert, Section 7: see js/excel-pivot-dash.js
                    "exam_chart",   # Section 8: see js/excel-charts.js
                    "expert_chart",   # Excel Expert, Section 8: see js/excel-expert-charts.js
                    "goal_seek",   # Section 9: see js/excel-goalseek.js
                    "table", "uses_table",   # Excel Expert, Section 1: see js/excel-tables.js
                    "rules", "coloured",   # Excel Expert, Section 1: see js/excel-entry.js
                    "uses_link", "calc_mode", "calculated", "edit_ranges", "sheet_password", "consolidated",   # Excel Expert, Section 2: see js/excel-team.js
                    "spills", "uses_spill", "if_empty", "random", "each_once",   # Excel Expert, Section 3: see js/excel-arrays.js
                    "named_function",   # Excel Expert, Section 4: see js/excel-functions.js
                    "traced", "evaluated", "ignored", "no_triangle", "rule_on", "watching", "no_loop",   # Excel Expert, Section 5: see js/excel-audit.js
                    "scenario", "scenario_shown", "scenario_gone", "scenario_summary", "data_table"}   # Excel Expert, Section 6: see js/excel-whatif.js
SHEET_ADV_OPTIONS = {"f4", "freeze", "notes", "protect", "book", "input", "dates", "rules", "import", "split", "dups", "pvals", "replace", "hide", "outline", "subt", "pivot", "slicer", "drill", "charts", "expcharts", "datacharts", "goalseek", "tables", "series", "flash", "codes", "manage", "links", "calc", "ranges", "consol", "arrays", "functions", "clock", "trace", "steps", "errors", "watch", "loops", "scen", "dtable"}   # Excel Advanced: see js/excel-advanced.js, js/excel-pivot.js and js/excel-charts.js
SHEET_CHECK_TYPES |= SHEET_ADV_CHECKS
VBA_CHECK_TYPES = {"vba_whole", "vba_has", "vba_lacks"}   # Excel Expert, Section 9: a task with "vba" (a code box) in place of "sheet", see js/excel-vba.js
SHEET_CHECK_TYPES |= VBA_CHECK_TYPES
SHEET_FILTER_OPS = {"=", "<>", ">", ">=", "<", "<=", "begins", "ends", "has", "hasnot"}
SHEET_CHART_TYPES = {"column", "bar", "line", "pie"}
SHEET_FORMAT_KEYS = {"bold", "italic", "size", "font_colour", "fill", "align", "wrap", "merge", "number", "decimals", "border", "symbol"}
# Word Basic tasks (js/word-course.js, runChecks): text (the page, or paragraph number "para" without counting empty ones, "is", "has" or "lacks"
# the words; capitals, extra spaces and curly quotes do not matter unless "exact": true), paragraphs and words (how many: "is", "min", "max"),
# no_blank_lines (no empty paragraphs between text), no_space_padding (no rows of spaces used to move text) and saved (Save was used: "name" or
# "has" for the file name, "folder", and nothing changed since). Section 2: no_extra_spaces (no double spaces), plain_look (no text with a look
# of its own, such as pasted web text) and selected ("is": the words that must be selected). Section 3: format (the "words" (first place, or "every":
# true, "part" for a piece of them such as the 2 in H2O), paragraph "para" or the whole page has the formats in "is": see WORD_FORMAT_KEYS), only (nothing outside "words", a list, has the format
# "key"), contrast (all text has at least 4.5 to 1 against the colour behind it) and fonts (no more than "max" different fonts). Section 4:
# paragraph (paragraph "para", "paras": [first, last] or the whole page has the paragraph formats in "is": see WORD_PARA_KEYS; "tabs" counts tab characters). Section 5: the paragraph key "style" (such as "Heading 1"),
# style_look (the "style" itself, and all text that uses it, has the formats in "is") and heading_order (no Heading 2 without a Heading 1 above it).
# Section 6: picture (the picture "name" is as in "is": see WORD_PIC_KEYS and badPicture in js/word-course.js), pictures (how many) and caption (Insert Caption was used under "name").
# Section 7: table (the first table, or number "n", is as in "is": see WORD_TABLE_KEYS and badTable in js/word-course.js) and tables (how many: "is").
# Section 8: page (paper, margins, header, footer, page number and "pages" are as in "is": see WORD_PAGE_KEYS and badPage), page_break (right before the line "before"), page_breaks (how many: "is"),
# contents (the contents list matches the headings and their pages. "after": how many lines are above it), printed (the Print box was used for "pages", a list, and "copies") and pdf (Save As with the type PDF: "name", "folder").
WORD_CHECK_TYPES = {"text", "paragraphs", "words", "no_blank_lines", "no_space_padding", "saved", "no_extra_spaces", "plain_look", "selected",
                    "format", "only", "contrast", "fonts", "paragraph", "style_look", "heading_order", "picture", "pictures", "caption", "table", "tables",
                    "page", "page_break", "page_breaks", "contents", "printed", "pdf"}
WORD_MORE_CHECKS = {"header_part", "file", "opened", "margins_are", "evidence", "previewed", "style_def", "style_used", "section", "break_before", "breaks", "para", "order", "table_is", "pic_is", "bookmark", "link", "tried", "flows"}   # only for Word for IGCSE ICT and Word for A-Level IT: MORE.checks in js/word-igcse.js
WORD_MERGE_CHECKS = {"linked", "who", "letter", "neat", "code", "list_is", "merged", "kind", "recip", "seen", "label", "result", "outline", "numbers", "xref", "refs_fresh", "note", "toc_is", "hf_page", "page_label", "comment", "clean", "reads", "change", "tracking", "viewed", "cc", "protection", "template", "made_from"}   # only for Word for A-Level IT: MORE.checks in js/word-advanced.js
WORD_EXPERT_CHECKS = {"state", "proofing", "no_slips", "direction", "default_font",
                      "compared", "linked_text", "exceptions", "no_hidden", "accessible", "replaced", "lines", "looks", "pasted",
                      "style_has", "flags", "table_style", "no_style", "part_style", "color_set", "themed", "set_like", "block", "page_head", "captions", "cap_place", "tof_ok", "entries", "index_ok", "heading_nos", "no_tof", "source", "cited", "bib_ok", "field9", "ctl", "items", "envelope", "no_bad_fields", "mailed", "macro", "vcode", "ran", "said9", "vtest", "trusted", "modules", "comment9", "used9"}   # only for Word Expert: MORE.checks in js/word-expert.js and js/word-vba.js
WORD_PAGE_KEYS = {"size", "orient", "margins", "header", "header_align", "footer", "footer_align", "number", "pages"}
WORD_PARA_KEYS = {"align", "line", "before", "after", "indent", "first", "tab", "tabs", "list", "level", "style"}
WORD_STYLES = {"Normal", "Heading 1", "Heading 2", "Title", "Caption"}
WORD_PIC_KEYS = {"wrap", "side", "stretched", "width_min", "width_max", "crop_left", "crop_top", "crop_right", "crop_bottom", "cropped", "alt", "decorative", "after", "align"}
WORD_PICS = {"cat": "Cat", "frog": "Frog", "lighthouse": "Lighthouse", "boat": "Sailing boat", "tree": "Tree", "flower": "Flower", "kite": "Kite", "bicycle": "Bicycle", "apple": "Apple", "sun": "Sun"}   # as PICS in js/word-course.js
WORD_TABLE_KEYS = {"rows", "cols", "head", "cells", "has", "lacks", "full", "head_look", "head_shaded", "body_shaded", "borders", "fits", "width", "align", "cell_align", "merged", "after"}
WORD_SHADES = {"lightgrey": "#d9d9d9", "lightblue": "#d6e6f5", "lightgreen": "#e2f0d9", "lightyellow": "#fff2cc", "lightorange": "#fbe4d5", "green": "#00b050", "blue": "#0070c0", "darkblue": "#002060", "black": "#000000"}   # as SHADES in js/word-course.js
WORD_FORMAT_KEYS = {"bold", "italic", "underline", "font", "size", "size_min", "size_max", "colour", "highlight", "script"}   # names and colours as on the buttons
# SQL Basic tasks (js/sql-run.js mark): result_equals (the last result table has the same rows as the solution's: row order ignored
# unless "order": true, column order kept unless "col_order": false; column names and aliases ignored), columns_are ("columns" in
# this order, or any order with "order": false; capitals ignored), row_count ("is", "min", "max"), uses (the code uses "word", such
# as WHERE, ORDER BY, LIKE or *, or one of "any"; "min"; comments and quoted text left out), runs (no error), table_state (after
# the code, the hidden "query" gives the same rows as after the solution), refuses (the learner's table refuses every statement in
# "refuse" with a constraint error or a trigger's own message, and accepts every one in "allow"; each is undone), trigger_works (each of
# "tries": hidden statements "do" that fire the trigger, then the query "see" gives the same rows as with the solution's trigger), schema_has ("table" exists, with "columns" if given),
# view_has ("view" exists, with "columns" if given) and index_has (any index on "table" that starts with "columns", in that order).
# PHP Basic tasks (G.PhpRun.mark in js/php-run.js, where each check is explained): what each check needs. "with" runs the page again with other
# values and holds inner checks. "has", "count", "attr", "style" and "computed" read the HTML that PHP sent, as in HTML_CHECK_TYPES.
PHP_CHECK_NEEDS = {"runs": (), "shows": ("text", "texts", "lacks"), "from_php": ("selector",), "in_html": ("selector",), "uses": ("word", "any"), "comment": (),
                   "code_has": ("pattern",), "code_lacks": ("pattern",), "var": ("name",), "call": ("fn",), "table": ("table",), "goes": ("to", "never"), "path": ("do",), "with": ("checks",), "submit": ("checks",),
                   "has": ("selector",), "count": ("selector",), "attr": ("selector",), "style": ("selector",), "computed": ("selector",)}
PHP_CHECK_TYPES = set(PHP_CHECK_NEEDS)
SQL_CHECK_TYPES = {"result_equals", "columns_are", "row_count", "uses", "runs", "table_state", "refuses", "trigger_works", "schema_has", "view_has", "index_has"}
SQL_DBS = {"bikes", "bikes-messy", "bikes-etl", "bikes-survey", "shop-small", "shop-large", "shop-small-fk", "shop-visits", "shop-extra"}   # files/sql-course/shop-small.db, shop-large.db.gz (the big data set, read only) and shop-extra.db (scripts/make_shop_extra.py)
PC_SQL_DB = [""]   # set while an SQL Basic section with "db" in course.json is written: every editor in it starts from that file
# PowerPoint Basic tasks (js/powerpoint-course.js, runChecks): slides (how many: "is", "min", "max"), text (the "box" of slide "slide", or line "line" of
# it, "is", "has" or "lacks"; with no "slide", the whole presentation), lines (how many lines a box has), titles (every slide has its own title),
# layout (the layout of slide "slide"), order (the titles of all the slides in order: "is", and "or" for a second right order),
# no_empty (no slide without words), current (slide "slide" is open), show (the slide show ran from slide "from" to the last one) and saved (as in Word Basic).
# From Section 3: format (a box, line "line" of it or the words "words" in it: bold, italic, underline, size, font, colour, align, spacing), levels (the level of
# each line: 1 main point, 2 sub-bullet, 0 no bullet), min_size and contrast (all the text of slide "slide", or of every slide: "min"), few_words (a box has at
# most "max" words) and spelling (none of "words" is left, unless it was ignored).
# From Section 5: picture (the picture "pic" of slide "slide", with any of PPT_PIC_KEYS, see badPic in js/powerpoint-course.js) and pictures (how many, and the same keys for all of them).
# From Section 6: shape (one of the objects "of" on slide "slide" is as asked, with any of PPT_SHAPE_KEYS, see badShape), shapes (how many objects "of", and the same keys for all of them), row (the
# objects "of" are in a line, "how", with equal "gaps": "across" or "down", and the words in "order") and group (the objects "of" are in one group, or "is": false in none). "of": {"kind", "words", "id", "pic"}, or a list of them.
SLIDE_CHECK_TYPES = {"slides", "layout", "order", "text", "lines", "titles", "no_empty", "current", "show", "saved", "format", "levels", "min_size", "contrast", "few_words", "spelling", "theme", "background", "clean", "picture", "pictures", "shape", "shapes", "row", "group", "table", "chart", "transition", "animation", "reveal", "clicks", "notes", "number", "footer", "reading", "access", "presenter", "rehearse", "print", "pdf", "source", "master", "follows", "room", "exact", "points", "tidy", "alttext", "cells", "plot"}
PPT_PICS = {"cat": "Cat", "frog": "Frog", "lighthouse": "Lighthouse", "tree": "Tree", "flower": "Flower", "kite": "Kite", "bicycle": "Bicycle", "apple": "Apple", "sun": "Sun",
            "octopus": "Octopus", "giraffe": "Giraffe", "penguin": "Penguin", "dog": "Dog", "owl": "Owl", "waves": "Waves", "sailboat": "Sailing boat", "tap": "Tap"}   # as PICS in js/powerpoint-course.js. The first nine are in images/word-pics
PPT_PIC_KEYS = {"gone", "whole", "inside", "clear", "min_w", "max_w", "box", "side", "level", "crop", "deco", "alt", "described"}
PPT_SHAPES = {"text": ("Text Box", (0, 0, 1, 1)), "rect": ("Rectangle", (0, 0, 1, 1)), "round": ("Rounded Rectangle", (0.03, 0.03, 0.97, 0.97)), "oval": ("Oval", (0.146, 0.146, 0.854, 0.854)), "tri": ("Triangle", (0.25, 0.5, 0.75, 1)),
              "right": ("Right Arrow", (0, 0.25, 0.85, 0.75)), "down": ("Down Arrow", (0.25, 0, 0.75, 0.85)), "star": ("Star", (0.31, 0.38, 0.69, 0.76)), "bubble": ("Speech Bubble", (0.03, 0.03, 0.97, 0.97))}   # as SHAPES in js/powerpoint-course.js: the name, and the part with the words
PPT_PAINTS = {"teal": "#156082", "deep": "#0a3041", "white": "#ffffff", "paleyellow": "#fff6cc", "paleblue": "#dbeafe", "palegreen": "#dcfce7", "grey": "#a6a6a6", "yellow": "#ffff00", "red": "#ff0000", "darkred": "#7f1d1d",
              "darkgreen": "#14532d", "darkblue": "#002060", "purple": "#7030a0", "black": "#000000", "orange": "#ffc000", "blue": "#0070c0", "green": "#00b050"}   # as PAINTS there
# PowerPoint for IGCSE ICT Section 3 (see part 3 at the top of js/powerpoint-igcse.js): more shapes, as SHAPES there, more keys of shapes, pictures and tables, and the keys of its checks
PPT_MORE_SHAPES = {"diamond": ("Decision", (0.22, 0.22, 0.78, 0.78)), "term": ("Terminator", (0.08, 0, 0.92, 1)), "line": ("Line", (0, 0, 1, 1)), "arrow": ("Arrow", (0, 0, 1, 1)), "crect": ("Rectangular Callout", (0, 0, 1, 1)), "cround": ("Rounded Callout", (0.03, 0.03, 0.97, 0.97)), "coval": ("Oval Callout", (0.146, 0.146, 0.854, 0.854)),
                   "sunny": ("Sun", (0.3, 0.3, 0.7, 0.7)), "abprev": ("Action Button Back", (0, 0, 1, 1)), "abnext": ("Action Button Next", (0, 0, 1, 1)), "abfirst": ("Action Button Beginning", (0, 0, 1, 1)), "ablast": ("Action Button End", (0, 0, 1, 1)), "abhome": ("Action Button Home", (0, 0, 1, 1)), "abblank": ("Action Button Blank", (0, 0, 1, 1))}
PPT_MORE_KEYS = {"lk", "alt", "deco", "fx", "fy", "hd", "tx", "ty", "ln", "lt"}
PPT_MORE_CHECKS = {"exact": {"of", "w", "h", "x", "y", "says", "fill", "line", "wt", "whole", "straight"}, "points": {"of", "to", "at", "part", "from"}, "tidy": set(), "alttext": {"of", "is", "min", "deco"}, "cells": {"of", "is", "shade", "valign"},
                   "plot": {"kind", "cells", "title", "cat", "val", "min", "max", "unit", "labels", "place", "legend", "pull", "side", "full"}}
# Section 4 (part 4 there): more kinds of chart, more keys of a chart, and data files to copy from ("sheets" in a deck)
PPT_MORE_CHARTS = {"column": "Clustered Column", "stack": "Stacked Column", "bar": "Clustered Bar", "sbar": "Stacked Bar", "pie": "Pie"}   # as CHARTS there
PPT_CHART_MORE_KEYS = {"ct", "vt", "mn", "mx", "mu", "lk", "lc", "lp", "lg", "ex"}
PPT_LABEL_PLACES = {"out": "Outside End", "in": "Inside End", "ctr": "Center", "fit": "Best Fit"}   # as PLACES there. A place that is the usual one is left out of the deck
# Section 5 (part 5 there): clips, as MEDIA there: file name and kind. "st" (auto or click) and "hs" are keys of a clip, "hidden" a key of a slide. The checks media, hidden and moving
PPT_MEDIA = {"marblerun": ("marble-run.mp4", "video"), "windturbine": ("wind-turbine.mp4", "video"), "puppetshow": ("puppet-show.mp4", "video"), "finishbell": ("finish-bell.mp3", "audio"), "trainwhistle": ("train-whistle.mp3", "audio"), "drumbeat": ("drum-beat.mp3", "audio"),
             "spinningwheel": ("spinning-wheel.gif", "gif"), "hotchocolate": ("hot-chocolate.gif", "gif"), "wheelstill": ("spinning-wheel.png", "still"), "chocolatestill": ("hot-chocolate.png", "still"),
             "shotprint": ("print-settings.png", "still"), "shotsetup": ("set-up-show.png", "still"), "shotslide": ("only-the-slide.png", "still")}
PPT_MORE_CHECKS |= {"media": {"of", "start", "hide", "side", "corner"}, "hidden": {"slides"}, "moving": {"of", "is", "by"}}
PPT_WHOLE_CHECKS = {"tidy", "hidden", "moving"}   # these need no "slide"
# Section 6 (part 6 there): links, on words ("ln:s3" in a look) and on objects ("ln"). The checks link and tested
PPT_LINK = r"(?:s\d{1,3}|next|prev|first|last|end|[fw]\.[\w.%-]+|m\.[\w.%-]+(?:![\w.%-]*)?)(?:~[\w.%-]+)?"
PPT_MORE_CHECKS |= {"link": {"words", "of", "to", "file", "mail", "subject", "tip", "gone"}, "tested": set()}
# Section 7 (part 7 there): "af" (After, in seconds) and "nc" (On Mouse Click is off) in "mov", "setup" and "paper" in a deck. The checks timing, setup, printout, saynotes and readable
PPT_MORE_CHECKS |= {"timing": {"after", "min", "max", "click", "none", "slides"}, "setup": {"is", "loop", "auto", "seen"}, "printout": {"is", "portrait", "slides"}, "saynotes": {"is"}, "readable": {"of", "min"}}
PPT_WHOLE_CHECKS |= {"tested", "timing", "setup", "printout"}
SLIDE_CHECK_TYPES |= {"media", "hidden", "moving", "link", "tested", "timing", "setup", "printout", "saynotes", "readable"}
# PowerPoint Advanced (js/powerpoint-advanced.js): adv (a setting "key", or all those in "want", of a slide, of the object "of", or of the presentation) and the checks of its sections
PPT_ADV_PICS = {"fishsvg": "Fish drawing", "smart": "SmartArt", "sheet": "Worksheet", "web": "Online video", "screenrec": "Screen recording", "bottle3": "3D Bottle", "boat3": "3D Boat", "zoom": "Zoom"}   # its own kinds of object, such as SmartArt: the name of each one
PPT_ADV_CHECKS = {"adv": {"key", "is", "want", "slides", "of", "who"}, "sections": {"is"},
                  "ownlayout": {"is", "ph", "hb", "slides"}, "masters": {"is", "of", "slides"}, "savedas": {"t", "n"}, "spread": {"of", "way", "min", "edges"}, "defshape": {"is"}, "savedpic": {"t", "n", "of"},
                  "smart": {"sk", "items", "sc", "ss", "none"}, "joined": {"links", "max"}, "sheet": {"file", "mode", "icon", "cell", "fresh", "only", "gone"}, "timeline": {"is"}, "voice": {"slides", "min", "none"}, "screenrec": {"sees", "not", "mic", "ptr"},
                  "customshow": {"is", "gone", "max"}, "zoom": {"to", "zt", "ret", "max"}, "inshow": {"did"},
                  "comment": {"by", "has", "reply", "done", "count"}, "inspected": {"of"}}
SLIDE_CHECK_TYPES |= set(PPT_ADV_CHECKS)
# PowerPoint Expert (js/powerpoint-expert.js and js/powerpoint-vba.js): its own kinds of object and the checks of its sections
PPT_EXP_PICS = {"greenbus": "Bus", "thlogo": "Thimble Hill logo", "kflogo": "Kingfisher logo", **{f"fz{n}": f"Freeform {n}" for n in range(1, 9)}, "roastvideo": "Roast video", "cameo": "Camera", "inkart": "Ink", "townmap": "Town map", "trailmap": "Trail map", "wfall": "Waterfall chart", "slope": "Slope chart", **{f"kpi{n}": f"KPI {n}" for n in range(1, 5)}, "letters": "Big letters", "beanphoto": "Bean photo", "canphoto": "Can photo", "cupphoto": "Cup photo", "bagphoto": "Bag photo", "bottlephoto": "Bottle photo",
                **{"ic_" + k: k.capitalize() + " icon" for k in ("cup", "bean", "van", "shop", "clock", "leaf", "paper", "can", "jar")}}
PPT_ADV_PICS |= PPT_EXP_PICS
PPT_EXP_CHECKS = {"form": {"want", "words", "min"}, "says": {"of", "box", "line", "has", "lacks", "min", "max"}, "storyline": {"slides", "min", "has", "not"},
                  "pairs": {"bt", "bs"}, "fonts": {"only"}, "prompt": {"lay", "in", "has", "min"}, "brand": set(),
                  "merged": {"op", "n", "fill", "photo", "letters", "with"}, "corners": {"n", "at", "smooth"}, "iconset": {"of", "want"}, "cutout": {"photo"}, "altwords": {"has", "min", "deco"}, "fromzero": set(), "wfall": {"data", "totals"}, "clicked": {"press", "show", "hide"}, "bookmarks": {"at"}, "read": {"slides"}, "settled": {"want", "why"}, "restored": {"is"}, "cleanname": set(),
                  "nocover": {"gone"}, "captext": {"lines", "not"}, "inked": {"col", "replay"}, "recorded": {"slides", "cam"}, "idea": {"is", "why"}, "asked": set(),
                  "code": {"has", "lacks", "compile"}, "ran": {"sub"}, "said": {"has"}, "vbtest": {"sub", "slides", "ans", "said", "lacks", "want", "count", "jump"}, "looks": {"slides", "box", "size", "font", "bold", "col"}, "macro": {"is"},
                  "a11y": {"only", "not"}, "vttok": {"n", "has"}, "small": {"max", "ppi", "film"}}
SLIDE_CHECK_TYPES |= set(PPT_EXP_CHECKS)
PPT_SHAPE_KEYS = {"gone", "words", "fill", "line", "wt", "min_size", "contrast", "fits", "round", "inside", "clear", "apart", "min_w", "max_w", "side", "front_of", "behind", "near", "on"}
# From Section 7: table (a table on slide "slide" is as asked, with any of PPT_TABLE_KEYS, see badTable in js/powerpoint-course.js). "cells": the words of every cell; "any": the rows under the first one can be in any order.
PPT_TSTYLES = {"medium": "Medium", "light": "Light", "dark": "Dark", "grid": "Table Grid"}   # as TSTYLES there
PPT_TABLE_KEYS = {"gone", "cols", "rows", "max_cols", "max_rows", "cells", "any", "filled", "header", "style", "min_size", "align", "fits", "inside", "clear", "apart"}
# Charts: chart (the same for a chart, with any of PPT_CHART_KEYS, see badChart). "cells": the words and numbers of the grid, "title": true for a title of its own or a list of words that may be in it
PPT_CHARTS = {"column": "Column", "pie": "Pie"}   # as CHARTS there
# From Section 8: transition (slide "slide", or every slide: "is", "min" and "max" seconds, "to", "none", "same"), animation (the box or object "of" on slide "slide": "is", "by", "to", "none"), reveal (the
# things in "order" appear in that order) and clicks (how many clicks slide "slide" needs). A slide has its transition and the animations of its boxes in "mov", an object has its animation in "an".
PPT_TRANS = {"fade": (), "push": ("bottom", "left", "right", "top"), "wipe": ("right", "left", "top", "bottom"), "checker": ()}   # as TRANS there
PPT_ANIMS = {"appear": (), "fade": (), "fly": ("bottom", "left", "right", "top"), "bounce": ()}   # as ANIMS there
PPT_MOVE_KEYS = {"transition": {"is", "min", "max", "to", "none", "same"}, "animation": {"of", "is", "by", "to", "none"}, "reveal": {"order", "all"}, "clicks": {"is", "min", "max"}}
# From Section 9: notes (the speaker notes of slide "slide": "min" and "max" words, "has"), number and footer (slide "slide", or every slide; "title": also on title slides or not; "is": false for none), reading (the objects in "order" are read
# in that order), access (the accessibility checker finds nothing), presenter (Presenter view ran from slide 1 to the last one, or "black": the black screen was used, or "jump": they went straight to that slide), rehearse (the same
# for Rehearse Timings), print (Print was clicked with the layout "is": full, three or notes) and pdf (a PDF of the slides as they are now: "name", "folder")
PPT_END_KEYS = {"notes": {"min", "max", "has"}, "number": {"title", "is"}, "footer": {"title", "is", "has"}, "reading": {"order"}, "access": set(), "presenter": {"black", "jump"}, "rehearse": set(), "print": {"is"}, "pdf": {"name", "folder"}}
PPT_CHART_KEYS = {"gone", "kind", "cells", "max_cats", "title", "labels", "alt", "inside", "clear", "apart"}
PPT_LOOK = re.compile(r"(b|i|u|f:(aptos|arial|calibri|comic|georgia|impact|times|verdana)|s:(10|12|14|16|18|20|24|28|32|36|40|44|48|54|60)|c:(auto|white|darkred|red|orange|yellow|lightgreen|green|lightblue|blue|darkblue|purple|lightgrey)|ln:[\w.%~!-]+)")
PPT_LINE = re.compile(r"(al:(left|center|right|justify)|ls:(1\.5|2|2\.5|3)|lv:[12]|li:none)")
PPT_SKIN = re.compile(r"(?:th:(harbour|meadow|sunset))? ?(?:v:([2-4]))? ?(?:bg:(white|paleyellow|paleblue|palegreen|grey|yellow|red|darkred|darkgreen|darkblue|purple|black))? ?(?:fo:(aptos|georgia|verdana|impact|arial))?")   # Section 4: a theme and a background, as changeSkin() in js/powerpoint-course.js writes them
# PowerPoint for IGCSE ICT Section 2: "master" in a deck, the look of the slide master as one short text (see the top of js/powerpoint-igcse.js). The checks: master ("want": such a text) and follows ("slides", or all)
_PPT_LOOK = r"(?:f\.(?:aptos|arial|calibri|comic|georgia|impact|times|verdana)|s\.(?:10|12|14|16|18|20|24|28|32|36|40|44|48|54|60)|[biu]\.1|c\.(?:white|darkred|red|orange|yellow|lightgreen|green|lightblue|blue|darkblue|purple|lightgrey)|al\.(?:left|center|right)|k\.(?:dot|square|dash|arrow|tick|none))"
_PPT_SPOT = r"(?:(?:x|y|w|h|wt)\.\d{1,4}|n\.[a-z]+|c\.[a-z]+)"
_PPT_PART = rf"(?:(?:(?:title|content|section|two|only)\.)?[t123]={_PPT_LOOK}(?:,{_PPT_LOOK})*|bg=(?:white|paleyellow|paleblue|palegreen|grey|yellow|red|darkred|darkgreen|darkblue|purple|black)|(?:line|pic|num)={_PPT_SPOT}(?:,{_PPT_SPOT})*)"
PPT_MASTER = re.compile(rf"(?:{_PPT_PART}(?:;{_PPT_PART})*)?")   # the objects line, pic and num came with lessons 5 to 7
PPT_LAYOUTS = {"title": ("title", "subtitle"), "content": ("title", "body"), "section": ("title", "body"), "two": ("title", "body", "body2"), "only": ("title",)}   # the boxes of each layout, as LAYOUTS in js/powerpoint-course.js
# Markdown Basic tasks (js/md-run.js mark): code_has and code_lacks look at the Markdown as typed; has, count and attr look at the page it makes
# (CSS selectors, as in the HTML courses); valid: "Check your Markdown" finds no mistakes (tips do not count).
MD_CHECK_TYPES = {"code_has", "code_lacks", "has", "count", "attr", "valid"}
PC_WRAP = [False]   # set while a Markdown Basic page is written: long lines wrap in example code boxes
# Logic Gates tasks (js/logic-course.js, runChecks): joined (no loose parts), output (every row of the truth table is right), gates ("max" gates) and
# given (the circuit is exactly the answer, as the 0478 exam asks; the two inputs of a gate can be swapped). The messages come from the script.
# 3D Design tasks (js/cad-course.js, part 3): what each check needs is written at the top of that file.
CAD_CHECK_TYPES = {"match", "part", "cut", "pieces", "on_base", "overall", "words", "thick", "shapes", "exported"}
CAD_DEMOS = {"dims", "layers"}
# Electronics tasks (js/electronics-course.js, part 3): what each check type cannot do without
ELEC_CHECK_TYPES = {"part": ("kind",), "works": (), "safe": (), "amps": ("of",), "volts": ("of",), "series": ("of",), "parallel": ("of",), "rule": ("press", "light", "is"),
                    "each": ("press", "light"), "stays_on": ("hold", "of"), "meter": ("mode",), "asks": ()}
# Clackety tasks (js/clackety-course.js, part 1): the key each check type cannot do without
CLACK_CHECK_TYPES = {"did": "press", "title": "not", "own_words": "sprite", "sprite": "name", "setting": "key", "backdrop": "is", "names": "names", "uses": "blocks", "runs": "runs"}
# Command Prompt tasks (js/cmd-course.js and js/cmd-run.js)
CMD_CHECK_TYPES = {"typed", "cwd", "exists", "gone", "file_is", "file_has", "file_lacks", "attr", "output_has", "output_lacks", "var", "code_has", "code_lacks", "runs"}
# Linux tasks (js/linux-mark.js): what each check type cannot do without
LINUX_CHECK_TYPES = {"typed": ("pattern",), "cwd": ("path",), "exists": ("path",), "gone": ("path",), "file_is": ("path", "text"), "file_has": ("path", "text"), "file_lacks": ("path", "text"), "same_as": ("path", "to"),
                     "output_has": ("text",), "output_lacks": ("text",), "mode": ("path",), "owner": ("path",), "member": ("user", "group"), "link": ("path", "to"), "archive_has": ("path", "text"), "archive_lacks": ("path", "text"),
                     "var": ("name",), "alias": ("name",), "process": ("name",), "no_process": ("name",), "service": ("name",), "installed": ("name",), "cron": ("pattern",), "host": ("is",), "code_has": ("pattern",), "code_lacks": ("pattern",),
                     "exit": (), "runs": ("command", "checks")}
# Artificial Intelligence tasks (js/ai-run.js, mark): what each check type cannot do without
AI_CHECK_TYPES = {"prompt_has": ("pattern",), "prompt_lacks": ("pattern",), "prompt_part": ("parts",), "reply_kind": ("part",), "reply_has": ("text",),
                  "turns": ("min",), "used": ("act",), "rules": ("tests",), "accuracy": ("min",), "temp": (), "wrote": ("min",), "flagged": ("all",),
                  "sorted": (), "answer_has": ("pattern",), "own_words": ("max",), "code_has": ("pattern",), "code_lacks": ("pattern",), "output_has": ()}
# Windows 11 tasks (js/win-run.js, mark): the key each check type cannot do without
WIN_CHECK_TYPES = {"file": "path", "gone": "path", "in_bin": "name", "count": "path", "window": "app", "closed": "app", "is": "what", "did": "act"}
LOGIC_CHECK_TYPES = {"joined", "output", "gates", "given"}
# Flowchart tasks (js/flowchart-course.js, mark): complete (START, STOP and every arrow), symbols (each step in the right symbol), path (everyday: the same steps
# in the same order as the answer, for every case), output (programs: at least 3 test inputs), decision, loop and most.
FLOW_CHECK_TYPES = {"complete", "symbols", "path", "output", "decision", "loop", "no_loop", "most"}
LOGIC_EXPR = re.compile(r"[A-Z()\s]+")
# Access Basic tasks: what each check looks at is listed above runCheck() in js/access-course.js
BASE_CHECK_TYPES = {"records", "record", "unchanged", "complete", "current", "sorted", "filtered", "open", "saved", "object_saved", "enabled", "field", "fields", "primary_key",
                    "query_fields", "query_records", "query_sorted", "query_saved", "query_view",
                    "form_fields", "form_saved", "form_title", "form_labels", "form_layout", "form_size", "form_view",
                    "report_of", "report_fields", "report_saved", "report_title", "report_labels", "report_group", "report_sorted", "report_total", "report_size", "report_fits", "report_page", "report_view", "report_pdf", "relationship", "query_tables", "fields_exact"}
BASE_MORE_CHECKS = {"format", "query_calc", "query_format", "report_text", "report_calc", "report_align", "report_decimals", "report_layout", "report_format", "label_size", "label_lines", "label_look", "label_fits", "form_control", "form_font", "form_gap"}   # Access Intermediate only: js/access-igcse.js
BASE_MORE_CHECKS |= {"field_mask", "query_same", "query_kind", "query_prompts", "query_source", "report_group_calc", "report_says", "exported", "form_sub", "form_calc", "form_button", "form_note", "form_mark", "menu",
                     "design_tables", "design_fields", "design_link", "design_links", "design_key", "design_type", "design_size", "design_check", "design_normal"}   # Access Advanced only: js/access-advanced.js and js/access-design.js
BASE_MORE_CHECKS |= {"x_at", "x_data", "x_same", "x_text", "x_did", "x_ans", "x_try", "x_fits", "x_form", "x_call", "x_file", "x_right"}   # Access Expert only: js/access-expert.js
BASE_CHECK_TYPES |= BASE_MORE_CHECKS
BASE_TYPES = {"text": "Short Text", "long": "Long Text", "number": "Number", "money": "Currency", "date": "Date/Time", "yesno": "Yes/No", "auto": "AutoNumber"}
BASE_FORMATS = {"number": ["", "Fixed", "Standard"], "money": ["", "Currency", "Fixed", "Standard"], "date": ["", "Long Date", "Medium Date"]}   # the same as FORMATS in js/access-course.js
BASIC_CHECK_TYPES = {"valid", "output_has", "output_lacks", "order", "output_lines", "line", "no_line", "typed", "code_has", "code_lacks", "again",
                     "at", "colour", "notes", "lasts", "picture", "drawn", "endless"}   # listed at the top of js/basic-course.js
# C++ tasks (js/cpp-course.js): as in Python, without the turtle checks and "call" (a function is tested through what the program prints)
CPP_CHECK_TYPES = {"output_lines", "output_has", "output_lacks", "code_has", "code_lacks", "file_has"}
PC_CHECK_TYPES_BY_LANG = {"cpp": CPP_CHECK_TYPES, "data": set(DATA_CHECK_TYPES), "ai": set(AI_CHECK_TYPES), "cmd": CMD_CHECK_TYPES, "linux": set(LINUX_CHECK_TYPES), "win": set(WIN_CHECK_TYPES), "cad": CAD_CHECK_TYPES, "elec": set(ELEC_CHECK_TYPES), "clack": set(CLACK_CHECK_TYPES), "basic": BASIC_CHECK_TYPES, "database": BASE_CHECK_TYPES, "logic": LOGIC_CHECK_TYPES, "flow": FLOW_CHECK_TYPES, "md": MD_CHECK_TYPES, "html": HTML_CHECK_TYPES, "logo": LOGO_CHECK_TYPES, "js": JS_CHECK_TYPES, "php": PHP_CHECK_TYPES, "sheet": SHEET_CHECK_TYPES, "sql": SQL_CHECK_TYPES, "word": WORD_CHECK_TYPES | WORD_MORE_CHECKS | WORD_MERGE_CHECKS | WORD_EXPERT_CHECKS, "slides": SLIDE_CHECK_TYPES}
PC_TASK_NOUN = {"data": "code", "clack": "project", "ai": "work", "cmd": "work", "linux": "work", "win": "work", "cad": "design", "elec": "circuit", "html": "page", "md": "page", "php": "page", "logo": "drawing", "js": "code", "sheet": "sheet", "sql": "query", "word": "page", "slides": "slides", "database": "database", "logic": "circuit", "flow": "flowchart"}
PC_LANG_LABEL = {"cpp": "C++", "html": "HTML", "md": "Markdown", "logo": "Logo", "js": "JavaScript", "php": "PHP", "sql": "SQL", "basic": "BASIC", "cmd": "Command Prompt", "linux": "Terminal", "ai": "Prompt"}   # the label over the code when pseudocode sits beside it   # "Submit checks that your page / drawing / program:"
PC_TEST_KINDS = ("normal", "abnormal", "extreme", "boundary")   # the four kinds of test data in the IGCSE syllabus
PC_CODE_ONLY_CHECKS = {"code_has", "code_lacks"}                 # the only checks allowed beside "tests": they look at the code, not at a run


def pc_doc_ok(doc):
    """True if a Word Basic page has a list of paragraphs, each a string or {"t": text, "lock": true}."""
    paras = doc.get("paras") if isinstance(doc, dict) else None
    return bool(paras) and isinstance(paras, list) and all(isinstance(p, str) or isinstance(p, dict) and isinstance(p.get("t"), str) for p in paras)


def acc_calc_names(step):
    """The calculated fields of an Access Intermediate step: those that are there, and those that the learner makes."""
    grids = [c for q in step["base"].get("queries", []) for c in q.get("grid", [])]
    return [c[0] for c in grids if len(c) > 1 and "calc" in c[1]] + [c["field"] for c in step.get("checks", []) if c["type"] == "query_calc"]


def acc_base_problem(base):
    """What is wrong with the database of an Access Basic step, or "" (see the content format at the top of js/access-course.js)."""
    tables = base.get("tables") if isinstance(base, dict) else None
    if isinstance(base, dict) and (base.get("adv") or base.get("board") or base.get("lab")):   # Access Advanced: scripts/test_access_tasks.js runs every task, so only the shape of the tables is looked at here
        wrong = next((t["name"] for t in tables if any(f[1] not in BASE_TYPES for f in t["fields"]) or any(len(r) != len(t["fields"]) for r in t.get("rows", []))), "")
        return f"the table {wrong} has a wrong type, or a row with too few values" if wrong else ""
    if not isinstance(tables, list) or not tables and not base.get("create"):
        return '"base" needs "tables": a list of tables (empty only with "create")'
    names = [x["name"] for x in tables] + [x["name"] for kind in ("queries", "forms", "reports") for x in base.get(kind, [])]
    if len({n.lower() for n in names}) != len(names):
        return "two objects have the same name"
    for t in tables:
        fields = [f[0] for f in t.get("fields", [])]
        if not fields or any(f[1] not in BASE_TYPES for f in t["fields"]):
            return f'the table {t["name"]} needs "fields" like ["Age", "number"] with a type from {", ".join(sorted(BASE_TYPES))}'
        for f in t["fields"]:
            x = f[2] if len(f) > 2 else {}
            if set(x) - ({"size", "format", "desc", "required", "default", "rule", "message", "list", "only"} | ({"decimals", "control"} if base.get("formats") else set())) or not base.get("formats") and x.get("format", "") not in BASE_FORMATS.get(f[1], [""]) or "size" in x and not (f[1] == "text" and x["size"] in range(1, 256) or f[1] == "number" and x["size"] in ("Long Integer", "Double")):
                return f'the field {f[0]} of {t["name"]} has a size or a format that its data type does not have'
            if x.get("list") and f[1] != "text" or x.get("only") and not x.get("list") or f[1] == "auto" and set(x) & {"required", "default", "rule", "list"}:
                return f'the field {f[0]} of {t["name"]} has a list, a rule or a default value that does not fit its data type'
        if any(len(r) != len(fields) for r in t.get("rows", [])):
            return f'every row of {t["name"]} needs {len(fields)} values'
    for x in [x for kind in ("queries", "forms", "reports") for x in base.get(kind, [])]:
        of = next((q["of"] for q in base.get("queries", []) if base.get("query") and base.get("report") and x in base.get("reports", []) and q["name"] == x.get("of")), x.get("of"))   # a report can have a query as its record source
        ofs = of if isinstance(of, list) and base.get("relate") else [of]   # a query on two tables has a list of tables
        if any(o not in [t["name"] for t in tables] for o in ofs):
            return f'{x["name"]} needs "of": the name of a table'
        names_of = [f[0] for t in tables if t["name"] in ofs for f in t["fields"]]
        names_of += [c[0] for q in base.get("queries", []) if base.get("calc") and x["name"] == q["name"] or q["name"] == x.get("of") for c in q.get("grid", []) if len(c) > 1 and "calc" in c[1]]   # calculated fields (Access Intermediate)
        plus = bool(base.get("reportMore") or base.get("labels"))
        cols = [c if isinstance(c, list) else [c] for c in x.get("columns", [])]   # a report that can be changed ("report": true)
        if x in base.get("reports", []) and (set(x) - ({"name", "of", "title", "columns", "group", "sort", "totals", "landscape", "view", "unsaved"} | ({"layout", "header", "pageHeader", "pageFooter", "footer", "labels"} if plus else set()) if base.get("report") else {"name", "of", "title", "fields", "where"}) or any(c[0] not in names_of or set(c[1] if len(c) > 1 else {}) - ({"label", "width"} | ({"align", "format", "decimals"} if plus else set())) for c in cols)
                                             or any(n not in names_of for n in [s[0] for s in x.get("sort", []) + x.get("totals", [])] + [x.get("group")] * ("group" in x)) or any(s[1] not in ("Sum", "Count Records") for s in x.get("totals", []))):
            return f'the report {x["name"]} has a setting that js/access-course.js does not know, or a field that {x["of"]} does not have'
        if x in base.get("queries", []) and (bool(base.get("query")) != ("grid" in x) or any(c[0] not in names_of or set(c[1] if len(c) > 1 else {}) - ({"sort", "show", "criteria", "or", "table"} | ({"calc", "format", "decimals"} if base.get("calc") else set())) for c in x.get("grid", []))):
            return f'the query {x["name"]} needs "grid" (with "query": true) or "fields", and only fields of {x["of"]}'
        boxes = [b if isinstance(b, list) else [b] for b in x.get("boxes", [])]   # a form that can be changed ("form": true)
        if x in base.get("forms", []) and (set(x) - ({"name", "of", "title", "layout", "boxes", "view", "unsaved"} | ({"style"} if base.get("formMore") else set()) if base.get("form") else {"name", "of", "title", "fields", "where"}) or x.get("layout", "columnar") not in ("columnar", "tabular") or any(b[0] not in names_of or set(b[1] if len(b) > 1 else {}) - ({"label", "width"} | ({"control", "list"} if base.get("formMore") else set())) for b in boxes)):
            return f'the form {x["name"]} has a setting that js/access-course.js does not know, or a field that {x["of"]} does not have'
    if any(set(x) != {"name", "text"} for x in base.get("import", [])):
        return 'each file in "import" needs a "name" and its "text"'
    if any(len(x) not in (4, 5) or any(f not in [y[0] for t in tables if t["name"] == n for y in t["fields"]] for n, f in (x[:2], x[2:4])) for x in base.get("relations", [])):
        return 'each of "relations" needs a table, its field, the other table and its field, such as ["Animals", "AnimalID", "Visits", "AnimalID", true]'
    if any(n not in names + ["Relationships"] * bool(base.get("relate")) for n in ([base["open"]] if isinstance(base.get("open"), str) else base.get("open", [])) if n):
        return f'"open" names an object that is not there: {base["open"]}'
    return ""


def ppt_lines(box):
    """The lines of one box of a slide: [{"t": text, "m": [[length, look]...], "f": line format}]. A line in the content is text, or {"t", "look" or "m", "f"}."""
    out = []
    for x in box if isinstance(box, list) else [box]:
        if isinstance(x, dict):
            out.append({"t": x["t"], "m": [[len(x["t"]), x["look"]]] if x.get("look") else x.get("m", []), "f": x.get("f", "")})
        else:
            out += [{"t": t, "m": [], "f": ""} for t in str(x).split("\n")]
    return out


def ppt_deck_problem(deck):
    """What is wrong with the slides of a PowerPoint Basic step, or "" (see the content format at the top of js/powerpoint-course.js)."""
    slides = deck.get("slides") if isinstance(deck, dict) else None
    if not (isinstance(slides, list) and slides):
        return '"deck" needs "slides": a list of slides'
    # PowerPoint Advanced: js/powerpoint-advanced.js knows the settings in "ad" and its own kinds of object, and scripts/test_powerpoint_tasks.js tests them
    slides = [{**{k: v for k, v in s.items() if k != "ad"}, "pics": [{k: v for k, v in p.items() if k != "ad"} for p in s.get("pics", []) if p.get("pic") not in PPT_ADV_PICS]} for s in slides]
    if not PPT_MASTER.fullmatch(deck.get("master", "")):
        return f'the "master" is not as js/powerpoint-igcse.js writes it: {deck["master"]}'
    u, a = deck.get("setup", {}), deck.get("paper", {})   # PowerPoint for IGCSE ICT, Section 7
    if set(u) - {"t", "lp", "man"} or u.get("t", "speaker") not in ("speaker", "window", "kiosk") or set(a) - {"l", "o", "r", "hd"} or a.get("l", "full") not in ("full", "notes", "h2", "h3", "h4", "h6") or a.get("o", "p") not in ("p", "l"):
        return f'"setup" or "paper" is not as js/powerpoint-igcse.js says: {u} {a}'
    for f in deck.get("sheets", []):   # PowerPoint for IGCSE ICT, Section 4: data files
        if set(f) != {"name", "rows"} or not re.fullmatch(r"[a-z0-9-]+\.csv", f["name"]) or not 2 <= len(f["rows"]) <= 10 or not 2 <= len(f["rows"][0]) <= 8 or any(len(r) != len(f["rows"][0]) or any(not isinstance(c, str) or "," in c for c in r) for r in f["rows"]):
            return f'a data file needs a "name" that ends in .csv, and 2 to 10 "rows" of 2 to 8 words or numbers as text, with no commas: {f}'
    for n, s in enumerate(slides, 1):
        if s.get("layout") not in PPT_LAYOUTS:
            return f'slide {n} needs a "layout" from {", ".join(PPT_LAYOUTS)}'
        if not PPT_SKIN.fullmatch(s.get("skin", "")) or s.get("skin", "") != s.get("skin", "").strip():
            return f'slide {n} has a skin that js/powerpoint-course.js does not know: {s["skin"]}'
        anims = [*s.get("mov", {}).get("box", {}).values(), *(p["an"] for p in s.get("pics", []) if "an" in p and p["an"].get("k") != "play")]   # Section 8
        mov = s.get("mov", {})
        if set(mov) - {"tr", "du", "to", "box", "af", "nc"} or not 0 <= mov.get("af", 1) <= 3600 or mov.get("nc", True) is not True or mov.get("tr", "fade") not in PPT_TRANS or not 0.1 <= mov.get("du", 1) <= 59 or mov.get("to") and mov["to"] not in PPT_TRANS[mov["tr"]] or set(mov.get("box", {})) - set(PPT_LAYOUTS[s["layout"]]) \
                or any(set(a) - {"k", "n", "to", "by"} or a.get("k") not in PPT_ANIMS or a.get("n", 0) < 1 or a.get("to") and a["to"] not in PPT_ANIMS[a["k"]] for a in anims):
            return f"slide {n} has a transition or an animation that js/powerpoint-course.js does not know: {mov} {anims}"
        s = {**s, "pics": [{k: v for k, v in p.items() if k != "an"} for p in s.get("pics", [])]}
        if not isinstance(s.get("notes", ""), str) or not isinstance(s.get("footer", ""), str) or s.get("number", True) is not True or len(s.get("notes", "")) > 1500 or len(s.get("footer", "")) > 60:   # Section 9
            return f'slide {n}: "notes" and "footer" are text, and "number" is true or left out'
        if s.get("hidden", True) is not True or any("st" in p and (PPT_MEDIA.get(p.get("pic"), ("", ""))[1] not in ("video", "audio") or p["st"] not in ("auto", "click")) or "hs" in p and (PPT_MEDIA.get(p.get("pic"), ("", ""))[1] != "audio" or p["hs"] is not True) for p in s["pics"]):
            return f'slide {n}: "hidden" is true or left out, "st" of a video or a sound is auto or click, and "hs" of a sound is true'
        s = {k: v for k, v in s.items() if k not in ("notes", "number", "footer", "hidden")}
        if set(s) - {"layout", "lock", "skin", "pics", "mov", *PPT_LAYOUTS[s["layout"]]}:
            return f'slide {n} has a box that its layout does not have: {", ".join(sorted(set(s) - {"layout", "lock", "skin", "pics", *PPT_LAYOUTS[s["layout"]]}))}'
        for p in (p for p in s.get("pics", []) if "shape" in p):   # Section 6
            if p["shape"] not in PPT_SHAPES | PPT_MORE_SHAPES or not {"x", "y", "w"} <= set(p) or p["shape"] != "text" and "h" not in p or set(p) - {"shape", "id", "x", "y", "w", "h", "text", "fill", "line", "wt", "ts", "tc", "b", "grp"} - PPT_MORE_KEYS \
                    or any(p.get(k, "") and p[k] not in PPT_PAINTS for k in ("fill", "line", "tc")) or p.get("wt", 3) not in (0.5, 1, 1.5, 2.25, 3, 4.5, 6) or p.get("ts", 18) not in (10, 12, 14, 16, 18, 20, 24, 28, 32, 36, 40, 44, 48, 54, 60):
                return f"slide {n} has a shape that js/powerpoint-course.js does not know: {p}"
        for p in (p for p in s.get("pics", []) if "table" in p):   # Section 7
            t = p["table"]
            if not t or not 1 <= len(t) <= 7 or not 1 <= len(t[0]) <= 5 or any(len(r) != len(t[0]) or any(not isinstance(c, str) for c in r) for r in t) or not {"id", "x", "y", "w"} <= set(p) or set(p) - {"table", "id", "x", "y", "w", "rh", "st", "hr", "al", "ts", "box", "alt", "sh", "va"} \
                    or any(len(p[k]) != len(t) or any(len(r) != len(t[0]) or any(x and x not in ok for x in r) for r in p[k]) for k, ok in (("sh", PPT_PAINTS), ("va", "mb")) if k in p) \
                    or p.get("st", "medium") not in PPT_TSTYLES or not re.fullmatch(r"[lcr]{%d}" % len(t[0]), p.get("al", "l" * len(t[0]))) or p.get("ts", 18) not in (10, 12, 14, 16, 18, 20, 24, 28, 32, 36, 40):
                return f"slide {n} has a table that js/powerpoint-course.js does not know: {p}"
        for p in (p for p in s.get("pics", []) if "chart" in p):
            t = p.get("data")
            if p["chart"] not in PPT_CHARTS | PPT_MORE_CHARTS or not t or not 2 <= len(t) <= 7 or not 2 <= len(t[0]) <= 4 or any(len(r) != len(t[0]) or any(not isinstance(c, str) for c in r) for r in t) or not {"id", "x", "y", "w", "h"} <= set(p) \
                    or set(p) - {"chart", "id", "x", "y", "w", "h", "data", "title", "lab", "leg", "alt", "deco", "box", "grp"} - PPT_CHART_MORE_KEYS or p.get("lab", "") not in ("", "value", "percent") or p.get("lab") == "percent" and p["chart"] != "pie" or p["w"] < 6 or p["h"] < 5:
                return f"slide {n} has a chart that js/powerpoint-course.js does not know: {p}"
            if p.get("lp", "in") not in {"pie": ("in", "ctr", "fit"), "stack": ("in",), "sbar": ("in",)}.get(p["chart"], ("in", "ctr")) or p.get("lg", "r") not in ("r", "t") or (p.keys() & {"lc", "ex"}) and p["chart"] != "pie" \
                    or "lc" in p and p.get("lab", "") != {"n": "", "nv": "value", "np": "percent", "vp": "percent", "nvp": "percent"}.get(p["lc"]) or "ex" in p and (len(p["ex"]) != len(t) - 1 or not any(p["ex"]) or any(not isinstance(v, int) or not 0 <= v <= 100 for v in p["ex"])):
                return f"slide {n} has a chart with labels, a legend or a sector that js/powerpoint-igcse.js does not know: {p}"
        if any(p.get("pic") not in PPT_PICS | PPT_MEDIA or not {"x", "y", "w", "h"} <= set(p) or set(p) - {"pic", "x", "y", "w", "h", "crop", "alt", "deco", "box", "grp", "lk", "st", "hs", "ln"} for p in s.get("pics", []) if "shape" not in p and "table" not in p and "chart" not in p):
            return f'slide {n} has a picture that needs a "pic" from {", ".join(PPT_PICS)}, and "x", "y", "w" and "h" in cm'
        for ln in [p["ln"] for p in s.get("pics", []) if "ln" in p] + re.findall(r"\bln:([^\s\"]+)", json.dumps([s.get(b, "") for b in PPT_LAYOUTS[s["layout"]]])):
            if not re.fullmatch(PPT_LINK, ln):
                return f"slide {n} has a link that js/powerpoint-igcse.js does not know: {ln}"
        for line in (x for b in PPT_LAYOUTS[s["layout"]] for x in ppt_lines(s.get(b, ""))):   # the formats of Section 3
            looks = [look for _, look in line["m"]]
            if any(not PPT_LOOK.fullmatch(w) for look in looks for w in look.split()) or any(not PPT_LINE.fullmatch(w) for w in line["f"].split()):
                return f'slide {n} has a format that js/powerpoint-course.js does not know: {looks} {line["f"]}'
            if line["m"] and sum(k for k, _ in line["m"]) != len(line["t"]):
                return f'slide {n}: the parts in "m" are not as long as the line "{line["t"]}"'
    return ""


def ppt_file_problem(f):
    """What is wrong with a file to import (PowerPoint for IGCSE ICT, see the top of js/powerpoint-igcse.js), or ""."""
    rows = [("", x) for x in f["text"].split("\n")] if isinstance(f.get("text"), str) else f.get("paras") or []
    if set(f) - {"name", "text", "paras", "look"} or not re.fullmatch(r"[a-z0-9-]+\.(txt|rtf)", f.get("name", "")) or ("paras" in f) != f["name"].endswith(".rtf") or not rows:
        return f'a file needs a "name" that ends in .txt with "text", or in .rtf with "paras": {f.get("name")}'
    if any(len(r) != 2 or r[0] not in ("", "Normal", "Heading 1", "Heading 2", "Heading 3") for r in rows) or not all(PPT_LOOK.fullmatch(w) for w in f.get("look", "").split()):
        return f'{f["name"]} has a style or a look that js/powerpoint-igcse.js does not know'
    if "text" in f and any(not re.fullmatch(r"\t{0,3}[^\t\s][^\t]*", x) for _, x in rows):
        return f'{f["name"]}: a line needs 0 to 3 tabs and then words (no empty lines, and no spaces in front)'
    return ""


def ppt_file_html(f):
    """The words of a text file with its tabs or its style names, as fileHtml() in js/powerpoint-igcse.js."""
    if not f:
        return ""
    tab = '<span class="ppt-file-tab"><span class="visually-hidden">Tab </span><span aria-hidden="true">\u2192</span></span>'
    rows = [(f'<span class="ppt-file-style">{esc(style)}</span>', words) for style, words in f["paras"]] if "paras" in f else [(tab * (len(x) - len(x.lstrip("\t"))), x.lstrip("\t")) for x in f["text"].split("\n")]
    empty = '<em class="ppt-file-empty">(empty line)</em>'
    return (f'<div class="ppt-file"><p class="ppt-file-name">{esc(f["name"])}</p><ul>' + "".join(f"<li>{mark}<span>{esc(words) if words else empty}</span></li>" for mark, words in rows) + "</ul></div>\n")


def load_pycourse(slug, folder=None):
    """The outline of one course (slug is its folder under content/) from course.json, with each written section's lessons
    from its own JSON file (folder: read it from somewhere else, for tests). Stops the build with a clear message if a step or check is not one the course script understands."""
    folder = folder or ROOT / "content" / slug
    listing = folder / "course.json"
    if not listing.exists():
        return {}
    course = json.loads(listing.read_text(encoding="utf-8"))
    course.update(PC_COURSE_SETUP[slug], slug=slug)
    for section in course["sections"]:
        section["course"] = course
        section["lessons"] = []
        if section.get("file"):
            data = json.loads((folder / section["file"]).read_text(encoding="utf-8"))
            section["lessons"] = data["lessons"]
        for lesson in section["lessons"]:
            lesson["lang"] = course["lang"]   # pc_step_html words code tasks for a program or for a web page
            for step in lesson["steps"]:   # Excel Basic: "practice": true on a step shows the section's practice file links there
                if step.get("practice"):   # true: the first set of files; 2: the second one ("more" in course.json, Excel Advanced Section 9)
                    sets = pc_practice_sets(section)
                    if not 0 < int(step["practice"]) <= len(sets):
                        sys.exit(f"{slug} {lesson['id']}: a step has \"practice\": {json.dumps(step['practice'])} but section {section['number']} has {len(sets)} sets of \"practice\" files")
                    one = {k: v for k, v in sets[int(step["practice"]) - 1].items() if k != "more"}
                    for name in (*([one["file"]] if one.get("file") else []), one["answer"], *pc_data_files(one), *([one["answer2"]] if one.get("answer2") else [])):
                        if not (ROOT / "files" / name).exists():
                            sys.exit(f"{slug} section {section['number']}: files/{name} does not exist")
                    step["practice"] = one
            for n, step in enumerate(lesson["steps"], 1):
                where = f"{slug} {lesson['id']} step {n}"
                if step.get("type") not in PC_STEP_TYPES:
                    sys.exit(f"{where}: unknown step type {step.get('type')!r}")
                if step["type"] == "quiz" and not (0 <= step["answer"] < len(step["options"]) and len(step["options"]) in (2, 4)):
                    sys.exit(f"{where}: a quiz needs 4 options (or True/False) and an answer number inside them")
                if step["type"] == "trace":
                    cols, rows = step.get("columns"), step.get("rows")
                    if not (isinstance(cols, list) and cols and isinstance(rows, list) and rows and
                            all(isinstance(r, list) and len(r) == len(cols) and all(c is None or isinstance(c, str) for c in r) for r in rows)):
                        sys.exit(f"{where}: a trace step needs columns and rows, each row one string (or null) per column")
                    if not 0 <= step.get("given", 0) < len(rows):
                        sys.exit(f"{where}: \"given\" must leave at least one row to fill in")
                if step["type"] == "fill" and "[[" not in "".join(step["code"]):
                    sys.exit(f"{where}: a fill step needs at least one [[gap]] in its code")
                allowed = PC_CHECK_TYPES_BY_LANG.get(course["lang"], PC_CHECK_TYPES)
                for check in step.get("checks", []):
                    if check.get("type") not in allowed:
                        sys.exit(f"{where}: unknown check type {check.get('type')!r}")
                    if course["lang"] == "elec":   # its checks have their own rules (ELEC_CHECK_TYPES, below): "on" and "part" mean something else here
                        continue
                    if course["lang"] in ("html", "md", "logo", "js", "php", "sheet", "sql", "word", "slides", "database", "basic", "cmd", "linux", "win", "ai", "data", "cpp") and not (check.get("label") and check.get("fail")):
                        sys.exit(f"{where}: each check needs a label and a fail message")
                    if check["type"] in ("shape", "shapes", "row", "group") and course["lang"] == "slides" and not (check.get("slide") and check.get("of") is not None and set(check) - {"type", "label", "fail", "slide", "of", "is", "min", "max", "how", "gaps", "order"} <= PPT_SHAPE_KEYS):
                        sys.exit(f"{where}: a {check['type']} check needs \"slide\", \"of\" and some of {', '.join(sorted(PPT_SHAPE_KEYS))}")
                    if check["type"] == "table" and course["lang"] == "slides" and not (check.get("slide") and set(check) - {"type", "label", "fail", "slide"} <= PPT_TABLE_KEYS):
                        sys.exit(f"{where}: a table check needs \"slide\" and some of {', '.join(sorted(PPT_TABLE_KEYS))}")
                    if course["lang"] == "slides" and check["type"] in PPT_MOVE_KEYS and (set(check) - {"type", "label", "fail", "slide"} - PPT_MOVE_KEYS[check["type"]] or check["type"] != "transition" and not check.get("slide")):
                        sys.exit(f"{where}: a {check['type']} check has a key that js/powerpoint-course.js does not know, or no \"slide\"")
                    if course["lang"] == "slides" and check["type"] in PPT_END_KEYS and (set(check) - {"type", "label", "fail", "slide"} - PPT_END_KEYS[check["type"]] or check["type"] in ("notes", "reading") and not check.get("slide")):
                        sys.exit(f"{where}: a {check['type']} check has a key that js/powerpoint-course.js does not know, or no \"slide\"")
                    if check["type"] in ("master", "follows", "room") and course["lang"] == "slides" and (set(check) - {"type", "label", "fail", "want" if check["type"] == "master" else "slides" if check["type"] == "follows" else "type"} or check["type"] == "master" and not (check.get("want") and PPT_MASTER.fullmatch(check["want"]))
                                                                                                or slug not in ("powerpoint-igcse", "powerpoint-advanced", "powerpoint-expert") or "{got}" not in check["fail"]):
                        sys.exit(f"{where}: a {check['type']} check needs {{got}} in its fail message and a \"want\" as a master text, and only js/powerpoint-igcse.js knows it")
                    if check["type"] in PPT_MORE_CHECKS and course["lang"] == "slides" and (set(check) - {"type", "label", "fail", "slide"} - PPT_MORE_CHECKS[check["type"]] or check["type"] not in PPT_WHOLE_CHECKS and not check.get("slide") or check["type"] not in ("tidy", "cells", "plot", "hidden", "tested", "timing", "setup", "printout", "saynotes") and not check.get("of") and not check.get("words")
                                                                                             or slug not in ("powerpoint-igcse", "powerpoint-advanced", "powerpoint-expert") or "{got}" not in check["fail"]):
                        sys.exit(f"{where}: a {check['type']} check needs {{got}} in its fail message, \"slide\", \"of\" and only its own keys, and only js/powerpoint-igcse.js knows it")
                    if check["type"] == "chart" and course["lang"] == "slides" and not (check.get("slide") and set(check) - {"type", "label", "fail", "slide"} <= PPT_CHART_KEYS):
                        sys.exit(f"{where}: a chart check needs \"slide\" and some of {', '.join(sorted(PPT_CHART_KEYS))}")
                    if course["lang"] == "word":
                        if check["type"] in WORD_MORE_CHECKS and slug not in WORD_FLOW_COURSES or check["type"] in WORD_MERGE_CHECKS and slug not in ("word-advanced", "word-expert") or check["type"] in WORD_EXPERT_CHECKS and slug != "word-expert" or check["type"] in WORD_MORE_CHECKS | WORD_MERGE_CHECKS | WORD_EXPERT_CHECKS and "{got}" not in check["fail"]:
                            sys.exit(f"{where}: a {check['type']} check needs {{got}} in its fail message, and only js/word-igcse.js knows it")
                        if check["type"] == "text" and sum(k in check for k in ("is", "has", "lacks")) != 1:
                            sys.exit(f"{where}: a text check needs one of \"is\", \"has\" or \"lacks\"")
                        if check["type"] in ("paragraphs", "words") and not any(k in check for k in ("is", "min", "max")):
                            sys.exit(f"{where}: a {check['type']} check needs is, min or max")
                        if check["type"] == "saved" and not (step.get("doc") or {}).get("save"):
                            sys.exit(f"{where}: a saved check needs a doc with \"save\"")
                        if check["type"] == "format" and not (check.get("is") and set(check["is"]) <= WORD_FORMAT_KEYS):
                            sys.exit(f"{where}: a format check needs \"is\" with some of {', '.join(sorted(WORD_FORMAT_KEYS))}")
                        if check["type"] == "paragraph" and not (check.get("is") and set(check["is"]) <= WORD_PARA_KEYS):
                            sys.exit(f"{where}: a paragraph check needs \"is\" with some of {', '.join(sorted(WORD_PARA_KEYS))}")
                        if check["type"] == "style_look" and not (check.get("style") in WORD_STYLES and check.get("is") and set(check["is"]) <= WORD_FORMAT_KEYS):
                            sys.exit(f"{where}: a style_look check needs a \"style\" from {', '.join(sorted(WORD_STYLES))} and \"is\" with formats")
                        if check["type"] == "only" and check.get("key") not in WORD_FORMAT_KEYS:
                            sys.exit(f"{where}: an \"only\" check needs a \"key\" from {', '.join(sorted(WORD_FORMAT_KEYS))}")
                        if check["type"] in ("picture", "caption") and not (check.get("name") in WORD_PICS and set(check.get("is", {})) <= WORD_PIC_KEYS):
                            sys.exit(f"{where}: a {check['type']} check needs a \"name\" from {', '.join(sorted(WORD_PICS))}, and \"is\" with some of {', '.join(sorted(WORD_PIC_KEYS))}")
                        if check["type"] == "pictures" and not any(k in check for k in ("is", "min", "max")):
                            sys.exit(f"{where}: a pictures check needs is, min or max")
                        if check["type"] == "table" and not (check.get("is") and set(check["is"]) <= WORD_TABLE_KEYS):
                            sys.exit(f"{where}: a table check needs \"is\" with some of {', '.join(sorted(WORD_TABLE_KEYS))}")
                        if check["type"] == "page" and not (check.get("is") and set(check["is"]) <= WORD_PAGE_KEYS):
                            sys.exit(f"{where}: a page check needs \"is\" with some of {', '.join(sorted(WORD_PAGE_KEYS))}")
                        if check["type"] == "page_break" and not check.get("before") or check["type"] == "page_breaks" and "is" not in check:
                            sys.exit(f"{where}: a page_break check needs \"before\", and page_breaks needs \"is\"")
                        if check["type"] == "fonts" and not check.get("max"):
                            sys.exit(f"{where}: a fonts check needs \"max\"")
                        continue
                    if course["lang"] == "database":
                        if check["type"] in BASE_MORE_CHECKS or (step["base"].get("adv") or step["base"].get("lab")):   # scripts/test_access_tasks.js runs them on the start and on the solution
                            continue
                        if check["type"] == "records" and not any(k in check for k in ("is", "min", "max")) or check["type"] == "record" and not (check.get("find") and check.get("is")):
                            sys.exit(f"{where}: a records check needs is, min or max, and a record check needs \"find\" and \"is\"")
                        if check["type"] == "current" and not (check.get("n") or check.get("find")) or check["type"] in ("open", "saved", "object_saved") and not check.get("name"):
                            sys.exit(f"{where}: a current check needs \"n\" or \"find\", and open, saved and object_saved need \"name\"")
                        if check["type"] == "sorted" and not check.get("by") or check["type"] == "filtered" and not (check.get("where") or check.get("none")):
                            sys.exit(f"{where}: a sorted check needs \"by\", and a filtered check needs \"where\" or \"none\"")
                        if check["type"] == "saved" and not (step.get("base") or {}).get("save"):
                            sys.exit(f"{where}: a saved check needs a base with \"save\"")
                        if check["type"] == "relationship":
                            has = {(t["name"], f[0]) for t in step["base"]["tables"] for f in t["fields"]}
                            made = {c["name"] for c in step["checks"] if c["type"] == "object_saved"} if step["base"].get("create") else set()   # a table that the learner makes in this task
                            has |= {(c.get("table"), c["name"]) for c in step["checks"] if c["type"] == "field" and c.get("table") in made}
                            if not (step["base"].get("relate") and len(check.get("by", [])) == 2 and {(check.get("one"), check["by"][0]), (check.get("many"), check["by"][1])} <= has):
                                sys.exit(f"{where}: a relationship check needs a base with \"relate\", and \"one\", \"many\" and \"by\" with fields of these tables")
                            continue
                        if check["type"].startswith("query_"):
                            if not (step["base"].get("query") and {"query_tables": check.get("is"), "query_fields": check.get("is"), "query_records": "where" in check, "query_sorted": check.get("by"), "query_saved": check.get("name"), "query_view": check.get("is") in ("result", "design")}[check["type"]]):
                                sys.exit(f"{where}: a {check['type']} check needs a base with \"query\", and its own settings (see js/access-course.js)")
                            used = [n for w in ([check["where"]] if isinstance(check.get("where"), dict) else check.get("where", [])) for n in w] + [x[0] for x in check.get("by", [])] + (check["is"] if check["type"] == "query_fields" else [])
                            if any(n not in [f[0] for t in step["base"]["tables"] for f in t["fields"]] + acc_calc_names(step) for n in used):
                                sys.exit(f"{where}: a check names a field that is not there: {used}")
                            continue
                        if check["type"].startswith("form_"):
                            if not (step["base"].get("form") and {"form_fields": check.get("is"), "form_saved": check.get("name"), "form_title": check.get("is"), "form_labels": check.get("is"), "form_layout": check.get("is") in ("columnar", "tabular"), "form_size": check.get("fields"), "form_view": check.get("is") in ("form", "layout")}[check["type"]]):
                                sys.exit(f"{where}: a {check['type']} check needs a base with \"form\", and its own settings (see js/access-course.js)")
                            used = list(check["is"]) if check["type"] in ("form_fields", "form_labels") else check.get("fields", [])
                            if any(n not in [f[0] for t in step["base"]["tables"] for f in t["fields"]] + acc_calc_names(step) for n in used):
                                sys.exit(f"{where}: a check names a field that is not there: {used}")
                            continue
                        if check["type"].startswith("report_"):
                            if not (step["base"].get("report") and {"report_of": check.get("is"), "report_fields": check.get("is"), "report_saved": check.get("name"), "report_title": check.get("is"), "report_labels": check.get("is"), "report_group": "is" in check, "report_sorted": check.get("by"), "report_total": check.get("how") in ("Sum", "Count Records"),
                                                                    "report_size": check.get("fields"), "report_fits": True, "report_page": check.get("is") in ("portrait", "landscape"), "report_view": check.get("is") in ("report", "layout", "preview"), "report_pdf": check.get("name")}[check["type"]]):
                                sys.exit(f"{where}: a {check['type']} check needs a base with \"report\", and its own settings (see js/access-course.js)")
                            used = list(check["is"]) if check["type"] in ("report_fields", "report_labels") else [check["is"]] if check["type"] == "report_group" and check["is"] else check.get("fields", []) + [x[0] for x in check.get("by", [])] + [check.get("field")] * ("field" in check)
                            if any(n not in [f[0] for t in step["base"]["tables"] for f in t["fields"]] + acc_calc_names(step) for n in used):
                                sys.exit(f"{where}: a check names a field that is not there: {used}")
                            continue
                        if check["type"] in ("field", "primary_key") and not check.get("name") or check["type"] == "fields" and "is" not in check:
                            sys.exit(f"{where}: a field check and a primary_key check need \"name\", and a fields check needs \"is\"")
                        if check["type"] == "field" or step["base"].get("design") or step["base"].get("create"):   # the learner can make new fields
                            continue
                        for name in [n for k in ("find", "is", "where") if isinstance(check.get(k), dict) for n in check[k]] + [x[0] for x in check.get("by", [])]:
                            if not any(name == f[0] for t in step["base"]["tables"] for f in t["fields"]):
                                sys.exit(f"{where}: a check names a field that is not there: {name}")
                        continue
                    if course["lang"] == "slides":
                        if check["type"] == "text" and (sum(k in check for k in ("is", "has", "lacks")) != 1 or bool(check.get("slide")) != bool(check.get("box"))):
                            sys.exit(f"{where}: a text check needs one of \"is\", \"has\" or \"lacks\", and \"slide\" and \"box\" together")
                        if check["type"] == "lines" and not (check.get("slide") and check.get("box")) or check["type"] == "current" and not check.get("slide"):
                            sys.exit(f"{where}: a {check['type']} check needs \"slide\" (and \"box\" for lines)")
                        if check["type"] in ("slides", "lines") and not any(k in check for k in ("is", "min", "max")):
                            sys.exit(f"{where}: a {check['type']} check needs is, min or max")
                        if check["type"] == "saved" and not (step.get("deck") or {}).get("save"):
                            sys.exit(f"{where}: a saved check needs a deck with \"save\"")
                        if check["type"] == "background" and not check.get("is"):
                            sys.exit(f"{where}: a background check needs \"is\"")
                        continue
                    if course["lang"] == "sql":
                        if check["type"] == "uses" and not (check.get("word") or check.get("any")):
                            sys.exit(f"{where}: a \"uses\" check needs a word (such as WHERE or ORDER BY) or any: [words]")
                        if check["type"] == "columns_are" and not (isinstance(check.get("columns"), list) and check["columns"]):
                            sys.exit(f"{where}: a columns_are check needs \"columns\": [names]")
                        if check["type"] == "row_count" and not any(k in check for k in ("is", "min", "max")):
                            sys.exit(f"{where}: a row_count check needs is, min or max")
                        if check["type"] == "table_state" and not check.get("query"):
                            sys.exit(f"{where}: a table_state check needs a hidden \"query\" (such as SELECT * FROM games)")
                        if check["type"] == "refuses" and not (check.get("refuse") and check.get("allow")):
                            sys.exit(f"{where}: a refuses check needs \"refuse\" and \"allow\": lists of statements")
                        if check["type"] == "trigger_works" and not (check.get("tries") and all(t.get("do") and t.get("see") for t in check["tries"])):
                            sys.exit(f"{where}: a trigger_works check needs \"tries\": a list of {{do, see}}")
                        if check["type"] == "schema_has" and not check.get("table"):
                            sys.exit(f"{where}: a schema_has check needs \"table\"")
                        if check["type"] == "view_has" and not check.get("view"):
                            sys.exit(f"{where}: a view_has check needs \"view\"")
                        if check["type"] == "index_has" and not (check.get("table") and check.get("columns")):
                            sys.exit(f"{where}: an index_has check needs \"table\" and \"columns\"")
                    if course["lang"] == "php":   # PHP Basic, and the checks inside a "with" check
                        for c in [check, *check.get("checks", [])]:
                            need = PHP_CHECK_NEEDS.get(c.get("type"))
                            if need is None or need and not any(k in c for k in need) or c["type"] == "var" and not ("is" in c and c["name"].startswith("$")) or c["type"] == "call" and "expect" not in c:
                                sys.exit(f"{where}: a {c.get('type')!r} check is not one js/php-run.js knows, or it needs {' or '.join(need or ())}")
                    if course["lang"] == "js":
                        if check["type"] == "uses" and not (check.get("word") or check.get("any")):
                            sys.exit(f"{where}: a \"uses\" check needs a word (such as let or for) or any: [words]")
                        if check["type"] in ("dom_text", "dom_style", "dom_count", "dom_class", "click_then", "input_then") and not step.get("files"):
                            sys.exit(f"{where}: a {check['type']} check needs a page: give the step \"files\" (styles.css and script.js)")
                        if check["type"] == "dom_style" and not (check.get("selector") and check.get("prop") and ("is" in check) != ("contains" in check)):
                            sys.exit(f"{where}: a dom_style check needs a selector, a prop and one of is or contains")
                        if check["type"] in ("dom_text", "dom_count", "dom_class") and not check.get("selector"):
                            sys.exit(f"{where}: a {check['type']} check needs a selector")
                        if check["type"] == "click_then" and not check.get("click"):
                            sys.exit(f"{where}: a click_then check needs \"click\" (the selector of the thing to click)")
                        if check["type"] == "input_then" and not check.get("inputs"):
                            sys.exit(f"{where}: an input_then check needs inputs: [{{\"selector\": ..., \"value\": ...}}]")
                        if check["type"] in ("click_then", "input_then") and not (check.get("checks") and all(c.get("type") in JS_INNER_CHECKS for c in check["checks"])):
                            sys.exit(f"{where}: a {check['type']} check holds checks of these types: {', '.join(sorted(JS_INNER_CHECKS))}")
                    cell_re = (r"[A-Z]{1,2}[1-9]\d?(:[A-Z]{1,2}[1-9]\d?)?" if check["type"] in ("format", "cond_format", "validation", "values", "shown", "unlocked", "input_message", "no_formulas", "uses_table", "coloured", "calculated", "spills", "random", "each_once", "no_triangle", "scenario", "scenario_shown", "scenario_summary", "data_table") else r"[A-Z]{1,2}[1-9]\d?:[A-Z]{1,2}[1-9]\d?"
                               if check["type"] in ("sorted", "filtered") else r"[A-Z]{1,2}[1-9]\d?")
                    if check["type"] == "chart":
                        kinds = [check["kind"]] if isinstance(check.get("kind"), str) else check.get("kind", [])
                        if not set(kinds) <= SHEET_CHART_TYPES or ("range" in check and not re.fullmatch(r"[A-Z]{1,2}[1-9]\d?:[A-Z]{1,2}[1-9]\d?", str(check["range"]))):
                            sys.exit(f"{where}: a chart check's \"kind\" is one or more of {', '.join(sorted(SHEET_CHART_TYPES))}, and its \"range\" is like A1:B8")
                        if any(k in check and not isinstance(check[k], (bool, str)) for k in ("title", "x", "y")) or any(k in check and not isinstance(check[k], bool) for k in ("legend", "labels")):
                            sys.exit(f"{where}: a chart check's title, x and y are true or text; legend and labels are true or false")
                        if not (step.get("sheet") or {}).get("charts"):
                            sys.exit(f"{where}: a chart check needs a sheet with \"charts\": true")
                    elif check["type"] in VBA_CHECK_TYPES:
                        if not step.get("vba") or not (check.get("name") if check["type"] == "vba_whole" else check.get("re") or check.get("any")):
                            sys.exit(f"{where}: a VBA check needs a task with \"vba\", and \"name\" (vba_whole) or \"re\" / \"any\"")
                    elif course["lang"] == "sheet" and check["type"] in ("page", "layout", "readable", "printed"):
                        if not (step.get("sheet") or {}).get("page") or (check["type"] in ("page", "layout") and not check.get("is")) or (check["type"] == "printed" and check.get("mode") not in ("values", "formulas", "selection")):
                            sys.exit(f"{where}: a {check['type']} check needs a sheet with \"page\": true, \"is\" (page, layout) or \"mode\" (printed)")
                    elif course["lang"] == "sheet" and not all(re.fullmatch(cell_re, k) for k in (str(check.get("cell", "")).split(",") if check["type"] in ("scenario", "scenario_shown", "scenario_summary") else [str(check.get("cell", ""))])):   # the cells of a scenario can be apart: "B3,B7"
                        sys.exit(f"{where}: a sheet check needs \"cell\", such as B6 (capital letters; a format check can take a range such as A1:D1)")
                    if course["lang"] == "sheet" and check["type"] in SHEET_ADV_CHECKS and not (step.get("sheet") or {}).get("adv"):
                        sys.exit(f"{where}: a {check['type']} check needs a sheet with an \"adv\" list")
                    if check["type"] in ("values", "shown", "calculated") and not (isinstance(check.get("is"), list) and check["is"] and all(isinstance(row, list) for row in check["is"])):
                        sys.exit(f"{where}: a {check['type']} check needs \"is\": a list of rows of results")
                    if check.get("on") and course["lang"] != "linux" and not (check["on"] == 2 and ((step.get("sheet") or {}).get("other") or {}).get("edit")):
                        sys.exit(f"{where}: \"on\" is 2 (the second sheet), and the sheet needs \"other\" with \"edit\": true")
                    if check["type"] == "cond_format" and not (check.get("rule") in ("gt", "lt", "eq", "formula") and isinstance(check.get("value"), (int, float, str)) and str(check.get("value")) != ""
                                                                and check.get("style", "red") in ("red", "yellow", "green") and (step.get("sheet") or {}).get("cond")):
                        sys.exit(f"{where}: a cond_format check needs \"rule\" (gt, lt, eq or formula), a \"value\", \"style\" red, yellow or green if given, and a sheet with \"cond\": true")
                    if check["type"] == "validation" and not ((step.get("sheet") or {}).get("valid") and isinstance(check.get("is"), dict) and
                                                              (check["is"].get("type") == "list" and check["is"].get("items") or check["is"].get("type") in ("whole", "decimal") and check["is"].get("op") and "a" in check["is"])):
                        sys.exit(f"{where}: a validation check needs a sheet with \"valid\": true and \"is\" with type list and items, or type whole or decimal with op, a and b")
                    if check["type"] == "format" and not (isinstance(check.get("is"), dict) and check["is"] and set(check["is"]) <= SHEET_FORMAT_KEYS):
                        sys.exit(f"{where}: a format check needs \"is\" with some of {', '.join(sorted(SHEET_FORMAT_KEYS))}")
                    if course["lang"] != "ai" and check["type"] == "sorted" and not (re.fullmatch(r"[A-Z]", str(check.get("by", ""))) and check.get("order") in ("asc", "desc")):
                        sys.exit(f"{where}: a sorted check needs \"by\" (a column letter) and \"order\" (\"asc\" or \"desc\")")
                    if check["type"] == "filtered" and "where" in check and check["where"] != "all" and not all(
                            isinstance(w, dict) and re.fullmatch(r"[A-Z]", str(w.get("col", ""))) and (isinstance(w.get("in"), list) or w.get("op") in SHEET_FILTER_OPS and isinstance(w.get("value"), (int, float, str)))
                            for w in (check["where"] if isinstance(check["where"], list) else [check["where"]])):
                        sys.exit(f"{where}: a filtered check's \"where\" is \"all\", {{\"col\", \"in\": [values]}} or {{\"col\", \"op\", \"value\"}}")
                    if course["lang"] != "ai" and check["type"] in ("sorted", "filtered") and not (step.get("sheet") or {}).get("sort"):
                        sys.exit(f"{where}: a {check['type']} check needs a sheet with \"sort\": true")
                    if check["type"] == "absolute_ref" and not re.fullmatch(r"[A-Z]{1,2}[1-9]\d?", str(check.get("ref", ""))):
                        sys.exit(f"{where}: an absolute_ref check needs \"ref\", such as E1 (written without $ signs)")
                    if check["type"] == "value" and "is" not in check or check["type"] == "uses_function" and not check.get("name") or check["type"] == "text" and ("is" in check) == ("has" in check):
                        sys.exit(f"{where}: value needs \"is\", uses_function needs \"name\", text needs one of \"is\" or \"has\"")
                    if check["type"] == "output" and sum(k in check for k in ("lines", "has", "lacks")) > 1:
                        sys.exit(f"{where}: an \"output\" check takes one of lines, has or lacks")
                    if check["type"] == "reports" and not (check.get("name") and check.get("cases") and
                                                           all(isinstance(c, list) and len(c) == 2 and isinstance(c[0], list) for c in check["cases"])):
                        sys.exit(f"{where}: a \"reports\" check needs a name and cases like [[[5], 10], [[0], 0]]")
                    if check["type"] == "uses_loop" and any(str(k).upper() not in LOGO_LOOPS for k in ([check["kind"]] if isinstance(check.get("kind"), str) else check.get("kind", []))):
                        sys.exit(f"{where}: uses_loop \"kind\" must be one or more of {', '.join(sorted(LOGO_LOOPS))}")
                    if check["type"] == "with_input":
                        if not check.get("checks") or not (check.get("inputs") or check.get("keys")):
                            sys.exit(f"{where}: a with_input check needs inputs or keys, and checks to run")
                        if any(c.get("type") not in LOGO_CHECK_TYPES - {"with_input"} for c in check["checks"]):
                            sys.exit(f"{where}: a with_input check holds checks of the usual types (not another with_input)")
                    if check["type"] in ("has", "count", "attr") and course["lang"] not in ("cmd", "linux", "win") and not check.get("selector"):
                        sys.exit(f"{where}: a \"{check['type']}\" check needs a CSS selector")
                    if check["type"] == "count" and course["lang"] != "win" and check.get("min") is None and check.get("max") is None:
                        sys.exit(f"{where}: a \"count\" check needs min, max or both")
                    if course["lang"] != "cmd" and check["type"] == "attr" and not check.get("name"):
                        sys.exit(f"{where}: an \"attr\" check needs the attribute's name")
                    if check["type"] == "css_rule" and not (check.get("selector") and check.get("prop")) or check["type"] == "css_rule" and "value" in check and "contains" in check:
                        sys.exit(f"{where}: a \"css_rule\" check needs a selector and a prop, and at most one of value or contains")
                    if check["type"] == "hover_rule" and not (check.get("selector") and check.get("prop") and ":" not in check["selector"]):
                        sys.exit(f"{where}: a \"hover_rule\" check needs a selector (without :hover) and a prop")
                    if check["type"] == "meta" and not (check.get("name") or check.get("charset")):
                        sys.exit(f"{where}: a \"meta\" check needs a name (such as description) or charset: true")
                    if check["type"] == "at_width" and not (isinstance(check.get("width"), int) and 200 <= check["width"] <= 2000):
                        sys.exit(f"{where}: an \"at_width\" check needs a width in px, from 200 to 2000")
                    for key in ("file", "page"):   # HTML Course 2: a check on one of the task's other files
                        if check.get(key) and check[key] != "index.html" and check[key] not in step.get("files", {}):
                            sys.exit(f"{where}: {key} {check[key]!r} is not one of the task's files")
                    if check["type"] in ("style", "computed", "at_width"):   # one test only: is, changed, contains, or min/max (numbers in px)
                        tests = [k for k in ("is", "changed", "contains", "contrast") if k in check] + (["min/max"] if "min" in check or "max" in check else [])
                        if not (check.get("selector") and check.get("prop")) or len(tests) != 1:
                            sys.exit(f"{where}: a \"{check['type']}\" check needs a selector, a prop, and one of is, changed, contains, contrast or min/max")
                    if step.get("tests") and check["type"] not in PC_CODE_ONLY_CHECKS:
                        sys.exit(f"{where}: with \"tests\", the step's own checks may only look at the code; put output and call checks inside a test")
                if "trace" in step and not (isinstance(step["trace"], list) and step["trace"] and all(isinstance(l, str) for l in step["trace"])):
                    sys.exit(f"{where}: \"trace\" (the dotted target drawing) must be a list of Logo code lines")
                for key in ("files", "solution_files"):   # HTML Course 2: {"styles.css": [lines], "about.html": [lines]}
                    if key in step and not (isinstance(step[key], dict) and step[key] and all(
                            re.fullmatch(r"[a-z0-9][a-z0-9_-]*(/[a-z0-9_-]+)*\.(html|css|js|php)", k) and k not in ("index.html", "index.php") and isinstance(v, list)
                            for k, v in step[key].items())):
                        sys.exit(f"{where}: \"{key}\" maps file names in small letters (such as styles.css, about.html, header.php; not index.html or index.php) to lists of lines")
                if "vfiles" in step and not (isinstance(step["vfiles"], dict) and step["vfiles"] and all(
                        re.fullmatch(r"[a-z0-9][a-z0-9_-]*\.txt|[a-z_]+\.py", k) and isinstance(v, list) and all(isinstance(x, str) for x in v)
                        for k, v in step["vfiles"].items())):   # Python Course 2: virtual files, {"scores.txt": [lines]}; Chatbots: a .py file to import
                    sys.exit(f"{where}: \"vfiles\" maps .txt or .py file names in small letters to lists of lines")
                if step.get("solution_files") and set(step["solution_files"]) != set(step.get("files", {})):
                    sys.exit(f"{where}: \"solution_files\" must have the same file names as \"files\"")
                if step.get("outline", "on") not in ("on", "off"):
                    sys.exit(f"{where}: \"outline\" is on or off")
                if "new" in step and not (step["type"] == "learn" and step.get("code") and step["new"] and all(isinstance(k, int) and 1 <= k <= len(step["code"]) for k in step["new"])):
                    sys.exit(f"{where}: \"new\" lists the numbers of the new lines in a learn step's code")
                if step.get("tests"):   # several runs on Submit: [{name, kind, inputs, checks}], shown as a table of tests
                    if step["type"] != "code":
                        sys.exit(f"{where}: only a code step can have tests")
                    for t, test in enumerate(step["tests"], 1):
                        here = f"{where}, test {t}"
                        if test.get("kind") and test["kind"] not in PC_TEST_KINDS:   # kind is optional: lessons before the kinds are taught leave it out
                            sys.exit(f"{here}: kind must be one of {', '.join(PC_TEST_KINDS)}")
                        if not test.get("name") or not test.get("checks"):
                            sys.exit(f"{here}: a test needs a name and at least one check")
                        for check in test["checks"]:
                            if check.get("type") not in (CPP_CHECK_TYPES if course["lang"] == "cpp" else PC_CHECK_TYPES) - PC_CODE_ONLY_CHECKS or not check.get("label") or not check.get("fail"):
                                sys.exit(f"{here}: each check needs a type that looks at a run, a label and a fail message")
                            if check["type"] == "call" and not (check.get("fn") and "args" in check and "expect" in check):
                                sys.exit(f"{here}: a call check needs fn, args and expect")
                if step.get("image") and not (ROOT / "images" / step["image"]["src"]).exists():
                    sys.exit(f"{where}: images/{step['image']['src']} does not exist")
                if step.get("image") and not step["image"].get("alt"):
                    sys.exit(f"{where}: images/{step['image']['src']} needs alt text")
                for key in ("pseudo",):   # Cambridge pseudocode shown with the step: a list of lines
                    if key in step and not (isinstance(step[key], list) and step[key] and all(isinstance(l, str) for l in step[key])):
                        sys.exit(f"{where}: \"{key}\" must be a list of lines (strings)")
                if any(not (t.get("word") and t.get("say")) or any(m not in t.get("eg", "") for m in pc_term_marks(t)) for t in step.get("terms", [])):
                    sys.exit(f"{where}: every key word needs \"word\" and \"say\", and \"mark\" must be part of \"eg\"")
                if step.get("remember") and not (isinstance(step["remember"], list) and 1 <= len(step["remember"]) <= 4):
                    sys.exit(f"{where}: \"remember\" is a list of 1 to 4 short points")
                if course["lang"] == "logic":   # Logic Gates: circuits, truth tables and tasks need an expression the script can read
                    logic, spec = step.get("logic") or {}, [x for k in ("circuit", "table", "write") if isinstance(step.get(k), dict) for x in [step[k].get("expr")] + step[k].get("work", [])]
                    if step["type"] == "code" and not (logic.get("inputs") and logic.get("answer") and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a circuit task needs \"logic\" (with inputs and answer), \"checks\" and \"solution\"")
                    if step["type"] == "table" and not (step.get("table") and step.get("ask") and step.get("explain")):
                        sys.exit(f"{where}: a table step needs \"table\", \"ask\" and \"explain\"")
                    if step["type"] == "write" and not (step.get("write") and step.get("ask") and step.get("explain")):
                        sys.exit(f"{where}: a write step needs \"write\", \"ask\" and \"explain\"")
                    listed = [t for x in spec + logic.get("work", []) + [logic[k] for k in ("start", "answer") if k in logic] for t in (x if isinstance(x, list) else [x])]   # two outputs: a list of expressions
                    if any(not LOGIC_EXPR.fullmatch(str(x)) for x in listed if x != ""):   # "" in "start" is a lamp with no wire
                        sys.exit(f"{where}: an expression has only capital letters, brackets and spaces, such as (A AND B) OR C")
                    for part in [logic] + [step[k] for k in ("circuit", "table") if isinstance(step.get(k), dict)]:
                        for k in ("expr", "answer", "start"):
                            if isinstance(part.get(k), list) and len(part[k]) != len(part.get("outputs", [])):
                                sys.exit(f"{where}: a list of expressions needs \"outputs\" with one letter for each")
                if course["lang"] == "cad":   # 3D Design: a task needs a model answer, and its checks need their settings
                    if step["type"] == "code" and not ((step.get("cad") or {}).get("answer") and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a 3D task needs \"cad\" with an answer, \"checks\" and \"solution\"")
                    if step.get("demo") and step["demo"] not in CAD_DEMOS:
                        sys.exit(f"{where}: \"demo\" is one of {', '.join(sorted(CAD_DEMOS))}")
                    if any(c["type"] == "part" and not c.get("kind") for c in step.get("checks", [])):
                        sys.exit(f"{where}: a \"part\" check needs \"kind\", such as box")
                if course["lang"] == "elec" and step["type"] == "code":   # Electronics: a task needs a finished circuit and numbered steps, and its checks need their settings
                    elec = step.get("elec") or {}
                    if not (elec.get("answer") and elec.get("steps") and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: an electronics task needs \"elec\" (with answer and steps), \"checks\" and \"solution\"")
                    if any(not (st.get("say") and (st.get("tap") or st.get("done"))) for st in elec["steps"]):
                        sys.exit(f"{where}: each numbered step needs \"say\", and \"tap\" or \"done\"")
                    for c in step["checks"]:
                        lacks = [k for k in ("label", *ELEC_CHECK_TYPES[c["type"]]) if k not in c]
                        if lacks:
                            sys.exit(f"{where}: the {c['type']} check needs \"{lacks[0]}\"")
                    if any(c["type"] == "asks" for c in step["checks"]) != bool(elec.get("ask")):
                        sys.exit(f"{where}: questions (\"ask\") and an \"asks\" check go together")
                if course["lang"] == "clack" and step["type"] == "code":   # Code with Clackety: both projects must exist, and each check needs its setting
                    clack = step.get("clack") or {}
                    if not (clack.get("start") and clack.get("answer") and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a Clackety task needs \"clack\" (with start and answer), \"checks\" and \"solution\"")
                    for name in (clack["start"], clack["answer"]):
                        if not (ROOT / "files" / "clackety-course" / f"{name}.clackety.json").exists():
                            sys.exit(f"{where}: files/clackety-course/{name}.clackety.json does not exist (run node scripts/make_clackety_projects.js)")
                    for c in step["checks"]:
                        if not c.get(CLACK_CHECK_TYPES[c["type"]]):
                            sys.exit(f"{where}: a {c['type']} check needs \"{CLACK_CHECK_TYPES[c['type']]}\"")
                if course["lang"] == "flow":   # Flowcharts: what a drawing and a draw task need
                    flow, cases = step.get("flow") or {}, (step.get("flow") or {}).get("cases", [])
                    if step["type"] == "code" and not (flow.get("answer") and cases and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a flowchart task needs \"flow\" (with answer and cases), \"checks\" and \"solution\"")
                    if any(c.get("in") for c in cases) and len(cases) < 3:   # one test can be passed by a flowchart that always shows the same answer
                        sys.exit(f"{where}: a program needs at least 3 test inputs in \"cases\", with the edge values")
                    if any(c["type"] == "most" for c in step.get("checks", [])) and not flow.get("most"):
                        sys.exit(f"{where}: a \"most\" check needs \"most\" in \"flow\"")
                    for key in ("tree", "sort", "stages"):
                        if step["type"] == key and not (step.get(key) and step.get("ask") and step.get("explain")):
                            sys.exit(f"{where}: a {key} step needs \"{key}\", \"ask\" and \"explain\"")
                    if step["type"] == "sort" and any(g not in step["sort"]["groups"] for _, g in step["sort"]["items"]):
                        sys.exit(f"{where}: every item of a sort step needs one of its groups")
                    if "stages" in step:   # "task" belongs to a step of type "stages" only: on any other step it is an animation
                        show = step["stages"]
                        if show.get("method") not in ("binary", "insertion", "merge") or not show.get("name") or not 2 <= len(show.get("list", [])) <= 8 or bool(show.get("task")) != (step["type"] == "stages"):
                            sys.exit(f"{where}: \"stages\" needs a method (binary, insertion or merge), a name and a list of 2 to 8 numbers. A stages step needs \"task\": true")
                        if show["method"] == "binary" and "find" not in show and not all("find" in t for t in show.get("tries", [{}])):
                            sys.exit(f"{where}: a binary search needs \"find\"")
                    for key in ("watch", "grow", "chart"):
                        if key in step and not (step[key].get("name") and (step[key].get("code") or step[key].get("chart")) and (key != "watch" or step[key].get("tries")) and (key != "grow" or step[key].get("why"))):
                            sys.exit(f"{where}: \"{key}\" needs a name, code (or chart)" + {"watch": " and tries", "grow": " and why"}.get(key, ""))
                if course["lang"] == "cmd":   # Command Prompt: what each check needs (also the checks inside a "runs" check)
                    for check in step.get("checks", []) + [c for r in step.get("checks", []) if r["type"] == "runs" for c in r.get("checks", [])]:
                        need = {"typed": ("pattern",), "code_has": ("pattern",), "code_lacks": ("pattern",), "runs": ("command", "checks"), "exists": ("path",),
                                "gone": ("path",), "file_is": ("path",), "file_has": ("path",), "file_lacks": ("path",), "attr": ("path",)}.get(check.get("type"), ())
                        if check.get("type") not in CMD_CHECK_TYPES or any(not check.get(k) for k in need):
                            sys.exit(f"{where}: a \"{check.get('type')}\" check needs {', '.join(need) or 'a known type'}")
                    if step["type"] == "code" and not (step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a Command Prompt task needs \"checks\" and \"solution\"")
                if course["lang"] == "linux":   # Linux: what each check needs (also the checks inside a "runs" check)
                    for check in step.get("checks", []) + [c for r in step.get("checks", []) if r["type"] == "runs" for c in r.get("checks", [])]:
                        need = LINUX_CHECK_TYPES.get(check.get("type"))
                        if need is None or any(not check.get(k) for k in need):
                            sys.exit(f"{where}: a \"{check.get('type')}\" check needs {', '.join(need or ()) or 'a known type'}")
                    if step["type"] == "code" and not (step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a Linux task needs \"checks\" and \"solution\"")
                if course["lang"] == "ai":   # Artificial Intelligence: what each check needs
                    for check in step.get("checks", []):
                        need = AI_CHECK_TYPES[check["type"]]
                        if any(check.get(k) is None or check.get(k) is False or check.get(k) in ("", []) for k in need):   # 0 is a real value
                            sys.exit(f"{where}: a \"{check['type']}\" check needs {', '.join(need)}")
                        if check["type"] == "temp" and check.get("min") is None and check.get("max") is None:
                            sys.exit(f"{where}: a \"temp\" check needs min, max or both")
                        if check["type"] == "output_has" and not (check.get("text") or check.get("pattern")):
                            sys.exit(f"{where}: an \"output_has\" check needs text or pattern")
                    if step["type"] == "code" and not (step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: an AI task needs \"checks\" and \"solution\"")
                if course["lang"] == "win":   # Windows 11: what each check needs, and what a task needs
                    for check in step.get("checks", []):
                        need = WIN_CHECK_TYPES[check["type"]]
                        if not check.get(need):
                            sys.exit(f"{where}: a \"{check['type']}\" check needs {need}")
                    if step["type"] == "code" and not ((step.get("win") or {}).get("do") and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a Windows 11 task needs \"win\" with \"do\", \"checks\" and \"solution\"")
                if course["lang"] == "sql":   # SQL Basic: a task needs its solution (Submit compares with it) and a known database
                    if step["type"] == "code" and not (step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: an SQL task needs \"checks\" and \"solution\" (the right query: Submit compares the two results)")
                    if step.get("db", lesson.get("db", section.get("db", "shop-small"))) not in SQL_DBS:
                        sys.exit(f"{where}: \"db\" must be one of {', '.join(sorted(SQL_DBS))}")
                if course["lang"] == "data":   # Data Analysis Advanced: a task needs its solution, what each check needs, and files that exist
                    if step["type"] == "code" and not (step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a data page task needs \"checks\" and \"solution\"")
                    for check in step.get("checks", []):
                        need = DATA_CHECK_TYPES[check["type"]]
                        if need and not check.get(need):
                            sys.exit(f"{where}: a \"{check['type']}\" check needs \"{need}\"")
                    for name in lesson.get("db", section.get("db", "")).split():
                        if not any((ROOT / "files" / course["slug"] / (name + end)).exists() for end in ("", ".gz")):
                            sys.exit(f"{where}: files/{course['slug']}/{name} does not exist")
                if course["lang"] == "php" and step["type"] == "code" and not (step.get("checks") and step.get("solution")):
                    sys.exit(f"{where}: a PHP task needs \"checks\" and \"solution\"")
                if course["lang"] == "basic":   # Code Like It's 1982: what each check needs
                    for check in step.get("checks", []):
                        need = {"output_has": "text", "output_lacks": "text", "order": "text", "output_lines": "min", "line": "n", "no_line": "n",
                                "typed": "pattern", "code_has": "pattern", "code_lacks": "pattern", "again": "checks",
                                "at": "text", "colour": "part", "lasts": "min", "picture": "letter", "drawn": "rows"}.get(check["type"])
                        if any(c.get("type") not in BASIC_CHECK_TYPES - {"again", "typed"} for c in check.get("checks", [])):
                            sys.exit(f"{where}: the checks inside an \"again\" check must be ordinary BASIC checks")
                        if need and not check.get(need) or check["type"] == "typed" and not step.get("typein"):
                            sys.exit(f"{where}: a \"{check['type']}\" check needs \"{need}\" (and typed is only for typein tasks)")
                    if step["type"] == "code" and not (step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a BASIC task needs \"checks\" and \"solution\"")
                if course["lang"] == "word":   # Word Basic: pages to type on
                    if "doc" in step and not pc_doc_ok(step["doc"]):
                        sys.exit(f"{where}: \"doc\" needs \"paras\": a list of paragraphs (text, or {{\"t\": text, \"lock\": true}})")
                    if step["type"] == "code" and not (step.get("doc") and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a Word task needs \"doc\", \"checks\" and \"solution\" (the finished page, one line for each paragraph)")
                    if step["type"] == "code" and slug in WORD_FLOW_COURSES and not pc_doc_ok(step.get("finish")):
                        sys.exit(f"{where}: a task of Word for IGCSE ICT needs \"finish\": the finished page")
                    if step.get("word") and not (any(step["word"].get(k) for k in ("path", "win", "mouse")) or step["word"].get("exam") and step["word"].get("note")):
                        sys.exit(f"{where}: a \"word\" box needs a ribbon \"path\", a Windows shortcut \"win\" or a \"mouse\" line")
                if course["lang"] == "slides":   # PowerPoint Basic: slides to work on
                    if "deck" in step and ppt_deck_problem(step["deck"]):
                        sys.exit(f"{where}: {ppt_deck_problem(step['deck'])}")
                    for f in step.get("deck", {}).get("files", []) + ([step["file"]] if step.get("file") else []):   # PowerPoint for IGCSE ICT: files to import
                        if ppt_file_problem(f):
                            sys.exit(f"{where}: {ppt_file_problem(f)}")
                    if step.get("deck", {}).get("files") and not {"new", "layout"} <= set(step["deck"].get("tools", [])):
                        sys.exit(f"{where}: a deck with \"files\" needs the tools \"new\" and \"layout\" (Slides from Outline is at the end of the New Slide list)")
                    if step["type"] == "code" and not (step.get("deck") and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a PowerPoint task needs \"deck\", \"checks\" and \"solution\" (the finished presentation as lines)")
                    if step.get("powerpoint") and not (any(step["powerpoint"].get(k) for k in ("path", "win", "mouse")) or step["powerpoint"].get("exam") and step["powerpoint"].get("note")):
                        sys.exit(f"{where}: a \"powerpoint\" box needs a ribbon \"path\", a Windows shortcut \"win\" or a \"mouse\" line")
                if course["lang"] == "database":   # Access Basic: a database to work in
                    if "base" in step and acc_base_problem(step["base"]):
                        sys.exit(f"{where}: {acc_base_problem(step['base'])}")
                    if step["type"] == "code" and not (step.get("base") and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: an Access task needs \"base\", \"checks\" and \"solution\" (a list of steps)")
                    if step.get("access") and not any(step["access"].get(k) for k in ("path", "win", "mouse")):
                        sys.exit(f"{where}: an \"access\" box needs a ribbon \"path\", a Windows shortcut \"win\" or a \"mouse\" line")
                if step.get("exam") and not (lesson.get("exam") and step["type"] == "code" and step["exam"]["area"] in [a["id"] for a in lesson["exam"]["areas"]]
                                             and any(f'"id": "{step["exam"]["study"].split("/")[-1]}"' in f.read_text(encoding="utf-8")
                                                     for f in (ROOT / "content" / (step["exam"]["study"].split("/")[-2] if "/" in step["exam"]["study"] else slug)).glob("section-*.json"))):
                    sys.exit(f"{where}: an exam task needs a lesson with \"exam\", a known \"area\" and a \"study\" lesson that exists")
                if course["lang"] == "sheet":   # Excel Basic: spreadsheet tasks and examples
                    if not set((step.get("sheet") or {}).get("adv", [])) <= SHEET_ADV_OPTIONS:
                        sys.exit(f"{where}: \"adv\" is a list of these: {', '.join(sorted(SHEET_ADV_OPTIONS))}")
                    txt = (step.get("sheet") or {}).get("txt")   # Excel Advanced, Section 6: a text file to import
                    if ("import" in (step.get("sheet") or {}).get("adv", [])) != bool(txt) or txt and not (txt.get("name") and isinstance(txt.get("lines"), list) and all(isinstance(x, str) for x in txt["lines"])):
                        sys.exit(f"{where}: \"adv\": [\"import\"] and \"txt\": {{\"name\": \"desk.txt\", \"lines\": [...]}} go together")
                    for key in ("sheet",):
                        if key in step and not (isinstance(step[key], dict) and isinstance(step[key].get("cells", {}), dict)
                                                and all(re.fullmatch(r"[A-Z]{1,2}[1-9]\d?", k) and isinstance(v, str) for k, v in step[key].get("cells", {}).items())):
                            sys.exit(f"{where}: \"sheet\" needs \"cells\" like {{\"A1\": \"Item\"}} (capital cell names, text values)")
                    if step["type"] == "code" and not ((step.get("sheet") or step.get("vba")) and step.get("checks") and step.get("solution")):
                        sys.exit(f"{where}: a sheet task needs \"sheet\", \"checks\" and \"solution\" (lines like \"B6: =SUM(B2:B5)\")")
                    if step.get("excel") and not (isinstance(step["excel"], dict) and (step["excel"].get("path") or step["excel"].get("win") or step["excel"].get("mouse") or (step["excel"].get("exam") and step["excel"].get("note")))):
                        sys.exit(f"{where}: an \"excel\" box needs a ribbon \"path\", a Windows shortcut \"win\" or a \"mouse\" line (an \"exam\" tip box needs a \"note\")")
                if any(not (e.get("code") and e.get("say")) for e in step.get("cheat", [])):
                    sys.exit(f"{where}: every cheat sheet entry needs \"code\" and \"say\"")
        # Section notes (optional): one long page of explanations, diagrams and practice tasks for the whole section
        section["notes_data"] = None
        if section.get("notes"):
            notes = json.loads((folder / section["notes"]).read_text(encoding="utf-8"))
            for concept in notes["concepts"]:
                where = f"{slug} section {section['number']} notes, {concept['id']}"
                for img in concept.get("images", []) + (concept.get("example") or {}).get("images", []):
                    if not (ROOT / "images" / img["src"]).exists():
                        sys.exit(f"{where}: images/{img['src']} does not exist")
                    if not img.get("alt"):
                        sys.exit(f"{where}: images/{img['src']} needs alt text")
                for task in concept.get("practice", []):
                    if not ((task.get("starter") or course["lang"] in ("cad", "ai", "elec")) and (task.get("solution") or course["lang"] == "database" and task.get("explain"))):   # Access Basic: some tasks only ask a question
                        sys.exit(f"{where}: every practice task needs a starter and a solution")
                for block in [concept.get("example") or {}] + concept.get("practice", []) + concept.get("trace", []):
                    vf = block.get("vfiles")
                    if vf is not None and not (isinstance(vf, dict) and all(re.fullmatch(r"[a-z0-9_]+\.txt", k) and isinstance(v, list) for k, v in vf.items())):
                        sys.exit(f"{where}: \"vfiles\" maps .txt file names in small letters to lists of lines")
                for tr in concept.get("trace", []):
                    rows, cols = tr.get("rows"), tr.get("columns")
                    if not (tr.get("ask") and (tr.get("code") or tr.get("chart")) and tr.get("explain") and cols and rows
                            and all(isinstance(r, list) and len(r) == len(cols) for r in rows)):
                        sys.exit(f"{where}: a notes trace needs ask, code, explain, columns and rows (one value or null per column)")
                if concept.get("remember") and not (isinstance(concept["remember"], list) and 1 <= len(concept["remember"]) <= 5):
                    sys.exit(f"{where}: \"remember\" is a list of 1 to 5 short points")
                for block in [concept.get("example") or {}] + concept.get("practice", []):
                    for key in ("pseudo", "solution_pseudo"):
                        if key in block and not (isinstance(block[key], list) and block[key] and all(isinstance(l, str) for l in block[key])):
                            sys.exit(f"{where}: \"{key}\" must be a list of lines (strings)")
            section["notes_data"] = notes
    return course


def pc_lessons(course):
    """Every written lesson of a course in order, as (section, lesson) pairs."""
    return [(section, lesson) for section in course.get("sections", []) for lesson in section["lessons"]]


def pc_vfiles_text(vfiles):
    """Virtual files (Python Course 2): {name: [lines]} to {name: text}. A text file ends with a new line (an empty list is an empty file)."""
    return {name: "".join(l + "\n" for l in body) for name, body in vfiles.items()}


PC_CSS_FIRST = [False]   # set while a "css_first" course (CSS Basic) is written, so pc_code shows styles.css first
PC_JS_FIRST = [False]    # set while JavaScript Basic is written: a page-mode example shows script.js first, the given files folded


def pc_code(lines, tryit=False, later=False, files=None, vfiles=None, unlock=False, numbered=False, address=""):
    """An example program. With tryit, js/py-course.js adds a Try it button that opens it in a small editor.
    With later (a "Predict, then run" quiz), the Try it button appears only after the right answer is chosen.
    files (HTML Course 2): the other files of a website, {"styles.css": [lines]}. Each is shown under its name, and Try it opens
    them all in one editor with file tabs. address (PHP Basic, Section 8 on): where the pretend browser starts, such as "index.php?game=Maze"."""
    if address:
        return (f'<p class="pc-file-label hc-web-label">Address: {esc(address)}</p>'
                + pc_code(lines, tryit, later, files, vfiles, unlock, numbered).replace('<div class="ce pc-example', f'<div data-address="{esc(address)}" class="ce pc-example', 1))
    code = "\n".join(lines)
    # numbered (a step with "lines": true): line numbers down the left, for questions that name a line. The numbers sit outside
    # <code>, so Try it and the colouring still read only the program.
    gutter = (f'<span class="pc-ln" aria-hidden="true">{chr(10).join(str(k) for k in range(1, len(lines) + 1))}</span>' if numbered else "")
    pre_cls = ("pc-code pc-code--lines" if numbered else "pc-code") + (" pc-code--wrap" if PC_WRAP[0] else "")
    attrs = (' data-pc-try' if tryit else (' data-pc-try-later' if later else "")) + (' data-unlock' if unlock else "")   # unlock: CSS Basic, index.html can be changed
    if vfiles:   # Python Course 2: the example's starting files, shown under the code (Try it puts them in the editor's Files panel)
        data = pc_vfiles_text(vfiles)
        blocks = "".join((f'<details class="pc-vfile"><summary class="pc-file-label">{esc(name)} (click to see the file)</summary>' if name.endswith(".py") else   # Chatbots: a file to import
                          f'<div class="pc-vfile"><p class="pc-file-label">{esc(name)}</p>')
                         + f'<pre class="pc-code pc-vfile-text"><code>{esc(text)}</code></pre>' + ("</details>" if name.endswith(".py") else "</div>")
                         for name, text in data.items())
        return (f'<div class="ce pc-example pc-example--vfiles"{attrs} data-vfiles="{esc(json.dumps(data))}">'
                f'<pre class="{pre_cls}">{gutter}<code>{esc(code)}</code></pre>{blocks}</div>\n')
    if PC_SQL_DB[0]:   # SQL Basic: the database Try it opens (the big data set in Sections 3, 4, 5 and 9)
        attrs += f' data-db="{esc(PC_SQL_DB[0])}"'
    if not files:
        return (f'<div class="ce pc-example"{attrs}><pre class="{pre_cls}">{gutter}<code>{esc(code)}</code></pre></div>\n')
    data = {name: "\n".join(body) for name, body in files.items()}
    if PC_JS_FIRST[0] and "script.js" in data:   # JavaScript Basic: script.js first; index.html and styles.css under it, folded away
        given = "".join(f'<div class="pc-file-block"><p class="pc-file-label">{esc(name)}</p><pre class="pc-code"><code'
                        f'{" data-css" if name.endswith(".css") else ""}>{esc(text)}</code></pre></div>' for name, text in data.items() if name != "script.js")
        return (f'<div class="ce pc-example pc-example--files pc-example--cssfirst pc-example--jspage"{attrs} data-files="{esc(json.dumps(data))}">'
                f'<div class="pc-file-block"><p class="pc-file-label">script.js</p><pre class="pc-code"><code>{esc(data["script.js"])}</code></pre></div>'
                f'<details class="pc-given-html"><summary>index.html and styles.css (given: you do not need to change these)</summary>'
                f'<p class="pc-file-label">index.html</p><pre class="pc-code"><code data-html>{esc(code)}</code></pre>{given}</details></div>\n')
    if PC_CSS_FIRST[0] and "styles.css" in data:   # CSS Basic: the CSS first; the given HTML under it, folded away
        css = "".join(f'<div class="pc-file-block"><p class="pc-file-label">{esc(name)}</p><pre class="pc-code"><code'
                      f'{" data-css" if name.lower().endswith(".css") else ""}>{esc(text)}</code></pre></div>' for name, text in data.items())
        return (f'<div class="ce pc-example pc-example--files pc-example--cssfirst"{attrs} data-files="{esc(json.dumps(data))}">{css}'
                f'<details class="pc-given-html"{" open" if unlock else ""}><summary>index.html '
                f'{"(you change this file too)" if unlock else "(given: you do not need to change this)"}</summary>'
                f'<pre class="pc-code"><code>{esc(code)}</code></pre></details></div>\n')
    blocks = "".join(f'<div class="pc-file-block"><p class="pc-file-label">{esc(name)}</p><pre class="pc-code"><code'
                     f'{" data-css" if name.lower().endswith(".css") else ""}>{esc(text)}</code></pre></div>' for name, text in data.items())
    main = "index.php" if any(name.endswith(".php") for name in data) else "index.html"   # PHP Basic, or HTML and CSS Advanced
    return (f'<div class="ce pc-example pc-example--files"{attrs} data-files="{esc(json.dumps(data))}">'
            f'<p class="pc-file-label">{main}</p><pre class="pc-code"><code>{esc(code)}</code></pre>{blocks}</div>\n')


def pc_cmd_example(body, cmd, lang="cmd"):
    """Command Prompt: give the example its pretend PC (data-cmd, for Try it), with the file name above the code of a batch file.
    Artificial Intelligence uses it too: data-ai says how Nibble starts."""
    start = body.rfind('<div class="ce pc-example')
    label = f'<p class="pc-file-label">{esc(cmd["edit"])}</p>' if cmd and cmd.get("edit") else ""
    return body[:start] + label + body[start:].replace('<div class="ce pc-example', f'<div data-{lang}="{esc(json.dumps(cmd or {}))}" class="ce pc-example', 1)


def pc_fill_code(lines, lang=""):
    """Code with gaps. In C++ the gap in scores[[[0]]] is the 0, so square brackets can sit right outside a gap. [[word]] becomes an empty gap; the answers are kept in order for the script."""
    answers, out = [], []
    for line in lines:
        parts = re.split(r"\[\[(?!\[)(.+?)\]\]" if lang == "cpp" else r"\[\[(.+?)\]\]", line)
        html_line = ""
        for i, part in enumerate(parts):
            if i % 2:
                answers.append(part)
                html_line += f'<span class="pc-gap" data-pc-gap="{len(answers) - 1}">{"_" * max(3, len(part))}</span>'
            else:
                html_line += esc(part)
        out.append(html_line)
    return "\n".join(out), answers


# Cambridge pseudocode (Course 2): shown beside or instead of the Python. Keywords are upper case; the colours reuse the
# editor's classes (ce-kw, ce-str, ce-num, ce-com), so the card follows light and dark mode with no script.
PC_PSEUDO_WORDS = ("DECLARE|CONSTANT|INPUT|OUTPUT|IF|THEN|ELSE|ENDIF|CASE|OF|OTHERWISE|ENDCASE|FOR|TO|STEP|NEXT|WHILE|DO|ENDWHILE|"
                   "REPEAT|UNTIL|PROCEDURE|ENDPROCEDURE|FUNCTION|RETURNS|RETURN|ENDFUNCTION|CALL|AND|OR|NOT|DIV|MOD|ROUND|RANDOM|"
                   "INTEGER|REAL|STRING|CHAR|BOOLEAN|TRUE|FALSE")
PC_PSEUDO_TOKEN = re.compile(r'(?P<com>//.*)|(?P<str>"[^"]*")|(?P<num>\b\d+(?:\.\d+)?\b)|(?P<kw>\b(?:' + PC_PSEUDO_WORDS + r')\b)')
PC_PSEUDO_CLASS = {"com": "ce-com", "str": "ce-str", "num": "ce-num", "kw": "ce-kw"}


def pc_pseudo_line(line):
    out, pos = [], 0
    for m in PC_PSEUDO_TOKEN.finditer(line):
        out.append(esc(line[pos:m.start()]))
        out.append(f'<span class="{PC_PSEUDO_CLASS[m.lastgroup]}">{esc(m.group())}</span>')
        pos = m.end()
    out.append(esc(line[pos:]))
    return "".join(out)


def pc_pseudo(lines, label="Cambridge pseudocode"):
    """The Cambridge pseudocode card: a label and a code box (js/py-course.js leaves .pc-pseudocode alone, it is not Python)."""
    code = "\n".join(pc_pseudo_line(l) for l in lines)
    return (f'<div class="pc-pseudo"><p class="pc-pair-label pc-pair-label--pseudo">{esc(label)}</p>'
            f'<pre class="pc-code pc-pseudocode" tabindex="0"><code>{code}</code></pre></div>\n')


# VBA (Excel Expert, Section 9): "vbacode" on a step shows a macro. Its colours are added here, as for pseudocode, so nothing on the page has to know VBA.
# The words are the same as WORDS in js/excel-vba.js. A name after a dot, such as .Select, is not a keyword.
PC_VBA_WORDS = ("Sub|End|Function|Dim|As|Long|String|Integer|Double|Boolean|If|Then|Else|ElseIf|For|To|Step|Next|Each|In|With|Do|While|Until|Loop|Select|Case|Set|"
                "And|Or|Not|True|False|Option|Explicit|Exit|Public|Private|Const|Nothing")
PC_VBA_TOKEN = re.compile(r"""(?P<com>'.*)|(?P<str>"[^"]*")|(?P<num>\b\d+(?:\.\d+)?\b)|(?P<dot>\.\w+)|(?P<kw>\b(?:""" + PC_VBA_WORDS + r""")\b)""")


def pc_vba(lines, copy=False):
    """A box of VBA code. copy: js/excel-vba.js adds a Copy code button."""
    def line(t):
        out, pos = [], 0
        for m in PC_VBA_TOKEN.finditer(t):
            out.append(esc(t[pos:m.start()]))
            out.append(esc(m.group()) if m.lastgroup == "dot" else f'<span class="{PC_PSEUDO_CLASS[m.lastgroup]}">{esc(m.group())}</span>')
            pos = m.end()
        return "".join(out) + esc(t[pos:])
    return (f'<div class="ce pc-pseudo vba-example"{" data-vba-copy" if copy else ""}><p class="pc-pair-label vba-tag">VBA code</p>'
            f'<pre class="pc-code pc-pseudocode pc-vba" tabindex="0"><code>{chr(10).join(line(t) for t in lines)}</code></pre></div>\n') if lines else ""


def pc_new_lines(example, new):
    """Marks the new or changed lines of an example ("new" on a learn step, Chatbots Basic): a coloured band behind each run of
    lines (css .pc-code--new), and a sentence above that also names the lines for screen readers."""
    runs = []
    for k in sorted(new):
        if runs and runs[-1][1] == k - 1:
            runs[-1][1] = k
        else:
            runs.append([k, k])
    band = "linear-gradient(90deg,var(--pc-new-edge) 4px,var(--pc-new) 4px)"
    style = (f'background-image:{",".join([band] * len(runs))};background-size:{",".join(f"100% {(b - a + 1) * 1.6:.1f}em" for a, b in runs)};'
             f'background-position:{",".join(f"0 {(a - 1) * 1.6:.1f}em" for a, _ in runs)}')
    names = ", ".join(str(a) if a == b else f"{a} to {b}" for a, b in runs)
    note = f'<p class="pc-new-note">The new or changed lines are highlighted.<span class="visually-hidden"> They are lines {names}.</span></p>\n'
    return note + example.replace('<pre class="pc-code">', '<pre class="pc-code pc-code--new">', 1).replace("<code>", f'<code style="{style}">', 1)


def pc_pair(code_lines, pseudo_lines, tryit=False, later=False, lang="Python", vfiles=None, numbered=False):
    """The code (Python, or Logo in Logo Course 2) and its pseudocode side by side (stacked on narrow screens). With only one of the
    two, that one is shown alone. Try it opens the editor across the full width (the pair gets .has-editor)."""
    if code_lines and pseudo_lines:
        return (f'<div class="pc-pair"><div class="pc-pair-col"><p class="pc-pair-label">{esc(lang)}</p>'
                + pc_code(code_lines, tryit=tryit, later=later, vfiles=vfiles, numbered=numbered) + '</div>' + pc_pseudo(pseudo_lines) + '</div>\n')
    if pseudo_lines:
        return pc_pseudo(pseudo_lines)
    return pc_code(code_lines, tryit=tryit, later=later, vfiles=vfiles, numbered=numbered) if code_lines else ""


def pc_figure(step):
    """A step's picture (a diagram or a flowchart), with the alt text from the content file."""
    img = step.get("image")
    if not img:
        return ""
    return (f'<figure class="lesson-figure pc-figure"><img src="../images/{esc(img["src"])}" alt="{esc(img["alt"])}" '
            f'width="{img.get("width", 640)}" height="{img.get("height", 480)}" loading="lazy"></figure>\n')


PC_SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z<])")


def pc_bullets(html):
    """Explanations under an example: a paragraph of two or more sentences becomes a bulleted list, one sentence per bullet.
    One-sentence paragraphs, lists and callout boxes (<aside>) are left as they are."""
    def one(m):
        inner = m.group(1).strip()
        if re.search(r"</?(p|ul|ol|li|aside)\b", inner):
            return m.group(0)
        parts = PC_SENTENCE.split(inner)
        if len(parts) < 2:
            return m.group(0)
        return '<ul class="pc-points">' + "".join(f"<li>{part}</li>" for part in parts) + "</ul>"
    pieces = re.split(r"(<aside\b.*?</aside>)", html, flags=re.S)
    return "".join(piece if piece.startswith("<aside") else re.sub(r"<p>(.*?)</p>", one, piece, flags=re.S) for piece in pieces)


def pc_py(value):
    """A JSON value as Python source (True, None, "text", [1, 2]) for the test table."""
    if value is True:
        return "True"
    if value is False:
        return "False"
    if value is None:
        return "None"
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, list):
        return "[" + ", ".join(pc_py(v) for v in value) + "]"
    return str(value)


def pc_tests_table(tests):
    """The table of a code step with "tests": one row per test with its kind, the test data, what should happen and a Result
    cell that js/py-course.js fills in on Submit. On phones each row is stacked (the cells carry data-label). The Kind column
    appears only when the tests name their kinds (lessons 1 to 4 of Section 3 come before the kinds are taught)."""
    rows = ""
    has_kind = any(t.get("kind") for t in tests)
    for k, test in enumerate(tests):
        parts = [", then ".join((f"<code>{esc(str(a))}</code>" if str(a) != "" else "<em>nothing, just Enter</em>") for a in test.get("inputs", []))] if test.get("inputs") else []
        parts += [f"<code>{esc(c['fn'] + '(' + ', '.join(pc_py(a) for a in c['args']) + ')')}</code>" for c in test["checks"] if c["type"] == "call"]
        data = "<br>".join(parts) or "No input"
        expected = "<br>".join(esc(c["label"]) for c in test["checks"])
        kind = (f'<td data-label="Kind"><div class="pc-cell"><span class="pc-kind pc-kind--{test["kind"]}">{test["kind"].capitalize()}</span></div></td>'
                if has_kind else "")
        rows += (f'<tr data-pc-test="{k}"><td data-label="Test"><div class="pc-cell">{esc(test["name"])}</div></td>{kind}'
                 f'<td data-label="Test data"><div class="pc-cell">{data}</div></td><td data-label="Expected"><div class="pc-cell">{expected}</div></td>'
                 '<td class="pc-test-result" data-label="Result" data-idle="Not run yet"><div class="pc-cell">Not run yet</div></td></tr>')
    return ('<p class="pc-checks-title">Submit runs your program once for each test:</p>'
            '<div class="table-wrap"><table class="lesson-table pc-test-table"><thead><tr><th scope="col">Test</th>'
            + ('<th scope="col">Kind</th>' if has_kind else "") +
            '<th scope="col">Test data</th><th scope="col">Expected</th><th scope="col">Result</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def pc_trace_numeric(value):
    """True for a value typed with the number keypad on phones (whole or decimal numbers, maybe negative)."""
    return bool(re.fullmatch(r"-?\d+(\.\d+)?", value))


def pc_trace_table(sid, step):
    """A trace step's table (engine item F). The first "given" rows are printed; every other cell with a string is a text box
    (the right answer goes in data-answers, in reading order, for js/py-course.js); null cells stay blank with no box.
    A column whose answers are all numbers opens the number keypad on phones. Wide tables scroll sideways in .table-wrap."""
    cols, rows, given = step["columns"], step["rows"], step.get("given", 0)
    numeric = [all(pc_trace_numeric(r[c]) for r in rows[given:] if r[c]) for c in range(len(cols))]
    answers, body = [], ""
    for r, row in enumerate(rows):
        cells = ""
        for c, value in enumerate(row):
            if r < given or value is None:
                cells += f'<td>{esc(value or "")}</td>'
                continue
            label = f'Row {r + 1}, {cols[c]}'
            mode = ' inputmode="decimal"' if numeric[c] else ""
            cells += (f'<td class="pc-trace-cell"><input class="pc-trace-in" type="text" data-pc-cell="{len(answers)}"{mode} '
                      f'autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="{esc(label)}"></td>')
            answers.append(value)
        body += f"<tr>{cells}</tr>"
    head = "".join(f'<th scope="col">{esc(c)}</th>' for c in cols)
    return (f'<div class="pc-trace" data-pc-trace data-answers="{esc(json.dumps(answers))}">'
            f'<p class="pc-trace-note">{esc(step.get("note") or "Write a value only when it changes. Leave a box empty if nothing changes there.")}</p>'
            f'<div class="table-wrap"><table class="lesson-table pc-trace-table"><thead><tr>{head}</tr></thead>'
            f'<tbody>{body}</tbody></table></div></div>\n')


def pc_term_marks(t):
    """The parts of a card's example to highlight: "mark" is one string, or a list of strings in the order they come."""
    mark = t.get("mark") or []
    return [mark] if isinstance(mark, str) else mark


def pc_key_term(t):
    """A key word card: {word, say (HTML), eg (code, optional), mark (the part of eg to highlight, or a list of parts, optional)}."""
    eg = ""
    if t.get("eg"):
        code, rest = "", t["eg"]
        for mark in pc_term_marks(t):   # split before escaping, so a mark such as ; is never found inside &quot;
            before, _, rest = rest.partition(mark)
            code += f'{esc(before)}<mark>{esc(mark)}</mark>'
        code += esc(rest)
        code = code.replace("&gt;", "&gt;<wbr>")   # a line may break after a tag's >, so link text such as Visit is not split in the middle on phones
        eg = f'<p class="keyterm-eg"><span class="keyterm-eg-label">Example</span><code>{code}</code></p>'
    return (f'<aside class="keyterm"><p class="keyterm-head"><dfn class="keyterm-word">{esc(t["word"])}</dfn>'
            f'<span class="keyterm-chip"><span class="visually-hidden">: </span>Key word</span></p><p class="keyterm-say">{t["say"]}</p>{eg}</aside>')


def pc_with_terms(html, terms):
    """A learn step's text with its key word cards. Each <!--term--> marker takes the next card, in order; with no markers
    the cards go after the first paragraph."""
    if not terms:
        return html
    cards = [pc_key_term(t) for t in terms]
    if "<!--term-->" in html:
        parts = html.split("<!--term-->")
        out = parts[0]
        for k, rest in enumerate(parts[1:]):
            out += (cards[k] if k < len(cards) else "") + ("".join(cards[len(parts) - 1:]) if k == len(parts) - 2 else "") + rest
        return out
    cut = html.find("</p>")
    return html[:cut + 4] + "".join(cards) + html[cut + 4:] if cut != -1 else "".join(cards) + html


REMEMBER_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                 'stroke-linejoin="round"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>')


def pc_remember(points):
    """The "Remember" box: two or three short key points (HTML strings)."""
    if not points:
        return ""
    items = "".join(f"<li>{p}</li>" for p in points)
    return f'<aside class="remember"><p class="remember-title">{REMEMBER_ICON}Remember</p><ul>{items}</ul></aside>'


# ---------- Excel Basic: spreadsheets, "In Excel" boxes and practice files (js/excel-course.js makes the sheets work) ----------
XL_NUMBER = re.compile(r"^\s*[+-]?[$£€]?(\d{1,3}(,\d{3})+|\d+)?(\.\d+)?%?\s*$")


def xl_cols(sheet):
    """The number of columns and rows a sheet shows: at least "cols" and "rows" (5 and 8), and enough for every cell used."""
    cols, rows = sheet.get("cols", 5), sheet.get("rows", 8)
    for key in list(sheet.get("cells", {})) + sheet.get("target", []):
        m = re.fullmatch(r"([A-Z]+)(\d+)", key)
        cols, rows = max(cols, ord(m.group(1)[-1]) - 64), max(rows, int(m.group(2)))
    return cols, rows


def pc_sheet_table(sheet, caption=""):
    """A plain table of a sheet: column letters, row numbers and what is typed in each cell (formulas as typed). Numbers line up on the
    right and text on the left, as in Excel. Used for "Predict" questions, and inside examples for when scripts are off."""
    cols, rows = xl_cols(sheet)
    cells, target, bold = sheet.get("cells", {}), set(sheet.get("target", [])), set(sheet.get("bold", []))
    fmt = sheet.get("fmt", {})
    covered, spans = set(), {}
    for anchor, f in fmt.items():   # merged cells
        if f.get("mg"):
            a, z = (re.fullmatch(r"([A-Z]+)(\d+)", x).groups() for x in f["mg"].split(":"))
            c1, c2, r1, r2 = ord(a[0][-1]) - 64, ord(z[0][-1]) - 64, int(a[1]), int(z[1])
            spans[anchor] = (c2 - c1 + 1, r2 - r1 + 1)
            covered |= {f"{chr(64 + c)}{r}" for c in range(c1, c2 + 1) for r in range(r1, r2 + 1)} - {anchor}
    head = '<th class="xl-corner" aria-hidden="true"></th>' + "".join(f'<th scope="col" class="xl-colhead">{chr(64 + c)}</th>' for c in range(1, cols + 1))
    body = ""
    for r in range(1, rows + 1):
        tds = ""
        for c in range(1, cols + 1):
            key = f"{chr(64 + c)}{r}"
            raw = cells.get(key, "")
            kind = "raw" if raw.startswith("=") else "number" if raw and XL_NUMBER.match(raw) and re.search(r"\d", raw) else "text" if raw else "empty"
            if key in covered:
                continue
            f = fmt.get(key, {})
            cls = (f"xl-cell xl-k-{kind}" + (" is-target" if key in target else "") + (" is-bold" if key in bold or f.get("b") else "")
                   + (" is-italic" if f.get("i") else "") + (" is-wrap" if f.get("wr") else ""))
            shown = raw[1:] if raw.startswith("'") else raw
            style = ";".join(x for x in (f"background-color:{f['bg']}" if f.get("bg") else "", f"color:{f['fc']}" if f.get("fc") else "",
                                         f"font-size:{0.95 * f['sz'] / 11:.3f}rem" if f.get("sz") else "") if x)
            span = spans.get(key, (1, 1))
            attrs = (f' style="{style}"' if style else "") + (f' colspan="{span[0]}"' if span[0] > 1 else "") + (f' rowspan="{span[1]}"' if span[1] > 1 else "")
            align = f' style="text-align:{f["al"]}"' if f.get("al") else ""
            tds += f'<td class="{cls}"{attrs}><span class="xl-v"{align}>{esc(shown)}</span></td>'
        body += f'<tr><th scope="row" class="xl-rowhead">{r}</th>{tds}</tr>'
    cap = f'<caption class="visually-hidden">{esc(caption)}</caption>' if caption else ""
    paper = " xl--paper" if fmt or sheet.get("ribbon") else ""
    if sheet.get("other"):   # Excel for IGCSE ICT Section 6: the second sheet goes under the first, each with its name
        ot = sheet["other"]
        first = pc_sheet_table({k: v for k, v in sheet.items() if k != "other"}, caption)
        return (f'<p class="xl-static-name">{esc(ot.get("tab", "Sheet1"))}</p>{first}'
                f'<p class="xl-static-name">{esc(ot["name"])}</p>{pc_sheet_table({k: v for k, v in ot.items() if k in ("cells", "cols", "rows", "bold")}, ot["name"])}')
    return (f'<div class="xl-static{paper}"><div class="xl-scroll"><table class="xl-grid">{cap}<thead><tr>{head}</tr></thead>'
            f'<tbody>{body}</tbody></table></div></div>')


def pc_sheet(sheet):
    """An example spreadsheet in a lesson or notes page: js/excel-course.js turns it into a sheet to try (nothing is saved)."""
    return (f'<div class="xl-example" data-xl-sheet="{esc(json.dumps(sheet))}">{pc_sheet_table(sheet, "Example spreadsheet")}'
            '<noscript><p class="tool-noscript">The practice spreadsheet needs JavaScript. Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n')


def pc_sheet_solution(sheet):
    """A notes practice solution: a plain table of what is typed, or (Section 5, when formats matter) a locked sheet that shows the
    formats, such as $4.50 and 15%, as Excel would."""
    if sheet.get("adv"):   # Excel Advanced: the locked sheet also shows notes, frozen rows and both sheets
        return pc_sheet({**sheet, "lock_all": True, "ribbon": False, "valid": False, "names": False, "fill": False, "cond": False, "insdel": False, "sort": False})
    if sheet.get("fmt") or sheet.get("filter") or sheet.get("chart") or sheet.get("cf") or sheet.get("dv") or sheet.get("setup"):
        return pc_sheet({**sheet, "lock_all": True, "ribbon": False, "sort": False, "charts": False, "cond": False, "valid": False, "insdel": False, "names": False, "page": bool(sheet.get("setup")), "csv": ""})
    return pc_sheet_table(sheet, "Solution")


def word_list_marks(paras):
    """The bullet or number in front of each paragraph, or "": the same as listMarks() in js/word-course.js."""
    n, out = [0, 0, 0], []
    for p in paras:
        f = ("" if isinstance(p, str) else p.get("f", "")).split()
        lv = next((int(x[3:]) for x in f if x.startswith("lv:")), 0)
        if not any(x.startswith("li:") for x in f):
            n = [0, 0, 0]
            out.append("")
            continue
        n[lv + 1:] = [0] * (2 - lv)
        if "li:bullet" in f:
            out.append("\u2022\u25e6\u25aa"[lv])
            continue
        n[lv] += 1
        out.append((str(n[0]), chr(96 + min(n[1], 26)), ("", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x")[min(n[2], 10)])[lv] + ".")
    return out


def word_pic(look):
    """A picture on a Word Basic page, from its look ("p:frog;8;6;line;0,0,0,0;alt"): the same HTML as picHtml() in js/word-course.js."""
    name, w, h, wrap, crop, alt = look[2:].split(";")[:6]
    if name == "fd":   # a field of Word for A-Level IT: «Town» for MERGEFIELD Town
        code = unquote(alt).split()
        return f'<span class="wd-fd">\u00ab{esc(code[1] if code[0] in ("MERGEFIELD", "REF") and len(code) > 1 else code[0].capitalize())}\u00bb</span>'
    if name not in WORD_PICS:   # Word for IGCSE ICT: its page draws the pictures itself. This is only for a browser with no JavaScript
        return f'<img src="../images/word-igcse/pic-{name}.svg" alt="{esc(unquote(alt))}" width="{round(float(w) * 38)}" height="{round(float(h) * 38)}">' if (ROOT / "images" / "word-igcse" / f"pic-{name}.svg").exists() else ""
    left, top, right, bottom = (float(x) for x in crop.split(","))
    a, b = 1 - (left + right) / 100, 1 - (top + bottom) / 100
    alt = "" if alt == "%" else unquote(alt) or f"{WORD_PICS[name]} (this picture has no alt text)"
    return (f'<span class="wd-pic wd-pic-{wrap}" data-pic="{name}" style="--w:{w};--h:{h}"><img src="../images/word-pics/{name}.svg" alt="{esc(alt)}" '
            f'style="width:{100 / a:.4g}%;height:{100 / b:.4g}%;left:{-left / a:.4g}%;top:{-top / b:.4g}%"></span>')


def word_table_css(paras):
    """For a page with tables: the style of each paragraph and the least width of the page in rem. The same as tableStyles() in js/word-course.js.
    A cell is a paragraph with "c": "row,column,rows,columns;shading;sides with a line", and for the first cell ";header row;column widths"."""
    if not any(isinstance(p, dict) and p.get("c") for p in paras):
        return None
    css, row, need, rows, at, left = [], 1, 0, 0, 1, []
    for p in paras:
        if isinstance(p, str) or not p.get("c"):
            row, rows = row + rows, 0
            css.append(f"grid-row:{row}")
            row += 1
            continue
        place, shade, lines, *more = p["c"].split(";")
        r, c, rs, cs = (int(x) for x in place.split(","))
        if more:   # the first cell of a table
            row, rows = row + rows, 0
            widths = [float(x) for x in more[1].split(",")]
            left = [round(sum(widths[:k]) * 10) for k in range(len(widths) + 1)]
        rows = max(rows, r + rs)
        side = [x in lines for x in "trbl"]
        css.append(f"grid-area:{row + r}/{left[c] + 1}/{row + r + rs}/{min(160, left[c + cs]) + 1};border-style:{' '.join('solid' if x else 'dotted' for x in side)};"
                   f"border-color:{' '.join('#1f1f1f' if x else 'var(--wd-gridline)' for x in side)}" + ("" if shade == "none" else f";background-color:{WORD_SHADES[shade]}"))
        if cs == 1:
            wide = lambda w: sum(0.27 if re.match(r"[iljI.,:;'|!]", ch) else 0.34 if ch in "ftr()-" else 0.87 if ch in "mwMW" else 0.7 if "A" <= ch <= "Z" else 0.56 for ch in w) * 0.476 + 0.42
            need = max(need, min(1, max(wide(w) for w in re.split(r"[ \n]", p["t"])) / widths[c]))
    return css, round(36 * need + 2.9, 1)


def pc_doc_static(doc, caption=""):
    """A Word Basic page as plain HTML: one <p> for each paragraph. Used for "Predict" questions, solutions, and examples when scripts are off."""
    marks = word_list_marks(doc["paras"])
    grid = word_table_css(doc["paras"])

    def one(k, p):   # a paragraph with a "look", or an "m" list of looks (js/word-course.js), keeps them here
        t = p if isinstance(p, str) else p["t"]
        looks = [] if isinstance(p, str) else [[len(t), p["look"]]] if p.get("look") else p.get("m") or []
        out, at = "", 0
        for n, look in looks:
            if look.startswith("p:"):
                out += word_pic(look)
                at += n
                continue
            cls = " ".join(f"wd-look wd-look-{w}" if w in ("web", "poster", "note") else "wd-" + w.replace(":", "-") for w in look.split())
            out += f'<span class="{esc(cls)}">{esc(t[at:at + n])}</span>' if cls else esc(t[at:at + n])
            at += n
        f = "" if isinstance(p, str) else p.get("f", "")   # the paragraph's own format: see "f" in js/word-course.js
        cls = "".join(" wd-" + w.replace(":", "-").replace(".", "-") for w in f.split()) + (" wd-tight" if marks[k] and "".join(marks[k + 1:k + 2]) else "")
        mark = f' data-mark="{marks[k]}"' if marks[k] else ""
        if not isinstance(p, str) and p.get("c"):
            cls += " wd-cell" + (" is-dark" if p["c"].split(";")[1] in ("darkblue", "black") else "")
        style = f' style="{grid[0][k]}"' if grid else ""
        if "st:toc" in f and "\t" in t:   # a line of the contents list: the tab is a row of dots
            name, number = t.rsplit("\t", 1)
            return f'<p class="wd-p{esc(cls)}"><span class="wd-toc-t">{esc(name)}</span><span class="wd-toc-dots">\t</span><span>{esc(number)}</span></p>'
        return f'<p class="wd-p{esc(cls)}"{mark}{style}>{(out + esc(t[at:])).replace(chr(10), "<br>") or "<br>"}</p>'
    paras = "".join(one(k, p) for k, p in enumerate(doc["paras"]))
    label = f' role="group" aria-label="{esc(caption)}"' if caption else ""
    if doc.get("page") is not None or "\f" in [p if isinstance(p, str) else p["t"] for p in doc["paras"]]:   # Section 8: each page on its own sheet, with its header and footer
        pages, g = [""], doc.get("page") or {}
        for k, p in enumerate(doc["paras"]):
            if (p if isinstance(p, str) else p["t"]) == "\f":
                pages.append("")
            else:
                pages[-1] += one(k, p)
        side = lambda on, n: "".join(f'<div style="text-align:{al}">{esc(str(t))}</div>' for t, al in ((g.get(on, ""), g.get(f"{on}_align", "left")), (n if g.get("number", "").startswith("top" if on == "header" else "bottom") else "", g.get("number", " left").split(" ")[1])) if t)
        info = ", ".join(x for x in ({"a5": "A5", "letter": "Letter"}.get(g.get("size"), "A4"), "landscape" if g.get("orient") == "landscape" else "portrait", f'{g["margins"].capitalize()} margins' if isinstance(g.get("margins"), str) else "") if x) if g.get("size") or g.get("orient") or g.get("margins") else ""
        return (f'<div class="wd-static"{label}>' + (f'<p class="wd-static-info">{esc(info)}</p>' if info else "") + "".join(
            f'<div class="wd-static-page is-page{" is-land" if g.get("orient") == "landscape" else ""}{" has-table" if grid else ""}"><div class="wd-static-hf is-head">{side("header", n)}</div>{body}<div class="wd-static-hf is-foot">{side("footer", n)}</div></div>'
            for n, body in enumerate(pages, 1)) + "</div>")
    return f'<div class="wd-static"{label}><div class="wd-static-page{" has-table" if grid else ""}"{f' style="min-width:{grid[1]}rem"' if grid else ""}>{paras}</div></div>'


def pc_doc_view(doc, caption):
    """A page of Word for IGCSE ICT to look at, not to type on: js/word-igcse.js draws it. Without scripts, only its words show."""
    words = "".join(f'<p class="wd-p">{esc(p if isinstance(p, str) else p["t"]).replace(chr(10), "<br>")}</p>' for p in doc["paras"] if (p if isinstance(p, str) else p["t"]).strip())
    return f'<div class="wd-view" role="group" aria-label="{esc(caption)}" data-wd-view="{esc(json.dumps(doc))}"><div class="wd-static"><div class="wd-static-page">{words}</div></div></div>'


def pc_doc(doc):
    """An example page in a lesson or notes page: js/word-course.js turns it into a page to type on (nothing is saved)."""
    return (f'<div class="wd-example" data-wd-doc="{esc(json.dumps(doc))}">{pc_doc_static({**doc, "page": None} if (doc.get("page") or {}).get("flow") else doc, "Example page")}'
            '<noscript><p class="tool-noscript">The practice page needs JavaScript. Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n')


WD_ICON = ('<svg class="xl-inexcel-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" '
           'stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M6 3h9l4 4v14H6zM15 3v4h4M9 11h7M9 14.5h7M9 18h4"/></svg>')


def pc_in_word(box):
    """The "In Word" box: the "In Excel" box in Word blue, for Microsoft 365 Word."""
    if not box:
        return ""
    return pc_in_excel({"title": "In Word", **box}).replace('class="xl-inexcel"', 'class="xl-inexcel wd-inword"', 1).replace(XL_ICON, WD_ICON, 1)


def ppt_line_class(f, points):
    """The classes for the format of a line, as lineClass() in js/powerpoint-course.js. points: the box has bullets."""
    f = dict(w.split(":") for w in f.split())
    return ((" ppt-plain" if points and "li" in f else f' ppt-lv-{f["lv"]}' if points and "lv" in f else "") + (f' wd-al-{f["al"]}' if "al" in f else "")
            + (f' ppt-ls-{f["ls"].replace(".", "-")}' if "ls" in f else ""))


def ppt_parts(line):
    """The words of a line, with a span for each part that has a look (linesHtml() in js/powerpoint-course.js)."""
    out, at = "", 0
    for n, look in line["m"] or [[len(line["t"]), ""]]:
        bit = esc(line["t"][at:at + n])
        cls = " ".join("wd-ln" if w.startswith("ln:") else ("ppt-" if w.startswith("s:") else "wd-") + w.replace(":", "-") for w in look.split())
        out, at = out + (f'<span class="{cls}">{bit}</span>' if cls else bit), at + n
    return out


def ppt_skin_class(skin, master=""):
    """The classes for the theme and background of a slide, as skinClass() in js/powerpoint-course.js."""
    if not skin:
        return " is-themed ppt-th-plain-1" if master else ""
    th, v, bg, fo = PPT_SKIN.fullmatch(skin).groups()
    return f' is-themed ppt-th-{th or "plain"}-{v or 1}' + (f" ppt-bg-{bg}" if bg else "") + (f" ppt-fo-{fo}" if fo else "")


def ppt_pic_html(p):
    """One picture on a slide, as picHtml() in js/powerpoint-course.js: the part you see, with the whole picture inside it. Places are in cm of a 33.87 x 19.05 slide."""
    if p["pic"] in PPT_ADV_PICS:   # PowerPoint Advanced: the script draws it. Without a script, its name is there
        return (f'<span class="ppt-pic ppa-own" style="left:{p["x"] / 33.87 * 100:.2f}%;top:{p["y"] / 19.05 * 100:.2f}%;width:{p["w"] / 33.87 * 100:.2f}%;height:{p["h"] / 19.05 * 100:.2f}%"><span class="ppa-ownname">{esc(p.get("alt") or PPT_ADV_PICS[p["pic"]])}</span></span>')
    left, top, right, bottom = p.get("crop", (0, 0, 0, 0))
    fw, fh = 100 / (1 - (left + right) / 100), 100 / (1 - (top + bottom) / 100)   # the whole picture, in percent of the part you see
    name, kind = PPT_MEDIA.get(p["pic"], (PPT_PICS.get(p["pic"]), ""))   # a clip shows its first picture, as clipFile() and clipClass() in js/powerpoint-igcse.js
    alt = "" if p.get("deco") else p.get("alt") or f'{name} (this picture has no alt text)'
    folder = "powerpoint-media" if kind else "word-pics" if list(PPT_PICS).index(p["pic"]) < 9 else "powerpoint-pics"
    file = p["pic"] if not kind else "speaker" if kind == "audio" else name.rsplit(".", 1)[0]
    clip = f' ppt-clip is-{kind}{" is-iconoff" if p.get("hs") else ""}' if kind else ""
    return (f'<span class="ppt-pic{clip}" style="left:{p["x"] / 33.87 * 100:.2f}%;top:{p["y"] / 19.05 * 100:.2f}%;width:{p["w"] / 33.87 * 100:.2f}%;height:{p["h"] / 19.05 * 100:.2f}%"><img src="../images/{folder}/{file}.svg" alt="{esc(alt)}" '
            f'style="left:{-fw * left / 100:.2f}%;top:{-fh * top / 100:.2f}%;width:{fw:.2f}%;height:{fh:.2f}%"></span>')


def ppt_outline(kind, w, h):
    """The drawing of a shape, in cm, as outlineOf() in js/powerpoint-course.js."""
    n = lambda v: f"{math.floor(v * 100 + 0.5) / 100:g}"
    r, a, b = min(w, h) / 6, min(w, h / 2), min(h, w / 2)
    corner = lambda x, y: f"A{n(r)} {n(r)} 0 0 1 {n(x)} {n(y)}"
    if kind == "oval":
        return f"M0 {n(h / 2)}A{n(w / 2)} {n(h / 2)} 0 0 1 {n(w)} {n(h / 2)}A{n(w / 2)} {n(h / 2)} 0 0 1 0 {n(h / 2)}Z"
    if kind in ("round", "bubble"):
        tail = f"L{n(w * 0.417)} {n(h)}L{n(w * 0.292)} {n(h * 1.125)}L{n(w * 0.167)} {n(h)}" if kind == "bubble" else ""
        return f"M{n(r)} 0L{n(w - r)} 0{corner(w, r)}L{n(w)} {n(h - r)}{corner(w - r, h)}{tail}L{n(r)} {n(h)}{corner(0, h - r)}L0 {n(r)}{corner(r, 0)}Z"
    points = {"tri": [(w / 2, 0), (w, h), (0, h)], "right": [(0, h / 4), (w - a, h / 4), (w - a, 0), (w, h / 2), (w - a, h), (w - a, h * 0.75), (0, h * 0.75)],
              "down": [(w / 4, 0), (w * 0.75, 0), (w * 0.75, h - b), (w, h - b), (w / 2, h), (0, h - b), (w / 4, h - b)],
              "star": [(x * w, y * h) for x, y in ((0.5, 0), (0.618, 0.382), (1, 0.382), (0.691, 0.618), (0.809, 1), (0.5, 0.764), (0.191, 1), (0.309, 0.618), (0, 0.382), (0.382, 0.382))]}.get(kind, [(0, 0), (w, 0), (w, h), (0, h)])
    return "M" + "L".join(f"{n(x)} {n(y)}" for x, y in points) + "Z"


def ppt_button_path(k, w, h):
    """The sun and the action buttons, as buttonPath() in js/powerpoint-igcse.js."""
    n = lambda v: f"{math.floor(v * 100 + 0.5) / 100 + 0:g}"   # noqa: E731
    p = lambda *l: "M" + "L".join(f"{n(a)} {n(b)}" for a, b in l) + "Z"   # noqa: E731
    x, y, g = w / 2, h / 2, min(w, h) * 0.28
    if k == "sunny":
        out = f"M{n(w * 0.25)} {n(y)}A{n(w / 4)} {n(h / 4)} 0 1 1 {n(w * 0.75)} {n(y)}A{n(w / 4)} {n(h / 4)} 0 1 1 {n(w * 0.25)} {n(y)}Z"
        return out + "".join(p(*((x + w * r * math.sin(a), y - h * r * math.cos(a)) for a, r in ((i * math.pi / 4, 0.5), (i * math.pi / 4 + 0.24, 0.31), (i * math.pi / 4 - 0.24, 0.31)))) for i in range(8))
    sign = {"abnext": p((x - g, y - g), (x - g, y + g), (x + g, y)), "abprev": p((x + g, y - g), (x - g, y), (x + g, y + g)),
            "abfirst": p((x + g, y - g), (x - g * 0.6, y), (x + g, y + g)) + p((x - g, y - g), (x - g, y + g), (x - g * 0.7, y + g), (x - g * 0.7, y - g)),
            "ablast": p((x - g, y - g), (x - g, y + g), (x + g * 0.6, y)) + p((x + g * 0.7, y - g), (x + g * 0.7, y + g), (x + g, y + g), (x + g, y - g)),
            "abhome": p((x, y - g), (x - g, y), (x - g * 0.7, y), (x - g * 0.7, y + g), (x + g * 0.7, y + g), (x + g * 0.7, y), (x + g, y))}.get(k, "")
    return p((0, 0), (w, 0), (w, h), (0, h)) + sign


def ppt_more_outline(o):
    """The drawing of a line, an arrow or a callout, in cm, as outline() and linePath() in js/powerpoint-igcse.js."""
    if o["shape"] == "sunny" or o["shape"].startswith("ab"):
        return ppt_button_path(o["shape"], o["w"], o["h"])
    n = lambda v: f"{math.floor(v * 100 + 0.5) / 100:g}"
    kind, w, h = o["shape"], o["w"], o["h"]
    if kind == "diamond":   # PowerPoint Advanced
        return f"M{n(w / 2)} 0L{n(w)} {n(h / 2)}L{n(w / 2)} {n(h)}L0 {n(h / 2)}Z"
    if kind == "term":
        r = n(min(w, h) / 2)
        return f"M{r} 0L{n(w - min(w, h) / 2)} 0A{r} {r} 0 0 1 {n(w - min(w, h) / 2)} {n(h)}L{r} {n(h)}A{r} {r} 0 0 1 {r} 0Z"
    if kind in ("line", "arrow"):
        a, b = (w if o.get("fx") else 0, h if o.get("fy") else 0), (0 if o.get("fx") else w, 0 if o.get("fy") else h)
        hd, wt = o.get("hd", "end" if kind == "arrow" else ""), o.get("wt", 1.5)
        if not hd:
            return f"M{n(a[0])} {n(a[1])}L{n(b[0])} {n(b[1])}"
        at, start = (a, b) if hd == "start" else (b, a)
        long = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        ux, uy, pen, s = (at[0] - start[0]) / long, (at[1] - start[1]) / long, wt * 0.0353, min(long, max(wt, 2.25) * 4.5 * 0.0353)
        p = lambda back, out: f"{n(at[0] - ux * back - uy * out)} {n(at[1] - uy * back + ux * out)}"
        return f"M{n(start[0])} {n(start[1])}L{p(s, 0)}M{p(pen / 2, 0)}L{p(s, s / 2 - pen / 2)}L{p(s, pen / 2 - s / 2)}Z"
    tx, ty = o.get("tx", 0.292), o.get("ty", 1.125)
    dx, dy, tip = (tx - 0.5) * w, (ty - 0.5) * h, f"{n(tx * w)} {n(ty * h)}"
    if kind == "coval":
        a = math.atan2(dy * w, dx * h)
        at = lambda t: f"{n(w / 2 + w / 2 * math.cos(t))} {n(h / 2 + h / 2 * math.sin(t))}"
        return f"M{at(a + 0.192)}A{n(w / 2)} {n(h / 2)} 0 1 1 {at(a - 0.192)}L{tip}Z"
    r, flat = min(w, h) / 6 if kind == "cround" else 0, abs(dy) >= abs(dx * h / w)
    side = (0 if dy < 0 else 2) if flat else 1 if dx > 0 else 3
    p1, p2 = (7 / 12, 10 / 12) if (dx if flat else dy) > 0 else (2 / 12, 5 / 12)
    bend = lambda x, y: f"A{n(r)} {n(r)} 0 0 1 {n(x)} {n(y)}" if r else ""
    return (f"M{n(r)} 0" + (f"L{n(w * p1)} 0L{tip}L{n(w * p2)} 0" if side == 0 else "") + f"L{n(w - r)} 0{bend(w, r)}" + (f"L{n(w)} {n(h * p1)}L{tip}L{n(w)} {n(h * p2)}" if side == 1 else "") + f"L{n(w)} {n(h - r)}{bend(w - r, h)}"
            + (f"L{n(w * p2)} {n(h)}L{tip}L{n(w * p1)} {n(h)}" if side == 2 else "") + f"L{n(r)} {n(h)}{bend(0, h - r)}" + (f"L0 {n(h * p2)}L{tip}L0 {n(h * p1)}" if side == 3 else "") + f"L0 {n(r)}{bend(r, 0)}Z")


def ppt_line_html(o):
    """A line or an arrow, as inside() in js/powerpoint-igcse.js: its drawing is 1 cm bigger than the line at every side."""
    n, q = lambda v: f"{math.floor(v * 100 + 0.5) / 100:g}", lambda v: f"{math.floor(v / 33.87 * 10000 + 0.5) / 100:g}"
    d, c = ppt_more_outline(o), PPT_PAINTS[o.get("line", "deep")]
    said = ' aria-hidden="true"' if o.get("deco") else f' role="img" aria-label="{esc(o.get("alt") or PPT_MORE_SHAPES[o["shape"]][0])}"'
    return (f'<span class="ppt-pic ppt-shape ppt-sh-{o["shape"]}" style="left:{o["x"] / 33.87 * 100:.2f}%;top:{o["y"] / 19.05 * 100:.2f}%;width:{o["w"] / 33.87 * 100:.2f}%;height:{o["h"] / 19.05 * 100:.2f}%">'
            f'<svg class="ppt-lineart" viewBox="-1 -1 {n(o["w"] + 2)} {n(o["h"] + 2)}"{said} style="left:{q(-1)}cqw;top:{q(-1)}cqw;width:{q(o["w"] + 2)}cqw;height:{q(o["h"] + 2)}cqw"><path class="ppt-hit" d="{d}"/>'
            f'<path d="{d}" fill="{c}" stroke="{c}" stroke-width="{o.get("wt", 1.5) * 0.0353:.2f}" stroke-linejoin="round"/></svg></span>')


def ppt_cell_style(o, r, c):
    """The shading and the vertical alignment of a cell, as cellStyle() in js/powerpoint-igcse.js."""
    back, v = PPT_PAINTS.get(o["sh"][r][c], "") if "sh" in o else "", o["va"][r][c] if "va" in o else ""
    light = sum(int(back[i:i + 2], 16) * k for i, k in ((1, 0.299), (3, 0.587), (5, 0.114))) >= 140 if back else True
    style = (f'background:{back};color:{"#1f1f1f" if light else "#ffffff"};' if back else "") + (f'align-content:{"center" if v == "m" else "end"}' if v else "")
    return f' style="{style}"' if style else ""


def ppt_shape_html(o):
    """One shape or text box on a slide, as picHtml() and shapeInside() in js/powerpoint-course.js. What is left out has its usual value."""
    if o["shape"] in ("line", "arrow"):
        return ppt_line_html(o)
    kind, text = o["shape"], o["shape"] == "text"
    name, (left, top, right, bottom) = (PPT_SHAPES | PPT_MORE_SHAPES)[kind]
    fill, line, size, words = o.get("fill", "" if text else "teal"), o.get("line", "" if text else "deep"), o.get("ts", 18), o.get("text", "")
    w, h = o["w"], o.get("h", 1.2)   # a text box is as high as its words: the page script knows how high, and nothing is drawn around it here
    colour = PPT_PAINTS[o["tc"]] if o.get("tc") else "inherit" if text else "#ffffff"
    said = ' aria-hidden="true"' if words.strip() else f' role="img" aria-label="{name}"'
    if o.get("deco") or o.get("alt"):
        said = ' aria-hidden="true"' if o.get("deco") else f' role="img" aria-label="{esc(o["alt"])}"'
    drawing = (f'<svg viewBox="0 0 {w:g} {h:g}"{said}><path d="{ppt_more_outline(o) if kind in PPT_MORE_SHAPES else ppt_outline(kind, w, h)}" fill="{PPT_PAINTS[fill] if fill else "none"}" stroke="{PPT_PAINTS[line] if line else "none"}" '
               f'stroke-width="{o.get("wt", 1.5) * 0.0353:.2f}" stroke-linejoin="round"/></svg>') if fill or line else ""
    return (f'<span class="ppt-pic ppt-shape ppt-sh-{kind}" style="left:{o["x"] / 33.87 * 100:.2f}%;top:{o["y"] / 19.05 * 100:.2f}%;width:{w / 33.87 * 100:.2f}%;height:{h / 19.05 * 100:.2f}%">{drawing}'
            f'<span class="ppt-otext" style="left:{left * 100:g}%;top:{top * 100:g}%;width:{(right - left) * 100:.4g}%;height:{(bottom - top) * 100:.4g}%;font-size:{size / 9.6:.2f}cqw;font-weight:{700 if o.get("b") else 400};color:{colour}">'
            f'<span>{esc(words).replace(chr(10), "<br>")}</span></span></span>')


def ppt_row_heights(o):
    """The heights of the rows of a table in cm, as rowHeights() and wrapped() in js/powerpoint-course.js."""
    size, out = o.get("ts", 18), []
    for r, row in enumerate(o["table"]):
        em, room, most = size * 0.0353 * (1.08 if o.get("hr", True) and not r else 1.02), max(0.5, o["w"] / len(row) - 0.5), 1
        wide = lambda t: sum(0.3 if re.match(r"[iljtfrI.,:;'!|()\[\] ]", c) else 0.86 if re.match(r"[mwMW@%]", c) else 0.64 if re.match(r"[A-Z]", c) else 0.54 for c in t) * em
        for cell in row:
            count = 0
            for part in cell.split("\n"):
                line = None
                for word in part.split(" "):
                    if line is not None and wide(f"{line} {word}") > room:
                        count, line = count + 1, word
                    else:
                        line = word if line is None else f"{line} {word}"
                count += 1
            most = max(most, count)
        out.append(max(o.get("rh", 1.03), most * size * 0.0353 * 1.2 + 0.26))
    return out


def ppt_table_html(o):
    """One table on a slide, as picHtml() and tableInside() in js/powerpoint-course.js."""
    rows, head, heights = o["table"], o.get("hr", True), ppt_row_heights(o)
    high, al = sum(heights), o.get("al", "l" * len(o["table"][0]))
    body = ""
    for r, row in enumerate(rows):
        top = head and not r
        cls = " is-head" if top else "" if (r - (1 if head else 0)) % 2 else " is-band"
        body += f'<span role="row" class="ppt-tr{cls}" style="height:{heights[r] / high * 100:.2f}%">' + "".join(
            f'<span role="{"columnheader" if top else "cell"}" class="ppt-td is-{al[c]}"{ppt_cell_style(o, r, c)}>{esc(t).replace(chr(10), "<br>")}</span>' for c, t in enumerate(row)) + "</span>"
    return (f'<span class="ppt-pic ppt-table" style="left:{o["x"] / 33.87 * 100:.2f}%;top:{o["y"] / 19.05 * 100:.2f}%;width:{o["w"] / 33.87 * 100:.2f}%;height:{high / 19.05 * 100:.2f}%">'
            f'<span class="ppt-tgrid ppt-ts-{o.get("st", "medium")}" role="table" aria-label="{esc(o.get("alt") or f"Table {o['id']}")}" style="font-size:{o.get("ts", 18) / 9.6:.2f}cqw">{body}</span></span>')


def ppt_text_wide(t, em):
    """About how wide words are in cm, as textWide() in js/powerpoint-course.js."""
    return sum(0.3 if re.match(r"[iljtfrI.,:;'!|()\[\] ]", c) else 0.86 if re.match(r"[mwMW@%]", c) else 0.64 if re.match(r"[A-Z]", c) else 0.54 for c in t) * em


def ppt_axis(o, nums):
    """The scale of a chart: (lowest, highest, step, marks). As axisOf() in js/powerpoint-igcse.js."""
    nice = lambda v: (lambda p: (1 if v / p <= 1.0001 else 2 if v / p <= 2.0001 else 5 if v / p <= 5.0001 else 10) * p)(10 ** math.floor(math.log10(v) + 1e-9))   # noqa: E731
    rows = [[v for v in r if v is not None] for r in nums]
    most = max([0, *((sum(r) if o["chart"] in ("stack", "sbar") else max([0, *r])) for r in rows)])
    lo = o.get("mn", 0)
    hi = o["mx"] if o.get("mx", 0) > lo else 0
    step = o.get("mu") or nice(max((hi or max(most, lo)) - lo, 1e-6) / 5)
    hi = hi or lo + max(1, math.ceil((most - lo) / step - 1e-9)) * step
    marks, k = [], 0
    while lo + k * step <= hi + 1e-9 and k <= 50:
        marks.append(math.floor((lo + k * step) * 100 + 0.5) / 100)
        k += 1
    return lo, hi, step, marks


def ppt_is_plot(o):
    """A chart with parts that only PowerPoint for IGCSE ICT has. As isPlot() in js/powerpoint-igcse.js."""
    return o["chart"] != "pie" and (o["chart"] != "column" or any(o.get(k) not in (None, "") for k in ("ct", "vt", "mn", "mx", "mu", "lp", "lg")))


def ppt_legend(o, out, txt, names, w, top, end, cut, wide, em):
    """A legend on the right or at the top. As legend() in js/powerpoint-igcse.js: what is left for the chart (width, top)."""
    num = lambda v: f"{math.floor(v * 100 + 0.5) / 100:g}"   # noqa: E731

    def one(i, x, y, t):
        out.append(f'<rect class="ppt-c{i + 1}" x="{num(x)}" y="{num(y - 0.42)}" width="0.42" height="0.42"/>')
        txt(x + 0.58, y, t, "start")
    if o["lg"] == "r":
        words = [cut(t, w * 0.4, em) for t in names]
        long = 0.58 + max(wide(t, em) for t in words)
        y = (top + end - len(words) * 0.85) / 2 + 0.6
        for i, t in enumerate(words):
            one(i, w - 0.2 - long, y + i * 0.85, t)
        return w - long - 0.5, top
    rows, sizes = [[]], [0]
    for i, t in enumerate(names):
        t = cut(t, w - 1.6, em)
        a = 1.1 + wide(t, em)
        if rows[-1] and sizes[-1] + a > w - 0.2:
            rows.append([])
            sizes.append(0)
        rows[-1].append((t, i, a))
        sizes[-1] += a
    for n, line in enumerate(rows):
        x = (w - sizes[n]) / 2
        for t, i, a in line:
            one(i, x, top + 0.6 + n * 0.85, t)
            x += a
    return w, top + len(rows) * 0.85 + 0.1


def ppt_is_pie(o):
    """A pie with parts that only PowerPoint for IGCSE ICT has. As isPie() in js/powerpoint-igcse.js."""
    return o["chart"] == "pie" and any(o.get(k) for k in ("lc", "lp", "lg", "ex"))


def ppt_pie(o, out, txt, nums, names, w, top, end, cut, wide, em):
    """The sectors and their labels. As pie() in js/powerpoint-igcse.js, with the same names."""
    num = lambda v: f"{math.floor(v * 100 + 0.5) / 100:g}"   # noqa: E731
    says, at, lh = o.get("lc") or {"value": "v", "percent": "p"}.get(o.get("lab", ""), ""), o.get("lp", "out"), em * 1.2
    ex, vals = [v / 100 for v in o.get("ex", [0] * len(nums))], [r[0] or 0 for r in nums]
    total, start, said = sum(vals), 0, []
    for i, v in enumerate(vals):
        parts = [num(v)] * ("v" in says) + [f"{math.floor(v / total * 100 + 0.5)}%"] * ("p" in says)
        said.append([t for t in (cut(names[i].strip(), w * 0.3, em) if "n" in says else "", ", ".join(parts)) if t] if v and says else [])
    wides, rows, outside = [max([0, *(wide(t, em) for t in x)]) for x in said], max(len(x) for x in said), bool(says) and at in ("out", "fit")
    r = max(0.5, min(w / 2 - (max(wides) + 0.4 if outside else 0.2), (end - top) / 2 - (rows * lh + 0.25 if outside else 0.1)) / (1 + max(ex)))
    cx, cy = w / 2, (top + end) / 2
    for i, v in enumerate(vals):
        if not v:
            continue
        to = start + v / total * 2 * math.pi
        mid = (start + to) / 2
        sx, sy = math.sin(mid), -math.cos(mid)
        x, y, high = cx + ex[i] * r * sx, cy + ex[i] * r * sy, len(said[i]) * lh
        p = lambda a: f"{num(x + r * math.sin(a))} {num(y - r * math.cos(a))}"   # noqa: E731, B023
        out.append(f'<circle class="ppt-c{i + 1}" cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}"/>' if v == total else
                   f'<path class="ppt-slice ppt-c{i + 1}" d="M{num(x)} {num(y)}L{p(start)}A{num(r)} {num(r)} 0 {int(to - start > math.pi)} 1 {p(to)}Z"/>')
        deep = r - abs(sx) * wides[i] / 2 - abs(sy) * high / 2 - 0.2
        room = deep > 0 and (to - start) * deep > max(high, abs(sy) * wides[i]) + 0.2
        for j, t in enumerate(said[i]):
            if at == "out" or at == "fit" and not room:
                txt(x + (r + 0.25) * sx, y + (r + 0.25) * sy - high * (1 - sy) / 2 + (j + 0.75) * lh, t, "start" if sx > 0.2 else "end" if sx < -0.2 else "middle")
                continue
            q = r * 0.55 if at == "ctr" else max(deep, r * 0.4)
            out.append(f'<text class="ppt-inlab" x="{num(x + q * sx)}" y="{num(y + q * sy - high / 2 + (j + 0.75) * lh)}" font-size="{num(em)}" text-anchor="middle">{esc(t)}</text>')
        start = to


def ppt_plot(o, w, out, txt, nums, rows, names, top, end, cut, wide, em, cat_lines):
    """The axes, the bars and the axis titles of a chart. As plot() in js/powerpoint-igcse.js, with the same names."""
    num = lambda v: f"{math.floor(v * 100 + 0.5) / 100:g}"   # noqa: E731
    outside = o.get("lp", "ctr" if o["chart"] in ("stack", "sbar") else "out") == "out"
    side, pile, lab = o["chart"] in ("bar", "sbar"), o["chart"] in ("stack", "sbar"), o.get("lab", "")
    lo, hi, _, steps = ppt_axis(o, nums)
    marks, count = [f"{v:g}" if v < 1e6 else str(int(v)) for v in steps], len(names)
    low, tall = (o.get("vt"), o.get("ct")) if side else (o.get("ct"), o.get("vt"))
    x0, x1, low_y = 0.95 if tall else 0.25, w - 0.2, end - 0.12
    fit = lambda v: max(lo, min(hi, v))   # noqa: E731

    def rect(j, a, b, c, d):
        if c > 0.004 and d > 0.004:
            out.append(f'<rect class="ppt-c{j + 1}" x="{num(a)}" y="{num(b)}" width="{num(c)}" height="{num(d)}"/>')

    def grid(i, d):
        out.append(f'<path class="ppt-gridline{"" if i else " is-axis"}" d="{d}"/>')

    def in_lab(a, b, v):
        out.append(f'<text class="ppt-inlab" x="{num(a)}" y="{num(b)}" font-size="{num(em)}" text-anchor="middle">{num(v)}</text>')
    if low:
        end -= 0.85
    if side:
        room = min(w * 0.38, max(wide(r[0].strip(), em) for r in rows))
        cats = [cut(r[0].strip(), room + 0.01, em) for r in rows]
        x0 += room + 0.15
        x1 -= max(wide("" if v is None else num(v), em) for r in nums for v in r) + 0.2 if lab and outside else wide(marks[-1], em) / 2
        end -= 0.86
        top += 0.2
        along = lambda v: x0 + (fit(v) - lo) / (hi - lo) * (x1 - x0)   # noqa: E731
        band = (end - top) / len(rows)
        thick = band * 0.66 / (1 if pile else count)
        for i, v in enumerate(steps):
            grid(i, f"M{num(along(v))} {num(top)}V{num(end)}")
            txt(along(v), end + 0.72, marks[i], "middle")
        for i, r in enumerate(nums):
            foot, total = end - band * (i + 0.17), 0
            for j, v in enumerate(r):
                if v is None:
                    continue
                a, b, y1 = along(total if pile else lo), along(total + v if pile else v), foot - thick * (1 if pile else j + 1)
                total += v
                rect(j, a, y1, b - a, thick * (1 if pile or count == 1 else 0.92))
                if lab and outside:
                    txt(b + 0.15, y1 + thick / 2 + em * 0.36, num(v), "start")
                elif lab and b - a > wide(num(v), em):
                    in_lab(b - wide(num(v), em) / 2 - 0.12 if o.get("lp") == "in" else (a + b) / 2, y1 + thick / 2 + em * 0.36, v)
            txt(x0 - 0.15, end - band * (i + 0.5) + em * 0.36, cats[i], "end")
    else:
        x0 += max(wide(t, em) for t in marks) + 0.15
        band = (x1 - x0) / len(rows)
        bar, under = band * 0.66 / (1 if pile else count), cat_lines(band)
        end -= max(len(x) for x in under) * 0.76 + 0.1
        top += 0.85 if lab and outside else 0.35
        up = lambda v: end - (fit(v) - lo) / (hi - lo) * (end - top)   # noqa: E731
        for i, v in enumerate(steps):
            grid(i, f"M{num(x0)} {num(up(v))}H{num(x1)}")
            txt(x0 - 0.15, up(v) + em * 0.36, marks[i], "end")
        for i, r in enumerate(nums):
            total = 0
            for j, v in enumerate(r):
                if v is None:
                    continue
                a, b, left = up(total if pile else lo), up(total + v if pile else v), x0 + band * (i + 0.17) + (0 if pile else bar * j)
                total += v
                rect(j, left, b, bar * (1 if pile or count == 1 else 0.92), a - b)
                if lab and outside:
                    txt(left + bar / 2, b - 0.2, num(v), "middle")
                elif lab and a - b > em:
                    in_lab(left + bar / 2, b + em * 0.95 if o.get("lp") == "in" else (a + b) / 2 + em * 0.36, v)
            for j, t in enumerate(under[i]):
                txt(x0 + band * (i + 0.5), end + 0.72 + j * 0.76, t, "middle")
    if low:
        txt((x0 + x1) / 2, low_y, cut(low, x1 - x0, em), "middle")
    if tall:
        y = (top + end) / 2
        out.append(f'<text x="0.75" y="{num(y)}" font-size="{num(em)}" text-anchor="middle" transform="rotate(-90 0.75 {num(y)})">{esc(cut(tall, end - top + 1.2, em))}</text>')


def ppt_axis_words(o, nums):
    """What a screen reader says about the axes. As axisWords() in js/powerpoint-igcse.js."""
    names = [r[0].strip() for r in o["data"][1:]]
    more = (f'; data labels: {PPT_LABEL_PLACES[o["lp"]]}' if o.get("lp") and (o.get("lab") or o.get("lc")) else "") + (f'; legend: {"Right" if o["lg"] == "r" else "Top"}' if o.get("lg") and o.get("leg", True) else "") \
        + ("; pulled out: " + ", ".join(f"{t} {v}%" for t, v in zip(names, o["ex"]) if v) if o.get("ex") else "")
    if not ppt_is_plot(o):
        return more
    num = lambda v: f"{math.floor(v * 100 + 0.5) / 100:g}"   # noqa: E731
    lo, hi, step, _ = ppt_axis(o, nums)
    return more + (f'; title of the category axis: {o["ct"]}' if o.get("ct") else "") + (f'; title of the value axis: {o["vt"]}' if o.get("vt") else "") + (f"; value axis from {num(lo)} to {num(hi)} in steps of {num(step)}" if any(k in o for k in ("mn", "mx", "mu")) else "")


def ppt_chart_html(o):
    """One chart on a slide, as picHtml() and chartInside() in js/powerpoint-course.js. The names are the same there."""
    def num(t):
        t = t.strip()
        t = t.replace(",", "") if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", t) else t
        return float(t) if re.fullmatch(r"\d+(\.\d+)?", t) else None

    def cut(t, room, em):
        if wide(t, em) <= room:
            return t
        while len(t) > 1 and wide(t + "\u2026", em) > room:
            t = t[:-1]
        return t.strip() + "\u2026"

    def cat_lines(band):
        """The categories, in one or two lines."""
        under = []
        for r in rows:
            line = [""]
            for t in r[0].split() or [""]:
                longer = f"{line[-1]} {t}" if line[-1] else t
                if line[-1] and len(line) < 2 and wide(longer, ct) > band - 0.15:
                    line.append(t)
                else:
                    line[-1] = longer
            under.append([cut(t, band - 0.1, ct) for t in line])
        return under

    n = lambda v: f"{math.floor(v * 100 + 0.5) / 100:g}"
    wide, ct, big, w, h, pie, rows, lab = ppt_text_wide, 18 * 0.0353, 24 * 0.0353, o["w"], o["h"], o["chart"] == "pie", o["data"][1:], o.get("lab", "")
    series = [t.strip() or f"Series {i}" for i, t in enumerate(o["data"][0][1:2 if pie else None], 1)]
    names, out, top, end = [r[0] for r in rows] if pie else series, [], 0.2, h - 0.15
    title = o["title"] if o.get("title") is not None else (pie or len(o["data"][0]) == 2) and o["data"][0][1].strip() or "Chart Title"
    txt = lambda x, y, t, at, em=ct: out.append(f'<text x="{n(x)}" y="{n(y)}" font-size="{n(em)}" text-anchor="{at}">{esc(t)}</text>')
    nums = [[num(t) for t in r[1:2 if pie else None]] for r in rows]
    values = [v for r in nums for v in r if v is not None]
    most = max([0, *values])
    if title:
        txt(w / 2, 1, cut(title, w - 0.4, big), "middle", big)
        top = 1.45
    if o.get("leg", True) and o.get("lg"):
        w, top = ppt_legend(o, out, txt, names, w, top, end, cut, wide, ct)
    elif o.get("leg", True):
        lines, long = [[]], [0]
        for i, t in enumerate(names, 1):
            t = cut(t, w - 1.6, ct)
            a = 1.1 + wide(t, ct)
            if lines[-1] and long[-1] + a > w - 0.2:
                lines.append([])
                long.append(0)
            lines[-1].append((t, i, a))
            long[-1] += a
        end -= len(lines) * 0.85 + 0.1
        for k, line in enumerate(lines):
            x, y = (w - long[k]) / 2, end + 0.7 + k * 0.85
            for t, i, a in line:
                out.append(f'<rect class="ppt-c{i}" x="{n(x)}" y="{n(y - 0.42)}" width="0.42" height="0.42"/>')
                txt(x + 0.58, y, t, "start")
                x += a
    if not most:
        txt(w / 2, (top + end) / 2, "No numbers yet", "middle")
    elif ppt_is_pie(o):
        ppt_pie(o, out, txt, nums, names, w, top, end, cut, wide, ct)
    elif pie:
        total = sum(values)
        said = ["" if not lab or not r[0] else f"{math.floor(r[0] / total * 100 + 0.5)}%" if lab == "percent" else n(r[0]) for r in nums]
        side = max(wide(t, ct) for t in said) + 0.4 if lab else 0.2
        big_r, cx, cy, start = max(0.5, min(w / 2 - side, (end - top) / 2 - (0.85 if lab else 0.1))), w / 2, (top + end) / 2, 0
        for i, r in enumerate(nums, 1):
            if not r[0]:
                continue
            to = start + r[0] / total * 2 * math.pi
            (ax, ay), (zx, zy), (mx, my) = ((cx + q * math.sin(a), cy - q * math.cos(a)) for a, q in ((start, big_r), (to, big_r), ((start + to) / 2, big_r + 0.25)))
            mid = (start + to) / 2
            out.append(f'<circle class="ppt-c{i}" cx="{n(cx)}" cy="{n(cy)}" r="{n(big_r)}"/>' if r[0] == total else
                       f'<path class="ppt-slice ppt-c{i}" d="M{n(cx)} {n(cy)}L{n(ax)} {n(ay)}A{n(big_r)} {n(big_r)} 0 {int(to - start > math.pi)} 1 {n(zx)} {n(zy)}Z"/>')
            if said[i - 1]:
                txt(mx, my + ct * 0.36 * (1 - math.cos(mid)), said[i - 1], "start" if math.sin(mid) > 0.2 else "end" if math.sin(mid) < -0.2 else "middle")
            start = to
    elif ppt_is_plot(o):
        ppt_plot(o, w, out, txt, nums, rows, names, top, end, cut, wide, ct, cat_lines)
    else:
        raw = most / 5
        p = 10 ** math.floor(math.log10(raw) + 1e-9)
        f = raw / p
        step = (1 if f <= 1.0001 else 2 if f <= 2.0001 else 5 if f <= 5.0001 else 10) * p
        high = math.ceil(most / step - 1e-9)
        marks = [n(k * step) for k in range(high + 1)]
        x0, x1 = 0.4 + max(wide(t, ct) for t in marks), w - 0.2
        band = (x1 - x0) / len(rows)
        bar = band * 0.66 / len(names)
        under = cat_lines(band)
        end -= max(len(x) for x in under) * 0.76 + 0.1
        top += 0.85 if lab else 0.35
        up = lambda v: end - v / (high * step) * (end - top)
        for i, t in enumerate(marks):
            y = up(i * step)
            out.append(f'<path class="ppt-gridline{"" if i else " is-axis"}" d="M{n(x0)} {n(y)}H{n(x1)}"/>')
            txt(x0 - 0.15, y + ct * 0.36, t, "end")
        for i, r in enumerate(nums):
            for j, v in enumerate(r):
                if v is None:
                    continue
                x = x0 + band * (i + 0.17) + bar * j
                out.append(f'<rect class="ppt-c{j + 1}" x="{n(x)}" y="{n(up(v))}" width="{n(bar * (0.92 if len(names) > 1 else 1))}" height="{n(end - up(v))}"/>')
                if lab:
                    txt(x + bar / 2, up(v) - 0.2, n(v), "middle")
            for j, t in enumerate(under[i]):
                txt(x0 + band * (i + 0.5), end + 0.72 + j * 0.76, t, "middle")
    words = o.get("alt") or f'{(PPT_MORE_CHARTS | PPT_CHARTS)[o["chart"]]} chart{", " + title if title else ""}: ' + "; ".join(
        (r[0].strip() or "no name") + " " + ", ".join((f"{s} " if len(series) > 1 else "") + (r[i].strip() or "nothing") for i, s in enumerate(series, 1)) for r in rows) + ppt_axis_words(o, nums)
    said = ' aria-hidden="true"' if o.get("deco") else f' role="img" aria-label="{esc(words)}"'
    return (f'<span class="ppt-pic ppt-chart" style="left:{o["x"] / 33.87 * 100:.2f}%;top:{o["y"] / 19.05 * 100:.2f}%;width:{o["w"] / 33.87 * 100:.2f}%;height:{h / 19.05 * 100:.2f}%">'
            f'<svg viewBox="0 0 {o["w"]:g} {h:g}"{said}>{"".join(out)}</svg></span>')


def ppt_linked(p, html):
    """An object with a link has a small sign, as linkedPic() in js/powerpoint-igcse.js."""
    return html if "ln" not in p else html.replace('class="ppt-otext"', 'class="ppt-otext is-linked"', 1) if p.get("lt") else html.replace('class="ppt-pic', 'class="ppt-pic is-linked', 1)


def ppt_foot_html(slide, n):
    """The footer and the number of a slide (Section 9): the same as footHtml() in js/powerpoint-course.js."""
    return (f'<span class="ppt-foot">{esc(slide["footer"])}</span>' if slide.get("footer") else "") + (f'<span class="ppt-foot is-number">{n}</span>' if slide.get("number") else "")


def ppt_slide_html(slide, n):
    """The boxes of slide n as plain HTML: the same as slideHtml() in js/powerpoint-course.js."""
    out = ""
    held = {p.get("box") for p in slide.get("pics", []) if "shape" not in p}   # a box with a picture in it is not drawn
    for b in (b for b in PPT_LAYOUTS[slide["layout"]] if b not in held):
        lines = ppt_lines(slide.get(b, ""))
        empty = not "".join(x["t"] for x in lines).strip()
        text = "".join(f'<span class="ppt-line{"" if x["t"].strip() else " is-empty"}{ppt_line_class(x["f"], b.startswith("body") and slide["layout"] != "section")}">{ppt_parts(x) or "<br>"}</span>' for x in lines)
        out += f'<span class="ppt-box ppt-box-{b} ppt-in-{slide["layout"]}{" is-empty" if empty else ""}">' + ("" if empty else f'<span class="ppt-text">{text}</span>') + "</span>"
    return out + "".join(ppt_linked(p, ppt_shape_html(p)) if "shape" in p else ppt_table_html(p) if "table" in p else ppt_chart_html(p) if "chart" in p else ppt_linked(p, ppt_pic_html(p)) for p in slide.get("pics", [])) + ppt_foot_html(slide, n)


def pc_deck_static(deck, caption=""):
    """The slides of a PowerPoint Basic step as pictures made of HTML, with a number under each. Used for questions, solutions, and examples when scripts are off."""
    label = f' role="group" aria-label="{esc(caption)}"' if caption else ""
    one = len(deck["slides"]) == 1
    master = f' data-ppt-ma="{esc(deck["master"])}"' if deck.get("master") else ""   # showMasters() in js/powerpoint-igcse.js gives the slide the look of its master
    return (f'<div class="ppt-static{" is-one" if one else ""}"{label}>' + "".join(
        f'<div class="ppt-static-item"><div class="ppt-slide{ppt_skin_class(s.get("skin", ""), deck.get("master"))}"{master}>{ppt_slide_html(s, n)}</div>' + ("" if one else f'<p class="ppt-static-n{" is-cut" if s.get("hidden") else ""}">Slide {n}</p>') + "</div>"
        for n, s in enumerate(deck["slides"], 1)) + "</div>\n")


def pc_circuit(spec):
    """A circuit in a lesson or notes page, drawn by js/logic-course.js (see "circuit" at the top of that file)."""
    if not spec:
        return ""
    return (f'<div class="lb-live" data-lb-circuit="{esc(json.dumps(spec))}"><noscript><p class="tool-noscript">The circuit needs JavaScript. '
            'Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n')


def pc_flowart(step):
    """The flowcharts of a lesson or notes step, drawn by js/flowchart-course.js: "chart" (it does not move), "grow" (drawn one symbol at a time, with reasons),
    "watch" (it runs), "tree" (a structure diagram: still, one level at a time with "why", or with boxes to fill in), "sort" (parts to put in groups)
    and "stages" (a search or a sort with number cards: an animation, or with "task" the stages to write)."""
    return "".join(f'<div data-fa-{attr}="{esc(json.dumps(step[key], ensure_ascii=False))}"><noscript><p class="tool-noscript">The flowchart needs JavaScript. '
                   'Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n'
                   for key, attr in (("chart", "still"), ("grow", "grow"), ("watch", "watch"), ("tree", "tree"), ("sort", "sort"), ("stages", "stages")) if isinstance(step.get(key), dict))


def pc_flow_practice(part):
    """The start of a practice task in the Flowcharts notes: a board to draw on ("flow" and "checks", as in a lesson)."""
    if part.get("tree") or part.get("sort") or part.get("stages"):   # Flowcharts Advanced: a structure diagram to finish, parts to sort, or stages to write
        return f'<div>{pc_flowart(part)}<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p></div></div>'
    return f'<div data-fa-practice="{esc(json.dumps({"flow": part["flow"], "checks": part["checks"]}, ensure_ascii=False))}"></div>'


def pc_logic_table(spec):
    """A truth table to fill in by tapping (js/logic-course.js)."""
    return (f'<div class="lb-fill" data-lb-table="{esc(json.dumps(spec))}"><noscript><p class="tool-noscript">The truth table needs JavaScript. '
            'Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n')


def pc_logic_write(spec):
    """An expression to write, by typing or by tapping word tiles (js/logic-course.js)."""
    return (f'<div class="lb-write" data-lb-write="{esc(json.dumps(spec))}"><noscript><p class="tool-noscript">This question needs JavaScript. '
            'Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n')


def pc_logic_practice(part):
    """The start of a practice task in the notes: a board ("logic" and "checks"), a truth table ("table") or an expression to write ("write")."""
    if part.get("write"):
        return (pc_circuit(part.get("circuit")) + pc_logic_write(part["write"])
                + '<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p></div>')
    if part.get("table"):
        return (pc_circuit(part.get("circuit")) + pc_logic_table(part["table"])
                + '<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p></div>')
    return pc_circuit(part.get("circuit")) + f'<div data-lb-practice="{esc(json.dumps({"logic": part["logic"], "checks": part["checks"]}))}"></div>'


def pc_deck(deck):
    """Example slides in a lesson or notes page: js/powerpoint-course.js turns them into slides to work on (nothing is saved)."""
    return (f'<div class="ppt-example" data-ppt-deck="{esc(json.dumps(deck))}">{pc_deck_static(deck, "Example slides")}'
            '<noscript><p class="tool-noscript">The practice slides need JavaScript. Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n')


def pc_base(base):
    """An example database in a lesson or notes page: js/access-course.js turns it into a window to work in (nothing is saved)."""
    return (f'<div class="acc-example" data-acc-base="{esc(json.dumps(base))}">{pc_base_static(base)}'
            '<noscript><p class="tool-noscript">The practice database needs JavaScript. Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n')


def acc_value(kind, v, fmt=""):
    """A value as Access shows it: the same as showValue() in js/access-course.js."""
    if kind == "yesno":
        return "Yes" if v else "No"
    if v is None:
        return ""
    if fmt == "Fixed":
        return f"{v:.2f}"
    if fmt == "Standard":
        return f"{v:,.2f}"
    if kind == "date" and ":" in v:   # a time (Access Intermediate)
        return v
    if kind == "date" and fmt:
        day = date.fromisoformat(v)
        return f"{day:%A}, {day.day} {day:%B %Y}" if fmt == "Long Date" else f"{day:%d-%b-%y}"
    if kind == "money":
        return f'{"-" if v < 0 else ""}{next((c for c in "£€¥" if c in fmt), "€" if fmt == "Euro" else "$")}{abs(v):,.2f}'
    if kind == "date":
        y, m, d = v.split("-")
        return f'{int(d)}-{("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")[int(m) - 1]}-{y}'
    return str(v)


def pc_base_static(base):
    """The tables of an Access Basic step as plain HTML. Used for questions, solutions, and examples when scripts are off."""
    out = ""
    for t in base.get("board", {}).get("tables", []):   # Access Advanced: a design board
        out += f'<p class="acc-staticname">{esc(t["name"])}</p><ul>' + "".join(f"<li>{esc(f if isinstance(f, str) else f[0])}</li>" for f in t.get("fields", [])) + "</ul>\n"
    if base.get("board", {}).get("list") and not base["board"].get("tables"):
        out += "<p>Fields: " + esc(", ".join(base["board"]["list"])) + "</p>\n"
    for t in base["tables"]:
        t = {**t, "rows": t["rows"][:12]} if base.get("lab") and len(t.get("rows", [])) > 12 else t   # Access Expert: some tables are long
        if t.get("view") == "design":   # a table in Design View: a row for each field, and the settings that were changed
            key, rows = t.get("key", next((f[0] for f in t["fields"] if f[1] == "auto"), None)), ""
            for f in t["fields"]:
                x = f[2] if len(f) > 2 else {}
                notes = ["Primary key"] * (f[0] in key if isinstance(key, list) else f[0] == key) + [f"Field Size: {x.get('size')}"] * ("size" in x) + [f"Format: {x.get('format')}"] * bool(x.get("format"))
                notes += [f"{k}: {x[p]}" for p, k in (("default", "Default Value"), ("rule", "Validation Rule"), ("message", "Validation Text")) if x.get(p)] + ["Required: Yes"] * bool(x.get("required"))
                notes += [f'List: {"; ".join(x["list"])}', f'Limit to List: {"Yes" if x.get("only") else "No"}'] if x.get("list") else []
                rows += f'<tr><td>{esc(f[0])}</td><td>{BASE_TYPES[f[1]]}</td><td>{esc(", ".join(notes))}</td><td>{esc(x.get("desc", ""))}</td></tr>'
            out += (f'<p class="acc-staticname">{esc(t["name"])} in Design View</p><div class="acc-staticbox"><table class="acc-static" aria-label="Design of the table {esc(t["name"])}"><thead><tr>'
                    + "".join(f'<th scope="col">{h}</th>' for h in ("Field Name", "Data Type", "Settings", "Description")) + f"</tr></thead><tbody>{rows}</tbody></table></div>\n")
            continue
        head = "".join(f'<th scope="col">{esc(f[0])}</th>' for f in t["fields"])
        rows = "".join("<tr>" + "".join(f'<td class="acc-{f[1]}">{esc(acc_value(f[1], v, (f[2] if len(f) > 2 else {}).get("format", "")))}</td>' for f, v in zip(t["fields"], r)) + "</tr>" for r in t.get("rows", []))
        out += f'<p class="acc-staticname">{esc(t["name"])}</p><div class="acc-staticbox"><table class="acc-static" aria-label="{esc(t["name"])} table"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>\n'
    for q in [q for q in base.get("queries", []) if q.get("grid")]:   # a query: its design grid, one column for each field
        grid = [(c[0], c[1] if len(c) > 1 else {}) for c in q["grid"]]
        lines = [("Field", [f"{f}: {x['calc']}" if "calc" in x else f for f, x in grid]), ("Table", ["" if "calc" in x else x.get("table", q["of"] if isinstance(q["of"], str) else q["of"][0]) for f, x in grid]), ("Sort", [x.get("sort", "") for f, x in grid]), ("Show", ["Yes" if x.get("show", True) else "No" for f, x in grid]), ("Criteria", [x.get("criteria", "") for f, x in grid])]
        lines += [("or", [x.get("or", "") for f, x in grid])] if any(x.get("or") for f, x in grid) else []
        rows = "".join(f'<tr><th scope="row">{h}:</th>' + "".join(f"<td>{esc(v)}</td>" for v in vals) + "</tr>" for h, vals in lines)
        out += f'<p class="acc-staticname">{esc(q["name"])} in Design View</p><div class="acc-staticbox"><table class="acc-static" aria-label="Design grid of the query {esc(q["name"])}"><tbody>{rows}</tbody></table></div>\n'
    if base.get("relate") and base.get("relations"):   # the relationships in words
        out += '<p class="acc-staticname">Relationships</p><ul>' + "".join(f'<li>{esc(x[0])}.{esc(x[1])} to {esc(x[2])}.{esc(x[3])}, one to many, referential integrity {"on" if x[4:] == [True] else "off"}</li>' for x in base["relations"]) + "</ul>\n"
    if base.get("lab"):   # Access Expert: SQL and code as text
        for x in [*base.get("queries", []), *base.get("modules", [])]:
            out += f'<p class="acc-staticname">{esc(x["name"])}</p><pre class="acx-code">{esc(x.get("sql") or x.get("code", ""))}</pre>\n'
        return out
    if base.get("adv"):
        return out.replace(", one to many, referential", ", referential")
    for f in base.get("forms", []) if base.get("form") else []:   # a form: its title, and its labels with the first record (columnar) or the first five (tabular)
        t = next(t for t in base["tables"] if t["name"] == f["of"])
        names = [x[0] for x in t["fields"]]
        boxes = [(names.index(b[0]), (b[1] if len(b) > 1 else {}).get("label", b[0])) for b in (x if isinstance(x, list) else [x] for x in f.get("boxes", names))]
        val = lambda r, i: esc(acc_value(t["fields"][i][1], r[i], (t["fields"][i][2] if len(t["fields"][i]) > 2 else {}).get("format", "")))
        out += f'<p class="acc-staticname">{esc(f["name"])} (form)</p><div class="acc-form"><p class="acc-viewtitle">{esc(f.get("title", f["name"]))}</p>'
        if f.get("layout") == "tabular":
            out += '<div class="acc-staticbox"><table class="acc-static"><thead><tr>' + "".join(f'<th scope="col">{esc(l)}</th>' for i, l in boxes) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{val(r, i)}</td>" for i, l in boxes) + "</tr>" for r in t.get("rows", [])[:5]) + "</tbody></table></div></div>\n"
        else:
            out += "<dl>" + "".join(f'<div><dt>{esc(l)}</dt><dd>{val(t["rows"][0], i) if t.get("rows") else ""}</dd></div>' for i, l in boxes) + f'</dl><p class="acc-viewnote">Record 1 of {len(t.get("rows", []))}</p></div>\n'
    for r in base.get("reports", []) if base.get("report") else []:   # a report: its title, its headings, and its design in words
        src = r["of"] if any(t["name"] == r["of"] for t in base["tables"]) else next(q for q in base["queries"] if q["name"] == r["of"])   # a table, or a query
        of = src if isinstance(src, str) else src["of"]
        names = [c[0] for c in src["grid"]] if isinstance(of, list) or not isinstance(src, str) and any(len(c) > 1 and "calc" in c[1] for c in src["grid"]) else next([x[0] for x in t["fields"]] for t in base["tables"] if t["name"] == of)   # a query on two tables: the fields of its grid
        cols = [(names.index(c[0]), (c[1] if len(c) > 1 else {}).get("label", c[0])) for c in (x if isinstance(x, list) else [x] for x in r.get("columns", names))]
        sort = " and then ".join(s[0] + (" (descending)" if s[1:] == ["desc"] else "") for s in r.get("sort", []))
        words = [f'Record source: {r["of"]}'] + [f'Groups: {r.get("group")}'] * bool(r.get("group")) + [f"Sorted by: {sort}"] * bool(sort) + [f"{how} of {f}" for f, how in r.get("totals", [])] + ["Page: " + ("landscape" if r.get("landscape") else "portrait")]
        out += (f'<p class="acc-staticname">{esc(r["name"])} (report)</p><div class="acc-report"><p class="acc-viewtitle">{esc(r.get("title", r["name"]))}</p><table class="acc-static"><thead><tr>'
                + "".join(f'<th scope="col">{esc(l)}</th>' for i, l in cols) + f'</tr></thead></table><p class="acc-viewnote">{esc(". ".join(words))}.</p></div>\n')
    return out


ACC_ICON = ('<svg class="xl-inexcel-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="{SKILLS_CARDS["access-course"][2]}"/></svg>')


def pc_in_access(box):
    """The "In Access" box: the "In Excel" box in the red of Access, for Microsoft 365 Access (Windows only, so no Mac lines)."""
    if not box:
        return ""
    return pc_in_excel({"title": "In Access", **box}).replace('class="xl-inexcel"', 'class="xl-inexcel acc-inacc"', 1).replace(XL_ICON, ACC_ICON, 1)


PPT_ICON = ('<svg class="xl-inexcel-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" '
            'stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M3 4h18v12H3zM12 16v4M8 20h8M7 8h6M7 11.5h9"/></svg>')


def pc_in_powerpoint(box):
    """The "In PowerPoint" box: the "In Excel" box in PowerPoint red, for Microsoft 365 PowerPoint."""
    if not box:
        return ""
    return pc_in_excel({"title": "In PowerPoint", **box}).replace('class="xl-inexcel"', 'class="xl-inexcel ppt-inppt"', 1).replace(XL_ICON, PPT_ICON, 1)


XL_ICON = ('<svg class="xl-inexcel-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" '
           'stroke-width="2" stroke-linejoin="round"><path d="M4 4h16v16H4zM4 9h16M4 14h16M10 4v16"/></svg>')


def pc_in_excel(box):
    """The "In Excel" box: how to do the same thing in Microsoft 365 Excel for Windows (ribbon path, shortcut), with a Mac note."""
    if not box:
        return ""
    rows = ""
    if box.get("path"):
        rows += f'<li><span class="xl-inexcel-label">Ribbon:</span> {" &gt; ".join(f"<strong>{esc(p.strip())}</strong>" for p in box["path"].split(">"))}</li>'
    if box.get("win"):
        rows += f'<li><span class="xl-inexcel-label">Windows:</span> {xl_keys(box["win"])}</li>'
    if box.get("mac"):
        rows += f'<li><span class="xl-inexcel-label">Mac:</span> {xl_keys(box["mac"])}</li>'
    if box.get("mouse"):
        rows += f'<li><span class="xl-inexcel-label">Mouse:</span> {box["mouse"]}</li>'
    note = f'<p class="xl-inexcel-note">{box["note"]}</p>' if box.get("note") else ""
    if box.get("exam"):   # Excel for IGCSE ICT: an amber "Exam tip" box (box "exam": true, "title" optional)
        return (f'<aside class="xl-inexcel xl-exam"><p class="xl-inexcel-title"><span class="xl-exam-icon" aria-hidden="true">!</span>{esc(box.get("title", "Exam tip"))}</p>'
                f'<ul>{rows}</ul>{note}</aside>\n')
    return (f'<aside class="xl-inexcel"><p class="xl-inexcel-title">{XL_ICON}{esc(box.get("title", "In Excel"))}</p>'
            f'<ul>{rows}</ul>{note}</aside>\n')


def xl_keys(text):
    """"Ctrl + Z" -> <kbd>Ctrl</kbd> + <kbd>Z</kbd>. Words in brackets stay as plain text: "F2 (or double-click the cell)"."""
    main, _, extra = text.partition(" (")
    keys = " + ".join(f"<kbd>{esc(k.strip())}</kbd>" for k in main.split(" + "))
    return keys + (f" ({esc(extra)}" if extra else "")


def pc_practice_sets(section):
    """The practice files of a section: usually one set, or more ("more": [{"name", "file", "answer"}]) when a section has two exam papers."""
    pr = section.get("practice")
    return [pr, *pr.get("more", [])] if pr else []


def pc_practice_files(section, intro=True):
    """Download links for a section's practice file and model answer (course.json "practice": {"file", "answer"}, in files/).
    With "more", there is one row of buttons for each set, under its "name"."""
    return "".join(pc_practice_set(pr, intro) for pr in pc_practice_sets(section))


def pc_data_files(pr):
    """The files to import of a set of practice files ("data"): one name, or a list of names."""
    d = pr.get("data") or []
    return [d] if isinstance(d, str) else d


def pc_practice_set(pr, intro):
    ext = pr.get("file", "").rsplit(".", 1)[-1]   # no file: a task on paper (Access Advanced, Section 1)
    text = f'<p>{esc(pr["text"])}</p>' if intro and not ext else (f'<p>Download the practice file and {"import it into Access" if ext == "csv" else "open it in " + ("Word" if ext in ("docx", "rtf") else "PowerPoint" if ext == "pptx" else "Access" if ext == "accdb" else "Excel")}. {esc(pr.get("text", "It has the same task as the project, so you can try it in the real program."))} '
            f'Then compare your work with the model answer.</p>' if intro else "")
    more = "".join(f'<a class="quiz-button" href="../files/{esc(d)}" download>{"Practice file 2" if d.endswith("-practice-2.pptx") else "Caption file" if d.endswith(".vtt") else "Source database" if d.endswith(".accdb") else "Source workbook" if d.endswith(".xlsx") else "Word template" if d.endswith(".dotx") else "Video" if d.endswith(".mp4") else "Sound" if d.endswith(".mp3") else "Animated image" if d.endswith(".gif") else "PDF file" if d.endswith(".pdf") else "Picture" if d.endswith(".png") else "Files to join" if d.endswith(".zip") else "Data file" if d.startswith("powerpoint-") and d.endswith(".csv") else "Model answer 2" if "model-answer-2" in d else "Word file" if d.endswith(".docx") else "Text file"} ({esc(d.rsplit("/", 1)[-1])})</a>' for d in pc_data_files(pr))   # a file to import (Excel Advanced, Section 6), or a list of them (PowerPoint for IGCSE ICT)
    more += f'<a class="quiz-button pdf-secondary" href="../files/{esc(pr["code"])}" download>{esc(pr.get("code_name", "VBA code"))} (.txt)</a>' if pr.get("code") else ""   # Excel Expert, Section 9: the macros as text, because Windows blocks macros in downloaded files
    pack = pr.get("pack") if intro else None   # a free lesson pack with more practice (Excel Advanced, Section 6): {"file", "title", "text"}
    if pack and not (ROOT / "files" / pack["file"]).exists():
        sys.exit(f'practice pack: files/{pack["file"]} does not exist')
    extra = (f'<p>For more practice, <strong>{esc(pack["title"])}</strong> {esc(pack["text"])}</p><p class="quiz-buttons xl-files-buttons">'
             f'<a class="quiz-button pdf-secondary" href="../files/{esc(pack["file"])}" download>Lesson pack (.zip)</a></p>' if pack else "")
    name = f'<p class="xl-files-name"><strong>{esc(pr["name"])}</strong></p>' if pr.get("name") else ""
    return (f'<div class="xl-files">{name}{text}<p class="quiz-buttons xl-files-buttons">'
            + (f'<a class="quiz-button" href="../files/{esc(pr["file"])}" download>Practice file (.{ext})</a>' if ext else "") + more +
            f'<a class="quiz-button pdf-secondary" href="../files/{esc(pr["answer"])}" download>Model answer (.{pr["answer"].rsplit(".", 1)[-1]})</a>'
            + (f'<a class="quiz-button pdf-secondary" href="../files/{esc(pr["answer2"])}" download>Model answer (.{pr["answer2"].rsplit(".", 1)[-1]})</a>' if pr.get("answer2") else "") + f"</p>{extra}</div>\n")


# On every course start page (27 Dec 2026): the practice tools are not the real software. pages/about.html says the same.
# Office courses at GCSE level and higher show a red card about exams (27 Dec 2026)
EXAM_NOTE_COURSES = {f"{app}-{level}" for app in ("word", "excel", "access", "powerpoint") for level in ("igcse", "advanced", "expert")}
EXAM_NOTE = ('<aside class="callout callout-red"><p><strong>Exam?</strong> Also practise in the real software. '
             'Our tools only copy it.</p></aside>\n')


def pc_device_note(course):
    """"Best on a tablet or computer" (course.json "device_note"): the lessons work on a phone, but a bigger screen is easier."""
    note = course.get("device_note")
    return f'<p class="xl-device-note">{note}</p>\n' if note else ""


SELFCHECK_POS = [1, 3, 0, 2, 3, 1, 2, 0]   # the place (0 = A) of the right answer in each "Check what you know" question, so no letter is favoured. js/self-check.js shuffles them again on every visit; this order shows when scripts are off


def pc_before_you_start(course):
    """Excel for IGCSE ICT landing page: "Before you start" with the skills the course assumes (course.json "should_know": {"intro",
    "items": [{"text", "link", "href"}]}) and a short "Check what you know" quiz ("selfcheck": {"intro", "questions": [{"ask", "options"
    (the right one first), "skill", "href", "circuit" (Logic Gates only), "chart" (Flowcharts only)}]}). A wrong answer points to the Excel Basic lesson that teaches the skill (js/self-check.js, loaded on the start page of a course with this quiz)."""
    know, check = course.get("should_know"), course.get("selfcheck")
    if not (know or check):
        return ""
    out = '<h2 class="section-title" id="before-you-start">Before you start</h2>'
    if know:
        out += f'<p>{know["intro"]}</p><ul class="pc-how xl-know">' + "".join(
            f'<li>{item["text"]} <a href="{esc(item["href"])}">{esc(item["link"])}</a></li>' for item in know["items"]) + '</ul>'
    if check:
        qs = ""
        for n, q in enumerate(check["questions"]):
            pos = SELFCHECK_POS[n % len(SELFCHECK_POS)]
            wrong = list(q["options"][1:])
            opts = wrong[:pos] + [q["options"][0]] + wrong[pos:]
            lis = "".join(f'<li><label class="quiz-option"><input type="radio" name="sc-{n}" value="{k}"><span class="quiz-letter">{"ABCD"[k]}</span>'
                          f'<span class="quiz-text">{esc(t)}</span></label></li>' for k, t in enumerate(opts))
            qs += (f'<li class="xl-sc-q" data-answer="{pos}" data-skill="{esc(q["skill"])}" data-href="{esc(q["href"])}">'
                   f'<p class="pc-ask">{esc(q["ask"])}</p>{pc_circuit(q.get("circuit"))}{pc_flowart(q)}<ul class="quiz-options">{lis}</ul><p class="quiz-feedback xl-sc-fb" hidden></p></li>')
        # Closed on every page load; the visitor opens it if they want it
        out += (f'<details class="xl-selfcheck" data-xl-selfcheck="{esc(course["slug"])}"><summary><h3>Check what you know</h3></summary><p>{check["intro"]}</p>'
                f'<ol class="xl-sc-list">{qs}</ol><p class="quiz-buttons"><button type="button" class="quiz-button" data-xl-sc-check>Check my answers</button></p>'
                '<div class="xl-sc-result" role="status" aria-live="polite"></div>'
                '<p class="xl-sc-foot"><button type="button" class="xl-sc-hide" data-xl-sc-hide>Hide</button></p></details>')
    return out


def pc_booklet_card(course):
    """Word for IGCSE ICT: "More exam practice" (course.json "booklets": {"intro", "items": [{"unit", "text"}]}). Until the details of a booklet are filled in
    (content/units/<unit>-booklet.json), its button goes to the unit page."""
    if not course.get("booklets"):
        return ""
    links = ""
    for item in course["booklets"]["items"]:
        b = json.loads((ROOT / "content" / "units" / f'{item["unit"]}-booklet.json').read_text(encoding="utf-8"))
        ready = bool(b["price"] or b["shop_url"] or b["etsy_url"])
        links += f'<li>{item["text"]} <a href="../igcse-ict/{item["unit"]}.html{"#booklet" if ready else ""}">{"Get the booklet" if ready else "Go to the unit page"}</a></li>'
    return f'<h2 class="section-title" id="more-exam-practice">More exam practice</h2><p>{course["booklets"]["intro"]}</p><ul class="pc-how">{links}</ul>'


def pc_cad_tool(lesson):
    """3D Design: the 3D CAD Designer itself, taken from its own page so the course always has the same tool. js/cad-course.js moves it into the task on screen."""
    if lesson.get("lang") != "cad" or not any(st.get("cad") for st in lesson["steps"]):
        return ""
    page = (ROOT / "content" / "tools" / "3d-designer.html").read_text(encoding="utf-8")
    start, stop = page.find('<div class="c3" data-cad'), page.find("<h2>")
    if not 0 <= start < stop:
        sys.exit("content/tools/3d-designer.html: the tool must start with <div class=\"c3\" data-cad and come before the first <h2>")
    return f'<template data-cad-tool>\n{page[start:stop].strip()}\n</template>\n'


def pc_trademark(course):
    """A small line at the foot of every page of a course (course.json "trademark"), such as the Microsoft trademark notice."""
    return f'<p class="xl-trademark">{esc(course["trademark"])}</p>\n' if course.get("trademark") else ""


def pc_step_html(lesson, number, step):
    """One step of a lesson, as a <section>. The heading names the kind of step for quizzes and gaps."""
    kind = step["type"]
    sid = f'{lesson["id"]}-{number}'
    titles = {"quiz": "Quick quiz", "fill": "Fill in the gaps", "trace": "Trace table", "table": "Fill the truth table", "write": "Write the expression", "tree": "Finish the structure diagram", "sort": "Sort the parts", "stages": "Write the stages"}
    if kind == "quiz" and step.get("predict"):
        titles["quiz"] = "Predict, then run"
    title = step.get("title") or titles.get(kind, "")
    body = ""
    if kind == "learn":
        # Key word cards go in "html", unless only "after" has <!--term--> markers (a card that belongs under the code)
        in_after = "<!--term-->" in step.get("after", "") and "<!--term-->" not in step.get("html", "")
        body += pc_with_terms(step.get("html", ""), [] if in_after else step.get("terms", []))
        body += pc_figure(step)
        body += pc_vba(step.get("vbacode"), step.get("copy"))   # Excel Expert: a macro to read
        body += pc_sheet(step["sheet"]) if step.get("sheet") else ""   # Excel Basic: a spreadsheet to try
        body += pc_doc(step["doc"]) if step.get("doc") else ""   # Word Basic: a page to type on
        body += ppt_file_html(step.get("file"))   # PowerPoint for IGCSE ICT: a text file to look at
        body += pc_deck(step["deck"]) if step.get("deck") else ""   # PowerPoint Basic: slides to try
        body += pc_base(step["base"]) if step.get("base") else ""   # Access Basic: a database to try
        if "<!--circuit-->" in body:   # Logic Gates: a circuit or table that belongs in the middle of the text (a question, before its answer)
            body = body.replace("<!--circuit-->", pc_circuit(step.get("circuit")))
        else:
            body += pc_circuit(step.get("circuit"))   # Logic Gates: a circuit to try
        body = body.replace("<!--flow-->", pc_flowart(step)) if "<!--flow-->" in body else body + pc_flowart(step)   # Flowcharts
        body += (pc_code(step["code"], tryit=True, files=step.get("files"), address=step.get("address", "")) if step.get("files") or step.get("address") else
                 pc_pair(step.get("code"), step.get("pseudo"), tryit=bool(step.get("code")), lang=PC_LANG_LABEL.get(lesson.get("lang"), "Python"),
                         vfiles=step.get("vfiles"), numbered=bool(step.get("lines")))) if not step.get("new") else pc_new_lines(pc_code(step["code"], tryit=True, vfiles=step.get("vfiles")), step["new"])
        body = pc_cmd_example(body, step.get(lesson["lang"]), lesson["lang"]) if lesson.get("lang") in ("cmd", "ai") and step.get("code") else body
        body = pc_cmd_example(body, step.get("cmd")) if lesson.get("lang") == "linux" and step.get("code") else body
        if lesson.get("lang") == "win" and step.get("win") is not None:   # Windows 11: a practice desktop to try (js/py-course.js, initTry)
            body += (f'<div class="pc-example pc-example--win" data-win=\'{esc(json.dumps(step["win"]))}\' data-pc-try></div>\n'
                     '<noscript><p class="tool-noscript">The practice desktop needs JavaScript. Turn JavaScript on in your browser and reload the page.</p></noscript>\n')
        body += pc_bullets(pc_with_terms(step.get("after", ""), step.get("terms", [])) if in_after else step.get("after", ""))
        body += pc_in_excel(step.get("excel")) + pc_in_word(step.get("word")) + pc_in_powerpoint(step.get("powerpoint")) + pc_in_access(step.get("access"))
        body += pc_practice_files({"practice": step["practice"]}) if isinstance(step.get("practice"), dict) and not step.get("exam_part") else ""   # Excel Basic: "Now try it in Excel"
        body += pc_remember(step.get("remember", [])) if step.get("exam_part") != "result" else ""
        if step.get("exam_part"):   # Excel Expert, Section 10: the start and the result of a practice exam (js/excel-exam.js)
            body += (f'<div data-exam-{step["exam_part"]}></div>\n<noscript><p class="tool-noscript">The practice exam needs JavaScript. '
                     'Turn JavaScript on in your browser and reload the page.</p></noscript>')
            body += pc_remember(step.get("remember", [])) if step["exam_part"] == "result" else ""   # under the marks
            body += f'<div class="ex-files"><h3>Do this exam in {"Access" if step["practice"].get("file", "").endswith(".accdb") else "Word" if step["practice"].get("file", "").endswith(".docx") else "Excel"}</h3>{pc_practice_files({"practice": step["practice"]})}</div>' if isinstance(step.get("practice"), dict) else ""   # css: only after the exam, because of the model answer
        if step.get("demo") and lesson.get("lang") == "sql":   # Data Analysis Intermediate: a picture to change, drawn by js/data-stats.js
            body += f'<div class="ds-demo" data-ds-demo="{esc(json.dumps(step["demo"], separators=(",", ":")))}"><noscript><p class="tool-noscript">This picture needs JavaScript. Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n'
        elif step.get("demo"):   # 3D Design: something to try, drawn by js/cad-course.js
            body += f'<div class="cdc-demo" data-cad-demo="{step["demo"]}"><noscript><p class="tool-noscript">This picture needs JavaScript. Turn JavaScript on in your browser and reload the page.</p></noscript></div>\n'
    elif kind == "quiz":
        body += f'<p class="pc-ask">{esc(step["ask"])}</p>\n'
        body += pc_figure(step)
        body += pc_vba(step.get("vbacode"))
        body += pc_sheet_table(step["sheet"], "Spreadsheet for this question") if step.get("sheet") else ""   # Excel Basic: the sheet the question is about
        body += pc_doc_static(step["doc"], "Page for this question") if step.get("doc") else ""   # Word Basic
        body += pc_doc_view(step["view"], "Page for this question") if step.get("view") else ""   # Word for IGCSE ICT
        body += ppt_file_html(step.get("file"))
        body += pc_deck_static(step["deck"], "Slides for this question") if step.get("deck") else ""   # PowerPoint Basic
        body += pc_base_static(step["base"]) if step.get("base") else ""   # Access Basic
        body += pc_circuit(step.get("circuit"))   # Logic Gates: the circuit the question is about
        body += pc_flowart(step)   # Flowcharts: the flowchart the question is about
        body += (pc_code(step["code"], later=bool(step.get("predict")), files=step.get("files"), address=step.get("address", "")) if (step.get("files") or step.get("address")) and step.get("code") else   # HTML Course 2: a website of several files
                 pc_pair(step.get("code"), step.get("pseudo"), later=bool(step.get("predict")) and bool(step.get("code")), lang=PC_LANG_LABEL.get(lesson.get("lang"), "Python"),
                         vfiles=step.get("vfiles"), numbered=bool(step.get("lines"))))
        body = pc_cmd_example(body, step.get(lesson["lang"]), lesson["lang"]) if lesson.get("lang") in ("cmd", "ai") and step.get("predict") and step.get("code") else body
        body = pc_cmd_example(body, step.get("cmd")) if lesson.get("lang") == "linux" and step.get("predict") and step.get("code") else body
        letters = "ABCD"
        # The content lists the right answer first, so the order is shuffled here (the same order on every build)
        order = sorted(range(len(step["options"])), key=lambda k: hashlib.md5((sid + step["options"][k]).encode()).hexdigest())
        if sorted(step["options"]) == ["False", "True"]:
            order = sorted(range(2), key=lambda k: step["options"][k] != "True")  # True / False questions: True first
        if step.get("pos") is not None and len(step["options"]) == 4:   # Excel for IGCSE ICT: "pos" (0 = A) puts the right answer at that letter, so the letters stay balanced
            rest = [k for k in order if k != step["answer"]]
            order = rest[:step["pos"]] + [step["answer"]] + rest[step["pos"]:]
        shown = [step["options"][k] for k in order]
        right = order.index(step["answer"])
        opts = "".join(
            f'<li><label class="quiz-option"><input type="radio" name="q-{sid}" value="{k}">'
            f'<span class="quiz-letter">{letters[k]}</span><span class="quiz-text">{esc(text)}</span></label></li>'
            for k, text in enumerate(shown))
        body += (f'<fieldset class="pc-quiz" data-pc-quiz data-answer="{right}"><legend class="visually-hidden">{esc(step["ask"])}</legend>'
                 f'<ul class="quiz-options">{opts}</ul></fieldset>\n'
                 f'<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p><p>{esc(step["explain"])}</p></div>\n')
    elif kind == "fill":
        code, answers = pc_fill_code(step["code"], lesson.get("lang"))
        tiles = sorted(answers + step.get("extra", []), key=lambda w: hashlib.md5((sid + w).encode()).hexdigest())
        tile_html = "".join(f'<li><button type="button" class="pc-tile" data-pc-tile>{esc(w)}</button></li>' for w in tiles)
        body += (f'<p class="pc-ask">{esc(step["ask"])}</p>\n{pc_figure(step)}{pc_flowart(step)}'
                 + (pc_pseudo(step["pseudo"]) if step.get("pseudo") else "") +
                 f'<div class="ce pc-fill" data-pc-fill data-answers="{esc(json.dumps(answers))}">'
                 f'<pre class="pc-code pc-fillcode{" pc-code--wrap" if PC_WRAP[0] else ""}"><code>{code}</code></pre>'
                 f'<p class="pc-tiles-label">Words to use:</p><ul class="pc-tiles">{tile_html}</ul></div>\n'
                 f'<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p><p>{esc(step["explain"])}</p></div>\n')
    elif kind == "trace":
        body += f'<p class="pc-ask">{esc(step["ask"])}</p>\n' + step.get("html", "") + pc_figure(step) + pc_vba(step.get("vbacode"))
        body += f'<div class="fa-tracestep">{pc_flowart(step)}<div>' if step.get("chart") else ""   # Flowcharts: the flowchart to trace, beside its table
        body += pc_pair(step.get("code"), step.get("pseudo"), lang=PC_LANG_LABEL.get(lesson.get("lang"), "Python"), numbered=bool(step.get("lines")))
        body += pc_trace_table(sid, step)
        body += f'<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p><p>{esc(step["explain"])}</p></div>\n' + ("</div></div>\n" if step.get("chart") else "")
    elif kind == "table":   # Logic Gates: a truth table to tap in
        body += f'<p class="pc-ask">{esc(step["ask"])}</p>\n' + step.get("html", "") + pc_circuit(step.get("circuit")) + pc_logic_table(step["table"])
        body += f'<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p><p>{esc(step["explain"])}</p></div>\n'
    elif kind in ("tree", "sort", "stages"):   # Flowcharts Advanced: a structure diagram to finish, parts to sort, or stages to write (js/flowchart-course.js)
        body += f'<p class="pc-ask">{esc(step["ask"])}</p>\n' + step.get("html", "") + pc_flowart(step)
        body += f'<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p><p>{esc(step["explain"])}</p></div>\n'
    elif kind == "write":   # Logic Gates: an expression to write
        body += f'<p class="pc-ask">{esc(step["ask"])}</p>\n' + step.get("html", "") + pc_figure(step) + pc_circuit(step.get("circuit")) + pc_logic_write(step["write"])
        body += f'<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p><p>{esc(step["explain"])}</p></div>\n'
    elif kind == "code":
        step_checks = step.get("checks", [])
        tests = step.get("tests")
        checks = "".join(
            f'<li data-pc-check="{k}">{esc(c["label"])}'
            + (f' <span class="pc-check-looks">Looks for <code>{esc(c["text"])}</code></span>' if c["type"] == "output_has" and lesson.get("lang") not in ("cmd", "linux", "ai") else "")
            + '</li>' for k, c in enumerate(step_checks))
        given = [str(a) for a in step.get("inputs", [])]
        if len(given) == 1:
            typed = f'It types <code>{esc(given[0])}</code> when your program asks its question.'
        elif given:
            typed = "It types " + ", then ".join(f'<code>{esc(a)}</code>' for a in given) + ", answering your program's questions in order."
        else:
            typed = ""
        if step.get("keys"):   # Logo Course 2 games: the key presses Submit makes, in order
            typed += (" " if typed else "") + "It presses " + ", then ".join(f'<code>{esc(str(k))}</code>' for k in step["keys"]) + "."
        test_box = (f'<p class="pc-test"><strong>Submit tests your program for you.</strong> {typed} '
                    'You do not type these yourself. Use Run to try your own answers.</p>') if typed else ""
        if tests:
            test_box = ('<p class="pc-test"><strong>Submit tests your program for you.</strong> It runs your program once for each test in the table '
                        'and types the test data itself. You do not type these yourself. Use Run to try your own answers.</p>')
        loose = ('<p class="pc-loose">Capital letters, commas and extra spaces do not matter.</p>'
                 if lesson.get("lang") not in ("logic", "cmd", "linux") and any(c["type"] in ("output_has", "output") for c in step_checks + [c for t in (tests or []) for c in t["checks"]]) else "")
        task = {"starter": "\n".join(step.get("starter", [])), "checks": step_checks, "inputs": step.get("inputs", [])}
        if step.get("keys"):
            task["keys"] = step["keys"]
        if step.get("seed"):   # Code Like It's 1982: which random numbers RND gives on Submit
            task["seed"] = step["seed"]
        if step.get("typein"):   # Code Like It's 1982: type one line at a time under the screen
            task["typein"] = True
        if step.get("save_as"):   # the name Save gives the download (Markdown Section 6: README.md)
            task["save_as"] = step["save_as"]
        if step.get("pictures"):   # HTML course: the editor shows its Add picture button even when the starter has no img tag
            task["pictures"] = True
        if step.get("address"):   # PHP Basic: where the pretend browser starts
            task["address"] = step["address"]
        if step.get("files"):   # HTML Course 2: the other files of the website (file tabs), and the solution's versions of them
            task["files"] = {name: "\n".join(body) for name, body in step["files"].items()}
            if step.get("unlock"):   # CSS Basic: index.html can be changed in this task
                task["unlock"] = True
            if step.get("goal") is False:   # CSS Basic: no Goal preview for this task
                task["goal"] = False
            if step.get("solution_files"):
                task["solutionFiles"] = {name: "\n".join(body) for name, body in step["solution_files"].items()}
        if step.get("vfiles"):   # Python Course 2: the starting virtual files (the editor's Files panel)
            task["vfiles"] = pc_vfiles_text(step["vfiles"])
        if step.get("sheet"):   # Excel Basic: the starting cells; the learner's changes are saved as JSON (js/excel-course.js)
            task["sheet"], task["starter"] = step["sheet"], ""
        if step.get("vba"):   # Excel Expert, Section 9: a box for VBA code (js/excel-vba.js)
            task["vba"], task["starter"] = step["vba"], ""
        if step.get("doc"):   # Word Basic: the starting page; the learner's work is saved as JSON (js/word-course.js)
            task["doc"], task["starter"] = step["doc"], ""
            if step.get("finish"):   # Word for IGCSE ICT: the finished page, for "Copy it into my editor"
                task["finish"] = step["finish"]
        if step.get("deck"):   # PowerPoint Basic: the starting slides; the learner's work is saved as JSON (js/powerpoint-course.js)
            task["deck"], task["starter"] = step["deck"], ""
        if step.get("base"):   # Access Basic: the starting database; the learner's work is saved as JSON (js/access-course.js)
            task["base"], task["starter"] = step["base"], ""
        if step.get("logic"):   # Logic Gates: the switches, gates, starting circuit and answer; the learner's circuit is saved as JSON
            task["logic"], task["starter"] = step["logic"], ""
        if step.get("flow"):   # Flowcharts: the answer, the starting flowchart and the tests; the learner's flowchart is saved as JSON
            task["flow"], task["starter"] = step["flow"], ""
            if step.get("done"):
                task["done"] = step["done"]
        if step.get("cad"):   # 3D Design: the starting and finished shapes; the learner's design is saved as JSON (js/cad-course.js)
            task["cad"], task["starter"] = step["cad"], ""
            if step.get("done"):
                task["done"] = step["done"]
        if step.get("elec"):   # Electronics: the board, the steps and the finished circuit; the learner's circuit is saved as JSON (js/electronics-course.js)
            task["elec"], task["starter"] = step["elec"], ""
            if step.get("done"):
                task["done"] = step["done"]
        if step.get("clack"):   # Code with Clackety: the project files; the learner's project is saved as JSON (js/clackety-course.js)
            task["clack"], task["starter"] = step["clack"], ""
            if step.get("done"):
                task["done"] = step["done"]
        if step.get("cmd"):   # Command Prompt: how the pretend PC starts (js/cmd-course.js)
            task["cmd"] = step["cmd"]
        if lesson.get("lang") == "ai":   # Artificial Intelligence: how Nibble or the lab starts (js/ai-course.js)
            task["ai"] = step.get("ai") or {}
        if step.get("win"):   # Windows 11: how the practice PC starts, and the solution's actions (js/win-course.js)
            task["win"] = step["win"]
        if step.get("db") or PC_SQL_DB[0]:   # SQL Basic: the database the task starts from (the step's, the section's, or shop-small)
            task["db"] = step.get("db") or PC_SQL_DB[0]
        if step.get("solution"):   # the help ladder (js/py-course.js, "Show the next line" / "Show the full solution")
            task["solution"] = step["solution"] if lesson.get("lang") == "ai" else "\n".join(step["solution"]) if isinstance(step["solution"], list) else str(step["solution"])   # AI: kept as a list (prompts and lab actions)
        if any(c["type"] in ("output", "reports") or (c["type"] == "with_input" and any(x["type"] == "output" for x in c["checks"])) for c in step_checks):
            task["showOutput"] = True   # Logo Course 2: the Output panel shows from the start, as the task is about printed text
        if step.get("trace"):   # Logo: the dotted target drawing, shown unless "outline" is "off"
            task["trace"] = "\n".join(step["trace"])
            task["outline"] = step.get("outline", "on")
        if tests:
            task["tests"] = tests
            for t in tests:   # Python Course 2: a test can start from its own virtual files ({} = no files at all)
                if isinstance(t.get("vfiles"), dict):
                    t["vfiles"] = pc_vfiles_text(t["vfiles"]) if t["vfiles"] and isinstance(next(iter(t["vfiles"].values())), list) else t["vfiles"]
        hint = (f'<details class="pc-hint"><summary>Click to show a hint</summary><p>{esc(step["hint"])}</p></details>\n'
                if step.get("hint") else "")
        body += (f'{step.get("html", "")}{pc_vba(step.get("vbacode"), step.get("copy"))}{pc_circuit(step.get("circuit"))}{pc_flowart(step)}{pc_figure(step)}{pc_in_excel(step.get("excel"))}{pc_in_word(step.get("word"))}{pc_in_powerpoint(step.get("powerpoint"))}{pc_in_access(step.get("access"))}{ppt_file_html(step.get("file"))}'
                 + (pc_pseudo(step["pseudo"]) if step.get("pseudo") else "") +
                 f'<div class="pc-task" data-pc-task="{sid}" data-task="{esc(json.dumps(task))}">'
                 f'{test_box}'
                 + (f'<p class="pc-checks-title">Submit checks that your {"code" if step.get("vba") else PC_TASK_NOUN.get(lesson.get("lang"), "program")}:</p>'
                    f'<ul class="pc-checks">{checks}</ul>' if step_checks else "")
                 + (pc_tests_table(tests) if tests else "") +
                 f'{loose}'
                 f'{hint}<div data-pc-editor></div>'
                 + (f'<p class="lx-open"><a href="../tools/linux-terminal.html#task={sid}">Open this task in the Linux Terminal</a>, with more room to work. Submit it here to finish the lesson.</p>' if lesson.get("lang") == "linux" else "") +
                 f'<noscript><p class="tool-noscript">The {"practice spreadsheet" if lesson.get("lang") == "sheet" else "practice page" if lesson.get("lang") == "word" else "slide editor" if lesson.get("lang") == "slides" else "practice database" if lesson.get("lang") == "database" else "circuit board" if lesson.get("lang") == "logic" else "flowchart board" if lesson.get("lang") == "flow" else "3D tool" if lesson.get("lang") == "cad" else "circuit bench" if lesson.get("lang") == "elec" else "Clackety tool" if lesson.get("lang") == "clack" else "practice Command Prompt" if lesson.get("lang") == "cmd" else "practice terminal" if lesson.get("lang") == "linux" else "practice desktop" if lesson.get("lang") == "win" else "practice AI" if lesson.get("lang") == "ai" else "code editor"} needs JavaScript. Turn JavaScript on in your browser and reload the page.</p></noscript>'
                 '</div>\n')
    if kind != "learn" and step.get("remember"):   # a quiz: the box can give the answer away, so css .pc-remember-later shows it only after the right answer
        body += f'<div class="pc-remember-later">{pc_remember(step["remember"])}</div>\n'
    project = " pc-step--project" if step.get("project") else ""
    optional = " data-pc-optional" if step.get("optional") else ""   # an extra task: Continue works without it
    optional += " data-pc-choice" if step.get("choice") else ""   # Python Course 2, Section 11: two projects in a row, passing one is enough
    if step.get("exam"):   # a task of a practice exam: Continue always works, and js/excel-exam.js reads these
        ex = step["exam"]
        optional = (f' data-pc-optional data-exam-project="{ex["project"]}" data-exam-name="{esc(lesson["exam"]["projects"][ex["project"] - 1])}" data-exam-task="{ex["task"]}"'
                    f' data-exam-area="{ex["area"]}" data-exam-study="{ex["study"]}" data-exam-study-title="{esc(ex["study_title"])}"')
    return (f'<section class="pc-step pc-step--{kind}{project}" data-pc-step="{kind}"{optional} aria-labelledby="pc-step-{sid}">\n'
            f'<h2 class="pc-step-title" id="pc-step-{sid}">{esc(title)}</h2>\n{body}</section>\n')


def pc_exam_data(lesson):
    """A practice exam (Excel Expert, Section 10): the minutes, the goal and the areas for js/excel-exam.js."""
    exam = lesson.get("exam")
    return f' data-exam="{esc(json.dumps({k: exam[k] for k in ("minutes", "goal", "areas")}))}"' if exam else ""


def pc_side(section, current):
    """The right-hand card on a lesson page: the lessons of this section (ticks are added by the script), the section notes
    (current="notes" on the notes page itself) and a link to all sections."""
    rows = "".join(
        f'<li><span class="unit-current" aria-current="page">{esc(lesson["title"])}</span></li>' if lesson["id"] == current
        else f'<li><a href="{lesson["id"]}.html" data-pc-link="{lesson["id"]}">{esc(lesson["title"])}</a></li>'
        for lesson in section["lessons"])
    if section.get("notes_data"):
        rows += (f'<li class="pc-side-notes"><span class="unit-current" aria-current="page">{PC_NOTES_ICON}Section notes</span></li>'
                 if current == "notes" else
                 f'<li class="pc-side-notes"><a href="{pc_notes_href(section)}">{PC_NOTES_ICON}Section notes</a></li>')
    return (f'<aside class="lesson-side page-side pc-side" aria-label="{esc(section["course"]["crumb"])} menu">\n'
            '<div class="unit-box news-box news-box--sticky">\n'
            f'<h2 class="unit-box-title" id="pc-side-title">Section {section["number"]}: {esc(section["title"])}</h2>\n'
            f'<ul class="unit-list">{rows}</ul>\n'
            '<p class="unit-back"><a href="index.html">All sections</a></p>\n</div>\n</aside>\n')


# Section notes: a book icon for the "Section notes" buttons and links
PC_NOTES_ICON = ('<svg class="pc-notes-icon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false">'
                 '<path d="M4 4.5C4 3.7 4.7 3 5.5 3H11v17H5.5C4.7 20 4 19.3 4 18.5zM20 4.5c0-.8-.7-1.5-1.5-1.5H13v17h5.5c.8 0 1.5-.7 1.5-1.5z" '
                 'fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'
                 '<path d="M7 8h1.5M7 12h1.5M15.5 8H17M15.5 12H17" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>')


def pc_notes_href(section):
    return f'section-{section["number"]}-notes.html'


def pc_notes_button(section, extra=""):
    """The "Section N notes" button used on the course page, at the top of each lesson and in the cheat sheet. Empty if the section has no notes."""
    if not section.get("notes_data"):
        return ""
    return (f'<a class="pc-notes-link{extra}" href="{pc_notes_href(section)}">{PC_NOTES_ICON}'
            f'<span>Section {section["number"]} notes</span></a>')


PC_CHEAT_ICON = ('<svg class="calc-fab-icon" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false">'
                 '<rect x="4" y="2" width="16" height="20" rx="2" fill="none" stroke="currentColor" stroke-width="2"/>'
                 '<path d="M8 7h8M8 11h8M8 15h5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>')


def pc_cheat_sheet(section, lesson):
    """The floating cheat sheet on a lesson page: a "Cheat sheet" button fixed at the bottom-right opens a panel with
    the code taught so far, grouped by section. Learn steps list their entries in "cheat" ({code, say}).
    Entries from earlier lessons are always shown. This lesson's entries carry data-pc-cheat-at (the step number, from 0),
    and js/py-course.js hides those after the screen on show, so the sheet grows as the learner goes through the lesson."""
    groups = []
    for sec in section["course"]["sections"]:
        if sec["number"] > section["number"]:
            break
        rows = []
        ai = section["course"]["lang"] == "ai"
        for les in sec["lessons"]:
            here = les["id"] == lesson["id"]
            # Artificial Intelligence has few prompt cards, so its sheet also lists each screen's key words,
            # and the Remember points of a lesson that has neither.
            plain = ai and not any(step.get("cheat") or step.get("terms") for step in les["steps"])
            for n, step in enumerate(les["steps"]):
                entries = [(t["word"], t["say"]) for t in step.get("terms", [])] if ai or section["course"]["slug"] in ("computer-course", "computer-course-2", "computer-course-3") else []   # Computer Essentials (was Computer Basics) lists its key words too
                entries += [(e["code"], esc(e["say"])) for e in step.get("cheat", [])]
                if plain:
                    entries += [(None, point) for point in step.get("remember", [])]
                for code, say in entries:
                    attrs = f' class="is-new" data-pc-cheat-at="{n}"' if here else ""
                    new = '<span class="pc-cheat-new">New</span>' if here else ""
                    box = f'<code class="pc-cheat-code">{esc(code)}</code>' if code else ""
                    rows.append(f'<li{attrs}>{box}<span class="pc-cheat-say">{new}{say}</span></li>')
            if here:
                break
        if rows:
            groups.append(f'<section class="pc-cheat-group" data-pc-cheat-group>'
                          f'<h3 class="pc-cheat-head">Section {sec["number"]}: {esc(sec["title"])}</h3>'
                          f'<ul class="pc-cheat-list">{"".join(rows)}</ul></section>')
    name = "Prompt cards" if section["course"]["lang"] == "ai" else "Cheat sheet"
    return (
        f'<button type="button" class="calc-fab pc-cheat-fab" aria-controls="pc-cheat" aria-expanded="false" '
        f'aria-label="{name}" title="{name}">{PC_CHEAT_ICON}<span class="calc-fab-label">{name}</span></button>\n'
        '<div class="unit-box calc-panel pc-cheat-panel" id="pc-cheat" role="region" aria-labelledby="pc-cheat-title" hidden>\n'
        f'<div class="calc-panel-head"><h2 class="unit-box-title" id="pc-cheat-title">{name}</h2>'
        f'<button type="button" class="calc-close" aria-label="Close the {name.lower()}">×</button></div>\n'
        '<div class="pc-cheat-body ce">\n'
        f'<p class="pc-cheat-note">{"The words and keys" if section["course"]["slug"] in ("computer-course", "computer-course-2", "computer-course-3") else "The keys, cell names and formulas" if section["course"]["lang"] == "sheet" else "The Word keys and tools" if section["course"]["lang"] == "word" else "The PowerPoint keys and tools" if section["course"]["lang"] == "slides" else "The Access keys and tools" if section["course"]["lang"] == "database" else "The logic gates, symbols and rules" if section["course"]["lang"] == "logic" else "The flowchart symbols and rules" if section["course"]["lang"] == "flow" else "The 3D design words and tools" if section["course"]["lang"] == "cad" else "The parts, symbols and rules" if section["course"]["lang"] == "elec" else "The blocks and words" if section["course"]["lang"] == "clack" else "The commands" if section["course"]["lang"] in ("cmd", "linux") else "The Windows 11 keys and tools" if section["course"]["lang"] == "win" else "The Markdown" if section["course"]["lang"] == "md" else "The key words and prompt patterns" if section["course"]["lang"] == "ai" else "The code"} you have learned so far, up to this screen.</p>\n'
        + (f'<p class="pc-cheat-notes">{pc_notes_button(section)}<span>Explanations, diagrams and extra practice</span></p>\n'
           if section.get("notes_data") else "") +
        f'<p class="pc-cheat-empty" data-pc-cheat-empty hidden>Nothing yet. New {"words appear" if section["course"]["slug"] in ("computer-course", "computer-course-2", "computer-course-3") else "gates and rules appear" if section["course"]["lang"] == "logic" else "symbols and rules appear" if section["course"]["lang"] == "flow" else "keys and tools appear" if section["course"]["lang"] in ("word", "slides", "database") else "words and tools appear" if section["course"]["lang"] == "cad" else "parts and rules appear" if section["course"]["lang"] == "elec" else "commands appear" if section["course"]["lang"] in ("cmd", "linux") else "keys and tools appear" if section["course"]["lang"] == "win" else "prompt cards appear" if section["course"]["lang"] == "ai" else "code appears"} here as you learn {"them" if section["course"]["lang"] in ("word", "slides", "database", "logic", "flow", "cad", "elec", "cmd", "linux", "win", "ai") else "it"}.</p>\n'
        f'{"".join(groups)}\n</div>\n</div>\n')


def pc_bonus(course):
    """A stand-out link to a free extra at the end of a course (course.json "bonus": {"href", "title", "text", "label", "image"})."""
    extras = course.get("bonus")
    if not extras:
        return ""
    return "".join(f'<aside class="pc-bonus" aria-label="{esc(b["title"])}"><img src="{esc(b["image"])}" alt="" width="800" height="500" loading="lazy" decoding="async">'
            f'<div><p class="pc-bonus-tag">Free guide</p><h2>{esc(b["title"])}</h2><p>{esc(b["text"])}</p>'
            f'<p><a class="pc-bonus-link" href="{esc(b["href"])}">{esc(b["label"])} <span aria-hidden="true">&rarr;</span></a></p></div></aside>\n' for b in (extras if isinstance(extras, list) else [extras]))


def pc_certificate(section, lesson):
    """A printable "Well done" certificate on the last lesson of a section that sets "certificate": true.
    The learner types a name (js/logo-course.js) and prints it with the Print certificate button."""
    return (
        f'<div class="lc-cert-box" data-lc-cert-box>\n'
        f'<div class="lc-cert" data-lc-cert>\n<p class="lc-cert-top">Certificate of achievement</p>\n'
        f'<p class="lc-cert-name" data-lc-cert-name>Your name</p>\n'
        f'<p>finished <strong>Section {section["number"]}: {esc(section["title"])}</strong> of <strong>{esc(section["course"]["title"])}</strong> '
        f'{esc(lesson.get("certificate_text", "and made a picture for the Art Gallery."))}</p>\n<p class="lc-cert-star" aria-hidden="true">&#9733; &#9733; &#9733;</p>\n'
        + (f'<p class="lc-cert-note">{esc(lesson["certificate_note"])}</p>\n' if lesson.get("certificate_note") else "") + '</div>\n'   # Excel Expert: not a Microsoft certificate
        '<p class="lc-cert-form"><label for="lc-cert-input">Type your name for the certificate:</label> '
        '<input type="text" id="lc-cert-input" maxlength="40" autocomplete="off" data-lc-cert-input> '
        '<button type="button" class="quiz-button pdf-secondary" data-lc-cert-print>Print certificate</button></p>\n</div>\n')


def pycourse_lesson_content(section, lesson):
    """One lesson page: breadcrumb, title and summary, then the steps, then the "lesson complete" panel."""
    course = section["course"]
    order = pc_lessons(course)
    index = [l["id"] for _, l in order].index(lesson["id"])
    nxt = order[index + 1][1] if index + 1 < len(order) and not lesson.get("final") else None   # "final": true = an alternative last lesson (a project): no "Next lesson"
    number = section["lessons"].index(lesson) + 1
    crumb = (f'<a href="../index.html">Home</a> / <a href="index.html">{esc(course["crumb"])}</a> / '
             f'<span aria-current="page">{esc(lesson["title"])}</span>')
    steps = "".join(pc_step_html(lesson, n, step) for n, step in enumerate(lesson["steps"], 1))
    after = course.get("next_course")   # the last lesson of a course can point to the next course ({"href", "label"})
    next_link = (f'<a class="quiz-button pc-next pc-gold" href="{nxt["id"]}.html">Next lesson: {esc(nxt["title"])}</a>' if nxt
                 else f'<a class="quiz-button pc-next pc-gold" href="{esc(after["href"])}">{esc(after["label"])}</a>'
                      + (f'<a class="quiz-button pdf-secondary" href="{esc(after["also"]["href"])}">{esc(after["also"]["label"])}</a>' if after.get("also") else "")   # a second course to try
                      + '<a class="quiz-button pdf-secondary" href="index.html">Back to all sections</a>' if after and (ROOT / "content" / after["href"].split("/")[1]).exists() and not (after["href"].split("/")[1] in HIDDEN_COURSES and course["slug"] not in HIDDEN_COURSES)
                 else '<a class="quiz-button pc-next pc-gold" href="index.html">Back to all sections</a>')
    return (
        '<div class="lesson-layout">\n<article class="lesson">\n'
        f'<section class="lesson-card lesson-head pc-lesson" data-pc-lesson="{lesson["id"]}"{pc_exam_data(lesson)}>\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n'
        f'<p class="pc-kicker">Section {section["number"]} &middot; Lesson {number} of {len(section["lessons"])}</p>\n'
        f'<h1>{esc(lesson["title"])}</h1>\n<p class="lead no-clamp">{esc(lesson["summary"])}</p>\n'
        + pc_device_note(course)
        + (f'<p class="pc-notes-top">{pc_notes_button(section)}<span>Stuck, or want more practice? Read the detailed notes for this section.</span></p>\n'
           if section.get("notes_data") else "") +
        f'<div class="pc-steps" data-pc-steps>\n{steps}</div>\n'
        '<div class="pc-done" data-pc-done hidden tabindex="-1">\n'
        '<h2 class="pc-done-title">Lesson complete!</h2>\n'
        f'<p>Well done. You finished <strong>{esc(lesson["title"])}</strong>. Your progress is saved in this browser.</p>\n'
        '<p class="pc-ladder-summary" data-pc-ladder-summary hidden></p>\n'
        '<p class="pc-progress-note">Clearing your browser\'s cache or history deletes your progress, so use '
        '<a href="index.html#your-progress">Save progress</a> on the course page now and then.</p>\n'
        + (pc_certificate(section, lesson) if lesson.get("certificate") else "") +
        f'<p class="quiz-buttons">{next_link}<button type="button" class="quiz-button pdf-secondary" data-pc-restart>Go through the lesson again</button></p>\n'
        + ("" if nxt else pc_bonus(course)) +   # last lesson: a free extra to do next
        '</div>\n'
        # Save progress on every lesson screen; Load progress is on the course start page only (js/py-course.js)
        '<div class="pc-progress-tools pc-progress-tools--lesson" data-pc-progress-tools data-pc-reload>\n'
        '<p class="pc-savebar-note"><strong>Your progress</strong> is kept in this browser only. Save it to a file now and then. '
        'To load it again, even after clearing your browser, use <a href="index.html#your-progress">Load progress on the course start page</a>.</p>\n'
        '<p class="quiz-buttons"><button type="button" class="quiz-button pdf-secondary" data-pc-save-progress>Save progress</button></p>\n'
        '<p class="pc-status" role="status" aria-live="polite" data-pc-progress-status></p>\n</div>\n'
        f'<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n'
        '</section>\n</article>\n'
        f'{pc_side(section, lesson["id"])}</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>\n'
        f'{pc_trademark(course)}{pc_cad_tool(lesson)}{pc_cheat_sheet(section, lesson)}'
    )


def pc_game(course):
    """The finished game to play on the start page (course.json "game": {"title", "text", "keys", "file"}; the file is in content/<course>/)."""
    game = course.get("game")
    if not game:
        return ""
    code = (ROOT / "content" / course["slug"] / game["file"]).read_text(encoding="utf-8")
    if "</script" in code.lower():
        sys.exit(f"{game['file']}: a program cannot hold the text of a closing script tag")
    keys = "".join(f"<li>{k}</li>" for k in game["keys"])
    return (f'<h2 class="section-title" id="play">{esc(game["title"])}</h2><p>{game["text"]}</p><ul class="pc-how">{keys}</ul>'
            '<div class="bsc-game" data-bsc-game><noscript><p class="tool-noscript">The game needs JavaScript. Turn JavaScript on in your browser and reload the page.</p></noscript></div>'
            f'<script type="text/plain" id="bsc-game-code">\n{code}</script>\n')


def pc_kit(course):
    """The parts list on a start page (course.json "kit": {"title", "intro", "summary", "before", "items", "after"}): a card that opens, because the parts are optional.
    Each item: {"name", "count", "say", "from" (the first section that uses it), "src", "alt"}. Styles: css/electronics-course.css."""
    kit = course.get("kit")
    if not kit:
        return ""
    for item in kit["items"]:
        if not (ROOT / "images" / item["src"]).exists():
            sys.exit(f"{course['slug']} kit: images/{item['src']} does not exist")
    items = "".join(
        f'<li class="elc-part"><img src="../images/{esc(item["src"])}" alt="{esc(item["alt"])}" width="96" height="96" loading="lazy" decoding="async">'
        f'<div><p class="elc-part-name">{esc(item["name"])} <span class="elc-part-count">{esc(item["count"])}</span></p><p>{item["say"]}</p>'
        f'<p class="elc-part-from">First used in Section {item["from"]}</p></div></li>' for item in kit["items"])
    return (f'<h2 class="section-title" id="parts-list">{esc(kit["title"])}</h2><p>{kit["intro"]}</p>'
            f'<details class="xl-selfcheck elc-kit"><summary><h3>{esc(kit["summary"])}</h3></summary><p>{kit["before"]}</p>'
            f'<ul class="elc-parts">{items}</ul>'
            f'<h4>{esc(kit["after"]["title"])}</h4><ul class="pc-how">{"".join(f"<li>{t}</li>" for t in kit["after"]["items"])}</ul></details>')


def pycourse_index_content(course):
    """The course landing page: introduction, how the course works, then every section with its lessons.
    Sections not written yet are listed as "Coming soon", so learners can see the whole course."""
    crumb = f'<a href="../index.html">Home</a> / <span aria-current="page">{esc(course["crumb"])}</span>'
    first = pc_lessons(course)[0][1]["id"] if pc_lessons(course) else ""
    sections = []
    for section in course["sections"]:
        if section["lessons"]:
            rows = "".join(
                f'<li><a class="pc-lesson-link" href="{lesson["id"]}.html" data-pc-link="{lesson["id"]}">'
                f'<span class="pc-lesson-name">{esc(lesson["title"])}</span></a></li>' for lesson in section["lessons"])
            body = f'<ol class="pc-lesson-list">{rows}</ol>'
            # Optional section picture (course.json "picture": {"src", "alt", "width", "height"}): on desktop the lesson
            # links take the left half of the card and the picture the right half. Hidden on phones and tablets (CSS).
            pic = section.get("picture")
            if pic:
                body = (f'<div class="pc-section-body">{body}<figure class="pc-section-pic"><img src="../images/{esc(pic["src"])}" '
                        f'alt="{esc(pic["alt"])}" width="{pic["width"]}" height="{pic["height"]}" loading="lazy" decoding="async"></figure></div>')
            badge = f'<p class="pc-progress-text" data-pc-section-progress="{section["number"]}"></p>'
        else:
            body = ""
            badge = '<p class="pc-soon">Coming soon</p>'
            if section.get("planned"):   # Electronics: the names of the lessons to come, with no links
                pic = section["picture"]
                body = (f'<div class="pc-section-body"><ol class="pc-lesson-list">{"".join(f"""<li><span class="pc-lesson-link pc-lesson-link--soon"><span class="pc-lesson-name">{esc(t)}</span></span></li>""" for t in section["planned"])}</ol>'
                        f'<figure class="pc-section-pic"><img src="../images/{esc(pic["src"])}" alt="{esc(pic["alt"])}" width="{pic["width"]}" height="{pic["height"]}" loading="lazy" decoding="async"></figure></div>')
        ids = ",".join(l["id"] for l in section["lessons"])
        sections.append(
            f'<section class="course-card--split pc-section{"" if section["lessons"] else " pc-section--soon"}" id="section-{section["number"]}" data-pc-section="{section["number"]}" data-pc-ids="{ids}">'
            f'<div class="pc-section-head"><span class="pc-section-num" aria-hidden="true">{section["number"]}</span>'
            f'<div><h2 class="pc-section-title">Section {section["number"]}: {esc(section["title"])}</h2>'
            f'<p class="pc-section-summary">{esc(section["summary"])}</p>{badge}'
            f'{pc_notes_button(section, " pc-notes-link--home")}{pc_practice_files(section, intro=False) if section["lessons"] else ""}</div></div>{body}</section>')
    # The bottom breadcrumb sits inside the last section card (Mark, 20 Dec 2026).
    bottom = f'<p class="breadcrumb breadcrumb--bottom">{crumb}</p>'
    if course.get("bonus"):
        sections.append(f'<section class="course-card--split pc-section pc-section--bonus">{pc_bonus(course)}</section>')
    if sections:
        sections[-1] = sections[-1][:-len("</section>")] + bottom + "</section>"
    # Right-hand card: a link to each section on this page (as the lesson pages have their section menu)
    side_rows = "".join(
        f'<li><a href="#section-{sec["number"]}">{sec["number"]}. {esc(sec["title"])}</a></li>' if sec["lessons"]
        else f'<li><span class="unit-current">{sec["number"]}. {esc(sec["title"])} (coming soon)</span></li>'
        for sec in course["sections"])
    side = (f'<aside class="lesson-side page-side pc-side pc-side--home" aria-label="{esc(course["crumb"])} menu">\n'
            f'{more_courses_card(course["slug"])}'
            '<div class="unit-box news-box news-box--sticky">\n'
            '<h2 class="unit-box-title" id="pc-side-title">Course sections</h2>\n'
            f'<ul class="unit-list">{side_rows}</ul>\n'
            '<p class="unit-back"><a href="#your-progress">Save or load progress</a></p>\n'
            + ('<p class="unit-back"><a href="#parts-list">Parts list</a></p>\n' if course.get("kit") else "") + '</div>\n</aside>\n')
    return (
        '<div class="lesson-layout">\n<article class="lesson">\n'
        '<div class="course-card course-card--split pc-home">'
        f'<p class="breadcrumb breadcrumb--top">{crumb}</p>'
        f'<section class="intro"><h1>{esc(course["title"])}</h1><p class="lead">{esc(course["intro"])}</p>{pc_device_note(course)}{EXAM_NOTE if course["slug"] in EXAM_NOTE_COURSES else ""}'
        + (f'<p class="pc-before">{course["before"]}</p>' if course.get("before") else "") +   # what to know first (Logo Course 2)
        (f'<p class="quiz-buttons"><a class="quiz-button pc-start pc-gold" href="{first}.html" data-pc-start>Start the course</a></p>' if first else '<p class="pc-soon">The lessons are coming soon</p>') + '</section>'
        + pc_game(course) +
        '<h2 class="section-title">How the course works</h2>'
        '<ul class="pc-how">'
        + ("".join(f"<li>{item}</li>" for item in course["how"]) if course.get("how") else   # the HTML course words these for web pages
        '<li><strong>Learn:</strong> each lesson explains one idea in short steps. Click <strong>Try it</strong> to run the example code.</li>'
        '<li><strong>Check:</strong> answer quick quiz questions and fill in the gaps in code as you go.</li>'
        '<li><strong>Code:</strong> write your own programs in the editor. <strong>Submit</strong> checks them for you, and if there is a mistake it explains it in plain English.</li>'
        '<li><strong>Save:</strong> your progress and your code are kept in this browser (see <a href="#your-progress">Your progress</a> below). Use <strong>Save</strong> to keep a copy of a program on your computer, and <strong>Upload</strong> to open it again. <strong>Reset code</strong> brings back the starter code if you want to start again.</li>')
        + '</ul>'
        + pc_kit(course) + pc_before_you_start(course) + pc_booklet_card(course) +   # Excel for IGCSE ICT: what to know first, and a short self-check
        # Save progress / Load progress: js/py-course.js downloads the progress as a file and reads it back
        '<h2 class="section-title" id="your-progress">Your progress</h2>'
        '<aside class="callout callout-red pc-progress-warning"><p><strong>Warning:</strong> your progress and your ' + ("designs" if course["lang"] == "cad" else "projects" if course["lang"] == "clack" else "circuits" if course["lang"] in ("logic", "elec") else "flowcharts" if course["lang"] == "flow" else "work" if course["lang"] in ("cmd", "linux", "win", "ai") else "code") + ' are saved only in this web browser, on this device. '
        'They will be lost if you clear your browser\'s cache, cookies or history, or use private browsing. They do not move to another device or browser.</p></aside>'
        '<p>Click <strong>Save progress</strong> now and then to download a progress file. To get your progress back, or to carry on using another device, click <strong>Load progress</strong> and choose that file. The course then opens the lesson you were last on.</p>'
        '<div class="pc-progress-tools" data-pc-progress-tools>'
        '<p class="quiz-buttons"><button type="button" class="quiz-button" data-pc-save-progress>Save progress</button>'
        '<input type="file" id="pc-load-progress" class="visually-hidden" accept=".json,application/json" data-pc-load-progress>'
        '<label for="pc-load-progress" class="quiz-button pdf-secondary">Load progress</label></p>'
        '<p class="pc-status" role="status" aria-live="polite" data-pc-progress-status></p></div>'
        '</div>'
        f'<div class="pc-sections">{"".join(sections)}</div>\n'
        f'</article>\n{side}</div>\n'
        f'{pc_trademark(course)}'
    )


def pc_editor_link(lines, name, tool="python-editor"):
    """A link that opens code in the site's Python Editor or C++ Editor (tools/python-editor.html reads #code=p<base64url of the UTF-8 text>)."""
    packed = base64.urlsafe_b64encode("\n".join(lines).encode("utf-8")).decode("ascii").rstrip("=")
    return f'../tools/{tool}.html#code=p{packed}&amp;name={quote(name)}'


PC_LEVELS = {"Easy": "easy", "Medium": "medium", "Challenge": "challenge"}


def pc_notes_figures(images):
    """The pictures of a notes page, under the steps of a concept or of a 3D Design worked example."""
    return [f'<figure class="lesson-figure pc-figure pc-notes-figure"><img src="../images/{esc(img["src"])}" alt="{esc(img["alt"])}" '
            f'width="{img.get("width", 640)}" height="{img.get("height", 480)}" loading="lazy">'
            + (f'<figcaption>{img["caption"]}</figcaption>' if img.get("caption") else "") + '</figure>' for img in images]


def pc_notes_concept(section, concept, number):
    """One concept on a notes page, as a white card: what it is (with blue key-term cards), step by step, diagrams,
    a worked example (Try it), common mistakes, and practice tasks with an Open in Python Editor button and a hidden solution."""
    cid = concept["id"]
    if section["course"]["lang"] in ("sql", "data"):   # SQL Basic: a concept can pick its own database file (Section 9 mixes the big and small sets)
        PC_SQL_DB[0] = concept.get("db") or section.get("db", "")
    out = [f'<section class="lesson-card pc-notes-card" id="{cid}" aria-labelledby="{cid}-title">',
           f'<h2 id="{cid}-title">{number}. {esc(concept["title"])}</h2>', concept["intro"]]
    out += [pc_key_term({"word": html.unescape(t["term"]), "say": t["say"], "eg": t.get("eg"), "mark": t.get("mark")})
            for t in concept.get("terms", [])]   # key word cards, as in the lessons (eg and mark optional)
    if concept.get("steps"):
        out.append('<h3 class="section-divider">Step by step</h3><ol class="pc-notes-steps">'
                   + "".join(f"<li>{s}</li>" for s in concept["steps"]) + "</ol>")
    out.append(pc_in_word(concept.get("word")))
    out.append(pc_in_powerpoint(concept.get("powerpoint")))
    out.append(pc_in_access(concept.get("access")))
    out.append(pc_in_excel(concept.get("excel")))   # Excel for IGCSE ICT: an "In Excel" or "Exam tip" box under the steps
    out += pc_notes_figures(concept.get("images", []))
    out.append(ppt_file_html(concept.get("file")))   # PowerPoint for IGCSE ICT: a text file to look at
    out.append(pc_circuit(concept.get("circuit")))   # Logic Gates: the symbol and the truth table side by side
    if section["course"]["lang"] == "flow":
        out.append(pc_flowart(concept))   # Flowcharts: "chart", "grow" or "watch" under the pictures
    ex = concept.get("example")
    if ex and section["course"]["lang"] == "sheet":   # Excel Basic: the worked example is a spreadsheet to try
        out.append(f'<h3 class="section-divider">Worked example: {esc(ex["title"])}</h3>{ex.get("intro", "")}{pc_vba(ex["vba"]) if "vba" in ex else pc_sheet(ex["sheet"])}{pc_in_excel(ex.get("excel"))}')
        out.append('<ul class="pc-points">' + "".join(f"<li>{p}</li>" for p in ex["explain"]) + "</ul>")
        ex = None
    if ex and section["course"]["lang"] == "word":   # Word Basic: the worked example is a page to type on
        out.append(f'<h3 class="section-divider">Worked example: {esc(ex["title"])}</h3>{ex.get("intro", "")}{pc_doc(ex["doc"])}{pc_in_word(ex.get("word"))}')
        out.append('<ul class="pc-points">' + "".join(f"<li>{p}</li>" for p in ex["explain"]) + "</ul>")
        ex = None
    if ex and section["course"]["lang"] == "slides":   # PowerPoint Basic: the worked example is slides to work on
        out.append(f'<h3 class="section-divider">Worked example: {esc(ex["title"])}</h3>{ex.get("intro", "")}{pc_deck(ex["deck"])}{pc_in_powerpoint(ex.get("powerpoint"))}')
        out.append('<ul class="pc-points">' + "".join(f"<li>{p}</li>" for p in ex["explain"]) + "</ul>")
        ex = None
    if ex and section["course"]["lang"] == "database":   # Access Basic: the worked example is a database to work in
        out.append(f'<h3 class="section-divider">Worked example: {esc(ex["title"])}</h3>{ex.get("intro", "")}{pc_base(ex["base"])}{pc_in_access(ex.get("access"))}')
        out.append('<ul class="pc-points">' + "".join(f"<li>{p}</li>" for p in ex["explain"]) + "</ul>")
        ex = None
    if ex and section["course"]["lang"] == "logic":   # Logic Gates: the worked example is a circuit to try, solved step by step
        out.append(f'<h3 class="section-divider">Worked example: {esc(ex["title"])}</h3>{ex.get("intro", "")}{pc_circuit(ex.get("circuit"))}')
        out.append('<ol class="pc-notes-steps">' + "".join(f"<li>{p}</li>" for p in ex["explain"]) + "</ol>")
        ex = None
    if ex and section["course"]["lang"] == "flow":   # Flowcharts: the worked example is a flowchart ("chart", "grow" or "watch") with its reasons
        out.append(f'<h3 class="section-divider">Worked example: {esc(ex["title"])}</h3>{ex["intro"].replace("<!--flow-->", pc_flowart(ex)) if "<!--flow-->" in ex.get("intro", "") else ex.get("intro", "") + pc_flowart(ex)}')
        out.append('<ol class="pc-notes-steps">' + "".join(f"<li>{p}</li>" for p in ex["explain"]) + "</ol>")
        ex = None
    if ex and section["course"]["lang"] in ("cad", "ai", "elec"):   # 3D Design, AI and Electronics: the worked example is a list of steps, as there is no code
        out.append(f'<h3 class="section-divider">Worked example: {esc(ex["title"])}</h3>{ex.get("intro", "")}')
        out.append('<ol class="pc-notes-steps">' + "".join(f"<li>{p}</li>" for p in ex["explain"]) + "</ol>")
        out += pc_notes_figures(ex.get("images", []))
        ex = None
    if ex:
        out.append(f'<h3 class="section-divider">Worked example: {esc(ex["title"])}</h3>{ex.get("intro", "")}')
        out.append(pc_pair(ex["code"], ex["pseudo"], tryit=True, vfiles=ex.get("vfiles")) if ex.get("pseudo")   # Python beside Cambridge pseudocode (Python Course 2)
                   else pc_code(ex["code"], tryit=True, files=ex.get("files"), vfiles=ex.get("vfiles"), address=ex.get("address", "")))   # vfiles: the starting virtual files (Section 8 on)
        out.append('<ul class="pc-points">' + "".join(f"<li>{p}</li>" for p in ex["explain"]) + "</ul>")
    if concept.get("trace"):   # trace tables to fill in (engine item F), checked by js/py-course.js as in a lesson trace step
        out.append('<h3 class="section-divider">Trace it yourself</h3>')
        for tr in concept["trace"]:
            out.append(f'<div class="pc-notes-trace" data-pc-notes-trace><p class="pc-ask">{esc(tr["ask"])}</p>\n'
                       + (f'<div class="fa-tracestep">{pc_flowart(tr)}<div>' if tr.get("chart") else "") + pc_pair(tr.get("code"), tr.get("pseudo"), vfiles=tr.get("vfiles")) + pc_trace_table(cid, tr)
                       + f'<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p><p>{esc(tr["explain"])}</p></div>' + ("</div></div>" if tr.get("chart") else "") + "</div>")
    if concept.get("mistakes"):
        word = "span" if section["course"]["lang"] in ("cad", "ai", "elec") else "code"   # 3D Design and AI: the mistakes are sentences, not code
        rows = "".join(
            '<li class="pc-mistake">'
            f'<p class="pc-mistake-row"><span class="pc-mistake-tag pc-mistake-tag--bad">Wrong</span><{word}>{esc(m["wrong"])}</{word}></p>'
            f'<p class="pc-mistake-why">{m["why"]}</p>'
            f'<p class="pc-mistake-row"><span class="pc-mistake-tag pc-mistake-tag--good">Right</span><{word}>{esc(m["right"])}</{word}></p></li>'
            for m in concept["mistakes"])
        out.append(f'<h3 class="section-divider">Common mistakes</h3><ul class="pc-mistakes">{rows}</ul>')
    if concept.get("practice") and section["course"]["lang"] == "sheet":   # Excel Basic: each task starts in a sheet; the solution is a sheet too
        tasks = "".join(
            f'<div class="pc-practice pc-practice--{PC_LEVELS[t["level"]]}">'
            f'<h4 class="pc-practice-title"><span class="pc-level">{esc(t["level"])}</span> {esc(t["title"])}</h4>{t["task"]}'
            f'{pc_vba(t["starter"]["vba"]) if "vba" in t["starter"] else """<p class="pc-tiles-label">Try it here:</p>""" + pc_sheet(t["starter"])}'
            f'<details class="pc-solution"><summary><span class="pc-sol-show">Click to show a solution</span><span class="pc-sol-hide">Click to hide the solution</span></summary>'
            f'{pc_vba(t["solution"]["vba"]) if "vba" in t["solution"] else pc_sheet_solution(t["solution"])}{t.get("explain", "")}</details></div>' for t in concept["practice"])
        out.append('<h3 class="section-divider">Practice tasks</h3><p class="pc-practice-intro">' + ("" if any("vba" in t["starter"] for t in concept["practice"]) else "Each task has its own small spreadsheet. ") +
                   'Try it yourself before you look at the solution.</p>' + tasks)
    elif concept.get("practice") and section["course"]["lang"] == "word":   # Word Basic: each task starts on a page; the solution is a finished page
        tasks = "".join(
            f'<div class="pc-practice pc-practice--{PC_LEVELS[t["level"]]}">'
            f'<h4 class="pc-practice-title"><span class="pc-level">{esc(t["level"])}</span> {esc(t["title"])}</h4>{t["task"]}'
            f'<p class="pc-tiles-label">Try it here:</p>{pc_doc(t["starter"])}'
            f'<details class="pc-solution"><summary><span class="pc-sol-show">Click to show a solution</span><span class="pc-sol-hide">Click to hide the solution</span></summary>'
            f'{(pc_doc_view if section["course"]["slug"] in WORD_FLOW_COURSES else pc_doc_static)(t["solution"], "Solution")}{t.get("explain", "")}</details></div>' for t in concept["practice"])
        out.append('<h3 class="section-divider">Practice tasks</h3><p class="pc-practice-intro">Each task has its own small page to type on. '
                   'Try it yourself before you look at the solution.</p>' + tasks)
    elif concept.get("practice") and section["course"]["lang"] == "slides":   # PowerPoint Basic: each task starts with slides; the solution is slides too
        tasks = "".join(
            f'<div class="pc-practice pc-practice--{PC_LEVELS[t["level"]]}">'
            f'<h4 class="pc-practice-title"><span class="pc-level">{esc(t["level"])}</span> {esc(t["title"])}</h4>{t["task"]}'
            f'<p class="pc-tiles-label">Try it here:</p>{pc_deck(t["starter"])}'
            f'<details class="pc-solution"><summary><span class="pc-sol-show">Click to show a solution</span><span class="pc-sol-hide">Click to hide the solution</span></summary>'
            f'{pc_deck_static(t["solution"], "Solution")}{t.get("explain", "")}</details></div>' for t in concept["practice"])
        out.append('<h3 class="section-divider">Practice tasks</h3><p class="pc-practice-intro">Each task has its own slides to work on. '
                   'Try it yourself before you look at the solution.</p>' + tasks)
    elif concept.get("practice") and section["course"]["lang"] == "database":   # Access Basic: each task starts with a database; the solution shows its tables
        tasks = "".join(
            f'<div class="pc-practice pc-practice--{PC_LEVELS[t["level"]]}">'
            f'<h4 class="pc-practice-title"><span class="pc-level">{esc(t["level"])}</span> {esc(t["title"])}</h4>{t["task"]}'
            f'<p class="pc-tiles-label">Try it here:</p>{pc_base(t["starter"])}'
            f'<details class="pc-solution"><summary><span class="pc-sol-show">Click to show a solution</span><span class="pc-sol-hide">Click to hide the solution</span></summary>'
            f'{pc_base_static(t["solution"]) if t.get("solution") else ""}{t.get("explain", "")}</details></div>' for t in concept["practice"])
        out.append('<h3 class="section-divider">Practice tasks</h3><p class="pc-practice-intro">Each task has its own small database to work in. '
                   'Try it yourself before you look at the solution.</p>' + tasks)
    elif concept.get("practice") and section["course"]["lang"] == "logic":   # Logic Gates: each task is a board or a truth table; the solution is a circuit
        tasks = "".join(
            f'<div class="pc-practice pc-practice--{PC_LEVELS[t["level"]]}">'
            f'<h4 class="pc-practice-title"><span class="pc-level">{esc(t["level"])}</span> {esc(t["title"])}</h4>{t["task"]}{pc_logic_practice(t["starter"])}'
            f'<details class="pc-solution"><summary><span class="pc-sol-show">Click to show a solution</span><span class="pc-sol-hide">Click to hide the solution</span></summary>'
            f'{pc_circuit(t["solution"])}{t.get("explain", "")}</details></div>' for t in concept["practice"])
        out.append('<h3 class="section-divider">Practice tasks</h3><p class="pc-practice-intro">Do each task here on the page. Nothing is saved. '
                   'Try it yourself before you look at the solution.</p>' + tasks)
    elif concept.get("practice") and section["course"]["lang"] == "flow":   # Flowcharts: each task is a board; the solution is the finished flowchart
        tasks = "".join(
            f'<div class="pc-practice pc-practice--{PC_LEVELS[t["level"]]}">'
            f'<h4 class="pc-practice-title"><span class="pc-level">{esc(t["level"])}</span> {esc(t["title"])}</h4>{t["task"]}{pc_flow_practice(t["starter"])}'
            f'<details class="pc-solution"><summary><span class="pc-sol-show">Click to show a solution</span><span class="pc-sol-hide">Click to hide the solution</span></summary>'
            f'{pc_flowart(t["solution"] if "tree" in t["solution"] else {"chart": t["solution"]}) if "list" not in t["solution"] else t["solution"]["list"]}{t.get("explain", "")}</details></div>' for t in concept["practice"])
        out.append('<h3 class="section-divider">Practice tasks</h3><p class="pc-practice-intro">Draw each flowchart here on the page. Nothing is saved. '
                   'Try it yourself before you look at the solution.</p>' + tasks)
    elif concept.get("practice") and section["course"]["lang"] in ("cad", "ai", "elec"):   # 3D Design: tasks for the 3D tool ("tool": true) or for thinking; AI: questions. The solution is a list of steps
        tool = ('<p class="pc-practice-actions"><a class="quiz-button pc-open-editor" href="../tools/3d-designer.html" target="_blank" rel="noopener">'
                'Open the 3D CAD Designer<span class="visually-hidden"> (opens in a new tab)</span></a></p>')
        tasks = "".join(
            f'<div class="pc-practice pc-practice--{PC_LEVELS[t["level"]]}">'
            f'<h4 class="pc-practice-title"><span class="pc-level">{esc(t["level"])}</span> {esc(t["title"])}</h4>{t["task"]}{tool if t.get("tool") and section["course"]["lang"] == "cad" else ""}'
            f'<details class="pc-solution"><summary><span class="pc-sol-show">Click to show a solution</span><span class="pc-sol-hide">Click to hide the solution</span></summary>'
            f'<ol class="pc-notes-steps">{"".join(f"<li>{s}</li>" for s in t["solution"])}</ol>{t.get("explain", "")}</details></div>' for t in concept["practice"])
        out.append('<h3 class="section-divider">Practice tasks</h3><p class="pc-practice-intro">Try each task yourself before you look at the solution.</p>' + tasks)
    elif concept.get("practice") and section["course"]["lang"] in ("html", "md", "logo", "js", "php", "sql", "basic", "data"):
        # The HTML course has its own editor with a live preview, so a task opens its starter code right here (Try it)
        tasks = []
        for task in concept["practice"]:
            level = task["level"]
            tasks.append(
                f'<div class="pc-practice pc-practice--{PC_LEVELS[level]}">'
                f'<h4 class="pc-practice-title"><span class="pc-level">{esc(level)}</span> {esc(task["title"])}</h4>{task["task"]}'
                f'<p class="pc-tiles-label">Starter code:</p>{pc_code(task["starter"], tryit=True, files=task.get("files"), unlock=task.get("unlock"), address=task.get("address", ""))}'
                f'<details class="pc-solution"><summary><span class="pc-sol-show">Click to show a solution</span><span class="pc-sol-hide">Click to hide the solution</span></summary>'
                f'{pc_code(task["solution"], tryit=True, files=task.get("solution_files"), address=task.get("address", ""))}{task.get("explain", "")}</details></div>')
        out.append('<h3 class="section-divider">Practice tasks</h3>'
                   f'<p class="pc-practice-intro">Click <strong>Try it</strong> under a task to open its starter code in an editor {"that shows the turtle\'s drawing" if section["course"]["lang"] == "logo" else "with a live preview and a console" if section["course"]["lang"] == "js" and any(t.get("files") for t in concept["practice"]) else "with a console" if section["course"]["lang"] == "js" else "that shows the result under each cell" if section["course"]["lang"] == "data" else "that shows the result table" if section["course"]["lang"] == "sql" else "with its own screen" if section["course"]["lang"] == "basic" else "with a live preview"}. '
                   'Try it yourself before you look at the solution.</p>' + "".join(tasks))
    elif concept.get("practice"):
        tasks, cpp = [], section["course"]["lang"] == "cpp"
        tool, tool_name = ("cpp-editor", "C++ Editor") if cpp else ("python-editor", "Python Editor")
        for k, task in enumerate(concept["practice"], 1):
            level = task["level"]
            name = f'section{section["number"]}_{cid}_{PC_LEVELS[level]}'.replace("-", "_") + (".cpp" if cpp else ".py")
            tasks.append(
                f'<div class="pc-practice pc-practice--{PC_LEVELS[level]}">'
                f'<h4 class="pc-practice-title"><span class="pc-level">{esc(level)}</span> {esc(task["title"])}</h4>{task["task"]}'
                + (pc_pseudo(task["pseudo"]) if task.get("pseudo") else "")   # the pseudocode to turn into Python (Python Course 2)
                + (f'<p class="pc-tiles-label">Starter code and files:</p>{pc_code(task["starter"], tryit=True, vfiles=task["vfiles"] or None)}' if task.get("vfiles") is not None else   # file tasks start right here: the site's Python Editor cannot open files
                   f'<p class="pc-practice-actions"><a class="quiz-button pc-open-editor" href="{pc_editor_link(task["starter"], name, tool)}" '
                   f'target="_blank" rel="noopener">Open in {tool_name}<span class="visually-hidden"> (opens in a new tab)</span></a></p>') +
                f'<details class="pc-solution"><summary><span class="pc-sol-show">Click to show a solution</span><span class="pc-sol-hide">Click to hide the solution</span></summary>'
                f'{pc_pair(task["solution"], task.get("solution_pseudo"), tryit=True, vfiles=task.get("vfiles") or None)}{task.get("explain", "")}</details></div>')
        out.append('<h3 class="section-divider">Practice tasks</h3>'
                   + ('<p class="pc-practice-intro">Click <strong>Try it</strong> under a task to start it with its files. '
                      if any(t.get("vfiles") is not None for t in concept["practice"]) else
                      f'<p class="pc-practice-intro">Click <strong>Open in {tool_name}</strong> to start a task with its starter code. ')
                   + 'Try it yourself before you look at the solution.</p>' + "".join(tasks))
    if concept.get("remember"):   # a Remember box at the end of the card, as at the end of a lesson
        out.append(pc_remember(concept["remember"]))
    if concept.get("lesson"):
        les = next((l for l in section["lessons"] if l["id"] == concept["lesson"]), None)
        if les:
            out.append(f'<p class="pc-notes-back">Back to the lesson: <a href="{les["id"]}.html">{esc(les["title"])}</a></p>')
    out.append("</section>")
    return "\n".join(out)


def pycourse_notes_content(section):
    """The section notes page: a top card (breadcrumb, title, how to use, Print notes, contents), one card per concept,
    then the course side menu. js/py-course.js adds Try it to the examples and solutions, and runs Print notes."""
    notes = section["notes_data"]
    crumb = (f'<a href="../index.html">Home</a> / <a href="index.html">{esc(section["course"]["crumb"])}</a> / '
             f'<span aria-current="page">Section {section["number"]} notes</span>')
    toc = "".join(f'<li><a href="#{c["id"]}">{esc(c["title"])}</a></li>' for c in notes["concepts"])
    first = section["lessons"][0]["id"] if section["lessons"] else ""
    concepts = "\n".join(pc_notes_concept(section, c, n) for n, c in enumerate(notes["concepts"], 1))
    # the bottom breadcrumb goes inside the last white card
    cards, end, after = f'{concepts}\n'.rpartition("</section>")
    cards += f'<p class="breadcrumb lesson-crumb lesson-crumb--card">{crumb}</p>\n' + end + after
    return (
        '<div class="lesson-layout">\n<article class="lesson pc-notes" data-pc-notes>\n'
        '<section class="lesson-card lesson-head">\n'
        f'<p class="breadcrumb lesson-crumb">{crumb}</p>\n'
        f'<p class="pc-kicker">Section {section["number"]} &middot; Notes</p>\n'
        f'<h1>{esc(notes["title"])}</h1>\n<p class="lead no-clamp">{esc(notes["summary"])}</p>\n'
        f'<p class="pc-notes-how">Each part explains one idea step by step, with {"a picture or a table" if section["course"]["lang"] == "ai" else "a diagram"}, a worked example and common mistakes. '
        + ('Each answer is hidden until you click to show it.' if section["course"]["lang"] == "ai" else
           ('Click <strong>Try it</strong> to open an example in an editor that shows the turtle\'s drawing. Each practice task has starter code to open the same way, '
            'and its solution is hidden until you click to show it.' if section["course"]["lang"] == "logo" else
            'Click <strong>Try it</strong> to open an example in an editor and run it. Each practice task has starter code to open the same way, '
            'and its solution is hidden until you click to show it.' if section["course"]["lang"] in ("js", "sql", "basic", "data") else
            'Click <strong>Try it</strong> to open an example in an editor with a live preview. Each practice task has starter code to open the same way, '
            'and its solution is hidden until you click to show it.') if section["course"]["lang"] in ("html", "md", "logo", "js", "php", "sql", "basic", "data") else
           'Some examples are small spreadsheets that you can type in, and some are VBA code to read. The solution of each practice task is hidden until you click to show it.'
           if section["course"]["lang"] == "sheet" and any("vba" in (c.get("example") or {}) for c in section["notes_data"]["concepts"]) else
           'Each example is a small spreadsheet you can type in. Each practice task starts in a spreadsheet here on the page, '
           'and its solution is hidden until you click to show it.' if section["course"]["lang"] == "sheet" else
           'Each example is a small page you can type on. Each practice task starts on a page here in your browser, '
           'and its solution is hidden until you click to show it.' if section["course"]["lang"] == "word" else
           'Each example has slides you can work on. Each practice task starts with slides here in your browser, '
           'and its solution is hidden until you click to show it.' if section["course"]["lang"] == "slides" else
           'Each example has a database you can work in. Each practice task starts with a database here in your browser, '
           'and its solution is hidden until you click to show it.' if section["course"]["lang"] == "database" else
           'Tap the switches in each example. You can do each practice task here on the page, '
           'and its solution is hidden until you click to show it.' if section["course"]["lang"] == "logic" else
           'You can do the practice tasks that need it in the <a href="../tools/3d-designer.html">3D CAD Designer</a>, '
           'and each solution is hidden until you click to show it.' if section["course"]["lang"] == "cad" else
           'Try each practice task yourself first. Its solution is hidden until you click to show it.' if section["course"]["lang"] == "elec" else
           'Press Play to watch an example. You can draw each practice task here on the page, '
           'and its solution is hidden until you click to show it.' if section["course"]["lang"] == "flow" else
           'Click <strong>Try it</strong> to run an example here. Each practice task opens in the '
           + ('<a href="../tools/cpp-editor.html">C++ Editor</a>' if section["course"]["lang"] == "cpp" else '<a href="../tools/python-editor.html">Python Editor</a>') + ', and its solution is hidden until you click to show it.') + '</p>\n'
        '<p class="quiz-buttons pc-notes-buttons"><button type="button" class="quiz-button pdf-secondary" data-pc-print>Print notes</button>'
        + (f'<a class="quiz-button pdf-secondary" href="{first}.html">Go to the lessons</a>' if first else "") + '</p>\n'
        + pc_practice_files(section) +
        f'<nav class="pc-notes-toc" aria-labelledby="pc-toc-title"><h2 id="pc-toc-title" class="pc-notes-toc-title">In these notes</h2><ul>{toc}</ul></nav>\n'
        '</section>\n'
        f'{cards}'
        '</article>\n'
        f'{pc_side(section, "notes")}</div>\n'
        f'<p class="breadcrumb lesson-crumb breadcrumb--bottom lesson-crumb--page">{crumb}</p>\n'
        f'{pc_trademark(section["course"])}'
    )


def pycourse_notes_json_ld(section):
    """schema.org LearningResource markup for a section notes page."""
    notes = section["notes_data"]
    data = {
        "@context": "https://schema.org", "@type": "LearningResource", "name": notes["title"],
        "description": notes["summary"], "inLanguage": "en", "educationalLevel": "Beginner",
        "learningResourceType": "Study guide", "isAccessibleForFree": True,
        "teaches": [c["title"] for c in notes["concepts"]],
        "isPartOf": {"@type": "Course", "name": section["course"]["page_title"], "url": f"{SITE_URL}/{section['course']['slug']}/"},
        "provider": {"@type": "Organization", "name": "Compute Lounge", "sameAs": SITE_URL},
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n  '


def pycourse_json_ld(course):
    """schema.org Course markup for the landing page (free, online, self-paced)."""
    data = {
        "@context": "https://schema.org", "@type": "Course", "name": course["page_title"],
        "description": course["description"], "inLanguage": "en", "educationalLevel": course.get("level", "Beginner"),
        "isAccessibleForFree": True, "teaches": course.get("teaches", "Python programming with turtle graphics"),
        "provider": {"@type": "Organization", "name": "Compute Lounge", "sameAs": SITE_URL},
        "offers": {"@type": "Offer", "category": "Free", "price": 0, "priceCurrency": "USD"},
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": course.get("workload", "PT20H")},
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n  '


MD_SCRIPTS = ("vendor/markdown-it/markdown-it-15.2.0.umd.min.js", "vendor/markdown-it/markdown-it-footnote-4.1.0.min.js",
              "vendor/markdown-it/markdown-it-task-lists-2.1.1.min.js", "md-run.js")


# Full screen tasks with the instructions on the left (js/full-steps.js): every course lesson page except Code with Clackety, which has its own version
PC_FULL_STEPS = '<link rel="stylesheet" href="../css/full-steps.css">\n  <script src="../js/full-steps.js" defer></script>\n  '


LINUX_SCRIPTS = ("linux-run.js", "linux-files.js", "linux-text.js", "linux-system.js", "linux-help.js", "linux-mark.js", "linux-term.js")


def linux_tasks():
    """Every task of the Linux courses in one file, tools/linux-tasks.json, for the Linux Terminal tool. The same checks as in the lesson."""
    out = []
    for course in (LINUXCOURSE, LINUXCOURSE2, LINUXCOURSE3):
        for section in course.get("sections", []):
            for n, lesson in enumerate(section.get("lessons", []), 1):
                for i, step in enumerate(lesson["steps"], 1):
                    if step["type"] == "code":
                        out.append({"id": f"{lesson['id']}-{i}", "lesson": f"{section['number']}.{n} {lesson['title']}", "title": step["title"], "html": step["html"], "cmd": step.get("cmd") or {}, "checks": step["checks"],
                                    "solution": step["solution"], "hint": step.get("hint", ""), "href": f"../{course['slug']}/{lesson['id']}.html", "course": course["crumb"], "shown": course["slug"] not in HIDDEN_COURSES})
    return out


def pc_scripts(course, start=False):
    """The two scripts of a course page (start: the start page, which can have a "Check what you know" quiz). py-course.js reads data-course (the course folder) to pick the course's own progress key."""
    mark = f' data-course="{course["script_course"]}"' if course["script_course"] else ""
    helper = {"html": "html-course.js", "md": "html-course.js", "js": "html-course.js", "php": "html-course.js", "sql": "html-course.js", "logo": "logo-course.js", "sheet": "excel-course.js", "word": "word-course.js", "slides": "powerpoint-course.js", "database": "access-course.js", "logic": "logic-course.js", "flow": "flowchart-course.js", "basic": "basic-course.js", "cad": "cad-course.js", "elec": "electronics-course.js", "clack": "clackety-course.js", "cmd": "cmd-course.js", "linux": "linux-course.js", "win": "win-course.js", "ai": "ai-course.js", "data": "data-cells.js", "cpp": "cpp-course.js"}.get(course["lang"], "py-help.js")   # HTML: preview and page checks; Logo: turtle drawing and checks
    runner = ('<script src="../js/cpp-run.js" defer></script>\n  <script src="../js/cpp-help.js" defer></script>\n  ' if course["lang"] == "cpp" else   # C++: the compiler and the error help
              '<script src="../js/js-run.js" defer></script>\n  ' if course["lang"] == "js" else   # JavaScript Basic: runs the code safely
              '<script src="../js/sql-run.js" defer></script>\n  ' + ('<link rel="stylesheet" href="../css/data-stats.css">\n  <script src="../js/data-stats.js" defer></script>\n  ' if course["slug"] == "data-course-2" else "") if course["lang"] == "sql" else
              ('<script src="../js/sql-run.js" defer></script>\n  ' if course["slug"] == "php-course-2" else "") + '<script src="../js/php-run.js" defer></script>\n  ' if course["lang"] == "php" else   # PHP Basic: PHP in a worker
              '<link rel="stylesheet" href="../css/basic-course.css">\n  <script src="../js/basic-run.js" defer></script>\n  <script src="../js/basic-screen.js" defer></script>\n  ' if course["lang"] == "basic" else
              '<link rel="stylesheet" href="../css/data-python.css">\n  <script src="../js/py-help.js" defer></script>\n  <script src="../js/data-python.js" defer></script>\n  ' if course["lang"] == "data" else   # Data Analysis Advanced: the Python engine
              '<link rel="stylesheet" href="../css/cmd-course.css">\n  <script src="../js/cmd-run.js" defer></script>\n  ' if course["lang"] == "cmd" else
              '<link rel="stylesheet" href="../css/cmd-course.css">\n  <link rel="stylesheet" href="../css/linux-course.css">\n  ' + "".join(f'<script src="../js/{name}" defer></script>\n  ' for name in LINUX_SCRIPTS) if course["lang"] == "linux" else
              "".join(f'<link rel="stylesheet" href="../css/{name}.css">\n  ' for name in ("win-course", "win-files", "win-settings", "win-apps"))
              + ("".join(f'<link rel="stylesheet" href="../css/{p.name}">\n  ' for p in sorted((ROOT / "css").glob("pc-lab*.css"), key=lambda p: (len(p.name), p.name))) if course["slug"] in ("computer-course", "computer-course-2", "computer-course-3") else "")
              + '<script src="../js/win-run.js" defer></script>\n  <script src="../js/win-icons.js" defer></script>\n  ' if course["lang"] == "win" else
              '<link rel="stylesheet" href="../css/ai-course.css">\n  <link rel="stylesheet" href="../css/ai-course-lessons.css">\n  <script src="../js/ai-topics.js" defer></script>\n  <script src="../js/ai-run.js" defer></script>\n  ' if course["lang"] == "ai" else
              '<link rel="stylesheet" href="../css/cad-course.css">\n  ' if course["lang"] == "cad" else   # 3D Design: js/cad-course.js loads the 3D tool when a task needs it
              '<link rel="stylesheet" href="../css/circuit-bench.css">\n  <link rel="stylesheet" href="../css/electronics-course.css">\n  '
              '<script src="../js/circuit-solve.js" defer></script>\n  <script src="../js/circuit-bench.js" defer></script>\n  ' if course["lang"] == "elec" else   # Electronics: the solver, then the board
              '<link rel="stylesheet" href="../css/clackety-course.css">\n  ' if course["lang"] == "clack" else   # Code with Clackety: js/clackety-course.js opens the tool when a task needs it
              "".join(f'<script src="../js/{name}" defer></script>\n  ' for name in MD_SCRIPTS) if course["lang"] == "md" else   # Markdown Basic: the converter and its add-ons
              '<script src="../js/excel-pivot.js" defer></script>\n  <script src="../js/excel-charts.js" defer></script>\n  <script src="../js/excel-goalseek.js" defer></script>\n  ' + ('<script src="../js/excel-entry.js" defer></script>\n  <script src="../js/excel-tables.js" defer></script>\n  <script src="../js/excel-team.js" defer></script>\n  <script src="../js/excel-arrays.js" defer></script>\n  <script src="../js/excel-functions.js" defer></script>\n  <script src="../js/excel-audit.js" defer></script>\n  <script src="../js/excel-whatif.js" defer></script>\n  <script src="../js/excel-pivot-plus.js" defer></script>\n  <script src="../js/excel-pivot-dash.js" defer></script>\n  <script src="../js/excel-expert-charts.js" defer></script>\n  <script src="../js/excel-vba.js" defer></script>\n  <script src="../js/excel-exam.js" defer></script>\n  ' if course["slug"] == "excel-expert" else "") + '<script src="../js/excel-advanced.js" defer></script>\n  ' if course.get("slug") in ("excel-advanced", "excel-expert") else
              "".join(f'<script src="../js/{name}" defer></script>\n  ' for name in DATA_SCRIPTS) if course["slug"] == "data-course" else
              '<script src="../js/logic-expression.js" defer></script>\n  <script src="../js/art-finish.js" defer></script>\n  <script src="../js/logic-scenes.js" defer></script>\n  ' if course["lang"] == "logic" else
              "".join(f'<script src="../js/{name}.js" defer></script>\n  ' for name in ("flowchart-core", "art-finish", "flowchart-scenes", "flowchart-board")) if course["lang"] == "flow" else
              '<script src="../js/word-course.js" defer></script>\n  ' + ({"powerpoint-igcse": '<script src="../js/powerpoint-igcse.js" defer></script>\n  ', "powerpoint-advanced": '<link rel="stylesheet" href="../css/powerpoint-advanced.css">\n  <script src="../js/powerpoint-igcse.js" defer></script>\n  <script src="../js/powerpoint-advanced.js" defer></script>\n  ', "powerpoint-expert": '<link rel="stylesheet" href="../css/powerpoint-advanced.css">\n  <link rel="stylesheet" href="../css/powerpoint-expert.css">\n  <script src="../js/powerpoint-igcse.js" defer></script>\n  <script src="../js/powerpoint-advanced.js" defer></script>\n  <script src="../js/powerpoint-expert.js" defer></script>\n  <script src="../js/powerpoint-vba.js" defer></script>\n  '}.get(course["slug"], "")) if course["lang"] == "slides" else
              '<script src="../js/access-igcse.js" defer></script>\n  ' if course["slug"] == "access-igcse" else
              "".join(f'<script src="../js/{name}" defer></script>\n  ' for name in ACC3_SCRIPTS) if course["slug"] == "access-advanced" else
              "".join(f'<script src="../js/{name}" defer></script>\n  ' for name in ACC4_SCRIPTS + ("excel-exam.js",)) if course["slug"] == "access-expert" else
              '<script src="../js/word-igcse.js" defer></script>\n  ' + ('<script src="../js/word-advanced.js" defer></script>\n  ' if course["slug"] in ("word-advanced", "word-expert") else "") + ('<link rel="stylesheet" href="../css/word-expert.css">\n  <script src="../js/word-expert.js" defer></script>\n  <script src="../js/word-vba.js" defer></script>\n  <script src="../js/excel-exam.js" defer></script>\n  ' if course["slug"] == "word-expert" else "") if course["slug"] in WORD_FLOW_COURSES else "")   # SQL Basic: SQLite in a worker
    quiz = '<script src="../js/self-check.js" defer></script>\n  ' if start and course.get("selfcheck") else ""
    apps = "".join(f'<script src="../js/{name}.js" defer></script>\n  ' for name in ("win-files", "win-settings", "win-apps")) if course["lang"] == "win" else ""   # after win-course.js
    if course["slug"] in ("computer-course", "computer-course-2", "computer-course-3"):   # Computer Essentials (was Computer Basics): the garden web, the garden world, then the activities (every js/pc-lab-*.js, sorted)
        lab = sorted(p.name for p in (ROOT / "js").glob("pc-lab-*.js"))
        apps += "".join(f'<script src="../js/{name}" defer></script>\n  ' for name in ["pc-web.js", "pc-world.js", "pc-lab.js"] + lab)
    return f'{runner}<script src="../js/{helper}" defer></script>\n  {apps}<script src="../js/py-course.js"{mark} defer></script>\n  {quiz}'



def fill_site_stats(out_dir):
    """After the build: count the pages, words, characters and images on the site, and fill the
    Site Information section of the About us page. Only the main content of each page is counted;
    menus, side panels, scripts and the Site Information section itself are left out."""
    pages = sorted(out_dir.rglob("*.html"))
    words = chars = 0
    images = set()
    uses = described = 0            # picture uses, and how many have real alt text
    sections = {}                   # pages per top-level folder, index pages left out
    for page in pages:
        rel = page.relative_to(out_dir).parts
        if len(rel) > 1 and rel[-1] != "index.html":
            sections[rel[0]] = sections.get(rel[0], 0) + 1
        match = re.search(r"<main\b.*?</main>", page.read_text(encoding="utf-8"), re.S)
        if not match:
            continue
        body = re.sub(r'<section id="site-information".*?</section>', " ", match.group(0), flags=re.S)
        body = re.sub(r"<(script|style|noscript|nav|aside)\b.*?</\1>", " ", body, flags=re.S)
        for tag in re.findall(r"<img\b[^>]*>", body):
            alt = re.search(r'\balt="([^"]*)"', tag)
            uses += 1
            if alt and alt.group(1).strip() and alt.group(1).strip().lower() != "lesson picture":
                described += 1
        for src in re.findall(r'<img\b[^>]*?\bsrc="([^"]+)"', body):
            src = src.split("?")[0]
            images.add(src if src.startswith(("http:", "https:", "data:")) else str((page.parent / src).resolve()))
        text = re.sub(r"</?(?:a|strong|em|b|i|span|code|abbr|sup|sub|small|mark|kbd)\b[^>]*>", "", body)
        text = html.unescape(re.sub(r"<[^>]+>", " ", text))
        text = re.sub(r"\s+", " ", text).strip()
        words += len(text.split())
        chars += len(text)
    # Counts from the source files, so they follow the content as it grows.
    lesson_list = [x for x in json.loads(LESSONS_FILE.read_text(encoding="utf-8")) if x.get("status") == "published"]
    by_course = {}
    for x in lesson_list:
        by_course[x["course"]] = by_course.get(x["course"], 0) + 1
    questions = 0
    for f in (ROOT / "content" / "tests").glob("*.json"):
        data = json.loads(f.read_text(encoding="utf-8"))
        questions += len(data.get("questions", [])) + len(data.get("questions_b", []))
    key_words = 0
    for f in (ROOT / "content" / "summaries").glob("*.json"):
        key_words += len(json.loads(f.read_text(encoding="utf-8")).get("keywords", []))
    minutes = round(words / 200)
    stats = {
        "pages": f"{len(pages):,}", "words": f"{words:,}", "chars": f"{chars:,}", "images": f"{len(images):,}",
        "lessons": f"{len(lesson_list):,} (" + ", ".join(f"{n} {c}" for c, n in sorted(by_course.items())) + ")",
        "courses": f"{sections.get('python-course', 0) + sections.get('python-course-2', 0) + sections.get('chatbot-course', 0) + sections.get('chatbot-course-2', 0) + sections.get('chatbot-course-3', 0) + sections.get('html-course', 0) + sections.get('css-course', 0) + sections.get('html-course-2', 0) + sections.get('markdown-course', 0) + sections.get('js-course', 0) + sections.get('php-course', 0) + sections.get('php-course-2', 0) + sections.get('logo-course', 0) + sections.get('logo-course-2', 0) + sections.get('blocks-course', 0) + sections.get('blocks-course-2', 0) + sections.get('blocks-course-3', 0) + sections.get('blocks-course-4', 0) + sections.get('excel-course', 0) + sections.get('excel-igcse', 0) + sections.get('excel-advanced', 0) + sections.get('excel-expert', 0) + sections.get('word-course', 0) + sections.get('word-igcse', 0) + sections.get('powerpoint-course', 0) + sections.get('powerpoint-igcse', 0) + sections.get('access-course', 0) + sections.get('access-igcse', 0) + sections.get('access-advanced', 0) + sections.get('cad-course', 0) + sections.get('cad-course-2', 0) + sections.get('cad-course-3', 0) + sections.get('electronics-course', 0) + sections.get('clackety-course', 0) + sections.get('cmd-course', 0) + sections.get('cmd-course-2', 0) + sections.get('cmd-course-3', 0) + sections.get('linux-course', 0) + sections.get('linux-course-2', 0) + sections.get('linux-course-3', 0) + sections.get('windows-course', 0) + sections.get('computer-course', 0) + sections.get('computer-course-2', 0) + sections.get('computer-course-3', 0) + sections.get('ai-course', 0) + sections.get('data-course', 0) + sections.get('data-course-2', 0) + sections.get('data-course-3', 0) + sections.get('logic-course', 0) + sections.get('logic-course-2', 0) + sections.get('flowchart-course', 0) + sections.get('flowchart-course-2', 0) + sections.get('basic-course', 0) + sections.get('sql-course', 0) + sections.get('sql-course-2', 0) + sections.get('sql-course-3', 0):,}",
        "blog": f"{sections.get('blog', 0):,}", "news": f"{sections.get('news', 0):,}",
        "ai_news": f"{sections.get('ai-news', 0):,}",
        "gaming": f"{sections.get('gaming', 0):,}", "tools": f"{sections.get('tools', 0):,}",
        "questions": f"{questions:,}", "keywords": f"{key_words:,}",
        "alt": f"{round(100 * described / uses) if uses else 0}% ({described:,} of {uses:,})",
        "reading": f"{minutes // 60:,} hours {minutes % 60} minutes",
        "updated": date.today().strftime("%d %B %Y").lstrip("0"),
    }
    about = out_dir / "about.html"
    if about.exists():
        about_text = about.read_text(encoding="utf-8")
        for name, value in stats.items():
            about_text = about_text.replace("{{stat_" + name + "}}", value)
        about.write_text(about_text, encoding="utf-8")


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
    lessons = sorted(lessons + load_summaries(lessons) + load_tests(lessons), key=lambda i: (i["course_key"], i["unit"], i["order"]))
    PAPERS[:] = load_papers(lessons) if PAPERS_LIVE else []
    THEORY[:] = load_theory(lessons)
    # News sections: Tech News is always built. AI News and Gaming News are built and linked only once they have a weekly page.
    news = []   # [(section key, weekly pages, newest first)]
    for key in NEWS_SECTIONS:
        items = load_news(key)
        if items or key == "news":
            LIVE_SECTIONS.add(key)
            news.append((key, items))
    BLOG["posts"] = load_blog()
    for tl in TIMELINES:
        tl.update(load_timeline(tl))
    TOOLS[:] = load_tools()
    GAMES[:] = load_games()
    PYCOURSE.update(load_pycourse("python-course"))
    PYCOURSE2.update(load_pycourse("python-course-2"))
    CHATCOURSE.update(load_pycourse("chatbot-course"))
    CHATCOURSE2.update(load_pycourse("chatbot-course-2"))
    CHATCOURSE3.update(load_pycourse("chatbot-course-3"))
    HTMLCOURSE.update(load_pycourse("html-course"))
    HTMLCOURSE2.update(load_pycourse("html-course-2"))
    CSSCOURSE.update(load_pycourse("css-course"))
    MDCOURSE.update(load_pycourse("markdown-course"))
    JSCOURSE.update(load_pycourse("js-course"))
    SQLCOURSE.update(load_pycourse("sql-course"))
    SQLCOURSE2.update(load_pycourse("sql-course-2"))
    SQLCOURSE3.update(load_pycourse("sql-course-3"))
    PHPCOURSE.update(load_pycourse("php-course"))
    PHPCOURSE2.update(load_pycourse("php-course-2"))
    EXCELCOURSE.update(load_pycourse("excel-course"))
    EXCELCOURSE2.update(load_pycourse("excel-igcse"))
    EXCELCOURSE3.update(load_pycourse("excel-advanced"))
    EXCELCOURSE4.update(load_pycourse("excel-expert"))
    WORDCOURSE.update(load_pycourse("word-course"))
    WORDCOURSE2.update(load_pycourse("word-igcse"))
    WORDCOURSE3.update(load_pycourse("word-advanced"))
    WORDCOURSE4.update(load_pycourse("word-expert"))
    PPTCOURSE.update(load_pycourse("powerpoint-course"))
    PPTCOURSE2.update(load_pycourse("powerpoint-igcse"))
    PPTCOURSE3.update(load_pycourse("powerpoint-advanced"))
    PPTCOURSE4.update(load_pycourse("powerpoint-expert"))
    ACCESSCOURSE.update(load_pycourse("access-course"))
    ACCESSCOURSE2.update(load_pycourse("access-igcse"))
    ACCESSCOURSE3.update(load_pycourse("access-advanced"))
    ACCESSCOURSE4.update(load_pycourse("access-expert"))
    CADCOURSE.update(load_pycourse("cad-course"))
    CADCOURSE2.update(load_pycourse("cad-course-2"))
    CADCOURSE3.update(load_pycourse("cad-course-3"))
    ELECCOURSE.update(load_pycourse("electronics-course"))
    CLACKCOURSE.update(load_pycourse("clackety-course"))
    CLACKCOURSE2.update(load_pycourse("clackety-course-2"))
    CLACKCOURSE3.update(load_pycourse("clackety-course-3"))
    CMDCOURSE.update(load_pycourse("cmd-course"))
    CMDCOURSE2.update(load_pycourse("cmd-course-2"))
    CMDCOURSE3.update(load_pycourse("cmd-course-3"))
    CPPCOURSE.update(load_pycourse("cpp-course"))
    CPPCOURSE2.update(load_pycourse("cpp-course-2"))
    CPPCOURSE3.update(load_pycourse("cpp-course-3"))
    LINUXCOURSE.update(load_pycourse("linux-course"))
    LINUXCOURSE2.update(load_pycourse("linux-course-2"))
    LINUXCOURSE3.update(load_pycourse("linux-course-3"))
    WINCOURSE.update(load_pycourse("windows-course"))
    PCBCOURSE.update(load_pycourse("computer-course"))
    PCBCOURSE2.update(load_pycourse("computer-course-2"))
    PCBCOURSE3.update(load_pycourse("computer-course-3"))
    AICOURSE.update(load_pycourse("ai-course"))
    DATACOURSE.update(load_pycourse("data-course"))
    DATACOURSE2.update(load_pycourse("data-course-2"))
    DATACOURSE3.update(load_pycourse("data-course-3"))
    LOGICCOURSE.update(load_pycourse("logic-course"))
    LOGICCOURSE2.update(load_pycourse("logic-course-2"))
    FLOWCOURSE.update(load_pycourse("flowchart-course"))
    FLOWCOURSE2.update(load_pycourse("flowchart-course-2"))
    LOGOCOURSE.update(load_pycourse("logo-course"))
    LOGOCOURSE2.update(load_pycourse("logo-course-2"))
    BASICCOURSE.update(load_pycourse("basic-course"))
    BLOCKSCOURSE.update(load_blocks_course("blocks-course"))
    BLOCKSCOURSE2.update(load_blocks_course("blocks-course-2"))
    BLOCKSCOURSE3.update(load_blocks_course("blocks-course-3"))
    BLOCKSCOURSE4.update(load_blocks_course("blocks-course-4"))
    NAV_TARGETS.update(topic_targets(lessons, preview))
    OVERVIEW_TARGETS.update(overview_targets(lessons, preview))
    UNIT_LESSON_COUNT.clear()
    for item in lessons:
        if lesson_link(item, preview):
            pair = (item["course_key"], item["unit"])
            UNIT_LESSON_COUNT[pair] = UNIT_LESSON_COUNT.get(pair, 0) + 1

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir()
    for folder in ("css", "js", "images", "files"):  # copy static files if the folder exists (files: downloads such as the Excel practice files)
        if (ROOT / folder).exists():
            shutil.copytree(ROOT / folder, OUT_DIR / folder)
    # The Video Converter's service worker must sit in /tools/ so its scope covers the tool page (see js/coi-sw.js)
    (OUT_DIR / "tools").mkdir(exist_ok=True)
    shutil.copy(ROOT / "js" / "coi-sw.js", OUT_DIR / "tools" / "coi-sw.js")

    paths = [""]  # sitemap entries, relative to SITE_URL
    page_images = {}  # page path -> image files on that page, for the image sitemap

    write(OUT_DIR / "CNAME", "computelounge.com\n")  # GitHub Pages custom domain
    write(OUT_DIR / "index.html", render_page(
        template, root="", title="Free IGCSE ICT Lessons and Coding Courses | Compute Lounge",
        description="Free lessons, unit tests and revision summaries for Cambridge IGCSE ICT, plus logic gates, flowchart and coding courses, and free browser tools.",
        nav_active="home", content=home_content(lessons, news), path="", image=share_image(),
        extra_head=site_json_ld(),
    ))

    page_count = 1
    for key, (name, description) in CATEGORIES.items():
        in_category = [g for g in guides if g["category"] == key]
        for filename, content in category_pages(key, in_category, lessons, preview):
            write(OUT_DIR / key / filename, render_page(
                template, root="../", title=("KS3 ICT Lessons, Years 7 to 9 | Compute Lounge" if key == "ks3-ict"
                                                       else "IGCSE ICT 0417: Free Lessons, Notes and Unit Tests" if key == "igcse-ict" else f"{name} | Compute Lounge"),
                description=("Key Stage 3 ICT units for Years 7 to 9, with lessons and notes to build computing and ICT skills before IGCSE." if key == "ks3-ict" else description),
                nav_active=key, content=content,
                path=f"{key}/" if filename == "index.html" else f"{key}/{filename}",
            ))
            paths.append(f"{key}/" if filename == "index.html" else f"{key}/{filename}")
            page_count += 1

    for guide in guides:
        write(OUT_DIR / "guides" / f"{guide['id']}.html", render_page(
            template, root="../", title=f"{guide['title']} | Compute Lounge",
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

    # Unit overview pages (content/units). Built only for units that have at least one built lesson.
    for key, (name, _) in CATEGORIES.items():
        for topic in [t for _, topics in MENU.get(key, []) for t in topics]:
            page = unit_page(key, topic, lessons, preview)
            if page is None:
                continue
            unit_title, description, content = page
            unit = unit_slug(topic)
            write(OUT_DIR / key / f"{unit}.html", render_page(
                template, root="../", title=f"{exam_title(unit_title, key, f'Unit {unit_number(key, topic)}')} | Compute Lounge",
                description=description, nav_active=key, content=content, path=f"{key}/{unit}.html",
                share=unit_booklet(unit) is not None,   # a unit with a booklet gets the Share button beside its title
                extra_head="".join(unit_video_json_ld(video) for video in unit_videos(key, unit)),
            ))
            paths.append(f"{key}/{unit}.html")
            page_count += 1

    # Teaching lessons (content/lessons). Only lessons whose body has been converted are built.
    for lesson in lessons:
        if not lesson["migrated"] or (lesson.get("status") != "published" and not preview):
            continue
        page_title = exam_title(lesson["unit_title"] if lesson.get("is_test") or lesson.get("is_summary") else lesson["title"], lesson["course_key"],
                                "Test" if lesson.get("is_test") else "Summary" if lesson.get("is_summary") else "Notes")
        write(OUT_DIR / "lessons" / f"{lesson['id']}.html", render_page(
            template, root="../", title=f"{page_title} | Compute Lounge",
            description=lesson["summary"], nav_active=lesson["course_key"],
            content=lesson_content(lesson, lessons, preview), path=f"lessons/{lesson['id']}.html", share=True,
            extra_head=('<script src="../js/quiz.js" defer></script>' if lesson.get("is_test")
                        else lesson_json_ld(lesson, meta_description(lesson["summary"])) + lesson_activity_script(lesson)),
        ))
        paths.append(f"lessons/{lesson['id']}.html")
        if lesson_updated(lesson) or iso_date(lesson.get("updated")):
            LASTMOD[f"lessons/{lesson['id']}.html"] = lesson_updated(lesson) or iso_date(lesson.get("updated"))
        page_count += 1
    for key in sorted({p["course_key"] for p in PAPERS}):
        description, content, head = paper_overview(key, lessons, preview)
        write(OUT_DIR / key / PAPER_OVERVIEW, render_page(
            template, root="../", title=f"{CATEGORIES[key][0]} Paper 1 Past Papers Online | Compute Lounge", description=description,
            nav_active=key, content=content, path=f"{key}/{PAPER_OVERVIEW}", share=True, extra_head=head,
        ))
        paths.append(f"{key}/{PAPER_OVERVIEW}")
        LASTMOD[f"{key}/{PAPER_OVERVIEW}"] = git_file_dates().get("content/past-papers/overview.html") or date.today().isoformat()
        page_count += 1
    for paper in PAPERS:
        write(OUT_DIR / paper["url"], render_page(
            template, root="../", title=f'{CATEGORIES[paper["course_key"]][0]} {paper["paper"]} {paper["year"]}: Past Paper Practice | Compute Lounge',
            description=paper_summary(paper), nav_active=paper["course_key"], content=paper_content(paper, lessons, preview),
            path=paper["url"], share=True, extra_head='<script src="../js/quiz.js" defer></script>',
        ))
        paths.append(paper["url"])
        write(OUT_DIR / paper["solved_url"], render_page(
            template, root="../", title=f'{CATEGORIES[paper["course_key"]][0]} {paper["paper"]} {paper["year"]} Solved: Answers | Compute Lounge',
            description=paper_solved_summary(paper), nav_active=paper["course_key"],
            content=paper_content(paper, lessons, preview, solved=True), path=paper["solved_url"], share=True,
            extra_head='<script src="../js/paper-solved.js" defer></script>',
        ))
        paths.append(paper["solved_url"])
        page_count += 2
    for key in CATEGORIES:
        if not mind_maps(key):
            continue
        description, content, head = mind_page(key, lessons, preview)
        write(OUT_DIR / key / MIND_PAGE, render_page(
            template, root="../", title=f"{CATEGORIES[key][0]} 0417 Mind Maps for Revision | Compute Lounge", description=description,
            nav_active=key, content=content, path=f"{key}/{MIND_PAGE}", share=True, extra_head=head,
        ))
        paths.append(f"{key}/{MIND_PAGE}")
        page_images[f"{key}/{MIND_PAGE}"] = [m["thumb"].removeprefix("images/") for m in mind_maps(key)]
        page_count += 1
    for key in CATEGORIES:
        if not theory_list(key):
            continue
        description, content, head = theory_page(key, lessons, preview)
        write(OUT_DIR / key / THEORY_PAGE, render_page(
            template, root="../", title=f"{CATEGORIES[key][0]} 0417 Theory Questions and Answers | Compute Lounge", description=description,
            nav_active=key, content=content, path=f"{key}/{THEORY_PAGE}", share=True, extra_head=head,
        ))
        paths.append(f"{key}/{THEORY_PAGE}")
        page_count += 1
    for item in THEORY:
        changed = git_file_dates().get(f'content/theory-questions/set-{item["set"]}.json')   # no date until committed
        for page in item["pages"]:
            build, script = ((theory_choice_content, "paper-solved.js" if page["solved"] else "quiz.js")
                             if page["style"] == "multiple-choice" else
                             (theory_exam_content, "" if page["solved"] else "exam-style.js"))
            write(OUT_DIR / page["url"], render_page(
                template, root="../", title=f'{CATEGORIES[page["course_key"]][0]} {page["name"]} | Compute Lounge',
                description=page["description"], nav_active=page["course_key"], content=build(item, page, lessons, preview),
                path=page["url"], share=True, extra_head=f'<script src="../js/{script}" defer></script>' if script else "",
            ))
            paths.append(page["url"])
            if changed:
                LASTMOD[page["url"]] = changed
            page_count += 1
    if any(lesson.get("status") == "published" or preview for lesson in lessons if lesson["migrated"]) \
            and (LESSON_DIR / "images").exists():
        shutil.copytree(LESSON_DIR / "images", OUT_DIR / "images" / "lessons")  # only when a lesson page uses them

    # News sections (loaded at the top of main): an index page and one page per week, newest first.
    for key, items in news:
        section = NEWS_SECTIONS[key]
        write(OUT_DIR / key / "index.html", render_page(
            template, root="../", title=f"{section['label']} | Compute Lounge", description=section["description"],
            nav_active=key, content=news_index_content(items, key), path=f"{key}/",
        ))
        paths.append(f"{key}/")
        page_count += 1
        if len(items) - 1 > LIST_SPLIT_AT:
            for y in sorted({i["date"].year for i in items}):
                write(OUT_DIR / key / f"{y}.html", render_page(
                    template, root="../", title=f"{section['label']} {y} | Compute Lounge",
                    description=f"Every weekly {section['label']} summary from {y}. {section['description']}",
                    nav_active=key, content=news_index_content(items, key, y), path=f"{key}/{y}.html"))
                paths.append(f"{key}/{y}.html")
                page_count += 1
        for item in items:
            page = f"{key}/{item['id']}.html"
            write(OUT_DIR / page, render_page(
                template, root="../", title=f"{item['title']} | Compute Lounge", description=item["summary"],
                nav_active=key, content=news_page_content(item, items, key), path=page, share=True,
                extra_head=news_json_ld(item, key), og_type="article",
            ))
            paths.append(page)
            if iso_date(item["id"]):
                LASTMOD[page] = iso_date(item["id"])
            page_images[page] = re.findall(r'images/(' + key + r'/[A-Za-z0-9_.-]+\.(?:svg|png|jpg|webp))', item["body"])
            page_count += 1

    # Blog: the index, one page per category and one page per article (content/blog).
    if BLOG["posts"]:
        for n in range(1, blog_page_count(BLOG["posts"]) + 1):
            file, extra = ("index.html", "") if n == 1 else (f"page-{n}.html", f", page {n}")
            path = "blog/" if n == 1 else f"blog/{file}"
            write(OUT_DIR / "blog" / file, render_page(
                template, root="../", title=f"Blog: Computing and Gaming History{extra} | Compute Lounge",
                description=BLOG_INTRO_SHORT + (f" Page {n}." if n > 1 else ""), nav_active="blog", content=blog_index_content(n), path=path))
            paths.append(path)
            page_count += 1
        write(OUT_DIR / "blog" / VGA_LANDING["slug"] / "index.html", render_page(
            template, root="../../", title=f"{VGA_LANDING['label']} | Compute Lounge", description=VGA_LANDING["description"],
            nav_active="blog", content=vga_landing_content(), path=f"blog/{VGA_LANDING['slug']}/"))
        paths.append(f"blog/{VGA_LANDING['slug']}/")
        page_count += 1
        for heading, group_page in BLOG_GROUP_PAGES.items():
            path = f"blog/{group_page['slug']}/"
            write(OUT_DIR / "blog" / group_page["slug"] / "index.html", render_page(
                template, root="../../", title=f"{heading} | Compute Lounge", description=group_page["description"],
                nav_active="blog", content=blog_group_content(heading), path=path))
            paths.append(path)
            page_count += 1
        for key, category in BLOG_CATEGORIES.items():
            posts = [p for p in BLOG["posts"] if p["category"] == key]
            for n in range(1, (1 if key == VGA_LANDING["category"] else blog_page_count(posts, lead=False)) + 1):
                file, extra = ("index.html", "") if n == 1 else (f"page-{n}.html", f", page {n}")
                path = f"blog/{key}/" if n == 1 else f"blog/{key}/{file}"
                write(OUT_DIR / "blog" / key / file, render_page(
                    template, root="../../", title=f"{category['label']}{extra} | Compute Lounge",
                    description=category["description"] + (f" Page {n}." if n > 1 else ""),
                    nav_active="blog", content=blog_category_content(key, n), path=path))
                paths.append(path)
                page_count += 1
        for post in BLOG["posts"]:
            page = blog_url(post)
            write(OUT_DIR / page, render_page(
                template, root="../../", title=f"{post['title']} | Compute Lounge", description=post["summary"],
                nav_active="blog", content=blog_post_content(post), path=page, extra_head=blog_json_ld(post), share=True,
                image=f"{SITE_URL}/{post['image']}", og_type="article", image_size=("1200", "900")))
            paths.append(page)
            if iso_date(post.get("updated") or post.get("published")):
                LASTMOD[page] = iso_date(post.get("updated") or post.get("published"))
            page_images[page] = re.findall(r'images/(blog/[A-Za-z0-9_.-]+\.(?:webp|png|jpg))', post["body"])
            page_count += 1

    # Timelines: for each one, the intro page with the timeline, then one page per development.
    for tl in live_timelines():
        write(OUT_DIR / timeline_url(tl), render_page(
            template, root="../../", title=f'{tl["title"]}: {tl["page_title"]} | Compute Lounge',
            description=tl["summary"], nav_active="blog", content=timeline_index_content(tl), path=f'blog/{tl["slug"]}/',
            extra_head=timeline_index_json_ld(tl) + '<script src="../../js/timeline.js" defer></script>\n  <script src="../../js/timeline-side.js" defer></script>\n  ', share=True))
        paths.append(f'blog/{tl["slug"]}/')
        page_count += 1
        for e in tl["entries"]:
            page = timeline_url(tl, e)
            write(OUT_DIR / page, render_page(
                template, root="../../", title=f'{e["title"]} ({e["date_label"]}) | {tl["title"]}', description=e["summary"],
                nav_active="blog", content=timeline_entry_content(tl, e), path=page, extra_head=timeline_json_ld(tl, e) + '<script src="../../js/timeline-side.js" defer></script>\n  ', share=True,
                image=f"{SITE_URL}/{e['image']}", og_type="article", image_size=("1200", "900")))
            paths.append(page)
            LASTMOD[page] = e["updated"].isoformat()
            page_images[page] = [e["image"].removeprefix("images/")]
            page_count += 1

    # Tools: the landing page and one page per tool (content/tools).
    if TOOLS:
        write_blast_off(ROOT / "content" / "play")
        write_card_sets()
        write(OUT_DIR / "tools" / "linux-tasks.json", json.dumps(linux_tasks(), ensure_ascii=False, separators=(",", ":")))   # the lessons' tasks, for the Linux Terminal
        write(OUT_DIR / "tools" / "index.html", render_page(
            template, root="../", title="Free Online Tools: PDF and Number Converters | Compute Lounge", description=TOOLS_INTRO,
            nav_active="tools", content=tools_index_content(), path="tools/"))
        paths.append("tools/")
        page_count += 1
        for tool in TOOLS:
            page = f"tools/{tool['id']}.html"
            write(OUT_DIR / page, render_page(
                template, root="../", title=(f"{tool['page_title']} | Compute Lounge" if tool.get("page_title") else f"{tool['title']} Files Online, Free and Private | Compute Lounge"),
                description=tool["description"], nav_active="tools", content=tool_page_content(tool), path=page,
                share=not tool.get("share"),   # tools with their own Share button (colour converter) keep it
                extra_head=tool_json_ld(tool) + tool_scripts(tool), image=share_image(tool["id"])))
            paths.append(page)
            page_count += 1

    # PDF guides, free and paid. A hidden guide, and the list while it has no guides to show, are noindex and not in the site map.
    for g in shop_guides():   # guides that are read on the site: one page per project
        for number, part in enumerate(g["web"]["pages"] if g.get("web") else []):
            page = f"guides/{web_guide_url(g, part)}"
            write(OUT_DIR / page, render_page(
                template, root="../", title=f'{part["title"] if part["slug"] else g["title"]}: {g["web"].get("page_title") or ("Free Clackety Project" if part["slug"] else "Free Clackety Guide")} | Compute Lounge',
                description=part.get("description") or g["summary"], nav_active="guides", content=web_guide_page(g, number), path=page, share=True,
                extra_head='<link rel="stylesheet" href="../css/guides.css">\n  <script src="../js/guides.js" defer></script>\n  ' + (f'<link rel="stylesheet" href="../css/{g["web"]["css"]}">\n  ' if g["web"].get("css") else "") + ('<meta name="robots" content="noindex">\n  ' if g.get("hidden") else "")))
            if not g.get("hidden"):
                paths.append(page)
                page_images[page] = sorted(set(re.findall(r'images/(guides/[A-Za-z0-9_./-]+-finished\.webp)', web_guide_page(g, number))))
            page_count += 1
    for g in [None] + [x for x in shop_guides() if not x.get("web")]:
        page = f"guides/{g['id']}.html" if g else "guides/index.html"
        listed = bool(shown_guides()) if g is None else not g.get("hidden")
        write(OUT_DIR / page, render_page(
            template, root="../", title=(g["title"] if g else "PDF Guides") + " | Compute Lounge",
            description=g["summary"] if g else "Free and paid printable PDF guides from Compute Lounge that take you through computing skills step by step.",
            nav_active="guides", content=shop_page(g), path=page if g else "guides/",
            extra_head="" if listed else '<meta name="robots" content="noindex">\n  '))
        if listed:
            paths.append(page if g else "guides/")
        page_count += 1

    # Game Vault: the landing page and one page per game (content/games).
    if GAMES:
        write(OUT_DIR / GAME_VAULT_DIR / "index.html", render_page(
            template, root="../", title=f"{GAME_VAULT_NAME}: Classic Open Source Games You Can Play Online | Compute Lounge",
            description=GAME_VAULT_INTRO, nav_active="games", content=games_index_content(), path=f"{GAME_VAULT_DIR}/"))
        paths.append(f"{GAME_VAULT_DIR}/")
        page_count += 1
        for game in GAMES:
            page = f"{GAME_VAULT_DIR}/{game['id']}.html"
            write(OUT_DIR / page, render_page(
                template, root="../", title=game["page_title"], description=game["description"], nav_active="games",
                content=game_page_content(game), path=page, share=True, extra_head=game_json_ld(game) + game_scripts(game)))
            paths.append(page)
            page_count += 1

    # Code with Tobbo and Tobbo's Coding Quest: the landing page and one page per built section (content/<slug>).
    for bc in (BLOCKSCOURSE, BLOCKSCOURSE2, BLOCKSCOURSE3, BLOCKSCOURSE4):
        if not bc:
            continue
        slug = bc["slug"]
        write(OUT_DIR / slug / "index.html", render_page(
            template, root="../", title=f"{bc['page_title']} | Compute Lounge", description=bc["description"],
            nav_active=slug, content=blocks_index_content(bc), path=f"{slug}/",
            extra_head=blocks_json_ld(bc) + blocks_scripts(bc)))
        paths.append(f"{slug}/")
        page_count += 1
        for sec in bc_built(bc):
            page = f"{slug}/{sec['id']}.html"
            write(OUT_DIR / page, render_page(
                template, root="../", title=f"{sec['title']}: {bc['title']} Section {sec['number']}, Coding for {bc.get('ages', 'Ages 4 to 5')} | Compute Lounge",
                description=sec["description"], nav_active=slug, content=blocks_section_content(bc, sec),
                path=page, share=True, extra_head=blocks_scripts(bc)))
            paths.append(page)
            page_count += 1
            if sec.get("was"):        # the section's old address: a small page that sends visitors and search engines to the new one
                write(OUT_DIR / slug / f"{sec['was']}.html", '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                      f'<title>{esc(sec["title"])} | Compute Lounge</title>\n<meta http-equiv="refresh" content="0; url={sec["id"]}.html">\n'
                      f'<link rel="canonical" href="{SITE_URL}/{page}">\n</head>\n<body>\n<p>This page has moved: <a href="{sec["id"]}.html">{esc(sec["title"])}</a></p>\n</body>\n</html>\n')

    # Python Courses: each course has a landing page, one page per written lesson and optional section notes pages (content/<course>).
    for course in PYCOURSES:
        if not course:
            continue
        slug, scripts = course["slug"], pc_scripts(course)
        PC_CSS_FIRST[0] = bool(course.get("css_first"))
        PC_JS_FIRST[0] = course["lang"] == "js"
        PC_WRAP[0] = course["lang"] in ("md", "logic", "flow", "cad", "clack", "elec")   # Logic Gates: the blanks are in sentences, which wrap on phones
        PC_SQL_DB[0] = ""
        write(OUT_DIR / slug / "index.html", render_page(
            template, root="../", title=f"{course['page_title']} | Compute Lounge", description=course["description"],
            nav_active=course["nav"], content=pycourse_index_content(course), path=f"{slug}/",
            extra_head=pycourse_json_ld(course) + pc_scripts(course, start=True)))
        paths.append(f"{slug}/")
        if course.get("game"):   # the finished game as a file: the last lesson links to it
            shutil.copy(ROOT / "content" / slug / course["game"]["file"], OUT_DIR / slug / course["game"]["file"])
        page_count += 1
        for section, lesson in pc_lessons(course):
            PC_SQL_DB[0] = (lesson.get("db") or section.get("db", "")) if course["lang"] in ("sql", "data") else ""   # a lesson can pick its own file (Section 9 mixes the big and small sets)
            page = f"{slug}/{lesson['id']}.html"
            write(OUT_DIR / page, render_page(
                template, root="../", title=f"{lesson['title']}: {course['crumb']} Section {section['number']} | Compute Lounge",
                description=lesson["summary"], nav_active=course["nav"], content=pycourse_lesson_content(section, lesson),
                path=page, share=True, extra_head=scripts + ("" if course["lang"] == "clack" else PC_FULL_STEPS)))
            paths.append(page)
            page_count += 1
        for section in course["sections"]:   # section notes pages (content/<course>/notes-N.json)
            if not section.get("notes_data"):
                continue
            PC_SQL_DB[0] = section.get("db", "") if course["lang"] in ("sql", "data") else ""
            page = f"{slug}/{pc_notes_href(section)}"
            write(OUT_DIR / page, render_page(
                template, root="../", title=f"{section['notes_data']['title']} | {course['crumb']} | Compute Lounge",
                description=section["notes_data"]["summary"], nav_active=course["nav"], content=pycourse_notes_content(section),
                path=page, share=True, extra_head=pycourse_notes_json_ld(section) + scripts))
            paths.append(page)
            page_count += 1

    # Static pages from pages/, plus the visitor-facing site map.
    for slug, title, description, content in static_pages():
        write(OUT_DIR / f"{slug}.html", render_page(
            template, root="", title=f"{title} | Compute Lounge",
            description=description, nav_active="", content=content, path=f"{slug}.html",
            extra_head=('<link rel="stylesheet" href="css/guides.css">\n  <script src="js/guides.js" defer></script>\n  '
                        if 'class="credit-units sg-menu"' in content else ""),   # image credits unit pages: the guide page menu
        ))
        paths.append(f"{slug}.html")
        page_count += 1

    write(OUT_DIR / "sitemap.html", render_page(
        template, root="", title="Site map | Compute Lounge",
        description="A list of every page on Compute Lounge, organised by course and unit, so you can find any lesson quickly.", nav_active="",
        content=sitemap_content(guides, lessons, preview, news), path="sitemap.html",
    ))
    paths.append("sitemap.html")
    page_count += 1

    # Search index, loaded by js/search.js. Written as a script file so it also works when opened from disk.
    write(OUT_DIR / "js" / "search-index.js",
          "window.FIXWISE_SEARCH = " + json.dumps([r for r in search_records(guides, lessons, preview, news) if not is_hidden(r["href"])], ensure_ascii=False, separators=(",", ":")) + ";\n")
    # 404 page (GitHub Pages shows it for any missing address). noindex keeps it out of search; <base> makes the
    # relative links and styles work from any folder depth. It is not in the sitemap.
    write(OUT_DIR / "404.html", render_page(
        template, root="", title="Page not found | Compute Lounge",
        description="This page could not be found. Use the menu or the links on this page to find a lesson, course or tool on Compute Lounge.",
        nav_active="", content=not_found_content(), path=None,
        extra_head=f'<base href="{SITE_URL}/">\n  <meta name="robots" content="noindex">\n  ',
    ))
    # Mark's list of hidden courses, to open each one and check it. Not in menus, search or the sitemap (see is_hidden).
    hidden_rows = "".join(
        f'<li><a href="{c["slug"]}/index.html">{esc(c["crumb"])}</a></li>'
        for c in PYCOURSES + [BLOCKSCOURSE, BLOCKSCOURSE2, BLOCKSCOURSE3, BLOCKSCOURSE4] if c and c["slug"] in HIDDEN_COURSES)
    hidden_rows += "".join(f'<li><a href="{k}/index.html">{esc(v[0])}</a></li>' for k, v in CATEGORIES.items() if k in HIDDEN_COURSES)
    hidden_rows += "".join(f'<li><a href="guides/{g["id"]}.html">{esc(g["title"])}</a></li>' for g in shop_guides() if g.get("hidden"))
    write(OUT_DIR / HIDDEN_LIST_PAGE, render_page(
        template, root="", title="Hidden courses | Compute Lounge",
        description="Courses that are hidden from visitors while they are being checked. This page is not listed anywhere on Compute Lounge.",
        nav_active="", path=None, extra_head='<meta name="robots" content="noindex">\n  ',
        content=static_card("Hidden courses", '<h1>Hidden courses</h1><p class="lead">Open a course to check it.</p>'
                            f'<ul class="sitemap">{hidden_rows}</ul>\n', static_side(None)),
    ))
    # The C++ engine test, for real phones, tablets and school computers (see CPP_TEST_PAGE)
    cpp_tests = (ROOT / "scripts" / "cpp_engine" / "tests.json").read_text(encoding="utf-8").replace("<", "\\u003c")
    write(OUT_DIR / CPP_TEST_PAGE, render_page(
        template, root="", title="C++ test page | Compute Lounge",
        description="A page that checks if the C++ compiler works on this device. It is not listed anywhere on Compute Lounge.",
        nav_active="", path=None, extra_head='<meta name="robots" content="noindex">\n  <script src="js/cpp-run.js" defer></script>\n  <script src="js/cpp-test.js" defer></script>\n  ',
        content=static_card("C++ test page", '<h1>C++ test page</h1><div data-cpptest>'
            '<p class="lead">This page checks if C++ works on this device. The first time, it downloads 36 MB, so use Wi-Fi.</p>'
            '<h2>1. Run the tests</h2><p>Click the button and keep this page open until it has finished. Then copy the results.</p>'
            '<p><button type="button" class="quiz-button" data-start>Start the tests</button></p>'
            '<p role="status" aria-live="polite"><strong data-state>Ready</strong></p>'
            '<progress data-bar hidden style="width:100%" aria-label="Download"></progress>'
            '<ul data-list style="list-style:none;padding:0"></ul>'
            '<textarea data-report hidden readonly rows="8" style="width:100%" aria-label="Results"></textarea>'
            '<p><button type="button" class="quiz-button" data-copy hidden>Copy the results</button></p>'
            '<h2>2. Try a program</h2><p>Change the program if you like, then click Run. Type your answer in the output box and press Enter.</p>'
            '<textarea data-code rows="12" spellcheck="false" autocapitalize="off" autocomplete="off" style="width:100%;font:16px/1.5 Consolas,Menlo,monospace" aria-label="C++ program">'
            '#include &lt;iostream&gt;\n#include &lt;string&gt;\n\nint main() {\n  std::string name;\n  std::cout &lt;&lt; "Your name? ";\n  std::getline(std::cin, name);\n'
            '  std::cout &lt;&lt; "Hello, " &lt;&lt; name &lt;&lt; "!\\n";\n}\n</textarea>'
            '<p><button type="button" class="quiz-button" data-run>Run</button> <button type="button" class="quiz-button pdf-secondary" data-stop disabled>Stop</button></p>'
            '<div data-out role="log" aria-label="Output" tabindex="0" style="min-height:6em;max-height:16em;overflow:auto;white-space:pre-wrap;padding:12px;border:1px solid currentColor;font:16px/1.5 Consolas,Menlo,monospace"></div>'
            f'</div><script type="application/json" id="cpp-tests">{cpp_tests}</script>\n', static_side(None)),
    ))
    add_git_lastmod(paths)   # dates for the pages that have none yet, from git history (see add_git_lastmod)
    write(OUT_DIR / "sitemap.xml", sitemap_xml([p for p in paths if not is_hidden(p)], page_images))
    # Tells search engines they may crawl everything, and where the sitemap is.
    write(OUT_DIR / "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")

    for page_file in OUT_DIR.rglob("*.html"):
        finish_page_images(page_file)

    # Cloudflare serves files by their exact name (html_handling "none" in wrangler.jsonc), so each folder address needs a
    # line that shows its index.html, plus one that adds a missing end slash. GitHub Pages ignores this file.
    folders = sorted(f.parent.relative_to(OUT_DIR).as_posix() for f in OUT_DIR.rglob("index.html") if f.parent != OUT_DIR)
    folders = sorted(folders + ["clackety"])   # the app is copied in at the end (write_clackety)
    write(OUT_DIR / "_redirects", "/ /index.html 200\n/about /about.html 301\n/blog/history/ /blog/ 301\n/blog/history /blog/ 301\n/blog/history/index.html /blog/ 301\n/file-to-pdf/ /tools/file-to-pdf.html 301\n/file-to-pdf /tools/file-to-pdf.html 301\n"
          # the short address to join a Snakes and Ladders game. Phones often start with a capital letter, so both work
          + "".join(f"/{s} /tools/snakes-and-ladders.html#join 302\n" for s in ("snakes", "snakes/", "Snakes", "Snakes/"))
          + "".join(f"/{s} /tools/penalty-shootout.html#join 302\n" for s in ("penalty", "penalty/", "Penalty", "Penalty/"))
          + "".join(f"/{s} /tools/archery-quiz.html#join 302\n" for s in ("archery", "archery/", "Archery", "Archery/")) + "/Play /play/ 302\n/Play/ /play/ 302\n" + "".join(f"/{f} /{f}/ 301\n/{f}/ /{f}/index.html 200\n" for f in folders)
          # the course worksheets were removed (25 Dec 2026): their old PDF addresses go to the notes page of that section
          + "".join(f"/files/{c}/section-{n}-{kind}.pdf /{c}/section-{n}-notes.html 301\n"
                    for c, last in (("logic-course", 4), ("logic-course-2", 5), ("flowchart-course", 4), ("flowchart-course-2", 5))
                    for n in range(1, last + 1) for kind in ("worksheet", "answers")))

    # Browsers and search engines ask for /favicon.ico whatever the page's <link> tags say.
    shutil.copy(ROOT / "images" / "brand" / "favicon.ico", OUT_DIR / "favicon.ico")

    fill_site_stats(OUT_DIR)   # counts the finished pages, so it runs last (after alt text is finalised)
    write_clackety()           # after the counting: the app is not a page of the site
    write_file_to_pdf()

    print(f"Built {len(guides)} guide(s) and {page_count} page(s) plus search index and sitemap in {OUT_DIR.name}/" + (" (PREVIEW: includes drafts, do not upload)" if preview else ""))


if __name__ == "__main__":
    main()
