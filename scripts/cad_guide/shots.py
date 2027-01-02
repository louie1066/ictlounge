"""Builds the five projects in the real 3D CAD Designer with real clicks and typing, one step at a time (projects.py), and takes the
picture of each step. Also saves each finished design and its export message in models.json.
First build the site and serve it:  python3 generate.py && (cd build && python3 -m http.server 8123)
    python3 scripts/cad_guide/shots.py OUT_FOLDER [--guide=2] [slug ...]          --guide=2: Five Useful 3D Models (projects2.py)
Only the camera is moved by code; everything else is pressed and typed as the step says. Needs Playwright with Chrome, and Pillow."""
import io
import json
import pathlib
import sys

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
if "--guide=2" in sys.argv:
    sys.argv.remove("--guide=2")
    import projects2 as P
elif "--guide=3" in sys.argv:
    sys.argv.remove("--guide=3")
    import projects3 as P
elif "--guide=4" in sys.argv:
    sys.argv.remove("--guide=4")
    import projects4 as P
else:
    import projects as P

OUT = pathlib.Path(sys.argv[1])
ONLY = sys.argv[2:]
URL = "http://localhost:8123/tools/3d-designer.html"
DSF = 3
ORANGE = "#e8590c"

HOOK = """(() => { let real; Object.defineProperty(window, 'CadView', { configurable: true, get: () => real && function (a, b, c, app) { const v = real(a, b, c, app); window.__view = v; window.__app = app; window.__core = b; return v; }, set: f => { real = f; } }); })()"""
CLOSE = """() => {      // a small shape: move the camera near it, so the handles do not cover it. False if the shape is not small
    const chosen = __app.shapes().filter(o => __app.selection().has(o.id)), side = b => Math.max(...b.max.map((v, i) => v - b.min[i]));
    if (chosen.length !== 1) return false;
    const mine = side(__view.box(chosen[0])), all = Math.max(...__app.shapes().map(o => side(__view.box(o))));
    if (mine > 18 || mine * 2.6 > all) return false;
    __view.fit(); __view.zoom(mine < 4 ? 1.3 : mine < 8 ? 2.1 : 1.9); __view.sync(); return true; }"""
FIT = """zoom => { const s = __app.selection(), keep = [...s]; s.clear(); __view.fit(); keep.forEach(i => s.add(i)); __view.zoom(zoom); __view.sync(); }"""


