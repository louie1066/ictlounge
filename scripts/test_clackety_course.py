"""Follows every lesson of Code with Clackety in Chrome, exactly as written, and presses Submit. Needs the built site on localhost:8123
(cd build && python3 -m http.server 8123).   python3 scripts/test_clackety_course.py [first lesson number] [last] [--width 1280]
For each lesson: every step in order, a wrong answer first in each question, then the right one, every fill in the blanks, every task with the real mouse.
Each lesson starts with the learner's own project from the lesson before."""
import argparse
import importlib
import json
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright
from clackety_hands import Hands

ap = argparse.ArgumentParser()
ap.add_argument("first", nargs="?", type=int, default=1)
ap.add_argument("last", nargs="?", type=int, default=99)
ap.add_argument("--width", type=int, default=1280)
ap.add_argument("--height", type=int, default=900)
ap.add_argument("--only-tasks", action="store_true")
ap.add_argument("--debug", action="store_true", help="tell when the page scrolls by itself")
args = ap.parse_args()
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "http://localhost:8123/"
SECTIONS = [importlib.import_module(f"clackety_course_s{n}").SECTION for n in (1, 2, 3, 4) if (ROOT / "scripts" / f"clackety_course_s{n}.py").exists()]
LESSONS = [les for s in SECTIONS for les in s["lessons"]]
FOLDERS = {1: "clackety-course", 2: "clackety-course-2", 3: "clackety-course-3", 4: "clackety-course-3"}   # section -> course folder
FOLDER = {les["id"]: FOLDERS[s["number"]] for s in SECTIONS for les in s["lessons"]}
STORES = {"clackety-course": "computelounge-clacketycourse-v1", "clackety-course-2": "computelounge-clacketycourse2-v1", "clackety-course-3": "computelounge-clacketycourse3-v1"}
problems = []
DEBUG = '--debug' in sys.argv


def note(les, text):
    problems.append(f"{les['id']}: {text}")
    print("   PROBLEM", text, flush=True)


def question(page, les, n, step, box):
    good, options = step["options"][0], box.locator(".quiz-option")
    texts = [t.split("\n")[-1].strip() for t in options.all_inner_texts()]
    if sorted(texts) != sorted(step["options"]):
        note(les, f"step {n}: options differ: {texts}")
    wrong = next(k for k, t in enumerate(texts) if t != good)
    options.nth(wrong).click()
    box.get_by_role("button", name="Check").first.click()
    said = box.locator("[data-pc-feedback]")
    if not said.is_visible() or not page.locator(".pc-continue").is_disabled():
        note(les, f"step {n}: a wrong answer gives no feedback, or passes")
    again = box.get_by_role("button", name="Try again")
    if again.count() and again.is_visible():
        again.click()
    texts = [t.split("\n")[-1].strip() for t in options.all_inner_texts()]
    options.nth(texts.index(good)).click()
    check = box.get_by_role("button", name="Check")
    if check.count() and check.first.is_visible() and check.first.is_enabled():
        check.first.click()
    if step["explain"] not in said.inner_text():
        note(les, f"step {n}: the explanation is not shown")


def blanks(page, les, n, step, box):
    import re
    for word in re.findall(r"\[\[(.+?)\]\]", "\n".join(step["code"])):
        tile = box.locator("[data-pc-tile]:not([disabled])").filter(has_text=re.compile("^" + re.escape(word) + "$")).first
        tile.click()
    box.get_by_role("button", name="Check").first.click()
    if step["explain"] not in box.locator("[data-pc-feedback]").inner_text():
        note(les, f"step {n}: the explanation is not shown")


