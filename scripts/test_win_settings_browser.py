#!/usr/bin/env python3
"""Browser test of Settings, Quick settings, Notifications and the effects (js/win-settings.js, css/win-settings.css).
Serves the repo on port 8773 with a small test page (a fake lesson kit). Every setting is changed on the screen and
read back from pc.s. Run: python3 scripts/test_win_settings_browser.py [--shots DIR]"""
import functools, http.server, json, os, socketserver, sys, threading, urllib.parse
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8773
SHOTS = sys.argv[sys.argv.index("--shots") + 1] if "--shots" in sys.argv else None
PAGE = r"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>settings test</title>
<link rel="stylesheet" href="/css/styles.css"><link rel="stylesheet" href="/css/win-course.css"><link rel="stylesheet" href="/css/win-settings.css">
<style>body{margin:0;padding:8px}.lesson{width:100%;max-width:900px;margin:0 auto}</style></head><body>
<div class="lesson"><div id="mount"></div></div>
<script src="/js/win-run.js"></script>
<script>
var q = new URLSearchParams(location.search);
if (q.get("perm")) {   // stand-in for a "perm" action {what, app?, on}
  var proto = Object.getPrototypeOf(WinRun.machine()), real = proto.act;
  proto.act = function (name, a) {
    if (name !== "perm") { return real.call(this, name, a); }
    var p = this.s.perm[a.what];
    if (a.app) { p.apps[a.app] = a.on; } else { p.on = a.on; }
    this.listeners.forEach(function (f) { f("perm", a); });
    return { ok: true };
  };
}
</script>
<script src="/js/win-icons.js"></script><script src="/js/win-course.js"></script><script src="/js/win-settings.js"></script>
<script>
var kit = { el: function (t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; },
  progress: {code: {}}, saveProgress: function () {}, reveal: function () {}, revealFinish: function () {}, resultThenContinue: function () {}, closeKeyboard: function () { return false; },
  waitForSettle: function (f) { f(); }, keyboardOpen: function () { return false; } };
window.ed = WinCourse.editor(document.getElementById("mount"), { win: JSON.parse(q.get("win") || "{}") }, kit);
</script></body></html>
"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.startswith("/settings-test.html"):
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


def S(page, expr):
    return page.evaluate("(function(){var s=ed.ui.pc.s; return %s;})()" % expr)


def shot(page, name):
    if SHOTS:
        page.locator(".win-desk").screenshot(path=os.path.join(SHOTS, name + ".png"))


def load(page, win=None, **extra):
    q = {"win": json.dumps(win or {})}
    q.update(extra)
    page.goto("http://127.0.0.1:%d/settings-test.html?%s" % (PORT, urllib.parse.urlencode(q)))
    page.wait_for_selector(".win-desk")


APP = ".win-window[data-app='settings']"


def key(page, k):
    return page.locator("%s [data-key='%s']" % (APP, k))


def goto(page, *path):
    """By the screen: a category, then links."""
    cat = key(page, "cat:" + path[0])
    if not cat.is_visible():
        for _ in range(4):
            back = page.locator(APP + " .ws-back")
            if cat.is_visible() or not back.is_visible():
                break
            back.click()
    cat.click()
    for p in path[1:]:
        key(page, "l:" + p).click()


def sw(page, k):
    key(page, "s:" + k).click()


def slide(page, loc, value):
    loc.fill(str(value))


def dialog(page, label):
    page.locator(".win-dialog").get_by_role("button", name=label, exact=True).click()


def pick(page, k, value):
    key(page, k).select_option(str(value))


