"""Flowcharts Basic in Chrome: does every lesson from start to end (taps at 390, mouse at 768, keyboard at 1280), answers each question wrong and then right, checks that every
draw task fails at first and passes when the flowchart is drawn with the buttons, then does the notes page and the online worksheet, tests saved work and the help
ladder, and opens every screen at four widths in light and dark. Build the site first. Run: python3 scripts/test_flowchart_lessons.py [folder for pictures] [--only=decisions] [--sections=3] [--notes] [--advanced]
--advanced does the same for Flowcharts Advanced, with its structure diagrams, parts to sort and subroutines, and the quiz on its start page."""
import functools, http.server, json, re, subprocess, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
ADV = "--advanced" in sys.argv
if ADV: sys.argv.remove("--advanced")
SLUG = "flowchart-course-2" if ADV else "flowchart-course"
B, KEY, CUR = f"http://127.0.0.1:{srv.server_port}/{SLUG}/", f"computelounge-flowcharts-v{2 if ADV else 1}", ".pc-step.is-current "
ONLY = next((a[7:].split(",") for a in sys.argv if a.startswith("--only=")), None)
SHOTS = next((Path(a) for a in sys.argv[1:] if not a.startswith("--")), None)
if SHOTS: SHOTS.mkdir(parents=True, exist_ok=True)
DIR = ROOT / "content" / SLUG
course = json.loads((DIR / "course.json").read_text(encoding="utf-8"))
PARTS = next((a[11:].split(",") for a in sys.argv if a.startswith("--sections=")), None)      # --sections=3: only these sections, with their notes and worksheets
SECTIONS = [s for s in course["sections"] if s.get("file") and (not PARTS or str(s["number"]) in PARTS)]
LESSONS = [les for s in SECTIONS for les in json.loads((DIR / s["file"]).read_text(encoding="utf-8"))["lessons"] if (not ONLY or les["id"] in ONLY) and "--notes" not in sys.argv]      # --notes: only the notes pages and worksheets
bad = n = 0
def ok(good, label, extra=""):
    global bad, n
    n += 1
    if not good:
        bad += 1
        print("FAIL", label, extra)

