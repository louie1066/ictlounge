"""Makes the model answer PDFs of Access Basic for sections with queries, forms or reports (files/access-course/section-N-model-answer.pdf, A4): the design grid of each query and the
result that you should get. The results come from the same code as the practice window (runQuery in js/access-course.js), so they cannot be different.
Needs Node, Playwright and Chrome. Run: python3 scripts/make_access_answer_pdf.py [section numbers]"""
import html
import json
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from make_access_section5 import BIKES, BIKES_DONE, QUERIES
from make_access_section6 import VOL_QUERIES, VOLUNTEERS
from make_access_section7 import BOOKING_FORM, BOOKINGS_DONE
from make_access_section8 import SALE_REPORT, SALES
from make_access_section9 import BAY, BOOKED_DONE, BOOKED_LINK, COTTAGES
from make_access_section10 import BACK, BACK_REPORT, EITHER, LOAN_FORM, LOANS, LOANS_DONE, TOY_LINK, TOYS_DONE, UNDER

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "files" / "access-course"
CSS = """@page { size: A4; margin: 15mm 16mm; } body { font: 11.5pt/1.45 Arial, sans-serif; color: #1f2937; margin: 0; } h1 { font-size: 20pt; margin: 0 0 2mm; color: #8f2f33; } h2 { font-size: 14.5pt; margin: 0 0 2mm; color: #8f2f33; }
section { break-inside: avoid; margin: 0 0 8mm; } p { margin: 0 0 3mm; } table { border-collapse: collapse; margin: 0 0 4mm; } th, td { border: 1px solid #64748b; padding: 1.4mm 3mm; text-align: left; min-width: 22mm; } th { background: #e2e8f0; }
tbody th { text-align: right; min-width: 0; } .num { text-align: right; } .new td { background: #fff1b8; } .pair { display: flex; flex-wrap: wrap; gap: 0 10mm; align-items: flex-start; } .cap { font-weight: 700; margin: 0 0 1mm; } .box { display: inline-block; width: 3.6mm; height: 3.6mm; border: 1px solid #475569; text-align: center; line-height: 3.6mm; font-size: 9pt; }
.foot { margin-top: 6mm; font-size: 9.5pt; color: #475569; }"""


def run(table, query):
    """The result of a query: (field names, [(type, text)] for each record)."""
    js = ("const A=require('./js/access-course.js'),[t,q]=JSON.parse(require('fs').readFileSync(0,'utf8')),st=A.startState({query:true,...(Array.isArray(t)?{tables:t[0],relate:true,relations:t[1]}:{tables:[t]})}),r=A.runQuery(st,A.readQuery(q));"
          "if(r.bad){throw new Error(r.bad)}console.log(JSON.stringify([r.fields.map(f=>f.n),r.rows.map(x=>x.v.map((v,i)=>[r.fields[i].t,A.showValue(r.fields[i].t,v,r.fields[i].f)]))]))")
    return json.loads(subprocess.run(["node", "-e", js], input=json.dumps([table, query]), check=True, capture_output=True, text=True, cwd=ROOT).stdout)


def grid(query):
    cols = [(c[0], c[1] if len(c) > 1 else {}) for c in query["grid"]]
    lines = [("Field", lambda f, x: f), ("Table", lambda f, x: x.get("table", query["of"] if isinstance(query["of"], str) else query["of"][0])), ("Sort", lambda f, x: x.get("sort", "")), ("Show", lambda f, x: x.get("show", True)), ("Criteria", lambda f, x: x.get("criteria", "")), ("or", lambda f, x: x.get("or", ""))]
    cell = lambda v: f'<td><span class="box">{"&#10003;" if v else "&nbsp;"}</span> {"" if v else "(no tick)"}</td>' if isinstance(v, bool) else f"<td>{html.escape(v)}</td>"
    return "<table><tbody>" + "".join(f'<tr><th scope="row">{n}:</th>{"".join(cell(get(f, x)) for f, x in cols)}</tr>' for n, get in lines) + "</tbody></table>"


def result(table, query, new=""):
    names, rows = run(table, query)
    body = "".join(f'<tr{" class=new" if new and any(v == new for _, v in r) else ""}>' + "".join(f'<td class="{"num" if k in ("number", "money", "auto") else ""}">{html.escape(v)}</td>' for k, v in r) + "</tr>" for r in rows)
    return len(rows), f'<table><thead><tr>{"".join(f"<th scope=col>{n}</th>" for n in names)}</tr></thead><tbody>{body}</tbody></table>'


