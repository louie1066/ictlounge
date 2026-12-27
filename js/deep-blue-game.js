/* Play Against Deep Blue: the game itself (start menu, turns, buttons, moves list, sound and saving).
   The rules come from chess.js (window.ChessJS), the board from window.DeepBlueBoard and the computer from
   window.DeepBlueEngine. Everything runs in the browser. Only this browser keeps the saved game. */
(function () {
  "use strict";

  var root = document.querySelector("[data-db]");
  if (!root || !window.ChessJS || !window.DeepBlueBoard || !window.DeepBlueEngine) { return; }

  var Board = window.DeepBlueBoard;
  var Engine = window.DeepBlueEngine;
  var Online = window.DeepBlueOnline;
  var SAVE = "computelounge-deep-blue-save";
  var PREFS = "computelounge-deep-blue-prefs";
  var LAST_GAME = "r1k4r/p2nb1p1/2b4p/1p1n1p2/2PP4/3Q1NB1/1P3PPP/R5K1 b - - 0 19";
  var WAIT = 500;   // the computer waits at least this long, so that moves can be followed
  var VALUE = { p: 1, n: 3, b: 3, r: 5, q: 9, k: 0 };
  var NAME = { p: "pawn", n: "knight", b: "bishop", r: "rook", q: "queen", k: "king" };

  function $(name) { return root.querySelector("[data-db-" + name + "]"); }

  var menu = $("menu"), main = root.querySelector(".db-main"), side = root.querySelector(".db-side");
  var levelBox = root.querySelector(".db-level"), colourBox = root.querySelector(".db-colour:not(.db-mode)");
  var movesBox = root.querySelector(".db-moves");
  var statusEl = $("status"), caption = $("caption"), movesEl = $("moves");
  var slider = $("level"), levelOut = $("levelout"), levelNote = $("levelnote");
  var startBtn = $("start"), continueBtn = $("continue"), menuBtn = $("menubtn"), newBtn = $("new"), fullBtn = $("full");
  var undoBtn = $("undo"), hintBtn = $("hint"), flipBtn = $("flip"), resignBtn = $("resign"), soundBtn = $("sound");

  // Questions and extra buttons go just under the status line.
  var ask = document.createElement("div");
  ask.className = "db-ask";
  ask.hidden = true;
  statusEl.parentNode.insertBefore(ask, statusEl.nextSibling);

  var game = null;          // the chess.js game, or null before the first one
  var colour = "w";         // the colour you play
  var view = "w";           // the colour at the bottom of the board
  var level = Engine.DEFAULT_LEVEL;
  var soundOn = true;
  var inMenu = true;
  var resigned = false;     // false, or the colour that resigned
  var mode = "cpu";         // "cpu", "two" (one device) or "online" (two devices)
  var auto = false;         // two players on one device: turn the board after each move
  var session = null;       // the online connection
  var net = null;           // the latest online game from the server
  var lost = false;         // trying to reconnect
  var leaving = false;      // "Leave this game?" is on screen
  var thinking = false;     // the computer is choosing its move
  var hinting = false;
  var failed = false;       // the engine has had a problem
  var confirming = false;   // "Resign this game?" is on screen
  var note = "";            // a hint or other message that replaces the usual status
  var turn = 0;             // goes up whenever an answer we are waiting for is no longer wanted
  var replyTimer = null;
  var engine = null;

  /* ---------- storage ---------- */

  function read(key) {
    try { return JSON.parse(window.localStorage.getItem(key)); } catch (e) { return null; }
  }
  function write(key, value) {
    try {
      if (value === null) { window.localStorage.removeItem(key); }
      else { window.localStorage.setItem(key, JSON.stringify(value)); }
    } catch (e) { /* storage is full or blocked: the game still works */ }
  }

  function isLevel(n) { return typeof n === "number" && n % 1 === 0 && n >= 0 && n <= 20; }
  function isSide(s) { return s === "w" || s === "b"; }

  // The saved game, or null if there is none or it cannot be trusted.
  function savedGame() {
    var data = read(SAVE);
    if (!data || (data.mode !== undefined && data.mode !== "two") || !isSide(data.colour) || !isSide(data.view) || !isLevel(data.level)) { return null; }
    if (!Array.isArray(data.moves) || !data.moves.length || data.moves.length > 2000) { return null; }
    try {
      var replay = new window.ChessJS.Chess();
      data.moves.forEach(function (san) {
        if (typeof san !== "string") { throw new Error("bad move"); }
        replay.move(san);
      });
      return ending(replay) ? null : { game: replay, colour: data.colour, view: data.view, level: data.level, mode: data.mode || "cpu" };
    } catch (e) {
      return null;
    }
  }

  function save() {
    if (!game || mode === "online") { return; }
    var moves = game.history();
    if (over() || !moves.length) { write(SAVE, null); return; }
    write(SAVE, { moves: moves, colour: colour, level: level, view: view, mode: mode === "two" ? "two" : undefined });
  }

  function savePrefs() { write(PREFS, { level: level, sound: soundOn, auto: auto }); }

  /* ---------- the rules ---------- */

  // How the position ends the game, or "" if play goes on.
  function ending(g) {
    if (g.isCheckmate()) { return "mate"; }
    if (g.isStalemate()) { return "stalemate"; }
    if (g.isInsufficientMaterial()) { return "material"; }
    if (g.isThreefoldRepetition()) { return "threefold"; }
    if (g.isDrawByFiftyMoves()) { return "fifty"; }
    return "";
  }
  function over() { return !!game && (resigned || ending(game) !== ""); }
  function yourTurn() {
    if (!game || inMenu || over()) { return false; }
    if (mode === "two") { return true; }
    if (mode === "online") { return !!net && net.ready && !lost && game.turn() === colour; }
    return game.turn() === colour;
  }
  function hasYourMove() {
    if (mode === "online" || !game) { return false; }
    if (mode === "two") { return game.history().length > 0; }
    return game.history({ verbose: true }).some(function (m) { return m.color === colour; });
  }

  function computerName() { return level === 11 ? "Deep Blue (level 11)" : "Computer (level " + level + ")"; }
  function colourName(c) { return c === "w" ? "White" : "Black"; }
  function playerName(c) {
    if (mode === "two") { return colourName(c); }
    if (c === colour) { return mode === "online" ? "You (" + colourName(c) + ")" : "You"; }
    return mode === "online" ? "Opponent (" + colourName(c) + ")" : computerName();
  }

  function endText() {
    var loser = resigned || (ending(game) === "mate" ? game.turn() : "");
    if (loser) {
      var how = resigned ? (mode === "two" ? colourName(loser) + " resigned. " : loser === colour ? "You resigned. " : "Your opponent left or resigned. ") : "Checkmate. ";
      var winner = loser === "w" ? "b" : "w";
      if (mode === "two") { return how + colourName(winner) + " wins."; }
      if (winner === colour) { return resigned ? how + "You win!" : "Checkmate! You win."; }
      return how + (mode === "online" ? "Your opponent wins." : level === 11 ? "Deep Blue wins." : "The computer wins.");
    }
    switch (ending(game)) {
    case "stalemate": return "Stalemate. The game is a draw.";
    case "material": return "Draw: not enough pieces left to give checkmate.";
    case "threefold": return "Draw: the same position came up three times (threefold repetition).";
    case "fifty": return "Draw: fifty moves each with no capture or pawn move (fifty-move rule).";
    default: return "";
    }
  }

  function statusText() {
    if (!game) { return ""; }
    if (mode === "online") {
      if (lost) { return "Connection lost. Trying to reconnect..."; }
      if (!net) { return "Connecting..."; }
      if (over()) { return endText() + (net.again ? " Waiting for your opponent to accept the rematch." : net.asked ? " Your opponent wants a rematch." : ""); }
      if (!net.ready) { return "Waiting for the other player to join..."; }
      if (!net.online) { return "Your opponent is disconnected. They can rejoin."; }
    }
    if (over()) { return endText(); }
    if (failed) { return "Sorry, the chess engine had a problem. Your game is safe."; }
    if (note) { return note; }
    var check = game.inCheck() ? "Check! " : "";
    if (mode === "two") { return check + colourName(game.turn()) + " to move."; }
    if (game.turn() === colour) { return check + "Your move."; }
    return check + (mode === "online" ? "Your opponent's move." : (level === 11 ? "Deep Blue" : "The computer") + " is thinking...");
  }

  /* ---------- drawing ---------- */

  var board = Board.create($("board"), {
    legalMoves: function (square) {
      if (!yourTurn()) { return []; }
      var seen = {};
      return game.moves({ square: square, verbose: true }).filter(function (m) {
        var first = !seen[m.to];          // a promotion is listed once for each new piece
        seen[m.to] = true;
        return first;
      }).map(function (m) {
        return { to: m.to, capture: !!m.captured, promotion: !!m.promotion };
      });
    },
    onMove: function (from, to, promotion) {
      if (!yourTurn()) { render(false); return; }
      var move;
      try { move = game.move({ from: from, to: to, promotion: promotion || undefined }); }
      catch (e) { render(false); return; }
      failed = false;
      note = "";
      hinting = false;
      turn += 1;
      if (mode === "online" && !session.move(game.history().length - 1, from + to + (promotion || ""))) {
        game.undo();
        render(false);
        return;
      }
      moved(move);
      if (mode === "cpu" && !over()) { computerTurn(); }
      if (mode === "two") { handOver(); }
    }
  });

  function pieces(g) {
    var map = {};
    g.board().forEach(function (row) {
      row.forEach(function (p) {
        if (p) { map[p.square] = p.color + p.type.toUpperCase(); }
      });
    });
    return map;
  }

  function checkSquare(map) {
    if (!game.inCheck()) { return null; }
    var king = game.turn() + "K";
    return Object.keys(map).filter(function (square) { return map[square] === king; })[0] || null;
  }

  function drawBoard(animate) {
    var history = game.history({ verbose: true });
    var last = history[history.length - 1];
    var map = pieces(game);
    board.set(map, { lastMove: last ? { from: last.from, to: last.to } : null, check: checkSquare(map), animate: animate });
    board.setEnabled(yourTurn());
  }

  // setSide says which colour may be moved. setView only changes which way up the board is shown.
  function turnBoard() {
    board.setSide(mode === "two" && game ? game.turn() : colour);
    board.setView(view);
  }

  function drawPlayers() {
    var history = game.history({ verbose: true });
    var lead = 0;   // material on the board: positive when White is ahead
    game.board().forEach(function (row) {
      row.forEach(function (p) {
        if (p) { lead += (p.color === "w" ? 1 : -1) * VALUE[p.type]; }
      });
    });
    [["bottom", view], ["top", view === "w" ? "b" : "w"]].forEach(function (pair) {
      var who = pair[1];
      $(pair[0] + "name").textContent = playerName(who);
      var taken = history.filter(function (m) { return m.color === who && m.captured; })
        .map(function (m) { return (who === "w" ? "b" : "w") + m.captured.toUpperCase(); });
      taken.sort(function (a, b) { return VALUE[a[1].toLowerCase()] - VALUE[b[1].toLowerCase()]; });
      var box = $(pair[0] + "taken");
      box.innerHTML = taken.map(function (code) { return Board.pieceSVG(code); }).join("");
      var ahead = who === "w" ? lead : -lead;
      if (ahead > 0) {
        var extra = document.createElement("span");
        extra.className = "db-lead";
        extra.textContent = "+" + ahead;
        box.appendChild(extra);
      }
      if (taken.length) {
        box.setAttribute("role", "img");
        box.setAttribute("aria-label", "Taken: " + taken.map(function (c) { return NAME[c[1].toLowerCase()]; }).join(", ") +
          (ahead > 0 ? ". Ahead by " + ahead : ""));
      } else {
        box.removeAttribute("role");
        box.removeAttribute("aria-label");
      }
    });
  }

  function drawMoves() {
    var history = game.history({ verbose: true });
    var rows = [];
    history.forEach(function (m) {
      var number = Number(m.before.split(" ")[5]);
      if (m.color === "w" || !rows.length) { rows.push({ number: number, white: m.color === "w" ? m.san : "...", black: "" }); }
      if (m.color === "b") { rows[rows.length - 1].black = m.san; }
    });
    movesEl.textContent = "";
    if (rows.length) { movesEl.start = rows[0].number; }
    rows.forEach(function (row) {
      var li = document.createElement("li");
      [row.white, row.black].forEach(function (san) {
        var span = document.createElement("span");
        span.textContent = san;
        li.appendChild(span);
        li.appendChild(document.createTextNode(" "));
      });
      movesEl.appendChild(li);
    });
    caption.textContent = rows.map(function (row) {
      return row.number + ". " + row.white + (row.black ? " " + row.black : "");
    }).join(" ");
    showNewest();
  }

  // Scrolls the two moves boxes only, never the page.
  function showNewest() {
    movesEl.scrollTop = movesEl.scrollHeight;
    movesEl.parentNode.scrollTop = movesEl.parentNode.scrollHeight;
    caption.scrollLeft = caption.scrollWidth;
  }

  function drawLevel() {
    var elo = Engine.LEVELS[level].elo;
    var text = elo === null ? "" : "Rating about " + elo + ".";
    if (level === 0) { text += " Makes plenty of mistakes."; }
    if (level === 11) { text += " Our estimate of Deep Blue\u2019s strength in 1997."; }
    if (level === 20) { text = "Full strength. Far stronger than any human."; }
    slider.value = level;
    levelOut.textContent = level;
    levelNote.textContent = text;
    $("easier").disabled = level === 0;
    $("harder").disabled = level === 20;
    $("reset").disabled = level === Engine.DEFAULT_LEVEL;
  }

  function button(text, primary, run) {
    var b = document.createElement("button");
    b.type = "button";
    b.className = "quiz-button db-btn" + (primary ? "" : " pdf-secondary");
    b.textContent = text;
    b.addEventListener("click", run);
    ask.appendChild(document.createTextNode(" "));
    ask.appendChild(b);
    return b;
  }

  // The area under the status line: resign question, try again, or new game.
  var asking = "";
  function drawAsk() {
    var want = !game ? "" : leaving ? "leave" : over() ? (mode === "online" ? "online-over" : "over") : confirming ? "resign" : failed ? "failed" : "";
    if (want === asking) { return; }
    asking = want;
    ask.textContent = "";
    ask.hidden = !want;
    if (want === "over") { button("New game", true, openMenu); }
    if (want === "online-over") {
      button("Rematch (swap colours)", true, function () { session.again(); });
      button("New game", false, openMenu);
    }
    if (want === "leave") {
      var question = document.createElement("p");
      question.textContent = "Leave this game? It counts as resigning.";
      ask.appendChild(question);
      button("Yes, leave", false, openMenu);
      button("Keep playing", true, function () { leaving = false; drawStatus(); });
    }
    if (want === "failed") { button("Try again", true, tryAgain); }
    if (want === "resign") {
      var label = document.createElement("p");
      label.textContent = "Resign this game?";
      ask.appendChild(label);
      button("Yes, resign", false, resign);
      button("Keep playing", true, stopConfirm);
    }
  }

  function drawStatus() {
    var text = statusText();
    if (statusEl.textContent !== text) { statusEl.textContent = text; }   // screen readers hear each change once
    drawAsk();
    undoBtn.disabled = !hasYourMove();
    hintBtn.disabled = !yourTurn() || hinting || failed;
    hintBtn.hidden = mode !== "cpu";
    undoBtn.hidden = mode === "online";
    resignBtn.disabled = !game || over() || (mode === "online" && !(net && net.ready));
    $("codebox").hidden = !(mode === "online" && session && net && !net.ready);
    newBtn.disabled = menuBtn.disabled = inMenu;
  }

  function render(animate) {
    if (!game) { drawStatus(); return; }
    drawBoard(animate);
    drawPlayers();
    drawMoves();
    drawStatus();
  }

  /* ---------- sound ---------- */

  var audio = null;

  // Browsers only allow sound after the player has clicked or pressed a key.
  function wake() {
    var Context = window.AudioContext || window.webkitAudioContext;
    if (!soundOn || !Context) { return; }
    try {
      if (!audio) { audio = new Context(); }
      if (audio.state === "suspended") { audio.resume(); }
    } catch (e) { audio = null; }
  }

  // One soft note that dies away quickly.
  function tone(start, pitch, length, loud, shape) {
    var osc = audio.createOscillator(), gain = audio.createGain(), t = audio.currentTime + start;
    osc.type = shape || "sine";
    osc.frequency.setValueAtTime(pitch, t);
    gain.gain.setValueAtTime(loud, t);
    gain.gain.exponentialRampToValueAtTime(0.001, t + length);
    osc.connect(gain);
    gain.connect(audio.destination);
    osc.start(t);
    osc.stop(t + length);
  }

  // Wood on wood: a tiny burst of filtered noise with a low knock under it.
  function knock(start, loud) {
    var size = Math.floor(audio.sampleRate * 0.04);
    var buffer = audio.createBuffer(1, size, audio.sampleRate);
    var data = buffer.getChannelData(0);
    for (var i = 0; i < size; i++) { data[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / size, 4); }
    var source = audio.createBufferSource(), filter = audio.createBiquadFilter(), gain = audio.createGain();
    source.buffer = buffer;
    filter.type = "bandpass";
    filter.frequency.value = 1600;
    gain.gain.value = loud;
    source.connect(filter);
    filter.connect(gain);
    gain.connect(audio.destination);
    source.start(audio.currentTime + start);
    tone(start, 190, 0.07, loud * 0.3);
  }

  function play(kind) {
    if (!soundOn || !audio) { return; }
    try {
      if (kind === "end") {
        knock(0, 0.5);
        [392, 494, 587].forEach(function (pitch, i) { tone(0.12 + i * 0.14, pitch, 0.35, 0.09, "triangle"); });
      } else if (kind === "check") {
        knock(0, 0.5);
        tone(0.08, 880, 0.2, 0.09, "triangle");
      } else if (kind === "capture") {
        knock(0, 0.8);
        knock(0.07, 0.5);
      } else {
        knock(0, 0.5);
      }
    } catch (e) { /* no sound is not a problem */ }
  }

  /* ---------- turns ---------- */

  // After any move, by you or the computer.
  function moved(move) {
    if (over()) { confirming = false; }
    save();
    render(true);
    play(over() ? "end" : game.inCheck() ? "check" : move.captured ? "capture" : "move");
  }

  // Forget any answer we are still waiting for.
  function stopThinking() {
    turn += 1;
    thinking = false;
    hinting = false;
    note = "";
    clearTimeout(replyTimer);
    if (engine) { engine.cancel(); }
    board.clearHint();
  }

  function getEngine() {
    if (!engine) {
      engine = Engine.create({
        base: "../js/vendor/stockfish/",
        onError: function () {
          turn += 1;
          thinking = false;
          hinting = false;
          note = "";
          failed = true;
          drawStatus();
        }
      });
    }
    return engine;
  }

  function computerTurn() {
    var mine = ++turn;
    var asked = Date.now();
    thinking = true;
    drawStatus();
    getEngine().move(game.fen(), level, function (uci) {
      if (mine !== turn) { return; }
      replyTimer = setTimeout(function () {
        if (mine !== turn) { return; }
        thinking = false;
        var move;
        try { move = game.move({ from: uci.slice(0, 2), to: uci.slice(2, 4), promotion: uci.charAt(4) || undefined }); }
        catch (e) { failed = true; drawStatus(); return; }
        note = "";
        moved(move);
      }, Math.max(0, WAIT - (Date.now() - asked)));
    });
  }

  // One device, two players: after a move, the other colour may move, and the board can turn to face them.
  function handOver() {
    board.setSide(game.turn());
    board.setView(view);
    clearTimeout(replyTimer);
    if (auto && !over()) {
      replyTimer = setTimeout(function () {
        view = game.turn();
        board.setView(view);
        drawBoard(false);
        drawPlayers();
        save();
      }, 700);
    }
    drawBoard(false);
  }

  /* ---------- two devices ---------- */

  function fromServer(state) {
    var fresh = !net, rematch = !!net && state.round !== net.round;
    var replay = new window.ChessJS.Chess(), move = null;
    try {
      state.moves.forEach(function (uci) { move = replay.move({ from: uci.slice(0, 2), to: uci.slice(2, 4), promotion: uci.charAt(4) || undefined }); });
    } catch (e) {
      session.leave();
      gone("broken");
      return;
    }
    var added = state.moves.length - (game ? game.history().length : 0);
    var newResign = !!state.resigned && !resigned;
    net = state;
    lost = false;
    game = replay;
    resigned = state.resigned || false;
    if (fresh || rematch || colour !== state.colour) { colour = view = state.colour; }
    if (over()) { confirming = leaving = false; }
    turnBoard();
    render(added === 1);
    if (added === 1 && move) { if (move.color !== colour) { play(over() ? "end" : game.inCheck() ? "check" : move.captured ? "capture" : "move"); } }
    else if (newResign) { play("end"); }
  }

  function gone(why) {
    session = null;
    net = null;
    game = null;
    showMenu();
    $("menumsg").textContent = why === "full" ? "That game already has two players."
      : why === "moved" ? "This game is now open somewhere else."
      : why === "network" ? "Could not reach the game server. Check your internet connection."
      : why === "broken" ? "Something went wrong with that game. Please start a new one."
      : "No game found with that code. It may have finished.";
  }

  function connect(code, token) {
    mode = "online";
    modeRadio("online").checked = true;
    net = null;
    lost = false;
    game = new window.ChessJS.Chess();
    resigned = failed = confirming = leaving = false;
    session = Online.connect(code, token, {
      state: fromServer,
      lost: function () { lost = true; board.setEnabled(false); drawStatus(); },
      gone: gone
    });
    $("codeout").textContent = code;
    showGame();
  }

  function createOnline() {
    var message = $("menumsg");
    message.textContent = "Making a game...";
    startBtn.disabled = true;
    Online.create(chosenColour(), function (code, token) {
      startBtn.disabled = false;
      if (!code) { message.textContent = "Could not make a game just now. Please try again in a minute."; return; }
      message.textContent = "";
      if (inMenu && mode === "online") { connect(code, token); }
    });
  }

  function tryAgain() {
    failed = false;
    if (game.turn() !== colour) { computerTurn(); } else { drawStatus(); }
  }

  function hint() {
    if (!yourTurn() || hinting) { return; }
    var mine = ++turn;
    hinting = true;
    note = "Looking for a hint...";
    drawStatus();
    getEngine().hint(game.fen(), function (uci) {
      if (mine !== turn) { return; }
      hinting = false;
      var from = uci.slice(0, 2), to = uci.slice(2, 4), piece = game.get(from);
      note = "Hint: " + (piece ? NAME[piece.type] : "piece") + " " + from + " to " + to +
        (uci.charAt(4) ? ", and make a " + NAME[uci.charAt(4)] : "") + ".";
      board.hint(from, to);
      drawStatus();
    });
  }

  // Back to your previous turn.
  function undo() {
    if (!hasYourMove()) { return; }
    stopThinking();
    resigned = false;
    failed = false;
    confirming = false;
    var move;
    if (mode === "two") {
      game.undo();
      board.setSide(game.turn());
      if (auto) { view = game.turn(); }
      board.setView(view);
    } else {
      do { move = game.undo(); } while (move && move.color !== colour);
    }
    save();
    render(false);
    play("move");
  }

  function stopConfirm() {
    confirming = false;
    drawStatus();
    resignBtn.focus({ preventScroll: true });
  }

  function resign() {
    if (!game || over()) { return; }
    stopThinking();
    confirming = false;
    failed = false;
    if (mode === "online") { session.resign(); drawStatus(); return; }
    resigned = mode === "two" ? game.turn() : colour;
    save();
    render(false);
    play("end");
  }

  /* ---------- menu and new games ---------- */

  function sideRadio(value) { return colourBox.querySelector('input[value="' + value + '"]'); }

  function chosenColour() {
    var input = colourBox.querySelector("input:checked");
    var value = input ? input.value : "w";
    if (value === "r") { return Math.random() < 0.5 ? "w" : "b"; }
    return value;
  }

  function modeRadio(value) { return menu.querySelector('input[name="db-mode"][value="' + value + '"]'); }

  // Shows only the settings the chosen kind of game needs.
  function drawMode() {
    levelBox.hidden = mode !== "cpu";
    colourBox.hidden = mode === "two";
    $("autobox").hidden = mode !== "two";
    $("join").hidden = mode !== "online";
    startBtn.textContent = mode === "online" ? "Create a join code" : "Start game";
    $("menumsg").textContent = "";
  }

  function showMenu() {
    inMenu = true;
    var box = $("menuoptions");
    box.appendChild(levelBox);
    box.appendChild(colourBox);
    drawMode();
    menu.hidden = false;
    main.hidden = true;
    continueBtn.hidden = !((game && !over() && game.history().length) || savedGame());
    drawStatus();
  }

  function openMenu() {
    if (inMenu) { return; }
    if (session && net && net.ready && !over() && !leaving) { leaving = true; drawStatus(); ask.lastChild.focus({ preventScroll: true }); return; }
    stopThinking();
    confirming = leaving = false;
    save();
    if (session) {
      session.leave();
      session = net = game = null;
      resigned = false;
    }
    showMenu();
    startBtn.focus({ preventScroll: true });
    bringIntoView();
  }

  // Shows the board for the game in memory and carries on.
  function showGame() {
    inMenu = false;
    side.insertBefore(levelBox, movesBox);
    side.insertBefore(colourBox, movesBox);
    levelBox.hidden = colourBox.hidden = mode !== "cpu";
    menu.hidden = true;
    main.hidden = false;
    turnBoard();
    render(false);
    showNewest();   // the boxes can only scroll once they are on screen
    if (mode === "cpu" && !over() && game.turn() !== colour) { computerTurn(); }
    var square = $("board").querySelector('[tabindex="0"]');
    if (square) { square.focus({ preventScroll: true }); }
    bringIntoView();
  }

  // Start, Continue and Menu put the top of the game at the top of the screen. Only runs after a press, never on page load.
  function bringIntoView() {
    if (root.classList.contains("db--full")) { root.scrollTop = 0; return; }
    root.scrollIntoView({ block: "start" });
  }

  function newGame(yours) {
    stopThinking();
    game = new window.ChessJS.Chess();
    colour = view = mode === "two" ? "w" : yours;
    resigned = failed = confirming = false;
    write(SAVE, null);
    if (engine) { engine.newGame(); }
    showGame();
  }

  function continueGame() {
    if (!game || over() || !game.history().length) {
      var data = savedGame();
      if (!data) { continueBtn.hidden = true; return; }
      game = data.game;
      colour = data.colour;
      view = data.view;
      resigned = false;
      mode = data.mode;
    }
    modeRadio(mode).checked = true;
    failed = false;
    sideRadio(colour).checked = true;
    showGame();
    save();
  }

  function setLevel(n) {
    level = Math.max(0, Math.min(20, n));
    drawLevel();
    savePrefs();
    if (game) {
      drawPlayers();
      drawStatus();
      if (!over()) { save(); }
    } else {
      var data = read(SAVE);
      if (data && savedGame()) { data.level = level; write(SAVE, data); }
    }
  }

  /* ---------- full screen (as in the Game Vault) ---------- */

  function setFull(on) {
    root.classList.toggle("db--full", on);
    document.documentElement.classList.toggle("gv-lock", on);
    fullBtn.innerHTML = on ? "&#10005; Exit full screen" : "&#9974; Full screen";
    fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
    if (on && root.requestFullscreen) { root.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
    if (!on && document.fullscreenElement && document.exitFullscreen) { document.exitFullscreen().catch(function () {}); }
    if (game) { showNewest(); }
  }

  /* ---------- buttons ---------- */

  root.addEventListener("pointerdown", wake, true);
  root.addEventListener("keydown", wake, true);
  root.addEventListener("click", wake, true);

  startBtn.addEventListener("click", function () {
    if (mode === "online") { createOnline(); } else { newGame(chosenColour()); }
  });
  menu.addEventListener("change", function (event) {
    if (event.target.name !== "db-mode") { return; }
    mode = event.target.value;
    game = null;   // the saved game, if there is one, is read again by Continue
    drawMode();
    continueBtn.hidden = mode === "online" || !savedGame();
  });
  $("auto").addEventListener("change", function () { auto = $("auto").checked; savePrefs(); });
  $("join").addEventListener("submit", function (event) {
    event.preventDefault();
    var code = $("code").value.replace(/\s/g, "");
    if (!/^\d{6}$/.test(code)) { $("menumsg").textContent = "Type the 6 digit code."; return; }
    wake();
    connect(code);
  });
  $("copy").addEventListener("click", function () {
    var link = location.origin + location.pathname + "?join=" + session.code;
    var copied = navigator.clipboard ? navigator.clipboard.writeText(link) : Promise.reject();
    copied.then(function () { $("copy").textContent = "Link copied"; }, function () { window.prompt("Copy this link", link); });
  });
  continueBtn.addEventListener("click", continueGame);
  menuBtn.addEventListener("click", openMenu);
  newBtn.addEventListener("click", openMenu);

  slider.addEventListener("input", function () { setLevel(Number(slider.value)); });
  $("easier").addEventListener("click", function () { setLevel(level - 1); });
  $("harder").addEventListener("click", function () { setLevel(level + 1); });
  $("reset").addEventListener("click", function () { setLevel(Engine.DEFAULT_LEVEL); });

  // Before your first move a new colour starts at once. Later it waits for the next game.
  colourBox.addEventListener("change", function () {
    if (inMenu || !game || mode !== "cpu") { return; }
    if (!hasYourMove() && !over()) { newGame(chosenColour()); return; }
    note = "Your new colour starts with your next game.";
    drawStatus();
  });

  undoBtn.addEventListener("click", undo);
  hintBtn.addEventListener("click", hint);
  flipBtn.addEventListener("click", function () {
    if (!game) { return; }
    view = view === "w" ? "b" : "w";
    turnBoard();
    drawBoard(false);
    drawPlayers();
    save();
  });
  resignBtn.addEventListener("click", function () {
    if (!game || over()) { return; }
    confirming = true;
    drawStatus();
    ask.lastChild.focus({ preventScroll: true });
  });
  soundBtn.addEventListener("click", function () {
    soundOn = !soundOn;
    drawSound();
    savePrefs();
    if (soundOn) { wake(); play("move"); }
  });
  function drawSound() {
    soundBtn.textContent = soundOn ? "Sound: on" : "Sound: off";
    soundBtn.setAttribute("aria-pressed", soundOn ? "true" : "false");
  }

  fullBtn.setAttribute("aria-pressed", "false");
  fullBtn.addEventListener("click", function () { setFull(!root.classList.contains("db--full")); });
  document.addEventListener("fullscreenchange", function () {
    if (!document.fullscreenElement && root.classList.contains("db--full")) { setFull(false); }   // Esc left the browser's full screen
  });
  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape" || event.defaultPrevented) { return; }
    if (confirming) { stopConfirm(); }
    else if (root.classList.contains("db--full") && !document.fullscreenElement) { setFull(false); }
  });

  /* ---------- start ---------- */

  var prefs = read(PREFS);
  if (prefs && isLevel(prefs.level)) { level = prefs.level; }
  if (prefs && prefs.sound === false) { soundOn = false; }
  var saved = savedGame();
  if (saved) {
    level = saved.level;
    sideRadio(saved.colour).checked = true;
  }
  if (prefs && prefs.auto) { auto = true; }
  $("auto").checked = auto;
  drawLevel();
  drawSound();

  var last = new window.ChessJS.Chess(LAST_GAME);
  Board.create($("lastboard"), {
    readOnly: true,
    label: "The final position of game 6. White has just moved a pawn from c2 to c4."
  }).set(pieces(last), { lastMove: { from: "c2", to: "c4" }, check: null, animate: false });

  showMenu();
  root.hidden = false;

  // A reload rejoins a two device game. An invite link fills in the code, ready to press Join.
  var seat = Online && Online.saved();
  var invite = /[?&]join=(\d{6})/.exec(location.search);
  if (seat && (!invite || invite[1] === seat.code)) {
    connect(seat.code, seat.token);
  } else if (invite) {
    mode = "online";
    modeRadio("online").checked = true;
    drawMode();
    $("code").value = invite[1];
    continueBtn.hidden = true;
    $("menumsg").textContent = "You have been invited to a game. Press Join game.";
  }
}());
