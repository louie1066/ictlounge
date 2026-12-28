"""Browser test of the Windows 11 course on the built pages.

Every learn step's practice desktop opens. Every task: Submit fails first, the solution (win.do) is done through the screen with
clicks, typing and on-screen keys (one method of Driver per action name), then Submit passes. Then: labels named in the words,
page widths in light and dark, pictures, certificate, saved work and "Do it on my practice PC". Expected: bad 0.

Run: flock /tmp/win-build.lock python3 generate.py
     python3 scripts/test_win_course_browser.py [section numbers] [--phone] [--no-pages] [--shots DIR]
It serves build/ itself on port 8795."""
import functools
import glob
import http.server
import json
import os
import re
import socketserver
import sys
import threading

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = ROOT + "/content/windows-course/"
PORT = 8795
B = "http://127.0.0.1:%d/windows-course/" % PORT
PHONE = "--phone" in sys.argv
PAGES_TOO = "--no-pages" not in sys.argv
SHOTS = sys.argv[sys.argv.index("--shots") + 1] if "--shots" in sys.argv else None
WANT = [int(a) for a in sys.argv[1:] if a.isdigit()]

SECTIONS = json.load(open(C + "course.json"))["sections"]
LESSONS = []   # (section number, lesson)
for sec in SECTIONS:
    if os.path.exists(C + sec["file"]):
        num = int(re.findall(r"\d+", sec["file"])[0])
        LESSONS += [(num, l) for l in json.load(open(C + sec["file"]))["lessons"]]

bad = n = 0
errs = []
seen = set()   # every word, label and name met on the practice PCs


def chk(ok, *a):
    global bad, n
    n += 1
    if not ok:
        bad += 1
        print("BAD", *a, flush=True)
    return ok


def base(p):
    return p.split("/")[-1]


def parent(p):
    return "/".join(p.split("/")[:-1])


APP_NAMES = {
    "explorer": "File Explorer", "notepad": "Notepad", "settings": "Settings", "store": "Microsoft Store", "snip": "Snipping Tool",
    "taskmgr": "Task Manager", "security": "Windows Security", "backup": "Windows Backup", "mail": "Mail", "browser": "Microsoft Edge",
    "photos": "Photos", "calc": "Calculator", "player": "Media Player", "bin": "Recycle Bin", "paint": "Paint", "clock": "Clock",
}
KEY_PAGE = {   # setting -> the Settings page that has it
    "night_light": "system/display", "scale": "system/display", "resolution": "system/display", "display_mode": "system/display",
    "mono": "system/sound", "notify": "system/notifications", "energy_saver": "system/power", "screen_off": "system/power",
    "sleep_after": "system/power", "storage_sense": "system/storage", "snap": "system/multitasking", "clip_history": "system/clipboard",
    "bluetooth": "bluetooth/devices", "mouse_main": "bluetooth/mouse", "pointer_speed": "bluetooth/mouse",
    "wifi": "network/wifi", "airplane": "network", "hotspot": "network", "theme": "personalisation/colors",
    "accent": "personalisation/colors", "background": "personalisation/background", "lock_picture": "personalisation/lockscreen",
    "start_size": "personalisation/start", "start_pinned": "personalisation/start", "start_recent": "personalisation/start",
    "start_all": "personalisation/start", "taskbar_align": "personalisation/taskbar", "taskbar_side": "personalisation/taskbar",
    "taskbar_small": "personalisation/taskbar", "taskbar_hide": "personalisation/taskbar", "lock_away": "accounts/signin",
    "time_auto": "time/date", "language": "time/language", "spell": "time/typing", "text_size": "accessibility/textsize",
    "pointer_size": "accessibility/pointer", "magnifier": "accessibility/magnifier", "zoom": "accessibility/magnifier",
    "colour_filter": "accessibility/colorfilters", "contrast": "accessibility/contrast", "narrator": "accessibility/narrator",
    "captions": "accessibility/captions", "sticky": "accessibility/keyboard", "onscreen_keyboard": "accessibility/keyboard",
    "firewall": "security", "realtime": "security", "smartscreen": "security", "update_hours": "update/advanced",
    "file_ext": "explorer",
}
KEY_LABELS = {"win": "Win", "win+plus": "Win + Plus"}


