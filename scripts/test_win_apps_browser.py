#!/usr/bin/env python3
"""Browser test of the other practice apps (js/win-apps.js, css/win-apps.css): every app action done on screen.
Serves the repo on port 8774 with its own small test page. Run: python3 scripts/test_win_apps_browser.py [--shots DIR]"""
import functools, http.server, json, os, socketserver, sys, threading, urllib.parse
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8774
SHOTS = sys.argv[sys.argv.index("--shots") + 1] if "--shots" in sys.argv else None
PAGE = r"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>apps test</title>
<link rel="stylesheet" href="/css/styles.css"><link rel="stylesheet" href="/css/win-course.css"><link rel="stylesheet" href="/css/win-files.css">
<link rel="stylesheet" href="/css/win-settings.css"><link rel="stylesheet" href="/css/win-apps.css">
<style>body{margin:0;padding:4px}.lesson{width:100%;max-width:900px;margin:0 auto}</style></head><body>
<div class="lesson"><div id="mount"></div></div>
<script src="/js/win-run.js"></script><script src="/js/win-icons.js"></script><script src="/js/win-course.js"></script>
<script src="/js/win-files.js"></script><script src="/js/win-settings.js"></script><script src="/js/win-apps.js"></script>
<script>
var q = new URLSearchParams(location.search), saved = {code: {}};
var kit = { el: function (t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; },
  progress: saved, saveProgress: function () {}, reveal: function () {}, revealFinish: function () {}, resultThenContinue: function () {}, closeKeyboard: function () { return false; },
  waitForSettle: function (f) { f(); }, keyboardOpen: function () { return false; } };
window.ed = WinCourse.editor(document.getElementById("mount"), { win: JSON.parse(q.get("win") || "{}") }, kit);
</script></body></html>
"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.startswith("/apps-test.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


fails, count, errors = [], 0, []


def check(ok, name):
    global count
    count += 1
    if not ok:
        fails.append(name)
        print("FAIL", name)


def url(win):
    return "http://127.0.0.1:%d/apps-test.html?%s" % (PORT, urllib.parse.urlencode({"win": json.dumps(win)}))


class P:
    def __init__(self, browser, width, touch=False, theme="light"):
        self.ctx = browser.new_context(viewport={"width": width, "height": 800}, has_touch=touch, is_mobile=touch and width < 700)
        self.page = self.ctx.new_page()
        self.page.set_default_timeout(6000)
        self.page.on("pageerror", lambda e: errors.append(str(e)))
        self.page.on("console", lambda m: m.type == "error" and "404" not in m.text and errors.append(m.text))
        self.touch, self.width, self.theme = touch, width, theme

    def open(self, app=None, **win):
        w = dict(win)
        if app:
            w["open"] = [app]
        w.setdefault("set", {})["theme"] = self.theme
        self.page.goto(url(w))

    def S(self, expr):
        return self.page.evaluate("(function(){var s=ed.ui.pc.s; return %s;})()" % expr)

    def do(self, selector, text=None):
        loc = self.page.locator(selector, has_text=text) if text else self.page.locator(selector)
        loc.first.tap() if self.touch else loc.first.click()

    def key(self, k, app=None):
        self.do(".win-window%s [data-key='%s']" % ("[data-app='%s']" % app if app else "", k))

    def dlg(self, label):
        self.do(".win-dialog button", label)

    def wait(self, ms):
        self.page.wait_for_timeout(ms)

    def shot(self, name):
        if SHOTS:
            self.wait(200)
            self.page.locator(".win-desk").screenshot(path=os.path.join(SHOTS, "%s-%d-%s.png" % (name, self.width, self.theme)), animations="disabled")

    def fits(self, name):
        wide = self.page.evaluate("""[document.documentElement.scrollWidth - document.documentElement.clientWidth].concat(
            Array.from(document.querySelectorAll('.wa-app, .win-dialog')).map(e => e.scrollWidth - e.clientWidth))""")
        check(all(v <= 1 for v in wide), "no sideways scroll: %s at %d %s" % (name, self.width, wide))


