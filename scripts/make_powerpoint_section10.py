"""Builds content/powerpoint-course/section-10.json (PowerPoint Basic, Section 10 Final Project: Join Our Community Garden, the last section). Run: python3 scripts/make_powerpoint_section10.py
Lesson 1 is about planning, 2 about building the slides, 3 about pictures, diagrams and charts, 4 about the last checks and sharing. Lesson 5 is the final quiz, the project in three parts and the certificate.
Lessons 1 to 4 use a small talk, Clean Up Green Park. The garden talk is only in the project. Both places are made up. Diagrams: scripts/make_powerpoint_diagrams.py.

Checked on 25 Dec 2026 against Microsoft support: Tips for creating and delivering an effective presentation (18 pt or more, little text, check the spelling, practise, test the equipment, do not assume that the file works on another
computer), Export a presentation (File > Save As or Save a Copy puts a copy on a flash drive), Save PowerPoint presentations as PDF files.
Not from Microsoft: one key message (Utrecht University, Australian National University, Leiden University), one idea on each slide of a storyboard (Santa Clara University), a call to action (Maricopa Community Colleges).
"Type the titles first" and "ask someone to watch you practise" are common advice."""
import json

from make_powerpoint_section1 import ADD, PC, SHOW, chk, deck, first, img, slide
from make_powerpoint_section2 import LAYOUT, lines, only, order, two
from make_powerpoint_section4 import THEME, dress, theme
from make_powerpoint_section5 import INSERT, P, pic
from make_powerpoint_section6 import ALIGN, K, S, SAYS, SPACE, TEXTBOX, sh
from make_powerpoint_section7 import CHART, G, chart, fill
from make_powerpoint_section8 import mv, tr
from make_powerpoint_section9 import CHECK, PRESENTER, REH, nt

# Key word cards and Remember boxes, as Mark approved them (25 Dec 2026)
T = {
    "Message": "The one thing you want people to remember.",
    "Storyboard": "A quick sketch of each slide, made before you open PowerPoint.",
    "Call to action": "Words that ask people to do something, such as \u201cCome on Saturday\u201d.",
    "Draft": "A first version that you will make better later.",
    "Process diagram": "Shapes and arrows that show steps in order.",
    "Source": "Where a fact or a number comes from.",
    "Checklist": "A list of things to check, so that you do not forget any.",
    "Feedback": "What other people tell you about your work, so that you can make it better.",
    "Backup copy": "A second copy of a file, kept in another place.",
}
REM = {
    1: ["Think about your audience first. What do they need to know?", "Write your message in one sentence. Every slide should help it.", "End with a call to action."],
    2: ["Type the titles first, so that you can check the order of your talk.", "Choose the layout before you fill a slide.", "Choose one theme for the whole talk."],
    3: ["Use a picture to show, a diagram to explain steps, and a chart to compare numbers.", "Give every picture and chart alt text.", "Say where your numbers come from."],
    4: ["Finish the slides first. Then write the notes and practise.", "Ask someone to watch you practise, and use their feedback.", "Save the PDF last, after every check."],
}

# "In PowerPoint" box
COPY = {"path": "File > Save As", "note": "Choose another place, such as a USB stick or OneDrive. For a file in OneDrive, the button may be called <strong>Save a Copy</strong>. After you save, look at the name and the place at the top of the window, so that you know which copy is open."}


def term(word):
    return {"word": word, "say": T[word]}


ROUNDS = [K("round"), K("right")]   # the boxes and arrows of a process diagram


def step(x, words, y=7.5, fill="darkgreen", **kw):   # one box of a process diagram
    return sh("round", x, y, 5.8, 3.8, words, fill=fill, ts=24, **kw)


def go(x, y=8.65, **kw):   # the arrow after it
    return sh("right", x, y, 1.8, 1.5, fill="orange", line="", **kw)


def names(n):   # the names of n boxes with arrows between them, as in the solution lines
    return " + ".join(f"{'Right Arrow' if k % 2 == 0 else 'Rounded Rectangle'} {k}" for k in range(1, 2 * n))


# The garden talk (the project)
GARDEN = [first("Join Our Community Garden", "Mill Lane Garden"), two("What is our garden?", ["A garden that we all share", "Everyone can help"]), only("What will you do?"), slide("What do we grow?"),
          slide("When can you come?", "Saturday, 10 to 12", "Wednesday, 4 to 6"), slide("Come and join us!", "Visit us this Saturday", "Bring a friend")]
