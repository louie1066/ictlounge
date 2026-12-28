"""Access Basic: does every task of the built sections by hand in Chrome (mouse and keyboard at 1280, taps at 390), tests the help ladder, saved work, Reset, full screen and
the notes, and opens every screen at four widths in light and dark. Build the site first. Run: python3 scripts/test_access_browser.py [folder for pictures] [section numbers]
Access Intermediate: ACC_COURSE=access-igcse python3 scripts/test_access_browser.py ... (its own steps are in scripts/test_access_igcse_steps.py; for ACC_COURSE=access-advanced, in test_access_advanced_steps.py). ACC_PART=hand or look runs only one half."""
import asyncio, functools, http.server, json, os, re, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright
if os.environ.get("ACC_COURSE") == "access-advanced": from test_access_advanced_steps import more
else: from test_access_igcse_steps import more

COURSE, PART = os.environ.get("ACC_COURSE", "access-course"), os.environ.get("ACC_PART", "")

ROOT = Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B, KEY, CUR = f"http://127.0.0.1:{srv.server_port}/", {"access-course": "computelounge-accesscourse-v1", "access-igcse": "computelounge-accesscourse2-v1", "access-advanced": "computelounge-accesscourse3-v1"}[COURSE], ".pc-step.is-current "
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] != "-" else None
C = ROOT / "content" / COURSE
course = json.loads((C / "course.json").read_text(encoding="utf-8"))
ONLY = [int(x) for x in sys.argv[2:]]
SECS = [s for s in course["sections"] if s.get("file") and (not ONLY or s["number"] in ONLY)]
LESSONS = [les for s in SECS for les in json.loads((C / s["file"]).read_text(encoding="utf-8"))["lessons"]]
PAGES = [les["id"] for les in LESSONS] + [f"section-{s['number']}-notes" for s in SECS] + ["index"]
PHONE = "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36"
bad = n = 0
def ok(good, label, extra=""):
    global bad, n
    n += 1
    if not good: bad += 1; print("FAIL", label, extra)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def page(w, theme, les, step, h=900):
            ph = w < 768
            c = await b.new_context(viewport={"width": w, "height": h}, has_touch=ph, is_mobile=ph, user_agent=PHONE if ph else None)
            pr = json.dumps({"done": {}, "reached": {les: step}, "code": {}, "last": "", "help": {}})
            await c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;localStorage.setItem('{KEY}',{json.dumps(pr)})}}}}catch(e){{}}")
            pg = await c.new_page(); pg.errs = []; pg.on("pageerror", lambda e: pg.errs.append(str(e)))
            await pg.goto(f"{B}{COURSE}/{les}.html"); await pg.wait_for_timeout(250)
            return pg
        async def submit(pg):
            await pg.click(CUR + ".pc-submit"); await pg.wait_for_timeout(150)
            return await pg.locator(CUR + ".pc-result.is-pass").count() == 1
        async def by_hand(pg, st, phone):   # does what the solution says with clicks and keys
            press = pg.tap if phone else pg.click
            at_form = [st['base']['tables'][0]['name']] if st['base']['tables'] else ['']   # the table of the form that is open
            async def source(name):   # Tables/Queries in a wizard. With one table there is nothing to choose
                if await pg.locator(CUR + '.acc-card select').count(): await pg.select_option(CUR + '.acc-card select >> nth=0', name)
            async def cell(row, field):
                if await pg.locator(CUR + ".acc-one").count():   # a form with one record on the screen
                    return CUR + f".acc-one [data-f='{[f[0] for t in st['base']['tables'] if t['name'] == at_form[0] for f in t['fields']].index(field)}']"
                f = await pg.evaluate("([c,n])=>[...document.querySelectorAll(c+' .acc-grid thead th')].slice(1).findIndex(x=>x.textContent===n)", [CUR.strip(), field])
                return CUR + f".acc-grid tbody tr:nth-child({row}) [data-f='{f}']"
            async def put(row, pairs):
                if await pg.locator(CUR + ".acc-one").count() and row != int(await pg.input_value(CUR + ".acc-recbox")): await pg.fill(CUR + ".acc-recbox", str(row)); await pg.keyboard.press("Enter")
                for x in re.split(r", (?=\w+ = )", pairs):
                    field, v = x.split(" = "); c = await cell(row, field)
                    if await pg.get_attribute(c, "type") == "checkbox":
                        if await pg.is_checked(c) != (v == "Yes"): await press(c)
                    else:
                        await press(c); await pg.keyboard.press("Control+a"); await pg.keyboard.type(v)
            async def row_of(name): return 1 + await pg.evaluate("([c,n])=>[...document.querySelectorAll(c+\" .acc-design [data-d='n']\")].findIndex(x=>x.value===n)", [CUR.strip(), name])
            async def design(row, pairs):   # one row of Design View, and the properties under it
                at = lambda col: CUR + f".acc-design tbody tr:nth-child({row}) [data-d='{col}']"
                for x in re.split(r", (?=(?:Field Name|Data Type|Field Size|Format|Decimal Places|Display Control|Description|Default Value|Validation Rule|Validation Text|Required|List|Limit to List) = )", pairs):
                    k, v = x.split(" = ", 1)
                    if k in ("Field Name", "Description"): await press(at("n" if k == "Field Name" else "d")); await pg.keyboard.press("Control+a"); await pg.keyboard.type(v)
                    elif k == "Data Type": await pg.select_option(at("t"), label=v); await pg.focus(at("t"))
                    elif k == "List":   # the three pages of the Lookup Wizard
                        await pg.select_option(at("t"), label="Lookup Wizard..."); nx = CUR + ".acc-next"; await press(nx); await pg.fill(CUR + ".acc-values", v.replace("; ", "\n")); await press(nx)
                        if "Limit to List = Yes" in pairs: await pg.check(CUR + ".acc-card input[type=checkbox]")
                        await press(nx)
                    elif k == "Limit to List" and pairs.startswith("List = "): continue
                    else:
                        if await pg.locator(at("n")).evaluate("e=>!e.closest('tr').classList.contains('is-cur')"): await press(at("n"))
                        p1 = CUR + f".acc-props [data-p='{dict(zip(('Field Size', 'Format', 'Default Value', 'Validation Rule', 'Validation Text', 'Required', 'Limit to List', 'Decimal Places', 'Display Control'), ('s', 'f', 'dv', 'vr', 'vt', 'q', 'lo', 'p', 'dc')))[k]}']"
                        if await pg.locator(p1).evaluate("e=>e.tagName") == "SELECT": await pg.select_option(p1, label=v)
                        else: await pg.fill(p1, v); await pg.keyboard.press("Enter" if k == "Format" else "Tab")
            head = lambda f: CUR + f".acc-grid thead th[data-h] >> text=/^{f}$/"
            async def menu(f, op):   # the arrow beside a field name, and a line in its menu
                await press(CUR + f".acc-colbtn[aria-label*=' {f}']"); await press(CUR + f".acc-card .acc-menuline >> text={op}")
            async def column(f): return await pg.evaluate("([c,n])=>[...document.querySelectorAll(c+\" .acc-q-f [data-q^='f']\")].findIndex(x=>x.value.split('.').pop()===n)", [CUR.strip(), f])
            for l in st["solution"]:
                pg.now = l
                if COURSE != "access-course" and await more(pg, l, CUR, press, phone, ok): continue
                m = re.match(r"\[Create a form for (.+)\]", l)
                if m:   # a click selects the table in the Navigation Pane. A tap opens it
                    if phone and await pg.locator(CUR + ".is-shut").count(): await pg.tap(CUR + ".acc-sidehead")
                    await press(CUR + f".acc-obj >> text=/^{m[1]}$/"); await press(CUR + ".acc-rb-form"); continue
                m = re.match(r"\[Create a report for (.+)\]", l)
                if m:
                    if phone and await pg.locator(CUR + ".is-shut").count(): await pg.tap(CUR + ".acc-sidehead")
                    await press(CUR + f".acc-obj >> text=/^{m[1]}$/"); await press(CUR + ".acc-rb-report"); continue
                m = re.match(r"\[Report Wizard: (.+)\]", l)
                if m:
                    p = m[1].split("; "); nx, sel = CUR + ".acc-next", CUR + ".acc-card select"; await press(CUR + ".acc-rb-rwizard"); await source(p[0])
                    for f in p[1].split(", "): o = pg.locator(CUR + f".acc-qfield[aria-label='Choose {f}']"); await (o.tap() if phone else o.dblclick())
                    opt = dict(x.split(" = ") for x in p[2:-2]); await press(nx); await pg.select_option(sel, opt.get("Group", "")); await press(nx)
                    if "Sort" in opt: await pg.select_option(sel + " >> nth=0", opt["Sort"].replace(" (desc)", "")); await pg.select_option(sel + " >> nth=1", "-1" if "(desc)" in opt["Sort"] else "1")
                    await press(nx); await press(CUR + f".acc-card .acc-option >> text={p[-2]}"); await press(nx); await pg.fill(CUR + ".acc-card input", p[-1]); await press(nx); ok(await pg.locator(CUR + ".acc-page").count() == 1, "the wizard opens Print Preview"); continue
                if l in ("[Go to Report View]", "[Go to Layout View]", "[Go to Print Preview]") and await pg.locator(CUR + ".acc-rep," + CUR + ".acc-pages").count():
                    if await pg.locator(CUR + ".acc-pages").count(): await press(CUR + ".acc-rb-shutp")
                    await press(CUR + {"R": ".acc-rb-rview", "L": ".acc-rb-rlay", "P": ".acc-rb-preview"}[l[7]]); continue
                if l in ("[Portrait]", "[Landscape]"): await press(CUR + (".acc-rb-port" if l == "[Portrait]" else ".acc-rb-land")); continue
                m = re.match(r"\[Publish PDF: (.+)\]", l)
                if m: await press(CUR + ".acc-rb-pdf"); await pg.fill(CUR + ".acc-card input", m[1]); await press(CUR + ".acc-ok"); ok("no real file" in await pg.inner_text(CUR + ".wd-status"), "the page says that it makes no file"); continue
                m = re.match(r"Report title: (.+)", l)
                if m: await pg.fill(CUR + ".acc-ltitle", m[1]); continue
                async def rcell(f): return CUR + f"td[data-c='{await pg.evaluate("([c,f])=>[...document.querySelectorAll(c+' .acc-rhead')].findIndex(x=>x.getAttribute('aria-label')==='Heading of '+f)", [CUR.strip(), f])}'] >> nth=1"
                m = re.match(r"\[Group On (\w+)\]", l)
                if m:   # a computer right-clicks, a phone uses Group & Sort
                    if phone: await press(CUR + ".acc-rb-group"); await pg.select_option(CUR + ".acc-card select >> nth=0", m[1]); await press(CUR + ".acc-ok")
                    else: await pg.click(await rcell(m[1]), button="right"); await press(CUR + f".acc-menuline >> text=Group On {m[1]}")
                    continue
                m = re.match(r"\[Sort by (\w+)( \(desc\))?\]", l)
                if m: await press(CUR + ".acc-rb-group"); await pg.select_option(CUR + ".acc-card select >> nth=1", m[1]); await pg.select_option(CUR + ".acc-card select >> nth=2", "-1" if m[2] else "1"); await press(CUR + ".acc-ok"); continue
                m = re.match(r"\[(Take away total|Total) (\w+): (.+)\]", l)
                if m: await press(await rcell(m[2])); await press(CUR + ".acc-rb-total"); await press(CUR + f".acc-menuline >> text={'Take away Total' if m[1] != 'Total' else 'Total'} {m[2]}: {m[3]}"); continue
                m = re.match(r"Column (\w+): ((?:Heading|Width) = .+)", l)
                if m:
                    a, v = m[2].split(" = ", 1)
                    if a == "Heading": await pg.fill(CUR + f".acc-rhead[aria-label='Heading of {m[1]}']", v); continue
                    await press(await rcell(m[1]))
                    while await pg.locator(CUR + ".wd-status >> text=wide enough").count() == 0: await press(CUR + ".acc-fb-more")
                    continue
                m = re.match(r"\[Form Wizard: (.+?); (.+?); (Columnar|Tabular); (.+)\]", l)
                if m:
                    nx = CUR + ".acc-next"; await press(CUR + ".acc-rb-wizard"); await source(m[1]); at_form[0] = m[1]
                    for f in m[2].split(", "): o = pg.locator(CUR + f".acc-qfield[aria-label='Choose {f}']"); await (o.tap() if phone else o.dblclick())
                    await press(nx); await press(CUR + f".acc-card .acc-option >> text={m[3]}"); await press(nx); await pg.fill(CUR + ".acc-card input", m[4]); await press(nx); continue
                if l in ("[Go to Form View]", "[Go to Layout View]"): await press(CUR + ".acc-rb-layout"); continue
                m = re.match(r"\[Search for (.+)\]", l)
                if m: await pg.fill(CUR + ".acc-search", m[1]); ok(await pg.locator(CUR + "td.is-found").count() == 1, "Search marks the value: " + l); continue
                m = re.match(r"Form title: (.+)", l)
                if m: await pg.fill(CUR + ".acc-ltitle", m[1]); continue
                m = re.match(r"\[Delete box (\w+)\]", l)
                if m: await press(CUR + f".acc-lval[aria-label='Box of {m[1]}']"); await press(CUR + ".acc-fb-gone"); continue
                m = re.match(r"\[Move box (\w+) to (\d+)\]", l)
                if m:   # a phone has the buttons, a computer drags
                    v = CUR + f".acc-lval[aria-label='Box of {m[1]}']"; order = await pg.evaluate("c=>[...document.querySelectorAll(c+' .acc-lval')].map(x=>x.getAttribute('aria-label').slice(7))", CUR.strip()); a, z = order.index(m[1]), int(m[2]) - 1
                    if phone:
                        await press(v)
                        for _ in range(abs(a - z)): await press(CUR + (".acc-fb-up" if z < a else ".acc-fb-down"))
                    else:
                        await pg.locator(v).scroll_into_view_if_needed(); b1, b2 = await pg.locator(v).bounding_box(), await pg.locator(CUR + f".acc-litem >> nth={z}").bounding_box()
                        await pg.mouse.move(b1["x"] + 12, b1["y"] + 15); await pg.mouse.down(); await pg.mouse.move(b2["x"] + 200, b2["y"] + b2["height"] / 2, steps=5); await pg.mouse.move(b2["x"] + 200, b2["y"] + (4 if z < a else b2["height"] - 4), steps=3); await pg.mouse.up()
                    ok((await pg.evaluate("c=>[...document.querySelectorAll(c+' .acc-lval')].map(x=>x.getAttribute('aria-label').slice(7))", CUR.strip()))[z] == m[1], "the box is in its new place: " + l); continue
                m = re.match(r"Box (\w+): (.+)", l)
                if m:
                    for x in re.split(r", (?=(?:Label|Width) = )", m[2]):
                        a, v = x.split(" = ", 1)
                        if a == "Label": await pg.fill(CUR + f".acc-llabel[aria-label='Label of {m[1]}']", v); continue
                        await press(CUR + f".acc-lval[aria-label='Box of {m[1]}']")
                        while await pg.locator(CUR + ".wd-status >> text=wide enough").count() == 0: await press(CUR + ".acc-fb-more")
                    continue
                if l == "[Create a query in Design View]": await press(CUR + ".acc-rb-qcreate"); continue
                m = re.match(r"\[Add table (.+)\]", l)
                if m:
                    if not await pg.locator(CUR + ".acc-card:visible").count(): await press(CUR + ".acc-rb-addt")   # the second table
                    await press(CUR + f".acc-card .acc-option >> text=/^{m[1]}$/"); await press(CUR + ".acc-ok"); continue
                if l == "[Open Relationships]": await press(CUR + ".acc-rb-relate"); continue
                m = re.match(r"\[Link (\S+) to (\S+?)(, Enforce Referential Integrity)?\]", l)
                if m:   # a computer drags one key onto the other, a phone taps them both
                    one, two = (CUR + f".acc-relbox [data-of='{x}']" for x in (m[1], m[2]))
                    if phone: await pg.tap(one); await pg.tap(two)
                    else:
                        await pg.locator(one).scroll_into_view_if_needed(); b1, b2 = await pg.locator(one).bounding_box(), await pg.locator(two).bounding_box()
                        await pg.mouse.move(b1["x"] + 40, b1["y"] + 12); await pg.mouse.down(); await pg.mouse.move(b2["x"] + 30, b2["y"] + 14, steps=6); await pg.mouse.up()
                    ok(("one-to-many" in (await pg.inner_text(CUR + ".acc-relkind")).lower()) or COURSE == "access-advanced" and "one-to-one" in (await pg.inner_text(CUR + ".acc-relkind")).lower(), "the box knows the type: " + l)
                    if m[3]: await pg.check(CUR + ".acc-rel-e")
                    await press(CUR + ".acc-ok"); ok(await pg.locator(CUR + ".acc-lines .acc-line").count() == 1 + st["solution"][:st["solution"].index(l)].__str__().count("[Link "), "there is a line: " + l); continue
                if l.startswith("[Edit the link"): await press(CUR + ".acc-rb-reledit"); await pg.check(CUR + ".acc-rel-e"); await press(CUR + ".acc-ok"); ok(await pg.locator(CUR + ".acc-line.is-thick").count() == 1, "a thick line"); continue
                if l.startswith("[Delete the link"): await press(CUR + ".acc-rellink"); await press(CUR + ".acc-reldel"); await press(CUR + ".acc-yes"); ok(await pg.locator(CUR + ".acc-line").count() == 0, "the line is gone"); continue
                m = re.match(r"\[Add field (\w+)\]", l)
                if m: o = pg.locator(CUR + ".acc-qfield", has_text=re.compile(f"^{m[1]}$")); await (o.tap() if phone else o.dblclick()); continue
                m = re.match(r"\[Delete column (\w+)\]", l)
                if m: await press(CUR + f"[data-q='00'] >> nth=0" if await column(m[1]) == 0 else CUR + f"[data-q='0{await column(m[1])}']"); await press(CUR + ".acc-rb-delcol"); continue
                m = re.match(r"\[Move column (\w+) to (\d+)\]", l)
                if m:
                    while await column(m[1]) > int(m[2]) - 1: await press(CUR + f".acc-qmove[aria-label='Move {m[1]} to the left']")
                    continue
                m = re.match(r"Column (\w+): (.+)", l)
                if m:
                    k = await column(m[1])
                    for x in re.split(r", (?=(?:Sort|Show|Criteria|or) = )", m[2]):
                        a, v = x.split(" = ", 1); c = CUR + f"[data-q='{dict(Sort='s', Show='o', Criteria='0', **{'or': '1'})[a]}{k}']"
                        if a == "Sort": await pg.select_option(c, label=v)
                        elif a == "Show": await pg.set_checked(c, v == "Yes")
                        else: await press(c); await pg.keyboard.press("Control+a"); await pg.keyboard.press("Delete"); await pg.keyboard.type("" if v == "(empty)" else v); await pg.keyboard.press("Enter")
                    continue
                if l == "[Run]": await press(CUR + ".acc-rb-run"); continue
                m = re.match(r"\[Close (.+)\]", l)
                if m:
                    await press(CUR + ".acc-tab.is-on .acc-tabclose")
                    if await pg.locator(CUR + ".acc-card .acc-no").count(): await press(CUR + ".acc-no")   # a new form that is not kept
                    continue
                m = re.match(r"\[Save (.+?)(?: as (.+))?\]", l)
                if m and await pg.locator(CUR + ".acc-qgrid," + CUR + ".acc-lay," + CUR + ".acc-one," + CUR + ".acc-rep," + CUR + ".acc-pages").count():
                    if phone: await pg.tap(CUR + ".acc-rb-save")
                    else: await pg.keyboard.press("Control+s")
                    if m[2]: await pg.fill(CUR + ".acc-card input", m[2]); await press(CUR + ".acc-ok")
                    continue
                m = re.match(r"\[Sort (\w+): (.+)\]", l)
                if m:   # the ribbon on a computer, the arrow beside the name on a phone
                    if phone: await menu(m[1], "Sort " + m[2])
                    else: await press(head(m[1])); await press(CUR + (".acc-rb-asc" if m[2] in ("A to Z", "Smallest to Largest", "Oldest to Newest") else ".acc-rb-desc"))
                    continue
                m = re.match(r"\[Filter (\w+): (.+)\]", l)
                if m:
                    if phone: await press(CUR + f".acc-colbtn[aria-label*=' {m[1]}']")
                    else: await press(head(m[1])); await press(CUR + ".acc-rb-filter")
                    await pg.uncheck(CUR + ".acc-ticks input >> nth=0")
                    for v in m[2].split("; "): await press(CUR + f".acc-ticks .acc-option >> text=/^{re.escape(v)}$/")
                    await press(CUR + ".acc-ok"); continue
                m = re.match(r"\[Selection (\w+): (Equals|Does Not Equal) (.+)\]", l)
                if m:
                    await press(await pg.evaluate("([c,n,v])=>{const f=[...document.querySelectorAll(c+' .acc-grid thead th')].slice(1).findIndex(x=>x.textContent===n),r=[...document.querySelectorAll(c+' .acc-grid tbody tr')].findIndex(x=>x.querySelector(`[data-f='${f}']`).value===v);return `${c} .acc-grid tbody tr:nth-child(${r+1}) [data-f='${f}']`}", [CUR.strip(), m[1], m[3]]))
                    await press(CUR + ".acc-rb-pick"); await press(CUR + f".acc-card .acc-menuline >> text=/^{m[2]} \"?{re.escape(m[3])}\"?$/"); continue
                m = re.match(r"\[Find (.+) in (\w+?)(?:, (Any Part of Field))?\]", l)
                if m:
                    await press(head(m[2])); await press(CUR + ".acc-rb-find"); await pg.fill(CUR + ".acc-find input", m[1])
                    if m[3]: await pg.select_option(CUR + ".acc-find select >> nth=1", label=m[3])
                    await press(CUR + ".acc-findnext"); ok(await pg.locator(CUR + "td.is-found").count() == 1, "Find marks the value: " + l); await press(CUR + ".acc-find .acc-cancel"); continue
                if l in ("[Toggle Filter]", "[Clear All Filters]", "[Remove Sort]"): await press(CUR + {"T": ".acc-rb-toggle", "C": ".acc-rb-unfilter", "R": ".acc-rb-unsort"}[l[1]]); continue
                if l == "[Create a table in Design View]": await press(CUR + ".acc-rb-create"); continue
                m = re.match(r"\[Open (.+) in Design View\]", l)
                if m and (await pg.is_disabled(CUR + ".acc-rb-design") or await pg.locator(CUR + ".acc-obj.is-act").count() and (await pg.inner_text(CUR + ".acc-obj.is-act")).strip() != m[1]):    # nothing is open yet, or another table is: open the table first
                    if phone and await pg.locator(CUR + ".is-shut").count(): await pg.tap(CUR + ".acc-sidehead")
                    o = pg.locator(CUR + ".acc-obj", has_text=re.compile(f"^{re.escape(m[1])}$")); await (o.tap() if phone else o.dblclick())
                if l == "[Go to Datasheet View]" or re.match(r"\[Open .+ in Design View\]", l): await press(CUR + ".acc-rb-design"); continue
                m = re.match(r"New field: (.+)", l)
                if m: await design(await pg.locator(CUR + ".acc-design tbody tr").count(), m[1]); continue
                m = re.match(r"Field (.+?): (.+)", l)
                if m: await design(await row_of(m[1]), m[2]); continue
                m = re.match(r"Delete field (.+)", l)
                if m: await press(CUR + f".acc-design tbody tr:nth-child({await row_of(m[1])}) [data-d='n']"); await press(CUR + ".acc-rb-remove"); await press(CUR + ".acc-yes"); continue
                m = re.match(r"\[Primary Key: (.+)\]", l)
                if m: await press(CUR + f".acc-design tbody tr:nth-child({await row_of(m[1])}) [data-d='n']"); await press(CUR + ".acc-rb-key"); continue
                m = re.match(r"\[Save (?!the database)(.+?)(?: as (.+))?\]", l)
                if m and await pg.locator(CUR + ".acc-design").count():
                    if phone: await pg.tap(CUR + ".acc-rb-save")
                    else: await pg.keyboard.press("Control+s")
                    if m[2]: await pg.fill(CUR + ".acc-card input", m[2]); await press(CUR + ".acc-ok")
                    while await pg.locator(CUR + ".acc-card:visible").count(): await press(CUR + ".acc-no")   # no primary key for now, no test of the old records
                    continue
                m = re.match(r"\[Import (\S+) into (.+)\]", l)
                if m:
                    nx = CUR + ".acc-next"; await press(CUR + ".acc-rb-import"); await pg.check(CUR + ".acc-card input[type=radio] >> nth=1"); await pg.select_option(CUR + ".acc-card select >> nth=1", label=m[2]); await press(nx)
                    await pg.check(CUR + ".acc-card input[type=checkbox]"); await press(nx); await press(CUR + ".acc-ok"); continue
                m = re.match(r"\[Open (.+)\]", l)
                if m:
                    if phone and await pg.locator(CUR + ".is-shut").count(): await pg.tap(CUR + ".acc-sidehead")
                    o = pg.locator(CUR + ".acc-obj", has_text=re.compile(f"^{re.escape(m[1])}$")); await (o.tap() if phone else o.dblclick()); continue
                m = re.match(r"\[Go to record (\d+)", l)
                if m: await pg.fill(CUR + ".acc-recbox", m[1]); await pg.keyboard.press("Enter"); continue
                m = re.match(r"Record (\d+)(?: \(.+?\))?: (.+)", l)
                if m: await put(int(m[1]), m[2]); continue
                m = re.match(r"New record: (.+)", l)
                if m and await pg.locator(CUR + ".acc-one").count(): await press(CUR + ".acc-rec-new"); await put(int(await pg.input_value(CUR + ".acc-recbox")), m[1]); await press(CUR + ".acc-rec-prev"); continue
                if m:
                    await press(CUR + ".acc-rb-add"); await put(await pg.locator(CUR + ".acc-grid tbody tr").count(), m[1]); await (pg.tap if phone else pg.click)(await cell(1, await pg.inner_text(CUR + ".acc-grid thead th:nth-child(3)"))); continue
                m = re.match(r"Delete record (\d+)", l)
                if m:
                    if phone: await pg.tap(CUR + f".acc-grid tbody tr:nth-child({m[1]}) [data-f='1']"); await pg.tap(CUR + ".acc-rb-del"); await pg.tap(CUR + ".acc-yes")
                    else: await pg.click(CUR + f".acc-grid tbody tr:nth-child({m[1]}) .acc-pick"); await pg.keyboard.press("Delete"); await pg.keyboard.press("Enter")
                    continue
                m = re.match(r"\[Save the database as (.+) in (.+)\]", l)
                if m: await press(CUR + ".acc-rb-saveas"); await pg.fill(CUR + ".acc-card input", m[1]); await pg.select_option(CUR + ".acc-card select", m[2]); await press(CUR + ".acc-ok"); continue
                m = re.match(r"\[Save (.+) as (.+)\]", l)
                if m:
                    if phone: await pg.tap(CUR + ".acc-rb-save")
                    else: await pg.keyboard.press("Control+s")
                    await pg.fill(CUR + ".acc-card input", m[2]); await press(CUR + ".acc-ok"); continue
                raise SystemExit("cannot do this by hand: " + l)
        async def look(theme):   # every screen, four widths
            for w in (390, 768, 1024, 1280):
                for les in PAGES:
                    pg = await page(w, theme, les, 0); steps = await pg.locator(".pc-step").count()
                    for k in range(max(1, steps)):
                        if steps: await pg.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))", k); await pg.wait_for_timeout(50)
                        over = await pg.evaluate("()=>{const e=document.documentElement;let m=e.scrollWidth-e.clientWidth;document.querySelectorAll('.pc-step.is-current .pc-code,.pc-step.is-current .wd-ribbon,.pc-step.is-current .acc-app,.pc-step.is-current .acc-recbar,.pc-step.is-current .acc-sidelist,.pc-step.is-current .acc-props,.acc-find,.acc-recbar,.acc-qtop,.acc-fpanel,.acc-one,.acc-scroll.is-desk,.acc-scroll.is-rel').forEach(x=>{if(x.offsetWidth)m=Math.max(m,x.scrollWidth-x.clientWidth-1)});return m}")
                        ok(over <= 1, f"too wide: {les} step {k + 1} at {w} {theme}", over)
                        cut = await pg.evaluate("()=>[...document.querySelectorAll('.acc-grid input.acc-cell:not([data-d=d]),.acc-grid thead th,.acc-qgrid th,.acc-qtext,.acc-qfield,.acc-llabel,.acc-ltitle')].filter(c=>c.offsetWidth&&c.scrollWidth>c.clientWidth+1).map(c=>c.value||c.textContent)")
                        ok(not cut, f"cut-off words: {les} step {k + 1} at {w}", cut)
                        if SHOTS and ((w, theme) in ((390, "light"), (1280, "dark"), (768, "light"))) and steps: await pg.screenshot(path=SHOTS / f"{les}-{k + 1}-{w}-{theme}.png", full_page=True)
                    if SHOTS and not steps and w in (390, 1280): await pg.screenshot(path=SHOTS / f"{les}-{w}-{theme}.png", full_page=True)
                    imgs = await pg.evaluate("async()=>{const l=[...document.querySelectorAll('.pc-step img,.pc-notes img,.pc-section img')];l.forEach(i=>i.loading='eager');await Promise.all(l.map(i=>i.decode().catch(()=>0)));return l.filter(i=>!i.naturalWidth).map(i=>i.src)}"); ok(not imgs, f"pictures: {les}", imgs)
                    ok(not pg.errs, f"script errors: {les} at {w}", pg.errs)
                    await pg.context.close()
        for w in (1280, 390) if PART != "look" else ():
            for les in LESSONS:
                for i, st in enumerate(les["steps"]):
                    if st["type"] != "code": continue
                    tid = f"{les['id']}-{i + 1} at {w}"
                    if COURSE != "access-course": print(tid, flush=True)
                    pg = await page(w, "light", les["id"], i)
                    ok(not await submit(pg), tid + ": the start fails")
                    pg.set_default_timeout(8000)
                    try: await by_hand(pg, st, w < 768)
                    except Exception as e:   # say which step it was, take a picture and go on with the next task
                        ok(False, tid + ": cannot do " + pg.now, " ".join(str(e).split())[:900] + " | " + await pg.locator(CUR + ".wd-status").inner_text()); await pg.screenshot(path=f"/tmp/stuck-{tid.replace(' ', '')}.png"); await pg.context.close(); continue
                    ok(await submit(pg), tid + ": passes by hand", " ; ".join(await pg.locator(CUR + ".pc-check-msg").all_inner_texts()))
                    if SHOTS and st.get("project"): await pg.screenshot(path=SHOTS / f"project-{w}.png", full_page=True)
                    ok(await pg.evaluate(f"!!JSON.parse(localStorage.getItem('{KEY}')).code['{les['id']}-{i + 1}']"), tid + ": the work is kept")
                    await pg.reload(); await pg.wait_for_timeout(250); await pg.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))", i); ok(await submit(pg), tid + ": saved work passes after a reload")
                    ok(not pg.errs, tid + ": script errors", pg.errs)
                    pg2 = await page(w, "light", les["id"], i)   # the help ladder: full solution, copy it, undo the copy, copy again, Submit
                    await submit(pg2); await pg2.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR + "[data-help=next]"); await pg2.click(CUR + "[data-help=copy]"); await pg2.click(CUR + "[data-help=undo]")
                    ok(not await submit(pg2), tid + ": Undo copy")
                    await pg2.click(CUR + "[data-help=copy]"); ok(await submit(pg2), tid + ": the copied solution passes"); ok(not pg2.errs, tid + ": ladder errors", pg2.errs)
                    await pg.context.close(); await pg2.context.close()
        # Reset, Undo reset, a wrong value with Submit, full screen with Esc
        if COURSE != "access-course" or PART:
            for theme in ("light", "dark") if PART != "hand" else (): await look(theme)
            print(n - bad, "of", n, "passed"); await b.close(); return
        les = json.loads((C / "section-1.json").read_text(encoding="utf-8"))["lessons"][0]; i = next(k for k, s in enumerate(les["steps"]) if s["type"] == "code")
        pg = await page(1280, "light", les["id"], i); one = CUR + ".acc-grid tbody tr:nth-child(1) [data-f='1']"; was = await pg.input_value(one)
        await pg.click(one); await pg.keyboard.press("End"); await pg.keyboard.type("zz"); await pg.keyboard.press("ArrowDown")
        await pg.click(CUR + ".pc-reset-row button >> nth=1"); ok(await pg.input_value(one) == was, "Reset database"); await pg.click(CUR + ".pc-reset-row button >> nth=0"); ok(await pg.input_value(one) == was + "zz", "Undo reset")
        age = CUR + ".acc-grid tbody tr:nth-child(1) [data-f='3']"; await pg.click(age); await pg.keyboard.type("x"); await pg.click(CUR + ".pc-submit"); await pg.wait_for_timeout(100); ok("numbers" in await pg.inner_text(CUR + ".wd-status") and await pg.locator(CUR + ".pc-result:visible").count() == 0, "Submit stops at a value of the wrong type")
        await pg.keyboard.press("Escape"); await pg.click(CUR + ".hc-fullbtn"); await pg.wait_for_timeout(200)
        if SHOTS: await pg.screenshot(path=SHOTS / "full.png")
        await pg.click(age); await pg.keyboard.type("8"); await pg.keyboard.press("Escape"); ok(await pg.locator(".acc-full").count() == 1 and await pg.input_value(age) != "8", "Esc in full screen undoes the field and stays"); r = await pg.locator(CUR + ".pc-submit").bounding_box(); ok(r["y"] + r["height"] <= 900, "full screen: Submit is on the screen", r); await pg.context.close()
        for theme in ("light", "dark"): await look(theme)
        print(n - bad, "of", n, "passed"); await b.close()
asyncio.run(main())
raise SystemExit(1 if bad else 0)
