/* Cute original playing pieces for the Snakes and Ladders revision game.
   Plain SVG strings: no ids, gradients, styles or text, so many copies can share a page. */
(function (g) {
  "use strict";

  var INK = "#1b1464";

  /* ---- small shape helpers ---- */
  function attrs(fill, sw) {
    return ' fill="' + fill + '"' + (sw === 0 ? ' stroke="none"' : "");
  }
  function P(d, fill, sw) { return '<path d="' + d + '"' + attrs(fill, sw) + "/>"; }
  function C(x, y, r, fill, sw) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '"' + attrs(fill, sw) + "/>"; }
  function E(x, y, rx, ry, fill, sw) {
    return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '"' + attrs(fill, sw) + "/>";
  }
  function R(x, y, w, h, r, fill, sw) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + r + '"' + attrs(fill, sw) + "/>";
  }
  function L(d, width, colour) {
    return '<path d="' + d + '" fill="none" stroke="' + (colour || INK) + '" stroke-width="' + width + '"/>';
  }
  /* Draw a left-hand shape and its mirror image on the right. */
  function both(s) { return s + '<g transform="matrix(-1 0 0 1 64 0)">' + s + "</g>"; }

  /* ---- shared face ---- */
  function eye(x, y, r) {
    r = r || 4;
    return E(x, y, r, r * 1.15, INK, 0) + C(x + r * 0.35, y - r * 0.45, r * 0.4, "#fff", 0);
  }
  function eyes(y, dx, r) { dx = dx || 9; return eye(32 - dx, y, r) + eye(32 + dx, y, r); }
  function cheeks(y, dx) {
    dx = dx || 15;
    return E(32 - dx, y, 3.2, 2, "#ff8fa3", 0) + E(32 + dx, y, 3.2, 2, "#ff8fa3", 0);
  }
  function smile(y) { return L("M28.5 " + y + "q3.5 3.6 7 0", 2); }
  function face(y) { return eyes(y) + cheeks(y + 6) + smile(y + 6); }

  function base(colour) { return E(32, 66, 20, 5, colour); }

  /* Short body with two stubby arms. */
  function body(fill, arm, belly) {
    return both(P("M22 47C15 48 12 54 13.500 57C15.500 60 20 57 23 54Z", arm || fill)) +
      P("M20 65C19 52 23 44 32 44S45 52 44 65Q32 69 20 65Z", fill) +
      (belly ? E(32, 57, 7, 8, belly, 0) : "");
  }

  /* ---- astronauts ---- */
  function astroOrange(c) {
    return body(c, c) + R(26, 52, 12, 8, 2, "#fff") + C(29.500, 56, 1.500, "#2fbf71", 0) + C(34.500, 56, 1.500, "#e53935", 0) +
      L("M46 14L52 5", 2.500) + C(53, 4.500, 3, c) +
      C(32, 28, 24, "#fff") +
      P("M52 15C59 28 55 44 40 50C52 40 56 28 52 15Z", "#cfd6e6", 0) +
      E(32, 29, 18.500, 16.500, "#ffe0c2") +
      P("M14.500 25C17 9 47 9 49.500 25C42 17 36 23 30 19C25 24 19 22 14.500 25Z", "#7a4a2b") +
      face(29) + both(R(5, 22, 6, 13, 3, c));
  }
  function astroPurple(c) {
    return body("#eef0f7", c) + P("M25 50h14l-7 9Z", c) +
      R(17, 2, 9, 9, 3, c) + R(38, 2, 9, 9, 3, c) +
      R(7, 6, 50, 44, 15, c) +
      P("M50 10Q58 18 55 38Q52 48 42 49Q52 42 52 28Z", "#4b238f", 0) +
      R(12, 14, 40, 30, 11, "#bdefff") +
      L("M17 24q1-5 6-6", 3, "#fff") +
      eyes(28) + cheeks(34, 14) + smile(34);
  }

  /* ---- robots ---- */
  function robotBox(c) { /* square head, one antenna, boxy body */
    return both(R(12, 47, 9, 12, 3, "#9aa7bd")) + R(19, 44, 26, 21, 3, c) + R(25, 50, 14, 8, 2, "#fff") +
      L("M28 54h8", 2) +
      L("M32 12V5", 3) + C(32, 5, 3.800, "#ffd23f") +
      both(R(2, 21, 8, 14, 3, "#9aa7bd")) +
      R(8, 11, 48, 36, 5, c) + P("M49 13h5v32h-9q4-2 4-6Z", "#00707a", 0) +
      R(13, 17, 38, 25, 4, "#e4fbfc") +
      eyes(27) + cheeks(33, 14) + smile(33);
  }
  function robotDome(c) { /* dome head, twin antennae, bell body */
    return both(C(15, 55, 5, "#dfe4ee")) + P("M25 44h14l8 21q-15 4-30 0Z", c) + C(32, 55, 4, "#7ee0ff") +
      both(L("M18 15L10 6", 2.500) + C(9, 5.500, 3.800, "#7ee0ff")) +
      P("M6 43C6 -2 58 -2 58 43Q58 48 52 48H12Q6 48 6 43Z", c) +
      P("M45 14C55 21 57 32 56 46H48C52 36 51 23 45 14Z", "#8e0f43", 0) +
      E(32, 31, 20, 13, "#fff0f5") +
      eyes(29) + cheeks(35, 14) + smile(35) +
      L("M14 43h36", 2);
  }
  function robotRound(c) { /* wide oval head, halo ring, ball body on a wheel */
    return C(32, 55, 11, c) + both(C(17, 52, 4.500, "#5d6b8a")) + L("M26 56q6 4 12 0", 2) +
      E(32, 8, 14, 5, "none") + L("M32 13v5", 3) +
      E(32, 8, 14, 5, "none") +
      E(32, 31, 29, 18, c) +
      P("M52 20C62 30 56 46 38 49C52 44 57 32 52 20Z", "#86a80f", 0) +
      E(32, 31, 22, 12.500, INK) +
      E(23, 29, 4, 4.600, "#8ffcff", 0) + E(41, 29, 4, 4.600, "#8ffcff", 0) +
      C(24.500, 27, 1.500, "#fff", 0) + C(42.500, 27, 1.500, "#fff", 0) +
      L("M28.500 35q3.500 3.600 7 0", 2, "#8ffcff") + cheeks(36, 16);
  }

  /* ---- animals ---- */
  function panda(c) {
    return body("#fff", "#2b2b3d") + P("M20 65q-1-8 2-12q10 6 20 0q3 4 2 12q-12 4-24 0Z", c) +
      both(C(13, 12, 10, "#2b2b3d")) +
      E(32, 30, 26, 22, "#fff") +
      both('<g transform="rotate(35 21 30)">' + E(21, 30, 7, 9.500, "#2b2b3d", 0) + "</g>") +
      both(C(22, 29, 4.600, "#fff", 0)) + eyes(29.500, 10, 3.400) +
      E(32, 37, 3, 2, INK, 0) + cheeks(40, 17) + smile(41);
  }
  function fox(c) {
    return P("M42 62C60 66 66 48 56 40C56 50 50 54 42 53Z", c) + P("M56 40C62 44 63 50 61 54L56 50L55 53Q58 47 56 40Z", "#fff") +
      body(c, c, "#fff") +
      both(P("M8 30L7 2L29 13Z", c) + P("M11 9L12 21L21 14Z", "#4a2415", 0)) +
      P("M32 10C47 10 55 20 56 29L63 36L53 40C48 49 40 52 32 52S16 49 11 40L1 36L8 29C9 20 17 10 32 10Z", c) +
      P("M11 40L4 36.500L14 34C22 35 27 30 32 25C37 30 42 35 50 34L60 36.500L53 40C48 49 40 51 32 51S16 49 11 40Z", "#fff", 0) +
      eyes(30, 10) + cheeks(39, 17) + E(32, 37.500, 3.200, 2.400, INK, 0) + smile(42);
  }
  function otter(c) {
    return P("M41 60Q56 66 62 56Q52 58 45 51Z", c) + body(c, c, "#eccfa6") +
      both(C(11, 17, 6.500, c) + C(11, 17, 2.500, "#5a3418", 0)) +
      E(32, 30, 27, 21, c) +
      E(32, 39, 19, 11, "#eccfa6", 0) +
      eyes(27, 11, 3.800) + E(32, 34, 5, 3.500, INK, 0) + smile(41) + L("M32 37v4", 2) +
      both(L("M17 38L3 36M17 42L4 44", 1.600)) +
      P("M32 63L22 55Q23 50 27 52Q29 48 32 50Q35 48 37 52Q41 50 42 55Z", "#ffd9e6") + L("M32 62l-5-8M32 62v-10M32 62l5-8", 1.300) +
      both(C(24, 58, 3.500, c));
  }
  function owl(c) {
    return both(P("M20 46C8 48 8 60 14 63C18 59 21 55 22 50Z", "#1f4ea8")) +
      both(P("M10 22L5 2L26 12Z", c)) +
      P("M32 9C52 9 59 22 59 36C59 56 47 65 32 65S5 56 5 36C5 22 12 9 32 9Z", c) +
      E(32, 54, 13, 10, "#d6e6ff", 0) + L("M25 51l3 3 3-3M33 51l3 3 3-3M29 58l3 3 3-3", 1.600, c) +
      both(C(20.500, 29, 11.500, "#fff")) +
      eyes(29, 11, 5) +
      P("M27.500 37h9L32 45Z", "#ffb02e") + cheeks(43, 18) +
      both(L("M22 65v2", 4, "#ffb02e"));
  }
  function penguin(c) {
    return both(P("M14 38C2 46 2 56 6 57C11 57 15 52 18 48Z", c)) +
      P("M32 4C53 4 57 24 54 38C58 58 48 65 32 65S6 58 10 38C7 24 11 4 32 4Z", c) +
      P("M32 19C40 9 54 16 50 32C49 40 46 42 46 46C52 62 40 63 32 63S12 62 18 46C18 42 15 40 14 32C10 16 24 9 32 19Z", "#fff", 0) +
      eyes(27) + P("M25.500 33Q32 30 38.500 33L32 41Z", "#ff9f1c") + cheeks(36, 15) +
      L("M29 44q3 2.500 6 0", 2) +
      P("M20 47q12 5 24 0l1 5q-13 6-26 0Z", "#e53935") + P("M38 52l8 1-1 9-7-2Z", "#e53935") +
      both(E(23, 65, 6.500, 3, "#ff9f1c"));
  }
  function frog(c) {
    return both(P("M22 52C8 50 4 58 9 62L6 66H22Z", c)) +
      body(c, c, "#e9f7a8") +
      both(C(17, 14, 12, c)) +
      E(32, 33, 29, 18, c) +
      both(C(17, 15, 8, "#fff")) + eyes(15, 15, 4.600) +
      both(C(27.500, 29, 1.100, INK, 0)) +
      cheeks(37, 20) + P("M19 36Q32 41 45 36Q43 48 32 48T19 36Z", "#8c1f3d") + E(32, 45, 6, 2.500, "#ff8fa3", 0);
  }
  function tiger(c) {
    return P("M42 61C58 64 62 52 56 45C53 45 52 48 54 50C56 55 50 57 42 54Z", c) + body(c, c, "#fff3d6") +
      both(C(12, 13, 9, c) + C(12, 13, 4, "#ffb3bd", 0)) +
      E(32, 30, 27, 22, c) +
      P("M27 9l5 11 5-11q-5-2-10 0Z", INK, 0) +
      both(P("M6 24l11 4-12 2ZM6 36l11-1-8 7ZM17 12l6 8-10-4Z", INK, 0)) +
      E(32, 40, 13, 9, "#fff3d6", 0) +
      eyes(28, 10) + P("M28 35h8l-4 4Z", "#e0486a") + smile(42) + L("M32 39v4", 2) + cheeks(38, 18);
  }
  function octopus(c) {
    var arm = "M22 40C14 50 12 55 6 53C2 51 1 55 3 59C9 66 19 62 23 55Z";
    return both(P(arm, c) + P("M27 44C27 55 25 62 17 62C15 67 26 69 31 63C34 57 34 50 33 44Z", c)) +
      P("M32 4C50 4 58 18 58 30C58 44 46 50 32 50S6 44 6 30C6 18 14 4 32 4Z", c) +
      P("M47 9C58 20 60 40 41 48C54 38 55 22 47 9Z", "#c23e8d", 0) +
      C(17, 16, 3.500, "#ffc2e6", 0) + C(25, 10, 2.200, "#ffc2e6", 0) +
      eyes(29, 10, 4.600) + cheeks(36, 17) + smile(37) +
      both(C(8, 58, 1.600, "#ffc2e6", 0) + C(20, 63, 1.600, "#ffc2e6", 0));
  }
  function bunny(c) {
    return C(46, 57, 6, "#fff") + body(c, c, "#fff") +
      both('<g transform="rotate(-10 20 17)">' + E(20, 15, 7.500, 15, c) + E(20, 15, 3, 10, "#ff9db5", 0) + "</g>") +
      E(32, 37, 25, 18, c) +
      eyes(34, 10) + cheeks(41, 16) + P("M29 39h6l-3 3.500Z", "#e0486a", 0) + L("M32 42v2M27 43q2.500 3 5 1q2.500 2 5-1", 1.800) +
      L("M29.500 46v3.500h5V46M32 46v3.500", 1.200) +
      both(L("M15 40L5 38M15 43L6 45", 1.400));
  }

  /* ---- people ---- */
  function vampire(c) { /* tall-collared cape, widow's peak, two little fangs */
    return P("M20 42L5 34Q2 54 8 65Q14 60 20 65Q26 61 32 65Q38 61 44 65Q50 60 56 65Q62 54 59 34L44 42Z", c) +
      body("#2b2140", "#2b2140") + P("M26 47L32 58L38 47Z", "#fff") + P("M28 49l4 2.500 4-2.500v6l-4-2.500-4 2.500Z", "#e53935") +
      both(P("M9 27L3 17L15 22Z", "#d9d4f2")) +
      E(32, 29, 23, 21, "#e6e1fa") +
      P("M9 29C5 -1 59 -1 55 29C51 17 45 15 40 16L32 26L24 16C19 15 13 17 9 29Z", "#1f1830") +
      eyes(31) + cheeks(37) + smile(37) +
      P("M28.800 38.500l1.500 4.500 1.500-3.700ZM35.200 38.500l-1.500 4.500-1.500-3.700Z", "#fff", 0);
  }
  function chef(c) { /* puffy white hat, hair bun, apron */
    return C(54, 37, 7.500, "#8a4b27") + body("#fff", "#fff") +
      P("M24 53h16l3 12q-11 3-22 0Z", c) + L("M24 53l-2-6M40 53l2-6", 2) +
      P("M9 36C6 14 58 14 55 36C57 46 52 50 48 46H16C12 50 7 46 9 36Z", "#8a4b27") +
      E(32, 34, 19, 16.500, "#ffd9b8") +
      P("M13.500 31C17 17 47 17 50.500 31C42 22 34 28 28 23C24 29 18 27 13.500 31Z", "#8a4b27") +
      P("M19 21L17 14C8 12 10 1 20 4C23 -1 41 -1 44 4C54 1 56 12 47 14L45 21Z", "#fff") +
      L("M19 17.500h26M27 13V8M37 13V8", 1.600) +
      eyes(33) + L("M19.500 31.500L16 29.500M20 29L17.500 26.500M44.500 31.500L48 29.500M44 29L46.500 26.500", 1.500) + cheeks(39) + smile(39);
  }

  var CHARS = [
    ["astro-orange", "Astronaut Alan", "#f57c00", astroOrange],
    ["astro-purple", "Astronaut Ava", "#7b3fd1", astroPurple],
    ["robot-box", "Robot Rex", "#00a3ad", robotBox],
    ["robot-dome", "Robot Ruby", "#c2185b", robotDome],
    ["robot-round", "Robot Rio", "#b4d61f", robotRound],
    ["panda", "Panda Penny", "#d92626", panda],
    ["fox", "Freddie Fox", "#e8501e", fox],
    ["otter", "Oscar Otter", "#85572f", otter],
    ["owl", "Olly Owl", "#2f6fe0", owl],
    ["penguin", "Penguin Pete", "#1f3358", penguin],
    ["frog", "Freya Frog", "#3fae3a", frog],
    ["tiger", "Tiger Tess", "#ffc21a", tiger],
    ["octopus", "Octopus Opal", "#f573c0", octopus],
    ["bunny", "Bunny Bella", "#7fe0c3", bunny],
    ["vampire", "Vampire Vinny", "#a3122f", vampire],
    ["chef", "Chef Lyn", "#ff7a59", chef]
  ];

  g.SnakesCharacters = {
    LIST: CHARS.map(function (c) { return { id: c[0], name: c[1], colour: c[2] }; }),
    svg: function (index, className) {
      var c = CHARS[index];
      if (!c) return "";
      var cls = String(className || "").replace(/[^\w\- ]/g, "");
      return '<svg class="sl-char' + (cls ? " " + cls : "") + '" viewBox="0 0 64 72" aria-hidden="true" focusable="false">' +
        '<g stroke="' + INK + '" stroke-width="2.500" stroke-linejoin="round" stroke-linecap="round">' +
        base(c[2]) + c[3](c[2]) + "</g></svg>";
    }
  };
})(globalThis);
