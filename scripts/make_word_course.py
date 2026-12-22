"""Builds content/word-course/course.json (Word Basic: titles, how it works, the nine sections). Run: python3 scripts/make_word_course.py
A section is "Coming soon" until its number is in BUILT; then it gets its lessons file, notes, practice files and picture.
Plan: claude/word-course-plan.md in the project."""
import json
from pathlib import Path

from make_word_diagrams import ALT

WC = Path(__file__).resolve().parent.parent / "content" / "word-course"
BUILT = {1: "section-1-meet-word", 2: "section-2-selecting-and-editing", 3: "section-3-making-text-look-good", 4: "section-4-paragraphs-and-lists", 5: "section-5-styles", 6: "section-6-pictures", 7: "section-7-tables", 8: "section-8-pages-and-printing", 9: "section-9-local-area-guide"}   # section number -> its picture
SECTIONS = [
    ("Meet Word", "Find out what a word processor does, find your way around the Word window, type, move the cursor, fix mistakes, undo and save."),
    ("Selecting and Editing", "Select words and paragraphs, cut, copy and paste, find and replace, and check your spelling."),
    ("Making Text Look Good", "Bold, italic, fonts, sizes, colours and highlight, and how to keep text easy to read."),
    ("Paragraphs and Lists", "Align text, set the space between lines and paragraphs, and make bulleted and numbered lists."),
    ("Styles", "Use Title and Heading styles, change every heading at once, and find your way with the Navigation pane."),
    ("Pictures", "Insert, resize, crop and place pictures, and write alt text and captions."),
    ("Tables", "Make tables, add and delete rows and columns, and make them easy to read."),
    ("Pages and Printing", "Set the paper and margins, add page breaks, headers, page numbers and a contents list, then print or save as PDF."),
    ("Final Project: Local Area Guide", "Plan and build a guide to your area with headings, a picture, a table and a contents list, then print your certificate."),
]

course = {
    "title": "Word Basic: Word Processing for Beginners",
    "page_title": "Learn Word: Free Word Processing Course for Beginners",
    "intro": "New to Word? Start here. You type on a page like Word's right here in your browser, with instant checks, and each section ends with a "
             "practice file to try in Microsoft Word. Start with typing, fixing mistakes and saving, then learn to edit, format, make lists, add pictures "
             "and tables, and finish by making a guide to your local area.",
    "description": "A free beginner Microsoft Word course for ages 12 and up and adults. Type on a practice page with instant checks, then try each "
                   "section in Word with a practice file and model answer.",
    "level": "Beginner",
    "teaches": "Microsoft Word: typing and editing, saving, formatting text, paragraphs and lists, styles, pictures, tables, page layout and printing",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Word are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft.",
    "before": "No experience needed. The lessons use Microsoft 365 Word for Windows, with notes where a Mac is different. You can do every lesson on this page, even without Word.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have a small page to try: click it and type.",
        "<strong>Check:</strong> answer quick quiz questions, predict what will happen and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you a page to work on, with buttons like Word's. <strong>Submit</strong> checks your page and tells you what to fix. Capital letters and extra spaces do not matter unless the task says so.",
        "<strong>In Word:</strong> blue <strong>In Word</strong> boxes show where to click on the ribbon and which keys to press. Each section has a practice file and a model answer to try in Word itself.",
        "<strong>Save:</strong> your progress and your pages are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset page</strong> brings back the starting page.",
    ],
    # The gold button at the end of the last lesson, and a second course to try
    "next_course": {"href": "../excel-course/index.html", "label": "Next: Excel Basic", "also": {"href": "../html-course/index.html", "label": "Or go to HTML Basic"}},
    "sections": [],
}
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if n in BUILT:
        sec.update({"picture": {"src": f"word-course/{BUILT[n]}.svg", "width": 480, "height": 340, "alt": ALT[BUILT[n]]},
                    "file": f"section-{n}.json", "notes": f"notes-{n}.json",
                    "practice": {"file": f"word-course/section-{n}-practice.docx", "answer": f"word-course/section-{n}-model-answer.docx"}})
    course["sections"].append(sec)
(WC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json,", len(BUILT), "of", len(SECTIONS), "sections built")
