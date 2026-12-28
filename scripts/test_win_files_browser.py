#!/usr/bin/env python3
"""Browser test of the Windows 11 practice PC file apps (js/win-files.js, css/win-files.css): File Explorer, Notepad,
Recycle Bin, Photos and the extra desktop icon items. Serves the repo on port 8772 with its own small test page and works
by mouse, touch and keyboard at several widths in both practice themes.
Run: python3 scripts/test_win_files_browser.py [--shots DIR]"""
import functools, http.server, json, os, re, socketserver, sys, threading, urllib.parse
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8772
SHOTS = sys.argv[sys.argv.index("--shots") + 1] if "--shots" in sys.argv else None
PAGE = r"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>files test</title>
<link rel="stylesheet" href="/css/styles.css"><link rel="stylesheet" href="/css/win-course.css"><link rel="stylesheet" href="/css/win-files.css">
<style>body{margin:0;padding:8px}.lesson{width:100%;max-width:900px;margin:0 auto}</style></head><body>
<div class="lesson"><div id="mount"></div></div>
<script src="/js/win-run.js"></script><script src="/js/win-icons.js"></script><script src="/js/win-course.js"></script><script src="/js/win-files.js"></script>
<script>
var q = new URLSearchParams(location.search);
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
        if self.path.startswith("/files-test.html"):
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
        print("FAIL", name, flush=True)


def url(win=None):
    return "http://127.0.0.1:%d/files-test.html?%s" % (PORT, urllib.parse.urlencode({"win": json.dumps(win or {})}))


def new_page(browser, **kw):
    page = browser.new_page(**kw)
    page.set_default_timeout(4000)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "favicon" not in m.text and "404" not in m.text and errors.append(m.text))
    return page


def S(page, expr):
    return page.evaluate("(function(){var s=ed.ui.pc.s; return %s;})()" % expr)


def has(page, path):
    return S(page, "!!s.fs[%s]" % json.dumps(path))


def path_now(page):
    return S(page, "(function(w){return w.data.tabs[w.data.tab]})(s.wins.filter(w=>w.app==='explorer').pop())")


def ex(win=None, path="Documents", **more):
    o = {"open": [["explorer", {"path": path}]], "do": []}
    o.update(more)
    if win:
        o.update(win)
    return url(o)


def item(page, key):
    return page.locator(".wf-item[data-key='%s']" % key)


def menu(page, *labels):
    for t in labels:
        page.locator(".win-menu-item", has=page.locator(".win-lab", has_text=re.compile("^" + re.escape(t)))).first.click()


def cmd(page, name):
    page.locator(".win-window.is-front :is(.wf-cmd, .wf-addr, .wf-tabs, .wf-stage) [title='%s']" % name).first.click()


def dlg(page, label):
    page.locator(".win-dialog button", has_text=label).last.click()


def shot(page, name):
    if SHOTS:
        page.locator(".win-desk").screenshot(path=os.path.join(SHOTS, name + ".png"))


def drag(page, src, dst, ctrl=False):
    dst.scroll_into_view_if_needed()
    a, b = src.bounding_box(), dst.bounding_box()
    page.mouse.move(a["x"] + 40, a["y"] + a["height"] / 2)
    page.mouse.down()
    if ctrl:
        page.keyboard.down("Control")
    page.mouse.move(b["x"] + 30, b["y"] + b["height"] / 2, steps=8)
    page.mouse.up()
    if ctrl:
        page.keyboard.up("Control")
    page.wait_for_timeout(30)


