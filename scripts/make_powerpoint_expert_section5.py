"""Builds section-5.json and notes-5.json of PowerPoint Expert (Section 5 Interactive Slides). Run: python3 scripts/make_powerpoint_expert_section5.py   The companies and all data are made up."""
from powerpoint_expert_lib import SAVE_IN, Section, adv, box, chk, deck, ex, fill, first, learn, note, only, practice, q, save_line, saved, shape, slide, sol, task, tip

T = {
    "Trigger": "A button on the slide. A click on it plays an effect.", "Interactive": "The people who watch can click and choose.", "Hot spot": "A see-through shape over a part of a picture. You can click it.",
    "Tab": "A small label that shows its own page when you click it.", "Reply": "The words that tell people if their answer is right, and why.", "Bookmark": "A mark at one moment of a video or a sound.",
    "Kiosk": "A screen in a public place that people use without help.",
}
REM = {
    1: ["The trigger is the button. The effect belongs to the other object.", "Without a click on the button, the effect never plays."],
    2: ["One button can have two steps: Appear and then Disappear.", "The first effect decides if the object is there at the start."],
    3: ["Tabs: one page comes, and the others go away.", "A hot spot is a shape with 100% transparency and a link."],
    4: ["Every answer needs a reply.", "A reply to a wrong answer helps. It does not laugh."],
    5: ["First the bookmark, then the trigger.", "On Bookmark does not need a click."],
    6: ["In a kiosk show, only buttons and links work.", "Every slide needs a way back to the start."],
}
TR = box("Animations > Trigger > On Click of", "First give the object an effect, such as <strong>Appear</strong>. Then choose the button in the list <strong>On Click of</strong>. A small flash \u26a1 shows that there is a trigger.")
TR2 = box("Animations > Add Animation", "For the second step, select the object again and choose <strong>Add Animation</strong> &gt; <strong>Exit</strong> &gt; <strong>Disappear</strong>. Give it the same trigger. Do not use the big list of effects: it replaces the first one.")
HOT = box("Insert > Shapes, then Insert > Link", "Draw a rectangle over the place. Choose <strong>Place in This Document</strong> and the slide. Then <strong>Format Shape</strong> &gt; <strong>Fill</strong> &gt; <strong>Transparency</strong> 100% and <strong>No line</strong>. Do not use <strong>No fill</strong>: then a click in the middle does nothing.")
QZ = box("Home > Select > Selection Pane", "Give each object a clear name, such as <strong>Button Peru</strong> and <strong>Reply Peru</strong>. The list <strong>On Click of</strong> shows these names.")
BK = box("Playback > Add Bookmark", "Click the video, play it to the right moment and pause. Choose <strong>Add Bookmark</strong>. Then give the text an effect and choose <strong>Animations</strong> &gt; <strong>Trigger</strong> &gt; <strong>On Bookmark</strong>.")
KI = box("Slide Show > Set Up Slide Show > Browsed at a kiosk (full screen)", "To stop the show, press <kbd>Esc</kbd>. On a public screen, put the keyboard away.")
S = Section(5, "Interactive Slides", "Detailed notes for PowerPoint Expert Section 5: triggers, show and hide, tabs, clickable maps, quizzes with replies, bookmarks and public screens.", T, REM)


def b(n, x, y, t, w=8, h=2.4, fl="teal", **kw):   # a button
    return shape("round", n, x, y, w, h, t, fl, "deep", ts=20, b=True, **kw)


def card(n, x, y, w, h, t, fl="paleyellow", ts=24):
    return shape("rect", n, x, y, w, h, t, fl, "deep", ts=ts, tc="black")


def tg(s, *l):   # (button, object, effect[, "with"])
    return {**s, "ad": {**s.get("ad", {}), "tg": [{"o": x[0], "w": x[1], "t": x[2], "s": x[3] if len(x) > 3 else "click"} for x in l]}}


def pic(k, x, y, w, h, alt, **ad):
    return {"pic": k, "x": x, "y": y, "w": w, "h": h, "alt": alt, **({"ad": ad} if ad else {})}


def press(label, n, show=(), hide=(), *names):   # what is there after these clicks
    return ex("clicked", label, slide=n, press=list(names), **({"show": list(show)} if show else {}), **({"hide": list(hide)} if hide else {}))


