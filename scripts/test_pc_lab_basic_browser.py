"""Browser test of the activities match, point, mouse and keys, at 390, 768 and 1280 px (and 320 for width), light and dark.
Run: python3 scripts/test_pc_lab_basic_browser.py [folder for screenshots]"""
import json
import pathlib
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(prefix="lab-shots-"))
SHOTS.mkdir(parents=True, exist_ok=True)
JS = ["win-run.js", None, "pc-lab.js", "pc-lab-match.js", "pc-lab-point.js", "pc-lab-mouse.js", "pc-lab-keys.js"]
SCENES = {"desk": "monitor case keyboard mouse speakers webcam printer router", "laptop": "screen keyboard touchpad powerbutton camera usb charger",
          "inside": "motherboard processor fan memory storage powersupply graphics", "back": "powersocket usb hdmi displayport network audio psuswitch"}
MATCH = {"lab": "match", "boxes": [{"id": "in", "label": "Input"}, {"id": "out", "label": "Output"}, {"id": "st", "label": "Storage"}],
         "cards": [{"id": i, "label": n, "box": b, "why": n + " does not go there."} for i, n, b in
                   [("kb", "Keyboard", "in"), ("mo", "Mouse", "in"), ("sc", "Screen", "out"), ("pr", "Printer", "out"), ("dr", "Storage drive", "st"), ("us", "Memory stick", "st")]]}
KEYS = {"lab": "keys", "lines": ["Hi Tess!", "The garden opens at 10, come and see."]}
errors = []


def page_file():
    css = "".join(f'<link rel="stylesheet" href="{(ROOT / "css" / n).as_uri()}">' for n in ("styles.css", "pc-lab-basic.css"))
    scripts = "".join("<script>window.WinCourse={editor:function(){}};</script>" if n is None else f'<script src="{(ROOT / "js" / n).as_uri()}"></script>' for n in JS)
    html = (f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">{css}</head>'
            f'<body><main style="max-width:760px;margin:0 auto;padding:12px"><div id="mount"></div></main>{scripts}<script>'
            'window.show=function(win){var m=document.getElementById("mount");m.textContent="";window.ed=WinCourse.editor(m,{win:win},{});};</script></body></html>')
    path = pathlib.Path(tempfile.mkdtemp(prefix="lab-page-")) / "lab.html"
    path.write_text(html, encoding="utf-8")
    return path.as_uri()


def check(cond, what):
    if not cond:
        errors.append(what)


def state(page):
    return page.evaluate("JSON.parse(JSON.stringify(ed.ui.s))")


