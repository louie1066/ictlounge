/* Home page: the working byte (markup: generate.py home_bits(); styles: css/landing.css "Bits").
   Each bar is a switch worth 128, 64, 32 ... 1. Pressing one flips it, then the three answers under the bars are worked out again. */
(function () {
  var root = document.querySelector("[data-bits]");
  if (!root) return;
  var bits = Array.prototype.slice.call(root.querySelectorAll(".bit"));
  var den = root.querySelector("[data-bits-den]");
  var hex = root.querySelector("[data-bits-hex]");
  var chr = root.querySelector("[data-bits-chr]");

  // ASCII holds 0 to 127. Codes 0 to 31 and 127 are control codes, so they have no character to show.
  function character(n) {
    if (n > 127) return "not ASCII";
    if (n < 32 || n === 127) return "control";
    return n === 32 ? "space" : String.fromCharCode(n);
  }

  function update() {
    var total = bits.reduce(function (sum, bit) {
      return sum + (bit.getAttribute("aria-pressed") === "true" ? Number(bit.dataset.worth) : 0);
    }, 0);
    var name = character(total);
    den.textContent = total;
    hex.textContent = (total < 16 ? "0" : "") + total.toString(16).toUpperCase();
    chr.textContent = name;
    chr.classList.toggle("is-word", name.length > 1);
  }

  bits.forEach(function (bit) {
    bit.addEventListener("click", function () {
      var on = bit.getAttribute("aria-pressed") !== "true";
      bit.setAttribute("aria-pressed", String(on));
      bit.querySelector(".bit-digit").textContent = on ? "1" : "0";
      update();
    });
  });
})();
