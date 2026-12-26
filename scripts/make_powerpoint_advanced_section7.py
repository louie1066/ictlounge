"""Section 7 of PowerPoint Advanced (Animation You Control): section-7.json and notes-7.json. Run: python3 scripts/make_powerpoint_advanced_section7.py"""
from powerpoint_advanced_lib import SAVE_IN, Section, adv, box, chk, deck, fill, first, learn, only, pic, practice, q, saved, shape, sol, task, tip, words

T = {
    "Entrance": "An animation that brings something onto the slide.", "Emphasis": "An animation for something that is on the slide already.", "Exit": "An animation that takes something away.", "Motion path": "An animation that moves something along a line.",
    "With Previous": "It starts together with the animation before it.", "After Previous": "It starts when the animation before it has finished.", "Delay": "The time to wait before an animation starts.",
    "Grow/Shrink": "An emphasis that changes the size.", "Duration": "How long an animation takes.",
    "Start point": "The green end of a motion path.", "End point": "The red end of a motion path.",
    "After animation": "What happens to an object when its animation is over.", "Dim": "To make an old point pale, so that people look at the new one.",
    "By Series": "Builds a chart colour by colour.", "By Category": "Builds a chart group by group.",
    "Morph": "A transition that moves the same objects from one slide to the next.", "Duplicate Slide": "The command that makes a copy of a slide.",
}
REM = {
    1: ["Ask first: does it come, stay, move or leave?", "One idea needs one animation."],
    2: ["With Previous: together. After Previous: one after the other.", "The Animation Pane shows the order from top to bottom."],
    3: ["Emphasis says: look here now.", "Exit makes space for something new."],
    4: ["Green is the start, and red is the end.", "Check the path in the slide show, not only in the editor."],
    5: ["Dim old points to grey.", "Use By Paragraph, so that one click brings one point."],
    6: ["By Series compares the colours.", "By Category tells a story in time."],
    7: ["Duplicate the slide first, then change the copy.", "Put Morph on the second slide."],
}
EN = box("Animations > Add Animation", "Green stars are entrances, yellow ones are emphasis, and red ones are exits. <strong>Motion Paths</strong> are at the bottom of the list. Use <strong>Add Animation</strong> for a second effect on the same object. The other button changes the first one.")
AP = box("Animations > Animation Pane", "Choose <strong>Start</strong>, <strong>Duration</strong> and <strong>Delay</strong> on the ribbon. Drag an animation up or down in the pane to change the order.", win="Alt, A, C")
EE = box("Animations > Add Animation > Emphasis or Exit", "For <strong>Grow/Shrink</strong>, the size is in <strong>Effect Options</strong>. The usual size is 150%.")
MP = box("Animations > Add Animation > Motion Paths", "Choose <strong>Lines</strong>, <strong>Arcs</strong>, <strong>Loops</strong> or <strong>Custom Path</strong> to draw your own. Click the path and drag the red point. <strong>Effect Options</strong> has the direction.")
AA = box("Animation Pane > Effect Options", "Click the small arrow next to the animation and choose <strong>Effect Options</strong>. On the tab <strong>Effect</strong>, open the list <strong>After animation</strong> and choose a colour or <strong>Hide on Next Mouse Click</strong>.")
CH = box("Animations > Effect Options > By Series", "First give the chart an entrance, such as <strong>Wipe</strong>. The sequence choices come from the kind of chart. The axes come first.")
MO = box("Transitions > Morph", "Then choose <strong>Effect Options</strong>: Objects, Words or Characters. To help PowerPoint find a pair, give both objects the same name in the <strong>Selection Pane</strong>, with two exclamation marks in front, such as <strong>!!ball</strong>.")
S = Section(7, "Animation You Control", "Detailed notes for PowerPoint Advanced Section 7: the four kinds of animation, the Animation Pane, motion paths, dimming, charts step by step and Morph.", T, REM)
AN = ["anpane"]


def tl(label, n, *want):
    return chk("timeline", label, "{got}.", slide=n, **{"is": list(want)})


def e(w, t, s="click", **kw):
    return {"w": w, "t": t, "s": s, **kw}


def L(n, title, *more):
    return [f"Slide {n}", "Layout: Title Only", "Title: " + title, *more]


def sh(kind, n, x, y, w, h, text="", fill_="teal", **kw):
    return {**shape(kind, n, x, y, w, h, text, fill_, "black"), "ts": 24, "b": True, **kw}


