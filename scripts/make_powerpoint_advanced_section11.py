"""Section 11 of PowerPoint Advanced (Practice Tests): section-11.json and notes-11.json. Run: python3 scripts/make_powerpoint_advanced_section11.py"""
from powerpoint_advanced_lib import SAVE_IN, Section, adv, box, chk, deck, fill, first, learn, only, pic, practice, q, saved, shape, sol, task, tip, words

T = {
    "Practice test": "A test for training. You can do it as often as you like.", "Time plan": "How many minutes you give to each part of a test.",
    "Feedback": "What you tell somebody about their work, so that they can make it better.", "Checklist": "A list of questions that you check one by one.",
}
REM = {
    1: ["Read the whole task before you click.", "Stuck for two minutes? Go on, and come back later."],
    4: ["Say first what is good.", "Then say one thing that can be better, and how."],
}
TI = box("File > Options > Save", "In a test, save often with <kbd>Ctrl</kbd> + <kbd>S</kbd>. AutoRecover helps after a crash, but it is not a copy with the right name.", win="Ctrl + S")
JU = box("Slide Show > From Beginning", "Watch the whole show once without stopping. Then look at each slide. <strong>Review</strong> &gt; <strong>New Comment</strong> is the best place for your feedback.", win="F5")
S = Section(11, "Practice Tests", "Detailed notes for PowerPoint Advanced Section 11: how a practical test works, a time plan, and four questions to judge a presentation.", T, REM)


def ct(title, *body, **kw):
    return {"layout": "content", "title": title, "body": list(body), **kw}


def A(label, n, of, **want):
    return adv(label, slide=n, of=of, want=want)


def chart(data, title, **kw):
    return {"chart": "column", "id": 1, "x": 2.33, "y": 5.07, "w": 29.21, "h": 12.6, "data": [[str(c) for c in r] for r in data], "title": title, "leg": len(data[0]) > 2, **kw}


def sheet(cells, file, **ad):
    w, h = len(cells[0]) * 6.6, len(cells) * 1.5
    return {"pic": "sheet", "x": round((33.87 - w) / 2, 2), "y": 5.6, "w": w, "h": h, "alt": "", "ad": {"xd": cells, "xf": file, **ad}}


def step(kind, n, x, y, text, w=7, h=2.4):
    return {**shape(kind, n, x, y, w, h, text, {"rect": "teal", "diamond": "darkred", "term": "darkgreen"}[kind], "black"), "ts": 20, "b": True}


def smart(*items):
    return {"pic": "smart", "x": 2.33, "y": 5.07, "w": 29.21, "h": 12.09, "alt": "", "ad": {"sk": "hier", "si": [[i.lstrip("- "), len(i) - len(i.lstrip("-"))] for i in items]}}


def C(kind, label, n=None, **kw):
    if "items" in kw:
        kw["items"] = [[i.lstrip("- "), len(i) - len(i.lstrip("-"))] for i in kw["items"]]
    return chk(kind, label, "{got}.", **({"slide": n} if n else {}), **kw)


