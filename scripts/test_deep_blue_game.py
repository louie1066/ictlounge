#!/usr/bin/env python3
"""Browser tests for Play Against Deep Blue (js/deep-blue-game.js with the board, styles and engine).

Needs Playwright for Python and Chromium. Run from anywhere: python3 scripts/test_deep_blue_game.py
It starts its own web server on port 8803 and builds its test page from content/games/play-against-deep-blue.html.
Most tests use a pretend engine, so that the computer plays the moves each test asks for. Two use Stockfish.
"""
import functools
import http.server
import random
import sys
import threading
import traceback
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PORT = 8803
URL = "http://127.0.0.1:%d/games/test.html" % PORT
SAVE = "computelounge-deep-blue-save"

# The pretend engine: it answers with the next move in window.__replies, or waits while the list is empty.
FAKE = """
window.__replies = []; window.__asked = []; window.__hint = "g1f3";
window.DeepBlueEngine = {
  DEFAULT_LEVEL: 11,
  LEVELS: [null,null,null,null,null,null,null,null,null,null,null,2850,2910,2965,3010,3055,3100,3140,3175,3190,null]
    .map(function (e, i) { return {level: i, elo: e, name: "Name " + i}; }),
  create: function (opts) {
    var job = 0;
    window.__fail = function () { job++; opts.onError(new Error("pretend")); };
    function wait(mine, cb) {
      if (mine !== job) { return; }
      if (window.__replies.length) { cb(window.__replies.shift()); } else { setTimeout(function () { wait(mine, cb); }, 20); }
    }
    return {
      move: function (fen, level, cb) { window.__asked.push({fen: fen, level: level}); var m = ++job; setTimeout(function () { wait(m, cb); }, 10); },
      hint: function (fen, cb) { var m = ++job; setTimeout(function () { if (m === job) { cb(window.__hint); } }, 100); },
      cancel: function () { job++; }, newGame: function () {}, destroy: function () {}
    };
  }
};
"""

# Lets a test start from any position.
FEN_HOOK = """
(function () {
  var Real = window.ChessJS.Chess;
  window.ChessJS = Object.assign({}, window.ChessJS, {Chess: class extends Real {
    constructor(fen) { super(fen || window.__startFen); }
  }});
}());
"""


def page_html(fake):
    body = (ROOT / "content/games/play-against-deep-blue.html").read_text(encoding="utf-8")
    scripts = ['<script src="../js/vendor/chess-js/chess-1.4.0.js"></script>']
    if fake:
        scripts += ["<script>%s</script>" % FEN_HOOK, "<script>%s</script>" % FAKE]
    else:
        scripts += ['<script src="../js/deep-blue-engine.js"></script>']
    scripts += ['<script src="../js/deep-blue-board.js"></script>', '<script src="../js/deep-blue-online.js"></script>', '<script src="../js/deep-blue-game.js"></script>']
    return ('<!doctype html><html lang="en-GB"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Test</title>'
            '<link rel="icon" href="data:,">'
            '<link rel="stylesheet" href="../css/styles.css"><link rel="stylesheet" href="../css/deep-blue.css"></head>'
            '<body><main style="padding:0 12px">%s</main>%s</body></html>') % (body, "".join(scripts))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class Game:
    """One browser page with its own storage."""

    def __init__(self, browser, fake=True, width=1280, height=900):
        self.context = browser.new_context(viewport={"width": width, "height": height})
        self.page = self.context.new_page()
        self.page.set_default_timeout(20000)
        self.errors = []
        self.page.on("console", lambda m: self.errors.append(m.text) if m.type == "error" else None)
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        html = page_html(fake)
        self.page.route(URL, lambda route: route.fulfill(content_type="text/html; charset=utf-8", body=html))
        self.page.goto(URL)

    def click(self, name):
        self.page.click("[data-db-%s]" % name)

    def disabled(self, name):
        return self.page.is_disabled("[data-db-%s]" % name)

    def status(self):
        return self.page.inner_text("[data-db-status]")

    def moves(self):
        return self.page.text_content("[data-db-caption]")

    def square(self, name):
        return self.page.locator("[data-db-board] [data-square=%s]" % name)

    def on(self, name):
        label = self.square(name).get_attribute("aria-label").split(", ")
        return label[1]

    def start(self, colour="w", fen=None):
        if fen:
            self.page.evaluate("f => { window.__startFen = f; }", fen)
        self.page.check("input[name=db-side][value=%s]" % colour)
        self.click("start")

    def queue(self, *moves):
        self.page.evaluate("m => { window.__replies.push(...m); }", list(moves))

    def move(self, uci, promote=None):
        self.square(uci[:2]).click()
        self.square(uci[2:4]).click()
        if promote:
            self.page.click("[data-promo=%s]" % promote)

    def settle(self):
        self.page.wait_for_function("!document.querySelector('[data-db-status]').textContent.includes('thinking')")

    def turns(self, pairs):
        """Each pair is (your move, the computer's reply or None)."""
        for mine, reply in pairs:
            if reply:
                self.queue(reply)
            self.move(mine)
            self.settle()

    def saved(self):
        return self.page.evaluate("k => JSON.parse(localStorage.getItem(k))", SAVE)


