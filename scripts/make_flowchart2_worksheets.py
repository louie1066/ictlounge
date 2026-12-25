"""Makes the worksheets of Flowcharts Advanced: the PDF files (files/flowchart-course-2/) and the online ones (content/flowchart-course-2/worksheet-N.json), from one list.
The pages and the helpers are in make_flowchart_worksheets.py. New: "tree", a structure diagram to finish. Section 6 has no flowcharts: "choose" (the best method) and "stages" (write the stages) take their place, see methods_html(). Run: python3 scripts/make_flowchart2_worksheets.py [section numbers]"""
import json
import sys

from make_flowchart2_section1 import ASK, FC2, ROOT, chart, choose, diagram, out, until
from make_flowchart2_section3 import count
from make_flowchart2_section6 import show, written
from make_flowchart_worksheets import line, numbered, options, page, repeats, sheet_html, sums
from playwright.sync_api import sync_playwright

FILES = ROOT / "files" / "flowchart-course-2"
TITLES = {1: "Plan the Solution", 2: "Read, Trace and Fix", 3: "Standard Methods", 4: "Check the Data", 5: "Exam Skills", 6: "Faster Methods"}
SHEETS = {1: {
    "symbols": ["subroutine", "decision", "io"],
    "order": {"text": "A school wants a program for its canteen. Which job is first? Write a number for each job.",
              "steps": ["Ask the canteen staff what they need", "Draw a structure diagram and a flowchart", "Write the program in Python", "Run the finished program with test data"],
              "shown": ["Write the program in Python", "Run the finished program with test data", "Ask the canteen staff what they need", "Draw a structure diagram and a flowchart"]},
    "follow": {**chart("Points on a card", "INPUT Points", *choose("Points >= 100?", [*out("Free drink"), "Points ← Points - 100"]), "OUTPUT Points"),
               "asks": [["Points is 120. What does the screen show?", ["Free drink, then 20", "Free drink, then 120", "Only 120"]],
                        ["Points is 99. What does the screen show?", ["Only 99", "Free drink, then 0", "Nothing"]],
                        ["Points is 100. What does the screen show?", ["Free drink, then 0", "Only 100", "Free drink, then 100"]]]},
    "words": [["Leaving out details that do not matter is", ".", ["abstraction", "decomposition", "testing"]],
              ["A system is made of smaller", ".", ["sub-systems", "inputs", "variables"]],
              ["In pseudocode, the No path goes under", ".", ["ELSE", "THEN", "UNTIL"]],
              ["At STOP, a subroutine goes back to the", "flowchart.", ["main", "next", "first"]]],
    "gaps": {**numbered("Fill the bucket", ["Water ← 0", *until("Water >= 10?", "Water ← Water + 2"), *out("Full")]), "text": "The pseudocode is: Water ← 0, REPEAT, Water ← Water + 2, UNTIL Water >= 10, OUTPUT \"Full\". Which words go in each symbol?",
             "right": ["Water ← 0", "Water ← Water + 2", "Water >= 10?", *out("Full")], "extra": []},
    "tree": {**diagram("Alarm clock app", ["Set the alarm", ["Input the time", "(1)"]], ["(2)", ["Read the time now", "Compare the times"]], ["Ring the alarm", ["(3)", "Stop the sound"]]),
             "text": "Three boxes of this alarm clock app have only a number. Which words go in each box?", "right": ["Save the time", "Check the time", "Play a sound"], "extra": ["Buy a clock"]},
    "draw": [sums("A circus has rows of 12 seats. Type the number of rows. Show how many seats there are.", ["INPUT Rows", "Seats ← Rows * 12", "OUTPUT Seats"], [([1], [12]), ([5], [60]), ([10], [120])], "Seats ← Rows + 12"),
             repeats("A box holds 6 eggs. Type the number of eggs. Add boxes until there is room for all the eggs. Show how many boxes you need.", ["INPUT Eggs", "Boxes ← 0", *until("Boxes * 6 >= Eggs?", "Boxes ← Boxes + 1"), "OUTPUT Boxes"], [([6], [1]), ([7], [2]), ([18], [3])], "Boxes * 6 > Eggs?")],
    "mistake": {"text": "Zoe writes this condition in a decision symbol: \u201cIs the score bigger than the best score?\u201d She gets no marks for it. What is wrong?",
                "options": ["The condition is not exact. She must use variables and a sign, such as Score > Best.", "A decision symbol must not have a question. She must use a rectangle.", "She must write the condition in capital letters. Then the computer can read it.", "Nothing is wrong. Everyone can understand her question."]}},
 2: {
    "symbols": ["io", "process", "decision"],
    "order": {"text": "A program gives a wrong answer. What do you do first? Write a number for each job.",
              "steps": ["Work out the expected result by hand", "Run the program and compare the results", "Trace it, and find the first wrong value", "Correct the symbol that made this value"],
              "shown": ["Correct the symbol that made this value", "Work out the expected result by hand", "Trace it, and find the first wrong value", "Run the program and compare the results"]},
    "follow": {**chart("A bowl of popcorn", "INPUT Bowl", "Hands ← 0", *until("Bowl <= 10?", "Bowl ← Bowl - 15", "Hands ← Hands + 1"), "OUTPUT Hands"),
               "asks": [["Bowl is 50. Do a dry run. Which values are in the column Bowl?", ["50, 35, 20, 5", "50, 35, 20", "50, 35, 20, 5, -10"]],
                        ["Bowl is 50. What does the screen show?", ["3", "2", "5"]],
                        ["Which kind of loop is this?", ["Post-condition loop", "Pre-condition loop", "Count-controlled loop"]]]},
    "words": [["Following an algorithm by hand is a", ".", ["dry run", "user prompt", "purpose"]],
              ["In a trace table, a user prompt goes in the", "column.", ["OUTPUT", "INPUT", "first"]],
              ["The steps of a WHILE loop may run", "times.", ["zero", "minus one", "half"]],
              ["The answer that you work out by hand is the", "result.", ["expected", "actual", "wrong"]]],
    "gaps": {**numbered("Fill the bath", ["INPUT Water", "WHILE Water < 10? DO", "Water ← Water + 2", "ENDWHILE", *out("Full")]), "text": "You type how much water is in a bath. The program checks first. While there is less than 10, it adds 2. Then it shows: Full. Which words go in each symbol?",
             "right": ["INPUT Water", "Water < 10?", "Water ← Water + 2", *out("Full")], "extra": []},
    "draw": [sums("Purpose: it works out what you pay for a late library book. You pay 2 dollars for each day, but never more than 12 dollars. Type the days. Show the cost.", ["INPUT Days", "Cost ← Days * 2", *choose("Cost > 12?", ["Cost ← 12"]), "OUTPUT Cost"], [([3], [6]), ([6], [12]), ([9], [12])], "Days > 12?", symbols=ASK, checks=["decision"]),
             repeats("A drone uses 30 power for each flight. It flies until the power is under 30. Type the power. It is always 30 or more. Show the number of flights.", ["INPUT Power", "Flights ← 0", *until("Power < 30?", "Power ← Power - 30", "Flights ← Flights + 1"), "OUTPUT Flights"], [([100], [3]), ([60], [2]), ([30], [1])], "Power <= 30?")],
    "mistake": {"text": "Ada wants to show the numbers 1, 2, 3, 4 and 5. Her program has \u201cCount ← 1\u201d. Then the loop shows Count, adds 1 to Count, and stops when \u201cCount = 5\u201d. The screen shows only 1, 2, 3 and 4. What is wrong?",
                "options": ["The loop stops one round too soon. The condition must be Count > 5.", "Count must begin at 0. Then the program shows one number more.", "The output must be after the loop. Then the program shows all the numbers.", "Nothing is wrong. The program counts to 5 but does not show it."]}},
 3: {
    "symbols": ["process", "io", "subroutine"],
    "order": {"text": "A linear search looks for a value in an array. It has not found it yet. Which step is first? Write a number for each step.",
              "steps": ["Set the flag to FALSE and the index to 1", "Compare this element with the value", "Add 1 to the index", "Ask if there is a reason to stop"],
              "shown": ["Add 1 to the index", "Ask if there is a reason to stop", "Set the flag to FALSE and the index to 1", "Compare this element with the value"]},
    "follow": {**chart("Look at them all", "INPUT Find", *count(4, "INPUT Num[Index]", *choose("Num[Index] = Find?", ["OUTPUT Index"]), name="Index")),
               "asks": [["You type 3 for Find. Then you type 8, 3, 6 and 3. What does the screen show?", ["2, then 4", "Only 2", "3, then 3"]],
                        ["You type 8 for Find. Then you type 8, 3, 6 and 3. What does the screen show?", ["1", "8", "Nothing"]],
                        ["You type 5 for Find. Then you type 8, 3, 6 and 3. What does the screen show?", ["Nothing", "5", "0"]]]},
    "words": [["The number that shows a position in an array is the", ".", ["index", "element", "total"]],
              ["For the maximum, begin with", ".", ["the first value", "0", "the last value"]],
              ["Counting adds", "each time.", ["1", "the value", "0"]],
              ["A bubble sort stops after a pass with no", ".", ["swaps", "loops", "numbers"]]],
    "gaps": {**numbered("Swap two values", ["Temp ← A", "A ← B", "B ← Temp"]), "text": "A holds 5 and B holds 2. The program must swap them, and no value may be lost. Which words go in each symbol?",
             "right": ["Temp ← A", "A ← B", "B ← Temp"], "extra": []},
    "draw": [sums("Three judges give a diver a score. Type the three scores: A, B and C. Show the average.", ["INPUT A", "INPUT B", "INPUT C", "Average ← (A + B + C) / 3", "OUTPUT Average"], [([6, 7, 8], [7]), ([10, 10, 4], [8]), ([1, 1, 1], [1])], "Average ← A + B + C / 3"),
             repeats("Type how many ice creams each customer buys. Type 0 to stop. Show the total.", ["Total ← 0", "INPUT Sold", "WHILE Sold <> 0? DO", "Total ← Total + Sold", "INPUT Sold", "ENDWHILE", "OUTPUT Total"], [([5, 3, 0], [8]), ([12, 0], [12]), ([0], [0])], "Total ← Total + 1")],
    "mistake": {"text": "Finn wants to swap A and B. A is 5 and B is 2. He writes \u201cA ← B\u201d and then \u201cB ← A\u201d. At the end, both variables are 2. What is wrong?",
                "options": ["The 5 is lost in the first step. He must keep it in Temp before he changes A.", "The two steps are in the wrong order. He must write B ← A first.", "He must use a loop. Then the two values change places.", "Nothing is wrong. A swap always makes the two values equal."]}},
 4: {
    "symbols": ["io", "terminator", "process"],
    "order": {"text": "You test a range check. Which job is first? Write a number for each job.",
              "steps": ["Find the two limits", "Choose your test data", "Write the expected results", "Run it and compare the results"],
              "shown": ["Write the expected results", "Run it and compare the results", "Find the two limits", "Choose your test data"]},
    "follow": {**chart("From a total to a check digit", "INPUT Total", "OUTPUT MOD(Total, 10)"),
               "asks": [["Total is 26. What does the screen show?", ["6", "2", "16"]],
                        ["Total is 40. What does the screen show?", ["0", "4", "10"]],
                        ["Total is 7. What does the screen show?", ["7", "0", "3"]]]},
    "words": [["Typing data twice is a double", "check.", ["entry", "range", "digit"]],
              ["A check that a box is not empty is a", "check.", ["presence", "length", "visual"]],
              ["The largest accepted value is", "data.", ["extreme", "abnormal", "normal"]],
              ["Validation checks if data is", ".", ["sensible", "true", "typed twice"]]],
    "gaps": {**numbered("Choose a table", [*until("Table >= 1 AND Table <= 12?", "INPUT Table"), "OUTPUT Table"]), "text": "A café has tables 1 to 12. The program asks for a table until the number is good. Then it shows the table. Which words go in each symbol?",
             "right": ["INPUT Table", "Table >= 1 AND Table <= 12?", "OUTPUT Table"], "extra": []},
    "draw": [sums("A paddle boat takes 2 to 4 people. Type the number of people. Show: Go, or: Stop.", ["INPUT People", *choose("People >= 2 AND People <= 4?", out("Go"), out("Stop"))], [([1], ["Stop"]), ([2], ["Go"]), ([4], ["Go"]), ([5], ["Stop"])], "People >= 2 OR People <= 4?", symbols=ASK, checks=["decision"]),
             repeats("Type a password twice. Ask for both again until they are the same. Then show: Saved.", [*until("First = Second?", "INPUT First", "INPUT Second"), *out("Saved")], [(["moon", "mooon", "moon", "moon"], ["Saved"]), (["sun", "sun"], ["Saved"]), (["a", "b", "c", "d", "e", "e"], ["Saved"])], "First <> Second?")],
    "mistake": {"text": "Omar tests a program that accepts ages from 5 to 12. He writes: “My boundary data is 5 and 12.” He gets no marks for it. What is wrong?",
                "options": ["5 and 12 are extreme data. Boundary data is a pair at one limit, such as 12 and 13.", "He must use numbers in the middle, such as 8 and 9. They are more sensible.", "Boundary data is always the wrong type. He must write a word, not a number.", "Nothing is wrong. Boundary data is the lowest and the highest accepted value."]}},
 5: {
    "symbols": ["decision", "subroutine", "io"],
    "order": {"text": "You must write an algorithm for a problem statement. Which job is first? Write a number for each job.",
              "steps": ["Find the inputs and outputs", "Choose the method", "Draw the flowchart", "Test it with numbers"],
              "shown": ["Draw the flowchart", "Find the inputs and outputs", "Test it with numbers", "Choose the method"]},
    "follow": {**chart("How many bags?", "INPUT Apples", "OUTPUT DIV(Apples, 6)"),
               "asks": [["Apples is 20. What does the screen show?", ["3", "2", "14"]],
                        ["Apples is 12. What does the screen show?", ["2", "0", "6"]],
                        ["What is the purpose? 6 apples go in each bag.", ["It shows how many bags are full", "It shows the price of the apples", "It adds 6 apples to each bag"]]]},
    "words": [["To change an algorithm is to", "it.", ["amend", "trace", "state"]],
              ["A list of what earns each mark is a mark", ".", ["scheme", "word", "loop"]],
              ["\u201cGive the main points\u201d is the meaning of", ".", ["describe", "identify", "state"]],
              ["A total needs a", "value.", ["starting", "boundary", "wrong"]]],
    "gaps": {**numbered("The night market", [*until("Bag >= 1 AND Bag <= 20?", "INPUT Bag"), "OUTPUT Bag * 3"]), "text": "A stall sells 1 to 20 bags of nuts to each person. The program asks until the number is good. One bag costs 3. Then it shows the price. Which words go in each symbol?",
             "right": ["INPUT Bag", "Bag >= 1 AND Bag <= 20?", "OUTPUT Bag * 3"], "extra": []},
    "draw": [sums("A guide takes at least 10 people. Type the number of people. Show: Go, or: Wait.", ["INPUT People", *choose("People >= 10?", out("Go"), out("Wait"))], [([10], ["Go"]), ([9], ["Wait"]), ([25], ["Go"])], "People > 10?", symbols=ASK, checks=["decision"]),
             repeats("Type the kilometres of each run. Type 0 to stop. Show the number of runs.", ["Runs ← 0", "INPUT Km", "WHILE Km <> 0? DO", "Runs ← Runs + 1", "INPUT Km", "ENDWHILE", "OUTPUT Runs"], [([5, 3, 8, 0], [3]), ([12, 0], [1]), ([0], [0])], "Runs ← Runs + Km")],
    "mistake": {"text": "The question says: \u201cShow Pass for 40 marks or more.\u201d Ella writes this in her decision: \u201cMarks is more than 40?\u201d She gets no mark for it. What is wrong?",
                "options": ["She must use signs, and 40 must be a Yes: Marks >= 40?", "She must use a rectangle, because Marks is a number.", "She must write the word Pass in the decision, not the number 40.", "Nothing is wrong. The words are easy to understand."]}},
 6: {
    "order": {"text": "This is a merge sort. Which step is first? Write a number for each step.",
              "steps": ["Split the list until every item is alone", "Merge the single items in pairs", "Merge the new lists in pairs", "Stop when there is one list"],
              "shown": ["Merge the new lists in pairs", "Stop when there is one list", "Split the list until every item is alone", "Merge the single items in pairs"]},
    "choose": [["A school has 1200 student numbers in order. You want to find one number.", ["Binary search", "Linear search", "Merge sort"]],
               ["Socks lie in a messy pile. You look for a green one, one time only.", ["Linear search", "Binary search", "Bubble sort"]],
               ["A museum has 90,000 mixed records and a computer with a lot of memory. Put them in order.", ["Merge sort", "Bubble sort", "Binary search"]]],
    "wordsText": "Describe a binary search for 40 in this list: 8, 15, 21, 33, 40, 52, 60.",
    "words": [["The first middle value is", ".", ["33", "8", "40"]],
              ["40 is larger, so throw away 33 and everything", "it.", ["before", "after", "around"]],
              ["The new middle value is", ".", ["52", "40", "60"]],
              ["40 is smaller, so only", "is left. It is the value.", ["one item", "two items", "no item"]]],
    "stages": [{"text": "Use an insertion sort. Put 16, 5, 11, 2 in ascending order. Write the whole list after each item is put in place.", "stages": show("insertion", "Numbers", [16, 5, 11, 2], task=True)},
               {"text": "Use a merge sort. Put these 8 numbers in descending order. Write each stage.", "stages": show("merge", "Numbers", [24, 51, 6, 13, 70, 35, 48, 19], down=True, task=True)},
               {"text": "Use a binary search. The list has 8 items, so take the left one of the two in the middle. Find 44. Which values do you check?", "stages": show("binary", "Numbers", [3, 10, 19, 26, 37, 44, 58, 65], find=44, task=True)}],
    "mistake": {"text": "Ravi uses a binary search to find 9 in this list: 14, 3, 27, 20, 9, 31, 6. He checks 20, 3 and 27. Then he says that 9 is not in the list. What is wrong?",
                "options": ["The list is not sorted. He must sort it first, or use a linear search.", "He must begin with the first item. Then he checks 14 before 20.", "He must check the last item too. Then he can stop.", "Nothing is wrong. 9 is not in the list."]}}}


