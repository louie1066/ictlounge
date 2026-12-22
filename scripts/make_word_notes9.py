"""Builds content/word-course/notes-9.json (Word Basic, Section 9 notes). Run: python3 scripts/make_word_notes9.py
Each practice task has a starting page and a finished page; scripts/test_word_tasks.js compares them."""
import json

from make_word_section1 import WC, doc, img
from make_word_section5 import styled
from make_word_section6 import pic
from make_word_section8 import BR, PRACTICE, toc
from make_word_section9 import ACCESS, LIST, PICTURE, PLAN, REM, SPELL, STYLE, T, bullet, number


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain, **page):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": doc(*solution, **({"page": page} if page else {})), "explain": explain}


C = []
ISLAND = ["Seal Island Guide", "Wildlife", "Seals", "Sea Birds", "Boat Times"]
ISLAND_DONE = [styled("Seal Island Guide", "t"), styled("Wildlife", "h1"), styled("Seals", "h2"), styled("Sea Birds", "h2"), styled("Boat Times", "h1")]
C.append({
    "id": "plan-your-guide", "lesson": "plan-your-guide", "title": "Plan your guide",
    "intro": "<p>Ten minutes of planning can save you an hour of typing. Answer three questions on paper:</p><ul><li><strong>Who</strong> will read it?</li><li><strong>What</strong> do they need to know?</li><li>In <strong>what order</strong> do they need it?</li></ul>",
    "terms": terms("Audience", "Outline"),
    "steps": ["Write down your readers, such as visitors, new neighbours or a school group.", "List the questions they may ask.", "Turn the questions into parts. This is your <strong>outline</strong>.", "Put the parts in a good order. Take out any part your readers do not need.", "Next to each part, write the best tool: text, a list, a table or a picture."],
    "word": PLAN, "images": [img("who-will-read-it"), img("outline-to-headings"), img("which-tool-is-best")],
    "example": {"title": "The same place, other readers", "intro": "<p>This outline is for <strong>visitors</strong>. Change it for people who have just <strong>moved</strong> to the town.</p>", "doc": doc(styled("Our Town", "t"), styled("Places to Visit", "h1"), styled("Where to Stay", "h1"), styled("Buses", "h1"), tools=["select", "style"]),
                "explain": ["New neighbours have a home, so they do not need <strong>Where to Stay</strong>. Change it to <strong>Schools</strong>.", "Change <strong>Places to Visit</strong> to <strong>Doctors</strong>.", "<strong>Buses</strong> can stay. Both groups need them."]},
    "mistakes": [{"wrong": "Writing everything you know about the place", "why": "Readers cannot find the facts they need.", "right": "Keep only what your audience needs"},
                 {"wrong": "Starting with the pictures and colours", "why": "You may have to change them all when the text is ready.", "right": "Start with an outline"}],
    "practice": [
        task("Easy", "One part too many", "<p>This is an outline for a guide to a <strong>zoo</strong>. Delete the part that does not help visitors.</p>", doc("The Animals", "Feeding Times", "My Homework", "The Caf\u00e9", tools=["select"]), ["The Animals", "Feeding Times", "The Caf\u00e9"], "<p>Select My Homework and press Delete. If an empty line is left, press Backspace.</p>"),
        task("Medium", "Make the headings", "<p>Give this outline its styles. The first line is the <strong>Title</strong>. <strong>Wildlife</strong> and <strong>Boat Times</strong> are main parts. <strong>Seals</strong> and <strong>Sea Birds</strong> are inside Wildlife.</p>", doc(*ISLAND, tools=["style"]), ISLAND_DONE, "<p>Use Title for the first line, Heading 1 for the two main parts, and Heading 2 for Seals and Sea Birds.</p>")],
    "remember": REM[1]})
