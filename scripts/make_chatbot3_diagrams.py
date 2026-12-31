"""Draws the pictures of Chatbots Advanced (images/chatbot-course-3/*.svg): lesson pictures (640 x 480) and section pictures
(480 x 340). make_chatbot3_course.py already puts the section pictures (and their alt text) in course.json, so this script only
draws. Never edit the SVG files: change this script and run it again. Biscuit and the small pieces come from
make_chatbot_diagrams.py."""
import ai_art_lib as art
from ai_art_lib import *
from make_chatbot_diagrams import biscuit, tile

art.OUT = ROOT / "images" / "chatbot-course-3"   # that import points it at Basic's folder, so set it again


def box(x, y, w, hh, rows, tone="blue", size=26, mono=False):   # a pale box centred on x, y with one or more lines of words
    c = TONES[tone]
    return SH(R(x - w / 2, y - hh / 2, w, hh, v(c[0], c[1]), 16, c[2], 3)) + "".join(T(x, y + size * .35 + (i - (len(rows) - 1) / 2) * size * 1.3, t, size, True, c[3], "middle", mono) for i, t in enumerate(rows))


def word(x, y, t, tone="grey", size=23, a="middle", mono=False):   # a plain coloured label
    return T(x, y, t, size, True, TONES[tone][3], a, mono)


def ai_head():   # the pretend AI: our own little robot head, about 100 x 100, centred on the face
    c = TONES["purple"]
    return (SH(L("M0 -34V-48", c[3], 5) + C(0, -51, 7, rad("#ffe08a", "#f59e0b")) + R(-52, -12, 10, 30, c[3], 4) + R(42, -12, 10, 30, c[3], 4)
               + R(-44, -34, 88, 80, v(c[1], "#b9a4f5"), 20, c[2], 3)) + R(-32, -22, 64, 42, "#ffffff", 12)
            + C(-14, -4, 7, INK) + C(14, -4, 7, INK) + C(-12, -6, 2.2, "#fff") + C(16, -6, 2.2, "#fff") + L("M-12 33H12", c[3], 5))


def patch():   # an eye patch for Biscuit, drawn over Biscuit
    return L("M-45 -17L-14 -11L25 -41", INK, 5) + E(-14, -8, 12, 13, INK)


def crown():   # sits on top of Biscuit's head
    return SH(P("M-32 -40L-37 -86L-18 -74L0 -92L18 -74L37 -86L32 -40Z", v("#ffe27a", "#f5a90b"), "#9a5a06", 3)) + C(0, -60, 6, "#c92a2a") + C(-19, -54, 4.5, "#2360d8") + C(19, -54, 4.5, "#2360d8")


def robot_suit():   # a metal cap and two bolts that dress Biscuit up as a robot
    c = TONES["grey"]
    bolts = "".join(C(x, 4, 9, v("#dbe2ec", "#8391a8"), c[3], 2.5) + L(f"M{x - 4} 4h8", c[3], 2.5) for x in (-49, 49))
    return bolts + SH(P("M-38 -33Q-32 -58 0 -58Q32 -58 38 -33Z", v("#dbe2ec", "#8391a8"), c[3], 3) + C(-18, -43, 3.5, c[3]) + C(0, -46, 3.5, c[3]) + C(18, -43, 3.5, c[3]))


def scissors():   # open, pointing up, about 70 x 90
    steel = "#475569"
    return (L("M-18 28L14 -40M18 28L-14 -40", steel, 8) + C(-25, 39, 13, "none", "#c92a2a", 8) + C(25, 39, 13, "none", "#c92a2a", 8) + C(0, -10, 5, "#ffffff", steel, 3))


# ---------- Lesson pictures ----------
def rules_or_ai():
    s = Sheet("One question goes to a rule book, which is exact, and to the pretend AI, which only chats", "blue")
    s.add(bubble(130, 14, 380, 64, ("How much is a ticket?",), "none", "blue", 28, True))
    s.add(arrow(230, 86, 180, 126, "green"), arrow(410, 86, 460, 126, "purple"))
    s.add(panel(16, 132, 296, 334, "green"), panel(328, 132, 296, 334, "purple"))
    s.add(word(164, 170, "Rule book", "green", 27), G(164, 234, 1.3, book("#15803d")))
    s.add(bubble(38, 298, 252, 90, ("A ticket is", "5 coins."), "none", "green", 27, True))
    s.add(G(104, 428, 1.1, tick(21)), word(140, 437, "exact", "green", 27, "start"))
    s.add(word(476, 170, "Pretend AI", "purple", 27), G(476, 240, .95, ai_head()))
    s.add(bubble(350, 298, 252, 90, ("That sounds", "fun."), "none", "purple", 27, True))
    s.add(num(476, 430, "?", "amber", 24))
    s.save("rules-or-ai.svg")