S.lesson("how-the-test-works", "How the Test Works", "Plan your time and read each task like an examiner.", [
    learn("Twenty tasks, forty minutes", "<p>In a practical test you get a presentation and a list of tasks. Each task has one clear result. It is right or wrong. There are no points for beautiful slides. So read exactly, and do only what it says.</p>", terms=["Practice test", "Time plan"], img="plan-the-test", box=TI),
    q("You have 40 minutes for 20 tasks. You want 3 minutes to read and 5 minutes to check. How long is there for one task?", ["About 1 minute 30", "3 minutes", "30 seconds", "5 minutes"], "32 minutes for 20 tasks is about 1 minute and 36 seconds."),
    learn("Read like an examiner", "<p>Look for four things in each task: <strong>where</strong> (slide 4), <strong>what</strong> (the blue box), <strong>which setting</strong> (transparency) and <strong>which value</strong> (30%). Miss one of them, and the task is wrong.</p>", rem=True),
    q("The task says: On slide 5, give the box an Outer shadow. You also give it a new colour, because it looks nicer. What happens?", ["You may lose the mark", "You get an extra mark", "Nothing", "The test stops"], "A change that nobody asked for can be a mistake. Do only what the task says."),
    fill("Complete the four questions.", ["Slide 5? That is [[where]].", "The box? That is [[what]].", "Shadow? That is the [[setting]].", "Outer? That is the [[value]]."], ["price", "colour"], "Say the four things in your head before you click."),
    task("Find the mistake: a task done too fast", "<p>The task was: <em>On slide 1, give the <strong>second</strong> box a transparency of <strong>30%</strong>.</em> The learner did it with the first box.</p><ol><li>Set the first box (Rectangle 2) back to <strong>0%</strong>.</li><li>Give the second box (Rectangle 3) <strong>30%</strong>.</li></ol>", deck(only("Two boxes", {**step("rect", 2, 5, 8, "First", 10, 6), "ad": {"tr": 30}}, step("rect", 3, 19, 8, "Second", 10, 6)), adv=["effects"]),
         [A("The first box is solid again", 1, {"id": 2}, tr=0), A("The second box has 30%", 1, {"id": 3}, tr=30)], ["Slide 1", "Layout: Title Only", "Title: Two boxes", "[Set Rectangle 2, slide 1: Transparency 0%]", "[Set Rectangle 3, slide 1: Transparency 30%]"], "Look at the list Object before you type."),
    task("Your turn: four tasks in six minutes", "<p>Look at a clock. Start now.</p><ol><li>Slide 1: give Rectangle 3 a <strong>Bevel</strong>.</li><li>Slide 1: give Rectangle 2 the 3-D effect <strong>None</strong> and an <strong>Outer</strong> shadow.</li><li>Slide 2: animate the content with <strong>Fade</strong>, <strong>By Paragraph</strong>.</li><li>Save as <strong>warm-up</strong> in the <strong>Level 3</strong> folder.</li></ol>",
         deck(only("Two boxes", {**step("rect", 2, 5, 8, "First", 10, 6), "ad": {"d3": "depth"}}, step("rect", 3, 19, 8, "Second", 10, 6)), ct("Three points", "Read", "Work", "Check"), adv=["effects", "anpane"], tools=["show"], save=SAVE_IN),
         [A("Rectangle 3 has a bevel", 1, {"id": 3}, d3="bevel"), A("Rectangle 2 has an outer shadow and no 3-D effect", 1, {"id": 2}, d3=None, sh="outer"), C("timeline", "The content of slide 2 comes point by point", 2, **{"is": [{"w": "Content", "t": "fade", "g": "para"}]}), saved("warm-up")],
         ["Slide 1", "Layout: Title Only", "Title: Two boxes", "Slide 2", "Layout: Title and Content", "Title: Three points", "- Read", "- Work", "- Check", "[Set Rectangle 3, slide 1: 3-D effect Bevel]", "[Set Rectangle 2, slide 1: 3-D effect none; Shadow Outer]", "[Animation, slide 2: Add Content Fade, By Paragraph]", "[Save as warm-up in Level 3]"], "Where, what, which setting, which value.",
         tip=tip("the last five minutes", "Do not start a new hard task in the last five minutes. Check the easy ones. Did you save with the right name in the right folder?")),
], {"intro": "<p>A practical test checks results. Read exactly, plan your time, and save often.</p>", "steps": ["Read all the tasks once.", "Do the easy tasks first.", "For each task: where, what, setting, value.", "Mark the tasks that you skip.", "Check, save and close."], "box": TI, "img": "plan-the-test",
    "example": ("Where, what, setting, value", "<p>Task: On slide 1, give the second box a transparency of 30%. Is it done?</p>", deck(only("Two boxes", step("rect", 2, 5, 8, "First", 10, 6), {**step("rect", 3, 19, 8, "Second", 10, 6), "ad": {"tr": 30}}), adv=["effects"]), ["Where: slide 1.", "What: the second box.", "Setting and value: transparency, 30%."]),
    "wrong": ("Ten minutes for one hard task", "You have no time for five easy ones.", "Go on, and come back later"),
    "practice": [practice("Easy", "The exact word", "<p>The task says: type the title <strong>Opening Times</strong>. Correct the title. Capital letters count.</p>", deck(ct("opening times", "From 9 to 6"), tools=["text"]), deck(ct("Opening Times", "From 9 to 6")), "<p>Copy words from the task exactly.</p>"),
                 practice("Medium", "Only what it says", "<p>The task says: delete slide 2. Do nothing else.</p>", deck(ct("One", "Stay"), ct("Two", "Go"), ct("Three", "Stay"), tools=["delete"], at=2), deck(ct("One", "Stay"), ct("Three", "Stay")), "<p>The other slides must stay as they are.</p>")]})

