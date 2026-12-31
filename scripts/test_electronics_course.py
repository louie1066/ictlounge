"""Tries the marking and the numbered steps of Electronics Basic (js/electronics-course.js) in Chrome, on scripts/electronics_course_demo.html.
It does every task the way a beginner would: it only taps what the orange rings show. Then it tries wrong circuits, the help ladder, reloading and probes.
Starts its own server.   python3 scripts/test_electronics_course.py [folder for screenshots]"""
import functools
import http.server
import json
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
BASE = f"http://127.0.0.1:{server.server_port}/scripts/"
bad = []


def check(name, ok, got=""):
    print("ok  " if ok else "FAIL", name, got)
    if not ok:
        bad.append(name)


# What the page asks for now: { how: "tap" | "hold" | "slide" | "next" | "end", x, y }
NEXT = """() => { const s = document.querySelector('.pc-step.is-current'), g = s.querySelector('.elc-guide');
  if (g.classList.contains('is-end')) return { how: 'end' };
  const n = s.querySelector('.cb-hint, .is-hint') || s.querySelector('.is-now .elc-next');
  if (!n) return { how: 'none' };
  document.documentElement.style.scrollBehavior = 'auto'; n.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' });
  const t = n.matches('.cb-part') ? n.querySelector('.cb-hit') : n, r = t.getBoundingClientRect(), p = n.getAttribute('data-part');
  if (n.matches('.cb-wire')) { const w = n.querySelector('.cb-wire-line'), q = w.getPointAtLength(w.getTotalLength() / 2).matrixTransform(w.getScreenCTM()); return { how: 'tap', x: q.x, y: q.y, top: '' }; }
  return { how: n.matches('.elc-next') ? 'next' : n.matches('.cb-touch') ? 'slide' : p && /^[KF]/.test(p) ? 'hold' : 'tap', x: r.x + r.width / 2, y: r.y + r.height / 2,
    top: !n.matches('.elc-next') && document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2)?.closest('.elc-guide') ? 'covered by the steps' : '' }; }"""