class Driver:
    """Does one action of the practice PC the way a learner would: through the screen."""

    def __init__(self, page, box, cdp=None):
        self.pg, self.box, self.cdp = page, box, cdp
        self.root = box.locator(".pc-editor--win")
        self.desk = box.locator(".win-desk")

    # ---- basics ----
    def state(self):
        return json.loads(self.box.evaluate("b=>b.wdPage.get()"))

    def harvest(self):
        seen.update(self.root.evaluate(
            "r=>{var o=[];r.querySelectorAll('*').forEach(e=>{['aria-label','title','placeholder'].forEach(a=>{var v=e.getAttribute(a);if(v)o.push(v)});"
            "e.childNodes.forEach(c=>{if(c.nodeType===3&&c.textContent.trim())o.push(c.textContent)})});"
            "r.querySelectorAll('textarea,input').forEach(e=>o.push(e.value));return o}"))

    def q(self, css):
        return self.desk.locator(css).locator("visible=true").first

    def tap(self, loc, **kw):
        loc.wait_for(state="visible", timeout=4000)
        if PHONE and not kw:
            loc.tap(timeout=4000)
        else:
            loc.click(timeout=4000, **kw)
        self.harvest()

    def click(self, css, **kw):
        if css.startswith(".win-tb") and not self.q(css).count() and self.q(".win-peek").count():
            self.click(".win-peek")   # the taskbar hides itself: show it
        self.tap(self.q(css), **kw)

    def key(self, key):
        """A key button on the screen's Keys row."""
        row = self.root.locator(".win-keyrow")
        if row.is_hidden():
            self.tap(self.root.locator(".win-keys-toggle"))
        label = KEY_LABELS.get(key) or "+".join(w.capitalize() for w in key.split("+"))
        label = {"Prtscn": "PrtScn", "Ctrl+Shift+Esc": "Ctrl+Shift+Esc"}.get(label, label)
        self.tap(row.get_by_role("button", name=label, exact=True))

    def press(self, key):
        self.pg.keyboard.press(key)
        self.harvest()

    def context(self, loc):
        """Right-click, or press and hold on a touch screen."""
        loc.wait_for(state="visible", timeout=4000)
        if not PHONE:
            loc.click(button="right", timeout=4000)
        else:
            loc.scroll_into_view_if_needed()
            r = loc.bounding_box()
            pt = [{"x": r["x"] + min(r["width"] / 2, 30), "y": r["y"] + r["height"] / 2}]
            self.cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": pt})
            self.pg.wait_for_timeout(700)
            self.cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            self.pg.wait_for_timeout(350)
        self.harvest()

    def open_item(self, loc):
        """Double-click, or tap twice."""
        if PHONE:
            self.tap(loc)
            self.tap(loc)
        else:
            loc.dblclick(timeout=4000)
            self.harvest()

    def menu(self, *labels):
        for t in labels:
            self.tap(self.desk.locator(".win-menu-item").filter(has=self.pg.locator(".win-lab", has_text=re.compile("^" + re.escape(t) + "$"))).first)

    def dialog_button(self, label):
        self.tap(self.desk.locator(".win-dialog-buttons button").filter(has_text=re.compile("^" + re.escape(label) + "$")).first)

    def dk(self, key, scope=""):
        return self.q('%s [data-key="%s"]' % (scope, key))

    # ---- windows ----
    def wins(self, app=None):
        s = self.state()
        return [w for w in s["wins"] if w["desk"] == s["desk"] and (app is None or w["app"] == app)]

    def front(self):
        a = [w for w in self.wins() if w["state"] != "min"]
        return a[-1] if a else None

    def title(self, w):
        d = w["data"]
        if w["app"] == "notepad":
            return (("*" if d["text"] != d["saved"] else "") + (base(d["path"]) if d.get("path") else "Untitled") + " - Notepad")
        if w["app"] == "explorer":
            p = d["tabs"][d["tab"]]
            return ("USB Drive (E:)" if p == "USB" else base(p)) + " - File Explorer"
        return APP_NAMES.get(w["app"], w["app"])

    def node(self, w):
        """The window on screen: found by its title (two Notepads have different titles)."""
        loc = self.desk.locator('.win-window[data-app="%s"]' % w["app"])
        if loc.count() > 1:
            hit = loc.filter(has=self.pg.locator(".win-title-text", has_text=re.compile("^" + re.escape(self.title(w)) + "( \\(Not responding\\))?$")))
            if hit.count():
                return hit.first
        return loc.first

    def bring(self, w):
        """Puts a window in front with the taskbar."""
        f = self.front()
        if f and f["id"] == w["id"]:
            return self.node(w)
        if self.q(".win-assist").count():
            self.click(".win-assist .win-btn")
        self.tap(self.desk.locator('.win-bar [data-app="%s"]' % w["app"]))
        if len(self.wins(w["app"])) > 1:
            self.menu(self.title(w))
        return self.node(w)

    def app_window(self, app, path=None):
        for w in reversed(self.wins(app)):
            if path is None or w["data"].get("path") == path:
                return w
        return None

    def show(self, app):
        """The window of an app, opened or brought to the front."""
        w = self.app_window(app)
        if not w:
            self.launch(app)
            w = self.app_window(app)
        return self.bring(w)

    def launch(self, app):
        if self.q(".win-assist").count():
            self.click(".win-assist .win-btn")
        bar = self.desk.locator('.win-bar [data-app="%s"]' % app)
        if bar.count() and not self.wins(app):
            self.tap(bar)
            return
        self.click(".win-tb-start")
        self.tap(self.q('.win-start-body [data-app="%s"]' % app))

    def start(self):
        if not self.q(".win-start").count():
            self.click(".win-tb-start")

    def search(self, a):
        where = a.get("where", "files")
        if where == "start":
            self.start()
            self.q(".win-start-search input").fill(a["text"])
            self.pg.wait_for_timeout(950)
        elif where == "settings":
            box = self.show("settings").locator(".ws-search")
            box.fill(a["text"])
            box.press("Enter")
        else:
            win = self.explorer() if self.app_window("explorer") else self.goto("Documents")
            box = win.locator(".wf-search input")
            box.fill(a["text"])
            box.press("Enter")
        self.harvest()

    # ---- files ----
    def explorer(self):
        return self.show("explorer")

    def here(self):
        w = self.app_window("explorer")
        return w and w["data"]["tabs"][w["data"]["tab"]]

    def nav(self, win, place):
        btn = win.locator('.wf-nav [data-place="%s"]' % place)
        if not btn.is_visible():
            self.tap(win.locator(".wf-navbtn"))
        self.tap(btn)

    def goto(self, path):
        win = self.explorer()
        if self.here() == path and not self.app_window("explorer")["data"].get("search"):
            return win
        bits = path.split("/")
        self.nav(win, bits[0])
        for i in range(1, len(bits)):
            self.open_item(win.locator('.wf-item[data-key="%s"]' % "/".join(bits[:i + 1])))
        return win

    def on_desktop(self, path):
        return parent(path) == "Desktop"

    def clear_desktop(self):
        if any(w["state"] != "min" for w in self.wins()):
            self.key("win+d")

    def icon(self, path):
        return self.desk.locator('.win-icon[data-id="%s"]' % path)

    def items(self, paths):
        """Selects files that share a folder; gives back the locator of the last one."""
        paths = [paths] if isinstance(paths, str) else paths
        if self.on_desktop(paths[0]):
            self.clear_desktop()
            locs = [self.icon(p) for p in paths]
        else:
            w = self.app_window("explorer")
            found = w and w["data"].get("search")
            win = self.explorer()
            if not (found and all(win.locator('.wf-item[data-key="%s"]' % p).count() for p in paths)):
                win = self.goto(parent(paths[0]))
            locs = [win.locator('.wf-item[data-key="%s"]' % p) for p in paths]
        if PHONE and len(locs) > 1 and not self.on_desktop(paths[0]):   # tick boxes: untick anything else first
            win = self.node(self.app_window("explorer"))
            keys = win.locator('.wf-item[aria-selected="true"]').evaluate_all("l=>l.map(e=>e.getAttribute('data-key'))")
            for k in keys:
                if k not in paths:
                    self.tap(win.locator('.wf-item[data-key="%s"] .wf-check' % k))
            for k, loc in zip(paths, locs):
                if loc.get_attribute("aria-selected") != "true":
                    self.tap(loc.locator(".wf-check"))
        elif PHONE and len(locs) == 1:
            if locs[0].get_attribute("aria-selected") != "true":
                self.tap(locs[0])
        else:
            for i, loc in enumerate(locs):
                loc.click(modifiers=["Control"] if i else [])
                self.harvest()
        return locs[-1]

    def paste_into(self, to):
        if to == "Desktop":
            self.clear_desktop()
            r = self.desk.locator(".win-area").bounding_box()
            x, y = r["x"] + r["width"] * 0.7, r["y"] + r["height"] * 0.6
            if PHONE:
                pt = [{"x": x, "y": y}]
                self.cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": pt})
                self.pg.wait_for_timeout(700)
                self.cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
                self.pg.wait_for_timeout(350)
            else:
                self.pg.mouse.click(x, y, button="right")
            self.menu("Paste")
        else:
            win = self.goto(to)
            self.tap(win.locator('.wf-cmd [title="Paste"]'))

    def file_copy(self, a):
        self.items(a["paths"])
        self.copy_or_cut(a["paths"], "Copy")

    def file_cut(self, a):
        self.items(a["paths"])
        self.copy_or_cut(a["paths"], "Cut")

    def copy_or_cut(self, paths, word):
        first = paths if isinstance(paths, str) else paths[0]
        if self.on_desktop(first):
            self.context(self.icon(first))
            self.menu(word)
        else:
            self.tap(self.node(self.app_window("explorer")).locator('.wf-cmd [title="%s"]' % word))

    def file_paste(self, a):
        self.paste_into(a["to"])

    def copy(self, a):
        self.file_copy(a)
        self.paste_into(a["to"])

    def move(self, a):
        self.file_cut(a)
        self.paste_into(a["to"])

    def rename(self, a):
        self.items(a["path"])
        self.press("F2")
        box = self.q("input.wf-rename, input.win-rename")
        box.fill(a["to"])
        self.press("Enter")

    def delete(self, a):
        paths = [a["paths"]] if isinstance(a["paths"], str) else a["paths"]
        self.items(paths)
        if self.on_desktop(paths[0]):
            self.context(self.icon(paths[0]))
            self.menu("Delete")
        else:
            self.tap(self.node(self.app_window("explorer")).locator('.wf-cmd [title="Delete"]'))

    def new(self, path, folder):
        where, name = parent(path), base(path)
        if where == "Desktop":
            self.clear_desktop()
            r = self.desk.locator(".win-area").bounding_box()
            if PHONE:
                pt = [{"x": r["x"] + r["width"] * 0.7, "y": r["y"] + r["height"] * 0.6}]
                self.cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": pt})
                self.pg.wait_for_timeout(700)
                self.cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
                self.pg.wait_for_timeout(350)
            else:
                self.pg.mouse.click(r["x"] + r["width"] * 0.7, r["y"] + r["height"] * 0.6, button="right")
        else:
            win = self.goto(where)
            self.tap(win.locator('.wf-cmd [title="New"]'))
        if where == "Desktop":
            self.menu("New")
        self.menu("Folder" if folder else "Text Document")
        box = self.q("input.wf-rename, input.win-rename")
        box.fill(name if folder or not name.endswith(".txt") else name[:-4] + ".txt")
        self.press("Enter")

    def mkdir(self, a):
        self.new(a["path"], True)

    def new_file(self, a):
        self.new(a["path"], False)

    def bin_restore(self, a):
        w = self.app_window("bin")
        if not w:
            self.clear_desktop()
            self.open_item(self.icon("app:bin"))
            w = self.app_window("bin")
        win = self.bring(w)
        self.tap(win.locator(".wf-item").filter(has=self.pg.locator(".wf-name", has_text=base(a["path"]))).first)
        self.tap(win.locator('.wf-cmd [title="Restore"]'))

    def zip(self, a):
        paths = [a["paths"]] if isinstance(a["paths"], str) else a["paths"]
        self.context(self.items(paths))
        self.menu("Compress to ZIP file")
        box = self.q("input.wf-rename")
        if box.count():
            want = base(a.get("to") or "")
            if want:
                box.fill(want if want.endswith(".zip") else want + ".zip")
            self.press("Enter")

    def unzip(self, a):
        self.context(self.items(a["path"]))
        self.menu("Extract all...")
        self.dialog_button("Extract")

    def keep(self, a):
        self.context(self.items(a["path"]))
        self.menu({"always": "Always keep on this device", "online": "Free up space", "local": "Always keep on this device"}[a["how"]])

    def go(self, a):
        self.goto(a["path"])

    def view(self, a):
        win = self.explorer()
        self.tap(win.locator('.wf-cmd [title="View"]'))
        self.menu({"xl": "Extra large icons", "large": "Large icons", "medium": "Medium icons", "small": "Small icons", "list": "List",
                   "details": "Details", "tiles": "Tiles"}[a["mode"]])

    def sort(self, a):
        win = self.explorer()
        word = {"name": "Name", "date": "Date modified", "type": "Type", "size": "Size"}[a["by"]]
        for label in (word, "Descending" if a.get("desc") else "Ascending"):
            self.tap(win.locator('.wf-cmd [title="Sort"]'))
            self.menu(label)

    def group(self, a):
        win = self.explorer()
        self.tap(win.locator('.wf-cmd [title="Sort"]'))
        self.menu("Group by", {"none": "(None)", "name": "Name", "date": "Date modified", "type": "Type", "size": "Size"}[a["by"]])

    def tab_new(self, a):
        win = self.explorer()
        self.tap(win.locator('.wf-tabs [title="New tab"]'))
        bits = a.get("path", "Home").split("/")
        if bits != ["Home"]:
            self.nav(win, bits[0])
            for i in range(1, len(bits)):
                self.open_item(self.node(self.app_window("explorer")).locator('.wf-item[data-key="%s"]' % "/".join(bits[:i + 1])))

    def tab_go(self, a):
        self.tap(self.explorer().locator(".wf-tab-go").nth(a["n"]))

    def tab_close(self, a):
        self.tap(self.explorer().locator(".wf-tab-x").nth(a["n"]))

    def usb_eject(self, a):
        self.click(".win-tb-usb")
        self.menu("Eject USB stick")

    def usb_pull(self, a):
        chk(False, "no way on the screen to pull the stick out")

    def usb_in(self, a):
        win = self.explorer()
        self.nav(win, "This PC")
        self.tap(win.get_by_role("button", name="Plug in the USB stick"))

    # ---- power ----
    def power_on(self, a):
        self.click(".win-power-btn")

    def unlock(self, a):
        self.click(".win-lock")

    def signin(self, a):
        self.q(".win-pin").fill(a["pin"])
        self.harvest()

    def power_menu(self, word):
        self.click(".win-tb-start")
        self.click(".win-power-btn2")
        self.menu(word)
        self.desk.locator(".win-cover").wait_for(state="hidden", timeout=5000)

    def lock(self, a):
        self.key("win+l")

    def sleep(self, a):
        self.power_menu("Sleep")

    def wake(self, a):
        self.click(".win-power-wake")

    def restart(self, a):
        self.power_menu("Restart")

    def shutdown(self, a):
        self.power_menu("Shut down")

    # ---- apps and windows ----
    def open(self, a):
        app, path, page = a["app"], a.get("path"), a.get("page")
        if app == "explorer" and path:
            self.goto(path)
            return
        if app in ("player", "photos") and path:
            win = self.goto(parent(path))
            self.open_item(win.locator('.wf-item[data-key="%s"]' % path))
            return
        if app == "settings" and page:
            self.settings(page)
            return
        if app == "notepad" and path:
            w = self.app_window(app, path)
            if self.q(".win-assist").count() and w:
                self.tap(self.desk.locator(".win-assist-item", has_text=base(path)).first)
                return
            if w:
                self.bring(w)
                return
            if self.on_desktop(path):
                if self.q('.win-icon[data-id="%s"]' % path).count() == 0 or any(x["state"] != "min" for x in self.wins()):
                    self.clear_desktop()
                self.open_item(self.icon(path))
                return
            if any(x["app"] == "explorer" for x in self.wins()):
                win = self.goto(parent(path))
                self.open_item(win.locator('.wf-item[data-key="%s"]' % path))
                return
            self.start()
            self.q(".win-start-search input").fill(base(path)[:-4] if path.endswith(".txt") else base(path))
            self.tap(self.q('.win-start-body [data-key="r:%s"]' % path))
            return
        w = self.app_window(app)
        if w and app == "notepad" and not path:   # a second note: File, New window
            win = self.bring(w)
            self.tap(win.locator(".wf-menu", has_text="File"))
            self.menu("New window")
        elif w and not path:
            self.bring(w)
        else:
            self.launch(app)
        if page and app == "browser":
            box = self.node(self.app_window(app)).locator('[data-key="url"]')
            box.fill(page)
            box.press("Enter")

    def close(self, a):
        w = self.app_window(a["app"]) if a.get("id") is None else [x for x in self.wins() if x["id"] == a["id"]][0]
        win = self.node(w)
        if not win.is_visible() or (PHONE and self.front()["id"] != w["id"]):
            win = self.bring(w)
        elif self.front()["id"] != w["id"]:
            box = win.locator(".win-cap-close").bounding_box()
            top = self.pg.evaluate("([x,y])=>{var e=document.elementFromPoint(x,y);return e&&e.closest('.win-cap-close')?1:0}",
                                   [box["x"] + box["width"] / 2, box["y"] + box["height"] / 2])
            if not top:
                win = self.bring(w)
        self.tap(win.locator(".win-cap-close"))

    def front_(self, a):
        self.bring(self.app_window(a["app"]))

    def min(self, a):
        self.tap(self.bring(self.app_window(a["app"])).locator(".win-cap-min"))

    def max(self, a):
        win = self.bring(self.app_window(a["app"]))
        if PHONE:
            self.tap(win.locator(".win-title-icon"))
            self.menu("Maximize")
        else:
            self.tap(win.locator(".win-cap-max"))

    def restore(self, a):
        w = self.app_window(a["app"])
        if w["state"] == "min":
            self.tap(self.desk.locator('.win-bar [data-app="%s"]' % w["app"]))
            return
        win = self.bring(w)
        if PHONE:
            self.tap(win.locator(".win-title-icon"))
            self.menu("Restore")
        else:
            self.tap(win.locator(".win-cap-max"))

    def snap(self, a):
        to, app = a["to"], a["app"]
        names = {"left": "left half", "right": "right half", "tl": "top left", "tr": "top right", "bl": "bottom left", "br": "bottom right"}
        w = self.app_window(app)
        if self.q(".win-assist").count():
            item = self.desk.locator(".win-assist-item", has_text=self.title(w))
            if item.count() and "choose a window for the " + names[to] in self.q(".win-assist").get_attribute("aria-label").lower():
                self.tap(item.first)
                return
        win = self.bring(w)
        self.tap(win.locator(".win-title-icon"))
        self.menu("Snap layouts", "Snap to " + names[to])

    def show_desktop(self, a):
        self.key("win+d")

    def task_view(self):
        if not self.q(".win-taskview").count():
            self.click(".win-tb-view")

    def desk_new(self, a):
        self.task_view()
        self.click(".win-desknew")
        self.click(".win-tb-view")

    def desk_go(self, a):
        self.task_view()
        self.tap(self.desk.locator(".win-deskgo").nth(a["n"]))

    def desk_name(self, a):
        self.task_view()
        self.tap(self.desk.locator(".win-deskbox").nth(a["n"]).locator('[title^="Rename"]'))
        self.q(".win-dialog input").fill(a["name"])
        self.dialog_button("Rename")
        self.click(".win-tb-view")

    def desk_close(self, a):
        self.task_view()
        self.tap(self.desk.locator(".win-deskbox").nth(a["n"]).locator('[title^="Close"]'))
        self.click(".win-tb-view")

    def desk_move(self, a):
        win = self.bring(self.app_window(a["app"]))
        self.tap(win.locator(".win-title-icon"))
        self.menu("Move to desktop", self.state()["desks"][a["n"]])

    # ---- Notepad and clipboard ----
    def pad(self, w=None):
        win = self.bring(w or self.app_window("notepad"))
        return win.locator("textarea")

    def caret(self, ta, start, end=None):
        self.tap(ta)
        ta.evaluate("(t,a)=>{t.focus();t.setSelectionRange(a[0],a[1]);t.dispatchEvent(new Event('select'))}", [start, start if end is None else end])

    def note_type(self, a):
        ta = self.pad()
        old, new = ta.input_value(), a["text"]
        p = 0
        while p < min(len(old), len(new)) and old[p] == new[p]:
            p += 1
        s = 0
        while s < min(len(old), len(new)) - p and old[-1 - s] == new[-1 - s]:
            s += 1
        self.caret(ta, p, len(old) - s)
        mid = new[p:len(new) - s]
        if mid:
            self.pg.keyboard.type(mid)
        else:
            self.pg.keyboard.press("Delete")
        self.pg.wait_for_timeout(550)   # Notepad sends the typing half a second after the last key
        self.harvest()

    def note_save(self, a):
        self.tap(self.pad())
        self.press("Control+s")

    def note_save_as(self, a):
        win = self.bring(self.app_window("notepad"))
        self.tap(win.locator(".wf-menu", has_text="File"))
        self.menu("Save as")
        self.tap(self.desk.locator('.win-dialog input[type=radio][value="%s"]' % parent(a["path"])))
        name = base(a["path"])
        self.q(".win-dialog .wf-field input").fill(name[:-4] if name.endswith(".txt") else name)
        self.dialog_button("Save")

    def pick_text(self, text):
        notes = [w for w in self.wins("notepad") if text in w["data"]["text"]]
        f = self.front()
        w = f if f in notes else notes[-1]
        ta = self.pad(w)
        i = ta.input_value().index(text)
        self.caret(ta, i, i + len(text))

    def copy_text(self, a):
        if not any(a["text"] in w["data"]["text"] for w in self.wins("notepad")):
            chk(False, "copy_text: the text is in no open Notepad", a["text"])
            return
        back = self.front()
        self.pick_text(a["text"])
        self.press("Control+c")
        if back and back["id"] != self.front()["id"]:   # switch back with the taskbar
            self.bring(back)

    def cut_text(self, a):
        self.pick_text(a["text"])
        self.press("Control+x")

    def paste_text(self, a):
        ta = self.pad()
        at = a.get("at")
        self.caret(ta, len(ta.input_value()) if at is None else at)
        self.press("Control+v")

    def undo(self, a):
        win = self.bring(self.app_window("notepad"))
        self.tap(win.locator(".wf-menu", has_text="Edit"))
        self.menu("Undo")

    def redo(self, a):
        win = self.bring(self.app_window("notepad"))
        self.tap(win.locator(".wf-menu", has_text="Edit"))
        self.menu("Redo")

    def clipboard(self):
        if not self.q(".win-clip").count():
            self.key("win+v")

    def clip_use(self, a):
        self.clipboard()
        text = [i["text"] for i in self.state()["clip"]["items"] if i["id"] == a["id"]][0]
        self.tap(self.desk.locator(".win-clip-use", has_text=text).first)

    def clip_pin(self, a):
        self.clipboard()
        self.tap(self.dk("p:%s" % a["id"]))
        self.key("win+v")

    def clip_clear(self, a):
        self.clipboard()
        self.tap(self.dk("clear", ".win-clip"))

    def voice_type(self, a):
        self.key("win+h")
        self.q(".win-voice-row input").fill(a["text"])
        self.click(".win-voice-row button")

    # ---- panels and Settings ----
    def panel(self, which):
        cls = ".win-panel--" + which
        if not self.q(cls).count():
            self.click(".win-tb-quick" if which == "quick" else ".win-tb-clock")

    def close_panel(self):
        for which, css in (("quick", ".win-tb-quick"), ("notices", ".win-tb-clock")):
            if self.q(".win-panel--" + which).count():
                self.click(css)

    def note_clear(self, a):
        self.panel("notices")
        self.tap(self.dk("n:%s" % a["id"], ".win-panel"))
        self.close_panel()

    def focus_start(self, a):
        self.panel("notices")
        for _ in range(60):
            now = int(self.q(".ws-n-min").inner_text().split()[0])
            if now == a["min"]:
                break
            self.tap(self.dk("n:plus" if now < a["min"] else "n:minus"))
        self.tap(self.dk("n:focus"))
        self.close_panel()

    def focus_stop(self, a):
        self.panel("notices")
        self.tap(self.dk("n:focus"))
        self.close_panel()

    def settings(self, page):
        self.close_panel()
        win = self.show("settings")
        have = self.app_window("settings")["data"].get("page")
        if have == page:
            return win
        bits = page.split("/")
        cat = win.locator('.ws-cat[data-cat="%s"]' % bits[0])
        for _ in range(4):
            if cat.is_visible():
                break
            self.tap(win.locator(".ws-back").first)
        self.tap(cat)
        for i in range(1, len(bits)):
            sub = "/".join(bits[:i + 1])
            self.tap(win.locator('.ws-content [data-key="l:%s"]' % sub).first)
        return win

    def set(self, a):
        k, v = a["key"], a["value"]
        if k in ("volume", "brightness", "mute"):
            self.panel("quick")
            if k == "mute":
                if self.state()["set"]["mute"] != v:
                    self.tap(self.dk("q:mute"))
            else:
                self.slide(self.dk("q:%s" % k), v)
            self.close_panel()
        elif k == "dnd":
            self.panel("notices")
            if self.state()["set"]["dnd"] != v:
                self.tap(self.dk("n:dnd"))
            self.close_panel()
        elif k == "display_mode" and self.state()["set"][k] != v:
            self.key("win+p")
            self.tap(self.dk("pm:%s" % v))
            self.close_panel()
        elif k == "clip_history" and v:
            self.key("win+v")
            self.tap(self.dk("on", ".win-clip"))
            self.key("win+v")
        elif k.startswith("notify_"):
            self.switch(self.settings("system/notifications"), "s:" + k, v)
        elif k == "file_ext":
            chk(False, "set file_ext: no way on the screen")
        elif KEY_PAGE.get(k) == "security":
            win = self.show("security")
            sub = {"firewall": "firewall", "realtime": "virus", "smartscreen": "app"}[k]
            if win.locator('[data-key="home"]').count():
                self.tap(win.locator('[data-key="home"]'))
            self.tap(win.locator('[data-key="s-%s"]' % sub))
            self.switch(win, k, v)
        else:
            win = self.settings(KEY_PAGE[k])
            if k == "accent":
                self.tap(win.locator('[data-key="a:%s"]' % v))
            elif win.locator('[data-key="c:%s"]' % k).count():
                win.locator('[data-key="c:%s"]' % k).select_option(str(v))
                self.harvest()
            elif k == "text_size":
                self.slide(win.locator('[data-key="textsize"]'), v)
                self.tap(win.locator('[data-key="applytext"]'))
            elif win.locator('[data-key="r:%s"]' % k).count():
                self.slide(win.locator('[data-key="r:%s"]' % k), v)
            else:
                self.switch(win, "s:" + k, v)

    def switch(self, win, key, v):
        sw = win.locator('[data-key="%s"]' % key).first
        sw.wait_for(timeout=4000)
        if (sw.get_attribute("aria-checked") == "true") != v:
            self.tap(sw)

    def slide(self, loc, v):
        loc.wait_for(timeout=4000)
        loc.evaluate("(r,v)=>{r.focus();r.value=v;r.dispatchEvent(new Event('input',{bubbles:true}));r.dispatchEvent(new Event('change',{bubbles:true}))}", v)
        self.harvest()

    def magnify(self, a):
        if a["to"] == "off":
            self.key("win+esc")
        else:
            self.set({"key": "magnifier", "value": True})
            self.set({"key": "zoom", "value": a["to"]})

    def narrate(self, a):
        self.key("win+ctrl+enter")

    def perm(self, a):
        win = self.settings("privacy/" + a["what"])
        self.switch(win, "p:" + a.get("app", "all"), a["on"])

    # ---- the other apps ----
    def install(self, a):
        if a.get("from") == "web":
            self.open({"app": "browser", "page": "free-codecs.example"})
            self.tap(self.node(self.app_window("browser")).locator('[data-key="get1"]'))
            return
        win = self.show("store")
        self.tap(win.locator('[data-key="home"]'))
        self.tap(win.locator('[data-key="app-%s"]' % a["app"]))
        self.tap(win.locator('[data-key="install-%s"]' % a["app"]))
        win.locator('[data-key="open-%s"]' % a["app"]).wait_for(timeout=5000)

    def uninstall(self, a):
        win = self.settings("apps/installed")
        self.tap(win.locator('[data-key="m:%s"]' % a["app"]))
        self.menu("Uninstall")
        self.dialog_button("Uninstall")

    def update_app(self, a):
        win = self.show("store")
        self.tap(win.locator('[data-key="dl"]'))
        self.tap(win.locator('[data-key="%s"]' % ("all" if a["app"] == "all" else "up-" + a["app"])))

    def default_app(self, a):
        win = self.settings("apps/default")
        win.locator('[data-key="d:%s"]' % a["ext"]).select_option(a["app"])
        self.harvest()

    def startup(self, a):
        self.switch(self.settings("apps/startup"), "u:" + a["app"], a["on"])

    def pin(self, a):
        self.pinning(a["app"], "Pin to " + ("Start" if a["to"] == "start" else "taskbar"))

    def unpin(self, a):
        self.pinning(a["app"], "Unpin from " + ("Start" if a["from"] == "start" else "taskbar"))

    def pinning(self, app, label):
        if not self.q(".win-start").count():
            self.click(".win-tb-start")
        loc = self.q('.win-start-body [data-app="%s"]' % app)
        if label == "Unpin from Start":
            loc = self.q('.win-start-body [data-key="pin:%s"]' % app)
        elif label == "Pin to Start":
            loc = self.q('.win-start-body [data-key="all:%s"]' % app)
        self.context(loc)
        self.menu(label)
        if self.q(".win-start").count():
            self.click(".win-tb-start")

    def printer_add(self, a):
        win = self.settings("bluetooth/printers")
        if not win.locator('[data-key="b:%s:Add"]' % a["name"]).count():
            self.tap(win.locator('[data-key="b:Add a printer or scanner:Add device"]'))
        self.tap(win.locator('[data-key="b:%s:Add"]' % a["name"]))

    def printer_page(self, name, sub=""):
        win = self.settings("bluetooth/printers")
        self.tap(win.locator('[data-key="l:bluetooth/printers/%s"]' % name))
        if sub:
            self.tap(win.locator('[data-key="l:bluetooth/printers/%s/%s"]' % (name, sub)))
        return win

    def printer_default(self, a):
        win = self.printer_page(a["name"])
        self.tap(win.locator('.ws-content button', has_text="Set as default").first)

    def queue(self, a, key):
        job = [j for j in self.state()["dev"]["queue"] if j["id"] == a["id"]][0]
        win = self.printer_page(job["printer"], "queue")
        self.tap(win.locator('[data-key="%s:%s"]' % (key, a["id"])))

    def queue_cancel(self, a):
        self.queue(a, "qc")

    def queue_pause(self, a):
        self.queue(a, "qp")

    def queue_resume(self, a):
        self.queue(a, "qp")

    def print(self, a):
        w = self.app_window("notepad", a["file"])
        if not w:
            self.open({"app": "notepad", "path": a["file"]})
            w = self.app_window("notepad", a["file"])
        win = self.bring(w)
        self.tap(win.locator(".wf-menu", has_text="File"))
        self.menu("Print")
        dlg = self.q(".win-dialog")
        if a.get("printer"):
            dlg.get_by_label("Printer").select_option(a["printer"])
        if a.get("copies"):
            dlg.get_by_label("Copies").fill(str(a["copies"]))
        if a.get("orient"):
            dlg.get_by_label("Orientation").select_option(a["orient"])
        self.dialog_button("Print")

    def bt_pair(self, a):
        win = self.settings("bluetooth/devices")
        self.switch(win, "s:bluetooth", True)
        pair = win.locator('[data-key="b:%s:Pair"]' % a["name"])
        if not pair.count():
            self.tap(win.locator('[data-key="b:Add a Bluetooth device:Add device"]'))
        self.tap(pair)

    def bt_remove(self, a):
        self.tap(self.settings("bluetooth/devices").locator('[data-key="b:%s:Remove"]' % a["name"]))
        self.dialog_button("Yes")

    def wifi_join(self, a):
        self.panel("quick")
        self.tap(self.dk("q:wifi:more"))
        self.tap(self.dk("n:%s" % a["name"]))
        if a.get("pass"):
            self.q('[data-key="pw:%s"]' % a["name"]).fill(a["pass"])
            self.tap(self.dk("join"))
        self.close_panel()

    def wifi_leave(self, a):
        self.panel("quick")
        self.tap(self.dk("q:wifi:more"))
        self.tap(self.dk("dis"))
        self.close_panel()

    def snip(self, a):
        win = self.show("snip")
        win.locator('[data-key="mode"]').select_option(a["mode"])
        self.tap(win.locator('[data-key="new"]'))
        if a["mode"] == "window":
            over = self.desk.locator(".wa-over-win")
            want = a.get("of")
            if want:
                over = self.desk.locator('.wa-over-win[aria-label*="%s"]' % APP_NAMES.get(want, want))
            box = over.last
            self.tap(box)   # the middle of the window on the overlay
        elif a["mode"] in ("rect", "free"):
            r = self.desk.bounding_box()
            self.pg.mouse.move(r["x"] + 60, r["y"] + 60)
            self.pg.mouse.down()
            self.pg.mouse.move(r["x"] + 260, r["y"] + 100, steps=4)
            self.pg.mouse.move(r["x"] + 200, r["y"] + 220, steps=4)
            self.pg.mouse.up()

    def snip_mark(self, a):
        self.tap(self.show("snip").locator('[data-key="pen"]'))

    def snip_save(self, a):
        win = self.show("snip")
        self.tap(win.locator('[data-key="saveas"]'))
        self.tap(self.desk.locator('.win-dialog input[type=radio][value="%s"]' % parent(a["path"])))
        self.q(".win-dialog .wf-field input").fill(base(a["path"]))
        self.dialog_button("Save")

    def print_screen(self, a):
        self.key("prtscn")

    def pin_set(self, a):
        self.tap(self.settings("accounts/signin").locator('[data-key="b:PIN (Windows Hello):Change PIN"]'))
        boxes = self.desk.locator(".win-dialog input")
        boxes.nth(0).fill(a["pin"])
        boxes.nth(1).fill(a["pin"])
        self.dialog_button("OK")

    def account_add(self, a):
        self.tap(self.settings("accounts/others").locator('[data-key="b:Add other user:Add account"]'))
        self.q(".win-dialog input").fill(a["name"])
        self.q(".win-dialog select").select_option(a["kind"])
        self.dialog_button("Add")

    def account_kind(self, a):
        self.tap(self.settings("accounts/others").locator('[data-key="k:%s"]' % a["name"]))
        self.tap(self.desk.locator('.win-dialog input[value="%s"]' % a["kind"]))
        self.dialog_button("OK")

    def account_remove(self, a):
        self.tap(self.settings("accounts/others").locator('[data-key="x:%s"]' % a["name"]))
        self.dialog_button("Delete account and data")

    def update_button(self):
        win = self.settings("update")
        self.tap(win.locator('[data-key="upd"]'))
        return win

    def update_check(self, a):
        self.update_button()
        self.desk.locator(".ws-spin").wait_for(state="detached", timeout=5000)

    def update_install(self, a):
        self.update_button()

    def update_resume(self, a):
        self.update_button()

    def update_pause(self, a):
        win = self.settings("update")
        win.locator('[data-key="weeks"]').select_option(str(a["weeks"]))
        self.tap(win.locator('[data-key="pause"]'))

    def security(self):
        win = self.show("security")
        if not win.locator('[data-key="quick"], [data-key="options"]').count():
            if win.locator('[data-key="home"]').count():
                self.tap(win.locator('[data-key="home"]'))
            self.tap(win.locator('[data-key="s-virus"]'))
        return win

    def scan(self, a):
        win = self.security()
        if a["kind"] == "quick":
            self.tap(win.locator('[data-key="quick"]'))
        else:
            if not win.locator('[data-key="scannow"]').count():
                self.tap(win.locator('[data-key="options"]'))
            self.tap(win.locator('[data-key="k-%s"]' % a["kind"]))
            self.tap(win.locator('[data-key="scannow"]'))
        if a["kind"] == "offline":
            self.dialog_button("Scan")
            self.desk.locator(".win-cover").wait_for(state="hidden", timeout=5000)
        else:
            win.locator('[data-key="quick"]').wait_for(timeout=6000)

    def threat_remove(self, a):
        self.tap(self.security().locator('[data-key="rm-%s"]' % a["name"]))

    def mail(self, i, key=None):
        win = self.show("mail")
        self.tap(win.locator('[data-key="m-%s"]' % i))
        if key:
            self.tap(win.locator('[data-key="%s"]' % key))

    def mail_open(self, a):
        self.mail(a["id"])

    def mail_link(self, a):
        self.mail(a["id"], "link")
        if PHONE:
            w = self.app_window("mail")
            if not any(e[0] == "mail_link" for e in self.state()["log"]):
                self.tap(self.bring(w).locator('[data-key="link"]'))

    def mail_delete(self, a):
        self.mail(a["id"], "del")

    def mail_report(self, a):
        self.mail(a["id"], "rep")

    def end_task(self, a):
        if not self.app_window("taskmgr"):
            self.key("ctrl+shift+esc")
        win = self.show("taskmgr")
        self.tap(win.locator('[data-key="processes"]'))
        self.tap(win.locator('[data-key="p-%s"]' % a["name"]))
        self.tap(win.locator('[data-key="end"]'))

    def cleanup(self, a):
        win = self.settings("system/storage/temp")
        for k in ("downloads", "recycle", "temp", "thumbs"):
            box = win.locator('[data-key="t:%s"]' % k)
            if box.is_checked() != (k in a["items"]):
                self.tap(box)
        self.tap(win.locator('[data-key="b:Remove the ticked files:Remove files"]'))
        self.dialog_button("Continue")

    def router_restart(self, a):
        self.tap(self.settings("network/wifi").locator('[data-key="b:Turn the router off and on again:Restart router"]'))

    def troubleshoot(self, a):
        names = {"network": "Network and internet", "audio": "Audio", "printer": "Printer", "bluetooth": "Bluetooth", "windows_update": "Windows Update"}
        self.tap(self.settings("system/troubleshoot").locator('[data-key="b:%s:Run"]' % names[a["what"]]))

    def backup_run(self, a):
        win = self.show("backup")
        self.tap(win.locator('[data-key="back"]'))
        for f in ("Desktop", "Documents", "Pictures", "Videos", "Music"):
            self.switch(win, "f-" + f, f in a["folders"])
        self.tap(win.locator('[data-key="run"]'))
        win.locator('[data-key="run"]').wait_for(timeout=5000)

    def backup_drive(self, a):
        self.tap(self.show("backup").locator('[data-key="drive"]'))

    def restore_file(self, a):
        win = self.show("backup")
        self.tap(win.locator('[data-key="restore"]'))
        self.tap(win.locator('[data-key="r-%s"]' % a["path"]))

    def point_make(self, a):
        win = self.settings("system/recovery")
        self.tap(win.locator('[data-key="b:Make a restore point now:Create"]'))
        self.q(".win-dialog input").fill(a["name"])
        self.dialog_button("Create")

    def point_use(self, a):
        self.tap(self.settings("system/recovery").locator('[data-key="b:%s:Restore"]' % a["name"]))
        self.dialog_button("Restore")
        self.desk.locator(".win-cover").wait_for(state="hidden", timeout=5000)

    def reset_pc(self, a):
        self.tap(self.settings("system/recovery").locator('[data-key="b:Reset this PC:Reset PC"]'))
        self.tap(self.desk.locator('.win-dialog input[value="%s"]' % ("keep" if a["keep"] else "all")))
        self.dialog_button("Next")
        self.dialog_button("Reset" if a["keep"] else "Delete everything and reset")
        self.desk.locator(".win-cover").wait_for(state="hidden", timeout=5000)

    def switch_(self, a):
        self.key("alt+tab")
        self.press("Enter")

    def do(self, name, args):
        if name == "key":
            self.key(args["combo"])
            return
        fn = getattr(self, {"front": "front_", "switch": "switch_"}.get(name, name), None)
        if fn is None:
            raise RuntimeError("the test has no way to do " + name)
        fn(args)


