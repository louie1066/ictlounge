/* Name Picker (Tools menu, Teacher tools). Everything runs in the visitor's browser. Saved classes stay on this device only
   (localStorage, wrapped in try/catch). The box marked data-namepicker starts hidden and this script shows it.

   Parts of this file:
   1. Random choice: a fair random whole number (crypto.getRandomValues when the browser has it)
   2. Names: one name per line; blank lines and repeats are removed
   3. Saved classes: open, save and delete classes in localStorage
   4. Wheel: the winner is chosen first, then the wheel spins, speeds up, slows down and stops on it, with a sound per segment
   5. Start-up */
(function () {
  "use strict";

  var STORE_KEY = "computelounge-name-picker-classes";
  var MAX_NAMES = 200;
  var SPIN_MS = 7000;       // length of one spin
  var SPIN_TURNS = 10;      // full turns added before the wheel stops (at least, for many names)
  var MIN_SEGMENT_PASSES = 40;  // a spin passes at least this many segment edges, so few names spin as fast as many
  var BRIGHT = ["#FF595E", "#FFCA3A", "#8AC926", "#1982C4", "#6A4C93", "#FF7F11",
                "#FF006E", "#3A86FF", "#06D6A0", "#FFBE0B", "#FB5607", "#8338EC"];

  var root = document.querySelector("[data-namepicker]");
  if (!root) { return; }

  var el = {
    select: root.querySelector("[data-class-select]"),
    className: root.querySelector("[data-class-name]"),
    names: root.querySelector("[data-names]"),
    count: root.querySelector("[data-count]"),
    noRepeat: root.querySelector("[data-no-repeat]"),
    speak: root.querySelector("[data-speak]"),
    speakWrap: root.querySelector("[data-speak-wrap]"),
    stage: root.querySelector("[data-stage]"),
    stageText: root.querySelector("[data-stage-text]"),
    pick: root.querySelector("[data-pick]"),
    result: root.querySelector("[data-result]"),
    message: root.querySelector("[data-message]"),
    picked: root.querySelector("[data-picked]"),
    load: root.querySelector("[data-load]"),
    save: root.querySelector("[data-save]"),
    remove: root.querySelector("[data-delete]"),
    reset: root.querySelector("[data-reset]"),
    canvas: root.querySelector("[data-canvas]"),
    box: root.querySelector("[data-wheel-box]"),
    sound: root.querySelector("[data-sound]"),
    full: root.querySelector("[data-full]"),
    pointer: root.querySelector("[data-pointer]")
  };

  var history = [];   // names picked since the list was opened or Reset picks was pressed, in order
  var busy = false;
  var segs = [];       // the names on the wheel now: the names still in the draw
  var keepLast = null; // key of the name just picked. It stays on the wheel until the next spin starts.
  var rotation = 0;    // how far the wheel has turned, in radians
  var wheelSize = 300; // width and height of the wheel, in CSS pixels
  var audioCtx = null;
  /* ---------- 1. Random choice ---------- */

  // Returns a whole number from 0 to n - 1. Every value is equally likely: values that would favour some
  // numbers are thrown away and a new random number is taken.
  function randomIndex(n) {
    if (n <= 1) { return 0; }
    var c = window.crypto || window.msCrypto;
    if (c && c.getRandomValues) {
      var range = 4294967296;               // 2 to the power of 32
      var limit = range - (range % n);
      var buf = new Uint32Array(1);
      do { c.getRandomValues(buf); } while (buf[0] >= limit);
      return buf[0] % n;
    }
    return Math.floor(Math.random() * n);   // older browsers without crypto
  }

  /* ---------- 2. Names ---------- */

  // Splits the text box into names. Names that differ only in capital letters count as repeats.
  function parseNames(text) {
    var seen = {};
    var names = [];
    var removed = 0;
    String(text).split(/\r?\n/).forEach(function (line) {
      var name = line.replace(/\s+/g, " ").trim();
      if (!name) { return; }
      var key = name.toLowerCase();
      if (seen[key]) { removed += 1; return; }
      seen[key] = true;
      names.push(name);
    });
    return { names: names.slice(0, MAX_NAMES), removed: removed };
  }

  function currentNames() {
    return parseNames(el.names.value).names;
  }

  function showCount() {
    var list = currentNames();
    var text = list.length === 1 ? "1 name" : list.length + " names";
    if (el.noRepeat.checked) {
      var left = list.filter(function (n) { return history.indexOf(key(n)) === -1; }).length;
      text += ". " + left + " left to pick.";
    }
    el.count.textContent = text;
  }

  function key(name) { return name.toLowerCase(); }

  function say(text) { el.message.textContent = text; }

  /* ---------- 3. Saved classes ---------- */

  function readClasses() {
    try {
      var data = JSON.parse(window.localStorage.getItem(STORE_KEY) || "[]");
      return Array.isArray(data) ? data : [];
    } catch (e) {
      return [];
    }
  }

  function writeClasses(list) {
    try {
      window.localStorage.setItem(STORE_KEY, JSON.stringify(list));
      return true;
    } catch (e) {
      return false;
    }
  }

  function fillSelect(selectedName) {
    var list = readClasses().slice().sort(function (a, b) { return a.name.localeCompare(b.name); });
    el.select.innerHTML = "";
    var first = document.createElement("option");
    first.value = "";
    first.textContent = list.length ? "Choose a saved class" : "No saved classes yet";
    el.select.appendChild(first);
    list.forEach(function (item) {
      var option = document.createElement("option");
      option.value = item.name;
      option.textContent = item.name + " (" + item.names.length + ")";
      if (item.name === selectedName) { option.selected = true; }
      el.select.appendChild(option);
    });
  }

  function openList(name, names) {
    el.className.value = name;
    el.names.value = names.join("\n");
    history = [];
    keepLast = null;
    el.result.textContent = "";
    renderPicked();
    showCount();
  }

  function saveClass() {
    var name = el.className.value.trim();
    if (!name) { say("Type a class name first, such as Form 2A."); return; }
    var parsed = parseNames(el.names.value);
    if (!parsed.names.length) { say("Type at least one name first."); return; }
    var list = readClasses();
    var found = false;
    list.forEach(function (item) {
      if (item.name.toLowerCase() === name.toLowerCase()) {
        item.name = name;
        item.names = parsed.names;
        found = true;
      }
    });
    if (!found) { list.push({ name: name, names: parsed.names }); }
    if (!writeClasses(list)) {
      say("This browser would not save the class. Check that it allows site data to be stored.");
      return;
    }
    el.names.value = parsed.names.join("\n");
    fillSelect(name);
    showCount();
    var extra = parsed.removed ? " " + parsed.removed + " repeated name" + (parsed.removed === 1 ? " was" : "s were") + " removed." : "";
    say((found ? "Updated " : "Saved ") + name + " with " + parsed.names.length + " names." + extra);
  }

  function openSelected() {
    var name = el.select.value;
    if (!name) { say("Choose a saved class first."); return; }
    var item = readClasses().filter(function (c) { return c.name === name; })[0];
    if (!item) { say("That class is no longer saved."); fillSelect(""); return; }
    openList(item.name, item.names);
    say("Opened " + item.name + ". Picks have been cleared.");
  }

  function deleteSelected() {
    var name = el.select.value;
    if (!name) { say("Choose a saved class to delete."); return; }
    var list = readClasses().filter(function (c) { return c.name !== name; });
    if (!writeClasses(list)) { say("This browser would not change the saved classes."); return; }
    fillSelect("");
    if (el.className.value.trim().toLowerCase() === name.toLowerCase()) { el.className.value = ""; }
    say("Deleted " + name + ".");
  }

  /* ---------- 4. Picking ---------- */

  function renderPicked() {
    el.picked.innerHTML = "";
    history.forEach(function (k) {
      var li = document.createElement("li");
      li.textContent = displayName(k);
      el.picked.appendChild(li);
    });
    if (!history.length) {
      var none = document.createElement("li");
      none.textContent = "No names picked yet.";
      none.className = "np-none";
      el.picked.appendChild(none);
    }
    showCount();
    drawWheel();
  }

  // The picked list stores lower-case keys, so the list shows the name as it was typed.
  function displayName(k) {
    var match = currentNames().filter(function (n) { return key(n) === k; })[0];
    return match || k;
  }

  function setBusy(state) {
    busy = state;
    el.pick.disabled = state;
    el.stage.classList.toggle("np-stage--busy", state);
  }

  function showStage(text) { el.stageText.textContent = text; }

  // The wheel shows one segment per name still in the draw.
  function drawWheel() {
    segs = eligibleNames();
    paint();
  }

  function eligibleNames() {
    var list = currentNames();
    return el.noRepeat.checked
      ? list.filter(function (n) { var k = key(n); return history.indexOf(k) === -1 || k === keepLast; })
      : list;
  }

  // Sets the wheel's size from the box it sits in. Full screen uses the height of the window too.
  function sizeWheel() {
    var dpr = window.devicePixelRatio || 1;
    var fit = 440;
    if (document.fullscreenElement) {
      // In full screen the wheel gets the height left over after the other parts of the box (sound, spin text, button)
      var stage = el.canvas.parentNode, used = 0, kids = Array.prototype.slice.call(el.box.children);
      kids.forEach(function (k) { if (k !== stage) { used += k.offsetHeight; } });
      fit = el.box.clientHeight - used - 16 * kids.length - 48;
    }
    var size = Math.max(200, Math.min(el.box.clientWidth, fit));
    wheelSize = size;
    el.canvas.style.width = size + "px";
    el.canvas.style.height = size + "px";
    el.canvas.width = Math.round(size * dpr);
    el.canvas.height = Math.round(size * dpr);
    paint();
  }

  function isDark(hex) {
    var n = parseInt(hex.slice(1), 16);
    var lum = 0.299 * ((n >> 16) & 255) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255);
    return lum < 150;
  }

  // The colour of segment i. The first and last segments never share a colour.
  function segmentColour(i, n) {
    var idx = i % BRIGHT.length;
    if (n > 1 && i === n - 1 && idx === 0) { idx = 1; }
    return BRIGHT[idx];
  }

  // Shortens a name with "..." so it fits inside its segment.
  function fitText(ctx, text, maxWidth) {
    if (ctx.measureText(text).width <= maxWidth) { return text; }
    var s = text;
    while (s.length > 1 && ctx.measureText(s + "…").width > maxWidth) { s = s.slice(0, -1); }
    return s + "…";
  }

  function paint() {
    var ctx = el.canvas.getContext("2d");
    var dpr = window.devicePixelRatio || 1;
    var S = wheelSize;
    var c = S / 2;
    var r = c - 6;
    var n = segs.length;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, S, S);
    if (!n) {
      ctx.beginPath();
      ctx.arc(c, c, r, 0, Math.PI * 2);
      ctx.fillStyle = "#E8EEF5";
      ctx.fill();
      ctx.fillStyle = "#1B2A3A";
      ctx.font = "bold 18px sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText("Add names", c, c);
      return;
    }
    var a = Math.PI * 2 / n;
    for (var i = 0; i < n; i++) {
      var start = rotation + i * a;
      var colour = segmentColour(i, n);
      ctx.beginPath();
      ctx.moveTo(c, c);
      ctx.arc(c, c, r, start, start + a);
      ctx.closePath();
      ctx.fillStyle = colour;
      ctx.fill();
      ctx.lineWidth = 2;
      ctx.strokeStyle = "#FFFFFF";
      ctx.stroke();
      // Text size follows the width of the segment at the rim. A name on the left half is turned round,
      // so it reads the right way up (it used to read upside down).
      // Full screen allows bigger names, so the classroom screen can be read from the back
      var fs = Math.max(11, Math.min(document.fullscreenElement ? 36 : 22, Math.round(a * r * 0.42)));
      var mid = start + a / 2;
      var flip = Math.cos(mid) < 0;
      var label = fitText(ctx, segs[i], r * 0.78 - 10);
      ctx.save();
      ctx.translate(c, c);
      ctx.rotate(flip ? mid + Math.PI : mid);
      ctx.textBaseline = "middle";
      ctx.textAlign = flip ? "left" : "right";
      var x = flip ? -(r - 10) : r - 10;
      ctx.font = "bold " + fs + "px sans-serif";
      ctx.fillStyle = isDark(colour) ? "#FFFFFF" : "#1B2A3A";
      ctx.fillText(label, x, 0);
      ctx.restore();
    }
    // Centre circle
    ctx.beginPath();
    ctx.arc(c, c, S * 0.07, 0, Math.PI * 2);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = "#1B2A3A";
    ctx.stroke();
  }

  function normalise(angle) {
    var full = Math.PI * 2;
    return ((angle % full) + full) % full;
  }

  // Which segment is under the pointer (at the top). The value changes each time a segment edge passes it.
  function segmentAtPointer(angle, a) {
    return Math.floor((angle + Math.PI / 2) / a);
  }

  /* ---------- Sound ---------- */

  var masterOut = null;
  function getAudio() {
    if (!audioCtx) {
      var Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) { return null; }
      audioCtx = new Ctx();
      // One louder output for every sound: a boost, then a limiter so the loud sounds do not crackle
      masterOut = audioCtx.createGain();
      masterOut.gain.value = 2.5;
      var limiter = audioCtx.createDynamicsCompressor();
      limiter.threshold.value = -8; limiter.knee.value = 6; limiter.ratio.value = 12;
      limiter.attack.value = 0.002; limiter.release.value = 0.1;
      masterOut.connect(limiter);
      limiter.connect(audioCtx.destination);
    }
    if (audioCtx.state === "suspended") { audioCtx.resume(); }
    return audioCtx;
  }

  // Each sound is made fresh in the browser with Web Audio (no recordings are used), so it can speed up and slow down
  // with the wheel. SOUND_LENGTH is how long each one lasts; it stops after that.
  var SOUND_LENGTH = { roulette: 0.035, boing: 0.24, bubble: 0.1, bell: 0.3, drum: 0.14, beep: 0.05, tick: 0.03 };

  function playTick() {
    var mode = el.sound.value;
    if (mode === "off") { return; }
    var ctx = getAudio();
    if (!ctx) { return; }
    var t = ctx.currentTime;
    var dur = SOUND_LENGTH[mode] || SOUND_LENGTH.tick;
    var osc = ctx.createOscillator();
    var filter = ctx.createBiquadFilter();
    var gain = ctx.createGain();
    filter.type = "lowpass";
    filter.frequency.value = 3000;
    gain.gain.setValueAtTime(0.0001, t);
    if (mode === "roulette") {                   // a wooden click, like the ball hitting a pocket
      osc.type = "triangle";
      osc.frequency.setValueAtTime(2400, t);
      osc.frequency.exponentialRampToValueAtTime(700, t + dur);
      filter.frequency.value = 3500;
      gain.gain.exponentialRampToValueAtTime(0.5, t + 0.002);
    } else if (mode === "boing") {               // a spring: pitch jumps up, then drops
      osc.type = "sine";
      osc.frequency.setValueAtTime(260, t);
      osc.frequency.exponentialRampToValueAtTime(900, t + 0.05);
      osc.frequency.exponentialRampToValueAtTime(160, t + dur);
      gain.gain.exponentialRampToValueAtTime(0.35, t + 0.01);
    } else if (mode === "bubble") {              // a pop: pitch rises
      osc.type = "sine";
      osc.frequency.setValueAtTime(350, t);
      osc.frequency.exponentialRampToValueAtTime(1200, t + dur);
      gain.gain.exponentialRampToValueAtTime(0.3, t + 0.01);
    } else if (mode === "bell") {                // a short ding
      osc.type = "sine";
      osc.frequency.setValueAtTime(1046, t);
      filter.frequency.value = 6000;
      gain.gain.exponentialRampToValueAtTime(0.3, t + 0.005);
    } else if (mode === "drum") {                // a low thud: pitch falls
      osc.type = "sine";
      osc.frequency.setValueAtTime(160, t);
      osc.frequency.exponentialRampToValueAtTime(50, t + dur);
      gain.gain.exponentialRampToValueAtTime(0.6, t + 0.005);
    } else if (mode === "beep") {                // an electronic beep
      osc.type = "square";
      osc.frequency.setValueAtTime(880, t);
      gain.gain.exponentialRampToValueAtTime(0.08, t + 0.005);
    } else {                                     // tick: a short click
      osc.type = "square";
      osc.frequency.setValueAtTime(1800, t);
      filter.frequency.value = 4000;
      gain.gain.exponentialRampToValueAtTime(0.15, t + 0.002);
    }
    gain.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    osc.connect(filter);
    filter.connect(gain);
    gain.connect(masterOut || ctx.destination);
    osc.start(t);
    osc.stop(t + dur);   // stop only after start
  }

  // A sound problem must never stop the wheel, so errors are caught here.
  function safeTick() {
    try { playTick(); } catch (e) { /* no sound this time */ }
  }

  // The name box takes a segment's colour, with text that reads on it.
  function setBoxColour(colour) {
    el.stage.style.background = colour;
    el.stage.style.color = isDark(colour) ? "#FFFFFF" : "#1B2A3A";
    el.stage.style.textShadow = "";
  }

  /* ---------- Spin ---------- */

  // The winner was chosen before the spin starts. The wheel turns a few times, then stops with the
  // winner's segment under the pointer. It starts slowly, speeds up, then slows down (see the easing line in the spin).
  function runAnimation(pool, winner, done) {
    segs = pool;
    var n = pool.length;
    var index = pool.indexOf(winner);
    var a = Math.PI * 2 / n;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    // Stop at a random spot inside the winning segment, away from its edges. Any spot inside gives the same winner.
    var inside = 0.15 + 0.7 * (randomIndex(1000) / 1000);
    var target = -Math.PI / 2 - (index + inside) * a;
    var start = rotation;
    if (reduce || n === 1) {
      rotation = normalise(target);
      showStage(winner);
      el.stage.classList.add("np-stage--winner");
      done();
      return;
    }
    // Turns for this spin: 10 for many names. Fewer names get more turns in the same 7 seconds, so the wheel
    // passes at least MIN_SEGMENT_PASSES edges (2 names: 20 turns, 3 names: 14, 4 or more: 10).
    var turns = Math.max(SPIN_TURNS, Math.ceil(MIN_SEGMENT_PASSES / n));
    var stop = start + normalise(target - start) + turns * Math.PI * 2;
    var t0 = null;
    var last = segmentAtPointer(start, a);
    var shown = -1;   // the segment whose name is in the name box
    var raf = window.requestAnimationFrame || function (f) { setTimeout(function () { f(Date.now()); }, 16); };

    function frame(now) {
      if (t0 === null) { t0 = now; }
      var t = Math.min(1, (now - t0) / SPIN_MS);
      // Speed curve: a gentle start (first 30% of the time), then a long smooth slowdown (the other 70%) where the
      // speed eases down to nothing, so the wheel never slows suddenly and keeps moving gently until it stops.
      var ACCEL = 0.3, eased;
      if (t < ACCEL) {
        var s = t / ACCEL;
        eased = 2 * ACCEL * (s * s * s - s * s * s * s / 2);
      } else {
        var u = (t - ACCEL) / (1 - ACCEL);
        eased = ACCEL + 2 * (1 - ACCEL) * (u - u * u * u + u * u * u * u / 2);
      }
      rotation = start + (stop - start) * eased;
      var k = segmentAtPointer(rotation, a);
      if (k !== last) { last = k; safeTick(); }
      // The pointer flicks as each segment edge passes it, then springs back, like a roulette wheel.
      var phase = ((rotation + Math.PI / 2) / a) % 1;
      if (phase < 0) { phase += 1; }
      el.pointer.style.transform = "translateX(-50%) rotate(" + (14 * Math.pow(1 - phase, 2)).toFixed(2) + "deg)";
      // The name box shows the name under the pointer, so it changes as the wheel turns.
      var under = Math.min(n - 1, Math.floor(normalise(-Math.PI / 2 - rotation) / a));
      if (under !== shown) {
        // The name box takes the colour of the segment passing the pointer, with text that reads on it.
        shown = under;
        showStage(segs[under]);
        setBoxColour(segmentColour(under, n));
      }
      paint();
      if (t < 1) {
        raf(frame);
        return;
      }
      rotation = normalise(stop);
      paint();
      el.pointer.style.transform = "";
      showStage(winner);
      setBoxColour(segmentColour(index, n));
      el.stage.classList.add("np-stage--winner");
      done();
    }
    el.stage.classList.remove("np-stage--winner");
    el.stage.style.background = "";     // back to the normal look for the new spin
    el.stage.style.color = "";
    el.stage.style.textShadow = "";
    raf(frame);
  }

  /* ---------- Full screen ---------- */

  function toggleFullScreen() {
    if (document.fullscreenElement) {
      document.exitFullscreen();
      return;
    }
    if (!el.box.requestFullscreen) {
      say("Full screen is not available in this browser.");
      return;
    }
    el.box.requestFullscreen().catch(function () {
      say("This browser did not allow full screen.");
    });
  }

  // Reads the picked name out loud with the voice built into the browser (the tick box is only shown where the browser has one)
  var canSpeak = "speechSynthesis" in window && "SpeechSynthesisUtterance" in window;
  if (canSpeak) { el.speakWrap.hidden = false; }
  function sayName(name) {
    if (!canSpeak || !el.speak.checked) { return; }
    window.speechSynthesis.cancel();   // never talk over an earlier name
    var u = new SpeechSynthesisUtterance(name);
    u.lang = document.documentElement.lang || "en";
    u.rate = 0.9;
    u.volume = 1;   // the most the browser allows
    window.speechSynthesis.speak(u);
  }

  function pickName() {
    if (busy) { return; }
    var list = currentNames();
    if (!list.length) { say("Type or open a class list first."); return; }
    var pool = el.noRepeat.checked
      ? list.filter(function (n) { return history.indexOf(key(n)) === -1; })
      : list;
    if (!pool.length) {
      say("Everyone on this list has been picked. Press Reset picks to start again.");
      return;
    }
    var winner = pool[randomIndex(pool.length)];
    say("");
    el.result.textContent = "";
    getAudio();   // browsers only allow sound after a click, so start it here
    setBusy(true);
    keepLast = null;   // the last winner leaves the wheel now, as the new spin starts
    if (canSpeak) { window.speechSynthesis.cancel(); }
    runAnimation(pool, winner, function () {
      history.push(key(winner));
      keepLast = key(winner);   // it stays on the wheel after the spin ends
      el.result.textContent = "Picked: " + winner;
      sayName(winner);
      setBusy(false);
      renderPicked();
    });
  }

  function resetPicks() {
    if (busy) { return; }
    history = [];
    keepLast = null;
    showStage("Ready");
    el.stage.classList.remove("np-stage--winner");
    el.result.textContent = "Picks have been cleared.";
    renderPicked();
  }

  /* ---------- 5. Start-up ---------- */

  function refresh() {
    showCount();
    drawWheel();
  }
  el.names.addEventListener("input", refresh);
  el.noRepeat.addEventListener("change", refresh);
  el.full.addEventListener("click", toggleFullScreen);
  document.addEventListener("fullscreenchange", function () {
    el.full.textContent = document.fullscreenElement ? "Exit full screen" : "Full screen";
    sizeWheel();
  });
  window.addEventListener("resize", sizeWheel);
  el.load.addEventListener("click", openSelected);
  el.save.addEventListener("click", saveClass);
  el.remove.addEventListener("click", deleteSelected);
  el.pick.addEventListener("click", pickName);
  el.reset.addEventListener("click", resetPicks);

  fillSelect("");
  showStage("Ready");
  root.hidden = false;   // shown first, so the wheel can measure its box
  renderPicked();        // also draws the wheel
  sizeWheel();
})();