PEN = lambda **k: pic("penguin", 3, 6, 8, 11, "A penguin", **k)   # noqa: E731
FISH = sh("oval", 2, 14, 7, 7, 7, "Fish", "orange", tc="black")
SIGN = sh("round", 3, 23, 8, 8, 5, "11 o'clock", "purple")
FEED = lambda *t, **k: {**only("Feeding time", PEN(), FISH, SIGN), **({"ad": {"tl": list(t)}} if t else {}), **k}   # noqa: E731
P, F, C = "Penguin", "Oval 2", "Rounded Rectangle 3"
S.lesson("four-kinds-of-animation", "Four Kinds of Animation", "Bring something in, show it, move it, or take it away.", [
    learn("What should it do?", "<p>An animation is not decoration. It tells people where to look. First decide what the object does. Then the kind is clear.</p>", terms=["Entrance", "Emphasis", "Exit", "Motion path"], img="four-kinds-of-animation", box=EN),
    q("The old price is on the slide. It should disappear before the new one comes. What does the old price need?", ["An exit", "An entrance", "An emphasis", "A motion path"], "It is there, and it leaves. That is an exit."),
    learn("One of each kind", "<p>Try it: click <strong>Animation Pane</strong>. Add <strong>Fade</strong> for the penguin, <strong>Spin</strong> for the fish and <strong>Fade Out</strong> for the sign. Then click <strong>Play This Slide</strong>.</p>", deck=deck(FEED(), adv=AN, tools=["show"]), after="<p>The small numbers on the slide show the clicks. Is your device set to less movement? Then things change at once, and the words under the slide say what happened.</p>", rem=True),
    q("You give the penguin an emphasis and no entrance. Is it on the slide before the first click?", ["Yes", "No", "Only its shadow", "Only in the notes"], "Only an entrance hides an object at the start. Emphasis is for things that are there already.", title="Predict the result"),
    fill("Which kind?", ["It comes: [[entrance]]", "Look at it: [[emphasis]]", "It goes away: [[exit]]", "It travels: [[motion path]]"], ["transition", "theme"], "A transition is for the whole slide. An animation is for one object."),
    task("Find the mistake: the penguin leaves", "<p>The penguin should come onto the slide, but it has an exit.</p><ol><li>Remove its animation.</li><li>Give it the entrance <strong>Fade</strong>.</li></ol>", deck(FEED(e(P, "out")), adv=AN, tools=["show"]), [tl("The penguin has one animation: Fade", 1, e(P, "fade"))], L(1, "Feeding time", "[Animation, slide 1: Remove 1]", "[Animation, slide 1: Add Penguin Fade]"), "First Remove Animation. Then choose the object Penguin and the effect Fade."),
    task("Your turn: three animations", "<ol><li>Penguin: entrance <strong>Fly In</strong>.</li><li>Oval 2 (the fish): emphasis <strong>Pulse</strong>.</li><li>Rounded Rectangle 3 (the time): entrance <strong>Zoom</strong>.</li><li>Save as <strong>feeding-time</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(FEED(), adv=AN, tools=["show"], save=SAVE_IN), [tl("Three animations in this order", 1, e(P, "fly"), e(F, "pulse"), e(C, "zoom")), saved("feeding-time")], L(1, "Feeding time", "[Animation, slide 1: Add Penguin Fly In]", "[Animation, slide 1: Add Oval 2 Pulse]", "[Animation, slide 1: Add Rounded Rectangle 3 Zoom]", "[Save as feeding-time in Level 3]"),
         "Choose the object, choose the effect, click Add Animation. Three times.", tip=tip("add or change?", "In PowerPoint, the big list <strong>changes</strong> the animation. The button <strong>Add Animation</strong> adds one more.")),
], {"intro": "<p>There are four kinds: in, look, out and move. Each one has a colour in PowerPoint.</p>", "steps": ["Click the object.", "Choose <strong>Animations</strong> &gt; <strong>Add Animation</strong>.", "Choose the kind and the effect.", "Play the slide."], "box": EN, "img": "four-kinds-of-animation",
    "example": ("Three clicks", "<p>Click Animation Pane, then Play This Slide.</p>", deck(FEED(e(P, "fade"), e(F, "pulse"), e(C, "out")), adv=AN, tools=["show"]), ["Click 1: the penguin comes.", "Click 2: look at the fish.", "Click 3: the time goes away."]),
    "wrong": ("An animation on everything", "People wait for effects and forget the message.", "Animate only what you explain step by step"),
    "practice": [practice("Easy", "Spin", "<p>Give Oval 2 the emphasis <strong>Spin</strong>.</p>", deck(FEED(), adv=AN, tools=["show"]), deck(FEED(e(F, "spin", u=2))), "<p>It turns once.</p>"),
                 practice("Medium", "Clean up", "<p>Remove the animation of the penguin. Keep the other one.</p>", deck(FEED(e(P, "fly"), e(C, "zoom")), adv=AN, tools=["show"]), deck(FEED(e(C, "zoom"))), "<p>Now the penguin is there from the start.</p>")]})

