#!/usr/bin/env python3
"""Tests js/deep-blue-engine.js in a real browser (Playwright, Chromium).

Serves the repo on port 8802, opens a blank page on that origin and prints PASS or FAIL lines.
Exits 1 if anything fails. Legality is checked with chess.js.
"""
import os
import socket
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8802
ORIGIN = "http://127.0.0.1:%d" % PORT
PAGE = ORIGIN + "/games/blank-engine-test.html"      # answered by the test itself, no file needed
VENDOR_CHESS = os.path.join(ROOT, "js/vendor/chess-js/chess-1.4.0.js")
SPARE_CHESS = "/tmp/sf/c/package/dist/cjs/chess.js"

POSITIONS = [
    "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
    "r1k4r/p2nb1p1/2b4p/1p1n1p2/2PP4/3Q1NB1/1P3PPP/R5K1 b - - 0 19",
    "8/P6k/8/8/8/8/6K1/8 w - - 0 1",
]
MATED = "rnb1kbnr/pppp1ppp/8/4p3/6Pq/5P2/PPPPP2P/RNBQKBNR w KQkq - 1 3"

HELPERS = r"""
window.sent = [];
(function () {
  var Real = window.Worker;
  window.Worker = function (url) {
    var w = new Real(url), post = w.postMessage.bind(w);
    w.postMessage = function (m) { window.sent.push(m); post(m); };
    return w;
  };
  window.errors = [];
  window.make = function (base) {
    return DeepBlueEngine.create({ base: base || "../js/vendor/stockfish/",
      onError: function (e) { window.errors.push(e.message); } });
  };
  window.wait = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };
  window.ask = function (engine, fen, level) {
    return new Promise(function (resolve) {
      var t = performance.now();
      var done = function (uci) { clearTimeout(timer); resolve({ uci: uci, ms: performance.now() - t }); };
      var timer = setTimeout(function () { resolve({ uci: null, ms: performance.now() - t }); }, 25000);
      if (level === "hint") { engine.hint(fen, done); } else { engine.move(fen, level, done); }
    });
  };
  window.apply = function (game, uci) {
    try {
      return !!game.move({ from: uci.slice(0, 2), to: uci.slice(2, 4), promotion: uci.charAt(4) || undefined });
    } catch (e) { return false; }
  };
  window.legal = function (fen, uci) {
    return !!uci && /^[a-h][1-8][a-h][1-8][qrbn]?$/.test(uci) && apply(new ChessJS.Chess(fen), uci);
  };
  var gap = 0, last = null;
  (function frame(t) {
    if (last !== null) { gap = Math.max(gap, t - last); }
    last = t;
    requestAnimationFrame(frame);
  }(performance.now()));
  window.resetGap = function () { gap = 0; last = null; };
  window.maxGap = function () { return gap; };
}());
"""

failures = []


def check(ok, text):
    print(("PASS " if ok else "FAIL ") + text, flush=True)
    if not ok:
        failures.append(text)


def chess_script():
    if os.path.exists(VENDOR_CHESS):
        with open(VENDOR_CHESS, encoding="utf-8") as f:
            return f.read(), "vendor chess-1.4.0.js"
    with open(SPARE_CHESS, encoding="utf-8") as f:
        body = f.read()
    return "(function(){var exports={};\n" + body + "\n;window.ChessJS=exports;}());", "spare chess.js"


