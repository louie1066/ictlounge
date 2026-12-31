"""Plays Penalty Shootout in Chromium, on one screen and on two devices. Build the site, start it with `wrangler dev`, then run:
python3 scripts/test_penalty_browser.py http://localhost:8799 [folder for screenshots]
The keyboard is pressed at the right moment by watching the crosshair and the meter, so every outcome can be made to happen."""
import os, sys, tempfile
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8799"
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ""
URL = BASE + "/tools/penalty-shootout.html"
bad = []

def ok(yes, what):
    print(("ok    " if yes else "FAIL  ") + what)
    if not yes: bad.append(what)

# window.T: what the test wants (aim, power, dive) and what happened. The real key handler takes the shot.
SPY = """() => { const E = PenaltyEngine, T = window.T = { aim: null, power: null, dive: null, shots: [], whistles: 0, sounds: [], state: [], locked: 0 };
  const aim = E.aimAt, power = E.powerAt, judge = E.judge, play = BQ.sound.play, box = () => document.querySelector('.sl-game');
  const space = () => box().dispatchEvent(new KeyboardEvent('keydown', { key: ' ', bubbles: true, cancelable: true }));
  // On one screen the crosshair starts so that it is on the target 0.6 seconds after the whistle.
  const answer = E.answer, C = E.SETTINGS.crosshair, turn = (v) => Math.asin(Math.max(-1, Math.min(1, v))) / (2 * Math.PI);
  E.answer = (G, ...a) => { const r = answer(G, ...a); if (G.shot && T.aim) G.shot.start = [turn(T.aim[0] / C.width) - 0.6 / C.across, turn((T.aim[1] - (C.low + C.high) / 2) / ((C.high - C.low) / 2)) - 0.6 / C.up];
    const d = G.shot && T.aim && G.shot.dive; if (d && d.side * T.aim[0] > 0) { d.side *= -1; d.hands.x *= -1; d.feet.x *= -1; }   // and the keeper goes the other way
    return r; };
  let armed = false;
  E.aimAt = (s, t) => { const a = aim(s, t); if (T.aim && T.locked === 0 && t > 0.05 && t < 4.4 && !armed && Math.abs(a.x - T.aim[0]) < T.aim[2] && Math.abs(a.y - T.aim[1]) < T.aim[3]) { armed = true; T.locked = 1; queueMicrotask(() => { armed = false; if (T.power) space(); }); } return a; };
  E.powerAt = (t) => { const p = power(t); if (T.power && T.locked === 1 && !armed && t > 0.2 && p >= T.power[0] && p <= T.power[1]) { armed = true; T.locked = 2; queueMicrotask(() => { armed = false; space(); }); } return p; };
  BQ.sound.play = (n, x) => { T.sounds.push(n); if (n === 'whistle') { T.whistles++; T.locked = 0; T.state.push(window.AC ? window.AC.state : 'none'); } return play.call(BQ.sound, n, x); }; }"""
AUDIO = "(() => { const A = window.AudioContext; window.AudioContext = class extends A { constructor(...a) { super(...a); window.AC = this; } }; })()"

def bank(n):
    path = os.path.join(tempfile.gettempdir(), f"penalty-{n}.txt")
    with open(path, "w") as f:
        for i in range(n): f.write(f"What is code number {i}?\nA) wrong a{i}\nB) right {i}\nC) wrong c{i}\nD) wrong d{i}\nAnswer: B\n\n")
    return path

def setup(page, n, mode="1", each="10"):
    page.goto(URL); page.evaluate(SPY); page.click(f"[data-mode='{mode}']")
    if n: page.set_input_files("input[data-csv-file]", bank(n)); page.wait_for_function(f"BQ.builder.filled().length === {n}")
    page.select_option("[data-each-player]", each); page.wait_for_timeout(600)

def shot(page, name):
    if SHOTS: page.screenshot(path=f"{SHOTS}/{name}.png")

def pick(page, right):
    page.wait_for_selector("[data-pick]:not([disabled])", timeout=20000)
    page.evaluate("(r) => [...document.querySelectorAll('[data-pick]')].find((b) => /right/.test(b.textContent) === r).click()", right)
    if not right: page.wait_for_selector("[data-next]"); page.click("[data-next]")

def want(page, aim, power): page.evaluate("([a, p]) => { T.aim = a; T.power = p; }", [aim, power])
def banner(page):
    page.wait_for_selector(".pk-banner", timeout=20000); text = page.inner_text(".pk-banner"); page.wait_for_selector(".pk-banner", state="detached", timeout=9000); return text.replace("\n", " ")
def rows(page): return page.eval_on_selector_all(".sl-end tbody tr", "(r) => r.map((x) => [...x.children].map((c) => c.textContent.trim()))")

GOAL, WIDE, HIGH, KEEPER = [-3.2, 1.9, 0.35, 0.45], [4.4, 1.2, 0.25, 0.9], [2, 2.9, 1, 0.2], [0, 1.1, 0.3, 0.6]
FIRM, HARD, SOFT = [50, 72], [94, 100], [3, 20]

