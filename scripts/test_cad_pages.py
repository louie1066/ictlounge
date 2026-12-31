"""Checks the finished pages of 3D Design Intermediate and Advanced in Chrome.
    python3 generate.py; (cd build && python3 -m http.server 8123)      then:  python3 scripts/test_cad_pages.py 2 3 [--clicks]
Every step of every lesson at 390, 768 and 1280 px: no sideways scrolling, every picture loads, no script errors. Every task: the starting point
fails, the finished design passes. Full screen at 1280 px: the steps are in the panel on the left and nothing lies over the tool.
--clicks: also follows the written steps of one whole project in the lesson pages, in full screen on a computer and at phone width."""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from test_cad_courses import Tool, tasks  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL, bad = "http://localhost:8123", []


def note(ok, *what):
    if not ok:
        bad.append(what)
        print("FAIL", *what)


def lessons(course):
    for n in range(1, 5):
        yield from json.loads((ROOT / "content" / f"cad-course-{course}" / f"section-{n}.json").read_text())["lessons"]


def go(page, course, lesson, step, keep=False):
    """Opens a lesson at one step, as when a learner comes back to it."""
    key = f"computelounge-cadcourse{course}-v1"
    page.goto(f"{URL}/robots.txt")            # another page of the site: an open lesson would save its own state when it closes
    page.evaluate("""([key, id, at, n, keep]) => { const p = keep && JSON.parse(localStorage.getItem(key)) || {}; p.reached = {...p.reached, [id]: n}; p.at = {...p.at, [id]: at}; localStorage.setItem(key, JSON.stringify(p)); }""", [key, lesson["id"], step, len(lesson["steps"]), keep])
    page.goto(f"{URL}/cad-course-{course}/{lesson['id']}.html")


def ready(page):
    page.wait_for_function("() => { const b = document.querySelector('.is-current .pc-submit'); return b && !b.disabled; }", timeout=30000)
    page.wait_for_timeout(200)


def result(page):
    page.locator(".is-current .pc-submit").click()
    page.wait_for_timeout(200)
    return page.evaluate("() => { const r = document.querySelector('.is-current .pc-result'); return [r.classList.contains('is-pass'), r.textContent]; }")


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        courses = [a for a in sys.argv[1:] if a in "23"]
        for course in courses:
            for width in ((1280,) if "--quick" in sys.argv else (390, 768, 1280)):
                page = browser.new_context(viewport={"width": width, "height": 900}).new_page()
                page.on("pageerror", lambda e: note(False, page.url, "script error", str(e)[:200]))
                for name in ["index"] + [f"section-{n}-notes" for n in range(1, 5)]:
                    if page.goto(f"{URL}/cad-course-{course}/{name}.html").status == 200:
                        wide(page, width, name)
                    else:
                        note(False, course, name, "no such page")
                for l in lessons(course):
                    for i in range(len(l["steps"])):
                        go(page, course, l, i)
                        wide(page, width, l["id"], i + 1)
                        if l["steps"][i]["type"] == "code" and width == 1280:
                            ready(page)
                            r = result(page)
                            note(not r[0], l["id"], i + 1, "the start passes")
                            page.evaluate("() => document.querySelector('.is-current [data-pc-task]').wdPage.solve()")
                            page.wait_for_timeout(500)
                            r = result(page)
                            note(r[0], l["id"], i + 1, "the answer fails:", r[1])
                            full(page, l, i)
                page.context.close()
            print("course", course, "pages done")
        if "--clicks" in sys.argv:
            for course in courses:
                for width, whole in ((1280, True), (390, False)):
                    clicks(browser, course, width, whole)
        browser.close()
    print("Problems:", len(bad))
    sys.exit(bool(bad))


def wide(page, width, *where):
    got = page.evaluate("""async () => { const imgs = [...document.querySelectorAll('main img, article img')].filter(i => i.offsetParent); imgs.forEach(i => { i.loading = 'eager'; });
        await Promise.all(imgs.map(i => i.decode().catch(() => {})));
        return {over: document.documentElement.scrollWidth - innerWidth, broken: imgs.filter(i => !i.naturalWidth).map(i => i.src), noalt: imgs.filter(i => i.closest('.pc-step, [data-pc-step]') && !i.closest('.c3') && !i.alt).map(i => i.src)}; }""")
    note(got["over"] <= 0, width, *where, "is", got["over"], "px too wide")
    note(not got["broken"], width, *where, "pictures missing", got["broken"])
    note(not got["noalt"], width, *where, "no alt text", got["noalt"])


def full(page, l, i):
    page.locator('.is-current [data-do="full"]').click()
    page.wait_for_timeout(300)
    got = page.evaluate("""() => { const p = document.querySelector('.fs-panel'); if (!p) { return null; } const a = p.getBoundingClientRect(), g = document.querySelector('.c3--full .c3-grid').getBoundingClientRect(), f = document.querySelector('.c3--full [data-frame]').getBoundingClientRect();
        return {right: a.right, left: g.left, end: g.right, view: f.width, steps: p.querySelectorAll('.fs-body ol li').length, submit: !!p.querySelector('.pc-submit')}; }""")
    note(got and got["right"] <= got["left"] + 0.5 and got["end"] <= 1280 and got["steps"] > 0 and got["submit"] and got["view"] > 350, l["id"], i + 1, "full screen", got)
    page.locator('.c3--full [data-do="full"]').click()
    page.wait_for_timeout(200)
    note(not page.locator(".fs-panel").count(), l["id"], i + 1, "the panel stays after full screen")
    seen = page.evaluate("() => { const r = document.querySelector('.is-current [data-do=\\"full\\"]').getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight; }")
    note(seen, l["id"], i + 1, "the full screen button is not in view after full screen")


def clicks(browser, course, width, whole):
    """The first project after the warm-up, by its written steps, stage after stage, in the lesson pages."""
    page = browser.new_context(viewport={"width": width, "height": 900}).new_page()
    all_tasks, first = tasks(course), {"2": "penblock", "3": "lantern"}[course]
    for name, (stage, _) in all_tasks.items():
        if stage["cad"].get("run") != first:
            continue
        for l in lessons(course):
            for i, s in enumerate(l["steps"]):
                if s["type"] == "code" and s["cad"].get("run") == first and s["cad"].get("stand") == stage["cad"]["stand"]:
                    go(page, course, l, i, keep=True)
                    ready(page)
                    if whole:
                        page.locator('.is-current [data-do="full"]').click()
                        page.wait_for_timeout(300)
                    tool = Tool(page, ".is-current")
                    for ops in stage["ops"]:
                        for op in ops:
                            tool.do(op)
                    if whole:
                        page.screenshot(path=f"/tmp/full-{course}-{name}.png")
                    r = result(page)
                    note(r[0], width, name, "by clicks in the page:", r[1])
                    print("clicks", course, width, name, r[1][:60], "| tool says:", page.locator(".is-current [data-status]").inner_text()[:70])
                    page.wait_for_timeout(500)
    page.context.close()


if __name__ == "__main__":
    main()
