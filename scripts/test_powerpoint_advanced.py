"""PowerPoint Advanced in Chrome. Needs a server: python3 -m http.server 8765 --directory build
Run: python3 scripts/test_powerpoint_advanced.py 1 [shots] [expert: PowerPoint Expert]   Every lesson and notes page of a section at 390, 768, 1024 and 1280: no script errors, nothing wider than the page.
Every task: its solution, put in the editor of the page, passes Submit. "shots": pictures in /tmp/shots."""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
n, shots = int(sys.argv[1]), "shots" in sys.argv
course = "powerpoint-expert" if "expert" in sys.argv else "powerpoint-advanced"
data = json.loads((ROOT / f"content/{course}/section-{n}.json").read_text(encoding="utf-8"))["lessons"]
bad, good = [], 0
URL = f"http://localhost:8765/{course}/"
OUT = Path("/tmp/shots")
OUT.mkdir(exist_ok=True)
SHOW_ALL = "document.querySelectorAll('[data-pc-step]').forEach(s => { s.hidden = false; s.classList.add('is-current'); })"
WIDE = "() => { const w = document.documentElement.clientWidth; return document.documentElement.scrollWidth > w + 1 ? [...document.querySelectorAll('main *')].filter(e => e.getBoundingClientRect().right > w + 1).slice(0, 3).map(e => e.className || e.tagName).join(' | ') || 'page' : ''; }"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for w in (390, 768, 1024, 1280):
        pg = b.new_page(viewport={"width": w, "height": 900})
        pg.on("pageerror", lambda e: bad.append(f"{w} script error: {e}"))
        for les in [*data, None]:
            name = les["id"] if les else next(x.name[:-5] for x in (ROOT / "build" / course).glob(f"section-{n}-notes*.html"))
            pg.goto(URL + name + ".html")
            pg.evaluate(SHOW_ALL)
            pg.wait_for_timeout(150)
            wide = pg.evaluate(WIDE)
            (bad.append(f"{w} {name}: too wide: {wide}") if wide else None)
            good += 1
            if shots and w in (390, 1280):
                pg.screenshot(path=str(OUT / f"{n}-{name}-{w}.png"), full_page=True)
            if les and w in (390, 1280):
                tasks = [s for s in les["steps"] if s["type"] == "code"]
                boxes = pg.query_selector_all("[data-pc-task]")
                if len(boxes) != len(tasks):
                    bad.append(f"{name}: {len(boxes)} task boxes for {len(tasks)} tasks")
                for box, t in zip(boxes, tasks):
                    box.evaluate("(e, s) => e.wdPage.solve(s)", t["solution"])
                    box.query_selector(".pc-submit").evaluate("e => e.click()")
                    pg.wait_for_timeout(30)
                    if not box.query_selector(".pc-result.is-pass"):
                        bad.append(f"{w} {name} / {t['title']}: " + " / ".join(x.inner_text() for x in box.query_selector_all(".pc-check-msg")))
                    good += 1
        pg.close()
    # Every box of js/powerpoint-advanced.js, by hand: each list, number, tick and button is used once. Nothing may stop the script, and Undo must work after it
    pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.on("pageerror", lambda e: bad.append(f"box: script error: {e} {(e.stack or '')[:300]}"))
    used = 0
    for les in data:
        pg.goto(URL + les["id"] + ".html")
        pg.evaluate(SHOW_ALL)
        used += pg.evaluate("""() => {
          let n = 0; const seen = new Set();
          document.querySelectorAll('.wd.ppt').forEach(d => d.querySelectorAll('.ppt-rb-adv').forEach(b => {
            const key = b.className.replace(/.*ppt-rb-adv-/, '');
            const box = () => d.querySelector('.ppt-textbox');
            d.querySelectorAll('.ppt-thumb').forEach((t, i) => { if (i > 5) return; t.click(); if (b.getAttribute('aria-expanded') !== 'true') b.click();
              const names = [...box().querySelectorAll('[data-set]')].map(e => e.getAttribute('data-set'));
              names.forEach(s => { const e = box().querySelector('[data-set="' + CSS.escape(s) + '"]'); if (!e || e.disabled) return; n++;
                if (e.tagName === 'SELECT') { e.selectedIndex = (e.selectedIndex + 1) % e.options.length; e.dispatchEvent(new Event('change')); }
                else if (e.type === 'checkbox') { e.checked = !e.checked; e.dispatchEvent(new Event('change')); }
                else if (e.tagName === 'BUTTON') { e.click(); document.querySelectorAll('.ppt-show-stop').forEach(x => x.click()); }
                else { e.value = e.type === 'number' ? String(Number(e.min || 0) + Number(e.step || 1)) : 'Test'; e.dispatchEvent(new Event('input')); e.dispatchEvent(new Event('change')); }
                if (!box().querySelector('.ppa-pane')) { b.click(); if (b.getAttribute('aria-expanded') !== 'true') b.click(); } });
            });
            d.querySelector('.ppt-rb-undo').click();
          }));
          return n; }""")
        pg.wait_for_timeout(300)
    print(used, "controls used by hand")
    b.close()
print(good, "checks,", len(bad), "problems")
print("\n".join(bad[:20]))
sys.exit(bool(bad))
