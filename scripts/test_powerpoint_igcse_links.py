"""PowerPoint for IGCSE ICT Section 6: links on words and objects, ScreenTips, action buttons and the slide show, in Chrome, on a test page of its own. Run: python3 scripts/test_powerpoint_igcse_links.py"""
import asyncio, json, re, sys
from pathlib import Path

from playwright.async_api import async_playwright

R = str(Path(__file__).resolve().parent.parent) + "/"
sys.path.insert(0, R)
sys.argv = sys.argv[:1]
import generate  # noqa: E402
OUT = Path("/tmp/proto")
OUT.mkdir(exist_ok=True)
L = lambda a, b, c, ln: {"t": a + b + c, "m": [x for x in ([len(a), ""], [len(b), "ln:" + ln], [len(c), ""]) if x[0]]}   # noqa: E731
DECK = {"slides": [{"layout": "content", "title": "Start", "body": ["Our bread course is new", "Email the school", "The full price list"], "pics": [{"pic": "apple", "x": 25, "y": 11, "w": 5, "h": 5}]}, {"layout": "content", "title": "Courses", "body": ["Bread", L("See ", "the end", " now", "last~Go to the end")]},
                   {"layout": "content", "title": "Bread", "body": ["Flour"]}, {"layout": "content", "title": "End", "body": ["Bye"]}],
        "tools": ["show", "pic", "shape", "link", "action", "exact", "alt", "move", "delete", "fill", "text"], "docs": ["price-list.pdf", "menu.docx"]}
