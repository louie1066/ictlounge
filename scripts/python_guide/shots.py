"""Does every step of sections.py in the real Python Editor, with real typing, clicks and arrow keys, plays the games and takes the pictures.
First build the site and serve it:  python3 generate.py && (cd build && python3 -m http.server 8123)
    python3 scripts/python_guide/shots.py OUT_FOLDER [section]
Writes OUT/<section>-<step>[a|b].png, OUT/<section>-finished.png and OUT/shots.json. Stops if the code in the tool is not the code of the step, or if a
program shows an error. The bots read the variables of the game (Sk.globals) but play only with the mouse and the keyboard, as a person does."""
import io
import json
import pathlib
import sys
import time
from collections import deque

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sections as S

URL = "http://localhost:8123/tools/python-editor.html"
DSF, META = 2, {}
KEYS = {"ArrowLeft": (-1, 0), "ArrowRight": (1, 0), "ArrowUp": (0, -1), "ArrowDown": (0, 1)}


class Tool:
    def __init__(self, browser, width=1280, height=1100):
        self.page = p = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=DSF)
        p.add_init_script("localStorage.setItem('theme', 'light')")
        self.errors = []
        p.on("pageerror", lambda e: self.errors.append(str(e)))          # a mistake inside a timed function shows only here
        p.goto(URL)
        p.wait_for_selector(".ce-area")
        p.add_style_tag(content="header, .site-header, .header-bar { visibility: hidden !important; } html { scroll-behavior: auto !important; } .py-in { caret-color: transparent !important; }")

    # ---------- Typing ----------
    def type(self, st):
        """Selects what changes and types the new text. The editor indents by itself, so Tab and Shift+Tab correct the spaces, as the guide says."""
        old, new, a, keys = st["before"], st["code"], self.page.locator(".ce-area"), self.page.keyboard
        k = 0
        while k < min(len(old), len(new)) and old[k] == new[k]:
            k += 1
        e = 0
        while e < min(len(old), len(new)) - k and old[len(old) - 1 - e] == new[len(new) - 1 - e]:
            e += 1
        a.click()
        a.evaluate("(a, r) => a.setSelectionRange(r[0], r[1])", [k, len(old) - e])
        if len(old) - e > k:
            keys.press("Delete")
        for i, line in enumerate(new[k:len(new) - e].split("\n")):
            if i:
                keys.press("Enter")
                want = len(line) - len(line.lstrip(" "))
                have = a.evaluate("a => { const s = a.value.lastIndexOf('\\n', a.selectionStart - 1) + 1; return a.selectionStart - s; }")
                while have > want:
                    keys.press("Shift+Tab")
                    have -= 4
                while have < want and want - have >= 4:
                    keys.press("Tab")
                    have += 4
                line = line[have:] if line.strip() else line[want:]
            if line:
                keys.type(line)
        assert a.input_value() == new, (st["n"], a.input_value())

    # ---------- Reading and playing ----------
    def get(self, *names):
        return self.page.evaluate("ns => ns.map(n => { const v = Sk.globals[n]; return v === undefined ? null : Sk.ffi.remapToJs(v); })", list(names))

    def at(self, x, y):
        b = self.page.locator(".py-turtle").bounding_box()
        s = (b["width"] - 4) / 400
        return b["x"] + 2 + (x + 200) * s, b["y"] + 2 + (200 - y) * s

    def press(self, key):
        self.page.keyboard.press(key)

    def run(self):
        self.page.click("[data-run]")
        self.page.wait_for_function("() => !/Loading/.test(document.querySelector('[data-status]').textContent)")
        self.page.wait_for_timeout(150)

    def check(self, where):
        bad = self.page.evaluate("() => document.querySelector('[data-help]').hidden ? '' : document.querySelector('[data-console]').textContent")
        assert not bad and not self.errors, (where, bad, self.errors)

    def answer(self, answers, gap=70):
        for text in answers:
            self.page.wait_for_timeout(gap)
            if not self.page.locator(".py-in").count():
                return
            self.page.keyboard.type(text)
            self.press("Enter")
        self.page.wait_for_timeout(gap)

    def until(self, words, answers, more):
        """Plays again and again until the output has these words. more: answers to give after that line."""
        for _ in range(60):
            self.run()
            for text in answers:
                self.answer([text])
                out = self.page.inner_text("[data-console]")
                if words in out:
                    break
            if words in out:
                return
            if self.page.is_enabled("[data-stop]"):
                self.page.click("[data-stop]")
                self.page.wait_for_timeout(500)
        raise AssertionError("never saw " + words)

    def bot_pop(self, times=1, then=0):
        x, y = self.get("x", "y")
        for _ in range(times):
            self.page.mouse.click(*self.at(x + 8, y + 6))
        self.page.wait_for_timeout(150)
        if then:
            self.page.wait_for_function("p => Sk.ffi.remapToJs(Sk.globals.x) !== p[0] || Sk.ffi.remapToJs(Sk.globals.y) !== p[1]", arg=[x, y])
            self.page.wait_for_timeout(150)

    def bot_balloons(self, stop=0):
        """Pops balloons, and misses every fifth one, until this many are left (0: to the end)."""
        last, n = None, 0
        while True:
            x, y, left, popped = self.get("x", "y", "balloons", "popped")
            if (stop and left <= stop and not popped) or (left == 0 and popped and (x, y) == last):
                break
            if (x, y) != last:
                last, n = (x, y), n + 1
                if n % 5:
                    self.page.mouse.click(*self.at(x + 10, y - 10))
            self.page.wait_for_timeout(25)
        if not stop:
            self.page.wait_for_timeout(1100)

    def bot_maze(self, to):
        maze = self.get("maze")[0]
        for c, r in to:
            for key in route(maze, tuple(self.get("col", "row")), (c, r)):
                self.press(key)
                self.page.wait_for_timeout(50)
        self.page.wait_for_timeout(150)

    def bot_snail(self, leaves):
        last = None
        while True:
            x, y, leaf, trail, size = self.get("x", "y", "leaf", "trail", "size")
            if size - 3 >= leaves:
                return self.page.wait_for_timeout(60)
            if (x, y) != last:
                last, best = (x, y), None
                for key, (a, b) in KEYS.items():
                    n = [x + a * 20, y - b * 20]
                    if n in trail or max(abs(n[0]), abs(n[1])) > 180:
                        continue
                    far = abs(n[0] - leaf[0]) + abs(n[1] - leaf[1])
                    if best is None or far < best[0]:
                        best = (far, key)
                if best:
                    self.press(best[1])
            self.page.wait_for_timeout(15)

    def bot_crash(self):
        """Drives to the nearest free edge, then waits for the end."""
        x, y, trail = self.get("x", "y", "trail")
        free = lambda a, b: all([x + a * i, y + b * i] not in trail for i in range(1, 20))
        key = next(k for k, (a, b) in (("ArrowDown", (0, -20)), ("ArrowLeft", (-20, 0)), ("ArrowRight", (20, 0)), ("ArrowUp", (0, 20))) if free(a, b))
        self.press(key)
        self.page.wait_for_timeout(4500)
        x, y = self.get("x", "y")
        assert max(abs(x), abs(y)) > 190, (x, y)

    def bot_rally(self, ms=0, bricks=-1, level=0):
        """Keeps the ball in the air: for ms, or until this few bricks are left (on this level), or level 4: until the game is won."""
        start = time.time()
        while time.time() - start < 420:
            flying, lv, lives, left, x, bat, dy, y = self.get("flying", "level", "lives", "bricks", "ball_x", "bat_x", "move_y", "ball_y")
            if ms and time.time() - start > ms / 1000 and y > -60:
                return
            if level == 4 and lv == 3 and not left:
                return self.page.wait_for_timeout(400)
            if bricks >= 0 and len(left) <= bricks and (not level or lv == level) and y > -120:
                return
            assert lives != 0, "the bot lost"
            if not flying:
                self.press("Space")
            elif dy < 0:
                aim = x - (20 if left and len(left) // 3 % 2 else -20)
                if abs(aim - bat) > 16:
                    self.press("ArrowRight" if aim > bat else "ArrowLeft")
            self.page.wait_for_timeout(18)
        raise AssertionError("the game took too long")

    def bot_lose(self):
        while self.get("lives")[0]:
            if not self.get("flying")[0]:
                self.press("ArrowLeft")
                self.press("Space")
            self.page.wait_for_timeout(50)
        self.page.wait_for_timeout(300)

    # ---------- Pictures ----------
    def shot(self, box):
        return Image.open(io.BytesIO(self.page.screenshot(animations="disabled"))).convert("RGB").crop([round(v * DSF) for v in box])

    def box(self, sel):
        b = self.page.locator(sel).first.bounding_box()
        return [b["x"], b["y"], b["x"] + b["width"], b["y"] + b["height"]]

    def snap(self, name, part, alt):
        if part == "drawing":
            self.page.locator(".py-turtlebox").evaluate("e => { const r = e.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight) scrollBy(0, r.top - 100); }")
            img = self.shot(self.box(".py-turtle"))
        else:
            self.page.evaluate("scrollBy(0, document.querySelector('[data-console]').getBoundingClientRect().top - 150)")
            self.page.wait_for_timeout(100)
            b = self.box("[data-console]")
            end = self.page.evaluate("() => { const c = document.querySelector('[data-console]'), r = document.createRange(); r.selectNodeContents(c); return r.getBoundingClientRect().bottom; }")
            b[3] = min(b[3], end + 12)
            img = self.shot([b[0] - 1, b[1] - 1, b[2] + 1, b[3] + 1])
            lines = [t.strip() for t in self.page.inner_text("[data-console]").split("\n") if t.strip()]
            lines = [t.replace("Type your answer, then press Enter", "").strip() for t in lines]
            words = " ".join(lines)
            alt = "The Output box. It says: " + (words if len(words) < 260 else " ".join(lines[:2]) + " … " + " ".join(lines[-5:]))
        img.save(OUT / f"{name}.png")
        META[name] = {"w": round(img.width / DSF), "h": round(img.height / DSF), "alt": alt}


def route(maze, start, goal):
    todo, seen = deque([(start, [])]), {start}
    while todo:
        (c, r), way = todo.popleft()
        if (c, r) == goal:
            return way
        for key, (a, b) in KEYS.items():
            n = (c + a, r + b)
            if maze[n[1]][n[0]] != "#" and n not in seen:
                seen.add(n)
                todo.append((n, way + [key]))


def finished(tool, s):
    """800 x 500: the code of the game beside its last picture but one (the game in play) or its output."""
    pics = sorted(n for n in META if n.startswith(s["slug"] + "-") and n[len(s["slug"]) + 1].isdigit())
    words = s["slug"] == "dice-duel"
    right = Image.open(OUT / f"{pics[-1 if words else -2]}.png")
    page = tool.page
    page.locator(".ce-area").evaluate("a => { a.scrollTop = 0; }")
    page.evaluate("scrollTo(0, 0); scrollBy(0, document.querySelector('.ce-panel').getBoundingClientRect().top - 120)")
    page.mouse.move(2, 2)
    page.wait_for_timeout(150)
    b = tool.box(".ce-panel")
    out = Image.new("RGB", (1600, 1000), "#ffffff")
    wide, high = 800 if words else 600, min(b[3] - b[1] - 6, 500)          # the code box can be lower than the picture: the code is made a little larger
    out.paste(tool.shot([b[0], b[1] + 2, b[0] + wide * high / 1000, b[1] + 2 + high]).resize((wide, 1000), Image.LANCZOS), (0, 0))
    if words:
        k = 800 / right.width
        right = right.resize((800, round(right.height * k)), Image.LANCZOS)
        out.paste(right.crop((0, max(0, right.height - 1000), 800, right.height)), (800, 0))
    else:
        out.paste(right.resize((1000, 1000), Image.LANCZOS), (600, 0))
    out.save(OUT / f'{s["slug"]}-finished.png')
    META[s["slug"] + "-finished"] = {"w": 800, "h": 500, "alt": s["finished"]}


def parts(browser):
    """The tool with numbered parts (Before you start)."""
    t = Tool(browser, 1280, 1400)
    p = t.page
    p.fill(".ce-area", S.SECTIONS[2]["code"])
    t.run()
    p.wait_for_timeout(700)
    p.evaluate("scrollTo(0, 0); scrollBy(0, document.querySelector('.py-toolbar').getBoundingClientRect().top - 100)")
    p.locator(".ce-area").evaluate("a => { a.scrollTop = 0; }")
    p.mouse.move(2, 2)
    p.wait_for_timeout(300)
    bar, tb = t.box(".py-toolbar"), t.box(".py-turtlebox")
    crop = [bar[0] - 20, bar[1] - 18, tb[2] + 8, tb[3] + 10]
    img = t.shot(crop)
    img.save(OUT / "tool.png")
    META["tool"] = {"w": round(img.width / DSF), "h": round(img.height / DSF), "alt": ""}
    d, font = ImageDraw.Draw(img), ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 15 * DSF)
    corner = lambda sel: (t.box(sel)[0], t.box(sel)[1] + 2)
    c, o, w = t.box(".ce-panel"), t.box("[data-console]"), t.box(".py-turtle")
    line = t.box("[data-status-text]")
    spots = [corner("[data-run]"), (c[2] - 40, c[1] + 150), (o[0] + (o[2] - o[0]) / 2, o[1] + 80), (w[0] + 60, w[1] + 180), corner(".py-open"), corner("[data-smaller]"), (line[2] + 20, (line[1] + line[3]) / 2)]
    for n, (x, y) in enumerate(spots, 1):
        x, y, r = (x - crop[0]) * DSF, (y - crop[1]) * DSF, 13 * DSF
        d.ellipse([x - r, y - r, x + r, y + r], fill="#c2410c", outline="white", width=2 * DSF)
        d.text((x, y), str(n), fill="white", font=font, anchor="mm")
    img.save(OUT / "tool-parts.png")
    META["tool-parts"] = {**META["tool"]}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[2:]
    if only and (OUT / "shots.json").exists():
        META.update({k: v for k, v in json.loads((OUT / "shots.json").read_text()).items() if not any(k.startswith(o + "-") for o in only)})
    S.states()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        for s in S.SECTIONS:
            if only and s["slug"] not in only:
                continue
            t = Tool(browser)
            for st in s["steps"]:
                if isinstance(st, tuple):
                    continue
                name, where = f'{s["slug"]}-{st["n"]:02d}', (s["slug"], st["n"])
                if st.get("clear"):
                    t.page.click(".ce-area")
                    t.press("Control+a")
                    t.press("Delete")
                    assert t.page.input_value(".ce-area") == ""
                elif not st.get("run"):
                    t.type(st)
                else:
                    snaps = [a for a in st["do"] if a[0] == "snap"]
                    if st["do"][0][0] != "until":
                        t.run()
                    for a in st["do"]:
                        if a[0] == "answers":
                            t.answer(a[1])
                        elif a[0] == "until":
                            t.until(a[1], a[2], a[3])
                        elif a[0] == "click":
                            t.page.mouse.click(*t.at(a[1], a[2]))
                        elif a[0] == "keys":
                            for key in a[1]:
                                t.press(key)
                                t.page.wait_for_timeout(60)
                        elif a[0] == "wait":
                            t.page.wait_for_timeout(a[1])
                        elif a[0] == "bot":
                            getattr(t, "bot_" + a[1])(**a[2])
                        elif a[0] == "snap":
                            t.snap(name + ("ab"[snaps.index(a)] if len(snaps) > 1 else ""), a[1], a[2])
                    t.check(where)
                    if t.page.is_enabled("[data-stop]"):
                        t.page.click("[data-stop]")
                        t.page.wait_for_timeout(500)
                    print(name, "ok", flush=True)
            finished(t, s)
            t.page.close()
        parts(browser)
        browser.close()
    (OUT / "shots.json").write_text(json.dumps(META, indent=1))
    print(len(META), "pictures")


if __name__ == "__main__":
    OUT = pathlib.Path(sys.argv[1])
    main()
