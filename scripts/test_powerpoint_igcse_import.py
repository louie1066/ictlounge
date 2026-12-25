"""PowerPoint for IGCSE ICT: tests the Insert Outline box (js/powerpoint-igcse.js) in Chrome, the start page with its quiz, and the progress of the course.
Build the site first. Run: python3 scripts/test_powerpoint_igcse_import.py [folder for pictures]"""
import asyncio, functools, http.server, json, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B, KEY, CUR = f"http://127.0.0.1:{srv.server_port}/", "computelounge-powerpointcourse2-v1", ".pc-step.is-current "
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
bad = n = 0
def ok(good, label, extra=""):
    global bad, n
    n += 1
    if not good: bad += 1; print("FAIL", label, extra)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def page(w, les, step=0, theme="light"):
            c = await b.new_context(viewport={"width": w, "height": 900}, has_touch=w < 768, is_mobile=w < 768)
            pr = json.dumps({"done": {}, "reached": {les: step}, "code": {}, "last": "", "help": {}})
            await c.add_init_script(f"if(!sessionStorage.s){{sessionStorage.s=1;localStorage.setItem('fixwise-theme','{theme}');localStorage.setItem('{KEY}',{json.dumps(pr)})}}")
            pg = await c.new_page(); pg.errs = []; pg.on("pageerror", lambda e: pg.errs.append(str(e)))
            await pg.goto(f"{B}powerpoint-igcse/{les}.html"); await pg.wait_for_timeout(300)
            return pg
        shot = lambda pg, name, sel=None: (pg.locator(sel).first.screenshot(path=SHOTS / f"{name}.png") if sel else pg.screenshot(path=SHOTS / f"{name}.png")) if SHOTS else asyncio.sleep(0)
        thumbs = lambda pg: pg.locator(CUR + ".ppt-thumb").count()
        async def box(pg): await pg.click(CUR + ".ppt-rb-newas"); await pg.click(CUR + ".ppt-fromoutline")
        for theme, w in (("light", 1280), ("dark", 390), ("light", 768), ("dark", 1024)):
            pg = await page(w, "slides-from-outline", 0, theme)
            await box(pg)
            ok(await pg.is_visible(CUR + ".wd-savebox:not(.wd-toolbox)") and not await pg.is_visible(CUR + ".ppt-gallery"), f"{w}: the box opens and the list closes")
            ok(await pg.evaluate("document.activeElement.getAttribute('data-file')") == "tides.txt", f"{w}: the first file has the focus")
            await pg.click(CUR + ".ppt-file-ok"); ok("Choose a file" in await pg.inner_text(CUR + ".wd-savebox-msg"), f"{w}: Insert needs a file")
            await pg.click(CUR + "[data-file='tides.txt']"); ok(await pg.locator(CUR + ".wd-savebox .ppt-file li").count() == 6, f"{w}: the lines of the file show")
            await shot(pg, f"import-{w}-{theme}", CUR + ".wd-app")
            await pg.keyboard.press("Escape"); ok(not await pg.is_visible(CUR + ".wd-savebox:not(.wd-toolbox)") and await thumbs(pg) == 1, f"{w}: Esc closes it")
            await box(pg); await pg.click(CUR + "[data-file='tides.txt']"); await pg.click(CUR + ".ppt-file-ok"); await pg.wait_for_timeout(80)
            ok(await thumbs(pg) == 3, f"{w}: two slides came in"); ok(await pg.locator(CUR + ".ppt-thumb >> nth=1 >> .ppt-lv-1").count() == 1, f"{w}: two tabs make a sub-bullet")
            ok("2 slides came in" in " ".join(await pg.locator(CUR + "[role=status]").all_inner_texts()), f"{w}: the message", await pg.locator(CUR + "[role=status]").all_inner_texts())
            await shot(pg, f"after-{w}-{theme}", CUR + ".wd-app")
            await pg.click(CUR + ".ppt-rb-undo"); ok(await thumbs(pg) == 1, f"{w}: Undo takes the whole import back"); await pg.click(CUR + ".ppt-rb-redo"); ok(await thumbs(pg) == 3, f"{w}: Redo")
            ok(not pg.errs, f"{w}: script errors", pg.errs); await pg.context.close()
        # an .rtf with blue headings: Reset takes the colour away
        pg = await page(1280, "fix-layouts-and-bullet-levels", 3); await box(pg); await pg.click(CUR + "[data-file='camp.rtf']"); await shot(pg, "rtf", CUR + ".wd-app"); await pg.click(CUR + ".ppt-file-ok")
        blue = lambda: pg.locator(CUR + ".ppt-thumb >> nth=1 >> .wd-c-blue").count()
        ok(await blue() > 0, "the headings bring their colour"); await pg.click(CUR + ".ppt-rb-reset"); ok(await blue() == 0, "Reset takes it away"); ok(not pg.errs, "script errors", pg.errs); await pg.context.close()
        # an import is kept after a reload
        pg = await page(1280, "section-1-quiz-and-exam-task", 9); await box(pg); await pg.click(CUR + "[data-file='night-sky-club.txt']"); await pg.click(CUR + ".ppt-file-ok"); await pg.wait_for_timeout(1200); await pg.reload(); await pg.wait_for_timeout(300)
        ok(await thumbs(pg) == 7, "the slides are back after a reload"); ok(await pg.evaluate("localStorage.getItem('computelounge-powerpointcourse-v1')") is None, "PowerPoint Basic progress is not touched"); await pg.context.close()
        # the start page: the quiz, its links, and the pages that point to the course
        for w, theme in ((1280, "light"), (390, "dark")):
            pg = await page(w, "index", 0, theme); await shot(pg, f"index-{w}-{theme}"); await pg.click(".xl-selfcheck summary"); ok(await pg.locator(".xl-sc-q").count() == 8, "eight questions")
            for q in await pg.locator(".xl-sc-q").all(): await q.locator(".quiz-option:not(:has(input[value='" + await q.get_attribute("data-answer") + "']))").first.click()
            await pg.click("[data-xl-sc-check]"); ok("0 out of 8" in await pg.inner_text(".xl-sc-result"), "every answer is wrong"); fb = await pg.inner_text(".xl-sc-fb >> nth=0"); ok("in PowerPoint Basic" in fb, "the review link names the course", fb)
            for a in await pg.locator(".xl-sc-fb a, .xl-know a").evaluate_all("l => l.map(a => a.href)"): ok((ROOT / "build" / a.split("#")[0][len(B):]).exists(), "a link that goes nowhere", a)
            await pg.locator(".xl-sc-q").first.scroll_into_view_if_needed(); await shot(pg, f"quiz-{w}-{theme}")
            await pg.evaluate("document.querySelector('#section-1, .pc-section')?.scrollIntoView()"); await pg.wait_for_timeout(200); await shot(pg, f"sections-{w}-{theme}"); ok(not pg.errs, "script errors", pg.errs); await pg.context.close()
        for path in ("index.html", "igcse-ict/presentations.html", "powerpoint-course/final-quiz-and-project.html"): ok("powerpoint-igcse/\"" in (ROOT / "build" / path).read_text(encoding="utf-8").split("<main", 1)[1], "no link on " + path)
        ok("js/powerpoint-igcse.js" not in (ROOT / "build/powerpoint-course/slide-layouts.html").read_text(encoding="utf-8"), "PowerPoint Basic does not load the second file")
        for f in ("section-1-practice.pptx", "section-1-model-answer.pptx", "toy-swap.rtf", "night-sky-club.txt"): ok(f in (ROOT / "build/powerpoint-igcse/section-1-quiz-and-exam-task.html").read_text(encoding="utf-8") and (ROOT / "build/files/powerpoint-igcse" / f).exists(), "practice file " + f)
        print(n - bad, "of", n, "passed"); await b.close()
asyncio.run(main())
raise SystemExit(1 if bad else 0)
