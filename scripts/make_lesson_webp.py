"""Make a smaller WebP copy of each lesson photo: content/lessons/images/<name>.jpg -> <name>.webp

Run from the project folder:  python3 scripts/make_lesson_webp.py     (needs Pillow)
generate.py uses the WebP copy on the pages by itself; lesson files keep the .jpg name, and the .jpg stays for slides and booklets.
A photo whose WebP copy would save less than 10% keeps its JPEG. A copy is remade only when the photo is newer (--all remakes every one).
"""
import io
import sys
from pathlib import Path

from PIL import Image, ImageOps

FOLDER = Path(__file__).resolve().parent.parent / "content" / "lessons" / "images"


def main():
    before = after = made = 0
    for photo in sorted([*FOLDER.glob("*.jpg"), *FOLDER.glob("*.jpeg")]):
        copy = photo.with_suffix(".webp")
        if copy.exists() and "--all" not in sys.argv and copy.stat().st_mtime >= photo.stat().st_mtime:
            continue
        with Image.open(photo) as im:
            icc = im.info.get("icc_profile")
            buffer = io.BytesIO()
            ImageOps.exif_transpose(im).convert("RGB").save(buffer, "WEBP", quality=80, method=6, **({"icc_profile": icc} if icc else {}))
        if buffer.tell() > photo.stat().st_size * 0.9:
            copy.unlink(missing_ok=True)
            continue
        copy.write_bytes(buffer.getvalue())
        before, after, made = before + photo.stat().st_size, after + buffer.tell(), made + 1
    print(f"Made {made} WebP copies: {before / 1e6:.1f} MB of JPEG is now {after / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
