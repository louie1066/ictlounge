"""Draws the pictures of Chatbots Intermediate (images/chatbot-course-2/*.svg): lesson pictures (640 x 480) and section pictures
(480 x 340), and puts the section pictures in content/chatbot-course-2/course.json. Run it after make_chatbot2_course.py. Never
edit the SVG files: change this script and run it again. Biscuit and the small pieces come from make_chatbot_diagrams.py."""
import json

import ai_art_lib as art
from ai_art_lib import *
from make_chatbot_diagrams import biscuit, code, tile

art.OUT = ROOT / "images" / "chatbot-course-2"   # that import points it at Basic's folder, so set it again


def box(x, y, w, hh, rows, tone="blue", size=26, mono=False):   # a pale box centred on x, y with one or more lines of words
    c = TONES[tone]
    return SH(R(x - w / 2, y - hh / 2, w, hh, v(c[0], c[1]), 16, c[2], 3)) + "".join(T(x, y + size * .35 + (i - (len(rows) - 1) / 2) * size * 1.3, t, size, True, c[3], "middle", mono) for i, t in enumerate(rows))


def word(x, y, t, tone="grey", size=23, a="middle"):   # a plain coloured label
    return T(x, y, t, size, True, TONES[tone][3], a)


def score_rules():
    s = Sheet("The message play some music is checked against three rules, and play music wins", "blue")
    s.add(bubble(130, 18, 380, 64, ('"play some music"',), "none", "blue", 28, True), arrow(320, 94, 320, 144, "blue"))
    s.add(word(40, 180, "Rule", "grey", 24, "start"), word(500, 180, "Score", "grey", 24))
    for y, rule, score, win in ((194, "play", "1", 0), (282, "play game", "1", 0), (370, "play music", "2", 1)):
        tone = "green" if win else "grey"
        s.add(panel(24, y, 592, 78, tone, 16), T(48, y + 48, rule, 28, True, TONES[tone][3], "start"), num(500, y + 39, score, "green" if win else "grey", 27))
    s.add(pill(336, 409, "Wins", "green", 25, 110), G(578, 410, 1, tick(21)), G(72, 96, .9, biscuit("think")))
    s.save("score-the-rules.svg")


def many_words():
    s = Sheet("The words song, tune and music all lead to the main word music and one rule", "purple")
    for x, t in ((110, "song"), (320, "tune"), (530, "music")):
        s.add(tile(x, 54, t, "blue", 30, 150, 66))
    s.add(arrow(120, 100, 196, 180, "blue"), arrow(320, 100, 320, 180, "blue"), arrow(520, 100, 444, 180, "blue"))
    s.add(box(320, 228, 360, 72, ("Main word: music",), "purple", 30), arrow(320, 276, 320, 330, "purple"))
    s.add(panel(136, 342, 368, 118, "green"), word(320, 378, "One rule: music", "green", 24), tile(320, 420, "La la laaa!", "green", 28, 300, 52))
    s.add(G(70, 396, 1.0, biscuit()), G(560, 396, 1.3, note()))
    s.save("many-words-one-meaning.svg")


def letters():
    s = Sheet("pizza and piza share four letters, so the score is 0.8", "amber")
    top, low = (130, 225, 320, 415, 510), (175, 270, 365, 460)
    for a, b in ((0, 0), (1, 1), (2, 2), (4, 3)):
        s.add(L(f"M{top[a]} 114L{low[b]} 216", TONES["green"][2], 6))
    for i, t in enumerate("pizza"):
        s.add(tile(top[i], 76, t, "grey" if i == 3 else "green", 40, 72, 72))
    for x, t in zip(low, "piza"):
        s.add(tile(x, 254, t, "green", 40, 72, 72))
    s.add(card(40, 322, 560, 136, 20), T(320, 372, "4 shared letters divided by", 29), T(320, 420, "5 letters is 0.8", 34, True, TONES["green"][3]))
    s.add(G(64, 250, .85, biscuit("think")))
    s.save("letters-in-common.svg")


def threshold():
    s = Sheet("A number line from 0 to 1 where a score of 0.8 or more is a match", "teal")
    x = lambda n: 50 + 530 * n
    cut = x(.8)
    s.add(R(x(0), 232, cut - x(0), 28, v(*TONES["red"][:2]), 6, TONES["red"][2], 3), R(cut, 232, x(1) - cut, 28, v(*TONES["green"][:2]), 6, TONES["green"][2], 3))
    s.add(pill(200, 62, "No match", "red", 30), pill(540, 62, "Match", "green", 30))
    for px, lx, ly, t, tone in ((x(.4), 230, 156, "pasta 0.4", "red"), (x(.67), 385, 156, "car 0.67", "red"), (cut, 540, 156, "piza 0.8", "green"), (x(.86), 536, 366, "wether 0.86", "green")):
        s.add(L(f"M{lx:.0f} {ly}L{px:.0f} 246", TONES[tone][2], 3), tag(lx, ly, t, 24, 130 if len(t) < 10 else 168, tone), C(px, 246, 8, TONES[tone][2], "#ffffff", 3))
    s.add(L(f"M{cut:.0f} 260V294", INK, 5), word(cut, 324, "0.8", "grey", 30), word(x(0), 300, "0", "grey", 30), word(x(1), 300, "1", "grey", 30))
    s.add(G(110, 390, 1.1, biscuit()), T(290, 440, "Score", 26))
    s.save("threshold-line.svg")


