"""Builds content/powerpoint-advanced/course.json. Run it after the section scripts: a section that has a file is built, the others are "Coming soon"."""
import json

from make_powerpoint_advanced_diagrams import ALT
from powerpoint_advanced_lib import PC, ROOT

B, I = "../powerpoint-course/", "../powerpoint-igcse/"
SECTIONS = [
    ("Plan for a Real Audience", "Choose the right slides for the people, the room and the time, and use sections.", "It has the seven slides of the project in this section, before any change."),
    ("Layouts, Masters and Templates", "Make your own layouts and theme, use two masters, and save a template.", "It has the slides of the project in this section, before any change."),
    ("Shapes and Pictures", "Fills, transparency, shadows, picture colours, guides and editable drawings.", "It has the slides of the project in this section, before any change."),
    ("SmartArt and Flowcharts", "Turn lists into diagrams, and join shapes with connectors that stay joined.", "It has the slides of the project in this section, before any change."),
    ("Charts That Make a Point", "Mix two chart types, use a second axis, and make one message clear.", "It has the slides of the project in this section, before any change."),
    ("Data from Other Files", "Embed and link Excel data, repair links, and reuse slides.", "It has the slides of the project in this section, before any change. Keep the Excel file in the same folder."),
    ("Animation You Control", "Set the start and the order, move things along a path, and use Morph.", "It has the slides of the project in this section, before any change."),
    ("Video, Voice and 3D", "Trim clips, add background music, record your voice and screen, and turn 3D models.", "It has the slides of the project in this section, before any change."),
    ("Custom Shows and Zoom", "Show one file to different people, and jump to any part of it.", "It has the slides of the project in this section, before any change."),
    ("Share, Check and Protect", "Work with comments, find hidden information, set passwords and choose a file type.", "It has the slides of the project in this section, before any change."),
    ("Practice Tests", "Do two tests of 20 tasks, judge a presentation, and print your certificate.", "It has the slides of practice test 1, before any change."),
]
course = {
    "title": "PowerPoint Level 3: Design, Data and Interactive Shows", "page_title": "PowerPoint Advanced: Free Level 3 Course",
    "intro": "Take PowerPoint to an advanced level. You plan for a real audience, build templates and diagrams, link data from Excel, control animation, and make shows that people can explore. You work on slides right on the page, with instant checks and real practice files.",
    "description": "A free advanced PowerPoint course at Level 3. Templates, SmartArt, combo charts, linked Excel data, Morph, custom shows, Zoom, comments and protection, with practice files.",
    "level": "Level 3", "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "teaches": "Advanced Microsoft PowerPoint: planning for an audience, sections, custom layouts, slide masters, templates, fills and effects, SmartArt, connectors, combination charts, linked and embedded data, animation, Morph, video and audio, 3D models, custom shows, Zoom, comments, Document Inspector, passwords, export",
    "trademark": "Microsoft and PowerPoint are trademarks of the Microsoft group of companies. ICDL is a trademark of the ICDL Foundation. This course is not made, approved or endorsed by Microsoft, ICDL or any exam board.",
    "before": f"Best after <a href=\"{I}index.html\">PowerPoint Intermediate</a>. The lessons use Microsoft 365 PowerPoint for Windows, with notes where a Mac is different. You can do every lesson on this page, even without PowerPoint. The topics follow the advanced presentation syllabus of ICDL (version 3.0), which is a Level 3 unit in the UK. See <a href=\"#before-you-start\">Before you start</a> to check you are ready.",
    "how": ["<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have slides to try.", "<strong>Check:</strong> answer quick quiz questions, predict what will happen and fill in the gaps as you go.",
            "<strong>Practise:</strong> each task gives you slides to work on, with buttons and boxes like PowerPoint's. <strong>Submit</strong> checks your slides and tells you what to fix.",
            "<strong>Test tips:</strong> amber <strong>Test tip</strong> boxes help you in an advanced test. Red <strong>In PowerPoint</strong> boxes show where to click in the real program.",
            "<strong>Save:</strong> your progress and your slides are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset slides</strong> brings back the starting slides."],
    "should_know": {"intro": "This course takes the skills of the first two PowerPoint courses for granted. You should be able to:", "items": [
        {"text": "use layouts, bullets, themes, pictures, shapes and tables;", "link": "PowerPoint Basic", "href": B + "index.html"},
        {"text": "change the slide master, and place objects exactly;", "link": "PowerPoint Intermediate, Sections 2 and 3", "href": I + "index.html#section-2"},
        {"text": "make a chart with titles, labels and a scale;", "link": "PowerPoint Intermediate, Section 4", "href": I + "index.html#section-4"},
        {"text": "add clips, links and a loop.", "link": "PowerPoint Intermediate, Sections 5 to 7", "href": I + "index.html#section-5"}]},
    "selfcheck": {"intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the lesson that teaches it.", "questions": [
        {"ask": "Where do you change the title font of every slide at once?", "options": ["On the slide master", "On slide 1", "In the notes", "In the slide show"], "skill": "What a Master Slide Is", "href": I + "what-a-master-slide-is.html"},
        {"ask": "What does alt text do?", "options": ["It describes a picture for people who cannot see it", "It is the title of the next slide", "It makes a picture bigger", "It hides a picture"], "skill": "Alt Text", "href": B + "alt-text.html"},
        {"ask": "Which chart shows the parts of one whole?", "options": ["A pie chart", "A bar chart", "A table", "A flowchart"], "skill": "Words, Table or Chart?", "href": B + "words-table-or-chart.html"},
        {"ask": "What is Duration on the Transitions tab?", "options": ["The speed of the transition", "How long the slide stays", "The number of slides", "The length of the talk"], "skill": "Slide Timings", "href": I + "slide-timings.html"},
        {"ask": "What does On Click mean for an animation?", "options": ["It waits until you click", "It starts by itself", "It never starts", "It plays a sound"], "skill": "Make Something Appear on a Click", "href": B + "make-something-appear-on-a-click.html"},
        {"ask": "A link goes to the file prices.xlsx. You move that file to another folder. What happens?", "options": ["The link is broken", "The link repairs itself", "The file moves back", "Nothing changes"], "skill": "Link to a File", "href": I + "link-to-a-file.html"},
        {"ask": "Where can you type exact sizes and positions in cm?", "options": ["In the Format pane", "In the notes", "In the slide show", "In the footer"], "skill": "Exact Size and Position", "href": I + "exact-size-and-position.html"},
        {"ask": "Which setting starts the show again after the last slide?", "options": ["Loop continuously until 'Esc'", "Apply To All", "Hide Slide", "Rehearse Timings"], "skill": "A Looped On-Screen Carousel", "href": I + "a-looped-carousel.html"}]},
    "next_course": {"href": "../powerpoint-expert/index.html", "label": "Next: PowerPoint Expert"},
    "sections": [],
}
built = 0
for n, (title, summary, words) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if (PC / f"section-{n}.json").exists():
        built += 1
        cover = next(k for k in ALT if k.startswith(f"section-{n}-"))
        files = ROOT / "files" / "powerpoint-advanced"
        extra = sorted(f"powerpoint-advanced/{f.name}" for f in files.glob(f"section-{n}-*") if "practice" not in f.name and "model" not in f.name)
        if n == 11:
            extra += [f"powerpoint-advanced/section-11-{k}-2.pptx" for k in ("practice", "model-answer")]
        sec.update({"picture": {"src": f"powerpoint-advanced/{cover}.svg", "width": 480, "height": 340, "alt": ALT[cover]}, "file": f"section-{n}.json", "notes": f"notes-{n}.json",
                    "practice": {"file": f"powerpoint-advanced/section-{n}-practice.pptx", "answer": f"powerpoint-advanced/section-{n}-model-answer.pptx", "data": extra, "text": words}})
    course["sections"].append(sec)
(PC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json,", built, "of", len(SECTIONS), "sections built")
