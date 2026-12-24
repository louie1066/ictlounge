"""Logic Gates courses: does every lesson of the built sections in Chrome (taps at 390, keyboard at 1280), answers each question wrong and then right, checks that
every starting circuit fails and every finished one passes, tests saved work, Reset and the help ladder, then opens every screen at four widths in light and dark.
Build the site first. Run: python3 scripts/test_logic_browser.py [folder for pictures] for Logic Gates Basic. Add --advanced for Logic Gates Advanced,
and --only=half-adder,adding-machine for some lessons."""
import functools, http.server, json, re, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
ADVANCED = "--advanced" in sys.argv
if ADVANCED: sys.argv.remove("--advanced")
COURSE = "logic-course-2" if ADVANCED else "logic-course"
B, KEY, CUR = f"http://127.0.0.1:{srv.server_port}/{COURSE}/", "computelounge-logicgates-v2" if ADVANCED else "computelounge-logicgates-v1", ".pc-step.is-current "
ONLY = next((a[7:].split(",") for a in sys.argv if a.startswith("--only=")), None)
sys.argv = [a for a in sys.argv if not a.startswith("--only=")]
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
course = json.loads((ROOT / "content" / COURSE / "course.json").read_text(encoding="utf-8"))
LESSONS = [les for s in course["sections"] if s.get("file") for les in json.loads((ROOT / "content" / COURSE / s["file"]).read_text(encoding="utf-8"))["lessons"]]
if ONLY: LESSONS = [les for les in LESSONS if les["id"] in ONLY]
NOTES = [f"section-{s['number']}-notes" for s in course["sections"] if s.get("notes")]
bad = n = 0
def ok(good, label, extra=""):
    global bad, n
    n += 1
    if not good:
        bad += 1
        print("FAIL", label, extra)

sys.path.insert(0, str(ROOT / "scripts"))
from make_logic_section1 import gates_in, run, tree   # noqa: E402

def each(x):   # one expression, or a list with one for each output
    return x if isinstance(x, list) else [x]

def columns(t):   # the right 0s and 1s of a table step that are asked, row by row: working columns, then X (or C and S)
    names, given = sorted(set(re.findall(r"\b[A-Z]\b", " ".join(each(t["expr"]))))), t.get("workGiven")
    cols = [values(e, names) for e in [w for n, w in zip("PQR", t.get("work", [])) if given is not True and n not in (given or [])] + each(t["expr"])]
    return [c[k] for k in range(t.get("given", 0), len(cols[0])) for c in cols]

