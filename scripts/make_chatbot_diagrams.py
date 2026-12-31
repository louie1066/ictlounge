"""Draws the pictures of Chatbots Basic (images/chatbot-course/*.svg): lesson pictures (640 x 480) and section pictures (480 x 340),
and puts the section pictures in content/chatbot-course/course.json. Run it after make_chatbot_course.py. Never edit the SVG files:
change this script and run it again. The drawing library is scripts/ai_art_lib.py; Biscuit is our own character.
A redrawn picture gets a new file name, so browsers do not keep showing the old one."""
import json

import ai_art_lib as art
from ai_art_lib import *

art.OUT = ROOT / "images" / "chatbot-course"


def biscuit(mood="happy"):   # about 100 x 118, centred on the face
    chips = "".join(E(x, y, a, b, "#5b3218", e=f' transform="rotate({r} {x} {y})"') for x, y, a, b, r in ((-30, -20, 6, 4.5, 20), (-6, -35, 6, 4.5, -15), (33, 14, 5.5, 4.5, 30), (-34, 16, 5, 4, -30), (6, 36, 6, 4, 10), (-17, 33, 4, 3, 0)))
    eyes = {"happy": R(-20, -17, 12, 21, INK, 6) + R(8, -17, 12, 21, INK, 6) + C(-13, -11, 3, "#fff") + C(15, -11, 3, "#fff"), "think": R(-17, -22, 12, 19, INK, 6) + R(11, -22, 12, 19, INK, 6) + C(-10, -17, 3, "#fff") + C(18, -17, 3, "#fff"),
            "wow": C(-14, -8, 9, "#fff", INK, 3) + C(14, -8, 9, "#fff", INK, 3) + C(-13, -7, 4, INK) + C(15, -7, 4, INK)}[mood]
    mouth = {"happy": L("M-11 13Q0 25 11 13", INK, 4.5), "think": L("M-7 18L9 15", INK, 4.5), "wow": E(0, 18, 6, 7, INK)}[mood]
    body = "M10 -47A48 48 0 1 0 47 -10Q36 -6 33 -17Q22 -14 22 -27Q9 -31 10 -47Z"   # a bite is missing at the top right
    return SH(L("M-16 -45L-22 -62", "#8a5a30", 5) + C(-23, -66, 7, rad("#ffe08a", "#f59e0b")) + P(body, v("#f3c98b", "#dfa35c", "#b9763a"), "#7d4a1f", 3)) + chips + eyes + mouth + C(-28, 10, 6, "#ff8f8f", e=' opacity=".5"') + C(28, 6, 5, "#ff8f8f", e=' opacity=".5"')


def code(x, y, w, rows, size=20):   # a dark code box, top left at x, y
    return SH(R(x, y, w, len(rows) * size * 1.5 + 22, v("#1d2b47", "#0f1a2e"), 12)) + "".join(T(x + 18, y + 14 + size + i * size * 1.5, t, size, True, "#e8f0fc", "start", True) for i, t in enumerate(rows))


def tile(x, y, t, tone="blue", size=22, w=None, hh=48):   # a pale word tile, centred
    c = TONES[tone]; w = w or tw(t, size) + 34
    return SH(R(x - w / 2, y - hh / 2, w, hh, v(c[0], c[1]), 10, c[2], 2.5)) + T(x, y + size * .35, t, size, True, c[3])


def finds():
    s = Sheet("The word pizza in a message leads to the pizza rule", "blue")
    s.add(card(150, 26, 460, 92, 20), P("M186 108L160 146L226 114Z", "#ffffff"), T(262, 82, "Do you like", 27, False), SH(R(346, 48, 104, 48, v("#ffe27a", "#f5b942"), 10)), T(398, 82, "pizza", 27), T(462, 82, "?", 27, False), G(82, 104, 1.1, biscuit("think")))
    s.add(arrow(398, 126, 398, 204, "amber"), pill(398, 236, "One of Biscuit's rules", "blue", 20), panel(60, 264, 520, 190, "amber"))
    s.add(T(196, 312, "Keyword", 22, True, TONES["amber"][3]), tile(196, 366, "pizza", "amber", 28, 170, 64), arrow(296, 366, 344, 366, "amber"), T(456, 312, "Reply", 22, True, TONES["green"][3]), tile(456, 366, "Save me a slice!", "green", 23, 216, 64))
    s.save("chatbot-finds-keyword.svg")


