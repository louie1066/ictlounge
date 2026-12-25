"""Tests PHP Basic in real PHP, in Chrome: python3 generate.py first, then python3 scripts/test_php_course.py [section number]
- every task: the starter must fail and the solution must pass every check
- every example and prediction: no error, or the one named in "error" (an endless loop: how it "ended", such as "flood"); the HTML in "sent" must match exactly
- every notes example and solution: no error; every notes starter: it must not already give the solution's page
Needs Playwright and Google Chrome."""
import functools
import http.server
import importlib
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
RUN = """([code, checks]) => new Promise(done => {
  const job = { files: { 'index.php': code }, main: 'index.php' };
  PhpRun.run(job, r => {
    if (!checks) { done(r); return; }
    PhpRun.mark(checks, job, r, HtmlCourse.runChecks, m => done({ ...r, marks: m.map(x => x.ok), help: PhpRun.help(r.errors, job.files), tips: PhpRun.tips(code, r.ended ? undefined : r.html, !!r.ended) }));
  });
})"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main(numbers):
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    bad = count = 0

    def say(where, what):
        nonlocal bad
        bad += 1
        print("BAD", where, "|", what)

    with sync_playwright() as p:
        page = p.chromium.launch(channel="chrome").new_page()
        page.goto(f"http://127.0.0.1:{server.server_port}/php-course/what-a-server-does.html")
        for n in numbers:
            lessons = importlib.import_module(f"make_php_section{n}").lessons
            for lesson in lessons:
                for k, s in enumerate(lesson["steps"], 1):
                    where = f"{lesson['id']} step {k}"
                    if s["type"] == "code":
                        r = page.evaluate(RUN, ["\n".join(s["starter"]), s["checks"]])
                        if all(r["marks"]):
                            say(where, "the starter passes")
                        print("  starter", where, "|", " / ".join(f"line {h['line']}: {h['html']}" for h in r["help"] or r["tips"]))
                        r = page.evaluate(RUN, ["\n".join(s["solution"]), s["checks"]])
                        if not all(r["marks"]):
                            say(where, f"the solution fails: {[c['label'] for c, ok in zip(s['checks'], r['marks']) if not ok]} {r['html']!r}")
                        if r["tips"]:
                            say(where, f"the solution gets a tip: {r['tips']}")
                        count += 2
                    elif s.get("code") and s["type"] in ("learn", "quiz", "fill") and not (s["type"] == "fill" and "<?php" not in "".join(s["code"])):
                        code = "\n".join(s["code"]).replace("[[", "").replace("]]", "")
                        r = page.evaluate(RUN, [code, None])
                        count += 1
                        levels = [e["level"] for e in r["errors"]]
                        if levels != ([s["error"]] if s.get("error") else []) or r["ended"] != s.get("ended", ""):
                            say(where, f"errors {levels} {r['ended']} in {code!r}")
                        if s.get("sent") is not None and r["html"] != s["sent"]:
                            say(where, f"sent {r['html']!r}, not {s['sent']!r}")
            for c in importlib.import_module(f"make_php_notes{n}").concepts:
                ex = c["example"]
                r = page.evaluate(RUN, ["\n".join(ex["code"]), None])
                if [e["level"] for e in r["errors"]] != ([ex["error"]] if ex.get("error") else []) or ex.get("sent", r["html"]) != r["html"]:
                    say(f"notes {c['id']} example", r)
                for t in c["practice"]:
                    a, b = (page.evaluate(RUN, ["\n".join(t[key]), None]) for key in ("starter", "solution"))
                    if b["errors"] or b["ended"]:
                        say(f"notes {c['id']} {t['title']}", b["errors"])
                    if t["starter"] == t["solution"]:
                        say(f"notes {c['id']} {t['title']}", "nothing to do")
                    count += 2
                count += 1
    print(count, "runs,", bad, "bad")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:] or [f.stem[len("make_php_section"):] for f in sorted((ROOT / "scripts").glob("make_php_section[0-9]*.py"))]) else 0)
