"""Section 9 of PowerPoint Advanced (Custom Shows and Zoom): section-9.json and notes-9.json. Run: python3 scripts/make_powerpoint_advanced_section9.py"""
from powerpoint_advanced_lib import SAVE_IN, Section, adv, box, chk, deck, fill, first, learn, only, practice, q, saved, shape, sol, task, tip

T = {
    "Custom show": "A list of slides from your presentation, with its own name and order.", "Slide order": "The way in which the slides come.",
    "Copy a show": "Makes a second list that you can change.", "Remove a show": "Deletes the list, but not the slides.",
    "Menu slide": "A slide with buttons to the parts of a presentation.", "Show and return": "After the custom show, the menu slide comes back.",
    "Summary Zoom": "A new slide with a small picture of each part.", "Section Zoom": "A picture that plays one section and then comes back.", "Slide Zoom": "A picture that jumps to one slide.",
    "Pen tool": "Lets you draw on a slide during the show.", "Eraser": "Takes away what you drew.", "Black screen": "Hides the slide for a moment. Press B.",
    "Key message": "The one thing that people should remember.", "Pause": "A short silence. It gives people time to think.",
}
REM = {
    1: ["One presentation, many custom shows.", "Give each custom show a clear name."],
    2: ["Copy a custom show when only a few slides are different.", "Remove deletes the list, never the slides."],
    3: ["Tick Show and return to come back to the menu.", "Test every button before your talk."],
    4: ["Summary Zoom makes the slide for you.", "A Section Zoom comes back by itself."],
    5: ["B makes the screen black. Press B again to go on.", "Stop drawing with Ctrl + A or Esc."],
    6: ["Look at the people, not at the screen.", "Say your key message at the start and at the end."],
}
CS = box("Slide Show > Custom Slide Show > Custom Shows", "Click <strong>New</strong>, type a name, tick the slides and click <strong>Add</strong>. The arrows on the right change the order.")
CE = box("Slide Show > Custom Slide Show > Custom Shows", "In the same window: <strong>Edit</strong>, <strong>Remove</strong>, <strong>Copy</strong> and <strong>Show</strong>. A copy gets the name Copy of. Click Edit to change it.")
LN = box("Insert > Action > Hyperlink to > Custom Show", "Click the button first. In the window, choose the custom show and tick <strong>Show and return</strong>. With <strong>Insert</strong> &gt; <strong>Link</strong> &gt; <strong>Place in This Document</strong> you find the custom shows at the end of the list.")
ZO = box("Insert > Zoom", "Choose <strong>Summary Zoom</strong>, <strong>Section Zoom</strong> or <strong>Slide Zoom</strong>. For a Slide Zoom, <strong>Return to Zoom</strong> is a tick on the tab <strong>Zoom</strong>. For the first pen color: <strong>Slide Show</strong> &gt; <strong>Set Up Slide Show</strong>.")
PE = box("Slide show: the buttons at the bottom left", "The pen button has a laser pointer, a pen, a highlighter and an eraser. At the end, PowerPoint asks if you want to keep the drawings: <strong>Keep</strong> or <strong>Discard</strong>. The usual pen color is in <strong>Set Up Slide Show</strong>.", win="Ctrl + P")
SP = box("Slide Show > Rehearse with Coach", "The coach listens to you and tells you about your speed and your pauses. It needs the internet and a microphone. Without it, use <strong>Rehearse Timings</strong>.")
S = Section(9, "Custom Shows and Zoom", "Detailed notes for PowerPoint Advanced Section 9: custom shows, a menu with links, Zoom, the pen and good speaking.", T, REM)


def ct(title, *body, **kw):
    return {"layout": "content", "title": title, "body": list(body), **kw}


AQ = [first("Tidewater Aquarium", "For everybody"), ct("Our map", "Reef, river and pond"), ct("What it costs", "Food: 900 a month", "Glass: 340 a month"), ct("The otters", "They sleep hand in hand"), ct("Plans for next year", "A tunnel under the reef")]
W, M, K, O, N = "Tidewater Aquarium", "Our map", "What it costs", "The otters", "Plans for next year"
AL = sol(AQ)
CU = ["custom"]


def show(label, *want, **kw):
    return chk("customshow", label, "{got}.", **{"is": [{"n": n, "s": list(s)} for n, s in want]}, **kw)


def cs(*want):
    return {"cw": [{"n": n, "s": list(s)} for n, s in want]}


