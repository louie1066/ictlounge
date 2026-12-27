"""Browser test of the activities spot, password, call and scan, at 390 and 1280 px (and 320 for width), light and dark, with real clicks.
Run: python3 scripts/test_pc_lab_more_browser.py [folder for screenshots, default /tmp/more]"""
import json
import pathlib
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/more")
SHOTS.mkdir(parents=True, exist_ok=True)
JS = ["win-run.js", None, "pc-lab.js", "pc-lab-spot.js", "pc-lab-password.js", "pc-lab-call.js", "pc-lab-scan.js"]
EMAIL = {"lab": "spot", "kind": "email", "from": "Parcel Office", "address": "help@parcel-fee-now.example", "subject": "Your parcel is waiting",
         "address_clue": {"id": "addr", "why": "A real parcel company uses its own name in its address."}, "verdict": "scam", "after": "Do not click the link. Report the email, then delete it.",
         "lines": [{"id": "hi", "text": "Dear customer,", "clue": True, "why": "It does not use your name."},
                   {"id": "wait", "text": "We have a parcel for you.", "clue": False, "why": "A parcel message can be real. The words alone are normal."},
                   {"id": "rush", "text": "Pay a fee of 1.99 in the next 2 hours, or we will send it back.", "clue": True, "why": "It rushes you, so that you do not stop to think."},
                   {"id": "link", "text": "Pay now", "clue": True, "why": "The link asks for money.", "look": "button"}]}
TEXT = {"lab": "spot", "kind": "text", "from": "City Library", "address": "01632 960 118", "verdict": "fine", "after": "Pick up the book when you have time.",
        "lines": [{"id": "a", "text": "Hello Tess. Your book is ready to pick up.", "clue": False, "why": "It uses your name, and you did ask for a book."},
                  {"id": "b", "text": "We keep it for you until Friday 14 August.", "clue": False, "why": "There is plenty of time."}]}
PAGE = {"lab": "spot", "kind": "page", "address": "seed-sale-90.example", "subject": "90% off everything!", "verdict": "scam", "after": "Close the tab.",
        "lines": [{"id": "t", "text": "Only 4 minutes left", "clue": True, "why": "A countdown is there to rush you.", "look": "heading"},
                  {"id": "p", "text": "Pay by bank transfer only", "clue": True, "why": "It is hard to get the money back."}, {"id": "l", "text": "See all seeds", "clue": False, "why": "Shops have links like this.", "look": "link"}]}
CALLER = {"lab": "spot", "kind": "call", "from": "Computer Support", "address": "Number withheld", "verdict": "scam", "after": "Hang up.",
          "lines": [{"id": "v", "text": "Your computer has a virus.", "clue": True, "why": "Nobody can know that from a phone call."}, {"id": "n", "text": "Is that Tess?", "clue": False, "why": "Anyone may ask for you by name."}]}
PASSWORD = {"lab": "password", "steps": ["choose", "save", "twostep", "signin", "refuse"], "choices": [
    {"id": "name", "text": "tess1984", "ok": False, "why": "It has a name and a birth year. People who know Tess could guess it."},
    {"id": "easy", "text": "Password123", "ok": False, "why": "It is one of the first ones that thieves try."},
    {"id": "long", "text": "Kettle-River-Mango-Lamp-42", "ok": True, "why": "It is long, and the words have nothing to do with Tess."}]}
CALL = {"lab": "call", "mic": False, "camera": False, "joined": False}
SCAN = {"lab": "scan", "page": "Seed order form"}
errors = []


def page_file():
    css = "".join(f'<link rel="stylesheet" href="{(ROOT / "css" / n).as_uri()}">' for n in ("styles.css", "pc-lab.css", "pc-lab-basic.css", "pc-lab-bench.css", "pc-lab-more.css"))
    scripts = "".join("<script>window.WinCourse={editor:function(){}};</script>" if n is None else f'<script src="{(ROOT / "js" / n).as_uri()}"></script>' for n in JS)
    # a marked task with a pretend course kit, so that saved work, Start again and Undo are tried too
    html = (f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">{css}</head>'
            f'<body><main style="max-width:760px;margin:0 auto;padding:12px"><div id="mount"></div></main>{scripts}<script>'
            'window.kit={progress:{code:{}},saveProgress:function(){sessionStorage.setItem("work",JSON.stringify(kit.progress.code));}};'
            'window.show=function(win,back){var m=document.getElementById("mount");m.textContent="";'
            'if(back){kit.progress.code=JSON.parse(sessionStorage.getItem("work")||"{}");}'
            'window.ed=WinCourse.editor(m,{task:{win:win,checks:[]},taskId:"t",code:back?kit.progress.code.t:""},kit);};</script></body></html>')
    path = pathlib.Path(tempfile.mkdtemp(prefix="lab-page-")) / "lab.html"
    path.write_text(html, encoding="utf-8")
    return path.as_uri()


