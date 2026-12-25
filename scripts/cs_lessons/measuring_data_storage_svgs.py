"""Draw the SVG diagrams for the Measuring Data Storage lesson. Usage: python3 measuring_data_storage_svgs.py OUTDIR"""
import sys

FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
BLUE, DARK, GREEN, PURPLE = "#1d4ed8", "#1f2937", "#15803d", "#7e22ce"


def svg(title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="400" height="300" fill="#ffffff"/>\n' + "\n".join(body) + "\n</svg>\n")


def text(x, y, s, size=18, fill=DARK, bold=False, extra=""):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{fill}"'
            f'{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}{extra}>{s}</text>')


def byte():
    bits, x0, c, y = "01101011", 14, 46.5, 118
    b = [text(200, 44, "1 byte = 8 bits", 21, BLUE, True),
         f'<path d="M{x0} 74 V62 H{x0 + 8 * c} V74" fill="none" stroke="{BLUE}" stroke-width="3"/>']
    for i, bit in enumerate(bits):
        fill = "#dbeafe" if i < 4 else "#dcfce7"
        b += [f'<rect x="{x0 + i * c}" y="{y - 30}" width="{c}" height="58" fill="{fill}" stroke="{DARK}" stroke-width="2"/>',
              text(x0 + (i + 0.5) * c, y + 9, bit, 26, bold=True)]
    for k, colour in ((0, BLUE), (1, GREEN)):
        a = x0 + 4 * k * c
        b += [f'<path d="M{a + 4} 160 V172 H{a + 4 * c - 4} V160" fill="none" stroke="{colour}" stroke-width="3"/>',
              text(a + 2 * c, 198, "1 nibble", 20, colour, True), text(a + 2 * c, 222, "4 bits", 18)]
    b.append(text(200, 268, "Each box holds 1 bit: a 0 or a 1", 18))
    return svg("One byte made of two nibbles", "Eight boxes in a row hold the bits 0, 1, 1, 0, 1, 0, 1 and 1. "
               "Together they are one byte. The first four are one nibble and the last four are another nibble.", b)


def ladder():
    units = ["EiB", "PiB", "TiB", "GiB", "MiB", "KiB", "byte", "bit"]
    b, pitch, h, x = [], 36.5, 24, 200
    for i, u in enumerate(units):
        y = 8 + i * pitch
        b += [f'<rect x="{x - 48}" y="{y:.1f}" width="96" height="{h}" rx="5" fill="#dbeafe" stroke="{BLUE}" stroke-width="2"/>',
              text(x, round(y + 18.5, 1), u, 18, bold=True)]
        if i < 7:
            m, n = y + h + (pitch - h) / 2, "8" if i == 6 else "1,024"
            b += [text(112, round(m + 6, 1), n, 17, GREEN), text(288, round(m + 6, 1), n, 17, PURPLE)]
    for px, colour, tip, tail, label in ((56, GREEN, 10, 288, "Bigger unit: divide"), (344, PURPLE, 288, 10, "Smaller unit: multiply")):
        s = 12 if tip < tail else -12
        b += [f'<path d="M{px} {tail} V{tip + s}" stroke="{colour}" stroke-width="5"/>',
              f'<path d="M{px - 10} {tip + s * 1.3:.1f} L{px} {tip} L{px + 10} {tip + s * 1.3:.1f} Z" fill="{colour}"/>']
        tx, turn = (30, -90) if px < 200 else (370, 90)
        b.append(text(0, 6, label, 19, colour, True, f' transform="translate({tx} 149) rotate({turn})"'))
    return svg("Changing between storage units", "A ladder of units from bit at the bottom, then byte, KiB, MiB, GiB, TiB, PiB "
               "and EiB at the top. Going up to a bigger unit, divide. Going down to a smaller unit, multiply. "
               "The step between bit and byte is 8. Every other step is 1,024.", b)


if __name__ == "__main__":
    out = sys.argv[1]
    open(f"{out}/storage-byte-nibbles.svg", "w").write(byte())
    open(f"{out}/storage-unit-ladder.svg", "w").write(ladder())
