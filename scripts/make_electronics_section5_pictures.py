#!/usr/bin/env python3
"""Lesson diagrams for Electronics Basic, Section 5 (images/electronics-course/s5-*.svg), 640 x 480.
Edit and re-run; never hand-edit the SVGs.   python3 scripts/make_electronics_section5_pictures.py"""
from section_pics_lib import AMBER, BLUE, GREEN, RED, Pic
from make_electronics_pictures import BLACK_W, DARK, RED_W, at, battery, capacitor, diode, finger, led, npn, resistor, wire
from make_electronics_section2_pictures import arrow, save
from make_electronics_section4_pictures import cell, lamp, line



def res(p, x, y, label, dy=-32):          # a resistor symbol on a wire from left to right
    p.raw(f'<rect x="{x - 42}" y="{y - 17}" width="84" height="34" fill="#ffffff" stroke="{DARK}" stroke-width="5"/>')
    p.text(x, y + dy, label, 26, True)


def dark_led(colour="red"):               # an LED that is off
    return led(colour).replace("#ff6b61", "#e5b8b5")


def transistor(p, x, y, r=52):            # symbol: base on the left at (x - r, y), collector at the top, emitter at the bottom, both at x + 20
    p.circle(x, y, r, ("#ffffff", DARK), 4)
    line(p, f"M{x - r - 10} {y}H{x - 16}M{x - 16} {y - 28}V{y + 28}M{x - 16} {y - 12}L{x + 20} {y - 34}V{y - r - 10}M{x - 16} {y + 12}L{x + 20} {y + 34}V{y + r + 10}")
    p.raw(f'<path d="M{x + 21} {y + 35}L{x + 1} {y + 33}L{x + 11} {y + 18}Z" fill="{DARK}"/>')


