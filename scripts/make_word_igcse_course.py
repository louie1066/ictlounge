"""Builds content/word-igcse/course.json (Word for IGCSE ICT: course page text, "Before you start", the self-check quiz and the eight sections).
Run: python3 scripts/make_word_igcse_course.py
A section is "Coming soon" until its number is in BUILT; then it gets its lessons file, picture, notes and practice files (not when it is in HALF). The right answer of a question is
listed first (generate.py places it). Plan: claude/word-igcse-course-plan.md in the project."""
import json
from pathlib import Path

from make_word_igcse_diagrams import ALT

WC = Path(__file__).resolve().parent.parent / "content" / "word-igcse"
B = "../word-course/"
BUILT = {1: "section-1-set-up-the-document", 2: "section-2-house-styles", 3: "section-3-columns-and-breaks", 4: "section-4-paragraphs-tabs-and-lists", 5: "section-5-tables-the-exam-way", 6: "section-6-images-and-other-objects", 7: "section-7-links-and-proofing", 8: "section-8-practice-papers"}   # section number -> its picture
HALF = set()   # sections with lessons but no notes page and practice files yet
PRACTICE = {   # section number -> (practice file, files to import, text)
    1: ("cave.rtf", [], "It is the source file of the exam task in this section, before any change."),
    2: ("section-2-practice.docx", [], "It is the document of the exam task in this section, before any change."),
    3: ("section-3-practice.docx", [], "It is the newsletter of the exam task in this section, before any change."),
    4: ("section-4-practice.docx", [], "It is the leaflet of the exam task in this section, before any change."),
    5: ("section-5-practice.docx", ["kites.csv"], "It is the notice of the exam task in this section, before any change. The .csv file has the data for the table."),
    6: ("section-6-practice.docx", ["balloon.png"], "It is the page of the exam task in this section, before any change. The picture is in its own file."),
    7: ("section-7-practice.docx", [], "It is the guide of the exam task in this section, before any change."),
    8: ("lantern.rtf", ["stalls.csv", "lantern.png", "snails.docx", "snail.png", "section-8-model-answer-2.docx"], "It is the source file of practice paper 1. The files stalls.csv and lantern.png belong to it. For practice paper 2, use snails.docx and snail.png. The last file is the model answer of paper 2."),
}
SECTIONS = [
    ("Set Up the Document", "Open the source file, save it as the right type, and add automatic headers, footers and page numbers."),
    ("House Styles", "Create, change and apply styles that match a style table exactly."),
    ("Columns and Breaks", "Split a page into columns, turn one page to landscape, and set exact margins and gutters."),
    ("Paragraphs, Tabs and Lists", "Set exact spacing, indents and tab stops, and make lists the way the exam asks."),
    ("Tables the Exam Way", "Bring in a table from a file, sort it, format it, and make it fit its column."),
    ("Images and Other Objects", "Size, rotate, flip, wrap and line up pictures, and add shapes, text boxes and charts."),
    ("Links and Proofing", "Add bookmarks and links, keep text together, and find every mistake before you hand it in."),
    ("Practice Papers", "Do two full exam-style tasks against the clock, and print your certificate."),
]
course = {
    "title": "Word for IGCSE ICT: Documents the Exam Way",
    "page_title": "Word for IGCSE ICT: Free Document Production Course",
    "intro": "Ready to go further with Word? This course builds on Word Basic and gets you ready for the document task in the IGCSE ICT exam. You work on real-looking pages right here, with instant checks, and "
             "each section ends with an exam-style task, an exam tip and practice files to try in Microsoft Word.",
    "description": "A free Word course for IGCSE ICT students and anyone who knows the basics. Learn house styles, sections, columns, tables and automatic footers, with exam-style tasks and practice files.",
    "level": "IGCSE ICT",
    "teaches": "Microsoft Word for the IGCSE ICT document production task: file types, headers and footers with fields, house styles, section breaks and columns, margins and gutter, tab stops, indents and lists, tables from a .csv file, images and text wrap, bookmarks and hyperlinks, widows and orphans, and proofreading",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Word are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft or by any exam board.",
    "before": "Best after <a href=\"../word-course/index.html\">Word Basic</a>. The lessons use Microsoft 365 Word for Windows, with notes where a Mac is different. You can do every lesson on this page, even without Word. "
              "The course goes with <a href=\"../igcse-ict/document-production.html\">Unit 17 Document Production</a>. See <a href=\"#before-you-start\">Before you start</a> to check you are ready.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have a page to try.",
        "<strong>Check:</strong> answer quick quiz questions, predict what will happen and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you a page to work on, with buttons like Word's. <strong>Submit</strong> checks your page and tells you what to fix. Names of files and styles must be exact, with their capital letters.",
        "<strong>Exam tips:</strong> amber <strong>Exam tip</strong> boxes show what earns marks. Blue <strong>In Word</strong> boxes show where to click in the real program.",
        "<strong>Save:</strong> your progress and your pages are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset page</strong> brings back the starting page.",
    ],
    "should_know": {
        "intro": "This course takes the Word Basic skills for granted. You should be able to:",
        "items": [
            {"text": "select text, copy and paste, and use Find and Replace;", "link": "Word Basic, Section 2", "href": B + "index.html#section-2"},
            {"text": "change the font, size, bold, italic and underline;", "link": "Word Basic, Section 3", "href": B + "index.html#section-3"},
            {"text": "align text and make bulleted and numbered lists;", "link": "Word Basic, Section 4", "href": B + "index.html#section-4"},
            {"text": "insert a picture and a table, and set the page size and margins.", "link": "Word Basic, Sections 6 to 8", "href": B + "index.html#section-6"},
        ],
    },
    "selfcheck": {
        "intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the Word Basic lesson that teaches it.",
        "questions": [],
    },
    "booklets": {
        "intro": "Our step by step booklets have more tasks in the style of the exam, for the same skills in Microsoft Word.",
        "items": [
            {"unit": "document-production", "text": "<strong>Unit 17, Document Production:</strong> page layout, styles, lists and tables."},
            {"unit": "images", "text": "<strong>Unit 12, Images:</strong> place, resize, crop, rotate and flip pictures."},
            {"unit": "proofing", "text": "<strong>Unit 15, Proofing:</strong> spelling, layout checks and corrections."},
        ],
    },
    "sections": [],
}
WB = json.loads((WC.parent / "word-course" / "course.json").read_text(encoding="utf-8"))
LESSONS = {x["id"]: x["title"] for s in WB["sections"] for x in json.loads((WC.parent / "word-course" / s["file"]).read_text(encoding="utf-8"))["lessons"]}
for ask, options, skill in [
    ("What does Replace All do?", ["Changes every match in the document", "Changes only the first match", "Deletes the whole document", "Copies the text to a new page"], "find-and-replace"),
    ("In H\u2082O, what is the small 2 called?", ["A subscript", "A superscript", "A footnote", "A heading"], "case-superscript-and-subscript"),
    ("What is the best way to leave a gap after a paragraph?", ["Set the space after it", "Press Enter twice", "Type a row of spaces", "Use a bigger font"], "space-before-and-after"),
    ("What does Justify do?", ["Makes both sides of the text straight", "Puts the text in the center", "Makes all the text bold", "Moves the text to the next page"], "align-text"),
    ("You change the style Heading 1. What happens?", ["All text with that style changes", "Only the first heading changes", "The headings are deleted", "The page turns to landscape"], "change-a-style"),
    ("Which part of a picture do you drag so that it does not look stretched?", ["A corner", "The left side", "The top side", "The middle"], "resize-a-picture"),
    ("Which key moves you to the next cell of a table?", ["Tab", "Enter", "Backspace", "Esc"], "insert-a-table"),
    ("Text at the bottom of every page is called ...", ["a footer", "a header", "a caption", "a margin"], "headers-and-footers"),
]:
    if skill not in LESSONS:
        raise SystemExit(f"{skill} is not a Word Basic lesson: " + ", ".join(LESSONS))
    course["selfcheck"]["questions"].append({"ask": ask, "options": options, "skill": LESSONS[skill], "href": f"{B}{skill}.html"})
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if n in BUILT:
        sec.update({"picture": {"src": f"word-igcse/{BUILT[n]}.svg", "width": 480, "height": 340, "alt": ALT[BUILT[n]]}, "file": f"section-{n}.json"})
        if n not in HALF:
            name, data, text = PRACTICE[n]
            sec.update({"notes": f"notes-{n}.json", "practice": {"file": f"word-igcse/{name}", "answer": f"word-igcse/section-{n}-model-answer.docx", "text": text, **({"data": [f"word-igcse/{x}" for x in data]} if data else {})}})
    course["sections"].append(sec)
WC.mkdir(parents=True, exist_ok=True)
(WC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json,", len(BUILT), "of", len(SECTIONS), "sections built")
