#!/usr/bin/env python3
"""Browser test of the Windows 11 practice desktop shell (js/win-course.js, css/win-course.css).
Serves the repo on port 8771 with its own small test page (a fake lesson kit), then drives it by mouse, touch and keyboard.
Run: python3 scripts/test_win_shell_browser.py [--shots DIR]"""
import functools, http.server, json, os, socketserver, sys, threading, urllib.parse
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8771
SHOTS = sys.argv[sys.argv.index("--shots") + 1] if "--shots" in sys.argv else None
PAGE = r"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>shell test</title>
<link rel="stylesheet" href="/css/styles.css"><link rel="stylesheet" href="/css/win-course.css">
<style>body{margin:0;padding:8px}.lesson{width:100%;max-width:900px;margin:0 auto}</style></head><body>
<div class="lesson"><div data-pc-task="t1"><ul><li data-pc-check>Check one</li></ul><div id="mount"></div></div></div>
<script src="/js/win-run.js"></script><script src="/js/win-icons.js"></script><script src="/js/win-course.js"></script>
<script>
var q = new URLSearchParams(location.search);
if (q.get("page")) { document.documentElement.setAttribute("data-theme", q.get("page")); }
var saved = {code: {}};
var kit = { el: function (t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; },
  progress: saved, saveProgress: function () {}, reveal: function () {}, revealFinish: function () {}, resultThenContinue: function () {}, closeKeyboard: function () { return false; },
  waitForSettle: function (f) { f(); }, keyboardOpen: function () { return false; } };
var win = JSON.parse(q.get("win") || "{}");
var opts = q.get("try") ? { win: win } : { task: { win: win, checks: [{ type: "window", app: "notepad", snap: "left", fail: "Snap Notepad to the left." }] }, taskId: "t1", code: q.get("code") || "", onPass: function () { window.passed = true; } };
if (q.get("try")) document.getElementById("mount").parentNode.removeAttribute("data-pc-task");
window.ed = WinCourse.editor(document.getElementById("mount"), opts, kit);
window.saved = saved;
</script></body></html>
"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.startswith("/shell-test.html"):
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


fails, count = [], 0


def check(ok, name):
    global count
    count += 1
    if not ok:
        fails.append(name)
        print("FAIL", name)


def shot(page, name):
    if SHOTS:
        page.locator(".pc-editor--win").screenshot(path=os.path.join(SHOTS, name + ".png"), animations="disabled")


def url(win=None, **extra):
    q = {"win": json.dumps(win or {})}
    q.update(extra)
    return "http://127.0.0.1:%d/shell-test.html?%s" % (PORT, urllib.parse.urlencode(q))


def S(page, expr):
    return page.evaluate("(function(){var s=ed.ui.pc.s; return %s;})()" % expr)


def W(page, app):
    return page.evaluate("ed.ui.pc.s.wins.filter(w=>w.app==='%s').pop()||null" % app)


def overflow(page):
    return page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")


def key(page, label):
    if page.locator(".win-keyrow").is_hidden():
        page.click(".win-keys-toggle")
    page.locator(".win-key", has_text=label).first.click() if label != "Win" else page.locator(".win-key").first.click()


def menu_item(page, text):
    page.locator(".win-menu-item", has_text=text).first.click()


