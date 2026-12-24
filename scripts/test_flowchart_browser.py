"""Flowchart Creator in Chrome: builds a flowchart by hand (mouse, touch and keyboard), runs it, checks undo, files, pictures and layout at four widths.
Build the site first. Run: python3 scripts/test_flowchart_browser.py [folder for pictures]"""
import functools, http.server, json, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/tools/flowchart-creator.html"
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if SHOTS: SHOTS.mkdir(parents=True, exist_ok=True)
bad = n = 0
def ok(good, label, extra=""):
    global bad, n
    n += 1
    if not good:
        bad += 1
        print("FAIL", label, extra)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    def page(w, theme="light", h=900, first=True):
        ph = w < 1000
        c = b.new_context(viewport={"width": w, "height": h}, has_touch=ph, is_mobile=ph, accept_downloads=True)
        c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}')}}catch(e){{}}")
        g = c.new_page()
        g.errs = []
        g.on("pageerror", lambda e: g.errs.append(str(e)))
        g.on("dialog", lambda d: d.accept())
        g.goto(URL)
        g.wait_for_selector("[data-shape]")
        if first: g.locator("[data-example]").select_option(label="Pass or fail (one decision)")
        return g
    def shot(g, name, sel="[data-stage]"):
        if SHOTS: g.locator(sel).screenshot(path=str(SHOTS / f"{name}.png"))
    def msg(g): return g.locator("[data-message]").inner_text()
    def found(g): return g.locator("[data-checked]").inner_text()
    def shape(g, text): return g.locator(f'[data-shape][aria-label*="{text}"]')

    for w in (390, 1280):
        g = page(w)
        press = (lambda q: q.tap()) if w == 390 else (lambda q: q.click())
        def add(kind, text=None):
            press(g.locator(f'[data-add="{kind}"]'))
            if text is not None: g.locator(".fc [data-text]").fill(text)
        # Run the first example
        press(g.locator("[data-end]"))
        ok(g.locator("[data-answer]").is_visible(), f"{w}: asks for Score")
        g.locator("[data-answer]").fill("62"); g.locator("[data-answer]").press("Enter")
        ok(g.locator("[data-output]").inner_text() == "Pass", f"{w}: Pass", g.locator("[data-output]").inner_text())
        g.locator("[data-why] summary").click(); g.wait_for_selector("[data-whybody] li")
        ok("62 >= 50" in g.locator("[data-whybody]").inner_text(), f"{w}: steps explained")
        # Build a loop by hand: count down from 3
        press(g.locator("[data-clear]"))
        ok(g.locator("[data-shape]").count() == 0, f"{w}: cleared")
        add("terminator"); add("process", "Count <- 3"); add("output", "OUTPUT Count"); add("process", "Count <- Count - 1"); add("decision", "Count = 0?"); add("terminator")
        ok("←" in g.locator(".fc [data-text]").input_value() or shape(g, "Count ← 3").count() == 1, f"{w}: <- becomes an arrow")
        ok(g.locator("[data-line]").count() == 5, f"{w}: five arrows", g.locator("[data-line]").count())
        # The No arrow, from a dot to a symbol
        d = shape(g, "Count = 0?")
        d.scroll_into_view_if_needed()
        press(d.locator(".fc-shape").first)
        right = d.locator('[data-pin="right"] .fc-dot')
        if w == 390:
            right.tap(force=True); shape(g, "OUTPUT Count").locator(".fc-shape").first.tap()
        else:
            a = right.bounding_box(); t = shape(g, "OUTPUT Count"); t.scroll_into_view_if_needed(); a = right.bounding_box(); z = t.locator(".fc-shape").first.bounding_box()
            g.mouse.move(a["x"] + 5, a["y"] + 5); g.mouse.down(); g.mouse.move(z["x"] + 60, z["y"] + 20, steps=5); g.mouse.up()
        ok("Arrow added for No" in msg(g), f"{w}: No arrow", msg(g))
        ends = g.evaluate(r"""() => { const nums = (e, a) => e.getAttribute(a).match(/-?[\d.]+/g).map(Number);
          const top = nums(document.querySelector('[aria-label*="OUTPUT Count"]'), "transform");
          return [...document.querySelectorAll(".fc-line .fc-wire")].filter(e => { const q = nums(e, "d"); return q.at(-1) === top[1] && q.at(-2) === top[0]; }).length; }""")
        ok(ends == 2, f"{w}: both arrows go into the top of OUTPUT Count", ends)
        press(g.locator("[data-check]"))
        ok("No problems" in found(g), f"{w}: check", found(g) + g.locator("[data-problems]").inner_text())
        press(g.locator("[data-end]"))
        ok(g.locator("[data-output]").inner_text().split() == ["3", "2", "1"], f"{w}: counts down", g.locator("[data-output]").inner_text())
        ok(g.locator(".fc-table tbody tr").count() == 7, f"{w}: trace rows", g.locator(".fc-table tbody tr").count())
        shot(g, f"loop-{w}")
        # Undo and redo, swap, delete closes the gap
        press(g.locator("[data-undo]")); ok(g.locator("[data-line]").count() == 5, f"{w}: undo the arrow")
        press(g.locator("[data-redo]")); ok(g.locator("[data-line]").count() == 6, f"{w}: redo")
        press(shape(g, "Count ← Count").locator(".fc-shape").first); press(g.locator("[data-delete]"))
        ok(g.locator("[data-line]").count() == 5 and g.locator("[data-shape]").count() == 5, f"{w}: delete closes the gap")
        press(g.locator("[data-check]")); ok("No problems" in found(g), f"{w}: check after delete", found(g))
        # An endless loop is stopped
        press(g.locator("[data-end]")); ok("may never end" in g.locator("[data-now]").inner_text(), f"{w}: endless loop", g.locator("[data-now]").inner_text())
        press(g.locator("[data-stop]"))
        # Add in between
        press(shape(g, "Count ← 3").locator(".fc-shape").first); add("process", "Total ← 0")
        ok(g.locator("[data-line]").count() == 6, f"{w}: in between")
        press(g.locator("[data-check]")); ok("problem" not in found(g).replace("No problems", ""), f"{w}: still joined", found(g))
        # Problems are listed and lead to the symbol
        press(g.locator("[data-clear]")); add("process", "INPUT x"); press(g.locator("[data-check]"))
        ok(g.locator("[data-problems] li").count() == 5, f"{w}: problems", g.locator("[data-problems]").inner_text())
        # Pseudocode, right and wrong
        g.locator("[data-codebox] summary").click()
        g.locator("[data-code]").fill("IF X > 1\nOUTPUT X"); press(g.locator("[data-draw]"))
        ok("THEN" in g.locator("[data-codemessage]").inner_text(), f"{w}: pseudocode mistake")
        g.locator("[data-code]").fill("Is it raining\nIF Is it raining? THEN\nTake a coat\nELSE\nTake a hat\nENDIF"); press(g.locator("[data-draw]"))
        ok(g.locator("[data-shape]").count() == 6, f"{w}: pseudocode drawn")
        for _ in range(3): press(g.locator("[data-step]"))
        ok(g.locator("[data-no]").is_visible(), f"{w}: asks a person")
        press(g.locator("[data-no]")); press(g.locator("[data-step]"))
        ok("hat" in g.locator("[data-now]").inner_text(), f"{w}: No leads to the hat", g.locator("[data-now]").inner_text())
        # Every example runs by itself with Run
        for i in range(9):
            g.locator("[data-example]").select_option(str(i))
            ok(g.locator("[data-shape]").count() > 4, f"{w}: example {i}")
        g.locator("[data-example]").select_option(label="Times table (count with a loop)"); g.locator("[data-speed]").fill("10")
        press(g.locator("[data-auto]")); g.wait_for_selector("[data-ask]:not([hidden])")
        ok(g.locator("[data-auto]").inner_text() == "Pause", f"{w}: Pause while waiting")
        g.locator("[data-answer]").fill("4"); g.locator("[data-answer]").press("Enter")
        g.wait_for_timeout(1500); shot(g, f"run-{w}")
        g.wait_for_function("document.querySelector('[data-output]').textContent.includes('5 x 4 = 20')", timeout=20000)
        # Files
        with g.expect_download() as dl: press(g.locator("[data-save]"))
        f = dl.value.path(); data = json.loads(Path(f).read_text(encoding="utf-8"))
        ok(data["app"] == "computelounge-flowchart" and dl.value.suggested_filename == "my-flowchart.json", f"{w}: saved")
        with g.expect_download() as dl: press(g.locator("[data-picture]"))
        ok(Path(dl.value.path()).read_bytes()[:4] == b"\x89PNG", f"{w}: picture")
        press(g.locator("[data-clear]"))
        g.locator("[data-file]").set_input_files({"name": "x.json", "mimeType": "application/json", "buffer": json.dumps(data).encode()})
        g.wait_for_timeout(300); ok(g.locator("[data-shape]").count() == 8, f"{w}: opened", g.locator("[data-shape]").count())
        g.locator("[data-file]").set_input_files({"name": "y.json", "mimeType": "application/json", "buffer": b"{}"})
        g.wait_for_timeout(300); ok("could not be opened" in msg(g), f"{w}: wrong file")
        # Run glides to the board
        g.evaluate("scrollTo(0, 0)"); g.wait_for_timeout(200)
        g.evaluate("document.querySelector('[data-auto]').click()"); g.wait_for_timeout(1500)
        box = g.locator("[data-frame]").bounding_box(); run = g.locator("[data-auto]").bounding_box()
        ok(60 <= box["y"] <= 140 and run["y"] + run["height"] < 900, f"{w}: Run scrolls to the board, and Run can still be seen", (box, run))
        if SHOTS: g.screenshot(path=str(SHOTS / f"scrolled-{w}.png"))
        press(g.locator("[data-stop]"))
        # Full screen
        press(g.locator("[data-full]")); g.wait_for_timeout(400)
        if SHOTS: g.screenshot(path=str(SHOTS / f"full-{w}.png"))
        r = g.locator("[data-frame]").bounding_box(); ok(r["height"] > 300, f"{w}: full screen board", r)
        press(g.locator("[data-full]")); g.wait_for_timeout(200)
        ok(not g.errs, f"{w}: no errors", g.errs)
        g.context.close()

    # Live pictures: the ride opens, the password lets you in or keeps you out; the picture goes when the board is cleared and Undo brings it back
    for w in (390, 1280):
        g = page(w, first=False)
        press = (lambda q: q.tap()) if w == 390 else (lambda q: q.click())
        end = lambda: g.locator("[data-scene] strong").inner_text()
        def run_with(*values):
            press(g.locator("[data-end]"))
            for v in values: g.locator("[data-answer]").fill(v); g.locator("[data-answer]").press("Enter")
        ok(end() == "Who is next?", f"{w}: the ride waits", end())
        run_with("139"); ok("stays shut" in end() and g.locator(".fs.is-on").count() == 0, f"{w}: too short", end())
        run_with("140"); g.wait_for_timeout(900); ok("wheel turns" in end() and g.locator(".fs.is-on").count() == 1, f"{w}: the wheel turns", end())
        if SHOTS: g.screenshot(path=str(SHOTS / f"ride-{w}.png"))
        g.locator("[data-example]").select_option(label="Password with three tries")
        run_with("cat"); g.wait_for_timeout(800)
        ok("Wrong tries: 1" in end(), f"{w}: one wrong password", end())
        a, z = g.locator("[data-answer]").bounding_box(), g.locator("[data-scene] svg").bounding_box()
        ok(a["y"] > 60 and z["y"] + z["height"] < 900, f"{w}: the answer box and the picture are on the screen", (a, z))
        if SHOTS: g.screenshot(path=str(SHOTS / f"password-{w}.png"))
        g.locator("[data-answer]").fill("tiger7"); g.locator("[data-answer]").press("Enter"); ok("logged in" in end(), f"{w}: let in", end())
        run_with("a", "b", "c"); g.wait_for_timeout(500); ok("locked out" in end(), f"{w}: kept out", end())
        if SHOTS: g.screenshot(path=str(SHOTS / f"locked-{w}.png"))
        press(g.locator("[data-clear]")); ok(g.locator("[data-scene]").is_hidden(), f"{w}: no picture on an empty board")
        press(g.locator("[data-undo]")); ok(g.locator("[data-scene]").is_visible() and end() == "It waits for a password.", f"{w}: Undo brings it back")
        ok(not g.errs, f"{w}: pictures, no errors", g.errs)
        g.context.close()

    # Keyboard only
    g = page(1280)
    s = shape(g, "INPUT Score"); s.focus(); g.keyboard.press("ArrowRight"); ok("INPUT" in g.evaluate("document.activeElement.getAttribute('aria-label')"), "keyboard: focus stays")
    g.keyboard.press("Enter"); g.keyboard.type("INPUT Mark"); g.keyboard.press("Escape")
    ok(shape(g, "INPUT Mark").count() == 1 and "Mark" in g.evaluate("document.activeElement.getAttribute('aria-label')"), "keyboard: text changed")
    g.keyboard.press("Control+z"); ok(shape(g, "INPUT Score").count() == 1, "keyboard: undo")
    shape(g, "INPUT Score").focus(); g.keyboard.press("Enter"); g.locator("[data-join]").select_option(label='OUTPUT "Pass"')
    ok("Arrow moved" in msg(g), "keyboard: join from the list", msg(g))
    # Dragging a symbol, and typing a long text pushes the ones below down
    g.locator("[data-example]").select_option(label="Pass or fail (one decision)")
    g.locator("[data-frame]").evaluate("e => e.scrollIntoView({ block: 'center' })"); g.wait_for_timeout(900); t = shape(g, "Try again"); z = t.locator(".fc-shape").first.bounding_box(); g.mouse.move(z["x"] + 40, z["y"] + 20); g.mouse.down(); g.mouse.move(z["x"] + 100, z["y"] + 60, steps=6); g.mouse.up()
    ok(abs(t.locator(".fc-shape").first.bounding_box()["x"] - z["x"] - 60) < 14, "drag moves a symbol")
    before = shape(g, "Score >= 50").get_attribute("transform"); shape(g, "INPUT Score").locator(".fc-shape").first.click(); g.locator(".fc [data-text]").fill("INPUT Score\nINPUT Name\nINPUT Year")
    ok(shape(g, "Score >= 50").get_attribute("transform") != before, "a taller symbol pushes the rest down")
    ok(not g.errs, "keyboard: no errors", g.errs)
    g.context.close()

    # The board in a lesson: a fixed chart that can only be run, and a task with some symbols, marked by test()
    g = page(1280)
    g.evaluate('''() => { const a = document.createElement("div"), c = document.createElement("div"); a.id = "fixed"; c.id = "task"; document.querySelector("main").append(a, c);
      FlowchartBoard.create(a, { code: 'OUTPUT "Hi"', edit: false }); window.task = FlowchartBoard.create(c, { symbols: ["terminator", "input", "output"], check: false, run: false }); }''')
    ok(g.locator("#fixed [data-add], #fixed [data-pin]").count() == 0, "lesson: a fixed chart has no edit buttons")
    g.locator("#fixed [data-end]").click(); ok(g.locator("#fixed [data-output]").inner_text() == "Hi", "lesson: a fixed chart runs")
    ok(g.locator("#task [data-add]").count() == 3 and g.locator("#task [data-step]").count() == 0, "lesson: only the chosen symbols")
    ok(not g.evaluate("task.test([{ in: ['Ada'], out: ['Hi Ada'] }]).pass"), "lesson: an empty board fails")
    for k, t in (("terminator", None), ("input", "INPUT Name"), ("output", 'OUTPUT "Hi ", Name'), ("terminator", None)):
        g.locator(f'#task [data-add="{k}"]').click()
        if t: g.locator("#task [data-text]").fill(t)
    ok(g.evaluate("task.test([{ in: ['Ada'], out: ['Hi Ada'] }]).pass"), "lesson: the right flowchart passes")
    ok(not g.errs, "lesson: no errors", g.errs)
    g.context.close()

    # Layout: no sideways scrolling, buttons big enough on a phone
    for w in (320, 390, 768, 1024, 1280):
        for theme in ("light", "dark"):
            g = page(w, theme, first=False)
            ok(g.evaluate("document.documentElement.scrollWidth") <= w, f"{w} {theme}: page width", g.evaluate("document.documentElement.scrollWidth"))
            if w == 390:
                small = g.evaluate("[...document.querySelectorAll('.fc button')].filter(b=>b.offsetParent&&b.offsetHeight<36).map(b=>b.textContent+b.offsetHeight)")
                ok(not small, "small buttons", small)
            if SHOTS and w != 1024: g.screenshot(path=str(SHOTS / f"page-{w}-{theme}.png"), full_page=True)
            g.context.close()
    b.close()
print(n, "checks,", bad, "failed")
sys.exit(1 if bad else 0)
