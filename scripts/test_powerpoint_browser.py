"""PowerPoint Basic: does every task of the built sections by hand in Chrome (mouse and keyboard at 1280, taps at 390), tests the help ladder, saved work, Reset and
full screen, and opens every screen at four widths in light and dark. Build the site first. Run: python3 scripts/test_powerpoint_browser.py [folder for pictures] [section numbers]
For PowerPoint for IGCSE ICT: PPT_COURSE=powerpoint-igcse python3 scripts/test_powerpoint_browser.py ..."""
import asyncio, functools, http.server, json, os, re, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
COURSE = os.environ.get("PPT_COURSE", "powerpoint-course")
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B, KEY, CUR = f"http://127.0.0.1:{srv.server_port}/", "computelounge-powerpointcourse2-v1" if COURSE == "powerpoint-igcse" else "computelounge-powerpointcourse-v1", ".pc-step.is-current "
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
course = json.loads((ROOT / f"content/{COURSE}/course.json").read_text(encoding="utf-8"))
ONLY = [int(x) for x in sys.argv[2:]]   # section numbers, to test only these
LESSONS = [les for s in course["sections"] if s.get("file") and (not ONLY or s["number"] in ONLY) for les in json.loads((ROOT / "content" / COURSE / s["file"]).read_text(encoding="utf-8"))["lessons"]]
PAGES = [les["id"] for les in LESSONS] + [f"section-{s['number']}-notes" for s in course["sections"] if s.get("notes") and (not ONLY or s["number"] in ONLY)] + ["index"]
PHONE = "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36"
bad = n = 0
def ok(good, label, extra=""):
    global bad, n
    n += 1
    if not good:
        bad += 1
        print("FAIL", label, extra)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def page(w, theme, les, step, h=900):
            ph = w < 768
            c = await b.new_context(viewport={"width": w, "height": h}, has_touch=ph, is_mobile=ph, user_agent=PHONE if ph else None)
            pr = json.dumps({"done": {}, "reached": {les: step}, "code": {}, "last": "", "help": {}})
            await c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;localStorage.setItem('{KEY}',{json.dumps(pr)})}}}}catch(e){{}}")
            pg = await c.new_page()
            pg.errs = []
            pg.on("pageerror", lambda e: pg.errs.append(str(e)))
            await pg.goto(f"{B}{COURSE}/{les}.html")
            await pg.wait_for_timeout(300)
            return pg
        async def submit(pg):
            await pg.click(CUR + ".pc-submit")
            await pg.wait_for_timeout(200)
            return await pg.locator(CUR + ".pc-result.is-pass").count() == 1
        async def select(pg, line, words, start):   # selects words (or a line, or puts the cursor at its start) in the box that has the focus
            await pg.evaluate("""([line, words, start]) => { const page = document.activeElement.closest('.wd-page'), ps = Array.from(page.children), p = line === null ? ps.find(x => x.textContent.includes(words)) : ps[line];
              const w = document.createTreeWalker(p, 4), at = n => { let t, last = p, k = n; w.currentNode = p; while ((t = w.nextNode())) { last = t; if (k <= t.data.length) return [t, k]; k -= t.data.length; } return [last, last.length || 0]; };
              const a = words ? p.textContent.indexOf(words) : 0, z = start ? 0 : a + (words || p.textContent).length; getSelection().setBaseAndExtent(...at(a), ...at(z)); }""", [line, words, start])
            await pg.wait_for_timeout(30)
        async def by_hand(pg, st, phone):   # does what the solution says with clicks and keys
            want, extra, levels = [], [], {}   # levels: for each slide, 0 for a main point and 1 for a sub-bullet
            for l in st["solution"]:
                if l.startswith("Slide "): want.append({})
                elif l.startswith("["): extra.append(l)
                elif l == "Right box:": want[-1]["body2"] = []
                elif l.startswith("- ") or l.startswith("-- "):
                    want[-1].setdefault("body2" if "body2" in want[-1] else "body", []).append(l.split(" ", 1)[1]); levels.setdefault(len(want) - 1, []).append(l.index(" ") - 1)
                elif l.startswith("Text: "): want[-1]["body"] = [l[6:]]
                else: k, v = l.split(": ", 1); want[-1][k.lower()] = [v]
            plain = lambda v: [x["t"] if isinstance(x, dict) else x for x in (v if isinstance(v, list) else [v])]
            have = [{k: plain(v) for k, v in s.items() if k in ("title", "subtitle", "body", "body2", "layout")} for s in st["deck"]["slides"]]
            locks = [s.get("lock", []) for s in st["deck"]["slides"]]
            press = pg.tap if phone else pg.click
            thumb, tools = (lambda i: CUR + f".ppt-thumb >> nth={i}"), st["deck"].get("tools", ["new", "show"])
            title = lambda x: (x.get("title") or [""])[0]
            for l in [x for x in extra if x.startswith("[Slides from Outline")]:   # PowerPoint for IGCSE ICT: the import. First the wrong slides go
                extra.remove(l); m = re.match(r"\[Slides from Outline: (.+), after slide (\d+)\]$", l)
                if st["deck"].get("history"): await press(CUR + ".ppt-rb-undo"); have, locks = have[:len(st["deck"]["history"][-1])], locks[:len(st["deck"]["history"][-1])]
                if await pg.get_attribute(thumb(int(m[2]) - 1), "aria-current") is None: await press(thumb(int(m[2]) - 1))
                await press(CUR + ".ppt-rb-newas"); await press(CUR + ".ppt-fromoutline"); await press(CUR + f".ppt-file-pick[data-file='{m[1]}']"); await press(CUR + ".ppt-file-ok"); await pg.wait_for_timeout(50)
                new = await pg.evaluate("f => PowerPointMore.slidesOf(f)", next(f for f in st["deck"]["files"] if f["name"] == m[1]))
                have[int(m[2]):int(m[2])] = [{k: plain(v) for k, v in s.items()} for s in new]; locks[int(m[2]):int(m[2])] = [[] for _ in new]
            if st["deck"].get("history") and any(x.startswith("[Hide slide") for x in extra):   # Section 5 of PowerPoint for IGCSE ICT: Undo brings a slide back
                await press(CUR + ".ppt-rb-undo"); have = [{k: plain(v) for k, v in s.items() if k in ("title", "subtitle", "body", "body2", "layout")} for s in st["deck"]["history"][-1]]; locks = [[] for _ in have]
            async def menu(i, word, cls):   # the right-click menu, or the button on a phone
                if phone: await press(thumb(i)); await press(CUR + cls)
                else: await pg.click(thumb(i), button="right"); await pg.click(CUR + f".ppt-menu >> text={word}")
            for i in range(len(have) - 1, -1, -1):   # delete a slide that is there too often
                if len(have) > len(want) and sum(title(h) == title(have[i]) for h in have) > sum(title(w) == title(have[i]) for w in want): await menu(i, "Delete Slide", ".ppt-rb-del"); have.pop(i); locks.pop(i)
            if len(have) < len(want) and tools != "all" and "new" not in tools:   # duplicate the slide before the new one
                i = next(i for i, w in enumerate(want) if title(w) not in [title(h) for h in have]); await menu(i - 1, "Duplicate Slide", ".ppt-rb-copy"); have.insert(i, dict(have[i - 1])); locks.insert(i, [])
            if len(have) == len(want):
                for i, w in enumerate(want):   # move: drag in Slide Sorter or Normal view, or the Move up button
                    j = next((j for j in range(i, len(have)) if title(have[j]) == title(w)), i)
                    if j == i: continue
                    if phone:
                        await press(thumb(j))
                        for _ in range(j - i): await press(CUR + ".ppt-rb-up")
                    else:
                        if "sorter" in tools or tools == "all": await press(CUR + ".ppt-rb-sorter")
                        await pg.locator(thumb(i)).scroll_into_view_if_needed(); await pg.locator(thumb(j)).scroll_into_view_if_needed()
                        a, z = await pg.locator(thumb(j)).bounding_box(), await pg.locator(thumb(i)).bounding_box()
                        await pg.mouse.move(a["x"] + 60, a["y"] + 40); await pg.mouse.down(); await pg.mouse.move(z["x"] + 12, z["y"] + 12, steps=6); await pg.mouse.up(); await pg.wait_for_timeout(30)
                        if "sorter" in tools or tools == "all": await press(CUR + ".ppt-rb-normal")
                    have.insert(i, have.pop(j)); locks.insert(i, locks.pop(j))
            while len(have) < len(want):   # a new slide goes in front of the first starting slide that is later in the solution
                at = next((i for i in range(1, len(want)) if i >= len(have) or have[i]["title"] != want[i]["title"] and any(have[i]["title"] == w["title"] for w in want[i + 1:])), len(have))
                await press(CUR + f".ppt-thumb >> nth={at - 1}")
                await press(CUR + ".ppt-rb-new")
                have.insert(at, {"title": [""], "body": [], "layout": ["content"]}); locks.insert(at, [])
            # Section 7: tables
            td = lambda r, c: CUR + f".ppt-slide.is-live .ppt-tr:nth-child({r}) .ppt-td:nth-child({c})"
            tt = CUR + ".ppt-tabletab "
            async def cell(r, c):   # the cursor goes into a cell
                if phone:
                    if not await pg.locator(CUR + ".ppt-tcell").count(): await pg.locator(CUR + ".ppt-slide.is-live .ppt-table").tap(force=True)
                    wide = await pg.locator(CUR + ".ppt-slide.is-live .ppt-tr:first-child .ppt-td").count(); await press(CUR + f".ppt-tcell >> nth={(r - 1) * wide + c - 1}"); return
                await pg.locator(td(r, c)).evaluate("e => e.scrollIntoView({block: 'center', behavior: 'instant'})"); q = await pg.locator(td(r, c)).bounding_box(); await pg.mouse.click(q["x"] + q["width"] / 2, q["y"] + q["height"] / 2)
            async def put_in(words):
                await pg.keyboard.press("Control+a"); await (pg.keyboard.type(words) if words else pg.keyboard.press("Delete"))
            pick7 = lambda t: press(CUR + f".ppt-textbox .wd-opt >> text=/^{re.escape(t)}$/")
            async def table_line(l):   # True when it was a line about tables
                m = re.match(r"\[Insert Table on slide (\d+): (\d) columns?, (\d) rows?\]$", l)
                if m:
                    i = int(m[1]) - 1
                    if await pg.get_attribute(thumb(i), "aria-current") is None: await press(thumb(i))
                    if [x for x in have[i].get("body", []) if x] and "body" not in want[i]: await press(CUR + ".ppt-slide.is-live .ppt-box-body"); await pg.keyboard.press("Control+a"); await pg.keyboard.press("Delete")
                    await press(CUR + ".ppt-rb-table")
                    if phone: await pg.fill(CUR + ".ppt-textbox input >> nth=0", m[2]); await pg.fill(CUR + ".ppt-textbox input >> nth=1", m[3]); await press(CUR + ".ppt-table-ok")
                    else: await pg.click(CUR + f".wd-tsq >> nth={(int(m[3]) - 1) * 5 + int(m[2]) - 1}")
                    return True
                m = re.match(r"\[Delete Table \d+ from slide \d+\]$", l)
                if m: await cell(1, 1); await press(tt + ".ppt-pb-tdel"); await pick7("Delete Table"); return True
                m = re.match(r"\[Fill in Table \d+, slide \d+: (.+)\]$", l)
                if m:   # Tab from cell to cell
                    await cell(1, 1); await pg.keyboard.press("Control+a"); all7 = [x.strip() for r in m[1].split(" / ") for x in r.split("|")]
                    for k, x in enumerate(all7):
                        if k: await (press(CUR + ".ppt-panel-tab") if phone else pg.keyboard.press("Tab"))
                        await put_in(x)
                    return True
                m = re.match(r"\[Type in Table \d+, row (\d), column (\d), slide \d+: (.+)\]$", l)
                if m: await cell(int(m[1]), int(m[2])); await put_in(m[3]); return True
                m = re.match(r"\[Change Table \d+, slide \d+: (.+)\]$", l)
                if not m: return False
                for w in m[1].split(", "):
                    n = int(re.search(r"\d+|$", w)[0] or 0)
                    if re.match("(Insert|Delete) (Above |Below )?row", w):
                        await cell(n, 1)
                        if w.startswith("Delete"): await press(tt + ".ppt-pb-tdel"); await pick7("Delete Rows")
                        else: await press(tt + (".ppt-pb-tabove" if "Above" in w else ".ppt-pb-tbelow"))
                    elif w.startswith("Delete column"): await cell(1, n); await press(tt + ".ppt-pb-tdel"); await pick7("Delete Columns")
                    elif w.startswith("Align column"): await cell(2, n); await press(tt + {"Left": ".ppt-pb-tl", "Center": ".ppt-pb-tc", "Right": ".ppt-pb-tr"}[w.split()[-1]])
                    elif w == "Header Row on": await press(tt + ".ppt-pb-thead")
                    elif w.startswith("Text"): await press(tt + ".ppt-pb-tsize"); await pick7(str(n))
                    elif w.startswith("Style"): await press(tt + ".ppt-pb-tstyle"); await pick7(w[6:])
                    else: raise SystemExit("no hands for: " + w)
                return True
            # Charts: the grid under the slide
            t4 = CUR + ".ppt-charttab "
            async def grid4(i):   # chart 1 of slide i is selected and its grid is open
                if await pg.get_attribute(thumb(i), "aria-current") is None: await press(thumb(i))
                if not await pg.locator(CUR + ".ppt-frame.is-chart").count(): await (pg.locator(CUR + ".ppt-slide.is-live .ppt-chart").tap(force=True) if phone else pg.click(CUR + ".ppt-slide.is-live .ppt-chart"))
            async def open4(i):
                await grid4(i)
                if not await pg.is_visible(CUR + ".ppt-sheet"): await press(t4 + ".ppt-pb-cdata")
            pasted = []
            box4 = lambda r, c: press(CUR + f".ppt-dcell >> nth={(r - 1) * 4 + c - 1}")
            async def cut4(what, k): await box4(*((k, 1) if what == "row" else (1, k))); await press(CUR + (".ppt-delrow" if what == "row" else ".ppt-delcol"))
            async def chart_line(l):   # True when it was a line about charts
                m = re.match(r"\[Insert (Column|Pie|Clustered Column|Stacked Column|Clustered Bar|Stacked Bar) Chart on slide (\d+)\]$", l)   # the longer names: PowerPoint for IGCSE ICT, Section 4
                if m:
                    if await pg.get_attribute(thumb(int(m[2]) - 1), "aria-current") is None: await press(thumb(int(m[2]) - 1))
                    await press(CUR + ".ppt-rb-chart"); await press(CUR + f"[data-pick={ {'Clustered Column': 'column', 'Stacked Column': 'stack', 'Clustered Bar': 'bar', 'Stacked Bar': 'sbar'}.get(m[1], m[1].lower())}]"); return True
                m = re.match(r"\[Data file (.+\.csv): copy columns ([A-H, and]+)(?:, rows ([\d, and]+))?\]$", l)
                if m:   # the grid is open: select, Copy, Paste. The next line, Fill in, then only takes away what is left of the sample
                    f = next(f for f in st["deck"]["sheets"] if f["name"] == m[1]); await press(CUR + ".ppt-df-open")
                    if len(st["deck"]["sheets"]) > 1: await press(CUR + f".ppt-df-name[data-file='{m[1]}']")
                    for c in re.findall(r"\b[A-H]\b", m[2]): await press(CUR + f"[data-col='{'ABCDEFGH'.index(c)}']")
                    for r in range(len(f["rows"])):
                        if m[3] and str(r + 1) not in re.findall(r"\d+", m[3]): await press(CUR + f"[data-row='{r}']")
                    await press(CUR + ".ppt-df-copy"); await press(CUR + ".ppt-df-paste"); await press(CUR + ".ppt-df-open"); pasted.append(l); return True
                m = re.match(r"\[Fill in Chart 1, slide (\d+): (.+)\]$", l)
                if m:   # type over the sample, a click for each cell, then delete what is left
                    await open4(int(m[1]) - 1); rows = [[x.strip().replace("(empty)", "") for x in r.split("|")] for r in m[2].split(" / ")]
                    for r, row in enumerate(rows if not pasted else [], 1):
                        for c, x in enumerate(row, 1):
                            if x: await box4(r, c); await pg.keyboard.type(x)
                    for r in range(5, len(rows), -1): await cut4("row", r)
                    for c in range(4, len(rows[0]), -1):
                        if await pg.locator(CUR + f".ppt-dcell >> nth={c - 1}").is_visible(): await cut4("column", c)   # a new pie has only two columns
                    return True
                m = re.match(r"\[Type in Chart 1, row (\d), column (\d), slide (\d+): (.+)\]$", l)
                if m: await open4(int(m[3]) - 1); await box4(int(m[1]), int(m[2])); await pg.keyboard.type(m[4]); return True
                m = re.match(r"\[Alt text Chart 1, slide (\d+): (.+)\]$", l)
                if m: await grid4(int(m[1]) - 1); await press(t4 + ".ppt-pb-alt"); await pg.fill(CUR + ".wd-altfield textarea", m[2]); await press(CUR + ".ppt-alt-ok"); return True
                m = re.match(r"\[Change Chart 1, slide (\d+): (.+)\]$", l)
                if not m: return False
                await grid4(int(m[1]) - 1)
                for w in m[2].split(", "):
                    if w.startswith("Delete"): await open4(int(m[1]) - 1); await cut4(w.split()[1], int(w[-1]) if w[-1].isdigit() else "ABCD".index(w[-1]) + 1)
                    elif w.startswith("Type"): await press(t4 + ".ppt-pb-ctype"); await pick7(w[5:])
                    elif " axis title " in w: await press(t4 + ".ppt-pb-ctitles"); await pg.fill(CUR + f"[data-ax={'vt' if w.startswith('Value') else 'ct'}]", w.split(" axis title ")[1]); await press(CUR + ".ppt-axis-ok")
                    elif w.startswith("Scale"):
                        await press(t4 + ".ppt-pb-cscale")
                        for k, v in zip(("mn", "mx", "mu"), re.findall(r"[\d.]+", w)): await pg.fill(CUR + f"[data-ax={k}]", v)
                        await press(CUR + ".ppt-axis-ok")
                    elif w.startswith("Title"): await press(t4 + ".ppt-pb-ctitle"); await pg.fill(CUR + ".ppt-titlefield input", w[6:]); await press(CUR + ".ppt-title-ok")
                    elif re.search(r" cm (from|wide|high)", w):   # the Format pane
                        if not await pg.is_visible(CUR + ".ppt-fpane"): await press(t4 + ".ppt-pb-exact")
                        k = {"wide": "w", "high": "h", "left": "x", "top": "y"}[w.split()[-1]]
                        await pg.fill(CUR + f"[data-cm={k}]", w.split()[0]); await pg.keyboard.press("Enter")
                    elif "clabels" in tools and w.startswith("Data Labels"):   # Section 4 of PowerPoint for IGCSE ICT: ticks, then the place
                        await press(t4 + ".ppt-pb-clabels")
                        for k, t in (("n", "Category Name"), ("v", "Value"), ("p", "Percentage")):
                            q = CUR + f"[data-says={k}]"
                            if await pg.locator(q).count() and await pg.is_checked(q) != (t in w): await press(q)
                        await press(CUR + ".ppt-axis-ok")
                    elif w.startswith("Labels "): await press(t4 + ".ppt-pb-clabels"); await pg.select_option(CUR + "[data-place]", label=w[7:]); await press(CUR + ".ppt-axis-ok")
                    elif "clegend" in tools and w.startswith("Legend "): await press(t4 + ".ppt-pb-clegend"); await press(CUR + f"[data-legend={ {'off': 'none', 'Bottom': 'b', 'Right': 'r', 'Top': 't'}[w[7:]]}]")
                    elif w.startswith("Pull out"):
                        m2 = re.match(r"Pull out (.+) by (\d+)%", w); await press(t4 + ".ppt-pb-cpull")
                        await pg.select_option(CUR + "[data-sector]", **({"value": "-1"} if m2[1] == "all sectors" else {"label": m2[1]})); await pg.fill(CUR + "[data-by]", m2[2]); await press(CUR + ".ppt-axis-ok")
                    elif w.startswith("Data Labels"): await press(t4 + ".ppt-pb-celems"); await pick7(w[12:])
                    else: raise SystemExit("no hands for: " + w)
                return True
            for l in [x for x in extra if x.startswith("[Delete Table")]: await table_line(l); extra.remove(l)   # its box comes back, and words go there
            for i, w in enumerate(want):
                lay = {"Two Content": "two", "Section Header": "section", "Title Only": "only", "Title and Content": "content", "Title Slide": "title"}.get(w.pop("layout", [""])[0])
                if lay and [lay] != have[i]["layout"]:
                    await press(thumb(i)); await press(CUR + ".ppt-rb-layout"); await press(CUR + f".ppt-gallery [data-lay={lay}]")
                    if "subtitle" in have[i]: have[i]["body"] = have[i].pop("subtitle")[0].split("\n")
                    elif lay == "title": have[i]["subtitle"] = have[i].pop("body", [])
                for box, lines in w.items():
                    if [x for x in have[i].get(box, []) if x] == lines: continue
                    if await pg.get_attribute(CUR + f".ppt-thumb >> nth={i}", "aria-current") is None: await press(CUR + f".ppt-thumb >> nth={i}")
                    await press(CUR + f".ppt-slide.is-live .ppt-box-{box}")
                    await pg.keyboard.press("Control+a")
                    for k, line in enumerate(lines):
                        if k: await pg.keyboard.press("Enter")
                        await pg.keyboard.type(line)
            for i, lv in levels.items():   # Section 3: Tab and Shift + Tab, or the buttons on a phone
                if "list" not in tools and "text" not in tools: break
                if await pg.get_attribute(CUR + f".ppt-thumb >> nth={i}", "aria-current") is None: await press(CUR + f".ppt-thumb >> nth={i}")
                for k, to in enumerate(lv):
                    now = lambda: pg.evaluate("([c,i,k])=>{const l=document.querySelectorAll(c+' .ppt-thumb')[i].querySelectorAll('.ppt-box-body .ppt-line')[k];return l.classList.contains('ppt-lv-1')?1:0}", [CUR.strip(), i, k])
                    if await now() == to: continue
                    await press(CUR + ".ppt-slide.is-live .ppt-box-body"); await select(pg, k, None, True)
                    if phone: await press(CUR + (".ppt-rb-in" if to else ".ppt-rb-out"))
                    else: await pg.keyboard.press("Tab" if to else "Shift+Tab")
                    await pg.wait_for_timeout(30)
            pick = lambda k: press(CUR + f".ppt-gallery [data-pick='{k}']")
            async def go(i):
                if await pg.get_attribute(CUR + f".ppt-thumb >> nth={i}", "aria-current") is None: await press(CUR + f".ppt-thumb >> nth={i}")
            CM = lambda: pg.evaluate("c=>33.87/document.querySelector(c+' .ppt-slide.is-live').clientWidth", CUR.strip())
            async def shape_of(sel):   # x, y, w, h of something on the slide, in cm
                return await pg.evaluate("([c,q])=>{const s=document.querySelector(c+' .ppt-slide.is-live'),b=s.getBoundingClientRect(),r=s.querySelector(q).getBoundingClientRect(),k=33.87/b.width;return [(r.left-b.left)*k,(r.top-b.top)*k,r.width*k,r.height*k]}", [CUR.strip(), sel])
            async def drag(sel, dx, dy):   # dx, dy in cm
                await pg.locator(CUR + ".ppt-slide.is-live").scroll_into_view_if_needed()
                r, k = await pg.locator(CUR + sel).bounding_box(), await CM()
                x, y = r["x"] + r["width"] / 2, r["y"] + r["height"] / 2
                await pg.mouse.move(x, y); await pg.mouse.down(); await pg.mouse.move(x + dx / k / 2, y + dy / k / 2, steps=3); await pg.mouse.move(x + dx / k, y + dy / k, steps=5); await pg.mouse.up(); await pg.wait_for_timeout(40)
            async def pick_pic(i, name):
                await go(i)
                if await pg.locator(CUR + f".ppt-frame[aria-label^='{name}']").count(): return   # it is selected already
                key = {"Sailing boat": "sailboat"}.get(name, name.lower())
                await press(CUR + f".ppt-slide.is-live .ppt-pic:has(img[src$='/{key}.svg'])")
            # Section 6: shapes. An object is found by its name, as in the Selection Pane
            KINDS = {"Text Box": "text", "Rectangle": "rect", "Rounded Rectangle": "round", "Oval": "oval", "Triangle": "tri", "Right Arrow": "right", "Down Arrow": "down", "Star": "star", "Speech Bubble": "bubble"}
            tab = CUR + ".ppt-pictab:not(.is-off) "
            async def pick_obj(names):   # one or more objects: click, then Shift + click. On a phone: the Selection Pane when it is there
                if phone and await pg.locator(CUR + ".ppt-rb-pane").count():
                    if not await pg.is_visible(CUR + ".ppt-pane"): await press(CUR + ".ppt-rb-pane")
                    for k, nm in enumerate(names):
                        row = CUR + f".ppt-pane-row:has(strong:text-is('{nm}'))"
                        if k == 0: await press(row + " .ppt-pane-name")
                        elif await pg.get_attribute(row + " .ppt-pane-name", "aria-pressed") != "true": await press(row + " .ppt-pane-add")
                    return
                if len(names) == 1 and await pg.locator(CUR + f".ppt-frame[aria-label^='{names[0]}, ']").count(): return
                await pg.click(CUR + ".ppt-slide.is-live", position={"x": 3, "y": 3}) if not phone else None
                for k, nm in enumerate(names):
                    el = pg.locator(CUR + f".ppt-slide.is-live .ppt-pic:is([aria-label^='{nm}:'], [aria-label^='{nm},'])") if nm.split(" ")[-1].isdigit() else pg.locator(CUR + f".ppt-slide.is-live .ppt-pic:has(img[src$='/{nm.lower()}.svg'])")
                    if phone: await el.tap(force=True)
                    else:
                        r = await el.bounding_box(); h6 = await el.evaluate("e => { const r = e.getBoundingClientRect(), t = (x, y) => { const q = document.elementsFromPoint(x, y).map(z => z.closest('.ppt-pic')).filter(Boolean)[0]; return q === e; }; for (const [a, b] of [[.5, .5], [.1, .1], [.9, .9], [.5, .1], [.5, .9], [.1, .9]]) if (t(r.left + r.width * a, r.top + r.height * b)) return [r.width * a, r.height * b]; return null; }")
                        await pg.keyboard.down("Shift") if k else None
                        await pg.mouse.click(r["x"] + h6[0], r["y"] + h6[1])
                        await pg.keyboard.up("Shift") if k else None
            choose6 = lambda t: press(CUR + f".ppt-textbox .wd-opt >> text=/^{re.escape(t)}$/")
            async def nudge(dx, dy):   # moves what is selected, in cm
                if phone:
                    for v, a, z in ((dx, "right", "left"), (dy, "down", "up")):
                        for _ in range(round(abs(v) * 2)): await press(tab + (f".ppt-pb-{a}" if v > 0 else f".ppt-pb-{z}"))
                elif abs(dx) + abs(dy) > 0.1:
                    r, k = await pg.locator(CUR + ".ppt-frame").bounding_box(), await CM(); x, y = r["x"] + r["width"] * 0.3, r["y"] + r["height"] * 0.3
                    await pg.mouse.move(x, y); await pg.mouse.down(); await pg.mouse.move(x + dx / k / 2, y + dy / k / 2, steps=3); await pg.mouse.move(x + dx / k, y + dy / k, steps=5); await pg.mouse.up(); await pg.wait_for_timeout(40)
            async def shape_line(l):   # True when it was a line about shapes
                m = re.match(r"\[Insert (.+?) on slide (\d+)(?:: (.+))?\]$", l)
                if m and m[1] in KINDS:
                    await go(int(m[2]) - 1)
                    if m[1] == "Text Box": await press(CUR + ".ppt-rb-textbox")
                    else: await press(CUR + ".ppt-rb-shape"); await press(CUR + f".ppt-gallery [data-pick={KINDS[m[1]]}]")
                    if m[3]:
                        if phone and m[1] != "Text Box": await press(CUR + ".ppt-panel .ppt-type")
                        await pg.keyboard.type(m[3])
                        if not phone: await pg.keyboard.press("Escape")
                    return True
                m = re.match(r"\[Delete (.+ \d+) from slide (\d+)\]$", l)
                if m:
                    await go(int(m[2]) - 1); await pick_obj([m[1]])
                    if phone: await press(tab + ".ppt-pb-del")
                    else: await pg.keyboard.press("Delete")
                    return True
                m = re.match(r"\[Words in (.+), slide (\d+): (.+)\]$", l)
                if m:
                    await go(int(m[2]) - 1); await pick_obj([m[1]])
                    if phone: await press(CUR + ".ppt-panel .ppt-type")
                    await pg.keyboard.type(m[3]); return True
                m = re.match(r"\[(Bring|Send) (.+) to the (?:front|back), slide (\d+)\]$", l)
                if m: await go(int(m[3]) - 1); await pick_obj([m[2]]); await press(tab + (".ppt-pb-front" if m[1] == "Bring" else ".ppt-pb-back")); return True
                m = re.match(r"\[(Align|Distribute|Group|Ungroup)( \w+)?, slide (\d+): (.+)\]$", l)
                if m:
                    await go(int(m[3]) - 1); await pick_obj(m[4].split(" + "))
                    if m[2]: await press(tab + ".ppt-pb-align"); await choose6(m[1] + m[2])
                    elif m[1] == "Group" and not phone: await pg.keyboard.press("Control+g")
                    else: await press(tab + ".ppt-pb-" + m[1].lower())
                    return True
                m = re.match(r"\[Move (.+), slide (\d+): ([\d.]+) cm (left|right|up|down)\]$", l)
                if m: await go(int(m[2]) - 1); await pick_obj([m[1]]); v = float(m[3]) * (-1 if m[4] in ("left", "up") else 1); await nudge(*((v, 0) if m[4] in ("left", "right") else (0, v))); return True
                m = re.match(r"\[Shape (.+), slide (\d+): (.+)\]$", l)
                if m:
                    await go(int(m[2]) - 1); await pick_obj([m[1]])
                    for w in m[3].split(", "):
                        v = re.match(r"([\d.]+) cm (wide|high|from the left|from the top)$", w)
                        if v and v[2] in ("wide", "high"): await pg.fill(tab + f".wd-cmbox:has-text('{'Width' if v[2] == 'wide' else 'Height'}') input", v[1]); await pg.keyboard.press("Enter")
                        elif v: r = await shape_of(".ppt-frame"); await nudge(*((float(v[1]) - r[0], 0) if v[2] == "from the left" else (0, float(v[1]) - r[1])))
                        elif w.startswith("Fill"): await press(tab + ".ppt-pb-fill"); await choose6(w[5:])
                        elif w.startswith("Outline"): await press(tab + ".ppt-pb-outline"); await choose6(w[8:])
                        elif w.startswith("Weight"): await press(tab + ".ppt-pb-outline"); await choose6(w[7:])
                        elif w.startswith("Text"): await press(tab + ".ppt-pb-look"); await choose6(w[5:].replace(" pt", ""))
                    return True
                return False
            # PowerPoint for IGCSE ICT, Section 3: sizes and places are typed in the Format pane; lines, arrows, callouts, shading and alt text
            LINES3 = {"Line": "line", "Arrow": "arrow", "Rectangular Callout": "crect", "Rounded Callout": "cround", "Oval Callout": "coval"}
            async def cm3(k, v):
                if not await pg.is_visible(CUR + ".ppt-fpane"): await press(tab + ".ppt-pb-exact")
                await pg.fill(CUR + f".ppt-fpane [data-cm={k}]", v); await pg.keyboard.press("Enter")
            async def pick3(nm):
                if await pg.locator(CUR + f".ppt-frame[aria-label^='{nm}, ']").count(): return
                el = pg.locator(CUR + f".ppt-slide.is-live .ppt-pic:is([aria-label^='{nm}:'], [aria-label^='{nm},'], [aria-label='{nm}. Press Enter to select it.'])")
                await el.evaluate("e => e.scrollIntoView({block: 'center', behavior: 'instant'})"); r = await el.bounding_box()
                await (pg.touchscreen.tap if phone else pg.mouse.click)(r["x"] + r["width"] / 2, r["y"] + r["height"] / 2)
                try: await pg.wait_for_selector(CUR + f".ppt-frame[aria-label^='{nm}, ']", state="attached", timeout=3000)
                except Exception: await pg.screenshot(path="/tmp/pick3.png"); print("not selected:", st["title"], nm, r, await pg.evaluate("([x,y])=>document.elementsFromPoint(x,y).slice(0,4).map(e=>e.outerHTML.slice(0,90))", [r["x"] + r["width"] / 2, r["y"] + r["height"] / 2])); raise
            SIDE = {"wide": "w", "high": "h", "from the left": "x", "from the top": "y"}
            async def more_line(l):   # True when it was a line about these things
                if l.startswith("[Symbol "): return True   # typed with the words. scripts/test_powerpoint_igcse_shapes.py uses the Symbol box
                if "exact" not in tools: return False
                m = re.match(r"\[Insert (.+?) on slide (\d+)(?:: (.+))?\]$", l)
                if m and m[1] in LINES3:
                    await go(int(m[2]) - 1); await press(CUR + ".ppt-rb-shape"); await press(CUR + f".ppt-gallery [data-pick={LINES3[m[1]]}]")
                    if m[3]:
                        if phone: await press(CUR + ".ppt-panel .ppt-type")
                        await pg.keyboard.type(m[3])
                        if not phone: await pg.keyboard.press("Escape")
                    return True
                m = re.match(r"\[Shape (.+), slide (\d+): (.+)\]$", l)
                if m:
                    await go(int(m[2]) - 1); await pick3(m[1])
                    for w in m[3].split(", "):
                        v, t = re.match(r"([\d.]+) cm (.+)$", w), re.match(r"Tip ([\d.]+) cm from the left and ([\d.]+) cm", w)
                        if t:
                            r = await shape_of(".ppt-h-tip"); await pg.evaluate("c => document.querySelector(c + ' .ppt-slide.is-live').scrollIntoView({block: 'center', behavior: 'instant'})", CUR.strip())
                            await drag(".ppt-h-tip", float(t[1]) - r[0] - r[2] / 2, float(t[2]) - r[1] - r[3] / 2)
                        elif v: await cm3(SIDE[v[2]], v[1])
                        elif w.startswith("Flip"): await press(tab + ".ppt-pb-flip"); await choose6(w)
                        elif w.startswith("Fill"): await press(tab + ".ppt-pb-fill"); await choose6(w[5:])
                        elif w.startswith("Outline"): await press(tab + ".ppt-pb-outline"); await choose6(w[8:])
                        elif w.startswith("Weight"): await press(tab + ".ppt-pb-outline"); await choose6(w[7:])
                        elif w.startswith("Text"): await press(tab + ".ppt-pb-look"); await choose6(w[5:].replace(" pt", ""))
                        else: raise SystemExit("no hands for: " + w)
                    return True
                m = re.match(r"\[Picture (.+), slide (\d+): (.+)\]$", l)
                if m:
                    await pick_pic(int(m[2]) - 1, m[1])
                    for w in m[3].split(", "):
                        v = re.match(r"([\d.]+) cm (.+)$", w)
                        if w == "Reset": await press(tab + ".ppt-pb-reset"); continue
                        if v[2] == "wide":
                            await cm3("x", await pg.input_value(CUR + ".ppt-fpane [data-cm=x]")) if await pg.is_visible(CUR + ".ppt-fpane") else await press(tab + ".ppt-pb-exact")
                            await pg.check(CUR + ".ppt-lock")
                        await cm3(SIDE[v[2]], v[1])
                    return True
                m = re.match(r"\[Alt text (.+ \d+), slide (\d+): (.+)\]$", l)
                if m:
                    await go(int(m[2]) - 1); await pick3(m[1]); await press(tab + ".ppt-pb-alt")
                    if m[3] == "decorative": await pg.check(CUR + ".ppt-textbox .wd-tick input")
                    else: await pg.fill(CUR + ".ppt-textbox .wd-altfield textarea", m[3])
                    await press(CUR + ".ppt-alt-ok"); return True
                m = re.match(r"\[Change (Table \d+), slide (\d+): (.+)\]$", l)
                if not m: return False
                await go(int(m[2]) - 1); await cell(1, 1)
                if not phone: await pg.keyboard.press("Escape")
                for w in m[3].split(", "):
                    v, t = re.match(r"([\d.]+) cm (.+)$", w), re.match(r"(?:Shading (row|column|table) ?(\d?) (.+)|Align (Top|Middle|Bottom) (row|column|table) ?(\d?))$", w)
                    if v: await cm3(SIDE[v[2]], v[1])
                    elif t:
                        one, k = t[1] or t[5], int(t[2] or t[6] or 1)
                        await cell(*((k, 1) if one == "row" else (1, k))); await press(tt + ".ppt-pb-tpick"); await pick7("Select " + one.capitalize())
                        if t[1]: await press(tt + ".ppt-pb-tshade"); await pick7(t[3])
                        else: await press(tt + f".ppt-pb-tv >> nth={['Top', 'Middle', 'Bottom'].index(t[4])}")
                    elif w == "Header Row on":
                        if await pg.get_attribute(tt + ".ppt-pb-thead", "aria-pressed") != "true": await press(tt + ".ppt-pb-thead")
                    else: await table_line(f"[Change {m[1]}, slide {m[2]}: {w}]")
                return True
            # PowerPoint for IGCSE ICT, Section 5: clips, Animation Painter and hidden slides
            painted = []
            MEDIA5 = await pg.evaluate("window.PowerPointMore ? Object.fromEntries(Object.entries(PowerPointMore.MEDIA).map(([k, m]) => [m[0], [k, m[3]]])) : {}")
            async def pick5(i, name):
                await go(i)
                if not await pg.locator(CUR + f".ppt-frame[aria-label^='{name}']").count(): await press(CUR + f".ppt-slide.is-live .ppt-pic:has(img[src*='powerpoint-media/{'speaker' if MEDIA5[name][1] == 'audio' else name.rsplit('.', 1)[0]}.svg'])")
            async def clip_line(l):
                m = re.match(r"\[(Hide|Unhide) slide (\d+)\]$", l)
                if m:
                    if phone: await go(int(m[2]) - 1); await press(CUR + ".ppt-rb-hide")
                    else: await pg.click(thumb(int(m[2]) - 1), button="right"); await pg.click(CUR + f".ppt-menu >> text={m[1]} Slide")
                    return True
                m = re.match(r"\[Animation Painter: from slide (\d+) to slide (\d+)\]$", l)
                if m:
                    await go(int(m[1]) - 1); await press(CUR + ".ppt-slide.is-live .ppt-box-body", position={"x": 12, "y": 12}); await press(CUR + ".ppt-mb-anpaint"); await go(int(m[2]) - 1); await press(CUR + ".ppt-slide.is-live .ppt-box-body", position={"x": 12, "y": 12}); await pg.wait_for_timeout(100)
                    painted.append(m[2]); return True
                if painted and l.startswith(f"[Animate text, slide {painted[-1]}:"): return True
                m = re.match(r"\[(Insert|Delete|Picture|Alt text|Clip) ([a-z-]+\.\w+)(?: on slide | from slide |, slide )(\d+)(?:: (.+))?\]$", l)
                if not m: return False
                i, name = int(m[3]) - 1, m[2]
                if m[1] == "Insert": await go(i); await press(CUR + {"video": ".ppt-rb-video", "audio": ".ppt-rb-audio"}.get(MEDIA5[name][1], ".ppt-rb-pic")); await press(CUR + f".ppt-gallery [data-pick={MEDIA5[name][0]}]"); return True
                await pick5(i, name)
                if m[1] == "Delete": await (press(tab + ".ppt-pb-del") if phone else pg.keyboard.press("Delete"))
                elif m[1] == "Alt text": await press(tab + ".ppt-pb-alt"); await pg.fill(CUR + ".ppt-textbox .wd-altfield textarea", m[4]); await press(CUR + ".ppt-alt-ok")
                elif m[1] == "Clip":
                    for w in m[4].split(", "):
                        if w.startswith("Start "): await press(tab + ".ppt-pb-start"); await choose6(w[6:])
                        else: await press(tab + ".ppt-pb-clipicon")
                else:
                    for w in m[4].split(", "):
                        v = re.match(r"([\d.]+) cm (.+)$", w)
                        if "exact" in tools: await cm3(SIDE[v[2]], v[1])
                        else: await pg.fill(CUR + ".wd-cmbox:has-text('Width') input", v[1]); await pg.keyboard.press("Enter")
                return True
            # PowerPoint for IGCSE ICT, Section 6: links and action buttons
            KINDS.update({"Sun": "sunny", **{"Action Button " + k: "ab" + v for k, v in (("Back", "prev"), ("Next", "next"), ("Beginning", "first"), ("End", "last"), ("Home", "home"), ("Blank", "blank"))}} if "link" in tools else {})
            async def spot6(i, what):   # selects the words (in quotes) or the object
                await go(i)
                if what[0] != '"': await (pick_obj([what]) if what[-1].isdigit() else pick_pic(i, what)); return
                await press(CUR + ".ppt-slide.is-live .ppt-box-body"); await select(pg, None, what[1:-1], False)
            async def link_line(l):
                opt = lambda k, v: pg.select_option(CUR + f"[data-link={k}]", v)   # noqa: E731
                m = re.match(r'\[Remove Link (.+), slide (\d+)\]$', l)
                if m: await spot6(int(m[2]) - 1, m[1]); await press(CUR + ".ppt-rb-unlink"); return True
                if l == "[Test all the links]":
                    for i in range(len(want)):
                        k = 0
                        while True:
                            await go(i); await press(CUR + ".ppt-rb-here"); q = pg.locator(".ppt-show .wd-ln, .ppt-show .is-linked")
                            if k < await q.count(): await (q.nth(k).tap() if phone else q.nth(k).click())
                            else: k = -1
                            await pg.wait_for_timeout(60)
                            await (press(".ppt-show-btn >> text=End Show") if phone and await pg.locator(".ppt-show-btn >> text=End Show").count() else pg.keyboard.press("Escape")); await pg.wait_for_timeout(120)
                            if k < 0: break
                            k += 1
                    return True
                m = re.match(r"\[(Link|Action) (.+), slide (\d+): (.+?)(?:, ScreenTip (.+))?\]$", l)
                if not m: return False
                await spot6(int(m[3]) - 1, m[2]); await press(CUR + (".ppt-rb-link" if m[1] == "Link" else ".ppt-rb-action")); to = m[4]
                if m[1] == "Action":
                    if to.startswith("slide "): await opt("to", "slide"); await opt("n", to[6:])
                    else: await opt("to", {"First Slide": "first", "Last Slide": "last", "Next Slide": "next", "Previous Slide": "prev"}[to])
                elif to.startswith("file "): await press(CUR + "[data-kind=file]"); await opt("file", to[5:])
                elif to.startswith("email "):
                    a, _, su = to[6:].partition(", subject "); await press(CUR + "[data-kind=mail]"); await pg.fill(CUR + "[data-link=mail]", a); await pg.fill(CUR + "[data-link=subject]", su)
                else: await opt("to", "s" + to[6:] if to.startswith("slide ") else {"First Slide": "first", "Last Slide": "last"}[to])
                if m[5]: await pg.fill(CUR + "[data-link=tip]", m[5])
                await press(CUR + ".ppt-link-ok"); return True
            # PowerPoint for IGCSE ICT, Section 7: timings, Set Up Slide Show and printing
            async def show_line(l):
                m = re.match(r"\[Timing of (?:slide (\d+)|all slides): (.+)\]$", l)
                if m:
                    await go(int(m[1] or 1) - 1); w = m[2].split(", "); s = next((x[6:].split()[0] for x in w if x.startswith("After")), None)
                    if "not On Mouse Click" in w and await pg.is_checked(CUR + ".ppt-t-click"): await press(CUR + ".ppt-t-click")
                    if s: await pg.fill(CUR + ".ppt-t-secs", s); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(40)
                    if not m[1]: await press(CUR + ".ppt-mb-tall")
                    return True
                m = re.match(r"\[Set Up Slide Show: (.+)\]$", l)
                if m:
                    w = m[1].split(", "); await press(CUR + ".ppt-rb-setup"); await press(CUR + f"[data-set={ {'Presented by a speaker': 'speaker', 'Browsed at a kiosk': 'kiosk', 'Browsed by an individual': 'window'}[w[0]]}]")
                    if await pg.is_checked(CUR + "[data-set=loop]") != ("Loop" in w) and "kiosk" not in w[0]: await press(CUR + "[data-set=loop]")
                    await press(CUR + f"[data-set={'man' if 'Manually' in w else 'auto'}]"); await press(CUR + ".ppt-setup-ok"); return True
                if l == "[Watch the loop]": await press(CUR + ".ppt-rb-show"); await pg.wait_for_timeout(3400 * len(want)); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(700); return True
                m = re.match(r"\[Print (.+?): (all slides|slides? ([\d, ]+))(?:, (Portrait|Landscape))?(, no hidden slides)?\]$", l)
                if not m: return False
                if not await pg.is_visible(CUR + ".ppt-ppane"): await press(CUR + ".ppt-rb-print")
                opt = lambda k, v: pg.select_option(CUR + f"[data-paper={k}]", v)   # noqa: E731
                await pg.fill(CUR + "[data-paper=r]", (m[3] or "").strip().rstrip(",")); await pg.select_option(CUR + "[data-paper=l]", label=m[1])
                if m[4]: await opt("o", "p" if m[4] == "Portrait" else "l")
                if m[5] and await pg.is_checked(CUR + "[data-paper=hd]"): await press(CUR + "[data-paper=hd]")
                await press(CUR + ".ppt-print-ok"); return True
            for l in extra:
                if await show_line(l): continue
                if "link" in tools and await link_line(l) or await clip_line(l) or await more_line(l) or await chart_line(l) or await table_line(l) or await shape_line(l): continue
                m = re.match(r"\[(Insert|Delete|Picture|Alt text) (.+?)(?: on slide | from slide |, slide )(\d+)(?:: (.+))?\]$", l)   # Section 5
                if m:
                    i, name = int(m[3]) - 1, m[2]
                    if m[1] == "Insert":
                        await go(i); await press(CUR + ".ppt-rb-pic"); await press(CUR + f".ppt-gallery .ppt-pick-pic:has-text('{name}')"); continue
                    await pick_pic(i, name)
                    if m[1] == "Delete":
                        if phone: await press(CUR + ".ppt-pb-del")
                        else: await pg.keyboard.press("Delete")
                    elif m[1] == "Alt text":
                        await press(CUR + ".ppt-pb-alt")
                        if m[4] == "decorative": await pg.check(CUR + ".ppt-app .wd-tick input")
                        else: await pg.fill(CUR + ".ppt-app .wd-altfield textarea", m[4])
                        await press(CUR + ".ppt-alt-ok")
                    else:
                        for w in m[4].split(", "):
                            v = re.match(r"([\d.]+) cm (wide|from the left|from the top)$", w)
                            if w == "Reset": await press(CUR + ".ppt-pb-reset")
                            elif w.startswith("Crop left"):
                                want_c = int(w.split()[-1][:-1])
                                if "Reset" not in m[4]: await press(CUR + ".ppt-pb-reset")
                                await press(CUR + ".ppt-pb-crop")
                                if phone:
                                    for _ in range(want_c // 5): await press(CUR + ".ppt-crop-left")
                                    await press(CUR + ".ppt-crop-done")
                                else: r = await shape_of(".ppt-frame"); await drag(".ppt-h-w", r[2] * want_c / 100, 0); await press(CUR + ".ppt-pb-crop")
                            elif v and v[2] == "wide": await pg.fill(CUR + ".wd-cmbox:has-text('Width') input", v[1]); await pg.keyboard.press("Enter")
                            else:
                                r = await shape_of(".ppt-frame")
                                if w.startswith("level"): q = await shape_of(f".ppt-pic:has(img[src$='/{w[11:].lower()}.svg'])"); dx, dy = 0, q[1] + q[3] / 2 - r[1] - r[3] / 2
                                elif v[2] == "from the left": dx, dy = float(v[1]) - r[0], 0
                                else: dx, dy = 0, float(v[1]) - r[1]
                                if phone:   # the arrow buttons: half a cm each
                                    for _ in range(round(abs(dx or dy) * 2)): await press(CUR + (".ppt-pb-right" if dx > 0 else ".ppt-pb-left" if dx < 0 else ".ppt-pb-down" if dy > 0 else ".ppt-pb-up"))
                                elif abs(dx) + abs(dy) > 0.1: await drag(".ppt-frame", dx, dy)
                    continue
                m = re.match(r"\[(Theme|Fonts|Background of (?:slide (\d+)|all slides)|Reset slide (\d+))(?:: (.+?)(?:, variant (\d))?)?\]$", l)   # Section 4
                if m:
                    if m[1] == "Theme":
                        await press(CUR + ".ppt-rb-theme"); await pick(m[4].lower())
                        if m[5]: await press(CUR + ".ppt-rb-variant"); await pick(m[5])
                    elif m[1] == "Fonts": await press(CUR + ".ppt-rb-fonts"); await pick(m[4].split()[0].lower())
                    elif m[3]: await go(int(m[3]) - 1); await press(CUR + ".ppt-rb-reset")
                    else:
                        if m[2]: await go(int(m[2]) - 1)
                        await press(CUR + ".ppt-rb-back"); await pick("none" if m[4] == "the theme" else m[4].lower().replace(" ", ""))
                        if not m[2]: await pick("all")
                        await pick("close")
                    continue
                m = re.match(r"\[Master, (?:(.+) layout, )?(.+?): (.+)\]$", l)   # PowerPoint for IGCSE ICT, Section 2: the slide master
                if m:
                    ma = CUR + ".ppt-master "
                    if not await pg.is_visible(ma): await press(CUR + ".ppt-rb-master")
                    await press(ma + f".ppt-master-list >> text='{m[1] + ' layout' if m[1] else 'Slide master'}'")
                    if m[2] in ("Line", "Logo", "Slide number box"):   # an object: Insert Line, or Line when it is there already
                        await press(ma + f".ppt-master-pick >> text=/^(Insert )?{m[2]}$/")
                        for w in m[3].split(", "):
                            q = re.match(r"([\d.]+) (pt|cm wide|cm high|cm from the left|cm from the top)$", w)
                            if q and q[2] == "pt": await pg.select_option(ma + "[data-set=wt]", label=w)
                            elif q: await pg.fill(ma + f"[data-set={ {'cm wide': 'w', 'cm high': 'h', 'cm from the left': 'x', 'cm from the top': 'y'}[q[2]] }]", q[1]); await pg.keyboard.press("Enter")
                            elif m[2] == "Line": await press(ma + "[data-set=c]"); await press(ma + f".ppt-master-colours >> text='{w}'")
                        await press(ma + ".ppt-master-close"); continue
                    if m[2] != "background": await press(ma + f".ppt-master-pick >> text='{m[2]}'")
                    for w in m[3].split(", "):
                        if w in ("Bold", "Italic", "Underline") or w.startswith("Not "): await press(ma + f"[data-set={w.replace('Not ', '')[0].lower()}]"); continue
                        k, v = ("s", w) if w.endswith(" pt") else ("al", w.replace("Align ", "")) if w in ("Center", "Align Left", "Align Right") else ("k", w[:-7]) if w.endswith(" bullet") else ("bg", w) if m[2] == "background" else ("f", w) if w in ("Arial", "Times New Roman", "Georgia", "Verdana", "Calibri") else ("c", w)
                        if k in ("c", "bg"): await press(ma + f"[data-set={k}]"); await press(ma + f".ppt-master-colours >> text='{v}'")
                        else: await pg.select_option(ma + f"[data-set={k}]", label=v)
                    await press(ma + ".ppt-master-close")
                    continue
                m = re.match(r"\[Notes of slide (\d+): (.+)\]$", l)   # Section 9
                if m:
                    await go(int(m[1]) - 1); await press(CUR + ".ppt-notes-in"); await pg.keyboard.press("Control+a")
                    for k, x in enumerate(m[2].split(" / ")):
                        if k: await pg.keyboard.press("Enter")
                        await pg.keyboard.type(x)
                    continue
                m = re.match(r"\[(Slide numbers|Footer): (.+?)(, not on the title slide)?\]$", l)
                if m:
                    tick9 = lambda t: pg.check(CUR + f".ppt-textbox .wd-tick:has-text('{t}') input")
                    if m[2] == "none": await press(CUR + ".ppt-rb-foot"); await pg.uncheck(CUR + ".ppt-textbox .wd-tick:has-text('Footer') input"); await press(CUR + ".ppt-foot-all"); continue
                    await press(CUR + (".ppt-rb-foot" if m[1] == "Footer" else ".ppt-rb-number")); await tick9("Footer" if m[1] == "Footer" else "Slide number")
                    if m[1] == "Footer": await pg.fill(CUR + ".ppt-footwords input", m[2])
                    if m[3]: await tick9("show on title slide")
                    await press(CUR + ".ppt-foot-all"); continue
                m = re.match(r"\[Reading order of slide (\d+): (.+)\]$", l)
                if m:
                    await go(int(m[1]) - 1)
                    if not await pg.is_visible(CUR + ".ppt-rpane"): await press(CUR + ".ppt-rb-reading")
                    for nm in reversed(m[2].split(" + ")):
                        while not await pg.is_disabled(CUR + f".ppt-rpane [aria-label='Move Up: {nm}']"): await press(CUR + f".ppt-rpane [aria-label='Move Up: {nm}']")
                    continue
                m = re.match(r"\[Transition of (?:slide (\d+)|all slides): (\w+)(?:, ([\d.]+) seconds?)?(?:, (From \w+))?\]$", l)   # Section 8
                if m:
                    if m[1]: await go(int(m[1]) - 1)
                    await press(CUR + ".ppt-mb-trans"); await pick7(m[2])
                    if m[4]: await press(CUR + ".ppt-mb-topt"); await pick7(m[4])
                    if m[3] and await pg.locator(CUR + ".ppt-moverow input").count(): await pg.fill(CUR + ".ppt-moverow input", m[3]); await pg.keyboard.press("Enter")
                    if not m[1]: await press(CUR + ".ppt-mb-tall")
                    continue
                m = re.match(r"\[(Animate|Move Earlier|Move Later) (.+?), slide (\d+)(?:: (.+))?\]$", l)
                if m:
                    await go(int(m[3]) - 1)
                    if m[2] in ("title", "text"): await press(CUR + f".ppt-slide.is-live .ppt-box-{ {'text': 'body'}.get(m[2], m[2]) }", position={"x": 12, "y": 12})
                    else: await press(CUR + ".ppt-slide.is-live .ppt-pic >> nth=" + str(await pg.evaluate("([d, i, name]) => { const P = PowerPointCourse; return P.startSlides(d)[i].pics.map(P.objName).indexOf(name); }", [st["deck"], int(m[3]) - 1, m[2]])), force=True)
                    if m[1] != "Animate": await press(CUR + (".ppt-mb-early" if m[1].endswith("Earlier") else ".ppt-mb-late")); continue
                    w = m[4].split(", "); await press(CUR + ".ppt-mb-anim"); await pick7(w[0])
                    for x in w[1:]:
                        await press(CUR + ".ppt-mb-aopt"); await pick7(x)
                    continue
                m = re.match(r'\[Format slide (\d+), (title|subtitle|text)(?: line (\d+))?(?: "(.+)")?: (.+)\]$', l)
                if m:
                    i, box = int(m[1]) - 1, {"text": "body"}.get(m[2], m[2])
                    if await pg.get_attribute(CUR + f".ppt-thumb >> nth={i}", "aria-current") is None: await press(CUR + f".ppt-thumb >> nth={i}")
                    await press(CUR + f".ppt-slide.is-live .ppt-box-{box}")
                    if m[3] or m[4]: await select(pg, int(m[3]) - 1 if m[3] else None, m[4], False)
                    elif phone: await press(CUR + ".ppt-rb-all")
                    else: await pg.keyboard.press("Control+a")
                    for w in m[5].split(", "):
                        if w == "Bold": await press(CUR + ".ppt-textrow > .wd-rb-bold"); continue
                        if w in ("Center", "Align Left"): await press(CUR + (".ppt-rb-center" if w == "Center" else ".ppt-rb-left")); continue
                        cls, label = (".ppt-rb-size", w[:-3]) if w.endswith(" pt") else (".ppt-rb-line", w[:-6]) if w.endswith(" lines") else (".ppt-rb-font", w) if w in ("Arial", "Georgia") else (".ppt-rb-colour", w)
                        await press(CUR + cls); await press(CUR + f".ppt-textbox .wd-opt >> text=/^{re.escape(label)}$/")
                    continue
                if l.startswith("[Ignore"):
                    await press(CUR + ".ppt-rb-spell")
                    for _ in range(9):
                        if await pg.inner_text(CUR + ".ppt-textbox strong") == l[8:-1]: await press(CUR + ".ppt-textbox >> text='Ignore All'"); break
                        await press(CUR + ".wd-fix >> nth=0")
                    continue
                if "Presenter view" in l or l.startswith("[Rehearse"):   # Section 9: the show for the speaker, and the timer
                    nxt = lambda: press(".ppt-show-bar >> text=Next")
                    if not phone and "from slide 1" in l: await pg.click(CUR + ".ppt-slide.is-live", position={"x": 4, "y": 4}); await pg.keyboard.press("Alt+F5")
                    else: await press(CUR + (".ppt-rb-rehearse" if l.startswith("[Rehearse") else ".ppt-rb-pv"))
                    if "black" in l:
                        for _ in range(2): await (press(".ppt-show-black") if phone else pg.keyboard.press("b"))
                        await press(".ppt-show-stop")
                    elif "go to" in l:
                        to = l[:-1].split()[-1]
                        if phone: await press(".ppt-show-all"); await press(f".ppt-pv-pick >> nth={int(to) - 1}")
                        else: await pg.keyboard.type(to); await pg.keyboard.press("Enter")
                        await press(".ppt-show-stop")
                    else:
                        for _ in range(40):
                            if not await pg.locator(".ppt-show").count() or await pg.is_visible(".ppt-show-end"): break
                            await nxt()
                        await nxt()
                    await pg.wait_for_selector(".ppt-show", state="detached")
                    if l.startswith("[Rehearse"): await press(CUR + ".ppt-times-no")
                elif l.startswith("[Print: "):
                    if not await pg.is_visible(CUR + ".ppt-ppane"): await press(CUR + ".ppt-rb-print")
                    await press(CUR + f".ppt-ppane .wd-opt:has-text('{l[8:-1]}')"); await press(CUR + ".ppt-print-ok")
                elif l.startswith("[Save as PDF"):
                    name, folder = l[13:-1].rsplit(" in ", 1); await press(CUR + ".ppt-rb-pdf")
                    await pg.fill(CUR + ".wd-savebox input", name); await pg.select_option(CUR + ".wd-savebox select", folder); await press(CUR + ".wd-save-ok")
                elif l.startswith("[Go"): await press(CUR + f".ppt-thumb >> nth={int(l[:-1].split()[-1]) - 1}")
                elif l.startswith("[Run"):
                    if phone: await press(CUR + ".ppt-rb-show")
                    else: await pg.click(CUR + ".ppt-slide.is-live", position={"x": 4, "y": 4}); await pg.keyboard.press("F5")
                    for _ in range(40):
                        if await pg.is_visible(".ppt-show-end"): break
                        await press(".ppt-show-bar >> text=Next")
                    await press(".ppt-stage")
                    await pg.wait_for_timeout(150)
                else:
                    name, folder = l[9:-1].rsplit(" in ", 1)
                    await press(CUR + ".ppt-rb-saveas")
                    await pg.fill(CUR + ".wd-savebox input", name); await pg.select_option(CUR + ".wd-savebox select", folder); await press(CUR + ".wd-save-ok")
        for w in (1280, 390):
            for les in LESSONS:
                for i, st in enumerate(les["steps"]):
                    if st["type"] != "code": continue
                    tid = f"{les['id']}-{i + 1} at {w}"
                    pg = await page(w, "light", les["id"], i)
                    ok(not await submit(pg), tid + ": the start fails")
                    await by_hand(pg, st, w < 768)
                    ok(await submit(pg), tid + ": passes by hand", " ; ".join(await pg.locator(CUR + ".pc-check-msg").all_inner_texts()))
                    ok(await pg.evaluate(f"!!JSON.parse(localStorage.getItem('{KEY}')).code['{les['id']}-{i + 1}']"), tid + ": the work is kept")
                    ok(not pg.errs, tid + ": script errors", pg.errs)
                    # the help ladder: full solution, copy it, undo the copy, copy again, Submit
                    pg2 = await page(w, "light", les["id"], i)
                    await submit(pg2); await pg2.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR + "[data-help=next]"); await pg2.click(CUR + "[data-help=copy]"); await pg2.click(CUR + "[data-help=undo]")
                    ok(not await submit(pg2), tid + ": Undo copy")
                    await pg2.click(CUR + "[data-help=copy]"); ok(await submit(pg2), tid + ": the copied solution passes"); ok(not pg2.errs, tid + ": ladder errors", pg2.errs)
                    await pg.context.close(); await pg2.context.close()
        # saved work after loading the page again, Reset, Undo reset, F5 outside the slide, full screen with a show in it
        if COURSE == "powerpoint-course" and (not ONLY or 1 in ONLY):
            les, i = LESSONS[0], 5
            pg = await page(1280, "light", les["id"], i)
            title = CUR + ".ppt-slide.is-live .ppt-box-title"
            await pg.click(title); await pg.keyboard.press("End"); await pg.keyboard.type(" now"); await pg.wait_for_timeout(1200); await pg.reload(); await pg.wait_for_timeout(300)
            ok("dogs now" in await pg.inner_text(title), "work is back after a reload")
            await pg.click(CUR + ".pc-reset-row button >> nth=1"); ok("now" not in await pg.inner_text(title), "Reset slides"); await pg.click(CUR + ".pc-reset-row button >> nth=0"); ok("dogs now" in await pg.inner_text(title), "Undo reset")
            i = next(k for k, s in enumerate(LESSONS[4]["steps"]) if s["type"] == "code")
            pg = await page(1280, "light", LESSONS[4]["id"], i)
            await pg.click(CUR + ".hc-fullbtn"); await pg.wait_for_timeout(400); r = await pg.locator(CUR + ".ppt-slide.is-live").bounding_box(); ok(r["width"] > 700 and r["y"] + r["height"] < 900, "full screen: the whole slide fits", r)
            if SHOTS: await pg.screenshot(path=SHOTS / "full.png")
            await pg.click(CUR + ".ppt-rb-show"); await pg.wait_for_timeout(300); ok(await pg.is_visible(".ppt-show"), "a show inside full screen"); await pg.click(".ppt-show-stop"); await pg.wait_for_timeout(300); ok(await pg.locator(".ppt-full").count() == 1, "full screen stays after the show")
            await pg.context.close()
        # every screen, four widths, light and dark
        for theme in ("light", "dark"):
            for w in (390, 768, 1024, 1280):
                for les in PAGES:
                    pg = await page(w, theme, les, 0)
                    steps = await pg.locator(".pc-step").count()
                    for k in range(max(1, steps)):
                        if steps:
                            await pg.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))", k)
                            await pg.wait_for_timeout(60)
                        over = await pg.evaluate("()=>{const e=document.documentElement;let m=e.scrollWidth-e.clientWidth;document.querySelectorAll('.pc-step.is-current .pc-code,.pc-step.is-current .wd-ribbon,.pc-step.is-current .ppt-app').forEach(x=>{m=Math.max(m,x.scrollWidth-x.clientWidth-1)});return m}")
                        ok(over <= 1, f"too wide: {les} step {k + 1} at {w} {theme}", over)
                        full = await pg.evaluate("()=>Array.from(document.querySelectorAll('.ppt-slide')).filter(s=>s.offsetWidth&&!s.closest('.ppt-thumb,.ppt-lay')).flatMap(s=>Array.from(s.children)).filter(b=>{const t=b.querySelector('.ppt-text,.wd-page');return t&&t.scrollHeight>b.clientHeight+3}).map(b=>b.textContent.slice(0,40))")
                        ok(not full, f"too much text in a box: {les} step {k + 1} at {w}", full)
                    ok(not pg.errs, f"script errors: {les} at {w}", pg.errs)
                    await pg.context.close()
        print(n - bad, "of", n, "passed")
        await b.close()
asyncio.run(main())
raise SystemExit(1 if bad else 0)
