/* Character code explorer (Character Sets lesson). A box marked data-charcodes gets a text box; for each
   character typed, a table row shows the character, its code in denary, hex and binary, and whether ASCII has it.
   Codes 0 to 127 are standard ASCII, 128 to 255 extended ASCII; anything above is marked "Unicode only".
   Without JavaScript the box shows a short note (in the HTML) instead. */
(function () {
  "use strict";

  function pad(s, n) { while (s.length < n) { s = "0" + s; } return s; }
  function nibbles(s) { return s.replace(/(.{4})(?=.)/g, "$1 "); }

  function rowFor(ch) {
    var n = ch.codePointAt(0);
    var tr = document.createElement("tr");
    var shown = ch === " " ? "(space)" : ch;
    var ascii = n < 128;
    var extended = n < 256;
    var bits = n < 256 ? pad(n.toString(2), 8) : n.toString(2);
    var bitsLen = Math.ceil(bits.length / 4) * 4;
    var cells = [shown, String(n), n.toString(16).toUpperCase(), nibbles(pad(bits, bitsLen)),
                 ascii ? "ASCII" : extended ? "Extended ASCII" : "Unicode"];
    cells.forEach(function (text, i) {
      var td = document.createElement("td");
      if (i === 3) {
        var span = document.createElement("span");
        span.className = "bits-nowrap";
        span.textContent = text;
        td.appendChild(span);
      } else {
        td.textContent = text;
      }
      if (i === 4 && !extended) { td.className = "charcodes-unicode"; }
      tr.appendChild(td);
    });
    return tr;
  }

  function setUp(box) {
    var start = box.getAttribute("data-start") || "Go!";
    var id = "charcodes-" + Math.random().toString(36).slice(2, 8);
    box.innerHTML = "";

    var label = document.createElement("label");
    label.setAttribute("for", id);
    label.className = "charcodes-label";
    label.textContent = "Type some text (up to 12 characters):";

    var input = document.createElement("input");
    input.type = "text";
    input.id = id;
    input.className = "charcodes-input";
    input.maxLength = 24; // an emoji counts as two here, so allow room; the table shows the first 12 characters
    input.value = start;
    input.setAttribute("autocomplete", "off");
    input.setAttribute("spellcheck", "false");

    var wrap = document.createElement("div");
    wrap.className = "table-wrap";
    var table = document.createElement("table");
    table.className = "lesson-table charcodes-table";
    table.innerHTML = "<thead><tr><th>Character</th><th>Denary</th><th>Hex</th><th>Binary</th><th>Smallest set</th></tr></thead>";
    var body = document.createElement("tbody");
    body.setAttribute("aria-live", "polite");
    table.appendChild(body);
    wrap.appendChild(table);

    var note = document.createElement("p");
    note.className = "charcodes-note";

    var reset = document.createElement("button");
    reset.type = "button";
    reset.className = "bits-reset";
    reset.textContent = "Reset";

    function update() {
      var chars = Array.from(input.value).slice(0, 12);
      body.innerHTML = "";
      chars.forEach(function (ch) { body.appendChild(rowFor(ch)); });
      var uni = chars.some(function (ch) { return ch.codePointAt(0) > 255; });
      var ext = chars.some(function (ch) { return ch.codePointAt(0) > 127; });
      note.textContent = chars.length === 0 ? "Type something to see its codes." :
        chars.length + " character" + (chars.length === 1 ? "" : "s") +
        (uni ? ". Some characters are not in ASCII, so this text needs Unicode." :
         ext ? ". Some characters are only in extended ASCII, which is not the same on every computer, so Unicode is safer." :
               ". Every character is in ASCII, so this text needs " + chars.length + " byte" +
               (chars.length === 1 ? "" : "s") + " in extended ASCII.");
    }

    input.addEventListener("input", update);
    reset.addEventListener("click", function () { input.value = start; update(); input.focus(); });

    var row = document.createElement("div");
    row.className = "charcodes-row";
    row.appendChild(input);
    row.appendChild(reset);
    box.appendChild(label);
    box.appendChild(row);
    box.appendChild(wrap);
    box.appendChild(note);
    update();
  }

  document.querySelectorAll("[data-charcodes]").forEach(setUp);
})();
