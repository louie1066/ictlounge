"""PowerPoint for IGCSE ICT Section 3: exact size and position, lines, arrows, callouts, symbols, table shading and alt text, in Chrome, on a test page of its own.
Run: python3 scripts/test_powerpoint_igcse_shapes.py"""
import asyncio, json, sys
from pathlib import Path

from playwright.async_api import async_playwright

R = str(Path(__file__).resolve().parent.parent) + "/"
sys.path.insert(0, R)
sys.argv = sys.argv[:1]
import generate  # noqa: E402
OUT = Path("/tmp/proto")   # the test page and the pictures go here
OUT.mkdir(exist_ok=True)
DECK = {"slides": [{"layout": "content", "title": "Meet the octopus", "body": ["The water is about 15 C"]}, {"layout": "only", "title": "Times"}],
        "tools": ["pic", "exact", "shape", "textbox", "outline", "fill", "arrows", "symbol", "tables", "tshade", "tvalign", "alt", "show"], "pics": ["octopus", "penguin"], "shapes": ["line", "arrow", "crect", "cround", "coval", "rect"]}
PAGE = lambda th: f'''<!doctype html><html data-theme="{th}"><meta name=viewport content="width=device-width"><base href="file://{R}powerpoint-igcse/"><link rel=stylesheet href="../css/styles.css"><body class="lesson"><main class="lesson" style="padding:12px;max-width:1000px;margin:auto"><div id=m></div></main>
<script src="../js/word-course.js"></script><script src="../js/powerpoint-igcse.js"></script><script src="../js/powerpoint-course.js"></script>
<script>window.D={json.dumps(DECK)};window.ED="";window.go=function(e){{m.innerHTML="";window.E=PowerPointCourse.buildDeck(m,{{deck:D,edits:e,onChange:function(x){{ED=x}}}})}};go("")</script>'''   # noqa: E731
OLDER = {"layout": "only", "title": "x", "pics": [
    {"shape": "line", "id": 1, "x": 2, "y": 5, "w": 10, "h": 0, "line": "blue", "wt": 3}, {"shape": "arrow", "id": 2, "x": 2, "y": 6, "w": 5, "h": 4, "line": "darkred", "wt": 3, "fx": True}, {"shape": "arrow", "id": 3, "x": 8, "y": 6, "w": 0, "h": 4, "line": "red", "wt": 1, "fy": True, "hd": "start", "alt": "Look <here>"},
    *[{"shape": k, "id": 10 + i * 4 + j, "x": 12 + j * 5, "y": 6 + i * 4, "w": 4, "h": 3, "text": "Hi", "fill": "paleyellow", "line": "deep", "wt": 1.5, "tc": "black", "tx": t[0], "ty": t[1]} for i, k in enumerate(("crect", "cround", "coval")) for j, t in enumerate(((0.2, 1.4), (1.3, 0.8), (0.7, -0.4), (-0.3, 0.2)))],
    {"table": [["A", "B"], ["1", "2"]], "id": 40, "x": 2, "y": 12, "w": 8, "alt": "Two things", "sh": [["", "darkblue"], ["paleyellow", ""]], "va": [["m", "b"], ["", "m"]]}]}
bad = n = 0


