"""Makes the worksheets of Flowcharts Advanced: the PDF files (files/flowchart-course-2/) and the online ones (content/flowchart-course-2/worksheet-N.json), from one list.
The pages and the helpers are in make_flowchart_worksheets.py. New: "tree", a structure diagram to finish. Run: python3 scripts/make_flowchart2_worksheets.py [section numbers]"""
import json
import sys

from make_flowchart2_section1 import ASK, FC2, ROOT, chart, choose, diagram, out, until
from make_flowchart_worksheets import numbered, page, repeats, sheet_html, sums
from playwright.sync_api import sync_playwright

FILES = ROOT / "files" / "flowchart-course-2"
TITLES = {1: "Plan the Solution", 2: "Read, Trace and Fix"}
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
                "options": ["The loop stops one round too soon. The condition must be Count > 5.", "Count must begin at 0. Then the program shows one number more.", "The output must be after the loop. Then the program shows all the numbers.", "Nothing is wrong. The program counts to 5 but does not show it."]}}}

if __name__ == "__main__":
    FILES.mkdir(parents=True, exist_ok=True)
    todo = [int(a) for a in sys.argv[1:]] or sorted(SHEETS)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        g = b.new_page()
        for number in todo:
            (FC2 / f"worksheet-{number}.json").write_text(json.dumps(SHEETS[number], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            for done, end in ((False, "worksheet"), (True, "answers")):
                g.set_content(page(number, TITLES[number], sheet_html(SHEETS[number], done), done, "Flowcharts Advanced"))
                g.pdf(path=str(FILES / f"section-{number}-{end}.pdf"), prefer_css_page_size=True, print_background=True, tagged=True)
                print("wrote", f"section-{number}-{end}.pdf")
        b.close()