def plan_chat():
    s = Sheet("A chat plan with two columns: what you say and what Biscuit says", "purple")
    s.add(pill(190, 44, "You say", "blue", 24, 230), pill(454, 44, "Biscuit says", "amber", 24, 250), G(52, 408, .72, biscuit()))
    for i, (a, b) in enumerate((("(open the chat)", ("Hello, I am", "Biscuit.")), ("Zoe", ("Hi Zoe",)), ("bye", ("Bye Zoe",)))):
        y = 88 + i * 126
        s.add(num(190, y + 4, i + 1, "purple", 17), bubble(92, y + 22, 196, 70, (a,), "right", "blue", 23, True), arrow(306, y + 57, 336, y + 57, "grey", 7), bubble(352, y + 14, 226, 86, b, "left", "amber", 24, True))
    s.save("plan-a-chat.svg")


def ask_store():
    s = Sheet("Ask, store, reply: the three moves of a chat", "green")
    for x, n, t, tone in ((12, 1, "Ask", "blue"), (232, 2, "Store", "amber"), (452, 3, "Reply", "green")):
        s.add(panel(x, 40, 176, 396, tone), pill(x + 88, 84, t, tone, 26, 130), num(x + 26, 60, n, tone, 18))
    s.add(bubble(22, 138, 156, 76, ("Your name?",), "down", None, 23, True), G(100, 312, 1.15, biscuit("think")))
    s.add(tag(320, 160, "Zoe", 26), arrow(320, 192, 320, 236, "amber"), SH(P("M262 252H378V352Q378 362 368 362H272Q262 362 262 352Z", v("#ffe3a6", "#e8a94a"), "#85390a", 3)), T(320, 318, "Zoe", 30), T(320, 398, "name", 25, True, INK, "middle", True))
    s.add(bubble(468, 138, 144, 76, ("Hi Zoe",), "down", None, 25, True), G(540, 312, 1.15, biscuit()))
    s.add(arrow(192, 240, 228, 240, "grey", 7), arrow(412, 240, 448, 240, "grey", 7))
    s.save("ask-store-reply.svg")


def loop():
    s = Sheet("A chat loop that ends when the message is bye", "blue")
    s.add(SH(R(190, 34, 260, 76, v("#3f7be8", "#17409c"), 18)), T(320, 80, "Ask for a message", 25, True, "#fff"), arrow(320, 118, 320, 162, "blue"))
    s.add(SH(P("M320 166L452 240L320 314L188 240Z", v("#fff8e6", "#ffd98a"), "#b45309", 3)), T(320, 248, "Is it bye?", 26))
    s.add(arrow(456, 240, 500, 240, "red"), T(476, 222, "Yes", 23, True, TONES["red"][3]), SH(R(506, 202, 116, 76, v("#ef5b5b", "#a81818"), 38)), T(564, 249, "Stop", 26, True, "#fff"))
    s.add(arrow(320, 320, 320, 368, "green"), T(350, 350, "No", 23, True, TONES["green"][3]), SH(R(210, 374, 220, 76, v("#2f9a55", "#0f5c2c"), 18)), T(320, 421, "Reply", 26, True, "#fff"))
    s.add(L("M206 412H112Q90 412 90 390V94Q90 72 112 72H168", TONES["green"][2], 8), head_at(184, 72, 0, "green"), T(78, 244, "again", 22, True, TONES["green"][3], "end"), G(544, 390, 1.05, biscuit()))
    s.save("chat-loop.svg")


def first_match():
    s = Sheet("The first rule that matches wins, and the rest are skipped", "amber")
    s.add(bubble(120, 22, 400, 64, ('"a game with my cat"',), "none", "blue", 26, True), arrow(320, 94, 320, 124, "blue"))
    s.add(SH(R(40, 130, 560, 96, v("#edfcf2", "#b5ebc7"), 18, "#15803d", 4)), T(70, 189, 'if "cat"', 27, True, INK, "start", True), arrow(268, 180, 320, 180, "green"), T(336, 190, "Meow!", 30, True, TONES["green"][3], "start"), G(552, 178, 1.15, tick(22)))
    for y, a in ((246, 'elif "game"'), (354, "else")):
        s.add(O(.75, R(40, y, 560, 88, "#dfe5ee", 18, "#8391a8", 3)), T(70, y + 54, a, 27, True, "#475569", "start", True), tag(486, y + 44, "Skipped", 23))
    s.save("first-match-wins.svg")


