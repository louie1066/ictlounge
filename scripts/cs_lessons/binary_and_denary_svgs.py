"""Draw the three SVG diagrams for the Binary and Denary lesson."""
import sys
out = sys.argv[1]
FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
BLUE, DARK, GREY, YEL, GREEN = "#1d4ed8", "#1f2937", "#9ca3af", "#facc15", "#15803d"

def svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n{body}</svg>\n')

# 1. Eight switches (bulbs): on = 1, off = 0
bits = "10110010"
b = []
for i, bit in enumerate(bits):
    x = 55 + i * 80
    on = bit == "1"
    if on:
        b.append(f'<circle cx="{x}" cy="70" r="34" fill="{YEL}" opacity="0.35"/>')
    b.append(f'<circle cx="{x}" cy="70" r="24" fill="{YEL if on else "#e5e7eb"}" stroke="{DARK}" stroke-width="2"/>')
    b.append(f'<rect x="{x-11}" y="92" width="22" height="16" rx="3" fill="{GREY}" stroke="{DARK}" stroke-width="2"/>')
    b.append(f'<text x="{x}" y="136" text-anchor="middle" font-size="15" fill="{DARK}">{"ON" if on else "OFF"}</text>')
    b.append(f'<text x="{x}" y="180" text-anchor="middle" font-size="34" font-weight="bold" fill="{BLUE if on else DARK}">{bit}</text>')
b.append(f'<text x="340" y="212" text-anchor="middle" font-size="15" fill="{DARK}">Each switch is one bit: ON is stored as 1, OFF is stored as 0</text>')
open(f"{out}/binary-switches.svg", "w").write(svg(680, 225, "Eight switches stored as binary",
    "Eight light bulbs in a row. Bulbs that are on are shown as 1 and bulbs that are off are shown as 0, giving the binary number 10110010.", "\n".join(b) + "\n"))

# 2. Binary to denary: 10110100 = 128 + 32 + 16 + 4 = 180
bits = "10110100"
heads = [128, 64, 32, 16, 8, 4, 2, 1]
b = [f'<text x="340" y="26" text-anchor="middle" font-size="16" font-weight="bold" fill="{DARK}">Binary 10110100 into denary</text>']
for i, (h, bit) in enumerate(zip(heads, bits)):
    x = 30 + i * 78
    on = bit == "1"
    b.append(f'<rect x="{x}" y="44" width="72" height="34" fill="#dbeafe" stroke="{BLUE}" stroke-width="2"/>')
    b.append(f'<text x="{x+36}" y="67" text-anchor="middle" font-size="17" font-weight="bold" fill="{DARK}">{h}</text>')
    b.append(f'<rect x="{x}" y="78" width="72" height="40" fill="{"#dcfce7" if on else "#ffffff"}" stroke="{BLUE}" stroke-width="2"/>')
    b.append(f'<text x="{x+36}" y="106" text-anchor="middle" font-size="22" fill="{GREEN if on else GREY}" font-weight="bold">{bit}</text>')
    if on:
        b.append(f'<line x1="{x+36}" y1="122" x2="{x+36}" y2="146" stroke="{GREEN}" stroke-width="2.5" marker-end="url(#a)"/>')
        b.append(f'<text x="{x+36}" y="170" text-anchor="middle" font-size="18" font-weight="bold" fill="{GREEN}">{h}</text>')
b.insert(0, f'<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{GREEN}"/></marker></defs>')
b.append(f'<text x="340" y="212" text-anchor="middle" font-size="20" font-weight="bold" fill="{DARK}">128 + 32 + 16 + 4 = 180</text>')
open(f"{out}/binary-to-denary-example.svg", "w").write(svg(680, 230, "Converting binary 10110100 into denary",
    "The binary number 10110100 is written under the column headings 128, 64, 32, 16, 8, 4, 2 and 1. The columns with a 1 are 128, 32, 16 and 4. Adding them gives 180.", "\n".join(b) + "\n"))

