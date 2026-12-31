"""Builds every project of 3D Design Intermediate and Advanced in the real 3D tool with real clicks and typing, from the same description as the
written steps (cad_steps.py). Each stage must pass its checks, and its starting point must fail. With --shots it also takes the screenshots.
    python3 generate.py; (cd build && python3 -m http.server 8123)      then:  python3 scripts/test_cad_courses.py 2 3 [--shots] [--only box-2]
Needs Playwright with Chrome, and Pillow for --shots."""
import importlib
import io
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
SHOTS = "--shots" in sys.argv
ONLY = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else ""
MATCH = [{"type": "match", "label": "", "fail": "?"}]
MOUNT = """() => new Promise((done, fail) => {
    document.documentElement.dataset.theme = 'light';
    const host = document.createElement('div'); host.className = 'shot'; host.style.cssText = 'position:fixed;inset:0;z-index:99999;background:#fff;padding:20px;overflow:auto';
    document.body.append(host);
    const m = document.createElement('div'); host.append(m);
    window.CadCourse.editor(m, {task: {cad: {}, checks: []}, taskId: 'x'}, {progress: {code: {}}, saveProgress() {}});
    const t = setInterval(() => { if (window.CadCourse.tool()) { clearInterval(t); setTimeout(done, 800); } }, 100);
    setTimeout(fail, 30000);
})"""


class Tool:
    """The 3D tool, used as a learner uses it."""
    def __init__(self, page, scope=".shot"):
        self.page, self.scope = page, scope

    def at(self, sel):
        return self.page.locator(f"{self.scope} {sel}")

    def type(self, box, value):
        box.fill(str(value))
        box.press("Tab")

    def section(self, name):
        s = self.at(".c3-section").filter(has=self.page.locator("h3", has_text=name)).first
        fold = s.locator("xpath=ancestor::details[1]")
        if fold.count() and not fold.evaluate("d => d.open"):
            fold.locator("summary").click()
        return s

    def do(self, op):
        k, a = op[0], op[1:]
        items = self.at(".c3-list .c3-item")
        if k == "add":
            b = self.at(".c3-shape").filter(has=self.page.get_by_text(a[0], exact=True))
            if not b.is_visible():         # a narrow screen shows one kind of shape at a time
                self.at(f'[data-tab="{"draw" if a[0] == "Text" else "flat" if a[0] in ("Star", "Heart", "Hexagon") else "solid"}"]').click()
            b.click()
        elif k == "field":
            label = self.at("label.c3-field").filter(has=self.page.locator("span", has_text=a[0])).first
            self.type(label.locator("input"), a[1])
        elif k == "text":
            self.at("textarea").fill(a[0])
            self.page.wait_for_timeout(500)
        elif k == "font":
            self.at("label.c3-field").filter(has=self.page.locator("span", has_text="Font")).locator("select").select_option(a[0])
            self.page.wait_for_timeout(500)
        elif k == "bold":
            self.at("button.c3-bold").click()
            self.page.wait_for_timeout(300)
        elif k == "turn":
            self.type(self.section("Turn (degrees)").locator("input").nth(a[0]), a[1])
        elif k == "pos":
            self.type(self.section("Position (mm)").locator("input").nth(a[0]), a[1])
        elif k == "flip":
            self.section("Flip").locator("button").nth(a[0]).click()
        elif k == "colour":
            self.at(f'button.c3-colour[aria-label="{a[0]}"]').click()
        elif k == "do":
            self.at(f'[data-do="{a[0]}"]').click()
        elif k == "align":
            self.at(".c3-align button").nth(a[0] * 3 + a[1]).click()
        elif k == "all":
            self.at('[data-do="several"]').click()
            self.at('[data-do="all"]').click()
        elif k == "one":
            items.nth(a[0]).click()
        elif k == "pick":
            self.at('[data-do="several"]').click()
            self.at('[data-do="none"]').click()
            for i in a[0]:
                items.nth(i).click()
        elif k == "done":
            self.at('[data-do="several"]').click()
        else:
            raise SystemExit(f"unknown move {op}")

    def put(self, specs):
        self.page.evaluate("async s => { const t = CadCourse.tool(); await CadCourse.put(s ? CadCourse.build(t.core, s) : [], 'x'); }", specs)

    def mark(self, cad, checks):
        return self.page.evaluate("""([cad, checks]) => { const t = CadCourse.tool(); return CadCourse.mark(t.core, t.design(), checks, {answer: cad.answer, given: [], exported: ''}); }""", [cad, checks])


def tasks(course):
    """{name: (stage, checks)}"""
    m = importlib.import_module(f"cad_course{course}_builds")
    return {k: (v, m.CHECKS[k]) for k, v in m.T.items()}