# ---------- Practice test 1 ----------
HEAT1 = [["Month", "Visitors", "Outside"], ["November", 420, 6], ["December", 610, 2], ["January", 880, 1], ["February", 740, 4]]
OLD, NEW = [["Item", "Euros"], ["Heating", "2100"], ["Water", "340"], ["Lamps", "180"]], [["Item", "Euros"], ["Heating", "2450"], ["Water", "310"], ["Lamps", "205"]]
G = [first("Glasshouse Gardens", "Warm all winter"), ct("Your visit", "Look", "Smell", "Rest"), only("Cold outside, busy inside", chart(HEAT1, "Visitors and temperature")),
     only("How warm is it?", step("term", 2, 2, 6.6, "Start", 6), step("diamond", 3, 11, 5.6, "Below 18?", 9, 4.4), step("rect", 4, 25, 6.6, "Heating on"), step("rect", 5, 12, 13.6, "Wait an hour"), {**words(20, 20.9, 5.9, 2.6, "Yes", ts=20, b=True)}, {**words(21, 16.2, 10.9, 2.6, "No", ts=20, b=True)}, {**shape("arrow", 6, 1, 1, 2, 2, "", "", "deep"), "wt": 2.25, "ad": {"cn": {"a": [2, "r"], "b": [3, "l"]}}}),
     only("Our oldest tree", pic("tree", 3, 5.4, 11, 11, "An old tree"), {**shape("rect", 3, 16, 8, 15, 6, "Planted in 1911", "darkgreen", ""), "ts": 28, "b": True}), only("What a winter costs", sheet(OLD, "winter.xlsx", xm="link")), {**ct("Come again", "In April: the orchids", "In May: the butterflies", "In June: night walks"), "ad": {"cm": [{"a": "Ada", "t": "I love this slide!"}]}}]
