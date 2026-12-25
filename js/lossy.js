/* Picture compression tool (Lossy Compression lesson). A box marked data-lossy gets two menus (resolution and colour
   depth) and two pictures: the original and the compressed one. It shows the size of each file.
   The picture is drawn in code, then each block of pixels is averaged and its colours are rounded.
   Menu styles are shared with the storage unit converter (.storageunits in styles.css).
   Without JavaScript the box shows a short note (in the HTML) instead. */
(function () {
  "use strict";

  var SIZE = 64, DEPTH = 24, count = 0;

  function make(tag, className, text) {
    var e = document.createElement(tag);
    if (className) { e.className = className; }
    if (text) { e.textContent = text; }
    return e;
  }
  function menu(row, name, options) {
    var wrap = make("div", "storageunits-field"), label = make("label", "", name), s = make("select");
    s.id = "lossy-" + (++count);
    label.setAttribute("for", s.id);
    options.forEach(function (o) { s.add(new Option(o[1], o[0])); });
    wrap.appendChild(label);
    wrap.appendChild(s);
    row.appendChild(wrap);
    return s;
  }
  // The colour of one pixel in the original picture: sky, sun, two hills and a small boat on a lake.
  function colour(x, y) {
    var dx = x - 47, dy = y - 14, t = y / 40;
    if (y > 44) {
      if (y < 51 && y > 46 && x > 14 + (y - 46) && x < 32 - (y - 46)) { return [140, 50, 35]; }
      return [30 + (y - 44) * 2, 110 + ((x + y * 3) % 7) * 4, 170 + (y - 44)];
    }
    if (x > 22 && x < 31 && y > 30 && y < 46 && x - 22 < (y - 29) * 0.6) { return [250, 245, 235]; }
    if (x === 22 && y > 28) { return [90, 60, 40]; }
    if (y > 38 - 12 * Math.sin((x + 6) / 20)) { return [50 + y, 125 + y, 70]; }
    if (y > 34 - 10 * Math.sin((x - 24) / 13)) { return [100, 120 + y, 130]; }
    if (dx * dx + dy * dy < 64) { return [255, 215 - dy * 4, 70]; }
    return [95 + 140 * t, 165 + 50 * t, 235 - 20 * t];
  }
  // Average each block of pixels, then keep only a few levels of red, green and blue.
  function draw(canvas, pixels, depth) {
    var g = canvas.getContext("2d"), block = SIZE / pixels, levels = Math.pow(2, depth / 3) - 1;
    canvas.width = canvas.height = pixels;
    for (var py = 0; py < pixels; py++) {
      for (var px = 0; px < pixels; px++) {
        var sum = [0, 0, 0];
        for (var y = 0; y < block; y++) {
          for (var x = 0; x < block; x++) {
            colour(px * block + x, py * block + y).forEach(function (v, i) { sum[i] += v; });
          }
        }
        g.fillStyle = "rgb(" + sum.map(function (v) {
          var mean = Math.min(255, Math.max(0, v / (block * block)));
          return Math.round(Math.round(mean / 255 * levels) / levels * 255);
        }).join(",") + ")";
        g.fillRect(px, py, 1, 1);
      }
    }
  }
  function picture(row, title) {
    var fig = make("div", "lossy-picture"), c = make("canvas"), size = make("p");
    c.setAttribute("role", "img");
    fig.appendChild(make("p", "lossy-title", title));
    fig.appendChild(c);
    fig.appendChild(size);
    row.appendChild(fig);
    return { canvas: c, size: size };
  }
  function bytes(n) { return n.toLocaleString("en-GB") + " bytes"; }

  function setUp(box) {
    box.innerHTML = "";
    var row = make("div", "storageunits-row filesize-top"), pictures = make("div", "lossy-pictures");
    var res = menu(row, "Resolution", [[64, "64 × 64 (original)"], [32, "32 × 32"], [16, "16 × 16"], [8, "8 × 8"]]);
    var depth = menu(row, "Colour depth", [[24, "24 bits (original)"], [12, "12 bits"], [6, "6 bits"], [3, "3 bits"]]);
    var out = make("div", "storageunits-out"), full = SIZE * SIZE * DEPTH / 8;
    out.setAttribute("aria-live", "polite");
    box.appendChild(row);
    box.appendChild(pictures);
    box.appendChild(out);
    var before = picture(pictures, "Original"), after = picture(pictures, "Compressed");
    draw(before.canvas, SIZE, DEPTH);
    before.canvas.setAttribute("aria-label", "The original picture: a boat on a lake with hills and a sun.");
    before.size.textContent = bytes(full);
    res.value = "16";

    function update() {
      var p = Number(res.value), d = Number(depth.value), size = p * p * d / 8, times = full / size;
      draw(after.canvas, p, d);
      after.canvas.setAttribute("aria-label", "The same picture at " + p + " by " + p + " pixels with a colour depth of " + d + " bits.");
      after.size.textContent = bytes(size);
      out.innerHTML = "";
      out.appendChild(make("p", "", "Size: " + p + " × " + p + " × " + d + " ÷ 8 = " + bytes(size) + "."));
      out.appendChild(make("p", "storageunits-answer", times === 1 ? "Nothing has been removed yet. Lower one of the settings."
        : "The original file is " + times.toLocaleString("en-GB") + " times the size of this one. The data you removed can't be brought back from the compressed file."));
    }
    res.addEventListener("change", update);
    depth.addEventListener("change", update);
    update();
  }

  document.querySelectorAll("[data-lossy]").forEach(setUp);
})();
