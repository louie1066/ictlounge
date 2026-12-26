"""The steps of a solution that only Access Advanced has, done by hand in Chrome for scripts/test_access_browser.py. more() -> True when it did the step (a step of Access Intermediate goes on to test_access_igcse_steps.py)."""
import re

from test_access_igcse_steps import more as igcse


async def more(pg, l, CUR, press, phone, ok):
    nx, okb, inp, sel = CUR + ".acc-next", CUR + ".acc-ok", CUR + ".acc-card input", CUR + ".acc-card select"
    async def names(s, a="textContent"): return await pg.evaluate("([s,a])=>[...document.querySelectorAll(s)].map(x=>a==='value'?x.value:x[a])", [s, a])
    async def answers(text):
        for v in text.split("; "): await pg.fill(CUR + "[data-prompt]", v); await press(okb)
    if await pg.locator(CUR + ".adz").count():
        rb = lambda n: press(CUR + f".acc-rb-{n}")
        async def pick(t, f=None):
            i = (await names(CUR + ".adz-name")).index(t); await press(CUR + f"[data-at='{i}']")
            if f: k = await pg.evaluate("([c,i,f])=>[...document.querySelectorAll(c+` .adz-att[data-at^='${i}.']`)].findIndex(x=>(x.querySelector('span')||x).textContent===f)", [CUR.strip(), i, f]); await press(CUR + f"[data-at='{i}.{k}']")
        async def name(v):
            c = CUR + ".adz-panel [data-first]"
            if await pg.locator(c).evaluate("e=>e.tagName") == "SELECT": await pg.select_option(c, v)
            else: await pg.fill(c, v); await pg.keyboard.press("Enter")
        async def fields(t, f):
            for x in f.split(", "): await pick(t); await rb("field"); await name(x)
        m = re.match(r"Table (.+?): (.*)$", l)
        if m: await rb("table"); await name(m[1]); await fields(m[1], m[2]); return True
        m = re.match(r"Fields of (.+?): (.+)$", l)
        if m: await fields(m[1], m[2]); return True
        m = re.match(r"Delete field (.+) from (.+)$", l)
        if m: await pick(m[2], m[1]); await rb("del"); return True
        m = re.match(r"Link (.+) (1:1|1:M|M:M) (.+)$", l)
        if m:
            n = await pg.locator(CUR + ".adz-line").count(); await rb("link"); s = CUR + ".adz-panel select"
            for k, v in enumerate((m[1], m[2], m[3])): await pg.select_option(s + f" >> nth={k}", v)
            await press(CUR + ".adz-ok"); ok(await pg.locator(CUR + ".adz-line").count() == n + 1, "there is a line: " + l); return True
        m = re.match(r"Delete link (.+) to (.+)$", l)
        if m: await press(CUR + f".adz-linkbtn >> text={m[1]} \u2013 {m[2]}"); await rb("del"); return True
        m = re.match(r"Field (.+?)\.(.+?): (.+)$", l)
        if m:
            await pick(m[1], m[2])
            for x in m[3].split(", "):
                k, v = x.split(" = "); c = CUR + f".adz-panel [data-set='{dict(Key='k', Type='t', Size='s', Check='v')[k]}']"
                if k == "Size": await pg.fill(c, v); await pg.keyboard.press("Enter")
                else: await pg.select_option(c, v)
            return True
        raise SystemExit("cannot do this on the board: " + l)
    async def row_of(n): return 1 + await pg.evaluate("([c,n])=>[...document.querySelectorAll(c+\" .acc-design [data-d='n']\")].findIndex(x=>x.value===n)", [CUR.strip(), n])
    async def side():
        if phone and await pg.locator(CUR + ".is-shut").count(): await pg.tap(CUR + ".acc-sidehead")
    async def grid_col(f, nth=1):
        v = await names(CUR + "[data-q^='f']", "value"); hits = [i for i, x in enumerate(v) if x.split(".")[-1] == f or x.startswith(f + ":")]; return hits[nth - 1]
    if await pg.locator(CUR + "[data-prompt]:visible").count(): await answers("100" if "price" in (await pg.inner_text(CUR + ".acc-card")).lower() else "Larkhill")   # the wizard opened a report that asks
    m = re.match(r"\[Primary Key: (.+?) \+ (.+?)\]$", l)
    if m:
        for n in (m[1], m[2]): await press(CUR + f".acc-design tbody tr:nth-child({await row_of(n)}) [data-d='n']"); await press(CUR + ".acc-rb-key")
        await press(CUR + ".acc-card .acc-option >> text=together"); await press(okb); return True
    m = re.match(r"Field (\w+): Input Mask = (.+)$", l)
    if m: await press(CUR + f".acc-design tbody tr:nth-child({await row_of(m[1])}) [data-d='n']"); await pg.fill(CUR + ".acc-props [data-p='im']", m[2]); await pg.keyboard.press("Tab"); return True
    m = re.match(r"\[Find Duplicates Wizard: (.+?); (.+?); (.*?); (.+)\]$", l)
    if m:
        await press(CUR + ".acc-rb-qwiz"); await press(CUR + ".acc-card .acc-option >> text=Find Duplicates"); await press(okb); await pg.select_option(sel, m[1]); await press(nx)
        for n in m[2].split(", "): await press(CUR + f".acc-card .acc-option >> text=/^{n}$/")
        await press(nx)
        for n in m[3].split(", ") if m[3] else []: await press(CUR + f".acc-card .acc-option >> text=/^{n}$/")
        await press(nx); await pg.fill(inp, m[4]); await press(nx); return True
    m = re.match(r"\[Crosstab Wizard: (.+?); (.+?); (.+?); (\w+) of (.+?); (.+)\]$", l)
    if m:
        await press(CUR + ".acc-rb-qwiz"); await press(okb); await pg.select_option(sel, m[1]); await press(nx)
        for k, n in enumerate(m[2].split(", ")): await pg.select_option(sel + f" >> nth={k}", n)
        await press(nx); await pg.select_option(sel, m[3]); await press(nx); await pg.select_option(sel + " >> nth=0", m[5]); await pg.select_option(sel + " >> nth=1", m[4]); await press(nx); await pg.fill(inp, m[6]); await press(nx); return True
    m = re.match(r"\[Switchboard: (.+)\]$", l)
    if m: await press(CUR + ".acc-rb-sboard"); await pg.fill(inp, m[1]); await press(okb); return True
    m = re.match(r"\[Menu line: (.+?); (Open Form|Open Report|Open Query|Exit)(?:; (.+))?\]$", l)
    if m:
        await press(CUR + ".acc-menuadd"); await pg.fill(inp, m[1]); await pg.select_option(sel + " >> nth=0", m[2])
        if m[3]: await pg.select_option(sel + " >> nth=1", m[3])
        await press(okb); return True
    m = re.match(r"\[Navigation Form: (.+?); (.+)\]$", l)
    if m:
        await press(CUR + ".acc-rb-navf"); await pg.fill(inp, m[1]); await press(okb)
        for n in m[2].split(", "):
            await press(CUR + ".acc-menuadd")
            for kind in ("Open Form", "Open Report", "Open Query"):
                await pg.select_option(sel + " >> nth=0", kind)
                if await pg.locator(sel).count() > 1 and n in await names(sel + ":nth-of-type(1) option", "value"): await pg.select_option(sel + " >> nth=1", n); break
            await press(okb)
        return True
    m = re.match(r"\[Export (.+) as (.+)(\.\w+)\]$", l)
    if m:
        await press(CUR + ".acc-rb-export"); await pg.select_option(sel + " >> nth=0", m[1]); await pg.select_option(sel + " >> nth=1", m[3]); await pg.fill(inp, m[2]); await press(okb)
        if await pg.locator(CUR + "[data-prompt]").count(): await answers("; ".join(["1"] * await pg.locator(CUR + "[data-prompt]").count()))
        await press(CUR + ".acc-seen"); return True
    m = re.match(r"\[Open (.+) with: (.+)\]$", l)
    if m: await side(); o = pg.locator(CUR + ".acc-obj", has_text=re.compile(f"^{re.escape(m[1])}$")); await (o.tap() if phone else o.dblclick()); await answers(m[2]); return True
    m = re.match(r"\[Add (?:query|table) (.+)\]$", l)
    if m:
        if not await pg.locator(CUR + ".acc-card:visible").count(): await press(CUR + ".acc-rb-addt")
        await press(CUR + f".acc-card .acc-option >> text=/^{m[1]}$/"); await press(okb); return True
    if await pg.locator(CUR + ".acc-qgrid").count():
        if l == "[Totals]": await press(CUR + ".acc-rb-qtot"); return True
        m = re.match(r"\[Query type: (Select|Crosstab|Make Table|Append|Update|Delete)(?:, (.+))?\]$", l)
        if m:
            await press(CUR + ".acc-rb-qtype"); await press(CUR + f".acc-card .acc-option >> text=/^{m[1]}$/"); await press(okb)
            if m[1] == "Make Table": await pg.fill(inp, m[2]); await press(okb)
            if m[1] == "Append": await pg.select_option(sel, m[2]); await press(okb)
            return True
        m = re.match(r"\[Run with: (.+)\]$", l)
        if m: await press(CUR + ".acc-rb-run"); await answers(m[1]); return True
        if l == "[Run]" and await pg.evaluate("c=>{const t=document.querySelector(c+' .acc-q-u,'+c+' .acc-q-d,'+c+' .acc-q-a');return !!t}", CUR.strip()) or l == "[Run]" and "make" in (await pg.get_attribute(CUR + ".acc-app", "data-kind") or ""):
            await press(CUR + ".acc-rb-run")
            while await pg.locator(CUR + ".acc-card .acc-yes").count(): await press(CUR + ".acc-card .acc-yes")
            return True
        m = re.match(r"Column (.+?)(?: \((\d)\))?: (.+)$", l)
        if m:
            k = await grid_col(m[1], int(m[2] or 1))
            for x in re.split(r", (?=(?:Total|Crosstab|Append To|Update To|Sort|Show|Criteria|or|Format|Decimal Places) = )", m[3]):
                a, v = x.split(" = ", 1)
                if a in ("Format", "Decimal Places"):
                    await pg.focus(CUR + f"[data-q='s{k}']"); await press(CUR + ".acc-rb-qprops"); await (pg.fill(inp, v) if a == "Format" else pg.select_option(sel, v)); await press(okb); continue
                c = CUR + f"[data-q='{ {'Total': 'g', 'Crosstab': 'x', 'Append To': 'a', 'Update To': 'u', 'Sort': 's', 'Show': 'o', 'Criteria': '0', 'or': '1'}[a]}{k}']"
                if a in ("Total", "Crosstab", "Append To", "Sort"): await pg.select_option(c, label=v)
                elif a == "Show": await pg.set_checked(c, v == "Yes")
                else: await press(c); await pg.keyboard.press("Control+a"); await pg.keyboard.press("Delete"); await pg.keyboard.type("" if v == "(empty)" else v); await pg.keyboard.press("Enter"); ok(await pg.locator(CUR + ".acc-alert:visible").count() == 0, "no message: " + l, await pg.inner_text(CUR + ".acc-alert") if await pg.locator(CUR + ".acc-alert:visible").count() else "")
            return True
    m = re.match(r"\[Text Box in (.+?): (.*?); (=.+?)(?:; ([^;\"]+?))?(?:; (\d))?\]$", l)
    if m:
        await press(CUR + f".acc-dbar >> text=/^{m[1]}$/"); await press(CUR + ".acc-rb-dtext"); await pg.fill(inp + " >> nth=0", m[2]); await pg.fill(inp + " >> nth=1", m[3]); await press(okb)
        if m[4]: await pg.fill(CUR + ".acc-fpanel [data-d2=fm]", m[4]); await pg.keyboard.press("Enter")
        if m[5]: await pg.select_option(CUR + ".acc-fpanel [data-d2=p]", m[5])
        return True
    m = re.match(r"\[Calculated box (.+?): (=.+?)(?:; (.+))?\]$", l)
    if m:
        await press(CUR + ".acc-rb-fcalc"); await pg.fill(inp + " >> nth=0", m[1]); await pg.fill(inp + " >> nth=1", m[2])
        if m[3]: await pg.select_option(sel, m[3])
        await press(okb); return True
    m = re.match(r"\[Subform: (.+?); (.+?); Link = (\w+)\]$", l)
    if m:
        await press(CUR + ".acc-rb-fsub"); await pg.select_option(sel + " >> nth=0", m[1]); want = m[2].split(", ")
        for n in await names(CUR + ".acc-card .acc-option"):
            if n not in want: await press(CUR + f".acc-card .acc-option >> text=/^{n}$/")
        await pg.select_option(sel + " >> nth=1", m[3]); await press(okb); return True
    m = re.match(r"\[Button: (.+)\]$", l)
    if m: await press(CUR + ".acc-rb-fbtn"); await pg.select_option(sel, m[1]); await press(okb); return True
    m = re.match(r"\[(Form note: |Highlight box )(.+)\]$", l)
    if m:
        await press(CUR + ".acc-rb-fnote")
        if m[1][0] == "F": await pg.fill(CUR + ".acc-values", m[2])
        else: await pg.select_option(sel, m[2])
        await press(okb); return True
    m = re.match(r"\[Subform record: (.+)\]$", l)
    if m:
        for x in m[1].split(", "):
            n, v = x.split(" = "); c = CUR + f"[data-sub='{n}']"
            if await pg.locator(c).evaluate("e=>e.tagName") == "SELECT": await pg.select_option(c, v)
            else: await press(c); await pg.keyboard.press("Control+a"); await pg.keyboard.type(v)
        await press(CUR + ".acc-subadd"); return True
    return await igcse(pg, l, CUR, press, phone, ok)
