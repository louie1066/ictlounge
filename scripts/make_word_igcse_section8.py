"""Builds content/word-igcse/section-8.json (Word for IGCSE ICT, Section 8 Practice Papers). Run: python3 scripts/make_word_igcse_section8.py
Two exam-style document tasks of 25 marks each, with our own topics, data and pictures. Every paper uses the five basics (fonts, emphasis, superscript or subscript, find and replace, margins) and a picture."""
from make_word_igcse_section1 import FOLDERS, TIP_NAME
from make_word_igcse_section5 import csv
from make_word_igcse_section7 import marked
from word_igcse_lib import *

T = {
    "Mark scheme": "The list that says what earns each mark.",
    "Time plan": "How many minutes you want to use for each part.",
}
REM = {1: ["Read the whole task before you start.", "Save after every step, and take each screenshot before you click OK."]}
term = cards(T)
TIP_MARKS = tip("small steps, many marks", "A step with four settings can have four marks. If you cannot do one of them, do the other three.")
TIP_END = tip("the last ten minutes", "Do not add anything new at the end. Compare every step of the task with your document, one by one.")
ALLT = ["open", "save", "snip", "select", "find", "biu", "font", "case", "setup", "hf", "styles", "para", "bullets", "indent", "tabs", "breaks", "cols", "insfile", "totable", "rows", "sort", "lines", "design", "fit", "pic", "picsize", "rotate", "picwrap", "position", "corrections", "alt", "bookmark", "link", "print"]

# ---------- Practice paper 1: Moonlit Lantern Walk
P1 = ["Moonlit Lantern Walk", "Ashby Wood, last Saturday in October", "The walk",
      "Every year, two hundred people walk through Ashby Wood in the dark. Nobody brings a phone light. You carry a torch of your own, made of paper, glass or an old jam jar. The path is two kilometers long and quite flat. It goes past the old mill and over a small bridge, and it ends at the owl hospital. If you are quiet, you can hear the owls. They are used to visitors, but they do not like songs. The first group starts at seven, and the last one at half past eight. A guide walks in front of each group, and another one counts the people at the end.",
      "What to bring", "Warm gloves", "Strong shoes", "A torch with a safe light", "A cup for the soup", "The stalls", "At the start of the walk there are four stalls. This is what they sell:", "",
      "The money helps the owl hospital. Last year it paid for a new roof and 40 m2 of garden for the young owls. A torch costs less if you bring your own jar.", "Make your own",
      "The day before the walk, you can make a torch in the village hall. We have paper, wire and glue. Children need an adult, and adults need some patience. The best torch wins a cake.", "More about the walk is on our web page. If it rains hard, we walk one week later."]
STALLS = [["Stall", "Sells", "Price"], ["Red tent", "paper lanterns", "3.50"], ["Blue tent", "hot soup", "2.80"], ["Green tent", "jar lanterns", "6.00"], ["Old cart", "roast chestnuts", "3.20"]]
LWH, LWS = ("LW-Head", "b f:georgia s:26", "al:center ls:1 sb:0 sa:6"), ("LW-Sub", "b i f:arial s:14", "ls:1 sb:12 sa:4")
SUBS1, BRING, WEB1 = ["The walk", "What to bring", "The stalls", "Make your own"], P1[5:9], "https://ashby-owls.example/walk"
LANT = picture("lantern", 3, 4.2, "right", hr="column", br=20, alt="An orange paper lantern on a branch at night")


