/* RLE picture tool (Lossless Compression lesson). A box marked data-rle gets an 8 x 8 black and white picture to draw.
   It shows the run-length code and compares the two file sizes (1 byte per pixel; 2 bytes per run).
   Runs carry on from one row to the next. Arrow keys move between squares.
   Grid styles are shared with the pixel grid (.pixelgrid in styles.css).
   Without JavaScript the box shows a short note (in the HTML) instead. */
(function () {
  "use strict";

  var N = 8;
  // Starting pictures, row by row (W = white, B = black). The play icon matches Example 2 in the lesson.
  var PICTURES = [
    ["Play icon", "WWWWWWWWWBBWWWWWWBBBBWWWWBBBBBBWWBBBBBBWWBBBBWWWWBBWWWWWWWWWWWWW"],
    ["Chessboard", "WBWBWBWBBWBWBWBW".repeat(4)],
    ["Clear", "W".repeat(N * N)]
  ];

  function make(tag, className, text) {
    var e = document.createElement(tag);
    if (className) { e.className = className; }
    if (text) { e.textContent = text; }
    return e;
  }
  // "WWWB" becomes ["3W", "1B"].
  function runs(pixels) {
    return pixels.join("").match(/W+|B+/g).map(function (r) { return r.length + r[0]; });
  }

  function setUp(box) {
    var pixels = PICTURES[0][1].split(""), cells = [];
    box.innerHTML = "";
    box.appendChild(make("p", "pixelgrid-key", "W = white,  B = black"));
    var main = make("div", "pixelgrid-main"), grid = make("div", "pixelgrid-grid"), side = make("div", "rle-side");
    var code = make("p", "rle-code"), sizes = make("p"), note = make("p", "pixelgrid-note"), live = make("div");
    live.setAttribute("aria-live", "polite");
    side.appendChild(make("p", "rle-title", "RLE code"));
    side.appendChild(code);
    live.appendChild(sizes);
    live.appendChild(note);
    side.appendChild(live);
    main.appendChild(grid);
    main.appendChild(side);
    box.appendChild(main);

    pixels.forEach(function (_, i) {
      var cell = make("button", "pixelgrid-cell");
      cell.type = "button";
      cell.tabIndex = i ? -1 : 0;
      cell.addEventListener("click", function () {
        pixels[i] = pixels[i] === "W" ? "B" : "W";
        focusCell(i);
        update();
      });
      cell.addEventListener("keydown", function (event) { move(i, event); });
      grid.appendChild(cell);
      cells.push(cell);
    });
    PICTURES.forEach(function (p) {
      var b = make("button", "bits-reset", p[0]);
      b.type = "button";
      b.addEventListener("click", function () { pixels = p[1].split(""); update(); });
      box.appendChild(b);
    });

    // One square at a time can be reached with Tab; the arrow keys move from there.
    function focusCell(i) {
      cells.forEach(function (c, k) { c.tabIndex = k === i ? 0 : -1; });
    }
    function move(i, event) {
      var step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -N, ArrowDown: N }[event.key], j = i + step;
      if (!step) { return; }
      event.preventDefault();
      if (j < 0 || j >= N * N || (Math.abs(step) === 1 && Math.floor(j / N) !== Math.floor(i / N))) { return; }
      focusCell(j);
      cells[j].focus();
    }
    function update() {
      var list = runs(pixels), size = list.length * 2, full = N * N;
      cells.forEach(function (cell, i) {
        var white = pixels[i] === "W";
        cell.style.backgroundColor = white ? "#ffffff" : "#111827";
        cell.setAttribute("aria-label", "Row " + (Math.floor(i / N) + 1) + ", column " + (i % N + 1) + ": " + (white ? "white" : "black"));
      });
      code.textContent = list.join(" ");
      sizes.textContent = "Original: 64 pixels = 64 bytes. RLE: " + list.length + (list.length === 1 ? " run" : " runs") + " × 2 bytes = " + size + " bytes.";
      note.textContent = size < full ? "RLE makes this file " + (full - size) + " bytes smaller."
        : size > full ? "RLE makes this file " + (size - full) + " bytes bigger. There are too many short runs."
        : "RLE does not change the size of this file.";
    }
    update();
  }

  document.querySelectorAll("[data-rle]").forEach(setUp);
})();
