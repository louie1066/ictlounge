/* Play Against Deep Blue: the chess engine behind the game (window.DeepBlueEngine).
   It talks to Stockfish (js/vendor/stockfish/, its own Web Worker) in UCI, the text language of chess engines.
   Only one search runs at a time. A new request or cancel() sends "stop", throws away the old answer and goes on.
   The worker is loaded on the first request, not when the page opens. Everything runs in the browser. */
(function () {
  "use strict";

  var FILE = "stockfish-19-lite-single.js";   // it loads the .wasm with the same name from the same folder
  var TIMEOUT = 20000;                         // give up if the engine says nothing for this long
  var LOAD_TIMEOUT = 90000;                    // the first answer also waits for the download (about 1.2 MB), so allow slow connections
  var DEFAULT_LEVEL = 11;
  var TOP = 20;
  var MOVE = /^[a-h][1-8][a-h][1-8][qrbn]?$/;

  // Ratings are approximate. null means full strength.
  var ELO = [1345, 1445, 1565, 1730, 1955, 2195, 2385, 2520, 2625, 2710, 2785, 2850, 2910, 2965, 3010, 3055, 3100,
    3140, 3175, 3190, null];
  var NAMES = ["Easiest", "Improver", "Club player", "Strong club player", "Expert", "Candidate master",
    "International master", "Grandmaster", "Strong grandmaster", "Super grandmaster", "World champion", "Deep Blue",
    "Beyond Deep Blue", "Beyond Deep Blue", "Beyond Deep Blue", "Beyond Deep Blue", "Beyond Deep Blue",
    "Beyond Deep Blue", "Beyond Deep Blue", "Beyond Deep Blue", "Full strength"];
  var LEVELS = ELO.map(function (elo, i) { return { level: i, elo: elo, name: NAMES[i] }; });

  function create(options) {
    var opts = options || {};
    var base = opts.base || "../js/vendor/stockfish/";
    if (base.charAt(base.length - 1) !== "/") { base += "/"; }

    var worker = null;
    var ready = false;        // true when the engine has answered and can take a new search
    var active = null;        // the search running now; its callback is null once it is cancelled
    var pending = null;       // the newest request, waiting for its turn
    var newGameDue = false;
    var timer = null;
    var dead = false;

    function send(command) { worker.postMessage(command); }

    // The watchdog runs only while we are waiting for an answer.
    function arm(wait) {
      clearTimeout(timer);
      timer = setTimeout(function () { fail("The chess engine did not answer."); }, wait || TIMEOUT);
    }
    function disarm() { clearTimeout(timer); timer = null; }

    function shutDown() {
      disarm();
      if (worker) {
        worker.onmessage = worker.onerror = null;
        worker.terminate();
      }
      worker = null;
      ready = false;
      active = pending = null;
      newGameDue = false;
    }

    // After a failure the next request starts a fresh worker, so the player can try again.
    function fail(message) {
      shutDown();
      if (opts.onError) { opts.onError(new Error(message)); }
    }

    function load() {
      try {
        worker = new Worker(base + FILE);
      } catch (e) {
        // Report it later, so onError never runs in the middle of the caller's own code.
        setTimeout(function () { if (!dead) { fail("The chess engine could not start."); } }, 0);
        return;
      }
      var mine = worker;
      worker.onmessage = function (event) {
        if (mine === worker) { read(String(event.data)); }
      };
      worker.onerror = function (event) {
        if (event && event.preventDefault) { event.preventDefault(); }
        if (mine === worker) { fail("The chess engine could not be loaded."); }
      };
      arm(LOAD_TIMEOUT);
      send("uci");
    }

    function read(line) {
      if (line === "uciok") {
        send("setoption name Hash value 16");
        arm();
        send("isready");
      } else if (line === "readyok") {
        disarm();
        ready = true;
        pump();
      } else if (line.indexOf("bestmove") === 0 && active) {
        var job = active;
        var move = line.split(" ")[1];
        disarm();
        active = null;
        pump();
        // "bestmove (none)" means the game is over: there is no move to give back.
        if (job.callback && MOVE.test(move)) { job.callback(move); }
      }
    }

    // Start the next thing, if the engine is free.
    function pump() {
      if (!ready || active) { return; }
      if (newGameDue) {
        newGameDue = false;
        ready = false;
        send("ucinewgame");
        arm();
        send("isready");
        return;
      }
      if (!pending) { return; }
      active = pending;
      pending = null;
      send("setoption name Skill Level value " + active.skill);
      send("position fen " + active.fen);
      arm();
      send(active.go);
    }

    function cancel() {
      pending = null;
      if (active && !active.stopped) {
        active.callback = null;
        active.stopped = true;
        arm();
        send("stop");
      }
    }

    function request(fen, skill, go, callback) {
      if (dead) { return; }
      cancel();
      // A line break in the position would be read by the engine as a second command.
      pending = { fen: String(fen).replace(/[\r\n]+/g, " "), skill: skill, go: go, callback: callback, stopped: false };
      if (!worker) { load(); } else { pump(); }
    }

    return {
      move: function (fen, level, callback) {
        var n = Math.round(Number(level));
        if (level === null || level === "" || isNaN(n)) { n = DEFAULT_LEVEL; }
        n = Math.max(0, Math.min(TOP, n));
        // Stockfish picks its weaker move at depth level + 1, so searching deeper would only waste battery.
        request(fen, n, n === TOP ? "go movetime 2000" : "go depth " + (n + 1) + " movetime 3000", callback);
      },
      hint: function (fen, callback) {
        request(fen, TOP, "go movetime 700", callback);
      },
      cancel: cancel,
      newGame: function () {
        if (dead || !worker) { return; }   // a worker that is not loaded yet has nothing to forget
        cancel();
        newGameDue = true;
        pump();
      },
      destroy: function () {
        dead = true;
        shutDown();
      }
    };
  }

  window.DeepBlueEngine = { LEVELS: LEVELS, DEFAULT_LEVEL: DEFAULT_LEVEL, create: create };
}());
