"""Tests the C++ lesson editor and Submit (js/cpp-course.js) in real Chrome, with the test lesson in scripts/cpp_engine/sample-course:
    python3 scripts/test_cpp_course.py                 build the site with the test lesson in a temporary folder, then run the tests
    python3 scripts/test_cpp_course.py --shots FOLDER  also save screenshots at 390, 768 and 1280, light and dark, and check for sideways scrolling
    python3 scripts/test_cpp_course.py --others        Python, PHP and JavaScript lessons: do they still fail and pass as they should?
    python3 scripts/test_cpp_course.py --site FOLDER   use a site that is already built there (add --keep to the first run to keep it)
The test lesson is never part of the real build/ folder. Needs Playwright and Chrome."""
import functools
import http.server
import json
import re
import shutil
import sys
import tempfile
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "scripts" / "cpp_engine" / "sample-course"
LESSON = "cpp-course/sample-lesson.html"
NOTES = "cpp-course/section-1-notes.html"
STEPS = json.loads((SAMPLE / "section-1.json").read_text(encoding="utf-8"))["lessons"][0]["steps"]
NEXT_YEAR, MARKS, FILES = 5, 6, 7      # the three tasks, as step numbers
results = []


def check(name, good, detail=""):
    results.append(bool(good))
    print("ok  " if good else "FAIL", name, "" if good else detail, flush=True)


def build(folder):
    sys.path.insert(0, str(ROOT))
    import generate as g
    real = g.load_pycourse
    g.load_pycourse = lambda slug, where=None: real(slug, SAMPLE if slug == "cpp-course" else where)
    g.OUT_DIR = folder
    sys.argv = ["generate.py"]
    g.main()


class Quiet(http.server.SimpleHTTPRequestHandler):
    mode = ""   # "slow": the compiler's files take time to come. "gone": they cannot be downloaded

    def do_GET(self):
        if Quiet.mode and "/vendor/cpp/" in self.path:
            if Quiet.mode == "gone":
                self.send_error(503)
                return
            time.sleep(4)
        super().do_GET()

    def log_message(self, *args):
        pass


def code_of(step, key):
    return "\n".join(STEPS[step - 1][key])


class Lesson:
    """One open lesson page. Only the step on the screen is used."""
    def __init__(self, page):
        self.page = page

    @property
    def step(self):
        return self.page.locator(".pc-step.is-current")

    def part(self, css):
        return self.step.locator(css)

    def text(self, css):
        return self.part(css).inner_text()

    def go(self, number):
        """Opens the page at a step, with everything before it done."""
        lesson = self.page.url
        self.page.goto(lesson.rsplit("/", 2)[0] + "/404.html")   # leave first: the page saves its progress when it closes
        self.page.evaluate("""n => { const k = 'computelounge-cppcourse-v1', p = JSON.parse(localStorage.getItem(k) || '{}');
            p.reached = { 'sample-lesson': n - 1 }; p.at = { 'sample-lesson': n - 1 }; localStorage.setItem(k, JSON.stringify(p)); }""", number)
        self.page.goto(lesson)
        self.page.wait_for_selector(".pc-step.is-current")

    def write(self, source):
        self.part("textarea").fill(source)

    def idle(self, seconds=90):
        self.page.wait_for_function("() => { const s = document.querySelector('.pc-step.is-current .pc-toolbar'); return s && s.querySelectorAll('button')[1].hidden; }", timeout=seconds * 1000)

    def submit(self, source=None):
        if source is not None:
            self.write(source)
        self.part(".pc-submit").click()
        self.idle()

    def run(self, source=None):
        if source is not None:
            self.write(source)
        self.part(".py-run").click()

    def result(self):
        return self.text(".pc-result")

    def passed(self):
        return "is-pass" in (self.part(".pc-result").get_attribute("class") or "")


