"""Makes the printable worksheet and answers for a section of Flowcharts Basic (files/flowchart-course/section-N-worksheet.pdf and -answers.pdf, A4), printed by Chrome
with Playwright. Run: python3 scripts/make_flowchart_worksheets.py. The same list also makes the online worksheet (content/flowchart-course/worksheet-N.json, shown on
the notes page by js/flowchart-course.js, part 5), so all three always match. In options and words the right answer comes first; both versions show them from A to Z."""
import json
import subprocess
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright   # noqa: E402
from make_flowchart_section1 import FC, ALL, chart, choose, draw, until   # noqa: E402
from make_flowchart_section2 import IO, io_chart, program   # noqa: E402
from make_flowchart_section3 import laid_out, out   # noqa: E402
from make_logic_worksheets import CSS, line   # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FILES = ROOT / "files" / "flowchart-course"
CROSS, HUNGRY, DOOR = "Is the shop open?", "Is the bird hungry?", "Is the balloon big?"


def story(text, code, cases, *checks):
    d = draw("", "", code, "", symbols=ALL, cases=cases, checks=checks)
    return {"text": text, "flow": d["flow"], "checks": [c["type"] for c in d["checks"]]}


def decides(text, code, cases, *extra):      # a program with a decision to draw
    return sums(text, code, cases, *extra, symbols=("terminator", "input", "output", "decision"), checks=["decision"])


def repeats(text, code, cases, *extra):      # a program with a loop to draw
    return sums(text, code, cases, *extra, symbols=("terminator", "input", "output", "process", "decision"), checks=["decision", "loop"])


def numbered(name, code):      # a finished program with (1), (2) and so on in place of the words
    c = laid_out("\n".join(code))
    for k, s in enumerate([s for s in c["shapes"] if s["type"] != "terminator"], 1):
        s["text"] = f"({k})"
    return {"name": name, "chart": c}


def sums(text, code, cases, *extra, symbols=IO, checks=()):      # a program to draw
    d = program("", "", code, "", cases, symbols=symbols, extra=extra, checks=checks)
    return {"text": text, "flow": d["flow"], "checks": [c["type"] for c in d["checks"]]}