SH = {"tools": ["show", "place"], "adv": ["trigger"]}
R = "Rounded Rectangle "
X = "Rectangle "
PRICE = only("Cold brew", b(1, 12.9, 5.5, "How much?"), card(2, 11.9, 10, 10, 4, "3.20", ts=48))
TEAQ = only("Our newest tea", b(1, 4, 6, "Name"), b(2, 4, 10, "Price"), card(3, 15, 5.4, 14, 3.4, "Mountain Mint"), card(4, 15, 9.4, 14, 3.4, "2.80"))
S.lesson("a-button-that-shows-something", "A Button That Shows Something", "Let a click on one object play the effect of another object.", [
    learn("You do not know the next question", "<p>In a talk, somebody asks for the price. Or nobody does. With a trigger, the price waits behind a button. You click it only when you need it.</p>", terms=["Trigger", "Interactive"], img="a-trigger-is-a-button", box=TR,
          cheat=[("Trigger", "Which button starts it"), ("Effect", "What happens to the other object")]),
    q("A text has the effect Appear. Its trigger is the button \u201cPrice\u201d. You click on an empty place of the slide. What happens?", ["Not this effect: maybe the next slide comes", "The text appears, because you clicked", "The button disappears", "The show ends"], "Only the button plays the effect. A click somewhere else goes on with the show."),
    learn("Behind the button", "<p>Try it: click <strong>From Beginning</strong> and then the button <strong>How much?</strong> Leave the show with <kbd>Esc</kbd>.</p><p>Open <strong>Trigger</strong> and read the line at the bottom. The object is the price. The trigger is the button.</p>", deck=deck(tg(PRICE, (R + "1", X + "2", "appear")), **SH),
          after="<p>In a real talk, move the mouse to the button first. The pointer becomes a hand there.</p>", rem=True),
    q("You choose the price as the trigger for its own Appear. What is the problem?", ["The price is hidden, so nobody can click it", "The price appears two times, one after the other", "The file gets too big", "There is no problem"], "An object that you cannot see cannot be a button.", title="Predict the result"),
    fill("Complete the steps.", ["1. Select the [[text]].", "2. Give it the effect [[Appear]].", "3. Animations > [[Trigger]]", "4. On Click of > the [[button]]"], ["footer", "Print"], "The text moves, and the button starts it."),
    task("Find the mistake: the wrong button", "<p>A click on <strong>Name</strong> shows the price, and a click on <strong>Price</strong> does nothing.</p><ol><li>Remove the effect.</li><li>Add it again: <strong>Rectangle 4</strong> (2.80) gets <strong>Appear</strong> with the trigger <strong>Rounded Rectangle 2</strong> (Price).</li></ol>", deck(tg(TEAQ, (R + "1", X + "4", "appear")), **SH),
         [press("The price is hidden at the start", 1, hide=["2.80"]), press("A click on Price shows 2.80", 1, ["2.80"], (), "Price")], sol([TEAQ], "[Remove trigger 1, slide 1]", f"[Trigger, slide 1: {R}2 > {X}4: Appear]"), "Open Trigger. The button Remove is at the bottom."),
    task("Your turn: two buttons", "<ol><li>A click on <strong>Name</strong> shows <strong>Mountain Mint</strong>. Use the effect <strong>Appear</strong>.</li><li>A click on <strong>Price</strong> shows <strong>2.80</strong>. Use the effect <strong>Fade</strong>.</li><li>Test both buttons in the show.</li><li>Save as <strong>new-tea</strong> in the <strong>Work</strong> folder.</li></ol>", deck(TEAQ, save=SAVE_IN, **SH),
         [press("Both answers are hidden at the start", 1, hide=["Mountain Mint", "2.80"]), press("A click on Name shows only the name", 1, ["Mountain Mint"], ["2.80"], "Name"), press("A click on Price shows only the price", 1, ["2.80"], ["Mountain Mint"], "Price"), saved("new-tea")],
         sol([TEAQ], f"[Trigger, slide 1: {R}1 > {X}3: Appear]", f"[Trigger, slide 1: {R}2 > {X}4: Fade]", save_line("new-tea")), "Object that moves: the answer. Trigger: the button.",
         tip=tip("hide your answers", "Think of three questions that people may ask. Put the answers behind small buttons in the corner. If nobody asks, nobody sees them.")),
], note("A trigger is a button on the slide. When you click it, another object appears, moves or goes away.", ["Draw the button and the object.", "Give the object an effect.", "Choose <strong>Animations</strong> &gt; <strong>Trigger</strong> &gt; <strong>On Click of</strong>.", "Choose the button.", "Test it in the slide show."], TR, "a-trigger-is-a-button",
        ("Try the button", "<p>Start the show and click the button.</p>", deck(tg(PRICE, (R + "1", X + "2", "zoom")), **SH), ["The price is hidden at the start.", "The button plays Zoom.", "A click beside the button does not show the price."]),
        ("Giving the effect to the button", "Then the button appears, and not the text.", "Select the text first"),
        [practice("Easy", "The price", "<p>A click on <strong>How much?</strong> shows the price with <strong>Appear</strong>.</p>", deck(PRICE, **SH), deck(tg(PRICE, (R + "1", X + "2", "appear"))), "<p>The effect belongs to Rectangle 2.</p>")]))

