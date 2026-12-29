"""Browser tests for the Command Prompt course: every task by hand (Submit fails first, the solution is typed line by line, Submit passes), every
Try it, page widths 320, 390, 768, 1024 and 1280 in light and dark, and the certificate. Expected: bad 0. Screenshots go to /tmp/t.
Run: python3 generate.py, then python3 -m http.server 8765 -d build, then python3 scripts/test_cmd_course_browser.py"""
import json
import os
from playwright.sync_api import sync_playwright

os.makedirs("/tmp/t", exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COURSES = ("cmd-course", "cmd-course-2", "cmd-course-3")
LES = []   # every lesson of the three courses, each with its page address
for slug in COURSES:
    C = f"{ROOT}/content/{slug}/"
    for s in json.load(open(C + "course.json"))["sections"]:
        LES += [dict(l, url=f"http://localhost:8765/{slug}/{l['id']}.html") for l in json.load(open(C + s["file"]))["lessons"]]
INDEXES = [{"id": c, "url": f"http://localhost:8765/{c}/index.html"} for c in COURSES]
LAST = [l for i, l in enumerate(LES) if i + 1 == len(LES) or LES[i + 1]["url"].split("/")[3] != l["url"].split("/")[3]]
SHOW = "document.querySelectorAll('[data-pc-step]').forEach(s=>s.classList.add('is-current'));document.querySelectorAll('details').forEach(d=>d.open=true)"
bad = n = 0
errs = []


def chk(ok, *a):
    global bad, n
    n += 1
    if not ok:
        bad += 1
        print("BAD", *a)


def enter(pg, box, line):
    """Types one line, or answers with one key or the wait button if the PC asks for that."""
    inp = box.locator(".cmd-input")
    for _ in range(40):
        if box.locator(".cmd-wait:not(:empty)").count():
            pg.keyboard.press("x")
        elif box.locator(".cmd-answers .cmd-key").count():
            box.locator(".cmd-screen").focus() if not inp.count() or not inp.is_visible() else inp.focus()
            pg.keyboard.press(line[:1] or "x")
            return
        elif inp.is_visible():
            inp.fill(line)
            inp.press("Enter")
            return
        pg.wait_for_timeout(50)
    chk(False, "no way to type", line)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None, args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 1280, "height": 1000})
    ctx.route("**/*", lambda r: r.continue_() if "localhost" in r.request.url or r.request.url.startswith(("data:", "blob:")) else r.abort())
    for les in LES:
        pg = ctx.new_page()
        pg.on("pageerror", lambda e, i=les["id"]: errs.append(i + " " + str(e)))
        pg.goto(les["url"])
        pg.evaluate(SHOW)
        for img in pg.locator("img.pc-figure, .pc-figure img").all():
            img.scroll_into_view_if_needed()
            pg.wait_for_timeout(30)
            chk(img.evaluate("async i=>{await i.decode().catch(()=>0);return i.naturalWidth>0}"), les["id"], "picture", img.get_attribute("src"))
        for i, box in enumerate(pg.locator("[data-pc-task]").all()):
            t = json.loads(box.get_attribute("data-task"))
            box.locator(".pc-submit").click()
            chk("Not yet" in box.locator(".pc-result").inner_text(), les["id"], i, "starter")
            lines = t["solution"].split("\n")
            if t.get("cmd", {}).get("edit"):
                box.locator("textarea.cmd-pad-area").first.fill(t["solution"] + "\n")
                lines = t.get("cmd", {}).get("run", []) + t.get("cmd", {}).get("inputs", [])
            for l in lines:
                enter(pg, box, l)
            box.locator(".pc-submit").click()
            chk("is-pass" in box.locator(".pc-result").get_attribute("class"), les["id"], i, "solution", box.locator(".pc-checks").inner_text())
        while pg.locator("[data-pc-try] .pc-try").count():
            pg.locator("[data-pc-try] .pc-try").first.click()
            pg.wait_for_timeout(120)
        for ex in pg.locator(".pc-example").all():
            if ex.locator(".py-run").count():
                ex.locator(".py-run").first.click()
                pg.wait_for_timeout(120)
                chk(len(ex.locator(".cmd-text").inner_text()) > 14, les["id"], "Try it")
        pg.close()
    for scheme in ("light", "dark"):
        c2 = b.new_context(viewport={"width": 1280, "height": 900}, color_scheme=scheme)
        c2.add_init_script(f"localStorage.setItem('fixwise-theme','{scheme}')")
        c2.route("**/*", lambda r: r.continue_() if "localhost" in r.request.url or r.request.url.startswith("data:") else r.abort())
        pg = c2.new_page()
        for les in INDEXES + LES:
            pg.goto(les["url"])
            pg.evaluate(SHOW)
            for w in (320, 390, 768, 1024, 1280):
                pg.set_viewport_size({"width": w, "height": 900})
                over = pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
                chk(over <= 0, scheme, les["id"], w, "sideways scroll", over)
        c2.close()
    pg = ctx.new_page()
    for les in LAST:   # each course ends with its own certificate
        pg.goto(les["url"])
        chk(pg.locator("[data-lc-cert-box]").count() == 1, les["id"], "certificate")
    b.close()
chk(not errs, "script errors", errs[:5])
print("checks", n, "bad", bad)