def mouse(browser):
    page = browser.new_page(viewport={"width": 1024, "height": 800})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "404" not in m.text and errors.append(m.text))
    page.on("response", lambda r: r.status >= 400 and not r.url.endswith("favicon.ico") and errors.append(r.url))

    # power screens
    page.goto(url({"power": "off"}))
    shot(page, "off")
    page.click(".win-power-btn")
    check(S(page, "s.power") == "lock", "power button")
    shot(page, "lock")
    page.click(".win-lock")
    check(S(page, "s.power") == "signin", "click leaves lock")
    page.fill(".win-pin", "1111")
    page.press(".win-pin", "Enter")
    check("not right" in page.inner_text(".win-signin-msg"), "wrong PIN message")
    shot(page, "signin")
    page.fill(".win-pin", "2580")
    check(S(page, "s.power") == "on", "right PIN signs in")
    page.click(".win-tb-start")
    page.click(".win-power-btn2")
    menu_item(page, "Sleep")
    check(S(page, "s.power") == "sleep", "sleep")
    page.click(".win-power-wake")
    check(S(page, "s.power") == "lock", "wake")
    page.keyboard.press("a")
    check(S(page, "s.power") == "signin", "key leaves lock")
    page.fill(".win-pin", "2580")
    page.click(".win-tb-start")
    page.click(".win-power-btn2")
    menu_item(page, "Restart")
    check(page.locator(".win-cover").is_visible(), "restart screen")
    page.wait_for_timeout(1600)
    check(page.locator(".win-cover").is_hidden() and S(page, "s.power") == "lock", "after restart")

    # icons
    page.goto(url())
    shot(page, "desk")
    icons = page.locator(".win-icon")
    check(icons.count() == 3, "three desktop icons")
    wel = page.locator(".win-icon[data-id='Desktop/Welcome.txt']")
    wel.click()
    check(wel.get_attribute("aria-selected") == "true", "select")
    wel.dblclick()
    check(W(page, "notepad") and W(page, "notepad")["data"]["path"] == "Desktop/Welcome.txt", "double-click opens")
    check("not on the practice PC" in page.inner_text(".win-window .win-body"), "unregistered app body")
    page.click(".win-cap-close")
    check(S(page, "s.wins.length") == 0, "close button")
    box = page.locator(".win-area").bounding_box()
    page.mouse.click(box["x"] + 500, box["y"] + 200, button="right")
    shot(page, "deskmenu")
    menu_item(page, "New")
    menu_item(page, "Folder")
    page.keyboard.type("Films")
    page.keyboard.press("Enter")
    check(S(page, "!!s.fs['Desktop/Films']"), "new folder and rename")
    page.mouse.click(box["x"] + 500, box["y"] + 200, button="right")
    menu_item(page, "View")
    menu_item(page, "Large icons")
    check(page.locator(".win-icons--large").count() == 1, "view large")
    page.locator(".win-icon[data-id='Desktop/Films']").click(button="right")
    menu_item(page, "Delete")
    check(S(page, "s.bin.length") == 1, "delete from icon menu")
    page.mouse.click(box["x"] + 500, box["y"] + 200, button="right")
    menu_item(page, "Personalize")
    check(W(page, "settings")["data"].get("page") == "personalisation", "personalize opens settings")
    page.click(".win-cap-close")

    # Start
    page.click(".win-tb-start")
    shot(page, "start")
    check(page.locator(".win-start").is_visible(), "start opens")
    for v in ["Grid", "List", "Category"]:
        page.locator(".win-views button", has_text=v).click()
        check(page.locator(".win-views button[aria-pressed=true]").inner_text() == v, "view " + v)
        if v == "List":
            shot(page, "start-list")
    page.locator(".win-grid [data-app=calc]").first.click(button="right")
    menu_item(page, "Pin to taskbar")
    check("calc" in S(page, "s.taskbar"), "pin to taskbar")
    check(page.locator(".win-start").is_visible(), "start stays after pin")
    page.locator(".win-grid [data-app=calc]").first.click(button="right")
    menu_item(page, "Unpin from Start")
    check("calc" not in S(page, "s.start"), "unpin from start")
    page.locator(".win-grid [data-app=photos]").first.click(button="right")
    menu_item(page, "Uninstall")
    page.locator(".win-dialog button", has_text="Uninstall").click()
    check(not S(page, "s.apps.photos.on"), "uninstall")
    page.fill(".win-start-search input", "note")
    shot(page, "start-search")
    page.press(".win-start-search input", "Enter")
    check(W(page, "notepad") is not None, "search opens app")
    check(S(page, "s.log.some(e=>e[0]==='search'&&e[1].where==='start')"), "search act")

    # windows
    head = page.locator(".win-window .win-title")
    a = page.locator(".win-area").bounding_box()
    b = head.bounding_box()
    page.mouse.move(b["x"] + 200, b["y"] + 15)
    page.mouse.down()
    page.mouse.move(b["x"] + 260, b["y"] + 75, steps=6)
    page.mouse.up()
    n = page.locator(".win-window").bounding_box()
    check(abs(n["x"] - b["x"] - 60) < 8, "drag moves")
    r = page.locator(".win-window").bounding_box()
    page.mouse.move(r["x"] + r["width"] - 2, r["y"] + r["height"] - 2)
    page.mouse.down()
    page.mouse.move(r["x"] + r["width"] - 62, r["y"] + r["height"] - 42, steps=5)
    page.mouse.up()
    r2 = page.locator(".win-window").bounding_box()
    check(r2["width"] < r["width"] - 30 and r2["height"] < r["height"] - 20, "corner resize")
    head.dblclick(position={"x": 120, "y": 15})
    check(W(page, "notepad")["state"] == "max", "double-click title maximises")
    head.dblclick(position={"x": 120, "y": 15})
    check(W(page, "notepad")["state"] == "normal", "double-click restores")
    b = head.bounding_box()
    page.mouse.move(b["x"] + 150, b["y"] + 15)
    page.mouse.down()
    page.mouse.move(a["x"] + 3, a["y"] + 250, steps=8)
    check(page.locator(".win-ghost").is_visible(), "snap preview")
    page.mouse.up()
    check(W(page, "notepad")["snap"] == "left", "drag to edge snaps")
    page.evaluate("ed.ui.act('open',{app:'calc'})")
    page.locator("[data-app=calc] .win-cap-max").hover()
    page.wait_for_selector(".win-snaps")
    shot(page, "snaplayouts")
    page.locator(".win-zone[data-to=right]").first.click()
    check(W(page, "calc")["snap"] == "right", "snap layouts popover")
    page.locator("[data-app=calc] .win-cap-max").click()
    check(W(page, "calc")["snap"] is None, "restore from snap")
    page.evaluate("ed.ui.act('open',{app:'mail'})")
    key(page, "Win+Z")
    page.locator(".win-zone[data-to=left]").first.click()
    check(page.locator(".win-assist").is_visible(), "snap assist shows")
    shot(page, "assist")
    page.locator(".win-assist-item").first.click()
    check(S(page, "s.wins.filter(w=>w.snap==='right').length") == 1, "snap assist fills other half")
    page.locator(".win-window.is-front .win-title-icon").click()
    shot(page, "titlemenu")
    menu_item(page, "Restore")
    page.locator(".win-window.is-front .win-title-icon").click()
    before = S(page, "s.wins[s.wins.length-1].x")
    menu_item(page, "Move")
    page.keyboard.press("ArrowRight")
    page.keyboard.press("ArrowRight")
    page.keyboard.press("Enter")
    check(S(page, "s.wins[s.wins.length-1].x") != before, "move by arrow keys")
    page.locator(".win-window.is-front .win-title-icon").click()
    bw = S(page, "s.wins[s.wins.length-1].w")
    menu_item(page, "Size")
    page.keyboard.press("ArrowLeft")
    page.keyboard.press("Enter")
    check(S(page, "s.wins[s.wins.length-1].w") < bw, "size by arrow keys")

    # taskbar
    calc = page.locator(".win-tb-app[data-app=calc]")
    page.evaluate("ed.ui.act('front',{app:'mail'})")
    calc.click()
    check(S(page, "s.wins[s.wins.length-1].app") == "calc", "taskbar brings to front")
    calc.click()
    check(W(page, "calc")["state"] == "min", "taskbar minimises")
    calc.click()
    check(W(page, "calc")["state"] != "min", "taskbar restores")
    calc.click(button="right")
    menu_item(page, "Close window")
    check(W(page, "calc") is None, "taskbar close window")
    page.click(".win-tb-quick")
    check(page.locator(".win-panel--quick").is_visible(), "quick panel")
    page.click(".win-tb-clock")
    check(page.locator(".win-panel--notices").count() == 1 and page.locator(".win-panel--quick").count() == 0, "notices panel")
    page.click(".win-tb-clock")
    check(page.locator(".win-panel").count() == 0, "panel toggles")
    page.evaluate("ed.ui.pc.act('usb_in')")
    page.click(".win-tb-usb")
    menu_item(page, "Eject")
    check(not S(page, "s.dev.usb"), "eject")

    # Task View, desktops, Alt+Tab
    page.click(".win-tb-view")
    shot(page, "taskview")
    page.click(".win-desknew")
    check(S(page, "s.desks.length") == 2, "new desktop")
    page.locator(".win-deskbox").nth(1).locator("button[aria-label^=Rename]").click()
    page.fill(".win-dialog input", "Work")
    page.press(".win-dialog input", "Enter")
    check(S(page, "s.desks[1]") == "Work", "rename desktop")
    page.locator(".win-card button[aria-label^=Move]").first.click()
    menu_item(page, "Move to")
    menu_item(page, "Work")
    check(S(page, "s.wins.filter(w=>w.desk===1).length") == 1, "move window to desktop")
    page.locator(".win-deskgo", has_text="Work").click()
    check(S(page, "s.desk") == 1, "go to desktop")
    page.click(".win-tb-view")
    page.locator(".win-deskbox").nth(1).locator("button[aria-label^=Close]").click()
    check(S(page, "s.desks.length") == 1, "close desktop")
    page.keyboard.press("Escape")
    check(page.locator(".win-taskview").count() == 0, "Esc closes Task View")
    front = S(page, "s.wins[s.wins.length-1].id")
    key(page, "Alt+Tab")
    shot(page, "alttab")
    check(page.locator(".win-switch").count() == 1, "switcher opens")
    page.keyboard.press("Enter")
    check(S(page, "s.wins[s.wins.length-1].id") != front, "Alt+Tab switches")

    # clipboard, voice, keys
    key(page, "Win+V")
    page.locator(".win-clip button", has_text="Turn on").click()
    check(S(page, "s.set.clip_history"), "clipboard on")
    page.keyboard.press("Escape")
    check(page.locator(".win-clip").count() == 0, "Esc closes clipboard")
    page.evaluate("ed.ui.act('copy_text',{text:'popcorn'})")
    page.evaluate("ed.ui.act('open',{app:'notepad'})")
    key(page, "Win+V")
    page.locator(".win-clip button[aria-label=Pin]").click()
    check(S(page, "s.clip.items[0].pin"), "pin clip")
    shot(page, "clip")
    page.locator(".win-clip-use").click()
    check(S(page, "s.wins[s.wins.length-1].data.text") == "popcorn", "use clip")
    key(page, "Win+V")
    page.locator(".win-clip button", has_text="Clear all").click()
    page.keyboard.press("Escape")
    page.evaluate("ed.ui.act('key',{combo:'win+h'})")
    page.locator(".win-voice .win-chip").first.click()
    check("Hello" in S(page, "s.wins[s.wins.length-1].data.text"), "voice typing")
    check(S(page, "s.log.some(e=>e[0]==='voice_type')"), "voice act")
    shot(page, "voice")
    page.click(".win-voice button[aria-label^=Close]")
    key(page, "Win+E")
    check(W(page, "explorer") is not None, "Win+E")
    key(page, "Win")
    check(page.locator(".win-start").count() == 1, "Win key opens Start")
    key(page, "Win")
    check(page.locator(".win-start").count() == 0, "Win key closes Start")
    key(page, "Win+D")
    check(S(page, "s.wins.every(w=>w.state==='min')"), "Win+D")
    key(page, "Alt+F4")
    check(page.locator(".win-dialog").count() == 1, "Alt+F4 on desktop asks")
    page.keyboard.press("Escape")
    key(page, "Win+L")
    check(S(page, "s.power") == "lock", "Win+L")
    key(page, "Win+E")
    check(page.locator(".win-msg").is_visible(), "message bar when locked")

    # submit, start again, undo, full screen, saved work, toasts, clock
    page.goto(url())
    page.click(".pc-submit")
    check("Snap Notepad" in page.inner_text("[data-pc-check]"), "submit marks fail")
    page.evaluate("ed.ui.act('open',{app:'notepad'}); ed.ui.act('snap',{app:'notepad',to:'left'})")
    page.click(".pc-submit")
    check(page.evaluate("window.passed===true"), "submit passes")
    page.wait_for_timeout(400)
    saved = page.evaluate("saved.code.t1")
    check('"notepad"' in saved, "work saved")
    page.locator(".pc-toolbar button", has_text="Start again").click()
    check(S(page, "s.wins.length") == 0, "start again")
    page.locator(".pc-toolbar button", has_text="Undo").click()
    check(S(page, "s.wins.length") == 1, "undo")
    page.evaluate("document.querySelector('[data-pc-task]').wdPage.solve()")
    page.locator(".hc-fullbtn").click()
    page.wait_for_timeout(300)
    check(page.locator(".hc-full").count() == 1, "full screen on")
    shot(page, "full")
    page.locator(".hc-fullbtn").click()
    page.wait_for_timeout(300)
    check(page.locator(".hc-full").count() == 0, "full screen off")
    page.evaluate("ed.ui.act('open',{app:'clock'})")
    page.locator(".win-clockapp button", has_text="30 minutes").click()
    check(S(page, "s.focus.min") == 30, "focus start")
    shot(page, "clock")
    page.locator(".win-clockapp button", has_text="Stop").click()
    check(S(page, "s.focus") is None, "focus stop")
    page.evaluate("ed.ui.toast('Hello','A notice'); ed.ui.dialog({title:'Name',choices:['One','Two'],buttons:[{label:'OK',main:true,fn:v=>{window.pick=v}}]})")
    shot(page, "dialog")
    page.locator(".win-choice", has_text="Two").click()
    page.locator(".win-dialog button", has_text="OK").click()
    check(page.evaluate("window.pick") == "Two", "dialog choices")

    # taskbar settings
    for side in ["top", "left", "right", "bottom"]:
        page.evaluate("ed.ui.act('set',{key:'taskbar_side',value:'%s'})" % side)
        bar = page.locator(".win-bar").bounding_box()
        d = page.locator(".win-desk").bounding_box()
        ok = {"top": bar["y"] - d["y"] < 4, "bottom": d["y"] + d["height"] - bar["y"] - bar["height"] < 4,
              "left": bar["x"] - d["x"] < 4 and bar["height"] > 400, "right": d["x"] + d["width"] - bar["x"] - bar["width"] < 4}[side]
        check(ok, "taskbar " + side)
        if side in ("left", "top"):
            page.click(".win-tb-start")
            shot(page, "side-" + side)
            page.click(".win-tb-start")
    page.evaluate("['taskbar_small','taskbar_hide'].forEach(k=>ed.ui.act('set',{key:k,value:true})); ed.ui.act('set',{key:'taskbar_align',value:'left'})")
    page.wait_for_timeout(300)
    check(not page.locator(".win-tb-start").is_visible(), "auto-hide hides")
    page.locator(".win-peek").hover()
    page.wait_for_timeout(300)
    check(page.locator(".win-tb-start").is_visible(), "auto-hide shows on hover")
    check(not errors, "no errors: %s" % errors[:3])
    page.close()