def paper_1():
    d = paper("", tools=ALLT, pics=["lantern", "tower", "tram"], files=[{"name": "lantern.rtf", "paras": P1}, {"name": "stalls.csv", "paras": csv(STALLS)}], linkfiles=[], save={"folders": FOLDERS, "name": "Document1"})
    s = Sol(d).open("lantern.rtf").save("LANTERN WALK").margins(2, 2, 2, 2, 0.5).hf("header", "Sam Reed", "", "ZZ999").hf("footer", "{FILENAME}", "", "Page {PAGE} of {NUMPAGES}", "Footer. Left: Document Info, File Name. Right: Page Number, Current Position: Page X of Y.")
    s.replace("torch", "lantern").snip("Find and Replace: 5 changes", "Click Screenshot while the message shows 5 changes.")
    s.style(P1[0], LWH, f"Click in the title. New Style: LW-Head, based on Normal. {style_steps(LWH)}.").style(SUBS1, LWS, f"Click in The walk. New Style: LW-Sub, based on Normal. {style_steps(LWS)}. Give the other three headings the same style.")
    s.brk("The walk", CONT).brk("More about", CONT).sec("Every year", "Click in the text between the breaks. More Columns: 2 columns, Spacing 1.", cols=2, gap=1)
    s.form(["Warm gloves", "Strong shoes", "A lantern with", "A cup"], "Select the four things. Bullets: square. Adjust List Indents: 0.5 and 1.2.", li="bullet", bu="square", bp="0.5", tp="1.2")
    k = s.at("This is what") if any(words_of(q).startswith("This is what") for q in s.d["paras"]) else s.at("At the start") + 1
    s.d["paras"][k:k + 1] = table(STALLS, [2.4, 3.2, 2.15], sh=lambda r, c: "lightgrey" if r == 0 else "none", lines=(1.5, 0.5))
    s.say("Click on the empty line. Text from File: stalls.csv. Convert Text to Table: 3 columns, Commas.", "Borders and Shading: Table, 1.5 pt and 0.5 pt. Select the top row. Shading: Light Grey.", "AutoFit: AutoFit Window. Look for words that are cut in two, and make that column wider.")
    s.form("The money", "Click in The money helps. Paragraph box: Before 12.", sb="12")
    s.pic("Every year", LANT, lines=["Click at the start of Every year. Pictures: lantern.png. Size: Width 3.", "Wrap Text: Square. Position: Right, relative to Column, 0 cm below the paragraph.", "Corrections: Brightness 20. Alt Text: An orange paper lantern on a branch at night."])
    s.look("m2", "sup", "Select the 2 in m2. Click Superscript.", part="2").look(P1[1], "i", "Select the second line. Click Italic.")
    s.look("web page", link("w", WEB1), f"Select web page. Link to: Web Page, {WEB1}").say("Click Save.")
    html = ("<p>You work for a village club. Finish the page for its lantern walk. There are <strong>25 marks</strong>. Try to finish in <strong>50 minutes</strong>.</p><ol>"
            "<li>Open <strong>lantern.rtf</strong>. Save it as a <strong>Word Document</strong> called <strong>LANTERN WALK</strong> in the folder <strong>Paper 2</strong>. <em>(1 mark)</em></li>"
            "<li>Set all four margins to <strong>2 cm</strong> and the gutter to <strong>0.5 cm</strong>. <em>(2 marks)</em></li>"
            "<li>Header: <strong>Sam Reed</strong> on the left and <strong>ZZ999</strong> on the right. Footer: the <strong>automated file name</strong> on the left and <strong>Page X of Y</strong> on the right. <em>(3 marks)</em></li>"
            "<li>Replace every <strong>torch</strong> with <strong>lantern</strong>. Take a <strong>screenshot</strong> that shows the number of changes. <em>(2 marks)</em></li>"
            "<li>Create these two styles, based on Normal. Give <strong>LW-Head</strong> to the title and <strong>LW-Sub</strong> to the four headings: The walk, What to bring, The stalls, Make your own. <em>(4 marks)</em>" + style_table(LWH, LWS) + "</li>"
            "<li>Put everything from <strong>The walk</strong> to the end of <strong>Make your own</strong> in <strong>two columns</strong> with <strong>1 cm</strong> between them. The title lines and the last paragraph (More about the walk) go across the page. <em>(2 marks)</em></li>"
            "<li>The four things under <strong>What to bring</strong>: a list with <strong>square</strong> bullets, the bullet at <strong>0.5 cm</strong> and the text at <strong>1.2 cm</strong>. <em>(2 marks)</em></li>"
            "<li>On the empty line under <strong>The stalls</strong>, insert <strong>stalls.csv</strong> as a table with 3 columns. Lines: <strong>1.5 pt</strong> outside, <strong>0.5 pt</strong> inside. Shade the header row <strong>Light Grey</strong>. The table fits in its column, with <strong>12 pt</strong> of space below it. <em>(4 marks)</em></li>"
            "<li>At the start of the paragraph <strong>Every year</strong>, insert <strong>lantern.png</strong>. Width <strong>3 cm</strong>, keep the aspect ratio. Text wrap <strong>Square</strong>, aligned <strong>right</strong> relative to the <strong>column</strong>, top level with the first line. Brightness <strong>+20%</strong>, and add alt text. <em>(3 marks)</em></li>"
            "<li>Make the <strong>2</strong> in <strong>m2</strong> a superscript, and the second line of the page (Ashby Wood, last Saturday in October) <strong>italic</strong>. <em>(1 mark)</em></li>"
            f"<li>In the last paragraph, make <strong>web page</strong> a link to <strong>{WEB1}</strong> <em>(1 mark)</em></li><li>Look at the whole page, then <strong>save</strong> again.</li></ol>")
    checks = [chk("opened", "The source file is lantern.rtf", "The file {got}. Click Open and choose lantern.rtf.", is_="lantern.rtf"), chk("margins_are", "All margins are 2 cm and the gutter is 0.5 cm", "Your page {got}. Open Custom Margins.", is_=[2, 2, 2, 2], gutter=0.5), HF("header", "The header has the name and the number", "Check the left and the right box.", left="Sam Reed", right="ZZ999"), HF("footer", "The footer has the file name and Page X of Y as fields", "Use Document Info and Page Number.", left="{FILENAME}", right="Page {PAGE} of {NUMPAGES}"),
              LACKS("torch", "Every torch is a lantern", "Use Replace All."), SNIP("Find and Replace: 5", "A screenshot shows the 5 changes"), DEF(LWH, base="Normal"), DEF(LWS, base="Normal"), USED(LWH, "The title has LW-Head", P1[0], only=True), USED(LWS, "The four headings have LW-Sub", *SUBS1, only=True),
              SEC("Every year", "The middle part has two columns, 1 cm apart", "Click in it and open More Columns.", cols=2, gap=1), SEC(P1[0], "The title is not in columns", "Add a continuous section break at The walk.", cols=1), SEC("More about", "The last paragraph is not in columns", "Add a continuous section break at More about the walk.", cols=1), COUNT("next", 0, "There is no new page in the middle", "Your document has {got}. Use Continuous, not Next Page."),
              PARA("The list has square bullets at 0.5 cm, with the text at 1.2 cm", "Use Bullets and Adjust List Indents.", "Warm gloves", "Strong shoes", "A lantern with", "A cup", bullet="square", bullet_at=0.5, text_at=1.2), TAB("The table has the data of stalls.csv", "Insert the file and convert the text to a table.", cells=STALLS), TIS("The lines are 1.5 pt outside and 0.5 pt inside", "Use Borders and Shading.", out=1.5, in_=0.5), TAB("Only the header row is shaded", "Select the top row and use Shading.", head_shaded=True, body_shaded=False), TIS("The table fits in its column, with 12 pt below it", "Use AutoFit Window, and Before 12 on the next paragraph.", room=True, after=12),
              PIC("lantern", "lantern.png is in the right paragraph, 3 cm wide and not stretched", "Click at the start of Every year. Then use Size.", in_="Every year", at_start=True, width=3, stretched=False), PIC("lantern", "It is Square, on the right of the column, level with the first line", "Use Wrap Text and Position.", wrap="square", side="right", rel="column", below=0), PIC("lantern", "It has brightness +20% and alt text", "Use Corrections and Alt Text.", brightness=20, contrast=0, alt=True),
              chk("format", "The 2 in m2 is a superscript", "The 2 is {got}.", words="m2", part="2", is_={"script": "sup"}), chk("format", "The second line is italic", "The second line is {got}.", words=P1[1], is_={"italic": True}), LINK("web page", "w", WEB1), SAVED("LANTERN WALK")]
    return task("Practice paper 1: Moonlit Lantern Walk", html, d, "Do the steps in order. The two section breaks come before the columns. If a check fails at the end, repair it and click Save again.", checks, s, project=True, word=TIP_NAME)


