/* Game Vault player: runs a text adventure (js/colossal-cave.js or js/zork-1.js) inside the page.
   data-gv on the player names the game's engine (default ColossalCave), data-save the localStorage key for its saved game,
   and data-join="off" stops the joining of wrapped lines (for games that do not wrap their own text, such as Zork).
   The game engine asks this file for two things: somewhere to print text (print) and the next line the player types
   (readline). It also asks for a place to keep a saved game (saveState and loadState: this browser's localStorage).
   Everything runs in the browser; nothing is sent anywhere. */
(function () {
  "use strict";

  var root = document.querySelector("[data-gv]");
  if (!root) { return; }
  var engine = window[root.getAttribute("data-gv") || "ColossalCave"];
  if (!engine) {
    var warn = document.createElement("p");
    warn.className = "tool-noscript";
    warn.textContent = "The game could not be loaded. Reload the page, or try another browser.";
    root.parentNode.insertBefore(warn, root);
    return;
  }

  var SAVE_KEY = root.getAttribute("data-save") || "computelounge-colossal-cave-save";
  var JOIN = root.getAttribute("data-join") !== "off";
  var MAX_LINES = 1500;          // the oldest lines are dropped after this many, so a long game stays fast
  var MIN_WRAPPED = 52;          // a line at least this long that is followed by more text was wrapped by the game

  var screen = root.querySelector("[data-screen]");
  var form = root.querySelector("[data-form]");
  var input = root.querySelector("[data-input]");
  var sendBtn = root.querySelector("[data-send]");
  var fullBtn = root.querySelector("[data-full]");
  var restartBtn = root.querySelector("[data-restart]");
  var note = root.querySelector("[data-note]");
  var statusEl = root.querySelector("[data-status]");   // optional status line: place, score and moves (Zork)
  var art = root.querySelector("[data-art]");             // optional picture: an SVG with one <g data-scene> per scene
  var scenes = art ? art.querySelectorAll("[data-scene]") : [];
  var game = null;                                        // the running game (Colossal Cave offers game.state().loc)
  var chips = root.querySelectorAll("[data-cmd]");

  var generation = 0;            // goes up on every new game, so a game that was left behind can no longer print
  var waiting = null;            // the function that hands the typed line to the game, while the game is waiting
  var history = [];              // commands typed in this game
  var historyAt = 0;
  var lineEl = null;             // the line being written
  var lineText = "";
  var lastEl = null;             // the last finished line, which the next line may join (see addLine)
  var lastText = "";
  var lineCount = 0;
  var stick = true;              // keep the screen scrolled to the bottom while the player has not scrolled up

  function say(message) { note.textContent = message || ""; }

  // ---------- Printing ----------
  // The game prints in pieces and ends each line with a new-line character. The game wraps its own text at about
  // 70 characters; we join those lines back into paragraphs so the browser can wrap them to the width of the screen.

  function newLine(text, className) {
    var el = document.createElement("div");
    el.className = "gv-line" + (className ? " " + className : "");
    el.textContent = text;
    screen.appendChild(el);
    lineCount += 1;
    if (lineCount > MAX_LINES) {
      screen.removeChild(screen.firstChild);
      lineCount -= 1;
    }
    return el;
  }

  function addLine(text) {
    if (text === "") {
      lastEl = null; lastText = "";
      newLine("", "gv-blank");
      return;
    }
    if (text.slice(0, 2) === "> ") {                       // the command the player typed, echoed by the game
      lastEl = null; lastText = "";
      newLine(text, "gv-cmd");
      return;
    }
    var continues = JOIN && lastEl && lastText.length >= MIN_WRAPPED && !/[:]$/.test(lastText) && !/^\s/.test(text);
    if (continues) {
      lastText += " " + text;
      lastEl.textContent = lastText;
      return;
    }
    lastEl = newLine(text);
    lastText = text;
  }

  function print(chunk) {
    var parts = String(chunk).split("\n");
    for (var i = 0; i < parts.length; i++) {
      lineText += parts[i];
      if (i < parts.length - 1) {
        addLine(lineText);
        lineText = "";
      }
    }
    if (stick) { screen.scrollTop = screen.scrollHeight; }
  }

  screen.addEventListener("scroll", function () {
    stick = screen.scrollHeight - screen.scrollTop - screen.clientHeight < 40;
  });

  // ---------- Input ----------

  function setInputEnabled(on) {
    input.disabled = !on;
    sendBtn.disabled = !on;
    for (var i = 0; i < chips.length; i++) { chips[i].disabled = !on; }
  }

  function submit(text) {
    if (!waiting) { return; }
    var send = waiting;
    waiting = null;
    var line = text.replace(/\s+/g, " ").trim();
    if (line && history[history.length - 1] !== line) { history.push(line); }
    historyAt = history.length;
    input.value = "";
    stick = true;
    send(line);
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    if (!waiting) { return; }
    var text = input.value;
    if (text.trim() === "") { say("Type a command first, such as: look"); return; }
    say("");
    submit(text);
  });

  input.addEventListener("keydown", function (event) {
    if (event.key === "ArrowUp" && history.length) {
      event.preventDefault();
      historyAt = Math.max(0, historyAt - 1);
      input.value = history[historyAt] || "";
    } else if (event.key === "ArrowDown" && history.length) {
      event.preventDefault();
      historyAt = Math.min(history.length, historyAt + 1);
      input.value = history[historyAt] || "";
    }
  });

  Array.prototype.forEach.call(chips, function (chip) {
    chip.addEventListener("click", function () {
      if (!waiting) { return; }
      say("");
      submit(chip.getAttribute("data-cmd"));
      if (!isTouch()) { input.focus(); }
    });
  });

  function isTouch() {
    return window.matchMedia && window.matchMedia("(pointer: coarse)").matches;
  }

  // ---------- Saved game (this browser only) ----------

  function saveState(text) {
    try {
      window.localStorage.setItem(SAVE_KEY, text);
      return true;
    } catch (err) {
      return false;
    }
  }

  function loadState() {
    try {
      return window.localStorage.getItem(SAVE_KEY);
    } catch (err) {
      return null;
    }
  }

  // ---------- Starting and finishing a game ----------

  function start() {
    generation += 1;
    var mine = generation;
    waiting = null;
    screen.textContent = "";
    lineCount = 0; lineEl = null; lineText = ""; lastEl = null; lastText = "";
    history = []; historyAt = 0; stick = true;
    say("");
    setInputEnabled(true);

    var io = {
      print: function (text) { if (mine === generation) { print(text); } },
      readline: function () {
        return new Promise(function (resolve) {
          if (mine !== generation) { return; }               // a game that was left behind just stops
          showScene(game && game.state ? String(game.state().loc) : lastPlace);
          waiting = resolve;
          setInputEnabled(true);
          if (!isTouch() || document.activeElement === input) { input.focus({ preventScroll: true }); }
        });
      },
      saveState: saveState,
      loadState: loadState,
      status: function (place, score, moves) {
        lastPlace = place;
        if (mine !== generation || !statusEl) { return; }
        statusEl.children[0].textContent = place;
        statusEl.children[1].textContent = "Score " + score + " \u00b7 Moves " + moves;
      }
    };

    if (statusEl) { statusEl.children[0].textContent = ""; statusEl.children[1].textContent = ""; }
    lastPlace = "";
    game = engine.createGame(io, {});
    game.run().then(function (reason) {
      if (mine !== generation) { return; }
      waiting = null;
      setInputEnabled(false);
      if (reason === "suspended") {
        say("Your game is saved in this browser. Press New game, then type resume to carry on.");
      } else {
        say("The game is over. Press New game to play again.");
      }
      restartBtn.focus();
    }, function (err) {
      if (mine !== generation) { return; }
      setInputEnabled(false);
      say("Sorry, something went wrong in the game. Press New game to start again.");
      if (window.console) { window.console.error(err); }
    });
  }

  restartBtn.addEventListener("click", function () {
    if (waiting && history.length > 2) {
      window.siteConfirm({ title: "Start a new game?", message: "Your current game will be lost unless you saved it.", confirmText: "Yes, start a new game" })
        .then(function (ok) { if (ok) { start(); } });
      return;
    }
    start();
  });

  // ---------- Picture ----------
  // Each scene lists the places it shows: data-locs (Colossal Cave location numbers, space separated) or
  // data-places (room names, separated by |). The scene marked data-default is shown everywhere else.
  // The SVG's label is set from the scene's data-alt, so screen readers hear what the picture shows.

  var lastPlace = "";
  var currentScene = null;

  function showScene(where) {
    if (!art) { return; }
    var pick = null, fallback = null;
    for (var i = 0; i < scenes.length; i++) {
      var sc = scenes[i];
      if (sc.hasAttribute("data-default")) { fallback = sc; }
      var locs = (sc.getAttribute("data-locs") || "").split(" ");
      var places = (sc.getAttribute("data-places") || "").split("|");
      if (where && (locs.indexOf(where) > -1 || places.indexOf(where) > -1)) { pick = sc; }
    }
    pick = pick || fallback || scenes[0];
    if (!pick || pick === currentScene) { return; }
    for (var j = 0; j < scenes.length; j++) { scenes[j].style.display = scenes[j] === pick ? "" : "none"; }
    art.setAttribute("aria-label", pick.getAttribute("data-alt") || "");
    currentScene = pick;
  }

  // ---------- Screen colours and the picture setting (shared by every game, kept in this browser) ----------
  // Every preset passes the WCAG AA contrast ratio (4.5 to 1) for the text and for the typed commands.

  var PREF_KEY = "computelounge-game-colours";
  var PRESETS = {
    pc:    { bg: "#000000", text: "#ffffff", cmd: "#ffff55" },
    cream: { bg: "#141414", text: "#efe3c2", cmd: "#f2b950" },
    green: { bg: "#001a00", text: "#33ff66", cmd: "#ccffcc" },
    amber: { bg: "#1a0e00", text: "#ffb000", cmd: "#ffe0a0" },
    blue:  { bg: "#0000aa", text: "#ffffff", cmd: "#ffff55" },
    paper: { bg: "#f5efdc", text: "#1f1a14", cmd: "#7a3e00" }
  };
  var colourSel = root.querySelector("[data-colours]");
  var ownBox = root.querySelector("[data-own]");
  var ownText = root.querySelector("[data-own-text]");
  var ownBg = root.querySelector("[data-own-bg]");
  var picBox = root.querySelector("[data-show-pic]");
  var warn = root.querySelector("[data-warn]");

  function readPrefs() {
    try { return JSON.parse(window.localStorage.getItem(PREF_KEY)) || {}; } catch (err) { return {}; }
  }
  function writePrefs(prefs) {
    try { window.localStorage.setItem(PREF_KEY, JSON.stringify(prefs)); } catch (err) { /* this browser keeps nothing */ }
  }

  function luminance(hex) {
    var n = parseInt(hex.slice(1), 16), rgb = [(n >> 16) & 255, (n >> 8) & 255, n & 255];
    var l = rgb.map(function (c) { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); });
    return 0.2126 * l[0] + 0.7152 * l[1] + 0.0722 * l[2];
  }
  function contrast(a, b) {
    var x = luminance(a), y = luminance(b);
    return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
  }

  function applyColours() {
    var choice = colourSel.value, set = PRESETS[choice];
    if (choice === "own") { set = { bg: ownBg.value, text: ownText.value, cmd: ownText.value }; }
    ownBox.hidden = choice !== "own";
    ["bg", "text", "cmd"].forEach(function (k) {
      if (set) { root.style.setProperty("--gv-" + k, set[k]); } else { root.style.removeProperty("--gv-" + k); }
    });
    var ratio = set ? contrast(set.text, set.bg) : 21;
    warn.textContent = ratio < 4.5
      ? "These colours are hard to read (contrast " + ratio.toFixed(1) + " to 1). Try a lighter text or a darker background: 4.5 to 1 or more is best."
      : "";
  }

  function savePrefs() {
    writePrefs({ colours: colourSel.value, text: ownText.value, bg: ownBg.value, picture: picBox.checked });
  }

  function initSettings() {
    if (!colourSel) { return; }
    var prefs = readPrefs();
    if (prefs.colours && colourSel.querySelector('option[value="' + prefs.colours + '"]')) { colourSel.value = prefs.colours; }
    if (/^#[0-9a-f]{6}$/i.test(prefs.text || "")) { ownText.value = prefs.text; }
    if (/^#[0-9a-f]{6}$/i.test(prefs.bg || "")) { ownBg.value = prefs.bg; }
    if (prefs.picture === false) { picBox.checked = false; }
    applyColours();
    root.classList.toggle("gv--nopic", !picBox.checked);
    colourSel.addEventListener("change", function () { applyColours(); savePrefs(); });
    ownText.addEventListener("input", function () { applyColours(); savePrefs(); });
    ownBg.addEventListener("input", function () { applyColours(); savePrefs(); });
    picBox.addEventListener("change", function () { root.classList.toggle("gv--nopic", !picBox.checked); savePrefs(); });
  }

  // ---------- Full screen ----------
  // The player fills the screen. The browser's own full screen is used where it works; otherwise the page is covered by the player
  // (the same idea as the code editors on this site), and Esc leaves it either way.

  function setFull(on) {
    root.classList.toggle("gv--full", on);
    document.documentElement.classList.toggle("gv-lock", on);
    fullBtn.innerHTML = on ? "&#10005; Exit full screen" : "&#9974; Full screen";
    fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
    if (on && root.requestFullscreen) { root.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
    if (!on && document.fullscreenElement && document.exitFullscreen) { document.exitFullscreen().catch(function () {}); }
    if (stick) { screen.scrollTop = screen.scrollHeight; }
    if (!isTouch()) { input.focus({ preventScroll: true }); }
  }

  fullBtn.setAttribute("aria-pressed", "false");
  fullBtn.addEventListener("click", function () { setFull(!root.classList.contains("gv--full")); });
  document.addEventListener("fullscreenchange", function () {
    if (!document.fullscreenElement && root.classList.contains("gv--full")) { setFull(false); }   // Esc left the browser's full screen
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && root.classList.contains("gv--full") && !document.fullscreenElement) { setFull(false); }
  });

  initSettings();
  showScene("");
  root.hidden = false;
  start();
})();
