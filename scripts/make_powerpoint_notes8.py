"""Builds content/powerpoint-course/notes-8.json (PowerPoint Basic, Section 8 notes). Run: python3 scripts/make_powerpoint_notes8.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them."""
import json

from make_powerpoint_notes2 import task
from make_powerpoint_section1 import PC, deck, first, img, slide
from make_powerpoint_section2 import only
from make_powerpoint_section5 import pic
from make_powerpoint_section6 import sh
from make_powerpoint_section8 import ALL, ANIM, GROUP, NONE, OFF, ORDER, PARA, REM, SECONDS, SIDES, START, T, TRANS, an, mv


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def moving(s, m=None, **pics):   # slide s with the movement m. pics: a0=an(...) gives the first object an animation
    return {**s, **({"mov": m} if m else {}), **({"pics": [{**p, **({"an": pics[f"a{i}"]} if f"a{i}" in pics else {})} for i, p in enumerate(s["pics"])]} if s.get("pics") else {})}


ANSWER = lambda words: sh("text", 9, 9, 16, text="Answer: " + words, ts=32, b=True)
C = []
ZOO = [first("A Day at the Farm", "By Class 4"), slide("In the morning", "Feed the hens", "Look for eggs"), slide("In the afternoon", "Brush the donkey", "Say goodbye")]
C.append({
    "id": "add-a-transition", "lesson": "add-a-transition", "title": "Transitions",
    "intro": "<p>A <strong>transition</strong> is the movement between two slides. It belongs to the slide that comes in.</p><p>So for a movement between slide 2 and slide 3, click slide 3. Each slide can have only one transition.</p>",
    "terms": terms("Transition", "Transitions tab", "Fade", "Preview"),
    "steps": ["Click the slide that should come in with a movement.", "Open the <strong>Transitions</strong> tab.", "Choose a calm transition, such as <strong>Fade</strong>.", "Click <strong>Preview</strong> to see it again.", "To take it away, choose <strong>None</strong>."],
    "powerpoint": {**TRANS, "note": TRANS["note"] + " " + NONE["note"]}, "images": [img("which-slide-has-the-transition")],
    "example": {"title": "With and without", "intro": "<p>Run the slide show. Slide 2 has a transition and slide 3 does not. Then give slide 3 the same one.</p>",
                "deck": deck(ZOO[0], moving(ZOO[1], mv("fade", 0.7)), ZOO[2], tools=["trans", "show"]),
                "explain": ["The star beside a small slide shows that something moves there.", "Slide 2 comes in softly after slide 1.", "Without a transition, the next slide is there at once. That is fine too."]},
    "mistakes": [{"wrong": "Clicking the slide that goes away", "why": "Then the movement plays one slide too early.", "right": "Click the slide that comes in"}, {"wrong": "Using a transition to make a boring slide better", "why": "The movement is over in a second, and the slide is still the same.", "right": "Improve the words or the picture"}],
    "practice": [
        task("Easy", "Soft and simple", "<p>Give slide 2 the transition <strong>Fade</strong>.</p>", deck(ZOO[0], ZOO[1], tools=["trans", "show"]), [ZOO[0], moving(ZOO[1], mv("fade", 0.7))], "<p>Click slide 2 first, because it is the slide that comes in.</p>"),
        task("Medium", "Take it away", "<p>Slide 2 has Checkerboard, and that is too busy. Choose <strong>None</strong> for slide 2 and <strong>Wipe</strong> for slide 3.</p>", deck(ZOO[0], moving(ZOO[1], mv("checker", 2.5)), ZOO[2], tools=["trans", "show"]),
             [ZOO[0], ZOO[1], moving(ZOO[2], mv("wipe", 1))], "<p>None works only on the slide that is open, so the other slides stay the same.</p>")],
    "remember": REM[1]})