def block(title, words, query, *tables):   # tables: (caption, table, the new value to mark)
    out = f"<section><h2>{html.escape(title)}</h2><p>{words}</p><p class=cap>Design View</p>{grid(query)}<div class=pair>"
    for cap, table, new in tables:
        n, t = result(table, query, new)
        out += f"<div><p class=cap>{cap}: {n} records</p>{t}</div>"
    return out + "</div></section>"


def section_5():
    road, under, price = QUERIES
    return "Section 5: Your First Queries", "Second-hand bikes. Compare your three queries with these.", [
        block("1. Road bikes", "Which road bikes do you have?", road, ("Result", BIKES, "")),
        block("2. Under 100", "What costs less than $100? The two results are from the same query, before and after you change the price of Night Owl to 95.", under, ("Before", BIKES, ""), ("After", BIKES_DONE, "Night Owl")),
        block("3. Price list", "All the bikes, by type and then by price. Type is on the left of Price, because it is the main sort field. It has no tick in Show, so you do not see it in the result.", price, ("Result, with the new price of Night Owl", BIKES_DONE, ""))]


def section_6():
    words = ["Who works in the kitchen or in the shop? One of the two is enough, so the second job is in the row or.",
             "Who can drive, and started from 1 March 2026 to 31 May 2026? Both rules are in the same row. Between includes both dates. CanDrive has no tick in Show.",
             "Who has a job with the word garden in it? The * stands for the letters before and after it.",
             "Who has no job yet? The field Job is empty, so the criteria are Is Null. It has no tick in Show."]
    return "Section 6: Better Questions", "Weekend volunteers. Compare your four queries with these. Access may show the dates in the style of your computer.", [
        block(f"{i}. {x['name']}", w, x, ("Result", VOLUNTEERS, "")) for i, (x, w) in enumerate(zip(VOL_QUERIES, words), 1)]


def drawn_form(form, table, record):
    """A form in Form View, with one record of the table (record: its number)."""
    names = [f[0] for f in table["fields"]]
    row, out = table["rows"][record - 1], f'<div class=form><p class=ft>{html.escape(form["title"])}</p>'
    for b in form["boxes"]:
        name, x = (b, {}) if isinstance(b, str) else b
        i = names.index(name)
        out += f'<p class=fr><b>{html.escape(x.get("label", name))}</b><span style="width:{70 if name == "Owner" else 45}mm">{html.escape(drawn_date(row[i]) if table["fields"][i][1] == "date" else str(row[i]))}</span></p>'
    return out + f'<p class=fb>Record: {record} of {len(table["rows"])}</p></div>'


def section_7():
    t = BOOKINGS_DONE
    body = "".join(f'<tr{" class=new" if r[0] in (6, 9) else ""}>' + "".join(f'<td class="{"num" if f[1] in ("auto", "number") else ""}">{html.escape(v)}</td>' for f, v in zip(t["fields"], [str(r[0]), *r[1:4], drawn_date(r[4]), str(r[5])])) + "</tr>" for r in t["rows"])
    grid_ = f'<table><thead><tr>{"".join(f"<th scope=col>{f[0]}</th>" for f in t["fields"])}</tr></thead><tbody>{body}</tbody></table>'
    return "Section 7: Forms", "Pet sitter bookings. Your colours, and the sizes of your boxes, can be different. Access may show the dates in the style of your computer.", [
        f"<section><h2>1. The finished form</h2><p>Look at record 4: you can read the whole name of the owner, with 28 letters and signs. Owner is above PetName, and three texts are new: the title, Name of pet and First day.</p>{drawn_form(BOOKING_FORM, t, 4)}</section>",
        f"<section><h2>2. The new booking</h2><p>Luna is a new record, number 9. Access fills in the BookingID.</p>{drawn_form(BOOKING_FORM, t, 9)}</section>",
        f"<section><h2>3. The table Bookings</h2><p>The form writes in the table. Record 6 has 6 days now, and record 9 is new. The field names are the same as before: a label on a form does not change them.</p>{grid_}</section>"]


def drawn_date(v):
    return f"{int(v[8:])}-{('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')[int(v[5:7]) - 1]}-{v[:4]}"


