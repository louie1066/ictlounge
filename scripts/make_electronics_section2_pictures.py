#!/usr/bin/env python3
"""Lesson diagrams for Electronics Basic, Section 2 (images/electronics-course/s2-*.svg), 640 x 480.
Edit and re-run; never hand-edit the SVGs.   python3 scripts/make_electronics_section2_pictures.py"""
from section_pics_lib import AMBER, BLUE, GREEN, GREY, INK, LINE, RED, ROOT, WHITE, Pic
from make_electronics_pictures import BAND, BLACK_W, METAL, RED_W, at, battery, buzzer, meter, rect, resistor, wire, word

OUT = ROOT / "images" / "electronics-course"
CODE = (("Black", "#1d1d1d"), ("Brown", "#7b4a21"), ("Red", "#d62828"), ("Orange", "#f07f13"), ("Yellow", "#f2cf1d"),
        ("Green", "#2c9c3f"), ("Blue", "#2456c9"), ("Violet", "#8438c9"), ("Grey", "#8a8f98"), ("White", "#fafafa"))


def save(name, p):
    body = "\n  ".join(p.parts)
    (OUT / name).write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 480" width="640" height="480" font-family="Arial, Helvetica, sans-serif">\n'
                            f'  <title>{p.title}</title>\n  <rect width="640" height="480" rx="16" fill="#ffffff"/>\n  {body}\n</svg>\n', encoding="utf-8")


def probe(x, y, col, turn=0, k=1.3):
    """A meter probe with its tip at (x, y). With turn 0 it points up; its lead joins at (0, 72 * k) below the tip."""
    return at(x, y, wire("M0 0V20", METAL, 4) + rect(-7, 18, 14, 50, col, 5), k, turn)


def arrow(x1, y, x2, w, col=AMBER):
    """A solid arrow from x1 to x2, w thick."""
    h = w * 1.1 + 8
    return f'<path d="M{x1} {y - w / 2}H{x2 - h * 1.3}V{y - h}L{x2} {y}L{x2 - h * 1.3} {y + h}V{y + w / 2}H{x1}Z" fill="{col[0]}" stroke="{col[1]}" stroke-width="3" stroke-linejoin="round"/>'


