/* Archery Quiz, the pictures: everything is drawn here with canvas shapes, so there are no image files. js/archery-game.js decides where
   the crosshair, the bow and the arrow are, and calls these.
   1. Size and camera   2. Simple shapes   3. The range   4. The target   5. The arrow   6. The bow   7. Crosshair, power meter and time bar */
window.ArcheryArt = function (E) {
  "use strict";
  const A = {}, TAU = Math.PI * 2, FONT = "px Verdana, sans-serif", R = E.SETTINGS.rings, FAR = E.FAR, GROUND = E.GROUND;
  const COLOURS = ["#ffd21f", "#e5322d", "#2f8fe0", "#23262f"];   // the bullseye first, as on a real target
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), lerp = (a, b, t) => a + (b - a) * t;

  /* ---------- 1. Size and camera ---------- */
  // Positions are in metres: x across and y up from the middle of the target, z away from the bow. The camera is just behind the bow.
  const BACK = 2.6;
  let c, W, H, D, unit, top, old = "", scene = null;   // unit: pixels for one metre at the target. top: how far down the middle of the target is
  const P = (x, y, z) => { const k = unit * (FAR + BACK) / (z + BACK); return [W / 2 + x * k, top - y * k, k]; };
  A.reset = () => { old = ""; };
  A.size = (el) => {
    if (!el || !el.clientWidth || !el.clientHeight) return false;
    D = Math.min(2, window.devicePixelRatio || 1); const now = el.clientWidth + "x" + el.clientHeight + "x" + D; c = el.getContext("2d");
    if (now !== old || el.width !== Math.round(el.clientWidth * D)) {
      old = now; A.W = W = el.clientWidth; A.H = H = el.clientHeight; el.width = Math.round(W * D); el.height = Math.round(H * D);
      unit = Math.min(W / 2.5, H / 2.75); top = Math.min(unit * 1.12 + (H - unit * 2.75) * 0.4, H * 0.46); scene = range();
    }
    return true;
  };
  // Turns a place on the screen into metres at the target, and metres into screen places.
  A.point = (px, py) => ({ x: (px - W / 2) / unit, y: (top - py) / unit });
  A.metres = (px) => px / unit;
  // zoom: 1 is the whole scene. A bigger number moves closer to the target, so everyone can see where the arrow is.
  A.camera = (zoom) => { c.setTransform(D * zoom, 0, 0, D * zoom, D * W / 2 * (1 - zoom), D * top * (1 - zoom)); };

  /* ---------- 2. Simple shapes ---------- */
  const path = (g, pts) => { g.beginPath(); pts.forEach((p, i) => g[i ? "lineTo" : "moveTo"](p[0], p[1])); };
  const line = (g, pts, wide, colour) => { path(g, pts); g.lineWidth = wide; g.strokeStyle = colour; g.lineCap = g.lineJoin = "round"; g.stroke(); };
  const fill = (g, pts, colour) => { path(g, pts); g.closePath(); g.fillStyle = colour; g.fill(); };
  const dot = (g, x, y, r, colour, ry) => { g.beginPath(); g.ellipse(x, y, r, ry || r, 0, 0, TAU); g.fillStyle = colour; g.fill(); };
  const down = (g, y0, y1, stops) => { const f = g.createLinearGradient(0, y0, 0, y1); stops.forEach((s) => f.addColorStop(s[0], s[1])); return f; };
  const box = (x, y, w, h, r) => { c.beginPath(); c.roundRect ? c.roundRect(x, y, w, h, r) : c.rect(x, y, w, h); };

  /* ---------- 3. The range ---------- */
  // Sky, hills, trees, the safety bank and the grass. Drawn once for each size.
  function range() {
    let seed = 11; const r = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    const el = document.createElement("canvas"); el.width = Math.ceil(W * D); el.height = Math.ceil(H * D); const g = el.getContext("2d"); g.setTransform(D, 0, 0, D, 0, 0);
    const bank = P(0, E.BANK.top, E.BANK.z)[1], foot = P(0, GROUND, E.BANK.z)[1];
    g.fillStyle = down(g, 0, bank, [[0, "#4aa3e6"], [1, "#cfeaff"]]); g.fillRect(0, 0, W, bank + 2);
    for (let i = 0; i < Math.ceil(W / 190) + 1; i++) { const x = r() * W, y = bank * (0.1 + r() * 0.5), s = unit * (0.07 + r() * 0.06); [[-1.6, 0.25, 0.8], [-0.6, -0.1, 1.1], [0.6, -0.05, 1], [1.6, 0.25, 0.75]].forEach((q) => dot(g, x + q[0] * s, y + q[1] * s, q[2] * s, "rgba(255,255,255,.75)", q[2] * s * 0.72)); }
    const hill = (high, wave, colour, k) => { const pts = [[0, bank + 4]]; for (let x = 0; x <= W + 20; x += 14) pts.push([x, bank - unit * (high + wave * Math.sin(x / unit * k + high * 9) + wave * 0.5 * Math.sin(x / unit * k * 2.3))]); pts.push([W + 20, bank + 4]); fill(g, pts, colour); };
    hill(0.26, 0.09, "#8fbf9f", 1.1); hill(0.14, 0.05, "#5f9f6c", 1.7);
    for (let x = -10; x < W + 10; x += unit * (0.07 + r() * 0.1)) { const h = unit * (0.1 + r() * 0.13), t = r() < 0.5 ? "#2f6f42" : "#3b8250"; dot(g, x, bank - h * 0.35, h * 0.55, t, h * 0.75); }
    g.fillStyle = down(g, bank, foot, [[0, "#6aa84f"], [0.5, "#4f9143"], [1, "#3c7a38"]]); g.fillRect(0, bank, W, foot - bank);   // the bank
    g.fillStyle = "rgba(255,255,255,.16)"; g.fillRect(0, bank, W, Math.max(1, unit * 0.012));
    g.fillStyle = down(g, foot, H, [[0, "#3f8f3c"], [1, "#57b04a"]]); g.fillRect(0, foot, W, H - foot);
    for (let i = 0, z = E.BANK.z; z > -1.6; z -= 2.2, i++) if (i % 2) { const a = P(0, GROUND, z)[1], b = P(0, GROUND, Math.max(-1.6, z - 2.2))[1]; g.fillStyle = "rgba(225,255,170,.13)"; g.fillRect(0, a, W, b - a); }   // mown stripes
    for (let i = 0; i < Math.min(5000, W * H / 110); i++) { const y = bank + (H - bank) * r(), x = r() * W, l = 2 + clamp((y - foot) / (H - foot), 0, 1) * unit * 0.07; g.strokeStyle = r() < 0.5 ? "rgba(205,250,150,.16)" : "rgba(8,60,22,.17)"; g.lineWidth = 1; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * l, y - l); g.stroke(); }
    [-1, 1].forEach((s) => line(g, [P(s * 1.9, GROUND, E.BANK.z), P(s * 1.9, GROUND, 0)], Math.max(1.5, unit * 0.012), "rgba(255,255,255,.55)"));   // the edges of the lane
    return el;
  }
  A.background = () => { c.drawImage(scene, 0, 0, W, H); };
  // A flag beside the target. It shows the wind: it flies the way the wind blows, and hangs down when the wind is light.
  A.flag = (wind, t) => {
    const s = P(-0.86, 0.72, FAR), foot = P(-0.86, GROUND, FAR), k = Math.abs(wind) / 10, way = Math.sign(wind) || 1, len = unit * 0.34, high = unit * 0.16;
    line(c, [s, foot], Math.max(2, unit * 0.022), "#f2f2f2");
    const at = (u, v) => { const drop = (1 - k) * 0.95, wave = Math.sin(u * 5 - t * (4 + k * 9)) * 0.035 * unit * u * (0.4 + k); return [s[0] + way * u * len * (0.35 + 0.65 * k), s[1] + v * high + u * len * drop + wave]; }, up = [0, 0.25, 0.5, 0.75, 1];
    fill(c, up.map((u) => at(u, 0)).concat(up.slice().reverse().map((u) => at(u, 1))), "#ff5a36"); fill(c, up.map((u) => at(u, 0.36)).concat(up.slice().reverse().map((u) => at(u, 0.64))), "#fff");
  };

  /* ---------- 4. The target ---------- */
  // lit: the ring that was hit (0 is the bullseye), or -1. Its edge glows.
  A.target = (lit) => {
    const edge = R[R.length - 1].radius * unit, x = W / 2, y = top, leg = (a, b, z) => line(c, [P(a, 0.1, FAR), P(b, GROUND, FAR + z)], unit * 0.045, "#7a4e26");
    leg(0, 0, 0.7); leg(-0.3, -0.52, -0.2); leg(0.3, 0.52, -0.2);
    const foot = P(0, GROUND, FAR); dot(c, foot[0], foot[1], unit * 0.62, "rgba(10,40,12,.28)", unit * 0.05);
    dot(c, x + unit * 0.02, y + unit * 0.025, edge * 1.045, "#8a6a35"); dot(c, x, y, edge * 1.03, "#d9b36c");   // the straw behind the face
    for (let i = R.length - 1; i >= 0; i--) { dot(c, x, y, R[i].radius * unit, COLOURS[i]); c.lineWidth = Math.max(1, unit * 0.008); c.strokeStyle = i === 3 ? "#e8e8e8" : "rgba(255,255,255,.85)"; c.stroke(); }
    c.font = "700 " + Math.max(9, unit * 0.07) + FONT; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = "#fff";
    for (let i = 1; i < R.length; i++) { const m = (R[i].radius + R[i - 1].radius) / 2 * unit; c.fillText(R[i].points, x, y + m); }
    if (lit >= 0) { c.beginPath(); c.arc(x, y, R[lit].radius * unit, 0, TAU); c.lineWidth = Math.max(3, unit * 0.025); c.strokeStyle = "#6dffc4"; c.stroke(); }
  };

  /* ---------- 5. The arrow ---------- */
  // tip: the place of its point. tail: the place of its other end. Both are { x, y, z }.
  A.arrow = (tip, tail, colour) => {
    const a = P(tip.x, tip.y, tip.z), b = P(tail.x, tail.y, tail.z), at = (k) => [lerp(b[0], a[0], k), lerp(b[1], a[1], k)], size = b[2] * 0.032, n = Math.atan2(a[1] - b[1], a[0] - b[0]);
    line(c, [a, b], Math.max(2.5, lerp(a[2], b[2], 0.4) * 0.013), "#2b1b0e"); line(c, [a, b], Math.max(1.4, lerp(a[2], b[2], 0.4) * 0.008), "#f0d9a8");
    [0.5, 2.6, 4.7].forEach((turn) => { const e = at(0.26), dx = Math.cos(turn + n) * size, dy = Math.sin(turn + n) * size; fill(c, [b, [b[0] + dx, b[1] + dy], [e[0] + dx * 0.8, e[1] + dy * 0.8], e], colour); line(c, [b, [b[0] + dx, b[1] + dy], [e[0] + dx * 0.8, e[1] + dy * 0.8]], 1, "rgba(20,10,40,.6)"); });
    dot(c, b[0], b[1], Math.max(1.6, size * 0.22), "#fff");
  };
  // Where the arrow went in: a white dot with a dark edge, and a ring that spreads out. t: seconds since it landed.
  A.mark = (at, t) => {
    const p = P(at.x, at.y, at.z), r = Math.max(3, unit * 0.016); dot(c, p[0], p[1], r * 1.5, "#14102e"); dot(c, p[0], p[1], r, "#fff");
    if (t < 0.6) { c.beginPath(); c.arc(p[0], p[1], r + t * unit * 0.35, 0, TAU); c.lineWidth = 3; c.strokeStyle = "rgba(255,255,255," + (1 - t / 0.6) + ")"; c.stroke(); }
  };

  /* ---------- 6. The bow ---------- */
  // Held flat across the bottom of the screen, pointing at the target. aim: { x, y } in metres. draw: 0 to 1, how far the string is pulled back.
  // armed: an arrow is on the string. shake: a wobble in pixels. colour: the player's colour, on the feathers and the grip. away: 0 to 1, lowered out of sight.
  A.bow = (aim, draw, armed, shake, colour, away) => {
    const s = Math.min(W * 0.62, H * 0.5, 330), x = W / 2 + clamp(aim.x, -1.2, 1.2) * unit * 0.12 + shake, y = H - s * 0.33 - clamp(aim.y, -1, 1) * unit * 0.03 + (away || 0) * s, to = [W / 2 + aim.x * unit, top - aim.y * unit];
    c.save(); c.translate(x, y); c.rotate(clamp(Math.atan2(to[0] - x, y - to[1]), -0.5, 0.5) * 0.8);
    const tipX = s * (0.5 - draw * 0.05), tipY = s * (0.16 + draw * 0.05), nock = s * (0.16 + draw * 0.17);
    [-1, 1].forEach((e) => {   // the two limbs, thick near the grip
      c.beginPath(); c.moveTo(e * s * 0.06, -s * 0.03); c.bezierCurveTo(e * s * 0.2, -s * 0.1, e * s * 0.36, -s * 0.03, e * tipX, tipY); c.quadraticCurveTo(e * (tipX + s * 0.035), tipY + s * 0.02, e * (tipX + s * 0.05), tipY - s * 0.02);
      c.lineCap = c.lineJoin = "round"; c.lineWidth = s * 0.042; c.strokeStyle = "#3a1d0c"; c.stroke(); c.lineWidth = s * 0.026; c.strokeStyle = "#b5692c"; c.stroke(); c.lineWidth = s * 0.008; c.strokeStyle = "#e9a765"; c.stroke();
    });
    line(c, [[-tipX, tipY], [0, armed ? nock : tipY], [tipX, tipY]], Math.max(1.5, s * 0.008), "#f4f1e6");   // the string
    if (armed) {
      const end = -s * 0.3 + draw * s * 0.15; line(c, [[0, nock], [0, end]], s * 0.022, "#2b1b0e"); line(c, [[0, nock], [0, end]], s * 0.013, "#f0d9a8");
      fill(c, [[0, end - s * 0.05], [-s * 0.02, end], [s * 0.02, end]], "#dfe6ee"); [-1, 1].forEach((e) => fill(c, [[0, nock - s * 0.02], [e * s * 0.035, nock - s * 0.005], [e * s * 0.035, nock - s * 0.09], [0, nock - s * 0.12]], colour));
    }
    line(c, [[-s * 0.075, -s * 0.035], [s * 0.075, -s * 0.035]], s * 0.07, "#3a1d0c"); line(c, [[-s * 0.06, -s * 0.035], [s * 0.06, -s * 0.035]], s * 0.045, colour);   // the grip
    if (armed) { line(c, [[0, nock - s * 0.02], [0, end2(nock, s)]], s * 0.013, "#f0d9a8"); }
    c.restore();
  };
  const end2 = (nock, s) => Math.min(nock - s * 0.03, -s * 0.08);   // the arrow lies on top of the grip

  /* ---------- 7. Crosshair, power meter and time bar ---------- */
  A.cross = (aim, locked) => {
    const x = W / 2 + aim.x * unit, y = top - aim.y * unit, r = Math.max(13, unit * 0.1), draw = (wide, colour) => { c.lineWidth = wide; c.strokeStyle = colour; c.lineCap = "butt"; c.beginPath(); c.arc(x, y, r, 0, TAU); [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach((d) => { c.moveTo(x + d[0] * r * 0.45, y + d[1] * r * 0.45); c.lineTo(x + d[0] * r * 1.5, y + d[1] * r * 1.5); }); c.stroke(); };
    draw(6, "rgba(15,8,45,.85)"); draw(2.6, locked ? "#6dffc4" : "#fff"); dot(c, x, y, 3.4, "#14102e"); dot(c, x, y, 2, locked ? "#6dffc4" : "#fff");
  };
  // power: 0 to 100. on: the needle is moving. The green part is the ideal power.
  A.meter = (power, on, ideal, good) => {
    const w = clamp(W * 0.055, 20, 34), h = H * 0.56, x = W - w - 12, y = H * 0.2, at = (p) => y + h * (1 - p / 100), size = clamp(W * 0.03, 11, 15);
    c.globalAlpha = on ? 1 : 0.55; box(x - 4, y - 4, w + 8, h + 8, 9); c.fillStyle = "rgba(20,12,60,.88)"; c.fill();
    c.fillStyle = down(c, y, y + h, [[0, "#ff6b6b"], [0.3, "#ffc14d"], [0.4, "#ffe27a"], [0.5, "#ffc14d"], [1, "#6fb7ff"]]); c.fillRect(x, y, w, h);
    c.fillStyle = "#12c97b"; c.fillRect(x, at(ideal + good), w, at(ideal - good) - at(ideal + good)); c.fillStyle = "#04351f"; c.fillRect(x, at(ideal) - 1, w, 2);
    c.font = "700 " + size + FONT; c.textAlign = "right"; c.textBaseline = "middle"; const word = (text, yy) => { c.lineWidth = 4; c.strokeStyle = "rgba(20,12,60,.9)"; c.lineJoin = "round"; c.strokeText(text, x - 9, yy); c.fillStyle = "#fff"; c.fillText(text, x - 9, yy); };
    if (on) { word("High", y + size * 0.6); word("Low", y + h - size * 0.6); const n = at(power); fill(c, [[x - 6, n], [x - 17, n - 9], [x - 17, n + 9]], "#fff"); c.fillStyle = "#fff"; c.fillRect(x - 6, n - 2.5, w + 12, 5); c.strokeStyle = "#14102e"; c.lineWidth = 1; c.strokeRect(x - 6, n - 2.5, w + 12, 5); }
    c.textAlign = "center"; c.textBaseline = "alphabetic"; c.lineWidth = 4; c.strokeStyle = "rgba(20,12,60,.9)"; c.textAlign = "right"; c.strokeText("Power", W - 10, y - 11); c.fillStyle = "#fff"; c.fillText("Power", W - 10, y - 11); c.globalAlpha = 1;
  };
  A.time = (left) => { c.fillStyle = "rgba(20,12,60,.7)"; c.fillRect(0, 0, W, 7); c.fillStyle = left < 0.25 ? "#ff6b6b" : "#6dffc4"; c.fillRect(0, 0, W * clamp(left, 0, 1), 7); };
  return A;
};