S.lesson("time-your-animations", "Time Your Animations", "Start animations together, one after the other, or a little later.", [
    learn("Fewer clicks", "<p>Three things, three clicks? Often one click is enough. The first animation waits for you. The others follow by themselves.</p>", terms=["With Previous", "After Previous", "Delay"], img="start-of-animations", box=AP),
    q("The fish and the time should appear at the same moment. What do you choose for the second one?", ["With Previous", "After Previous", "On Click", "Delay 5"], "With means together."),
    learn("Play with the time", "<p>Try it: click <strong>Animation Pane</strong>. Choose the second animation and set Start to <strong>With Previous</strong>. Choose the third one, set <strong>After Previous</strong> and a delay of 1 second. Play the slide.</p>", deck=deck(FEED(e(P, "fade"), e(F, "zoom"), e(C, "wipe")), adv=AN, tools=["show"]), after="<p>Look at the numbers on the slide. They show the click. Two objects with the same number come with the same click.</p>", rem=True),
    q("The very first animation of a slide has the start After Previous. When does it start?", ["By itself, when the slide opens", "After the first click", "Never", "After the last animation"], "There is nothing before it, so it starts at once.", title="Predict the result"),
    fill("Complete the sentences.", ["Together: [[With]] Previous", "One after the other: [[After]]", "Wait a moment: [[Delay]]", "You decide: On [[Click]]"], ["Loop", "Exit"], "Three starts and one delay are enough for almost every slide."),
    task("Find the mistake: too many clicks", "<p>The speaker clicks three times for one idea.</p><ol><li>The fish must come <strong>with</strong> the penguin.</li><li>The time must come <strong>after</strong> them.</li></ol>", deck(FEED(e(P, "fade"), e(F, "fade"), e(C, "fade")), adv=AN, tools=["show"]), [tl("On Click, With Previous, After Previous", 1, e(P, "fade"), e(F, "fade", "with"), e(C, "fade", "after"))], L(1, "Feeding time", "[Animation, slide 1: Change 2 With Previous]", "[Animation, slide 1: Change 3 After Previous]"), "Choose the animation in the list first. Then change Start."),
    task("Your turn: a small film", "<ol><li>Move the penguin to the first place in the Animation Pane.</li><li>Penguin: start <strong>After Previous</strong>, duration <strong>2</strong> seconds.</li><li>Oval 2: start <strong>After Previous</strong>.</li><li>Rounded Rectangle 3: start <strong>With Previous</strong>, delay <strong>1</strong> second.</li><li>Save as <strong>small-film</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(FEED(e(F, "zoom"), e(C, "zoom"), e(P, "fly")), adv=AN, tools=["show"], save=SAVE_IN),
         [tl("The order and the times are right", 1, e(P, "fly", "after", u=2), e(F, "zoom", "after"), e(C, "zoom", "with", d=1)), saved("small-film")], L(1, "Feeding time", "[Animation, slide 1: Move 3 to 1]", "[Animation, slide 1: Change 1 After Previous, Duration 2]", "[Animation, slide 1: Change 2 After Previous]", "[Animation, slide 1: Change 3 With Previous, Delay 1]", "[Save as small-film in Level 3]"),
         "Use Move Earlier for the penguin. Then set the times from top to bottom.", tip=tip("duration or delay", "Duration is how long it moves. Delay is how long it waits. Tasks often ask for both, so check which number goes where.")),
], {"intro": "<p>The Animation Pane is a list in time. Each animation starts with a click, together with the one before, or after it.</p>", "steps": ["Open the <strong>Animation Pane</strong>.", "Put the animations in the right order.", "Choose <strong>Start</strong> for each one.", "Type <strong>Duration</strong> and <strong>Delay</strong>.", "Play the slide."], "box": AP, "img": "start-of-animations",
    "example": ("One click, three things", "<p>Play the slide and count the clicks.</p>", deck(FEED(e(P, "fade"), e(F, "zoom", "with"), e(C, "wipe", "after", d=0.5)), adv=AN, tools=["show"]), ["The penguin and the fish come together.", "The time comes half a second later.", "You click only once."]),
    "wrong": ("Long durations for small things", "People wait, and you stand there.", "Half a second is enough for most entrances"),
    "practice": [practice("Easy", "Together", "<p>Start the second animation <strong>With Previous</strong>.</p>", deck(FEED(e(P, "fade"), e(F, "fade")), adv=AN, tools=["show"]), deck(FEED(e(P, "fade"), e(F, "fade", "with"))), "<p>Both have the number 1 now.</p>"),
                 practice("Medium", "Wait a little", "<p>The time comes too early. Give the second animation a delay of <strong>2</strong> seconds.</p>", deck(FEED(e(P, "fly"), e(C, "zoom", "after")), adv=AN, tools=["show"]), deck(FEED(e(P, "fly"), e(C, "zoom", "after", d=2))), "<p>People see the penguin first.</p>")]})

