/* File size tool (Calculating File Sizes lesson). A box marked data-filesize gets a menu for image or sound, a menu for
   the unit of the answer, and three number boxes. It shows the working one step at a time.
   Styles are shared with the storage unit converter (.storageunits in styles.css).
   Without JavaScript the box shows a short note (in the HTML) instead. */
(function () {
  "use strict";

  var UNITS = ["bits", "bytes", "KiB", "MiB", "GiB"];
  // For each type of file: the three boxes (name, start value, largest value) and the words used in the working.
  var TYPES = {
    image: {
      fields: [["Width (pixels)", 256, 20000], ["Height (pixels)", 128, 20000], ["Colour depth (bits)", 8, 48]],
      first: "Number of pixels: ", unit: 2
    },
    sound: {
      fields: [["Sample rate (Hz)", 8000, 200000], ["Sample resolution (bits)", 16, 32], ["Length (seconds)", 32, 36000]],
      first: "Bits for one second: ", unit: 2
    }
  };
  var count = 0;

  function make(tag, className, text) {
    var e = document.createElement(tag);
    if (className) { e.className = className; }
    if (text) { e.textContent = text; }
    return e;
  }
  function field(row, name, input) {
    var wrap = make("div", "storageunits-field"), label = make("label", "", name);
    input.id = "filesize-" + (++count);
    label.setAttribute("for", input.id);
    wrap.appendChild(label);
    wrap.appendChild(input);
    row.appendChild(wrap);
    return input;
  }
  function menu(options) {
    var s = make("select");
    options.forEach(function (o) { s.add(new Option(o[1], o[0])); });
    return s;
  }
  // Long decimals are cut to 6 figures and marked "about".
  function show(n) {
    var s = n.toLocaleString("en-GB", Number.isInteger(n) ? {} : { maximumSignificantDigits: 6 });
    return (Number(s.replace(/,/g, "")) === n ? "" : "about ") + s;
  }

  function setUp(box) {
    box.innerHTML = "";
    var top = make("div", "storageunits-row filesize-top"), row = make("div", "storageunits-row"), inputs = [];
    var type = field(top, "Type of file", menu([["image", "Image"], ["sound", "Sound"]]));
    var unit = field(top, "Answer in", menu([[0, "Bits"], [1, "Bytes"], [2, "KiB"], [3, "MiB"], [4, "GiB"]]));
    var out = make("div", "storageunits-out");
    out.setAttribute("aria-live", "polite");
    box.appendChild(top);
    box.appendChild(row);
    box.appendChild(out);

    // Draw the three number boxes for the chosen type of file.
    function choose() {
      row.innerHTML = "";
      inputs = TYPES[type.value].fields.map(function (f) {
        var i = make("input");
        i.type = "text";
        i.inputMode = "numeric";
        i.autocomplete = "off";
        i.value = f[1];
        i.addEventListener("input", update);
        return field(row, f[0], i);
      });
      unit.value = TYPES[type.value].unit;
      update();
    }

    function update() {
      var t = TYPES[type.value], target = Number(unit.value), v = [], problem = "";
      out.innerHTML = "";
      inputs.forEach(function (i, k) {
        var typed = i.value.replace(/[,\s]/g, ""), n = Number(typed), f = t.fields[k];
        if (!problem && (!/^\d+$/.test(typed) || n < 1 || n > f[2])) {
          problem = f[0] + ": type a whole number from 1 to " + f[2].toLocaleString("en-GB") + ".";
        }
        v.push(n);
      });
      if (problem) { out.appendChild(make("p", "", problem)); return; }
      var part = v[0] * v[1], size = part * v[2], list = make("ol", "storageunits-steps");
      function step(text) { list.appendChild(make("li", "", text)); }
      step(t.first + show(v[0]) + " × " + show(v[1]) + " = " + show(part));
      step("Size in bits: " + show(part) + " × " + show(v[2]) + " = " + show(size) + " bits");
      for (var u = 1; u <= target; u++) {
        var before = show(size) + " " + UNITS[u - 1], by = u === 1 ? 8 : 1024;
        size /= by;
        step("Change to " + UNITS[u] + ": " + before + " ÷ " + show(by) + " = " + show(size) + " " + UNITS[u]);
      }
      if (size < 0.0001) {
        out.appendChild(make("p", "", "This file is too small to show clearly in " + UNITS[target] + ". Choose a smaller unit."));
        return;
      }
      out.appendChild(list);
      out.appendChild(make("p", "storageunits-answer", "Answer: " + show(size) + " " + UNITS[target]));
    }
    type.addEventListener("change", choose);
    unit.addEventListener("change", update);
    choose();
  }

  document.querySelectorAll("[data-filesize]").forEach(setUp);
})();
