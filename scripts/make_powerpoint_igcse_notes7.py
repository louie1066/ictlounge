"""Builds content/powerpoint-igcse/notes-7.json (PowerPoint for IGCSE ICT, Section 7 notes). Run: python3 scripts/make_powerpoint_igcse_notes7.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them. Print and show settings are not in the slides, so these tasks change timings, notes, hidden slides or pictures."""
import json

from make_powerpoint_igcse_section7 import (CAVE, CHESS, CINEMA, HAND, LOOP, LOOPS, NOTES, PC, PRINT, REM, ROBOT, SEA, SHOT, SHOW, SWEETS, T, TIME, TIMES, TIP_AFTER, TIP_EVERY, TIP_HIDDEN, TIP_PAPER, TIP_SHOT, TIP_WHO, WHICH,
                                            deck, img, pic, slide, timed)


def terms(*w):
    return [{"term": x, "say": T[x]} for x in w]


def task(level, title, html, starter, solution, explain):   # solution: a finished deck
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": solution, "explain": explain}


def page(title, *pics):
    return {"layout": "only", "title": title, **({"pics": list(pics)} if pics else {})}


C = []
C.append({
    "id": "how-it-runs", "lesson": "presenter-controlled-or-looped", "title": "Presenter controlled or looped",
    "intro": "<p>Read the task and look for the purpose. Is somebody there to speak?</p><ul><li><strong>Yes:</strong> presenter controlled. The speaker clicks. Notes help the speaker.</li><li><strong>No:</strong> a looped on-screen carousel. The slides change by themselves and start again.</li></ul>",
    "terms": terms("Purpose", "Presenter controlled", "Looped on-screen carousel"),
    "steps": ["Find the words in the task that say where the show runs.", "Is there a speaker? Choose <strong>Presented by a speaker</strong>, with no loop.", "Is nobody there? Give every slide a time and choose the loop."],
    "powerpoint": WHICH, "excel": TIP_WHO, "images": [img("presenter-or-loop")],
    "example": {"title": "It runs by itself", "intro": "<p>Run the show and do nothing. Press <kbd>Esc</kbd> to stop it.</p>", "deck": deck(*timed(SWEETS, 2), tools=SHOW, setup={"lp": True}),
                "explain": ["Each slide stays for 2 seconds.", "After the last slide, the first one comes back.", "This is right for a shop window, and wrong for a talk."]},
    "mistakes": [{"wrong": "Making a loop for a talk", "why": "The slides go on while the speaker is still talking.", "right": "Presenter controlled: the speaker clicks"}],
    "practice": [
        task("Easy", "Help the speaker", "<p>Priya gives this talk. Add these notes to slide 2: <strong>Show the bottle.</strong></p>", deck(*SEA, tools=[*SHOW, "notes"], at=2), deck(SEA[0], {**SEA[1], "notes": "Show the bottle."}, SEA[2]), "<p>The notes go in the box under the slide.</p>"),
        task("Medium", "No clock for a talk", "<p>These slides change by themselves, but there is a speaker. Take the time away from <strong>every</strong> slide. A click must change the slide.</p>", deck(*timed(SEA, 3), tools=TIME), deck(*SEA), "<p>Tick On Mouse Click, take the tick away from After, then Apply To All.</p>")],
    "remember": REM[1]})
C.append({
    "id": "timings", "lesson": "slide-timings", "title": "Slide timings",
    "intro": "<p>The Transitions tab has two boxes with seconds.</p><ul><li><strong>Duration:</strong> how fast the slide comes in.</li><li><strong>After:</strong> how long the slide stays.</li></ul>",
    "terms": terms("Slide timing", "On Mouse Click", "After"),
    "steps": ["Open the <strong>Transitions</strong> tab.", "Take the tick away from <strong>On Mouse Click</strong>.", "Tick <strong>After</strong> and type the time, such as 00:08.", "Click <strong>Apply To All</strong>.", "Look at every slide: does it have the time?"],
    "powerpoint": TIMES, "excel": TIP_AFTER, "images": [img("duration-and-after")],
    "example": {"title": "A time under each slide", "intro": "<p>Look at the small slides, then run the show.</p>", "deck": deck(*timed(CINEMA[:1], 4), *timed(CINEMA[1:], 2), tools=TIME),
                "explain": ["Slide 1 stays for 4 seconds.", "The others stay for 2 seconds.", "A click does nothing, because On Mouse Click is off."]},
    "mistakes": [{"wrong": "Typing 8 in Duration", "why": "The transition takes 8 seconds, and the slide still waits for a click.", "right": "Type 8 in After"}],
    "practice": [
        task("Easy", "Five seconds", "<p>Every slide changes by itself after <strong>5 seconds</strong>. A click may change it too, so leave On Mouse Click on.</p>", deck(*CINEMA, tools=TIME), deck(*timed(CINEMA, 5, nc=False)), "<p>Tick After, type 5, then Apply To All.</p>"),
        task("Medium", "Only the clock", "<p>Every slide changes after <strong>8 seconds</strong>, and <strong>not</strong> on a click.</p>", deck(*SWEETS, tools=TIME), deck(*timed(SWEETS, 8)), "<p>Take the tick away from On Mouse Click before you click Apply To All.</p>")],
    "remember": REM[2]})
