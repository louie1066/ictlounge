"""Builds content/flowchart-course/notes-1.json (Flowcharts Basic, Section 1 notes: the same theory in full, for revision and printing).
Key word cards, alt text, Remember points and flowcharts come from make_flowchart_section1.py. Run: python3 scripts/make_flowchart_notes1.py
Later sections: from make_flowchart_notes1 import terms, im, task, save_notes."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_flowchart_section1 import (T, ALT, REM, FC, ALL, YES_NO, chart, watch, grow, draw, laid_out, choose, until, rows,   # noqa: E402
                                     PRESENT, WATER, TOAST, TOAST_STEPS, RAIN, SANDWICH, CAT, WASH, TEA, GOODNIGHT, CEREAL, ROBOT_CODE, CLEAN, RAINING, BOILED)


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"], "eg": T[n]["eg"]} for n in names]


def im(name, height=480):
    return {"src": f"flowchart-course/{name}.svg", "alt": ALT[name], "height": height}


def task(level, title, text, answer, *explain, **more):
    """A flowchart to draw on the notes page. more: the same options as draw() in make_flowchart_section1.py."""
    d = draw(title, "", answer, "", **more)
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": {"flow": d["flow"], "checks": [{"type": c["type"]} for c in d["checks"]]},
            "solution": chart(title, *answer), "explain": '<ul class="pc-points">' + "".join(f"<li>{e}</li>" for e in explain) + "</ul>"}


def wrong(bad, why, right):
    return {"wrong": bad, "why": why, "right": right}


def save_notes(number, title, summary, concepts, folder=FC):
    (folder / f"notes-{number}.json").write_text(json.dumps({"title": title, "summary": summary, "concepts": concepts}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"notes {number}: {len(concepts)} parts, {sum(len(c['practice']) for c in concepts)} practice tasks")


FISH = ["Open the food tin", "Feed the fish", "Close the food tin"]
SHOES = ["Put on your socks", "Put on your shoes", "Tie the laces"]
PAINT = ["Open the paint", "Dip the brush in the paint", "Paint the paper"]
BOOK = ["Open the book", "Look at one page", "Close the book"]
DARK, COLD, LIFT, SPORT, DRY, HOT, CLEAR, FULL, SUN, BAG = ("Is the room dark?", "Is it cold?", "Is the lift working?", "Do you have sport today?", "Is the plant dry?", "Is the soup hot?",
                                                          "Is the floor clear?", "Is the plate full?", "Is the sun strong?", "Is the bag empty?")
LIGHT = choose(DARK, ["Switch on the light"], ["Leave the light off"])
COAT = choose(COLD, ["Wear a coat"], ["Wear a T-shirt"])
SCHOOL = ["Pack your books", *choose(SPORT, ["Pack your trainers"], ["Pack a snack"]), "Go to school"]
TOYS = [*until(CLEAR, "Put a toy in the box"), "Sweep the floor"]
TIN = ["Open the biscuit tin", *until(FULL, "Put a biscuit on the plate"), "Close the biscuit tin"]
TEA_CODE = TEA["code"].split("\n")


def both(q):
    return {"When the answer is Yes": {q: ["yes"]}, "When the answer is No": {q: ["no"]}}


def loops(q):
    return {"When the first answer is Yes": {q: ["yes"]}, "When the answers are No, No, Yes": {q: ["no", "no", "yes"]}}


def tin_start():      # the No arrow goes back too far
    c = laid_out("\n".join(TIN))
    ids = {s["text"]: s["id"] for s in c["shapes"]}
    next(l for l in c["lines"] if l["from"] == ids[FULL] and l["label"] == "no")["to"] = ids["Open the biscuit tin"]
    return c


CONCEPTS = [
 {"id": "algorithms-and-flowcharts", "lesson": "steps-in-order", "title": "Algorithms and flowcharts",
  "intro": "<p>You do many jobs in steps: you wrap a present, brush your teeth or follow a recipe. Steps in order that do a job are called an <strong>algorithm</strong>.</p>"
           "<p>The <strong>order</strong> matters. If you close the lid before the toy is in the box, your friend gets an empty box.</p>"
           "<p>A <strong>flowchart</strong> is a picture of an algorithm. Each shape is a <strong>symbol</strong>, and arrows join the symbols.</p>"
           "<p>The symbol with round ends is a <strong>terminator</strong>. START shows where to begin. STOP shows where the job is finished.</p>",
  "terms": terms("Algorithm", "Flowchart", "Terminator"),
  "steps": ["Put your finger on START.", "Follow the arrow to the next symbol.", "Read it and do what it says.", "Follow the next arrow. Do this again until you get to STOP."],
  "images": [im("present-steps", 874), im("flowchart-parts"), im("terminator-symbol")],
  "example": {"title": "wrap a present", "intro": "<p>Press Play. The dot follows the arrows, and the picture shows each step.</p>", "watch": watch(PRESENT, "present"),
              "explain": ["START: begin here.", "The toy goes in first, because the box is still open.", "Then the lid, the paper and the ribbon. No two steps can change places.", "STOP: the present is finished."]},
  "mistakes": [wrong("No STOP at the end", "The reader does not know when the job is finished.", "The last arrow goes to STOP"),
               wrong("An arrow that leaves STOP", "Nothing comes after STOP.", "Arrows only go into STOP"),
               wrong("Two START symbols", "Nobody knows where to begin.", "One START")],
  "remember": REM[1],
  "practice": [
    task("Easy", "Feed the fish", "This flowchart has no STOP. Add it.", FISH, "Tap the last box first. Then STOP goes under it, with an arrow.", start=FISH, without=["STOP"], symbols=["terminator"]),
    task("Medium", "Shoes first?", "These steps are in the wrong order. Tap a box, then tap the right words.", SHOES, "Socks go inside shoes, so they come first.", "You can only tie laces when the shoes are on.", start=[SHOES[1], SHOES[2], SHOES[0]]),
    task("Challenge", "Send a photo", "Draw the whole flowchart. You open the camera, take a photo and send it to a friend.", ["Open the camera", "Take a photo", "Send it to a friend"], "START, three steps, STOP.", "You cannot send a photo before you take it.")]},

 {"id": "processes-and-flow-lines", "lesson": "symbols-and-arrows", "title": "Processes and flow lines",
  "intro": "<p>A <strong>process</strong> is a rectangle. It holds one thing to <strong>do</strong>, such as \u201cPush the lever down\u201d. Begin with a doing word: put, push, open, wait.</p>"
           "<p>A <strong>flow line</strong> is an arrow. Its head points to the next step. One arrow goes into a process, and one arrow goes out.</p>"
           "<p>Give each step its own box. The word \u201cand\u201d often means that a box has two steps.</p>",
  "terms": terms("Process", "Flow line"),
  "steps": ["Read the story and find the doing words.", "Draw START.", "Draw one rectangle for each thing to do.", "Join them with arrows, in the right order.", "Draw STOP."],
  "images": [im("process-symbol"), im("flow-line"), im("one-step-in-each-box")],
  "example": {"title": "follow the arrows, not the page", "intro": "<p><strong>Question:</strong> In which order do you do these steps?</p>", "chart": CEREAL,
              "explain": ["Begin at START. The arrow goes down to \u201cGet a bowl\u201d.", "The next arrow goes right, to \u201cPour in the cereal\u201d.", "Then the arrow goes <strong>up</strong> to \u201cAdd the milk\u201d. An arrow can go in any direction.", "So the order is: bowl, cereal, milk."]},
  "mistakes": [wrong("Get a glass and fill it", "This box has two steps.", "Get a glass, then a new box: Fill it"),
               wrong("Two boxes with no arrow between them", "The flowchart gets stuck at the first box.", "An arrow joins the two boxes"),
               wrong("Butter", "This is a thing, not a step. What do you do with it?", "Spread the butter")],
  "remember": REM[2],
  "practice": [
    task("Easy", "A dry brush", "One step is missing. Put it between the two boxes.", PAINT, "Tap \u201cOpen the paint\u201d, then add a process. It goes in between.", "The brush needs paint before you use it.", start=[PAINT[0], PAINT[2]], symbols=["process"]),
    task("Medium", "Two steps in one box", "One box has two steps. Change its words, and add a new box for the other step.", BOOK, "\u201cAnd\u201d shows that the box has two steps.", "Now each box has one step.", start=["Open the book and look at one page", "Close the book"], symbols=["process"]),
    task("Challenge", "Make toast", "Draw the flowchart for toast from an empty board. Then run it.", TOAST_STEPS, "Bread first, then the lever.", "Wait before you use the butter.", scene="toast")]},

 {"id": "decisions-yes-or-no", "lesson": "decisions", "title": "Decisions",
  "intro": "<p>Sometimes the next step depends on the answer to a question. A <strong>decision</strong> is a diamond with a question inside.</p>"
           "<p>The question must have only two answers: <strong>Yes</strong> and <strong>No</strong>. So a decision has two arrows out, with a label on each one.</p>"
           "<p>Say it with \u201cif\u201d: <strong>if</strong> it is raining, take an umbrella. <strong>If not</strong>, wear a sun hat.</p>"
           + rows(("Is it raining?", "Yes"), ("Do you have a ticket?", "Yes"), ("What is your name?", "No: many answers"), heads=("Question", "Can it go in a diamond?")),
  "terms": terms("Decision"),
  "steps": ["Read the question in the diamond.", "Answer it: Yes or No.", "Find the arrow with your answer.", "Follow only this arrow.", "Go back and try the other answer too."],
  "images": [im("decision-symbol")],
  "example": {"title": "umbrella or sun hat", "intro": "<p>Choose an answer and watch. Then choose the other one.</p>", "watch": watch(RAIN, "rain", YES_NO, pick="Is it raining?"),
              "explain": ["The question has two answers, so it goes in a diamond.", "Yes goes down to \u201cTake an umbrella\u201d.", "No goes right to \u201cWear a sun hat\u201d.", "Only one of the two boxes is used. Then the flowchart stops."]},
  "mistakes": [wrong("What is the weather?", "It has many answers, and a diamond has only two arrows.", "Is it raining?"),
               wrong("Two arrows with no labels", "Nobody knows which arrow is for Yes.", "Yes on one arrow, No on the other"),
               wrong("Is it raining? in a rectangle", "A rectangle is for something to do. This is a question.", "Is it raining? in a diamond")],
  "remember": REM[3],
  "practice": [
    task("Easy", "The dark room", "What do you do when the room is not dark? Add the No step and join it to STOP.", LIGHT, "Tap the diamond, then add a process. It gets the No arrow.", start=laid_out("\n".join(LIGHT)), without=["Leave the light off"], symbols=["process"], cases=both(DARK), checks=["decision"]),
    task("Medium", "A T-shirt in the snow", "Run this flowchart and answer Yes. Something is wrong! Tap the line of the Yes arrow. Then tap <strong>Swap Yes and No</strong>.", COAT, "Yes and No were on the wrong arrows.", start=laid_out("\n".join(COAT), swap=COLD), symbols=["process"], cases=both(COLD), checks=["decision"]),
    task("Challenge", "The lift", "Draw the whole flowchart. Is the lift working? If Yes, take the lift. If No, use the stairs.", choose(LIFT, ["Take the lift"], ["Use the stairs"]), "One diamond, two boxes, and both boxes go to STOP.", symbols=ALL, cases=both(LIFT), checks=["decision"])]},

 {"id": "paths-that-join-again", "lesson": "paths-that-join", "title": "Paths that join again",
  "intro": "<p>After a decision there are two paths. They can <strong>join again</strong>, so that both go to the same next step.</p>"
           "<p>Ask about each step: do I do it <strong>every time</strong>, or only <strong>sometimes</strong>? A step on one path is done only sometimes. A step after the join is done every time.</p>"
           "<p>A path can have no box. Then its arrow goes past the box on the other path and joins at the next step.</p>",
  "steps": ["Draw the decision.", "Draw the steps for Yes under it.", "Draw the steps for No beside it. If there are none, draw only an arrow.", "Join both paths to the step that is done every time.", "Check that both paths get to STOP."],
  "images": [im("paths-join", 516)],
  "example": {"title": "cheese or tomato", "intro": "<p>Watch the sandwich with Yes, then with No.</p>", "watch": watch(SANDWICH, "sandwich", YES_NO, pick="Do you want cheese?"),
              "explain": ["You butter the bread every time, so this step is before the question.", "Yes adds cheese. No adds tomato.", "Both arrows go to \u201cPut the top slice on\u201d. This is the join.", "The top slice goes on every time."]},
  "watch": watch(CAT, "cat", YES_NO, pick="Is the bowl empty?"),
  "mistakes": [wrong("No arrow leaves the No box", "The No path gets stuck and never gets to STOP.", "An arrow joins it to the next step"),
               wrong("Stroke the cat on the Yes path", "Then the cat gets a stroke only when the bowl is empty.", "Stroke the cat after the join"),
               wrong("The same step drawn on both paths", "You do not need it two times.", "Draw it one time, after the join")],
  "remember": REM[4],
  "practice": [
    task("Easy", "Stuck at home", "One arrow is missing. Join the box to the right step.", SCHOOL, "You go to school every time, so both paths go there.", start=laid_out("\n".join(SCHOOL), drop=("Pack a snack", "Go to school")), symbols=["process"], cases=both(SPORT), checks=["decision"]),
    task("Medium", "The dry plant", "If the plant is dry, water it. Then put it in the window, every time. Add the missing No arrow.", [*choose(DRY, ["Water the plant"]), "Put it in the window"], "There is nothing to do for No, so the arrow goes past the box.",
         start=laid_out("\n".join([*choose(DRY, ["Water the plant"]), "Put it in the window"]), drop=(DRY, "Put it in the window")), symbols=["process"], cases=both(DRY), checks=["decision"]),
    task("Challenge", "Hot soup", "Draw the whole flowchart. Get a spoon. If the soup is hot, blow on it. Then eat the soup.", ["Get a spoon", *choose(HOT, ["Blow on the soup"]), "Eat the soup"], "You get a spoon and eat every time. You blow only sometimes.", symbols=ALL, cases=both(HOT), checks=["decision"])]},

 {"id": "loops", "lesson": "do-it-again", "title": "Loops",
  "intro": "<p>Some steps are done again and again. You wash the clothes until they are clean. You wait until the water boils. This is a <strong>loop</strong>.</p>"
           "<p>In a flowchart, a loop is an arrow that goes <strong>back</strong> to an earlier step. You do not have to know how many times it runs.</p>"
           "<p>Every loop needs a <strong>way out</strong>. So a loop has a decision: one arrow goes back, and the other goes on. The word \u201cuntil\u201d in a story often means a loop.</p>",
  "terms": terms("Loop"),
  "steps": ["Find the step that is done again and again. Draw it first.", "Under it, draw a diamond. Ask if the job is finished.", "For No, draw an arrow back to the step.", "For Yes, draw an arrow on to the next step. This is the way out."],
  "images": [im("loop-parts", 520)],
  "example": {"title": "wash the clothes", "intro": "<p>Watch it with 1 wash, then with 3 washes.</p>", "watch": watch(WASH, "washing", {"1 wash": ["yes"], "3 washes": ["no", "no", "yes"]}, pick="Clean after"),
              "explain": ["Wash the clothes. This step is in the loop.", "Are they clean? No: the arrow goes back, and you wash again.", "Are they clean? Yes: the arrow goes on. You leave the loop.", "The flowchart is the same for 1 wash and for 3 washes."]},
  "mistakes": [wrong("Both arrows go back", "The loop never ends.", "One arrow goes back and one goes on"),
               wrong("The arrow goes back to START", "Arrows never go into START.", "The arrow goes back to the first step of the loop"),
               wrong("Three boxes: wash, wash, wash", "What if the clothes need four washes?", "One box and an arrow back")],
  "remember": REM[5],
  "practice": [
    task("Easy", "Toys on the floor", "The No arrow is missing. Which step must you do again?", TOYS, "Each time, one more toy goes in the box. So the arrow goes back to that step.", start=laid_out("\n".join(TOYS), drop=(CLEAR, "Put a toy in the box")), symbols=["process"], cases=loops(CLEAR), checks=["loop"]),
    task("Medium", "Too far back", "You open the tin again and again! Tap the line of the No arrow, then tap <strong>Delete</strong>. Then tap the diamond and join it to the right step.", TIN, "The tin is open already. Only \u201cPut a biscuit on the plate\u201d is in the loop.", start=tin_start(), symbols=["process"], cases=loops(FULL), checks=["loop"]),
    task("Challenge", "A cup of tea", "Draw the whole flowchart. Fill the kettle and switch the kettle on. Wait until the water has boiled. Pour the water, then drink the tea.", TEA_CODE, "Only \u201cWait\u201d and the question are in the loop.", "The No arrow goes back to \u201cWait\u201d.", scene="tea", symbols=ALL, cases=loops(BOILED), checks=["loop"])]},

 {"id": "plan-a-flowchart", "lesson": "robot-get-ready", "title": "Plan a longer flowchart",
  "intro": "<p>A long flowchart is made of small parts. Look for clue words in the story. They tell you which part to draw.</p>"
           + rows(("fill, open, take", "Something to do", "Rectangle"), ("if", "Only sometimes", "Diamond, and a path that joins again"), ("until", "Do it again", "Diamond, and an arrow that goes back"), ("then, every time", "The next step", "Rectangle after the join"), heads=("Clue words", "What kind?", "What to draw")),
  "steps": ["Read the story to the end.", "Underline the clue words: if, until, then.", "Draw one part at a time, from START down.", "Run it for every answer. Follow every path with your finger."],
  "example": {"title": "go to bed", "intro": "<p><strong>Story:</strong> Put on your pyjamas. If the light is on, switch it off. Count sheep until you are asleep.</p><p>Press Next symbol.</p>",
              "grow": grow(GOODNIGHT, "Every flowchart begins with START.", "Something to do: one rectangle.", "\u201cIf\u201d: a diamond. The light is on or off, so there are two answers.", "Only for Yes: switch it off.", "The paths join here. You count every time. This is also the first step of the loop.",
                           "\u201cUntil\u201d: another diamond. No goes back to \u201cCount a sheep\u201d.", "Yes is the way out. Good night!"),
              "explain": ["\u201cIf\u201d gives a path that goes past a box.", "\u201cUntil\u201d gives an arrow that goes back.", "There are two decisions, so test both answers to each one."]},
  "mistakes": [wrong("Test it one time only", "The mistake can be on the other path.", "Test Yes and No for every decision"),
               wrong("A robot \u201cknows\u201d what you mean", "It does exactly what the flowchart says, and nothing more.", "Write every step")],
  "remember": REM[6],
  "practice": [
    task("Easy", "At the beach", "Draw the whole flowchart. Put on your swimsuit. If the sun is strong, put on sun cream. Then play on the sand.", ["Put on your swimsuit", *choose(SUN, ["Put on sun cream"]), "Play on the sand"], "\u201cIf\u201d means that the No arrow goes past the box.", symbols=ALL, cases=both(SUN), checks=["decision"]),
    task("Medium", "Feed the ducks", "Draw the whole flowchart. Walk to the lake. Throw some seeds until the bag is empty. Then go home.", ["Walk to the lake", *until(BAG, "Throw some seeds"), "Go home"], "\u201cUntil\u201d means a loop.", "You walk to the lake one time, so this step is not in the loop.", symbols=ALL, cases=loops(BAG), checks=["loop"]),
    task("Challenge", "The robot's morning", "Draw the project again, all in one go. Wake up. Look in the wardrobe until the clothes are clean. Get dressed. If it is raining, take an umbrella. Leave the house.", ROBOT_CODE,
         "9 symbols: one loop and one path that goes past a box.", scene="robot", symbols=ALL, checks=["decision", "loop"],
         cases={"Clean clothes, and rain": {CLEAN: ["yes"], RAINING: ["yes"]}, "Dirty clothes two times, no rain": {CLEAN: ["no", "no", "yes"], RAINING: ["no"]}, "Clean clothes, no rain": {CLEAN: ["yes"], RAINING: ["no"]}})]},
]

if __name__ == "__main__":
    save_notes(1, "Section 1 Notes: Everyday Flowcharts", "Algorithms, the four symbols, decisions, paths that join and loops, with worked examples and flowcharts to draw.", CONCEPTS)
