#!/usr/bin/env python3
"""Lesson diagrams for Electronics Basic, Section 1 (images/electronics-course/s1-*.svg), 640 x 480.
Edit and re-run; never hand-edit the SVGs.   python3 scripts/make_electronics_section1_pictures.py"""
from section_pics_lib import AMBER, BLUE, GREEN, GREY, INK, LINE, RED, ROOT, WHITE, Pic
from make_electronics_pictures import BLACK_W, RED_W, at, battery, buzzer, wire

OUT = ROOT / "images" / "electronics-course"


def save(name, p):
    body = "\n  ".join(p.parts)
    (OUT / name).write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 480" width="640" height="480" font-family="Arial, Helvetica, sans-serif">\n'
                            f'  <title>{p.title}</title>\n  <defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#475569"/></marker></defs>\n  <rect width="640" height="480" rx="16" fill="#ffffff"/>\n  {body}\n</svg>\n', encoding="utf-8")


def tick(p, x, y):
    p.circle(x, y, 26, GREEN)
    p.path(f"M{x - 12} {y}l9 10l16 -20", GREEN[1], sw=6)


def cross(p, x, y):
    p.circle(x, y, 26, RED)
    p.path(f"M{x - 11} {y - 11}l22 22M{x + 11} {y - 11}l-22 22", RED[1], sw=6)


def loop(p, extra=""):
    """A battery (left) and a buzzer (right) joined by two wires."""
    p.raw(wire("M146 148V90H440V320H488V300", RED_W, 8) + wire("M194 148V120H390V420H540V280", BLACK_W, 8))
    p.raw(at(170, 228, battery(), 1.6) + at(514, 240, buzzer(), 1.5))


def waves(p, x=572, y=190):
    for k in range(3):
        p.path(f"M{x + k * 16} {y - 22 - k * 10}Q{x + 18 + k * 20} {y} {x + k * 16} {y + 22 + k * 10}", AMBER[1], sw=4)


