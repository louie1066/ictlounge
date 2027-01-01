"""Data Analysis Advanced in a real browser: goes through every lesson as a learner does, and runs every example, task and notes example in the page's own Python.
Run python3 generate.py first, then: python3 scripts/test_data_course3_browser.py [width] [section] [--dark] [--shots folder]
For each step: Try it and Run all work (or stop with the error that the lesson plans), the starter does not pass, the solution passes, Continue opens the next step, and nothing is wider than the screen."""
import http.server
import json
import re
import sys
import threading
from functools import partial
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ARGS = [a for a in sys.argv[1:] if a.isdigit()]
WIDTH, SECTION = int(ARGS[0]) if ARGS else 1280, int(ARGS[1]) if len(ARGS) > 1 else 1
SHOTS = Path(sys.argv[sys.argv.index("--shots") + 1]) if "--shots" in sys.argv else None
PLANNED = {"Two arrays need the same length": "ValueError", "Turn text into numbers": "ValueError", "Let pandas stop you": "MergeError", "Text on one side, numbers on the other": "ValueError", "Dates that are only text": "TypeError",
           "Stop with your own message": "ValueError", "All the checks in one function": "ValueError", "A tool that does not exist": "AttributeError", "Let Python compare": "AssertionError"}   # examples that stop on purpose
bad = []


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_POST(self):   # js/views.js counts the page view. This file server has no counter: take it and say nothing
        self.rfile.read(int(self.headers.get("Content-Length") or 0))
        self.send_response(204)
        self.end_headers()


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{server.server_port}/data-course-3/"
WAIT = "(b) => !b.querySelector('.dp-stop:not([disabled])')"


def say(*a):
    bad.append(a)
    print("BAD", *a)


def run_box(page, box, where, planned=None):
    """Opens an example, runs every cell, and returns the text of the results"""
    box.locator("button.pc-try").first.click()
    page.wait_for_timeout(300)
    all_btn = box.locator(".dp-all")
    (all_btn if all_btn.is_visible() else box.locator(".dp-run").first).click()
    page.wait_for_function(WAIT, arg=box.element_handle(), timeout=120000)
    err = box.locator(".dp-error-head").all_inner_texts()
    if (planned or "") not in "".join(err) or bool(err) != bool(planned):
        say(where, "gives", err or box.locator(".dp-state").inner_text(), "planned", planned)
    return " | ".join(box.locator(".dp-out:visible").all_inner_texts())


def wide(page, where):
    w = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
    if w > 0:
        say(where, "is", w, "px too wide")
    for t in page.evaluate("""[...document.querySelectorAll('.pc-step.is-current .pc-example pre.pc-code, .pc-step.is-current .pc-fillcode, .pc-step.is-current .ce-area')]
            .filter(e => e.offsetParent && e.scrollWidth > e.clientWidth + 1).map(e => (e.value || e.textContent).slice(0, 60) + ' +' + (e.scrollWidth - e.clientWidth))"""):
        say(where, "code scrolls sideways:", t)


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_context(viewport={"width": WIDTH, "height": 844 if WIDTH < 500 else 900}, has_touch=WIDTH < 1000, is_mobile=WIDTH < 1000).new_page()
    if "--dark" in sys.argv:
        page.add_init_script("localStorage.setItem('fixwise-theme', 'dark')")
    page.on("pageerror", lambda e: say("page error", str(e)[:200]))
    page.on("console", lambda m: m.type == "error" and say("console", m.text[:200]))
    data = json.loads((ROOT / "content" / "data-course-3" / f"section-{SECTION}.json").read_text(encoding="utf-8"))
    for les in data["lessons"]:
        page.goto(BASE + les["id"] + ".html")
        page.wait_for_selector(".pc-js")
        for n, st in enumerate(les["steps"]):
            where, step = f'{les["id"]} {n + 1} {st.get("title") or st["ask"]}'[:90], page.locator(".pc-step.is-current")
            if SHOTS and not st["type"] == "code":
                wide(page, where)
            if st["type"] in ("learn", "quiz") and st["type"] == "quiz":
                right = step.locator("[data-pc-quiz]").get_attribute("data-answer")
                step.locator(f'.quiz-option:has(input[value="{right}"])').click()
                check = step.locator("[data-pc-action]")
                if check.count() and check.first.is_visible():
                    check.first.click()
            if st["type"] == "fill":
                answers = json.loads(step.locator("[data-pc-fill]").get_attribute("data-answers"))
                for a in answers:
                    step.locator(".pc-tile:not([disabled])").filter(has_text=re.compile(rf"^\s*{re.escape(a)}\s*$")).first.click() if not step.locator("[data-pc-tile]", has_text=a).count() == 0 else say(where, "no tile", a)
                check = step.locator("[data-pc-action]")
                if check.count() and check.first.is_visible():
                    check.first.click()
            if st["type"] != "code" and st.get("code") and step.locator("button.pc-try").count():
                got = run_box(page, step.locator(".pc-example").first, where, next((v for k, v in PLANNED.items() if where.find(k) >= 0), None))
                print("  ", where, "->", got.replace("\n", " ")[:150])
            if st["type"] == "code":
                box = step.locator("[data-pc-task]")
                box.locator(".pc-submit").click()
                page.wait_for_selector(".pc-step.is-current .pc-result:not([hidden])", timeout=120000)
                if "is-pass" in box.locator(".pc-result").get_attribute("class"):
                    say(where, "the starter passes")
                box.evaluate("(b, s) => b.wdPage.solve(s)", "\n".join(st["solution"]))
                box.locator(".pc-submit").click()
                page.wait_for_function("(b) => /is-pass/.test(b.querySelector('.pc-result').className) || (b.querySelector('.pc-submit:not([disabled])') && !/Every|Stopped/.test(b.querySelector('.pc-status').textContent) && !b.querySelector('.is-pass'))", arg=box.element_handle(), timeout=60000)
                page.wait_for_function(WAIT, arg=box.element_handle(), timeout=60000)
                if "is-pass" not in box.locator(".pc-result").get_attribute("class"):
                    say(where, "the solution fails", box.locator(".pc-check-msg").all_inner_texts())
            wide(page, where)
            if SHOTS:
                SHOTS.mkdir(exist_ok=True)
                page.wait_for_timeout(700)
                page.screenshot(path=str(SHOTS / f'{les["id"]}-{n + 1:02}.png'), full_page=True)
            go = page.locator(".pc-continue")
            if go.is_disabled():
                say(where, "Continue is locked")
                break
            go.click()
            page.wait_for_timeout(100)
        if not page.locator("[data-pc-done]").is_visible():
            say(les["id"], "did not finish")
        print(les["id"], "done")
    page.goto(BASE + f"section-{SECTION}-notes.html")
    wide(page, "notes")
    for k in range(page.locator(".pc-solution").count()):
        page.locator(".pc-solution").nth(k).evaluate("d => { d.open = true; }")
    boxes = page.locator(".pc-example[data-pc-try]")
    for k in range(boxes.count()):
        practice = boxes.nth(k).evaluate("b => !!b.closest('.pc-practice') && !b.closest('.pc-solution')")
        if not practice:   # starters may do nothing yet
            print("   notes", k, "->", run_box(page, boxes.nth(k), f"notes example {k}").replace("\n", " ")[:120])
    wide(page, "notes, all open")
    browser.close()
print(len(bad), "problems")
sys.exit(1 if bad else 0)