INFO = only("Station Road", b(1, 3, 6, "Opening hours"), card(2, 13, 5.4, 17, 7, "Monday to Friday 7:00 to 18:00\nSaturday 8:00 to 16:00", ts=24))
MENU = only("Our cakes", b(1, 3, 5.5, "Show the menu"), b(2, 3, 9, "Hide the menu"), card(3, 13, 5.4, 17, 8, "Carrot cake\nLemon cake\nPlum cake"))
S.lesson("show-and-hide", "Show and Hide with One Button", "Give one object two effects with the same trigger.", [
    learn("Now it is in the way", "<p>The opening hours came with a click. Now they cover the photo. A second click should take them away again.</p>", img="show-and-hide", box=TR2,
          cheat=[("Click 1: Appear", "An entrance effect"), ("Click 2: Disappear", "An exit effect with the same trigger")]),
    q("Which effect takes an object away?", ["An exit effect", "An entrance effect", "An emphasis effect", "A transition"], "Entrance brings it, emphasis changes it, exit takes it away."),
    learn("One button, two steps", "<p>Try it: start the show and click <strong>Opening hours</strong> three times.</p><p>Open <strong>Trigger</strong>. There are two lines with the same button. The order is important.</p>", deck=deck(tg(INFO, (R + "1", X + "2", "appear"), (R + "1", X + "2", "gone")), **SH),
          after="<p>After the last step, the button starts again with the first one.</p>", rem=True),
    q("The first effect of a text is Disappear. Is the text there at the start?", ["Yes, because an exit needs something that is there", "No, an object with an effect is always hidden", "Only on Mondays", "Only in the notes"], "Appear first: hidden at the start. Disappear first: there at the start.", title="Predict the result"),
    fill("Complete the plan.", ["Click 1: [[Appear]]", "Click 2: [[Disappear]]", "Both have the same [[trigger]].", "Use [[Add]] Animation for no. 2."], ["Print", "Spin"], "Without Add Animation, the second effect replaces the first one."),
    task("Find the mistake: it never goes away", "<p>A click on the button shows the opening hours. A second click should hide them, but nothing happens.</p><ol><li>Add <strong>Disappear</strong> for <strong>Rectangle 2</strong> with the same trigger. Start: <strong>On Click</strong>.</li></ol>", deck(tg(INFO, (R + "1", X + "2", "appear")), **SH),
         [press("One click shows the opening hours", 1, [X + "2"], (), "Opening hours"), press("The second click hides them", 1, (), [X + "2"], "Opening hours", "Opening hours")], sol([INFO], f"[Trigger, slide 1: {R}1 > {X}2: Disappear]"), "The button stays the same. Only the effect is new."),
    task("Your turn: show and hide", "<p>Here two buttons share the work.</p><ol><li>A click on <strong>Show the menu</strong> plays <strong>Appear</strong> for the menu.</li><li>A click on <strong>Hide the menu</strong> plays <strong>Disappear</strong> for the menu.</li><li>The menu is hidden at the start.</li><li>Save as <strong>cake-menu</strong> in the <strong>Work</strong> folder.</li></ol>", deck(MENU, save=SAVE_IN, **SH),
         [press("The menu is hidden at the start", 1, hide=[X + "3"]), press("Show the menu shows it", 1, [X + "3"], (), "Show the menu"), press("Hide the menu hides it", 1, (), [X + "3"], "Show the menu", "Hide the menu"), saved("cake-menu")],
         sol([MENU], f"[Trigger, slide 1: {R}1 > {X}3: Appear]", f"[Trigger, slide 1: {R}2 > {X}3: Disappear]", save_line("cake-menu")), "Add Appear first. The first effect decides about the start.",
         tip=tip("say it on the button", "Write what the button does: <strong>Show the menu</strong>, not <strong>Click here</strong>. A stranger must understand it without you.")),
], note("An object can have two effects with one trigger: the first click shows it, and the second click hides it.", ["Give the object an entrance effect with the trigger.", "Select the object again.", "Choose <strong>Add Animation</strong> and an exit effect.", "Choose the same trigger.", "Test three clicks."], TR2, "show-and-hide",
        ("Click three times", "<p>There, away, there again.</p>", deck(tg(INFO, (R + "1", X + "2", "fade"), (R + "1", X + "2", "out")), **SH), ["Click 1: Fade.", "Click 2: Fade Out.", "Click 3 starts again."]),
        ("Choosing the exit effect in the big list", "It replaces the entrance effect.", "Use Add Animation"),
        [practice("Easy", "Away with it", "<p>The box is there at the start. A click on the button hides it with <strong>Disappear</strong>.</p>", deck(INFO, **SH), deck(tg(INFO, (R + "1", X + "2", "gone"))), "<p>One effect is enough.</p>")]))

TB = lambda t: only(t, b(1, 3, 5, "Mild", 6.5, 2), b(2, 10, 5, "Strong", 6.5, 2), card(3, 3, 7, 27, 8, "Morning Roast: soft, with a taste of nuts"), card(4, 3, 7, 27, 8, "Evening Roast: dark, with a taste of chocolate", "palegreen"))   # noqa: E731
MAPALT = "A town map with our cafes Station Road, Harbour and Mill Lane"


def spot(n, x, y, w=5, h=4.2, to="", tr=100):
    return {**shape("rect", n, x, y, w, h, "", "teal", ""), "ad": {"tr": tr}, **({"ln": to} if to else {})}


def place(t, *l):
    return {**slide(t, *l), "pics": [shape("abhome", 1, 30, 16, 2.4, 2.4, "", "teal", "deep", ln="first")]}


