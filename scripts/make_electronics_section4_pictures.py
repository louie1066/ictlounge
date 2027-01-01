#!/usr/bin/env python3
"""Lesson diagrams for Electronics Basic, Section 4 (images/electronics-course/s4-*.svg), 640 x 480.
Edit and re-run; never hand-edit the SVGs.   python3 scripts/make_electronics_section4_pictures.py"""
from section_pics_lib import AMBER, BLUE, GREEN, RED, Pic
from make_electronics_pictures import DARK, wire
from make_electronics_section2_pictures import save


def line(p, d):
    p.raw(wire(d, DARK, 5))


def cell(p, x, y):                 # battery symbol on a wire that runs down the left side
    p.raw(f'<rect x="{x - 8}" y="{y - 15}" width="16" height="30" fill="#ffffff"/>')
    line(p, f"M{x - 34} {y - 15}H{x + 34}")
    p.raw(wire(f"M{x - 16} {y + 15}H{x + 16}", DARK, 11))
    p.text(x - 52, y - 8, "+", 36, True)


def res(p, x, y, label):
    p.raw(f'<rect x="{x - 50}" y="{y - 20}" width="100" height="40" fill="#ffffff" stroke="{DARK}" stroke-width="5"/>')
    p.text(x, y - 34, label, 28, True)


def lamp(p, x, y, col):            # LED symbol on a wire that runs from left to right
    p.raw(f'<rect x="{x - 24}" y="{y - 6}" width="48" height="12" fill="#ffffff"/>'
          f'<path d="M{x - 24} {y - 24}L{x + 24} {y}L{x - 24} {y + 24}Z" fill="{col[0]}" stroke="{DARK}" stroke-width="5"/>')
    line(p, f"M{x + 24} {y - 24}V{y + 24}M{x - 40} {y}H{x - 24}M{x + 24} {y}H{x + 40}")


def switch(p, x, y, label=""):     # an open switch on a wire from left to right
    p.raw(f'<rect x="{x - 32}" y="{y - 8}" width="64" height="16" fill="#ffffff"/>')
    line(p, f"M{x - 30} {y}L{x + 24} {y - 30}")
    for d in (-32, 32):
        p.circle(x + d, y, 7, ("#ffffff", DARK), 4)
    if label:
        p.text(x, y + 42, label, 28, True)


def push(p, x, y):                 # a push button: a bar held over two contacts
    p.raw(f'<rect x="{x - 32}" y="{y - 8}" width="64" height="16" fill="#ffffff"/>')
    line(p, f"M{x - 34} {y - 24}H{x + 34}M{x} {y - 24}V{y - 46}")
    for d in (-32, 32):
        p.circle(x + d, y, 7, ("#ffffff", DARK), 4)


def bar(p, y, parts, total):
    x = 40
    for volts, name, col in parts:
        w = 560 * volts / total
        p.rect(x, y, w, 110, col, 6)
        p.text(x + w / 2, y + 45, name, 28, True)
        p.text(x + w / 2, y + 88, f"{volts:g} V", 32, True)
        x += w


