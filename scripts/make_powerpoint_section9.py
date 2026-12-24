"""Builds content/powerpoint-course/section-9.json (PowerPoint Basic, Section 9 Ready to Present). Run: python3 scripts/make_powerpoint_section9.py
Lesson 1 is about speaker notes, 2 about slide numbers and footers, 3 about the final check. Lessons 4 to 7 come in the next pull request.
Diagrams: scripts/make_powerpoint_diagrams.py.

Checked on 24 Dec 2026 against Microsoft support: Add speaker notes to your slides (the Notes pane is under the slide and says Click to add notes, the Notes button on the status bar shows or hides it, the audience does not
see the notes), Create speaker notes (few words on the slide, the details in the notes), Insert or change the slide numbers, date, or footer (Insert > Slide Number or Header & Footer, Slide tab, Don't show on title
slide, Apply or Apply to All), Make your PowerPoint presentations accessible (Review > Check Accessibility, a title of its own for every slide, alt text, reading order), Make slides easier to read by using the Reading Order
pane (Move Up and Move Down; the objects are read in the order of the list), Make your presentation work with a screen reader (Accessibility tab > Reading Order Pane).
Not from a Microsoft page: "short cues, not every word" is common speaking advice."""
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
}
REM = {
    1: ["Put a few words on the slide. Put what you want to say in the notes.", "Write short cues, not every word.", "Your audience does not see your notes in the slide show."],
    2: ["To add slide numbers, choose Insert, then Slide Number.", "Tick Don\u2019t show on title slide, then click Apply to All."],
    3: ["Before you present, check the spelling, the slide titles, the alt text and the reading order.", "To open the checker, choose Review, then Check Accessibility.", "The checker cannot find every problem, so read your slides too."],
}

# "In PowerPoint" boxes
NOTES = {"path": "View > Notes", "note": "There is also a <strong>Notes</strong> button at the bottom of the window. Both open or hide the Notes pane. To make the pane bigger, drag its top edge up."}
NUMBER = {"path": "Insert > Slide Number", "note": "The <strong>Header &amp; Footer</strong> box opens. On the <strong>Slide</strong> tab, tick <strong>Slide number</strong>. Then click <strong>Apply to All</strong>."}
FOOT = {"path": "Insert > Header & Footer", "note": "It is the same box. On the <strong>Slide</strong> tab, tick <strong>Footer</strong> and type the words. The theme decides where the footer and the number go."}
TITLE = {"path": "Insert > Header & Footer > Don\u2019t show on title slide", "note": "This works for slides with the <strong>Title Slide</strong> layout. <strong>Apply</strong> changes only the slide that is open, and <strong>Apply to All</strong> changes every slide."}
CHECK = {"path": "Review > Check Accessibility", "note": "A pane opens on the right with a list of problems. Click a problem to go to that slide. PowerPoint may use other names for the problems than our practice slides do."}
ORDER = {"path": "Accessibility > Reading Order Pane", "note": "The <strong>Accessibility</strong> tab opens after you click <strong>Review &gt; Check Accessibility</strong>. In PowerPoint you can move every item in the list, the title too."}


def term(word):
    return {"word": word, "say": T[word]}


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
             "checks": [*[S(n, {"kind": "text"}, f"Slide {n}: the typed number is gone", f"The text box on slide {n} {{got}}. Click it and press Delete.", gone=True) for n in (2, 3, 4)], chk("number", "Slides 2, 3 and 4 have a real slide number", "{got}. Click Slide Number, tick it, and click Apply to All.")],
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
             "checks": [chk("titles", "Every slide has a title of its own", "{got}. Change one of the titles."), P(3, "sailboat", "The picture has alt text that says what it shows", "The picture {got}. Click it, then Alt Text.", alt=["boat", "ship", "sail"])],
             "solution": lines([first("A Day on the Sea", "By Class 6"), slide("Our boat trip", "We left at nine", "The sea was calm"), slide("The boat we saw", "A boat with a red sail", "It was very fast")], "[Alt text Sailing boat, slide 3: A sailboat on the sea]")},
            {"type": "code", "title": "Your turn: the final check",
             "html": "<p>Yusuf shows these slides tomorrow. There is one problem of each kind. Find them all.</p>"
                     "<ol><li><strong>Spelling:</strong> one word on slide 2 is wrong.</li><li><strong>Title:</strong> one slide has no title. Give it one.</li><li><strong>Alt text:</strong> one picture has none.</li><li><strong>Reading order:</strong> on slide 4, the label is read before the picture.</li></ol>",
             "deck": deck(first("Animals Near My House", "By Yusuf"), slide("When I look for them", "In Febuary it is quiet", "In spring there is a lot to see"), slide("", "It sits in the old tree", "I hear it at night", pics=[owl()]),
                          only("My favourite", pics=[LABEL("He lives in our pond", 11), pic("frog", x=11, y=6.5, w=11, alt="A green frog with big eyes")]), tools=["access", "alt", "reading"], spell={"febuary": ["February"]}),
             "hint": "Slide 2: the month is February. Slide 3: type a title, such as The owl, then click the picture and write alt text. Slide 4: click Reading Order and move Frog up.",
             "checks": [chk("spelling", "There are no spelling mistakes", "{got} is not right yet.", words=["febuary"]), chk("text", "Slide 2 says February", "The first point is {got}. The month is February.", slide=2, box="body", line=1, has="february"), chk("titles", "Every slide has a title of its own", "{got}."),
                        P(3, "owl", "The owl has alt text that says what it shows", "The owl {got}. Click it, then Alt Text.", alt=["owl", "bird"]), chk("reading", "Slide 4: the picture is read before its label", "{got}. Open Reading Order and move Frog up.", slide=4, order=[{"pic": "frog"}, {"kind": "text"}])],
             "solution": lines([first("Animals Near My House", "By Yusuf"), slide("When I look for them", "In February it is quiet", "In spring there is a lot to see"), slide("The owl", "It sits in the old tree", "I hear it at night"), only("My favourite")],
                               "[Alt text Owl, slide 3: A brown owl on a branch]", "[Reading order of slide 4: Frog + Text Box 1]")},
        ]})
    return out


POS = [1, 3, 0, 2, 3, 1, 2, 0, 3, 1, 0, 2, 1, 3, 2, 0]   # where the right answer goes (0 = A) in each question with four options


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
