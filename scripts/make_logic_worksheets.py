"""Makes the printable worksheet and answers for a section of Logic Gates Basic (files/logic-course/section-N-worksheet.pdf and -answers.pdf, A4),
printed by Chrome with Playwright. Run: python3 scripts/make_logic_worksheets.py. The same list also makes the online
worksheet (content/logic-course/worksheet-N.json, shown on the notes page by js/logic-course.js), so all three always match."""
import json
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright   # noqa: E402
from make_logic_diagrams import gate, tt, text   # noqa: E402
from make_logic_section1 import LC   # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "files" / "logic-course"
INK = "#111827"


def pic(parts, w, h, scale=1.0):
    return f'<svg viewBox="0 0 {w} {h}" width="{w * scale:.0f}" height="{h * scale:.0f}" font-family="Arial, Helvetica, sans-serif">{"".join(p for p in parts if p)}</svg>'


def symbol(kind, name=False, a="", b="", x="", scale=1.0):
    g, ox, ys = gate(kind, 34, 50, 1.7, name=name, sw=2.5, ink=INK)
    labels = [text(20, y + 7, s, size=20, bold=True) for s, y in zip((a, b), ys)] + [text(ox + 16, 57, x, size=20, bold=True)]
    return pic(g + labels, 210, 100, scale)


def table(expr, done):
    n = 3 if " AND " in expr or " OR " in expr else 2
    rows = 4 if n == 3 else 2
    return pic([p.replace("#bfdbfe", "#e5e7eb").replace("#dbeafe", "#ffffff").replace("#e2e8f0", "#e5e7eb") for p in tt(expr, 2, 2, cw=46, rh=31, size=18, blank=not done)], 46 * n + 4, 31 * (rows + 1) + 4)


def line(answer, done, width="100%"):
    return f'<span class="line" style="width:{width}">{escape(answer) if done else "&nbsp;"}</span>'


# The questions of each worksheet. The PDF files and the online worksheet on the notes page (content/logic-course/worksheet-N.json) both use this list.
# In "words" and "mistake" the right answer comes first in the options.
SHEETS = {1: {
    "names": ["OR", "NOT", "AND"],
    "outputs": [["NOT 1", 0], ["1 AND 0", 0], ["0 OR 1", 1], ["1 AND 1", 1], ["0 OR 0", 0], ["1 OR 1", 1]],
    "tables": ["NOT A", "A AND B", "A OR B"],
    "words": [["A signal that goes into a circuit is the", ".", ["input", "output", "lamp"]],
              ["A table that lists every possible input is a", ".", ["truth table", "symbol", "logic gate"]],
              ["X = NOT A is a logic", ".", ["expression", "symbol", "table"]],
              ["A truth table with two inputs has", "rows.", ["4", "2", "3"]]],
    "stories": [["A gate opens when a car is near and the ticket is paid.", ["C = 1 when a car is near.", "T = 1 when the ticket is paid."], "C AND T"],
                ["A tent light is on when the sun is not up.", ["S = 1 when the sun is up."], "NOT S"],
                ["A bus stops when someone rings the bell or someone waits at the stop.", ["B = 1 when the bell rings.", "W = 1 when someone waits."], "B OR W"]],
    "mistake": {"text": "Sam writes: \u201c1 OR 1 = 0, because OR means one or the other, but not both.\u201d What is wrong?",
                "options": ["OR also gives 1 when both inputs are 1. So 1 OR 1 = 1.", "OR adds the inputs. So 1 OR 1 = 2.", "OR needs both inputs to be 0. So 0 OR 0 = 1.", "Nothing is wrong. 1 OR 1 = 0."]}}}


