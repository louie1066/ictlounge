"""Builds content/powerpoint-course/section-8.json (PowerPoint Basic, Section 8 Transitions and Animations). Run: python3 scripts/make_powerpoint_section8.py
Lessons 1 and 2 are about transitions, 3 and 4 about animations, 5 is about when movement helps, and 6 is the quiz and project.
Diagrams: scripts/make_powerpoint_diagrams.py.

Checked on 24 Dec 2026 against Microsoft support: The difference between animations and transitions (a transition is for a whole slide, one for each slide; an animation is for one thing on a slide), Add, change, or
remove transitions between slides (Transitions tab, Effect Options, Preview, Apply To All, None; the transition between slides 2 and 3 is on slide 3), Set the timing and speed of a transition (Timing group > Duration),
Animate text or objects and Set the start time and speed of an animation effect (Animations tab, Start: On Click, With Previous, After Previous), Animate or make words appear one line at a time (Effect Options > By
Paragraph or All at Once; each paragraph appears on a click), Use the Animation Pane to manage effects (numbered in order), Change the order of animations (Move Earlier, Move Later), Change, remove, or turn off animation
effects (None; Slide Show > Set Up Slide Show > Show without animation), Make slides easier to read by using the Reading Order pane (grouping takes the animations away), Animations and transitions for PowerPoint web
(green, yellow and red effects; 1 or 2 styles in a presentation).
Not from a Microsoft page: movement can cause dizziness, nausea and headaches (W3C, Understanding WCAG 2.2, Animation from Interactions), sub-bullets come with their main point (Indezine), the star beside a thumbnail
(Presentation Process). "About one second or less" is our own advice. These are in the checks for Mark. The Pacific is the largest ocean (NOAA), Mercury is the closest planet to the Sun (NASA)."""
import json

from make_powerpoint_section1 import PC, SHOW, chk, deck, first, img, slide
from make_powerpoint_section2 import lines, only
from make_powerpoint_section5 import pic
from make_powerpoint_section6 import sh

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Transition": "The movement you see when one slide changes to the next.",
    "Transitions tab": "The tab with the tools for changing from slide to slide.",
    "Fade": "A calm effect. The new slide or object comes in softly.",
    "Preview": "Plays the movement once, so that you can check it.",
    "Effect Options": "Choices for a movement, such as the side it comes from.",
    "Duration": "How many seconds a movement takes.",
    "Apply To All": "Gives every slide the same transition.",
    "Animation": "Movement for one thing on a slide, such as a picture or a text box.",
    "Animations tab": "The tab with the tools for moving things on a slide.",
    "Appear": "Shows something at once, with no movement.",
    "On Click": "The animation waits until you click.",
    "By Paragraph": "Makes the points in a box appear one at a time.",
    "Animation number": "A small number beside something on the slide. It shows when its turn comes.",
    "Animation Pane": "A list of all the animations on the slide, in order.",
    "Move Earlier and Move Later": "Buttons that change the order of the animations.",
    "Distraction": "Something that takes people\u2019s attention away from your message.",
    "Show without animation": "A setting that runs the slide show with the animations turned off.",
}
REM = {
    1: ["To add a transition, click the slide, open the Transitions tab and choose one.", "The transition plays when that slide comes in.", "To take it away, choose None."],
    2: ["Keep transitions short: about one second or less.", "Use the same transition for the whole talk. Click Apply To All."],
    3: ["To add an animation, click the object, open the Animations tab and choose an effect.", "Use On Click, so that you decide when it appears."],
    4: ["To show points one at a time, choose Effect Options, then By Paragraph.", "Follow the numbers to check the order. Use Move Earlier or Move Later to change it."],
    5: ["Use movement only when it helps people follow your talk.", "Choose one calm effect, such as Appear or Fade.", "Fast or large movement can make some people feel ill."],
}

# "In PowerPoint" boxes
TRANS = {"path": "Transitions > Fade", "note": "Click the slide first. PowerPoint plays the transition as soon as you choose it. To see it again, click <strong>Preview</strong>. A small star beside the thumbnail shows that something on the slide moves."}
NONE = {"path": "Transitions > None", "note": "<strong>None</strong> is at the start of the row of transitions. It works only on the slide that is open."}
SIDES = {"path": "Transitions > Effect Options", "note": "Not every transition has options. The button is at the end of the row of transitions."}
SECONDS = {"path": "Transitions > Duration", "note": "Type the number of seconds. <strong>01.00</strong> is one second. A shorter time makes a faster transition."}
ALL = {"path": "Transitions > Apply To All", "note": "Choose the transition and its <strong>Duration</strong> first. Then click <strong>Apply To All</strong>. If you change something later, click it again."}
ANIM = {"path": "Animations > Appear", "note": "Click the object first. PowerPoint has many effects in different colours: <strong>green</strong> effects bring something in, <strong>yellow</strong> ones make it stand out and <strong>red</strong> ones take it away. For a talk you mostly need the green ones."}
START = {"path": "Animations > Start > On Click", "note": "The list has two more choices. <strong>With Previous</strong> plays at the same time as the animation before it, and <strong>After Previous</strong> plays right after it. With <strong>On Click</strong>, you are the one who decides."}
GROUP = {"path": "Animations > Effect Options", "note": "Should two objects come in together? <strong>Group them first</strong>, then animate the group. When you group objects that have animations, PowerPoint takes the animations away. Our practice slides do that too."}
PARA = {"path": "Animations > Effect Options > By Paragraph", "note": "Another choice is <strong>All at Once</strong>. Then the whole list comes with one click."}
ORDER = {"path": "Animations > Animation Pane", "note": "The pane opens on the right. Click an animation in the list, then use <strong>Move Earlier</strong> or <strong>Move Later</strong>. The numbers beside the objects show while the Animations tab is open. Your audience never sees them."}
OFF = {"path": "Slide Show > Set Up Slide Show > Show without animation", "note": "Your animations stay in the file. Take the tick away, and they play again."}
STOP = {"path": "Animations > None", "note": "Click the object first. <strong>None</strong> takes its animation away, and it is on the slide from the start."}