def tests(p, base):
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(base + LESSON)
    les = Lesson(page)

    # Example: Try it
    check("the page fetches the compiler by itself", page.wait_for_function("() => performance.getEntriesByType('resource').some(r => /cpp-compile-worker/.test(r.name))", timeout=20000))
    check("example code has C++ colours", page.locator(".pc-step.is-current .pc-example .ce-kw").count() > 0)
    les.part(".pc-try").click()
    les.part(".py-run").wait_for()
    check("an example has no Submit button", les.part(".pc-submit").count() == 0)
    les.run()
    les.part(".py-in").wait_for(timeout=90000)
    check("the question is on the screen before typing", "How old are you?" in les.text(".pc-console"))
    les.part(".py-in").fill("12")
    les.part(".py-in").press("Enter")
    les.idle()
    check("an example runs with typed input", "How old are you? 12\nNext year: 13" in les.text(".pc-console"), les.text(".pc-console"))
    les.run()
    les.part(".py-in").wait_for(timeout=90000)
    page.click(".pc-continue")
    check("Continue stops a program that waits", page.evaluate("() => !CppRun.running()"))

    # Quiz, gaps and trace table
    les.part("[data-pc-quiz] .quiz-text").get_by_text("3", exact=True).click()
    les.part(".quiz-button:text-is('Check')").click()
    les.part(".pc-try").click()
    les.run()
    les.idle()
    check("a prediction can be run", les.text(".pc-console").strip() == "3", les.text(".pc-console"))
    page.click(".pc-continue")
    check("a gap can sit inside [ ]", "scores[" in les.text(".pc-fillcode") and json.loads(les.part("[data-pc-fill]").get_attribute("data-answers")) == ["<<", "0"])
    for word in ("<<", "0"):
        les.part("[data-pc-tile]").filter(has_text=word).first.click()
    les.part(".quiz-button:text-is('Check')").click()
    check("the gaps pass", page.locator(".pc-continue").is_enabled())
    page.click(".pc-continue")
    check("the trace step shows", les.step.get_attribute("data-pc-step") == "trace")

    # Task 1: one test run
    les.go(NEXT_YEAR)
    les.submit()
    check("task 1: the starter fails", not les.passed() and "Not yet" in les.result(), les.result())
    check("task 1: the red note says what it looks for", "Next year: 13" in les.text(".pc-checks"))
    check("task 1: Submit shows the answer that it types", "Age: 12" in les.text(".pc-console"), les.text(".pc-console"))
    les.submit(code_of(NEXT_YEAR, "starter").replace("// Show the age next year here", "// age + 1\n  std::cout << \"Next year: 13\";"))
    marks = les.step.locator("[data-pc-check]")
    check("task 1: code in a comment does not count", "is-pass" in marks.nth(0).get_attribute("class") and "is-fail" in marks.nth(1).get_attribute("class"))
    les.submit(code_of(NEXT_YEAR, "solution").replace("age = 0;", "age = 0"))
    check("task 1: a compile error is explained", "Not checked yet" in les.result() and les.part(".pc-help").is_visible() and "line 4" in les.text(".pc-status"), les.text(".pc-status"))
    les.part(".py-goto").first.click()
    check("task 1: Show me the line", page.evaluate("() => { const a = document.activeElement; return a.value.slice(a.selectionStart, a.selectionEnd).includes('int age'); }"))
    les.submit(code_of(NEXT_YEAR, "solution").replace("  std::cin >> age;", "  std::cin >> age;\n  int more; std::cin >> more;"))
    check("task 1: asking for too much is explained", "asked for more answers" in les.result(), les.result())
    les.submit(code_of(NEXT_YEAR, "solution").replace("  std::cin >> age;", "  std::cin >> age;\n  int zero = 0; age = age / zero;"))
    check("task 1: a crash is explained", "stopped with an error" in les.result() and les.part(".pc-help").is_visible(), les.result())
    les.submit(code_of(NEXT_YEAR, "solution").replace("  std::cin >> age;", "  std::cin >> age;\n  while (age > 0) { }"))
    check("task 1: an endless loop is stopped", "ran for too long" in les.result(), les.result())
    les.submit(code_of(NEXT_YEAR, "solution").replace("  std::cin >> age;", "  std::cin >> age;\n  while (age > 0) { std::cout << age << \"\\n\"; }"))
    check("task 1: endless printing is stopped", "Too much output" in les.result() or "too long" in les.result(), les.result())
    les.run("int main() { while (true) { } }")
    page.wait_for_function("() => document.querySelector('.pc-step.is-current .pc-status').textContent.startsWith('Running')", timeout=60000)
    les.part("button:has-text('Stop')").click()
    check("Stop ends a program", "stopped" in les.text(".pc-status") and les.part(".py-run").is_visible())
    check("Continue is still off", page.locator(".pc-continue").is_disabled())
    les.submit(code_of(NEXT_YEAR, "solution"))
    check("task 1: the solution passes", les.passed() and "Great work" in les.result(), les.result())
    check("task 1: Continue is on", page.locator(".pc-continue").is_enabled())
    link = les.part(".cpp-toollink")
    link.focus()
    href = link.get_attribute("href")
    page.reload()
    page.wait_for_selector(".pc-step.is-current")
    check("the code is there after a reload", "age + 1" in les.part("textarea").input_value())
    check("the result is there after a reload", les.passed())
    les.part("button:has-text('Reset code')").click()
    check("Reset code", les.part("textarea").input_value() == code_of(NEXT_YEAR, "starter"))
    les.part("button:has-text('Undo reset')").click()
    check("Undo reset", "age + 1" in les.part("textarea").input_value())
    with page.expect_download() as got:
        les.part("button:has-text('Save')").first.click()
    check("Save gives a .cpp file", got.value.suggested_filename == "next_year.cpp", got.value.suggested_filename)
    tool = browser.new_page()
    tool.goto(base + "cpp-course/" + href)
    tool.wait_for_function("() => document.querySelector('[data-cppeditor] textarea').value.includes('age + 1')")
    check("Open in C++ Editor opens the learner's code", tool.input_value("[data-filename]") == "next_year.cpp")
    tool.close()

    # Task 2: a table of tests, compiled once
    les.go(MARKS)
    page.evaluate("() => { window.compiles = 0; const real = Worker.prototype.postMessage; Worker.prototype.postMessage = function (m, ...r) { if (m && m.op === 'compile') { window.compiles++; } return real.call(this, m, ...r); }; }")
    les.submit()
    rows = les.step.locator("[data-pc-test]")
    shown = [rows.nth(k).inner_text() for k in range(3)]
    check("task 2: only the boundary test fails", "Pass" in shown[0] and "✓" in shown[1] and "✗" in shown[2], shown)
    check("task 2: three tests, one compile", page.evaluate("() => window.compiles") == 1, page.evaluate("() => window.compiles"))
    les.submit(code_of(MARKS, "solution").replace("  std::cin >> mark;", "  std::cin >> mark;\n  while (mark == 20) { }"))
    shown = [rows.nth(k).inner_text() for k in range(3)]
    check("task 2: one endless test does not spoil the others", "✓" in shown[0] and "too long" in shown[1] and "✓" in shown[2], shown)
    les.submit(code_of(MARKS, "solution").replace("int main", "using namespace std;\nint main"))
    check("task 2: a check on the code itself", not les.passed() and "std:: in full" in les.result(), les.result())
    les.write("int main() { while (true) { } }")
    les.part(".pc-submit").click()
    les.part("button:has-text('Stop')").click()
    les.idle()
    check("task 2: Stop during Submit", "stopped" in les.text(".pc-status") and not les.part(".pc-result").is_visible())
    les.submit(code_of(MARKS, "solution"))
    check("task 2: the solution passes all tests", les.passed() and "all 3 tests" in les.result(), les.result())

    # Task 3: files
    les.go(FILES)
    check("task 3: the file is shown before a run", "Ben 64" in les.text(".pc-files"))
    check("task 3: no link to the tool, as it cannot take files", les.part(".cpp-toollink").count() == 0)
    les.submit()
    check("task 3: the starter fails", not les.passed() and "scores.txt (changed)" in les.text(".pc-files"), les.text(".pc-files"))
    les.submit(code_of(FILES, "solution"))
    check("task 3: the solution passes", les.passed(), les.result())
    les.run()
    les.idle()
    les.run()
    les.idle()
    check("task 3: every run starts with the same files", les.text(".pc-files").count("Chen 91") == 1, les.text(".pc-files"))
    page.click(".pc-continue")
    check("the lesson can be finished", page.locator("[data-pc-done]").is_visible())
    with page.expect_download() as got:
        page.click("[data-pc-save-progress]")
    check("Save progress", got.value.suggested_filename.startswith("cpp-basic-progress-"), got.value.suggested_filename)

    # Help ladder
    page.goto(base + "404.html")
    page.evaluate("() => localStorage.clear()")
    page.goto(base + LESSON)
    les.go(NEXT_YEAR)
    les.part("button:has-text('stuck')").click()
    for _ in range(20):
        full = les.part("button:has-text('Show the full solution')")
        if full.count():
            full.click()
            break
        les.part("button:has-text('Show the next line')").click()
    les.part("button:has-text('Copy it into my editor')").click()
    les.submit()
    check("the help ladder's solution passes", les.passed())

    # Notes page
    page.goto(base + NOTES)
    check("notes: the button opens the C++ Editor", "../tools/cpp-editor.html#code=p" in page.locator(".pc-open-editor").first.get_attribute("href"))
    check("notes: nothing is downloaded before a run", page.evaluate("() => !performance.getEntriesByType('resource').some(r => /cpp-compile-worker/.test(r.name))"))
    page.locator(".pc-try").first.click()
    page.locator(".pc-notes .py-run").first.click()
    page.wait_for_function("() => document.querySelector('.pc-console').textContent.includes('Hello!')", timeout=90000)
    check("notes: Try it runs", True)
    check("no script errors", not errors, errors)
    browser.close()

    # A slow download, and one that fails
    Quiet.mode = "slow"
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page()
    page.goto(base + LESSON)
    les = Lesson(page)
    les.go(NEXT_YEAR)
    les.write(code_of(NEXT_YEAR, "solution"))
    les.part(".pc-submit").click()
    page.wait_for_timeout(800)
    check("slow download: the bar says what is happening", les.part(".cpp-load").is_visible() and "run by itself" in les.text(".cpp-load"), les.step.inner_text()[-400:])
    les.idle()
    check("slow download: Submit then finishes by itself", les.passed() and not les.part(".cpp-load").is_visible())
    browser.close()
    Quiet.mode = "gone"
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page()
    page.goto(base + LESSON)
    les = Lesson(page)
    les.go(NEXT_YEAR)
    les.submit(code_of(NEXT_YEAR, "solution"))
    check("failed download: says so", "could not be loaded" in les.text(".pc-status") and not les.part(".cpp-note").count(), les.text(".pc-status"))
    Quiet.mode = ""
    les.submit()
    check("failed download: the next try works", les.passed())
    browser.close()

    # A browser that is too old
    browser = p.chromium.launch(channel="chrome")
    page = browser.new_page()
    page.add_init_script("WebAssembly.validate = () => false;")
    page.goto(base + LESSON)
    les = Lesson(page)
    les.go(NEXT_YEAR)
    check("old browser: says so, and Run is off", "too old" in les.text(".pc-status") and les.part(".py-run").is_disabled() and les.part(".pc-submit").is_disabled())
    browser.close()


