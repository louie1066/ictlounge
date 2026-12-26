"""Builds content/powerpoint-igcse/section-7.json (PowerPoint for IGCSE ICT, Section 7 Showing and Printing). Run: python3 scripts/make_powerpoint_igcse_section7.py

Tasks are as in Section 1. Timings, Set Up Slide Show and printing: see part 7 at the top of js/powerpoint-igcse.js.
All data and tasks are original. Approved cards, Remember sentences and exam task: claude/powerpoint-igcse-sections-6-8-proposal.md.
Checked on 26 Dec 2026. Microsoft support: Transitions > Timing: clear On Mouse Click, tick After and type the time; Slide Show > Set Up Slide Show: Presented by a speaker, Browsed at a kiosk (chooses the loop by itself), Loop continuously until 'Esc';
File > Print > Settings: Custom Range such as 1,3,5-12, print layout, Handouts, orientation, and Print Hidden Slides only when there are hidden slides. Mark schemes: 0417/02 Oct/Nov 2025 (notes, handouts), syllabus 2026-2028 section 19."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_diagrams import ALT  # noqa: E402
from make_powerpoint_igcse_section1 import PC, lines  # noqa: E402
from make_powerpoint_igcse_section2 import same, saved, SAVE_IN  # noqa: E402
from make_powerpoint_igcse_section3 import pic  # noqa: E402
from make_powerpoint_section1 import chk, deck, first, slide  # noqa: E402

# Key word cards and Remember boxes, as Mark approved them (26 Dec 2026)
T = {
    "Presenter controlled": "A show where a person decides when the next slide comes.",
    "Looped on-screen carousel": "A show that runs by itself and starts again after the last slide.",
    "Purpose": "The reason for a presentation, such as to teach or to sell.",
    "Slide timing": "How many seconds a slide stays on the screen.",
    "On Mouse Click": "The slide changes when you click.",
    "After": "The setting that changes the slide by itself after the time you type.",
    "Set Up Slide Show": "The box where you choose how the show runs.",
    "Loop continuously until 'Esc'": "The setting that starts the show again after the last slide.",
    "Browsed at a kiosk": "A full-screen show that always loops, for a screen in a public place.",
    "Print Layout": "The choice of what is on each printed page: slides, notes pages or handouts.",
    "2 Slides": "The handout with two slides on each page.",
    "Portrait": "The page is taller than it is wide.",
    "Landscape": "The page is wider than it is tall.",
    "Custom Range": "The print setting where you type the numbers of the slides you want.",
    "Print Hidden Slides": "The setting that prints hidden slides too. Turn it off to leave them out.",
    "Evidence Document": "A document where you put screenshots that prove what you did.",
    "Screenshot": "A picture of what is on your screen.",
    "Readable": "Big and clear enough to read.",
}
REM = {
    1: ["If somebody speaks, choose presenter controlled.", "If nobody is there, choose a loop."],
    2: ["Duration is the speed of the transition.", "After is how long the slide stays."],
    3: ["A loop needs two things: a timing on every slide, and Loop continuously until 'Esc'."],
    4: ["Choose Handouts, 2 Slides and Portrait Orientation.", "Check the preview before you print."],
    5: ["For notes, choose Notes Pages and type the slide number.", "Then look: is Print Hidden Slides off?"],
    6: ["Put your name, centre number and candidate number in it first.", "Each screenshot must show the setting and be readable."],
}

# "In PowerPoint" and "Exam tip" boxes
WHICH = {"path": "Slide Show > Set Up Slide Show > Presented by a speaker", "note": "This is how a new presentation starts, so for a talk you often change nothing. Add <strong>notes</strong> for the speaker under the slide."}
TIMES = {"path": "Transitions > Timing > Advance Slide", "note": "Take the tick away from <strong>On Mouse Click</strong>. Tick <strong>After</strong> and type the time as minutes and seconds: <strong>00:08</strong> is 8 seconds. Then click <strong>Apply To All</strong>. Apply To All copies the transition too."}
LOOP = {"path": "Slide Show > Set Up Slide Show", "note": "Tick <strong>Loop continuously until 'Esc'</strong>, or choose <strong>Browsed at a kiosk (full screen)</strong>. A kiosk show always loops, and it does not listen to clicks. Leave Advance slides at <strong>Using timings, if present</strong>."}
HAND = {"path": "File > Print > Settings", "win": "Ctrl + P", "note": "Click the box that says <strong>Full Page Slides</strong>. Under <strong>Handouts</strong>, choose <strong>2 Slides</strong>. The orientation is in a box under it."}
NOTES = {"path": "File > Print > Settings", "win": "Ctrl + P", "note": "Type the number in the <strong>Slides</strong> box: the choice changes to <strong>Custom Range</strong>. Then choose <strong>Notes Pages</strong>. <strong>Print Hidden Slides</strong> is in the list of <strong>Print All Slides</strong>, and only when a slide is hidden."}
SHOT = {"win": "Windows + Shift + S", "mac": "Command + Shift + 4", "note": "Drag around the part that you need. On Windows, the picture is ready to paste with <kbd>Ctrl</kbd> + <kbd>V</kbd>. In PowerPoint and Word, you can also use <strong>Insert</strong> &gt; <strong>Screenshot</strong>."}
TIP_WHO = {"exam": True, "title": "Exam tip: look for the purpose", "note": "Words like <strong>a speaker</strong>, <strong>a talk</strong> or <strong>a meeting</strong> mean presenter controlled. Words like <strong>a shop window</strong>, <strong>a waiting room</strong> or <strong>runs all day</strong> mean a loop."}
TIP_AFTER = {"exam": True, "title": "Exam tip: two boxes with seconds", "note": "<strong>Duration</strong> and <strong>After</strong> are beside each other. If the task says how long each slide <strong>stays</strong>, use After."}
TIP_EVERY = {"exam": True, "title": "Exam tip: every slide", "note": "Click through all the thumbnails, or look at <strong>View</strong> &gt; <strong>Slide Sorter</strong>. The time is under each slide. One slide without a time stops the loop."}
TIP_PAPER = {"exam": True, "title": "Exam tip: read the layout in the task", "note": "<strong>Handouts with 2 slides to a page</strong> is not the same as 3 Slides, and not the same as two pages. Look at the preview: two slides, one above the other."}
TIP_HIDDEN = {"exam": True, "title": "Exam tip: count the slides", "note": "Seven slides and one of them is hidden? Then six slides are on the paper. Turn the pages in the preview and look for the hidden one."}
TIP_SHOT = {"exam": True, "title": "Exam tip: evidence that counts", "note": "The examiner sees only your screenshot. If the setting is not in it, or is too small to read, you can lose the mark, even when your work was right."}


def term(word):
    return {"word": word, "say": T[word]}


def img(name):
    return {"src": f"powerpoint-igcse/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def timing(label, **kw):
    return chk("timing", label, "{got}.", **kw)


def setup(label, **kw):
    return chk("setup", label, "{got}.", **{("is_" if k == "is_" else k): v for k, v in kw.items()})


def printed(label, is_, portrait=None, slides=None):
    return chk("printout", label, "{got}.", is_=is_, **({} if portrait is None else {"portrait": portrait}), **({} if slides is None else {"slides": slides}))


def notes(label, n, words):
    return chk("saynotes", label, "{got}.", slide=n, is_=words)


def hidden(label, *ns):
    return chk("hidden", label, "{got}.", slides=list(ns))


def readable(label, n, of):
    return chk("readable", label, "The screenshot {got}.", slide=n, of=of, min=20)


def timed(slides, af, nc=True, **skip):   # these slides, each with a time
    return [{**s, "mov": {**s.get("mov", {}), "af": af, **({"nc": True} if nc else {})}} for s in slides]


SHOW = ["show", "setup"]
TIME = ["show", "trans", "tdur", "tall", "ttime"]
LOOPS = [*TIME, "setup"]
PRINT = ["show", "print", "hide", "notes"]

# Decks (all made up)
SEA = [first("Save Our Sea Birds", "A talk by Priya"), slide("What is the problem?", "Birds eat small pieces of plastic", "They cannot feed their chicks"), slide("What can you do?", "Pick up three things on every walk", "Bring your own bottle")]
SWEETS = [first("Lemon Tree Sweet Shop", "Made by hand every morning"), slide("New this week", "Sour apple drops", "Ginger fudge"), slide("Try before you buy", "Ask for a free taste"), slide("Come in", "We are open until six")]
ROBOT = [first("Robot Club", "Build one with us"), slide("What we do", "We build small robots", "We race them in May"), slide("When we meet", "Thursday after school", "Room 12"), slide("Join today", "Write your name on the list")]
CINEMA = [first("Tonight at the Orchard Cinema", "Films under the stars"), slide("Seven o'clock", "The Paper Dragon"), slide("Nine o'clock", "Midnight Bakery"), slide("Keep warm", "Rent a blanket at the gate")]
CAVE = [first("Cave Walk Safety", "For new guides"), slide("Before you go", "Count your group", "Check every helmet"), slide("In the cave", "Stay on the path", "Never walk alone"), slide("After the walk", "Count your group again")]
CHESS = [first("Chess for Beginners", "Six short lessons"), slide("The board", "Eight rows of eight squares"), slide("How a knight moves", "Two squares, then one to the side"), slide("Answers for the teacher", "Move the knight first"), slide("Practise", "Play one game every day")]

# The exam task, as Mark approved it
POTTERY = [first("Blue Door Pottery Studio", "Make it with your own hands"), slide("What you can make", "A cup", "A bowl", "A small vase"), slide("Your first visit", "Wear old clothes", "We have an apron for you"), slide("Working with clay", "Wet your hands", "Press the clay gently"),
           slide("Kiln repairs", "The kiln is off until Friday", "Call the engineer"), slide("Prices", "One hour costs 12.00", "Clay is free"), slide("Visit us", "14 Harbour Lane", "Open from Tuesday to Sunday")]
SAY = "Show the group how to hold the clay."
SIX = [1, 2, 3, 4, 6, 7]
POTTERY_STEPS = ["[Hide slide 5]", f"[Notes of slide 4: {SAY}]", "[Print Notes Pages: slide 4, Portrait]", "[Print 2 Slides: all slides, Portrait, no hidden slides]", "[Timing of all slides: After 8 seconds, not On Mouse Click]", "[Set Up Slide Show: Presented by a speaker, Loop]"]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "presenter-controlled-or-looped", "title": "Presenter Controlled or Looped?",
        "summary": "Choose how a presentation runs: with a speaker, or by itself on a screen.",
        "steps": [
            {"type": "learn", "title": "Who changes the slide?",
             "html": "<p>There are two ways to show a presentation. The purpose tells you which one you need.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Purpose"), term("Presenter controlled"), term("Looped on-screen carousel")], "image": img("presenter-or-loop"), "powerpoint": WHICH,
             "cheat": [{"code": "Presenter controlled", "say": "Somebody speaks and clicks"}, {"code": "Looped on-screen carousel", "say": "Nobody is there. It runs by itself, again and again"}]},
            {"type": "quiz", "ask": "A museum wants slides on a screen near the door, all day. Nobody stands beside it. What fits?",
             "options": ["A looped on-screen carousel", "A presenter controlled show", "A handout", "Notes pages"],
             "answer": 0, "explain": "There is nobody to click, so the slides must change by themselves and start again."},
            {"type": "learn", "title": "Look at both",
             "html": "<p>This sweet shop has a screen in its window. Each slide stays for 2 seconds.</p><p>Try it:</p><ol><li>Click <strong>From Beginning</strong> and do nothing. Watch what happens after the last slide.</li><li>Press <kbd>Esc</kbd> or click <strong>End show</strong>.</li><li>Click <strong>Set Up Slide Show</strong>. Take the tick away from <strong>Loop continuously until 'Esc'</strong>, choose <strong>Manually</strong> and click <strong>OK</strong>.</li><li>Run the show again. Now it waits for you.</li></ol>",
             "deck": deck(*timed(SWEETS, 2), tools=SHOW, setup={"lp": True}),
             "after": "<p>Lessons 2 and 3 show how to make a loop yourself.</p>", "remember": REM[1]},
            {"type": "quiz", "ask": "Which presentation should be presenter controlled?",
             "options": ["A teacher explains fractions to a class", "Bus times on a screen at the station", "Photos of food in a restaurant window", "Safety rules on a screen in a waiting room"],
             "answer": 0, "explain": "The teacher speaks and waits for questions, so the teacher decides when the next slide comes."},
            {"type": "fill", "ask": "Complete the sentences about the two kinds of show.",
             "code": ["Somebody speaks:", "[[presenter controlled]].", "It runs in a shop window:", "a [[looped]] carousel.", "The [[purpose]] tells you which."],
             "extra": ["hidden", "colour"], "explain": "First ask: is there somebody who speaks?"},
            {"type": "code", "title": "Find the mistake: a loop for a speaker",
             "html": "<p>Priya gives this talk at a meeting. She says: \u201cThe slides run away from me!\u201d</p><p>Run the show and see what happens. Then open <strong>Set Up Slide Show</strong> and choose:</p><ol><li>the type <strong>Presented by a speaker</strong></li><li><strong>no</strong> loop</li><li>Advance slides: <strong>Manually</strong></li></ol>",
             "deck": deck(*timed(SEA, 2, nc=False), tools=SHOW, setup={"t": "kiosk", "lp": True}), "powerpoint": TIP_WHO,
             "hint": "First choose Presented by a speaker. Then you can take the tick away from the loop.",
             "checks": [setup("The type is Presented by a speaker", is_="speaker"), setup("The show does not loop", loop=False), setup("The slides change manually", auto=False)],
             "solution": lines(SEA, "[Set Up Slide Show: Presented by a speaker, Manually]")},
            {"type": "code", "title": "Your turn: ready for the speaker",
             "html": "<p>Sam speaks about the robot club at a parents\u2019 evening. Now the show loops like a carousel.</p><ol><li>Make it <strong>presenter controlled</strong>: Presented by a speaker, and no loop.</li><li>Slide 2: add these notes: <strong>Show the red robot.</strong></li><li>Slide 3: add these notes: <strong>Point to the map.</strong></li><li>Save the file as <strong>robot-talk</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*ROBOT, tools=[*SHOW, "notes"], setup={"t": "kiosk", "lp": True}, save=SAVE_IN, at=2),
             "hint": "The notes go in the box under the slide. Type the full stop too.",
             "checks": [setup("The show is presented by a speaker, without a loop", is_="speaker", loop=False), notes("Slide 2 has the exact notes", 2, "Show the red robot."), notes("Slide 3 has the exact notes", 3, "Point to the map."), same(*ROBOT), saved("robot-talk")],
             "solution": lines(ROBOT, "[Set Up Slide Show: Presented by a speaker]", "[Notes of slide 2: Show the red robot.]", "[Notes of slide 3: Point to the map.]", "[Save as robot-talk in Paper 2]")},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "slide-timings", "title": "Slide Timings",
        "summary": "Make each slide change by itself after a number of seconds.",
        "steps": [
            {"type": "learn", "title": "Let the clock do it",
             "html": "<p>With a slide timing, a slide goes away by itself. You set it on the Transitions tab, also when the slide has no transition.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Slide timing"), term("On Mouse Click"), term("After")], "image": img("duration-and-after"), "powerpoint": TIMES,
             "cheat": [{"code": "Transitions > After", "say": "The slide changes by itself after this time"}, {"code": "Transitions > On Mouse Click", "say": "A click changes the slide. Take the tick away to stop that"}]},
            {"type": "quiz", "ask": "The task says: each slide stays on the screen for 6 seconds. Where do you type the 6?",
             "options": ["In After", "In Duration", "In Effect Options", "In the notes"],
             "answer": 0, "explain": "After is the time that the slide stays. Duration would only make the transition slow."},
            {"type": "learn", "title": "Three seconds each",
             "html": "<p>Try it:</p><ol><li>Take the tick away from <strong>On Mouse Click</strong>.</li><li>Tick <strong>After</strong>. Type <strong>3</strong> and press <kbd>Enter</kbd>. The box shows 00:03.</li><li>Look at the small slides: only this slide has a time.</li><li>Click <strong>Apply To All</strong>. Now they all have it.</li><li>Run the show and wait.</li></ol>",
             "deck": deck(*CINEMA, tools=TIME),
             "after": "<p>In PowerPoint, the times are under the slides in Slide Sorter view.</p>", "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "This slide has After 00:05, and On Mouse Click is on too. You click after 2 seconds. What happens?",
             "deck": deck(CINEMA[1]),
             "options": ["The next slide comes at once", "Nothing, until 5 seconds are over", "The slide stays for 7 seconds", "The show ends"],
             "answer": 0, "explain": "With both settings, the first one wins: your click, or the time."},
            {"type": "fill", "ask": "Complete the steps for a timing on every slide.",
             "code": ["1. Clear On [[Mouse]] Click.", "2. Tick [[After]].", "3. Type the [[seconds]].", "4. Click [[Apply To All]]."],
             "extra": ["Duration", "Reset"], "explain": "Without step 4, only one slide has the time."},
            {"type": "code", "title": "Find the mistake: 8 in the wrong box",
             "html": "<p>The task was: every slide has a Fade that takes <strong>1 second</strong>, and changes by itself after <strong>8 seconds</strong>, not on a click.</p><p>Somebody typed the 8 in <strong>Duration</strong>. Put it right on every slide.</p>",
             "deck": deck(*[{**s, "mov": {"tr": "fade", "du": 8}} for s in SWEETS], tools=TIME), "powerpoint": TIP_AFTER,
             "hint": "On one slide: Duration 1, no tick at On Mouse Click, a tick at After and 8 in its box. Then Apply To All.",
             "checks": [chk("transition", "Every slide has a Fade of 1 second", "{got}.", is_=["fade"], min=0.95, max=1.05), timing("Every slide changes after 8 seconds", after=8), timing("The slides do not change on a click", click=False)],
             "solution": lines(SWEETS, "[Transition of all slides: Fade, 1 second]", "[Timing of all slides: After 8 seconds, not On Mouse Click]")},
            {"type": "code", "title": "Your turn: a longer first slide",
             "html": "<ol><li>All four slides change by themselves after <strong>5 seconds</strong>, and <strong>not</strong> on a click.</li><li>Then give <strong>slide 1</strong> more time: <strong>10 seconds</strong>.</li><li>Save the file as <strong>cinema-times</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*CINEMA, tools=TIME, save=SAVE_IN),
             "hint": "First do all the slides with Apply To All. Change slide 1 after that, and do not click Apply To All again.",
             "checks": [timing("Slide 1 stays for 10 seconds", after=10, slides=[1]), timing("Slides 2, 3 and 4 stay for 5 seconds", after=5, slides=[2, 3, 4]), timing("The slides do not change on a click", click=False), same(*CINEMA), saved("cinema-times")],
             "solution": lines(CINEMA, "[Timing of all slides: After 5 seconds, not On Mouse Click]", "[Timing of slide 1: After 10 seconds]", "[Save as cinema-times in Paper 2]")},
        ]})

    # ---------- Lesson 3 ----------
    gap = timed(ROBOT, 2)
    gap[2] = ROBOT[2]
    out.append({
        "id": "a-looped-carousel", "title": "A Looped On-Screen Carousel",
        "summary": "Make a show that runs by itself and starts again after the last slide.",
        "steps": [
            {"type": "learn", "title": "Start again, and again",
             "html": "<p>Timings change the slides. But after the last slide, the show ends. For a screen in a shop window, it must start again.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Set Up Slide Show"), term("Loop continuously until 'Esc'"), term("Browsed at a kiosk")], "image": img("a-loop-needs-two-things"), "powerpoint": LOOP,
             "cheat": [{"code": "Slide Show > Set Up Slide Show", "say": "Loop continuously until 'Esc', or Browsed at a kiosk"}]},
            {"type": "quiz", "ask": "You choose Browsed at a kiosk. What happens to Loop continuously until 'Esc'?",
             "options": ["PowerPoint turns it on by itself", "PowerPoint turns it off", "It is gone from the box", "It works only on the first slide"],
             "answer": 0, "explain": "A kiosk show always loops, so you cannot turn the loop off there."},
            {"type": "learn", "title": "Close the circle",
             "html": "<p>Every slide has a time of 2 seconds already. Try it:</p><ol><li>Run the show and wait. It ends after the last slide.</li><li>Click <strong>Set Up Slide Show</strong>.</li><li>Tick <strong>Loop continuously until 'Esc'</strong> and click <strong>OK</strong>.</li><li>Run the show again. After slide 4, slide 1 comes back.</li><li>Press <kbd>Esc</kbd> to stop.</li></ol>",
             "deck": deck(*timed(SWEETS, 2), tools=LOOPS), "remember": REM[3]},
            {"type": "quiz", "ask": "A show has the loop, but no slide has a time. What happens when nobody clicks?",
             "options": ["The first slide stays on the screen", "The slides change every 5 seconds", "The show ends", "The last slide stays on the screen"],
             "answer": 0, "explain": "The loop only says what comes after the last slide. Without times, the show never gets there by itself."},
            {"type": "fill", "ask": "Complete the sentences about a loop.",
             "code": ["Every slide needs a [[timing]].", "Set Up Slide Show: Loop", "continuously until '[[Esc]]'.", "A [[kiosk]] always loops."],
             "extra": ["speaker", "Tab"], "explain": "Both things together make a carousel."},
            {"type": "code", "title": "Find the mistake: the loop stops",
             "html": "<p>This show should run all day, with <strong>2 seconds</strong> for each slide. But it stops in the middle.</p><p>Run it to see where. Then repair that slide.</p>",
             "deck": deck(*gap, tools=LOOPS, setup={"lp": True}), "powerpoint": TIP_EVERY,
             "hint": "Look at the small slides. Which one has no time? Open it, take the tick away from On Mouse Click, tick After and type 2.",
             "checks": [timing("Every slide changes after 2 seconds", after=2), timing("The slides do not change on a click", click=False), setup("The show still loops", loop=True)],
             "solution": lines(ROBOT, "[Timing of slide 3: After 2 seconds, not On Mouse Click]")},
            {"type": "code", "title": "Your turn: a screen at the gate",
             "html": "<p>The cinema has a screen at its gate. Nobody stands beside it.</p><ol><li>Every slide changes by itself after <strong>3 seconds</strong>, and <strong>not</strong> on a click.</li><li>The show must <strong>loop</strong> until Esc is pressed.</li><li>Run the show from the beginning and <strong>watch it start again</strong>.</li><li>Save the file as <strong>cinema-loop</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*CINEMA, tools=LOOPS, save=SAVE_IN),
             "hint": "Timings first, with Apply To All. Then Set Up Slide Show. The show needs 12 seconds before slide 1 comes back.",
             "checks": [timing("Every slide changes after 3 seconds", after=3), timing("The slides do not change on a click", click=False), setup("The show loops", loop=True, auto=True), setup("You watched the show start again", seen=True), saved("cinema-loop")],
             "solution": lines(CINEMA, "[Timing of all slides: After 3 seconds, not On Mouse Click]", "[Set Up Slide Show: Presented by a speaker, Loop]", "[Watch the loop]", "[Save as cinema-loop in Paper 2]")},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "handouts-two-slides-to-a-page", "title": "Handouts: 2 Slides to a Page",
        "summary": "Print your slides as a handout for the audience, two on each page.",
        "steps": [
            {"type": "learn", "title": "Paper for the audience",
             "html": "<p>A handout has small pictures of your slides, so people can take them home.</p><!--term--><!--term--><!--term--><!--term-->",
             "terms": [term("Print Layout"), term("2 Slides"), term("Portrait"), term("Landscape")], "image": img("three-print-layouts"), "powerpoint": HAND,
             "cheat": [{"code": "Ctrl + P", "say": "Open Print"}, {"code": "Handouts > 2 Slides", "say": "Two slides on each page"}]},
            {"type": "quiz", "ask": "A presentation has 9 slides, and none is hidden. How many pages does a handout with 2 slides to a page have?",
             "options": ["5", "9", "4", "18"],
             "answer": 0, "explain": "Four pages have 2 slides each, which makes 8. The last slide needs a page too."},
            {"type": "learn", "title": "Look before you print",
             "html": "<p>Nothing goes to a real printer here. The Print button only remembers what you chose.</p><p>Try it:</p><ol><li>Click <strong>Print</strong>. The preview shows one slide on each page.</li><li>Choose the layout <strong>2 Slides</strong>.</li><li>Turn the page with \u25b6.</li><li>Change the orientation to <strong>Landscape</strong>. Where do the slides go?</li><li>Go back to <strong>Portrait</strong> and click <strong>Print</strong>.</li></ol>",
             "deck": deck(*CAVE, tools=PRINT[:2]), "remember": REM[4]},
            {"type": "quiz", "ask": "Which layout has lines beside each slide, where people can write?",
             "options": ["3 Slides", "2 Slides", "Full Page Slides", "Notes Pages"],
             "answer": 0, "explain": "Only the handout with 3 slides has lines. If the task asks for 2 slides, do not choose it."},
            {"type": "fill", "ask": "Complete the steps for a handout.",
             "code": ["File > [[Print]]", "Layout: Handouts, [[2 Slides]]", "[[Portrait]] Orientation", "Check the [[preview]]. Print."],
             "extra": ["Full Page Slides", "transition"], "explain": "The preview shows the result before you use any paper."},
            {"type": "code", "title": "Find the mistake: three on a page",
             "html": "<p>The task was: print handouts with <strong>2 slides</strong> to a page, in <strong>portrait</strong>.</p><p>Look at the print settings. Two of them are wrong. Put them right and click <strong>Print</strong>.</p>",
             "deck": deck(*CAVE, tools=PRINT[:2], paper={"l": "h3", "o": "l"}), "powerpoint": TIP_PAPER,
             "hint": "Click Print in the row of buttons to open the settings. Change the layout and the orientation. Then use the blue Print button under the preview.",
             "checks": [printed("The handout has 2 slides to a page", "h2"), printed("The handout is in portrait", "h2", True)],
             "solution": lines(CAVE, "[Print 2 Slides: all slides, Portrait]")},
            {"type": "code", "title": "Your turn: two handouts",
             "html": "<ol><li>For the guides: print all the slides as handouts, <strong>2 slides</strong> to a page, <strong>portrait</strong>.</li><li>For the wall: print all the slides as handouts, <strong>4 slides</strong> to a page (4 Slides Horizontal), <strong>landscape</strong>.</li><li>Save the file as <strong>cave-handouts</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*CAVE, tools=PRINT[:2], save=SAVE_IN),
             "hint": "Click the blue Print button two times: once for each handout. Under the buttons you can read what is printed already.",
             "checks": [printed("2 slides to a page, portrait", "h2", True, [1, 2, 3, 4]), printed("4 slides to a page, landscape", "h4", False, [1, 2, 3, 4]), same(*CAVE), saved("cave-handouts")],
             "solution": lines(CAVE, "[Print 2 Slides: all slides, Portrait]", "[Print 4 Slides Horizontal: all slides, Landscape]", "[Save as cave-handouts in Paper 2]")},
        ]})

    # ---------- Lesson 5 ----------
    noted = [CHESS[0], CHESS[1], {**CHESS[2], "notes": "Move a real knight on the board."}, {**CHESS[3], "hidden": True}, CHESS[4]]
    out.append({
        "id": "notes-pages-and-hidden-slides", "title": "Notes for One Slide, and No Hidden Slides",
        "summary": "Print the notes of one slide only, and keep hidden slides off the paper.",
        "steps": [
            {"type": "learn", "title": "Only what you need",
             "html": "<p>A notes page has one slide and its notes. A task often wants the notes of <strong>one</strong> slide, and a handout <strong>without</strong> the hidden slide.</p><!--term--><!--term-->",
             "terms": [term("Custom Range"), term("Print Hidden Slides")], "image": img("notes-and-hidden-slides"), "powerpoint": NOTES,
             "cheat": [{"code": "Custom Range: 1,3,5-7", "say": "Slides 1, 3, 5, 6 and 7"}, {"code": "Print Hidden Slides", "say": "Turn it off to leave hidden slides out"}]},
            {"type": "quiz", "ask": "You type 2,5-7 in the Slides box. Which slides are printed?",
             "options": ["2, 5, 6 and 7", "2, 5 and 7", "2 to 7", "5, 6 and 7"],
             "answer": 0, "explain": "A comma is between two choices. A line, as in 5-7, means all the slides from 5 to 7."},
            {"type": "learn", "title": "One notes page",
             "html": "<p>Slide 4 is hidden. Slide 3 has notes. Try it:</p><ol><li>Click <strong>Print</strong> and turn the pages. The hidden slide is there too.</li><li>Take the tick away from <strong>Print Hidden Slides</strong>. Count the pages again.</li><li>Choose the layout <strong>Notes Pages</strong>.</li><li>Type <strong>3</strong> in the <strong>Slides</strong> box. Only one page is left.</li></ol>",
             "deck": deck(*noted, tools=PRINT, at=3),
             "after": "<p>Can you not find Print Hidden Slides in your own presentation? Then no slide is hidden.</p>", "remember": REM[5]},
            {"type": "quiz", "ask": "A presentation has 8 slides, and 2 are hidden. You print handouts, 2 slides to a page, without the hidden slides. How many pages?",
             "options": ["3", "4", "8", "6"],
             "answer": 0, "explain": "Six slides are left. With two on each page, that makes three pages."},
            {"type": "fill", "ask": "Complete the settings for the notes of slide 5.",
             "code": ["Slides: [[5]]", "PowerPoint shows [[Custom Range]]", "Layout: [[Notes Pages]]", "Orientation: [[Portrait]]"],
             "extra": ["2 Slides", "1-5"], "explain": "Type only the number. PowerPoint chooses Custom Range by itself."},
            {"type": "code", "title": "Find the mistake: a secret on paper",
             "html": "<p>The slide <strong>Answers for the teacher</strong> is hidden. But the handout for the students shows it!</p><p>Print the handout again: <strong>2 slides</strong> to a page, <strong>portrait</strong>, <strong>without</strong> the hidden slide.</p>",
             "deck": deck(*noted, tools=PRINT, paper={"l": "h2"}), "powerpoint": TIP_HIDDEN,
             "hint": "Open Print. The layout and the orientation are right already. Take the tick away from Print Hidden Slides, look at both pages, then print.",
             "checks": [hidden("Slide 4 is still hidden", 4), printed("A handout with 2 slides to a page, in portrait", "h2", True), printed("The hidden slide is not on the paper", "h2", True, [1, 2, 3, 5])],
             "solution": lines(CHESS, "[Print 2 Slides: all slides, Portrait, no hidden slides]")},
            {"type": "code", "title": "Your turn: notes and a handout",
             "html": "<ol><li>Slide 2: add these notes exactly: <strong>Ask who has a chess board at home.</strong></li><li><strong>Hide</strong> the slide Answers for the teacher.</li><li>Print <strong>slide 2 only</strong> as a <strong>notes page</strong>, portrait.</li><li>Print the presentation as <strong>handouts, 2 slides</strong> to a page, portrait, <strong>without</strong> the hidden slide.</li><li>Save the file as <strong>chess-club</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*CHESS, tools=PRINT, save=SAVE_IN, at=2),
             "hint": "Type the notes before you print them. For the handout, choose Print All Slides again.",
             "checks": [notes("Slide 2 has the exact notes", 2, "Ask who has a chess board at home."), hidden("Only slide 4 is hidden", 4), printed("Slide 2 is printed as a notes page, in portrait", "notes", True, [2]), printed("The handout has 2 slides to a page and no hidden slide", "h2", True, [1, 2, 3, 5]), saved("chess-club")],
             "solution": lines(CHESS, "[Notes of slide 2: Ask who has a chess board at home.]", "[Hide slide 4]", "[Print Notes Pages: slide 2, Portrait]", "[Print 2 Slides: all slides, Portrait, no hidden slides]", "[Save as chess-club in Paper 2]")},
        ]})

    # ---------- Lesson 6 ----------
    ED = lambda *w: slide("Evidence Document", *w)   # noqa: E731
    wall = lambda t, *p: {"layout": "only", "title": t, **({"pics": list(p)} if p else {})}   # noqa: E731
    shot = lambda k, w, **kw: pic(k, 16.94 - w / 2, 11.5 - w * 0.3125, w, w * 0.625, **kw)   # noqa: E731
    who = ["Name: Ana Reed", "Centre number: ZZ001", "Candidate number: 0042"]
    PICS = ["shotslide", "shotprint", "shotsetup"]
    SHOTS = ["show", "pic", "size", "place", "alt"]
    out.append({
        "id": "the-evidence-document", "title": "The Evidence Document",
        "summary": "Prove your settings with screenshots that show the right thing and are big enough to read.",
        "steps": [
            {"type": "learn", "title": "Prove it",
             "html": "<p>A print setting or a loop does not show on a slide. So the exam asks for a picture of it.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Evidence Document"), term("Screenshot"), term("Readable")], "image": img("good-and-bad-evidence"), "powerpoint": SHOT,
             "cheat": [{"code": "Windows + Shift + S", "say": "Take a screenshot of a part of the screen"}, {"code": "Ctrl + V", "say": "Paste it into the Evidence Document"}]},
            {"type": "quiz", "ask": "The task says: show evidence that the show loops. What must be in the screenshot?",
             "options": ["The Set Up Show box with the loop ticked", "The first slide", "The last slide", "The list of files"],
             "answer": 0, "explain": "The box shows the setting and its tick. A slide does not show that the show loops."},
            {"type": "learn", "title": "Which picture proves it?",
             "html": "<p>In the exam, the Evidence Document is a Word file. Here, each slide stands for one page of it.</p><p>Try it:</p><ol><li>Click <strong>Pictures</strong>. There are three screenshots.</li><li>Insert the one that proves: <strong>handouts, 2 slides, portrait</strong>.</li><li>Type <strong>20</strong> in <strong>Width</strong> and press <kbd>Enter</kbd>.</li><li>Drag the picture, so that it covers no words.</li></ol>",
             "deck": deck(wall("Step 7: handouts"), tools=SHOTS, pics=PICS), "remember": REM[6]},
            {"type": "quiz", "title": "Which mark is lost?", "ask": "Look at this page. Why can the mark be lost?",
             "deck": deck(wall("Step 7: handouts", shot("shotprint", 4.8, alt="Print settings"))),
             "options": ["The screenshot is too small to read", "It shows the wrong setting", "It has no colour", "The step number is missing"],
             "answer": 0, "explain": "The examiner must be able to read the setting. Make the picture bigger with a corner handle."},
            {"type": "fill", "ask": "Complete the list for the Evidence Document.",
             "code": ["First: name, [[centre number]]", "and candidate number.", "Does it show the [[setting]]?", "Is it [[readable]]?"],
             "extra": ["theme", "hidden"], "explain": "Without your details, nobody knows whose work it is."},
            {"type": "code", "title": "Find the mistake: too small to read",
             "html": "<p>Both screenshots show the right setting, but nobody can read them.</p><p>Make each one at least <strong>20 cm</strong> wide. Keep its shape, and keep all of it on the slide.</p>",
             "deck": deck(ED(*who), wall("Step 7: handouts", shot("shotprint", 4.8, alt="Print settings")), wall("Step 9: loop", shot("shotsetup", 6.4, alt="The Set Up Show box")), tools=SHOTS, at=2), "powerpoint": TIP_SHOT,
             "hint": "Click the screenshot, type 20 in Width and press Enter. The height follows by itself.",
             "checks": [readable("Slide 2: the screenshot is readable", 2, {"pic": "shotprint"}), readable("Slide 3: the screenshot is readable", 3, {"pic": "shotsetup"})],
             "solution": lines([ED(*who), wall("Step 7: handouts"), wall("Step 9: loop")], "[Picture print-settings.png, slide 2: 20 cm wide]", "[Picture set-up-show.png, slide 3: 20 cm wide]")},
            {"type": "code", "title": "Your turn: make the evidence",
             "html": "<ol><li>Slide 1: finish the three lines with these details: <strong>Leo Hart</strong>, <strong>ZZ002</strong> and <strong>0117</strong>.</li><li>Slide 2: insert the screenshot that proves the <strong>handouts</strong>.</li><li>Slide 3: insert the screenshot that proves the <strong>loop</strong>.</li><li>Make both at least <strong>20 cm</strong> wide.</li><li>Save the file as <strong>evidence</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(ED("Name:", "Centre number:", "Candidate number:"), wall("Step 7: handouts"), wall("Step 9: loop"), tools=SHOTS, pics=PICS, save=SAVE_IN, at=1),
             "hint": "Click at the end of each line and type. One of the three screenshots shows no setting at all. Do not use that one.",
             "checks": [{**same(ED("Name: Leo Hart", "Centre number: ZZ002", "Candidate number: 0117"), wall("Step 7: handouts"), wall("Step 9: loop")), "label": "Slide 1 has the three details, and the titles are the same"}, readable("Slide 2 proves the handouts, and is readable", 2, {"pic": "shotprint"}), readable("Slide 3 proves the loop, and is readable", 3, {"pic": "shotsetup"}), chk("pictures", "There are only two screenshots", "There are {got}.", is_=2), saved("evidence")],
             "solution": lines([ED("Name: Leo Hart", "Centre number: ZZ002", "Candidate number: 0117"), wall("Step 7: handouts"), wall("Step 9: loop")], "[Insert print-settings.png on slide 2]", "[Picture print-settings.png, slide 2: 20 cm wide]", "[Insert set-up-show.png on slide 3]", "[Picture set-up-show.png, slide 3: 20 cm wide]", "[Save as evidence in Paper 2]")},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-7-quiz-and-exam-task", "title": "Section 7 Quiz and Exam Task",
        "summary": "Check what you know, then do an exam-style task: notes, handouts and a loop for a pottery studio.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>choose between a presenter controlled show and a loop</li><li>give every slide a time</li><li>make a looped on-screen carousel</li><li>print handouts and notes pages, without hidden slides</li><li>prove your settings in the Evidence Document</li></ul><p>This lesson has a short quiz and an exam-style task. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Which two things does a looped carousel need?",
             "options": ["A timing on every slide, and the loop", "A video and a sound", "Notes and a handout", "A transition and a footer"],
             "answer": 0, "explain": "Transitions > After gives the times. Set Up Slide Show gives the loop."},
            {"type": "quiz", "ask": "Duration says how long a slide stays on the screen.", "options": ["True", "False"], "answer": 1,
             "explain": "False. Duration is the speed of the transition. After says how long the slide stays."},
            {"type": "quiz", "ask": "A hidden slide can still be on a handout.", "options": ["True", "False"], "answer": 0,
             "explain": "True. It is printed too when Print Hidden Slides is on."},
            {"type": "quiz", "ask": "How do you print the notes of slide 6 only?",
             "options": ["Notes Pages, and 6 in the Slides box", "Notes Pages, and 6 copies", "Handouts, 6 Slides", "Full Page Slides, and 6 in the Slides box"],
             "answer": 0, "explain": "The Slides box says which slides. The number of copies is another box."},
            {"type": "quiz", "ask": "Somebody gives a talk with these slides. What do you choose in Set Up Slide Show?",
             "options": ["Presented by a speaker", "Browsed at a kiosk", "Loop continuously until 'Esc'", "Print Hidden Slides"],
             "answer": 0, "explain": "The speaker decides when the next slide comes."},
            {"type": "quiz", "ask": "A handout with 2 slides to a page has 7 slides on it. How many pages?",
             "options": ["4", "3", "7", "2"],
             "answer": 0, "explain": "Three pages have 2 slides each. The seventh slide is alone on page 4."},
            {"type": "quiz", "ask": "Which screenshot is good evidence for a timing?",
             "options": ["The Transitions tab with After ticked", "The slide in the slide show", "The name of the file", "The notes under the slide"],
             "answer": 0, "explain": "It shows the setting and the time. A picture of the slide cannot show how long it stays."},
            {"type": "fill", "ask": "Complete the list to tick off in the exam.",
             "code": ["The time is in [[After]]?", "On [[every]] slide?", "The loop is [[on]]?", "No [[hidden]] slide on paper?"],
             "extra": ["Duration", "off"], "explain": "These four questions find the most common mistakes."},
            {"type": "code", "project": True, "title": "Exam task: Blue Door Pottery Studio",
             "html": "<p>You are helping a pottery studio to finish its slides. The seven slides are already imported.</p>"
                     "<ol><li><strong>Hide</strong> the slide <strong>Kiln repairs</strong>. [1]</li><li>Slide 4: add these presenter notes exactly: <strong>Show the group how to hold the clay.</strong> [1]</li><li>Print <strong>slide 4 only</strong>, as a <strong>notes page</strong> [1], portrait [1].</li>"
                     "<li>Print the presentation as <strong>handouts</strong>, <strong>2 slides</strong> to a page [1], portrait [1], <strong>without</strong> the hidden slide [1].</li><li>The presentation will run on a screen in the shop window. Every slide changes by itself after <strong>8 seconds</strong> [1], not on a click [1], and the show <strong>loops</strong> until Esc is pressed [1].</li><li>Save as <strong>blue-door</strong> in the <strong>Paper 2</strong> folder.</li></ol><p>10 marks.</p>",
             "powerpoint": TIP_HIDDEN,
             "deck": deck(*POTTERY, tools=[*PRINT, *TIME[1:], "setup"], save=SAVE_IN),
             "hint": "Do the steps in this order. For the handout, choose Print All Slides again and turn off Print Hidden Slides: 6 slides, 3 pages. For step 5, set one slide, click Apply To All, then open Set Up Slide Show.",
             "checks": [hidden("Only the slide Kiln repairs is hidden", 5), notes("Slide 4 has the exact notes", 4, SAY), printed("Only slide 4 is printed as a notes page", "notes", None, [4]), printed("The notes page is in portrait", "notes", True, [4]), printed("The handout has 2 slides to a page", "h2"), printed("The handout is in portrait", "h2", True), printed("The hidden slide is not in the handout: 6 slides, 3 pages", "h2", True, SIX),
                        timing("Every slide changes after 8 seconds", after=8), timing("The slides do not change on a click", click=False), setup("The show loops until Esc is pressed", loop=True, auto=True), same(*POTTERY), saved("blue-door")],
             "solution": lines(POTTERY, *POTTERY_STEPS, "[Save as blue-door in Paper 2]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same task in the real program.</p><ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Right-click the thumbnail of slide 5, then click <strong>Hide Slide</strong>. Type the notes under slide 4.</li><li>Press <kbd>Ctrl</kbd> + <kbd>P</kbd> and choose the settings. You do not need paper: take a screenshot of the settings, or choose <strong>Microsoft Print to PDF</strong> as the printer.</li>"
                     "<li>Set the times on the <strong>Transitions</strong> tab and the loop in <strong>Set Up Slide Show</strong>.</li><li>Save the file as <strong>blue-door-finished</strong>.</li></ol>",
             "after": "<p>Compare your work with the model answer. Its notes, times, loop and hidden slide are finished. Print settings are not saved in a way you can check, so compare those with the task.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 2, 0, 3, 1]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-7.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-7.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