def message_list():
    s = Sheet("A list of three messages, each with a role and a text: system, user and assistant", "purple")
    s.add(word(320, 46, "messages", "purple", 30, mono=True))
    for i, (role, text, tone) in enumerate((("system", "Be kind.", "purple"), ("user", "Hi!", "blue"), ("assistant", "Hello.", "green"))):
        y = 70 + i * 134
        s.add(panel(24, y, 592, 116, tone), num(68, y + 58, i + 1, tone, 22))
        s.add(word(192, y + 40, "role", "grey", 21), pill(192, y + 76, role, tone, 27, 176))
        s.add(word(448, y + 40, "text", "grey", 21), tag(448, y + 76, text, 28, 290, tone, hh=52))
    s.save("message-list.svg")


def three_characters():
    s = Sheet("The same question gets a pirate reply, a robot reply and a queen reply", "amber")
    s.add(bubble(150, 14, 340, 64, ("Do you like hats?",), "none", "blue", 28, True))
    s.add(arrow(186, 86, 134, 134, "red"), arrow(320, 86, 320, 134, "grey"), arrow(454, 86, 506, 134, "purple"))
    for x, name, reply, tone, extra in ((112, "Pirate", "Arrr!", "red", patch()), (320, "Robot", "Beep.", "grey", robot_suit()), (528, "Queen", "How royal.", "purple", crown())):
        s.add(panel(x - 98, 142, 196, 324, tone), pill(x, 176, name, tone, 25, 130))
        s.add(G(x, 300, 1.1, biscuit() + extra))
        s.add(bubble(x - 84, 390, 168, 58, (reply,), "none", tone, 27, True), P(f"M{x - 13} 392L{x} 372L{x + 13} 392", "#ffffff", TONES[tone][2], 2.5))
    s.save("one-question-three-characters.svg")


def whole_chat():
    s = Sheet("With only the new message the bot does not know the name, and with the whole chat it does", "teal")
    s.add(panel(14, 12, 612, 162, "red"), panel(14, 186, 612, 282, "green"))
    s.add(word(34, 48, "Only the new message", "red", 26, "start"))
    s.add(tag(158, 112, "What is my name?", 23, 250, "blue", hh=50), arrow(292, 112, 330, 112, "grey", 7), G(378, 116, .72, biscuit("think")))
    s.add(bubble(440, 70, 172, 84, ("I don't know", "your name."), "left", "red", 23, True))
    s.add(word(34, 224, "The whole chat", "green", 26, "start"))
    for y, t, tone in ((274, "My name is Zoe", "blue"), (344, "Hello, Zoe.", "green"), (414, "What is my name?", "blue")):
        s.add(tag(158, y, t, 23, 250, tone, hh=52))
    s.add(L("M292 274H308V414H292", TONES["grey"][2], 4), arrow(310, 344, 342, 344, "grey", 7), G(390, 348, .72, biscuit()))
    s.add(bubble(448, 298, 164, 90, ("Your name", "is Zoe."), "left", "green", 25, True))
    s.save("send-the-whole-chat.svg")


def newest_fit():
    s = Sheet("Ten messages, and the pretend AI reads only the 8 newest, so the system prompt and Hello! are left out", "blue")
    items = (("system prompt", "purple"), ("Hello!", "blue"), ("a reply", "green"), ("My name is Zoe", "amber"), ("a reply", "green"),
             ("I like jam", "blue"), ("a reply", "green"), ("I like rain", "blue"), ("a reply", "green"), ("I like socks", "blue"))
    ys = [28 + i * 43 + (16 if i > 1 else 0) for i in range(10)]
    s.add(R(70, ys[2] - 26, 310, ys[9] - ys[2] + 52, "none", 16, TONES["green"][2], 4))
    for y, (t, tone) in zip(ys, items):
        s.add(tile(225, y, t, tone, 22, 280, 36))
    s.add(word(36, ys[0] + 8, "1", "grey", 22), word(36, ys[9] + 8, "10", "grey", 22))
    s.add(word(420, 36, "oldest", "grey", 24, "start"), word(420, 456, "newest", "grey", 24, "start"))
    s.add(L("M392 16H404V84H392", TONES["red"][2], 4), word(420, 72, "Not read", "red", 26, "start"))
    s.add(box(516, 214, 210, 124, ("The pretend", "AI reads", "these"), "green", 26), arrow(408, 214, 386, 214, "green", 7))
    s.add(G(512, 362, 1.0, biscuit("think")))
    s.save("only-the-newest-fit.svg")


