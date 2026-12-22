"""PowerPoint Basic: tests the slide editor and slide show (js/powerpoint-course.js) in Chrome, with a mouse and keyboard and with a simulated phone keyboard.
Run: python3 scripts/test_powerpoint_editor.py   (needs playwright and Google Chrome; it starts its own small web server)"""
import asyncio, functools, http.server, json, threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/test.html"
HTML = """<!DOCTYPE html><html lang="en" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>t</title><link rel="stylesheet" href="css/styles.css"></head>
<body><div class="lesson" style="max-width:none;padding:10px"><div id="m"></div><div style="height:900px"></div></div><script src="js/word-course.js"></script><script src="js/powerpoint-course.js"></script><script>
window.last="";window.pg=PowerPointCourse.buildDeck(document.getElementById("m"),{deck:DECK,edits:EDITS,onChange:function(c){window.last=c}});
window.T=function(){return pg.state().slides.map(function(s){return Object.values(s.text).join("/")}).join(" # ")+" @"+(pg.state().at+1)};
window.D=function(){return Array.from(document.querySelectorAll(".ppt-slide.is-live .wd-page")).map(function(p){return Array.from(p.children).map(function(x){return x.textContent}).join("\\n")}).join("/")};</script></body></html>"""
PHONE = "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36"
bad = n = 0
def eq(got, want, label):
    global bad, n
    n += 1
    if got != want:
        bad += 1
        print("FAIL", label, "\n   got ", repr(got), "\n   want", repr(want))