def check(cond, what):
    if not cond:
        errors.append(what)


class Run:
    """One activity on one page: small helpers for clicks, the state and pictures."""
    def __init__(self, page, tag, win):
        self.page, self.tag, self.win = page, tag, win
        page.evaluate("show(%s)" % json.dumps(win))
        self.shot("start")

    def state(self):
        return self.page.evaluate("JSON.parse(JSON.stringify(ed.ui.s))")

    def said(self, words):
        text = self.page.locator(".lab-say").inner_text()
        check(words in text, f"{self.tag}: expected '{words}', got '{text}'")

    def click(self, name):
        self.page.get_by_role("button", name=name).first.click()

    def shot(self, name):
        bad = self.page.evaluate("""() => { var out = [], doc = document.documentElement;
          if (doc.scrollWidth > doc.clientWidth) { out.push('scrolls sideways'); }
          document.querySelectorAll('.lab button, .lab input').forEach(function (b) { var r = b.getBoundingClientRect();
            if (r.width && (r.width < 43.5 || r.height < 43.5)) { out.push('small control ' + b.textContent); }
            if (b.scrollWidth > b.clientWidth + 1 && b.tagName === 'BUTTON') { out.push('text spills out of ' + b.textContent); } });
          document.querySelectorAll('.lab *').forEach(function (n) { if (!n.closest('svg') && n.offsetParent && Array.from(n.childNodes).some(function (c) { return c.nodeType === 3 && c.data.trim(); }) && parseFloat(getComputedStyle(n).fontSize) < 14) { out.push('small text ' + n.textContent); } });
          document.querySelectorAll('.lab svg text').forEach(function (n) { var m = n.getScreenCTM(); if (parseFloat(n.getAttribute('font-size')) * m.a < 14) { out.push('small drawn text ' + n.textContent); } });
          return out; }""")
        errors.extend(f"{self.tag} {name}: {b}" for b in bad)
        errors.extend(f"{self.tag} {name}: {b}" for b in self.page.evaluate(CONTRAST))
        self.page.locator(".pc-editor").screenshot(path=str(SHOTS / f"{self.tag}-{name}.png"))

    def back(self):
        """Start again empties it, Undo and a reload bring the same state and the same screen back."""
        page, was = self.page, self.state()
        look = lambda: page.locator(".lab").inner_text()
        text = look()
        page.get_by_role("button", name="Start again").click()
        check(not self.state()["log"], self.tag + ": Start again")
        page.get_by_role("button", name="Undo").click()
        check(self.state() == was and look() == text, self.tag + ": Undo")
        page.wait_for_timeout(350)
        theme = page.evaluate("document.documentElement.getAttribute('data-theme')")
        page.reload()
        page.evaluate(f"document.documentElement.setAttribute('data-theme','{theme}')")
        page.evaluate("show(%s, true)" % json.dumps(self.win))
        check(self.state() == was, self.tag + ": state after a reload")
        check(look() == text, self.tag + ": screen after a reload")


CONTRAST = """() => { var out = [];
  function rgb(c) { var m = c.match(/[\\d.]+/g).map(Number); return m.length < 4 ? m.concat(1) : m; }
  function lum(c) { return c.slice(0, 3).map(function (v) { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }).reduce(function (t, v, i) { return t + v * [.2126, .7152, .0722][i]; }, 0); }
  document.querySelectorAll('.lab *').forEach(function (n) {
    if (n.closest('svg') || !n.offsetParent || !Array.from(n.childNodes).some(function (c) { return c.nodeType === 3 && c.data.trim(); })) { return; }
    var bg = null, up = n;
    while (up && !bg) { var b = rgb(getComputedStyle(up).backgroundColor); if (b[3] === 1) { bg = b; } up = up.parentElement; }
    var a = lum(rgb(getComputedStyle(n).color)), z = lum(bg || [255, 255, 255]), k = (Math.max(a, z) + .05) / (Math.min(a, z) + .05);
    if (k < 4.5) { out.push('contrast ' + k.toFixed(2) + ' ' + n.textContent.slice(0, 30)); } });
  return out; }"""


def spot(page, tag):
    r = Run(page, tag + "-email", EMAIL)
    r.click("We have a parcel")
    r.said("not a warning sign")
    r.click("This is a scam")
    r.said("4 to go")
    for name in ("parcel-fee", "Dear customer", "Pay a fee"):
        r.click(name)
    r.shot("some")
    page.locator(".spot-tap", has_text="Pay now").focus()
    page.keyboard.press("Enter")
    r.click("This is fine")
    r.said("Look again")
    r.click("This is a scam")
    check(r.state()["done"], tag + " email: not done")
    r.shot("done")
    r.back()
    r = Run(page, tag + "-text", TEXT)
    r.click("Hello Tess")
    r.click("This is a scam")
    r.said("Nothing here")
    r.click("This is fine")
    check(r.state()["done"], tag + " text: not done")
    r.shot("done")
    for name, win, taps in (("page", PAGE, ("Only 4", "Pay by", "See all")), ("caller", CALLER, ("virus", "Is that"))):
        r = Run(page, f"{tag}-{name}", win)
        for t in taps:
            r.click(t)
        r.click("This is a scam")
        check(r.state()["done"], f"{tag} {name}: not done")
        r.shot("done")


