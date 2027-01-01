"""Plays Archery Quiz in Chromium: 1 player, 4 players on one screen, and 2, 3 and 4 devices. Build the site, start it with `wrangler dev`
(take the "ai" binding out of a copy of wrangler.jsonc), then run:
python3 scripts/test_archery_browser.py http://localhost:8799 [folder for screenshots]
The mouse, finger and button are real. Only the moment of letting go is timed inside the page, so that every zone can be hit on purpose."""
import os, re, sys, tempfile
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8799"
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ""
URL = BASE + "/tools/archery-quiz.html"
bad = []

def ok(yes, what):
    print(("ok    " if yes else "FAIL  ") + what, flush=True)
    if not yes: bad.append(what)

# window.T: what was drawn. mark: where the last arrow went in, ring: the ring that was lit. banners: every result shown, with its mark and ring. T.fire(power) presses Shoot when the meter is there.
SPY = """(() => { const T = window.T = { mark: null, ring: -1, banners: [] };
const read = (n, left) => { if (!T.mark && left && n.isConnected) return setTimeout(read, 50, n, left - 1); T.banners.push({ text: n.innerText.replace(/\\n/g, ' ') || n.textContent, mark: T.mark, ring: T.ring }); T.mark = null; T.ring = -1; };   // a slow screen may not have drawn the landing yet
  new MutationObserver((list) => list.forEach((m) => m.addedNodes.forEach((n) => { if (n.classList && n.classList.contains('pk-banner')) setTimeout(read, 400, n, 30); }))).observe(document, { childList: true, subtree: true });
  let make; Object.defineProperty(window, 'ArcheryArt', { get: () => make, set: (f) => { make = (E) => { const A = f(E), mark = A.mark, target = A.target; T.art = A; const cross = A.cross; A.cross = (aim, locked) => { T.aim = { x: aim.x, y: aim.y, locked }; return cross(aim, locked); };
    A.mark = (at, t) => { T.mark = { x: at.x, y: at.y, z: at.z }; return mark(at, t); }; A.target = (lit) => { T.ring = lit; return target(lit); }; return A; }; } });
  T.fire = (power) => { const s = ArcheryEngine.SETTINGS.meter.seconds, b = document.querySelector('[data-act]'), wait = Math.acos(1 - power / 50) / (2 * Math.PI) * s * 1000;
    b.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true, button: 0 })); const t0 = performance.now();
    const spin = () => { const left = wait - (performance.now() - t0); if (left > 12) return setTimeout(spin, left - 10); while (performance.now() - t0 < wait); b.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true, button: 0 })); }; spin(); }; })()"""

def bank(n):
    path = os.path.join(tempfile.gettempdir(), f"archery-{n}.txt")
    with open(path, "w") as f:
        for i in range(n): f.write(f"What is code number {i}?\nA) wrong a{i}\nB) right {i}\nC) wrong c{i}\nD) wrong d{i}\nAnswer: B\n\n")
    return path

def setup(page, n, players="1", each="5"):
    page.goto(URL); page.click(f"[data-mode='{'1' if players == '1' else 'remote' if 'remote' in players else 'local'}']")
    page.select_option("[data-players-count]", players); page.select_option("[data-each-player]", each)
    page.set_input_files("input[data-csv-file]", bank(n)); page.wait_for_function(f"BQ.builder.filled().length === {n}"); page.wait_for_timeout(600)

def shot(page, name):
    if SHOTS: page.screenshot(path=f"{SHOTS}/{name}.png")

def pick(page, right):
    page.wait_for_selector("[data-pick]:not([disabled])")
    page.evaluate("(r) => [...document.querySelectorAll('[data-pick]')].find((b) => /right/.test(b.textContent) === r).click()", right)
    if not right: page.click("[data-next]")

def wind(page): return int(page.get_attribute("[data-wind]", "data-value"))
def aim(page, x, y, touch=False):
    """Moves the crosshair to a place on the target, in metres from the middle, allowing for the wind."""
    page.wait_for_selector("[data-act]:not([disabled]):not([hidden])"); x -= wind(page) * 0.05; page.evaluate("ArcheryEngine.SETTINGS.sway.size = 0")   # a steady hand, so that every zone can be hit on purpose
    b = page.locator("[data-pitch]").bounding_box(); k = 1 / page.evaluate("T.art.metres(1)"); p = page.evaluate("T.art.point(0, 0)"); at = lambda u, v: (b["x"] + (u - p["x"]) * k, b["y"] + (p["y"] - v) * k)
    if not touch: page.mouse.move(*at(x, y)); page.wait_for_timeout(1500); return
    c = page.context.new_cdp_session(page); start, end = at(-0.7, -0.55), at(x, y); go = (b["x"] + b["width"] / 2 - (end[0] - start[0]) / 2, b["y"] + b["height"] * 0.8)   # the finger starts well away from the crosshair
    c.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": go[0], "y": go[1]}]})
    for i in range(1, 9): c.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": go[0] + (end[0] - start[0]) * i / 8, "y": go[1] + (end[1] - start[1]) * i / 8}]})
    c.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []}); page.wait_for_timeout(1500)
