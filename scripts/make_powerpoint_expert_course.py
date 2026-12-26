"""Builds content/powerpoint-expert/course.json. Run it after the section scripts: a section that has a file is built, the others are "Coming soon"."""
import json

from make_powerpoint_expert_diagrams import ALT
from powerpoint_expert_lib import PC, ROOT

B, I, V = "../powerpoint-course/", "../powerpoint-igcse/", "../powerpoint-advanced/"
START = "It has the slides of the project in this section, before any change."
SECTIONS = [
    ("The Brief and the Story", "Ask the right questions, put the answer first, and write titles that tell the story.", START),
    ("A Brand Template", "Turn the rules of a company into a template, and repair files that break them.", START),
    ("Draw Your Own Graphics", "Merge shapes, edit points, make a set of icons and draw a road map.", START),
    ("Data Stories for Managers", "Turn numbers into decisions with waterfall charts, targets, slope charts and a dashboard.", START),
    ("Interactive Slides", "Use triggers and bookmarks, so that people can click and explore.", START),
    ("Work as a Team", "Share one file, see who changed what, and go back to an older version.", START),
    ("Present Online and Record", "Present in Teams, use your camera and captions, and record a whole talk.", START),
    ("Designer and Copilot", "Use AI helpers well, and check everything that they make.", START),
    ("Macros and VBA", "Read and write short code that checks and changes many slides.", START + " The code is in a text file. You paste it into PowerPoint yourself."),
    ("The Final Check", "Make a file that everyone can use, that is small, and that you may share.", START),
    ("Work Assignments and Certificate", "Do two real jobs from a brief, give feedback, and print your certificate.", "It has the slides of assignment A, before any change."),
]
course = {
    "title": "PowerPoint Expert: Presentations for Professionals", "page_title": "PowerPoint Expert: Free Course for Professionals",
    "intro": "Make presentations the way professionals do. You work from a brief, build a brand template, tell stories with data, make interactive slides, work in a team, present online and write short macros. You work on slides right on the page, with instant checks and real practice files.",
    "description": "A free PowerPoint course for professionals. Briefs, brand templates, custom graphics, data stories, triggers, teamwork, online talks, AI helpers and VBA, with practice files.",
    "level": "Expert", "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "teaches": "Professional Microsoft PowerPoint: briefs, storylines, executive summaries, brand templates, colour contrast, prompt text, merge shapes, edit points, icons, waterfall and slope charts, dashboards, triggers, bookmarks, co-authoring, version history, PowerPoint Live, Cameo, live captions, recording, Designer, Copilot, VBA macros, accessibility, file size",
    "trademark": "Microsoft and PowerPoint are trademarks of the Microsoft group of companies. This is a Compute Lounge course. It is not made or endorsed by Microsoft, and its certificate is not a Microsoft certificate.",
    "before": f"Best after <a href=\"{V}index.html\">PowerPoint Advanced</a>. The lessons use Microsoft 365 PowerPoint for Windows, with notes where a Mac is different. You can do every lesson on this page, even without PowerPoint. Microsoft has no Expert exam for PowerPoint, so the topics come from the UK national standards for digital presentations and from today's professional tools. See <a href=\"#before-you-start\">Before you start</a> to check you are ready.",
    "how": ["<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Many steps have slides to try.", "<strong>Check:</strong> answer quick quiz questions, predict what will happen and fill in the gaps as you go.",
            "<strong>Practise:</strong> each task gives you slides to work on, with buttons and boxes like PowerPoint's. <strong>Submit</strong> checks your slides and tells you what to fix.",
            "<strong>Work tips:</strong> amber <strong>Work tip</strong> boxes tell you what helps in a real job. Red <strong>In PowerPoint</strong> boxes show where to click in the real program.",
            "<strong>Save:</strong> your progress and your slides are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Reset slides</strong> brings back the starting slides."],
    "should_know": {"intro": "This course takes the skills of the first three PowerPoint courses for granted. You should be able to:", "items": [
        {"text": "use layouts, pictures, shapes, tables and notes;", "link": "PowerPoint Basic", "href": B + "index.html"},
        {"text": "change the slide master and make a chart;", "link": "PowerPoint Intermediate, Sections 2 and 4", "href": I + "index.html#section-2"},
        {"text": "make your own layouts and save a template;", "link": "PowerPoint Advanced, Section 2", "href": V + "index.html#section-2"},
        {"text": "time animations in the Animation Pane.", "link": "PowerPoint Advanced, Section 7", "href": V + "index.html#section-7"}]},
    "selfcheck": {"intro": "Eight quick questions. Answer them all, then click the button. Each wrong answer links to the lesson that teaches it.", "questions": [
        {"ask": "What is jargon?", "options": ["Special words that other people may not know", "A slide with too much text", "The last slide of a talk", "A kind of chart"], "skill": "Think About Your Audience", "href": V + "think-about-your-audience.html"},
        {"ask": "What is the ending of a PowerPoint template file?", "options": [".potx", ".pptx", ".ppsx", ".pdf"], "skill": "Save and Use a Template", "href": V + "save-and-use-a-template.html"},
        {"ask": "Why use theme colours and not standard colours?", "options": ["One change recolours the whole presentation", "They are always darker", "They make the file smaller", "They work without a computer"], "skill": "Your Own Theme Colours and Fonts", "href": V + "your-own-theme-colours.html"},
        {"ask": "An animation should start together with the one before it. Which Start do you choose?", "options": ["With Previous", "On Click", "After Previous", "Delay"], "skill": "Time Your Animations", "href": V + "time-your-animations.html"},
        {"ask": "When do you link an Excel table and not embed it?", "options": ["When the numbers still change", "When the table is very small", "When you have no Excel", "When you print the slides"], "skill": "Paste, Embed or Link?", "href": V + "paste-embed-or-link.html"},
        {"ask": "What is a secondary axis for?", "options": ["A second series with very different numbers", "A second title", "A chart on the next slide", "The colours of the columns"], "skill": "Add a Secondary Axis", "href": V + "add-a-secondary-axis.html"},
        {"ask": "What does Resolve do with a comment?", "options": ["It marks the thread as done", "It deletes the slide", "It sends an email", "It prints the comment"], "skill": "Resolve and Delete Comments", "href": V + "resolve-and-delete-comments.html"},
        {"ask": "What does Mark as Final protect?", "options": ["Nothing: it is only a sign", "The file with a password", "The pictures", "The notes"], "skill": "Mark as Final and Read-Only", "href": V + "mark-as-final-and-read-only.html"}]},
    "sections": [],
}
ids = {les["id"] for f in (ROOT / "content" / "powerpoint-advanced").glob("section-*.json") for les in json.loads(f.read_text(encoding="utf-8"))["lessons"]}
for q in course["selfcheck"]["questions"]:
    assert q["href"][len(V):-5] in ids, q["href"]
built = 0
for n, (title, summary, words) in enumerate(SECTIONS, 1):
    sec = {"number": n, "title": title, "summary": summary}
    if (PC / f"section-{n}.json").exists():
        built += 1
        cover = next(k for k in ALT if k.startswith(f"section-{n}-"))
        files = ROOT / "files" / "powerpoint-expert"
        extra = sorted(f"powerpoint-expert/{f.name}" for f in files.glob(f"section-{n}-*") if "practice" not in f.name and "model" not in f.name)
        if n == 11:
            extra += [f"powerpoint-expert/section-11-{k}-2.pptx" for k in ("practice", "model-answer")]
        sec.update({"picture": {"src": f"powerpoint-expert/{cover}.svg", "width": 480, "height": 340, "alt": ALT[cover]}, "file": f"section-{n}.json", "notes": f"notes-{n}.json",
                    "practice": {"file": f"powerpoint-expert/section-{n}-practice.pptx", "answer": f"powerpoint-expert/section-{n}-model-answer.pptx", "data": extra, "text": words}})
    course["sections"].append(sec)
(PC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json,", built, "of", len(SECTIONS), "sections built")
