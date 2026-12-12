"""Draw the two SVG diagrams for the Two's Complement lesson.
Usage: python3 twos_complement_svgs.py OUTDIR   (lesson pictures live in content/lessons/images)"""
import sys
out = sys.argv[1]
FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
BLUE, DARK, GREY, GREEN, ORANGE, RED = "#1d4ed8", "#1f2937", "#4b5563", "#15803d", "#c2410c", "#b91c1c"
W, CW, X0 = 680, 56, 220


def svg(h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="{W}" height="{h}" fill="#ffffff"/>\n{body}</svg>\n')


def row(y, label, bits, fill, label_colour=GREY, colours=None):
    """A label on the left, then eight boxes with one bit in each."""
    p = [f'<text x="{X0 - 14}" y="{y + 32}" text-anchor="end" font-size="17" fill="{label_colour}">{label}</text>']
    for i, b in enumerate(bits):
        x = X0 + i * CW
        p.append(f'<rect x="{x}" y="{y}" width="{CW - 6}" height="48" rx="6" fill="{fill}" stroke="{BLUE}" stroke-width="2"/>')
        p.append(f'<text x="{x + 25}" y="{y + 34}" text-anchor="middle" font-size="24" font-weight="bold" '
                 f'fill="{(colours or {}).get(i, DARK)}">{b}</text>')
    return p


def heads(y, values, first_colour):
    return [f'<text x="{X0 + i * CW + 25}" y="{y}" text-anchor="middle" font-size="17" font-weight="bold" '
            f'fill="{first_colour if i == 0 else BLUE}">{v}</text>' for i, v in enumerate(values)]


# 1. The column headings: 128 becomes -128; 1101 0011 = -45
p = [f'<text x="{W // 2}" y="30" text-anchor="middle" font-size="20" font-weight="bold" fill="{DARK}">Only the left-most column changes</text>']
p.append(f'<text x="{X0 - 14}" y="74" text-anchor="end" font-size="17" fill="{GREY}">Normal binary</text>')
p += heads(74, [128, 64, 32, 16, 8, 4, 2, 1], BLUE)
p.append(f'<text x="{X0 - 14}" y="114" text-anchor="end" font-size="17" fill="{RED}">Two\'s complement</text>')
p += heads(114, ["−128", 64, 32, 16, 8, 4, 2, 1], RED)
p.append(f'<rect x="{X0 - 4}" y="88" width="{CW + 2}" height="36" rx="6" fill="none" stroke="{RED}" stroke-width="2"/>')
p += row(140, "1101 0011", "11010011", "#fef2f2", DARK, {0: RED})
for i, v in enumerate(["−128", "64", "", "16", "", "", "2", "1"]):
    if v:
        p.append(f'<text x="{X0 + i * CW + 25}" y="216" text-anchor="middle" font-size="16" fill="{GREY}">{v}</text>')
p.append(f'<text x="{W // 2}" y="258" text-anchor="middle" font-size="19" font-weight="bold" fill="{GREEN}">'
         f'−128 + 64 + 16 + 2 + 1 = −45</text>')
p.append(f'<text x="{W // 2}" y="288" text-anchor="middle" font-size="16" fill="{GREY}">The 1 in the −128 column makes the number negative.</text>')
open(f"{out}/twos-complement-columns.svg", "w").write(svg(
    306, "In two's complement the left-most column is worth −128",
    "Normal 8-bit binary has the column values 128, 64, 32, 16, 8, 4, 2 and 1. In two's complement only the first "
    "column changes, to −128. The number 1101 0011 has 1s in the −128, 64, 16, 2 and 1 columns, so it is "
    "−128 + 64 + 16 + 2 + 1 = −45.", "\n".join(p) + "\n"))

# 2. Invert, then add 1: +45 -> -45
p = [f'<text x="{W // 2}" y="30" text-anchor="middle" font-size="20" font-weight="bold" fill="{DARK}">Changing +45 into −45</text>']
p += heads(66, ["−128", 64, 32, 16, 8, 4, 2, 1], RED)
p += row(78, "1. Write +45", "00101101", "#eff6ff")
p += row(146, "2. Swap 0s and 1s", "11010010", "#fff7ed", ORANGE)
p.append(f'<text x="{X0 - 14}" y="228" text-anchor="end" font-size="17" fill="{GREY}">3. Add 1</text>')
p.append(f'<text x="{X0 + 7 * CW + 25}" y="228" text-anchor="middle" font-size="22" font-weight="bold" fill="{DARK}">+ 1</text>')
p.append(f'<line x1="{X0 - 4}" y1="244" x2="{X0 + 8 * CW - 2}" y2="244" stroke="{DARK}" stroke-width="2"/>')
p += row(256, "−45", "11010011", "#f0fdf4", GREEN, {7: GREEN})
p.append(f'<text x="{W // 2}" y="340" text-anchor="middle" font-size="17" fill="{GREY}">Check: −128 + 64 + 16 + 2 + 1 = −45</text>')
open(f"{out}/twos-complement-invert-add-one.svg", "w").write(svg(
    360, "Changing +45 into −45 with invert and add 1",
    "Step 1: +45 is 0010 1101. Step 2: invert every bit, swapping 0s and 1s, to get 1101 0010. Step 3: add 1 to get "
    "1101 0011, which is −45. Check: −128 + 64 + 16 + 2 + 1 = −45.", "\n".join(p) + "\n"))
print("written 2 diagrams to", out)
