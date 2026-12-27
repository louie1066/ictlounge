"""AI course, Section 4 pictures: weak and strong prompts, the prompt recipe and improving in turns. See make_ai_diagrams.py."""
from make_ai_diagrams import Art, H, W, AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, WHITE


def weak_strong():
    a = Art("A vague prompt gives a vague reply, but a clear prompt gives a useful reply")
    a.rect(14, 14, 300, 452, RED, 14, 3); a.rect(326, 14, 300, 452, GREEN, 14, 3)
    a.text(164, 52, "Weak prompt", 25, True); a.text(476, 52, "Strong prompt", 25, True)
    a.rect(34, 76, 260, 130, WHITE, 12)
    a.text(164, 148, "bees", 26)
    a.rect(346, 76, 260, 130, WHITE, 12)
    for i, t in enumerate(("3 facts about bees", "for a 9 year old", "as a list")):
        a.text(476, 112 + i * 34, t, 22)
    a.line("M164 214V252"); a.line("M476 214V252")
    a.nibble(122, 258, 0.85)
    a.nibble(434, 258, 0.85)
    a.rect(34, 356, 260, 92, WHITE, 12)
    a.text(164, 394, "What would you", 21); a.text(164, 424, "like to know?", 21)
    a.rect(346, 356, 260, 92, WHITE, 12)
    for i, y in enumerate((378, 402, 426)):
        a.circle(368, y, 5, GREEN, 2)
        a.path(f"M386 {y}H{560 - i * 26}", GREY[1], sw=8)
    a.save("s4-weak-strong.svg")


def recipe():
    a = Art("Six parts of a prompt stacked like a recipe: task, topic, audience, format, length and tone")
    a.text(320, 40, "The prompt recipe", 25, True)
    rows = (("Task", "Explain", BLUE), ("Topic", "the water cycle", GREEN), ("Audience", "for a 10 year old", AMBER),
            ("Format", "as a list", PURPLE), ("Length", "with 4 facts", RED), ("Tone", "in a friendly way", GREY))
    for i, (part, eg, col) in enumerate(rows):
        y = 58 + i * 68
        a.rect(40, y, 560, 58, col, 12)
        a.text(66, y + 37, part, 23, True, anchor="start")
        a.rect(250, y + 9, 330, 40, WHITE, 8, 2)
        a.text(415, y + 36, eg, 21)
    a.save("s4-prompt-recipe.svg")


def turns():
    a = Art("A loop: send a prompt, read the reply, say what to change and get a better reply")
    boxes = (((180, 26, 280, 84), BLUE, ("1. Send a prompt",)), ((380, 198, 240, 84), GREEN, ("2. Read the", "reply")),
             ((180, 370, 280, 84), AMBER, ("3. Say what", "to change")), ((20, 198, 240, 84), PURPLE, ("4. Get a better", "reply")))
    for (x, y, w, h), col, lines in boxes:
        a.rect(x, y, w, h, col, 16)
        for i, t in enumerate(lines):
            a.text(x + w / 2, y + h / 2 + 8 - (len(lines) - 1) * 14 + i * 28, t, 23, True)
    a.line("M466 68Q550 90 530 190")
    a.line("M520 290Q530 390 468 412")
    a.line("M172 412Q100 390 116 290")
    a.line("M130 190Q120 90 172 68", dash="9 8")
    a.nibble(270, 190, 1.0)
    a.save("s4-improve-in-turns.svg")


def draw():
    weak_strong(); recipe(); turns()


def section_picture(add):
    s = Art("A prompt card with ticks beside its parts, next to Nibble", (W, H))
    s.rect(30, 34, 260, 272, WHITE, 16)
    s.text(160, 72, "My prompt", 24, True)
    for i, t in enumerate(("Task", "Topic", "Audience", "Format", "Length")):
        y = 112 + i * 40
        s.tick(68, y - 6, 13)
        s.text(96, y, t, 21, anchor="start")
    s.line("M298 170H330")
    s.nibble(338, 118, 1.2)
    add(4, "section-4-good-prompts.svg", s)
