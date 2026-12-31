"""Tries the Circuit Bench (js/circuit-bench.js) in Chrome, with taps, drags and keys, on scripts/circuit_bench_demo.html.
Starts its own server.   python3 scripts/test_circuit_bench.py [folder for screenshots]"""
import functools
import http.server
import pathlib
import sys
import threading

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{server.server_port}/scripts/circuit_bench_demo.html"
bad = []


def check(name, ok, got=""):
    print("ok  " if ok else "FAIL", name, got)
    if not ok:
        bad.append(name)


POINT = """r => { const s = document.querySelector('.cb-board'), a = r.split(':'); let x, y;
  if (a[0] === 'h') { [x, y] = a[1].split(',').map(Number); x *= 24; y *= 24; }
  else { const e = s.querySelector(`[data-dot="${r}"] circle`); x = +e.getAttribute('cx'); y = +e.getAttribute('cy'); }
  const p = s.createSVGPoint(); p.x = x; p.y = y; const q = p.matrixTransform(s.getScreenCTM()); return [q.x, q.y]; }"""

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width, touch, theme in ((390, True, "light"), (768, True, "dark"), (1280, False, "light"), (320, True, "light")):
        page = browser.new_page(viewport={"width": width, "height": 844}, has_touch=touch, color_scheme=theme)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(URL)
        tag = f"{width}px"

        def at(ref):
            page.evaluate("r => { const f = document.querySelector('.cb-frame'), s = document.querySelector('.cb-board'); if (r[0] === 'h') f.scrollLeft = +r.slice(2).split(',')[0] * 24 * s.getBoundingClientRect().width / s.viewBox.baseVal.width - f.clientWidth / 2; document.documentElement.style.scrollBehavior = 'auto'; s.scrollIntoView({block: 'center', behavior: 'instant'}); }", ref)
            return page.evaluate(POINT, ref)

        def tap(ref):
            x, y = at(ref)
            page.touchscreen.tap(x, y) if touch else page.mouse.click(x, y)

        def press(name):
            page.get_by_role("button", name=name, exact=True).click()

        def tab(n):
            page.locator("#tabs button").nth(n).click()

        def shot(n):
            if SHOTS:
                page.evaluate("scrollTo(0, 0)")
                page.screenshot(path=str(SHOTS / f"{width}-{n}.png"), full_page=True)

        amps = lambda i: page.evaluate("i => bench.sim.i(i) * 1000", i)
        # Loose parts: a loop with taps
        check(f"{tag} no sideways scroll", page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        tap("p:B1:0"); tap("p:Z1:0"); tap("p:Z1:1"); tap("p:B1:1")
        check(f"{tag} loop: buzzer sounds", page.evaluate("bench.sim.on('Z1')"), page.locator(".cb-tip").inner_text())
        press("mA"); page.evaluate("c => bench.set(Object.assign(bench.get(), c))", {"probes": ["p:B1:0", "p:B1:1"]})
        check(f"{tag} mA across the battery: warning", "fuse" in page.locator(".cb-tip").inner_text(), page.locator(".cb-screen").inner_text())
        press("Undo"); press("Volts")
        for n, ref in ((0, "p:Z1:0"), (1, "p:Z1:1")):   # tap the probe, then the dot
            box = page.locator(f'[data-probe="{n}"] .cb-clear').bounding_box()
            x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
            page.touchscreen.tap(x, y) if touch else page.mouse.click(x, y)
            tap(ref)
        check(f"{tag} volts across the buzzer", "8.9" in page.locator(".cb-screen").inner_text(), page.locator(".cb-screen").inner_text())
        for name in ("Resistor", "LED", "Switch"):
            page.get_by_role("button", name="Add: " + name, exact=True).click()
        shot("loose")
        press("Show symbols"); shot("symbols"); press("Show pictures")
        n = page.evaluate("bench.get().parts.length"); press("Delete")
        check(f"{tag} delete", page.evaluate("bench.get().parts.length") == n - 1)
        # Drag a part
        box = page.locator('[data-part="R1"]').bounding_box(); was = page.evaluate("bench.get().parts.find(p => p.id === 'R1')")
        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2); page.mouse.down()
        free = page.evaluate("bench.get().parts.map(p => p.y)")
        for dy in range(10, 200, 10):
            page.mouse.move(box["x"] + box["width"] / 2 + 10, box["y"] + box["height"] / 2 + dy)
        page.mouse.up()
        now = page.evaluate("bench.get().parts.find(p => p.id === 'R1')")
        check(f"{tag} drag moves the resistor", (was["x"], was["y"]) != (now["x"], now["y"]), f"{was['x']},{was['y']} to {now['x']},{now['y']}")
        # Breadboard: light the LED
        tab(1)
        tap("h:3,16"); check(f"{tag} joined holes are shown", page.locator(".cb-joined").count() == 15 or page.locator(".cb-joined").count() == 14, page.locator(".cb-joined").count())
        tap("h:3,14"); tap("h:8,10"); tap("h:8,17")
        check(f"{tag} LED is lit", abs(amps("D1") - 14.8) < .5, f"{amps('D1'):.1f} mA {page.locator('.cb-tip').inner_text()}")
        page.evaluate("bench.set(Object.assign(bench.get(), {probes: ['h:7,11', 'h:8,11']}))")
        check(f"{tag} meter on the LED", page.locator(".cb-screen").inner_text().startswith(("2.0", "1.9")), page.locator(".cb-screen").inner_text())
        shot("breadboard")
        for name in ("Push button", "Slide switch", "Transistor", "Capacitor"):
            page.get_by_role("button", name="Add: " + name, exact=True).click()
        check(f"{tag} parts find a place", page.evaluate("bench.get().parts.length") == 7, page.locator(".cb-tip").inner_text())
        shot("breadboard-full")
        # Keys: Tab to the point marker, arrows, Enter
        page.locator(".cb-cursor").focus(); a = page.locator(".cb-cursor").get_attribute("aria-label"); page.keyboard.press("ArrowUp"); b = page.locator(".cb-cursor").get_attribute("aria-label")
        check(f"{tag} arrow keys move the marker", a != b, b)
        # Goodnight Light
        tab(2)
        check(f"{tag} light is off at first", amps("D1") < .01, page.locator(".cb-tip").inner_text())
        at("h:9,8"); box = page.locator('[data-part="K1"]').bounding_box()
        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2); page.mouse.down(); page.wait_for_timeout(2000)
        held = amps("D1"); page.mouse.up(); page.wait_for_timeout(1500)
        check(f"{tag} light stays on after the button", held > 12 and amps("D1") > 12, f"{held:.1f} then {amps('D1'):.1f} mA, {page.locator('.cb-tip').inner_text()}")
        shot("goodnight")
        if width == 1280:
            page.wait_for_timeout(33000)
            check("light fades", amps("D1") < 8, f"{amps('D1'):.1f} mA 35 s later")
        # Fingers: taps that are up to 9 px off, on and beside parts
        page.evaluate("""() => { const p = document.querySelector('#bench'); p.textContent = ''; window.bench = CircuitBench.make(p, { board: 'breadboard', cols: 15, parts: ['led', 'npn'], start: { parts: [{ id: 'T1', type: 'npn', x: 5, y: 12, turn: 0 }, { id: 'D1', type: 'led', x: 10, y: 13, turn: 0, value: 'red' }] } }); }""")
        def off(ref, dx, dy):
            x, y = at(ref)
            page.touchscreen.tap(x + dx, y + dy) if touch else page.mouse.click(x + dx / 2, y + dy / 2)
        wires = lambda: page.evaluate("bench.get().wires.map(w => bench.node(w.a) + ' ' + bench.node(w.b))")
        off("h:5,12", 7, 5); off("h:3,17", -8, 6)
        check(f"{tag} a tap on the transistor's leg starts a wire", wires() == ["low5 bottom17"], wires())
        off("h:9,16", 6, -7); off("h:6,10", 5, 8)   # e6 is under the transistor
        check(f"{tag} a wire can end on top of the transistor", wires()[1:] == ["bottom16 low6"], wires())
        off("h:10,13", -6, 8); off("h:12,17", 8, 3)
        check(f"{tag} a tap on the LED's leg", wires()[2:] == ["low10 bottom17"], wires())
        box = page.locator('[data-part="D1"] .cb-hit').bounding_box(); x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        page.touchscreen.tap(x, y) if touch else page.mouse.click(x, y)
        check(f"{tag} a tap on the LED's body picks it", page.evaluate("bench.state().picked") == "D1")
        page.get_by_role("button", name="Move right").click()
        check(f"{tag} the arrow moves it one hole", page.evaluate("bench.get().parts[1].x") == 11)
        # Drag it over the transistor and over the gap, with a finger
        box = page.locator('[data-part="D1"] .cb-hit').bounding_box(); x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        px = page.locator(".cb-board").bounding_box()["width"] / 16.6
        send = page.context.new_cdp_session(page).send if touch else None
        def finger(kind, x, y):
            if touch:
                send("Input.dispatchTouchEvent", {"type": "touch" + kind, "touchPoints": [] if kind == "End" else [{"x": x, "y": y}]})
            else:
                {"Start": lambda: (page.mouse.move(x, y), page.mouse.down()), "Move": lambda: page.mouse.move(x, y), "End": page.mouse.up}[kind]()
        finger("Start", x, y)
        for k in range(1, 11):
            finger("Move", x - 8 * px * k / 10, y - 6 * px * k / 10)
        if SHOTS:
            page.screenshot(path=str(SHOTS / f"{width}-drag.png"))
        finger("End", 0, 0); page.wait_for_timeout(50)
        p = page.evaluate("bench.get().parts[1]")
        check(f"{tag} a drag over the transistor and the gap works", (p["x"] in (2, 3, 4) or (width == 320 and p["x"] < 6)) and 3 <= p["y"] <= 7, (p["x"], p["y"]))
        check(f"{tag} no page scroll sideways", page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        check(f"{tag} no script errors", not errors, errors)
        page.close()
    browser.close()
print(f"{len(bad)} FAILED: {bad}" if bad else "All checks passed")
sys.exit(bool(bad))
