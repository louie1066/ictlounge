"""Draws the lesson pictures of the AI course (images/ai-course/*.svg, 640 x 480) and its section pictures (480 x 340), and puts
the section pictures in content/ai-course/course.json (or in $AI_OUT/course.json). Run it after make_ai_course.py.
Never edit the SVG files: change these scripts and run this one again. The drawings it uses are in ai_art_lib.py.
A redrawn picture gets a new file name (-2, -3 and so on), so browsers do not keep showing the old one."""
import importlib
import json
import os
import pathlib

from ai_art_lib import *

COURSE_DIR = pathlib.Path(os.environ.get("AI_OUT", ROOT / "content" / "ai-course"))


def around():
    s = Sheet("Four everyday uses of AI: face unlock, a junk mail filter, video suggestions and a travel time guess")
    for x, y, tone, name in ((16, 16, "blue", "Face unlock"), (326, 16, "amber", "Junk mail filter"), (16, 246, "green", "Video suggestions"), (326, 246, "purple", "Travel time guess")):
        s.add(panel(x, y, 298, 218, tone), pill(x + 149, y + 192, name, tone, 21))
    # face unlock
    s.add(G(165, 96, .8, phone(boxed(girl(), 80, 136, 8, .74, 0) + L("M-36 -44V-58H-22M36 -44V-58H22M-36 44V58H-22M36 44V58H22", "#2360d8", 5) + L("M-36 6H36", "#3fc06b", 4))), G(232, 140, 1, tick(20)), spark(92, 66), spark(238, 60, .8))
    # junk mail
    s.add(G(384, 62, .8, envelope("blue")), G(384, 134, .8, envelope("red")), arrow(430, 58, 504, 58, "green"), arrow(430, 140, 508, 140, "red"), G(548, 64, .82, tray()), G(548, 136, .95, bin_()), G(466, 97, .4, nibble()))
    # videos
    s.add(G(165, 324, .98, tv(G(-52, -4, 1, scene(58, 76)) + G(8, -23, 1, scene(52, 36, True)) + G(8, 19, 1, scene(52, 36, True)) + G(64, -23, 1, scene(46, 36, True)) + G(64, 19, 1, scene(46, 36, True)), 206, 118)))
    # travel time
    s.add(SH(P("M362 276L426 262L492 276L558 262L592 270V388L558 380L492 394L426 380L362 394Z", v("#e8f8ea", "#bfe6c6"))), L("M426 262V380M492 276V394M558 262V380", "#ffffff", 3), L("M372 350Q440 320 470 346T584 300", "#ffffff", 14), L("M388 366Q410 300 456 332T556 306", "#6d35d9", 7),
          C(388, 366, 9, "#ffffff", "#6d35d9", 5), G(556, 288, 1, SH(P("M0 20Q-20 -4 -16 -16A17 17 0 0 1 16 -16Q20 -4 0 20Z", v("#ef5b5b", "#b91c1c"))) + C(0, -11, 6, "#fff")), G(434, 288, 1, tag(0, 0, "18 min", 20)), G(494, 356, .42, car()))
    s.save("ai-around-you-2.svg")


