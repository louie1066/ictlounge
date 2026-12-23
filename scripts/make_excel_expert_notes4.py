"""Builds content/excel-expert/notes-4.json (Excel Expert, Section 4 notes). Run: python3 scripts/make_excel_expert_notes4.py  (after make_excel_expert_section4.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_expert_section4.py, and the lesson pictures. Its data (a made-up curtain shop) is
different from the lessons'. Each practice solution is worked out by the page engine (needs node), and the results in "shows" must come out."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_expert_section4 import XC, T, REM, IFS_BOX, LET_BOX, LAMBDA_BOX, EDIT_BOX, STAMP_BOX, WEEKEND_BOX, CLOCK, NAMED, DATES, grid, at  # noqa: E402
from make_excel_advanced_section2 import table, down, filled  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-4.json").read_text(encoding="utf-8"))["lessons"]}
JS = """const R=process.argv[1]+'/';for(const [n,f] of [['ExcelEntry','entry'],['ExcelTables','tables'],['ExcelTeam','team'],['ExcelArrays','arrays'],['ExcelFunctions','functions'],['ExcelAdvanced','advanced']])globalThis[n]=require(R+'excel-'+f+'.js');const A=globalThis.ExcelAdvanced,X=require(R+'excel-course.js');
const i=JSON.parse(require('fs').readFileSync(0,'utf8')),d=A.solve(i.sheet,i.lines),s=d.sheets[0],h=X.makeSheet(s.cells,d.names),v={};
for(let c=65;c<73;c++)for(let r=1;r<16;r++){const k=String.fromCharCode(c)+r;if(s.cells[k]||h.spill(k))v[k]=X.display(h.value(k))}
console.log(JSON.stringify({cells:s.cells,vals:v,fmt:s.fmts,named:d.names}))"""


def solve(sh, lines, shows=None):
    """The starter after its solution lines. shows: {"D2": ["36", "30"]} is what the cells must show from D2 down, and the cell after them must be empty; {"D2": "36"} is one cell."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js")], input=json.dumps({"sheet": sh, "lines": lines}), capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr)
    got = json.loads(run.stdout)
    for key, want in (shows or {}).items():
        if isinstance(want, str):
            assert got["vals"].get(key) == want, (key, got["vals"].get(key), want)
            continue
        have = [got["vals"].get(f"{key[0]}{int(key[1:]) + n}") for n in range(len(want) + 1)]
        assert have == [*want, None], (key, have, want)
    return {k: v for k, v in sh.items() if k not in ("open", "target")} | {"cells": got["cells"]} | ({"fmt": got["fmt"]} if "dates" in sh["adv"] and got["fmt"] else {}) | ({"named": got["named"]} if got["named"] else {})