def mouse(browser):
    page = new_page(browser, viewport={"width": 1024, "height": 800})
    page.goto(ex())
    check(item(page, "Documents/Rota.txt").count() == 1, "explorer lists Documents")
    shot(page, "explorer")
    # new folder and text document
    cmd(page, "New"); menu(page, "Folder")
    page.keyboard.type("Films"); page.keyboard.press("Enter")
    check(has(page, "Documents/Films"), "new folder with a name")
    cmd(page, "New"); menu(page, "Text Document")
    sel = page.evaluate("[document.activeElement.value, document.activeElement.selectionStart, document.activeElement.selectionEnd]")
    check(sel[1] == 0 and sel[2] == len(sel[0]), "rename box chooses the name")
    page.keyboard.type("Times"); page.keyboard.press("Enter")
    check(has(page, "Documents/Times.txt"), "new text document")
    # select, cut, paste, moving around
    item(page, "Documents/Rota.txt").click()
    item(page, "Documents/Times.txt").click(modifiers=["Control"])
    check("2 items selected" in page.inner_text(".wf-status"), "ctrl click selects two")
    cmd(page, "Cut")
    item(page, "Documents/Films").dblclick()
    check(path_now(page) == "Documents/Films", "double-click opens a folder")
    cmd(page, "Paste")
    check(has(page, "Documents/Films/Rota.txt") and has(page, "Documents/Films/Times.txt"), "cut and paste")
    cmd(page, "Back"); check(path_now(page) == "Documents", "back")
    cmd(page, "Forward"); check(path_now(page) == "Documents/Films", "forward")
    cmd(page, "Up"); check(path_now(page) == "Documents", "up")
    page.locator(".wf-crumb", has_text="This PC").click(); check(path_now(page) == "This PC", "address bar part")
    page.locator(".wf-navitem", has_text="Documents").click(); check(path_now(page) == "Documents", "navigation pane")
    cmd(page, "Refresh")
    # copy, paste, rename, delete, undo
    item(page, "Documents/Snack list.txt").click()
    cmd(page, "Copy"); cmd(page, "Paste")
    check(has(page, "Documents/Snack list - Copy.txt"), "copy in the same folder")
    item(page, "Documents/Snack list - Copy.txt").click()
    cmd(page, "Rename"); page.keyboard.type("Shopping"); page.keyboard.press("Enter")
    check(has(page, "Documents/Shopping.txt"), "rename keeps the hidden ending")
    item(page, "Documents/Shopping.txt").click()
    cmd(page, "Delete")
    check(S(page, "s.bin.length") == 1 and not has(page, "Documents/Shopping.txt"), "delete goes to the bin")
    cmd(page, "See more"); menu(page, "Undo")
    check(has(page, "Documents/Shopping.txt"), "undo delete")
    item(page, "Documents/Shopping.txt").click()
    item(page, "Documents/Snack list.txt").click(modifiers=["Shift"])
    check(page.locator(".wf-item[aria-selected=true]").count() == 2, "shift click selects a run")
    # sort, group, views
    cmd(page, "Sort"); menu(page, "Date modified")
    cmd(page, "Sort"); menu(page, "Descending")
    w = S(page, "s.wins[0].data")
    check(w["sort"] == "date" and w["desc"], "sort menu")
    page.locator(".wf-head [data-by=name]").click()
    check(S(page, "s.wins[0].data.sort") == "name", "heading click sorts")
    page.locator(".wf-head [data-by=name]").click()
    check(S(page, "s.wins[0].data.desc"), "heading click turns the order")
    page.locator(".wf-head [data-by=name]").click()
    cmd(page, "Sort"); menu(page, "Group by", "Type")
    check(page.locator(".wf-group").count() > 1, "group by type")
    shot(page, "grouped")
    cmd(page, "Sort"); menu(page, "Group by", "(None)")
    for mode, label in [("xl", "Extra large icons"), ("large", "Large icons"), ("medium", "Medium icons"), ("small", "Small icons"), ("list", "List"), ("tiles", "Tiles"), ("details", "Details")]:
        cmd(page, "View"); menu(page, label)
        check(S(page, "s.wins[0].data.view") == mode and page.locator(".wf-list--" + mode).count() == 1, "view " + label)
        if mode in ("medium", "tiles"):
            shot(page, "view-" + mode)
    # zip, look inside, extract
    item(page, "Documents/Letters").click(button="right")
    shot(page, "menu-folder")
    menu(page, "Compress to ZIP file")
    page.keyboard.press("Enter")
    check(has(page, "Documents/Letters.zip"), "compress")
    item(page, "Documents/Letters.zip").dblclick()
    check(path_now(page) == "Documents/Letters.zip", "look inside a zip")
    item(page, "zip:Letters").dblclick()
    check(item(page, "zip:Letters/Thank you.txt").count() == 1, "folder inside a zip")
    cmd(page, "Up"); check(item(page, "zip:Letters").count() == 1, "up inside a zip")
    cmd(page, "Extract all")
    page.locator(".win-dialog input[type=text]").fill("Documents/Unzipped")
    shot(page, "extract")
    dlg(page, "Extract")
    page.wait_for_timeout(50)
    check(has(page, "Documents/Unzipped/Letters/Thank you.txt") and path_now(page) == "Documents/Unzipped", "extract all")
    cmd(page, "Back"); cmd(page, "Back")
    check(path_now(page) == "Documents", "back to Documents")
    item(page, "Documents/Letters.zip").click()
    cmd(page, "Extract all"); dlg(page, "Browse")
    page.locator(".wf-pick-row", has_text="Pictures").click(); dlg(page, "Select folder"); page.wait_for_timeout(50)
    check(page.locator(".win-dialog input[type=text]").input_value() == "Pictures/Letters", "browse for the folder")
    dlg(page, "Cancel")
    # properties, details pane, search, tabs
    item(page, "Documents/Rota.txt" if has(page, "Documents/Rota.txt") else "Documents/Snack list.txt").click(button="right")
    menu(page, "Properties")
    check("Text Document" in page.inner_text(".win-dialog"), "properties")
    dlg(page, "OK")
    cmd(page, "Details")
    item(page, "Documents/Snack list.txt").click()
    check("Snacks to order" in page.inner_text(".wf-pane"), "details pane")
    shot(page, "details-pane")
    cmd(page, "Details")
    page.fill(".wf-search input", "thank"); page.press(".wf-search input", "Enter")
    check(page.locator(".wf-item").count() >= 2 and "Documents > Letters" in page.inner_text(".wf-list"), "search shows the place")
    shot(page, "search")
    page.press(".wf-search input", "Escape")
    check(not S(page, "s.wins[0].data.search"), "Esc clears the search")
    cmd(page, "New tab")
    check(S(page, "s.wins[0].data.tabs.length") == 2 and path_now(page) == "Home", "new tab")
    shot(page, "home")
    page.locator(".wf-tab-go").first.click(); check(path_now(page) == "Documents", "switch tab")
    page.locator(".wf-tab-x").nth(1).click(); check(S(page, "s.wins[0].data.tabs.length") == 1, "close tab")
    # empty space menu
    box = page.locator(".wf-main").bounding_box()
    page.mouse.click(box["x"] + box["width"] - 30, box["y"] + box["height"] - 8, button="right")
    check("Customize menu" in page.inner_text(".win-menu") and "Group by" in page.inner_text(".win-menu"), "empty space menu")
    menu(page, "New", "Folder"); page.keyboard.press("Enter")
    check(has(page, "Documents/New folder"), "new from empty space")
    # drag: move, copy with Ctrl
    drag(page, item(page, "Documents/Snack list.txt"), item(page, "Documents/New folder"))
    check(has(page, "Documents/New folder/Snack list.txt") and not has(page, "Documents/Snack list.txt"), "drag moves")
    drag(page, item(page, "Documents/Shopping.txt"), item(page, "Documents/New folder"), ctrl=True)
    check(has(page, "Documents/New folder/Shopping.txt") and has(page, "Documents/Shopping.txt"), "ctrl drag copies")
    drag(page, item(page, "Documents/Shopping.txt"), page.locator(".wf-navitem", has_text="Music"))
    check(has(page, "Music/Shopping.txt"), "drag to the navigation pane")

    # USB
    page.goto(ex(files={"USB/Old.txt": "x"}))
    drag(page, item(page, "Documents/Rota.txt"), page.locator(".wf-navitem", has_text="USB Drive"))
    check(has(page, "USB/Rota.txt") and has(page, "Documents/Rota.txt"), "drag to USB copies")
    page.locator(".wf-navitem", has_text="USB Drive").click()
    item(page, "USB/Old.txt").click(); cmd(page, "Delete")
    check("for good" in page.inner_text(".win-dialog"), "USB delete warns")
    dlg(page, "Yes"); page.wait_for_timeout(30)
    check(not has(page, "USB/Old.txt"), "USB delete")
    page.click(".wf-eject")
    check(not S(page, "s.dev.usb") and path_now(page) == "Home", "eject")
    # OneDrive
    page.goto(ex(path="OneDrive"))
    check(page.locator(".wf-col-od [title='Online only'], .wf-col-od[title='Online only']").count() == 1, "online only icon")
    shot(page, "onedrive")
    item(page, "OneDrive/Prices.txt").click(button="right"); menu(page, "Always keep on this device")
    check(S(page, "s.fs['OneDrive/Prices.txt'].od") == "always", "always keep")
    item(page, "OneDrive/Prices.txt").click(button="right"); menu(page, "Free up space")
    check(S(page, "s.fs['OneDrive/Prices.txt'].od") == "online", "free up space")

    # Notepad
    page.goto(url({"open": [["notepad", {"path": "Documents/Rota.txt"}]]}))
    ta = page.locator(".wf-np-text")
    ta.click(); page.keyboard.press("Control+End"); page.keyboard.type("Sunday: Riley")
    check("Not saved" in page.inner_text(".wf-np .wf-status"), "not saved mark")
    page.wait_for_timeout(700)
    check("Sunday: Riley" in S(page, "s.wins[0].data.text"), "typing reaches the PC")
    check(page.inner_text(".win-title-text").startswith("*"), "star in the title")
    page.keyboard.press("Control+s")
    check("Sunday: Riley" in S(page, "s.fs['Documents/Rota.txt'].t"), "Ctrl+S saves")
    page.keyboard.type(" Z")
    page.click(".win-cap-close")
    check("save changes" in page.inner_text(".win-dialog"), "close asks to save")
    dlg(page, "Cancel")
    check(S(page, "s.wins.length") == 1, "cancel keeps it open")
    page.click(".win-cap-close"); dlg(page, "Don't save")
    check(S(page, "s.wins.length") == 0 and not S(page, "s.fs['Documents/Rota.txt'].t").endswith(" Z"), "don't save")

    page.goto(url({"open": ["notepad"]}))
    ta = page.locator(".wf-np-text")
    ta.click(); page.keyboard.type("popcorn and lemonade")
    for _ in range(8):
        page.keyboard.press("Shift+ArrowLeft")
    page.keyboard.press("Control+c")
    check(S(page, "s.clip.now && s.clip.now.text") == "lemonade", "Ctrl+C fills the practice clipboard")
    page.keyboard.press("End"); page.keyboard.press("Control+v")
    check(ta.input_value() == "popcorn and lemonadelemonade", "Ctrl+V pastes the practice clipboard")
    page.keyboard.press("Control+z")
    check(ta.input_value() == "popcorn and lemonade", "Ctrl+Z")
    page.locator(".wf-menu", has_text="Edit").click(); menu(page, "Redo")
    check(ta.input_value() == "popcorn and lemonadelemonade", "Redo from the menu")
    page.keyboard.press("Control+a"); page.locator(".wf-menu", has_text="Edit").click(); menu(page, "Cut")
    check(ta.input_value() == "" and S(page, "s.clip.now.text").startswith("popcorn"), "cut from the menu")
    page.locator(".wf-menu", has_text="Edit").click(); menu(page, "Paste")
    check(ta.input_value() == "popcorn and lemonadelemonade", "paste from the menu")
    page.locator(".wf-menu", has_text="File").click(); menu(page, "Save")
    shot(page, "saveas")
    page.locator(".win-dialog .wf-field input").fill("Order")
    page.locator(".wf-pick-row", has_text="Desktop").click(); dlg(page, "Save")
    check(has(page, "Desktop/Order.txt"), "save as with folder and name")
    check("1 line, 28 characters" in page.inner_text(".wf-np .wf-status"), "status counts")
    ta.click(); page.keyboard.press("Control+Shift+s")
    page.locator(".win-dialog .wf-field input").fill("Welcome.txt"); dlg(page, "Save"); page.wait_for_timeout(50)
    check("replace" in page.inner_text(".win-dialog"), "asks before replacing")
    dlg(page, "No"); page.wait_for_timeout(50); dlg(page, "Cancel")
    page.keyboard.press("Control+o")
    page.locator(".wf-pick-row", has_text="Prices").click(); dlg(page, "Open"); page.wait_for_timeout(50)
    check(S(page, "s.wins.some(w=>w.data.path==='OneDrive/Prices.txt')"), "open dialog")
    shot(page, "notepad")
    page.locator(".win-window.is-front .wf-menu", has_text="File").click(); menu(page, "Print")
    dlg(page, "Print")
    check(S(page, "s.prints.length") == 1, "print from Notepad")

    # Recycle Bin
    page.goto(url({"before": [["delete", {"paths": ["Documents/Rota.txt", "Documents/Snack list.txt", "Desktop/Welcome.txt", "Documents/Letters"]}]], "open": ["bin"]}))
    rows = page.locator(".wf-bin .wf-item")
    check(rows.count() == 4 and "From: Documents" in rows.first.inner_text(), "bin lists places")
    shot(page, "bin")
    rows.first.click(); cmd(page, "Restore")
    check(has(page, "Documents/Rota.txt"), "restore")
    rows.first.click(button="right"); menu(page, "Delete"); dlg(page, "Yes")
    check(rows.count() == 2, "delete from the bin")
    cmd(page, "Restore all")
    check(S(page, "s.bin.length") == 0 and has(page, "Documents/Letters/Thank you.txt"), "restore all")
    page.goto(url({"before": [["delete", {"paths": "Documents/Rota.txt"}]], "open": ["bin"]}))
    cmd(page, "Empty Recycle Bin"); dlg(page, "Yes")
    check(S(page, "s.bin.length") == 0 and "empty" in page.inner_text(".wf-bin"), "empty the bin")

    # Photos
    page.goto(url({"open": [["photos", {"path": "Pictures/Foyer.jpg"}]]}))
    shot(page, "photos")
    check("foyer" in page.get_attribute(".wf-pic", "aria-label"), "foyer drawing")
    cmd(page, "Next picture"); check("popcorn" in page.get_attribute(".wf-pic", "aria-label"), "next picture")
    shot(page, "photos2")
    cmd(page, "Next picture"); check("seats" in page.get_attribute(".wf-pic", "aria-label"), "screen drawing")
    shot(page, "photos3")
    cmd(page, "Previous picture"); check("popcorn" in page.get_attribute(".wf-pic", "aria-label"), "previous picture")
    cmd(page, "Print"); dlg(page, "Print")
    check(S(page, "s.prints[0].file").startswith("Pictures/"), "print a picture")

    # desktop icons
    page.goto(url())
    ic = page.locator(".win-icon[data-id='Desktop/Welcome.txt']")
    ic.click(button="right")
    text = page.inner_text(".win-menu")
    check(all(t in text for t in ["Cut", "Copy", "Rename", "Delete", "Compress"]), "desktop icon menu")
    menu(page, "Compress")
    check(has(page, "Desktop/Welcome.zip"), "compress on the desktop")
    ic.click(button="right"); menu(page, "Move to")
    page.locator(".wf-pick-row", has_text="Music").click(); dlg(page, "Move here")
    check(has(page, "Music/Welcome.txt"), "move from the desktop")
    page.close()


