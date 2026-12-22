"""PowerPoint Basic: tests the slide editor and slide show (js/powerpoint-course.js) in Chrome, with a mouse and keyboard and with a simulated phone keyboard.
Run: python3 scripts/test_powerpoint_editor.py   (needs playwright and Google Chrome; it starts its own small web server)"""
import asyncio, functools, http.server, json, re, sys, threading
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
        # Section 2: move, copy and delete slides, with keys, buttons, the right-click menu and the mouse
        P4 = [{"layout": "title", "title": "A", "subtitle": "s"}, C("B", "b"), C("C", "c"), C("D", "d")]
        order = lambda pg: pg.evaluate("pg.state().slides.map(function(s){return s.text.title}).join('')+(pg.state().at+1)")
        thumb = lambda i: f".ppt-thumb >> nth={i}"
        async def drag(pg, i, x, y):   # the middle of thumbnail i to a point
            r = await pg.locator(thumb(i)).bounding_box(); await pg.mouse.move(r["x"] + r["width"] / 2, r["y"] + r["height"] / 2); await pg.mouse.down(); await pg.mouse.move(x, y, steps=8)
        pg = await fresh(P4, tools="all")
        await pg.click(thumb(1)); await pg.k.press("Control+ArrowDown"); eq(await order(pg), "ACBD3", "Ctrl + Down"); await pg.k.press("Control+ArrowUp"); await pg.k.press("Control+ArrowUp"); eq(await order(pg), "BACD1", "Ctrl + Up twice"); await pg.k.press("Control+ArrowUp"); eq("first slide" in await msg(pg), True, "already first")
        await pg.k.press("Control+Shift+ArrowDown"); eq(await order(pg), "ACDB4", "to the end"); await pg.k.press("Control+z"); eq(await order(pg), "BACD1", "undo a move goes to the slide"); await pg.k.press("Control+y"); eq(await order(pg), "ACDB4", "redo a move")
        eq((await pg.is_disabled(".ppt-rb-down"), await pg.is_disabled(".ppt-rb-up")), (True, False), "Move down is off on the last slide"); await pg.click(".ppt-rb-up"); eq(await order(pg), "ACBD3", "Move up button")
        for key in ("Control+d", "Control+Shift+d"): await pg.k.press(key)
        eq(await order(pg), "ACBBBD5", "both Duplicate keys"); await pg.click(box("title")); await pg.k.press("End"); await pg.k.type("2"); eq((await pg.T()).split(" # ")[3:5], ["B/b", "B2/b"], "a copy is a slide of its own")
        await pg.click(thumb(4)); await pg.k.press("Delete"); eq(await order(pg), "ACBBD5", "Delete key"); await pg.k.press("Delete"); eq(await order(pg), "ACBB4", "delete the last slide"); await pg.k.press("Control+z"); await pg.k.press("Control+z"); eq(await order(pg), "ACBBB2D5", "undo two deletes")
        await pg.click(thumb(3), button="right"); eq(await pg.locator(".ppt-menu-item").all_inner_texts(), ["New Slide", "Duplicate Slide", "Delete Slide", "Layout"], "right-click menu"); await pg.click("text=Delete Slide"); eq(await order(pg), "ACBB2D4", "Delete Slide in the menu"); eq(await pg.locator(".ppt-menu").count(), 0, "the menu closes")
        await pg.click(thumb(1), button="right"); await pg.k.press("ArrowDown"); await pg.k.press("Enter"); eq(await order(pg), "ACCBB2D3", "the menu with keys"); await pg.click(thumb(0), button="right"); await pg.k.press("Escape"); eq(await pg.locator(".ppt-menu").count(), 0, "Esc closes the menu"); await pg.click(thumb(0), button="right"); await pg.click(box("title")); eq(await pg.locator(".ppt-menu").count(), 0, "a click elsewhere closes it")
        await pg.click(box("title")); await pg.k.press("Control+ArrowDown"); await pg.k.press("Delete"); eq((await order(pg))[-1], "1", "in text, the keys are for the text"); eq(await pg.locator(".ppt-thumb").count(), 6, "and no slide goes"); eq(pg.errs, [], "errors S2 a")
        for w in (1000, 720):   # thumbnails in a column, then in a row
            pg = await fresh(P4, w, tools="all"); a, z = await pg.locator(thumb(0)).bounding_box(), await pg.locator(thumb(3)).bounding_box()
            await drag(pg, 0, z["x"] + z["width"] - 9, z["y"] + z["height"] - 9); eq(await pg.locator(".is-after").count(), 1, f"the line at the end {w}"); await pg.mouse.up(); eq(await order(pg), "BCDA4", f"drag to the end {w}"); await pg.wait_for_timeout(30)
            await drag(pg, 3, a["x"] + 9, a["y"] + 9); await pg.mouse.up(); eq(await order(pg), "ABCD1", f"drag to the start {w}"); await pg.wait_for_timeout(30)
            m = await pg.locator(thumb(2)).bounding_box(); await drag(pg, 0, m["x"] + 12, m["y"] + 6); await pg.mouse.up(); eq(await order(pg), "BACD2", f"drag between {w}"); await pg.wait_for_timeout(30)
            await drag(pg, 0, z["x"] + 40, z["y"] + 40); await pg.k.press("Escape"); await pg.mouse.up(); eq((await order(pg))[:4], "BACD", f"Esc stops a drag {w}"); await pg.wait_for_timeout(30); await pg.click(thumb(2)); eq((await order(pg))[-1], "3", "a click still works after a drag"); eq(pg.errs, [], "errors drag")
        # Layouts
        pg = await fresh([C("Cats", "soft", "small"), {"layout": "only", "title": "Map"}], tools="all"); lay = lambda k: f".ppt-gallery [data-lay={k}]"; now = lambda pg: pg.evaluate("(function(s){return s.lay+' '+JSON.stringify(s.text)})(pg.state().slides[pg.state().at])")
        await pg.click(".ppt-rb-layout"); eq(await pg.locator(".ppt-lay").count(), 5, "five layouts"); eq(await pg.get_attribute(lay("content"), "aria-pressed"), "true", "the layout now"); await pg.click(lay("two")); eq(await now(pg), 'two {"title":"Cats","body":"soft\\nsmall","body2":""}', "Two Content")
        await pg.click(box("body2")); await pg.k.type("loud"); eq(await pg.evaluate("document.activeElement.getAttribute('aria-label')"), "Right box. Click to add text.", "the name of the right box")
        await pg.click(".ppt-rb-layout"); await pg.click(lay("content")); eq(await now(pg), 'content {"title":"Cats","body":"soft\\nsmall","body2":"loud"}', "the extra box stays"); eq("box with words stayed" in await msg(pg), True, "and says so"); eq(await pg.locator(box("body2")).count(), 1, "it is on the slide")
        code = await pg.evaluate("last"); q = await fresh([C("Cats", "soft", "small"), {"layout": "only", "title": "Map"}], edits=code, tools="all"); eq(await now(q), await now(pg), "the extra box is saved")
        for k in ("title", "only", "section", "two"): await pg.click(".ppt-rb-layout"); await pg.click(lay(k))
        eq(await now(pg), 'two {"title":"Cats","body":"soft\\nsmall","body2":"loud"}', "no words are lost"); await pg.k.press("Control+z"); eq((await now(pg))[:7], "section", "undo a layout"); eq(await pg.evaluate("D()"), "Cats/soft\nsmall/loud", "the page after undo")
        eq(await pg.evaluate("getComputedStyle(document.querySelector('.ppt-box-body .wd-p'),'::before').content"), "none", "no dots in a Section Header")
        await pg.click(".ppt-rb-newas"); await pg.click(lay("only")); eq(await now(pg), 'only {"title":""}', "New Slide with a layout"); await pg.k.type("Plan"); await pg.k.press("Control+m"); eq((await now(pg))[:4], "only", "the next new slide has the same layout"); await pg.click(".ppt-rb-layout"); await pg.k.press("Escape"); eq(await pg.is_visible(".ppt-gallery"), False, "Esc closes the list"); eq(pg.errs, [], "errors layout")
        # Locked slides: moved and given a layout, not deleted. Section 1 slides have none of the new tools
        L = [{**C("L1", "x"), "lock": True}, {**C("L2", "y"), "lock": True}]; pg = await fresh(L, tools="all"); await pg.click(".ppt-rb-down"); await pg.click(".ppt-rb-layout"); await pg.click(lay("two")); await pg.click(thumb(1)); await pg.k.press("Delete"); eq(await order(pg), "L2L12", "a locked slide moves and stays"); q = await fresh(L, edits=await pg.evaluate("last"), tools="all"); eq(await order(q), "L2L12", "locked work comes back"); eq(await q.locator(box("body2") + ".is-locked").count(), 0, "the new box is open for typing")
        pg = await fresh(P4); eq(await pg.locator(".ppt-sliderow,.ppt-rb-layout,.ppt-rb-newas").count(), 0, "no new tools unless asked"); await pg.click(thumb(1)); await pg.k.press("Control+ArrowUp"); await pg.k.press("Delete"); await pg.k.press("Control+d"); eq((await order(pg))[:4], "ABCD", "and no new keys")
        # Slide Sorter
        for w in (1000, 720):
            pg = await fresh(P4 + [C("E"), C("F"), C("G")], w, tools="all"); await pg.click(".ppt-rb-sorter"); eq(await pg.is_visible(".ppt-desk"), False, "Slide Sorter hides the big slide"); await pg.k.press("ArrowRight"); eq((await order(pg))[-1], "2", "arrow right"); await pg.k.press("ArrowDown"); cols = int((await order(pg))[-1]) - 2; eq(cols > 1, True, "arrow down goes one row")
            a = await pg.locator(thumb(0)).bounding_box(); await drag(pg, 6, a["x"] + 9, a["y"] + 30); await pg.mouse.up(); eq(await order(pg), "GABCDEF1", f"drag in Slide Sorter {w}"); await pg.wait_for_timeout(30); await pg.k.press("Control+z"); eq((await order(pg))[:7], "ABCDEFG", "undo there"); m = await pg.locator(thumb(cols)).bounding_box(); await drag(pg, 0, m["x"] + 9, m["y"] + 30); await pg.mouse.up(); eq((await order(pg))[cols - 1], "A", "drag to the start of row 2"); await pg.wait_for_timeout(30)
            await pg.dblclick(thumb(2)); eq((await pg.is_visible(".ppt-desk"), (await order(pg))[-1]), (True, "3"), "double-click opens the slide"); await pg.click(".ppt-rb-sorter"); await pg.k.press("Enter"); eq(await pg.is_visible(".ppt-desk"), True, "Enter too"); await pg.click(".ppt-rb-sorter"); await pg.k.press("F5"); await pg.k.press("Escape"); await pg.wait_for_timeout(100); eq(await pg.evaluate("document.activeElement.className"), "ppt-thumb", "after a show the keys are back in Slide Sorter"); await pg.k.press("Control+m"); eq(await pg.locator(".ppt-thumb").count(), 8, "New Slide there"); eq(pg.errs, [], "errors sorter")
        pg = await fresh(P4, 390, tools="all"); await pg.tap(box("title")); await pg.tap(".ppt-rb-down"); eq(await order(pg), "BACD2", "phone: Move down"); await pg.tap(".ppt-rb-copy"); await pg.tap(".ppt-rb-del"); await pg.tap(".ppt-rb-layout"); await pg.tap(lay("two")); eq((await now(pg))[:3], "two", "phone: Layout"); await pg.tap(box("body2")); await pg.k.type("hi"); eq("hi" in await pg.T(), True, "phone: the right box"); await pg.tap(".ppt-rb-sorter"); await pg.tap(thumb(3)); await pg.tap(".ppt-rb-up"); eq((await order(pg))[-1], "3", "phone: Slide Sorter"); eq(await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), True, "nothing too wide with every tool"); await pg.tap(".ppt-rb-normal"); eq(pg.errs, [], "errors S2 phone")
        # Section 3: the text tools
        F = lambda pg: pg.evaluate("JSON.stringify(pg.state().slides.map(function(s){return s.fmt}))")
        css = lambda pg, sel, prop: pg.evaluate("([s,p])=>getComputedStyle(document.querySelector(s))[p]", [sel, prop])
        two = [C("Bees", "They live in hives", "They make honey", "Some are wild")]
        pg = await fresh(two, tools=["text"])
        await pg.click(".wd-rb-bold"); eq("Click a box" in await msg(pg), True, "no box chosen: a message"); eq(await F(pg), "[{}]", "and nothing changes")
        await pg.click(box("title")); await pg.wait_for_timeout(30); eq(await pg.inner_text(".ppt-rb-size"), "44", "a title is 44 pt"); await pg.click(box("body") + " .wd-p >> nth=1"); await pg.wait_for_timeout(30); eq(await pg.inner_text(".ppt-rb-size"), "28", "a point is 28 pt")
        eq([await pg.get_attribute(s, "aria-pressed") for s in (".ppt-rb-bullet", ".ppt-rb-left", ".wd-rb-bold")], ["true", "true", "false"], "the buttons show the formats")
        await pg.dblclick(box("body") + " .wd-p >> nth=1", position={"x": 34, "y": 10}); await pg.k.press("Control+b"); await pg.wait_for_timeout(30)
        eq(await F(pg), '[{"body":[[0,""],[[[4,"b"],[11,""]],""],[0,""]]}]', "Ctrl + B on a word"); eq(await msg(pg), "Bold is on.", "it says so"); eq(await pg.get_attribute(".wd-rb-bold", "aria-pressed"), "true", "Bold is pressed")
        eq(await pg.evaluate("document.querySelector('.ppt-thumb .ppt-line .wd-b').textContent"), "They", "the thumbnail has it")
        await pg.click(".ppt-rb-size"); await pg.click(".ppt-textbox .wd-opt >> text=/^40$/"); eq((await F(pg)).count("b s:40"), 1, "size 40"); eq(await msg(pg), "The size is 40 pt.", "says 40, not Word's size"); eq(await pg.inner_text(".ppt-rb-size"), "40", "the button says 40")
        w = await pg.evaluate("document.querySelector('.ppt-slide.is-live').clientWidth"); eq(abs(float((await css(pg, ".is-live .wd-s-26", "fontSize"))[:-2]) - w * 40 / 960) < 0.1, True, "40 pt is the right size on the slide")
        eq(await pg.evaluate("getSelection().toString()"), "They", "the word is still selected")
        await pg.k.press("Control+Shift+>"); eq((await F(pg)).count("b s:44"), 1, "Ctrl + Shift + >"); await pg.k.press("Control+Shift+<"); await pg.k.press("Control+Shift+<"); eq((await F(pg)).count("b s:36"), 1, "Ctrl + Shift + <")
        await pg.click(".ppt-rb-colour"); await pg.click(".ppt-textbox .wd-opt >> text='Dark Blue'"); await pg.click(".ppt-rb-font"); await pg.click(".ppt-textbox .wd-opt >> text='Georgia'"); eq("b f:georgia s:36 c:darkblue" in await F(pg), True, "font and colour"); eq(await pg.inner_text(".ppt-rb-font"), "Georgia", "the button says Georgia")
        for _ in range(6): await pg.k.press("Control+z")
        eq("b s:40" in await F(pg), False, "undo formats"); await pg.k.press("Control+z"); eq(await F(pg), "[{}]", "undo all the formats"); eq(await pg.evaluate("D()"), "Bees/They live in hives\nThey make honey\nSome are wild", "the words are the same")
        await pg.k.press("Control+y"); eq((await F(pg)).count('"b"'), 1, "redo"); eq(await pg.evaluate("document.querySelectorAll('.is-live .wd-b').length"), 1, "redo shows on the slide"); await pg.k.press("Control+z")
        # Bold with nothing selected waits for the next words
        await pg.click(box("title")); await pg.k.press("End"); await pg.k.type(" "); await pg.click(".wd-rb-bold"); await pg.k.type("buzz"); eq(await F(pg), '[{"title":[[[[5,""],[4,"b"]],""]]}]', "Bold for the next words"); eq(await pg.evaluate("pg.state().slides[0].text.title"), "Bees buzz", "and the words")
        await pg.k.press("Control+z"); await pg.k.press("Control+z"); eq(await pg.T(), "Bees/They live in hives\nThey make honey\nSome are wild @1", "one step for the typing")
        # Levels
        line2 = box("body") + " .wd-p >> nth=1"
        await pg.click(line2); await pg.k.press("Home"); await pg.k.press("Tab"); await pg.wait_for_timeout(30); eq(await F(pg), '[{"body":[[0,""],[0,"lv:1"],[0,""]]}]', "Tab"); eq(await msg(pg), "This is now a sub-bullet, at level 2.", "Tab says so"); eq(await pg.inner_text(".ppt-rb-size"), "24", "a sub-bullet is 24 pt")
        await pg.click(".ppt-rb-in"); eq("cannot move further" in await msg(pg), True, "not two levels under a main point"); await pg.k.press("Shift+Tab"); eq(await F(pg), "[{}]", "Shift + Tab")
        await pg.click(line2); await pg.click(".ppt-rb-in"); eq('"lv:1"' in await F(pg), True, "the button"); await pg.click(".ppt-rb-out"); eq(await F(pg), "[{}]", "and back"); await pg.click(".ppt-rb-out"); eq(await msg(pg), "This is a main point already.", "already")
        await pg.click(box("body") + " .wd-p >> nth=0"); await pg.k.press("Home"); await pg.k.press("Tab"); await pg.wait_for_timeout(30); eq(("The first point" in await msg(pg), await F(pg)), (True, "[{}]"), "the first point stays")
        await pg.click(line2); await pg.k.press("End"); await pg.k.press("Enter"); await pg.k.press("Tab"); await pg.k.type("In the wild too"); await pg.k.press("Enter"); await pg.k.press("Enter"); await pg.k.type("x"); eq(await F(pg), '[{"body":[[0,""],[0,""],[0,"lv:1"],[0,"lv:1"],[0,"lv:1"],[0,""]]}]', "Enter keeps the level, on an empty line too"); eq((await pg.T()).count("\n"), 5, "two new lines")
        # Bullets, alignment, spacing
        await pg.k.press("Control+a"); await pg.click(".ppt-rb-bullet"); eq((await F(pg)).count("li:none"), 5, "Bullets off (not the empty line, as in Word)"); eq(await msg(pg), "Bullets are off.", "says so"); await pg.click(".ppt-rb-bullet"); eq((await F(pg)).count("li:none"), 0, "Bullets on")
        await pg.click(box("title")); await pg.k.press("Control+e"); eq('"title":[[0,"al:center"]]' in await F(pg), True, "Ctrl + E"); await pg.k.press("Control+e"); eq('"al:center"' in await F(pg), True, "again: it stays"); eq(await css(pg, ".ppt-thumb .ppt-box-title .ppt-line", "textAlign"), "center", "thumbnail"); await pg.k.press("Control+l"); eq("al:" in await F(pg), False, "Ctrl + L")
        await pg.click(".ppt-rb-bullet"); eq("not for a title" in await msg(pg), True, "no bullets in a title")
        await pg.click(box("body") + " .wd-p >> nth=0"); await pg.k.press("Control+a"); await pg.click(".ppt-rb-line"); await pg.click(".ppt-textbox .wd-opt >> text='1.5'"); eq((await F(pg)).count("ls:1.5"), 5, "line spacing"); await pg.click(".ppt-rb-line"); eq(await pg.get_attribute(".ppt-textbox .wd-opt >> nth=1", "aria-pressed"), "true", "the menu shows 1.5"); await pg.click(".ppt-textbox .wd-opt >> nth=0"); eq("ls:" in await F(pg), False, "back to 1.0")
        await pg.click(".ppt-rb-line"); await pg.k.press("Escape"); eq(await pg.is_hidden(".ppt-textbox"), True, "Esc closes a menu"); eq(await pg.evaluate("document.activeElement.className"), "wd-page", "and goes back to the words")
        await pg.focus(".ppt-rb-size"); await pg.k.press("Enter"); await pg.k.press("Tab"); await pg.k.press("Enter"); eq("s:32" in await F(pg), True, "a menu with the keyboard")
        # Title Slide: centred without saying so
        pg = await fresh([{"layout": "title", "title": "Bees", "subtitle": "By Al"}], tools=["text"])
        await pg.click(box("title")); await pg.wait_for_timeout(30); eq(await pg.get_attribute(".ppt-rb-center", "aria-pressed"), "true", "centred"); eq(await pg.inner_text(".ppt-rb-size"), "60", "60 pt"); await pg.click(".ppt-rb-left"); eq(await F(pg), '[{"title":[[0,"al:left"]]}]', "to the left"); eq(await css(pg, ".is-live .ppt-box-title .wd-p", "textAlign"), "left", "drawn on the left"); await pg.click(".ppt-rb-center"); eq(await F(pg), "[{}]", "back")
        await pg.k.press("Tab"); eq(await pg.evaluate("document.activeElement.getAttribute('aria-label').slice(0,8)"), "Subtitle", "Tab in a title goes to the next box")
        # Saved work, layouts and copies keep formats
        fm = [{"layout": "content", "title": {"t": "Bees", "look": "b s:40"}, "body": ["One", {"t": "Two", "f": "lv:1"}, {"t": "Three", "m": [[2, "c:red"], [3, ""]]}]}]
        pg = await fresh(fm, tools=["text", "layout", "duplicate"]); start = await F(pg)
        eq(await pg.evaluate("last"), "", "nothing saved at the start"); await pg.click(".ppt-rb-copy"); eq(json.loads(await F(pg))[1], json.loads(start)[0], "a copy has the formats"); code = await pg.evaluate("last")
        await pg.click(".ppt-rb-layout"); await pg.click("[data-lay=two]"); eq(json.loads(await F(pg))[1], json.loads(start)[0], "another layout")
        pg = await fresh(fm, edits=code, tools=["text"]); eq(json.loads(await F(pg))[1], json.loads(start)[0], "saved work"); eq(pg.errs, [], "no errors")
        # The show and the page draw the same
        same = await pg.evaluate("PowerPointCourse.slideHtml(pg.state().slides[0], false) === document.querySelector('.ppt-thumb .ppt-slide').innerHTML"); eq(same, True, "one way to draw a slide")
        pos = await pg.evaluate("""() => { const f = (r, q, b) => Array.from(r.querySelectorAll(q)).map(x => { const y = x.getBoundingClientRect(), g = document.createRange(); g.selectNodeContents(x); const z = g.getBoundingClientRect(); return [(z.left - b.left) / b.width, (y.top - b.top) / b.width, z.height / b.width]; });
          const live = document.querySelector('.ppt-slide.is-live'), d = document.createElement('div'); d.className = 'ppt-slide'; d.style.width = live.clientWidth + 'px'; d.innerHTML = PowerPointCourse.slideHtml(pg.state().slides[pg.state().at], false); document.getElementById('m').appendChild(d);
          const a = f(live, '.wd-p', live.getBoundingClientRect()), c = f(d, '.ppt-line', d.getBoundingClientRect()); d.remove(); window.pp = JSON.stringify([a, c]); return Math.max(...a.flatMap((x, i) => x.map((v, k) => Math.abs(v - c[i][k])))); }"""); pos < 0.004 or print(await pg.evaluate("pp")); eq(pos < 0.004, True, f"the slide you type on looks like the finished one ({pos:.4f})")
        # Spelling
        sp = dict(tools=["text"], spell={"recieve": ["receive"], "zofia": ["sofa"], "freind": ["friend", "fiend"]})
        pg = await fresh([C("My freind Zofia", "I recieve a card"), C("Cards", "Recieve one too")], **sp)
        eq(await pg.evaluate("Array.from(document.querySelectorAll('.is-live .wd-err')).map(x=>x.textContent).join()"), "freind,Zofia,recieve", "red lines")
        await pg.click(".ppt-rb-spell"); eq(await pg.inner_text(".ppt-textbox strong"), "freind", "the first word"); await pg.click(".wd-fix >> nth=0"); eq(await pg.inner_text(".ppt-textbox strong"), "Zofia", "the next word"); await pg.click(".ppt-textbox >> text='Ignore All'"); eq(await pg.inner_text(".ppt-textbox strong"), "recieve", "and the next box")
        await pg.click(".wd-fix"); eq((await pg.inner_text(".ppt-textbox strong"), (await pg.T())[-1]), ("Recieve", "2"), "it goes to the next slide"); await pg.click(".wd-fix"); eq(await pg.T(), "My friend Zofia/I receive a card # Cards/Receive one too @2", "all fixed, with capital letters"); eq("finished" in await msg(pg), True, "it says so")
        code = await pg.evaluate("last"); eq(json.loads(code)["ig"], ["zofia"], "the ignored word is saved"); await pg.k.press("Control+z"); eq("Recieve" in await pg.T(), True, "undo"); eq(await pg.evaluate("document.querySelectorAll('.is-live .wd-err').length"), 1, "the red line is back")
        await pg.click(".is-live .wd-err", button="right"); eq(await pg.inner_text(".ppt-textbox strong"), "Recieve", "right-click"); await pg.k.press("Escape")
        await pg.click(box("title")); await pg.k.press("F7"); eq(await pg.inner_text(".ppt-textbox strong"), "Recieve", "F7")
        pg = await fresh([C("My freind Zofia", "I recieve a card"), C("Cards", "Recieve one too")], edits=code, **sp); await pg.click(".ppt-thumb >> nth=0"); eq(await pg.evaluate("document.querySelectorAll('.is-live .wd-err').length"), 0, "saved work: still ignored"); eq(pg.errs, [], "no errors")
        # A phone: the typing box
        pg = await fresh(two, w=390, tools=["text"], spell={"honey": ["money"]})
        await pg.tap(box("body")); await pg.evaluate("(()=>{const p=document.querySelectorAll('.ppt-panel .wd-p')[1].firstChild; getSelection().setBaseAndExtent(p,2,p,2)})()"); await pg.wait_for_timeout(50)
        await pg.tap(".wd-key >> text='Select word'"); await pg.tap(".wd-rb-bold"); eq(await F(pg), '[{"body":[[0,""],[[[4,"b"],[11,""]],""],[0,""]]}]', "Bold on a phone"); eq(await pg.evaluate("document.querySelectorAll('.is-live .ppt-line .wd-b').length"), 1, "the slide shows it")
        await pg.tap(".ppt-rb-size"); await pg.tap(".ppt-textbox .wd-opt >> text=/^54$/"); eq("b s:54" in await F(pg), True, "size on a phone"); eq(await pg.evaluate("getComputedStyle(document.querySelector('.ppt-panel .wd-s-48')).fontSize === getComputedStyle(document.querySelector('.ppt-panel .wd-page')).fontSize"), True, "the typing box keeps one size")
        await pg.tap(".ppt-rb-in"); eq("lv:1" in await F(pg), True, "a level on a phone"); await pg.tap(".ppt-panel .wd-err"); eq(await pg.inner_text(".ppt-textbox strong"), "honey", "tap a red line"); await pg.tap(".wd-fix"); eq("They make money" in await pg.T(), True, "fixed"); eq("b s:54" in await F(pg), True, "the format stays")
        eq(await pg.evaluate("document.documentElement.scrollWidth"), 390, "nothing is too wide"); eq(pg.errs, [], "no errors")
        # Section 4: themes, variants, theme fonts, backgrounds, Reset
        S = lambda pg: pg.evaluate("pg.state().slides.map(function(s){return s.skin}).join(' | ')")
        pick = lambda k: f".ppt-gallery [data-pick='{k}']"
        rgb = lambda h: "rgb(%d, %d, %d)" % tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
        live = ".ppt-slide.is-live"
        pg = await fresh([T0 | {"title": "Bees"}, C("Honey", "sweet"), C("Hives", "busy")], tools=["design", "new", "show", "duplicate", "reset", "text"])
        await pg.click(".ppt-rb-theme"); eq(await pg.locator(".ppt-look").count(), 4, "four themes"); eq(await pg.get_attribute(pick("plain"), "aria-pressed"), "true", "the theme now"); await pg.click(pick("harbour")); eq(await S(pg), "th:harbour | th:harbour | th:harbour", "a theme changes every slide"); eq("Every slide" in await msg(pg), True, "says so")
        eq(await pg.is_visible(".ppt-gallery"), False, "the list closes"); await pg.click(".ppt-rb-variant"); await pg.click(pick("3")); eq(await S(pg), "th:harbour v:3 | th:harbour v:3 | th:harbour v:3", "variant 3")
        # the css has the same colours as THEMES and BACKS
        wrong = await pg.evaluate("""() => { const P = PowerPointCourse, out = [], d = document.createElement('div'), hex = c => '#' + c.match(/\\d+/g).slice(0, 3).map(x => (+x).toString(16).padStart(2, '0')).join(''); document.body.appendChild(d);
          const see = (skin, want) => { d.className = 'ppt-slide' + P.skinClass(skin); d.innerHTML = '<span class="ppt-box ppt-box-title">a</span>'; const g = getComputedStyle(d), t = getComputedStyle(d.firstChild), got = [g.backgroundColor, g.color, t.color].map(hex); want.forEach((w, i) => { if (w && got[i] !== w) out.push(skin + ' ' + i + ' ' + got[i] + ' ' + w); }); };
          Object.keys(P.THEMES).forEach(k => P.THEMES[k][2].forEach((v, i) => see(P.changeSkin('', { th: k, v: i + 1 }), v.slice(1)))); Object.keys(P.BACKS).forEach(k => see('th:sunset bg:' + k, [P.BACKS[k][1]])); d.remove(); return out; }"""); eq(wrong, [], "css colours")
        low = await pg.evaluate("Object.values(PowerPointCourse.THEMES).flatMap(t => t[2].filter(v => WordCourse.contrast(v[1], v[2]) < 7 || WordCourse.contrast(v[1], v[3]) < 4.5).map(v => t[0] + v[0]))"); eq(low, [], "every variant is easy to read")
        await pg.click(".ppt-rb-new"); await pg.click(".ppt-rb-copy"); eq(await S(pg), " | ".join(["th:harbour v:3"] * 5), "new slides and copies have the theme"); await pg.click(".ppt-rb-undo"); await pg.click(".ppt-rb-undo")
        await pg.click(".ppt-thumb >> nth=1"); await pg.click(".ppt-rb-undo"); eq((await S(pg), (await pg.T())[-1]), ("th:harbour | th:harbour | th:harbour", "2"), "undo a variant stays on the slide"); await pg.click(".ppt-rb-redo")
        await pg.click(".ppt-rb-fonts"); await pg.click(pick("arial")); eq((await S(pg)).split(" | ")[1], "th:harbour v:3 fo:arial", "theme fonts"); eq((await css(pg, live + " .ppt-box-title .wd-page", "fontFamily"))[:5], "Arial", "the title has it"); await pg.click(".ppt-rb-fonts"); await pg.click(pick("georgia")); eq((await S(pg)).split(" | ")[1], "th:harbour v:3", "the usual fonts of the theme")
        # backgrounds
        await pg.click(".ppt-rb-back"); await pg.click(pick("yellow")); eq(await S(pg), "th:harbour v:3 | th:harbour v:3 bg:yellow | th:harbour v:3", "one slide"); eq(await pg.is_visible(".ppt-backs"), True, "the list stays open"); eq(await pg.evaluate("document.activeElement.dataset.pick"), "yellow", "and keeps the focus"); eq(await css(pg, live, "backgroundColor"), "rgb(255, 255, 0)", "the slide is yellow"); eq(await css(pg, ".ppt-thumb:nth-child(2) .ppt-slide", "backgroundColor"), "rgb(255, 255, 0)", "and its thumbnail"); eq(await css(pg, live + " .ppt-box-body .wd-p", "color"), "rgb(255, 255, 255)", "the text colour stays")
        res = await pg.evaluate("PowerPointCourse.runChecks([{type:'contrast',min:4.5,fail:'{got}'},{type:'background',is:'theme',fail:'{got}'},{type:'theme',is:'harbour',variant:3},{type:'theme',is:'meadow',fail:'{got}'}], pg.state()).map(x=>x.ok?'':x.message)"); eq(res, ["\u201cHoney\u201d on slide 2 is light text on a Yellow background", "Slide 2 has the colour Yellow", "", "Slide 1 has the theme Harbour"], "checks")
        await pg.click(pick("all")); eq((await S(pg)).count("bg:yellow"), 3, "Apply to All"); await pg.click(pick("none")); eq((await S(pg)).count("bg:yellow"), 2, "Reset Background: one slide"); await pg.click(pick("all")); eq("bg" in await S(pg), False, "and then all"); await pg.click(pick("close")); eq(await pg.is_visible(".ppt-gallery"), False, "Close")
        await pg.click(".ppt-rb-back"); await pg.click(pick("red")); await pg.click(pick("close")); await pg.click(".ppt-rb-theme"); await pg.click(pick("sunset")); eq((await S(pg)).split(" | ")[1], "th:sunset bg:red", "a background of its own stays with a new theme"); code = await pg.evaluate("last"); q = await fresh([T0 | {"title": "Bees"}, C("Honey", "sweet"), C("Hives", "busy")], edits=code, tools=["design"]); eq(await S(q), await S(pg), "saved work has the themes")
        # White, Automatic, the theme's font, Reset
        await pg.click(box("body")); await pg.wait_for_timeout(30); eq(await pg.inner_text(".ppt-rb-font"), "Arial (theme)", "the font of the theme"); await pg.k.press("Control+a"); await pg.click(".ppt-rb-colour"); eq(await pg.evaluate("document.querySelector('.ppt-textbox .wd-dot').style.background"), rgb("#2b1b2e"), "Automatic is the theme's colour"); await pg.click(".ppt-textbox .wd-opt >> text='White'"); eq("c:white" in await F(pg), True, "White"); eq(await css(pg, live + " .wd-c-white", "color"), "rgb(255, 255, 255)", "it is white")
        await pg.click(".ppt-rb-font"); await pg.click(".ppt-textbox .wd-opt >> text='Comic Sans MS'"); await pg.click(".wd-rb-bold"); await pg.click(".ppt-rb-in"); clean = "PowerPointCourse.runChecks([{type:'clean',fail:'{got}'}], pg.state())[0].message"; eq("has a font of its own" in await pg.evaluate(clean), True, "clean check"); await pg.click(".ppt-rb-font"); await pg.click(".ppt-textbox .wd-opt >> text='Arial (theme)'"); eq(("f:" in await F(pg), await msg(pg)), (False, "The text has the font of the theme."), "back to the theme's font")
        await pg.click(".ppt-rb-reset"); eq((await F(pg), await pg.evaluate("pg.state().slides[1].text.body"), await pg.evaluate(clean)), ("[{},{},{}]", "sweet", ""), "Reset"); eq((await S(pg)).split(" | ")[1], "th:sunset bg:red", "Reset leaves the background"); await pg.click(".ppt-rb-reset"); eq("already" in await msg(pg), True, "already"); await pg.k.press("Control+z"); eq("c:white" in await F(pg), True, "undo Reset")
        await pg.k.press("F5"); eq(await pg.evaluate("document.querySelector('.ppt-show .ppt-slide').className"), "ppt-slide is-themed ppt-th-sunset-1", "the show has the theme"); await pg.k.press("ArrowRight"); eq(await css(pg, ".ppt-show .ppt-slide", "backgroundColor"), "rgb(255, 0, 0)", "and the background"); await pg.k.press("Escape"); await pg.wait_for_timeout(100); eq(pg.errs, [], "errors S4")
        got = await pg.evaluate("""() => { const P = PowerPointCourse, st = P.startSlides({slides: [{layout: 'content', title: 'A', body: ['x'], skin: 'th:meadow bg:red'}, {layout: 'content', title: 'B', body: [{t: 'y', look: 'f:comic', f: 'lv:1'}, {t: 'z', f: 'al:center'}]}]});
          return P.parseSolution(['Slide 1', 'Title: A', '- x', 'Slide 2', 'Title: B', '-- y', '- z', 'Slide 3', 'Title: C', '[Theme: Harbour, variant 2]', '[Background of slide 1: the theme]', '[Background of slide 3: Dark Blue]', '[Fonts: Verdana and Calibri]', '[Reset slide 2]'], st).slides.map(s => s.skin + JSON.stringify(s.fmt)); }""")
        eq(got, ["th:harbour v:2 fo:verdana{}", 'th:harbour v:2 fo:verdana{"body":[[0,"lv:1"],[0,""]]}', "th:harbour v:2 bg:darkblue fo:verdana{}"], "solution lines")
        # a phone: the typing box has the colours of the slide
        pg = await fresh([C("Honey", "sweet") | {"skin": "th:harbour v:4"}], 390, tools=["design"]); await pg.tap(box("body")); eq((await css(pg, ".ppt-panel .wd-page", "backgroundColor"), await css(pg, ".ppt-panel .wd-page", "color")), (rgb("#12263a"), "rgb(255, 255, 255)"), "phone: the typing box"); await pg.k.type("er"); await pg.tap(".ppt-rb-theme"); await pg.tap(pick("meadow")); await pg.tap(".ppt-rb-back"); await pg.tap(pick("paleyellow")); eq((await S(pg), await pg.T()), ("th:meadow bg:paleyellow", "Honey/sweeter @1"), "phone: theme and background"); eq(await pg.evaluate("document.documentElement.scrollWidth"), 390, "phone: nothing too wide"); eq(pg.errs, [], "errors S4 phone")

        # Section 5: pictures. The test page has no picture files, so only places and data are tested here
        two5 = {"layout": "two", "title": "Pets", "body": ["Soft"], "body2": []}
        pics = lambda pg: pg.evaluate("pg.state().slides.map(s => s.pics.map(p => [p.pic, Math.round(p.x*10)/10, Math.round(p.y*10)/10, Math.round(p.w*10)/10, Math.round(p.h*10)/10, p.crop.map(Math.round).join('/'), p.deco ? '%' : p.alt, p.box].join(' ')).join(';')).join(' | ')")
        live5, frame = ".is-live .ppt-pic >> nth=0", ".ppt-frame"
        pg = await fresh([two5, {"layout": "only", "title": "Sky"}], tools=["picture", "layout", "duplicate", "show", "new", "reset"])
        eq(await pg.is_visible(".ppt-pichint"), True, "a hint when nothing is selected"); await pg.click(".ppt-rb-pic"); eq(await pg.locator(".ppt-pick-pic").count(), 16, "all the drawings"); await pg.click("[data-pick=cat]")
        eq(await pics(pg), "cat 18.3 5.1 12.1 12.1 0/0/0/0  body2 | ", "into the empty box"); eq(await pg.locator(".is-live .ppt-box-body2").count(), 0, "the empty box is gone"); eq(await pg.is_visible(".ppt-pictab"), True, "Picture Format shows")
        await pg.k.press("ArrowRight"); eq((await pics(pg))[:8], "cat 18.5", "an arrow key moves it"); await pg.k.press("Control+z"); eq((await pics(pg))[:8], "cat 18.3", "undo a move"); await pg.k.press("Control+y"); await pg.k.press("Control+z")
        await pg.click(".ppt-rb-layout"); await pg.click("[data-lay=content]"); eq(await pics(pg), "cat 18.3 5.1 12.1 12.1 0/0/0/0  body2 | ", "a layout without that box: the picture stays"); await pg.click(".ppt-rb-undo")
        await pg.click(frame); await pg.k.press("Delete"); eq((await pics(pg), await pg.locator(".is-live .ppt-box-body2").count()), (" | ", 1), "deleted, and the box is back"); await pg.k.press("Control+z"); eq((await pics(pg))[:3], "cat", "undo a delete"); eq(await pg.T(), "Pets/Soft # Sky @1", "the words are the same")
        await pg.click(".ppt-thumb >> nth=1"); eq(await pg.locator(frame).count(), 0, "another slide: nothing selected"); await pg.click(".ppt-rb-pic"); await pg.click("[data-pick=frog]"); eq((await pics(pg)).split(" | ")[1], "frog 12.9 6.5 8 6 0/0/0/0  ", "no empty box: the middle")
        await pg.fill(".wd-cmbox >> nth=1 >> input", "4"); await pg.k.press("Enter"); eq((await pics(pg)).split(" | ")[1], "frog 14.9 8 4 3 0/0/0/0  ", "the width box keeps the proportions"); await pg.click(".ppt-pb-reset")
        async def drag5(sel, dx, dy):
            await pg.locator(sel).scroll_into_view_if_needed(); r = await pg.locator(sel).bounding_box(); x, y = r["x"] + r["width"] / 2, r["y"] + r["height"] / 2; await pg.mouse.move(x, y); await pg.mouse.down(); await pg.mouse.move(x + dx, y + dy, steps=6); seen = await pg.locator(".ppt-guide").count(); await pg.mouse.up(); return seen
        await drag5(".ppt-h-se", 60, 45); g = (await pics(pg)).split(" | ")[1].split(); eq(abs(float(g[3]) / float(g[4]) - 8 / 6) < 0.03 and float(g[3]) > 9, True, "a corner keeps the proportions"); await drag5(".ppt-h-e", 80, 0); eq(await pg.evaluate("PowerPointCourse.isStretched(pg.state().slides[1].pics[0])"), True, "a side stretches"); await pg.click(".ppt-pb-reset"); eq(await pg.evaluate("PowerPointCourse.isStretched(pg.state().slides[1].pics[0])"), False, "Reset repairs it")
        await drag5(frame, 150, 60); at5 = float((await pics(pg)).split(" | ")[1].split()[1]); await drag5(frame, (12.94 - at5 + 0.2) * await pg.evaluate("document.querySelector('.is-live').clientWidth") / 33.87, 0); eq(abs(float((await pics(pg)).split(" | ")[1].split()[1]) - 12.94) < 0.06, True, "a smart guide: the middle of the slide")
        n5 = await pg.evaluate("document.querySelectorAll('.ppt-guide').length"); eq(n5, 0, "the lines go away")
        await pg.click(".ppt-pb-crop"); await pg.click(".ppt-crop-left"); await pg.click(".ppt-crop-left"); eq((await pics(pg)).split(" | ")[1].split()[3:6], ["7.2", "6", "10/0/0/0"], "crop buttons"); await drag5(".ppt-h-w", -300, 0); eq((await pics(pg)).split(" | ")[1].split()[5], "0/0/0/0", "a crop handle brings it back, and no more than that"); await pg.k.press("Escape"); eq(await pg.is_visible(".ppt-crop-left"), False, "Esc ends cropping"); eq(await pg.locator(frame).count(), 1, "still selected")
        await pg.click(".ppt-pb-alt"); await pg.fill(".wd-altfield textarea", "A green <frog>"); await pg.click(".ppt-alt-ok"); eq("A green <frog>" in await pics(pg), True, "alt text"); eq(await pg.get_attribute(".is-live .ppt-pic img", "alt"), "A green <frog>", "the page has it"); await pg.click(".ppt-pb-alt"); await pg.check(".wd-tick input"); await pg.click(".ppt-alt-ok"); eq((await pics(pg)).split()[-1], "%", "decorative"); eq(await pg.get_attribute(".is-live .ppt-pic img", "alt"), "", "an empty alt")
        code, was = await pg.evaluate("last"), await pics(pg); await pg.click(".ppt-rb-copy"); eq((await pics(pg)).split(" | ")[2], was.split(" | ")[1], "a copy has the picture"); await pg.k.press("F5"); eq(await pg.locator(".ppt-show .ppt-pic").count(), 1, "the show has the picture"); await pg.k.press("Escape")
        await pg.click(".ppt-thumb >> nth=1"); await pg.click(live5); await pg.click(box("title")); eq(await pg.locator(frame).count(), 0, "typing: not selected any more"); await pg.k.press("Delete"); await pg.k.press("End"); await pg.k.type("!"); eq("Sky!" in await pg.T(), True, "Delete in a text box is for text"); eq((await pics(pg)).split(" | ")[1], was.split(" | ")[1], "the picture is still there"); eq(pg.errs, [], "no errors")
        pg = await fresh([two5, {"layout": "only", "title": "Sky"}], edits=code, tools=["picture"]); eq(await pics(pg), was, "saved work"); await pg.focus(live5); await pg.k.press("Enter"); eq(await pg.evaluate("document.activeElement.className"), "ppt-frame", "Enter selects a picture"); await pg.k.press("Escape"); eq(await pg.locator(frame).count(), 0, "Esc")
        pg = await fresh([dict(two5, pics=[{"pic": "cat", "x": 20, "y": 6, "w": 6, "h": 6, "box": "body2"}])]); await pg.click(live5); eq(await pg.locator(frame).count(), 0, "no picture tools: only a picture"); eq(pg.errs, [], "no errors")
        # generate.py draws the same picture
        sys.path.insert(0, str(ROOT)); import generate
        p5 = {"pic": "dog", "x": 3, "y": 4.5, "w": 8, "h": 7, "crop": [40, 5, 10, 0], "alt": "Rex"}; num = lambda h: [round(float(x), 1) + 0 for x in re.findall(r"(-?[\d.]+)%", h)]
        eq(num(generate.ppt_pic_html(p5)), num(await pg.evaluate("p => PowerPointCourse.slideHtml(PowerPointCourse.startSlides({slides: [{layout: 'only', title: '', pics: [p]}]})[0], false).split('ppt-pic')[1]", p5)), "generate.py draws the same picture")
        eq(await pg.evaluate("Object.keys(PowerPointCourse.PICS).map(k => PowerPointCourse.PICS[k][0]).join()"), ",".join(generate.PPT_PICS.values()), "the same names in generate.py")
        pg = await fresh([two5 | {"pics": [{"pic": "cat", "x": 20, "y": 6, "w": 6, "h": 6, "box": "body2"}]}], 390, tools=["picture"]); await pg.tap(live5); await pg.tap(".ppt-pb-right"); eq((await pics(pg))[:8], "cat 20.5", "an arrow button on a phone"); await pg.tap(".ppt-pb-big"); eq((await pics(pg)).split()[3], "6.6", "Bigger"); await pg.tap(box("body")); eq((await pg.locator(frame).count(), await pg.locator(".ppt-panel .wd-page").count()), (0, 1), "a tap on a box opens the typing box"); eq(await pg.evaluate("document.documentElement.scrollWidth"), 390, "nothing is too wide"); eq(pg.errs, [], "no errors")

        print(n - bad, "of", n, "passed"); await b.close()
asyncio.run(main())
raise SystemExit(1 if bad else 0)
