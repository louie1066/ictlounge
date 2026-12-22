"""Builds content/excel-advanced/notes-9.json (Excel Advanced, Section 9 notes). Run: python3 scripts/make_excel_advanced_notes9.py  (after make_excel_advanced_section9.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_advanced_section9.py, and the lesson pictures. Its data is different from the lessons' and the papers'.
Each practice solution is worked out by the page engine (needs node), and the results in "shows" must come out, so the notes cannot disagree with the sheets."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import XC, sheet  # noqa: E402
from make_excel_advanced_notes1 import solve  # noqa: E402
from make_excel_advanced_section9 import T, REM, NOTE_BOX, EXAM_HARD, SCEN_BOX, TABLE_BOX, GOAL_BOX, NEAR_BOX, EXAM_GOAL, EXAM_TEST, model, cols_  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-9.json").read_text(encoding="utf-8"))["lessons"]}


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1].replace("&gt;", ">")} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember, part="", pics=None):
    """part: the id when a lesson has two concepts here (a Remember box holds up to four points). pics: only these pictures of the lesson."""
    solve(example[2], [], example[5])   # the results that the text talks about
    return {"id": part or lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st and (pics is None or any(p in st["image"]["src"] for p in pics))], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]} | ({"excel": example[4]} if example[4] else {}),
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


def plan(title, sold, price, each, fixed, fx=True, **kw):
    """A small model: labels (sold, price, each, fixed) with their numbers, and the formulas for income, costs and profit."""
    cells = {"A1": title}
    for r, (label, n) in enumerate((sold, price, each, fixed), 3):
        cells |= {f"A{r}": label, f"B{r}": n}
    cells |= {"A8": "Income ($)", "A9": "Total costs ($)", "A10": "Profit ($)"} | ({"B8": "=B3*B4", "B9": "=B3*B5+B6", "B10": "=B8-B9"} if fx else {})
    return model(cells, kw.pop("target"), kw.pop("open"), bold=["A1", "A10", "B10"], w={"A": 176}, **kw)


SMOOTH = (("Smoothies", "50"), ("Price for each ($)", "4"), ("Fruit for each ($)", "1.5"), ("Stall ($)", "45"))
PLANTS = (("Plants", "60"), ("Price for each ($)", "3"), ("Pot for each ($)", "1.25"), ("Table ($)", "48"))
BIKES = (("Bikes washed", "20"), ("Price for each bike ($)", "5"), ("Soap for each bike ($)", "1"), ("Hoses ($)", "30"))
KEYS = (("Keyrings", "20"), ("Price for each ($)", "4"), ("Metal for each ($)", "1"), ("Machine ($)", "100"))
CAL = (("Calendars", "20"), ("Price for each ($)", "9"), ("Printing for each ($)", "4"), ("Design ($)", "180"))
PLAY = cols_({"A": ["Scenario", "Tickets", "Money in ($)", "", "Input", "Tickets", "Price ($)"], "B": ["Quiet", "=INDEX($B$6:$D$6,MATCH($B$1,$B$5:$D$5,0))", "=B2*INDEX($B$7:$D$7,MATCH($B$1,$B$5:$D$5,0))", "", "Quiet", "90", "5"],
              "C": ["", "", "", "", "Normal", "140", "5"], "D": ["", "", "", "", "Full", "200", "6"]})
CANDLE = cols_({"A": ["Cost each ($)", "Table ($)", "", "Profit ($)", "Candles", "12", "24", "36"], "B": ["3", "36", "", "", "5"], "C": ["", "", "", "", "6"], "D": ["", "", "", "", "7"]})
LATE = {"A1": "Library fees", "A3": "Days late", "B3": "4", "A4": "Fee for each day ($)", "B4": "2", "A5": "Highest fee ($)", "B5": "12", "A7": "To pay ($)", "B7": "=MIN(B3*B4,B5)"}
SHIP = {"A1": "Free delivery from $50", "A3": "Order ($)", "B3": "50", "A4": "Delivery ($)", "B4": "6", "A6": "Delivery to pay ($)", "B6": "=IF(B3>50,0,B4)", "A7": "Total ($)", "B7": "=B3+B6"}

CONCEPTS = [
    concept("building-a-model", "Building a model",
            "<p>A model is a small copy of real life made with numbers. You change an input and see what happens, before it costs you any money.</p>",
            ["Assumption", "Fixed cost", "Variable cost", "Profit", "Hard-coded number"],
            ["List everything that you know or can guess. These are the inputs.", "Give each input its own cell, with a label and a unit.", "Decide which costs are fixed and which ones are variable.", "Write formulas for the income, the costs and the profit. Use only cell references.", "Change each input to see if the profit changes."],
            NOTE_BOX,
            ("A smoothie stall", "<p>Change the number of smoothies in <strong>B3</strong> to <strong>10</strong>. Which costs go down?</p>", plan("Smoothie stall", *SMOOTH, target=["B3"], open=["B3", "B4", "B5", "B6"]),
             ["With 50 smoothies, the profit is 80.", "With 10 smoothies, the fruit costs less, but the stall still costs 45. The profit is -20, which is a loss."], EXAM_HARD, {"B10": "80"}),
            [("=B3*4", "The price is typed in the formula. A new price in B4 changes nothing.", "=B3*B4"), ("The stall is multiplied by the number of smoothies", "You pay for the stall only once. It is a fixed cost.", "=B3*B5+B6")],
            [task("Easy", "The plant sale", "<p>Fill in the income, the total costs and the profit in <strong>B8:B10</strong>.</p>", plan("Plant sale", *PLANTS, fx=False, target=["B8", "B9", "B10"], open=[]),
                  ["B8: =B3*B4", "B9: =B3*B5+B6", "B10: =B8-B9"], "<p>The income is 180. The costs are 60 \u00d7 1.25 + 48 = 123, so the profit is 57.</p>", {"B8": "180", "B9": "123", "B10": "57"})], (1, 2, 3, 4)),
    concept("scenarios", "Scenarios",
            "<p>You cannot know the future, so do not make only one plan. Work out a bad one, a likely one and a good one.</p>",
            ["Scenario", "Best case", "Worst case", "Scenario picker", "What-if table"],
            ["Choose the inputs that can change.", "Make one column of inputs for each scenario, with a clear heading.", "To see one scenario at a time, add a list and use INDEX with MATCH.", "To compare many results, make a what-if table with one formula.", "Compare the results and make a plan for the worst case."],
            SCEN_BOX,
            ("The school play", "<p>Choose <strong>Full</strong> in <strong>B1</strong>. The tickets and the price both change.</p>", sheet(PLAY, 4, 7, widths={"A": 104, "B": 66, "C": 70, "D": 62}, bold=["A1", "B1", "A5", "B5", "C5", "D5"], open=["B1"], target=["B1"], dv=[{"range": "B1", "type": "list", "source": "Quiet, Normal, Full"}]),
             ["Quiet gives 90 \u00d7 5 = 450. Full gives 200 \u00d7 6 = 1200.", "The formulas in B2 and B3 do not change. They only look in another column."], TABLE_BOX, {"B2": "90", "B3": "450"}),
            [("Only the best case", "If fewer people come, you have no plan.", "Worst, most likely and best case"), ("=A6*B5", "Without $ signs, both references move when you copy the formula.", "=$A6*B$5")],
            [task("Medium", "The candle stall", "<p>Show the profit for every number of candles and every price in <strong>B6:D8</strong>. Write one formula in B6 and copy it.</p>",
                  sheet(CANDLE, 4, 8, widths={"A": 104, "B": 60, "C": 60, "D": 60}, bold=["A4", "A5", "B5", "C5", "D5"], target=[f"{c}{r}" for r in (6, 7, 8) for c in "BCD"], fill=True, adv=["f4"]),
                  [f"{c}{r}: =$A{r}*({c}$5-$B$1)-$B$2" for r in (6, 7, 8) for c in "BCD"], "<p>The formula is <strong>=$A6*(B$5-$B$1)-$B$2</strong>. At a price of 5, the stall loses money with 12 candles.</p>", {"B6": "-12", "D8": "108"})], (5, 6, 7, 8)),
    concept("goal-seek", "Goal Seek",
            "<p>A model goes from the inputs to the result. Goal Seek goes the other way: you say what you want, and it finds the input.</p>",
            ["Goal Seek", "Set cell", "To value", "By changing cell"],
            ["Click the cell with the result. It must hold a formula.", "Open Goal Seek. Check the Set cell.", "Type the result that you want in To value.", "Type the cell of the input that may change.", "Click OK. Read the answer and ask if it makes sense."],
            GOAL_BOX,
            ("Washing bikes", "<p>Which price gives a profit of <strong>110</strong>? Set cell <strong>B10</strong>, To value <strong>110</strong>, By changing cell <strong>B4</strong>.</p>", plan("Bike wash", *BIKES, target=["B4"], open=["B3", "B4", "B5", "B6"], adv=["goalseek"]),
             ["The price must be 8.", "Check: 20 \u00d7 8 = 160. Take away the costs of 50, and 110 is left."], EXAM_GOAL, {"B9": "50", "B10": "50"}),
            [("Set cell: B4", "B4 is the price that you want to find. It holds a typed number.", "Set cell: B10, the profit"), ("To value: B7", "This box needs a number, not a cell.", "To value: 110")],
            [task("Easy", "More bikes", "<p>The price stays at 5. Use <strong>Goal Seek</strong> to find how many bikes give a profit of <strong>90</strong>.</p>", plan("Bike wash", *BIKES, target=["B3"], open=["B3"], adv=["goalseek"]),
                  ["Goal Seek: B10 to 90 by changing B3"], "<p>Each bike brings in 5 \u2212 1 = 4 dollars. (90 + 30) \u00f7 4 = 30 bikes.</p>", {"B3": "30", "B10": "90"})], (9, 10, 11, 12), pics=["goal-seek-three-boxes"]),
    concept("goal-seek", "The break-even point",
            "<p>Before the break-even point you lose money. After it you make a profit.</p>",
            ["Break-even point"],
            ["Find the cell with the profit.", "Use Goal Seek with 0 in To value.", "Change the number that you sell, or the price.", "If the answer is not a whole number, round it up."],
            NEAR_BOX,
            ("Keyrings", "<p>Use Goal Seek on <strong>B10</strong>, To value <strong>0</strong>, By changing cell <strong>B3</strong>. Is the answer a whole number?</p>", plan("Keyrings", *KEYS, target=["B3"], open=["B3"], adv=["goalseek"]),
             ["The answer is 33.33.", "With 33 keyrings, the club still loses 1 dollar. It must sell 34."], None, {"B10": "-40"}),
            [("33.33, so 33 keyrings", "33 keyrings do not cover all the costs.", "34 keyrings")],
            [task("Medium", "Sell enough calendars", "<p>A club pays for a calendar design. Use <strong>Goal Seek</strong> to find how many calendars it must sell to <strong>break even</strong>.</p>", plan("Calendars", *CAL, target=["B3"], open=["B3"], adv=["goalseek"]),
                  ["Goal Seek: B10 to 0 by changing B3"], "<p>Each calendar brings in 9 \u2212 4 = 5 dollars. 180 \u00f7 5 = 36, so the club must sell 36.</p>", {"B3": "36", "B10": "0"})], (13,), part="break-even-point", pics=["break-even"]),
    concept("testing-a-model", "Testing a model",
            "<p>A model with a mistake is worse than no model, because people believe it. Test it before you use it.</p>",
            ["Expected result", "Actual result", "Logic error"],
            ["Choose normal, extreme and abnormal data. Test the numbers where something changes.", "Work out the expected result yourself.", "Type the data and read the actual result.", "Compare the two results.", "If they are different, look at the formula. Fix it and test again."],
            EXAM_TEST,
            ("Library fees", "<p>You pay $2 for each day, but never more than $12. Work out the fee for <strong>5</strong>, <strong>6</strong> and <strong>9</strong> days. Then type each number in <strong>B3</strong>.</p>", model(LATE, ["B3"], ["B3"], w={"A": 176}, bold=["A1", "A7", "B7"]),
             ["The right answers are 10, 12 and 12.", "6 days is a good test, because the fee reaches its limit there."], None, {"B7": "8"}),
            [("Testing only with 4 days", "The limit of $12 is never used, so a mistake there stays hidden.", "Test 5, 6 and 9 days"), ("Expected result: it works", "Nobody can compare this with the actual result.", "Expected result: 12")],
            [task("Medium", "Free delivery", "<p>Orders of <strong>$50 or more</strong> have free delivery. An order of exactly 50 still pays 6. Fix the formula in <strong>B6</strong>.</p>", model(SHIP, ["B6"], ["B3", "B6"], w={"A": 176}, bold=["A1", "A7", "B7"]),
                  ["B6: =IF(B3>=50,0,B4)"], "<p><strong>&gt;50</strong> leaves out 50 itself. <strong>&gt;=50</strong> means 50 or more, so the total is 50.</p>", {"B6": "0", "B7": "50"})], (14, 15, 16, 17)),
    concept("testing-a-model", "What a model cannot tell you",
            "<p>A model can pass every test and still be wrong about real life.</p>",
            ["Simplified"],
            ["Look at each assumption. How sure are you?", "Ask what the model leaves out, such as bad weather.", "Change one assumption and see how much the profit moves.", "Tell people that the result is a forecast."],
            None,
            ("The smoothie stall again", "<p>Change the price in <strong>B4</strong> to <strong>20</strong>. Do you believe the new profit?</p>", plan("Smoothie stall", *SMOOTH, target=["B4"], open=["B3", "B4"]),
             ["The model says 880, because it still sells 50 smoothies.", "In real life, almost nobody pays $20 for a smoothie. The model does not know that."], None, {"B10": "80"}),
            [("The model says so, so it is true", "The model only repeats your own guesses.", "The model gives a forecast")],
            [task("Easy", "A lower price", "<p>At a price of <strong>3</strong>, you expect to sell <strong>80</strong> smoothies. Change <strong>both</strong> inputs. Is the profit higher than 80?</p>", plan("Smoothie stall", *SMOOTH, target=["B3", "B4"], open=["B3", "B4"]),
                  ["B3: 80", "B4: 3"], "<p>The profit is 75, so it is a little lower. But remember that 80 is only a guess.</p>", {"B10": "75"})], (18,), part="what-a-model-cannot-tell-you", pics=[]),
]


def main():
    used = [t["term"] for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted(T) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    out = {"title": "Section 9 Notes: What-if Models",
           "summary": "Notes for Excel Advanced Section 9: building a model, scenarios, what-if tables, Goal Seek, the break-even point and testing.",
           "concepts": CONCEPTS}
    (XC / "notes-9.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-9.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
