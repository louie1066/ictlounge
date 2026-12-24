"""Builds content/powerpoint-igcse/section-1.json (PowerPoint for IGCSE ICT, Section 1 Slides from a Text File). Run: python3 scripts/make_powerpoint_igcse_section1.py
Diagrams: scripts/make_powerpoint_igcse_diagrams.py. Notes: scripts/make_powerpoint_igcse_notes1.py. Practice files: scripts/make_powerpoint_igcse_practice.py.

Tasks are as in PowerPoint Basic ("deck", "checks", "solution"). "files" in a deck are the files that Slides from Outline can bring in (js/powerpoint-igcse.js).
All data and tasks are original. Nothing is copied from exam papers or from the Unit 19 booklet.
Checked on 25 Dec 2026 against Microsoft support, Create a PowerPoint presentation from an outline: Home > New Slide > Slides from Outline takes .docx, .rtf and .txt; a line of a
.txt file with no indent is the title of a new slide; Heading 1 and Heading 2 in a Word file; a file with neither gives one slide for each paragraph; Normal text is not sent;
PowerPoint for Mac takes a Word document only when it is saved as .rtf. Indezine, Import Outlines in PowerPoint 365 (Windows and Mac): the import only adds slides, so the
first, empty one stays; the look of the headings comes with them; on a Mac the command is called Outline.
Not found on a Microsoft page, so in claude/powerpoint-igcse-checks-for-mark.md: the layout of the new slides, empty lines in a file, and spaces in place of tabs."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_diagrams import ALT  # noqa: E402
from make_powerpoint_section1 import SAVE, chk, deck, first, slide  # noqa: E402
from make_powerpoint_section2 import DEL, LAYOUT, txt  # noqa: E402

PC = Path(__file__).resolve().parent.parent / "content" / "powerpoint-igcse"
BASIC = "../powerpoint-course/"
TOOLS = ["new", "layout", "delete"]

# Key word cards and Remember boxes, as Mark approved them (25 Dec 2026)
T = {
    "Text file": "A file that holds only words, with no colours or pictures. Its name often ends in .txt.",
    ".rtf": "A text file that can also keep simple styles, such as headings and bold.",
    "Source file": "A file you are given to use in a task.",
    "Import": "To bring the contents of one file into another program.",
    "Outline": "The titles and points of a presentation, written as a list.",
    "Slides from Outline": "The PowerPoint tool that turns an outline file into slides.",
    "Indent": "A space at the start of a line. In a .txt outline, an indented line goes under the title above it.",
    "Demote": "To move a bullet down one level, so it becomes a sub-bullet.",
    "Promote": "To move a bullet up one level.",
    "Evidence": "Proof that you did a step, such as a printout or a screenshot.",
}
REM = {
    1: ["Read the whole task first.", "Do the steps in order, and save after each one."],
    2: ["The layout decides which boxes a slide has.", "Check it before you type."],
    3: ["In a .txt file, a line with no indent becomes a slide title.", "Indented lines go under it."],
    4: ["Choose Home > New Slide > Slides from Outline, then pick your file."],
    5: ["Count the slides. Delete blank ones.", "Do not change the words you were given."],
    6: ["Press Tab at the start of a bullet to demote it, and Shift + Tab to promote it."],
}

# "In PowerPoint" and "Exam tip" boxes
OUTLINE = {"path": "Home > New Slide (the small arrow) > Slides from Outline", "note": "Find your file in the Insert Outline box, then click <strong>Insert</strong>. If the file does not open, close it in the other program first. "
           "On a Mac, the command may be called <strong>Outline</strong>, and a Word file must be saved as .rtf first. PowerPoint for the web does not have this tool."}
LEVELS = {"path": "Home > Increase List Level (or Decrease List Level)", "win": "Tab (or Shift + Tab)", "note": "Click at the <strong>start</strong> of the line, before the first letter. In the middle of a line, Tab only adds a gap."}
RESET = {"path": "Home > Reset", "note": "Click the thumbnail first. To reset all the slides, click one thumbnail, press <kbd>Ctrl</kbd> + <kbd>A</kbd>, then click <strong>Reset</strong>."}
TIP_ORDER = {"exam": True, "title": "Exam tip: work in order", "note": "Later steps often need the earlier ones. Tick each step on the question paper when it is done, and press <kbd>Ctrl</kbd> + <kbd>S</kbd>."}
TIP_EXACT = {"exam": True, "title": "Exam tip: copy exactly", "note": "When a task gives you words to type, copy every capital letter, space and full stop. A small slip can cost the mark."}
TIP_WORDS = {"exam": True, "title": "Exam tip: leave the words alone", "note": "Do not improve or correct the text of a source file, unless the task tells you to."}
TIP_PROOF = {"exam": True, "title": "Exam tip: save your proof", "note": "If a task asks for evidence of a step, take a screenshot before you go on. On Windows, press <kbd>Windows</kbd> + <kbd>Shift</kbd> + <kbd>S</kbd> and drag over the part you need. "
             "Then paste it into your Evidence Document. Make sure that the words in it are easy to read."}
TIP_FINISH = {"exam": True, "title": "Exam tip: look at every slide", "note": "When you finish, go through all the slides once and compare them with the task, line by line."}


def term(word):
    return {"word": word, "say": T[word]}


def img(name):
    return {"src": f"powerpoint-igcse/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def tf(name, *lines):   # a .txt file. A line starts with > for each tab
    out = []
    for x in lines:
        bare = x.lstrip(">")
        out.append("\t" * (len(x) - len(bare)) + bare)
    return {"name": name, "text": "\n".join(out)}


def rtf(name, *lines, plain=False, **kw):   # an .rtf file: "# " Heading 1, "## " Heading 2, "### " Heading 3, or Normal
    paras = []
    for x in lines:
        n = len(x) - len(x.lstrip("#"))
        paras.append([f"Heading {n}" if n and not plain else "Normal", x.lstrip("#").strip()])
    return {"name": name, "paras": paras, **kw}


def made(f):   # the slides that the import makes, as slidesOf() in js/powerpoint-igcse.js
    if "text" in f:
        rows = [(len(x) - len(x.lstrip("\t")), x.lstrip("\t")) for x in f["text"].split("\n")]
    else:
        styled = any(s in ("Heading 1", "Heading 2") for s, _ in f["paras"])
        rows = [(int(s[-1]) - 1 if s != "Normal" else 0, x) for s, x in f["paras"] if not styled or s != "Normal"]
    out = []
    for level, words in rows:
        line = {"t": words, **({"look": f["look"]} if f.get("look") else {})}
        if not level:
            out.append(slide([line] if f.get("look") else words))
        else:
            out[-1]["body"].append({**line, "f": "lv:1"} if level == 2 else line if f.get("look") else words)
    return out


def bare(x):
    return x["t"] if isinstance(x, dict) else x


def lines(slides, *done):   # a finished presentation as solution lines
    out = []
    names = {"title": "Title Slide", "content": "Title and Content", "two": "Two Content", "section": "Section Header", "only": "Title Only"}
    for n, s in enumerate(slides, 1):
        t = s["title"]
        out += [f"Slide {n}", "Layout: " + names[s["layout"]], "Title: " + (bare(t[0]) if isinstance(t, list) else t)]
        if s["layout"] == "title":
            out += ["Subtitle: " + s["subtitle"]] if s.get("subtitle") else []
            continue
        dash = lambda x: ("-- " if isinstance(x, dict) and "lv:1" in x.get("f", "") else "- ") + bare(x)   # noqa: E731
        out += [dash(x) for x in s.get("body", [])]
        if s.get("body2"):
            out += ["Right box:"] + [dash(x) for x in s["body2"]]
    return out + list(done)


def came(f, after=1):   # the solution line for an import
    return f"[Slides from Outline: {f['name']}, after slide {after}]"


def source(f, **kw):   # every word of the file is on the slides
    want = [[bare(s["title"][0]) if isinstance(s["title"], list) else s["title"], [bare(x) for x in s["body"]]] for s in made(f)]
    return chk("source", f"Every word is the same as in {f['name']}", "The words should be the same as in " + f["name"] + ". {got}.", want=want, **kw)


def count(n):
    return chk("slides", f"There are {n} slides", f"There should be {n} slides. " + "There are {got}.", is_=n)


def layout(n, is_, name):
    return chk("layout", f"Slide {n} has the layout {name}", f"Slide {n} should have the layout {name}. It has " + "{got}.", slide=n, is_=is_)


def levels(n, is_, label, box="body"):
    return chk("levels", label, f"The bullet levels on slide {n} are not right yet. " + "{got}.", slide=n, box=box, is_=is_)


def exact(n, box, words, where):
    return chk("text", f"Slide {n}: the {where} is exactly {words}", f"On slide {n}, the {where} should be exactly: {words}. It is " + "{got}. Check the capital letters too.", slide=n, box=box, is_=words, exact=True)


NOBLANK = chk("no_empty", "No slide is blank", "Delete the slides that are blank. Blank slides: {got}.")

TIDES = tf("tides.txt", "The sea", ">It goes up", ">It goes down", ">>Twice a day", "The Moon", ">It pulls the water")
CLUB = tf("night-sky-club.txt", "Night Sky Club", ">Look up and learn", "What we do", ">Meet on Friday evenings", ">Look at the Moon and the planets", ">Take photos of the stars", "What to bring", ">Warm clothes", ">A torch with a red light",
          ">Red light is easier on your eyes in the dark", ">A notebook", "What you can see", ">Craters on the Moon", ">Bright planets", ">Groups of stars called constellations", "How to join", ">Come to room 12", ">Ask for Ms Varga",
          "See you on Friday", ">We start at 7 pm")


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    cycle = [first("Cycle to School", "By the Travel Team"), slide("Last year's bus times", "Not needed any more"), slide("Where to leave your bike", "In the blue shed"), slide("Stay safe", "Wear a helmet")]
    out.append({
        "id": "the-presentation-task", "title": "The Presentation Task in Paper 2",
        "summary": "See the four parts of the presentation task, and learn why the order of the steps matters.",
        "steps": [
            {"type": "learn", "title": "What you are asked to do",
             "html": "<p>In IGCSE ICT, you make a presentation in <strong>Paper 2</strong>. You work at a computer. The paper also has document and database tasks. It lasts 2 hours 15 minutes and has 70 marks.</p>"
                     "<p>You do not write the slides from nothing. You get the words in a <strong>source file</strong>.</p><!--term--><p>Then you follow numbered steps. Most of them belong to one of four parts.</p>",
             "terms": [term("Source file")], "image": img("presentation-task"),
             "after": "<p>This course teaches the parts in the same order. In this section, you learn part 1: turning a text file into slides.</p><p>If you are not taking the exam, these skills will help you with any big presentation.</p>",
             "cheat": [{"code": "Source file", "say": "A file you are given to use in a task"}]},
            {"type": "quiz", "ask": "Where do most of the words for your slides come from?",
             "options": ["A source file that you are given", "A website that you search for", "Your own ideas", "The spelling checker"],
             "answer": 0, "explain": "The words are in a source file. You bring them into PowerPoint, and you do not change them."},
            {"type": "learn", "title": "Read first, then work in order",
             "html": "<p>Many steps depend on an earlier one. If you delete a slide, all the slides after it get a new number. A step that says <strong>slide 4</strong> then means a different slide.</p>"
                     "<p>So read the whole task before you start. Then do the steps one by one.</p><p>Try it: look at slide 4. Now delete slide 2. Which slide is number 4 now?</p>",
             "deck": deck(first("Our Pond", "By Class 9"), slide("Old notes", "Not needed"), slide("Frogs", "They lay eggs in spring"), slide("Newts", "They hide under stones"), slide("Dragonflies", "They hunt in the air"), tools=["delete"], at=4),
             "after": "<p>Slide 4 was Newts. After you delete a slide, it is Dragonflies.</p>",
             "powerpoint": TIP_ORDER, "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "Step 5 says: delete slide 2. Step 6 says: type your name on slide 3. Ben does step 6 first, then step 5. What goes wrong?",
             "deck": deck(slide("Welcome"), slide("Old notes"), slide("Our team"), slide("Contact us")),
             "options": ["His name is on the wrong slide", "His name is deleted", "He cannot delete slide 2 any more", "Nothing goes wrong"],
             "answer": 0, "explain": "He typed on Our team. After step 5, slide 3 is Contact us. His name should be there."},
            {"type": "fill", "ask": "Complete the sentences about the task.",
             "code": ["Read the [[whole]] task first.", "Do the steps in [[order]].", "[[Save]] after each one."],
             "extra": ["first", "Print"],
             "explain": "Read first, work in order, and save often. Then a problem never costs you much work."},
            {"type": "code", "title": "Find the mistake: not copied exactly",
             "html": "<p>The task says: <strong>Enter the title River Safety Week</strong>. Someone typed it with small letters, and one word is wrong.</p><p>Correct the title. Leave the subtitle as it is.</p>",
             "deck": deck(first("River safe week", "3 to 7 June"), tools=[]), "powerpoint": TIP_EXACT,
             "hint": "It has to say River Safety Week, with three capital letters. Click after the word safe and change it.",
             "checks": [exact(1, "title", "River Safety Week", "title"), txt(1, "subtitle", "3 to 7 June", "The subtitle is still 3 to 7 June")],
             "solution": lines([first("River Safety Week", "3 to 7 June")])},
            {"type": "code", "title": "Your turn: three steps in order",
             "html": "<p>Do these steps, one by one.</p><ol><li>Delete slide 2.</li><li>On slide 2, add a second bullet: <strong>Bring your own lock</strong></li><li>Save the presentation as <strong>cycle-talk</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*[{**s, "lock": ["title"]} if n != 1 else s for n, s in enumerate(cycle)], tools=["delete"], save={"folders": ["Documents", "Paper 2"], "name": "Presentation1"}),
             "hint": "Do step 1 first. Then slide 2 is Where to leave your bike. Click after the d in shed, press Enter and type the new bullet.",
             "checks": [count(3), chk("order", "The slides are Cycle to School, Where to leave your bike and Stay safe", "These are not the right three slides. {got}.", is_=["Cycle to School", "Where to leave your bike", "Stay safe"]),
                        chk("text", "The second bullet on slide 2 is exactly Bring your own lock", "The second bullet on slide 2 should be exactly: Bring your own lock. It is {got}.", slide=2, box="body", line=2, is_="Bring your own lock", exact=True),
                        chk("saved", "It is saved as cycle-talk in the Paper 2 folder", "Save the presentation as cycle-talk in the Paper 2 folder. Now the file {got}.", name="cycle-talk", folder="Paper 2")],
             "solution": lines([cycle[0], slide("Where to leave your bike", "In the blue shed", "Bring your own lock"), cycle[3]], "[Save as cycle-talk in Paper 2]")},
        ]})

    # ---------- Lesson 2 ----------
    two = {"layout": "two", "title": "Day or night?", "body": ["Take a map", "Wear a hat"], "body2": ["Take a torch"]}
    out.append({
        "id": "recap-layouts-bullets-and-saving", "title": "Quick Recap: Layouts, Bullets and Saving",
        "summary": "Practise three skills from PowerPoint Basic that you need in every task: layouts, bullets and saving.",
        "steps": [
            {"type": "learn", "title": "The layout comes first",
             "html": "<p>A <strong>layout</strong> decides which boxes a slide has. A task often names the layout, such as <strong>Title Slide</strong>.</p>"
                     "<p>Try it: click <strong>Layout</strong> and give slide 2 each of the layouts in the picture. Watch what happens to the boxes.</p>",
             "image": img("four-layouts"), "deck": deck(first("A Walk in the Hills", "By Lea"), slide("What to take", "A map", "Water"), tools=["layout"], at=2),
             "powerpoint": LAYOUT, "after": f"<p>If this is new to you, do <a href=\"{BASIC}slide-layouts.html\">Slide Layouts</a> in PowerPoint Basic first.</p>",
             "cheat": [{"code": "Home > Layout", "say": "Choose which boxes a slide has"}], "remember": REM[2]},
            {"type": "quiz", "ask": "A task says: use a layout with a title and two lists side by side. Which one is it?",
             "options": ["Two Content", "Title Slide", "Title Only", "Title and Content"],
             "answer": 0, "explain": "Two Content has a title and a box on each side."},
            {"type": "learn", "title": "Bullets, Undo and saving",
             "html": "<p>In a content box, each press of <kbd>Enter</kbd> starts a new bullet. <kbd>Ctrl</kbd> + <kbd>Z</kbd> takes back your last change.</p>"
                     "<p>Save with the exact file name in the task. PowerPoint adds <strong>.pptx</strong> for you.</p><p>Try it: add the bullet <strong>A whistle</strong>. Then save the file as <strong>hill-walk</strong>.</p>",
             "deck": deck(slide("What to take", "A map", "Water"), tools=[], save={"folders": ["Documents", "Paper 2"], "name": "Presentation1"}),
             "powerpoint": SAVE, "after": f"<p>You can read more in <a href=\"{BASIC}saving-a-presentation.html\">PowerPoint Basic</a>.</p>",
             "cheat": [{"code": "Ctrl + S", "say": "Save, after every step of a task"}, {"code": "Ctrl + Z", "say": "Take back the last thing you did"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "You give this slide the layout Two Content. Where are the two bullets?",
             "deck": deck(slide("What to take", "A map", "Water")),
             "options": ["Both are in the left box", "Both are in the right box", "One is in each box", "They are deleted"],
             "answer": 0, "explain": "The words stay together in the first box, on the left. The right box is empty and ready for more."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["The [[layout]] sets the boxes.", "[[Enter]] starts a new bullet.", "Ctrl + [[S]] saves the file."],
             "extra": ["theme", "Z"],
             "explain": "Check the layout first, then type, then save."},
            {"type": "code", "title": "Find the mistake: the first slide",
             "html": "<p>The task says: <strong>Slide 1 must have the layout Title Slide</strong>. The words are right, but the layout is not.</p><p>Give slide 1 the right layout. Do not type anything.</p>",
             "deck": deck(slide("Paint a Mural", "By the Art Club", lock=True), slide("What we need", "Paint", "Brushes", lock=True), tools=["layout"]),
             "hint": "Click the thumbnail of slide 1. Then click Layout and Title Slide.",
             "checks": [layout(1, "title", "Title Slide"), layout(2, "content", "Title and Content"), txt(1, "subtitle", "By the Art Club", "By the Art Club is the subtitle now")],
             "solution": lines([first("Paint a Mural", "By the Art Club"), slide("What we need", "Paint", "Brushes")])},
            {"type": "code", "title": "Your turn: add a slide and save",
             "html": "<ol><li>Add slide 2 with the layout <strong>Two Content</strong>.</li><li>Title: <strong>Day or night?</strong></li><li>Left box: two bullets, <strong>Take a map</strong> and <strong>Wear a hat</strong></li><li>Right box: one bullet, <strong>Take a torch</strong></li>"
                     "<li>Save the file as <strong>walk-talk</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(first("A Walk in the Hills", "By Lea", lock=True), tools=["new", "layout"], save={"folders": ["Documents", "Paper 2"], "name": "Presentation1"}),
             "hint": "Click the small arrow beside New Slide, then Two Content. Press Enter after Take a map to start the second bullet.",
             "checks": [count(2), layout(2, "two", "Two Content"), txt(2, "title", "Day or night?"),
                        chk("text", "The first bullet on the left is Take a map", "The first bullet in the left box should be: Take a map. It is {got}.", slide=2, box="body", line=1, is_="Take a map"),
                        chk("text", "The second bullet on the left is Wear a hat", "The second bullet in the left box should be: Wear a hat. It is {got}.", slide=2, box="body", line=2, is_="Wear a hat"),
                        txt(2, "body2", "Take a torch"), chk("saved", "It is saved as walk-talk in the Paper 2 folder", "Save the presentation as walk-talk in the Paper 2 folder. Now the file {got}.", name="walk-talk", folder="Paper 2")],
             "solution": lines([first("A Walk in the Hills", "By Lea"), two], "[Save as walk-talk in Paper 2]")},
        ]})

    # ---------- Lesson 3 ----------
    owls = tf("owls.txt", "Owls", ">They hunt at night", ">They hear very well", "What owls eat", ">Mice", ">Insects")
    swim = tf("swimming.txt", "Learn to Swim", ">Lessons on Mondays", "What to bring", ">A towel", ">Goggles")
    hut = tf("bird-hut.txt", "Our bird hut", ">Open every day", "Be quiet", ">Birds hear you")
    out.append({
        "id": "how-a-text-file-becomes-slides", "title": "How a Text File Becomes Slides",
        "summary": "See how tabs in a .txt file, or headings in an .rtf file, decide what is a title and what is a bullet.",
        "steps": [
            {"type": "learn", "title": "Words with no colours or pictures",
             "html": "<p>The words for your slides are often in a <strong>text file</strong>.</p><!--term--><p>The file is an <strong>outline</strong>: it has the titles, with the points under them.</p><!--term-->"
                     "<p>PowerPoint has to know which lines are titles. In a .txt file, each <strong>indent</strong> tells it.</p><!--term--><p>You make an indent with the <kbd>Tab</kbd> key. In the picture, an arrow shows each tab.</p>",
             "terms": [term("Text file"), term("Outline"), term("Indent")], "image": img("text-file-to-slides"),
             "after": "<p>Look at the line <strong>Twice a day</strong>. It has two tabs, so it is a point under a point: a sub-bullet.</p>",
             "cheat": [{"code": "No tab", "say": "The line is the title of a new slide"}, {"code": "One tab", "say": "The line is a bullet"}, {"code": "Two tabs", "say": "The line is a sub-bullet"}], "remember": REM[3]},
            {"type": "quiz", "ask": "How many slides does this file make?", "file": owls,
             "options": ["2", "6", "4", "1"],
             "answer": 0, "explain": "Only two lines have no tab: Owls, and What owls eat. Each one is the title of a slide."},
            {"type": "learn", "title": "An .rtf file has headings",
             "html": "<p>Some source files end in <strong>.rtf</strong>.</p><!--term--><p>Here the tabs do not matter. PowerPoint looks at the <strong>styles</strong>:</p><ul><li><strong>Heading 1</strong> becomes the title of a slide.</li><li><strong>Heading 2</strong> becomes a bullet.</li><li>Text with the style Normal stays out.</li></ul>"
                     "<p>What if the file has no headings at all? Then every line becomes a slide of its own.</p>",
             "terms": [term(".rtf")], "image": img("rtf-heading-styles"),
             "after": "<p>A Word document (.docx) works in the same way as an .rtf file.</p>",
             "cheat": [{"code": "Heading 1", "say": "In .rtf: the title of a new slide"}, {"code": "Heading 2", "say": "In .rtf: a bullet"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "This .rtf file has no heading styles. What happens when you bring it into PowerPoint?", "file": rtf("tea.rtf", "Make tea", "Boil the water", "Wait four minutes", plain=True),
             "options": ["You get three slides", "You get one slide with two bullets", "You get one slide with three bullets", "PowerPoint cannot open the file"],
             "answer": 0, "explain": "With no Heading 1 or Heading 2, every line becomes a slide. Then you know that something is wrong with the file, or that you chose the wrong one."},
            {"type": "fill", "ask": "Complete the sentences about text files.",
             "code": ["In a .txt file, a line with", "no indent is a [[title]].", "One [[tab]] makes a bullet.", "In an .rtf file, [[Heading 1]]", "makes a title."],
             "extra": ["footer", "Heading 2"],
             "explain": "Tabs decide in a .txt file. Heading styles decide in an .rtf file."},
            {"type": "code", "title": "Find the mistake: a title that is not a title",
             "html": "<p>Someone typed these slides from the file. One line with a tab became a slide by mistake.</p><ul><li>Delete the slide that should not be there.</li><li>Type its words where they belong.</li></ul>", "file": swim,
             "deck": deck(slide("Learn to Swim", "Lessons on Mondays"), slide("What to bring", "A towel"), slide("Goggles"), tools=["delete"]),
             "hint": "Goggles has a tab in front of it, so it is a bullet under What to bring. Delete slide 3, then type Goggles as the second bullet on slide 2.",
             "checks": [count(2), source(swim)], "solution": lines(made(swim))},
            {"type": "code", "title": "Your turn: be the computer",
             "html": "<p>Make the slides that PowerPoint would make from this file. Type the words exactly as they are.</p>", "file": hut,
             "deck": deck(slide(), tools=["new"]),
             "hint": "Two lines have no tab, so you need two slides. Type the title and the bullet of slide 1, then click New Slide.",
             "checks": [count(2), chk("order", "The titles are Our bird hut and Be quiet", "The titles are not right yet. {got}.", is_=["Our bird hut", "Be quiet"]), source(hut)],
             "solution": lines(made(hut))},
        ]})

    # ---------- Lesson 4 ----------
    kite25 = tf("kite-day-2025.txt", "Kite Day 2025", ">On the beach", "What to bring", ">A kite")
    kite26 = tf("kite-day-2026.txt", "Kite Day 2026", ">On the hill", "What to bring", ">A kite", ">A warm coat", "If it rains", ">We meet in the hall")
    shop = tf("shopping.txt", "Shopping list", ">Bread", ">Milk")
    honey = rtf("honey.rtf", "# How bees make honey", "## They collect nectar from flowers", "## They carry it to the hive", "# Why we need bees", "## They help fruit to grow")
    reef = tf("coral-reef.txt", "What a reef is", ">Coral animals build it", ">It grows very slowly", "Who lives there", ">Clownfish", ">Turtles")
    blank = first()
    out.append({
        "id": "slides-from-outline", "title": "Import with Slides from Outline",
        "summary": "Turn a source file into slides with a few clicks, and make sure that they go in the right place.",
        "steps": [
            {"type": "learn", "title": "Bring in the whole file",
             "html": "<p>You could copy and paste each line, but that is slow and it is easy to miss one. It is better to <strong>import</strong> the file.</p><!--term--><p>The tool for this is <strong>Slides from Outline</strong>.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the small arrow beside <strong>New Slide</strong>.</li><li>Click <strong>Slides from Outline</strong>, at the end of the list.</li><li>Click <strong>tides.txt</strong> and look at the tabs. Then click <strong>Insert</strong>.</li></ol>",
             "terms": [term("Import"), term("Slides from Outline")], "image": img("slides-from-outline-menu"),
             "deck": deck(blank, tools=["new", "layout"], files=[TIDES, shop]),
             "after": "<p>PowerPoint itself shows only the file names. Here you can look inside each file, so that you can compare the file with the slides.</p>",
             "powerpoint": OUTLINE, "cheat": [{"code": "Slides from Outline", "say": "Home > New Slide (arrow): turn a file into slides"}], "remember": REM[4]},
            {"type": "quiz", "ask": "Where do you find Slides from Outline?",
             "options": ["At the end of the New Slide list on the Home tab", "In the Picture list on the Insert tab", "In the Themes list on the Design tab", "In the box that opens when you save"],
             "answer": 0, "explain": "Click the arrow on New Slide, not the picture on it. The command is under the layouts."},
            {"type": "learn", "title": "Where the new slides go",
             "html": "<p>The new slides come <strong>after the slide that is open</strong>. The slides that were there already stay.</p>"
                     "<p>So a new, empty presentation keeps its empty first slide. You will deal with that in the next lesson.</p><p>Try it: click slide 1. Then import <strong>honey.rtf</strong>. The new slides go between slide 1 and Thank you.</p>",
             "deck": deck(first("Bees", "By Tom"), slide("Thank you", "Any questions?"), tools=["new", "layout"], files=[honey, shop]),
             "after": "<p>If they go to the wrong place, press <kbd>Ctrl</kbd> + <kbd>Z</kbd>, click the right slide and try again.</p>",
             "cheat": [{"code": "Before you import", "say": "Click the slide that should come before the new ones"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "A new presentation has one empty slide. You import this file. How many slides are there now?", "file": owls,
             "options": ["3", "2", "6", "7"],
             "answer": 0, "explain": "The file makes two slides. The empty slide is still there too, so there are three."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["Click the arrow on [[New Slide]].", "Click Slides from [[Outline]].", "Pick the file.", "Click [[Insert]]."],
             "extra": ["Layout", "Save"],
             "explain": "New Slide, Slides from Outline, your file, Insert."},
            {"type": "code", "title": "Find the mistake: last year's file",
             "html": "<p>The task says: <strong>import kite-day-2026.txt</strong>. Someone chose the file from the year before.</p><ul><li>Take out the wrong slides. You can press <kbd>Ctrl</kbd> + <kbd>Z</kbd>, or delete them.</li><li>Import the right file after slide 1.</li></ul>",
             "deck": deck(first("Come and Fly", "By the Parents' Group", lock=True), *made(kite25), tools=TOOLS, files=[kite25, kite26], history=[[first("Come and Fly", "By the Parents' Group")]], at=2),
             "hint": "Press Ctrl + Z once. Then only slide 1 is left. Read the file names carefully: the right one ends in 2026.",
             "checks": [count(4), chk("text", "Nothing from Kite Day 2025 is left", "The slides from the wrong file are still there. Delete them.", lacks="Kite Day 2025"), source(kite26), chk("order", "The new slides come after slide 1", "The new slides are not in the right place. {got}.", is_=["Come and Fly", "Kite Day 2026", "What to bring", "If it rains"])],
             "solution": lines([first("Come and Fly", "By the Parents' Group"), *made(kite26)], came(kite26))},
            {"type": "code", "title": "Your turn: slides in the middle",
             "html": "<p>Import <strong>coral-reef.txt</strong> so that its slides come <strong>between</strong> the two slides of this talk.</p>",
             "deck": deck(first("Coral Reefs", "By Noor", lock=True), slide("How you can help", "Use less plastic", lock=True), tools=TOOLS, files=[shop, reef], at=2),
             "hint": "Slide 2 is open now. Click slide 1 first. If the slides are in the wrong place, press Ctrl + Z.",
             "checks": [count(4), source(reef), chk("order", "The new slides are between the two old ones", "The order is not right yet. {got}.", is_=["Coral Reefs", "What a reef is", "Who lives there", "How you can help"])],
             "solution": lines([first("Coral Reefs", "By Noor"), *made(reef), slide("How you can help", "Use less plastic")], came(reef))},
        ]})

    # ---------- Lesson 5 ----------
    river = tf("river-trip.txt", "River Trip", ">For all of Year 10", "The plan", ">Meet at 8.30", ">Boat leaves at 9", "Remember", ">Bring a snack")
    bake = tf("bake-sale.txt", "Bake Sale", ">In the main hall", "What we sell", ">Cup cakes", ">Banana bread", "Prices", ">Everything costs 2 dollars")
    games = tf("board-games.txt", "Board Game Night", ">Every Thursday", "Games to try", ">Chess", ">Draughts", ">Dominoes", "Good manners", ">Take turns", ">Put the games away", "Snacks", ">Bring something to share")
    out.append({
        "id": "check-the-import", "title": "Check the Import",
        "summary": "Count your slides, delete the blank ones and make sure that no word has changed.",
        "steps": [
            {"type": "learn", "title": "Three quick checks",
             "html": "<p>An import takes a second, but do not go on yet. Check these three things.</p><ol><li><strong>Count.</strong> The file has one title for each slide. Do you have the same number of slides?</li><li><strong>Delete</strong> the slides that are blank.</li><li><strong>Compare</strong> the words with the file.</li></ol>"
                     "<p>Try it: slide 1 was there before the import, and it is blank. Delete it.</p>",
             "image": img("check-the-import"), "deck": deck(blank, *made(TIDES), tools=["delete"], at=1),
             "after": "<p>Sometimes a task tells you to use the first slide for something. Then keep it. That is why you read the whole task first.</p>",
             "powerpoint": {k: v for k, v in DEL.items() if k == "mouse"}, "cheat": [{"code": "Count", "say": "One slide for each title in the file"}, {"code": "Blank slides", "say": "Right-click the thumbnail, then Delete Slide"}]},
            {"type": "quiz", "ask": "A source file has seven titles. After the import you have eight slides. What do you look for first?",
             "options": ["A blank slide", "A missing picture", "A wrong font", "A spelling mistake"],
             "answer": 0, "explain": "One slide too many is almost always the empty slide that was there before the import."},
            {"type": "learn", "title": "Do not change the words",
             "html": "<p>You may see a word that you would write in another way. Leave it. The text has to stay as it was given to you.</p><p>Some tasks ask you to show <strong>evidence</strong> of a step.</p><!--term-->"
                     "<p>Try it: compare these slides with the file. One word is different. Can you find it?</p>",
             "terms": [term("Evidence")], "file": river, "deck": deck(slide("River Trip", "For all of Year 10"), slide("The plan", "Meet at 8.30", "Boat leaves at 9"), slide("Remember", "Bring a lunch"), tools=[]),
             "after": "<p>The file says <strong>snack</strong>, but slide 3 says <strong>lunch</strong>.</p>",
             "powerpoint": TIP_PROOF, "cheat": [{"code": "Evidence", "say": "A printout or a screenshot that shows you did a step"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "Isa imports a file into a new presentation. Then he deletes slide 1 and slide 2. What has he lost?",
             "deck": deck(blank, slide("Volcanoes", "Hot rock"), slide("Where they are", "Near the edges of plates")),
             "options": ["The first slide from the file", "Only the blank slide", "The last slide from the file", "Nothing at all"],
             "answer": 0, "explain": "Slide 1 was blank, but slide 2 was Volcanoes. Ctrl + Z brings it back."},
            {"type": "fill", "ask": "Complete the three checks.",
             "code": ["[[Count]] the slides.", "Delete the [[blank]] ones.", "Do not change the [[words]]."],
             "extra": ["Print", "last"],
             "explain": "Count, delete, compare. It takes less than a minute."},
            {"type": "code", "title": "Find the mistake: a helpful change",
             "html": "<p>Someone imported this file, but did not check it. There is one blank slide, and one line was changed to make it sound better.</p><p>Delete the blank slide. Then make the words the same as in the file.</p>", "file": bake, "powerpoint": TIP_WORDS,
             "deck": deck(blank, slide("Bake Sale", "In the main hall"), slide("What we sell", "Cup cakes", "Tasty banana bread"), slide("Prices", "Everything costs 2 dollars"), tools=["delete"]),
             "hint": "Look at the bullets on What we sell. The file says only Banana bread, with a capital B.",
             "checks": [NOBLANK, count(3), source(bake)], "solution": lines(made(bake))},
            {"type": "code", "title": "Your turn: import, check, save",
             "html": "<ol><li>Import <strong>board-games.txt</strong>.</li><li>Do the three checks. Delete what should not be there.</li><li>Save the file as <strong>game-night</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(blank, tools=TOOLS, files=[shop, games], save={"folders": ["Documents", "Paper 2"], "name": "Presentation1"}),
             "hint": "The file has four titles, so you need four slides. The blank slide is slide 1. Save last.",
             "checks": [NOBLANK, count(4), source(games), chk("saved", "It is saved as game-night in the Paper 2 folder", "Save the presentation as game-night in the Paper 2 folder. Now the file {got}.", name="game-night", folder="Paper 2")],
             "solution": lines(made(games), came(games), "[Save as game-night in Paper 2]")},
        ]})

    # ---------- Lesson 6 ----------
    sub = lambda t: {"t": t, "f": "lv:1"}   # noqa: E731
    camp = rtf("camp.rtf", "# Summer Camp", "## Five days in the forest", "# What to pack", "## A sleeping bag", "## Strong shoes", look="c:blue")
    paper = tf("save-paper.txt", "Save Paper", ">A guide for our school", "In class", ">Write on both sides", ">Use old sheets for notes", ">>Keep them in a tray", "At the printer", ">Look at the preview first", ">Print two pages on one sheet")
    out.append({
        "id": "fix-layouts-and-bullet-levels", "title": "Fix Layouts and Bullet Levels",
        "summary": "Give each slide the layout the task asks for, and move bullets in or out with Tab and Shift + Tab.",
        "steps": [
            {"type": "learn", "title": "The first slide needs another layout",
             "html": "<p>After an import, every slide has a title at the top and bullets under it. But the first slide of a talk is usually a <strong>Title Slide</strong>.</p>"
                     "<p>Try it: give slide 1 the layout <strong>Title Slide</strong>. Its bullet becomes the subtitle.</p>",
             "deck": deck(*made(paper), tools=["layout"], at=1),
             "powerpoint": LAYOUT, "after": "<p>If the slides of a file have a layout that you do not expect, choose the one from the task in the same way.</p>",
             "cheat": [{"code": "Slide 1", "say": "Often needs the layout Title Slide after an import"}]},
            {"type": "quiz", "ask": "You imported six slides. The task says that slide 1 must have a title and subtitle layout. What do you do?",
             "options": ["Click slide 1, then Layout, then Title Slide", "Import the file again", "Type the title on a new slide", "Make the title of slide 1 bigger"],
             "answer": 0, "explain": "Title Slide is the layout with a title and a subtitle. The words move into its boxes."},
            {"type": "learn", "title": "Move a bullet in or out",
             "html": "<p>A small detail belongs under the point it explains. Then you <strong>demote</strong> it.</p><!--term--><p>To move it back, you <strong>promote</strong> it.</p><!--term-->"
                     "<p>Try it: click just before the word <strong>Red</strong> and press <kbd>Tab</kbd>. Then press <kbd>Shift</kbd> + <kbd>Tab</kbd>. On a phone, use the two list level buttons.</p>",
             "terms": [term("Demote"), term("Promote")], "image": img("demote-and-promote"),
             "deck": deck(slide("Bring a torch", "Use a small one", "Red is best", "Check it works"), tools=["list"]),
             "powerpoint": LEVELS, "cheat": [{"code": "Tab", "say": "Demote: move the bullet in one level"}, {"code": "Shift + Tab", "say": "Promote: move the bullet out one level"}], "remember": REM[6]},
            {"type": "learn", "title": "Colours that came with the file",
             "html": "<p>The headings of an .rtf or Word file can bring their own colour and font. Then these slides do not match the rest of the talk.</p><p>The <strong>Reset</strong> button gives a slide the look of its layout again. The words stay the same.</p>"
                     "<p>Try it: import <strong>camp.rtf</strong>. The words are blue. Open each new slide and click <strong>Reset</strong>.</p>",
             "deck": deck(first("Our Summer", "By Year 9"), tools=["new", "layout", "reset"], files=[camp]),
             "powerpoint": RESET, "cheat": [{"code": "Home > Reset", "say": "Give a slide its usual look, places and sizes"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is just before Milk. You press Tab once. What happens?",
             "deck": deck(slide("For the pancakes", "Flour", "Milk", "Eggs")),
             "options": ["Milk becomes a sub-bullet under Flour", "Milk becomes the title of the slide", "Milk moves to a new slide", "Milk and Eggs both move in"],
             "answer": 0, "explain": "Tab demotes only the line with the cursor. Milk is now one level lower, under Flour."},
            {"type": "fill", "ask": "Complete the sentences about levels.",
             "code": ["[[Tab]] demotes a bullet.", "Shift + Tab [[promotes]] it.", "Click at the [[start]] of the", "line first."],
             "extra": ["Enter", "end"],
             "explain": "Demote is in, promote is out. The cursor has to be before the first letter."},
            {"type": "code", "title": "Find the mistake: the wrong level",
             "html": "<p>The task says that <strong>two</strong> lines are sub-bullets: <strong>Ring twice</strong> and <strong>Call from outside</strong>. One of them is at the wrong level, and so is another bullet.</p><p>Move the bullets to the right level. Do not change the words.</p>",
             "deck": deck(slide("If you see smoke", "Ring the bell", "Ring twice", sub("Leave the building"), "Phone for help", sub("Call from outside"), lock=["title"]), tools=["list"]),
             "hint": "Click just before the R of Ring twice and press Tab. Then click just before the L of Leave the building and press Shift + Tab.",
             "checks": [levels(1, [1, 2, 1, 1, 2], "Ring twice and Call from outside are sub-bullets, and the other lines are bullets"), chk("lines", "There are still five lines", "There should be five lines. There are {got}.", slide=1, box="body", is_=5),
                        chk("text", "No word has changed", "The words should be the same as before. Now they are {got}.", slide=1, box="body", is_="Ring the bell\nRing twice\nLeave the building\nPhone for help\nCall from outside")],
             "solution": lines([slide("If you see smoke", "Ring the bell", sub("Ring twice"), "Leave the building", "Phone for help", sub("Call from outside"))])},
            {"type": "code", "title": "Your turn: finish the import",
             "html": "<p>These slides came from <strong>save-paper.txt</strong>.</p><ol><li>Give slide 1 the layout <strong>Title Slide</strong>.</li><li>On slide 3, demote <strong>Print two pages on one sheet</strong>, so that it is a sub-bullet.</li><li>Do not change any of the words.</li></ol>",
             "deck": deck(*made(paper), tools=["layout", "list"]),
             "hint": "Open slide 3 and click just before the P of Print. Then press Tab once.",
             "checks": [layout(1, "title", "Title Slide"), levels(3, [1, 2], "On slide 3, the second line is a sub-bullet"), levels(2, [1, 1, 2], "The levels on slide 2 are the same as before"), layout(3, "content", "Title and Content"), source(paper)],
             "solution": lines([first("Save Paper", "A guide for our school"), made(paper)[1], slide("At the printer", "Look at the preview first", sub("Print two pages on one sheet"))])},
        ]})

    # ---------- Lesson 7 ----------
    done = made(CLUB)
    final = [first("Night Sky Club", "Look up and learn"), done[1], slide("What to bring", "Warm clothes", "A torch with a red light", sub("Red light is easier on your eyes in the dark"), "A notebook"), *done[3:]]
    out.append({
        "id": "section-1-quiz-and-exam-task", "title": "Section 1 Quiz and Exam Task",
        "summary": "Check what you know, then do an exam-style task: turn a text file into the slides for a Night Sky Club.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>name the four parts of the presentation task</li><li>say what each line of a text file will become</li><li>import a .txt or .rtf file with Slides from Outline</li>"
                     "<li>check an import and delete blank slides</li><li>fix layouts and bullet levels</li></ul><p>This lesson has a short quiz and an exam-style task. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "What does import mean?",
             "options": ["To bring the contents of one file into another program", "To print a file on paper", "To send a file by email", "To give a file a new name"],
             "answer": 0, "explain": "You import a text file into PowerPoint, and its words become slides."},
            {"type": "quiz", "ask": "In a .txt file, a line that starts with a tab becomes the title of a slide.", "options": ["True", "False"], "answer": 1,
             "explain": "False. A line with no tab is a title. A line with one tab is a bullet under it."},
            {"type": "quiz", "ask": "Slide 3 is open and you import a file. Where do the new slides go?",
             "options": ["After slide 3", "Before slide 1", "After the last slide", "Into a new presentation"],
             "answer": 0, "explain": "They come after the slide that is open. So click the right slide first."},
            {"type": "quiz", "ask": "You import an .rtf file and get twenty slides with only one line on each. What is the most likely reason?",
             "options": ["The file has no heading styles", "The file has too many tabs", "The file name is too long", "The slides have the wrong theme"],
             "answer": 0, "explain": "With no Heading 1 or Heading 2 in the file, every line becomes a slide."},
            {"type": "quiz", "ask": "After an import, you should leave the words as they are in the source file.", "options": ["True", "False"], "answer": 0,
             "explain": "True. Change a word only when the task tells you to."},
            {"type": "quiz", "ask": "Which key moves a bullet in, so that it becomes a sub-bullet?",
             "options": ["Tab", "Enter", "Backspace", "Esc"],
             "answer": 0, "explain": "Click at the start of the line and press Tab. Shift + Tab moves it out again."},
            {"type": "quiz", "ask": "Which of these is evidence?",
             "options": ["A screenshot of the step", "A new slide layout", "A text file with tabs", "A clear file name"],
             "answer": 0, "explain": "Evidence is proof that you did a step, such as a printout or a screenshot."},
            {"type": "fill", "ask": "Complete the sentences about an import.",
             "code": ["[[Demote]] a bullet to make it", "a sub-bullet. [[Promote]] it to", "move it up a level."],
             "extra": ["Delete", "Import"],
             "explain": "Demote with Tab, promote with Shift + Tab."},
            {"type": "code", "project": True, "title": "Exam task: Night Sky Club",
             "html": "<p>You are helping a school club to make a presentation for new members.</p>"
                     "<ol><li>Import <strong>night-sky-club.txt</strong> into this new presentation.</li><li>Make sure that there are <strong>6 slides</strong>, and that none of them is blank.</li><li>Give slide 1 the layout <strong>Title Slide</strong>.</li>"
                     "<li>On slide 3, make <strong>Red light is easier on your eyes in the dark</strong> a sub-bullet.</li><li>Do not change any of the words.</li><li>Save the presentation as <strong>night-sky</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "powerpoint": TIP_FINISH, "deck": deck(blank, tools=[*TOOLS, "list"], files=[shop, CLUB], save={"folders": ["Documents", "Homework", "Paper 2"], "name": "Presentation1"}),
             "hint": "After the import there are 7 slides, because the first one is blank. Delete it before you do step 3. Save last: if you change a slide after saving, save it again.",
             "checks": [count(6), NOBLANK, layout(1, "title", "Title Slide"), levels(3, [1, 1, 2, 1], "On slide 3, only the line about red light is a sub-bullet"), source(CLUB),
                        chk("order", "The slides are in the order of the file", "The order is not right. {got}.", is_=[s["title"] for s in done]),
                        chk("saved", "It is saved as night-sky in the Paper 2 folder", "Save the presentation as night-sky in the Paper 2 folder. Now the file {got}.", name="night-sky", folder="Paper 2")],
             "solution": lines(final, came(CLUB), "[Save as night-sky in Paper 2]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same kind of task in the real program. This one is about a toy swap in a town by a river.</p>"
                     "<ol><li>Download the practice file and <strong>toy-swap.rtf</strong>. Open the practice file in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click slide 1. Then use <strong>Home</strong> &gt; <strong>New Slide</strong> (the arrow) &gt; <strong>Slides from Outline</strong> to import <strong>toy-swap.rtf</strong>.</li><li>Check that there are <strong>6 slides</strong>.</li>"
                     "<li>If the new slides have another colour or font, select them all and click <strong>Reset</strong>.</li><li>On the slide <strong>What to bring</strong>, demote <strong>Wash them first</strong>.</li>"
                     "<li>On the last slide, demote <strong>Bus 14 stops outside</strong>.</li><li>Save the file as <strong>toy-swap-finished</strong>.</li></ol>"
                     "<p>For more practice, download <strong>night-sky-club.txt</strong> and do the exam task again, starting from a blank presentation.</p>",
             "after": "<p>Compare your slides with the model answer. The words should be the same. Your colours can be different.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 1, 0, 3, 2, 0, 1, 3, 2, 0, 2, 1, 3, 0, 2]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    PC.mkdir(parents=True, exist_ok=True)
    (PC / "section-1.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-1.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
