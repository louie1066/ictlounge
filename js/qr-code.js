/* QR Code Generator (content/tools/qr-code-generator.html).
   Part 1 is a QR code encoder written for this site (ISO/IEC 18004 model 2, versions 1 to 40, levels L, M, Q, H).
   Part 2 is the page: it reads the visitor's text or Wi-Fi details, draws the code on a canvas as they type,
   can colour the parts of the code for teaching, and saves PNG or SVG files. Nothing is uploaded. */
(function () {
  "use strict";

  /* ---------- Part 1: the encoder ---------- */

  // Error correction codewords in each block, and the number of blocks, for versions 1 to 40 (index 0 unused).
  var ECC_PER_BLOCK = {
    L: [0, 7, 10, 15, 20, 26, 18, 20, 24, 30, 18, 20, 24, 26, 30, 22, 24, 28, 30, 28, 28, 28, 28, 30, 30, 26, 28, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30],
    M: [0, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26, 30, 22, 22, 24, 24, 28, 28, 26, 26, 26, 26, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28],
    Q: [0, 13, 22, 18, 26, 18, 24, 18, 22, 20, 24, 28, 26, 24, 20, 30, 24, 28, 28, 26, 30, 28, 30, 30, 30, 30, 28, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30],
    H: [0, 17, 28, 22, 16, 22, 28, 26, 26, 24, 28, 24, 28, 22, 24, 24, 30, 28, 28, 26, 28, 30, 24, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30]
  };
  var NUM_BLOCKS = {
    L: [0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 4, 4, 4, 4, 4, 6, 6, 6, 6, 7, 8, 8, 9, 9, 10, 12, 12, 12, 13, 14, 15, 16, 17, 18, 19, 19, 20, 21, 22, 24, 25],
    M: [0, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5, 5, 8, 9, 9, 10, 10, 11, 13, 14, 16, 17, 17, 18, 20, 21, 23, 25, 26, 28, 29, 31, 33, 35, 37, 38, 40, 43, 45, 47, 49],
    Q: [0, 1, 1, 2, 2, 4, 4, 6, 6, 8, 8, 8, 10, 12, 16, 12, 17, 16, 18, 21, 20, 23, 23, 25, 27, 29, 34, 34, 35, 38, 40, 43, 45, 48, 51, 53, 56, 59, 62, 65, 68],
    H: [0, 1, 1, 2, 4, 4, 4, 5, 6, 8, 8, 11, 11, 16, 16, 18, 16, 19, 21, 25, 25, 25, 34, 30, 32, 35, 37, 40, 42, 45, 48, 51, 54, 57, 60, 63, 66, 70, 74, 77, 81]
  };
  var FORMAT_LEVEL = { L: 1, M: 0, Q: 3, H: 2 };   // the two error correction bits in the format information
  var ALNUM = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:";
  var MODES = {   // mode indicator and character count bits for versions 1-9, 10-26 and 27-40
    numeric: { bits: 1, count: [10, 12, 14] },
    alphanumeric: { bits: 2, count: [9, 11, 13] },
    byte: { bits: 4, count: [8, 16, 16] }
  };

  // Kinds of module, used to colour the parts of the code when the visitor asks to see them.
  var KIND = { data: 0, finder: 1, separator: 2, timing: 3, alignment: 4, format: 5, version: 6, dark: 7 };

  function utf8Bytes(text) {
    var out = [];
    var s = unescape(encodeURIComponent(text));
    for (var i = 0; i < s.length; i++) { out.push(s.charCodeAt(i)); }
    return out;
  }

  function chooseMode(text) {
    if (/^[0-9]*$/.test(text)) { return "numeric"; }
    for (var i = 0; i < text.length; i++) { if (ALNUM.indexOf(text.charAt(i)) < 0) { return "byte"; } }
    return "alphanumeric";
  }

  function rawDataModules(ver) {   // modules left for data and error correction after the fixed patterns
    var result = (16 * ver + 128) * ver + 64;
    if (ver >= 2) {
      var align = Math.floor(ver / 7) + 2;
      result -= (25 * align - 10) * align - 55;
      if (ver >= 7) { result -= 36; }
    }
    return result;
  }

  function dataCodewords(ver, level) {
    return Math.floor(rawDataModules(ver) / 8) - ECC_PER_BLOCK[level][ver] * NUM_BLOCKS[level][ver];
  }

  function pushBits(bits, value, length) {
    for (var i = length - 1; i >= 0; i--) { bits.push((value >>> i) & 1); }
  }

  // The data as a list of bits (without the mode and count), and how many characters the count field holds.
  function dataBits(text, mode) {
    var bits = [];
    var i;
    if (mode === "numeric") {
      for (i = 0; i < text.length; i += 3) {
        var chunk = text.substr(i, 3);
        pushBits(bits, parseInt(chunk, 10), chunk.length * 3 + 1);
      }
      return { bits: bits, count: text.length };
    }
    if (mode === "alphanumeric") {
      for (i = 0; i + 1 < text.length; i += 2) {
        pushBits(bits, ALNUM.indexOf(text.charAt(i)) * 45 + ALNUM.indexOf(text.charAt(i + 1)), 11);
      }
      if (i < text.length) { pushBits(bits, ALNUM.indexOf(text.charAt(i)), 6); }
      return { bits: bits, count: text.length };
    }
    var bytes = utf8Bytes(text);
    for (i = 0; i < bytes.length; i++) { pushBits(bits, bytes[i], 8); }
    return { bits: bits, count: bytes.length };
  }

  // Galois field multiply in GF(2^8) with the QR code polynomial 0x11D.
  function gfMultiply(x, y) {
    var z = 0;
    for (var i = 7; i >= 0; i--) {
      z = (z << 1) ^ ((z >>> 7) * 0x11D);
      z ^= ((y >>> i) & 1) * x;
    }
    return z;
  }

  function rsDivisor(degree) {
    var result = [];
    for (var i = 0; i < degree - 1; i++) { result.push(0); }
    result.push(1);
    var root = 1;
    for (i = 0; i < degree; i++) {
      for (var j = 0; j < result.length; j++) {
        result[j] = gfMultiply(result[j], root);
        if (j + 1 < result.length) { result[j] ^= result[j + 1]; }
      }
      root = gfMultiply(root, 0x02);
    }
    return result;
  }

  function rsRemainder(data, divisor) {
    var result = divisor.map(function () { return 0; });
    data.forEach(function (b) {
      var factor = b ^ result.shift();
      result.push(0);
      divisor.forEach(function (coef, i) { result[i] ^= gfMultiply(coef, factor); });
    });
    return result;
  }

  // Splits the data into blocks, adds error correction to each block, then interleaves the blocks.
  function addErrorCorrection(data, ver, level) {
    var numBlocks = NUM_BLOCKS[level][ver];
    var eccLen = ECC_PER_BLOCK[level][ver];
    var rawCodewords = Math.floor(rawDataModules(ver) / 8);
    var numShort = numBlocks - rawCodewords % numBlocks;
    var shortLen = Math.floor(rawCodewords / numBlocks);
    var divisor = rsDivisor(eccLen);
    var blocks = [];
    for (var i = 0, k = 0; i < numBlocks; i++) {
      var dat = data.slice(k, k + shortLen - eccLen + (i < numShort ? 0 : 1));
      k += dat.length;
      var ecc = rsRemainder(dat, divisor);
      if (i < numShort) { dat.push(0); }   // a gap, so every block has the same length while interleaving
      blocks.push(dat.concat(ecc));
    }
    var result = [];
    for (i = 0; i < blocks[0].length; i++) {
      for (var j = 0; j < blocks.length; j++) {
        if (i !== shortLen - eccLen || j >= numShort) { result.push(blocks[j][i]); }
      }
    }
    return result;
  }

  function alignmentPositions(ver) {
    if (ver === 1) { return []; }
    var count = Math.floor(ver / 7) + 2;
    var size = ver * 4 + 17;
    var step = ver === 32 ? 26 : Math.ceil((ver * 4 + 4) / (count * 2 - 2)) * 2;
    var result = [6];
    for (var pos = size - 7; result.length < count; pos -= step) { result.splice(1, 0, pos); }
    return result;
  }

  function maskBit(mask, x, y) {
    switch (mask) {
      case 0: return (x + y) % 2 === 0;
      case 1: return y % 2 === 0;
      case 2: return x % 3 === 0;
      case 3: return (x + y) % 3 === 0;
      case 4: return (Math.floor(x / 3) + Math.floor(y / 2)) % 2 === 0;
      case 5: return x * y % 2 + x * y % 3 === 0;
      case 6: return (x * y % 2 + x * y % 3) % 2 === 0;
      default: return ((x + y) % 2 + x * y % 3) % 2 === 0;
    }
  }

  // Builds the grid for one version, level and mask. grid[y][x] is true for a dark module.
  function buildGrid(ver, level, codewords, mask) {
    var size = ver * 4 + 17;
    var grid = [];
    var kind = [];   // null = not yet used (a data module)
    for (var y = 0; y < size; y++) { grid.push(new Array(size).fill(false)); kind.push(new Array(size).fill(null)); }

    function set(x, y, dark, k) {
      if (x < 0 || y < 0 || x >= size || y >= size) { return; }
      grid[y][x] = dark;
      kind[y][x] = k;
    }

    for (var i = 0; i < size; i++) {   // timing patterns
      set(6, i, i % 2 === 0, KIND.timing);
      set(i, 6, i % 2 === 0, KIND.timing);
    }
    [[3, 3], [size - 4, 3], [3, size - 4]].forEach(function (c) {   // finder patterns and their white separators
      for (var dy = -4; dy <= 4; dy++) {
        for (var dx = -4; dx <= 4; dx++) {
          var dist = Math.max(Math.abs(dx), Math.abs(dy));
          set(c[0] + dx, c[1] + dy, dist !== 2 && dist !== 4, dist === 4 ? KIND.separator : KIND.finder);
        }
      }
    });
    var pos = alignmentPositions(ver);
    var last = pos.length - 1;
    pos.forEach(function (px, a) {
      pos.forEach(function (py, b) {
        if ((a === 0 && b === 0) || (a === 0 && b === last) || (a === last && b === 0)) { return; }
        for (var dy = -2; dy <= 2; dy++) {
          for (var dx = -2; dx <= 2; dx++) {
            set(px + dx, py + dy, Math.max(Math.abs(dx), Math.abs(dy)) !== 1, KIND.alignment);
          }
        }
      });
    });

    // Format information: level and mask, protected by a BCH code, placed twice.
    var data = (FORMAT_LEVEL[level] << 3) | mask;
    var rem = data;
    for (i = 0; i < 10; i++) { rem = (rem << 1) ^ ((rem >>> 9) * 0x537); }
    var bits = ((data << 10) | rem) ^ 0x5412;
    function bit(n) { return ((bits >>> n) & 1) !== 0; }
    for (i = 0; i <= 5; i++) { set(8, i, bit(i), KIND.format); }
    set(8, 7, bit(6), KIND.format);
    set(8, 8, bit(7), KIND.format);
    set(7, 8, bit(8), KIND.format);
    for (i = 9; i < 15; i++) { set(14 - i, 8, bit(i), KIND.format); }
    for (i = 0; i < 8; i++) { set(size - 1 - i, 8, bit(i), KIND.format); }
    for (i = 8; i < 15; i++) { set(8, size - 15 + i, bit(i), KIND.format); }
    set(8, size - 8, true, KIND.dark);   // always dark

    if (ver >= 7) {   // version information, placed twice
      var vrem = ver;
      for (i = 0; i < 12; i++) { vrem = (vrem << 1) ^ ((vrem >>> 11) * 0x1F25); }
      var vbits = (ver << 12) | vrem;
      for (i = 0; i < 18; i++) {
        var on = ((vbits >>> i) & 1) !== 0;
        var a2 = size - 11 + i % 3;
        var b2 = Math.floor(i / 3);
        set(a2, b2, on, KIND.version);
        set(b2, a2, on, KIND.version);
      }
    }

    // Data and error correction bits, in two-column zigzags from the bottom right, then the mask.
    var n = 0;
    var total = codewords.length * 8;
    for (var right = size - 1; right >= 1; right -= 2) {
      if (right === 6) { right = 5; }
      var upward = ((right + 1) & 2) === 0;
      for (var vert = 0; vert < size; vert++) {
        for (var j = 0; j < 2; j++) {
          var x = right - j;
          var yy = upward ? size - 1 - vert : vert;
          if (kind[yy][x] === null) {
            var dark = n < total && ((codewords[n >>> 3] >>> (7 - (n & 7))) & 1) === 1;
            n++;
            grid[yy][x] = dark !== maskBit(mask, x, yy);
            kind[yy][x] = KIND.data;
          }
        }
      }
    }
    return { size: size, grid: grid, kind: kind };
  }

  // Penalty score from the standard: lower scores are easier for a camera to read.
  function penalty(grid) {
    var size = grid.length;
    var score = 0;
    var dark = 0;
    var x, y;
    function lineScore(get) {
      var s = 0;
      var run = 1;
      var line = [];
      for (var i = 0; i < size; i++) { line.push(get(i)); }
      for (i = 1; i <= size; i++) {
        if (i < size && line[i] === line[i - 1]) { run++; }
        else { if (run >= 5) { s += 3 + run - 5; } run = 1; }
      }
      // A finder-like pattern 1:1:3:1:1 with four light modules on one side (the edge counts as light).
      for (i = -4; i < size; i++) {
        var core = true;
        var pat = [1, 0, 1, 1, 1, 0, 1];
        for (var k = 0; k < 7 && core; k++) {
          var p = i + k;
          core = p >= 0 && p < size && line[p] === (pat[k] === 1);
        }
        if (!core) { continue; }
        var before = true;
        var after = true;
        for (k = 1; k <= 4; k++) {
          if (i - k >= 0 && line[i - k]) { before = false; }
          if (i + 6 + k < size && line[i + 6 + k]) { after = false; }
        }
        if (before) { s += 40; }
        if (after) { s += 40; }
      }
      return s;
    }
    for (y = 0; y < size; y++) { score += lineScore(function (i) { return grid[y][i]; }); }
    for (x = 0; x < size; x++) { score += lineScore(function (i) { return grid[i][x]; }); }
    for (y = 0; y < size - 1; y++) {
      for (x = 0; x < size - 1; x++) {
        var c = grid[y][x];
        if (c === grid[y][x + 1] && c === grid[y + 1][x] && c === grid[y + 1][x + 1]) { score += 3; }
      }
    }
    for (y = 0; y < size; y++) { for (x = 0; x < size; x++) { if (grid[y][x]) { dark++; } } }
    var cells = size * size;
    score += (Math.ceil(Math.abs(dark * 20 - cells * 10) / cells) - 1) * 10;
    return score;
  }

  /* encode(text, level, forceMask) -> { version, size, grid, kind, mode, mask, used, capacity }
     Throws an Error with a friendly message if the text is too long for the chosen level. */
  function encode(text, level, forceMask) {
    var mode = chooseMode(text);
    var payload = dataBits(text, mode);
    var ver, capacityBits, usedBits;
    for (ver = 1; ver <= 40; ver++) {
      var band = ver <= 9 ? 0 : ver <= 26 ? 1 : 2;
      capacityBits = dataCodewords(ver, level) * 8;
      usedBits = 4 + MODES[mode].count[band] + payload.bits.length;
      if (payload.count < (1 << MODES[mode].count[band]) && usedBits <= capacityBits) { break; }
    }
    if (ver > 40) { throw new Error("too long"); }

    var bits = [];
    var bandNow = ver <= 9 ? 0 : ver <= 26 ? 1 : 2;
    pushBits(bits, MODES[mode].bits, 4);
    pushBits(bits, payload.count, MODES[mode].count[bandNow]);
    bits = bits.concat(payload.bits);
    pushBits(bits, 0, Math.min(4, capacityBits - bits.length));   // terminator
    pushBits(bits, 0, (8 - bits.length % 8) % 8);
    var codewords = [];
    for (var i = 0; i < bits.length; i += 8) {
      var b = 0;
      for (var j = 0; j < 8; j++) { b = (b << 1) | bits[i + j]; }
      codewords.push(b);
    }
    for (var pad = 0xEC; codewords.length < capacityBits / 8; pad ^= 0xEC ^ 0x11) { codewords.push(pad); }
    var all = addErrorCorrection(codewords, ver, level);

    var best = null;
    var masks = typeof forceMask === "number" ? [forceMask] : [0, 1, 2, 3, 4, 5, 6, 7];
    masks.forEach(function (m) {
      var built = buildGrid(ver, level, all, m);
      var score = penalty(built.grid);
      if (!best || score < best.score) { best = built; best.score = score; best.mask = m; }
    });
    best.version = ver;
    best.mode = mode;
    best.level = level;
    best.used = usedBits;
    best.capacity = capacityBits;
    best.dataCodewords = codewords.length;
    best.eccCodewords = all.length - codewords.length;
    best.count = payload.count;
    return best;
  }

  var QR = { encode: encode, KIND: KIND };
  if (typeof module !== "undefined" && module.exports) { module.exports = QR; }
  if (typeof document === "undefined") { return; }
  window.clQR = QR;   // the live quiz uses the encoder for its join code (js/quiz-host.js)

  /* ---------- Part 2: the page ---------- */

  var root = document.querySelector("[data-qrgen]");
  if (!root || typeof HTMLCanvasElement === "undefined") { return; }
  root.hidden = false;

  var $ = function (sel) { return root.querySelector(sel); };
  var type = $("[data-type]");
  var textWrap = $("[data-text-wrap]");
  var text = $("[data-text]");
  var wifiWrap = $("[data-wifi-wrap]");
  var ssid = $("[data-ssid]");
  var security = $("[data-security]");
  var passWrap = $("[data-pass-wrap]");
  var pass = $("[data-pass]");
  var level = $("[data-level]");
  var sizeSel = $("[data-size]");
  var darkIn = $("[data-dark]");
  var lightIn = $("[data-light]");
  var parts = $("[data-parts]");
  var reset = $("[data-reset]");
  var message = $("[data-message]");
  var resultWrap = $("[data-result-wrap]");
  var canvas = $("[data-canvas]");
  var legend = $("[data-legend]");
  var info = {
    version: $("[data-version]"), grid: $("[data-grid]"), mode: $("[data-mode]"),
    space: $("[data-space]"), picture: $("[data-picture]")
  };
  var pngLink = $("[data-png]");
  var svgLink = $("[data-svg]");
  var contrastNote = $("[data-contrast]");

  var QUIET = 4;   // light border, in modules, that cameras need around the code
  var PART_COLOURS = {};   // colours for "Show the parts", on a white background
  PART_COLOURS[KIND.finder] = ["#b91c1c", "#fecaca"];
  PART_COLOURS[KIND.separator] = ["#b91c1c", "#fee2e2"];
  PART_COLOURS[KIND.timing] = ["#1d4ed8", "#bfdbfe"];
  PART_COLOURS[KIND.alignment] = ["#c2410c", "#fed7aa"];
  PART_COLOURS[KIND.format] = ["#7e22ce", "#e9d5ff"];
  PART_COLOURS[KIND.version] = ["#047857", "#a7f3d0"];
  PART_COLOURS[KIND.dark] = ["#7e22ce", "#e9d5ff"];
  var MODE_NAMES = { numeric: "Numeric (digits only)", alphanumeric: "Alphanumeric (capitals, digits and a few symbols)", byte: "Byte (any text, as UTF-8)" };
  var LEVEL_NAMES = { L: "Low", M: "Medium", Q: "Quartile", H: "High" };
  var pngUrl = null;
  var svgUrl = null;
  var run = 0;

  function setMessage(t, isError) {
    message.textContent = t;
    message.classList.toggle("nt-error", !!isError);
  }

  function wifiEscape(s) { return s.replace(/([\\;,:"])/g, "\\$1"); }

  function content() {
    if (type.value === "wifi") {
      if (!ssid.value) { return ""; }
      var sec = security.value;
      return "WIFI:T:" + sec + ";S:" + wifiEscape(ssid.value) + ";" +
        (sec === "nopass" ? "" : "P:" + wifiEscape(pass.value) + ";") + ";";
    }
    return text.value;
  }

  function luminance(hex) {
    var v = [1, 3, 5].map(function (i) {
      var c = parseInt(hex.substr(i, 2), 16) / 255;
      return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2];
  }

  function draw(code, ctx, scale, showParts) {
    var full = code.size + QUIET * 2;
    ctx.fillStyle = showParts ? "#ffffff" : lightIn.value;
    ctx.fillRect(0, 0, full * scale, full * scale);
    for (var y = 0; y < code.size; y++) {
      for (var x = 0; x < code.size; x++) {
        var k = code.kind[y][x];
        var dark = code.grid[y][x];
        var colour;
        if (showParts && PART_COLOURS[k]) { colour = PART_COLOURS[k][dark ? 0 : 1]; }
        else if (dark) { colour = showParts ? "#111827" : darkIn.value; }
        else { continue; }
        ctx.fillStyle = colour;
        ctx.fillRect((x + QUIET) * scale, (y + QUIET) * scale, scale, scale);
      }
    }
  }

  function svgText(code, pixels) {
    var full = code.size + QUIET * 2;
    var path = [];
    for (var y = 0; y < code.size; y++) {
      for (var x = 0; x < code.size; x++) {
        if (code.grid[y][x]) { path.push("M" + (x + QUIET) + " " + (y + QUIET) + "h1v1h-1z"); }
      }
    }
    return '<?xml version="1.0" encoding="UTF-8"?>\n' +
      '<svg xmlns="http://www.w3.org/2000/svg" width="' + pixels + '" height="' + pixels + '" viewBox="0 0 ' + full + " " + full +
      '" shape-rendering="crispEdges">\n<rect width="' + full + '" height="' + full + '" fill="' + lightIn.value + '"/>\n' +
      '<path fill="' + darkIn.value + '" d="' + path.join("") + '"/>\n</svg>\n';
  }

  function update() {
    var current = ++run;
    var isWifi = type.value === "wifi";
    textWrap.hidden = isWifi;
    wifiWrap.hidden = !isWifi;
    passWrap.hidden = security.value === "nopass";
    legend.hidden = !parts.checked;

    var ratio = (Math.max(luminance(darkIn.value), luminance(lightIn.value)) + 0.05) /
      (Math.min(luminance(darkIn.value), luminance(lightIn.value)) + 0.05);
    if (luminance(darkIn.value) > luminance(lightIn.value)) {
      contrastNote.textContent = "Warning: the squares are lighter than the background. Many phones cannot read a code like this.";
    } else if (ratio < 4) {
      contrastNote.textContent = "Warning: the two colours are too alike. Choose a darker colour for the squares, or a lighter background.";
    } else { contrastNote.textContent = ""; }

    var value = content();
    if (!value) {
      resultWrap.hidden = true;
      setMessage(isWifi ? "Type the name of the Wi-Fi network to make a QR code." : "Type a link or some text to make a QR code.");
      return;
    }
    var code;
    try { code = encode(value, level.value); }
    catch (e) {
      resultWrap.hidden = true;
      setMessage("This is too long for a QR code at " + LEVEL_NAMES[level.value] + " error correction. Use shorter text, or choose a lower level.", true);
      return;
    }
    setMessage("");

    var full = code.size + QUIET * 2;
    var scale = Math.max(2, Math.floor(Number(sizeSel.value) / full));
    var pixels = full * scale;
    canvas.width = pixels;
    canvas.height = pixels;
    var ctx = canvas.getContext("2d");
    draw(code, ctx, scale, parts.checked);
    canvas.setAttribute("aria-label", "QR code for: " + (isWifi ? "the Wi-Fi network " + ssid.value : value));

    info.version.textContent = "Version " + code.version + " of 40";
    info.grid.textContent = code.size + " by " + code.size + " squares (plus a " + QUIET + "-square border)";
    info.mode.textContent = MODE_NAMES[code.mode];
    info.space.textContent = Math.round(code.used / code.capacity * 100) + "% of version " + code.version + " (" +
      code.dataCodewords + " data bytes and " + code.eccCodewords + " error correction bytes, mask " + code.mask + ")";
    info.picture.textContent = pixels + " by " + pixels + " pixels";

    // Files always use the chosen colours, even while the parts are shown on screen.
    var fileCanvas = document.createElement("canvas");
    fileCanvas.width = pixels;
    fileCanvas.height = pixels;
    draw(code, fileCanvas.getContext("2d"), scale, false);
    fileCanvas.toBlob(function (blob) {
      if (current !== run || !blob) { return; }
      if (pngUrl) { URL.revokeObjectURL(pngUrl); }
      pngUrl = URL.createObjectURL(blob);
      pngLink.href = pngUrl;
    }, "image/png");
    if (svgUrl) { URL.revokeObjectURL(svgUrl); }
    svgUrl = URL.createObjectURL(new Blob([svgText(code, pixels)], { type: "image/svg+xml" }));
    svgLink.href = svgUrl;
    resultWrap.hidden = false;
  }

  [type, security, level, sizeSel, parts].forEach(function (el) { el.addEventListener("change", update); });
  [text, ssid, pass, darkIn, lightIn].forEach(function (el) { el.addEventListener("input", update); });
  reset.addEventListener("click", function () {
    type.value = "text";
    text.value = "";
    ssid.value = "";
    pass.value = "";
    security.value = "WPA";
    level.value = "M";
    sizeSel.value = "512";
    darkIn.value = "#000000";
    lightIn.value = "#ffffff";
    parts.checked = false;
    update();
    text.focus();
  });
  update();
})();