def fits(page, tag):
    check(page.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"), tag + ": page scrolls sideways")


def point(page, tag, shoot):
    for scene, ids in SCENES.items():
        ids = ids.split()
        page.evaluate("show(%s)" % json.dumps({"lab": "point", "scene": scene, "find": ids}))
        fits(page, tag + " " + scene)
        boxes = page.eval_on_selector_all(".lab-part", "els=>els.map(e=>{var r=e.getBoundingClientRect();return [e.dataset.part,r.left,r.top,r.right,r.bottom,e.getAttribute('aria-label'),e.innerText]})")
        for a in boxes:
            check(a[3] - a[1] >= 39.5 and a[4] - a[2] >= 39.5, f"{tag} {scene} {a[0]}: button smaller than 40px")
            check(a[5].startswith("Part ") and not a[6].strip(), f"{tag} {scene} {a[0]}: name given away")
            for b in boxes:
                if a < b and "motherboard" not in (a[0], b[0]):
                    check(min(a[3], b[3]) - max(a[1], b[1]) <= .5 or min(a[4], b[4]) - max(a[2], b[2]) <= .5, f"{tag} {scene}: {a[0]} overlaps {b[0]}")
        if shoot:
            page.locator(".lab-stage").screenshot(path=str(SHOTS / f"{tag}-{scene}.png"))
        height = page.locator(".lab-stage").bounding_box()["height"]
        for part in ids:
            target = page.locator(f'.lab-part[data-part="{part}"]').first
            # the motherboard button lies under other parts: press a bare piece of board
            target.click(position={"x": 12, "y": 12} if part == "motherboard" else None)
        check(state(page)["done"], f"{tag} {scene}: not done after finding all")
        check(abs(page.locator(".lab-stage").bounding_box()["height"] - height) < 1, f"{tag} {scene}: drawing jumped")
        if shoot:
            page.locator(".lab-stage").screenshot(path=str(SHOTS / f"{tag}-{scene}-found.png"))


def match(page, tag, shoot):
    page.evaluate("show(%s)" % json.dumps(MATCH))
    fits(page, tag + " match")
    card = lambda n: page.locator(".lab-card", has_text=n)
    box = lambda i: page.locator(f'.lab-box[data-box="{i}"]')
    card("Keyboard").click()
    box("out").click()
    check("does not go there" in page.locator(".lab-say").inner_text() and not state(page)["placed"], tag + " match: wrong box")
    box("in").click()
    a, b = card("Screen").bounding_box(), box("out").bounding_box()
    page.mouse.move(a["x"] + 20, a["y"] + 20)
    page.mouse.down()
    page.mouse.move(b["x"] + 30, b["y"] + 30, steps=6)
    page.mouse.up()
    check(state(page)["placed"] == {"kb": "in", "sc": "out"}, tag + " match: tap or drag failed")
    if shoot:
        page.locator(".lab").screenshot(path=str(SHOTS / f"{tag}-match.png"))
    for name, to in [("Mouse", "in"), ("Printer", "out"), ("Storage drive", "st"), ("Memory stick", "st")]:
        card(name).focus()
        page.keyboard.press("Enter")
        box(to).focus()
        page.keyboard.press("Enter")
    check(state(page)["done"], tag + " match: keyboard way failed")


def mouse(page, tag, shoot):
    page.evaluate('show({lab:"mouse",drills:["move","click","double","right","drag","scroll"]})')
    things = page.locator(".lab-garden .lab-thing")
    height = page.locator(".lab-garden").bounding_box()["height"]

    def snap(name):
        fits(page, f"{tag} mouse {name}")
        check(abs(page.locator(".lab-garden").bounding_box()["height"] - height) < 1, f"{tag} mouse {name}: garden jumped")
        if shoot:
            page.locator(".lab").screenshot(path=str(SHOTS / f"{tag}-mouse-{name}.png"))

    def reached(n):
        page.wait_for_function(f"ed.ui.s.at === {n}", timeout=4000)

    snap("move")
    for i in range(3):
        things.nth(i).hover()
        page.wait_for_timeout(600)
    reached(1)
    for i in range(3):
        things.nth(i).click()
    reached(2)
    for i in range(3):   # three slow tries bring the help
        things.nth(0).click()
        if i < 2:
            page.wait_for_timeout(800)
    page.wait_for_timeout(800)
    things.nth(0).click()
    check(state(page)["slow"] and page.locator(".lab-help").is_visible(), tag + " mouse: no double-click help")
    snap("double")
    page.wait_for_timeout(800)
    for i in range(3):
        things.nth(i).dblclick()
    reached(3)
    things.nth(0).click(button="right")
    snap("right")
    page.locator(".lab-menu-item", has_text="Water").click()
    for i in (1, 2):
        things.nth(i).focus()
        page.keyboard.press("Shift+F10")
        page.keyboard.press("Enter")
    reached(4)
    snap("drag")
    bed = page.locator(".lab-bed").bounding_box()
    for i in range(2):
        a = things.nth(i).bounding_box()
        page.mouse.move(a["x"] + 30, a["y"] + 30)
        page.mouse.down()
        page.mouse.move(bed["x"] + bed["width"] / 2, bed["y"] + bed["height"] / 2, steps=5)
        page.mouse.up()
    things.nth(2).focus()
    page.keyboard.press("Enter")
    page.locator(".lab-bed").focus()
    page.keyboard.press("Enter")
    reached(5)
    snap("scroll")
    top = page.evaluate("window.scrollY")
    page.locator(".lab-scroll").hover()
    for _ in range(8):
        page.mouse.wheel(0, 300)
        page.wait_for_timeout(60)
    check(page.evaluate("window.scrollY") == top, tag + " mouse: page scrolled with the garden")
    for i in range(3):
        things.nth(i).click()
    reached(6)
    snap("done")
    page.locator("button", has_text="Start again").click()
    check(state(page)["at"] == 0 and things.count() == 3, tag + " mouse: start again")


def keys(page, tag, shoot):
    page.evaluate("show(%s)" % json.dumps(KEYS))
    fits(page, tag + " keys")
    box = page.locator(".lab-input")
    lit = lambda: page.eval_on_selector_all(".lab-key.is-next", "els=>els.map(e=>e.dataset.key)")
    check(sorted(lit()) == ["h", "lshift"], f"{tag} keys: Shift and H not lit {lit()}")
    box.press_sequentially("Hx")
    check(lit() == ["back"], tag + " keys: Backspace not lit")
    if shoot:
        page.locator(".lab").screenshot(path=str(SHOTS / f"{tag}-keys.png"))
    box.press("Backspace")
    box.press_sequentially("i Tess!")
    check(lit() == ["enter"], tag + " keys: Enter not lit")
    box.press("Enter")
    check(state(page)["line"] == 1 and box.input_value() == "", tag + " keys: first line")
    box.fill(KEYS["lines"][1])   # input events only, as a phone keyboard sends
    page.locator(".lab-enter").click()
    check(state(page)["done"], tag + " keys: not done")
    check(page.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"), tag + " keys: sideways")


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    url = page_file()
    for width in (320, 390, 768, 1280):
        for theme in ("light", "dark"):
            tag = f"{width}-{theme}"
            page = browser.new_page(viewport={"width": width, "height": 900})
            page.on("pageerror", lambda e, t=tag: errors.append(f"{t}: {e}"))
            page.on("console", lambda msg, t=tag: msg.type == "error" and errors.append(f"{t}: {msg.text}"))
            page.goto(url)
            page.evaluate(f"document.documentElement.setAttribute('data-theme','{theme}')")
            shoot = tag in ("390-dark", "768-light", "1280-light")
            for run in (point, match, mouse, keys):
                try:
                    run(page, tag, shoot)
                except Exception as e:   # keep going so that every problem is listed
                    errors.append(f"{tag} {run.__name__}: {str(e)[:300]}")
            page.close()
            print(tag, "tried,", len(errors), "problems so far", flush=True)
    browser.close()

print("\n".join(errors) if errors else "pc-lab basic browser: all good")
print("screenshots in", SHOTS)
sys.exit(1 if errors else 0)
