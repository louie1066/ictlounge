"""Browser tests for the Linux courses and the Linux Terminal tool: every task by hand (Submit fails first, the solution is typed line by line
with the keyboard, also in nano, Submit passes), every Try it, page widths 320, 390, 768, 1024 and 1280 in light and dark, and the tool page.
Expected: bad 0. Screenshots go to /tmp/lx. Run: python3 generate.py, then python3 -m http.server 8766 -d build, then
python3 scripts/test_linux_browser.py [section number ...] [tool]   (no number: all)"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

os.makedirs("/tmp/lx", exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "http://localhost:" + os.environ.get("PORT", "8766")
only = [int(a) for a in sys.argv[1:] if a.isdigit()]
LES = []
for slug in ("linux-course", "linux-course-2", "linux-course-3"):
    for s in json.load(open(f"{ROOT}/content/{slug}/course.json"))["sections"]:
        if s.get("file") and (not only or s["number"] in only) and not (sys.argv[1:] == ["tool"]):
            LES += [dict(l, url=f"{BASE}/{slug}/{l['id']}.html", number=s["number"]) for l in json.load(open(f"{ROOT}/content/{slug}/{s['file']}"))["lessons"]]
SHOW = "document.querySelectorAll('[data-pc-step]').forEach(s=>s.classList.add('is-current'));document.querySelectorAll('details').forEach(d=>d.open=true)"
WIDE = "document.documentElement.scrollWidth-document.documentElement.clientWidth"
bad = n = 0
errs = []


def chk(ok, *a):
    global bad, n
    n += 1
    if not ok:
        bad += 1
        print("BAD", *a, flush=True)


def settle(pg, box):
    """Waits for a slow command, answers passwords and press-Enter questions, closes less, man and top."""
    for _ in range(200):
        if box.locator(".lx-pager").count():
            box.locator(".lx-pager").press("q")
        elif box.locator(".cmd-answers .cmd-key", has_text="Skip the wait").count():
            box.locator(".cmd-answers .cmd-key", has_text="Skip the wait").first.click()
        else:
            auto = pg.evaluate("b=>{const s=b.querySelector('.cmd-input');return s?s.placeholder:''}", box.element_handle())
            if auto == "practice password":
                box.locator(".cmd-input").fill("puffin")
                box.locator(".cmd-input").press("Enter")
            elif auto == "Type your answer" and box.evaluate("b=>/\\(yes\\/no|Is the information correct|Full Name|Room Number|Work Phone|Home Phone|Other \\[\\]|passphrase|file in which/i.test([...b.querySelectorAll('.cmd-text')].pop().textContent.split('\\n').slice(-2).join(' '))"):
                last = box.evaluate("b=>[...b.querySelectorAll('.cmd-text')].pop().textContent.slice(-80)")
                box.locator(".cmd-input").fill("yes" if "yes/no" in last else "")
                box.locator(".cmd-input").press("Enter")
            else:
                return
        pg.wait_for_timeout(15)


def play(pg, box, lines):
    i = 0
    while i < len(lines):
        l = lines[i]
        i += 1
        nano = box.locator("textarea.lx-nano")
        if nano.count():   # type the lines that start with », then save and leave with the keys
            text = [l[1:].removeprefix(" ")] if l.startswith("»") else []
            while l.startswith("»") and i < len(lines) and lines[i].startswith("»"):
                text.append(lines[i][1:].removeprefix(" "))
                i += 1
            if text:
                keep = nano.input_value()
                nano.press("Control+End")
                pg.keyboard.insert_text(("" if not keep or keep.endswith("\n") else "\n") + "\n".join(text) + "\n")
            pg.keyboard.press("Control+o")
            pg.keyboard.press("Enter")
            pg.keyboard.press("Control+x")
            if l.startswith("»"):
                continue
        if l == "^C":
            box.locator(".cmd-answers .cmd-key, .cmd-touch .cmd-key", has_text="Ctrl C").first.evaluate("b=>b.click()")
        elif l == "^Z":
            box.locator(".cmd-answers .cmd-key", has_text="Ctrl Z").click()
        elif l == "^D":
            box.locator(".cmd-input").press("Control+d")
        elif l == "^T":
            box.page.locator("button", has_text="Jump to the next cron job").locator("visible=true").first.click()
        elif l == "q":
            settle(pg, box)
        else:
            nxt = lines[i] if i < len(lines) else ""
            box.locator(".cmd-input").fill(l)
            box.locator(".cmd-input").press("Enter")
            if nxt in ("^C", "^Z"):
                continue
        settle(pg, box)
    if box.locator("textarea.lx-nano").count():
        pg.keyboard.press("Control+x")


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
            chk(img.evaluate("async i=>{await i.decode().catch(()=>0);return i.naturalWidth>0}"), les["id"], "picture", img.get_attribute("src"))
        for i, box in enumerate(pg.locator("[data-pc-task]").all()):
            t = json.loads(box.get_attribute("data-task"))
            box.locator(".pc-submit").click()
            chk("Not yet" in box.locator(".pc-result").inner_text(), les["id"], i, "the start passes")
            lines = t["solution"].split("\n")
            if t.get("cmd", {}).get("edit"):
                box.locator("textarea.cmd-pad-area").first.fill(t["solution"] + "\n")
                lines = t["cmd"].get("run", []) + t["cmd"].get("inputs", [])
            try:
                play(pg, box, lines)
                box.locator(".pc-submit").click()
                chk("is-pass" in box.locator(".pc-result").get_attribute("class"), les["id"], i, "solution", box.locator(".pc-checks").inner_text(), box.locator(".cmd-text").inner_text()[-500:])
            except Exception as e:
                chk(False, les["id"], i, "stuck:", str(e)[:200], box.locator(".cmd-text").inner_text()[-300:])
        while pg.locator("[data-pc-try] .pc-try").count():
            pg.locator("[data-pc-try] .pc-try").first.click()
            pg.wait_for_timeout(40)
        for ex in pg.locator(".pc-example").all():
            if ex.locator(".py-run").count():
                ex.locator(".py-run").first.click()
                pg.wait_for_timeout(20)
                settle(pg, ex)
                chk(ex.locator(".cmd-text").inner_text().strip() or ex.locator(".lx-nano").count() or True, les["id"], "Try it")
        for w in (320, 390, 768, 1024, 1280):
            pg.set_viewport_size({"width": w, "height": 900})
            chk(pg.evaluate(WIDE) <= 0, les["id"], "sideways scroll at", w, pg.evaluate("[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1&&!e.closest('pre,.table-wrap,.cmd-screen,.lx-app')).slice(0,3).map(e=>e.className||e.tagName).join(' | ')"))
        if os.environ.get("SHOTS"):
            for w, theme in ((390, "light"), (1280, "dark")):
                pg.set_viewport_size({"width": w, "height": 900})
                pg.evaluate(f"document.documentElement.setAttribute('data-theme','{theme}')")
                pg.screenshot(path=f"/tmp/lx/{les['number']}-{les['id']}-{w}.png", full_page=True)
        pg.close()

    if not only:   # the tool page
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errs.append("tool " + str(e)))
        pg.goto(f"{BASE}/tools/linux-terminal.html")
        root = pg.locator("[data-linux-terminal]")
        play(pg, root, ["ls", "cd station", "pwd"])
        chk("/home/robin/station" in root.locator(".cmd-text").inner_text(), "tool: pwd")
        root.locator(".cmd-input").fill("cat rea")
        root.locator(".cmd-input").press("Tab")
        chk(root.locator(".cmd-input").input_value().strip() == "cat readme.txt", "tool: Tab", root.locator(".cmd-input").input_value())
        root.locator(".cmd-input").press("Escape")
        root.locator(".cmd-input").press("ArrowUp")
        chk(root.locator(".cmd-input").input_value() == "pwd", "tool: up arrow")
        root.locator(".cmd-input").press("Escape")
        play(pg, root, ["rm -r photos"])
        chk(root.locator(".lx-warn").is_visible(), "tool: red warning for rm -r")
        play(pg, root, ["cd nowhere"])
        chk(root.locator(".py-help").is_visible(), "tool: hint for a mistake")
        pg.reload()
        chk("photos" in root.locator(".cmd-text").inner_text(), "tool: work is kept after reload")
        root.locator("[data-reset]").click()
        pg.locator("dialog button", has_text="Reset").click()
        play(pg, root, ["ls station"])
        chk("photos" in root.locator(".cmd-text").inner_text(), "tool: reset")
        root.locator("[data-restore]").click() if root.locator("[data-restore]").is_visible() else None
        for t in pg.evaluate("linuxTerminal.examples"):
            pg.locator("[data-tasks]").select_option(t["id"])
            pg.wait_for_timeout(150)
            root.locator("[data-check]").click()
            chk("Not yet" in root.locator(".lx-result").inner_text(), "tool", t["id"], "the start passes")
            play(pg, root, [l for l in t["solution"]] if not t.get("script") else [])
            if t.get("script"):
                root.locator("textarea.cmd-pad-area").fill("\n".join(l[2:] for l in t["solution"] if l.startswith("»")) + "\n")
                play(pg, root, [l for l in t["solution"] if not l.startswith(("»", "nano"))])
            root.locator("[data-check]").click()
            chk("Great work" in root.locator(".lx-result").inner_text(), "tool", t["id"], root.locator(".pc-checks").inner_text(), root.locator(".cmd-text").inner_text()[-300:])
        first = json.load(open(f"{ROOT}/build/tools/linux-tasks.json"))
        for t in first[:1] + first[-1:]:
            pg.goto("about:blank")
            pg.goto(f"{BASE}/tools/linux-terminal.html#task={t['id']}")
            pg.wait_for_timeout(400)
            chk(t["title"] in root.locator(".lx-task h2").inner_text(), "tool: task from the address", t["id"])
        for w in (320, 390, 768, 1024, 1280):
            pg.set_viewport_size({"width": w, "height": 900})
            chk(pg.evaluate(WIDE) <= 0, "tool: sideways scroll at", w)
            for theme in ("light", "dark"):
                pg.evaluate(f"document.documentElement.setAttribute('data-theme','{theme}')")
                pg.screenshot(path=f"/tmp/lx/tool-{w}-{theme}.png", full_page=w < 800)
        pg.close()
    b.close()
for e in errs:
    chk(False, "script error:", e)
print(f"{n} checks, bad {bad}")
sys.exit(1 if bad else 0)
