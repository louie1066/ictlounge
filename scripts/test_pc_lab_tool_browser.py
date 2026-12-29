"""Browser test of the activities tool and term, at 320, 390, 768 and 1280 px, light and dark: every task of the given course that uses them is
opened, solved with the lesson's own solution and photographed at the start and the end. No sideways scroll, no small buttons, no errors.
Run: python3 scripts/test_pc_lab_tool_browser.py [content folder, default content/computer-course-2] [folder for screenshots, default /tmp/tool] [text in the lesson id]"""
import json
import pathlib
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
COURSE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "content/computer-course-2")
SHOTS = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "/tmp/tool")
WANT = sys.argv[3] if len(sys.argv) > 3 else ""
SHOTS.mkdir(parents=True, exist_ok=True)
css = "".join(f'<link rel="stylesheet" href="{(ROOT / "css" / n).as_uri()}">' for n in ("styles.css", "pc-lab.css", "pc-lab-tool.css"))
scripts = "".join("<script>window.WinCourse={editor:function(){}};</script>" if n is None else f'<script src="{(ROOT / "js" / n).as_uri()}"></script>'
                  for n in ("win-run.js", None, "pc-lab.js", "pc-lab-tool.js", "pc-lab-term.js"))
page_html = pathlib.Path(tempfile.mkdtemp(prefix="lab-")) / "lab.html"
page_html.write_text(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">{css}</head>'
    f'<body><main style="max-width:760px;margin:0 auto;padding:12px"><div id="mount"></div></main>{scripts}<script>window.kit={{progress:{{code:{{}}}},saveProgress:function(){{}}}};'
    'window.show=function(win){var m=document.getElementById("mount");m.textContent="";window.ed=WinCourse.editor(m,{task:{win:win,checks:[]},taskId:"t",code:""},kit);};</script></body></html>', encoding="utf-8")
CHECK = """() => { const d = document.documentElement, out = [];
  if (d.scrollWidth > d.clientWidth + 1) out.push("sideways scroll " + d.scrollWidth);
  document.querySelectorAll(".lab button, .lab input").forEach(b => { const r = b.getBoundingClientRect(); if (r.width && (r.height < 40 || r.width < 40)) out.push("small: " + b.textContent + " " + Math.round(r.width) + "x" + Math.round(r.height));
    if (r.width && b.scrollWidth > b.clientWidth + 2 && b.tagName === "BUTTON") out.push("cut off: " + b.textContent); }); return out; }"""
bad = n = 0
with sync_playwright() as p:
    browser = p.chromium.launch()
    for scheme in ("light", "dark"):
        for width in (390, 1280) if scheme == "dark" else (320, 390, 768, 1280):
            page = browser.new_context(color_scheme=scheme, viewport={"width": width, "height": 900}, reduced_motion="reduce").new_page()
            page.on("pageerror", lambda e: print("BAD page error", e))
            page.goto(page_html.as_uri())
            page.evaluate("s => document.documentElement.setAttribute('data-theme', s)", scheme)
            for f in sorted(COURSE.glob("section-*.json")):
                for les in json.loads(f.read_text(encoding="utf-8"))["lessons"]:
                    for i, st in enumerate(les["steps"]):
                        win = st.get("win")
                        if not win or win.get("lab") not in ("tool", "term") or WANT not in les["id"]:
                            continue
                        page.evaluate("w => show(w)", win)
                        for stage in ("start", "end"):
                            if stage == "end":
                                for act in win.get("do", []):
                                    r = page.evaluate("a => { const r = ed.ui.act(a[0], a[1]); return r.ok ? '' : r.message; }", act)
                                    if r:
                                        bad += 1; print("BAD", les["id"], act, r)
                            problems = page.evaluate(CHECK); n += 1
                            if problems:
                                bad += len(problems); print("BAD", les["id"], i, stage, width, scheme, problems[:4])
                            if width in (390, 1280):
                                page.locator("#mount").screenshot(path=SHOTS / f"{les['id']}-{i}-{stage}-{width}-{scheme}.png")
    browser.close()
print(f"{n} checks, {bad} bad")
