"""Builds content/word-expert/course.json (Word Expert: course page text, "Before you start", the self-check quiz and the twelve sections).
Run: python3 scripts/make_word_expert_course.py
A section is "Coming soon" until its number is in BUILT. The right answer of a question is listed first (generate.py places it). Plan: claude/word-expert-course-plan.md in the project."""
import json
from pathlib import Path

from make_word_expert_diagrams import ALT

WC = Path(__file__).resolve().parent.parent / "content" / "word-expert"
B, I, A = "../word-course/", "../word-igcse/", "../word-advanced/"
BUILT = {   # section number -> its picture
    1: "section-1-set-up-word-for-work", 2: "section-2-versions-and-protection", 3: "section-3-find-replace-and-paste", 4: "section-4-styles-and-page-layout", 5: "section-5-one-look-for-every-document", 6: "section-6-building-blocks", 7: "section-7-captions-figures-and-an-index", 8: "section-8-sources-and-bibliography", 9: "section-9-fields-and-forms-for-work", 10: "section-10-mail-merge-for-work", 11: "section-11-macros-and-vba", 12: "section-12-practice-exams-and-certificate",
}
PRACTICE = {   # section number -> (practice file, other files, text)
    1: ("compass-notice.docx", [], "It is the notice of the project in this section, before the repair. The model answer is the finished notice. The settings of Word itself (toolbar, tabs, default font) are not in a file, so follow the steps of the task for them."),
    2: ("boat-rules-may.docx", ["boat-rules-june.docx"], "They are the two versions of the project in this section. In Word, use Review > Compare > Compare: the May file is the original and the June file is the revised document. The model answer is the finished document. Its protection has no password, so you can stop it."),
    3: ("railway-list.docx", [], "It is the messy list of the project in this section. Try each pattern on a copy. The model answer is the finished list."),
    4: ("rescue-dogs-text.docx", [], "It is the text of the project in this section, with no styles yet. The model answer has the styles, the table style as a look of the table, automatic hyphenation and line numbers."),
    5: ("furniture-repairs-text.docx", [], "It is the text of the project in this section, with Word's own theme. The model answer has the new colours and fonts as a real theme: click in a heading and look at the colour in the menu Font Colour."),
    6: ("cat-boarding-letter.docx", [], "It is the letter of the project in this section. Building blocks are saved in templates, not in documents. So the model answer has the finished letter, and on its last page a list of the blocks with their settings."),
    7: ("cave-survey-text.docx", [], "It is the text of the project in this section, without captions, lists and index. In the model answer they are real fields: press Ctrl + A and F9, and Word counts everything again."),
    8: ("peatland-briefing-text.docx", [], "It is the text of the project in this section, with no sources. In the model answer the sources are in the file: open References > Manage Sources and look at the Current List. All the books and web pages are made up."),
    9: ("gliding-club-form-text.docx", [], "It is the text of the project in this section, with no fields and no controls. The model answer has real controls: click them, and look at Developer > Properties."),
    10: ("puppet-theatre-friends.xlsx", [], "It is the list of the project in this section, with its mistakes. The model answer has the finished envelopes."),
    11: ("plant-list.docx", ["plant-macros.txt"], "Practice the project of this section in Word: open the list, press Alt + F11, insert a module, and paste the code from the text file. No file has a macro inside. The model answer shows the finished list and the code."),
    12: ("residents-handbook-text.docx", [], "It is the messy text of the work project. Do the five parts in Word, and then compare your book with the model answer. In the model answer, the captions, the lists and the citation are real fields. It has no password. The two practice exams are only on the page."),
}
SECTIONS = [
    ("Set Up Word for Work", "Your own toolbar, the hidden tabs, a default font, and text in more than one language."),
    ("Versions and Protection", "Go back to an old version, compare two files, link text, and decide who can change what."),
    ("Find, Replace and Paste", "Clean a long text in seconds with special characters, wildcards and the right paste option."),
    ("Styles and Page Layout", "Character and table styles, style families, hyphenation, line numbers and page rules."),
    ("One Look for Every Document", "Your own colours, fonts, theme and style set, and a template for old documents."),
    ("Building Blocks", "Save text that you use again and again, and share it with your team."),
    ("Captions, Figures and an Index", "Numbered captions with chapter numbers, a table of figures, and an index."),
    ("Sources and Bibliography", "Name your sources, cite them, and let Word write the bibliography."),
    ("Fields and Forms for Work", "Fields that repeat and update, and forms that people cannot break."),
    ("Mail Merge for Work", "Envelopes, long lists, error checks and e-mail."),
    ("Macros and VBA", "Record a macro, read it, change it, and write your own small program."),
    ("Practice Exams and Certificate", "Two practice exams, a work project and your certificate."),
]
course = {
    "title": "Word Expert: Documents for Professionals",
    "page_title": "Word Expert: Free Course for Professionals (MO-111)",
    "intro": "Do you write or look after documents at work? This is the last of our four Word courses. It teaches the skills of Microsoft's Word Expert exam (MO-111) step by step: versions, wildcards, styles and themes, building blocks, an index, sources, forms and macros. "
             "You work on real-looking pages right here, with instant checks and practice files to try in Microsoft Word.",
    "description": "A free Word Expert course for work and the MO-111 exam. Learn wildcards, themes, Quick Parts, an index, citations, forms and macros, with practice exams and a certificate.",
    "level": "Professional",
    "teaches": "Expert skills in Microsoft Word: compare and combine documents, restrict editing, wildcards, character and table styles, themes, building blocks, captions, table of figures, index, sources and bibliography, fields, content controls, mail merge, macros and VBA, as in the skills list of the Microsoft Office Specialist exam MO-111",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "This is a ComputeLounge course, not a Microsoft certificate. Microsoft and Word are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft or by any exam board.",
    "before": "Best after <a href=\"../word-advanced/index.html\">Word for A-Level IT</a>. The lessons use Microsoft 365 Word for Windows, with notes where a Mac is different. You can do every lesson on this page, even without Word. "
              "Lessons with a <strong>*</strong> are not in the MO-111 exam, but they help you at work. See <a href=\"#before-you-start\">Before you start</a> to check you are ready.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have a page to try.",
        "<strong>Check:</strong> answer quick quiz questions, predict what will happen and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you a page to work on, with buttons like Word's. <strong>Submit</strong> reads the page. If something is wrong, it tells you where to look.",
        "<strong>In Word:</strong> blue boxes show where to click in the real program. A few lessons have steps to try there. They are optional.",
        "<strong>Save:</strong> your progress and your pages are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset page</strong> brings back the starting page.",
    ],
    "should_know": {
        "intro": "This course does not teach these skills again. You should be able to:",
        "items": [
            {"text": "make and change styles, and use section breaks;", "link": "Word for IGCSE ICT, Sections 2 and 3", "href": I + "index.html#section-2"},
            {"text": "do a mail merge with fields and rules;", "link": "Word for A-Level IT, Sections 1 to 4", "href": A + "index.html#section-1"},
            {"text": "number headings, and use cross-references and Track Changes;", "link": "Word for A-Level IT, Sections 6 and 7", "href": A + "index.html#section-6"},
            {"text": "save a template and make a simple form.", "link": "Word for A-Level IT, Section 8", "href": A + "index.html#section-8"},
        ],
    },
    "selfcheck": {
        "intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the lesson that teaches it.",
        "questions": [],
    },
    "sections": [],
}
LESSONS = {}
for folder, where in (("word-course", B), ("word-igcse", I), ("word-advanced", A)):
    c = json.loads((WC.parent / folder / "course.json").read_text(encoding="utf-8"))
    for s in c["sections"]:
        for x in json.loads((WC.parent / folder / s["file"]).read_text(encoding="utf-8"))["lessons"]:
            LESSONS[x["id"]] = (x["title"], where)
