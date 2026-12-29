"""Browser test of the Computer Essentials course (computer-course/) on the built pages.

Start page: every section, each with a picture. Menus: Computer Essentials shows as Coming soon and no link to the course
on the home page. Then every lesson (content/computer-course/section-*.json) is walked twice, in light and dark, with
the real buttons: Continue, Check (quiz and fill, answered right through data-answer and the word tiles), and for tasks
Submit (expected to fail first), wdPage.solve(), Submit (expected to pass), then Continue. At every step: no
sideways scroll at 320, 390, 768, 1024 and 1280 px, every picture loaded, and every activity on a learn step visible
at more than 150 px high. Light walk also: screenshots of activity steps, saved work back after a reload in the
middle of a task, the cheat sheet lists the key words, and "Go through the lesson again" clears the answers.
Console and page errors are checked on every page.

Run: python3 scripts/test_computer_course_browser.py [lesson ids ...]
Serves build/ itself on port 8796. Screenshots go to /tmp/shots/.
Expected: "N checks, 0 bad"."""
import functools
import http.server
import json
import os
import re
import socketserver
import sys
import threading

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COURSE = os.environ.get("COURSE", "computer-course")
C = ROOT + "/content/%s/" % COURSE
PORT = 8796
B = "http://127.0.0.1:%d/%s/" % (PORT, COURSE)
SHOTS = "/tmp/shots"
WIDTHS = (320, 390, 768, 1024, 1280)
MID = "connect-a-desktop-pc" if COURSE == "computer-course" else "disk-management" if COURSE == "computer-course-3" else "add-memory"   # the lesson for the mid-task reload and the "again" check
HIDE = ".site-header{display:none!important} html{scroll-behavior:auto!important}"
WANT = set(sys.argv[1:])

SECTIONS = json.load(open(C + "course.json"))["sections"]
LESSONS = []
for sec in SECTIONS:
    LESSONS += [(sec["number"], l) for l in json.load(open(C + sec["file"]))["lessons"]]
if WANT:
    LESSONS = [(n, l) for n, l in LESSONS if l["id"] in WANT]

bad = n = 0
problems = []
shot_dark_kinds = set()   # one dark screenshot per kind of activity


def chk(ok, *a):
    global bad, n
    n += 1
    if not ok:
        bad += 1
        text = " ".join(str(x) for x in a)
        problems.append(text)
        print("BAD", text, flush=True)
    return ok


def watch(pg, label):
    pg.on("pageerror", lambda e: chk(False, label, "page error:", str(e)[:200]))
    # aborted outside requests are expected (ERR_FAILED); everything else is an error
    pg.on("console", lambda m: m.type == "error" and "ERR_FAILED" not in m.text and chk(False, label, "console error:", m.text[:200]))


def route(r):
    """This server is for pages only: a POST (the site's own counter) gets an empty 204; other outside requests are cut."""
    u = r.request.url
    if "127.0.0.1" in u:
        if r.request.method == "POST":
            r.fulfill(status=204, body="")
        else:
            r.continue_()
    elif u.startswith(("data:", "blob:")):
        r.continue_()
    else:
        r.abort()


def context(browser, scheme, width=1280):
    ctx = browser.new_context(viewport={"width": width, "height": 900}, color_scheme=scheme)
    ctx.add_init_script("try { localStorage.setItem('fixwise-theme','%s') } catch (e) { /* a sandboxed preview */ }" % scheme)
    ctx.route("**/*", route)
    return ctx


def overflow(pg):
    return pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")


def pics_bad(pg):
    """Every picture on the page, loaded eagerly: the sources that did not load."""
    return pg.evaluate("async()=>{var o=[];for(const i of document.querySelectorAll('img[src]')){i.loading='eager';"
                       "await i.decode().catch(()=>0);if(!i.naturalWidth)o.push(i.getAttribute('src'))}return o}")


def cur_index(pg):
    return pg.evaluate("()=>[...document.querySelectorAll('[data-pc-step]')].findIndex(s=>s.classList.contains('is-current'))")


def sweep(pg, tag):
    for w in WIDTHS:
        pg.set_viewport_size({"width": w, "height": 900})
        over = overflow(pg)
        chk(over <= 0, tag, "sideways scroll at", w, "px:", over)
    pg.set_viewport_size({"width": 1280, "height": 900})


def open_lesson(pg, lid):
    pg.goto(B + lid + ".html")
    pg.evaluate("localStorage.clear()")          # a fresh start: no saved progress
    pg.goto(B + lid + ".html")
    pg.add_style_tag(content=HIDE)


def reload(pg):
    pg.reload()
    pg.add_style_tag(content=HIDE)


