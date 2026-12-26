"""The steps of a solution that only Access Intermediate has, done by hand in Chrome for scripts/test_access_browser.py. more() -> True when it did the step."""
import re


async def more(pg, l, CUR, press, phone, ok):
    nx = CUR + ".acc-next"
    async def names(sel, attr="textContent"): return await pg.evaluate("([s,a])=>[...document.querySelectorAll(s)].map(x=>a==='value'?x.value:x[a])", [sel, attr])
    async def two(sel): o = pg.locator(sel); await (o.tap() if phone else o.dblclick())
    async def column(f): return next(i for i, v in enumerate(await names(CUR + "[data-q^='f']", "value")) if v.split(".")[-1] == f or v.startswith(f + ":"))
    m = re.match(r"\[Import (\S+) as ([^;\]]+)(; .+)?\]", l)
    if m:
        parts = (m[3] or "; MDY")[2:].split("; ")
        await press(CUR + ".acc-rb-import"); await pg.select_option(CUR + ".acc-card select >> nth=0", m[1]); await pg.check(CUR + ".acc-card input[type=radio] >> nth=0"); await press(nx)
        await pg.check(CUR + ".acc-card input[type=checkbox]"); await press(nx)
        if "DMY" in parts: await pg.select_option(CUR + ".acc-card select[aria-label='Advanced: Date Order']", "DMY")
        for x in parts:
            k = re.match(r"(.+?): (.+)", x)
            if x.startswith("Skip = "): await pg.select_option(CUR + ".acc-card select[aria-label=Column]", label=x[7:]); await pg.check(CUR + ".acc-card input[type=checkbox]"); continue
            if k: await pg.select_option(CUR + ".acc-card select[aria-label=Column]", label=k[1]); await pg.select_option(CUR + ".acc-card select[aria-label='Data Type']", k[2])
        await press(nx)
        key = next((x[6:] for x in parts if x.startswith("Key = ")), "")
        if key: await pg.select_option(CUR + ".acc-card select", key)
        await pg.fill(CUR + ".acc-card input[type=text]", m[2]); await press(nx); await press(CUR + ".acc-ok"); return True
    m = re.match(r"\[Add calculated field (.+)\]", l)
    if m:
        k = len([v for v in await names(CUR + "[data-q^='f']", "value") if v]); c = CUR + f"[data-q='f{k}']"
        await pg.select_option(c, "="); await press(c); await pg.keyboard.type(m[1]); await pg.keyboard.press("Enter"); ok(await pg.locator(CUR + ".acc-alert:visible").count() == 0, "a good calculation: " + l); return True
    m = re.match(r"\[Add field (\w+) from (.+)\]", l)
    if m: await two(CUR + f".acc-qfield[data-of='{m[2]}.{m[1]}']"); return True
    if await pg.locator(CUR + ".acc-qgrid").count():
        m = re.match(r"Column (\w+): (.+)", l)
        if m:
            k = await column(m[1])
            for x in re.split(r", (?=(?:Sort|Show|Criteria|or|Format|Decimal Places) = )", m[2]):
                a, v = x.split(" = ", 1)
                if a in ("Format", "Decimal Places"):
                    await pg.focus(CUR + f"[data-q='s{k}']"); await press(CUR + ".acc-rb-qprops")
                    if a == "Format": await pg.fill(CUR + ".acc-card input", v)
                    else: await pg.select_option(CUR + ".acc-card select", v)
                    await press(CUR + ".acc-ok"); continue
                c = CUR + f"[data-q='{dict(Sort='s', Show='o', Criteria='0', **{'or': '1'})[a]}{k}']"
                if a == "Sort": await pg.select_option(c, label=v)
                elif a == "Show": await pg.set_checked(c, v == "Yes")
                else: await press(c); await pg.keyboard.press("Control+a"); await pg.keyboard.press("Delete"); await pg.keyboard.type("" if v == "(empty)" else v); await pg.keyboard.press("Enter")
            return True
        m = re.match(r"\[Move column (\w+) to (\d+)\]", l)
        if m:
            while await column(m[1]) > int(m[2]) - 1: await press(CUR + f".acc-qmove[aria-label='Move {m[1]} to the left']")
            return True
    async def side():
        if phone and await pg.locator(CUR + ".is-shut").count(): await pg.tap(CUR + ".acc-sidehead")
    m = re.match(r"\[Report Wizard: (.+)\]", l)
    if m:
        p = m[1].split("; "); sel = CUR + ".acc-card select"; opt = dict(x.split(" = ") for x in p[2:-2]); await press(CUR + ".acc-rb-rwizard")
        if await pg.locator(sel).count(): await pg.select_option(sel + " >> nth=0", p[0])
        for f in p[1].split(", "): await two(CUR + f".acc-qfield[aria-label='Choose {f}']")
        await press(nx); await pg.select_option(sel, opt.get("Group", "")); await press(nx)
        for k, x in enumerate(opt.get("Sort", "").split(", ") if "Sort" in opt else []): await pg.select_option(sel + f" >> nth={k * 2}", x.replace(" (desc)", "")); await pg.select_option(sel + f" >> nth={k * 2 + 1}", "-1" if "(desc)" in x else "1")
        await press(nx)
        if "Layout" in opt: await press(CUR + f".acc-card .acc-option >> text={opt['Layout']}")
        await press(CUR + f".acc-card .acc-option >> text={p[-2]}"); await press(nx); await pg.fill(CUR + ".acc-card input", p[-1]); await press(nx); ok(await pg.locator(CUR + ".acc-page").count() >= 1, "the wizard opens Print Preview"); return True
    m = re.match(r"\[Label Wizard: (.+?); (\d) across; (.+?)(?:; Sort = (.+?))?; ([^;]+)\]", l)
    if m:
        await side(); await press(CUR + f".acc-obj >> text=/^{m[1]}$/"); await press(CUR + ".acc-rb-labels"); await press(CUR + f".acc-card .acc-option >> text=across: {m[2]} >> nth=0"); await press(nx); await press(nx)
        await press(CUR + ".acc-proto")
        for k, line in enumerate(m[3].split(" | ")):
            if k: await pg.keyboard.press("Enter")
            for x in re.findall(r"\{[^}]+\}|[^{]+", line):
                if x[0] == "{": await press(CUR + f".acc-pf >> text=/^{x[1:-1]}$/")
                else: await pg.keyboard.type(x)
        ok(await pg.input_value(CUR + ".acc-proto") == m[3].replace(" | ", "\n"), "the prototype label", await pg.input_value(CUR + ".acc-proto")); await press(nx)
        for k, x in enumerate((m[4] or "").split(", ") if m[4] else []): await pg.select_option(CUR + f".acc-card select >> nth={k * 2}", x)
        await press(nx); await pg.fill(CUR + ".acc-card input", m[5]); await press(nx); ok(await pg.locator(CUR + ".acc-page .acc-label").count() > 0, "the labels are in Print Preview"); return True
    report = await pg.locator(CUR + ".acc-rep," + CUR + ".acc-pages," + CUR + ".acc-rdes," + CUR + ".acc-labels").count()
    if report:
        m = re.match(r"\[Go to (Report View|Layout View|Print Preview|Design View)\]", l)
        if m:
            if await pg.locator(CUR + ".acc-pages").count(): await press(CUR + ".acc-rb-shutp")
            if m[1] != "Report View" or await pg.locator(CUR + ".acc-rdes").count(): await press(CUR + {"R": ".acc-rb-rview", "L": ".acc-rb-rlay", "P": ".acc-rb-preview", "D": ".acc-rb-rdes"}[m[1][0]])
            return True
        m = re.match(r"\[Save (.+?)(?: as (.+))?\]", l)
        if m:
            await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await press(CUR + ".acc-rb-save")
            if m[2]: await pg.fill(CUR + ".acc-card input", m[2]); await press(CUR + ".acc-ok")
            return True
        m = re.match(r"\[Label in (.+?)(?:, (Left|Center|Right))?: (.+)\]", l)
        if m:
            await press(CUR + f".acc-dbar >> text=/^{m[1]}$/"); await press(CUR + ".acc-rb-dlabel"); await pg.fill(CUR + ".acc-card input", m[3]); await press(CUR + ".acc-ok")
            if m[2]: await pg.select_option(CUR + ".acc-fpanel [data-d2=a]", label=m[2])
            return True
        m = re.match(r"\[Text Box in (.+?): (.*?); (=[^;]+)(?:; ([^;]+?))?(?:; (\d))?\]", l)
        if m:
            await press(CUR + f".acc-dbar >> text=/^{m[1]}$/"); await press(CUR + ".acc-rb-dtext"); await pg.fill(CUR + ".acc-card input >> nth=0", m[2]); await pg.fill(CUR + ".acc-card input >> nth=1", m[3]); await press(CUR + ".acc-ok")
            if m[4]: await pg.fill(CUR + ".acc-fpanel [data-d2=fm]", m[4]); await pg.keyboard.press("Enter")
            if m[5]: await pg.select_option(CUR + ".acc-fpanel [data-d2=p]", m[5])
            return True
        m = re.match(r"\[Delete (?:text box|label) (\d+) in Report Footer\]", l)
        if m: await press(CUR + f"[data-item=rf{int(m[1]) - 1}]"); await press(CUR + ".acc-fpanel >> text=/^Delete$/"); return True
        m = re.match(r"\[Total (\w+): (.+)\]", l)
        if m:
            k = (await names(CUR + ".acc-rhead", "ariaLabel")).index("Heading of " + m[1]); await press(CUR + f"td[data-c='{k}'] >> nth=1"); await press(CUR + ".acc-rb-total"); await press(CUR + f".acc-menuline >> text=Total {m[1]}: {m[2]}"); return True
        m = re.match(r"Label line (\d): (.+)", l)
        if m:
            await press(CUR + f".acc-dline >> nth={int(m[1]) - 1}")
            for x in m[2].split(", "): k, v = x.split(" = "); await pg.select_option(CUR + f".acc-fpanel [data-d2={'b' if k == 'Bold' else 'z'}]", label={"Yes": "Bold", "No": "Normal"}.get(v, v))
            return True
        m = re.match(r"Column (\w+): (.+)", l)
        if m:
            for x in re.split(r", (?=(?:Heading|Width|Align|Format|Decimal Places) = )", m[2]):
                a, v = x.split(" = ", 1); design = await pg.locator(CUR + ".acc-rdes").count()
                if design:
                    await press(CUR + (f"[aria-label='The heading of {m[1]}']" if a == "Heading" else f"[aria-label='The text box {m[1]}']")); at = CUR + f".acc-fpanel [data-d2={dict(Heading='t', Align='a', Format='fm').get(a, 'p')}]"
                else:
                    if a == "Heading": await pg.fill(CUR + f".acc-rhead[aria-label='Heading of {m[1]}']", v); continue
                    k = (await names(CUR + ".acc-rhead", "ariaLabel")).index("Heading of " + m[1]); await press(CUR + f"td[data-c='{k}'] >> nth=1")
                    if a == "Width":
                        while await pg.locator(CUR + ".wd-status >> text=wide enough").count() == 0: await press(CUR + ".acc-fb-more")
                        continue
                    at = CUR + ".acc-colprops " + {"Align": "select[aria-label='Text Align']", "Format": "input", "Decimal Places": "select[aria-label='Decimal Places']"}[a]
                if a in ("Heading", "Format"): await pg.fill(at, v); await pg.keyboard.press("Tab")
                else: await pg.select_option(at, v.lower() if a == "Align" else v)
            return True
    if await pg.locator(CUR + ".acc-lay").count():
        m = re.match(r"\[Form font: (.+)\]", l)
        if m:
            await press(CUR + ".acc-rb-ffont")
            for x in m[1].split(", "): k, v = x.split(" = "); await pg.select_option(CUR + f".acc-card select[aria-label='{dict(Font='Font', Title='Size of the title', Labels='Size of the labels', Boxes='Size of the text in the boxes')[k]}']", v)
            await press(CUR + ".acc-ok"); return True
        m = re.match(r"\[Form spacing: (\d+)\]", l)
        if m: await press(CUR + ".acc-rb-fgap"); await pg.select_option(CUR + ".acc-card select", m[1]); await press(CUR + ".acc-ok"); return True
        m = re.match(r"Box (\w+): Control = (Combo Box|Option Group|Check Box|Text Box)(?:, List = (.+))?$", l)
        if m:
            await press(CUR + f".acc-lval[aria-label='Box of {m[1]}']"); await press(CUR + ".acc-rb-fkind"); await press(CUR + f".acc-card .acc-option >> text={m[2]}")
            if m[3]: await pg.fill(CUR + ".acc-values", m[3].replace("; ", "\n"))
            await press(CUR + ".acc-ok"); return True
        m = re.match(r"\[Save (.+?)(?: as (.+))?\]", l)
        if m:
            await press(CUR + ".acc-rb-save")
            if m[2]: await pg.fill(CUR + ".acc-card input", m[2]); await press(CUR + ".acc-ok")
            return True
    if await pg.locator(CUR + ".acc-one .has-radio").count():   # a form with radio buttons: a text box, a list, a tick box or a button for each field
        m = re.match(r"New record: (.+)", l)
        if m:
            await press(CUR + ".acc-rec-new"); cells = await pg.evaluate("c=>[...document.querySelectorAll(c+' .acc-one [data-f]')].map(x=>x.getAttribute('data-f'))", CUR.strip())
            for cell, x in zip(cells, re.split(r", (?=\w+ = )", m[1])):   # the solutions name every box, in the order of the form
                v = x.split(" = ")[1]; c = CUR + f".acc-one [data-f='{cell}']"; radio = pg.locator(CUR + f".acc-one td:has([data-f='{cell}']) input[type=radio]")
                if await radio.count(): await (radio.nth(int(v) - 1).tap() if phone else radio.nth(int(v) - 1).click()); ok(await radio.nth(int(v) - 1).is_checked(), "the radio button is on: " + x)
                elif await pg.get_attribute(c, "type") == "checkbox":
                    if await pg.is_checked(c) != (v == "Yes"): await press(c)
                else: await press(c); await pg.keyboard.press("Control+a"); await pg.keyboard.type(v)
            await press(CUR + ".acc-rec-prev"); return True
    m = re.match(r"\[Save ([^\]]+)\]$", l)
    if m and " as " not in m[1] and not await pg.locator(CUR + ".acc-design," + CUR + ".acc-qgrid," + CUR + ".acc-one").count(): await press(CUR + ".acc-rb-save"); return True   # a query that shows its result
    return False
