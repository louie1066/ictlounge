"""Does every step of sections.py in the real HTML, CSS and JavaScript Editor, with real clicks and typing, and takes the pictures.
First build the site and serve it:  python3 generate.py && (cd build && python3 -m http.server 8123)
    python3 scripts/html_guide/shots.py OUT_FOLDER [interactive]     (interactive: the second guide, interactive.py)
Writes OUT/<section>-<step>[-code|-page].png and OUT/shots.json (size and place of each picture). Stops if the code in the tool is not the code of the step."""
import importlib
import io
import json
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
S = importlib.import_module(sys.argv[2] if len(sys.argv) > 2 else "sections")

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
OUT = pathlib.Path(sys.argv[1])
URL = "http://localhost:8123/tools/html-css-js-editor.html"
PHOTO = ROOT / "images/guides/build-your-first-website/garden.jpg"
PHOTOS = S.photo_files(ROOT) if hasattr(S, "photo_files") else [PHOTO]
# A fixed date and time for the pictures, if the guide has one (NOW). The clock still runs.
CLOCK = ("{const D = Date, s = new D(%d, %d, %d, %d, %d, %d).getTime() - D.now(); window.Date = class extends D { constructor(...a) { a.length ? super(...a) : super(D.now() + s); } static now() { return D.now() + s; } }}"
         % (S.NOW[0], S.NOW[1] - 1, *S.NOW[2:])) if hasattr(S, "NOW") else ""
DSF, ORANGE = 2, "#e8590c"
META = {}