GF = {"fl": {"winter.xlsx": NEW}}
TREE, R3 = {"pic": "tree"}, {"id": 3}
READY = lambda n: learn("Before you start", f"<p>This test has 20 tasks. Each one is worth 1 mark. Take <strong>40 minutes</strong>.</p><ul><li>Look at a clock, or set an alarm on your telephone.</li><li>Read all the tasks first.</li><li>Do not open the notes or other lessons.</li><li>Click <strong>Submit</strong> only at the end. Then count the green ticks.</li></ul><p>{n}</p>")   # noqa: E731
SCORE = learn("What does your score mean?", "<p>Count the green ticks after your <strong>first</strong> Submit.</p><ul><li><strong>18 to 20:</strong> excellent. You are ready.</li><li><strong>15 to 17:</strong> good. Repeat the lessons for the tasks that you missed.</li><li><strong>10 to 14:</strong> on the way. Repeat the sections with the most mistakes, and try again next week.</li><li><strong>0 to 9:</strong> do the sections again with the detailed notes. Everybody needs time for this.</li></ul>", practice=True, after="<p>In the real program, do the same tasks with the practice file. Compare it with the model answer.</p>")
S.lesson("practice-test-1-glasshouse-gardens", "Practice Test 1: Glasshouse Gardens", "Twenty tasks about sections, diagrams, charts, links and animation.", [
    READY("The presentation is about a big glasshouse with plants from warm countries."),
    task("Practice test 1: Glasshouse Gardens", "<ol><li>Start a section called <strong>Welcome</strong> at slide 1 and a section called <strong>Numbers</strong> at slide 3.</li><li>Slide 2: convert the list to a SmartArt <strong>Basic Process</strong>.</li><li>Slide 2: add a fourth step at the end: <strong>Shop</strong>.</li><li>Slide 2: use the SmartArt colours <strong>Colorful</strong>.</li><li>Slide 3: show the second series as a <strong>line</strong>.</li><li>Slide 3: put it on the <strong>Secondary Axis</strong>.</li><li>Slide 3: give the secondary axis the title <strong>Degrees</strong>.</li>"
         "<li>Slide 3: set the Gap Width to <strong>80%</strong>.</li><li>Slide 4: join <strong>Below 18?</strong> (right) to <strong>Heating on</strong> (left) with a connector.</li><li>Slide 4: join <strong>Below 18?</strong> (bottom) to <strong>Wait an hour</strong> (top).</li><li>Slide 5: give the picture the Recolor <strong>Sepia</strong>.</li><li>Slide 5: set the transparency of the green box to <strong>25%</strong>.</li><li>Slide 5: give this box an <strong>Outer</strong> shadow.</li>"
         "<li>Slide 6: update the link to the Excel file.</li><li>Slide 6: then break this link.</li><li>Slide 7: animate the content with <strong>Wipe</strong>, <strong>By Paragraph</strong>.</li><li>Slide 7: old points turn <strong>Grey</strong> after the animation.</li><li>Slide 7: delete the comment of Ada.</li><li>Make a custom show called <strong>Short tour</strong> with <strong>Glasshouse Gardens</strong>, <strong>Your visit</strong> and <strong>Come again</strong>.</li><li>Save as <strong>glasshouse</strong> in the <strong>Level 3</strong> folder.</li></ol><p>20 marks.</p>",
         deck(*G, adv=["sections", "smartart", "combo", "series", "connect", "picture", "effects", "links", "anpane", "comments", "custom"], tools=["show", "size", "place"], ad=GF, save=SAVE_IN),
         [C("sections", "1. The sections Welcome and Numbers", **{"is": [["Welcome", 1], ["Numbers", 3]]}), C("smart", "2. Slide 2 has a Basic Process", 2, sk="process"), C("smart", "3. It has the four steps", 2, items=["Look", "Smell", "Rest", "Shop"]), C("smart", "4. Its colours are Colorful", 2, sc="colorful"),
          A("5. The second series is a line", 3, {"kind": "chart"}, s2="line"), A("6. It is on the secondary axis", 3, {"kind": "chart"}, a2="s"), adv("7. The secondary axis has the title Degrees", slide=3, of={"kind": "chart"}, key="x2", **{"is": "Degrees"}), A("8. The gap width is 80%", 3, {"kind": "chart"}, gw=80),
          C("joined", "9. Below 18? is joined to Heating on", 4, links=[[{"id": 3}, {"id": 4}]]), C("joined", "10. Below 18? is joined to Wait an hour", 4, links=[[{"id": 3}, {"id": 5}]], max=3), A("11. The tree has the recolor Sepia", 5, TREE, rc="sepia"), A("12. The box has a transparency of 25%", 5, R3, tr=25), A("13. The box has an outer shadow", 5, R3, sh="outer"),
          C("sheet", "14. Slide 6 has the new number for heating", 6, cell=["B2", "2450"]), C("sheet", "15. Slide 6 has no link", 6, mode="pic"), C("timeline", "16. Wipe, By Paragraph", 7, **{"is": [{"w": "Content", "t": "wipe", "g": "para"}]}), C("timeline", "17. Old points turn grey", 7, **{"is": [{"w": "Content", "a": "dim"}]}), C("comment", "18. Slide 7 has no comment", 7, count=0),
          C("customshow", "19. The custom show Short tour", **{"is": [{"n": "Short tour", "s": ["Glasshouse Gardens", "Your visit", "Come again"]}]}), saved("glasshouse")],
         sol(G, "[Set slide 1: Section Welcome]", "[Set slide 3: Section Numbers]", "[Convert to SmartArt, slide 2: Basic Process]", "[Text Pane, slide 2: Look / Smell / Rest / Shop]", "[Set SmartArt, slide 2: Change Colors Colorful]", "[Set Chart 1, slide 3: Second series Line; Axis of the second series Secondary Axis; Title of the secondary axis Degrees; Gap Width 80%]",
             "[Connect, slide 4: Decision 3 right to Rectangle 4 left, Straight]", "[Connect, slide 4: Decision 3 bottom to Rectangle 5 top, Straight]", "[Set Tree, slide 5: Recolor Sepia]", "[Set Rectangle 3, slide 5: Transparency 25%; Shadow Outer]", "[Update Links]", "[Break Link, slide 6]", "[Animation, slide 7: Add Content Wipe, By Paragraph, After animation Grey]", "[Delete comment 1, slide 7]",
             "[New Custom Show Short tour: Glasshouse Gardens / Your visit / Come again]", "[Save as glasshouse in Level 3]"),
         "Stuck? Go on with the next task. You can come back at any time.", project=True),
    SCORE,
])