def settings_flows(page, tag):
    load(page, {"open": ["settings"]})
    goto(page, "system", "system/display")
    slide(page, key(page, "r:brightness"), 30)
    check(S(page, "s.set.brightness") == 30, tag + " brightness")
    check(S(page, "s.log.filter(function(e){return e[0]==='set'&&e[1].key==='brightness'}).length") == 1, tag + " one act per drag")
    sw(page, "night_light")
    check(S(page, "s.set.night_light") is True, tag + " night light")
    check(page.locator(".ws-fx-night").is_visible(), tag + " night layer")
    pick(page, "c:scale", 125)
    check(S(page, "s.set.scale") == 125, tag + " scale")
    pick(page, "c:resolution", "1366x768")
    check(S(page, "s.set.resolution") == "1366x768", tag + " resolution")
    pick(page, "c:display_mode", "extend")
    check(S(page, "s.set.display_mode") == "pc", tag + " no second screen refused")
    shot(page, tag + "-display")
    goto(page, "system", "system/sound")
    slide(page, key(page, "r:volume"), 20)
    sw(page, "mute")
    sw(page, "mono")
    check(S(page, "[s.set.volume,s.set.mute,s.set.mono]") == [20, True, True], tag + " sound")
    goto(page, "system", "system/notifications")
    sw(page, "notify_mail")
    sw(page, "dnd")
    sw(page, "notify")
    check(S(page, "[s.set.notify_mail,s.set.dnd,s.set.notify]") == [False, True, False], tag + " notifications")
    goto(page, "system", "system/focus")
    pick(page, "focusmin", 45)
    key(page, "b:Focus:Start focus session").click()
    check(S(page, "s.focus && s.focus.min") == 45, tag + " focus")
    page.locator(APP).get_by_role("button", name="Stop focus session").click()
    check(S(page, "s.focus") is None, tag + " focus stop")
    goto(page, "system", "system/power")
    pick(page, "c:screen_off", 5)
    pick(page, "c:sleep_after", 0)
    sw(page, "energy_saver")
    check(S(page, "[s.set.screen_off,s.set.sleep_after,s.set.energy_saver]") == [5, 0, True], tag + " power")
    goto(page, "system", "system/storage")
    sw(page, "storage_sense")
    check(S(page, "s.set.storage_sense"), tag + " storage sense")
    shot(page, tag + "-storage")
    key(page, "l:system/storage/temp").click()
    key(page, "t:recycle").check()
    page.locator(APP).get_by_role("button", name="Remove files: Remove the ticked files").click()
    dialog(page, "Continue")
    check(S(page, "[s.store.temp.temp,s.store.temp.thumbs,s.store.temp.recycle,s.store.temp.downloads]") == [0, 0, 0, 4], tag + " cleanup")
    goto(page, "system", "system/multitasking")
    sw(page, "snap")
    check(S(page, "s.set.snap") is False, tag + " snap")
    goto(page, "system", "system/clipboard")
    sw(page, "clip_history")
    check(S(page, "s.set.clip_history"), tag + " clipboard history")
    page.evaluate("ed.ui.pc.act('copy_text',{text:'popcorn'})")
    page.locator(APP).get_by_role("button", name="Clear: Clear clipboard data").click()
    check(S(page, "s.clip.items.length") == 0, tag + " clipboard clear")
    goto(page, "system", "system/troubleshoot")
    page.locator(APP).get_by_role("button", name="Run: Audio").click()
    check(S(page, "s.set.mute") is False, tag + " troubleshoot audio")
    goto(page, "system", "system/about")
    check("MOONLIGHT-PC" in page.locator(APP).inner_text() and "26H2" in page.locator(APP).inner_text(), tag + " about")

    goto(page, "bluetooth")
    sw(page, "bluetooth")
    check(S(page, "s.set.bluetooth") is False, tag + " bluetooth off")
    sw(page, "bluetooth")
    key(page, "l:bluetooth/devices").click()
    page.locator(APP).get_by_role("button", name="Add device: Add a Bluetooth device").click()
    page.locator(APP).get_by_role("button", name="Pair: Foyer speaker").click()
    check(S(page, "s.dev.bt.length") == 1, tag + " pair")
    page.locator(APP).get_by_role("button", name="Remove: Foyer speaker").click()
    dialog(page, "Yes")
    check(S(page, "s.dev.bt.length") == 0, tag + " remove device")
    goto(page, "bluetooth", "bluetooth/printers")
    page.locator(APP).get_by_role("button", name="Add device: Add a printer or scanner").click()
    page.locator(APP).get_by_role("button", name="Add: Office printer").click()
    check(S(page, "s.dev.printers.length") == 2, tag + " printer add")
    key(page, "l:bluetooth/printers/Office printer").click()
    page.locator(APP).get_by_role("button", name="Set as default").click()
    check(S(page, "s.dev.printers[1].def"), tag + " printer default")
    page.locator(APP).get_by_role("button", name="Print test page").click()
    check(S(page, "s.dev.queue.length") == 1, tag + " test page")
    key(page, "l:bluetooth/printers/Office printer/queue").click()
    page.locator(APP).get_by_role("button", name="Pause").click()
    check(S(page, "s.dev.queue[0].state") == "paused", tag + " queue pause")
    page.locator(APP).get_by_role("button", name="Cancel").click()
    check(S(page, "s.dev.queue.length") == 0, tag + " queue cancel")
    goto(page, "bluetooth", "bluetooth/mouse")
    pick(page, "c:mouse_main", "right")
    slide(page, key(page, "r:pointer_speed"), 14)
    check(S(page, "[s.set.mouse_main,s.set.pointer_speed]") == ["right", 14], tag + " mouse")

    goto(page, "network")
    sw(page, "hotspot")
    check(S(page, "s.set.hotspot"), tag + " hotspot")
    sw(page, "airplane")
    check(S(page, "[s.set.airplane,s.set.wifi,s.net.online]") == [True, False, False], tag + " airplane")
    sw(page, "airplane")
    key(page, "l:network/wifi").click()
    key(page, "forget").click()
    check(S(page, "s.net.wifi") is None, tag + " forget")
    key(page, "n:Moonlight-Staff").click()
    key(page, "pw:Moonlight-Staff").fill("wrong")
    key(page, "join").click()
    check("not right" in page.locator(APP + " .ws-error").inner_text(), tag + " wrong password shown")
    key(page, "pw:Moonlight-Staff").fill("popcorn2026")
    key(page, "pw:Moonlight-Staff").press("Enter")
    check(S(page, "s.net.wifi") == "Moonlight-Staff", tag + " join")
    shot(page, tag + "-wifi")
    goto(page, "network", "network/advanced")
    page.locator(APP).get_by_role("button", name="Reset now: Network reset").click()
    dialog(page, "Yes")
    check(S(page, "s.net.wifi") is None, tag + " network reset")

    page.evaluate("ed.ui.pc.act('wifi_join',{name:'Moonlight-Staff',pass:'popcorn2026'})")
    goto(page, "personalisation", "personalisation/background")
    pick(page, "c:background", "popcorn")
    goto(page, "personalisation", "personalisation/lockscreen")
    pick(page, "c:lock_picture", "moon")
    goto(page, "personalisation", "personalisation/colors")
    pick(page, "c:theme", "dark")
    key(page, "a:green").click()
    check(S(page, "[s.set.background,s.set.lock_picture,s.set.theme,s.set.accent]") == ["popcorn", "moon", "dark", "green"], tag + " looks")
    shot(page, tag + "-colors-dark")
    goto(page, "personalisation", "personalisation/start")
    pick(page, "c:start_size", "large")
    sw(page, "start_recent")
    check(S(page, "[s.set.start_size,s.set.start_recent]") == ["large", False], tag + " start")
    goto(page, "personalisation", "personalisation/taskbar")
    pick(page, "c:taskbar_align", "left")
    pick(page, "c:taskbar_side", "top")
    sw(page, "taskbar_small")
    check(S(page, "[s.set.taskbar_align,s.set.taskbar_side,s.set.taskbar_small]") == ["left", "top", True], tag + " taskbar")
    pick(page, "c:taskbar_side", "bottom")
    sw(page, "taskbar_hide")
    sw(page, "taskbar_hide")
    goto(page, "personalisation", "personalisation/themes")
    page.locator(APP).get_by_role("button", name="Use: Moonlight (light)").click()
    check(S(page, "[s.set.theme,s.set.accent]") == ["light", "blue"], tag + " theme")

    goto(page, "apps", "apps/installed")
    key(page, "appq").fill("calc")
    check(page.locator(APP + " .ws-more").count() == 1, tag + " app search")
    key(page, "m:calc").click()
    page.locator(".win-menu").get_by_text("Uninstall").click()
    dialog(page, "Uninstall")
    check(S(page, "s.apps.calc.on") is False, tag + " uninstall")
    goto(page, "apps", "apps/default")
    pick(page, "d:txt", "browser")
    check(S(page, "s.set.default_txt") == "browser", tag + " default app")
    goto(page, "apps", "apps/startup")
    key(page, "u:mail").click()
    check(S(page, "s.apps.mail.startup") is False, tag + " startup")

    goto(page, "accounts", "accounts/signin")
    page.locator(APP).get_by_role("button", name="Change PIN").click()
    boxes = page.locator(".win-dialog input")
    boxes.nth(0).fill("1234")
    boxes.nth(1).fill("9999")
    dialog(page, "OK")
    check(page.locator(".win-dialog").is_visible() and S(page, "s.pin") == "2580", tag + " pin mismatch")
    boxes.nth(1).fill("1234")
    dialog(page, "OK")
    check(S(page, "s.pin") == "1234", tag + " pin")
    pick(page, "c:lock_away", "never")
    check(S(page, "s.set.lock_away") == "never", tag + " lock away")
    goto(page, "accounts", "accounts/others")
    page.locator(APP).get_by_role("button", name="Add account: Add other user").click()
    page.locator(".win-dialog input").fill("Omar")
    dialog(page, "Add")
    check(S(page, "s.accounts.length") == 3, tag + " add account")
    key(page, "k:Omar").click()
    page.locator(".win-dialog").get_by_label("Administrator").check()
    dialog(page, "OK")
    check(S(page, "s.accounts[2].kind") == "administrator", tag + " account kind")
    key(page, "x:Omar").click()
    dialog(page, "Delete account and data")
    check(S(page, "s.accounts.length") == 2, tag + " remove account")
    goto(page, "accounts", "accounts/backup")
    key(page, "bk:Music").check()
    page.locator(APP).get_by_role("button", name="Back up: Back up the ticked folders").click()
    check(S(page, "s.backup.done && s.backup.folders.indexOf('Music')>=0"), tag + " backup")

    goto(page, "time", "time/date")
    sw(page, "time_auto")
    goto(page, "time", "time/language")
    pick(page, "c:language", "French")
    goto(page, "time", "time/typing")
    sw(page, "spell")
    check(S(page, "[s.set.time_auto,s.set.language,s.set.spell]") == [False, "French", False], tag + " time and language")
    goto(page, "gaming")
    check("Game Mode" in page.locator(APP).inner_text(), tag + " gaming")

    goto(page, "privacy")
    page.locator(APP).get_by_role("button", name="Open Windows Security").click()
    check(S(page, "s.wins.some(function(w){return w.app==='security'})"), tag + " security opens")
    page.evaluate("ed.ui.pc.act('close',{app:'security'})")
    for what in ("location", "camera", "microphone"):
        goto(page, "privacy", "privacy/" + what)
        check(what in page.locator(APP).inner_text().lower(), tag + " " + what)

    goto(page, "update")
    page.locator(APP).get_by_role("button", name="Check for updates").click()
    page.wait_for_function("ed.ui.pc.s.upd.checked")
    page.locator(APP).get_by_role("button", name="Download & install").click()
    check(S(page, "s.upd.list[0].state") == "restart", tag + " install")
    shot(page, tag + "-update")
    pick(page, "weeks", 2)
    key(page, "pause").click()
    check(S(page, "s.upd.paused") == 2, tag + " pause")
    key(page, "l:update/advanced").click()
    pick(page, "c:update_hours", "manual")
    check(S(page, "s.set.update_hours") == "manual", tag + " active hours")
    goto(page, "update", "update/history")
    check("Virus protection" in page.locator(APP).inner_text(), tag + " history")
    goto(page, "update")
    page.locator(APP).get_by_role("button", name="Restart now").click()
    check(S(page, "s.power") == "lock", tag + " restart")


