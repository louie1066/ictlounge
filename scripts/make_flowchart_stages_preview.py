"""One self-contained page with the "stages" animations and tasks of Flowcharts Advanced, Section 6, for Mark to try on his phone before the lessons are built.
It uses the real styles and script of the site. Run: python3 scripts/make_flowchart_stages_preview.py OUT.html"""
import json, sys
from html import escape
from pathlib import Path
R = Path(__file__).resolve().parent.parent
LOCKERS = [12, 19, 25, 34, 41, 56, 63]
DEMOS = [
 ("1. Binary search: watch", "The lockers are in order. Choose a number to find. The search checks the middle, and then throws away one side.",
  dict(method="binary", name="Lockers", look="lockers", list=LOCKERS, pick="Find", own=True, tries=[dict(label=str(n), find=n) for n in (41, 12, 34, 30)])),
 ("2. Binary search: your turn", "Find <strong>63</strong>. Which lockers do you check? You may not need every box.", dict(method="binary", name="Lockers", list=LOCKERS, find=63, task=True)),
 ("3. Insertion sort: watch", "Sort the cards in your hand. Take the next card, and put it in its place among the sorted cards.",
  dict(method="insertion", name="Cards", list=[6, 3, 8, 2, 5], pick="Order", tries=[dict(label="Ascending"), dict(label="Descending", down=True)])),
 ("4. Insertion sort: your turn", "Sort this list into <strong>descending</strong> order. Write the whole list after each item is put in place.", dict(method="insertion", name="Cards", list=[4, 9, 1, 7], down=True, task=True)),
 ("5. Merge sort: watch (for lesson 4)", "Split the list until every number is alone. Then merge the lists in pairs.",
  dict(method="merge", name="Two queues", pick="Sort", list=[5, 2, 8, 1], tries=[dict(label="4 numbers"), dict(label="8 numbers", list=[38, 12, 50, 7, 21, 44, 3, 16], quick=True)])),
 ("6. Merge sort: your turn (for lesson 4)", "Sort these 8 numbers into <strong>ascending</strong> order. Write each stage.", dict(method="merge", name="Numbers", list=[38, 12, 50, 7, 21, 44, 3, 16], task=True)),
]
def part(title, text, o):
    box = f'<div data-fa-stages="{escape(json.dumps(o), quote=True)}"></div>'
    if o.get("task"): box = f'<div>{box}<div class="pc-feedback" data-pc-feedback hidden><p data-pc-verdict></p></div></div>'
    return f'<section class="lesson-card pc-lesson"><h2>{title}</h2><p>{text}</p>{box}</section>'
js = "\n".join((R / f).read_text(encoding="utf-8") for f in ("js/flowchart-core.js", "js/flowchart-course.js")).replace("</script", "<\\/script")
css = (R / "css/styles.css").read_text(encoding="utf-8").replace("</style", "<\\/style")
Path(sys.argv[1]).write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Faster Methods: stages preview</title>
<meta name="claude:search" content="Preview of number-card animations for Compute Lounge flowchart lessons: binary search, insertion sort and merge sort. Press Play or Next to watch each stage, then write the stages yourself and press Check.">
<style>{css}</style><style>:root{{--brand-h:0px}}body{{padding:0}}.demo{{max-width:860px;margin:0 auto;padding:12px 10px 60px}}.demo h1{{margin:8px 4px 12px;font-size:1.5rem}}</style></head>
<body><script>try{{document.documentElement.dataset.theme=document.documentElement.dataset.theme||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light")}}catch(e){{}}</script>
<main class="demo lesson"><h1>Faster Methods: stages preview</h1>{"".join(part(*d) for d in DEMOS)}</main><script>{js}</script></body></html>''', encoding="utf-8")