def shoot(pg, lid, k, w, dark=False):
    pg.set_viewport_size({"width": w, "height": 900})
    step = pg.locator("[data-pc-step]").nth(k)
    h = step.bounding_box()["height"]
    pg.set_viewport_size({"width": w, "height": int(min(max(900, h + 300), 4000))})
    step.evaluate("s=>s.scrollIntoView({block:'start'})")
    pg.screenshot(path="%s/%s-step%d-%d%s.png" % (SHOTS, lid, k + 1, w, "-dark" if dark else ""))
    pg.set_viewport_size({"width": 1280, "height": 900})


def poke(box):
    """One real change in a lab task: the first button (then a text box) inside the activity that changes its saved work."""
    before = box.evaluate("b=>b.wdPage.get()")
    for sel in (".lab button", ".lab input[type=text], .lab input:not([type]), .lab textarea"):
        items = box.locator(sel)
        for i in range(min(items.count(), 12)):
            it = items.nth(i)
            try:
                if not it.is_visible() or it.is_disabled():
                    continue
                if sel.startswith(".lab button"):
                    it.click(timeout=2000)
                else:
                    it.fill("12", timeout=2000)
            except Exception:
                continue
            if box.evaluate("b=>b.wdPage.get()") != before:
                return True
    return False


def walk(browser, scheme, num, les):
    lid, steps = les["id"], les["steps"]
    label = "%s [%s]" % (lid, scheme)
    light, mid = scheme == "light", lid == MID
    ctx = context(browser, scheme)
    pg = ctx.new_page()
    watch(pg, label)
    open_lesson(pg, lid)
    mid_done = False
    walked = 0
    for _ in range(len(steps) * 3 + 3):
        if pg.locator("[data-pc-done]").is_visible():
            break
        k = cur_index(pg)
        if k < 0 or k >= len(steps):
            chk(False, label, "no current step", k)
            break
        st = steps[k]
        kind = pg.locator("[data-pc-step]").nth(k).get_attribute("data-pc-step")
        tag = "%s step %d (%s)" % (lid, k + 1, st.get("title", ""))
        step = pg.locator("[data-pc-step]").nth(k)
        chk(kind == st["type"], tag, "step kind on the page is", kind, "but the content says", st["type"])
        broken = pics_bad(pg)
        chk(not broken, tag, "pictures that do not load:", broken)
        sweep(pg, tag)
        activity = kind == "code" or st.get("win") is not None
        if light and activity:
            for w in (390, 1280):
                shoot(pg, lid, k, w)
        if (not light) and activity:
            key = (st.get("win") or {}).get("lab") or "practice PC"
            if key not in shot_dark_kinds:
                shot_dark_kinds.add(key)
                shoot(pg, lid, k, 1280, dark=True)
        if kind == "learn":
            if st.get("win") is not None:
                ed = step.locator(".pc-editor")
                chk(ed.count() >= 1, tag, "activity missing on the learn step")
                if ed.count():
                    box = ed.first.bounding_box()
                    chk(ed.first.is_visible() and box and box["height"] > 150, tag, "activity not visible over 150 px:", box)
        elif kind == "quiz":
            ans = step.locator("[data-pc-quiz]").get_attribute("data-answer")
            step.locator('[data-pc-quiz] input[value="%s"]' % ans).check()
            step.get_by_role("button", name="Check", exact=True).click()
            chk(step.locator(".pc-feedback.is-right").count() == 1, tag, "the right answer was not accepted")
        elif kind == "fill":
            answers = json.loads(step.locator("[data-pc-fill]").get_attribute("data-answers"))
            for word in answers:
                tile = step.locator("[data-pc-tile]:not([disabled])").filter(
                    has_text=re.compile("^\\s*" + re.escape(word) + "\\s*$")).first
                tile.click()
            step.get_by_role("button", name="Check", exact=True).click()
            chk(step.locator(".pc-feedback.is-right").count() == 1, tag, "the right words were not accepted")
        elif kind == "code":
            box = step.locator("[data-pc-task]")
            box.locator(".pc-submit").click()
            chk("Not yet" in box.locator(".pc-result").inner_text(), tag, "Submit passed before anything was done")
            if mid and not mid_done:
                mid_done = True
                if chk(poke(box), tag, "no change could be made in the activity for the reload test"):
                    pg.wait_for_timeout(1200)                      # the work is saved 300 ms after a change
                    saved = box.evaluate("b=>b.wdPage.get()")
                    reload(pg)
                    chk(cur_index(pg) == k, tag, "after the reload the lesson is on another step")
                    box = pg.locator("[data-pc-step]").nth(k).locator("[data-pc-task]")
                    chk(box.evaluate("b=>b.wdPage.get()") == saved, tag, "saved work did not come back after a reload")
            try:
                box.evaluate("b=>b.wdPage.solve()")
            except Exception as e:
                chk(False, tag, "wdPage.solve() failed:", str(e).split("\n")[0][:160])
                break
            box.locator(".pc-submit").click()
            chk(box.locator(".pc-result.is-pass").count() == 1, tag, "Submit after the solution:",
                box.locator("[data-pc-check].is-fail").all_inner_texts())
        nxt = pg.locator(".pc-continue")
        if not chk(nxt.is_enabled(), tag, "Continue stays locked"):
            break
        nxt.click()
        walked += 1
    finished = pg.locator("[data-pc-done]").is_visible()
    chk(finished, label, "lesson did not reach the finish screen")
    print("walked", label, "steps:", walked, "of", len(steps), "finished:", finished, flush=True)
    if finished and light:
        fab = pg.locator(".pc-cheat-fab")
        if chk(fab.count() == 1, label, "no cheat sheet button"):
            fab.click()
            chk(pg.locator("#pc-cheat").is_visible(), label, "cheat sheet did not open")
            codes = pg.evaluate("()=>[...document.querySelectorAll('#pc-cheat code.pc-cheat-code')].map(c=>c.textContent.trim())")
            words = []
            for s in steps:
                for t in s.get("terms") or []:
                    if t["word"] not in words:
                        words.append(t["word"])
            missing = [w for w in words if w not in codes]
            chk(codes and not missing, label, "cheat sheet lacks key words:", missing, "| listed:", len(codes))
            pg.locator("#pc-cheat .calc-close").click()
        if mid:
            pg.locator("[data-pc-restart]").click()
            pg.wait_for_load_state()
            pg.add_style_tag(content=HIDE)
            chk(cur_index(pg) == 0, label, "Go through the lesson again did not go back to step 1")
            chk(pg.locator("[data-pc-quiz] input:checked").count() == 0, label, "answers were not cleared")
            logs = pg.evaluate("()=>[...document.querySelectorAll('[data-pc-task]')].map(b=>{try{const v=b.wdPage.get(); if(!v){return 0} const d=JSON.parse(v); return (d.s||d).log.length}catch(e){return -1}})")
            chk(logs and all(x == 0 for x in logs), label, "saved work was not cleared:", logs)
    ctx.close()


