/* Number calculator card (id="converter") on the Binary and Denary and Hexadecimal lessons.
   Three boxes: denary, binary and hexadecimal. Typing in one box fills in the other two. */
(function () {
  "use strict";
  var card = document.getElementById("converter");
  if (!card) return;
  var MAX = 4294967295; // 32 bits
  var box = {
    den: card.querySelector('[data-base="den"]'),
    bin: card.querySelector('[data-base="bin"]'),
    hex: card.querySelector('[data-base="hex"]')
  };
  var msg = card.querySelector(".converter-msg");
  var RULES = {
    den: { re: /^[0-9]+$/, text: "Denary uses the digits 0 to 9 only.", parse: function (s) { return parseInt(s, 10); } },
    bin: { re: /^[01]+$/, text: "Binary uses the digits 0 and 1 only.", parse: function (s) { return parseInt(s, 2); } },
    hex: { re: /^[0-9a-f]+$/i, text: "Hexadecimal uses the digits 0 to 9 and the letters A to F.", parse: function (s) { return parseInt(s, 16); } }
  };

  function group(s, size) { // spaces every 4 digits, counted from the right
    var out = "";
    for (var i = s.length; i > 0; i -= size) out = s.slice(Math.max(0, i - size), i) + (out ? " " + out : "");
    return out;
  }

  function show(source, n) {
    if (source !== "den") box.den.value = String(n);
    if (source !== "bin") box.bin.value = group(n.toString(2), 4);
    if (source !== "hex") box.hex.value = group(n.toString(16).toUpperCase(), 4);
  }

  function clearOthers(source) {
    Object.keys(box).forEach(function (k) { if (k !== source) box[k].value = ""; });
  }

  function onInput(source) {
    var raw = box[source].value.replace(/[\s,]/g, "");
    msg.textContent = "";
    box[source].removeAttribute("aria-invalid");
    if (raw === "") { clearOthers(source); return; }
    var rule = RULES[source];
    if (!rule.re.test(raw)) {
      box[source].setAttribute("aria-invalid", "true");
      msg.textContent = rule.text;
      clearOthers(source);
      return;
    }
    var n = rule.parse(raw);
    if (n > MAX) {
      box[source].setAttribute("aria-invalid", "true");
      msg.textContent = "This calculator works up to 32 bits (4,294,967,295).";
      clearOthers(source);
      return;
    }
    show(source, n);
  }

  Object.keys(box).forEach(function (k) {
    box[k].addEventListener("input", function () { onInput(k); });
  });
  card.querySelector(".converter-clear").addEventListener("click", function () {
    Object.keys(box).forEach(function (k) { box[k].value = ""; box[k].removeAttribute("aria-invalid"); });
    msg.textContent = "";
    box.den.focus();
  });
})();
