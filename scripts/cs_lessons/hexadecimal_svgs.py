"""Draw the three SVG diagrams for the Hexadecimal lesson. Usage: python3 hexadecimal_svgs.py OUTDIR"""
import sys
out = sys.argv[1]
FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
BLUE, DARK, GREY, GREEN, ORANGE = "#1d4ed8", "#1f2937", "#6b7280", "#15803d", "#c2410c"
GROUP_FILLS = ["#dbeafe", "#dcfce7", "#fef3c7", "#fce7f3"]


def svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n{body}</svg>\n')


def arrow(mid, colour):
    return (f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{colour}"/></marker></defs>')


# 1. Binary into hex: 1011010011100 (13 bits) -> 0001 0110 1001 1100 -> 169C
raw = "1011010011100"
bits = raw.zfill(16)
b = [arrow("g", DARK),
     f'<text x="340" y="26" text-anchor="middle" font-size="16" font-weight="bold" fill="{DARK}">Binary 1011010011100 into hexadecimal</text>',
     f'<text x="340" y="52" text-anchor="middle" font-size="14" fill="{GREY}">13 bits: add three 0s on the left to make four groups of 4 bits</text>']
for g in range(4):
    x0 = 24 + g * 162
    nib = bits[g * 4:g * 4 + 4]
    b.append(f'<rect x="{x0}" y="66" width="148" height="44" rx="6" fill="{GROUP_FILLS[g]}" stroke="{BLUE}" stroke-width="2"/>')
    for i, bit in enumerate(nib):
        added = g == 0 and i < 3
        b.append(f'<text x="{x0 + 22 + i * 35}" y="97" text-anchor="middle" font-size="22" font-weight="bold" '
                 f'fill="{ORANGE if added else DARK}">{bit}</text>')
    b.append(f'<line x1="{x0 + 74}" y1="114" x2="{x0 + 74}" y2="140" stroke="{DARK}" stroke-width="2.5" marker-end="url(#g)"/>')
    hx = format(int(nib, 2), "X")
    b.append(f'<rect x="{x0 + 46}" y="148" width="56" height="48" rx="6" fill="#ffffff" stroke="{GREEN}" stroke-width="2.5"/>')
    b.append(f'<text x="{x0 + 74}" y="182" text-anchor="middle" font-size="28" font-weight="bold" fill="{GREEN}">{hx}</text>')
b.append(f'<text x="340" y="230" text-anchor="middle" font-size="20" font-weight="bold" fill="{DARK}">1011010011100 in binary = 169C in hexadecimal</text>')
b.append(f'<text x="340" y="254" text-anchor="middle" font-size="13" fill="{ORANGE}">The orange 0s were added on the left. They do not change the value.</text>')
open(f"{out}/binary-to-hex-example.svg", "w").write(svg(680, 270, "Converting binary 1011010011100 into hexadecimal",
    "The 13-bit binary number 1011010011100 has three 0s added on the left and is split into four groups of four bits: "
    "0001, 0110, 1001 and 1100. Each group becomes one hex digit: 1, 6, 9 and C. The answer is 169C.", "\n".join(b) + "\n"))

# 2. Hex into denary: 2C4A = 8192 + 3072 + 64 + 10 = 11338
hx = "2C4A"
heads = [4096, 256, 16, 1]
vals = {"A": 10, "B": 11, "C": 12, "D": 13, "E": 14, "F": 15}
b = [f'<text x="340" y="26" text-anchor="middle" font-size="16" font-weight="bold" fill="{DARK}">Hexadecimal 2C4A into denary</text>']
for i, (h, d) in enumerate(zip(heads, hx)):
    x = 32 + i * 158
    v = int(d, 16)
    b.append(f'<rect x="{x}" y="44" width="146" height="36" fill="#dbeafe" stroke="{BLUE}" stroke-width="2"/>')
    b.append(f'<text x="{x + 73}" y="68" text-anchor="middle" font-size="17" font-weight="bold" fill="{DARK}">{h}</text>')
    b.append(f'<rect x="{x}" y="80" width="146" height="44" fill="#ffffff" stroke="{BLUE}" stroke-width="2"/>')
    b.append(f'<text x="{x + 73}" y="111" text-anchor="middle" font-size="26" font-weight="bold" fill="{BLUE}">{d}</text>')
    if d in vals:
        b.append(f'<text x="{x + 73}" y="146" text-anchor="middle" font-size="14" fill="{ORANGE}">{d} = {v}</text>')
    b.append(f'<text x="{x + 73}" y="176" text-anchor="middle" font-size="16" fill="{DARK}">{v} × {h}</text>')
    b.append(f'<text x="{x + 73}" y="202" text-anchor="middle" font-size="19" font-weight="bold" fill="{GREEN}">= {v * h}</text>')
b.append(f'<text x="340" y="244" text-anchor="middle" font-size="20" font-weight="bold" fill="{DARK}">8192 + 3072 + 64 + 10 = 11338</text>')
open(f"{out}/hex-to-denary-example.svg", "w").write(svg(680, 262, "Converting hexadecimal 2C4A into denary",
    "The hex number 2C4A is written under the column headings 4096, 256, 16 and 1. C is 12 and A is 10. "
    "2 × 4096 = 8192, 12 × 256 = 3072, 4 × 16 = 64 and 10 × 1 = 10. Adding them gives 11338.", "\n".join(b) + "\n"))

# 3. Denary into hex by dividing by 16: 3000 -> BB8
rows, n = [], 3000
while n > 0:
    rows.append((n, n // 16, n % 16)); n //= 16
b = [f'<text x="20" y="28" font-size="16" font-weight="bold" fill="{DARK}">Divide 3000 by 16 again and again</text>']
y = 66
for num, q, r in rows:
    b.append(f'<text x="30" y="{y}" font-size="18" fill="{DARK}">{num} ÷ 16 = {q}</text>')
    b.append(f'<text x="250" y="{y}" font-size="18" fill="{DARK}">remainder {r}</text>')
    hx = format(r, "X")
    b.append(f'<rect x="400" y="{y - 23}" width="40" height="32" fill="#dcfce7" stroke="{GREEN}" stroke-width="2"/>')
    b.append(f'<text x="420" y="{y}" text-anchor="middle" font-size="20" font-weight="bold" fill="{GREEN}">{hx}</text>')
    y += 44
top, bot = 50, y - 48
b.append(arrow("u", BLUE))
b.append(f'<line x1="470" y1="{bot}" x2="470" y2="{top}" stroke="{BLUE}" stroke-width="4" marker-end="url(#u)"/>')
b.append(f'<text x="492" y="62" font-size="15" fill="{DARK}">Change each remainder</text>')
b.append(f'<text x="492" y="82" font-size="15" fill="{DARK}">into a hex digit, then</text>')
b.append(f'<text x="492" y="102" font-size="15" fill="{DARK}">read from the bottom</text>')
b.append(f'<text x="492" y="122" font-size="15" fill="{DARK}">to the top:</text>')
b.append(f'<text x="492" y="164" font-size="30" font-weight="bold" fill="{BLUE}">BB8</text>')
open(f"{out}/denary-to-hex-division.svg", "w").write(svg(680, max(y, 190), "Converting denary 3000 into hexadecimal by dividing by 16",
    "3000 ÷ 16 = 187 remainder 8. 187 ÷ 16 = 11 remainder 11, which is B. 11 ÷ 16 = 0 remainder 11, which is B. "
    "Reading the remainders from the bottom to the top gives the hex number BB8.", "\n".join(b) + "\n"))
print(rows)
