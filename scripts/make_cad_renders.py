"""Takes the pictures of 3D Design Basic (images/cad-course/*.webp) from the real 3D tool, with the shapes in make_cad_course.py.
First build the site (generate.py) and serve it:  cd build && python3 -m http.server 8123
Needs Playwright with Chrome, and Pillow."""
import importlib.util
import io
import json
import pathlib

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "cad-course"
spec = importlib.util.spec_from_file_location("course", ROOT / "scripts" / "make_cad_course.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
tasks = {s["cad"]["name"]: s for part in (C.S1, C.S2, C.S3, C.S4) for l in part for s in l["steps"] if s["type"] == "code"}
TEXT = {"t": "text", "letter": 14, "thick": 4, "params": {"text": "ALEX"}, "color": C.RED}
FONT = next(p for p in pathlib.Path("/usr/share/fonts").rglob("*Sans-Bold.ttf"))


def flat(img):
    return Image.open(io.BytesIO(img)).convert("RGB")


def save(img, name, size):
    img.resize(size, Image.LANCZOS).save(OUT / f"{name}.webp", quality=86, method=6)
    print(name, (OUT / f"{name}.webp").stat().st_size // 1024, "KB")


def pair(a, b, labels, name):
    """Two square pictures side by side, with a label under each."""
    out = Image.new("RGB", (1000, 480), "#ffffff")
    pen, font = ImageDraw.Draw(out), ImageFont.truetype(str(FONT), 26)
    for k, (img, text) in enumerate(((a, labels[0]), (b, labels[1]))):
        w, h = img.size
        cut = img.crop(((w - h * 490 // 430) // 2, 0, (w + h * 490 // 430) // 2, h)).resize((490, 430), Image.LANCZOS)
        out.paste(cut, (k * 510, 0))
        pen.text((k * 510 + 245, 456), text, fill="#1e293b", font=font, anchor="mm")
    save(out, name, (1000, 480))


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 1280, "height": 1000}, device_scale_factor=2)
    page.goto("http://localhost:8123/cad-course/meet-the-designer.html")
    page.evaluate("""() => new Promise((done, fail) => {   // any task page will do: put the tool on the page by itself
        document.documentElement.dataset.theme = 'light';
        const host = document.createElement('div'); host.className = 'shot'; host.style.cssText = 'position:fixed;inset:0;z-index:99999;background:#fff;padding:20px';
        document.body.append(host);
        const m = document.createElement('div'); host.append(m);
        window.CadCourse.editor(m, {task: {cad: {}, checks: []}, taskId: 'x'}, {progress: {code: {}}, saveProgress() {}});
        const t = setInterval(() => { if (window.CadCourse.tool()) { clearInterval(t); setTimeout(done, 800); } }, 100);
        setTimeout(fail, 30000);
    })""")
    frame = page.locator(".shot [data-frame]")

    def shot(shapes, view="home", pick=None, zoom=1.0, bare=True):
        page.evaluate("""async ([shapes, view, zoom, bare]) => {
            const t = CadCourse.tool(), f = document.querySelector('.shot [data-frame]');
            if (bare) { f.style.width = '800px'; f.style.height = '600px'; f.querySelectorAll('[data-pick],[data-zoom]').forEach(e => { e.style.display = 'none'; }); }
            await CadCourse.put(CadCourse.build(t.core, shapes), 'x');
            t.view.resize(); t.view.look(view); t.view.fit(); t.view.zoom(zoom);
        }""", [shapes, view, zoom, bare])
        page.wait_for_timeout(350)
        return flat(frame.screenshot())

    OUT.mkdir(parents=True, exist_ok=True)
    ZOOM = 0.86
    for n in range(1, 7):
        save(shot(C.STAND[n], zoom=ZOOM), f"stand-{n}", (800, 600))
    for name, key in (("keyring", "key-ring"), ("pot", "pencil-pot"), ("medal", "medal"), ("house", "my-own-design")):
        save(shot(tasks[key]["cad"]["answer"], zoom=ZOOM), name, (800, 600))
    save(shot(C.ROBOT_BAD, zoom=0.8), "robot-bad", (800, 600))
    pair(shot([C.WALL, C.HOLE], zoom=ZOOM), shot([C.WINDOW], zoom=ZOOM), ("Before: a hole shape", "After: grouped"), "hole-before-after")
    pair(shot([{**TEXT, "at": [0, 0], "above": 0}], zoom=0.62), shot([{**TEXT, "turn": [90, 0, 0], "at": [0, 0], "above": 0}], zoom=0.62), ("Turn X: 0", "Turn X: 90"), "text-turn")

    # The parts of the tool, with numbers on it. A red box is selected, so the edit buttons and the settings show
    page.evaluate("""() => { const f = document.querySelector('.shot [data-frame]'); f.style.width = ''; f.style.height = '520px'; f.querySelectorAll('[data-pick],[data-zoom]').forEach(e => { e.style.display = ''; }); }""")
    page.set_viewport_size({"width": 1240, "height": 900})
    shot([], bare=False)
    page.locator('.shot .c3-shape', has_text="Box").click()
    page.wait_for_timeout(500)
    stage = page.locator(".shot [data-stage]")
    box = stage.bounding_box()

    def mid(sel, dx=0.5, dy=0.5):
        b = page.locator(".shot " + sel).first.bounding_box()
        return b["x"] - box["x"] + b["width"] * dx, b["y"] - box["y"] + b["height"] * dy
    spots = [mid('[data-set="solid"]', 0.9, 0.03), mid("[data-frame]", 0.2, 0.72), mid('[data-do="drop"]', 2.6, 0.5), mid("[data-panel]", 0.9, 0.03), mid('[data-do="undo"]', 0.12, 0.5)]
    img = flat(stage.screenshot())
    pen, font = ImageDraw.Draw(img), ImageFont.truetype(str(FONT), 40)
    for n, (x, y) in enumerate(spots, 1):
        x, y = x * 2, y * 2
        pen.ellipse((x - 30, y - 30, x + 30, y + 30), fill="#b45309", outline="#ffffff", width=5)
        pen.text((x, y), str(n), fill="#ffffff", font=font, anchor="mm")
    w, h = img.size
    img = img.crop((0, 0, w, min(h, w * 780 // 1200)))
    save(img, "tool-parts", (1200, 780))
    browser.close()
