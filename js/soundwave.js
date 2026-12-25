/* Sound sliders (Representing Sound lesson). A box marked data-soundwave gets two sliders, sample rate and sample
   resolution, a drawing of the real wave with the recording on top, and the number of bits one second needs.
   The numbers are far smaller than in real recordings, so that each step can be seen.
   Without JavaScript the box shows a short note (in the HTML) instead. */
(function () {
  "use strict";

  var NS = "http://www.w3.org/2000/svg";
  var W = 640, H = 240, PAD = 12, MAX_RATE = 40, MAX_BITS = 6;

  // Height of the wave, 0 to 1, at time t (0 to 1 second). Same formula as representing_sound_svgs.py.
  function wave(t) {
    return 0.5 + 0.29 * Math.sin(2 * Math.PI * 1.5 * t + 0.2) + 0.17 * Math.sin(2 * Math.PI * 3 * t + 0.4);
  }
  function x(t) { return (t * W).toFixed(1); }
  function y(v) { return (PAD + (H - 2 * PAD) * (1 - v)).toFixed(1); }

  function make(tag, className, text) {
    var e = document.createElement(tag);
    if (className) { e.className = className; }
    if (text) { e.textContent = text; }
    return e;
  }
  function path(className) {
    var p = document.createElementNS(NS, "path");
    p.setAttribute("class", className);
    return p;
  }

  // One slider with its label and current value. Returns the input.
  function slider(box, name, min, max, value) {
    var id = "soundwave-" + Math.random().toString(36).slice(2, 8);
    var row = make("div", "soundwave-row");
    var label = make("label", "soundwave-label", name);
    label.setAttribute("for", id);
    var out = make("output", "soundwave-value");
    out.setAttribute("for", id);
    var input = make("input", "soundwave-input");
    input.type = "range";
    input.id = id;
    input.min = min;
    input.max = max;
    input.value = value;
    row.appendChild(label);
    row.appendChild(out);
    row.appendChild(input);
    box.appendChild(row);
    return { input: input, out: out };
  }

  function setUp(box) {
    box.innerHTML = "";
    var rate = slider(box, "Sample rate", 2, MAX_RATE, 8);
    var bits = slider(box, "Sample resolution", 1, MAX_BITS, 2);

    var svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.setAttribute("class", "soundwave-picture");
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", "The real sound wave as a dashed line, with the recording as steps on top of it");
    var levels = path("soundwave-levels"), real = path("soundwave-real"), steps = path("soundwave-steps");
    var d = "";
    for (var k = 0; k <= 200; k++) { d += (k ? "L" : "M") + x(k / 200) + " " + y(wave(k / 200)); }
    real.setAttribute("d", d);
    svg.appendChild(levels);
    svg.appendChild(real);
    svg.appendChild(steps);
    box.appendChild(svg);

    var key = make("p", "soundwave-key");
    key.appendChild(make("span", "soundwave-key-real", "Real sound"));
    key.appendChild(make("span", "soundwave-key-steps", "Recording"));
    box.appendChild(key);

    var size = make("div", "soundwave-size");
    size.setAttribute("aria-hidden", "true");
    var bar = make("div", "soundwave-bar");
    size.appendChild(bar);
    var note = make("p", "soundwave-note");
    note.setAttribute("aria-live", "polite");
    var reset = make("button", "bits-reset", "Reset");
    reset.type = "button";
    box.appendChild(note);
    box.appendChild(size);
    box.appendChild(reset);

    function update() {
      var n = Number(rate.input.value), b = Number(bits.input.value), top = Math.pow(2, b) - 1;
      var line = "", grid = "";
      for (var i = 0; i < n; i++) {
        var v = Math.round(wave((i + 0.5) / n) * top) / top;
        line += (i ? "L" : "M") + x(i / n) + " " + y(v) + "H" + x((i + 1) / n);
      }
      for (var j = 0; j <= top; j++) { grid += "M0 " + y(j / top) + "H" + W; }
      steps.setAttribute("d", line);
      levels.setAttribute("d", grid);
      rate.out.textContent = n + " samples per second (" + n + " Hz)";
      bits.out.textContent = b + (b === 1 ? " bit" : " bits") + " (" + (top + 1) + " height levels)";
      rate.input.setAttribute("aria-valuetext", rate.out.textContent);
      bits.input.setAttribute("aria-valuetext", bits.out.textContent);
      note.textContent = "Storage needed for one second: " + n * b + " bits";
      bar.style.width = (100 * n * b / (MAX_RATE * MAX_BITS)) + "%";
    }
    rate.input.addEventListener("input", update);
    bits.input.addEventListener("input", update);
    reset.addEventListener("click", function () { rate.input.value = 8; bits.input.value = 2; update(); });
    update();
  }

  document.querySelectorAll("[data-soundwave]").forEach(setUp);
})();