class Tool:
    def __init__(self, browser):
        self.page = p = browser.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=DSF, timezone_id="Europe/London", locale="en-GB")
        p.add_init_script(CLOCK)
        p.add_init_script("if (self === top) localStorage.setItem('theme', 'light')")
        p.goto(URL)
        p.wait_for_selector(".ce-area")
        p.add_style_tag(content="header, .site-header, .header-bar { visibility: hidden !important; } html { scroll-behavior: auto !important; } textarea { caret-color: transparent !important; }")
        p.click("[data-bigger]")
        self.top()

    def top(self):
        self.page.evaluate("window.scrollTo(0, document.querySelector('.ce-workspace').getBoundingClientRect().top + scrollY - 130)")
        self.page.mouse.move(2, 2)
        self.page.wait_for_timeout(120)

    def box(self, sel):
        b = self.page.locator(sel).first.bounding_box()
        return [b["x"], b["y"], b["x"] + b["width"], b["y"] + b["height"]]

    def frame(self):
        return self.page.frame_locator(".ce-preview")

    def inner(self, sel):
        b = self.frame().locator(sel).first.bounding_box()
        return [b["x"], b["y"], b["x"] + b["width"], b["y"] + b["height"]]

    def snap(self, name, crop, frames=(), alt="", pad=3):
        """Saves a part of the window with orange frames. crop and frames: [left, top, right, bottom] in page pixels."""
        v = self.page.viewport_size
        crop = [max(0, crop[0]), max(0, crop[1]), min(v["width"], crop[2]), min(v["height"], crop[3])]
        img = Image.open(io.BytesIO(self.page.screenshot(animations="disabled"))).convert("RGB").crop([round(c * DSF) for c in crop])
        d = ImageDraw.Draw(img)
        for f in frames:
            r = [(f[0] - pad - crop[0]) * DSF, (f[1] - pad - crop[1]) * DSF, (f[2] + pad - crop[0]) * DSF, (f[3] + pad - crop[1]) * DSF]
            r = [max(3, r[0]), max(3, r[1]), min(img.width - 4, r[2]), min(img.height - 4, r[3])]
            d.rounded_rectangle(r, radius=6 * DSF, outline=ORANGE, width=3 * DSF)
        img.save(OUT / f"{name}.png")
        META[name] = {"w": round(img.width / DSF), "h": round(img.height / DSF), "alt": alt}

    # ---------- The code box ----------
    def area(self, lang):
        return self.page.locator(f"#ce-panel-{lang} textarea")

    def rows(self, lang):
        """{line number: (top, bottom)} of each line in the window. A long line that wraps is more than one row."""
        g = self.page.evaluate("""lang => { const p = document.querySelector('#ce-panel-' + lang), a = p.querySelector('textarea'), c = getComputedStyle(a), r = a.getBoundingClientRect();
            return { text: p.querySelector('.ce-gutter').textContent, lh: parseFloat(c.lineHeight), y: r.top + parseFloat(c.paddingTop) - a.scrollTop }; }""", lang)
        out, n = {}, 0
        for i, t in enumerate(g["text"].split("\n")):
            n = int(t) if t else n
            y = g["y"] + i * g["lh"]
            out[n] = (out[n][0] if n in out else y, y + g["lh"])
        return out

    def type(self, st):
        """Changes the code box as the step says: selects the old text and types the new text."""
        lang, a, page = st["lang"], self.area(st["lang"]), self.page
        old, new = st["sub"]
        a.click()
        if old == "$":
            page.keyboard.press("Control+End")
            page.keyboard.type(new)
            new = ""
        if old == "*":
            page.keyboard.press("Control+a")
            page.keyboard.press("Delete")
        if new:
            before = st["before"]
            at = before.index(old) if old else 0
            # only the part that differs is selected, as a person would do
            k = 0
            while k < min(len(old), len(new)) and old[k] == new[k]:
                k += 1
            e = 0
            while e < min(len(old), len(new)) - k and old[len(old) - 1 - e] == new[len(new) - 1 - e]:
                e += 1
            a.evaluate("(a, r) => a.setSelectionRange(r[0], r[1])", [at + k, at + len(old) - e])
            text = new[k:len(new) - e]
            if text:
                page.keyboard.type(text)
            else:
                page.keyboard.press("Delete")
        assert a.input_value() == st["code"][lang], (st["n"], a.input_value())
        page.wait_for_timeout(600)          # the editor saves and turns Run orange

    def code(self, name, lang, lines, alt, tabs=False):
        """The code box around the given lines, with those lines framed."""
        panel, tab = self.box(f"#ce-panel-{lang}"), self.box(".ce-tabs")
        rows = self.rows(lang)
        if lines:
            a, last = self.area(lang), max(rows)
            lo, hi = max(1, min(lines) - 3), min(last, max(lines) + 3)
            if rows[hi][1] > panel[3] - 24 or rows[lo][0] < panel[1]:          # bring them into view
                a.evaluate("(a, y) => { a.scrollTop += y; }", rows[lo][0] - panel[1] - 12)
                self.page.wait_for_timeout(120)
                rows = self.rows(lang)
        else:
            lo, hi = 1, max(rows)
        top = tab[1] - 6 if rows[lo][0] < panel[1] + 90 and rows[1][0] > panel[1] else max(panel[1], rows[lo][0] - 1)
        bottom = min(panel[3] + 2, max(rows[hi][1] + (10 if hi == max(rows) else 1), panel[1] + 120 if top < panel[1] else 0))
        seen = [n for n in lines if rows[n][1] <= bottom + 2]
        if len(seen) < len(lines):          # a long piece of code: the picture ends after the last whole line that fits
            bottom = rows[max(seen)][1] + 5
            lines, alt = seen, describe(lang, self.area(lang).input_value(), seen) + " More new lines are below."
        groups, run = [], []
        for n in sorted(lines):
            if run and n != run[-1] + 1:
                groups.append(run)
                run = []
            run.append(n)
        groups += [run] if run else []
        left = panel[0] + self.page.evaluate("l => document.querySelector('#ce-panel-' + l + ' .ce-gutter').offsetWidth", lang) + 4
        frames = [[left, rows[g[0]][0] + 1, panel[2] - 7, rows[g[-1]][1] - 1] for g in groups]
        if tabs:
            frames.append(self.box(f"#ce-tab-{lang}"))
        self.snap(name, [panel[0] - 4, top, panel[2] + 4, bottom], frames, alt)

    # ---------- The preview ----------
    def preview(self, name, look, alt, whole=False, scroll=True):
        box, label = self.box(".ce-preview"), self.box("#ce-preview-label")
        frames = []
        if look:
            if scroll:
                self.frame().locator(look).first.evaluate("(e) => { const r = e.getBoundingClientRect(); if (r.bottom > innerHeight - 10 || r.top < 0) { scrollBy(0, r.bottom - innerHeight + 90); } }")
                self.page.wait_for_timeout(150)
            f = self.inner(look)
            frames = [[max(f[0], box[0] + 6), max(f[1], box[1] + 6), min(f[2], box[2] - 6), min(f[3], box[3] - 6)]]
        end = self.frame().locator("body").evaluate("() => document.documentElement.getBoundingClientRect().bottom")
        zoom = self.page.evaluate("() => { const f = document.querySelector('.ce-preview'); return f.getBoundingClientRect().height / f.clientHeight; }")
        bottom = box[3] + 4 if whole else min(box[3] + 4, max(box[1] + end * zoom + 16, box[1] + 110))
        self.snap(name, [box[0] - 1, label[1] - 4, box[2] + 2, bottom], frames, alt)

    def run(self, error=False):
        self.page.click("[data-run]")
        self.page.wait_for_timeout(1300)
        self.check(error)

    def check(self, error=False):
        text = self.page.locator("[data-error]").inner_text()
        assert bool(text) == error, text or "There is no error message"

    def inside(self, a):
        """Does something in the preview, as a visitor would: ("tap", selector), ("write", selector, text), ("focus", selector), ("key", key), ("wait", milliseconds), ("home",)."""
        f = self.frame()
        if a[0] == "tap":
            f.locator(a[1]).first.click()
        elif a[0] == "write":
            f.locator(a[1]).fill("")
            f.locator(a[1]).press_sequentially(a[2])
        elif a[0] == "focus":
            f.locator(a[1]).focus()
        elif a[0] == "key":
            self.page.keyboard.press(a[1])
        elif a[0] == "wait":
            self.page.wait_for_timeout(a[1])
        elif a[0] == "home":
            f.locator("body").evaluate("() => scrollTo(0, 0)")
        else:
            return False
        self.page.wait_for_timeout(250)
        return True

    def error(self, name, alt):
        """The end of the preview and the red message under it."""
        e, box = self.box("[data-error]"), self.box(".ce-preview")
        self.page.evaluate("y => window.scrollBy(0, Math.max(0, y - innerHeight + 30))", e[3])
        self.page.wait_for_timeout(150)
        e, box = self.box("[data-error]"), self.box(".ce-preview")
        self.snap(name, [box[0] - 1, box[3] - 230, box[2] + 2, e[3] + 10], [e], alt)
        self.top()

    def width(self, want):
        """Drags the bar with the mouse until the page in the preview is this many pixels wide."""
        page = self.page
        for _ in range(8):
            now = self.frame().locator("body").evaluate("() => innerWidth")
            if abs(now - want) <= 1:
                break
            zoom = float(page.evaluate("() => getComputedStyle(document.querySelector('.ce-preview')).zoom || 1"))
            b = self.box(".ce-split")
            x, y = (b[0] + b[2]) / 2, b[1] + 200
            page.mouse.move(x, y)
            page.mouse.down()
            page.mouse.move(x - (want - now) * zoom, y, steps=6)
            page.mouse.up()
            page.wait_for_timeout(250)
        now = self.frame().locator("body").evaluate("() => innerWidth")
        page.mouse.move(2, 2)
        page.evaluate("document.activeElement.blur()")
        page.wait_for_timeout(200)
        print("   preview is", now, "pixels wide (wanted", want, ")")
        assert abs(now - want) <= 3, (now, want)


