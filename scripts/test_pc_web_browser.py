#!/usr/bin/env python3
"""Browser test of the garden world's web pages, email and store apps (js/pc-web.js, css/pc-lab-web.css): every page at 390 and 1280 px (and a few
at 320), light and dark, then search, library form, shop, email and store by hand. Run: python3 scripts/test_pc_web_browser.py [folder for screenshots]"""
import json
import os
import pathlib
import re
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/web")
SHOTS.mkdir(parents=True, exist_ok=True)
CSS = ["styles", "win-course", "win-files", "win-settings", "win-apps", "pc-lab", "pc-lab-web"]
JS = ["win-run", "win-icons", "win-course", "win-files", "win-settings", "win-apps", "pc-web", "pc-world", "pc-lab"]
NOBODY = re.compile(r"moonlight|riley|noor|omar|cinema|\bfilms?\b|popcorn", re.I)
errors = []
# words with too little contrast against the nearest solid background, and controls smaller than 40 px
LOOK = """() => { const out = []; const root = document.querySelector('.win-window.is-front') || document.querySelector('.win-desk');
 const rgb = c => (c.match(/[\\d.]+/g) || [0,0,0,0]).map(Number), lum = c => { const f = c.slice(0,3).map(v => (v/=255) <= .03928 ? v/12.92 : Math.pow((v+.055)/1.055, 2.4)); return .2126*f[0]+.7152*f[1]+.0722*f[2]; };
 const back = n => { let over = []; for (; n; n = n.parentElement) { const c = rgb(getComputedStyle(n).backgroundColor), a = c[3] === undefined ? 1 : c[3]; if (a === 1) { let r = c.slice(0,3); over.reverse().forEach(o => { r = r.map((v,i) => v*(1-o[3]) + o[i]*o[3]); }); return r; } if (a > 0) over.push(c); } return [255,255,255]; };
 root.querySelectorAll('.wa-app *').forEach(n => { const r = n.getBoundingClientRect(); if (!r.width || n.disabled || n.closest('svg')) return; const s = getComputedStyle(n);
  if ([...n.childNodes].some(t => t.nodeType === 3 && t.data.trim()) && s.visibility !== 'hidden') { const a = lum(rgb(s.color)), b = lum(back(n)), c = (Math.max(a,b)+.05)/(Math.min(a,b)+.05); if (c < 4.5) out.push('contrast ' + c.toFixed(1) + ' "' + n.textContent.slice(0,30) + '"'); }
  if (/^(BUTTON|SELECT|TEXTAREA)$/.test(n.tagName) || (n.tagName === 'INPUT' && n.type === 'text')) { if (r.height < 39.5 || r.width < 39.5) out.push('small ' + Math.round(r.width) + 'x' + Math.round(r.height) + ' ' + n.textContent.slice(0,30)); }
  if (/^(INPUT|SELECT|TEXTAREA)$/.test(n.tagName)) { if (!(n.labels && n.labels.length) && !n.getAttribute('aria-label')) out.push('no label ' + n.dataset.key); if (n.tagName !== 'SELECT' && n.type !== 'radio' && n.type !== 'checkbox' && n.autocomplete !== 'off') out.push('autofill ' + n.dataset.key); }
 });
 root.querySelectorAll('.wa-app').forEach(n => { if (n.scrollWidth > n.clientWidth) out.push('app scrolls sideways'); });
 if (document.documentElement.scrollWidth > document.documentElement.clientWidth) out.push('page scrolls sideways');
 return out; }"""


def page_file():
    css = "".join(f'<link rel="stylesheet" href="{(ROOT / "css" / (n + ".css")).as_uri()}">' for n in CSS)
    scripts = "".join(f'<script src="{(ROOT / "js" / (n + ".js")).as_uri()}"></script>' for n in JS)
    html = (f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">{css}</head>'
            f'<body style="margin:0;padding:4px"><main style="max-width:900px;margin:0 auto"><div id="mount"></div></main>{scripts}<script>'
            'var saved={code:{}},no=function(){return false;},kit={progress:saved,saveProgress:no,reveal:no,revealFinish:no,resultThenContinue:no,closeKeyboard:no,keyboardOpen:no,waitForSettle:function(f){f();},'
            'el:function(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e;}};'
            'window.show=function(win,task){win.world="garden";var m=document.getElementById("mount");m.textContent="";'
            'window.ed=WinCourse.editor(m,task?{task:{win:win,checks:[]},taskId:"t",code:saved.code.t}:{win:win},kit);};</script></body></html>')
    path = pathlib.Path(tempfile.mkdtemp(prefix="web-page-")) / "web.html"
    path.write_text(html, encoding="utf-8")
    return path.as_uri()


