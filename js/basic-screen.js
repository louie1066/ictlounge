/* The BASIC course (/basic-course/): shows a BASIC program on the page. window.BasicScreen. Needs js/basic-run.js first.
   Styles are in css/basic-course.css.

   BasicScreen.mount(box, options) builds, inside the element box: the picture, a Play button, on-screen buttons for phones, an answer
   box for INPUT, and Stop / Sound / Full screen. It returns {run(text), type(line), settle(text, answers), stop(), machine}.
   options: program  the BASIC program as text
            name     used for the saved best score ("computelounge-basic-<name>-...")
            label    what the picture shows, for screen readers
            pad      true: show left, right and fire buttons on touch screens (keys o, p and space)
            poster   run this many frames first, in silence, so the picture behind the Play button is the title screen
            onStop   called when a program ends: (why, error)
            loading  show a short tape loading screen, like a 48K computer's, before the program starts: the name to show, such as "My program"
            embed    true: the screen of a lesson editor (js/basic-course.js), which has its own Run and Full screen buttons

   Parts of this file: 1. sound  2. building the page parts  3. picture and clock  3b. loading screen  4. keys and touch  5. buttons and full screen */
(function () {
  "use strict";

  var SIDE = 8, W = 256 + SIDE * 2, H = 192 + SIDE * 2;            // the picture, with its border, in dots
  var steady = window.matchMedia("(prefers-reduced-motion: reduce)");

  /* ---------- 1. Sound: a beeper that plays one note after another ---------- */

  var audio = null, soundOn = true;
  try { soundOn = localStorage.getItem("computelounge-basic-sound") !== "off"; } catch (e) { /* no storage: sound starts on */ }

  function wakeSound() {                                            // browsers allow sound only after a tap or a key
    var A = window.AudioContext || window.webkitAudioContext;
    if (!A) { return; }
    try {
      if (!audio) { audio = { ctx: new A(), next: 0 }; audio.out = audio.ctx.createGain(); audio.out.gain.value = 0.12; audio.out.connect(audio.ctx.destination); }
      if (audio.ctx.state !== "running") { audio.ctx.resume(); }
    } catch (e) { audio = null; }
  }
  function beep(secs, freq) {
    if (!audio || !soundOn || secs <= 0 || audio.ctx.state !== "running") { return; }
    var t = Math.max(audio.ctx.currentTime + 0.01, audio.next), o = audio.ctx.createOscillator(), g = audio.ctx.createGain();
    if (t > audio.ctx.currentTime + 0.25) { return; }               // never fall behind the picture
    o.type = "square"; o.frequency.value = freq;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(1, t + 0.002);
    g.gain.setValueAtTime(1, t + Math.max(0.002, secs - 0.004)); g.gain.linearRampToValueAtTime(0, t + secs);
    o.connect(g); g.connect(audio.out); o.start(t); o.stop(t + secs + 0.01);
    o.onended = function () { o.disconnect(); g.disconnect(); };
    audio.next = t + secs; audio.last = g;
  }
  function hush() { if (audio && audio.last) { try { audio.last.gain.cancelScheduledValues(0); audio.last.gain.value = 0; } catch (e) { /* already over */ } audio.next = 0; } }

  /* ---------- 2. The page parts ---------- */

  var ICONS = {
    play: '<path d="M8 5l11 7-11 7z"/>', stop: '<path d="M6 6h12v12H6z"/>',
    sound: '<path d="M4 9v6h4l5 4V5L8 9z"/><path class="line" d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/>',
    mute: '<path d="M4 9v6h4l5 4V5L8 9z"/><path class="line" d="M17 9.5l5 5M22 9.5l-5 5"/>',
    full: '<path class="line" d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>', small: '<path class="line" d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/>',
    left: '<path d="M16 5v14L6 12z"/>', right: '<path d="M8 5v14l10-7z"/>'
  };
  function icon(n) { return '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + ICONS[n] + "</svg>"; }
  function el(tag, cls, html) { var e = document.createElement(tag); e.className = cls; if (html) { e.innerHTML = html; } return e; }
  function button(cls, ic, text) { var b = el("button", cls, icon(ic) + "<span>" + text + "</span>"); b.type = "button"; return b; }
  function relabel(b, ic, text) { b.innerHTML = icon(ic) + "<span>" + text + "</span>"; }

  function mount(box, opt) {
    opt = opt || {};
    var name = "computelounge-basic-" + (opt.name || "program") + "-";
    var quiet = true;
    var machine = new window.BasicRun.Machine({
      beep: function (secs, freq) { if (!quiet) { beep(secs, freq); } },
      store: {
        get: function (k) { try { return localStorage.getItem(name + k); } catch (e) { return null; } },
        set: function (k, v) { try { localStorage.setItem(name + k, v); } catch (e) { /* no storage: the score lasts until the page closes */ } }
      }
    });
    var root = el("div", "bs"), view = el("div", "bs-view"), canvas = el("canvas", "bs-canvas"), start = button("bs-start", "play", opt.pad ? "Play" : "Run");
    canvas.tabIndex = 0; canvas.setAttribute("role", "img"); canvas.setAttribute("aria-label", opt.label || "The BASIC screen");
    view.appendChild(canvas); view.appendChild(start);

    var ask = el("form", "bs-ask"), field = el("input", "bs-field"), send = el("button", "bs-btn", "Enter"), hint = el("p", "bs-hint");
    field.type = "text"; field.autocomplete = "off"; field.setAttribute("autocapitalize", "off"); field.spellcheck = false; field.setAttribute("aria-label", "Your answer");
    send.type = "submit"; hint.setAttribute("role", "alert"); ask.hidden = true;
    ask.appendChild(field); ask.appendChild(send); ask.appendChild(hint);

    var bar = el("div", "bs-bar"), stopBtn = button("bs-btn", "stop", "Stop"), soundBtn = button("bs-btn", "sound", "Sound"), fullBtn = button("bs-btn bs-full", "full", "Full screen");
    var status = el("p", "bs-status"); status.setAttribute("role", "status");
    bar.appendChild(stopBtn); bar.appendChild(soundBtn); bar.appendChild(fullBtn);

    root.appendChild(bar); root.appendChild(view); root.appendChild(ask);
    var pad = null;
    if (opt.pad) {
      root.classList.add("bs--pad");
      pad = el("div", "bs-pad", '<div class="bs-move" aria-hidden="true"><span class="bs-key" data-k="o">' + icon("left") + '</span><span class="bs-key" data-k="p">' + icon("right") +
        '</span></div><div class="bs-fire" aria-hidden="true"><span class="bs-key" data-k=" ">FIRE</span></div>');
      root.appendChild(pad);
    }
    root.appendChild(status);
    if (opt.embed) { root.classList.add("bs--embed"); fullBtn.hidden = true; }
    box.appendChild(root);

    /* ---------- 3. Picture and clock ---------- */

    var small = document.createElement("canvas"), sctx = small.getContext("2d"), ctx = canvas.getContext("2d");
    small.width = W; small.height = H;
    var img = sctx.createImageData(W, H), raf = 0, last = 0, owed = 0, state = "";

    function sharp() {                                              // draws at a whole number of screen dots, so every square is even
      var k = Math.max(1, Math.min(6, Math.ceil(canvas.clientWidth * (window.devicePixelRatio || 1) / W - 0.05)));
      if (canvas.width !== W * k) { canvas.width = W * k; canvas.height = H * k; }
      ctx.imageSmoothingEnabled = false;
    }
    function paint() {
      sharp();
      machine.draw(img.data, SIDE, steady.matches);
      sctx.putImageData(img, 0, 0);
      ctx.drawImage(small, 0, 0, canvas.width, canvas.height);
    }
    function tick(now) {
      raf = 0;
      owed = Math.min(owed + (now - last) / 20, 5); last = now;     // 50 frames a second. After a pause it does not race to catch up
      var moved = false;
      while (owed >= 1) { machine.frame(); owed--; moved = true; }
      if (moved) { paint(); }
      if (machine.state !== state) { changed(); }
      if (machine.state === "running" || machine.state === "asking") { raf = requestAnimationFrame(tick); }
    }
    function go() { if (!raf) { last = performance.now(); owed = 0; raf = requestAnimationFrame(tick); } }

    function changed() {                                            // the program started, asked, ended or stopped on a mistake
      var was = state; state = machine.state;
      var busy = state === "running" || state === "asking";
      root.classList.toggle("is-busy", busy);
      start.hidden = busy || !!opt.embed || (!opt.pad && !quiet);                 // once a lesson program has run, nothing covers its picture
      ask.hidden = state !== "asking"; relabel(stopBtn, busy ? "stop" : "play", busy ? "Stop" : opt.pad ? "Play" : "Run");
      if (opt.embed) { stopBtn.hidden = !busy; }
      status.classList.toggle("is-error", state === "error");
      if (state === "asking") { field.value = ""; hint.textContent = ""; field.setAttribute("aria-label", machine.ask.prompt || "Your answer"); field.inputMode = machine.ask.number ? "decimal" : "text"; field.focus(); }
      if (busy) { status.textContent = ""; if (was === "asking" && state === "running") { canvas.focus({ preventScroll: true }); } return; }
      letGo();
      if (state === "error") { status.textContent = machine.error.message; }
      else if (state === "done") { status.textContent = machine.why === "end" ? "The program has finished." : machine.why === "stop" ? "The program stopped at line " + machine.lastLine + "." : "Stopped."; }
      if (was && opt.onStop) { opt.onStop(machine.why, machine.error); }
    }

    /* ---------- 3b. The loading screen ----------
       In 1982 a program came from a tape. The border showed red and cyan stripes first, then thin blue and yellow ones while the data came in.
       The real stripes flickered many times a second. Ours roll slowly (each place changes colour less than 3 times a second), so they are safe to
       look at, and they stand still for people who turn motion off. A tap or a key skips the loading screen. */

    var tapeRun = null, art = null;                                 // art: the game's title picture, which appears line by line as on the real machine
    var EDGE = 16, PILOT = [[0, 205, 205], [205, 0, 0]], BYTES = [[0, 0, 205], [205, 205, 0]];
    function load(done) {
      var card = new window.BasicRun.Machine({ seed: 1 }), head = art ? 0.8 : 0.5, total = art ? 3 : 1.3, t0 = performance.now(), me = { raf: 0 };
      card.load('10 PRINT AT 4,3;"Program: ' + opt.loading + '"');
      card.reset();
      tapeRun = me;
      root.classList.add("is-busy"); start.hidden = true; ask.hidden = true;
      stopBtn.hidden = false; relabel(stopBtn, "stop", "Stop");
      status.classList.remove("is-error"); status.textContent = "Loading…";
      me.end = function () { cancelAnimationFrame(me.raf); tapeRun = null; hush(); };
      me.skip = function () { me.end(); done(); };
      (function step() {
        var t = (performance.now() - t0) / 1000, data = t >= head, pair = data ? BYTES : PILOT, high = data ? 3 : 8, roll = steady.matches ? 0 : Math.floor(t * (data ? 15 : 36));
        if (t >= total) { me.skip(); return; }
        if (data && card.state === "ready") { card.start(); card.frame(); }
        card.draw(img.data, SIDE, true);
        var lines = art && data ? Math.floor((t - head) / (total - head - 0.3) * 192) : 0, x, y, n, c, at;
        for (y = 0; y < H; y++) {
          c = pair[Math.floor((y + roll) / high) % 2];
          n = y - SIDE;                                             // the picture comes in thirds, one dot row of every letter row at a time
          n = n < 0 || n > 191 ? 999 : (n >> 6) * 64 + (n & 7) * 8 + ((n >> 3) & 7);
          for (x = 0; x < W; x++) {
            at = (y * W + x) * 4;
            if (x < EDGE || x >= W - EDGE || y < EDGE || y >= H - EDGE) { img.data[at] = c[0]; img.data[at + 1] = c[1]; img.data[at + 2] = c[2]; }
            else if (n < lines) { img.data[at] = art[at]; img.data[at + 1] = art[at + 1]; img.data[at + 2] = art[at + 2]; }
          }
        }
        sharp(); sctx.putImageData(img, 0, 0); ctx.drawImage(small, 0, 0, canvas.width, canvas.height);
        if (art) { beep(0.02, data ? 900 + Math.random() * 900 : 807); }   // the tape sound, for the game only: too much on every Run in a lesson
        me.raf = requestAnimationFrame(step);
      }());
    }

    function run(text) {
      if (tapeRun) { tapeRun.end(); }
      if (text !== undefined) { opt.program = text; }
      var errors = machine.load(opt.program || "");
      hush(); letGo();
      if (errors.length) {
        machine.reset(); machine.state = "error"; machine.error = errors[0]; machine.why = "error"; paint(); changed();
        return errors;
      }
      wakeSound();
      var begin = function () { quiet = false; machine.start(); state = ""; changed(); go(); };
      if (opt.loading) { load(begin); } else { begin(); }
      canvas.focus({ preventScroll: true });
      return [];
    }
    // Types one line, as at the keyboard: a numbered line goes into the program, a command runs now. Returns a message for a mistake
    function type(line) {
      stop(); machine.error = null;
      var bad = machine.enter(line);
      if (!bad && machine.state === "running") { wakeSound(); quiet = false; changed(); go(); }
      return bad;
    }
    // Shows how a program ends at once, in silence (after Submit). answers: what to type at each INPUT. seed: for RND, the same as in the marking
    function settle(text, answers, seed) {
      var keep = machine.seed;
      stop(); quiet = true; machine.seed = seed || 1; answers = (answers || []).slice();
      if (!machine.load(text).length) {
        machine.start();
        for (var i = 0; i < 1500 && (machine.state === "running" || (machine.state === "asking" && answers.length)); i++) {
          if (machine.state === "asking") { machine.answer(String(answers.shift())); } else { machine.frame(); }
        }
        machine.stop();
      }
      machine.seed = keep;                                          // so the next Run is random again
      state = machine.state; ask.hidden = true; status.textContent = ""; paint();
    }
    function stop() {
      if (tapeRun) {                                                // Stop while it is loading: the program does not start
        tapeRun.end(); machine.reset(); machine.state = "done"; machine.why = "stopped"; state = "running"; paint(); changed();
        return;
      }
      machine.stop(); hush(); if (machine.state !== state) { changed(); } }

    /* ---------- 4. Keys and touch ---------- */

    var ARROWS = opt.pad ? { ArrowLeft: "o", ArrowRight: "p", ArrowUp: " " } : { ArrowLeft: "\x08", ArrowRight: "\x09", ArrowDown: "\x0a", ArrowUp: "\x0b" };
    var down = {};
    function keyOf(e) {                                             // Caps Lock is ignored, so INKEY$="o" always works
      if (ARROWS[e.key]) { return ARROWS[e.key]; }
      if (e.key === "Enter") { return "\r"; }
      if (e.key.length !== 1 || e.ctrlKey || e.metaKey || e.altKey) { return ""; }
      return /[a-z]/i.test(e.key) ? (e.shiftKey ? e.key.toUpperCase() : e.key.toLowerCase()) : e.key;
    }
    canvas.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { if (isFull()) { setFull(false); } else { stop(); } e.preventDefault(); return; }
      if (tapeRun) { if (e.key !== "Tab" && e.key !== "Shift") { e.preventDefault(); if (!e.repeat) { tapeRun.skip(); } } return; }
      if (machine.state !== "running") { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); run(); } return; }
      var k = keyOf(e);
      if (!k) { return; }
      e.preventDefault();
      if (!e.repeat) { down[e.code] = k; machine.keyDown(k); }
    });
    canvas.addEventListener("click", function () { if (tapeRun) { tapeRun.skip(); } });
    canvas.addEventListener("keyup", function (e) { var k = down[e.code]; if (k !== undefined) { delete down[e.code]; machine.keyUp(k); } });
    function letGo() { down = {}; machine.noKeys(); if (pad) { fingers = {}; pads(); } }
    canvas.addEventListener("blur", letGo);

    var fingers = {};                                               // which button each finger is on: two or more fingers work together
    function pads() {
      var on = {}, id;
      for (id in fingers) { on[fingers[id]] = 1; }
      pad.querySelectorAll(".bs-key").forEach(function (b) {
        var k = b.getAttribute("data-k"), was = b.classList.contains("is-down");
        b.classList.toggle("is-down", !!on[k]);
        if (on[k] && !was) { machine.keyDown(k); }
        if (!on[k] && was) { machine.keyUp(k); }
      });
    }
    if (pad) {
      var move = pad.querySelector(".bs-move"), fire = pad.querySelector(".bs-fire");
      var side = function (e) { var r = move.getBoundingClientRect(); return e.clientX < r.left + r.width / 2 ? "o" : "p"; };
      [move, fire].forEach(function (zone) {
        zone.addEventListener("pointerdown", function (e) {
          e.preventDefault();
          if (tapeRun) { tapeRun.skip(); return; }
          if (machine.state !== "running") { return; }
          wakeSound();
          try { zone.setPointerCapture(e.pointerId); } catch (x) { /* fine without it */ }
          fingers[e.pointerId] = zone === fire ? " " : side(e); pads();
        });
        zone.addEventListener("pointermove", function (e) {         // slide from left to right without lifting the finger
          if (zone === move && fingers[e.pointerId] && fingers[e.pointerId] !== side(e)) { fingers[e.pointerId] = side(e); pads(); }
        });
        ["pointerup", "pointercancel", "lostpointercapture"].forEach(function (n) { zone.addEventListener(n, function (e) { if (fingers[e.pointerId]) { delete fingers[e.pointerId]; pads(); } }); });
      });
      pad.addEventListener("contextmenu", function (e) { e.preventDefault(); });
      pad.addEventListener("touchstart", function (e) { e.preventDefault(); }, { passive: false });   // no zoom or text selection on quick taps
    }

    ask.addEventListener("submit", function (e) {
      e.preventDefault();
      hint.textContent = machine.answer(field.value);
      if (hint.textContent) { field.select(); return; }
      if (machine.state === "asking") { field.value = ""; field.focus(); } else { changed(); }
    });
    field.addEventListener("input", function () { machine.typed(field.value); });
    field.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); stop(); } });

    /* ---------- 5. Buttons and full screen ---------- */

    function isFull() { return root.classList.contains("bs--full"); }
    // Fills the window with CSS, because phones such as the iPhone do not let a game ask for the real full screen. Others get both
    function setFull(on) {
      root.classList.toggle("bs--full", on);
      document.documentElement.classList.toggle("bs-noscroll", on);
      relabel(fullBtn, on ? "small" : "full", on ? "Exit" : "Full screen");
      if (on && root.requestFullscreen) { root.requestFullscreen().catch(function () { /* the CSS version is enough */ }); }
      if (!on && document.fullscreenElement) { document.exitFullscreen().catch(function () { /* already closed */ }); }
      paint(); canvas.focus({ preventScroll: true });
    }
    document.addEventListener("fullscreenchange", function () { if (!document.fullscreenElement && isFull()) { setFull(false); } });
    function showSound() { relabel(soundBtn, soundOn ? "sound" : "mute", soundOn ? "Sound on" : "Sound off"); soundBtn.setAttribute("aria-pressed", String(soundOn)); }
    start.addEventListener("click", function () { run(); });
    stopBtn.addEventListener("click", function () { if (tapeRun || machine.state === "running" || machine.state === "asking") { stop(); } else { run(); } });
    fullBtn.addEventListener("click", function () { setFull(!isFull()); });
    soundBtn.addEventListener("click", function () {
      soundOn = !soundOn; if (!soundOn) { hush(); }
      try { localStorage.setItem("computelounge-basic-sound", soundOn ? "on" : "off"); } catch (e) { /* no storage */ }
      showSound(); wakeSound(); canvas.focus({ preventScroll: true });
    });
    // Leaving the page for a moment pauses the game: the clock only runs while the page is showing
    document.addEventListener("visibilitychange", function () { letGo(); if (document.hidden) { hush(); } else { last = performance.now(); wakeSound(); } });
    window.addEventListener("resize", paint);

    if (opt.poster && !machine.load(opt.program || "").length) {
      root.classList.add("bs--poster");
      machine.start(); for (var f = 0; f < opt.poster; f++) { machine.frame(); }
      machine.state = "ready";
    }
    showSound(); changed(); paint();
    if (opt.poster && opt.loading) { machine.draw(img.data, SIDE, true); art = img.data.slice(); }
    return { run: run, type: type, settle: settle, stop: stop, machine: machine, paint: paint };
  }

  window.BasicScreen = { mount: mount };
})();