RUN = [first("Our Fun Run", "Saturday at ten"), slide("Where to go", "Start at the park gate", "Follow the yellow signs"), slide("What to bring", "Good shoes", "Water")]
C.append({
    "id": "speed-and-apply-to-all", "lesson": "speed-and-apply-to-all", "title": "Speed, and Apply To All",
    "intro": "<p>Three tools change a transition:</p><ul><li><strong>Effect Options:</strong> the side it comes from.</li><li><strong>Duration:</strong> how many seconds it takes.</li><li><strong>Apply To All:</strong> the same transition for every slide.</li></ul><p>A good transition is short, and it is the same in the whole talk.</p>",
    "terms": terms("Effect Options", "Duration", "Apply To All"),
    "steps": ["Choose a transition for one slide.", "If you want, choose another side under <strong>Effect Options</strong>.", "Type about 1 second or less in the <strong>Duration</strong> box.", "Click <strong>Apply To All</strong> last.", "Run the slide show and check it."],
    "powerpoint": {**ALL, "note": ALL["note"] + " " + SECONDS["note"] + " " + SIDES["note"]}, "images": [img("short-and-long-duration"), img("apply-to-all-slides")],
    "example": {"title": "Feel the difference", "intro": "<p>Click <strong>Preview</strong>. Then change the <strong>Duration</strong> to 0.5 and look again. Try <strong>Effect Options</strong> too.</p>",
                "deck": deck(moving(RUN[0]), moving(RUN[1], mv("push", 3, "bottom")), RUN[2], at=2, tools=["transitions", "show"]),
                "explain": ["Three seconds is slow. You have to wait before you can speak.", "Half a second is quick and still easy to see.", "Apply To All gives the side and the seconds to every slide."]},
    "mistakes": [{"wrong": "A new transition on every slide", "why": "People wait for the next surprise and do not listen.", "right": "Choose one and click Apply To All"}, {"wrong": "Changing the Duration after Apply To All", "why": "Only the open slide gets the new time.", "right": "Click Apply To All again"}],
    "practice": [
        task("Easy", "One second", "<p>The transition of slide 2 takes 4 seconds. Change the Duration to <strong>1</strong>.</p>", deck(RUN[0], moving(RUN[1], mv("fade", 4)), at=2, tools=["trans", "tdur"]), [RUN[0], moving(RUN[1], mv("fade", 1))], "<p>Now you can go on with your talk at once.</p>"),
        task("Medium", "All the same", "<p>Give every slide the transition <strong>Push</strong>, <strong>From Right</strong>, with a Duration of <strong>1</strong> second.</p>", deck(moving(RUN[0], mv("checker", 2.5)), RUN[1], moving(RUN[2], mv("wipe", 2)), tools=["transitions", "show"]),
             [moving(s, mv("push", 1, "right")) for s in RUN], "<p>Set the side and the seconds first, and click Apply To All last.</p>")],
    "remember": REM[2]})