def check(cond, what):
    if not cond:
        errors.append(what)


class Run:
    def __init__(self, page, tag, dark, shots):
        self.p, self.tag, self.dark, self.shots = page, tag, dark, shots

    def show(self, win, task=False):
        if self.dark:
            win = {**win, "set": {**win.get("set", {}), "theme": "dark"}}
        self.p.evaluate("([w,t]) => show(w,t)", [win, task])
        self.p.wait_for_timeout(60)

    def state(self):
        return self.p.evaluate("saved.code.t ? JSON.parse(saved.code.t) : null")

    def look(self, name, shoot=False):
        for bad in self.p.evaluate(LOOK):
            errors.append(f"{self.tag} {name}: {bad}")
        words = self.p.evaluate("(() => { const d = document.querySelector('.win-desk'); return d.innerText + ' ' + [...d.querySelectorAll('[aria-label]')].map(n => n.getAttribute('aria-label')).join(' '); })()")
        check(not NOBODY.search(words), f"{self.tag} {name}: a word of the other world: {NOBODY.search(words)}")
        if shoot and self.shots:
            self.p.locator(".win-desk").screenshot(path=str(SHOTS / f"{self.tag}-{name}.png"))

    def key(self, k):
        return self.p.locator(f'.win-window.is-front [data-key="{k}"]')

    def click(self, k):
        self.key(k).click()


def pages(r):
    for a in r.p.evaluate("Object.keys(WinRun.web.PAGES)"):
        r.show({"open": [["browser", {"page": a}]]})
        check(r.p.locator(".pw-page h2").first.is_visible(), f"{r.tag} {a}: no heading")
        r.look(a.replace("/", "_"), True)
    for name, win in {"offline": {"set": {"wifi": False}}, "missing": {}, "scam": {"before": [["mail_link", {"id": "m2"}]]}, "scam-open": {"set": {"smartscreen": False}, "before": [["mail_link", {"id": "m2"}]]}}.items():
        r.show({"open": [["browser", {"page": "nowhere.example" if name == "missing" else "bus-times.example"}]], **win})
        r.look(name, True)


def web(r):
    """typing, search, results, favourites, cookies, form; the work comes back when the page is drawn again"""
    r.show({"open": ["browser"]}, True)
    r.key("search").fill("watering tomatoes")
    r.click("search-go")
    r.p.wait_for_selector(".pw-results")
    check("Sponsored" in r.p.locator(".pw-results li").first.inner_text(), r.tag + ": first result is not marked")
    r.look("results", True)
    r.p.locator(".pw-results .wa-link", has_text="How to water tomatoes").click()
    box = [r.key(k).bounding_box() for k in ("c-accept", "c-reject")]
    check(abs(box[0]["width"] - box[1]["width"]) < 1 and abs(box[0]["height"] - box[1]["height"]) < 1, r.tag + ": cookie buttons differ")
    r.click("c-reject")
    r.click("star")
    check(r.key("star").inner_text().startswith("★"), r.tag + ": star not filled")
    r.click("back")
    check(r.p.locator(".pw-results").is_visible(), r.tag + ": Back failed")
    r.key("url").fill("https://citylibrary.example/join")
    r.key("url").press("Enter")
    check(r.key("url").input_value() == "citylibrary.example/join", r.tag + ": address bar " + r.key("url").input_value())
    r.click("send")
    check(r.p.locator(".pw-bad").is_visible() and "Full name" in r.p.locator(".pw-bad").inner_text(), r.tag + ": no form message")
    r.key("f-name").fill("Tess Moore")
    r.key("f-email").fill("tess@greenlane.example")
    r.key("f-birth_year").fill("1984")
    r.key("f-offers").uncheck()
    r.key("f-agree").check()
    r.look("form-filled", True)
    r.click("send")
    check("Thank you" in r.p.locator(".pw-good").inner_text(), r.tag + ": form not sent")
    r.look("form-sent")
    r.key("url").fill("zebra")
    r.click("go")
    check("No good matches" in r.p.locator(".pw-inner").inner_text(), r.tag + ": words in the address bar")
    r.p.wait_for_timeout(400)
    s = r.state()["web"]
    check(s["forms"]["library"]["offers"] is False and s["cookies"] == {"growguide.example": "reject"} and s["favs"] == ["growguide.example/tomatoes"] and s["searches"] == ["watering tomatoes", "zebra"], f"{r.tag}: state {s}")
    r.show({"open": ["browser"]}, True)
    check(r.key("url").input_value() == "search.example", r.tag + ": work did not come back")
    r.p.evaluate("saved.code = {}")


