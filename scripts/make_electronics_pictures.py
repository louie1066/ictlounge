#!/usr/bin/env python3
"""Pictures for Electronics Basic: the parts in the parts list (images/electronics-course/part-*.svg) and the section pictures (section-N-*.svg).
The part drawings are functions, so that lesson diagrams can use the same ones: import them from this file. Each is drawn round the point (0, 0).
Edit and re-run; never hand-edit the SVGs.   python3 scripts/make_electronics_pictures.py"""
import math

from section_pics_lib import AMBER, BLUE, GREEN, GREY, INK, LINE, RED, WHITE, Course, Pic

METAL, DARK, CHIP = "#94a3b8", "#1e293b", "#334155"
RED_W, BLACK_W = "#d62828", "#30343b"
LED = {"red": ("#ff6b61", "#b91c1c"), "yellow": ("#ffd43b", "#a16207"), "green": ("#4ade80", "#15803d")}
BAND = {"black": "#1d1d1d", "brown": "#7b4a21", "red": "#d62828", "orange": "#f07f13", "yellow": "#f2cf1d", "violet": "#8438c9", "gold": "#b8892b"}


def at(x, y, body, k=1, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})">{body}</g>'


def wire(d, col, w=5):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def rect(x, y, w, h, fill, rx=3, stroke=DARK, sw=2.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def circ(x, y, r, fill, stroke=DARK, sw=2.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def word(x, y, t, size=16, fill=INK, bold=True):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" fill="{fill}"{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""}>{t}</text>'


def battery():
    """Posts at (-15, -48) for + and (15, -48) for -."""
    return (rect(-22, -50, 14, 12, "#cbd5e1", 3) + f'<path d="M7 -38V-47l4 -4h8l4 4v9z" fill="#cbd5e1" stroke="{DARK}" stroke-width="2.5"/>'
            + rect(-32, -38, 64, 86, "#334155", 5) + rect(-32, -38, 64, 26, "#f59e0b", 5) + word(-15, -18, "+", 22) + word(15, -18, "−", 22) + word(0, 24, "9 V", 25, "#ffffff"))


def snap():
    return (wire("M-12 -6C-26 24 -38 18 -36 48", RED_W) + wire("M12 -6C18 26 30 18 26 48", BLACK_W) + wire("M-36 48V54", METAL, 3) + wire("M26 48V54", METAL, 3)
            + rect(-34, -30, 68, 26, DARK, 9) + circ(-16, -17, 8, "#cbd5e1") + circ(16, -17, 8, "#cbd5e1") + circ(-16, -17, 3, METAL, "none", 0) + circ(16, -17, 3, METAL, "none", 0))


def breadboard(cols=10, rows=4, gap=9):
    """A board with rails at the top and bottom. Hole (c, r): see hole()."""
    w, h = cols * gap + 10, (2 * rows + 6.4) * gap + 8
    out = rect(-w / 2, -h / 2, w, h, "#f8fafc", 5)
    for side in (-1, 1):
        for k, col in ((0, RED_W), (1, "#1f6fd6")):
            y = side * (h / 2 - 5 - gap * .45 - (k if side < 0 else 1 - k) * gap * .95)
            out += "".join(f'<circle cx="{(c - (cols - 1) / 2) * gap:.1f}" cy="{y:.1f}" r="{gap * .2:.1f}" fill="#475569"/>' for c in range(cols))
        edge = side * (h / 2 - 3.2)
        out += wire(f"M{-w / 2 + 6} {edge:.1f}H{w / 2 - 6}", RED_W if side < 0 else "#1f6fd6", 1.5)
    out += f'<path d="M{-w / 2 + 2} 0H{w / 2 - 2}" stroke="#cbd5e1" stroke-width="{gap * .55:.1f}"/>'
    for side in (-1, 1):
        out += "".join(f'<circle cx="{(c - (cols - 1) / 2) * gap:.1f}" cy="{side * (gap * .85 + r * gap):.1f}" r="{gap * .2:.1f}" fill="#475569"/>' for c in range(cols) for r in range(rows))
    return out


def jumpers():
    out = ""
    for k, col in enumerate((RED_W, "#1f6fd6", "#1a8a3a")):
        y = -26 + k * 26
        d = f"M-34 {y + 8}C-14 {y - 22} 14 {y + 30} 34 {y}"
        out += wire(f"M-34 {y + 8}l-15 9", METAL, 3) + wire(f"M34 {y}l16 -8", METAL, 3) + wire(d, col, 5) + wire(f"M-34 {y + 8}l-7 4", DARK, 8) + wire(f"M34 {y}l8 -4", DARK, 8)
    return out


def croc_lead():
    clip = lambda col: (f'<path d="M0 -3L26 -11L30 -5L10 1Z" fill="#cbd5e1" stroke="{DARK}" stroke-width="2"/><path d="M0 3L26 11L30 5L10 1Z" fill="#cbd5e1" stroke="{DARK}" stroke-width="2"/>'
                        f'<path d="M14 -5l3 4l3 -6l3 4M14 6l3 -4l3 6l3 -4" fill="none" stroke="{DARK}" stroke-width="1.5"/>' + f'<path d="M-20 -8H4V8H-20Q-26 0 -20 -8Z" fill="{col}" stroke="{DARK}" stroke-width="2.5"/>')
    return wire("M-14 -28C-60 -20 -10 6 -2 2S40 10 10 30", RED_W) + at(8, -30, clip(RED_W)) + at(-2, 32, clip(RED_W), 1, 180)


def meter(show="9.0", unit="V"):
    """Leads start at (-14, 58) for black and (14, 58) for red."""
    dial = "".join(wire(f"M{21 * math.cos(a):.1f} {24 + 21 * math.sin(a):.1f}L{25 * math.cos(a):.1f} {24 + 25 * math.sin(a):.1f}", DARK, 2) for a in [math.radians(x) for x in range(-210, 31, 40)])
    return (rect(-38, -56, 76, 114, "#facc15", 9) + rect(-30, -47, 60, 32, "#d9f99d", 4) + f'<text x="25" y="-25" font-size="{19 if len(show) < 4 else 16}" text-anchor="end" font-weight="700" fill="{INK}" font-family="Consolas, \'DejaVu Sans Mono\', monospace">{show}<tspan font-size="14"> {unit}</tspan></text>'
            + dial + circ(0, 24, 16, DARK) + wire("M0 24L-8 13", "#ffffff", 4) + circ(-14, 50, 4, BLACK_W, DARK, 1) + circ(14, 50, 4, RED_W, DARK, 1))


def buzzer():
    """Legs end at (-12, 44) for + and (12, 44) for -."""
    return (wire("M-12 18V44", METAL, 4) + wire("M12 18V34", METAL, 4) + f'<path d="M-34 -18V16C-34 32 34 32 34 16V-18Z" fill="{CHIP}" stroke="{DARK}" stroke-width="2.5"/>'
            + f'<ellipse cx="0" cy="-18" rx="34" ry="14" fill="#475569" stroke="{DARK}" stroke-width="2.5"/><ellipse cx="0" cy="-18" rx="7" ry="3.5" fill="{DARK}"/>' + word(-20, 14, "+", 22, "#ffffff"))


def push_button():
    legs = "".join(wire(f"M{x} {y}h{s * 12}", METAL, 5) for x, s in ((-26, -1), (26, 1)) for y in (-14, 14))
    return legs + rect(-28, -28, 56, 56, "#475569", 6) + "".join(circ(x, y, 3, "#94a3b8", "none", 0) for x in (-21, 21) for y in (-21, 21)) + circ(0, 0, 16, "#ef4444")


def slide_switch():
    return "".join(wire(f"M{x} 12V42", METAL, 5) for x in (-20, 0, 20)) + rect(-36, -14, 72, 28, "#cbd5e1", 4) + rect(-22, -7, 44, 10, DARK, 2) + rect(-21, -28, 20, 26, "#475569", 3)


def led(colour="red", glow=0):
    """Long leg (+) ends at (-8, 46), short leg (-) at (8, 34)."""
    fill, edge = LED[colour]
    halo = f'<circle cx="0" cy="-22" r="44" fill="{fill}" opacity="{.3 * glow:.2f}"/><circle cx="0" cy="-22" r="32" fill="{fill}" opacity="{.45 * glow:.2f}"/>' if glow else ""
    rays = "".join(wire(f"M{30 * math.cos(a):.1f} {-24 + 30 * math.sin(a):.1f}L{42 * math.cos(a):.1f} {-24 + 42 * math.sin(a):.1f}", edge, 3) for a in [math.radians(x) for x in (-150, -120, -90, -60, -30)]) if glow > .8 else ""
    return (halo + rays + wire("M-8 2V46", METAL, 4) + wire("M8 2V34", METAL, 4) + f'<path d="M-17 -2V-26A17 17 0 0 1 17 -26V-2Z" fill="{fill}" stroke="{edge}" stroke-width="2.5"/>'
            + rect(-20, -6, 40, 9, fill, 3, edge) + '<path d="M-9 -12V-26A9 9 0 0 1 -3 -35" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round" opacity=".75"/>')


def resistor(bands=("yellow", "violet", "brown"), leg=50):
    """Legs end at (-leg, 0) and (leg, 0)."""
    out = wire(f"M{-leg} 0H{leg}", METAL, 4) + f'<path d="M-30 -9Q-30 -13 -25 -13H-20Q-16 -13 -14 -10H14Q16 -13 20 -13H25Q30 -13 30 -9V9Q30 13 25 13H20Q16 13 14 10H-14Q-16 13 -20 13H-25Q-30 13 -30 9Z" fill="#e8cfa0" stroke="#8a6a35" stroke-width="2.5"/>'
    for x, h, c in zip((-22, -9, 2), (11.5, 8.8, 8.8), bands):
        out += f'<rect x="{x - 3}" y="{-h}" width="6" height="{2 * h}" fill="{BAND[c]}"/>'
    return out + f'<rect x="19" y="-11.5" width="6" height="23" fill="{BAND["gold"]}"/>'


def capacitor():
    """Long leg (+) ends at (-8, 50), the leg beside the stripe (-) at (8, 38)."""
    return (wire("M-8 20V50", METAL, 4) + wire("M8 20V38", METAL, 4) + rect(-22, -46, 44, 68, "#1e40af", 6, "#172554")
            + '<rect x="7" y="-44" width="12" height="64" fill="#dbeafe"/>' + "".join(wire(f"M10 {y}h6", "#172554", 3) for y in (-32, -14, 4)) + rect(-22, -46, 44, 9, "#94a3b8", 4, "#172554"))


def diode(leg=50):
    """+ end at (-leg, 0), stripe end at (leg, 0)."""
    return wire(f"M{-leg} 0H{leg}", METAL, 4) + rect(-27, -14, 54, 28, "#1f2937", 4, "#0f172a") + '<rect x="12" y="-12.5" width="8" height="25" fill="#e2e8f0"/>'


def npn():
    """Flat side to the front. Legs end at (-16, 48) emitter, (0, 48) base, (16, 48) collector."""
    return ("".join(wire(f"M{x / 2} 8L{x} 22V48", METAL, 4) for x in (-32 / 2, 0, 32 / 2)) + f'<path d="M-28 10V-22Q-28 -34 0 -34T28 -22V10Z" fill="#475569" stroke="{DARK}" stroke-width="2.5"/>'
            + rect(-28, -25, 56, 35, CHIP, 2) + word(0, -9, "2N", 14, "#ffffff") + word(0, 5, "3904", 14, "#ffffff"))


def from_home():
    return (rect(-46, -34, 52, 64, "#f3d9a8", 2, "#a16207") + f'<path d="M-14 -42L44 -36L38 22L-20 12Z" fill="#e2e8f0" stroke="{LINE}" stroke-width="2.5"/><path d="M-6 -34L8 -6L-10 4M8 -6L38 -14M8 -6L18 16" fill="none" stroke="#94a3b8" stroke-width="2"/>'
            + circ(22, 22, 24, "#93c5fd", "#1d4ed8") + circ(22, 22, 12, "#ffffff", "#1d4ed8"))


def finger():
    return '<path d="M-13 -60V-10Q-13 8 0 8T13 -10V-60Z" fill="#f2c19a" stroke="#9a5b2f" stroke-width="2.5"/><path d="M-8 -6Q-8 4 0 4T8 -6Q8 -14 0 -14T-8 -6Z" fill="#fde4d0" stroke="#9a5b2f" stroke-width="1.5"/>'


PARTS = {
    "battery": ("A 9 volt battery with its + and − posts side by side on top", battery()), "snap": ("A battery snap: a black clip with a red wire and a black wire", snap()),
    "crocodile-lead": ("A red wire with a crocodile clip at each end", croc_lead()), "buzzer": ("A round black buzzer with a small hole on top, a + sign and two legs", buzzer()),
    "from-home": ("A piece of card, a sheet of foil and a roll of tape", from_home()), "multimeter": ("A yellow multimeter. Its screen shows 9.0 V", meter()),
    "resistor": ("A resistor with yellow, violet, brown and gold bands, and a leg at each end", resistor()), "breadboard": ("A white breadboard full of small holes", breadboard(14, 4, 7.4)),
    "jumper-wires": ("Three jumper wires, red, blue and green, with a metal pin at each end", jumpers()),
    "leds": ("A red, a yellow and a green LED. Each has one long leg and one short leg", at(-34, 4, led("red"), .78) + at(0, 4, led("yellow"), .78) + at(34, 4, led("green"), .78)),
    "push-button": ("A square push button with a round red cap and four legs", push_button()), "diode": ("A black diode with a silver stripe at one end", diode()),
    "capacitor": ("A blue capacitor with a pale stripe down one side, one long leg and one short leg", capacitor()),
    "transistor": ("A small black transistor with a flat front marked 2N3904 and three legs", npn()), "slide-switch": ("A slide switch with a small knob and three legs", slide_switch()),
}


def main():
    c = Course("electronics-course")
    for name, (alt, art) in PARTS.items():
        (c.out / f"part-{name}.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -60 120 120" width="120" height="120" font-family="Arial, Helvetica, sans-serif">\n'
                                                f"  <title>{alt}</title>\n  {art}\n</svg>\n", encoding="utf-8")

    p = Pic("A battery and a buzzer joined in a loop by a red wire and a black wire. The buzzer makes a sound")
    p.raw(wire("M96 98V36H284V258H338V226", RED_W, 7) + wire("M144 98V64H254V290H370V212", BLACK_W, 7))
    p.raw(at(120, 176, battery(), 1.6) + at(354, 172, buzzer(), 1.35))
    for k in (0, 1, 2):
        p.path(f"M{408 + k * 16} {128 - k * 12}Q{424 + k * 20} {150} {408 + k * 16} {172 + k * 12}", AMBER[1], sw=4)
    c.add(1, "section-1-first-circuit.svg", p)

    p = Pic("A multimeter measures a resistor. Its screen shows 470 ohms")
    p.raw(wire("M120 280V320H456V112H420", BLACK_W, 6) + wire("M180 280V302H246V112H268", RED_W, 6))
    p.raw(at(150, 168, meter("470", "Ω"), 2.15) + at(344, 112, resistor(), 1.5))
    for k, (t, col) in enumerate((("V", BLUE), ("A", AMBER), ("Ω", GREEN))):
        p.circle(282 + k * 62, 216, 26, col)
        p.text(282 + k * 62, 225, t, 26, True)
    c.add(2, "section-2-measure.svg", p)

    p = Pic("A breadboard with a resistor and a lit red LED. Two wires join it to a battery")
    # holes: column c at 310 + (c - 6) * 19.6. The circuit is a real one: + rail, resistor, LED, - rail
    p.raw(at(310, 184, breadboard(13, 4, 20), .98))
    p.raw(wire("M63 140V22H192V52", RED_W, 6) + wire("M101 140V60H150V315H192", BLACK_W, 6) + wire("M231.6 53V108", "#d9730d", 6) + wire("M329.4 167V315", BLACK_W, 6))
    p.raw(at(82, 198, battery(), 1.25) + at(270.8, 147.7, resistor(leg=46), .85) + at(319.6, 111, led("red", 1), 1.225))
    c.add(3, "section-3-breadboard.svg", p)

    p = Pic("Three paths side by side between a red wire and a black wire. Each path has a push button, a resistor and an LED: red, yellow and green. All three are lit")
    p.raw(wire("M40 40H440", RED_W, 7) + wire("M40 306H440", BLACK_W, 7))
    for k, col in enumerate(("red", "yellow", "green")):
        x = 100 + k * 140
        p.raw(wire(f"M{x - 30} 40V282H{x + 24}V262", LINE, 5) + wire(f"M{x + 44} 248V306", LINE, 5) + at(x - 30, 92, push_button(), .85, 90) + at(x + 34, 212, led(col, 1), 1.25) + at(x - 30, 196, resistor(leg=40), .9, 90))
    p.text(22, 48, "+", 26, True)
    p.text(22, 314, "−", 26, True)
    c.add(4, "section-4-traffic-lights-v2.svg", p)

    p = Pic("A diode, a capacitor and a transistor in a row. Below them, a finger on a touch pad lights an LED")
    for x, art, name in ((92, at(92, 74, diode(), 1.2), "diode"), (240, at(240, 72, capacitor(), 1.05), "capacitor"), (388, at(388, 72, npn(), 1.15), "transistor")):
        p.raw(art)
        p.text(x, 156, name, 20, True)
    p.line("M214 262H278")
    p.rect(104, 278, 92, 28, GREY, 6)
    p.path("M150 280V304", LINE, sw=3)
    p.raw(at(150, 276, finger(), 1.25) + at(342, 246, led("green", 1), 1.15))
    c.add(5, "section-5-more-parts.svg", p)

    p = Pic("Three LEDs at night under a moon and stars. The first is bright, the second is dim and the last is off")
    p.raw('<rect x="14" y="14" width="452" height="312" rx="12" fill="#1e2a4a" stroke="#0f172a" stroke-width="3"/>')
    p.raw('<path d="M402 42A38 38 0 1 0 436 100A32 32 0 0 1 402 42Z" fill="#fde68a"/>')
    for x, y, r in ((60, 52, 3), (128, 82, 2.5), (206, 44, 3), (284, 74, 2.5), (330, 40, 2.5), (440, 146, 2.5), (40, 130, 2.5)):
        p.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff"/>')
    for x, g, t in ((100, 1, "bright"), (240, .45, "fading"), (380, 0, "off")):
        p.raw(at(x, 216, led("yellow", g) if g else led("yellow").replace(LED["yellow"][0], "#8a7a3a"), 1.35))
        p.text(x, 312, t, 20, True, fill="#ffffff")
    for x in (154, 294):
        p.raw(wire(f"M{x} 244H{x + 28}", "#ffffff", 4) + f'<path d="M{x + 26} 235L{x + 42} 244L{x + 26} 253Z" fill="#ffffff"/>')
    c.add(6, "section-6-goodnight-light.svg", p)
    c.patch()


if __name__ == "__main__":
    main()
