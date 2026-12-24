"""Builds content/flowchart-course/section-1.json (Flowcharts Basic, Section 1 Everyday Flowcharts). Run: python3 scripts/make_flowchart_section1.py
Pictures: node scripts/make_flowchart_diagrams.js. Tests: node scripts/test_flowchart_course.js (every starter fails, every answer passes).

Later sections: from make_flowchart_section1 import learn, quiz, true_false, fill, watch, grow, chart, draw, remember, save.
Key words, Remember boxes and the project were approved by Mark (claude/flowchart-course-plan.md, section 8). Quiz options list the right answer
first; "pos" (0 = A) sets the letter it is shown at. ask, options, explain, hint and label are plain text; html may hold tags.
Explain every idea in the order of section 5 of the plan, before any task: story and key word, labelled picture, how to say it, worked example, animation.
Wording: for an 11-year-old, one idea in each sentence, and always the same words: symbol, arrow, step, process, decision, loop."""
import json
import re
from pathlib import Path

FC = Path(__file__).resolve().parent.parent / "content" / "flowchart-course"

T = {
    "Algorithm": {"word": "Algorithm", "say": "Steps in order that do a job.", "eg": "A recipe"},
    "Flowchart": {"word": "Flowchart", "say": "A picture of an algorithm, made of symbols and arrows.", "eg": "START, steps, STOP"},
    "Terminator": {"word": "Terminator", "say": "The rounded symbol that starts or stops a flowchart.", "eg": "START"},
}
REM = {
    1: ["Every flowchart has one START and at least one STOP.", "The order of the steps matters."],
}
ALT = {
    "present-steps": "Four numbered pictures with arrows between them. 1, Put the toy in the box: a teddy goes into an open box. 2, Close the lid: the box is shut. 3, Wrap the box: it has blue paper with yellow dots. 4, Tie the ribbon: it has a big red bow.",
    "flowchart-parts": "A small flowchart with a label for each part. START: begin here. An arrow: go to the next step. A box, Close the lid: do this step. STOP: the job is finished.",
    "terminator-symbol": "Two terminator symbols, START and STOP, with labels. They have round ends. An arrow goes out of START. An arrow goes into STOP. No arrow goes out of STOP.",
}
NAMES = {"terminator": "Start / Stop", "process": "Process", "decision": "Decision"}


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


def watch(spec, scene=None, tries=None, pick="Try", **more):
    """The animation. tries: {"Yes": ["yes"]} for everyday questions. Leave it out when there is only one way through."""
    return {**spec, "pick": pick, "tries": [{"label": k, "ask": v} for k, v in (tries or {"Run": []}).items()], **({"scene": scene} if scene else {}), **more}


def grow(spec, *why):
    return {**spec, "why": list(why)}


def draw(title, html, answer, hint, solution, scene=None, start=None, symbols=("terminator", "process"), cases=None, checks=(), extra=(), done=None, **more):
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
    return {"type": "code", "title": title, "html": html, "flow": flow, "checks": listed, "hint": hint, "solution": solution, **({"done": done} if done else {}), **more}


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
            for sentence in re.split(r"(?<=[.?!:])\s+|</p>|</li>|<br>", part):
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

if __name__ == "__main__":
    save(1, LESSONS)
