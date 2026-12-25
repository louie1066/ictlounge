"""PowerPoint for IGCSE ICT Section 4: bar and stacked charts, a data file, axis titles and the scale of the axis, in Chrome, on a test page of its own.
Run: python3 scripts/test_powerpoint_igcse_charts.py"""
import asyncio, json, sys
from pathlib import Path

from playwright.async_api import async_playwright

R = str(Path(__file__).resolve().parent.parent) + "/"
sys.path.insert(0, R)
sys.argv = sys.argv[:1]
import generate  # noqa: E402
OUT = Path("/tmp/proto")   # the test page and the pictures go here
OUT.mkdir(exist_ok=True)
FERRY = [["Day", "Visitors", "Morning flights", "Evening flights", "Passengers"], ["Thursday", "1450", "18", "12", "96"], ["Friday", "2100", "24", "20", "141"], ["Saturday", "5300", "42", "35", "246"], ["Sunday", "4650", "38", "27", "208"]]
TRAVEL = [["Travel", "Saturday", "Sunday"], ["Car", "2120", "1674"], ["Bus", "1325", "1395"], ["On foot", "265", "279"]]
DECK = {"slides": [{"layout": "content", "title": "When we fly", "body": [""]}, {"layout": "only", "title": "More"}], "tools": ["charts", "ctitles", "cscale", "exact", "alt", "show"],
        "sheets": [{"name": "balloon-flights.csv", "rows": FERRY}, {"name": "visitors-travel.csv", "rows": TRAVEL}]}
PAGE = lambda th: f'''<!doctype html><html data-theme="{th}"><meta name=viewport content="width=device-width"><base href="file://{R}powerpoint-igcse/"><link rel=stylesheet href="../css/styles.css"><body class="lesson"><main class="lesson" style="padding:12px;max-width:1000px;margin:auto"><div id=m></div></main>
<script src="../js/word-course.js"></script><script src="../js/powerpoint-igcse.js"></script><script src="../js/powerpoint-course.js"></script>
<script>window.D={json.dumps(DECK)};window.ED="";window.go=function(e){{m.innerHTML="";window.E=PowerPointCourse.buildDeck(m,{{deck:D,edits:e,onChange:function(x){{ED=x}}}})}};go("")</script>'''   # noqa: E731
GRID = [["", "Morning flights", "Evening flights"], ["Thursday", "18", "12"], ["Friday", "24", "20"], ["Saturday", "42", "35"], ["Sunday", "38", "27"]]
ONE = [["", "Hires"], ["Mountain bikes for children", "46"], ["Helmets", "12"], ["Long boards and other things", "31.5"], ["Knee pads", ""]]
SCALE = {"mn": 0, "mx": 48, "mu": 8}
KINDS = [{"chart": k, "data": d, **extra} for k in ("column", "stack", "bar", "sbar") for d, extra in (
    (GRID, {}), (GRID, {"ct": "Day", "vt": "Number of Flights", "lab": "value"}), (GRID, {"ct": "Day", "vt": "Number of Flights", **SCALE, "title": "Balloon flights each day"}), (ONE, {"lab": "value", "leg": False, "vt": "Hires & more <b>"}), (ONE, {"mn": 10, "mx": 40, "mu": 7, "lab": "value"}))]
