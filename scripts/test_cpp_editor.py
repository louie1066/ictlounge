"""Tests the C++ Editor page (build/tools/cpp-editor.html) in real Chrome. Run python3 generate.py first, then:
    python3 scripts/test_cpp_editor.py                     the tests
    python3 scripts/test_cpp_editor.py --shots FOLDER      screenshots next to the Python Editor, and the sideways scroll check
Needs Playwright and Chrome. The compiler uses about 700 MB, so only one browser is opened at a time."""
import functools
import http.server
import sys
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

BUILD = Path(__file__).resolve().parent.parent / "build"
PAGE = "tools/cpp-editor.html"
AREA = "[data-cppeditor] textarea"
OUT = "[data-cppeditor] [data-console]"
STATUS = "[data-cppeditor] [data-status-text]"
BOX = OUT + " .py-in"

# What is typed for each example, and text that the output must then have.
EXAMPLES = {
    "io": (["Ana Smith", "12"], ["Hello, Ana Smith!", "Next year: 13"]),
    "grades": (["85"], ["Grade A"]),
    "times": (["7"], ["1 x 7 = 7", "12 x 7 = 84"]),
    "guess": (None, ["Correct! Tries:"]),
    "validate": (["abc", "99", "4"], ["Not a number", "Out of range", "Thank you: 4"]),
    "totals": ([], ["Total: 414", "Highest: 91", "Average: 69"]),
    "strings": (["Banana"], ["Letters: 6", "Vowels: 3"]),
    "functions": ([], ["--------------------", "The area is 24"]),
    "struct": ([], ["Ana is 12", "Ben is 13", "Chen is 12"]),
    "file": ([], ["Ana 78", "Ben 64"]),
    "class": ([], ["Not enough money", "Balance: 30"]),
    "sort": ([], ["Ana\nChen\nPriya\nBartholomew"]),
}

results = []


def check(name, good, detail=""):
    results.append(bool(good))
    print("ok  " if good else "FAIL", name, "" if good else detail, flush=True)


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve():
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=str(BUILD)))
    server.handle_error = lambda *args: None   # the browser drops connections when a page closes
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}/"


def code(*lines):
    return "\n".join(lines)


def program(body, includes=("iostream",)):
    return code(*["#include <%s>" % n for n in includes], "", "int main() {", body, "}", "")


def status(page):
    return page.inner_text(STATUS)


def wait_status(page, start, timeout=90):
    page.wait_for_function("([s, t]) => document.querySelector(s).textContent.startsWith(t)", arg=[STATUS, start], timeout=timeout * 1000)


def ready(page):
    page.wait_for_selector("[data-load].is-done", state="attached", timeout=90000)


def run(page, source=None):
    if source is not None:
        page.fill(AREA, source)
    page.click("[data-cppeditor] [data-run]")


def finished(page, timeout=90):
    page.wait_for_function("() => !document.querySelector('[data-cppeditor]').classList.contains('py--running')", timeout=timeout * 1000)


def type_answer(page, text):
    page.wait_for_selector(BOX, timeout=90000)
    page.fill(BOX, text)
    page.press(BOX, "Enter")


def guess(page):
    low, high = 1, 20
    while True:
        middle = (low + high) // 2
        type_answer(page, str(middle))
        page.wait_for_function("() => document.querySelector('[data-cppeditor] .py-in') || !document.querySelector('[data-cppeditor]').classList.contains('py--running')")
        out = page.inner_text(OUT)
        if "Correct" in out:
            return
        if out.rfind("Too low") > out.rfind("Too high"):
            low = middle + 1
        else:
            high = middle - 1