class Tool:
    def __init__(self, browser, width=960, height=1500):
        self.page = page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=DSF)
        page.add_init_script(HOOK)
        page.add_init_script("localStorage.setItem('theme', 'light')")
        page.goto(URL)
        page.wait_for_selector(".c3-shape img")
        page.wait_for_timeout(500)
        page.evaluate("""() => { const c = document.querySelector('.c3'); document.body.append(c); [...document.body.children].forEach(e => { if (e !== c) { e.style.visibility = 'hidden'; } }); c.style.cssText = 'position:absolute;left:0;top:0;width:940px;padding:10px;background:#fff;z-index:99999';
            window.scrollTo(0, 0); }""")
        page.wait_for_timeout(500)
        if hasattr(P, "project_blocks"):      # guide 3: a long list of shapes is shown in full
            page.add_style_tag(content=".c3-list, .c3-panel { max-height: none !important; }")

    def field(self, section, label):
        box = self.page.locator(".c3-panel section", has=self.page.locator("h3", has_text=section)).first
        return box.locator("label", has=self.page.get_by_text(label, exact=True)).locator("input")

    def type(self, section, label, value):
        f = self.field(section, label)
        f.click(click_count=3)
        f.fill(str(value))
        f.press("Enter")

    def click(self, sel):
        self.page.locator(sel).first.click()

    def list_item(self, name):
        item = self.page.locator(".c3-list .c3-item").get_by_text(name, exact=True)
        assert item.count() == 1, (name, item.count(), self.page.locator(".c3-list").inner_text())
        item.click()

    def section(self, name):
        return self.page.locator(".c3-panel section", has=self.page.locator("h3", has_text=name)).first

    def do(self, s):
        """Does one step. Gives the parts of the tool to show beside the view: [(locator to crop, [locators to frame])]."""
        k, page = s["do"], self.page
        act = lambda name: page.locator(f'[data-do="{name}"]')
        if k == "add":
            b = page.locator(".c3-shape", has=page.get_by_text(s["shape"], exact=True))
            assert b.count() == 1, s
            b.click()
            show = [(b, [b])]
            if s["colour"]:
                c = page.locator(f'.c3-colour[title="{s["colour"]}"]')
                c.click()
                show.append((self.section("Colour"), [page.locator(f'.c3-colour[title="{s["colour"]}"]')]))
            return show
        if k in ("size", "pos"):
            name = "Size (mm)" if k == "size" else "Position (mm)"
            for label, v in zip(("Width", "Depth", "Height") if k == "size" else ("Left / right", "Front / back", "Above base"), s["v"]):
                self.type(name, label, v)
            return [(self.section(name), [self.field(name, l) for l in (("Width", "Depth", "Height") if k == "size" else ("Left / right", "Front / back", "Above base"))])]
        if k == "turn":
            self.type("Turn (degrees)", P.AXES[s["axis"]], s["angle"])
            return [(self.section("Turn (degrees)"), [self.field("Turn (degrees)", P.AXES[s["axis"]])])]
        if k == "setting":
            self.type("Shape", s["name"], s["v"])
            return [(self.section("Shape"), [self.field("Shape", s["name"])])]
        if k == "letters":
            self.type("Words", "Letter height (mm)", s["v"])
            return [(self.section("Words"), [self.field("Words", "Letter height (mm)")])]
        if k == "thick":
            self.type("Size (mm)", "Thickness", s["v"])
            return [(self.section("Size (mm)"), [self.field("Size (mm)", "Thickness")])]
        if k == "text":
            t = page.locator(".c3-panel textarea")
            t.click(click_count=3)
            t.press("Control+a")
            t.press("Delete")
            t.press_sequentially(s["v"], delay=40)
            page.wait_for_timeout(500)
            return [(self.section("Words"), [t])]
        if k == "dup":
            self.before = (self.shot(page.locator(".c3-bar--edit[data-editbar]"), [act("copy")]),)     # the button as it looks when you press it
            for _ in range(s["times"]):
                act("copy").click()
            return "before"
        if k == "hole":
            self.before = (self.shot(page.locator(".c3-bar--edit[data-editbar]"), [act("hole")]),)
            act("hole").click()
            return "before"
        if k == "flip":
            fold = page.locator(".c3-fold", has=page.get_by_text("Flip and centre", exact=True))
            if not fold.evaluate("e => e.open"):
                fold.locator("summary").click()
            b = self.section("Flip").get_by_text(s["way"], exact=True)
            b.click()
            return [(self.section("Flip"), [self.section("Flip").get_by_text(s["way"], exact=True)])]
        if k == "move":
            self.type("Position (mm)", s["name"], s["v"])
            return [(self.section("Position (mm)"), [self.field("Position (mm)", s["name"])])]
        if k == "pick":
            act("several").click()
            for n in s["names"]:
                self.list_item(n)
            page.wait_for_timeout(150)
            return [(page.locator("[data-pick]"), []), (self.section("Shapes in your design"), [page.locator(".c3-list .c3-item").get_by_text(n, exact=True) for n in s["names"]])]
        if k == "lineup":
            grid = page.locator(".c3-align button")
            for a, i in s["rows"]:
                assert grid.nth(a * 3 + i).inner_text() == P.ALIGN[a][i]
                grid.nth(a * 3 + i).click()
            self.before = (self.shot(self.section("Line up"), [grid.nth(a * 3 + i) for a, i in s["rows"]]), self.shot(page.locator("[data-pick]"), [act("several")], pad=0))
            assert act("several").inner_text().strip() == "Done"
            act("several").click()
            return "before"
        if k == "centre":
            fold = page.locator(".c3-fold", has=page.get_by_text("Flip and centre", exact=True))
            if not fold.evaluate("e => e.open"):
                fold.locator("summary").click()
            b = fold.get_by_text("Centre on the plate", exact=True)
            b.click()
            return [(self.section("Line up"), [b])]
        if k == "view":
            box = page.locator("[data-view]")
            box.select_option(label=s["way"])
            return [(page.locator(".c3-bar--view"), [box])]
        if k == "choose":
            item = page.locator(".c3-list .c3-item").get_by_text(s["name"], exact=True).nth(s["nth"] or 0)
            item.click()
            return [(self.section("Shapes in your design"), [item])]
        if k in ("join", "all"):
            act("several").click()
            if k == "all":
                act("all").click()
            for n in s.get("names", []):
                self.list_item(n)
                page.locator(".c3-list").evaluate("(e, n) => { const i = [...e.children].find(x => x.textContent === n); e.scrollTop = i.offsetTop - e.offsetTop - 8; }", n)
            page.wait_for_timeout(150)
            self.before = (self.shot(page.locator("[data-pick]"), [act("all")] if k == "all" else [], pad=0),
                           self.shot(self.section("Shapes in your design"), [page.locator(".c3-list .c3-item").get_by_text(n, exact=True) for n in s["names"]]) if k == "join" else None,
                           self.shot(page.locator(".c3-bar--edit[data-editbar]"), [act("group")]))
            act("group").click()
            return "before"
        if k == "goal":      # guide 4: the reader works out these steps alone, so there is only a picture of the result
            self.quiet = True
            for one in s["steps"]:
                self.do(one)
            self.quiet = False
            return []
        if k == "ungroup":
            self.before = (self.shot(act("ungroup"), [act("ungroup")]),)
            act("ungroup").click()
            return "before"
        if k == "delete":
            if s["picked"]:
                self.entry(s["picked"]).click()
            act("delete").click()
            return []
        if k in ("part", "again", "fuse", "place"):
            return self.bench(s)
        if k == "peek":
            b = page.locator("[data-frame]").bounding_box()
            page.mouse.click(b["x"] + b["width"] - 14, b["y"] + 60)
            page.wait_for_timeout(200)
            assert page.evaluate("__app.selection().size") == 0
            box = page.locator("[data-view]")
            box.select_option(label=s["way"])
            self.before = (self.shot(page.locator(".c3-bar--view label", has=box), [box], pad=3),)
            return "before"
        if k == "look":
            b = page.locator("[data-frame]").bounding_box()
            page.mouse.click(b["x"] + b["width"] - 14, b["y"] + 60)
            page.wait_for_timeout(200)
            assert page.evaluate("__app.selection().size") == 0
            act("fit").click()
            return []
        raise ValueError(k)

    def entry(self, named):
        """One shape in the list, by its name and its place among the shapes with that name."""
        item = self.page.locator(".c3-list .c3-item").get_by_text(named[0], exact=True)
        assert item.count() == 1 if named[1] is None else item.count() > named[1], (named, item.count(), self.page.locator(".c3-list").inner_text())
        return item.nth(named[1] or 0)

    def bench(self, s):
        """The actions of guide 3 (bench.py). The boxes are filled in the order of the sentence, and the pictures show them together."""
        k, page = s["do"], self.page
        act = lambda name: page.locator(f'[data-do="{name}"]')
        if k == "fuse":
            act("several").click()
            if s["all"] or s["rest"]:
                act("all").click()
            for n in [] if s["all"] else s["rest"] or s["names"]:
                self.entry(n).click()
            page.mouse.move(1, 1)
            page.wait_for_timeout(250)
            before = [self.shot(page.locator("[data-pick]"), [act("all")] if s["all"] or s["rest"] else [], pad=0)]
            if not s["all"]:
                every = s["names"] + ([s["kept"]] if s["kept"] else [])
                assert page.evaluate("__app.selection().size") == len(every), s
                before.append(self.shot(self.section("Shapes in your design"), [self.entry(n) for n in s["rest"] or s["names"]]))
            before.append(self.shot(act("group"), [act("group")]))
            act("group").click()
            assert page.evaluate("[...__app.selection()].length") == 1, s
            if s["hole"]:
                before.append(self.shot(act("hole"), [act("hole")]))
                act("hole").click()
            self.before = tuple(before)
            return "before"
        before = []
        if k == "part":
            b = page.locator(".c3-shape", has=page.get_by_text(s["shape"], exact=True))
            assert b.count() == 1, s
            b.click()
            before.append(self.shot(b, [b]))
        if k == "again":
            before.append(self.shot(act("copy"), [act("copy")]))
            for _ in range(s["times"]):
                act("copy").click()
        if k == "place" and s["picked"]:
            item = self.entry(s["picked"])
            item.click()
            page.mouse.move(1, 1)
            page.wait_for_timeout(250)
            before.append(self.shot(self.section("Shapes in your design"), [item]))
        show = []
        if s.get("colour"):
            page.locator(f'.c3-colour[title="{s["colour"]}"]').click()
        for name, v in s.get("sets", {}).items():
            self.type("Shape", name, v)
        if s["size"]:
            for label, v in zip(("Width", "Depth", "Height"), s["size"]):
                self.type("Size (mm)", label, v)
        for axis, v in s["turn"].items():
            self.type("Turn (degrees)", P.AXES[axis], v)
        if s.get("flip"):
            fold = page.locator(".c3-fold", has=page.get_by_text("Flip and centre", exact=True))
            if not fold.evaluate("e => e.open"):
                fold.locator("summary").click()
            for way in s["flip"]:
                self.section("Flip").get_by_text(way, exact=True).click()
        if s["at"]:
            for label, v in zip(("Left / right", "Front / back", "Above base"), s["at"]):
                self.type("Position (mm)", label, v)
        if s.get("colour"):
            c = self.shot(self.section("Colour"), [page.locator(f'.c3-colour[title="{s["colour"]}"]')])
            before.append((before.pop(), c))      # side by side
        if s.get("sets"):
            show.append(self.shot(self.section("Shape"), [self.field("Shape", n) for n in s["sets"]]))
        if s["size"]:
            show.append(self.shot(self.section("Size (mm)"), [self.field("Size (mm)", n) for n in ("Width", "Depth", "Height")]))
        if s["turn"]:
            show.append(self.shot(self.section("Turn (degrees)"), [self.field("Turn (degrees)", P.AXES[a]) for a in s["turn"]]))
        if s.get("flip"):
            show.append(self.shot(self.section("Flip"), [self.section("Flip").get_by_text(w, exact=True) for w in s["flip"]]))
        if s["at"]:
            show.append(self.shot(self.section("Position (mm)"), [self.field("Position (mm)", n) for n in ("Left / right", "Front / back", "Above base")]))
        if s.get("hole"):
            show.append(self.shot(act("hole"), [act("hole")]))
            act("hole").click()
            assert page.evaluate("__app.shapes().filter(o => __app.selection().has(o.id)).every(o => o.hole)"), s
        self.before = tuple(before + show)
        return "before"

    def shot(self, loc, frames=(), pad=6):
        """A crop of the page round an element, with an orange frame round what to press or type in."""
        if getattr(self, "quiet", False):
            return None
        b = loc.bounding_box()
        kids = [f.bounding_box() for f in frames]
        full = Image.open(io.BytesIO(self.page.screenshot())).convert("RGB")
        pen = ImageDraw.Draw(full)
        for f in kids:
            pen.rounded_rectangle([(f["x"] - 3) * DSF, (f["y"] - 3) * DSF, (f["x"] + f["width"] + 3) * DSF, (f["y"] + f["height"] + 3) * DSF], 7 * DSF, outline=ORANGE, width=int(2.4 * DSF))
        return full.crop([round(max(0, v) * DSF) for v in (b["x"] - pad, b["y"] - pad, b["x"] + b["width"] + pad, b["y"] + b["height"] + pad)])