def recovery(page):
    load(page, {"open": [["settings", {"page": "system/recovery"}]]})
    page.locator(APP).get_by_role("button", name="Create: Make a restore point now").click()
    dialog(page, "Create")
    check(S(page, "s.points.length") == 1, "restore point")
    page.locator(APP).get_by_role("button", name="Restore: Before changes").click()
    dialog(page, "Restore")
    check(S(page, "s.log.some(function(e){return e[0]==='point_use'})"), "restore used")
    load(page, {"open": [["settings", {"page": "system/recovery"}]]})
    page.locator(APP).get_by_role("button", name="Reset PC: Reset this PC").click()
    page.locator(".win-dialog").get_by_label("Remove everything").check()
    dialog(page, "Next")
    page.wait_for_selector(".win-dialog:has-text('Warning')")
    check(S(page, "s.reset") is None, "two steps before reset")
    dialog(page, "Delete everything and reset")
    check(S(page, "s.reset && s.reset.keep === false"), "reset")


def access(page, tag):
    load(page, {"open": [["settings", {"page": "accessibility"}]]})
    goto(page, "accessibility", "accessibility/textsize")
    key(page, "textsize").fill("150")
    check(S(page, "s.set.text_size") == 100, tag + " text size waits for Apply")
    key(page, "applytext").click()
    check(S(page, "s.set.text_size") == 150, tag + " text size")
    check(page.locator(".win-desk.ws-zoomed").count() == 1, tag + " text effect")
    shot(page, tag + "-textsize")
    key(page, "textsize").fill("100")
    key(page, "applytext").click()
    goto(page, "accessibility", "accessibility/pointer")
    slide(page, key(page, "r:pointer_size"), 8)
    check(S(page, "s.set.pointer_size") == 8 and page.locator(".win-desk.ws-bigpointer").count() == 1, tag + " pointer")
    goto(page, "accessibility", "accessibility/colorfilters")
    pick(page, "c:colour_filter", "redgreen")
    check("url" in page.locator(".win-desk").evaluate("n=>n.style.filter"), tag + " colour filter")
    pick(page, "c:colour_filter", "none")
    goto(page, "accessibility", "accessibility/contrast")
    pick(page, "c:contrast", "night")
    shot(page, tag + "-contrast-night")
    pick(page, "c:contrast", "desert")
    shot(page, tag + "-contrast-desert")
    pick(page, "c:contrast", "none")
    check(S(page, "s.set.contrast") == "none", tag + " contrast")
    goto(page, "accessibility", "accessibility/audio")
    sw(page, "mono")
    goto(page, "accessibility", "accessibility/captions")
    sw(page, "captions")
    check(page.locator(".ws-fx-captions").is_visible(), tag + " captions bar")
    goto(page, "accessibility", "accessibility/narrator")
    sw(page, "narrator")
    page.locator(APP + " .ws-back").focus()
    check("Back, button" in page.locator(".ws-fx-narrator").inner_text(), tag + " narrator reads focus")
    goto(page, "accessibility", "accessibility/keyboard")
    sw(page, "sticky")
    sw(page, "onscreen_keyboard")
    check(page.locator(".ws-osk").is_visible(), tag + " keyboard shows")
    shot(page, tag + "-bars-osk")
    page.evaluate("ed.ui.pc.act('open',{app:'notepad'})")
    area = page.locator(".win-window[data-app='notepad'] textarea")
    if area.count():
        area.click()
        osk = page.locator(".ws-osk")
        for name in ("Shift", "H", "i", "Space", "a", "Backspace"):
            osk.get_by_role("button", name=name, exact=True).click()
        check(area.input_value() == "Hi ", tag + " on-screen typing: %r" % area.input_value())
    else:
        page.evaluate("""var b=document.querySelector(".win-window[data-app='notepad'] .win-body"); b.innerHTML="<textarea></textarea>";""")
        area = page.locator(".win-window[data-app='notepad'] textarea")
        area.click()
        osk = page.locator(".ws-osk")
        for name in ("Shift", "H", "i", "Space", "a", "Backspace"):
            osk.get_by_role("button", name=name, exact=True).click()
        check(area.input_value() == "Hi ", tag + " on-screen typing (stand-in box)")
    page.locator(".ws-osk").get_by_role("button", name="Close the on-screen keyboard").click()
    check(S(page, "s.set.onscreen_keyboard") is False, tag + " keyboard closes")
    page.evaluate("ed.ui.pc.act('close',{app:'notepad'})")
    page.locator(".ws-fx-captions button").click()
    page.locator(".ws-fx-narrator button").click()
    check(S(page, "[s.set.captions,s.set.narrator]") == [False, False], tag + " bars turn off")
    goto(page, "accessibility", "accessibility/magnifier")
    sw(page, "magnifier")
    slide(page, key(page, "r:zoom"), 300)
    check(S(page, "[s.set.magnifier,s.set.zoom]") == [True, 300], tag + " magnifier")
    bar = page.locator(".ws-fx-mag")
    check(bar.is_visible(), tag + " magnifier bar")
    bar.get_by_role("button", name="Move right").click()
    bar.get_by_role("button", name="Zoom out").click()
    check(S(page, "s.set.zoom") == 250, tag + " zoom out")
    shot(page, tag + "-magnifier")
    bar.get_by_role("button", name="Exit Magnifier").click()
    check(S(page, "s.set.magnifier") is False and page.locator(".win-main").evaluate("n=>n.style.transform") == "", tag + " magnifier exit")
    page.evaluate("ed.ui.pc.act('set',{key:'brightness',value:0})")
    check(abs(float(page.locator(".ws-fx-dim").evaluate("n=>n.style.opacity")) - 0.65) < 0.01, tag + " never black")