def start_page(browser):
    ctx = context(browser, "light")
    pg = ctx.new_page()
    watch(pg, "start page")
    pg.goto(B + "index.html")
    secs = pg.locator(".pc-section")
    chk(secs.count() == len(SECTIONS), "start page", "shows", secs.count(), "sections, not", len(SECTIONS))
    chk(pg.locator(".pc-section .pc-section-pic img").count() == len(SECTIONS), "start page", "each section needs a picture")
    broken = pics_bad(pg)
    chk(not broken, "start page pictures that do not load:", broken)
    ctx.close()


def menus(browser):
    """The menu is site-wide (about 3,000 pages carry it), so one page per folder and every page in the top folder."""
    pages = [ROOT + "/build/index.html"]
    top = sorted(os.listdir(ROOT + "/build"))
    for x in top:
        full = ROOT + "/build/" + x
        if x.endswith(".html") and full not in pages:
            pages.append(full)
        elif os.path.isdir(full):
            first = next((os.path.join(full, y) for y in sorted(os.listdir(full)) if y.endswith(".html")), None)
            if first and first not in pages:
                pages.append(first)
    pages = [f for f in pages if "Computer Essentials" in open(f, encoding="utf-8", errors="ignore").read()]
    ctx = context(browser, "light")
    for f in pages:
        rel = os.path.relpath(f, ROOT + "/build")
        pg = ctx.new_page()
        watch(pg, "menu page " + rel)
        pg.goto("http://127.0.0.1:%d/%s" % (PORT, rel))
        r = pg.evaluate("""()=>{const t=[...document.querySelectorAll('.nav-tool')].filter(e=>/Computer Essentials/.test(e.textContent));
            return {n:t.length, notSoon:t.filter(e=>!/Coming soon/.test(e.textContent)).map(e=>e.textContent.trim().slice(0,60)),
            linked:t.filter(e=>e.closest('a')).length,
            links:[...document.querySelectorAll('a[href*="computer-course"]')].map(a=>a.getAttribute('href'))}}""")
        if r["n"] == 0:
            print("info", rel, "has Computer Essentials text but no menu entry (not counted)", flush=True)
        chk(r["notSoon"] == [] and r["linked"] == 0, "menu on", rel, "Computer Essentials not all Coming soon:", r["notSoon"], "linked:", r["linked"])
        if rel == "index.html":
            chk(r["links"] == [], "home page links to computer-course:", r["links"])
        pg.close()
    ctx.close()


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    os.makedirs(SHOTS, exist_ok=True)
    srv = Server(("127.0.0.1", PORT), functools.partial(Quiet, directory=ROOT + "/build"))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None,
                              args=["--no-sandbox"])
        start_page(b)
        menus(b)
        for scheme in ("light", "dark"):
            for num, les in LESSONS:
                walk(b, scheme, num, les)
        b.close()
    srv.shutdown()
    print("%d checks, %d bad" % (n, bad))
    for pr in problems:
        print(" -", pr)