# 3. Denary to binary by dividing by 2: 156
rows = []
n = 156
while n > 0:
    rows.append((n, n // 2, n % 2)); n //= 2
b = [f'<text x="20" y="28" font-size="16" font-weight="bold" fill="{DARK}">Divide 156 by 2 again and again</text>']
y = 60
for (num, q, r) in rows:
    b.append(f'<text x="30" y="{y}" font-size="17" fill="{DARK}">{num} ÷ 2 = {q}</text>')
    b.append(f'<text x="230" y="{y}" font-size="17" fill="{DARK}">remainder</text>')
    b.append(f'<rect x="330" y="{y-21}" width="34" height="28" fill="#dcfce7" stroke="{GREEN}" stroke-width="2"/>')
    b.append(f'<text x="347" y="{y}" text-anchor="middle" font-size="18" font-weight="bold" fill="{GREEN}">{r}</text>')
    y += 34
top, bot = 46, y - 40
b.append(f'<defs><marker id="u" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{BLUE}"/></marker></defs>')
b.append(f'<line x1="395" y1="{bot}" x2="395" y2="{top}" stroke="{BLUE}" stroke-width="4" marker-end="url(#u)"/>')
b.append(f'<text x="420" y="{(top+bot)//2-30}" font-size="16" fill="{DARK}">Read the remainders</text>')
b.append(f'<text x="420" y="{(top+bot)//2-8}" font-size="16" fill="{DARK}">from the bottom</text>')
b.append(f'<text x="420" y="{(top+bot)//2+14}" font-size="16" fill="{DARK}">to the top:</text>')
b.append(f'<text x="420" y="{(top+bot)//2+52}" font-size="26" font-weight="bold" fill="{BLUE}">10011100</text>')
h = y + 10
open(f"{out}/denary-to-binary-division.svg", "w").write(svg(680, h, "Converting denary 156 into binary by dividing by 2",
    "156 is divided by 2 until the answer is 0. The remainders are 0, 0, 1, 1, 1, 0, 0 and 1. Reading them from the bottom to the top gives the binary number 10011100.", "\n".join(b) + "\n"))
print(rows)

# 4. Column values doubling in base 2: 1, 2, 4 ... 128
sup = lambda base, n: f'{base}<tspan dy="-7" font-size="12">{n}</tspan><tspan dy="7"></tspan>'
b = [f'<defs><marker id="d" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{BLUE}"/></marker></defs>',
     f'<text x="340" y="24" text-anchor="middle" font-size="16" font-weight="bold" fill="{DARK}">Each column is double the column on its right</text>']
for i in range(8):
    n = 7 - i
    x = 24 + i * 80
    cx = x + 36
    b.append(f'<rect x="{x}" y="86" width="72" height="50" fill="#dbeafe" stroke="{BLUE}" stroke-width="2"/>')
    b.append(f'<text x="{cx}" y="119" text-anchor="middle" font-size="22" font-weight="bold" fill="{DARK}">{2 ** n}</text>')
    b.append(f'<text x="{cx}" y="164" text-anchor="middle" font-size="16" fill="{DARK}">{sup(2, n)}</text>')
    if i < 7:
        cxl = cx + 80
        # arrow from this column (right) to the one on its left is drawn in the next loop step
for i in range(1, 8):
    cx_right = 24 + i * 80 + 36
    cx_left = cx_right - 80
    b.append(f'<path d="M{cx_right - 8},80 Q{(cx_right + cx_left) / 2},44 {cx_left + 8},80" fill="none" stroke="{BLUE}" stroke-width="2.5" marker-end="url(#d)"/>')
    b.append(f'<text x="{(cx_right + cx_left) / 2}" y="52" text-anchor="middle" font-size="14" font-weight="bold" fill="{BLUE}">×2</text>')
b.append(f'<text x="{24 + 7 * 80 + 36}" y="190" text-anchor="middle" font-size="14" fill="{GREY if False else DARK}">units</text>')
b.append(f'<text x="340" y="214" text-anchor="middle" font-size="15" fill="{DARK}">1 × 2 = 2, 2 × 2 = 4, 4 × 2 = 8 ... and so on up to 128</text>')
open(f"{out}/binary-columns-doubling.svg", "w").write(svg(680, 230, "Binary column values doubling",
    "Eight binary columns with the values 128, 64, 32, 16, 8, 4, 2 and 1, written as the powers 2 to the 7 down to 2 to the 0. "
    "Arrows labelled times 2 show that each column is double the column on its right.", "\n".join(b) + "\n"))

# 5. One bit: a single switch that is off (0) or on (1)
b = [f'<text x="340" y="26" text-anchor="middle" font-size="16" font-weight="bold" fill="{DARK}">One bit is one switch: it is either off or on</text>']
for cx, on in ((170, False), (510, True)):
    if on:
        b.append(f'<circle cx="{cx}" cy="100" r="52" fill="{YEL}" opacity="0.35"/>')
    b.append(f'<circle cx="{cx}" cy="100" r="38" fill="{YEL if on else "#e5e7eb"}" stroke="{DARK}" stroke-width="2.5"/>')
    b.append(f'<rect x="{cx-17}" y="134" width="34" height="22" rx="4" fill="{GREY}" stroke="{DARK}" stroke-width="2.5"/>')
    b.append(f'<text x="{cx}" y="186" text-anchor="middle" font-size="18" fill="{DARK}">{"ON" if on else "OFF"}</text>')
    b.append(f'<text x="{cx}" y="236" text-anchor="middle" font-size="48" font-weight="bold" fill="{BLUE if on else DARK}">{1 if on else 0}</text>')
b.append(f'<text x="340" y="112" text-anchor="middle" font-size="15" fill="{DARK}">stored as</text>')
b.append(f'<text x="340" y="268" text-anchor="middle" font-size="15" fill="{DARK}">1 bit can only ever be a 0 or a 1</text>')
open(f"{out}/binary-one-bit.svg", "w").write(svg(680, 285, "One bit: a switch that is off or on",
    "Two light bulbs side by side. The bulb that is off is stored as the bit 0. The bulb that is on is stored as the bit 1. A single bit can only be 0 or 1.", "\n".join(b) + "\n"))