MAPP = lambda *sp: [only("Where are you?", pic("townmap", 5, 4.9, 24, 13.5, MAPALT), *sp), place("Station Road", "Open from 7:00", "Next to the station"), place("Harbour", "Open from 8:00", "Tables by the water"), place("Mill Lane", "Open from 7:30", "With a garden")]   # noqa: E731
A1, A2, A3 = (6.2, 5.2), (14.6, 9.1), (22.7, 5.2)
S.lesson("tabs-and-a-clickable-map", "Tabs and a Clickable Map", "Let people choose with tabs on one slide, or with places on a map.", [
    learn("Like an app", "<p>People know tabs from their phone, and they know maps. Both work on a slide too.</p>", terms=["Tab", "Hot spot"], img="tabs-and-a-clickable-map", box=HOT,
          cheat=[("Tabs", "One page appears, the others disappear"), ("Hot spot", "A see-through shape with a link")]),
    q("You click the tab Strong. Which two things must happen?", ["The page Strong comes and the page Mild goes", "The page Mild comes and Strong stays", "The slide changes two times", "The tab Strong goes away"], "Use Appear for the one, and Disappear with the start With Previous for the other."),
    learn("How the tabs work", "<p>Try it: start the show and click <strong>Mild</strong>, <strong>Strong</strong> and <strong>Mild</strong> again.</p><p>Open <strong>Trigger</strong>. Each tab has two effects. The second one says <strong>with</strong>, so both play with one click.</p>", deck=deck(tg(TB("Which coffee?"), (R + "1", X + "3", "appear"), (R + "1", X + "4", "gone", "with"), (R + "2", X + "4", "appear"), (R + "2", X + "3", "gone", "with")), **SH),
          after="<p>The pages lie exactly on top of each other. So it looks like one page that changes.</p>", rem=True),
    learn("How the map works", "<p>Try it: start the show and click a caf\u00e9 on the map. The house button brings you back.</p><p>In the editor, click the middle of a caf\u00e9. You select a shape that you cannot see.</p>", deck=deck(*MAPP(spot(1, *A1, to="s2"), spot(2, *A2, to="s3"), spot(3, *A3, to="s4")), tools=["show", "place", "link"])),
    q("A hot spot has No fill, and not 100% transparency. What happens when people click in its middle?", ["Nothing, because there is no surface to click", "It works better, because it is lighter", "The map goes away", "PowerPoint closes"], "Without a fill, only the line of the shape can be clicked. Use a fill with 100% transparency.", title="Predict the result"),
    fill("Complete the rules.", ["Page 1 comes: [[Appear]]", "Page 2 goes: [[Disappear]]", "Both together: With [[Previous]]", "Hot spot: transparency [[100]]%"], ["Next", "0"], "The pages of the tabs need the same size and the same place."),
    task("Find the mistake: two pages at once", "<p>A click on <strong>Strong</strong> shows its page, but the page <strong>Mild</strong> stays. If you go back to Mild, nothing changes.</p><ol><li>Add <strong>Disappear</strong> for <strong>Rectangle 3</strong>. Trigger: <strong>Rounded Rectangle 2</strong>. Start: <strong>With Previous</strong>.</li></ol>",
         deck(tg(TB("Which coffee?"), (R + "1", X + "3", "appear"), (R + "1", X + "4", "gone", "with"), (R + "2", X + "4", "appear")), **SH), [press("Strong shows only its page", 1, [X + "4"], [X + "3"], "Mild", "Strong"), press("Mild still shows only its page", 1, [X + "3"], [X + "4"], "Strong", "Mild")],
         sol([TB("Which coffee?")], f"[Trigger, slide 1: {R}2 > {X}3: Disappear, With Previous]"), "The new effect comes after the Appear of the same button."),
    task("Your turn: finish the map", "<p>The shape over <strong>Mill Lane</strong> is still visible and has no link.</p><ol><li>Give <strong>Rectangle 3</strong> a link to <strong>slide 4</strong>.</li><li>Open <strong>Shape Format</strong> and set its <strong>Transparency</strong> to <strong>100%</strong>.</li><li>Test it in the show.</li><li>Save as <strong>town-map</strong> in the <strong>Work</strong> folder.</li></ol>",
         deck(*MAPP(spot(1, *A1, to="s2"), spot(2, *A2, to="s3"), spot(3, *A3, tr=40)), tools=["show", "place", "link"], adv=["effects"], save=SAVE_IN),
         [chk("link", "Mill Lane goes to slide 4", "{got}.", slide=1, of={"id": 3}, to="s4"), adv("The shape is see-through", key="tr", is_=100, slide=1, of={"id": 3}), chk("link", "Harbour still goes to slide 3", "{got}.", slide=1, of={"id": 2}, to="s3"), saved("town-map")],
         sol(MAPP(), "[Link Rectangle 3, slide 1: slide 4]", "[Set Rectangle 3, slide 1: Transparency 100%]", save_line("town-map")), "Click the shape over Mill Lane. Then click Link.",
         tip=tip("give people a sign", "People do not know that they can click. Write one line on the slide: <strong>Click your caf\u00e9</strong>.")),
], note("Tabs change a part of the slide with triggers. A clickable map uses see-through shapes with links to other slides.", ["Put the pages of the tabs on top of each other.", "Each tab: Appear for its page, Disappear With Previous for the others.", "For a map, draw a shape over each place.", "Give the shape a link and 100% transparency.", "Put a button for the way back on each slide."], HOT, "tabs-and-a-clickable-map",
        ("Click your caf\u00e9", "<p>Start the show and go to Harbour and back.</p>", deck(*MAPP(spot(1, *A1, to="s2"), spot(2, *A2, to="s3"), spot(3, *A3, to="s4")), tools=["show"]), ["Three see-through shapes lie on the map.", "Each one has a link to a slide.", "The house goes to the first slide."]),
        ("Forgetting the way back", "People are lost on slide 3.", "Add a Home button to every slide"),
        [practice("Easy", "One more link", "<p>Give <strong>Rectangle 1</strong> a link to <strong>slide 2</strong>.</p>", deck(*MAPP(spot(1, *A1))[:2], tools=["link", "show"]), deck(*MAPP(spot(1, *A1, to="s2"))[:2]), "<p>The shape lies over Station Road.</p>")]))