def values(expr, names=None):
    names = names or sorted(set(re.findall(r"\b[A-Z]\b", expr)))
    return [run(tree(expr), {x: k >> (len(names) - 1 - i) & 1 for i, x in enumerate(names)}) for k in range(2 ** len(names))]

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    def page(w, theme="light", state=None, h=900):
        ph = w < 768
        c = b.new_context(viewport={"width": w, "height": h}, has_touch=ph, is_mobile=ph, reduced_motion="reduce")
        c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;" + (f"localStorage.setItem('{KEY}',{json.dumps(json.dumps(state))})" if state else "") + "}}catch(e){}")
        g = c.new_page()
        g.errs = []
        g.on("pageerror", lambda e: g.errs.append(str(e)))
        return g

    # 1. Every lesson from start to end, by taps (phone) and by keyboard (computer)
    for w in (390, 1280):
        g = page(w)
        press = (lambda s: g.locator(s).first.tap()) if w < 768 else (lambda s: (g.locator(s).first.focus(), g.keyboard.press("Enter")))
        def fix(step, label):   # deletes every gate, then builds the answer (gates, or only a wire)
            for _ in range(5):
                gate = g.locator(CUR + ".lb-part--gate")
                if not gate.count(): break
                if w < 768: gate.first.locator(".lb-body, .lg-select-box").first.tap(position={"x": 30, "y": 8}); g.locator(CUR + ".lb-edit button:has-text('Delete')").tap()
                else: gate.first.focus(); g.keyboard.press("Delete")
            ans = step["logic"]["answer"]
            m = re.search(r"[A-Z]{2,}", " ".join(each(ans)))
            ins = step["logic"]["inputs"]
            dot = lambda k: press(CUR + f'[data-dot="{k}"]')
            if not m:
                dot(f"{ins[0]}|-1"); dot("X|0")
                return
            ids = lambda: set(g.locator(CUR + ".lb-part--gate").evaluate_all("l => l.map(x => x.dataset.part)"))
            made = {}
            for t in dict.fromkeys(x for e in each(ans) for x in gates_in(tree(e))):   # from the inputs to the output, as in the help ladder. A gate that is written twice is built once
                was = ids()
                press(CUR + f'.lb-add[aria-label="Add {"an" if t[0][0] in "AOX" else "a"} {t[0]} gate"]')
                made[t] = (ids() - was).pop()
                for k, kid in enumerate(t[1:]): dot(f"{made.get(kid, kid)}|-1"); dot(f"{made[t]}|{k}")
            for e, lamp in zip(each(ans), step["logic"]["outputs"]): dot(f"{made[tree(e)]}|-1"); dot(f"{lamp}|0")
        for les in LESSONS:
            g.goto(B + les["id"] + ".html")
            g.wait_for_timeout(150)
            for k, st in enumerate(les["steps"], 1):
                where = f"{w} {les['id']} step {k}"
                ok(g.locator(CUR).count() == 1 and f"Step {k} of" in g.inner_text(".pc-count"), where + ": the right screen")
                cont = g.locator(".pc-continue")
                ok(g.locator(CUR + ".lb-live:not(.is-ready)").count() == 0, where + ": circuits are drawn")
                if st["type"] == "learn": ok(cont.is_enabled(), where + ": Continue works")
                if st["type"] == "quiz":
                    right = int(g.locator(CUR + "[data-pc-quiz]").get_attribute("data-answer"))
                    if st.get("circuit", {}).get("mode") == "predict":
                        lamps = lambda: g.locator(CUR + ".lb-live .lg-lamp-value").all_text_contents()
                        ok(set(lamps()) == {"?"} and g.locator(CUR + ".lb-live .lg-bit").count() == 0, where + ": the output is hidden")
                        g.locator(CUR + ".lg-switch").first.click(); ok(set(lamps()) == {"?"}, where + ": the switches are fixed")
                    ok(g.locator(CUR + ".lb-live").count() == 0 or not st["circuit"].get("unnamed") or g.locator(CUR + ".lb-live .lb-label").count() == 0, where + ": the gate name is hidden")
                    for pick in ((right + 1) % len(st["options"]), right):
                        g.locator(CUR + ".quiz-option").nth(pick).click()
                        press(CUR + "[data-pc-action]")
                        ok(cont.is_enabled() == (pick == right), where + f": option {pick}")
                        if st.get("circuit", {}).get("mystery"):   # hidden gates: shown only when the answer is right
                            many, live = len(gates_in(tree(st["circuit"]["expr"]))), CUR + ".lb-live "
                            shown = [g.locator(live + ".lb-mystery").count(), g.locator(live + ".lb-label").count(), g.locator(live + ".lb-revealed").count()]
                            ok(shown == ([0, many, 1] if pick == right else [many, 0, 0]), where + ": the hidden gates", shown)
                            if pick == right:
                                ok(st["circuit"]["expr"] in g.inner_text(live + ".lb-revealed"), where + ": the expression is shown")
                                was = g.locator(live + ".lg-switch-value").first.text_content()
                                g.locator(live + ".lg-switch").first.click(); ok(g.locator(live + ".lg-switch-value").first.text_content() != was, where + ": the switches still work")
                    if st.get("circuit", {}).get("mode") == "predict":
                        ok(lamps() == re.findall(r"[01]", st["options"][0]), where + ": the lamp shows the answer")
                        was = g.locator(CUR + ".lb-live .lg-switch-value").first.text_content()
                        g.locator(CUR + ".lg-switch").first.click(); ok(g.locator(CUR + ".lb-live .lg-switch-value").first.text_content() != was, where + ": now the switches work")
                if st["type"] == "fill":
                    ok(g.evaluate("(() => { const p = document.querySelector('.pc-step.is-current .pc-fillcode'); return p.scrollWidth <= p.clientWidth + 1; })()"), where + ": the sentences fit")
                    for word in re.findall(r"\[\[(.+?)\]\]", "".join(st["code"])):
                        g.locator(CUR + "[data-pc-tile]:not(:disabled)").get_by_text(word, exact=True).first.click()
                    press(CUR + "[data-pc-action]")
                    ok(cont.is_enabled(), where + ": the right words pass", g.inner_text(CUR + "[data-pc-feedback]"))
                if st["type"] == "table":
                    want = columns(st["table"])
                    cells = g.locator(CUR + ".lb-cell")
                    press(CUR + "[data-pc-action]"); ok(not cont.is_enabled() and g.locator(CUR + ".lb-cell.is-wrong").count() == len(want), where + ": an empty table fails")
                    for i, v in enumerate(want):
                        if w < 768:
                            for _ in range(v + 1): cells.nth(i).tap()
                        else: cells.nth(i).focus(); g.keyboard.press(str(v))
                    press(CUR + "[data-pc-action]"); ok(cont.is_enabled(), where + ": the right table passes")
                if st["type"] == "write":   # an expression: empty, wrong, then right. By tiles on the phone, by typing on the computer
                    ans, box = st["write"]["expr"], g.locator(CUR + ".lb-expr")
                    press(CUR + "[data-pc-action]"); ok(not cont.is_enabled() and "Write the expression first" in g.inner_text(CUR + "[data-pc-feedback]"), where + ": an empty box fails")
                    swap = {"AND": "OR", "OR": "AND", "NAND": "AND", "NOR": "OR", "XOR": "OR"}   # the wrong gate, but one that the task allows
                    box.fill(re.sub(r"\bNOT\b", "", ans) if re.search(r"\bNOT\b", ans) else re.sub(r"[A-Z]{2,}", lambda m: swap[m[0]], ans)); press(CUR + "[data-pc-action]"); ok(not cont.is_enabled() and "should be" in g.inner_text(CUR + "[data-pc-feedback]"), where + ": a wrong expression names its first wrong row", g.inner_text(CUR + "[data-pc-feedback]"))
                    ok(g.locator(CUR + "button:has-text('Show the answer')").is_visible(), where + ": help after two tries")
                    if w < 768:
                        tap = lambda t: g.locator(CUR + ".lb-tiles .pc-tile").get_by_text(t, exact=True).tap()
                        tap("Clear"); ok(box.input_value() == "", where + ": Clear")
                        for word in re.findall(r"[A-Z]+|[()]", ans): tap(word)
                        ok(box.input_value() == ans, where + ": the tiles write it with the right spaces", box.input_value())
                        g.locator(CUR + ".lb-tile-edit").first.tap(); ok(box.input_value().strip() == ans[:-1].strip(), where + ": Delete", box.input_value()); tap(ans[-1])
                        press(CUR + "[data-pc-action]")
                    else: box.fill(st["write"].get("output", "X").lower() + " = " + ans.lower()); box.press("Enter")
                    ok(cont.is_enabled(), where + ": the right expression passes", g.inner_text(CUR + "[data-pc-feedback]"))
                if st["type"] == "code":
                    press(CUR + ".pc-submit"); ok(cont.is_enabled() == bool(st.get("optional")) and g.locator(CUR + ".pc-result.is-fail").count() == 1, where + ": the starting circuit fails")
                    ok("stuck" not in g.inner_text(CUR + ".pc-ladder").lower(), where + ": the help ladder opens")
                    fix(st, where)
                    press(CUR + ".pc-submit"); ok(cont.is_enabled(), where + ": the built circuit passes", g.inner_text(CUR + ".pc-result"))
                    ok(g.locator(CUR + ".lb-proof th.lb-work").count() == min(3, len({x for e in each(st["logic"]["answer"]) for x in gates_in(tree(e))} - {tree(e) for e in each(st["logic"]["answer"])})), where + ": the result shows the working columns")
                    if st["logic"].get("scene"): ok(g.locator(CUR + ".lbs.is-won.is-on").count() == 1 and len(g.inner_text(CUR + ".lbs-text strong")) > 5, where + ": the live picture comes to life")
                    if "data-lb-glitch" in st["html"]: ok(g.locator(CUR + ".lb-glitch.is-caught").count() == 1, where + ": Glitch is caught")
                ok(g.evaluate("document.documentElement.scrollWidth") <= w, where + ": the page is not too wide")
                press(".pc-continue")
                g.wait_for_timeout(30)
            ok(g.locator("[data-pc-done]").is_visible(), f"{w} {les['id']}: finished")
            if les.get("certificate"):
                g.fill("[data-lc-cert-input]", "Sam Lee"); ok(g.inner_text("[data-lc-cert-name]") == "Sam Lee", f"{w}: the name is on the certificate")
                g.evaluate("void (window.print = () => { window.printed = document.querySelector('.lc-print-copy').innerText; })"); press("[data-lc-cert-print]"); ok("Sam Lee" in g.evaluate("window.printed || ''"), f"{w}: the certificate prints")
                if SHOTS: g.locator("[data-pc-done]").screenshot(path=str(SHOTS / f"{w}-certificate.png"))
            ok(not g.errs, f"{w} {les['id']}: no script errors", g.errs)
        g.goto(B + "index.html")
        ok("finished" in g.inner_text("[data-pc-section-progress]"), "the course page counts the finished lessons", g.inner_text("[data-pc-section-progress]"))

    # 2. Saved work, Reset and the help ladder
    les = next(x for x in LESSONS if any(s["type"] == "code" and s["logic"].get("start") for s in x["steps"]))
    k = next(i for i, s in enumerate(les["steps"]) if s["type"] == "code")
    g = page(1280, state={"done": {}, "reached": {les["id"]: k}, "code": {}, "last": "", "help": {}})
    g.goto(B + les["id"] + ".html")
    first = g.locator(CUR + ".lb-board").inner_html()
    g.click(CUR + ".lb-add >> nth=0"); g.wait_for_timeout(500); count = g.locator(CUR + ".lb-part--gate").count()
    g.reload(); g.wait_for_timeout(200); ok(g.locator(CUR + ".lb-part--gate").count() == count, "the circuit is saved")
    g.click(CUR + "button:has-text('Reset board')"); ok(g.locator(CUR + ".lb-board").inner_html() == first, "Reset brings back the starting circuit")
    g.click(CUR + "button:has-text('Undo reset')"); ok(g.locator(CUR + ".lb-part--gate").count() == count, "Undo reset")
    g.click(CUR + ".pc-submit"); g.click(CUR + "button:has-text('Show the next line')"); g.click(CUR + "button:has-text('Show the full solution')"); g.click(CUR + "button:has-text('Put it on my board')")
    g.click(CUR + ".pc-submit"); ok(g.locator(".pc-continue").is_enabled(), "the solution from the help ladder passes")

    # A locked box: the hidden gates are shown as soon as the switches open it, and only once
    for les in LESSONS:
        for k, st in enumerate(les["steps"]):
            if not st.get("circuit", {}).get("opens"): continue
            g = page(390, state={"done": {}, "reached": {les["id"]: k}, "code": {}, "last": "", "help": {}})
            g.goto(B + les["id"] + ".html"); g.wait_for_timeout(200)
            expr, live = st["circuit"]["expr"], CUR + ".lb-live "
            names = sorted(set(re.findall(r"\b[A-Z]\b", expr)))
            row = f"{values(expr).index(1):0{len(names)}b}"
            for name, v in zip(names, row):
                ok(g.locator(live + ".lb-revealed").count() == 0 and g.locator(live + ".lb-mystery").count() > 0, les["id"] + ": the gates are hidden while the box is locked")
                if v == "1": g.locator(live + f'[data-part="{name}"]').tap()
            ok(g.locator(live + ".lb-revealed").count() == 1 and g.locator(live + ".lb-mystery").count() == 0, les["id"] + ": the gates are shown when the box opens")
            first = g.locator(live + ".lg-switch").first
            first.tap(); ok(g.locator(live + ".lb-revealed").count() == 0 and g.locator(live + ".lb-mystery").count() > 0 and g.locator(live + ".lb-why").count() == 0, les["id"] + ": the gates are hidden again when the box locks")
            first.tap(); ok(g.locator(live + ".lb-revealed").count() == 1 and g.locator(live + ".lb-mystery").count() == 0, les["id"] + ": the gates come back when the box opens again")
            g.locator(CUR + ".quiz-option").nth(int(g.locator(CUR + "[data-pc-quiz]").get_attribute("data-answer"))).click(); g.locator(CUR + "[data-pc-action]").first.tap()
            ok(g.locator(live + ".lb-revealed").count() == 1 and not g.errs, les["id"] + ": they are shown only once", g.errs)
            first.tap(); ok(g.locator(live + ".lb-revealed").count() == 1 and g.locator(live + ".lb-mystery").count() == 0, les["id"] + ": they stay on show after the right answer")

    # 3. The notes page: every practice task
    for name in NOTES:
        g = page(390)
        g.goto(B + name + ".html"); g.wait_for_timeout(300)
        ok(g.locator("[data-lb-practice] .lb").count() == g.locator("[data-lb-practice]").count() > 0, name + ": the boards work")
        g.locator("[data-lb-table] .quiz-button").first.tap(); ok(g.locator(".lb-cell.is-wrong").count() > 0, name + ": the tables are checked")
        for i in range(g.locator("[data-lb-write]").count()):   # the expressions to write
            wr = g.locator("[data-lb-write]").nth(i)
            wr.locator(".lb-expr").fill(json.loads(wr.get_attribute("data-lb-write"))["expr"]); wr.locator(".quiz-button").first.tap()
            ok("Correct" in wr.evaluate("e => e.nextElementSibling.innerText"), name + f": expression {i + 1} is marked")
        g.locator("[data-lb-practice] .pc-submit").first.tap(); ok(g.locator("[data-lb-practice] .pc-result.is-fail").count() == 1, name + ": an empty board fails")
        ok(not g.errs, name + ": no script errors", g.errs)
        ws = g.locator("a[href$='.pdf']")
        ok(ws.count() >= 2 and all((ROOT / "build" / ws.nth(i).get_attribute("href").replace("../", "")).exists() for i in range(2)), name + ": the worksheet links work")

    # 4. Every screen at four widths, light and dark
    for w in (320, 390, 768, 1280):
        for theme in ("light", "dark"):
            for les in LESSONS:
                g = page(w, theme)
                g.goto(B + les["id"] + ".html")
                for k in range(1, len(les["steps"]) + 1):
                    g.evaluate("""k => { const s = document.querySelectorAll('.pc-step'); s.forEach((x, i) => x.classList.toggle('is-current', i === k - 1)); window.dispatchEvent(new Event('resize')); }""", k)
                    g.wait_for_timeout(60)
                    ok(g.evaluate("document.documentElement.scrollWidth") <= w, f"{w} {theme} {les['id']} step {k}: too wide")
                    ok(g.evaluate("[...document.querySelectorAll('.pc-step.is-current :is(.lb-fill, .lb-side)')].every(e => e.scrollWidth <= e.clientWidth + 1)"), f"{w} {theme} {les['id']} step {k}: a table is too wide")
                    ok(g.evaluate("[...document.querySelectorAll('.pc-step.is-current .lb-add')].every(e => e.scrollWidth <= e.clientWidth + 1)"), f"{w} {theme} {les['id']} step {k}: a gate button is cut off")
                    if SHOTS and (w, theme) in ((390, "light"), (1280, "light"), (390, "dark")):
                        g.locator(CUR).screenshot(path=str(SHOTS / f"{w}-{theme}-{les['id']}-{k:02d}.png"))
                ok(not g.errs, f"{w} {theme} {les['id']}: no script errors", g.errs)
                g.context.close()
            for name in NOTES + ["index"]:
                g = page(w, theme)
                g.goto(B + name + ".html"); g.wait_for_timeout(250)
                ok(g.evaluate("document.documentElement.scrollWidth") <= w, f"{w} {theme} {name}: too wide", g.evaluate("document.documentElement.scrollWidth"))
                if SHOTS and theme == "light": g.screenshot(path=str(SHOTS / f"{w}-{name}.png"), full_page=True)
                g.context.close()
    b.close()
print(n, "checks,", bad, "failed")
sys.exit(1 if bad else 0)