def describe(lang, code, lines):
    text = code.split("\n")
    name = {"html": "HTML", "css": "CSS", "js": "JavaScript"}[lang]
    if not lines:
        return f"The {name} code box."
    words = [text[n - 1].strip() for n in lines if text[n - 1].strip()]
    shown = " ".join(words)
    spans = []
    for n in lines:
        if spans and n == spans[-1][1] + 1:
            spans[-1][1] = n
        else:
            spans.append([n, n])
    said = " and ".join(str(a) if a == b else f"{a} to {b}" for a, b in spans)
    which = f"Line {said} is framed" if len(lines) == 1 else f"Lines {said} are framed"
    return f"The {name} code box. {which}: {shown if len(shown) < 200 else words[0] + ' … ' + words[-1]}"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.*"):
        old.unlink()
    final = S.states()
    starter = S.make_starter(ROOT) if hasattr(S, "make_starter") else None
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--disable-features=IsolateSandboxedIframes"])   # without this the preview is laid out at half its width in sharp (2x) pictures
        t = Tool(browser)
        page = t.page
        for s in S.SECTIONS:
            print(s["slug"])
            for st in s["steps"]:
                if isinstance(st, tuple):
                    continue
                name, lang, see = f'{s["slug"]}-{st["n"]:02d}', st["lang"], st.get("see", "")
                if "tab" in st:
                    page.click(f'#ce-tab-{st["tab"]}')
                if "sub" in st:
                    t.type(st)
                    t.top()
                target = None
                for a in st.get("act", []):
                    if t.inside(a):
                        continue
                    if a[0] == "open":
                        page.set_input_files("[data-zip]", str(starter))
                        page.wait_for_timeout(700)
                        page.evaluate("window.scrollTo(0, document.querySelector('.ce-toolbar').getBoundingClientRect().top + scrollY - 200)")
                        page.wait_for_timeout(200)
                    elif a[0] == "line":          # click on an empty line
                        y = t.rows(lang)[a[1]]
                        page.mouse.click(t.box(f"#ce-panel-{lang} textarea")[0] + 60, sum(y) / 2)
                    elif a[0] == "show":
                        page.locator(a[1]).evaluate("e => window.scrollTo(0, e.getBoundingClientRect().top + scrollY - 200)")
                    elif a[0] == "file":
                        page.set_input_files("#ce-file", str(PHOTO))
                        page.wait_for_timeout(400)
                    elif a[0] == "zip":
                        with page.expect_download() as d:
                            page.click("[data-download]")
                        d.value.save_as(OUT / f"{name}.zip")
                        page.evaluate("document.activeElement.blur()")
                        page.evaluate("window.scrollTo(0, document.querySelector('.ce-toolbar').getBoundingClientRect().top + scrollY - 200)")
                        page.wait_for_timeout(300)
                    elif a[0] == "link":
                        page.evaluate("window.open = () => null")
                        t.frame().locator(a[1]).first.click()
                        page.wait_for_timeout(400)
                    elif a[0] == "jump":
                        t.frame().locator("body").evaluate("() => scrollTo(0, 0)")
                        t.frame().locator(a[1]).first.click()
                        page.wait_for_timeout(400)
                    elif a[0] == "drag":
                        t.top()
                        t.width(a[1])
                    elif a[0] == "run":
                        t.run()
                    elif a[0] == "full":
                        page.set_viewport_size({"width": a[1], "height": a[2]})
                        page.click("[data-full]")
                        t.frame().locator("body").evaluate("() => scrollTo(0, 0)")
                        page.wait_for_timeout(500)
                    elif a[0] == "size":
                        page.set_viewport_size({"width": a[2], "height": a[3]})
                        page.wait_for_timeout(300)
                        t.width(a[1])
                        st["at"] = a[1]
                    elif a[0] == "exit":
                        page.click("[data-full]")
                        page.set_viewport_size({"width": 1280, "height": 900})
                        page.wait_for_timeout(500)
                        page.evaluate("window.scrollTo(0, document.querySelector('.ce-toolbar').getBoundingClientRect().top + scrollY - 200)")
                        page.mouse.move(2, 2)
                        page.wait_for_timeout(200)
                if st.get("run") and not st.get("norun"):
                    if st.get("button"):
                        page.evaluate("window.scrollTo(0, document.querySelector('.ce-toolbar').getBoundingClientRect().top + scrollY - 200)")
                        page.wait_for_timeout(200)
                        b = t.box(".ce-toolbar")
                        t.snap(name + "-button", [b[0] - 12, b[1] - 12, b[2] + 6, b[3] + 8], [t.box("[data-run]")], "The row of buttons above the code box. The Run button is orange and framed.", pad=7)
                    t.run(st.get("error", False))
                    t.top()
                    for a in st.get("then", []):
                        t.inside(a)
                    t.check(st.get("error", False))
                if st.get("run"):
                    if not st.get("norun") and st["since"]:
                        t.code(name + "-code", lang, st["since"], describe(lang, st["code"][lang], st["since"]))
                    elif not st.get("norun"):
                        t.code(name + "-code", lang, [], describe(lang, st["code"][lang], []))
                    if st.get("error"):
                        t.error(name + "-page", "The end of the preview. " + see)
                        continue
                    t.preview(name + "-page", st["look"], "The preview. " + see, scroll=not st.get("still"))
                elif "sub" in st and "pics" not in st:
                    t.code(name, lang, st["new"], describe(lang, st["code"][lang], st["new"]))
                for what in st.get("pics", []):
                    if what == "code":
                        t.code(name, lang, st.get("lines", []), see, tabs=st.get("tabs", False))
                    elif what == "page":
                        t.check()
                        t.preview(name, st["look"], "The preview. " + see, scroll=not st.get("still"))
                    elif what == "error":
                        t.check(True)
                        t.error(name + "-error", "The end of the preview. " + see)
                    elif what in ("tool", "bar"):
                        b, w = t.box(".ce-toolbar"), t.box(".ce-workspace")
                        if what == "tool":
                            page.evaluate("window.scrollTo(0, document.querySelector('.ce-toolbar').getBoundingClientRect().top + scrollY - 60)")
                            page.wait_for_timeout(200)
                            b, w = t.box(".ce-toolbar"), t.box(".ce-workspace")
                            t.snap(name, [b[0] - 12, b[1] - 12, b[2] + 8, t.box(".ce-tabs")[3] + 260], [], see)
                        else:
                            t.area(lang).evaluate("a => { a.scrollTop = 0; }")
                            page.wait_for_timeout(150)
                            sp = t.box(".ce-split")
                            t.snap(name, [w[0] - 6, w[1] - 6, w[2] + 6, t.box(".ce-preview")[3] + 4], [[sp[0] + 2, sp[1], sp[2] - 2, t.box(".ce-preview")[3] - 4]], see)
                    elif what in ("files", "picked"):
                        page.locator(".ce-images").evaluate("e => window.scrollTo(0, e.getBoundingClientRect().top + scrollY - 200)")
                        page.wait_for_timeout(200)
                        b = t.box(".ce-images")
                        f = t.box(".ce-file")
                        frames = [[f[0], f[1], f[0] + 112, f[3]]] if what == "files" else [t.box(".ce-imagelist li")]
                        t.snap(name, [b[0] - 8, b[1] + 8, b[0] + 560, (f[3] if what == "files" else t.box(".ce-imagelist")[3]) + 16], frames, see)
                    elif what == "status":
                        t.top()
                        b = t.box("[data-status]")
                        t.snap(name, [b[0] - 10, b[1] - 10, b[2] + 10, b[3] + 10], [b], see)
                    elif what in ("saved", "exit", "opened"):
                        b, m = t.box(".ce-toolbar"), t.box("[data-status]")
                        frames = [t.box("label[for='ce-zip']"), m] if what == "opened" else [t.box("[data-download]"), m] if what == "saved" else [t.box("[data-full]")]
                        t.snap(name, [b[0] - 10, b[1] - 12, b[2] + 10, (b[3] if what == "exit" else m[3]) + 10], frames, see)
                    elif what == "fullbar":
                        t.snap(name, [0, 0, 1440, 560], [t.box("[data-full]")], see)
                    elif what == "preview":
                        t.preview(name, st["frame"], "The preview. " + see, scroll=bool(st["frame"]))
                    elif what in ("phone", "device"):
                        t.frame().locator("body").evaluate("() => scrollTo(0, 0)")
                        page.wait_for_timeout(200)
                        t.preview(name, None, see, whole=what == "device")
                for a in st.get("after", []):
                    if a[0] == "middle":
                        page.dblclick(".ce-split", position={"x": 5, "y": 200})
                        page.wait_for_timeout(300)
                        t.top()
        # The pictures of the finished state of each section: the same code, opened in the same tool
        for s in S.SECTIONS:
            p2 = browser.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=3, timezone_id="Europe/London", locale="en-GB")
            p2.add_init_script(CLOCK)
            p2.add_init_script("if (self === top) localStorage.setItem('theme', 'light')")
            p2.goto(URL)
            p2.wait_for_selector(".ce-area")
            p2.set_input_files("#ce-file", [str(p) for p in PHOTOS])
            for lang in S.BLANK:
                p2.click(f"#ce-tab-{lang}")
                p2.fill(f"#ce-panel-{lang} textarea", s["after"][lang])
            p2.focus(".ce-split")
            p2.keyboard.press("Home")
            view, scroll, more = (*s.get("view", (0, 0)), 0)[:3]          # how far to move the bar, and how far to scroll
            for _ in range(abs(view)):
                p2.keyboard.press("Shift+ArrowLeft" if view > 0 else "ArrowRight")
            p2.click("[data-run]")
            p2.wait_for_timeout(1400)
            b = p2.locator(".ce-preview").bounding_box()
            p2.evaluate("y => window.scrollBy(0, y - 150)", b["y"])
            p2.wait_for_timeout(200)
            b = p2.locator(".ce-preview").bounding_box()
            w = b["width"] - (20 if view >= 0 else 6)
            for a in s.get("finish", []):
                Tool.inside(type("Page", (), {"page": p2, "frame": lambda self: p2.frame_locator(".ce-preview")})(), a)
            p2.frame_locator(".ce-preview").locator("body").evaluate("(e, [y, more]) => { if (typeof y === 'string') { e.style.paddingBottom = '900px'; y = document.querySelector(y).getBoundingClientRect().top + scrollY - 12 + more; } scrollTo(0, y); }", [scroll, more])
            p2.wait_for_timeout(150)
            img = Image.open(io.BytesIO(p2.screenshot(clip={"x": b["x"] + 3, "y": b["y"] + 3, "width": w, "height": w * 5 / 8}))).convert("RGB")
            img.save(OUT / f'{s["slug"]}-finished.png')
            META[f'{s["slug"]}-finished'] = {"w": 800, "h": 500, "alt": ""}
            p2.close()
        # The tool with numbered parts (section "Before you start")
        p3 = browser.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=DSF, timezone_id="Europe/London", locale="en-GB")
        p3.add_init_script(CLOCK)
        p3.add_init_script("if (self === top) localStorage.setItem('theme', 'light')")
        p3.goto(URL)
        p3.wait_for_selector(".ce-area")
        p3.add_style_tag(content="header { visibility: hidden !important; }")
        p3.set_input_files("#ce-file", [str(p) for p in PHOTOS])
        for lang in list(S.BLANK)[1:] + ["html"]:
            p3.click(f"#ce-tab-{lang}")
            p3.fill(f"#ce-panel-{lang} textarea", final[lang])
        p3.evaluate("document.querySelector('#ce-panel-html textarea').scrollTop = 0")
        p3.click("[data-run]")
        p3.wait_for_timeout(1400)
        p3.evaluate("window.scrollTo(0, document.querySelector('.ce-toolbar').getBoundingClientRect().top + scrollY - 60)")
        p3.wait_for_timeout(300)
        box = lambda sel: p3.locator(sel).first.bounding_box()
        tb, pv = box(".ce-toolbar"), box(".ce-preview")
        crop = [tb["x"] - 22, tb["y"] - 20, tb["x"] + tb["width"] + 8, pv["y"] + pv["height"] - 60]
        img = Image.open(io.BytesIO(p3.screenshot())).convert("RGB").crop([round(c * DSF) for c in crop])
        img.save(OUT / "tool.png")
        META["tool"] = {"w": round(img.width / DSF), "h": round(img.height / DSF), "alt": ""}
        d, font = ImageDraw.Draw(img), ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 15 * DSF)
        mid = lambda b: (b["x"] + b["width"] / 2, b["y"] + b["height"] / 2)
        corner = lambda b: (b["x"], b["y"] + 2)
        spots = [corner(box("[data-run]")), corner(box("#ce-tab-html")), (box(".ce-panel")["x"] + 330, box(".ce-panel")["y"] + 250), (pv["x"] + pv["width"] - 40, pv["y"] + 345),
                 mid(box(".ce-split")), corner(box("[data-download]")), corner(box("[data-full]"))]
        for n, (x, y) in enumerate(spots, 1):
            x, y, r = (x - crop[0]) * DSF, (y - crop[1]) * DSF, 13 * DSF
            d.ellipse([x - r, y - r, x + r, y + r], fill="#c2410c", outline="white", width=2 * DSF)
            d.text((x, y), str(n), fill="white", font=font, anchor="mm")
        img.save(OUT / "tool-parts.png")
        META["tool-parts"] = {"w": round(img.width / DSF), "h": round(img.height / DSF), "alt": ""}
        browser.close()
    (OUT / "shots.json").write_text(json.dumps(META, indent=1))
    print(len(META), "pictures")


if __name__ == "__main__":
    main()