SPON = ("Sponsors", (W, M, K, N))
S.lesson("make-a-custom-show", "Make a Custom Show", "Choose slides and an order for each audience, all in one file.", [
    learn("One file for everybody", "<p>The school group does not need the costs. The sponsors do not need the otters. You could save two files. But then you must change everything twice. A custom show is only a list, so there is one file.</p>", terms=["Custom show", "Slide order"], img="one-file-two-shows", box=CS),
    q("You correct a mistake on the slide Our map. In which custom shows is it correct now?", ["In all of them", "Only in the first one", "In none", "Only in the newest"], "The custom shows use the same slide. That is why one file is better than two."),
    learn("Make a list and play it", "<p>Try it: click <strong>Custom Show</strong>, then <strong>New</strong>. Type the name <strong>Kids</strong>. Click three slides to add them. Change the order with the arrows. Then click <strong>Show</strong>.</p>", deck=deck(*AQ, adv=CU, tools=["show"]), rem=True),
    q("You press F5. Which slides come?", ["All the slides of the presentation", "The first custom show", "The newest custom show", "None"], "F5 plays everything. Start a custom show from the list, or with a link.", title="Predict the result"),
    fill("Complete the steps.", ["1. Slide Show > [[Custom]] Show", "2. Click [[New]].", "3. Type a [[name]].", "4. [[Add]] the slides."], ["Delete", "Print"], "At the end, change the order if you need another one."),
    task("Find the mistake: the end comes first", "<p>In the show <strong>Kids</strong>, the otters come before the welcome.</p><ol><li>Change the order: <strong>Tidewater Aquarium</strong>, <strong>Our map</strong>, <strong>The otters</strong>.</li></ol>", deck(*AQ, adv=CU, tools=["show"], ad=cs(("Kids", (O, W, M)))), [show("Kids has the right order", ("Kids", (W, M, O)))], [*AL, f"[Edit Custom Show Kids: {W} / {M} / {O}]"], "Use the arrows next to the slides of the custom show."),
    task("Your turn: for the sponsors", "<ol><li>Make a custom show called <strong>Sponsors</strong>.</li><li>Its slides: <strong>Tidewater Aquarium</strong>, <strong>Our map</strong>, <strong>What it costs</strong>, <strong>Plans for next year</strong>, in this order.</li><li>Save as <strong>two-audiences</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*AQ, adv=CU, tools=["show"], save=SAVE_IN), [show("Sponsors has the four slides in the right order", SPON), saved("two-audiences")], [*AL, f"[New Custom Show Sponsors: {W} / {M} / {K} / {N}]", "[Save as two-audiences in Level 3]"], "Click New first. Then click the slides in the order that you need.",
         tip=tip("numbers or titles", "The task may give slide numbers. The list shows each slide with its number and its title. A slide without a title is hard to find.")),
], {"intro": "<p>A custom show is a named list of slides. It does not copy them.</p>", "steps": ["Choose <strong>Slide Show</strong> &gt; <strong>Custom Slide Show</strong> &gt; <strong>Custom Shows</strong>.", "Click <strong>New</strong> and type a name.", "Tick the slides and click <strong>Add</strong>.", "Change the order and click <strong>OK</strong>.", "Click <strong>Show</strong> to test it."], "box": CS, "img": "one-file-two-shows",
    "example": ("Two lists", "<p>Choose a custom show and click Show.</p>", deck(*AQ, adv=CU, tools=["show"], ad=cs(("Kids", (W, O, M)), SPON)), ["Kids has three slides.", "Sponsors has four.", "The presentation still has five."]),
    "wrong": ("Saving a new file for each audience", "Every change must be made in every file.", "Use custom shows"),
    "practice": [practice("Easy", "Better titles", "<p>Two slides called News are hard to tell apart in a custom show. Change the title of slide 3 to <strong>News for schools</strong>.</p>", deck(AQ[0], ct("News", "The otters have a baby"), ct("News", "Free tickets in May"), adv=CU, tools=["text"]), deck(AQ[0], ct("News", "The otters have a baby"), ct("News for schools", "Free tickets in May")), "<p>Now you can find it in the list.</p>"),
                 practice("Medium", "A title for every slide", "<p>Slide 2 has no title, so the list cannot show its name. Type the title <strong>Our map</strong>.</p>", deck(AQ[0], ct("", "Reef, river and pond"), adv=CU, tools=["text"]), deck(AQ[0], AQ[1]), "<p>A title also helps people who use a screen reader.</p>")]})