def methods_html(q, done):
    """The printed sheet of Section 6, with boxes to write in."""
    def boxes(groups, full):
        return '<div class="bx">' + "".join("<div>" + "".join(f"<span>{v if full else ''}</span>" for v in g) + "</div>" for g in groups) + "</div>"

    def task(d):
        got, items, binary = written(d["stages"])[0], d["stages"]["list"], d["stages"]["method"] == "binary"
        if binary:
            most = len(items).bit_length()      # as many boxes as on the page
            checks = got[0][0] + [""] * (most - len(got[0][0]))
            return f'<p>The list: <b>{", ".join(map(str, items))}</b></p><div class="st"><b>Your checks</b>{boxes([checks], done)}</div><p><small>You may not need every box.</small></p>'
        return "".join(f'<div class="st"><b>{f"Stage {k}" if k else "Start"}</b>{boxes(r, done or not k)}</div>' for k, r in enumerate(got))
    order = "".join(f'<div class="row">{line(str(q["order"]["steps"].index(s) + 1), done, "2.6rem")} {s}</div>' for s in q["order"]["shown"])
    asks = "".join(f'<div class="ask"><p><b>{"abc"[k]}</b> {a}</p>{options(o, done)}</div>' for k, (a, o) in enumerate(q["choose"]))
    words = "".join(f'<li>{a} {line(o[0], done, "8rem")}{" " if b[0].isalpha() else ""}{b}</li>' for a, b, o in q["words"])
    todo = "".join(f'<div class="keep"><p><b>{"abc"[k]}</b> {d["text"]}</p>{task(d)}</div>' for k, d in enumerate(q["stages"]))
    css = "<style>.st{display:grid;grid-template-columns:7rem 1fr;align-items:center;margin:0 0 9px}.bx{display:flex;gap:12px}.bx>div{display:flex}.bx span{border:1.5px solid #475569;min-width:44px;height:34px;line-height:34px;text-align:center;margin-left:-1.5px}.keep{break-inside:avoid;margin:0 0 20px}</style>"
    return f'''{css}<h2>1. Put the steps in order</h2><p>{q["order"]["text"]}</p><div class="pair">{order}</div>
<h2>2. Choose the method. Circle the right answer</h2>{asks}
<h2>3. Finish the sentences</h2><p>{q["wordsText"]}</p><p>Words to use: {", ".join(sorted(w[2][0] for w in q["words"]))}</p><ol type="a">{words}</ol>
<h2 class="new">4. Write the stages</h2>{todo}
<div class="keep"><h2>5. Find the mistake</h2><p>{q["mistake"]["text"]}</p>{line(q["mistake"]["options"][0] if done else "", done)}{"" if done else line("", False)}</div>'''


if __name__ == "__main__":
    FILES.mkdir(parents=True, exist_ok=True)
    todo = [int(a) for a in sys.argv[1:]] or sorted(SHEETS)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        g = b.new_page()
        for number in todo:
            (FC2 / f"worksheet-{number}.json").write_text(json.dumps(SHEETS[number], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            for done, end in ((False, "worksheet"), (True, "answers")):
                g.set_content(page(number, TITLES[number], (methods_html if "stages" in SHEETS[number] else sheet_html)(SHEETS[number], done), done, "Flowcharts Advanced"))
                g.pdf(path=str(FILES / f"section-{number}-{end}.pdf"), prefer_css_page_size=True, print_background=True, tagged=True)
                print("wrote", f"section-{number}-{end}.pdf")
        b.close()