QU = lambda: only("Where does our coffee grow?", b(1, 3, 5.5, "Norway"), b(2, 3, 9, "Peru"), b(3, 3, 12.5, "London"), card(4, 13, 5.2, 17, 3, "Too cold. Try again.", "paleyellow", 20), card(5, 13, 8.7, 17, 3, "Yes! High in the hills.", "palegreen", 20), card(6, 13, 12.2, 17, 3, "Only in our cups. Try again.", "paleyellow", 20))   # noqa: E731
FULL = [(R + "1", X + "4", "appear"), (R + "2", X + "5", "appear"), (R + "3", X + "6", "appear")]
Q2 = lambda: only("How hot is the best milk foam?", b(1, 3, 6, "65 degrees"), b(2, 3, 10.5, "100 degrees"), card(3, 13, 5.6, 17, 3.2, "Right! Sweet and soft.", "palegreen", 20), card(4, 13, 10.1, 17, 3.2, "Too hot: the milk burns.", "paleyellow", 20))   # noqa: E731
S.lesson("a-quiz-that-answers-back", "A Quiz That Answers Back", "Give every answer its own reply.", [
    learn("Learn from a click", "<p>New staff learn better with a small quiz than with a long text. A click on an answer says at once if it is right, and why.</p>", terms=["Reply"], img="a-quiz-that-answers-back", box=QZ,
          cheat=[("One button for each answer", "The trigger"), ("One reply for each button", "The object that appears")]),
    q("Which reply helps most after a wrong answer?", ["Too cold for coffee. Try again.", "Wrong!!!", "No.", "Wrong. You did not listen!"], "It says why the answer is wrong, and gives a second chance."),
    learn("Play the quiz", "<p>Try it: start the show and click all three answers. Open <strong>Trigger</strong> and count the lines.</p>", deck=deck(tg(QU(), *FULL), **SH),
          after="<p>Three answers, three replies, three triggers. The colour helps, and the words say it too.</p>", rem=True),
    q("People click beside the buttons, and the next slide comes too early. How do you stop this?", ["Turn off On Mouse Click in Transitions for this slide", "Make the buttons smaller", "Tell everybody not to click beside the buttons", "Delete the next slide"], "Then only a button takes people to the next slide. Do not forget to add this button.", title="Predict the result"),
    fill("Complete the parts of a quiz slide.", ["One [[question]]", "Two to four [[buttons]]", "One [[reply]] for each", "Say [[why]]."], ["song", "footer"], "The right answer needs a reason too."),
    task("Find the mistake: a silent answer", "<p>A click on <strong>London</strong> does nothing. And its reply is on the slide from the start.</p><ol><li>Give <strong>Rectangle 6</strong> the effect <strong>Appear</strong> with the trigger <strong>Rounded Rectangle 3</strong>.</li></ol>", deck(tg(QU(), *FULL[:2]), **SH),
         [press("All replies are hidden at the start", 1, hide=[X + "4", X + "5", X + "6"]), press("London has its reply", 1, [X + "6"], [X + "5"], "London")], sol([QU()], f"[Trigger, slide 1: {R}3 > {X}6: Appear]"), "Every reply needs its own trigger."),
    task("Your turn: a quiz for new staff", "<ol><li>A click on <strong>65 degrees</strong> shows <strong>Right! Sweet and soft.</strong></li><li>A click on <strong>100 degrees</strong> shows <strong>Too hot: the milk burns.</strong></li><li>Both replies are hidden at the start.</li><li>Save as <strong>milk-quiz</strong> in the <strong>Work</strong> folder.</li></ol>", deck(Q2(), save=SAVE_IN, **SH),
         [press("Both replies are hidden at the start", 1, hide=[X + "3", X + "4"]), press("65 degrees is right", 1, [X + "3"], [X + "4"], "65 degrees"), press("100 degrees gets the other reply", 1, [X + "4"], [X + "3"], "100 degrees"), saved("milk-quiz")],
         sol([Q2()], f"[Trigger, slide 1: {R}1 > {X}3: Appear]", f"[Trigger, slide 1: {R}2 > {X}4: Appear]", save_line("milk-quiz")), "Use any entrance effect. Appear is the fastest.",
         tip=tip("copy the slide", "When one quiz slide works, duplicate it and change only the words. The triggers stay.")),
], note("In a quiz slide, each answer is a button, and each button shows its own reply.", ["Write the question and the answers.", "Write a reply for each answer.", "Give the objects clear names in the Selection Pane.", "Give each reply an effect and its trigger.", "Turn off <strong>On Mouse Click</strong> for this slide."], QZ, "a-quiz-that-answers-back",
        ("Three answers", "<p>Start the show and try them all.</p>", deck(tg(QU(), *FULL), **SH), ["Norway: a reason and a second chance.", "Peru: right, with a reason.", "London: friendly words and a second chance."]),
        ("Only one reply for all wrong answers", "People do not learn why.", "Write one reason for each"),
        [practice("Easy", "One reply", "<p>A click on <strong>65 degrees</strong> shows the green reply with <strong>Zoom</strong>.</p>", deck(tg(Q2(), (R + "2", X + "4", "appear")), **SH), deck(tg(Q2(), (R + "2", X + "4", "appear"), (R + "1", X + "3", "zoom"))), "<p>The trigger is Rounded Rectangle 1.</p>")]))

