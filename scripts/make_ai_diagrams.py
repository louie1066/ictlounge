"""Draws the lesson diagrams of the AI course (images/ai-course/*.svg, 640 x 480) and its section pictures (480 x 340), and puts
the section pictures in content/ai-course/course.json (or in $AI_OUT/course.json). Run it after make_ai_course.py.
Never edit the SVG files: change this script and run it again, then python3 scripts/fix_arrows.py --fix images/ai-course/*.svg
Nibble is drawn as a small square chat bubble with two eyes (nibble())."""
import importlib
import json
import os
import pathlib

from section_pics_lib import AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, ROOT, WHITE, H, W, Pic

OUT = ROOT / "images" / "ai-course"
COURSE_DIR = pathlib.Path(os.environ.get("AI_OUT", ROOT / "content" / "ai-course"))


class Art(Pic):
    """A picture on its own white sheet (lesson diagrams), so it reads the same in light and dark mode."""

    def __init__(self, title, size=(640, 480)):
        super().__init__(title)
        self.size = size
        if size == (640, 480):
            self.rect(0, 0, 640, 480, ("#ffffff", "#ffffff"), 8, 0)

    def save(self, name):
        w, h = self.size
        s = self.svg().replace(f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"', f'viewBox="0 0 {w} {h}" width="{w}" height="{h}"')
        (OUT / name).write_text(s, encoding="utf-8")

    def nibble(self, x, y, s=1.0):
        """Nibble, 100 x 100 at s = 1, x, y the top left."""
        self.raw(f'<g transform="translate({x} {y}) scale({s})"><path d="M14 4H86Q96 4 96 14V68Q96 78 86 78H46L24 96V78H14Q4 78 4 68V14Q4 4 14 4Z" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<rect x="27" y="28" width="14" height="24" rx="7" fill="{INK}"/><rect x="59" y="28" width="14" height="24" rx="7" fill="{INK}"/></g>')


def around():
    a = Art("Four everyday uses of AI: face unlock, a junk mail filter, video suggestions and a travel time guess")
    for x, y, col in ((14, 14, BLUE), (326, 14, AMBER), (14, 246, GREEN), (326, 246, PURPLE)):
        a.rect(x, y, 300, 220, col, 14, 3)
    # face unlock
    a.rect(114, 34, 100, 148, WHITE, 16)
    a.circle(164, 96, 30, AMBER)
    a.circle(154, 90, 4, (INK, INK), 1); a.circle(174, 90, 4, (INK, INK), 1); a.path("M150 108q14 11 28 0", INK)
    a.tick(164, 156, 14)
    a.text(164, 216, "Face unlock", 22, True)
    # junk mail filter
    for k, (yy, col) in enumerate(((42, WHITE), (90, WHITE), (138, RED))):
        xx = 356 if k < 2 else 472
        a.rect(xx, yy, 92, 40, col, 4)
        a.path(f"M{xx} {yy + 4}l46 22l46 -22", col[1])
    a.line("M368 152q14 18 92 6")
    a.text(518, 196, "junk", 18, True)
    a.text(476, 216, "Junk mail filter", 22, True)
    # video suggestions
    for k in range(3):
        xx = 34 + k * 90
        a.rect(xx, 290, 80, 64, WHITE, 8)
        a.poly([(xx + 30, 306), (xx + 30, 338), (xx + 56, 322)], GREEN, 3)
    a.text(164, 390, "Watch next?", 20)
    a.text(164, 448, "Video suggestions", 22, True)
    # travel time
    a.path("M360 366Q410 270 470 342T590 290", PURPLE[1], sw=7)
    a.circle(360, 366, 11, GREEN); a.circle(590, 290, 11, RED)
    a.rect(424, 260, 110, 40, WHITE, 10); a.text(479, 287, "18 min", 20, True)
    a.text(476, 448, "Travel time guess", 22, True)
    a.save("ai-around-you.svg")


def program_or_ai():
    a = Art("A written rule runs a lamp timer, but AI finds a pattern in many examples")
    a.rect(14, 14, 300, 452, GREY, 14, 3); a.rect(326, 14, 300, 452, BLUE, 14, 3)
    a.text(164, 52, "Just a program", 24, True); a.text(476, 52, "Learns from examples", 24, True)
    a.rect(44, 82, 240, 84, WHITE, 10)
    a.text(164, 116, "Rule: at 7 o'clock,", 20); a.text(164, 146, "turn the lamp on", 20)
    a.line("M164 174V236")
    a.poly([(134, 250), (194, 250), (214, 312), (114, 312)], AMBER)
    a.path("M164 312V372", LINE, sw=8); a.rect(124, 372, 80, 14, GREY, 5)
    a.text(164, 432, "A person wrote the rule", 19)
    for k in range(6):
        x, y = 356 + (k % 3) * 84, 80 + (k // 3) * 62
        a.rect(x, y, 70, 52, WHITE, 6)
        a.circle(x + 35, y + 30, 15, AMBER if k % 2 else GREEN)
        if k % 2:   # a dog: hanging ears
            a.path(f"M{x + 22} {y + 20}q-12 4 -8 22M{x + 48} {y + 20}q12 4 8 22", AMBER[1], sw=6)
        else:       # a cat: pointed ears
            a.path(f"M{x + 22} {y + 22}l-2 -15l13 8M{x + 48} {y + 22}l2 -15l-13 8", GREEN[1], sw=4)
        a.circle(x + 30, y + 28, 2.5, (INK, INK), 1); a.circle(x + 40, y + 28, 2.5, (INK, INK), 1)
    a.line("M476 210V250")
    a.rect(396, 262, 160, 56, PURPLE, 14); a.text(476, 297, "finds patterns", 20, True)
    a.line("M476 326V362")
    a.rect(390, 374, 172, 34, WHITE, 8); a.text(476, 397, "This is a cat", 19, True)
    a.text(476, 444, "Nobody wrote the rule", 19)
    a.save("program-or-ai.svg")


def timeline():
    a = Art("A timeline of AI from Turing's question in 1950 to popular chat assistants in 2022")
    a.text(320, 40, "A very short history of AI", 24, True)
    a.path("M108 76V436", LINE, sw=6)
    rows = (("1950", "Turing asks: can machines think?", BLUE), ("1956", "Dartmouth summer project on AI", PURPLE),
            ("1997", "Computer beats chess champion", AMBER), ("2012", "Big leap in naming photos", GREEN), ("2022", "Chat assistants become popular", RED))
    for i, (year, what, col) in enumerate(rows):
        y = 104 + i * 76
        a.circle(108, y, 13, col, 4)
        a.text(56, y + 7, year, 22, True)
        a.rect(146, y - 28, 470, 56, col, 10)
        a.text(166, y + 7, what, 21, anchor="start")
    a.save("ai-timeline.svg")


def private():
    a = Art("Keep passwords, addresses, phone numbers and photos of people private, and ask AI about topics instead")
    a.rect(14, 14, 300, 452, RED, 14, 3); a.rect(326, 14, 300, 452, GREEN, 14, 3)
    a.text(164, 54, "Keep private", 25, True); a.text(476, 54, "Safe to ask", 25, True)
    a.poly([(114, 80), (214, 80), (214, 132), (164, 172), (114, 132)], WHITE, 4)
    a.rect(146, 114, 36, 30, RED, 5); a.path("M153 114v-8a11 11 0 0 1 22 0v8", RED[1], sw=5)
    for i, t in enumerate(("Passwords", "Home address", "Phone numbers", "Photos of people")):
        y = 196 + i * 62
        a.rect(34, y, 260, 48, WHITE, 10); a.text(164, y + 31, t, 21)
    a.nibble(426, 76, 1.0)
    for i, t in enumerate(("How do bees live?", "A Moon quiz", "Book club ideas", "What is AI?")):
        y = 196 + i * 62
        a.rect(346, y, 260, 48, WHITE, 10); a.text(476, y + 31, t, 21)
    a.save("keep-private.svg")


def section_pictures():
    """{section number: the "picture" entry for course.json}. Sections 2 to 10 are in their own modules."""
    out = {}

    def add(number, name, pic):
        pic.save(name)
        out[number] = {"src": f"ai-course/{name}", "width": W, "height": H, "alt": pic.title}

    s = Art("Nibble, a small chat bubble with two eyes, among a phone, an envelope and a photo", (W, H))
    s.nibble(140, 66, 2.0)
    s.rect(30, 40, 76, 126, GREY, 14); s.rect(40, 54, 56, 92, BLUE, 5, 2); s.circle(68, 100, 17, AMBER)
    s.rect(356, 46, 100, 66, AMBER, 6); s.path("M356 52l50 34l50 -34", AMBER[1])
    s.rect(352, 176, 110, 86, WHITE, 8); s.circle(432, 200, 11, AMBER); s.poly([(362, 250), (394, 212), (416, 236), (430, 224), (452, 250)], GREEN, 3)
    s.rect(60, 282, 360, 44, PURPLE, 22); s.text(240, 312, "What is AI?", 24, True)
    add(1, "section-1-what-is-ai.svg", s)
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
