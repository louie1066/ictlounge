"""Leaves a lesson and comes back: quiz, gap, table and flowchart answers, task ticks and the screen must be as they were;
"Go through the lesson again" must empty them. Run after generate.py: python3 scripts/test_progress_keep_browser.py"""
import functools, http.server, pathlib, threading, collections, json
from playwright.sync_api import sync_playwright

BUILD = pathlib.Path(__file__).resolve().parent.parent / "build"
Q = functools.partial(type("H", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=str(BUILD))
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Q)
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_port}/"

# one lesson of each course for each kind of question
picks = {}
for page in sorted(BUILD.glob("*/*.html")):
    text = page.read_text(encoding="utf-8")
    if "data-pc-lesson" not in text:
        continue
    for kind in ("quiz", "fill", "trace", "table", "write", "tree", "sort", "stages"):
        if f'data-pc-step="{kind}"' in text:
            picks.setdefault((page.parent.name, kind), page.relative_to(BUILD).as_posix())

# one real answer on the step: a full try (right or wrong), made with real clicks and typing
def answer(page, step, kind):
    if kind == "quiz":
        step.locator(".quiz-option").nth(1).click(); step.locator("[data-pc-action]").click()
    elif kind == "fill":
        for _ in range(step.locator("[data-pc-gap]").count()):
            step.locator("[data-pc-tile]:not([disabled])").first.click()
        step.locator("[data-pc-action]").click()
    elif kind in ("trace", "write"):
        step.locator("input[type=text]:visible, input:not([type]):visible").first.fill("7")
        if step.locator("[data-pc-action]:enabled").count(): step.locator("[data-pc-action]").first.click()
    elif kind == "sort":
        step.locator("label:visible").first.click()
    else:
        step.locator("button:visible:enabled").first.click()

STATE = """i => { const s = document.querySelectorAll('[data-pc-step]')[i];
  return { current: s.classList.contains('is-current'), right: s.classList.contains('is-right'),
    fields: [...s.querySelectorAll('input,textarea,select')].map(f => [f.value, f.checked]),
    buttons: [...s.querySelectorAll('button')].map(b => [b.textContent, b.disabled, b.hidden, b.className.replace(' is-next-action', '')]),
    options: [...s.querySelectorAll('.quiz-option')].map(o => o.textContent + o.className),
    feedback: [...s.querySelectorAll('[data-pc-feedback]')].map(f => [f.hidden, f.className, f.textContent]) }; }"""

bad = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    for (course, kind), rel in sorted(picks.items()):
        ctx = browser.new_context(viewport={"width": 390, "height": 800})
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(BASE + rel)
        key = page.evaluate("document.querySelector('[data-pc-lesson]').getAttribute('data-pc-lesson')")
        i = page.evaluate(f"[...document.querySelectorAll('[data-pc-step]')].findIndex(s => s.getAttribute('data-pc-step') === '{kind}')")
        # go to the step: mark the earlier ones as passed for this test
        store = page.evaluate("() => { document.querySelector('.pc-continue').click(); return Object.keys(localStorage).find(k => k.startsWith('computelounge-')); }")
        page.goto(BASE + course + "/index.html")   # not from the lesson: its editors save again as it closes
        page.evaluate(f"() => {{ const p = JSON.parse(localStorage.getItem('{store}')); p.reached['{key}'] = {i}; p.at['{key}'] = {i}; localStorage.setItem('{store}', JSON.stringify(p)); }}")
        page.goto(BASE + rel); page.wait_for_timeout(300)
        step = page.locator("[data-pc-step]").nth(i)
        shown = page.evaluate(f"[...document.querySelectorAll('[data-pc-step]')].findIndex(s => s.classList.contains('is-current'))")
        if shown != i:
            bad.append((rel, kind, "did not reach the step", store, shown, i)); ctx.close(); continue
        answer(page, step, kind)
        page.wait_for_timeout(700)
        if not page.evaluate(f"(JSON.parse(localStorage.getItem('{store}')).answers || {{}})['{key}']"):
            bad.append((rel, kind, "nothing was noted"))
        before = page.evaluate(STATE, i)
        page.goto("about:blank"); page.goto(BASE + rel); page.wait_for_timeout(500)
        after = page.evaluate(STATE, i)
        for part in before:
            if before[part] != after[part]:
                bad.append((rel, kind, part, str(before[part])[:200], str(after[part])[:200]))
        if errors:
            bad.append((rel, kind, "page error", errors[0]))
        ctx.close()
    # a task's ticks, the finished lesson, and starting over (Python: one task done with its own solution)
    ctx = browser.new_context(); page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    rel = next(f.relative_to(BUILD).as_posix() for f in sorted(BUILD.glob("python-course/*.html")) if "data-pc-task" in f.read_text(encoding="utf-8"))
    page.goto(BASE + rel)
    key, i = page.evaluate("[document.querySelector('[data-pc-lesson]').getAttribute('data-pc-lesson'), [...document.querySelectorAll('[data-pc-step]')].findIndex(s => s.getAttribute('data-pc-step') === 'code')]")
    page.goto(BASE + "python-course/index.html")
    page.evaluate(f"localStorage.setItem('computelounge-pycourse-v1', JSON.stringify({{reached: {{'{key}': {i}}}, at: {{'{key}': {i}}}}}))")
    page.goto(BASE + rel)
    step = page.locator("[data-pc-step]").nth(i)
    code = page.evaluate(f"JSON.parse(document.querySelectorAll('[data-pc-step]')[{i}].querySelector('[data-pc-task]').getAttribute('data-task')).solution")
    if not code:
        code = "print('x')"
    step.locator("textarea:visible").first.fill(code)
    step.locator(".pc-submit").click(); page.wait_for_selector(".pc-step.is-current .pc-result:not([hidden])", timeout=60000); page.wait_for_timeout(900)
    look = f"(() => {{ const s = document.querySelectorAll('[data-pc-step]')[{i}]; return [s.classList.contains('is-current'), [...s.querySelectorAll('textarea')].map(t => t.value), s.querySelector('.pc-result').textContent, [...s.querySelectorAll('[data-pc-check]')].map(l => l.className)]; }})()"
    was = page.evaluate(look)
    page.goto("about:blank"); page.goto(BASE + rel); page.wait_for_timeout(500)
    if page.evaluate(look) != was:
        bad.append((rel, "task", was, page.evaluate(look)))
    page.evaluate("document.querySelector('[data-pc-restart]').click()"); page.wait_for_load_state(); page.wait_for_timeout(800)
    left = page.evaluate("JSON.parse(localStorage.getItem('computelounge-pycourse-v1'))")
    if left["answers"].get(key) or left["results"] or left["at"].get(key) or page.evaluate(f"!document.querySelectorAll('[data-pc-step]')[0].classList.contains('is-current')"):
        bad.append((rel, "start over", left))
    if errors:
        bad.append((rel, "page error", errors[0]))
    ctx.close()
    browser.close()
srv.shutdown()
for b in bad:
    print("BAD", b)
print(f"{len(picks)} lessons left and reopened, {len(bad)} problems")
