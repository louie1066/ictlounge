"""PowerPoint for IGCSE ICT Section 5: video, sound, animated images, Animation Painter and hidden slides, in the editor and in the slide show, in Chrome, on a test page of its own.
Run: python3 scripts/test_powerpoint_igcse_media.py"""
import asyncio, json, sys
from pathlib import Path

from playwright.async_api import async_playwright

R = str(Path(__file__).resolve().parent.parent) + "/"
OUT = Path("/tmp/proto")   # the test page and the pictures go here
OUT.mkdir(exist_ok=True)
DECK = {"slides": [{"layout": "title", "title": "Marbles"}, {"layout": "two", "title": "A run", "body": ["It rolls", "It jumps"], "body2": [""]}, {"layout": "content", "title": "Bell", "body": ["Listen"]}, {"layout": "content", "title": "Things to do", "body": ["Race", "Build"]},
                   {"layout": "content", "title": "Staff rota", "body": ["Ines"]}, {"layout": "two", "title": "Visit", "body": ["Open", "Free"], "body2": [""]}],
        "tools": ["show", "pic", "video", "audio", "playback", "exact", "alt", "transitions", "animations", "anpaint", "hide", "delete"], "pics": ["spinningwheel", "wheelstill", "cat"], "at": 2}
PAGE = lambda th, deck: f'''<!doctype html><html data-theme="{th}"><meta name=viewport content="width=device-width"><base href="file://{R}powerpoint-igcse/"><link rel=stylesheet href="../css/styles.css"><body class="lesson"><main class="lesson" style="padding:12px;max-width:1000px;margin:auto"><div id=m></div></main>
<script src="../js/word-course.js"></script><script src="../js/powerpoint-igcse.js"></script><script src="../js/powerpoint-course.js"></script>
<script>window.D={json.dumps(deck)};window.ED="";window.go=function(e){{m.innerHTML="";window.E=PowerPointCourse.buildDeck(m,{{deck:D,edits:e,onChange:function(x){{ED=x}}}})}};go("")</script>'''   # noqa: E731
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
        for w, th, calm in ((1280, "light", False), (768, "dark", False), (390, "light", False), (1024, "dark", True)):
            phone = w < 768
            c = await b.new_context(viewport={"width": w, "height": 900}, has_touch=phone, is_mobile=phone, reduced_motion="reduce" if calm else "no-preference")
            pg = await c.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            (OUT / "m.html").write_text(PAGE(th, DECK), encoding="utf-8")
            await pg.goto("file:///tmp/proto/m.html")
            press = pg.tap if phone else pg.click
            st = lambda: pg.evaluate("()=>E.state().slides.map(s=>({pics:s.pics,mov:s.mov,ex:s.ex}))")   # noqa: E731
            says = lambda: pg.evaluate("[...document.querySelectorAll('.wd-status')].filter(x=>!x.closest('.ppt-ed')).map(x=>x.textContent).join('')")   # noqa: E731
            check = lambda c: pg.evaluate("c=>PowerPointCourse.runChecks([c],E.state())[0]", {"label": "x", "fail": "{got}", **c})   # noqa: E731
            V, A = {"pic": "marblerun"}, {"pic": "finishbell"}
            r = await check({"type": "media", "slide": 2, "of": V})
            ok(r["message"] == "is not on slide 2 yet", f"{w} no video yet", r)
            await press(".ppt-rb-video")
            ok(await pg.locator(".ppt-gallery [data-pick]").count() == 3, f"{w} three videos")
            await press("[data-pick=marblerun]")
            s = await st()
            ok(s[1]["pics"][0]["box"] == "body2" and s[1]["pics"][0]["an"] == {"k": "play", "n": 1} and "st" not in s[1]["pics"][0], f"{w} the video is in the empty box, in the click sequence", s[1])
            ok((await check({"type": "media", "slide": 2, "of": V, "start": "auto", "side": "right"}))["message"] == "has the Start setting In Click Sequence", f"{w} start message")
            ok(await pg.locator(".ppt-pb-start").is_visible() and not await pg.locator(".ppt-pb-clipicon").is_visible(), f"{w} the buttons of a video")
            await pg.screenshot(path=str(OUT / f"media-{w}.png"))
            await press(".ppt-pb-start"); await press(".ppt-choices >> text=Automatically")
            ok((await check({"type": "media", "slide": 2, "of": V, "start": "auto", "side": "right"}))["ok"], f"{w} automatically")
            # sound: middle of the slide, not in a box
            await press(".ppt-thumb >> nth=2"); await press(".ppt-rb-audio"); await press("[data-pick=finishbell]")
            s = await st()
            ok(s[2]["pics"][0]["box"] == "" and s[2]["pics"][0]["w"] == 2.2, f"{w} the icon", s[2]["pics"])
            await press(".ppt-pb-start"); await press(".ppt-choices >> text=When Clicked On")
            s = await st()
            ok(s[2]["pics"][0]["st"] == "click" and "an" not in s[2]["pics"][0], f"{w} when clicked on has no turn", s[2]["pics"])
            await press(".ppt-pb-clipicon"); ok((await check({"type": "media", "slide": 3, "of": A, "hide": True}))["ok"], f"{w} hidden icon")
            await press(".ppt-pb-clipicon")
            await press(".ppt-pb-exact >> visible=true"); await pg.fill("[data-cm=x]", "30.5"); await pg.keyboard.press("Enter"); await pg.fill("[data-cm=y]", "15.8"); await pg.keyboard.press("Enter")
            ok((await check({"type": "media", "slide": 3, "of": A, "corner": "br", "start": "click"}))["ok"], f"{w} in the corner", await check({"type": "media", "slide": 3, "of": A, "corner": "br"}))
            await press(".ppt-mb-anim"); ok("own Start setting" in await says(), f"{w} no animation for a clip", await says())
            # an animated image is in Pictures
            await press(".ppt-thumb >> nth=5"); await press(".ppt-rb-pic")
            ok(await pg.locator(".ppt-gallery [data-pick]").count() == 3, f"{w} the pictures of the deck")
            await press("[data-pick=spinningwheel]")
            # Animation Painter: from the list on slide 4 to the list on slide 6
            await press(".ppt-thumb >> nth=3"); await press(".ppt-slide.is-live .ppt-box-body"); await press(".ppt-mb-anpaint"); ok("no animation to copy" in await says(), f"{w} nothing to copy", await says())
            await press(".ppt-slide.is-live .ppt-box-body"); await press(".ppt-mb-anim"); await press(".ppt-choices >> text=Appear"); await pg.wait_for_timeout(700)
            await press(".ppt-slide.is-live .ppt-box-body"); await press(".ppt-mb-anpaint")
            ok(await pg.get_attribute(".ppt-mb-anpaint", "aria-pressed") == "true", f"{w} the painter is on")
            await press(".ppt-thumb >> nth=5"); await press(".ppt-slide.is-live .ppt-box-body"); await pg.wait_for_timeout(100)
            s = await st()
            ok(s[5]["mov"].get("box", {}).get("body") == {"k": "appear", "n": 1, "by": True} and await pg.get_attribute(".ppt-mb-anpaint", "aria-pressed") == "false", f"{w} painted", s[5])
            want = {"type": "moving", "of": [[4, "body"], [6, "body"]], "is": "appear", "by": True}
            ok((await check(want))["ok"], f"{w} moving", await check(want))
            ok((await check({**want, "of": [[4, "body"]]}))["message"] == "On slide 6, something else moves too", f"{w} moving, too much")
            # hide
            await press(".ppt-thumb >> nth=4")
            if phone: await press(".ppt-rb-hide")
            else: await pg.click(".ppt-thumb >> nth=4", button="right"); await pg.click(".ppt-menu >> text=Hide Slide")
            ok((await check({"type": "hidden", "slides": [5]}))["ok"] and "is hidden" in await says(), f"{w} hidden", await says())
            ok((await check({"type": "hidden", "slides": [4]}))["message"] == "Slide 5 is hidden, and should not be", f"{w} hidden message")
            ok(await pg.locator(".ppt-thumb-n.is-cut").count() == 1 and "Unhide" in await pg.inner_text(".ppt-rb-hide"), f"{w} the line through the number")
            await pg.screenshot(path=str(OUT / f"hidden-{w}.png"))
            ok(await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), f"{w} no sideways scrolling")
            # saved work
            ok(await pg.evaluate("()=>{let a=ED,x=JSON.stringify(E.state().slides.map(s=>[s.pics,s.mov,s.ex]));go(a);return JSON.stringify(E.state().slides.map(s=>[s.pics,s.mov,s.ex]))===x&&E.edits()===a}"), f"{w} saved work")
            # the show
            await press(".ppt-rb-show"); await press(".ppt-show-btn >> text=Next"); await pg.wait_for_timeout(900)
            v = await pg.evaluate("()=>{let v=document.querySelector('.ppt-show video');return v?[v.currentTime>0,v.muted,v.error&&v.error.message]:document.querySelectorAll('.ppt-show .ppt-clipbtn').length}")
            ok(v == 1 if calm else v == [True, True, None], f"{w} the video starts by itself", v)
            if calm: await press(".ppt-clipbtn"); await pg.wait_for_timeout(500); ok(await pg.evaluate("document.querySelector('.ppt-show video').currentTime>0"), f"{w} with a click on Play")
            if w == 1280: await pg.screenshot(path=str(OUT / "show-video.png"))
            await press(".ppt-show-btn >> text=Next")
            ok(await pg.locator(".ppt-show video").count() == 0 and await pg.locator(".ppt-show .ppt-clipbtn").count() == 1, f"{w} slide 3 waits for a click on the sound")
            await press(".ppt-show .ppt-clipbtn"); note = await pg.inner_text(".ppt-show-note")
            ok("sound is off" in note, f"{w} the sound is off", note)
            await press(".ppt-show-sound"); await pg.wait_for_timeout(200); ok(await pg.inner_text(".ppt-show-sound") != "", f"{w} sound on")
            ok(await pg.inner_text(".ppt-show-n") == "3 / 6", f"{w} still slide 3")
            for _ in range(4): await press(".ppt-show-btn >> text=Next")   # slide 4 and its two points, then slide 6
            ok(await pg.inner_text(".ppt-show-n") == "6 / 6", f"{w} slide 5 is skipped", await pg.inner_text(".ppt-show-n"))
            src = await pg.get_attribute(".ppt-show .is-gif img", "src")
            ok(src.endswith(".svg" if calm else ".gif"), f"{w} the animated image", src)
            if not calm and w == 1280: await pg.wait_for_timeout(5200); ok((await pg.get_attribute(".ppt-show .is-gif img", "src")).endswith(".svg") and await pg.locator(".ppt-show .ppt-clipbtn").count() == 1, f"{w} it stops after 5 seconds")
            await pg.keyboard.press("ArrowLeft"); ok(await pg.inner_text(".ppt-show-n") == "4 / 6", f"{w} back skips it too")
            await pg.keyboard.press("End"); await pg.keyboard.press("ArrowRight"); await pg.keyboard.press("ArrowRight"); await pg.keyboard.press("ArrowRight"); await pg.wait_for_timeout(200)
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(800)
            ok(await pg.locator(".ppt-show").count() == 0, f"{w} the show is over")
            ok((await check({"type": "show"}))["ok"], f"{w} the whole show ran", await pg.evaluate("E.state().shows"))
            await press(".ppt-thumb >> nth=4"); await press(".ppt-rb-hide"); await press(".ppt-rb-undo"); ok((await check({"type": "hidden", "slides": [5]}))["ok"], f"{w} undo")
            ok(not errs, f"{w} page errors", errs)
            await c.close()
        await b.close()
    print(n, "checks,", bad, "failed")
    sys.exit(bool(bad))
asyncio.run(main())
