"""Draw the SVG diagrams for the Uses of Hexadecimal lesson. Usage: python3 uses_of_hexadecimal_svgs.py OUTDIR"""
import sys
out = sys.argv[1]
FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
BLUE, DARK, GREY, GREEN, ORANGE = "#1d4ed8", "#1f2937", "#4b5563", "#15803d", "#c2410c"


def svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n{body}</svg>\n')


# 1. MAC address structure: 3A-7C-11 (manufacturer code) and 0B-E4-95 (serial code). Made-up address. 4:3, text 17px+.
b = [f'<text x="200" y="32" text-anchor="middle" font-size="19" font-weight="bold" fill="{DARK}">The parts of a MAC address</text>',
     f'<text x="200" y="84" text-anchor="middle" font-size="28" font-weight="bold" font-family="Consolas,monospace">'
     f'<tspan fill="{BLUE}">3A-7C-11</tspan><tspan fill="{GREY}">-</tspan><tspan fill="{GREEN}">0B-E4-95</tspan></text>']
for (x1, x2, colour, fill, label, l1, l2) in [(52, 190, BLUE, "#dbeafe", "Manufacturer", "the company", "that made it"),
                                               (210, 348, GREEN, "#dcfce7", "Serial code", "different on", "every card")]:
    mid = (x1 + x2) // 2
    b.append(f'<path d="M{x1} 96 V106 H{x2} V96 M{mid} 106 V122" fill="none" stroke="{colour}" stroke-width="2.5"/>')
    b.append(f'<rect x="{mid - 74}" y="124" width="148" height="110" rx="8" fill="{fill}" stroke="{colour}" stroke-width="2.5"/>')
    b.append(f'<text x="{mid}" y="156" text-anchor="middle" font-size="18" font-weight="bold" fill="{colour}">{label}</text>')
    if label == "Manufacturer":
        b.append(f'<text x="{mid}" y="178" text-anchor="middle" font-size="18" font-weight="bold" fill="{colour}">code</text>')
        y = 200
    else:
        y = 186
    b.append(f'<text x="{mid}" y="{y}" text-anchor="middle" font-size="17" fill="{DARK}">{l1}</text>')
    b.append(f'<text x="{mid}" y="{y + 22}" text-anchor="middle" font-size="17" fill="{DARK}">{l2}</text>')
b.append(f'<text x="200" y="274" text-anchor="middle" font-size="18" fill="{DARK}">12 hex digits × 4 bits = 48 bits</text>')
open(f"{out}/mac-address-parts.svg", "w").write(svg(400, 300, "The parts of a MAC address",
    "The made-up MAC address 3A-7C-11-0B-E4-95 is split into two halves. The first half, 3A-7C-11, is the "
    "manufacturer code, which shows the company that made the network card. The second half, 0B-E4-95, is the "
    "serial code, which is different on every card. 12 hex digits × 4 bits = 48 bits.", "\n".join(b) + "\n"))

# 2. A colour code split into its red, green and blue parts: #E6782D = red 230, green 120, blue 45.
code = "E6782D"
parts = [("Red", code[0:2], "#fee2e2", "#b91c1c"), ("Green", code[2:4], "#dcfce7", GREEN), ("Blue", code[4:6], "#dbeafe", BLUE)]
b = [f'<text x="200" y="32" text-anchor="middle" font-size="19" font-weight="bold" fill="{DARK}">Colour code #{code}</text>']
for i, (name, hx, fill, stroke) in enumerate(parts):
    x0 = 15 + i * 130
    v = int(hx, 16)
    b.append(f'<rect x="{x0}" y="48" width="110" height="56" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
    b.append(f'<text x="{x0 + 55}" y="86" text-anchor="middle" font-size="28" font-weight="bold" '
             f'font-family="Consolas,monospace" fill="{DARK}">{hx}</text>')
    b.append(f'<text x="{x0 + 55}" y="130" text-anchor="middle" font-size="18" font-weight="bold" fill="{stroke}">{name}</text>')
    b.append(f'<text x="{x0 + 55}" y="154" text-anchor="middle" font-size="17" fill="{DARK}">{hx} = {v}</text>')
    b.append(f'<rect x="{x0 + 5}" y="166" width="100" height="14" fill="#f3f4f6" stroke="#9ca3af"/>')
    b.append(f'<rect x="{x0 + 5}" y="166" width="{round(100 * v / 255)}" height="14" fill="{stroke}"/>')
b.append(f'<rect x="15" y="198" width="370" height="54" rx="8" fill="#{code}" stroke="{DARK}" stroke-width="2"/>')
b.append(f'<text x="200" y="232" text-anchor="middle" font-size="18" font-weight="bold" fill="{DARK}">The colour shown</text>')
b.append(f'<text x="200" y="282" text-anchor="middle" font-size="17" fill="{GREY}">Bars: 00 = none, FF (255) = full</text>')
open(f"{out}/hex-colour-code-parts.svg", "w").write(svg(400, 300, "How the colour code #E6782D is made",
    "The colour code #E6782D is split into three pairs of hex digits. E6 is the amount of red, which is 230. "
    "78 is the amount of green, which is 120. 2D is the amount of blue, which is 45. Mixed together they make "
    "an orange-brown colour, shown in a box at the bottom.", "\n".join(b) + "\n"))

# 3. Colour chart: eight common colours and their codes.
chart = [("FF0000", "Red"), ("00FF00", "Green"), ("0000FF", "Blue"), ("FFFF00", "Yellow"),
         ("00FFFF", "Cyan"), ("FF00FF", "Magenta"), ("000000", "Black"), ("FFFFFF", "White")]
b = []
for i, (hx, name) in enumerate(chart):
    col, row = i % 4, i // 4
    x0, y0 = 10 + col * 97, 16 + row * 142
    b.append(f'<rect x="{x0}" y="{y0}" width="88" height="58" rx="6" fill="#{hx}" stroke="{DARK}" stroke-width="1.5"/>')
    b.append(f'<text x="{x0 + 44}" y="{y0 + 84}" text-anchor="middle" font-size="17" font-weight="bold" '
             f'font-family="Consolas,monospace" fill="{DARK}">#{hx}</text>')
    b.append(f'<text x="{x0 + 44}" y="{y0 + 108}" text-anchor="middle" font-size="17" fill="{GREY}">{name}</text>')
open(f"{out}/hex-colour-chart.svg", "w").write(svg(400, 300, "Eight colours and their hex colour codes",
    "Red is #FF0000, green is #00FF00, blue is #0000FF, yellow is #FFFF00, cyan is #00FFFF, magenta is #FF00FF, "
    "black is #000000 and white is #FFFFFF.", "\n".join(b) + "\n"))
print("written: mac-address-parts.svg, hex-colour-code-parts.svg, hex-colour-chart.svg")