# ---------- Practice paper 2: Snail Race Day
SDT, SDS0, SDS, SDB = ("SD-Title", "b s:22", "al:center ls:1 sa:10"), ("SD-Sub", "f:arial s:12", "ls:1 sb:6 sa:0"), ("SD-Sub", "b f:arial s:15", "ls:1 sb:12 sa:4"), ("SD-Text", "f:calibri s:12", "al:justify ls:1.15 sa:6")
RES = [["Snail", "Owner", "Minutes"], ["Turbo", "Mira", "14.5"], ["Lady Slime", "Theo", "9"], ["Number 7", "Anna", "11.25"], ["Lightning", "Omar", "31"]]
NEW = ["Pickle", "Lucas", "10.75"]
TIMES = [["Time", "Lawn", "Tent", "Pond", "Cafe"], ["10:00", "Snails get their numbers", "Shell painting", "Frog talk", "Tea and cake"], ["11:30", "First race", "Snail quiz", "Boat trip", "Soup"], ["14:00", "Final race", "Prizes", "Quiet hour", "More cake"]]
RACE = "Little Dene has the slowest race in the country. Thirty competitors crawl over a wet table, from the red circle in the middle to the edge. A competitor that falls asleep is out. The table is one meter wide, and a good competitor needs about ten minutes. We spray the table with H2O before each race, because dry snails do not move. Everybody can bring a snail, but please read the rules first. Some people train there snails for months. Others find a competitor under a stone on the way, wich is allowed."
RULES = ["Your snail has a number on its shell", "Do not touch the table", "Do not blow", "Take your snail home after the race"]
SNAIL = picture("snail", 5, 3.1, "left", hr="column", k="tight", fh=True, r=10, alt="A yellow snail with the number 7")