CALM = ["fade", "push", "wipe"]   # the transitions that are fine for a whole talk


def term(word):
    return {"word": word, "say": T[word]}


def mv(tr=None, du=None, to=None, **box):   # the movement of a slide: its transition, and an() for its boxes
    return {k: v for k, v in (("tr", tr), ("du", du), ("to", to), ("box", box)) if v}


def an(k, n=1, to=None, by=False):   # an animation: a key of PPT_ANIMS in generate.py and its turn. by: By Paragraph
    return {"k": k, "n": n, **({"to": to} if to else {}), **({"by": True} if by else {})}


def tr(label, fail, **kw):   # a check of the transition of one slide (slide=) or of all of them
    return chk("transition", label, fail, **kw)


def mo(n, of, label, fail, **kw):   # a check of the animation of a box or an object on slide n
    return chk("animation", label, fail, slide=n, of=of, **kw)


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    COAST = [first("Our Trip to the Coast", "By Class 7"), slide("What we saw", "Fishing boats", "A lighthouse", "Two seals"), slide("What we ate", "Fish pie", "Lemon ice cream")]
    LOST = [slide("Which animal is it?", "It is awake at night", "It can turn its head very far"), slide("Think about it", "It has wings", "It has big eyes"), slide("The answer", "It is an owl")]
    TOWN = [first("Our Town", "A short tour"), slide("The market", "Fresh bread", "Open on Saturday"), slide("The old bridge", "Made of stone", "Only for walking")]
    out.append({
        "id": "add-a-transition", "title": "What a Transition Is",
        "summary": "See how one slide can change softly to the next, and add a transition to a slide.",
        "steps": [
            {"type": "learn", "title": "From one slide to the next",
             "html": "<p>Until now, a new slide was suddenly there. It can also come in with a short movement.</p><!--term-->"
                     "<p>Try it: click <strong>From Beginning</strong> and look closely when you go to slide 2 and to slide 3. One of them comes in softly.</p>",
             "terms": [term("Transition")], "deck": deck(COAST[0], {**COAST[1], "mov": mv("fade", 1)}, COAST[2], tools=["show"]),
             "after": "<p>Slide 2 has a transition. Slide 3 does not have one, so it is there at once. Look at the small slides: the star beside slide 2 tells you that something moves there.</p>",
             "cheat": [{"code": "Transition", "say": "Movement between two slides"}]},
            {"type": "quiz", "ask": "What moves in a transition?",
             "options": ["The whole slide", "Only the title", "Only a picture", "The mouse pointer"],
             "answer": 0, "explain": "A transition is the change from one slide to the next, so the whole slide comes in."},
            {"type": "learn", "title": "Add a transition",
             "html": "<p>You choose a transition for the slide that is open.</p><!--term--><!--term--><!--term-->"
                     "<p>Try it: slide 2 is open. Click <strong>Transition</strong> and choose <strong>Fade</strong>. Then click <strong>Preview</strong> to see it again. Try <strong>Push</strong> and <strong>Wipe</strong> too.</p>",
             "terms": [term("Transitions tab"), term("Fade"), term("Preview")], "deck": deck(*COAST, at=2, tools=["trans", "show"]),
             "after": "<p>Each slide can have only one transition. When you choose a new one, it takes the place of the old one.</p>",
             "powerpoint": TRANS, "cheat": [{"code": "Transitions > Fade", "say": "The slide comes in softly"}, {"code": "Transitions > Preview", "say": "Plays it once"}]},
            {"type": "learn", "title": "Which slide do I click?",
             "html": "<p>A transition belongs to the slide that <strong>comes in</strong>, not to the one that goes away.</p>"
                     "<p>So for a movement between slide 1 and slide 2, click <strong>slide 2</strong>.</p>",
             "image": img("which-slide-has-the-transition"),
             "after": "<p>Do you want to take a transition away? Click the slide that comes in and choose <strong>None</strong>.</p>",
             "powerpoint": NONE, "cheat": [{"code": "Transitions > None", "say": "Takes the transition away"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You click the slide Snow and choose Push. When do you see the Push?",
             "deck": deck(only("Rain"), only("Snow"), only("Sun")), "options": ["When Snow comes in", "When Sun comes in", "When Rain comes in", "When the show ends"],
             "answer": 0, "explain": "The transition is on Snow, so it plays when Snow comes in after Rain."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["1. Click the [[slide]].", "2. Open the [[Transitions]] tab.", "3. Choose [[Fade]]."],
             "extra": ["Insert", "picture"],
             "explain": "The transition plays when that slide comes in."},
            {"type": "code", "title": "Find the mistake: on the wrong slide",
             "html": "<p>This is a guessing game. <strong>The answer</strong> on slide 3 should come in with <strong>Wipe</strong>. But somebody put the Wipe on slide 2.</p>"
                     "<ul><li>Take the transition away from slide 2.</li><li>Give slide 3 the transition <strong>Wipe</strong>.</li></ul>",
             "deck": deck(LOST[0], {**LOST[1], "mov": mv("wipe", 1)}, LOST[2], tools=["trans", "show"]),
             "hint": "Click the small slide 2. Click Transition and choose None. Then click the small slide 3, click Transition and choose Wipe.",
             "checks": [tr("Slide 2 has no transition", "{got}. Click slide 2 and choose None.", slide=2, none=True), tr("Slide 3 has the transition Wipe", "{got}. Click slide 3 and choose Wipe.", slide=3, is_=["wipe"])],
             "solution": lines(LOST, "[Transition of slide 2: None]", "[Transition of slide 3: Wipe, 1 second]")},
            {"type": "code", "title": "Your turn: a calm start",
             "html": "<p>The slides of this short tour are ready. Now add some movement, but keep it calm.</p>"
                     "<ol><li>Give slide 2 the transition <strong>Fade</strong>.</li><li>Slide 3 has the transition Checkerboard. Look at it with <strong>Preview</strong>. It is too busy, so choose <strong>None</strong>.</li><li>Run the slide show from slide 1 to the last slide.</li></ol>",
             "deck": deck(TOWN[0], TOWN[1], {**TOWN[2], "mov": mv("checker", 2.5)}, tools=["trans", "show"]),
             "hint": "Click the small slide 2, click Transition, then Fade. Click the small slide 3, click Transition, then None. Last, click From Beginning and go on to the end.",
             "checks": [tr("Slide 2 has the transition Fade", "{got}. Click slide 2 and choose Fade.", slide=2, is_=["fade"]), tr("Slide 3 has no transition", "{got}. Click slide 3 and choose None.", slide=3, none=True), SHOW],
             "solution": lines(TOWN, "[Transition of slide 2: Fade, 0.7 seconds]", "[Transition of slide 3: None]", "[Run the slide show from slide 1]")},
        ]})

    # ---------- Lesson 2 ----------
    PLANTS = [first("Grow Your Own Herbs", "By Omar"), slide("What you need", "A pot", "Some soil", "Seeds"), slide("What to do", "Put the pot in the sun", "Water it a little"), slide("What you get", "Fresh mint", "Fresh basil")]
    SKATE = [first("Learn to Skate", "By Ines"), slide("Stay safe", "Wear a helmet", "Wear knee pads"), slide("First steps", "Bend your knees", "Look ahead"), slide("Have fun", "Go with a friend", "Take a break")]
    BAND = [first("Our School Band", "Come and join us"), slide("When we play", "Tuesday after school"), slide("What you can play", "Drums", "Guitar", "Trumpet")]
    out.append({
        "id": "speed-and-apply-to-all", "title": "Speed, and Apply To All",
        "summary": "Change how fast a transition is and where it comes from, then give every slide the same one.",
        "steps": [
            {"type": "learn", "title": "Where does it come from?",
             "html": "<p>With <strong>Push</strong>, the new slide pushes the old one away. With <strong>Wipe</strong>, it covers the old one bit by bit. Both can start from different sides.</p><!--term-->"
                     "<p>Try it: slide 2 has a Push. Click <strong>Effect Options</strong> and choose <strong>From Right</strong>. Then try the other sides.</p>",
             "terms": [term("Effect Options")], "deck": deck(PLANTS[0], {**PLANTS[1], "mov": mv("push", 1, "bottom")}, PLANTS[2], at=2, tools=["trans", "topt"]),
             "after": "<p>From Right feels like turning a page. Fade has no sides, so it has no options here.</p>",
             "powerpoint": SIDES, "cheat": [{"code": "Effect Options", "say": "The side it comes from"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "Slide 2 has the transition Push, From Left. What happens to slide 1?",
             "options": ["It is pushed out to the right", "It is pushed out to the left", "It stays behind slide 2", "It gets smaller"],
             "answer": 0, "explain": "Slide 2 comes in from the left and pushes slide 1 out on the other side."},
            {"type": "learn", "title": "How long does it take?",
             "html": "<p>While a slide is moving, your audience waits.</p><!--term-->"
                     "<p>Try it: the transition of slide 2 takes <strong>5</strong> seconds. Click <strong>Preview</strong> and count. Then type <strong>1</strong> in the <strong>Duration</strong> box, press <kbd>Enter</kbd>, and look again.</p>",
             "terms": [term("Duration")], "image": img("short-and-long-duration"), "deck": deck(PLANTS[0], {**PLANTS[1], "mov": mv("fade", 5)}, PLANTS[2], at=2, tools=["trans", "tdur"]),
             "after": "<p>Five seconds feels very long. In a talk with ten slides, people would wait for almost a minute.</p>",
             "powerpoint": SECONDS, "cheat": [{"code": "Duration", "say": "Seconds. About 1 or less is good"}]},
            {"type": "learn", "title": "The same for every slide",
             "html": "<p>A new movement on every slide makes people think about the movement, not about your words.</p><!--term-->"
                     "<p>Try it: slide 1 is open, and it has the transition Fade. Click <strong>Apply To All</strong>. Then run the slide show.</p>",
             "terms": [term("Apply To All")], "image": img("apply-to-all-slides"),
             "deck": deck({**PLANTS[0], "mov": mv("fade", 0.7)}, {**PLANTS[1], "mov": mv("push", 1, "left")}, PLANTS[2], {**PLANTS[3], "mov": mv("wipe", 2)}, tools=["transitions", "show"]),
             "after": "<p>Now every slide has a star, and all of them come in with the same Fade. The Duration went to every slide too.</p>",
             "powerpoint": ALL, "cheat": [{"code": "Apply To All", "say": "The same transition on every slide"}], "remember": REM[2]},
            {"type": "quiz", "ask": "Your talk has 12 slides. You want Fade on all of them. What is the fastest way?",
             "options": ["Choose Fade on one slide, then Apply To All", "Choose Fade on each slide, one by one", "Make a new presentation", "Copy the slide with Fade 12 times"],
             "answer": 0, "explain": "Apply To All copies the transition of the open slide to every other slide with one click."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Seconds: the [[Duration]] box.", "From Left: [[Effect Options]].", "Every slide: [[Apply To All]]."],
             "extra": ["Slide Sorter", "Themes"],
             "explain": "Set the side and the seconds first. Then click Apply To All."},
            {"type": "code", "title": "Find the mistake: a surprise on every slide",
             "html": "<p>Each slide of this talk comes in with a different movement. People start to wait for the next surprise.</p>"
                     "<ul><li>Give <strong>every slide</strong> the same calm transition: Fade, Push or Wipe.</li></ul>",
             "deck": deck({**SKATE[0], "mov": mv("wipe", 1)}, {**SKATE[1], "mov": mv("checker", 2.5)}, {**SKATE[2], "mov": mv("push", 1, "top")}, {**SKATE[3], "mov": mv("fade", 0.7)}, tools=["transitions", "show"]),
             "hint": "Click any slide and choose Fade. Then click Apply To All.",
             "checks": [tr("Every slide has a transition, and it is the same one", "{got}. Choose one transition, then click Apply To All.", same=True), tr("It is Fade, Push or Wipe", "{got}. Choose Fade, Push or Wipe, then click Apply To All.", is_=CALM)],
             "solution": lines(SKATE, "[Transition of all slides: Fade, 0.7 seconds]")},
            {"type": "code", "title": "Your turn: faster, please",
             "html": "<p>The band wants a lively talk, but every transition takes 4 seconds.</p><ol><li>Give all the slides the transition <strong>Push</strong>.</li><li>Make it come <strong>From Right</strong>.</li><li>Make it take <strong>1 second</strong> or less on every slide.</li></ol>",
             "deck": deck(*[{**s, "mov": mv("fade", 4)} for s in BAND], tools=["transitions", "show"]),
             "hint": "Choose Push. Open Effect Options and choose From Right. Look at the Duration box and type 1 if the number is bigger. Click Apply To All last.",
             "checks": [tr("Every slide has the transition Push", "{got}. Choose Push, then click Apply To All.", is_=["push"]), tr("Every Push comes from the right", "{got}. Use Effect Options, then click Apply To All.", to="right"), tr("Every transition takes 1 second or less", "{got}. Type 1 in the Duration box, then click Apply To All.", max=1)],
             "solution": lines(BAND, "[Transition of all slides: Push, 1 second, From Right]")},
        ]})

    # ---------- Lesson 3 ----------
    PIANO = only("What has keys but opens no doors?", pics=[sh("text", 11, 9, 12, text="Answer: a piano", ts=32, b=True)])
    TOWEL = only("What gets wetter while it dries?", pics=[sh("text", 11, 9, 12, text="Answer: a towel", ts=32, b=True)])
    WHO = slide("Who am I?", "I live near water", "I can jump a long way", pics=[pic("frog", x=20, y=6, w=10, alt="A green frog"), sh("text", 3, 13.5, 14, text="I am a frog!", ts=32, b=True)])
    out.append({
        "id": "make-something-appear-on-a-click", "title": "Make Something Appear on a Click",
        "summary": "Hide an answer until you click, and choose how it comes in.",
        "steps": [
            {"type": "learn", "title": "One thing moves, the slide stays",
             "html": "<p>A transition brings in a whole slide. You can also bring in one thing on a slide that is there already.</p><!--term-->"
                     "<p>Try it: click <strong>From Beginning</strong> and read the question. Do you know the answer? Click once more.</p>",
             "terms": [term("Animation")], "image": img("transition-or-animation"),
             "deck": deck({**PIANO, "pics": [{**PIANO["pics"][0], "an": an("fade")}]}, tools=["show"]),
             "after": "<p>The question was there at once. The answer came after your click.</p>",
             "cheat": [{"code": "Animation", "say": "Movement for one thing on a slide"}]},
            {"type": "quiz", "ask": "Which one is an animation?",
             "options": ["A picture comes in on a click", "Slide 4 pushes slide 3 away", "Every slide has the same theme", "The slide show starts with F5"],
             "answer": 0, "explain": "Only the picture moves, and the slide stays. When a whole slide comes in, it is a transition."},
            {"type": "learn", "title": "Make the answer wait",
             "html": "<p>First you click the thing that should wait. Then you choose an effect for it.</p><!--term--><!--term--><!--term-->"
                     "<p>Try it:</p><ol><li>Click the text box with the answer.</li><li>Click <strong>Animation</strong> and choose <strong>Appear</strong>.</li><li>Run the slide show. The answer waits for your click.</li></ol>",
             "terms": [term("Animations tab"), term("Appear"), term("On Click")], "image": img("the-answer-waits-for-a-click"), "deck": deck(TOWEL, tools=["anim", "show"]),
             "after": "<p>While you work, you still see the answer. The small number <strong>1</strong> tells you that it comes with the first click. Your audience does not see the number.</p>",
             "powerpoint": ANIM, "cheat": [{"code": "Animations > Appear", "say": "It is there at once, on a click"}, {"code": "Start: On Click", "say": "It waits for you"}]},
            {"type": "learn", "title": "Fade and Fly In",
             "html": "<p><strong>Fade</strong> brings an object in softly. With <strong>Fly In</strong>, it moves in from outside the slide.</p>"
                     "<p>Try it: click the frog and choose <strong>Fly In</strong>. Open <strong>Effect Options</strong> and choose another side. Then change it to <strong>Fade</strong>. Which one do you like better in a talk?</p>",
             "deck": deck(WHO, tools=["anim", "aopt", "show"]),
             "after": "<p>Fly In crosses the whole slide, so people look at the movement. Fade is a calm choice.</p>",
             "powerpoint": GROUP, "cheat": [{"code": "Animations > Fade", "say": "It comes in softly"}, {"code": "Animations > None", "say": "Takes the animation away"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "Only the answer has an animation, and it starts On Click. This slide comes on the screen. What do people see first?",
             "deck": deck(PIANO), "options": ["Only the question", "Only the answer", "The question and the answer", "An empty slide"],
             "answer": 0, "explain": "The title has no animation, so it is there from the start. The answer waits for a click."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["1. Click the [[object]].", "2. Open the [[Animations]] tab.", "3. Choose [[Appear]]."],
             "extra": ["Transitions", "Notes"],
             "explain": "The usual start is On Click, so it waits for you."},
            {"type": "code", "title": "Find the mistake: the answer is too early",
             "html": "<p>This riddle is no fun, because the answer is there before anybody can think.</p>"
                     "<ul><li>Make the <strong>answer</strong> wait for a click. Use Appear or Fade.</li><li>The <strong>title</strong> must stay there from the start, without an animation.</li></ul>",
             "deck": deck({**only("What has a neck but no head?", pics=[sh("text", 11, 9, 12, text="Answer: a bottle", ts=32, b=True)]), "mov": mv(title=an("bounce"))}, tools=["anim", "show"]),
             "hint": "Click the title, click Animation and choose None. Then click the text box with the answer, click Animation and choose Appear.",
             "checks": [mo(1, "title", "The title has no animation", "The title {got}. Click it and choose None.", none=True), mo(1, {"kind": "text"}, "The answer waits for a click, with Appear or Fade", "The answer {got}. Click it and choose Appear or Fade.", is_=["appear", "fade"])],
             "solution": lines([only("What has a neck but no head?")], "[Animate title, slide 1: None]", "[Animate Text Box 1, slide 1: Appear]")},
            {"type": "code", "title": "Your turn: who am I?",
             "html": "<p>Read the clues. The class should guess the animal first, and then see it.</p><ol><li>Make the <strong>picture</strong> of the owl come in with <strong>Fade</strong>.</li><li>Make the text box <strong>I am an owl!</strong> come in with <strong>Appear</strong>.</li><li>Run the slide show from slide 1 to the end.</li></ol>",
             "deck": deck(slide("Who am I?", "I am awake at night", "I fly very quietly", pics=[pic("owl", x=20, y=6, w=11, alt="A brown owl on a branch"), sh("text", 3, 13.5, 14, text="I am an owl!", ts=32, b=True)]), tools=["anim", "show"]),
             "hint": "Click the owl, click Animation and choose Fade. Click the text box, click Animation and choose Appear. Then click From Beginning. You need two clicks to see everything.",
             "checks": [mo(1, {"pic": "owl"}, "The owl comes in with Fade", "The owl {got}. Click it and choose Fade.", is_=["fade"]), mo(1, {"kind": "text"}, "The text box comes in with Appear", "The text box {got}. Click it and choose Appear.", is_=["appear"]), mo(1, "body", "The clues are there from the start", "The box with the clues {got}. Click it and choose None.", none=True), SHOW],
             "solution": lines([slide("Who am I?", "I am awake at night", "I fly very quietly")], "[Animate Owl, slide 1: Fade]", "[Animate Text Box 1, slide 1: Appear]", "[Run the slide show from slide 1]")},
        ]})

    # ---------- Lesson 4 ----------
    PACK = slide("What to pack", "Tent", "Torch", "Warm socks")
    SUBS = slide("Two ways to help", "Bring something", {"t": "Old towels", "f": "lv:1"}, {"t": "Pet food", "f": "lv:1"}, "Give some time", {"t": "Walk a dog", "f": "lv:1"})
    step3 = lambda a, b, c, ns, k="appear": [sh("rect", 2.33 + i * 10.2, 8, 8.8, 4, text=w, ts=28, b=True, **({"an": an(k, n)} if n else {})) for i, (w, n) in enumerate(zip((a, b, c), ns))]
    TEA = slide("Paint a birdhouse", "Clean the wood", "Paint it", "Let it dry", pics=[pic("tree", x=22, y=6, w=8, alt="A green tree")])
    out.append({
        "id": "one-point-at-a-time", "title": "One Point at a Time, in the Right Order",
        "summary": "Bring in a list one point at a time, read the animation numbers, and change the order.",
        "steps": [
            {"type": "learn", "title": "Point by point",
             "html": "<p>When a whole list is on the slide, people read ahead. They do not listen to you any more. You can bring in one point, talk about it, and then bring in the next one.</p><!--term-->"
                     "<p>Try it: the list has the animation Appear, but it all comes at once. Click the list, open <strong>Effect Options</strong> and choose <strong>By Paragraph</strong>. Then run the slide show.</p>",
             "terms": [term("By Paragraph")], "image": img("one-point-for-each-click"), "deck": deck({**PACK, "mov": mv(body=an("appear"))}, tools=["anim", "aopt", "show"]),
             "after": "<p>Before, one click brought all three points. Now each point waits for its own click.</p>",
             "powerpoint": PARA, "cheat": [{"code": "By Paragraph", "say": "One point for each click"}, {"code": "All at Once", "say": "The whole list with one click"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "This list has the animation Appear, By Paragraph. How many clicks do you need to see all of it?",
             "deck": deck(slide("Our week", "Monday: swimming", "Tuesday: music", "Thursday: football", "Friday: film club")), "options": ["4", "1", "2", "5"],
             "answer": 0, "explain": "There are four points, and each one waits for its own click. The title is there already."},
            {"type": "learn", "title": "Read the numbers",
             "html": "<p>The numbers on the slide tell you what comes with each click.</p><!--term-->"
                     "<p>Try it: look at the numbers. How many clicks do you need? Run the slide show and count.</p>",
             "terms": [term("Animation number")], "deck": deck({**SUBS, "mov": mv(body=an("fade", by=True))}, tools=["anim", "aopt", "show"]),
             "after": "<p>Two clicks. A sub-bullet comes together with its main point, so it has no number of its own.</p>",
             "cheat": [{"code": "Number 1", "say": "Comes with the first click"}]},
            {"type": "learn", "title": "Change the order",
             "html": "<p>PowerPoint gives the numbers in the order in which <strong>you</strong> add the animations. That is not always the right order.</p><!--term--><!--term-->"
                     "<p>Try it: here step 3 comes first. Open the <strong>Animation Pane</strong>. Use the arrows to move <strong>3. Rinse</strong> to the end of the list. Then check the numbers.</p>",
             "terms": [term("Animation Pane"), term("Move Earlier and Move Later")], "image": img("animation-numbers-show-the-order"),
             "deck": deck(only("How to wash your hands", pics=step3("1. Wet", "2. Soap", "3. Rinse", (2, 3, 1))), tools=["animations", "show"]),
             "after": "<p>The boxes did not move on the slide. Only their turns changed: 1, 2, 3.</p>",
             "powerpoint": ORDER, "cheat": [{"code": "Animation Pane", "say": "The list of animations"}, {"code": "Move Earlier", "say": "It comes before the one in front of it"}, {"code": "Move Later", "say": "It comes after the next one"}], "remember": REM[4]},
            {"type": "quiz", "ask": "A picture has the number 3. When does it appear?",
             "options": ["With the third click on that slide", "On the third slide of the show", "Three seconds after the slide opens", "After the third picture in the file"],
             "answer": 0, "explain": "The numbers count the clicks on one slide. Clicks 1 and 2 bring something else first."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["One at a time: [[By Paragraph]].", "All the animations: the [[pane]].", "Its turn: the [[number]]."],
             "extra": ["footer", "Apply To All"],
             "explain": "Run the slide show at the end, to be sure that everything comes when you want it."},
            {"type": "code", "title": "Find the mistake: the end comes first",
             "html": "<p>In the slide show, <strong>3. Eat it</strong> comes first, and then <strong>1. Cut the bread</strong>. Look at the numbers.</p>"
                     "<ul><li>Change the order, so that the steps come as 1, 2, 3.</li><li>Every step must still wait for a click.</li></ul>",
             "deck": deck(only("Make a sandwich", pics=step3("1. Cut the bread", "2. Add cheese", "3. Eat it", (2, 3, 1))), tools=["animations", "show"]),
             "hint": "Open the Animation Pane. Find 3. Eat it in the list, and click its down arrow (Move Later) two times.",
             "checks": [chk("reveal", "The steps come in the order 1, 2, 3", "{got}. Use Move Earlier or Move Later until the numbers on the boxes are 1, 2 and 3.", slide=1, order=[{"words": "1. Cut the bread"}, {"words": "2. Add cheese"}, {"words": "3. Eat it"}], all=True)],
             "solution": lines([only("Make a sandwich")], "[Move Later Rectangle 3, slide 1]", "[Move Later Rectangle 3, slide 1]")},
            {"type": "code", "title": "Your turn: step by step",
             "html": "<p>Show how to paint a birdhouse, one step at a time.</p><ol><li>Make the three points come <strong>one at a time</strong>, with Appear or Fade.</li><li>Make the picture of the <strong>tree</strong> come in <strong>last</strong>, with Appear or Fade.</li><li>Run the slide show from slide 1 to the end.</li></ol>",
             "deck": deck(TEA, tools=["animations", "show"]),
             "hint": "Click the list, click Animation and choose Fade. Look at the numbers: 1, 2 and 3 should be beside the three points. Then click the tree and choose Fade. It gets number 4.",
             "checks": [mo(1, "body", "The three points come one at a time, with Appear or Fade", "The list {got}. Click it, choose Appear or Fade, then use Effect Options and By Paragraph.", is_=["appear", "fade"], by=True),
                        mo(1, {"pic": "tree"}, "The tree has Appear or Fade", "The tree {got}. Click it and choose Appear or Fade.", is_=["appear", "fade"]),
                        chk("reveal", "The tree comes after the points", "{got}. Click the tree and use Move Later.", slide=1, order=["body", {"pic": "tree"}], all=True), SHOW],
             "solution": lines([slide("Paint a birdhouse", "Clean the wood", "Paint it", "Let it dry")], "[Animate text, slide 1: Fade, By Paragraph]", "[Animate Tree, slide 1: Fade]", "[Run the slide show from slide 1]")},
        ]})

    # ---------- Lesson 5 ----------
    BAKE = slide("Our bake sale", "Cakes", "Bread", "Tea", pics=[pic("sun", x=22, y=6.5, w=8, alt="A yellow sun")])
    KITE = slide("Fly a kite", "Find an open field", "Stand with your back to the wind", "Let the string out slowly", pics=[pic("kite", x=24, y=5.5, w=7, alt="A colourful kite")])
    BEES = [first("Why Bees Matter", "By Noah"), slide("What bees do", "They visit flowers", "They carry pollen", pics=[pic("flower", x=23, y=6, w=8, alt="A red flower")]), only("What can you plant for them?", pics=[sh("text", 9, 9, 16, text="Answer: lavender", ts=32, b=True)])]
    out.append({
        "id": "when-movement-helps", "title": "When Movement Helps, and When It Gets in the Way",
        "summary": "Decide what needs movement and what does not, and calm down a busy slide.",
        "steps": [
            {"type": "learn", "title": "Where do people look?",
             "html": "<p>People always look at the thing that moves. That is useful when it is the thing you are talking about. When everything moves, nobody listens.</p><!--term-->"
                     "<p>Try it: run the slide show. Then ask yourself: what was this slide about?</p>",
             "terms": [term("Distraction")], "image": img("busy-slide-and-calm-slide"),
             "deck": deck({**BAKE, "mov": mv(title=an("bounce", 1), body=an("fly", 2, "left", by=True)), "pics": [{**BAKE["pics"][0], "an": an("bounce", 3)}]}, tools=["show"]),
             "after": "<p>You had to click five times, and every click brought a new movement. The slide says only three things: cakes, bread and tea.</p>",
             "cheat": [{"code": "Distraction", "say": "It takes attention away"}]},
            {"type": "quiz", "ask": "Which is a good reason for an animation?",
             "options": ["People should see one step at a time", "The slide looks empty", "You found a new effect", "The other slides have one too"],
             "answer": 0, "explain": "Then the movement helps people follow you. The other reasons do not help your audience."},
            {"type": "learn", "title": "Does it need movement?",
             "html": "<p>Before you add an animation, ask one question: should people see this <strong>later</strong> than the rest of the slide?</p>"
                     "<ul><li><strong>No:</strong> leave it alone. It is there from the start.</li><li><strong>Yes:</strong> use one calm effect, and use the same one in the whole talk.</li></ul>",
             "image": img("does-it-need-movement"), "powerpoint": STOP, "cheat": [{"code": "Appear or Fade", "say": "For answers, steps and points"}]},
            {"type": "learn", "title": "Think of everyone who watches",
             "html": "<p>Fast or large movement can make some people feel dizzy or sick, or give them a headache. On a big screen it feels even stronger.</p><!--term-->"
                     "<p>So Appear and Fade are safe choices. If you get a presentation with a lot of animations from somebody else, you can turn them all off for the show.</p>",
             "terms": [term("Show without animation")],
             "after": "<p>Many computers and phones have a setting for less movement. If you use it, the slides in this course do not move, and words tell you what would move.</p>",
             "powerpoint": OFF, "cheat": [{"code": "Show without animation", "say": "Turns the animations off for the show"}], "remember": REM[5]},
            {"type": "quiz", "ask": "An animation with a lot of movement can make some people feel ill.", "options": ["True", "False"], "answer": 0,
             "explain": "True. Large or fast movement on a screen makes some people dizzy. A calm effect is kinder to everyone."},
            {"type": "quiz", "title": "What does it need?", "ask": "A slide has a title and one big photo. You talk about the photo from the start. Which animation do you give it?",
             "options": ["None", "Fly In", "Bounce", "Fade on the title and the photo"],
             "answer": 0, "explain": "People should see the photo at once, so there is no reason to make it wait."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["People look at what [[moves]].", "See it later? Use [[Appear]].", "See it now? Use [[None]]."],
             "extra": ["Bounce", "sleeps"],
             "explain": "Movement is a tool for you. It is not a decoration."},
            {"type": "code", "title": "Find the mistake: everything bounces",
             "html": "<p>The title, the points and the kite all bounce. Make this slide calm.</p><ul><li>Take the animation away from the <strong>title</strong> and from the <strong>kite</strong>.</li><li>Let the points come one at a time, with <strong>Appear</strong> or <strong>Fade</strong>.</li></ul>",
             "deck": deck({**KITE, "mov": mv(title=an("bounce", 1), body=an("bounce", 2, by=True)), "pics": [{**KITE["pics"][0], "an": an("bounce", 3)}]}, tools=["animations", "show"]),
             "hint": "Click the title, click Animation and choose None. Do the same with the kite. Then click the points and choose Appear.",
             "checks": [mo(1, "title", "The title has no animation", "The title {got}. Click it and choose None.", none=True), mo(1, {"pic": "kite"}, "The kite has no animation", "The kite {got}. Click it and choose None.", none=True),
                        mo(1, "body", "The points come one at a time, with Appear or Fade", "The list {got}. Click it and choose Appear or Fade. By Paragraph is under Effect Options.", is_=["appear", "fade"], by=True)],
             "solution": lines([slide("Fly a kite", "Find an open field", "Stand with your back to the wind", "Let the string out slowly")], "[Animate title, slide 1: None]", "[Animate Kite, slide 1: None]", "[Animate text, slide 1: Appear]")},
            {"type": "code", "title": "Your turn: calm down a whole talk",
             "html": "<p>Noah used every effect that he could find. Decide what needs movement.</p><ol><li>Give every slide the same transition: <strong>Fade</strong>, 1 second or less.</li><li>Slide 2: people should see the <strong>flower</strong> from the start.</li>"
                     "<li>Slide 3: the <strong>answer</strong> must wait for a click, with Appear or Fade. The title must not wait.</li><li>Run the slide show from slide 1 to the last slide.</li></ol>",
             "deck": deck({**BEES[0], "mov": mv("checker", 3)}, {**BEES[1], "mov": mv("push", 2, "top"), "pics": [{**BEES[1]["pics"][0], "an": an("fly", 1, "right")}]}, {**BEES[2], "mov": mv("wipe", 4, title=an("fly", 2, "top")), "pics": [{**BEES[2]["pics"][0], "an": an("bounce", 1)}]}, tools=["transitions", "animations", "show"]),
             "hint": "Choose Fade, look at the Duration, and click Apply To All. Slide 2: click the flower and choose None. Slide 3: click the title and choose None. Then click the answer and choose Appear.",
             "checks": [tr("Every slide has the transition Fade", "{got}. Choose Fade, then click Apply To All.", is_=["fade"]), tr("Every transition takes 1 second or less", "{got}. Change the Duration, then click Apply To All.", max=1),
                        mo(2, {"pic": "flower"}, "Slide 2: the flower has no animation", "The flower {got}. Click it and choose None.", none=True), mo(3, "title", "Slide 3: the title has no animation", "The title of slide 3 {got}. Click it and choose None.", none=True),
                        mo(3, {"kind": "text"}, "Slide 3: the answer waits for a click, with Appear or Fade", "The answer {got}. Click it and choose Appear or Fade.", is_=["appear", "fade"]), SHOW],
             "solution": lines([BEES[0], slide("What bees do", "They visit flowers", "They carry pollen"), only("What can you plant for them?")], "[Transition of all slides: Fade, 0.7 seconds]", "[Animate Flower, slide 2: None]", "[Animate title, slide 3: None]", "[Animate Text Box 1, slide 3: Appear]", "[Run the slide show from slide 1]")},
        ]})

    # ---------- Lesson 6 ----------
    ANSWER = lambda words, **kw: sh("text", 3, 13.5, 24, text="Answer: " + words, ts=32, b=True, **kw)
    QUIZ = [first("Two-Minute Quiz", "Are you ready?"), slide("Which ocean is the largest?", "Atlantic Ocean", "Indian Ocean", "Pacific Ocean", pics=[ANSWER("the Pacific Ocean")]),
            slide("Which planet is closest to the Sun?", "Venus", "Mercury", "Mars", pics=[ANSWER("Mercury", an=an("fade", 1))]), slide("How to run a quiz", "Read the question aloud", "Give people time to think", "Click to show the answer")]
    BUSY = [{**QUIZ[0], "mov": mv("wipe", 1)}, {**QUIZ[1], "mov": mv("checker", 2.5)}, {**QUIZ[2], "mov": mv("push", 5, "left", body=an("fade", 2))}, {**QUIZ[3], "mov": mv("fade", 0.7, body=an("fade", 1))}]
    CALM_FX = ["appear", "fade"]
    out.append({
        "id": "section-8-quiz-and-project", "title": "Section 8 Quiz and Project",
        "summary": "Check what you know, then repair a mini quiz show so that every answer waits for your click, here and in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first five lessons of this section. Now you can:</p><ul><li>add a transition to a slide, and take it away</li><li>change its side and its speed, and give it to every slide</li><li>make a picture or a text box wait for your click</li>"
                     "<li>show a list one point at a time</li><li>read the numbers and change the order</li><li>decide when movement helps</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "You want slide 5 to come in with Fade. Which slide do you click first?",
             "options": ["Slide 5", "Slide 4", "Slide 6", "Slide 1"],
             "answer": 0, "explain": "The transition belongs to the slide that comes in."},
            {"type": "quiz", "ask": "An animation can move one picture while the rest of the slide stays still.", "options": ["True", "False"], "answer": 0,
             "explain": "True. A transition is for the whole slide. An animation is for one thing on it."},
            {"type": "quiz", "ask": "A transition takes 6 seconds. Which box do you use to make it faster?",
             "options": ["Duration", "Effect Options", "Font Size", "Animation Pane"],
             "answer": 0, "explain": "Type a smaller number of seconds in the Duration box, such as 1."},
            {"type": "quiz", "ask": "Which choice brings in the points of a list one by one?",
             "options": ["By Paragraph", "All at Once", "Apply To All", "Send to Back"],
             "answer": 0, "explain": "You find it on the Animations tab, under Effect Options."},
            {"type": "quiz", "ask": "The answer has number 1 and the question has number 2. What is wrong?",
             "options": ["The answer comes before the question", "The answer comes too late", "The numbers must be the same", "Nothing is wrong"],
             "answer": 0, "explain": "Number 1 comes first. Use Move Later on the answer, or let the question be there from the start."},
            {"type": "quiz", "ask": "A different transition on every slide helps people to follow your talk.", "options": ["True", "False"], "answer": 1,
             "explain": "False. People start to watch the movements. Use one calm transition for the whole talk."},
            {"type": "quiz", "ask": "Which of these needs an animation?",
             "options": ["The answer to a riddle", "The title of the slide", "A photo that you talk about first", "The background"],
             "answer": 0, "explain": "People should think first and see the answer later. The other things can be there from the start."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["The whole slide: a [[transition]].", "One thing on it: an [[animation]].", "It waits for you: [[On Click]]."],
             "extra": ["theme", "By letter"],
             "explain": "With these three ideas you can plan the movement of a whole talk."},
            {"type": "code", "project": True, "title": "Project: Reveal the answer",
             "html": "<p>This is a mini quiz show for your class. The words are ready, but the movement is a mess. Run it once and see what goes wrong. Then repair it.</p>"
                     "<ol><li><strong>All slides:</strong> give them the same calm transition (Fade, Push or Wipe), 1 second or less.</li>"
                     "<li><strong>Slide 2:</strong> the answer is there too early. Make it wait for a click.</li>"
                     "<li><strong>Slide 3:</strong> the answer comes before the three choices. Put it after them.</li>"
                     "<li><strong>Slide 4:</strong> make the points come <strong>one at a time</strong>.</li>"
                     "<li>Use only <strong>Appear</strong> and <strong>Fade</strong> for the answers and the points. The titles must be there from the start.</li><li>Run the slide show from slide 1 to the last slide.</li></ol>",
             "deck": deck(*BUSY, tools=["transitions", "animations", "show"]),
             "hint": "Choose Fade on any slide, check the Duration, and click Apply To All. Slide 2: click the text box with the answer and choose Appear. Slide 3: click the answer and use Move Later. Slide 4: click the list, open Effect Options and choose By Paragraph. Do the slide show last.",
             "checks": [tr("Every slide has the same calm transition: Fade, Push or Wipe", "{got}. Choose one transition, then click Apply To All.", same=True, is_=CALM), tr("Every transition takes 1 second or less", "{got}. Change the Duration, then click Apply To All.", max=1),
                        mo(2, {"kind": "text"}, "Slide 2: the answer waits for a click, with Appear or Fade", "The answer on slide 2 {got}. Click it and choose Appear or Fade.", is_=CALM_FX), chk("reveal", "Slide 2: the answer comes after the choices", "{got} on slide 2. The answer must come last.", slide=2, order=["body", {"kind": "text"}]),
                        mo(3, {"kind": "text"}, "Slide 3: the answer waits for a click, with Appear or Fade", "The answer on slide 3 {got}. Click it and choose Appear or Fade.", is_=CALM_FX), chk("reveal", "Slide 3: the answer comes after the choices", "{got} on slide 3. Click the answer and use Move Later.", slide=3, order=["body", {"kind": "text"}]),
                        mo(4, "body", "Slide 4: the points come one at a time, with Appear or Fade", "The list on slide 4 {got}. Click it, then use Animation and Effect Options.", is_=CALM_FX, by=True),
                        *[mo(n, "title", f"Slide {n}: the title is there from the start", f"The title of slide {n} {{got}}. Click it and choose None.", none=True) for n in (2, 3, 4)], SHOW],
             "solution": lines(QUIZ, "[Transition of all slides: Fade, 0.7 seconds]", "[Animate Text Box 1, slide 2: Fade]", "[Move Later Text Box 1, slide 3]", "[Animate text, slide 4: Fade, By Paragraph]", "[Run the slide show from slide 1]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same kind of job in the real program. The practice file is a quiz night in a library.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Press <kbd>F5</kbd> and watch the show once. What gets in the way?</li>"
                     "<li><strong>All slides:</strong> choose one calm transition, set the <strong>Duration</strong> to 1 second or less, and click <strong>Apply To All</strong>.</li>"
                     "<li><strong>Slide 2:</strong> make the answer appear on a click.</li>"
                     "<li><strong>Slide 3:</strong> open the <strong>Animation Pane</strong>. Move the answer to the end of the list.</li>"
                     "<li><strong>Slide 4:</strong> take the animation away from the title. Make the rules come in one at a time.</li>"
                     "<li>Press <kbd>F5</kbd> again and check every click. Then save the file with a clear name.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Your transition can be a different one. What matters is that it is calm and short, and that every answer waits for your click.</p>"},
        ]})
    return out


POS = [2, 0, 3, 1, 0, 2, 1, 3, 2, 0, 3, 1, 2, 3, 0, 1, 3, 0, 2, 1]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-8.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-8.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