T0, C = {"layout": "title"}, lambda t="", *b: {"layout": "content", "title": t, "body": list(b)}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh(slides, w=1000, edits="", **kw):
            ph = w < 600
            c = await b.new_context(viewport={"width": w, "height": 800}, has_touch=ph, is_mobile=ph, user_agent=PHONE if ph else None)
            pg = await c.new_page()
            pg.errs = []
            pg.on("pageerror", lambda e: pg.errs.append(str(e)))
            html = HTML.replace("DECK", json.dumps({"slides": slides, **kw}).replace("</", "<\\/")).replace("EDITS", json.dumps(edits))
            await pg.route("**/test.html", lambda r: r.fulfill(body=html, content_type="text/html"))
            await pg.goto(URL)
            pg.T = lambda: pg.evaluate("T()")
            pg.k = pg.keyboard
            return pg
        box = lambda name: f".ppt-slide.is-live .ppt-box-{name}"
        msg = lambda pg: pg.inner_text(".wd-status >> nth=-1")

        # Typing in two boxes, Enter, one Undo for both, by words
        pg = await fresh([T0])
        await pg.click(box("title")); await pg.k.type("My big day"); await pg.click(box("subtitle")); await pg.k.type("By Sam Lee")
        eq(await pg.T(), "My big day/By Sam Lee @1", "two boxes")
        await pg.k.press("Control+z"); eq(await pg.T(), "My big day/By Sam  @1", "undo a word")
        for _ in range(3): await pg.k.press("Control+z")
        eq(await pg.T(), "My big / @1", "undo goes on in the other box"); eq(await pg.evaluate("document.activeElement.getAttribute('aria-label').slice(0,5)"), "Title", "the cursor goes there")
        for _ in range(4): await pg.k.press("Control+y")
        eq(await pg.T(), "My big day/By Sam Lee @1", "redo all"); eq(await pg.evaluate("D()"), "My big day/By Sam Lee", "the page shows the data")
        await pg.k.type("!"); eq(await pg.T(), "My big day/By Sam Lee! @1", "typing goes on after redo"); eq(await pg.is_disabled(".ppt-rb-redo"), True, "redo is off")
        for _ in range(5): await pg.k.press("Backspace")
        await pg.k.press("Control+z"); eq(await pg.T(), "My big day/By Sam Lee! @1", "a run of Backspace is one step")
        await pg.click(".ppt-rb-undo"); await pg.k.type("?"); eq((await pg.T()).endswith("? @1"), True, "typing goes on after the Undo button")
        # Undo in the middle of a line leaves the cursor there
        await pg.k.press("Home"); await pg.k.type("Zed "); await pg.k.press("Control+z"); await pg.k.type("Q"); eq((await pg.T()).split("/")[1][:4], "QBy ", "cursor after undo")
        eq(pg.errs, [], "errors 1")
        # New slides, bullets, thumbnails, Page keys
        pg = await fresh([T0])
        await pg.click(box("title")); await pg.k.type("Tea"); await pg.k.press("Control+m"); await pg.k.type("How to make it"); await pg.click(box("body")); await pg.k.type("Boil water"); await pg.k.press("Enter"); await pg.k.type("Add tea")
        eq(await pg.T(), "Tea/ # How to make it/Boil water\nAdd tea @2", "new slide, two points"); eq(await pg.locator(".ppt-thumb").count(), 2, "two thumbnails")
        await pg.click(".ppt-rb-new"); eq(await pg.T(), "Tea/ # How to make it/Boil water\nAdd tea # / @3", "New Slide button"); await pg.k.press("Control+z"); eq((await pg.T())[-2:], "@2", "undo a new slide")
        await pg.k.press("Control+y"); eq((await pg.T())[-2:], "@3", "redo a new slide"); await pg.k.press("PageUp"); await pg.k.press("PageUp"); eq((await pg.T())[-2:], "@1", "Page Up"); await pg.k.press("PageDown"); eq((await pg.T())[-2:], "@2", "Page Down")
        await pg.click(".ppt-thumb >> nth=0"); eq((await pg.T())[-2:], "@1", "click a thumbnail"); await pg.k.press("ArrowDown"); eq((await pg.T())[-2:], "@2", "arrow on a thumbnail"); await pg.k.press("Control+m"); eq(await pg.locator(".ppt-thumb").count(), 4, "Ctrl + M from a thumbnail")
        # Undo on another slide goes back to the slide it changes
        await pg.k.press("Control+z"); await pg.click(".ppt-thumb >> nth=0"); await pg.k.press("Control+z"); await pg.k.press("Control+z"); eq(await pg.T(), "Tea/ # How to make it/Boil water\nAdd  @2", "undo goes to the slide")
        # The slide show
        await pg.k.press("F5"); eq(await pg.inner_text(".ppt-show-n"), "1 / 2", "F5 starts at slide 1"); eq(await pg.locator(".ppt-show .ppt-prompt").count(), 0, "no prompts in the show")
        for key, want in (("ArrowRight", "2 / 2"), ("ArrowLeft", "1 / 2"), (" ", "2 / 2"), ("PageUp", "1 / 2"), ("Enter", "2 / 2"), ("n", "End"), ("Backspace", "2 / 2")): await pg.k.press(key); eq(await pg.inner_text(".ppt-show-n"), want, "show " + key)
        await pg.k.press("Escape"); await pg.wait_for_timeout(100); eq(await pg.locator(".ppt-show").count(), 0, "Esc ends it"); eq(await pg.evaluate("JSON.stringify(pg.state().shows)"), "[[1,2,2]]", "the run is kept"); eq((await pg.T())[-2:], "@2", "back on the last slide shown")
        await pg.k.press("Shift+F5"); eq(await pg.inner_text(".ppt-show-n"), "2 / 2", "Shift + F5"); await pg.click(".ppt-stage"); eq(await pg.is_visible(".ppt-show-end"), True, "end screen"); await pg.click(".ppt-stage"); await pg.wait_for_timeout(150); eq(await pg.locator(".ppt-show").count(), 0, "click to exit")
        await pg.click(".ppt-thumb >> nth=0"); await pg.click(".ppt-rb-show"); await pg.click(".ppt-show-bar >> text=Next"); await pg.click(".ppt-show-bar >> text=Back"); await pg.k.press("Tab"); await pg.k.press("Tab"); await pg.k.press("Enter"); await pg.wait_for_timeout(150); eq(await pg.locator(".ppt-show").count(), 0, "Tab to End show, Enter")
        eq(pg.errs, [], "errors 2")
        # Saved work comes back
        code = await pg.evaluate("last"); q = await fresh([T0], edits=code); eq(await q.T(), await pg.T(), "saved work comes back"); eq(await q.evaluate("pg.edits()"), code, "and is the same"); await q.evaluate("pg.setEdits('')"); eq(await q.T(), "/ @1", "reset"); eq(await q.evaluate("pg.edits()"), "", "nothing to save after reset")
        # Locks, history, tools
        pg = await fresh([{"layout": "content", "title": "Locked", "body": ["a"], "lock": ["title"]}], tools=[], history=[[C("Locked", "a", "b")]])
        await pg.click(box("title")); await pg.k.type("x"); eq(await pg.T(), "Locked/a @1", "a locked box"); eq("locked" in await msg(pg), True, "says so")
        await pg.click(".ppt-rb-undo"); eq(await pg.T(), "Locked/a\nb @1", "history"); await pg.click(box("body")); await pg.k.press("Control+m"); await pg.k.press("F5"); eq((await pg.locator(".ppt-thumb").count(), await pg.locator(".ppt-show").count()), (1, 0), "tools off")
        # Save box, AutoSave, no change to the web page
        pg = await fresh([T0], save={"folders": ["Documents", "OneDrive - School"], "name": "Presentation1"})
        await pg.click(box("title")); await pg.k.type("Hi"); await pg.k.press("Control+s"); await pg.fill(".wd-savebox input", "a/b"); await pg.click(".wd-save-ok"); eq("cannot have /" in await pg.inner_text(".wd-savebox-msg"), True, "bad name")
        await pg.fill(".wd-savebox input", "Talk.pptx"); await pg.k.press("Enter"); eq(await pg.inner_text(".wd-file"), "Talk.pptx - PowerPoint", "saved"); await pg.click(box("title")); await pg.k.type("!"); eq(await pg.inner_text(".wd-savestate"), "Changes not saved", "changes"); await pg.k.press("Control+s"); eq(await pg.inner_text(".wd-savestate"), "Saved to Documents", "saved again")
        await pg.click(".ppt-rb-saveas"); await pg.select_option(".wd-savebox select", "OneDrive - School"); await pg.click(".wd-save-ok"); await pg.click(box("title")); await pg.k.type("?"); eq("AutoSave: On" in await pg.inner_text(".wd-savestate"), True, "AutoSave"); eq(pg.errs, [], "errors 3")
        # Paste, select all, Tab leaves, clicking the empty part of a box
        pg = await fresh([C("One", "two")])
        r = await pg.locator(box("body")).bounding_box(); await pg.mouse.click(r["x"] + r["width"] - 20, r["y"] + r["height"] - 10); await pg.k.type("X"); eq(await pg.T(), "One/twoX @1", "click under the text")
        await pg.k.press("Control+a"); await pg.k.type("new"); eq(await pg.T(), "One/new @1", "select all is one box"); await pg.k.press("Tab"); eq(await pg.evaluate("document.activeElement.closest('.ppt-slide.is-live')===null"), True, "Tab leaves the last box")
        await pg.click(box("body"))
        for k in range(12): await pg.k.press("Enter"); await pg.k.type("line")
        eq("Too much text" in await pg.inner_text(".wd-statusbar >> nth=-1"), True, "too much text")
        # Screen sizes
        for w, wide, small in ((1000, True, False), (720, False, False), (390, False, True)):
            pg = await fresh([T0, C("A", "b")], w); eq(await pg.evaluate("[document.querySelector('.ppt-app').classList.contains('is-wide'),document.querySelector('.ppt-app').classList.contains('is-small')]"), [wide, small], f"layout {w}")
        # A phone: tap a box, type in the box under the slide, with a keyboard that writes whole words
        pg = await fresh([T0], 390, save={"folders": ["Documents"], "name": "P"}); cdp = await pg.context.new_cdp_session(pg)
        async def say(s):
            for i, word in enumerate(s.split(" ")):
                if i: await pg.k.type(" ")
                for j in range(1, len(word) + 1): await cdp.send("Input.imeSetComposition", {"text": word[:j], "selectionStart": j, "selectionEnd": j})
                await cdp.send("Input.insertText", {"text": word}); await pg.wait_for_timeout(20)
        await pg.tap(box("title")); eq(await pg.evaluate("getComputedStyle(document.activeElement).fontSize"), "16px", "16 px typing box"); await say("My pet cat"); eq(await pg.T(), "My pet cat/ @1", "phone typing"); eq((await pg.inner_text(box("title"))).strip(), "My pet cat", "the slide shows it")
        await cdp.send("Input.imeSetComposition", {"text": "yuo", "selectionStart": 3, "selectionEnd": 3}); await cdp.send("Input.insertText", {"text": "you"}); await pg.wait_for_timeout(30); eq(await pg.T(), "My pet catyou/ @1", "autocorrect")
        await pg.tap(".ppt-rb-undo"); eq(await pg.T(), "My pet / @1", "phone undo"); await say("dog"); eq(await pg.T(), "My pet dog/ @1", "typing after undo")
        await pg.tap(box("subtitle")); await say("By Al"); await pg.tap(".ppt-rb-new"); eq((await pg.T())[-2:], "@2", "phone new slide"); await pg.tap(box("body")); await say("Soft"); await pg.k.press("Enter"); await say("Brown"); eq(await pg.T(), "My pet dog/By Al # /Soft\nBrown @2", "phone points")
        await cdp.send("Input.imeSetComposition", {"text": "x", "selectionStart": 1, "selectionEnd": 1}); await pg.tap(".ppt-rb-show"); await pg.tap(".ppt-show-bar >> text=Next"); await pg.tap(".ppt-show-bar >> text=End show"); await pg.wait_for_timeout(200); eq(await pg.evaluate("JSON.stringify(pg.state().shows)"), "[[1,2,2]]", "phone show")
        await pg.tap(box("title")); await pg.tap(".ppt-panel-done"); eq("Tap a box" in await pg.inner_text(".ppt-panel"), True, "Done"); eq(await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), True, "nothing too wide"); eq(pg.errs, [], "errors phone")
        print(n - bad, "of", n, "passed"); await b.close()
asyncio.run(main())
raise SystemExit(1 if bad else 0)