def race(done=False):
    lines = ["Adults\t2.50", "Children\t1", "Snails\t0.75"]
    t = RACE
    if done:
        t = t.replace("there snails", "their snails").replace("wich", "which").replace("competitor", "racer")
    sub = SDS if done else SDS0
    body = styled(t, SDB)
    f = lambda more: (SDB[0], SDB[1], "ls:1.15 sa:0" + more)   # noqa: E731
    order = sorted([*RES[1:], NEW], key=lambda r: float(r[2])) if done else RES[1:]
    w = [5.3, 5.3, 5.3]
    out = [styled("Snail Race Day at Little Dene", SDT), body, styled("Last year's results", sub), *table([RES[0], *order], w, look="f:calibri s:12"), styled("Prices", sub), *[styled(x, f(" tb:d7" if done else "")) for x in lines], styled("Rules", sub), *[styled(x, f(" li:number nu:abc" if done else "")) for x in RULES]]
    return out + [styled("Timetable", sub), *table(TIMES, [2, 4, 3.4, 3, 3], look="f:calibri s:12"), styled("The cafe stays open until the last snail has finished.", (SDB[0], SDB[1], SDB[2] + " sb:8"))]


def paper_2():
    d = paper("", tools=ALLT, pics=["snail", "watch", "balloon"], files=[{"name": "snails.docx", "paras": race(), "styles": style_defs(SDT, SDS0, SDB), "page": dict(FLOW)}], linkfiles=[], save={"folders": FOLDERS, "name": "Document1"})
    s = Sol(d).open("snails.docx").save("RACEDAY").margins(2.5, 2.5, 2.5, 2.5).hf("footer", "{DATE}", "", "{FILENAME}", "Footer. Left: Date & Time with the tick. Right: Document Info, File Name.")
    s.d["paras"] = race(True)
    s.d["styles"].update(style_defs(SDS))
    s.say("Change there snails to their snails, and wich to which.", "Replace: competitor with racer. Click Replace All.").snip("Modify Style: SD-Sub", f"Modify Style, SD-Sub: {style_steps(SDS)}. Click Screenshot, then OK.")
    s.look("Snail Race Day at Little Dene", "f:georgia s:26 i", "Select the title. Georgia, 26, Italic.").look("H2O", "sub", "Select the 2 in H2O. Click Subscript.", part="2")
    s.say("Click in Turbo. Insert Below. Type Pickle, Lucas, 10.75. Sort by Minutes, Number, Ascending, with a header row.", "Select the three prices. Tabs: 7, Decimal, Set.", "Select the four rules. Numbering: a, b, c.")
    s.brk("Timetable", NEXT).sec("Timetable", "Click in Timetable. Orientation: Landscape.", land=1)
    n = next(k for k, q in enumerate(s.d["paras"]) if words_of(q) == "Time")
    s.d["paras"][n:n + len(TIMES) * 5] = table(TIMES, [3.2, 6.4, 5.4, 4.8, 4.8], look="f:calibri s:12")
    s.say("Click in the timetable. AutoFit: AutoFit Window.")
    s.pic("Little Dene", SNAIL, lines=["Click at the start of Little Dene has. Pictures: snail.png. Size: Width 5, Rotation 10.", "Rotate: Flip Horizontal. Wrap Text: Tight.", "Position: Left, relative to Column, 0 cm below the paragraph. Alt Text: A yellow snail with the number 7."])
    s.d["paras"] = [marked(q, "Rules", "bm:Rules") if words_of(q) == "Rules" else q for q in s.d["paras"]]
    s.say("Select the heading Rules. Bookmark: Rules, Add.").look("the rules", link("b", "Rules"), "Select the rules in the first paragraph. Link to: Place in This Document, Rules.").say("Click Save.")
    html = ("<p>You help with a small village festival. Finish its information sheet. There are <strong>25 marks</strong>. Try to finish in <strong>50 minutes</strong>.</p><ol>"
            "<li>Open <strong>snails.docx</strong>. Save it as a <strong>Word Document</strong> called <strong>RACEDAY</strong> in the folder <strong>Paper 2</strong>. <em>(1 mark)</em></li>"
            "<li>Set all four margins to <strong>2.5 cm</strong>. <em>(1 mark)</em></li><li>Footer: the <strong>automated date</strong> on the left and the <strong>automated file name</strong> on the right. <em>(2 marks)</em></li>"
            "<li>Repair the <strong>two</strong> spelling mistakes in the first paragraph. <em>(2 marks)</em></li><li>Replace every <strong>competitor</strong> with <strong>racer</strong>, also in <strong>competitors</strong>. <em>(1 mark)</em></li>"
            "<li>Change the style <strong>SD-Sub</strong> so that it matches this table. Take a <strong>screenshot</strong> of the box Modify Style. <em>(3 marks)</em>" + style_table(SDS) + "</li>"
            "<li>Format the title: <strong>Georgia</strong>, <strong>26 pt</strong>, <strong>italic</strong>. Make the <strong>2</strong> in <strong>H2O</strong> a <strong>subscript</strong>. <em>(2 marks)</em></li>"
            "<li>In the table of last year's results, insert a row: <strong>Pickle</strong>, <strong>Lucas</strong>, <strong>10.75</strong>. Then sort the table by <strong>Minutes</strong> in <strong>ascending</strong> order. Every row stays whole. <em>(2 marks)</em></li>"
            "<li>The three prices: a <strong>decimal</strong> tab stop at <strong>7 cm</strong>. The four rules: a list that counts <strong>a, b, c</strong>. <em>(2 marks)</em></li>"
            "<li>The heading <strong>Timetable</strong> and everything after it go on a new <strong>landscape</strong> page. The first page stays portrait. The timetable is as wide as the text. <em>(3 marks)</em></li>"
            "<li>At the start of the paragraph <strong>Little Dene has</strong>, insert <strong>snail.png</strong>. Width <strong>5 cm</strong>, keep the aspect ratio. Flip it <strong>horizontally</strong> and turn it by <strong>10\u00b0</strong>. Text wrap <strong>Tight</strong>, aligned <strong>left</strong> relative to the <strong>column</strong>, top level with the first line. Add alt text. <em>(4 marks)</em></li>"
            "<li>Add the bookmark <strong>Rules</strong> at the heading <strong>Rules</strong>. In the first paragraph, make the words <strong>the rules</strong> a link to it. <em>(2 marks)</em></li><li>Look at both pages, then <strong>save</strong> again.</li></ol>")
    final = [RES[0], *sorted([*RES[1:], NEW], key=lambda r: float(r[2]))]
    checks = [chk("opened", "The source file is snails.docx", "The file {got}. Click Open and choose snails.docx.", is_="snails.docx"), SEC("Little Dene has", "All margins are 2.5 cm on page 1", "Open Custom Margins.", margins=[2.5, 2.5, 2.5, 2.5]), HF("footer", "The footer has the date and the file name as fields", "Use Date & Time with the tick, and Document Info.", left="{DATE}", right="{FILENAME}"),
              HAS("train their snails", "The first spelling mistake is repaired", "Read the sentence about training."), HAS("which is allowed", "The second spelling mistake is repaired", "Read the last sentence of the paragraph."), LACKS("competitor", "Every competitor is a racer", "Use Replace All."), DEF(SDS), USED(SDS, "The four headings have the style SD-Sub", "Last year", "Prices", "Rules", "Timetable", only=True), SNIP("Modify Style: SD-Sub", "A screenshot shows the settings of SD-Sub"),
              chk("format", "The title is Georgia, 26 pt, italic", "The title is {got}.", para=1, is_={"font": "Georgia", "size": 26, "italic": True}), chk("format", "The 2 in H2O is a subscript", "The 2 is {got}.", words="H2O", part="2", is_={"script": "sub"}), TAB("The results have the new row and the right order", "Insert the row, then sort by Minutes as numbers.", cells=final), PARA("The prices have a decimal tab stop at 7 cm", "Select the three lines and use Tabs.", "Adults", "Children", "Snails", tabs=[["d", 7]]), PARA("The rules count a, b, c, d", "Use Numbering.", *RULES, number="abc"),
              ABOVE("Timetable", "next"), SEC("Timetable", "The timetable is on a landscape page", "Click in it and use Orientation.", land=True), SEC("Little Dene has", "The first page is still portrait", "Click in page 1 and use Orientation.", land=False), TIS("The timetable is as wide as the text", "Use AutoFit Window.", n=2, room="full"), FLOWS("There are two pages, and none is empty", "Look for an extra break.", pages=2, blank=0),
              PIC("snail", "snail.png is in the right paragraph, 5 cm wide and not stretched", "Click at the start of Little Dene has. Then use Size.", in_="Little Dene", at_start=True, width=5, stretched=False), PIC("snail", "It is flipped horizontally and turned by 10\u00b0", "Use Rotate and the Size box.", flip="h", rotate=10), PIC("snail", "It is Tight, at the left of the column, level with the first line", "Use Wrap Text and Position.", wrap="tight", side="left", rel="column", below=0), PIC("snail", "It has alt text", "Use Alt Text.", alt=True), MARK("Rules", "Rules"), LINK("the rules", "b", "Rules"), SAVED("RACEDAY")]
    return task("Practice paper 2: Snail Race Day", html, d, "Do the steps in order. Sort the table after you insert the row. Add the section break before you change the orientation.", checks, s, project=True, word=TIP_NAME)


