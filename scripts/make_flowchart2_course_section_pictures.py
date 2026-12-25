#!/usr/bin/env python3
"""Section pictures for Flowcharts Advanced (images/flowchart-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
from section_pics_lib import *

c = Course("flowchart-course-2")
YELLOW, LILAC, SKY, TEAL = ("#fef9c3", "#a16207"), ("#f3e8ff", "#7e22ce"), ("#dbeafe", "#1d4ed8"), ("#ccfbf1", "#0f766e")   # the symbol colours of js/flowchart-core.js

# 1 Plan the Solution: a structure diagram, one box as a flowchart, and the same in pseudocode
p = Pic("A structure diagram: School trip at the top, with Get the data, Do the sums and Show the results under it. Below, a small flowchart with a loop, and the same steps as pseudocode with REPEAT and UNTIL")
p.rect(160, 10, 160, 38, TEAL, 3)
p.text(240, 35, "School trip", 19, True)
p.line("M240 48V62M82 74V62H398V74M240 62V74", arrow=False)
for x, t in ((82, "Get the data"), (240, "Do the sums"), (398, "Show results")):
    p.rect(x - 72, 74, 144, 36, TEAL, 3)
    p.text(x, 98, t, 18, True)
p.line("M130 122V146")
p.rect(40, 148, 180, 44, YELLOW, 2)
p.text(130, 176, "Add 1 coach", 19, True)
p.line("M130 192V216")
p.diamond(130, 258, 88, 40, LILAC)
p.text(130, 264, "Enough?", 19, True)
p.line("M130 298V334")
p.text(142, 326, "Yes", 18, True, anchor="start")
p.line("M42 258H14V170H38", stroke="#ea580c")
p.text(20, 284, "No", 18, True, anchor="start")
p.rect(246, 148, 224, 166, ("#f8fafc", "#64748b"), 8)
for k, t in enumerate(("REPEAT", "  Add 1 coach", "UNTIL enough", "OUTPUT Coaches")):
    p.text(260, 182 + k * 36, t.replace(" ", "\u00a0"), 19, True, mono=True, anchor="start")
c.add(1, "section-1-plan-the-solution.svg", p)

# 2 Read, Trace and Fix: a small loop with a bug on it, and its trace table
p = Pic("A flowchart with a loop: Goes \u2190 0, then Coins > 3? and Goes + 1. A red bug sits on the question. Beside it, a trace table for Coins and Goes, with one wrong value in red, and a magnifying glass")
p.rect(40, 14, 172, 42, YELLOW, 2)
p.text(126, 42, "Goes \u2190 0", 19, True, mono=True)
p.line("M126 56V84")
p.diamond(126, 130, 96, 44, LILAC)
p.text(126, 136, "Coins > 3?", 18, True, mono=True)
p.line("M126 174V212")
p.text(138, 200, "Yes", 18, True, anchor="start")
p.rect(40, 214, 172, 42, YELLOW, 2)
p.text(126, 242, "Goes + 1", 19, True, mono=True)
p.line("M126 256V280H14V130H28", stroke="#ea580c")
p.line("M222 130H232V322")
p.text(202, 312, "No", 18, True, anchor="start")
p.raw('<g transform="translate(196 92)" stroke="#1e293b" stroke-width="3" stroke-linecap="round"><path d="M-14 -4l-10 -7M-15 5h-12M-13 13l-9 8M14 -4l10 -7M15 5h12M13 13l9 8M-5 -15l-6 -9M5 -15l6 -9" fill="none"/><ellipse cx="0" cy="4" rx="15" ry="18" fill="#dc2626"/><path d="M0 -8V22M-10 -8q10 -13 20 0z" fill="#1e293b"/></g>')   # a red bug
for k, row in enumerate((("Coins", "Goes"), ("7", "0"), ("4", "1"), ("1", "0"))):
    for n, t in enumerate(row):
        p.rect(258 + n * 100, 60 + k * 44, 100, 44, ("#e2e8f0", "#64748b") if not k else ("#fecaca", "#b91c1c") if (k, n) == (3, 1) else ("#ffffff", "#64748b"), 0)
        p.text(308 + n * 100, 89 + k * 44, t, 20, not k or (k, n) == (3, 1))
p.raw('<circle cx="408" cy="214" r="26" fill="none" stroke="#1e293b" stroke-width="6"/><path d="M428 234L460 268" stroke="#1e293b" stroke-width="12" stroke-linecap="round"/>')
c.add(2, "section-2-read-trace-and-fix.svg", p)

# 3 Standard Methods: an array of scores as bars, with its indexes, and the highest, the lowest, the total and the average
p = Pic("Five bars with the values 5, 9, 2, 8 and 6, and the indexes 1 to 5 under them. The bar 9 has a crown and the word Highest. The bar 2 has the word Lowest. Below: Total 30, Count 5 and Average 6")
p.line("M20 218H460", arrow=False)
for k, v in enumerate((5, 9, 2, 8, 6)):
    x = 32 + k * 86
    p.rect(x, 218 - v * 17, 70, v * 17, ("#fde047", "#a16207") if v == 9 else ("#bfdbfe", "#1d4ed8") if v == 2 else ("#e2e8f0", "#64748b"), 3)
    p.text(x + 35, 210 if v == 2 else 246 - v * 17, str(v), 24, True)
    p.text(x + 35, 244, f"[{k + 1}]", 20, True, mono=True)
p.raw('<path d="M132 60l-6 -30l15 12l12 -18l12 18l15 -12l-6 30z" fill="#f59e0b" stroke="#1e293b" stroke-width="3" stroke-linejoin="round"/>')
p.text(190, 46, "Highest", 20, True, anchor="start")
p.text(239, 170, "Lowest", 20, True)
for k, (a, b, colour) in enumerate((("Total", "30", SKY), ("Count", "5", TEAL), ("Average", "6", LILAC))):
    p.rect(24 + k * 148, 262, 136, 66, colour, 8)
    p.text(92 + k * 148, 289, a, 19, True)
    p.text(92 + k * 148, 317, b, 24, True)
c.add(3, "section-3-standard-methods.svg", p)

# 4 Check the Data: values go to a gate. Good ones go in, bad ones stay out
p = Pic("The values 3 and 6 go to a diamond with the question 1 to 5? Yes leads to Use the data. No goes back to the 6, with the words ask again. Below, the card number 527 with the check digit 6 in its own box")
for x, t, good in ((14, "3", True), (14, "6", False)):
    y = 24 if good else 122
    p.rect(x, y, 66, 58, ("#dcfce7", "#15803d") if good else ("#fecaca", "#b91c1c"), 8)
    p.text(x + 33, y + 39, t, 28, True)
p.line("M84 53H150V80")
p.line("M84 151H150V128")
p.diamond(204, 104, 92, 50, LILAC)
p.text(204, 111, "1 to 5?", 22, True)
p.line("M296 104H346")
p.text(318, 92, "Yes", 18, True)
p.rect(350, 62, 116, 84, YELLOW, 4)
p.text(408, 98, "Use the", 19, True)
p.text(408, 122, "data", 19, True)
p.line("M204 154V212H47V186", stroke="#ea580c")
p.text(216, 200, "No: ask again", 18, True, anchor="start")
for k, t in enumerate("527"):
    p.rect(60 + k * 72, 240, 62, 74, ("#ffffff", "#64748b"), 6)
    p.text(91 + k * 72, 290, t, 36, True, mono=True)
p.text(290, 289, "+", 34, True)
p.rect(316, 240, 62, 74, TEAL, 6)
p.text(347, 290, "6", 36, True, mono=True)
p.text(347, 335, "check digit", 19, True)
c.add(4, "section-4-check-the-data.svg", p)

# 5 Exam Skills: an answer with its marks, and the certificate
p = Pic("An exam paper with a small flowchart: Total \u2190 0, INPUT Age and the decision Age < 12? with Yes and No. Each part has a green tick. Beside it, a certificate with a gold star, and a mark scheme with 6 marks")
p.rect(12, 12, 280, 316, WHITE, 8, sw=4)
p.text(32, 45, "Question 1", 22, True, anchor="start", fill=PURPLE[1])
p.text(272, 45, "6 marks", 19, True, anchor="end", fill=LINE)
p.rect(44, 64, 150, 46, YELLOW, 3)
p.text(119, 94, "Total \u2190 0", 20, True, mono=True)
p.line("M119 110V136")
p.para(40, 140, 158, 46, SKY, 14)
p.text(119, 170, "INPUT Age", 20, True, mono=True)
p.line("M119 186V208")
p.diamond(119, 256, 92, 44, LILAC)
p.text(119, 263, "Age < 12?", 18, True, mono=True)
p.line("M119 300V322")
p.text(131, 318, "Yes", 17, True, anchor="start")
p.line("M211 256H250")
p.text(230, 246, "No", 17, True)
for y in (88, 164, 302):
    p.path(f"M236 {y}l10 12l22 -30", stroke=GREEN[1], sw=8)
p.rect(306, 12, 162, 158, AMBER, 8, sw=4)
p.rect(315, 21, 144, 140, WHITE, 4, sw=2)
p.text(387, 51, "Certificate", 22, True, fill=PURPLE[1])
p.path("M338 66H436M350 79H424", stroke=LINE, sw=3)
p.poly([(387 + (28 if k % 2 == 0 else 13) * math.sin(math.pi * k / 5), 121 - (28 if k % 2 == 0 else 13) * math.cos(math.pi * k / 5)) for k in range(10)], ("#facc15", "#a16207"))
p.rect(306, 186, 162, 142, GREEN, 8, sw=4)
p.text(387, 216, "Mark scheme", 20, True)
for k in range(6):
    p.circle(342 + (k % 3) * 45, 246 + (k // 3) * 46, 18, ("#15803d", "#14532d"))
    p.text(342 + (k % 3) * 45, 253 + (k // 3) * 46, "1", 20, True, fill="#ffffff")
c.add(5, "section-5-exam-skills.svg", p)

# 6 Faster Methods: a binary search in seven boxes, and two pairs that merge
p = Pic("Above, a binary search: seven boxes with 12, 19, 25, 34, 41, 56 and 63. The first four are grey and crossed out, and a magnifying glass is on 56, the new middle. Below, the sorted pairs 2, 5 and 1, 8 merge into 1, 2, 5, 8")
p.text(16, 32, "Binary search", 21, True, anchor="start", fill=BLUE[1])
for k, v in enumerate((12, 19, 25, 34, 41, 56, 63)):
    gone = k < 4
    p.rect(16 + k * 64, 46, 64, 60, GREY if gone else YELLOW if v == 56 else WHITE, 3)
    p.text(48 + k * 64, 84, str(v), 24, not gone, fill=LINE if gone else INK)
    if gone:
        p.path(f"M{28 + k * 64} 96L{68 + k * 64} 56", stroke="#64748b")
p.raw('<circle cx="368" cy="76" r="35" fill="none" stroke="#1e293b" stroke-width="6"/><path d="M393 101L422 132" stroke="#1e293b" stroke-width="12" stroke-linecap="round"/>')
p.text(16, 134, "Throw away half", 19, True, anchor="start")
p.path("M16 154H464", stroke="#94a3b8", dash="8 8")
p.text(16, 186, "Merge sort", 21, True, anchor="start", fill=GREEN[1])
for x, pair, colour in ((66, (2, 5), SKY), (286, (1, 8), LILAC)):
    for k, v in enumerate(pair):
        p.rect(x + k * 64, 198, 64, 50, colour, 3)
        p.text(x + 32 + k * 64, 232, str(v), 25, True)
p.line("M130 250L176 278")
p.line("M350 250L304 278")
for k, v in enumerate((1, 2, 5, 8)):
    p.rect(112 + k * 64, 282, 64, 50, GREEN, 3)
    p.text(144 + k * 64, 316, str(v), 25, True)
c.add(6, "section-6-faster-methods.svg", p)

c.patch()
