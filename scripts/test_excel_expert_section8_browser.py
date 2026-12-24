"""Excel Expert Section 8: solves every task and does every try-it step with real clicks in Chrome (phone, tablet and desktop).
Run: python3 generate.py, serve build/ on port 8765 (cd build && python3 -m http.server 8765), then python3 scripts/test_excel_expert_section8_browser.py [folder for screenshots] """
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
R = str(Path(__file__).resolve().parent.parent) + "/"; B = "http://localhost:8765/excel-expert/"
L = json.load(open(R + "content/excel-expert/section-8.json"))["lessons"]
SHOTS = sys.argv[1] if len(sys.argv) > 1 else ""
bad = n = 0
def ok(name, c, extra=""):
    global bad, n
    n += 1
    if not c: bad += 1; print("FAIL", name, extra)
# (lesson, step): a list of (solution lines, words that must be in the chart's text for screen readers or in the message under the sheet; "!" in front: must not be there)
TRY = {
    (0, 0): [(["Histogram of B1:B21", "part 0"], ["Histogram chart of B1:B21", "4 to 17: 13 numbers"])],
    (0, 2): [(["Bins: width 10"], ["4 to 14: 11 numbers", "14 to 24: 6 numbers"]), (["Bins: width 2"], ["4 to 6: 2 numbers"]), (["Bins: width 50"], ["4 to 54: 20 numbers"]), (["Bins: count 5"], ["37.6 to 46: 1 number"])],
    (0, 3): [(["Bins: width 10, underflow 10, overflow 40"], ["10 or less: 5 numbers", "10 to 20: 11 numbers", "more than 40: 1 number"]), (["undo"], ["!10 or less", "4 to 14"])],
    (0, 4): [([], ["10 to 20: 11 numbers"]), (["B12: 21"], ["10 to 20: 10 numbers", "20 to 30: 3 numbers"])],
    (1, 0): [(["Box and Whisker chart of A1:A8", "part 0"], ["median 8, box from 5 to 12, whiskers from 3 to 13, mean 8, no outliers"])],
    (1, 2): [(["Box and Whisker chart of A1:B15", "part 1"], ["Sunny: median 62, box from 51 to 73", "Rainy: median 24, box from 21 to 27"])],
    (1, 4): [(["part 0"], ["median 14", "mean 22, outlier 73"]), (["A8: 17"], ["mean 14, no outliers"])],
    (1, 6): [(["Inner points: on", "Mean line: on"], ["Sunny: median 62"]), (["Quartiles: Inclusive median"], ["Sunny: median 62, box from 54.5 to 71"])],
    (2, 0): [(["Waterfall chart of A1:B7", "part 3", "part 3"], ["Rent: decrease of 500, from 1570 to 1070", "End: increase of 690, from 690 to 1380"])],
    (2, 1): [(["Set as total: End", "Set as total: Start"], ["End: total 690", "Start: total 800"])],
    (2, 3): [(["B7: 1000"], ["End: total 1000"]), (["B7: 690", "Connector lines: off"], ["End: total 690"])],
    (2, 5): [(["Set as total: Net sales", "Set as total: Profit"], ["Net sales: total 800", "Profit: total 200"])],
    (3, 0): [(["Funnel chart of A1:B6", "part 4"], ["Funnel chart of A1:B6", "Paid: 280, 23% of the first stage, 40 fewer than the stage before"])],
    (3, 2): [([], ["no legend. Typed an address: 320. Opened"]), (["sort B2"], ["no legend. Opened the web shop: 1200. Looked at a towel: 1000", "Paid: 280"])],
    (3, 4): [(["part 2"], ["Put it in the basket: 400, 33% of the first stage, 600 fewer"]), (["B4: 700"], ["Typed an address: 320, 27% of the first stage, 380 fewer"])],
    (3, 6): [(["part 2"], ["Red towels: 50, 56% of the first stage, 20 fewer"])],
    (4, 0): [(["Sunburst chart of A1:D9", "part 0"], ["Beach: 2000, 59% of the total", "Food: 1400, 41% of the total"])],
    (4, 2): [(["part 7", "part 8", "part 9"], ["Food > Ice cream > Cones: 700, 21% of the total"]), (["D6: 2000"], ["no legend. Food: 2700"])],
    (4, 3): [(["A4: Beach"], ["Beach: 2000", "Food: 1400"]), (["A4: Food"], ["Food > Toys > Buckets: 400", "Beach: 1400"]), (["undo"], ["Beach > Toys > Buckets: 400"])],
    (4, 5): [(["Sunburst chart of A1:B5"], ["Cones: 700, 50% of the total"])],
    (5, 4): [(["Waterfall chart of A1:B6", "Set as total: Grand Total"], ["Grand Total: total 3400", "Drinks: increase of 400, from 3000 to 3400"])],
}
with sync_playwright() as p:
    ch = "/usr/bin/google-chrome"
    b = p.chromium.launch(executable_path=ch if os.path.exists(ch) else None, args=["--no-sandbox"])
    for w, theme in ((390, "light"), (1280, "dark"), (768, "light"), (390, "dark"), (1280, "light")):
        ph = w < 768
        ctx = b.new_context(viewport={"width": w, "height": 900}, has_touch=ph, is_mobile=ph)
        ctx.route(lambda u: "localhost" not in u, lambda r: r.abort())
        prog = {"done": {}, "reached": {l["id"]: len(l["steps"]) - 1 for l in L}, "code": {}, "last": "", "help": {}}
        ctx.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.x){{sessionStorage.x=1;localStorage.setItem('computelounge-excelcourse4-v1',{json.dumps(json.dumps(prog))})}}}}catch(e){{}}")
        pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.set_default_timeout(5000)
        wide = lambda: pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
        st = lambda: pg.locator(".pc-step.is-current")
        hit = lambda x: (x.scroll_into_view_if_needed(), x.tap() if ph else x.click(), pg.wait_for_timeout(50))
        panel = lambda: st().locator(".ec .cx-panel:visible").first
        tool = lambda k: hit(st().locator(f"[data-ec='{k}']").first)
        def inside(x):   # the middle of a ring is a hole, so look for a point that is on the part itself
            x.scroll_into_view_if_needed(); at = x.evaluate("e=>{const r=e.getBoundingClientRect();for(const n of [2,4,8,16])for(let i=1;i<n;i++)for(let j=1;j<n;j++){const x=r.left+r.width*i/n,y=r.top+r.height*j/n;if(document.elementFromPoint(x,y)===e)return [x,y]}return null}")
            pg.touchscreen.tap(*at) if ph else pg.mouse.click(*at); pg.wait_for_timeout(50)
        def close(): ok("panel width", wide() <= 1, wide()); hit(panel().locator(".xl-panel-ok"))
        tick = lambda lab, on=True: panel().get_by_label(lab, exact=True).set_checked(on)
        def do(line):
            if (m := re.match(r"(Histogram|Box and Whisker chart|Waterfall chart|Funnel chart|Sunburst chart) of (.+)$", line)):
                if not ph and st().locator("td.xl-cell[data-key='" + m[2].split(":")[1] + "']").is_visible():   # a real drag with the mouse
                    a, z = (st().locator(f"td.xl-cell[data-key='{k}']").first for k in m[2].split(":")); a.scroll_into_view_if_needed(); p1, p2 = a.bounding_box(), z.bounding_box()
                    pg.mouse.move(p1["x"] + 12, p1["y"] + 10); pg.mouse.down(); pg.mouse.move(p2["x"] + 14, p2["y"] + 8, steps=8); pg.mouse.up()
                    if st().locator(".xl-namebox").input_value() != m[2]: f = st().locator(".xl-namebox"); f.fill(m[2]); f.press("Enter")
                else: f = st().locator(".xl-namebox"); f.fill(m[2]); f.press("Enter")
                hit(st().locator("button.xl-rb-adv", has_text={"H": "Histogram", "B": "Box and Whisker", "W": "Waterfall", "F": "Funnel", "S": "Sunburst"}[line[0]]).first)
            elif (m := re.match(r"Bins: (.+)$", line)):
                if not st().locator("[data-ec='bins']").count(): raise SystemExit("no histogram")
                tool("bins"); have = m[1]
                for lab, k in (("Bin width", "width"), ("Number of bins", "count"), ("Overflow bin", "overflow"), ("Underflow bin", "underflow")):
                    q = re.search(k + r" (-?[\d.]+)", " " + have.replace("underflow", "under-flow") if k == "overflow" else have)
                    f = panel().locator(f"input[type=text][aria-label='{lab}']")
                    if q: f.fill(q[1])
                close()
            elif (m := re.match(r"Quartiles: (.+)$", line)): tool("series"); tick(m[1]); close()
            elif (m := re.match(r"(Outlier points|Inner points|Mean markers|Mean line|Connector lines): (on|off)$", line)): tool("series"); tick("Show " + m[1].lower(), m[2] == "on"); close()
            elif (m := re.match(r"Set as total: (.+)$", line)):
                for t in m[1].split(", "): tool("total"); panel().locator("select").select_option(label=t); tick("Set as total"); close()
            elif (m := re.match(r"The (chart|horizontal axis|vertical axis) title is (.+)$", line)): tool("elements"); panel().get_by_label({"c": "Chart Title", "h": "Horizontal axis title", "v": "Vertical axis title"}[m[1][0]] + " text").fill(m[2]); close()
            elif (m := re.match(r"The (legend|data labels?) (?:is|are) (on|off)$", line)): tool("elements"); tick("Legend" if m[1] == "legend" else "Data Labels", m[2] == "on"); close()
            elif (m := re.match(r"part (\d+)$", line)): inside(st().locator(f".ec [data-part='{m[1]}']"))
            elif (m := re.match(r"(?:sort |Sort A2:B5 by )([A-Z])", line)): hit(st().locator(f"td.xl-cell[data-key='{m[1]}2']").first); hit(st().get_by_role("button", name=re.compile("^Sort Z to A")).first)
            elif line == "undo": hit(st().get_by_role("button", name=re.compile("Undo")).first)
            elif (m := re.match(r"([A-Z]\d+): (.+)$", line)):
                hit(st().locator(f"td.xl-cell[data-key='{m[1]}']").first)
                f = st().locator(".xl-formulabar").first
                if ph: f.fill(m[2]); f.press("Enter")
                else: pg.keyboard.type(m[2]); pg.keyboard.press("Enter")
                pg.wait_for_timeout(50)
            else: raise SystemExit("not read: " + line)
        for li, l in enumerate(L):
            pg.goto(B + l["id"] + ".html"); pg.wait_for_timeout(300)
            for i, s in enumerate(l["steps"]):
                pg.evaluate("i=>{document.querySelectorAll('.pc-step').forEach((s,k)=>s.classList.toggle('is-current',k===i));}", i); pg.wait_for_timeout(100)
                name = f"{w} {theme} {l['id']} {i + 1}"
                ok(name + " width", wide() <= 1, wide())
                try:
                    if s["type"] == "code":
                        for line in s["solution"]: do(line)
                        st().get_by_role("button", name="Submit").first.click(); pg.wait_for_timeout(120)
                        ok(name + " task", st().locator(".pc-result.is-pass").count() == 1, st().locator(".pc-result").first.inner_text()[:300] if st().locator(".pc-result").count() else "")
                    elif "sheet" in s:
                        ok(name + " is tested", (li, i) in TRY)
                        for lines, want in TRY.get((li, i), []):
                            for line in lines: do(line)
                            t = st().locator(".ec .cx-pic").get_attribute("aria-label") + " " + st().inner_text()
                            for q in want: ok(name, (q.lstrip("!") in t) != q.startswith("!"), (q, t[:700]))
                except Exception as e: ok(name + " stopped", False, str(e)[:500])
                small = pg.evaluate("()=>{const s=document.querySelector('.pc-step.is-current .ec svg');if(!s)return '';const v=s.getBoundingClientRect(),out=[];s.querySelectorAll('text').forEach(t=>{const r=t.getBoundingClientRect();if(r.left<v.left-1||r.right>v.right+1||r.top<v.top-1||r.bottom>v.bottom+1)out.push(t.textContent)});return out.join('|')}")
                cut = pg.evaluate("()=>[...document.querySelectorAll('.pc-step.is-current td.xl-cell[data-key]')].filter(c=>{if(!c.innerText.trim())return false;const r=document.createRange();r.selectNodeContents(c);return r.getBoundingClientRect().width>c.clientWidth-2||[...c.querySelectorAll('*')].some(x=>x.scrollWidth>x.clientWidth+1&&x.clientWidth>0)}).map(c=>c.innerText)")
                ok(name + " cut text", not cut, cut)
                ok(name + " chart text inside", not small, small)
                ok(name + " after width", wide() <= 1, wide())
                if SHOTS and "sheet" in s and (w, theme) in ((390, "light"), (1280, "dark"), (768, "light")): st().screenshot(path=f"{SHOTS}/{li + 1}-{i + 1:02}-{w}.png")
        for page in ("notes-8", "section-8-notes"):   # the notes page: width, charts and cut text
            if not (Path(R) / "build/excel-expert" / (page + ".html")).exists(): continue
            pg.goto(B + page + ".html"); pg.wait_for_timeout(600); pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); pg.wait_for_timeout(300)
            ok(f"{w} notes width", wide() <= 1, wide())
            ok(f"{w} notes charts", pg.locator(".ec svg").count() >= 20, pg.locator(".ec svg").count())
            cut = pg.evaluate("()=>[...document.querySelectorAll('td.xl-cell[data-key]')].filter(c=>c.offsetParent&&c.innerText.trim()&&(()=>{const r=document.createRange();r.selectNodeContents(c);return r.getBoundingClientRect().width>c.clientWidth-2})()).map(c=>c.innerText)")
            ok(f"{w} notes cut text", not cut, cut)
            if SHOTS and theme == "light": pg.screenshot(path=f"{SHOTS}/notes-{w}.png", full_page=True)
        pg.goto(B + "index.html"); pg.wait_for_timeout(400); ok(f"{w} index width", wide() <= 1, wide())
        ok(f"{w} {theme} errors", not errs, errs[:3]); print(w, theme, "done", n, bad, flush=True); ctx.close()
print("total", n, "bad", bad)
sys.exit(1 if bad else 0)
