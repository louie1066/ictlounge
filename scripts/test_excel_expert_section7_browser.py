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
            def label(field): return st().locator(f".pv-grid td[data-f='{field}']").first
            def chip(name): hit(st().locator(".pv-area[data-area='vals'] button.pv-chip").filter(has_text=re.compile("^" + re.escape(name) + " \u25be$")).first)
            def settings(name): chip(name); press("Value Field Settings\u2026")
            def add(field, area): hit(st().get_by_label(f"Choose an area for {field}", exact=True).first); press("Add to " + area)
            def do(line):
                """A solution line, done with the buttons and boxes on the page."""
                menu = line.startswith("menu "); line = re.sub("^menu ", "", line)
                def opened(field):
                    if menu and not ph: label(field).click(button="right"); pg.wait_for_timeout(50); press("Group\u2026", panel())
                    else: hit(label(field)); press("Group Selection")
                if (m := re.match(r"([A-Z]+\d+): (.*)$", line)): typ(m[1], m[2])
                elif line == "Refresh": hit(st().locator("button.xl-rb-adv", has_text="Refresh").first)
                elif (m := re.match(r"fails Group (.+)$", line)): opened(m[1])
                elif re.match(r"Pivot table from", line):
                    hit(st().locator("td.xl-cell[data-key='A2']").first); hit(st().locator("button.xl-rb-adv", has_text="PivotTable").first); hit(st().locator(".xl-panel:visible .xl-panel-ok").first)
                elif (m := re.match(r"Pivot rows: (.+)$", line)): add(m[1], "Rows")
                elif (m := re.match(r"Pivot values: Average of (\w+)$", line)): settings("Sum of " + m[1]); box("Summarize value field by").select_option("Average"); close()
                elif (m := re.match(r"Pivot values: (.+)$", line)):
                    have = st().locator(".pv-area[data-area='vals'] button.pv-chip").count()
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
                    press("Calculated Field\u2026") if not panel().count() else None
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
            def table():
                return {r[0].strip(): " ".join(x.strip() for x in r[1:] if x.strip()) for r in pg.evaluate("()=>[...document.querySelectorAll('.pc-step.is-current .pv-grid tbody tr')].map(r=>[...r.querySelectorAll('td')].map(c=>(c.querySelector('.pv-t')||{}).textContent||''))") if r and r[0].strip()}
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
                            ok(name, all(t.get(k) == v for k, v in want.items()), (want, t))
                except Exception as e: ok(name + " stopped", False, str(e)[:400])
                cut = pg.evaluate("()=>[...document.querySelectorAll('.pc-step.is-current td.xl-cell[data-key]')].filter(c=>{if(!c.innerText.trim())return false;const r=document.createRange();r.selectNodeContents(c);const b=c.getBoundingClientRect(),t=r.getBoundingClientRect();const e=[...c.querySelectorAll('*')].some(x=>x.scrollWidth>x.clientWidth+1&&x.clientWidth>0);return e||c.scrollWidth>c.clientWidth||t.width>b.width-4}).map(c=>c.dataset.key+' '+c.innerText)")
                ok(name + " cut text", not cut, cut)
                ok(name + " after width", wide() <= 1, wide())
                if SHOTS and s["type"] in ("learn", "code") and (w, theme) in ((390, "light"), (1280, "dark"), (768, "light")): pg.screenshot(path=f"{SHOTS}/{li + 1}-{i + 1:02}-{w}.png", full_page=True)
        pg.goto(B + "index.html"); pg.wait_for_timeout(400); ok(f"{w} index width", wide() <= 1, wide())
        ok(f"{w} {theme} errors", not errs, errs[:3]); print(w, theme, "done", n, bad, flush=True); ctx.close()
print("total", n, "bad", bad)
sys.exit(1 if bad else 0)
