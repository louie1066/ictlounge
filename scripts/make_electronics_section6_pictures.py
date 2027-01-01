#!/usr/bin/env python3
"""Lesson diagrams for Electronics Basic, Section 6 (images/electronics-course/s6-*.svg), 640 x 480.
Edit and re-run; never hand-edit the SVGs.   python3 scripts/make_electronics_section6_pictures.py"""
from section_pics_lib import AMBER, BLUE, GREEN, RED, Pic
from make_electronics_pictures import DARK, wire
from make_electronics_section2_pictures import save
from make_electronics_section4_pictures import cell, lamp, line, switch
from make_electronics_section5_pictures import res, transistor


def dot(p, x, y):                  # a join of wires
    p.circle(x, y, 9, (DARK, DARK))


def res_down(p, x, y):             # a resistor symbol on a wire that runs down
    p.raw(f'<rect x="{x - 17}" y="{y - 32}" width="34" height="64" fill="#ffffff" stroke="{DARK}" stroke-width="5"/>')


def main():
    p = Pic("Six boxes in a chain, each with a part and its job: slide switch, on or off. Diode, guard. Push button, start. Capacitor, store. Transistor, switch. LED, light")
    boxes = (("Slide switch", "On or off", 30, 30, BLUE), ("Diode", "Guard", 370, 30, BLUE), ("Push button", "Start", 370, 190, AMBER),
             ("Capacitor", "Store", 30, 190, AMBER), ("Transistor", "Switch", 30, 350, GREEN), ("LED", "Light", 370, 350, GREEN))
    for name, job, x, y, col in boxes:
        p.rect(x, y, 240, 100, col, 14)
        p.text(x + 120, y + 42, name, 30, True)
        p.text(x + 120, y + 80, job, 28)
    for d in ("M278 80H358m-14 -12l14 12l-14 12", "M490 138V180m-12 -14l12 14l12 -14", "M362 240H282m14 -12l-14 12l14 12",
              "M150 298V340m-12 -14l12 14l12 -14", "M278 400H358m-14 -12l14 12l-14 12"):
        p.raw(wire(d, DARK, 6))
    save("s6-plan.svg", p)

    p = Pic("Circuit diagram of the Goodnight Light. Battery plus goes through a slide switch and a diode to the plus line. One path goes through a push button and 470 ohms to point A. "
            "A 1000 microfarad capacitor joins point A to minus, and 10 kilohms joins point A to the base. Another path goes through 470 ohms and an LED to the collector. The emitter goes to minus")
    line(p, "M70 80H500V228M500 352V430H70V80")        # + line, then down the LED path to the transistor, then the - line
    line(p, "M320 80V430")                             # the button, 470 ohm and capacitor path
    line(p, "M320 290H418")
    cell(p, 70, 255)
    switch(p, 140, 80)
    p.text(140, 36, "Slide switch", 24, True)
    lamp(p, 250, 80, ("#ffffff", DARK))                # the diode symbol
    p.text(255, 36, "Diode", 24, True)
    # the push button, on a wire that runs down
    p.raw('<rect x="310" y="132" width="20" height="46" fill="#ffffff"/>')
    line(p, "M298 128V182M298 155H276")
    for y in (132, 178):
        p.circle(320, y, 7, ("#ffffff", DARK), 4)
    p.text(266, 152, "Push", 24, True, anchor="end")
    p.text(266, 180, "button", 24, True, anchor="end")
    res_down(p, 320, 232)
    p.text(292, 241, "470 Ω", 24, True, anchor="end")
    # the capacitor
    p.raw('<rect x="312" y="351" width="16" height="22" fill="#ffffff"/>')
    line(p, "M286 350H354M286 374H354")
    p.text(298, 343, "+", 30, True)
    p.text(274, 370, "1000 µF", 24, True, anchor="end")
    res(p, 374, 290, "10 kΩ", 46)
    # the LED path
    res_down(p, 500, 130)
    p.text(530, 139, "470 Ω", 24, True, anchor="start")
    p.raw(f'<rect x="490" y="184" width="20" height="36" fill="#ffffff"/><path d="M478 184H522L500 216Z" fill="{RED[0]}" stroke="{DARK}" stroke-width="5"/>')
    line(p, "M478 218H522M500 216V224")
    p.raw(wire("M528 188l22 -14m-12 0h12v11M532 208l22 -14m-12 0h12v11", DARK, 3))
    p.text(566, 218, "LED", 24, True, anchor="start")
    transistor(p, 480, 290)
    p.text(540, 298, "2N3904", 24, True, anchor="start")
    for x, y in ((320, 80), (320, 290), (320, 430)):
        dot(p, x, y)
    p.text(288, 300, "A", 28, True)
    p.text(420, 62, "+ line", 24, True)
    p.text(190, 465, "− line", 24, True)
    save("s6-diagram.svg", p)

    p = Pic("Three stages. Stage 1: slide switch, diode and LED, and the LED lights. Stage 2: add the button and transistor, and the LED lights while you hold. Stage 3: add the capacitor, and the light stays on, then fades")
    for y, t, add, test, col in ((20, "Stage 1", "Switch, diode, LED", "Test: the LED lights", BLUE),
                                 (175, "Stage 2", "Add button and transistor", "Test: lit while you hold", AMBER),
                                 (330, "Stage 3", "Add the capacitor", "Test: stays on, then fades", GREEN)):
        p.rect(30, y, 580, 130, col, 16)
        p.text(52, y + 78, t, 32, True, anchor="start")
        p.text(210, y + 55, add, 28, True, anchor="start")
        p.text(210, y + 100, test, 26, anchor="start")
    for y in (150, 305):
        p.raw(wire(f"M120 {y + 2}v20m-10 -10l10 10l10 -10", DARK, 5))
    save("s6-stages.svg", p)

    p = Pic("Bright time on our bench: 100 microfarads about 2.5 seconds, 470 microfarads about 12 seconds, 1000 microfarads about 24 seconds")
    p.text(320, 55, "Bright time on our bench", 32, True)
    for y, name, sec, col in ((95, "100 µF", 2.5, BLUE), (215, "470 µF", 12, AMBER), (335, "1000 µF", 24, GREEN)):
        p.text(30, y + 52, name, 32, True, anchor="start")
        w = 300 * sec / 24
        p.rect(175, y, w, 82, col, 6)
        p.text(175 + w + 14, y + 52, f"about {sec:g} s", 28, True, anchor="start")
    p.text(320, 455, "Real parts vary", 26)
    save("s6-times.svg", p)


if __name__ == "__main__":
    main()
