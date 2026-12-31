"""Runs Chatbots Basic in the site's own Python tool (js/py-course.js in Chrome), without a full build:
  python3 scripts/test_chatbot_course.py [section numbers]             Chatbots Basic
  python3 scripts/test_chatbot_course.py --course2 [section numbers]   Chatbots Intermediate (make_chatbot2_course.py)
  python3 scripts/test_chatbot_course.py --course3 [section numbers]   Chatbots Advanced (make_chatbot3_course.py)
Every example must show the output printed in the lesson, every starter must fail and every solution must pass, and every "predict"
program must run. Run make_chatbot_course.py first. Needs playwright and Google Chrome."""
import functools
import http.server
import importlib
import pathlib
import re
import sys
import tempfile
import threading

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
WHICH = "3" if "--course3" in sys.argv else "2" if "--course2" in sys.argv else ""
lib = importlib.import_module(f"chatbot{WHICH}_course_lib")
MAKER, SLUG = f"make_chatbot{WHICH}_course_s", "chatbot-course" + (WHICH and "-" + WHICH)
import generate as G

numbers = [int(a) for a in sys.argv[1:] if a.isdigit()] or ([1, 2] if WHICH == "3" else [1, 2, 3])
bad = []


def fail(where, why):
    bad.append(where)
    print("FAIL", where, "|", why)


def page_html(lesson, section):
    return ('<!DOCTYPE html><html lang="en" data-theme="light"><head><meta charset="utf-8"><title>t</title><link rel="stylesheet" href="../css/styles.css">'
            '<script src="../js/confirm-dialog.js" defer></script>' + G.pc_scripts(section["course"]) + '</head><body><main>' + G.pycourse_lesson_content(section, lesson) + '</main></body></html>')


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    for name in ("js", "css", "images"):
        (tmp / name).symlink_to(lib.ROOT / name)
    (tmp / "c").mkdir()
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=str(tmp)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}/c/"
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-proxy-server"])
        p = b.new_page(viewport={"width": 1280, "height": 900})
        p.set_default_timeout(9000)
        p.on("pageerror", lambda e: fail("page", str(e)))

        def show(k):
            p.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))", k)
            return p.locator(".pc-step").nth(k)

        def play(box, typed):
            """Click Run and answer the questions. Returns the output text."""
            box.locator(".py-run").first.click()
            for a in typed:
                i = box.locator("input.py-in")
                i.wait_for(timeout=9000)
                i.fill(a)
                i.press("Enter")
                p.wait_for_timeout(60)
            p.wait_for_function("e=>{const r=e.querySelector('.py-run');return !r.hidden}", arg=box.element_handle(), timeout=9000)
            p.wait_for_timeout(80)
            return box.locator(".pc-console").first.inner_text()

        def submit(sec, code):
            sec.locator("textarea.ce-area").fill(code)
            sec.get_by_role("button", name=re.compile("Submit")).first.click()
            res = sec.locator(".pc-result")
            p.wait_for_function("e=>{const r=e.querySelector('.pc-result');return r&&!r.hidden&&r.textContent}", arg=sec.element_handle(), timeout=40000)
            return "Great work" in res.inner_text(), res.inner_text()

        for n in numbers:
            L = importlib.import_module(f"{MAKER}{n}").L
            runs = {r["title"] + "\n".join(r["code"]): r for r in lib.RUNS}
            course = {**G.PC_COURSE_SETUP[SLUG], "slug": SLUG, "title": "Chatbots"}
            section = {"number": n, "title": "Test", "lessons": L, "course": course}
            course["sections"] = [section]
            getattr(G, "CHATCOURSE" + WHICH).update(course)
            for lesson in L:
                lesson["lang"] = "python"
                (tmp / "c" / f"{lesson['id']}.html").write_text(page_html(lesson, section), encoding="utf-8")
                p.goto(base + lesson["id"] + ".html")
                p.wait_for_selector(".pc-js, .ce", timeout=9000)
                done = 0
                for k, step in enumerate(lesson["steps"]):
                    where = f"{lesson['id']} step {k + 1} ({step.get('title') or step.get('ask', '')[:40]})"
                    sec = show(k)
                    try:
                        if step["type"] == "learn" and step.get("code"):
                            r = runs.get(step["title"] + "\n".join(step["code"]))
                            sec.locator(".pc-try").first.click()
                            box = sec.locator(".pc-example").first
                            out = play(box, r["typed"])
                            norm = lambda t: "\n".join(x.rstrip() for x in t.replace("\u00a0", " ").strip().split("\n"))
                            if r["fails"]:
                                if r["fails"] not in box.inner_text():
                                    fail(where, "expected " + r["fails"])
                            elif r["random"]:
                                if "Error" in out or len(out.split("\n")) < len(r["out"].split("\n")) - 1:
                                    fail(where, out)
                            elif norm(out) != norm(r["out"]):
                                fail(where, f"tool: {out!r}\n   page: {r['out']!r}")
                        elif step["type"] == "quiz" and step.get("predict"):
                            lines = [t.strip() for t in step["options"]]
                            if not step.get("typed"):
                                got = lib.run(step["code"], step.get("answers", []), step.get("vfiles"))
                                if lines[step["answer"]].replace("\n", " ") not in got.replace("\n", " ") and not step.get("loose"):
                                    fail(where, f"the right answer {lines[step['answer']]!r} is not in the output {got!r}")
                        elif step["type"] == "code":
                            ok, why = submit(sec, "\n".join(step["starter"]))
                            if ok:
                                fail(where, "the starter already passes")
                            for tag, sol in [("solution", step["solution"])] + [(f"other {i}", s) for i, s in enumerate(step.get("others", []), 1)]:
                                ok, why = submit(sec, "\n".join(sol))
                                if not ok:
                                    fail(where, tag + ": " + why)
                    except Exception as e:
                        fail(where, type(e).__name__ + " " + str(e)[:300])
                    done += 1
                print(f"  {lesson['id']}: {done} steps")
        b.close()
    server.shutdown()
print("problems:", len(bad))
sys.exit(bool(bad))
