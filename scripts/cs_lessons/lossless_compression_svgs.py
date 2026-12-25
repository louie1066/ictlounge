"""Draw the SVG diagrams for the Lossless Compression lesson. Usage: python3 lossless_compression_svgs.py OUTDIR"""
import sys
from measuring_data_storage_svgs import svg, text, BLUE, DARK, GREEN, PURPLE
from lossless_compression_data import PLAY, rle

TEXT_DESC = ("Fourteen letters in a row: seven G, four M and three T. They take 14 bytes. Run-length encoding stores "
             "them as six values: 7 G, 4 M, 3 T. They take 6 bytes.")
PLAY_DESC = ("A black play icon on a white grid of 8 by 8 pixels. The runs are listed beside it: "
             + ", ".join(f"{n} {'white' if c == 'W' else 'black'}" for n, c in rle(PLAY)) + ". "
             "The original is 64 bytes and the RLE version is 26 bytes.")
FILLS = {"G": ("#dbeafe", BLUE), "M": ("#dcfce7", GREEN), "T": ("#f3e8ff", PURPLE)}


def text_runs():
    runs, c, x0 = rle("GGGGGGGMMMMTTT"), 26, 18
    b, x = [text(200, 32, "Original: 14 bytes", 20, bold=True)], x0
    for n, ch in runs:
        fill, colour = FILLS[ch]
        b += [f'<rect x="{x + i * c}" y="50" width="{c}" height="44" fill="{fill}" stroke="{DARK}" stroke-width="1.5"/>'
              + text(x + i * c + c / 2, 79, ch, 19, bold=True) for i in range(n)]
        b += [f'<path d="M{x + 4} 102 V112 H{x + n * c - 4} V102" fill="none" stroke="{colour}" stroke-width="3"/>',
              text(x + n * c / 2, 136, f"run of {n}", 17, colour, True)]
        x += n * c
    b.append(text(200, 184, "RLE: 6 bytes", 20, bold=True))
    for i, (n, ch) in enumerate(runs):
        fill, colour = FILLS[ch]
        for k, s in enumerate((n, ch)):
            b += [f'<rect x="{34 + i * 118 + k * 48}" y="202" width="48" height="50" fill="{fill}" stroke="{colour}" stroke-width="2"/>',
                  text(58 + i * 118 + k * 48, 235, s, 24, bold=True)]
    b.append(text(200, 282, "Each run becomes a number and a letter", 17))
    return svg("Run-length encoding a line of text", TEXT_DESC, b)


def play_runs():
    c, runs = 25, rle(PLAY)
    b = [text(114, 30, "8 × 8 pixels", 20, BLUE, True), text(310, 30, "Runs", 20, GREEN, True)]
    b += [f'<rect x="{14 + i % 8 * c}" y="{46 + i // 8 * c}" width="{c}" height="{c}" '
          f'fill="{"#111827" if p == "B" else "#ffffff"}" stroke="#6b7280" stroke-width="1"/>' for i, p in enumerate(PLAY)]
    for i, (n, ch) in enumerate(runs):
        b.append(text(278 if i % 2 == 0 else 342, 64 + i // 2 * 29, f"{n}{ch}", 20, bold=True))
    b += [text(114, 280, "64 bytes", 20, BLUE, True), text(310, 280, "26 bytes", 20, GREEN, True)]
    return svg("Run-length encoding an image", PLAY_DESC, b)


if __name__ == "__main__":
    out = sys.argv[1]
    open(f"{out}/rle-text-runs.svg", "w").write(text_runs())
    open(f"{out}/rle-play-icon.svg", "w").write(play_runs())
