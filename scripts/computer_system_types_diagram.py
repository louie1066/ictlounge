"""Draws content/lessons/images/computer-systems-types-diagram-2.svg: hardware grouped by type (our own artwork and wording).
Reuses the small drawings in computer_hardware_diagram.py."""
from pathlib import Path
from computer_hardware_diagram import R, C, P, rep, keyboard, mouse, monitor, speakers, stick, cpu, graphics, ram, motherboard

def webcam():
    return P("M-10 26 L-30 50 H30 L10 26 Z", "#6b7280") + C(0, -6, 36, "#1f2933") + C(0, -6, 20, "#60a5fa") + C(0, -6, 9, "#111827") + C(24, -26, 3.5, "#22c55e", "none", 0)
def scanner():
    return (P("M-70 14 L-52 -44 H62 L70 14 Z", "#6b7280") + P("M-54 6 L-42 -34 H52 L56 6 Z", "#e0f2fe") + rep(3, lambda i: P(f"M-36 {-22 + i*10} H{40 - i*8}", s="#6b7280", sw=2.5))
            + R(-74, 14, 148, 30, "#1f2933", 5) + C(56, 29, 5, "#22c55e"))
def printer():
    return (R(-38, -54, 76, 46, "#ffffff", 1) + R(-70, -20, 140, 50, "#374151", 7) + C(54, -4, 5, "#22c55e") + R(-46, 14, 92, 9, "#111827", 2)
            + R(-38, 20, 76, 36, "#ffffff", 1) + rep(3, lambda i: P(f"M-28 {30 + i*8} H{26 - i*8}", s="#6b7280", sw=2.5)))
def optical():
    return (R(-72, -40, 144, 40, "#374151", 5) + R(-62, -30, 124, 7, "#111827", 2) + C(56, -10, 4, "#22c55e")
            + '<ellipse cx="0" cy="22" rx="58" ry="24" fill="#d1d5db" stroke="#1f2933" stroke-width="1.5"/><ellipse cx="0" cy="22" rx="36" ry="14" fill="#c4b5fd"/><ellipse cx="0" cy="22" rx="11" ry="5" fill="#ffffff" stroke="#1f2933"/>')
def headset():
    return (P("M-42 6 C-42 -62 42 -62 42 6", s="#374151", sw=9) + R(-54, 0, 24, 42, "#1f2933", 9) + R(30, 0, 24, 42, "#1f2933", 9)
            + P("M-42 40 Q-38 58 -8 54", s="#6b7280", sw=4) + R(-10, 47, 22, 13, "#dc2626", 6))
def tower():
    return (R(-34, -62, 68, 124, "#1f2933", 6) + R(-25, -52, 50, 11, "#6b7280") + R(-25, -36, 50, 11, "#6b7280") + C(0, 0, 8, "#60a5fa")
            + rep(4, lambda i: P(f"M-20 {24 + i*8} H20", s="#6b7280", sw=3)))

W, H = 1060, 770
# panel: x, y, height, title, fill, border, [(drawing, name, description lines)]   (colours match computer-systems-flow.svg)
PANELS = [
    (10, 10, 580, "INPUT", "#dbe7f7", "#2b5797", [
        (keyboard, "Keyboard", ["Types letters,", "numbers and symbols"]), (mouse, "Mouse", ["Moves the pointer", "and selects items"]),
        (webcam, "Webcam", ["Captures live video"]), (scanner, "Scanner", ["Copies paper pages", "into the computer"])]),
    (370, 10, 210, "PROCESSING", "#cde8c4", "#2e7d32", [
        (cpu, "CPU", ["Carries out the", "instructions"]), (graphics, "GPU", ["Creates the images", "for the screen"])]),
    (370, 280, 310, "MEMORY AND STORAGE", "#fde68a", "#b45309", [
        (ram, "RAM", ["Holds the data and", "programs in use now"]), (optical, "Optical disc drive", ["Reads CDs, DVDs", "and Blu-ray discs"]),
        (stick, "USB flash drive", ["Small storage you", "can carry with you"])]),
    (730, 10, 400, "OUTPUT", "#f8cda4", "#b45309", [
        (monitor, "Monitor", ["Shows text, pictures", "and video"]), (speakers, "Speakers", ["Play sound"]), (printer, "Printer", ["Puts text and", "pictures on paper"])]),
    (730, 426, 164, "INPUT AND OUTPUT", "#e9d5ff", "#6b21a8", [
        (headset, "Headset", ["Microphone: input", "Headphones: output"])]),
]
def arrow(x1, y1, x2, y2):
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    bx, by = x2 - dx*14, y2 - dy*14
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx}" y2="{by}" stroke="#1f2933" stroke-width="4"/>'
            f'<path d="M{x2} {y2} L{bx - dy*9} {by - dx*9} L{bx + dy*9} {by + dx*9} Z" fill="#1f2933"/>')

if __name__ == "__main__":
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Verdana, Arial, sans-serif" font-size="17" fill="#111827">',
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    for x, y, h, title, fill, border, items in PANELS:
        out.append(R(x, y, 320, h, fill, 12, border, 3))
        out.append(f'<text x="{x + 160}" y="{y + 33}" font-size="21" font-weight="bold" text-anchor="middle">{title}</text>')
        row = (h - 46) / len(items)
        for i, (draw, name, lines) in enumerate(items):
            cy = y + 44 + row * (i + .5)
            out.append(f'<g transform="translate({x + 54} {cy:.0f}) scale(.6)">{draw()}</g>')
            top = cy - (len(lines) * 22 + 2) / 2 + 5
            out.append(f'<text x="{x + 108}" y="{top:.0f}" font-size="18" font-weight="bold">{name}</text>')
            out += [f'<text x="{x + 108}" y="{top + 23 + j*22:.0f}">{t}</text>' for j, t in enumerate(lines)]
    # Bottom panel: parts that do not input, process, store or output anything. They hold and connect the other parts.
    out.append(R(10, 606, 1040, 154, "#e5e7eb", 12, "#4b5563", 3))
    out.append('<text x="530" y="639" font-size="21" font-weight="bold" text-anchor="middle">HOLDS AND CONNECTS THE PARTS</text>')
    for x, draw, name, line in ((90, tower, "System case", ("Holds the parts inside", "and protects them")), (590, motherboard, "Motherboard", ("The main circuit board. It", "connects all the parts together"))):
        out.append(f'<g transform="translate({x} 698) scale(.72)">{draw()}</g><text x="{x + 66}" y="680" font-size="18" font-weight="bold">{name}</text>')
        out += [f'<text x="{x + 66}" y="{703 + j*22}">{t}</text>' for j, t in enumerate(line)]
    out += [arrow(334, 115, 367, 115), arrow(694, 115, 727, 115), arrow(505, 224, 505, 276), arrow(555, 276, 555, 224), "</svg>"]
    Path(__file__).resolve().parent.parent.joinpath("content/lessons/images/computer-systems-types-diagram-2.svg").write_text("\n".join(out), encoding="utf-8")