def quick(page, tag):
    load(page)
    page.locator(".win-tb-quick").click()
    q = page.locator(".win-panel--quick")
    for label, expr in (("Wi-Fi", "!s.set.wifi"), ("Bluetooth", "!s.set.bluetooth"), ("Energy saver", "s.set.energy_saver"),
                        ("Night light", "s.set.night_light"), ("Live captions", "s.set.captions")):
        q.get_by_role("button", name=label, exact=True).click()
        check(S(page, expr), tag + " quick " + label)
    q.get_by_role("button", name="Airplane mode", exact=True).click()
    check(S(page, "s.set.airplane"), tag + " quick airplane")
    q.get_by_role("button", name="Airplane mode", exact=True).click()
    q.get_by_role("button", name="Mobile hotspot", exact=True).click()
    check(S(page, "s.set.hotspot"), tag + " quick hotspot")
    q.locator("[data-key='q:brightness']").fill("90")
    q.locator("[data-key='q:volume']").fill("70")
    q.get_by_role("button", name="Mute", exact=True).click()
    check(S(page, "[s.set.brightness,s.set.volume,s.set.mute]") == [90, 70, True], tag + " quick sliders")
    shot(page, tag + "-quick")
    q.get_by_role("button", name="Manage Wi-Fi connections").click()
    q.get_by_role("button", name="Disconnect", exact=True).click()
    q.get_by_role("button", name="Connect to Moonlight-Guest, open network").click()
    check(S(page, "s.net.wifi") == "Moonlight-Guest", tag + " quick join")
    q.get_by_role("button", name="Back").click()
    q.get_by_role("button", name="Accessibility", exact=True).click()
    q.get_by_role("switch", name="Sticky keys").click()
    check(S(page, "s.set.sticky"), tag + " quick access")
    q.get_by_role("button", name="Back").click()
    q.get_by_role("button", name="Project", exact=True).click()
    q.get_by_role("button", name="Duplicate").click()
    check(S(page, "s.set.display_mode") == "pc", tag + " quick project refused")
    q.get_by_role("button", name="Back").click()
    q.get_by_role("button", name="Settings", exact=True).click()
    check(S(page, "s.wins.some(function(w){return w.app==='settings'})") and q.count() == 0, tag + " quick to settings")


