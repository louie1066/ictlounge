#!/usr/bin/env python3
"""Draws the overview picture for each IGCSE Computer Science unit (images/units/<unit>-overview.svg).

Same look and helpers as the ICT practical unit pictures (scripts/make_practical_overviews.py):
480x360 (4:3), pale blue gradient with dots, navy outlines, orange accent, white cards, text 17px or larger.
Run from the repository root:
    python3 scripts/make_cs_overviews.py      (prints the alt text for content/units/images.json)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_practical_overviews import (OUT, HEAD, TAIL, INK, ORANGE, BLUE, YELLOW, GREEN, SKY, GREY, GREY2, PALE,
                                      rect, card, line, text_lines, text, circle, path, arrow, window)


def monitor(x, y, w=110, h=76):
    """A small desktop computer: screen on a stand."""
    return (card(x, y, w, h, "#fff", 6) + rect(x + 8, y + 8, w - 16, h - 16, "#bfe0f5", None, 0, 3)
            + rect(x + w / 2 - 8, y + h, 16, 14, GREY2, INK, 2.2, 0) + rect(x + w / 2 - 30, y + h + 14, 60, 8, GREY2, INK, 2.2, 3))


# ---------------------------------------------------------------- the ten pictures
def data_representation():
    g = card(24, 34, 196, 132, "#fff", 10) + text(122, 66, "Binary", 18, BLUE)
    for i, b in enumerate("10110110"):
        g += rect(36 + i * 22, 82, 20, 32, ORANGE if b == "1" else "#fff", INK, 2.2, 4)
        g += text(46 + i * 22, 105, b, 17, "#fff" if b == "1" else INK)
    g += text(122, 150, "= 182 = B6", 19, INK)
    # pixel picture
    g += card(244, 34, 212, 132, "#fff", 10) + text(350, 66, "Images", 18, BLUE)
    cols = [YELLOW, SKY, SKY, GREEN, SKY, YELLOW, GREEN, GREEN, SKY, GREEN, GREEN, GREEN, GREEN, GREEN, ORANGE, GREEN]
    for i, c in enumerate(cols):
        g += rect(306 + (i % 8) * 11, 80 + (i // 8) * 11 * 2, 11, 22, c, INK, 1, 0)
    g += text(350, 150, "pixels", 17, INK, 400)
    # sound wave with samples
    g += card(24, 186, 432, 140, "#fff", 10) + text(240, 216, "Sound and text", 18, BLUE)
    g += path("M44,272 C74,226 104,226 134,272 S194,318 224,272", stroke=BLUE, sw=3.6)
    for x, y in [(54, 256), (74, 238), (94, 236), (114, 248), (134, 272), (154, 293), (174, 306), (194, 299), (214, 282)]:
        g += line(x, 302, x, y, ORANGE, 3) + circle(x, y, 4, ORANGE, None)
    g += card(258, 236, 80, 64, PALE, 8) + text(298, 276, "A", 30, INK)
    g += arrow(344, 268, 368, 268)
    g += text(408, 276, "65", 24, ORANGE)
    return g, ("Illustration of data representation: the binary number 10110110 shown as eight bits, equal to 182 "
               "in denary and B6 in hexadecimal, a picture made of coloured pixels, a sound wave with sample points, "
               "and the letter A stored as the character code 65.")


def data_transmission():
    g = monitor(24, 64) + monitor(346, 64)
    g += line(134, 104, 346, 104, GREY2, 4)
    for i, x in enumerate((156, 216, 276)):
        g += card(x, 84, 46, 40, [YELLOW, SKY, GREEN][i], 6) + text(x + 23, 110, str(i + 1), 18, INK)
    g += arrow(152, 150, 330, 150) + text(240, 182, "Packets", 19, INK)
    # padlock: encryption
    g += card(52, 214, 150, 118, "#fff", 10)
    g += path("M106,262 L106,248 A21,21 0 0 1 148,248 L148,262", stroke=INK, sw=5)
    g += rect(96, 262, 62, 46, YELLOW, INK, 2.6, 6) + circle(127, 280, 5, INK, None) + rect(125, 282, 4, 14, INK, None, 0, 1)
    g += text(127, 326, "Encryption", 17, INK)
    # parity check
    g += card(232, 214, 222, 118, "#fff", 10) + text(343, 244, "Error check", 17, BLUE)
    for i, b in enumerate("1011001"):
        g += rect(250 + i * 22, 258, 20, 30, "#fff", INK, 2, 4) + text(260 + i * 22, 280, b, 17, INK)
    g += rect(406, 258, 22, 30, ORANGE, INK, 2, 4) + text(417, 280, "0", 17, "#fff")
    g += path("M318,312 L330,322 L352,300", stroke=GREEN, sw=5) + text(392, 320, "parity", 17, INK, 400)
    return g, ("Illustration of data transmission: two computers joined by a cable, with numbered packets travelling "
               "between them, a padlock for encryption, and a byte with a parity bit and a green tick for error checking.")


def hardware():
    # CPU chip in the centre with pins
    g = ""
    for i in range(5):
        g += line(196 + i * 22, 74, 196 + i * 22, 90, INK, 3) + line(196 + i * 22, 194, 196 + i * 22, 210, INK, 3)
        g += line(170, 98 + i * 22, 186, 98 + i * 22, INK, 3) + line(294, 98 + i * 22, 310, 98 + i * 22, INK, 3)
    g += card(186, 90, 108, 104, "#2b4a68", 8) + rect(204, 108, 72, 68, BLUE, "#9fc3e0", 2, 4) + text(240, 150, "CPU", 20, "#fff")
    # RAM stick
    g += card(26, 52, 124, 50, "#2f9e6e", 4) + "".join(rect(36 + i * 27, 62, 20, 28, "#1f3b57", None, 0, 2) for i in range(4))
    g += "".join(rect(30 + i * 8, 102, 5, 8, YELLOW, None, 0, 0) for i in range(15)) + text(88, 134, "RAM", 18, INK)
    # hard disk
    g += card(26, 170, 124, 120, "#e8eef4", 8) + circle(88, 226, 40, "#cfd9e3", INK, 2.6) + circle(88, 226, 8, INK, None)
    g += line(132, 186, 98, 226, INK, 4) + text(88, 316, "Storage", 18, INK)
    # router
    g += card(330, 214, 124, 56, "#fff", 10) + "".join(circle(352 + i * 18, 242, 5, GREEN if i < 3 else GREY2, None) for i in range(5))
    g += line(352, 214, 342, 174, INK, 4) + line(432, 214, 442, 174, INK, 4) + text(392, 300, "Router", 18, INK)
    # input and output: keyboard and speaker
    g += card(330, 52, 124, 60, "#fff", 8) + "".join(rect(340 + (i % 6) * 18, 62 + (i // 6) * 15, 14, 11, GREY, None, 0, 2) for i in range(18))
    g += text(392, 138, "Input", 18, INK)
    g += text(240, 244, "Fetch, decode,", 17, INK) + text(240, 266, "execute", 17, INK)
    return g, ("Illustration of computer hardware: a CPU chip in the centre, surrounded by a RAM module, a hard disk "
               "for storage, a keyboard for input and a router for networks, with the words fetch, decode, execute.")


def software():
    g = window(24, 34, 250, 176)
    for i, (c, t) in enumerate([(BLUE, "W"), (GREEN, "X"), (ORANGE, "P"), (YELLOW, "")]):
        g += rect(44 + i * 56, 76, 42, 42, c, INK, 2.2, 8) + (text(65 + i * 56, 104, t, 18, "#fff") if t else
                                                               path(f"M{56 + i * 56},{90} L{76 + i * 56},{90} M{56 + i * 56},{100} L{70 + i * 56},{100}", stroke=INK, sw=3))
    g += rect(36, 176, 226, 24, PALE, None, 0, 4) + text(149, 194, "Operating system", 17, INK)
    g += text(149, 156, "Applications", 17, BLUE)
    # source code to machine code
    g += card(300, 34, 156, 176, "#1f3b57", 10) + text(378, 70, "&lt;/&gt;", 24, YELLOW)
    g += text_lines(318, 96, [90, 110, 70, 100], 18, "#9fc3e0", 5)
    g += arrow(378, 216, 378, 252)
    g += card(254, 258, 202, 74, "#fff", 10) + text(355, 290, "Translator", 17, BLUE) + text(355, 318, "01101001", 19, ORANGE)
    g += card(24, 232, 206, 100, "#fff", 10) + text(127, 262, "Interrupt!", 19, ORANGE)
    g += path("M60,300 L96,282 L96,292 L196,292 L196,308 L96,308 L96,318 Z", YELLOW, INK, 2.4)
    return g, ("Illustration of software: a window with application icons running on the operating system, program "
               "code passing through a translator to become machine code 01101001, and an interrupt signal.")


def the_internet_and_its_uses():
    # globe
    g = circle(110, 128, 82, "#bfe0f5", INK, 2.6)
    g += path("M28,128 L192,128 M110,46 C66,90 66,166 110,210 M110,46 C154,90 154,166 110,210 M44,88 L176,88 M44,168 L176,168", stroke=BLUE, sw=2.4)
    g += text(110, 240, "Internet", 18, INK)
    # browser with https address bar
    g += window(218, 34, 238, 150) + rect(232, 66, 210, 26, PALE, INK, 2, 13)
    g += path("M246,82 L246,78 A5,5 0 0 1 256,78 L256,82", stroke=GREEN, sw=2.4) + rect(243, 80, 16, 10, GREEN, None, 0, 2)
    g += text(266, 85, "https://", 17, INK, 400, "start")
    g += text_lines(236, 112, [180, 150, 190, 120], 15, GREY, 5)
    g += arrow(196, 128, 214, 112)
    # cookie, digital currency, shield
    g += card(30, 262, 130, 76, "#fff", 10) + circle(68, 300, 24, "#e3b779", INK, 2.6)
    g += "".join(circle(x, y, 3.6, "#6b4423", None) for x, y in [(60, 290), (74, 296), (64, 310), (78, 308)]) + text(122, 306, "Cookie", 17, INK, 400)
    g += card(178, 206, 130, 132, "#fff", 10)
    g += "".join(rect(196 + i * 32, 232 + (i % 2) * 18, 26, 26, YELLOW, INK, 2.2, 4) for i in range(3))
    g += line(222, 245, 228, 254, INK, 2.4) + line(254, 263, 260, 254, INK, 2.4) + text(243, 316, "Blockchain", 17, INK)
    g += card(326, 206, 130, 132, "#fff", 10)
    g += path("M391,226 L425,238 L425,264 C425,288 408,302 391,310 C374,302 357,288 357,264 L357,238 Z", GREEN, INK, 2.6)
    g += path("M376,264 L388,276 L408,252", stroke="#fff", sw=5) + text(391, 330, "Security", 17, INK)
    return g, ("Illustration of the internet and its uses: a globe for the internet, a web browser with an https "
               "address and a padlock, a cookie, a chain of blocks for blockchain, and a green shield for cyber security.")


def automated_and_emerging_technologies():
    # sensor -> microprocessor -> actuator
    labels = [("Sensor", SKY), ("Micro-\nprocessor", BLUE), ("Actuator", ORANGE)]
    for i, (t, c) in enumerate(labels):
        x = 24 + i * 152
        g = "" if i == 0 else g
        g += card(x, 36, 128, 84, "#fff", 10) + rect(x, 36, 128, 12, c, None, 0, 0)
        parts = t.split("\n")
        for k, p in enumerate(parts):
            g += text(x + 64, 82 + k * 22 - (10 if len(parts) > 1 else 0), p, 17, INK)
        if i < 2:
            g += arrow(x + 132, 78, x + 148, 78)
    # robot arm
    g += rect(40, 284, 120, 24, GREY2, INK, 2.6, 4) + circle(100, 276, 16, YELLOW, INK, 2.6)
    g += path("M100,276 L150,190 L220,180", stroke=INK, sw=16) + path("M100,276 L150,190 L220,180", stroke=YELLOW, sw=10)
    g += circle(150, 190, 9, "#fff", INK, 2.6) + path("M220,166 L246,166 M220,194 L246,194 M220,166 L220,194", stroke=INK, sw=5)
    g += text(100, 336, "Robot", 17, INK)
    # AI: a brain-like network of nodes
    g += card(286, 150, 170, 186, "#fff", 10) + text(371, 180, "AI", 22, BLUE)
    nodes = [(316, 216), (316, 266), (316, 316), (371, 236), (371, 296), (426, 266)]
    for a in nodes[:3]:
        for b in nodes[3:5]:
            g += line(a[0], a[1], b[0], b[1], GREY2, 2.4)
    g += line(371, 236, 426, 266, GREY2, 2.4) + line(371, 296, 426, 266, GREY2, 2.4)
    g += "".join(circle(x, y, 10, ORANGE if (x, y) == (426, 266) else SKY, INK, 2.2) for x, y in nodes)
    return g, ("Illustration of automated and emerging technologies: a sensor sending data to a microprocessor, "
               "which controls an actuator, a yellow robot arm, and a network of connected points for artificial intelligence.")


def algorithm_design_and_problem_solving():
    cx = 150
    g = f'<rect x="{cx - 56}" y="20" width="112" height="40" rx="20" fill="{GREEN}" stroke="{INK}" stroke-width="2.6"/>' + text(cx, 46, "Start", 17, "#fff")
    g += arrow(cx, 62, cx, 84)
    g += path(f"M{cx - 66},88 L{cx + 76},88 L{cx + 64},128 L{cx - 78},128 Z", "#fff") + text(cx, 114, "INPUT x", 17, INK)
    g += arrow(cx, 130, cx, 152)
    g += path(f"M{cx},156 L{cx + 72},196 L{cx},236 L{cx - 72},196 Z", YELLOW) + text(cx, 202, "x &gt; 0?", 17, INK)
    g += arrow(cx, 238, cx, 262) + text(cx + 16, 256, "Yes", 17, INK, 400, "start")
    g += rect(cx - 66, 266, 132, 40, "#fff", INK, 2.6, 4) + text(cx, 292, "total + x", 17, INK)
    g += path(f"M{cx - 72},196 L{cx - 118},196 L{cx - 118},330 L{cx - 4},330", stroke=GREY2, sw=3) + text(cx - 112, 186, "No", 17, INK, 400, "start")
    g += arrow(cx, 308, cx, 314) + f'<rect x="{cx - 50}" y="316" width="100" height="34" rx="17" fill="{ORANGE}" stroke="{INK}" stroke-width="2.6"/>' + text(cx, 339, "Stop", 17, "#fff")
    # trace table
    g += card(286, 48, 170, 176, "#fff", 8) + text(371, 78, "Trace table", 17, BLUE)
    g += rect(296, 90, 150, 28, "#e5e7eb", INK, 1.6, 0) + text(333, 110, "x", 17, INK) + text(408, 110, "total", 17, INK)
    for r, (a, b) in enumerate([("4", "4"), ("2", "6"), ("5", "11")]):
        y = 118 + r * 30
        g += rect(296, y, 75, 30, "#fff", INK, 1.6, 0) + rect(371, y, 75, 30, "#fff", INK, 1.6, 0)
        g += text(333, y + 21, a, 17, INK, 400) + text(408, y + 21, b, 17, INK, 400)
    g += card(286, 250, 170, 86, "#fff", 8) + text(371, 280, "Test data", 17, BLUE)
    g += text(371, 314, "5  0  -3", 19, ORANGE)
    return g, ("Illustration of algorithm design: a flowchart with start, input, a decision diamond asking if x is "
               "greater than 0, a process and stop, next to a trace table with columns x and total and a box of test data.")


def programming():
    g = window(24, 30, 280, 210)
    code = [("total", BLUE, " = 0"), ("FOR", ORANGE, " i = 1 TO 5"), ("  total", BLUE, " = total + i"),
            ("NEXT", ORANGE, " i"), ("OUTPUT", ORANGE, " total")]
    for i, (k, c, rest) in enumerate(code):
        y = 84 + i * 30
        g += text(40, y, str(i + 1), 17, GREY2, 400, "start")
        g += f'<text x="66" y="{y}" font-size="17" font-weight="700" fill="{c}">{k}<tspan fill="{INK}" font-weight="400">{rest}</tspan></text>'
    # array
    g += card(24, 262, 280, 76, "#fff", 10) + text(70, 290, "Array", 17, BLUE)
    for i, v in enumerate(["7", "3", "9", "4", "1"]):
        g += rect(112 + i * 36, 274, 34, 34, PALE, INK, 2, 3) + text(129 + i * 36, 297, v, 17, INK)
        g += text(129 + i * 36, 328, str(i), 17, GREY2, 400)
    # variable box and output
    g += card(326, 30, 130, 120, "#fff", 10) + text(391, 62, "Variable", 17, BLUE)
    g += rect(346, 78, 90, 50, YELLOW, INK, 2.6, 6) + text(391, 110, "15", 22, INK)
    g += card(326, 170, 130, 168, "#1f3b57", 10) + text(391, 202, "Output", 17, YELLOW)
    g += text(346, 238, "&gt; 15", 19, "#fff", 400, "start")
    g += path("M346,262 L362,262", stroke="#9fc3e0", sw=3)
    g += arrow(306, 130, 322, 120)
    return g, ("Illustration of programming: a code window with a count-controlled FOR loop that adds up a total, "
               "a variable box holding 15, an array of five numbers with index 0 to 4, and output showing 15.")


def databases():
    g = card(24, 34, 300, 214, "#fff", 8)
    heads = ["ID", "Name", "Age"]
    widths = [72, 134, 94]
    x = 24
    for h, w in zip(heads, widths):
        g += rect(x, 34, w, 40, "#e5e7eb", INK, 1.6, 0) + text(x + w / 2, 60, h, 17, INK)
        x += w
    rows = [("101", "Ana", "13"), ("102", "Ben", "14"), ("103", "Chen", "13"), ("104", "Dev", "15")]
    for r, row in enumerate(rows):
        x = 24
        for v, w in zip(row, widths):
            g += rect(x, 74 + r * 43, w, 43, ORANGE + "22" if r == 0 or r == 2 else "#fff", INK, 1.6, 0)
            g += text(x + w / 2, 102 + r * 43, v, 17, INK, 400)
            x += w
    # key above ID column
    g += circle(46, 282, 14, YELLOW, INK, 2.6) + circle(46, 282, 5, "#fff", INK, 2) + path("M60,282 L98,282 M86,282 L86,294 M96,282 L96,292", stroke=INK, sw=4)
    g += text(110, 290, "Primary key", 17, INK, 400, "start")
    # SQL card
    g += card(344, 34, 112, 214, "#1f3b57", 10)
    for i, (w, c) in enumerate([("SELECT", YELLOW), ("Name", "#fff"), ("FROM", YELLOW), ("Pupils", "#fff"), ("WHERE", YELLOW), ("Age=13", "#fff")]):
        g += text(400, 66 + i * 30, w, 17, c, 700 if c == YELLOW else 400)
    g += arrow(340, 160, 326, 160)
    g += text(344, 300, "SQL query", 17, BLUE, 700, "start")
    return g, ("Illustration of databases: a single table of pupils with ID, name and age fields, a key showing the "
               "ID field is the primary key, and an SQL query that selects names where the age is 13.")


def boolean_logic():
    def gate_and(x, y):
        return path(f"M{x},{y} L{x + 34},{y} A30,30 0 0 1 {x + 34},{y + 60} L{x},{y + 60} Z", "#fff")

    def gate_or(x, y):
        return path(f"M{x},{y} Q{x + 50},{y} {x + 76},{y + 30} Q{x + 50},{y + 60} {x},{y + 60} Q{x + 18},{y + 30} {x},{y} Z", "#fff")

    def gate_not(x, y):
        return path(f"M{x},{y} L{x + 52},{y + 26} L{x},{y + 52} Z", "#fff") + circle(x + 60, y + 26, 7, "#fff", INK, 2.6)

    g = card(24, 30, 248, 306, "#fff", 10)
    for y0 in (56, 156):
        g += text(40, y0 + 16, "A", 17, INK, 400, "start") + text(40, y0 + 56, "B", 17, INK, 400, "start")
        g += line(58, y0 + 10, 92, y0 + 10, INK, 3) + line(58, y0 + 50, 92, y0 + 50, INK, 3)
    g += gate_and(92, 56) + line(156, 86, 196, 86, INK, 3) + text(124, 92, "AND", 17, INK)
    g += gate_or(86, 156) + line(162, 186, 196, 186, INK, 3) + text(124, 192, "OR", 17, INK)
    g += text(40, 288, "A", 17, INK, 400, "start") + line(58, 282, 98, 282, INK, 3) + gate_not(98, 256) + line(165, 282, 196, 282, INK, 3)
    g += text(124, 246, "NOT", 17, INK)
    g += text(216, 92, "X", 19, ORANGE) + text(216, 192, "X", 19, ORANGE) + text(216, 288, "X", 19, ORANGE)
    # truth table for AND
    g += card(292, 30, 164, 222, "#fff", 8) + text(374, 58, "AND", 17, BLUE)
    for c, h in enumerate("ABX"):
        g += rect(302 + c * 48, 70, 48, 30, "#e5e7eb", INK, 1.6, 0) + text(326 + c * 48, 91, h, 17, INK)
    for r, row in enumerate(["000", "010", "100", "111"]):
        for c, v in enumerate(row):
            g += rect(302 + c * 48, 100 + r * 34, 48, 34, ORANGE + "22" if c == 2 and v == "1" else "#fff", INK, 1.6, 0)
            g += text(326 + c * 48, 123 + r * 34, v, 17, INK, 400)
    g += card(292, 272, 164, 64, PALE, 8) + text(374, 311, "X = A AND B", 17, INK)
    return g, ("Illustration of Boolean logic: the AND, OR and NOT logic gate symbols with inputs A and B and output X, "
               "next to the truth table for an AND gate and the logic expression X = A AND B.")


UNITS = {
    "data-representation": data_representation,
    "data-transmission": data_transmission,
    "hardware": hardware,
    "software": software,
    "the-internet-and-its-uses": the_internet_and_its_uses,
    "automated-and-emerging-technologies": automated_and_emerging_technologies,
    "algorithm-design-and-problem-solving": algorithm_design_and_problem_solving,
    "programming": programming,
    "databases": databases,
    "boolean-logic": boolean_logic,
}

if __name__ == "__main__":
    alts = {}
    for unit, fn in UNITS.items():
        body, alt = fn()
        (OUT / f"{unit}-overview.svg").write_text(HEAD + body + TAIL, encoding="utf-8")
        alts[unit] = {"file": f"{unit}-overview.svg", "alt": alt}
    print(json.dumps(alts, indent=2))
    print("wrote", len(alts), "pictures", file=sys.stderr)
