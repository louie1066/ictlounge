"""Builds content/word-advanced/course.json (Word for A-Level IT: course page text, "Before you start", the self-check quiz and the nine sections).
Run: python3 scripts/make_word_advanced_course.py
A section is "Coming soon" until its number is in BUILT. The right answer of a question is listed first (generate.py places it). Plan: claude/word-advanced-course-plan.md in the project."""
import json
from pathlib import Path

from make_word_advanced_diagrams import ALT

WC = Path(__file__).resolve().parent.parent / "content" / "word-advanced"
B, I = "../word-course/", "../word-igcse/"
BUILT = {1: "section-1-your-first-mail-merge", 2: "section-2-fields-that-look-right", 3: "section-3-choose-who-gets-a-letter", 4: "section-4-text-that-changes", 5: "section-5-sums-labels-and-lists",
         6: "section-6-long-documents", 7: "section-7-work-together", 8: "section-8-templates-and-forms", 9: "section-9-practice-papers"}   # section number -> its picture
PRACTICE = {   # section number -> (practice file, other files, text)
    1: ("stars-letter.docx", ["stargazers.xlsx", "section-1-finished-letters.docx"], "It is the letter of the exam task in this section, without fields. The list is stargazers.xlsx. The model answer is the letter with its fields; the other .docx file has the finished letters."),
    2: ("archers-letter.docx", ["archers.xlsx", "section-2-finished-letters.docx"], "It is the letter of the exam task in this section, without fields. The list is archers.xlsx. The model answer is the letter with its fields; the other .docx file has the finished letters."),
    3: ("birds-letter.docx", ["volunteers.xlsx", "section-3-finished-letters.docx"], "It is the letter of the exam task in this section, without fields. The list is volunteers.xlsx. The model answer is the letter with its fields; the other .docx file has the finished letters."),
    4: ("shoes-letter.docx", ["repairs.xlsx", "section-4-finished-letters.docx"], "It is the letter of the exam task in this section, without fields. The list is repairs.xlsx. The model answer is the letter with its fields; the other .docx file has the finished letters."),
    5: ("swappers.xlsx", ["section-5-list-model-answer.docx", "section-5-finished-labels.docx", "section-5-finished-list.docx"], "It is the list for the two exam tasks in this section. Start with an empty document in Word. The model answer is the sheet of labels with its fields; the other files are the list with its fields, and the two finished documents."),
    6: ("footpaths-report.docx", [], "It is the report of the project in this section, with no styles and no numbers yet. The model answer is the finished report. To update all its fields in Word, press Ctrl + A and then F9."),
    7: ("hall-rules-draft.docx", [], "It is the draft of the project in this section, with real tracked changes and comments from three people. In the model answer, your own name is Alex Reed."),
    8: ("puffin-permit-text.docx", ["puffin-permit.dotx"], "It is the text of the permit in this section, without controls. The model answer is the finished form, protected without a password. The .dotx file is the same form as a template: a double-click makes a new permit from it."),
    9: ("pinball-letter.docx", ["players.xlsx", "section-9-pinball-letters.docx", "sewing-letter.docx", "sewers.xlsx", "section-9-sewing-model-answer.docx", "section-9-member-letters.docx", "section-9-guest-letters.docx", "section-9-sewing-labels.docx", "night-bus-text.docx", "section-9-night-bus-model-answer.docx"],
        "The first files are for Practice Paper 1: the letter, the list players.xlsx (with its spelling mistake) and the finished letters. Then come the files for Practice Paper 2 and for the long document project, with their model answers."),
}
SECTIONS = [
    ("Your First Mail Merge", "Link a letter to a list, insert merge fields, and make a finished letter for everybody."),
    ("Fields That Look Right", "Make or repair a list, and give dates, money, addresses and greetings the right format."),
    ("Choose Who Gets a Letter", "Sort and filter the list, use And and Or, and skip records with a rule."),
    ("Text That Changes", "Show different text for different people with If...Then...Else, and let Word ask you questions."),
    ("Sums, Labels and Lists", "Calculate in a letter, and make labels, directories and letters with a chart."),
    ("Long Documents", "Not in the exam: numbered headings, cross-references, footnotes, and page numbers in parts."),
    ("Work on a Document Together", "Not in the exam: comments, tracked changes, and a clean final copy."),
    ("Templates and Forms", "Not in the exam: your own template, and a form that people can fill in."),
    ("Practice Papers", "Two exam-style mail merge papers and one long document project, then your certificate."),
]
course = {
    "title": "Word for A-Level IT: Mail Merge and Long Documents",
    "page_title": "Word for A-Level IT: Free Mail Merge and Long Documents Course",
    "intro": "Make one letter for a hundred people, with the right name, date and price in each one. This course teaches mail merge for A-Level IT step by step, and then the tools for long documents that you need at college and at work. "
             "You work on real-looking pages right here, with instant checks and practice files to try in Microsoft Word.",
    "description": "A free Word course for A-Level IT students and office workers. Learn mail merge with rules, dates and labels, then footnotes, tracked changes, templates and forms, with practice files.",
    "level": "A Level",
    "teaches": "Mail merge in Microsoft Word for Cambridge International A Level IT 9626: data sources, merge fields, field codes and switches, sort and filter, If Then Else, Skip Record If, Fill-in, Ask, formula fields, labels and directories; also numbered headings, cross-references, footnotes, comments, track changes, templates and forms",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and Word are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft or by any exam board.",
    "before": "Best after <a href=\"../word-igcse/index.html\">Word for IGCSE ICT</a>. The lessons use Microsoft 365 Word for Windows, with notes where a Mac is different. You can do every lesson on this page, even without Word. "
              "Sections 1 to 5 are the topic <strong>Mail merge</strong> of A Level IT (9626). Sections 6 to 8 are not in that exam. See <a href=\"#before-you-start\">Before you start</a> to check you are ready.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have a letter to try.",
        "<strong>Check:</strong> answer quick quiz questions, predict what will happen and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you a page to work on, with buttons like Word's. <strong>Submit</strong> makes the letters and reads them. If something is wrong, it tells you whose letter to look at.",
        "<strong>Exam tips:</strong> amber <strong>Exam tip</strong> boxes show what earns marks. Blue <strong>In Word</strong> boxes show where to click in the real program.",
        "<strong>Save:</strong> your progress and your pages are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset page</strong> brings back the starting page.",
    ],
    "should_know": {
        "intro": "This course does not teach these skills again. You should be able to:",
        "items": [
            {"text": "select words, copy and paste, and save a file with an exact name;", "link": "Word Basic, Sections 1 and 2", "href": B + "index.html#section-1"},
            {"text": "use styles for headings, and update a contents list;", "link": "Word Basic, Sections 5 and 8", "href": B + "index.html#section-5"},
            {"text": "add a header, a footer and page numbers with fields;", "link": "Word for IGCSE ICT, Section 1", "href": I + "index.html#section-1"},
            {"text": "use section breaks, and change a table.", "link": "Word for IGCSE ICT, Sections 3 and 5", "href": I + "index.html#section-3"},
        ],
    },
    "selfcheck": {
        "intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the lesson that teaches it.",
        "questions": [],
    },
    "sections": [],
}
LESSONS = {}
for folder, where in (("word-course", B), ("word-igcse", I)):
    c = json.loads((WC.parent / folder / "course.json").read_text(encoding="utf-8"))
    for s in c["sections"]:
        for x in json.loads((WC.parent / folder / s["file"]).read_text(encoding="utf-8"))["lessons"]:
            LESSONS[x["id"]] = (x["title"], where)