def notices(page, tag):
    load(page)
    page.locator(".win-tb-clock").click()
    n = page.locator(".win-panel--notices")
    n.get_by_role("button", name="Do not disturb").click()
    check(S(page, "s.set.dnd"), tag + " dnd")
    n.get_by_role("button", name="Clear notification: Noor").click()
    check(S(page, "s.notes.length") == 1, tag + " clear one")
    shot(page, tag + "-notices")
    n.get_by_role("button", name="Clear all").click()
    check(S(page, "s.notes.length") == 0, tag + " clear all")
    n.get_by_role("button", name="More minutes").click()
    n.get_by_role("button", name="More minutes").click()
    n.get_by_role("button", name="Fewer minutes").click()
    n.get_by_role("button", name="Focus", exact=True).click()
    check(S(page, "s.focus && s.focus.min") == 35, tag + " notices focus")
    check(n.locator("td.is-today").inner_text() == "12", tag + " calendar")


def search_and_keyboard(page, tag):
    load(page, {"open": ["settings"]})
    if not page.locator(APP + " .ws-search").is_visible():
        page.locator(APP + " .ws-back").click()
    box = page.locator(APP + " .ws-search")
    box.fill("night")
    box.press("Enter")
    check(S(page, "s.log.some(function(e){return e[0]==='search'&&e[1].where==='settings'&&e[1].text==='night'})"), tag + " search logged")
    check(S(page, "s.wins[0].data.page") == "system/display", tag + " search opens page")
    # keyboard only
    load(page, {"open": [["settings", {"page": "list"}]]})
    key(page, "cat:system").focus()
    page.keyboard.press("Enter")
    key(page, "l:system/display").focus()
    page.keyboard.press("Enter")
    check(page.evaluate("document.activeElement.textContent") == "Display", tag + " focus on the new page title")
    key(page, "s:night_light").focus()
    page.keyboard.press("Space")
    check(S(page, "s.set.night_light") and page.evaluate("document.activeElement.getAttribute('data-key')") == "s:night_light", tag + " keyboard switch keeps focus")
    key(page, "r:brightness").focus()
    page.keyboard.press("ArrowRight")
    page.keyboard.press("ArrowRight")
    check(S(page, "s.set.brightness") == 72, tag + " keyboard slider")
    page.locator(APP + " .ws-back").focus()
    page.keyboard.press("Enter")
    check(S(page, "s.wins[0].data.page") == "system", tag + " keyboard back")
    page.locator(".win-tb-quick").focus()
    page.keyboard.press("Enter")
    page.keyboard.press("Enter")
    check(S(page, "s.set.wifi") is False, tag + " keyboard quick")
    page.keyboard.press("Escape")
    check(page.locator(".win-panel").count() == 0, tag + " escape closes panel")