def trim(img):
    """Cuts white space from the right and the bottom."""
    from PIL import ImageChops
    box = ImageChops.difference(img, Image.new("RGB", img.size, img.getpixel((img.width - 1, img.height - 1)))).getbbox()
    pad = 6 * DSF
    return img.crop((0, 0, min(img.width, box[2] + pad), min(img.height, box[3] + pad))) if box else img


def view_shot(t, final=False):
    f = t.page.locator("[data-frame]")
    img = Image.open(io.BytesIO(f.screenshot())).convert("RGB")
    w, h = img.size
    return img


def row(parts):
    """Two crops next to each other, as one picture."""
    parts = [trim(p) for p in parts]
    out = Image.new("RGB", (sum(p.width for p in parts) + 8 * DSF * (len(parts) - 1), max(p.height for p in parts)), "#ffffff")
    x = 0
    for p in parts:
        out.paste(p, (x, (out.height - p.height) // 2))
        x += p.width + 8 * DSF
    return out


def beside_tall(parts, view):
    """As beside(), for a step with many settings (guide 3): the 3D view keeps its size, in the middle of the height."""
    gap, side = 10 * DSF, 320 * DSF
    left_w, left_h = max(p.width for p in parts), sum(p.height for p in parts) + gap * (len(parts) - 1)
    w, h = view.size
    cut = view.crop((58 * DSF, 52 * DSF, w - 58 * DSF, h - 52 * DSF))
    edge = min(cut.width, cut.height)
    cut = cut.crop(((cut.width - edge) // 2, (cut.height - edge) // 2, (cut.width + edge) // 2, (cut.height + edge) // 2)).resize((side, side), Image.LANCZOS)
    high = max(side, left_h)
    out = Image.new("RGB", (left_w + 12 * DSF + side, high), "#ffffff")
    y = (high - left_h) // 2
    for p in parts:
        out.paste(p, (0, y))
        y += p.height + gap
    out.paste(cut, (left_w + 12 * DSF, (high - side) // 2))
    return out


def beside(parts, view):
    """The parts of the tool (left, one under the other) and the 3D view (right), as crops with a white gap. The view is cut so
    that the buttons on its edges are not half in the picture."""
    gap = 12 * DSF
    left_w, left_h = max(p.width for p in parts), sum(p.height for p in parts) + gap * (len(parts) - 1)
    w, h = view.size
    x, y = 58 * DSF, 52 * DSF
    cut = view.crop((x, y, w - x, h - y))
    high = max(260 * DSF, left_h)
    cut = cut.resize((round(cut.width * high / cut.height), high), Image.LANCZOS)
    out = Image.new("RGB", (left_w + gap + cut.width, high), "#ffffff")
    y = (high - left_h) // 2
    for p in parts:
        out.paste(p, (0, y))
        y += p.height + gap
    out.paste(cut, (left_w + gap, 0))
    return out


def window_shot(t, out):
    """The whole tool with the finished trophy selected: tool.png for the cover, and tool-parts.png with numbers on its parts."""
    from PIL import ImageFont
    page = t.page
    page.set_viewport_size({"width": 1240, "height": 1500})
    page.evaluate("""() => { const c = document.querySelector('.c3'); c.style.width = '1160px'; document.querySelector('[data-frame]').style.height = '540px'; __view.resize(); }""")
    page.wait_for_timeout(300)
    page.locator(".c3-list .c3-item").first.click()
    page.evaluate(FIT, 0.85)
    page.mouse.move(1, 1)
    page.wait_for_timeout(300)
    stage = page.locator("[data-stage]")
    b = stage.bounding_box()
    img = Image.open(io.BytesIO(stage.screenshot())).convert("RGB")
    bottom = page.locator("[data-status]").bounding_box()
    img = img.crop((0, 0, img.width, round((bottom["y"] + bottom["height"] - b["y"] + 4) * DSF)))
    img.save(out / "tool.png")
    pen = ImageDraw.Draw(img)
    font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 21 * DSF)
    spots = [('[data-set="solid"]', .93, .02), ("[data-frame]", .2, .62), ("[data-editbar]", .62, .5), ("[data-panel]", .9, .04), ('[data-do="several"]', 1.12, .5), (".c3-zoom", -.45, .5), ("[data-snap]", 1.25, .5), ('[data-do="redo"]', 1.25, .5)]
    for n, (sel, dx, dy) in enumerate(spots, 1):
        k = page.locator(sel).first.bounding_box()
        x, y = (k["x"] - b["x"] + k["width"] * dx) * DSF, (k["y"] - b["y"] + k["height"] * dy) * DSF
        rad = 17 * DSF
        x, y = max(rad, min(img.width - rad, x)), max(rad, y)
        pen.ellipse((x - rad, y - rad, x + rad, y + rad), fill="#c2410c", outline="#ffffff", width=2 * DSF)
        pen.text((x, y), str(n), fill="#ffffff", font=font, anchor="mm")
    img.save(out / "tool-parts.png")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    models_file = OUT / "models.json"
    models = json.loads(models_file.read_text()) if models_file.exists() else {}
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        for project in P.PROJECTS:
            slug = project["slug"]
            if ONLY and slug not in ONLY:
                continue
            t = Tool(browser)
            for s in project["steps"]:
                if s["do"] == "head":
                    continue
                show = t.do(s)
                if s["do"] == "peek" and s["focus"] is not None:
                    t.page.evaluate("([i, z]) => { const k = __app.selection(); k.add(__app.shapes()[i].id); __view.fit(); k.clear(); __view.zoom(z); __view.sync(); }", [s["focus"], s["zoom"]])
                elif not t.page.evaluate(CLOSE):
                    t.page.evaluate(FIT, s.get("zoom", 1.12))
                t.page.mouse.move(1, 1)
                t.page.wait_for_timeout(200)
                name = OUT / f'{slug}-{s["n"]:02d}.png'
                if s["do"] == "pick":          # the picture of this bar is beside the view already
                    t.page.evaluate("document.querySelector('[data-pick]').style.visibility = 'hidden'")
                view = view_shot(t)
                t.page.evaluate("document.querySelector('[data-pick]').style.visibility = ''")
                if s["do"] == "goal":          # only the result, with nothing selected
                    t.page.evaluate("() => { window.__kept = [...__app.selection()]; __app.selection().clear(); __view.sync(); }")
                    if s.get("way"):
                        t.page.locator("[data-view]").select_option(label=s["way"])
                    t.page.evaluate(FIT, s.get("zoom", 1.0))
                    t.page.wait_for_timeout(200)
                    view = view_shot(t)
                    view.crop((58 * DSF, 52 * DSF, view.width - 58 * DSF, view.height - 52 * DSF)).save(name)
                    t.page.evaluate("() => { __kept.forEach(i => __app.selection().add(i)); __view.sync(); }")
                    if s.get("way"):
                        t.page.locator("[data-view]").select_option(label="Corner")
                elif s["do"] == "look":          # the whole view, with the button that was pressed
                    view.close()
                    t.shot(t.page.locator("[data-frame]"), [t.page.locator('[data-do="fit"]')], pad=0).save(name)
                else:
                    parts = [row(x) if isinstance(x, tuple) else trim(x) for x in t.before if x] if show == "before" else [trim(t.shot(a, f)) for a, f in show]
                    (beside_tall if s["do"] in ("part", "again", "fuse", "place", "peek", "ungroup") else beside)(parts, view).save(name)
                if s["do"] == "peek":
                    t.page.locator("[data-view]").select_option(label="Corner")
            if slug == getattr(P, "COVER", P.PROJECTS[-1]["slug"]):
                window_shot(t, OUT)
                t.page.evaluate("() => { __app.selection().clear(); __view.sync(); }")
            t.page.evaluate("() => { __app.selection().clear(); __view.sync(); }")
            # The finished model on its own: the buttons over the view are hidden for this one picture
            t.page.evaluate("""() => { const f = document.querySelector('[data-frame]'); f.style.width = '800px'; f.style.height = '500px'; f.style.position = 'fixed'; f.style.left = f.style.top = '0'; f.style.zIndex = 99;
                f.querySelectorAll('[data-pick],[data-zoom]').forEach(e => { e.style.visibility = 'hidden'; }); __view.resize(); }""")
            t.page.evaluate(FIT, project.get("zoom", 0.72))
            t.page.wait_for_timeout(300)
            view_shot(t).save(OUT / f"{slug}-finished.png")
            t.page.locator("[data-view]").evaluate("(e, way) => { e.value = way; e.dispatchEvent(new Event('change')); }", project.get("end", "Front").lower())
            t.page.evaluate(FIT, project.get("zoom", 0.72))
            t.page.wait_for_timeout(300)
            view_shot(t).save(OUT / f"{slug}-front.png")
            with t.page.expect_download() as got:
                t.page.evaluate("document.querySelector('[data-do=stl]').click()")
            got.value.save_as(OUT / f"{slug}.stl")
            models[slug] = {"export": t.page.locator("[data-status]").inner_text(), "shapes": t.page.evaluate("JSON.parse(JSON.stringify(__app.shapes()))")}
            print(slug, project["count"], "steps.", models[slug]["export"], flush=True)
            t.page.close()
        browser.close()
    models_file.write_text(json.dumps(models))


if __name__ == "__main__":
    main()