def cleaning():
    s = Sheet("Cleaning a message in two steps", "teal")
    for i, (t, tone) in enumerate((("CAT, please!", "red"), ("cat, please!", "amber"), ("cat please", "green"))):
        y = 26 + i * 158
        s.add(SH(R(150, y, 340, 88, v(*TONES[tone][:2]), 18, TONES[tone][2], 3)), T(320, y + 56, t, 34, True, INK, "middle", True))
        if i < 2:
            s.add(arrow(320, y + 96, 320, y + 150, "teal"), tag(462 if i == 0 else 472, y + 122, ("lower()", "remove marks")[i], 22, tone="teal"))
    s.add(G(78, 392, 1.05, biscuit()), spark(520, 356, 1.2), spark(548, 392))
    s.save("clean-the-message.svg")


def part_word():
    s = Sheet("hi is part of the word this, but it is not one of the whole words", "purple")
    s.add(panel(18, 24, 292, 432, "amber"), panel(330, 24, 292, 432, "blue"), pill(164, 66, "Part of a word", "amber", 23), pill(476, 66, "Whole words", "blue", 23))
    s.add(card(60, 128, 208, 100, 16), R(131, 142, 58, 72, "#ffd34d", 8), T(164, 200, "this", 60, True, INK, "middle", True), T(164, 278, '"hi" in msg', 23, True, INK, "middle", True), pill(164, 356, "True", "green", 30, 150), T(164, 424, "Oops: a false alarm", 21))
    for x, y, t in ((410, 142, "i"), (540, 142, "like"), (410, 212, "this"), (540, 212, "hat")):
        s.add(tile(x, y, t, "blue", 26, 112, 56))
    s.add(T(476, 278, '"hi" in words', 23, True, INK, "middle", True), pill(476, 356, "False", "red", 30, 150), T(476, 424, "Right: no hi here", 21))
    s.save("part-or-word.svg")


def dictionary():
    s = Sheet("A dictionary with two pairs of keys and values", "blue")
    s.add(pill(320, 48, "my_rules", "purple", 28, 220), T(172, 124, "Key", 27, True, TONES["blue"][3]), T(462, 124, "Value", 27, True, TONES["green"][3]))
    for y, a, b, face_ in ((150, "cat", "Meow!", cat()), (304, "dog", "Woof!", dog())):
        s.add(panel(30, y, 580, 132, "grey"), SH(R(54, y + 24, 236, 84, v("#3f7be8", "#17409c"), 16)), G(108, y + 68, .95, face_), T(200, y + 78, a, 34, True, "#fff"), arrow(302, y + 66, 356, y + 66, "blue"), SH(R(368, y + 24, 218, 84, "#ffffff", 16, "#15803d", 3)), T(477, y + 77, b, 32, True, TONES["green"][3]))
    s.save("dictionary-pairs.svg")


def two_sets():
    s = Sheet("Two sets of rules go into one, and the second set wins a clash", "teal")
    s.add(panel(24, 24, 268, 144, "blue"), panel(348, 24, 268, 144, "amber"), T(158, 66, "starter_rules", 25, True, TONES["blue"][3], "middle", True), T(482, 66, "my_rules", 25, True, TONES["amber"][3], "middle", True))
    s.add(tile(100, 118, "joke", "blue", 22), tile(216, 118, "food", "blue", 22), tile(424, 118, "cat", "amber", 22), tile(540, 118, "food", "amber", 22))
    s.add(arrow(168, 176, 236, 252, "blue"), arrow(472, 176, 404, 252, "amber"), num(168, 224, 1, "blue", 22), num(472, 224, 2, "amber", 22))
    s.add(panel(124, 262, 392, 130, "green"), T(320, 300, "rules", 27, True, TONES["green"][3], "middle", True), tile(206, 350, "joke", "blue", 22), tile(320, 350, "cat", "amber", 22), tile(434, 350, "food", "amber", 22))
    s.add(card(86, 408, 468, 52, 26), T(320, 442, "Same keyword? Number 2 wins", 25), G(66, 330, .9, biscuit()))
    s.save("two-sets-one-bot.svg")