def main():
    p = Pic("Series circuit diagram: a 9 volt battery and two 1 kilohm resistors on one path")
    line(p, "M110 140H560V370H110Z")
    cell(p, 110, 255)
    res(p, 250, 140, "1 kΩ")
    res(p, 430, 140, "1 kΩ")
    p.text(335, 270, "One path", 36, True)
    p.text(320, 440, "9 V battery", 28, True)
    save("s4-series.svg", p)

    p = Pic("Two 1 kilohm resistors in series add up to 2 kilohms, so 9 volts drives 4.5 milliamps")
    for y, t, col in ((40, "1 kΩ + 1 kΩ = 2 kΩ", BLUE), (190, "9 V ÷ 2000 Ω = 0.0045 A", AMBER), (340, "4.5 mA", GREEN)):
        p.rect(60, y, 520, 100, col, 14)
        p.text(320, y + 62, t, 36, True)
    for y in (145, 295):
        p.raw(wire(f"M320 {y}v36m-12 -14l12 14l12 -14", DARK, 5))
    save("s4-add.svg", p)

    p = Pic("A 9 volt bar split into two equal halves: 4.5 volts across each 1 kilohm resistor")
    p.text(320, 90, "Battery: 9 V", 36, True)
    p.rect(40, 120, 560, 70, AMBER, 6)
    bar(p, 230, ((4.5, "1 kΩ", BLUE), (4.5, "1 kΩ", GREEN)), 9)
    p.text(320, 420, "4.5 V + 4.5 V = 9 V", 36, True)
    save("s4-share.svg", p)

    p = Pic("A 9 volt bar split between two LEDs of 2 volts each and a resistor with the other 5 volts")
    p.text(320, 90, "Battery: 9 V", 36, True)
    p.rect(40, 120, 560, 70, AMBER, 6)
    bar(p, 230, ((2, "LED", RED), (2, "LED", RED), (5, "470 Ω", BLUE)), 9)
    p.text(320, 420, "2 V + 2 V + 5 V = 9 V", 36, True)
    save("s4-two-leds.svg", p)

    p = Pic("Parallel circuit diagram: two branches side by side, each with a 1 kilohm resistor, joined to one 9 volt battery")
    line(p, "M110 120H540V330H110Z")
    line(p, "M200 225H540")
    cell(p, 110, 225)
    res(p, 370, 120, "1 kΩ")
    res(p, 370, 225, "1 kΩ")
    line(p, "M200 120V225")
    for y in (120, 225):
        p.circle(200 if y == 225 else 200, y, 9, (DARK, DARK))
    p.text(370, 300, "Two branches", 32, True)
    p.text(320, 420, "9 mA + 9 mA = 18 mA", 36, True)
    save("s4-parallel.svg", p)

    p = Pic("Two LED branches. One branch has a gap and its LED is off. The other LED stays lit")
    line(p, "M110 130H250M330 130H560V350H110V130M110 240H560")
    cell(p, 110, 295)
    for y, col in ((130, ("#e2e8f0", "#64748b")), (240, RED)):
        p.raw(f'<rect x="150" y="{y - 18}" width="80" height="36" fill="#ffffff" stroke="{DARK}" stroke-width="5"/>')
        lamp(p, 440, y, col)
    p.text(290, 95, "Gap", 32, True, fill=RED[1])
    p.text(440, 85, "Off", 30, True)
    p.text(440, 305, "Still lit", 30, True)
    p.text(320, 440, "Each branch works on its own", 32, True)
    save("s4-branch-gap.svg", p)

    p = Pic("Two switches in series make AND. Two switches side by side in parallel make OR")
    for y, t, col in ((20, "AND: series", BLUE), (250, "OR: parallel", AMBER)):
        p.rect(30, y, 580, 210, col, 16)
        p.text(320, y + 45, t, 34, True)
    p.raw('<rect x="50" y="80" width="540" height="130" fill="#ffffff"/><rect x="50" y="310" width="540" height="135" fill="#ffffff"/>')
    line(p, "M60 150H580")
    switch(p, 220, 150, "A")
    switch(p, 420, 150, "B")
    line(p, "M60 380H180V345H460V380H580M180 380V415H460V380")
    switch(p, 320, 345)
    switch(p, 320, 415)
    p.text(250, 336, "A", 28, True)
    p.text(250, 406, "B", 28, True)
    save("s4-and-or.svg", p)

    p = Pic("Traffic lights circuit: three branches, each with a push button, a resistor and an LED, red, yellow and green")
    line(p, "M60 90V390M580 90V390")
    for y, col, name in ((90, RED, "Red"), (240, AMBER, "Yellow"), (390, GREEN, "Green")):
        line(p, f"M60 {y}H580")
        push(p, 160, y)
        p.raw(f'<rect x="270" y="{y - 18}" width="90" height="36" fill="#ffffff" stroke="{DARK}" stroke-width="5"/>')
        lamp(p, 460, y, col)
        p.text(315, y - 34, name, 28, True)
    p.text(60, 60, "+", 40, True)
    p.text(580, 60, "−", 40, True)
    p.text(320, 460, "One branch for each light", 30, True)
    save("s4-traffic.svg", p)


if __name__ == "__main__":
    main()