BEDS = [("", "Beds"), ("Vegetables", "6"), ("Fruit", "3"), ("Flowers", "2"), ("Herbs", "1")]
SKIN = "th:meadow v:2"


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    PARK = [first("Clean Up Green Park", "By Omar"), slide("Why the park needs us", "Litter on every path", "Nobody wants to sit there"), slide("What we will do", "Work in small groups", "Fill ten big bags"), slide("My new shoes", "They are blue", "I got them for my birthday"), slide("Come on Sunday at ten", "Meet at the big gate", "Bring gloves")]
    PLAN = [first("Clean Up Green Park", "By Omar"), slide("Why the park needs us"), slide("What we will do"), slide("Come on Sunday at ten")]
    out.append({
        "id": "plan-your-talk", "title": "Plan Your Talk",
        "summary": "Decide who your talk is for and what they should remember, and sketch your slides before you make them.",
        "steps": [
            {"type": "learn", "title": "One message",
             "html": "<p>In this section you use everything from Sections 1 to 9 to make a whole talk. We help Omar first. He wants people to clean up a park with him. In the last lesson, you make a talk about a garden.</p>"
                     "<p>Start with two questions. Who is your <strong>audience</strong>? What should they remember when they go home?</p><!--term-->"
                     "<p>Try it: the title <strong>My Talk</strong> tells people nothing. Type a title that shows Omar\u2019s message.</p>",
             "terms": [term("Message")], "image": img("one-message-for-the-whole-talk"), "deck": deck(first("My Talk", "By Omar"), tools=[]),
             "after": "<p>A title such as <strong>Clean Up Green Park</strong> already tells people what the talk is about and what Omar wants.</p>",
             "cheat": [{"code": "Message", "say": "The one thing people should remember"}]},
            {"type": "quiz", "ask": "Omar speaks to families who live near the park. Which message is the best?",
             "options": ["Come and clean the park with us on Sunday", "Parks", "Litter was first collected a long time ago", "I made these slides in PowerPoint"],
             "answer": 0, "explain": "It is one clear sentence, and it says what the families can do. \u201cParks\u201d is only a topic."},
            {"type": "learn", "title": "Draw it first",
             "html": "<p>Do not open PowerPoint yet. Take a sheet of paper and draw a small box for each slide.</p><!--term-->"
                     "<p>In each box, write a title and draw what people will see: a few words, a picture, a diagram or a chart. Then look at the boxes in order. Do they tell the story?</p>",
             "terms": [term("Storyboard")], "image": img("a-storyboard-on-paper"),
             "after": "<p>Your drawings can be ugly. Nobody else has to see them. It takes a minute to change a storyboard, and much longer to change finished slides.</p>",
             "cheat": [{"code": "Storyboard", "say": "One small box on paper for each slide"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "This is the last slide of the talk about the park. What will most people do after it?",
             "deck": deck(slide("The end", "Thank you for listening")), "options": ["Go home, because nobody asked them to help", "Come to the park on Sunday at ten", "Buy gloves for the clean-up", "Ask their friends to help too"],
             "answer": 0, "explain": "The slide is polite, but it does not say what to do or when. People cannot guess it."},
            {"type": "learn", "title": "End with something to do",
             "html": "<p>People remember the end of a talk well. Use it to ask for something.</p><!--term-->"
                     "<p>Try it: change this last slide. Type <strong>what</strong> people should do in the title, and <strong>when</strong> and <strong>where</strong> in the points.</p>",
             "terms": [term("Call to action")], "deck": deck(slide("The end", "Thank you for listening"), tools=[]),
             "after": "<p>For example: <strong>Come on Sunday at ten</strong>, with the points <strong>Meet at the big gate</strong> and <strong>Bring gloves</strong>. You can still say thank you with your voice.</p>",
             "cheat": [{"code": "Call to action", "say": "Ask people to do something, and say when"}], "remember": REM[1]},
            {"type": "fill", "ask": "Complete the plan.",
             "code": ["1. Think about the [[audience]].", "2. Write one [[message]].", "3. Draw a [[storyboard]]."],
             "extra": ["footer", "transition"],
             "explain": "First the people, then the message, then the slides. PowerPoint comes after that."},
            {"type": "code", "title": "Find the mistake: a slide that does not help",
             "html": "<p>Omar\u2019s message is <strong>Come and clean the park with us on Sunday</strong>. One slide does not help it.</p><p>Find that slide and delete it. Do not change the others.</p>",
             "deck": deck(*PARK, tools=["delete", "show"]),
             "hint": "Read only the titles. Which one has nothing to do with the park? Click its small slide, then click Delete.",
             "checks": [order(*[s["title"] for s in PARK if s is not PARK[3]], label="The slide that does not help is gone, and the others are still there")],
             "solution": lines([s for s in PARK if s is not PARK[3]])},
            {"type": "code", "title": "Your turn: from storyboard to slides",
             "html": "<p>Here is Omar\u2019s storyboard. The first slide is ready. Add the other three. Type only the <strong>titles</strong>, and leave the big boxes empty.</p>"
                     "<ol><li>Clean Up Green Park</li><li>Why the park needs us</li><li>What we will do</li><li>Come on Sunday at ten</li></ol>",
             "deck": deck(PLAN[0], tools=["new", "delete", "move"]),
             "hint": "Click New Slide, then type the title. Do this three times. If a slide is in the wrong place, use Move up or Move down.",
             "checks": [chk("slides", "There are four slides", "There should be four slides. There are {got}.", is_=4), order(*[s["title"] for s in PLAN], label="The titles are the same as in the storyboard, in order")],
             "solution": lines(PLAN), "powerpoint": ADD},
        ]})

    # ---------- Lesson 2 ----------
    EMPTY = [first("Clean Up Green Park", "By Omar"), slide("Why the park needs us"), slide("Come on Sunday at ten")]
    MIXED = dress("th:harbour", first("Clean Up Green Park", "By Omar"), slide("What to bring, and where to meet", "Strong gloves", "A bottle of water", "The big gate", "Ten in the morning")) + dress("th:sunset v:4", slide("After the work", "Soup for everyone", "Games by the lake"))
    SPLIT = [first("Clean Up Green Park", "By Omar"), slide("What to bring", "Strong gloves", "A bottle of water"), slide("Where to meet", "The big gate", "Ten in the morning"), slide("After the work", "Soup for everyone", "Games by the lake")]
    BARE = [first("Clean Up Green Park", "By Omar"), slide("Who brings what?"), slide("How we will do it"), slide("Where to meet")]
    out.append({
        "id": "build-your-slides", "title": "Build Your Slides",
        "summary": "Work in three rounds: first the titles, then the layouts and points, and last one theme for every slide.",
        "steps": [
            {"type": "learn", "title": "Start with a draft",
             "html": "<p>Do not try to finish slide 1 before you start slide 2. Go through the whole talk three times.</p><!--term-->"
                     "<p>Omar has typed all his titles. The order is right, so now he adds the points.</p><p>Try it: click slide 2 and type two short points that say why the park needs help.</p>",
             "terms": [term("Draft")], "image": img("titles-first-then-details"), "deck": deck(*EMPTY, tools=[]),
             "after": "<p>Two or three points are enough. You will tell people the rest.</p>",
             "cheat": [{"code": "Draft", "say": "First titles, then points, then the theme"}]},
            {"type": "quiz", "ask": "Why do you type all the titles before the points?",
             "options": ["You can check the order of the talk early", "PowerPoint does not let you type points first", "Titles are the only words people read", "It makes the file smaller"],
             "answer": 0, "explain": "With only titles, it is quick to move or delete a slide. Nothing is lost."},
            {"type": "learn", "title": "The right boxes for the job",
             "html": "<p>Look at your storyboard again. What goes on each slide? Choose the layout that has a place for it.</p>"
                     "<p>Try it: Omar wants a photo of the lake beside these words. Click <strong>Layout</strong> and choose <strong>Two Content</strong>.</p>",
             "image": img("which-layout-do-you-need"), "deck": deck(slide("Our lake", "Ducks live here", "So do frogs"), tools=["layout"]),
             "after": "<p>Now there is an empty box on the right. The photo will have its own place, and it cannot cover the words.</p>",
             "powerpoint": LAYOUT, "cheat": [{"code": "Two Content", "say": "Words beside a picture"}, {"code": "Title Only", "say": "Room for your own diagram"}]},
            {"type": "learn", "title": "One look for the whole talk",
             "html": "<p>The theme comes last. Then you see how it looks with real words.</p><p>Try it: click <strong>Themes</strong> and choose one. Look at the small slides. Then try another <strong>variant</strong>.</p>",
             "deck": deck(first("Clean Up Green Park", "By Omar"), PARK[1], PARK[2], tools=["theme", "variant"]),
             "after": "<p>Every slide changed at the same time. Choose a look with strong contrast, so that people at the back can read it too.</p>",
             "powerpoint": THEME, "cheat": [{"code": "Design > Themes", "say": "One look for every slide"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "You choose the theme Harbour. Which slides change?",
             "deck": deck(first("Clean Up Green Park", "By Omar"), PARK[1], PARK[2]), "options": ["All three slides", "Only the slide that is open", "Only the title slide", "Only slides that you add later"],
             "answer": 0, "explain": "A theme is for the whole presentation. That is why your talk gets one look with one click."},
            {"type": "fill", "ask": "Put the three rounds in order.",
             "code": ["1. Type all the [[titles]].", "2. Choose a [[layout]], add points.", "3. Choose one [[theme]]."],
             "extra": ["PDF", "footer"],
             "explain": "When the order and the words are right, one click gives the talk its look."},
            {"type": "code", "title": "Find the mistake: two ideas and two looks",
             "html": "<p>This talk has two problems.</p><ul><li>Slide 2 has <strong>two ideas</strong>. Give each idea a slide of its own, with the titles <strong>What to bring</strong> and <strong>Where to meet</strong>. Each slide needs its two points.</li>"
                     "<li>The last slide has <strong>another look</strong>. Give every slide the theme <strong>Harbour</strong>.</li></ul>",
             "deck": deck(*MIXED, at=2, tools=["new", "duplicate", "delete", "move", "theme"]),
             "hint": "Click slide 2, then Duplicate. Now change the title of each copy and delete the two points that do not belong there. At the end, click Themes and choose Harbour.",
             "checks": [order(*[s["title"] for s in SPLIT], label="Each idea has a slide of its own"), chk("text", "Slide 2 says what to bring: gloves", "Slide 2 should have the point Strong gloves. The box says {got}.", slide=2, box="body", has="gloves"), chk("lines", "Slide 2 has two points", "Slide 2 should have two points: the gloves and the water. It has {got}.", slide=2, box="body", is_=2),
                        chk("text", "Slide 3 says where to meet: the gate", "Slide 3 should have the point The big gate. The box says {got}.", slide=3, box="body", has="gate"), chk("lines", "Slide 3 has two points", "Slide 3 should have two points: the gate and the time. It has {got}.", slide=3, box="body", is_=2), theme("Every slide has the theme Harbour", "{got}. It should be Harbour.", is_="harbour")],
             "solution": lines(SPLIT, "[Theme: Harbour]")},
            {"type": "code", "title": "Your turn: layouts, points and a theme",
             "html": "<p>Omar\u2019s titles are ready. Do the next two rounds.</p>"
                     "<ol><li>Slide 2 compares two groups. Give it the layout <strong>Two Content</strong>. Type <strong>one or two points</strong> in each box: what people bring, and what Omar brings.</li><li>Slide 3 gets a diagram later. Give it the layout <strong>Title Only</strong>.</li>"
                     "<li>Slide 4: type <strong>two or three points</strong> about the place and the time. Use 18 words or fewer.</li><li>Choose <strong>one theme</strong> for the whole talk, but not Plain.</li></ol>",
             "deck": deck(*BARE, at=2, tools=["layout", "theme", "variant"]),
             "hint": "Click the small slide first, and then Layout. For the theme, click Themes. It changes every slide.",
             "checks": [chk("layout", "Slide 2 has the layout Two Content", "Slide 2 should have the layout Two Content. It has {got}.", slide=2, is_="two"), chk("lines", "Slide 2: one or two points in the left box", "The left box on slide 2 should have one or two points. It has {got}.", slide=2, box="body", min=1, max=2),
                        chk("lines", "Slide 2: one or two points in the right box", "The right box on slide 2 should have one or two points. It has {got}.", slide=2, box="body2", min=1, max=2), chk("layout", "Slide 3 has the layout Title Only", "Slide 3 should have the layout Title Only. It has {got}.", slide=3, is_="only"),
                        chk("lines", "Slide 4 has two or three points", "Slide 4 should have two or three points. It has {got}.", slide=4, box="body", min=2, max=3), chk("few_words", "The points on slide 4 have 18 words or fewer in all", "Use 18 words or fewer on slide 4. Now there are {got}.", slide=4, box="body", max=18),
                        theme("Every slide has the same theme, and it is not Plain", "{got}. Choose one theme for every slide.", not_="plain")],
             "solution": lines([BARE[0], two("Who brings what?", ["You bring gloves"], ["We bring bags", "We bring soup"]), only("How we will do it"), slide("Where to meet", "At the big gate", "Sunday at ten")], "[Theme: Sunset]")},
        ]})

    # ---------- Lesson 3 ----------
    BAGS = [("", "Bags"), ("Path", "5"), ("Lake", "9"), ("Playground", "4")]
    LAKE = two("Our park", ["One lake", "Forty old trees"])
    THREE = [step(3, "Meet", 6.6), go(9.4, 8.2), step(12.4, "Collect", 8.8), go(20.2, 9.2), step(23.6, "Sort", 7.2)]
    GAPS = [step(1.8, "Meet"), go(7.8), step(9.8, "Collect"), go(17.4), step(24.6, "Sort")]
    out.append({
        "id": "add-a-picture-a-diagram-and-a-chart", "title": "Add a Picture, a Diagram and a Chart",
        "summary": "Choose the best way to show an idea, line up a diagram, and say where your numbers come from.",
        "steps": [
            {"type": "learn", "title": "What do you want to show?",
             "html": "<p>Ask a question about each slide. The answer tells you what to use.</p><ul><li>What does it look like? Use a <strong>picture</strong>.</li><li>What happens first, and what comes next? Use a <strong>diagram</strong>.</li><li>Which is the most? Use a <strong>chart</strong>.</li></ul>"
                     "<p>Try it: click <strong>Pictures</strong> and insert the <strong>Tree</strong>. Then click <strong>Alt Text</strong> and say what the picture shows.</p>",
             "image": img("picture-diagram-or-chart"), "deck": deck(LAKE, tools=["picture"]),
             "after": "<p>Good alt text is short: <strong>A tall green tree</strong>. Some slides need only words, and that is fine too.</p>",
             "powerpoint": INSERT, "cheat": [{"code": "Picture", "say": "Shows what something looks like"}, {"code": "Chart", "say": "Compares numbers"}]},
            {"type": "quiz", "ask": "Three groups filled 5, 9 and 4 bags. You want people to see quickly which group filled the most. What do you use?",
             "options": ["A column chart", "A photo of the bags", "A diagram with three arrows", "A long sentence"],
             "answer": 0, "explain": "The tallest column shows the answer at once. A photo cannot show who filled which bag."},
            {"type": "learn", "title": "Steps in a straight row",
             "html": "<p>What will happen on Sunday? A diagram with boxes and arrows shows it.</p><!--term-->"
                     "<p>Try it: this diagram is crooked.</p><ol><li>Hold down <kbd>Shift</kbd> and click every box and arrow, or use the <strong>Selection Pane</strong>.</li><li>Click <strong>Align</strong>, then <strong>Align Middle</strong>.</li><li>Click <strong>Align</strong> again, then <strong>Distribute Horizontally</strong>.</li></ol>",
             "terms": [term("Process diagram")], "image": img("a-process-diagram"), "deck": deck(only("How we will do it", pics=THREE), tools=["draw"]),
             "after": "<p>First the row is straight, and then the gaps are equal. Now group everything, and you can move the diagram as one object.</p>",
             "powerpoint": {**ALIGN, "note": ALIGN["note"] + " " + SPACE["note"]}, "cheat": [{"code": "Process diagram", "say": "Boxes and arrows for steps in order"}, {"code": "Align Middle, Distribute", "say": "A straight row with equal gaps"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select all the boxes and arrows and click Distribute Horizontally. What changes?",
             "deck": deck(only("How we will do it", pics=GAPS)), "options": ["The gaps become equal", "The boxes get the same colour", "The words get bigger", "The first box and the last box change places"],
             "answer": 0, "explain": "The first and the last object stay where they are. The others move until all the gaps are the same."},
            {"type": "learn", "title": "Where is the number from?",
             "html": "<p>Did you count something yourself, or did you read it somewhere? Tell people. Then they can trust your chart.</p><!--term-->"
                     "<p>Try it: click <strong>Text Box</strong> and type <strong>Source: our own count, last spring</strong>. Drag the text box to the empty space under the chart.</p>",
             "terms": [term("Source")], "image": img("a-number-with-its-source"),
             "deck": deck(only("How many bags did we fill?", pics=[chart(*BAGS, title="Bags of litter", leg=False, h=10, alt="Column chart: the lake group filled the most bags, nine")]), tools=["textbox", "size", "place"]),
             "after": "<p>Keep it short: who counted, and when. For a fact from a website, write the name of the site and the date.</p>",
             "powerpoint": TEXTBOX, "cheat": [{"code": "Source", "say": "Who counted it, and when"}], "remember": REM[3]},
            {"type": "fill", "ask": "Choose the best way to show each idea.",
             "code": ["The old bridge: a [[picture]]", "How to make tea: a [[diagram]]", "Votes for 4 films: a [[chart]]"],
             "extra": ["footer", "theme"],
             "explain": "A picture shows a thing, a diagram shows steps, and a chart compares numbers."},
            {"type": "code", "title": "Find the mistake: made too quickly",
             "html": "<p>Omar made these two slides very late in the evening.</p><ul><li>Slide 1: the tree is <strong>stretched</strong>. Give it its real shape again.</li><li>Slide 2: the chart still has <strong>sample words and numbers</strong>. Take them away, so that only <strong>Bags</strong> and the three places are left.</li></ul>",
             "deck": deck(two("Our park", ["One lake", "Forty old trees"], pics=[pic("tree", x=17.5, y=6.5, w=13.5, h=6, alt="A tall green tree")]),
                          only("How many bags did we fill?", pics=[chart(("", "Bags", "Series 2", "Series 3"), ("Path", "5", "2.4", "2"), ("Lake", "9", "4.4", "2"), ("Playground", "4", "1.8", "3"), ("Category 4", "4.5", "2.8", "5"), title="Bags of litter", alt="Column chart: the lake group filled the most bags, nine")]), tools=["size", "place", "cdata"]),
             "hint": "Click the tree, then Reset Picture. On slide 2, click the chart and then Edit Data. Delete the columns of Series 2 and Series 3, and the row Category 4.",
             "checks": [P(1, "tree", "Slide 1: the tree is not stretched", "tree {got}. Click it, then click Reset Picture.", whole=True), P(1, "tree", "Slide 1: all of the tree is on the slide, beside the words", "tree {got}.", inside=True, clear=True), G(2, "Slide 2: only Omar\u2019s own words and numbers are in the chart", "on slide 2 {got}. Click Edit Data.", cells=[list(r) for r in BAGS])],
             "solution": lines([LAKE, only("How many bags did we fill?")], "[Picture Tree, slide 1: Reset, 9 cm wide, 19 cm from the left, 5.5 cm from the top]", "[Change Chart 1, slide 2: Delete column D, Delete column C, Delete row 5]")},
            {"type": "code", "title": "Your turn: show it three ways",
             "html": "<p>Three slides are still empty.</p>"
                     "<ol><li>Slide 1: insert the <strong>Tree</strong> in the empty box. Give it alt text with the word <strong>tree</strong>.</li><li>Slide 2: add the last box. Insert a <strong>Rounded Rectangle</strong> with the word <strong>Sort</strong>, and put it after the second arrow. Then line up all the boxes and arrows in one straight row with equal gaps.</li>"
                     "<li>Slide 3: insert a <strong>chart</strong> with these numbers of <strong>Bags</strong>: Path 5, Lake 9, Playground 4. Give it a <strong>chart title</strong> of your own and <strong>alt text</strong>.</li></ol>",
             "deck": deck(LAKE, only("How we will do it", pics=[step(3, "Meet"), go(9.6), step(12.2, "Collect", 8.4), go(18.8, 9)]), slide("How many bags did we fill?"), tools=["picture", "draw", "charts"]),
             "hint": "On slide 2, drag the new box to the right side first. Select everything, then use Align Middle and Distribute Horizontally. In the grid of the chart, delete the sample columns and rows that you do not need.",
             "checks": [P(1, "tree", "Slide 1: the tree is in the empty box", "tree {got}. It should be in the empty box on slide 1.", box="body2"), P(1, "tree", "Slide 1: the alt text describes the tree", "tree {got}. Click it, then Alt Text.", alt=["tree"]),
                        S(2, SAYS("Sort"), "Slide 2: there is a box that says Sort", "box Sort {got}.", fits=True), chk("row", "Slide 2: the boxes and arrows are in one straight row", "The boxes and arrows {got}. Select them all, then use Align Middle.", slide=2, of=ROUNDS, min=5, how="middle"),
                        chk("row", "Slide 2: the gaps are equal, and the order is Meet, Collect, Sort", "The boxes and arrows {got}. Use Distribute Horizontally.", slide=2, of=ROUNDS, min=5, gaps="across", order=["Meet", "Collect", "Sort"]), chk("shapes", "Slide 2: the whole diagram is on the slide, below the title", "{got}.", slide=2, of=ROUNDS, min=5, inside=True, clear=True),
                        G(3, "Slide 3: the chart has the bags from the three places", "on slide 3 {got}.", cells=[list(r) for r in BAGS]), G(3, "Slide 3: the chart has a title of its own", "on slide 3 {got}. Click Chart Title.", title=True), G(3, "Slide 3: the chart has alt text", "on slide 3 {got}. Click Alt Text.", alt=True)],
             "solution": lines([LAKE, only("How we will do it"), slide("How many bags did we fill?")], "[Insert Tree on slide 1]", "[Alt text Tree, slide 1: A tall green tree]", "[Insert Rounded Rectangle on slide 2: Sort]", "[Shape Rounded Rectangle 5, slide 2: 5.8 cm wide, 3.8 cm high, 24 cm from the left, 7 cm from the top, Fill Dark Green, Text 24 pt]",
                               f"[Align Middle, slide 2: {names(3)}]", f"[Distribute Horizontally, slide 2: {names(3)}]", "[Insert Column Chart on slide 3]", fill(*BAGS, n=3, what="Chart"), "[Change Chart 1, slide 3: Title Bags of litter]", "[Alt text Chart 1, slide 3: Column chart: the lake group filled the most bags]"), "powerpoint": CHART},
        ]})

    # ---------- Lesson 4 ----------
    TWICE = [first("Clean Up Green Park", "By Omar"), slide("Where to meet", "At the big gate", "Walk form there to the lake"), slide("Where to meet", "Strong gloves", "A bottle of water")]
    READY = [first("Clean Up Green Park", "By Omar"), slide("Why the park needs us", "Litter on every path", "Nobody wants to sit there"), slide("Come on Sunday at ten", "Meet at the big gate", "Bring gloves")]
    out.append({
        "id": "check-practise-and-share", "title": "Check, Practise and Share",
        "summary": "Work through a checklist, let somebody watch you practise, and keep a second copy in a safe place.",
        "steps": [
            {"type": "learn", "title": "Use a checklist",
             "html": "<p>You have looked at your slides many times, so it is easy to miss a mistake. A list helps you.</p><!--term-->"
                     "<p>Try it: click <strong>Check Accessibility</strong> and repair the problem it finds. Then read slide 2 yourself. Which wrong word did the checker <strong>not</strong> find?</p>",
             "terms": [term("Checklist")], "image": img("the-last-checklist"),
             "deck": deck(first("Clean Up Green Park", "By Omar"), slide("", "We meat at the gate", "Bring strong gloves"), tools=["access"]),
             "after": "<p>The slide had no title. The wrong word is <strong>meat</strong>: Omar means <strong>meet</strong>. Meat is a real word, so the computer may not see the mistake.</p>",
             "powerpoint": CHECK, "cheat": [{"code": "Checklist", "say": "Go through it before every talk"}]},
            {"type": "quiz", "ask": "Which mistake can the spelling checker miss?",
             "options": ["We met last weak", "We met lasst week", "We mett last week", "Wee met last wekk"],
             "answer": 0, "explain": "\u201cweak\u201d is a real word, but here it should be \u201cweek\u201d. Read every slide slowly yourself."},
            {"type": "learn", "title": "Practise with somebody",
             "html": "<p>Finish your slides first, and then practise out loud. Do it once alone and once with a person who listens.</p><!--term-->"
                     "<p>Ask your listener three questions:</p><ul><li>What was my message?</li><li>Could you read everything?</li><li>Did I speak too fast?</li></ul><p>Try it: click <strong>Rehearse Timings</strong> and give this short talk to somebody. If you are alone, record your voice and listen to it.</p>",
             "terms": [term("Feedback")], "deck": deck(*[{**s, "notes": w} for s, w in zip(READY, ("Say hello.\nAsk: who walks in the park?", "Show the photo of the path.\nStory: the bottle in the tree", "Say the day two times.\nThank them."))], tools=["rehearse", "notes"]),
             "after": "<p>Can your listener tell you the message in one sentence? Then your talk works. If not, change the slides or the words, and try again.</p>",
             "powerpoint": REH, "cheat": [{"code": "Feedback", "say": "Ask: what was my message?"}]},
            {"type": "learn", "title": "Keep a second copy",
             "html": "<p>Laptops break, and people forget them at home. Do not let that stop your talk.</p><!--term-->"
                     "<p>Try it: the file <strong>clean-up</strong> is in <strong>Documents</strong>. Click <strong>Save As</strong> and save it with the same name in the folder <strong>USB stick</strong>.</p>",
             "terms": [term("Backup copy")], "image": img("one-file-and-a-backup-copy"),
             "deck": deck(*READY, tools=["pdf"], save={"folders": ["Documents", "USB stick"], "name": "Presentation1", "saved": {"name": "clean-up", "folder": "Documents"}}),
             "after": "<p>Now there are two copies. Take a PDF with you too. If the other computer has no PowerPoint, you can still show your slides.</p>",
             "powerpoint": COPY, "cheat": [{"code": "Backup copy", "say": "File > Save As, in another place"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "On Monday you save a backup copy on a USB stick. On Tuesday you change slide 2 on your laptop and save. What is on the USB stick?",
             "options": ["The slides from Monday", "The new slides from Tuesday", "Nothing, the copy is deleted", "Only slide 2"],
             "answer": 0, "explain": "The copy is a separate file, so it does not change by itself. After you change your talk, make a new copy."},
            {"type": "fill", "ask": "Put the last jobs in order.",
             "code": ["1. [[Check]] every slide.", "2. Practise and get [[feedback]].", "3. Save a [[PDF]] to share."],
             "extra": ["storyboard", "Crop"],
             "explain": "Feedback can change your slides. That is why the PDF comes last."},
            {"type": "code", "title": "Find the mistake: no red lines",
             "html": "<p>PowerPoint shows no red lines on these slides, but there are <strong>two mistakes</strong>.</p><ul><li>One word is a real word in the wrong place.</li><li>Two slides have the same title. Give slide 3 a title that fits its points. Use the word <strong>bring</strong>.</li></ul>",
             "deck": deck(*TWICE, at=2, tools=["access"]),
             "hint": "Read the second point on slide 2 slowly. Then look at the points on slide 3: what are the gloves and the water for? What to bring is a good title.",
             "checks": [chk("text", "Slide 2 says Walk from there to the lake", "The second point on slide 2 should be: Walk from there to the lake. It is {got}.", slide=2, box="body", line=2, is_="Walk from there to the lake"), chk("text", "The title of slide 3 has the word bring", "The title of slide 3 is {got}. Use the word bring.", slide=3, box="title", has="bring"), chk("titles", "Every slide has a title of its own", "{got}.")],
             "solution": lines([TWICE[0], slide("Where to meet", "At the big gate", "Walk from there to the lake"), slide("What to bring", "Strong gloves", "A bottle of water")])},
            {"type": "code", "title": "Your turn: the last jobs",
             "html": "<p>Omar\u2019s slides are finished. Work through his checklist.</p>"
                     "<ol><li><strong>Notes:</strong> write 3 words or more for slide 2 and for slide 3.</li><li><strong>Transition:</strong> the same calm one on every slide: Fade, Push or Wipe, in 1 second or less.</li><li><strong>Slide numbers:</strong> on slides 2 and 3, but not on the title slide.</li>"
                     "<li><strong>Save</strong> the file as <strong>clean-up</strong> in the <strong>Park</strong> folder.</li><li>Create a <strong>PDF</strong> with the same name in the same folder.</li></ol>",
             "deck": deck(*READY, at=2, tools=["notes", "transitions", "footer", "pdf"], save={"folders": ["Documents", "Park"], "name": "Presentation1"}),
             "hint": "For the transition, choose Fade and click Apply To All. For the numbers, tick Slide number and Don\u2019t show on title slide, then click Apply to All. Save and create the PDF last.",
             "checks": [*[nt(k, f"Slide {k} has notes", f"Slide {k} {{got}}. Write 3 words or more under the slide.", min=3) for k in (2, 3)], tr("Every slide has the same calm transition: Fade, Push or Wipe", "{got}. Choose one transition, then click Apply To All.", same=True, is_=["fade", "push", "wipe"]), tr("Every transition takes 1 second or less", "{got}. Change the Duration, then click Apply To All.", max=1),
                        chk("number", "Slides 2 and 3 have a slide number", "{got}. Click Slide Number, tick it, and click Apply to All."), chk("number", "The title slide has no number", "{got}. Tick Don\u2019t show on title slide, then click Apply to All.", slide=1, is_=False),
                        chk("saved", "The file is saved as clean-up in the Park folder", "Click Save As. The file {got}.", name="clean-up", folder="Park"), chk("pdf", "The PDF clean-up is in the Park folder", "Click Create PDF. The PDF {got}.", name="clean-up", folder="Park")],
             "solution": lines(READY, "[Transition of all slides: Fade, 0.7 seconds]", "[Notes of slide 2: Show the photo of the path / Ask: who has seen it?]", "[Notes of slide 3: Say the day two times / Thank them]", "[Slide numbers: on, not on the title slide]", "[Save as clean-up in Park]", "[Save as PDF clean-up in Park]")},
        ]})

    # ---------- Lesson 5 ----------
    PART2 = dress(SKIN, *GARDEN)
    PART2[2] = {**PART2[2], "pics": [step(1.8, "Plant", 6.5), go(8, 8.6), step(10.2, "Water", 8.4), go(16.6, 7), step(18.6, "Pick", 6.8), go(24.8, 9.4)]}
    PART3 = dress(SKIN, *GARDEN)
    PART3[1] = {**PART3[1], "pics": [pic("flower", "body2", alt="A pink flower with green leaves")]}
    PART3[2] = {**PART3[2], "pics": [q for k, w in enumerate(("Plant", "Water", "Pick", "Share")) for q in ([step(round(1.8 + k * 8.26, 2), w, grp=1)] + ([go(round(7.93 + k * 8.26, 2), grp=1)] if k < 3 else []))]}
    PART3[3] = {**PART3[3], "pics": [chart(*BEDS, title="Beds in our garden", leg=False, alt="Column chart: six of the twelve beds are for vegetables", box="body")]}
    PART3[5] = {**PART3[5], "title": "", "body": ["Visit us this Satuday", "Bring a friend"]}
    out.append({
        "id": "final-quiz-and-project", "title": "Final Quiz and Project: Join Our Community Garden",
        "certificate": True, "certificate_text": "and made a talk with a theme, a picture, a diagram, a chart and speaker notes.",
        "summary": "Check what you learned in the whole course, make the garden talk in three parts, and print your certificate.",
        "steps": [
            {"type": "learn", "title": "Section 10 in a nutshell",
             "html": "<ul><li><strong>Plan:</strong> think about your audience, write one message and draw a storyboard.</li><li><strong>Build:</strong> titles first, then layouts and points, then one theme.</li><li><strong>Show:</strong> a picture, a diagram or a chart, with alt text and a source.</li>"
                     "<li><strong>Check and practise:</strong> use a checklist and ask for feedback.</li><li><strong>Share:</strong> keep a backup copy, and save the PDF last.</li></ul><p>Next: eight questions about the whole course, and then your final project.</p>"},
            {"type": "quiz", "ask": "Which keys add a new slide in PowerPoint for Windows?",
             "options": ["Ctrl + M", "Ctrl + S", "Ctrl + Z", "F5"],
             "answer": 0, "explain": "Ctrl + S saves, Ctrl + Z takes back the last thing you did, and F5 starts the slide show."},
            {"type": "quiz", "ask": "A slide has a long paragraph. What helps your audience the most?",
             "options": ["Change it into a few short points", "Make the letters smaller, so that it fits", "Use a pale colour for the text", "Read it aloud, word for word"],
             "answer": 0, "explain": "Short points are quick to read. You tell the rest, and your notes help you."},
            {"type": "quiz", "ask": "You make a picture bigger. How do you keep its shape?",
             "options": ["Drag a corner handle", "Drag the handle on its right side", "Drag the handle at its top", "Crop it first"],
             "answer": 0, "explain": "A corner changes the width and the height together. A handle on a side stretches the picture."},
            {"type": "quiz", "ask": "Every slide should have a title of its own.", "options": ["True", "False"], "answer": 0,
             "explain": "True. Titles help everybody to follow, and people who use a screen reader find slides by their titles."},
            {"type": "quiz", "ask": "Half of your class walks to school, a third comes by bus, and the rest cycle. Which chart shows these parts of a whole?",
             "options": ["A pie chart", "A table with one cell", "A process diagram", "A shape with an outline"],
             "answer": 0, "explain": "The whole pie is the whole class, and each slice is one part of it."},
            {"type": "quiz", "ask": "The more things move on a slide, the better people listen.", "options": ["True", "False"], "answer": 1,
             "explain": "False. People watch the movement and miss your words. Use it only when something should appear later."},
            {"type": "quiz", "ask": "You move three boxes and two arrows together all the time. What makes this easier?",
             "options": ["Group them", "Send them to the back", "Give them a thicker outline", "Change the layout of the slide"],
             "answer": 0, "explain": "A group moves as one object. You can ungroup it later."},
            {"type": "quiz", "ask": "Your talk is ready and you make a PDF. Then you see a wrong date. What do you do?",
             "options": ["Correct the .pptx file and make a new PDF", "Correct the date in the notes", "Print the PDF again", "Start a new presentation"],
             "answer": 0, "explain": "The PDF does not change with the slides. Correct the .pptx file first, and then save the PDF again."},
            {"type": "fill", "ask": "One last time: complete the sentences.",
             "code": ["Boxes for words: [[placeholders]]", "One look for every slide: a", "[[theme]]", "Words only you see: [[notes]]"],
             "extra": ["footers", "handout"],
             "explain": "You know the tools now. The next steps put them together."},
            {"type": "code", "project": True, "title": "Project part 1: the slides",
             "html": "<p>Zara speaks to her new neighbours. Her message is: <strong>come to the garden this Saturday</strong>. Make her six slides.</p>"
                     "<ol><li><strong>Join Our Community Garden</strong>. The subtitle is <strong>Mill Lane Garden</strong>.</li><li><strong>What is our garden?</strong> Layout <strong>Two Content</strong>. Type <strong>two or three points</strong> in the left box. The right box stays empty for a picture.</li><li><strong>What will you do?</strong> Layout <strong>Title Only</strong>.</li>"
                     "<li><strong>What do we grow?</strong> Layout <strong>Title and Content</strong>. The box stays empty for a chart.</li><li><strong>When can you come?</strong> Two or three points, with 18 words or fewer: Saturday, 10 to 12, and Wednesday, 4 to 6.</li><li><strong>Come and join us!</strong> Two or three points that ask people to do something.</li></ol>"
                     "<p>Then choose <strong>one theme</strong> for the whole talk, but not Plain. Save the file as <strong>garden-talk</strong> in the <strong>Garden</strong> folder.</p>",
             "deck": deck(first(), tools=["new", "show", "layout", "duplicate", "delete", "move", "design"], save={"folders": ["Documents", "Garden"], "name": "Presentation1"}),
             "hint": "Type all six titles first. Then click each small slide, choose its layout and type the points. The theme comes after that, and Save As is the last job. If you change something later, save again.",
             "checks": [chk("slides", "There are six slides", "There should be six slides. There are {got}.", is_=6), order(*[s["title"] for s in GARDEN], label="The six titles are right, and in the right order"), chk("text", "The subtitle is Mill Lane Garden", "The subtitle on slide 1 should be: Mill Lane Garden. It is {got}.", slide=1, box="subtitle", is_="Mill Lane Garden"),
                        *[chk("layout", f"Slide {k} has the layout {n}", f"Slide {k} should have the layout {n}. It has {{got}}.", slide=k, is_=v) for k, n, v in ((2, "Two Content", "two"), (3, "Title Only", "only"), (4, "Title and Content", "content"))],
                        *[chk("lines", f"Slide {k} has two or three points", f"Slide {k} should have two or three points{' in the left box' if k == 2 else ''}. It has {{got}}.", slide=k, box="body", min=2, max=3) for k in (2, 5, 6)], chk("few_words", "Slide 5 has 18 words or fewer in its points", "Use 18 words or fewer on slide 5. Now there are {got}.", slide=5, box="body", max=18),
                        theme("Every slide has the same theme, and it is not Plain", "{got}. Choose one theme for every slide.", not_="plain"), chk("contrast", "All the text is easy to read", "Some text is hard to read: {got}. Choose another variant or background.", min=4.5), chk("saved", "The file is saved as garden-talk in the Garden folder", "Click Save As. The file {got}.", name="garden-talk", folder="Garden")],
             "solution": lines(GARDEN, "[Theme: Meadow, variant 2]", "[Save as garden-talk in Garden]")},
            {"type": "code", "project": True, "title": "Project part 2: a picture, a diagram and a chart",
             "html": "<p>Part 1 is finished. Now three slides get something to look at.</p>"
                     "<ol><li><strong>Slide 2:</strong> insert the <strong>Flower</strong> in the empty box. Give it alt text with the word <strong>flower</strong>.</li><li><strong>Slide 3:</strong> the diagram has no end. Insert a <strong>Rounded Rectangle</strong> with the word <strong>Share</strong>, about <strong>5.8 cm</strong> wide, after the last arrow. Its words must be easy to read. "
                     "Then put all the boxes and arrows in <strong>one straight row</strong> with <strong>equal gaps</strong>, and make them <strong>one group</strong>.</li><li><strong>Slide 4:</strong> insert a <strong>chart</strong> with the number of <strong>Beds</strong>: Vegetables 6, Fruit 3, Flowers 2, Herbs 1. The chart title is <strong>Beds in our garden</strong>. Give it alt text. You can choose a column chart or a pie chart.</li></ol>",
             "deck": deck(*PART2, at=2, tools=["picture", "draw", "charts", "show"]),
             "hint": "On slide 3, drag the new box to the right side of the slide first. Select everything with Shift or in the Selection Pane. Then click Align Middle, Distribute Horizontally and Group, in this order. In the chart, type over the sample words, and delete the columns that you do not need.",
             "checks": [P(2, "flower", "Slide 2: the flower is in the empty box and not stretched", "flower {got}. It should be in the empty box on slide 2.", box="body2", whole=True), P(2, "flower", "Slide 2: the alt text describes the flower", "flower {got}. Click it, then Alt Text.", alt=["flower"]),
                        S(3, SAYS("Share"), "Slide 3: there is a new box that says Share", "box Share {got}.", min_w=5, max_w=6.5, fits=True), S(3, SAYS("Share"), "Slide 3: the word Share is easy to read", "box Share {got}.", contrast=4.5), chk("row", "Slide 3: the boxes and arrows are in one straight row", "The boxes and arrows {got}. Select them all, then use Align Middle.", slide=3, of=ROUNDS, min=7, how="middle"),
                        chk("row", "Slide 3: the gaps are equal, and the order is Plant, Water, Pick, Share", "The boxes and arrows {got}. Use Distribute Horizontally.", slide=3, of=ROUNDS, min=7, gaps="across", order=["Plant", "Water", "Pick", "Share"]), chk("shapes", "Slide 3: the whole diagram is on the slide, below the title", "{got}.", slide=3, of=ROUNDS, min=7, inside=True, clear=True),
                        chk("group", "Slide 3: the diagram is one group", "The boxes and arrows {got}.", slide=3, of=ROUNDS), G(4, "Slide 4: the chart has the numbers of the four kinds of beds", "on slide 4 {got}.", cells=[list(r) for r in BEDS]), G(4, "Slide 4: the chart title says Beds in our garden", "on slide 4 {got}.", title=["beds in our garden"]), G(4, "Slide 4: the chart has alt text", "on slide 4 {got}. Click it, then Alt Text.", alt=True)],
             "solution": lines(GARDEN, "[Insert Flower on slide 2]", "[Alt text Flower, slide 2: A pink flower with green leaves]", "[Insert Rounded Rectangle on slide 3: Share]", "[Shape Rounded Rectangle 7, slide 3: 5.8 cm wide, 3.8 cm high, 26.6 cm from the left, 7 cm from the top, Fill Dark Green, Text 24 pt]",
                               f"[Align Middle, slide 3: {names(4)}]", f"[Distribute Horizontally, slide 3: {names(4)}]", f"[Group, slide 3: {names(4)}]", "[Insert Column Chart on slide 4]", fill(*BEDS, n=4, what="Chart"), "[Change Chart 1, slide 4: Title Beds in our garden]", "[Alt text Chart 1, slide 4: Column chart: six of the twelve beds are for vegetables]")},
            {"type": "code", "project": True, "title": "Project part 3: ready to present",
             "html": "<p>Your talk is nearly ready. A helper changed <strong>slide 6</strong> and made two mistakes.</p>"
                     "<ol><li><strong>Slide 6:</strong> it has no title now. Type <strong>Come and join us!</strong> again, and repair the spelling mistake.</li><li><strong>Notes:</strong> write 3 words or more for each slide from 2 to 6.</li><li><strong>Slide numbers:</strong> on every slide, but not on the title slide.</li><li><strong>Transition:</strong> the same calm one on every slide: Fade, Push or Wipe, in 1 second or less.</li>"
                     "<li><strong>Presenter View:</strong> give the whole talk, from slide 1 to the last slide.</li><li><strong>Print</strong> the <strong>Notes Pages</strong>, so that you have your notes on paper.</li><li><strong>Save</strong> the file as <strong>garden-talk</strong> in the <strong>Garden</strong> folder. Then create a <strong>PDF</strong> with the same name in the same folder.</li></ol>",
             "deck": deck(*PART3, at=6, tools=["notes", "footer", "access", "transitions", "presenter", "print", "pdf"], save={"folders": ["Documents", "Garden"], "name": "garden-talk"}, spell={"satuday": ["Saturday"]}),
             "hint": "Click the word with the red line to see the right spelling. For the transition, choose Fade and click Apply To All. Give the talk after the slides are finished. Save and create the PDF last. If you change a slide after that, do both again.",
             "checks": [chk("titles", "Every slide has a title of its own", "{got}."), chk("spelling", "There are no spelling mistakes", "{got} is not right yet.", words=["satuday"]), chk("text", "Slide 6 says Visit us this Saturday", "The first point on slide 6 should be: Visit us this Saturday. It is {got}.", slide=6, box="body", line=1, is_="Visit us this Saturday"),
                        *[nt(k, f"Slide {k} has notes", f"Slide {k} {{got}}. Write 3 words or more under the slide.", min=3) for k in range(2, 7)], chk("number", "Every slide after the title slide has a slide number", "{got}. Click Slide Number, tick it, and click Apply to All."), chk("number", "The title slide has no number", "{got}. Tick Don\u2019t show on title slide, then click Apply to All.", slide=1, is_=False),
                        tr("Every slide has the same calm transition, in 1 second or less", "{got}. Choose Fade, Push or Wipe, set the Duration, then click Apply To All.", same=True, is_=["fade", "push", "wipe"], max=1), PRESENTER, chk("print", "You printed the Notes Pages", "{got}. Click Print, choose Notes Pages, then click Print under the page.", is_="notes"),
                        chk("saved", "The file is saved as garden-talk in the Garden folder", "Click Save. The file {got}.", name="garden-talk", folder="Garden"), chk("pdf", "The PDF garden-talk is in the Garden folder", "Click Create PDF. The PDF {got}.", name="garden-talk", folder="Garden")],
             "solution": lines(GARDEN, "[Transition of all slides: Fade, 0.7 seconds]", "[Notes of slide 2: Ask: who lives near Mill Lane?]", "[Notes of slide 3: Tell them: we share what we pick]", "[Notes of slide 4: Source: our own count / Hold up a carrot]", "[Notes of slide 5: Say the days two times]", "[Notes of slide 6: Smile and thank them]",
                               "[Slide numbers: on, not on the title slide]", "[Run the slide show in Presenter view from slide 1]", "[Print: Notes Pages]", "[Save as garden-talk in Garden]", "[Save as PDF garden-talk in Garden]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same jobs in the real program. The practice file has the plain slides of another talk, <strong>Join Our Dog Walking Group</strong>.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Save our <a href=\"../files/powerpoint-course/dog-picture.png\" download>picture of a dog</a> on your computer.</li>"
                     "<li>Click <strong>Design</strong> and choose a theme and a variant.</li><li>Slide 2: insert the picture in the empty box. Use <strong>Crop</strong> to hide the bin on the left, and write alt text.</li>"
                     "<li>Slide 3: add the last arrow and the box <strong>Go home</strong>. Use <strong>Align Middle</strong> and <strong>Distribute Horizontally</strong>, then group the diagram.</li><li>Slide 4: click the edge of the table and press <kbd>Delete</kbd>. Insert a column chart with the same numbers, a chart title and alt text.</li>"
                     "<li>Write notes for slides 2 to 6. Add the slide number and the footer <strong>Dog Walking Group</strong>, but not on the title slide.</li><li>Choose <strong>Transitions</strong> &gt; <strong>Fade</strong> &gt; <strong>Apply To All</strong>.</li>"
                     "<li>Press <kbd>F7</kbd> for the spelling, and click <strong>Review</strong> &gt; <strong>Check Accessibility</strong>.</li><li>Practise with <strong>Slide Show</strong> &gt; <strong>Rehearse Timings</strong>.</li><li>Save the file as <strong>dog-walking</strong>, and then as a <strong>PDF</strong>.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Your theme and your notes can be different.</p>"},
            {"type": "learn", "title": "Now make your own talk",
             "html": "<p>Make a talk about <strong>your</strong> club, hobby or street, in PowerPoint. Five or six slides are enough. This page cannot check it, so use the checklist:</p>"
                     "<ul><li>I know who my audience is, and my message is one sentence.</li><li>I made a storyboard first.</li><li>Every slide has a title of its own and only a few words.</li><li>I have one theme, and people can read the text from the back.</li><li>I have a picture that I am allowed to use. It has alt text and is not stretched.</li>"
                     "<li>I have a diagram or a chart, and I say where my numbers come from.</li><li>The last slide asks people to do something.</li><li>I have short notes, and I practised out loud.</li><li>Somebody gave me feedback, and I used it.</li><li>I saved a .pptx file, a backup copy and a PDF.</li></ul>"
                     "<p>If you share your talk online, leave out your home address and phone number, and ask people before you use a photo of them.</p>"},
            {"type": "learn", "title": "What next?",
             "html": "<p>Well done! You can now plan, build and give a whole talk. Choose what to learn next:</p>"
                     "<ul><li><a href=\"../access-course/index.html\"><strong>Access Basic</strong></a>: databases for beginners. Keep lists in order and find things in them. More sections are on the way.</li><li><a href=\"../word-course/index.html\"><strong>Word Basic</strong></a>: letters, guides and reports.</li>"
                     "<li><a href=\"../excel-course/index.html\"><strong>Excel Basic</strong></a>: spreadsheets for beginners. Add up numbers and make more charts.</li><li><a href=\"../html-course/index.html\"><strong>HTML Basic</strong></a>: build your first web pages.</li><li><a href=\"../powerpoint-igcse/index.html\"><strong>PowerPoint Intermediate (for IGCSE ICT)</strong></a>: turn text files into slides, with exam-style tasks. More sections are on the way.</li></ul>"
                     "<p>Click <strong>Finish lesson</strong> to get your certificate.</p>"},
        ]})
    return out


POS = [2, 0, 3, 1, 3, 1, 0, 2, 1, 3, 0, 2, 1, 3, 0]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-10.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-10.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks,", k, "questions with four options")


if __name__ == "__main__":
    main()
