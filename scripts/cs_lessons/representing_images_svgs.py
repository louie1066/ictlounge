"""Draw the SVG diagrams for the Representing Images lesson. Usage: python3 representing_images_svgs.py OUTDIR
Both pictures (the house and the sunset) are made up for this lesson."""
import sys

FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
DARK, LINE = "#1f2937", "#9ca3af"

HOUSE = ["00011000", "00111100", "01111110", "11111111",
         "01000010", "01011010", "01011010", "01111110"]


def svg(title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="400" height="300" fill="#ffffff"/>\n' + "\n".join(body) + "\n</svg>\n")


def text(x, y, s, size=17, anchor="middle", bold=False, extra=""):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{DARK}"'
            f'{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}{extra}>{s}</text>')


def binary():
    x0, y0, c = 12, 58, 27
    b = [text(200, 26, "Each pixel is stored as a bit", 18, bold=True), text(120, 48, "Picture"), text(312, 48, "Stored bits")]
    for r, row in enumerate(HOUSE):
        for k, bit in enumerate(row):
            b.append(f'<rect x="{x0 + k * c}" y="{y0 + r * c}" width="{c}" height="{c}" '
                     f'fill="{"#111827" if bit == "1" else "#ffffff"}" stroke="{LINE}"/>')
        b.append(text(312, y0 + r * c + 20, row, 20, extra=' style="font-family:Consolas,Menlo,monospace" letter-spacing="3"'))
    b.append(text(200, 294, "1 = black, 0 = white"))
    return svg("A black and white picture and its bits", "A picture of a house made of 8 by 8 pixels, beside the bits that "
               "store it. Each black pixel is stored as 1 and each white pixel as 0.", b)


def scene(x, y):
    """Colour (r, g, b) of the sunset picture at a point, x and y from 0 to 1."""
    if y > 0.72 - 0.22 * max(0, 1 - ((x - 0.25) / 0.45) ** 2):
        g = int(150 - 80 * y)
        return (30, g + 20, 60)
    if (x - 0.66) ** 2 + (y - 0.42) ** 2 < 0.19 ** 2:
        return (255, int(245 - 200 * (y - 0.23)), 70)
    t = y / 0.75
    return (int(40 + 215 * t), int(70 + 100 * t), int(200 - 100 * t))


def picture(x0, y0, size, n, colour=lambda rgb: rgb):
    """The scene drawn as n x n pixels. Neighbours of one colour are joined into one rectangle."""
    c, out = size / n, []
    for r in range(n):
        row = ["#%02x%02x%02x" % colour(scene((k + 0.5) / n, (r + 0.5) / n)) for k in range(n)]
        k = 0
        while k < n:
            j = k
            while j < n and row[j] == row[k]:
                j += 1
            out.append(f'<rect x="{x0 + k * c:.2f}" y="{y0 + r * c:.2f}" width="{(j - k) * c + 0.4:.2f}" '
                       f'height="{c + 0.4:.2f}" fill="{row[k]}"/>')
            k = j
    return "".join(out) + f'<rect x="{x0}" y="{y0}" width="{size}" height="{size}" fill="none" stroke="{LINE}"/>'


def one_bit(rgb):
    light = 0.3 * rgb[0] + 0.59 * rgb[1] + 0.11 * rgb[2]
    return (255, 255, 255) if light > 120 else (0, 0, 0)


def two_bit(rgb):
    palette = [(40, 80, 190), (230, 140, 110), (255, 220, 70), (30, 110, 60)]
    return min(palette, key=lambda p: sum((a - b) ** 2 for a, b in zip(p, rgb)))


def eight_bit(rgb):
    r, g, b = rgb  # 3 bits red, 3 bits green, 2 bits blue
    return (round(r / 255 * 7) * 255 // 7, round(g / 255 * 7) * 255 // 7, round(b / 255 * 3) * 85)


def three(title, desc, panels):
    """Three pictures in a row, shown across the full width of the lesson."""
    b = []
    for (label, n, colour), x in zip(panels, (8, 208, 408)):
        b += [text(x + 92, 27, label, 25, bold=True),
              '<g shape-rendering="crispEdges">' + picture(x, 40, 184, n, colour) + "</g>"]
    return svg(title, desc, b).replace('viewBox="0 0 400 300"', 'viewBox="0 0 600 232"').replace(
        'width="400" height="300" fill', 'width="600" height="232" fill')


if __name__ == "__main__":
    out = sys.argv[1]
    same = lambda rgb: rgb
    open(f"{out}/image-pixels-bits.svg", "w").write(binary())
    open(f"{out}/image-resolution.svg", "w").write(three("One picture at three resolutions",
        "A sunset picture shown at 8 by 8, 16 by 16 and 64 by 64 pixels. With more pixels the picture looks smoother "
        "and shows more detail.", [("8 × 8", 8, same), ("16 × 16", 16, same), ("64 × 64", 64, same)]))
    open(f"{out}/image-colour-depth.svg", "w").write(three("One picture at three colour depths",
        "A sunset picture shown with 1 bit, 2 bits and 8 bits for each colour. With 1 bit it is only black and white, "
        "with 2 bits it has 4 colours, and with 8 bits it can use 256 colours.",
        [("1 bit", 64, one_bit), ("2 bits", 64, two_bit), ("8 bits", 64, eight_bit)]))