def trim_list():
    s = Sheet("trim() cuts out one and two, and keeps system, three, four and five", "green")
    xs = [68 + i * 101 for i in range(6)]
    s.add(word(320, 46, "A list of six", "grey", 26))
    for x, t in zip(xs, ("system", "one", "two", "three", "four", "five")):
        cut = t in ("one", "two")
        s.add(tile(x, 102, t, "purple" if t == "system" else "red" if cut else "blue", 23, 92, 62))
        if cut:
            s.add(R(x - 46, 71, 92, 62, "none", 10, TONES["red"][2], 3, ' stroke-dasharray="7 6"'))
    cx = (xs[1] + xs[2]) / 2
    s.add(G(cx, 196, 1.0, scissors()), word(cx, 282, "cut out", "red", 26))
    s.add(arrow(420, 146, 420, 318, "green", 10), tag(520, 232, "trim()", 26, tone="green"))
    s.add(word(320, 356, "The new list", "green", 26))
    for x, t in zip((159, 266, 373, 480), ("system", "three", "four", "five")):
        s.add(tile(x, 414, t, "purple" if t == "system" else "green", 23, 98, 62))
    s.save("trim-the-list.svg")


def four_routes():
    s = Sheet("A router sends each message one of four ways: serious, rule, fact or ai", "grey")
    s.add(tile(96, 92, "A message", "blue", 23, 156, 56), arrow(96, 126, 96, 188, "blue"))
    s.add(box(96, 240, 140, 92, ("Router",), "purple", 30))
    s.add(L("M168 240H208", TONES["grey"][2], 6), L("M208 66V414", TONES["grey"][2], 6))
    for y, name, tone in zip((66, 182, 298, 414), ("serious", "rule", "fact", "ai"), ("teal", "blue", "green", "purple")):
        s.add(arrow(208, y, 336, y, tone, 7), word(270, y - 14, name, tone, 25, mono=True), panel(344, y - 52, 280, 104, tone, 18))
    s.add(word(484, 40, "Fixed reply:", "teal", 21), word(484, 73, "Please tell", "teal", 26), word(484, 103, "an adult.", "teal", 26))
    s.add(G(394, 182, 1.0, book("#2360d8")), word(438, 191, "Rule book", "blue", 26, "start"))
    s.add(G(392, 300, .9, clipboard()), word(432, 307, "Checked facts", "green", 24, "start"))
    s.add(G(394, 422, .66, ai_head()), word(438, 423, "Pretend AI", "purple", 26, "start"))
    s.save("four-routes.svg")


def trusted_facts():
    s = Sheet("Checked facts go from a clipboard into the system prompt, and then to the pretend AI", "green")
    s.add(SH(R(100, 26, 440, 220, v("#b98250", "#8a5a30"), 18)), R(118, 52, 404, 178, "#ffffff", 8), SH(R(262, 12, 116, 30, v("#dbe2ec", "#7c8aa2"), 8)))
    s.add(word(320, 92, "Trusted facts", "green", 28))
    for y, t in ((138, "We open at ten."), (194, "Spiders have eight legs.")):
        s.add(G(152, y, 1, tick(17)), T(182, y + 9, t, 25, True, INK, "start"))
    s.add(arrow(170, 254, 170, 336, "green", 10))
    s.add(box(170, 396, 270, 100, ("System prompt",), "purple", 28))
    s.add(arrow(316, 396, 410, 396, "purple", 10))
    s.add(panel(422, 286, 194, 180, "purple"), G(519, 366, 1.0, ai_head()), word(519, 448, "Pretend AI", "purple", 25))
    s.save("trusted-facts.svg")


