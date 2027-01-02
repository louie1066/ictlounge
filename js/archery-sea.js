/* Archery Quiz: the underwater scene behind the name entry and the final results (css/archery.css shows it only there).
   A shark chases a diver past the wreck of the Titanic. Both are drawn on one canvas that is never bigger than the screen,
   so that a phone does not run out of memory. The shark pictures come from scripts/draw_shark.py and the wreck from scripts/draw_titanic.py. */
(() => {
  "use strict";
  const small = () => innerWidth < 700;
  const fish = (colour) => '<svg viewBox="0 0 60 32" aria-hidden="true"><path fill="' + colour + '" d="M2 5l14 9C22 5 34 2 44 6c7 2.600 12 7 14 10-2 3-7 7.400-14 10-10 4-22 1-28-8L2 27l4-11z"/><circle cx="47" cy="13" r="2.600" fill="#06263f"/></svg>';
  const bed = () => {
    let d = '<svg viewBox="0 0 1200 220" preserveAspectRatio="xMidYMax slice" aria-hidden="true">';
    [[40, 150, "#1f9d6b"], [95, 100, "#37b679"], [150, 125, "#177f5a"], [330, 70, "#1f9d6b"], [860, 80, "#37b679"], [1040, 140, "#1f9d6b"], [1100, 180, "#177f5a"], [1160, 110, "#37b679"]].forEach(([x, h, c]) => {
      d += '<path class="bq-weed" fill="none" stroke="' + c + '" stroke-width="13" stroke-linecap="round" d="M' + x + " 220q-22 " + -h / 4 + " 0 " + -h / 2 + "t0 " + -h / 2 + '"/>';
    });
    [[235, "#ff6f8b"], [960, "#ff9f45"]].forEach(([x, c]) => { d += '<path fill="none" stroke="' + c + '" stroke-width="12" stroke-linecap="round" d="M' + x + " 215v-60m0 35l-28-26v-22m28 30l30-24v-28m-30 20v-24\"/>"; });
    return d + '<path fill="#d8b878" d="M0 220v-34q150-26 300-6t300 4t300-8t300 10v34z"/><path fill="#c29d5c" d="M0 220v-14q200-18 420 0t420-4t360 2v16z"/></svg>';
  };

  /* ---------- 1. The diver ---------- */
  // Two drawings, from the front and from the side. The @ letters are the places that move: arms, legs and flippers.
  const FRONT = '<svg viewBox="0 0 200 150" xmlns="http://www.w3.org/2000/svg" width="200" height="150"><g transform="translate(0 76) scale(1 @L) translate(0 -76)"><path fill="none" stroke="#141c26" stroke-width="13" stroke-linecap="round" d="M90 76L74 40"/><path fill="#f2b705" d="M68 44L50 10C58 2 70 0 78 6L82 38Z"/><path stroke="#a97c00" stroke-width="2" d="M60 10L72 40M70 8L77 38"/></g><g transform="matrix(-1 0 0 1 200 0)"><g transform="translate(0 76) scale(1 @L) translate(0 -76)"><path fill="none" stroke="#141c26" stroke-width="13" stroke-linecap="round" d="M90 76L74 40"/><path fill="#f2b705" d="M68 44L50 10C58 2 70 0 78 6L82 38Z"/><path stroke="#a97c00" stroke-width="2" d="M60 10L72 40M70 8L77 38"/></g></g><rect x="84" y="38" width="32" height="44" rx="14" fill="#c9d2d8"/><rect x="95" y="30" width="10" height="12" rx="3" fill="#6b7780"/><path fill="#1b2430" d="M62 88C66 70 82 64 100 64C118 64 134 70 138 88C134 108 120 118 100 118C80 118 66 108 62 88Z"/><g transform="rotate(@A 72 84)"><path fill="none" stroke="#1b2430" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" d="M72 84L40 96L22 66"/><path fill="none" stroke="#f2b705" stroke-width="3" d="M66 78L44 86"/><path fill="#e2a27c" d="M14 58C10 48 12 40 17 42L19 46C19 36 25 35 26 45C29 37 34 40 32 49C38 46 38 52 33 58C31 66 18 67 14 58Z"/></g><g transform="matrix(-1 0 0 1 200 0)"><g transform="rotate(@A 72 84)"><path fill="none" stroke="#1b2430" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" d="M72 84L40 96L22 66"/><path fill="none" stroke="#f2b705" stroke-width="3" d="M66 78L44 86"/><path fill="#e2a27c" d="M14 58C10 48 12 40 17 42L19 46C19 36 25 35 26 45C29 37 34 40 32 49C38 46 38 52 33 58C31 66 18 67 14 58Z"/></g></g><path fill="#141c26" d="M100 56C120 56 130 72 130 92C130 114 117 128 100 128C83 128 70 114 70 92C70 72 80 56 100 56Z"/><path fill="#e2a27c" d="M100 68C114 68 121 79 121 93C121 110 112 121 100 121C88 121 79 110 79 93C79 79 86 68 100 68Z"/><path fill="#0d1319" d="M76 80Q100 70 124 80L122 98Q112 106 105 99Q100 94 95 99Q88 106 78 98Z"/><path fill="#bfe9f2" d="M81 83Q100 76 119 83L117 96Q111 100 106 95Q100 89 94 95Q89 100 83 96Z"/><circle cx="90.5" cy="88" r="5.5" fill="#fff"/><circle cx="109.5" cy="88" r="5.5" fill="#fff"/><circle cx="90.5" cy="88.5" r="2" fill="#10202a"/><circle cx="109.5" cy="88.5" r="2" fill="#10202a"/><path fill="none" stroke="#7a4a30" stroke-width="2" stroke-linecap="round" d="M84 78l9-4M116 78l-9-4"/><path fill="none" stroke="#0d1319" stroke-width="5" d="M110 112C128 116 136 104 128 84"/><rect x="89" y="103" width="22" height="15" rx="7" fill="#2b3742"/><circle cx="100" cy="110.5" r="4" fill="#f2b705"/><g fill="none" stroke="#d8f4fa" stroke-opacity=".8" stroke-width="1.5"><circle cx="76" cy="58" r="5"/><circle cx="66" cy="44" r="3.5"/><circle cx="128" cy="54" r="4"/><circle cx="136" cy="38" r="6"/></g></svg>';
  const SIDE = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 150" width="200" height="150"><g transform="rotate(@K 84 84)"><path fill="none" stroke="#0f161e" stroke-width="13" stroke-linecap="round" d="M84 84L44 88"/><path fill="#c98f00" d="M48 82L8 70Q0 84 6 98L48 95Z"/></g><path fill="none" stroke="#141c26" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" d="M128 84L142 @H L172 @J"/><path fill="#1b2430" d="M76 78C84 66 120 64 140 70C150 76 148 92 136 96C116 100 90 98 78 92C72 88 72 82 76 78Z"/><path stroke="#f2b705" stroke-width="3" fill="none" d="M84 88Q110 94 134 88"/><rect x="80" y="50" width="52" height="19" rx="9.5" fill="#c9d2d8"/><rect x="130" y="54" width="10" height="10" rx="3" fill="#6b7780"/><path stroke="#0d1319" stroke-width="5" d="M94 50v24M118 50v24"/><g transform="rotate(@N 84 86)"><path fill="none" stroke="#1b2430" stroke-width="14" stroke-linecap="round" d="M84 86L44 86"/><path fill="#f2b705" d="M48 79L6 68Q-4 84 4 100L48 93Z"/><path stroke="#a97c00" stroke-width="2" d="M10 78L42 84M9 92L42 89"/></g><circle cx="156" cy="74" r="20" fill="#141c26"/><path fill="#e2a27c" d="M160 59Q175 62 175 76Q174 90 160 92Q150 84 150 75Q151 64 160 59Z"/><path fill="#0d1319" d="M140 66L176 60Q181 70 177 80L158 82L142 74Z"/><path fill="#bfe9f2" d="M157 66L173 64Q176 71 173 76L159 77Z"/><circle cx="166" cy="71" r="5" fill="#fff"/><circle cx="163.5" cy="71" r="2" fill="#10202a"/><path stroke="#7a4a30" stroke-width="2" stroke-linecap="round" d="M158 60l9-4"/><path fill="none" stroke="#0d1319" stroke-width="5" d="M172 88Q160 106 142 92Q134 80 138 62"/><rect x="164" y="80" width="17" height="13" rx="6" fill="#2b3742"/><circle cx="174" cy="86" r="3.5" fill="#f2b705"/><path fill="none" stroke="#1b2430" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" d="M126 86L146 @P L176 @Q"/><path fill="#e2a27c" d="M172 @R q12 -8 20 -2 q-4 4 -6 5 q6 3 4 7 q-10 4 -18 1z"/></svg>';
  const DW = 300, DH = 225, STEPS = 8;   // the size of one picture of the diver, and how many make one stroke
  function diver(art) {   // draws every step of the stroke once on a sheet
    const sheet = document.createElement("canvas"); sheet.width = DW * STEPS; sheet.height = DH; const g = sheet.getContext("2d");
    for (let k = 0; k < STEPS; k++) {
      const s = Math.sin(k / STEPS * 2 * Math.PI), n = (v) => v.toFixed(1), at = { A: n(-s * 15), L: n(0.9 + s * 0.2), K: n(s * 15), N: n(-s * 15), H: n(98 + s * 5), J: n(112 - s * 12), P: n(104 - s * 6), Q: n(96 + s * 12), R: n(94 + s * 12) };
      const img = new Image(); img.onload = () => g.drawImage(img, k * DW, 0, DW, DH); img.src = "data:image/svg+xml," + encodeURIComponent(art.replace(/@([A-Z])/g, (_, c) => at[c]));
    }
    return sheet;
  }

  /* ---------- 2. Where they can go ---------- */
  // view: which shark picture. way: 1 is to the right, -1 to the left. x, y: [start, end], in parts of the screen. size: [start, end], in parts of the shark's full width.
  // low: this one passes below the name box. It is left out when the results card fills a phone.
  const ROUTES = [
    { view: "front", way: -1, x: [0.55, 0.44], y: [0.15, 0.82], size: [0.05, 2.3], secs: 11 },
    { view: "front", way: 1, x: [0.36, 0.60], y: [0.17, 0.80], size: [0.05, 2.3], secs: 11 },
    { view: "slant", way: 1, x: [0.12, 1.75], y: [0.13, 0.86], size: [0.10, 1.35], secs: 11 },
    { view: "slant", way: -1, x: [0.86, -0.75], y: [0.13, 0.86], size: [0.10, 1.35], secs: 11 },
    { view: "side", way: 1, x: [-0.35, 1.4], y: [0.24, 0.15], size: [0.50, 0.50], secs: 9 },
    { view: "side", way: -1, x: [1.35, -0.4], y: [0.13, 0.25], size: [0.50, 0.50], secs: 9 },
    { view: "side", way: 1, x: [-0.45, 1.5], y: [0.78, 0.84], size: [0.66, 0.66], secs: 9, low: true },
    { view: "side", way: -1, x: [1.45, -0.5], y: [0.86, 0.77], size: [0.66, 0.66], secs: 9, low: true }
  ];
  const mix = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const lerp = (a, b, t) => a + (b - a) * t, clamp = (v) => Math.min(1, Math.max(0, v));

  /* ---------- 3. The chase ---------- */
  function chase(sea) {
    const cv = sea.querySelector(".bq-chase"), g = cv.getContext("2d"), sheets = {}, SMALL = small(), CW = SMALL ? 384 : 560, CH = SMALL ? 240 : 352, FRAMES = 16, BEAT = 1500;   // BEAT: one beat of the tail, in milliseconds
    let deck = [], run = null, last = null, before = 0, W = 0, H = 0;
    const drop = () => { if (run) run.shark.src = ""; run = null; };   // lets go of the big picture at once
    function next() {   // every route is used once, in a random order, before any comes round again, and never the same one twice in a row
      drop(); const over = sea.parentNode.querySelector(".ar-end") && small(), ok = (r) => !(over && r.low);
      if (!deck.some(ok)) { deck = deck.concat(mix(ROUTES)); if (deck[deck.length - 1] === last) deck.unshift(deck.pop()); }
      let i = deck.length - 1; while (!ok(deck[i])) i--;
      const r = last = deck.splice(i, 1)[0], shark = new Image(); shark.src = "../images/archery-shark-" + r.view + (SMALL ? "-small" : "") + ".webp";   // one sheet at a time, to save memory
      const art = r.view === "side" ? "side" : "front"; if (!sheets[art]) sheets[art] = diver(art === "side" ? SIDE : FRONT);
      run = { r: r, shark: shark, diver: sheets[art], start: 0, shift: (Math.random() - 0.5) * 0.06, over: over };
    }
    // Where something is, t of the way along the route. Things grow as they do when they swim towards us at a steady speed: slowly at first, then fast.
    function place(t) {
      const r = run.r, size = 1 / lerp(1 / r.size[0], 1 / r.size[1], t), k = r.size[0] === r.size[1] ? t : (size - r.size[0]) / (r.size[1] - r.size[0]), y = run.over ? [0.10, 0.13] : r.y;
      return { x: lerp(r.x[0], r.x[1], k) * W, y: (lerp(y[0], y[1], k) + run.shift * (1 - k)) * H, size: size };
    }
    function draw(now) {
      const full = small() ? W * 1.2 : Math.min(W * 0.62, 860), r = run.r, t = (now - run.start) / (r.secs * 1000), turn = now / 1000;
      g.clearRect(0, 0, W, H);
      const one = (img, sx, sw, sh, sy, p, w, tilt, flip, alpha) => {
        if (alpha <= 0) return; g.save(); g.globalAlpha = alpha; g.translate(p.x, p.y); g.rotate(tilt); if (flip) g.scale(-1, 1);
        const h = w * sh / sw; g.drawImage(img, sx, sy, sw, sh, -w / 2, -h / 2, w, h); g.restore();
      };
      const head = r.view === "front", side = r.view === "side", slope = Math.atan2((r.y[1] - r.y[0]) * H, Math.abs(r.x[1] - r.x[0]) * W) * (side && !run.over ? 1 : 0) * r.way;
      const shark = () => {
        if (!run.shark.naturalWidth || t >= 1) return; const p = place(t), f = Math.floor(now / BEAT * FRAMES) % FRAMES, w = full * p.size;
        p.x += Math.sin(turn * 1.9) * w * 0.05; p.y += Math.sin(turn * 1.3) * w * 0.02;   // weaves from side to side, and leans into each turn
        one(run.shark, f % 4 * CW, CW, CH, Math.floor(f / 4) * CH, p, w, slope + Math.cos(turn * 1.9) * 0.05, !head && r.way < 0, clamp(t * 7) * (head ? clamp((1 - t) * 14) : 1));
      };
      const person = () => {
        const d = clamp(side ? t : t * 1.06 + 0.035), p = place(d), w = full * (side ? 0.20 : p.size * 0.38), f = Math.floor(now / (side ? 620 : 800) * STEPS) % STEPS, veer = head ? Math.max(0, d - 0.55) / 0.45 : 0;
        if (d >= 1) return;
        if (side) { p.x += r.way * full * p.size * 0.72; p.y += Math.sin(turn * 2.6) * H * 0.012; }   // just out of reach
        else if (head) { p.x += r.way * full * (p.size * 0.52 + veer * veer * 1.6); p.y += full * p.size * 0.10; }   // gets away to the side
        else { p.x += r.way * full * p.size * 0.62; p.y += full * p.size * 0.14; }
        one(run.diver, f * DW, DW, DH, 0, p, w, slope + Math.sin(turn * 2.2) * 0.10 + (r.view === "slant" ? -r.way * 0.35 : 0), side && r.way < 0, clamp(t * 7));
      };
      shark(); person(); return t;
    }
    function step(now) {
      if (!sea.isConnected) return;   // the game is closed
      if (!sea.clientWidth) { if (W) { cv.width = cv.height = 0; W = 0; drop(); } setTimeout(() => requestAnimationFrame(step), 400); return; }   // hidden while the game is played: gives its memory back
      requestAnimationFrame(step); if (small() && now - before < 30) return; before = now;   // about 30 pictures a second are enough on a phone
      const D = Math.min(small() ? 1.5 : 2, devicePixelRatio || 1);
      if (W !== sea.clientWidth || H !== sea.clientHeight) { W = sea.clientWidth; H = sea.clientHeight; cv.width = Math.round(W * D); cv.height = Math.round(H * D); g.setTransform(D, 0, 0, D, 0, 0); g.imageSmoothingQuality = SMALL ? "low" : "high"; }
      if (!run) next();
      if (!run.start) { if (!run.shark.complete) return; run.start = now + 300; }
      if (now < run.start) { g.clearRect(0, 0, W, H); return; }
      if (draw(now) >= 1.04) { g.clearRect(0, 0, W, H); next(); }
    }
    requestAnimationFrame(step);
  }

  /* ---------- 4. The whole scene ---------- */
  const sea = (box) => {
    const sea = document.createElement("div"); sea.className = "bq-sea"; sea.setAttribute("aria-hidden", "true");
    const any = (a, b) => (a + Math.random() * (b - a)).toFixed(1);
    sea.innerHTML = '<i class="bq-rays"></i><img class="bq-wreck" src="../images/archery-titanic.webp" alt="" width="800" height="608"><canvas class="bq-chase"></canvas>' + Array.from({ length: small() ? 12 : 22 }, () => '<i class="bq-bubble" style="left:' + any(1, 99) + "%;width:" + any(6, 22) + "px;animation-duration:" + any(7, 16) + "s;animation-delay:-" + any(0, 16) + 's"></i>').join("") +
      [["#ffd84d", 18, 26, 0], ["#ff8a5b", 38, 34, 1], ["#6dffc4", 62, 30, 0], ["#ff86c8", 78, 42, 1]].map(([c, top, secs, back]) => '<span class="bq-fish' + (back ? " is-back" : "") + '" style="top:' + top + "%;animation-duration:" + secs + "s;animation-delay:-" + any(0, secs) + 's">' + fish(c) + "</span>").join("") + bed();
    box.appendChild(sea);
    if (!matchMedia("(prefers-reduced-motion: reduce)").matches) chase(sea);
  };
  window.ArcherySea = sea;
})();
