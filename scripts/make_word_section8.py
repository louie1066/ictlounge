"""Builds content/word-course/section-8.json (Word Basic, Section 8 Pages and Printing). Run: python3 scripts/make_word_section8.py
Diagrams: scripts/make_word_diagrams.py. Notes: scripts/make_word_notes8.py. Practice files: scripts/make_word_practice.py 8.

Checked on 22 Dec 2026 against Microsoft support: Change margins (Layout > Margins, Custom Margins; one inch to start with), Change document layout (Layout >
Orientation), Insert a page break (Insert > Page Break), Remove a page break (Home > Show/Hide; automatic breaks cannot be deleted), Insert a header or footer
(Insert > Header or Footer; double-click to edit; Different First Page; Close Header and Footer or Esc; Remove Header), Insert page numbers (Insert > Page Number),
Insert and Update a table of contents (References > Table of Contents, an automatic style; Update Table > Update page numbers only or Update entire table), Print a
document (File > Print; Print All Pages; Custom Print, such as 3, 4-6; the arrows under the preview), Save or convert to PDF (File > Save As, type PDF; File > Export >
Create PDF/XPS). Ctrl + Click in the list, and Automatic Table 1 with the heading Contents: Microsoft Q&A and Indiana University. Paper: A4 is 21 x 29.7 cm."""
import json

from make_word_section1 import NO_BLANK, WC, chk, doc, img
from make_word_section5 import is_ as style_is, styled
from make_word_section7 import lines, table

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Page size": "The size of the paper, such as A4 or Letter.",
    "Portrait": "The page is taller than it is wide.",
    "Landscape": "The page is wider than it is tall.",
    "Margin": "The empty space between the edge of the paper and your text.",
    "Page break": "A mark that ends the page and starts a new one.",
    "Automatic page break": "A new page that Word starts by itself when the page is full.",
    "Header": "Text at the top of every page, such as the title. (It is not the same as the header row of a table.)",
    "Footer": "Text at the bottom of every page, such as your name.",
    "Header &amp; Footer tab": "A tab of tools for headers and footers. It shows only when you are working in one.",
    "Page number": "A number that Word puts on each page and keeps correct for you.",
    "Field": "A part of a document that Word fills in for you, such as a page number.",
    "Contents list": "A list of the headings in a document and the page each one is on. Word calls it a Table of Contents.",
    "References tab": "The tab that has the Table of Contents button.",
    "Update Table": "Makes the contents list match the document again.",
    "Print preview": "A picture of how your pages will look on paper.",
    "Page range": "The pages you choose to print, such as 2-4.",
    "PDF": "A kind of file that keeps its layout, so it looks the same on most devices.",
}
REM = {
    1: ["Choose the page size, orientation and margins before you start typing.", "Use portrait for most documents. Use landscape for wide tables and signs."],
    2: ["To start a new page, press Ctrl + Enter. Do not press Enter again and again.", "Text after a page break always starts on a new page, even if you add more text above it."],
    3: ["Type a header or footer once, and Word shows it on every page.", "Double-click the top or bottom of the page to change it. Press Esc to go back to your text."],
    4: ["Do not type page numbers by hand. Use Insert &gt; Page Number.", "Word changes the numbers for you when you add or delete a page."],
    5: ["Use heading styles first. Word makes the contents list from your headings.", "The list does not change as you type. Choose Update Table, then Update entire table."],
    6: ["Look at the print preview before you print. It can save paper and ink.", "Keep the .docx file so that you can make changes. Share a PDF when the layout must stay the same."],
}
BR = "\f"   # a page break, in a paragraph of its own


def term(word):
    return {"word": word.replace("&amp;", "&"), "say": T[word]}


def P(label, fail, **is_):   # the pages are as in is_ (WORD_PAGE_KEYS in generate.py)
    return chk("page", label, f"Your document {{got}}. {fail}", is_=is_)


def new_page(before, fail="Click at the start of that line and click Page Break."):
    return chk("page_break", f"\u201c{before}\u201d starts on a new page", f"Your document {{got}}. {fail}", before=before)


def breaks(n):
    return chk("page_breaks", f"There {'is 1 page break' if n == 1 else f'are {n} page breaks'}, and no more", f"Your document has {{got}} page break(s). It should have {n}. Click \u00b6 to see them.", is_=n)


def has(words, label, fail, **kw):
    return chk("text", label, fail, has=words, **kw)


def toc(*rows):
    """A contents list as paragraphs: toc((1, "Food", 1), (2, "Tea", 2)): level, heading, page. The same as buildToc() in js/word-course.js."""
    return [{"t": "Contents", "look": "s:20 c:teal", "f": "st:toct sb:12 sa:4"}, *({"t": f"{t}\t{n}", "f": f"st:toc{lv} sa:6" + (" in:1" if lv == 2 else "")} for lv, t, n in rows)]


def show(paras):   # the lines of a page in a solution
    return ["[Page break]" if p == BR else p if isinstance(p, str) else p["t"] for p in paras]


# "In Word" boxes (Microsoft 365 Word for Windows; Mac where it is different)
SETUP = {"path": "Layout > Size, or Orientation", "note": "A4 is the usual paper in most countries. In the USA and Canada it is <strong>Letter</strong>, which is a little wider and shorter. Choose the size that is in your printer."}
MARGINS = {"path": "Layout > Margins", "note": "Word starts with <strong>Normal</strong> margins: 2.54 cm (1 inch) on every side. Click <strong>Custom Margins</strong> to type your own. Some printers cannot print close to the edge of the paper, so do not make them too small."}
BREAK = {"path": "Insert > Page Break", "win": "Ctrl + Enter", "note": "Click at the start of the line that should go to the new page first."}
MARKS = {"path": "Home > Show/Hide \u00b6", "note": "Now you can see each page break. Select it and press <kbd>Delete</kbd>. An automatic page break cannot be deleted: it moves when your text gets longer or shorter."}
HEADER = {"path": "Insert > Header, or Footer", "mouse": "Double-click the top or bottom of a page", "note": "Word shows some ready-made designs. Choose <strong>Edit Header</strong> to type your own. To finish, click <strong>Close Header and Footer</strong> or press <kbd>Esc</kbd>."}
REMOVE = {"path": "Insert > Header > Remove Header", "note": "To put the text on the right, click in the header and use <strong>Home</strong> &gt; <strong>Align Right</strong>."}
NUMBER = {"path": "Insert > Page Number > Bottom of Page", "note": "Then choose where the number goes, such as <strong>Plain Number 2</strong> for the center."}
FIRST = {"path": "Header & Footer > Different First Page", "note": "Many reports have no header or number on the title page. Tick this box, and page 1 has its own header and footer. We do not have it on our practice page."}
TOC = {"path": "References > Table of Contents > Automatic Table 1", "note": "In Word, hold <kbd>Ctrl</kbd> and click a line of the list to go to that heading. On our page, just click it. On a Mac, the names of the automatic styles are different, such as <strong>Classic</strong>."}
UPDATE = {"path": "References > Update Table", "mouse": "Right-click the list, then click Update Field", "note": "<strong>Update page numbers only</strong> does not look at the words. If a heading is new or has changed, choose <strong>Update entire table</strong>."}
PRINT = {"path": "File > Print", "win": "Ctrl + P", "note": "Use the arrows under the preview to see each page. For some of the pages, type them in the <strong>Pages</strong> box, such as <strong>2-4</strong> or <strong>1, 3</strong>."}
PDF = {"path": "File > Save As > PDF (*.pdf)", "note": "Choose PDF in the list of file types. <strong>File</strong> &gt; <strong>Export</strong> &gt; <strong>Create PDF/XPS</strong> does the same job."}

