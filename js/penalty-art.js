/* Penalty Shootout, the pictures: everything is drawn here with canvas shapes, so there are no image files. js/penalty-game.js decides
   where the ball and the people are, and calls these.
   1. Size and camera   2. Colours and simple shapes   3. The stadium and the pitch   4. The goal   5. The ball   6. People
   7. Crosshair, power meter and time bar */
window.PenaltyArt = function (E) {
  "use strict";
  const A = {}, TAU = Math.PI * 2, FONT = "px Verdana, sans-serif";
  const lerp = (a, b, t) => a + (b - a) * t, between = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)], clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  /* ---------- 1. Size and camera ---------- */
  // Positions are in metres: x across, y up, z away from the penalty spot. The goal line is at z = 11. The camera is 12 m behind the ball
  // and 3.9 m up, so the person taking the penalty never hides the goal.
  const FAR = 11, BACK = 12, EYE = 3.9, NET = 1.5;
  let c, W, H, unit, top0, old = "", layers = null;   // unit: pixels for one metre at the goal, top0: the height of the horizon
  const P = (x, y, z) => { const k = unit * (FAR + BACK) / (z + BACK); return [W / 2 + x * k, top0 + (EYE - y) * k, k]; };
  A.FAR = FAR; A.BACK = BACK; A.NET = NET; A.P = P; A.reset = () => { old = ""; };
  A.size = (el) => {
    if (!el || !el.clientWidth || !el.clientHeight) return false;
    const d = Math.min(2, window.devicePixelRatio || 1), now = el.clientWidth + "x" + el.clientHeight + "x" + d; c = el.getContext("2d");
    if (now !== old || el.width !== Math.round(el.clientWidth * d)) {
      old = now; A.W = W = el.clientWidth; A.H = H = el.clientHeight; el.width = Math.round(W * d); el.height = Math.round(H * d);
      A.unit = unit = Math.min(W / 10.2, H / 8.7); top0 = unit * -0.25 + (H - unit * 8.7) * 0.55; layers = scenery(d);
    }
    c.setTransform(d, 0, 0, d, 0, 0); return true;
  };

  /* ---------- 2. Colours and simple shapes ---------- */
  const tones = {};   // tone("#ff0000", 0.3) is lighter, tone("#ff0000", -0.3) is darker
  const tone = (hex, t) => tones[hex + t] || (tones[hex + t] = "rgb(" + [1, 3, 5].map((i) => Math.round(lerp(parseInt(hex.slice(i, i + 2), 16), t > 0 ? 255 : 8, Math.abs(t)))).join() + ")");
  const path = (g, pts) => { g.beginPath(); pts.forEach((p, i) => g[i ? "lineTo" : "moveTo"](p[0], p[1])); };
  const line = (g, pts, wide, colour) => { path(g, pts); g.lineWidth = wide; g.strokeStyle = colour; g.lineCap = g.lineJoin = "round"; g.stroke(); };
  const dot = (g, x, y, rx, ry, turn, fill) => { g.beginPath(); g.ellipse(x, y, rx, ry, turn, 0, TAU); g.fillStyle = fill; g.fill(); };
  const box = (x, y, w, h, r) => { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); };
  const fade = (g, x, y, r, stops) => { const f = g.createRadialGradient(x, y, 0, x, y, r); stops.forEach((s) => f.addColorStop(s[0], s[1])); return f; };
  const down = (g, y0, y1, stops) => { const f = g.createLinearGradient(0, y0, 0, y1); stops.forEach((s) => f.addColorStop(s[0], s[1])); return f; };

  /* ---------- 3. The stadium and the pitch ---------- */
  // Drawn once for each size, in four layers: the empty stand, two halves of the crowd (so they can jump after a goal), and the boards
  // with the pitch. The crowd is drawn at half size and stretched, which makes it slightly out of focus.
  function scenery(d) {
    let seed = 7; const r = () => (seed = seed * 16807 % 2147483647) / 2147483647, any = (list) => list[Math.floor(r() * list.length)];
    const layer = (s) => { const el = document.createElement("canvas"); el.width = Math.ceil(W * s); el.height = Math.ceil(H * s); const g = el.getContext("2d"); g.setTransform(s, 0, 0, s, 0, 0); return [el, g]; };
    const [stand, g0] = layer(d), [crowdA, g1] = layer(d / 2), [crowdB, g2] = layer(d / 2), [front, g3] = layer(d);
    const foot = P(0, 0, 17)[1], board = P(0, 0.95, 17)[1], roof = Math.max(-unit, board - unit * 5.2), step = Math.max(5, unit * 0.27);
    // Sky, roof and floodlights. A wide screen shows only the crowd.
    g0.fillStyle = down(g0, 0, Math.max(1, board), [[0, "#060a22"], [1, "#22356f"]]); g0.fillRect(0, 0, W, board);
    if (roof > 0) {
      g0.fillStyle = "#0a1130"; g0.fillRect(0, roof - unit * 0.55, W, unit * 0.55); g0.strokeStyle = "rgba(150,175,235,.28)"; g0.lineWidth = 1.2; g0.beginPath();
      for (let x = 0; x < W; x += unit * 0.55) { g0.moveTo(x, roof - unit * 0.05); g0.lineTo(x + unit * 0.275, roof - unit * 0.5); g0.lineTo(x + unit * 0.55, roof - unit * 0.05); } g0.moveTo(0, roof - unit * 0.05); g0.lineTo(W, roof - unit * 0.05); g0.moveTo(0, roof - unit * 0.5); g0.lineTo(W, roof - unit * 0.5); g0.stroke();
    }
    g0.fillStyle = down(g0, roof, board, [[0, "#0b1233"], [1, "#1c2958"]]); g0.fillRect(0, roof, W, board - roof);
    // Rows of seats and people. Rows further up are further away, so they are darker.
    const shirts = ["#e9edf5", "#d9483b", "#2f7fd1", "#f0b429", "#2fa58a", "#7d5bbe", "#46506e", "#c9527f"], skins = ["#f0c39c", "#c98f67", "#8d5a3b", "#5d3a26"], hairs = ["#20150f", "#4a2d18", "#7a4d22", "#c79a4b", "#101018"], aisle = unit * 3.6;
    const people = []; let row = 0; for (let y = board - step * 0.4; y > (roof > 0 ? roof + step * 0.5 : -step); y -= step * 0.92, row++) {
      const high = clamp((board - y) / (unit * 5.2), 0, 1), dark = -0.42 - high * 0.33;
      if (row === 9) { y -= step * 0.5; g0.fillStyle = "#0a1030"; g0.fillRect(0, y - step * 0.2, W, step * 0.9); g0.fillStyle = "rgba(110,200,255,.55)"; g0.fillRect(0, y + step * 0.1, W, Math.max(1.5, step * 0.12)); y -= step * 0.6; continue; }   // the gap between the two tiers
      g0.fillStyle = "rgba(255,255,255,.05)"; g0.fillRect(0, y + step * 0.32, W, 1);
      for (let x = (row % 2) * step * 0.42 - step; x < W + step; x += step * 0.84) {
        const at = ((x - W / 2 + aisle * 50.5) % aisle) / step; if (at < 0.8 || r() < 0.05) continue;   // the stairs, and a few empty seats
        const g = r() < 0.5 ? g1 : g2, px = x + (r() - 0.5) * step * 0.2, py = y + (r() - 0.5) * step * 0.16, s = step * 0.3, skin = tone(any(skins), dark), shirt = tone(any(shirts), dark);
        people.push(() => {
        if (r() < 0.12) [-1, 1].forEach((e) => line(g, [[px + e * s * 1.1, py + s * 1.6], [px + e * s * 1.5, py - s * 1.3]], s * 0.5, skin));   // arms up
        dot(g, px, py + s * 2.1, s * 1.3, s * 1.45, 0, shirt); dot(g, px, py, s * 0.74, s * 0.88, 0, skin);
        g.fillStyle = tone(any(hairs), dark / 2); g.beginPath(); g.ellipse(px, py - s * 0.12, s * 0.8, s * 0.86, 0, Math.PI, TAU); g.fill();
        });
      }
    }
    people.reverse().forEach((f) => f());   // the back rows first, so nobody's head is covered
    for (let x = W / 2 - aisle * Math.ceil(W / aisle); x < W + aisle; x += aisle) { const m = x + aisle / 2 + step * 0.35; g0.fillStyle = "rgba(190,205,240,.1)"; for (let y = roof; y < board; y += step * 0.46) g0.fillRect(m - step * 0.36, y, step * 0.72, step * 0.2); }
    if (roof > 0) for (let i = 0; i < 9; i++) { const x = W * (i + 0.5) / 9, y = roof - unit * 0.3; [g0, g3].forEach((g, n) => { const big = unit * (n ? 2.6 : 0.8); g.fillStyle = fade(g, x, y, big, n ? [[0, "rgba(215,230,255,.1)"], [1, "rgba(215,230,255,0)"]] : [[0, "#fff"], [0.2, "rgba(240,246,255,.9)"], [0.4, "rgba(200,220,255,.25)"], [1, "rgba(200,220,255,0)"]]); g.fillRect(x - big, y - big, big * 2, big * 2); }); }
    // The boards behind the goal, lit like screens.
    const g = g3, bh = foot - board; g.fillStyle = down(g, board, foot, [[0, "#1b2c7c"], [0.5, "#142262"], [1, "#0b143f"]]); g.fillRect(0, board, W, bh); g.fillStyle = "rgba(160,200,255,.7)"; g.fillRect(0, board, W, Math.max(1, bh * 0.05));
    g.font = "800 " + Math.max(8, bh * 0.44) + FONT; g.textBaseline = "middle"; g.textAlign = "left"; const words = "COMPUTE LOUNGE", tw = g.measureText(words).width, bar = bh * 0.2, gap = tw + bar * 9;
    for (let x = W / 2 - tw / 2 - gap * Math.ceil(W / gap); x < W; x += gap) {
      g.fillStyle = "rgba(196,214,255,.82)"; g.fillText(words, x, board + bh * 0.53);
      ["#ff5a5f", "#ff9f1c", "#ffe14d", "#2fd27a", "#35b6ff"].forEach((col, i) => { const a = x + tw + bar * (2 + i), t = board + bh * 0.33, b = board + bh * 0.71; path(g, [[a + bar * 0.6, t], [a + bar * 1.35, t], [a + bar * 0.75, b], [a, b]]); g.fillStyle = col; g.globalAlpha = 0.85; g.fill(); g.globalAlpha = 1; });
    }
    // Grass: mown stripes both ways, then thousands of blades.
    g.fillStyle = down(g, foot, H, [[0, "#1f7a35"], [0.35, "#2b9443"], [1, "#237f38"]]); g.fillRect(0, foot, W, H - foot);
    const quad = (x0, x1, z0, z1, col) => { path(g, [P(x0, 0, z0), P(x1, 0, z0), P(x1, 0, z1), P(x0, 0, z1)]); g.fillStyle = col; g.fill(); }, near = BACK * -1 + 23 * EYE * unit / Math.max(1, H - top0) - 0.3;   // near: the grass at the bottom of the screen
    for (let i = 0, z = 17; z > near; z -= 2.75, i++) if (i % 2) quad(-60, 60, z, Math.max(near, z - 2.75), "rgba(196,255,150,.13)");
    for (let i = -12; i < 12; i += 2) quad((i - 0.5) * 2.75, (i + 0.5) * 2.75, 17, near, "rgba(4,50,22,.12)");
    for (let i = 0; i < Math.min(9000, W * H / 70); i++) { const y = foot + (H - foot) * Math.pow(r(), 0.8), x = r() * W, l = 1 + (y - foot) / (H - foot) * unit * 0.11; g.strokeStyle = r() < 0.5 ? "rgba(190,245,140,.14)" : "rgba(3,45,18,.17)"; g.lineWidth = 0.8 + l * 0.06; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * l * 0.8, y - l); g.stroke(); }
    g.fillStyle = down(g, foot, foot + unit * 0.5, [[0, "rgba(3,20,20,.5)"], [1, "rgba(3,20,20,0)"]]); g.fillRect(0, foot, W, unit * 0.5);
    [[0, FAR - 0.5, 2.3, 0.2], [0, 0, 0.75, 0.22]].forEach((s) => { const p = P(s[0], 0, s[1]); g.save(); g.translate(p[0], p[1]); g.scale(1, 0.2); g.fillStyle = fade(g, 0, 0, s[2] * p[2], [[0, "rgba(128,104,52," + s[3] * 1.6 + ")"], [1, "rgba(128,104,52,0)"]]); g.fillRect(-s[2] * p[2], -s[2] * p[2], 2 * s[2] * p[2], 2 * s[2] * p[2]); g.restore(); });   // worn grass
    const white = "rgba(246,252,246,.9)"; quad(-40, 40, FAR + 0.07, FAR - 0.07, white); quad(-9.16, 9.16, 5.57, 5.43, white); [-9.16, 9.16].forEach((x) => quad(x - 0.07, x + 0.07, FAR, 5.43, white));
    const spot = P(0, 0, 0); dot(g, spot[0], spot[1], spot[2] * 0.17, spot[2] * 0.055, 0, "#f7fcf7");
    // Light in the middle, darker corners.
    const mid = P(0, 0, 6); g.fillStyle = fade(g, mid[0], mid[1], Math.max(W, H) * 0.75, [[0, "rgba(255,255,220,.13)"], [0.45, "rgba(255,255,220,0)"], [0.6, "rgba(0,8,30,0)"], [1, "rgba(0,8,30,.42)"]]); g.fillRect(0, 0, W, H);
    return { stand: stand, a: crowdA, b: crowdB, front: front, board: board, roof: Math.max(0, roof) };
  }
  // joy: 0 to 1, how much the crowd is jumping. t: seconds, for the movement.
  A.background = (joy, t) => {
    const L = layers, up = (s) => -Math.abs(Math.sin(t * 7 + s)) * unit * 0.13 * joy; c.clearRect(0, 0, W, H);
    c.drawImage(L.stand, 0, 0, W, H); c.drawImage(L.a, 0, up(0), W, H); c.drawImage(L.b, 0, up(1.6), W, H);
    if (joy > 0.05) for (let i = 0; i < 14; i++) {   // small, soft camera lights
      const n = Math.floor(t * 1.6 + i * 0.37), k = (t * 1.6 + i * 0.37) % 1, h = (s) => { const v = Math.sin(n * 12.9 + i * 78.2 + s) * 43758.5; return v - Math.floor(v); };
      const x = h(1) * W, y = lerp(L.roof, L.board, h(2)), size = unit * 0.3; c.globalAlpha = Math.sin(k * Math.PI) * joy * 0.8; c.fillStyle = fade(c, x, y, size, [[0, "#fff"], [0.2, "rgba(255,255,255,.7)"], [1, "rgba(255,255,255,0)"]]); c.fillRect(x - size, y - size, size * 2, size * 2); c.globalAlpha = 1;
    }
    c.drawImage(L.front, 0, 0, W, H);
  };

  /* ---------- 4. The goal ---------- */
  // push: { x, y, size } bends the net away from the point where the ball hits.
  A.net = (push) => {
    const X1 = 38, Y1 = 13, X = E.POST, at = (i, j) => {
      const u = i / X1, v = j / Y1; let x = lerp(-X, X, u), y = E.BAR * (1 - v), z = FAR + NET * (0.5 + 0.5 * Math.pow(v, 0.7)), k = 0; y -= Math.sin(u * Math.PI * 6) ** 2 * 0.03 * (1 - v);
      if (push) { k = push.size * Math.exp(-((x - push.x) ** 2 + (y - push.y) ** 2) / 1.1); x += (push.x - x) * k * 0.35; y += (push.y - y) * k * 0.35 + k * 0.16; z += k * 1.7; }
      return P(x, y, z);
    }, G = Array.from({ length: X1 + 1 }, (_, i) => Array.from({ length: Y1 + 1 }, (_, j) => at(i, j)));
    path(c, [G[0][0], G[X1][0], G[X1][Y1], G[0][Y1]]); c.fillStyle = "rgba(8,16,48,.2)"; c.fill();
    line(c, [P(-X, 0, FAR), G[0][Y1], G[X1][Y1], P(X, 0, FAR)], Math.max(1.5, unit * 0.045), "#b9c3d6"); [0, X1].forEach((i) => line(c, [P(i ? X : -X, E.BAR, FAR), G[i][0], G[i][Y1]], Math.max(1.2, unit * 0.035), "#aab5ca"));
    c.beginPath(); const run = (pts) => pts.forEach((p, i) => c[i ? "lineTo" : "moveTo"](p[0], p[1]));
    G.forEach(run); for (let j = 0; j <= Y1; j++) run(G.map((col) => col[j]));
    for (let j = 1; j < Y1; j++) [0, X1].forEach((i) => run([P(i ? X : -X, E.BAR * (1 - j / Y1), FAR), G[i][j]]));
    for (let i = 0; i <= X1; i++) run([P(lerp(-X, X, i / X1), E.BAR, FAR), G[i][0]]);
    [0.33, 0.66].forEach((t) => { run([between(P(-X, E.BAR, FAR), G[0][0], t), between(P(X, E.BAR, FAR), G[X1][0], t)]); [0, X1].forEach((i) => run([between(P(i ? X : -X, E.BAR, FAR), G[i][0], t), between(P(i ? X : -X, 0, FAR), G[i][Y1], t)])); });
    c.lineWidth = Math.max(0.5, unit * 0.011); c.strokeStyle = "rgba(240,246,255,.55)"; c.stroke();
  };
  A.frame = () => {   // round posts: a dark edge, grey, then a white strip on the side facing the light
    const o = 0.06, w = Math.max(4, unit * 0.13), pts = [P(-E.POST - o, 0, FAR), P(-E.POST - o, E.BAR + o, FAR), P(E.POST + o, E.BAR + o, FAR), P(E.POST + o, 0, FAR)];
    [0, 3].forEach((i) => { const p = pts[i]; path(c, [[p[0] - w / 2, p[1]], [p[0] + w / 2, p[1]], [p[0] + w * 3.4, p[1] + w * 2.6], [p[0] + w * 2.6, p[1] + w * 2.6]]); c.fillStyle = "rgba(0,25,10,.25)"; c.fill(); });
    const part = (wide, move, col) => { path(c, pts.map((p) => [p[0] + move, p[1] + move])); c.lineWidth = wide; c.strokeStyle = col; c.lineCap = "butt"; c.lineJoin = "round"; c.stroke(); };
    part(w + 1.6, 0, "rgba(14,22,52,.75)"); part(w, 0, "#a9b5cb"); part(w * 0.74, -w * 0.1, "#dfe6f1"); part(w * 0.4, -w * 0.18, "#ffffff");
  };

  /* ---------- 5. The ball ---------- */
  // A real football: 12 black pentagons joined by seams, turned in 3D. Its corners are one third along each edge of an icosahedron.
  const GOLD = (1 + Math.sqrt(5)) / 2, V = []; [-1, 1].forEach((a) => [-GOLD, GOLD].forEach((b) => V.push([0, a, b], [a, b, 0], [b, 0, a])));
  const unitOf = (v) => { const l = Math.hypot(v[0], v[1], v[2]); return [v[0] / l, v[1] / l, v[2] / l]; }, third = (a, b) => unitOf([0, 1, 2].map((i) => (2 * a[i] + b[i]) / 3)), close = (a, b) => Math.abs(Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) - 2) < 0.01, SEAMS = [];
  V.forEach((a, i) => V.forEach((b, j) => { if (j > i && close(a, b)) SEAMS.push([third(a, b), third(b, a)]); }));
  const PENTAGONS = V.map((a) => {   // the five corners in order round the middle
    const n = unitOf(a), pts = V.filter((b) => close(a, b)).map((b) => third(a, b)), e = unitOf([pts[0][0] - n[0], pts[0][1] - n[1], pts[0][2] - n[2]]), f = [n[1] * e[2] - n[2] * e[1], n[2] * e[0] - n[0] * e[2], n[0] * e[1] - n[1] * e[0]], turn = (p) => Math.atan2(p[0] * f[0] + p[1] * f[1] + p[2] * f[2], p[0] * e[0] + p[1] * e[1] + p[2] * e[2]);
    return { n: n, pts: pts.sort((p, q) => turn(p) - turn(q)) };
  });
  A.ball = (b, spin) => {
    if (b.z < -BACK + 1) return; const p = P(b.x, b.y, b.z), s = P(b.x, 0, b.z), r = Math.max(3.2, p[2] * E.BALL), high = clamp(b.y / 2.5, 0, 1);
    c.save(); c.translate(s[0], s[1]); c.scale(1, 0.32); const sr = r * (1.25 + high * 0.6); c.fillStyle = fade(c, 0, 0, sr, [[0, "rgba(0,20,8," + (0.62 - high * 0.35) + ")"], [0.55, "rgba(0,20,8," + (0.4 - high * 0.22) + ")"], [1, "rgba(0,20,8,0)"]]); c.fillRect(-sr, -sr, sr * 2, sr * 2); c.restore();
    const cs = Math.cos(-spin), sn = Math.sin(-spin), ct = Math.cos(0.42), st = Math.sin(0.42);
    const look = (v) => { const y = v[1] * cs - v[2] * sn, z = v[1] * sn + v[2] * cs; return [v[0] * ct - y * st, v[0] * st + y * ct, z]; };   // z above 0 is the side we see
    const put = (v) => { const q = look(v), l = q[2] < 0 ? Math.hypot(q[0], q[1]) || 1 : 1; return [p[0] + q[0] / l * r, p[1] - q[1] / l * r]; };
    c.save(); c.beginPath(); c.arc(p[0], p[1], r, 0, TAU); c.fillStyle = "#fbfcff"; c.fill(); c.clip();
    c.lineWidth = Math.max(0.6, r * 0.055); c.strokeStyle = "#8c96ac"; c.beginPath(); SEAMS.forEach((e) => { if (look(e[0])[2] > -0.1 && look(e[1])[2] > -0.1) { const m = put(e[0]), n = put(e[1]); c.moveTo(m[0], m[1]); c.lineTo(n[0], n[1]); } }); c.stroke();
    PENTAGONS.forEach((q) => { if (look(q.n)[2] > -0.3) { path(c, q.pts.map(put)); c.closePath(); c.fillStyle = "#1c2338"; c.fill(); } });
    c.fillStyle = fade(c, p[0] - r * 0.38, p[1] - r * 0.45, r * 1.65, [[0, "rgba(255,255,255,.5)"], [0.25, "rgba(255,255,255,0)"], [0.55, "rgba(20,30,70,.1)"], [1, "rgba(10,18,50,.68)"]]); c.fillRect(p[0] - r, p[1] - r, r * 2, r * 2); c.restore();
    c.lineWidth = Math.max(0.7, r * 0.05); c.strokeStyle = "rgba(14,20,45,.7)"; c.beginPath(); c.arc(p[0], p[1], r, 0, TAU); c.stroke();
  };
  // The blur behind a ball in flight. list: where it was, newest first.
  A.trail = (list) => list.forEach((b, i) => { const p = P(b.x, b.y, b.z); dot(c, p[0], p[1], p[2] * E.BALL * (1 - i * 0.09), p[2] * E.BALL * (1 - i * 0.09), 0, "rgba(255,255,255," + 0.17 * (1 - i / list.length) + ")"); });
  A.turf = (t) => { for (let i = 0; i < 16; i++) { const a = (i * 2.39) % 1.9 - 0.95, v = 0.7 + (i * 0.73) % 1.1, y = v * 0.9 * t - 4.9 * t * t; if (y < 0) continue; const p = P(a * v * t * 1.5, y, v * t), s = p[2] * 0.015; dot(c, p[0], p[1], s, s * 1.7, i + t * 9, i % 3 ? "#1f6d30" : "#6b5327"); } };   // bits of grass from the kick

  /* ---------- 6. People ---------- */
  // q: points in metres { hip, chest, head, handL, handR, kneeL, kneeR, footL, footR }, each [x, y]. z: how far away.
  // k: colours and kit { shirt, trim, shorts, socks, skin, hair, boots, gloves, number, name, size }. size 1.1 is 10% bigger. With gloves, he faces us.
  const NECK = 0.285;   // metres from the goalkeeper's chest to the middle of his head
  A.person = (q, z, k) => {
    if (k.size) { const o = {}; for (const n in q) o[n] = [q[n][0] / k.size, q[n][1] / k.size]; q = o; }   // the points are real metres, and the body is drawn bigger round them
    if (k.gloves) { const d = Math.hypot(q.head[0] - q.chest[0], q.head[1] - q.chest[1]); if (d > NECK) q = Object.assign({}, q, { head: between(q.chest, q.head, NECK / d) }); }   // the goalkeeper's neck is never longer than this
    const big = k.size || 1, m = P(0, 0, z)[2] * big, px = (p) => P(p[0] * big, p[1] * big, z), faces = !!k.gloves, edge = 0.014;
    // A part of the body: wide at one end, narrower at the other, with light from the top left.
    const part = (a, b, ra, rb, col, flat) => {
      const A1 = px(a), B1 = px(b), t = Math.atan2(B1[1] - A1[1], B1[0] - A1[0]), R = Math.max(ra, rb) * m, sx = -Math.sin(t), sy = Math.cos(t), s = sx * 0.55 + sy < 0 ? 1 : -1, mx = (A1[0] + B1[0]) / 2, my = (A1[1] + B1[1]) / 2;
      c.beginPath(); c.arc(A1[0], A1[1], ra * m, t + Math.PI / 2, t + Math.PI * 1.5); c.arc(B1[0], B1[1], rb * m, t - Math.PI / 2, t + Math.PI / 2); c.closePath();
      if (flat) c.fillStyle = col; else { const f = c.createLinearGradient(mx + sx * R * s, my + sy * R * s, mx - sx * R * s, my - sy * R * s); f.addColorStop(0, tone(col, 0.28)); f.addColorStop(0.4, col); f.addColorStop(1, tone(col, -0.42)); c.fillStyle = f; }
      c.fill();
    };
    const limb = (list) => { list.forEach((l) => part(l[0], l[1], l[2] + edge, l[3] + edge, "rgba(12,16,38,.8)", true)); list.forEach((l) => part(l[0], l[1], l[2], l[3], l[4])); };
    const band = (a, b, t, r, w) => {   // a stripe round a sleeve or a sock
      const o = between(a, b, t), L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, n = [-(b[1] - a[1]) / L * r, (b[0] - a[0]) / L * r], i = px([o[0] - n[0], o[1] - n[1]]), j = px([o[0] + n[0], o[1] + n[1]]); c.beginPath(); c.moveTo(i[0], i[1]); c.lineTo(j[0], j[1]); c.lineWidth = w * m; c.lineCap = "butt"; c.strokeStyle = k.trim; c.stroke();
    };
    const ux = q.chest[0] - q.hip[0], uy = q.chest[1] - q.hip[1], len = Math.hypot(ux, uy) || 1, u = [ux / len, uy / len], v = [u[1], -u[0]], on = (a, b) => [q.hip[0] + u[0] * a * len + v[0] * b, q.hip[1] + u[1] * a * len + v[1] * b];   // on(0 at the hips to 1 at the chest, distance to the right)
    // Shadows: a soft one below, and long faint ones from the floodlights.
    const g0 = P(q.hip[0] * big, 0, z), high = clamp((Math.min(q.footL[1], q.footR[1], q.hip[1] - 0.3)) * 0.6, 0, 0.6), wide = m * (0.42 + Math.abs(ux) * 0.9); c.save(); c.translate(g0[0], g0[1]);
    [[0.35, 1.5], [Math.PI - 0.35, 1.5]].forEach((s) => { c.save(); c.scale(1, 0.4); c.rotate(s[0]); const f = c.createLinearGradient(0, 0, m * s[1], 0); f.addColorStop(0, "rgba(0,22,8,.26)"); f.addColorStop(1, "rgba(0,22,8,0)"); c.fillStyle = f; c.beginPath(); c.ellipse(m * s[1] / 2, 0, m * s[1] / 2, m * 0.2, 0, 0, TAU); c.fill(); c.restore(); });
    c.scale(1, 0.24); c.fillStyle = fade(c, 0, 0, wide, [[0, "rgba(0,18,6," + (0.62 - high * 0.5) + ")"], [0.6, "rgba(0,18,6," + (0.36 - high * 0.3) + ")"], [1, "rgba(0,18,6,0)"]]); c.fillRect(-wide, -wide, wide * 2, wide * 2); c.restore();

    const leg = (s, e) => {
      const h = on(0, e * 0.085), kn = q["knee" + s], f = q["foot" + s], L = Math.hypot(f[0] - kn[0], f[1] - kn[1]) || 1, d = [(f[0] - kn[0]) / L, (f[1] - kn[1]) / L], toe = [f[0] + d[0] * 0.02 + (faces ? e * 0.075 : e * 0.02), f[1] + d[1] * 0.02 - (faces ? 0 : 0.005)], calf = between(kn, f, 0.32);
      limb([[between(kn, f, 0.86), f, 0.05, 0.062, k.boots], [f, toe, 0.062, 0.052, k.boots], [h, kn, 0.108, 0.07, k.skin], [kn, calf, 0.068, 0.074, k.skin], [between(kn, f, 0.2), calf, 0.074, 0.08, k.socks], [calf, between(kn, f, 0.88), 0.08, 0.052, k.socks]]);
      band(kn, f, 0.2, 0.075, 0.035); band(kn, f, 0.31, 0.078, 0.02); c.lineCap = "round"; line(c, [px([f[0] - 0.04, f[1] - 0.056]), px([toe[0] + 0.03 * e, toe[1] - 0.05])], Math.max(0.8, m * 0.012), "rgba(255,255,255,.75)");
      limb([[on(0.12, e * 0.075), h, 0.115, 0.122, k.shorts], [h, between(h, kn, 0.6), 0.122, 0.122, k.shorts]]);
      line(c, [px(between(on(0, e * 0.19), [kn[0] + v[0] * e * 0.115, kn[1] + v[1] * e * 0.115], 0.1)), px(between(on(0, e * 0.19), [kn[0] + v[0] * e * 0.115, kn[1] + v[1] * e * 0.115], 0.55))], Math.max(0.8, m * 0.022), k.shirt);
    };
    part(on(0.03, -0.085), on(0.03, 0.085), 0.122, 0.122, k.shorts);   // the seat of the shorts, shaded like the legs and drawn under them, so it only fills the gap when he sits or falls
    leg("L", -1); leg("R", 1);
    const arm = (s, e) => {   // the elbow bends so that the arm keeps its length
      const sh = on(0.97, e * 0.175), h = q["hand" + s], dx = h[0] - sh[0], dy = h[1] - sh[1], D = Math.hypot(dx, dy) || 0.01, bend = Math.sqrt(Math.max(0, 0.092 - D * D / 4)), w = [-dy / D, dx / D], way = w[0] * e * (faces ? 1.6 : 0.7) - w[1] > 0 ? 1 : -1, el = [sh[0] + dx / 2 + w[0] * bend * way, sh[1] + dy / 2 + w[1] * bend * way], wrist = between(el, h, 0.86);
      if (faces) { limb([[sh, el, 0.078, 0.062, k.shirt], [el, wrist, 0.062, 0.047, k.shirt]]); band(el, h, 0.4, 0.056, 0.03); glove(el, h, e); }
      else { limb([[el, between(el, wrist, 0.3), 0.05, 0.053, k.skin], [between(el, wrist, 0.3), wrist, 0.053, 0.034, k.skin], [wrist, h, 0.036, 0.046, k.skin], [sh, el, 0.066, 0.05, k.skin], [sh, between(sh, el, 0.72), 0.082, 0.08, k.shirt]]); band(sh, el, 0.86, 0.077, 0.035); }
    };
    const glove = (el, h, e) => {
      const D = Math.hypot(h[0] - el[0], h[1] - el[1]) || 1, a = [(h[0] - el[0]) / D, (h[1] - el[1]) / D], b = [-a[1], a[0]], to = (n, w) => [h[0] + a[0] * n + b[0] * w, h[1] + a[1] * n + b[1] * w], list = [[to(-0.02, 0), to(0.03, 0), 0.07, 0.075, k.gloves], [to(0, -e * 0.05), to(0.05, -e * 0.13), 0.034, 0.03, k.gloves]];
      [-0.057, -0.019, 0.019, 0.057].forEach((w, i) => list.push([to(0.05, w), to([0.13, 0.155, 0.155, 0.13][i], w * 1.5), 0.026, 0.024, k.gloves])); limb(list); part(to(0, 0), to(0.03, 0), 0.042, 0.042, k.palm); limb([[to(-0.105, 0), to(-0.075, 0), 0.056, 0.06, k.trim]]);
    };
    const body = () => {
      const curve = (grow) => { const L = [[1.17, 0.07], [1.1, 0.15], [0.98, 0.225], [0.72, 0.2], [0.35, 0.158], [0.02, 0.17], [-0.1, 0.175]], pts = L.map((p) => px(on(p[0] + (p[0] > 1 ? grow : p[0] < 0 ? -grow : 0), p[1] + grow))).concat(L.slice().reverse().map((p) => px(on(p[0] + (p[0] > 1 ? grow : p[0] < 0 ? -grow : 0), -p[1] - grow)))); c.beginPath(); pts.forEach((p, i) => { const n = pts[(i + 1) % pts.length], x = (p[0] + n[0]) / 2, y = (p[1] + n[1]) / 2; if (!i) c.moveTo(x, y); else c.quadraticCurveTo(p[0], p[1], x, y); }); const f = pts[0], s = pts[1]; c.quadraticCurveTo(f[0], f[1], (f[0] + s[0]) / 2, (f[1] + s[1]) / 2); };
      curve(edge); c.fillStyle = "rgba(12,16,38,.85)"; c.fill(); curve(0); const a = px(on(0.8, -0.24)), b = px(on(0.35, 0.24)), f = c.createLinearGradient(a[0], a[1], b[0], b[1]); f.addColorStop(0, tone(k.shirt, 0.3)); f.addColorStop(0.4, k.shirt); f.addColorStop(1, tone(k.shirt, -0.36)); c.fillStyle = f; c.fill(); c.save(); c.clip();
      [-1, 1].forEach((e) => { line(c, [px(on(0.82, e * 0.235)), px(on(0.35, e * 0.175)), px(on(-0.15, e * 0.19))], m * 0.05, k.trim); line(c, [px(on(1.2, e * 0.06)), px(on(1.04, e * 0.21))], m * 0.03, k.trim); });
      [[0.3, -0.13, 0.18, 0.02], [0.18, 0.12, 0.08, -0.05], [0.72, 0.17, 0.6, 0.07], [0.7, -0.16, 0.6, -0.08]].forEach((w) => line(c, [px(on(w[0], w[1])), px(on(w[2], w[3]))], m * 0.022, "rgba(0,0,30,.13)"));   // creases
      if (faces) { path(c, [px(on(0.62, -0.25)), px(on(0.78, 0)), px(on(0.62, 0.25)), px(on(0.5, 0.25)), px(on(0.66, 0)), px(on(0.5, -0.25))]); c.closePath(); c.fillStyle = k.trim; c.fill(); }
      const o = px(on(faces ? 0.3 : 0.5, 0)); c.translate(o[0], o[1]); c.rotate(Math.atan2(u[0], u[1])); c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = k.trim; c.font = "800 " + (faces ? 0.17 : 0.27) * m + FONT; c.fillText(k.number, 0, 0);
      if (k.name) { c.font = "800 " + 0.075 * m + FONT; c.fillText(k.name, 0, -0.2 * m, 0.32 * m); }
      c.restore();
    };
    const head = () => {
      part(between(q.chest, q.head, 0.15), between(q.chest, q.head, 0.72), 0.062, 0.055, tone(k.skin, -0.18).replace(/rgb\((\d+),(\d+),(\d+)\)/, (_, a, b, d) => "#" + [a, b, d].map((n) => Number(n).toString(16).padStart(2, "0")).join("")));
      const h = px(q.head), r = 0.118 * m; c.save(); c.translate(h[0], h[1]); c.rotate(Math.atan2(q.head[0] - q.chest[0], q.head[1] - q.chest[1]));
      const ball = (x, y, rx, ry, col) => { dot(c, x, y, rx, ry, 0, fade(c, x - rx * 0.4, y - ry * 0.5, Math.max(rx, ry) * 1.7, [[0, tone(col, 0.25)], [0.5, col], [1, tone(col, -0.45)]])); };
      dot(c, 0, 0, r * 1.02 + edge * m, r * 1.24 + edge * m, 0, "rgba(12,16,38,.8)"); [-1, 1].forEach((e) => { dot(c, e * r, r * 0.12, r * 0.22, r * 0.32, 0, "rgba(12,16,38,.8)"); dot(c, e * r * 0.98, r * 0.12, r * 0.17, r * 0.26, 0, tone(k.skin, -0.12)); });
      ball(0, 0, r, r * 1.22, k.skin);
      if (faces) {
        c.fillStyle = k.hair; c.beginPath(); c.moveTo(-r * 1.03, r * 0.05); c.bezierCurveTo(-r * 1.2, -r * 1.65, r * 1.2, -r * 1.65, r * 1.03, r * 0.05); c.quadraticCurveTo(r * 0.92, -r * 0.55, r * 0.5, -r * 0.62); c.quadraticCurveTo(-r * 0.2, -r * 0.5, -r * 0.62, -r * 0.72); c.quadraticCurveTo(-r * 0.95, -r * 0.5, -r * 1.03, r * 0.05); c.fill();
        [-1, 1].forEach((e) => { dot(c, e * r * 0.38, 0, r * 0.2, r * 0.13, 0, "#fff"); dot(c, e * r * 0.36, r * 0.02, r * 0.1, r * 0.12, 0, "#1a120d"); line(c, [[e * r * 0.62, -r * 0.24], [e * r * 0.18, -r * 0.17]], Math.max(0.8, r * 0.11), k.hair); });
        line(c, [[r * 0.02, r * 0.08], [r * 0.1, r * 0.4], [-r * 0.06, r * 0.42]], Math.max(0.6, r * 0.07), tone(k.skin, -0.4)); line(c, [[-r * 0.26, r * 0.72], [r * 0.26, r * 0.72]], Math.max(0.8, r * 0.09), "#6b2f28");
      } else {
        c.save(); c.beginPath(); c.moveTo(-r * 1.2, -r * 1.5); c.lineTo(r * 1.2, -r * 1.5); c.lineTo(r * 1.1, r * 0.35); c.quadraticCurveTo(r * 0.75, r * 0.95, 0, r * 0.88); c.quadraticCurveTo(-r * 0.75, r * 0.95, -r * 1.1, r * 0.35); c.clip(); ball(0, -r * 0.06, r * 1.05, r * 1.25, k.hair);
        for (let i = 0; i < 46; i++) { const a = i * 2.4, d = Math.sqrt(i / 46), x = Math.cos(a) * d * r * 0.9, y = Math.sin(a) * d * r * 1.05 - r * 0.08; line(c, [[x, y], [x + r * 0.05, y + r * 0.13]], r * 0.05, i % 2 ? "rgba(255,230,200,.13)" : "rgba(0,0,0,.3)"); } c.restore();
      }
      c.restore();
    };
    if (faces) { body(); const flat = u[1] < 0.8; if (!flat) head(); arm("L", -1); arm("R", 1); if (flat) head(); }   // in a dive his arms are behind his head, so his face shows
    else { arm("L", -1); arm("R", 1); head(); body(); }
  };

  /* ---------- 7. Crosshair, power meter and time bar ---------- */
  A.cross = (a, locked) => {
    const p = P(a.x, a.y, FAR - 0.1), r = Math.max(13, unit * 0.34), col = locked ? "#6dffc4" : "#ffe14d";
    c.fillStyle = fade(c, p[0], p[1], r * 1.7, [[0, "rgba(255,240,150,.05)"], [0.6, "rgba(255,240,150,.18)"], [1, "rgba(255,240,150,0)"]]); c.fillRect(p[0] - r * 2, p[1] - r * 2, r * 4, r * 4);
    [[6, "rgba(12,18,52,.9)"], [2.8, col]].forEach(([w, s]) => { c.lineWidth = w; c.strokeStyle = s; c.lineCap = "round"; c.beginPath(); c.arc(p[0], p[1], r, 0, TAU); [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach((d) => { c.moveTo(p[0] + d[0] * r * 0.6, p[1] + d[1] * r * 0.6); c.lineTo(p[0] + d[0] * r * 1.42, p[1] + d[1] * r * 1.42); }); c.stroke(); }); dot(c, p[0], p[1], 4, 4, 0, "#fff"); dot(c, p[0], p[1], 2.8, 2.8, 0, "#e01b24");
  };
  A.meter = (power, on, weak, strong) => {
    const w = clamp(unit * 0.5, 20, 30), y1 = H - 20, y0 = Math.max(P(0, 0, FAR)[1] + 20, y1 - 300), x = Math.min(W - w - 16, W / 2 + unit * 6.6), y = (v) => y1 - (y1 - y0) * v / 100;
    box(x - 7, y0 - 7, w + 14, y1 - y0 + 14, 12); c.fillStyle = "rgba(12,18,52,.88)"; c.fill(); c.lineWidth = 1.5; c.strokeStyle = "rgba(255,255,255,.35)"; c.stroke(); c.save(); box(x, y0, w, y1 - y0, 7); c.clip();
    [[0, weak, "#7db4ff", "#2f6fe0"], [weak, strong, "#5df09a", "#17a653"], [strong, 100, "#ff5252", "#d92626"]].forEach((s) => { c.fillStyle = down(c, y(s[1]), y(s[0]), [[0, s[2]], [1, s[3]]]); c.fillRect(x, y(s[1]), w, y(s[0]) - y(s[1])); });
    c.fillStyle = "rgba(255,255,255,.25)"; c.fillRect(x + w * 0.14, y0, w * 0.2, y1 - y0); c.fillStyle = "rgba(12,18,52,.45)"; for (let v = 10; v < 100; v += 10) c.fillRect(x + w * 0.62, y(v) - 0.75, w * 0.38, 1.5); c.restore();
    c.font = "700 12" + FONT; c.textAlign = "right"; c.textBaseline = "middle"; [["Too hard", (strong + 100) / 2], ["Good", (weak + strong) / 2], ["Too soft", weak / 2]].forEach((l) => { const wide = c.measureText(l[0]).width; box(x - wide - 34, y(l[1]) - 11, wide + 14, 22, 11); c.fillStyle = "rgba(12,18,52,.85)"; c.fill(); c.fillStyle = "#fff"; c.fillText(l[0], x - 27, y(l[1])); });
    if (on) { const p = y(power); c.fillStyle = "#fff"; c.strokeStyle = "#10163a"; c.lineWidth = 2; box(x - 7, p - 4, w + 14, 8, 4); c.fill(); c.stroke(); path(c, [[x - 6, p], [x - 17, p - 8], [x - 17, p + 8]]); c.closePath(); c.fill(); c.stroke(); }
  };
  A.time = (left) => { const w = Math.min(W - 24, 520), x = (W - w) / 2; box(x - 3, 7, w + 6, 16, 8); c.fillStyle = "rgba(12,18,52,.88)"; c.fill(); if (left > 0.02) { box(x, 10, Math.max(10, w * left), 10, 5); c.fillStyle = left < 0.3 ? "#ff6b6b" : "#6dffc4"; c.fill(); } };
  A.word = (word, big) => { const p = P(0, 0, 6); c.font = "800 " + Math.max(18, unit * (big ? 0.9 : 0.5)) + FONT; c.textAlign = "center"; c.textBaseline = "middle"; c.lineWidth = 6; c.strokeStyle = "#10163a"; c.lineJoin = "round"; c.strokeText(word, W / 2, p[1]); c.fillStyle = "#ffe14d"; c.fillText(word, W / 2, p[1]); };
  return A;
};
