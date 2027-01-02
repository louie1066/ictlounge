"""Tests the C++ engine (js/cpp-run.js and its workers) in real Chrome. Run: python3 scripts/test_cpp_engine.py [name ...]
Each test is a program, what is typed, and what must come back. Needs Playwright and Chrome. Prints compile times and memory."""
import functools
import http.server
import json
import re
import subprocess
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TESTS = json.loads((ROOT / "scripts/cpp_engine/tests.json").read_text(encoding="utf-8"))
PAGE = """<!doctype html><script src="/js/cpp-run.js"></script><script>
async function go(t) {
  var c, asks = 0, typed = (t.type || []).slice(), files = {};
  try { c = await CppRun.compile(t.code.join("\\n")); } catch (e) { return { end: "broken", text: e.message }; }
  if (!c.ok) { return { end: "errors", ms: c.ms, text: c.messages.map(function (m) { return m.line + " " + m.level + " " + m.text; }).join("\\n") }; }
  var o = { files: t.files, limit: t.limit || 8000 };
  if (t.submit) { o.inputs = typed; } else { o.ask = function (answer) { asks++; if (typed.length) { answer(typed.shift()); } else { CppRun.stop(); } }; }
  var r = await CppRun.run(c.module, o);
  Object.keys(r.files).forEach(function (n) { files[n] = new TextDecoder().decode(r.files[n]); });
  return { end: r.end, ms: c.ms, run: r.ms, asks: asks, code: r.code, crash: r.crash && [r.crash.kind, r.crash.line, r.crash.text].join("|"), out: r.out.slice(0, 2000), files: files,
    warn: c.messages.map(function (m) { return m.line + " " + m.text; }).join("\\n") };
}
</script>"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers(); self.wfile.write(PAGE.encode())
        else:
            super().do_GET()

    def log_message(self, *args):
        pass


def memory():
    rows = subprocess.run(["ps", "-eo", "rss,args"], capture_output=True, text=True).stdout.splitlines()
    return max([int(r.split()[0]) for r in rows if "--type=renderer" in r] or [0]) // 1024


def main():
    only = sys.argv[1:]
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    bad, top = 0, 0
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        page.on("console", lambda m: print("   console:", m.text[:200]) if "favicon" not in m.text and "404" not in m.text else None)
        page.goto(f"http://127.0.0.1:{server.server_port}/")
        print("supported:", page.evaluate("CppRun.supported()"), " first start:", page.evaluate("CppRun.load()"), "ms, memory", memory(), "MB")
        for t in TESTS:
            if only and t["name"] not in only:
                continue
            got, problems = page.evaluate("go", t), []
            for key, want in t["want"].items():
                have = got.get(key)
                if key in ("out", "text", "crash", "warn"):
                    if not re.search(want, str(have), re.S):
                        problems.append(f"{key}: wanted {want!r}, got {have!r}")
                elif have != want:
                    problems.append(f"{key}: wanted {want!r}, got {have!r}")
            top = max(top, memory())
            bad += bool(problems)
            print("FAIL" if problems else "ok  ", t["name"], got.get("ms"), "ms", *("\n     " + x for x in problems), ("\n     " + json.dumps(got)[:700]) if problems else "")
        browser.close()
    print(f"{bad} problem(s). Most memory used by the page: {top} MB")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