# The lesson player (js/py-course.js) is shared, so some lessons of other courses are checked too: the task starts, fails as it is given, and
# passes with the solution from its own help ladder. Course folder, section number.
OTHERS = (("python-course", 1), ("python-course", 4), ("python-course-2", 3), ("python-course-2", 8), ("php-course", 2), ("php-course", 8), ("js-course", 2), ("js-course", 6))


def others(p, base):
    sys.path.insert(0, str(ROOT))
    import generate as g
    browser = p.chromium.launch(channel="chrome")
    for slug, number in OTHERS:
        context = browser.new_context(viewport={"width": 1280, "height": 900})
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        lessons = json.loads((ROOT / "content" / slug / f"section-{number}.json").read_text(encoding="utf-8"))["lessons"]
        for lesson in lessons:
            tasks = [n for n, s in enumerate(lesson["steps"], 1) if s["type"] == "code" and s.get("solution")]
            if not tasks:
                continue
            n, where = tasks[0], f"{slug} {lesson['id']}"
            page.goto(base + "404.html")
            page.evaluate("([k, id, n]) => localStorage.setItem(k, JSON.stringify({ reached: { [id]: n - 1 }, at: { [id]: n - 1 } }))",
                          [g.PC_COURSE_SETUP[slug]["store"], lesson["id"], n])
            page.goto(base + f"{slug}/{lesson['id']}.html")
            step = page.locator(".pc-step.is-current")
            step.locator(".pc-submit").click()
            result = step.locator(".pc-result")
            try:
                result.filter(has_text=re.compile("Not")).wait_for(timeout=40000)
                for _ in range(60):
                    full = step.locator("[data-help=full]")
                    if full.count():
                        full.click()
                    if step.locator("[data-help=copy]").count():
                        break
                    if not full.count():
                        step.locator("[data-help=next]").click()
                step.locator("[data-help=copy]").click()
                step.locator(".pc-submit").click()
                step.locator(".pc-result.is-pass").wait_for(timeout=40000)
                check(f"{where}: fails, then passes", page.locator(".pc-continue").is_enabled() and not errors, errors)
            except Exception as e:
                check(f"{where}: fails, then passes", False, str(e).splitlines()[0] + " | " + (result.inner_text() if result.count() else ""))
        context.close()
    browser.close()


