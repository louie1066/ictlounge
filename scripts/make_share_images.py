"""Make the 1200x630 PNG link-preview images in images/share/.

Social sites (Facebook, X, WhatsApp and others) do not draw SVG, so each guide's main diagram
is placed on a plain card with the guide title and the site name.

Run from the project folder:  python3 scripts/make_share_images.py
Needs rsvg-convert and ImageMagick (convert). Safe to re-run: it overwrites images/share/*.png.
generate.py adds the og:image tags automatically for every guide that has a PNG here.
"""
import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "share"
WIDTH, HEIGHT = 1200, 630
DIAGRAM_HEIGHT = 450          # space for the diagram, above the title strip
FONT = "DejaVu-Sans-Bold"


def run(args):
    subprocess.run(args, check=True)


def make_card(svg_path, title, out_path):
    """Draw svg_path at DIAGRAM_HEIGHT on a white card, with the title and 'Fixwise' underneath."""
    tmp = out_path.with_suffix(".tmp.png")
    run(["rsvg-convert", "-h", str(DIAGRAM_HEIGHT), "-b", "white", str(svg_path), "-o", str(tmp)])
    size = 40 if len(title) <= 38 else 32 if len(title) <= 52 else 26
    run([
        "convert", "-size", f"{WIDTH}x{HEIGHT}", "xc:white",
        str(tmp), "-gravity", "North", "-geometry", "+0+24", "-composite",
        "-fill", "#0f6b6b", "-draw", f"rectangle 0,{HEIGHT - 14} {WIDTH},{HEIGHT}",
        "-gravity", "South", "-font", FONT, "-fill", "#1f2937", "-pointsize", str(size),
        "-annotate", "+0+78", title,
        "-font", FONT, "-fill", "#0f6b6b", "-pointsize", "28", "-annotate", "+0+34", "Fixwise",
        str(out_path),
    ])
    tmp.unlink()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    made = 0
    with open(ROOT / "guides.csv", newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if not row.get("image"):
                continue
            svg = ROOT / "images" / row["image"]
            if not svg.exists():
                print(f"skip {row['id']}: {row['image']} not found")
                continue
            make_card(svg, row["title"], OUT / f"{row['id']}.png")
            made += 1
    logo = ROOT / "images" / "logo.svg"
    if logo.exists():  # used for the home page and any page without its own picture
        make_card(logo, "Free step-by-step how-to guides", OUT / "default.png")
        made += 1
    print(f"Made {made} share images in {OUT}")


if __name__ == "__main__":
    sys.exit(main())