OLDP, NEWP = sh("round", 2, 4, 8, 10, 5, "Old: 12 euros", "grey", tc="black"), sh("round", 3, 19, 8, 11, 5, "Now: 9 euros", "darkgreen")
PRICE = lambda *t: {**only("Family tickets", OLDP, NEWP), **({"ad": {"tl": list(t)}} if t else {})}   # noqa: E731
O, NW = "Rounded Rectangle 2", "Rounded Rectangle 3"
S.lesson("emphasis-and-exit", "Emphasis and Exit", "Make people look at one thing, and take old things away.", [
    learn("Look here, goodbye there", "<p>You talk about the new price. Make it bigger at that moment. Then the old price can go. People see the change, not only the result.</p>", terms=["Grow/Shrink", "Duration"], img="emphasis-and-exit", box=EE),
    q("All the words are on the slide. You want people to look at one number for a moment. Which kind?", ["Emphasis", "Entrance", "Exit", "Transition"], "The number is there already. Emphasis makes people look at it."),
    learn("A new price", "<p>Try it: open the <strong>Animation Pane</strong>. Add <strong>Grow/Shrink</strong> for the new price and <strong>Fade Out</strong> for the old one. Play it. Then change the order.</p>", deck=deck(PRICE(), adv=AN, tools=["show"]), rem=True),
    q("An object has an exit on click 1. You go back to this slide later in the show. Is the object there?", ["Yes, until you click again", "No, it is gone for ever", "Only half of it", "Only in Presenter view"], "An animation does not delete anything. When you open the slide again, it starts from the beginning.", title="Predict the result"),
    fill("Complete the sentences.", ["Bigger: [[Grow/Shrink]]", "It turns: [[Spin]]", "It leaves softly: [[Fade Out]]", "How long it takes: [[Duration]]"], ["Crop", "Wipe"], "Soft effects look calm. Use fast ones only for a surprise."),
    task("Find the mistake: the wrong price grows", "<p>The <strong>old</strong> price gets bigger, so everybody looks at 12 euros.</p><ol><li>Remove this animation.</li><li>Give <strong>Grow/Shrink</strong> to the new price.</li></ol>", deck(PRICE(e(O, "grow")), adv=AN, tools=["show"]), [tl("Only the new price grows", 1, e(NW, "grow"))], L(1, "Family tickets", "[Animation, slide 1: Remove 1]", "[Animation, slide 1: Add Rounded Rectangle 3 Grow/Shrink]"), "The new price is Rounded Rectangle 3."),
    task("Your turn: out with the old", "<ol><li>Old price: exit <strong>Fade Out</strong>, on click, duration <strong>1</strong> second.</li><li>New price: emphasis <strong>Grow/Shrink</strong>, <strong>After Previous</strong>.</li><li>Save as <strong>new-price</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(PRICE(), adv=AN, tools=["show"], save=SAVE_IN),
         [tl("The old price fades out, then the new one grows", 1, e(O, "out", u=1), e(NW, "grow", "after")), saved("new-price")], L(1, "Family tickets", "[Animation, slide 1: Add Rounded Rectangle 2 Fade Out, Duration 1]", "[Animation, slide 1: Add Rounded Rectangle 3 Grow/Shrink, After Previous]", "[Save as new-price in Level 3]"), "Add the exit first. New animations go to the end of the list.",
         tip=tip("the same name twice", "Fade is in the list of entrances and in the list of exits. Look at the colour of the star: green comes, red goes.")),
], {"intro": "<p>Emphasis is for objects that are on the slide. Exit takes them away until the slide opens again.</p>", "steps": ["Click the object.", "Choose <strong>Add Animation</strong>.", "Choose a yellow or a red star.", "Set the start and the duration."], "box": EE, "img": "emphasis-and-exit",
    "example": ("Out, then bigger", "<p>Play the slide.</p>", deck(PRICE(e(O, "out", u=1), e(NW, "grow", "after")), adv=AN, tools=["show"]), ["One click starts both.", "The old price goes.", "The new price grows."]),
    "wrong": ("Putting a white box over the old price", "In the notes pages and on paper, people see the white box.", "Use an exit"),
    "practice": [practice("Easy", "A pulse", "<p>Give the new price the emphasis <strong>Pulse</strong>.</p>", deck(PRICE(), adv=AN, tools=["show"]), deck(PRICE(e(NW, "pulse"))), "<p>A pulse is short and calm.</p>"),
                 practice("Medium", "Slower", "<p>The old price leaves too fast. Set its duration to <strong>2</strong> seconds.</p>", deck(PRICE(e(O, "out")), adv=AN, tools=["show"]), deck(PRICE(e(O, "out", u=2))), "<p>Now everybody sees it go.</p>")]})

SEA = lambda *t: {**only("Where does the turtle ferry go?", pic("sailboat", 2, 9, 7, 6, "A small boat"), sh("rect", 2, 27, 9.5, 5, 5, "Island", "darkgreen")), **({"ad": {"tl": list(t)}} if t else {})}   # noqa: E731
B = "Sailing boat"
S.lesson("move-objects-along-a-path", "Move Objects Along a Path", "Let a boat sail over the slide.", [
    learn("From here to there", "<p>A map with a boat that sails from the beach to the island says more than two sentences. A motion path moves the object. The dotted line shows the way in the editor. Nobody sees it in the show.</p>", terms=["Start point", "End point"], img="motion-paths", box=MP),
    q("The boat stops in the middle of the sea. What do you change?", ["The red point", "The green point", "The size of the boat", "The theme"], "The red point is the end. In PowerPoint, drag it to the island. Here, change the length."),
    learn("Set sail", "<p>Try it: open the <strong>Animation Pane</strong>. Add <strong>Line Right</strong> for the sailing boat. Change the <strong>length</strong> until the red point is near the island. Then try <strong>Arc</strong> and <strong>Loop</strong>.</p>", deck=deck(SEA(), adv=AN, tools=["show"]), rem=True),
    q("After the motion path, where is the boat until the end of the slide?", ["At the end of the path", "Back at the start", "It is gone", "In the middle"], "It stays at the red point. Only a loop brings it back to the start.", title="Predict the result"),
    fill("Complete the sentences.", ["Green: the [[start]]", "Red: the [[end]]", "There and round: a [[loop]]", "Draw your own: [[Custom]] Path"], ["theme", "exit"], "The path starts in the middle of the object, not at its edge."),
    task("Find the mistake: the wrong way", "<p>The boat sails to the left and leaves the slide.</p><ol><li>Remove this animation.</li><li>Add <strong>Line Right</strong> with a length between <strong>15</strong> and <strong>19</strong> cm.</li></ol>", deck(SEA(e(B, "left", x=12)), adv=AN, tools=["show"]), [tl("The boat goes to the right and stops near the island", 1, e(B, "right", x=[15, 16, 17, 18, 19]))], L(1, "Where does the turtle ferry go?", "[Animation, slide 1: Remove 1]", "[Animation, slide 1: Add Sailing boat Line Right, Length 17]"), "Add the new path first with its usual length. Then type 17."),
    task("Your turn: sail and arrive", "<ol><li>Boat: <strong>Arc</strong>, length <strong>18</strong> cm, duration <strong>4</strong> seconds, on click.</li><li>Island: emphasis <strong>Pulse</strong>, <strong>After Previous</strong>.</li><li>Save as <strong>turtle-ferry</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(SEA(), adv=AN, tools=["show"], save=SAVE_IN),
         [tl("The boat sails for 4 seconds, then the island pulses", 1, e(B, "arc", x=18, u=4), e("Rectangle 2", "pulse", "after")), saved("turtle-ferry")], L(1, "Where does the turtle ferry go?", "[Animation, slide 1: Add Sailing boat Arc, Length 18, Duration 4]", "[Animation, slide 1: Add Rectangle 2 Pulse, After Previous]", "[Save as turtle-ferry in Level 3]"), "The island is Rectangle 2.", tip=tip("reverse and direction", "Effect Options has the direction of the path and also <strong>Reverse Path Direction</strong>. It changes green and red.")),
], {"intro": "<p>A motion path moves an object from a green point to a red point.</p>", "steps": ["Click the object.", "Choose <strong>Add Animation</strong> &gt; <strong>Motion Paths</strong>.", "Click the path and drag the red point.", "Set the duration. A long way needs more time."], "box": MP, "img": "motion-paths",
    "example": ("A slow boat", "<p>Play it. Then change the duration.</p>", deck(SEA(e(B, "arc", x=18, u=4)), adv=AN, tools=["show"]), ["The dotted line is the way.", "It takes 4 seconds.", "The boat stays at the island."]),
    "wrong": ("A long path in half a second", "Nobody can follow it with their eyes.", "Give a long path 3 or 4 seconds"),
    "practice": [practice("Easy", "Up we go", "<p>Give the boat a <strong>Loop</strong>.</p>", deck(SEA(), adv=AN, tools=["show"]), deck(SEA(e(B, "loop", x=8, u=2))), "<p>It comes back to its place.</p>"),
                 practice("Medium", "Longer", "<p>Make the path <strong>18</strong> cm long and give it <strong>3</strong> seconds.</p>", deck(SEA(e(B, "right", x=6, u=1)), adv=AN, tools=["show"]), deck(SEA(e(B, "right", x=18, u=3))), "<p>The red point is near the island now.</p>")]})

