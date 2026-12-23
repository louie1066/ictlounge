"""Access Basic: does every task of the built sections by hand in Chrome (mouse and keyboard at 1280, taps at 390), tests the help ladder, saved work, Reset, full screen and
the notes, and opens every screen at four widths in light and dark. Build the site first. Run: python3 scripts/test_access_browser.py [folder for pictures] [section numbers]"""
import asyncio, functools, http.server, json, re, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B, KEY, CUR = f"http://127.0.0.1:{srv.server_port}/", "computelounge-accesscourse-v1", ".pc-step.is-current "
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
C = ROOT / "content/access-course"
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
            await pg.goto(f"{B}access-course/{les}.html"); await pg.wait_for_timeout(250)
            return pg
        async def submit(pg):
            await pg.click(CUR + ".pc-submit"); await pg.wait_for_timeout(150)
            return await pg.locator(CUR + ".pc-result.is-pass").count() == 1
        async def by_hand(pg, st, phone):   # does what the solution says with clicks and keys
            press = pg.tap if phone else pg.click
            async def cell(row, field):
                f = await pg.evaluate("([c,n])=>[...document.querySelectorAll(c+' .acc-grid thead th')].slice(1).findIndex(x=>x.textContent===n)", [CUR.strip(), field])
                return CUR + f".acc-grid tbody tr:nth-child({row}) [data-f='{f}']"
            async def put(row, pairs):
                for x in re.split(r", (?=\w+ = )", pairs):
                    field, v = x.split(" = "); c = await cell(row, field)
                    if await pg.get_attribute(c, "type") == "checkbox":
                        if await pg.is_checked(c) != (v == "Yes"): await press(c)
                    else:
                        await press(c); await pg.keyboard.press("Control+a"); await pg.keyboard.type(v)
            for l in st["solution"]:
                m = re.match(r"\[Open (.+)\]", l)
                if m:
                    if phone and await pg.locator(CUR + ".is-shut").count(): await pg.tap(CUR + ".acc-sidehead")
                    o = pg.locator(CUR + ".acc-obj", has_text=re.compile(f"^{re.escape(m[1])}$")); await (o.tap() if phone else o.dblclick()); continue
                m = re.match(r"\[Go to record (\d+)", l)
                if m: await pg.fill(CUR + ".acc-recbox", m[1]); await pg.keyboard.press("Enter"); continue
                m = re.match(r"Record (\d+)(?: \(.+?\))?: (.+)", l)
                if m: await put(int(m[1]), m[2]); continue
                m = re.match(r"New record: (.+)", l)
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
        for w in (1280, 390):
            for les in LESSONS:
                for i, st in enumerate(les["steps"]):
                    if st["type"] != "code": continue
                    tid = f"{les['id']}-{i + 1} at {w}"
                    pg = await page(w, "light", les["id"], i)
                    ok(not await submit(pg), tid + ": the start fails")
                    await by_hand(pg, st, w < 768)
                    ok(await submit(pg), tid + ": passes by hand", " ; ".join(await pg.locator(CUR + ".pc-check-msg").all_inner_texts()))
                    if SHOTS and st.get("project"): await pg.screenshot(path=SHOTS / f"project-{w}.png", full_page=True)
                    ok(await pg.evaluate(f"!!JSON.parse(localStorage.getItem('{KEY}')).code['{les['id']}-{i + 1}']"), tid + ": the work is kept")
                    await pg.reload(); await pg.wait_for_timeout(250); await pg.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))", i); ok(await submit(pg), tid + ": saved work passes after a reload")
                    ok(not pg.errs, tid + ": script errors", pg.errs)
                    pg2 = await page(w, "light", les["id"], i)   # the help ladder: full solution, copy it, undo the copy, copy again, Submit
                    await submit(pg2); await pg2.click(CUR + "[data-help=full]"); await pg2.click(CUR + "[data-help=copy]"); await pg2.click(CUR + "[data-help=undo]")
                    ok(not await submit(pg2), tid + ": Undo copy")
                    await pg2.click(CUR + "[data-help=copy]"); ok(await submit(pg2), tid + ": the copied solution passes"); ok(not pg2.errs, tid + ": ladder errors", pg2.errs)
                    await pg.context.close(); await pg2.context.close()
        # Reset, Undo reset, a wrong value with Submit, full screen with Esc
        les = next(x for x in LESSONS); i = next(k for k, s in enumerate(les["steps"]) if s["type"] == "code")
        pg = await page(1280, "light", les["id"], i); one = CUR + ".acc-grid tbody tr:nth-child(1) [data-f='1']"; was = await pg.input_value(one)
        await pg.click(one); await pg.keyboard.press("End"); await pg.keyboard.type("zz"); await pg.keyboard.press("ArrowDown")
        await pg.click(CUR + ".pc-reset-row button >> nth=1"); ok(await pg.input_value(one) == was, "Reset database"); await pg.click(CUR + ".pc-reset-row button >> nth=0"); ok(await pg.input_value(one) == was + "zz", "Undo reset")
        age = CUR + ".acc-grid tbody tr:nth-child(1) [data-f='3']"; await pg.click(age); await pg.keyboard.type("x"); await pg.click(CUR + ".pc-submit"); await pg.wait_for_timeout(100); ok("numbers" in await pg.inner_text(CUR + ".wd-status") and await pg.locator(CUR + ".pc-result:visible").count() == 0, "Submit stops at a value of the wrong type")
        await pg.keyboard.press("Escape"); await pg.click(CUR + ".hc-fullbtn"); await pg.wait_for_timeout(200)
        if SHOTS: await pg.screenshot(path=SHOTS / "full.png")
        await pg.click(age); await pg.keyboard.type("8"); await pg.keyboard.press("Escape"); ok(await pg.locator(".acc-full").count() == 1 and await pg.input_value(age) != "8", "Esc in full screen undoes the field and stays"); r = await pg.locator(CUR + ".pc-submit").bounding_box(); ok(r["y"] + r["height"] <= 900, "full screen: Submit is on the screen", r); await pg.context.close()
        # every screen, four widths, light and dark
        for theme in ("light", "dark"):
            for w in (390, 768, 1024, 1280):
                for les in PAGES:
                    pg = await page(w, theme, les, 0); steps = await pg.locator(".pc-step").count()
                    for k in range(max(1, steps)):
                        if steps: await pg.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))", k); await pg.wait_for_timeout(50)
                        over = await pg.evaluate("()=>{const e=document.documentElement;let m=e.scrollWidth-e.clientWidth;document.querySelectorAll('.pc-step.is-current .pc-code,.pc-step.is-current .wd-ribbon,.pc-step.is-current .acc-app,.pc-step.is-current .acc-recbar,.pc-step.is-current .acc-sidelist,.acc-recbar').forEach(x=>{if(x.offsetWidth)m=Math.max(m,x.scrollWidth-x.clientWidth-1)});return m}")
                        ok(over <= 1, f"too wide: {les} step {k + 1} at {w} {theme}", over)
                        cut = await pg.evaluate("()=>[...document.querySelectorAll('.acc-grid .acc-cell,.acc-grid thead th')].filter(c=>c.offsetWidth&&c.scrollWidth>c.clientWidth+1).map(c=>c.value||c.textContent)")
                        ok(not cut, f"cut-off words: {les} step {k + 1} at {w}", cut)
                        if SHOTS and ((w, theme) in ((390, "light"), (1280, "dark"), (768, "light"))) and steps: await pg.screenshot(path=SHOTS / f"{les}-{k + 1}-{w}-{theme}.png", full_page=True)
                    if SHOTS and not steps and w in (390, 1280): await pg.screenshot(path=SHOTS / f"{les}-{w}-{theme}.png", full_page=True)
                    imgs = await pg.evaluate("async()=>{const l=[...document.querySelectorAll('.pc-step img,.pc-notes img,.pc-section img')];l.forEach(i=>i.loading='eager');await Promise.all(l.map(i=>i.decode().catch(()=>0)));return l.filter(i=>!i.naturalWidth).map(i=>i.src)}"); ok(not imgs, f"pictures: {les}", imgs)
                    ok(not pg.errs, f"script errors: {les} at {w}", pg.errs)
                    await pg.context.close()
        print(n - bad, "of", n, "passed"); await b.close()
asyncio.run(main())
raise SystemExit(1 if bad else 0)