def pizza_map():
    s = Sheet("A conversation map: Chat, then Size, then Topping, then back to Chat", "blue")
    s.add(box(320, 70, 190, 80, ("Chat",), "blue", 34), box(518, 360, 180, 80, ("Size",), "amber", 34), box(122, 360, 180, 80, ("Topping",), "green", 34))
    s.add(arrow(394, 120, 488, 306, "amber"), arrow(416, 360, 226, 360, "green"), arrow(150, 308, 246, 124, "blue"))
    s.add(tag(532, 196, "says pizza", 24, tone="amber"), tag(320, 408, "answers", 24, tone="green"), tag(104, 196, "order done", 24, tone="blue"))
    s.add(G(320, 236, 1.05, biscuit()))
    s.save("pizza-conversation-map.svg")


def two_steps():
    s = Sheet("The same message, large, gets a different reply at two different steps", "purple")
    for y, step, reply, tone in ((14, "chat", "Say pizza to order.", "blue"), (248, "size", "Which topping?", "amber")):
        s.add(panel(14, y, 612, 218, tone), pill(170, y + 40, f"At the step {step}", tone, 25))
        s.add(word(100, y + 96, "You say", "blue", 22), tile(100, y + 142, "large", "blue", 30, 130, 64), arrow(180, y + 142, 236, y + 142, "grey"))
        s.add(G(304, y + 146, .95, biscuit()), word(490, y + 66, "Biscuit says", "grey", 22), bubble(374, y + 90, 240, 92, (reply,), "left", tone, 24, True))
    s.save("same-word-two-steps.svg")


def check_answer():
    s = Sheet("A flowchart: ask, check the answer is in the list, then go on or give a hint and ask again", "green")
    s.add(box(240, 56, 320, 70, ("Ask: Small or large?",), "blue", 26), arrow(240, 100, 240, 146, "blue"))
    s.add(SH(P("M240 152L376 240L240 328L104 240Z", v("#fff8e6", "#ffd98a"), "#b45309", 3)), T(240, 232, "Is the answer", 23), T(240, 262, "in the list?", 23))
    s.add(arrow(240, 334, 240, 392, "green"), word(268, 370, "Yes", "green", 26, "start"), box(240, 436, 280, 70, ("Next question",), "green", 28))
    s.add(arrow(384, 240, 446, 240, "red"), word(414, 220, "No", "red", 26), box(540, 240, 170, 80, ("Give a", "hint"), "red", 26))
    s.add(L("M540 192V76Q540 56 520 56H432", TONES["red"][2], 8), head_at(414, 56, 180, "red"), word(520, 36, "ask again", "red", 23))
    s.add(G(540, 400, 1.05, biscuit("think")))
    s.save("check-the-answer.svg")


def leave_return():
    s = Sheet("A side question in the middle of an order, then back to the order question", "amber")
    s.add(pill(320, 40, "In the middle of an order", "purple", 27))
    s.add(word(562, 108, "User", "blue", 24), bubble(218, 80, 270, 68, ("Are you open?",), "right", "blue", 28, True))
    s.add(G(78, 212, 1.0, biscuit()), bubble(160, 180, 290, 68, ("We never close.",), "left", "green", 28, True))
    s.add(arrow(304, 266, 304, 340, "amber", 10), tag(466, 302, "back to the order", 24, tone="amber"))
    s.add(G(78, 396, 1.0, biscuit()), bubble(160, 360, 290, 80, ("Small or large?",), "left", "amber", 30, True))
    s.save("leave-and-return.svg")


def save_load():
    s = Sheet("Biscuit saves a line to memory.txt, and the next run loads it", "teal")
    s.add(G(82, 122, 1.15, biscuit()), arrow(160, 118, 302, 118, "green", 10), word(230, 92, "save", "green", 30))
    s.add(card(316, 30, 300, 176, 18), word(466, 78, "memory.txt", "teal", 30), code(356, 104, 220, ("Zoe|soup",), 32))
    s.add(arrow(466, 216, 466, 296, "blue", 10), word(442, 250, "load", "blue", 30, "end"), word(442, 282, "next run", "blue", 22, "end"))
    s.add(G(82, 382, 1.15, biscuit("wow")), bubble(170, 310, 440, 100, ("Welcome back, Zoe.",), "left", "blue", 33, True))
    s.save("save-and-load.svg")


