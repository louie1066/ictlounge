/* Interactive bit tables (.lesson-table--bits): each 0 or 1 in the bottom row becomes a button.
   Pressing it flips the bit, and the line under the table shows the place values added up and the denary result.
   Without JavaScript the table stays a normal table. */
(function () {
  "use strict";

  function setUp(table) {
    var cells = Array.prototype.slice.call(table.querySelectorAll("tbody td"));
    var headRows = table.querySelectorAll("thead tr");
    var values = Array.prototype.map.call(headRows[headRows.length - 1].children, function (th) {
      return parseInt(th.textContent, 10);
    });
    var start = cells.map(function (td) { return td.textContent.trim(); });
    var buttons = [];

    var out = document.createElement("div");
    out.className = "bits-readout";
    var text = document.createElement("p");
    text.className = "bits-sum";
    text.setAttribute("aria-live", "polite");
    var reset = document.createElement("button");
    reset.type = "button";
    reset.className = "bits-reset";
    reset.textContent = "Reset";
    var hint = document.createElement("p");
    hint.className = "bits-hint";
    hint.textContent = "Try it: press a 0 or a 1 to flip it and see the denary number change.";
    out.appendChild(hint);
    out.appendChild(text);
    out.appendChild(reset);

    cells.forEach(function (td, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "bit-toggle";
      b.textContent = start[i];
      b.addEventListener("click", function () {
        b.textContent = b.textContent === "1" ? "0" : "1";
        update();
      });
      td.textContent = "";
      td.appendChild(b);
      buttons.push(b);
    });

    reset.addEventListener("click", function () {
      buttons.forEach(function (b, i) { b.textContent = start[i]; });
      update();
    });

    function update() {
      var sum = 0, parts = [], bits = "";
      buttons.forEach(function (b, i) {
        var on = b.textContent === "1";
        bits += on ? "1" : "0";
        b.setAttribute("aria-label", "Place value " + values[i] + ", bit is " + (on ? 1 : 0) + ". Press to flip.");
        b.classList.toggle("is-on", on);
        if (on) { sum += values[i]; parts.push(values[i]); }
      });
      var grouped = bits.replace(/(.{4})(?=.)/g, "$1 ");
      text.innerHTML = "";
      var strong = document.createElement("strong");
      strong.textContent = grouped + " = " + sum;
      text.appendChild(strong);
      text.appendChild(document.createTextNode(parts.length ? " (" + parts.join(" + ") + ")" : " (no columns are on)"));
    }

    update();
    var wrap = table.closest(".table-frame") || table.closest(".table-wrap") || table;
    wrap.parentNode.insertBefore(out, wrap.nextSibling);
  }

  Array.prototype.forEach.call(document.querySelectorAll(".lesson-table--bits"), setUp);
})();
