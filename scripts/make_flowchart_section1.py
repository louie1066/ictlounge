"""Builds content/flowchart-course/section-1.json (Flowcharts Basic, Section 1 Everyday Flowcharts). Run: python3 scripts/make_flowchart_section1.py
Pictures: node scripts/make_flowchart_diagrams.js. Tests: node scripts/test_flowchart_course.js (every starter fails, every answer passes).

Later sections: from make_flowchart_section1 import learn, quiz, true_false, fill, watch, grow, chart, laid_out, by_hand, draw, solution, remember, save.
Key words, Remember boxes and the project were approved by Mark (claude/flowchart-course-plan.md, section 8). Quiz options list the right answer
first; "pos" (0 = A) sets the letter it is shown at. ask, options, explain, hint and label are plain text; html may hold tags.
Explain every idea in the order of section 5 of the plan, before any task: story and key word, labelled picture, how to say it, worked example, animation.
Wording: for an 11-year-old, one idea in each sentence, and always the same words: symbol, arrow, step, process, decision, loop."""
import json
import re
import subprocess
from pathlib import Path

FC = Path(__file__).resolve().parent.parent / "content" / "flowchart-course"

T = {
    "Algorithm": {"word": "Algorithm", "say": "Steps in order that do a job.", "eg": "A recipe"},
    "Flowchart": {"word": "Flowchart", "say": "A picture of an algorithm, made of symbols and arrows.", "eg": "START, steps, STOP"},
    "Terminator": {"word": "Terminator", "say": "The rounded symbol that starts or stops a flowchart.", "eg": "START"},
    "Process": {"word": "Process", "say": "A rectangle. Something is done.", "eg": "Fill the kettle"},
    "Flow line": {"word": "Flow line", "say": "An arrow that shows which step comes next.", "eg": "\u2193"},
    "Decision": {"word": "Decision", "say": "A diamond. It asks a question with two answers.", "eg": "Is it raining?"},
    "Loop": {"word": "Loop", "say": "Steps that are done again and again.", "eg": "Wait until the water boils"},
}
REM = {
    1: ["Every flowchart has one START and at least one STOP.", "The order of the steps matters."],
    2: ["Put one step in each box.", "Follow the arrows, not the page."],
    3: ["A decision has two arrows out: Yes and No.", "Always label both arrows."],
    4: ["Both paths must lead on to STOP.", "Paths can join again."],
    5: ["A loop goes back to an earlier step.", "Every loop needs a way out."],
    6: ["Follow every path with your finger before you submit."],
}
ALT = {
    "present-steps": "Four numbered pictures with arrows between them. 1, Put the toy in the box: a teddy goes into an open box. 2, Close the lid: the box is shut. 3, Wrap the box: it has blue paper with yellow dots. 4, Tie the ribbon: it has a big red bow.",
    "flowchart-parts": "A small flowchart with a label for each part. START: begin here. An arrow: go to the next step. A box, Close the lid: do this step. STOP: the job is finished.",
    "terminator-symbol": "Two terminator symbols, START and STOP, with labels. They have round ends. An arrow goes out of START. An arrow goes into STOP. No arrow goes out of STOP.",
    "process-symbol": "A process symbol with labels. It is a rectangle with the words Fill the kettle, which is one step to do. One arrow goes in at the top. One arrow goes out at the bottom.",
    "flow-line": "Two boxes joined by an arrow. Open the door: do this first. The arrow points down and shows the way. Go inside: then do this.",
    "one-step-in-each-box": "Two drawings side by side. Wrong: one box holds three steps, Get a glass, fill it and drink the water. Right: each of the three steps has its own box, with arrows between them.",
    "decision-symbol": "A decision symbol with labels. It is a diamond with a question inside: Is it raining? The Yes arrow goes down. The No arrow goes to the right and then down.",
    "paths-join": "A diamond asks Cheese? The Yes arrow goes to Add cheese. The No arrow goes to Add tomato. The two paths join again and go to Put the top on, which is done every time.",
    "loop-parts": "A loop with labels. Wash: do the step. Clean?: ask if it is done. The No arrow goes back up to Wash, so you do it again. The Yes arrow goes down to Hang it up. It is the way out.",
}
NAMES = {"terminator": "Start / Stop", "process": "Process", "decision": "Decision", "io": "Input / output"}


def img(name, height=480):
    return {"src": f"flowchart-course/{name}.svg", "alt": ALT[name], "width": 640, "height": height}


def learn(title, html, **more):
    return {"type": "learn", "title": title, "html": html, **more}


def quiz(ask, options, pos, explain, **more):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, "pos": pos, **more}


def true_false(ask, right, explain, **more):
    return {"type": "quiz", "ask": ask, "options": ["True", "False"], "answer": 0 if right else 1, "explain": explain, **more}


def fill(ask, lines, extra, explain, **more):
    return {"type": "fill", "title": "Fill in the blanks", "ask": ask, "code": lines, "extra": extra, "explain": explain, **more}


def chart(name, *steps):
    return {"name": name, "code": "\n".join(steps)}


def laid_out(code, drop=None, swap=None):
    """The chart that js/flowchart-core.js draws from pseudocode. drop: ("box it leaves", "box it goes to"), an arrow to take away. swap: a decision whose Yes and No change places."""
    done = subprocess.run(["node", "-e", "const F=require('./js/flowchart-core.js');console.log(JSON.stringify(F.fromPseudocode(process.argv[1])))", code], cwd=FC.parent.parent, capture_output=True, text=True, check=True)
    c = json.loads(done.stdout)
    ids = {s["text"]: s["id"] for s in c["shapes"]}
    if drop:
        before = len(c["lines"])
        c["lines"] = [l for l in c["lines"] if (l["from"], l["to"]) != (ids[drop[0]], ids[drop[1]])]
        assert len(c["lines"]) == before - 1, drop
    if swap:
        for l in c["lines"]:
            if l["from"] == ids[swap]:
                l["label"] = {"yes": "no", "no": "yes"}[l["label"]]
    return c