# ---------- Practice test 2 ----------
WEEK = [["Day", "Tickets"], ["Wednesday", 310], ["Thursday", 290], ["Friday", 460], ["Saturday", 720]]
TIMES = [["Tram", "First", "Last"], ["Line 1", "06:10", "23:40"], ["Line 2", "06:20", "23:15"], ["Line 3", "07:00", "22:30"]]
BIG = lambda n, x, text, col, w=6: {**shape("rect", n, x, 8, w, 5, text, col, "black"), "ts": 24, "b": True}   # noqa: E731
H = [first("Foggy Harbour Trams", "Slow, warm and on time"), only("Who drives today?", smart("Greta, chief", "-Line 1, Sami", "-Line 2, Noor", "--Line 3, Paul")), only("Tickets last week", chart(WEEK, "Tickets")), only("The way to the harbour", BIG(2, 2, "Tram 1", "darkred"), BIG(3, 26, "Harbour", "grey")),
     only("Where our power comes from", {**pic("windturbine", 10.5, 6, 12.8, 7.2, "A wind turbine turns"), "st": "click"}), only("Timetable"), {**only("One tram in 1920", {**shape("oval", 2, 3, 11, 4, 4, "", "orange", "black")}), "notes": "Greta: this photo is not for the newspaper."}, only("Twelve trams today", {**shape("oval", 2, 20, 6, 10, 10, "", "orange", "black")}), only("Thank you")]
