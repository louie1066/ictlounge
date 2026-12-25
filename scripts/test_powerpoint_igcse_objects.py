"""PowerPoint for IGCSE ICT: a line, a logo, the footer and the number box on the master slide, in Chrome, on a test page of its own. Run: python3 scripts/test_powerpoint_igcse_objects.py"""
import asyncio, json
from pathlib import Path

from playwright.async_api import async_playwright

R = str(Path(__file__).resolve().parent.parent) + "/"
OUT = Path("/tmp/proto")   # the test page and the pictures go here
OUT.mkdir(exist_ok=True)
DECK = {"slides": [{"layout": "title", "title": "Gull Point", "subtitle": "Open day"}, {"layout": "content", "title": "What you can do", "body": ["Climb the 98 steps", "See the lamp room"]},
                   {"layout": "two", "title": "Two sides", "body": ["Left"], "body2": ["Right"]}, {"layout": "section", "title": "Part two", "body": ["More"]}, {"layout": "only", "title": "Map"}],
        "tools": ["master", "mobjects", "mnumber", "footer", "show", "new"], "master": "t=f.times,s.40"}
WANT = "line=x.233,y.1740,w.2921,wt.300,c.darkblue;pic=n.lighthouse,x.50,y.1690,h.200;num=x.2392,y.0"
CHECKS = [{"type": "master", "label": "m", "fail": "{got}.", "want": WANT}, {"type": "room", "label": "r", "fail": "{got}."}, {"type": "footer", "label": "f", "fail": "{got}", "title": True, "has": "Sam Lee ZZ999 9999"}, {"type": "number", "label": "n", "fail": "{got}", "title": True}]
PAGE = lambda th: f'''<!doctype html><html data-theme="{th}"><meta name=viewport content="width=device-width"><base href="file://{R}powerpoint-igcse/"><link rel=stylesheet href="../css/styles.css"><body class="lesson"><main class="lesson" style="padding:12px;max-width:1000px;margin:auto"><div id=m></div></main>
<script src="../js/word-course.js"></script><script src="../js/powerpoint-igcse.js"></script><script src="../js/powerpoint-course.js"></script>
<script>window.D={json.dumps(DECK)};window.ED="";window.go=function(e){{m.innerHTML="";window.E=PowerPointCourse.buildDeck(m,{{deck:D,edits:e,onChange:function(x){{ED=x}}}})}};go("")</script>'''   # noqa: E731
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
        for w, th in ((1280, "light"), (1024, "dark"), (768, "light"), (390, "dark")):
            c = await b.new_context(viewport={"width": w, "height": 1000}, has_touch=w < 768, is_mobile=w < 768)
            pg = await c.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("requestfailed", lambda r: errs.append(r.url))
            (OUT / "o.html").write_text(PAGE(th), encoding="utf-8")
            await pg.goto("file:///tmp/proto/o.html")
            run = lambda: pg.evaluate("c=>{let s=PowerPointCourse.readEdits(ED,PowerPointCourse.startSlides(D));return PowerPointCourse.runChecks(c,{slides:s.slides,at:0,shows:[]}).map(x=>[x.ok,x.message])}", CHECKS)   # noqa: E731

            async def cm(k, v):
                await pg.fill(f".ppt-master [data-set={k}]", v)
                await pg.keyboard.press("Enter")
            await pg.click(".ppt-rb-master")
            ok(await pg.locator(".ppt-master-spot.is-foot").count() == 3, f"{w} the three footer boxes")
            await pg.click("[data-key=line].wd-opt")
            ok(await pg.inner_text("[data-key=line].wd-opt") == "Line" and await pg.inner_text("[data-key=pic].wd-opt") == "Insert Logo", f"{w} names of the buttons")
            await pg.click("[data-set=c]"); await pg.click(".ppt-master-colours [data-value=darkblue]")
            await pg.select_option("[data-set=wt]", "300")
            await cm("w", "29.21"); await cm("x", "2.33"); await cm("y", "17,4")   # a comma works too
            await pg.click("[data-key=pic].wd-opt")
            await pg.locator("#m").screenshot(path=str(OUT / f"objects-new-{w}.png"))
            r = await run()
            ok(r[0] == [False, "On the slide master, the logo should be 0.5 cm from the left. It is 13.94 cm from the left."], f"{w} message for a new logo", r[0])
            await cm("h", "2"); await cm("x", "0.5"); await cm("y", "16.9")
            await cm("y", "abc")
            ok(await pg.input_value(".ppt-master [data-set=y]") == "16.9", f"{w} a word is not a position")
            await pg.click(".ppt-master-spot.is-number"); await cm("y", "0")
            await pg.locator("#m").screenshot(path=str(OUT / f"objects-master-{w}.png"))
            ok(await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), f"{w} no sideways scroll")
            await pg.click("[data-master=two]")
            ok(not await pg.is_visible("[data-key=line].wd-opt") and await pg.is_visible("[data-set=f]"), f"{w} a layout master has no objects to change")
            await pg.click(".ppt-master-close")
            await pg.click(".ppt-rb-foot"); await pg.check(".ppt-textbox .wd-tick:has-text('Footer') input"); await pg.check(".ppt-textbox .wd-tick:has-text('Slide number') input"); await pg.fill(".ppt-footwords input", "Sam Lee ZZ999 9999"); await pg.click(".ppt-foot-all")
            r = await run()
            ok(all(x[0] for x in r), f"{w} all checks pass", r)
            for i in range(1, 6):
                a = await pg.evaluate("""i=>{let s=document.querySelector('.ppt-thumb:nth-child('+i+') .ppt-slide'),c=getComputedStyle(s),r=s.getBoundingClientRect(),q=s.querySelector('.is-number').getBoundingClientRect();return [c.backgroundImage.includes('lighthouse.svg')&&c.backgroundImage.includes('gradient'),(q.right-r.left)/r.width*33.87,(q.top-r.top)/r.height*19.05]}""", i)
                ok(a[0] and abs(a[1] - 31.54) < 0.15 and abs(a[2]) < 0.1, f"{w} slide {i} has the line, the logo and the number at the top", a)
            ok("Times" in await pg.evaluate("getComputedStyle(document.querySelector('.is-live .ppt-box-title').querySelector('.wd-p, .ppt-line')).fontFamily"), f"{w} the big slide has the font of the master too")
            await pg.locator(".ppt-slide.is-live").screenshot(path=str(OUT / f"live-{w}.png"))
            await pg.locator("#m").screenshot(path=str(OUT / f"objects-normal-{w}.png"))
            e = await pg.evaluate("ED"); before = await pg.evaluate("[...document.querySelectorAll('.ppt-thumb .ppt-slide')].map(x=>x.outerHTML).join('')")
            await pg.evaluate("go(ED)")
            ok(before == await pg.evaluate("[...document.querySelectorAll('.ppt-thumb .ppt-slide')].map(x=>x.outerHTML).join('')"), f"{w} saved work comes back the same")
            await pg.click(".ppt-rb-new")
            ok(await pg.locator(".ppt-thumb:nth-child(2) .ppt-foot").count() == 2, f"{w} a new slide has the footer and the number")
            await pg.click(".ppt-rb-master"); await pg.click("[data-key=pic].wd-opt"); await cm("x", "14"); await cm("y", "2"); await cm("h", "3")
            r = await run(); ok("logo and the words in the title are in the same place" in r[1][1], f"{w} the logo is on the title", r[1])
            await pg.click(".ppt-master-gone"); ok(await pg.inner_text("[data-key=pic].wd-opt") == "Insert Logo", f"{w} Delete"); await pg.click(".ppt-rb-undo"); ok(await pg.inner_text("[data-key=pic].wd-opt") == "Logo", f"{w} Undo")
            ok(not errs, f"{w} script errors", errs)
            await c.close()
        # a slide with a background of its own keeps the line; the slide show has the line, the logo and the number too; solution lines
        pg = await b.new_page()
        await pg.goto("file:///tmp/proto/o.html")
        r = await pg.evaluate("""()=>{const s=PowerPointCourse.startSlides(D),t=x=>['Slide 1','Layout: '+x];return PowerPointCourse.parseSolution(['Slide 1','Layout: Title Slide','Title: Gull Point','Subtitle: Open day','[Master, Line: Dark Blue, 3 pt, 29.21 cm wide, 2.33 cm from the left, 17.4 cm from the top]','[Master, Logo: Lighthouse, 2 cm high, 0.5 cm from the left, 16.9 cm from the top]','[Master, Slide number box: 0 cm from the top]'],s).slides[0].skin}""")
        ok(r == "ma:t=f.times,s.40;line=x.233,y.1740,w.2921,wt.300,c.darkblue;pic=n.lighthouse,x.50,y.1690,h.200;num=y.0", "solution lines", r)
        await b.close()
    print(n, "checks,", bad, "failed")


asyncio.run(main())