S.lesson("copy-edit-and-delete-custom-shows", "Copy, Edit and Delete Custom Shows", "Change a list, make a second one from it, and remove what you do not need.", [
    learn("Almost the same", "<p>The bank wants the same show as the sponsors, but without the plans. Do not start again. Copy the list and take one slide out.</p>", terms=["Copy a show", "Remove a show"], img="copy-a-custom-show", box=CE),
    q("You remove the custom show Sponsors. What happens to its slides?", ["They stay in the presentation", "They are deleted", "They move to the end", "They are hidden"], "A custom show is only a list. The list goes, and the slides stay."),
    learn("Change the lists", "<p>Try it: choose <strong>Sponsors</strong> and click <strong>Copy</strong>. Give the copy the name <strong>Bank</strong> and take one slide out. Then remove the old one.</p>", deck=deck(*AQ, adv=CU, tools=["show"], ad=cs(SPON)), rem=True),
    q("You delete the slide Our map from the presentation. What happens in the custom shows?", ["It is gone there too", "It stays there", "The custom shows are deleted", "It becomes an empty slide"], "The lists use the real slides. If a slide is gone, no list can show it.", title="Predict the result"),
    fill("Which button?", ["Change a list: [[Edit]]", "A second list: [[Copy]]", "Delete a list: [[Remove]]", "Play it: [[Show]]"], ["Print", "Crop"], "All four are in the same window."),
    task("Find the mistake: too much for the kids", "<p>The show <strong>Kids</strong> has the slide with the costs.</p><ol><li>Take <strong>What it costs</strong> out of the list. The slide must stay in the presentation.</li></ol>", deck(*AQ, adv=CU, tools=["show"], ad=cs(("Kids", (W, M, K, O)))), [show("Kids has only the three right slides", ("Kids", (W, M, O))), chk("slides", "The presentation still has five slides", "There {got}.", **{"is": 5})], [*AL, f"[Edit Custom Show Kids: {W} / {M} / {O}]"], "Use Remove next to the slide in the lower list."),
    task("Your turn: a copy for the bank", "<ol><li>Copy the show <strong>Sponsors</strong>.</li><li>Give the copy the name <strong>Bank</strong> and take out <strong>Plans for next year</strong>.</li><li>Remove the show <strong>Old test</strong>.</li><li>Save as <strong>show-lists</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*AQ, adv=CU, tools=["show"], ad=cs(("Old test", (O,)), SPON), save=SAVE_IN), [show("There are two shows: Sponsors and Bank", SPON, ("Bank", (W, M, K)), max=2), chk("customshow", "The show Old test is gone", "{got}.", gone="Old test"), saved("show-lists")],
         [*AL, "[Copy Custom Show Sponsors: Bank]", f"[Edit Custom Show Bank: {W} / {M} / {K}]", "[Remove Custom Show Old test]", "[Save as show-lists in Level 3]"], "Choose the right show in the list before you click a button.", tip=tip("Edit or Remove?", "<strong>Remove</strong> in the first window deletes the whole custom show. To take one slide out, click <strong>Edit</strong> first.")),
], {"intro": "<p>Copy, Edit and Remove change your lists. The slides are always safe.</p>", "steps": ["Open <strong>Custom Shows</strong>.", "Click the show.", "Choose <strong>Copy</strong>, <strong>Edit</strong> or <strong>Remove</strong>.", "After a copy, click <strong>Edit</strong> and type a new name."], "box": CE, "img": "copy-a-custom-show",
    "example": ("Sponsors and a copy", "<p>Change the copy and play both.</p>", deck(*AQ, adv=CU, tools=["show"], ad=cs(SPON, ("Bank", (W, M, K)))), ["Bank is a copy with one slide less.", "The names say who it is for.", "Both use the same slides."]),
    "wrong": ("Deleting the slide because one audience does not need it", "It is gone for everybody.", "Take it out of the custom show"),
    "practice": [practice("Easy", "New plans", "<p>The plan has changed. On slide 5, change the bullet to <strong>A new home for the otters</strong>. All custom shows get it at once.</p>", deck(*AQ, adv=CU, tools=["text"], ad=cs(SPON), at=5), deck(*AQ[:4], ct(N, "A new home for the otters")), "<p>One change, and every show is right.</p>"),
                 practice("Medium", "Not for this presentation", "<p>The slide <strong>What it costs</strong> must go completely. Delete it.</p>", deck(*AQ, adv=CU, tools=["delete"], ad=cs(SPON), at=3), deck(*[s for s in AQ if s["title"] != K]), "<p>It is gone from the custom show too.</p>")]})


def btn(n, x, text, **ad):
    return {**shape("round", n, x, 7, 12, 6, text, "purple", "black"), "ts": 28, "b": True, **({"ad": ad} if ad else {})}