def main():
    p = Pic("Two pictures. A wall socket with a red cross: never use mains electricity. A 9 volt battery with a green tick: use a battery")
    p.rect(40, 70, 250, 260, RED, 16)
    p.rect(95, 125, 140, 140, WHITE, 14)
    for x, y, w, h in ((158, 150, 14, 36), (122, 210, 34, 14), (174, 210, 34, 14)):
        p.rect(x, y, w, h, ("#1e293b", "#1e293b"), 3)
    p.rect(350, 70, 250, 260, GREEN, 16)
    p.raw(at(475, 208, battery(), 2.1))
    cross(p, 165, 372)
    tick(p, 475, 372)
    p.text(165, 440, "Mains: never", 28, True)
    p.text(475, 440, "Battery: yes", 28, True)
    save("s1-mains-battery.svg", p)

    p = Pic("A short circuit. A strip of foil joins the two posts of a 9 volt battery, and the battery gets very hot")
    p.raw(at(320, 250, battery(), 3))
    p.raw('<path d="M262 118L300 96L372 100L384 120L344 130L276 132Z" fill="#cbd5e1" stroke="#475569" stroke-width="3"/>')
    for x, d in ((170, -1), (470, 1)):
        for k in range(3):
            p.path(f"M{x + d * k * 30} 190q{d * 22} 22 0 44t0 44t0 44", RED[1], sw=6)
    p.text(320, 60, "Foil across both posts", 30, True)
    p.text(320, 440, "Very hot. It can start a fire.", 28, True, fill=RED[1])
    save("s1-short-circuit.svg", p)

    p = Pic("A circuit: a battery and a buzzer joined in a loop. Arrows show current going from the + side, through the buzzer and back to the − side")
    loop(p)
    waves(p)
    for x, y, turn in ((300, 90, 0), (440, 200, 90), (465, 420, 180), (390, 270, 270)):
        p.raw(f'<path d="M-14 -17L18 0L-14 17Z" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="5" stroke-linejoin="round" transform="translate({x} {y}) rotate({turn})"/>')
    p.text(100, 190, "+", 40, True, fill=RED_W)
    p.text(310, 42, "Current goes round the loop", 30, True)
    p.text(170, 340, "Battery", 26, True)
    p.text(593, 340, "Buzzer", 24, True)
    save("s1-loop-v2.svg", p)

    p = Pic("A loop with a gap in one wire. No current flows, and the buzzer is silent")
    p.raw(wire("M146 148V90H290", RED_W, 8) + wire("M350 90H440V320H488V300", RED_W, 8) + wire("M194 148V120H390V420H540V280", BLACK_W, 8))
    p.raw(at(170, 228, battery(), 1.6) + at(514, 240, buzzer(), 1.5))
    p.circle(320, 90, 24, ("none", RED[1]), 5)
    p.text(320, 50, "Gap", 30, True, fill=RED[1])
    p.text(320, 465, "No loop, no current, no sound", 28, True)
    save("s1-gap-v2.svg", p)

    p = Pic("Conductors: a coin, foil and a metal spoon let current through. Insulators: a rubber band, a plastic spoon and a glass do not")
    p.rect(24, 70, 285, 390, GREEN, 16)
    p.rect(331, 70, 285, 390, RED, 16)
    p.text(166, 45, "Conductors", 30, True, fill=GREEN[1])
    p.text(474, 45, "Insulators", 30, True, fill=RED[1])
    p.circle(90, 135, 38, AMBER, 5)
    p.circle(90, 135, 24, AMBER, 3)
    p.raw('<path d="M52 235L122 225L132 290L62 298Z" fill="#cbd5e1" stroke="#475569" stroke-width="3"/><path d="M75 240L95 268L70 280M95 268L122 250" fill="none" stroke="#94a3b8" stroke-width="3"/>')
    p.raw('<g fill="#cbd5e1" stroke="#475569" stroke-width="3"><rect x="82" y="370" width="14" height="70" rx="7"/><ellipse cx="89" cy="360" rx="24" ry="32"/></g>')
    p.raw('<ellipse cx="397" cy="138" rx="46" ry="28" fill="none" stroke="#b45309" stroke-width="10"/>')
    p.raw('<g fill="#60a5fa" stroke="#1d4ed8" stroke-width="3"><rect x="390" y="260" width="14" height="60" rx="7"/><ellipse cx="397" cy="245" rx="24" ry="32"/></g>')
    p.raw('<path d="M365 355H429L420 435H374Z" fill="#e0f2fe" stroke="#475569" stroke-width="3"/><path d="M380 368L386 420" stroke="#ffffff" stroke-width="7"/>')
    for y, a, b in ((144, "Coin", "Rubber"), (272, "Foil", "Plastic"), (404, "Metal spoon", "Glass")):
        p.text(145, y, a, 24, True, anchor="start")
        p.text(455, y, b, 24, True, anchor="start")
    save("s1-conductors.svg", p)

    p = Pic("Two switches. The open switch has a gap, so the buzzer is off. The closed switch has no gap, so the buzzer is on")
    for y, closed, head, say in ((140, False, "Open switch", "Gap: off"), (350, True, "Closed switch", "No gap: on")):
        p.text(320, y - 85, head, 30, True)
        p.path(f"M60 {y}H240M400 {y}H580", LINE, sw=8)
        p.path(f"M240 {y}L{400 if closed else 372} {y if closed else y - 66}", BLUE[1], sw=10)
        for x in (240, 400):
            p.circle(x, y, 12, WHITE, 5)
        p.text(320, y + 55, say, 28, True, fill=GREEN[1] if closed else RED[1])
    save("s1-open-closed.svg", p)

    p = Pic("A home made switch. Two foil pads sit on folded card, each with a wire. When the card is pressed, the foil pads touch and join the wires")
    p.raw('<path d="M90 250L330 250L390 370L150 370Z" fill="#f3d9a8" stroke="#a16207" stroke-width="4"/><path d="M90 250L112 105L352 105L330 250Z" fill="#fbe8c4" stroke="#a16207" stroke-width="4"/>')
    p.raw('<path d="M190 285H290L315 340H215Z" fill="#cbd5e1" stroke="#475569" stroke-width="3"/><path d="M180 140H280L270 210H170Z" fill="#cbd5e1" stroke="#475569" stroke-width="3"/>')
    p.raw(wire("M180 160H40V60", RED_W, 7) + wire("M305 325H600V60", BLACK_W, 7))
    p.line("M455 88Q390 70 336 118", stroke=AMBER[1])
    p.text(505, 98, "Press", 28, True)
    p.text(505, 240, "Foil", 28, True)
    p.line("M470 238L292 178", stroke=LINE)
    p.line("M470 248L315 300", stroke=LINE)
    p.text(320, 440, "Card, foil and two wires", 30, True)
    save("s1-card-switch-v2.svg", p)

    p = Pic("Circuit symbols for a battery, a buzzer, a switch that is open, a switch that is closed, a push button and a wire")
    cells = ((170, 95, "Battery"), (470, 95, "Buzzer"), (170, 250, "Open switch"), (470, 250, "Closed switch"), (170, 405, "Push button"), (470, 405, "Wire"))
    for x, y, name in cells:
        p.rect(x - 140, y - 78, 280, 140, GREY, 12, 2)
        p.text(x, y + 48, name, 26, True)
    s = lambda d, w=5: p.path(d, INK, sw=w)
    s("M60 72H125M205 72H280"); s("M125 40V104M185 40V104", 4); s("M145 54V90M205 54V90", 8); s("M152 72H180", 2)
    p.text(106, 58, "+", 30, True)
    s("M360 38H440V60M580 38H500V60"); s("M420 60H520M420 60A50 50 0 0 0 520 60")
    s("M60 245H130M210 245H280"); s("M130 245L200 205")
    s("M360 245H430M510 245H580"); s("M430 245H510")
    for x, y in ((130, 245), (210, 245), (430, 245), (510, 245), (130, 405), (210, 405)):
        p.circle(x, y, 7, WHITE, 4)
    s("M60 405H123M217 405H280"); s("M125 385H215M170 385V358M145 358H195")
    s("M370 390H570")
    save("s1-symbols-v2.svg", p)

    for name, two, title in (("s1-diagram-buzzer.svg", False, "A circuit diagram: a battery, an open switch and a buzzer joined in one loop"),
                             ("s1-alarm-diagram.svg", True, "Circuit diagram of the door alarm: a battery, a key switch, a door switch and a buzzer in one loop")):
        p = Pic(title)
        s = lambda d, w=5: p.path(d, INK, sw=w)
        s("M340 350H520V275M520 185V110H295")
        if two:   # + on the left, so that the order is: key switch, door switch, buzzer
            s("M230 110H100V195M100 265V350H270")
            s("M100 195L60 255"); p.circle(100, 195, 7, WHITE, 4); p.circle(100, 265, 7, WHITE, 4)
            s("M230 80V140M275 80V140", 4); s("M250 95V125M295 95V125", 8)
            p.text(210, 92, "+", 30, True)
        else:     # + on the right, so that the order is: buzzer, switch
            s("M230 110H100V350H270")
            s("M250 80V140M295 80V140", 4); s("M230 95V125M275 95V125", 8)
            p.text(315, 92, "+", 30, True)
        s("M255 110H270", 2)
        s("M520 185H495V200M520 275H495V260"); s("M495 180V280"); s("M495 180A50 50 0 0 0 495 280")   # the buzzer
        s("M270 350L328 308"); p.circle(270, 350, 7, WHITE, 4); p.circle(340, 350, 7, WHITE, 4)
        p.text(262, 55, "Battery", 26, True)
        p.text(385, 240, "Buzzer", 26, True)
        p.text(305, 405, "Door switch" if two else "Switch", 26, True)
        if two:
            p.text(180, 238, "Key switch", 26, True)
        save(name, p)
    print("done")


main()
