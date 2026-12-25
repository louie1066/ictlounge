"""Draw the SVG diagrams for the Lossy Compression lesson. Usage: python3 lossy_compression_svgs.py OUTDIR"""
import sys
from measuring_data_storage_svgs import svg, text, BLUE, DARK, GREEN, PURPLE

SEND_DESC = ("Two files are sent over a connection that carries 1 MiB each second. The original file is 4 MiB and takes "
             "4 seconds. The compressed file is 1 MiB and takes 1 second.")
BEFORE_DESC = ("A picture of a house before and after lossy compression. Before, it has 8 by 8 pixels and is 128 bits. "
               "After, it has 4 by 4 pixels and is 32 bits. The house is now blocky and hard to recognise.")


def send():
    b = [text(200, 28, "The connection carries 1 MiB each second", 17)]
    for y, name, n, time, colour in ((50, "Original file: 4 MiB", 4, "4 seconds to send", BLUE),
                                     (174, "Compressed file: 1 MiB", 1, "1 second to send", GREEN)):
        b += [text(200, y + 18, name, 19, colour, True),
              f'<rect x="20" y="{y + 30}" width="360" height="48" rx="6" fill="#f3f4f6" stroke="{DARK}" stroke-width="2"/>']
        b += [f'<rect x="{29 + i * 87}" y="{y + 37}" width="81" height="34" rx="4" fill="{colour}"/>'
              + text(69.5 + i * 87, y + 60, "1 MiB", 17, "#ffffff", True) for i in range(n)]
        b.append(text(200, y + 102, time, 18, bold=True))
    return svg("Sending a file before and after compression", SEND_DESC, b)


def before_after():
    house = ["SSSRRSSS", "SSRRRRSS", "SRRRRRRS", "RRRRRRRR", "SWWWWWWS", "SWRRWWWS", "SWRRWWWS", "SWRRWWWS"]
    small = ["SRRS", "RRRR", "SWWS", "SRWS"]
    fill = {"S": "#bfdbfe", "R": "#b91c1c", "W": "#fef3c7"}
    b = []
    for x0, rows, title, l1, l2, colour in ((14, house, "Before", "8 × 8 pixels", "128 bits", BLUE),
                                            (214, small, "After", "4 × 4 pixels", "32 bits", PURPLE)):
        c = 172 // len(rows) if len(rows) == 4 else 21.5
        b.append(text(x0 + 86, 30, title, 21, colour, True))
        b += [f'<rect x="{x0 + i * c}" y="{44 + r * c}" width="{c}" height="{c}" fill="{fill[p]}" stroke="{DARK}" '
              f'stroke-width="1"/>' for r, row in enumerate(rows) for i, p in enumerate(row)]
        b += [text(x0 + 86, 244, l1, 18), text(x0 + 86, 272, l2, 20, colour, True)]
    return svg("A picture before and after lossy compression", BEFORE_DESC, b)


if __name__ == "__main__":
    out = sys.argv[1]
    open(f"{out}/compression-sending.svg", "w").write(send())
    open(f"{out}/compression-before-after.svg", "w").write(before_after())
