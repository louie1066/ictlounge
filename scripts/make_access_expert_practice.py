"""Makes the practice files of Access Expert in files/access-expert/ from the project of each section (the steps with "project"), so the files and the lessons cannot be different:
  section-N-practice.accdb    the tables of the project, with keys and relationships (Jackcess). Queries, forms, reports, macros and code cannot be put in a file here
  the files to link to or import from ("files" in "lab"): .xlsx or .accdb
  section-N-code.txt          the SQL or VBA of the model answer, to copy
  section-N-model-answer.pdf  every part of the project: the task, the steps, the SQL or code and the results (needs a built site for the fonts, and Chrome)
Run: python3 scripts/make_access_expert_practice.py N [N ...]. Needs the same tools as make_access_igcse_practice.py. A file that is made again is never byte for byte the same, so give only the new section."""
import html
import json
import re
import subprocess
import sys

from openpyxl import Workbook
from openpyxl.styles import Font
from playwright.sync_api import sync_playwright

import make_access_igcse_practice as P
from access_expert_lib import FILES, PC, ROOT

P.PC, P.OUT = PC, FILES
P.CLASSES = getattr(P, "CLASSES", None) or P.tool()
esc = html.escape
JS = """const A=require('./js/access-course.js'),L=require('./js/access-expert.js'),S=L.S,[b,s]=JSON.parse(require('fs').readFileSync(0,'utf8')),st=s?A.parseSolution(s.join('\\n'),b):A.startState(b),db=L.db(st);
console.log(JSON.stringify({q:st.Q.map(q=>{const r=S.run(q.sql,db);return {n:q.n,sql:q.sql,head:r.f?r.f.map(f=>f.n):null,rows:r.r?r.r.slice(0,25).map(x=>x.map((v,i)=>S.show(r.f[i].t,v,r.f[i].fm))):null,more:r.r?r.r.length:0}}),c:st.C.map(c=>({n:c.n,v:c.v}))}))"""


def fields(t):
    out = []
    for f in t["fields"]:
        x = f[2] if len(f) > 2 else {}
        out.append({"n": f[0], "t": f[1], "s": x.get("size", 255 if f[1] == "text" else "Long Integer" if f[1] == "number" else ""), "f": x.get("format", ""), "d": x.get("desc", ""), "q": x.get("required"), "dv": x.get("default"), "vr": x.get("rule"), "vt": x.get("message")})
    return out


def accdb(name, tables, links):
    st = {"tables": [{"name": t["name"], "key": t.get("key") or next((f[0] for f in t["fields"] if f[1] == "auto"), ""), "fields": fields(t), "rows": t.get("rows", [])} for t in tables], "links": [x[:4] for x in links]}
    lines = []
    for t in st["tables"]:
        lines.append(f"TABLE\t{t['name']}")
        lines += ["\t".join(["FIELD", f["n"], f["t"], str(f["s"]), f["f"], f["d"], "1" if f["q"] else "", str(f["dv"] or ""), f["vr"] or "", f["vt"] or "", "", "", "", "", ""]) for f in t["fields"]]
        lines += [f"KEY\t{t['key']}"] if t["key"] else []
        lines += ["ROW\t" + "\t".join(P.cell(v) for v in r) for r in t["rows"]]
    P.make(name, st, lines + ["LINK\t" + "\t".join(x) for x in st["links"]])
    print("made", name + ".accdb")


def xlsx(f):
    from datetime import date
    wb = Workbook()
    ws = wb.active
    ws.title = f["table"]["name"]
    ws.append([x[0] for x in f["table"]["fields"]])
    for r in f["table"]["rows"]:
        ws.append([date.fromisoformat(v) if x[1] == "date" and v else v for x, v in zip(f["table"]["fields"], r)])
    for c in ws[1]:
        c.font = Font(bold=True)
        ws.column_dimensions[c.column_letter].width = 20
    wb.save(FILES / f["name"])
    print("made", f["name"])


CSS = """body{font:11pt/1.45 Arial,sans-serif;color:#1f2937;margin:0}h1{font-size:19pt;color:#a4373a;margin:0 0 4pt}h2{font-size:14pt;color:#a4373a;margin:16pt 0 6pt;border-bottom:1.5pt solid #a4373a;break-after:avoid}h3{font-size:11.5pt;margin:10pt 0 4pt;break-after:avoid}
pre{font:10pt/1.45 'Courier New',monospace;background:#f8fafc;border:1pt solid #94a3b8;border-radius:4pt;padding:7pt 9pt;margin:4pt 0;white-space:pre-wrap;break-inside:avoid}table{border-collapse:collapse;margin:4pt 0 8pt;font-size:9.5pt;break-inside:avoid}th,td{border:.8pt solid #94a3b8;padding:2.5pt 7pt;text-align:left}th{background:#e2e8f0}li{margin:0 0 3pt}.foot{color:#475569;font-size:9pt}"""


