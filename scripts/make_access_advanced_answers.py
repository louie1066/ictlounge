"""Makes the model answer PDFs of Access Advanced for the sections with ERDs, queries, reports, forms and menus (files/access-advanced/section-N-model-answer.pdf, A4).
Everything but the ERDs comes from the solution of the exam task and the code of the practice window, so it cannot be different. The ERDs are drawn from the same solution lines.
Needs Node, Playwright and Chrome, and a built website (build/css). Run: python3 scripts/make_access_advanced_answers.py [section numbers]"""
import html
import json
import subprocess
import sys

from playwright.sync_api import sync_playwright

import make_access_advanced_practice as P
from access_advanced_lib import ent, foot, svg
from make_access_igcse_answers import CSS, points, report

ROOT, OUT, task = P.P.ROOT, P.P.OUT, P.task
esc = html.escape
JS = """const X=require('./js/access-advanced.js'),A=require('./js/access-course.js'),[b,s]=JSON.parse(require('fs').readFileSync(0,'utf8')),st=A.parseSolution(s.join('\\n'),b);
const near=(q,c)=>c.x?'':c.t||q.tb.find(n=>{const t=A.tableOf(st,n);return t&&t.fields.some(f=>f.n===c.f)})||q.tb[0];
const show=r=>({head:r.fields.map(f=>f.n),rows:r.rows.map(x=>x.v.map((v,i)=>[r.fields[i].t,A.showValue(r.fields[i].t,v,r.fields[i].f,r.fields[i].p)]))});
const TT={row:'Row Heading',col:'Column Heading',value:'Value'};
console.log(JSON.stringify({queries:st.qs.map(q=>{const act=/^(make|append|update|delete)$/.test(q.k||''),r=act?null:A.runQuery(st,q);if(r&&r.bad){throw new Error(q.name+': '+r.bad)}
 return {name:q.name,kind:q.k||'',to:q.to||'',cols:q.cols.map(c=>({field:c.x?c.f+': '+c.x:c.f,table:near(q,c),total:q.g?c.g||'':'',cross:TT[c.cr]||'',sort:c.s===1?'Ascending':c.s===-1?'Descending':'',show:c.on,c:c.c,fm:c.fm||'',up:c.up||'',to:c.to||''})),...(r?show(r):{})}}),
 reports:st.rs.map(r=>({name:r.name,html:A.repHtml(st,r,'preview')})),
 forms:st.fs.map(f=>{const t=A.tableOf(st,f.of),v=t.rows[0].v,m=f.m,sub=m.sub,c=sub&&A.tableOf(st,sub.of);return {title:f.title,n:t.rows.length,btn:m.btn||[],calc:(m.cb||[]).map(x=>[x.l,X.formCalc(st,f,x,v).text,x.s]),box:f.box.map(x=>{const i=t.fields.findIndex(y=>y.n===x.f),k=t.fields[i];return [x.l,A.showValue(k.t,v[i],k.f,k.p)]}),sub:sub&&{of:sub.of,head:sub.fields,rows:X.subRows(st,f,v).map(r=>sub.fields.map(n=>{const i=c.fields.findIndex(y=>y.n===n),k=c.fields[i];return A.showValue(k.t,r.v[i],k.f,k.p)}))}}}),menus:st.mn||[]}))"""


def made(s, more=(), base=None):
    return json.loads(subprocess.run(["node", "-e", JS], input=json.dumps([base or s["base"], [*s["solution"], *more]]), check=True, stdout=subprocess.PIPE, text=True, cwd=ROOT).stdout)


def table(head, rows, cls="t"):
    return f'<table class="{cls}"><thead><tr>{"".join(f"<th scope=col>{esc(x)}</th>" for x in head)}</tr></thead><tbody>' + "".join("<tr>" + "".join(f'<td class="{"num" if isinstance(c, list) and c[0] in ("number", "money", "date") else ""}">{esc(c[1] if isinstance(c, list) else c)}</td>' for c in r) + "</tr>" for r in rows) + "</tbody></table>"