def tests(p, base):
    browser = p.chromium.launch(channel="chrome")
    errors = []

    def new_page(init=None, **options):
        context = browser.new_context(viewport={"width": 1280, "height": 900}, accept_downloads=True, permissions=["clipboard-read", "clipboard-write"], **options)
        page = context.new_page()
        page.set_default_timeout(60000)
        page.on("pageerror", lambda e: errors.append(str(e)))
        if init:
            page.add_init_script(init)
        return page

    # First visit: Run pressed while C++ is still loading
    page = new_page()
    page.goto(base + PAGE)
    check("Run is orange before the first run", page.get_attribute("[data-run]", "data-runfirst") is not None)
    run(page)
    check("Run during loading says what is happening", "run by itself" in page.inner_text(OUT), page.inner_text(OUT))
    type_answer(page, "Ana")
    type_answer(page, "12")
    wait_status(page, "Program finished.")
    check("program then runs by itself", "Hello, Ana!" in page.inner_text(OUT) and "13" in page.inner_text(OUT), page.inner_text(OUT))
    ready(page)

    # Examples
    ids = page.eval_on_selector_all("[data-examples] option[value]:not([value=''])", "els => els.map(e => e.value)")
    check("every example has a test", sorted(ids) == sorted(EXAMPLES), ids)
    longest = 0
    for name in ids:
        typed, wanted = EXAMPLES[name]
        page.select_option("[data-examples]", name)
        longest = max(longest, *[len(line) for line in page.input_value(AREA).split("\n")])
        began = time.time()
        run(page)
        if typed is None:
            guess(page)
        else:
            for text in typed:
                type_answer(page, text)
        finished(page)
        out = page.inner_text(OUT)
        good = status(page) == "Program finished." and all(w in out for w in wanted) and page.is_hidden("[data-tips]") and page.is_hidden("[data-help]")
        check(f"example {name} ({time.time() - began:.1f} s)", good, [status(page), out, page.inner_text("[data-cppeditor] [data-tips-list]")])
    check(f"longest example line is {longest} characters", longest <= 42)

    # Compile error
    run(page, program('  std::cout << "a"\n  std::cout << "b";\n  int x = y;'))
    finished(page)
    check("compile error: red line and status", "Error" in page.inner_text(OUT + " .py-errtext") and "did not run" in status(page), [status(page), page.inner_text(OUT)])
    check("compile error: help box and line button", page.is_visible("[data-help]") and page.inner_text("[data-goto]").startswith("Show me line "), page.inner_text("[data-help]"))
    check("compile error: red line number", page.locator("[data-cppeditor] .py-errline").count() == 1)
    check("compile error: more errors note", "Fix this one first" in page.inner_text("[data-help]"), page.inner_text("[data-help]"))
    page.click("[data-fullmsg] summary")
    check("compile error: full message", "error:" in page.inner_text("[data-fullmsg] pre"))
    page.click("[data-goto]")
    check("Show me line selects the line", page.evaluate("s => { const a = document.querySelector(s); return a.value.slice(a.selectionStart, a.selectionEnd); }", AREA).strip() != "")

    # Crash
    run(page, program('  std::vector<int> v = {1, 2};\n  std::cout << "start\\n";\n  std::cout << v.at(5);', ("iostream", "vector")))
    finished(page)
    check("crash: output kept, red error, help", "start" in page.inner_text(OUT) and page.locator(OUT + " .py-errtext").count() == 1 and page.is_visible("[data-help]")
          and "stopped because of an error" in status(page), [status(page), page.inner_text(OUT), page.inner_text("[data-help]")])
    check("crash: no full message", page.is_hidden("[data-fullmsg]"))
    run(page, program('  int a = 0;\n  std::cout << 5 / a;'))
    finished(page)
    check("divide by zero gives the line", "line 5" in status(page), status(page))

    # Return code and cerr
    run(page, program('  std::cerr << "oops\\n";\n  return 3;'))
    finished(page)
    check("return code", status(page) == "Program finished. It returned the code 3.", status(page))
    check("cerr has its own colour", page.inner_text(OUT + " .cpp-err").strip() == "oops")

    # Warnings
    run(page, program('  int x = 0;\n  if (x = 5) std::cout << "ran";'))
    finished(page)
    check("warning: program still runs, tip shown", "ran" in page.inner_text(OUT) and page.is_visible("[data-tips]") and page.inner_text("[data-tips-title]") == "Tip",
          [status(page), page.inner_text(OUT)])
    if page.is_visible("[data-tips]"):
        check("warning: line button", page.inner_text("[data-tips] .py-goto") == "Show me line 5", page.inner_text("[data-tips]"))

    # Stop in an endless loop, with and without printing
    run(page, program("  volatile int i = 0;\n  while (true) { i = 1; }"))
    wait_status(page, "Running")
    wait_status(page, "Still running", 20)
    page.click("[data-stop]")
    check("Stop in an endless loop", status(page) == "Program stopped." and page.is_enabled("[data-run]"), status(page))
    run(page, program('  while (true) { std::cout << "x\\n"; }'))
    finished(page)
    check("endless printing ends by itself", page.is_visible("[data-help]"), status(page))

    # Stop while compiling
    slow = program('  std::regex r("a+");\n  std::cout << std::regex_match("aaa", r) << "LATE";', ("iostream", "regex"))
    run(page, slow)
    wait_status(page, "Compiling")
    page.wait_for_timeout(100)
    check("compiling note in the output", "Compiling" in page.inner_text(OUT), page.inner_text(OUT))
    page.click("[data-stop]")
    check("Stop while compiling", status(page) == "Program stopped." and page.inner_text(OUT).strip() == "", [status(page), page.inner_text(OUT)])
    run(page, program('  std::cout << "second";'))
    finished(page)
    page.wait_for_timeout(1500)
    check("the abandoned compile is ignored", page.inner_text(OUT).strip() == "second" and status(page) == "Program finished.", [status(page), page.inner_text(OUT)])

    # Stop while waiting for typing
    run(page, program('  std::cout << "Number? ";\n  int n = 0;\n  std::cin >> n;\n  std::cout << "got " << n;'))
    page.wait_for_selector(BOX, timeout=90000)
    page.click("[data-stop]")
    check("Stop while waiting for typing", status(page) == "Program stopped." and page.locator(BOX).count() == 0 and "got" not in page.inner_text(OUT), page.inner_text(OUT))

    # Files
    page.select_option("[data-examples]", "file")
    run(page)
    finished(page)
    check("files: panel opens and lists the file", page.get_attribute("[data-files]", "open") is not None and "scores.txt" in page.inner_text("[data-files]"), page.inner_text("[data-files]"))
    page.click("[data-files] button[aria-label='View scores.txt']")
    check("files: View shows the text", "Ben 64" in page.inner_text(".cpp-fileview"), page.inner_text("[data-files]"))
    with page.expect_download() as got:
        page.click("[data-files] button[aria-label='Download scores.txt']")
    check("files: download", got.value.suggested_filename == "scores.txt" and Path(got.value.path()).read_text() == "Ana 78\nBen 64\n")
    page.set_input_files("[data-addfile]", files=[{"name": "my data.csv", "mimeType": "text/csv", "buffer": b"apple,3\n"}])
    page.wait_for_selector("[data-files] >> text=added by you")
    check("files: added file is marked", "added by you" in page.inner_text("[data-files]"), page.inner_text("[data-files]"))
    change = program('  std::ifstream in("my data.csv");\n  std::string line;\n  std::getline(in, line);\n  std::cout << line;\n  std::ofstream out("my data.csv");\n  out << "pear,9\\n";',
                     ("fstream", "iostream", "string"))
    for turn in ("first", "second"):
        run(page, change + "// " + turn)
        finished(page)
        check(f"files: added file given to the {turn} run, as added", page.inner_text(OUT).strip() == "apple,3", page.inner_text(OUT))
    check("files: a changed file is marked", "changed by your program" in page.inner_text("[data-files]"), page.inner_text("[data-files]"))
    page.set_input_files("[data-addfile]", files=[{"name": "pic.bin", "mimeType": "application/octet-stream", "buffer": bytes([0, 1, 2, 255])}])
    page.click("[data-files] button[aria-label='View pic.bin']")
    check("files: not text", "not text" in page.inner_text("[data-files]"))
    page.click("[data-files] button[aria-label='Remove pic.bin']")
    page.set_input_files("[data-addfile]", files=[{"name": "big.txt", "mimeType": "text/plain", "buffer": b"a" * (1024 * 1024 + 1)}])
    check("files: over 1 MB refused", "too big" in status(page), status(page))
    page.click("[data-files] button[aria-label='Remove my data.csv']")
    check("files: Remove", page.locator("[data-files] li").count() == 0, page.inner_text("[data-files]"))

    # Typing and indent
    page.fill(AREA, "")
    page.click(AREA)
    keys = page.keyboard
    value = lambda: page.input_value(AREA)
    keys.type("int main() {")
    keys.press("Enter")
    check("Enter after { indents 2", value() == "int main() {\n  ", repr(value()))
    keys.type("if (x) { // why")
    keys.press("Enter")
    check("Enter after { and a comment", value().endswith("// why\n    "), repr(value()))
    keys.type("}")
    check("} takes one level off", value().endswith("// why\n  }"), repr(value()))
    keys.press("Control+z")
    check("Undo after }", value().endswith("// why\n    "), repr(value()))
    page.fill(AREA, "  f() {}")
    page.evaluate("s => document.querySelector(s).setSelectionRange(7, 7)", AREA)
    keys.press("Enter")
    keys.type("X")
    check("Enter between { and }", value() == "  f() {\n    X\n  }", repr(value()))
    page.fill(AREA, "a")
    keys.press("Home")
    keys.press("Tab")
    check("Tab is 2 spaces", value() == "  a", repr(value()))
    page.fill(AREA, "     a")
    keys.press("Shift+Tab")
    check("Shift+Tab takes 2 off", value() == "   a", repr(value()))
    page.fill(AREA, "")
    keys.type('("[')
    check("no auto-closing", value() == '("[', repr(value()))

    # Ctrl+Enter, link, download, reload, reset
    mine = program('  std::cout << "caf\u00e9 <ok> & more"; // \u2713')
    page.fill(AREA, mine)
    page.fill("[data-filename]", "my link")
    page.press("[data-filename]", "Tab")
    page.click(AREA)
    keys.press("Control+Enter")
    finished(page)
    check("Ctrl+Enter runs", "caf\u00e9 <ok> & more" in page.inner_text(OUT), page.inner_text(OUT))
    with page.expect_download() as got:
        page.click("[data-download]")
    check("Download .cpp", got.value.suggested_filename == "my_link.cpp" and Path(got.value.path()).read_text(encoding="utf-8") == mine)
    page.click("[data-codelink]")
    wait_status(page, "Link copied")
    link = page.evaluate("navigator.clipboard.readText()")
    check("link has the Python Editor's format", "#code=z" in link and link.endswith("&name=my_link.cpp"), link)
    page.wait_for_timeout(600)
    page.reload()
    check("reload keeps code and name", page.input_value(AREA) == mine and page.input_value("[data-filename]") == "my_link.cpp")
    other = new_page()
    other.goto(link)
    other.wait_for_function("s => document.querySelector(s).textContent.startsWith('Opened the code')", arg=STATUS)
    check("link round trip", other.input_value(AREA) == mine and other.input_value("[data-filename]") == "my_link.cpp")
    other.context.close()
    page.set_input_files("[data-file]", files=[{"name": "lab 1.txt", "mimeType": "text/plain", "buffer": b"int main() {}\r\n"}])
    page.wait_for_function("s => document.querySelector(s).value.startsWith('int main')", arg=AREA)
    check("Open file", page.input_value(AREA) == "int main() {}\n" and page.input_value("[data-filename]") == "lab_1.cpp")
    page.click("[data-restore]")
    check("Bring back my previous code", page.input_value(AREA) == mine)
    page.click("[data-reset]")
    page.click("dialog >> text=Yes, reset")
    check("Reset", "My first C++ program" in page.input_value(AREA))
    page.context.close()

    # Mobile data: nothing is downloaded until Run
    page = new_page("Object.defineProperty(navigator, 'connection', { value: { saveData: false, type: 'cellular' } });")
    asked = []
    page.on("request", lambda r: asked.append(r.url) if "cpp" in r.url and r.url.split("?")[0].endswith((".gz", "worker.js")) else None)
    page.goto(base + PAGE)
    page.wait_for_timeout(5000)
    check("mobile data: waits for Run", not asked and page.is_hidden("[data-load]"), asked)
    run(page, program('  std::cout << "now";'))
    finished(page)
    check("mobile data: Run loads and runs", "now" in page.inner_text(OUT), page.inner_text(OUT))
    page.context.close()

    # The download fails, then works
    page = new_page("Object.defineProperty(navigator, 'connection', { value: { saveData: true } });", service_workers="block")
    page.context.route("**/llvm.wasm.gz*", lambda route: route.abort())
    page.goto(base + PAGE)
    run(page, program('  std::cout << "back";'))
    finished(page)
    check("load failure message", "could not be loaded" in status(page), status(page))
    page.context.unroute("**/llvm.wasm.gz*")
    run(page)
    finished(page)
    check("Run again retries", "back" in page.inner_text(OUT), [status(page), page.inner_text(OUT)])
    page.context.close()

    # An old browser
    page = new_page("WebAssembly.validate = () => false;")
    page.goto(base + PAGE)
    page.wait_for_selector("[data-cppeditor]:not([hidden])")
    check("old browser: message, Run off, editing works", page.is_visible("[data-old]") and page.is_disabled("[data-run]") and page.is_editable(AREA) and page.is_hidden("[data-load]"))
    page.context.close()

    check("no script errors", not errors, errors)
    browser.close()


