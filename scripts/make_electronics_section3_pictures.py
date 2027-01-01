#!/usr/bin/env python3
"""Lesson diagrams for Electronics Basic, Section 3 (images/electronics-course/s3-*.svg), 640 x 480.
Edit and re-run; never hand-edit the SVGs.   python3 scripts/make_electronics_section3_pictures.py"""
from section_pics_lib import AMBER, BLUE, GREEN, GREY, LINE, RED, Pic
from make_electronics_pictures import BLACK_W, DARK, METAL, RED_W, at, battery, led, rect, resistor, wire
from make_electronics_section2_pictures import save

BLUE_W = "#1f6fd6"


def hole(x, y):
    return rect(x - 6, y - 6, 12, 12, "#475569", 2, "#475569", 0)


def xs(c):                        # column c = 1..6
    return 110 + (c - 1) * 80


YS = {r: y for r, y in zip("jihgfedcba", (75, 110, 145, 180, 215, 275, 310, 345, 380, 415))}


def board(strips=()):
    out = rect(50, 45, 540, 405, "#f8fafc", 14, LINE, 3) + rect(52, 236, 536, 18, "#cbd5e1", 0, "#cbd5e1", 0)
    for c, top in strips:
        out += rect(xs(c) - 16, YS["j" if top else "e"] - 18, 32, 176, "#fde68a", 12, "#b45309", 3)
    out += "".join(hole(xs(c), y) for c in range(1, 7) for y in YS.values())
    return out


def labels(p):
    for r, y in YS.items():
        p.text(70, y + 8, r, 22, True)
    for c in range(1, 7):
        p.text(xs(c), 34, str(c), 24, True)