def password(page, tag):
    r = Run(page, tag + "-password", PASSWORD)
    page.get_by_role("button", name="tess1984").focus()
    page.keyboard.press("Enter")
    r.said("Not that one")
    check(page.evaluate("document.activeElement.getAttribute('data-id')") == "name", tag + " password: focus lost after a weak one")
    r.shot("weak")
    r.click("Kettle")
    r.shot("save")
    page.get_by_role("button", name="Save the password").focus()
    page.keyboard.press("Enter")
    check(page.evaluate("document.activeElement.className") == "pw-title", tag + " password: focus lost after a step")
    r.shot("twostep")
    page.get_by_role("switch").click()
    r.shot("signin")
    r.click("Sign in")
    page.get_by_label("Type the code").fill("482 914")
    r.click("Enter the code")
    r.said("not the code")
    check(page.get_by_label("Type the code").input_value() == "482 914", tag + " password: a wrong code emptied the box")
    r.shot("code")
    page.get_by_label("Type the code").fill("482 913")
    page.keyboard.press("Enter")
    r.shot("ring")
    r.click("Read out")
    r.said("Keep it to yourself")
    r.click("Say no")
    check(r.state()["done"], tag + " password: not done")
    r.shot("done")
    r.back()


def call(page, tag):
    r = Run(page, tag + "-call", CALL)
    r.click("Say hello")
    r.said("not joined")
    r.click("Camera")
    r.shot("camera")
    r.click("Blur")
    r.click("Join the call")
    r.click("Say hello")
    r.said("You are muted")
    r.shot("joined")
    r.click("Microphone")
    r.click("Say hello")
    r.click("Raise hand")
    page.get_by_label("Chat message").fill("Hello Ivan, I have the plant list.")
    page.keyboard.press("Enter")
    check(page.get_by_label("Chat message").input_value() == "", tag + " call: chat box not emptied")
    r.click("Share whole screen")
    r.said("Share one window")
    r.click("Share one window")
    r.shot("sharing")
    r.back()
    r.click("Stop sharing")
    r.shot("talking")
    r.click("Leave the call")
    s = r.state()
    check(s["left"] and s["heard"] and s["shared"] and len(s["chats"]) == 1, tag + " call: not finished")
    r.shot("left")


def scan(page, tag):
    r = Run(page, tag + "-scan", SCAN)
    page.locator(".scan-row .more-btn", has_text="Preview").click()
    r.said("no page")
    r.click("Open the lid")
    r.shot("open")
    r.click("Page face up")
    r.said("Turn the page over")
    r.click("Page face down")
    r.shot("placed")
    r.click("Close the lid")
    page.get_by_role("button", name="Preview", exact=True).click()
    r.shot("preview")
    page.get_by_role("button", name="300").click()
    page.get_by_role("button", name="Grey").click()
    page.get_by_role("button", name="Scan", exact=True).click()
    page.get_by_label("File name").fill("Seed order form")
    r.click("Save")
    r.said("PDF or JPG")
    page.get_by_role("button", name="PDF").click()
    r.click("Save")
    s = r.state()
    check(s["done"] and s["saved"] == {"name": "Seed order form", "as": "pdf"} and s["dpi"] == 300 and s["colour"] == "grey", tag + " scan: not finished")
    page.wait_for_timeout(1600)
    r.shot("done")
    r.back()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    url = page_file()
    for width, theme in ((390, "light"), (390, "dark"), (1280, "light"), (1280, "dark"), (320, "light")):
        tag = f"{width}-{theme}"
        page = browser.new_page(viewport={"width": width, "height": 900})
        page.set_default_timeout(5000)
        page.on("pageerror", lambda e, t=tag: errors.append(f"{t}: {e}"))
        page.on("console", lambda msg, t=tag: msg.type == "error" and errors.append(f"{t}: {msg.text}"))
        page.goto(url)
        page.evaluate(f"document.documentElement.setAttribute('data-theme','{theme}')")
        for run in (spot, password, call, scan):
            try:
                run(page, tag)
            except Exception as e:   # keep going so that every problem is listed
                errors.append(f"{tag} {run.__name__}: {str(e)[:300]}")
        page.close()
        print(tag, "tried,", len(errors), "problems so far", flush=True)
    browser.close()

print("\n".join(errors) if errors else "pc-lab more browser: all good")
print("screenshots in", SHOTS)
sys.exit(1 if errors else 0)