def perms(page):
    load(page, {"open": [["settings", {"page": "privacy/camera"}]]}, perm="1")
    page.locator(APP).get_by_role("switch", name="Photos").click()
    check(S(page, "s.perm.camera.apps.photos") is False, "app permission switch")
    page.locator(APP).get_by_role("switch", name="Camera access").click()
    check(S(page, "s.perm.camera.on") is False, "permission switch")


def overflow(page, tag):
    bad = page.evaluate("""(function(){var out=[]; if(document.documentElement.scrollWidth>innerWidth) out.push('page');
      document.querySelectorAll('.ws-content,.ws-side,.win-panel-body,.win-window[data-app=settings] .win-body').forEach(function(n){ if(n.offsetParent && n.scrollWidth>n.clientWidth+1) out.push(n.className+' '+n.scrollWidth+'>'+n.clientWidth); });
      return out;})()""")
    check(not bad, tag + " sideways: " + str(bad))


def widths(page, tag):
    load(page, {"open": [["settings", {"page": "list"}]]})
    overflow(page, tag + " list")
    shot(page, tag + "-list")
    for p in ("home", "system", "system/display", "system/storage", "system/recovery", "bluetooth/printers", "network/wifi",
              "personalisation/colors", "apps/installed", "apps/default", "accounts/others", "update", "accessibility/textsize", "privacy/camera"):
        page.evaluate("ed.ui.pc.act('open',{app:'settings',page:'%s'})" % p)
        overflow(page, tag + " " + p)
    page.evaluate("ed.ui.pc.act('open',{app:'settings',page:'system/display'})")
    shot(page, tag + "-page")
    page.locator(".win-tb-quick").click()
    overflow(page, tag + " quick")
    shot(page, tag + "-quickpanel")
    page.locator(".win-tb-clock").click()
    overflow(page, tag + " notices")
    shot(page, tag + "-noticepanel")