def query(q, n, words, asked=""):
    cols = q["cols"]
    up = q["kind"] == "update"
    lines = [("Field", "field"), ("Table", "table")] + [(a, k) for a, k in (("Total", "total"), ("Crosstab", "cross"), ("Sort", "sort"), ("Append To", "to"), ("Update To", "up")) if any(c[k] for c in cols)]
    small = lambda v: esc(v).replace("[", "<wbr>[").replace("_", "_<wbr>").replace(",", ",<wbr>")
    grid = "".join(f'<tr><th scope="row">{a}:</th>{"".join(f"<td>{small(c[k])}</td>" for c in cols)}</tr>' for a, k in lines)
    if q["kind"] in ("", "make"):
        grid += '<tr><th scope="row">Show:</th>' + "".join(f'<td><span class="box">{"&#10003;" if c["show"] else "&nbsp;"}</span></td>' for c in cols) + "</tr>"
    grid += "".join(f'<tr><th scope="row">{a}:</th>{"".join(f"<td>{small(c["c"][i])}</td>" for c in cols)}</tr>' for i, a in enumerate(("Criteria", "or")) if not i or any(c["c"][i] for c in cols))
    if any(c["fm"] for c in cols):
        grid += '<tr><th scope="row">Format:</th>' + "".join(f"<td>{esc(c['fm'])}</td>" for c in cols) + "</tr>"
    size = "8pt" if sum(len(c["field"]) for c in cols) > 75 else "9.5pt"
    out = f'<section><h2>{n}{esc(q["name"])}</h2><p>{words}</p><p class="cap">Design View</p><table class="t g" style="--g:{size}"><tbody>{grid}</tbody></table>'
    if "rows" in q:
        out += f'<p class="cap">Result{asked}: {len(q["rows"])} record{"s" if len(q["rows"]) != 1 else ""}</p>' + table(q["head"], q["rows"])
    return out + "</section>"


def form(f, n, words):
    rows = "".join(f'<div class="fr" style="margin-bottom:8px"><b>{esc(a)}</b><span>{esc(b)}</span></div>' for a, b in [*f["box"], *[c[:2] for c in f["calc"]]])
    sub = f'<p class="cap">{f["sub"]["of"]} (the subform)</p>' + table(f["sub"]["head"], f["sub"]["rows"])
    return f'<section><h2>{n}The form</h2><p>{words}</p><div class="form" style="font-size:11pt"><p class="ft" style="font-size:18pt">{esc(f["title"])}</p>{rows}{sub}<p>{" ".join(f"<span class=btn>{b}</span>" for b in f["btn"])}</p><p>Record: 1 of {f["n"]}</p></div></section>'


def picture(alt, parts, h, w=640):
    return f'<div class="erd">{svg(alt, parts, h=h, w=w)}</div>'


def section_1():
    P1 = picture("The conceptual ERD", [*ent(10, 40, 180, "Presenters", ["PresenterID", "Presenter_Name"], size=18), *ent(250, 40, 170, "Shows", ["ShowID", "PresenterID", "Show_Name", "Show_Date"], size=18), *ent(250, 290, 170, "Plays", ["ShowID", "SongID", "Start_Minute"], size=18), *ent(480, 290, 150, "Songs", ["SongID", "Song_Title", "Artist"], size=18), *foot(190, 100, 250, 100, "1", "M"), *foot(335, 208, 335, 290, "1", "M"), *foot(480, 360, 420, 360, "1", "M")], 440)
    rows = lambda *r: table(("Field", "Data type", "Size", "Key"), r)
    return "Section 1: Design with ERDs", "Midnight Radio Station. Your boxes can be in other places. The names, the keys and the ends of the lines must be the same.", [
        f"<section><h2>Part 1: the conceptual ERD</h2><p>Boxes with round corners, no keys, no data types. Both crow\u2019s feet of the linking table are at Plays.</p>{P1}</section>",
        "<section><h2>Part 2: the physical ERD</h2><p>The lines are the same. Each box also has these details. PK is primary key, FK is foreign key.</p><h3>Shows</h3>" + rows(("ShowID", "Text", "5", "PK"), ("PresenterID", "Text", "5", "FK"), ("Show_Name", "Text", "20 to 60", ""), ("Show_Date", "Date/Time", "", ""))
        + "<h3>Plays</h3>" + rows(("ShowID", "Text", "5", "PK, FK"), ("SongID", "Text", "5", "PK, FK"), ("Start_Minute", "Integer", "", "PK")) + "<h3>Songs</h3>" + rows(("SongID", "Text", "5", "PK"), ("Song_Title", "Text", "20 to 60", ""), ("Artist", "Text", "20 to 60", "")) + "</section>",
        points("Check your drawing", ["There is no line between Shows and Songs. Plays is between them.", "The primary key of Plays has three fields, because a show can play a song two times.", "A foreign key has the same data type and size as the primary key that it comes from."])]


