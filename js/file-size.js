/* File Size Calculator (content/tools/file-size-calculator.html).
   Type a size, choose its unit and whether each step is 1000 or 1024 times the one before.
   The table shows the same size in bits, bytes, KB, MB, GB and TB. It updates as you type. */
(function () {
  "use strict";

  var UNITS = ["Bytes (B)", "Kilobytes (KB)", "Megabytes (MB)", "Gigabytes (GB)", "Terabytes (TB)"];

  function setUp(root) {
    var value = root.querySelector("[data-value]");
    var unit = root.querySelector("[data-unit]");
    var step = root.querySelector("[data-step]");
    var message = root.querySelector("[data-message]");
    var resultsWrap = root.querySelector("[data-results-wrap]");
    var results = root.querySelector("[data-results]");
    var note = root.querySelector("[data-note]");
    var reset = root.querySelector("[data-reset]");

    function format(n) {
      return n.toLocaleString("en-GB", { maximumFractionDigits: 6 });
    }

    function update() {
      message.textContent = "";
      message.classList.remove("nt-error");
      resultsWrap.hidden = true;
      note.textContent = "";
      var text = value.value.trim();
      if (text === "") { message.textContent = "Type a size to convert it."; return; }
      var size = Number(text);
      if (!isFinite(size) || size < 0) {
        message.textContent = "Type a size of 0 or more, using only numbers and a full stop.";
        message.classList.add("nt-error");
        return;
      }
      var k = parseInt(step.value, 10);
      var index = parseInt(unit.value, 10);
      var bytes = size * Math.pow(k, index);
      results.innerHTML = "";
      var rows = [["Bits", bytes * 8]];
      UNITS.forEach(function (name, i) { rows.push([name, bytes / Math.pow(k, i)]); });
      rows.forEach(function (row) {
        var tr = document.createElement("tr");
        var th = document.createElement("th");
        th.scope = "row";
        th.textContent = row[0];
        var td = document.createElement("td");
        td.textContent = format(row[1]);
        tr.appendChild(th);
        tr.appendChild(td);
        results.appendChild(tr);
      });
      resultsWrap.hidden = false;
      note.textContent = k === 1024
        ? "Each step is 1024 times the one before, as computers count memory and file sizes."
        : "Each step is 1000 times the one before, as storage sellers label drives.";
    }

    value.addEventListener("input", update);
    unit.addEventListener("change", update);
    step.addEventListener("change", update);
    reset.addEventListener("click", function () {
      value.value = "";
      unit.value = "0";
      step.value = "1000";
      update();
      value.focus();
    });
    update();
  }

  document.querySelectorAll("[data-filesize]").forEach(function (root) {
    if (typeof Number === "undefined") { return; }
    root.hidden = false;
    setUp(root);
  });
})();