def main():
    handler = functools.partial(Handler, directory=ROOT)
    server = Server(("127.0.0.1", PORT), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])

        def new(w, touch=False):
            ctx = browser.new_context(viewport={"width": w, "height": 900}, has_touch=touch, is_mobile=touch)
            page = ctx.new_page()
            page.set_default_timeout(5000)
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" and "favicon" not in m.text and "404" not in m.text else None)
            return ctx, page

        for width, touch in ((1280, False), (768, False), (390, True), (320, True)):
            ctx, page = new(width, touch)
            tag = "w%d" % width
            flows = [widths]
            if width in (1280, 320):
                flows += [settings_flows, access, quick, notices, search_and_keyboard]
            if width == 1280:
                flows += [lambda pg, t: recovery(pg), lambda pg, t: perms(pg)]
            for fn in flows:
                try:
                    fn(page, tag)
                except Exception as e:
                    check(False, "%s %s stopped: %s" % (tag, getattr(fn, "__name__", "flow"), str(e)[:600]))
                    shot(page, tag + "-stopped")
            ctx.close()
        browser.close()
    server.shutdown()
    check(not errors, "page errors: %s" % errors[:5])
    print("%d checks, %d failed" % (count, len(fails)))
    sys.exit(1 if fails else 0)


main()
