"""Tests the C++ help (js/cpp-help.js) with the real engine in Chrome. Run: python3 scripts/test_cpp_help.py [name ...] [--dump FILE]
Each test in scripts/cpp_engine/help_tests.json is a program and what the help must say:
  line, html, text, more   what CppHelp.forCompile (or forCrash) returns; html and text are patterns
  crash                    the kind of crash: the program is run
  warnings                 pattern for the lines "line plain-text" of CppHelp.warnings, or "none"
  ok                       true: it must compile, with no warnings shown (used to check that a suggested fix works)
Every test program, and every program in tests.json, must also survive CppHelp.colour unchanged. The tests.json programs are correct, so
any warning they get is listed for a person to check. --dump writes every explanation as plain text. Needs Playwright and Chrome."""
import functools
import html
import http.server
import json
import re
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TESTS = json.loads((ROOT / "scripts/cpp_engine/help_tests.json").read_text(encoding="utf-8"))
ENGINE_TESTS = json.loads((ROOT / "scripts/cpp_engine/tests.json").read_text(encoding="utf-8"))
PAGE = """<!doctype html><script src="/js/cpp-run.js"></script><script src="/js/cpp-help.js"></script><script>
async function go(t) {
  var code = t.code.join("\\n"), c = await CppRun.compile(code), r = { ok: c.ok, log: c.log.slice(0, 600) };
  r.warnings = CppHelp.warnings(c, code);
  if (t.want.crash) {
    if (!c.ok) { return r; }
    var run = await CppRun.run(c.module, { limit: 8000 });
    r.crash = run.crash && run.crash.kind;
    if (run.crash) { r.help = CppHelp.forCrash(run.crash, code); }
  } else { r.help = CppHelp.forCompile(c, code); }
  return r;
}
function coloured(code) {   // the text must be the same after taking the colour away
  var d = document.createElement("div");
  d.innerHTML = CppHelp.colour(code);
  return d.textContent === code;
}
</script>"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers(); self.wfile.write(PAGE.encode())
        else:
            super().do_GET()

    def log_message(self, *args):
        pass


def plain(text):
    text = text.replace("<br>", "\n    ").replace("</p><p>", "\n  ")
    return html.unescape(re.sub(r"<[^>]+>", "", text))


def check(want, got):
    problems = []
    if want.get("ok"):
        if not got["ok"] or got["warnings"]:
            problems.append(f"wanted a clean compile, got {got['log']!r} {got['warnings']}")
        return problems
    if "warnings" in want:
        have = "\n".join(f"{w['line']} {plain(w['html'])}" for w in got["warnings"])
        if (have if want["warnings"] == "none" else not re.search(want["warnings"], have, re.S)):
            problems.append(f"warnings: wanted {want['warnings']!r}, got {have!r}")
        return problems
    help = got.get("help")
    if "crash" in want and got.get("crash") != want["crash"]:
        return [f"crash: wanted {want['crash']!r}, got {got.get('crash')!r} {got['log']!r}"]
    if not help:
        return [f"no help: {got['log']!r}"]
    for key in ("html", "text"):
        if key in want and not re.search(want[key], help[key], re.S):
            problems.append(f"{key}: wanted {want[key]!r}, got {help[key]!r}")
    for key in ("line", "more"):
        if key in want and help.get(key) != want[key]:
            problems.append(f"{key}: wanted {want[key]!r}, got {help.get(key)!r}")
    if re.search("Error on line", help["text"]) or help["html"].count("<p>") > 3:
        problems.append(f"wrong shape: {help!r}")
    return problems


def main():
    args, dump = sys.argv[1:], None
    if "--dump" in args:
        i = args.index("--dump")
        dump = args[i + 1]
        del args[i:i + 2]
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    bad, done, words = 0, 0, []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        page.goto(f"http://127.0.0.1:{server.server_port}/")
        page.evaluate("CppRun.load()")
        for t in TESTS:
            if args and t["name"] not in args:
                continue
            done += 1
            got = page.evaluate("go", t)
            problems = check(t["want"], got)
            if not page.evaluate("coloured", "\n".join(t["code"])):
                problems.append("colour() changed the text")
            if problems:
                bad += 1
                print("FAIL", t["name"], *("\n     " + x for x in problems), flush=True)
            said = ([got["help"]] if got.get("help") else []) + got["warnings"]
            if said and not t["want"].get("ok"):
                words.append(f"## {t['name']}\n" + "\n".join(f"[line {s['line']}] {s['text']}\n  {plain(s['html'])}" for s in said))
        if not args:
            print("\nWarnings on the correct programs in tests.json (check each by hand):")
            for t in ENGINE_TESTS:
                code = "\n".join(t["code"])
                if not page.evaluate("coloured", code):
                    bad += 1
                    print("FAIL colour()", t["name"])
                got = page.evaluate("go", {"code": t["code"], "want": {}})
                if got["ok"] and got["warnings"]:
                    for w in got["warnings"]:
                        print(f"   {t['name']}: line {w['line']} {w['text']} | {t['code'][w['line'] - 1].strip()[:90]}")
        print("speed of colour() and missingIncludes() on 2000 lines:", page.evaluate(
            """(function () { var code = Array(2000).fill('  std::cout << "a" << 1\\'000 << sqrt(x); // note').join("\\n"), a = performance.now();
            CppHelp.colour(code); var b = performance.now(); CppHelp.missingIncludes(code); return Math.round(b - a) + " ms, " + Math.round(performance.now() - b) + " ms"; })()"""))
        browser.close()
    if dump:
        Path(dump).write_text("# What the C++ help says\n\n" + "\n\n".join(words) + "\n", encoding="utf-8")
    print(f"{done} tests, {bad} problem(s).")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