RULES = lambda *t, **k: {"layout": "content", "title": "How to hold a crab", "body": ["Wet your hands", "Hold it from behind", "Put it back softly"], **({"ad": {"tl": list(t)}} if t else {}), **k}   # noqa: E731
RL = ["Slide 1", "Layout: Title and Content", "Title: How to hold a crab", "- Wet your hands", "- Hold it from behind", "- Put it back softly"]
CO = "Content"
S.lesson("dim-a-point-after-you-explain-it", "Dim a Point After You Explain It", "Turn old points grey, so that everybody looks at the new one.", [
    learn("Where are we now?", "<p>You show three points, one by one. At point 3, some people still read point 1. If the old points turn grey, everybody knows where you are.</p>", terms=["After animation", "Dim"], img="dim-old-points", box=AA),
    q("When does a point turn grey?", ["With the next click", "Before it comes", "After the show", "When you print"], "While you talk about it, it is strong. The next click brings the new point and dims the old one."),
    learn("Bright and grey", "<p>Try it: open the <strong>Animation Pane</strong>. Add <strong>Fade</strong> for <strong>Content</strong>. Set Effect Options to <strong>By Paragraph</strong> and After animation to <strong>Grey</strong>. Play the slide and click three times.</p>", deck=deck(RULES(), adv=AN, tools=["show"]), rem=True),
    q("You choose Grey, but you leave the effect As One Object. What happens?", ["All the points come together and turn grey together", "Only the first point turns grey", "Nothing comes", "The title turns grey"], "Dimming one point after the other needs By Paragraph.", title="Predict the result"),
    fill("Complete the sentences.", ["One by one: By [[Paragraph]]", "Old points turn [[grey]].", "Or they go: [[Hide]] on Next Click", "The list: After [[animation]]"], ["Series", "title"], "Hide makes more space. Grey lets people look back."),
    task("Find the mistake: all at once", "<p>All three points come with one click.</p><ol><li>Set Effect Options to <strong>By Paragraph</strong>.</li></ol>", deck(RULES(e(CO, "fade", a="dim")), adv=AN, tools=["show"]), [tl("One point for each click, and the old ones turn grey", 1, e(CO, "fade", g="para", a="dim"))], [*RL, "[Animation, slide 1: Change 1 By Paragraph]"], "The list Effect Options is near the end of the box."),
    task("Your turn: step by step", "<ol><li>Content: entrance <strong>Wipe</strong>, <strong>By Paragraph</strong>.</li><li>After animation: <strong>Grey</strong>.</li><li>Save as <strong>crab-rules</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(RULES(), adv=AN, tools=["show"], save=SAVE_IN), [tl("Wipe, By Paragraph, then Grey", 1, e(CO, "wipe", g="para", a="dim")), saved("crab-rules")], [*RL, "[Animation, slide 1: Add Content Wipe, By Paragraph, After animation Grey]", "[Save as crab-rules in Level 3]"], "Add the effect first. Then the other lists appear.",
         tip=tip("any colour", "The task may ask for another colour. In PowerPoint, <strong>More Colors</strong> is in the same list. A pale grey is still easy to read.")),
], {"intro": "<p>After animation decides what happens to a point when the next one comes.</p>", "steps": ["Give the text an entrance.", "Choose <strong>Effect Options</strong> &gt; <strong>By Paragraph</strong>.", "In the Animation Pane, open <strong>Effect Options</strong>.", "Choose a colour in <strong>After animation</strong>."], "box": AA, "img": "dim-old-points",
    "example": ("Three clicks", "<p>Play the slide.</p>", deck(RULES(e(CO, "fade", g="para", a="dim")), adv=AN, tools=["show"]), ["Each click brings one point.", "The one before turns grey.", "Everybody looks at the new point."]),
    "wrong": ("Dimming to a colour that is almost white", "Nobody can look back at the old points.", "Use a middle grey"),
    "practice": [practice("Easy", "Grey", "<p>Set After animation to <strong>Grey</strong>.</p>", deck(RULES(e(CO, "fade", g="para")), adv=AN, tools=["show"]), deck(RULES(e(CO, "fade", g="para", a="dim"))), "<p>The points stay on the slide.</p>"),
                 practice("Medium", "Gone", "<p>This time each old point must go away: <strong>Hide on Next Mouse Click</strong>.</p>", deck(RULES(e(CO, "fade", g="para", a="dim")), adv=AN, tools=["show"]), deck(RULES(e(CO, "fade", g="para", a="next"))), "<p>There is only one point at a time.</p>")]})