MENU = lambda a=None, b=None: only("Who are you?", btn(2, 3.6, "School group", **(a or {})), btn(3, 18.2, "Sponsors", **(b or {})))   # noqa: E731
MQ = lambda a=None, b=None: [MENU(a, b), *AQ[1:]]   # noqa: E731
LISTS = cs(("Kids", (M, O)), ("Money", (K, N)))
R2, R3 = {"id": 2}, {"id": 3}
S.lesson("a-menu-that-opens-custom-shows", "A Menu That Opens Custom Shows", "Make buttons that play a custom show and come back.", [
    learn("Let people choose", "<p>At an open day, you do not know who comes next. Make a slide with one button for each group. A click plays the right slides, and then the menu is back.</p>", terms=["Menu slide", "Show and return"], img="show-and-return", box=LN),
    q("The custom show has ended, and the show stops with a black screen. What did you forget?", ["The tick Show and return", "The name of the show", "The colour of the button", "The slide number"], "Without return, the show ends after the last slide of the list."),
    learn("Two buttons", "<p>Try it: click <strong>Link to Show</strong>. Choose the button and a custom show, and tick <strong>Show and return</strong>. Do both buttons. Then play the slide and click them.</p>", deck=deck(*MQ(), adv=["customlink", "custom"], tools=["show"], ad=LISTS), rem=True),
    q("On the menu slide, somebody clicks next to the buttons. What happens?", ["The next slide comes", "Nothing", "The first button opens", "The show ends"], "A click on an empty place goes on to the next slide. You can turn off On Mouse Click for this slide.", title="Predict the result"),
    fill("Complete the steps.", ["1. Click the [[button]].", "2. Insert > [[Action]]", "3. Hyperlink to: [[Custom Show]]", "4. Tick Show and [[return]]."], ["theme", "Print"], "Then test it in the show. Links work only there."),
    task("Find the mistake: a one-way button", "<p>The button <strong>School group</strong> opens the right show, but the menu never comes back.</p><ol><li>Turn on <strong>Show and return</strong> for this button.</li></ol>", deck(*MQ({"cl": "Kids"}, {"cl": "Money", "cr": True}), adv=["customlink"], tools=["show"], ad=LISTS), [adv("School group opens Kids and returns", slide=1, of=R2, want={"cl": "Kids", "cr": True}), adv("Sponsors is still right", slide=1, of=R3, want={"cl": "Money", "cr": True})],
         [*sol(MQ()), "[Set Rounded Rectangle 2, slide 1: Show and return on]"], "Choose Rounded Rectangle 2. The tick is under the list."),
    task("Your turn: a working menu", "<ol><li><strong>School group</strong> opens the custom show <strong>Kids</strong>, with <strong>Show and return</strong>.</li><li><strong>Sponsors</strong> opens <strong>Money</strong>, with <strong>Show and return</strong>.</li><li>Save as <strong>open-day-menu</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*MQ(), adv=["customlink"], tools=["show"], ad=LISTS, save=SAVE_IN), [adv("School group opens Kids and returns", slide=1, of=R2, want={"cl": "Kids", "cr": True}), adv("Sponsors opens Money and returns", slide=1, of=R3, want={"cl": "Money", "cr": True}), saved("open-day-menu")],
         [*sol(MQ()), "[Set Rounded Rectangle 2, slide 1: Link to a custom show Kids; Show and return on]", "[Set Rounded Rectangle 3, slide 1: Link to a custom show Money; Show and return on]", "[Save as open-day-menu in Level 3]"], "First the list, then the tick. Two buttons.", tip=tip("the shape, not the words", "Select the whole button and not only its text. Then a click anywhere on the button works.")),
], {"intro": "<p>A button can play a custom show. With Show and return, the menu comes back.</p>", "steps": ["Make the custom shows first.", "Click a button on the menu slide.", "Choose <strong>Insert</strong> &gt; <strong>Action</strong> &gt; <strong>Hyperlink to</strong> &gt; <strong>Custom Show</strong>.", "Choose the show and tick <strong>Show and return</strong>.", "Test all the buttons."], "box": LN, "img": "show-and-return",
    "example": ("Play the menu", "<p>Play the slide and click a button.</p>", deck(*MQ({"cl": "Kids", "cr": True}, {"cl": "Money", "cr": True}), adv=["customlink"], tools=["show"], ad=LISTS), ["School group plays two slides.", "Then the menu is back.", "Sponsors plays two others."]),
    "wrong": ("Small links in the text", "They are hard to hit on a touch screen.", "Use big buttons with clear words"),
    "practice": [practice("Easy", "The other button", "<p>Give <strong>Sponsors</strong> a link to <strong>Money</strong>, with return.</p>", deck(*MQ({"cl": "Kids", "cr": True}), adv=["customlink"], tools=["show"], ad=LISTS), deck(*MQ({"cl": "Kids", "cr": True}, {"cl": "Money", "cr": True}), ad=LISTS), "<p>Now both work.</p>"),
                 practice("Medium", "Mixed up", "<p>School group opens Money, and Sponsors opens Kids. Correct both.</p>", deck(*MQ({"cl": "Money", "cr": True}, {"cl": "Kids", "cr": True}), adv=["customlink"], tools=["show"], ad=LISTS), deck(*MQ({"cl": "Kids", "cr": True}, {"cl": "Money", "cr": True}), ad=LISTS), "<p>Read the words on the button, not its number.</p>")]})

ZQ = [first("Welcome to the reef", "Choose your way"), {**ct("Animals", "Two stars of the house"), "ad": {"sec": "Animals"}}, ct("The octopus", "Three hearts"), {**ct("Tickets", "Adults 12, children 6"), "ad": {"sec": "Tickets"}}, ct("Opening times", "Every day from 9 to 6")]
ZL = sol(ZQ)
START = only("What would you like to see?")
ZQ2 = [START, *ZQ[1:]]


def zm(kind, to, x, y=5.6, w=8, h=4.5, **ad):
    return {"pic": "zoom", "x": x, "y": y, "w": w, "h": h, "alt": "", "ad": {**({"zt": kind} if kind != "slide" else {}), "zn": to, **ad}}


def zo(label, n, *to, **kw):
    return chk("zoom", label, "{got}.", slide=n, to=list(to), **kw)