def section_8():   # the page comes from repHtml in js/access-course.js, the same code as Print Preview on the website
    js = ("const A=require('./js/access-course.js'),b=JSON.parse(process.argv[1]),s=A.startState(b);process.stdout.write(A.repHtml(s,s.rs[0],'preview'))")
    page = subprocess.run(["node", "-e", js, json.dumps({"report": True, "tables": [SALES], "reports": [SALE_REPORT]})], check=True, capture_output=True, text=True, cwd=ROOT).stdout
    return "Section 8: Reports", "Plant sale report. Your colours, the lines, and the sizes of your columns can be different. Access may show the totals with no word above them, and the dates in the style of your computer.", [
        f"<section class=paper>{page}</section>",
        "<section><h2>Check your report</h2><ul><li>There are 4 groups, in this order: Flower, Fruit, Herb and Vegetable. In each group, the plants go from A to Z.</li><li>The heading of SaleDate is Date, and the heading of Amount is Money.</li><li>The counts are 3, 2, 4 and 3. The grand total is 12 sales.</li>"
        "<li>The sums are $37.50, $29.00, $26.00 and $26.50. The grand total is $119.00.</li><li>You can read every word and every number, and all the columns are on one page.</li></ul></section>"]


def section_9():   # the relationship is in the .accdb file. This page shows the line, and the query
    names = lambda t, key: "".join(f'<li{" class=k" if f[0] == key else ""}>{f[0]}{" (primary key)" if f[1] == "auto" else ""}</li>' for f in t["fields"])
    line = '<svg class=ln viewBox="0 0 130 60"><path d="M0 13h16L114 39h16" fill="none" stroke="#8f2f33" stroke-width="4"/><text x="9" y="8">1</text><text x="117" y="32">&#8734;</text></svg>'
    return "Section 9: Two Tables", "Holiday cottage bookings. Compare your work with this page and with the file section-9-model-answer.accdb. Access may show the dates in the style of your computer.", [
        "<section><h2>1. The wrong number</h2><p>Booking 7 (Maria Silva) had the CottageID 9, and there is no cottage 9. Harbour Loft is number <b>5</b>.</p></section>",
        f'<section><h2>2. The relationship</h2><p>CottageID in Cottages is linked to CottageID in Bookings. You see 1 and &#8734;, because Enforce Referential Integrity is on.</p><div class=rel><div><p>Cottages</p><ul>{names(COTTAGES, "CottageID")}</ul></div>{line}<div><p>Bookings</p><ul>{names(BOOKED_DONE, "CottageID")}</ul></div></div></section>',
        block("3. Sandy Bay bookings", "Who comes to Sandy Bay? CottageName and Village come from Cottages. The other fields come from Bookings. Village has no tick in Show, so you do not see it in the result. The Old Barn has no bookings, so it would not be in the result without the rule for the village either.", BAY, ("Result", [[COTTAGES, BOOKED_DONE], [BOOKED_LINK]], ""))]


def section_10():   # the tables, rules and relationship are in the .accdb file
    js = "const A=require('./js/access-course.js'),b=JSON.parse(process.argv[1]),s=A.startState(b);process.stdout.write(A.repHtml(s,s.rs[0],'preview'))"
    page = subprocess.run(["node", "-e", js, json.dumps({"report": True, "query": True, "relate": True, "relations": [TOY_LINK], "tables": [TOYS_DONE, LOANS_DONE], "queries": [BACK], "reports": [BACK_REPORT]})], check=True, capture_output=True, text=True, cwd=ROOT).stdout
    words = {**LOANS_DONE, "rows": [[*r[:4], "Yes" if r[4] else "No"] for r in LOANS_DONE["rows"]]}   # the form shows a tick box in Access
    return "Section 10: Toy Library", "The final project. The finished tables, rules and relationship are in the file section-10-model-answer.accdb. Your colours and sizes can be different. Access may show the dates in the style of your computer.", [
        block("1. Toys for under fives", "Which toys are for children under 5?", UNDER, ("Result", TOYS_DONE, "")),
        block("2. Building or puzzle", "Which toys are for building, or are a puzzle? One of the two is enough, so Puzzle is in the row or. The order of your records can be different.", EITHER, ("Result", TOYS_DONE, "")),
        block("3. Not back yet", "Which toys are not back yet, and who has them? ToyName comes from Toys. The other fields come from Loans. Returned has no tick in Show. After you add the loan of Mia Long, there are 7 records.", BACK, ("Result, before the new loan", [[TOYS_DONE, LOANS], [TOY_LINK]], "")),
        f"<section><h2>4. Loan form, with the new loan</h2><p>LoanID is not on the form. Access fills it in. In Access, Returned is a tick box with no tick.</p>{drawn_form(LOAN_FORM, words, 13)}</section>",
        f"<section><h2>5. The report Toys to bring back</h2><p>The data comes from the query Not back yet. The count is 7. Access may show it with no word above it.</p><div class=paper>{page}</div></section>"]