RIDE = ["Rent a Bike", "Show your ticket.", "Choose a helmet.", "Test the brakes."]
CAMP = ["Night Walk", "Bring these things:", "A torch", "Warm socks", "Hot tea"]
C.append({
    "id": "build-the-text", "lesson": "build-the-text", "title": "Build the text",
    "intro": "<p>Work in three rounds: <strong>words</strong>, then <strong>styles</strong>, then <strong>lists</strong>. In the first round, do not stop to make things bold or to change the font.</p><p>Write short sentences. Your readers may be outside, with a phone in one hand.</p>",
    "terms": terms("Draft"),
    "steps": ["Type the words of each part. Press <kbd>Enter</kbd> once after each paragraph.", "Give the first line the style <strong>Title</strong>.", "Give each main part <strong>Heading 1</strong>, and each smaller part <strong>Heading 2</strong>.", "Use <strong>Bullets</strong> for things in any order.", "Use <strong>Numbering</strong> for steps."],
    "word": STYLE, "images": [img("draft-to-document")],
    "example": {"title": "From words to a page", "intro": "<p>This draft has all its words. Give it a shape.</p>", "doc": doc("Fishing Trip", "You can bring your own lunch.", "Meet Captain Ines at the harbour.", "Get into the boat one by one.", tools=["select", "style", "list"]),
                "explain": ["Click in <strong>Fishing Trip</strong> and click <strong>Heading 1</strong>.", "Select the last two lines and click <strong>Numbering</strong>. They are steps.", "The line about lunch is normal text, because it is not a step."]},
    "mistakes": [{"wrong": "Making a heading with bold and a big font size", "why": "It looks like a heading, but Word does not know it is one. It will not be in the contents list.", "right": "Use Heading 1 or Heading 2"},
                 {"wrong": "Numbers for things to bring", "why": "Readers think that the order matters.", "right": "Use bullets"}],
    "practice": [
        task("Easy", "Four lines, two tools", "<p>Give <strong>Rent a Bike</strong> the style <strong>Heading 1</strong>. The other lines are steps, so make a <strong>numbered list</strong>.</p>", doc(*RIDE, tools=["select", "style", "list"]), [styled(RIDE[0], "h1"), *map(number, RIDE[1:])], "<p>Click in Rent a Bike and click Heading 1. Then select the three steps and click Numbering.</p>"),
        task("Medium", "Things for a night walk", "<p>Make <strong>Night Walk</strong> a <strong>Heading 1</strong>. Give the three things to bring <strong>bullets</strong>, and add one more: <strong>A whistle</strong>.</p>", doc(*CAMP, tools=["select", "style", "list"]), [styled(CAMP[0], "h1"), CAMP[1], *map(bullet, CAMP[2:]), bullet("A whistle")],
             "<p>Select the three things and click Bullets. Then click at the end of Hot tea, press Enter and type A whistle. The new line gets a bullet too.</p>")],
    "remember": REM[2]})
SHOPS = [styled("The Old Tree", "h1"), "It is 200 years old, and it still has apples.", styled("The Market", "h1"), "It opens on Friday."]
LONG = [styled("Park Guide", "t"), "", styled("The Lake", "h1"), "You can rent a small boat.", styled("The Garden", "h1"), "The roses are best in June."]
C.append({
    "id": "add-a-picture-a-table-and-a-contents-list", "lesson": "add-a-picture-a-table-and-a-contents-list", "title": "Add a picture, a table and a contents list",
    "intro": "<p>Pictures and tables take space, so they push your headings to other pages. That is why the order matters: pictures and tables first, then page breaks and page numbers, and the <strong>contents list last</strong>.</p>",
    "terms": [],
    "steps": ["Insert each picture. Use a corner to resize it, choose <strong>Wrap Text</strong> and write <strong>Alt Text</strong>.", "Insert each table. Check that <strong>Header Row</strong> has a tick.", "Put a page break before each part that needs a new page.", "Insert a page number.", "Insert the contents list under the title.", "After any change, click <strong>Update Table</strong> &gt; <strong>Update entire table</strong>."],
    "word": {**LIST, "note": LIST["note"] + " For a picture: <strong>Insert</strong> &gt; <strong>Pictures</strong>. " + PICTURE["note"]}, "images": [img("a-page-from-a-good-guide"), img("contents-list-last")],
    "example": {"title": "Watch the page numbers", "intro": "<p>See why the list comes last.</p>", "doc": doc(*LONG, tools=["contents", "break"]),
                "explain": ["Click the empty line and click <strong>Table of Contents</strong>. Both parts are on page 1.", "Click at the start of the heading <strong>The Garden</strong> and click <strong>Page Break</strong>. The list still says 1.", "Click <strong>Update Table</strong> and choose <strong>Update entire table</strong>. Now it says 2."]},
    "mistakes": [{"wrong": "Making the contents list first", "why": "It is wrong after every new picture or page break.", "right": "Make it last, or update it at the end"},
                 {"wrong": "A picture as wide as the page for every part", "why": "There is no room for the words, and the guide gets very long.", "right": "Use small pictures with Square"}],
    "practice": [
        task("Easy", "A tree beside the words", "<p>Put the tree on the <strong>right</strong> of the text with <strong>Square</strong>.</p>", doc(SHOPS[0], pic("tree", SHOPS[1], w=3, alt="A tree with red apples"), *SHOPS[2:], tools=["wrap", "size"]), [SHOPS[0], pic("tree", SHOPS[1], w=3, wrap="right", alt="A tree with red apples"), *SHOPS[2:]], "<p>Click the tree. Click Wrap Text and choose Square, picture on the right.</p>"),
        task("Medium", "Number the pages, then make the list", "<p>Start a new page at <strong>The Garden</strong>. Put a page number at the <strong>bottom</strong>, in the <strong>center</strong>. Then insert a contents list on the empty line.</p>", doc(*LONG, tools=["break", "number", "contents"]),
             [LONG[0], *toc((1, "The Lake", 1), (1, "The Garden", 2)), *LONG[2:4], BR, *LONG[4:]], "<p>Click at the start of The Garden and click Page Break. Click Page Number, then Bottom of Page, Center. Click the empty line and click Table of Contents. It comes last, so its page numbers are correct.</p>", number="bottom center")],
    "remember": REM[3]})