def main():
    p = Pic("A diode is a small black part. Its plain end faces plus and its stripe end faces minus. Its symbol is a triangle that points at a line")
    p.raw(at(320, 130, diode(75), 2.6))
    p.text(95, 85, "+ side", 32, True)
    p.text(545, 85, "− side", 32, True)
    p.line("M362 206V170")
    p.text(362, 236, "Stripe", 30, True)
    line(p, "M170 340H470")
    p.raw(f'<path d="M290 305L350 340L290 375Z" fill="{DARK}"/>')
    line(p, "M350 305V375")
    p.text(320, 435, "Symbol: the line is the stripe", 30, True)
    save("s5-diode.svg", p)

    p = Pic("Two loops, each with a battery, a diode, a resistor and an LED. With the stripe facing minus, current flows and the LED is lit. With the diode turned round, no current flows and the LED is off")
    for x, turn, lit, t, col in ((0, 0, True, "Current flows", GREEN), (320, 180, False, "No current", RED)):
        p.rect(x + 14, 20, 292, 440, col, 16)
        p.raw(f'<rect x="{x + 28}" y="78" width="264" height="366" rx="8" fill="#ffffff"/>')
        p.text(x + 160, 60, t, 30, True)
        p.raw(wire(f"M{x + 81} 290V140H{x + 110}", RED_W, 6) + wire(f"M{x + 210} 140H{x + 262}V352H{x + 234}V345", "#1f6fd6", 6) + wire(f"M{x + 119} 290V250H{x + 165}V410H{x + 214}V331", BLACK_W, 6))
        p.raw(at(x + 160, 140, diode(), 1.15, turn) + at(x + 100, 350, battery(), 1.25) + f'<g transform="translate({x + 224} 290) scale(-1.2 1.2)">{led("red", 1) if lit else dark_led()}</g>')
        p.raw(at(x + 262, 196, resistor(leg=40), .8, 90))
        # the LED is mirrored: its long leg (+) is on the right, where the blue wire from the diode comes in
    save("s5-one-way.svg", p)

    p = Pic("A capacitor has a long plus leg and a short minus leg. A pale stripe marks the minus side. Its symbol is two lines with a gap, and a plus sign")
    p.raw(at(190, 200, capacitor(), 3))
    p.text(125, 385, "+ leg", 32, True)
    p.text(125, 417, "(long)", 28, True)
    p.text(262, 385, "− leg", 32, True)
    p.text(262, 417, "(short)", 28, True)
    p.line("M236 130H290")
    p.text(300, 140, "Stripe: −", 30, True, anchor="start")
    line(p, "M500 180V242M455 242H545M455 268H545M500 268V330")
    p.text(430, 238, "+", 36, True)
    p.text(500, 385, "Symbol", 30, True)
    save("s5-capacitor.svg", p)

    p = Pic("Hold the button and the capacitor charges from the battery while the LED is lit. Let go and the capacitor discharges through the LED, which fades out")
    for y, t, hold in ((0, "Hold: it charges", True), (240, "Let go: it discharges", False)):
        p.rect(20, y + 12, 600, 216, AMBER if hold else BLUE, 16)
        p.raw(f'<rect x="34" y="{y + 62}" width="572" height="154" rx="8" fill="#ffffff"/>')
        p.text(320, y + 48, t, 30, True)
        line(p, f"M110 {y + 100}H560V{y + 200}H110Z")
        cell(p, 110, y + 150)
        p.raw(f'<rect x="188" y="{y + 92}" width="64" height="16" fill="#ffffff"/>')
        line(p, f"M186 {y + (93 if hold else 78)}H254")
        for d in (188, 252):
            p.circle(d, y + 100, 7, ("#ffffff", DARK), 4)
        line(p, f"M330 {y + 100}V{y + 200}")
        p.raw(f'<rect x="322" y="{y + 141}" width="16" height="20" fill="#ffffff"/>')
        line(p, f"M296 {y + 140}H364M296 {y + 162}H364")
        p.raw(f'<rect x="385" y="{y + 86}" width="66" height="28" fill="#ffffff" stroke="{DARK}" stroke-width="5"/>')
        lamp(p, 510, y + 100, RED if hold else ("#fecaca", "#b91c1c"))
        p.text(456, y + 166, "LED on" if hold else "LED fades", 26, True)
    save("s5-charge.svg", p)

    p = Pic("How long the LED takes to go out with a 470 ohm resistor: 100 microfarads about 0.2 seconds, 470 microfarads about 0.8 seconds, 1000 microfarads about 1.7 seconds")
    p.text(320, 55, "Time until the LED is out", 32, True)
    for y, name, sec, col in ((95, "100 µF", .2, BLUE), (215, "470 µF", .8, AMBER), (335, "1000 µF", 1.7, GREEN)):
        p.text(30, y + 52, name, 32, True, anchor="start")
        w = 330 * sec / 1.7
        p.rect(175, y, w, 82, col, 6)
        p.text(175 + w + 14, y + 52, f"{sec} s", 32, True, anchor="start")
    save("s5-times.svg", p)

    p = Pic("A 2N3904 transistor with its flat side facing you. From left to right the legs are emitter, base and collector")
    p.raw(at(320, 165, npn(), 3.6))
    for x, x2, t in ((262, 130, "Emitter"), (320, 320, "Base"), (378, 510, "Collector")):
        p.line(f"M{x} 346L{x2} 384")
        p.text(x2, 420, t, 34, True)
    p.text(320, 462, "Flat side facing you", 26, True)
    save("s5-transistor.svg", p)

    p = Pic("A small current goes into the base of a transistor. It lets a much bigger current flow from the collector to the emitter")
    transistor(p, 330, 240, 90)
    p.raw(arrow(70, 240, 215, 10, AMBER))
    p.text(115, 195, "Small current", 30, True)
    p.text(115, 295, "into the base", 26, True)
    for y in (28, 358):
        p.raw(f'<g transform="translate(350 {y}) rotate(90)">{arrow(0, 0, 92, 30, GREEN)}</g>')
    p.text(405, 80, "Bigger current", 30, True, anchor="start")
    p.text(425, 180, "Collector", 28, True, anchor="start")
    p.text(425, 320, "Emitter", 28, True, anchor="start")
    p.text(405, 420, "Both come out", 30, True, anchor="start")
    save("s5-two-currents.svg", p)

    p = Pic("Touch light circuit: plus goes through a touch pad and a 10 kilohm resistor to the base. Plus also goes through a 470 ohm resistor and an LED to the collector. The emitter goes to minus")
    line(p, "M70 70H480V178M480 302V420H70V70M130 70V240H418")
    cell(p, 70, 330)
    p.raw(f'<rect x="120" y="128" width="20" height="26" fill="#ffffff"/>')
    line(p, "M102 126H158M102 156H158")
    p.raw(at(150, 141, finger(), 1.15, 90))
    p.text(290, 150, "Touch pad", 26, True)
    res(p, 280, 240, "10 kΩ")
    res(p, 250, 70, "470 Ω", -28)
    lamp(p, 390, 70, RED)
    p.text(390, 30, "LED", 26, True)
    transistor(p, 460, 240)
    p.text(530, 250, "2N3904", 26, True, anchor="start")
    p.text(320, 462, "A tiny current switches on the LED", 30, True)
    save("s5-touch-light.svg", p)


if __name__ == "__main__":
    main()