CLOCK, HOLE = only("What has hands but cannot clap?", pics=[ANSWER("a clock")]), only("What gets bigger when you take more away?", pics=[ANSWER("a hole")])
C.append({
    "id": "make-something-appear-on-a-click", "lesson": "make-something-appear-on-a-click", "title": "Make something appear on a click",
    "intro": "<p>An <strong>animation</strong> moves one thing on a slide: a box, a picture or a shape. The slide itself stays.</p><p>With the start <strong>On Click</strong>, it waits for you. That is good for the answer to a question.</p>",
    "terms": terms("Animation", "Animations tab", "Appear", "On Click"),
    "steps": ["Click the thing that should wait.", "Open the <strong>Animations</strong> tab.", "Choose <strong>Appear</strong> or <strong>Fade</strong>.", "Check that <strong>Start</strong> says <strong>On Click</strong>.", "Run the slide show and click."],
    "powerpoint": {**ANIM, "note": ANIM["note"] + " " + START["note"] + " " + GROUP["note"]}, "images": [img("transition-or-animation"), img("the-answer-waits-for-a-click")],
    "example": {"title": "A riddle", "intro": "<p>Run the slide show. Ask somebody the question before you click again.</p>",
                "deck": deck(moving(CLOCK, a0=an("fade")), tools=["anim", "aopt", "show"]),
                "explain": ["The question has no number, so it is there from the start.", "The answer has number 1. It comes with the first click.", "While you work on the slide, you see everything."]},
    "mistakes": [{"wrong": "Animating the question too", "why": "Then the slide is empty at first, and you need one more click.", "right": "Animate only the answer"}, {"wrong": "Grouping objects after you animate them", "why": "The animations go away.", "right": "Group first, then animate the group"}],
    "practice": [
        task("Easy", "Hide the answer", "<p>Make the answer <strong>Appear</strong> on a click.</p>", deck(HOLE, tools=["anim", "show"]), [moving(HOLE, a0=an("appear"))], "<p>Appear has no movement. The answer is suddenly there.</p>"),
        task("Medium", "Two surprises", "<p>First the text box should come in with <strong>Fade</strong>, and then the penguin with <strong>Fade</strong>.</p>", deck(slide("Who am I?", "I am a bird, but I cannot fly", pics=[pic("penguin", x=22, y=6, w=7, alt="A penguin"), sh("text", 3, 13.5, 16, text="I am a penguin!", ts=32, b=True)]), tools=["anim", "show"]),
             [slide("Who am I?", "I am a bird, but I cannot fly", pics=[{**pic("penguin", x=22, y=6, w=7, alt="A penguin"), "an": an("fade", 2)}, sh("text", 3, 13.5, 16, text="I am a penguin!", ts=32, b=True, an=an("fade", 1))])], "<p>The one that you animate first gets number 1.</p>")],
    "remember": REM[3]})
TEAM = slide("Our team rules", "Listen to each other", "Share the work", "Ask for help")
boxes = lambda ns, *w: only("From seed to flower", pics=[sh("rect", 2.33 + i * 10.2, 8, 8.8, 4, text=s, ts=28, b=True, an=an("fade", n)) for i, (s, n) in enumerate(zip(w, ns))])
C.append({
    "id": "one-point-at-a-time", "lesson": "one-point-at-a-time", "title": "One point at a time, in the right order",
    "intro": "<p>With <strong>By Paragraph</strong>, each point of a list waits for its own click. A sub-bullet comes together with its main point.</p><p>The <strong>numbers</strong> on the slide show the order. PowerPoint counts in the order in which you add the animations, so check them.</p>",
    "terms": terms("By Paragraph", "Animation number", "Animation Pane", "Move Earlier and Move Later"),
    "steps": ["Click the list and choose <strong>Appear</strong> or <strong>Fade</strong>.", "Open <strong>Effect Options</strong> and choose <strong>By Paragraph</strong>.", "Animate the other things on the slide that should wait.", "Look at the numbers.", "Open the <strong>Animation Pane</strong> and use <strong>Move Earlier</strong> or <strong>Move Later</strong> until the order is right."],
    "powerpoint": {**PARA, "note": PARA["note"] + " " + ORDER["note"]}, "images": [img("one-point-for-each-click"), img("animation-numbers-show-the-order")],
    "example": {"title": "Change the turns", "intro": "<p>Open the <strong>Animation Pane</strong>. The list comes first and the star comes last. Move the star to the top and run the slide show.</p>",
                "deck": deck({**TEAM, "mov": mv(body=an("appear", 1, by=True)), "pics": [sh("star", 24, 7, 6, 6, fill="orange", an=an("fade", 2))]}, tools=["animations", "show"]),
                "explain": ["The list needs three clicks: 1, 2 and 3.", "The star has number 4, so it comes after the list.", "When the star is first, it gets number 1 and the points get 2, 3 and 4."]},
    "mistakes": [{"wrong": "Making a text box for each point", "why": "It is a lot of work, and the points do not line up.", "right": "Use one list and By Paragraph"}, {"wrong": "Not looking at the numbers", "why": "The answer may come before the question.", "right": "Check the order, then run the slide show"}],
    "practice": [
        task("Easy", "Three clicks", "<p>Make the three rules come one at a time with <strong>Fade</strong>.</p>", deck({**TEAM, "mov": mv(body=an("fade"))}, tools=["anim", "aopt", "show"]), [{**TEAM, "mov": mv(body=an("fade", by=True))}], "<p>All at Once needs one click, and By Paragraph needs three.</p>"),
        task("Medium", "From seed to flower", "<p>The flower comes first. Change the order: seed, then plant, then flower.</p>", deck(boxes((2, 3, 1), "Seed", "Plant", "Flower"), tools=["animations", "show"]), [boxes((1, 2, 3), "Seed", "Plant", "Flower")], "<p>Click Flower in the Animation Pane, and click Move Later two times.</p>")],
    "remember": REM[4]})