def shop(r):
    r.show({"open": [["browser", {"page": "seedshop.example"}]]}, True)
    r.key("q-bean-seeds").select_option("2")
    r.click("add-bean-seeds")
    r.click("add-gloves")
    check("3 things, £11.00" in r.p.locator(".pw-basket").inner_text(), r.tag + ": basket " + r.p.locator(".pw-basket").inner_text())
    r.look("basket")
    r.p.locator(".pw-basket .wa-link").click()
    r.click("rm-gloves")
    r.key("delivery-post").check()
    r.key("pay-transfer").check()
    r.click("order")
    check("transfer" in r.p.locator(".pw-bad").inner_text(), r.tag + ": transfer not refused")
    r.look("checkout", True)
    r.key("pay-card").check()
    check("£8.95" in r.p.locator(".pw-total").inner_text(), r.tag + ": total")
    r.click("order")
    check("order is placed" in r.p.locator(".pw-good").inner_text(), r.tag + ": no thank you")
    r.look("ordered", True)
    for page, text in (("seed-sale-90.example", "Nothing was bought"), ("miracle-tomato.example", "Nothing was bought")):
        r.show({"open": [["browser", {"page": page}]]})
        r.click("buy")
        check(text in r.p.locator(".win-dialog").inner_text(), r.tag + ": buy button of " + page)
    r.look("fake-buy")
    r.show({"open": [["browser", {"page": "free-pc-cleaner.example"}]]})
    r.click("get1")
    check("Windows protected your PC" in r.p.locator(".win-dialog").inner_text(), r.tag + ": SmartScreen")
    r.show({"set": {"smartscreen": False}, "open": [["browser", {"page": "free-pc-cleaner.example"}]]})
    r.click("get1")
    r.show({"set": {"smartscreen": False}, "before": [["install", {"app": "free-pc-cleaner", "from": "web"}]], "open": ["free-pc-cleaner"]})
    r.look("cleaner-app")
    r.show({"open": [["browser", {"page": "openpics.example"}]]})
    r.click("dl-bee")
    check("rights" in r.p.locator(".win-msg").inner_text(), r.tag + ": bee not refused")
    r.click("dl-sunflower-field")
    check(r.p.locator(".win-msg").is_hidden(), r.tag + ": download")


def mail(r):
    seeds = {"id": "m9", "from": "Ivan", "addr": "ivan@greenlane.example", "subject": "Seed list", "body": "Here is my list.\nSee you on Sunday.", "link": "https://greenlane.example/open-day", "scam": False, "state": "in", "file": "Seed list.txt", "fileText": "Beans"}
    r.p.wait_for_timeout(350)   # the last task saves itself after 0.3 s
    r.p.evaluate("saved.code = {}")
    r.show({"state": {"mail": [seeds]}, "open": ["mail"]}, True)
    r.look("inbox")
    r.click("m-m9")
    r.look("read", True)
    r.click("save")
    r.click("reply")
    r.key("body").fill("Thank you, Ivan.")
    r.click("send")
    check("Re: Seed list" in r.p.locator(".wa-read").inner_text(), r.tag + ": reply not shown in Sent")
    if r.p.locator(".wa-back").is_visible():
        r.p.locator(".wa-back").click()
    r.click("new")
    r.click("send")
    check("To box" in r.p.locator(".pw-bad").inner_text(), r.tag + ": no mail message")
    r.click("to-ivan@greenlane.example")
    r.key("subject").fill("Beans")
    r.key("body").fill("Here is my plant list.")
    r.click("attach")
    r.p.locator(".win-choice", has_text="Plant list").click()
    r.p.locator(".win-dialog .win-btn--main").click()
    r.key("unattach").wait_for()
    check(r.key("body").input_value() == "Here is my plant list.", r.tag + ": words lost when attaching")
    r.look("compose", True)
    r.click("send")
    r.look("sent")
    r.p.wait_for_timeout(400)
    s = r.state()
    check([m["subject"] for m in s["sent"]] == ["Re: Seed list", "Beans"] and s["sent"][1]["attach"] == "Documents/Garden/Plant list.txt" and "Downloads/Seed list.txt" in s["fs"], f"{r.tag}: sent {s['sent']}")
    r.p.evaluate("saved.code = {}")


