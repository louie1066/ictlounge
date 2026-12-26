"""Makes the model answer PDFs of Access for IGCSE ICT for the sections with queries, reports, labels or forms (files/access-igcse/section-N-model-answer.pdf, A4).
Everything comes from the solution of the exam task and the same code as the practice window (js/access-course.js, js/access-igcse.js), with the styles of the website, so it cannot be different.
Needs Node, Playwright and Chrome, and a built website (build/css). Run: python3 scripts/make_access_igcse_answers.py [section numbers]"""
import html
import json
import subprocess
import sys

from playwright.sync_api import sync_playwright

from make_access_igcse_practice import OUT, ROOT, task

CSS = """@page { size: A4; margin: 14mm 15mm; } body { background: #fff; margin: 0; padding: 0; } main { margin: 0; padding: 0; } main { font: 11.5pt/1.45 Arial, sans-serif; color: #1f2937; } main h1 { font-size: 19pt; margin: 0 0 2mm; color: #8f2f33; } main h2 { font-size: 14pt; margin: 0 0 2mm; color: #8f2f33; }
section { break-inside: avoid; margin: 0 0 7mm; padding: 0; } main p { margin: 0 0 3mm; } table.t { border-collapse: collapse; margin: 0 0 4mm; font-size: 10.5pt; min-width: 0; } .t th, .t td { border: 1px solid #64748b; padding: 1mm 2.4mm; text-align: left; background: none; color: inherit; }
.t thead th { background: #e2e8f0; } table.g { font-size: var(--g, 9.5pt); } .g tbody th { background: #e2e8f0; text-align: right; } .t .num { text-align: right; } .cap { font-weight: 700; } .box { display: inline-block; width: 3.4mm; height: 3.4mm; border: 1px solid #475569; text-align: center; font-size: 8.5pt; line-height: 3.4mm; }
.paper { font-size: var(--z, 8pt); } .paper .acc-pages { display: block; min-width: 0; width: 100%; } .paper .acc-page { margin: 0 0 4mm; border: 1px solid #64748b; box-shadow: none; } .paper p { margin: 0; }
.form { width: 135mm; margin: 0 0 4mm; padding: 0 5mm 3mm; border: 1.5px solid #475569; border-radius: 2mm; } .form .ft { margin: 0 -5mm 3mm; padding: 2mm 5mm; color: #fff; background: #8f2f33; font-weight: 700; } .fr { display: grid; grid-template-columns: 50mm 1fr; align-items: center; } .fr span { border: 1px solid #64748b; padding: .8mm 2mm; min-height: 5mm; } .fr span.r { border: 0; }
main .foot { margin-top: 5mm; font-size: 9pt; color: #475569; } @media print { main { display: block !important; } }"""
JS = """const A=require('./js/access-course.js'),M=require('./js/access-igcse.js'),[b,s]=JSON.parse(require('fs').readFileSync(0,'utf8')),st=A.parseSolution(s.join('\\n'),b);
const near=(q,c)=>c.x?'':c.t||q.tb.find(n=>{const t=A.tableOf(st,n);return t&&t.fields.some(f=>f.n===c.f)})||q.tb[0];
console.log(JSON.stringify({queries:st.qs.map(q=>{const r=A.runQuery(st,q);if(r.bad){throw new Error(r.bad)}
 return {name:q.name,cols:q.cols.map(c=>({field:c.x?c.f+': '+c.x:c.f,table:near(q,c),sort:c.s===1?'Ascending':c.s===-1?'Descending':'',show:c.on,c:c.c,fm:c.fm||''})),head:r.fields.map(f=>f.n),rows:r.rows.map(x=>x.v.map((v,i)=>[r.fields[i].t,A.showValue(r.fields[i].t,v,r.fields[i].f,r.fields[i].p)]))}}),
 reports:st.rs.map(r=>({name:r.name,labels:!!r.lab,html:A.repHtml(st,r,'preview')})),
 forms:st.fs.map(f=>{const t=A.tableOf(st,f.of),r=t.rows[t.rows.length-1].v;return {title:f.title,m:f.m,n:t.rows.length,box:f.box.map(x=>{const i=t.fields.findIndex(y=>y.n===x.f),k=t.fields[i];return {label:x.l,kind:x.c||(k.t==='yesno'?'check':''),text:M.boxText(x,x.c==='radio'?r[i]:A.showValue(k.t,r[i],k.f))}})}})}))"""