def expect(value, message):
    if not value:
        raise AssertionError(message)


def expect_in(part, text):
    expect(part in text, "expected %r in %r" % (part, text))


# ---------- tests with the pretend engine ----------

def test_menu(g):
    p = g.page
    expect(p.is_visible("[data-db-menu]") and not p.is_visible(".db-main"), "menu is not the first screen")
    expect(p.locator("[data-db-menuoptions] .db-level, [data-db-menuoptions] .db-colour").count() == 2, "controls not in menu")
    expect(not p.is_visible("[data-db-continue]"), "continue shown without a save")
    expect(p.evaluate("document.activeElement === document.body && scrollY === 0"), "focus or scroll moved on load")
    expect(p.locator("[data-db-lastboard] svg").count() > 15, "last board is empty")
    expect_in("Engine rating about 2850. Our estimate", p.inner_text("[data-db-levelnote]"))
    g.click("easier")
    expect(p.inner_text("[data-db-levelout]") == "10", "Easier")
    g.click("harder"), g.click("harder")
    expect(p.inner_text("[data-db-levelout]") == "12", "Harder")
    p.fill("[data-db-level]", "0")
    expect_in("Name 0. Makes plenty of mistakes", p.inner_text("[data-db-levelnote]"))
    p.fill("[data-db-level]", "20")
    expect_in("Far stronger than any human", p.inner_text("[data-db-levelnote]"))
    g.click("reset")
    g.start()
    expect(p.locator(".db-side .db-level, .db-side .db-colour").count() == 2, "controls not moved back")
    expect(p.inner_text("[data-db-topname]") == "Deep Blue (level 11)", "computer name at 11")
    expect(p.inner_text("[data-db-bottomname]") == "You", "player name")
    g.click("easier")
    expect(p.inner_text("[data-db-topname]") == "Computer (level 10)", "computer name at 10")
    g.click("menubtn")
    expect(p.is_visible("[data-db-menu]") and p.locator("[data-db-level]").count() == 1, "Menu button")


def test_scholars_mate(g):
    g.start()
    expect(g.status() == "Your move." and g.disabled("undo"), "start state")
    g.turns([("e2e4", "e7e5"), ("f1c4", "b8c6"), ("d1h5", "g8f6"), ("h5f7", None)])
    expect(g.status() == "Checkmate! You win.", g.status())
    expect(g.moves() == "1. e4 e5 2. Bc4 Nc6 3. Qh5 Nf6 4. Qxf7#", g.moves())
    expect(g.page.locator("[data-db-moves] li").count() == 4, "move list")
    expect(g.saved() is None, "finished game still saved")
    expect(g.disabled("hint") and g.disabled("resign") and not g.disabled("undo"), "buttons at the end")
    expect(g.page.locator("[data-db-bottomtaken] svg").count() == 1, "captured pawn")
    expect_in("+1", g.page.inner_text("[data-db-bottomtaken]"))
    g.click("undo")
    expect(g.status() == "Your move." and g.on("f7") == "black pawn", "undo after mate")
    expect(g.saved()["moves"][-1] == "Nf6", "save after undo")
    g.turns([("h5f7", None)])
    g.page.click(".db-ask button")
    expect(g.page.is_visible("[data-db-menu]") and not g.page.is_visible("[data-db-continue]"), "New game button")


def test_checkmated(g):
    g.start()
    g.turns([("f2f3", "e7e5"), ("g2g4", "d8h4")])
    expect(g.status() == "Checkmate. Deep Blue wins.", g.status())
    g.click("undo")
    expect(g.status() == "Your move." and g.moves() == "1. f3 e5", "undo after losing: " + g.moves())


