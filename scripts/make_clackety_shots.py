"""Takes the pictures of Code with Clackety (images/clackety-course/*.webp) from the real, running Clackety in clackety/, with the projects in
files/clackety-course. Run it again when the look of Clackety or a project changes, then make_clackety_course.py (it reads the picture sizes).
   python3 scripts/make_clackety_shots.py [part of a name ...]"""
import functools
import http.server
import importlib
import io
import pathlib
import sys
import threading

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from PIL import Image
from playwright.sync_api import sync_playwright
import clackety_course_lib as lib
from clackety_hands import Hands

ROOT, OUT = lib.ROOT, lib.PICS
for n in (1, 2, 3, 4):
    if (ROOT / "scripts" / f"clackety_course_s{n}.py").exists():
        importlib.import_module(f"clackety_course_s{n}")
ONLY = sys.argv[1:]
PORT = 8127


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


server = http.server.ThreadingHTTPServer(("localhost", PORT), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
OUT.mkdir(parents=True, exist_ok=True)
MARK = """([list]) => { document.querySelectorAll('.shot-mark').forEach(x => x.remove());
  const home = [...document.querySelectorAll('dialog[open]')].pop() || document.body;
  list.forEach(([n, x, y]) => { const d = document.createElement('div'); d.className = 'shot-mark'; d.textContent = n;
    d.style.cssText = `position:fixed;left:${x - 13}px;top:${y - 13}px;width:26px;height:26px;border-radius:50%;background:#c2410c;color:#fff;font:700 15px/26px Arial,sans-serif;text-align:center;box-shadow:0 0 0 2px #fff;z-index:99999;pointer-events:none`;
    home.appendChild(d); }); }"""
RECT = "([s]) => { const e = typeof s === 'string' ? [...document.querySelectorAll(s)].find(x => x.getClientRects().length) : s; const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }"


class Camera:
    def __init__(self, browser, w=1280, h=800):
        self.page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=2, color_scheme="light")
        self.page.goto(f"http://localhost:{PORT}/clackety/?course")
        self.page.wait_for_function("window.Clackety && Clackety.ready")
        self.page.add_style_tag(content="#stage-canvas:focus-visible { outline: none }")
        self.hands = Hands(self.page)

    def load(self, name, sprite=None, panel=False, cat=None):
        self.page.evaluate("""async ([n, s, panel, cat]) => { const C = Clackety; if (C.Player) C.Player.stop(); document.querySelectorAll('dialog[open]').forEach(d => d.close());
          C.Store.setProject(await (await fetch('../files/clackety-course/' + n + '.clackety.json')).json(), { slot: 'free', reason: 'open' });
          if (s) C.Store.select(s === 'Stage' ? C.Store.stage().id : C.Store.sprites().find(x => x.name === s).id);
          if (panel) C.Shell.openPanel(panel); else C.Shell.closePanel(); if (cat) C.Palette.show(cat); }""", [name, sprite, panel, cat])
        self.page.wait_for_timeout(1200)      # the word Saved, and the pictures

    def rect(self, sel):
        return self.page.evaluate(RECT, [sel])

    def marks(self, *items):
        """items: (number, selector or [x, y], place): place "l" on the left edge, "c" in the middle, "tl" and "tr" in a corner."""
        out = []
        for n, sel, *place in items:
            if isinstance(sel, (list, tuple)):
                out.append([n, *sel])
                continue
            x, y, w, h = self.rect(sel)
            dx, dy = {"l": (0, h / 2), "r": (w, h / 2), "c": (w / 2, h / 2), "tl": (4, 4), "tr": (w - 4, 4), "t": (w / 2, 0), "b": (w / 2, h), "in": (22, 22), "bl": (4, h - 2), "above": (w / 2, -4), "left": (-16, h / 2)}[place[0] if place else "tl"]
            out.append([n, x + dx, y + dy])
        self.page.evaluate(MARK, [out])

    def clear(self):
        self.page.evaluate(MARK, [[]])

    def snap(self, name, box=None, pad=0, most=1600):
        """box: a selector, [x, y, w, h], or None for the whole screen."""
        if ONLY and not any(o in name for o in ONLY):
            self.clear()
            return
        vw, vh = self.page.viewport_size["width"], self.page.viewport_size["height"]
        x, y, w, h = (0, 0, vw, vh) if box is None else self.rect(box) if isinstance(box, str) else box
        x0, y0, x1, y1 = max(0, x - pad), max(0, y - pad), min(vw, x + w + pad), min(vh, y + h + pad)
        im = Image.open(io.BytesIO(self.page.screenshot(clip={"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0}))).convert("RGB")
        if im.width > most:
            im = im.resize((most, round(im.height * most / im.width)), Image.LANCZOS)
        im.save(OUT / f"{name}.webp", "WEBP", quality=88, method=6)
        self.clear()

    def scripts(self, name, project, sprite, only=None, scale=1.0, most=1600, undo=None):
        """A picture of the scripts of a sprite, and nothing round them. only: the numbers of the scripts to show, from 0."""
        self.load(project, sprite)
        self.page.set_viewport_size({"width": 1900, "height": 2100})
        self.page.wait_for_timeout(300)
        box = self.page.evaluate("""async ([only, scale]) => { const C = Clackety, ws = C.Editor.ws; C.Palette.setOpen(false); ws.setScale(scale); Blockly.common.getSelected() && Blockly.common.getSelected().unselect();
          const tops = ws.getTopBlocks(true); tops.forEach((b, i) => { if (only && !only.includes(i)) b.dispose(); });
          const left = ws.getTopBlocks(true); let y = 0, x = 0; const wide = window.innerWidth * 0.55;
          let row = 0;
          left.forEach(b => { const s = b.getHeightWidth(), o = b.getRelativeToSurfaceXY(); if (x && (x + s.width) * scale > wide) { x = 0; y += row + 40; row = 0; } b.moveBy(x - o.x, y - o.y); x += s.width + 50; row = Math.max(row, s.height); });
          await new Promise(r => setTimeout(r, 200));
          const area = document.getElementById('workspace').getBoundingClientRect(); ws.scroll(20, 34); ws.scrollbar && ws.scrollbar.setContainerVisible(false); ws.trashcan && (ws.trashcan.svgGroup.style.display = 'none');
          await new Promise(r => setTimeout(r, 200));
          let r = null; ws.getTopBlocks(false).forEach(b => { const q = b.getSvgRoot().getBoundingClientRect(); r = r ? [Math.min(r[0], q.left), Math.min(r[1], q.top), Math.max(r[2], q.right), Math.max(r[3], q.bottom)] : [q.left, q.top, q.right, q.bottom]; });
          return [r[0], r[1], r[2] - r[0], r[3] - r[1]]; }""", [only, scale])
        self.snap(name, box, pad=14, most=most)
        self.page.evaluate("() => { const ws = Clackety.Editor.ws; ws.setScale(0.9); ws.scrollbar && ws.scrollbar.setContainerVisible(true); ws.trashcan && (ws.trashcan.svgGroup.style.display = ''); Clackety.Palette.setOpen(true); }")
        self.page.set_viewport_size({"width": 1280, "height": 800})
        self.page.wait_for_timeout(200)

    def do(self, *actions):
        for a in actions:
            self.hands.do(list(a))


def basic(cam):
    p = cam.page
    # Lesson 1 and 2: the whole screen and its parts
    cam.load("first-program", "Tock", cat="looks")
    cam.do(("press", "btn-go"), ("wait", 0.8))
    x, y, w, h = cam.rect("#main")
    cam.snap("first-program", [0, 0, 1280, 640])
    cam.load("meadow-2", "Tock", panel="python", cat="events")
    x, y, w, h = cam.rect("#topbar")
    cam.marks((1, [620, 28]), (2, "#stage-wrap", "in"), (3, [218, 402]), (4, [300, 490]), (5, [1264, 72]), (6, [1160, 400]), (7, [1150, 602]))
    cam.snap("screen-parts")
    cam.load("meadow-2", "Tock")
    cam.marks(*[(k, [cam.rect(sel)[0] + min(24, cam.rect(sel)[2] / 2), 72]) for k, sel in enumerate(("#project-title", "#save-note", "#btn-project", "#btn-learn", "#btn-teacher", "#btn-help", "#btn-theme"), 1)])
    p.add_style_tag(content=".shot-top #main { visibility: hidden }")
    p.evaluate("() => document.body.classList.add('shot-top')")
    cam.snap("top-bar", [0, 0, 1280, 92])
    p.evaluate("() => document.body.classList.remove('shot-top')")
    cam.load("meadow-4", "Tock")
    cam.marks((1, "#stage-wrap", "in"), (2, "#btn-go", "tl"), (3, "#btn-stop", "tl"), (4, "#btn-keypad", "tl"), (5, "#btn-fullscreen", "tl"), (6, [cam.rect("#btn-keypad")[0] - 42, cam.rect("#btn-keypad")[1] + 4]))
    cam.snap("stage-parts", "#stage-panel")
    p.set_viewport_size({"width": 1280, "height": 1150})
    cam.load("meadow-4", "Moth")
    cam.marks((1, "#sprite-strip .sprite-tile", "tl"), (2, "#stage-tile", "tl"), (3, "#btn-add-sprite", "tl"), (4, "#sd-name", "tr"), (5, "#sd-y", "tr"), (6, "#sd-heading", "tr"), (7, "#sd-size", "tr"), (8, "#sd-turn", "tr"), (9, [cam.rect("#sd-visible")[0] + 168, cam.rect("#sd-visible")[1] + 11]),
              (10, "#btn-costumes", "l"), (11, "#btn-duplicate-sprite", "tl"), (12, "#btn-delete-sprite", "tl"))
    x, y, w, h = cam.rect("#sprite-panel")
    f = cam.rect("#sprite-details")
    cam.snap("sprite-parts", [x, y, w, f[1] + f[3] + 12 - y])
    p.set_viewport_size({"width": 1280, "height": 800})
    cam.load("meadow-2", "Tock", cat="motion")
    fx, fy, fw, fh = cam.rect(".blocklyFlyout")
    cam.marks((1, [1264, 72]), (2, [fx + fw - 40, fy + 26]), (3, [1180, 240]), (4, "#btn-undo", "tl"), (5, "#btn-redo", "tl"), (6, "#btn-zoom-reset", "tl"), (7, "#btn-tidy", "tl"), (8, "#btn-comment", "tl"), (9, "#btn-clear", "tl"), (10, ".blocklyTrash", "tl"))
    cam.snap("block-parts", "#code-panel")
    for tab in ("python", "debugger", "challenge"):
        cam.load("meadow-2", "Tock", panel=tab)
        cam.snap(f"panel-{tab}", "#bottom-panel")
    # Lesson 3: the ten categories. A very tall window, so that each picture holds its whole list; the page scrolls it in a box
    p.set_viewport_size({"width": 1280, "height": 5200})
    cam.load("blank", "Tock")
    p.add_style_tag(content=".blocklyFlyoutScrollbar { display: none !important }")
    for c in lib.CATS:
        p.evaluate("([c]) => Clackety.Palette.show(c)", [c])
        p.wait_for_timeout(400)
        f = cam.rect(".blocklyFlyout")
        tall = p.evaluate("() => { const w = Clackety.Editor.ws.getFlyout().getWorkspace(); return w.getMetricsManager().getContentMetrics().height; }")
        if tall + 24 > f[3]:
            sys.exit(f"The {c} list is taller than the window: make the window taller.")
        cam.snap(f"cat-{c}", [f[0], f[1], f[2], max(130, tall + 24)])
    p.set_viewport_size({"width": 1280, "height": 800})
    cam.load("blank", "Tock")
    p.evaluate("""() => { const C = Clackety, ws = C.Editor.ws; C.Palette.setOpen(false);
      const put = (type, x, y) => { const b = Blockly.serialization.blocks.append(Object.assign(C.Blocks.paletteState(type), { x, y }), ws); return b; };
      put('ev_go', 60, 20); put('mo_forward', 60, 120); put('ct_repeat', 60, 200); put('ct_stop', 420, 34); put('mo_x', 420, 124); put('se_touch_edge', 420, 210); ws.setScale(1); ws.scroll(0, 0); ws.trashcan.svgGroup.style.display = 'none'; ws.scrollbar.setContainerVisible(false); }""")
    p.wait_for_timeout(500)
    wx, wy, ww, wh = cam.rect("#workspace")
    cam.marks((1, [wx + 32, wy + 46]), (2, [wx + 32, wy + 138]), (3, [wx + 32, wy + 232]), (4, [wx + 392, wy + 52]), (5, [wx + 392, wy + 140]), (6, [wx + 392, wy + 228]))
    cam.snap("block-shapes", [wx, wy, 740, 310])
    p.evaluate("() => { const ws = Clackety.Editor.ws; ws.trashcan.svgGroup.style.display = ''; ws.scrollbar.setContainerVisible(true); ws.setScale(0.9); Clackety.Palette.setOpen(true); }")
    # Lesson 4: the block menu, and a script pulled apart
    cam.load("practice-done", "Tock", cat="looks")
    cam.hands.click(cam.hands.js("([m]) => CLK.at(CLK.find(m, {}))", "lo_say_for"), button="right")
    p.wait_for_timeout(300)
    mx, my, mw, mh = cam.rect(".blocklyContextMenu")
    bx, by, bw, bh = p.evaluate("() => { const r = CLK.find('ev_go', {}).getSvgRoot().getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }")
    cam.snap("block-menu", [bx, by, max(bw, mx + mw - bx), max(bh, my + mh - by)], pad=16)
    p.keyboard.press("Escape")
    cam.load("practice-done", "Tock", cat="looks")
    p.evaluate("""() => { const C = Clackety, ws = C.Editor.ws; C.Palette.setOpen(false); ws.trashcan.svgGroup.style.display = 'none'; const top = ws.getTopBlocks(false)[0];
      const saved = Blockly.serialization.blocks.save(top); saved.x = 420; saved.y = 20; const two = Blockly.serialization.blocks.append(saved, ws); top.moveTo(new Blockly.utils.Coordinate(20, 20));
      const cut = two.getNextBlock().getNextBlock(); cut.unplug(); cut.moveTo(new Blockly.utils.Coordinate(520, 170)); ws.setScale(1); ws.scroll(0, 0); ws.scrollbar.setContainerVisible(false); }""")
    p.wait_for_timeout(300)
    wx, wy, ww, wh = cam.rect("#workspace")
    cam.snap("pull-apart", [wx, wy, 830, 280])
    p.evaluate("() => { const ws = Clackety.Editor.ws; ws.trashcan.svgGroup.style.display = ''; ws.scrollbar.setContainerVisible(true); ws.setScale(0.9); Clackety.Palette.setOpen(true); }")
    # Lesson 5: menus and windows
    cam.load("postcard-done", "Tock")
    cam.do(("press", "btn-project"))
    x, y, w, h = cam.rect(".cl-menu")
    rows = p.evaluate("() => [...document.querySelectorAll('.cl-menu button')].map(b => { const r = b.getBoundingClientRect(); return [r.right - 16, r.top + r.height / 2]; })")
    cam.marks(*[(k + 1, rows[k]) for k in range(5)])
    cam.snap("project-menu", [x - 190, 0, w + 210, y + h + 12])
    p.keyboard.press("Escape")
    for ident, name in (("btn-learn", "learn-window"), ("btn-teacher", "teacher-window"), ("btn-help", "help-window")):
        cam.do(("press", ident), ("wait", 0.4))
        x, y, w, h = cam.rect("dialog[open]")
        cam.snap(name, [x, y, w, min(h, 520)])
        p.keyboard.press("Escape")
        p.wait_for_timeout(200)
    cam.load("meadow-2", "Tock")
    p.evaluate("() => Clackety.Theme.toggle()")
    p.wait_for_timeout(400)
    cam.snap("dark-mode")
    p.evaluate("() => Clackety.Theme.toggle()")
    # The Meadow Show
    cam.load("meadow-4", "Tock")
    cam.do(("press", "btn-go"), ("wait", 8.6))
    cam.snap("meadow-finished", "#stage-wrap", most=1200)
    p.evaluate("""() => { const C = Clackety; C.Player.stop(); const p = C.Store.newProject(); const s = p.sprites[0], b = C.Assets.backdrop('grid'); s.costumes[0].src = 'asset:backdrop/grid'; s.costumes[0].name = b.name; p.sprites[1].x = -220; p.sprites[1].y = -95; p.sprites[1].size = 60; C.Store.setProject(p, { slot: 'free', reason: 'open' }); }""")
    p.wait_for_timeout(700)
    x, y, w, h = cam.rect("#stage-canvas")
    p.evaluate("""([a, b]) => { const add = (t, x, y) => { const d = document.createElement('div'); d.className = 'shot-mark'; d.textContent = t; d.style.cssText = `position:fixed;left:${x}px;top:${y}px;background:#c2410c;color:#fff;font:700 13px/22px Arial,sans-serif;padding:0 7px;border-radius:5px;z-index:9999`; document.body.appendChild(d); }; add('x 0, y 0', a[0], a[1]); add('x −220, y −95', b[0], b[1]); }""",
               [[x + w / 2 + 6, y + h / 2 - 28], [x + w * 100 / 640 + 22, y + h * 295 / 400 - 34]])
    cam.snap("number-grid", "#stage-wrap", most=1200)
    cam.load("meadow-1", "Tock")
    cam.do(("press", "btn-costumes"), ("wait", 0.6))
    cam.snap("costumes-window", "dialog[open]")
    p.keyboard.press("Escape")
    cam.load("meadow-2", "Tock")
    cam.do(("press", "btn-add-sprite"), ("wait", 0.2))
    x, y, w, h = cam.rect(".cl-menu")
    ax, ay, aw, ah = cam.rect("#btn-add-sprite")
    cam.snap("add-sprite-menu", [min(x, ax), min(y, ay), max(x + w, ax + aw) - min(x, ax), max(y + h, ay + ah) - min(y, ay)], pad=10)
    cam.do(("text", "Choose a sprite"), ("wait", 0.3))
    cam.snap("sprite-library", "dialog[open]")
    p.keyboard.press("Escape")
    for k in (1, 2):
        cam.scripts(f"script-meadow-{k}", f"meadow-{k}", "Tock")
    cam.scripts("script-meadow-3", "meadow-3", "Moth")
    for name in ("Moth", "Tock", "Bramble"):
        cam.scripts(f"script-meadow-4-{name.lower()}", "meadow-4", name)


def duo(cam, name, takes):
    """Two or four small pictures of the stage in one. takes: the pictures in order (PIL images)."""
    cols = 2
    w, h = takes[0].size
    im = Image.new("RGB", (cols * w + 16 * (cols - 1), (h + 16) * ((len(takes) + 1) // cols) - 16), "#ffffff")
    for k, t in enumerate(takes):
        im.paste(t, ((w + 16) * (k % cols), (h + 16) * (k // cols)))
    im.thumbnail((1600, 1600))
    im.save(OUT / f"{name}.webp", "WEBP", quality=88, method=6)


def stage_image(cam):
    x, y, w, h = cam.rect("#stage-wrap")
    return Image.open(io.BytesIO(cam.page.screenshot(clip={"x": x, "y": y, "width": w, "height": h}))).convert("RGB")


def place(cam, *patches):
    """Puts sprites in place for a picture of the stage. patches: (sprite, {x, y, heading, visible, costume name})."""
    cam.page.evaluate("""([list]) => list.forEach(([name, p]) => { const S = Clackety.Store, s = S.sprites().find(x => x.name === name); if (p.costume) p.costume = s.costumes.find(c => c.name === p.costume).id; S.updateSprite(s.id, p); })""", [[list(p) for p in patches]])
    cam.page.wait_for_timeout(300)


def intermediate(cam):
    p = cam.page
    cam.load("post-0", "Comet", cat="data")
    cam.do(("button", "Make a variable"), ("input", "#nm-name", "score"))
    cam.snap("make-variable", "dialog[open]")
    p.keyboard.press("Escape")
    cam.load("post-7", "Comet")
    cam.do(("press", "btn-go"), ("wait", 0.7))
    p.locator("#stage-ask input").fill("Ada")
    cam.snap("ask-name", "#stage-wrap", most=1200)
    cam.do(("answer", "Ada"), ("hold", "ArrowRight", 0.35), ("hold", "ArrowUp", 0.2), ("wait", 1.6))
    cam.snap("post-finished", "#stage-wrap", most=1200)
    takes = []
    for a in (0, 90, 180, 270):
        cam.load("post-0", "Comet")
        place(cam, ("Comet", {"heading": a, "size": 150}), ("Gem", {"visible": False}), ("Murk", {"visible": False}))
        takes.append(stage_image(cam))
    small = []
    from PIL import ImageDraw, ImageFont
    for a, t, word in zip((0, 90, 180, 270), takes, ("0: right", "90: up", "180: left", "270: down")):
        w, h = t.size
        t = t.crop((w // 2 - 170, h // 2 - 150, w // 2 + 170, h // 2 + 150))
        d = ImageDraw.Draw(t)
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        tw = d.textlength(word, font=font)
        d.rounded_rectangle((12, 12, 32 + tw, 54), 8, fill="#c2410c")
        d.text((22, 16), word, fill="#fff", font=font)
        small.append(t)
    im = Image.new("RGB", (4 * 340 + 48, 300), "#ffffff")
    for k, t in enumerate(small):
        im.paste(t, (k * 356, 0))
    if not ONLY or any(o in "headings" for o in ONLY):
        im.save(OUT / "headings.webp", "WEBP", quality=88, method=6)
    cam.load("post-5", "Murk")
    place(cam, ("Murk", {"x": -130, "y": -40, "size": 110}), ("Comet", {"x": 120, "y": 40, "size": 110}), ("Gem", {"visible": False}))
    one = stage_image(cam)
    place(cam, ("Murk", {"x": 30, "y": 0, "costume": "grab"}), ("Comet", {"x": 100, "y": 10}))
    if not ONLY or any(o in "murk-two-costumes" for o in ONLY):
        duo(cam, "murk-two-costumes", [one, stage_image(cam)])
    cam.load("post-6", "Comet")
    cam.do(("press", "btn-go"), ("wait", 0.3), *[x for _ in range(18) for x in (("hold", " ", 0.05), ("wait", 0.06))], ("wait", 3))
    place(cam)
    cam.snap("message-idea", "#stage-wrap", most=1200)
    for k in range(1, 6):
        cam.scripts(f"script-post-{k}", f"post-{k}", {3: "Gem", 5: "Murk"}.get(k, "Comet"))
    cam.scripts("script-post-6-comet", "post-6", "Comet", only=[2])
    cam.scripts("script-post-6-gem", "post-6", "Gem")
    for n in ("Comet", "Gem", "Murk"):
        cam.scripts(f"script-post-7-{n.lower()}", "post-7", n)
    cam.load("post-7", "Comet")
    p.set_viewport_size({"width": 1900, "height": 1500})
    box = p.evaluate("""() => { const ws = Clackety.Editor.ws; Clackety.Palette.setOpen(false); ws.setScale(1); const b = ws.getAllBlocks(true).find(b => b.type === 'op_join').getParent(); b.unplug(true); b.moveTo(new Blockly.utils.Coordinate(3000, 0)); ws.scroll(-2960, 60);
      return new Promise(r => setTimeout(() => { const q = b.getSvgRoot().getBoundingClientRect(); r([q.left, q.top, q.width, q.height]); }, 300)); }""")
    cam.snap("join-blocks", box, pad=12)
    p.evaluate("() => { Clackety.Editor.ws.setScale(0.9); Clackety.Palette.setOpen(true); }")
    p.set_viewport_size({"width": 1280, "height": 800})


def advanced(cam):
    p = cam.page
    cam.load("rescue-1", "Juno")
    p.evaluate("() => { const S = Clackety.Store, n = S.getProject().names.find(n => n.name === 'names'); S.updateName(n.id, { show: true, value: ['Luna', 'Dusty', 'Fern', 'Olive'] }); }")
    p.wait_for_timeout(500)
    cam.snap("list-on-stage", "#stage-wrap", most=1200)
    cam.load("rescue-6", "Juno")
    cam.do(("press", "btn-go"), ("point-stage", -150, 30), ("wait", 5), ("point-stage", 40, -20), ("wait", 5.2))
    cam.snap("rescue-finished", "#stage-wrap", most=1200)
    for k in range(1, 6):
        cam.scripts(f"script-rescue-{k}", f"rescue-{k}", {1: "Juno", 5: "Murk"}.get(k, "Moth"), only=[1] if k == 3 else None)
    for n in ("Juno", "Moth", "Murk", "Lantern"):
        cam.scripts(f"script-rescue-6-{n.lower()}", "rescue-6", n)
    cam.scripts("script-roll-call", "roll-call-fixed", "Juno")
    for name, project, sprite, code in (("random-item", "rescue-3", "Moth", "ws.getAllBlocks(true).find(b => b.type === 'li_add')"), ("and-not", "rescue-5", "Moth", "ws.getAllBlocks(true).find(b => b.type === 'ct_if')")):
        cam.load(project, sprite)
        p.set_viewport_size({"width": 1900, "height": 1500})
        box = p.evaluate("""() => { const ws = Clackety.Editor.ws; Clackety.Palette.setOpen(false); ws.setScale(1); const b = %s; if (b.type === 'ct_if') b.getInput('DO').connection.targetBlock().dispose(); b.unplug(true); b.moveTo(new Blockly.utils.Coordinate(3000, 0)); ws.scroll(-2960, 60);
          return new Promise(r => setTimeout(() => { const q = b.getSvgRoot().getBoundingClientRect(); r([q.left, q.top, q.width, q.height]); }, 300)); }""" % code)
        cam.snap(name, box, pad=12)
        p.evaluate("() => { Clackety.Editor.ws.setScale(0.9); Clackety.Palette.setOpen(true); }")
        p.set_viewport_size({"width": 1280, "height": 800})
    cam.load("rescue-3", "Moth", cat="myblocks")
    p.wait_for_timeout(300)
    cam.do(("button", "Make a block"), ("input", "#mb-name", "send moth"), ("text", "Add a parameter"), ("input", ".mb-param:nth-child(1) input", "height"), ("text", "Add a parameter"), ("input", ".mb-param:nth-child(2) input", "speed"))
    cam.snap("make-block", "dialog[open]")
    p.keyboard.press("Escape")
    p.set_viewport_size({"width": 1280, "height": 1150})
    cam.load("roll-call-bugs", "Juno", panel="debugger")
    cam.do(("press", "dbg-slow"), ("wait", 5.5), ("press", "dbg-pause"))
    tall = p.add_style_tag(content="#bottom-panel { --panel-h: 480px !important; height: 480px !important }")
    p.wait_for_timeout(400)
    x, y, w, h = cam.rect("#dbg-speed")
    cam.marks((1, "#dbg-step", "tl"), (2, "#dbg-slow", "tl"), (3, "#dbg-pause", "tl"), (4, "#dbg-stop", "tl"), (5, [x + w / 2, y - 6]), (6, "#dbg-now", "tr"), (7, ".dbg-warning", "tr"), (8, "#dbg-vars", "tr"))
    cam.snap("debugger-parts", "#bottom-panel")
    tall.evaluate("e => e.remove()")
    p.set_viewport_size({"width": 1280, "height": 800})
    cam.load("rescue-6", "Juno")
    cam.do(("press", "btn-go"))
    for _ in range(140):          # a player who looks for moths on the left
        cam.do(("point-stage", -240, [-40, 0, 40, 80, 120][_ % 5]), ("wait", 0.5))
        text = p.locator("#stage-bubbles").inner_text()
        if "rescued" in text or "ink won" in text:
            break
    cam.snap("rescue-won", "#stage-wrap", most=1200)


def final(cam):
    p = cam.page
    for n in ("Tock", "Gem", "Murk"):
        cam.scripts(f"script-dive-4-{n.lower()}", "dive-4", n)
    cam.load("dive-4", "Tock")
    cam.do(("press", "btn-go"), ("wait", 0.4), ("answer", "Ada"), ("wait", 0.3), ("hold", "ArrowLeft", 0.5), ("hold", "ArrowDown", 0.35), ("wait", 5.6))
    cam.snap("dive-finished", "#stage-wrap", most=1200)


def blocks(cam):
    """One picture of each block in the "New blocks" tables, straight from the palette."""
    p = cam.page
    p.set_viewport_size({"width": 1500, "height": 1000})
    homes = {}
    for kind, name in lib.SHOWN:
        if ONLY and not any(o in name for o in ONLY):
            continue
        base, _, word = kind.partition(":")
        project, sprite = ("rescue-6", "Moth") if base.startswith(("my_", "li_", "ct_")) or word in ("my speed", "n", "lives", "names", "rescued") else ("post-7", "Comet")
        if (project, sprite) != homes.get("now"):
            cam.load(project, sprite)
            homes["now"] = (project, sprite)
        if base == "my_define":      # it is not in the palette: take the head of the script
            box = p.evaluate("""() => { const ws = Clackety.Editor.ws, b = ws.getAllBlocks(true).find(b => b.type === 'my_define'); b.getNextBlock().unplug(); ws.getTopBlocks(false).forEach(x => x !== b && x.dispose()); b.moveTo(new Blockly.utils.Coordinate(0, 0)); ws.setScale(1); ws.scroll(700, 80);
              return new Promise(r => setTimeout(() => { const q = b.getSvgRoot().getBoundingClientRect(); r([q.left, q.top, q.width, q.height]); }, 200)); }""")
            homes["now"] = None
        else:
            box = p.evaluate("""([kind, word]) => { const [type] = kind.split(':'), C = Clackety; C.Palette.show(C.Blocks.get(type).cat); C.Editor.ws.setScale(1); C.Palette.refresh(true);
              const f = C.Editor.ws.getFlyout().getWorkspace(), fits = b => b.type === type && (!word || !/_get$|my_arg/.test(type) || b.toString().toLowerCase().includes(word.toLowerCase()));
              const b = f.getTopBlocks(false).find(fits); if (!b) throw new Error(kind);
              if (word) { const field = b.inputList.flatMap(i => i.fieldRow).find(x => x.getVariable); if (field) { const v = C.Editor.ws.getVariableMap().getAllVariables().find(v => v.getName() === word); if (!v) throw new Error('no name ' + word); field.setValue(v.getId()); } }
              const y = b.getRelativeToSurfaceXY().y * f.scale; if (f.scrollbar) f.scrollbar.set(0, Math.max(0, y - 80));
              return new Promise(r => setTimeout(() => { const q = b.getSvgRoot().getBoundingClientRect(); r([q.left, q.top, q.width, q.height]); }, 150)); }""", [kind, word])
        cam.snap(name[:-5], box, pad=4)
    p.evaluate("() => Clackety.Editor.ws.setScale(0.9)")
    p.set_viewport_size({"width": 1280, "height": 800})


with sync_playwright() as pw:
    chrome = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required", "--mute-audio"])
    camera = Camera(chrome)
    blocks(camera)
    basic(camera)
    for part in ("intermediate", "advanced", "final"):
        if part in globals():
            globals()[part](camera)
    chrome.close()
print(len(list(OUT.glob("*.webp"))), "pictures in images/clackety-course")
