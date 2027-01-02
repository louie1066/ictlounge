/* Blast Off Quiz, shared parts: used by the host's screen (js/quiz-host.js) and the players' page (js/quiz-play.js).
   1. Small helpers   2. Drawings: ships, planets, stars   3. Sound: every tune and effect is made here with Web Audio, no files
   4. Confetti   5. The connection to the game server, which reconnects by itself if the Wi-Fi drops */
(function () {
  "use strict";
  const BQ = window.BQ = {};
  const calm = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  BQ.calm = calm;

  /* ---------- 1. Helpers ---------- */
  BQ.esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  BQ.LETTERS = ["A", "B", "C", "D"];
  BQ.category = (q) => (q.cat ? '<span class="bq-cat"><span class="visually-hidden">Category: </span>' + BQ.esc(q.cat) + '<span class="visually-hidden">. </span></span>' : "");   // goes inside the question's heading, above its words
  BQ.plural = (n, one, many) => n + " " + (n === 1 ? one : many || one + "s");
  BQ.points = (n) => Number(n).toLocaleString("en-GB");   // 12450 is shown as 12,450
  BQ.place = (n) => n + (n % 100 > 10 && n % 100 < 14 ? "th" : ["th", "st", "nd", "rd"][n % 10] || "th");

  /* ---------- 2. Drawings ---------- */
  // 48 ships: 4 shapes in 12 colours. The number is the only thing the server keeps.
  const HUES = [330, 28, 175, 265, 50, 200, 0, 120, 300, 225, 85, 150];
  const BODIES = [
    '<path class="f" d="M24 50l8 14 8-14z"/><path fill="@2" d="M16 34L6 50l12-4zM48 34l10 16-12-4z"/><path fill="@1" d="M32 4c10 9 15 22 14 34l-4 12H22l-4-12C17 26 22 13 32 4z"/><circle cx="32" cy="26" r="7" fill="#fff"/><circle cx="32" cy="26" r="4.6" fill="#1b1464"/>',
    '<path class="f" d="M18 44l5 14 6-12M35 46l6 12 5-14z"/><ellipse cx="32" cy="38" rx="28" ry="10" fill="@2"/><ellipse cx="32" cy="34" rx="28" ry="9" fill="@1"/><path d="M17 31a15 16 0 0 1 30 0z" fill="#dff6ff"/><circle cx="27" cy="25" r="2.4" fill="#1b1464"/><circle cx="37" cy="25" r="2.4" fill="#1b1464"/><circle cx="14" cy="36" r="2.4" fill="#fff"/><circle cx="32" cy="39" r="2.4" fill="#fff"/><circle cx="50" cy="36" r="2.4" fill="#fff"/>',
    '<path class="f" d="M25 48l7 16 7-16z"/><path fill="@2" d="M4 44L28 24v24zM60 44L36 24v24z"/><path fill="@1" d="M32 2l10 30v18H22V32z"/><path fill="#fff" d="M32 14l5 14H27z"/><path fill="#1b1464" d="M32 19l3 8h-6z"/>',
    '<path class="f" d="M22 52l5 11 5-9 5 9 5-11z"/><rect x="8" y="28" width="9" height="16" rx="4" fill="@2"/><rect x="47" y="28" width="9" height="16" rx="4" fill="@2"/><path stroke="@2" stroke-width="3" d="M32 12V4"/><circle cx="32" cy="4" r="3.6" fill="#ffd84d"/><rect x="15" y="11" width="34" height="42" rx="12" fill="@1"/><rect x="21" y="19" width="22" height="14" rx="6" fill="#1b1464"/><circle cx="27.500" cy="26" r="2.700" fill="#7dfcff"/><circle cx="36.500" cy="26" r="2.700" fill="#7dfcff"/><path d="M26 42h12" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
  ];
  BQ.SHIPS = BODIES.length * HUES.length;
  BQ.ship = (n) => {
    const h = HUES[Math.floor(n / BODIES.length) % HUES.length];
    return '<svg class="bq-ship" viewBox="0 0 64 66" aria-hidden="true" focusable="false">' +
      BODIES[n % BODIES.length].replace(/@1/g, "hsl(" + h + " 92% 62%)").replace(/@2/g, "hsl(" + h + " 75% 42%)") + "</svg>";
  };
  BQ.randomShip = () => Math.floor(Math.random() * BQ.SHIPS);

  // The moving star field behind every screen: three layers of dots, drawn once as box shadows and moved by the CSS.
  BQ.stars = (box) => {
    [70, 40, 18].forEach((count, layer) => {
      const el = document.createElement("i"), dots = [];
      for (let i = 0; i < count; i++) dots.push((Math.random() * 100).toFixed(1) + "vw " + (Math.random() * 200).toFixed(1) + "vh 0 " + layer * 0.6 + "px " + ["#fff", "#ffd84d", "#7dfcff", "#ff9be8"][i % 4]);
      el.className = "bq-stars bq-stars-" + layer; el.style.boxShadow = dots.join(","); el.setAttribute("aria-hidden", "true");
      box.prepend(el);
    });
  };

  /* ---------- 3. Sound ---------- */
  const hz = (n) => 440 * Math.pow(2, (n - 69) / 12);   // MIDI note number to frequency
  let ctx = null, master = null, muted = false, loop = null, KEY = "bq-muted";
  const ready = () => {
    if (!ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return false;
      ctx = new AC(); master = ctx.createGain(); master.gain.value = muted ? 0 : 0.5;
      const soft = ctx.createDynamicsCompressor(); master.connect(soft); soft.connect(ctx.destination);
    }
    if (ctx.state !== "running") { const r = ctx.resume(); if (r) r.catch(() => {}); }   // Safari says "interrupted" after a call or a switch to another app
    return true;
  };
  const note = (n, at, len, type, vol, slideTo) => {
    const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime + at;
    o.type = type || "square"; o.frequency.setValueAtTime(hz(n), t);
    if (slideTo) o.frequency.exponentialRampToValueAtTime(hz(slideTo), t + len);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol || 0.15, t + 0.012); g.gain.exponentialRampToValueAtTime(0.0001, t + len);
    o.connect(g); g.connect(master); o.start(t); o.stop(t + len + 0.03);
  };
  const noise = (at, len, vol, from, to) => {
    const b = ctx.createBuffer(1, Math.ceil(ctx.sampleRate * len), ctx.sampleRate), d = b.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    const s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain(), t = ctx.currentTime + at;
    s.buffer = b; f.type = "bandpass"; f.frequency.setValueAtTime(from, t); f.frequency.exponentialRampToValueAtTime(to, t + len);
    g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + len);
    s.connect(f); f.connect(g); g.connect(master); s.start(t);
  };
  const FX = {
    pop: () => { note(76, 0, 0.09, "triangle", 0.25, 88); },
    join: () => { [67, 72, 79].forEach((n, i) => note(n, i * 0.07, 0.16, "square", 0.08)); },
    count: () => note(60, 0, 0.14, "square", 0.12),
    go: () => { note(72, 0, 0.35, "square", 0.12); note(79, 0, 0.35, "square", 0.08); },
    tick: () => note(84, 0, 0.05, "square", 0.07),
    lock: () => { note(64, 0, 0.08, "triangle", 0.3); note(71, 0.08, 0.14, "triangle", 0.3); },
    boost: () => { noise(0, 0.5, 0.3, 300, 3500); note(48, 0, 0.5, "sawtooth", 0.08, 72); },
    right: () => { [72, 76, 79, 84].forEach((n, i) => note(n, i * 0.08, 0.28, "square", 0.1)); },
    wrong: () => { note(58, 0, 0.22, "sawtooth", 0.09, 55); note(53, 0.2, 0.4, "sawtooth", 0.09, 46); },
    reveal: () => { noise(0, 0.35, 0.18, 800, 5000); [60, 64, 67, 72].forEach((n) => note(n, 0.12, 0.6, "triangle", 0.12)); },
    fly: () => { noise(0, 1.2, 0.28, 200, 2600); note(40, 0, 1.2, "sawtooth", 0.07, 64); },
    launch: () => { noise(0, 3, 0.5, 90, 1800); note(28, 0, 3, "sawtooth", 0.14, 55); },
    win: () => { [[60, 0], [60, 0.14], [60, 0.28], [67, 0.42], [64, 0.7], [67, 0.84], [72, 1.05]].forEach((x) => { note(x[0], x[1], 0.3, "square", 0.1); note(x[0] + 7, x[1], 0.3, "triangle", 0.1); }); note(76, 1.05, 1, "square", 0.1); }
  };
  // Two short tunes that repeat. Each has a lead line and a bass line, one number for each half beat (0 is silence).
  const TUNES = {
    lobby: { step: 0.165, lead: [72, 0, 76, 79, 0, 76, 81, 0, 79, 0, 76, 72, 0, 74, 76, 0, 69, 0, 72, 76, 0, 72, 77, 0, 76, 0, 74, 71, 0, 74, 67, 0], bass: [48, 0, 0, 48, 55, 0, 48, 0, 48, 0, 0, 48, 55, 0, 52, 0, 45, 0, 0, 45, 52, 0, 45, 0, 43, 0, 0, 43, 50, 0, 47, 0] },
    think: { step: 0.21, lead: [0, 0, 69, 0, 0, 72, 0, 0, 71, 0, 0, 67, 0, 0, 64, 0, 0, 0, 69, 0, 0, 72, 0, 0, 74, 0, 0, 76, 0, 71, 0, 0], bass: [45, 0, 45, 0, 45, 0, 45, 0, 40, 0, 40, 0, 40, 0, 43, 0, 41, 0, 41, 0, 41, 0, 41, 0, 40, 0, 40, 0, 44, 0, 44, 0] }
  };
  BQ.sound = {
    init(key, startMuted) {
      KEY = key; muted = startMuted;
      try { const v = localStorage.getItem(key); if (v) muted = v === "1"; } catch (e) { /* storage is off */ }
    },
    get muted() { return muted; },
    wake() { ready(); },   // browsers only allow sound after a click or tap
    play(name, extra) { if (!muted && ready()) FX[name](extra); },
    note: note, noise: noise,
    live() { return ready() ? { ctx: ctx, out: master } : null; },   // for a game that builds its own sounds, through the same mute button
    add(effects, tunes) { Object.assign(FX, effects); Object.assign(TUNES, tunes); },   // a game's own sounds, such as js/snakes-sound.js
    music(name) {
      if (loop && loop.name === name) return;
      if (loop) { clearInterval(loop.timer); loop = null; }
      if (!name || !ready()) return;
      const t = TUNES[name]; let i = 0, next = ctx.currentTime + 0.1;
      const me = loop = { name: name, timer: 0 };
      me.timer = setInterval(() => {   // books the next few notes a little early, so the beat stays steady
        if (next < ctx.currentTime) next = ctx.currentTime + 0.05;
        while (next < ctx.currentTime + 0.3) {
          const at = next - ctx.currentTime, k = i % (t.length || t.lead.length);
          if (!muted && t.play) t.play(k, at);
          else if (!muted) {
            if (t.lead[k]) note(t.lead[k], at, t.step * 1.5, "square", 0.045);
            if (t.bass[k]) note(t.bass[k], at, t.step * 1.3, "triangle", 0.16);
            if (k % 4 === 2) noise(at, 0.04, 0.05, 6000, 8000);
          }
          i++; next += t.step;
        }
      }, 100);
    },
    toggle() {
      muted = !muted;
      if (ready()) master.gain.value = muted ? 0 : 0.5;
      try { localStorage.setItem(KEY, muted ? "1" : "0"); } catch (e) { /* storage is off */ }
      return muted;
    }
  };
  // The mute button: a speaker icon that shows whether sound is on.
  BQ.soundButton = (button) => {
    const draw = () => {
      button.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 5V4L8 9z" fill="currentColor"/>' + (muted ? '<path d="M16 9l6 6M22 9l-6 6"/>' : '<path d="M16 9a4 4 0 0 1 0 6M18.500 6a8 8 0 0 1 0 12"/>') + "</svg>";
      button.setAttribute("aria-label", muted ? "Turn the sound on" : "Mute the sound"); button.title = muted ? "Sound is off" : "Sound is on";
      button.setAttribute("aria-pressed", String(muted));
    };
    draw(); button.addEventListener("click", () => { BQ.sound.toggle(); draw(); });
  };

  /* ---------- 4. Confetti ---------- */
  BQ.confetti = (box, count) => {
    if (calm) return;
    const wrap = document.createElement("div"); wrap.className = "bq-confetti"; wrap.setAttribute("aria-hidden", "true");
    for (let i = 0; i < (count || 60); i++) {
      const b = document.createElement("i");
      b.style.cssText = "left:" + Math.random() * 100 + "%;background:hsl(" + Math.floor(Math.random() * 360) + " 95% 62%);--x:" + (Math.random() * 30 - 15).toFixed(1) + "vw;--r:" + Math.floor(Math.random() * 900) + "deg;animation-duration:" + (1.8 + Math.random() * 1.8).toFixed(2) + "s;animation-delay:" + (Math.random() * 0.5).toFixed(2) + "s";
      wrap.appendChild(b);
    }
    box.appendChild(wrap); setTimeout(() => wrap.remove(), 4500);
  };

  /* ---------- 5. Connection ---------- */
  // hello() gives the first message, onMessage gets every message, onState(false) means "trying to reconnect".
  // room is the game server's address: "game" (worker/quiz-room.js) or "board" (worker/board-room.js).
  BQ.connect = (code, hello, onMessage, onState, room) => {
    let ws = null, tries = 0, done = false, ping = 0, again = 0;
    const open = () => {
      ws = new WebSocket((location.protocol === "https:" ? "wss://" : "ws://") + location.host + "/api/" + (room || "game") + "/" + code + "/ws");
      ws.onopen = () => { ws.send(JSON.stringify(hello())); clearInterval(ping); ping = setInterval(() => { if (ws.readyState === 1) ws.send("ping"); }, 25000); };
      ws.onmessage = (e) => {
        if (e.data === "pong") return;
        tries = 0; onState(true);
        const m = JSON.parse(e.data);
        if (m.t === "bye") done = true;
        onMessage(m);
      };
      ws.onclose = () => { clearInterval(ping); if (done) return; onState(false); clearTimeout(again); again = setTimeout(open, Math.min(6000, 400 * Math.pow(2, tries++))); };
    };
    open();
    // A phone that wakes up reconnects at once instead of waiting.
    const wake = () => { if (!done && !document.hidden && ws.readyState === 3) { clearTimeout(again); tries = 0; open(); } };
    document.addEventListener("visibilitychange", wake);
    return {
      send: (m) => { if (ws.readyState === 1) { ws.send(JSON.stringify(m)); return true; } return false; },
      stop: () => { done = true; document.removeEventListener("visibilitychange", wake); ws.close(); }
    };
  };

  // A countdown that calls onTick(secondsLeft, shareLeft) about 10 times a second. Used for "get ready" and for the question timer.
  BQ.timer = (ms, total, onTick, onEnd) => {
    const end = performance.now() + ms;
    const step = () => { const left = Math.max(0, end - performance.now()); onTick(Math.ceil(left / 1000), left / total); if (left <= 0) { clearInterval(id); if (onEnd) onEnd(); } };
    const id = setInterval(step, 100); step();
    return () => clearInterval(id);
  };
})();