def main():
    p = Pic("A 1.5 volt battery gives a small push. A 9 volt battery gives a bigger push")
    for y, art, name, w, x2 in ((125, rect(-60, -26, 112, 52, "#334155", 6) + rect(20, -26, 32, 52, "#f59e0b", 5) + rect(52, -10, 10, 20, "#cbd5e1", 2) + word(-20, 9, "1.5 V", 24, "#ffffff"), "Small push", 14, 410),
                                (335, at(0, 0, battery(), 1.6), "Big push", 52, 590)):
        p.raw(at(130, y, art) + arrow(240, y, x2, w))
        p.text(415 if w > 20 else 330, y + (95 if w > 20 else 60), name, 30, True)
    p.text(320, 45, "More volts, more push", 30, True)
    save("s2-voltage.svg", p)

    p = Pic("The parts of a multimeter: the screen, the dial that sets it to volts, milliamps or ohms, a red probe and a black probe")
    p.raw(wire("M164 320V420Q164 448 130 448H70Q50 448 50 420V330", BLACK_W, 7) + wire("M236 320V410Q236 440 270 440H300Q330 440 330 410V392", RED_W, 7))
    p.raw(at(200, 190, meter(), 2.6))
    p.raw(probe(50, 236, BLACK_W) + probe(330, 298, RED_W))
    for y, x, t in ((100, 290, "Screen"), (252, 258, "Dial: V, mA or Ω")):
        p.path(f"M{x} {y}H388", LINE)
        p.text(398, y + 9, t, 27, True, anchor="start")
    p.path("M346 352H388", LINE)
    p.text(398, 361, "Red probe", 27, True, anchor="start")
    p.text(20, 205, "Black", 27, True, anchor="start")
    p.text(20, 232, "probe", 27, True, anchor="start")
    save("s2-multimeter.svg", p)

    p = Pic("Measuring volts. The buzzer stays in its loop. The red probe touches its + side and the black probe touches its − side. The meter shows 9.0 volts")
    p.raw(wire("M80 138V100H30V340H200V254H302V236", RED_W, 7) + wire("M120 138V100H430V254H338V221", BLACK_W, 7))
    p.raw(at(100, 200, battery(), 1.3) + at(320, 170, buzzer(), 1.5))
    p.raw(wire("M375 334V385H503V345", BLACK_W, 6) + wire("M265 334V435H557V345", RED_W, 6))
    p.raw(probe(302, 254, RED_W, 25) + probe(338, 254, BLACK_W, -25) + at(530, 250, meter("9.0"), 1.9))
    p.text(320, 52, "One probe on each side", 30, True)
    save("s2-measure-volts.svg", p)

    p = Pic("Two bars. The buzzer uses about 20 milliamps, a very short bar. A phone charger can give 2 amps, which is 2000 milliamps, a bar 100 times as long")
    p.text(50, 125, "Buzzer: about 20 mA", 30, True, anchor="start")
    p.raw(rect(50, 145, 5.4, 60, AMBER[1], 0, AMBER[1], 0))
    p.text(50, 275, "Phone charger: 2 A", 30, True, anchor="start")
    p.raw(rect(50, 295, 540, 60, AMBER[0], 4, AMBER[1], 3))
    p.text(320, 335, "2000 mA", 28, True)
    p.text(320, 430, "1 A = 1000 mA", 34, True)
    p.text(320, 55, "Amps and milliamps", 30, True)
    save("s2-amps.svg", p)

    p = Pic("Measuring current. The meter sits in a gap in the loop: battery +, then the meter, then the buzzer, then back to battery −. The meter shows 20 milliamps")
    p.raw(wire("M519 183V140H440V315H344V270", RED_W, 7) + wire("M296 270V315H83V252", BLACK_W, 7) + wire("M117 238V280H200V76H610V140H561V183", BLACK_W, 7))
    p.raw(at(540, 250, battery(), 1.4) + at(100, 190, buzzer(), 1.4) + at(320, 190, meter("20", "mA"), 1.7))
    p.text(320, 46, "The meter is part of the loop", 30, True)
    for x, y, t in ((100, 365, "Buzzer"), (320, 365, "Meter on mA"), (540, 365, "Battery")):
        p.text(x, y, t, 26, True)
    p.text(320, 435, "All the current goes through it", 28, True)
    save("s2-meter-in-loop.svg", p)

    p = Pic("The current in a loop is the same everywhere. It is 20 milliamps before the buzzer, 20 milliamps after it, and 20 milliamps back at the battery")
    p.raw(wire("M88 198V100H420V300H493V262", RED_W, 8) + wire("M527 248V410H230V150H132V198", BLACK_W, 8))
    p.raw(at(110, 270, battery(), 1.5) + at(510, 200, buzzer(), 1.4))
    for x, y, turn in ((160, 100, 0), (380, 100, 0), (460, 410, 180), (295, 410, 180), (230, 330, 270)):
        p.raw(f'<path d="M-14 -17L18 0L-14 17Z" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="5" stroke-linejoin="round" transform="translate({x} {y}) rotate({turn})"/>')
    for x, y in ((270, 100), (380, 410), (230, 240)):
        p.rect(x - 52, y - 24, 104, 48, AMBER, 10)
        p.text(x, y + 10, "20 mA", 28, True)
    p.text(320, 46, "The same current all the way round", 30, True)
    save("s2-same-current.svg", p)

    p = Pic("The same 9 volt push through two resistors. 470 ohms lets about 19 milliamps through. 10 kilohms lets less than 1 milliamp through")
    for y, bands, name, w, say in ((145, ("yellow", "violet", "brown"), "470 Ω", 44, "About 19 mA"), (345, ("brown", "black", "orange"), "10 kΩ", 4, "Less than 1 mA")):
        p.raw(arrow(40, y, 190, w) + at(320, y, resistor(bands), 2.3) + arrow(450, y, 600, w))
        p.text(320, y - 48, name, 30, True)
        p.text(320, y + 68, say, 28, True)
    p.text(320, 46, "More ohms, less current", 30, True)
    save("s2-resistance.svg", p)

    p = Pic("A resistor with yellow, violet, brown and gold bands. Yellow is 4, violet is 7 and brown means add one zero, so it is 470 ohms. Gold means 5 percent more or less")
    p.raw(wire("M30 190H610", METAL, 9) + '<path d="M130 145Q130 125 155 125H190Q210 125 222 138H418Q430 125 450 125H485Q510 125 510 145V235Q510 255 485 255H450Q430 255 418 242H222Q210 255 190 255H155Q130 255 130 235Z" fill="#e8cfa0" stroke="#8a6a35" stroke-width="4"/>')
    for x, c, top, h in ((158, "yellow", 127, 126), (242, "violet", 140, 100), (326, "brown", 140, 100), (452, "gold", 127, 126)):
        p.raw(f'<rect x="{x}" y="{top}" width="28" height="{h}" fill="{BAND[c]}"/>')
    for x, a, b in ((172, "4", "Yellow"), (256, "7", "Violet"), (340, "0", "Brown"), (466, "±5%", "Gold")):
        p.path(f"M{x} 262V298", LINE)
        p.text(x, 338, a, 36, True)
        p.text(x, 104, b, 24, True)
    p.text(340, 372, "one zero", 22)
    p.text(320, 440, "4, 7, then one 0 = 470 Ω", 32, True)
    p.text(320, 50, "Read from the end away from gold", 29, True)
    save("s2-colour-bands.svg", p)

    p = Pic("The resistor colour code: " + ", ".join(f"{n.lower()} {k}" for k, (n, c) in enumerate(CODE)))
    p.text(320, 48, "Colour code", 32, True)
    for k, (name, col) in enumerate(CODE):
        x, y = 50 + (k // 5) * 290, 78 + (k % 5) * 78
        p.raw(rect(x, y, 84, 60, col, 8))
        p.text(x + 42, y + 42, str(k), 34, True, fill="#1e293b" if name in ("Yellow", "White", "Orange", "Grey") else "#ffffff")
        p.text(x + 102, y + 40, name, 29, True, anchor="start")
    save("s2-colour-code.svg", p)

    p = Pic("Ohm's law in three forms. Voltage = current × resistance. Current = voltage ÷ resistance. Resistance = voltage ÷ current")
    for k, (col, big, small) in enumerate(((BLUE, "V = I × R", "Voltage = current × resistance"), (AMBER, "I = V ÷ R", "Current = voltage ÷ resistance"), (GREEN, "R = V ÷ I", "Resistance = voltage ÷ current"))):
        y = 76 + k * 112
        p.rect(50, y, 540, 98, col, 14)
        p.text(320, y + 46, big, 38, True)
        p.text(320, y + 80, small, 25)
    p.text(320, 46, "Ohm's law", 32, True)
    p.text(320, 446, "V in volts, I in amps, R in ohms", 28, True)
    save("s2-ohms-law.svg", p)

    p = Pic("Working out a current in three steps. Write what you know: 9 volts and 1000 ohms. Divide: 9 ÷ 1000 = 0.009 amps. Change to milliamps: 0.009 × 1000 = 9 milliamps")
    for k, (a, b) in enumerate((("What you know", "9 V and 1000 Ω"), ("Volts ÷ ohms", "9 ÷ 1000 = 0.009 A"), ("Amps × 1000", "0.009 × 1000 = 9 mA"))):
        y = 30 + k * 150
        p.rect(40, y, 560, 112, (WHITE, BLUE, GREEN)[k] if k else GREY, 14)
        p.circle(92, y + 56, 28, (WHITE[0], INK), 3)
        p.text(92, y + 67, str(k + 1), 32, True)
        p.text(140, y + 44, a, 26, anchor="start")
        p.text(140, y + 88, b, 34, True, anchor="start")
        if k < 2:
            p.raw(f'<path d="M320 {y + 114}V{y + 130}M308 {y + 128}L320 {y + 144}L332 {y + 128}Z" fill="{LINE}" stroke="{LINE}" stroke-width="4"/>')
    save("s2-work-it-out.svg", p)

    p = Pic("Three ways to find a resistor's value: read its colour bands, measure its ohms with a multimeter, or measure the current and use Ohm's law")
    p.text(320, 50, "Three ways to find the ohms", 31, True)
    for k, (t, art) in enumerate((("1. Read", at(118, 235, resistor(("brown", "black", "orange")), 1.6)), ("2. Measure", at(320, 230, meter("470", "Ω"), 1.75)), ("3. Work out", word(522, 222, "R =", 40) + word(522, 275, "V ÷ I", 40)))):
        p.rect(22 + k * 202, 90, 192, 290, (GREY, BLUE, GREEN)[k], 14)
        p.raw(art)
        p.text(118 + k * 202, 430, t, 29, True)
    save("s2-three-ways.svg", p)
    print("done")


main()