S.lesson("jump-with-zoom", "Jump with Zoom", "Make small live pictures that take you to a part and back.", [
    learn("A menu with pictures", "<p>You do not have to draw a menu. Zoom shows small pictures of your slides. When you change a slide, its picture changes too. A click takes you there with a smooth movement.</p>", terms=["Summary Zoom", "Section Zoom", "Slide Zoom"], img="three-kinds-of-zoom", box=ZO),
    q("You want one new slide with pictures of all the parts. Which one is the fastest?", ["Summary Zoom", "Slide Zoom", "Section Zoom", "Screenshot"], "It makes the slide, the sections and the pictures in one step."),
    learn("Try all three", "<p>Try it: click <strong>Zoom</strong>. Insert a <strong>Section Zoom</strong> to Animals and a <strong>Slide Zoom</strong> to Opening times. Play the slide and click them. Where do you come back?</p>", deck=deck(*ZQ2, adv=["zoom"], tools=["show", "size", "place"]), rem=True),
    q("You click a Slide Zoom without Return to Zoom. The slide opens. What comes with the next click?", ["The slide after it in the presentation", "The zoom slide again", "The end of the show", "The first slide"], "It works like a jump. With Return to Zoom, you come back.", title="Predict the result"),
    fill("Which zoom?", ["All parts: [[Summary]]", "One part and back: [[Section]]", "One slide: [[Slide]]", "Come back: [[Return]] to Zoom"], ["Print", "Morph"], "Older versions of PowerPoint show a zoom as a normal link."),
    task("Find the mistake: lost in the show", "<p>After <strong>The octopus</strong>, the show goes on to the tickets. It should come back.</p><ol><li>Turn on <strong>Return to Zoom</strong>.</li></ol>", deck(only("What would you like to see?", zm("slide", "The octopus", 12.9)), *ZQ[1:], adv=["zoom"], tools=["show", "size", "place"]), [zo("The zoom to The octopus comes back", 1, "The octopus", ret=True)], [*sol(ZQ2), "[Set Zoom, slide 1: Return to Zoom on]"], "The tick is under the list Zooms on this slide."),
    task("Your turn: a summary slide", "<ol><li>Insert a <strong>Summary Zoom</strong> for the slides <strong>Animals</strong> and <strong>Tickets</strong>.</li><li>Look at the new slide and play it.</li><li>Save as <strong>reef-zoom</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*ZQ, adv=["zoom"], tools=["show", "size", "place"], save=SAVE_IN), [chk("order", "The summary slide is slide 2", "The slides are in another order: {got}.", **{"is": ["Welcome to the reef", "Summary", "Animals", "The octopus", "Tickets", "Opening times"]}), zo("It has a zoom to both parts", 2, "Animals", "Tickets", zt="section"), saved("reef-zoom")],
         [*ZL, "[Summary Zoom: Animals / Tickets]", "[Save as reef-zoom in Level 3]"], "Choose Summary Zoom in the list. Tick the two slides, then click the button.", tip=tip("sections first", "Section Zoom needs sections. Summary Zoom makes them for you, if there are none.")),
], {"intro": "<p>A zoom is a live picture of a slide or a section. A click takes you there.</p>", "steps": ["Choose <strong>Insert</strong> &gt; <strong>Zoom</strong>.", "Choose Summary, Section or Slide Zoom.", "Tick the slides or the sections.", "For a Slide Zoom, tick <strong>Return to Zoom</strong> if you want to come back.", "Test it in the show."], "box": ZO, "img": "three-kinds-of-zoom",
    "example": ("Two pictures", "<p>Play the slide and click a picture.</p>", deck(only("What would you like to see?", zm("section", "Animals", 6), zm("slide", "Opening times", 19, zr=True)), *ZQ[1:], adv=["zoom"], tools=["show", "size", "place"]), ["Animals plays two slides and comes back.", "Opening times shows one slide.", "The pictures are always up to date."]),
    "wrong": ("Pasting screenshots of the slides", "When a slide changes, the screenshot is old.", "Use Zoom"),
    "practice": [practice("Easy", "Straight to the times", "<p>Insert a <strong>Slide Zoom</strong> to <strong>Opening times</strong>.</p>", deck(*ZQ2, adv=["zoom"], tools=["show"]), deck(only("What would you like to see?", zm("slide", "Opening times", 3)), *ZQ[1:]), "<p>One click, and the times are there.</p>"),
                 practice("Medium", "Two sections", "<p>Insert a <strong>Section Zoom</strong> to Animals and one to Tickets.</p>", deck(*ZQ2, adv=["zoom"], tools=["show"]), deck(only("What would you like to see?", zm("section", "Animals", 3), zm("section", "Tickets", 12.6)), *ZQ[1:]), "<p>This is a menu for the whole presentation.</p>")]})