def build(page, les, n, step, box):
    element = box.locator("iframe.clk-frame")
    page.wait_for_function("() => { const s = document.querySelector('.pc-step.is-current .pc-submit'); return s && !s.disabled; }", timeout=30000)
    element.scroll_into_view_if_needed()
    page.evaluate("() => { const t = document.querySelector('.pc-step.is-current .clk-tool'), h = document.querySelector('.site-header'); window.scrollTo(0, t.getBoundingClientRect().top + scrollY - 10); }")
    page.wait_for_timeout(500)
    frame = element.element_handle().content_frame()
    hands = Hands(page, frame, element)
    box.locator(".pc-submit[data-pc-action]").click()      # nothing has been done yet: it must not pass
    page.wait_for_timeout(150)
    if "is-fail" not in (box.locator(".pc-result").get_attribute("class") or ""):
        note(les, f"step {n}: Submit passes before anything is done")
    page.wait_for_timeout(2500)            # the page glides to the result
    guide = box.locator(".clk-guide-words")
    for k, actions in enumerate(step["_actions"], 1):
        if f"Step {k} of {len(step['_actions'])}" not in guide.inner_text():
            note(les, f"step {n}: the guide shows {guide.inner_text()[:40]!r}, not step {k}")
        page.evaluate("""() => { const y = document.querySelector('.pc-step.is-current .clk-tool').getBoundingClientRect().top; if (Math.abs(y - 10) > 2) { window.scrollTo({ top: y + scrollY - 10, behavior: 'instant' }); } }""")   # the learner scrolls to the tool
        page.wait_for_timeout(250)
        for j, a in enumerate(actions):
            hands.then_button = j + 1 < len(actions) and actions[j + 1][0] == 'button'
            try:
                y = page.evaluate("scrollY")
                hands.do(a)
                if abs(page.evaluate("scrollY") - y) > 2 and DEBUG:
                    print("      the page moved", y, page.evaluate("scrollY"), a, flush=True)
            except Exception as e:
                page.screenshot(path=f"/tmp/s/fail-{les['id']}.png")
                note(les, f"step {n}, written step {k} {a}: {str(e)[:300]}")
                return
        if k < len(step["_actions"]):
            box.locator(".clk-guide").get_by_role("button", name="Next step").click()
    if getattr(hands, "zoomed", 0):
        print(f"      zoomed out {hands.zoomed} times to fit two blocks on the screen", flush=True)
    box.locator(".pc-submit[data-pc-action]").click()
    page.wait_for_timeout(400)
    result = box.locator(".pc-result")
    if "is-pass" not in (result.get_attribute("class") or ""):
        page.screenshot(path=f"/tmp/s/fail-{les['id']}.png", full_page=False)
        note(les, f"step {n}: Submit says {result.inner_text()!r} {box.locator('.pc-check-msg').all_inner_texts()}")
    out = pathlib.Path("/tmp/s/built")
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{step['clack']['answer']}.json").write_text(json.dumps(frame.evaluate("() => { Clackety.Editor.save(); return Clackety.Store.getProject(); }")))


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
    context = browser.new_context(viewport={"width": args.width, "height": args.height}, accept_downloads=True)
    context.route("**/api/**", lambda r: r.fulfill(status=204, body=""))
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" and "api/" not in m.text and "404" not in m.text else None)
    for number, les in enumerate(LESSONS, 1):
        if not args.first <= number <= args.last:
            continue
        began = time.time()
        page.goto(BASE + FOLDER[les["id"]] + "/" + les["id"] + ".html")
        if number == args.first and number > 1:      # the learner has done the lessons before: use our projects
            page.evaluate("([s, c]) => localStorage.setItem(s, JSON.stringify({ code: c }))", [STORES[FOLDER[les["id"]]], {}])
            page.reload()
        for n, step in enumerate(les["steps"], 1):
            box = page.locator(".pc-step.is-current")
            kind = step["type"]
            if kind == "quiz":
                question(page, les, n, step, box)
            elif kind == "fill":
                blanks(page, les, n, step, box)
            elif kind == "code":
                build(page, les, n, step, box)
            go = page.locator(".pc-continue")
            page.wait_for_timeout(80)
            if go.is_disabled():
                note(les, f"step {n} ({kind}): Continue is locked")
                break
            go.click()
            page.wait_for_timeout(60)
        else:
            if not page.locator("[data-pc-done]").is_visible():
                note(les, "the lesson does not end")
        print(f"{number:2} {les['id']}: {len(les['steps'])} steps, {time.time() - began:.0f} s", flush=True)
        for e in errors:
            note(les, "error in the browser: " + e[:300])
        errors.clear()
    browser.close()
print(f"{len(problems)} problems")
sys.exit(1 if problems else 0)
