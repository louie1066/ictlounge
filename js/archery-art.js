/* Archery Quiz, the pictures: everything is drawn here with canvas shapes, so there are no image files. js/archery-game.js decides where
   the crosshair, the archer and the arrow are, and calls these.
   1. Size and camera   2. Simple shapes and shading   3. The backdrop   4. The crowd and breeze   5. The target   6. The arrow
   7. Bits that fly up   8. The archer   9. Crosshair, scope, power meter and time bar */
window.ArcheryArt = function (E) {
  "use strict";
  const A = {}, TAU = Math.PI * 2, FONT = "px Verdana, sans-serif", R = E.SETTINGS.rings, FAR = E.FAR, GROUND = E.GROUND;
  const COLOURS = ["#ffd21f", "#e5322d", "#2f8fe0", "#23262f"];   // the bullseye first, as on a real target
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), lerp = (a, b, t) => a + (b - a) * t, mix = (p, q, t) => [lerp(p[0], q[0], t), lerp(p[1], q[1], t)];
  const any = (n) => { const v = Math.sin(n * 127.1 + 11.7) * 43758.5453; return v - Math.floor(v); };   // the same "random" number, 0 to 1, for the same n

  /* ---------- 1. Size and camera ---------- */
  // Positions are in metres: x across and y up from the middle of the target, z away from the archer. The camera is behind the archer, a little above the middle of the target.
  const CAM = 0.4; A.EYE = CAM - GROUND;
  let c, W, H, D, CX, unit, near, hor, stand, BACK, top, old = "", scene = null, flat = null, held = null, heldAt = 0, drawn = "", layer = null, lens = null, most = 2, scale = 1, slope = 0.42, butts = [];   // unit: pixels for one metre at the target. near: pixels for one metre where the archer is. CX: the middle of the target across the screen. hor: the height of the horizon. stand: the archer's place across the screen. top: how far down the middle of the target is
  // The camera can leave its place and fly down the range. go: how far forward it is. camX and camY: where it is, sideways and up. At home it is 0, 0 and CAM.
  let go = 0, camX = 0, camY = CAM, slid = 0;   // slid: how far the picture has slid sideways, in pixels
  const P = (x, y, z) => { const k = unit * (FAR + BACK) / Math.max(0.6, z - go + BACK); return [CX + (x - camX) * k, hor + (camY - y) * k, k]; };
  A.home = () => { go = camX = 0; camY = CAM; };
  A.gap = (z) => z - go + BACK;   // how far something is in front of the camera
  A.ride = (z, gap) => z + BACK - gap;   // how far forward the camera has to be, to be `gap` metres behind z
  A.zoomed = (zoom) => (FAR + BACK) * (1 - 1 / zoom);   // how far forward it has to be for the target to look `zoom` times bigger
  // Puts the camera somewhere on the range. at: { go, x, y }. move: pixels to slide the picture by.
  A.fly = (at, move) => { go = at.go; camX = at.x; camY = at.y; slid = move[0]; scale = 1; c.setTransform(D, 0, 0, D, D * move[0], D * move[1]); };
  // Things drawn in the home view (the target, the archer) at the distance z, made bigger and moved to where the flying camera sees them.
  const seenAt = (z, inside) => {
    const k = P(0, 0, z)[2], was = [go, camX, camY, scale]; A.home(); const k0 = P(0, 0, z)[2], q = k / k0; c.save(); c.translate(CX - was[1] * k, hor + (was[2] - CAM) * k); c.scale(q, q); c.translate(-CX, -hor); scale *= q; inside(); c.restore(); [go, camX, camY, scale] = was;
  };
  A.targetView = (inside) => { if (A.gap(FAR) > 2) seenAt(FAR, inside); };
  A.archerView = (inside) => { if (A.gap(0) > 5) seenAt(0, inside); };
  A.P = (p) => P(p.x, p.y, p.z); A.reset = () => { old = drawn = ""; };
  A.size = (el) => {
    if (!el || !el.clientWidth || !el.clientHeight) return false;
    D = Math.min(most, window.devicePixelRatio || 1); const sized = (w, h) => w + "x" + h + "x" + D, now = el.clientWidth + "x" + el.clientHeight + "x" + D; c = el.getContext("2d");
    if (now !== old || el.width !== Math.round(el.clientWidth * D)) {
      old = now; A.W = W = el.clientWidth; A.H = H = el.clientHeight; el.width = Math.round(W * D); el.height = Math.round(H * D); layer = lens = flat = held = null; butts = [];
      unit = Math.min(W / 12.8, Math.max(H / 15.6, Math.min(H / 8, 30))) * 100 / FAR; near = Math.min(H * 0.37, W * 0.335); CX = W * clamp(0.5 + (700 - W) / 1900, 0.5, 0.66); slope = CX - W * 0.5 > W * 0.05 ? 0.6 : 0.42; BACK = FAR / (near / unit - 1);
      hor = clamp(H * 0.95 - A.EYE * near, H * 0.3, H * 0.44); top = hor + CAM * unit; stand = Math.max(near * 0.4, CX - near * 1.95); if (drawn !== W + "x" + H) { scene = backdrop(); drawn = W + "x" + H; }
      looked = performance.now() - 7000; flat = copy(); flat.getContext("2d").drawImage(scene, 0, 0, flat.width, flat.height);
    }
    return true;
  };
  // A phone that runs short of graphics memory can empty the pictures that are kept here. whole() looks at one solid dot in each of them, and
  // A.check() draws them all again if one is empty. Without this the old frames would show through and smear.
  let looked = 0;   // looks a second after the pictures are drawn, when the player comes back to the page, and then every 8 seconds, because each look costs memory
  document.addEventListener("visibilitychange", () => { looked = -1e9; });
  const whole = () => {
    // The dots are copied to a new little picture each time, big enough for the browser to keep it in graphics memory too. Only these five dots are
    // then read back. Copying straight to a picture in ordinary memory would bring every stored picture back in full, which is too much for a phone.
    const e = document.createElement("canvas"); e.width = e.height = 256; const probe = e.getContext("2d");
    const all = [[scene, 0.5, 0.9], [flat, 0.5, 0.9], [sheet, 0.5 / PEOPLE, 0.21], [butts[0], 0.5, 0.3], [butts[1], 0.5, 0.3]].filter((k) => k[0]);
    all.forEach((k, i) => probe.drawImage(k[0], Math.floor(k[0].width * k[1]), Math.floor(k[0].height * k[2]), 1, 1, i, 0, 1, 1));
    const d = probe.getImageData(0, 0, 5, 1).data; return all.every((k, i) => d[i * 4 + 3] > 200);
  };
  A.check = (now) => { if (!flat || now - looked < 8000 && now >= looked) return; looked = now; if (!whole()) { sheet = null; if (mark) stamp(); A.reset(); } };
  const copy = () => { const e = document.createElement("canvas"); e.width = Math.round(W * D); e.height = Math.round(H * D); return e; };
  const ARROW = 0.74, REST = 0.33; A.PUSH = 0.38;   // ARROW: its length. REST: how far along the bow arm its tail is when the string is straight. PUSH: how far the string pushes it
  A.hand = (aim) => { const n = A.tilt(aim), r = REST + ARROW; return { x: (stand + (0.12 + r * Math.cos(n)) * near - CX) / near, y: GROUND + 1.41 + r * Math.sin(n) }; };   // where the tip is when it leaves the string
  A.length = (p, v) => Math.hypot(lerp(ARROW, 0.44, clamp(v * 3, 0, 1)) * P(p.x, p.y, p.z)[2], clamp(v * 3.5, 0, 1) * Math.min(W, H) * 0.16 / scale);   // how long it looks in the scene, v of the way through its flight. It shrinks fast, because it is flying away from us, but never so much that it is hard to see
  A.middle = () => Object.assign([CX, top], { hor: hor, up: CAM });   // the middle of the target on the screen, the horizon, and how high the camera is at home
  A.close = () => clamp(Math.min(W, H * 0.9) * 0.56 / (unit * 1.2), 2.4, 11.4);   // how far to zoom in on an arrow that hits
  A.wide = () => clamp(H * 0.5 / (unit * 5), 1.8, 3.6);   // how far to stay zoomed in to show the target and the crowd together
  // zoom: 1 is the whole scene. at: the place on the screen that stays still while everything else grows. shake: pixels.
  A.camera = (zoom, at, shake) => { A.home(); scale = zoom; at = at || [CX, top]; shake = shake || [0, 0]; c.setTransform(D * zoom, 0, 0, D * zoom, D * (at[0] * (1 - zoom) + shake[0]), D * (at[1] * (1 - zoom) + shake[1])); };

  // On a slow device the picture is drawn with fewer pixels. Gives false when there is nothing left to save.
  if (innerWidth < 1000 && navigator.deviceMemory <= 4) most = 1.5;   // a phone with little memory starts with fewer pixels
  A.lighter = () => { if (most <= 1) return false; most = most > 1.5 ? 1.5 : 1; old = ""; return true; };

  /* ---------- 2. Simple shapes and shading ---------- */
  const path = (g, pts) => { g.beginPath(); pts.forEach((p, i) => g[i ? "lineTo" : "moveTo"](p[0], p[1])); };
  const line = (g, pts, wide, colour) => { path(g, pts); g.lineWidth = wide; g.strokeStyle = colour; g.lineCap = g.lineJoin = "round"; g.stroke(); };
  const fill = (g, pts, colour) => { path(g, pts); g.closePath(); g.fillStyle = colour; g.fill(); };
  const dot = (g, x, y, r, colour, ry) => { g.beginPath(); g.ellipse(x, y, r, ry || r, 0, 0, TAU); g.fillStyle = colour; g.fill(); };
  const down = (g, y0, y1, stops) => { const f = g.createLinearGradient(0, y0, 0, y1); stops.forEach((s) => f.addColorStop(s[0], s[1])); return f; };
  const across = (g, x0, x1, stops) => { const f = g.createLinearGradient(x0, 0, x1, 0); stops.forEach((s) => f.addColorStop(s[0], s[1])); return f; };
  const glow = (g, x, y, r, stops) => { const f = g.createRadialGradient(x, y, 0, x, y, r); stops.forEach((s) => f.addColorStop(s[0], s[1])); return f; };
  const box = (g, x, y, w, h, r) => { g.beginPath(); g.roundRect ? g.roundRect(x, y, w, h, r) : g.rect(x, y, w, h); };
  // A lighter (by above 0) or darker (by below 0) version of a #rrggbb colour. Dark tones lean to blue, as shadows do outdoors.
  const tones = {}, tone = (hex, by) => {
    const key = hex + by.toFixed(2); if (tones[key]) return tones[key];
    const to = by > 0 ? [255, 250, 232] : [18, 16, 52], n = parseInt(hex.slice(1), 16), k = Math.abs(by); return (tones[key] = "rgb(" + [n >> 16, n >> 8 & 255, n & 255].map((v, i) => Math.round(lerp(v, to[i], k))).join() + ")");
  };
  // A rounded, shaded shape along a line of points: an arm, a leg, a bow. wide: the width at each point, in pixels. The light comes from the upper left.
  const SHADES = [[1, 0, -0.5], [0.86, 0.05, -0.26], [0.66, 0.13, 0], [0.4, 0.2, 0.14], [0.17, 0.25, 0.3]];   // part of the width, how far towards the light, tone
  const PHONE = [SHADES[0], SHADES[2], SHADES[3]];
  const limb = (pts, wide, colour, flat) => {
    (flat || W >= 600 ? SHADES.slice(0, flat || 5) : PHONE).forEach((s) => {
      c.fillStyle = tone(colour, s[2]);
      const side = pts.map((p, i) => { const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; let n = [(b[1] - a[1]) / l, -(b[0] - a[0]) / l]; if (n[0] * -0.6 + n[1] * -0.8 < 0) n = [-n[0], -n[1]]; return n; });
      const mid = pts.map((p, i) => [p[0] + side[i][0] * wide[i] * s[1], p[1] + side[i][1] * wide[i] * s[1]]);
      mid.forEach((p, i) => {
        c.beginPath(); c.arc(p[0], p[1], Math.max(0.3, wide[i] * s[0] / 2), 0, TAU); c.fill(); if (!i) return;
        const q = mid[i - 1], l = Math.hypot(p[0] - q[0], p[1] - q[1]) || 1, nx = (p[1] - q[1]) / l / 2 * s[0], ny = -(p[0] - q[0]) / l / 2 * s[0];
        path(c, [[q[0] + nx * wide[i - 1], q[1] + ny * wide[i - 1]], [p[0] + nx * wide[i], p[1] + ny * wide[i]], [p[0] - nx * wide[i], p[1] - ny * wide[i]], [q[0] - nx * wide[i - 1], q[1] - ny * wide[i - 1]]]); c.closePath(); c.fill();
      });
    });
  };
  const curve = (a, b, d, e, n) => Array.from({ length: n + 1 }, (_, i) => { const t = i / n, u = 1 - t; return [0, 1].map((j) => u * u * u * a[j] + 3 * u * u * t * b[j] + 3 * u * t * t * d[j] + t * t * t * e[j]); });

  // The ComputeLounge logo, on the roof of the grandstand. Plain letters stand in for it until it has loaded.
  const LOGO = new Image(); let mark = null; const stamp = () => { mark = document.createElement("canvas"); mark.width = 1320; mark.height = 330; mark.getContext("2d").drawImage(LOGO, 0, 0, 1320, 330); }; LOGO.onload = () => { stamp(); A.reset(); if (A.changed) A.changed(); }; LOGO.src = "../images/brand/computelounge-logo-dark.svg";
  const logo = (g, x, y, w) => { if (mark && LOGO.naturalWidth) return g.drawImage(mark, x - w / 2, y - w / 8, w, w / 4); g.font = "800 " + w * 0.13 + FONT; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#fff"; g.fillText("ComputeLounge", x, y); };

  /* ---------- 3. The backdrop ---------- */
  // Sky, mountains, woods, a bank with bunting, and the mown field. Drawn once for each size, sharper than the screen, because the camera moves in on it.
  const STAND = { half: 7, rows: 3, rise: 0.52, base: 1.05, top: 3.35 };   // half: half its width. rise: from one row to the next. Metres
  function backdrop() {
    let seed = 11; const r = () => (seed = seed * 16807 % 2147483647) / 2147483647, S = Math.min(W < 600 ? (most < 2 ? 2.25 : 2.6) : Math.max(3, D * 2), 4096 / W);   // less sharp on a phone, to save memory
    const el = document.createElement("canvas"); el.width = Math.ceil(W * S); el.height = Math.ceil(H * S); const g = el.getContext("2d"); g.setTransform(S, 0, 0, S, 0, 0);
    const bank = P(0, E.BANK.top, E.BANK.z)[1], foot = P(0, GROUND, E.BANK.z)[1], m = Math.max(unit, H * 0.1);   // m: the size of far away things
    g.fillStyle = down(g, 0, bank, [[0, "#2f7fd0"], [0.45, "#7fbdec"], [0.8, "#cfe8f6"], [1, "#fbeed3"]]); g.fillRect(0, 0, W, bank + 2);
    g.fillStyle = glow(g, W * 0.3, bank * 0.3, Math.max(W, H) * 0.5, [[0, "rgba(255,246,214,.85)"], [0.12, "rgba(255,240,196,.4)"], [1, "rgba(255,240,196,0)"]]); g.fillRect(0, 0, W, bank + 2);
    const cloud = (x, y, s) => {
      const puffs = Array.from({ length: 16 }, (_, i) => { const a = (i / 15 - 0.5) * 2; return [x + a * s * 1.5, y - (1 - a * a) * s * 0.42 * r(), s * (0.24 + 0.34 * (1 - a * a) * (0.6 + 0.4 * r()))]; });
      puffs.forEach((p) => { g.fillStyle = glow(g, p[0], p[1] + p[2] * 0.3, p[2], [[0, "rgba(150,180,214,.5)"], [0.6, "rgba(160,190,220,.28)"], [1, "rgba(170,200,228,0)"]]); g.fillRect(p[0] - p[2], p[1] - p[2], p[2] * 2, p[2] * 2.4); });
      puffs.forEach((p) => { g.fillStyle = glow(g, p[0] - p[2] * 0.12, p[1] - p[2] * 0.16, p[2] * 0.92, [[0, "rgba(255,255,255,.95)"], [0.55, "rgba(255,253,246,.6)"], [1, "rgba(255,255,255,0)"]]); g.fillRect(p[0] - p[2] * 1.1, p[1] - p[2] * 1.1, p[2] * 2.2, p[2] * 2.2); });
    };
    for (let i = 0, n = Math.ceil(W / 260) + 1; i < n; i++) cloud(W * (i + 0.2 + r() * 0.6) / n, bank * (0.14 + r() * 0.42), m * (0.42 + r() * 0.5));
    // Mountains: a jagged line, bluer and paler the further away they are
    const ridge = (high, rough, step, colours) => { const pts = []; let y = 0; for (let x = -10; x <= W + 10; x += step) { y = y * 0.86 + (r() - 0.5) * rough; pts.push([x, bank - m * clamp(high + y + Math.sin(x / m * 0.55 + high * 7) * high * 0.3, 0.05, 3)]); } const tops = pts.slice(); pts.push([W + 10, bank + 4], [-10, bank + 4]); fill(g, pts, down(g, bank - m * (high + 0.5), bank, colours)); return tops; };
    const tops = ridge(0.95, 0.2, 9, [[0, "#8fa9cf"], [1, "#cddcea"]]); g.save(); path(g, tops.concat([[W + 10, bank], [-10, bank]])); g.clip();
    tops.forEach((p, i) => { if (i % 3 === 0 && p[1] < bank - m * 0.85) fill(g, [p, [p[0] + 9 + r() * 10, p[1] + m * (0.18 + r() * 0.2)], [p[0], p[1] + m * 0.1], [p[0] - 9 - r() * 8, p[1] + m * (0.14 + r() * 0.14)]], "rgba(255,255,255,.6)"); }); g.restore();
    ridge(0.55, 0.1, 8, [[0, "#7fa6a8"], [1, "#b9d3c6"]]); ridge(0.34, 0.06, 7, [[0, "#6f9f7f"], [1, "#a3c69a"]]);
    // Woods: each tree is many leaves, dark at the bottom right and bright at the upper left
    const tree = (x, h, green, pine) => {
      const y = bank + m * 0.03, dark = tone(green, -0.45), light = tone(green, 0.25);
      if (pine) { for (let i = 0; i < 6; i++) { const w = h * 0.3 * (1 - i / 7), b = y - h * i * 0.15; fill(g, [[x - w, b], [x, b - h * 0.34], [x + w, b]], i % 2 ? green : dark); fill(g, [[x - w * 0.9, b], [x, b - h * 0.34], [x - w * 0.1, b]], tone(green, 0.1)); } return; }
      for (let pass = 0; pass < 3; pass++) for (let i = 0; i < 13; i++) { const a = r() * TAU, d = Math.sqrt(r()) * h * 0.3, s = h * (0.1 + r() * 0.1) * (pass === 2 ? 0.6 : 1), o = (1 - pass) * h * 0.05; dot(g, x + Math.cos(a) * d * 1.05 + o, y - h * 0.52 + Math.sin(a) * d * 1.15 + o, s, pass ? (pass === 2 ? light : green) : dark); }
      g.fillStyle = dark; g.fillRect(x - h * 0.3, y - h * 0.22, h * 0.6, h * 0.24);
    };
    for (let x = -10; x < W + 20; x += m * (0.1 + r() * 0.1)) tree(x, m * (0.3 + r() * 0.16), ["#5d8f68", "#6b9c6a", "#54876a"][Math.floor(r() * 3)], r() < 0.3);
    g.fillStyle = down(g, bank - m * 0.9, bank, [[0, "rgba(250,240,214,0)"], [1, "rgba(250,240,214,.42)"]]); g.fillRect(0, bank - m * 0.9, W, m * 0.92);   // haze
    for (let x = -10; x < W + 20; x += m * (0.17 + r() * 0.2)) tree(x, m * (0.34 + r() * 0.26), ["#3f7d3f", "#4b8a3e", "#2f6d44", "#5b9440"][Math.floor(r() * 4)], r() < 0.2);
    // The grandstand on top of the bank. Its people are drawn by A.crowd().
    { const q = (x, y) => P(x, y, E.BANK.z + 4), w = STAND.half + 0.5, a = q(-w, STAND.top), b = q(w, 0), u = a[2], z = b[0] - a[0]; g.fillStyle = "rgba(20,30,60,.25)"; g.fillRect(a[0] + u * 0.4, a[1] + u * 0.3, z, b[1] - a[1]);
      g.fillStyle = down(g, a[1], b[1], [[0, "#1b2340"], [0.4, "#3a4670"], [1, "#56648f"]]); g.fillRect(a[0], a[1], z, b[1] - a[1]);
      for (let i = 0; i < STAND.rows; i++) { const y = q(0, STAND.base + (i + 0.9) * STAND.rise)[1]; g.fillStyle = "rgba(255,255,255,.1)"; g.fillRect(a[0], y, z, Math.max(1, u * 0.05)); g.fillStyle = "rgba(8,12,36,.25)"; g.fillRect(a[0], y + u * 0.05, z, u * 0.1); }
      [-w + 0.1, -w / 3, w / 3, w - 0.1].forEach((x) => { const t = q(x, STAND.top), m = q(x, 0.9); g.fillStyle = across(g, t[0] - u * 0.07, t[0] + u * 0.07, [[0, "#f4f7fc"], [1, "#98a3ba"]]); g.fillRect(t[0] - u * 0.06, t[1], u * 0.12, m[1] - t[1]); });
      const r0 = q(-w - 0.35, STAND.top + 0.95), h = u * 0.95; g.fillStyle = down(g, r0[1], r0[1] + h, [[0, "#26324c"], [1, "#141c30"]]); g.fillRect(r0[0], r0[1], z + u * 0.7, h); g.fillStyle = "#e8ecf6"; g.fillRect(r0[0], r0[1] - u * 0.07, z + u * 0.7, u * 0.1);
      ["#ff5252", "#ff9f1c", "#ffd60a", "#4ade80", "#22d3ee"].forEach((v, i) => { g.fillStyle = v; g.fillRect(r0[0] + (z + u * 0.7) * i / 5, r0[1] + h - u * 0.07, (z + u * 0.7) / 5 + 0.5, u * 0.07); }); logo(g, CX, r0[1] + h * 0.46, Math.min(h * 4.6, z)); }
    // The bank behind the target, with bunting on each side of the stand
    g.fillStyle = down(g, bank, foot, [[0, "#86b653"], [0.35, "#5f9a43"], [1, "#3d7434"]]); g.fillRect(0, bank, W, foot - bank + 1);
    for (let i = 0; i < W * 1.2; i++) { const x = r() * W, y = lerp(bank, foot, r()), l = m * (0.02 + r() * 0.03); g.strokeStyle = r() < 0.5 ? "rgba(214,240,140,.22)" : "rgba(20,60,26,.2)"; g.lineWidth = 0.8; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * l, y - l); g.stroke(); }
    const k = P(0, 0, E.BANK.z)[2], gap = k * 3.2, flags = ["#e5322d", "#ffd21f", "#2f8fe0", "#ffffff", "#ff8a3c", "#2fae62"]; let f = 0;
    for (let x = CX - Math.ceil(CX / gap) * gap - gap / 2; x < W + gap; x += gap) {
      if (Math.abs(x + gap / 2 - CX) < (STAND.half + 1.4) * k) continue;
      const y = bank - k * 0.25; line(g, [[x, bank + k * 0.5], [x, y - k * 0.1]], Math.max(1, k * 0.06), "#6b4a2c"); const at = (t) => [x + gap * t, y + Math.sin(t * Math.PI) * k * 0.34]; line(g, [0, 0.2, 0.4, 0.6, 0.8, 1].map(at), 0.8, "rgba(60,40,30,.8)");
      for (let i = 0; i < 8; i++) { const a = at((i + 0.15) / 8), b = at((i + 0.85) / 8); fill(g, [a, b, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + k * 0.3]], flags[f++ % 6]); }
    }
    g.fillStyle = down(g, foot - unit * 0.1, foot + unit * 0.12, [[0, "rgba(16,50,20,0)"], [0.5, "rgba(16,50,20,.3)"], [1, "rgba(16,50,20,0)"]]); g.fillRect(0, foot - unit * 0.1, W, unit * 0.22);
    // The field, mown in squares
    g.fillStyle = down(g, foot, H, [[0, "#8fc25a"], [0.25, "#6fb04a"], [1, "#3f8f38"]]); g.fillRect(0, foot, W, H - foot);
    const close = -BACK * 0.8, rows = []; for (let z = E.BANK.z; z > close; z -= 7) { rows.push(z); if (P(0, GROUND, z)[1] > H) break; } rows.push(close);
    for (let i = 1; i < rows.length; i++) for (let x = -41.25, j = 0; x < 41; x += 2.5, j++) if ((i + j) % 2) fill(g, [P(x, GROUND, rows[i - 1]), P(x + 2.5, GROUND, rows[i - 1]), P(x + 2.5, GROUND, rows[i]), P(x, GROUND, rows[i])], "rgba(226,255,150,.13)");
    g.fillStyle = glow(g, W * 0.3, foot, Math.max(W, H) * 0.7, [[0, "rgba(255,244,180,.3)"], [1, "rgba(255,244,180,0)"]]); g.fillRect(0, foot, W, H - foot);   // sunlight
    const blade = (x, y, l, colour, wide) => { g.strokeStyle = colour; g.lineWidth = wide; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + (r() - 0.5) * l * 0.3, y - l * 0.6, x + (r() - 0.5) * l, y - l); g.stroke(); };
    for (let i = 0, n = Math.min(11000, W * H / 42); i < n; i++) { const q = Math.pow(i / n, 0.8), y = lerp(foot, H + 6, q), l = 1.2 + q * q * near * 0.06; blade(r() * W, y, l, ["rgba(220,250,130,.3)", "rgba(20,70,24,.26)", "rgba(120,190,70,.35)"][i % 3], 0.6 + q * 0.9); }
    for (let i = 0; i < W / 9; i++) { const q = 0.3 + r() * 0.7, x = r() * W, y = lerp(foot, H, q), s = 0.5 + q * near * 0.008; dot(g, x, y - s, s, r() < 0.6 ? "#fff" : "#ffe14a"); }   // daisies and buttercups
    for (let i = 0; i < W / 5; i++) { const x = r() * W, l = near * (0.05 + r() * 0.09); for (let j = 0; j < 4; j++) blade(x + j * 2, H + 3, l, j % 2 ? "rgba(36,100,36,.75)" : "rgba(150,214,84,.6)", 1.5); }   // long grass at the front
    const v = g.createRadialGradient(W / 2, H * 0.45, Math.min(W, H) * 0.45, W / 2, H * 0.5, Math.hypot(W, H) * 0.62); v.addColorStop(0, "rgba(10,16,50,0)"); v.addColorStop(1, "rgba(10,16,50,.3)"); g.fillStyle = v; g.fillRect(0, 0, W, H);
    return el;
  }
  const under = () => { c.fillStyle = "#7fbdec"; c.fillRect(0, 0, W, hor); c.fillStyle = "#57a543"; c.fillRect(0, hor, W, H - hor); };   // plain sky and grass first, so an old frame can never show through
  // Numbers painted on the grass, made of blocks: 3 across and 5 along. They are long, like the letters on a road, because they are seen from low down.
  const BLOCKS = ["111101101101111", "010110010010111", "111001111100111", "111001111001111", "101101111001001", "111100111001111", "111100111101111", "111001001001001", "111101111101111", "111101111001111"];
  const painted = (text, z) => {
    const w = 0.26, l = 1.05, wide = (text.length * 4 - 1) * w; c.beginPath();
    [...text].forEach((d, n) => [...BLOCKS[d]].forEach((on, i) => {
      if (on === "0") return; const x = n * 4 * w - wide / 2 + i % 3 * w, near = z + (4 - Math.floor(i / 3)) * l; if (A.gap(near) < 1.2) return;
      const a = P(x, GROUND, near), b = P(x, GROUND, near + l); c.moveTo(a[0], a[1]); c.lineTo(a[0] + w * a[2], a[1]); c.lineTo(b[0] + w * b[2], b[1]); c.lineTo(b[0], b[1]); c.closePath();
    })); c.fill();
  };
  // The lane, and the distance: a line and a peg on each side every 10 metres, and a painted number and a board every 20
  const lane = () => {
    const close = Math.max(-BACK * 0.8, go - BACK + 1.2), w = 0.05; c.fillStyle = "rgba(255,255,255,.72)";
    [-1, 1].forEach((s) => { const a = P(s * 1.9, GROUND, FAR + 2), b = P(s * 1.9, GROUND, close); if (A.gap(FAR) > 2) fill(c, [[a[0] - a[2] * w, a[1]], [a[0] + a[2] * w, a[1]], [b[0] + b[2] * w, b[1]], [b[0] - b[2] * w, b[1]]], "rgba(255,255,255,.72)"); });
    for (let z = FAR - 10; z > 0; z -= 10) {
      if (A.gap(z) < 1.5) continue; const p = P(-1.9, GROUND, z), q = P(1.9, GROUND, z), k = p[2]; line(c, [p, q], Math.max(0.7, k * 0.05), "rgba(255,255,255,.6)");
      if (z % 20 === 0) { c.fillStyle = "rgba(255,255,255,.8)"; painted(String(z), z + 0.9); }
      [-1, 1].forEach((s) => { const a = P(s * 2.1, GROUND, z), h = k * 0.34; line(c, [a, [a[0], a[1] - h]], Math.max(1, k * 0.05), "#ffffff"); line(c, [[a[0], a[1] - h * 0.72], [a[0], a[1] - h]], Math.max(1, k * 0.05), "#e5322d"); });
      if (z % 20) continue;
      const a = P(2.6, GROUND, z), h = k * 0.34, b = Math.max(24, k * 0.62), t = b * 0.5, x = a[0] - b / 2, y = a[1] - h - t; const show = a[0] + b / 2 > W - 62 ? clamp(go / 30, 0, 1) : 1; if (!show) continue; c.save(); c.globalAlpha = show;   // behind the power meter on a phone, so they fade in when the camera leaves
      dot(c, a[0] + b * 0.16, a[1], b * 0.45, "rgba(14,50,18,.28)", b * 0.07); line(c, [a, [a[0], a[1] - h]], Math.max(1.5, k * 0.045), "#6b4a2c"); box(c, x, y, b, t, t * 0.18); c.fillStyle = "#ffffff"; c.fill(); c.strokeStyle = "#2b3a68"; c.lineWidth = Math.max(1, b * 0.03); c.stroke();
      c.fillStyle = "#1b1057"; c.font = "700 " + b * 0.3 + FONT; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText(z + " m", a[0], y + t * 0.54); c.restore();
    }
  };
  // At home the stored picture is copied as it is. When the camera flies, everything above the field is made bigger, and the field is laid again in
  // thin strips, each one copied from the place in the picture that is the right distance away. The mown squares repeat every 14 metres.
  A.background = () => {
    under(); if (!go && !camX && camY === CAM) { c.drawImage(scale > 1.02 ? scene : flat, 0, 0, W, H); return lane(); }
    const S = scene.width / W, K = unit * (FAR + BACK), deep = E.BANK.z + BACK, d = deep - go, k = K / d, q = deep / d, eye = camY - GROUND, foot = hor + A.EYE * K / deep;
    c.fillStyle = "#57a543"; c.fillRect(-W, hor, W * 3, H * 2);
    // Copies a band of the picture. If its right edge comes into view, the same band is put beside it, mirrored, so there is no gap.
    const band = (sy, sh, x, y, w, h) => { c.drawImage(scene, 0, sy, scene.width, sh, x, y, w, h); if (x + w + slid < W) { c.save(); c.translate((x + w) * 2 - 1, 0); c.scale(-1, 1); c.drawImage(scene, 0, sy, scene.width, sh, x, y, w, h); c.restore(); } };
    const far = hor + eye * k, low = hor + eye * K / 1.2, step = 7, end = Math.min(low, H * 1.6);
    for (let y = far; y < end; y += step) {
      const d1 = eye * K / (y - hor), d2 = eye * K / (y + step - hor); let m = go; if (m > 2 * d2 + 14) m -= 14 * Math.ceil((m - 2 * d2 - 14) / 14);
      const a = hor + A.EYE * K / (d1 + m), b = hor + A.EYE * K / (d2 + m), z = (d1 + d2) / 2, wide = (z + m) / z; if (a >= H) break;
      band(a * S, Math.max(1, Math.min(b, H) * S - a * S), CX - CX * wide - camX * K / z, y, W * wide, step + 0.7);
    }
    band(0, foot * S, CX - CX * q - camX * k, far - foot * q, W * q, foot * q + 0.7); lane();
  };
  // While the player aims, nothing behind moves fast. The backdrop and the crowd are kept as one picture, drawn again 10 times a second.
  A.waiting = (t) => {
    if (!held || t - heldAt >= 0.1 || t < heldAt) {
      const real = c; held = held || copy(); heldAt = t; c = held.getContext("2d"); c.setTransform(D, 0, 0, D, 0, 0); A.background(); A.crowd(t, "idle", 0); c = real;
    }
    under(); c.drawImage(held, 0, 0, W, H);
  };

  /* ---------- 4. The crowd and breeze ---------- */
  // Every person is drawn once in four poses on one sheet, and then copied from it: 0 watching, 1 clapping, 2 arms up, 3 hands on head.
  const PX = 110, CW = 0.96, CH = 1.25, PEOPLE = 12; let sheet = null;
  function people() {
    sheet = document.createElement("canvas"); sheet.width = PEOPLE * CW * PX; sheet.height = 4 * CH * PX; const g = sheet.getContext("2d");
    const shirts = ["#ffa02e", "#3fd8ff", "#a6f04a", "#ff86c8", "#ffd60a", "#ff5252", "#ffffff", "#7c6cf0", "#4ade80", "#f97316", "#38bdf8", "#e879a8"], skins = ["#e0a47a", "#8d5a3a", "#f2c8a4", "#bd8052", "#6e4630"], hairs = ["#2a1c17", "#5a371f", "#b0662c", "#e2bd6a", "#17120f", "#8b8f9a"];
    for (let i = 0; i < PEOPLE; i++) for (let pose = 0; pose < 4; pose++) {
      const shirt = shirts[i], skin = skins[i % 5], hair = hairs[i * 5 % 6]; g.setTransform(PX, 0, 0, -PX, (i + 0.5) * CW * PX, (pose + 1) * CH * PX);   // metres, y up, from the middle of the waist
      g.save(); g.beginPath(); g.rect(-CW / 2, 0.005, CW, CH - 0.01); g.clip();
      const arm = (s, e, h, back) => { line(g, [[s * 0.17, 0.44], [s * e[0], e[1]]], 0.1, tone(shirt, back ? -0.35 : -0.18)); line(g, [[s * e[0], e[1]], [s * h[0], h[1]]], 0.075, tone(skin, -0.08)); dot(g, s * h[0], h[1], 0.05, skin); };
      if (pose === 3) [-1, 1].forEach((s) => arm(s, [0.36, 0.62], [0.1, 0.84], true)); if (pose === 2) [-1, 1].forEach((s) => arm(s, [0.3, 0.66], [0.36 - (i % 3) * 0.05, 1.02 + (i % 2) * 0.08], true));
      if (i % 3 === 1) { box(g, -0.155, 0.4, 0.31, 0.36, 0.12); g.fillStyle = hair; g.fill(); }   // long hair, behind the shoulders
      g.fillStyle = across(g, -0.22, 0.22, [[0, tone(shirt, 0.18)], [0.5, shirt], [1, tone(shirt, -0.35)]]); box(g, -0.21, -0.1, 0.42, 0.62, 0.13); g.fill(); line(g, [[0, 0.5], [0, 0.58]], 0.1, tone(skin, -0.25));
      dot(g, 0, 0.7, 0.125, skin, 0.145); g.beginPath(); g.ellipse(0, 0.755, 0.137, 0.115, 0, -0.15, Math.PI + 0.15); g.fillStyle = hair; g.fill(); if (i % 4 === 2) { g.beginPath(); g.ellipse(0, 0.77, 0.145, 0.1, 0, 0, Math.PI); g.fillStyle = tone(shirt, -0.2); g.fill(); g.fillRect(-0.15, 0.755, 0.3, 0.03); }   // a cap
      [-1, 1].forEach((s) => dot(g, s * 0.047, 0.7, 0.014, "#1d1410", 0.018)); const sad = pose === 3;
      if (pose === 2) { dot(g, 0, 0.635, 0.042, "#6e1e22", 0.034); g.fillStyle = "#fff"; g.fillRect(-0.03, 0.648, 0.06, 0.014); } else if (sad) dot(g, 0, 0.628, 0.022, "#6e1e22", 0.028); else { g.beginPath(); g.arc(0, 0.665, 0.045, Math.PI * 1.15, Math.PI * 1.85); g.lineWidth = 0.014; g.strokeStyle = "#7a2f2c"; g.stroke(); }
      if (pose === 0) [-1, 1].forEach((s) => arm(s, [0.25, 0.22], [0.16, 0.02])); if (pose === 1) [-1, 1].forEach((s) => arm(s, [0.26, 0.24], [0.03, 0.42])); g.restore();
    }
  }
  // mood: "idle", "wild" (a bullseye), "cheer", "clap", "ooh" (so close) or "aww". since: seconds since the arrow landed. score: shown on cards that some people hold up.
  A.crowd = (t, mood, since, score) => {
    if (!sheet) people(); const moving = t > 0, fade = clamp(1.3 - since / 3.6, 0, 1), many = Math.floor(STAND.half * 2 / 0.64);
    for (let r = STAND.rows - 1; r >= 0; r--) for (let j = 0; j < many; j++) {
      const n = r * 100 + j, h = any(n + 700), x = (j - (many - 1) / 2) * 0.64 + (r % 2) * 0.3 + (any(n + 900) - 0.5) * 0.16, late = mood === "wild" ? Math.abs(x) * 0.045 : h * 0.3, on = mood !== "idle" && since > late, s = since - late; let pose = 0, up = moving ? Math.sin(t * (1 + h) + n) * 0.012 : 0, lean = 0;
      if (!on) { if (moving && h < 0.07) { pose = 2; lean = Math.sin(t * 5 + n) * 0.1; } }
      else if (mood === "wild") { pose = 2; if (moving) { up = Math.abs(Math.sin(s * (6.5 + h * 1.5) + h)) * 0.34 * fade; lean = Math.sin(s * 6 + n) * 0.12; } }
      else if (mood === "cheer") { pose = h < 0.7 ? 2 : 1; if (moving) { up = Math.abs(Math.sin(s * 6 + h * 5)) * (h < 0.7 ? 0.19 : 0.04) * fade; lean = Math.sin(s * 5 + n) * 0.08; } }
      else if (mood === "clap") { pose = h < 0.12 ? 2 : moving && Math.sin(s * 17 + n) < -0.25 ? 0 : 1; up = moving ? Math.abs(Math.sin(s * 5 + n)) * 0.04 : 0; }
      else if (mood === "ooh") { pose = s < 1.5 ? (h < 0.72 ? 3 : 2) : 1; if (moving) { up = s < 0.3 ? Math.sin(s / 0.3 * Math.PI) * 0.16 : 0; lean = s < 1.5 ? Math.sin(s * 3 + n) * 0.05 : 0; } }
      else { pose = h < 0.5 && s < 2 ? 3 : 0; if (moving) { up = -0.08 * clamp(s * 3, 0, 1); lean = Math.sin(s * 2 + n) * 0.04 + (h - 0.5) * 0.1; } }
      const p = P(x, STAND.base + r * STAND.rise + up, E.BANK.z + 1 + r * 0.9), k = p[2], i = Math.floor(any(n + 40) * PEOPLE), w = CW * k, v = CH * k; if (p[0] < -w || p[0] > W + w) continue;
      c.save(); c.translate(p[0], p[1]); if (lean) c.rotate(lean); c.drawImage(sheet, i * CW * PX, pose * CH * PX, CW * PX, CH * PX, -w / 2, -v, w, v);
      if (on && score && pose === 2 && n % 6 === 1) { c.fillStyle = "#fff"; box(c, -k * 0.3, -k * 1.5, k * 0.6, k * 0.42, k * 0.05); c.fill(); c.fillStyle = "#1b1057"; c.font = "800 " + k * 0.32 + FONT; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText(score, 0, -k * 1.28); }   // a score card
      else if (on && pose === 2 && n % 5 === 2) { const q = moving ? Math.sin(s * 9 + n) * 0.5 : 0; c.translate(k * 0.3, -k * 1.02); c.rotate(q); line(c, [[0, 0], [0, -k * 0.5]], Math.max(0.6, k * 0.03), "#f4f1e6"); fill(c, [[0, -k * 0.5], [k * 0.42, -k * 0.4], [0, -k * 0.24]], ["#ff5252", "#ffd60a", "#22d3ee", "#4ade80"][n % 4]); }   // a flag
      c.restore();
    }
    if (moving && (mood === "wild" || mood === "cheer") && since < 2.6) for (let i = 0; i < 5; i++) { const n = Math.floor(t * 9) * 7 + i; if (any(n) < (mood === "wild" ? 0.6 : 0.3)) { const p = P((any(n + 1) - 0.5) * STAND.half * 2, STAND.base + 0.7 + any(n + 2) * 1.3, E.BANK.z + 1), r = p[2] * 0.5; c.fillStyle = glow(c, p[0], p[1], r, [[0, "rgba(255,255,255,.95)"], [0.25, "rgba(240,246,255,.6)"], [1, "rgba(255,255,255,0)"]]); c.fillRect(p[0] - r, p[1] - r, r * 2, r * 2); } }   // cameras
    // The wall in front of them
    const a = P(0, E.BANK.top + 0.42, E.BANK.z), k = a[2], h = k * 0.72, w = k * (STAND.half * 2 + 2); c.fillStyle = down(c, a[1], a[1] + h, [[0, "#46557f"], [1, "#2a3556"]]); c.fillRect(a[0] - w / 2, a[1], w, h); c.fillStyle = "#e8ecf6"; c.fillRect(a[0] - w / 2, a[1], w, k * 0.09); c.fillStyle = "rgba(10,14,36,.28)"; for (let i = 1; i < 10; i++) c.fillRect(a[0] - w / 2 + w * i / 10, a[1] + k * 0.09, Math.max(0.5, k * 0.03), h - k * 0.09);
  };
  // Petals that drift across with the wind
  A.breeze = (wind, t) => {
    const drift = E.parts(wind).x, many = wind.speed ? Math.round(W / 60) : 0; for (let i = 0; i < many; i++) {
      const deep = 0.4 + any(i) * 0.6, span = W + 40, x = (((any(i + 50) * span + drift * t * 24 * deep) % span) + span) % span - 20, y = H * (0.12 + any(i + 90) * 0.75) + Math.sin(t * (1 + any(i + 7)) + i) * 12 * deep, a = t * (1 + any(i + 3) * 2) + i;
      c.save(); c.translate(x, y); c.rotate(a); c.scale(1, 0.35 + 0.5 * Math.abs(Math.sin(a * 1.3))); dot(c, 0, 0, 3.6 * deep, i % 3 ? "rgba(255,240,244,.75)" : "rgba(255,206,120,.75)", 2 * deep); c.restore();
    }
  };

  /* ---------- 5. The target ---------- */
  // tilt: how far it is rocked back, as an angle. Everything drawn by inside() rocks with it.
  A.rocked = (tilt, inside) => { const f = P(0, GROUND, FAR); c.save(); c.translate(f[0], f[1]); c.rotate(tilt); c.scale(1, 1 - Math.abs(tilt) * 0.5); c.translate(-f[0], -f[1]); inside(); c.restore(); };
  // lit: the ring that was hit (0 is the bullseye), or -1. Its edge glows.
  A.target = (lit) => {
    const big = scale > 1.8 ? 1 : 0, q = big ? Math.min(A.close(), 1500 / (unit * 3.2 * D)) : 1.25, w = unit * 3.2, x = CX - w * 0.5, y = top - unit * 0.95;   // drawn once for near and once for far away, and then copied
    if (!butts[big]) { const real = c, el = butts[big] = document.createElement("canvas"); el.width = el.height = Math.ceil(w * q * D); c = el.getContext("2d"); c.setTransform(D * q, 0, 0, D * q, -x * D * q, -y * D * q); butt(); c = real; }
    c.imageSmoothingQuality = "high"; c.drawImage(butts[big], x, y, w, w); if (lit >= 0) halo(lit);
  };
  const halo = (lit) => [[0.05, 0.25], [0.022, 1]].forEach((w) => { c.beginPath(); c.arc(CX, top, R[lit].radius * unit, 0, TAU); c.lineWidth = Math.max(1.4, unit * w[0]); c.strokeStyle = "rgba(109,255,196," + w[1] + ")"; c.stroke(); });
  const butt = () => {
    const edge = R[R.length - 1].radius * unit, x = CX, y = top, u = unit, at = (a, b, z) => P(a, b, FAR + (z || 0)), wood = "#a06a38";
    const foot = at(0, GROUND); dot(c, foot[0] + u * 0.16, foot[1], u * 0.82, "rgba(12,44,16,.3)", u * 0.07); dot(c, foot[0] + u * 0.06, foot[1], u * 0.6, "rgba(12,44,16,.25)", u * 0.04);
    limb([at(0.05, 0.3), at(0.12, GROUND, 1.6)], [u * 0.05, u * 0.05], tone2(wood)); limb([at(-0.28, 0.7), at(-0.58, GROUND)], [u * 0.06, u * 0.075], wood); limb([at(0.28, 0.7), at(0.58, GROUND)], [u * 0.06, u * 0.075], wood); limb([at(-0.5, -0.78), at(0.5, -0.78)], [u * 0.055, u * 0.055], wood);
    // The round straw boss behind the face
    dot(c, x + u * 0.045, y + u * 0.05, edge * 1.13, "#5b4120"); dot(c, x + u * 0.02, y + u * 0.025, edge * 1.13, "#8a6530"); dot(c, x, y, edge * 1.13, glow(c, x - edge * 0.4, y - edge * 0.5, edge * 1.9, [[0, "#f3d793"], [0.6, "#d3a857"], [1, "#a47a38"]]));
    c.lineWidth = Math.max(0.5, u * 0.008); c.strokeStyle = "rgba(112,76,28,.55)"; [1.1, 1.065, 1.03].forEach((q) => { c.beginPath(); c.arc(x, y, edge * q, 0, TAU); c.stroke(); });
    for (let i = 0; i < 44; i++) { const a = i / 44 * TAU, q = edge * 1.12, l = u * (0.01 + any(i) * 0.05), w = a + (any(i + 60) - 0.5); line(c, [[x + Math.cos(a) * q, y + Math.sin(a) * q], [x + Math.cos(a) * q + Math.cos(w) * l, y + Math.sin(a) * q + Math.sin(w) * l]], Math.max(0.5, u * 0.009), i % 2 ? "#e6c479" : "#b98f48"); }
    // The paper face
    for (let i = R.length - 1; i >= 0; i--) { dot(c, x, y, R[i].radius * u, glow(c, x - edge * 0.35, y - edge * 0.45, edge * 1.7, [[0, tone(COLOURS[i], 0.2)], [0.5, COLOURS[i]], [1, tone(COLOURS[i], -0.3)]])); c.lineWidth = Math.max(0.7, u * 0.01); c.strokeStyle = "rgba(255,255,255,.9)"; c.stroke(); }
    c.lineWidth = Math.max(0.4, u * 0.004); R.forEach((z, i) => { const inner = i ? R[i - 1].radius : 0; c.beginPath(); c.arc(x, y, (z.radius + inner) / 2 * u, 0, TAU); c.strokeStyle = i === 0 ? "rgba(120,80,0,.55)" : "rgba(255,255,255,.35)"; c.stroke(); });
    const plus = E.SETTINGS.centre.radius * u;   // an arrow that lands inside the plus scores 100
    line(c, [[x - plus, y], [x + plus, y]], Math.max(0.6, u * 0.0065), "#5c3a00"); line(c, [[x, y - plus], [x, y + plus]], Math.max(0.6, u * 0.0065), "#5c3a00");
    c.font = "700 " + u * 0.075 + FONT; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = "#fff"; for (let i = 1; i < R.length; i++) c.fillText(R[i].points, x, y + (R[i].radius * 0.5 + R[i - 1].radius * 0.5) * u);
    [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach((d) => dot(c, x + d[0] * edge * 0.745, y + d[1] * edge * 0.745, Math.max(0.8, u * 0.014), "#e9edf3"));   // the pins
    c.save(); c.beginPath(); c.arc(x, y, edge, 0, TAU); c.clip(); c.fillStyle = glow(c, x - edge * 0.5, y - edge * 0.6, edge * 1.3, [[0, "rgba(255,255,255,.22)"], [1, "rgba(255,255,255,0)"]]); c.fillRect(x - edge, y - edge, edge * 2, edge * 2); c.restore();
  };
  const tone2 = () => "#6e4826";   // the back leg is in the shade

  /* ---------- 6. The arrow ---------- */
  // tip: { x, y, z } in metres. way: the direction it is moving on the screen, as an angle. long: its length in the scene, in pixels. fat: how thick it is, as pixels for one metre.
  // o: { colour, flex: how far the shaft is bent, as a part of its length, spin: an angle, trail: the last places it has been, edge: 1 to 0, a light line around it, hole: it is in the target }
  A.arrow = (tip, way, long, o) => {
    const fat = Math.max(long / ARROW, 185 / scale), a = A.P(tip), b = [a[0] - Math.cos(way) * long, a[1] - Math.sin(way) * long];
    if (o.trail) {   // one soft ribbon that gets thinner and fainter behind it
      const q = o.trail.map((p) => A.P(p)), n = q.length - 1, side = (i, s) => { const p = q[Math.max(0, i - 1)], e = q[Math.min(n, i + 1)], l = Math.hypot(e[0] - p[0], e[1] - p[1]) || 1, w = fat * 0.03 * i / n; return [q[i][0] - (e[1] - p[1]) / l * w * s, q[i][1] + (e[0] - p[0]) / l * w * s]; };
      const f = c.createLinearGradient(q[0][0], q[0][1], q[n][0], q[n][1]); f.addColorStop(0, "rgba(255,255,255,0)"); f.addColorStop(1, "rgba(255,255,255,.6)"); fill(c, q.map((_, i) => side(i, 1)).concat(q.map((_, i) => side(n - i, -1))), f);
    }
    const len = Math.hypot(a[0] - b[0], a[1] - b[1]) || 1, dx = (a[0] - b[0]) / len, dy = (a[1] - b[1]) / len, nx = -dy, ny = dx, k = fat, bend = (o.flex || 0) * len;
    const at = (t) => { const s = Math.sin(t * Math.PI) * bend; return [lerp(b[0], a[0], t) + nx * s, lerp(b[1], a[1], t) + ny * s]; }, shaft = Array.from({ length: 9 }, (_, i) => at(i / 8 * (o.hole ? 1 : 0.95)));
    if (o.hole) { c.save(); c.globalAlpha = 0.28; line(c, [a, [b[0] + len * 0.24, b[1] + len * 0.4]], k * 0.016, "#0b0a20"); c.restore(); dot(c, a[0], a[1], k * 0.02, "#14102e"); }   // its shadow, and the hole
    if (!o.hole) line(c, shaft, k * 0.045, "rgba(255,255,255," + 0.6 * (o.edge === undefined ? 1 : o.edge) + ")");   // a light edge, so it can be seen against the trees
    line(c, shaft, k * 0.02, "#1d1410"); line(c, shaft, k * 0.013, "#3a3f4d"); line(c, shaft.map((p) => [p[0] - k * 0.002, p[1] - k * 0.003]), k * 0.004, "#c9d3e6");
    if (!o.hole) { const p = at(0.94), w = k * 0.012; fill(c, [a, [p[0] + nx * w, p[1] + ny * w], [p[0] - nx * w, p[1] - ny * w]], "#eef3f8"); }
    [0, 1, 2].map((i) => (o.spin || 0) + 0.6 + i * TAU / 3).sort((p, q) => Math.sin(p) - Math.sin(q)).forEach((v) => {   // three feathers, turning with the shaft
      const h = Math.cos(v) * k * 0.045, p = at(0.03), q = at(0.07), e = at(0.25), m = at(0.2); fill(c, [p, [q[0] + nx * h - dx * k * 0.012, q[1] + ny * h - dy * k * 0.012], [m[0] + nx * h * 0.75, m[1] + ny * h * 0.75], e], tone(o.colour, Math.sin(v) * 0.3));
    });
    dot(c, b[0], b[1], k * 0.014, "#fff6c8");
  };
  A.shade = (p) => { const s = P(p.x, GROUND, p.z); dot(c, s[0], s[1], Math.max(3, s[2] * 0.16), "rgba(10,40,14,.38)", Math.max(1, s[2] * 0.022)); };   // the arrow's shadow on the grass

  // Darkens what is behind the arrow, so the eye stays on it. how: 0 to 1.
  A.dim = (how) => { if (how > 0.01) { c.save(); c.setTransform(D, 0, 0, D, 0, 0); c.fillStyle = "rgba(12,14,44," + 0.14 * how + ")"; c.fillRect(0, 0, W, H); c.restore(); } };
  // Streaks of air that rush out from the far end of the range. move: how far the picture has slid. hard: 0 to 1, t: seconds.
  A.rush = (move, hard, t) => {
    if (hard <= 0.02) return; const L = Math.hypot(W, H) * 0.7, x = CX + move[0], y = hor + move[1];
    for (let i = 0; i < 18; i++) { const a = any(i + 37) * TAU, far = (any(i + 11) + t * (1.1 + any(i + 23) * 0.8)) % 1, r0 = L * (0.16 + far * far), r1 = r0 + L * (0.03 + far * 0.16), cos = Math.cos(a), sin = Math.sin(a); line(c, [[x + cos * r0, y + sin * r0], [x + cos * r1, y + sin * r1]], 0.8 + far * 2, "rgba(255,255,255," + 0.32 * hard * far + ")"); }
  };
  // The points, which jump out of the target. at: where the arrow went in, on the screen.
  A.score = (at, text, t, gold) => {
    if (t < 0 || t > 1.5) return; const grow = t < 0.16 ? 1.45 * (t / 0.16) : 1 + 0.45 * Math.exp(-(t - 0.16) * 13), size = clamp(Math.min(W, H) * 0.13, 40, 84) * grow, y = Math.max(size * 0.7, at[1] - size * 1.3 - 46 * (1 - Math.exp(-t * 3)));
    c.save(); c.globalAlpha = clamp((1.5 - t) * 3, 0, 1); c.font = "800 " + size + FONT; c.textAlign = "center"; c.textBaseline = "middle"; c.lineJoin = "round"; c.lineWidth = size * 0.2; c.strokeStyle = "#1b1057"; c.strokeText(text, at[0], y); c.fillStyle = gold ? "#ffd84d" : "#ffffff"; c.fillText(text, at[0], y); c.restore();
  };

  /* ---------- 7. Bits that fly up ---------- */
  // at: where the arrow went in. t: seconds since then. kind: "straw", "gold" (a bullseye) or "grass".
  A.burst = (at, t, kind) => {
    const p = A.P(at), k = p[2], many = kind === "grass" ? 22 : 30, colours = { straw: ["#f3d793", "#d3a857", "#fff3cf"], gold: ["#ffd21f", "#fff6b0", "#ffb52e"], grass: ["#6fb04a", "#3c7a30", "#6b4a2c"] }[kind];
    if (t < 0.45) { const q = t / 0.45, e = 1 - (1 - q) * (1 - q); c.beginPath(); c.arc(p[0], p[1], k * (0.03 + e * (kind === "gold" ? 0.55 : 0.3)), 0, TAU); c.lineWidth = Math.max(0.6, k * 0.03 * (1 - q)); c.strokeStyle = "rgba(255,255,255," + 0.9 * (1 - q) + ")"; c.stroke(); }
    if (t < 0.12 && kind !== "grass") { c.fillStyle = glow(c, p[0], p[1], k * 0.35, [[0, "rgba(255,255,240," + (1 - t / 0.12) + ")"], [1, "rgba(255,255,220,0)"]]); c.fillRect(p[0] - k * 0.35, p[1] - k * 0.35, k * 0.7, k * 0.7); }
    if (t < 1.1) for (let i = 0; i < many; i++) {
      const a = any(i + 200) * TAU, v = 0.3 + any(i + 300) * 1.1, x = Math.cos(a) * v * t, y = (Math.sin(a) * v * 0.7 + (kind === "grass" ? 1.5 : 0.7)) * t - 2.6 * t * t, s = k * (0.012 + any(i + 400) * 0.026), w = a + t * (any(i + 500) - 0.5) * 22, q = [p[0] + x * k, p[1] - y * k];
      c.globalAlpha = clamp((1.1 - t) * 2, 0, 1); line(c, [[q[0] - Math.cos(w) * s, q[1] - Math.sin(w) * s], [q[0] + Math.cos(w) * s, q[1] + Math.sin(w) * s]], Math.max(0.5, k * 0.008), colours[i % 3]);
    }
    c.globalAlpha = 1;
  };

  /* ---------- 8. The archer ---------- */
  // A person seen from behind and to the right, standing side-on to the target. Sizes are in metres: x to the right, y up from the grass.
  // o: { aim, draw: how far the string is pulled back now (0 not at all, 1 to the chin, a little more for too much power), reach: how far it was pulled for this shot, raise: 0 (bow down) to 1 (ready), armed: an arrow is on the string,
  // let: seconds since the fingers let go, or -1, loose: seconds since the arrow left the string, or -1, colour: the shirt, look: a number that picks the hair and skin, t: seconds, for breathing, fade: 0 to 1 }
  const LOOKS = [["#e0a47a", "#4a2c1a", 1], ["#8d5a3a", "#1c1412", 0], ["#f2c8a4", "#b0662c", 1], ["#bd8052", "#2a1c17", 0]];   // skin, hair, 1 for a ponytail
  A.archer = (o) => {
    if (o.fade >= 1) return;
    if (!o.fade) return figure(o);
    const el = c.canvas, real = c, m = c.getTransform(); if (!layer) { layer = document.createElement("canvas"); layer.width = el.width; layer.height = el.height; }   // drawn on its own sheet, so it fades as one piece
    c = layer.getContext("2d"); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, layer.width, layer.height); c.setTransform(m); figure(o); c = real;
    c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1 - o.fade; c.drawImage(layer, 0, 0); c.restore();
  };
  A.tilt = (aim) => slope + aim.y * 0.1;   // how steeply the bow points up when it is ready, as an angle
  function figure(o) {
    const k = near, look = LOOKS[o.look % LOOKS.length], skin = look[0], hair = look[1], px = (p) => [stand + p[0] * k, hor + (A.EYE - p[1]) * k], body = (pts, wide, colour, flat) => limb(pts.map(px), wide.map((w) => w * k), colour, flat);
    const b = Math.sin(o.t * 1.8) * 0.005, d = o.draw, off = o.loose, went = off >= 0, open = o.let >= 0, free = open ? 1 - Math.pow(1 - clamp(o.let / 0.26, 0, 1), 3) : 0, kick = went ? Math.exp(-off * 9) * Math.sin(off * 34) : 0, tremble = d > 0.5 ? Math.sin(o.t * 31) * (d > 1 ? 0.005 : 0.0022) * d : 0;   // an arm that is pulled too far shakes more
    const turn = lerp(-0.95, A.tilt(o.aim) + tremble + kick * 0.05, o.raise), cos = Math.cos(turn), sin = Math.sin(turn), front = [0.12, 1.41 + b], back = [-0.14, 1.42 + b];
    const arm = (x, y) => [front[0] + x * cos - y * sin, front[1] + x * sin + y * cos];   // x: along the bow arm, y: across it
    const g = px([0, 0]); dot(c, g[0] + 0.2 * k, g[1] + 0.01 * k, 0.62 * k, "rgba(8,36,12,.26)", 0.085 * k); dot(c, g[0] + 0.06 * k, g[1], 0.42 * k, "rgba(8,36,12,.3)", 0.06 * k);
    // Legs and shoes
    const shoe = (x, y) => { const q = px([x, y]), s = k; c.beginPath(); c.moveTo(q[0] - 0.05 * s, q[1] - 0.055 * s); c.bezierCurveTo(q[0] + 0.02 * s, q[1] - 0.085 * s, q[0] + 0.07 * s, q[1] - 0.05 * s, q[0] + 0.14 * s, q[1] - 0.032 * s); c.quadraticCurveTo(q[0] + 0.18 * s, q[1] - 0.02 * s, q[0] + 0.17 * s, q[1] + 0.008 * s); c.lineTo(q[0] - 0.065 * s, q[1] + 0.008 * s); c.closePath(); c.fillStyle = down(c, q[1] - 0.08 * s, q[1], [[0, "#ffffff"], [1, "#b9c2d6"]]); c.fill(); line(c, [[q[0] - 0.06 * s, q[1] + 0.006 * s], [q[0] + 0.165 * s, q[1] + 0.006 * s]], 0.022 * s, "#2b2f45"); line(c, [[q[0] + 0.01 * s, q[1] - 0.05 * s], [q[0] + 0.07 * s, q[1] - 0.02 * s]], 0.016 * s, o.colour); };
    shoe(0.2, 0.05); body([[0.055, 0.9], [0.13, 0.68], [0.17, 0.48], [0.195, 0.27], [0.205, 0.08]], [0.185, 0.165, 0.128, 0.112, 0.1], "#232c50"); shoe(-0.21, 0.012); body([[-0.055, 0.9], [-0.1, 0.68], [-0.15, 0.47], [-0.185, 0.26], [-0.2, 0.05]], [0.2, 0.182, 0.14, 0.12, 0.108], "#34406e");
    [[[-0.08, 0.5], [-0.15, 0.46]], [[-0.1, 0.44], [-0.19, 0.42]], [[-0.02, 0.84], [-0.1, 0.78]], [[-0.15, 0.13], [-0.24, 0.1]]].forEach((f) => line(c, f.map(px), 0.01 * k, "rgba(12,14,40,.35)"));   // folds
    // The bow arm, with an arm guard
    body([front, arm(0.13, -0.012), arm(0.25, -0.02)], [0.125, 0.112, 0.092], o.colour); body([arm(0.235, -0.02), arm(0.34, -0.012), arm(0.45, 0)], [0.076, 0.07, 0.052], skin); body([arm(0.29, -0.017), arm(0.4, -0.006)], [0.082, 0.066], "#2a2d3e"); line(c, [px(arm(0.32, 0.02)), px(arm(0.32, -0.05))], 0.01 * k, o.colour);
    // The bow. When the arrow goes, it jumps forward and then swings down in the hand.
    const swing = went ? -0.42 * (1 - Math.cos(clamp((off - 0.1) / 0.55, 0, 1) * Math.PI)) / 2 : 0, jump = went ? 0.035 * Math.exp(-off * 7) : 0, sc = Math.cos(swing), ss = Math.sin(swing);
    const bow = (x, y) => arm(0.48 + jump + x * sc - y * ss, x * ss + y * sc), flick = kick * 0.05, tip = (e) => bow(-0.15 - d * 0.15 + flick, e * (0.72 - d * 0.1)), held = mix(arm(REST, 0.004), arm(REST - A.PUSH, 0.07), d), point = [Math.cos(Math.atan2(arm(0.5, 0.004)[1] - held[1], arm(0.5, 0.004)[0] - held[0])), Math.sin(Math.atan2(arm(0.5, 0.004)[1] - held[1], arm(0.5, 0.004)[0] - held[0]))], on = (x, y) => [held[0] + point[0] * x - point[1] * y, held[1] + point[1] * x + point[0] * y];   // on: along the arrow, from its tail
    [1, -1].forEach((e) => {
      const q = curve(bow(0, e * 0.15), bow(0.07, e * 0.36), bow(0.01 - d * 0.1 + flick * 0.6, e * 0.57), tip(e), 12); q.push(bow(-0.115 - d * 0.14 + flick, e * (0.77 - d * 0.1))); body(q, q.map((_, i) => lerp(0.046, 0.016, i / 13)), "#b8692f");
      line(c, [px(bow(0.016, e * 0.2)), px(bow(-0.016, e * 0.19))], 0.014 * k, o.colour);
    });
    body([bow(0.005, 0.19), bow(0.035, 0.1), bow(0.012, 0.045), bow(-0.004, -0.03), bow(0.03, -0.1), bow(0.005, -0.19)], [0.042, 0.055, 0.04, 0.042, 0.055, 0.042], "#3b3f55");   // the middle part
    const hum = went ? Math.sin(off * 120) * 0.045 * Math.exp(-off * 7) : 0, string = (bulge) => { const a = px(tip(1)), z = px(tip(-1)), m = o.armed ? px(held) : px(bow(-0.15 + bulge, 0)); if (o.armed) line(c, [a, m, z], Math.max(1, 0.007 * k), "#fdfbf0"); else { c.beginPath(); c.moveTo(a[0], a[1]); c.quadraticCurveTo(m[0], m[1], z[0], z[1]); c.lineWidth = Math.max(1, 0.006 * k); c.strokeStyle = "#fdfbf0"; c.stroke(); } };
    if (went && off < 0.5) { c.save(); c.globalAlpha *= 0.35; string(-hum * 2); string(hum); c.restore(); } string(hum * 2);   // blurred while it hums
    if (o.armed) {
      const p = on(ARROW * 0.95, 0), a = px(held), z = px(p); line(c, [a, z], Math.max(2, 0.019 * k), "#1d1410"); line(c, [a, z], Math.max(1.2, 0.012 * k), "#3a3f4d"); line(c, [[a[0], a[1] - 0.003 * k], [z[0], z[1] - 0.003 * k]], Math.max(0.6, 0.004 * k), "#c9d3e6");
      const u = (t, h) => px(on(t * ARROW, h)); fill(c, [u(0.03, 0), u(0.05, 0.034), u(0.15, 0.026), u(0.2, 0)], tone(o.colour, 0.15)); fill(c, [u(0.03, 0), u(0.05, -0.03), u(0.15, -0.022), u(0.2, 0)], tone(o.colour, -0.25)); fill(c, [px(on(ARROW, 0)), px(on(ARROW * 0.93, 0.013)), px(on(ARROW * 0.93, -0.013))], "#eef3f8");
    }
    const fist = arm(0.475 + jump, -0.005); body([arm(0.44 + jump * 0.7, 0), fist], [0.055, 0.082], skin); [0.02, -0.002, -0.024].forEach((y) => line(c, [px(arm(0.5 + jump, y)), px(arm(0.465 + jump, y - 0.004))], 0.006 * k, "rgba(60,24,14,.45)"));   // fingers
    // The ponytail, then the body
    if (look[2]) { const w = Math.sin(o.t * 2.1) * 0.012 + kick * 0.03; body([[-0.07, 1.66 + b], [-0.135, 1.62 + b], [-0.165 + w * 0.5, 1.53 + b], [-0.16 + w, 1.42 + b]], [0.05, 0.062, 0.056, 0.016], hair); }
    body([[0, 1.45 + b], [0.02, 1.57 + b]], [0.095, 0.082], tone1(skin));
    const q = (x, y) => px([x, y]), shirt = () => { c.beginPath(); const m = (f, ...p) => c[f](...p.flat()); m("moveTo", q(-0.2, 1.42 + b)); m("quadraticCurveTo", q(-0.15, 1.495 + b), q(-0.045, 1.505 + b)); m("quadraticCurveTo", q(0.02, 1.48 + b), q(0.075, 1.495 + b)); m("quadraticCurveTo", q(0.17, 1.475 + b), q(0.18, 1.39 + b)); m("bezierCurveTo", q(0.185, 1.26), q(0.14, 1.1), q(0.15, 0.87)); m("quadraticCurveTo", q(0, 0.835), q(-0.16, 0.86)); m("bezierCurveTo", q(-0.14, 1.08), q(-0.2, 1.22), q(-0.2, 1.42 + b)); c.closePath(); };
    shirt(); c.fillStyle = across(c, stand - 0.2 * k, stand + 0.19 * k, [[0, tone(o.colour, 0.22)], [0.35, o.colour], [0.75, tone(o.colour, -0.18)], [1, tone(o.colour, -0.42)]]); c.fill();
    c.save(); shirt(); c.clip(); c.fillStyle = down(c, q(0, 1.5)[1], q(0, 0.85)[1], [[0, "rgba(255,255,255,.14)"], [0.5, "rgba(255,255,255,0)"], [1, "rgba(16,12,50,.28)"]]); c.fillRect(stand - 0.3 * k, q(0, 1.6)[1], 0.6 * k, 0.8 * k);
    fill(c, [q(0.055, 1.52), q(0.1, 1.52), q(0.095, 0.8), q(0.06, 0.8)], "rgba(255,255,255,.8)");   // the stripe
    [[[-0.13, 1.28], [-0.03, 1.2], [0.04, 1.22]], [[-0.15, 1.02], [-0.05, 0.97], [0.1, 1.0]], [[-0.12, 0.93], [0.02, 0.9], [0.12, 0.93]], [[0.16, 1.3], [0.11, 1.22]]].forEach((f) => line(c, f.map(px), 0.012 * k, "rgba(20,12,56,.2)")); c.restore();
    body([[-0.045, 1.495 + b], [0.02, 1.475 + b], [0.07, 1.49 + b]], [0.026, 0.03, 0.026], "#ffffff", 3); body([[-0.145, 0.875], [0, 0.862], [0.142, 0.88]], [0.04, 0.042, 0.04], "#4a2f1d", 4); dot(c, ...q(0.11, 0.873), 0.018 * k, "#e7c45a");
    // The quiver on the back
    line(c, [q(0.15, 1.34 + b), q(0.04, 1.2), q(-0.06, 1.02)], 0.026 * k, "#3d2615"); [-0.035, 0, 0.035, 0.015].forEach((x, i) => { const a = q(-0.155 + x, 1.38), z = q(-0.235 + x * 1.3, 1.63 - i * 0.012); line(c, [a, z], 0.01 * k, "#2b2f3d"); const n = mix(a, z, 0.72), h = 0.017 * k; fill(c, [z, [n[0] - h, n[1] - h * 0.6], [n[0] - h * 0.3, n[1] + h], [n[0] + h, n[1] + h * 0.6], [z[0] + h * 0.8, z[1] + h * 0.3]], tone(o.colour, i % 2 ? 0.2 : -0.12)); });
    body([[-0.045, 0.98], [-0.155, 1.36]], [0.09, 0.118], "#7d4c27"); [0.12, 0.86].forEach((t) => { const m = mix([-0.045, 0.98], [-0.155, 1.36], t); line(c, [q(m[0] - 0.052, m[1] - 0.014), q(m[0] + 0.052, m[1] + 0.016)], 0.014 * k, "#e2b56a"); });
    // The head, looking at the target
    const hd = px([0.03, 1.64 + b]), r = 0.104 * k, h = (x, y) => [hd[0] + x * r, hd[1] + y * r], shape = (pts) => { c.beginPath(); c.moveTo(...pts[0]); for (let i = 1; i < pts.length; i += 3) c.bezierCurveTo(...pts[i], ...pts[i + 1], ...pts[i + 2]); c.closePath(); };
    shape([h(0.5, -0.95), h(0.85, -0.7), h(0.88, -0.4), h(0.86, -0.22), h(0.95, -0.05), h(1.22, 0.14), h(1.14, 0.24), h(1.08, 0.3), h(0.95, 0.27), h(0.96, 0.36), h(1.06, 0.42), h(1.02, 0.52), h(0.95, 0.55), h(1.02, 0.62), h(0.98, 0.72), h(0.92, 0.74), h(0.98, 0.95), h(0.75, 1.1), h(0.52, 1.06), h(0.2, 1.02), h(-0.1, 0.85), h(-0.3, 0.62), h(-1, 0.5), h(-1.1, -0.9), h(0.5, -0.95)]);
    c.fillStyle = across(c, hd[0] - r, hd[0] + r * 1.15, [[0, tone(skin, -0.2)], [0.45, tone(skin, 0.1)], [0.8, skin], [1, tone(skin, -0.14)]]); c.fill(); c.save(); c.clip(); dot(c, ...h(0.45, 1.25), r * 0.75, "rgba(70,20,30,.2)", r * 0.42); dot(c, ...h(0.5, 0.35), r * 0.24, "rgba(230,90,80,.2)"); c.restore();
    shape([h(0.72, -0.72), h(0.4, -1.3), h(-1.2, -1.35), h(-1.12, -0.1), h(-1.1, 0.35), h(-0.85, 0.72), h(-0.52, 0.78), h(-0.5, 0.5), h(-0.34, 0.42), h(-0.3, 0.1), h(-0.05, 0.05), h(0.14, 0.2), h(0.14, -0.25), h(0.2, -0.5), h(0.5, -0.55), h(0.72, -0.72)]); c.fillStyle = glow(c, ...h(-0.5, -0.7), r * 1.7, [[0, tone(hair, 0.3)], [0.45, hair], [1, tone(hair, -0.4)]]); c.fill();
    [0, 1, 2].forEach((i) => { c.beginPath(); c.moveTo(...h(-0.95 + i * 0.2, -0.2)); c.quadraticCurveTo(...h(-0.95 + i * 0.22, 0.3), ...h(-0.66 + i * 0.12, 0.6)); c.lineWidth = Math.max(0.5, r * 0.05); c.strokeStyle = "rgba(255,240,220,.16)"; c.stroke(); });
    dot(c, ...h(-0.1, 0.16), r * 0.17, tone(skin, -0.16), r * 0.26); dot(c, ...h(-0.08, 0.14), r * 0.1, tone(skin, 0.1), r * 0.17);   // the ear
    dot(c, ...h(0.68, -0.04), r * 0.14, "#fff", r * 0.1); dot(c, ...h(0.74, -0.04), r * 0.08, "#2a1a14", r * 0.1); line(c, [h(0.5, -0.1), h(0.66, -0.16), h(0.84, -0.1)], Math.max(0.6, r * 0.06), "#22140f"); line(c, [h(0.5, -0.27), h(0.68, -0.34), h(0.86, -0.27)], Math.max(0.7, r * 0.09), tone(hair, -0.2)); line(c, [h(0.78, 0.55), h(0.96, 0.53)], Math.max(0.5, r * 0.05), "rgba(120,40,40,.7)");
    shape([h(0.86, -0.46), h(0.8, -1.1), h(0.3, -1.45), h(-0.2, -1.42), h(-0.9, -1.38), h(-1.25, -0.9), h(-1.16, -0.3), h(-0.6, -0.52), h(0.2, -0.56), h(0.86, -0.46)]); c.fillStyle = glow(c, ...h(-0.45, -1.1), r * 1.9, [[0, tone(o.colour, 0.3)], [0.5, o.colour], [1, tone(o.colour, -0.4)]]); c.fill();   // the cap
    shape([h(0.5, -0.62), h(0.9, -0.66), h(1.3, -0.52), h(1.5, -0.36), h(1.3, -0.34), h(0.9, -0.42), h(0.5, -0.5), h(0.48, -0.54), h(0.48, -0.58), h(0.5, -0.62)]); c.fillStyle = tone(o.colour, -0.38); c.fill(); dot(c, ...h(-0.2, -1.42), r * 0.07, tone(o.colour, -0.3)); c.beginPath(); c.moveTo(...h(0.1, -0.55)); c.quadraticCurveTo(...h(0.12, -1.1), ...h(-0.18, -1.4)); c.lineWidth = Math.max(0.5, r * 0.04); c.strokeStyle = "rgba(20,12,56,.3)"; c.stroke();
    // The drawing arm is nearest to us. It pulls the string to the chin, and flies back when the arrow goes.
    const R = o.reach, bent = (v) => mix([0.07, 1.3], [-0.42, 1.54], Math.min(v, 1.02)), from = mix(arm(REST, 0.004), arm(REST - A.PUSH, 0.07), R), hand = open ? mix(from, [-0.22, 1.53], free * Math.min(1, R)) : o.raise < 1 ? mix([0.03, 1.0], held, o.raise) : held, elbow = open ? mix(bent(R), [-0.47, 1.44], free * Math.min(1, R)) : mix([-0.13, 1.15], bent(d), o.raise), sleeve = mix(back, elbow, 0.8);
    body([elbow, mix(elbow, hand, 0.5), hand], [0.084, 0.076, 0.052], skin); body([back, mix(back, elbow, 0.5), sleeve], [0.14, 0.122, 0.108], o.colour); line(c, [px(mix(back, elbow, 0.79)), px(mix(back, elbow, 0.8))], 0.1 * k, "rgba(255,255,255,.28)"); body([mix(elbow, hand, 0.9), hand], [0.05, 0.078], skin); const t = mix(elbow, hand, 1.06), v = open && free > 0.3 ? 0.035 : 0.012; [-1, 0, 1].forEach((i) => line(c, [px(hand), px([t[0] + 0.02, t[1] + i * v])], 0.018 * k, tone(skin, i * 0.12)));
  }
  const tone1 = (skin) => { const n = parseInt(skin.slice(1), 16); return "#" + [n >> 16, n >> 8 & 255, n & 255].map((v) => Math.round(v * 0.84).toString(16).padStart(2, "0")).join(""); };   // the neck is in the shade of the head

  /* ---------- 9. Crosshair, scope, power meter and time bar ---------- */
  const cross = (aim, locked, size) => {
    const x = CX + aim.x * unit, y = top - aim.y * unit, r = size, draw = (wide, colour) => { c.lineWidth = wide; c.strokeStyle = colour; c.lineCap = "butt"; c.beginPath(); c.arc(x, y, r, 0, TAU); [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach((d) => { c.moveTo(x + d[0] * r * 0.62, y + d[1] * r * 0.62); c.lineTo(x + d[0] * r * 1.5, y + d[1] * r * 1.5); }); c.stroke(); }, q = size / 14;
    draw(4 * q, "rgba(15,8,45,.85)"); draw(2 * q, locked ? "#6dffc4" : "#fff"); dot(c, x, y, 2.6 * q, "#14102e"); dot(c, x, y, 1.5 * q, locked ? "#6dffc4" : "#ff4d4d");
  };
  // The crosshair on the range, and the same view made bigger in a round scope, because the target is far away.
  const scope = () => { const r = Math.min(W * 0.19, H * 0.17, 120); return { r: r, x: W < 600 ? W * 0.6 : W * 0.69 }; };   // how big the round scope is, and where
  A.beside = () => (W < 900 ? 0 : scope().x - scope().r - 16);   // on a wide screen, where the wind card ends: just left of the scope
  A.cross = (aim, locked) => {
    cross(aim, locked, 10); const { r, x } = scope(), y = r + 18, q = r / (unit * 0.86);
    if (!lens) {   // what the scope shows never changes, so it is drawn once
      const real = c; lens = document.createElement("canvas"); lens.width = lens.height = Math.ceil(r * 2 * D); c = lens.getContext("2d"); c.setTransform(D * q, 0, 0, D * q, D * (r - CX * q), D * (r - top * q)); A.background(); A.crowd(0, "idle", 0); scale = 2; A.target(-1); scale = 1; c = real;   // scale 2: the sharp copy of the target
    }
    c.save(); c.beginPath(); c.arc(x, y, r, 0, TAU); c.clip(); c.drawImage(lens, x - r, y - r, r * 2, r * 2); c.translate(x, y); c.scale(q, q); c.translate(-CX, -top); cross(aim, locked, 13 / q); c.restore();
    c.save(); c.beginPath(); c.arc(x, y, r, 0, TAU); c.clip(); const f = c.createRadialGradient(x, y, r * 0.72, x, y, r); f.addColorStop(0, "rgba(8,6,30,0)"); f.addColorStop(1, "rgba(8,6,30,.55)"); c.fillStyle = f; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
    [[8, "#14102e"], [4, locked ? "#6dffc4" : "#e8ecf6"]].forEach((w) => { c.beginPath(); c.arc(x, y, r, 0, TAU); c.lineWidth = w[0]; c.strokeStyle = w[1]; c.stroke(); });
  };
  // power: 0 to 100. on: the needle is moving. The green part is the ideal power. The tube fills up to the power, as the bow is pulled back.
  A.meter = (power, on, ideal, good) => {
    const w = clamp(W * 0.07, 26, 40), h = H * 0.56, x = W - w - 12, y = H * 0.2, at = (p) => y + h * (1 - p / 100), size = clamp(W * 0.03, 11, 15), best = on && Math.abs(power - ideal) <= good;
    const colour = best ? "#12c97b" : power > ideal ? "#ff5a5a" : "#5aa8ff", word = (text, xx, yy, fs, ink) => { c.font = "700 " + fs + FONT; c.lineWidth = 4; c.strokeStyle = "rgba(20,12,60,.9)"; c.lineJoin = "round"; c.strokeText(text, xx, yy); c.fillStyle = ink || "#fff"; c.fillText(text, xx, yy); };
    c.globalAlpha = on ? 1 : 0.55; box(c, x - 5, y - 5, w + 10, h + 10, 10); c.fillStyle = "rgba(20,12,60,.9)"; c.fill(); c.strokeStyle = best ? "#6dffc4" : "rgba(255,255,255,.7)"; c.lineWidth = best ? 4 : 1.5; c.stroke();
    c.save(); box(c, x, y, w, h, 6); c.clip();
    const scale = down(c, y, y + h, [[0, "#ff5a5a"], [0.3, "#ffb84a"], [0.4, "#ffe27a"], [0.5, "#ffb84a"], [1, "#5aa8ff"]]); c.fillStyle = scale; c.fillRect(x, y, w, h);
    c.fillStyle = "rgba(14,8,44,.62)"; c.fillRect(x, y, w, at(on ? power : 0) - y);   // dim above the power
    c.fillStyle = best ? "#3dffa8" : "#12c97b"; c.fillRect(x, at(ideal + good), w, at(ideal - good) - at(ideal + good)); c.fillStyle = "#04351f"; c.fillRect(x, at(ideal) - 1, w, 2);
    c.fillStyle = "rgba(255,255,255,.45)"; for (let p = 10; p < 100; p += 10) c.fillRect(x, at(p), w * (p % 50 ? 0.22 : 0.4), 1.5);
    c.fillStyle = across(c, x, x + w, [[0, "rgba(255,255,255,.35)"], [0.45, "rgba(255,255,255,0)"], [1, "rgba(10,6,40,.3)"]]); c.fillRect(x, y, w, h); c.restore();
    c.textAlign = "right"; c.textBaseline = "middle";
    if (on) { word("High", x - 22, y + size * 0.6, size); word("Low", x - 22, y + h - size * 0.6, size); const n = at(power); fill(c, [[x - 5, n], [x - 20, n - 10], [x - 20, n + 10]], colour); c.fillStyle = "#fff"; c.fillRect(x - 5, n - 2.5, w + 10, 5); c.strokeStyle = "#14102e"; c.lineWidth = 1; c.strokeRect(x - 5, n - 2.5, w + 10, 5); }
    word("Power", W - 10, y - 16, size); if (on) { c.textAlign = "center"; word(Math.round(power) + "%", x + w / 2 - 2, y + h + size + 8, size * 1.35, best ? "#6dffc4" : "#fff"); }
    c.globalAlpha = 1;
  };
  A.time = (left) => { c.fillStyle = "rgba(20,12,60,.7)"; c.fillRect(0, 0, W, 7); c.fillStyle = left < 0.25 ? "#ff6b6b" : "#6dffc4"; c.fillRect(0, 0, W * clamp(left, 0, 1), 7); };
  return A;
};
