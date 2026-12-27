"""Lesson pictures and section picture for AI course, Section 3. See make_ai_diagrams.py."""
import random

from make_ai_diagrams import AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, WHITE, Art, H, W


def dice():
    a = Art("After the word the: cat 50%, dog 33% and mouse 17%, like a dice with three cat faces, two dog faces and one mouse face")
    a.text(320, 46, "What comes after \"the\"?", 26, True)
    for k, (word, pct, col) in enumerate((("cat", 50, BLUE), ("dog", 33, GREEN), ("mouse", 17, AMBER))):
        y = 80 + k * 70
        a.text(100, y + 34, word, 24, True, anchor="end")
        a.rect(116, y, pct * 8.4, 50, col, 8)
        a.text(130 + pct * 8.4, y + 34, f"{pct}%", 22, anchor="start")
    a.text(320, 318, "The six faces of a word dice", 21)
    for k, (word, col) in enumerate((("cat", BLUE),) * 3 + (("dog", GREEN),) * 2 + (("mouse", AMBER),)):
        x = 20 + k * 101
        a.rect(x, 340, 90, 90, col, 14); a.text(x + 45, 393, word, 22, True)
    a.save("s3-dice.svg")


def temperature():
    a = Art("Low temperature repeats the same likely word, high temperature picks many different words")
    a.rect(14, 14, 300, 452, BLUE, 14, 3); a.rect(326, 14, 300, 452, RED, 14, 3)
    a.text(164, 52, "Low", 28, True); a.text(476, 52, "High", 28, True)
    for x, level, col in ((70, 40, BLUE), (382, 170, RED)):
        a.rect(x, 80, 34, 200, WHITE, 17)
        a.rect(x + 6, 274 - level, 22, level, col, 11, 2)
        a.circle(x + 17, 292, 30, col)
    for k, t in enumerate(("cat", "cat", "cat", "cat")):
        a.rect(140, 90 + k * 56, 130, 44, WHITE, 10); a.text(205, 119 + k * 56, t, 23)
    for k, t in enumerate(("cat", "comet", "teapot", "dragon")):
        a.rect(452, 90 + k * 56, 150, 44, WHITE, 10); a.text(527, 119 + k * 56, t, 23)
    a.text(164, 376, "Much the same", 22, True); a.text(164, 410, "each time", 22, True)
    a.text(476, 376, "More surprising", 22, True); a.text(476, 410, "each time", 22, True)
    a.save("s3-temperature.svg")


def window():
    a = Art("A long chat where only the newest messages are inside the context window and older ones are left outside")
    rows = (("Story time is Saturday.", False), ("Draw a cat.", False), ("Tell me about bees.", True), ("Make it shorter.", True), ("Now add one fact.", True))
    for k, (t, inside) in enumerate(rows):
        y = 26 + k * 86
        a.rect(60, y, 330, 58, BLUE if inside else GREY, 14); a.text(225, y + 37, t, 22, fill=INK if inside else "#475569")
    a.rect(36, 182, 378, 272, ("none", PURPLE[1]), 18, 5, "12 8")
    a.text(520, 80, "Older text", 22, True); a.text(520, 110, "may be left out", 19)
    a.text(520, 300, "Context", 24, True, fill=PURPLE[1]); a.text(520, 332, "window", 24, True, fill=PURPLE[1])
    a.save("s3-window.svg")


def noise():
    a = Art("Diffusion in four stages: random dots, a faint shape, a clearer house and a finished picture")
    a.text(320, 38, "Noise is removed step by step", 25, True)
    colours = ("#ef4444", "#3b82f6", "#22c55e", "#f59e0b", "#8b5cf6", "#64748b")
    rng = random.Random(4)
    for k, (x, y) in enumerate(((40, 64), (360, 64), (40, 280), (360, 280))):
        a.rect(x, y, 240, 170, WHITE, 6)
        if k:
            fade = (0, 0.3, 0.7, 1)[k]
            a.raw(f'<g opacity="{fade}">')
            a.rect(x + 70, y + 80, 100, 70, AMBER, 2)
            a.poly([(x + 58, y + 82), (x + 120, y + 34), (x + 182, y + 82)], RED)
            a.rect(x + 108, y + 108, 26, 42, BLUE, 2, 2)
            a.circle(x + 205, y + 36, 20, AMBER)
            a.rect(x + 4, y + 148, 232, 18, GREEN, 2, 2)
            a.raw("</g>")
        for _ in range((330, 210, 70, 0)[k]):
            a.parts.append(f'<circle cx="{x + 8 + rng.random() * 224:.0f}" cy="{y + 8 + rng.random() * 154:.0f}" r="4" fill="{rng.choice(colours)}"/>')
        a.circle(x + 2, y + 2, 17, PURPLE); a.text(x + 2, y + 9, str(k + 1), 19, True)
    a.save("s3-noise.svg")


def check_steps():
    a = Art("Check an answer in three steps: find the claims, check them in a second place, then fix or remove")
    for k, (head, sub, col) in enumerate((("Find the claims", "names, numbers, dates", BLUE), ("Check elsewhere", "a book or trusted website", AMBER), ("Fix or remove", "keep only what holds up", GREEN))):
        y = 20 + k * 156
        a.rect(60, y, 520, 118, col, 16)
        a.circle(120, y + 59, 30, WHITE); a.text(120, y + 69, str(k + 1), 28, True)
        a.text(372, y + 52, head, 27, True); a.text(372, y + 88, sub, 21)
        if k < 2:
            a.line(f"M320 {y + 122}V{y + 152}")
    a.save("s3-check.svg")


def draw():
    dice()
    temperature()
    window()
    noise()
    check_steps()


def section_picture(add):
    s = Art("Word tiles in a row with chance bars below and a small Nibble", (W, H))
    for x, t, col in ((24, "the", GREY), (132, "cat", BLUE), (240, "sat", BLUE)):
        s.rect(x, 40, 96, 60, col, 12); s.text(x + 48, 79, t, 28, True)
    s.rect(348, 40, 96, 60, WHITE, 12, 3, "8 6"); s.text(396, 80, "?", 32, True)
    for k, (t, wd, col) in enumerate((("on", 200, GREEN), ("by", 120, AMBER), ("up", 60, PURPLE))):
        y = 140 + k * 56
        s.text(64, y + 28, t, 22, True, anchor="end"); s.rect(78, y, wd, 40, col, 8)
    s.nibble(344, 176, 1.1)
    add(3, "section-3-how-generative-ai-works.svg", s)