def by_hand(shapes, lines):
    """A chart with its own layout. shapes: (type, text, x of the centre, y of the top). lines: (from, side, to, side), counted from 1."""
    return {"words": ["Yes", "No"], "shapes": [{"id": k, "type": a, "text": b, "x": x, "y": y} for k, (a, b, x, y) in enumerate(shapes, 1)],
            "lines": [{"id": 100 + k, "from": a, "fromSide": b, "to": c, "toSide": d, "label": ""} for k, (a, b, c, d) in enumerate(lines)]}


def solution(answer):
    """The help list of a draw task: one line for each symbol, and where the two arrows of a decision go."""
    c = laid_out("\n".join(answer))
    words = {s["id"]: s["text"] for s in c["shapes"]}
    out = []
    for s in c["shapes"]:
        line = s["text"] if s["type"] == "terminator" else f"{NAMES[s['type']]}: {s['text']}"
        if s["type"] == "decision":
            to = {l["label"]: words[l["to"]] for l in c["lines"] if l["from"] == s["id"]}
            line += f" Yes goes to \u201c{to['yes']}\u201d. No goes to \u201c{to['no']}\u201d."
        out.append(line)
    return out


def rows(*pairs, heads):
    return ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in heads) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in p) + "</tr>" for p in pairs) + "</tbody></table></div>")


def watch(spec, scene=None, tries=None, pick="Try", **more):
    """The animation. tries: {"Yes": ["yes"]} for everyday questions. Leave it out when there is only one way through."""
    return {**spec, "pick": pick, "tries": [{"label": k, "ask": v} for k, v in (tries or {"Run": []}).items()], **({"scene": scene} if scene else {}), **more}


def grow(spec, *why):
    return {**spec, "why": list(why)}


def draw(title, html, answer, hint, solution=None, scene=None, start=None, symbols=("terminator", "process"), cases=None, checks=(), extra=(), done=None, **more):
    """A flowchart to draw. The words are tapped, not typed. cases: {"When it is raining": {"Is it raining?": ["yes"]}}. solution: one line for each symbol."""
    flow = {"answer": "\n".join(answer), "symbols": list(symbols), "words": True, "cases": [{"name": k, "ask": v} for k, v in (cases or {"": {}}).items()]}
    for key, value in (("start", "\n".join(start) if isinstance(start, (list, tuple)) else start), ("scene", scene), ("extra", list(extra)), ("without", more.pop("without", None)), ("most", more.pop("most", None))):
        if value:
            flow[key] = value
    labels = {"decision": "Asks a question in a decision symbol", "loop": "Has a loop: an arrow that goes back", "most": f"Uses {flow.get('most')} symbols or fewer"}
    listed = [{"type": "complete", "label": "Has START, STOP and all its arrows"}, {"type": "symbols", "label": "Has every step in the right symbol"}] + [{"type": c, "label": labels[c]} for c in checks]
    listed.append({"type": "path", "label": "Does the steps in the right order"})
    for c in listed:
        c["fail"] = "Look at this part again."   # the script says what is wrong
    return {"type": "code", "title": title, "html": html, "flow": flow, "checks": listed, "hint": hint, "solution": solution or globals()["solution"](answer), **({"done": done} if done else {}), **more}


def remember(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM[n])


