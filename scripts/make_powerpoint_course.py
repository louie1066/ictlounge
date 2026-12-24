"""Builds content/powerpoint-course/course.json (PowerPoint Basic: titles, how it works, the ten sections). Run: python3 scripts/make_powerpoint_course.py
A section is "Coming soon" until its number is in BUILT; then it gets its lessons file, notes, practice files and picture.
Plan: claude/powerpoint-course-plan.md in the project."""
import json
from pathlib import Path

from make_powerpoint_diagrams import ALT

PC = Path(__file__).resolve().parent.parent / "content" / "powerpoint-course"
BUILT = {1: "section-1-meet-powerpoint", 2: "section-2-working-with-slides", 3: "section-3-text-on-slides", 4: "section-4-themes-and-backgrounds", 5: "section-5-pictures", 6: "section-6-shapes-and-text-boxes", 7: "section-7-tables-and-charts", 8: "section-8-transitions-and-animations", 9: "section-9-ready-to-present", 10: "section-10-final-project"}   # section number -> its picture
HALF = set()   # sections with lessons but no notes page and practice files yet
PRACTICE_TEXT = {2: "It has another mixed-up talk, about starting a book club, so you can do the same jobs in the real program.",
                 3: "It is another talk with too much text, about baking bread, so you can do the same jobs in the real program.",
                 4: "It is another talk with a mix of looks, about looking after a bike, so you can do the same jobs in the real program.",
                 5: "It is another talk with picture problems, about a walk around a lake, so you can do the same jobs in the real program.",
                 6: "It is another talk with a diagram to finish, about a class library, so you can do the same jobs in the real program.",
                 7: "It is another talk with a plan, a price list and two charts to repair, about a recycling week, so you can do the same jobs in the real program.",
                 8: "It is another quiz show with too much movement, about a quiz night in a library, so you can do the same jobs in the real program.",
                 9: "It is another talk that is nearly finished, about an open day at a lighthouse, so you can do the same jobs in the real program.",
                 10: "It has the plain slides of another talk, about a dog walking group, so you can do the same jobs in the real program."}   # when the practice file is not the project
SECTIONS = [
    ("Meet PowerPoint", "Find out what slides are for, find your way around the PowerPoint window, type on slides, add new ones, run the slide show and save."),
    ("Working with Slides", "Choose slide layouts, copy, delete and move slides, and plan a talk with one idea on each slide."),
    ("Text on Slides", "Make bullets, change the size and colour of text, use fewer words, and make text that people can read from the back."),
    ("Themes and Backgrounds", "Give every slide the same look with a theme, change its colours and fonts, and choose a clear background."),
    ("Pictures", "Insert, resize, move and crop pictures, write alt text, and find pictures you are allowed to use."),
    ("Shapes and Text Boxes", "Draw with shapes, line them up, group them, and make a simple diagram."),
    ("Tables and Charts", "Choose between words, a table and a chart, and make each one easy to read."),
    ("Transitions and Animations", "Make slides and points appear one at a time, and learn when movement gets in the way."),
    ("Ready to Present", "Write speaker notes, add slide numbers, check your slides, practise your talk and print handouts."),
    ("Final Project: Join Our Community Garden", "Plan and build a whole talk with a picture, a diagram and a chart, then print your certificate."),
]

course = {
    "title": "PowerPoint Basic: Presentations for Beginners",
    "page_title": "Learn PowerPoint: Free Presentation Course for Beginners",
    "intro": "New to PowerPoint? Start here. You work on slides like PowerPoint's right here in your browser, with instant checks, and each section ends with a "
             "practice file to try in Microsoft PowerPoint. Start with typing on slides and running the slide show, then learn about layouts, themes, pictures, "
             "shapes, charts and animations, and finish by making a whole talk.",
    "description": "A free beginner Microsoft PowerPoint course for ages 12 and up and adults. Work on practice slides with instant checks, then try each "
                   "section in PowerPoint with a practice file and model answer.",
    "level": "Beginner",
    "teaches": "Microsoft PowerPoint: slides and layouts, text on slides, the slide show, saving, themes, pictures, shapes, tables and charts, transitions and animations, presenting",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "trademark": "Microsoft and PowerPoint are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft.",
    "before": "No experience needed. The lessons use Microsoft 365 PowerPoint for Windows, with notes where a Mac is different. You can do every lesson on this page, even without PowerPoint. "
              "Is typing new to you too? Try <a href=\"../word-course/index.html\">Word Basic</a> first.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have slides to try: click a box and type.",
        "<strong>Check:</strong> answer quick quiz questions, predict what will happen and fill in the gaps as you go.",
        "<strong>Practise:</strong> each task gives you slides to work on, with buttons like PowerPoint's. <strong>Submit</strong> checks your slides and tells you what to fix. Capital letters and extra spaces do not matter unless the task says so.",
        "<strong>In PowerPoint:</strong> red <strong>In PowerPoint</strong> boxes show where to click on the ribbon and which keys to press. Each section has a practice file and a model answer to try in PowerPoint itself.",
        "<strong>Save:</strong> your progress and your slides are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset slides</strong> brings back the starting slides.",
    ],
    # The gold button at the end of the last lesson, and a second course to try
    "next_course": {"href": "../access-course/index.html", "label": "Next: Access Basic", "also": {"href": "../word-course/index.html", "label": "Or go to Word Basic"}},
    "sections": [],
}
for n, (title, summary) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if n in BUILT:
        sec.update({"picture": {"src": f"powerpoint-course/{BUILT[n]}.svg", "width": 480, "height": 340, "alt": ALT[BUILT[n]]},
                    "file": f"section-{n}.json", "notes": f"notes-{n}.json",
                    "practice": {"file": f"powerpoint-course/section-{n}-practice.pptx", "answer": f"powerpoint-course/section-{n}-model-answer.pptx"}})
    if n in HALF:
        del sec["notes"], sec["practice"]
    if n in PRACTICE_TEXT:
        sec["practice"]["text"] = PRACTICE_TEXT[n]
    course["sections"].append(sec)
(PC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json,", len(BUILT), "of", len(SECTIONS), "sections built")