def ok(good, what, extra=""):
    global bad, n
    n += 1
    if not good:
        bad += 1
        print("FAIL", what, extra)


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        for w, th in ((1280, "light"), (1024, "dark"), (768, "light"), (390, "dark"), (390, "light")):
            phone = w < 768
            c = await b.new_context(viewport={"width": w, "height": 900}, has_touch=phone, is_mobile=phone)
            pg = await c.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            (OUT / "s.html").write_text(PAGE(th), encoding="utf-8")
            await pg.goto("file:///tmp/proto/s.html")
            press = pg.tap if phone else pg.click
            pics = lambda i=0: pg.evaluate("i=>PowerPointCourse.readEdits(ED,PowerPointCourse.startSlides(D)).slides[i].pics", i)   # noqa: E731
            check = lambda *cs: pg.evaluate("c=>{let s=PowerPointCourse.readEdits(ED,PowerPointCourse.startSlides(D));return PowerPointCourse.runChecks(c,{slides:s.slides,at:0,shows:[]}).map(x=>[x.ok,x.message])}", [{"label": "x", "fail": "{got}", **x} for x in cs])   # noqa: E731

            async def cm(k, v):
                await pg.fill(f".ppt-fpane [data-cm={k}]", v)
                await pg.keyboard.press("Enter")

            async def shape(k):
                await press(".ppt-rb-shape"); await press(f"[data-pick={k}]")

            async def drag(sel, dx, dy, shift=False):   # dx and dy in cm
                await pg.evaluate("document.querySelector('.ppt-slide.is-live').scrollIntoView({block:'center',behavior:'instant'})")
                r = await pg.locator(sel).bounding_box(); k = (await pg.locator(".ppt-slide.is-live").bounding_box())["width"] / 33.87
                x, y = r["x"] + r["width"] / 2, r["y"] + r["height"] / 2
                await pg.mouse.move(x, y); await pg.mouse.down()
                if shift: await pg.keyboard.down("Shift")
                await pg.mouse.move(x + dx * k / 2, y + dy * k / 2); await pg.mouse.move(x + dx * k, y + dy * k); await pg.mouse.up()
                if shift: await pg.keyboard.up("Shift")

            # pictures: the lock
            await press(".ppt-rb-pic"); await press("[data-pick=octopus]")
            await press(".ppt-pictab:not(.is-off) .ppt-pb-exact")
            ok(await pg.is_checked(".ppt-lock"), f"{w} lock starts on for a picture")
            await cm("h", "9")
            o = (await pics())[0]
            ok(abs(o["h"] - 9) < .01 and abs(o["w"] - 11.25) < .01, f"{w} the lock keeps the proportions", o)
            await pg.uncheck(".ppt-lock"); await cm("w", "5")
            o = (await pics())[0]
            ok(o["w"] == 5 and o["h"] == 9 and o["lk"] is False, f"{w} no lock: only the width", o)
            await press(".ppt-pictab:not(.is-off) .ppt-pb-reset"); await pg.check(".ppt-lock"); await cm("h", "9"); await cm("x", "3,0"); await cm("y", "7")
            ok((await check({"type": "exact", "slide": 1, "of": {"pic": "octopus"}, "w": 11.25, "h": 9, "x": 3, "y": 7, "whole": True}))[0][0], f"{w} exact picture", await pics())
            await cm("x", "abc")
            ok(await pg.input_value(".ppt-fpane [data-cm=x]") == "3", f"{w} a word is not a position")
            await pg.locator("#m").screenshot(path=str(OUT / f"shapes-pic-{w}-{th}.png"))

            # arrow
            await shape("arrow")
            o = (await pics())[1]
            ok(o["h"] == 0 and o["w"] == 8 and o["wt"] == 1, f"{w} a new arrow", o)
            await cm("w", "6"); await cm("x", "13.5"); await cm("y", "12.75")
            await press(".ppt-shapetab .ppt-pb-flip"); await press(".ppt-textbox .wd-opt:has-text('Flip Horizontal')")
            await press(".ppt-shapetab .ppt-pb-outline"); await press(".ppt-textbox .wd-opt:has-text('Dark Red')")
            await press(".ppt-shapetab .ppt-pb-outline"); await press(".ppt-textbox .wd-opt span:text-is('3 pt')")
            r = await check({"type": "points", "slide": 1, "of": {"kind": "arrow"}, "to": {"pic": "octopus"}}, {"type": "exact", "slide": 1, "of": {"kind": ["line", "arrow"]}, "w": 6, "h": 0, "x": 13.5, "y": 12.75, "line": "darkred", "wt": 3})
            ok(all(x[0] for x in r), f"{w} the arrow is exact and points at the picture", [r, await pics()])
            await press(".ppt-shapetab .ppt-pb-arrows"); await press(".ppt-textbox .wd-opt:has-text('at the start')")
            ok((await check({"type": "points", "slide": 1, "of": {"kind": "arrow"}, "to": {"pic": "octopus"}}))[0][1] == "points the wrong way", f"{w} wrong way")
            await press(".ppt-rb-undo")
            ok(await pg.is_disabled(".ppt-shapetab .ppt-pb-edit") and await pg.is_disabled(".ppt-shapetab .ppt-pb-fill"), f"{w} a line has no words and no fill")
            if not phone:
                await drag(".ppt-h-se", 0, 3)
                o = (await pics())[1]
                ok(o["h"] > 1, f"{w} dragging an end", o)
                await drag(".ppt-frame.is-rising .ppt-h-ne, .ppt-frame:not(.is-rising) .ppt-h-se", 3, 0.6, True)
                await pg.click(".ppt-rb-undo"); await pg.click(".ppt-rb-undo")
                # only the line takes a click: leave it, then click it
                await pg.keyboard.press("Escape")
                await pg.evaluate("document.querySelector('.ppt-slide.is-live').scrollIntoView({block:'center',behavior:'instant'})")
                k = await pg.locator(".ppt-slide.is-live").bounding_box(); u = k["width"] / 33.87
                await pg.mouse.click(k["x"] + 16.5 * u, k["y"] + 12.75 * u + 5)
                ok("Arrow 1" in await pg.get_attribute(".ppt-frame", "aria-label"), f"{w} a click near the line selects it")
                before = (await pics())[1]
                await pg.keyboard.press("ArrowDown"); o = (await pics())[1]
                ok(abs(o["y"] - before["y"] - .2) < .02, f"{w} arrow keys move a line")
                await pg.click(".ppt-rb-undo")
            else:
                await pg.tap(".ppt-panel-hint") if await pg.locator(".ppt-panel-hint").count() else None
                await pg.evaluate("document.querySelector('.ppt-slide.is-live').scrollIntoView({block:'center',behavior:'instant'})")
                k = await pg.locator(".ppt-slide.is-live").bounding_box(); u = k["width"] / 33.87
                await pg.touchscreen.tap(k["x"] + 25 * u, k["y"] + 17 * u)
                k = await pg.locator(".ppt-slide.is-live").bounding_box()
                await pg.touchscreen.tap(k["x"] + 16.5 * u, k["y"] + 12.75 * u + 12)
                ok(await pg.locator(".ppt-frame.is-line").count() == 1, f"{w} a finger 12 px beside the line selects it")

            # callout
            await shape("crect")
            await pg.keyboard.type("I have") if not phone else await pg.fill(".ppt-panel .ppt-type", "I have")
            if not phone: await pg.keyboard.press("Escape")
            await cm("w", "12"); await cm("h", "3.5"); await cm("x", "18"); await cm("y", "5.5")
            o = (await pics())[2]
            ok(o["text"] == "I have" and [o[k] for k in "xywh"] == [18, 5.5, 12, 3.5], f"{w} callout", o)
            t0 = await pg.evaluate("o=>PowerPointMore.tipOf(o)", o)
            await drag(".ppt-h-tip", 9.5 - t0["x"], 9 - t0["y"])
            t = await pg.evaluate("o=>PowerPointMore.tipOf(o)", (await pics())[2])
            ok(abs(t["x"] - 9.5) < .2 and abs(t["y"] - 9) < .2, f"{w} the yellow handle", t)
            await pg.focus(".ppt-h-tip"); await pg.keyboard.press("ArrowUp"); await pg.keyboard.press("ArrowUp")
            t2 = await pg.evaluate("o=>PowerPointMore.tipOf(o)", (await pics())[2])
            ok(abs(t["y"] - t2["y"] - .4) < .03, f"{w} the tip moves with the arrow keys, twice", [t, t2])
            ok((await check({"type": "tidy", "slide": 1}))[0][1] == "", f"{w} tidy: tip and arrow may touch the picture", await check({"type": "tidy", "slide": 1}))
            await pg.locator("#m").screenshot(path=str(OUT / f"shapes-callout-{w}-{th}.png"))
            await cm("x", "9"); await cm("y", "1")
            ok("covers the title" in (await check({"type": "tidy", "slide": 1}))[0][1], f"{w} tidy: the callout is on the title", await check({"type": "tidy", "slide": 1}))
            await cm("x", "18"); await cm("y", "5.5")
            await press(".ppt-shapetab .ppt-pb-alt"); await pg.fill(".wd-altfield textarea", "Words of the octopus"); await press(".ppt-alt-ok")
            ok((await check({"type": "alttext", "slide": 1, "of": {"kind": "crect"}, "min": 3}))[0][0], f"{w} alt text on a callout")

            # symbols: in a text box, in a shape and in a cell
            await pg.evaluate("document.activeElement.blur()")
            if phone: await press(".ppt-panel .ppt-panel-done"); await press("[data-box=body]")
            else: await pg.keyboard.press("Escape"); await pg.click(".ppt-ed-body .wd-p, [data-box=body] .wd-page")
            await pg.keyboard.press("End"); await pg.keyboard.press("ArrowLeft")
            await press(".ppt-rb-symbol")
            await pg.locator("#m").screenshot(path=str(OUT / f"shapes-symbol-{w}-{th}.png"))
            await press("[data-symbol='\u00b0']")
            ok(await pg.input_value(".ppt-symcode") == "00B0", f"{w} the code of the symbol")
            await press(".ppt-symbol-ok")
            s = await pg.evaluate("PowerPointCourse.readEdits(ED,PowerPointCourse.startSlides(D)).slides[0].text.body")
            ok(s == "The water is about 15 \u00b0C", f"{w} the symbol goes in at the cursor", s)
            await pg.fill(".ppt-symcode", "20ac"); await press(".ppt-symbol-ok"); await press(".ppt-symbol-close")
            s = await pg.evaluate("PowerPointCourse.readEdits(ED,PowerPointCourse.startSlides(D)).slides[0].text.body")
            ok(s == "The water is about 15 \u00b0\u20acC", f"{w} a code, after the first symbol", s)
            await pg.keyboard.type("x")
            s = await pg.evaluate("PowerPointCourse.readEdits(ED,PowerPointCourse.startSlides(D)).slides[0].text.body")
            ok(s == "The water is about 15 \u00b0\u20acxC", f"{w} typing goes on after the symbol", s)
            if phone: await press(".ppt-panel .ppt-panel-done")
            await press(".ppt-thumb >> nth=1")
            await press(".ppt-rb-table"); await pg.fill(".ppt-textbox input >> nth=0", "3"); await pg.fill(".ppt-textbox input >> nth=1", "4"); await press(".ppt-table-ok")
            await pg.keyboard.type("Fee"); await press(".ppt-rb-symbol"); await press(".ppt-symsub") if False else await pg.select_option(".ppt-symsub", "Currency Symbols"); await press("[data-symbol='\u20ac']"); await press(".ppt-symbol-ok"); await press(".ppt-symbol-close")
            t = (await pics(1))[0]
            ok(t["table"][0][0] == "Fee\u20ac", f"{w} a symbol in a cell", t["table"])

            # shading and vertical alignment
            await press(".ppt-pb-tpick"); await press(".ppt-textbox .wd-opt:has-text('Select Row')")
            await press(".ppt-pb-tshade"); await press(".ppt-textbox .wd-opt:has-text('Pale Yellow')")
            await press(".ppt-pb-tpick"); await press(".ppt-textbox .wd-opt:has-text('Select Table')")
            await press(".ppt-pb-tv >> nth=1")
            r = await check({"type": "cells", "slide": 2, "shade": {"row 1": "paleyellow", "row 2": ""}, "valign": {"table": "m"}})
            ok(r[0][0], f"{w} shading and vertical alignment", r)
            await press(".ppt-pb-tbelow"); t = (await pics(1))[0]
            ok(len(t["sh"]) == 5 and t["sh"][1][0] == "paleyellow" and len(t["va"]) == 5, f"{w} a new row has the shading of its neighbour, as in PowerPoint", t)
            await press(".ppt-pictab:not(.is-off) .ppt-pb-exact") if not await pg.is_visible(".ppt-fpane") else None
            ok(await pg.is_disabled(".ppt-fpane [data-cm=h]"), f"{w} the height of a table is not typed")
            await cm("w", "20"); await cm("x", "7"); await cm("y", "6")
            ok([(await pics(1))[0][k] for k in "wxy"] == [20, 7, 6], f"{w} the place of a table")
            await pg.locator("#m").screenshot(path=str(OUT / f"shapes-table-{w}-{th}.png"))
            ok(await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), f"{w} no sideways scroll")
            html = "[...document.querySelectorAll('.ppt-thumb .ppt-slide')].map(x=>x.outerHTML).join('')"
            before = await pg.evaluate(html); await pg.evaluate("go(ED)")
            ok(before == await pg.evaluate(html), f"{w} saved work comes back the same")
            ok(not errs, f"{w} script errors", errs)
            await c.close()
        # the same drawing in generate.py
        pg = await b.new_page()
        await pg.goto("file:///tmp/proto/s.html")
        js = await pg.evaluate("s=>PowerPointCourse.slideHtml(PowerPointCourse.startSlides({slides:[s]})[0],false)", OLDER)
        ok(not generate.ppt_deck_problem({"slides": [OLDER]}), "generate.py knows the new objects", generate.ppt_deck_problem({"slides": [OLDER]}))
        norm = "h=>{let d=document.createElement('div');d.innerHTML=h;d.querySelectorAll('[style]').forEach(e=>{e.style.cssText=e.style.cssText});return d.innerHTML.replace(/(\\d+\\.\\d\\d)\\d+/g,'$1')}"
        one, two = await pg.evaluate(norm, js), await pg.evaluate(norm, generate.ppt_slide_html(OLDER, 1))
        at = next((i for i, (x, y) in enumerate(zip(one, two)) if x != y), -1)
        ok(one == two, "generate.py draws the same slide", (one[max(0, at - 80):at + 80], two[max(0, at - 80):at + 80]))
        await pg.evaluate("h=>{m.innerHTML='<div class=\"ppt-static is-one\"><div class=\"ppt-static-item\"><div class=\"ppt-slide\">'+h+'</div></div></div>'}", js)
        await pg.locator("#m").screenshot(path=str(OUT / "shapes-all.png"))
        r = await pg.evaluate("[...document.querySelectorAll('.ppt-lineart')].map(x=>{let a=x.getBoundingClientRect(),b=x.closest('.ppt-slide').getBoundingClientRect();return [a.width,a.height].map(v=>Math.round(v/b.width*3387)/100)})")
        ok(all(abs(a - b) < .1 for x, y in zip(r, ([12, 2], [7, 6], [2, 6])) for a, b in zip(x, y)), "every line has its full size, a vertical one too", r)
        await b.close()
    print(n, "checks,", bad, "failed")
    sys.exit(bool(bad))


asyncio.run(main())