def keyboard(browser):
    page = new_page(browser, viewport={"width": 1024, "height": 800})
    page.goto(ex())
    k = page.keyboard.press
    item(page, "Documents/Letters").click()
    k("ArrowDown"); check(item(page, "Documents/Posters").get_attribute("aria-selected") == "true", "arrow down")
    k("Enter"); check(path_now(page) == "Documents/Posters", "Enter opens")
    k("Backspace"); check(path_now(page) == "Documents", "Backspace goes back")
    page.wait_for_timeout(30)
    k("Control+a"); n = page.locator(".wf-item").count()
    check(page.locator(".wf-item[aria-selected=true]").count() == n, "Ctrl+A")
    k("Home")
    k("Control+Shift+N"); page.keyboard.type("Keys"); k("Enter")
    check(has(page, "Documents/Keys"), "Ctrl+Shift+N")
    check(page.evaluate("document.activeElement.getAttribute('data-key')") == "Documents/Keys", "focus stays on the item")
    k("F2"); page.keyboard.type("Keys2"); k("Enter")
    check(has(page, "Documents/Keys2"), "F2")
    k("End"); k("Control+c"); k("Home"); k("Enter")
    check(path_now(page) == "Documents/Keys2", "Home then Enter")
    page.wait_for_timeout(30)
    page.locator(".wf-list").focus()
    k("Control+v")
    check(S(page, "Object.keys(s.fs).filter(k=>k.indexOf('Documents/Keys2/')===0).length") == 1, "Ctrl+V in an empty folder")
    k("Alt+ArrowUp"); check(path_now(page) == "Documents", "Alt+Up")
    page.wait_for_timeout(30)
    item(page, "Documents/Rota.txt").focus(); k(" "); k("Control+x")
    item(page, "Documents/Keys2").focus(); k(" "); k("Enter"); page.wait_for_timeout(30); k("Control+v")
    check(has(page, "Documents/Keys2/Rota.txt"), "Ctrl+X, Ctrl+V")
    k("Control+z"); check(has(page, "Documents/Rota.txt"), "Ctrl+Z")
    k("Alt+ArrowUp"); page.wait_for_timeout(30)
    item(page, "Documents/Rota.txt").focus(); k(" "); k("Delete")
    check(S(page, "s.bin.length") == 1, "Delete key")
    page.wait_for_timeout(30)
    check(page.evaluate("document.activeElement.classList.contains('wf-item')"), "focus moves to the next item after Delete")
    k(" "); k("Shift+Delete"); check("for good" in page.inner_text(".win-dialog"), "Shift+Delete warns")
    k("Tab"); k("Shift+Tab"); page.locator(".win-dialog button", has_text="Yes").focus(); k("Enter")
    page.wait_for_timeout(50)
    check(S(page, "s.bin.length") == 1 and page.locator(".wf-item").count() >= 2, "Shift+Delete deletes for good")
    check(page.evaluate("!!document.activeElement.closest('.wf-list')"), "focus returns to the list")
    k("Shift+F10"); check(page.locator(".win-menu").count() == 1, "Shift+F10 menu")
    k("Escape")
    check(page.evaluate("!!document.activeElement.closest('.wf-item')"), "Esc returns to the item")
    k("Control+t"); check(S(page, "s.wins[0].data.tabs.length") == 2, "Ctrl+T")
    # notepad and bin by keyboard
    page.goto(url({"open": ["notepad"]}))
    page.locator(".wf-np-text").focus(); page.keyboard.type("hello")
    k("Control+s")
    check(page.locator(".win-dialog").count() == 1, "Ctrl+S on a new note opens Save as")
    page.keyboard.type("Hello"); k("Enter")
    check(S(page, "s.fs['Documents/Hello.txt'].t") == "hello", "Save as by keyboard")
    page.locator(".wf-np-text").focus(); page.keyboard.type("!"); k("Alt+F4")
    check(page.locator(".win-dialog").count() == 1, "Alt+F4 asks to save")
    k("Enter"); page.wait_for_timeout(80)
    check(S(page, "s.wins.length") == 0 and S(page, "s.fs['Documents/Hello.txt'].t") == "hello!", "Save then close")
    page.goto(url({"before": [["delete", {"paths": "Documents/Rota.txt"}]], "open": ["bin"]}))
    page.locator(".wf-bin .wf-item").focus(); k(" "); k("Enter"); menu(page, "Restore")
    check(has(page, "Documents/Rota.txt"), "restore by keyboard")
    page.close()


