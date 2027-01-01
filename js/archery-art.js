/* Archery Quiz, the pictures: everything is drawn here with canvas shapes, so there are no image files. js/archery-game.js decides where
   the crosshair, the archer and the arrow are, and calls these.
   1. Size and camera   2. Simple shapes   3. The range   4. The target   5. The arrow   6. The archer   7. Crosshair, power meter and time bar */
window.ArcheryArt = function (E) {
  "use strict";
  const A = {}, TAU = Math.PI * 2, FONT = "px Verdana, sans-serif", R = E.SETTINGS.rings, FAR = E.FAR, GROUND = E.GROUND;
  const COLOURS = ["#ffd21f", "#e5322d", "#2f8fe0", "#23262f"];   // the bullseye first, as on a real target
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), lerp = (a, b, t) => a + (b - a) * t;

  /* ---------- 1. Size and camera ---------- */
  // Positions are in metres: x across and y up from the middle of the target, z away from the archer. The camera is behind the archer, a little above the middle of the target.
  const CAM = 0.4; A.EYE = CAM - GROUND;
  let c, W, H, D, unit, near, hor, stand, BACK, top, old = "", scene = null;   // unit: pixels for one metre at the target. near: pixels for one metre where the archer is. hor: the height of the horizon. stand: the archer's place across the screen. top: how far down the middle of the target is
  const P = (x, y, z) => { const k = unit * (FAR + BACK) / (z + BACK); return [W / 2 + x * k, hor + (CAM - y) * k, k]; };
  A.reset = () => { old = ""; };
  A.size = (el) => {
    if (!el || !el.clientWidth || !el.clientHeight) return false;
    D = Math.min(2, window.devicePixelRatio || 1); const now = el.clientWidth + "x" + el.clientHeight + "x" + D; c = el.getContext("2d");
    if (now !== old || el.width !== Math.round(el.clientWidth * D)) {
      old = now; A.W = W = el.clientWidth; A.H = H = el.clientHeight; el.width = Math.round(W * D); el.height = Math.round(H * D);
      unit = Math.min(W / 6, Math.max(H / 7.4, Math.min(H / 4.8, 50))); near = Math.min(H * 0.36, W * 0.36); BACK = FAR / (near / unit - 1);
      hor = clamp(H * 0.96 - A.EYE * near, H * 0.3, H * 0.42); top = hor + CAM * unit; stand = Math.max(near * 0.46, W / 2 - near * 1.5); scene = range();
    }
    return true;
  };
  // Turns a place on the screen into metres at the target, and metres into screen places.
  A.point = (px, py) => ({ x: (px - W / 2) / unit, y: (top - py) / unit });
  A.metres = (px) => px / unit;
  A.hand = () => (stand + 0.6 * near - W / 2) / near;   // where the arrow leaves the bow, in metres from the middle
  A.close = () => clamp(Math.min(W, H) * 0.52 / (unit * 1.2), 1.6, 3.2);   // how far to zoom in on an arrow that hits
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
    for (let i = 0, z = E.BANK.z; z > -BACK * 0.8 && P(0, GROUND, z)[1] < H; z -= 5, i++) if (i % 2) { const a = P(0, GROUND, z)[1], b = P(0, GROUND, Math.max(-BACK * 0.8, z - 5))[1]; g.fillStyle = "rgba(225,255,170,.15)"; g.fillRect(0, a, W, b - a); }   // mown stripes
    for (let i = 0; i < Math.min(5000, W * H / 110); i++) { const y = bank + (H - bank) * r(), x = r() * W, l = 2 + clamp((y - foot) / (H - foot), 0, 1) * unit * 0.07; g.strokeStyle = r() < 0.5 ? "rgba(205,250,150,.16)" : "rgba(8,60,22,.17)"; g.lineWidth = 1; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * l, y - l); g.stroke(); }
    [-1, 1].forEach((s) => line(g, [P(s * 1.9, GROUND, E.BANK.z), P(s * 1.9, GROUND, -BACK * 0.6)], Math.max(1.5, unit * 0.012), "rgba(255,255,255,.55)"));   // the edges of the lane
    [40, 30, 20, 10].forEach((z) => {   // a board every 10 metres, where there is room beside the power meter
      const a = P(1.62, GROUND, z), k = a[2], h = k * 0.3, w = Math.max(24, k * 0.42); if (a[0] + w / 2 > W - 78) return; line(g, [P(-1.9, GROUND, z), P(1.9, GROUND, z)], 1, "rgba(255,255,255,.3)");
      line(g, [a, [a[0], a[1] - h]], Math.max(1.5, k * 0.03), "#5d3c1e"); g.fillStyle = "#fff"; g.fillRect(a[0] - w / 2, a[1] - h - w * 0.5, w, w * 0.5); g.fillStyle = "#1b1057"; g.font = "700 " + w * 0.33 + FONT; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(z + " m", a[0], a[1] - h - w * 0.24);
    });
    return el;
  }
  A.background = () => { c.drawImage(scene, 0, 0, W, H); };
  // A flag beside the target. It shows the wind: it flies the way the wind blows, and hangs down when the wind is light.
  A.flag = (wind, t) => {
    const s = P(1.05, 0.95, FAR), foot = P(1.05, GROUND, FAR), k = Math.abs(wind) / 10, way = Math.sign(wind) || 1, len = unit * 0.5, high = unit * 0.24;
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
    c.font = "700 " + Math.max(5, unit * 0.07) + FONT; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = "#fff";
    for (let i = 1; i < R.length; i++) { const m = (R[i].radius + R[i - 1].radius) / 2 * unit; c.fillText(R[i].points, x, y + m); }
    if (lit >= 0) { c.beginPath(); c.arc(x, y, R[lit].radius * unit, 0, TAU); c.lineWidth = Math.max(3, unit * 0.025); c.strokeStyle = "#6dffc4"; c.stroke(); }
  };

  /* ---------- 5. The arrow ---------- */
  // tip: the place of its point. tail: the place of its other end. Both are { x, y, z }.
  // From behind, a flying arrow is almost a dot, so it is drawn at least half a metre long. trail: the last places it has been.
  A.arrow = (tip, tail, colour, trail) => {
    if (trail) trail.forEach((p, i) => { if (i) line(c, [P(trail[i - 1].x, trail[i - 1].y, trail[i - 1].z), P(p.x, p.y, p.z)], 3, "rgba(255,255,255," + 0.5 * i / trail.length + ")"); });
    const a = P(tip.x, tip.y, tip.z), b = P(tail.x, tail.y, tail.z), long = Math.hypot(a[0] - b[0], a[1] - b[1]) || 1, grow = Math.max(1, a[2] * 0.5 / long); b[0] = a[0] + (b[0] - a[0]) * grow; b[1] = a[1] + (b[1] - a[1]) * grow;
    const at = (k) => [lerp(b[0], a[0], k), lerp(b[1], a[1], k)], size = b[2] * 0.032, n = Math.atan2(a[1] - b[1], a[0] - b[0]);
    line(c, [a, b], Math.max(2.5, lerp(a[2], b[2], 0.4) * 0.013), "#2b1b0e"); line(c, [a, b], Math.max(1.4, lerp(a[2], b[2], 0.4) * 0.008), "#f0d9a8");
    [0.5, 2.6, 4.7].forEach((turn) => { const e = at(0.26), dx = Math.cos(turn + n) * size, dy = Math.sin(turn + n) * size; fill(c, [b, [b[0] + dx, b[1] + dy], [e[0] + dx * 0.8, e[1] + dy * 0.8], e], colour); line(c, [b, [b[0] + dx, b[1] + dy], [e[0] + dx * 0.8, e[1] + dy * 0.8]], 1, "rgba(20,10,40,.6)"); });
    dot(c, b[0], b[1], Math.max(1.6, size * 0.22), "#fff");
  };
  // Where the arrow went in: a white dot with a dark edge, and a ring that spreads out. t: seconds since it landed.
  A.mark = (at, t) => {
    const p = P(at.x, at.y, at.z), r = Math.max(3, unit * 0.016); dot(c, p[0], p[1], r * 1.5, "#14102e"); dot(c, p[0], p[1], r, "#fff");
    if (t < 0.6) { c.beginPath(); c.arc(p[0], p[1], r + t * unit * 0.35, 0, TAU); c.lineWidth = 3; c.strokeStyle = "rgba(255,255,255," + (1 - t / 0.6) + ")"; c.stroke(); }
  };

  /* ---------- 6. The archer ---------- */
  // A person seen from behind and to the right, standing side-on to the target. Sizes are in metres: x to the right, y up from the grass.
  // o: { aim, draw: 0 to 1, how far the string is pulled back, raise: 0 (bow down) to 1 (ready), armed: an arrow is on the string,
  // loose: seconds since the arrow went, or -1, colour: the shirt, look: a number that picks the hair and skin, t: seconds, for breathing, fade: 0 to 1 }
  const LOOKS = [["#d99a6c", "#3a2416", 1], ["#8a5a38", "#17110e", 0], ["#f0c39a", "#a8622a", 1], ["#b97a4c", "#241a16", 0]];   // skin, hair, 1 for a ponytail
  A.archer = (o) => {
    c.globalAlpha = 1 - (o.fade || 0); const k = near, ink = "#1b1230", look = LOOKS[o.look % LOOKS.length], skin = look[0], hair = look[1], at = (x, y) => [stand + x * k, hor + (A.EYE - y) * k];
    const limb = (pts, wide, colour) => { const q = pts.map((p) => at(p[0], p[1])); line(c, q, wide * k + 3, ink); line(c, q, wide * k, colour); };
    const mix = (p, q, t) => [lerp(p[0], q[0], t), lerp(p[1], q[1], t)], b = Math.sin(o.t * 1.8) * 0.005, d = o.draw, gone = o.loose >= 0 ? clamp(o.loose / 0.18, 0, 1) : 0;
    const turn = lerp(-0.95, 0.02 + o.aim.y * 0.07, o.raise), cos = Math.cos(turn), sin = Math.sin(turn), front = [0.12, 1.41 + b], back = [-0.14, 1.42 + b];
    const arm = (x, y) => [front[0] + x * cos - y * sin, front[1] + x * sin + y * cos];   // x: along the bow arm, y: across it
    const g = at(0, 0); dot(c, g[0] + 0.06 * k, g[1], 0.5 * k, "rgba(8,40,12,.32)", 0.07 * k);
    limb([[0.07, 0.9], [0.17, 0.5], [0.2, 0.07]], 0.125, "#27315c"); limb([[0.21, 0.05], [0.33, 0.045]], 0.075, "#f4f4f4");   // the front leg and shoe
    limb([[-0.07, 0.9], [-0.15, 0.48], [-0.2, 0.05]], 0.135, "#313d72"); limb([[-0.19, 0.03], [-0.06, 0.025]], 0.08, "#fff");
    limb([front, arm(0.24, -0.02)], 0.105, o.colour); limb([arm(0.24, -0.02), arm(0.45, 0)], 0.07, skin);   // the bow arm
    // The bow, in the front hand
    const grip = arm(0.48, 0), nock = mix(arm(0.35, 0.02), arm(-0.03, 0.07), d), tip = (e) => arm(0.33 - d * 0.1, e * (0.74 - d * 0.07)), px = (p) => at(p[0], p[1]);
    [-1, 1].forEach((e) => {
      const m1 = px(arm(0.52, e * 0.3)), m2 = px(arm(0.47 - d * 0.06, e * 0.55)), end = px(tip(e)), curl = px(arm(0.38 - d * 0.1, e * (0.79 - d * 0.07))), s = px(arm(0.48, e * 0.07));
      [[0.05, "#2b1408"], [0.032, "#b5692c"], [0.01, "#f0b274"]].forEach((w) => { c.beginPath(); c.moveTo(s[0], s[1]); c.bezierCurveTo(m1[0], m1[1], m2[0], m2[1], end[0], end[1]); c.lineTo(curl[0], curl[1]); c.lineWidth = Math.max(1, w[0] * k); c.strokeStyle = w[1]; c.lineCap = c.lineJoin = "round"; c.stroke(); });
    });
    const hum = o.loose >= 0 ? Math.sin(o.loose * 90) * 0.03 * Math.exp(-o.loose * 9) : 0;
    line(c, [px(tip(1)), o.armed ? px(nock) : px(arm(0.33 + hum, 0)), px(tip(-1))], Math.max(1.2, 0.007 * k), "#fbf8ec");
    if (o.armed) {
      const p = arm(0.6, 0.005); line(c, [px(nock), px(p)], Math.max(3, 0.02 * k), ink); line(c, [px(nock), px(p)], Math.max(1.6, 0.011 * k), "#f0d9a8");
      const f = mix(nock, p, 0.03), h = mix(nock, p, 0.2), q = [-sin * 0.028, cos * 0.028]; [-1, 1].forEach((e) => fill(c, [px(f), px([f[0] + q[0] * e, f[1] + q[1] * e]), px([h[0] + q[0] * e, h[1] + q[1] * e]), px(h)], o.colour));
      fill(c, [px(arm(0.65, 0.005)), px(arm(0.59, 0.022)), px(arm(0.59, -0.012))], "#eef3f8");
    }
    limb([arm(0.48, -0.05), arm(0.48, 0.05)], 0.05, ink); const fist = px(grip); dot(c, fist[0], fist[1], 0.048 * k + 1.5, ink); dot(c, fist[0], fist[1], 0.048 * k, skin);
    // The body
    const body = [[-0.19, 1.45 + b], [-0.06, 1.5 + b], [0.1, 1.48 + b], [0.17, 1.41 + b], [0.14, 1.15], [0.12, 0.86], [-0.14, 0.86], [-0.17, 1.15]].map(px); fill(c, body, o.colour); body.push(body[0]); line(c, body, 2, ink);
    fill(c, [[0.02, 1.49 + b], [0.1, 1.48 + b], [0.17, 1.41 + b], [0.14, 1.15], [0.12, 0.86], [0.03, 0.86]].map(px), "rgba(255,255,255,.16)");
    limb([[-0.13, 0.875], [0.115, 0.875]], 0.045, "#4a2c17");   // the belt
    // The quiver, with spare arrows
    [-0.03, 0.01, 0.045].forEach((x) => { limb([[-0.13 + x, 1.3], [-0.24 + x, 1.6]], 0.008, "#f0d9a8"); limb([[-0.225 + x, 1.555], [-0.24 + x, 1.6]], 0.025, o.colour); });
    limb([[-0.02, 0.98], [-0.14, 1.34]], 0.095, "#7a4a22"); line(c, [[0.14, 1.36], [-0.04, 1.08]].map(px), 0.02 * k, "#4a2c17");
    // The head, looking at the target
    limb([[0, 1.47 + b], [0.015, 1.54 + b]], 0.075, skin); const hd = px([0.03, 1.635 + b]), r = 0.108 * k;
    if (look[2]) { const w = Math.sin(o.t * 2.1) * 0.012; limb([[-0.07, 1.67 + b], [-0.15, 1.6 + b], [-0.17 + w, 1.47 + b]], 0.055, hair); }
    dot(c, hd[0], hd[1], r + 1.5, ink, r * 1.12 + 1.5); dot(c, hd[0], hd[1], r, skin, r * 1.12);
    fill(c, [[0.128, 1.655 + b], [0.158, 1.622 + b], [0.128, 1.61 + b]].map(px), skin);   // the nose
    c.beginPath(); c.ellipse(hd[0], hd[1], r * 1.04, r * 1.16, 0, Math.PI * 0.62, Math.PI * 1.78); c.quadraticCurveTo(hd[0] + r * 0.25, hd[1] - r * 0.35, hd[0] + r * 0.12, hd[1] + r * 0.05); c.closePath(); c.fillStyle = hair; c.fill();
    dot(c, hd[0] + r * 0.02, hd[1] + r * 0.16, r * 0.17, skin, r * 0.24); dot(c, hd[0] + r * 0.72, hd[1] - r * 0.05, Math.max(1, r * 0.09), ink, Math.max(1.2, r * 0.14));
    line(c, [px([-0.075, 1.685 + b]), px([0.128, 1.7 + b])], 0.03 * k, o.colour);   // the headband
    // The drawing arm is nearest to us. It pulls the string to the cheek, and springs back when the arrow goes.
    const hand = o.loose >= 0 ? mix(arm(-0.03, 0.07), [-0.2, 1.55], gone) : o.raise < 1 ? mix([0.02, 1.0], nock, o.raise) : nock, elbow = o.loose >= 0 ? [-0.44, 1.47] : mix([-0.12, 1.16], mix([0.06, 1.3], [-0.42, 1.5], d), o.raise);
    limb([back, elbow], 0.11, o.colour); limb([elbow, hand], 0.072, skin); const fh = px(hand); dot(c, fh[0], fh[1], 0.045 * k + 1.5, ink); dot(c, fh[0], fh[1], 0.045 * k, skin); c.globalAlpha = 1;
  };

  /* ---------- 7. Crosshair, power meter and time bar ---------- */
  A.cross = (aim, locked) => {
    const x = W / 2 + aim.x * unit, y = top - aim.y * unit, r = Math.max(13, unit * 0.16), draw = (wide, colour) => { c.lineWidth = wide; c.strokeStyle = colour; c.lineCap = "butt"; c.beginPath(); c.arc(x, y, r, 0, TAU); [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach((d) => { c.moveTo(x + d[0] * r * 0.7, y + d[1] * r * 0.7); c.lineTo(x + d[0] * r * 1.5, y + d[1] * r * 1.5); }); c.stroke(); };
    draw(4, "rgba(15,8,45,.8)"); draw(2, locked ? "#6dffc4" : "#fff"); dot(c, x, y, 2.6, "#14102e"); dot(c, x, y, 1.5, locked ? "#6dffc4" : "#fff");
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