# Circuits for the checks. n: a loose board with these parts and wires
UNIT = r"""() => { const out = [], P = (id, type, y, more) => Object.assign({ id, type, x: 2, y, turn: 0 }, more), W = (...pairs) => pairs.map((p, k) => ({ id: 'W' + (k + 1), a: 'p:' + p[0], b: 'p:' + p[1], color: 'blue' }));
  const B = P('B1', 'battery', 2), R = (id, y, value) => P(id, 'resistor', y, { value }), L = (id, y, value) => P(id, 'led', y, { value: value || 'red' }), box = document.createElement('div'); document.body.append(box);
  const t = (name, parts, wires, c, want, more) => { box.textContent = ''; const b = CircuitBench.make(box, Object.assign({ board: 'loose', rows: 40, cols: 20, meter: true, modes: ['V', 'mA', 'ohm'], start: Object.assign({ parts, wires }, more) })); const m = ElectronicsCourse.mark(b, [Object.assign({ fail: 'FAIL TEXT.' }, c)])[0].message; out.push([name, want === '' ? m === '' : m.includes(want), m]); };
  const Z = P('Z1', 'buzzer', 8), S = P('S1', 'switch', 12), S2 = P('S2', 'switch', 15), K = P('K1', 'button', 12), K2 = P('K2', 'button', 15), one = { type: 'works', on: ['led'] };
  t('no LED', [B], [], one, 'There is no LED on the board');
  t('LED not joined', [B, L('D1', 8)], [], one, 'not joined up yet. Join its long leg (plus)');
  t('LED backwards', [B, R('R1', 20, 470), L('D1', 8)], W(['B1:0', 'R1:0'], ['R1:1', 'D1:1'], ['D1:0', 'B1:1']), one, 'wrong way round. Its long leg (plus) must face');
  t('LED, gap at the resistor', [B, R('R1', 20, 470), L('D1', 8)], W(['R1:1', 'D1:0'], ['D1:1', 'B1:1']), one, 'gap in the loop at the battery. Join its + side');
  t('LED without a resistor', [B, L('D1', 8)], W(['B1:0', 'D1:0'], ['D1:1', 'B1:1']), one, 'burns out');
  t('LED right', [B, R('R1', 20, 470), L('D1', 8)], W(['B1:0', 'R1:0'], ['R1:1', 'D1:0'], ['D1:1', 'B1:1']), one, '');
  t('both legs joined', [B, Z], W(['B1:0', 'Z1:0'], ['Z1:0', 'Z1:1']), { type: 'works', on: ['buzzer'] }, 'Both legs');
  t('no battery', [Z], [], { type: 'works', on: ['buzzer'] }, 'no battery');
  t('buzzer behind 10k', [B, Z, R('R1', 20, 10000)], W(['B1:0', 'R1:0'], ['R1:1', 'Z1:0'], ['Z1:1', 'B1:1']), { type: 'works', on: ['buzzer'] }, 'not enough to make a sound');
  t('short, only with the switch on', [B, S], W(['B1:0', 'S1:0'], ['S1:1', 'B1:1']), { type: 'safe' }, 'with the switch on');
  t('switch does nothing', [B, Z, S], W(['B1:0', 'Z1:0'], ['Z1:1', 'B1:1']), { type: 'works', off: ['buzzer'], when: { switch: false } }, 'should be off with the switch off');
  t('12 mA wanted, 9 mA', [B, R('R1', 20, 1000)], W(['B1:0', 'R1:0'], ['R1:1', 'B1:1']), { type: 'amps', of: 'resistor', min: 12, max: 20 }, 'There is 8.99 mA through the 1 kΩ resistor');
  t('4.5 V across each 1k', [B, R('R1', 20, 1000), R('R2', 24, 1000)], W(['B1:0', 'R1:0'], ['R1:1', 'R2:0'], ['R2:1', 'B1:1']), { type: 'volts', of: 'resistor', min: 4.4, max: 4.6 }, '');
  const ser = W(['B1:0', 'R1:0'], ['R1:1', 'R2:0'], ['R2:1', 'B1:1']), par = W(['B1:0', 'R1:0'], ['R1:1', 'B1:1'], ['R1:0', 'R2:0'], ['R1:1', 'R2:1']), two = [B, R('R1', 20, 1000), R('R2', 24, 1000)];
  t('series', two, ser, { type: 'series', of: 'resistor' }, ''); t('series, but parallel', two, par, { type: 'series', of: 'resistor' }, 'not on one path');
  t('parallel', two, par, { type: 'parallel', of: 'resistor' }, ''); t('parallel, but series', two, ser, { type: 'parallel', of: 'resistor' }, 'do not have a path each');
  t('AND', [B, Z, S, S2], W(['B1:0', 'S1:0'], ['S1:1', 'S2:0'], ['S2:1', 'Z1:0'], ['Z1:1', 'B1:1']), { type: 'rule', press: 'switch', light: 'buzzer', is: 'AND' }, '');
  t('OR wanted, AND made', [B, Z, S, S2], W(['B1:0', 'S1:0'], ['S1:1', 'S2:0'], ['S2:1', 'Z1:0'], ['Z1:1', 'B1:1']), { type: 'rule', press: 'switch', light: 'buzzer', is: 'OR' }, 'on and the other off');
  const tl = [B, K, K2, R('R1', 20, 470), R('R2', 24, 470), L('D1', 8), L('D2', 28, 'green')], pair = [['B1:0', 'K1:0'], ['K1:1', 'R1:0'], ['R1:1', 'D1:0'], ['D1:1', 'B1:1'], ['B1:0', 'K2:0'], ['R2:1', 'D2:0'], ['D2:1', 'B1:1']];
  t('each button its own LED', tl, W(...pair, ['K2:1', 'R2:0']), { type: 'each', press: 'button', light: 'led' }, ''); t('two buttons, one LED', tl, W(...pair, ['K2:1', 'R1:0']), { type: 'each', press: 'button', light: 'led' }, 'needs its own LED');
  const m = (a, b, mode) => ({ probes: ['p:' + a, 'p:' + b], mode }), rl = W(['B1:0', 'R1:0'], ['R1:1', 'B1:1']), r1 = [B, R('R1', 20, 1000)], v = { type: 'meter', mode: 'V', of: 'resistor', min: 8.8, max: 9.1 };
  t('no probes', r1, rl, v, 'both probes'); t('meter on mA', r1, rl, v, 'Tap Volts', m('R1:0', 'R1:1', 'mA')); t('probes the wrong way', r1, rl, v, 'Swap', m('R1:1', 'R1:0', 'V')); t('probes right', r1, rl, v, '', m('R1:0', 'R1:1', 'V')); t('probes at the battery count too', r1, rl, v, '', m('B1:0', 'B1:1', 'V'));
  t('mA in the loop', r1, W(['B1:0', 'R1:0']), { type: 'meter', mode: 'mA', min: 8.5, max: 9.5 }, '', m('R1:1', 'B1:1', 'mA')); t('ohms', [R('R1', 20, 1000)], [], { type: 'meter', mode: 'ohm', of: 'resistor', min: 990, max: 1010 }, '', m('R1:0', 'R1:1', 'ohm'));
  t('capacitor backwards', [B, R('R1', 20, 1000), P('C1', 'capacitor', 8, { value: 100 })], W(['B1:0', 'R1:0'], ['R1:1', 'C1:1'], ['C1:0', 'B1:1']), { type: 'safe' }, 'capacitor is the wrong way round');
  t('two LEDs wanted', [B, L('D1', 8)], [], { type: 'part', kind: 'led', min: 2 }, 'You have 1 of the 2');
  [['4,700', 4700], ['4.7k', 4700], ['4k7', 4700], ['4.7 kΩ', 4700], ['470 ohms', 470], ['abc', NaN], ['', NaN]].forEach(x => { const g = ElectronicsCourse.toNumber(x[0]); out.push(['number ' + x[0], Object.is(g, x[1]) || Math.abs(g - x[1]) < 1e-6, g]); });
  box.remove(); return out; }"""

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width, touch, theme in ((390, True, "light"), (320, True, "dark"), (768, True, "dark"), (1280, False, "light")):
        page = browser.new_page(viewport={"width": width, "height": 844}, has_touch=touch, color_scheme=theme)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(BASE + "electronics_course_demo.html")
        now = page.locator(".pc-step.is-current")

        def tap(x, y):
            page.touchscreen.tap(x, y) if touch else page.mouse.click(x, y)

        def shot(name):
            if SHOTS:
                page.screenshot(path=str(SHOTS / f"{width}-{name}.png"))

        def bench():   # the saved work of the task on screen
            return page.evaluate("() => JSON.parse(document.querySelector('.pc-step.is-current [data-pc-task]').wdPage.get())")

        for n in range(1, 6):
            tag = f"{width}px task {n}"
            check(f"{tag} no sideways scroll", page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
            now.locator(".pc-submit").click()
            check(f"{tag} the start does not pass", now.locator(".pc-result.is-fail").count() == 1, now.locator(".pc-result").inner_text())
            if n == 1:   # a wire to the wrong place
                for ref in ("p:B1:0", "p:Z1:1"):
                    page.evaluate("r => document.querySelector(`.pc-step.is-current [data-dot=\"${r}\"]`).scrollIntoView({ block: 'center', behavior: 'instant' })", ref)
                    b = now.locator(f'[data-dot="{ref}"] circle').last.bounding_box()
                    tap(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2)
                check(f"{tag} wrong wire: the step says so", "different place" in now.locator(".elc-note").inner_text(), now.locator(".elc-note").inner_text())
            count = 0
            while count < 30:
                a = page.evaluate(NEXT)
                if a["how"] in ("end", "none"):
                    break
                count += 1
                check(f"{tag} tap {count} can be reached", not a["top"], a["top"]) if a["top"] else None
                if a["how"] == "hold":
                    page.mouse.move(a["x"], a["y"]); page.mouse.down(); page.wait_for_timeout(2100 if n == 5 else 200)
                    if n == 4:
                        shot("touch")
                    page.mouse.up()
                elif a["how"] == "slide":
                    now.locator(".cb-touch input").evaluate("i => { i.value = 60; i.dispatchEvent(new Event('input', { bubbles: true })); }")
                else:
                    tap(a["x"], a["y"])
                page.wait_for_timeout(40)
                if count == 2:
                    shot(f"step-{n}")
            check(f"{tag} the rings lead to the end", a["how"] == "end", f"{count} taps, {now.locator('.elc-count').inner_text()}")
            if n == 3:   # the probes are in d7 and d8: the holes round them must be free
                free = page.evaluate("""() => { const s = document.querySelector('.pc-step.is-current .cb-board'); s.scrollIntoView({ block: 'center', behavior: 'instant' });
                  return [[6,11],[9,11],[7,10],[8,10],[9,10],[6,10],[9,12]].filter(h => { const p = s.createSVGPoint(); p.x = h[0] * 24; p.y = h[1] * 24; const q = p.matrixTransform(s.getScreenCTM()), e = document.elementFromPoint(q.x, q.y); return !e || e.getAttribute('data-hole') !== 'h:' + h; }).join(' ; '); }""")
                check(f"{tag} holes round the probes are free", free == "", free)
                shot("probes")
            if n == 2:
                for k, v in ((0, 0), (1, 0)):
                    now.locator(".elc-ask").nth(k).locator("input").nth(v).check()
                now.locator(".pc-submit").click()
                check(f"{tag} a wrong answer is found", "Question 2" in now.locator(".pc-result").inner_text(), now.locator(".pc-result").inner_text())
                now.locator(".elc-ask").nth(1).locator("input").nth(1).check()
            if n == 3 and width in (390, 1280):   # reload: everything is as it was
                was = bench(); page.reload(); now = page.locator(".pc-step.is-current")
                check(f"{tag} saved work comes back", bench() == was and "is-end" in now.locator(".elc-guide").get_attribute("class"))
            now.locator(".pc-submit").click()
            check(f"{tag} passes", now.locator(".pc-result.is-pass").count() == 1, now.locator(".pc-result").inner_text())
            page.wait_for_timeout(1900 if n == 1 else 100)
            if n == 1:
                r = page.locator(".pc-continue").bounding_box()
                check(f"{tag} Continue is in view", 0 <= r["y"] <= 844 - r["height"], r["y"])
            if n < 5:
                page.locator(".pc-continue").click()
        check(f"{width}px no script errors", not errors, errors)
        page.locator(".pc-continue").click()

        # The help ladder does every task too
        page.locator("[data-pc-restart]").click(); page.wait_for_timeout(500)
        now = page.locator(".pc-step.is-current")
        check(f"{width}px start again empties the tasks", len(bench()["c"]["wires"]) == 0)
        for n in range(1, 6):
            now.locator("[data-help=stuck]").click()
            while now.locator("[data-help=next]").count():
                now.locator("[data-help=next]").click()
            now.locator("[data-help=copy]").click(); now.locator(".pc-submit").click()
            check(f"{width}px task {n}: the solution passes", now.locator(".pc-result.is-pass").count() == 1, now.locator(".pc-result").inner_text())
            if n < 5:
                page.locator(".pc-continue").click()
        if width == 1280:
            page.locator(".pc-nav button").first.click()
            now.locator(".hc-fullbtn").click(); page.wait_for_timeout(300); shot("full-screen")
            check("full screen shows the task text and the steps", page.locator(".fs-panel .pc-checks").is_visible() and now.locator(".elc-guide").is_visible())
            for name, ok, got in page.evaluate(UNIT):
                check(name, ok, got)
        check(f"{width}px no script errors at the end", not errors, errors)
        page.close()
    browser.close()
print(f"{len(bad)} FAILED: {bad}" if bad else "All checks passed")
sys.exit(bool(bad))