def queries(n, *words):
    """Every query of the exam task of section n, with the words for each. (words, extra steps, what was typed)."""
    out, seen, k = [], set(), 0
    les = json.loads((P.P.PC / f"section-{n}.json").read_text(encoding="utf-8"))["lessons"][-1]
    for s in [x for x in les["steps"] if x["type"] == "code"]:
        for q in made(s)["queries"]:
            if q["name"] not in seen:
                seen.add(q["name"])
                w = words[k] if k < len(words) else ("", "")
                out.append(query(q, f"{k + 1}. ", w[0], w[1]))
                k += 1
    return out


def section_4():
    return "Section 4: Queries That Ask, and Smarter Calculations", "Sunrise Balloon Rides. Compare your queries with these.", [*queries(4, ("The rule is a question in square brackets, so the user types the value. The join sign &amp; puts the texts together.", " for the answers Green Valley and 4"), ("The two IIf functions have the same test: 6 or more guests. 10% off leaves 90%, so the calculation has *0.9.", "")),
        points("Check your queries", ["The names of the new fields are exact, with a colon after them.", "The questions are in square brackets.", "Run each query two times with different answers."])]


def section_5():
    words = ("One line for each club. Length_cm is Where, so it only chooses the trains and does not show.", "A crosstab: the regions down the side, the scales across the top. An empty box means that there is no train.", "This query is ready on the web page. In Access you make it first.", "It uses the query Average by scale, not the table.")
    return "Section 5: Summary, Crosstab and Nested Queries", "Whistle Stop Model Railway. Compare your queries with these.", queries(5, *[(w, "") for w in words])


def section_7():
    s = task(7)
    d = made(s, ["[Open For sale with: 100]"])
    return "Section 7: Grouped Reports and Exports", "Blue Door Art Gallery. Your colours, and the sizes of your columns, can be different.", [
        query(d["queries"][0], "1. ", "Make this query first. It asks for the lowest price and leaves out sold works. Sold has no tick in Show.", " for the answer 100"),
        report(d["reports"][0], "2. ", "The report for the answer 100, in Print Preview."),
        points("Check your report", ["The header has the formula =\"Works from \" &amp; [Lowest price], with the same question as the query.", "Each group footer has =Count(*). The report footer has =Sum([Price]).", "The highest price is first in each group.", "The file for-sale.rtf opens in a word processor, and no column is cut off."])]


def section_8():
    a, b = made(task(8)), made(task(8, -1, 1))
    m = b["menus"][0]
    return "Section 8: Forms, Subforms and Menus", "Tall Tales Puppet Theatre. Your colours, sizes and words can be different.", [
        form(a["forms"][0], "1. ", "The form shows one play, and the subform shows its shows. All seats is =Sum([Seats]) of the subform."),
        "<section><h2>2. The switchboard</h2><p>" + esc(m["name"]) + "</p>" + table(("Text", "Command", "Object"), [(x[0], "Exit Application" if x[1] == "Exit" else x[1], x[2]) for x in m["items"]]) + "</section>",
        points("Check your work", ["The subform changes when you go to the next play.", "In real Access, All seats needs two steps: a text box with =Sum([Seats]) in the form footer of the subform, and a text box on the main form that reads it.", "Every line of the switchboard opens the right object, and the last one closes the database."])]


