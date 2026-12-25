"""One self-contained page that shows the flowchart lesson animations, for Mark to try on his phone before the lessons are built.
Run: python3 scripts/make_flowchart_preview.py OUT.html"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
css = (R / "css/styles.css").read_text()
css = css[css.index("/* ---------- Flowchart courses: the"):]
end = css.find("\n/* ----------", 10)
css = css if end < 0 else css[:end]

DEMOS = [
 dict(h="A decision: which way do you go?",
  before="<p>A <strong>decision</strong> is a diamond. It asks a question with two answers.</p><ul><li>Two arrows leave it: <strong>Yes</strong> and <strong>No</strong>.</li><li>You follow <strong>one</strong> arrow, never both.</li><li>Here the two paths join again at “Walk to school”.</li></ul><p>Choose an answer. Watch which arrow turns green.</p>",
  after="Now choose the other answer. Only one step changes. The last step is the same both times.",
  o=dict(name="Going to school", pick="Is it raining?", tries=[dict(label="Yes", ask=["yes"]), dict(label="No", ask=["no"])],
   code="IF Is it raining? THEN\n  Take an umbrella\nELSE\n  Wear a cap\nENDIF\nWalk to school")),
 dict(h="Data goes in, changes and comes out",
  before="<p>A <strong>variable</strong> is a box with a name. It holds one value.</p><p>Read <code>Answer ← Number * 2</code> from right to left:</p><ol><li><strong>Look:</strong> what is in Number?</li><li><strong>Work it out:</strong> multiply it by 2.</li><li><strong>Store it:</strong> the arrow ← puts the result into Answer.</li></ol>",
  after="A blue edge means the program reads the variable. Number does not change when it is read. Only Answer gets a new value.",
  o=dict(name="Double a number", pick="Number", own="Number", tries=[dict(label="7", **{"in": [7]}), dict(label="20", **{"in": [20]})],
   code="INPUT Number\nAnswer <- Number * 2\nOUTPUT Answer")),
 dict(h="The data decides the path",
  before="<p>You must be 140 cm or taller to go on this ride. A computer cannot look at you. It can only compare numbers.</p><p><code>&gt;=</code> means <strong>is greater than or equal to</strong>.</p><ol><li><strong>Read the question:</strong> Height &gt;= 140?</li><li><strong>Put the value in:</strong> 139 &gt;= 140?</li><li><strong>Answer it:</strong> No. So take the No arrow.</li></ol>",
  after="139 and 140 are only 1 cm apart, but they take different paths. 140 gives Yes because of the “or equal to” part.",
  o=dict(name="Ride height check", pick="Height", own="Height", tries=[dict(label=str(n), **{"in": [n]}) for n in (139, 140)],
   code='INPUT Height\nIF Height >= 140 THEN\n  OUTPUT "Ride"\nELSE\n  OUTPUT "Too short"\nENDIF')),
 dict(h="A loop: the same steps, new data",
  before="<p>You save money each week until you have 50. How many weeks does it take?</p><ul><li><strong>Total</strong> is the money so far.</li><li><strong>Weeks</strong> counts the times round the loop.</li><li>If Total is less than 50, the arrow goes <strong>back up</strong>.</li></ul><p><code>Total ← Total + Amount</code> means: take the old total, add the new amount, and store the result back in Total.</p>",
  after="Look at the small “was” number. It is the old value. A variable holds only one value, so the new one replaces it.",
  o=dict(name="Money box", pick="Money", tries=[dict(label="20, 20, 15", **{"in": [20, 20, 15]}), dict(label="30, 30", **{"in": [30, 30]}), dict(label="50", **{"in": [50]})],
   code="Total <- 0\nWeeks <- 0\nREPEAT\n  INPUT Amount\n  Total <- Total + Amount\n  Weeks <- Weeks + 1\nUNTIL Total >= 50\nOUTPUT Weeks")),
]
body = "".join(f'<section><h2>{d["h"]}</h2>{d["before"]}<div data-watch="{i}"></div><p class="see"><strong>What to notice:</strong> {d["after"]}</p></section>' for i, d in enumerate(DEMOS))
js = "\n".join((R / f).read_text() for f in ("js/flowchart-core.js", "js/flowchart-course.js"))
Path(sys.argv[1]).write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Flowchart lesson animations</title>
<meta name="claude:search" content="Preview of four animated flowcharts for Compute Lounge lessons. Choose an input or answer, then watch a dot follow the arrows while variables and the screen change. Has Play, Next and Back buttons.">
<style>
:root{{--bg:#eceef1;--surface:#fff;--border:#d0d1d5;--text:#3a3a3a;--text-muted:#5a6470;--title:#4a4a4a;--current-row:#dfe7ef;--btn-main-bg:#2f78c8;--btn-main-text:#fff;color-scheme:light}}
:root[data-theme="dark"]{{--bg:#0f172a;--surface:#1e293b;--border:#334155;--text:#e2e8f0;--text-muted:#94a3b8;--title:#f1f5f9;--current-row:#2b3a4f;--btn-main-bg:#7ab8fb;--btn-main-text:#0b1220;color-scheme:dark}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 "Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
main{{max-width:900px;margin:0 auto;padding:16px 10px 40px}}h1,h2{{color:var(--title);line-height:1.2}}h1{{font-size:1.7rem;margin:6px 0}}h2{{font-size:1.3rem;margin:0 0 8px}}
section{{margin:16px 0;padding:14px 12px;border:1px solid var(--border);border-radius:8px;background:var(--surface)}}section>p{{margin:0 0 10px}}section>:is(ul,ol){{margin:0 0 12px;padding-left:22px}}
code{{padding:1px 5px;border-radius:4px;background:var(--current-row);font-family:Consolas,Menlo,monospace;font-weight:700}}.see{{margin:0}}
{css}</style></head><body><script>if(!document.documentElement.dataset.theme&&matchMedia("(prefers-color-scheme: dark)").matches)document.documentElement.dataset.theme="dark"</script>
<main><h1>Flowchart lesson animations</h1><p>A preview for the Flowcharts courses. Choose a value, or press Play.</p>{body}</main>
<script>{js}</script><script>window.players=[];const D={json.dumps([d["o"] for d in DEMOS], ensure_ascii=False).replace("</", "<\\/")};document.querySelectorAll("[data-watch]").forEach(e=>players.push(FlowchartCourse.watch(e,D[e.dataset.watch])))</script></body></html>''')