RV = lambda *bk: pic("roastvideo", 3, 5, 18, 10.1, "A video of 20 seconds: green coffee beans get brown", **({"bk": list(bk)} if bk else {}))   # noqa: E731
CR = lambda *bk: only("How we roast", RV(*bk), card(1, 22, 6.5, 10, 4, "Now they are ready!"))   # noqa: E731
VS = {"tools": ["show", "place"], "adv": ["bookmark", "trigger"]}
S.lesson("start-at-a-bookmark", "Start Something at a Bookmark", "Let words appear at the right moment of a video.", [
    learn("Look, now!", "<p>A video runs, and at one moment something important happens. You want words on the slide exactly then. A bookmark marks this moment.</p>", terms=["Bookmark"], img="a-bookmark-in-a-video", box=BK,
          cheat=[("Add Bookmark", "On the Playback tab"), ("Trigger > On Bookmark", "The effect plays at this moment")]),
    q("Who starts the effect with On Bookmark?", ["The video, when it gets to the bookmark", "A click on the text during the video", "The next slide", "The mouse pointer"], "You only start the video. The rest happens by itself."),
    learn("Watch the video", "<p>Try it: start the show and click the video. Wait until second 16. What appears?</p><p>Back in the editor, open <strong>Bookmarks</strong>. Move the time up and down and look at the beans.</p>", deck=deck(tg(CR(16), ("Bookmark 1", X + "1", "appear")), **VS),
          after="<p>The yellow point on the time line is the bookmark.</p>", rem=True),
    q("You cut the first 5 seconds of the video with Trim. The bookmark was at second 3. What happens?", ["This part does not play, so the effect does not start", "The effect starts at the end", "The video gets longer", "The bookmark moves with the cut and starts at second 8"], "Trim the video first. Then set the bookmarks.", title="Predict the result"),
    fill("Complete the steps.", ["1. Play the video and [[pause]].", "2. Add [[Bookmark]]", "3. Give the text an [[effect]].", "4. Trigger > On [[Bookmark]]"], ["footer", "Click"], "The order is important: without a bookmark, the list is grey."),
    task("Find the mistake: too early", "<p>The words <strong>Now they are ready!</strong> come at second 4, but then the beans are still green.</p><ol><li>Open <strong>Bookmarks</strong> and remove the bookmark.</li><li>Add a new one at <strong>16</strong> seconds. The trigger still knows Bookmark 1.</li></ol>", deck(tg(CR(4), ("Bookmark 1", X + "1", "appear")), **VS),
         [ex("bookmarks", "There is one bookmark, at 16 seconds", slide=1, at=[16]), press("The words come at the bookmark", 1, [X + "1"], (), "Bookmark 1")], sol([CR(4)], "[Add Bookmark, slide 1: 16 seconds]", "[Remove Bookmark, slide 1: 4 seconds]"), "The button for the old bookmark is under the video. Then set the time to 16 and click Add Bookmark."),
    task("Your turn: smoke at 13", "<p>At second 13 you can see the first smoke.</p><ol><li>Add a bookmark at <strong>13</strong> seconds.</li><li>Give <strong>Rectangle 1</strong> the effect <strong>Fade</strong> with the trigger <strong>On Bookmark: Bookmark 1</strong>.</li><li>Test it in the show.</li><li>Save as <strong>first-smoke</strong> in the <strong>Work</strong> folder.</li></ol>", deck(only("The first smoke", RV(), card(1, 22, 6.5, 10, 4, "Do you see the smoke?")), save=SAVE_IN, **VS),
         [ex("bookmarks", "There is a bookmark at 13 seconds", slide=1, at=[13]), press("The words are hidden at the start", 1, hide=[X + "1"]), press("They come at the bookmark", 1, [X + "1"], (), "Bookmark 1"), saved("first-smoke")],
         sol([only("The first smoke", RV())], "[Add Bookmark, slide 1: 13 seconds]", f"[Trigger, slide 1: Bookmark 1 > {X}1: Fade]", save_line("first-smoke")), "Set the time to 13. Then click Add Bookmark.",
         tip=tip("subtitles by hand", "With three bookmarks and three texts you can make short titles for a video. For everything that is said, use real captions: Section 10 shows how.")),
], note("A bookmark marks one moment of a video. An effect with the trigger On Bookmark starts at this moment.", ["Trim the video first.", "Play it and pause at the right moment.", "Choose <strong>Playback</strong> &gt; <strong>Add Bookmark</strong>.", "Give the text an effect.", "Choose <strong>Trigger</strong> &gt; <strong>On Bookmark</strong>."], BK, "a-bookmark-in-a-video",
        ("Two moments", "<p>Start the show and click the video.</p>", deck(tg(only("How we roast", RV(5, 16), card(1, 22, 5.5, 10, 3.4, "Still green", "palegreen", 20), card(2, 22, 10, 10, 3.4, "Ready!", "paleyellow", 20)), ("Bookmark 1", X + "1", "fade"), ("Bookmark 2", X + "2", "fade")), **VS), ["Bookmark 1 is at second 5.", "Bookmark 2 is at second 16.", "Each one has its own text."]),
        ("Using a Delay and not a bookmark", "When the video starts late, the words come at the wrong moment.", "Use a bookmark"),
        [practice("Easy", "A bookmark", "<p>Add a bookmark at <strong>10</strong> seconds.</p>", deck(only("Half way", RV()), tools=["show"], adv=["bookmark"]), deck(only("Half way", RV(10))), "<p>Type 10, then click the button.</p>")]))