def apps(r):
    r.show({"open": ["store"]})
    check("Apps for the garden" in r.p.locator(".wa-store").inner_text(), r.tag + ": store title")
    r.look("store", True)
    for app in ("plant-diary", "bird-quiz", "garden-planner"):
        r.click("app-" + app)
        r.click("install-" + app)
        r.click("open-" + app)
        r.p.wait_for_selector(".wa-" + app)
        if app == "plant-diary":
            r.key("note").fill("Watered")
            r.click("add")
            check("Watered" in r.p.locator(".wa-plant-diary").inner_text(), r.tag + ": diary")
        elif app == "bird-quiz":
            for a in ("a0", "a1", "a2"):
                r.click(a)
                r.click("next")
            check("3 out of 3" in r.p.locator(".wa-bird-quiz").inner_text(), r.tag + ": quiz")
        else:
            r.click("p1")
            r.click("b0")
            check("Beans" in r.key("b0").get_attribute("aria-label"), r.tag + ": planner")
        r.look(app, app == "garden-planner")
        r.p.locator(".win-window.is-front button[aria-label='Close']").first.click()
        r.click("back") if r.key("back").count() else None
    for name, win in {"photo-sunflower": ["photos", {"path": "OneDrive/Camera/IMG_3001.jpg"}], "photo-can": ["photos", {"path": "OneDrive/Camera/IMG_3002.jpg"}], "photo-gate": ["photos", {"path": "Pictures/Garden gate.jpg"}], "player": ["player", {"path": "Videos/Open day.mp4"}],
                      "themes": ["settings", {"page": "personalisation/themes"}], "background": ["settings", {"page": "personalisation/background"}], "about": ["settings", {"page": "system/about"}], "gaming": ["settings", {"page": "gaming"}], "textsize": ["settings", {"page": "accessibility/textsize"}]}.items():
        r.show({"open": [win]})
        r.look(name, name[:5] == "photo")
    r.show({"open": ["player"]})
    r.click("play")
    r.p.wait_for_timeout(700)
    check("robin" in (r.p.locator(".wa-stage").get_attribute("data-caption") or "") or "gate" in (r.p.locator(".wa-stage").get_attribute("data-caption") or ""), r.tag + ": captions")


with sync_playwright() as pw:
    chrome = "/usr/bin/google-chrome"
    browser = pw.chromium.launch(args=["--no-sandbox"], **({"executable_path": chrome} if os.path.exists(chrome) else {}))
    url = page_file()
    for width in (320, 390, 1280):
        for dark in (False, True):
            tag = f"{width}-{'dark' if dark else 'light'}"
            ctx = browser.new_context(viewport={"width": width, "height": 900}, has_touch=width < 700)
            page = ctx.new_page()
            page.set_default_timeout(5000)
            page.on("pageerror", lambda e, t=tag: errors.append(f"{t}: {e}"))
            page.on("console", lambda m, t=tag: m.type == "error" and errors.append(f"{t}: {m.text}"))
            page.goto(url)
            page.evaluate(f"document.documentElement.setAttribute('data-theme','{'dark' if dark else 'light'}')")
            r = Run(page, tag, dark, width != 320 or not dark)
            for part in (pages, web, shop, mail, apps):
                try:
                    part(r)
                except Exception as e:   # keep going so that every problem is listed
                    errors.append(f"{tag} {part.__name__}: {str(e)[:400]}")
            ctx.close()
            print(tag, "tried,", len(errors), "problems so far", flush=True)
    browser.close()

print("\n".join(dict.fromkeys(errors)) if errors else "pc-web browser: all good")
print("screenshots in", SHOTS)
sys.exit(1 if errors else 0)
