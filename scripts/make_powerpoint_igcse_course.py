"""Builds content/powerpoint-igcse/course.json (PowerPoint for IGCSE ICT: course page text, the "Before you start" box, the self-check quiz and the eight sections).
Run: python3 scripts/make_powerpoint_igcse_course.py
A section is "Coming soon" until its number is in BUILT; then it gets its lessons file, notes, practice files and picture. The "Check what you know" questions link to
PowerPoint Basic lessons; the right answer is always listed first (generate.py places it). Plan: claude/powerpoint-igcse-course-plan.md in the project."""
import json
from pathlib import Path

from make_powerpoint_igcse_diagrams import ALT

PC = Path(__file__).resolve().parent.parent / "content" / "powerpoint-igcse"
B = "../powerpoint-course/"
BUILT = {1: "section-1-slides-from-a-text-file", 2: "section-2-the-master-slide", 3: "section-3-objects-on-a-slide", 4: "section-4-charts-for-the-exam",
         5: "section-5-sound-video-and-movement", 6: "section-6-links-and-buttons", 7: "section-7-showing-and-printing", 8: "section-8-practice-papers"}   # section number -> its picture
HALF = set()   # sections with lessons but no notes page and practice files yet
DATA = {1: ["toy-swap.rtf", "night-sky-club.txt"], 2: ["lighthouse-logo.png"], 3: [], 4: ["balloon-flights.csv", "visitors-travel.csv"], 5: ["marble-run.mp4", "finish-bell.mp3", "spinning-wheel.gif"], 6: ["price-list.pdf"], 7: [],
        8: ["ice-cave.txt", "ice-visitors.csv", "cable-car.rtf", "cable-rides.csv", "section-8-model-answer-2.pptx"]}   # files to import or insert, beside the practice file
PRACTICE_TEXT = {1: "It has the first and last slide of a talk about a toy swap. The .rtf file has the slides that go between them. The .txt file is the one from the exam task in this section.",
                 2: "It has the six slides of the exam task in this section, before any change. The .png file is the logo.",
                 3: "It has the five slides of the exam task in this section, before any change. The octopus and the sun are already in it.",
                 4: "It has the five slides of the exam task in this section, before any change. The two .csv files have the numbers for the charts.",
                 5: "It has the six slides of the exam task in this section, before any change. The video, the sound and the animated image are the three files that you insert.",
                 6: "It has the six slides of the exam task in this section, before any change. The apple is already in it. Keep price-list.pdf in the same folder, because one link goes to it.",
                 7: "It has the seven slides of the exam task in this section, before any change. Do you want a carousel for a real screen? Use your finished file.",
                 8: "It is the empty presentation that both papers start from. For practice paper 1, use ice-cave.txt and ice-visitors.csv. For practice paper 2, use cable-car.rtf and cable-rides.csv. Each paper has its own model answer."}
SECTIONS = [
    ("Slides from a Text File", "Turn a .txt or .rtf file into slides, check the import, and fix the layouts and bullet levels."),
    ("The Master Slide", "Change headings, bullets, background, logo and footers once, for every slide."),
    ("Objects on a Slide", "Place lines, arrows, callouts, symbols and tables exactly where the task asks."),
    ("Charts for the Exam", "Choose the right data and chart, add titles and labels, and set the scale of the axis."),
    ("Sound, Video and Movement", "Add video and sound clips, use the same transitions and animations, and hide a slide."),
    ("Links and Buttons", "Link to slides, files and email addresses, and add action buttons."),
    ("Showing and Printing", "Set up a looping show, print handouts and notes, and save your evidence."),
    ("Practice Papers", "Do two full exam-style tasks against the clock, and print your certificate."),
]