for ask, options, skill in [
    ("You change the style Heading 1. What happens to the headings that use it?", ["They all change", "Only the first one changes", "Nothing changes", "They lose their style"], "change-a-style"),
    ("What does a next page section break do?", ["It starts a new section on a new page", "It deletes a page", "It makes a new column", "It locks the page"], "which-break-and-why"),
    ("What is a merge field?", ["A place where Word puts data from a list", "A box with a picture", "A page with no text", "A saved password"], "insert-merge-fields"),
    ("Which field code gives one text or another text?", ["IF", "DATE", "PAGE", "REF"], "if-then-else"),
    ("A heading moves to another page. What must you do to its cross-reference?", ["Update it", "Type it again", "Delete it", "Print it"], "cross-references"),
    ("What does Track Changes do?", ["It marks what is added and deleted", "It saves a copy each hour", "It checks the spelling", "It sends the file"], "track-changes"),
    ("What is a .dotx file?", ["A Word template", "A picture", "A list of data", "A web page"], "save-your-own-template"),
    ("Why do you protect a form?", ["So that only the answers can change", "So that it prints faster", "So that nobody can read it", "So that it has colours"], "protect-a-form"),
]:
    if skill not in LESSONS:
        raise SystemExit(f"{skill} is not a lesson: " + ", ".join(k for k in LESSONS if LESSONS[k][1] == A))
    course["selfcheck"]["questions"].append({"ask": ask, "options": options, "skill": LESSONS[skill][0], "href": f"{LESSONS[skill][1]}{skill}.html"})
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if n in BUILT:
        name, data, text = PRACTICE[n]
        sec.update({"picture": {"src": f"word-expert/{BUILT[n]}.svg", "width": 480, "height": 340, "alt": ALT[BUILT[n]]}, "file": f"section-{n}.json", "notes": f"notes-{n}.json",
                    "practice": {"file": f"word-expert/{name}", "answer": f"word-expert/section-{n}-model-answer.docx", "text": text, **({"data": [f"word-expert/{x}" for x in data]} if data else {})}})
    course["sections"].append(sec)
(WC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json,", len(BUILT), "of", len(SECTIONS), "sections built")