def shots(p, base, folder):
    folder.mkdir(parents=True, exist_ok=True)
    browser = p.chromium.launch(channel="chrome")
    for name in ("cpp", "python"):
        for width in (390, 768, 1280):
            for theme in ("light", "dark"):
                context = browser.new_context(viewport={"width": width, "height": 900}, has_touch=width < 1024, reduced_motion="reduce")
                context.add_init_script(f"localStorage.setItem('fixwise-theme', '{theme}')")
                page = context.new_page()
                page.goto(base + ("tools/cpp-editor.html" if name == "cpp" else "tools/python-editor.html"))
                root = "[data-cppeditor]" if name == "cpp" else "[data-pyeditor]"
                page.wait_for_selector(root + ":not([hidden])")
                if name == "cpp":
                    ready(page)
                shot = lambda what: page.locator(root).screenshot(path=str(folder / f"{name}-{width}-{theme}-{what}.png"))
                shot("1-before")
                page.click(root + " [data-run]")
                for text in ("Ana", "12"):
                    page.wait_for_selector(root + " .py-in", timeout=90000)
                    page.fill(root + " .py-in", text)
                    page.press(root + " .py-in", "Enter")
                page.wait_for_function("s => document.querySelector(s + ' [data-status-text]').textContent.startsWith('Program finished')", arg=root, timeout=90000)
                shot("2-run")
                if name == "cpp":
                    page.fill(root + " textarea", program('  int total = 0\n  std::cout << totl;'))
                else:
                    page.fill(root + " textarea", 'total = 0\nfor i in range(3)\n    print(totl)')
                page.click(root + " [data-run]")
                page.wait_for_selector(root + " [data-help]:not([hidden])", timeout=90000)
                page.wait_for_timeout(400)
                shot("3-error")
                if width == 1280:
                    page.select_option(root + " [data-examples]", "file" if name == "cpp" else "grades")
                    page.click(root + " [data-full]")
                    page.wait_for_timeout(500)
                    page.click(root + " [data-run]")
                    if name == "python":
                        page.wait_for_selector(root + " .py-in")
                        page.fill(root + " .py-in", "70")
                        page.press(root + " .py-in", "Enter")
                    page.wait_for_timeout(5000)
                    page.screenshot(path=str(folder / f"{name}-{width}-{theme}-4-full.png"))
                context.close()
    for width in (320, 390, 768, 1280):
        context = browser.new_context(viewport={"width": width, "height": 800})
        page = context.new_page()
        page.goto(base + PAGE)
        ready(page)
        before = page.evaluate("document.documentElement.scrollWidth")
        page.select_option("[data-examples]", "file")
        run(page)
        finished(page)
        page.click("[data-files] button[aria-label='View scores.txt']")
        page.set_input_files("[data-addfile]", files=[{"name": "a_very_long_file_name_for_a_small_phone_screen.csv", "mimeType": "text/csv", "buffer": b"1,2\n" * 50}])
        run(page, program('  int a_variable_with_a_very_long_name_indeed = 0;\n  if (a_variable_with_a_very_long_name_indeed = 1) std::cout << std::string(200, \'x\');', ("iostream", "string")))
        finished(page)
        mid = page.evaluate("document.documentElement.scrollWidth")
        page.locator("[data-cppeditor]").screenshot(path=str(folder / f"cpp-{width}-files.png"))
        run(page, program('  std::cout << "a"\n  std::cout << a_name_that_is_very_long_and_has_no_spaces_in_it_at_all;'))
        finished(page)
        page.click("[data-fullmsg] summary")
        after = page.evaluate("document.documentElement.scrollWidth")
        check(f"no sideways scroll at {width}", max(before, mid, after) <= width, (before, mid, after))
        context.close()
    browser.close()


def main():
    base = serve()
    with sync_playwright() as p:
        if "--shots" in sys.argv:
            shots(p, base, Path(sys.argv[sys.argv.index("--shots") + 1]))
        else:
            tests(p, base)
    print(f"{sum(results)} of {len(results)} checks passed")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