KINDS += [{"chart": "pie", "data": TRAVEL, "ct": "kept", "lab": "percent"}, {"chart": "column", "data": [["", "A"], ["x", ""]], "ct": "Empty"}, {"chart": "bar", "data": [["", "A"], ["x", "0"], ["y", "1,200"]], "deco": True}]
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
            (OUT / "c.html").write_text(PAGE(th), encoding="utf-8")
            await pg.goto("file:///tmp/proto/c.html")
            press = pg.tap if phone else pg.click
            chart = lambda i=0: pg.evaluate("i=>PowerPointCourse.readEdits(ED,PowerPointCourse.startSlides(D)).slides[i].pics[0]", i)   # noqa: E731
            check = lambda **x: pg.evaluate("c=>{let l=PowerPointCourse.startSlides(D),s=ED?PowerPointCourse.readEdits(ED,l).slides:l;return PowerPointCourse.runChecks([c],{slides:s,at:0,shows:[]})[0]}", {"type": "plot", "slide": 1, "label": "x", "fail": "{got}", **x})   # noqa: E731
            says = lambda: pg.evaluate("[...document.querySelectorAll('.wd-status')].filter(x=>!x.closest('.ppt-ed')).map(x=>x.textContent).join('')")   # noqa: E731
            narrow = lambda: pg.evaluate("document.documentElement.scrollWidth<=innerWidth")   # noqa: E731
            ok((await check(kind="column"))["message"] == "The chart is not on slide 1 yet", f"{w} no chart yet", await check(kind="column"))
            await press(".ppt-rb-chart")
            ok(await pg.locator(".ppt-pick-chart").all_inner_texts() == ["Clustered Column", "Stacked Column", "Clustered Bar", "Stacked Bar", "Pie"], f"{w} five kinds of chart")
            await pg.locator("#m").screenshot(path=str(OUT / f"charts-pick-{w}-{th}.png"))
            await press("[data-pick=bar]")
            ok("Clustered Bar" in (await check(kind="column"))["message"], f"{w} sideways bars are not a column chart", await check(kind="column"))
            # the data file
            await press(".ppt-df-open")
            ok(await pg.is_disabled(".ppt-df-paste"), f"{w} nothing to paste yet")
            await press(".ppt-df-copy"); ok("letters" in await says(), f"{w} copy without a column", await says())
            for k in (0, 2, 3): await press(f"[data-col='{k}']")
            ok(await pg.locator(".ppt-dftable td.is-in").count() == 15, f"{w} three columns are selected")
            ok(await narrow(), f"{w} the data file is not too wide")
            ok(not phone or await pg.evaluate("[...document.querySelectorAll('.ppt-dfpick')].every(x=>x.offsetHeight>=44&&x.offsetWidth>=40)"), f"{w} big enough for a finger")
            await pg.locator("#m").screenshot(path=str(OUT / f"charts-file-{w}-{th}.png"))
            await press(".ppt-df-copy"); ok("3 columns and 5 rows" in await says(), f"{w} copied", await says())
            await press(".ppt-df-paste"); o = await chart()
            ok(o["data"][0] == ["Day", "Morning flights", "Evening flights", "Series 3"] and o["data"][4] == ["Sunday", "38", "27", "5"], f"{w} pasted over the sample", o["data"])
            ok("old rows or columns" in await says(), f"{w} it says that there is old data", await says())
            ok("3 series" in (await check(cells=GRID))["message"], f"{w} Series 3 is still there", await check(cells=GRID))
            await press(".ppt-dcell >> nth=3"); await press(".ppt-delcol")
            ok((await check(cells=GRID))["ok"], f"{w} the right data", await check(cells=GRID))
            await press("[data-row='1']"); await press(".ppt-df-copy"); ok("3 columns and 4 rows" in await says(), f"{w} a row is left out", await says())
            await press("[data-col='1']"); await press("[data-col='4']"); await press(".ppt-df-copy"); await press(".ppt-df-paste"); ok("too many" in await says(), f"{w} five columns do not fit", await says())
            await press("[data-file='visitors-travel.csv']"); ok(await pg.locator(".ppt-dftable tr").count() == 5, f"{w} the other file"); await press("[data-file='balloon-flights.csv']")
            # another kind
            await press(".ppt-pb-ctype"); await press(".ppt-textbox .wd-opt >> text=/^Stacked Column$/"); ok((await chart())["chart"] == "stack", f"{w} stacked")
            ok((await pg.locator(".is-live .ppt-chart rect:not([width='0.42'])").count()) == 8, f"{w} eight parts in the stacks")
            await press(".ppt-pb-ctype"); await press(".ppt-textbox .wd-opt >> text=/^Clustered Column$/"); ok((await check(kind="column", cells=GRID))["ok"], f"{w} back to columns")
            # axis titles
            await press(".ppt-pb-ctitles"); ok(await pg.locator(".ppt-axisfield input").count() == 2, f"{w} two boxes"); await pg.fill("[data-ax=vt]", "Day"); await pg.fill("[data-ax=ct]", "Number of flights"); await pg.locator("#m").screenshot(path=str(OUT / f"charts-titles-{w}-{th}.png")); await press(".ppt-axis-ok")
            m = (await check(cat="Day", val="Number of Flights"))["message"]; ok("wrong axes" in m, f"{w} titles on the wrong axes", m)
            await pg.click(".ppt-pb-ctitles"); await pg.fill("[data-ax=ct]", "Day"); await pg.fill("[data-ax=vt]", "Number of flights"); await pg.keyboard.press("Enter")
            m = (await check(cat="Day", val="Number of Flights"))["message"]; ok("capital letters" in m and "\u201cFlights\u201d" in m, f"{w} a wrong capital letter", m)
            m = (await check(cat="Number of flights", val="Day"))["message"]; ok("wrong axes" in m, f"{w} swapped", m)
            await press(".ppt-pb-ctitles"); await pg.fill("[data-ax=vt]", " Number  of Flights "); await press(".ppt-axis-ok"); ok((await check(cat="Day", val="Number of Flights"))["ok"], f"{w} both titles")
            # the scale
            await press(".ppt-pb-cscale"); ok(await pg.locator(".ppt-axisfield input").evaluate_all("l=>l.map(x=>x.value)") == ["0", "50", "10"], f"{w} the scale of now", await pg.locator(".ppt-axisfield input").evaluate_all("l=>l.map(x=>x.value)"))
            for vals, word in ((("0", "x", "8"), "Type a number"), (("50", "48", "8"), "higher"), (("0", "48", "0"), "more than 0"), (("0", "48", "0.5"), "too small")):
                for k, v in zip(("mn", "mx", "mu"), vals): await pg.fill(f"[data-ax={k}]", v)
                await press(".ppt-axis-ok"); ok(word in await says(), f"{w} scale {vals}", await says())
            for k, v in zip(("mn", "mx", "mu"), ("0", "48", "8")): await pg.fill(f"[data-ax={k}]", v)
            await pg.locator("#m").screenshot(path=str(OUT / f"charts-scale-{w}-{th}.png")); await press(".ppt-axis-ok"); o = await chart()
            ok((o.get("mn"), o["mx"], o["mu"]) == (None, 48, 8) and (await check(min=0, max=48, unit=8))["ok"], f"{w} the scale", o)
            ok("in steps of 8" in (await check(unit=6))["message"] and "ends at 48" in (await check(max=40))["message"], f"{w} what is wrong with a scale")
            await press(".ppt-rb-undo") if await pg.locator(".ppt-rb-undo").count() else await pg.keyboard.press("Control+z"); ok("mx" not in await chart(), f"{w} Undo")
            await press(".ppt-pb-cscale"); await pg.fill("[data-ax=mx]", "48"); await pg.fill("[data-ax=mu]", "8"); await pg.keyboard.press("Enter")
            await press(".ppt-pb-ctitle"); await pg.fill(".ppt-titlefield input", "Balloon flights each day"); await press(".ppt-title-ok"); ok((await check(title="Balloon flights each day"))["ok"] and not (await check(title="Balloon Flights each day"))["ok"], f"{w} the chart title is exact")
            await press(".ppt-pb-celems"); await press(".ppt-textbox .wd-opt >> text=/^Value$/")
            ok(await narrow(), f"{w} no sideways scroll"); await pg.locator("#m").screenshot(path=str(OUT / f"charts-done-{w}-{th}.png"))
            ok("steps of 8" in await pg.get_attribute(".is-live .ppt-chart svg", "aria-label"), f"{w} a screen reader hears the scale")
            html = "[...document.querySelectorAll('.ppt-thumb .ppt-slide')].map(x=>x.outerHTML).join('')"
            before = await pg.evaluate(html); await pg.evaluate("go(ED)"); ok(before == await pg.evaluate(html), f"{w} saved work comes back the same")
            await (pg.locator(".is-live .ppt-chart").tap(force=True) if phone else pg.click(".is-live .ppt-chart"))
            await press(".ppt-pb-cscale"); await press(".ppt-axis-auto"); ok("mx" not in await chart(), f"{w} Reset makes the scale automatic")
            await press(".ppt-pb-ctype"); await press(".ppt-textbox .wd-opt >> text=/^Pie$/"); await press(".ppt-pb-ctitles"); ok("no axes" in await says() and not await pg.locator(".ppt-axisfield").count(), f"{w} a pie has no axis titles", await says())
            ok(not errs, f"{w} script errors", errs)
            await c.close()
        # the same drawing in generate.py, and no words on top of each other
        pg = await b.new_page(viewport={"width": 1400, "height": 900})
        (OUT / "c.html").write_text(PAGE("light"), encoding="utf-8")
        await pg.goto("file:///tmp/proto/c.html")
        ok(await pg.evaluate("PowerPointCourse.CHARTS") == generate.PPT_MORE_CHARTS, "the same kinds of charts")
        norm = "h=>{let d=document.createElement('div');d.innerHTML=h;d.querySelectorAll('[style]').forEach(e=>{e.style.cssText=e.style.cssText});return d.innerHTML.replace(/Clustered Column chart/g,'Column chart').replace(/(\\d+\\.\\d\\d)\\d+/g,'$1')}"
        cells = []
        for k, o in enumerate(KINDS):
            for w, h in ((14.39, 12.09), (22, 11)):
                s = {"layout": "only", "title": "", "pics": [{"id": 1, "x": 2.33, "y": 5.07, "w": w, "h": h, **o}]}
                ok(not generate.ppt_deck_problem({"slides": [s]}), f"chart {k}: generate.py knows it", generate.ppt_deck_problem({"slides": [s]}))
                js = await pg.evaluate("s=>PowerPointCourse.slideHtml(PowerPointCourse.startSlides({slides:[s]})[0],false)", s)
                one, two = await pg.evaluate(norm, js), await pg.evaluate(norm, generate.ppt_slide_html(s, 1))
                at = next((i for i, (x, y) in enumerate(zip(one, two)) if x != y), -1)
                ok(one == two, f"chart {k} {w}: generate.py draws the same", (one[max(0, at - 80):at + 80], two[max(0, at - 80):at + 80]))
                cells.append(f'<div class="ppt-static-item"><div class="ppt-slide">{js}</div></div>')
        await pg.evaluate("h=>{m.innerHTML='<div class=\"ppt-static\" style=\"display:grid;grid-template-columns:repeat(4,1fr);gap:8px\">'+h+'</div>'}", "".join(cells))
        over = await pg.evaluate("""()=>[...document.querySelectorAll('.ppt-chart svg')].map((s,i)=>{const b=s.getBoundingClientRect(),l=[...s.querySelectorAll('text')].map(t=>[t.textContent,t.getBoundingClientRect()]),e=1.5,o=[];
          l.forEach(([t,r],k)=>{if(r.left<b.left-e||r.right>b.right+e||r.top<b.top-e||r.bottom>b.bottom+e)o.push(i+' outside: '+t);l.slice(k+1).forEach(([u,q])=>{const z=r.height>r.width?r.width*.25:r.height*.25;if(Math.min(r.right,q.right)-Math.max(r.left,q.left)>e&&Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top)>z+e)o.push(i+' on top: '+t+' / '+u)})});return o}).flat()""")
        ok(not over, "no words on top of each other or outside a chart", over)
        await pg.locator("#m").screenshot(path=str(OUT / "charts-all.png"))
        await b.close()
    print(n, "checks,", bad, "failed")
    sys.exit(bool(bad))


asyncio.run(main())
