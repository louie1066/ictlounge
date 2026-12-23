"""Excel Expert Section 4: solves every task and does the main try-it steps with real clicks in Chrome (phone, tablet and desktop).
Run: python3 generate.py, serve build/ on port 8765 (cd build && python3 -m http.server 8765), then python3 scripts/test_excel_expert_section4_browser.py"""
import json, re, sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright
R = str(Path(__file__).resolve().parent.parent) + "/"; B = "http://localhost:8765/excel-expert/"
L = json.load(open(R + "content/excel-expert/section-4.json"))["lessons"]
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
            def show(i): pg.evaluate("i=>{document.querySelectorAll('.pc-step').forEach((s,k)=>s.classList.toggle('is-current',k===i));}", i); pg.wait_for_timeout(100)
            def cell(k): return st().locator(f"td.xl-cell[data-key='{k}']").first
            def click(k): c = cell(k); c.scroll_into_view_if_needed(); (c.tap() if ph else c.click()); pg.wait_for_timeout(40)
            def typ(k, t):
                click(k)
                f = st().locator(".xl-formulabar").first
                if ph: f.fill(t); f.press("Enter")
                else: pg.keyboard.type(t); pg.keyboard.press("Enter")
                pg.wait_for_timeout(40)
            txt = lambda k: cell(k).inner_text().strip()
            def btn(t): st().get_by_role("button", name=t, exact=True).first.click(); pg.wait_for_timeout(80)
            def pick(a, z): nb = st().locator(".xl-namebox").first; nb.fill(f"{a}:{z}"); nb.press("Enter"); pg.wait_for_timeout(60)
            def define(name, f, note=""):
                if st().locator(".xl-panel").is_hidden(): btn("Define Name")
                st().locator(".xl-dn-name").fill(name); st().locator(".xl-dn-refers").fill(f)
                if note: st().locator(".xl-dn-comment").fill(note)
                btn("OK")
            def edit(name, f): btn("Name Manager"); st().get_by_role("button", name="Edit the function " + name).click(); define(name, f)
            says = lambda: st().locator(".xl-say, .xl-status, [role=status]").all_inner_texts()
            for i, s in enumerate(l["steps"]):
                show(i); name = f"{w} {theme} {l['id']} {i + 1}"
                wide = lambda: pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
                ok(name + " width", wide() <= 1, wide())
                if s["type"] == "code":
                    for line in s["solution"]:
                        if m := re.match(r"([A-Z]+\d+): ?(.*)$", line): typ(m[1], m[2])
                        elif m := re.match(r"Define (\w+): (.*)$", line): (edit if m[1] in s["sheet"].get("named", {}) else define)(m[1], m[2]); ok(name + " box", wide() <= 1, wide())
                        elif m := re.match(r"Format (\w+):(\w+): Short date", line):
                            pick(m[1], m[2]); st().locator("select:visible").filter(has=pg.locator("option", has_text="Short date")).first.select_option(label="Short date"); pg.wait_for_timeout(60)
                        else: ok(name + " line", False, line)
                    st().get_by_role("button", name="Submit").first.click(); pg.wait_for_timeout(120)
                    ok(name + " task", st().locator(".pc-result.is-pass").count() == 1, st().locator(".pc-result").first.inner_text()[:300] if st().locator(".pc-result").count() else "")
                elif s["type"] == "learn" and "sheet" in s:
                    k = (l["id"], i)
                    if k == ("switch-function", 0): typ("C2", '=SWITCH(B2,"S","Small","M","Medium","L","Large")'); ok(name, txt("C2") == "Small"); pick("C2", "C6"); btn("Fill down ↓"); ok(name + " fill", [txt(f"C{r}") for r in range(2, 7)] == ["Small", "Large", "Medium", "Small", "#N/A"], [txt(f"C{r}") for r in range(2, 7)])
                    if k == ("let-function", 3):
                        typ("D2", "=LET(tax1,B2*0.2,B2+tax1)"); ok(name + " refused", any("TAX1 looks like a cell" in t for t in says()), says()); pg.keyboard.press("Escape")
                        if ph: st().locator(".xl-formulabar").first.press("Escape")
                        typ("D2", "=LET(tax,B2*0.2,B2+tax)"); typ("D3", "=LET(tax,B3*0.2,B3+tax)+tax"); ok(name, [txt("D2"), txt("D3")] == ["48", "#NAME?"], [txt("D2"), txt("D3")])
                    if k == ("lambda-function", 1): typ("D2", "=LAMBDA(width,height,width*height)"); ok(name, txt("D2") == "#CALC!"); typ("D2", "=LAMBDA(width,height,width*height)(B2,C2)"); ok(name + "b", txt("D2") == "2000")
                    if k == ("name-your-own-function", 0):
                        define("SUM", "=LAMBDA(x,x)"); ok(name + " SUM", any("already a function" in t for t in says()), says())
                        define("FRAMEPRICE", "=LAMBDA(width,height,width*height*0.02)(1,2)"); ok(name + " call", any("Leave out the call" in t for t in says()), says())
                        define("FRAMEPRICE", "=LAMBDA(width,height,width*height*0.02)", "Price from width and height in cm"); typ("E2", "=FRAMEPRICE(B2,C2)"); ok(name, txt("E2") == "40", txt("E2"))
                        btn("Name Manager"); ok(name + " comment", "Price from width" in st().locator(".xl-panel").inner_text()); ok(name + " manager width", wide() <= 1); bx = st().get_by_role("button", name="Edit the function FRAMEPRICE").bounding_box(); ok(name + " Edit in view", bx["x"] + bx["width"] <= w, bx)
                        if SHOTS: st().locator(".xl-panel").scroll_into_view_if_needed(); pg.screenshot(path=f"{SHOTS}/manager-{w}-{theme}.png")
                        btn("Close"); [(st().get_by_role("button", name=re.compile("Undo")).first.click(), pg.wait_for_timeout(80)) for _ in "ab"]; ok(name + " undo", txt("E2") == "", txt("E2"))
                    if k == ("name-your-own-function", 1): edit("FRAMEPRICE", "=LAMBDA(width,height,width*height*0.03)"); ok(name, [txt(f"D{r}") for r in range(2, 7)] == ["60", "36", "144", "105", "18"])
                    if k == ("name-your-own-function", 3): typ("D2", "=FRAMEPRICE(B2:B6,C2:C6)"); typ("F2", "=SUM(FRAMEPRICE(B2:B6,C2:C6))"); ok(name, [txt("D6"), txt("F2")] == ["12", "242"], [txt("D6"), txt("F2")])
                    if k == ("today-and-now", 0): typ("B1", "=TODAY()"); typ("B2", "=NOW()"); typ("B3", "=TODAY()+7"); ok(name, [txt("B1"), txt("B3")] == ["17/03/2027", "24/03/2027"] and txt("B2").startswith("17/03/2027 10:"), [txt(x) for x in ("B1", "B2", "B3")])
                    if k == ("today-and-now", 1): a = txt("B2"); btn("Calculate Now"); ok(name, txt("B2") != a and txt("B1") == "17/03/2027", (a, txt("B2"))); ok(name + " says", any("NOW shows the new time" in t for t in says()), says())
                    if k == ("today-and-now", 3): typ("E2", "=TODAY()"); typ("C2", "=B2-$E$2"); ok(name, txt("C2") == "2" and txt("E2") == "17/03/2027"); typ("E2", "20/3/2027"); ok(name + "b", txt("C2") == "-1")
                    if k == ("workday-and-networkdays", 0): typ("D2", "=WORKDAY(B2,C2)"); ok(name, txt("D2") == "46464", txt("D2"))
                    ok(name + " after width", wide() <= 1, wide())
                    if SHOTS and k in (("switch-function", 0), ("name-your-own-function", 1), ("today-and-now", 1), ("workday-and-networkdays", 3)): pg.screenshot(path=f"{SHOTS}/{l['id']}-{i + 1}-{w}-{theme}.png", full_page=True)
        for page in ("section-4-notes.html", "index.html"):
            pg.goto(B + page); pg.wait_for_timeout(500); sw = pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth"); ok(f"{w} {page} width", sw <= 1, sw)
        ok(f"{w} {theme} errors", not errs, errs[:3]); print(w, theme, "done", n, bad, flush=True); ctx.close()
print("total", n, "bad", bad)
