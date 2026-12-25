"""Tests PHP Basic in real PHP, in Chrome: python3 generate.py first, then python3 scripts/test_php_course.py [section number]
PHP and SQL (/php-course-2/): python3 scripts/test_php_course.py --2 [section number]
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
RUN = """([code, checks, more, at]) => new Promise(done => {
  const job = { files: { 'index.php': code, ...more }, main: 'index.php', ...at };   // at: the address or form values (Section 8 on)
  PhpRun.run(job, r => {
    if (!checks) { done(r); return; }
    PhpRun.mark(checks, job, r, HtmlCourse.runChecks, m => done({ ...r, marks: m.map(x => x.ok), help: PhpRun.help(r.errors, job.files, r.db), tips: PhpRun.tips(code, r.ended ? undefined : r.html, !!r.ended, job.files, { file: job.main, query: job.query || '', body: '' }, r.db) }));
  });
})"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def others(step, *keys):
    """The other files of a step, such as header.php (Section 7 on): from the first of these keys that it has."""
    return {name: "\n".join(body) for name, body in next((step[k] for k in keys if step.get(k)), {}).items()}


def starts(step):
    """Where the pretend browser starts: "index.php?game=Maze"."""
    file, _, query = step.get("address", "").partition("?")
    return {"main": file, "query": query} if file else {}


def levels_of(step):
    """The errors that an example should give: none, one, or a list (include gives two warnings)."""
    e = step.get("error") or []
    return e if isinstance(e, list) else [e]


def main(numbers, course="php"):   # course: "php", or "php2" for PHP and SQL
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    bad = count = 0

    def say(where, what):
        nonlocal bad
        bad += 1
        print("BAD", where, "|", what)

    def visits(where, s, files):
        """What the page must answer when a form is sent: "visits" of an example."""
        nonlocal count
        for v in s.get("visits", []):
            at = {"main": v.get("file", "index.php"), "get": v.get("get", {}), "post": v.get("post", {}), "method": "POST" if "post" in v else "GET"}
            r = page.evaluate(RUN, ["\n".join(s["code"]), None, files, at])
            count += 1
            if [e["level"] for e in r["errors"]] != levels_of(v) or v.get("sent", r["html"]) != r["html"]:
                say(where, f"visit {v}: {r['html']!r}")

    with sync_playwright() as p:
        page = p.chromium.launch(channel="chrome").new_page()
        page.goto(f"http://127.0.0.1:{server.server_port}/{"php-course-2/page-php-and-database" if course == "php2" else "php-course/what-a-server-does"}.html")
        if course == "php2":
            page.evaluate("PhpRun.hasShop = true; PhpRun.database({ 'shop.db': '../files/sql-course/shop-small.db' })")
        for n in numbers:
            lessons = importlib.import_module(f"make_{course}_section{n}").lessons
            for lesson in lessons:
                for k, s in enumerate(lesson["steps"], 1):
                    where = f"{lesson['id']} step {k}"
                    if s["type"] == "code":
                        r = page.evaluate(RUN, ["\n".join(s["starter"]), s["checks"], others(s, "files"), starts(s)])
                        if all(r["marks"]):
                            say(where, "the starter passes")
                        print("  starter", where, "|", " / ".join(f"line {h['line']}: {h['html']}" for h in r["help"] or r["tips"]))
                        r = page.evaluate(RUN, ["\n".join(s["solution"]), s["checks"], others(s, "solution_files", "files"), starts(s)])
                        if not all(r["marks"]):
                            say(where, f"the solution fails: {[c['label'] for c, ok in zip(s['checks'], r['marks']) if not ok]} {r['html']!r}")
                        if r["tips"]:
                            say(where, f"the solution gets a tip: {r['tips']}")
                        count += 2
                    elif s.get("code") and s["type"] in ("learn", "quiz", "fill") and not (s["type"] == "fill" and "<?php" not in "".join(s["code"])):
                        code = "\n".join(s["code"]).replace("[[", "").replace("]]", "")
                        r = page.evaluate(RUN, [code, None, others(s, "files", "test_files"), starts(s)])   # test_files: for a fill step, which has no file tabs
                        count += 1
                        levels = [e["level"] for e in r["errors"]]
                        if levels != levels_of(s) or r["ended"] != s.get("ended", ""):
                            say(where, f"errors {levels} {r['ended']} in {code!r}")
                        if s.get("sent") is not None and r["html"] != s["sent"]:
                            say(where, f"sent {r['html']!r}, not {s['sent']!r}")
                        visits(where, s, others(s, "files"))
            for c in importlib.import_module(f"make_{course}_notes{n}").concepts:
                ex = c["example"]
                r = page.evaluate(RUN, ["\n".join(ex["code"]), None, others(ex, "files"), starts(ex)])
                if [e["level"] for e in r["errors"]] != levels_of(ex) or ex.get("sent", r["html"]) != r["html"]:
                    say(f"notes {c['id']} example", r)
                visits(f"notes {c['id']} example", ex, others(ex, "files"))
                for t in c["practice"]:
                    a, b = (page.evaluate(RUN, ["\n".join(t[key]), None, others(t, *more), starts(t)]) for key, more in (("starter", ("files",)), ("solution", ("solution_files", "files"))))
                    if b["errors"] or b["ended"]:
                        say(f"notes {c['id']} {t['title']}", b["errors"])
                    if t["starter"] == t["solution"] and t.get("files") == t.get("solution_files"):
                        say(f"notes {c['id']} {t['title']}", "nothing to do")
                    count += 2
                count += 1
    print(count, "runs,", bad, "bad")
    return bad


if __name__ == "__main__":
    two = "--2" in sys.argv
    name, asked = "php2" if two else "php", [a for a in sys.argv[1:] if a != "--2"]
    sys.exit(1 if main(asked or [f.stem[len(f"make_{name}_section"):] for f in sorted((ROOT / "scripts").glob(f"make_{name}_section[0-9]*.py"))], name) else 0)