def test_castle_kingside(g):
    g.start()
    g.turns([("e2e4", "e7e5"), ("g1f3", "g8f6"), ("f1c4", "f8c5"), ("e1g1", "e8g8")])
    expect(g.moves().endswith("4. O-O O-O"), g.moves())
    expect(g.on("g1") == "white king" and g.on("f1") == "white rook" and g.on("f8") == "black rook", "rooks")


def test_castle_queenside(g):
    g.start()
    g.turns([("d2d4", "d7d5"), ("b1c3", "b8c6"), ("c1f4", "c8f5"), ("d1d2", "d8d7"), ("e1c1", "e8c8")])
    expect(g.moves().endswith("5. O-O-O O-O-O"), g.moves())
    expect(g.on("c1") == "white king" and g.on("d1") == "white rook" and g.on("d8") == "black rook", "rooks")


def test_en_passant(g):
    g.start()
    g.turns([("e2e4", "a7a6"), ("e4e5", "d7d5"), ("e5d6", "h7h6")])
    expect(g.on("d5") == "empty" and g.on("d6") == "white pawn", "en passant")
    expect_in("exd6", g.moves())


def test_promotion_to_knight(g):
    g.start()
    g.turns([("b2b4", "h7h6"), ("b4b5", "h6h5"), ("b5b6", "h5h4"), ("b6a7", "h4h3")])
    g.queue("h3g2")
    g.move("a7b8", "n")
    g.settle()
    expect(g.on("b8") == "white knight", g.on("b8"))
    expect_in("axb8=N", g.moves())


def test_stalemate(g):
    g.start()
    g.turns([("e2e3", "a7a5"), ("d1h5", "a8a6"), ("h5a5", "h7h5"), ("h2h4", "a6h6"), ("a5c7", "f7f6"),
             ("c7d7", "e8f7"), ("d7b7", "d8d3"), ("b7b8", "d3h7"), ("b8c8", "f7g6"), ("c8e6", None)])
    expect(g.status() == "Stalemate. The game is a draw.", g.status())


def test_threefold(g):
    g.start()
    g.turns([("g1f3", "g8f6"), ("f3g1", "f6g8"), ("g1f3", "g8f6"), ("f3g1", "f6g8")])
    expect_in("threefold repetition", g.status())


def test_not_enough_pieces(g):
    g.start(fen="8/8/8/4k3/8/8/3q4/4K3 w - - 0 1")
    g.turns([("e1d2", None)])
    expect_in("not enough pieces", g.status())


def test_fifty_moves(g):
    g.start(fen="4k3/8/8/8/8/8/8/R3K3 w - - 99 80")
    g.turns([("a1a2", None)])
    expect_in("fifty-move rule", g.status())


def test_check_and_delay(g):
    g.start()
    g.turns([("e2e4", "f7f6"), ("d2d4", "a7a6")])
    g.queue("g7g6")                                  # the answer is ready at once
    before = g.page.evaluate("Date.now()")
    g.move("d1h5")
    expect(g.status() == "Check! Deep Blue is thinking...", g.status())
    g.settle()
    expect(g.page.evaluate("Date.now()") - before >= 500, "replied too fast")


def test_undo(g):
    g.start()
    expect(g.disabled("undo"), "undo with nothing to undo")
    g.turns([("e2e4", "e7e5"), ("g1f3", "b8c6")])
    g.click("undo")
    expect(g.moves() == "1. e4 e5" and g.status() == "Your move.", g.moves())
    g.move("d2d4")                                   # the computer now waits
    expect_in("Deep Blue is thinking", g.status())
    expect(g.disabled("hint") and not g.disabled("undo"), "buttons while thinking")
    g.click("undo")
    g.queue("a7a6")                                  # a late answer must be ignored
    g.page.wait_for_timeout(900)
    expect(g.moves() == "1. e4 e5" and g.status() == "Your move.", "undo while thinking: " + g.moves())
    g.page.evaluate("window.__replies.length = 0")
    g.click("undo")
    expect(g.moves() == "" and g.disabled("undo") and g.saved() is None, "undo to the start")


def test_black(g):
    g.queue("e2e4")
    g.start("b")
    g.settle()
    expect(g.page.inner_text("[data-db-bottomname]") == "You", "bottom name")
    expect(g.page.locator("[data-db-board] [data-square]").first.get_attribute("data-square") == "h1", "not turned")
    expect(g.disabled("undo"), "may undo the computer's first move")
    g.turns([("e7e5", "g1f3")])
    g.click("undo")
    expect(g.moves() == "1. e4" and g.disabled("undo") and g.status() == "Your move.", "undo as Black: " + g.moves())