def keyboard(browser):
    page = browser.new_page(viewport={"width": 1024, "height": 800})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url())
    page.focus(".win-icon[tabindex='0']")
    page.keyboard.press("ArrowDown")
    page.keyboard.press("ArrowDown")
    check(page.evaluate("document.activeElement.dataset.id") == "Desktop/Welcome.txt", "arrows move")
    page.keyboard.press("Enter")
    check(W(page, "notepad") is not None, "Enter opens")
    check(page.evaluate("!!document.activeElement.closest('.win-window')"), "focus goes to window")
    page.focus(".win-icon[data-id='Desktop/Welcome.txt']")
    page.keyboard.press("Shift+F10")
    check(page.locator(".win-menu").count() == 1, "Shift+F10 menu")
    page.keyboard.press("ArrowDown")
    page.keyboard.press("ArrowDown")
    page.keyboard.press("Escape")
    check(page.locator(".win-menu").count() == 0 and page.evaluate("document.activeElement.dataset.id") == "Desktop/Welcome.txt", "Esc returns focus")
    page.keyboard.press("F2")
    page.keyboard.type("Hello")
    page.keyboard.press("Enter")
    check(S(page, "!!s.fs['Desktop/Hello.txt']"), "F2 rename")
    page.keyboard.press("Control+c")
    page.keyboard.press("Control+v")
    check(S(page, "!!s.fs['Desktop/Hello - Copy.txt']"), "Ctrl+C Ctrl+V")
    page.keyboard.press("Control+z")
    check(S(page, "!s.fs['Desktop/Hello - Copy.txt']"), "Ctrl+Z")
    page.focus(".win-icon[data-id='Desktop/Hello.txt']")
    page.keyboard.press("Delete")
    check(S(page, "s.bin.length") == 1, "Delete key")
    page.focus(".win-tb-start")
    page.keyboard.press("Enter")
    page.keyboard.type("calc")
    page.keyboard.press("Enter")
    check(W(page, "calc") is not None, "Start by keyboard")
    page.focus(".win-tb-start")
    page.keyboard.press("ArrowRight")
    check("win-tb-search" in page.evaluate("document.activeElement.className"), "arrows on taskbar")
    page.focus(".win-tb-clock")
    page.keyboard.press("Enter")
    page.keyboard.press("Escape")
    check(page.locator(".win-panel").count() == 0 and "clock" in page.evaluate("document.activeElement.className"), "Esc closes panel, focus back")
    check(not errors, "no keyboard errors: %s" % errors[:3])
    page.close()