def two_checks():
    s = Sheet("A message is checked before the pretend AI, and the reply is checked before the user sees it", "amber")

    def gate(y, t):   # a box between two striped posts
        out = box(230, y, 280, 60, (t,), "amber", 26)
        for x in (58, 380):
            out += SH(R(x, y - 36, 22, 72, "#ffffff", 6, TONES["amber"][3], 2.5)) + "".join(L(f"M{x + 4} {y - 17 + k * 22}l14 -10", TONES["amber"][2], 6) for k in range(3))
        return out
    s.add(tile(230, 40, "A message", "blue", 26, 220, 52))
    s.add(arrow(230, 70, 230, 104, "blue", 7), gate(140, "Check 1: message"), arrow(230, 176, 230, 210, "blue", 7))
    s.add(box(230, 242, 240, 56, ("Pretend AI",), "purple", 26), arrow(230, 274, 230, 310, "purple", 7), word(248, 298, "reply", "purple", 22, "start"))
    s.add(gate(346, "Check 2: reply"), arrow(230, 382, 230, 414, "green", 7), tile(230, 444, "The user", "green", 26, 220, 50))
    for y in (140, 346):
        s.add(arrow(408, y, 478, y, "red"), SH(P(f"M517 {y - 40}H559L590 {y - 16}V{y + 16}L559 {y + 40}H517L486 {y + 16}V{y - 16}Z", v("#ef5b5b", "#a81818"), "#ffffff", 4)), T(538, y + 8, "Stopped", 22, True, "#ffffff"))
    s.add(G(538, 248, .8, biscuit("think")))
    s.save("two-safety-checks.svg")


def hide_send():
    s = Sheet("hide_private swaps an email address for [email] before the text goes to the pretend AI", "teal")
    s.add(bubble(100, 16, 440, 64, ("My email is zoe@example.com",), "none", "red", 26, True))
    s.add(arrow(320, 88, 320, 126, "teal"), box(320, 164, 260, 66, ("hide_private",), "purple", 28, True), arrow(320, 202, 320, 242, "teal"))
    s.add(bubble(130, 250, 380, 64, ("My email is [email]",), "none", "green", 28, True), G(566, 282, 1, tick(23)), word(74, 291, "safe", "green", 28))
    s.add(arrow(320, 322, 320, 364, "green"))
    s.add(panel(176, 372, 288, 96, "purple"), G(232, 424, .7, ai_head()), word(372, 429, "Pretend AI", "purple", 27))
    s.add(G(90, 164, 1.1, lock()), G(554, 172, .95, biscuit()))
    s.save("hide-before-you-send.svg")


def five_times():
    s = Sheet("One test runs five times, and all five replies pass", "purple")
    s.add(card(16, 136, 186, 144, 18), word(109, 170, "Test", "purple", 26))
    s.add(T(109, 218, "When do", 26), T(109, 250, "you open?", 26))
    for i, t in enumerate(("Arrr!", "Ahoy!", "Yo ho!", "Arrr!", "Ahoy!")):
        y = 48 + i * 80
        s.add(arrow(210, 176 + i * 16, 264, y, "purple", 5), bubble(272, y - 30, 296, 60, (f"{t} We open at ten.",), "none", "green", 22, True), G(603, y, 1, tick(21)))
    s.add(pill(320, 446, "Pass rate: 5 out of 5", "green", 27))
    s.save("run-it-five-times.svg")


LESSON = [rules_or_ai, message_list, three_characters, whole_chat, newest_fit, trim_list, four_routes, trusted_facts, two_checks, hide_send, five_times]


# ---------- Section pictures ----------
def sections():
    s = Sheet("Biscuit gets an AI brain, a character and a memory for the chat", "blue", (W, H))
    s.add(G(240, 190, 1.4, biscuit() + patch()))
    s.add(G(76, 90, .9, ai_head()), tag(78, 168, "AI brain", 22, tone="purple"), L("M132 100L170 126", TONES["purple"][2], 5, ' stroke-dasharray="2 12"'))
    s.add(card(320, 44, 140, 112, 16), lines(338, 68, (78,), col=TONES["blue"][2]), lines(364, 90, (78,), col=TONES["green"][2]),
          lines(338, 112, (90,), col=TONES["blue"][2]), lines(364, 134, (60,), col=TONES["green"][2]), tag(390, 188, "memory", 22, tone="blue"))
    s.add(pill(240, 302, "Pirate Biscuit", "red", 22), spark(420, 270, 1.3), spark(62, 260))
    s.save("section-1-an-ai-with-character.svg")

    s = Sheet("Biscuit checks a reply for safety before showing it", "green", (W, H))
    s.add(G(98, 228, 1.4, biscuit("think")))
    s.add(bubble(196, 34, 250, 96, ("We open", "at ten."), "left", "green", 30, True))
    s.add(G(208, 138, 1.0, magnifier(30)))
    s.add(G(380, 222, 1.15, shield(G(0, -4, 1.3, tick(21)))), tag(232, 302, "safe to show", 23, tone="green"))
    s.save("section-2-safe-honest-and-tested.svg")


if __name__ == "__main__":
    for draw in LESSON:
        draw()
    sections()
    print(f"drew {len(LESSON)} lesson pictures and 2 section pictures")