NAMES = {"terminator": "Terminator", "process": "Process", "decision": "Decision", "io": "Input / output", "subroutine": "Subroutine"}
def laid(code):
    js = "const F=require('./js/flowchart-core.js');console.log(JSON.stringify(F.fromPseudocode(process.argv[1])))"
    return json.loads(subprocess.run(["node", "-e", js, code], cwd=ROOT, capture_output=True, text=True, check=True).stdout)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    def page(w, theme="light", state=None, still=True):
        ph = w < 768
        c = b.new_context(viewport={"width": w, "height": 900}, has_touch=ph, is_mobile=ph, reduced_motion="reduce" if still else "no-preference")
        c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;" + (f"localStorage.setItem('{KEY}',{json.dumps(json.dumps(state))})" if state else "") + "}}catch(e){}")
        g = c.new_page()
        g.errs = []
        g.on("pageerror", lambda e: g.errs.append(str(e)))
        return g
    def presser(g, w):
        def press(q):
            q = g.locator(q).first if isinstance(q, str) else q.first
            if w < 768: q.tap()
            elif w < 1000: q.click()
            else: q.focus(); g.keyboard.press("Enter")
        return press

    def build_sub(g, w, box, flow, where):
        """A board with a subroutine on the right: the main flowchart uses it. Two symbols can have the same words, so this goes by place."""
        press, name = presser(g, w), flow["sub"]["name"]
        words = lambda q: press(g.locator(box + "[data-wordlist] button").get_by_text(q, exact=True))
        first = lambda label: g.locator(box + f"[data-shape][aria-label^='{label}']").first
        if "IF" not in flow["answer"].split():      # use it above and below the output
            for label in ("Terminator: START", "Input / output: OUTPUT"): press(first(label)); press(box + '[data-add="subroutine"]'); words(name)
            return
        press(first("Input / output: INPUT"))
        press(box + '[data-add="decision"]'); words("Water < 5?")
        g.locator(box + "[data-join]").select_option(label="OUTPUT Water")

    def build_ids(g, w, box, flow, where):
        """For flowcharts with the same words in more than one symbol (two loops with Index), or with the subroutine Swap: symbols go by number, not by words.
        The arrows are followed here in the same way as on the board, so only what is missing is changed."""
        press = presser(g, w)
        whole = lambda o: json.loads(subprocess.run(["node", "-e", "console.log(JSON.stringify(require('./js/flowchart-course.js').chartOf(JSON.parse(process.argv[1]))))", json.dumps(o)], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
        want, begin = whole({"code": flow["answer"], "sub": flow.get("sub")}), flow.get("start")
        begin = {"shapes": [], "lines": []} if not begin else whole({"code": begin, "sub": flow.get("sub")} if isinstance(begin, str) else {"chart": begin})
        lines = [dict(l) for l in begin["lines"]]
        A, B_ = want["shapes"], begin["shapes"]
        same_ = lambda a, c: (a["type"], a["text"]) == (c["type"], c["text"])
        best = [[0] * (len(B_) + 1) for _ in range(len(A) + 1)]      # the longest list of symbols that are right already
        for i in range(len(A) - 1, -1, -1):
            for j in range(len(B_) - 1, -1, -1): best[i][j] = max(best[i + 1][j], best[i][j + 1], best[i + 1][j + 1] + 1 if same_(A[i], B_[j]) else 0)
        at, i, j, new, old = {}, 0, 0, [], []      # at: the symbol of the answer > its number on the board
        shape = lambda k: press(box + f'[data-shape="{k}"]')
        word = lambda t: press(g.locator(box + "[data-wordlist] button").get_by_text(t, exact=True))
        def settle():
            if len(new) == len(old) and all(a["type"] == c["type"] for a, c in zip(new, old)):      # only the words are wrong
                for a, c in zip(new, old): shape(c["id"]); word(a["text"]); at[a["id"]] = c["id"]
            else:
                for c in old:
                    shape(c["id"]); press(box + "[data-delete]")
                    after = [l for l in lines if l["from"] == c["id"]]
                    for l in lines:
                        if l["to"] == c["id"] and len(after) == 1: l["to"] = after[0]["to"]
                    lines[:] = [l for l in lines if c["id"] not in (l["from"], l["to"])]
            new.clear(); old.clear()
        while i < len(A) or j < len(B_):
            if i < len(A) and j < len(B_) and same_(A[i], B_[j]) and best[i][j] == best[i + 1][j + 1] + 1: settle(); at[A[i]["id"]] = B_[j]["id"]; i += 1; j += 1
            elif j == len(B_) or i < len(A) and best[i + 1][j] >= best[i][j + 1]: new.append(A[i]); i += 1
            else: old.append(B_[j]); j += 1
        settle()
        kind = {s["id"]: s["type"] for s in A}
        for s in A:
            if s["id"] in at: continue
            into = sorted((l for l in want["lines"] if l["to"] == s["id"] and l["from"] in at), key=lambda l: (kind[l["from"]] == "decision", -[x["id"] for x in A].index(l["from"])))
            if into:
                a = at[into[0]["from"]]; shape(a)
            press(box + f'[data-add="{s["text"].split()[0].lower() if s["type"] == "io" else s["type"]}"]')
            if s["type"] != "terminator": word(s["text"])
            k = max(g.locator(box + "[data-shape]").evaluate_all("l => l.map(e => Number(e.getAttribute('data-shape')))"))
            ok(k not in at.values(), where + f": {s['text']} is on the board")
            at[s["id"]] = k
            if into:
                out_ = [l for l in lines if l["from"] == a]
                if kind[into[0]["from"]] != "decision" and out_ and s["type"] != "terminator":
                    lines.append({"id": 0, "from": k, "to": out_[0]["to"], "label": "yes" if s["type"] == "decision" else ""}); out_[0]["to"] = k
                else: lines.append({"id": 0, "from": a, "to": k, "label": "" if kind[into[0]["from"]] != "decision" else "no" if any(l["label"] == "yes" for l in out_) else "yes"})
        for l in sorted(want["lines"], key=lambda l: l["label"] == "no"):
            a, c = at[l["from"]], at[l["to"]]
            now = next((x for x in lines if x["from"] == a and x["label"] == l["label"]), None)
            if now and now["to"] == c: continue
            if now and l["label"]:      # an arrow of a decision: tap it and delete it first
                x, y = g.evaluate("""([sel, k]) => { const w = document.querySelector(sel + `[data-line="${k}"] .lg-wire-hit`), f = document.querySelector(sel + '[data-frame]'), m = w.getPointAtLength(w.getTotalLength() * 0.2); f.scrollIntoView({ block: 'center' });
                    const p = m.matrixTransform(w.getScreenCTM()), r = f.getBoundingClientRect(); f.scrollTop += p.y - r.top - r.height / 2; f.scrollLeft += p.x - r.left - r.width / 2; const q = m.matrixTransform(w.getScreenCTM()); return [q.x, q.y]; }""", [box, now["id"]])
                g.touchscreen.tap(x, y) if w < 768 else g.mouse.click(x, y)
                press(box + "[data-delete]"); lines.remove(now); now = None
            shape(a); g.locator(box + "[data-join]").select_option(value=str(c))
            if now: now["to"] = c
            else: lines.append({"id": 0, "from": a, "to": c, "label": l["label"]})

    def parts(g, w, box, st, where, done):
        """A structure diagram or parts to sort: empty, then wrong, then right."""
        press = presser(g, w)
        say = lambda: g.inner_text(box + "[data-pc-feedback]")
        press(box + "[data-pc-action]"); ok(not done() and "Not yet" in say(), where + ": empty does not pass", say())
        if st.get("sort"):
            rows, groups = g.locator(box + ".fa-sortrow"), st["sort"]["groups"]
            for shift in (1, 0):
                for k, (_, group) in enumerate(st["sort"]["items"]): rows.nth(k).locator("input").nth((groups.index(group) + shift) % len(groups)).check()
                press(box + "[data-pc-action]"); ok(done() == (not shift), where + f": sorted, {'wrong' if shift else 'right'}", say())
            ok(g.locator(box + ".fa-sortrow.is-right").count() == len(st["sort"]["items"]), where + ": every row has its tick")
            return
        def boxes(x): return [x] + [y for kid in x.get("kids", []) for y in boxes(kid)]
        gaps, extra = [x for x in boxes(st["tree"]["root"]) if x.get("gap")], st["tree"].get("extra", [])
        def fill(k, word): press(g.locator(box + ".ft-gap").nth(k)); press(g.locator(box + ".pc-tile").get_by_text(word, exact=True))
        def order(): return g.locator(box + ".ft-gap").evaluate_all("l => l.map(e => e.textContent)")
        wants = [x["t"] for kid in st["tree"]["root"]["kids"] for x in boxes(kid) if x.get("gap")]
        if extra: fill(0, extra[0]); press(box + "[data-pc-action]"); ok(not done() and extra[0] in say(), where + ": a wrong word does not pass", say())
        for k, word in enumerate(wants): fill(k, word)
        ok(order() == wants, where + ": the words are in the boxes", order())
        press(box + "[data-pc-action]"); ok(done(), where + ": the finished diagram passes", say())
        ok(g.locator(box + ".ft-gap.ft-right").count() == len(gaps), where + ": every box has its tick")

    def stage_rows(o):
        js = "const C=require('./js/flowchart-course.js'),o=JSON.parse(process.argv[1]),r=C.stageRows(o);console.log(JSON.stringify(o.method==='binary'?r[0]:r.slice(1).map(x=>[].concat(...x))))"
        return json.loads(subprocess.run(["node", "-e", js, json.dumps(o)], cwd=ROOT, capture_output=True, text=True, check=True).stdout)

    def write_stages(g, w, box, o, where, done):
        """The stages of a search or a sort: empty, then the first number wrong, then right (taps, or typing at 1280)."""
        press, want, say = presser(g, w), stage_rows(o), lambda: g.inner_text(box + "[data-pc-feedback]")
        lines = g.locator(box + ".fs-line:has(.fs-box)")
        def put(r, i, v):
            b = lines.nth(r).locator(".fs-box").nth(i)
            if w >= 1000: b.fill(str(v)); return
            press(b); press(g.locator(box + ".fs-tiles .pc-tile").get_by_text(str(v), exact=True))
        press(box + "[data-pc-action]"); ok(not done() and lines.nth(0).evaluate("e => e.classList.contains('is-wrong')"), where + ": empty does not pass", say())
        put(0, 0, next(v for v in o["list"] if v != want[0][0]))
        press(box + "[data-pc-action]"); ok(not done(), where + ": a wrong stage does not pass", say())
        for r, row in enumerate(want):
            for i, v in enumerate(row): put(r, i, v)
        press(box + "[data-pc-action]"); ok(done() and g.locator(box + ".fs-line.is-right").count() == len(want), where + ": the right stages pass", say())

    def watch_stages(g, w, box, o, where):
        """The number cards: every button runs to the end, and every stage is written down."""
        press = presser(g, w)
        for t in range(len(o.get("tries", [1]))):
            if len(o.get("tries", [])) > 1: press(g.locator(box + ".fa-try").nth(t)); press(box + ".fa-go")      # choosing plays it: pause, then step
            nxt = g.locator(box + ".fa-step").nth(1)
            for _ in range(80):
                if not nxt.is_enabled(): break
                press(nxt)
            want = [v for row in stage_rows({**o, **(o["tries"][t] if o.get("tries") else {})})[-1:] for v in row]
            ok(not nxt.is_enabled() and re.findall(r"-?\d+", g.locator(box + ".fs-paper p").last.inner_text()) == [str(v) for v in want], where + f": try {t} ends with the right stage", g.inner_text(box + ".fs-paper"))

    def build(g, w, box, flow, where):
        """Draws the answer on the board in box (a CSS selector), from whatever is there, with the buttons that a learner uses."""
        words_ = [s["text"] for s in laid(flow["answer"])["shapes"]]
        if ADV and ((flow.get("sub") or {}).get("name") == "Swap" or len(set(words_)) < len(words_) or "Deepest ← 0" in str(flow.get("start")) or "Low ← Middle" in str(flow.get("start"))): build_ids(g, w, box, flow, where); return
        if flow.get("sub"): build_sub(g, w, box, flow, where); return
        if ADV and isinstance(flow.get("start"), str) and any("in" in c for c in flow["cases"]):      # a symbol to add and other words to change: change the words, do not delete the symbol
            first = [s["text"] for s in laid(flow["start"])["shapes"]]
            if len(first) < len(words_) and set(first) - set(words_): build_ids(g, w, box, flow, where); return
        press, want, begin = presser(g, w), laid(flow["answer"]), flow.get("start")
        begin = laid(begin) if isinstance(begin, str) else begin or {"shapes": [], "lines": []}
        prog = any("in" in c for c in flow["cases"])
        text, old = {s["id"]: s["text"] for s in want["shapes"]}, {s["id"]: s["text"] for s in begin["shapes"] if s["text"] not in flow.get("without", [])}
        joined = {(old[l["from"]], old[l["to"]]) for l in begin["lines"] if l["from"] in old and l["to"] in old}
        names = {s["id"]: f"{NAMES[s['type']]}: {s['text']}" for s in want["shapes"]}
        def part(name):
            name = name.replace('"', '\\"')
            return g.locator(box + f'[data-shape][aria-label="{name}"], {box}[data-shape][aria-label="{name}, selected"]')
        have = [re.sub(", selected$", "", x) for x in g.locator(box + "[data-shape]").evaluate_all("l => l.map(e => e.getAttribute('aria-label'))")]
        texts = [names[s["id"]] for s in want["shapes"]]
        def words(t):
            q = g.locator(box + "[data-wordlist] button").get_by_text(t, exact=True)
            press(q)
        if not prog and len(have) == len(texts) and sorted(have) == sorted(texts) and have != texts and not any(s["type"] == "decision" for s in want["shapes"]):   # the right steps in the wrong order
            ids = sorted(g.locator(box + "[data-shape]").evaluate_all("l => l.map(e => Number(e.getAttribute('data-shape')))"))   # the selected symbol is drawn last
            for i, t in zip(ids, texts):
                if t.startswith("Process"): press(box + f'[data-shape="{i}"]'); words(t.split(": ", 1)[1])
            return
        if prog and have:      # a program with bugs: change the words when only words are wrong, or else delete the symbols that are wrong or in the wrong place
            now = sorted(([s["id"], s["type"], s["text"]] for s in begin["shapes"] if s["text"] not in flow.get("without", [])), key=lambda s: next(x["y"] for x in begin["shapes"] if x["id"] == s[0]))
            good = [(s["type"], s["text"]) for s in want["shapes"]]
            if len(now) == len(good) and [s[1] for s in now] == [t for t, _ in good]:
                for (i, t, x), (_, y) in zip(now, good):
                    if x != y: press(box + f'[data-shape][aria-label^="{NAMES[t]}: "]' + f'[data-shape="{i}"]'); words(y)
                place = {i: k for k, (i, _, _) in enumerate(now)}; goal = {s["id"]: k for k, s in enumerate(want["shapes"])}      # an arrow to the wrong symbol
                there = {(place[l["from"]], l["label"]): place[l["to"]] for l in begin["lines"]}
                for l in want["lines"]:
                    a, c = goal[l["from"]], goal[l["to"]]
                    if ADV and there.get((a, l["label"])) != c:
                        press(part(names[l["from"]])); g.locator(box + "[data-join]").select_option(label=text[l["to"]])
                if [s[2] for s in now] != [y for _, y in good]: return
            else:
                best = max(([s for k, s in enumerate(now) if m >> k & 1] for m in range(1 << len(now))), key=lambda keep: (len(keep) if (it := iter(good)) and all((s[1], s[2]) in it for s in keep) else -1))
                for i, t, x in [s for s in now if s not in best]:
                    press(box + f'[data-shape="{i}"]'); press(box + "[data-delete]")
                    before, after = [a for a, c in joined if c == x], [c for a, c in joined if a == x]
                    joined = {(a, c) for a, c in joined if x not in (a, c)} | {(a, c) for a in before for c in after}
        for s in want["shapes"]:
            if part(names[s["id"]]).count(): continue
            into = [l for l in want["lines"] if l["to"] == s["id"] and part(names[l["from"]]).count()]
            into.sort(key=lambda l: next(x["type"] for x in want["shapes"] if x["id"] == l["from"]) == "decision")
            if into:
                one = text[into[0]["from"]]
                press(part(names[into[0]["from"]]))
                if not one.endswith("?") and s["type"] != "terminator":      # it goes in between
                    for two in [y for x, y in joined if x == one]: joined.remove((one, two)); joined.add((s["text"], two))
                joined.add((one, s["text"]))
            press(box + f'[data-add="{s["text"].split()[0].lower() if s["type"] == "io" else s["type"]}"]')
            if s["type"] != "terminator": words(s["text"])
            ok(part(names[s["id"]]).count() == 1, where + f": {names[s['id']]} is on the board")
        for l in want["lines"]:      # the arrows that the buttons did not add
            text = {s["id"]: s["text"] for s in want["shapes"]}
            if (text[l["from"]], text[l["to"]]) in joined: continue
            press(part(names[l["from"]]))
            g.locator(box + "[data-join]").select_option(label=text[l["to"]])

    # 1. Every lesson from start to end
    for w in (390, 768, 1280):
        g = page(w)
        press = presser(g, w)
        for les in LESSONS:
            g.goto(B + les["id"] + ".html"); g.wait_for_timeout(250)
            cont = g.locator(".pc-continue")
            for k, st in enumerate(les["steps"]):
                where = f"{w} {les['id']} {k + 1}"
                ok(g.locator(".pc-step").nth(k).evaluate("e => e.classList.contains('is-current')"), where + ": is on show")
                if st["type"] == "quiz":
                    ok(g.locator(CUR + ".fa--wait").count() == bool(st.get("watch")), where + ": the run waits for the answer")
                    right = int(g.locator(CUR + "[data-pc-quiz]").get_attribute("data-answer"))
                    for pick in ((right + 1) % len(st["options"]), right):
                        g.locator(CUR + ".quiz-option").nth(pick).click()
                        press(CUR + "[data-pc-action]")
                        ok(cont.is_enabled() == (pick == right), where + f": option {pick}")
                    g.wait_for_timeout(60)
                    ok(g.locator(CUR + ".fa--wait").count() == 0, where + ": now it can run")
                if st["type"] == "fill":
                    for word in re.findall(r"\[\[(.+?)\]\]", "".join(st["code"])):
                        g.locator(CUR + "[data-pc-tile]:not(:disabled)").get_by_text(word, exact=True).first.click()
                    press(CUR + "[data-pc-action]")
                    ok(cont.is_enabled(), where + ": the right words pass", g.inner_text(CUR + "[data-pc-feedback]"))
                if st["type"] == "trace":
                    cells = g.locator(CUR + "[data-pc-cell]")
                    press(CUR + "[data-pc-action]"); ok(not cont.is_enabled(), where + ": an empty trace table does not pass")
                    for j, v in enumerate(json.loads(g.locator(CUR + "[data-pc-trace]").get_attribute("data-answers"))): cells.nth(j).fill(v)
                    press(CUR + "[data-pc-action]"); ok(cont.is_enabled(), where + ": the right trace table passes")
                if st["type"] in ("tree", "sort"): parts(g, w, CUR, st, where, cont.is_enabled)
                if st["type"] == "stages": write_stages(g, w, CUR, st["stages"], where, cont.is_enabled)
                elif st.get("stages"): watch_stages(g, w, CUR, st["stages"], where)
                if (st.get("tree") or {}).get("why"):
                    for _ in st["tree"]["why"][1:]: press(CUR + ".fa-go")
                    ok(g.locator(CUR + ".fa-go").is_disabled() and g.locator(CUR + ".ft-leaves").first.evaluate("e => getComputedStyle(e).visibility") == "visible", where + ": every level is drawn")
                if (st.get("watch") or {}).get("trace"):      # the table fills in while it runs
                    ok(g.locator(CUR + ".fa-trace td").count() > 0 and not "".join(g.locator(CUR + ".fa-trace td").all_inner_texts()).strip(), where + ": the trace table starts empty")
                if st.get("watch"):
                    for t in range(len(st["watch"]["tries"])):
                        if len(st["watch"]["tries"]) > 1: press(g.locator(CUR + ".fa-try").nth(t)); press(CUR + ".fa-go")   # choosing plays it: pause, then step
                        nxt = g.locator(CUR + ".fa-step").nth(1)
                        for _ in range(130):
                            if not nxt.is_enabled(): break
                            press(nxt)
                        ok(("for ever" if st["watch"].get("forever") else ("divided by 0" if "Total / Count" in st["watch"].get("code", "") else "no value yet") if st["watch"].get("stuck") else "finished") in g.inner_text(CUR + ".fa-words"), where + f": try {t} runs to the end", g.inner_text(CUR + ".fa-words"))
                        if st["watch"].get("stuck") or not st["watch"].get("scene"): continue
                        end = g.inner_text(CUR + ".lbs-text strong")
                        wrong = st["type"] == "quiz" and ("wrong" in st["ask"] or "changed places" in st["ask"] or "before the bread" in st["ask"] or "on the Yes path in" in st["ask"]) or st["watch"]["tries"][t]["label"] in st["watch"].get("oops", [])
                        ok(end.startswith("Oh no") == wrong, where + ": how the picture ends", end)
                if st.get("grow"):
                    for _ in st["grow"]["why"][1:]: press(CUR + ".fa-go")
                    ok(g.locator(CUR + ".fa-hide").count() == 0, where + ": every symbol is drawn")
                if st["type"] == "code":
                    press(CUR + ".pc-submit"); ok((not cont.is_enabled() or st.get("optional")) and g.locator(CUR + ".pc-result.is-fail").count() == 1, where + ": the start fails")
                    build(g, w, CUR, st["flow"], where)
                    press(CUR + ".pc-submit"); ok(cont.is_enabled() and g.locator(CUR + ".pc-result.is-pass").count() == 1, where + ": the drawn flowchart passes", g.inner_text(CUR + ".pc-result"))
                    if SHOTS: g.locator(CUR + ".fc-main").screenshot(path=str(SHOTS / f"draw-{w}-{les['id']}-{k + 1}.png"))
                    if "in" in st["flow"]["cases"][0]:
                        want = {re.sub(r"^INPUT | ←.*", "", s["text"]) for s in laid(st["flow"]["answer"] + ("\n" + st["flow"]["sub"]["code"] if (st["flow"].get("sub") or {}).get("name") == "Swap" else ""))["shapes"] if s["type"] not in ("terminator", "decision", "subroutine") and not s["text"].startswith("OUTPUT")}
                        want = {x for x in want if "[" not in x}      # an array gets its boxes when it gets its values
                        ok(set(g.locator(CUR + ".fc-datum:not(.fc-datum--screen) > b").all_inner_texts()) == want, where + ": a box for each variable", want)
                    g.wait_for_timeout(200)      # phones: the page scrolls to Continue 120 ms after a pass, and a tap at that moment misses
                    press(CUR + "[data-end]")      # Run to end, and answer Yes to each question
                    typed = list(st["flow"]["cases"][0].get("in", []))
                    while typed:      # a program: type the values of the first test
                        g.locator(CUR + "[data-answer]").fill(str(typed.pop(0))); press(CUR + "[data-asktyped] button")
                    if "in" in st["flow"]["cases"][0]: ok(g.locator(CUR + ".fc-datum--screen > span").inner_text() .split("\n")[-1] == str(st["flow"]["cases"][0]["out"][-1]), where + ": the board shows the answer", g.inner_text(CUR + ".fc-data"))
                    for _ in range(4):
                        if g.locator(CUR + "[data-yes]").is_visible(): press(CUR + "[data-yes]")
                        if g.locator(CUR + "[data-end]").is_enabled() and not g.locator(CUR + "[data-yes]").is_visible(): press(CUR + "[data-end]")
                        if "Oh no" not in g.inner_text(CUR + ".fc-now") and "finished" in g.inner_text(CUR + ".fc-now"): break
                    if st["flow"].get("scene"): ok(not g.inner_text(CUR + ".lbs-text strong").startswith("Oh no"), where + ": the picture is happy", g.inner_text(CUR + ".lbs-text"))
                ok(g.evaluate("document.documentElement.scrollWidth") <= w, where + ": the page is not too wide")
                press(".pc-continue"); g.wait_for_timeout(30)
            ok(g.locator("[data-pc-done]").is_visible(), f"{w} {les['id']}: finished")
            if les.get("certificate"):
                name = "[data-lc-cert] [data-lc-cert-name]"
                g.locator("[data-lc-cert-input]").fill("Ana Lee"); ok(g.inner_text(name) == "Ana Lee", f"{w}: the certificate shows the name")
                g.evaluate("window.print = () => { window.printed = document.body.classList.contains('lc-print-cert') && document.querySelector('.lc-print-copy').innerText; }")
                press("[data-lc-cert-print]"); g.wait_for_timeout(60)
                ok("Ana Lee" in (g.evaluate("window.printed") or "") and g.locator(".lc-print-copy").count() == 0, f"{w}: only the certificate is printed, and the page is tidy again")
                g.locator("[data-lc-cert-input]").fill(""); ok(g.inner_text(name) == "Your name", f"{w}: an empty name")
            ok(not g.errs, f"{w} {les['id']}: no script errors", g.errs)
        if not LESSONS: continue
        g.goto(B + "index.html")
        ok("finished" in g.inner_text("[data-pc-section-progress]"), "the course page counts the finished lessons", g.inner_text("[data-pc-section-progress]"))

    # 2. The animation with movement on, saved work, Reset and the help ladder
    if not ONLY and not ADV and LESSONS:
        les = next(x for x in LESSONS if x["id"] == "do-it-again")
        k = next(i for i, s in enumerate(les["steps"]) if s.get("watch"))
        g = page(390, state={"done": {}, "reached": {les["id"]: k}, "code": {}, "last": "", "help": {}}, still=False)
        g.goto(B + les["id"] + ".html"); g.wait_for_timeout(300)
        g.locator(CUR + ".fa-try").nth(1).tap()
        g.wait_for_function("document.querySelector('.pc-step.is-current .fa-words').textContent.includes('finished')", timeout=90000)
        ok("clean" in g.inner_text(CUR + ".lbs-text strong") and "Washes: 3" in g.inner_text(CUR + ".lbs-text"), "Play goes round the loop three times", g.inner_text(CUR + ".lbs-text"))
        k = next(i for i, s in enumerate(les["steps"]) if s["type"] == "code")
        g = page(1280, state={"done": {}, "reached": {les["id"]: k}, "code": {}, "last": "", "help": {}})
        g.goto(B + les["id"] + ".html"); g.wait_for_timeout(300)
        many = lambda: g.locator(CUR + "[data-shape]").count()
        was = many()
        g.click(CUR + '[data-add="process"]'); g.wait_for_timeout(500); g.reload(); g.wait_for_timeout(300); ok(many() == was + 1, "the flowchart is saved")
        g.click(CUR + "button:has-text('Reset board')"); ok(many() == was, "Reset brings back the start")
        g.click(CUR + "button:has-text('Undo reset')"); ok(many() == was + 1, "Undo reset")
        g.click(CUR + ".pc-submit"); g.click(CUR + "button:has-text('Show the next symbol')"); g.click(CUR + "button:has-text('Show the full solution')"); g.click(CUR + "button:has-text('Put it on my board')")
        g.click(CUR + ".pc-submit"); ok(g.locator(".pc-continue").is_enabled(), "the solution from the help ladder passes")

        # Phones, programs: the variables and the screen fit too, on the board and in the animation
        for w, h in ((360, 640), (393, 715)):
            for name in ("work-it-out", "pizza-party", "theme-park-gate", "money-box"):
                les = next(x for x in LESSONS if x["id"] == name); k = max(i for i, s in enumerate(les["steps"]) if s["type"] == "code")
                g = page(w, state={"done": {}, "reached": {les["id"]: k}, "code": {}, "last": "", "help": {}}); g.set_viewport_size({"width": w, "height": h})
                g.goto(B + les["id"] + ".html"); g.wait_for_timeout(300)
                g.locator(CUR + "button:has-text('Reset board')").wait_for()
                build(g, w, CUR, les["steps"][k]["flow"], f"{w} {name}")
                fits = lambda q: g.locator(CUR + q).first.evaluate("e => { const r = e.getBoundingClientRect(); return [r.top >= 60 && r.bottom <= innerHeight, Math.round(r.top), Math.round(r.bottom)]; }")
                values = [str(v) for v in les["steps"][k]["flow"]["cases"][0]["in"]]
                for step in range(12):
                    if g.locator(CUR + "[data-answer]").is_visible(): g.locator(CUR + "[data-answer]").fill(values.pop(0)); g.locator(CUR + "[data-asktyped] button").tap(); g.wait_for_timeout(420)
                    else: g.locator(CUR + "[data-step]").tap(); g.wait_for_timeout(80)
                    for q in (".fc-frame", ".fc-data", ".fc-runbuttons", ".fc-now-part .fc-shape") + ((".fc-scene",) if les["steps"][k]["flow"].get("scene") else ()): ok(fits(q)[0], f"{w} x {h} {name}, run step {step + 1}: {q} is on the screen", fits(q))
                    if SHOTS and step == 5: g.screenshot(path=str(SHOTS / f"run-{w}-{name}.png"))
                    if "finished" in g.inner_text(CUR + ".fc-now"): break
        for w, h in ((360, 640), (393, 715)):
            for les in LESSONS:
                for k, st in enumerate(les["steps"]):
                    if st["type"] != "learn" or not (st.get("watch") or {}).get("scene") or "in" not in st["watch"]["tries"][0]: continue
                    g = page(w, state={"done": {}, "reached": {les["id"]: k}, "code": {}, "last": "", "help": {}}, still=False); g.set_viewport_size({"width": w, "height": h})
                    g.goto(B + les["id"] + ".html"); g.wait_for_timeout(300); g.locator(CUR + ".fa-go").tap(); g.wait_for_timeout(5200)
                    r = g.locator(CUR + ".fa").evaluate("e => { const r = e.getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom)]; }")
                    ok(r[0] >= 60 and r[1] <= h + 4, f"{w} x {h} {les['id']} {k + 1}: the animation fits on one screen", r)
                    if SHOTS: g.screenshot(path=str(SHOTS / f"play-{w}-{les['id']}-{k + 1}.png"))

        # Phones: while it runs, the board, the picture and the buttons are on one screen, and the step at work is in sight. A tap on a symbol brings the drawing tools back
        for w, h in ((360, 640), (393, 715)):
            les = next(x for x in LESSONS if x["id"] == "steps-in-order"); k = len(les["steps"]) - 2
            g = page(w, state={"done": {}, "reached": {les["id"]: k}, "code": {}, "last": "", "help": {}}); g.set_viewport_size({"width": w, "height": h})
            g.goto(B + les["id"] + ".html"); g.wait_for_timeout(300)
            seen = lambda q: g.locator(CUR + q).first.evaluate("e => { const r = e.getBoundingClientRect(); return r.top >= 60 && r.bottom <= innerHeight; }")
            for step in range(5):
                g.locator(CUR + "[data-step]").tap(); g.wait_for_timeout(80)
                for q in (".fc-frame", ".fc-scene", ".fc-now", ".fc-runbuttons", ".fc-now-part .fc-shape"): ok(seen(q), f"{w} x {h}, run step {step + 1}: {q} is on the screen")
            ok(not g.locator(CUR + ".fc-edit").is_visible(), f"{w}: the arrow box makes room")
            g.locator(CUR + "[data-shape]").last.tap(); ok(g.locator(CUR + ".fc-edit").is_visible() and g.locator(CUR + ".fc-picked").count() == 1, f"{w}: a tap on a symbol brings the tools back")

    # 3. The notes page and its worksheet
    for s in [] if ONLY else SECTIONS:
        notes, q = (json.loads((DIR / f"{x}-{s['number']}.json").read_text(encoding="utf-8")) for x in ("notes", "worksheet"))
        tasks = [t for c in notes["concepts"] for t in c["practice"]]
        for w in (390, 768, 1280):
            g = page(w); press = presser(g, w); L = f"notes {s['number']} at {w}: "
            g.goto(B + f"section-{s['number']}-notes.html"); g.wait_for_timeout(500)
            ok(g.locator("[data-fa-practice] .fc-board").count() == sum("flow" in t["starter"] for t in tasks), L + "every practice board is there")
            ok(g.evaluate("document.documentElement.scrollWidth") <= w, L + "not too wide")
            for i, t in enumerate(tasks):
                P = g.locator(".pc-practice").nth(i)
                P.evaluate("(e, i) => e.id = 'task-' + i", i)
                box = f"#task-{i} "
                if "flow" not in t["starter"]:      # a structure diagram or parts to sort
                    right = g.locator(box + "[data-pc-feedback].is-right")
                    if t["starter"].get("stages"): write_stages(g, w, box, t["starter"]["stages"], L + t["title"], lambda: right.count() == 1); continue
                    parts(g, w, box, t["starter"], L + t["title"], lambda: right.count() == 1)
                    continue
                press(box + ".pc-submit"); ok(g.locator(box + ".pc-result.is-fail").count() == 1, L + t["title"] + ": the start fails")
                def arrow(word):      # a tap on the line of the Yes or No arrow
                    k = next(k for k, l in enumerate(t["starter"]["flow"]["start"]["lines"]) if l["label"] == word)
                    x, y = g.evaluate("""([sel, k]) => { const w = document.querySelectorAll(sel + '[data-line] .lg-wire-hit')[k]; document.querySelector(sel + '[data-frame]').scrollIntoView({ block: 'center' });
                        const f = document.querySelector(sel + '[data-frame]'), m = w.getPointAtLength(w.getTotalLength() * 0.2); f.scrollTop = 0; const p = m.matrixTransform(w.getScreenCTM()), r = f.getBoundingClientRect(); f.scrollTop = p.y - r.top - r.height / 2;
                        const q = w.getPointAtLength(w.getTotalLength() * 0.2).matrixTransform(w.getScreenCTM()); return [q.x, q.y]; }""", [box, k])
                    g.touchscreen.tap(x, y) if w < 768 else g.mouse.click(x, y)
                if not ADV and "Swap" in t["task"]: arrow("yes"); press(box + "[data-swap]")
                elif "Delete" in t["task"] and "biscuit" in json.dumps(t):
                    arrow("no"); press(box + "[data-delete]"); press(box + '[data-shape][aria-label*="Is the plate full?"]')
                    g.locator(box + "[data-join]").select_option(label="Put a biscuit on the plate")
                elif "two steps" in t["task"]:
                    word = lambda s: press(g.locator(box + "[data-wordlist] button").get_by_text(s, exact=True))
                    press(box + '[data-shape][aria-label*=" and "]'); word("Open the book"); press(box + '[data-add="process"]'); word("Look at one page")
                else: build(g, w, box, t["starter"]["flow"], L + t["title"])
                press(box + ".pc-submit"); ok(g.locator(box + ".pc-result.is-pass").count() == 1, L + t["title"] + ": passes", g.inner_text(box + ".pc-result"))
            for i, t in enumerate(t for c in notes["concepts"] for t in c.get("trace", [])):
                T = g.locator("[data-pc-notes-trace]").nth(i)
                for j, v in enumerate(json.loads(T.locator("[data-pc-trace]").get_attribute("data-answers"))): T.locator("[data-pc-cell]").nth(j).fill(v)
                press(T.locator("[data-pc-action]")); ok("is-right" in T.locator("[data-pc-feedback]").get_attribute("class"), L + t["ask"])
            # the worksheet. A part that is not in the file is not on the page (Section 6 of Flowcharts Advanced has no flowcharts)
            many = lambda x: len(x) if x else 0
            total = many(q.get("symbols")) + 1 + many(q.get("follow", {}).get("asks")) + many(q.get("choose")) + len(q["words"]) + ("gaps" in q) + many(q.get("draw")) + many(q.get("stages")) + 1 + ("tree" in q)
            check, result = "#worksheet button:has-text('Check my answers')", "#worksheet > .lb-sheet > .pc-result"
            press(check); ok(f"0 out of {total}" in g.inner_text(result), L + "empty worksheet", g.inner_text(result))
            tick = lambda box, t: g.locator(box + " label").filter(has=g.get_by_text(t, exact=True)).first.click()
            at = 0      # the number of the part
            if q.get("symbols"):
                at += 1
                for k, x in enumerate(q["symbols"]): tick(f"#q{at}{'abc'[k]}", NAMES[x])
            at += 1
            for k, x in enumerate(q["order"]["shown"]): g.locator(f"#q{at} select").nth(k).select_option(str(q["order"]["steps"].index(x) + 1))
            for asks in (q.get("follow", {}).get("asks"), q.get("choose")):
                if not asks: continue
                at += 1
                for k, x in enumerate(asks): tick(f"#q{at}{'abc'[k]}", x[1][0])
            at += 1
            for k, x in enumerate(q["words"]): g.locator(f"#q{at}{'abcd'[k]} select").select_option(x[2][0])
            for part in ("gaps", "tree"):
                if part not in q: continue
                at += 1
                for k, x in enumerate(q[part]["right"]): g.locator(f"#q{at} select").nth(k).select_option(x)
            if q.get("draw"):
                at += 1
                for k, x in enumerate(q["draw"]): build(g, w, f"#q{at}{'ab'[k]} ", x["flow"], L + f"question {at}{'ab'[k]}")
            if q.get("stages"):
                at += 1
                for k, x in enumerate(q["stages"]):
                    boxes = g.locator(f"#q{at}{'abc'[k]} .fs-box"); want = [v for row in stage_rows(x["stages"]) for v in row]
                    boxes.nth(0).fill("99"); press(check); ok("is-wrong" in g.locator(f"#q{at}{'abc'[k]}").get_attribute("class") and "Not quite" in g.inner_text(f"#q{at}{'abc'[k]} .lb-q-note"), L + "a wrong stage")
                    for i, v in enumerate(want):
                        if w >= 1000: boxes.nth(i).fill(str(v))
                        else: press(boxes.nth(i)); press(g.locator(f"#q{at}{'abc'[k]} .fs-tiles .pc-tile").get_by_text(str(v), exact=True))
            tick(f"#q{at + 1}", q["mistake"]["options"][0])
            press(check); ok(f"{total} out of {total}" in g.inner_text(result), L + "all right", g.inner_text(result) + str(g.locator("#worksheet .lb-q.is-wrong").evaluate_all("l=>l.map(x=>x.id+x.innerText.slice(-80))")))
            if SHOTS: g.locator("#worksheet").screenshot(path=str(SHOTS / f"worksheet-{w}.png"))
            g.reload(); g.wait_for_timeout(500); press(check); ok(f"{total} out of {total}" in g.inner_text(result), L + "the answers are saved", g.inner_text(result))
            press("#worksheet button:has-text('Start again')"); press(check); ok(f"0 out of {total}" in g.inner_text(result), L + "start again")
            press("#worksheet button:has-text('Show the answers')"); press(check); ok(f"{total} out of {total}" in g.inner_text(result), L + "the shown answers are right")
            for a in g.locator(".xl-files a[href$='.pdf']").evaluate_all("l => l.map(a => a.getAttribute('href'))"): ok((ROOT / "build" / a.replace("../", "")).exists(), L + a)
            ok(not g.errs, L + "no script errors", g.errs)

    # 3b. The start page of Flowcharts Advanced: "Check what you know"
    for w in (390, 768, 1280) if ADV and not ONLY else ():
        g = page(w); press = presser(g, w)
        g.goto(B + "index.html"); g.wait_for_timeout(300)
        quiz = g.locator("[data-xl-selfcheck]")
        ok(quiz.count() == 1 and not quiz.evaluate("e => e.open"), f"{w}: the quiz is closed at first")
        g.locator("[data-xl-selfcheck] summary").click()
        qs = course["selfcheck"]["questions"]
        ok(g.locator(".xl-sc-q .fa-chart").count() == sum("chart" in x for x in qs) and g.locator(".xl-sc-q .fa-chart").first.is_visible(), f"{w}: the flowcharts of the quiz are drawn")
        ok(g.evaluate("document.documentElement.scrollWidth") <= w, f"{w}: the open quiz is not too wide")
        for miss in (1, 0):
            for k, x in enumerate(qs): g.locator(".xl-sc-q").nth(k).locator("label").filter(has=g.get_by_text(x["options"][miss if k == 2 else 0], exact=True)).click()
            press("[data-xl-sc-check]"); g.wait_for_timeout(100)
            ok(f"{len(qs) - miss} out of {len(qs)}" in g.inner_text(".xl-sc-result") or f"{len(qs) - miss} of {len(qs)}" in g.inner_text(".xl-sc-result"), f"{w}: the score with {miss} mistake", g.inner_text(".xl-sc-result"))
            if miss: ok(g.locator('.xl-sc-q.is-wrong a[href="../flowchart-course/variables.html"]').count() == 1, f"{w}: a wrong answer links to its lesson"); press("[data-xl-sc-check]"); g.wait_for_timeout(100)
        if SHOTS: g.locator("[data-xl-selfcheck]").screenshot(path=str(SHOTS / f"quiz-{w}.png"))
        for x in {x["href"] for x in qs}: ok((ROOT / "build" / x.replace("../", "")).exists(), "the lesson exists: " + x)
        ok(not g.errs, f"{w}: no script errors on the start page", g.errs)

    # 4. Every screen at four widths, light and dark
    for w in (320, 390, 768, 1280):
        for theme in ("light", "dark"):
            g = page(w, theme)
            for les in LESSONS:
                g.goto(B + les["id"] + ".html"); g.wait_for_timeout(250)
                for k in range(len(les["steps"])):
                    g.evaluate("k => document.querySelectorAll('.pc-step').forEach((s, i) => s.classList.toggle('is-current', i === k))", k)
                    ok(g.evaluate("document.documentElement.scrollWidth") <= w, f"{w} {theme} {les['id']} {k + 1}: not too wide", g.evaluate("document.documentElement.scrollWidth"))
                    if SHOTS and theme == "dark" and w in (390, 1280): g.locator(".pc-step").nth(k).screenshot(path=str(SHOTS / f"{theme}-{w}-{les['id']}-{k + 1:02}.png"))
            if not ONLY:
                g.goto(B + "index.html"); ok(g.evaluate("document.documentElement.scrollWidth") <= w, f"{w} course page: not too wide")
                if SHOTS: g.screenshot(path=str(SHOTS / f"course-{theme}-{w}.png"), full_page=True)
                for s in SECTIONS:
                    g.goto(B + f"section-{s['number']}-notes.html"); g.wait_for_timeout(400); ok(g.evaluate("document.documentElement.scrollWidth") <= w, f"{w} notes {s['number']}: not too wide")
                    if SHOTS: g.screenshot(path=str(SHOTS / f"notes{s['number']}-{theme}-{w}.png"), full_page=True)
            ok(not g.errs, f"{w} {theme}: no script errors", g.errs)
print(n, "checks,", bad, "failed")
sys.exit(1 if bad else 0)
