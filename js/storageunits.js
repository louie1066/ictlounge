/* Storage unit converter (Measuring Data Storage lesson). A box marked data-storageunits gets a number box and two
   unit menus. It changes the amount one step at a time and shows the working for each step.
   The nibble is only used as a step when the student chooses it, so bits go straight to bytes (8).
   Without JavaScript the box shows a short note (in the HTML) instead. */
(function () {
  "use strict";

  var K = 1024, MAX = 1000000;
  // Each unit: short name, name for one, name for many, size compared with the unit before it.
  var UNITS = [["bit", "bit", "bits", 1], ["nibble", "nibble", "nibbles", 4], ["byte", "byte", "bytes", 2],
    ["KiB", "KiB", "KiB", K], ["MiB", "MiB", "MiB", K], ["GiB", "GiB", "GiB", K], ["TiB", "TiB", "TiB", K],
    ["PiB", "PiB", "PiB", K], ["EiB", "EiB", "EiB", K]];
  var MENU = ["Bits", "Nibbles", "Bytes", "Kibibytes (KiB)", "Mebibytes (MiB)", "Gibibytes (GiB)", "Tebibytes (TiB)",
    "Pebibytes (PiB)", "Exbibytes (EiB)"];
  var count = 0;

  function make(tag, className, text) {
    var e = document.createElement(tag);
    if (className) { e.className = className; }
    if (text) { e.textContent = text; }
    return e;
  }
  function field(row, name, input) {
    var wrap = make("div", "storageunits-field"), label = make("label", "", name);
    input.id = "storageunits-" + (++count);
    label.setAttribute("for", input.id);
    wrap.appendChild(label);
    wrap.appendChild(input);
    row.appendChild(wrap);
    return input;
  }
  function menu(chosen) {
    var s = make("select");
    MENU.forEach(function (name, i) { s.add(new Option(name, i, i === chosen, i === chosen)); });
    return s;
  }
  // Whole numbers are shown in full. Long decimals are cut to 6 figures and marked "about".
  function show(n) {
    if (Number.isInteger(n)) { return BigInt(n).toLocaleString("en-GB"); }
    var s = n.toLocaleString("en-GB", { maximumSignificantDigits: 6, maximumFractionDigits: 20 });
    return (Number(s.replace(/,/g, "")) === n ? "" : "about ") + s;
  }
  // How many bits are in one of a unit.
  function size(u) { return UNITS.slice(0, u + 1).reduce(function (t, x) { return t * x[3]; }, 1); }
  function amount(n, u) { return show(n) + " " + UNITS[u][n === 1 ? 1 : 2]; }

  function setUp(box) {
    box.innerHTML = "";
    var row = make("div", "storageunits-row"), number = make("input");
    number.type = "text";
    number.inputMode = "numeric";
    number.autocomplete = "off";
    number.value = "3";
    field(row, "Amount", number);
    var from = field(row, "Change from", menu(4)), to = field(row, "Change to", menu(3));
    box.appendChild(row);
    var out = make("div", "storageunits-out");
    out.setAttribute("aria-live", "polite");
    box.appendChild(out);

    function update() {
      var typed = number.value.replace(/[,\s]/g, ""), n = Number(typed), a = Number(from.value), b = Number(to.value);
      out.innerHTML = "";
      if (!/^\d+$/.test(typed) || n < 1 || n > MAX) {
        out.appendChild(make("p", "", "Type a whole number from 1 to 1,000,000."));
        return;
      }
      if (a === b) {
        out.appendChild(make("p", "", "Choose two different units."));
        return;
      }
      // Very small answers (for example 1 bit in EiB) are unreadable decimals, so ask for a closer unit.
      if (n * size(a) / size(b) < 0.0001) {
        out.appendChild(make("p", "", "That answer is too small to show clearly. Try a bigger number, or units that are closer together."));
        return;
      }
      var up = b > a, dir = up ? 1 : -1, here = a, list = make("ol", "storageunits-steps");
      out.appendChild(make("p", "", up ? "You are changing to a bigger unit, so divide." : "You are changing to a smaller unit, so multiply."));
      while (here !== b) {
        var next = here + dir, factor = UNITS[up ? next : here][3];
        if (next === 1 && b !== 1) { next += dir; factor = 8; }
        var before = amount(n, here);
        n = up ? n / factor : n * factor;
        list.appendChild(make("li", "", before + (up ? " ÷ " : " × ") + factor.toLocaleString("en-GB") + " = " + amount(n, next)));
        here = next;
      }
      out.appendChild(list);
      out.appendChild(make("p", "storageunits-answer", "Answer: " + amount(n, b)));
    }
    number.addEventListener("input", update);
    from.addEventListener("change", update);
    to.addEventListener("change", update);
    update();
  }

  document.querySelectorAll("[data-storageunits]").forEach(setUp);
})();