def show_step(pg, i):
    """Puts step i on the screen, as the lesson player would."""
    pg.evaluate("i=>{document.querySelectorAll('[data-pc-step]').forEach((s,k)=>s.classList.toggle('is-current',k===i))}", i)


HIDE = ".site-header{display:none!important} html{scroll-behavior:auto!important}"
SHOW = "document.querySelectorAll('[data-pc-step]').forEach(s=>s.classList.add('is-current'));document.querySelectorAll('details').forEach(d=>d.open=true)"


def context(browser, **kw):
    if PHONE:
        kw = dict(dict(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True), **kw)
    else:
        kw = dict(dict(viewport={"width": 1280, "height": 960}), **kw)
    ctx = browser.new_context(**kw)
    ctx.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url or r.request.url.startswith(("data:", "blob:")) else r.abort())
    return ctx


def watch(pg, label):
    pg.on("pageerror", lambda e: errs.append(label + " page error: " + str(e)))
    pg.on("console", lambda m: m.type == "error" and "ERR_FAILED" not in m.text and "'POST'" not in m.text and errs.append(label + " console: " + m.text))


def tasks_and_tries(browser):
    tasks = tries = passed = 0
    for num, les in LESSONS:
        if WANT and num not in WANT:
            continue
        codes = [i for i, s in enumerate(les["steps"]) if s["type"] == "code"]
        if PHONE and num > 4:
            codes = codes[:1]
        ctx = context(browser)
        pg = ctx.new_page()
        watch(pg, les["id"])
        pg.goto(B + les["id"] + ".html")
        pg.add_style_tag(content=HIDE)
        cdp = ctx.new_cdp_session(pg) if PHONE else None
        for i, step in enumerate(les["steps"]):
            if step["type"] == "learn" and step.get("win") is not None:
                show_step(pg, i)
                el = pg.locator("[data-pc-step]").nth(i)
                btn = el.get_by_role("button", name="Open the practice desktop")
                if chk(btn.count() == 1, les["id"], i, "no Open the practice desktop button"):
                    before = len(errs)
                    btn.click()
                    el.locator(".win-desk").wait_for(timeout=4000)
                    chk(len(errs) == before, les["id"], i, "script error on opening", errs[before:])
                    tries += 1
                    seen.update(el.locator(".win-desk").evaluate("d=>[...d.querySelectorAll('[aria-label],[title]')].map(e=>e.getAttribute('aria-label')||e.title).concat(d.innerText.split('\\n'))"))
            if i not in codes:
                continue
            tasks += 1
            tag = "%s step %d (%s)" % (les["id"], i, step["title"])
            show_step(pg, i)
            box = pg.locator("[data-pc-step]").nth(i).locator("[data-pc-task]")
            box.locator(".pc-submit").click()
            chk("Not yet" in box.locator(".pc-result").inner_text(), tag, "Submit passed before anything was done")
            d = Driver(pg, box, cdp)
            d.desk.scroll_into_view_if_needed()
            d.harvest()
            ok = True
            for name, args in step["win"]["do"]:
                try:
                    d.do(name, dict(args))
                except Exception as e:   # no way through the screen, or the test is wrong: look at it
                    ok = False
                    chk(False, tag, "could not do", name, json.dumps(args), "::", str(e).split("\n")[0][:160], "|", " ".join(x.strip() for x in str(e).split("\n")[1:4])[:200])
                    if SHOTS:
                        d.root.screenshot(path="%s/%s-%d.png" % (SHOTS, les["id"], i))
                    break
            if ok:
                pg.wait_for_timeout(60)
                box.locator(".pc-submit").click()
                good = "is-pass" in box.locator(".pc-result").get_attribute("class")
                if chk(good, tag, "Submit after the solution:", box.locator("[data-pc-check].is-fail").all_inner_texts()):
                    passed += 1
                elif SHOTS:
                    d.root.screenshot(path="%s/%s-%d.png" % (SHOTS, les["id"], i))
        ctx.close()
    print("practice desktops opened", tries, "tasks", tasks, "passed through the screen", passed, flush=True)