def made(base, steps):
    return json.loads(subprocess.run(["node", "-e", JS], input=json.dumps([base, steps]), check=True, capture_output=True, text=True, cwd=ROOT).stdout)


def query(q, n, words):
    cols = q["cols"]
    lines = [("Field", [c["field"] for c in cols]), ("Table", [c["table"] for c in cols])] + ([("Sort", [c["sort"] for c in cols])] if any(c["sort"] for c in cols) else [])
    lines += [("Show", [c["show"] for c in cols]), ("Criteria", [c["c"][0] for c in cols])] + ([("or", [c["c"][1] for c in cols])] if any(c["c"][1] for c in cols) else []) + ([("Format", [c["fm"] for c in cols])] if any(c["fm"] for c in cols) else [])
    cell = lambda v: f'<td><span class="box">{"&#10003;" if v else "&nbsp;"}</span></td>' if isinstance(v, bool) else f"<td>{html.escape(v).replace('*[', '*<wbr>[').replace('_', '_<wbr>')}</td>"
    grid = "".join(f'<tr><th scope="row">{a}:</th>{"".join(cell(v) for v in b)}</tr>' for a, b in lines)
    body = "".join("<tr>" + "".join(f'<td class="{"num" if k in ("number", "money", "date") else ""}">{html.escape(v)}</td>' for k, v in r) + "</tr>" for r in q["rows"])
    small = "8pt" if sum(len(c["field"]) for c in cols) > 75 else "9.5pt"
    return (f'<section><h2>{n}{html.escape(q["name"])}</h2><p>{words}</p><p class="cap">Design View</p><table class="t g" style="--g:{small}"><tbody>{grid}</tbody></table>'
            f'<p class="cap">Result: {len(q["rows"])} records</p><table class="t" style="font-size:{"9.5pt" if len(cols) > 6 else "10.5pt"}"><thead><tr>{"".join(f"<th scope=col>{x}</th>" for x in q["head"])}</tr></thead><tbody>{body}</tbody></table></section>')


def report(r, n, words, size="7.4pt"):
    return f'<section><h2>{n}{html.escape(r["name"])}</h2><p>{words}</p><div class="paper" style="--z:{size}">{r["html"]}</div></section>'


def form(f, n, words):
    m = f["m"] or {"font": "Arial", "title": 18, "labels": 11, "boxes": 11, "gap": 8}
    tick = lambda b: f'<span class="r"><i class="box">{"&#10003;" if b["text"] == "Yes" else "&nbsp;"}</i></span>' if b["kind"] == "check" else f'<span{" class=r" if b["kind"] == "radio" else ""}>{html.escape(b["text"])}</span>'
    rows = "".join(f'<div class="fr" style="margin-bottom:{m["gap"]}px"><b style="font-size:{m["labels"]}pt">{html.escape(b["label"])}</b>{tick(b)}</div>' for b in f["box"])
    return f'<section><h2>{n}The form</h2><p>{words}</p><div class="form" style="font-family:{m["font"]},Carlito,Arial,sans-serif;font-size:{m["boxes"]}pt"><p class="ft" style="font-size:{m["title"]}pt">{html.escape(f["title"])}</p>{rows}<p>Record: {f["n"]} of {f["n"]}</p></div></section>'


def points(title, items):
    return f'<section><h2>{title}</h2><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></section>'


NAME = "Kai Moreno ZZ999 0123 stands for your own name, centre number and candidate number."


def one(n):
    s = task(n)
    return made(s["base"], s["solution"])


def section_4():
    a, b = one(4)["queries"]
    return "Section 4: Searching", "Silver Screen Props Store. Compare your two queries with these.", [
        query(a, "1. ", "Lamps or clocks with a value of 100 or more. The rule &gt;=100 is in both rows, because each row is a full rule. Kind is on the left of Value, because it is the main sort field."),
        query(b, "2. ", "Props with the word garden in the name, and props with no film. The two rules are in different rows, so one of them is enough. Access may show the first one as Like \"*garden*\".")]


def section_5():
    q, = one(5)["queries"]
    return "Section 5: Calculated Fields", "Rainbow Paint Workshop. Compare your query with this one.", [
        query(q, "", "The price of all the tins, and the price with 15% off. 15% off leaves 85%, so the second field has *0.85. Finish has no tick in Show, so you do not see it in the result."),
        points("Check the numbers", ["Take one order and use a calculator: litres, times tins, times the price of a litre.", "The names Full_Price and Sale_Price are typed exactly, with a colon after them.", "Both new fields show the pound sign and two decimal places."])]