def test_random_colour(g):
    g.queue("e2e4")
    g.start("r")
    g.settle()
    first = g.page.locator("[data-db-board] [data-square]").first.get_attribute("data-square")
    expect((first == "h1") == (g.moves() == "1. e4"), "random colour: %s %s" % (first, g.moves()))


def test_colour_change(g):
    g.start()
    g.queue("d2d4")
    g.page.check("input[value=b]")                   # no move yet, so it starts again at once
    g.settle()
    expect(g.moves() == "1. d4", g.moves())
    g.turns([("d7d5", "c2c4")])
    g.page.check("input[value=w]")
    expect_in("next game", g.status())


def test_resign(g):
    g.start()
    g.turns([("e2e4", "e7e5")])
    g.click("resign")
    expect_in("Resign this game?", g.page.inner_text(".db-ask"))
    g.page.click("text=Keep playing")
    expect(g.status() == "Your move." and not g.page.is_visible(".db-ask"), "keep playing")
    g.click("resign")
    g.page.click("text=Yes, resign")
    expect_in("You resigned.", g.status())
    expect(g.saved() is None and g.disabled("resign") and g.disabled("hint"), "resigned state")
    g.click("undo")
    expect(g.status() == "Your move." and g.moves() == "", "undo after resigning")


def test_hint_turn_and_sound(g):
    g.start()
    g.click("hint")
    expect(g.disabled("hint"), "hint while looking")
    g.page.wait_for_function("document.querySelector('[data-db-status]').textContent.startsWith('Hint:')")
    expect(g.status() == "Hint: knight g1 to f3.", g.status())
    expect(g.page.locator(".db-sq--hintfrom, .db-sq--hintto").count() == 2, "hint squares")
    g.click("flip")
    expect(g.page.inner_text("[data-db-topname]") == "You", "turned names")
    expect(g.page.locator("[data-db-board] [data-square]").first.get_attribute("data-square") == "h1", "not turned")
    g.queue("e7e5")
    g.move("e2e4")                                   # you still play White after turning the board
    g.settle()
    expect(g.moves() == "1. e4 e5", "cannot move your own pieces after Turn board: %r" % g.moves())
    g.click("sound")
    expect(g.page.inner_text("[data-db-sound]") == "Sound: off", "sound off")
    g.page.reload()
    g.click("continue")
    expect(g.page.inner_text("[data-db-sound]") == "Sound: off", "sound not remembered")
    expect(g.page.inner_text("[data-db-topname]") == "You", "view not remembered")


def test_save_and_continue(g):
    g.page.fill("[data-db-level]", "4")
    g.queue("e2e4")
    g.start("b")
    g.settle()
    g.turns([("c7c5", "g1f3")])
    g.page.reload()
    expect(g.page.is_visible("[data-db-continue]") and g.page.inner_text("[data-db-levelout]") == "11", "menu after reload")
    g.click("continue")
    expect(g.moves() == "1. e4 c5 2. Nf3" and g.status() == "Your move.", g.moves())
    expect(g.page.inner_text("[data-db-topname]") == "Computer (level 4)", "level after reload")
    expect(g.page.is_checked("input[value=b]"), "colour after reload")
    g.move("d7d6")                                   # reload while the computer is thinking
    g.page.reload()
    g.queue("d2d4")
    g.click("continue")
    g.settle()
    expect(g.moves().endswith("3. d4"), g.moves())
    g.click("new")
    expect(g.page.is_visible("[data-db-continue]"), "New game lost the save")
    g.click("continue")
    expect(g.moves().endswith("3. d4"), "continue in the same visit")


def test_bad_save(g):
    good = '"colour":"w","view":"w","level":3'
    for bad in ["{oops", "null", "5", "[]", '{"moves":["zz"],%s}' % good, '{"moves":[7],%s}' % good,
                '{"moves":[],%s}' % good, '{"moves":["e4"],"colour":"x","view":"w","level":3}',
                '{"moves":["e4"],"colour":"w","view":"w","level":99}',
                '{"moves":["f3","e5","g4","Qh4#"],%s}' % good]:
        g.page.evaluate("([k, v]) => { localStorage.setItem(k, v); localStorage.setItem(k.replace('save','prefs'), v); }",
                        [SAVE, bad])
        g.page.reload()
        expect(g.page.is_visible("[data-db-start]"), "no menu with %s" % bad)
        expect(not g.page.is_visible("[data-db-continue]"), "continue offered for %s" % bad)
    g.start()
    g.turns([("e2e4", "e7e5")])


