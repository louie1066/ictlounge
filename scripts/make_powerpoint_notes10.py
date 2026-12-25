"""Builds content/powerpoint-course/notes-10.json (PowerPoint Basic, Section 10 notes). Run: python3 scripts/make_powerpoint_notes10.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_notes2 import task
from make_powerpoint_section1 import ADD, PC, deck, first, img, slide
from make_powerpoint_section2 import LAYOUT, only, two
from make_powerpoint_section4 import THEME, dress
from make_powerpoint_section5 import pic
from make_powerpoint_section6 import ALIGN, SPACE
from make_powerpoint_section7 import CHART, chart
from make_powerpoint_section8 import mv
from make_powerpoint_section10 import COPY, REM, T, go, step


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


C = []
SWAP = [first("Our Book Swap", "By Nina"), slide("Why swap books?", "You save money", "You find new stories"), slide("How it works", "Bring one book", "Take one book"), slide("My favourite sandwich", "Cheese and tomato"), slide("Come on Friday at three", "In the library", "Bring a friend")]
GOOD = [s for s in SWAP if s is not SWAP[3]]
C.append({
    "id": "plan-your-talk", "lesson": "plan-your-talk", "title": "Plan your talk",
    "intro": "<p>Think about your <strong>audience</strong> before you think about slides. What do they know already? What do they need?</p><p>Then write your <strong>message</strong> in one sentence. Every slide should help it. The last slide asks people to do something.</p>",
    "terms": terms("Message", "Storyboard", "Call to action"),
    "steps": ["Write down who your audience is.", "Write your message in one sentence.", "Draw a small box on paper for each slide.", "Take out every box that does not help the message.", "End with a call to action: what, when and where."],
    "powerpoint": {**ADD, "note": "Do this after your storyboard is ready. " + ADD.get("note", "")}, "images": [img("one-message-for-the-whole-talk"), img("a-storyboard-on-paper")],
    "example": {"title": "A talk with one message", "intro": "<p>Nina\u2019s message is: <strong>come and swap a book on Friday</strong>. Click through the slides. How does each one help the message?</p>",
                "deck": deck(*GOOD, tools=["show"]),
                "explain": ["Slide 2 gives people a reason to come.", "Slide 3 shows that it is easy.", "Slide 4 is the call to action. It says when and where."]},
    "mistakes": [{"wrong": "Opening PowerPoint before you know your message", "why": "You make nice slides that do not fit together.", "right": "Message first, then a storyboard, then slides"}, {"wrong": "Ending with a slide that says only The end", "why": "People do not know what to do now.", "right": "End with a call to action"}],
    "practice": [
        task("Easy", "One slide too many", "<p>Slide 4 does not help Nina\u2019s message. Delete it.</p>", deck(*SWAP, at=4, tools=["delete"]), GOOD, "<p>The sandwich may be very good, but it has nothing to do with books.</p>"),
        task("Medium", "A better ending", "<p>Change the last slide into a call to action. The title is <strong>Come on Friday at three</strong>. The two points are <strong>In the library</strong> and <strong>Bring a friend</strong>.</p>", deck(*GOOD[:3], slide("The end", "Thank you"), at=4, tools=[]), GOOD, "<p>Now people know what to do, when and where. You can say thank you with your voice.</p>")],
    "remember": REM[1]})

KITE = [first("Fly a Kite", "By Ivan"), slide("What you need", "A kite", "Some wind"), slide("Where to go", "A big field", "No trees")]
C.append({
    "id": "build-your-slides", "lesson": "build-your-slides", "title": "Build your slides",
    "intro": "<p>Go through your talk three times: first the <strong>titles</strong>, then the <strong>layouts and points</strong>, and last the <strong>theme</strong>.</p><p>The first version is only a <strong>draft</strong>. It does not have to be perfect.</p>",
    "terms": terms("Draft"),
    "steps": ["Add your slides and type all the titles.", "Read the titles. Move or delete slides until the order is right.", "Choose a layout for each slide.", "Type two or three short points.", "Choose one theme for the whole talk."],
    "powerpoint": {**LAYOUT, "note": LAYOUT["note"] + " For the theme, choose <strong>Design &gt; Themes</strong>. " + THEME["note"]}, "images": [img("titles-first-then-details"), img("which-layout-do-you-need")],
    "example": {"title": "Three rounds", "intro": "<p>The titles are ready. Type two points on slide 3. Then choose a theme for the whole talk.</p>",
                "deck": deck(KITE[0], KITE[1], slide("Where to go"), at=3, tools=["layout", "theme", "variant"]),
                "explain": ["With only titles, you can check the order in a few seconds.", "Two short points are enough for one idea.", "The theme changes every slide with one click."]},
    "mistakes": [{"wrong": "Making slide 1 perfect before you start slide 2", "why": "You may have to delete it later.", "right": "Type all the titles first"}, {"wrong": "Putting two ideas on one slide", "why": "People do not know which one you are talking about.", "right": "Give each idea its own slide"}],
    "practice": [
        task("Easy", "A place for the picture", "<p>There should be a picture beside these words. Give the slide the layout <strong>Two Content</strong>.</p>", deck(slide("My kite", "It is red", "It has a long tail"), tools=["layout"]), [two("My kite", ["It is red", "It has a long tail"])], "<p>The words went to the left box. The right box waits for the picture.</p>"),
        task("Medium", "The last round", "<p>Type the points <strong>A big field</strong> and <strong>No trees</strong> on slide 3. Then give every slide the theme <strong>Sunset</strong>.</p>", deck(KITE[0], KITE[1], slide("Where to go"), at=3, tools=["theme"]), dress("th:sunset", *KITE), "<p>First the words and then the look, so you see at once if the words fit.</p>")],
    "remember": REM[2]})

WALKERS = [("", "Children"), ("Monday", "12"), ("Tuesday", "8"), ("Friday", "15")]
crooked = [step(3, "Mix", 6.6), go(9.4, 8.2), step(12.4, "Bake", 8.6), go(20.2, 9), step(23.6, "Eat", 7.2)]
straight = [step(3, "Mix"), go(9.7), step(12.4 + 0.9, "Bake"), go(20), step(23.6, "Eat")]
C.append({
    "id": "add-a-picture-a-diagram-and-a-chart", "lesson": "add-a-picture-a-diagram-and-a-chart", "title": "A picture, a diagram or a chart",
    "intro": "<p>Choose what helps your audience:</p><ul><li>a <strong>picture</strong> shows what something looks like</li><li>a <strong>process diagram</strong> shows steps in order</li><li>a <strong>chart</strong> compares numbers</li></ul><p>Say where your numbers come from. A small text box under the chart is enough.</p>",
    "terms": terms("Process diagram", "Source"),
    "steps": ["Ask what the slide should show.", "Insert the picture, the shapes or the chart.", "For a diagram: Align Middle, Distribute Horizontally, then Group.", "For a chart: type your own numbers and a clear title.", "Write alt text, and write the source of your numbers."],
    "powerpoint": {**ALIGN, "note": ALIGN["note"] + " " + SPACE["note"] + " For a chart, choose <strong>Insert &gt; Chart</strong>. " + CHART["note"]}, "images": [img("picture-diagram-or-chart"), img("a-process-diagram"), img("a-number-with-its-source")],
    "example": {"title": "Line it up", "intro": "<p>Select all the boxes and arrows. Click <strong>Align Middle</strong>, then <strong>Distribute Horizontally</strong>, then <strong>Group</strong>.</p>",
                "deck": deck(only("How to make a cake", pics=crooked), tools=["draw"]),
                "explain": ["Align Middle puts everything in one row.", "Distribute Horizontally makes the gaps equal.", "After Group, you can move the whole diagram with one drag."]},
    "mistakes": [{"wrong": "Leaving the sample numbers in a chart", "why": "People see numbers that mean nothing.", "right": "Delete the rows and columns that you do not need"}, {"wrong": "Showing numbers without a source", "why": "People cannot know if they are true.", "right": "Write who counted, and when"}],
    "practice": [
        task("Easy", "A picture for the title", "<p>Insert the <strong>Apple</strong> in the empty box. Give it the alt text <strong>A red apple</strong>.</p>", deck(two("Eat more fruit", ["Fresh every day", "Good for a snack"]), tools=["picture"]), [two("Eat more fruit", ["Fresh every day", "Good for a snack"], pics=[pic("apple", "body2", alt="A red apple")])], "<p>The picture fills the box, and the words stay easy to read.</p>"),
        task("Medium", "Your own numbers", "<p>Type the last number: <strong>15</strong> children walked to school on <strong>Friday</strong>. Then give the chart the title <strong>Children who walked to school</strong>.</p>", deck(only("Who walks to school?", pics=[chart(*WALKERS[:3], ("Friday", "3"), leg=False, alt="Column chart: most children walked on Friday")]), tools=["cdata", "celems"]),
             [only("Who walks to school?", pics=[chart(*WALKERS, title="Children who walked to school", leg=False, alt="Column chart: most children walked on Friday")])], "<p>The column for Friday is now the tallest, and the alt text is true.</p>")],
    "remember": REM[3]})

SHOW = [first("Our School Band", "By Leila"), slide("We need you", "No experience needed", "We have spare drums"), slide("Come on Tuesday", "Room 6 at three")]
SV = {"folders": ["Documents", "USB stick"], "name": "school-band"}
C.append({
    "id": "check-practise-and-share", "lesson": "check-practise-and-share", "title": "Check, practise and share",
    "intro": "<p>Use a <strong>checklist</strong>, so that you do not forget anything:</p><ul><li>spelling, slide titles and alt text</li><li>one theme, slide numbers, one calm transition</li><li>short notes for each slide</li></ul><p>Then practise with somebody who listens. Ask what your message was. If they do not know, change your talk.</p>",
    "terms": terms("Checklist", "Feedback", "Backup copy"),
    "steps": ["Press <kbd>F7</kbd> for the spelling, and read every slide yourself.", "Click <strong>Review</strong>, then <strong>Check Accessibility</strong>.", "Write your notes and practise out loud.", "Ask for feedback and make your changes.", "Save the .pptx file, a backup copy and, last of all, the PDF."],
    "powerpoint": COPY, "images": [img("the-last-checklist"), img("one-file-and-a-backup-copy")],
    "example": {"title": "Two places are safer than one", "intro": "<p>Click <strong>Save</strong> and save the talk in <strong>Documents</strong>. Then click <strong>Save As</strong> and save it with the same name in <strong>USB stick</strong>.</p>",
                "deck": deck(*SHOW, tools=["show"], save=SV),
                "explain": ["The first copy is on your computer.", "The second copy is your backup copy.", "If you change the slides, save both again."]},
    "mistakes": [{"wrong": "Trusting only the red lines", "why": "A real word in the wrong place may have no red line.", "right": "Read every slide slowly"}, {"wrong": "Keeping the backup copy in the same folder", "why": "If the laptop breaks, both copies are gone.", "right": "Keep it in another place"}],
    "practice": [
        task("Easy", "Read it slowly", "<p>One word on slide 2 is wrong, but it has no red line. Correct it.</p>", deck(SHOW[0], slide("We need you", "No experience needed", "We have spear drums"), SHOW[2], at=2, tools=[]), SHOW, "<p>A spear is something else! The right word is <strong>spare</strong>.</p>"),
        task("Medium", "Finish Leila\u2019s talk", "<p>Give every slide the transition <strong>Fade</strong>. Then write the note <strong>Play the drum</strong> for slide 2.</p>", deck(*SHOW, at=2, tools=["notes", "transitions"]), [{**s, "mov": mv("fade", 0.7), **({"notes": "Play the drum"} if k == 1 else {})} for k, s in enumerate(SHOW)], "<p>Apply To All gives the transition to every slide. Notes belong to only one slide.</p>")],
    "remember": REM[4]})

(PC / "notes-10.json").write_text(json.dumps({
    "title": "Section 10 Notes: Final Project",
    "summary": "Detailed notes for PowerPoint Basic Section 10: plan a talk with one message, build the slides in three rounds, choose a picture, a diagram or a chart, and check, practise and share your talk, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-10.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