def section_10():
    a4, a5 = (task(10, "practice-paper-1", k) for k in (3, 4))
    b3, b4, b5 = (task(10, "practice-paper-2", k) for k in (2, 3, 4))
    A5, B4, B5 = made(a5), made(b4), made(b5, ["[Open Town jobs with: Larkhill]"])
    erd = picture("The ERD of Paper 1", [*ent(10, 30, 200, "Customers", ["CustomerID", "Customer_Name", "Town"], size=18, marks={0: "PK"}), *ent(330, 30, 200, "Orders", ["OrderID", "CustomerID", "Order_Date"], size=18, marks={0: "PK", 1: "FK"}), *ent(330, 250, 200, "Order_Lines", ["OrderID", "FlowerID", "Stems"], size=18, marks={0: "PK FK", 1: "PK FK"}), *ent(10, 230, 200, "Flowers", ["FlowerID", "Flower_Name", "Season", "Stem_Price", "In_Stock"], size=18, marks={0: "PK"}), *foot(210, 95, 330, 95, "1", "M"), *foot(430, 168, 430, 250, "1", "M"), *foot(210, 320, 330, 320, "1", "M")], 440)
    return "Section 10: Practice Papers", "Compare your work with these pages. The tables, keys and relationships are in the .accdb files.", [
        f"<section><h2>Paper 1, Part 1</h2><p>The logical ERD. PK is primary key, FK is foreign key.</p>{erd}</section>",
        "<section><h2>Paper 1, Part 2</h2>" + table(("Field", "Data type", "Size", "Key"), [("FlowerID", "Text", "5", "PK"), ("Flower_Name", "Text", "15 to 30", ""), ("Season", "Text", "6 to 15", ""), ("Stem_Price", "Currency", "", ""), ("In_Stock", "Integer", "", "")]) + "</section>",
        query(made(a4)["queries"][0], "Paper 1, Part 4: ", "All the lines of the orders, with four tables."), report(A5["reports"][0], "Paper 1, Part 5: ", "Groups by customer, with a total for each one and a total at the end."),
        "<section><h2>Paper 2, Part 1</h2><p>Primary keys are in bold.</p><ul><li>Owners (<b>OwnerID</b>, Owner_Name, Owner_Town)</li><li>Jobs (<b>JobID</b>, Job_Date, OwnerID)</li><li>Parts (<b>PartID</b>, Part_Name, Part_Price)</li><li>Job_Parts (<b>JobID</b>, <b>PartID</b>, Quantity)</li></ul></section>",
        query(made(b3)["queries"][0], "Paper 2, Part 3: ", "The query asks for the town.", " for the answer Larkhill"), *[query(q, "Paper 2, Part 4: ", w) for q, w in zip(B4["queries"], ("The parts for each town.", "Run it once only. Tiny house changes from 4.80 to 5.28, and Snow mix from 2.25 to 2.475. Access shows this price as 2.48."))],
        report(B5["reports"][0], "Paper 2, Part 5: ", "The report for the answer Larkhill.")]


SECTIONS = {1: section_1, 4: section_4, 5: section_5, 7: section_7, 8: section_8, 10: section_10}
MORE = "table.g { max-width: 178mm; } .erd { width: 150mm; margin: 0 0 4mm; } .erd svg { width: 100%; height: auto; } main h3 { margin: 0 0 1.5mm; font-size: 11.5pt; } .btn { display: inline-block; margin-right: 2mm; padding: 1mm 3mm; border: 1px solid #475569; border-radius: 1.5mm; background: #e2e8f0; font-size: 10pt; }"
if __name__ == "__main__":
    site = (ROOT / "build" / "css" / "styles.css").as_uri()
    with sync_playwright() as p:
        g = p.chromium.launch(executable_path="/usr/bin/google-chrome").new_page()
        for n in [int(x) for x in sys.argv[1:]] or SECTIONS:
            title, intro, parts = SECTIONS[n]()
            f = ROOT / "build" / "answer.tmp.html"
            f.write_text(f'<!DOCTYPE html><html lang="en" data-theme="light"><head><meta charset="utf-8"><title>Access for A-Level IT, {title}. Model answer</title><link rel="stylesheet" href="{site}"><style>{CSS}{MORE}</style></head><body><main><h1>{title}. Model answer</h1><p>Access for A-Level IT. {intro}</p>{"".join(parts)}'
                         '<p class="foot">Compute Lounge, computelounge.com. Microsoft and Access are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft or by any exam board.</p></main></body></html>', encoding="utf-8")
            g.goto(f.as_uri())
            g.pdf(path=str(OUT / f"section-{n}-model-answer.pdf"), prefer_css_page_size=True, print_background=True, tagged=True)
            f.unlink()
            print("wrote", f"section-{n}-model-answer.pdf")
