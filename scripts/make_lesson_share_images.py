"""Make the 1200x630 link-preview pictures for lessons, units and online courses, and the site's default one.

Run from the project folder after generate.py:  python3 scripts/make_lesson_share_images.py     (needs Pillow and rsvg-convert)
Reads the finished pages in build/ and writes images/share/lessons/, units/ and courses/ (JPG) and images/share/default.png.
Each card has the page's heading on the left and its first good picture on the right. Safe to re-run. A picture in PICK is used instead of the first one.
generate.py finds the pictures by name (share_picture()).
"""
import html
import io
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
OUT = ROOT / "images" / "share"
FONTS = Path("/usr/share/fonts/truetype/dejavu")
BLUE, ORANGE, WHITE, PALE = "#1f5f8b", "#f15a14", "#ffffff", "#dbe8f1"
# Pages whose first picture does not show the topic well: page key -> picture file under build/images/
PICK = {
    "lessons/manual-input-devices": "lessons/manual-input-curved-keyboard.webp",
    "lessons/direct-input-devices": "lessons/direct-input-barcode-gun.webp",
    "lessons/control-and-monitoring-systems": "lessons/control-thermostat.webp",
    "lessons/effects-of-ict-in-the-home": "lessons/homeict-smart-home.svg",
    "courses/electronics-course": "electronics-course/section-3-breadboard.svg",
    "courses/igcse-ict": "units/types-of-computers-overview.svg",
}


def font(size, bold=True):
    return ImageFont.truetype(str(FONTS / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)


def wrap(draw, text, face, width):
    lines = [""]
    for word in text.split():
        trial = f"{lines[-1]} {word}".strip()
        if draw.textlength(trial, font=face) <= width or not lines[-1]:
            lines[-1] = trial
        else:
            lines.append(word)
    return lines


def picture(path):
    """The picture as an RGB image on white, or None when it is too small to use."""
    if path.suffix == ".svg":
        data = subprocess.run(["rsvg-convert", "-w", "1000", "-b", "white", str(path)], capture_output=True)
        if data.returncode:
            return None
        im = Image.open(io.BytesIO(data.stdout))
    else:
        im = ImageOps.exif_transpose(Image.open(path))
        if im.width < 380 or im.height < 260:
            return None
    im = im.convert("RGBA")
    flat = Image.new("RGBA", im.size, "white")
    flat.alpha_composite(im)
    return flat.convert("RGB")


def first_picture(page_text, key):
    if key in PICK:
        return picture(BUILD / "images" / PICK[key])
    unit = re.fullmatch(r"lessons/(.+)-(?:summary|test)", key)   # unit summaries and tests take the unit's drawn picture
    if unit and (BUILD / "images" / "units" / f"{unit.group(1)}-overview.svg").exists():
        return picture(BUILD / "images" / "units" / f"{unit.group(1)}-overview.svg")
    main = re.search(r"<main\b.*?</main>", page_text, re.S)
    for src in re.findall(r'<img\b[^>]*? src="[./]*images/((?:lessons|units|[a-z0-9-]*course[a-z0-9-]*|section-pics)/[^"?]+)', main.group(0) if main else ""):
        path = BUILD / "images" / html.unescape(src)
        im = picture(path) if path.is_file() and "syllabus" not in src else None
        if im and 0.5 < im.width / im.height < 2.6:
            return im
    return None


def card(label, title, im, out):
    page = Image.new("RGB", (1200, 630), BLUE)
    draw = ImageDraw.Draw(page)
    draw.rectangle((0, 606, 1200, 630), fill=ORANGE)
    width = 540 if im else 1040
    draw.text((64, 64), label, font=font(28), fill=PALE)
    for size in range(66 if im else 84, 30, -2):
        lines = wrap(draw, title, font(size), width)
        if len(lines) * size * 1.2 <= 340 and max(draw.textlength(line, font=font(size)) for line in lines) <= width:
            break
    y = 128
    for line in lines:
        draw.text((64, y), line, font=font(size), fill=WHITE)
        y += size * 1.2
    draw.text((64, 524), "Compute Lounge", font=font(36), fill=WHITE)
    if im:
        im = ImageOps.contain(im, (480, 478), Image.LANCZOS)
        x, y = 648 + (488 - im.width) // 2, 64 + (478 - im.height) // 2
        draw.rounded_rectangle((x - 12, y - 12, x + im.width + 12, y + im.height + 12), 16, fill=WHITE)
        page.paste(im, (x, y))
    out.parent.mkdir(parents=True, exist_ok=True)
    page.save(out, **({"quality": 84, "optimize": True} if out.suffix == ".jpg" else {}))


def heading(text):
    main = text[text.index("<main"):]
    h1 = re.search(r"<h1\b[^>]*>(.*?)</h1>", main, re.S).group(1)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", h1)).split())


def main():
    made, plain = 0, []
    jobs = [(f"lessons/{p.stem}", p, "IGCSE ICT 0417") for p in sorted((BUILD / "lessons").glob("*.html"))]
    jobs += [(f"units/igcse-ict-{p.stem}", p, "IGCSE ICT 0417 unit") for p in sorted((BUILD / "igcse-ict").glob("*.html")) if p.stem != "index"]
    jobs += [(f"courses/{p.parent.name}", p, "Free online course") for p in sorted(BUILD.glob("*-course*/index.html"))
             + sorted(BUILD.glob("*-igcse/index.html")) + sorted(BUILD.glob("*-advanced/index.html")) + sorted(BUILD.glob("*-expert/index.html"))]
    jobs.append(("courses/igcse-ict", BUILD / "igcse-ict" / "index.html", "Free lessons, notes and tests"))
    for key, path, label in jobs:
        text = path.read_text(encoding="utf-8")
        if key.startswith("lessons/") and '<a href="../igcse-cs/"><span class="crumb-full">' in text:
            label = "IGCSE Computer Science 0478"
        im = first_picture(text, key)
        if im is None:
            plain.append(key)
        card(label, heading(text), im, OUT / f"{key}.jpg")
        made += 1
    card("computelounge.com", "Free ICT and coding lessons, courses and tools", None, OUT / "default.png")
    print(f"Made {made} pictures. No picture found for: {', '.join(plain) or 'none'}")


if __name__ == "__main__":
    main()