def main():
    p = Pic("Inside a breadboard. Holes a to e in a column are joined by a metal strip, and so are holes f to j. The gap keeps them apart")
    p.raw(board([(2, False), (4, True)]))
    labels(p)
    for x, y, t in ((xs(3) + 2, 345, "a to e joined"), (xs(1) + 20, 145, "f to j joined")):
        p.rect(x - 20, y - 28, 200 if x > 200 else 190, 44, AMBER, 10)
        p.text(x - 20 + (100 if x > 200 else 95), y + 3, t, 24, True)
    p.text(320, 478 - 6, "The gap keeps them apart", 24, True)
    save("s3-inside-v2.svg", p)

    p = Pic("A breadboard with a red plus rail and a blue minus rail. The battery is joined to them, and jumper wires take power into the columns")
    p.raw(rect(40, 30, 560, 280, "#f8fafc", 14, LINE, 3))
    for y, col in ((270, RED_W), (295, BLUE_W)):
        p.raw(wire(f"M80 {y}H560", col, 3) + "".join(hole(x, y) for x in range(100, 560, 40)))
    p.raw("".join(hole(x, y) for x in range(100, 560, 40) for y in (60, 90, 120, 150, 180)))
    p.raw(wire("M90 380V340H100V270", RED_W, 7) + wire("M130 380V350H180V295", BLACK_W, 7) + at(110, 425, battery()))
    p.raw(wire("M260 270Q225 220 260 180", RED_W, 7) + wire("M420 180Q465 230 420 295", BLUE_W, 7))
    p.text(320, 355, "Red + rail", 26, True, anchor="start")
    p.text(320, 395, "Blue − rail", 26, True, anchor="start")
    p.text(320, 435, "Jumper wires", 26, True, anchor="start")
    save("s3-rails.svg", p)

    p = Pic("Wrong: both legs of a resistor are in one column, so the current goes past it. Right: the legs are in different columns")
    for x0, ok in ((40, False), (340, True)):
        col = GREEN if ok else RED
        p.rect(x0, 40, 260, 400, col, 14)
        p.text(x0 + 130, 90, "Right" if ok else "Wrong", 34, True)
        for x in ((x0 + 60, x0 + 200) if ok else (x0 + 130,)):
            p.raw(rect(x - 20, 130, 40, 230, "#fde68a", 12, "#b45309", 3) + "".join(hole(x, y) for y in (150, 200, 250, 300, 340)))
        if ok:
            p.raw(at(x0 + 130, 200, resistor(leg=70)))
        else:
            p.raw(at(x0 + 130, 250, resistor(leg=100), 1, 90))
        p.text(x0 + 130, 400, "Two columns" if ok else "One column", 28, True)
    save("s3-skip.svg", p)

    p = Pic("A red LED. The long leg is plus and the short leg is minus")
    p.raw(at(320, 230, led("red", 1), 3.2))
    p.text(150, 390, "Long leg: +", 32, True)
    p.text(500, 350, "Short leg: −", 32, True)
    save("s3-led-legs.svg", p)

    p = Pic("Circuit diagram: a 9 volt battery, a 470 ohm resistor and an LED in one loop")
    p.raw(wire("M120 205V110H250M390 110H520V195M520 265V370H120V265", DARK, 5))
    p.raw(wire("M85 205H155", DARK, 5) + wire("M103 235H137", DARK, 11) + wire("M120 235V265", DARK, 5))
    p.raw(rect(250, 88, 140, 44, "#ffffff", 2, DARK, 5))
    p.raw(f'<path d="M490 205H550L520 255Z" fill="#fca5a5" stroke="{DARK}" stroke-width="5"/>' + wire("M490 260H550M520 195V205M520 260V265", DARK, 5)
          + wire("M562 215l34 -22M562 245l34 -22", DARK, 4) + wire("M596 193l-13 1M596 193l-6 12M596 223l-13 1M596 223l-6 12", DARK, 4))
    p.text(60, 215, "+", 40, True)
    p.text(120, 420, "9 V", 30, True)
    p.text(320, 65, "470 Ω", 30, True)
    p.text(520, 420, "LED", 30, True)
    save("s3-led-loop.svg", p)

    p = Pic("A bar of 9 volts split into 2 volts for the LED and 7 volts for the resistor")
    p.text(320, 90, "Battery: 9 V", 36, True)
    p.rect(50, 120, 540, 70, AMBER, 6)
    p.rect(50, 230, 120, 110, RED, 6)
    p.rect(170, 230, 420, 110, BLUE, 6)
    for x, y, t in ((110, 280, "LED"), (110, 320, "2 V"), (380, 280, "Resistor"), (380, 320, "7 V")):
        p.text(x, y, t, 32, True)
    p.text(320, 420, "2 V + 7 V = 9 V", 36, True)
    save("s3-share.svg", p)

    p = Pic("Three steps: 9 minus 2 is 7 volts, 7 divided by 470 is 0.015 amps, which is about 15 milliamps")
    for y, t, col in ((40, "9 V − 2 V = 7 V", BLUE), (190, "7 V ÷ 470 Ω = 0.015 A", AMBER), (340, "About 15 mA", GREEN)):
        p.rect(70, y, 500, 100, col, 14)
        p.text(320, y + 62, t, 36, True)
    for y in (145, 295):
        p.raw(wire(f"M320 {y}v36m-12 -14l12 14l12 -14", DARK, 5))
    save("s3-calc.svg", p)

    p = Pic("A loop to check in order: battery, plus rail, resistor, LED, minus rail")
    p.raw(wire("M200 90H440L540 250L440 400H200L100 250Z", METAL, 8))
    for x, y, t, col in ((200, 90, "1 Battery", AMBER), (440, 90, "2 + rail", RED), (530, 250, "3 Resistor", BLUE), (440, 400, "4 LED", GREEN), (200, 400, "5 − rail", GREY)):
        p.rect(x - 90, y - 34, 180, 68, col, 12)
        p.text(x, y + 10, t, 30, True)
    p.text(300, 260, "Check in order", 32, True)
    save("s3-check.svg", p)

    p = Pic("SOS in Morse code: three short flashes for S, three long flashes for O, three short flashes for S")
    for y, letter, w, say, col in ((60, "S", 40, "three dots", BLUE), (200, "O", 120, "three dashes", AMBER), (340, "S", 40, "three dots", BLUE)):
        p.text(60, y + 50, letter, 52, True)
        for k in range(3):
            p.rect(120 + k * (w + 20), y + 12, w, 50, col, 20)
        p.text(610, y + 105, say, 28, True, anchor="end")
    save("s3-morse.svg", p)


if __name__ == "__main__":
    main()
