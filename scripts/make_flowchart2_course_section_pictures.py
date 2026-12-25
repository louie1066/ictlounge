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

c.patch()
