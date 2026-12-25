/* Pixel grid (Representing Images lesson). A box marked data-pixelgrid gets an 8 x 8 picture to paint, a choice of
   colour depth (1 or 2 bits) and the binary code of every pixel. Arrow keys move between squares.
   Without JavaScript the box shows a short note (in the HTML) instead. */
(function () {
  "use strict";

  var N = 8;
  var PALETTES = {
    1: [["white", "#ffffff"], ["black", "#111827"]],
    2: [["white", "#ffffff"], ["yellow", "#facc15"], ["blue", "#2563eb"], ["black", "#111827"]]
  };
  var HEART = ["00000000", "01100110", "11111111", "11111111", "11111111", "01111110", "00111100", "00011000"];

  function make(tag, className, text) {
    var e = document.createElement(tag);
    if (className) { e.className = className; }
    if (text) { e.textContent = text; }
    return e;
  }
  function button(className, text) {
    var b = make("button", className, text);
    b.type = "button";
    return b;
  }

  function setUp(box) {
    box.innerHTML = "";
    var depth = 1, pixels = [], cells = [];

    var choices = make("div", "pixelgrid-depths");
    choices.setAttribute("role", "group");
    choices.setAttribute("aria-label", "Colour depth");
    var depthButtons = [1, 2].map(function (d) {
      var b = button("pixelgrid-depth", d === 1 ? "1 bit (2 colours)" : "2 bits (4 colours)");
      b.addEventListener("click", function () { setDepth(d); });
      choices.appendChild(b);
      return b;
    });
    box.appendChild(choices);
    var key = make("p", "pixelgrid-key");
    box.appendChild(key);

    var main = make("div", "pixelgrid-main");
    var grid = make("div", "pixelgrid-grid");
    var code = make("pre", "pixelgrid-code");
    code.setAttribute("aria-label", "Binary codes, one row for each row of pixels");
    main.appendChild(grid);
    main.appendChild(code);
    box.appendChild(main);

    for (var i = 0; i < N * N; i++) {
      var cell = button("pixelgrid-cell");
      cell.tabIndex = i ? -1 : 0;
      cell.addEventListener("click", paint.bind(null, i));
      cell.addEventListener("keydown", move.bind(null, i));
      grid.appendChild(cell);
      cells.push(cell);
    }

    var note = make("p", "pixelgrid-note");
    note.setAttribute("aria-live", "polite");
    var clear = button("bits-reset", "Clear");
    var reset = button("bits-reset", "Reset");
    clear.addEventListener("click", function () { pixels = pixels.map(function () { return 0; }); update(); });
    reset.addEventListener("click", function () { start(); update(); });
    box.appendChild(note);
    box.appendChild(clear);
    box.appendChild(reset);

    // The starting heart. Black is the last colour of each palette.
    function start() {
      pixels = HEART.join("").split("").map(function (c) { return c === "1" ? PALETTES[depth].length - 1 : 0; });
    }
    // Changing depth keeps the picture: with 1 bit every colour becomes black; with 2 bits black stays black.
    function setDepth(d) {
      if (d === depth) { return; }
      pixels = pixels.map(function (v) { return v ? PALETTES[d].length - 1 : 0; });
      depth = d;
      update();
    }
    function paint(i) {
      pixels[i] = (pixels[i] + 1) % PALETTES[depth].length;
      focusCell(i);
      update();
    }
    function focusCell(i) {
      cells.forEach(function (c, k) { c.tabIndex = k === i ? 0 : -1; });
    }
    function move(i, event) {
      var step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -N, ArrowDown: N }[event.key];
      if (!step) { return; }
      event.preventDefault();
      var j = i + step;
      if (j < 0 || j >= N * N || (Math.abs(step) === 1 && Math.floor(j / N) !== Math.floor(i / N))) { return; }
      focusCell(j);
      cells[j].focus();
    }
    function bits(v) { return ("0" + v.toString(2)).slice(-depth); }

    function update() {
      var lines = [];
      cells.forEach(function (cell, i) {
        var colour = PALETTES[depth][pixels[i]];
        cell.style.backgroundColor = colour[1];
        cell.setAttribute("aria-label", "Row " + (Math.floor(i / N) + 1) + ", column " + (i % N + 1) + ": " + colour[0] + ", code " + bits(pixels[i]));
      });
      for (var r = 0; r < N; r++) { lines.push(pixels.slice(r * N, (r + 1) * N).map(bits).join(" ")); }
      code.textContent = lines.join("\n");
      depthButtons.forEach(function (b, k) { b.setAttribute("aria-pressed", String(k + 1 === depth)); });
      key.textContent = PALETTES[depth].map(function (c, v) { return bits(v) + " = " + c[0]; }).join(",  ");
      note.textContent = "Bits needed for this picture: " + N * N + " pixels × " + depth + (depth === 1 ? " bit = " : " bits = ") + N * N * depth + " bits";
    }

    start();
    update();
  }

  document.querySelectorAll("[data-pixelgrid]").forEach(setUp);
})();