def choice():
    s = Sheet("random.choice picks one item from a list", "purple")
    s.add(pill(320, 46, "A list of replies", "purple", 25))
    for x, t, on in ((120, "Meow!", 0), (320, "Purr.", 1), (520, "Hiss!", 0)):
        s.add(tile(x, 126, t, "green" if on else "blue", 30, 172, 82))
    s.add(arrow(320, 178, 320, 278, "purple", 9), tag(474, 226, "random.choice", 24, tone="purple"), G(166, 226, .8, dice()))
    s.add(G(134, 352, 1.2, biscuit()), bubble(222, 296, 290, 92, ("Purr.",), "left", "green", 38, True), T(320, 446, "A different run may pick another", 25))
    s.save("random-choice.svg")


def dice():
    return SH(R(-38, -38, 76, 76, v("#ffffff", "#dbe2ec"), 16, "#51607a", 3)) + "".join(C(x, y, 7, "#c92a2a") for x, y in ((-19, -19), (19, -19), (0, 0), (-19, 19), (19, 19)))


def returns():
    s = Sheet("3 goes into the function double, and 6 comes out", "blue")
    s.add(panel(150, 96, 330, 196, "purple"), T(315, 148, "double(n)", 32, True, TONES["purple"][3], "middle", True), code(190, 184, 250, ("return n * 2",), 26))
    s.add(num(54, 194, 3, "blue", 34), arrow(98, 194, 146, 194, "blue", 9), T(86, 134, "goes in", 23), arrow(484, 194, 536, 194, "green", 9), num(582, 194, 6, "green", 34), T(562, 134, "comes out", 23))
    s.add(arrow(582, 240, 582, 326, "green", 9), SH(P("M494 338H622V432Q622 442 612 442H504Q494 442 494 432Z", v("#c5f0d3", "#5cc27f"), "#0f5c2c", 3)), T(558, 402, "6", 40), T(482, 400, "crumbs", 27, True, INK, "end", True), G(86, 384, 1.05, biscuit("wow")))
    s.save("return-a-value.svg")


def functions():
    s = Sheet("clean() makes a list of words, then get_reply() picks a reply", "green")
    for y, t, tone, mono in ((26, "My CAT!", "blue", False), (190, "['my', 'cat']", "amber", True), (354, "Meow!", "green", False)):
        s.add(SH(R(110, y, 340, 96, v(*TONES[tone][:2]), 18, TONES[tone][2], 3)), T(280, y + 60, t, 34, True, INK, "middle", mono))
    s.add(arrow(280, 128, 280, 182, "purple"), arrow(280, 292, 280, 346, "purple"), pill(420, 155, "clean()", "purple", 25), pill(400, 319, "get_reply()", "purple", 25))
    s.add(G(548, 74, 1.25, face(learner(), 34)), G(552, 412, 1.05, biscuit()))
    s.save("two-functions.svg")


def cases():
    s = Sheet("Three kinds of test, each with the reply you expect", "amber")
    s.add(T(224, 46, "You type", 24), T(444, 46, "Biscuit says", 24))
    for i, (k, a, b, tone) in enumerate((("Normal", "cat", "Meow!", "green"), ("Odd", "CAT!!!", "Meow!", "amber"), ("Empty", "", "Say something!", "red"))):
        y = 66 + i * 134
        s.add(panel(16, y, 608, 118, tone), pill(80, y + 59, k, tone, 22, 108), R(150, y + 26, 148, 66, "#ffffff", 10, "#51607a", 3, "" if a else ' stroke-dasharray="7 7"'), T(224, y + 69, a, 27, True, INK, "middle", True), arrow(308, y + 59, 340, y + 59, "grey", 7), bubble(352, y + 24, 200, 70, (b,), "none", tone, 24, True), G(590, y + 59, 1, tick(20)))
    s.save("test-cases.svg")