def actions(p):
    """Every state-changing app action, by the screen."""
    pg, tag = p.page, " @%d" % p.width

    def ok(cond, name):
        check(cond, name + tag)

    # Store
    p.open("store")
    p.shot("store")
    p.key("app-poster-maker")
    p.key("install-poster-maker")
    p.wait(1500)
    ok(p.S("s.apps['poster-maker'].on"), "store install")
    p.shot("store-app")
    p.key("open-poster-maker")
    ok(p.S("s.wins.some(w=>w.app==='poster-maker')"), "store open")
    p.shot("poster")
    p.fits("poster")
    p.open("store")
    pg.fill(".wa-search", "quiz")
    ok(pg.locator(".wa-card").count() == 1, "store search")
    p.key("dl")
    p.key("check")
    p.wait(1100)
    p.key("up-photos")
    ok(not p.S("s.apps.photos.update"), "update one")
    p.key("all")
    ok(not p.S("s.apps.notepad.update"), "update all")
    p.open("store", set={"wifi": False})
    ok(pg.locator(".wa-alert").count() == 1, "store offline message")
    p.fits("store")

    # Browser
    p.open("browser")
    p.shot("browser")
    p.fits("browser")
    p.key("m-free-codecs.example")
    p.shot("codec")
    p.fits("codec")
    p.key("get1")
    ok("at risk" in pg.inner_text(".win-dialog"), "smartscreen dialog")
    p.shot("smartscreen")
    p.dlg("Don't run")
    ok(not p.S("s.apps['free-codec-pack'].on"), "not installed")
    p.key("m-pc-alert.example")
    ok("01632 960123" in pg.inner_text(".wa-web"), "scare page")
    p.shot("scare")
    p.key("closepage")
    ok(p.S("s.wins.length") == 0, "close scare page")
    p.open("browser")
    pg.fill(".wa-addr input", "nothing.example")
    pg.press(".wa-addr input", "Enter")
    ok("only a few pages" in pg.inner_text(".wa-web"), "not found")
    ok(p.S("s.wins[0].data.page") == "nothing.example", "address in state")
    p.open("browser", set={"wifi": False})
    ok("No internet" in pg.inner_text(".wa-web"), "offline page")
    p.open("browser", set={"smartscreen": False})
    p.key("m-free-codecs.example")
    p.key("get2")
    ok(p.S("s.apps['free-codec-pack'].on && s.sec.threats.length===1"), "web install with SmartScreen off")
    p.open("free-codec-pack", state={"apps": {"free-codec-pack": {"on": True}}})
    p.shot("adverts")
    p.fits("adverts")
    p.key("remove")
    ok(not p.S("s.apps['free-codec-pack'].on"), "uninstall from adverts")

    # Mail
    p.open("mail")
    p.shot("mail")
    p.key("m-m4")
    ok("m00nlight-pay" in pg.inner_text(".wa-from"), "sender address shown")
    link = pg.locator("[data-key=link]")
    real = pg.locator(".wa-real")
    if p.touch:
        link.tap()
        ok(real.is_visible() and not p.S("s.wins.some(w=>w.app==='browser')"), "first tap shows address only")
        p.shot("mail-scam")
        link.tap()
    else:
        link.hover()
        ok(real.is_visible(), "hover shows address")
        p.shot("mail-scam")
        link.click()
    ok(p.S("s.wins.some(w=>w.app==='browser'&&w.data.blocked)"), "link opens blocked page")
    ok("reported as unsafe" in pg.inner_text(".win-window[data-app=browser]"), "red warning")
    p.shot("blocked")
    p.key("goback", "browser")
    ok("Film times" in pg.inner_text(".win-window[data-app=browser]"), "go back")
    p.open("mail")
    p.key("m-m4")
    p.key("rep")
    ok(p.S("s.mail[3].state") == "reported", "report phishing")
    p.key("m-m2")
    p.key("del")
    ok(p.S("s.mail[1].state") == "deleted", "delete mail")
    p.fits("mail")

    # Task Manager
    p.open("taskmgr", state={"run": [{"name": "System", "app": None, "cpu": 1, "mem": 900, "stuck": False}, {"name": "Paint", "app": None, "cpu": 55, "mem": 700, "stuck": True}]})
    ok("Not responding" in pg.inner_text(".wa-procs"), "stuck shown")
    p.key("h-cpu")
    ok(pg.locator(".wa-proc-name").first.inner_text().startswith("Paint"), "sort by CPU")
    p.shot("tasks")
    p.fits("tasks")
    p.key("p-Paint")
    p.key("end")
    ok(not p.S("s.run.some(r=>r.name==='Paint')"), "end task")
    p.key("startup")
    p.key("st-mail")
    ok(not p.S("s.apps.mail.startup"), "startup off")
    p.key("performance")
    ok(pg.locator(".wa-graph polyline").count() == 2, "graphs")
    p.shot("perf")

    # Security
    p.open("security", set={"realtime": False, "firewall": False, "smartscreen": False}, state={"sec": {"threats": [{"name": "Test threat", "file": "Downloads/setup-old.exe"}]}})
    p.shot("security")
    p.fits("security")
    for k in ["firewall", "smartscreen", "realtime"]:
        p.key("on-" + k)
        ok(p.S("s.set.%s" % k), "turn on " + k)
    p.key("s-virus")
    p.key("rm-Test threat")
    ok(p.S("s.sec.threats.length===0&&s.sec.quarantined.length===1"), "remove threat")
    p.key("quick")
    p.wait(1500)
    ok(p.S("s.sec.scans.includes('quick')"), "quick scan")
    p.key("options")
    p.shot("virus")
    p.fits("virus")
    p.key("scannow")
    p.wait(2300)
    ok(p.S("s.sec.scans.includes('full')"), "full scan")
    p.key("realtime")
    ok(not p.S("s.set.realtime"), "realtime switch")
    p.key("k-offline")
    p.key("scannow")
    p.dlg("Scan")
    ok(p.S("s.sec.scans.includes('offline') && s.power==='lock'"), "offline scan restarts")

    # Backup
    p.open("backup")
    p.key("f-Music")
    p.shot("backup")
    p.fits("backup")
    p.key("run")
    p.wait(1700)
    ok(p.S("s.backup.done && s.backup.folders.includes('Music')"), "back up")
    ed = "ed.ui.act('delete',{paths:['Documents/Rota.txt']})"
    pg.evaluate(ed)
    p.key("restore")
    p.key("r-Documents/Rota.txt")
    ok(p.S("!!s.fs['Documents/Rota.txt']"), "restore file")
    p.open("backup", state={"dev": {"usb": True}})
    p.key("drive")
    ok(p.S("s.backup.drive"), "drive backup")

    # Calculator
    p.open("calc")
    for k in ["1", "2", "×", "3", "="]:
        p.key("k" + k)
    ok(pg.inner_text(".wa-calc-out") == "36", "calc buttons")
    pg.locator(".wa-calc").focus()
    pg.keyboard.type("10/4")
    pg.keyboard.press("Enter")
    ok(pg.inner_text(".wa-calc-out") == "2.5", "calc keyboard")
    pg.keyboard.type("5/0=")
    ok("zero" in pg.inner_text(".wa-calc-out"), "divide by zero")
    pg.keyboard.type("7+8=")
    p.key("copy")
    ok(p.S("s.clip.now.text") == "15", "calc copy")
    p.shot("calc")
    p.fits("calc")

    # Player
    p.open("player", set={"captions": True})
    p.key("t-Videos/Moonlight intro.mp4")
    p.key("play")
    p.wait(1200)
    ok(pg.locator("[data-caption]:not([data-caption=''])").count() == 1, "caption words")
    ok(pg.locator(".wa-bar--play span").evaluate("e=>parseFloat(e.style.width)") > 0, "bar moves")
    p.shot("player")
    p.fits("player")
    p.key("play")
    ok(pg.locator(".wa-stage").get_attribute("data-caption") == "", "pause clears words")

    # Paint and small apps
    on = {"apps": {a: {"on": True} for a in ["paint", "seat-planner", "film-quiz", "poster-maker"]}}
    p.open("paint", state=on)
    box = pg.locator(".wa-canvas").bounding_box()
    px = "document.querySelector('.wa-canvas').getContext('2d').getImageData(0,0,480,300).data.reduce((a,v)=>a+v,0)"
    before = pg.evaluate(px)
    p.key("c1")
    if p.touch:
        pg.touchscreen.tap(box["x"] + 60, box["y"] + 40)
    else:
        pg.mouse.move(box["x"] + 20, box["y"] + 20)
        pg.mouse.down()
        pg.mouse.move(box["x"] + 120, box["y"] + 80, steps=5)
        pg.mouse.up()
    drawn = pg.evaluate(px)
    ok(drawn != before, "paint draws")
    p.key("sHeart")
    ok(pg.evaluate(px) != drawn, "paint stamp")
    p.shot("paint")
    p.fits("paint")
    p.open("seat-planner", state=on)
    p.key("seat3")
    ok("1 booked" in pg.inner_text(".wa-seat-planner"), "seats")
    p.shot("seats")
    p.fits("seats")
    p.open("film-quiz", state=on)
    for a in ["a0", "a1", "a1"]:
        p.key(a)
        p.key("next")
    ok("3 out of 3" in pg.inner_text(".wa-film-quiz"), "quiz")
    p.fits("quiz")

    # Snip
    p.open("notepad")
    p.page.locator(".win-keys-toggle").click()
    p.do(".win-key", "Win+Shift+S")
    p.wait(250)
    ok(pg.locator(".wa-over").count() == 1, "Win+Shift+S starts capture")
    p.shot("snip-over")
    p.do(".wa-over [data-key=this]")
    ok(p.S("s.shots&&s.shots.mode==='window'"), "this window")
    ok(pg.locator(".wa-over").count() == 0 and pg.locator(".wa-shot svg").count() == 1, "picture shown")
    p.shot("snip")
    p.fits("snip")
    p.key("pen", "snip")
    ok(p.S("s.shots.marked"), "pen mark")
    p.key("save", "snip")
    ok(p.S("s.shots.saved&&s.shots.saved.startsWith('Pictures/')"), "save")
    p.key("saveas", "snip")
    pg.fill(".win-dialog input[type=text]", "My snip")
    p.dlg("Save")
    ok(p.S("!!s.fs['Pictures/My snip.png']"), "save as")
    p.key("copy", "snip")
    ok(p.S("!!s.clip.now.image"), "copy")
    p.key("new", "snip")
    pg.wait_for_selector(".wa-over")
    p.do(".wa-over [data-key=whole]")
    ok(p.S("s.shots.mode") == "full", "whole screen")
    for mode in ["rect", "free"]:
        p.key("new", "snip")
        p.do(".wa-over [data-key=%s]" % mode)
        d = pg.locator(".win-desk").bounding_box()
        # a drag, with the pointer (mouse events stand for a finger too)
        pg.mouse.move(d["x"] + 40, d["y"] + 200)
        pg.mouse.down()
        pg.mouse.move(d["x"] + 200, d["y"] + 250, steps=5)
        pg.mouse.move(d["x"] + 120, d["y"] + 360, steps=5)
        pg.mouse.up()
        ok(p.S("s.shots.mode") == mode, "drag " + mode)
    p.shot("snip-free")
    p.key("new", "snip")
    p.do(".wa-over [data-key=window]")
    p.do(".wa-over-win")
    ok(p.S("s.shots.mode") == "window", "window mode")
    p.key("new", "snip")
    pg.wait_for_selector(".wa-over")
    pg.wait_for_timeout(80)
    pg.keyboard.press("Escape")
    ok(pg.locator(".wa-over").count() == 0, "Escape cancels")

    # Print dialog and queue
    p.open("notepad", state={})
    pg.evaluate("WinCourse.printDialog(ed.ui, 'Documents/Rota.txt')")
    ok("Rota for this week" in pg.inner_text(".wa-paper"), "preview")
    p.shot("print")
    p.fits("print")
    pg.fill(".wa-print input[type=number]", "2")
    pg.select_option(".wa-print select >> nth=2", "landscape")
    p.dlg("Print")
    ok(p.S("s.prints.length===1&&s.prints[0].copies===2&&s.prints[0].orient==='landscape'"), "print")
    pg.evaluate("WinCourse.printQueue(ed.ui)")
    p.do(".wa-queue button", "Pause")
    ok(p.S("s.dev.queue[0].state") == "paused", "pause")
    p.do(".wa-queue button", "Resume")
    ok(p.S("s.dev.queue[0].state") == "printing", "resume")
    p.shot("queue")
    p.do(".wa-queue button", "Cancel")
    ok(p.S("s.dev.queue.length") == 0, "cancel job")