def banner(page):
    """The next result on this screen that has not been read yet."""
    page.wait_for_function("T.banners.length > (T.read || 0)"); page.T = page.evaluate("T.banners[T.read = (T.read || 0) + 1, T.read - 1]"); return page.T["text"]
def gone(page): page.wait_for_selector(".pk-banner", state="detached")
def total(page, name): return int(re.search(r"\d+", page.inner_text(f".ar-side > li:has(> b:has-text('{name}')) .pk-goals")).group())
def rows(page): return page.eval_on_selector_all(".ar-end tbody tr", "(r) => r.map((x) => [...x.children].map((c) => c.textContent.trim()))")
def points(text): return int(re.search(r"[+ ](\d+)", text).group(1))
far = lambda m: (m["x"] ** 2 + m["y"] ** 2) ** 0.5

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get("CHROME") or None); errors = []
    def new(w=1280, h=800, **k):
        c = b.new_context(viewport={"width": w, "height": h}, **k); c.add_init_script(SPY); p = c.new_page(); p.set_default_timeout(45000); p.on("pageerror", lambda e: errors.append(str(e))); return p
    phone = dict(has_touch=True, is_mobile=True, device_scale_factor=2)

    print("Setup"); p = new(); setup(p, 19, "4"); ok("Four players need 20" in p.inner_text("[data-need]"), p.inner_text("[data-need]")); p.click("[data-start-game]"); ok(not p.query_selector(".sl-game"), "the game does not start with too few questions")
    p.select_option("[data-players-count]", "remote-3"); p.wait_for_timeout(500); ok("enough" in p.inner_text("[data-need]") and p.get_attribute("[data-mode='remote']", "aria-pressed") == "true", "3 devices: 19 are enough")
    ok(p.eval_on_selector_all("[data-each-player] option", "(o) => o.map((x) => x.value).join()") == "5,10,15", "5, 10 or 15 questions each")

    print("1 player, every zone"); p = new(); setup(p, 10, "1", "10"); p.click("[data-start-game]"); p.fill("#sl-name", "Ana"); p.click(".sl-choose .bq-btn--go"); sum_ = 0
    plan = [("BULLSEYE! +40", 40, 0, 0, 60), ("+20 2nd inner ring", 20, 0.14, 0, 60), ("+10 1st inner ring", 10, -0.3, 0, 60), ("+5 Outer ring", 5, 0, 0.5, 60), ("ide", 0, 0.85, 0, 60), ("Too little power", 0, 0, 0, 12), ("Too much power", 0, 0, 0.3, 97), ("late", 0, 0, 0, 0)]
    for i, (say, want, x, y, power) in enumerate(plan):
        pick(p, True); p.wait_for_selector(".ar-wind.is-big"); ok(p.is_disabled("[data-act]"), "the wind is shown before the player can aim") if i == 0 else None
        if say == "late": text = banner(p); ok("Time ran out" in text and points(text) == 0, f"no shot for 25 seconds: {text}"); gone(p); continue
        if i == 0:
            p.wait_for_selector("[data-act]:not([disabled])"); b0 = p.locator("[data-pitch]").bounding_box(); p.mouse.move(b0["x"] + b0["width"] / 2, b0["y"] + b0["height"] * 0.42); p.wait_for_timeout(900); seen = [p.evaluate("[T.aim.x, T.aim.y]") for _ in range(12) if not p.wait_for_timeout(150)]
            wide = max(max(q[j] for q in seen) - min(q[j] for q in seen) for j in (0, 1)); ok(wide > 0.12 and len({str(q) for q in seen}) == 12, f"the crosshair keeps swaying while the mouse is still: {wide:.2f} m"); shot(p, "aim")
        aim(p, x, y)
        p.evaluate("(x) => T.fire(x)", power); text = banner(p); m = p.T["mark"]; sum_ += want; shot(p, f"zone-{i}-{want}")
        ok(say in text and points(text) == want and f"total: {sum_}" in text, f"{text} | arrow drawn {far(m):.2f} m from the middle")
        if want: ok({40: 0, 20: 1, 10: 2, 5: 3}[want] == p.T["ring"] and [(0, .08), (.08, .2), (.2, .4), (.4, .6)][p.T["ring"]][0] <= far(m) <= [.08, .2, .4, .6][p.T["ring"]], "the arrow is drawn in the ring that scored, and that ring is lit")
        gone(p)
    for i in range(2):
        pick(p, False); text = banner(p); shot(p, f"wrong-{i}"); ok("Wrong answer" in text and points(text) == 0 and p.T["ring"] == -1, f"wrong answer, no control: {text}"); ok(p.is_hidden("[data-act]") and not p.query_selector(".is-live"), "no aiming after a wrong answer"); gone(p)
    p.wait_for_selector(".ar-end"); text = p.inner_text(".ar-end").replace("\n", " "); ok(all(s in text for s in (f"You scored {sum_} points", "8 of 10", "40 (bullseye)", "Play again", "Back to games")), text); shot(p, "end-1")
    p.click("[data-again]"); p.wait_for_selector("[data-pick]"); ok("1 of 10" in p.inner_text(".pk-count").replace("\n", " ") and total(p, "Ana") == 0, "Play again starts from 0")

    print("4 players, one phone"); p = new(390, 780, **phone); setup(p, 20, "4"); p.tap("[data-start-game]"); names = ["Ana", "Ben", "Cat", "Dee"]
    for n in names: p.fill("#sl-name", n); p.tap(".sl-choose .bq-btn--go")
    order, mine = [], dict.fromkeys(names, 0); winds = []
    for i in range(20):
        p.wait_for_selector(".ar-turn"); head = p.inner_text(".ar-turn h2"); who = head.replace("'s turn", ""); order.append(who); on = p.inner_text(".ar-side > .is-turn > b").split("\n")[0]
        if i < 4: ok(f"Pass to {who}" in p.inner_text(".ar-turn") and on == who, f"{head}, pass to {who}, highlighted on the scoreboard")
        p.tap("[data-question]"); ok(p.is_visible(".ar-side"), "the scoreboard stays on screen during a question") if i == 0 else None
        right = not (who == "Dee" or i > 15); pick(p, right)
        if right:
            want, x = {"Ana": (40, 0), "Ben": (20, 0.14), "Cat": (10, 0.3)}[who]; aim(p, x, 0, touch=True); winds.append(wind(p)); shot(p, "phone-aim") if i < 2 else None; p.evaluate("T.fire(60)"); text = banner(p); mine[who] += points(text); ok(points(text) == want, f"{who}, aimed by finger: {text}")
        else: banner(p)
        ok(total(p, who) == mine[who], f"scoreboard: {who} {mine[who]}") if i in (0, 5, 19) else None; gone(p)
    p.wait_for_selector(".ar-end"); r = rows(p); shot(p, "end-4"); ok(all(order[i] == order[i - 4] for i in range(4, 20)) and len(set(order[:4])) == 4, "turns go round")
    ok([x[1] for x in r] == names and [int(x[2]) for x in r] == [mine[n] for n in names] and "Ana wins" in p.inner_text("#sl-end"), f"leaderboard: {p.inner_text('#sl-end')} {r}"); ok(all(abs(winds[i]) != abs(winds[i - 1]) for i in range(1, len(winds))), f"a new wind for each shot: {winds}")
    p.tap("[data-home]"); p.wait_for_url("**/tools/#classroom-and-revision-tools"); ok(True, "Back to games goes to the games list")

    print("A tie"); p = new(); setup(p, 10, "2"); p.click("[data-start-game]")
    for n in names[:2]: p.fill("#sl-name", n); p.click(".sl-choose .bq-btn--go")
    for i in range(10): p.click("[data-question]"); pick(p, False); banner(p); gone(p)
    p.wait_for_selector(".ar-end"); ok("It is a tie!" == p.inner_text("#sl-end") and "Ana and Ben share first place" in p.inner_text(".ar-end") and [x[0] for x in rows(p)] == ["1st", "1st"], f"equal scores: {p.inner_text('#sl-end')} {rows(p)}"); shot(p, "end-tie")

    def devices(count, n):
        host = new(); setup(host, n, f"remote-{count}"); host.click("[data-start-game]"); code = re.sub(r"\D", "", host.inner_text(".bq-code")); ok("/archery" in host.inner_text(".sl-join"), "the code screen gives the short address"); all_ = [host]
        for i in range(1, count):
            q = new(390, 780, **phone) if i % 2 else new(900, 700); all_.append(q)
            if i == 1: q.goto(BASE + "/archery"); q.fill("#sl-code", code); q.click("[data-join] button")
            else: q.goto(URL + "?code=" + code)
            q.wait_for_selector(".sl-choose")
        for q, name in zip(all_, names): q.fill("#sl-name", name); q.click(".sl-choose .bq-btn--go")
        return all_, code
    def turn(all_):
        for q in all_: q.wait_for_selector(".ar-turn")
        who = all_[0].inner_text(".ar-turn h2").replace("'s turn", ""); me = next(q for q in all_ if q.query_selector("[data-question]")); return who, me, [q for q in all_ if q is not me]

    print("2 devices, a whole game"); pair, code = devices(2, 10); x = new(); x.goto(URL + "?code=" + code); x.wait_for_selector("text=All the players have already joined"); ok(True, "a third device cannot join a game for 2")
    x.goto(BASE + "/tools/penalty-shootout.html?code=" + code); x.wait_for_selector("text=No game found"); ok(True, "the code does not work in Penalty Shootout"); pair[0].click("[data-begin]:not([disabled])")
    for i in range(10):
        who, me, others = turn(pair); o = others[0]
        ok(f"Waiting for {who}" in o.inner_text(".ar-turn") and len([q for q in pair if q.query_selector("[data-question]")]) == 1, f"{who}'s turn: the other device says Waiting for {who}") if i < 2 else None
        me.click("[data-question]"); o.wait_for_selector("[data-pick]"); ok(o.locator("[data-pick]:not([disabled])").count() == 0, "only the active player can answer") if i < 2 else None
        if i == 3: me.wait_for_selector("[data-pick]"); me.reload()
        right = i % 5 != 4; pick(me, right)
        if right:
            me.wait_for_selector("[data-act]:not([disabled]):not([hidden])"); ok(o.is_hidden("[data-act]") and f"Waiting for {who} to shoot" in o.inner_text("[data-note]"), "only the active player can shoot") if i < 2 else None
            if i == 1: shot(o, "watching")
            w = [wind(me), wind(o)]; aim(me, [0, 0.14, -0.3, 0.5][i % 4], 0, touch=me is pair[1]); me.evaluate("(p) => T.fire(p)", 60 if i != 6 else 20)
        else: w = [0, 0]
        s, t = banner(me), banner(o); same = me.T["mark"] and o.T["mark"] and all(abs(me.T["mark"][k] - o.T["mark"][k]) < 1e-9 for k in "xyz")
        ok(s == t and w[0] == w[1] and (same or me.T["mark"] == o.T["mark"]) and me.inner_text(".ar-side") .replace("Your turn", "Playing now") == o.inner_text(".ar-side").replace("Your turn", "Playing now"), f"same wind {w}, landing point and score: {s}"); gone(me); gone(o)
    for q in pair: q.wait_for_selector(".ar-end")
    ok(rows(pair[0]) == rows(pair[1]) and pair[0].inner_text("#sl-end") == pair[1].inner_text("#sl-end"), f"both leaderboards agree: {pair[0].inner_text('#sl-end')} {rows(pair[0])}"); shot(pair[1], "end-devices")
    for q in pair: q.click("[data-again]")
    who, me, others = turn(pair); ok("1 of 5" in me.inner_text(".pk-count"), "Play again on two devices"); me.click("[data-question]"); pick(me, True); me.wait_for_selector(".is-live"); me.close()
    o = others[0]; o.wait_for_selector("text=has lost connection"); o.set_default_timeout(60000); text = banner(o); ok("Time ran out" in text, f"a player who disappears in the middle of a shot does not stop the game: {text}")

    print("4 devices, and one leaves"); four, code = devices(4, 20); ok("All 4 players are here" in four[0].inner_text(".sl-join"), "4 devices joined"); four[0].click("[data-begin]:not([disabled])")
    for i in range(2):
        who, me, others = turn(four); me.click("[data-question]"); pick(me, True); aim(me, 0, 0, touch=me in (four[1], four[3])); me.evaluate("T.fire(60)"); texts = [banner(q) for q in four]; ok(len(set(texts)) == 1 and len({str(q.T['mark']) for q in four}) == 1, f"all 4 devices agree: {texts[0]} {[q.T['mark'] for q in four]}"); [gone(q) for q in four]
    who, me, others = turn(four); me.close(); rest = others; q = rest[0]; q.wait_for_selector(".sl-without", timeout=30000); q.click(".sl-without"); q.wait_for_function("document.querySelectorAll('.ar-side > li').length === 3"); who2, me, others = turn(rest); [q.evaluate("T.read = T.banners.length") for q in rest]
    ok(who2 != who and len(rows(q)) == 0, f"{who} lost connection, the others carried on, and it is {who2}'s turn"); me.click("[data-question]"); pick(me, False); ok(len({banner(z) for z in rest}) == 1, "the wrong-answer arrow is the same on every device")
    ok(not errors, "no script errors " + str(errors[:3])); b.close()
print(f"{len(bad)} problems: {bad}" if bad else "All browser tests passed."); sys.exit(bool(bad))