HA = {"fl": {"times.xlsx": TIMES}, "ps": ["Practice-Tram-Fog-3"]}
S.lesson("practice-test-2-foggy-harbour-trams", "Practice Test 2: Foggy Harbour Trams", "Twenty tasks about layouts, video, Excel, Morph, Zoom and protection.", [
    READY("The presentation is about old trams in a small harbour town."),
    task("Practice test 2: Foggy Harbour Trams", "<ol><li>Change the theme color <strong>Accent 1</strong> to <strong>Orange</strong>.</li><li>Insert a layout with the name <strong>Tram Photo</strong>. It has a <strong>Picture</strong> placeholder on the <strong>Left</strong> and a <strong>Text</strong> placeholder on the <strong>Right</strong>.</li><li>Slide 2: <strong>Line 3, Paul</strong> has the same chief as the others. Move this shape one level up.</li><li>Slide 2: use the SmartArt style <strong>3-D Polished</strong>.</li><li>Slide 3: change the chart title to <strong>Saturday is our best day</strong>.</li><li>Slide 3: colour only the column for <strong>Saturday</strong>.</li><li>Slide 3: turn the chart gridlines <strong>off</strong>.</li>"
         "<li>Slide 4: copy the look of <strong>Tram 1</strong> to <strong>Harbour</strong>.</li><li>Slide 4: give Tram 1 the motion path <strong>Line Right</strong>, length <strong>17</strong> cm, duration <strong>4</strong> seconds.</li><li>Slide 4: then the harbour has the emphasis <strong>Pulse</strong>, <strong>After Previous</strong>.</li><li>Slide 5: trim the video. It plays from <strong>1</strong> to <strong>4</strong> seconds.</li><li>Slide 5: set Fade In and Fade Out to <strong>1</strong> second.</li><li>Slide 6: embed <strong>times.xlsx</strong> as a Worksheet Object, not as a link.</li>"
         "<li>Slide 6: change cell <strong>C4</strong> to <strong>22:45</strong> in this worksheet.</li><li>Slide 8: use the transition <strong>Morph</strong>.</li><li>Slide 8: the duration of Morph is <strong>3</strong> seconds.</li><li>Slide 9: insert a <strong>Slide Zoom</strong> to <strong>Timetable</strong> with <strong>Return to Zoom</strong>.</li><li>Remove the <strong>presentation notes</strong> with the Document Inspector.</li><li>Set the password to <strong>modify</strong>: <strong>Practice-Tram-Fog-3</strong>.</li><li>Save it as a <strong>PowerPoint Show</strong> with the name <strong>harbour-trams</strong>.</li></ol><p>20 marks.</p>",
         deck(*H, adv=["colours", "layouts", "smartart", "series", "areas", "painter", "anpane", "trim", "paste", "sheet", "morph", "zoom", "inspect", "password", "saveas"], tools=["show", "size", "place", "celems"], types=["pptx", "ppsx", "pdf"], ad=HA),
         [adv("1. Accent 1 is orange", key="acc1", **{"is": "orange"}), C("ownlayout", "2. The layout Tram Photo is right", ph=[["Picture", "Left"], ["Text", "Right"]], **{"is": "Tram Photo"}), C("smart", "3. Line 3 is on the level of the other lines", 2, items=["Greta, chief", "-Line 1, Sami", "-Line 2, Noor", "-Line 3, Paul"]), C("smart", "4. The style is 3-D Polished", 2, ss="three"),
          chk("plot", "5. The chart title is right", "The chart {got}.", slide=3, title="Saturday is our best day"), A("6. Saturday has the strong colour", 3, {"kind": "chart"}, hl="4"), A("7. There are no gridlines", 3, {"kind": "chart"}, gr="off"), chk("exact", "8. Harbour has the look of Tram 1", "Rectangle 3 {got}.", slide=4, of={"id": 3}, fill="darkred", says="Harbour"),
          C("timeline", "9. Tram 1 moves to the right", 4, **{"is": [{"w": "Rectangle 2", "t": "right", "x": 17, "u": 4}, {"w": "Rectangle 3"}]}), C("timeline", "10. Then the harbour pulses", 4, **{"is": [{"w": "Rectangle 2"}, {"w": "Rectangle 3", "t": "pulse", "s": "after"}]}), A("11. The video plays from 1 to 4 seconds", 5, {"pic": "windturbine"}, t1=1, t2=4), A("12. Both fades are 1 second", 5, {"pic": "windturbine"}, f1=1, f2=1),
          C("sheet", "13. times.xlsx is embedded on slide 6", 6, file="times.xlsx", mode="embed", icon=False), C("sheet", "14. Cell C4 is 22:45", 6, cell=["C4", "22:45"]), adv("15. Slide 8 has Morph", slide=8, key="mo", **{"is": True}), adv("16. Morph takes 3 seconds", slide=8, key="md", **{"is": 3}), C("zoom", "17. Slide 9 has a zoom to Timetable that returns", 9, to=["Timetable"], zt="slide", ret=True),
          C("inspected", "18. There are no notes in the file", of=["notes"]), adv("19. The password to modify is right", want={"pv": "Practice-Tram-Fog-3", "pw": None}), chk("savedas", "20. It is saved as a PowerPoint Show called harbour-trams", "{got}.", t="ppsx", n="harbour-trams")],
         sol(H, "[Change Chart 1, slide 3: Title Saturday is our best day]", "[Format Painter, slide 4: from Rectangle 2 to Rectangle 3]", "[Text Pane, slide 2: Greta, chief / - Line 1, Sami / - Line 2, Noor / - Line 3, Paul]", "[Set SmartArt, slide 2: SmartArt Style 3-D Polished]", "[Set Chart 1, slide 3: Colour one column Column 4; Chart gridlines off]", "[Animation, slide 4: Add Rectangle 2 Line Right, Length 17, Duration 4]", "[Animation, slide 4: Add Rectangle 3 Pulse, After Previous]",
             "[Set wind-turbine.mp4, slide 5: Start Time 1 s; End Time 4 s; Fade In 1 s; Fade Out 1 s]", "[Paste Special, slide 6: times.xlsx as Worksheet Object]", "[Worksheet, slide 6: C4 = 22:45]", "[Set slide 8: Morph on; Morph duration 3 s]", "[Slide Zoom on slide 9: Timetable; Return to Zoom]", "[Document Inspector: Presentation Notes]", "[Insert Layout Tram Photo: Picture Left, Text Right]", "[Set presentation: Accent 1 Orange; Password to modify Practice-Tram-Fog-3]", "[Save as PowerPoint Show: harbour-trams]"),
         "Look at the list Object in each box first. Is it the right one?", project=True),
    SCORE,
])

BEE = [first("Bees in the city", "For the people of Mill Street"), ct("Why bees are important for everybody in this street and in the whole city", "Bees fly from flower to flower and without them we would have no apples, no cherries and no honey"), only("Bees near our street", chart([["Year", "Hives"], ["2023", 4], ["2024", 7], ["2025", 19]], "Chart Title")),
       {**only("What can you do?", BIG(2, 2, "Plant", "purple", 8), BIG(3, 13, "Water", "purple", 8), BIG(4, 24, "Share", "purple", 8)), "ad": {"tl": [{"w": "Rectangle 2", "t": "spin", "s": "click"}, {"w": "Rectangle 3", "t": "loop", "s": "click"}, {"w": "Rectangle 4", "t": "flyout", "s": "click"}]}}]