SECTIONS = {5: section_5, 6: section_6, 7: section_7, 8: section_8, 9: section_9, 10: section_10}
TIGHT = {9: "@page { margin: 11mm 16mm; } body { line-height: 1.35; } p { margin-bottom: 2mm; } h1 { font-size: 18pt; } .foot { margin-top: 2mm; } .ln { overflow: visible; } th, td { padding: .9mm 2.4mm; min-width: 0; } section { margin: 0 0 3.5mm; } .rel { display: flex; align-items: flex-start; } .rel div { width: 58mm; border: 1.5px solid #475569; border-radius: 2mm; overflow: hidden; } .rel div p { margin: 0; padding: 1mm 3mm; font-weight: 700; color: #fff; background: #8f2f33; } .rel ul { margin: 0; padding: 1mm 0; list-style: none; } .rel li { height: 6mm; padding: 0 3mm; line-height: 6mm; } .rel .k { font-weight: 700; background: #fff1b8; } .ln { width: 30mm; height: 13.8mm; margin-top: 8mm; font: 700 14px Arial; text-anchor: middle; }",
         6: "th, td { padding: .7mm 3mm; } table { margin-bottom: 2.5mm; } section { margin-bottom: 5mm; }",
         7: "th, td { padding: .8mm 3mm; min-width: 0; white-space: nowrap; } .form { width: 130mm; margin: 0 0 4mm; border: 1.5px solid #475569; border-radius: 2mm; } .ft { margin: 0 0 2mm; padding: 2mm 4mm; font-size: 14pt; font-weight: 700; color: #fff; background: #8f2f33; } .fr { display: flex; align-items: center; margin: 0; padding: .8mm 4mm; } .fr b { width: 38mm; } .fr span { border: 1px solid #64748b; padding: 1mm 2mm; } .fb { margin: 2mm 0 0; padding: 1.5mm 4mm; background: #e2e8f0; }",
         8: "section { margin: 0 0 4mm; } .foot { margin-top: 3mm; } ul { font-size: 10.5pt; line-height: 1.35; } li { margin: 0; } ul { margin: 0; padding-left: 6mm; } .acc-page { box-sizing: border-box; width: 178mm; padding: 4mm 8mm 3mm; border: 1.5px solid #475569; font-size: 10pt; line-height: 1.3; } .acc-rtitle { margin: 0 0 3mm; font-size: 16pt; font-weight: 700; color: #8f2f33; } .acc-rt { table-layout: fixed; margin: 0; } .acc-rt :is(th, td) { min-width: 0; padding: .4mm 1ch; border: 0; background: none; text-align: left; white-space: nowrap; } "
            ".acc-rt th { border-bottom: 2px solid #8f2f33; } .acc-rt .is-num { text-align: right; } .acc-r-group td { padding-top: 1.2mm; font-weight: 700; color: #8f2f33; } .acc-r-sub td { border-top: 1px solid #94a3b8; } .acc-r-end td { border-top: 3px double #1f2937; } .acc-rword { display: block; font-size: 8.5pt; } .acc-rsum { display: block; font-weight: 700; } .acc-pageno { margin: 2mm 0 0; text-align: right; }"}   # four queries on three pages
TIGHT[10] = TIGHT[7] + TIGHT[8].replace("section { margin: 0 0 4mm; }", "section { margin: 0 0 4mm; }") + "th, td { padding: .45mm 3mm; line-height: 1.25; } table { margin-bottom: 2mm; } p { margin-bottom: 1.5mm; }"   # a form and a report
if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        g = b.new_page()
        for n in [int(x) for x in sys.argv[1:]] or SECTIONS:
            title, intro, parts = SECTIONS[n]()
            g.set_content(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Access Basic, {title}. Model answer</title><style>{CSS}{TIGHT.get(n, "")}</style></head><body><h1>{title}. Model answer</h1><p>Access Basic. {intro}</p>{"".join(parts)}'
                          '<p class="foot">Compute Lounge, computelounge.com. Microsoft and Access are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft.</p></body></html>')
            g.pdf(path=str(OUT / f"section-{n}-model-answer.pdf"), prefer_css_page_size=True, print_background=True, tagged=True)
            print("wrote", f"section-{n}-model-answer.pdf")
        b.close()
