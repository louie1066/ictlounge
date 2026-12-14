/* Colour Converter (Tools menu). Everything runs in the visitor's browser; no colour is sent anywhere.
   The box marked data-colourconverter starts hidden and this script shows it, so without JavaScript only the <noscript> note is seen.

   Parts of this file:
   1. Conversions: HEX, RGB, HSL, HSV, CMYK, binary, contrast (plain functions, no page needed)
   2. Self-checks: known values, run with node (not run on the page)
   3. Page state: one colour kept as hue, saturation, brightness and opacity; every box is kept in step with it
   4. Picker: colour square, hue bar and opacity bar, with mouse, touch and keyboard
   5. Value boxes: typing in one box updates the others and the picker; Copy buttons
   6. Eyedropper, recent colours (localStorage, wrapped in try/catch) and the contrast checker
   6b. Accessible shades: the chosen colour checked on a light and a dark background, with the nearest shade that passes AA
   7. Start-up */
(function () {
  "use strict";

  /* ---------- 1. Conversions ---------- */

  function clamp(n, lo, hi) { return Math.min(hi, Math.max(lo, n)); }
  function wrapHue(h) { return ((h % 360) + 360) % 360; }
  function hex2(n) {
    var s = Math.round(clamp(n, 0, 255)).toString(16).toUpperCase();
    return s.length < 2 ? "0" + s : s;
  }
  function pad8(s) { while (s.length < 8) { s = "0" + s; } return s; }

  // "#1A2B3C", "1a2b3c", "abc", "#1A2B3C80" -> { value: {r, g, b, a?} } or { error: message }
  function parseHex(text) {
    var s = String(text).trim();
    if (s.charAt(0) === "#") { s = s.slice(1); }
    if (!s) { return { error: "Type a HEX code, such as #1A2B3C." }; }
    if (!/^[0-9a-fA-F]+$/.test(s)) { return { error: "A HEX code uses only the numbers 0 to 9 and the letters A to F." }; }
    if (s.length !== 3 && s.length !== 6 && s.length !== 8) {
      return { error: "A HEX code has 3, 6 or 8 digits. You typed " + s.length + "." };
    }
    if (s.length === 3) { s = s.charAt(0) + s.charAt(0) + s.charAt(1) + s.charAt(1) + s.charAt(2) + s.charAt(2); }
    var out = { r: parseInt(s.slice(0, 2), 16), g: parseInt(s.slice(2, 4), 16), b: parseInt(s.slice(4, 6), 16) };
    if (s.length === 8) { out.a = parseInt(s.slice(6, 8), 16); }
    return { value: out };
  }

  // alpha is a byte (0-255) or null for a solid colour
  function toHex(r, g, b, alphaByte) {
    return "#" + hex2(r) + hex2(g) + hex2(b) + (alphaByte === null || alphaByte === undefined ? "" : hex2(alphaByte));
  }

  // "255, 255, 0", "255 255 0" or "255,255,0" -> { value: {r, g, b} } or { error: message }
  function parseRgbText(text) {
    var s = String(text).trim();
    var parts = s.split(/[\s,]+/).filter(function (p) { return p !== ""; });
    if (parts.length !== 3) {
      return { error: "RGB needs three numbers, separated by commas, such as 255, 255, 0. You typed " + parts.length + "." };
    }
    var nums = [];
    for (var i = 0; i < 3; i++) {
      if (!/^\d+$/.test(parts[i]) || parseInt(parts[i], 10) > 255) {
        return { error: "Each RGB number must be a whole number from 0 to 255." };
      }
      nums.push(parseInt(parts[i], 10));
    }
    return { value: { r: nums[0], g: nums[1], b: nums[2] } };
  }

  // RGBA text for the r, g, b (0-255) and opacity pct (0-100); the opacity is shown as a decimal, e.g. 0.9
  function rgbaText(r, g, b, pct) {
    return "rgba(" + r + ", " + g + ", " + b + ", " + Number((pct / 100).toFixed(2)) + ")";
  }

  // h 0-360, s and v 0-100 -> r, g, b as decimals 0-255 (the caller rounds them)
  function hsvToRgb(h, s, v) {
    s /= 100; v /= 100;
    var c = v * s, hp = wrapHue(h) / 60, x = c * (1 - Math.abs(hp % 2 - 1)), m = v - c;
    var sector = Math.floor(hp);
    var t = [[c, x, 0], [x, c, 0], [0, c, x], [0, x, c], [x, 0, c], [c, 0, x]][sector] || [0, 0, 0];
    return { r: (t[0] + m) * 255, g: (t[1] + m) * 255, b: (t[2] + m) * 255 };
  }

  // r, g, b 0-255 -> h 0-360, s and v 0-100
  function rgbToHsv(r, g, b) {
    r /= 255; g /= 255; b /= 255;
    var max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min;
    var h = 0;
    if (d !== 0) {
      if (max === r) { h = ((g - b) / d) % 6; } else if (max === g) { h = (b - r) / d + 2; } else { h = (r - g) / d + 4; }
      h = wrapHue(h * 60);
    }
    return { h: h, s: max === 0 ? 0 : (d / max) * 100, v: max * 100 };
  }

  // HSV (s, v in 0-100) -> HSL (s, l in 0-100)
  function hsvToHsl(h, s, v) {
    s /= 100; v /= 100;
    var l = v * (1 - s / 2);
    var sl = (l === 0 || l === 1) ? 0 : (v - l) / Math.min(l, 1 - l);
    return { h: h, s: sl * 100, l: l * 100 };
  }

  // HSL (s, l in 0-100) -> HSV (s, v in 0-100)
  function hslToHsv(h, s, l) {
    s /= 100; l /= 100;
    var v = l + s * Math.min(l, 1 - l);
    var sv = v === 0 ? 0 : 2 * (1 - l / v);
    return { h: h, s: sv * 100, v: v * 100 };
  }

  function rgbToHsl(r, g, b) { var hsv = rgbToHsv(r, g, b); return hsvToHsl(hsv.h, hsv.s, hsv.v); }
  function hslToRgb(h, s, l) { var hsv = hslToHsv(h, s, l); return hsvToRgb(hsv.h, hsv.s, hsv.v); }

  // r, g, b 0-255 -> c, m, y, k 0-100 (an approximation: screens use RGB, printers use CMYK)
  function rgbToCmyk(r, g, b) {
    var R = r / 255, G = g / 255, B = b / 255;
    var k = 1 - Math.max(R, G, B);
    if (k >= 1) { return { c: 0, m: 0, y: 0, k: 100 }; }
    return {
      c: (1 - R - k) / (1 - k) * 100,
      m: (1 - G - k) / (1 - k) * 100,
      y: (1 - B - k) / (1 - k) * 100,
      k: k * 100
    };
  }

  function cmykToRgb(c, m, y, k) {
    c /= 100; m /= 100; y /= 100; k /= 100;
    return { r: 255 * (1 - c) * (1 - k), g: 255 * (1 - m) * (1 - k), b: 255 * (1 - y) * (1 - k) };
  }

  // 8 binary digits for a value 0-255, e.g. 26 -> "00011010"
  function toBinary8(n) { return pad8(Math.round(clamp(n, 0, 255)).toString(2)); }

  // WCAG relative luminance of r, g, b (0-255)
  function luminance(r, g, b) {
    function lin(c) {
      c /= 255;
      return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    }
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b);
  }

  // WCAG contrast ratio between two colours given as {r, g, b}; 1 to 21
  function contrastRatio(c1, c2) {
    var l1 = luminance(c1.r, c1.g, c1.b), l2 = luminance(c2.r, c2.g, c2.b);
    var hi = Math.max(l1, l2), lo = Math.min(l1, l2);
    return (hi + 0.05) / (lo + 0.05);
  }

  var WHITE = { r: 255, g: 255, b: 255 };
  var BLACK = { r: 0, g: 0, b: 0 };
  var AA_NORMAL_TEXT = 4.5;
  var AA_LARGE_TEXT = 3; // large text, icons and buttons

  // The ratio as shown: 2 decimals. A ratio just under the pass mark (4.499) gets a third decimal,
  // so it is never shown as "4.50" next to "Fails".
  function ratioText(ratio, need) {
    var text = ratio.toFixed(2);
    if (ratio < need && Number(text) >= need) { text = (Math.floor(ratio * 1000) / 1000).toFixed(3); }
    return text + " to 1";
  }

  // The colour with this hue and HSL saturation at lightness l (0-100), as whole-number RGB
  function shadeColour(h, s, l) {
    var c = hslToRgb(h, s, l);
    return { r: Math.round(clamp(c.r, 0, 255)), g: Math.round(clamp(c.g, 0, 255)), b: Math.round(clamp(c.b, 0, 255)) };
  }

  // Looks through every lightness from 0 to 100 (steps of 0.1) for the shade of the same hue and saturation
  // whose lightness is nearest to l and whose contrast is at least `need` on EVERY background in bgs
  // (a list of {r, g, b}). Returns {r, g, b, l}, or null if no shade passes. The contrast is worked out
  // from the rounded RGB numbers, so the colour returned is exactly the colour that was checked.
  function findNearestShade(h, s, l, bgs, need) {
    var best = null, bestDist = Infinity;
    for (var i = 0; i <= 1000; i++) {
      var l2 = i / 10;
      var dist = Math.abs(l2 - l);
      if (dist >= bestDist) { continue; }
      var c = shadeColour(h, s, l2);
      var ok = true;
      for (var j = 0; j < bgs.length && ok; j++) { ok = contrastRatio(c, bgs[j]) >= need; }
      if (ok) { best = { r: c.r, g: c.g, b: c.b, l: l2 }; bestDist = dist; }
    }
    return best;
  }

  /* ---------- 2. Self-checks (run with node: node -e "console.log(require('./js/colour-converter.js').runChecks())") ---------- */

  function runChecks() {
    var fails = [];
    var rgbSpot = rgbToHsl(255, 0, 0);
    if (rgbSpot.h !== 0 || Math.round(rgbSpot.s) !== 100 || Math.round(rgbSpot.l) !== 50) { fails.push("hsl(0,100%,50%) for #FF0000"); }
    if (toHex(255, 0, 0, null) !== "#FF0000") { fails.push("#FF0000 hex out"); }
    var pickRgb = parseRgbText("255, 255, 0");
    if (pickRgb.error || pickRgb.value.r !== 255 || pickRgb.value.g !== 255 || pickRgb.value.b !== 0) { fails.push("RGB text 255, 255, 0"); }
    if (!parseRgbText("256, 0, 0").error) { fails.push("RGB 256 should be an error"); }
    if (!parseRgbText("255, 0").error) { fails.push("RGB with 2 numbers should be an error"); }
    if (parseRgbText("255 255 0").error) { fails.push("RGB with spaces should work"); }
    if (rgbaText(46, 134, 171, 90) !== "rgba(46, 134, 171, 0.9)") { fails.push("RGBA at 90 opacity"); }
    if (rgbaText(46, 134, 171, 100) !== "rgba(46, 134, 171, 1)") { fails.push("RGBA at 100 opacity"); }
    function near(label, got, want, tol) {
      if (Math.abs(got - want) > tol) { fails.push(label + ": got " + got + ", wanted " + want); }
    }
    var red = parseHex("#FF0000").value;
    if (red.r !== 255 || red.g !== 0 || red.b !== 0) { fails.push("#FF0000 parse"); }
    var hsl = rgbToHsl(255, 0, 0);
    near("red hue", hsl.h, 0, 0.01); near("red sat", hsl.s, 100, 0.01); near("red light", hsl.l, 50, 0.01);
    var hsv = rgbToHsv(255, 0, 0);
    near("red hsv value", hsv.v, 100, 0.01); near("red hsv sat", hsv.s, 100, 0.01);
    var g = hslToRgb(120, 100, 50);
    near("green r", g.r, 0, 0.01); near("green g", g.g, 255, 0.01); near("green b", g.b, 0, 0.01);
    var bl = hsvToRgb(240, 100, 100);
    near("blue b", bl.b, 255, 0.01);
    var cmyk = rgbToCmyk(255, 0, 0);
    near("red cmyk m", cmyk.m, 100, 0.01); near("red cmyk y", cmyk.y, 100, 0.01); near("red cmyk c", cmyk.c, 0, 0.01);
    var back = cmykToRgb(0, 100, 100, 0);
    near("cmyk back r", back.r, 255, 0.01); near("cmyk back g", back.g, 0, 0.01);
    near("white vs black", contrastRatio(WHITE, BLACK), 21, 0.005);
    var grey = contrastRatio({ r: 0x77, g: 0x77, b: 0x77 }, WHITE);
    near("#777777 vs white", grey, 4.48, 0.01);
    if (grey >= AA_NORMAL_TEXT) { fails.push("#777777 should fail AA on white"); }
    var navy = rgbToHsv(26, 43, 60);
    near("#1A2B3C hue", navy.h, 210, 0.01);
    if (parseHex("abc").value.r !== 0xAA) { fails.push("3-digit HEX expands"); }
    if (parseHex("#1A2B3C80").value.a !== 128) { fails.push("8-digit HEX alpha"); }
    if (!parseHex("GG").error) { fails.push("GG should be an error"); }
    if (!parseHex("12345").error) { fails.push("5 digits should be an error"); }
    if (toBinary8(26) !== "00011010") { fails.push("26 binary"); }
    if (toBinary8(255) !== "11111111") { fails.push("255 binary"); }
    var navyBin = [26, 43, 60].map(toBinary8).join(" ");
    if (navyBin !== "00011010 00101011 00111100") { fails.push("#1A2B3C binary: " + navyBin); }

    // Shade finder: #777777 fails on white, and #767676 is the lightest grey that passes (4.54 to 1).
    var DARK = { r: 18, g: 18, b: 18 }; // #121212
    var greyL = rgbToHsl(0x77, 0x77, 0x77).l;
    var onWhite = findNearestShade(0, 0, greyL, [WHITE], AA_NORMAL_TEXT);
    if (!onWhite || toHex(onWhite.r, onWhite.g, onWhite.b, null) !== "#767676") { fails.push("#777777 on white should move to #767676"); }
    // On #121212 the grey must pass, and a grey one step darker must fail (so it is the nearest).
    var onDark = findNearestShade(0, 0, greyL, [DARK], AA_NORMAL_TEXT);
    if (!onDark || contrastRatio(onDark, DARK) < AA_NORMAL_TEXT) { fails.push("grey on #121212 should pass 4.5"); }
    else if (contrastRatio({ r: onDark.r - 1, g: onDark.g - 1, b: onDark.b - 1 }, DARK) >= AA_NORMAL_TEXT) { fails.push("grey on #121212 is not the nearest"); }
    // No colour can reach 4.5 to 1 on white and on #121212 at once (it would need luminance of 0.2022 or more and 0.1833 or less).
    if (findNearestShade(200, 60, 50, [WHITE, DARK], AA_NORMAL_TEXT) !== null) { fails.push("no shade should pass 4.5 on white and #121212"); }
    // At 3 to 1 one shade can pass on both, and the one returned does.
    var both3 = findNearestShade(200, 60, 47, [WHITE, DARK], AA_LARGE_TEXT);
    if (!both3 || contrastRatio(both3, WHITE) < AA_LARGE_TEXT || contrastRatio(both3, DARK) < AA_LARGE_TEXT) { fails.push("a shade should pass 3 to 1 on white and #121212"); }
    // A shade that already passes stays where it is.
    var kept = findNearestShade(0, 0, 20, [WHITE], AA_NORMAL_TEXT);
    if (!kept || kept.l !== 20) { fails.push("a passing shade should not move"); }
    // Nothing reaches 7 to 1 on mid grey, so there is no answer.
    if (findNearestShade(0, 0, 50, [{ r: 0x77, g: 0x77, b: 0x77 }], 7) !== null) { fails.push("7 to 1 on #777777 should have no answer"); }
    if (ratioText(4.5, AA_NORMAL_TEXT) !== "4.50 to 1") { fails.push("ratioText 4.5"); }
    if (ratioText(4.4996, AA_NORMAL_TEXT) !== "4.499 to 1") { fails.push("ratioText 4.4996 must not show as 4.50"); }
    if (ratioText(4.478, AA_NORMAL_TEXT) !== "4.48 to 1") { fails.push("ratioText 4.478"); }
    return fails.length ? fails : ["all checks passed"];
  }

  // Node test hook: the conversion functions only, no page code.
  if (typeof module !== "undefined" && module.exports) {
    module.exports = {
      parseHex: parseHex, parseRgbText: parseRgbText, rgbaText: rgbaText, toHex: toHex, hsvToRgb: hsvToRgb, rgbToHsv: rgbToHsv, hsvToHsl: hsvToHsl, hslToHsv: hslToHsv,
      rgbToHsl: rgbToHsl, hslToRgb: hslToRgb, rgbToCmyk: rgbToCmyk, cmykToRgb: cmykToRgb, toBinary8: toBinary8,
      luminance: luminance, contrastRatio: contrastRatio, ratioText: ratioText, shadeColour: shadeColour, findNearestShade: findNearestShade,
      runChecks: runChecks
    };
    return;
  }

  /* ---------- 3. Page state ---------- */

  var root = document.querySelector("[data-colourconverter]");
  if (!root) { return; }

  var START_HEX = "#2E86AB";
  var RECENT_KEY = "cc-recent-colours";
  var RECENT_MAX = 8;
  var SAVE_DELAY = 900; // ms of stillness before a colour counts as "picked" for Recent colours

  // h: 0-360, s, v, a: 0-100 (a is opacity). Every box and the picker read from this.
  var state = { h: 0, s: 100, v: 100, a: 100 };

  function rgbInts() {
    var c = hsvToRgb(state.h, state.s, state.v);
    return { r: Math.round(c.r), g: Math.round(c.g), b: Math.round(c.b) };
  }
  function alphaByte() { return Math.round(state.a / 100 * 255); }
  function isOpaque() { return Math.round(state.a) >= 100; }
  function currentHex() { var c = rgbInts(); return toHex(c.r, c.g, c.b, isOpaque() ? null : alphaByte()); }
  // The HEX box and code show 6 digits only; opacity is never part of them (it has its own box).
  function hexBox() { var c = rgbInts(); return toHex(c.r, c.g, c.b, null); }

  // Set from RGB: a grey keeps the hue it had, so the picker does not jump.
  function setFromRgb(r, g, b) {
    var hsv = rgbToHsv(clamp(Math.round(r), 0, 255), clamp(Math.round(g), 0, 255), clamp(Math.round(b), 0, 255));
    if (hsv.s !== 0) { state.h = hsv.h; }
    if (hsv.v !== 0) { state.s = hsv.s; }
    state.v = hsv.v;
  }

  function setFromHsv(h, s, v) { state.h = h; state.s = s; state.v = v; }

  /* ---------- 4. Picker elements ---------- */

  var squareEl = root.querySelector("[data-square]");
  var squareThumb = root.querySelector("[data-square-thumb]");
  var hueEl = root.querySelector("[data-hue]");
  var hueThumb = root.querySelector("[data-hue-thumb]");
  var alphaEl = root.querySelector("[data-alpha]");
  var alphaThumb = root.querySelector("[data-alpha-thumb]");
  var alphaFill = root.querySelector("[data-alpha-fill]");
  var swatch = root.querySelector("[data-swatch]");
  var recentList = root.querySelector("[data-recent]");
  var recentEmpty = root.querySelector("[data-recent-empty]");

  function updatePickers() {
    var c = rgbInts();
    var pure = hsvToRgb(state.h, 100, 100);
    var hr = Math.round(state.h), sr = Math.round(state.s), vr = Math.round(state.v), ar = Math.round(state.a);
    var fill = "rgb(" + c.r + ", " + c.g + ", " + c.b + ")";

    squareEl.style.backgroundColor = "rgb(" + Math.round(pure.r) + ", " + Math.round(pure.g) + ", " + Math.round(pure.b) + ")";
    squareThumb.style.left = state.s + "%";
    squareThumb.style.top = (100 - state.v) + "%";
    squareThumb.style.backgroundColor = fill;
    squareEl.setAttribute("aria-valuenow", String(sr));
    squareEl.setAttribute("aria-valuetext", "Saturation " + sr + "%, brightness " + vr + "%");

    hueThumb.style.left = (state.h / 360 * 100) + "%";
    hueEl.setAttribute("aria-valuenow", String(hr));
    hueEl.setAttribute("aria-valuetext", "Hue " + hr + " degrees");

    // The Accessible Colour Finder page has no opacity bar, so these are skipped there
    if (alphaEl) {
      alphaThumb.style.left = state.a + "%";
      alphaThumb.style.backgroundColor = fill;
      alphaFill.style.background = "linear-gradient(to right, rgba(" + c.r + ", " + c.g + ", " + c.b + ", 0), " + fill + ")";
      alphaEl.setAttribute("aria-valuenow", String(ar));
      alphaEl.setAttribute("aria-valuetext", "Opacity " + ar + "%");
    }

    swatch.style.backgroundColor = "rgba(" + c.r + ", " + c.g + ", " + c.b + ", " + (state.a / 100) + ")";
    swatch.setAttribute("aria-label", "Chosen colour " + hexBox() + ", opacity " + ar + "%");
  }

  /* ---------- 5. Value boxes ---------- */

  // Each box has data-field and sits in a group (hex, rgb, hsl, hsv, cmyk). data-code shows the copyable text.
  function fieldValues() {
    var c = rgbInts();
    var hsl = hsvToHsl(state.h, state.s, state.v);
    var cmyk = rgbToCmyk(c.r, c.g, c.b);
    var alphaDec = Number((state.a / 100).toFixed(2));
    var f = {
      "hex": hexBox(),
      "rgb-text": c.r + ", " + c.g + ", " + c.b,
      "alpha-pct": String(Math.round(state.a)),
      "hsl-h": String(Math.round(hsl.h)), "hsl-s": String(Math.round(hsl.s)), "hsl-l": String(Math.round(hsl.l)),
      "hsv-h": String(Math.round(state.h)), "hsv-s": String(Math.round(state.s)), "hsv-v": String(Math.round(state.v)),
      "cmyk-c": String(Math.round(cmyk.c)), "cmyk-m": String(Math.round(cmyk.m)),
      "cmyk-y": String(Math.round(cmyk.y)), "cmyk-k": String(Math.round(cmyk.k))
    };
    var codes = {
      hex: hexBox(),
      rgba: rgbaText(c.r, c.g, c.b, state.a),
      rgb: isOpaque() ? "rgb(" + c.r + ", " + c.g + ", " + c.b + ")" : "rgba(" + c.r + ", " + c.g + ", " + c.b + ", " + alphaDec + ")",
      hsl: isOpaque() ? "hsl(" + f["hsl-h"] + ", " + f["hsl-s"] + "%, " + f["hsl-l"] + "%)"
        : "hsla(" + f["hsl-h"] + ", " + f["hsl-s"] + "%, " + f["hsl-l"] + "%, " + alphaDec + ")",
      hsv: "hsv(" + f["hsv-h"] + ", " + f["hsv-s"] + "%, " + f["hsv-v"] + "%)",
      cmyk: "cmyk(" + f["cmyk-c"] + "%, " + f["cmyk-m"] + "%, " + f["cmyk-y"] + "%, " + f["cmyk-k"] + "%)"
    };
    return { fields: f, codes: codes, bin: { r: toBinary8(c.r), g: toBinary8(c.g), b: toBinary8(c.b) } };
  }

  // The current code text for each Copy button (set by updateValues)
  var lastCodes = {};

  function updateValues(skipEl) {
    var v = fieldValues();
    lastCodes = v.codes;
    root.querySelectorAll("[data-field]").forEach(function (el) {
      if (el !== skipEl) { el.value = v.fields[el.getAttribute("data-field")]; }
    });
    root.querySelectorAll("[data-code]").forEach(function (el) {
      el.textContent = v.codes[el.getAttribute("data-code")];
    });
    // The RGBA line shows only when the colour is see-through
    var rgbaLine = root.querySelector("[data-rgba-line]");
    if (rgbaLine) { rgbaLine.hidden = isOpaque(); }
    // Binary: one row per channel (bit cells with place values, as in the Number Base Converter) and the 24-bit string.
    var rows = { r: "Red", g: "Green", b: "Blue" };
    Object.keys(rows).forEach(function (ch) { drawBits(ch, v.bin[ch]); });
    var bin24 = [v.bin.r, v.bin.g, v.bin.b].join(" ");
    var line = root.querySelector("[data-bin24]");
    if (line) { line.textContent = bin24; }
    // Binary line per channel as text, for screen readers and copying
    root.querySelectorAll("[data-binline]").forEach(function (el) {
      el.textContent = v.bin[el.getAttribute("data-binline")];
    });
  }

  function drawBits(channel, bits) {
    var box = root.querySelector('[data-bitrow="' + channel + '"]');
    if (!box) { return; }
    box.innerHTML = "";
    var places = [128, 64, 32, 16, 8, 4, 2, 1];
    bits.split("").forEach(function (bit, i) {
      var cell = document.createElement("div");
      cell.className = "nt-bitcell" + (i === 4 ? " nt-nibble" : "");
      var label = document.createElement("span");
      label.className = "nt-bitlabel";
      label.textContent = String(places[i]);
      var digit = document.createElement("span");
      digit.className = "cc-bit" + (bit === "1" ? " is-on" : "");
      digit.textContent = bit;
      cell.appendChild(label);
      cell.appendChild(digit);
      box.appendChild(cell);
    });
  }

  // The message for a box: the one inside the same box as the input (the chosen-colour box or a code box),
  // or, for the HSL, HSV and CMYK groups, the one for the group.
  function showMsg(key, text, el) {
    var box = el && el.closest ? el.closest(".cc-pick-field, .cc-box, .cc-pct") : null;
    var m = (box && box.querySelector("[data-msg]")) || root.querySelector('[data-msg="' + key + '"]');
    if (m) { m.textContent = text || ""; }
  }
  function clearMsgs() {
    root.querySelectorAll("[data-msg]").forEach(function (m) { m.textContent = ""; });
  }

  // Read the boxes of one group and apply them. Returns an error message, or null when it worked.
  function readNumbers(names) {
    var out = [];
    for (var i = 0; i < names.length; i++) {
      var spec = names[i];
      var el = root.querySelector('[data-field="' + spec.field + '"]');
      var txt = el.value.trim();
      var n = /^-?\d+$/.test(txt) ? parseInt(txt, 10) : NaN;
      if (isNaN(n) || n < spec.min || n > spec.max) {
        return spec.label + " must be a whole number from " + spec.min + " to " + spec.max + ".";
      }
      out.push(n);
    }
    return out;
  }

  var GROUP_FIELDS = {
    hsl: [{ field: "hsl-h", label: "Hue", min: 0, max: 360 }, { field: "hsl-s", label: "Saturation", min: 0, max: 100 },
      { field: "hsl-l", label: "Lightness", min: 0, max: 100 }],
    hsv: [{ field: "hsv-h", label: "Hue", min: 0, max: 360 }, { field: "hsv-s", label: "Saturation", min: 0, max: 100 },
      { field: "hsv-v", label: "Brightness", min: 0, max: 100 }],
    cmyk: [{ field: "cmyk-c", label: "Cyan", min: 0, max: 100 }, { field: "cmyk-m", label: "Magenta", min: 0, max: 100 },
      { field: "cmyk-y", label: "Yellow", min: 0, max: 100 }, { field: "cmyk-k", label: "Black", min: 0, max: 100 }]
  };

  // Reads a group and applies it to the colour. Returns an error message or null.
  function applyGroup(group, el) {
    if (group === "hex") {
      var parsed = parseHex((el || root.querySelector('[data-field="hex"]')).value);
      if (parsed.error) { return parsed.error; }
      var p = parsed.value;
      setFromRgb(p.r, p.g, p.b);
      if (p.a !== undefined) { state.a = p.a / 255 * 100; }
      return null;
    }
    if (group === "rgb") {
      var text = parseRgbText((el || root.querySelector('[data-field="rgb-text"]')).value);
      if (text.error) { return text.error; }
      setFromRgb(text.value.r, text.value.g, text.value.b);
      return null;
    }
    if (group === "alpha") {
      var pct = readNumbers([{ field: "alpha-pct", label: "Opacity", min: 0, max: 100 }]);
      if (!Array.isArray(pct)) { return pct; }
      state.a = pct[0];
      return null;
    }
    var nums = readNumbers(GROUP_FIELDS[group]);
    if (!Array.isArray(nums)) { return nums; }
    if (group === "hsl") { var hsv = hslToHsv(nums[0], nums[1], nums[2]); setFromHsv(hsv.h, hsv.s, hsv.v); }
    if (group === "hsv") { setFromHsv(nums[0], nums[1], nums[2]); }
    if (group === "cmyk") { var rgb = cmykToRgb(nums[0], nums[1], nums[2], nums[3]); setFromRgb(rgb.r, rgb.g, rgb.b); }
    return null;
  }

  function onBoxInput(group, el) {
    var err = applyGroup(group, el);
    if (err) { showMsg(group, err, el); return; }
    clearMsgs();
    updateAll(el);
    // Typing 8 digits sets the opacity; the HEX box then shows only its 6 digits
    if (group === "hex" && el.value.replace("#", "").length === 8) { el.value = hexBox(); }
    scheduleSave();
  }

  function onBoxChange(group, el) {
    var err = applyGroup(group, el);
    if (err) { showMsg(group, err, el); return; }
    clearMsgs();
    updateAll(null); // tidy the typed text, e.g. "#abc" becomes "#AABBCC"
  }

  /* ---------- 6. Copy, eyedropper, recent colours, contrast ---------- */

  function selectText(el) {
    var range = document.createRange();
    range.selectNodeContents(el);
    var sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
  }

  function copyCode(key) {
    var codeEl = root.querySelector('[data-code="' + key + '"]') || root.querySelector('[data-code-input="' + key + '"]');
    var status = root.querySelector('[data-copied="' + key + '"]');
    var text = lastCodes[key] || "";
    function fallback() {
      if (codeEl.tagName === "INPUT") { codeEl.focus(); codeEl.select(); } else { selectText(codeEl); }
      status.textContent = "Press Ctrl+C to copy.";
    }
    commitSave();
    if (!navigator.clipboard || !navigator.clipboard.writeText) { fallback(); return; }
    try {
      navigator.clipboard.writeText(text).then(function () {
        status.textContent = "Copied.";
      }, fallback);
    } catch (e) {
      fallback();
    }
  }

  // Recent colours: the last 8 picked colours, newest first. Every localStorage call is inside try/catch.
  function readRecent() {
    try {
      var list = JSON.parse(window.localStorage.getItem(RECENT_KEY));
      if (!Array.isArray(list)) { return []; }
      return list.filter(function (s) { return typeof s === "string" && /^#[0-9A-F]{6}([0-9A-F]{2})?$/.test(s); })
        .slice(0, RECENT_MAX);
    } catch (e) {
      return [];
    }
  }

  function writeRecent(list) {
    try { window.localStorage.setItem(RECENT_KEY, JSON.stringify(list)); } catch (e) { /* storage blocked: the list is simply not kept */ }
  }

  function renderRecent(list) {
    if (!recentList) { return; }
    recentList.innerHTML = "";
    recentEmpty.hidden = list.length > 0;
    list.forEach(function (hex) {
      var li = document.createElement("li");
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "cc-recent-btn";
      btn.setAttribute("aria-label", "Use colour " + hex);
      var chip = document.createElement("span");
      chip.className = "cc-recent-chip cc-checker";
      var fill = document.createElement("span");
      fill.className = "cc-recent-fill";
      fill.style.backgroundColor = hex;
      chip.appendChild(fill);
      var label = document.createElement("span");
      label.className = "cc-recent-hex";
      label.textContent = hex;
      btn.appendChild(chip);
      btn.appendChild(label);
      btn.addEventListener("click", function () {
        var parsed = parseHex(hex);
        if (parsed.value) {
          setFromRgb(parsed.value.r, parsed.value.g, parsed.value.b);
          state.a = parsed.value.a !== undefined ? parsed.value.a / 255 * 100 : state.a;
          clearMsgs();
          updateAll(null);
        }
      });
      li.appendChild(btn);
      recentList.appendChild(li);
    });
  }

  function saveRecentNow() {
    var hex = currentHex();
    var list = readRecent().filter(function (x) { return x !== hex; });
    list.unshift(hex);
    list = list.slice(0, RECENT_MAX);
    writeRecent(list);
    renderRecent(list);
  }

  var saveTimer = null;
  function scheduleSave() {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(saveRecentNow, SAVE_DELAY);
  }
  function commitSave() {
    clearTimeout(saveTimer);
    saveRecentNow();
  }

  function updateContrast() {
    if (!root.querySelector("[data-contrast-note]")) { return; } // the Accessible Colour Finder page has no contrast checker
    var c = rgbInts();
    var pairs = [["white", WHITE], ["black", BLACK]];
    pairs.forEach(function (pair) {
      var ratio = contrastRatio(c, pair[1]);
      var pass = ratio >= AA_NORMAL_TEXT;
      root.querySelector('[data-contrast="' + pair[0] + '"]').textContent = ratioText(ratio, AA_NORMAL_TEXT);
      var res = root.querySelector('[data-contrast-result="' + pair[0] + '"]');
      res.textContent = pass ? "Passes AA" : "Fails AA";
      res.className = "cc-result " + (pass ? "cc-pass" : "cc-fail");
    });
    root.querySelector("[data-contrast-note]").hidden = isOpaque();
  }

  /* ---------- 6b. Accessible shades for light and dark mode ---------- */

  var SHADE_STEPS = [10, 20, 30, 40, 50, 60, 70, 80, 90]; // lightness of the boxes in "Shades of this colour"
  var shadeBgs = { light: { r: 255, g: 255, b: 255 }, dark: { r: 18, g: 18, b: 18 } }; // the last valid background HEX of each mode
  var shadeNow = {};      // what the Use and Copy buttons act on: light, dark and both (colours), css (text)
  var shadeBoxes = [];    // the nine shade boxes, built once so keyboard focus stays on a box when the values change
  var shadeLevelEl = root.querySelector("[data-shade-level]");
  var shadeVerdict = root.querySelector("[data-shade-verdict]");
  var shadeBothBox = root.querySelector("[data-shade-both]");

  // The element with data-<name>="<key>", such as sel("shade-ratio", "light")
  function sel(name, key) { return root.querySelector("[data-" + name + '="' + key + '"]'); }
  function rgbCss(c) { return "rgb(" + c.r + ", " + c.g + ", " + c.b + ")"; }
  function hexOf(c) { return toHex(c.r, c.g, c.b, null); }

  // A sample box: background colour bg, text colour fg; large text is drawn bigger
  function paintSample(el, bg, fg, large) {
    el.style.backgroundColor = rgbCss(bg);
    el.style.color = rgbCss(fg);
    el.classList.toggle("is-large", large);
  }

  function buildShadeBoxes() {
    var list = root.querySelector("[data-shade-list]");
    SHADE_STEPS.forEach(function () {
      var li = document.createElement("li");
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "cc-shade-btn";
      var box = { btn: btn, rgb: null };
      box.chip = document.createElement("span"); box.chip.className = "cc-shade-chip";
      box.hex = document.createElement("span"); box.hex.className = "cc-shade-hex";
      var flags = document.createElement("span"); flags.className = "cc-shade-flags";
      box.light = document.createElement("span");
      box.dark = document.createElement("span");
      flags.appendChild(box.light); flags.appendChild(box.dark);
      btn.appendChild(box.chip); btn.appendChild(box.hex); btn.appendChild(flags);
      btn.addEventListener("click", function () { useShade(box.rgb); });
      li.appendChild(btn);
      list.appendChild(li);
      shadeBoxes.push(box);
    });
  }

  // Makes c the chosen colour. The colour we leave is kept in Recent colours first.
  function useShade(c) {
    if (!c) { return; }
    commitSave();
    setFromRgb(c.r, c.g, c.b);
    clearMsgs();
    updateAll(null);
    commitSave();
    shadeVerdict.focus(); // the button that was pressed may be hidden now
  }

  function flagText(label, ok) {
    return label + " " + (ok ? "✓" : "✗");
  }

  function updateShades() {
    var big = shadeLevelEl.value === "large";
    var need = big ? AA_LARGE_TEXT : AA_NORMAL_TEXT;
    var c = rgbInts();
    var hsl = hsvToHsl(state.h, state.s, state.v);
    var status = {};

    root.querySelectorAll("[data-shade-copied]").forEach(function (p) { p.textContent = ""; });
    root.querySelector("[data-shade-note]").hidden = isOpaque();

    // One card for each mode: the chosen colour, and the nearest shade that passes if it fails
    ["light", "dark"].forEach(function (mode) {
      var bg = shadeBgs[mode];
      var ratio = contrastRatio(c, bg);
      var pass = ratio >= need;
      var fix = pass ? null : findNearestShade(state.h, hsl.s, hsl.l, [bg], need);
      status[mode] = { pass: pass, fix: fix };
      paintSample(sel("shade-sample", mode), bg, c, big);
      sel("shade-ratio", mode).textContent = ratioText(ratio, need);
      var res = sel("shade-result", mode);
      res.textContent = pass ? "Passes AA" : "Fails AA";
      res.className = "cc-result " + (pass ? "cc-pass" : "cc-fail");
      sel("shade-fix", mode).hidden = !fix;
      sel("shade-none", mode).hidden = pass || !!fix;
      shadeNow[mode] = fix;
      if (fix) {
        paintSample(sel("shade-fixsample", mode), bg, fix, big);
        sel("shade-fixhex", mode).textContent = hexOf(fix);
        sel("shade-fixratio", mode).textContent = ratioText(contrastRatio(fix, bg), need);
      }
    });

    // A single shade that passes on both backgrounds, only worth showing when the chosen colour does not
    var bothPass = status.light.pass && status.dark.pass;
    var shared = bothPass ? null : findNearestShade(state.h, hsl.s, hsl.l, [shadeBgs.light, shadeBgs.dark], need);
    shadeNow.both = shared;
    shadeBothBox.hidden = !shared;
    if (shared) {
      paintSample(sel("shade-both-sample", "light"), shadeBgs.light, shared, big);
      paintSample(sel("shade-both-sample", "dark"), shadeBgs.dark, shared, big);
      shadeBothBox.querySelector("[data-shade-both-hex]").textContent = hexOf(shared);
      shadeBothBox.querySelector("[data-shade-both-ratios]").textContent =
        "Light " + ratioText(contrastRatio(shared, shadeBgs.light), need) + ", dark " + ratioText(contrastRatio(shared, shadeBgs.dark), need);
    }

    var text;
    if (bothPass) {
      text = "Your colour passes AA on both backgrounds, so you can use it in light mode and dark mode.";
    } else {
      text = status.light.pass ? "Your colour passes AA on the light background but fails on the dark one."
        : status.dark.pass ? "Your colour passes AA on the dark background but fails on the light one."
        : "Your colour fails AA on both backgrounds.";
      text += shared ? " One shade of it passes on both backgrounds, so you can use a single colour for both modes."
        : " No single shade of it passes on both backgrounds at this level, so use one shade for each mode, as most websites do.";
    }
    shadeVerdict.textContent = text;

    // Accessible Colour Finder page only: the "fix it" area shows when something fails, a note shows for a mode that
    // already passes, and the Make it pass button shows when one shade fixes both modes.
    var fixArea = root.querySelector("[data-fix-area]");
    if (fixArea) { fixArea.hidden = bothPass; }
    ["light", "dark"].forEach(function (mode) {
      var ok = root.querySelector('[data-shade-ok="' + mode + '"]');
      if (ok) { ok.hidden = !status[mode].pass; }
    });
    // The find button shows whenever the colour does not pass on both; its message resets
    var fixBtn = root.querySelector("[data-fixit]");
    if (fixBtn) { fixBtn.hidden = bothPass; }
    var fixMsg = root.querySelector("[data-fixit-msg]");
    if (fixMsg) { fixMsg.hidden = true; fixMsg.textContent = ""; }

    // The shade boxes: the same hue and saturation at nine lightness steps
    shadeBoxes.forEach(function (box, i) {
      var shade = shadeColour(state.h, hsl.s, SHADE_STEPS[i]);
      var okLight = contrastRatio(shade, shadeBgs.light) >= need;
      var okDark = contrastRatio(shade, shadeBgs.dark) >= need;
      box.rgb = shade;
      box.chip.style.backgroundColor = rgbCss(shade);
      box.hex.textContent = hexOf(shade);
      box.light.textContent = flagText("Light", okLight);
      box.light.className = "cc-flag " + (okLight ? "is-pass" : "is-fail");
      box.dark.textContent = flagText("Dark", okDark);
      box.dark.className = "cc-flag " + (okDark ? "is-pass" : "is-fail");
      box.btn.classList.toggle("is-both", okLight && okDark);
      box.btn.setAttribute("aria-label", hexOf(shade) + ": " + (okLight ? "passes" : "fails") + " on the light background, " +
        (okDark ? "passes" : "fails") + " on the dark background. Press to use this colour.");
    });

    // The CSS: a colour for each mode (the chosen colour if it passes, else the nearest shade that does)
    function colourLine(mode) {
      var s = status[mode];
      if (s.pass) { return hexOf(c) + ";"; }
      if (s.fix) { return hexOf(s.fix) + ";"; }
      return hexOf(c) + "; /* no shade passes on this background */";
    }
    shadeNow.css = ":root {\n  --bg: " + hexOf(shadeBgs.light) + ";\n  --accent: " + colourLine("light") + "\n}\n" +
      "@media (prefers-color-scheme: dark) {\n  :root {\n    --bg: " + hexOf(shadeBgs.dark) + ";\n    --accent: " + colourLine("dark") + "\n  }\n}";
    root.querySelector("[data-shade-css]").textContent = shadeNow.css;
  }

  // Copy text to the clipboard; if that is not allowed, select it so Ctrl+C works.
  function copyPlain(text, statusEl, selectEl) {
    function fallback() {
      if (selectEl) { selectText(selectEl); }
      statusEl.textContent = "Press Ctrl+C to copy.";
    }
    if (!navigator.clipboard || !navigator.clipboard.writeText) { fallback(); return; }
    try {
      navigator.clipboard.writeText(text).then(function () { statusEl.textContent = "Copied."; }, fallback);
    } catch (e) {
      fallback();
    }
  }

  /* ---------- 7. Picker input: mouse, touch and keyboard ---------- */

  function updateAll(skipEl) {
    updatePickers();
    updateValues(skipEl || null);
    updateContrast();
    updateShades();
  }

  // Pointer events cover mouse, touch and pen. The control captures the pointer while it is dragged.
  function bindDrag(el, onPoint) {
    var dragging = false;
    function move(e) {
      var rect = el.getBoundingClientRect();
      onPoint(
        rect.width ? clamp((e.clientX - rect.left) / rect.width, 0, 1) : 0,
        rect.height ? clamp((e.clientY - rect.top) / rect.height, 0, 1) : 0
      );
      updateAll(null);
    }
    el.addEventListener("pointerdown", function (e) {
      if (e.pointerType === "mouse" && e.button !== 0) { return; }
      dragging = true;
      try { el.setPointerCapture(e.pointerId); } catch (err) { /* older browsers: dragging still works inside the box */ }
      el.focus();
      e.preventDefault();
      move(e);
    });
    el.addEventListener("pointermove", function (e) { if (dragging) { move(e); } });
    function end() { if (dragging) { dragging = false; commitSave(); } }
    el.addEventListener("pointerup", end);
    el.addEventListener("pointercancel", end);
  }

  bindDrag(squareEl, function (x, y) { state.s = x * 100; state.v = (1 - y) * 100; });
  bindDrag(hueEl, function (x) { state.h = x * 360; });
  if (alphaEl) { bindDrag(alphaEl, function (x) { state.a = x * 100; }); }

  // Keyboard: arrows change by 1 (Shift+arrow by 10). Home and End go to the ends of the range.
  function onKey(e, handler) {
    var step = e.shiftKey ? 10 : 1;
    if (handler(e.key, step)) {
      e.preventDefault();
      clearMsgs();
      updateAll(null);
      scheduleSave();
    }
  }

  squareEl.addEventListener("keydown", function (e) {
    onKey(e, function (key, step) {
      var s = Math.round(state.s), v = Math.round(state.v);
      if (key === "ArrowLeft") { state.s = clamp(s - step, 0, 100); }
      else if (key === "ArrowRight") { state.s = clamp(s + step, 0, 100); }
      else if (key === "ArrowUp") { state.v = clamp(v + step, 0, 100); }
      else if (key === "ArrowDown") { state.v = clamp(v - step, 0, 100); }
      else if (key === "Home") { state.s = 0; }
      else if (key === "End") { state.s = 100; }
      else { return false; }
      return true;
    });
  });

  hueEl.addEventListener("keydown", function (e) {
    onKey(e, function (key, step) {
      var h = Math.round(state.h);
      if (key === "ArrowRight" || key === "ArrowUp") { state.h = clamp(h + step, 0, 360); }
      else if (key === "ArrowLeft" || key === "ArrowDown") { state.h = clamp(h - step, 0, 360); }
      else if (key === "Home") { state.h = 0; }
      else if (key === "End") { state.h = 360; }
      else { return false; }
      return true;
    });
  });

  if (alphaEl) alphaEl.addEventListener("keydown", function (e) {
    onKey(e, function (key, step) {
      var a = Math.round(state.a);
      if (key === "ArrowRight" || key === "ArrowUp") { state.a = clamp(a + step, 0, 100); }
      else if (key === "ArrowLeft" || key === "ArrowDown") { state.a = clamp(a - step, 0, 100); }
      else if (key === "Home") { state.a = 0; }
      else if (key === "End") { state.a = 100; }
      else { return false; }
      return true;
    });
  });

  /* ---------- 8. Wiring for boxes, Copy, eyedropper ---------- */

  root.querySelectorAll("[data-group]").forEach(function (el) {
    var group = el.getAttribute("data-group");
    el.addEventListener("input", function () { onBoxInput(group, el); });
    el.addEventListener("change", function () { onBoxChange(group, el); });
  });

  root.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () { copyCode(btn.getAttribute("data-copy")); });
  });

  // Accessible shades: the two background boxes, the level, and the Use and Copy buttons
  root.querySelectorAll("[data-shade-bg]").forEach(function (input) {
    var mode = input.getAttribute("data-shade-bg");
    var nativePicker = root.querySelector('[data-bg-native="' + mode + '"]'); // the colour picker box (Accessible Colour Finder page)
    // Keeps the colour picker box and the quick-colour buttons in step with the background
    function syncBgControls() {
      var hex = hexOf(shadeBgs[mode]);
      if (nativePicker) { nativePicker.value = hex.toLowerCase(); }
      root.querySelectorAll('[data-bg-preset="' + mode + '"]').forEach(function (b) {
        b.setAttribute("aria-pressed", b.getAttribute("data-value") === hex ? "true" : "false");
      });
    }
    // Returns false (and shows a message) if the text is not a 6-digit or 3-digit HEX code
    function readBg() {
      var msg = sel("shade-msg", mode);
      var parsed = parseHex(input.value);
      if (parsed.error) { msg.textContent = parsed.error; return false; }
      if (parsed.value.a !== undefined) { msg.textContent = "Use a HEX code with 3 or 6 digits. Opacity is not used here."; return false; }
      msg.textContent = "";
      shadeBgs[mode] = { r: parsed.value.r, g: parsed.value.g, b: parsed.value.b };
      sel("shade-dot", mode).style.backgroundColor = rgbCss(shadeBgs[mode]);
      syncBgControls();
      return true;
    }
    input.addEventListener("input", function () { if (readBg()) { updateShades(); } });
    input.addEventListener("change", function () {
      if (readBg()) { input.value = hexOf(shadeBgs[mode]); updateShades(); } // tidy the typed text, e.g. "#abc" becomes "#AABBCC"
    });
    sel("shade-dot", mode).style.backgroundColor = rgbCss(shadeBgs[mode]);
    syncBgControls();
    // Quick colours: press one to use it as the background
    root.querySelectorAll('[data-bg-preset="' + mode + '"]').forEach(function (b) {
      b.addEventListener("click", function () {
        input.value = b.getAttribute("data-value");
        if (readBg()) { updateShades(); }
      });
    });
    // The colour picker box
    if (nativePicker) {
      nativePicker.addEventListener("input", function () {
        input.value = nativePicker.value.toUpperCase();
        if (readBg()) { updateShades(); }
      });
    }
  });

  shadeLevelEl.addEventListener("change", updateShades);

  // Accessible Colour Finder page: two buttons choose normal or large text (they set the hidden menu above)
  function syncLevelButtons() {
    root.querySelectorAll("[data-level-btn]").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-level-btn") === shadeLevelEl.value ? "true" : "false");
    });
  }
  root.querySelectorAll("[data-level-btn]").forEach(function (b) {
    b.addEventListener("click", function () {
      shadeLevelEl.value = b.getAttribute("data-level-btn");
      syncLevelButtons();
      updateShades();
    });
  });
  syncLevelButtons();

  // Find a shade that passes on both backgrounds, and use it. When no shade can pass on both (for example 4.5 to 1 on white and
  // #121212), the backgrounds are moved a little towards white and black, as little as possible, until one can. The message says what changed.
  var fixitBtn = root.querySelector("[data-fixit]");
  var fixitMsg = root.querySelector("[data-fixit-msg]");
  function mixBg(c, target, t) {
    return { r: Math.round(c.r + (target - c.r) * t), g: Math.round(c.g + (target - c.g) * t), b: Math.round(c.b + (target - c.b) * t) };
  }
  if (fixitBtn) {
    fixitBtn.addEventListener("click", function () {
      if (shadeNow.both) { useShade(shadeNow.both); return; }
      var hsl = hsvToHsl(state.h, state.s, state.v);
      var need = shadeLevelEl.value === "large" ? AA_LARGE_TEXT : AA_NORMAL_TEXT;
      var oldLight = shadeBgs.light, oldDark = shadeBgs.dark;
      var light = oldLight, dark = oldDark, found = null;
      for (var step = 1; step <= 100 && !found; step++) {
        light = mixBg(oldLight, 255, step / 100);
        dark = mixBg(oldDark, 0, step / 100);
        found = findNearestShade(state.h, hsl.s, hsl.l, [light, dark], need);
      }
      if (!found) { return; } // not possible: white and black always work, so this does not happen
      // Put the new backgrounds in the boxes (the boxes then update the page), then use the shade
      var changed = [];
      [["light", oldLight, light], ["dark", oldDark, dark]].forEach(function (row) {
        if (hexOf(row[1]) !== hexOf(row[2])) {
          var box = root.querySelector('[data-shade-bg="' + row[0] + '"]');
          box.value = hexOf(row[2]);
          box.dispatchEvent(new Event("input"));
          changed.push("the " + row[0] + " mode background from " + hexOf(row[1]) + " to " + hexOf(row[2]));
        }
      });
      updateShades();
      var shade = shadeNow.both;
      if (!shade) { return; }
      useShade(shade);
      fixitMsg.textContent = "No colour can reach " + need + " to 1 on " + hexOf(oldLight) + " and " + hexOf(oldDark) + ". So I changed " +
        changed.join(" and ") + ", and chose " + hexOf(shade) + ", which passes on both. Press a quick choice in step 2 to change a background back.";
      fixitMsg.hidden = false;
    });
  }

  root.querySelectorAll("[data-shade-use]").forEach(function (btn) {
    btn.addEventListener("click", function () { useShade(shadeNow[btn.getAttribute("data-shade-use")]); });
  });

  root.querySelectorAll("[data-shade-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var key = btn.getAttribute("data-shade-copy");
      var status = sel("shade-copied", key);
      if (key === "css") { copyPlain(shadeNow.css, status, root.querySelector("[data-shade-css]")); return; }
      var colour = shadeNow[key];
      if (!colour) { return; }
      var hexEl = key === "both" ? shadeBothBox.querySelector("[data-shade-both-hex]") : sel("shade-fixhex", key);
      copyPlain(hexOf(colour), status, hexEl);
    });
  });

  var eyeBtn = root.querySelector("[data-eyedropper]");
  var eyeMsg = root.querySelector("[data-eye-msg]");
  if (eyeBtn) {
    eyeBtn.hidden = false;
    eyeBtn.addEventListener("click", function () {
      eyeMsg.textContent = "";
      // The eyedropper needs a computer browser (Chrome or Edge). Phones and other browsers get a message instead.
      var onPhone = window.matchMedia && window.matchMedia("(pointer: coarse)").matches;
      if (onPhone || !("EyeDropper" in window)) {
        eyeMsg.textContent = "The eyedropper works in Chrome or Edge on a computer. It does not work on phones.";
        return;
      }
      var dropper;
      try { dropper = new window.EyeDropper(); } catch (err) { eyeMsg.textContent = "The eyedropper did not start. Try again."; return; }
      dropper.open().then(function (result) {
        var parsed = parseHex(result.sRGBHex);
        if (parsed.value) {
          setFromRgb(parsed.value.r, parsed.value.g, parsed.value.b);
          clearMsgs();
          updateAll(null);
          commitSave();
        }
      }).catch(function (err) {
        if (err && err.name === "AbortError") { return; } // the visitor pressed Esc: say nothing
        eyeMsg.textContent = "The eyedropper did not work. Try again.";
      });
    });
  }

  /* ---------- 8b. Share this tool ---------- */

  // The share row sits above the tool and stays hidden until this script runs.
  // Share sheet if the browser has one; otherwise copy the page address; if copying fails, select it in a box.
  var shareRow = document.querySelector("[data-share-row]");
  if (shareRow) {
    var shareBtn = document.querySelector("[data-share]");
    var shareMsg = document.querySelector("[data-share-msg]");
    var shareBox = document.querySelector("[data-share-box]");
    var shareUrl = document.querySelector("[data-share-url]");

    // The address of this page, without any #hash part
    function pageAddress() {
      var u = new URL(window.location.href);
      u.hash = "";
      return u.href;
    }

    function showLinkBox(url) {
      shareMsg.textContent = "Press Ctrl+C to copy the link";
      shareUrl.value = url;
      shareBox.hidden = false;
      shareUrl.focus();
      shareUrl.select();
    }

    function copyAddress(url) {
      function fail() { showLinkBox(url); }
      try {
        navigator.clipboard.writeText(url).then(function () {
          shareBox.hidden = true;
          shareMsg.textContent = "Link copied. You can paste it to anyone.";
        }, fail);
      } catch (e) {
        fail();
      }
    }

    shareBtn.addEventListener("click", function () {
      var url = pageAddress();
      shareMsg.textContent = "";
      shareBox.hidden = true;
      if (navigator.share) {
        var sharing;
        try {
          sharing = navigator.share({ title: document.title.split(":")[0] || "Colour Converter", url: url });
        } catch (e) {
          copyAddress(url);
          return;
        }
        sharing.then(function () { /* shared */ }, function (err) {
          if (err && err.name === "AbortError") { return; } // the visitor closed the share sheet: say nothing
          copyAddress(url);
        });
        return;
      }
      copyAddress(url);
    });

    shareRow.hidden = false;
  }

  /* ---------- 9. Start-up ---------- */

  var start = parseHex(START_HEX).value;
  setFromRgb(start.r, start.g, start.b);
  buildShadeBoxes();
  updateAll(null);
  renderRecent(readRecent());
  root.hidden = false;
})();