BEEF = [BEE[0], ct("Bees give us food", "No bees, no apples"), BEE[2], only("What can you do?", *BEE[3]["pics"])]
S.lesson("judge-a-presentation", "Judge a Presentation", "Find what is good, what is not, and make it better.", [
    learn("Four questions", "<p>Somebody shows you a presentation and asks: is it good? Do not say only yes or no. Use four questions. Then you can explain your answer, and the person can make it better.</p>", terms=["Feedback", "Checklist"], img="four-questions", box=JU),
    q("Which feedback helps the most?", ["The chart is clear. Slide 2 has too many words: three are enough.", "It is nice.", "I would do it in another way.", "It is boring."], "It says what is good, what is not, where it is, and how to repair it."),
    learn("Look with the four questions", "<p>Try it: play this presentation. Then ask the four questions. Which slide is the weakest? Post your feedback as a comment on this slide.</p>", deck=deck(*BEE, adv=["comments"], tools=["show"]), rem=True),
    q("A box on slide 4 turns around and another one flies away. Which question finds this problem?", ["Movement", "Message", "People", "None"], "No animation here has a reason. The last box even leaves before you can speak about it."),
    fill("Which question?", ["One sentence: [[message]]", "Right for them: [[people]]", "Easy to read: [[slides]]", "With a reason: [[movement]]"], ["price", "folder"], "Four questions are easy to remember, also for your own slides."),
    task("Find the mistakes: too much and too fast", "<p>Make slides 2 and 4 better.</p><ol><li>Slide 2: a short title with no more than <strong>5 words</strong>.</li><li>Slide 2: a bullet with no more than <strong>5 words</strong>.</li><li>Slide 4: remove all <strong>three</strong> animations.</li></ol>", deck(*BEE, adv=["anpane"], tools=["text", "show"], at=2),
         [chk("few_words", "The title of slide 2 has 5 words or fewer", "The title {got}.", slide=2, box="title", max=5), chk("few_words", "The bullet has 5 words or fewer", "The bullet {got}.", slide=2, box="body", max=5), adv("Slide 4 has no animations", slide=4, key="tl", **{"is": None})], [*sol(BEEF), "[Animation, slide 4: Remove 1]", "[Animation, slide 4: Remove 1]", "[Animation, slide 4: Remove 1]"], "Say the idea of slide 2 in one breath. That is your title."),
    task("Your turn: a chart with a message, and your feedback", "<ol><li>Slide 3: change the chart title to <strong>More and more bees</strong>.</li><li>Slide 3: colour only the third column.</li><li>Slide 1: post a comment for the author. Say one good thing. Use the word <strong>good</strong>.</li><li>Save as <strong>better-bees</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*BEEF, adv=["series", "comments"], tools=["celems", "show"], save=SAVE_IN),
         [chk("plot", "The chart title is the message", "The chart {got}.", slide=3, title="More and more bees"), A("The third column has the strong colour", 3, {"kind": "chart"}, hl="3"), C("comment", "Slide 1 has your comment with the word good", 1, by="You", has=["good"]), saved("better-bees")],
         [*sol(BEEF), "[Change Chart 1, slide 3: Title More and more bees]", "[Set Chart 1, slide 3: Colour one column Column 3]", "[Comment, slide 1: The pictures are good and the topic is important]", "[Save as better-bees in Level 3]"], "Click the chart to see the button for its title.",
         tip=tip("judge your own work too", "Wait one day and look at your slides again with the four questions. You will see mistakes that you did not see before.")),
], {"intro": "<p>Four questions help you to judge every presentation, also your own.</p>", "steps": ["Watch the whole show once.", "Ask: message, people, slides, movement.", "Write down one good thing.", "Write down one thing to change, where it is, and how.", "Put your feedback in comments."], "box": JU, "img": "four-questions",
    "example": ("Four slides, four questions", "<p>Play it and ask the questions.</p>", deck(*BEE, adv=["comments"], tools=["show"]), ["The first slide says who it is for.", "Slide 2 has too many words.", "Slide 4 moves without a reason."]),
    "wrong": ("Your slides are bad", "The person feels bad and does not know what to change.", "Say what, where and how"),
    "practice": [practice("Easy", "A message as a title", "<p>Change the title <strong>Information</strong> to <strong>Bees need water</strong>.</p>", deck(ct("Information", "A flat dish and some stones"), tools=["text"]), deck(ct("Bees need water", "A flat dish and some stones")), "<p>Now the title says it.</p>"),
                 practice("Medium", "Calm movement", "<p>The three boxes should come one by one with <strong>Fade</strong>. Only the first one is right. Change the other two.</p>", deck({**BEEF[3], "ad": {"tl": [{"w": "Rectangle 2", "t": "fade", "s": "click"}, {"w": "Rectangle 3", "t": "spin", "s": "click"}, {"w": "Rectangle 4", "t": "loop", "s": "click"}]}}, adv=["anpane"], tools=["show"]), deck({**BEEF[3], "ad": {"tl": [{"w": f"Rectangle {n}", "t": "fade", "s": "click"} for n in (2, 3, 4)]}}), "<p>Remove the wrong ones and add Fade. Three clicks, three ideas.</p>")]})