def start_server():
    server = subprocess.Popen(
        [sys.executable, "-I", "-m", "http.server", str(PORT), "--bind", "127.0.0.1", "--directory", ROOT],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(50):
        time.sleep(0.1)
        if server.poll() is not None:
            raise RuntimeError("could not serve on port %d (is it in use?)" % PORT)
        try:
            socket.create_connection(("127.0.0.1", PORT), 0.2).close()
            return server
        except OSError:
            pass
    server.kill()
    raise RuntimeError("server did not start")


def run(page):
    page_errors = []
    page.on("pageerror", lambda e: page_errors.append(str(e)))
    requests = []
    page.context.on("request", lambda r: requests.append(r.url))
    page.route(PAGE, lambda route: route.fulfill(content_type="text/html", body="<!doctype html><title>t</title>"))
    page.goto(PAGE)
    source, label = chess_script()
    page.add_script_tag(content=source)
    print("Legality checked with " + label)
    page.add_script_tag(url=ORIGIN + "/js/deep-blue-engine.js")
    page.add_script_tag(content=HELPERS)

    info = page.evaluate("""() => { window.e = make(); return {n: DeepBlueEngine.LEVELS.length,
        d: DeepBlueEngine.DEFAULT_LEVEL, top: DeepBlueEngine.LEVELS[20].elo}; }""")
    check(info == {"n": 21, "d": 11, "top": None}, "21 levels, default 11, level 20 has no rating")
    check(not any("stockfish" in u for u in requests), "engine is not loaded before the first request")

    first = page.evaluate("async f => { resetGap(); var r = await ask(e, f, 0); r.gap = maxGap(); return r; }",
                          POSITIONS[0])
    check(bool(first["uci"]), "first move, including loading the engine: %.0f ms" % first["ms"])

    worst_gap = first["gap"]
    timings = []
    for level in range(21):
        results = page.evaluate("""async ([fens, level]) => {
            var out = [];
            e.newGame();
            resetGap();
            for (var f of fens) {
              var r = await ask(e, f, level);
              r.ok = legal(f, r.uci);
              out.push(r);
            }
            return {moves: out, gap: maxGap()};
        }""", [POSITIONS, level])
        worst_gap = max(worst_gap, results["gap"])
        ms = [m["ms"] for m in results["moves"]]
        timings.append("%d:%.0f/%.0f" % (level, sum(ms) / len(ms), max(ms)))
        limit = 2600 if level == 20 else 3600
        check(all(m["ok"] for m in results["moves"]) and max(ms) < limit,
              "level %d legal moves %s, mean %.0f ms, max %.0f ms"
              % (level, " ".join(str(m["uci"]) for m in results["moves"]), sum(ms) / len(ms), max(ms)))
    print("Timing level:mean/max ms  " + " ".join(timings))
    check(worst_gap < 100, "page stays responsive, longest frame gap %.0f ms" % worst_gap)

    r = page.evaluate("""async f => {
        var x = make(), calls = 0;
        x.move(f, 20, () => calls++); x.cancel();
        await wait(4000);
        var after = await ask(x, f, 2);
        x.destroy();
        return {calls, ok: legal(f, after.uci)};
    }""", POSITIONS[0])
    check(r == {"calls": 0, "ok": True}, "cancel while loading: no callback, engine still works")

    r = page.evaluate("""async f => {
        var calls = 0;
        e.move(f, 20, () => calls++); await wait(300); e.cancel(); e.cancel();
        await wait(2600);
        var after = await ask(e, f, 2);
        return {calls, ok: legal(f, after.uci)};
    }""", POSITIONS[1])
    check(r == {"calls": 0, "ok": True}, "cancel while searching: no callback, engine still works")

    r = page.evaluate("""async ([a, b]) => {
        var calls = 0;
        e.move(a, 20, () => calls++); await wait(300); e.newGame();
        var after = await ask(e, b, 3);
        await wait(300);
        return {calls, ok: legal(b, after.uci), quick: after.ms < 1500};
    }""", [POSITIONS[0], POSITIONS[1]])
    check(r == {"calls": 0, "ok": True, "quick": True}, "newGame while searching: old callback dropped, next move fine")

    r = page.evaluate("""async ([a, b]) => {
        var calls = 0, x = make();
        x.move(a, 20, () => calls++);
        var one = await ask(x, b, 3);            // two quick requests while loading
        e.move(a, 20, () => calls++); await wait(100);
        e.move(a, 20, () => calls++);
        var two = await ask(e, b, 20);           // and three quick ones while searching
        await wait(300);
        x.destroy();
        return {calls, one: legal(b, one.uci), two: legal(b, two.uci)};
    }""", [POSITIONS[0], POSITIONS[1]])
    check(r == {"calls": 0, "one": True, "two": True}, "quick requests: only the newest one answers")

    r = page.evaluate("""async ([mated, f]) => {
        var calls = 0, before = errors.length;
        e.move(mated, 5, () => calls++);
        await wait(1000);
        var after = await ask(e, f, 3);
        return {calls, errors: errors.length - before, ok: legal(f, after.uci)};
    }""", [MATED, POSITIONS[0]])
    check(r == {"calls": 0, "errors": 0, "ok": True}, "'bestmove (none)': no callback, no error, engine still works")

    r = page.evaluate("""async f => {
        await ask(e, f, 4);
        sent.length = 0;
        var h = await ask(e, f, "hint");
        var hint = sent.slice();
        sent.length = 0;
        var m = await ask(e, f, 4);
        return {hint, move: sent.slice(), h: legal(f, h.uci), m: legal(f, m.uci), ms: h.ms};
    }""", POSITIONS[1])
    check(r["h"] and r["m"] and "setoption name Skill Level value 20" in r["hint"] and "go movetime 700" in r["hint"]
          and "setoption name MultiPV value 1" in r["hint"]
          and "setoption name MultiPV value 250" in r["move"] and "go depth 1 movetime 3000" in r["move"],
          "hint at full strength (%.0f ms), then the normal move restores level 4" % r["ms"])

    r = page.evaluate("""async f => {
        var calls = 0, before = errors.length, x = make();
        x.move(f, 20, () => calls++); await wait(1000); x.destroy();
        var y = make();
        y.move(f, 20, () => calls++); y.destroy();
        x.move(f, 1, () => calls++); x.newGame(); x.cancel(); x.destroy();
        await wait(2500);
        return {calls, errors: errors.length - before};
    }""", POSITIONS[0])
    check(r == {"calls": 0, "errors": 0}, "destroy while searching or loading: silent, later calls ignored")

    r = page.evaluate("""async f => {
        errors.length = 0;
        var calls = 0, t = performance.now(), x = make("../js/vendor/nowhere/");
        x.move(f, 5, () => calls++);
        while (!errors.length && performance.now() - t < 23000) { await wait(100); }
        await wait(300);
        x.destroy();
        return {calls, errors: errors.length, ms: performance.now() - t};
    }""", POSITIONS[0])
    check(r["calls"] == 0 and r["errors"] == 1, "wrong base path: onError once after %.0f ms" % r["ms"])

    r = page.evaluate("""async f => {
        var Kept = window.Worker;
        window.Worker = function () { this.postMessage = function () {}; this.terminate = function () {}; };
        errors.length = 0;
        var t = performance.now(), x = make();
        x.move(f, 5, () => {});
        window.Worker = Kept;
        while (!errors.length && performance.now() - t < 95000) { await wait(100); }
        var ms = performance.now() - t, count = errors.length;
        var after = await ask(x, f, 2);
        x.destroy();
        return {count, ms, ok: legal(f, after.uci)};
    }""", POSITIONS[0])
    check(r["count"] == 1 and 89000 < r["ms"] < 93000 and r["ok"],
          "silent engine: onError after %.0f ms, the next request starts a new worker" % r["ms"])

    score = {11: 0.0, 3: 0.0}
    for number in range(4):
        white, black = (11, 3) if number % 2 == 0 else (3, 11)
        g = page.evaluate("""async ([white, black]) => {
            var game = new ChessJS.Chess(), sides = {w: make(), b: make()}, bad = null;
            while (!game.isGameOver() && game.history().length < 400) {
              var colour = game.turn(), r = await ask(sides[colour], game.fen(), colour === "w" ? white : black);
              if (!r.uci || !apply(game, r.uci)) { bad = String(r.uci) + " in " + game.fen(); break; }
            }
            sides.w.destroy(); sides.b.destroy();
            return {bad, mate: game.isCheckmate(), turn: game.turn(), over: game.isGameOver(),
                    plies: game.history().length};
        }""", [white, black])
        if g["mate"]:
            winner = black if g["turn"] == "w" else white
            score[winner] += 1
            outcome = "level %d won" % winner
        else:
            score[11] += 0.5
            score[3] += 0.5
            outcome = "draw" if g["over"] else "draw (stopped at 400 plies)"
        check(g["bad"] is None, "game %d, white level %d v black level %d: %s after %d plies%s"
              % (number + 1, white, black, outcome, g["plies"], "" if g["bad"] is None else ", bad " + g["bad"]))
    print("Score level 11 v level 3: %g - %g" % (score[11], score[3]))
    check(score[11] > score[3], "level 11 beats level 3 over 4 games")
    check(not page_errors, "no page errors" + ("" if not page_errors else ": " + "; ".join(page_errors[:3])))


def main():
    server = start_server()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            try:
                run(browser.new_page())
            finally:
                browser.close()
    except Exception as exc:
        check(False, "test run stopped: %s" % exc)
    finally:
        server.terminate()
        server.wait()
    print("%d failure(s)" % len(failures))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
