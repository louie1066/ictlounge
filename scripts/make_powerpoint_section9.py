"""Builds content/powerpoint-course/section-9.json (PowerPoint Basic, Section 9 Ready to Present). Run: python3 scripts/make_powerpoint_section9.py
Lesson 1 is about speaker notes, 2 about slide numbers and footers, 3 about the final check, 4 about Presenter view, 5 about practising, 6 about printing and PDF. Lesson 7 is the quiz and project.
Diagrams: scripts/make_powerpoint_diagrams.py.

Checked on 24 Dec 2026 against Microsoft support: Add speaker notes to your slides (the Notes pane is under the slide and says Click to add notes, the Notes button on the status bar shows or hides it, the audience does not
see the notes), Create speaker notes (few words on the slide, the details in the notes), Insert or change the slide numbers, date, or footer (Insert > Slide Number or Header & Footer, Slide tab, Don't show on title
slide, Apply or Apply to All), Make your PowerPoint presentations accessible (Review > Check Accessibility, a title of its own for every slide, alt text, reading order), Make slides easier to read by using the Reading Order
pane (Move Up and Move Down; the objects are read in the order of the list), Make your presentation work with a screen reader (Accessibility tab > Reading Order Pane).
For lessons 4 to 6: Start the presentation and see your notes in Presenter view (two screens, See all slides, black screen, Display Settings > Swap Presenter View and Slide Show), Use keyboard shortcuts to deliver PowerPoint presentations (B, a number and
Enter, Ctrl + L, Alt + F5), Rehearse and time the delivery of a presentation, Rehearse your slide show with Speaker Coach, Print your handouts, notes, or slides (3 Slides has lines, Notes Pages has one slide on a page), Save PowerPoint presentations as PDF files.
The litres in the project: New South Wales Government, about 5 litres a minute for a running tap and 9 for a standard shower.
Not from a Microsoft page: "look at your audience" and "practise out loud" are common speaking advice, and so is "short cues, not every word"."""
import json

from make_powerpoint_section1 import PC, SHOW, chk, deck, first, img, slide
from make_powerpoint_section2 import lines, only
from make_powerpoint_section5 import P, pic
from make_powerpoint_section6 import S, sh

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Speaker notes": "Words that help you remember what to say. Your audience does not see them in the slide show.",
    "Cue": "A few words that remind you what to say next.",
    "Slide number": "A number on each slide. PowerPoint changes it for you when you move a slide.",
    "Footer": "Small words at the bottom of your slides, such as the name of your talk.",
    "Header & Footer box": "The place where you turn slide numbers and footers on or off.",
    "Don\u2019t show on title slide": "A choice that keeps the number and the footer off your title slide.",
    "Accessibility Checker": "A tool that finds things that can make slides hard for some people to use.",
    "Reading order": "The order in which a screen reader reads the things on a slide.",
    "Reading Order pane": "A list of the things on a slide, in the order they are read.",
    "Presenter view": "A screen for the speaker. It shows this slide, the next slide and your notes.",
    "Black screen": "Hides the slide for a moment, so that people look at you. Press B.",
    "Laser pointer": "A bright dot that you move to point at part of a slide.",
    "See all slides": "Shows all your slides as small pictures, so that you can jump to one.",
    "Rehearse": "To practise your whole talk before the real day.",
    "Rehearse Timings": "A tool that times each slide and the whole talk while you practise.",
    "Pace": "How fast or slowly you speak.",
    "Filler word": "A word such as \u201cum\u201d or \u201clike\u201d that we say while we think.",
    "Print preview": "A picture of the page before you print it.",
    "Handout": "A printed page with one or more slides for your audience to keep.",
    "Notes Pages": "A print layout with one slide on each page and your notes under it.",
    "PDF": "A file that keeps your slides looking the same. People can open it without PowerPoint.",
}
REM = {
    1: ["Put a few words on the slide. Put what you want to say in the notes.", "Write short cues, not every word.", "Your audience does not see your notes in the slide show."],
    2: ["To add slide numbers, choose Insert, then Slide Number.", "Tick Don\u2019t show on title slide, then click Apply to All."],
    3: ["Before you present, check the spelling, the slide titles, the alt text and the reading order.", "To open the checker, choose Review, then Check Accessibility.", "The checker cannot find every problem, so read your slides too."],
    4: ["Presenter view shows your notes to you. Your audience sees only the slides.", "Press B for a black screen. Press B again to bring the slide back.", "Type a slide number and press Enter to jump to that slide."],
    5: ["Practise out loud, and time your whole talk.", "Look at your audience, not at the screen.", "After Rehearse Timings, choose No if you want to change the slides yourself."],
    6: ["Look at the print preview before you print.", "Choose Handouts for your audience and Notes Pages for yourself.", "Save a PDF to share your slides. Keep the .pptx file so that you can change them."],
}

# "In PowerPoint" boxes
NOTES = {"path": "View > Notes", "note": "There is also a <strong>Notes</strong> button at the bottom of the window. Both open or hide the Notes pane. To make the pane bigger, drag its top edge up."}
NUMBER = {"path": "Insert > Slide Number", "note": "The <strong>Header &amp; Footer</strong> box opens. On the <strong>Slide</strong> tab, tick <strong>Slide number</strong>. Then click <strong>Apply to All</strong>."}
FOOT = {"path": "Insert > Header & Footer", "note": "It is the same box. On the <strong>Slide</strong> tab, tick <strong>Footer</strong> and type the words. The theme decides where the footer and the number go."}
TITLE = {"path": "Insert > Header & Footer > Don\u2019t show on title slide", "note": "This works for slides with the <strong>Title Slide</strong> layout. <strong>Apply</strong> changes only the slide that is open, and <strong>Apply to All</strong> changes every slide."}
CHECK = {"path": "Review > Check Accessibility", "note": "A pane opens on the right with a list of problems. Click a problem to go to that slide. PowerPoint may use other names for the problems than our practice slides do."}
ORDER = {"path": "Accessibility > Reading Order Pane", "note": "The <strong>Accessibility</strong> tab opens after you click <strong>Review &gt; Check Accessibility</strong>. In PowerPoint you can move every item in the list, the title too."}

PV = {"path": "Slide Show > Use Presenter View", "win": "Alt + F5", "note": "Tick the box, then start the show. With two screens, PowerPoint puts Presenter view on yours. With one screen, press <kbd>Alt</kbd> + <kbd>F5</kbd>, or start the show, click the three dots at the bottom left and choose <strong>Show Presenter View</strong>. "
      "Are the screens the wrong way round? Click <strong>Display Settings</strong> at the top, then <strong>Swap Presenter View and Slide Show</strong>."}
