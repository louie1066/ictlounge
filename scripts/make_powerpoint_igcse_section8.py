"""Builds content/powerpoint-igcse/section-8.json (PowerPoint for IGCSE ICT, Section 8 Practice Papers). Run: python3 scripts/make_powerpoint_igcse_section8.py

Two exam-style presentation tasks of 18 marks each, with our own topics and data, and a final quiz of 20 questions with a certificate. Tasks are as in Sections 1 to 7, with no new tools.
Approved cards, Remember sentences and the marks of both papers: claude/powerpoint-igcse-sections-6-8-proposal.md (26 Dec 2026). 70 marks in 135 minutes is a little under 2 minutes for each mark, so 18 marks is about 35 minutes."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_diagrams import ALT  # noqa: E402
from make_powerpoint_igcse_section1 import PC, came, count, layout, levels, lines, made, rtf, source, tf, NOBLANK  # noqa: E402
from make_powerpoint_igcse_section2 import master, same, saved, SAVE_IN  # noqa: E402
from make_powerpoint_igcse_section3 import exact  # noqa: E402
from make_powerpoint_igcse_section4 import plot, rows  # noqa: E402
from make_powerpoint_igcse_section6 import link, tidy  # noqa: E402
from make_powerpoint_igcse_section7 import hidden, notes, printed  # noqa: E402
from make_powerpoint_section1 import chk, deck, first, slide  # noqa: E402

# Key word cards and Remember boxes, as Mark approved them (26 Dec 2026)
T = {
    "Marks in brackets": "The number at the end of a step, such as [2]. It shows how many marks the step can earn.",
    "Command word": "The word in a task that tells you what to do, such as import, create, hide or print.",
    "Final check": "The last look at your work, one step of the task at a time.",
}
REM = {
    1: ["You have about 2 minutes for each mark.", "Leave a hard step and come back to it."],
    2: ["Read the whole task before you start, and tick each step when it is done."],
    3: ["Check exact words, the right slide and the right side.", "Small mistakes cost marks."],
}
TIP_PLAN = {"exam": True, "title": "Exam tip: one hard step", "note": "Are you stuck for three minutes? Put a mark beside the step and go on. The next three steps can be easy marks."}
TIP_ALONE = {"exam": True, "title": "Exam tip: try it alone first", "note": "Do the paper without the hint and without the notes. After Submit, open the notes for each step that was wrong."}
TIP_LAST = {"exam": True, "title": "Exam tip: the last five minutes", "note": "Do not start anything new. Go through the task from step 1 and look at the slide for each step. Then save again."}
TIP_ORDER = {"exam": True, "title": "Exam tip: print last", "note": "Do the printing steps after all the others. If you change a slide after printing, the paper no longer matches your file."}


def term(word):
    return {"word": word, "say": T[word]}


def img(name):
    return {"src": f"powerpoint-igcse/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def foot(label):
    return chk("footer", label, "{got}. Click Header & Footer, tick Footer, type Sam Lee ZZ999 9999. Leave Don\u2019t show on title slide empty, and click Apply to All.", title=True, has="Sam Lee ZZ999 9999")


def numbers(label):
    return chk("number", label, "{got}. Click Slide Number, tick Slide number, leave Don\u2019t show on title slide empty, and click Apply to All.", title=True)


ROOM = chk("room", "Nothing on the master covers any words", "{got}.")
BLANK = first("", "")

# ---------- Practice paper 1: Frost Hollow Ice Cave (18 marks)
ICE = tf("ice-cave.txt", "Frost Hollow Ice Cave", ">A cold walk under the hill", "Inside the cave", ">Blue ice, older than your town", ">A frozen waterfall", "When people come", ">Winter is our busy time", ">Book early for December",
         "Staying safe", ">Wear a helmet", ">Walk slowly", ">>The floor is wet", "Repairs this week", ">Lamp 7 is broken", ">The ladder is new", "Plan your visit", ">Open from 10 to 4", ">Read the safety rules first")
VISITS = [["Season", "Adults", "Children"], ["Winter", "6100", "4400"], ["Spring", "3900", "1200"], ["Summer", "2500", "800"], ["Autumn", "4300", "1600"]]
KIDS = [[r[0], r[2]] for r in VISITS]
COLD = "Ask the group to feel the ice."
CAVE = made(ICE)
CAVE[0] = first("Frost Hollow Ice Cave", "A cold walk under the hill")
CAVE[2] = {**CAVE[2], "layout": "two"}
LINE = "line=c.darkblue,wt.300,w.2921,x.233,y.1740"
CAVE_STEPS = [came(ICE), "[Master, Line: Dark Blue, 3 pt, 29.21 cm wide, 2.33 cm from the left, 17.4 cm from the top]", "[Footer: Sam Lee ZZ999 9999]", "[Slide numbers: on]", "[Hide slide 5]",
              "[Insert Pie Chart on slide 3]", "[Data file ice-visitors.csv: copy columns A and C]", f"[Fill in Chart 1, slide 3: {rows(KIDS)}]", "[Change Chart 1, slide 3: Title Children in the cave, Data Labels Category Name + Percentage, Labels Outside End, Legend off, Pull out Winter by 15%]",
              f"[Notes of slide 2: {COLD}]", '[Link "safety rules", slide 6: slide 4]', "[Print Notes Pages: slide 2, Portrait]", "[Print 2 Slides: all slides, Portrait, no hidden slides]"]

# ---------- Practice paper 2: Kite Hill Cable Car (18 marks)
HILL = rtf("cable-car.rtf", "# Kite Hill Cable Car", "## Up to the top in six minutes", "# Before you ride", "## Hold the rail", "## Keep your bag on your knees", "# Busy days", "## Friday is quiet", "## Come early on Saturday", "# At the top", "## A cafe with a view", "## Three walks for everyone",
           "# Ticket prices", "## Adults pay 9.00", "## The trip down is free", "## Children pay 4.50", "## Under five is free", "# See you on the hill", "## The first car leaves at 9", "## The last car leaves at 18")
RIDES = [["Day", "Up", "Bicycles", "Down"], ["Friday", "140", "12", "125"], ["Saturday", "310", "48", "290"], ["Sunday", "265", "39", "240"]]
RIDE = [[r[0], r[1], r[3]] for r in RIDES]
CAR = made(HILL)
CAR[0] = first("Kite Hill Cable Car", "Up to the top in six minutes")
CAR[2] = {**CAR[2], "layout": "two"}
CAR[4] = {**CAR[4], "body": [b if n % 2 == 0 else {"t": b["t"] if isinstance(b, dict) else b, "f": "lv:1"} for n, b in enumerate(CAR[4]["body"])]}
CAR_STEPS = [came(HILL), "[Master, Title: Dark Blue]", "[Slide numbers: on]", "[Insert Clustered Column Chart on slide 3]", "[Data file cable-rides.csv: copy columns A, B and D]", f"[Fill in Chart 1, slide 3: {rows(RIDE)}]",
             "[Change Chart 1, slide 3: Title Passengers at the weekend, Category axis title Day, Value axis title Number of Passengers, Data Labels Value, Labels Outside End, Legend Bottom, Scale 0 to 350 in steps of 50]",
             "[Insert Star on slide 6]", "[Shape Star 1, slide 6: 3 cm high, 3 cm wide, 29 cm from the left, 14 cm from the top]", "[Action Star 1, slide 6: slide 5]", "[Print 2 Slides: all slides, Portrait]"]

BASE = ["new", "layout", "delete", "list", "master", "mobjects", "footer", "reset", "charts", "ctitles", "cscale", "clabels", "clegend", "cpull", "exact", "show", "link", "print", "notes"]


def paper(title, html, steps, final, file, sheet, tools, hint, checks, name, tip):
    return {"type": "code", "project": True, "title": title, "html": html, "powerpoint": tip, "deck": deck(BLANK, tools=tools, files=[file], sheets=[{"name": sheet[0], "rows": sheet[1]}], save=SAVE_IN), "hint": hint, "checks": [*checks, saved(name)], "solution": lines(final, *steps, f"[Save as {name} in Paper 2]")}


def paper_1():
    html = ("<p>You work for an ice cave. Make a presentation for its visitors. There are <strong>18 marks</strong>. Try to finish in <strong>35 minutes</strong>.</p><ol>"
            "<li>Import <strong>ice-cave.txt</strong> into this new presentation. There must be <strong>6 slides</strong>, and none of them blank. [1]</li>"
            "<li>Slide 1 has the layout <strong>Title Slide</strong>, and slide 3 has <strong>Two Content</strong>. The bullet levels are as in the file. [1]</li>"
            "<li>On every slide, the title slide too: the details <strong>Sam Lee ZZ999 9999</strong> in the footer [1], and an automatic slide number [1].</li>"
            "<li>On the master slide: a <strong>dark blue</strong> horizontal line, <strong>3 pt</strong>, <strong>29.21 cm</strong> wide, <strong>2.33 cm</strong> from the left and <strong>17.4 cm</strong> from the top. [1]</li>"
            "<li><strong>Hide</strong> the slide Repairs this week. [1]</li>"
            "<li>Slide 3: use <strong>ice-visitors.csv</strong> to create a <strong>pie chart</strong> that compares the <strong>children</strong> in each season. Use no other data. [1]</li>"
            "<li>Chart title: <strong>Children in the cave</strong> [1]</li><li>Show only the season and the percentage as labels [1]. Put them outside the sectors, with no legend [1].</li><li>Pull out only the largest sector. [1]</li>"
            "<li>Put the chart to the <strong>right</strong> of the bullets. It covers no words. [1]</li>"
            f"<li>Slide 2: add these presenter notes exactly: <strong>{COLD}</strong> [1]</li>"
            "<li>Slide 6: link only the words <strong>safety rules</strong> [1] to the slide <strong>Staying safe</strong> [1].</li>"
            "<li>Print <strong>slide 2 only</strong> as a <strong>notes page</strong>, portrait. [1]</li><li>Print <strong>handouts, 2 slides</strong> to a page, portrait [1], <strong>without</strong> the hidden slide [1].</li>"
            "<li>Save as <strong>ice-cave</strong> in the <strong>Paper 2</strong> folder.</li></ol>")
    checks = [count(6), NOBLANK, source(ICE), layout(1, "title", "Title Slide"), layout(3, "two", "Two Content"), levels(4, [1, 1, 2], "On slide 4, only the line about the floor is a sub-bullet"), foot("Every slide has the details in the footer"), numbers("Every slide has an automatic slide number"), master("The line on the master is as in the task", LINE), ROOM, hidden("Only Repairs this week is hidden", 5),
              plot("Slide 3: a pie chart of the children only", 3, kind="pie", cells=KIDS), plot("Slide 3: the chart title is exact", 3, title="Children in the cave"), plot("Slide 3: the labels show only the season and the percentage", 3, labels="np"), plot("Slide 3: the labels are outside, and there is no legend", 3, place="out", legend=False), plot("Slide 3: only the largest sector is pulled out", 3, pull="Winter"), plot("Slide 3: the chart is on the right", 3, side="right"), tidy(3),
              notes("Slide 2 has the exact notes", 2, COLD), link("Slide 6: only \u201csafety rules\u201d has the link", 6, "safety rules"), link("Slide 6: it goes to Staying safe", 6, "safety rules", to="s4"), printed("Slide 2 is printed as a notes page, in portrait", "notes", True, [2]), printed("The handout has 2 slides to a page, in portrait", "h2", True), printed("The hidden slide is not in the handout", "h2", True, [1, 2, 3, 4, 6])]
    return paper("Practice paper 1: Frost Hollow Ice Cave", html, CAVE_STEPS, CAVE, ICE, ("ice-visitors.csv", VISITS), [*BASE, "hide"],
                 "Do the steps in order. After the import, delete the blank slide at the front. For the chart, click A and C in the data file. Print at the end, then save.", checks, "ice-cave", TIP_ORDER)


def paper_2():
    html = ("<p>You help at a cable car. Make a presentation for its visitors. There are <strong>18 marks</strong>. Try to finish in <strong>35 minutes</strong>.</p><ol>"
            "<li>Import <strong>cable-car.rtf</strong> into this new presentation. There must be <strong>6 slides</strong>, and none of them blank. [1]</li>"
            "<li>On the master slide, make the headings <strong>dark blue</strong> on every slide. [1]</li><li>Every slide, the title slide too, has an automatic slide number. [1]</li>"
            "<li>Slide 1 has the layout <strong>Title Slide</strong> [1]. Slide 3 has <strong>Two Content</strong> [1].</li><li>Slide 5: make <strong>The trip down is free</strong> and <strong>Under five is free</strong> sub-bullets. [1]</li>"
            "<li>Slide 3: use <strong>cable-rides.csv</strong> to create a <strong>vertical bar chart</strong> that compares the passengers who go <strong>up</strong> and <strong>down</strong> on each day. Use no other data. [1]</li>"
            "<li>Chart title: <strong>Passengers at the weekend</strong> [1]</li><li>Category axis title: <strong>Day</strong>. Value axis title: <strong>Number of Passengers</strong>. [1]</li><li>Show the values above the columns, and a legend. [1]</li>"
            "<li>Value axis: from <strong>0</strong> to <strong>350</strong> [1], in steps of <strong>50</strong> [1].</li><li>Put the chart to the <strong>right</strong> of the bullets. It covers no words. [1]</li>"
            "<li>Slide 6: add a <strong>star</strong>, <strong>3 cm</strong> high and <strong>3 cm</strong> wide [1], in the <strong>bottom right corner</strong>, above the slide number. It covers nothing. [1]</li><li>Make the star an <strong>action button</strong> [1] that goes to the slide <strong>Ticket prices</strong> [1].</li>"
            "<li>Print <strong>handouts, 2 slides</strong> to a page, portrait. [1]</li><li>Save as <strong>cable-car</strong> in the <strong>Paper 2</strong> folder.</li></ol>")
    star = {"kind": "star"}
    checks = [count(6), NOBLANK, source(HILL), master("The headings are dark blue on the master", "t=c.darkblue"), chk("follows", "Every slide follows the master", "{got}. Click that slide, then click Reset."), numbers("Every slide has an automatic slide number"), layout(1, "title", "Title Slide"), layout(3, "two", "Two Content"), levels(5, [1, 2, 1, 2], "Slide 5: the two lines are sub-bullets"),
              plot("Slide 3: a vertical bar chart of up and down only", 3, kind="column", cells=RIDE), plot("Slide 3: the chart title is exact", 3, title="Passengers at the weekend"), plot("Slide 3: both axis titles are exact, and on the right axes", 3, cat="Day", val="Number of Passengers"), plot("Slide 3: the values are above the columns, with a legend", 3, labels="v", place="out", legend=True), plot("Slide 3: the value axis goes from 0 to 350", 3, min=0, max=350), plot("Slide 3: the steps are 50", 3, unit=50),
              plot("Slide 3: the chart is on the right, and every day shows in full", 3, side="right", full=True), tidy(3), exact("Slide 6: the star is 3 cm high and 3 cm wide", 6, star, h=3, w=3), {**chk("media", "Slide 6: the star is in the bottom right corner", "The star {got}.", slide=6, of=star), "corner": "br"}, tidy(6), link("Slide 6: the star is an action button", 6, of=star), link("Slide 6: it goes to Ticket prices", 6, of=star, to="s5"), printed("The handout has 2 slides to a page, in portrait", "h2", True, [1, 2, 3, 4, 5, 6])]
    return paper("Practice paper 2: Kite Hill Cable Car", html, CAR_STEPS, CAR, HILL, ("cable-rides.csv", RIDES), [*BASE, "action", "shape"],
                 "Do the steps in order. After the import, delete the blank slide at the front. For the chart, click A, B and D in the data file. For the star, 29 cm and 14 cm is a good place.", checks, "cable-car", TIP_LAST)


# The final quiz: question, right answer, three wrong ones, why. The place of the right answer comes from POS
QUIZ = [
    ("How do you turn a text file into slides?", ["New Slide > Slides from Outline", "Insert > Table", "File > Print", "Design > Themes"], "Slides from Outline makes a slide from each title in the file."),
    ("In a .txt file, a line starts with one tab. What does it become?", ["A bullet", "The title of a new slide", "A sub-bullet", "A note"], "No tab is a title, one tab is a bullet and two tabs are a sub-bullet."),
    ("What do you do first after an import?", ["Count the slides and look for blank ones", "Print the slides", "Add a transition", "Change the fonts"], "A blank slide or a missing one costs a mark, and it is easy to repair now."),
    ("You want the same heading colour on every slide. Where do you set it?", ["On the slide master", "On slide 1", "In the slide show", "In the notes"], "One change on the master reaches every slide."),
    ("One slide has a red heading and does not follow the master. What do you click?", ["Reset", "Delete", "Hide Slide", "Duplicate"], "Reset takes away the look that somebody gave to this slide only."),
    ("The task wants an automatic slide number. What do you use?", ["Insert > Slide Number", "A text box with a number", "The notes", "A number in the title"], "A typed number is wrong as soon as a slide moves."),
    ("A picture must be 9 cm high and keep its shape. What must be on?", ["Lock aspect ratio", "On Mouse Click", "Header Row", "Loop continuously"], "Then the width follows the height, and the picture is not stretched."),
    ("Which chart compares sales on five days with columns side by side?", ["Clustered Column", "Pie", "Stacked Bar", "A table"], "The exam calls it a vertical bar chart."),
    ("The data file has five columns, but the task asks for two. What do you copy?", ["Only the two columns that you need", "All the columns", "Only the first row", "Nothing. You type a new title"], "Extra data in a chart loses the mark for the right data."),
    ("What does Major mean in Format Axis?", ["The step between the numbers", "The biggest number", "The title of the axis", "The first number"], "With Major 50, the axis shows 0, 50, 100 and so on."),
    ("The task says: extract the largest sector. What do you do?", ["Pull this sector out of the pie", "Delete this sector", "Give it another colour", "Print this sector"], "Extract means that one sector stands a little outside the pie."),
    ("The video must start by itself. Which Start setting is right?", ["Automatically", "When Clicked On", "In Click Sequence", "On Mouse Click"], "Then the video plays as soon as its slide comes."),
    ("A slide is not for the audience, but you must keep it. What do you do?", ["Hide it", "Delete it", "Make it black", "Move it to the end"], "A hidden slide stays in the file and is left out in the show."),
    ("You link the words \u201cour menu\u201d to menu.pdf. Which choice is right?", ["Existing File or Web Page", "Place in This Document", "E-mail Address", "ScreenTip"], "The file is outside the presentation."),
    ("How do you make a sun shape into an action button?", ["Select it, then Insert > Action", "Type Button in it", "Animate it", "Print it"], "Action Settings then asks where the button goes."),
    ("Where do you test a link?", ["In the slide show", "In Slide Sorter view", "In the print preview", "On the slide master"], "Click every link once in the show."),
    ("Each slide must stay for 8 seconds. Where do you type 8?", ["In After", "In Duration", "In Delay", "In Slides"], "Duration is only the speed of the transition."),
    ("A show runs in a shop window all day. What does it need, beside the timings?", ["The loop", "A speaker", "Handouts", "A password"], "Loop continuously until 'Esc' starts the show again after the last slide."),
    ("You print a handout with 2 slides to a page. There are 8 slides, and 2 are hidden and left out. How many pages?", ["3", "4", "8", "2"], "Six slides are left, and two fit on each page."),
    ("What makes a screenshot good evidence?", ["It shows the setting and is big enough to read", "It is very small", "It shows the first slide", "It has a nice border"], "The examiner sees only the picture, so the setting must be in it."),
]


def lessons():
    out = []
    train = [first("Toy Train Day", "At the old station"), slide("What you can see", "Twelve small trains", "A bridge made of matches"), slide("Before you come", "Bring some coins", "The tickets are at the gate"), slide("Volunteers only", "Come at eight", "Bring tools"), slide("See you there", "Read what to bring first")]
    bad = [train[0], {**train[1], "notes": "show the smallest train."}, {**train[2], "hidden": True}, *train[3:]]
    turn = [*train[:2], slide("Before you come", "Bring some coins", "For the small cafe"), *train[3:]]
    good = [*turn[:2], {**turn[2], "body": ["Bring some coins", {"t": "For the small cafe", "f": "lv:1"}]}, *turn[3:]]
    out.append({
        "id": "plan-your-time", "title": "Plan Your Time",
        "summary": "Know how long each step can take, and what to do with a hard one.",
        "steps": [
            {"type": "learn", "title": "Marks tell you the time",
             "html": "<p>The numbers in the task are your clock. Each one tells you how much the step is worth.</p><!--term--><!--term--><!--term--><p>In the two papers of this section there are 18 marks. That is about <strong>35 minutes</strong>.</p>",
             "terms": [term("Marks in brackets"), term("Command word"), term("Final check")], "image": img("two-minutes-for-each-mark"), "powerpoint": TIP_PLAN,
             "cheat": [{"code": "2 minutes for each mark", "say": "How long a step can take"}, {"code": "Read, do, check", "say": "The three parts of your time"}]},
            {"type": "quiz", "ask": "A step ends with [3]. About how long can it take?",
             "options": ["6 minutes", "3 minutes", "30 minutes", "1 minute"], "answer": 0, "explain": "Two minutes for each mark: 3 x 2 = 6."},
            {"type": "learn", "title": "Read like an examiner",
             "html": "<p>Each part of a step can be a mark. Look at this one:</p><p>\u201c<strong>Hide</strong> the slide <strong>Volunteers only</strong>.\u201d</p><ul><li>The command word is <strong>hide</strong>. Do not delete it.</li><li>The slide has a name. Look for the title, not for a number.</li></ul>"
                     "<p>And this one: \u201cAdd the notes <strong>Show the smallest train.</strong>\u201d Here every letter counts, the full stop too.</p>",
             "image": img("command-words"), "remember": REM[1]},
            {"type": "quiz", "ask": "You have been stuck for four minutes at a step with 1 mark. What is the best plan?",
             "options": ["Mark it, go on, and come back later", "Try until it works", "Start the presentation again", "Stop and hand it in"], "answer": 0, "explain": "The time of one hard mark can bring you two or three easy ones."},
            {"type": "fill", "ask": "Complete the plan for 35 minutes.",
             "code": ["5 minutes: [[read]] it all.", "25 minutes: do the [[steps]].", "5 minutes: the final [[check]].", "Then [[save]] again."],
             "extra": ["guess", "print"], "explain": "Reading first is not lost time. You see which steps belong together."},
            {"type": "code", "title": "Find the mistakes: two lost marks",
             "html": "<p>The task was:</p><ol><li><strong>Hide</strong> the slide <strong>Volunteers only</strong>. [1]</li><li>Slide 2: add these notes exactly: <strong>Show the smallest train.</strong> [1]</li></ol><p>Somebody worked too fast, and both marks are lost. Do the final check and repair the slides.</p>",
             "deck": deck(*bad, tools=["show", "hide", "notes"], at=2), "powerpoint": TIP_LAST,
             "hint": "Which slide has a line through its number? Bring it back and hide the right one. Then look at the first letter of the notes.",
             "checks": [hidden("Only the slide Volunteers only is hidden", 4), notes("Slide 2 has the exact notes", 2, "Show the smallest train.")],
             "solution": lines(train, "[Unhide slide 3]", "[Hide slide 4]", "[Notes of slide 2: Show the smallest train.]")},
            {"type": "code", "title": "Your turn: five marks in ten minutes",
             "html": "<p>Look at the time, then start.</p><ol><li>Every slide, the title slide too, has an automatic slide number. [1]</li><li>Slide 3: make <strong>For the small cafe</strong> a sub-bullet. [1]</li><li>Slide 5: link only the words <strong>what to bring</strong> [1] to the slide <strong>Before you come</strong> [1].</li><li>Print handouts, <strong>2 slides</strong> to a page, portrait. [1]</li><li>Save as <strong>toy-trains</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*turn, tools=["show", "footer", "list", "link", "print"], save=SAVE_IN),
             "hint": "Five marks, so about ten minutes. Slide numbers: leave Don\u2019t show on title slide empty and click Apply to All.",
             "checks": [numbers("Every slide has an automatic slide number"), levels(3, [1, 2], "Slide 3: the line about the cafe is a sub-bullet"), link("Slide 5: only \u201cwhat to bring\u201d has the link", 5, "what to bring"), link("Slide 5: it goes to Before you come", 5, "what to bring", to="s3"), printed("The handout has 2 slides to a page, in portrait", "h2", True, [1, 2, 3, 4, 5]), same(*turn), saved("toy-trains")],
             "solution": lines(good, "[Slide numbers: on]", '[Link "what to bring", slide 5: slide 3]', "[Print 2 Slides: all slides, Portrait]", "[Save as toy-trains in Paper 2]")},
        ]})

    before = lambda more: f"<ol><li>Look at the time and write it down.</li><li>Read all the steps. They are above the slides.</li><li>Click <strong>Full screen</strong> to have more room.</li><li>Click <strong>Submit</strong> only at the end. It tells you which steps are right.</li></ol><p>{more}</p>"   # noqa: E731
    real = lambda files, more: {"type": "learn", "title": "Now try it in PowerPoint", "practice": True, "after": f"<p>{more}</p>",   # noqa: E731
                                "html": f"<p>Do the same paper in the real program, with a clock beside you.</p><ol><li>Download {files}.</li><li>Open a new, blank presentation. Import the text file, and open the .csv file in Excel to copy the data.</li><li>Open a Word document for your evidence. Put your name in it first.</li><li>Take a screenshot of the print settings. You do not need paper.</li><li>Do all the steps in 35 minutes.</li></ol>"}
    out.append({
        "id": "practice-paper-1-ice-cave", "title": "Practice Paper 1: Frost Hollow Ice Cave",
        "summary": "A full presentation task with 18 marks: an import, a master slide, a pie chart, notes, a link and handouts.",
        "steps": [
            {"type": "learn", "title": "Before you start", "html": "<p>This paper is like the presentation task in the exam. It has <strong>18 marks</strong>.</p>" + before("Your work is saved in this browser. You can stop and come back."), "powerpoint": TIP_ALONE, "remember": REM[2]},
            paper_1(),
            real("<strong>ice-cave.txt</strong> and <strong>ice-visitors.csv</strong>", "Compare your slides with the first model answer. Give yourself the marks, step by step."),
        ]})
    out.append({
        "id": "practice-paper-2-cable-car", "title": "Practice Paper 2: Kite Hill Cable Car",
        "summary": "Another full task with 18 marks: an .rtf file, sub-bullets, a bar chart with a scale and an action button.",
        "steps": [
            {"type": "learn", "title": "Before you start", "html": "<p>This paper has <strong>18 marks</strong> too, with other skills. Which steps of paper 1 were wrong? Read their notes first.</p>" + before("Try to be faster than in paper 1."), "powerpoint": TIP_ALONE, "remember": REM[3]},
            paper_2(),
            real("<strong>cable-car.rtf</strong> and <strong>cable-rides.csv</strong>", "Do the new slides have another colour or font? Select them all and click <strong>Reset</strong>. Then compare your slides with the second model answer."),
        ]})

    out.append({
        "id": "final-quiz-and-certificate", "title": "Final Quiz and Certificate", "certificate": True, "certificate_text": "and finished two exam-style papers with a master slide, charts, links, notes and handouts.",
        "summary": "Answer 20 questions about the whole course, and print your certificate.",
        "steps": [
            {"type": "learn", "title": "Look how far you have come",
             "html": "<p>You can do a whole presentation task now, from the text file to the last check:</p><ul><li>import slides and repair them</li><li>set the look once, on the slide master</li><li>place shapes, callouts and tables exactly</li><li>make charts with the right data, titles and scale</li><li>add video, sound and movement</li><li>link words, pictures and buttons</li><li>set up a show, and print notes and handouts</li></ul><p>Now answer <strong>20 questions</strong> about the whole course.</p>"},
            *[{"type": "quiz", "title": f"Question {n} of 20", "ask": q, "options": o, "answer": 0, "explain": why} for n, (q, o, why) in enumerate(QUIZ, 1)],
            {"type": "learn", "title": "What next?",
             "html": "<p>Well done! You can now make a presentation that matches a task exactly. Choose what to learn next:</p><ul><li><a href=\"../igcse-ict/presentations.html\"><strong>Unit 19, Presentations</strong></a>: the exam unit that goes with this course.</li>"
                     "<li><a href=\"../word-igcse/index.html\"><strong>Word Intermediate (for IGCSE ICT)</strong></a>: styles, columns, tables and pictures in documents.</li><li><a href=\"../excel-igcse/index.html\"><strong>Excel Intermediate (for IGCSE ICT)</strong></a>: formulas, functions and models.</li>"
                     "<li><a href=\"../access-igcse/index.html\"><strong>Access Intermediate (for IGCSE ICT)</strong></a>: tables, queries and reports.</li></ul><p>Click <strong>Finish lesson</strong> to get your certificate.</p>"},
        ]})
    return out


POS = [2, 0, 3, 1, 0, 2, 1, 3]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-8.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-8.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
