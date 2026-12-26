"""Builds content/powerpoint-igcse/notes-8.json (PowerPoint for IGCSE ICT, Section 8 notes). Run: python3 scripts/make_powerpoint_igcse_notes8.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_igcse_section1 import PC
from make_powerpoint_igcse_section6 import ln
from make_powerpoint_igcse_section8 import REM, T, TIP_LAST, TIP_PLAN, TIP_ORDER, deck, first, img, slide

terms = lambda *w: [{"term": x, "say": T[x]} for x in w]   # noqa: E731
task = lambda level, title, html, starter, solution, explain: {"level": level, "title": title, "task": html, "starter": starter, "solution": solution, "explain": explain}   # noqa: E731
FAIR = [first("Moon Garden", "Plants that open at night"), slide("What to see", "White flowers", "Big moths"), slide("Paths", "Stay on the stones"), slide("Staff only", "Water the pots at six"), slide("Come back soon", "Look at what to see again")]
PATH = {"path": "File > Print", "note": "This is the last thing you do. Before it: import, master slide, layouts, objects and charts, links, then notes."}

C = [{
    "id": "plan-your-paper", "lesson": "plan-your-time", "title": "Plan your time",
    "intro": "<p>Count about <strong>two minutes for each mark</strong>. For 18 marks, that is about 35 minutes: 5 to read, 25 to work and 5 to check.</p>",
    "terms": terms("Marks in brackets", "Command word", "Final check"),
    "steps": ["Read the whole task.", "Underline the command words, the file names and the exact words.", "Do the steps in order, and tick each one.", "Stuck for three minutes? Mark the step and go on.", "Do the final check, then save again."],
    "powerpoint": TIP_PLAN, "excel": TIP_LAST, "images": [img("two-minutes-for-each-mark")],
    "example": {"title": "A final check", "intro": "<p>The task said: hide <strong>Staff only</strong>, and add the notes <strong>Bring a red lamp.</strong> to slide 2. Is it right?</p>", "deck": deck(FAIR[0], {**FAIR[1], "notes": "Bring a red lamp."}, FAIR[2], {**FAIR[3], "hidden": True}, FAIR[4], tools=["show", "hide", "notes"], at=2),
                "explain": ["Slide 4 has a line through its number.", "The notes have the same letters and the full stop.", "Both marks are safe."]},
    "mistakes": [{"wrong": "Starting before you have read everything", "why": "A later step can change what you do now.", "right": "Read for five minutes first"}],
    "practice": [
        task("Easy", "One mark, two minutes", "<p>Hide the slide <strong>Staff only</strong>.</p>", deck(*FAIR, tools=["show", "hide"]), deck(*FAIR[:3], {**FAIR[3], "hidden": True}, FAIR[4]), "<p>Look for the title, not for the last slide.</p>"),
        task("Medium", "Two marks, four minutes", "<p>Add the notes <strong>Bring a red lamp.</strong> to slide 2. On slide 5, link only the words <strong>what to see</strong> to the slide <strong>What to see</strong>.</p>", deck(*FAIR, tools=["show", "notes", "link"], at=2), deck(FAIR[0], {**FAIR[1], "notes": "Bring a red lamp."}, *FAIR[2:4], slide("Come back soon", ln("what to see", "s2", "Look at ", " again"))), "<p>Were you faster than four minutes?</p>")],
    "remember": REM[1]},
    {
    "id": "which-button", "lesson": "practice-paper-1-ice-cave", "title": "Which button for which step?",
    "intro": "<p>The exam uses its own words. PowerPoint sometimes has another name for the same thing:</p><ul><li><strong>import</strong> a file: New Slide &gt; Slides from Outline</li><li>a <strong>vertical bar chart</strong>: Clustered Column</li><li><strong>sector labels</strong>: Data Labels</li><li><strong>extract</strong> a sector: Point Explosion, or drag it</li><li><strong>increments</strong>: Major</li><li><strong>presenter notes</strong>: the Notes pane</li></ul>",
    "terms": terms("Command word"),
    "steps": ["Import the file, and delete the blank slides.", "Set the master slide and the footer.", "Choose the layouts and the bullet levels.", "Add charts, shapes and links.", "Type the notes and hide slides.", "Print, then save."],
    "powerpoint": PATH, "excel": TIP_ORDER, "images": [img("command-words")],
    "example": {"title": "Find the tools", "intro": "<p>For each word in the list above, find its button here.</p>", "deck": deck(*FAIR, tools=["new", "layout", "delete", "list", "master", "footer", "reset", "charts", "ctitles", "cscale", "show", "link", "print", "notes", "hide"], at=2),
                "explain": ["The chart tools come when you click a chart.", "Slide Master opens another view.", "Print opens under the slide."]},
    "mistakes": [{"wrong": "Making a Bar chart for a vertical bar chart", "why": "In PowerPoint, Bar has sideways bars.", "right": "Choose Clustered Column"}],
    "practice": [
        task("Easy", "Demote", "<p>Slide 2: make <strong>Big moths</strong> a second level bullet.</p>", deck(*FAIR, tools=["show", "list"], at=2), deck(FAIR[0], slide("What to see", "White flowers", {"t": "Big moths", "f": "lv:1"}), *FAIR[2:]), "<p>Click at the start of the line and press Tab.</p>"),
        task("Medium", "Details on every slide", "<p>Every slide, the title slide too, has the footer <strong>Ada Stone ZZ001</strong> and an automatic slide number.</p>", deck(*FAIR, tools=["show", "footer"]), deck(*[{**s, "footer": "Ada Stone ZZ001", "number": True} for s in FAIR]), "<p>Leave Don\u2019t show on title slide empty, then Apply to All.</p>")],
    "remember": REM[3]}]
(PC / "notes-8.json").write_text(json.dumps({
    "title": "Section 8 Notes: Practice Papers",
    "summary": "Notes for the PowerPoint for IGCSE ICT practice papers: a time plan with two minutes for each mark, the final check, and which PowerPoint button goes with each exam word.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-8.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