BOAT = slide("Rent a boat", "One hour or a whole day", "Life jackets for everyone", pics=[pic("sailboat", x=21, y=7, w=10, alt="A sailing boat on the sea")])
C.append({
    "id": "when-movement-helps", "lesson": "when-movement-helps", "title": "When movement helps",
    "intro": "<p>People look at the thing that moves. So move only the thing that you are talking about.</p><p>Ask: should people see this <strong>later</strong> than the rest of the slide? If the answer is no, it needs no animation.</p>",
    "terms": terms("Distraction", "Show without animation"),
    "steps": ["Run the slide show and count your clicks.", "For each movement, ask why it is there.", "Take away the ones with no good reason: click the object and choose <strong>None</strong>.", "Use the same calm effect for the others.", "Remember that some people feel ill when they see fast or large movement."],
    "powerpoint": OFF, "images": [img("busy-slide-and-calm-slide"), img("does-it-need-movement")],
    "example": {"title": "Too much of everything", "intro": "<p>Run the slide show. Then take away every animation that does not help.</p>",
                "deck": deck(moving({**BOAT, "mov": mv("checker", 3, title=an("fly", 1, "top"), body=an("bounce", 2, by=True))}, None, a0=an("fly", 3, "right")), tools=["transitions", "animations", "show"]),
                "explain": ["The title and the boat can be there from the start.", "The two points can be there too, or come one at a time with Appear.", "Checkerboard for three seconds is too slow and too busy. Try Fade."]},
    "mistakes": [{"wrong": "Choosing an effect because it looks fun", "why": "People remember the effect and forget your message.", "right": "Use movement when it helps people follow"}, {"wrong": "Animating every title", "why": "People want to know at once what the slide is about.", "right": "Leave titles still"}],
    "practice": [
        task("Easy", "Keep the title still", "<p>Take the animation away from the <strong>title</strong>.</p>", deck({**BOAT, "mov": mv(title=an("bounce"))}, tools=["anim", "show"]), [BOAT], "<p>Now the slide is complete from the start.</p>"),
        task("Medium", "Calm it down", "<p>Take the animation away from the <strong>boat</strong>. Change the animation of the points to <strong>Appear</strong>, one at a time.</p>", deck(moving({**BOAT, "mov": mv(body=an("bounce", 1, by=True))}, None, a0=an("fly", 2, "right")), tools=["animations", "show"]),
             [{**BOAT, "mov": mv(body=an("appear", 1, by=True))}], "<p>Only the points wait, because you talk about them one by one.</p>")],
    "remember": REM[5]})

(PC / "notes-8.json").write_text(json.dumps({
    "title": "Section 8 Notes: Transitions and Animations",
    "summary": "Detailed notes for PowerPoint Basic Section 8: adding a transition, Duration and Apply To All, making things appear on a click, one point at a time with By Paragraph, the Animation Pane, and when movement helps, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-8.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