def lessons():
    out = []
    note = ["Clock News", "The museum has a new clock. It is made of glass, and you can see every wheel. The clock is in the long hall.", "Come and see it on Sunday. The clock strikes at noon."]
    H8 = ("CN-Head", "b f:georgia s:20", "al:center ls:1 sa:10")
    out.append(lesson(
        "plan-your-time-and-collect-evidence", "Plan Your Time and Collect Evidence", "Know how long you have, and what the examiner needs to see.",
        learn("Two minutes for each mark",
              "<p>In the practical exam, count about <strong>two minutes for each mark</strong>. A document task with 25 marks takes about 50 minutes.</p><!--term--><!--term-->"
              "<ol><li><strong>Read</strong> the whole task first: 5 minutes.</li><li><strong>Do</strong> the steps in order: 35 minutes.</li><li><strong>Check</strong> every step against the task: 10 minutes.</li></ol><p>Your teacher tells you the exact time and marks of your own exam.</p>",
              terms=[term("Time plan"), term("Mark scheme")], image=img("time-plan"), after="<p>If a step takes too long, mark it on the paper and go on. The next step can be easy.</p>", word=TIP_MARKS, cheat=cheat(("2 minutes for 1 mark", "How long a step can take"))),
        quiz("A step has 4 marks. About how long can it take?", ["8 minutes", "2 minutes", "4 minutes", "20 minutes"], "Two minutes for each mark: 4 x 2 = 8."),
        learn("Show what you did",
              "<p>The examiner sees your printed document or its PDF. Some things do not show there: the settings of a style, the number of replacements, the field codes. For these, you need a screenshot.</p>"
              "<ol><li>Open an <strong>Evidence Document</strong> before you start. Put your name and numbers in its header.</li><li>Paste each screenshot under its step number.</li><li>Make it big enough to read.</li></ol>",
              image=img("evidence-document"), after="<p>A cropped or tiny screenshot can lose the mark, even if your work is right.</p>", word=TIP_END, cheat=cheat(("Windows + Shift + S", "A screenshot of one box")), remember=REM[1]),
        predict("You have 6 minutes left. One step with 1 mark is not finished, and you have not checked the document. What is the better plan?", ["Check the document first, then try the step", "Try the step until the time is over", "Start the document again", "Print and leave"], "A check can find two or three lost marks. The step has only one."),
        fill("Complete the sentences.", ["First [[read]] the whole task.", "Take a screenshot [[before]] you", "click OK."], ["after", "print"], "After OK, the box with the settings is gone."),
        task("Find the mistake: no evidence",
             "<p>The style <strong>CN-Head</strong> is right, but the task also asked for a <strong>screenshot</strong> of its settings, and for the file name <strong>NEWS1</strong>. The file is called <strong>news 1</strong>.</p><ol><li>Open Modify Style for CN-Head and take a screenshot.</li><li>Save the document as <strong>NEWS1</strong> in the folder <strong>Paper 2</strong>.</li></ol>",
             (d := doc(styled(note[0], H8), *note[1:], styles=style_defs(H8), tools=["styles", "snip", "save", "select"], save={"folders": FOLDERS, "name": "news 1"})), "Click Screenshot while the box is open. Then click Cancel or OK.", [SNIP("Modify Style: CN-Head", "A screenshot shows the settings of CN-Head"), SAVED("NEWS1"), DEF(H8)],
             Sol(d).snip("Modify Style: CN-Head", "Modify Style, CN-Head. Click Screenshot, then Cancel.").save("NEWS1")),
        task("Your turn: three steps in six minutes",
             "<p>This is a short exam with <strong>3 marks</strong>. Look at the time when you start. Can you finish in 6 minutes?</p><ol><li>Replace every <strong>clock</strong> in small letters with <strong>watch</strong>, and take a <strong>screenshot</strong> of the number.</li><li>Set all four margins to <strong>3 cm</strong>.</li><li>Save the document as <strong>NEWS2</strong> in the folder <strong>Paper 2</strong>.</li></ol>",
             (d := paper(styled(note[0], H8), *note[1:], styles=style_defs(H8), tools=["find", "snip", "setup", "save", "select"], save={"folders": FOLDERS, "name": "Document1"})), "Tick Match case, so that the title Clock News stays. Save at the end.", [LACKS("clock is", "Every clock in small letters is a watch", "Use Replace All."), HAS("Clock News", "The title did not change", "Tick Match case."), HAS("The watch strikes", "The last sentence has watch", "Use Replace All."), SNIP("Find and Replace: 3", "A screenshot shows the 3 changes"), chk("margins_are", "All margins are 3 cm", "Your page {got}. Open Custom Margins.", is_=[3, 3, 3, 3]), SAVED("NEWS2")],
             Sol(d).replace("clock", "watch", "Tick Match case. ").snip("Find and Replace: 3 changes", "Click Screenshot while the message shows 3 changes.").margins(3, 3, 3, 3).save("NEWS2")),
    ))
    real = lambda files, first: learn("Now try it in Word", f"<p>Do the same paper in the real program, with a clock beside you.</p><ol><li>Download {files}. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Open a new document for your evidence. Put your name in its header.</li><li>Do all the steps in 50 minutes.</li></ol>", practice=True, after=f"<p>{first}</p>")   # noqa: E731
    out.append(lesson(
        "practice-paper-1-lantern-walk", "Practice Paper 1: Moonlit Lantern Walk", "A full document task with 25 marks: styles, columns, a list, a table and a picture.",
        learn("Before you start", "<p>This paper is like the document task in the exam. It has <strong>25 marks</strong>.</p><ol><li>Look at the time and write it down.</li><li>Read all the steps. They are above the page.</li><li>Click <strong>Full screen</strong> to have more room.</li><li>Click <strong>Submit</strong> only at the end. It tells you which steps are right.</li></ol><p>Your work is saved in this browser. You can stop and come back.</p>", word=tip("no help today", "Try the paper without the hint and without your notes. Afterwards, open the notes for each step that was wrong.")),
        paper_1(),
        real("<strong>lantern.rtf</strong>, <strong>stalls.csv</strong> and <strong>lantern.png</strong>", "Compare your document with the first model answer. Give yourself the marks, step by step."),
    ))
    out.append(lesson(
        "practice-paper-2-snail-race-day", "Practice Paper 2: Snail Race Day", "Another full task with 25 marks: proofreading, a sorted table, a landscape page and links.",
        learn("Before you start", "<p>This paper has <strong>25 marks</strong> too, with other skills. The source file has styles already.</p><ol><li>Look at the result of paper 1. Which steps were wrong? Read their notes first.</li><li>Look at the time and write it down.</li><li>Read all the steps, then begin.</li></ol>", word=tip("one step changes another", "If you add text or change a style, pages can move. That is why you look at all the pages at the end.")),
        paper_2(),
        real("<strong>snails.docx</strong> and <strong>snail.png</strong>", "Compare your document with the second model answer. Was it faster than paper 1?"),
    ))
    book = "../igcse-ict/"
    out.append({**lesson(
        "final-quiz-and-certificate", "Final Quiz and Certificate", "Check what you learned in the whole course, and print your certificate.",
        learn("Look how far you have come", "<p>You can do a whole document task now, from the source file to the last check:</p><ul><li>open, save and add fields to the header and footer</li><li>create and change styles that match a table</li><li>divide a page into sections and columns</li><li>set exact spacing, tab stops and lists</li><li>make, sort and format tables</li><li>place, turn and correct pictures</li><li>add links, and proofread your work</li></ul><p>Answer eight questions about the whole course.</p>"),
        quiz("The footer must show the file name, and it must change if you rename the file. What do you insert?", ["A field, with Document Info > File Name", "The name, typed by hand", "A screenshot of the name", "A bookmark"], "A field gets its text from the document."),
        quiz("You change the size in the style LC-Subhead. What happens to the headings with this style?", ["They all change", "Only the first one changes", "Nothing happens", "They lose the style"], "That is why a house style saves time."),
        quiz("The title goes across the page, and the text under it is in two columns. What is between them?", ["A continuous section break", "A page break", "A column break", "An empty line"], "The new section has its own number of columns on the same page."),
        true_false("In a table sort, you select one column and cut and paste it.", False, "False. Use Sort, so that every row stays whole."),
        quiz("Prices of 2.50, 14.75 and 0.8 must line up at the point. What do you set?", ["A decimal tab stop", "A right indent", "A hanging indent", "A bigger font"], "The points are then at the same place."),
        quiz("An image must have no text at its sides. Which text wrap do you choose?", ["Top and Bottom", "Square", "Tight", "Behind Text"], "The text is only above and below it."),
        true_false("Keep with next keeps a heading on the same page as its text.", True, "True. It works for the rows of a table, too."),
        quiz("Where do you set 12 pt of space below a table?", ["Before, on the paragraph under the table", "After, in the last row", "In Row Height", "In Borders and Shading"], "A table has no setting for the space below it."),
        fill("Complete the sentences.", ["For each mark, count about", "[[two]] minutes.", "Style settings do not show in", "print, so take a [[screenshot]]."], ["ten", "break"], "Paste it into your Evidence Document."),
        learn("More exam practice", f"<p>Our step by step booklets have more tasks in the style of the exam. They use Microsoft Word.</p><ul><li><a href=\"{book}document-production.html\"><strong>Unit 17, Document Production</strong></a>: page layout, styles, lists and tables.</li><li><a href=\"{book}images.html\"><strong>Unit 12, Images</strong></a>: place, resize, crop, rotate and flip pictures.</li><li><a href=\"{book}proofing.html\"><strong>Unit 15, Proofing</strong></a>: spelling, layout checks and corrections.</li></ul>"),
        learn("What next?", "<p>Well done! You can now make a document that matches a task exactly. Choose what to learn next:</p><ul><li><a href=\"../powerpoint-igcse/index.html\"><strong>PowerPoint Intermediate (for IGCSE ICT)</strong></a>: turn text files into slides, with exam-style tasks.</li><li><a href=\"../excel-course/index.html\"><strong>Excel Basic</strong></a>: spreadsheets for beginners. Add up numbers and make charts.</li><li><a href=\"../access-course/index.html\"><strong>Access Basic</strong></a>: databases for beginners. Keep lists in order and find things in them.</li><li><a href=\"../html-course/index.html\"><strong>HTML Basic</strong></a>: build your first web pages.</li></ul><p>Click <strong>Finish lesson</strong> to get your certificate.</p>"),
    ), "certificate": True, "certificate_text": "and finished two exam-style papers with styles, columns, tables, pictures and links."})
    return out


if __name__ == "__main__":
    write_section(8, lessons())