def test_engine_error(g):
    g.start()
    g.move("e2e4")
    g.page.wait_for_timeout(50)
    g.page.evaluate("window.__fail()")
    expect_in("problem", g.status())
    g.queue("e7e5")
    g.page.click("text=Try again")
    g.settle()
    expect(g.moves() == "1. e4 e5" and g.status() == "Your move.", g.status())


def test_full_screen(g):
    g.start()
    g.click("full")
    expect(g.page.evaluate("document.documentElement.classList.contains('gv-lock')"), "not locked")
    expect(g.page.locator(".db.db--full").count() == 1, "no cover")
    box = g.page.locator("[data-db-board]").bounding_box()
    size = g.page.viewport_size
    expect(box["x"] + box["width"] <= size["width"] and box["y"] + box["height"] <= size["height"], "board cut off %s" % box)
    g.click("full")
    expect(g.page.locator(".db--full").count() == 0, "did not leave")


def test_widths(browser):
    errors = []
    for width in (390, 768, 1280):
        g = Game(browser, width=width, height=844)
        check = "document.documentElement.scrollWidth <= document.documentElement.clientWidth"
        expect(g.page.evaluate(check), "menu overflows at %d" % width)
        g.start()
        g.turns([("e2e4", "d7d5"), ("e4d5", "d8d5")])
        expect(g.page.evaluate(check), "game overflows at %d" % width)
        errors += g.errors
        g.context.close()
    expect(not errors, "console: %s" % errors)


# ---------- tests with Stockfish ----------

PICK = """() => {
  const c = new ChessJS.Chess();
  document.querySelector('[data-db-caption]').textContent.split(' ')
    .filter(t => t && !/^\\d+\\.$/.test(t)).forEach(t => c.move(t));
  const all = c.moves({verbose: true});
  return {moves: all.map(m => [m.from, m.to, m.promotion || '']), plies: c.history().length};
}"""

WAITING = """() => { const s = document.querySelector('[data-db-status]').textContent;
  return !s.includes('thinking'); }"""


def play_real(g, level, limit, seed):
    rng = random.Random(seed)
    g.page.fill("[data-db-level]", str(level))
    g.start()
    for number in range(limit):
        g.page.wait_for_function(WAITING, timeout=30000)
        status = g.status()
        expect("problem" not in status, status)
        if g.disabled("resign"):
            return number, status
        frm, to, promo = rng.choice(g.page.evaluate(PICK)["moves"])
        g.move(frm + to, promo or None)
    g.page.wait_for_function(WAITING, timeout=30000)
    expect("problem" not in g.status(), g.status())
    return limit, g.status()


def test_real_level_3(g):
    number, status = play_real(g, 3, 400, 7)
    expect(g.disabled("resign"), "game did not finish: " + status)
    expect(any(word in status for word in ("Checkmate", "Stalemate", "Draw")), status)
    print("      level 3 game ended after %d of your moves: %s" % (number, status))


def test_real_level_11(g):
    number, status = play_real(g, 11, 20, 11)
    plies = g.page.evaluate(PICK)["plies"]
    expect(plies >= 40 or g.disabled("resign"), "only %d moves played" % plies)
    if not g.disabled("resign"):                     # no hint once the game is over
        g.click("hint")
        g.page.wait_for_function("document.querySelector('[data-db-status]').textContent.startsWith('Hint:')")
    print("      level 11: %d of your moves, %s" % (number, g.status()))


def main():
    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    failures = 0
    tests = [(name, fn) for name, fn in globals().items() if name.startswith("test_") and callable(fn)]
    wanted = sys.argv[1:]
    try:
        with sync_playwright() as play:
            browser = play.chromium.launch()
            for name, fn in tests:
                if wanted and not any(w in name for w in wanted):
                    continue
                g = None
                try:
                    if name == "test_widths":
                        fn(browser)
                    else:
                        g = Game(browser, fake=not name.startswith("test_real"))
                        fn(g)
                        expect(not g.errors, "console: %s" % g.errors)
                    print("PASS", name, flush=True)
                except Exception as error:  # report every test, then fail at the end
                    failures += 1
                    line = traceback.extract_tb(error.__traceback__)
                    where = [f.lineno for f in line if f.filename == __file__]
                    print("FAIL", name, "line %s:" % (where[-1] if where else "?"), str(error).split("\n")[0], flush=True)
                finally:
                    if g:
                        g.context.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