def keyboard(p):
    pg = p.page

    def press(sel):
        pg.locator(sel).first.focus()
        pg.keyboard.press("Enter")

    p.open("mail")
    press("[data-key=m-m1]")
    pg.wait_for_timeout(50)
    press("[data-key=del]")
    check(p.S("s.mail[0].state") == "deleted", "keyboard delete mail")
    check(pg.evaluate("!!document.activeElement.closest('.wa-app')"), "focus stays in mail")
    p.open("security", set={"firewall": False})
    press("[data-key=on-firewall]")
    check(p.S("s.set.firewall"), "keyboard turn on")
    check(pg.evaluate("!!document.activeElement.closest('.wa-app')"), "focus stays in security")
    p.open("mail")
    press("[data-key=m-m3]")
    pg.locator("[data-key=link]").focus()
    check(pg.locator(".wa-real").is_visible(), "focus shows address")
    pg.keyboard.press("Enter")
    check(p.S("s.wins.some(w=>w.app==='browser')"), "keyboard opens link")
    p.open("taskmgr")
    pg.locator("[data-key='p-OneDrive']").focus()
    pg.keyboard.press("Delete")
    check(not p.S("s.run.some(r=>r.name==='OneDrive')"), "Delete key ends task")


def main():
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
    server = Server(("127.0.0.1", PORT), functools.partial(Handler, directory=ROOT))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for width, touch, theme in [(1280, False, "light"), (768, False, "dark"), (390, True, "light"), (320, True, "dark")]:
            p = P(browser, width, touch, theme)
            try:
                actions(p)
                if width == 1280:
                    keyboard(p)
            except Exception as e:
                check(False, "%d stopped: %s" % (width, str(e)[:600]))
            p.ctx.close()
        browser.close()
    server.shutdown()
    for e in errors[:10]:
        print("ERROR", e)
    print("%d checks, %d failed, %d page errors" % (count, len(fails), len(errors)))
    sys.exit(1 if fails or errors else 0)


if __name__ == "__main__":
    main()