def check_learn():
    s = Sheet("A new rule passes four checks into the rule book, or Biscuit says what is wrong", "purple")
    s.add(pill(186, 42, "A new rule", "blue", 27, 220), arrow(186, 74, 186, 120, "blue"))
    s.add(panel(20, 132, 332, 332, "purple"), word(186, 170, "Four checks", "purple", 27))
    for i, t in enumerate(("one word", "not known already", "not empty", "kind")):
        y = 216 + i * 66
        s.add(card(36, y - 28, 300, 56, 12), num(68, y, i + 1, "purple", 18), T(100, y + 9, t, 25, True, INK, "start"))
    s.add(arrow(360, 196, 438, 196, "green"), word(398, 172, "pass", "green", 25), G(530, 176, 2.0, book("#15803d")), word(530, 282, "Rule book", "green", 27))
    s.add(arrow(360, 390, 438, 390, "red"), word(398, 366, "fail", "red", 25), G(530, 424, .9, biscuit("think")), bubble(446, 298, 180, 38, ("Use one word.",), "down", None, 22, True))
    s.save("check-before-learning.svg")


def rules_then_ai():
    s = Sheet("A message goes to the rules first, and to the pretend AI only if no rule matches", "blue")
    s.add(box(200, 58, 250, 72, ("A message",), "blue", 30), arrow(200, 104, 200, 178, "blue"))
    s.add(box(200, 232, 250, 88, ("The rules", "go first"), "purple", 28))
    s.add(arrow(336, 232, 426, 232, "green"), word(380, 206, "match", "green", 24), box(530, 232, 180, 100, ("Rule's", "reply"), "green", 30))
    s.add(arrow(200, 286, 200, 372, "amber"), word(224, 336, "no match", "amber", 25, "start"), box(200, 426, 280, 80, ("Pretend AI",), "amber", 32))
    s.add(G(478, 408, 1.1, biscuit()), G(530, 82, 1.1, biscuit("think")))
    s.save("rules-first-then-ai.svg")


LESSON = [score_rules, many_words, letters, threshold, pizza_map, two_steps, check_answer, leave_return, save_load, check_learn, rules_then_ai]


def sections():
    out = {}

    def add(n, name, s):
        s.save(name)
        out[n] = {"src": f"chatbot-course-2/{name}", "width": 480, "height": 340, "alt": s.title}
    s = Sheet("Biscuit keeps score, and the rule with the most matching words wins", "blue", (W, H))
    s.add(card(32, 34, 260, 272, 18), T(162, 80, "Scores", 30, True, TONES["blue"][3]))
    for i, (t, n, tone) in enumerate((("cat", 0, "grey"), ("play game", 1, "grey"), ("play music", 2, "green"))):
        y = 134 + i * 66
        s.add(tile(130, y, t, tone, 24, 164, 52), num(246, y, n, tone, 23))
    s.add(G(390, 214, 1.45, biscuit()), G(388, 76, 1.0, star(34)), spark(320, 60))
    add(1, "section-1-match-like-a-pro.svg", s)
    s = Sheet("Biscuit takes a pizza order in three steps", "amber", (W, H))
    for i, (t, tone) in enumerate((("Size?", "blue"), ("Topping?", "purple"), ("Done!", "green"))):
        y = 34 + i * 100
        s.add(num(52, y + 36, i + 1, tone, 22), bubble(90, y, 190, 72, (t,), "none", tone, 30, True))
    s.add(G(388, 214, 1.5, biscuit("wow")), spark(380, 66, 1.3), spark(440, 100))
    add(2, "section-2-conversations-with-steps.svg", s)
    s = Sheet("Biscuit with a memory file and a bright new idea", "green", (W, H))
    s.add(G(106, 168, 2.2, paper(art=lines(-22, -12, (44, 34, 44, 28), 13, TONES["green"][2], 5))), tag(106, 298, "memory.txt", 25, tone="green"))
    s.add(G(262, 98, 1.35, bulb()), G(362, 222, 1.55, biscuit()), spark(428, 66, 1.3))
    add(3, "section-3-memory-teaching-ai.svg", s)
    path = ROOT / "content" / "chatbot-course-2" / "course.json"
    if not path.exists():
        print("course.json not found yet: section pictures drawn, but not added to it")
        return
    course = json.loads(path.read_text(encoding="utf-8"))
    for sec in course["sections"]:
        sec["picture"] = out[sec["number"]]
    path.write_text(json.dumps(course, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    for draw in LESSON:
        draw()
    sections()
    print(f"drew {len(LESSON)} lesson pictures and 3 section pictures")
