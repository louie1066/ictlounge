"""Tests the timings, Set Up Slide Show, the looping show and the Print pane of PowerPoint for IGCSE ICT (part 7 of js/powerpoint-igcse.js) in Chrome, on a computer and on a phone. Run: python3 scripts/test_powerpoint_igcse_show.py"""
import asyncio
import json
import sys
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
OUT = Path("/tmp/proto")
OUT.mkdir(exist_ok=True)
S = lambda t, *b, **k: {"layout": "content", "title": t, "body": list(b), **k}   # noqa: E731
DECK = {"slides": [{"layout": "title", "title": "One", "subtitle": "First"}, S("Two", "Point a", "Point b", notes="Say hello"), S("Three", "Secret", hidden=True), S("Four", "Point c")], "tools": ["show", "trans", "tdur", "tall", "ttime", "setup", "print", "hide", "notes"], "paper": {"o": "l"}}
bad = n = 0


def ok(good, what, extra=""):
    global bad, n
    n += 1
    if not good:
        bad += 1
        print("FAIL", what, extra)


PAGE = lambda th: f'''<!doctype html><html data-theme="{th}"><meta name=viewport content="width=device-width"><base href="file://{ROOT}/powerpoint-igcse/"><link rel=stylesheet href="../css/styles.css"><body class="lesson"><main class="lesson" style="padding:12px;max-width:1000px;margin:auto"><div id=m></div></main>
<script src="../js/word-course.js"></script><script src="../js/powerpoint-igcse.js"></script><script src="../js/powerpoint-course.js"></script>
<script>window.D={json.dumps(DECK)};window.ED="";window.go=function(e){{m.innerHTML="";window.E=PowerPointCourse.buildDeck(m,{{deck:D,edits:e,onChange:function(x){{ED=x}}}})}};go("")</script>'''   # noqa: E731


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        for w, th in ((1280, "light"), (1280, "dark"), (390, "light")):
            phone = w < 768
            c = await b.new_context(viewport={"width": w, "height": 900}, has_touch=phone, is_mobile=phone)
            pg = await c.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            (OUT / "s.html").write_text(PAGE(th), encoding="utf-8")
            await pg.goto("file:///tmp/proto/s.html")
            press = pg.tap if phone else pg.click
            says = lambda: pg.evaluate("[...document.querySelectorAll('.wd-status')].filter(x=>!x.closest('.ppt-ed')).map(x=>x.textContent).join('')")   # noqa: E731

            async def check(kind, **x):
                r = await pg.evaluate("c=>PowerPointCourse.runChecks([c],E.state())[0]", {"type": kind, "label": "x", "fail": "{got}", **x})
                return "" if r["ok"] else r["message"]
            slide = lambda k: press(f".ppt-thumb >> nth={k - 1}")   # noqa: E731
            N = lambda: pg.inner_text(".ppt-show-n")   # noqa: E731
            # timings
            ok("no time in After" in await check("timing", after=1), f"{w} no time", await check("timing", after=1))
            await press(".ppt-t-after"); ok(await pg.input_value(".ppt-t-secs") == "00:00" and await pg.evaluate("document.activeElement.className") == "ppt-t-secs", f"{w} After opens the box")
            await pg.keyboard.type("abc"); await pg.keyboard.press("Enter"); ok("Type the seconds" in await says(), f"{w} no number", await says())
            await pg.fill(".ppt-t-secs", "1"); await pg.keyboard.press("Enter"); ok(await pg.input_value(".ppt-t-secs") == "00:01", f"{w} 1 is 00:01")
            await press(".ppt-t-click"); ok(await check("timing", slides=[1], after=1, click=False) == "", f"{w} slide 1", await check("timing", slides=[1], after=1, click=False))
            ok("Slide 2 has no time" in await check("timing", after=1), f"{w} slide 2")
            await press(".ppt-mb-tall"); ok(await check("timing", after=1, click=False) == "", f"{w} Apply To All", await says())
            ok(await pg.locator(".ppt-thumb-time").count() == 4, f"{w} the times are under the slides")
            await press(".ppt-rb-undo"); ok("Slide 2" in await check("timing", after=1), f"{w} Undo"); await press(".ppt-rb-redo")
            await slide(2); await pg.fill(".ppt-t-secs", "1:05"); await pg.keyboard.press("Enter"); ok("changes after 65 seconds" in await check("timing", after=1), f"{w} minutes", await check("timing", after=1))
            await pg.fill(".ppt-t-secs", "0:01"); await pg.keyboard.press("Enter")
            # the box
            ok("does not loop" in await check("setup", loop=True), f"{w} no loop")
            await press(".ppt-rb-setup"); ok(await pg.is_checked("[data-set=speaker]") and await pg.is_checked("[data-set=auto]"), f"{w} the start of the box")
            await press("[data-set=kiosk]"); ok(await pg.is_checked("[data-set=loop]") and await pg.is_disabled("[data-set=loop]"), f"{w} a kiosk loops")
            await pg.screenshot(path=str(OUT / f"setup-{w}-{th}.png"))
            await press("[data-set=speaker]"); await press(".ppt-setup-ok"); ok(await check("setup", loop=True, **{"is": "speaker"}, auto=True) == "" and await pg.get_attribute(".ppt-rb-setup", "aria-expanded") == "false", f"{w} speaker with a loop", await says())
            # the loop: slide 3 is hidden
            ok("not seen" in await check("setup", seen=True), f"{w} not seen")
            await slide(1); await press(".ppt-rb-show"); await pg.wait_for_timeout(300); await press(".ppt-stage"); ok("On Mouse Click is off" in await pg.inner_text(".ppt-show-note") and await N() == "1 / 4", f"{w} a click does nothing")
            await pg.wait_for_timeout(1000); ok(await N() == "2 / 4", f"{w} slide 2 came by itself", await N())
            await press(".ppt-show-pause"); await pg.wait_for_timeout(1300); ok(await N() == "2 / 4", f"{w} Pause"); await press(".ppt-show-pause"); await pg.wait_for_timeout(1300); ok(await N() == "4 / 4", f"{w} the hidden slide is left out", await N())
            await pg.wait_for_timeout(1000); ok(await N() == "1 / 4", f"{w} it starts again", await N())
            await pg.keyboard.press("ArrowRight"); ok(await N() == "2 / 4", f"{w} a key works")
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(700); ok(await check("setup", seen=True) == "", f"{w} seen")
            # a slide with no time stops the loop
            await slide(2); await press(".ppt-t-after"); await press(".ppt-rb-here"); await pg.wait_for_timeout(1500); ok(await N() == "2 / 4" and "no time in After" in await pg.inner_text(".ppt-show-note"), f"{w} it stops at a slide with no time", await pg.inner_text(".ppt-show-note")); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(700)
            # kiosk, then Manually
            await press(".ppt-rb-setup"); await press("[data-set=kiosk]"); await press(".ppt-setup-ok"); await slide(2); await press(".ppt-rb-here"); await press(".ppt-stage"); await pg.keyboard.press("ArrowRight"); ok(await N() == "2 / 4" and not await pg.is_visible(".ppt-show-btn >> text=Next"), f"{w} a kiosk takes no clicks or keys", await N()); await press(".ppt-show-stop"); await pg.wait_for_timeout(700)
            await press(".ppt-rb-setup"); await press("[data-set=speaker]"); await press("[data-set=man]"); await press("[data-set=loop]"); await press(".ppt-setup-ok"); ok(await check("setup", loop=False, auto=False) == "", f"{w} Manually", await check("setup", loop=False, auto=False))
            await slide(1); await press(".ppt-rb-show"); await pg.wait_for_timeout(1300); ok(await N() == "1 / 4", f"{w} Manually: it waits"); await pg.keyboard.press("End"); await pg.keyboard.press("ArrowRight"); ok(await N() == "End", f"{w} no loop: the end", await N()); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(700)
            # print
            opt = lambda k, v: pg.select_option(f"[data-paper={k}]", v)   # noqa: E731
            cnt = lambda: pg.inner_text(".ppt-paper-move span")   # noqa: E731
            await press(".ppt-rb-print"); ok(await cnt() == "Page 1 of 4: slide 1" and not await pg.is_visible("[data-paper=o]"), f"{w} full pages", await cnt())
            await opt("l", "h2"); ok(await cnt() == "Page 1 of 2: slides 1 and 2" and await pg.input_value("[data-paper=o]") == "l", f"{w} two to a page", await cnt())
            await press(".ppt-print-ok"); ok("in Landscape" in await check("printout", **{"is": "h2"}, portrait=True), f"{w} landscape")
            await opt("o", "p"); await press(".ppt-print-ok"); ok("Slide 3 is on the paper too" in await check("printout", **{"is": "h2"}, portrait=True, slides=[1, 2, 4]), f"{w} the hidden slide", await check("printout", **{"is": "h2"}, portrait=True, slides=[1, 2, 4]))
            await pg.locator(".ppt-ppane").screenshot(path=str(OUT / f"print-{w}-{th}.png"))
            await press("[data-paper=hd]"); await press("[aria-label='Next page']"); ok(await cnt() == "Page 2 of 2: slide 4", f"{w} without the hidden slide", await cnt()); await press(".ppt-print-ok"); ok(await check("printout", **{"is": "h2"}, portrait=True, slides=[1, 2, 4]) == "", f"{w} the handout")
            await pg.fill("[data-paper=r]", "x"); ok("Type numbers" in await pg.inner_text(".ppt-ppane .wd-savebox-msg") and await pg.is_disabled(".ppt-print-ok"), f"{w} a wrong range")
            await pg.fill("[data-paper=r]", "1,2-4"); ok(await pg.input_value("[data-paper=w]") == "range" and "slides 1 and 2" in await cnt(), f"{w} a range", await cnt())
            await opt("l", "notes"); await pg.fill("[data-paper=r]", "2"); ok(await cnt() == "Page 1 of 1: slide 2 and its notes", f"{w} notes", await cnt()); await press(".ppt-print-ok"); ok(await check("printout", **{"is": "notes"}, portrait=True, slides=[2]) == "" and await check("saynotes", slide=2, **{"is": "Say hello"}) == "", f"{w} notes page")
            ok("needs" in await check("saynotes", slide=2, **{"is": "Say Hello"}) or await check("saynotes", slide=2, **{"is": "Say Hello"}), f"{w} exact notes")
            for k in ("full", "h3", "h4", "h6"):
                for o in ("p", "l"):
                    await opt("w", "all"); await opt("l", k)
                    if k != "full": await opt("o", o)
                    ok(await pg.evaluate("()=>{const p=document.querySelector('.ppt-paper'),r=p.getBoundingClientRect();return [...p.querySelectorAll('.ppt-slide')].every(e=>{const q=e.getBoundingClientRect();return q.left>=r.left&&q.right<=r.right+1&&q.top>=r.top&&q.bottom<=r.bottom+1})}"), f"{w} {k} {o} fits on the paper")
                    ok(await pg.evaluate("()=>{const r=[...document.querySelectorAll('.ppt-paper .ppt-slide')].map(e=>e.getBoundingClientRect());return r.every((a,i)=>r.every((b,j)=>i===j||a.right<=b.left+1||b.right<=a.left+1||a.bottom<=b.top+1||b.bottom<=a.top+1))}"), f"{w} {k} {o} no slide on another")
                    if w == 1280 and th == "light": await pg.locator(".ppt-paper").screenshot(path=str(OUT / f"paper-{k}-{o}.png"))
            await press(".ppt-ppane >> text=Close")
            ok(await pg.evaluate("()=>{let a=ED,f=()=>JSON.stringify([E.state().slides.map(s=>[s.mov,s.ex]),E.state().did]),x=f();go(a);return f()===x&&E.edits()===a}"), f"{w} saved work")
            ok(await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), f"{w} no sideways scrolling")
            await pg.screenshot(path=str(OUT / f"times-{w}-{th}.png"), full_page=True)
            ok(not errs, f"{w} errors", errs)
            await c.close()
        await b.close()
    print(n, "checks,", bad, "failed")
    sys.exit(1 if bad else 0)

asyncio.run(main())