TOUR = ["Our town tour starts at three.", "Bring you camera.", "We walk past the castle an the river."]
C.append({
    "id": "check-and-share", "lesson": "check-and-share", "title": "Check and share",
    "intro": "<p>Take a short break before you check. After a break, you see mistakes more easily.</p><p>Use the checklist in the second diagram. Check one thing at a time: first all the words, then all the headings, and so on.</p>",
    "terms": terms("Proofread", "Checklist", "Accessibility Checker"),
    "steps": ["Press <kbd>F7</kbd> to check the spelling.", "Read every line slowly. Check names, times and prices too.", "Click <strong>Review</strong> &gt; <strong>Check Accessibility</strong>.", "Update the contents list.", "Look at every page in the print preview.", "Save the .docx file. Then save a <strong>PDF</strong> to share."],
    "word": {**SPELL, "note": SPELL["note"] + " For the Accessibility Checker: <strong>Review</strong> &gt; <strong>Check Accessibility</strong>. " + ACCESS["note"]}, "images": [img("the-checker-and-you"), img("check-before-you-share")],
    "example": {"title": "A last look", "intro": "<p>This page has three small problems. Can you find them?</p>", "doc": doc(styled("Opening Times", "h1"), "The musuem opens at ten.", "", "We hope to sea you soon!", tools=["select"], spell={"musuem": ["museum", "museums"]}),
                "explain": ["<strong>musuem</strong> has a red line. Click it and choose <strong>museum</strong>.", "There is an empty line. Click it and press <kbd>Backspace</kbd>.", "<strong>sea</strong> should be <strong>see</strong>. It has no red line, so only a reader can find it."]},
    "mistakes": [{"wrong": "Sending the PDF first and checking later", "why": "Your readers get the version with the mistakes.", "right": "Check first, and make the PDF last"},
                 {"wrong": "Clicking the first suggestion every time", "why": "The checker can suggest the wrong word.", "right": "Read the sentence, then choose"}],
    "practice": [
        task("Easy", "Real words, wrong place", "<p>There are no red lines here, but there are two wrong words. Correct them.</p>", doc(*TOUR, tools=["select"]), [TOUR[0], "Bring your camera.", "We walk past the castle and the river."], "<p>you should be your, and an should be and. Both mistakes are real words, so the checker can miss them.</p>"),
        task("Medium", "Update, then share", "<p>The heading <strong>Museum</strong> has a new name. Change it to <strong>Science Museum</strong> and update the contents list. Then try <strong>Save As</strong> with the type PDF.</p>", doc(styled("City Trip", "t"), *toc((1, "Museum", 1), (1, "Lunch", 2)), styled("Museum", "h1"), "We go in at ten.", BR, styled("Lunch", "h1"), "We eat in the park.", tools=["contents", "pdf"], save={**PRACTICE, "name": "Document1"}),
             [styled("City Trip", "t"), *toc((1, "Science Museum", 1), (1, "Lunch", 2)), styled("Science Museum", "h1"), "We go in at ten.", BR, styled("Lunch", "h1"), "We eat in the park."], "<p>Change the heading itself, not the word in the list. Then click Update Table and choose Update entire table. Make the PDF after that.</p>")],
    "remember": REM[4]})

(WC / "notes-9.json").write_text(json.dumps({
    "title": "Section 9 Notes: Final Project: Local Area Guide",
    "summary": "Detailed notes for the Word Basic final project: plan a guide for your readers, write a draft, add styles, lists, a picture, a table and a contents list, check your work and share it as a PDF, with diagrams, pages to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-9.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
