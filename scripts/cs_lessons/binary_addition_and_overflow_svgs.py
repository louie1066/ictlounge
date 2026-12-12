"""Draw the two SVG diagrams for the Binary Addition and Overflow lesson.
Usage: python3 binary_addition_and_overflow_svgs.py OUTDIR"""
import sys
out = sys.argv[1]
FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
BLUE, DARK, GREY, GREEN, ORANGE, RED = "#1d4ed8", "#1f2937", "#4b5563", "#15803d", "#c2410c", "#b91c1c"
HEADS = [256, 128, 64, 32, 16, 8, 4, 2, 1]
X0, CW = 170, 54          # first (9th bit) column and column width
W, H = 680, 360


def svg(title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>\n{body}</svg>\n')


def cx(col):
    return X0 + col * CW + CW // 2


def addition(a, b, heading, note1, note2, overflow):
    """a + b laid out in columns: place values, the two numbers, the carry row and the answer.
    With overflow the 9th column shows the carried 1 that has no room in the 8-bit register."""
    total = a + b
    abits, bbits = format(a, "08b"), format(b, "08b")
    carries, c = [0] * 8, 0          # carries[i] = carry out of bit i (0 = the 128 column) into the column on its left
    for i in range(7, -1, -1):
        t = int(abits[i]) + int(bbits[i]) + c
        c = t // 2
        carries[i] = c
    ans = format(total % 256, "08b")
    p = [f'<text x="{W // 2}" y="30" text-anchor="middle" font-size="20" font-weight="bold" fill="{DARK}">{heading}</text>']
    # place values (the 9th column only when there is overflow)
    for col, h in enumerate(HEADS):
        if col == 0 and not overflow:
            continue
        p.append(f'<text x="{cx(col)}" y="70" text-anchor="middle" font-size="17" font-weight="bold" '
                 f'fill="{RED if col == 0 else BLUE}">{h}</text>')
    # 8-bit register box around the answer row
    p.append(f'<rect x="{X0 + CW}" y="218" width="{8 * CW}" height="48" rx="6" fill="#f0fdf4" stroke="{GREEN}" stroke-width="2"/>')
    rows = [("First number", abits, 112, DARK), ("Second number", bbits, 152, DARK)]
    for label, bits, y, col_ in rows:
        p.append(f'<text x="20" y="{y}" font-size="17" fill="{GREY}">{label}</text>')
        for i, bit in enumerate(bits):
            p.append(f'<text x="{cx(i + 1)}" y="{y}" text-anchor="middle" font-size="24" font-weight="bold" fill="{col_}">{bit}</text>')
    p.append(f'<text x="{X0 + CW - 14}" y="152" text-anchor="middle" font-size="24" font-weight="bold" fill="{DARK}">+</text>')
    p.append(f'<text x="20" y="192" font-size="17" fill="{ORANGE}">Carry</text>')
    for i in range(8):                # carry into column i+1 comes from column i+2 (its right neighbour)
        if i < 7 and carries[i + 1]:
            p.append(f'<text x="{cx(i + 1)}" y="192" text-anchor="middle" font-size="19" font-weight="bold" fill="{ORANGE}">1</text>')
    if overflow:
        p.append(f'<text x="{cx(0)}" y="192" text-anchor="middle" font-size="19" font-weight="bold" fill="{RED}">1</text>')
        p.append(f'<rect x="{X0 + 3}" y="218" width="{CW - 6}" height="48" rx="6" fill="#fef2f2" stroke="{RED}" '
                 'stroke-width="2" stroke-dasharray="6 4"/>')
        p.append(f'<text x="{cx(0)}" y="252" text-anchor="middle" font-size="24" font-weight="bold" fill="{RED}">1</text>')
    p.append(f'<line x1="{X0 + CW - 28}" y1="204" x2="{X0 + 9 * CW}" y2="204" stroke="{DARK}" stroke-width="2"/>')
    p.append(f'<text x="20" y="252" font-size="17" fill="{GREEN}">Answer</text>')
    for i, bit in enumerate(ans):
        p.append(f'<text x="{cx(i + 1)}" y="252" text-anchor="middle" font-size="24" font-weight="bold" fill="{GREEN}">{bit}</text>')
    p.append(f'<text x="{W // 2}" y="304" text-anchor="middle" font-size="18" font-weight="bold" '
             f'fill="{RED if overflow else DARK}">{note1}</text>')
    p.append(f'<text x="{W // 2}" y="334" text-anchor="middle" font-size="17" fill="{GREY}">{note2}</text>')
    return "\n".join(p) + "\n"


open(f"{out}/binary-addition-example.svg", "w").write(svg(
    "Adding the binary numbers 10011010 and 00101101",
    "The two 8-bit numbers are written under the place values 128 to 1. Carries of 1 go into the 16, 32 and 64 "
    "columns. The answer is 11000111, which is 199 in denary: 154 + 45 = 199.",
    addition(154, 45, "10011010 + 00101101", "Answer: 11000111 (199 in denary)",
             "Check in denary: 154 + 45 = 199", False)))

open(f"{out}/binary-overflow-example.svg", "w").write(svg(
    "Adding 11011010 and 00101101 causes an overflow error",
    "The same addition as before, but the first number has a 1 in the 64 column. Carries go into the 16, 32, 64 "
    "and 128 columns, and the last carry needs a 9th bit (the 256 column) that the 8-bit register does not have. "
    "The register keeps only 00000111, which is 7, but 218 + 45 = 263.",
    addition(218, 45, "11011010 + 00101101", "Overflow: the 9th bit does not fit in the register",
             "The register keeps 00000111 = 7, but 218 + 45 = 263", True)))
print("written 2 diagrams to", out)