def program_or_ai():
    s = Sheet("A written rule runs a lamp timer, but AI finds a pattern in many examples")
    s.add(panel(16, 16, 298, 448, "amber"), panel(326, 16, 298, 448, "blue"), pill(165, 48, "Just a program", "amber", 21), pill(475, 48, "Learns from examples", "blue", 21))
    s.add(card(40, 82, 250, 82), T(165, 116, "Rule: at 7 o'clock,", 21), T(165, 144, "turn the lamp on.", 21), arrow(165, 172, 165, 206, "amber"))
    s.add(G(92, 312, 1.25, clock(32, 7, 0)), G(212, 292, 1.05, lamp()), table_top(48, 356, 236), T(165, 410, "A person wrote", 21), T(165, 436, "the rule", 21))
    r = [(cat(), -4), (dog(), 3), (cat(("#c4cddb", "#8c95a5")), 2), (dog(("#f0d3a8", "#c79a5e")), -3), (cat(("#6b6470", "#3a2f38")), 4), (dog(("#8a5a34", "#5f3a1c")), -2)]
    for i, (a, rot) in enumerate(r):
        s.add(G(390 + (i % 3) * 86, 116 + (i // 3) * 76, 1.05, photo(G(0, -4, .62, a), 74, 66, rot)))
    s.add(arrow(475, 236, 475, 266, "blue"), G(475, 322, .78, nibble("think")), spark(540, 296), spark(414, 312, .7), arrow(475, 360, 475, 386, "blue"), tag(475, 406, "That is a cat", 21, tone="green"), T(475, 451, "Nobody wrote the rule", 20))
    s.save("program-or-ai-2.svg")


def timeline():
    s = Sheet("A timeline of AI from Turing's question in 1950 to popular chat assistants in 2022", "blue")
    s.add(pill(320, 36, "A very short history of AI", "blue", 23), R(64, 70, 12, 396, v("#6ba3ea", "#6d35d9", "#c92a2a"), 6))
    early = SH(R(-26, -26, 52, 44, v("#8391a8", "#475569"), 4)) + "".join(C(-15 + i * 10, -14, 3.4, c) for i, c in enumerate(("#ffd34d", "#3ecf63", "#ff6b61", "#ffd34d"))) + R(-18, -4, 36, 5, "#dfe6f0") + R(-18, 5, 24, 5, "#dfe6f0") + C(20, -20, 13, "#6d35d9", "#fff", 2) + T(20, -14, "?", 18, True, "#fff")
    knight = SH(P("M-18 26Q-20 6 -6 -4Q-14 0 -22 -2Q-22 -14 -8 -22L-6 -32L4 -24Q24 -16 20 26Z", v("#4a5b78", "#16213a")) + R(-24, 24, 48, 9, "#16213a", 3)) + C(-4, -14, 2.6, "#fff")
    snap = photo(G(0, -4, .5, cat()), 58, 54) + G(14, 24, 1, R(-17, -9, 34, 18, "#15803d", 5) + T(0, 5, "cat", 14, True, "#fff"))
    team = G(-17, 2, .8, peep("#2a7de1", "b", "black")) + G(17, 2, .8, peep("#e8772e", "a", "red")) + G(0, 10, .9, peep("#0f8a80", "d"))
    for i, (year, a, b, art, k, tone) in enumerate((("1950", "Turing asks:", "can machines think?", early, .9, "blue"), ("1956", "Dartmouth summer", "project on AI", team, .95, "teal"), ("1997", "A computer beats", "the chess champion", knight, .92, "amber"),
                                                 ("2012", "Big leap in", "naming photos", snap, .9, "green"), ("2022", "Chat assistants", "become popular", nibble(), .5, "red"))):
        y = 106 + i * 80
        s.add(panel(124, y - 34, 494, 68, tone, 18), disc(70, y, 37, tone, art, k), pill(190, y, year, tone, 24, 98, 42), T(260, y - 5, a, 22, True, INK, "start"), T(260, y + 21, b, 22, False, INK, "start"))
    s.save("ai-timeline-2.svg")


def private():
    s = Sheet("Keep passwords, addresses, phone numbers and photos of people private, and ask AI about topics instead")
    s.add(panel(16, 16, 298, 448, "red"), panel(326, 16, 298, 448, "green"), pill(165, 46, "Keep private", "red", 22), pill(475, 46, "Safe to ask", "green", 22))
    s.add(G(165, 132, .92, shield(G(0, -2, 1, lock()))), G(475, 134, .95, nibble()), spark(416, 104), spark(538, 116, .8))
    for i, (t, art, k) in enumerate((("Passwords", key(), .66), ("Home address", house(), .6), ("Phone numbers", handset(), .72), ("Photos of people", face(girl(), 24, "red"), .84))):
        y = 228 + i * 58
        s.add(card(34, y - 24, 262, 48), G(66, y, k, art), T(102, y + 7, t, 20, True, INK, "start"))
    for i, (t, art, k) in enumerate((("How do bees live?", bee(), .66), ("A Moon quiz", moon(), .62), ("Book club ideas", book("#6d35d9"), .5), ("What is AI?", ask("blue"), .62))):
        y = 228 + i * 58
        s.add(card(344, y - 24, 262, 48), G(376, y, k, art), T(408, y + 7, t, 20, True, INK, "start"))
    s.save("keep-private-2.svg")


def section_pictures():
    """{section number: the "picture" entry for course.json}. Sections 2 to 10 are in their own modules."""
    out = {}

    def add(number, name, pic):
        pic.save(name)
        out[number] = {"src": f"ai-course/{name}", "width": W, "height": H, "alt": pic.title}

    s = Sheet("Nibble, a small chat bubble with two eyes at the help desk of a library, with a phone, an envelope and a photo around it", "blue", (W, H))
    s.add(shelf(20, 92, 132, 4), shelf(20, 172, 132, 9), shelf(328, 92, 132, 6), shelf(328, 172, 132, 2), C(240, 150, 126, halo("#ffffff", .95)), G(240, 172, 1.9, nibble()), spark(150, 60, 1.2), spark(330, 212, 1.1), table_top(0, 266, 480), R(0, 278, 480, 62, v("#c08a55", "#8a5a30")),
          G(64, 222, .56, phone(boxed(girl(), 80, 150, 8, .8, 0))), G(408, 236, .9, envelope("amber")), G(352, 236, .9, photo(G(0, -4, .5, cat()), 66, 60, -8)), pill(240, 306, "AI Help Desk", "blue", 24))
    add(1, "section-1-what-is-ai-2.svg", s)
    for module in section_modules():
        module.section_picture(add)
    return out


def section_modules():
    """make_ai_diagrams_s2.py to _s10.py: each has draw() (its lesson pictures) and section_picture(add)."""
    here = pathlib.Path(__file__).resolve().parent
    return [importlib.import_module(f"make_ai_diagrams_s{n}") for n in range(2, 11) if (here / f"make_ai_diagrams_s{n}.py").exists()]


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for draw in (around, program_or_ai, timeline, private):
        draw()
    for module in section_modules():
        module.draw()
    pictures = section_pictures()
    path = COURSE_DIR / "course.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for section in data["sections"]:
        if section["number"] in pictures:
            section["picture"] = pictures[section["number"]]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{OUT}: lesson pictures and {len(pictures)} section picture(s) written")