def sheet_html(q, done):
    cells = lambda items: "".join(f'<div class="cell"><b>{"abcdef"[k]}</b>{x}</div>' for k, x in enumerate(items))
    names = cells(symbol(k) + line(k, done, "70%") for k in q["names"])
    tables = cells(f" X = {e}<br>{table(e, done)}" for e in q["tables"])
    sums = "".join(f'<li>{e} = {line(str(a), done, "3rem")}</li>' for e, a in q["outputs"])
    words = "".join(f'<li>{a} {line(o[0], done, f"{max(4, len(o[0]) * .8):.0f}rem")}{" " if b[0].isalpha() else ""}{b}</li>' for a, b, o in q["words"])
    stories = ""
    for k, (story, means, expr) in enumerate(q["stories"]):
        kind = next(g for g in ("AND", "OR", "NOT") if g in expr.split())
        ins = [x for x in expr.split() if x != kind]
        stories += (f'<div class="story"><p><b>{"abc"[k]}</b> {story} {" ".join(means)}</p><div class="two"><div>Expression: {line("X = " + expr, done, "11rem")}</div>'
                    f'<div class="draw">{symbol(kind, True, *(ins + [""])[:2], "X") if done else "<small>Draw the circuit here.</small>"}</div></div></div>')
    return f'''<h2>1. Name each gate</h2><div class="three">{names}</div>
<h2>2. Work out the output</h2><ol class="cols" type="a">{sums}</ol>
<h2>3. Fill in column X</h2><div class="three">{tables}</div>
<h2>4. Finish the sentences</h2><ol type="a">{words}</ol>
<h2 class="new">5. Read the story. Write the expression and draw the circuit</h2>{stories}
<h2>6. Find the mistake</h2><p>{q["mistake"]["text"]}</p>{line(q["mistake"]["options"][0] if done else "", done)}{"" if done else line("", False)}'''


CSS = '''@page{size:A4;margin:14mm 15mm}body{font:15px/1.45 Arial,Helvetica,sans-serif;color:#111827;margin:0}h1{font-size:23px;margin:0 0 2px}h2{font-size:17px;margin:17px 0 7px;padding-top:9px;border-top:1.5px solid #9ca3af;break-after:avoid}
.new{break-before:page;border-top:0;padding-top:0}.top{display:flex;justify-content:space-between;gap:24px;margin:6px 0 0}.line{display:inline-block;border-bottom:1.5px solid #374151;min-height:1.35em;padding:0 6px;font-weight:700;box-sizing:border-box}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.cell svg{display:block;margin:5px 0}.cols{columns:3}li{margin:0 0 8px;break-inside:avoid}ol{margin:0;padding-left:22px}.story{break-inside:avoid;margin:0 0 14px}.story p{margin:0 0 6px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}.draw{border:1.5px solid #9ca3af;border-radius:6px;height:112px;padding:6px}small{color:#4b5563;font-size:13px}.foot{margin-top:18px;font-size:13px;color:#4b5563}'''


def page(number, title, body, done):
    name = "" if done else '<div class="top"><div>Name: <span class="line" style="width:16rem">&nbsp;</span></div><div>Date: <span class="line" style="width:9rem">&nbsp;</span></div></div>'
    kind = "Answers" if done else "Worksheet"
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Logic Gates Basic, Section {number}: {title}. {kind}</title><style>{CSS}</style></head><body>'
            f'<h1>Section {number}: {title}. {kind}</h1><div>Logic Gates Basic</div>{name}{body}<p class="foot">Compute Lounge, computelounge.com</p></body></html>')


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        g = b.new_page()
        for number, title in ((1, "One Gate at a Time"),):
            (LC / f"worksheet-{number}.json").write_text(json.dumps(SHEETS[number], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            for done, end in ((False, "worksheet"), (True, "answers")):
                g.set_content(page(number, title, sheet_html(SHEETS[number], done), done))
                g.pdf(path=str(OUT / f"section-{number}-{end}.pdf"), prefer_css_page_size=True, print_background=True, tagged=True)
                print("wrote", f"section-{number}-{end}.pdf")
        b.close()
