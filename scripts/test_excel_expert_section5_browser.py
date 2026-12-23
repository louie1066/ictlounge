"""Excel Expert Section 5: solves every task and does the main try-it steps with real clicks in Chrome (phone, tablet and desktop).
Run: python3 generate.py, serve build/ on port 8765 (cd build && python3 -m http.server 8765), then python3 scripts/test_excel_expert_section5_browser.py [folder for pictures]"""
import json, re, sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright
R = str(Path(__file__).resolve().parent.parent) + "/"; B = "http://localhost:8765/excel-expert/"
L = json.load(open(R + "content/excel-expert/section-5.json"))["lessons"]
SHOTS = sys.argv[1] if len(sys.argv) > 1 else ""
bad = n = 0
def ok(name, c, extra=""):
    global bad, n
    n += 1
    if not c: bad += 1; print("FAIL", name, extra)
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
        for l in L:
            pg.goto(B + l["id"] + ".html"); pg.wait_for_timeout(300)
            st = lambda: pg.locator(".pc-step.is-current")
            def show(i): pg.evaluate("i=>{document.querySelectorAll('.pc-step').forEach((s,k)=>s.classList.toggle('is-current',k===i));window.dispatchEvent(new Event('resize'));}", i); pg.wait_for_timeout(100)
            def cell(k): return st().locator(f"td.xl-cell[data-key='{k}']").first
            def click(k): c = cell(k); c.scroll_into_view_if_needed(); (c.tap() if ph else c.click()); pg.wait_for_timeout(40)
            def typ(k, t):
                click(k)
                f = st().locator(".xl-formulabar").first
                if ph: f.fill(t); f.press("Enter")
                elif t: pg.keyboard.type(t); pg.keyboard.press("Enter")
                else: pg.keyboard.press("Delete")
                pg.wait_for_timeout(40)
            txt = lambda k: cell(k).inner_text().strip()
            def btn(t): e = st().get_by_role("button", name=t, exact=True).first; (e.tap() if ph else e.click()); pg.wait_for_timeout(80)
            rib = lambda t: (st().locator(".xl-ribbon button", has_text=t).first.click(), pg.wait_for_timeout(80))
            pan = lambda t: (st().locator(".xl-panel button", has_text=t).first.click(), pg.wait_for_timeout(80))
            def pick(a, z): nb = st().locator(".xl-namebox").first; nb.fill(f"{a}:{z}"); nb.press("Enter"); pg.wait_for_timeout(60)
            def sign(): e = st().locator(".xl-errsign"); (e.tap() if ph else e.click()); pg.wait_for_timeout(80)
            says = lambda: " / ".join(st().locator(".xl-status, [role=status]").all_inner_texts())
            watch = lambda: st().locator(".xl-watch").inner_text()
            arrows = lambda: st().locator(".xl-arrow").count()
            wide = lambda: pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
            def shot(name):
                if SHOTS: st().locator(".xl").first.scroll_into_view_if_needed(); st().locator(".xl").first.screenshot(path=f"{SHOTS}/{name}-{w}-{theme}.png")
            def inview(name):   # every button of the open panel is on the screen
                for e in st().locator(".xl-panel button, .xl-watch button").all():
                    x = e.bounding_box()
                    if x: ok(name + " button in view", x["x"] >= 0 and x["x"] + x["width"] <= w + 1, x)
            for i, s in enumerate(l["steps"]):
                show(i); name = f"{w} {theme} {l['id']} {i + 1}"
                ok(name + " width", wide() <= 1, wide())
                if s["type"] == "code":
                    for line in s["solution"]:
                        if m := re.match(r"([A-Z]+\d+): ?(.*)$", line): typ(m[1], m[2])
                        elif m := re.match(r"Trace (precedents|dependents) (\w+)(?: x(\d))?$", line):
                            click(m[2]); [rib("Trace " + m[1].capitalize()) for _ in range(int(m[3] or 1))]; ok(name + " arrows", arrows() > 0)
                        elif m := re.match(r"Evaluate (\w+)$", line):
                            click(m[1]); rib("Evaluate Formula"); inview(name)
                            for _ in range(30):
                                if st().locator(".xl-panel-ok").inner_text() == "Restart": break
                                pan("Evaluate")
                            ok(name + " evaluated", st().locator(".xl-panel-ok").inner_text() == "Restart"); ok(name + " box", wide() <= 1); pan("Close")
                        elif m := re.match(r"Convert (\w+)(?::(\w+))? to number$", line):
                            (pick(m[1], m[2]) if m[2] else click(m[1])); sign(); inview(name); pan("Convert to Number")
                        elif m := re.match(r"Ignore error (\w+)$", line): click(m[1]); sign(); pan("Ignore Error")
                        elif m := re.match(r"Add watch (\w+)(?:, (\w+))?$", line):
                            if not st().locator(".xl-watch").is_visible(): rib("Watch Window")
                            for k in filter(None, m.groups()): click(k); st().locator(".xl-watch-head button").click(); pan("Add")
                            inview(name)
                        elif m := re.match(r"Delete watch (.*)$", line):
                            for k in m[1].split(", "): st().get_by_role("button", name="Delete Watch: " + k, exact=True).click(); pg.wait_for_timeout(60)
                        elif m := re.match(r"Go to (.*)$", line): st().locator(".xl-tab", has_text=m[1]).first.click(); pg.wait_for_timeout(80)
                        else: ok(name + " line", False, line)
                        ok(name + " width after", wide() <= 1, (line, wide()))
                    if l["id"] == "starlight-costume-hire" and i in (7, 10): shot(f"project-{i + 1}")
                    st().get_by_role("button", name="Submit").first.click(); pg.wait_for_timeout(120)
                    ok(name + " task", st().locator(".pc-result.is-pass").count() == 1, st().locator(".pc-result").first.inner_text()[:300] if st().locator(".pc-result").count() else "")
                elif s["type"] == "learn" and "sheet" in s:
                    k = (l["id"], i)
                    if k == ("trace-precedents-and-dependents", 0):
                        click("E2"); rib("Trace Precedents"); ok(name, arrows() == 3 and "E2 uses B2, C2 and D2" in says(), says()); shot("trace"); click("E7"); rib("Trace Precedents"); ok(name + " range", arrows() == 4 and st().locator(".xl-arrow-box").count() == 1, arrows()); rib("Trace Precedents"); ok(name + " level 2", arrows() == 16, arrows()); rib("Remove Arrows"); ok(name + " gone", arrows() == 0)
                    if k == ("trace-precedents-and-dependents", 1): click("H2"); rib("Trace Dependents"); ok(name, arrows() == 5, arrows()); rib("Trace Dependents"); ok(name + " F7", "F7" in says(), says()); rib("Trace Dependents"); ok(name + " beep", "no more levels" in says(), says())
                    if k == ("trace-precedents-and-dependents", 3):
                        click("B7"); rib("Trace Precedents"); ok(name + " red", st().locator(".xl-arrow.is-bad").count() == 1); rib("Trace Precedents"); shot("red"); typ("B4", "40"); ok(name, txt("B7") == "5" and st().locator(".xl-arrow.is-bad").count() == 0); a = arrows(); typ("B7", "=B5+B6*2"); ok(name + " fewer", arrows() == a - 2, (a, arrows()))
                    if k == ("evaluate-formula", 0):
                        click("E2"); rib("Evaluate Formula"); ok(name + " u", st().locator(".xl-ev u").inner_text() == "B2"); pan("Evaluate"); pan("Evaluate"); ok(name + " b", st().locator(".xl-ev-f").inner_text() == "(3+2)*D2", st().locator(".xl-ev-f").inner_text()); shot("evaluate"); [pan("Evaluate") for _ in range(3)]; ok(name, st().locator(".xl-ev-f").inner_text() == "20"); pan("Close"); ok(name + " same", st().locator(".xl-panel").is_hidden())
                    if k == ("evaluate-formula", 3):
                        click("B7"); rib("Evaluate Formula"); pan("Step In"); ok(name, st().locator(".xl-ev-line").count() == 2); inview(name); shot("stepin"); pan("Step Out"); ok(name + " out", st().locator(".xl-ev-f").inner_text() == "10*B5-B6", st().locator(".xl-ev-f").inner_text()); [pan("Evaluate") for _ in range(4)]; ok(name + " end", st().locator(".xl-ev-f").inner_text() == "32"); pan("Restart"); ok(name + " again", st().locator(".xl-ev-f").inner_text() == "B4*B5-B6"); pan("Close")
                    if k == ("error-checking-rules", 0): ok(name + " tri", st().locator(".has-err").count() == 1); click("B4"); sign(); shot("menu"); inview(name); pan("Convert to Number"); ok(name, txt("B7") == "26" and st().locator(".has-err").count() == 0); btn("↶ Undo") if False else st().locator(".xl-undo").click(); pg.wait_for_timeout(80); ok(name + " undo", txt("B7") == "21", txt("B7"))
                    if k == ("error-checking-rules", 1): click("E4"); sign(); pan("Copy Formula from Above"); ok(name, txt("E4") == "26")
                    if k == ("error-checking-rules", 2): rib("Error Checking"); pan("Update Formula"); ok(name, txt("E7") == "98" and "complete" in says(), says())
                    if k == ("error-checking-rules", 4): click("E4"); sign(); pan("Ignore Error"); ok(name, st().locator(".has-err").count() == 0 and txt("E7") == "85")
                    if k == ("error-checking-rules", 5): rib("Options"); st().locator(".xl-panel label", has_text="empty cells").click(); inview(name); shot("rules"); pan("OK"); ok(name, st().locator(".has-err").count() == 1, says())
                    if k == ("watch-window", 0): click("D20"); rib("Watch Window"); st().locator(".xl-watch-head button").click(); pan("Add"); ok(name, "164.5" in watch(), watch()); typ("B2", "10"); ok(name + "b", "182.5" in watch(), watch()); shot("watch"); inview(name)
                    if k == ("watch-window", 1): ok(name, "80" in watch()); st().locator(".xl-tab", has_text="Prices").first.click(); pg.wait_for_timeout(80); typ("B3", "5"); ok(name + "b", "91" in watch() and "Orders" in watch(), watch()); shot("watch2"); st().locator(".xl-watch-go").click(); pg.wait_for_timeout(80); ok(name + " go", txt("D6") == "91", txt("D6"))
                    if k == ("watch-window", 3): ok(name, "Total_kilos" in watch(), watch()); click("D8"); nb = st().locator(".xl-namebox").first; nb.fill("Big_total"); nb.press("Enter"); pg.wait_for_timeout(80); ok(name + "b", "Big_total" in watch(), watch()); shot("names")
                    if k == ("circular-references", 0):
                        ok(name + " ready", "Ready" in says()); typ("B10", "=SUM(B2:B10)"); pg.wait_for_timeout(60); ok(name + " warns", st().locator(".xl-loopbox").is_visible()); shot("loop"); pan("OK"); ok(name, "Circular References: B10" in says() and txt("B10") == "0", says()); typ("B10", "=SUM(B2:B9)"); ok(name + "b", txt("B10") == "40" and "Ready" in says(), says())
                    if k == ("circular-references", 1): rib("Circular References"); ok(name + " list", "B4" in st().locator(".xl-panel").inner_text()); inview(name); pan("Close"); click("B5"); rib("Trace Precedents"); rib("Trace Precedents"); shot("circle"); typ("B4", "=(B2-B3)*10%"); ok(name, txt("B5") == "900", txt("B5"))
                    ok(name + " after width", wide() <= 1, wide())
        # Saved work comes back
        pg.goto(B + "error-checking-rules.html"); pg.wait_for_timeout(300); show(8); ok(f"{w} {theme} saved", st().locator(".has-err").count() == 0 and txt("E7") == "93", (st().locator(".has-err").count(), txt("E7")))
        pg.goto(B + "watch-window.html"); pg.wait_for_timeout(300); show(5); ok(f"{w} {theme} saved watches", "108" in watch(), watch())
        for page in ("section-5-notes.html", "index.html"):
            pg.goto(B + page); pg.wait_for_timeout(500); sw = wide(); ok(f"{w} {page} width", sw <= 1, sw)
        ok(f"{w} {theme} errors", not errs, errs[:3]); print(w, theme, "done", n, bad, flush=True); ctx.close()
print("total", n, "bad", bad)
