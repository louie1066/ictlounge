"""Draw the SVG diagrams for the Calculating File Sizes lesson. Usage: python3 calculating_file_sizes_svgs.py OUTDIR"""
import sys
from measuring_data_storage_svgs import svg, text, BLUE, DARK, GREEN, PURPLE

IMAGE_DESC = ("A picture made of 8 pixels across and 4 pixels down. Each pixel uses 2 bits. "
              "Width times height times colour depth is 8 times 4 times 2, which is 64 bits.")
SOUND_DESC = ("Two seconds of sound. Each second has 4 samples, and each sample is 3 bits. "
              "Sample rate times sample resolution times length is 4 times 3 times 2, which is 24 bits.")


def formula(parts, y):
    """Three numbers with a name under each, joined by multiplication signs."""
    b = []
    for x, (n, l1, l2, colour) in zip((70, 200, 330), parts):
        b += [text(x, y, n, 26, colour, True), text(x, y + 24, l1, 17, colour), text(x, y + 44, l2, 17, colour)]
    return b + [text(135, y, "×", 26), text(265, y, "×", 26)]


def image():
    rows, c, x0, y0 = ["SSSSSSYY", "SSGSSSYY", "SGGGSSSS", "LLLLLLLL"], 28, 88, 40
    fill = {"S": "#bfdbfe", "Y": "#fde047", "G": "#15803d", "L": "#86efac"}
    b = [text(x0 + 4 * c, 28, "8 pixels wide", 18, BLUE, True)]
    for r, row in enumerate(rows):
        b += [f'<rect x="{x0 + i * c}" y="{y0 + r * c}" width="{c}" height="{c}" fill="{fill[p]}" stroke="{DARK}" '
              f'stroke-width="1.5"/>' for i, p in enumerate(row)]
    b += [text(44, y0 + 2 * c - 12, "4", 18, GREEN, True), text(44, y0 + 2 * c + 8, "pixels", 18, GREEN, True),
          text(44, y0 + 2 * c + 28, "high", 18, GREEN, True),
          text(356, y0 + 2 * c - 2, "2 bits", 18, PURPLE, True), text(356, y0 + 2 * c + 18, "each", 18, PURPLE, True)]
    b += formula([("8", "width", "", BLUE), ("4", "height", "", GREEN), ("2", "colour", "depth", PURPLE)], 194)
    b.append(text(200, 280, "= 64 bits", 24, bold=True))
    return svg("How to work out the size of an image", IMAGE_DESC, b)


def sound():
    codes, w, x0, y = ["010", "101", "110", "100", "011", "001", "010", "111"], 45, 14, 62
    b = []
    for s in (0, 1):
        a = x0 + s * (4 * w + 12)
        b += [text(a + 2 * w, 28, f"Second {s + 1}", 18, GREEN, True),
              f'<path d="M{a} 52 V40 H{a + 4 * w} V52" fill="none" stroke="{GREEN}" stroke-width="3"/>']
        for i in range(4):
            b += [f'<rect x="{a + i * w}" y="{y}" width="{w}" height="44" fill="{"#dbeafe" if i % 2 else "#eff6ff"}" '
                  f'stroke="{DARK}" stroke-width="1.5"/>', text(a + (i + .5) * w, y + 29, codes[s * 4 + i], 18, bold=True)]
    b.append(text(200, 136, "Each box is 1 sample of 3 bits", 18))
    b += formula([("4", "sample", "rate", BLUE), ("3", "sample", "resolution", PURPLE), ("2", "length in", "seconds", GREEN)], 184)
    b.append(text(200, 280, "= 24 bits", 24, bold=True))
    return svg("How to work out the size of a sound file", SOUND_DESC, b)


if __name__ == "__main__":
    out = sys.argv[1]
    open(f"{out}/file-size-image.svg", "w").write(image())
    open(f"{out}/file-size-sound.svg", "w").write(sound())