for ask, options, skill in [
    ("What is a field, such as the page number in a footer?", ["Something that Word fills in by itself", "A part of a football ground", "A kind of picture", "A row of spaces"], "automatic-file-name-date-and-time"),
    ("What do Alt + F9 and Option + F9 do?", ["Show or hide the codes of the fields", "Delete all the fields", "Save the document", "Start a new page"], "automatic-file-name-date-and-time"),
    ("A task says: save the file as RACE2. Which name is right?", ["RACE2", "race2", "Race 2", "RACE-2"], "open-an-rtf-file"),
    ("Why do you use the style Heading 1 for a heading?", ["Word can find it and put it in a contents list", "It makes the file smaller", "It is the only bold style", "It checks the spelling"], "change-a-style"),
    ("You add a heading. What must you do to the contents list?", ["Update it", "Type the new line", "Delete it", "Print it"], "an-automatic-contents-list"),
    ("Which break starts a new section on a new page?", ["A next page section break", "A column break", "A page break", "A line break"], "which-break-and-why"),
    ("How do you put a new row in the middle of a table?", ["Insert a row above or below the cursor", "Press Enter many times", "Draw a line", "Type a comma"], "add-and-delete-rows-and-columns"),
    ("What does a bookmark do?", ["It gives a place in the document a name", "It saves a web page", "It changes the font", "It prints one page"], "add-bookmarks"),
]:
    if skill not in LESSONS:
        raise SystemExit(f"{skill} is not a lesson: " + ", ".join(LESSONS))
    course["selfcheck"]["questions"].append({"ask": ask, "options": options, "skill": LESSONS[skill][0], "href": f"{LESSONS[skill][1]}{skill}.html"})
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if n in BUILT:
        name, data, text = PRACTICE[n]
        sec.update({"picture": {"src": f"word-advanced/{BUILT[n]}.svg", "width": 480, "height": 340, "alt": ALT[BUILT[n]]}, "file": f"section-{n}.json", "notes": f"notes-{n}.json",
                    "practice": {"file": f"word-advanced/{name}", "answer": f"word-advanced/section-{n}-model-answer.docx", "text": text, **({"data": [f"word-advanced/{x}" for x in data]} if data else {})}})
    course["sections"].append(sec)
(WC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json,", len(BUILT), "of", len(SECTIONS), "sections built")