def shots(p, base, folder):
    folder.mkdir(parents=True, exist_ok=True)
    browser = p.chromium.launch(channel="chrome")
    for width, height in ((390, 844), (768, 1024), (1280, 900)):
        for theme in ("light", "dark"):
            context = browser.new_context(viewport={"width": width, "height": height}, color_scheme=theme, has_touch=width < 1000, is_mobile=width < 1000)
            context.add_init_script(f"localStorage.setItem('fixwise-theme', '{theme}')")
            page = context.new_page()
            page.goto(base + LESSON)
            les = Lesson(page)

            def snap(name):
                page.wait_for_timeout(1800)
                wide = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
                check(f"{width} {theme} {name}: no sideways scrolling", wide <= 0, wide)
                les.step.screenshot(path=str(folder / f"{name}-{width}-{theme}.png"))
            les.go(MARKS)
            les.submit()
            snap("tests")
            les.go(NEXT_YEAR)
            les.submit(code_of(NEXT_YEAR, "solution").replace("age = 0;", "age = 0"))
            snap("error")
            les.submit(code_of(NEXT_YEAR, "solution"))
            snap("pass")
            les.go(FILES)
            les.submit()
            snap("files")
            context.close()
    browser.close()


def main():
    args = sys.argv[1:]
    site = Path(args[args.index("--site") + 1]) if "--site" in args else None
    folder = Path(args[args.index("--shots") + 1]) if "--shots" in args else None
    made = None if site else Path(tempfile.mkdtemp(prefix="cpp-site-"))
    if made:
        build(made)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(site or made)))
    server.handle_error = lambda *a: None
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}/"
    try:
        with sync_playwright() as p:
            if "--others" in args:
                others(p, base)
            elif folder:
                shots(p, base, folder)
            else:
                tests(p, base)
    finally:
        if made and "--keep" in args:
            print("The site is in", made)
        elif made:
            shutil.rmtree(made, ignore_errors=True)
    print(f"{sum(results)} of {len(results)} passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