def terms(*words):
    return [{"term": w.split("|")[0], "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    solve(example[2], [], example[4])   # the results that the text talks about
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


W = {"A": 70, "B": 70, "C": 70, "D": 74, "E": 74, "F": 74}
WD = {"A": 70, "B": 96, "C": 70, "D": 96, "E": 24, "F": 98}
CURTAIN = [["Sofia", "120", "200"], ["Tom", "90", "150"], ["Uma", "200", "240"], ["Vic", "150", "100"]]   # width and length in cm
CLOTH = [["Sofia", "CO"], ["Tom", "LI"], ["Uma", "VE"], ["Vic", "CO"], ["Will", "SI"]]
FIT = [["Sofia", "22/3/2027"], ["Tom", "17/3/2027"], ["Uma", "9/4/2027"]]
SEW = [["Sofia", "16/3/2027", "3"], ["Tom", "18/3/2027", "2"], ["Uma", "24/3/2027", "4"]]
OFF = {"F1": "Holidays", "F2": "26/3/2027", "F3": "29/3/2027"}
CP = "=LAMBDA(width,length,width*length*0.003)"


CONCEPTS = [
    concept("switch-function", "SWITCH",
            "<p>SWITCH compares one value with a list. It is shorter than many IFs when you work with exact codes.</p>",
            ["SWITCH", "Expression", "Value and result", "Default"],
            ["Type =SWITCH( and click the cell with the code.", "Type a pair: what to look for, then what to show.", "Add a pair for every code.", "At the end, add one default for everything else.", "Close the bracket, press Enter and fill down."],
            IFS_BOX,
            ("A curtain shop", "<p>C2 to C6 turn the code of the cloth into a word. Change <strong>B6</strong> to <strong>VE</strong>. What happens?</p>",
             grid(table(["Name", "Code", "Cloth"], CLOTH) | filled("C", '=SWITCH(B{r},"CO","Cotton","LI","Linen","VE","Velvet","Check")', 2, 6), 4, 8, W, open=["B6"], target=["B6"]),
             ["At first, Will has the code SI. It is not in the list, so C6 shows Check.", "With VE, C6 shows Velvet."], {"C2": ["Cotton", "Linen", "Velvet", "Cotton", "Check"]}),
            [('=SWITCH(B2,">50","Large","Small")', "SWITCH looks for the text >50. It does not compare numbers.", '=IFS(B2>50,"Large",TRUE,"Small")'), ('=SWITCH(B2,"CO","Cotton","LI","Linen")', "Any other code shows #N/A.", '=SWITCH(B2,"CO","Cotton","LI","Linen","Check")')],
            [task("Easy", "Yes or no", "<p>In <strong>C2</strong>, show <strong>Yes</strong> for Y, <strong>No</strong> for N and <strong>Ask</strong> for anything else. Fill it down to C5.</p>",
                  grid(table(["Name", "Paid", "Word"], [["Sofia", "Y"], ["Tom", "N"], ["Uma", "?"], ["Vic", "y"]]), 4, 7, W, target=at("C", 2, 5)), down("C", '=SWITCH(B{r},"Y","Yes","N","No","Ask")', 2, 5), "<p>The small y counts as Y. The question mark gives the default.</p>", {"C2": ["Yes", "No", "Ask", "Yes"]}),
             task("Medium", "The price of the cloth", "<p>One metre costs 12 for <strong>CO</strong>, 18 for <strong>LI</strong> and 30 for <strong>VE</strong>. For any other code, show 0. In <strong>D2</strong>, multiply the metres by the price. Fill it down to D5.</p>",
                  grid(table(["Name", "Code", "Metres", "Price"], [["Sofia", "CO", "3"], ["Tom", "LI", "2"], ["Uma", "VE", "5"], ["Will", "SI", "4"]]), 5, 7, W, target=at("D", 2, 5)), down("D", '=C{r}*SWITCH(B{r},"CO",12,"LI",18,"VE",30,0)', 2, 5), "<p>The results are numbers, so they have no quotation marks.</p>", {"D2": ["36", "36", "150", "0"]})], (1, 2, 3, 4)),
    concept("let-function", "LET",
            "<p>LET gives a name to a part of a formula. You write that part once, and you can use its name many times.</p>",
            ["LET", "Name", "Name value", "Calculation"],
            ["Look for a sum that you use two times or more.", "Type =LET( and choose a clear name for it.", "Type a comma and the sum itself.", "Add more names in the same way, if you need them.", "Finish with the calculation. Use the names there."],
            LET_BOX,
            ("Big curtains cost less", "<p>The price is width × length × 0.003. If it is over 100, the customer gets 20 off. Change <strong>100</strong> in <strong>D2</strong> to <strong>60</strong>.</p>",
             grid(table(["Name", "Width", "Length", "Price"], CURTAIN) | filled("D", "=LET(price,B{r}*C{r}*0.003,IF(price>100,price-20,price))", 2, 5), 5, 7, W, open=["D2"], target=["D2"]),
             ["At first, only Uma gets a discount: 144 - 20 = 124.", "With 60 in D2, Sofia gets one too: 72 - 20 = 52."], {"D2": ["72", "40.5", "124", "45"]}),
            [('=LET("price",B2*C2,price*2)', "The name is in quotation marks, so Excel thinks it is text.", "=LET(price,B2*C2,price*2)"), ("=LET(price,B2*C2)", "The calculation is missing.", "=LET(price,B2*C2,price*2)")],
            [task("Easy", "Name the area", "<p>In <strong>D2</strong>, show the area in square metres: width × length ÷ 10000. Use LET and the name <strong>area</strong> for B2*C2. Fill it down to D5.</p>",
                  grid(table(["Name", "Width", "Length", "Area"], CURTAIN), 5, 7, W, target=at("D", 2, 5)), down("D", "=LET(area,B{r}*C{r},area/10000)", 2, 5), "<p>The name area stands for B2*C2. The last part divides it by 10000.</p>", {"D2": ["2.4", "1.35", "4.8", "1.5"]}),
             task("Medium", "Two names", "<p>Cloth costs width × 0.2. Sewing costs length × 0.1. In <strong>D2</strong>, add them up. Use the names <strong>cloth</strong> and <strong>sewing</strong>. Fill it down to D5.</p>",
                  grid(table(["Name", "Width", "Length", "Cost"], CURTAIN), 5, 7, W, target=at("D", 2, 5)), down("D", "=LET(cloth,B{r}*0.2,sewing,C{r}*0.1,cloth+sewing)", 2, 5), "<p>Name, value, name, value, calculation. The end shows the idea: cloth plus sewing.</p>", {"D2": ["44", "33", "64", "40"]})], (5, 6, 7, 8)),
    concept("lambda-function", "LAMBDA",
            "<p>LAMBDA makes a new function. You decide what goes in and what comes out.</p>",
            ["LAMBDA", "Parameter", "Call", "#CALC!"],
            ["Write a normal formula first and check the answer.", "Decide which values can change. Give each one a name.", "Type =LAMBDA( and the names, with commas.", "Add the calculation as the last part and close the bracket.", "Call it: add the real values in brackets."],
            LAMBDA_BOX,
            ("Curtains with a hem", "<p>A curtain needs 20 cm extra at the end. D2 has a function with one parameter. Change <strong>20</strong> in <strong>D2</strong> to <strong>30</strong>.</p>",
             grid(table(["Name", "Width", "Length", "Cut"], CURTAIN[:1]) | {"D2": "=LAMBDA(length,length+20)(C2)"}, 5, 5, W, open=["D2"], target=["D2"]),
             ["At first: 200 + 20 = 220.", "With 30, D2 shows 230."], {"D2": "220"}),
            [("=LAMBDA(width,width*2)", "There is no call, so you see #CALC!.", "=LAMBDA(width,width*2)(B2)"), ("=LAMBDA(width,length,width*length)(B2)", "Two parameters need two values.", "=LAMBDA(width,length,width*length)(B2,C2)")],
            [task("Easy", "Double width", "<p>A curtain with folds needs <strong>two times</strong> the width. In <strong>D2</strong>, write a LAMBDA with the parameter <strong>width</strong> and call it with B2. Fill it down to D5.</p>",
                  grid(table(["Name", "Width", "Length", "Folds"], CURTAIN), 5, 7, W, target=at("D", 2, 5)), down("D", "=LAMBDA(width,width*2)(B{r})", 2, 5), "<p>B2 is the value. It goes in the place of width.</p>", {"D2": ["240", "180", "400", "300"]}),
             task("Medium", "The same call, a new rule", "<p>In <strong>D2</strong>, write a LAMBDA with <strong>width</strong> and <strong>length</strong>. It shows <strong>Wide</strong> if the width is more than the length, and <strong>Long</strong> if not. Fill it down to D5.</p>",
                  grid(table(["Name", "Width", "Length", "Shape"], CURTAIN), 5, 7, W, target=at("D", 2, 5)), down("D", '=LAMBDA(width,length,IF(width>length,"Wide","Long"))(B{r},C{r})', 2, 5), "<p>The calculation can be any formula, and the answer can be text.</p>", {"D2": ["Long", "Long", "Long", "Wide"]})], (9, 10, 11, 12)),
    concept("name-your-own-function", "Name Your Own Function",
            "<p>Save a LAMBDA with a name. Then you use it like SUM, and you change it in one place.</p>",
            ["Named function", "Name Manager", "Refers to", "Comment"],
            ["Test the LAMBDA in a cell.", "Copy it, but not the call at the end.", "Click Formulas > Define Name.", "Type a name and a comment. Paste the LAMBDA in Refers to and click OK.", "Use the name in your cells."],
            EDIT_BOX,
            ("The price of a curtain", "<p>CURTAINPRICE is saved in this sheet. Open the <strong>Name Manager</strong>, click <strong>Edit</strong> and change <strong>0.003</strong> to <strong>0.004</strong>.</p>",
             grid(table(["Name", "Width", "Length", "Price"], CURTAIN) | filled("D", "=CURTAINPRICE(B{r},C{r})", 2, 5), 5, 7, W, named={"CURTAINPRICE": CP + "\nPrice from width and length in cm"}, **NAMED),
             ["At first, the prices are 72, 40.5, 144 and 45.", "After one change, they are 96, 54, 192 and 60."], {"D2": ["72", "40.5", "144", "45"]}),
            [("Refers to: =LAMBDA(width,width*2)(B2)", "This saves one answer, not a function.", "Refers to: =LAMBDA(width,width*2)"), ("A function with the name F1 or TAX2", "These look like cells.", "Use a word, such as WITHTAX")],
            [task("Easy", "Your first one", "<p>Make a function with the name <strong>HEM</strong>. It has one parameter, <strong>length</strong>, and adds <strong>20</strong> to it. Use it in <strong>D2</strong> with C2, and fill it down to D5.</p>",
                  grid(table(["Name", "Width", "Length", "Cut"], CURTAIN), 5, 7, W, target=at("D", 2, 5), **NAMED), ["Define HEM: =LAMBDA(length,length+20)", *down("D", "=HEM(C{r})", 2, 5)], "<p>Refers to holds =LAMBDA(length,length+20), with no call.</p>", {"D2": ["220", "170", "260", "120"]}),
             task("Challenge", "A discount inside", "<p>Change <strong>CURTAINPRICE</strong>: if the price is over <strong>100</strong>, the customer gets 20 off. Use LET inside the LAMBDA. Do not change column D.</p>",
                  grid(table(["Name", "Width", "Length", "Price"], CURTAIN) | filled("D", "=CURTAINPRICE(B{r},C{r})", 2, 5), 5, 7, W, named={"CURTAINPRICE": CP}, **NAMED), ["Define CURTAINPRICE: =LAMBDA(width,length,LET(price,width*length*0.003,IF(price>100,price-20,price)))"], "<p>Refers to is now =LAMBDA(width,length,LET(price,width*length*0.003,IF(price&gt;100,price-20,price))). Only Uma pays less.</p>", {"D2": ["72", "40.5", "124", "45"]})], (13, 14, 15, 16)),
    concept("today-and-now", "TODAY and NOW",
            "<p>TODAY gives the date. NOW gives the date and the time. Both change when Excel calculates.</p>" + CLOCK,
            ["TODAY", "NOW", "Recalculate", "Date stamp"],
            ["Type =TODAY() in one cell at the top or at the side.", "In your other formulas, use that cell with $ signs.", "For days to go, take the later date minus today.", "To test another day, type a date over TODAY.", "For a date that must stay, type it."],
            STAMP_BOX,
            ("Days until the visit", "<p>A worker visits the customers to hang the curtains. Type <strong>1/4/2027</strong> in <strong>D2</strong>. Whose visit is still to come?</p>",
             grid(table(["Name", "Visit", "Days"], FIT) | {"D1": "Today", "D2": "=TODAY()"} | filled("C", "=B{r}-$D$2", 2, 4), 4, 6, WD, open=["D2"], target=["D2"], fmt={"D2": {"nf": "shortdate"}}, **DATES),
             ["On 17 March, the days are 5, 0 and 23. Tom's visit is today.", "On 1 April, only Uma's visit is still to come, in 8 days."], {"C2": ["5", "0", "23"]}),
            [("=TODAY", "Without brackets, Excel looks for a name and shows #NAME?.", "=TODAY()"), ("=NOW() as the time when a parcel left", "The time changes at the next calculation.", "Type the time")],
            [task("Easy", "One week", "<p>In <strong>B2</strong>, show today's date with a function. In <strong>B3</strong>, show the date <strong>7 days</strong> after B2.</p>",
                  grid({"A1": "Day", "B1": "Date", "A2": "Today", "A3": "Next"}, 3, 5, WD, fill=False, target=["B2", "B3"], **DATES), ["B2: =TODAY()", "B3: =B2+7"], "<p>A date is a number, so you can add 7 to it.</p>", {"B2": ["46463", "46470"]}),
             task("Medium", "Soon or later?", "<p>In <strong>C2</strong>, show <strong>Soon</strong> if the visit is in <strong>7 days or less</strong>, and <strong>Later</strong> if not. Today is in D2. Fill it down to C4.</p>",
                  grid(table(["Name", "Visit", "When"], FIT) | {"D1": "Today", "D2": "=TODAY()"}, 4, 6, WD, target=at("C", 2, 4), fmt={"D2": {"nf": "shortdate"}}, **DATES), down("C", '=IF(B{r}-$D$2<=7,"Soon","Later")', 2, 4), "<p>Sofia: 5 days. Tom: 0 days. Uma: 23 days.</p>", {"C2": ["Soon", "Soon", "Later"]})], (17, 18, 19, 20)),
    concept("workday-and-networkdays", "WORKDAY and NETWORKDAYS",
            "<p>WORKDAY gives a date. NETWORKDAYS gives a number of days. Both leave out Saturdays and Sundays.</p>",
            ["Working day", "WORKDAY", "NETWORKDAYS", "Holidays"],
            ["Do you need a date? Use WORKDAY. Do you need a number? Use NETWORKDAYS.", "List your holidays in cells beside the table.", "WORKDAY: start date, number of days, holidays.", "NETWORKDAYS: first date, last date, holidays.", "Put $ signs in the holidays, fill down, and format WORKDAY answers as dates."],
            WEEKEND_BOX,
            ("When are the curtains ready?", "<p>Click <strong>F2</strong> and delete the first holiday. Which date changes?</p>",
             grid(table(["Name", "Start", "Days", "Ready"], SEW) | OFF | filled("D", "=WORKDAY(B{r},C{r},$F$2:$F$3)", 2, 4), 6, 6, WD, open=["F2"], target=["F2"], adv=["dates", "arrays"], fmt={f"D{r}": {"nf": "shortdate"} for r in (2, 3, 4)}),
             ["With both holidays, Uma's curtains are ready on 01/04/2027.", "Without the first one, they are ready one working day earlier, on 31/03/2027."], {"D2": ["46465", "46468", "46478"]}),
            [("=B2+5 for five working days", "This counts the weekend too.", "=WORKDAY(B2,5)"), ("=WORKDAY(B2,C2,F2:F3), filled down", "The holidays move down with the formula.", "=WORKDAY(B2,C2,$F$2:$F$3)")],
            [task("Easy", "A date in the past", "<p>The cloth must be here <strong>2 working days before</strong> the start. In <strong>D2</strong>, find this date for each customer. Fill it down to D4 and show short dates.</p>",
                  grid(table(["Name", "Start", "Days", "Cloth"], SEW), 6, 6, WD, target=at("D", 2, 4), adv=["dates", "arrays"]), [*down("D", "=WORKDAY(B{r},-2)", 2, 4), "Format D2:D4: Short date"], "<p>A minus number counts back. Two working days before Tuesday 16 March is Friday 12 March.</p>", {"D2": ["46458", "46462", "46468"]}),
             task("Medium", "How many days?", "<p>Count the working days from <strong>B2</strong> to <strong>B3</strong>, with both dates. Leave out the holidays in D2 and D3. Put the answer in <strong>B4</strong>.</p>",
                  grid({"A1": "Course", "B1": "Date", "D1": "Holidays", "A2": "First day", "A3": "Last day", "A4": "Days", "B2": "22/3/2027", "B3": "2/4/2027", "D2": "26/3/2027", "D3": "29/3/2027"}, 4, 6, WD | {"A": 78, "C": 24}, fill=False, target=["B4"], adv=["dates", "arrays"]), ["B4: =NETWORKDAYS(B2,B3,D2:D3)"], "<p>Two weeks have 10 working days. Take away 2 holidays, and 8 are left.</p>", {"B4": "8"})], (21, 22, 23, 24)),
]


def main():
    used = [(t["term"], t["say"]) for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    out = {"title": "Section 4 Notes: Formulas That Are Easy to Read",
           "summary": "Notes for Excel Expert Section 4: SWITCH, LET, LAMBDA, named functions, TODAY, NOW, WORKDAY and NETWORKDAYS.",
           "concepts": CONCEPTS}
    (XC / "notes-4.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-4.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