def labels():
    """Names in the solution lines and in <strong> of tasks and tries that were never met on a screen: for a person to look at."""
    have = " | ".join(re.sub(r"\s+", " ", t).strip().lower() for t in seen)
    have += " | " + " | ".join(a.lower() for a in APP_NAMES.values())
    doubt = {}
    for num, les in LESSONS:
        if WANT and num not in WANT:
            continue
        for i, s in enumerate(les["steps"]):
            if s["type"] == "code":
                text = s["html"] + " ".join(s.get("solution", []))
            elif s.get("win") is not None:
                text = " ".join(re.findall(r"<ol.*?</ol>", s["html"], re.S))
            else:
                continue
            names = re.findall(r"<strong>(.*?)</strong>", text, re.S)
            if s["type"] == "code":   # capitalised names after the words of an action
                for line in s.get("solution", []):
                    names += re.findall(r"(?:Click|Press|Choose|Open|Switch on|Switch off|Select) ((?:[A-Z][\w'&+-]*)(?: (?:all|to|[A-Z][\w'&+-]*))*)", line)
            for name in names:
                t = re.sub(r"<.*?>", "", name).strip(" .,:").lower()
                if t and t not in have:
                    doubt.setdefault(t, "%s step %d" % (les["id"], i))
    print("labels to look at (%d):" % len(doubt), "; ".join("%s [%s]" % (k, v) for k, v in sorted(doubt.items())))


