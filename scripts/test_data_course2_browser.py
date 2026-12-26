"""Opens every page of Data Analysis Intermediate and shows every step at 390, 768 and 1280 px, light and dark: no sideways scroll (a code box may scroll up to 8 px), no page errors, pictures loaded, demos drawn.
Run: python3 generate.py, then python3 scripts/test_data_course2_browser.py [folder for screenshots]"""
import functools
import http.server
import json
import sys
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}/data-course-2/"
bad, seen = [], 0
WIDE = """(k) => { const s = document.querySelectorAll('.pc-step'); s.forEach((x, i) => x.classList.toggle('is-current', i === k));
  const cur = s[k], out = []; const w = document.documentElement.clientWidth;
  if (document.documentElement.scrollWidth > w) out.push('page ' + document.documentElement.scrollWidth);
  cur.querySelectorAll('pre').forEach(p => { if (p.scrollWidth > p.clientWidth + 8 && p.offsetParent) out.push('code ' + p.scrollWidth + '>' + p.clientWidth + ' ' + p.textContent.slice(0, 40)); });
  cur.querySelectorAll('[data-ds-demo]').forEach(d => { if (!d.querySelector('svg *')) out.push('empty demo'); });
  return out; }"""
lessons = [(n, l) for n in range(1, 11) for l in json.loads((ROOT / f"content/data-course-2/section-{n}.json").read_text(encoding="utf-8"))["lessons"]]
with sync_playwright() as p:
    b = p.chromium.launch()
    for width, theme in ((390, "light"), (390, "dark"), (768, "light"), (1280, "dark"), (1280, "light")):
        page = b.new_page(viewport={"width": width, "height": 900})
        page.add_init_script(f"try {{ localStorage.setItem('theme', '{theme}') }} catch (e) {{}}")
        page.on("pageerror", lambda e: bad.append(("error", page.url.split("/")[-1], str(e)[:120])))
        page.on("response", lambda r: r.status >= 400 and "/api/" not in r.url and bad.append(("missing", r.url)))
        for n, l in lessons:
            page.goto(base + l["id"] + ".html")
            page.evaluate(f"document.documentElement.setAttribute('data-theme', '{theme}')")
            for k in range(len(l["steps"])):
                seen += 1
                for x in page.evaluate(WIDE, k):
                    bad.append((width, theme, l["id"], k + 1, x))
                if SHOTS and "demo" in l["steps"][k] and width != 768:
                    page.locator(".pc-step.is-current [data-ds-demo]").screenshot(path=str(SHOTS / f"{l['steps'][k]['demo']['kind']}-{width}-{theme}.png"))
        for name in ["index"] + [f"section-{n}-notes" for n in range(1, 11)]:
            r = page.goto(base + name + ".html")
            if r.status == 200 and page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth"):
                bad.append((width, theme, name, "page too wide"))
            elif r.status != 200:
                bad.append(("no page", name))
        page.close()
    b.close()
print(seen, "steps shown,", len(bad), "problems")
for x in bad[:40]:
    print("BAD", x)
raise SystemExit(bool(bad))
