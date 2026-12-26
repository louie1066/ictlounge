"""Browser tests for Code Like It's 1982: every task (starter fails, solution passes), typing one line at a time, examples, notes, the game on the
start page, Stop, Save, and page widths 390/768/1280 in light and dark. Expected: bad 0.
Run: python3 generate.py, then python3 -m http.server 8765 -d build, then python3 scripts/test_basic_course.py
Lessons come from course.json, so a new section is tested by itself. Screenshots go to /tmp/t."""
import json
import os
import re
from playwright.sync_api import sync_playwright

os.makedirs("/tmp/t", exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "http://localhost:8765/basic-course/"
C = ROOT + "/content/basic-course/"
SECTIONS = [s for s in json.load(open(C + "course.json"))["sections"] if s.get("file")]
LES = [l for s in SECTIONS for l in json.load(open(C + s["file"]))["lessons"]]
SHOW = "document.querySelectorAll('[data-pc-step]').forEach(s=>s.classList.add('is-current'));document.querySelectorAll('details').forEach(d=>d.open=true)"
bad = n = 0
errs = []
ENDED = re.compile("finished|stopped at line|Stopped")   # STOP ends a program too


def chk(ok, *a):
    global bad, n
    n += 1
    if not ok:
        bad += 1
        print("BAD", *a)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None, args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 1280, "height": 1000}, accept_downloads=True)
    ctx.route("**/*", lambda r: r.continue_() if "localhost" in r.request.url or r.request.url.startswith(("data:", "blob:")) else r.abort())

    def never_ends(box):   # GO TO programs: they are stopped with the Stop button
        return box.page.evaluate("c=>BasicCourse.run(c,Array(9).fill(7)).endless", box.locator("textarea").first.input_value())

    def ran(box, answers=()):   # waits until the program has ended (the page may glide to the screen before it starts). INPUT gets the answers, then 7
        answers = [str(a) for a in answers]
        if never_ends(box):
            # the loading screen takes about 1.5 seconds
            box.page.wait_for_timeout(2600)
            stop = box.locator(".bs-bar .bs-btn").first
            chk(stop.is_visible(), "Stop shows for an endless program")
            stop.click()
            box.page.wait_for_timeout(100)
            return
        for _ in range(260):
            if box.locator(".bs-ask").is_visible():
                box.locator(".bs-field").fill(answers.pop(0) if answers else "7")
                box.locator(".bs-field").press("Enter")
            if box.locator(".bs-status").inner_text(timeout=1000) not in ("", "Loading…") or box.locator(".py-help").is_visible():
                break
            box.page.wait_for_timeout(50)

    def page(url, c=ctx):
        pg = c.new_page()
        pg.on("pageerror", lambda e: errs.append(url + " " + str(e)))
        pg.goto(B + url)
        return pg

    # 1. every task: the starter fails, the solution passes. Every example runs without a mistake
    for les in LES:
        pg = page(les["id"] + ".html")
        pg.evaluate(SHOW)
        for i, box in enumerate(pg.locator("[data-pc-task]").all()):
            t = json.loads(box.get_attribute("data-task"))
            box.locator(".pc-submit").click()
            chk("Not yet" in box.locator(".pc-result").inner_text(), les["id"], i, "starter")
            if t.get("typein"):
                typed = [l for l in t["solution"].split("\n") if l not in t["starter"].split("\n")]
                gone = [l.split()[0] for l in t["starter"].split("\n") if l.split()[0] not in [s.split()[0] for s in t["solution"].split("\n")]]
                for line in typed + gone + ["LIST"]:
                    box.locator(".bsc-type-box").fill(line)
                    box.locator(".bsc-type-box").press("Enter")
                    pg.wait_for_timeout(80)
                chk(box.locator("textarea.ce-area").input_value() == t["solution"], les["id"], "typed program", box.locator("textarea.ce-area").input_value())
            else:
                box.locator("textarea.ce-area").fill(t["solution"])
                box.locator(".py-run").click()
                pg.wait_for_timeout(100)
                ran(box, t.get("inputs", []))
                chk(ENDED.search(box.locator(".bs-status").inner_text()) and not box.locator(".py-help").is_visible(), les["id"], i, "solution runs")
            box.locator(".pc-submit").click()
            chk("Great work" in box.locator(".pc-result").inner_text(), les["id"], i, "solution", box.locator(".pc-checks").inner_text())
        while pg.locator("[data-pc-try] .pc-try").count():
            pg.locator("[data-pc-try] .pc-try").first.click()
            pg.wait_for_timeout(400)
        for ex in pg.locator(".pc-example").all():
            if ex.locator(".py-run").count():
                ex.locator(".py-run").click()
                ran(ex)
                chk(ENDED.search(ex.locator(".bs-status").inner_text()) and not ex.locator(".py-help").is_visible(), les["id"], "example", ex.locator("textarea").input_value())
        pg.close()

    # 2. notes: every example, starter and solution
    for s in SECTIONS:
        pg = page(f"section-{s['number']}-notes.html")
        for c in json.load(open(C + s["notes"]))["concepts"]:
            for t in c["practice"]:
                r = pg.evaluate("([a,b])=>[BasicCourse.run(a),BasicCourse.run(b,Array(9).fill(150))].map(x=>[x.text,x.error&&x.error.message])", ["\n".join(t["starter"]), "\n".join(t["solution"])])
                chk(not r[1][1] and r[1][0], c["id"], t["title"], r)
            for m in c["mistakes"]:
                r = pg.evaluate("a=>{const x=BasicCourse.run(a,Array(9).fill(7));return [x.text,x.error&&x.error.message]}", m["right"])
                chk(not r[1], c["id"], "mistake", m["right"], r)
        pg.locator(".pc-try").first.click()
        pg.wait_for_timeout(400)
        pg.locator(".py-run").first.click()
        ran(pg.locator(".pc-editor").first)
        chk(ENDED.search(pg.locator(".bs-status").first.inner_text()), "notes Try it", pg.locator(".bs-status").first.inner_text())
        pg.close()

    # 2b. the last lesson: the certificate takes the name and prints only the certificate, and the finished game can be downloaded
    if any(l.get("certificate") for l in LES):
        pg = page([l["id"] for l in LES if l.get("certificate")][-1] + ".html")
        pg.evaluate("window.print=()=>{window.printed=document.body.classList.contains('lc-print-cert')&&document.querySelector('.lc-print-copy').innerText}")
        pg.evaluate(SHOW + ";document.querySelector('[data-pc-done]').hidden=false")
        pg.locator("[data-lc-cert-input]").fill("Ada")
        pg.locator("[data-lc-cert-print]").click()
        words = pg.evaluate("window.printed||''")
        chk("Ada" in words and "Star Rescue" in words, "certificate", words)
        with pg.expect_download() as d:
            pg.locator("a[download]").click()
        chk("STAR RESCUE" in open(d.value.path(), encoding="utf-8").read(), "the finished game downloads")
        pg.close()

    # 3. a mistake shows the yellow box, Show me selects the line, an endless loop stops, Save downloads, work is kept
    pg = page("your-first-program.html")
    pg.evaluate(SHOW)
    box = pg.locator("[data-pc-task]").first
    box.get_by_role("button", name="Reset code").click()   # part 1 left its solution in this browser
    box.locator(".py-run").click()
    ran(box)
    chk("quote marks" in box.locator(".py-help").inner_text() and "Line 20" in box.locator(".py-help").inner_text(), "yellow box", box.locator(".py-help").inner_text())
    box.locator(".py-goto").click()
    chk(pg.evaluate("()=>{const a=document.activeElement;return a.value.slice(a.selectionStart,a.selectionEnd)}") == "20 PRINT Launch", "Show me line 20")
    box.locator("textarea.ce-area").fill('10 PRINT "x"\n20 GO TO 10')
    box.locator(".py-run").click()
    pg.wait_for_timeout(3000)
    stop = box.locator(".bs-bar .bs-btn").first
    chk(stop.is_visible() and "Stop" in stop.inner_text(), "Stop shows")
    stop.click()
    pg.wait_for_timeout(200)
    chk("Stopped" in box.locator(".pc-status").inner_text(), "stopped")
    box.locator(".pc-submit").click()
    chk("Not yet" in box.locator(".pc-result").inner_text(), "endless program is marked")
    with pg.expect_download() as d:
        box.get_by_role("button", name="Save", exact=True).click()
    chk(d.value.suggested_filename.endswith(".bas"), d.value.suggested_filename)
    pg.wait_for_timeout(600)
    pg.reload()
    chk("GO TO 10" in pg.locator("[data-pc-task] textarea.ce-area").first.input_value(), "work kept")
    pg.close()

    # 3b. the loading screen: it shows, a tap skips it, Stop ends it, and the program then runs again
    pg = page("your-first-program.html")
    pg.evaluate(SHOW)
    box = pg.locator("[data-pc-task]").first
    box.locator("textarea.ce-area").fill('10 PRINT "hi"')
    words = box.locator(".bs-status")
    for how in ("wait", "tap", "key", "stop", "wait"):
        box.locator(".py-run").click()
        pg.wait_for_function("e=>e.textContent==='Loading…'", arg=words.element_handle())
        if how == "tap":
            box.locator(".bs-canvas").click()
        if how == "key":
            pg.keyboard.press("a")
        if how == "stop":
            box.locator(".bs-bar .bs-btn").first.click()
        pg.wait_for_timeout(1700 if how == "wait" else 400)
        chk(("Stopped" if how == "stop" else "finished") in words.inner_text(), "loading", how, words.inner_text())
    pg.close()

    # 3c. INPUT: a word for a number is refused, the button and Enter both work, two questions, Stop while it waits. Guess my number, played for real
    if any(l["id"] == "ask-a-question" for l in LES):
        for w in (390, 1280):
            c = b.new_context(viewport={"width": w, "height": 844}, has_touch=w < 700, is_mobile=w < 700)
            c.route("**/*", lambda r: r.continue_() if "localhost" in r.request.url or r.request.url.startswith(("data:", "blob:")) else r.abort())
            pg = page("ask-a-question.html", c)
            pg.evaluate(SHOW)
            box = pg.locator("[data-pc-task]").last
            field, words = box.locator(".bs-field"), box.locator(".bs-status")
            box.locator("textarea.ce-area").fill('10 INPUT "Name? ";n$\n20 INPUT "Age? ";a\n30 PRINT n$;a+1')
            box.locator(".py-run").click()
            field.wait_for(state="visible")
            chk(field.evaluate("e=>e===document.activeElement") and field.get_attribute("inputmode") == "text", w, "the answer box is ready")
            chk(pg.evaluate("e=>{const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}", field.element_handle()), w, "the answer box is in view")
            chk(pg.evaluate("e=>{const r=e.getBoundingClientRect();return e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))}", box.locator(".bs-ask button").element_handle()), w, "nothing covers Enter")
            pg.screenshot(path=f"/tmp/t/input-{w}.png")
            field.fill("Ann")
            box.locator(".bs-ask button").click()
            pg.wait_for_function("e=>e.inputMode==='decimal'", arg=field.element_handle())
            field.fill("ten")
            field.press("Enter")
            chk("Type a number" in box.locator(".bs-hint").inner_text(), w, "a word is refused")
            field.fill("12")
            field.press("Enter")
            pg.wait_for_timeout(300)
            chk("finished" in words.inner_text() and not field.is_visible(), w, "INPUT ends", words.inner_text())
            chk(pg.locator(".pc-cheat-fab").is_visible(), w, "the Cheat sheet button is back")
            box.locator(".py-run").click()
            field.wait_for(state="visible")
            box.locator(".bs-bar .bs-btn").first.click()
            chk("Stopped" in words.inner_text() and not field.is_visible(), w, "Stop while INPUT waits", words.inner_text())
            pg.close()
            # The project, played for real: random numbers, so the picture ends with Yes! or It was
            pg = page("section-2-quiz-and-project.html", c)
            pg.evaluate(SHOW)
            box = pg.locator("[data-pc-task]").last
            box.locator("textarea.ce-area").fill(json.loads(box.get_attribute("data-task"))["solution"])
            box.locator(".pc-submit").click()   # Submit uses a fixed seed: Run after it must still be random
            seen = set()
            for k in range(8):
                box.locator(".py-run").click()
                pg.wait_for_function("e=>e.textContent==='Loading…'", arg=box.locator(".bs-status").element_handle())   # not the words of the last game
                ran(box, ["5", "3", "8"])
                chk(ENDED.search(words_ := box.locator(".bs-status").inner_text()), w, "game ends", words_)
                seen.add(pg.evaluate("e=>e.toDataURL()", box.locator(".bs-canvas").element_handle()))
            chk(len(seen) > 1, w, "the number is random after Submit")
            box.scroll_into_view_if_needed()
            pg.screenshot(path=f"/tmp/t/guess-{w}.png")
            c.close()

    # 3d. programs that read the keys have left, right and fire buttons on touch screens. Two fingers work together
    if any(l["id"] == "section-6-quiz-and-project" for l in LES):
        for w, touch in ((390, True), (768, True), (1280, False)):
            c = b.new_context(viewport={"width": w, "height": 844}, has_touch=touch, is_mobile=w < 700)
            c.route("**/*", lambda r: r.continue_() if "localhost" in r.request.url or r.request.url.startswith(("data:", "blob:")) else r.abort())
            pg = page("section-6-quiz-and-project.html", c)
            pg.evaluate("i=[...document.querySelectorAll('[data-pc-step]')].findIndex(s=>s.querySelector('[data-pc-task]'));document.querySelectorAll('[data-pc-step]').forEach((s,k)=>s.classList.toggle('is-current',k===i))")
            pg.evaluate("window.keys=[];['keyDown','keyUp'].forEach(n=>{const f=BasicRun.Machine.prototype[n];BasicRun.Machine.prototype[n]=function(k){keys.push(n+k);return f.apply(this,arguments)}})")
            box = pg.locator(".is-current [data-pc-task]")
            box.locator("textarea.ce-area").fill(json.loads(box.get_attribute("data-task"))["solution"])
            box.locator(".py-run").click()
            pg.wait_for_timeout(3000)
            pad = box.locator(".bs-pad")
            chk(pad.is_visible() == touch, w, "touch buttons show only on touch screens")
            if touch:
                for zone in (".bs-key[data-k=p]", ".bs-key[data-k=' ']"):
                    chk(pg.evaluate("e=>{const r=e.getBoundingClientRect(),t=document.elementFromPoint(r.x+r.width*.8,r.y+r.height*.7);return r.bottom<=innerHeight&&e.contains(t)}", box.locator(zone).element_handle()), w, "in view and not covered", zone)
                pg.evaluate("""([m,f])=>{const go=(e,t,id,k)=>{const r=e.getBoundingClientRect();e.dispatchEvent(new PointerEvent(t,{pointerId:id,bubbles:true,clientX:r.x+r.width*k,clientY:r.y+9}))};
                    go(m,'pointerdown',1,.9);go(f,'pointerdown',2,.5);go(m,'pointerup',1,.9);go(f,'pointerup',2,.5)}""", [box.locator(".bs-move").element_handle(), box.locator(".bs-fire").element_handle()])
                chk(pg.evaluate("keys.join()") == "keyDownp,keyDown ,keyUpp,keyUp ", w, "two fingers", pg.evaluate("keys.join()"))
            pg.screenshot(path=f"/tmp/t/pad-{w}.png")
            c.close()

    # 4. a learner's way through lesson 3: only the buttons on the page
    pg = page("line-numbers.html")
    pg.evaluate("localStorage.clear()")
    pg.reload()
    for k in range(3):
        pg.locator(".pc-continue").click()
        pg.wait_for_timeout(150)
    chk(pg.locator(".pc-continue").is_disabled(), "the task locks Continue")
    box = pg.locator(".is-current [data-pc-task]")
    box.get_by_role("button", name="Reset code").click()
    for line in ('25 PRINT "1"', '30 PRINT "Lift off!"', "40", "LIST"):
        box.locator(".bsc-type-box").fill(line)
        box.get_by_role("button", name="Enter", exact=True).click()
        pg.wait_for_timeout(100)
    pg.wait_for_timeout(300)
    pg.screenshot(path="/tmp/t/typein-1280.png")
    box.locator(".pc-submit").click()
    pg.wait_for_timeout(200)
    chk(pg.locator(".pc-continue").is_enabled(), "Continue opens", box.locator(".pc-checks").inner_text())
    pg.close()

    # 5. widths and themes, and the game on the start page
    urls = ["index.html"] + [l["id"] + ".html" for l in LES] + [f"section-{s['number']}-notes.html" for s in SECTIONS]
    for w, h in ((390, 844), (768, 1024), (1280, 1000)):
        for theme in ("light", "dark"):
            c = b.new_context(viewport={"width": w, "height": h}, has_touch=w < 1000, is_mobile=w < 700, color_scheme=theme)
            c.add_init_script(f"localStorage.setItem('fixwise-theme','{theme}')")
            c.route("**/*", lambda r: r.continue_() if "localhost" in r.request.url or r.request.url.startswith(("data:", "blob:")) else r.abort())
            for u in urls:
                pg = page(u, c)
                if u != "index.html":
                    pg.evaluate(SHOW)
                    for _ in range(min(3, pg.locator(".pc-try").count())):
                        pg.locator(".pc-try").first.click()
                pg.wait_for_timeout(250)
                over = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
                chk(over <= 0, u, w, theme, "sideways", over)
                for box in pg.evaluate("[...document.querySelectorAll('.pc-code,textarea.ce-area')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+1).map(e=>(e.value||e.textContent).slice(0,60)+' '+e.scrollWidth+'>'+e.clientWidth)"):
                    chk(False, u, w, "code scrolls", box)
                broken = pg.evaluate("[...document.images].filter(i=>i.getAttribute('src')&&i.loading!=='lazy'&&!i.naturalWidth).map(i=>i.src)")
                chk(not broken, u, "pictures", broken)
                if u == "index.html":
                    game = pg.locator("[data-bsc-game]")
                    game.scroll_into_view_if_needed()
                    game.locator(".bs-start").click()
                    pg.wait_for_timeout(700)
                    chk("Loading" in game.locator(".bs-status").inner_text(), "game loads", w)
                    pg.wait_for_timeout(3000)
                    chk("Loading" not in game.locator(".bs-status").inner_text(), "game loaded", w)
                    chk("Stop" in game.locator(".bs-bar").inner_text(), "game starts", w)
                    pg.screenshot(path=f"/tmp/t/index-{w}-{theme}.png", full_page=True)
                pg.close()
            c.close()
    b.close()
print("checks", n, "bad", bad, "script errors", errs)