def save(number, lessons, folder=FC):
    (folder / f"section-{number}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    steps = [s for les in lessons for s in les["steps"]]
    letters = ["ABCD"[s["pos"]] for s in steps if s["type"] == "quiz" and "pos" in s]
    runs = [i for i in range(len(letters) - 2) if letters[i] == letters[i + 1] == letters[i + 2]]
    print(f"section {number}: {len(lessons)} lessons, {len(steps)} steps, answers {''.join(letters)}" + (f"  THREE IN A ROW at {runs}" if runs else ""))
    for s in steps:   # wording rule: no sentence over 16 words
        for part in [s.get("html", ""), s.get("ask", ""), s.get("explain", ""), s.get("hint", ""), s.get("done", "")] + s.get("grow", {}).get("why", []):
            for sentence in re.split(r"(?<=[.?!:])\s+|</p>|</li>|</t[dh]>|<br>", part):
                words = re.sub(r"<[^>]+>", " ", sentence).split()
                if len(words) > 16:
                    print("  long sentence:", len(words), " ".join(words))


PRESENT = chart("Wrap a present", "Put the toy in the box", "Close the lid", "Wrap the box", "Tie the ribbon")
PRESENT_WRONG = chart("Close the lid too soon", "Close the lid", "Put the toy in the box", "Wrap the box", "Tie the ribbon")
WATER = chart("Get a drink of water", "Get a glass", "Fill it with water", "Drink the water")
TEETH = ["Put toothpaste on the brush", "Brush your teeth", "Rinse your mouth"]

LESSONS = [
 {"id": "steps-in-order", "title": "Steps in Order", "summary": "Find out what an algorithm is, why the order of the steps matters, and how a flowchart starts and stops.", "steps": [
    learn("How do you wrap a present?",
          "<p>You have a toy to give to a friend. You wrap it in four small steps.</p>"
          "<p>The <strong>order</strong> matters. What if you close the lid first? The toy stays outside, and your friend gets an empty box!</p>"
          "<p>Steps in the right order are called an <strong>algorithm</strong>.</p><!--term-->",
          terms=[T["Algorithm"]], image=img("present-steps", 874), cheat=[{"code": "Algorithm", "say": "Steps in order that do a job"}]),
    learn("What is a flowchart?",
          "<p>You can <strong>write</strong> the steps of an algorithm. You can also <strong>draw</strong> them. The drawing is called a flowchart.</p><!--term-->"
          "<p>A flowchart is easy to follow. Start at the top and go where the arrows go.</p>",
          terms=[T["Flowchart"]], image=img("flowchart-parts"), cheat=[{"code": "Flowchart", "say": "A picture of an algorithm"}, {"code": "Arrow", "say": "Points to the next step"}]),
    learn("START and STOP",
          "<p>Each shape in a flowchart is called a <strong>symbol</strong>. The first symbol to learn has round ends.</p><!--term-->"
          "<ul><li><strong>START</strong> shows where to begin. A flowchart has only one START.</li><li><strong>STOP</strong> shows where the job is finished.</li></ul>",
          terms=[T["Terminator"]], image=img("terminator-symbol"), cheat=[{"code": "START / STOP", "say": "Terminator: round ends. It starts or stops the flowchart"}]),
    learn("How to read a flowchart",
          "<p>Put your finger on START. Follow the arrow to the next symbol. Read it. Then follow the next arrow.</p><!--flow-->"
          "<p>Say it in words:</p><ol><li><strong>Start.</strong></li><li><strong>First,</strong> put the toy in the box.</li><li><strong>Then</strong> close the lid.</li><li><strong>Then</strong> wrap the box.</li><li><strong>Then</strong> tie the ribbon.</li><li><strong>Stop.</strong></li></ol>",
          chart=PRESENT),
    learn("Worked example: from a story to a flowchart",
          "<p><strong>Story:</strong> You are thirsty. You get a glass, fill it with water and drink the water.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it, one symbol at a time.</p>",
          grow=grow(WATER, "Every flowchart begins with START.", "What do you do first? You need a glass. Draw an arrow and write the first step.",
                    "Now you have a glass, so you can fill it. This step comes second.", "The glass is full, so you can drink. You could not do this step first.",
                    "You are not thirsty any more. The job is finished, so the flowchart ends with STOP.")),
    learn("Watch it run",
          "<p>Press <strong>Play</strong>. The dot follows the arrows. The picture shows what each step does.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the flowchart does one step at a time. It never jumps over a step.</p>",
          watch=watch(PRESENT, "present")),
    quiz("Look at this flowchart. The first two steps have changed places. What will happen?",
         ["The box is empty", "The flowchart puts the steps in the right order", "The flowchart stops at the lid", "Nothing changes"], 2,
         "The lid is closed, so the toy stays outside. A flowchart does exactly what it says, even when it is wrong. Now press Play and watch.", title="Predict, then run", watch=watch(PRESENT_WRONG, "present", wait=True)),
    quiz("What is an algorithm?", ["Steps in order that do a job", "A symbol with round ends", "An arrow in a flowchart", "A kind of computer"], 0,
         "An algorithm is steps in order that do a job. A recipe is an algorithm. A flowchart is a picture of one."),
    fill("Tap the words to finish each sentence.", ["A flowchart begins with [[START]].", "It ends with [[STOP]].", "An [[arrow]] points to the next step.", "The [[order]] of the steps matters."], ["colour", "size"],
         "START, then the steps in the right order, then STOP. The arrows join them."),
    quiz("Which arrow can you never draw?", ["An arrow that leaves STOP", "An arrow that leaves START", "An arrow that goes into STOP", "An arrow between two steps"], 3,
         "STOP means that the job is finished. Nothing comes after it, so no arrow leaves it."),
    draw("Your turn: finish the flowchart",
         "<p>This flowchart never ends! It needs a STOP.</p>"
         "<ol><li>Scroll down on the board. Tap the last box: <strong>Tie the ribbon</strong>.</li><li>Tap <strong>Start / Stop</strong>. STOP goes under the box, with an arrow.</li><li>Tap <strong>Run</strong> to watch it.</li><li>Tap <strong>Submit</strong>.</li></ol>",
         PRESENT["code"].split("\n"), "Tap the last box first. Then the new symbol goes under it.",
         ["START", "Process: Put the toy in the box", "Process: Close the lid", "Process: Wrap the box", "Process: Tie the ribbon", "Start / Stop: STOP"],
         scene="present", start=PRESENT["code"], without=["STOP"], symbols=["terminator"], done="The flowchart now has a START and a STOP."),
    draw("Your turn: put the steps in order",
         "<p>These steps are in the wrong order. Tap <strong>Run</strong> to see what happens. Then put them right.</p>"
         "<p>To change a box, tap the box. Then tap the right words.</p>",
         TEETH, "What do you need on the brush before you brush? What gets the foam out of your mouth at the end?",
         ["START", "Process: Put toothpaste on the brush", "Process: Brush your teeth", "Process: Rinse your mouth", "STOP"],
         scene="teeth", start=[TEETH[2], TEETH[1], TEETH[0]], symbols=["terminator", "process"], done="Now the steps are in the right order, and the teeth are clean."),
    remember(1, "You can now read a flowchart from START to STOP.")]},
]

TOAST_STEPS = ["Put the bread in the toaster", "Push the lever down", "Wait for the toast to pop up", "Spread the butter"]
TOAST = chart("Make toast", *TOAST_STEPS)
TOAST_WRONG = chart("Push the lever too soon", TOAST_STEPS[1], TOAST_STEPS[0], *TOAST_STEPS[2:])
SEED = chart("Plant a seed", "Fill a pot with soil", "Push a seed into the soil", "Water the soil")
LETTER = ["Write the letter", "Put it in an envelope", "Stick on a stamp", "Post it"]
CEREAL = {"name": "Make a bowl of cereal", "chart": by_hand(
    [("terminator", "START", 90, 26), ("process", "Get a bowl", 90, 210), ("process", "Pour in the cereal", 260, 210), ("process", "Add the milk", 260, 118), ("terminator", "STOP", 260, 26)],
    [(1, "bottom", 2, "top"), (2, "right", 3, "left"), (3, "top", 4, "bottom"), (4, "top", 5, "bottom")])}

def choose(ask, yes, no=()):
    return [f"IF {ask} THEN", *yes, *(["ELSE", *no] if no else []), "ENDIF"]


def until(ask, *steps):
    return ["REPEAT", *steps, f"UNTIL {ask}"]


RAINING, GREEN, CHEESE, EMPTY, CLEAN, OUT, BOILED = "Is it raining?", "Is the green man on?", "Do you want cheese?", "Is the bowl empty?", "Are the clothes clean?", "Are all the candles out?", "Has the water boiled?"
RAIN_CODE = choose(RAINING, ["Take an umbrella"], ["Wear a sun hat"])
RAIN = chart("Get ready to go out", *RAIN_CODE)
RAIN_WRONG = {"name": "Yes and No have changed places", "chart": laid_out("\n".join(RAIN_CODE), swap=RAINING)}
CROSS_CODE = choose(GREEN, ["Walk across"], ["Stay on the pavement"])
CROSS = chart("Cross the road", *CROSS_CODE)
DOG = chart("Open the garden gate", *choose("Is the dog inside?", ["Open the gate"], ["Keep the gate shut"]))
SANDWICH_CODE = ["Butter the bread", *choose(CHEESE, ["Add the cheese"], ["Add the tomato"]), "Put the top slice on"]
SANDWICH = chart("Make a sandwich", *SANDWICH_CODE)
CAT_CODE = [*choose(EMPTY, ["Fill the bowl"]), "Stroke the cat"]
CAT = chart("Look after the cat", *CAT_CODE)
CAT_WRONG = chart("The stroke is in the wrong place", *choose(EMPTY, ["Fill the bowl", "Stroke the cat"]))
BIKE = chart("Go for a bike ride", *choose("Is the tyre flat?", ["Pump up the tyre"]), "Put on your helmet", "Ride the bike")
WASH_CODE = [*until(CLEAN, "Wash the clothes"), "Hang them up"]
WASH = chart("Wash the clothes", *WASH_CODE)
TEA = chart("Make a cup of tea", "Fill the kettle", "Switch the kettle on", *until(BOILED, "Wait"), "Pour the water", "Drink the tea")
CANDLES_CODE = [*until(OUT, "Blow"), "Cut the cake"]
CANDLES = chart("Blow out the candles", *CANDLES_CODE)
CANDLES_WRONG = {"name": "Yes and No have changed places", "chart": laid_out("\n".join(CANDLES_CODE), swap=OUT)}
KNOCK = chart("Visit a friend", *until("Is the door open?", "Knock on the door"), "Say hello")
CLOTHES = ["Wake up", *until(CLEAN, "Look in the wardrobe"), "Get dressed"]
ROBOT_CODE = [*CLOTHES, *choose(RAINING, ["Take an umbrella"]), "Leave the house"]
GOODNIGHT = chart("Go to bed", "Put on your pyjamas", *choose("Is the light on?", ["Switch it off"]), *until("Are you asleep?", "Count a sheep"))
ALL = ("terminator", "process", "decision")
RAIN_CASES = {"When it is raining": {RAINING: ["yes"]}, "When it is not raining": {RAINING: ["no"]}}
YES_NO = {"Yes": ["yes"], "No": ["no"]}

LESSONS += [
 {"id": "symbols-and-arrows", "title": "Symbols and Arrows", "summary": "Meet the process symbol, put one step in each box, and learn to follow the arrows.", "steps": [
    learn("How do you make toast?",
          "<p>You put bread in the toaster. You push the lever down. You wait. Then you spread the butter.</p>"
          "<p>These are four things to <strong>do</strong>. In a flowchart, each thing to do goes in a rectangle. This symbol is called a <strong>process</strong>.</p><!--term-->",
          terms=[T["Process"]], image=img("process-symbol"), cheat=[{"code": "Rectangle", "say": "Process: something is done"}]),
    learn("Arrows show the way",
          "<p>The boxes need arrows between them. Without arrows, nobody knows which step comes next.</p><!--term-->"
          "<p>Look at the <strong>head</strong> of the arrow. It points to the next step. You never go backwards along an arrow.</p>",
          terms=[T["Flow line"]], image=img("flow-line"), cheat=[{"code": "Flow line", "say": "An arrow that shows the next step"}]),
    learn("One step in each box",
          "<p>Do not put a whole story in one box. Give each step its own box.</p>"
          "<ul><li>Small boxes are easy to read.</li><li>You can see the order.</li><li>You can find a mistake quickly.</li></ul>"
          "<p><strong>Tip:</strong> look for the word \u201cand\u201d. It often means that a box has two steps.</p>",
          image=img("one-step-in-each-box"), cheat=[{"code": "One box", "say": "One step"}]),
    learn("How to read the boxes",
          "<p>Begin each box with a doing word, such as put, push, wait or spread. Then it is easy to say in words.</p><!--flow-->"
          "<ol><li><strong>Start.</strong></li><li><strong>First,</strong> put the bread in the toaster.</li><li><strong>Then</strong> push the lever down.</li><li><strong>Then</strong> wait for the toast to pop up.</li><li><strong>Then</strong> spread the butter.</li><li><strong>Stop.</strong></li></ol>",
          chart=TOAST),
    learn("Worked example: from a story to a flowchart",
          "<p><strong>Story:</strong> You want to grow a sunflower. You fill a pot with soil, push a seed into the soil and water it.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it, one symbol at a time.</p>",
          grow=grow(SEED, "Every flowchart begins with START.", "Find the first thing to do: fill a pot. It is something to do, so draw a rectangle.",
                    "The story says \u201cpush a seed\u201d. This is a new step, so it gets a new box and a new arrow.", "Water comes last. If you water an empty pot, nothing grows.",
                    "There is nothing more to do. Draw one more arrow and write STOP.")),
    learn("Watch it run",
          "<p>Press <strong>Play</strong>. Each time the dot reaches a box, look at the picture.</p><!--flow-->"
          "<p><strong>What to notice:</strong> one box changes one thing. The next box does not begin until the dot gets there.</p>",
          watch=watch(TOAST, "toast")),
    quiz("Start at START and follow the arrows. Which step comes straight after \u201cGet a bowl\u201d?", ["Pour in the cereal", "Add the milk", "STOP", "START"], 1,
         "The arrow from \u201cGet a bowl\u201d points right, to \u201cPour in the cereal\u201d. Then the arrows go up! Follow the arrows, not the page.", chart=CEREAL),
    quiz("Look at this flowchart. The lever goes down before the bread goes in. What will happen?", ["The bread stays white", "The toast is ready sooner", "The flowchart puts the bread in first", "The toast is burnt"], 3,
         "The toaster heats up with nothing inside. The bread goes in too late. Now press Play and watch.", title="Predict, then run", watch=watch(TOAST_WRONG, "toast", wait=True)),
    quiz("One of these boxes breaks the rule \u201cone step in each box\u201d. Which one?", ["Open the bag and take out the book", "Open the bag", "Take out the book", "Read the first page"], 2,
         "It has two steps: open the bag, and take out the book. Each step needs its own box."),
    fill("Tap the words to finish each sentence.", ["A [[rectangle]] is a process symbol.", "In a process, something is [[done]].", "Put [[one]] step in each box.", "Follow the [[arrows]], not the page."], ["two", "asked"],
         "A process is a rectangle with one thing to do. The arrows join the boxes in the right order."),
    draw("Your turn: finish the flowchart",
         "<p>Two steps are missing. Nobody waits, and there is no butter!</p>"
         "<ol><li>Tap the box <strong>Push the lever down</strong>.</li><li>Tap <strong>Process</strong>. A new box goes under it, with its arrows.</li><li>Tap the right words for the new box.</li><li>Do the same for the last step.</li><li>Tap <strong>Run</strong>, then <strong>Submit</strong>.</li></ol>",
         TOAST_STEPS, "What do you do after you push the lever? You need hot toast before you use the butter.", scene="toast", start=TOAST_STEPS[:2], symbols=["process"], done="Four steps, four boxes. The toast is ready."),
    draw("Your turn: post a letter",
         "<p>Now draw a whole flowchart. The board is empty.</p>"
         "<p><strong>Story:</strong> You write a letter and put it in an envelope. You stick on a stamp. Then you post it.</p>"
         "<ol><li>Tap <strong>Start / Stop</strong> for START.</li><li>Tap <strong>Process</strong>, then tap its words. Do this for each step.</li><li>Tap <strong>Start / Stop</strong> again for STOP.</li></ol>",
         LETTER, "The stamp goes on the envelope, so you need the envelope first.", scene="letter", symbols=["terminator", "process"], done="You drew a whole flowchart, and the letter is on its way."),
    remember(2, "You can now draw a flowchart with START, processes, arrows and STOP.")]},

 {"id": "decisions", "title": "Decisions: Yes or No", "summary": "Use a diamond to ask a question, and choose the path for Yes or the path for No.", "steps": [
    learn("Do you need an umbrella?",
          "<p>You are going out. You look at the sky. If it is raining, you take an umbrella. If it is not, you wear a sun hat.</p>"
          "<p>You do not do the same thing every day. You ask a <strong>question</strong> first. In a flowchart, a question goes in a diamond. It is called a <strong>decision</strong>.</p><!--term-->",
          terms=[T["Decision"]], image=img("decision-symbol"), cheat=[{"code": "Diamond", "say": "Decision: a question with two answers"}, {"code": "Yes / No", "say": "One arrow for each answer"}]),
    learn("Ask a question with two answers",
          "<p>A decision has two arrows out: one for <strong>Yes</strong> and one for <strong>No</strong>. So the question must have only two answers.</p>"
          + rows(("Is it raining?", "Yes. The answer is Yes or No."), ("What is the weather?", "No. Sunny, windy, snowy: too many answers."), ("Is it cold?", "Yes. The answer is Yes or No."), heads=("Question", "Can it go in a diamond?")) +
          "<p><strong>Tip:</strong> begin the question with Is, Are, Do or Has.</p>", cheat=[{"code": "Is\u2026? Are\u2026?", "say": "Good first words for a decision"}]),
    learn("How to read a decision",
          "<p>When you get to a diamond, read the question and answer it. Then follow <strong>only one</strong> arrow.</p><!--flow-->"
          "<p>Say it in words:</p><ul><li><strong>Is it raining? If Yes,</strong> take an umbrella.</li><li><strong>If No,</strong> wear a sun hat.</li></ul>"
          "<p>Always read it two times: one time for Yes and one time for No.</p>", chart=RAIN),
    learn("Worked example: draw a decision",
          "<p><strong>Story:</strong> Your dog is in the garden or in the house. If the dog is inside, you open the gate. If not, you keep it shut.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(DOG, "Every flowchart begins with START.", "The word \u201cif\u201d tells you there is a question. Draw a diamond. Write a question with two answers.",
                    "What happens for Yes? Draw the Yes arrow and a box for this step.", "Go back to the diamond. Draw the No arrow and a box for the other step.", "Both boxes have an arrow to STOP. No path is left open.")),
    learn("Watch it run",
          "<p>Choose an answer. The flowchart runs with it. Then choose the other answer and watch again.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the green path changes. The box on the other path is never used.</p>",
          watch=watch(RAIN, "rain", YES_NO, pick="Is it raining?")),
    quiz("It is raining. Yes and No have changed places in this flowchart. What will happen?", ["You wear a sun hat and get wet", "You take an umbrella", "You take an umbrella and a sun hat", "The flowchart asks again"], 0,
         "The answer is Yes, and the Yes arrow goes to the sun hat. The labels on the arrows matter! Now press Play and watch.", title="Predict, then run", watch=watch(RAIN_WRONG, "rain", {"It is raining": ["yes"]}, wait=True)),
    quiz("The red man is on, so the green man is not. Which step does this flowchart do?", ["Stay on the pavement", "Walk across", "Both steps", "No step"], 1,
         "The answer to \u201cIs the green man on?\u201d is No. The No arrow goes to \u201cStay on the pavement\u201d. Press Play to see both answers.", title="Follow the path", watch=watch(CROSS, "crossing", {"No": ["no"], "Yes": ["yes"]}, pick="Is it on?", wait=True)),
    quiz("Which question can go in a decision symbol?", ["Is the shop open?", "What time is it?", "Which colour do you like?", "How old are you?"], 3,
         "\u201cIs the shop open?\u201d has only two answers: Yes and No. The other questions have many answers."),
    fill("Tap the words to finish each sentence.", ["A decision is a [[diamond]].", "It asks a [[question]].", "It has [[two]] arrows out.", "Label the arrows [[Yes]] and [[No]]."], ["rectangle", "one"],
         "A diamond, a question, two arrows and two labels. Now nobody can take the wrong path."),
    draw("Your turn: the missing path",
         "<p>This flowchart is not finished. It does not say what to do when it is <strong>not</strong> raining.</p>"
         "<ol><li>Tap the diamond.</li><li>Tap <strong>Process</strong>. The new box gets the No arrow.</li><li>Tap the right words.</li><li>Find <strong>Join an arrow to</strong> under the board. Choose STOP.</li><li>Tap <strong>Run</strong>, then <strong>Submit</strong>.</li></ol>",
         RAIN_CODE, "Tap the diamond first. After you add the box, it still needs an arrow to STOP.", scene="rain", start=laid_out("\n".join(RAIN_CODE)), without=["Wear a sun hat"], symbols=["process"], cases=RAIN_CASES, checks=["decision"], done="Now the flowchart is ready for rain and for sun."),
    draw("Your turn: cross the road",
         "<p>Draw the whole flowchart.</p><p><strong>Story:</strong> Is the green man on? If Yes, walk across. If No, stay on the pavement.</p>"
         "<ol><li>Add START, then a <strong>Decision</strong>.</li><li>Add the Yes step. Then tap the diamond again and add the No step.</li><li>Add STOP. Join <strong>both</strong> steps to it.</li></ol>",
         CROSS_CODE, "Add the Yes step first, because the first arrow is for Yes. Tap the diamond again before you add the No step.", scene="crossing", symbols=ALL,
         cases={"When the green man is on": {GREEN: ["yes"]}, "When the red man is on": {GREEN: ["no"]}}, checks=["decision"], done="Your flowchart is safe for Yes and for No."),
    remember(3, "You can now make a flowchart that chooses.")]},

 {"id": "paths-that-join", "title": "Paths That Join Again", "summary": "Some steps are done only on one path. Other steps are done every time. Learn how to join the paths again.", "steps": [
    learn("Cheese or tomato?",
          "<p>You make a sandwich. First you butter the bread. Then you choose: cheese or tomato. At the end, you put the top slice on.</p>"
          "<p>You use the butter and the top slice <strong>every time</strong>. Only the middle part changes. So the two paths split, and then they <strong>join again</strong>.</p>",
          image=img("paths-join", 516), cheat=[{"code": "Paths join", "say": "Two arrows go to the same step"}]),
    learn("How to read paths that join",
          "<p>Follow one path at a time, all the way to STOP.</p><!--flow-->"
          + rows(("Butter the bread", "Butter the bread"), ("Add the cheese", "Add the tomato"), ("Put the top slice on", "Put the top slice on"), heads=("If Yes", "If No")) +
          "<p>Look at the table. The first and last rows are the same. Only the middle row is different.</p>", chart=SANDWICH),
    learn("A path with no box",
          "<p>Sometimes there is nothing to do for No. Then the No arrow goes <strong>past</strong> the box and joins the path again.</p><!--flow-->"
          "<p>Say it in words:</p><ul><li><strong>If the bowl is empty,</strong> fill it.</li><li><strong>Then,</strong> every time, stroke the cat.</li></ul>",
          chart=CAT, cheat=[{"code": "No box", "say": "An arrow can go past a step"}]),
    learn("Worked example: draw paths that join",
          "<p><strong>Story:</strong> You want to ride your bike. If the tyre is flat, you pump it up. Then you put on your helmet and ride.</p>"
          "<p>Ask about each step: do I do it <strong>every time</strong>, or only <strong>sometimes</strong>?</p>",
          grow=grow(BIKE, "Every flowchart begins with START.", "\u201cIf the tyre is flat\u201d is a question. Draw a diamond.", "You pump up the tyre only sometimes. So this box goes on the Yes path.",
                    "You wear a helmet every time. So both paths join here: one arrow from the box, and the No arrow.", "You ride every time too. After the join, it is one path again.", "Both paths have now led on to STOP.")),
    learn("Watch it run",
          "<p>Choose Yes and watch. Then choose No.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the paths are different in the middle. The top slice goes on every time.</p>",
          watch=watch(SANDWICH, "sandwich", YES_NO, pick="Do you want cheese?")),
    learn("Watch a path with no box",
          "<p>Choose No. The dot goes past the box \u201cFill the bowl\u201d.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the cat gets a stroke every time. That box comes after the join.</p>",
          watch=watch(CAT, "cat", YES_NO, pick="Is the bowl empty?")),
    quiz("There is food in the bowl, so the answer is No. \u201cStroke the cat\u201d is on the Yes path in this flowchart. What will happen?", ["The cat gets no stroke", "The cat gets a stroke", "The bowl gets more food", "The flowchart never stops"], 2,
         "The No arrow goes straight to STOP. A step on the Yes path is done only for Yes. Now press Play and watch.", title="Predict, then run", watch=watch(CAT_WRONG, "cat", {"No": ["no"]}, pick="Is it empty?", wait=True)),
    quiz("Which step is done every time in this flowchart?", ["Put on your helmet", "Pump up the tyre", "Only the question", "No step is done every time"], 0,
         "\u201cPut on your helmet\u201d comes after the paths join. You get there for Yes and for No.", chart=BIKE),
    quiz("Sam draws a box on the No path. No arrow leaves the box. What is wrong?", ["The No path never gets to STOP", "The box must be a diamond", "A No path must be empty", "Nothing is wrong"], 3,
         "The flowchart gets stuck there. Both paths must lead on to STOP."),
    fill("Tap the words to finish each sentence.", ["Two paths can [[join]] again.", "A step after the join is done [[every time]].", "A step on one path is done only [[sometimes]].", "Both paths must lead on to [[STOP]]."], ["START", "never"],
         "Ask of each step: every time, or only sometimes? This tells you where the box goes."),
    draw("Your turn: find the mistake",
         "<p>Tap <strong>Run</strong> and answer <strong>No</strong>. The sandwich gets stuck! One arrow is missing.</p>"
         "<ol><li>Tap the box with no arrow out.</li><li>Find <strong>Join an arrow to</strong> under the board.</li><li>Choose the step that comes next.</li></ol>",
         SANDWICH_CODE, "Look at \u201cAdd the tomato\u201d. What do you do next? You do it every time.", scene="sandwich", start=laid_out("\n".join(SANDWICH_CODE), drop=("Add the tomato", "Put the top slice on")), symbols=["process"],
         cases={"With cheese": {CHEESE: ["yes"]}, "With tomato": {CHEESE: ["no"]}}, checks=["decision"], done="Both paths join, so every sandwich gets a top."),
    draw("Your turn: look after the cat",
         "<p>Draw the whole flowchart.</p><p><strong>Story:</strong> Is the bowl empty? If Yes, fill the bowl. Then stroke the cat, every time.</p>"
         "<ol><li>Add START, the diamond and the Yes step.</li><li>Add the step that is done every time, then STOP.</li><li>Tap the diamond. Join its No arrow to the step that is done every time.</li></ol>",
         CAT_CODE, "The No arrow does not go to STOP. It goes past one box and joins the path at \u201cStroke the cat\u201d.", scene="cat", symbols=ALL,
         cases={"When the bowl is empty": {EMPTY: ["yes"]}, "When the bowl is full": {EMPTY: ["no"]}}, checks=["decision"], done="The cat gets food when it needs it, and a stroke every time."),
    remember(4, "You can now split a path in two and join it again.")]},

 {"id": "do-it-again", "title": "Loops: Do It Again", "summary": "Use an arrow that goes back to do a step again and again, until the answer to a question is Yes.", "steps": [
    learn("Are the clothes clean?",
          "<p>You wash some very dirty clothes. You look at them. Are they clean? If not, you wash them again.</p>"
          "<p>You cannot know how many washes you need. So you do not draw ten boxes. You draw <strong>one</strong> box and an arrow that goes <strong>back</strong>. This is a <strong>loop</strong>.</p><!--term-->",
          terms=[T["Loop"]], image=img("loop-parts", 520), cheat=[{"code": "Loop", "say": "An arrow goes back to an earlier step"}]),
    learn("How to read a loop",
          "<p>Follow the arrows, as always. The No arrow takes you back up to a step that you know.</p><!--flow-->"
          "<p>Say it in words: \u201cWash the clothes <strong>until</strong> they are clean.\u201d</p>"
          + rows(("1", "Not clean", "No: go back"), ("2", "Not clean", "No: go back"), ("3", "Clean!", "Yes: go on"), heads=("Wash", "The clothes are", "Arrow")) +
          "<p>The answer can change, because each wash makes the clothes cleaner.</p>", chart=WASH, cheat=[{"code": "until", "say": "A word that often means a loop"}]),
    learn("Every loop needs a way out",
          "<p>What if the answer never changes? Then the loop never ends, and you wash clothes for ever!</p>"
          "<p>Check two things in every loop:</p><ol><li>One arrow goes <strong>back</strong>. This is the loop.</li><li>The other arrow goes <strong>on</strong>. This is the way out.</li></ol>"
          "<p>So a loop needs a decision. The question asks: \u201cIs it finished?\u201d</p>", cheat=[{"code": "Way out", "say": "The arrow that leaves the loop"}]),
    learn("Worked example: draw a loop",
          "<p><strong>Story:</strong> You visit a friend. You knock on the door until it is open. Then you say hello.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(KNOCK, "Every flowchart begins with START.", "What do you do again and again? You knock. Draw this step first.",
                    "\u201cUntil it is open\u201d gives you the question. For No, draw an arrow back to \u201cKnock on the door\u201d.", "For Yes, go on. This arrow is the way out of the loop.", "The visit has begun, so the flowchart can STOP.")),
    learn("Watch it run",
          "<p>First, watch clothes that need one wash. Then watch very dirty clothes.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the flowchart is the same. The loop runs one time or three times.</p>",
          watch=watch(WASH, "washing", {"1 wash": ["yes"], "3 washes": ["no", "no", "yes"]}, pick="Clean after")),
    learn("Watch a loop that waits",
          "<p>A kettle needs time. The flowchart waits, then asks again.</p><!--flow-->"
          "<p><strong>What to notice:</strong> only \u201cWait\u201d and the question are in the loop. You fill the kettle only one time.</p>",
          watch=watch(TEA, "tea", {"2 times": ["no", "yes"], "4 times": ["no", "no", "no", "yes"]}, pick="Wait")),
    quiz("Some candles still burn, so the answer is No. Yes and No have changed places in this flowchart. What will happen?", ["You cut the cake while candles burn", "You blow again", "You blow until every candle is out", "The candles go out"], 1,
         "The No arrow leaves the loop too early. It must go back to \u201cBlow\u201d. Now press Play and watch.", title="Predict, then run", watch=watch(CANDLES_WRONG, "candles", {"No": ["no"]}, wait=True)),
    quiz("You run this flowchart. The answers are No, No, Yes. How many times do you blow?", ["3", "1", "2", "4"], 2,
         "You blow before each question. There are three questions, so you blow three times. Press Play to count them.", title="Count the loops", watch=watch(CANDLES, "candles", {"No, No, Yes": ["no", "no", "yes"]}, wait=True)),
    quiz("Which arrow makes a loop?", ["An arrow that goes back to an earlier step", "An arrow that goes to STOP", "An arrow that leaves START", "An arrow that goes past a box"], 3,
         "A loop goes back, so the steps are done again."),
    fill("Tap the words to finish each sentence.", ["A loop does steps again and [[again]].", "One arrow goes [[back]] to an earlier step.", "Every loop needs a way [[out]].", "The word [[until]] often means a loop."], ["START", "never"],
         "Go back for No, go on for Yes. The question is the way out."),
    draw("Your turn: make the loop",
         "<p>These clothes get only one wash. The diamond has no arrow for <strong>No</strong>.</p>"
         "<ol><li>Tap the diamond.</li><li>Find <strong>Join an arrow to</strong> under the board.</li><li>Choose the step that you must do again.</li><li>Tap <strong>Run</strong>. Answer No a few times, then Yes.</li></ol>",
         WASH_CODE, "The clothes are not clean. Which step cleans them?", scene="washing", start=laid_out("\n".join(WASH_CODE), drop=(CLEAN, "Wash the clothes")), symbols=["process"],
         cases={"Clean after 1 wash": {CLEAN: ["yes"]}, "Clean after 3 washes": {CLEAN: ["no", "no", "yes"]}}, checks=["loop"], done="Your loop washes the clothes until they are clean."),
    draw("Your turn: birthday candles",
         "<p>Draw the whole flowchart.</p><p><strong>Story:</strong> Blow until all the candles are out. Then cut the cake.</p>"
         "<ol><li>Add START, the step you do again, and the diamond.</li><li>Add the step for Yes, then STOP.</li><li>Tap the diamond. Join its No arrow to the step you do again.</li></ol>",
         CANDLES_CODE, "The step comes first and the question comes after it. The No arrow goes back up.", scene="candles", symbols=ALL,
         cases={"Out after 1 blow": {OUT: ["yes"]}, "Out after 3 blows": {OUT: ["no", "no", "yes"]}}, checks=["decision", "loop"], done="Whoosh! Your loop stops at the right time."),
    remember(5, "You can now make a flowchart that repeats.")]},

 {"id": "robot-get-ready", "title": "Quiz and Project: Robot, Get Ready!", "summary": "Check what you know about symbols, decisions and loops. Then draw a flowchart that gets a robot ready for the day.", "steps": [
    learn("Read a longer flowchart",
          "<p>A long flowchart is made of small parts that you know. Look for them one at a time.</p>"
          + rows(("Something to do", "Rectangle: a process"), ("A question", "Diamond: a decision"), ("An arrow that goes past a box", "A step that is done only sometimes"), ("An arrow that goes back", "A loop"), heads=("You see", "It means")) +
          "<!--flow--><p>Find the No arrow that goes past a box. Then find the loop.</p>", chart=GOODNIGHT),
    quiz("What does a rectangle mean in a flowchart?", ["Something is done", "A question", "The flowchart starts", "The flowchart stops"], 2, "A rectangle is a process symbol. It has one step to do.", title="Question 1 of 8"),
    quiz("What must every decision have?", ["Two arrows out", "Two arrows in", "Two questions", "Two STOP symbols"], 0, "One arrow is for Yes and one is for No.", title="Question 2 of 8"),
    quiz("Which question can go in a diamond?", ["Are you hungry?", "What is for lunch?", "Where is my bag?", "Which bus is it?"], 3, "\u201cAre you hungry?\u201d has only two answers: Yes and No.", title="Question 3 of 8"),
    quiz("The light is off, so the answer to \u201cIs the light on?\u201d is No. Which step comes next?", ["Count a sheep", "Switch it off", "Put on your pyjamas", "STOP"], 1, "The No arrow goes past \u201cSwitch it off\u201d. The paths join at \u201cCount a sheep\u201d.", title="Question 4 of 8", chart=GOODNIGHT),
    quiz("Look at the same flowchart. The answers to \u201cAre you asleep?\u201d are No, No, No, Yes. How many sheep do you count?", ["4", "3", "1", "2"], 3, "You count a sheep before each question. There are four questions, so you count four sheep.", title="Question 5 of 8", chart=GOODNIGHT),
    true_false("A loop needs a way out.", True, "Without a way out, the steps go on for ever.", title="Question 6 of 8"),
    fill("Tap the words to name the symbols.", ["A symbol with round ends is a [[terminator]].", "A rectangle is a [[process]].", "A diamond is a [[decision]].", "An arrow is a [[flow line]]."], ["loop", "story"],
         "These are the four symbols of this section.", title="Question 7 of 8: fill in the blanks"),
    fill("Tap the words to finish each sentence.", ["Steps in order that do a job are an [[algorithm]].", "A step after two paths join is done [[every time]].", "Steps that are done again and again are a [[loop]]."], ["arrow", "never"],
         "These three ideas are in every program you will ever write.", title="Question 8 of 8: fill in the blanks"),
    learn("Project: plan the robot's morning",
          "<p>A robot does <strong>exactly</strong> what its flowchart says. It cannot guess! Forget the umbrella, and it gets rusty.</p>"
          "<p><strong>Story:</strong> The robot wakes up. It looks in the wardrobe until the clothes are clean. It gets dressed. If it is raining, it takes an umbrella. Then it leaves the house.</p>"
          + rows(("Wake up", "Something to do", "Process"), ("Look in the wardrobe <strong>until</strong> the clothes are clean", "Do it again", "Process, decision and an arrow back"), ("Get dressed", "Something to do", "Process"),
                 ("<strong>If</strong> it is raining, take an umbrella", "Only sometimes", "Decision and process"), ("Leave the house", "Every time", "Process"), heads=("Story", "What kind?", "Symbols")) +
          "<p>You will draw it in two parts.</p>", project=True),
    draw("Project 1 of 2: clean clothes",
         "<p>Draw the first part of the robot's morning.</p>"
         "<ul><li>Wake up.</li><li>Look in the wardrobe <strong>until</strong> the clothes are clean.</li><li>Get dressed.</li></ul>"
         "<p>Run it with dirty clothes too. The robot must look again.</p>",
         CLOTHES, "\u201cUntil\u201d means a loop. For No, the arrow goes back to \u201cLook in the wardrobe\u201d.", scene="robot", symbols=ALL,
         cases={"Clean clothes first time": {CLEAN: ["yes"]}, "Clean clothes on the third look": {CLEAN: ["no", "no", "yes"]}}, checks=["loop"], done="The robot is dressed in clean clothes. Now for the weather.", project=True),
    draw("Project 2 of 2: ready for the rain",
         "<p>The first part is on the board. Now finish the morning.</p>"
         "<ul><li><strong>If</strong> it is raining, take an umbrella.</li><li>Leave the house, every time.</li><li>STOP.</li></ul>"
         "<p>Tap <strong>Get dressed</strong> to begin. Then follow every path with your finger before you submit.</p>",
         ROBOT_CODE, "Add the diamond, the umbrella, \u201cLeave the house\u201d and STOP. Then join the No arrow to \u201cLeave the house\u201d.", scene="robot", start=CLOTHES, without=["STOP"], symbols=ALL,
         cases={"Clean clothes, and rain": {CLEAN: ["yes"], RAINING: ["yes"]}, "Clean clothes, no rain": {CLEAN: ["yes"], RAINING: ["no"]}, "Dirty clothes two times, and rain": {CLEAN: ["no", "no", "yes"], RAINING: ["yes"]}, "Dirty clothes two times, no rain": {CLEAN: ["no", "no", "yes"], RAINING: ["no"]}},
         checks=["decision", "loop"], done="Beep, beep! The robot is ready on every path.", project=True),
    remember(6, "You finished Section 1. You can draw steps, decisions and loops. Next, you will make flowcharts that work with numbers and words.")]},
]

if __name__ == "__main__":
    save(1, LESSONS)