def widths(browser):
    ids = ["index"] + [l["id"] for num, l in LESSONS if not WANT or num in WANT]
    for scheme in ("light", "dark"):
        ctx = browser.new_context(viewport={"width": 1280, "height": 900}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('fixwise-theme','%s')" % scheme)
        ctx.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url or r.request.url.startswith("data:") else r.abort())
        pg = ctx.new_page()
        watch(pg, scheme)
        for i in ids:
            pg.set_viewport_size({"width": 1280, "height": 900})
            pg.goto(B + i + ".html")
            pg.evaluate(SHOW)
            if scheme == "light":
                broken = pg.evaluate("async()=>{var o=[];for(const i of document.querySelectorAll('img[src]')){i.loading='eager';await i.decode().catch(()=>0);if(!i.naturalWidth)o.push(i.getAttribute('src'))}return o}")
                chk(not broken, i, "pictures that do not load", broken)
            while pg.locator("[data-pc-try] .pc-try").count():
                pg.locator("[data-pc-try] .pc-try").first.click()
            for w in (320, 390, 768, 1024, 1280):
                pg.set_viewport_size({"width": w, "height": 900})
                over = pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
                chk(over <= 0, scheme, i, w, "sideways scroll", over)
        ctx.close()
    ctx = context(browser)
    pg = ctx.new_page()
    last = LESSONS[-1][1]["id"]
    pg.goto(B + last + ".html")
    chk(pg.locator("[data-lc-cert-box]").count() == 1, "certificate box on", last)
    ctx.close()


