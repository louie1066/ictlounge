"""Draw the two SVG diagrams for the Logical Binary Shifts lesson.
Usage: python3 logical_binary_shifts_svgs.py OUTDIR   (lesson pictures live in content/lessons/images)"""
import sys
out = sys.argv[1]
FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
BLUE, DARK, GREY, GREEN, ORANGE, RED = "#1d4ed8", "#1f2937", "#4b5563", "#15803d", "#c2410c", "#b91c1c"
HEADS = [128, 64, 32, 16, 8, 4, 2, 1]
W = 680
CW = 56


def svg(h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="{W}" height="{h}" fill="#ffffff"/>\n'
            f'<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{GREY}"/></marker></defs>\n{body}</svg>\n')


def register(x0, y, bits, fill, colours=None, label=None):
    """Eight boxes in a row with one bit in each. colours picks a text colour per bit (default dark)."""
    p = []
    if label:
        p.append(f'<text x="{x0 - 12}" y="{y + 32}" text-anchor="end" font-size="17" fill="{GREY}">{label}</text>')
    for i, b in enumerate(bits):
        x = x0 + i * CW
        p.append(f'<rect x="{x}" y="{y}" width="{CW - 6}" height="48" rx="6" fill="{fill}" stroke="{BLUE}" stroke-width="2"/>')
        p.append(f'<text x="{x + (CW - 6) // 2}" y="{y + 34}" text-anchor="middle" font-size="24" font-weight="bold" '
                 f'fill="{(colours or {}).get(i, DARK)}">{b}</text>')
    return p


# 1. 13 shifted one place left: 00001101 -> 00011010 (26)
X0 = 170
p = [f'<text x="{W // 2}" y="30" text-anchor="middle" font-size="20" font-weight="bold" fill="{DARK}">Shift 00001101 one place to the left</text>']
for i, h in enumerate(HEADS):
    p.append(f'<text x="{X0 + i * CW + 25}" y="66" text-anchor="middle" font-size="17" font-weight="bold" fill="{BLUE}">{h}</text>')
p.append(f'<text x="{X0 + 25}" y="148" text-anchor="middle" font-size="15" fill="{GREY}">MSB</text>')
p.append(f'<text x="{X0 + 7 * CW + 25}" y="148" text-anchor="middle" font-size="15" fill="{GREY}">LSB</text>')
p += register(X0, 78, "00001101", "#eff6ff", label="Before (13)")
for i in range(1, 8):    # each bit moves one box to the left
    x = X0 + i * CW + 25
    p.append(f'<line x1="{x}" y1="156" x2="{x - CW + 6}" y2="196" stroke="{GREY}" stroke-width="2" marker-end="url(#a)"/>')
p.append(f'<line x1="{X0 + 25}" y1="156" x2="{X0 - 22}" y2="196" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4"/>')
p.append(f'<text x="{X0 - 34}" y="180" text-anchor="end" font-size="17" fill="{RED}">0 is lost</text>')
p += register(X0, 206, "00011010", "#f0fdf4", colours={7: ORANGE}, label="After (26)")
p.append(f'<text x="{X0 + 7 * CW + 25}" y="284" text-anchor="middle" font-size="17" fill="{ORANGE}">new 0</text>')
p.append(f'<text x="{W // 2}" y="318" text-anchor="middle" font-size="18" font-weight="bold" fill="{GREEN}">13 × 2 = 26</text>')
open(f"{out}/shift-left-example.svg", "w").write(svg(
    336, "Shifting 00001101 one place to the left",
    "The bits of 00001101 (13) each move one place to the left. The left-most 0 drops out and is lost, and a new 0 "
    "fills the empty place on the right. The result is 00011010, which is 26: 13 × 2.", "\n".join(p) + "\n"))

# 2. 184 shifted four places right: 10111000 -> 00001011 (11); the bits 1000 drop off, and the 1 is a real loss
X0 = 60
p = [f'<text x="{W // 2}" y="30" text-anchor="middle" font-size="20" font-weight="bold" fill="{DARK}">Shift 10111000 four places to the right</text>']
for i, h in enumerate(HEADS):
    p.append(f'<text x="{X0 + i * CW + 25}" y="66" text-anchor="middle" font-size="17" font-weight="bold" fill="{BLUE}">{h}</text>')
p += register(X0, 78, "10111000", "#eff6ff", label="184")
p.append(f'<line x1="{X0 + 2 * CW}" y1="142" x2="{X0 + 6 * CW}" y2="142" stroke="{GREY}" stroke-width="2.5" marker-end="url(#a)"/>')
p.append(f'<text x="{X0 + 4 * CW}" y="168" text-anchor="middle" font-size="17" fill="{GREY}">4 places right</text>')
p += register(X0, 184, "00001011", "#f0fdf4", colours={0: ORANGE, 1: ORANGE, 2: ORANGE, 3: ORANGE}, label="11")
lx = X0 + 8 * CW + 14       # the four bits pushed out on the right
p.append(f'<rect x="{lx - 6}" y="178" width="{4 * 30 + 8}" height="60" rx="6" fill="#fef2f2" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>')
for i, b in enumerate("1000"):
    p.append(f'<text x="{lx + 12 + i * 30}" y="216" text-anchor="middle" font-size="22" font-weight="bold" '
             f'fill="{RED if b == "1" else GREY}">{b}</text>')
p.append(f'<text x="{lx + 58}" y="258" text-anchor="middle" font-size="16" fill="{RED}">pushed out</text>')
p.append(f'<text x="{X0 + 2 * CW}" y="262" text-anchor="middle" font-size="16" fill="{ORANGE}">four new 0s</text>')
p.append(f'<text x="{W // 2}" y="300" text-anchor="middle" font-size="18" font-weight="bold" fill="{RED}">A 1 was pushed out, so the answer is wrong</text>')
p.append(f'<text x="{W // 2}" y="328" text-anchor="middle" font-size="17" fill="{GREY}">184 ÷ 16 = 11.5, but the register holds 11</text>')
open(f"{out}/shift-right-lost-bit.svg", "w").write(svg(
    346, "Shifting 10111000 four places to the right loses a 1",
    "The bits of 10111000 (184) move four places to the right. Four new 0s fill the left. The four right-most bits, "
    "1000, are pushed out, and one of them is a 1. The register now holds 00001011, which is 11, but 184 ÷ 16 is 11.5, "
    "so the answer is wrong.", "\n".join(p) + "\n"))
print("written 2 diagrams to", out)
