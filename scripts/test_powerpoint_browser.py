"""PowerPoint Basic: does every task of the built sections by hand in Chrome (mouse and keyboard at 1280, taps at 390), tests the help ladder, saved work, Reset and
full screen, and opens every screen at four widths in light and dark. Build the site first. Run: python3 scripts/test_powerpoint_browser.py [folder for pictures]"""
import asyncio, functools, http.server, json, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B, KEY, CUR = f"http://127.0.0.1:{srv.server_port}/", "computelounge-powerpointcourse-v1", ".pc-step.is-current "
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
course = json.loads((ROOT / "content/powerpoint-course/course.json").read_text(encoding="utf-8"))
LESSONS = [les for s in course["sections"] if s.get("file") for les in json.loads((ROOT / "content/powerpoint-course" / s["file"]).read_text(encoding="utf-8"))["lessons"]]
PAGES = [les["id"] for les in LESSONS] + [f"section-{s['number']}-notes" for s in course["sections"] if s.get("notes")] + ["index"]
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
            await pg.goto(f"{B}powerpoint-course/{les}.html")
            await pg.wait_for_timeout(300)
            return pg
        async def submit(pg):
            await pg.click(CUR + ".pc-submit")
            await pg.wait_for_timeout(200)
            return await pg.locator(CUR + ".pc-result.is-pass").count() == 1
        async def by_hand(pg, st, phone):   # does what the solution says with clicks and keys
            want, extra = [], []
            for l in st["solution"]:
                if l.startswith("Slide "): want.append({})
                elif l.startswith("["): extra.append(l)
                elif l == "Right box:": want[-1]["body2"] = []
                elif l.startswith("- "): want[-1].setdefault("body2" if "body2" in want[-1] else "body", []).append(l[2:])
                elif l.startswith("Text: "): want[-1]["body"] = [l[6:]]
                else: k, v = l.split(": ", 1); want[-1][k.lower()] = [v]
            have = [{k: v if isinstance(v, list) else [v] for k, v in s.items() if k in ("title", "subtitle", "body", "body2", "layout")} for s in st["deck"]["slides"]]
            locks = [s.get("lock", []) for s in st["deck"]["slides"]]
            press = pg.tap if phone else pg.click
            thumb, tools = (lambda i: CUR + f".ppt-thumb >> nth={i}"), st["deck"].get("tools", ["new", "show"])
            title = lambda x: (x.get("title") or [""])[0]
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
            for i, w in enumerate(want):
                lay = {"Two Content": "two", "Section Header": "section", "Title Only": "only", "Title and Content": "content"}.get(w.pop("layout", [""])[0])
                if lay and [lay] != have[i]["layout"]:
                    await press(thumb(i)); await press(CUR + ".ppt-rb-layout"); await press(CUR + f".ppt-gallery [data-lay={lay}]")
                    if "subtitle" in have[i]: have[i]["body"] = have[i].pop("subtitle")[0].split("\n")
                for box, lines in w.items():
                    if [x for x in have[i].get(box, []) if x] == lines: continue
                    if await pg.get_attribute(CUR + f".ppt-thumb >> nth={i}", "aria-current") is None: await press(CUR + f".ppt-thumb >> nth={i}")
                    await press(CUR + f".ppt-slide.is-live .ppt-box-{box}")
                    await pg.keyboard.press("Control+a")
                    for k, line in enumerate(lines):
                        if k: await pg.keyboard.press("Enter")
                        await pg.keyboard.type(line)
            for l in extra:
                if l.startswith("[Go"): await press(CUR + f".ppt-thumb >> nth={int(l[:-1].split()[-1]) - 1}")
                elif l.startswith("[Run"):
                    if phone: await press(CUR + ".ppt-rb-show")
                    else: await pg.click(CUR + ".ppt-slide.is-live", position={"x": 4, "y": 4}); await pg.keyboard.press("F5")
                    for _ in want: await press(".ppt-show-bar >> text=Next")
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
                    await submit(pg2); await pg2.click(CUR + "[data-help=full]"); await pg2.click(CUR + "[data-help=copy]"); await pg2.click(CUR + "[data-help=undo]")
                    ok(not await submit(pg2), tid + ": Undo copy")
                    await pg2.click(CUR + "[data-help=copy]"); ok(await submit(pg2), tid + ": the copied solution passes"); ok(not pg2.errs, tid + ": ladder errors", pg2.errs)
                    await pg.context.close(); await pg2.context.close()
        # saved work after loading the page again, Reset, Undo reset, F5 outside the slide, full screen with a show in it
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