LASER = {"win": "Ctrl + L", "note": "This turns your mouse into a laser pointer in the show. Press <kbd>Esc</kbd> to turn it off. Use it only to point at something, because a dot that moves all the time makes it hard to listen."}
REH = {"path": "Slide Show > Rehearse Timings", "note": "The show starts, and a small box shows the time for this slide and for the whole talk. At the end PowerPoint asks if you want to save the timings. With <strong>Yes</strong>, the slides move on by themselves next time."}
COACH = {"path": "Slide Show > Rehearse with Coach", "note": "<strong>Speaker Coach</strong> listens while you practise and gives you tips about your pace and your filler words. It sends your voice to Microsoft to do this, so ask your teacher or a parent first. You do not need it for this course."}
PRINT = {"path": "File > Print", "win": "Ctrl + P", "note": "Under <strong>Settings</strong>, click the box that says <strong>Full Page Slides</strong>. Choose a layout from the list. The preview on the right shows the pages."}
PAGES = {"path": "File > Print > Full Page Slides > Notes Pages", "note": "Click the box <strong>Full Page Slides</strong> under <strong>Settings</strong> to open the list, and choose <strong>Notes Pages</strong>."}
PDF = {"path": "File > Export > Create PDF/XPS Document", "note": "Click <strong>Create PDF/XPS</strong>, choose a name and a folder, and click <strong>Publish</strong>. On a Mac, choose <strong>File</strong> &gt; <strong>Export</strong> and the file format <strong>PDF</strong>."}


def term(word):
    return {"word": word, "say": T[word]}


PRESENTER = chk("presenter", "You ran Presenter View from slide 1 to the last slide", "Click Presenter View and go on to the last slide. Presenter View {got}.")