FINAL = [
    ("What do you do first when you plan a presentation?", ["Find out who the audience is", "Choose a theme", "Add animations", "Record your voice"], "The audience decides the words, the pictures and the length."),
    ("Which file type do you use for a design that you want to use again?", ["PowerPoint Template (.potx)", "PDF (.pdf)", "PowerPoint Show (.ppsx)", "PNG (.png)"], "A template opens as a new presentation each time."),
    ("Where do you change something that is on every slide?", ["On the slide master", "On slide 1", "In the notes", "In Presenter view"], "The layouts and the slides follow the slide master."),
    ("You want to see a photo through a coloured box. What do you change?", ["Transparency", "Contrast", "Gap Width", "Duration"], "It is in Format Shape, under Fill."),
    ("What does the Format Painter copy?", ["The look of an object", "The words", "The slide", "The file"], "Colours, outline, font and effects."),
    ("Which SmartArt shows a chief and the team?", ["Organization Chart", "Basic Cycle", "Basic Process", "Basic Pyramid"], "It is in the group Hierarchy."),
    ("Money and percent are in one chart. What do you need?", ["A secondary axis", "A pie chart", "A second slide", "A texture"], "The numbers are very different, so each series needs its own scale."),
    ("The Excel file has new numbers. The slide has a link to it. What do you do?", ["Update the link", "Type the numbers", "Break the link", "Insert a table"], "Update Now brings the new numbers."),
    ("Two things should move at the same time. How does the second one start?", ["With Previous", "After Previous", "On Click", "With a delay of 9 seconds"], "With means together."),
    ("What must be on both slides for Morph?", ["The same object", "The same title", "A video", "A chart"], "So duplicate the slide first."),
    ("The music should play on slides 3, 4 and 5. It is on slide 3. What do you type?", ["Stop after 3 slides", "Stop after 5 slides", "Stop after 2 slides", "Loop 3"], "Count the slide with the sound too."),
    ("What do you do before a screen recording?", ["Close private windows", "Turn on all messages", "Open your mail", "Add Morph"], "People see everything that is on the screen."),
    ("One file, two audiences. What do you make?", ["Two custom shows", "Two files", "Two themes", "Two passwords"], "A custom show is a list of slides from one file."),
    ("What finds your name, comments and notes in a file?", ["Document Inspector", "Spelling", "Format Painter", "Selection Pane"], "Save a copy before you use it."),
    ("Which one really locks a file?", ["A password to open", "Mark as Final", "Always Open Read-Only", "A comment"], "The other ones are only signs."),
]
S.lesson("final-quiz-and-certificate", "Final Quiz and Certificate", "Fifteen questions about the whole course, and then your certificate.", [
    learn("Look how far you have come", "<p>You planned for real people, built templates and diagrams, linked Excel data, controlled animations, recorded your voice, made custom shows and protected your files. Now show it: fifteen questions, one for each big idea.</p>"),
    *[q(a, b, c, title=f"Question {n} of 15") for n, (a, b, c) in enumerate(FINAL, 1)],
    learn("What next?", "<ul><li><strong>A real talk:</strong> choose a topic that you love. Make six slides and speak for five minutes in front of friends.</li><li><strong>A real test:</strong> this course follows the topics of the ICDL Advanced Presentation syllabus. If you want an official certificate, ask an ICDL test centre near you.</li><li><strong>Other courses:</strong> Excel, Word and Access here on ComputeLounge go well with PowerPoint.</li></ul><p>Finish this lesson to get your certificate. You can type your name and print it.</p>"),
])
S.lessons[-1].update(certificate=True, certificate_text="and completed two practice tests of 20 tasks with templates, SmartArt, combo charts, linked data, animation, custom shows and protection.",
                     certificate_note="This is a certificate of ComputeLounge. It is not an ICDL certificate, and it is not from Microsoft.")
if __name__ == "__main__":
    S.write()