def progress(browser):
    """Finishes one lesson with the player (tasks by "Do it on my practice PC"), reloads, and looks for the saved work."""
    les = next(l for num, l in LESSONS if any(s["type"] == "code" for s in l["steps"]) and (not WANT or num in WANT))
    ctx = context(browser)
    pg = ctx.new_page()
    watch(pg, "progress")
    pg.goto(B + les["id"] + ".html")
    pg.add_style_tag(content=HIDE)
    states = []
    for i, s in enumerate(les["steps"]):
        el = pg.locator("[data-pc-step].is-current")
        if s["type"] == "quiz":
            answer = el.locator("[data-pc-quiz]").get_attribute("data-answer")
            el.locator('input[value="%s"]' % answer).check()
            el.get_by_role("button", name="Check", exact=True).click()
        elif s["type"] == "fill":
            for word in el.locator("[data-pc-fill]").evaluate("f=>JSON.parse(f.getAttribute('data-answers')||'[]')"):
                el.locator(".pc-word:not([disabled])", has_text=word).first.click()
            el.get_by_role("button", name="Check").click()
        elif s["type"] == "code":
            el.locator(".pc-submit").click()
            while el.get_by_role("button", name="Show the next step").count():
                el.get_by_role("button", name="Show the next step").click()
            el.get_by_role("button", name="Do it on my practice PC").click()
            el.locator(".pc-submit").click()
            chk("is-pass" in el.locator(".pc-result").get_attribute("class"), les["id"], i, "Do it on my practice PC then Submit",
                el.locator("[data-pc-check].is-fail").all_inner_texts())
            states.append(el.locator("[data-pc-task]").evaluate("b=>b.wdPage.get()"))
        nxt = pg.locator(".pc-continue")
        if not chk(nxt.is_enabled(), les["id"], i, "Continue stays locked"):
            ctx.close()
            return
        nxt.click()
    chk(pg.locator("[data-pc-done]").is_visible(), les["id"], "lesson did not finish")
    pg.reload()
    boxes = pg.locator("[data-pc-task]")
    for k, saved in enumerate(states):
        chk(boxes.nth(k).evaluate("b=>b.wdPage.get()") == saved, les["id"], "saved work", k, "did not come back")
    chk(pg.evaluate("id=>Object.keys(localStorage).some(k=>(localStorage[k]||'').includes('\"'+id+'\":true'))", les["id"]), les["id"], "not marked done")
    ctx.close()