C.append({
    "id": "the-loop", "lesson": "a-looped-carousel", "title": "A looped carousel",
    "intro": "<p>Timings bring the show to the last slide. The loop brings it back to the first one. You need both.</p>",
    "terms": terms("Set Up Slide Show", "Loop continuously until 'Esc'", "Browsed at a kiosk"),
    "steps": ["Give every slide a time.", "Choose <strong>Slide Show</strong> &gt; <strong>Set Up Slide Show</strong>.", "Tick <strong>Loop continuously until 'Esc'</strong>, or choose <strong>Browsed at a kiosk</strong>.", "Leave <strong>Using timings, if present</strong> on, and click <strong>OK</strong>.", "Run the show until slide 1 comes back."],
    "powerpoint": LOOP, "excel": TIP_EVERY, "images": [img("a-loop-needs-two-things")],
    "example": {"title": "Turn the loop on", "intro": "<p>The times are there, but the show ends. Turn on the loop in <strong>Set Up Slide Show</strong> and run it again.</p>", "deck": deck(*timed(SWEETS, 2), tools=LOOPS),
                "explain": ["Without the loop, the show ends after slide 4.", "With the loop, slide 1 comes back.", "A kiosk show also stops listening to clicks."]},
    "mistakes": [{"wrong": "One slide has no time", "why": "The show waits there for a click, and nobody is there.", "right": "Check the time under every slide"}],
    "practice": [
        task("Easy", "The missing time", "<p>Slide 2 has no time. Give it <strong>4 seconds</strong>, not on a click, like the others.</p>", deck(*timed(ROBOT[:1], 4), ROBOT[1], *timed(ROBOT[2:], 4), tools=LOOPS, setup={"lp": True}, at=2), deck(*timed(ROBOT, 4)), "<p>Apply To All also works, because all the slides need the same time.</p>"),
        task("Medium", "Slower, please", "<p>People cannot read this carousel. Make every slide stay for <strong>6 seconds</strong>, not on a click.</p>", deck(*timed(CINEMA, 1), tools=LOOPS, setup={"t": "kiosk", "lp": True}), deck(*timed(CINEMA, 6)), "<p>Change one slide, then Apply To All.</p>")],
    "remember": REM[3]})
C.append({
    "id": "handouts", "lesson": "handouts-two-slides-to-a-page", "title": "Handouts",
    "intro": "<p>A handout is for the audience. The task says how many slides go on each page, and if the page is portrait or landscape.</p>",
    "terms": terms("Print Layout", "2 Slides", "Portrait", "Landscape"),
    "steps": ["Press <kbd>Ctrl</kbd> + <kbd>P</kbd>.", "Click the box with <strong>Full Page Slides</strong>.", "Under <strong>Handouts</strong>, choose <strong>2 Slides</strong>.", "Choose <strong>Portrait Orientation</strong>.", "Turn the pages of the preview, then print."],
    "powerpoint": HAND, "excel": TIP_PAPER, "images": [img("three-print-layouts")],
    "example": {"title": "Try the layouts", "intro": "<p>Click <strong>Print</strong> and choose each layout once. Count the pages.</p>", "deck": deck(*CAVE, tools=PRINT[:2]),
                "explain": ["Four slides make 4 full pages.", "With 2 slides to a page, they make 2 pages.", "Only 3 Slides has lines for writing."]},
    "mistakes": [{"wrong": "Choosing 3 Slides because it looks nice", "why": "The task says 2 slides to a page.", "right": "Choose the number in the task"}],
    "practice": [
        task("Easy", "Fewer pages", "<p>A handout with 2 slides to a page should have only <strong>2 pages</strong>. Hide the slide <strong>Answers for the teacher</strong>, so that 4 slides are left.</p>", deck(*CHESS, tools=PRINT, at=4), deck(*CHESS[:3], {**CHESS[3], "hidden": True}, CHESS[4]), "<p>Open Print after that, and turn off Print Hidden Slides to see the 2 pages.</p>"),
        task("Medium", "All of them", "<p>The slide <strong>In the cave</strong> is hidden, but it must be in the show and in the handout. Unhide it.</p>", deck(*CAVE[:2], {**CAVE[2], "hidden": True}, CAVE[3], tools=PRINT, at=3), deck(*CAVE), "<p>The same button hides a slide and brings it back.</p>")],
    "remember": REM[4]})
