"""Excel Expert Section 7: solves every task and does every try-it step with real clicks in Chrome (phone, tablet and desktop).
Run: python3 generate.py, serve build/ on port 8765 (cd build && python3 -m http.server 8765), then python3 scripts/test_excel_expert_section7_browser.py [folder for screenshots, or "" for none] [first lesson to test, such as 4]"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
R = str(Path(__file__).resolve().parent.parent) + "/"; B = "http://localhost:8765/excel-expert/"
L = json.load(open(R + "content/excel-expert/section-7.json"))["lessons"]
SHOTS = sys.argv[1] if len(sys.argv) > 1 else ""
FROM = int(sys.argv[2]) - 1 if len(sys.argv) > 2 else 0
bad = n = 0
def ok(name, c, extra=""):
    global bad, n
    n += 1
    if not c: bad += 1; print("FAIL", name, extra)
# (lesson, step): a list of (solution lines, what must be in the pivot table then: "row label": the numbers beside it, or "say": words in the message)
TRY = {
    (0, 0): [(["menu Group Date by Months"], {"Sep": "95", "Oct": "143", "Nov": "219", "Grand Total": "457"})],
    (0, 2): [([], {"Jan": "80"}), (["Group Date by Months, Years"], {"2026": "125", "2027": "60", "Feb": "25"})],
    (0, 3): [(["Group Packs from 1 to 20 by 5"], {"1-5": "6", "6-10": "3", "11-15": "2", "16-20": "1"})],
    (0, 5): [(["Group Date by Months, Quarters"], {"Qtr1": "210", "Jan": "89", "Qtr2": "298"}), (["Ungroup Date"], {"08/01/2026": "44", "Grand Total": "508"})],
    (0, 6): [(["fails Group Date"], {"say": "Cannot group that selection"}), (["A6: 30/06/2026", "Refresh", "Group Date by Months"], {"Jun": "2", "Jul": "6", "Aug": "5", "Sep": "5"})],
    (1, 0): [(["Pivot values: Sum of Sales, Sum of Sales", "Show Sum of Sales2 as % of Grand Total"], {"Ankle": "189 41.36%", "Knee": "88 19.26%", "Sport": "180 39.39%"})],
    (1, 1): [(["Pivot value name Sum of Sales2: Share of sales"], {"Row Labels": "Sum of Sales Share of sales"}), (["Pivot value name Share of sales: Sales"], {"say": "PivotTable field name already exists"})],
    (1, 3): [(["Show Sum of Sales2 as Running Total In Date"], {"Apr": "108 318", "May": "55 373", "Grand Total": "508"})],
    (1, 4): [(["Show Sum of Sales2 as Difference From Date: (previous)"], {"Jan": "89", "Feb": "36 -53", "Mar": "85 49"}), (["Show Sum of Sales2 as Difference From Date: Jan"], {"Jan": "89", "Feb": "36 -53", "Mar": "85 -4"})],
    (2, 0): [(["Calculated field Profit = =Sales-Costs"], {"Ankle": "189 111", "Knee": "88 45", "Sport": "180 106", "Grand Total": "457 262"})],
    (2, 1): [(["Calculated field Margin = =Profit/Sales", "Pivot value format Sum of Margin: Percentage"], {"Ankle": "189 111 58.73%"})],
    (2, 3): [([], {"Web shop": "35.00%"}), (["Calculated field Real margin = =(Sales-Costs)/Sales", "Pivot value format Sum of Real margin: Percentage"], {"Web shop": "35.00% 11.09%"})],
    (2, 4): [(["Calculated field Cost of one = =Costs/Packs sold"], {"say": "single quotes"}), (["Calculated field Cost of one = =Costs/'Packs sold'"], {"Ankle": "21 2.714285714", "Knee": "12 4"})],
    (3, 0): [(["Slicer Sock", "only Ankle"], {"Jan": "45", "Jun": "27", "Grand Total": "171"}), (["only Sport"], {"Grand Total": "216"})],
    (3, 1): [([], {"Grand Total": "171"}), (["multi Knee"], {"Grand Total": "292"}), (["Slicer Sock shows all"], {"Grand Total": "508"})],
    (3, 3): [(["only Leeds"], {"Grand Total": "200", "2 Grand Total": "459"}), (["Connect slicer Town to 1, 2"], {"2 Grand Total": "200", "2 Card": "156", "2 Cash": "44"})],
    (3, 5): [(["Delete slicer Sock"], {"Grand Total": "88", "say": "the filter is still on"}), (["Slicer Sock"], {"Grand Total": "88"}), (["Slicer Sock shows all", "Delete slicer Sock"], {"Grand Total": "457"})],
    (4, 0): [(["Pivot chart style 2"], {"css": ".pv-pic.pv-style-2"}), (["Pivot chart style 4"], {"css": ".pv-pic.pv-style-4"})],
    (4, 1): [(["button Sock: Sport"], {"Sep": "24", "Oct": "60", "Nov": "96"}), (["Pivot chart field buttons: off"], {"Nov": "96", "no": ".pv-chartfields"})],
    (4, 3): [(["Collapse Quarters (Date): Qtr1"], {"Qtr1": "210", "Jan": None, "Apr": "108"}), (["Collapse Quarters (Date)"], {"Apr": None, "Grand Total": "508"}), (["Expand Quarters (Date): Qtr2"], {"May": "55", "Jan": None})],
    (4, 4): [(["Show Details of Sum of Sales: Sock = Knee"], {"details": "19/09/2026 Knee 4 44 20|10/10/2026 Knee 1 11 7|14/11/2026 Knee 3 33 16"}), (["D4: 50"], {"details": "19/09/2026 Knee 4 44 20|10/10/2026 Knee 1 11 7|14/11/2026 Knee 3 33 16"})],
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
        pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.set_default_timeout(6000)
        wide = lambda: pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
        for li, l in enumerate(L):
            if li < FROM: continue
            pg.goto(B + l["id"] + ".html"); pg.wait_for_timeout(300)
            st = lambda: pg.locator(".pc-step.is-current")
            hit = lambda x: (x.scroll_into_view_if_needed(), x.tap() if ph else x.click(), pg.wait_for_timeout(50))
            def press(name, where=None): hit((where or st()).get_by_role("button", name=name, exact=True).first)
            panel = lambda: st().locator(".pv-panel:visible").first
            box = lambda lab: panel().locator("label.xl-panel-field").filter(has=pg.locator("span", has_text=re.compile("^" + lab + "$"))).locator("input, select")
            def close(): ok("panel width", wide() <= 1, wide()); press("OK", panel())
            def typ(k, t):
                hit(st().locator(f"td.xl-cell[data-key='{k}']").first); f = st().locator(".xl-formulabar").first
                if ph: f.fill(t); f.press("Enter")
                else: pg.keyboard.type(t); pg.keyboard.press("Enter")
                pg.wait_for_timeout(50)
            two = [0]
            root = lambda: st().locator(".pv").nth(two[0])
            def fields():
                """Opens the field list if it is closed."""
                b = root().locator(".pv-listbtn")
                if b.count() and b.get_attribute("aria-expanded") == "false": hit(b)
            def use():
                """Clicks a cell in the right pivot table: the buttons above the sheet work for the one that was used last."""
                c = root().locator(".pv-main > .pv-scroll td[data-say]")
                if c.count(): hit(c.last)
            def label(field): return root().locator(f".pv-grid td[data-f='{field}']").first
            def chip(name): fields(); hit(root().locator(".pv-area[data-area='vals'] button.pv-chip").filter(has_text=re.compile("^" + re.escape(name) + " \u25be$")).first)
            def settings(name): chip(name); press("Value Field Settings\u2026")
            def add(field, area): fields(); hit(root().get_by_label(f"Choose an area for {field}", exact=True).first); press("Add to " + area)
            def do(line):
                """A solution line, done with the buttons and boxes on the page."""
                menu = line.startswith("menu "); line = re.sub("^menu ", "", line)
                two[0] = 1 if line.startswith("Pivot table 2: ") else 0; line = re.sub("^Pivot table 2: ", "", line)
                sl = lambda f: st().get_by_role("group", name="Slicer: " + f, exact=True)
                pressed = lambda f: [b.inner_text() for b in sl(f).locator(".pv-sl-btn[aria-pressed='true']").all()]
                def opened(field):
                    if menu and not ph: label(field).click(button="right"); pg.wait_for_timeout(50); press("Group\u2026", panel())
                    else: hit(label(field)); press("Group Selection")
                if (m := re.match(r"([A-Z]+\d+): (.*)$", line)): typ(m[1], m[2])
                elif (m := re.match(r"(only|multi) (.+)$", line)):
                    f = st().locator(".pv-sl-name").first.inner_text()
                    if m[1] == "multi" and sl(f).get_by_role("button", name="Multi-Select").get_attribute("aria-pressed") == "false": press("Multi-Select", sl(f))
                    press(m[2], sl(f))
                elif (m := re.match(r"Slicer (.+) shows (.+)$", line)):
                    if m[2] == "all": press("Clear Filter", sl(m[1]))
                    elif ", " not in m[2]: press(m[2], sl(m[1]))
                    else:
                        want = m[2].split(", "); press("Multi-Select", sl(m[1]))
                        for b in sl(m[1]).locator(".pv-sl-btn").all_inner_texts():
                            if (b in want) != (b in pressed(m[1])): press(b, sl(m[1]))
                        ok("the slicer buttons", pressed(m[1]) == want, pressed(m[1]))
                elif (m := re.match(r"Slicer (.+)$", line)): use(); press("Slicer") if st().get_by_role("button", name="Slicer", exact=True).count() else hit(st().locator("button.xl-rb-adv", has_text=re.compile("^Slicer$")).first); panel().get_by_label(m[1], exact=True).check(); close()
                elif re.match(r"Connect slicer", line):
                    press("Report Connections\u2026", sl(re.match(r"Connect slicer (.+) to", line)[1]))
                    for n_ in (1, 2): panel().get_by_label(f"PivotTable{n_}", exact=True).check()
                    close()
                elif (m := re.match(r"Delete slicer (.+)$", line)): press("Delete slicer", sl(m[1]))
                elif line == "Pivot chart: Column": use(); hit(st().locator("button.xl-rb-adv", has_text="PivotChart").first)
                elif (m := re.match(r"Pivot chart title: (.+)$", line)): hit(st().locator("[data-pv='elements']").first); panel().get_by_label("Chart Title text").fill(m[1]); close()
                elif (m := re.match(r"Pivot chart style (\d)$", line)): press("Style " + m[1]); ok("the style is on", st().locator(f"[data-pv='st-{m[1]}'][aria-pressed='true']").count() == 1)
                elif line == "Pivot chart field buttons: off": hit(st().locator("[data-pv='fb']").first)
                elif (m := re.match(r"button (.+): (.+)$", line)):
                    hit(st().locator(f"[data-pv='cf-{m[1]}']").first); panel().get_by_label("(Select All)").uncheck(); panel().get_by_label(m[2], exact=True).check(); close()
                elif (m := re.match(r"(Expand|Collapse) ([^:]+): (.+)$", line)): press(m[1] + " " + m[3], root())
                elif (m := re.match(r"(Expand|Collapse) (.+)$", line)): hit(label(m[2])); hit(st().locator("button.xl-rb-adv", has_text=m[1] + " Field").first)
                elif (m := re.match(r"Show Details of (.+?): (.+) = (.+)$", line)):
                    c = root().locator(".pv-main > .pv-scroll tr").filter(has=pg.locator(f"td[data-f='{m[2]}'] .pv-t", has_text=re.compile("^" + m[3] + "$"))).locator("td[data-at]").first
                    if ph: hit(c); hit(st().locator("button.xl-rb-adv", has_text="Show Details").first)
                    else: c.dblclick(); pg.wait_for_timeout(60)
                elif line.startswith("Refresh"): hit(st().locator("button.xl-rb-adv", has_text="Refresh").first)
                elif (m := re.match(r"fails Group (.+)$", line)): opened(m[1])
                elif re.match(r"Pivot table (2 )?from", line):
                    hit(st().locator("td.xl-cell[data-key='A2']").first); hit(st().locator("button.xl-rb-adv", has_text="PivotTable").first); hit(st().locator(".xl-panel:visible .xl-panel-ok").first)
                elif (m := re.match(r"Pivot rows: (.+)$", line)): add(m[1], "Rows")
                elif (m := re.match(r"Pivot values: Average of (\w+)$", line)): settings("Sum of " + m[1]); box("Summarize value field by").select_option("Average"); close()
                elif (m := re.match(r"Pivot values: (.+)$", line)):
                    have = root().locator(".pv-area[data-area='vals'] button.pv-chip").count()
                    for v in m[1].split(", ")[have:]: add(v.split(" of ")[1], "Values")
                elif (m := re.match(r"Group (.+) by ((?:Months|Quarters|Years).*)$", line)):
                    opened(m[1])
                    for u in ("Months", "Quarters", "Years"): panel().get_by_label(u, exact=True).set_checked(u in m[2])
                    close()
                elif (m := re.match(r"Group (.+) from (\d+) to (\d+) by (\d+)$", line)):
                    opened(m[1])
                    for lab, v in zip(("Starting at", "Ending at", "By"), m.groups()[1:]): box(lab).fill(v)
                    close()
                elif (m := re.match(r"Ungroup (.+)$", line)): hit(label(m[1])); press("Ungroup")
                elif (m := re.match(r"Calculated field (.+?) = (.+)$", line)):
                    if not panel().count(): use() if two[0] else None; press("Calculated Field\u2026")
                    if box("Field").count() and box("Field").locator("option", has_text=re.compile("^" + m[1] + "$")).count(): box("Field").select_option(m[1])
                    else: box("Name").fill(m[1])
                    box("Formula").fill(m[2]); close()
                elif (m := re.match(r"Pivot value name (.+): (.+)$", line)): settings(m[1]); box("Custom Name").fill(m[2]); close()
                elif (m := re.match(r"Pivot value format (.+): (.+)$", line)): settings(m[1]); box("Number Format").select_option(label=m[2]); close()
                elif (m := re.match(r"Show (.+) as (Running Total In|% Difference From|Difference From) ([^:]+)(?:: (.+))?$", line)):
                    settings(m[1]); box("Show values as").select_option(label=m[2]); box("Base field").select_option(m[3])
                    if m[4]: box("Base item").select_option(m[4])
                    close()
                elif (m := re.match(r"Show (.+) as (.+)$", line)): settings(m[1]); box("Show values as").select_option(label=m[2]); ok("no base boxes", not box("Base field").is_visible()); close()
                else: raise SystemExit("not read: " + line)
            def table():   # the rows of the second pivot table start with "2 "
                out = {}
                for k in (1, 0):
                    for r in pg.evaluate("k=>{const b=document.querySelectorAll('.pc-step.is-current .pv')[k];return !b||b.hidden?[]:[...b.querySelectorAll('.pv-main > .pv-scroll tbody tr')].map(r=>[...r.querySelectorAll('td')].map(c=>(c.querySelector('.pv-t')||{}).textContent||''))}", k):
                        if r and r[0].strip(): out[("2 " if k else "") + r[0].strip()] = " ".join(x.strip() for x in r[1:] if x.strip())
                return out
            def copied(): return "|".join(" ".join(r) for r in pg.evaluate("()=>[...document.querySelectorAll('.pc-step.is-current .pv-detgrid tbody tr')].map(r=>[...r.cells].map(c=>c.textContent))"))
            for i, s in enumerate(l["steps"]):
                pg.evaluate("i=>{document.querySelectorAll('.pc-step').forEach((s,k)=>s.classList.toggle('is-current',k===i));}", i); pg.wait_for_timeout(100)
                name = f"{w} {theme} {l['id']} {i + 1}"
                ok(name + " width", wide() <= 1, wide())
                try:
                    if s["type"] == "code":
                        for line in s["solution"]: do(line)
                        st().get_by_role("button", name="Submit").first.click(); pg.wait_for_timeout(120)
                        ok(name + " task", st().locator(".pc-result.is-pass").count() == 1, st().locator(".pc-result").first.inner_text()[:300] if st().locator(".pc-result").count() else "")
                    elif "sheet" in s:
                        ok(name + " is tested", (li, i) in TRY)
                        for lines, want in TRY.get((li, i), []):
                            for line in lines: do(line)
                            t = table() | {"say": want.get("say", "") if want.get("say", "") in st().inner_text() else st().locator(".xl-msg, .xl-status").all_inner_texts()}
                            for k, v in want.items():
                                if k == "css": ok(name + v, st().locator(v).count() == 1)
                                elif k == "no": ok(name + v, st().locator(v).count() == 0)
                                elif k == "details": ok(name + " details", copied() == v, copied())
                                else: ok(name, t.get(k) == v, (k, v, t))
                except Exception as e: ok(name + " stopped", False, str(e)[:400])
                cut = pg.evaluate("()=>[...document.querySelectorAll('.pc-step.is-current td.xl-cell[data-key]')].filter(c=>{if(!c.innerText.trim())return false;const r=document.createRange();r.selectNodeContents(c);const b=c.getBoundingClientRect(),t=r.getBoundingClientRect();const e=[...c.querySelectorAll('*')].some(x=>x.scrollWidth>x.clientWidth+1&&x.clientWidth>0);return e||c.scrollWidth>c.clientWidth||t.width>b.width-4}).map(c=>c.dataset.key+' '+c.innerText)")
                ok(name + " cut text", not cut, cut)
                ok(name + " after width", wide() <= 1, wide())
                if SHOTS and s["type"] in ("learn", "code") and (w, theme) in ((390, "light"), (1280, "dark"), (768, "light")): pg.screenshot(path=f"{SHOTS}/{li + 1}-{i + 1:02}-{w}.png", full_page=True)
        pg.goto(B + "index.html"); pg.wait_for_timeout(400); ok(f"{w} index width", wide() <= 1, wide())
        ok(f"{w} {theme} errors", not errs, errs[:3]); print(w, theme, "done", n, bad, flush=True); ctx.close()
print("total", n, "bad", bad)
sys.exit(1 if bad else 0)