def extras(browser):
    """The ejected USB stick can be plugged in again; a paused player shows no film words in the captions."""
    ctx = context(browser)
    pg = ctx.new_page()
    watch(pg, "extras")
    les = next((l for num, l in LESSONS if l["id"] == "windows-usb-sticks"), None)
    if les:
        pg.goto(B + les["id"] + ".html")
        pg.add_style_tag(content=HIDE)
        i = next(k for k, s in enumerate(les["steps"]) if s["type"] == "code")
        show_step(pg, i)
        d = Driver(pg, pg.locator("[data-pc-step]").nth(i).locator("[data-pc-task]"), ctx.new_cdp_session(pg) if PHONE else None)
        d.usb_eject({})
        chk(not d.state()["dev"]["usb"], "eject")
        d.usb_in({})
        chk(d.state()["dev"]["usb"] and "USB" in d.state()["fs"], "plug the USB stick in again")
        d.open({"app": "player"})
        d.set({"key": "captions", "value": True})
        words = d.desk.locator(".ws-fx-captions .ws-fx-text")
        chk("Play something" in words.inner_text(), "captions while the player is paused:", words.inner_text())
        d.tap(d.show("player").locator('[data-key="play"]'))
        pg.wait_for_timeout(700)
        chk("Play something" not in words.inner_text(), "captions while playing:", words.inner_text())
        d.tap(d.show("player").locator('[data-key="play"]'))
        pg.wait_for_timeout(100)
        chk("Play something" in words.inner_text(), "captions after Pause:", words.inner_text())
        # a button in Settings opens another app: Settings must stay behind
        win = d.settings("privacy")
        d.tap(win.locator('[data-key="b:Windows Security:Open Windows Security"]'))
        chk(d.front()["app"] == "security", "Settings stayed in front of Windows Security")
    ctx.close()


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
    srv = Server(("127.0.0.1", PORT), functools.partial(Quiet, directory=ROOT + "/build"))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None, args=["--no-sandbox"])
        tasks_and_tries(b)
        labels()
        if not WANT or 5 in WANT:
            extras(b)
        if not PHONE:
            progress(b)
            if PAGES_TOO:
                widths(b)
        b.close()
    srv.shutdown()
    chk(not errs, "script errors", errs[:6])
    print("checks", n, "bad", bad)