PRACTICE = {"folders": ["Documents", "School"]}


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    PLAN = [("Time", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"), ("Morning", "Swimming", "Library", "Swimming", "Shopping", "Library"), ("Afternoon", "Homework", "Football", "Homework", "Football", "Cinema")]
    CAKE = [styled("Cake Stall", "t"), "Today at the front gate, from 10:00 to 2:00.", "Every cake is made by our class.", "All the money goes to the animal shelter."]
    out.append({
        "id": "page-size-orientation-and-margins", "title": "Page Size, Orientation and Margins",
        "summary": "Choose the paper, turn the page and set the space around your text.",
        "steps": [
            {"type": "learn", "title": "Choose the paper",
             "html": "<p>Your words will be on paper one day, or on a page that looks like paper. So choose the page first.</p><!--term--><!--term--><!--term-->"
                     "<p>Try it: click <strong>Orientation</strong> and choose <strong>Landscape</strong>. The small picture above the page shows its true shape. Then try <strong>Size</strong> &gt; <strong>A5</strong>.</p>",
             "terms": [term("Page size"), term("Portrait"), term("Landscape")], "image": img("page-size-and-orientation"),
             "doc": doc(styled("Lost Kite", "t"), "Red and yellow, with a long tail.", "Please bring it to the park office.", tools=["setup"]),
             "after": "<p>The words did not change. Only the paper did. A5 is half as big as A4, so less text fits on it.</p>",
             "word": SETUP, "cheat": [{"code": "Layout > Size", "say": "Sets the size of the paper"}, {"code": "Layout > Orientation", "say": "Portrait (tall) or Landscape (wide)"}]},
            {"type": "quiz", "ask": "You are writing a letter to your school. Which page is best?",
             "options": ["Portrait, because most letters are tall", "Landscape, because letters have long lines", "Landscape, because it uses less ink", "It is not possible to choose"],
             "answer": 0, "explain": "Letters, stories and reports are nearly always portrait. Landscape is good for wide tables and signs."},
            {"type": "learn", "title": "The space around the text",
             "html": "<p>Text does not go right to the edge of the paper. There is empty space on all four sides.</p><!--term-->"
                     "<ol><li>Click <strong>Margins</strong> and choose <strong>Wide</strong>. What happens to the lines?</li><li>Choose <strong>Narrow</strong>.</li><li>Go back to <strong>Normal</strong>.</li></ol>",
             "terms": [term("Margin")], "image": img("margins-around-the-text"),
             "doc": doc(styled("Foxes in the City", "h1"), "Many foxes live in cities. They sleep in the day, under a shed or in a quiet garden, and look for food at night.", "They eat almost anything: fruit, insects, mice and food that people throw away.", "If you see a fox, stay calm and do not feed it. It will soon walk away.", tools=["setup"]),
             "after": "<p><strong>Wide</strong> margins leave less room, so the lines are short. With <strong>Narrow</strong> margins, more words fit on each line.</p>",
             "word": MARGINS, "cheat": [{"code": "Layout > Margins", "say": "Sets the space around the text"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "This page has Normal margins. You choose Wide. What happens?",
             "doc": doc("The museum opens at nine. We meet at the main door, and our guide shows us the dinosaurs first.", page={"margins": "normal"}), "options": ["The lines get shorter", "The words get bigger", "The paper gets bigger", "Some of the words are deleted"],
             "answer": 0, "explain": "Wide margins take space from the text. The words move to new lines, but none of them are lost."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["A tall page is [[portrait]].", "A wide page is [[landscape]].", "The space at the edge is", "the [[margin]]."],
             "extra": ["border", "header"],
             "explain": "All three choices are on the Layout tab."},
            {"type": "code", "title": "Find the mistake: a squeezed planner",
             "html": "<p>This planner has six columns, but the page is tall and thin. The words are squeezed, and some of them break in two.</p><p>Give the table more room: turn the page to <strong>landscape</strong>.</p><p>This table always fills the space between the margins. In Word, you do that with <strong>Table Layout</strong> &gt; <strong>AutoFit</strong> &gt; <strong>AutoFit Window</strong>.</p>",
             "doc": doc(styled("My Holiday Week", "h1"), *table(*PLAN, bold=True, shade="lightblue"), "", tools=["setup"], page={"orient": "portrait"}),
             "hint": "Click Orientation, then Landscape. You do not have to change the table.",
             "checks": [P("The page is landscape", "Click Orientation, then Landscape.", orient="landscape"), P("The page size is still A4", "Click Size and choose A4.", size="a4")],
             "solution": ["My Holiday Week", *lines(*PLAN), "", "[Page: Landscape]"]},
            {"type": "code", "title": "Your turn: a sign for a cake stall",
             "html": "<p>Set up the page for this sign.</p><ol><li>Choose the page size <strong>A4</strong>.</li><li>Turn the page to <strong>landscape</strong>.</li><li>Choose <strong>Narrow</strong> margins, so that there is room for big letters.</li></ol>",
             "doc": doc(*CAKE, tools=["setup", "font"], page={"size": "letter"}),
             "hint": "All three buttons are in the row called Layout: Size, Orientation and Margins. The choice with a frame around it is the one you have now.",
             "checks": [P("The page size is A4", "Click Size, then A4.", size="a4"), P("The page is landscape", "Click Orientation, then Landscape.", orient="landscape"), P("The margins are Narrow", "Click Margins, then Narrow.", margins="narrow")],
             "solution": [*show(CAKE), "[Page: A4, Landscape, Narrow margins]"]},
        ]})

    # ---------- Lesson 2 ----------
    SCENE1 = ["A small island at night. The wind is loud.", "PIA: The map was in my bag. I am sure it was.", "BEN: Then the wind has taken it.", "PIA: We cannot find the cave without it.", "BEN: Look! There is a light on the hill.", "They run to the hill. The stage goes dark."]
    SCENE2 = ["Inside the cave. An old man holds the map.", "OLD MAN: Is this what you are looking for?"]
    SPACE = ["Which planet is the closest to the Sun?", "Which planet is the largest?", "How many planets go around the Sun?"]
    out.append({
        "id": "page-breaks", "title": "Page Breaks",
        "summary": "Start a new page in the right place, and keep it there.",
        "steps": [
            {"type": "learn", "title": "Start a new page",
             "html": "<p>Sometimes a new part should start at the top of a new page, even when the old page is not full.</p><!--term-->"
                     "<ol><li>Click at the start of <strong>Soup</strong>.</li><li>Click <strong>Page Break</strong>, or press <kbd>Ctrl</kbd> + <kbd>Enter</kbd>.</li><li>Now go to the end of the line about the salad, press <kbd>Enter</kbd> and type a new line. Does <strong>Soup</strong> stay at the top of page 2?</li></ol>",
             "terms": [term("Page break")], "image": img("page-break-or-enter"),
             "doc": doc(styled("Salad", "h1"), "Cut two tomatoes and a cucumber. Add oil and lemon.", styled("Soup", "h1"), "Cook three carrots and an onion for 20 minutes.", tools=["break"]),
             "after": "<p>Yes. The page break holds its place, so you can add as much text above it as you like.</p>",
             "word": BREAK, "cheat": [{"code": "Ctrl + Enter", "say": "Page break: starts a new page"}]},
            {"type": "quiz", "ask": "Why is a page break better than pressing Enter twenty times?",
             "options": ["The new page stays right when you add text above it", "It makes the file name shorter", "It prints on both sides of the paper", "It changes the size of the text"],
             "answer": 0, "explain": "Empty lines move when the text above them changes. Then your new page starts in the wrong place."},
            {"type": "learn", "title": "Two kinds of page break",
             "html": "<p>When a page is full, Word goes on to the next one by itself. You do not have to do anything.</p><!--term-->"
                     "<p>The page breaks that <strong>you</strong> add are hidden, but you can show them and delete them.</p>"
                     "<ol><li>Click <strong>\u00b6</strong>. You can see the page break now.</li><li>Click at the start of <strong>Rainy days</strong> and press <kbd>Backspace</kbd>. The page break goes.</li></ol>",
             "terms": [term("Automatic page break")], "image": img("two-kinds-of-page-break"),
             "doc": doc(styled("Sunny days", "h1"), "Play in the garden or ride to the lake.", BR, styled("Rainy days", "h1"), "Read, draw, or bake some bread.", tools=["break"]),
             "after": "<p>Now both parts are on one page. <strong>Undo</strong> brings the page break back.</p>",
             "word": MARKS, "cheat": [{"code": "\u00b6 Show/Hide", "say": "Shows page breaks, so you can delete them"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "There is a page break before Answers. You add three more lines under Questions. Where is Answers now?",
             "doc": doc(styled("Questions", "h1"), "What is the capital of Japan?", BR, styled("Answers", "h1"), "Tokyo"), "options": ["At the top of page 2", "In the middle of page 2", "At the bottom of page 1", "On page 5"],
             "answer": 0, "explain": "Text after a page break always starts at the top of a new page. The new lines go on page 1, where there is still room."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["For a new page, press", "[[Ctrl]] + [[Enter]].", "To see page breaks, click", "[[Show/Hide]]."],
             "extra": ["Shift", "Print"],
             "explain": "Enter alone only starts a new paragraph."},
            {"type": "code", "title": "Find the mistake: a play full of empty lines",
             "html": "<p>Scene 2 should start on a new page. Somebody pressed <kbd>Enter</kbd> again and again to push it down.</p><ol><li>Delete all the empty lines.</li><li>Put a page break before <strong>Scene 2</strong>.</li></ol>",
             "doc": doc(styled("The Lost Map", "t"), styled("Scene 1", "h1"), *SCENE1, *[""] * 18, styled("Scene 2", "h1"), *SCENE2, tools=["select", "break"], marks=True),
             "hint": "Click the first empty line. Hold Shift and click the last empty line. Then press Delete. If one empty line is left, press Backspace. Next, click at the start of Scene 2 and click Page Break.",
             "checks": [NO_BLANK, new_page("Scene 2"), breaks(1), has("the stage goes dark. scene 2 inside the cave", "All the words of the play are still there", "Some words are missing. Click Undo to bring them back.")],
             "solution": ["The Lost Map", "Scene 1", *SCENE1, "[Page break]", "Scene 2", *SCENE2]},
            {"type": "code", "title": "Your turn: hide the answers",
             "html": "<p>In this quiz, everybody can see the answers under the questions! Put them on a page of their own.</p><ul><li>Start a new page at <strong>Answers</strong>.</li><li>Add one more question at the end of page 1: <strong>Which planet has bright rings?</strong></li></ul>",
             "doc": doc(styled("Space Quiz", "t"), styled("Questions", "h1"), *SPACE, styled("Answers", "h1"), "Mercury, Jupiter, eight and Saturn.", tools=["break"]),
             "hint": "Click at the start of Answers and click Page Break. Then click at the end of the last question, press Enter and type the new one.",
             "checks": [new_page("Answers"), breaks(1), has("around the sun? which planet has bright rings", "The new question is the last one on page 1", "Click after \u201cHow many planets go around the Sun?\u201d, press Enter and type: Which planet has bright rings?"), NO_BLANK],
             "solution": ["Space Quiz", "Questions", *SPACE, "Which planet has bright rings?", "[Page break]", "Answers", "Mercury, Jupiter, eight and Saturn."]},
        ]})

    # ---------- Lesson 3 ----------
    TRAIN = [["Ivo waited on the dark platform with one small bag.", "At midnight, a train came in without a sound."], ["All its windows were bright, but the seats were empty.", "Ivo took a deep breath and climbed in."], ["In the morning, he could see mountains and snow.", "He had no idea which country it was."]]
    VOLC = [styled("What Is a Volcano?", "h1"), "A volcano is an opening in the ground. Hot melted rock, ash and gas can come out of it.", BR, styled("Magma and Lava", "h1"), "Melted rock under the ground is called magma. When it comes out, we call it lava.", BR, styled("Living Near a Volcano", "h1"), "Many people do, because the soil is often good for plants."]
    out.append({
        "id": "headers-and-footers", "title": "Headers and Footers",
        "summary": "Put a title or a name on every page by typing it only once.",
        "steps": [
            {"type": "learn", "title": "Above and below the text",
             "html": "<p>Look at a page from a book. There is often a small line at the top or the bottom, outside the main text.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>Header</strong>, then <strong>Edit Header</strong>.</li><li>Type <strong>My Travel Diary</strong>.</li><li>Click <strong>Close Header and Footer</strong>. Look at both pages.</li></ol>",
             "terms": [term("Header"), term("Footer"), term("Header &amp; Footer tab")], "image": img("header-and-footer"),
             "doc": doc(styled("Day 1", "h1"), "We took the early boat to the island.", BR, styled("Day 2", "h1"), "It rained, so we visited the old lighthouse.", tools=["header"]),
             "after": "<p>You typed the words once, and they are on both pages. While you worked in the header, the main text was grey.</p>",
             "word": HEADER, "cheat": [{"code": "Insert > Header / Footer", "say": "Text at the top or bottom of every page"}, {"code": "Esc", "say": "Goes back to the main text"}]},
            {"type": "quiz", "ask": "Your report has 12 pages. You want your name at the bottom of each one. How many times do you type it?",
             "options": ["Once, in the footer", "12 times, once for each page", "Once, on the last line of page 1", "Twice, in the header and the footer"],
             "answer": 0, "explain": "A footer shows on every page, so you type it only once."},
            {"type": "learn", "title": "Change it once",
             "html": "<p>If the title changes, you do not have to look for it on every page. You change the header one time.</p>"
                     "<ol><li><strong>Double-click</strong> the header at the top of the page. On a phone, tap <strong>Header</strong> &gt; <strong>Edit Header</strong>.</li><li>Change <strong>Plan</strong> to <strong>Guide</strong>.</li><li>Click the <strong>Align Right</strong> button beside the name Header &amp; Footer. Then press <kbd>Esc</kbd>.</li></ol>",
             "image": img("one-header-every-page"),
             "doc": doc(styled("Before the party", "h1"), "Write a list of guests.", BR, styled("On the day", "h1"), "Put the drinks in cold water.", BR, styled("After the party", "h1"), "Say thank you to your helpers.", tools=["header"], page={"header": "Party Plan"}),
             "after": "<p>All three pages say <strong>Party Guide</strong> now, on the right.</p>",
             "word": REMOVE, "cheat": [{"code": "Double-click the header", "say": "Opens it, so you can change it"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You delete the footer on page 2 of this document. What happens on page 1?",
             "doc": doc(styled("Morning", "h1"), "Feed the hens.", BR, styled("Evening", "h1"), "Close the gate.", page={"footer": "Green Farm"}), "options": ["Its footer goes too", "Nothing changes on page 1", "Its text goes too", "Page 1 is deleted"],
             "answer": 0, "explain": "It is one footer that shows on all the pages. If you change it in one place, it changes everywhere."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["The [[header]] is at the top.", "The [[footer]] is at the bottom.", "Press [[Esc]] to go back to", "your text."],
             "extra": ["margin", "Tab"],
             "explain": "You can also double-click the main text to go back to it in Word."},
            {"type": "code", "title": "Find the mistake: a title that moves",
             "html": "<p>Somebody typed <strong>The Night Train</strong> as normal text at the top of each page. Then they added a line on page 2, and the title there is not at the top any more.</p><ol><li>Delete all three lines that say <strong>The Night Train</strong>.</li><li>Put <strong>The Night Train</strong> in the header.</li></ol>",
             "doc": doc("The Night Train", *TRAIN[0], BR, TRAIN[1][0], "The Night Train", TRAIN[1][1], BR, "The Night Train", *TRAIN[2], tools=["select", "header"]),
             "hint": "Click one of the titles, select the whole line and press Delete. Press Backspace if an empty line is left. Do this three times. Then click Header, Edit Header, and type the title.",
             "checks": [chk("text", "The title is not in the main text", "\u201cThe Night Train\u201d is still in the main text. Look on all three pages.", lacks="The Night Train"), P("The header says The Night Train", "Click Header, then Edit Header, and type: The Night Train", header="The Night Train"), NO_BLANK, P("There are still 3 pages", "Click Undo until the page breaks are back.", pages=3),
                        has("he had no idea which country it was", "The story is still there", "Some of the story is missing. Click Undo.")],
             "solution": [*TRAIN[0], "[Page break]", *TRAIN[1], "[Page break]", *TRAIN[2], "[Header: The Night Train]"]},
            {"type": "code", "title": "Your turn: a report about volcanoes",
             "html": "<p>Nadia wrote this report. Add a header and a footer.</p><ol><li>Type <strong>Volcanoes</strong> in the header.</li><li>Type <strong>Nadia Karim</strong> in the footer.</li><li>Put the footer on the <strong>right</strong>.</li></ol>",
             "doc": doc(*VOLC, tools=["header"]),
             "hint": "Click Header, then Edit Header, and type Volcanoes. Click Go to Footer and type the name. Then click the Align Right button in the same row.",
             "checks": [P("The header says Volcanoes", "Click Header, then Edit Header.", header="Volcanoes"), P("The footer says Nadia Karim", "Click Footer, then Edit Footer.", footer="Nadia Karim"), P("The footer is on the right", "Click Footer, Edit Footer, then the Align Right button.", footer_align="right")],
             "solution": [*show(VOLC), "[Header: Volcanoes]", "[Footer: Nadia Karim, Right]"]},
        ]})

    # ---------- Lesson 4 ----------
    BIKE = [styled("Clean It", "h1"), "Wash off the mud with warm water.", BR, styled("Check It", "h1"), "Look at the brakes, the tyres and the lights.", BR, styled("Oil It", "h1"), "Put a little oil on the chain."]
    OWL = ["Every night, an owl sat on the roof of the school.", "Nobody knew why, until Jun left her coat behind.", BR, "She went back when it was dark. The owl was inside, in the library.", "It was turning the pages of a big blue book.", BR, "\u201cYou are late,\u201d said the owl. \u201cI am already on chapter nine.\u201d"]
    out.append({
        "id": "page-numbers", "title": "Page Numbers",
        "summary": "Let Word number the pages, so that the numbers are always correct.",
        "steps": [
            {"type": "learn", "title": "Let Word count",
             "html": "<p>If you drop ten loose pages, page numbers tell you the right order. Word can count the pages for you.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>Page Number</strong>.</li><li>Choose <strong>Bottom of Page, Center</strong>.</li><li>Scroll down. Which number is on page 3?</li></ol>",
             "terms": [term("Page number"), term("Field")], "image": img("a-page-number-is-a-field"),
             "doc": doc(styled("Spring", "h1"), "The first flowers come out.", BR, styled("Summer", "h1"), "The days are long and warm.", BR, styled("Autumn", "h1"), "The leaves turn red and gold.", tools=["number", "break"]),
             "after": "<p>You clicked once, and each page has its own number: 1, 2 and 3. A page number is in the header or footer, but it is a <strong>field</strong>, so it is not the same on every page.</p>",
             "word": NUMBER, "cheat": [{"code": "Insert > Page Number", "say": "Word numbers every page"}]},
            {"type": "quiz", "ask": "What is a field in Word?",
             "options": ["A part that Word fills in for you", "A box for a picture", "A page with no text", "A line around a table"],
             "answer": 0, "explain": "A page number is a field. Word works out the right number for each page."},
            {"type": "learn", "title": "Numbers that stay correct",
             "html": "<p>What happens to the numbers when you add a page?</p>"
                     "<ol><li>Look at the numbers of the two pages.</li><li>Click at the start of <strong>Lunch</strong> and click <strong>Page Break</strong>.</li><li>Look at the number under <strong>Dinner</strong>.</li></ol>",
             "image": img("page-numbers-count-again"),
             "doc": doc(styled("Breakfast", "h1"), "Porridge with apple", styled("Lunch", "h1"), "Bean soup and bread", BR, styled("Dinner", "h1"), "Rice with fish", tools=["number", "break"], page={"number": "bottom right"}),
             "after": "<p>Dinner was on page 2, and now it is on page 3. Word changed the number for you.</p>",
             "word": FIRST, "cheat": [{"code": "Different First Page", "say": "No header or number on the title page"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You delete the page break before Cats, so that Cats moves up to page 1. Which number is under Fish now?",
             "doc": doc(styled("Dogs", "h1"), "They need a walk every day.", BR, styled("Cats", "h1"), "They sleep a lot.", BR, styled("Fish", "h1"), "They need clean water.", page={"number": "bottom center"}), "options": ["2", "3", "1", "There is no number"],
             "answer": 0, "explain": "Dogs and Cats share page 1, so Fish is on page 2. Word counts the pages again by itself."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["1. Click the [[Insert]] tab.", "2. Click Page [[Number]].", "3. Choose [[Bottom]] of Page."],
             "extra": ["Break", "View"],
             "explain": "You can also choose Top of Page. Then the number goes in the header."},
            {"type": "code", "title": "Find the mistake: three pages called Page 1",
             "html": "<p>Somebody typed <strong>Page 1</strong> in the footer. A footer is the same everywhere, so now every page says Page 1!</p><ol><li>Take the typed words out of the footer.</li><li>Insert real page numbers at the <strong>bottom</strong> of the page.</li></ol>",
             "doc": doc(*BIKE, tools=["header", "number"], page={"footer": "Page 1"}),
             "hint": "Click Footer, then Remove Footer. Then click Page Number and choose one of the places at the bottom.",
             "checks": [P("There are no typed words in the footer", "Click Footer, then Remove Footer.", footer=""), P("There is a real page number at the bottom", "Click Page Number, then Bottom of Page.", number="bottom")],
             "solution": [*show(BIKE), "[Footer: ]", "[Page number: Bottom of Page, Center]"]},
            {"type": "code", "title": "Your turn: a story with three pages",
             "html": "<p>Get this story ready for the class book.</p><ol><li>Put a page number at the <strong>bottom</strong> of every page, in the <strong>center</strong>.</li><li>Type the title <strong>The Night Reader</strong> in the header.</li></ol>",
             "doc": doc(*OWL, tools=["header", "number"]),
             "hint": "Click Page Number and choose Bottom of Page, Center. Then click Header and Edit Header, and type the title.",
             "checks": [P("The page number is at the bottom, in the center", "Click Page Number, then Bottom of Page, Center.", number="bottom center"), P("The header says The Night Reader", "Click Header, then Edit Header.", header="The Night Reader"), P("The footer has only the page number", "Click Footer, then Edit Footer, and delete the words.", footer="")],
             "solution": [*show(OWL), "[Header: The Night Reader]", "[Page number: Bottom of Page, Center]"]},
        ]})

    # ---------- Lesson 5 ----------
    GARDEN = [styled("School Garden Guide", "t"), *toc((1, "Seeds", 1), (1, "Water", 1), (1, "Harvest", 2)), styled("Seeds", "h1"), "Plant them in rows, not too deep.", styled("Water", "h1"), "Water the plants early in the morning.", BR,
              styled("Picking", "h1"), "Pick beans when they are long and thin.", {"t": "Tools", "look": "b s:16"}, "Clean them and put them back in the shed."]
    BIRDS = [styled("Birds in Our Park", "t"), "", styled("Where to Look", "h1"), "The best place is the bridge by the pond.", BR, styled("Birds You May See", "h1"), styled("Heron", "h2"), "Tall and grey. It stands very still in the water.", styled("Magpie", "h2"), "Black and white, with a long tail."]
    out.append({
        "id": "an-automatic-contents-list", "title": "An Automatic Contents List",
        "summary": "Let Word make a list of your headings and pages, and keep it up to date.",
        "steps": [
            {"type": "learn", "title": "A list from your headings",
             "html": "<p>A contents list helps people find the right page fast. You do not type it. Word makes it from your headings.</p><!--term--><!--term-->"
                     "<ol><li>Click the empty line under the title.</li><li>Click <strong>Table of Contents</strong>.</li><li>Click a line in the list. Where does it take you?</li></ol>",
             "terms": [term("Contents list"), term("References tab")], "image": img("contents-list-from-headings"),
             "doc": doc(styled("Guide to the School", "t"), "", styled("The Library", "h1"), "It is open at lunch and after school.", BR, styled("The Science Rooms", "h1"), "Always wait for a teacher.", BR, styled("The Hall", "h1"), "We eat here, and we have concerts here.", tools=["contents"]),
             "after": "<p>Word found the three headings and their pages. A click on a line goes to its heading.</p>",
             "word": TOC, "cheat": [{"code": "References > Table of Contents", "say": "Makes a contents list from your headings"}]},
            {"type": "quiz", "ask": "You insert a contents list, but the part called Safety is not in it. Why?",
             "options": ["Safety does not have a heading style", "Safety is on the first page", "Safety is a short word", "The document is not saved"],
             "answer": 0, "explain": "Big, bold text looks like a heading, but Word looks only for heading styles, such as Heading 1."},
            {"type": "learn", "title": "Keep it up to date",
             "html": "<p>When you change the document, the list stays as it was until you tell Word to look again.</p><!--term-->"
                     "<ol><li>Change the heading <strong>Trains</strong> to <strong>Trains and Trams</strong>. Look at the list.</li><li>Click <strong>Update Table</strong>.</li><li>Choose <strong>Update entire table</strong>, then <strong>OK</strong>.</li></ol>",
             "terms": [term("Update Table")], "image": img("update-the-contents-list"),
             "doc": doc(*toc((1, "Buses", 1), (1, "Trains", 2)), styled("Buses", "h1"), "Number 8 stops at our door.", BR, styled("Trains", "h1"), "The station is ten minutes away.", tools=["contents", "break"]),
             "after": "<p>At first, the list still said Trains. After the update, it has the new words. <strong>Update page numbers only</strong> would not change the words.</p>",
             "word": UPDATE, "cheat": [{"code": "Update entire table", "say": "New words and new page numbers"}, {"code": "Update page numbers only", "say": "The words stay as they are"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "The heading Drums is new, and it is not in the list yet. You choose Update page numbers only. What happens?",
             "doc": doc(*toc((1, "Guitar", 1), (1, "Piano", 2)), styled("Guitar", "h1"), "It has six strings.", BR, styled("Piano", "h1"), "It has 88 keys.", styled("Drums", "h1"), "You play them with sticks."), "options": ["Drums is still not in the list", "Drums comes at the end of the list", "The whole list is deleted", "Drums becomes page 1"],
             "answer": 0, "explain": "Page numbers only means only the numbers. For a new heading, choose Update entire table."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["1. Give each part a", "   [[heading]] style.", "2. Click [[References]],", "   then Table of Contents.", "3. After changes, click", "   [[Update]] Table."],
             "extra": ["Insert", "bold"],
             "explain": "The headings come first. Without them, the list is empty."},
            {"type": "code", "title": "Find the mistake: an old contents list",
             "html": "<p>This contents list is wrong in two ways:</p><ul><li>It says <strong>Harvest</strong>, but that part has a new name.</li><li>The part <strong>Tools</strong> is missing. Its name is only bold text, not a heading.</li></ul><p>Give <strong>Tools</strong> the style <strong>Heading 1</strong>. Then update the whole list.</p>",
             "doc": doc(*GARDEN, tools=["style", "contents"]),
             "hint": "Click in the word Tools and click Heading 1. Then click Update Table, choose Update entire table and click OK. Do it in this order.",
             "checks": [style_is(8, "Heading 1", "Tools"), chk("contents", "The contents list matches the headings and pages", "Your contents list {got}. Click Update Table, then Update entire table.", after=1)],
             "solution": ["School Garden Guide", "[Contents list]", *show(GARDEN[5:]), "[Style line 8: Heading 1]"]},
            {"type": "code", "title": "Your turn: a guide to birds",
             "html": "<p>Finish this guide.</p><ol><li>Insert a contents list on the empty line under the title.</li><li>At the end of the document, add a new part. Type the heading <strong>What to Bring</strong> with the style <strong>Heading 1</strong>.</li><li>Under it, type <strong>Binoculars and a notebook.</strong></li><li>Update the whole list.</li></ol>",
             "doc": doc(*BIRDS, tools=["style", "contents"]),
             "hint": "Click the empty line, then Table of Contents. At the end, press Enter, type What to Bring and click Heading 1. Press Enter and type the last line. Then click Update Table and choose Update entire table.",
             "checks": [chk("contents", "The contents list is under the title and matches the headings", "Your contents list {got}. Click Update Table, then Update entire table.", after=1), style_is(9, "Heading 1", "What to Bring"), has("what to bring binoculars and a notebook", "The new part is there", "Type the heading What to Bring, then the line under it: Binoculars and a notebook."), NO_BLANK],
             "solution": ["Birds in Our Park", "[Contents list]", *show(BIRDS[2:]), "What to Bring", "Binoculars and a notebook.", "[Style line 9: Heading 1]"]},
        ]})

    # ---------- Lesson 6 ----------
    INVITE = [styled("Neighbours\u2019 Garden Party", "h1"), "Dear neighbours,", "This summer we would like to meet everyone who lives in our street. Some of us have been here for thirty years, and some of us moved in last month.",
              "The party is on Saturday, 12 July, in the garden of number 14. We start at three o\u2019clock in the afternoon and finish when the last cake is gone.",
              "Please bring something to eat that you can share. It can be a salad, some fruit, bread or a cake. We have plenty of cold drinks, plates and glasses, so you do not need to bring those.",
              "There will be games for the children under the big tree, and Mr Costa has promised to play his accordion. If you play music too, please bring your instrument with you.",
              "We have only twelve chairs, so please carry a chair or a blanket with you if you can. If it rains, we will all move into the garage. It is big enough for everybody, and it has a very good roof.",
              "Would you like to help? We need two people to put up the tables at one o\u2019clock, and two people to wash the glasses at the end.",
              "At five o\u2019clock, there will be a small quiz about our street. Do you know who built the oldest house, or why there is a blue door in the wall? Ask your grandparents now, because the winning team gets a basket of apples from our tree.",
              "Dogs are welcome too, but please keep them on a lead, because our two cats live in the garden and they are very shy when they meet somebody new. Come in by the green gate, please.",
              "Please tell us by the first of July if you can come. You can knock at our door or put a note in our letter box.", "Lena and Paulo, number 14"]
    CONCERT = [styled("Summer Concert", "t"), "Friday, 20 June, 6:30 in the school hall", BR, styled("Programme", "h1"), "School choir: three songs from the sea", "Hana: piano", "Year 8 band: two dances", BR, styled("Thank You", "h1"), "Thank you to Ms Silva, who made the costumes, and to everyone who helped with the lights."]
    out.append({
        "id": "print-preview-printing-and-pdf", "title": "Print Preview, Printing and PDF",
        "summary": "Check your pages before you print them, print only what you need, and share a PDF.",
        "steps": [
            {"type": "learn", "title": "Look before you print",
             "html": "<p>Before you print, look at every page. You may find an empty page, or a heading alone at the bottom.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>Print</strong>. Use the arrows to look at the three pages.</li><li>You need only the last two pages. Type <strong>2-3</strong> in the box for pages.</li><li>Click the green <strong>Print</strong> button.</li></ol>",
             "terms": [term("Print preview"), term("Page range")], "image": img("print-preview"),
             "doc": doc(styled("Sports Day", "t"), "Red team", BR, styled("Morning", "h1"), "Running, long jump and high jump", BR, styled("Afternoon", "h1"), "Football and the big relay race", tools=["print"], page={"number": "bottom center"}),
             "after": "<p>This is a practice page, so nothing was printed. In Word, only pages 2 and 3 would come out of the printer.</p>",
             "word": PRINT, "cheat": [{"code": "Ctrl + P", "say": "Print, with a preview"}, {"code": "2-4", "say": "Prints pages 2, 3 and 4"}]},
            {"type": "quiz", "ask": "Why should you look at the print preview first?",
             "options": ["You can find problems before you use paper", "It saves the document for you", "It checks the spelling", "It makes the printer faster"],
             "answer": 0, "explain": "The preview shows the pages as they will look on paper. If something is wrong, you can go back and fix it."},
            {"type": "learn", "title": "Share a PDF",
             "html": "<p>If you send a Word file, it can look different on another computer, for example when that computer does not have your font.</p><!--term-->"
                     "<ol><li>Click <strong>Save As</strong>.</li><li>Type the name <strong>menu</strong>.</li><li>Under <strong>Save as type</strong>, choose <strong>PDF (*.pdf)</strong>. Then click <strong>Save</strong>.</li></ol>",
             "terms": [term("PDF")], "image": img("word-file-or-pdf"),
             "doc": doc(styled("Picnic Menu", "h1"), "Cheese sandwiches", "Fruit salad", "Lemonade", tools=["pdf"], save={**PRACTICE, "name": "Document1"}),
             "after": "<p>In Word, you would now have a second file: <strong>menu.pdf</strong>. Keep your .docx file too. It is the one to open when you want to change something.</p>",
             "word": PDF, "cheat": [{"code": "Save As > PDF", "say": "Makes a copy that keeps its layout"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "Your document has 6 pages. You type 2-4 for the pages, and 1 copy. How many pages come out of the printer?",
             "options": ["3", "2", "4", "6"],
             "answer": 0, "explain": "2-4 means pages 2, 3 and 4. That is three pages."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["To print, press [[Ctrl]] + [[P]].", "For pages 5 to 8, type [[5-8]].", "To share it, save a [[PDF]]."],
             "extra": ["5+8", "tab"],
             "explain": "For pages that are not next to each other, use commas, such as 1, 4."},
            {"type": "code", "title": "Find the mistake: one lonely line",
             "html": "<p>Open <strong>Print</strong> and look at the preview. This invitation has two pages, but page 2 has only one line on it!</p><p>The margins are too wide. Change them so that everything fits on <strong>one page</strong>. Do not delete any words.</p>",
             "doc": doc(*INVITE, tools=["setup", "print"], page={"margins": "wide"}),
             "hint": "Click Margins, then Normal. Look at the row of small pages: there should be only one.",
             "checks": [P("The invitation fits on one page", "Click Margins, then Normal.", pages=1), P("The paper is still A4, portrait", "Click Size and Orientation to change it back.", size="a4", orient="portrait"), has("lena and paulo, number 14", "The last line is still there", "Click Undo to bring the words back.")],
             "solution": [*show(INVITE), "[Page: Normal margins]"]},
            {"type": "code", "title": "Your turn: a concert programme",
             "html": "<p>The cover of this programme was printed last week. Now you need the other pages.</p><ol><li>Click <strong>Print</strong> and look at all three pages in the preview.</li><li>Print only <strong>pages 2 and 3</strong>, <strong>1 copy</strong>. (This is practice. Nothing is really printed.)</li><li>Save the programme as a <strong>PDF</strong> with the name <strong>concert-programme</strong>, in the folder <strong>School</strong>.</li></ol>",
             "doc": doc(*CONCERT, tools=["print", "pdf"], page={"number": "bottom center"}, save={**PRACTICE, "name": "Document1"}),
             "hint": "Click Print, type 2-3 in the box for pages and click the green Print button. Then click Save As. Type the name, choose PDF under Save as type, choose the folder School and click Save.",
             "checks": [chk("printed", "You printed only pages 2 and 3, 1 copy", "You printed: {got}. Click Print, type 2-3 for the pages and 1 for the copies.", pages=[2, 3], copies=1), chk("pdf", "There is a PDF called concert-programme in School", "Your PDF {got}. Click Save As, and choose PDF under Save as type.", name="concert-programme", folder="School")],
             "solution": [*show(CONCERT), "[Print pages 2-3, 1 copy]", "[Save as PDF concert-programme in School]"]},
        ]})

    # ---------- Lesson 7 ----------
    BAG = ["Good shoes", "Water and a snack", "A warm jacket", "A small bag for your litter"]
    RULES = ["Stay behind the leader.", "Wait for everyone at each gate.", "Walk on the side of the road where you can see the cars coming.", "Tell the leader if you feel ill."]
    bullet = lambda t: {"t": t, "f": "li:bullet"}
    number = lambda t: {"t": t, "f": "li:number"}
    BOOK = [styled("Walking Club Handbook", "t"), "", styled("Welcome", "h1"), "Welcome to the Sunday Walkers! We go for a walk every Sunday, and everyone can come with us.", "We meet at the town hall at 9:30.",
            styled("What to Bring", "h1"), *map(bullet, BAG), styled("Rules", "h1"), *map(number, RULES), styled("Our Walks", "h1"), styled("The Lake", "h2"), "An easy walk on flat ground. It takes two hours.", styled("Windy Hill", "h2"), "A long walk with a great view. It takes four hours."]
    DONE = ["Walking Club Handbook", "[Contents list]", "Welcome", BOOK[3], BOOK[4], "[Page break]", "What to Bring", *BAG, "[Page break]", "Walk Safely", *RULES, "[Page break]", "Our Walks", "The Lake", BOOK[-3], "Windy Hill", BOOK[-1]]
    out.append({
        "id": "section-8-quiz-and-project", "title": "Quiz and Project: Walking Club Handbook",
        "summary": "Check what you know about pages, then turn plain text into a small handbook.",
        "steps": [
            {"type": "learn", "title": "Section 8 in a nutshell",
             "html": "<ul><li>The <strong>Layout</strong> tab sets the page size, orientation and margins.</li><li><kbd>Ctrl</kbd> + <kbd>Enter</kbd> starts a new page.</li><li>A <strong>header</strong> or <strong>footer</strong> is typed once and shows on every page.</li>"
                     "<li><strong>Insert</strong> &gt; <strong>Page Number</strong> numbers the pages for you.</li><li><strong>References</strong> &gt; <strong>Table of Contents</strong> makes a list from your headings. <strong>Update Table</strong> keeps it correct.</li><li>Look at the <strong>print preview</strong> before you print, and share a <strong>PDF</strong>.</li></ul>"},
            {"type": "quiz", "ask": "You are making a wide table with eight columns. Which page gives it the most room?",
             "options": ["A4, landscape", "A4, portrait", "A5, portrait", "A5, landscape"],
             "answer": 0, "explain": "A4 is bigger than A5, and landscape makes the long side go across. So there is the most room for columns."},
            {"type": "quiz", "ask": "Chapter 2 must always start on a new page. What do you do?",
             "options": ["Insert a page break before it", "Press Enter until it moves down", "Make the margins wide", "Put it in the header"],
             "answer": 0, "explain": "A page break keeps chapter 2 at the top of a page, even when chapter 1 gets longer."},
            {"type": "quiz", "ask": "You type the word Draft in the footer of page 1. Where can you see it?",
             "options": ["At the bottom of every page", "Only at the bottom of page 1", "At the top of every page", "Only in the print preview"],
             "answer": 0, "explain": "A footer is the same on all the pages, so Draft shows on each one."},
            {"type": "quiz", "ask": "A contents list changes by itself as soon as you type a new heading.",
             "options": ["True", "False"], "answer": 1, "explain": "False. You have to click Update Table, then Update entire table."},
            {"type": "quiz", "ask": "Your page numbers say 1, 2, 3. Then you add a new page after page 1. What do you do about the numbers?",
             "options": ["Nothing: Word counts again", "Type the new numbers", "Delete the footer", "Start a new document"],
             "answer": 0, "explain": "Page numbers are fields. Word changes them for you when a page is added or deleted."},
            {"type": "quiz", "ask": "Your friend should read your poster but not lose its layout. Which file do you send?",
             "options": ["A PDF", "A text file", "The .docx file only", "A photo of your screen"],
             "answer": 0, "explain": "A PDF keeps its layout, so it looks the same on most devices."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["A [[page break]] starts a new", "page. A [[header]] is at the top", "of every page. [[Update Table]]", "corrects the contents list."],
             "extra": ["margin", "Undo"],
             "explain": "These three tools make a long document easy to use."},
            {"type": "code", "project": True, "title": "Project: Walking Club Handbook",
             "html": "<p>The Sunday Walkers have a new handbook, but it is only plain text on one page. Get it ready to share.</p>"
                     "<ol><li>Set the page to <strong>A4</strong>, <strong>portrait</strong>, with <strong>Normal</strong> margins.</li><li>Change the heading <strong>Rules</strong> to <strong>Walk Safely</strong>.</li><li>Start a new page at <strong>What to Bring</strong>, at <strong>Walk Safely</strong> and at <strong>Our Walks</strong>.</li>"
                     "<li>Type <strong>Sunday Walkers</strong> in the header.</li><li>Put a page number at the <strong>bottom</strong>, in the <strong>center</strong>.</li><li>Insert a contents list on the empty line under the title.</li><li>Save it as a <strong>PDF</strong> called <strong>walking-club-handbook</strong> in the folder <strong>School</strong>.</li></ol>",
             "doc": doc(*BOOK, tools=["style", "setup", "break", "header", "number", "contents", "print", "pdf"], page={"size": "letter", "margins": "wide"}, save={**PRACTICE, "name": "Document1"}),
             "hint": "Work from top to bottom, but leave the contents list and the PDF until the end. If you change a heading or a page after that, click Update Table, choose Update entire table, and save the PDF again.",
             "checks": [P("The page is A4, portrait, with Normal margins", "Use Size, Orientation and Margins.", size="a4", orient="portrait", margins="normal"), new_page("What to Bring"), new_page("Walk Safely", "Change the heading Rules to Walk Safely, and put a page break before it."), new_page("Our Walks"), breaks(3),
                        style_is(10, "Heading 1", "Walk Safely"), P("The header says Sunday Walkers", "Click Header, then Edit Header.", header="Sunday Walkers"), P("The page number is at the bottom, in the center", "Click Page Number, then Bottom of Page, Center.", number="bottom center"),
                        chk("contents", "The contents list is under the title and matches the headings and pages", "Your contents list {got}. Put it on the line under the title. If it is there already, click Update Table, then Update entire table.", after=1), NO_BLANK,
                        chk("pdf", "The finished handbook is saved as a PDF called walking-club-handbook in School", "Your PDF {got}. Click Save As, and choose PDF under Save as type.", name="walking-club-handbook", folder="School")],
             "solution": [*DONE, "[Page: A4, Portrait, Normal margins]", "[Style line 10: Heading 1]", "[Header: Sunday Walkers]", "[Page number: Bottom of Page, Center]", "[Save as PDF walking-club-handbook in School]"]},
            {"type": "learn", "title": "Now try it in Word", "practice": True,
             "html": "<p>Open Word and make the same handbook in the real program. The practice file starts like the page above.</p>"
                     "<ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>On the <strong>Layout</strong> tab, choose <strong>A4</strong>, <strong>Portrait</strong> and <strong>Normal</strong> margins.</li><li>Change <strong>Rules</strong> to <strong>Walk Safely</strong>. Click at the start of each main heading after Welcome, and press <kbd>Ctrl</kbd> + <kbd>Enter</kbd>.</li>"
                     "<li>Click <strong>Insert</strong> &gt; <strong>Header</strong> &gt; <strong>Edit Header</strong> and type <strong>Sunday Walkers</strong>. Then click <strong>Insert</strong> &gt; <strong>Page Number</strong> &gt; <strong>Bottom of Page</strong> &gt; <strong>Plain Number 2</strong>.</li>"
                     "<li>Click the empty line under the title. Click <strong>References</strong> &gt; <strong>Table of Contents</strong> &gt; <strong>Automatic Table 1</strong>.</li><li>Press <kbd>Ctrl</kbd> + <kbd>P</kbd> and look at every page.</li><li>Save the file as <strong>walking-club-handbook</strong>. Then save it again as a <strong>PDF</strong>.</li></ol>"
                     "<p>Then open the model answer to compare. Next, make a short handbook for a club, a team or a pet of your own.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 3, 1, 2, 0, 1, 0, 3, 2, 0, 1, 3, 2, 1, 0, 2, 3, 0, 1]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (WC / "section-8.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for l in data["lessons"] for s in l["steps"]]
    print("wrote section-8.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks,", k, "questions with four options")


if __name__ == "__main__":
    main()