def touch(browser):
    page = new_page(browser, viewport={"width": 390, "height": 740}, has_touch=True, is_mobile=True)
    cdp = page.context.new_cdp_session(page)

    def press(loc):
        loc.scroll_into_view_if_needed()
        b = loc.bounding_box()
        pt = [{"x": b["x"] + min(60, b["width"] / 2), "y": b["y"] + b["height"] / 2}]
        cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": pt})
        page.wait_for_timeout(800)
        cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
        page.wait_for_timeout(100)

    page.goto(ex())
    shot(page, "phone-explorer")
    item(page, "Documents/Rota.txt").tap()
    check(item(page, "Documents/Rota.txt").get_attribute("aria-selected") == "true", "tap selects")
    item(page, "Documents/Snack list.txt").locator(".wf-check").tap()
    check(page.locator(".wf-item[aria-selected=true]").count() == 2, "check box adds")
    cmd_more = page.locator(".wf-cmd [title='See more']")
    cmd_more.scroll_into_view_if_needed(); cmd_more.tap()
    shot(page, "phone-more")
    page.locator(".win-menu-item", has_text="Move to").tap()
    page.locator(".wf-pick-row", has_text="Posters").tap()
    shot(page, "phone-pick")
    page.locator(".win-dialog button", has_text="Move here").tap()
    check(has(page, "Documents/Posters/Rota.txt") and has(page, "Documents/Posters/Snack list.txt"), "Move to by touch")
    item(page, "Documents/Posters").tap(); item(page, "Documents/Posters").tap()
    check(path_now(page) == "Documents/Posters", "second tap opens")
    page.locator(".wf-navbtn").tap()
    check(page.locator(".wf-nav").is_visible(), "drawer opens")
    shot(page, "phone-drawer")
    page.locator(".wf-navitem", has_text="Downloads").tap()
    check(path_now(page) == "Downloads" and not page.locator(".wf-nav").is_visible(), "drawer goes and closes")
    press(item(page, "Downloads/tickets.zip"))
    check(page.locator(".win-menu").count() == 1, "long press menu")
    shot(page, "phone-longpress")
    page.locator(".win-menu-item", has_text="Extract all").tap()
    page.locator(".win-dialog button", has_text="Extract").tap(); page.wait_for_timeout(80)
    check(has(page, "Downloads/tickets/adult.txt"), "extract by touch")
    item(page, "Downloads/tickets/adult.txt").tap(); item(page, "Downloads/tickets/adult.txt").tap()
    check(S(page, "s.wins.some(w=>w.app==='notepad')"), "second tap opens a file")
    ta = page.locator(".wf-np-text")
    ta.tap(); page.keyboard.type(" Today")
    shot(page, "phone-notepad")
    page.locator(".win-window.is-front .wf-np-save").tap()
    check("Today" in S(page, "s.fs['Downloads/tickets/adult.txt'].t"), "save by touch")
    page.goto(url({"before": [["delete", {"paths": ["Documents/Rota.txt", "Desktop/Welcome.txt"]}]], "open": ["bin"]}))
    page.locator(".wf-bin .wf-item").first.tap()
    page.locator(".wf-bin .wf-item .wf-check").nth(1).tap()
    shot(page, "phone-bin")
    page.locator(".wf-cmd [title='Restore']").tap()
    check(S(page, "s.bin.length") == 0, "restore two by touch")
    page.goto(url({"open": [["photos", {"path": "Pictures/Foyer.jpg"}]]}))
    page.locator(".wf-arrow").last.tap()
    check("popcorn" in page.get_attribute(".wf-pic", "aria-label"), "next picture by touch")
    shot(page, "phone-photos")
    page.close()


