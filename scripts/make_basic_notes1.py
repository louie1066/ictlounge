"""Builds content/basic-course/notes-1.json (Section 1 notes; cards, alt text and Remember points come from make_basic_section1.py).
Run: python3 scripts/make_basic_notes1.py. Later sections: from make_basic_notes1 import terms, im, task, save_notes."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_basic_section1 import T, ALT, REM, BC, L   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"], **{k: T[n][k] for k in ("eg", "mark") if k in T[n]}} for n in names]


def im(name):
    return {"src": f"basic-course/{name}.svg", "alt": ALT[name]}


def task(level, title, text, start, end, *explain):
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": start, "solution": end,
            "explain": '<ul class="pc-points">' + "".join(f"<li>{e}</li>" for e in explain) + "</ul>"}


concepts = [
 {"id": "what-basic-is", "lesson": "where-basic-came-from", "title": "What BASIC is",
  "intro": "<p><strong>BASIC</strong> is a programming language made for beginners. John Kemeny and Thomas Kurtz made it at Dartmouth College in the USA, and the first program ran on 1 May 1964. "
           "In the 1980s, home computers such as the ZX Spectrum were ready for BASIC as soon as you switched them on, so many people learned to code at home. "
           "Most new programs today use other languages, but the ideas are the same.</p>",
  "terms": terms("Program", "BASIC", "Home computer"),
  "steps": ["You write a <strong>program</strong>: a list of numbered lines.", "You start it. The computer follows the lines one by one.", "The result shows on the <strong>screen</strong>.",
            "If BASIC finds a mistake, it stops and tells you the line. You fix the line and run the program again."],
  "images": [im("basic-timeline"), im("home-computer-1982")],
  "example": {"title": "a program from 1964", "intro": "<p>This was line 10 of the first BASIC program. Click <strong>Try it</strong>, then press <strong>▶ Run</strong>.</p>", "code": L("10 PRINT 2+2"),
              "explain": ["<code>10</code> is the line number.", "<code>PRINT</code> means: show this on the screen.", "<code>2+2</code> is a sum, so BASIC works it out. The screen shows 4."]},
  "mistakes": [{"wrong": "PRINT 2+2", "why": "In the code box, every line needs a line number. Without one, BASIC does not know where the line belongs.", "right": "10 PRINT 2+2"}],
  "practice": [task("Easy", "Take away", "Change the program so that it works out <strong>100-37</strong>.", L("10 PRINT 2+2"), L("10 PRINT 100-37"), "The minus sign takes away.", "The screen shows 63."),
               task("Medium", "How old is BASIC?", "BASIC started in 1964. Work out how old it was in <strong>1982</strong>.", L("10 PRINT"), L("10 PRINT 1982-1964"), "Take the first year away from the later one.", "The screen shows 18."),
               task("Challenge", "Three numbers", "A player scores 120, then 45, then 85. Show the <strong>total</strong> with one line of BASIC.", L("10 PRINT 120"), L("10 PRINT 120+45+85"), "You can add as many numbers as you like in one sum.", "The screen shows 250.")],
  "remember": REM[1]},
 {"id": "print-and-run", "lesson": "your-first-program", "title": "PRINT and RUN",
  "intro": "<p><code>PRINT</code> shows text and numbers. <code>RUN</code> starts the program. On this site, the <strong>▶ Run</strong> button types <code>RUN</code> for you.</p>",
  "terms": terms("PRINT", "RUN"),
  "steps": ["Type a line number and <code>PRINT</code>.", "For <strong>text</strong>, put quote marks at the start and at the end: <code>\"Hello\"</code>.", "For a <strong>sum</strong>, use no quote marks: <code>50+70</code>.",
            "Press <strong>▶ Run</strong>. Each <code>PRINT</code> starts on a new row."],
  "images": [im("print-parts"), im("quotes-or-sum")],
  "example": {"title": "text and a sum", "intro": "<p>Two lines that look almost the same, with different results.</p>", "code": L('10 PRINT "50+70"', "20 PRINT 50+70"),
              "explain": ["Line 10 has quote marks, so the screen shows <strong>50+70</strong>.", "Line 20 has none, so BASIC works it out and shows <strong>120</strong>."]},
  "mistakes": [{"wrong": "10 PRINT Hello", "why": "Without quote marks, BASIC thinks Hello is the name of something it has stored. It cannot find it, so it stops.", "right": '10 PRINT "Hello"'},
               {"wrong": '10 PRINT "Hello', "why": "Text needs a quote mark at both ends.", "right": '10 PRINT "Hello"'},
               {"wrong": '10 PRNT "Hello"', "why": "Commands must be spelled exactly right. Small letters are fine: <code>print</code> works too.", "right": '10 PRINT "Hello"'}],
  "practice": [task("Easy", "Your favourite food", "Show the name of your favourite food.", L("10 PRINT"), L('10 PRINT "Pizza"'), "The text goes inside quote marks."),
               task("Medium", "Fix two lines", "This program should show Lives, then 3. Find the <strong>two</strong> mistakes.", L('10 PRINT "Lives', "20 PRIN 3"), L('10 PRINT "Lives"', "20 PRINT 3"), "Line 10 needs a second quote mark.", "Line 20 has a spelling mistake in PRINT.", "A number needs no quote marks."),
               task("Challenge", "Show the sum and the answer", "Show the text <strong>12+30 is</strong> on one row, and the answer on the next row. BASIC must work out the answer.", L("10 PRINT"), L('10 PRINT "12+30 is"', "20 PRINT 12+30"), "Line 10 is text, so it has quote marks.", "Line 20 is a sum, so BASIC shows 42.")],
  "remember": REM[2]},
 {"id": "line-numbers-notes", "lesson": "line-numbers", "title": "Line numbers",
  "intro": "<p>Every line starts with a number. BASIC follows the numbers from smallest to biggest. In 1982 you also used the numbers to change and delete lines.</p>",
  "terms": terms("Line number", "LIST"),
  "steps": ["Number your lines <strong>10, 20, 30</strong>. The gaps leave room for new lines.", "To <strong>add</strong> a line, pick a number in the gap, such as 15.", "To <strong>change</strong> a line, type its number again with new code.",
            "To <strong>delete</strong> a line, type its number and nothing else.", "Type <code>LIST</code> to see the whole program."],
  "images": [im("line-order"), im("count-in-tens"), im("change-or-delete")],
  "example": {"title": "lines in the wrong order", "intro": "<p>Read the numbers, not the order on the page. What will the screen show?</p>", "code": L('20 PRINT "middle"', '30 PRINT "end"', '10 PRINT "start"'),
              "explain": ["Line 10 runs first, so the screen shows <strong>start</strong>.", "Then line 20 shows <strong>middle</strong> and line 30 shows <strong>end</strong>."]},
  "mistakes": [{"wrong": '1 PRINT "A"\n2 PRINT "B"', "why": "This works, but there is no room for a new line between 1 and 2.", "right": '10 PRINT "A"\n20 PRINT "B"'},
               {"wrong": '10 PRINT "A"\n10 PRINT "B"', "why": "Two lines cannot have the same number. In our code box you get a message. In 1982, the second line took the place of the first.", "right": '10 PRINT "A"\n20 PRINT "B"'}],
  "practice": [task("Easy", "Add a line", "Add a line that shows <strong>Lunch</strong> between Breakfast and Dinner. Do not change the other two lines.", L('10 PRINT "Breakfast"', '20 PRINT "Dinner"'), L('10 PRINT "Breakfast"', '20 PRINT "Dinner"', '15 PRINT "Lunch"'), "Any number from 11 to 19 works.", "You can type the new line at the end. BASIC sorts the lines."),
               task("Medium", "Small, medium, large", "Change <strong>only the line numbers</strong> so that the screen shows Small, Medium, Large.", L('10 PRINT "Large"', '20 PRINT "Small"', '30 PRINT "Medium"'), L('40 PRINT "Large"', '20 PRINT "Small"', '30 PRINT "Medium"'), "Large needs the biggest number, so 10 becomes 40."),
               task("Challenge", "Backwards", "Change <strong>one line number</strong> so that the screen shows A, B, C, D.", L('10 PRINT "B"', '20 PRINT "C"', '30 PRINT "D"', '40 PRINT "A"'), L('10 PRINT "B"', '20 PRINT "C"', '30 PRINT "D"', '5 PRINT "A"'), "A must run first, so it needs a number smaller than 10.")],
  "remember": REM[3]},
 {"id": "rem-and-cls", "lesson": "notes-and-a-clean-screen", "title": "REM and CLS",
  "intro": "<p>Good programs start tidily: a note that says what the program is, then a clean screen.</p>",
  "terms": terms("REM", "CLS"),
  "steps": ["Start with <code>REM</code> and the name of your program.", "Next, use <code>CLS</code> to clear the screen.", "Then use <code>PRINT</code> to show your messages."],
  "images": [im("rem-note"), im("cls-screen")],
  "example": {"title": "a tidy start", "intro": "<p>The first line is only for people who read the code.</p>", "code": L("10 REM Space quiz", "20 CLS", '30 PRINT "Space quiz"'),
              "explain": ["BASIC skips line 10.", "Line 20 clears the screen.", "Line 30 shows the title at the top left."]},
  "mistakes": [{"wrong": '10 PRINT "Hi"\n20 CLS', "why": "The message is cleared before you can read it. <code>CLS</code> must run first.", "right": '10 CLS\n20 PRINT "Hi"'},
               {"wrong": "10 My first game", "why": "A note must start with <code>REM</code>. Without it, BASIC tries to follow the words as a command.", "right": "10 REM My first game"}],
  "practice": [task("Easy", "Add a note", "Add a note at the start that says <strong>Weather report</strong>.", L('20 PRINT "Sunny today"'), L("10 REM Weather report", '20 PRINT "Sunny today"'), "The note needs a number smaller than 20.", "The screen does not change."),
               task("Medium", "Only the end", "Use <code>CLS</code> so that the screen shows <strong>only</strong> The end. Do not delete any lines.", L('10 PRINT "Chapter 1"', '20 PRINT "Chapter 2"', '30 PRINT "The end"'), L('10 PRINT "Chapter 1"', '20 PRINT "Chapter 2"', "25 CLS", '30 PRINT "The end"'), "CLS must run after line 20 and before line 30."),
               task("Challenge", "Switch a line off", "A quick trick: put <code>REM</code> in front of a command to switch it off. Switch off line 20 so that the screen shows only One and Three.", L('10 PRINT "One"', '20 PRINT "Two"', '30 PRINT "Three"'), L('10 PRINT "One"', '20 REM PRINT "Two"', '30 PRINT "Three"'), "BASIC skips everything after REM on that line.", "Take REM away again to switch the line back on.")],
  "remember": REM[4]},
]


def save_notes(number, title, summary, data):
    for c in data:
        rows = [r for b in [c["example"]] + c["practice"] for k in ("code", "starter", "solution") for r in b.get(k) or []]
        rows += [r for m in c["mistakes"] for r in (m["wrong"] + "\n" + m["right"]).split("\n")]
        for r in rows:
            if len(r) > 31:
                print("LONG", c["id"], repr(r))
    (BC / f"notes-{number}.json").write_text(json.dumps({"title": title, "summary": summary, "concepts": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"notes {number}: {len(data)} concepts, {sum(len(c['practice']) for c in data)} practice tasks")


if __name__ == "__main__":
    save_notes(1, "Section 1 Notes: Meet BASIC",
               "Detailed notes for Section 1 of Code Like It's 1982: what BASIC is, PRINT and RUN, line numbers, REM and CLS, with diagrams, examples, common mistakes and practice tasks.", concepts)
