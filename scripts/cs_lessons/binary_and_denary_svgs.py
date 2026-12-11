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