# things inside a window that stick out and cannot be scrolled to
CUT = """() => { const out = []; document.querySelectorAll('.win-window:not([hidden]) .win-body *').forEach(n => {
  if (!n.offsetParent || n.closest('svg')) return; const r = n.getBoundingClientRect(); if (!r.width) return;
  let p = n.parentElement;
  while (p && !p.classList.contains('win-window')) { const s = getComputedStyle(p), b = p.getBoundingClientRect();
    if (/auto|scroll/.test(s.overflowX)) return;
    if (r.right > b.right + 1 || r.left < b.left - 1) { if (!n.closest('.wf-nav,.wf-sub,.wf-col,.wf-lab')) out.push(n.className + ' in ' + p.className); return; }
    p = p.parentElement; }
}); return out.slice(0, 5); }"""


def widths(browser):
    scenes = [("explorer", {"open": [["explorer", {"path": "Documents"}]]}), ("home", {"open": ["explorer"]}),
              ("pc", {"open": [["explorer", {"path": "This PC"}]], "files": {"USB/a.txt": "a"}}), ("notepad", {"open": [["notepad", {"path": "Documents/Rota.txt"}]]}),
              ("bin", {"open": ["bin"], "before": [["delete", {"paths": "Documents/Rota.txt"}]]}), ("photos", {"open": [["photos", {"path": "Pictures/Screen 1.jpg"}]]})]
    for width, height, touchy in [(320, 640, True), (390, 740, True), (768, 900, False), (1280, 860, False)]:
        for theme in ("light", "dark"):
            page = new_page(browser, viewport={"width": width, "height": height}, has_touch=touchy, is_mobile=touchy)
            for name, win in scenes:
                w = dict(win); w["set"] = {"theme": theme}
                page.goto(url(w))
                over = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                check(over <= 0, "no sideways scroll %d %s %s" % (width, theme, name))
                cut = page.evaluate(CUT)
                check(not cut, "nothing cut off %d %s %s %s" % (width, theme, name, cut))
                small = page.evaluate("[...document.querySelectorAll('.win-body *')].filter(n=>n.offsetParent&&!n.closest('svg')&&[...n.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(n).fontSize)<13).map(n=>n.className)")
                check(not small, "text 13px or more %d %s %s" % (width, name, small[:3]))
                shot(page, "w%d-%s-%s" % (width, theme, name))
            page.close()
    # a snapped, narrow Explorer on a wide screen
    page = new_page(browser, viewport={"width": 1280, "height": 860})
    page.goto(url({"open": [["explorer", {"path": "Documents"}], "notepad"], "before": [["snap", {"app": "explorer", "to": "left"}], ["snap", {"app": "notepad", "to": "right"}]]}))
    check(page.locator(".wf-navbtn").is_visible(), "snapped window uses the drawer")
    check(not page.evaluate(CUT), "snapped: nothing cut off")
    shot(page, "snapped")
    page.close()


def main():
    handler = functools.partial(Handler, directory=ROOT)
    server = Server(("127.0.0.1", PORT), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for part in ((mouse, keyboard, touch, widths) if not os.environ.get("PART") else (globals()[os.environ["PART"]],)):
            try:
                part(browser)
            except Exception as e:
                fails.append(part.__name__ + " stopped")
                import traceback
                traceback.print_exc()
                print("STOPPED", part.__name__, str(e)[:900], flush=True)
        browser.close()
    server.shutdown()
    for e in errors[:8]:
        print("PAGE ERROR", e)
    print("%d checks, %d failed, %d page errors" % (count, len(fails), len(errors)))
    sys.exit(1 if fails or errors else 0)


if __name__ == "__main__":
    main()