def section_6():
    d = one(6)
    return "Section 6: Reports the Exam Way", "Starfield Planetarium. Your colours, and the sizes of your columns, can be different.", [
        query(d["queries"][0], "1. ", "Shows about the Moon or the planets, with the income of each visit. Topic has no tick in Show."), report(d["reports"][0], "2. ", f"The report in Print Preview, on one landscape page. {NAME} It must be in the page footer. The average is in the report footer, so it appears once."),
        points("Check your report", ["The title is Moon and Planet Shows, with the same capital letters.", "The records are in order of School, and then Show_Date.", "Every heading and every value can be read in full.", "The words Average income are next to the average, and the average has a pound sign and two decimal places."])]


def section_7():
    d = one(7)
    return "Section 7: Labels", "Bright Sparks Science Fair. Your labels can have another size, if there are two across the page.", [
        query(d["queries"][0], "1. ", "The entries of the age group Junior."), report(d["reports"][0], "2. ", "The labels in Print Preview, two across, in order of Last_Name. The name is bold and 14 points. There is a space between the two names, and the word Table is in front of the number.", "7.4pt")]


def section_8():
    d = one(8)
    return "Section 8: Data Entry Forms", "Sky High Drone Race. Your colours, and the sizes of your boxes, can be different.", [
        form(d["forms"][0], "1. ", "The form with the new pilot. Race_Class is a drop-down list, Skill_Level has three radio buttons, and Own_Drone is a check box."),
        points("2. Check your form", ["The title is Sign Up for the Drone Race, in 18 points.", "The list of Race_Class has Speed, Tricks and Obstacle, in this order.", "The radio buttons are Beginner, Average and Expert. The table keeps a number for them: Beginner is 1, Average is 2 and Expert is 3.",
                                              "Fee is not on the form. The space between the fields is the same everywhere.", "The new record is DR06. Look in the table Pilots: Skill_Level is 3."])]


def section_9():
    q, r = (task(9, "practice-paper-1", k) for k in (2, 3))
    a, b = made(q["base"], q["solution"]), made(r["base"], r["solution"])
    q2, l2 = (task(9, "practice-paper-2", k) for k in (1, 2))
    c, d = made(q2["base"], q2["solution"]), made(l2["base"], l2["solution"])
    return "Section 9: Practice Papers", "Compare your queries, reports and labels with these pages. The tables and relationships are in the .accdb files. " + NAME, [
        query(a["queries"][0], "Paper 1, Part 3: ", "Bookings of 15 or more people."), report(b["reports"][0], "Paper 1, Part 4: ", "The total income is in the report footer, so it appears once."),
        query(c["queries"][0], "Paper 2, Part 2: ", "Orders of honey, without the shops in the East, and with 10% off. 10% off leaves 90%, so the calculation has *0.9."), report(c["reports"][0], "Paper 2, Part 2: ", "The highest value of an order is at the top. The average has one decimal place."),
        query(d["queries"][0], "Paper 2, Part 3: ", "The shops in the North."), report(d["reports"][0], "Paper 2, Part 3: ", "The labels, two across. The first line is bold and 16 points.")]


SECTIONS = {4: section_4, 5: section_5, 6: section_6, 7: section_7, 8: section_8, 9: section_9}
if __name__ == "__main__":
    site = (ROOT / "build" / "css" / "styles.css").as_uri()
    with sync_playwright() as p:
        g = p.chromium.launch(executable_path="/usr/bin/google-chrome").new_page()
        for n in [int(x) for x in sys.argv[1:]] or SECTIONS:
            title, intro, parts = SECTIONS[n]()
            f = ROOT / "build" / "answer.tmp.html"
            f.write_text(f'<!DOCTYPE html><html lang="en" data-theme="light"><head><meta charset="utf-8"><title>Access for IGCSE ICT, {title}. Model answer</title><link rel="stylesheet" href="{site}"><style>{CSS}</style></head><body><main><h1>{title}. Model answer</h1><p>Access for IGCSE ICT. {intro} Access may show dates in the style of your computer.</p>{"".join(parts)}'
                         '<p class="foot">Compute Lounge, computelounge.com. Microsoft and Access are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft.</p></main></body></html>', encoding="utf-8")
            g.goto(f.as_uri())
            g.pdf(path=str(OUT / f"section-{n}-model-answer.pdf"), prefer_css_page_size=True, print_background=True, tagged=True)
            f.unlink()
            print("wrote", f"section-{n}-model-answer.pdf")
