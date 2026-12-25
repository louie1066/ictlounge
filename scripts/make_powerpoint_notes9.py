"""Builds content/powerpoint-course/notes-9.json (PowerPoint Basic, Section 9 notes). Run: python3 scripts/make_powerpoint_notes9.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_notes2 import task
from make_powerpoint_section1 import PC, deck, first, img, slide
from make_powerpoint_section2 import only
from make_powerpoint_section5 import pic
from make_powerpoint_section6 import sh
from make_powerpoint_section9 import CHECK, COACH, FOOT, LASER, NOTES, NUMBER, ORDER, PAGES, PDF, PRINT, PV, REH, REM, T, TITLE


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def footed(slides, words=""):   # slide numbers (and a footer) on every slide after the title slide
    return [s if s["layout"] == "title" else {**s, "number": True, **({"footer": words} if words else {})} for s in slides]


C = []
TEA = slide("Make mint tea", "Fresh mint leaves", "Hot water", "Wait five minutes")
C.append({
    "id": "speaker-notes", "lesson": "speaker-notes", "title": "Speaker notes",
    "intro": "<p>The slide is for your audience. The <strong>notes</strong> are for you. They are under the slide while you work, and your audience does not see them in the slide show.</p><p>Write short <strong>cues</strong>. If you write every word, you will read and not look up.</p>",
    "terms": terms("Speaker notes", "Cue"),
    "steps": ["Open the slide.", "Click <strong>Notes</strong> at the bottom of the window if you do not see the Notes pane.", "Click under the slide, where it says <strong>Click to add notes</strong>.", "Type three or four cues, each on its own line."],
    "powerpoint": NOTES, "images": [img("words-on-the-slide-and-in-the-notes"), img("script-or-short-cues")],
    "example": {"title": "Three kinds of cue", "intro": "<p>Read the notes under the slide. Then add one more cue of your own.</p>",
                "deck": deck({**TEA, "notes": "Show the leaves.\nAsk: who likes mint?\nStory: my grandmother's garden"}, tools=["notes"]),
                "explain": ["The first cue is a thing to show.", "The second one is a question for the audience.", "The third one brings back a whole story with a few words."]},
    "mistakes": [{"wrong": "Typing the whole talk on the slide", "why": "People read it and do not listen to you.", "right": "A few words on the slide, cues in the notes"}, {"wrong": "Writing every word in the notes", "why": "You look down and read.", "right": "Write only cues"}],
    "practice": [
        task("Easy", "Add a cue", "<p>Write the cue <strong>Show the cup</strong> in the notes.</p>", deck(TEA, tools=["notes"]), [{**TEA, "notes": "Show the cup"}], "<p>The slide did not change, so nobody else sees your cue.</p>"),
        task("Medium", "From the slide to the notes", "<p>The last line on the slide is a story. Take it away from the slide, and write a short cue about it in the notes.</p>", deck(slide("My first cake", "Flour and eggs", "Forty minutes in the oven", "I forgot the sugar and my brother gave his piece to the dog"), tools=["notes"]),
             [slide("My first cake", "Flour and eggs", "Forty minutes in the oven", notes="Story: no sugar, and the dog")], "<p>Now you can tell the story, and people hear it for the first time.</p>")],
    "remember": REM[1]})
SHELF = [first("Build a Bookshelf", "By Marta"), slide("What you need", "Three boards", "A box of screws"), slide("What you do", "Measure twice", "Cut once"), slide("The last step", "Paint it")]
C.append({
    "id": "slide-numbers-and-footers", "lesson": "slide-numbers-and-footers", "title": "Slide numbers and footers",
    "intro": "<p>A <strong>slide number</strong> helps people to ask about a slide. PowerPoint changes it for you when a slide moves.</p><p>A <strong>footer</strong> has a few small words, such as the name of the talk. You turn both on in the same box.</p>",
    "terms": terms("Slide number", "Footer", "Header & Footer box", "Don\u2019t show on title slide"),
    "steps": ["Click <strong>Insert</strong>, then <strong>Slide Number</strong> or <strong>Header &amp; Footer</strong>.", "Tick <strong>Slide number</strong>.", "Tick <strong>Footer</strong> and type the words.", "Tick <strong>Don\u2019t show on title slide</strong>.", "Click <strong>Apply to All</strong>."],
    "powerpoint": {**NUMBER, "note": NUMBER["note"] + " " + FOOT["note"] + " " + TITLE["note"]}, "images": [img("the-footer-and-the-slide-number"), img("typed-number-or-slide-number")],
    "example": {"title": "Numbers that move with you", "intro": "<p>Look at the bottom of the slide. Then click <strong>Move down</strong> and look at the number again.</p>",
                "deck": deck(*footed(SHELF, "Build a Bookshelf"), at=2, tools=["footer", "move"]),
                "explain": ["The footer is in the middle, and the number is on the right.", "The title slide has neither, because it does not need them.", "After the move, the number is still right."]},
    "mistakes": [{"wrong": "Typing a number in a text box", "why": "It stays the same when the slide moves.", "right": "Insert > Slide Number"}, {"wrong": "Clicking Apply when you want every slide", "why": "Only the open slide changes.", "right": "Click Apply to All"}],
    "practice": [
        task("Easy", "Add the numbers", "<p>Give every slide a number, but not the title slide.</p>", deck(*SHELF, at=2, tools=["footer"]), footed(SHELF), "<p>The first number that people see is 2, because it is the second slide.</p>"),
        task("Medium", "Add a footer", "<p>Add the footer <strong>Build a Bookshelf</strong> to all the slides after the title slide. Keep the numbers.</p>", deck(*footed(SHELF), at=2, tools=["footer"]), footed(SHELF, "Build a Bookshelf"), "<p>Leave the tick at Slide number. The box changes both things at the same time.</p>")],
    "remember": REM[2]})
LABEL, DOG = sh("text", 18, 14.8, 12, text="Max on the beach", ts=24), pic("dog", x=18, y=7, w=12, alt="A brown dog with a blue collar")
owl = lambda alt="": pic("owl", x=20, y=6.5, w=10, alt=alt)
C.append({
    "id": "the-final-check", "lesson": "the-final-check", "title": "The final check",
    "intro": "<p>Do four checks before you present: the <strong>spelling</strong>, the <strong>slide titles</strong>, the <strong>alt text</strong> and the <strong>reading order</strong>.</p><p>The Accessibility Checker helps with the last three. It cannot find a wrong date or a wrong word, so read your slides too.</p>",
    "terms": terms("Accessibility Checker", "Reading order", "Reading Order pane"),
    "steps": ["Press <kbd>F7</kbd> for the spelling.", "Click <strong>Review</strong>, then <strong>Check Accessibility</strong>.", "Click each problem and repair it.", "Open the <strong>Reading Order</strong> pane for slides with pictures and text boxes.", "Run the slide show and read every slide aloud."],
    "powerpoint": {**CHECK, "note": CHECK["note"] + " " + ORDER["note"]}, "images": [img("four-checks-before-you-present"), img("reading-order-one-two-three")],
    "example": {"title": "Three problems", "intro": "<p>Click <strong>Check Accessibility</strong> and repair what it finds.</p>",
                "deck": deck(first("Animals at Night", "By Leo"), slide("", "Owls hunt in the dark", pics=[owl()]), only("My dog", pics=[LABEL, DOG]), tools=["access", "alt", "reading"]),
                "explain": ["Slide 2 has no title, and its picture has no alt text.", "On slide 3, the label is read before the picture.", "When everything is repaired, the list is empty."]},
    "mistakes": [{"wrong": "Trusting the checker for everything", "why": "It does not know if your facts are right.", "right": "Read your slides yourself too"}, {"wrong": "Using the same title on two slides", "why": "People who use a screen reader cannot tell them apart.", "right": "Give every slide its own title"}],
    "practice": [
        task("Easy", "A missing title", "<p>Slide 2 has no title. Type <strong>The owl</strong>.</p>", deck(first("Animals at Night", "By Leo"), slide("", "It hunts in the dark"), at=2, tools=["access"]), [first("Animals at Night", "By Leo"), slide("The owl", "It hunts in the dark")], "<p>Now the slide has a name in the list of slides too.</p>"),
        task("Medium", "The picture first", "<p>Open <strong>Reading Order</strong>. Put <strong>Dog</strong> before the text box.</p>", deck(only("My dog", pics=[LABEL, DOG]), tools=["reading"]), [only("My dog", pics=[DOG, LABEL])], "<p>A screen reader now says the title, the alt text of the picture, and then the label.</p>")],
    "remember": REM[3]})
RAIN = [first("Why Does It Rain?", "By Nora", notes="Say hello. Hold up the cup."), slide("Water goes up", "The sun warms the water", "Some of it goes into the air", notes="Ask: where does a puddle go?"), slide("Clouds", "Tiny drops of water", notes="Tell them: a cloud is not smoke."), slide("Water comes down", "Drops get big", "They fall as rain", notes="Ask for questions.")]
C.append({
    "id": "presenter-view", "lesson": "presenter-view", "title": "Presenter view",
    "intro": "<p><strong>Presenter view</strong> is a screen for the speaker. You see the slide, the next slide, your notes and a timer. The big screen shows only the slide.</p><p>These keys work in the slide show too:</p><ul><li><kbd>B</kbd>: black screen, and back again.</li><li>A number, then <kbd>Enter</kbd>: go to that slide.</li><li><kbd>Esc</kbd>: end the show.</li></ul>",
    "terms": terms("Presenter view", "Black screen", "Laser pointer", "See all slides"),
    "steps": ["Tick <strong>Use Presenter View</strong> on the <strong>Slide Show</strong> tab.", "Connect the second screen and start the show.", "Check that your notes are on your screen and not on the big one.", "Press <kbd>B</kbd> when people should look at you.", "Type a number and press <kbd>Enter</kbd> to jump to a slide."],
    "powerpoint": {**PV, "note": PV["note"] + " For the laser pointer, press <kbd>Ctrl</kbd> + <kbd>L</kbd>."}, "images": [img("your-screen-and-the-big-screen"), img("useful-keys-in-the-show")],
    "example": {"title": "Be the speaker", "intro": "<p>Click <strong>Presenter View</strong>. Go through the talk, use the black screen once, and jump back to slide 2.</p>",
                "deck": deck(*RAIN, tools=["presenter", "notes"]),
                "explain": ["The notes change with each slide.", "The black screen hides the slide, not your notes.", "See all slides shows small pictures of the slides. Click one to go there."]},
    "mistakes": [{"wrong": "Typing your notes in a text box on the slide", "why": "Everybody can read them.", "right": "Use the Notes pane"}, {"wrong": "Pressing Esc to hide the slide", "why": "That ends the show, and people see your PowerPoint window.", "right": "Press B"}],
    "practice": [
        task("Easy", "Notes for the speaker", "<p>Write the note <strong>Smile</strong> for slide 1. Then open Presenter view and find it.</p>", deck(first("Good Morning", "By Nora"), RAIN[2], tools=["notes", "presenter"]), [first("Good Morning", "By Nora", notes="Smile"), RAIN[2]], "<p>Only you see it. On the big screen there is only the title.</p>"),
        task("Medium", "Not for the audience", "<p>Delete the text box on this slide. Write its words in the notes. Then look at the slide in Presenter view.</p>", deck(slide("Clouds", "Tiny drops of water", pics=[sh("text", 3, 14, 20, text="Speak slowly here", ts=24)]), tools=["place", "notes", "presenter"]), [slide("Clouds", "Tiny drops of water", notes="Speak slowly here")], "<p>You still see the words, but nobody else does.</p>")],
    "remember": REM[4]})
BIKE = [first("Mend a Flat Tyre", "By Ivan"), slide("Take off the wheel", "Turn the bike over"), slide("Find the hole", "Put the tube in water", "Look for bubbles"), slide("Look for bubbles", "They show you the hole"), slide("Put on a patch", "Wait until the glue is dry")]
C.append({
    "id": "practise-your-talk", "lesson": "practise-your-talk", "title": "Practise your talk",
    "intro": "<p>Say your whole talk <strong>out loud</strong> before the real day. <strong>Rehearse Timings</strong> shows how long each slide takes.</p><p>Is it too long? Take something out. If you talk faster, people cannot follow you.</p>",
    "terms": terms("Rehearse", "Rehearse Timings", "Pace", "Filler word"),
    "steps": ["Click <strong>Slide Show</strong>, then <strong>Rehearse Timings</strong>.", "Stand up and say the words for each slide.", "Click to go to the next slide.", "At the end, look at the time. Choose <strong>No</strong> if you want to change the slides yourself.", "Take out what repeats an idea, and practise again."],
    "powerpoint": {**REH, "note": REH["note"] + " <strong>Rehearse with Coach</strong> gives you tips about your voice. " + COACH["note"].split(". ", 1)[1]}, "images": [img("a-plan-for-five-minutes")],
    "example": {"title": "Time yourself", "intro": "<p>Click <strong>Rehearse Timings</strong> and explain each slide to somebody, or to your pet. Which slide took the longest?</p>",
                "deck": deck(*[s for s in BIKE if s is not BIKE[3]], tools=["rehearse"]),
                "explain": ["The first time shows this slide, and the second one the whole talk.", "The list at the end has a time for every slide.", "With No, the slides wait for you in the next show."]},
    "mistakes": [{"wrong": "Reading the slides in your head", "why": "You do not hear your pace or your filler words.", "right": "Say the words out loud"}, {"wrong": "Looking at the big screen while you talk", "why": "People see your back.", "right": "Look at a cue, look up, then talk"}],
    "practice": [
        task("Easy", "One slide too many", "<p>Slide 4 repeats what is on slide 3. Delete slide 4.</p>", deck(*BIKE, at=4, tools=["delete", "rehearse"]), [s for s in BIKE if s is not BIKE[3]], "<p>The talk is shorter, and nothing is missing.</p>"),
        task("Medium", "Points, not sentences", "<p>Change the two sentences into the points <strong>Wait ten minutes</strong> and <strong>Check it again</strong>.</p>", deck(slide("The last step", "You have to wait for ten minutes until the glue is really dry", "Then you should check the tyre again before you ride to school"), tools=[]), [slide("The last step", "Wait ten minutes", "Check it again")], "<p>You can say the rest. Now you do not have to read.</p>")],
    "remember": REM[5]})
MARKET = [first("Our Market Stall", "By Class 8"), slide("What we sell", "Plants", "Old books", notes="Show one plant."), slide("Where to find us", "Next to the clock tower", notes="Say it two times."), slide("Who can help?", "We need six people", notes="Give out the list.")]
SV = {"folders": ["Documents", "School"], "name": "market-stall"}
C.append({
    "id": "print-and-save-as-pdf", "lesson": "print-and-save-as-pdf", "title": "Print and save as PDF",
    "intro": "<p>Choose what to print for each person:</p><ul><li><strong>Handouts</strong> for your audience. The one with 3 slides has lines to write on.</li><li><strong>Notes Pages</strong> for you.</li></ul><p>A <strong>PDF</strong> is good for sharing. Keep the <strong>.pptx</strong> file too, because you need it for changes.</p>",
    "terms": terms("Print preview", "Handout", "Notes Pages", "PDF"),
    "steps": ["Click <strong>File</strong>, then <strong>Print</strong>.", "Under <strong>Settings</strong>, click <strong>Full Page Slides</strong> and choose a layout.", "Look at the preview, and print.", "For a PDF, click <strong>File</strong>, <strong>Export</strong>, <strong>Create PDF/XPS Document</strong>.", "After a change, make a new PDF."],
    "powerpoint": {**PRINT, "note": PRINT["note"] + " " + "To make a PDF: <strong>File</strong> &gt; <strong>Export</strong> &gt; <strong>Create PDF/XPS Document</strong>. " + PDF["note"]}, "images": [img("three-ways-to-print-slides"), img("pptx-or-pdf")],
    "example": {"title": "Look at the pages", "intro": "<p>Click <strong>Print</strong> and try the three layouts. How many pages does each one need? Then create a PDF.</p>",
                "deck": deck(*MARKET, tools=["print", "pdf"], save=SV),
                "explain": ["Full Page Slides needs four pages, one for each slide.", "The handout with 3 slides needs two pages.", "Notes Pages needs four pages. Your notes are under each slide."]},
    "mistakes": [{"wrong": "Keeping only the PDF", "why": "It is hard to change a PDF.", "right": "Keep the .pptx file and the PDF"}, {"wrong": "Giving your Notes Pages to the audience", "why": "The notes are for you.", "right": "Give them handouts"}],
    "practice": [
        task("Easy", "Change it, then share it", "<p>Change <strong>six</strong> people to <strong>eight</strong> on slide 4. Then create a new PDF.</p>", deck(*MARKET, at=4, tools=["pdf"], save=SV), [*MARKET[:3], {**MARKET[3], "body": ["We need eight people"]}], "<p>The old PDF does not change by itself, so you need a new one.</p>"),
        task("Medium", "A page for you", "<p>Slide 1 has no notes. Type <strong>Say who we are</strong>. Then click <strong>Print</strong>, choose <strong>Notes Pages</strong> and look at page 1.</p>", deck(*MARKET, tools=["notes", "print"]), [{**MARKET[0], "notes": "Say who we are"}, *MARKET[1:]], "<p>Your new note is under the slide on page 1.</p>")],
    "remember": REM[6]})

(PC / "notes-9.json").write_text(json.dumps({
    "title": "Section 9 Notes: Ready to Present",
    "summary": "Detailed notes for PowerPoint Basic Section 9: speaker notes, slide numbers and footers, the final check, Presenter view, practising with a timer, and printing handouts and saving as PDF, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-9.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