C.append({
    "id": "notes-pages", "lesson": "notes-pages-and-hidden-slides", "title": "Notes pages, and no hidden slides",
    "intro": "<p>For the notes of one slide, you need the layout <strong>Notes Pages</strong> and the <strong>number</strong> of the slide. For everything without the hidden slides, turn off <strong>Print Hidden Slides</strong>.</p>",
    "terms": terms("Custom Range", "Print Hidden Slides"),
    "steps": ["Type the notes first. Check every word.", "Press <kbd>Ctrl</kbd> + <kbd>P</kbd>.", "Type the number of the slide in the <strong>Slides</strong> box.", "Choose <strong>Notes Pages</strong> and look at the preview.", "For the handout, go back to <strong>Print All Slides</strong> and turn off <strong>Print Hidden Slides</strong>."],
    "powerpoint": NOTES, "excel": TIP_HIDDEN, "images": [img("notes-and-hidden-slides")],
    "example": {"title": "Look for the hidden slide", "intro": "<p>Click <strong>Print</strong>. Turn <strong>Print Hidden Slides</strong> off and on, and count the pages.</p>", "deck": deck(CHESS[0], {**CHESS[1], "notes": "Show the board."}, {**CHESS[3], "hidden": True}, CHESS[4], tools=PRINT),
                "explain": ["Slide 3 is hidden in the show.", "On paper it is there, until you turn it off.", "In the preview, the number 3 is then missing."]},
    "mistakes": [{"wrong": "Printing notes pages of all the slides", "why": "The task asked for one slide only.", "right": "Type its number in the Slides box"}],
    "practice": [
        task("Easy", "Exact notes", "<p>Add these notes to slide 3: <strong>Move a real knight.</strong></p>", deck(*CHESS, tools=PRINT, at=3), deck(*CHESS[:2], {**CHESS[2], "notes": "Move a real knight."}, *CHESS[3:]), "<p>Copy the capital letter and the full stop too.</p>"),
        task("Medium", "Notes and hide", "<p>Add the notes <strong>Count aloud.</strong> to slide 2, and hide slide 4.</p>", deck(*CAVE, tools=PRINT, at=2), deck(CAVE[0], {**CAVE[1], "notes": "Count aloud."}, CAVE[2], {**CAVE[3], "hidden": True}), "<p>Open each slide first, then change it.</p>")],
    "remember": REM[5]})
C.append({
    "id": "evidence", "lesson": "the-evidence-document", "title": "The Evidence Document",
    "intro": "<p>Some settings do not show on a slide. You prove them with a screenshot. Two questions decide the mark:</p><ul><li>Does it show the setting?</li><li>Can the examiner read it?</li></ul>",
    "terms": terms("Evidence Document", "Screenshot", "Readable"),
    "steps": ["Type your name, centre number and candidate number first.", "Open the box with the setting, and choose the setting.", "Take a screenshot of this box, before you click OK.", "Paste it in the Evidence Document under the right step number.", "Make it big enough to read, with a corner handle."],
    "powerpoint": SHOT, "excel": TIP_SHOT, "images": [img("good-and-bad-evidence")],
    "example": {"title": "Good evidence", "intro": "<p>Each slide stands for one page of the document.</p>", "deck": deck(page("Step 9: loop", pic("shotsetup", 6.94, 5.25, 20, 12.5, alt="The Set Up Show box with the loop ticked")), tools=["show"]),
                "explain": ["The step number is there.", "You can see the box and the tick.", "The words are easy to read."]},
    "mistakes": [{"wrong": "A screenshot of the slide", "why": "It does not show the setting.", "right": "A screenshot of the box with the setting"}],
    "practice": [
        task("Easy", "Your details", "<p>Finish the lines: the name is <strong>Zoe Lim</strong> and the centre number is <strong>ZZ003</strong>.</p>", deck(slide("Evidence Document", "Name:", "Centre number:"), tools=["show"]), deck(slide("Evidence Document", "Name: Zoe Lim", "Centre number: ZZ003")), "<p>Type one space after each colon.</p>"),
        task("Medium", "The wrong picture", "<p>This page should prove the <strong>loop</strong>, and nothing else. One of the two screenshots shows only a slide. Delete that one.</p>", deck(page("Step 9: loop", pic("shotslide", 1.5, 7, 14.4, 9, alt="A slide"), pic("shotsetup", 17.5, 7, 14.4, 9, alt="The Set Up Show box")), tools=["show", "pic", "size", "place"]), deck(page("Step 9: loop", pic("shotsetup", 17.5, 7, 14.4, 9, alt="The Set Up Show box"))), "<p>Click the screenshot and press Delete.</p>")],
    "remember": REM[6]})

(PC / "notes-7.json").write_text(json.dumps({
    "title": "Section 7 Notes: Showing and Printing",
    "summary": "Detailed notes for PowerPoint for IGCSE ICT Section 7: presenter controlled and looped shows, slide timings, handouts, notes pages, hidden slides and the Evidence Document, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-7.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
