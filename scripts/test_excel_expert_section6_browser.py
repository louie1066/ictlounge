"""Excel Expert Section 6: solves every task and does every try-it step with real clicks in Chrome (phone, tablet and desktop).
Run: python3 generate.py, serve build/ on port 8765 (cd build && python3 -m http.server 8765), then python3 scripts/test_excel_expert_section6_browser.py [folder for screenshots, or "" for none] [first lesson to test, such as 5]"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
R = str(Path(__file__).resolve().parent.parent) + "/"; B = "http://localhost:8765/excel-expert/"
L = json.load(open(R + "content/excel-expert/section-6.json"))["lessons"]
SHOTS = sys.argv[1] if len(sys.argv) > 1 else ""
FROM = int(sys.argv[2]) - 1 if len(sys.argv) > 2 else 0
bad = n = 0
def ok(name, c, extra=""):
    global bad, n
    n += 1
    if not c: bad += 1; print("FAIL", name, extra)
def down(col, f, a, b): return [(f"{col}{r}", f.replace("#", str(r))) for r in range(a, b + 1)]
NP, OK = "=ROUNDUP(NPER(B#/12,-C#,$H$2),0)", '=IF(AND(C#<=$H$3,D#<=$H$4),"Yes","No")'
NEVER = '=IF(C#<=$H$2*B#/12,"Never",ROUNDUP(NPER(B#/12,-C#,$H$2),0))'
ONE = '=IF(AND(C#<=$H$3,NPER(B#/12,-C#,$H$2)<=$H$4),"Yes","No")'
# (lesson, step): a list of (cells to type, what other cells must show then). "fill A:B" selects and uses Fill down
TRY = {
    (0, 0): [([("B4", "=PMT(B2/12,B3*12,B1)")], {"B4": "-347.99"})],
    (0, 1): [([("B4", "=PMT(B2/12,B3*12,-B1)")], {"B4": "347.99"})],
    (0, 3): [([("B4", "=PMT(B2/12,B3*12,-B1)"), ("B5", "=PMT(B2,B3,-B1)"), ("B6", "=PMT(B2,B3*12,-B1)")], {"B4": "347.99", "B5": "4,273.14", "B6": "1,113.76"})],
    (0, 4): [([("B5", "=B4*B3*12"), ("B6", "=B5-B1")], {"B5": "20,879.43", "B6": "2,879.43"}), ([("B3", "3")], {"B4": "547.59", "B6": "1,713.42"})],
    (1, 0): [([("B4", "=NPER(B2/12,-B3,B1)")], {"B4": "44.74"}), ([("B4", "=NPER(B2/12,B3,B1)")], {"B4": "-36.56"})],
    (1, 1): [([("B5", "=ROUNDUP(B4,0)"), ("B6", "=B5/12")], {"B5": "45", "B6": "3.75"})],
    (1, 3): [([("B4", "=ROUNDUP(NPER(B2/12,-B3,0,B1),0)")], {"B4": "16"}), ([("B3", "400")], {"B4": "10"})],
    (1, 4): [([("B5", "=NPER(B2/12,-B4,B1)")], {"B5": "60.00"}), ([("B3", "4")], {"B5": "48.00"})],
    (2, 0): [([("D2", NP.replace("#", "2")), ("fill", "D2:D4")], {"D2": "52", "D3": "46", "D4": "41"})],
    (2, 1): [([("E2", OK.replace("#", "2")), ("fill", "E2:E4")], {"E2": "No", "E3": "Yes", "E4": "No"}), ([("H4", "54")], {"E2": "Yes", "E3": "Yes", "E4": "No"})],
    (2, 3): [([], {"D5": "#NUM!"}), ([("D2", NEVER.replace("#", "2")), ("fill", "D2:D5")], {"D2": "52", "D5": "Never", "E5": "No"})],
    (2, 4): [([("D2", ONE.replace("#", "2")), ("fill", "D2:D4")], {"D2": "No", "D3": "Yes", "D4": "No"}), ([("H2", "16000")], {"D2": "Yes", "D3": "Yes", "D4": "No"})],
    (3, 0): [([("C2", "=B2*$H$2/12"), ("D2", "=$H$3-C2"), ("E2", "=B2-D2")], {"H3": "205.28", "C2": "9.00", "D2": "196.28", "E2": "1,003.72"})],
    (3, 1): [([("B3", "=E2"), ("fill", "C2:E3"), ("fill", "B3:E7")], {"B3": "1,003.72", "E3": "805.96", "C7": "1.53", "E7": "0.00"})],
    (3, 2): [([], {"C2": "9.00", "C7": "1.53"}), ([("H2", "24%")], {"C2": "24.00"})],
    (3, 4): [([("C8", "=SUM(C2:C7)"), ("H5", "=H3*H4-H1")], {"E7": "0.00", "C8": "31.70", "H5": "31.70"})],
    (4, 0): [([("do", "Scenario Normal month: B11:B12 = 60, 30")], {"B14": "552.01"})],
    (4, 1): [([("do", "Scenario Quiet month: B11:B12 = 40, 28"), ("do", "Show scenario Quiet month")], {"B11": "40", "B14": "-127.99"}), ([("do", "Show scenario Normal month")], {"B14": "552.01"}), ([("undo", "")], {"B14": "-127.99"})],
    (4, 3): [([("do", "Scenario summary of B14")], {"sum": "$B$14 552.01 -127.99 552.01 1,312.01"}), ([("B13", "1000")], {"B14": "452.01", "sum": "$B$14 552.01 -127.99 552.01 1,312.01"}), ([("do", "Scenario summary of B14")], {"sum": "$B$14 452.01 -227.99 452.01 1,212.01"})],
    (4, 4): [([("name", "B11 Dogs"), ("name", "B12 Wash_price"), ("name", "B14 Money_left"), ("do", "Scenario summary of B14")], {"sum": "Money_left 552.01 -127.99 552.01 1,312.01"})],
    (5, 0): [([("E2", "=B8"), ("do", "Data Table D2:E6: column input B6")], {"E3": "339.68", "E4": "347.99", "E5": "356.42", "E6": "364.98", "B6": "6%"})],
    (5, 1): [([("D2", "=B8"), ("do", "Data Table D2:G5: row input B7, column input B6")], {"D2": "347.99", "G4": "347.99", "G3": "339.68", "E5": "555.79"})],
    (5, 3): [([("B3", "17000")], {"F4": "352.28"}), ([("stuck", "F4")], {"F4": "352.28"}), ([("do", "Clear contents E3:G5")], {"E3": "", "G5": ""})],
}
with sync_playwright() as p:
    ch = "/usr/bin/google-chrome"
    b = p.chromium.launch(executable_path=ch if os.path.exists(ch) else None, args=["--no-sandbox"])
    for w, theme in ((390, "light"), (1280, "dark"), (768, "light"), (390, "dark"), (1280, "light")):
        ph = w < 768
        ctx = b.new_context(viewport={"width": w, "height": 900}, has_touch=ph, is_mobile=ph)
        ctx.route(lambda u: "localhost" not in u, lambda r: r.abort())
        prog = {"done": {}, "reached": {l["id"]: len(l["steps"]) - 1 for l in L}, "code": {}, "last": "", "help": {}}
        ctx.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.x){{sessionStorage.x=1;localStorage.setItem('computelounge-excelcourse4-v1',{json.dumps(json.dumps(prog))})}}}}catch(e){{}}")
        pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        wide = lambda: pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
        for li, l in enumerate(L):
            if li < FROM: continue
            pg.goto(B + l["id"] + ".html"); pg.wait_for_timeout(300)
            st = lambda: pg.locator(".pc-step.is-current")
            def cell(k): return st().locator(f"td.xl-cell[data-key='{k}']").first
            def typ(k, t):
                c = cell(k); c.scroll_into_view_if_needed(); (c.tap() if ph else c.click()); pg.wait_for_timeout(40)
                f = st().locator(".xl-formulabar").first
                if ph: f.fill(t); f.press("Enter")
                else: pg.keyboard.type(t); pg.keyboard.press("Enter")
                pg.wait_for_timeout(40)
            def fill(box):
                nb = st().locator(".xl-namebox").first; nb.fill(box); nb.press("Enter"); pg.wait_for_timeout(60)
                st().get_by_role("button", name="Fill down ↓", exact=True).first.click(); pg.wait_for_timeout(80)
            def press(name, where=None):
                (where or st()).get_by_role("button", name=name, exact=True).first.click(); pg.wait_for_timeout(60)
            def select(box):
                nb = st().locator(".xl-namebox").first; nb.fill(box); nb.press("Enter"); pg.wait_for_timeout(60)
            def panel(): return st().locator(".xl-panel:visible").first
            def do(line):
                """A solution line, done with the buttons and boxes on the page."""
                box = lambda lab: panel().get_by_label(lab, exact=True)
                if (m := re.match(r"Scenario summary of (.+)$", line)):
                    press("Scenario Manager…"); press("Summary…", panel()); box("Result cells").fill(m[1]); press("OK", panel())
                elif (m := re.match(r"Scenario ([^:]+): (\S+) = (.+)$", line)):
                    press("Scenario Manager…"); old = panel().get_by_label(m[1], exact=True)
                    if old.count(): old.check(); press("Edit…", panel())
                    else: press("Add…", panel()); box("Scenario name").fill(m[1]); box("Changing cells").fill(m[2])
                    press("OK", panel())
                    for k, v in enumerate(m[3].split(", ")): panel().locator("input").nth(k).fill(v)
                    ok("scenario panel width", wide() <= 1, wide()); press("OK", panel()); press("Close", panel())
                elif (m := re.match(r"Show scenario (.+)$", line)):
                    press("Scenario Manager…"); panel().get_by_label(m[1], exact=True).check(); press("Show", panel()); press("Close", panel())
                elif (m := re.match(r"Data Table (\S+): (?:row input (\w+))?(?:, )?(?:column input (\w+))?$", line)):
                    select(m[1]); press("Data Table…")
                    for lab, k in (("Row input cell", m[2]), ("Column input cell", m[3])):
                        if k: box(lab).focus(); c = cell(k); c.scroll_into_view_if_needed(); (c.tap() if ph else c.click()); pg.wait_for_timeout(50); ok("a click fills in the box", box(lab).input_value() == k, box(lab).input_value())
                    press("OK", panel())
                elif (m := re.match(r"Clear contents (.+)$", line)):
                    select(m[1])
                    if ph: press("Clear Contents")
                    else: st().locator(".xl-scroll").first.focus(); pg.keyboard.press("Delete"); pg.wait_for_timeout(60)
                else: raise SystemExit("not read: " + line)
            def stuck(k):
                c = cell(k); c.scroll_into_view_if_needed(); (c.tap() if ph else c.click()); f = st().locator(".xl-formulabar").first
                ok("curly brackets", f.input_value() == "{=TABLE(B7,B6)}", f.input_value())
                if not ph: pg.keyboard.type("5"); pg.wait_for_timeout(60); ok("message", "part of a data table" in st().inner_text(), "")
            def name_it(t):
                k, nm = t.split(" "); select(k); nb = st().locator(".xl-namebox").first; nb.fill(nm); nb.press("Enter"); pg.wait_for_timeout(60)
            ACTS = {"fill": fill, "do": do, "stuck": stuck, "name": name_it, "undo": lambda t: do("Show scenario Quiet month") if ph else (st().locator(".xl-scroll").first.focus(), pg.keyboard.press("Control+z"), pg.wait_for_timeout(60))}
            for i, s in enumerate(l["steps"]):
                pg.evaluate("i=>{document.querySelectorAll('.pc-step').forEach((s,k)=>s.classList.toggle('is-current',k===i));}", i); pg.wait_for_timeout(100)
                name = f"{w} {theme} {l['id']} {i + 1}"
                ok(name + " width", wide() <= 1, wide())
                if s["type"] == "code":
                    for line in s["solution"]:
                        m = re.match(r"([A-Z]+\d+): ?(.*)$", line); typ(m[1], m[2]) if m else do(line)
                    st().get_by_role("button", name="Submit").first.click(); pg.wait_for_timeout(120)
                    ok(name + " task", st().locator(".pc-result.is-pass").count() == 1, st().locator(".pc-result").first.inner_text()[:300] if st().locator(".pc-result").count() else "")
                elif "sheet" in s:
                    ok(name + " is tested", (li, i) in TRY)
                    for typed, want in TRY.get((li, i), []):
                        for k, t in typed: ACTS[k](t) if k in ACTS else typ(k, t)
                        got = {k: " ".join(st().locator(".xl-sum").first.locator("tr").last.inner_text().split()) if k == "sum" else cell(k).inner_text().strip() for k in want}
                        ok(name, got == want, got)
                cut = pg.evaluate("()=>[...document.querySelectorAll('.pc-step.is-current td.xl-cell')].filter(c=>{if(!c.innerText.trim())return false;const r=document.createRange();r.selectNodeContents(c);const b=c.getBoundingClientRect(),t=r.getBoundingClientRect();const e=[...c.querySelectorAll('*')].some(x=>x.scrollWidth>x.clientWidth+1&&x.clientWidth>0);return e||c.scrollWidth>c.clientWidth||t.width>b.width-4}).map(c=>c.dataset.key+' '+c.innerText)")
                ok(name + " cut text", not cut, cut)
                ok(name + " after width", wide() <= 1, wide())
                if SHOTS and s["type"] in ("learn", "code") and (w, theme) in ((390, "light"), (1280, "dark"), (768, "light")): pg.screenshot(path=f"{SHOTS}/{li + 1}-{i + 1:02}-{w}.png", full_page=True)
        pg.goto(B + "index.html"); pg.wait_for_timeout(400); ok(f"{w} index width", wide() <= 1, wide())
        ok(f"{w} {theme} errors", not errs, errs[:3]); print(w, theme, "done", n, bad, flush=True); ctx.close()
print("total", n, "bad", bad)
sys.exit(1 if bad else 0)
