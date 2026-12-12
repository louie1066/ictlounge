"""Draw the SVG diagrams for the Character Sets lesson. Usage: python3 character_sets_svgs.py OUTDIR"""
import sys
out = sys.argv[1]
FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
BLUE, DARK, GREY, GREEN, PURPLE = "#1d4ed8", "#1f2937", "#4b5563", "#15803d", "#7e22ce"


def svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n{body}</svg>\n')


# 1. From key press to binary: the word "Go!" -> character set codes -> binary. 4:3, text 17px+.
word = "Go!"
b = [f'<text x="200" y="30" text-anchor="middle" font-size="19" font-weight="bold" fill="{DARK}">How "{word}" is stored</text>',
     f'<text x="16" y="74" font-size="17" fill="{GREY}">Character</text>',
     f'<text x="16" y="160" font-size="17" fill="{GREY}">Code</text>',
     f'<text x="16" y="246" font-size="17" fill="{GREY}">Binary</text>']
for i, ch in enumerate(word):
    cx = 160 + i * 96
    code = ord(ch)
    bits = format(code, "08b")
    b.append(f'<rect x="{cx - 34}" y="46" width="68" height="44" rx="8" fill="#dbeafe" stroke="{BLUE}" stroke-width="2.5"/>')
    b.append(f'<text x="{cx}" y="78" text-anchor="middle" font-size="26" font-weight="bold" '
             f'font-family="Consolas,monospace" fill="{DARK}">{ch}</text>')
    b.append(f'<path d="M{cx} 94 V122" stroke="{GREY}" stroke-width="2.5"/>'
             f'<path d="M{cx - 6} 116 L{cx} 126 L{cx + 6} 116" fill="none" stroke="{GREY}" stroke-width="2.5"/>')
    b.append(f'<rect x="{cx - 34}" y="132" width="68" height="44" rx="8" fill="#f3e8ff" stroke="{PURPLE}" stroke-width="2.5"/>')
    b.append(f'<text x="{cx}" y="162" text-anchor="middle" font-size="22" font-weight="bold" fill="{DARK}">{code}</text>')
    b.append(f'<path d="M{cx} 180 V208" stroke="{GREY}" stroke-width="2.5"/>'
             f'<path d="M{cx - 6} 202 L{cx} 212 L{cx + 6} 202" fill="none" stroke="{GREY}" stroke-width="2.5"/>')
    b.append(f'<text x="{cx}" y="236" text-anchor="middle" font-size="17" font-weight="bold" '
             f'font-family="Consolas,monospace" fill="{GREEN}">{bits[:4]}</text>')
    b.append(f'<text x="{cx}" y="258" text-anchor="middle" font-size="17" font-weight="bold" '
             f'font-family="Consolas,monospace" fill="{GREEN}">{bits[4:]}</text>')
b.append(f'<text x="200" y="290" text-anchor="middle" font-size="17" fill="{GREY}">The character set gives each code</text>')
open(f"{out}/character-set-go.svg", "w").write(svg(400, 300, f'How the text "{word}" is stored',
    'The three characters G, o and ! are each looked up in the ASCII character set. G has the code 71, '
    'o has the code 111 and ! has the code 33. Each code is then stored as 8 bits: 0100 0111, 0110 1111 '
    'and 0010 0001.', "\n".join(b) + "\n"))

# 2. Capital and small letters are 32 apart: only the 32 column changes. G = 71, g = 103.
heads = [128, 64, 32, 16, 8, 4, 2, 1]
rows = [("G", 71), ("g", 103)]
b = [f'<text x="200" y="30" text-anchor="middle" font-size="19" font-weight="bold" fill="{DARK}">Capital and small letters</text>']
x0, cw = 46, 36
for j, h in enumerate(heads):
    x = x0 + j * cw
    fill = "#f3e8ff" if h == 32 else "#f3f4f6"
    b.append(f'<rect x="{x}" y="52" width="{cw}" height="36" fill="{fill}" stroke="#9ca3af"/>')
    b.append(f'<text x="{x + cw / 2}" y="76" text-anchor="middle" font-size="17" '
             f'font-weight="bold" fill="{PURPLE if h == 32 else DARK}">{h}</text>')
for i, (ch, code) in enumerate(rows):
    y = 88 + i * 48
    bits = format(code, "08b")
    b.append(f'<text x="10" y="{y + 32}" font-size="24" font-weight="bold" font-family="Consolas,monospace" fill="{DARK}">{ch}</text>')
    for j, bit in enumerate(bits):
        x = x0 + j * cw
        on = heads[j] == 32
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="48" fill="{"#f3e8ff" if on else "#ffffff"}" stroke="#9ca3af"/>')
        b.append(f'<text x="{x + cw / 2}" y="{y + 32}" text-anchor="middle" font-size="22" font-weight="bold" '
                 f'font-family="Consolas,monospace" fill="{PURPLE if on else DARK}">{bit}</text>')
    b.append(f'<text x="{x0 + 8 * cw + 6}" y="{y + 32}" font-size="18" fill="{DARK}">= {code}</text>')
b.append(f'<rect x="{x0 + 2 * cw}" y="52" width="{cw}" height="132" fill="none" stroke="{PURPLE}" stroke-width="3.5"/>')
b.append(f'<text x="200" y="222" text-anchor="middle" font-size="17" fill="{DARK}">Only the 32 column changes,</text>')
b.append(f'<text x="200" y="246" text-anchor="middle" font-size="17" fill="{DARK}">so g = G + 32</text>')
b.append(f'<text x="200" y="282" text-anchor="middle" font-size="17" fill="{GREY}">71 + 32 = 103</text>')
open(f"{out}/ascii-capital-small-g.svg", "w").write(svg(400, 300, "Capital G and small g in binary",
    'Capital A has the ASCII code 65, which is 0100 0001 in binary. Small a has the code 97, which is '
    '0110 0001. The two codes are the same except for the 32 column, which is 0 for A and 1 for a. '
    'So the code for a small letter is 32 more than the code for its capital: 71 + 32 = 103.', "\n".join(b) + "\n"))
