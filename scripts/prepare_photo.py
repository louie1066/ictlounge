"""Turn a photo into the 1200x800 WebP that recipe pages expect.

Run from the project folder:
    python3 scripts/prepare_photo.py <input image> <name>
Example:
    python3 scripts/prepare_photo.py ~/Downloads/rice.jpg cook-fluffy-rice

It crops the photo to 3:2 (centred), resizes it to 1200 x 800, applies the camera's rotation,
removes camera and location data, and saves images/photos/<name>.webp. Then put
photos/<name>.webp in the CSV `photo` column, and fill in `photo_alt` and `photo_credit`.
Needs Pillow:  pip install pillow
"""
import re
import sys
from pathlib import Path

from PIL import Image, ImageOps

WIDTH, HEIGHT = 1200, 800  # must match PHOTO_SIZE in generate.py
ROOT = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    source, name = Path(sys.argv[1]), sys.argv[2]
    if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
        sys.exit("name must be lowercase words joined by hyphens, like cook-fluffy-rice")
    if not source.exists():
        sys.exit(f"{source} not found")

    image = ImageOps.exif_transpose(Image.open(source)).convert("RGB")
    if image.width < WIDTH or image.height < HEIGHT:
        print(f"Warning: the photo is only {image.width} x {image.height}, so it will look soft when enlarged.")
    image = ImageOps.fit(image, (WIDTH, HEIGHT), Image.LANCZOS, centering=(0.5, 0.5))  # crop to 3:2 and resize

    out = ROOT / "images" / "photos" / f"{name}.webp"
    out.parent.mkdir(parents=True, exist_ok=True)
    image.save(out, "WEBP", quality=80, method=6)  # a new image carries no EXIF data
    print(f"Saved {out} ({out.stat().st_size // 1024} KB)")


main()
