"""Builds content/word-course/notes-8.json (Word Basic, Section 8 notes). Run: python3 scripts/make_word_notes8.py
Each practice task has a starting page and a finished page; scripts/test_word_tasks.js compares them."""
import json

from make_word_section1 import WC, doc, img
from make_word_section5 import styled
from make_word_section8 import BR, BREAK, FIRST, HEADER, MARGINS, MARKS, NUMBER, PDF, PRACTICE, PRINT, REM, REMOVE, SETUP, T, TOC, UPDATE, toc


def terms(*words):
    return [{"term": w.replace("&amp;", "&"), "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain, **page):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": doc(*solution, **({"page": page} if page else {})), "explain": explain}


C = []
SIGN = [styled("Quiet Room", "t"), "Please do not talk here.", "You can talk in the garden."]
C.append({
    "id": "page-size-orientation-and-margins", "lesson": "page-size-orientation-and-margins", "title": "Page size, orientation and margins",
    "intro": "<p>Set up the page <strong>before</strong> you type. If you change it later, all your lines and pages move.</p><ul><li><strong>A4</strong> is the usual paper in most countries. In the USA and Canada it is <strong>Letter</strong>.</li><li>Use <strong>portrait</strong> for letters, stories and reports.</li><li>Use <strong>landscape</strong> for wide tables and signs.</li></ul>",
    "terms": terms("Page size", "Portrait", "Landscape", "Margin"),
    "steps": ["Click the <strong>Layout</strong> tab.", "Click <strong>Size</strong> and choose the paper that is in your printer.", "Click <strong>Orientation</strong> and choose Portrait or Landscape.", "Click <strong>Margins</strong> and choose Normal, Narrow, Moderate or Wide."],
    "word": {"path": "Layout > Size, Orientation or Margins", "note": MARGINS["note"]}, "images": [img("page-size-and-orientation"), img("margins-around-the-text")],
    "example": {"title": "A sign for a door", "intro": "<p>Turn this page into a wide sign.</p>", "doc": doc(*SIGN, tools=["setup"]),
                "explain": ["Click <strong>Orientation</strong> and choose <strong>Landscape</strong>.", "Click <strong>Margins</strong> and choose <strong>Narrow</strong>.", "Look at the small picture above the page. It shows the true shape of the paper."]},
    "mistakes": [{"wrong": "Making text smaller so that a wide table fits", "why": "Small text is hard to read, and the page still has a lot of empty space below the table.", "right": "Turn the page to landscape"},
                 {"wrong": "Making the margins nearly zero to save paper", "why": "Many printers cannot print close to the edge, so some of your text may be missing.", "right": "Choose Narrow, and look at the preview"}],
    "practice": [
        task("Easy", "Turn the sign", "<p>Change this page to <strong>landscape</strong>.</p>", doc(*SIGN, tools=["setup"]), SIGN, "<p>Click Orientation, then Landscape.</p>", orient="landscape"),
        task("Medium", "A small booklet", "<p>This page will be part of a small booklet. Choose the size <strong>A5</strong> and <strong>Narrow</strong> margins.</p>", doc(styled("Songs for the Bus", "h1"), "Page one of our song book.", tools=["setup"]), [styled("Songs for the Bus", "h1"), "Page one of our song book."],
             "<p>Click Size, then A5. Next, click Margins, then Narrow.</p>", size="a5", margins="narrow")],
    "remember": REM[1]})
HOUSE = [styled("The Kitchen", "h1"), "Turn off the oven after use.", styled("The Garden", "h1"), "Water the roses in the evening."]
C.append({
    "id": "page-breaks", "lesson": "page-breaks", "title": "Page breaks",
    "intro": "<p>Word starts a new page by itself when a page is full. When you want a new page <strong>earlier</strong>, use a page break.</p><p>Do not press <kbd>Enter</kbd> again and again. The empty lines move when the text above them changes.</p>",
    "terms": terms("Page break", "Automatic page break"),
    "steps": ["Click at the start of the line that should go to the new page.", "Click <strong>Insert</strong> &gt; <strong>Page Break</strong>, or press <kbd>Ctrl</kbd> + <kbd>Enter</kbd>.", "To see your page breaks, click <strong>\u00b6</strong> on the Home tab.", "To take one away, select it and press <kbd>Delete</kbd>."],
    "word": {**BREAK, "note": BREAK["note"] + " " + MARKS["note"]}, "images": [img("page-break-or-enter"), img("two-kinds-of-page-break")],
    "example": {"title": "One page for each place", "intro": "<p>Lena is going away. Give the kitchen and the garden a page each.</p>", "doc": doc(*HOUSE, tools=["break"]),
                "explain": ["Click at the start of <strong>The Garden</strong>.", "Click <strong>Page Break</strong>. The garden is on page 2.", "Click <strong>\u00b6</strong> to see the page break. Click it again to hide the marks."]},
    "mistakes": [{"wrong": "Pressing Enter until the text is on the next page", "why": "If you add one line above, everything below it moves down.", "right": "Press Ctrl + Enter once"},
                 {"wrong": "Clicking at the end of the heading first", "why": "Then the heading stays on the old page, and only its text goes to the new one.", "right": "Click at the start of the heading"}],
    "practice": [
        task("Easy", "A new page", "<p>Start a new page at <strong>The Garden</strong>.</p>", doc(*HOUSE, tools=["break"]), [*HOUSE[:2], BR, *HOUSE[2:]], "<p>Click at the start of The Garden. Then click Page Break.</p>"),
        task("Medium", "One page break too many", "<p>There are two page breaks here. Take away the one that splits <strong>The Garden</strong> from its text.</p>", doc(*HOUSE[:2], BR, HOUSE[2], BR, HOUSE[3], tools=["break"]), [*HOUSE[:2], BR, *HOUSE[2:]],
             "<p>Click at the start of \u201cWater the roses\u201d and press Backspace. You can also click \u00b6, select the page break and press Delete.</p>")],
    "remember": REM[2]})
SEA = [styled("Crabs", "h1"), "Crabs have ten legs.", BR, styled("Starfish", "h1"), "Most starfish have five arms."]
C.append({
    "id": "headers-and-footers", "lesson": "headers-and-footers", "title": "Headers and footers",
    "intro": "<p>A <strong>header</strong> is at the top of every page and a <strong>footer</strong> is at the bottom. Use them for things that every page needs, such as the title, your name or the date.</p>",
    "terms": terms("Header", "Footer", "Header &amp; Footer tab"),
    "steps": ["Click <strong>Insert</strong> &gt; <strong>Header</strong> &gt; <strong>Edit Header</strong>. For the bottom, choose <strong>Footer</strong>.", "Type your text. The main text is grey while you do it.", "Click <strong>Close Header and Footer</strong>, or press <kbd>Esc</kbd>.", "To change it later, double-click the top or bottom of any page."],
    "word": {**HEADER, "note": HEADER["note"] + " " + REMOVE["note"]}, "images": [img("header-and-footer"), img("one-header-every-page")],
    "example": {"title": "A small book about the sea", "intro": "<p>Put the title of the book on both pages.</p>", "doc": doc(*SEA, tools=["header"]),
                "explain": ["Click <strong>Header</strong> &gt; <strong>Edit Header</strong> and type <strong>By the Sea</strong>.", "Click <strong>Go to Footer</strong> and type your name.", "Press <kbd>Esc</kbd>. Both pages have the title and your name."]},
    "mistakes": [{"wrong": "Typing the title as normal text at the top of each page", "why": "It moves as soon as you add a line above it.", "right": "Type it once in the header"},
                 {"wrong": "A header with a lot of text", "why": "It is on every page, so it takes space and nobody reads it after page 1.", "right": "Use a few words only"}],
    "practice": [
        task("Easy", "The title on top", "<p>Type <strong>By the Sea</strong> in the header.</p>", doc(*SEA, tools=["header"]), SEA, "<p>Click Header, then Edit Header, and type the title. Press Esc.</p>", header="By the Sea"),
        task("Medium", "A name on the right", "<p>The header has a spelling mistake. Correct it to <strong>By the Sea</strong>. Then type <strong>Omar</strong> in the footer, on the <strong>right</strong>.</p>", doc(*SEA, tools=["header"], page={"header": "By the See"}), SEA,
             "<p>Double-click the header and correct it. Click Go to Footer, type Omar and click the Align Right button in the same row.</p>", header="By the Sea", footer="Omar", footer_align="right")],
    "remember": REM[3]})
MOON = [styled("New Moon", "h1"), "We cannot see it.", BR, styled("Half Moon", "h1"), "We see half of the bright side.", BR, styled("Full Moon", "h1"), "The whole side that we see is bright."]
C.append({
    "id": "page-numbers", "lesson": "page-numbers", "title": "Page numbers",
    "intro": "<p>A page number is a <strong>field</strong>: Word fills it in. So page 1 shows 1, page 2 shows 2, and the numbers are still correct when you add a page.</p>",
    "terms": terms("Page number", "Field"),
    "steps": ["Click <strong>Insert</strong> &gt; <strong>Page Number</strong>.", "Choose <strong>Top of Page</strong> or <strong>Bottom of Page</strong>.", "Choose where it goes: on the left, in the center or on the right.", "Press <kbd>Esc</kbd> to go back to your text."],
    "word": {**NUMBER, "note": NUMBER["note"] + " For no number on the title page, tick <strong>Different First Page</strong> on the Header &amp; Footer tab. Our practice page does not have it."}, "images": [img("a-page-number-is-a-field"), img("page-numbers-count-again")],
    "example": {"title": "Three pages about the moon", "intro": "<p>Number these pages.</p>", "doc": doc(*MOON, tools=["number", "break"]),
                "explain": ["Click <strong>Page Number</strong> and choose <strong>Bottom of Page, Right</strong>.", "Scroll down to see 1, 2 and 3.", "Click at the start of <strong>Half Moon</strong> and press <kbd>Backspace</kbd>. Now there are two pages, and the numbers are 1 and 2."]},
    "mistakes": [{"wrong": "Typing 1 in the footer", "why": "The footer is the same on all pages, so every page says 1.", "right": "Insert > Page Number"},
                 {"wrong": "Typing a number at the end of each page", "why": "All your numbers are wrong as soon as you add or delete a page.", "right": "Let Word count"}],
    "practice": [
        task("Easy", "Number the pages", "<p>Put a page number at the <strong>bottom</strong> of the page, in the <strong>center</strong>.</p>", doc(*MOON, tools=["number"]), MOON, "<p>Click Page Number, then Bottom of Page, Center.</p>", number="bottom center"),
        task("Medium", "To the top", "<p>The page number is at the bottom. Move it to the <strong>top</strong>, on the <strong>right</strong>, and type <strong>The Moon</strong> in the footer.</p>", doc(*MOON, tools=["header", "number"], page={"number": "bottom center"}), MOON,
             "<p>Click Page Number and choose Top of Page, Right. Then click Footer, Edit Footer, and type The Moon.</p>", number="top right", footer="The Moon")],
    "remember": REM[4]})
PARK = [styled("Our Park", "t"), "", styled("Playground", "h1"), "It has swings and a long slide.", BR, styled("Lake", "h1"), "You can rent a small boat."]
OLD = [*toc((1, "Playground", 1), (1, "Lake", 2)), *PARK[2:], styled("Café", "h1"), "It sells soup and cake."]
NEW = [*toc((1, "Playground", 1), (1, "Lake", 2), (1, "Café", 2)), *OLD[3:]]
MOVED = [*toc((1, "Playground", 1), (1, "Lake", 1)), *PARK[2:]]
C.append({
    "id": "an-automatic-contents-list", "lesson": "an-automatic-contents-list", "title": "An automatic contents list",
    "intro": "<p>Word can read your <strong>headings</strong> and make a contents list with page numbers. In Word it is called a <strong>Table of Contents</strong>.</p><p>The list is a kind of photo of your headings. If you change the document, you have to take a new photo: click <strong>Update Table</strong>.</p>",
    "terms": terms("Contents list", "References tab", "Update Table"),
    "steps": ["Give every part a heading style: <strong>Heading 1</strong> or <strong>Heading 2</strong>.", "Click where the list should go, such as the empty line under the title.", "Click <strong>References</strong> &gt; <strong>Table of Contents</strong> and choose an automatic one.", "After any change, click <strong>Update Table</strong> &gt; <strong>Update entire table</strong> &gt; <strong>OK</strong>."],
    "word": {**TOC, "note": TOC["note"] + " " + UPDATE["note"]}, "images": [img("contents-list-from-headings"), img("update-the-contents-list")],
    "example": {"title": "A guide to the park", "intro": "<p>Make a contents list and keep it correct.</p>", "doc": doc(*PARK, tools=["contents", "style"]),
                "explain": ["Click the empty line under the title. Click <strong>Table of Contents</strong>.", "Change <strong>Lake</strong> to <strong>Boat Lake</strong>. The list still says Lake.", "Click <strong>Update Table</strong>, choose <strong>Update entire table</strong> and click <strong>OK</strong>."]},
    "mistakes": [{"wrong": "Typing the list by hand", "why": "It takes a long time, and the page numbers are soon wrong.", "right": "References > Table of Contents"},
                 {"wrong": "Correcting a word in the list itself", "why": "The next update brings the old word back.", "right": "Correct the heading, then update the table"}],
    "practice": [
        task("Easy", "Something is missing", "<p>The part <strong>Café</strong> is new, and it is not in the list. Update the list.</p>", doc(*OLD, tools=["contents"]), NEW, "<p>Click Update Table. Choose Update entire table and click OK. Update page numbers only would not add a new heading.</p>"),
        task("Medium", "The wrong page", "<p>Lake is on page 2 now, but the list says page 1. The words are right. Correct only the <strong>page numbers</strong>.</p>", doc(*MOVED, tools=["contents"]), [*toc((1, "Playground", 1), (1, "Lake", 2)), *PARK[2:]], "<p>Click Update Table. Update page numbers only is chosen already, so click OK.</p>")],
    "remember": REM[5]})
CLUB = [styled("Film Evening", "h1"), "We start at 6:00.", BR, styled("Snacks", "h1"), "Popcorn and juice", BR, styled("Getting Home", "h1"), "The last bus is at 9:15."]
SMALL = {"margins": [2.54, 2.54, 7, 7]}
C.append({
    "id": "print-preview-printing-and-pdf", "lesson": "print-preview-printing-and-pdf", "title": "Print preview, printing and PDF",
    "intro": "<p>Look at every page in the <strong>print preview</strong> before you print. Look for:</p><ul><li>an empty page</li><li>one lonely line on the last page</li><li>a wide table that does not fit</li></ul><p>To share a document that nobody needs to change, save it as a <strong>PDF</strong>.</p>",
    "terms": terms("Print preview", "Page range", "PDF"),
    "steps": ["Press <kbd>Ctrl</kbd> + <kbd>P</kbd>, or click <strong>File</strong> &gt; <strong>Print</strong>.", "Look at each page with the arrows.", "For only some pages, type them in the <strong>Pages</strong> box, such as <strong>2-4</strong>.", "Choose the number of copies and click <strong>Print</strong>.", "For a PDF, click <strong>File</strong> &gt; <strong>Save As</strong> and choose <strong>PDF</strong> in the list of file types."],
    "word": {**PRINT, "note": PRINT["note"] + " For a PDF: <strong>File</strong> &gt; <strong>Save As</strong>. " + PDF["note"]}, "images": [img("print-preview"), img("word-file-or-pdf")],
    "example": {"title": "Print one page", "intro": "<p>You need two copies of the page about snacks. This is practice, so nothing is really printed.</p>", "doc": doc(*CLUB, tools=["print", "pdf"], page={"number": "bottom center"}, save={**PRACTICE, "name": "Document1"}),
                "explain": ["Click <strong>Print</strong> and find Snacks with the arrows. It is page 2.", "Type <strong>2</strong> for the copies and <strong>2</strong> for the pages. Then click the green <strong>Print</strong> button.", "Click <strong>Save As</strong>, choose <strong>PDF</strong> and click <strong>Save</strong>."]},
    "mistakes": [{"wrong": "Printing 30 pages when you need only one", "why": "It wastes paper and ink.", "right": "Type the page number in the Pages box"},
                 {"wrong": "Deleting the .docx file after you make a PDF", "why": "A PDF is made for reading. It is much harder to change.", "right": "Keep both files"}],
    "practice": [
        task("Easy", "Less empty space", "<p>These lines are very short, because the margins are huge. Change the margins to <strong>Normal</strong>.</p>", doc(styled("Lost: a Grey Scarf", "h1"), "I lost it on Tuesday, on the bus or near the library. It is long and soft, and it has a small red star on one end.", tools=["setup", "print"], page=SMALL),
             [styled("Lost: a Grey Scarf", "h1"), "I lost it on Tuesday, on the bus or near the library. It is long and soft, and it has a small red star on one end."], "<p>Click Margins, then Normal. Click Print to see the new page.</p>", margins="normal"),
        task("Medium", "Two pages, not three", "<p>Snacks and Getting Home are short. Put them together on page 2, so that you print only <strong>two pages</strong>.</p>", doc(*CLUB, tools=["break", "print"]), [*CLUB[:5], *CLUB[6:]], "<p>Click at the start of Getting Home and press Backspace. The page break goes. Then click Print to check: there are 2 pages.</p>")],
    "remember": REM[6]})

(WC / "notes-8.json").write_text(json.dumps({
    "title": "Section 8 Notes: Pages and Printing",
    "summary": "Detailed notes for Word Basic Section 8: set the page size, orientation and margins, add page breaks, headers, footers and page numbers, make an automatic contents list, check the print preview, print and save as PDF, with diagrams, pages to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-8.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
