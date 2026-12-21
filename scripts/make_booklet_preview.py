#!/usr/bin/env python3
"""Build the on-page preview of a step by step booklet (the "look inside" card on a unit page).

    python3 scripts/make_booklet_preview.py <booklet.pdf> <out folder> <preview pages> [--no-watermark]

Only the preview pages are ever rendered, so the rest of the booklet is never on the site. Each page is saved as
page-NN.webp (900px wide, with a faint ComputeLounge watermark) and thumb-NN.webp (120px wide). Needs pdftoppm
(poppler), rsvg-convert and Pillow. Run it again whenever the PDF changes; the old files are replaced."""
import subprocess, sys, tempfile, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO = ROOT / "images" / "brand" / "computelounge-logo-faded-current.svg"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    watermark = "--no-watermark" not in sys.argv
    pdf, out, n = pathlib.Path(args[0]), pathlib.Path(args[1]), int(args[2])
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "150", "-f", "1", "-l", str(n), "-png", str(pdf), f"{tmp}/p"], check=True)
        mark = None
        if watermark:
            subprocess.run(["rsvg-convert", "-w", "520", str(LOGO), "-o", f"{tmp}/mark.png"], check=True)
            mark = Image.open(f"{tmp}/mark.png").convert("RGBA")
        for i in range(1, n + 1):
            src = sorted(pathlib.Path(tmp).glob("p-*.png"))[i - 1]
            page = Image.open(src).convert("RGB")
            page = page.resize((900, round(page.height * 900 / page.width)), Image.LANCZOS)
            if mark:
                m = mark.copy()
                m.putalpha(m.getchannel("A").point(lambda a: int(a * 1.0)))
                page = page.convert("RGBA")
                page.alpha_composite(m, ((page.width - m.width) // 2, (page.height - m.height) // 2))
                page = page.convert("RGB")
            page.save(out / f"page-{i:02d}.webp", "WEBP", quality=82, method=6)
            page.resize((120, round(page.height * 120 / page.width)), Image.LANCZOS).save(out / f"thumb-{i:02d}.webp", "WEBP", quality=80)
    print(f"{n} pages written to {out}")


if __name__ == "__main__":
    main()