HOMEB = shape("abhome", 9, 30, 16, 2.4, 2.4, "", "teal", "deep", ln="first")
SCR = lambda back=True, l1="s2", l2="s3": [only("Welcome to Thimble Hill", b(1, 6, 8, "Menu", 9, 4, **({"ln": l1} if l1 else {})), b(2, 19, 8, "Where we are", 9, 4, **({"ln": l2} if l2 else {}))), {**slide("Menu", "Coffee from 2.40", "Cake from 3.10"), "pics": [HOMEB]}, {**slide("Where we are", "Six caf\u00e9s in the town"), **({"pics": [HOMEB]} if back else {})}]   # noqa: E731
KT = {"tools": ["show", "setup", "link", "action", "place", "shape"], "shapes": ["abhome", "round"]}
S.lesson("a-public-screen", "A Screen That Works without You", "Make a kiosk show with buttons and a way back.", [
    learn("Nobody is there to help", "<p>The screen stands at the entrance. People click, read and walk away. The next person must find the start again, without you.</p>", terms=["Kiosk"], img="a-screen-that-works-alone", box=KI,
          cheat=[("Browsed at a kiosk", "Only buttons and links work"), ("Home button", "The way back on every slide")]),
    q("A visitor clicks on an empty place of a kiosk slide. What happens?", ["Nothing", "The next slide comes", "The show ends", "A menu opens"], "In a kiosk show, the mouse works only on buttons, links and triggers."),
    learn("Use the screen", "<p>Try it: start the show. Click beside the buttons, then on a button. Find your way back. Press <kbd>Esc</kbd> to leave.</p><p>Then open <strong>Set Up Slide Show</strong>. Which type is chosen?</p>", deck=deck(*SCR(), setup={"t": "kiosk", "lp": True}, **KT),
          after="<p>You can use triggers on a kiosk slide too. So a quiz works there.</p>", rem=True),
    q("There is no Home button on slide 3 of a kiosk show. What does the next visitor see?", ["Slide 3, and cannot leave it", "The start slide, as always", "A black screen", "An error message"], "Test every slide: can you get back to the start from here?", title="Predict the result"),
    fill("Complete the checklist for a public screen.", ["Type: Browsed at a [[kiosk]]", "[[Big]] buttons", "A [[Home]] button everywhere", "[[Test]] every way."], ["Small", "Print"], "Big buttons are better, because many people use a finger."),
    task("Find the mistake: a dead end", "<p>On slide 3 there is no way back.</p><ol><li>Go to slide 3. Insert the shape <strong>Action Button Home</strong>. It gets the link to the first slide by itself.</li><li>Test it in the show.</li></ol>", deck(*SCR(False), setup={"t": "kiosk", "lp": True}, **KT),
         [chk("link", "Slide 3 has a button to the first slide", "{got}.", slide=3, of={"kind": "abhome"}, to=["first", "s1"]), chk("setup", "It is still a kiosk show", "{got}.", is_="kiosk")], sol(SCR(False), "[Insert Action Button Home on slide 3]", "[Shape Action Button Home 1, slide 3: 30 cm from the left, 16 cm from the top]", "[Action Action Button Home 1, slide 3: First Slide]"), "Shapes has a button with a house. After you insert it, click OK."),
    task("Your turn: get the screen ready", "<ol><li>Slide 1: give the button <strong>Where we are</strong> a link to <strong>slide 3</strong>.</li><li>Open <strong>Set Up Slide Show</strong> and choose <strong>Browsed at a kiosk</strong>.</li><li>Test both ways in the show.</li><li>Save as <strong>entrance-screen</strong> in the <strong>Work</strong> folder.</li></ol>", deck(*SCR(l2=""), save=SAVE_IN, **KT),
         [chk("link", "Where we are goes to slide 3", "{got}.", slide=1, of={"id": 2}, to="s3"), chk("link", "Menu still goes to slide 2", "{got}.", slide=1, of={"id": 1}, to="s2"), chk("setup", "It is a kiosk show", "{got}.", is_="kiosk"), saved("entrance-screen")],
         sol(SCR(l2=""), "[Link Rounded Rectangle 2, slide 1: slide 3]", "[Set Up Slide Show: Browsed at a kiosk]", save_line("entrance-screen")), "Click the button on slide 1, then Link.",
         tip=tip("watch a stranger", "Ask somebody who has never seen the screen to find the price of a coffee. Do not help. If it takes more than ten seconds, change the first slide.")),
], note("A public screen runs as a kiosk show. Only buttons and links work, so every slide needs a way back.", ["Make a start slide with big buttons.", "Give each button a link.", "Put a Home button on every other slide.", "Choose <strong>Slide Show</strong> &gt; <strong>Set Up Slide Show</strong> &gt; <strong>Browsed at a kiosk</strong>.", "Test every way."], KI, "a-screen-that-works-alone",
        ("A small public screen", "<p>Start it and visit both slides.</p>", deck(*SCR(), setup={"t": "kiosk", "lp": True}, tools=["show", "setup"]), ["Two big buttons on the start slide.", "A house on each other slide.", "<kbd>Esc</kbd> ends the show."]),
        ("Small text links", "Nobody can hit them with a finger.", "Use big buttons with clear words"),
        [practice("Easy", "Make it a kiosk", "<p>Choose <strong>Browsed at a kiosk</strong>.</p>", deck(*SCR(), save=SAVE_IN, **KT), deck(*SCR(), save=SAVE_IN), "<p>The slides look the same. Only the show is different.</p>")]))