def bot_plan():
    s = Sheet("A one-page plan for a bossy gardening bot", "green")
    s.add(card(150, 22, 466, 440, 16), "".join(L(f"M178 {y}h410", "#dbe2ec", 2) for y in (178, 264, 350, 436)), "".join(C(x, 24, 7, "#51607a") for x in range(190, 600, 50)), T(383, 84, "Bot plan", 34, True, TONES["purple"][3]))
    for i, (a, b, tone) in enumerate((("Topic:", "gardening", "green"), ("Personality:", "bossy", "purple"), ("Rules:", "water, slug", "blue"), ("Tests:", "SLUG!!!, empty", "amber"))):
        y = 140 + i * 86
        s.add(num(196, y, i + 1, tone, 19), T(228, y + 9, a, 25, True, TONES[tone][3], "start"), T(388, y + 9, b, 25, False, INK, "start"))
    s.add(G(76, 372, 1.15, biscuit()), G(80, 210, 1.5, pencil()))
    s.save("bot-plan.svg")


def one_file():
    s = Sheet("Two files become one", "blue")
    for x, y, t, tone in ((132, 122, "my_bot.py", "blue"), (132, 346, "starter_rules.py", "amber"), (508, 234, "one_file_bot.py", "green")):
        c = TONES[tone]
        s.add(G(x, y - 24, 1.45, paper(art="".join(R(-24, -26 + k * 14, w, 7, c[2], 3) for k, w in enumerate((30, 46, 38, 48, 26))))), tag(x, y + 68, t, 22, tone=tone))
    s.add(arrow(236, 120, 404, 204, "blue", 9), arrow(236, 330, 404, 246, "amber", 9), G(330, 400, 1, biscuit()), T(508, 382, "Runs in the", 24), T(508, 412, "Python Editor", 24))
    s.save("one-file-bot.svg")


LESSON = [finds, plan_chat, ask_store, loop, first_match, cleaning, part_word, dictionary, two_sets, choice, returns, functions, cases, bot_plan, one_file]


def sections():
    out = {}

    def add(n, name, s):
        s.save(name)
        out[n] = {"src": f"chatbot-course/{name}", "width": 480, "height": 340, "alt": s.title}
    s = Sheet("Biscuit the chatbot answers Hello with Hi, Zoe", "blue", (W, H))
    s.add(G(116, 218, 1.7, biscuit()), bubble(214, 44, 228, 78, ("Hello!",), "right", None, 30, True), bubble(232, 176, 210, 84, ("Hi, Zoe!",), "left", None, 30, True), spark(40, 60, 1.2), spark(190, 300))
    add(1, "section-1-first-chatbot.svg", s)
    s = Sheet("A rule book with the keywords cat, joke and pizza, a dice and Biscuit", "purple", (W, H))
    s.add(card(34, 34, 262, 272, 18), T(165, 78, "Rules", 28, True, TONES["purple"][3]))
    for i, (t, tone) in enumerate((("cat", "blue"), ("joke", "amber"), ("pizza", "green"))):
        s.add(tile(108, 126 + i * 66, t, tone, 24, 110, 50), arrow(172, 126 + i * 66, 200, 126 + i * 66, tone, 6), lines(214, 118 + i * 66, (62, 44), 16, TONES[tone][2]))
    s.add(G(392, 214, 1.45, biscuit("wow")), G(392, 76, .8, dice()), spark(320, 60))
    add(2, "section-2-lots-to-say.svg", s)
    s = Sheet("A tested chatbot: a checklist with ticks, a gear, a wrench and Biscuit", "green", (W, H))
    s.add(card(36, 36, 226, 268, 18))
    for i, t in enumerate(("Plan", "Build", "Test")):
        s.add(G(80, 90 + i * 80, 1, tick(21)), T(118, 100 + i * 80, t, 30, True, INK, "start"))
    s.add(G(364, 222, 1.45, biscuit()), G(296, 72, 1.0, gear()), G(420, 78, 1.25, wrench()), spark(446, 300, 1.2))
    add(3, "section-3-finish-like-a-pro.svg", s)
    path = ROOT / "content" / "chatbot-course" / "course.json"
    course = json.loads(path.read_text(encoding="utf-8"))
    for sec in course["sections"]:
        sec["picture"] = out[sec["number"]]
    path.write_text(json.dumps(course, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    for draw in LESSON:
        draw()
    sections()
    print(f"drew {len(LESSON)} lesson pictures and 3 section pictures")
