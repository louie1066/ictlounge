"""Excel Expert Section 10: goes through lesson 1, both practice exams, the final quiz, the certificate and the notes in Chrome (phone, tablet and desktop, light and dark).
The exam tools (start, timer, submit, flag, task list, finish, result, start again) are used with real clicks. The answers are put in with the same code as "Copy it into my editor",
because sections 1 to 9 already test every Excel tool with real clicks.
Run: python3 generate.py, serve build/ on port 8765 (cd build && python3 -m http.server 8765), then python3 scripts/test_excel_expert_section10_browser.py [folder for screenshots]"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
R = str(Path(__file__).resolve().parent.parent) + "/"; B = "http://localhost:8765/excel-expert/"; KEY = "computelounge-excelcourse4-v1"
L = json.load(open(R + "content/excel-expert/section-10.json"))["lessons"]
SHOTS = sys.argv[1] if len(sys.argv) > 1 else ""
EXAMS = [(1, {3, 7, 15, 20}, "Workbook options and settings 2 of 3 Manage and format data 5 of 6 Formulas and macros 5 of 6 Charts and tables 4 of 5"),   # lesson, the tasks that are left as they are, the marks for each area
         (2, {3, 10, 12, 20}, "Workbook options and settings 1 of 2 Manage and format data 6 of 7 Formulas and macros 4 of 5 Charts and tables 5 of 6")]
bad = n = 0
def ok(name, c, extra=""):
    global bad, n
    n += 1
    if not c: bad += 1; print("FAIL", name, str(extra)[:600])
CUT = "()=>[...document.querySelectorAll('.pc-step.is-current td.xl-cell[data-key]')].filter(c=>{if(!c.innerText.trim())return false;const r=document.createRange();r.selectNodeContents(c);return r.getBoundingClientRect().width>c.clientWidth-2}).map(c=>c.innerText)"
with sync_playwright() as p:
    ch = "/usr/bin/google-chrome"
    b = p.chromium.launch(executable_path=ch if os.path.exists(ch) else None, args=["--no-sandbox"])
    for w, theme in ((390, "light"), (768, "light"), (1280, "dark"), (320, "dark"), (1280, "light")):
        ph = w < 768
        ctx = b.new_context(viewport={"width": w, "height": 900}, has_touch=ph, is_mobile=ph)
        ctx.route(lambda u: "localhost" not in u, lambda r: r.abort())
        ctx.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}')}}catch(e){{}}")
        pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.set_default_timeout(5000)
        W = f"{w} {theme} "
        wide = lambda: pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
        st = lambda: pg.locator(".pc-step.is-current")
        hit = lambda x: (x.scroll_into_view_if_needed(), x.tap() if ph else x.click(), pg.wait_for_timeout(60))
        btn = lambda t, root=None: (root or pg).get_by_role("button", name=t).first
        shot = lambda f: SHOTS and theme == ("light" if ph else "dark") and w in (390, 1280) and pg.locator("[data-pc-lesson]").screenshot(path=f"{SHOTS}/{f}-{w}.png")
        look = lambda name: (ok(name + " width", wide() <= 1, wide()), ok(name + " cut text", not pg.evaluate(CUT), pg.evaluate(CUT)))
        saved = lambda: json.loads(json.loads(pg.evaluate(f"localStorage.getItem('{KEY}')"))["code"].get("exam|" + eid, "{}"))
        # ---- Lesson 1
        prog = {"done": {}, "reached": {L[0]["id"]: len(L[0]["steps"]) - 1}, "code": {}, "last": "", "help": {}}
        pg.goto(B + "index.html"); pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(prog)])
        pg.goto(B + L[0]["id"] + ".html"); pg.wait_for_timeout(300)
        for i, s in enumerate(L[0]["steps"]):
            pg.evaluate("i=>document.querySelectorAll('.pc-step').forEach((s,k)=>s.classList.toggle('is-current',k===i))", i); pg.wait_for_timeout(60)
            look(f"{W}lesson 1 step {i + 1}"); shot(f"1-{i + 1:02}")
            if s["type"] == "code":
                pg.evaluate("s=>document.querySelector('.pc-step.is-current [data-pc-task]').xlSheet.set(s)", "\n".join(s["solution"])); hit(btn("Submit", st()))
                ok(W + "lesson 1 task", st().locator(".pc-result.is-pass").count() == 1, st().inner_text())
        ok(W + "lesson 1 has no exam bar", pg.locator(".ex-bar").count() == 0)
        for at, WRONG, areas in EXAMS:
            eid = L[at]["id"]; W = f"{w} {theme} {eid[-1]} "
            # ---- The exam: start
            E = L[at]["steps"]; pg.goto(B + L[at]["id"] + ".html"); pg.wait_for_timeout(400)
            ok(W + "Continue is hidden before the start", not pg.locator(".pc-continue").is_visible()); ok(W + "no bar yet", not pg.locator(".ex-bar").is_visible())
            look(W + "start"); ok(W + "no files before the exam", not pg.locator(".ex-files").is_visible()); shot(f"{at + 1}-00-start")
            hit(btn("Start the exam")); ok(W + "task 1 opens", st().locator("h2").inner_text() == E[1]["title"], st().locator("h2").inner_text())
            ok(W + "timer runs", re.match(r"Time left: (50:00|49:5\d)", pg.locator(".ex-time").inner_text()), pg.locator(".ex-time").inner_text())
            ok(W + "no cheat sheet in the exam", not pg.locator(".pc-cheat-fab").is_visible()); ok(W + "no result before Finish", "Finish the exam" not in pg.locator(".pc-lesson").inner_text())
            for k in range(1, 21):
                s = E[k]; name = f"{W}exam task {k}"
                ok(name + " title", st().locator("h2").inner_text() == s["title"], st().locator("h2").inner_text())
                ok(name + " shows no checks and no help", not st().locator(".pc-checks").is_visible() and not st().locator(".pc-ladder").is_visible())
                look(name); shot(f"{at + 1}-{k:02}")
                hit(btn("Submit", st())); said = st().locator(".pc-result").inner_text()
                ok(name + " Submit says nothing about the answer", said.startswith("Submitted.") and not st().locator(".is-pass, .is-fail").count(), said)
                if k not in WRONG:
                    pg.evaluate("s=>document.querySelector('.pc-step.is-current [data-pc-task]').xlSheet.set(s)", "\n".join(s["solution"])); pg.wait_for_timeout(80)
                    look(name + " solved"); shot(f"{at + 1}-{k:02}-solved")
                if k == 7: hit(btn("Mark for review")); ok(W + "flag is on", pg.locator(".ex-tools [aria-pressed=true]").count() == 1)
                hit(pg.locator(".pc-continue"))
            # ---- Summary, reload in the middle of the exam
            ok(W + "summary", "You submitted 20 of 20 tasks. 1 task is marked for review." in st().inner_text(), st().inner_text()[:300]); look(W + "summary"); ok(W + "no model answer in the exam", not pg.locator(".ex-files").is_visible()); shot(f"{at + 1}-21-summary")
            ok(W + "Finish lesson is hidden", not pg.locator(".pc-continue").is_visible())
            pg.reload(); pg.wait_for_timeout(500); ok(W + "the summary is back after a reload", "You submitted 20 of 20" in st().inner_text())
            hit(pg.locator(".ex-link").nth(6)); ok(W + "a link opens task 7", st().locator("h2").inner_text() == E[7]["title"])
            hit(pg.locator(".ex-list summary")); ok(W + "the list has 20 tasks", pg.locator(".ex-jump:visible").count() == 20); look(W + "list open"); shot(f"{at + 1}-22-list")
            ok(W + "19 px or more: buttons are 44 px high", pg.locator(".ex-jump").first.bounding_box()["height"] >= 44)
            t0 = saved()["used"]; hit(btn("Turn timer off")); ok(W + "timer off", not pg.locator(".ex-time").is_visible()); hit(btn("Turn timer on"))
            # time is up: nothing is locked
            code = json.loads(pg.evaluate(f"localStorage.getItem('{KEY}')")); x = json.loads(code["code"]["exam|" + eid]); x["used"] = 50 * 60000 - 1500; code["code"]["exam|" + eid] = json.dumps(x)
            pg.goto(B + "index.html"); pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(code)]); pg.goto(B + L[at]["id"] + ".html"); pg.wait_for_timeout(3000)
            ok(W + "time is up", "Time is up" in pg.locator(".ex-bar").inner_text() and btn("Submit", st()).is_enabled(), pg.locator(".ex-bar").inner_text()[:200]); look(W + "time is up")
            hit(pg.locator(".ex-list summary")); hit(btn("Go to the summary")); hit(btn("Finish the exam")); pg.wait_for_timeout(200)
            # ---- Result
            t = st().inner_text(); marks = saved()["marks"]
            ok(W + "Finish lesson is there now", pg.locator(".pc-continue").is_visible()); ok(W + "16 of 20", "16 of 20" in t and "reached our goal" in t, t[:400]); ok(W + "the right tasks are wrong", {int(k) for k, v in marks.items() if not v} == WRONG, marks)
            ok(W + "areas", re.sub(r"\s+", " ", " ".join(pg.locator(".ex-areas li").all_inner_texts())) == areas, pg.locator(".ex-areas").inner_text())
            links = [a.get_attribute("href") for a in st().locator("a.ex-note").all()]; ok(W + "4 study links work", len(links) == 4 and all(ctx.request.get(B + h).ok for h in links), links)
            look(W + "result"); ok(W + "3 files after the exam", st().locator(".ex-files a").count() == 3 and all(ctx.request.get(B + a.get_attribute("href")).ok for a in st().locator(".ex-files a").all())); shot(f"{at + 1}-23-result")
            pg.reload(); pg.wait_for_timeout(400); ok(W + "result after a reload", "16 of 20" in st().inner_text())
            hit(pg.locator(".ex-link").nth(2)); ok(W + "task 3 is a practice task now", st().locator(".pc-checks").is_visible() and not pg.locator(".ex-bar").is_visible()); shot(f"{at + 1}-24-after")
            hit(btn("Submit", st())); ok(W + "now Submit says what is wrong", st().locator(".pc-result.is-fail").count() == 1 and st().locator(".pc-ladder").is_visible())
            pg.evaluate("s=>document.querySelector('.pc-step.is-current [data-pc-task]').xlSheet.set(s)", "\n".join(E[3]["solution"])); hit(btn("Submit", st())); ok(W + "and what is right", st().locator(".pc-result.is-pass").count() == 1)
            pg.reload(); pg.wait_for_timeout(400); ok(W + "the exam marks do not change", "16 of 20" in st().inner_text())
            hit(btn("Start this exam again")); hit(btn("Yes, delete my answers")); pg.wait_for_timeout(700)
            ok(W + "a new exam", btn("Start the exam").is_visible() and not json.loads(pg.evaluate(f"localStorage.getItem('{KEY}')"))["code"].get("exam|" + eid) and not [k for k in json.loads(pg.evaluate(f"localStorage.getItem('{KEY}')"))["code"] if k.startswith(eid)])
            pg.locator(".ex-check input").uncheck(); hit(btn("Start the exam")); ok(W + "without the timer", not pg.locator(".ex-time").is_visible())
        # ---- Final quiz, certificate and notes
        W = f"{w} {theme} "; F = L[3]; pg.goto(B + F["id"] + ".html"); pg.wait_for_timeout(400)
        for i, s in enumerate(F["steps"]):
            ok(f"{W}lesson 4 step {i + 1} opens", pg.locator(".pc-step").nth(i).evaluate("s=>s.classList.contains('is-current')")); look(f"{W}lesson 4 step {i + 1}"); shot(f"4-{i + 1:02}")
            if s["type"] == "quiz":
                hit(st().locator("label, button").filter(has_text=re.compile("^" + r"\s*(?:[A-D]\W*)?" + re.escape(s["options"][0]) + r"\s*$")).first)
                if btn("Check", st()).count(): hit(btn("Check", st()))
                ok(f"{W}quiz {i} right", st().locator(".is-right, .is-correct, .is-pass").count() >= 1, st().inner_text())
            if s["type"] == "fill":
                for t in re.findall(r"\[\[(.+?)\]\]", " ".join(s["code"])): hit(st().get_by_role("button", name=t, exact=True).first)
                hit(btn("Check", st())); ok(W + "matching task", "Fill Series makes steps" in st().inner_text(), st().inner_text())
            if i < len(F["steps"]) - 1: hit(pg.locator(".pc-continue"))
        hit(pg.locator(".pc-continue")); pg.wait_for_timeout(200); box = pg.locator("[data-lc-cert-box]")
        pg.locator("#lc-cert-input").fill("Alexandra Konstantinopoulou"); ok(W + "certificate", box.is_visible() and "Alexandra" in pg.locator("[data-lc-cert-name]").inner_text() and "Not a Microsoft certificate." in box.inner_text(), box.inner_text())
        look(W + "certificate"); shot("5-certificate"); ok(W + "next course", pg.locator(".pc-next").get_attribute("href").startswith("../sql-course/"))
        links = [a.get_attribute("href") for a in pg.locator(".pc-step a").all()]; ok(W + "What next links", links and all(ctx.request.get(B + h).ok for h in links), links)
        pg.goto(B + "section-10-notes.html"); pg.wait_for_timeout(400); ok(W + "notes", pg.locator(".pc-notes h1").count() == 1 and wide() <= 1, wide())
        cut = pg.evaluate(CUT.replace(".pc-step.is-current ", "")); ok(W + "notes cut text", not cut, cut)
        if SHOTS and w in (390, 1280): pg.locator(".pc-notes").screenshot(path=f"{SHOTS}/6-notes-{w}-{theme}.png")
        ok(W + "notes files", len(set(a.get_attribute("href") for a in pg.locator(".xl-files a").all())) == 6)
        pg.goto(B + "index.html"); pg.wait_for_timeout(300); ok(W + "start page width", wide() <= 1, wide()); ok(W + "section 10 has 4 lessons", pg.locator("#section-10 .pc-lesson-link").count() == 4)
        ok(W + "script errors", not errs, errs[:3]); ctx.close()
    b.close()
print(n, "checks,", bad, "failed")
sys.exit(1 if bad else 0)