SHEETS = {1: {
    "symbols": ["decision", "terminator", "process"],
    "order": {"text": "You want to eat an orange. Which step is first? Write a number for each step.",
              "steps": ["Pick an orange", "Peel the orange", "Eat the orange", "Wash your sticky hands"],
              "shown": ["Eat the orange", "Wash your sticky hands", "Pick an orange", "Peel the orange"]},
    "follow": {**chart("Go to the shop", "Walk to the shop", *choose(CROSS, ["Buy some milk"], ["Look at the sign"]), *until("Are you home?", "Walk on")),
               "asks": [["The shop is open. What do you do straight after the first question?", ["Buy some milk", "Look at the sign", "Walk on"]],
                        ["The shop is not open. Which step do you never do?", ["Buy some milk", "Look at the sign", "Walk on"]],
                        ["The answers to \u201cAre you home?\u201d are No, No, Yes. How many times do you walk on?", ["3 times", "1 time", "2 times"]]]},
    "words": [["A question goes in a", ".", ["decision", "process", "terminator"]],
              ["Put", "step in each box.", ["one", "two", "every"]],
              ["Both paths must lead on to", ".", ["STOP", "START", "a loop"]],
              ["An arrow that goes back to an earlier step makes a", ".", ["loop", "question", "symbol"]]],
    "gaps": {**chart("Feed the bird", "(1)", *choose("(2)?", ["(3)"]), "(4)"), "text": "Every day, you open the cage. If the bird is hungry, you give it seeds. Then you close the cage. Which words go in each symbol?",
             "right": ["Open the cage", HUNGRY, "Give it seeds", "Close the cage"], "extra": []},
    "draw": [story("Is the bin full? If Yes, empty the bin. Then wash your hands, every time.", [*choose("Is the bin full?", ["Empty the bin"]), "Wash your hands"],
                   {"When the bin is full": {"Is the bin full?": ["yes"]}, "When the bin is not full": {"Is the bin full?": ["no"]}}, "decision"),
             story("Blow into the balloon until it is big. Then tie a knot.", [*until(DOOR, "Blow into the balloon"), "Tie a knot"],
                   {"Big after 1 blow": {DOOR: ["yes"]}, "Big after 3 blows": {DOOR: ["no", "no", "yes"]}}, "loop")],
    "mistake": {"text": "Ella draws a loop: \u201cEat a grape. Is the bowl empty?\u201d Her Yes arrow and her No arrow both go back to \u201cEat a grape\u201d. What is wrong?",
                "options": ["The loop has no way out. The Yes arrow must go on to the next step.", "A loop must not have a question. She must take the diamond away.", "The arrows must go back to START. Then the flowchart begins again.", "Nothing is wrong. She eats grapes until the bowl is empty."]}},
 2: {
    "symbols": ["io", "process", "terminator"],
    "order": {"text": "A program works out the cost of some ice creams. One ice cream costs 2 dollars. Which step is first? Write a number for each step.",
              "steps": ["START", "INPUT Cones", "Cost ← Cones * 2", "OUTPUT Cost", "STOP"],
              "shown": ["Cost ← Cones * 2", "STOP", "INPUT Cones", "START", "OUTPUT Cost"]},
    "follow": {**chart("A program with two inputs", "INPUT Days", "INPUT Pages", "Total ← Days * Pages", 'OUTPUT "Pages: ", Total'),
               "asks": [["Days is 5 and Pages is 10. What does the screen show?", ["Pages: 50", "Pages: 15", "Pages: Total"]],
                        ["Days is 7 and Pages is 1. What is in the variable Total at the end?", ["7", "8", "71"]],
                        ["What is the purpose of this flowchart?", ["It works out how many pages you read", "It inputs two numbers", "It works out how many days are in a week"]]]},
    "words": [["A named box that keeps a value is a", ".", ["variable", "bug", "program"]],
              ["The sign for divide is", ".", ["/", "*", "-"]],
              ["Text in an output goes in", ".", ["speech marks", "brackets", "a rectangle"]],
              ["A mistake in a program is a", ".", ["bug", "test", "value"]]],
    "gaps": {**io_chart(("terminator", "START"), ("io", "(1)"), ("process", "(2)"), ("io", "(3)"), ("terminator", "STOP"), name="Wheels"), "text": "One car has 4 wheels. A program asks how many cars there are. It works out the number of wheels and shows it. Which words go in each symbol?",
             "right": ["INPUT Cars", "Wheels ← Cars * 4", "OUTPUT Wheels"], "extra": []},
    "draw": [sums("Type the number of tables. Each table has 6 chairs. Show how many chairs there are.", ["INPUT Tables", "Chairs ← Tables * 6", "OUTPUT Chairs"], [([1], [6]), ([3], [18]), ([10], [60])], "Chairs ← Tables + 6"),
             sums("Type the number of balloons. Then type the number of children. Show how many balloons each child gets.", ["INPUT Balloons", "INPUT Children", "Each ← Balloons / Children", "OUTPUT Each"], [([12, 3], [4]), ([20, 4], [5]), ([7, 1], [7])], "Each ← Children / Balloons")],
    "mistake": {"text": "Omar draws START, then \u201cTotal ← Apples + Pears\u201d, then \u201cINPUT Apples\u201d, then \u201cINPUT Pears\u201d, then \u201cOUTPUT Total\u201d, then STOP. What is wrong?",
                "options": ["The sum comes too early. Apples and Pears have no values yet, so the inputs must come first.", "OUTPUT Total must come before the sum. Then the screen shows the answer sooner.", "There are two inputs. A program can have only one input.", "Nothing is wrong. The order of the symbols does not matter."]}},
 3: {
    "symbols": ["decision", "io", "terminator"],
    "order": {"text": "A program checks if a parcel is too heavy for the post. Every parcel in this story is too heavy. Which step is first? Write a number for each step.",
              "steps": ["START", "INPUT Weight", "Weight > 30?", 'OUTPUT "Too heavy"', "STOP"],
              "shown": ['OUTPUT "Too heavy"', "Weight > 30?", "START", "STOP", "INPUT Weight"]},
    "follow": {**chart("Weather clothes", "INPUT Rain", *choose("Rain > 20?", out("Stay in"), choose("Rain > 0?", out("Umbrella"), out("Sunglasses")))),
               "asks": [["Rain is 0. What does the screen show?", ["Sunglasses", "Umbrella", "Stay in"]],
                        ["Rain is 20. What does the screen show?", ["Umbrella", "Stay in", "Sunglasses"]],
                        ["Rain is 21. How many questions does the program ask?", ["1", "2", "0"]]]},
    "words": [["A question that is true or false is a", ".", ["condition", "range", "process"]],
              ["The sign for \u201cmore than or equal to\u201d is", ".", [">=", "<=", "<>"]],
              ["When both conditions must be true, join them with", ".", ["AND", "OR", "STOP"]],
              ["To test Age >= 16, use 16 and", ".", ["15", "0", "100"]]],
    "gaps": {**numbered("Water the garden", ["INPUT Rain", *choose("Rain < 5?", out("Water"), out("Wait"))]), "text": "You type how much rain there was. Under 5, the program shows: Water. If not, it shows: Wait. Which words go in each symbol?",
             "right": ["INPUT Rain", "Rain < 5?", *out("Water"), *out("Wait")], "extra": []},
    "draw": [decides("Type how many friends come. A boat holds 6 people. If there are more than 6, show: Take two boats. If not, show: Take one boat.", ["INPUT Friends", *choose("Friends > 6?", out("Take two boats"), out("Take one boat"))],
                     [([7], ["Take two boats"]), ([6], ["Take one boat"]), ([2], ["Take one boat"])], "Friends >= 6?"),
             decides("Type an age. The youth ticket is for ages 13 to 17. Show: Youth ticket. For all other ages, show: Other ticket.", ["INPUT Age", *choose("Age >= 13 AND Age <= 17?", out("Youth ticket"), out("Other ticket"))],
                     [([13], ["Youth ticket"]), ([12], ["Other ticket"]), ([17], ["Youth ticket"]), ([18], ["Other ticket"])], "Age >= 13 OR Age <= 17?")],
    "mistake": {"text": "The rule is: you must be 18 or older to drive. Nora writes the condition Age > 18. She tests it with 10 and 30, and both answers are right. What is wrong?",
                "options": ["A person who is 18 gets No. The sign must be >=, and she must test 17 and 18.", "The sign must be <. Then older people can drive.", "She must use two diamonds, because she has two tests.", "Nothing is wrong. Both of her tests are right."]}},
 4: {
    "symbols": ["process", "decision", "io"],
    "order": {"text": "A program counts from 1 to 3 and then stops. Put the symbols in the order that you meet them for the first time. Write a number for each one.",
              "steps": ["Count ← 1", "OUTPUT Count", "Count ← Count + 1", "Count > 3?"],
              "shown": ["Count > 3?", "Count ← 1", "Count ← Count + 1", "OUTPUT Count"]},
    "follow": {**chart("Add until it is more than 10", "Total ← 0", *until("Total > 10?", "INPUT Number", "Total ← Total + Number"), "OUTPUT Total"),
               "asks": [["You type 5, 2 and 4. What does the screen show?", ["11", "4", "7"]],
                        ["You type 12 first. How many times does the program ask for a number?", ["1", "2", "12"]],
                        ["You type 5 and then 5. What does the program do next?", ["It asks for another number", "It shows 10", "It stops"]]]},
    "words": [["A variable that adds the same number each time is a", ".", ["counter", "condition", "terminator"]],
              ["Set a total to", "before the loop.", ["0", "1", "10"]],
              ["A loop that never stops is an", "loop.", ["infinite", "indent", "input"]],
              ["A table that shows how variables change is a", ".", ["trace table", "times table", "flowchart"]]],
    "gaps": {**numbered("A secret number", [*until("Guess = 9?", "INPUT Guess"), *out("You win")]), "text": "The secret number is 9. The program asks for a guess until it is 9. Then it shows: You win. Which words go in each symbol?",
             "right": ["INPUT Guess", "Guess = 9?", *out("You win")], "extra": []},
    "draw": [repeats("Type a number. Count down from this number to 1. Then show: Go.", ["INPUT Count", *until("Count = 0?", "OUTPUT Count", "Count ← Count - 1"), *out("Go")], [([3], [3, 2, 1, "Go"]), ([1], [1, "Go"]), ([4], [4, 3, 2, 1, "Go"])], "Count ← Count + 1"),
             repeats("Type how many minutes you read each day. Type 0 to finish. Show the total.", ["Total ← 0", *until("Minutes = 0?", "INPUT Minutes", "Total ← Total + Minutes"), "OUTPUT Total"], [([10, 20, 0], [30]), ([15, 0], [15]), ([5, 5, 5, 0], [15])], "Total ← Minutes")],
    "mistake": {"text": "Leo wants to add up his points. In his loop he has \u201cTotal ← 0\u201d, then \u201cINPUT Points\u201d, then \u201cTotal ← Total + Points\u201d. He types 5, 3 and 0. The screen shows 0, not 8. What is wrong?",
                "options": ["Total goes back to 0 each time round the loop. This box must be before the loop.", "He must type 0 first. Then the total can begin.", "The output must be inside the loop. Then the screen shows 8.", "Nothing is wrong. 5 + 3 + 0 is 0."]}}}