def nt(n, label, fail, **kw):   # a check of the speaker notes of slide n
    return chk("notes", label, fail, slide=n, **kw)


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    BIRDS = slide("Feed the birds", "Seeds", "Fresh water", "Every morning", notes="Show the bag of seeds.\nAsk: who has a garden?")
    SOUP = slide("Make tomato soup", "Cut the tomatoes", "Cook them slowly", "Add some basil")
    FARM = "Last summer we went with my little brother, and a goat ate his hat"
    TALK = [first("My First Bike Tour", "By Hana"), slide("The plan", "Two days", "Forty kilometres", "One tent"), slide("What went wrong", "Rain", "A flat tyre")]
    out.append({
        "id": "speaker-notes", "title": "Speaker Notes",
        "summary": "Keep your slides short, and write what you want to say where only you can see it.",
        "steps": [
            {"type": "learn", "title": "Words that only you see",
             "html": "<p>What if you forget what to say? You do not have to put more words on the slide. PowerPoint has a place for them under it.</p><!--term-->"
                     "<p>Try it: read the notes under the slide. Then click <strong>From Beginning</strong>. The notes are not there, because your audience must not see them.</p>",
             "terms": [term("Speaker notes")], "image": img("words-on-the-slide-and-in-the-notes"), "deck": deck(BIRDS, tools=["notes", "show"]),
             "after": "<p>The slide has only a few words. The notes tell you what to do and what to ask.</p>",
             "cheat": [{"code": "Speaker notes", "say": "Words for you, not for the audience"}]},
            {"type": "quiz", "ask": "Who sees your speaker notes during the slide show?",
             "options": ["Only you, on your own screen", "Everybody in the room", "Only the people in front", "Nobody, they are deleted"],
             "answer": 0, "explain": "The big screen shows only the slide. You can see your notes on your own computer. Lesson 4 shows you how."},
            {"type": "learn", "title": "Write your own notes",
             "html": "<p>Each slide has its own notes.</p>"
                     "<p>Try it:</p><ol><li>Click the box <strong>Notes for slide 1</strong>, under the slide.</li><li>Type something that you could say about this soup.</li><li>Click <strong>Notes</strong> in the bar at the bottom. The box goes away. Click it again, and it comes back.</li></ol>",
             "deck": deck(SOUP, slide("Eat it hot", "With bread"), tools=["notes"]),
             "after": "<p>Your words stay in the file, even when the box is closed. Click slide 2 to see that it has empty notes of its own.</p>",
             "powerpoint": NOTES, "cheat": [{"code": "Notes (at the bottom)", "say": "Opens or hides the Notes pane"}]},
            {"type": "learn", "title": "Short cues, not a script",
             "html": "<p>Do you write down every word? Then you will read, and people will see only the top of your head.</p><!--term-->"
                     "<p>Write three or four cues for a slide. Put each one on its own line.</p>",
             "terms": [term("Cue")], "image": img("script-or-short-cues"),
             "after": "<p>Good cues are a question to ask, a thing to show, or one word that brings back a story.</p>",
             "cheat": [{"code": "Cue", "say": "A few words that remind you"}], "remember": REM[1]},
            {"type": "quiz", "ask": "Which note is a good cue?",
             "options": ["Story: the lost key", "Good morning, my name is Ali and today I will tell you about my trip", "Talk", "The title of the slide, copied again"],
             "answer": 0, "explain": "It is short, and it brings back the whole story. \u201cTalk\u201d is short too, but it does not remind you of anything."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Few words: on the [[slide]].", "What you say: in the [[notes]].", "A short reminder: a [[cue]]."],
             "extra": ["script", "theme"],
             "explain": "The slide is for your audience. The notes are for you."},
            {"type": "code", "title": "Find the mistake: the story is on the slide",
             "html": "<p>The last line of this slide is a story. It is fun to hear, but it is too long to read.</p>"
                     "<ul><li>Take the long line away from the slide. Keep the two short points.</li><li>Write a cue about the <strong>goat</strong> or the <strong>hat</strong> in the notes.</li></ul>",
             "deck": deck(slide("Visit the farm", "Open every day", "Free for children", FARM), tools=["notes"]),
             "hint": "Select the long line on the slide and press Delete. Then click the box under the slide and type a short cue, such as: Story: the goat and the hat.",
             "checks": [chk("lines", "The slide has two points", "The box has {got} lines. Keep only the two short points.", slide=1, box="body", is_=2), chk("few_words", "The points are short", "The box has {got} words. Take the long line away.", slide=1, box="body", max=8),
                        nt(1, "The notes have a cue about the goat or the hat", "Slide 1 {got}. Type a cue about the goat or the hat under the slide.", has=["goat", "hat"]), nt(1, "The cue is short: 12 words or fewer", "Slide 1 {got}. Write 12 words or fewer.", max=12)],
             "solution": lines([slide("Visit the farm", "Open every day", "Free for children")], "[Notes of slide 1: Story: the goat and the hat]")},
            {"type": "code", "title": "Your turn: notes for a talk",
             "html": "<p>Hana\u2019s slides are ready. Now she needs notes, so that she remembers what to say.</p>"
                     "<ol><li>Slide 2: write notes with <strong>3 to 20 words</strong>.</li><li>Slide 3: write notes with <strong>3 to 20 words</strong>. You can make up the story.</li><li>Do not change the slides.</li><li>Run the slide show from slide 1 to the last slide.</li></ol>",
             "deck": deck(*TALK, tools=["notes", "show"]),
             "hint": "Click the small slide 2, then the box under the big slide, and type a few cues. Do the same on slide 3. Then click From Beginning and go on to the end.",
             "checks": [nt(2, "Slide 2 has notes with 3 to 20 words", "Slide 2 {got}.", min=3, max=20), nt(3, "Slide 3 has notes with 3 to 20 words", "Slide 3 {got}.", min=3, max=20), chk("lines", "Slide 2 still has its three points", "Slide 2 has {got} lines now. Use Undo to bring them back.", slide=2, box="body", is_=3),
                        chk("lines", "Slide 3 still has its two points", "Slide 3 has {got} lines now. Use Undo to bring them back.", slide=3, box="body", is_=2), SHOW],
             "solution": lines(TALK, "[Notes of slide 2: Show the map / Ask: who has slept in a tent?]", "[Notes of slide 3: Story: the hole in the tyre / Who helped us]", "[Run the slide show from slide 1]")},
        ]})

    # ---------- Lesson 2 ----------
    JUGGLE = [first("Learn to Juggle", "By Omar"), slide("What you need", "Three soft balls", "Some space"), slide("Start with one ball", "Throw it from hand to hand", "Look up"), slide("Add the second ball", "Throw, throw, catch, catch")]
    MOON = [first("A Night in the Desert", "By Nina"), slide("What we took", "Warm clothes", "A lamp"), slide("What we heard", "Only the wind"), slide("What we saw", "A sky full of stars")]
    PARK = [first("Our New Park", "Come and help"), slide("What we want", "Trees", "A place to play"), slide("What we need", "Ten helpers", "Old tools"), slide("Come on Saturday", "We start at ten")]
    typed = lambda s, t: {**s, "pics": [sh("text", 29, 16.8, 3, text=t, ts=20, b=True)]}
    out.append({
        "id": "slide-numbers-and-footers", "title": "Slide Numbers and Footers",
        "summary": "Give every slide a number that is always right, and put the name of your talk at the bottom.",
        "steps": [
            {"type": "learn", "title": "Which slide was it?",
             "html": "<p>\u201cCan you go back to slide 3?\u201d With numbers on your slides, people can ask about one of them, and you can find it fast.</p><!--term--><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Slide Number</strong>. The Header &amp; Footer box opens.</li><li>Tick <strong>Slide number</strong>.</li><li>Click <strong>Apply to All</strong>.</li></ol>",
             "terms": [term("Slide number"), term("Header & Footer box")], "deck": deck(*JUGGLE, at=2, tools=["footer", "move"]),
             "after": "<p>Look at the bottom right of each slide. Now click <strong>Move down</strong>: the slide has a new place, and its number is still right.</p>",
             "powerpoint": NUMBER, "cheat": [{"code": "Insert > Slide Number", "say": "Opens the Header & Footer box"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "All five slides of a talk show their slide number. You move slide 5 up, so that it comes right after slide 1. Which number does it show now?",
             "options": ["2", "5", "1", "No number"],
             "answer": 0, "explain": "It is the second slide now, so PowerPoint shows 2. The other numbers change too."},
            {"type": "learn", "title": "The name of your talk on every slide",
             "html": "<p>Printed slides can get mixed up. A few small words at the bottom tell people which talk they belong to.</p><!--term-->"
                     "<p>Try it: click <strong>Header &amp; Footer</strong> and tick <strong>Footer</strong>. Type <strong>Learn to Juggle</strong> and click <strong>Apply to All</strong>.</p>",
             "terms": [term("Footer")], "image": img("the-footer-and-the-slide-number"), "deck": deck(*[{**s, "number": True} for s in JUGGLE], at=2, tools=["footer"]),
             "after": "<p>A footer is short: the name of the talk, your name or your school. It is not a place for facts, because the letters are very small.</p>",
             "powerpoint": FOOT, "cheat": [{"code": "Insert > Header & Footer", "say": "Tick Footer and type the words"}]},
            {"type": "learn", "title": "Keep the title slide clean",
             "html": "<p>Everybody knows which slide is the first one. It has the name of the talk in big letters already.</p><!--term-->"
                     "<p>Try it: slide 1 shows a number and a footer. Click <strong>Header &amp; Footer</strong>, tick <strong>Don\u2019t show on title slide</strong> and click <strong>Apply to All</strong>.</p>",
             "terms": [term("Don\u2019t show on title slide")], "deck": deck(*[{**s, "number": True, "footer": "Learn to Juggle"} for s in JUGGLE], tools=["footer"]),
             "after": "<p>Slide 1 is clean again. The next slide still shows number 2, because it is the second slide.</p>",
             "powerpoint": TITLE, "cheat": [{"code": "Don\u2019t show on title slide", "say": "No number on slide 1"}, {"code": "Apply to All", "say": "Changes every slide"}], "remember": REM[2]},
            {"type": "quiz", "ask": "Slide 4 is open. You tick Slide number and click Apply, not Apply to All. What happens?",
             "options": ["Only slide 4 gets a number", "Every slide gets a number", "Slides 1 to 4 get a number", "Nothing happens"],
             "answer": 0, "explain": "Apply is for the slide that is open. Apply to All is for the whole talk."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Which one? [[Slide number]].", "Name of the talk: [[footer]].", "On every slide: [[Apply to All]]."],
             "extra": ["Apply", "title"],
             "explain": "You find all three in the Header & Footer box."},
            {"type": "code", "title": "Find the mistake: the numbers are wrong",
             "html": "<p>Nina typed each number in a text box. Then she moved a slide, and now the numbers are in the wrong order.</p>"
                     "<ul><li>Delete the three <strong>text boxes</strong> with the typed numbers.</li><li>Give <strong>slides 2, 3 and 4</strong> a real slide number.</li></ul>",
             "image": img("typed-number-or-slide-number"),
             "deck": deck(MOON[0], typed(MOON[1], "2"), typed(MOON[2], "4"), typed(MOON[3], "3"), at=2, tools=["place", "footer"]),
             "hint": "Click the number on slide 2 and press Delete, or use the Delete button. Do the same on slides 3 and 4. Then click Slide Number, tick Slide number, and click Apply to All.",
             "checks": [*[S(n, {"kind": "text"}, f"Slide {n}: the typed number is gone", f"text box on slide {n} {{got}}. Click it and press Delete.", gone=True) for n in (2, 3, 4)], chk("number", "Slides 2, 3 and 4 have a real slide number", "{got}. Click Slide Number, tick it, and click Apply to All.")],
             "solution": lines(MOON, "[Delete Text Box 1 from slide 2]", "[Delete Text Box 1 from slide 3]", "[Delete Text Box 1 from slide 4]", "[Slide numbers: on, not on the title slide]")},
            {"type": "code", "title": "Your turn: the bottom of every slide",
             "html": "<p>Get this talk ready for people who will print it.</p>"
                     "<ol><li>Give the slides a <strong>slide number</strong>.</li><li>Give them the <strong>footer</strong> Our New Park.</li><li>The <strong>title slide</strong> must stay clean: no number and no footer.</li></ol>",
             "deck": deck(*PARK, at=2, tools=["footer"]),
             "hint": "Click Header & Footer. Tick Slide number. Tick Footer and type Our New Park. Tick Don\u2019t show on title slide. Then click Apply to All.",
             "checks": [chk("number", "Every slide after the title slide has a slide number", "{got}. Tick Slide number and click Apply to All."), chk("footer", "They have the footer Our New Park", "{got}. Tick Footer, type Our New Park, and click Apply to All.", has=["our new park"]),
                        chk("number", "The title slide has no number", "{got}. Tick Don\u2019t show on title slide, then click Apply to All.", slide=1, is_=False), chk("footer", "The title slide has no footer", "{got}. Tick Don\u2019t show on title slide, then click Apply to All.", slide=1, is_=False)],
             "solution": lines(PARK, "[Slide numbers: on, not on the title slide]", "[Footer: Our New Park, not on the title slide]")},
        ]})

    # ---------- Lesson 3 ----------
    LABEL = lambda t, x=19, y=15.2: sh("text", x, y, 11, text=t, ts=24)
    owl = lambda alt="": pic("owl", x=20, y=5.5, w=9, alt=alt)
    frog = lambda alt="": pic("frog", x=19, y=6.5, w=11, alt=alt)
    sail = lambda alt="": pic("sailboat", x=20, y=5.5, w=9, alt=alt)
    out.append({
        "id": "the-final-check", "title": "The Final Check",
        "summary": "Check the spelling, the slide titles, the alt text and the reading order before you show your slides to anybody.",
        "steps": [
            {"type": "learn", "title": "Four things to check",
             "html": "<p>Your talk is finished. Before you present it, look for small problems. You know three of the checks already: spelling, slide titles and alt text.</p><!--term-->"
                     "<p>Try it: click <strong>Check Accessibility</strong>. Click the first line in the list to go to the problem, and repair it. Then do the next one.</p>",
             "terms": [term("Accessibility Checker")], "image": img("four-checks-before-you-present"),
             "deck": deck(first("Night Animals", "By Leo"), slide("", "Owls fly at night", "They hear very well", pics=[owl()]), slide("Thank you", "Any questions?"), tools=["access", "alt"]),
             "after": "<p>Each problem goes away from the list when you repair it. Slide titles and alt text help people who use a screen reader. They also help you to find your way around.</p>",
             "powerpoint": CHECK, "cheat": [{"code": "Review > Check Accessibility", "say": "Finds missing titles and alt text"}]},
            {"type": "quiz", "ask": "Which problem can the Accessibility Checker find for you?",
             "options": ["A picture has no alt text", "A date on slide 3 is wrong", "The talk is too long", "A joke is not funny"],
             "answer": 0, "explain": "The checker finds what is missing. It does not know if your facts are right."},
            {"type": "learn", "title": "What is read first?",
             "html": "<p>You look at a slide and see everything at once. A screen reader reads one thing after the other.</p><!--term--><!--term-->"
                     "<p>Try it: click <strong>Reading Order</strong>. The label is read before the picture. Use the arrows to put <strong>Frog</strong> before the text box.</p>",
             "terms": [term("Reading order"), term("Reading Order pane")], "image": img("reading-order-one-two-three"),
             "deck": deck(only("Who lives in our pond?", pics=[LABEL("Our green guest"), frog("A green frog on a leaf")]), tools=["reading"]),
             "after": "<p>Now the order makes sense: the title, the picture, and then its label. The slide looks the same as before.</p>",
             "powerpoint": ORDER, "cheat": [{"code": "Reading Order pane", "say": "Number 1 is read first"}, {"code": "Move Up, Move Down", "say": "Change the reading order"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "The list in the Reading Order pane is: 1 Title, 2 Kite, 3 Text Box. What does a screen reader say for number 2?",
             "options": ["The alt text of the kite", "The word Kite and its size", "The title again", "Nothing, it is a picture"],
             "answer": 0, "explain": "A screen reader cannot describe a picture by itself. It reads the alt text that you wrote."},
            {"type": "learn", "title": "Your own eyes are the last check",
             "html": "<p>The tools find missing things. They do not see a wrong word, a wrong date, or the name of a friend with a mistake in it.</p>"
                     "<ul><li>Run the slide show and read every slide <strong>aloud</strong>.</li><li>Ask somebody else to look at your slides too.</li></ul>",
             "after": "<p>Do this on the day before your talk, not five minutes before it. Then you have time to repair things.</p>",
             "cheat": [{"code": "Read it aloud", "say": "You hear mistakes that you do not see"}], "remember": REM[3]},
            {"type": "fill", "ask": "Complete the four checks.",
             "code": ["Words: check the [[spelling]].", "Slides: each has its own [[title]].", "Pictures: they have [[alt text]].", "Objects: [[reading order]]."],
             "extra": ["footer", "transition"],
             "explain": "Do these four checks for every talk, even for a short one."},
            {"type": "code", "title": "Find the mistake: two slides, one title",
             "html": "<p>With a screen reader, people often jump from title to title. Here they hear <strong>Our boat trip</strong> two times, and they do not know which slide is which.</p>"
                     "<ul><li>Give slide 2 or slide 3 <strong>another title</strong> that says what is on it.</li><li>Slide 3: write <strong>alt text</strong> for the picture.</li></ul>",
             "deck": deck(first("A Day on the Sea", "By Class 6"), slide("Our boat trip", "We left at nine", "The sea was calm"), slide("Our boat trip", "A boat with a red sail", "It was very fast", pics=[sail()]), at=2, tools=["access", "alt"]),
             "hint": "Click the title of slide 3 and change it, for example to The boat we saw. Then click the picture, click Alt Text and describe the boat. Check Accessibility shows you what is still wrong.",
             "checks": [chk("titles", "Every slide has a title of its own", "{got}. Change one of the titles."), P(3, "sailboat", "The picture has alt text that says what it shows", "picture {got}. Click it, then Alt Text.", alt=["boat", "ship", "sail"])],
             "solution": lines([first("A Day on the Sea", "By Class 6"), slide("Our boat trip", "We left at nine", "The sea was calm"), slide("The boat we saw", "A boat with a red sail", "It was very fast")], "[Alt text Sailing boat, slide 3: A sailboat on the sea]")},
            {"type": "code", "title": "Your turn: the final check",
             "html": "<p>Yusuf shows these slides tomorrow. There is one problem of each kind. Find them all.</p>"
                     "<ol><li><strong>Spelling:</strong> one word on slide 2 is wrong.</li><li><strong>Title:</strong> one slide has no title. Give it one.</li><li><strong>Alt text:</strong> one picture has none.</li><li><strong>Reading order:</strong> on slide 4, the label is read before the picture.</li></ol>",
             "deck": deck(first("Animals Near My House", "By Yusuf"), slide("When I look for them", "In Febuary it is quiet", "In spring there is a lot to see"), slide("", "It sits in the old tree", "I hear it at night", pics=[owl()]),
                          only("My favourite", pics=[LABEL("He lives in our pond", 11), pic("frog", x=11, y=6.5, w=11, alt="A green frog with big eyes")]), tools=["access", "alt", "reading"], spell={"febuary": ["February"]}),
             "hint": "Slide 2: the month is February. Slide 3: type a title, such as The owl, then click the picture and write alt text. Slide 4: click Reading Order and move Frog up.",
             "checks": [chk("spelling", "There are no spelling mistakes", "{got} is not right yet.", words=["febuary"]), chk("text", "Slide 2 says February", "The first point is {got}. The month is February.", slide=2, box="body", line=1, has="february"), chk("titles", "Every slide has a title of its own", "{got}."),
                        P(3, "owl", "The owl has alt text that says what it shows", "owl {got}. Click it, then Alt Text.", alt=["owl", "bird"]), chk("reading", "Slide 4: the picture is read before its label", "{got}. Open Reading Order and move Frog up.", slide=4, order=[{"pic": "frog"}, {"kind": "text"}])],
             "solution": lines([first("Animals Near My House", "By Yusuf"), slide("When I look for them", "In February it is quiet", "In spring there is a lot to see"), slide("The owl", "It sits in the old tree", "I hear it at night"), only("My favourite")],
                               "[Alt text Owl, slide 3: A brown owl on a branch]", "[Reading order of slide 4: Frog + Text Box 1]")},
        ]})

    # ---------- Lesson 4 ----------
    STARS = [first("Look at the Night Sky", "By Amir", notes="Say hello.\nTurn off the lights."), slide("What you need", "A dark place", "A warm coat", notes="Ask: who has seen a shooting star?"), slide("Find the Moon", "Look for it first", "It is bright and easy", notes="Hold up the ball. It is our Moon today."), slide("Look for patterns", "Join the stars with lines", "Give your pattern a name", notes="Story: my frying pan in the sky."), slide("Try it tonight", "Go out with an adult", "Wait ten minutes", notes="Thank them. Ask for questions.")]
    PARTY = [first("Our Street Party", "By Lena"), slide("What to bring", "A plate of food", "A chair", notes="Show the photo from last year.")]
    out.append({
        "id": "presenter-view", "title": "Presenter View",
        "summary": "See your notes, the next slide and a timer while your audience sees only the slide.",
        "steps": [
            {"type": "learn", "title": "One screen for you, one for them",
             "html": "<p>In a classroom or a hall you often have two screens: your computer, and a big one for the audience. PowerPoint can show something different on each.</p><!--term-->"
                     "<p>Try it: click <strong>Presenter View</strong> and go through the talk with <strong>Next</strong>. Read the notes as you go. This is your screen. The big screen would show only the slide.</p>",
             "terms": [term("Presenter view")], "image": img("your-screen-and-the-big-screen"), "deck": deck(*STARS, tools=["presenter"]),
             "after": "<p>You also see the next slide, so you know what is coming. The timer tells you how long you have talked.</p>",
             "powerpoint": PV, "cheat": [{"code": "Slide Show > Use Presenter View", "say": "Your notes on your own screen"}, {"code": "Alt + F5", "say": "Starts the show in Presenter view"}]},
            {"type": "quiz", "ask": "You use Presenter view with a big screen. What does your audience see?",
             "options": ["Only the slide", "The slide and your notes", "The next slide and the timer", "The whole PowerPoint window"],
             "answer": 0, "explain": "The notes, the next slide and the timer are only on your own screen."},
            {"type": "learn", "title": "Make people look at you",
             "html": "<p>Do you want to tell a story, or show a real thing? Hide the slide for a moment.</p><!--term-->"
                     "<p>Try it: open <strong>Presenter View</strong>. Press <kbd>B</kbd>, or click <strong>Black screen</strong>. Then do the same again to bring the slide back.</p><p>In PowerPoint you can also point at a slide:</p><!--term-->",
             "terms": [term("Black screen"), term("Laser pointer")], "deck": deck(*STARS, tools=["presenter"]),
             "after": "<p>When the screen is black, everybody looks at you. Bring the slide back when you need it again.</p>",
             "powerpoint": LASER, "cheat": [{"code": "B", "say": "Black screen, and back again"}, {"code": "Ctrl + L", "say": "Laser pointer on or off"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "Slide 3 is on the screen. You press B, tell a story, and press B again. What is on the screen now?",
             "options": ["Slide 3", "Slide 4", "Slide 1", "A black screen"],
             "answer": 0, "explain": "The black screen only covers the slide. After the second B, you are where you were before."},
            {"type": "learn", "title": "Jump to a slide",
             "html": "<p>Somebody asks about slide 2, and you are on slide 5. You do not have to click back through all the slides.</p><!--term-->"
                     "<p>Try it: open <strong>Presenter View</strong>. Click <strong>See all slides</strong> and choose slide 5. Then type <kbd>2</kbd> and press <kbd>Enter</kbd>.</p>",
             "terms": [term("See all slides")], "image": img("useful-keys-in-the-show"), "deck": deck(*[{**s, "number": True} if s["layout"] != "title" else s for s in STARS], tools=["presenter"]),
             "after": "<p>Slide numbers help here: people can tell you the number, and you type it.</p>",
             "cheat": [{"code": "2, then Enter", "say": "Goes to slide 2"}, {"code": "See all slides", "say": "Choose a slide from small pictures"}], "remember": REM[4]},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Hide the slide: press [[B]].", "Go to slide 7: 7, then [[Enter]].", "End the show: press [[Esc]]."],
             "extra": ["F5", "Tab"],
             "explain": "These keys work in Presenter view and in the usual slide show."},
            {"type": "code", "title": "Find the mistake: everybody can read the notes",
             "html": "<p>Lena wants to remember what to say. She typed it in a <strong>text box on slide 2</strong>, so the whole street can read it.</p>"
                     "<ul><li>Delete the text box.</li><li>Put its words in the <strong>notes</strong> of slide 2: say something about the <strong>loud music</strong>. You can use fewer words.</li><li>Run the talk in <strong>Presenter View</strong>, from slide 1 to the last slide. Can you see your notes there?</li></ul>",
             "deck": deck(PARTY[0], {**PARTY[1], "notes": "", "pics": [sh("text", 3, 14, 27, text="Tell them: sorry about the loud music last year!", ts=24)]}, at=2, tools=["place", "notes", "presenter"]),
             "hint": "Click the text box on slide 2 and press Delete, or use the Delete button. Click the box under the slide and type: Say sorry about the loud music. Then click Presenter View and Next until the end.",
             "checks": [S(2, {"kind": "text"}, "The text box is not on slide 2 any more", "text box on slide 2 {got}. Click it and press Delete.", gone=True), nt(2, "The notes of slide 2 are about the loud music", "Slide 2 {got}. Type something about the loud music under the slide.", has=["music", "loud", "noise"]), PRESENTER],
             "solution": lines(PARTY, "[Delete Text Box 1 from slide 2]", "[Notes of slide 2: Say sorry about the loud music]", "[Run the slide show in Presenter view from slide 1]")},
            {"type": "code", "title": "Your turn: be the speaker",
             "html": "<p>You are giving this talk today. Use <strong>Presenter View</strong> for all of it.</p>"
                     "<ol><li>Go through the talk from slide 1 to the last slide.</li><li>Use the <strong>black screen</strong> once, and bring the slide back.</li><li>Somebody has a question about slide 4. Jump <strong>straight to slide 4</strong>.</li></ol><p>You can do this in one show or in more than one.</p>",
             "deck": deck(*STARS, tools=["presenter"]),
             "hint": "Click Presenter View. Press B two times. Click Next until the last slide. Then type 4 and press Enter, or click See all slides and choose slide 4.",
             "checks": [PRESENTER, chk("presenter", "You used the black screen and brought the slide back", "The black screen {got}. Press B in Presenter view, then press B again.", black=True), chk("presenter", "You jumped straight to slide 4", "{got}. Type 4 and press Enter, or use See all slides.", jump=4)],
             "solution": lines(STARS, "[Run the slide show in Presenter view from slide 1]", "[Presenter view: black screen]", "[Presenter view: go to slide 4]")},
        ]})

    # ---------- Lesson 5 ----------
    KITE = [first("Make a Kite", "By Ella", notes="Say hello. Hold up the kite."), slide("What you need", "Paper", "Two sticks", "String", notes="Show each thing."), slide("How to build it", "Make a cross", "Glue the paper on", notes="Do the first step with them."), slide("Fly it", "Find an open field", "Keep away from power lines", notes="Say it two times: power lines are dangerous!")]
    CACTUS = [first("Look After a Cactus", "By Jonas"), slide("Give it light", "Put it near a sunny window"), slide("Water it a little", "Wait until the soil is dry"), slide("Do not water it a lot", "Dry soil first, then water"), slide("Keep it warm", "Cold wind is bad for it"), slide("Your questions", "What do you want to know?")]
    READ = ["Last year we picked up forty bags of rubbish on our beach", "This year we want to start early at eight in the morning", "Please bring your own gloves because we do not have enough"]
    BEACH = [first("Clean Our Beach", "By Tariq"), slide("Come and help", *READ)]
    out.append({
        "id": "practise-your-talk", "title": "Practise Your Talk",
        "summary": "Practise out loud with a timer, make your talk fit its time, and look at your audience.",
        "steps": [
            {"type": "learn", "title": "Say it before the real day",
             "html": "<p>Reading your slides in your head is not practice. Stand up and say the words.</p><!--term--><!--term-->"
                     "<p>Try it: click <strong>Rehearse Timings</strong>. Talk about each slide, or only pretend to, and click <strong>Next</strong>. At the end you see how long each slide took. Then choose <strong>No</strong>.</p>",
             "terms": [term("Rehearse"), term("Rehearse Timings")], "deck": deck(*KITE, tools=["rehearse"]),
             "after": "<p>Which slide took the longest? Perhaps it needs fewer words, or two slides.</p>",
             "powerpoint": REH, "cheat": [{"code": "Slide Show > Rehearse Timings", "say": "Times each slide and the whole talk"}]},
            {"type": "quiz", "ask": "After Rehearse Timings, PowerPoint asks if you want to keep the timings. You want to change the slides yourself. What do you choose?",
             "options": ["No", "Yes", "Cancel the talk", "Yes, and then press F5"],
             "answer": 0, "explain": "With Yes, the slides move on by themselves after the times that you practised. With No, they wait for you."},
            {"type": "learn", "title": "Does it fit?",
             "html": "<p>You have five minutes, but your talk takes seven. Should you talk faster? No: then nobody can follow you.</p><!--term-->"
                     "<p>Take something out. Look for a slide that says the same thing as another one.</p>",
             "terms": [term("Pace")], "image": img("a-plan-for-five-minutes"),
             "after": "<p>Leave some time at the end. Questions take time too, and most people need longer on the real day.</p>",
             "cheat": [{"code": "Too long?", "say": "Cut a slide. Do not talk faster"}]},
            {"type": "quiz", "ask": "Your talk is two minutes too long. What is the best thing to do?",
             "options": ["Take out a slide that repeats an idea", "Read every slide out much faster", "Make the text on each slide smaller", "Stop early and skip the last slides"],
             "answer": 0, "explain": "People do not miss a slide that repeats something. They do miss the end, and they cannot follow very fast talking."},
            {"type": "learn", "title": "Look at people, not at the screen",
             "html": "<p>Your audience wants to see your face. Look at a cue in your notes, look up, and then talk.</p><!--term-->"
                     "<ul><li>Everybody uses filler words. A short silence is better, and it gives people time to think.</li><li>Ask a friend to listen. What was hard to hear or to understand?</li></ul>",
             "terms": [term("Filler word")], "after": "<p>Practise two or three times. You do not have to learn every word by heart.</p>",
             "powerpoint": COACH, "cheat": [{"code": "Filler word", "say": "Um, like: a short silence is better"}], "remember": REM[5]},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Practise the talk: [[rehearse]].", "How fast you speak: [[pace]].", "Um and like: [[filler words]]."],
             "extra": ["footer", "handouts"],
             "explain": "Practise out loud. It is the only way to hear your pace and your filler words."},
            {"type": "code", "title": "Find the mistake: he reads from the screen",
             "html": "<p>Tariq wrote whole sentences on slide 2, so he turns his back to the people and reads them.</p>"
                     "<ul><li>Make each sentence a short point with <strong>5 words or fewer</strong>. Keep three points: the bags, the time and the gloves.</li><li>Write a <strong>question</strong> for the audience in the notes of slide 2. It must end with a question mark.</li></ul>",
             "deck": deck(*BEACH, at=2, tools=["notes"]),
             "hint": "Good points are: Forty bags last year, Start at eight, Bring gloves. In the notes, type a question, such as: Who came last year?",
             "checks": [chk("lines", "Slide 2 has three points", "Slide 2 has {got} points. It should have three.", slide=2, box="body", is_=3), *[chk("few_words", f"Point {k} has 5 words or fewer", f"Point {k} has {{got}} words. Use 5 or fewer.", slide=2, box="body", line=k, max=5) for k in (1, 2, 3)],
                        chk("text", "The points still say gloves", "The word gloves is not on slide 2 any more. People need to know what to bring.", slide=2, box="body", has="glove"), nt(2, "The notes of slide 2 have a question", "Slide 2 {got}. Type a question that ends with a question mark.", has="?", min=2)],
             "solution": lines([BEACH[0], slide("Come and help", "Forty bags last year", "Start at eight", "Bring gloves")], "[Notes of slide 2: Ask: who came last year?]")},
            {"type": "code", "title": "Your turn: make it fit",
             "html": "<p>Jonas has <strong>five minutes</strong>. He needs about one minute for each slide, and he has six slides.</p>"
                     "<ol><li>Two slides say the same thing. <strong>Delete</strong> one of them.</li><li>Then click <strong>Rehearse Timings</strong> and go through the whole talk, from slide 1 to the last slide.</li></ol><p>You can say the words aloud, but you do not have to. The time does not matter for this task.</p>",
             "deck": deck(*CACTUS, tools=["delete", "rehearse"]),
             "hint": "Slides 3 and 4 are both about water. Click one of them and then Delete. After that, click Rehearse Timings, click Next until the end, and answer the question.",
             "checks": [chk("slides", "There are five slides", "There are {got} slides. Five minutes is enough for five.", is_=5), chk("order", "Only one slide is about water, and the others are still there", "{got}. Delete slide 3 or slide 4. Use Undo if another slide is gone.", is_=[s["title"] for s in CACTUS if s is not CACTUS[3]], or_=[s["title"] for s in CACTUS if s is not CACTUS[2]]),
                        chk("rehearse", "You practised the whole new talk with Rehearse Timings", "Rehearse Timings {got}. Click it and go through all five slides.")],
             "solution": lines([s for s in CACTUS if s is not CACTUS[3]], "[Rehearse the whole talk]")},
        ]})

    # ---------- Lesson 6 ----------
    WALK = [first("A Walk by the River", "Class 6 trip"), slide("Where we go", "Start at the old bridge", "Follow the river", notes="Show the map. Ask: who knows the bridge?"), slide("What to bring", "Good shoes", "Water and lunch", "A rain coat", notes="Say it slowly. People write this down."), slide("What we look for", "Birds", "Water plants", notes="Give out the bird cards."), slide("Come home", "The bus leaves at three", notes="Say the time two times.")]
    MATCH = [first("Football Day", "By Ravi"), slide("When and where", "Friday at two", "On the big field"), slide("Who can play?", "Everybody", "You do not need a team")]
    out.append({
        "id": "print-and-save-as-pdf", "title": "Print and Save as PDF",
        "summary": "Print handouts for your audience and notes for yourself, and make a PDF that opens without PowerPoint.",
        "steps": [
            {"type": "learn", "title": "Paper for your audience",
             "html": "<p>One slide on each page uses a lot of paper. PowerPoint can put more slides on a page.</p><!--term--><!--term-->"
                     "<p>Try it: click <strong>Print</strong>. Choose <strong>Handouts: 3 Slides</strong> and look at the pages with the arrows. In this practice, nothing goes to a real printer.</p>",
             "terms": [term("Print preview"), term("Handout")], "image": img("three-ways-to-print-slides"), "deck": deck(*WALK, tools=["print"]),
             "after": "<p>The handout with three slides has lines beside each slide, so people can write on it. Five slides need only two pages.</p>",
             "powerpoint": PRINT, "cheat": [{"code": "File > Print, or Ctrl + P", "say": "Choose a layout and look at the pages"}, {"code": "Handouts: 3 Slides", "say": "Three slides on a page, with lines"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "A talk has 7 slides. You print handouts with 3 slides on a page. How many pages do you get?",
             "options": ["3", "7", "2", "21"],
             "answer": 0, "explain": "Two pages hold 6 slides, and the last slide needs one more page."},
            {"type": "learn", "title": "Paper for you",
             "html": "<p>What if you have no second screen? Then print your notes and hold them in your hand.</p><!--term-->"
                     "<p>Try it: click <strong>Print</strong>, then <strong>Notes Pages</strong>. Go to the page for slide 2.</p>",
             "terms": [term("Notes Pages")], "deck": deck(*WALK, tools=["print", "notes"]),
             "after": "<p>Each page has one slide with its notes under it. Do not give these pages to your audience: they are for you.</p>",
             "powerpoint": PAGES, "cheat": [{"code": "Notes Pages", "say": "One slide and its notes on each page"}]},
            {"type": "learn", "title": "A file that everybody can open",
             "html": "<p>Not everybody has PowerPoint, and on another computer your fonts may look different.</p><!--term-->"
                     "<p>Try it: click <strong>Create PDF</strong>, type a name and click <strong>Create PDF</strong> in the box. Look at the top of the window: the presentation itself is not saved yet.</p>",
             "terms": [term("PDF")], "image": img("pptx-or-pdf"), "deck": deck(*WALK, tools=["pdf"], save={"folders": ["Documents", "School"], "name": "river-walk"}),
             "after": "<p>A PDF has no transitions and no animations. It is good for reading and sharing, but not for changing.</p>",
             "powerpoint": PDF, "cheat": [{"code": "File > Export > Create PDF/XPS", "say": "Makes a PDF of your slides"}], "remember": REM[6]},
            {"type": "quiz", "ask": "Next week you have to change the date on slide 2. Which file do you need?",
             "options": ["The .pptx file", "The PDF", "The printed handout", "A photo of the slide"],
             "answer": 0, "explain": "Change the .pptx file in PowerPoint. Then make a new PDF, because the old one still has the old date."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["For my audience: [[handouts]].", "For me: [[Notes Pages]].", "No PowerPoint? Send a [[PDF]]."],
             "extra": ["footers", ".pptx"],
             "explain": "Think about who gets it, and what they want to do with it."},
            {"type": "code", "title": "Find the mistake: only the PDF was kept",
             "html": "<p>Last month Ravi saved his talk only as a PDF. Then the day changed, and he had to type all the slides again. Help him to do it right this time.</p>"
                     "<ol><li>Slide 2: change Friday to <strong>Saturday</strong>.</li><li>Save the presentation as <strong>football-day</strong> in the <strong>School</strong> folder.</li><li>Then create a PDF with the name <strong>football-day</strong> in the <strong>School</strong> folder.</li></ol>",
             "deck": deck(*MATCH, at=2, tools=["pdf"], save={"folders": ["Documents", "School"], "name": "Presentation1"}),
             "hint": "Change the day first. Then click Save As for the .pptx file, and Create PDF for the PDF. If you change a slide after that, do both again.",
             "checks": [chk("text", "Slide 2 says Saturday", "The first point on slide 2 is {got}. The new day is Saturday.", slide=2, box="body", line=1, has="saturday"), chk("saved", "The presentation is saved as football-day in School", "Click Save As. The presentation {got}.", name="football-day", folder="School"),
                        chk("pdf", "There is a PDF with the name football-day in School", "Click Create PDF. The PDF {got}.", name="football-day", folder="School")],
             "solution": lines([MATCH[0], slide("When and where", "Saturday at two", "On the big field"), MATCH[2]], "[Save as football-day in School]", "[Save as PDF football-day in School]")},
            {"type": "code", "title": "Your turn: paper and a PDF",
             "html": "<p>The talk about the river walk is finished. Get everything ready for the day.</p>"
                     "<ol><li>For the class: print <strong>handouts</strong> with <strong>3 slides</strong> on a page.</li><li>For yourself: print the <strong>Notes Pages</strong>.</li><li>For the parents: create a PDF with the name <strong>river-walk</strong> in the <strong>Trips</strong> folder.</li></ol>",
             "deck": deck(*WALK, tools=["print", "pdf"], save={"folders": ["Documents", "Trips"], "name": "Presentation1", "saved": {"name": "river-walk", "folder": "Documents"}}),
             "hint": "Click the Print button at the top, choose a layout, and click Print under the page. Do this for each layout. Then click Create PDF and choose the folder Trips.",
             "checks": [chk("print", "You printed handouts with 3 slides on a page", "{got}. Choose Handouts: 3 Slides, then click Print under the page.", is_="three"), chk("print", "You printed the Notes Pages", "{got}. Choose Notes Pages, then click Print under the page.", is_="notes"), chk("pdf", "The PDF river-walk is in the Trips folder", "The PDF {got}. Click Create PDF.", name="river-walk", folder="Trips")],
             "solution": lines(WALK, "[Print: 3 Slides]", "[Print: Notes Pages]", "[Save as PDF river-walk in Trips]")},
        ]})

    # ---------- Lesson 7 ----------
    tap = lambda alt="": pic("tap", x=24, y=7.4, w=7.2, alt=alt)
    OFF_ = sh("text", 24, 15, 7.4, text="Off, please!", ts=24, b=True)
    SAVE = [first("Save Water at Home", "By Ella"), slide("Turn off the tap", "A running tap uses about 5 litres a minute", "Turn it off while you brush your teeth"), slide("Take a shorter shower", "One minute uses about 9 litres"),
            slide("Fix a dripping tap", "Small drips add up", "Tell someone if you see one"), slide("What will you do today?", "Choose one idea and start tonight")]
    out.append({
        "id": "section-9-quiz-and-project", "title": "Section 9 Quiz and Project",
        "summary": "Check what you know, then get a finished talk ready for the big day, here and in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>write short speaker notes</li><li>add slide numbers and a footer</li><li>check the spelling, the titles, the alt text and the reading order</li>"
                     "<li>use Presenter view, the black screen and the number keys</li><li>practise with a timer and make a talk fit its time</li><li>print handouts and notes, and make a PDF</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Where do you write what you want to say?",
             "options": ["In the Notes pane", "In the footer", "In the alt text", "In a text box on the slide"],
             "answer": 0, "explain": "Your audience does not see the notes in the slide show. Everything on the slide is for them."},
            {"type": "quiz", "ask": "You move slide 6 to place 2. A real slide number changes by itself.", "options": ["True", "False"], "answer": 0,
             "explain": "True. A number that you typed in a text box would stay the same."},
            {"type": "quiz", "ask": "What does the Accessibility Checker not find?",
             "options": ["A wrong date in your text", "A slide without a title", "A picture without alt text", "Two slides with the same title"],
             "answer": 0, "explain": "It does not know the right date. Read your slides yourself before you present."},
            {"type": "quiz", "ask": "In the show you want people to look at you and not at the slide. Which key do you press?",
             "options": ["B", "F5", "Esc", "Enter"],
             "answer": 0, "explain": "B makes the screen black. Press B again to bring the slide back. Esc would end the show."},
            {"type": "quiz", "ask": "A good speaker reads every word from the screen.", "options": ["True", "False"], "answer": 1,
             "explain": "False. People can read by themselves. Look at them, and tell them more than the slide says."},
            {"type": "quiz", "ask": "Which print layout has lines beside the slides, so that people can write?",
             "options": ["Handouts with 3 slides", "Full Page Slides", "Notes Pages", "A PDF"],
             "answer": 0, "explain": "The 3 Slides layout has lines. Notes Pages are for you: one slide and your notes on each page."},
            {"type": "quiz", "ask": "Why do you keep the .pptx file when you have a PDF?",
             "options": ["You can change it later", "It uses less paper", "Everybody can open it", "It has no notes in it"],
             "answer": 0, "explain": "The PDF is for sharing. For changes you need the .pptx file."},
            {"type": "fill", "ask": "Put a talk in order. What do you do?",
             "code": ["First: [[check]] every slide.", "Next: [[rehearse]] it out loud.", "On the day: [[Presenter view]]."],
             "extra": ["print preview", "delete"],
             "explain": "Check first. If you change a slide after you practise, you have to practise again."},
            {"type": "code", "project": True, "title": "Project: Get this talk ready",
             "html": "<p>Ella gives this talk tomorrow. The slides are nearly finished. Do everything that is left.</p>"
                     "<ol><li><strong>Notes:</strong> slides 2, 3 and 4 have no notes. Write a few cues for each one, with 3 words or more.</li><li><strong>Slide numbers:</strong> on every slide, but not on the title slide.</li>"
                     "<li><strong>Final check:</strong> repair one spelling mistake, one missing title and one missing alt text. On slide 2, the picture must be read before its label.</li><li><strong>Presenter View:</strong> run the whole talk, from slide 1 to the last slide.</li>"
                     "<li><strong>Print:</strong> handouts with 3 slides on a page.</li><li><strong>Save</strong> the presentation as <strong>save-water</strong> in the <strong>Talks</strong> folder. Then create a <strong>PDF</strong> with the same name in the same folder.</li></ol>",
             "deck": deck(SAVE[0], {**SAVE[1], "pics": [OFF_, tap()]}, {**SAVE[2], "title": ""}, slide("Fix a dripping tap", "Small drips add up", "Tell somone if you see one"), {**SAVE[4], "notes": "Thank them.\nAsk: which idea do you choose?"},
                          tools=["notes", "footer", "access", "alt", "reading", "presenter", "print", "pdf"], save={"folders": ["Documents", "Homework", "Talks"], "name": "Presentation1"}, spell={"somone": ["someone"]}),
             "hint": "Check Accessibility shows you the missing title, the alt text and the reading order. The spelling mistake is on slide 4: someone. Save and create the PDF last. If you change a slide after that, do both again.",
             "checks": [*[nt(k, f"Slide {k} has notes", f"Slide {k} {{got}}. Write 3 words or more under the slide.", min=3) for k in (2, 3, 4, 5)], chk("number", "Every slide after the title slide has a slide number", "{got}. Click Slide Number, tick it, and click Apply to All."), chk("number", "The title slide has no number", "{got}. Tick Don\u2019t show on title slide, then click Apply to All.", slide=1, is_=False),
                        chk("spelling", "There are no spelling mistakes", "{got} is not right yet.", words=["somone"]), chk("text", "Slide 4 says someone", "The second point on slide 4 is {got}. The word is someone.", slide=4, box="body", line=2, has="someone"), chk("titles", "Every slide has a title of its own", "{got}."), P(2, "tap", "The tap has alt text that says what it shows", "tap {got}. Click it, then Alt Text.", alt=["tap", "faucet", "water"]),
                        chk("reading", "Slide 2: the picture is read before its label", "{got}. Open Reading Order and move Tap up.", slide=2, order=[{"pic": "tap"}, {"kind": "text"}]), PRESENTER, chk("print", "You printed handouts with 3 slides on a page", "{got}. Click Print, choose Handouts: 3 Slides, then click Print under the page.", is_="three"),
                        chk("saved", "The presentation is saved as save-water in the Talks folder", "Click Save As. The presentation {got}.", name="save-water", folder="Talks"), chk("pdf", "The PDF save-water is in the Talks folder", "Click Create PDF. The PDF {got}.", name="save-water", folder="Talks")],
             "solution": lines(SAVE, "[Alt text Tap, slide 2: Water runs from a tap into a sink]", "[Notes of slide 2: Show a five-litre bottle / Source: New South Wales Government]", "[Notes of slide 3: Ask: how long is your shower? / Source: New South Wales Government]", "[Notes of slide 4: Story: the noisy tap at night]", "[Slide numbers: on, not on the title slide]",
                               "[Reading order of slide 2: Tap + Text Box 1]", "[Run the slide show in Presenter view from slide 1]", "[Print: 3 Slides]", "[Save as save-water in Talks]", "[Save as PDF save-water in Talks]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same jobs in the real program. The practice file is a talk about an open day at a lighthouse.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Write speaker notes for slides 2, 3 and 4.</li><li>Click <strong>Insert</strong> &gt; <strong>Header &amp; Footer</strong>. Add the slide number and the footer <strong>Lighthouse Open Day</strong>, but not on the title slide.</li>"
                     "<li>Do the final check: <kbd>F7</kbd> for the spelling, then <strong>Review</strong> &gt; <strong>Check Accessibility</strong>. On slide 3, put the label after the picture in the <strong>Reading Order</strong> pane.</li>"
                     "<li>Click <strong>Slide Show</strong> &gt; <strong>Rehearse Timings</strong> and practise out loud. Choose <strong>No</strong> at the end.</li><li>Press <kbd>Alt</kbd> + <kbd>F5</kbd> to see Presenter view. Try <kbd>B</kbd>, and a slide number with <kbd>Enter</kbd>.</li>"
                     "<li>Look at the handouts and the Notes Pages in <strong>File</strong> &gt; <strong>Print</strong>. You do not have to print them.</li><li>Save the file, and then make a PDF.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Your notes can be different. What matters is that they are short, and that they help you to speak.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 3, 1, 2, 0, 3, 1, 0, 2, 1, 3, 2, 0, 3, 1, 0, 2, 3]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-9.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-9.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