VIS = [["Month", "Children", "Adults"], ["May", "120", "190"], ["June", "210", "250"], ["July", "460", "360"]]


def chart(data=VIS, title="Visitors", **kw):
    return {"chart": "column", "id": 1, "x": 2.33, "y": 5.07, "w": 29.21, "h": 12.6, "data": data, "title": title, "leg": len(data[0]) > 2, **kw}


CHA = lambda *t: {**only("Who visits us?", chart()), **({"ad": {"tl": list(t)}} if t else {})}   # noqa: E731
C1 = "Chart 1"
S.lesson("animate-a-chart-step-by-step", "Animate a Chart Step by Step", "Show a chart in parts and explain each part.", [
    learn("Too much at once", "<p>Six columns appear, and people look everywhere. Show the children first. Talk about them. Then show the adults.</p>", terms=["By Series", "By Category"], img="chart-by-series-or-category", box=CH),
    q("You want to show May first, then June, then July. What do you choose?", ["By Category", "By Series", "As One Object", "By Paragraph"], "Each month is a category. May comes with both of its columns."),
    learn("Build it both ways", "<p>Try it: open the <strong>Animation Pane</strong> and add <strong>Wipe</strong> for the chart. Set Effect Options to <strong>By Series</strong> and play. Then try <strong>By Category</strong>. How many clicks do you need each time?</p>", deck=deck(CHA(), adv=AN, tools=["show"]), rem=True),
    q("The chart has 2 series and 3 months. How many clicks does By Series need?", ["2", "3", "6", "1"], "One click for each series. By Category needs three.", title="Predict the result"),
    fill("Complete the sentences.", ["Colour by colour: By [[Series]]", "Month by month: By [[Category]]", "All together: As One [[Object]]", "A good effect: [[Wipe]]"], ["Slide", "Paragraph"], "Choose the way that fits your story."),
    task("Find the mistake: the wrong story", "<p>The speaker wants to compare children and adults. But the chart comes month by month.</p><ol><li>Change it to <strong>By Series</strong>.</li></ol>", deck(CHA(e(C1, "wipe", g="cat")), adv=AN, tools=["show"]), [tl("The chart comes By Series", 1, e(C1, "wipe", g="series"))], L(1, "Who visits us?", "[Animation, slide 1: Change 1 By Series]"), "Change the list Effect Options."),
    task("Your turn: a chart in three clicks", "<ol><li>Chart: entrance <strong>Fade</strong>, <strong>By Category</strong>, duration <strong>1</strong> second.</li><li>Save as <strong>chart-story</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(CHA(), adv=AN, tools=["show"], save=SAVE_IN), [tl("Fade, By Category, 1 second", 1, e(C1, "fade", g="cat", u=1)), saved("chart-story")], L(1, "Who visits us?", "[Animation, slide 1: Add Chart 1 Fade, By Category, Duration 1]", "[Save as chart-story in Level 3]"), "Add Fade first. Then set the group and the time.", tip=tip("the background", "In Effect Options, the tab <strong>Chart Animation</strong> has the tick <strong>Start animation by drawing the chart background</strong>. Without it, the axes are there from the start.")),
], {"intro": "<p>A chart can come in parts. By Series shows one colour after the other. By Category shows one group after the other.</p>", "steps": ["Click the chart.", "Choose an entrance, such as <strong>Wipe</strong>.", "Choose <strong>Effect Options</strong> &gt; <strong>By Series</strong> or <strong>By Category</strong>.", "Practise what you say at each click."], "box": CH, "img": "chart-by-series-or-category",
    "example": ("Children first", "<p>Play the slide.</p>", deck(CHA(e(C1, "wipe", g="series")), adv=AN, tools=["show"]), ["Click 1: the children.", "Click 2: the adults.", "The axes are there from the start."]),
    "wrong": ("Every single column with its own click", "Twelve clicks are too many, and people get bored.", "Use series or categories"),
    "practice": [practice("Easy", "In one piece", "<p>Show the chart <strong>As One Object</strong>.</p>", deck(CHA(e(C1, "wipe", g="cat")), adv=AN, tools=["show"]), deck(CHA(e(C1, "wipe"))), "<p>One click is enough now.</p>"),
                 practice("Medium", "Month by month", "<p>Add <strong>Wipe</strong> and choose <strong>By Category</strong>.</p>", deck(CHA(), adv=AN, tools=["show"]), deck(CHA(e(C1, "wipe", g="cat"))), "<p>May, June, July: three clicks.</p>")]})

BALL = lambda x, y, d: sh("oval", 2, x, y, d, d, "Pearl", "orange", tc="black")   # noqa: E731
M1 = lambda title="A pearl grows": only(title, BALL(3, 12, 4))   # noqa: E731
M2 = lambda title="After five years", ad=None, b=(21, 6, 11): {**only(title, BALL(*b)), **({"ad": ad} if ad else {})}   # noqa: E731
EX = lambda label, n, of, **k: chk("exact", label, "The oval {got}.", slide=n, of=of, **k)   # noqa: E731
S.lesson("move-things-with-morph", "Move Things with Morph", "Change a copy of the slide, and let PowerPoint do the movement.", [
    learn("Two slides, one movement", "<p>You do not draw a path. You show PowerPoint the start on one slide and the end on the next slide. Morph makes everything in between.</p>", terms=["Morph", "Duplicate Slide"], img="how-morph-works", box=MO),
    q("What does Morph need?", ["The same object on two slides", "Three animations", "A video", "A motion path"], "It looks for the same object on both slides. So make the second slide with Duplicate."),
    learn("Watch the pearl", "<p>Try it: open slide 2 and click <strong>Morph</strong>. Tick it and play from the slide before. Then move or resize the pearl on slide 2, and play again.</p>", deck=deck(M1(), M2(), adv=["morph"], tools=["size", "place", "duplicate", "show"], at=2), rem=True),
    q("A new star is only on slide 2, not on slide 1. What does Morph do with it?", ["It fades in", "It flies in from the left", "It is deleted", "The show stops"], "There is no star to start from. New objects fade in, and lost ones fade out.", title="Predict the result"),
    fill("Complete the steps.", ["1. [[Duplicate]] the slide.", "2. [[Change]] the copy.", "3. Morph on the [[second]] slide", "4. Pairs: names with [[!!]]"], ["first", "Delete"], "The two exclamation marks are only for objects that PowerPoint does not match by itself."),
    task("Find the mistake: Morph on the wrong slide", "<p>Morph is on slide 1, so nothing moves between the two slides.</p><ol><li>Take it away from slide 1.</li><li>Turn it on for slide <strong>2</strong>.</li></ol>", deck({**M1(), "ad": {"mo": True}}, M2(), adv=["morph"], tools=["size", "place", "show"]), [adv("Slide 1 has no Morph", slide=1, key="mo", **{"is": False}), adv("Slide 2 has Morph", slide=2, key="mo", **{"is": True})],
         [*L(1, "A pearl grows"), *L(2, "After five years"), "[Set slide 1: Morph off]", "[Set slide 2: Morph on]"], "A transition belongs to the slide that comes."),
    task("Your turn: from small to big", "<ol><li>On slide 2, make the pearl <strong>10 cm</strong> wide and high. Place: <strong>20 cm</strong> from the left, <strong>6 cm</strong> from the top.</li><li>Give slide 2 the transition <strong>Morph</strong> with a duration of <strong>3</strong> seconds.</li><li>Save as <strong>big-pearl</strong> in the <strong>Level 3</strong> folder.</li></ol>", deck(M1(), M2(b=(3, 12, 4)), adv=["morph"], tools=["exact", "size", "place", "show"], save=SAVE_IN, at=2),
         [EX("The pearl on slide 2 is 10 cm, in the right place", 2, {"kind": "oval"}, w=10, h=10, x=20, y=6), adv("Slide 2 has Morph for 3 seconds", slide=2, want={"mo": True, "md": 3}), saved("big-pearl")],
         [*L(1, "A pearl grows"), *L(2, "After five years"), "[Shape Oval 2, slide 2: 10 cm high, 10 cm wide, 20 cm from the left, 6 cm from the top]", "[Set slide 2: Morph on; Morph duration 3 s]", "[Save as big-pearl in Level 3]"], "Click the pearl, then use Size and Position.", tip=tip("older versions", "PowerPoint 2016 and older show a simple fade instead of Morph. Test your show on the computer that you will use.")),
], {"intro": "<p>Morph is a transition. It moves, resizes and recolours the same object between two slides.</p>", "steps": ["Make the first slide.", "Choose <strong>Duplicate Slide</strong>.", "Move, resize or recolour the objects on the copy.", "Choose <strong>Transitions</strong> &gt; <strong>Morph</strong> on the copy.", "Play from the first slide."], "box": MO, "img": "how-morph-works",
    "example": ("The pearl grows", "<p>Play from slide 1.</p>", deck(M1(), M2(ad={"mo": True}), adv=["morph"], tools=["show", "size", "place"]), ["Slide 1 has a small pearl.", "Slide 2 has the same pearl, but bigger.", "Morph is on slide 2."]),
    "wrong": ("Drawing a new circle on the second slide", "PowerPoint may not know that it is the same one.", "Duplicate the slide, or use names with !!"),
    "practice": [practice("Easy", "Turn it on", "<p>Give slide 2 the transition <strong>Morph</strong>.</p>", deck(M1(), M2(), adv=["morph"], tools=["show"], at=2), deck(M1(), M2(ad={"mo": True})), "<p>The pearl moves and grows.</p>"),
                 practice("Medium", "Slowly", "<p>Set the duration of Morph to <strong>4</strong> seconds.</p>", deck(M1(), M2(ad={"mo": True}), adv=["morph"], tools=["show"], at=2), deck(M1(), M2(ad={"mo": True, "md": 4})), "<p>A slow Morph looks calm.</p>")]})

BOTS = [["Year", "Robots", "Trains"], ["2024", "14", "22"], ["2025", "19", "31"], ["2026", "33", "36"]]
KEY = lambda x, d: sh("star", 2, x, 6.5, d, d, "", "orange")   # noqa: E731
TOY = [first("Clockwork Toy Museum", "Every toy has a key"), {"layout": "content", "title": "How to start a tin robot", "body": ["Turn the key ten times", "Put it on the table", "Let it walk"]}, only("The first toy bicycle", pic("bicycle", 3, 9, 8, 6, "A toy bicycle"), sh("rect", 2, 26, 9.5, 5.5, 5, "Station", "darkgreen")), only("Our toys", chart(BOTS, "Toys in the museum")), only("The golden key", KEY(3, 5)), only("It opens every box", KEY(20, 10))]
S.lesson("section-7-quiz-and-project", "Section 7 Quiz and Project", "Test yourself, then make a toy museum move.", [
    learn("What you can do now", "<p>Now you can:</p><ul><li>choose between entrance, emphasis, exit and path</li><li>start animations together or one after the other</li><li>move things along a path</li><li>dim old points</li><li>build a chart in parts</li><li>use Morph</li></ul><p>This lesson has a short quiz and a project.</p>"),
    q("Which kind of animation hides an object at the start of the slide?", ["Entrance", "Emphasis", "Exit", "Motion path"], "It must come onto the slide, so it is not there before."),
    q("What does With Previous mean?", ["Together with the one before", "After the one before", "With the next click", "Never"], "Both start at the same moment."),
    q("The red point of a motion path is the start.", False, "Green is the start. Red is the end."),
    q("How do old points turn grey?", ["After animation", "Fill Color", "Washout", "Transition"], "You find it in the Effect Options of the Animation Pane."),
    q("Where do you put the transition Morph?", ["On the second slide", "On the first slide", "On both slides", "On the title"], "A transition belongs to the slide that comes."),
    q("By Series shows one colour of the chart after the other.", True, "A series has one colour."),
    fill("Complete the words.", ["Wait first: [[Delay]]", "How long: [[Duration]]", "It leaves: [[Exit]]", "Month by month: By [[Category]]"], ["Theme", "Print"], "These words are on the cards of this section."),
    task("Project: Clockwork Toy Museum", "<p>The toys move, so the slides move too. But each movement has a reason.</p><ol><li>Slide 2: Content comes with <strong>Wipe</strong>, <strong>By Paragraph</strong> [2], and old points turn <strong>Grey</strong> [1].</li><li>Slide 3: the bicycle has the path <strong>Line Right</strong>, length <strong>14</strong> cm, duration <strong>3</strong> seconds [2]. Then the station has the emphasis <strong>Pulse</strong>, <strong>After Previous</strong> [1].</li>"
         "<li>Slide 4: the chart comes with <strong>Wipe</strong>, <strong>By Series</strong> [2].</li><li>Slide 6: give this slide the transition <strong>Morph</strong> [1] with a duration of <strong>3</strong> seconds [1].</li><li>Save as <strong>toy-museum</strong> in the <strong>Level 3</strong> folder. [1]</li></ol><p>11 marks.</p>",
         deck(*TOY, adv=["anpane", "morph"], tools=["show"], save=SAVE_IN),
         [tl("Slide 2: Wipe, By Paragraph, then Grey", 2, e(CO, "wipe", g="para", a="dim")), tl("Slide 3: the bicycle rides, then the station pulses", 3, e("Bicycle", "right", x=14, u=3), e("Rectangle 2", "pulse", "after")), tl("Slide 4: the chart comes By Series", 4, e(C1, "wipe", g="series")), adv("Slide 6: Morph", slide=6, key="mo", **{"is": True}), adv("Slide 6: 3 seconds", slide=6, key="md", **{"is": 3}), saved("toy-museum")],
         sol(TOY, "[Animation, slide 2: Add Content Wipe, By Paragraph, After animation Grey]", "[Animation, slide 3: Add Bicycle Line Right, Length 14, Duration 3]", "[Animation, slide 3: Add Rectangle 2 Pulse, After Previous]", "[Animation, slide 4: Add Chart 1 Wipe, By Series]", "[Set slide 6: Morph on; Morph duration 3 s]", "[Save as toy-museum in Level 3]"),
         "Open the slide, then the Animation Pane. For slide 6, use the button Morph.", tip=tip("play it", "At the end, play the show from the beginning and count your clicks. A wrong start is easy to hear and see."), project=True),
    learn("Now try it in PowerPoint", "<p>Do the same project in the real program.</p><ol><li>Download the practice file and open it.</li><li>Open the <strong>Animation Pane</strong> and keep it open.</li><li>Slide 3: drag the red point of the path to the station.</li><li>Slide 4: use <strong>Effect Options</strong> &gt; <strong>By Series</strong>.</li><li>Play the show with <kbd>F5</kbd>.</li></ol>", practice=True, after="<p>Compare your work with the model answer. Play it, and look at the times in its Animation Pane.</p>"),
])
if __name__ == "__main__":
    S.write()