def picture(spec, width=None):
    """A flowchart (or one empty symbol) as SVG, from js/flowchart-core.js."""
    js = "const F=require('./js/flowchart-core.js'),s=JSON.parse(process.argv[1]);console.log(F.toSvg(s.type?{words:['Yes','No'],shapes:[{id:1,type:s.type,text:'',x:200,y:26}],lines:[]}:s.chart||F.fromPseudocode(s.code)))"
    svg = subprocess.run(["node", "-e", js, json.dumps(spec)], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return svg.replace("<svg ", f'<svg style="width:{width};height:auto;max-width:100%" ', 1) if width else svg


def options(o, done):
    return "".join(f'<div class="opt{" yes" if done and t == o[0] else ""}">{escape(t)}</div>' for t in sorted(o))


def tree_html(q, done):      # Flowcharts Advanced: a structure diagram with (1), (2) and so on in some boxes
    box = lambda t: f'<div class="tb">{escape(t)}</div>'   # noqa: E731
    kids = q["tree"]["root"]["kids"]
    lines = "".join(f'<div class="row"><b>({k})</b> {line(w, done, "9rem")}</div>' for k, w in enumerate(q["tree"]["right"], 1))
    return (f'<h2>6. Finish the structure diagram</h2><p>{q["tree"]["text"]}</p><div class="tt">{box(q["tree"]["root"]["t"])}</div><div class="tr">'
            + "".join(f'<div class="tc">{box(k["t"])}<div class="tl">{"".join(box(x["t"]) for x in k["kids"])}</div></div>' for k in kids)
            + f'</div><p>Words to use: {", ".join(sorted(q["tree"]["right"] + q["tree"].get("extra", [])))}</p><div class="pair" style="grid-template-columns:1fr 1fr 1fr">{lines}</div>')


def sheet_html(q, done):
    names = {"terminator": "Terminator", "process": "Process", "decision": "Decision", "io": "Input / output", "subroutine": "Subroutine"}
    symbols = "".join(f'<div class="cell"><b>{"abc"[k]}</b>{picture({"type": s})}{line(names[s], done, "70%")}</div>' for k, s in enumerate(q["symbols"]))
    order = "".join(f'<div class="row">{line(str(q["order"]["steps"].index(s) + 1), done, "2.6rem")} {s}</div>' for s in q["order"]["shown"])
    asks = "".join(f'<div class="ask"><p><b>{"abc"[k]}</b> {a}</p>{options(o, done)}</div>' for k, (a, o) in enumerate(q["follow"]["asks"]))
    words = "".join(f'<li>{a} {line(o[0], done, "8rem")}{" " if b[0].isalpha() else ""}{b}</li>' for a, b, o in q["words"])
    gaps = "".join(f'<div class="row"><b>({k})</b> {line(w, done, "14rem")}</div>' for k, w in enumerate(q["gaps"]["right"], 1))
    draws = "".join(f'<div class="cell"><p><b>{"ab"[k]}</b> {d["text"]}</p><div class="board">{picture({"code": d["flow"]["answer"]}, "auto") if done else "<small>Draw the flowchart here.</small>"}</div></div>' for k, d in enumerate(q["draw"]))
    wide = q["follow"]["code"].count("ENDIF") > 1      # two decisions side by side
    tall = ("UNTIL" in q["follow"]["code"] or "FOR " in q["follow"]["code"]) and "OUTPUT" in q["follow"]["code"]      # a program with a loop is long: smaller, so the sheet stays 3 pages
    return f'''<h2>1. Name each symbol</h2><div class="three">{symbols}</div>
<h2>2. Put the steps in order</h2><p>{q["order"]["text"]}</p><div class="pair">{order}</div>
<h2>3. Follow the flowchart. Circle the right answer</h2><div class="side"{' style="grid-template-columns:350px 1fr"' if wide else ""}><div>{picture(q["follow"], "345px" if wide else "136px" if tall else "168px" if q.get("tree") else "262px")}</div><div>{asks}</div></div>
<h2 class="new">4. Finish the sentences</h2><p>Words to use: {", ".join(sorted(w[2][0] for w in q["words"]))}</p><ol type="a">{words}</ol>
<h2>5. Finish the flowchart</h2><p>{q["gaps"]["text"]}</p><div class="side"><div>{picture(q["gaps"], "112px" if q.get("tree") else "230px")}</div><div><p>Words to use: {", ".join(sorted(q["gaps"]["right"]))}</p>{gaps}</div></div>{tree_html(q, done) if q.get("tree") else ""}
<h2 class="new">{7 if q.get("tree") else 6}. Read the story. Draw the flowchart</h2><div class="two">{draws}</div>
<h2>{8 if q.get("tree") else 7}. Find the mistake</h2><p>{q["mistake"]["text"]}</p>{line(q["mistake"]["options"][0] if done else "", done)}{"" if done else line("", False)}'''


MORE = '''.side{display:grid;grid-template-columns:320px 1fr;gap:18px;align-items:start}.ask{margin:0 0 14px}.ask p{margin:0 0 4px}.row{margin:0 0 12px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:0 20px}
.two .cell p{min-height:4.4em;margin:0 0 8px}.board{border:1.5px solid #9ca3af;border-radius:6px;height:560px;padding:8px;box-sizing:border-box;text-align:center}.board svg{max-height:540px}.board small{display:block;text-align:left}.opt{width:auto}.yes{width:max-content;max-width:100%}
.tb{border:1.5px solid #0f766e;border-radius:3px;padding:5px 6px;text-align:center;min-height:1.2em}.tt{width:12rem;margin:0 auto 10px;position:relative}.tt::after,.tc::before{content:"";position:absolute;left:50%;top:-10px;height:10px;border-left:1.5px solid #475569}.tt::after{top:100%}.tc{position:relative}.tr{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;border-top:1.5px solid #475569;padding-top:10px}.tl{border-left:1.5px solid #475569;margin:0 0 0 10px;padding:8px 0 0 10px;display:grid;gap:8px}'''


def page(number, title, body, done, course="Flowcharts Basic"):
    kind = "Answers" if done else "Worksheet"
    name = "" if done else '<div class="top"><div>Name: <span class="line" style="width:16rem">&nbsp;</span></div><div>Date: <span class="line" style="width:9rem">&nbsp;</span></div></div>'
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{course}, Section {number}: {title}. {kind}</title><style>{CSS}{MORE}</style></head><body>'
            f'<h1>Section {number}: {title}. {kind}</h1><div>{course}</div>{name}{body}<p class="foot">Compute Lounge, computelounge.com</p></body></html>')


if __name__ == "__main__":
    FILES.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        g = b.new_page()
        for number, title in ((1, "Everyday Flowcharts"), (2, "Your First Programs"), (3, "Programs That Decide"), (4, "Programs That Repeat")):
            (FC / f"worksheet-{number}.json").write_text(json.dumps(SHEETS[number], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            for done, end in ((False, "worksheet"), (True, "answers")):
                g.set_content(page(number, title, sheet_html(SHEETS[number], done), done))
                g.pdf(path=str(FILES / f"section-{number}-{end}.pdf"), prefer_css_page_size=True, print_background=True, tagged=True)
                print("wrote", f"section-{number}-{end}.pdf")
        b.close()