CW = [only("Cedar Walk: choose a place", pic("trailmap", 5, 4.9, 24, 13.5, "A trail map with the old cedar, the frog pond and the bird tower"), spot(1, 7.5, 10.2, 6, 2.8, to="s2"), spot(2, 19, 12.8, 6, 2.8, tr=40)),
      {**only("The old cedar", b(1, 3, 6, "How old?"), card(2, 13, 5.6, 17, 3.2, "It is 300 years old."), HOMEB)},
      {**only("Frog pond: who lives here?", b(1, 3, 5.5, "A shark"), b(2, 3, 9.5, "A newt"), card(3, 13, 5.1, 17, 3.2, "It needs the sea. Try again.", "paleyellow", 20), card(4, 13, 9.1, 17, 3.2, "Yes, 40 newts live here.", "palegreen", 20), HOMEB)}]
S.lesson("section-5-quiz-and-project", "Section 5 Quiz and Project", "Test yourself, then build the public screen for a nature trail.", [
    learn("What you can do now", "<p>Now you can:</p><ul><li>use a trigger for a button</li><li>show and hide with one or two buttons</li><li>make tabs and a clickable map</li><li>write a quiz with replies</li><li>start an effect at a bookmark</li><li>set up a public screen</li></ul><p>This lesson has a short quiz and a project.</p>"),
    q("A text has the effect Fade with a trigger. Which object do you select first when you make this?", ["The text", "The button", "The slide", "The video"], "The text gets the effect. Then you choose its trigger."),
    q("An object with Appear and then Disappear on the same button is there after three clicks.", True, "There, away, there again."),
    q("Which start do you choose for the Disappear in a tab?", ["With Previous", "On Click", "After ten seconds", "Never"], "Then one click shows the new page and hides the old one."),
    q("How do you make a hot spot on a picture?", ["A shape with 100% transparency and a link", "A shape with No fill and a black line", "A text box with the word click", "A second picture"], "It needs a fill, so that people can click in the middle."),
    q("What does On Bookmark wait for?", ["The right moment of a video", "A double-click", "A click at the end of the show", "The Enter key"], "The video starts the effect."),
    q("In a kiosk show, a click on an empty place shows the next slide.", False, "Only buttons, links and triggers work."),
    fill("Complete the table.", ["Starts an effect: [[trigger]]", "Brings it: [[Appear]]", "Takes it away: [[Disappear]]", "A moment: [[bookmark]]", "A public screen: [[kiosk]]"], ["footer", "Print"], "Five words from this section."),
    task("Project: Cedar Walk Nature Trail", "<p>Build the screen for the visitor centre of a nature trail.</p><ol><li>Slide 1: the shape over <strong>Frog pond</strong> gets a link to <strong>slide 3</strong> and <strong>100%</strong> transparency. [2]</li><li>Slide 2: a click on <strong>How old?</strong> shows the answer. A second click hides it. [3]</li><li>Slide 3: each answer shows its own reply. Both replies are hidden at the start. [4]</li><li>Set the show to <strong>Browsed at a kiosk</strong>. [1]</li><li>Save as <strong>cedar-walk</strong> in the <strong>Work</strong> folder. [2]</li></ol><p>12 marks.</p>",
         deck(*CW, tools=["show", "setup", "link", "place"], adv=["trigger", "effects"], save=SAVE_IN),
         [chk("link", "The frog pond goes to slide 3", "{got}.", slide=1, of={"id": 2}, to="s3"), adv("Its shape is see-through", key="tr", is_=100, slide=1, of={"id": 2}), press("Slide 2: the answer is hidden at the start", 2, hide=[X + "2"]), press("Slide 2: one click shows it", 2, [X + "2"], (), "How old?"), press("Slide 2: the second click hides it", 2, (), [X + "2"], "How old?", "How old?"),
          press("Slide 3: both replies are hidden at the start", 3, hide=[X + "3", X + "4"]), press("Slide 3: the shark gets its reply", 3, [X + "3"], [X + "4"], "A shark"), press("Slide 3: the newt gets its reply", 3, [X + "4"], [X + "3"], "A newt"), chk("setup", "It is a kiosk show", "{got}.", is_="kiosk"), saved("cedar-walk")],
         sol(CW, "[Link Rectangle 2, slide 1: slide 3]", "[Set Rectangle 2, slide 1: Transparency 100%]", f"[Trigger, slide 2: {R}1 > {X}2: Appear]", f"[Trigger, slide 2: {R}1 > {X}2: Disappear]", f"[Trigger, slide 3: {R}1 > {X}3: Appear]", f"[Trigger, slide 3: {R}2 > {X}4: Appear]", "[Set Up Slide Show: Browsed at a kiosk]", save_line("cedar-walk")),
         "Do one slide after the other, and test each one in the show.", tip=tip("play it like a child", "Click everywhere, fast and without a plan. That is what visitors do. Nothing may break."), project=True),
    learn("Now try it in PowerPoint", "<p>Do the same project in the real program.</p><ol><li>Download the practice file and open it.</li><li>Slide 1: click the shape over the pond. <strong>Insert</strong> &gt; <strong>Link</strong>, and <strong>Format Shape</strong> &gt; <strong>Transparency</strong> 100%.</li><li>Slides 2 and 3: <strong>Animations</strong> &gt; <strong>Appear</strong>, then <strong>Trigger</strong> &gt; <strong>On Click of</strong>.</li><li>For the second step on slide 2, use <strong>Add Animation</strong>.</li><li><strong>Slide Show</strong> &gt; <strong>Set Up Slide Show</strong> &gt; <strong>Browsed at a kiosk</strong>.</li></ol>", practice=True,
          after="<p>Then run the model answer and compare. Press <kbd>Esc</kbd> to leave the kiosk show.</p>"),
])
if __name__ == "__main__":
    S.write()