def touch(browser):
    for width, height in [(320, 700), (390, 800), (768, 1000), (1440, 900)]:
        for theme, page_theme in [("light", "light"), ("dark", "dark")]:
            phone = width < 1000
            ctx = browser.new_context(viewport={"width": width, "height": height}, has_touch=phone, is_mobile=phone)
            page = ctx.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            tag = "%d-%s" % (width, theme)
            page.goto(url({"set": {"theme": theme}}, page=page_theme))
            tap = (lambda s: page.locator(s).first.tap()) if phone else (lambda s: page.locator(s).first.click())
            check(overflow(page) <= 0, tag + " no sideways scroll")
            icon = ".win-icon[data-id='Desktop/Welcome.txt']"
            if phone:
                tap(icon)
                check(S(page, "s.wins.length") == 0, tag + " first tap selects")
                page.wait_for_timeout(350)
                tap(icon)
                check(S(page, "s.wins.length") == 1, tag + " second tap opens")
                tap(".win-cap-close")
                cdp = ctx.new_cdp_session(page)

                def hold(sel):
                    page.locator(sel).first.scroll_into_view_if_needed()
                    b = page.locator(sel).first.bounding_box()
                    p = [{"x": b["x"] + b["width"] / 2, "y": b["y"] + b["height"] / 2}]
                    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": p})
                    page.wait_for_timeout(800)
                    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
                    page.wait_for_timeout(100)
                hold(icon)
                check(page.locator(".win-menu").count() == 1 and S(page, "s.wins.length") == 0, tag + " long press icon menu")
                page.keyboard.press("Escape")
                tap(".win-tb-start")
                hold(".win-grid [data-app=calc]")
                check(page.locator(".win-menu", has_text="taskbar").count() == 1 and S(page, "s.wins.length") == 0, tag + " long press app menu")
                page.keyboard.press("Escape")
            else:
                tap(".win-tb-start")
            if page.locator(".win-start").count() == 0:
                tap(".win-tb-start")
            shot(page, tag + "-start")
            tap(".win-grid [data-app=notepad]")
            tap(".win-tb-start")
            tap(".win-grid [data-app=calc]")
            check(S(page, "s.wins.length") == 2, tag + " open two apps")
            if width < 640:
                a = page.locator(".win-area").bounding_box()
                n = page.locator(".win-window.is-front").bounding_box()
                check(abs(n["width"] - a["width"]) < 3, tag + " window fills area")
                key(page, "Win+Left")
                if page.locator(".win-assist").count():
                    tap(".win-assist-item")
                l = page.locator("[data-app=calc].win-window").bounding_box()
                r = page.locator("[data-app=notepad].win-window").bounding_box()
                check(abs(l["height"] - a["height"] / 2) < 3 and r["y"] > l["y"], tag + " halves stacked")
                check(W(page, "calc")["snap"] == "left" and W(page, "notepad")["snap"] == "right", tag + " snap state kept")
            shot(page, tag + "-windows")
            small = page.evaluate("Array.from(document.querySelectorAll('.win-desk button')).filter(b=>b.offsetParent&&!b.closest('.win-peek')).map(b=>[b.className,b.getBoundingClientRect()]).filter(x=>x[1].width&&(x[1].width<39.5||x[1].height<37.5)&&!x[0].includes('win-zone')).map(x=>x[0])")
            check(not small, tag + " touch targets %s" % small[:4])
            tap(".win-tb-view")
            check(page.locator(".win-card").count() == 2, tag + " task view")
            shot(page, tag + "-taskview")
            tap(".win-tb-view") if page.locator(".win-taskview").count() == 0 else page.keyboard.press("Escape")
            check(overflow(page) <= 0, tag + " no sideways scroll after")
            check(not errors, tag + " no errors: %s" % errors[:3])
            ctx.close()


def main():
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
    server = Server(("127.0.0.1", PORT), functools.partial(Handler, directory=ROOT))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        exe = "/usr/bin/google-chrome"
        browser = p.chromium.launch(executable_path=exe if os.path.exists(exe) else None, args=["--no-sandbox"])
        for part in (mouse, keyboard, touch):
            try:
                part(browser)
            except Exception as e:
                check(False, "%s stopped: %s" % (part.__name__, str(e)[:600]))
        browser.close()
    server.shutdown()
    print("%d checks, %d failed" % (count, len(fails)))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
