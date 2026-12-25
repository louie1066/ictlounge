"""Builds content/excel-expert/notes-10.json (Excel Expert, Section 10 notes). Run: python3 scripts/make_excel_expert_notes10.py  (after make_excel_expert_section10.py)
Reuses the approved key word cards and Remember sentences from make_excel_expert_section10.py, and the pictures of lesson 1. Its data (three people who study for the exam, and
the Long Pond ferry) is made up and different from the exams' data. The page engine works out each solution (needs node), so the numbers in the text cannot be wrong."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_notes1 import solve  # noqa: E402
from make_excel_expert_section10 import XC, T, REM, S, rng  # noqa: E402

PICS = {Path(st["image"]["src"]).stem: st["image"] for st in json.loads((XC / "section-10.json").read_text(encoding="utf-8"))["lessons"][0]["steps"] if "image" in st}
PCT, ONE = {"nf": "percent", "dp": 0}, {"nf": "number", "dp": 1}


def task(level, title, text, starter, lines, shows, explain):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(id_, lesson, title, intro, words, steps, pic, example, mistakes, tasks, remember):
    solve(example[2], [], example[4])   # the results that the text talks about
    return {"id": id_, "lesson": lesson, "title": title, "intro": intro, "terms": [{"term": w, "say": T[w][0], "eg": T[w][1]} for w in words], "steps": steps, "images": [PICS[pic]] if pic else [],
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


def projects(counts, fx=True):
    n = len(counts) + 2
    rows = [["Project", "Tasks"], *[[k, t] for k, t in enumerate(counts, 1)], ["All tasks", f"=SUM(B2:B{n - 1})" if fx else ""], ["Minutes", 50], ["For each task", f"=B{n + 1}/B{n}" if fx else ""]]
    return S(rows, [118, 72, 50], fmt={f"B{n + 2}": ONE}, **({"open": rng("B", 2, n - 1)} if fx else {"target": [f"B{n}", f"B{n + 2}"]}))


AREA = ["Workbook", "Data", "Formulas", "Charts"]


def marks(right, of, fx=True):
    rows = [["Area", "Right", "Of", "Share"], *[[a, r, o, f"=B{k}/C{k}" if fx else ""] for k, (a, r, o) in enumerate(zip(AREA, right, of), 2)], ["All", "=SUM(B2:B5)", "=SUM(C2:C5)", ""]]
    return S(rows, [92, 58, 48, 66, 40], fmt={f"D{r}": PCT for r in range(2, 6)}, **({"open": rng("B", 2, 5)} if fx else {"target": rng("D", 2, 5), "fill": True}))


FERRY = [["Trip", "Seats", "Sold"], ["9:00", 40, 28], ["12:00", 40, 40], ["15:00", 25, 17]]
CLOCK = [["Task", "Minutes", "Clock"], ["1", 2, "=B2"], ["2", 9, "=C2+B3"], ["3", 1, "=C3+B4"], ["4", 2, "=C4+B5"]]
SCORE = [["Name", "Score", "Pass?"], ["Kofi", 742, '=IF(B2>=$F$1,"Yes","Not yet")'], ["Ines", 700, '=IF(B3>=$F$1,"Yes","Not yet")'], ["Ravi", 655, '=IF(B4>=$F$1,"Yes","Not yet")']]
MARK = [["Name", "Exam A", "Exam B"], ["Kofi", 13, 17], ["Ines", 16, 15], ["Ravi", 9, 14]]
PLAN = [["What", "Date"], ["Exam A", "4/1/2027"], ["Exam B", "=B2+14"], ["Exam A again", "=B3+14"]]


def side(rows, *more):
    """The rows, with a label in E and a value in F."""
    return [[*r, *[""] * (4 - len(r)), *(more[k] if k < len(more) else ["", ""])] for k, r in enumerate(rows)]


CONCEPTS = [
    concept("inside-the-exam", "how-the-exam-works", "Inside the Exam", "<p>In the exam you work in Excel. You get small workbooks, and each one has a few tasks.</p>", ["Performance-based exam", "Project"],
            ["Read the short story of the project.", "Read the first task, and do it in the workbook.", "Go to the next task. After the last one, open the next project.", "At the end, look at the summary and finish the exam."], "exam-screen",
            ("How long for one task?", "<p>Kofi's exam has 6 projects. He has 50 minutes. Change the number of tasks and see what happens to <strong>B10</strong>.</p>", projects([5, 4, 6, 3, 4, 5]),
             ["There are 27 tasks in this exam, so Kofi has about 1.9 minutes for each one.", "The number of tasks is different in every exam. Do not learn the 27."], {"B8": "27"}),
            [("You explain your answer in a text box.", "The exam looks at the finished file. It does not read an explanation.", "Do the job in the workbook"), ("You look for the \"right\" button.", "Every way that gives the right result is fine.", "Use the way that you know best")],
            [task("Easy", "Five projects", "<p>Ines has 50 minutes for 5 projects. Work out all the tasks in <strong>B7</strong> and the minutes for each task in <strong>B9</strong>.</p>", projects([7, 4, 5, 6, 3], fx=False), ["B7: =SUM(B2:B6)", "B9: =B8/B7"], {"B7": "25", "B9": "2"}, "<p>25 tasks in 50 minutes is 2 minutes for each task.</p>")], ()),
    concept("what-to-study", "how-the-exam-works", "Find What to Study", "<p>The exam has four areas. A practice exam shows which area you need to study.</p>", ["Exam area", "Practice exam"],
            ["Do Practice Exam A.", "Look at your marks for each area, not only at the total.", "Work out the share of each area: right tasks divided by all tasks.", "Study the area with the lowest share first. The result page links to the lessons.", "Do every wrong task again."], "four-exam-areas",
            ("Kofi's marks", "<p>Kofi got 13 of 20 in Practice Exam A. Which area does he study first?</p>", marks([2, 5, 2, 4], [3, 6, 6, 5]),
             ["Formulas is his lowest area: 2 of 6 is 33%.", "Formulas are also 25-30% of the real exam, so this is a good place to start.", "He got 5 of 6 in Data. One wrong task there needs only a short look."], {"B6": "13", "C6": "20"}),
            [("13 of 20 is bad, so I start the whole course again.", "You would study many things that you know already.", "Study the lowest area first"), ("You read the answers and do the exam again at once.", "Then you test what you remember, not what you can do.", "Do the wrong tasks again without looking")],
            [task("Easy", "Ines's marks", "<p>In <strong>D2:D5</strong>, work out the share for each area. Which area does Ines study first?</p>", marks([1, 5, 5, 5], [3, 6, 6, 5], fx=False), [f"D{r}: =B{r}/C{r}" for r in range(2, 6)], {"B6": "16"}, "<p>Workbook is the lowest: 1 of 3 is 33%. She can study Section 2 first.</p>")], (7, 8)),
    concept("read-a-task", "how-the-exam-works", "Read a Task", "<p>Many lost marks come from reading too fast, not from missing skills.</p>", ["Task"],
            ["Find the place: the sheet and the cells.", "Find the exact words: names, titles and headings.", "Find the limits: words such as only, without and at least.", "Ask yourself what the sheet must look like at the end, and choose the tool.", "Read the task again when you are finished."], "read-the-task",
            ("The Long Pond ferry", "<p>Here is a task: <em>In D1, add the heading Seats left. In D2:D4, work out the seats that are left on each trip. Do not change the other cells.</em></p>", S([[*r, x] for r, x in zip(FERRY, ("Seats left", "=B2-C2", "=B3-C3", "=B4-C4"))], [66, 60, 54, 92, 40]),
             ["The places are D1 and D2:D4.", "The exact words are <strong>Seats left</strong>. \"Left\" or \"Seats free\" is wrong.", "The limit is \"Do not change the other cells\". So do not sort the trips."], {"D2": "12", "D3": "0", "D4": "8"}),
            [("The heading says: seats left over", "The task asks for other words.", "Seats left"), ("You also make the full trips red.", "Nobody asked for it, and it can break a later task.", "Do only what the task asks")],
            [task("Medium", "Two places, one limit", "<p>In <strong>D1</strong>, add the heading <strong>Full?</strong>. In <strong>D2:D4</strong>, show <strong>Yes</strong> for a trip with no seats left, and <strong>No</strong> for the other trips. Use formulas.</p>", S(FERRY, [66, 60, 54, 72, 40], target=["D1", *rng("D", 2, 4)], fill=True),
                  ["D1: Full?", *[f'D{r}: =IF(C{r}=B{r},"Yes","No")' for r in (2, 3, 4)]], {"D2": "No", "D3": "Yes", "D4": "No"}, "<p>Only the trip at 12:00 is full. The heading has a question mark, because the task shows one.</p>")], (1, 2, 3, 5)),
    concept("use-your-time", "how-the-exam-works", "Use Your 50 Minutes", "<p>Every task that you never open is a lost chance. So go through the whole exam first, and come back to the hard tasks.</p>", ["Mark for review", "Restart project"],
            ["Do the task if you know how.", "If you do not know how, mark it for review and go on.", "After two minutes without an idea, mark it and go on.", "At the end, open the marked tasks from the summary.", "Finish the exam when you have no time or no marked tasks left."], "mark-and-come-back",
            ("Nine minutes on one task", "<p>Ravi worked nine minutes on task 2. Column C shows the clock after each task. Change <strong>B3</strong> to 2.</p>", S(CLOCK, [66, 78, 66, 40], open=rng("B", 2, 5)),
             ["With nine minutes on task 2, four tasks take 14 minutes.", "With two minutes, the same tasks take 7 minutes. He has 7 minutes more for other tasks."], {"C5": "14"}),
            [("You restart the project because of one mistake.", "Restart project deletes all your work in that project.", "Use Undo (Ctrl + Z) for a small mistake"), ("You do Exam B one hour after Exam A.", "You are tired, and you have not studied your weak areas.", "Do Exam B on another day")],
            [task("Easy", "Time left", "<p>Ravi started with 50 minutes. In <strong>F2</strong>, work out how many minutes are left after task 4. Use the clock in column C.</p>", S(side(CLOCK, ["Minutes", 50], ["Left", ""]), [66, 78, 66, 18, 78, 60], bold=["A1", "B1", "C1"], target=["F2"]), ["F2: =F1-C5"], {"F2": "36"}, "<p>50 minus 14 is 36.</p>")], (4, 9, 10)),
    concept("your-score", "how-the-exam-works", "Your Score, and Booking the Exam", "<p>The real exam gives you a score on a scale. It does not tell you how many tasks were right.</p>", ["Scaled score"],
            ["Find the MO-211 exam on Microsoft's website, and follow the link to Certiport.", "Read what the page says today about the price, the language and the score that you need.", "Choose a test centre and a date.", "Ask the test centre what you must bring with you."], None,
            ("Three scores", "<p>Test centres say that you need 700 to pass. Three friends have their scores. Who passes?</p>", S(side(SCORE, ["Pass score", 700]), [58, 60, 74, 18, 92, 58], bold=["A1", "B1", "C1"], open=["F1", *rng("B", 2, 4)]),
             ["Ines has 700, and that is enough. The formula uses &gt;=, so 700 is also a pass.", "Kofi's 742 does not mean that 74.2% of his tasks were right."], {"C2": "Yes", "C3": "Yes", "C4": "Not yet"}),
            [("700 means 70% of the tasks.", "700 is a place on a scale from 1 to 1,000. It is not a percentage.", "700 is a scaled score"), ("You trust an old blog about the exam.", "Prices and rules can change.", "Read the exam provider's page")],
            [task("Easy", "Our own goal", "<p>Our goal for a practice exam is 14 of 20. In <strong>C2:C4</strong>, show <strong>Yes</strong> for everybody with 14 or more, and <strong>Not yet</strong> for the others. The goal is in F1.</p>", S(side([["Name", "Marks", "Goal?"], ["Kofi", 13], ["Ines", 16], ["Ravi", 14]], ["Goal", 14]), [58, 60, 74, 18, 60, 50], bold=["A1", "B1", "C1"], target=rng("C", 2, 4), fill=True),
                  [f'C{r}: =IF(B{r}>=$F$1,"Yes","Not yet")' for r in (2, 3, 4)], {"C2": "Not yet", "C3": "Yes", "C4": "Yes"}, "<p>Lock F1 with $ signs before you fill down. 14 is enough, so use &gt;=.</p>")], (6,)),
    concept("after-the-course", "excel-expert-final-quiz-and-certificate", "After the Course", "<p>A skill that you do not use goes away again. Make a small plan while the course is still fresh.</p>", [],
            ["Do the final quiz and print your certificate.", "Choose one job at work that takes too long.", "Choose one tool from this course for that job, and use it this week.", "Do a practice exam again after two weeks, also in real Excel."], None,
            ("Kofi's plan", "<p>Kofi waits 14 days between two practice exams. Change the first date in <strong>B2</strong>.</p>", S(PLAN, [112, 104, 40], open=["B2"], adv=["dates"], fmt={"B3": {"nf": "shortdate"}, "B4": {"nf": "shortdate"}}),
             ["A date is a number in Excel, so +14 gives the date two weeks later.", "All the dates under B2 change when he starts on another day."], None),
            [("\"I have a Microsoft certificate from Compute Lounge.\"", "Our certificate shows that you finished this course. Only the real exam gives you a Microsoft certificate.", "\"I finished the Excel Expert course of Compute Lounge\""), ("You want to use ten new tools on Monday.", "That is too much at one time.", "Start with one tool and one job")],
            [task("Easy", "Who got better?", "<p>Three friends did both practice exams. In <strong>D2:D4</strong>, work out how many marks more they got in Exam B.</p>", S([[*r, x] for r, x in zip(MARK, ("More", "", "", ""))], [58, 70, 70, 62, 40], target=rng("D", 2, 4), fill=True), [f"D{r}: =C{r}-B{r}" for r in (2, 3, 4)], {"D2": "4", "D3": "-1", "D4": "5"},
                  "<p>Ines has one mark less. That is normal: the tasks are different. She can look at her areas and study one of them.</p>")], (11, 12)),
]


def main():
    used = [t["term"] for x in CONCEPTS for t in x["terms"]]
    assert sorted(used) == sorted(T) and sorted(r for x in CONCEPTS for r in x["remember"]) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    out = {"title": "Section 10 Notes: Practice Exams", "summary": "Notes for Excel Expert Section 10: how the MO-211 exam works, how to read a task, how to use your time and how to find what to study.", "concepts": CONCEPTS}
    (XC / "notes-10.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-10.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