TALK = [first("The secret life of crabs", "A talk by Bruno"), ct("Three facts", "They walk sideways", "They taste with their feet", "They change their shell"), ct("Your questions", "Ask me anything")]
KL = sol(TALK)
IN = lambda label, *d: chk("inshow", label, "{got}.", did=list(d))   # noqa: E731
S.lesson("draw-and-pause-during-the-show", "Draw and Pause During the Show", "Use the pen, the eraser and a black screen.", [
    learn("The slide listens to you", "<p>Somebody asks: which one? Circle it. Somebody tells a story: make the screen black, and all eyes are on the person. You can do this without leaving the show.</p>", terms=["Pen tool", "Eraser", "Black screen"], img="keys-in-the-show", box=PE),
    q("You want people to look at you and not at the slide. What do you press?", ["B", "P", "E", "F5"], "B makes the screen black. Press B again, and the slide is back."),
    learn("Draw something", "<p>Try it: click <strong>Pen</strong> and choose a color. Play from slide 2. In the show, use <strong>Pen</strong>, <strong>Eraser</strong>, <strong>Erase all</strong>, <strong>Black</strong> and <strong>White</strong>. The keys work too.</p>", deck=deck(*TALK, adv=["pen"], tools=["show"], at=2), after="<p>On a phone or a tablet, draw with your finger. With only a keyboard, turn the pen on and press Enter: it underlines the title.</p>", rem=True),
    q("The pen is on, and you click to go to the next slide. What happens?", ["You draw a dot, and the slide stays", "The next slide comes", "The show ends", "The pen turns off"], "While the pen is on, a click draws. Press Ctrl + A for the arrow, or use the arrow keys.", title="Predict the result"),
    fill("Which key?", ["Pen: Ctrl + [[P]]", "Arrow: Ctrl + [[A]]", "Erase all: [[E]]", "Black screen: [[B]]"], ["F5", "Q"], "In a show that runs by itself, S stops it and starts it again."),
    task("Find the mistake: red on red", "<p>The room has a red wall, and nobody sees the red pen.</p><ol><li>Change the pen color to <strong>Blue</strong>.</li></ol>", deck(*TALK, adv=["pen"], tools=["show"]), [adv("The pen is blue", key="pc", **{"is": "blue"})], [*KL, "[Set presentation: Pen color Blue]"], "It is in the box Pen."),
    task("Your turn: use the tools", "<ol><li>Open slide 2 and start the show from there.</li><li>Draw a line or a circle with the <strong>Pen</strong>.</li><li>Take it away with <strong>Erase all</strong> or the <strong>Eraser</strong>.</li><li>Make the screen <strong>black</strong>, and bring the slide back.</li><li>End the show.</li></ol>", deck(*TALK, adv=["pen"], tools=["show"], at=2), [IN("You drew with the pen", "pen"), IN("You erased it", "er"), IN("You used the black screen", "bl")], [*KL, "[In the show: Pen, Erase, Black]"], "All the buttons are at the bottom of the show. First Pen, then draw.", tip=tip("keep or discard", "At the end, PowerPoint asks: Want to keep your ink annotations? <strong>Keep</strong> makes shapes from your drawings. <strong>Discard</strong> deletes them.")),
], {"intro": "<p>In the show you can draw, erase and hide the slide with a few keys.</p>", "steps": ["Start the show.", "Press <kbd>Ctrl</kbd> + <kbd>P</kbd> and draw.", "Press <kbd>E</kbd> to erase it all.", "Press <kbd>Ctrl</kbd> + <kbd>A</kbd> to get the arrow back.", "Press <kbd>B</kbd> for a black screen."], "box": PE, "img": "keys-in-the-show",
    "example": ("Try the keys", "<p>Play from slide 2.</p>", deck(*TALK, adv=["pen"], tools=["show"], at=2), ["Ctrl + P, then draw.", "E erases everything.", "B hides the slide."]),
    "wrong": ("Leaving the show to change the slide", "People see your desktop and your files.", "Draw on the slide, or use a black screen"),
    "practice": [practice("Easy", "Room for a drawing", "<p>You want to draw on slide 3. Delete its text, so that there is space.</p>", deck(*TALK, adv=["pen"], tools=["text"], at=3), deck(*TALK[:2], ct("Your questions")), "<p>An almost empty slide is a good board.</p>"),
                 practice("Medium", "A clear order", "<p>Move <strong>Your questions</strong> before <strong>Three facts</strong>.</p>", deck(*TALK, adv=["pen"], tools=["move"], at=3), deck(TALK[0], TALK[2], TALK[1]), "<p>Now you can collect questions first and draw while you answer.</p>")]})