with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--autoplay-policy=user-gesture-required"], executable_path=os.environ.get("CHROME") or None)
    errors = []
    def new(w=1280, h=800, **k):
        c = b.new_context(viewport={"width": w, "height": h}, **k); c.add_init_script(AUDIO); p = c.new_page(); p.set_default_timeout(20000); p.on("pageerror", lambda e: errors.append(str(e))); return p

    print("Setup"); p = new(); setup(p, 9)
    ok("Add 1 more" in p.inner_text("[data-need]"), "9 questions: " + p.inner_text("[data-need]"))
    p.click("[data-start-game]"); ok(not p.query_selector(".sl-game") and "need 10" in p.inner_text("[data-play-note]"), "the game does not start with too few")
    p.select_option("[data-each-player]", "5"); p.wait_for_timeout(500); ok("enough" in p.inner_text("[data-need]"), "5 each: 9 are enough for 1 player")
    p.select_option("[data-players-count]", "2"); p.wait_for_timeout(500); ok("need 10" in p.inner_text("[data-need]"), "2 players, 5 each: " + p.inner_text("[data-need]"))
    shot(p, "setup-few")

    print("1 player, every outcome"); p = new(); setup(p, 12); p.click("[data-start-game]"); p.click(".sl-choose .bq-btn--go")
    plan = [("GOAL", GOAL, FIRM), ("MISSED! Wide", WIDE, FIRM), ("MISSED! Over the bar", HIGH, FIRM), ("MISSED! Too much power", [-2, 1.6, 0.7, 0.5], HARD), ("SAVED! Straight", KEEPER, FIRM), ("Time ran out", None, None), (None, [2.2, 0.8, 0.8, 0.5], SOFT)]
    for i, (say, aim, power) in enumerate(plan):
        want(p, aim, power)
        pick(p, True); p.wait_for_function(f"T.whistles === {i + 1}"); p.wait_for_timeout(250); shot(p, f"aim-{i}")
        if aim: p.wait_for_function("T.locked === 2", timeout=9000)
        p.wait_for_timeout(1230 if power != SOFT else 1700); shot(p, f"shot-{i}"); text = banner(p)
        ok(say is None or say in text, f"{say or 'slow shot'}: {text}")
    ok(p.evaluate("T.state.every((s) => s === 'running')") and p.evaluate("T.whistles") == 7, "the whistle played for all 7 shots, sound allowed by the browser")
    fluffs = set()
    for i in range(3):
        pick(p, False); p.wait_for_selector(".pk-banner.is-fluffed"); p.wait_for_timeout(500); shot(p, f"fluff-{i}"); fluffs.add(p.inner_text(".pk-banner")); ok(not p.query_selector(".sl-end"), "the fluffed shot is shown before anything else")
        p.wait_for_selector(".pk-banner", state="detached")
    ok(len(fluffs) == 3 and p.evaluate("T.sounds.filter((s) => s === 'fluff').length") == 3 and p.evaluate("T.whistles") == 7, f"three wrong answers, three different fluffed shots, no whistle: {fluffs}")
    p.wait_for_selector(".sl-end"); r = rows(p); ok(r[0][2] == "7" and r[0][3] == "7 of 10", f"end card {r}"); shot(p, "end-1")
    p.click("[data-again]"); pick(p, False); ok(p.inner_text(".pk-count").replace("\n", " ").endswith("of 10"), "Play again keeps the settings")

    print("Keys, taps and the mute button"); p = new(390, 780, has_touch=True, is_mobile=True, device_scale_factor=2); setup(p, 5, each="5"); shot(p, "setup-phone"); p.tap("[data-start-game]"); p.tap(".sl-choose .bq-btn--go")
    p.wait_for_selector("[data-pick]"); shot(p, "question-phone"); p.tap("[data-pick]:has-text('right')"); p.wait_for_function("document.querySelector('.pk-pitch.is-live')"); p.tap("[data-pitch]"); p.wait_for_timeout(100)
    ok("whistle" in p.inner_text("[data-note]"), "a tap before the whistle does nothing"); p.wait_for_function("T.whistles === 1"); p.wait_for_timeout(500); p.tap("[data-pitch]"); p.wait_for_timeout(100); ok("Aim locked" in p.inner_text("[data-note]"), "first tap locks the aim"); shot(p, "aim-phone")
    p.wait_for_timeout(300); p.tap("[data-pitch]"); p.wait_for_timeout(1150); shot(p, "shot-phone"); banner(p); ok(p.evaluate("T.state[0]") == "running", "the whistle sounds after a tap on a phone")
    p.tap("[data-sound]"); ok(p.evaluate("BQ.sound.muted"), "mute button"); 
    for i in range(4): pick(p, False)
    p.wait_for_selector(".sl-end"); p.wait_for_timeout(900); shot(p, "end-phone"); p.tap("[data-change]"); ok(p.query_selector(".sl-game") is None and p.input_value("[data-each-player]") == "5", "New game goes back to the setup page")

    print("0 right answers"); p = new(); setup(p, 10, "local", "5"); p.click("[data-start-game]"); p.click(".sl-choose .bq-btn--go"); p.click(".sl-choose .bq-btn--go")
    for i in range(10): p.click("[data-question]"); pick(p, False)
    p.wait_for_selector(".sl-end"); ok("draw" in p.inner_text("#sl-end") and all(r[1:] == ["0", "0", "0 of 5"] for r in rows(p)) and p.evaluate("T.whistles") == 0, f"no shots, and a draw: {rows(p)}"); shot(p, "end-draw")

    print("2 players, one device"); p = new(844, 390); setup(p, 10, "local", "5"); p.click("[data-start-game]"); p.fill("#sl-name", "Ana"); p.click(".sl-choose .bq-btn--go"); p.fill("#sl-name", "Ben"); p.click(".sl-choose .bq-btn--go"); want(p, WIDE, FIRM); order = []
    for i in range(10):
        p.wait_for_selector("[data-question]"); who = p.inner_text("[data-question]").split(":")[0]; order.append(who)
        if i == 0: shot(p, "ready-landscape")
        p.click("[data-question]"); right = i < 2 or who == "Ana"
        if right: want(p, GOAL if who == "Ana" else WIDE, FIRM)
        pick(p, right)
        if right:
            if i == 0: p.wait_for_function("T.whistles === 1"); p.wait_for_timeout(300); shot(p, "aim-landscape")
            banner(p)
    p.wait_for_selector(".sl-end"); r = {x[0]: x[1:] for x in rows(p)}; ok(all(order[i] != order[i + 1] for i in range(9)), "turns alternate"); ok("Ana wins" in p.inner_text("#sl-end") or r["Ana"][0] == "0", f"winner: {p.inner_text('#sl-end')} {r}"); shot(p, "end-2")

    print("2 players, two devices"); a, c = new(), new(390, 780, has_touch=True, is_mobile=True); setup(a, 10, "remote", "5"); a.click("[data-start-game]"); a.wait_for_selector(".bq-code"); code = "".join(x for x in a.inner_text(".bq-code") if x.isdigit())
    ok("/penalty" in a.inner_text(".sl-join"), "the code screen gives the short address"); c.goto(BASE + "/penalty"); c.evaluate(SPY); c.fill("#sl-code", code); c.click("[data-join] button"); c.wait_for_selector(".sl-choose")
    third = new(); third.goto(URL + "?code=" + code); third.wait_for_selector("text=Two players have already joined"); ok(True, "a third player cannot join")
    wrong = new(); wrong.goto(BASE + "/tools/snakes-and-ladders.html?code=" + code); wrong.wait_for_selector("text=No game found"); ok(True, "the code does not work in Snakes and Ladders")
    shot(a, "lobby"); a.fill("#sl-name", "Ana"); a.click(".sl-choose .bq-btn--go"); c.fill("#sl-name", "Ben"); c.click(".sl-choose .bq-btn--go"); a.click("[data-begin]:not([disabled])")
    for i in range(10):
        a.wait_for_function("document.querySelector('.pk-next')"); a.wait_for_timeout(300); me, other = (a, c) if a.query_selector("[data-question]") else (c, a); me.click("[data-question]"); right = i < 6
        if right: want(me, GOAL if i % 2 else KEEPER, FIRM)
        if i == 2: me.wait_for_selector("[data-pick]"); me.reload(); me.wait_for_selector("[data-pick]"); me.evaluate(SPY); want(me, KEEPER, FIRM); me.click(".bq-top")
        pick(me, right)
        if right:
            if i == 1: other.wait_for_function("T.whistles === 2"); other.wait_for_timeout(300); shot(other, "watching")
            x, y = banner(me), None
            other.wait_for_timeout(100)
    a.wait_for_selector(".sl-end"); c.wait_for_selector(".sl-end"); ok(rows(a) == rows(c) and a.inner_text("#sl-end") == c.inner_text("#sl-end"), f"both screens agree: {a.inner_text('#sl-end')} {rows(a)}")
    a.click("[data-again]"); c.click("[data-again]"); a.wait_for_selector(".pk-next"); ok("1 of 5" in a.inner_text(".pk-count"), "Play again on two devices")
    me, other = (a, c) if a.query_selector("[data-question]") else (c, a); me.click("[data-question]"); pick(me, True); me.wait_for_selector(".pk-pitch.is-live"); me.context.set_offline(True); me.close()
    other.wait_for_selector(".pk-banner", timeout=30000); ok("Time ran out" in other.inner_text(".pk-banner"), "a player who disappears in the middle of a shot does not stop the game")
    ok(not errors, "no script errors " + str(errors[:3])); b.close()
print(f"{len(bad)} problems: {bad}" if bad else "All browser tests passed."); sys.exit(bool(bad))