def main():
    bad = 0
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        page = browser.new_page(viewport={"width": 1280, "height": 1000}, device_scale_factor=2)
        page.goto("http://localhost:8123/cad-course/meet-the-designer.html")
        page.evaluate(MOUNT)
        tool = Tool(page)
        for course in [a for a in sys.argv[1:] if a in "23"]:
            last = {}
            for name, (stage, checks) in tasks(course).items():
                cad = stage["cad"]
                if ONLY and not name.startswith(ONLY):
                    continue
                page.evaluate("s => CadCourse.letters(s)", cad.get("start", []) + cad["answer"])
                tool.put(cad.get("start"))
                before = tool.mark(cad, checks)
                if cad.get("run") and cad["run"] in last and not ONLY:       # carry on from the design that the clicks made, as a learner does
                    page.evaluate("async d => { const t = CadCourse.tool(); await CadCourse.put(t.core.clean(d, t.core.loadMeshes({})), 'x'); }", last[cad["run"]])
                try:
                    for n, ops in enumerate(stage["ops"], 1):
                        for op in ops:
                            tool.do(op)
                        if SHOTS and (course, name, n) in SCREENS:
                            screen(page, course, *SCREENS[(course, name, n)])
                except Exception as e:
                    print(f"FAIL {course} {name} step {n} {op}: {str(e)[:300]}")
                    bad += 1
                    continue
                got = tool.mark(cad, checks)
                same = tool.mark(cad, MATCH)[0]
                info = page.evaluate("() => { const t = CadCourse.tool(), d = t.design(), s = t.core.stl(d.shapes); return {pieces: s.pieces, size: s.box.max.map((v, i) => +(v - s.box.min[i]).toFixed(2)), low: +s.box.min[2].toFixed(2), n: t.core.countAll(d.shapes), names: d.shapes.map(o => o.name + (o.hole ? ' (hole)' : ''))}; }")
                last[cad.get("run")] = page.evaluate("() => CadCourse.tool().design().shapes")
                fails = [r["message"] for r in got if not r["ok"]]
                ok = not fails and same["ok"] and not all(r["ok"] for r in before)
                bad += not ok
                print(("ok  " if ok else "FAIL"), course, name, info, fails, "" if same["ok"] else "NOT THE ANSWER: " + same["message"], "START PASSES" if all(r["ok"] for r in before) else "")
                if SHOTS:
                    shot(page, course, name, "back" if name == "hinge-4" else "home")
                    if name == "box-3":
                        shot(page, course, name, "bottom", "box-3-below")
        browser.close()
    print("Problems:", bad)
    sys.exit(bool(bad))


# (course, stage, step): (file name, what gets an orange ring). A picture of the whole tool while a new button is in use.
SCREENS = {
    ("2", "pegs", 3): ("tool-duplicate", '[data-do="copy"]'), ("2", "pen-3", 1): ("tool-group-holes", ".c3-list"), ("2", "sign-1", 3): ("tool-line-up", ".c3-align"),
    ("2", "sign-2", 3): ("tool-stencil", "button.c3-bold"), ("2", "hook-2", 1): ("tool-flip", '.c3-fold:has(h3:text-is("Flip"))'), ("2", "tight-lid", 1): ("tool-ungroup", ".c3-list"),
    ("3", "lantern-2", 2): ("tool-turn-copy", '.c3-section:has(h3:text-is("Turn (degrees)"))'), ("3", "gears-1", 1): ("tool-star", '.c3-section:has(h3:text-is("Shape"))'),
    ("3", "cage-2", 3): ("tool-inside-out", '[data-do="hole"]'), ("3", "hinge-3", 5): ("tool-list", ".c3-list"),
}


def screen(page, course, name, ring):
    from PIL import Image
    page.mouse.move(5, 5)
    spot = page.locator(".shot " + ring).first
    spot.scroll_into_view_if_needed()
    spot.evaluate("e => { e.style.outline = '4px solid #e8590c'; e.style.outlineOffset = '2px'; }")
    page.wait_for_timeout(400)
    img = Image.open(io.BytesIO(page.locator(".shot [data-stage]").screenshot())).convert("RGB")
    w, h = img.size
    out = ROOT / "images" / f"cad-course-{course}"
    img.crop((0, 0, w, min(h, w * 780 // 1200))).resize((1200, min(780, h * 1200 // w)), Image.LANCZOS).save(out / f"{name}.webp", quality=86, method=6)
    print("      picture", name, img.size)
    spot.evaluate("e => { e.style.outline = ''; e.style.outlineOffset = ''; }")


def shot(page, course, name, view="home", save=""):
    """The finished stage in the 3D view, 800 x 600, framed like the pictures of 3D Design Basic."""
    from PIL import Image
    page.evaluate("""view => { const t = CadCourse.tool(), f = document.querySelector('.shot [data-frame]');
        const n = document.querySelector('.shot [data-do="none"]'), s = document.querySelector('.shot [data-do="several"]'); s.click(); n.click(); s.click();
        f.style.cssText = 'width:800px;height:600px'; f.querySelectorAll('[data-pick],[data-zoom]').forEach(e => { e.style.display = 'none'; });
        t.view.resize(); t.view.look(view); t.view.fit(); t.view.zoom(0.86); }""", view)
    page.wait_for_timeout(400)
    img = Image.open(io.BytesIO(page.locator(".shot [data-frame]").screenshot())).convert("RGB").resize((800, 600), Image.LANCZOS)
    out = ROOT / "images" / f"cad-course-{course}"
    out.mkdir(parents=True, exist_ok=True)
    img.save(out / f"{save or name}.webp", quality=86, method=6)
    page.evaluate("""() => { const f = document.querySelector('.shot [data-frame]'); f.style.cssText = ''; f.querySelectorAll('[data-pick],[data-zoom]').forEach(e => { e.style.display = ''; }); CadCourse.tool().view.resize(); }""")


if __name__ == "__main__":
    main()