STATIC = {"slides": [{"layout": "content", "title": "T", "body": [L("a ", "b c", "", "s2~Hi%20there"), "x"], "pics": [{"shape": k, "id": i + 1, "x": 2 + i * 4, "y": 8, "w": 3.5, "h": 3, **x} for i, (k, x) in enumerate((("sunny", {}), ("abprev", {"ln": "prev"}), ("abnext", {}), ("abfirst", {}), ("ablast", {}), ("abhome", {"ln": "first"}), ("rect", {"text": "Go", "ln": "s2", "lt": True})))] + [{"pic": "cat", "x": 20, "y": 12, "w": 5, "h": 5, "alt": "A cat", "ln": "s2~Cat"}]}, {"layout": "only", "title": "U"}]}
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
        for w, th in ((1280, "light"), (768, "dark"), (390, "light")):
            phone = w < 768
            c = await b.new_context(viewport={"width": w, "height": 900}, has_touch=phone, is_mobile=phone)
            pg = await c.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            (OUT / "l.html").write_text(PAGE(th), encoding="utf-8")
            await pg.goto("file:///tmp/proto/l.html")
            press = pg.tap if phone else pg.click
            says = lambda: pg.evaluate("[...document.querySelectorAll('.wd-status')].filter(x=>!x.closest('.ppt-ed')).map(x=>x.textContent).join('')")   # noqa: E731
            check = lambda **x: pg.evaluate("c=>PowerPointCourse.runChecks([c],E.state())[0]", {"type": "link", "slide": 1, "label": "x", "fail": "{got}", **x})   # noqa: E731

            async def select(words, box="body"):
                await press(f".ppt-slide.is-live .ppt-box-{box}")
                await pg.evaluate("""words => { const page = document.activeElement.closest('.wd-page'), p = [...page.children].find(x => x.textContent.includes(words)), w = document.createTreeWalker(p, 4), at = n => { let t; w.currentNode = p; while ((t = w.nextNode())) { if (n <= t.data.length) return [t, n]; n -= t.data.length; } };
                  const a = p.textContent.indexOf(words); getSelection().setBaseAndExtent(...at(a), ...at(a + words.length)); }""", words)
                await pg.wait_for_timeout(40)
            opt = lambda k, v: pg.select_option(f"[data-link={k}]", v)   # noqa: E731
            await press(".ppt-rb-link"); ok("Select the words" in await says(), f"{w} nothing selected", await says())
            ok((await check(words="bread course", to="s3"))["message"] == "\u201cbread course\u201d has no link yet", f"{w} no link", await check(words="bread course", to="s3"))
            await select("bread course is "); await press(".ppt-rb-link"); await opt("to", "s3"); await press(".ppt-link-ok")
            r = await check(words="bread course", to="s3"); ok("should be only on" in r["message"], f"{w} too many words", r)
            await select("bread course is"); await press(".ppt-rb-unlink"); ok((await check(words="bread course", gone=True))["ok"], f"{w} removed", await says())
            await select("bread course"); await press(".ppt-rb-link"); await press(".ppt-link-ok"); ok("Choose a slide" in await pg.inner_text(".ppt-textbox"), f"{w} no slide chosen")
            await opt("to", "s3"); await pg.fill("[data-link=tip]", "Read about bread"); await pg.keyboard.press("Enter")
            r = await check(words="bread course", to="s3", tip="Read about bread"); ok(r["ok"], f"{w} the link", r)
            ok(await pg.locator(".ppt-slide.is-live .wd-ln").count() == 1, f"{w} it looks like a link")
            # email and file
            await select("Email the school"); await press(".ppt-rb-link"); await press("[data-kind=mail]"); await pg.fill("[data-link=mail]", "hello"); await press(".ppt-link-ok"); ok("with an @" in await pg.inner_text(".ppt-textbox"), f"{w} no @")
            await pg.fill("[data-link=mail]", "hello@copperkettle.example"); await pg.fill("[data-link=subject]", "Course question!"); await press(".ppt-link-ok")
            r = await check(words="Email the school", mail="hello@copperkettle.example", subject="Course question"); ok("The subject" in r["message"], f"{w} subject", r)
            ok((await check(words="Email the school", mail="hello@copperkettle.example", subject="Course question!"))["ok"], f"{w} email")
            await select("full price list"); await press(".ppt-rb-link"); await press("[data-kind=file]"); await opt("file", "price-list.pdf"); await press(".ppt-link-ok"); ok((await check(words="full price list", file="price-list.pdf"))["ok"], f"{w} file")
            if w == 1280: await select("bread course"); await press(".ppt-rb-link"); await pg.screenshot(path=str(OUT / "links.png")); await pg.click(".ppt-textbox >> text=Cancel")
            # an object
            await press(".ppt-slide.is-live .ppt-pic"); await press(".ppt-rb-link"); await opt("to", "s2"); await pg.fill("[data-link=tip]", "See our courses"); await press(".ppt-link-ok")
            ok((await check(of={"pic": "apple"}, to="s2", tip="See our courses"))["ok"], f"{w} picture", await check(of={"pic": "apple"}, to="s2"))
            # action button, and a sun
            await press(".ppt-thumb >> nth=3"); await press(".ppt-rb-shape"); await press("[data-pick=abhome]"); ok(await pg.input_value("[data-link=to]") == "first", f"{w} Home suggests the first slide"); await press(".ppt-link-ok")
            ok((await check(slide=4, of={"kind": "abhome"}, to=["first", "s1"]))["ok"], f"{w} action button")
            await press(".ppt-rb-shape"); await press("[data-pick=sunny]"); await press(".ppt-rb-action"); await opt("to", "slide"); await opt("n", "3"); await press(".ppt-link-ok")
            await press(".ppt-pb-exact >> visible=true"); await pg.fill("[data-cm=x]", "26"); await pg.keyboard.press("Enter")
            ok((await check(slide=4, of={"kind": "sunny"}, to="s3"))["ok"], f"{w} the sun is a button", await check(slide=4, of={"kind": "sunny"}, to="s3"))
            await pg.screenshot(path=str(OUT / f"links-{w}.png"))
            # slides move: the links go with them
            await press(".ppt-thumb >> nth=2"); await press(".ppt-rb-up"); ok((await check(words="bread course", to="s2"))["ok"] and (await check(of={"pic": "apple"}, to="s3"))["ok"], f"{w} links follow", await check(words="bread course", to="s2"))
            await press(".ppt-rb-undo"); ok((await check(words="bread course", to="s3"))["ok"], f"{w} undo")
            ok(await pg.evaluate("()=>{let a=ED,x=JSON.stringify(E.state().slides.map(s=>[s.text,s.fmt,s.pics]));go(a);return JSON.stringify(E.state().slides.map(s=>[s.text,s.fmt,s.pics]))===x&&E.edits()===a}"), f"{w} saved work")
            ok(await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), f"{w} no sideways scrolling")
            # the show
            N = lambda: pg.inner_text(".ppt-show-n")   # noqa: E731
            tested = lambda: check(type="tested", slide=None)   # noqa: E731
            await press(".ppt-rb-show"); await press(".ppt-show .wd-ln:has-text('bread course')"); ok(await N() == "3 / 4", f"{w} to slide 3", await N())
            await press(".ppt-show-btn >> text=Next"); await press(".ppt-show .ppt-sh-abhome"); ok(await N() == "1 / 4", f"{w} home", await N())
            await press(".ppt-show .wd-ln:has-text('full price list')"); ok("price-list.pdf opens" in await pg.inner_text(".ppt-show-note"), f"{w} file message", await pg.inner_text(".ppt-show-note"))
            await press(".ppt-show .wd-ln:has-text('Email')"); ok("hello@copperkettle.example. Subject: Course question!" in await pg.inner_text(".ppt-show-note"), f"{w} mail message")
            await press(".ppt-show .ppt-pic"); ok(await N() == "2 / 4", f"{w} picture", await N())
            if phone: await press(".ppt-show .wd-ln:has-text('the end')")
            else: await pg.keyboard.press("Tab"); await pg.focus(".ppt-show .wd-ln"); await pg.keyboard.press("Enter")
            ok(await N() == "4 / 4", f"{w} last slide", await N())
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(700)
            r = await tested(); ok("On slide 4, the link on Sun" in r["message"], f"{w} one is left", r)
            await press(".ppt-thumb >> nth=3"); await press(".ppt-rb-here"); await press(".ppt-show .ppt-sh-sunny"); ok(await N() == "3 / 4", f"{w} sun", await N()); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(700)
            ok((await tested())["ok"], f"{w} all tested", await tested())
            await press(".ppt-thumb >> nth=2"); await press(".ppt-rb-del"); ok("not there any more" in (await check(words="bread course", to="s3"))["message"], f"{w} a deleted slide", await check(words="bread course", to="s3"))
            if not phone:
                await press(".ppt-thumb >> nth=0"); await pg.click(".ppt-slide.is-live .wd-ln:has-text('Email')", button="right"); await pg.click(".ppt-menu >> text=Remove Link"); ok((await check(words="Email the school", gone=True))["ok"], f"{w} right-click, Remove Link", await says())
                await pg.click(".ppt-slide.is-live .wd-ln:has-text('full price')", button="right"); await pg.click(".ppt-menu >> text=Edit Link"); ok(await pg.get_attribute(".ppt-textbox", "aria-label") == "Edit Hyperlink" and await pg.input_value("[data-link=file]") == "price-list.pdf", f"{w} Edit Link")
            ok(not errs, f"{w} errors", errs)
            if w == 1280:
                prob = generate.ppt_deck_problem(STATIC); ok(not prob, "generate.py knows the links", prob)
                js = await pg.evaluate("d=>PowerPointCourse.slideHtml(PowerPointCourse.startSlides(d)[0],false,1)", STATIC)
                norm = lambda h: re.sub(r"\s+", " ", re.sub(r' (data-ln|title)="[^"]*"', "", h))   # noqa: E731
                paths = lambda h: [re.sub(r"-0\b(?!\.)", "0", x) for x in re.findall(r'<path d="([^"]+)"', h)]   # noqa: E731
                one, two = norm(js), norm(generate.ppt_slide_html(STATIC["slides"][0], 1))
                ok(paths(one) == paths(two), "the same drawings", [(a, z) for a, z in zip(paths(one), paths(two)) if a != z][:1])
                ok(one.count("is-linked") == two.count("is-linked") and one.count("wd-ln") == two.count("wd-ln") == 1, "the same marks", (one.count("is-linked"), two.count("is-linked")))
            await c.close()
        await b.close()
    print(n, "checks,", bad, "failed")
    sys.exit(bool(bad))
asyncio.run(main())
