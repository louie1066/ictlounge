"""Excel Expert Section 11: goes through every step and solves every task with real clicks and typing in Chrome (phone, tablet and desktop).
Run: python3 generate.py, serve build/ on port 8765 (cd build && python3 -m http.server 8765), then python3 scripts/test_excel_expert_section11_browser.py [folder for screenshots]"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
R = str(Path(__file__).resolve().parent.parent) + "/"; B = "http://localhost:8765/excel-expert/"
L = json.load(open(R + "content/excel-expert/section-11.json"))["lessons"]
SHOTS = sys.argv[1] if len(sys.argv) > 1 else ""
bad = n = 0
def ok(name, c, extra=""):
    global bad, n
    n += 1
    if not c: bad += 1; print("FAIL", name, extra)
with sync_playwright() as p:
    ch = "/usr/bin/google-chrome"
    b = p.chromium.launch(executable_path=ch if os.path.exists(ch) else None, args=["--no-sandbox"])
    for w, theme in ((390, "light"), (1280, "dark"), (768, "light"), (320, "dark"), (1280, "light")):
        ph = w < 768
        ctx = b.new_context(viewport={"width": w, "height": 900}, has_touch=ph, is_mobile=ph)
        if not ph: ctx.grant_permissions(["clipboard-read", "clipboard-write"], origin="http://localhost:8765")
        ctx.route(lambda u: "localhost" not in u, lambda r: r.abort())
        prog = {"done": {}, "reached": {l["id"]: len(l["steps"]) - 1 for l in L}, "code": {}, "last": "", "help": {}}
        ctx.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.x){{sessionStorage.x=1;localStorage.setItem('computelounge-excelcourse4-v1',{json.dumps(json.dumps(prog))})}}}}catch(e){{}}")
        pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.set_default_timeout(5000)
        wide = lambda: pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
        st = lambda: pg.locator(".pc-step.is-current")
        hit = lambda x: (x.scroll_into_view_if_needed(), x.tap() if ph else x.click(), pg.wait_for_timeout(50))
        def cellin(k, v):
            hit(st().locator(f"td.xl-cell[data-key='{k}']").first)
            f = st().locator(".xl-formulabar").first
            if ph: f.fill(v); f.press("Enter")
            else: pg.keyboard.type(v); pg.keyboard.press("Enter")
            pg.wait_for_timeout(50)
        for li, l in enumerate(L):
            pg.goto(B + l["id"] + ".html"); pg.wait_for_timeout(300)
            for i, s in enumerate(l["steps"]):
                pg.evaluate("i=>{document.querySelectorAll('.pc-step').forEach((s,k)=>s.classList.toggle('is-current',k===i));}", i); pg.wait_for_timeout(80)
                name = f"{w} {theme} {l['id']} {i + 1}"
                ok(name + " width", wide() <= 1, wide())
                try:
                    if s["type"] == "code":
                        hit(st().get_by_role("button", name="Submit").first); ok(name + " starter fails", st().locator(".pc-result.is-fail").count() == 1)
                        for line in s["solution"]:
                            if (m := re.match(r"([A-Z]\d+): (.+)$", line)): cellin(m[1], m[2])
                            else: raise SystemExit("not read: " + line)
                        st().get_by_role("button", name="Submit").first.click(); pg.wait_for_timeout(120)
                        ok(name + " task", st().locator(".pc-result.is-pass").count() == 1, st().locator(".pc-checks").inner_text()[:400])
                except Exception as e: ok(name + " stopped", False, str(e)[:500])
                cut = pg.evaluate("()=>[...document.querySelectorAll('.pc-step.is-current td.xl-cell[data-key]')].filter(c=>{if(!c.innerText.trim())return false;const r=document.createRange();r.selectNodeContents(c);return r.getBoundingClientRect().width>c.clientWidth-6}).map(c=>c.innerText)")
                ok(name + " cut text", not cut, cut)
                ok(name + " after width", wide() <= 1, wide())
                if SHOTS and (w, theme) in ((390, "light"), (1280, "dark")): st().screenshot(path=f"{SHOTS}/{li + 1}-{i + 1:02}-{w}.png")
        pg.goto(B + "section-11-notes.html"); pg.wait_for_timeout(500); pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); pg.wait_for_timeout(300)
        ok(f"{w} notes width", wide() <= 1, wide());
        cut = pg.evaluate("()=>[...document.querySelectorAll('td.xl-cell[data-key]')].filter(c=>c.offsetParent&&c.innerText.trim()&&(()=>{const r=document.createRange();r.selectNodeContents(c);return r.getBoundingClientRect().width>c.clientWidth-6})()).map(c=>c.innerText)")
        ok(f"{w} notes cut text", not cut, cut)
        if SHOTS and w in (390, 1280): pg.screenshot(path=f"{SHOTS}/notes-{w}-{theme}.png", full_page=True)
        pg.goto(B + "index.html"); pg.wait_for_timeout(300); ok(f"{w} start page width", wide() <= 1, wide())
        for f in ("VelvetCurtain.xlsx", "BrambleStitch.xlsx", "BrambleWeeks.zip", "section-11-model-answer.xlsx", "section-11-project-code.txt", "section-11-lesson-code.txt"):
            ok(f, ctx.request.get(f"http://localhost:8765/files/excel-expert/{f}").ok)
        pg.goto(B + "excel-expert-final-quiz-and-certificate.html"); ok(f"{w} Section 10 goes on to Section 11", pg.locator("a.pc-next[href='what-power-query-does.html']").count() == 1)
        pg.goto(B + L[-1]["id"] + ".html"); ok(f"{w} Section 11 goes on to Section 12", pg.locator("a.pc-next[href='the-data-model.html']").count() == 1)
        ok(f"{w} {theme} script errors", not errs, errs[:3]); ctx.close()
    b.close()
print(n, "checks,", bad, "failed")
sys.exit(1 if bad else 0)