LONG = ct("The octopus", "The octopus has three hearts and two of them bring blood to the gills", "It has eight arms and it can taste with every one of them", "It can change its colour in less than one second when it is afraid")
KM = "Clean seas need all of us"
PLAN = [first("Clean seas", "Five minutes with Amira"), ct("What we found", "Bags", "Bottles", "Ropes"), ct("Thank you", "Questions?")]
S.lesson("speak-well-with-your-slides", "Speak Well with Your Slides", "Use few words on the slide, and more in your voice.", [
    learn("You are the show", "<p>The best presentation is a person who speaks well. The slides only help. So decide on your key message first. Then speak slowly, look at people and make pauses.</p>", terms=["Key message", "Pause"], img="less-text-more-notes", box=SP),
    q("You asked a question, and nobody answers for five seconds. What do you do?", ["Wait a little longer", "Answer it at once", "Go to the next slide", "Speak louder"], "Five seconds feel long for you, but people need them to think."),
    learn("A plan for five minutes", "<ol><li><strong>Start (30 seconds):</strong> say your key message or ask a question.</li><li><strong>Middle (4 minutes):</strong> three points, with one example for each.</li><li><strong>End (30 seconds):</strong> say the key message again, and what people can do.</li></ol><p>Try it: read the notes of these slides aloud, in the show.</p>", deck=deck({**PLAN[0], "notes": KM + ". Who was at the beach last summer?"}, {**PLAN[1], "notes": "We found 40 bags. One of them was inside a fish."}, {**PLAN[2], "notes": KM + ". Take one bag home with you today."}, tools=["show", "notes"]), rem=True),
    q("Which start is best?", ["A question or a short story", "Sorry, I am not a good speaker", "A list of all the slides", "Can you hear me? Hello? Hello?"], "The first seconds are important. Test the microphone before people come.", title="Predict the result"),
    fill("Complete the tips.", ["Look at the [[people]].", "Speak [[slowly]].", "One idea for each [[slide]]", "The rest goes in the [[notes]]."], ["screen", "fast"], "Practise aloud, standing up. Reading silently is not enough."),
    task("Find the mistake: a script on the slide", "<p>The speaker reads the whole slide aloud.</p><ol><li>Make each bullet short: no more than <strong>3 words</strong>. Keep the words <strong>hearts</strong>, <strong>arms</strong> and <strong>colour</strong>.</li><li>Write what you will say in the notes: at least <strong>6 words</strong>.</li></ol>", deck(LONG, tools=["text", "notes"]),
         [*[chk("few_words", f"Bullet {n} has 3 words or fewer", f"Bullet {n} " + "{got}.", slide=1, box="body", line=n, max=3) for n in (1, 2, 3)], *[chk("text", f"Bullet {n} still says {w}", f"Bullet {n} " + "{got}.", slide=1, box="body", line=n, has=[w]) for n, w in ((1, "hearts"), (2, "arms"), (3, "colour"))], chk("notes", "The notes have at least 6 words", "Slide 1 {got}.", slide=1, min=6)],
         ["Slide 1", "Layout: Title and Content", "Title: The octopus", "- Three hearts", "- Eight clever arms", "- Changes its colour", "[Notes of slide 1: Two of the hearts bring blood to the gills]"], "Three hearts is enough for the first bullet. Say the rest."),
    task("Your turn: a strong start and end", "<p>Your key message: <strong>Clean seas need all of us</strong>.</p><ol><li>Write the key message in the notes of slide <strong>1</strong>.</li><li>Write it in the notes of slide <strong>3</strong> too.</li><li>Slide 3: change the title <strong>Thank you</strong> to <strong>Take one bag home</strong>.</li><li>Save as <strong>clean-seas</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(*PLAN, tools=["text", "notes", "show"], save=SAVE_IN),
         [chk("notes", "The notes of slide 1 have the key message", "Slide 1 {got}.", slide=1, has=[KM.lower()]), chk("notes", "The notes of slide 3 have it too", "Slide 3 {got}.", slide=3, has=[KM.lower()]), chk("text", "Slide 3 says what people can do", "The title {got}.", slide=3, box="title", **{"is": "Take one bag home"}), saved("clean-seas")],
         [*sol([*PLAN[:2], ct("Take one bag home", "Questions?")]), f"[Notes of slide 1: {KM}]", f"[Notes of slide 3: {KM}]", "[Save as clean-seas in Level 3]"], "The notes are in the box under the slide.", tip=tip("the last slide", "The last slide stays on the screen while people ask questions. So put your message there, and not only Thank you.")),
], {"intro": "<p>Few words on the slide, more in your voice. Start and end with the key message.</p>", "steps": ["Write your key message in one sentence.", "Choose three points.", "Put short words on the slides and the rest in the notes.", "Practise aloud with a clock.", "In the talk: breathe, look at people, and pause."], "box": SP, "img": "less-text-more-notes",
    "example": ("Short slides, full notes", "<p>Read the notes. Then play the slides and speak.</p>", deck({**PLAN[0], "notes": KM + ". Who was at the beach last summer?"}, {**PLAN[1], "notes": "We found 40 bags. One of them was inside a fish."}, tools=["show", "notes"]), ["The slide has three words.", "The story is in the notes.", "The talk starts with a question."]),
    "wrong": ("Standing with your back to the people", "They cannot hear you, and they cannot see your face.", "Look at the notes on your screen, not at the wall"),
    "practice": [practice("Easy", "Shorter", "<p>Change the bullet to <strong>Forty bags</strong>.</p>", deck(ct("What we found", "We found more than forty plastic bags on the beach"), tools=["text"]), deck(ct("What we found", "Forty bags")), "<p>Say the rest.</p>"),
                 practice("Medium", "A better title", "<p>Change the title <strong>Summary</strong> to a message: <strong>Every bag counts</strong>.</p>", deck(ct("Summary", "Forty bags in two hours"), tools=["text"]), deck(ct("Every bag counts", "Forty bags in two hours")), "<p>A title can be a message too.</p>")]})