def tidy(line):
    """A solution line in words: [From Excel: How = Link; Table name = Stock] -> From Excel: How = Link; ..."""
    s = line.strip()
    m = re.fullmatch(r"\[([\s\S]+)\]", s)
    s = m.group(1) if m else s
    a, sep, b = s.partition(": ")
    return f"<li><strong>{esc(a)}</strong>{(': ' + '; '.join(esc(x).replace(' = ', ' = <strong>', 1) + '</strong>' * (' = ' in x) for x in b.split('; '))) if sep else ''}</li>"


def answer(n, title, parts):
    body = f"<h1>Access Expert, Section {n}: model answer</h1><p>{esc(title)}. The steps use the names of the practice window. In Access, the same settings are in the places that the lessons show.</p>"
    for k, st in enumerate(parts, 1):
        end = json.loads(subprocess.run(["node", "-e", JS], input=json.dumps([st["base"], st["solution"]]), capture_output=True, text=True, check=True, cwd=ROOT).stdout)
        body += f"<h2>{esc(st['title'])}</h2>{re.sub(r'<a [^>]*>|</a>', '', st['html'])}<h3>How to do it</h3><ol>"
        block, texts = None, []
        for l in "\n".join(st["solution"]).split("\n"):
            m = re.match(r"^(SQL|Code)(?: of (.+))?:$", l.strip())
            if block is not None and not l.strip().startswith("["):
                block.append(l)
                continue
            block = None
            if m:
                block = []
                texts.append(block)
                body += f"<li>{'Type this SQL' if m[1] == 'SQL' else 'Type this code'}:<pre>@@{len(texts) - 1}@@</pre></li>"
            elif l.strip():
                body += tidy(l)
        for i, b in enumerate(texts):
            body = body.replace(f"@@{i}@@", esc("\n".join(b).rstrip()), 1)
        body += "</ol>"
        for q in end["q"]:
            if q["head"] and any(q["n"] in x for x in st["solution"]):
                body += f"<h3>Result of {esc(q['n'])}</h3><table><thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in q['head'])}</tr></thead><tbody>{''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>' for r in q['rows'])}</tbody></table>" + (f"<p class=foot>The first 25 of {q['more']} records.</p>" if q["more"] > 25 else "")
    body += '<p class="foot">ComputeLounge, Access Expert. Microsoft and Access are trademarks of the Microsoft group of companies. This is a ComputeLounge course, not a Microsoft certificate.</p>'
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page()
        pg.set_content(f"<!doctype html><html lang=en><head><meta charset=utf-8><title>Access Expert Section {n} model answer</title><style>{CSS}</style></head><body>{body}</body></html>")
        pg.pdf(path=str(FILES / f"section-{n}-model-answer.pdf"), format="A4", margin={"top": "16mm", "bottom": "16mm", "left": "17mm", "right": "17mm"}, print_background=True, tagged=True)
        b.close()
    print(f"made section-{n}-model-answer.pdf")


def code_file(n, parts):
    out = []
    for st in parts:
        block = None
        for l in "\n".join(st["solution"]).split("\n"):
            if re.match(r"^(SQL|Code)(?: of (.+))?:$", l.strip()):
                block = [("' " if l.strip().startswith("Code") else "") + st["title"]]
                out.append(block)
            elif block is not None and not l.strip().startswith("["):
                block.append(l)
            else:
                block = None
    if out:
        (FILES / f"section-{n}-code.txt").write_text("\n\n\n".join("\n".join(b).rstrip() for b in out) + "\n", encoding="utf-8")
        print(f"made section-{n}-code.txt")


def section(n):
    les = json.loads((PC / f"section-{n}.json").read_text(encoding="utf-8"))["lessons"]
    seen = set()
    groups = [les] if n != 11 else [[x] for x in les if x.get("exam")]
    for g, group in enumerate(groups):
        parts = [s for x in group for s in x["steps"] if s["type"] == "code" and (s.get("project") or n == 11)]
        tag = f"{n}{'-exam-' + 'ab'[g] if n == 11 else ''}"
        if not parts:
            continue
        tables, links = {}, []
        for st in parts:
            for t in st["base"]["tables"]:
                tables.setdefault(t["name"], {**t, "rows": t.get("rows", [])})
            links += [x for x in st["base"].get("relations", []) if x not in links]
            for f in st["base"]["lab"].get("files", []):
                if f["name"] not in seen:
                    seen.add(f["name"])
                    if f["kind"] == "excel":
                        xlsx(f)
                    else:
                        accdb(f["name"].rsplit(".", 1)[0], f["tables"], f.get("relations", []))
        accdb(f"section-{tag}-practice", list(tables.values()), [x for x in links if len(x) == 5 and x[4]])
        code_file(tag, parts)
        answer(tag, group[-1]["title"] if n != 11 else group[0]["title"], parts)


if __name__ == "__main__":
    FILES.mkdir(parents=True, exist_ok=True)
    for a in sys.argv[1:]:
        section(int(a))