course = {
    "title": "PowerPoint for IGCSE ICT: Presentations the Exam Way",
    "page_title": "PowerPoint for IGCSE ICT: Free Presentation Course",
    "intro": "Ready to go further with PowerPoint? This course builds on PowerPoint Basic and gets you ready for the presentation task in the IGCSE ICT exam. You work on slides right on the page, "
             "with instant checks, and each section ends with an exam-style task, an exam tip and practice files to try in Microsoft PowerPoint.",
    "description": "A free PowerPoint course for IGCSE ICT students and anyone who knows the basics. Import slides from a text file, check them and fix them, with exam-style tasks and practice files.",
    "level": "IGCSE ICT",
    "teaches": "Microsoft PowerPoint for the IGCSE ICT presentation task: slides from a text file, checking an import, slide layouts, bullet levels, the slide master, exact size and position, lines and arrows, callouts, symbols, tables from given data, vertical bar charts, chart titles, axis titles and scale, data labels, legend, pie chart sectors, video clips, audio clips, animated images, consistent transitions and animations, hidden slides, hyperlinks, ScreenTips, action buttons, slide timings, looped slide shows, handouts, notes pages",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and PowerPoint are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft or by any exam board.",
    "before": "Best after <a href=\"../powerpoint-course/index.html\">PowerPoint Basic</a>. The lessons use Microsoft 365 PowerPoint for Windows, with notes where a Mac is different. You can do every lesson on this page, even without PowerPoint. "
              "The course goes with <a href=\"../igcse-ict/presentations.html\">Unit 19 Presentations</a>. See <a href=\"#before-you-start\">Before you start</a> to check you are ready.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have slides to try.",
        "<strong>Check:</strong> answer quick quiz questions, predict what will happen and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you slides to work on, with buttons like PowerPoint's. <strong>Submit</strong> checks your slides and tells you what to fix. When a task says that words must be exact, capital letters count.",
        "<strong>Exam tips:</strong> amber <strong>Exam tip</strong> boxes show what earns marks. Red <strong>In PowerPoint</strong> boxes show where to click in the real program.",
        "<strong>Save:</strong> your progress and your slides are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset slides</strong> brings back the starting slides.",
    ],
    "should_know": {
        "intro": "This course takes the PowerPoint Basic skills for granted. You should be able to:",
        "items": [
            {"text": "type on a slide, add a slide, run the slide show and save;", "link": "PowerPoint Basic, Section 1", "href": B + "index.html#section-1"},
            {"text": "choose a layout, and move, copy and delete slides;", "link": "PowerPoint Basic, Section 2", "href": B + "index.html#section-2"},
            {"text": "make bullets and sub-bullets, and change fonts and colours;", "link": "PowerPoint Basic, Section 3", "href": B + "index.html#section-3"},
            {"text": "add a picture with alt text, a table and a simple chart.", "link": "PowerPoint Basic, Sections 5 and 7", "href": B + "index.html#section-5"},
        ],
    },
    "selfcheck": {
        "intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the PowerPoint Basic lesson that teaches it.",
        "questions": [
            {"ask": "What is the box on a slide that says Click to add title?", "options": ["A placeholder", "A thumbnail", "A theme", "A footer"], "skill": "Typing in Placeholders", "href": B + "typing-in-placeholders.html"},
            {"ask": "Which file name ending does a normal PowerPoint file have?", "options": [".pptx", ".docx", ".xlsx", ".txt"], "skill": "Saving a Presentation", "href": B + "saving-a-presentation.html"},
            {"ask": "Which layout has a title and two boxes side by side?", "options": ["Two Content", "Title Slide", "Section Header", "Title Only"], "skill": "Slide Layouts", "href": B + "slide-layouts.html"},
            {"ask": "Which view shows all your slides at once as small pictures?", "options": ["Slide Sorter", "Slide show", "Notes pane", "Layout list"], "skill": "Slide Sorter", "href": B + "slide-sorter.html"},
            {"ask": "What is a sub-bullet?", "options": ["A smaller point under another point", "The title of the next slide", "A bullet with a picture", "A note for the speaker"], "skill": "Bullets and Sub-bullets", "href": B + "bullets-and-sub-bullets.html"},
            {"ask": "Which part of a picture do you drag so that it does not look stretched?", "options": ["A corner", "The left side", "The top side", "The middle"], "skill": "Resize from a Corner", "href": B + "resize-from-a-corner.html"},
            {"ask": "What is alt text?", "options": ["Words that describe a picture for people who cannot see it", "The words on the last slide", "A second title on a slide", "The name of the file that a picture came from"], "skill": "Alt Text", "href": B + "alt-text.html"},
            {"ask": "Which chart is best for showing the parts of one whole?", "options": ["A pie chart", "A column chart", "A table", "A list of bullets"], "skill": "Words, Table or Chart?", "href": B + "words-table-or-chart.html"},
        ],
    },
    "sections": [],
}
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if n in BUILT:
        sec.update({"picture": {"src": f"powerpoint-igcse/{BUILT[n]}.svg", "width": 480, "height": 340, "alt": ALT[BUILT[n]]},
                    "file": f"section-{n}.json", **({} if n in HALF else {"notes": f"notes-{n}.json",
                    "practice": {"file": f"powerpoint-igcse/section-{n}-practice.pptx", "answer": f"powerpoint-igcse/section-{n}-model-answer.pptx",
                                 "data": [f"powerpoint-igcse/{x}" for x in DATA[n]], "text": PRACTICE_TEXT[n]}})})
    course["sections"].append(sec)
PC.mkdir(parents=True, exist_ok=True)
(PC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json,", len(BUILT), "of", len(SECTIONS), "sections built")