DR = "Dragonfly Boat Race"
RACE = [only("Dragonfly Boat Race", btn(2, 3.6, "Visitors"), btn(3, 18.2, "Teams")), ct("Where to stand", "The bridge has the best view"), ct("Food by the river", "Soup, bread and plums"), ct("Rules for teams", "Ten people in each boat", "Everybody can swim"), ct("Start times", "First race at 10"), ct("Thank you", "See you at the river")]
G = [r["title"] for r in RACE]
S.lesson("section-9-quiz-and-project", "Section 9 Quiz and Project", "Test yourself, then make one presentation for two groups.", [
    learn("What you can do now", "<p>Now you can:</p><ul><li>make a custom show</li><li>copy, edit and remove custom shows</li><li>make a menu with Show and return</li><li>jump with Zoom</li><li>use the pen and a black screen</li><li>speak well with your slides</li></ul><p>This lesson has a short quiz and a project.</p>"),
    q("What is a custom show?", ["A list of slides with a name and an order", "A copy of the file", "A new theme", "A video"], "The slides stay in the presentation."),
    q("The key B makes the screen black in the show.", True, "Press it again to bring the slide back."),
    q("Which tick brings the menu back after a custom show?", ["Show and return", "Loop until Stopped", "Hide Slide", "On Mouse Click"], "Without it, the show ends."),
    q("Which zoom makes a new slide with a picture of each part?", ["Summary Zoom", "Slide Zoom", "Section Zoom", "Page Zoom"], "It also makes sections, if there are none."),
    q("Removing a custom show also deletes its slides.", False, "Only the list is gone."),
    q("What belongs in the notes?", ["What you will say", "The title", "The page number", "The theme"], "The slide has only a few words."),
    fill("Complete the words.", ["Draw: Ctrl + [[P]]", "Come back: Show and [[return]]", "One slide: [[Slide]] Zoom", "The main idea: [[key]] message"], ["Q", "print"], "These words are on the cards of this section."),
    task("Project: Dragonfly Boat Race", "<p>Visitors and teams use the same screen by the river.</p><ol><li>Make the custom show <strong>Visitors</strong>: <strong>Where to stand</strong>, <strong>Food by the river</strong>, <strong>Start times</strong>. [2]</li><li>Make the custom show <strong>Teams</strong>: <strong>Rules for teams</strong>, <strong>Start times</strong>. [2]</li><li>Slide 1: the button <strong>Visitors</strong> opens Visitors, and <strong>Teams</strong> opens Teams, both with <strong>Show and return</strong>. [4]</li>"
         "<li>Slide 6: insert a <strong>Slide Zoom</strong> to <strong>Start times</strong> with <strong>Return to Zoom</strong>. [2]</li><li>Save as <strong>boat-race</strong> in the <strong>Level 3</strong> folder. [1]</li></ol><p>11 marks.</p>",
         deck(*RACE, adv=["custom", "customlink", "zoom"], tools=["show", "size", "place"], save=SAVE_IN),
         [show("The custom show Visitors is right", ("Visitors", (G[1], G[2], G[4]))), show("The custom show Teams is right", ("Teams", (G[3], G[4])), max=2), adv("The button Visitors opens Visitors and returns", slide=1, of=R2, want={"cl": "Visitors", "cr": True}), adv("The button Teams opens Teams and returns", slide=1, of=R3, want={"cl": "Teams", "cr": True}), zo("Slide 6 has a zoom to Start times that returns", 6, "Start times", zt="slide", ret=True), saved("boat-race")],
         sol(RACE, "[Set Rounded Rectangle 2, slide 1: Link to a custom show Visitors; Show and return on]", "[Set Rounded Rectangle 3, slide 1: Link to a custom show Teams; Show and return on]", "[Slide Zoom on slide 6: Start times; Return to Zoom]", f"[New Custom Show Visitors: {G[1]} / {G[2]} / {G[4]}]", f"[New Custom Show Teams: {G[3]} / {G[4]}]", "[Save as boat-race in Level 3]"),
         "Make the two lists first. Then open slide 1 for the buttons, and slide 6 for the zoom.", tip=tip("one slide in two shows", "The same slide can be in many custom shows. Start times is in both."), project=True),
    learn("Now try it in PowerPoint", "<p>Do the same project in the real program.</p><ol><li>Download the practice file and open it.</li><li>Make the two custom shows with <strong>Slide Show</strong> &gt; <strong>Custom Slide Show</strong>.</li><li>Slide 1: select each button and choose <strong>Insert</strong> &gt; <strong>Action</strong>.</li><li>Slide 6: choose <strong>Insert</strong> &gt; <strong>Zoom</strong> &gt; <strong>Slide Zoom</strong>.</li><li>Play the show and click everything.</li></ol>", practice=True, after="<p>Compare your work with the model answer. Its custom shows and buttons are real. Its zoom on slide 6 is a picture with a link to the slide.</p>"),
])
if __name__ == "__main__":
    S.write()
