/* Caesar Cipher (content/tools/caesar-cipher.html).
   Shifts each letter of A to Z by the same number of places, to code a message,
   or by the opposite amount, to decode it. Other characters are left as they are. */
(function () {
  "use strict";

  // Move each letter by "shift" places, wrapping from Z back to A.
  // Capitals stay capitals and small letters stay small. Negative shifts move back.
  function shiftText(text, shift) {
    return text.replace(/[A-Za-z]/g, function (ch) {
      var base = ch >= "a" ? 97 : 65;          // code of "a" or "A"
      var position = ch.charCodeAt(0) - base;  // 0 for A, 25 for Z
      var moved = ((position + shift) % 26 + 26) % 26;  // keeps the answer between 0 and 25
      return String.fromCharCode(base + moved);
    });
  }

  // Draw the alphabet twice, plain on top and coded below, in two halves (A to M and N to Z) so it fits a phone.
  // Letters that appear in the message are highlighted, so you can see which letter becomes which.
  function drawAlphabet(box, shift, decoding, message) {
    var used = {};
    message.toUpperCase().replace(/[A-Z]/g, function (ch) { used[ch] = true; return ch; });
    var move = decoding ? -shift : shift;
    var A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    var top = decoding ? "Coded" : "Plain", bottom = decoding ? "Plain" : "Coded";
    box.innerHTML = "";
    [0, 13].forEach(function (start) {
      var grid = document.createElement("div");
      grid.className = "cc-grid";
      function row(label, cls, getter) {
        var l = document.createElement("span");
        l.className = "cc-label";
        l.textContent = label;
        grid.appendChild(l);
        for (var i = start; i < start + 13; i++) {
          var c = document.createElement("span");
          c.className = "cc-cell " + cls;
          var from = A[i];                                   // the letter in the message
          var to = A[((i + move) % 26 + 26) % 26];           // the letter it turns into
          c.textContent = getter(from, to);
          if (used[from]) { c.classList.add("cc-used"); }
          grid.appendChild(c);
        }
      }
      row(top, "cc-top", function (from) { return from; });
      row("", "cc-arrow", function () { return "\u2193"; });
      row(bottom, "cc-bottom", function (from, to) { return to; });
      box.appendChild(grid);
    });
  }

  function setUp(root) {
    var alphabet = root.querySelector("[data-alphabet]");
    var mode = root.querySelector("[data-mode]");
    var shiftBox = root.querySelector("[data-shift]");
    var input = root.querySelector("[data-input]");
    var output = root.querySelector("[data-output]");
    var message = root.querySelector("[data-message]");
    var note = root.querySelector("[data-note]");
    var reset = root.querySelector("[data-reset]");

    function update() {
      message.textContent = "";
      message.classList.remove("nt-error");
      note.textContent = "";
      output.value = "";
      alphabet.innerHTML = "";

      var typed = shiftBox.value.trim();
      if (!/^\d+$/.test(typed) || Number(typed) < 1 || Number(typed) > 25) {
        message.textContent = "Type a whole number from 1 to 25 for the shift.";
        message.classList.add("nt-error");
        return;
      }
      if (input.value === "") {
        message.textContent = "Type a message to change it.";
        return;
      }

      var shift = Number(typed);
      var decoding = mode.value === "decode";
      output.value = shiftText(input.value, decoding ? -shift : shift);
      drawAlphabet(alphabet, shift, decoding, input.value);
      note.textContent = decoding
        ? "Each letter was moved " + shift + " places back along the alphabet."
        : "Each letter is moved " + shift + " places forward along the alphabet.";
    }

    mode.addEventListener("change", update);
    shiftBox.addEventListener("input", update);
    input.addEventListener("input", update);
    reset.addEventListener("click", function () {
      mode.value = "encode";
      shiftBox.value = "3";
      input.value = "";
      update();
      input.focus();
    });
    update();
  }

  document.querySelectorAll("[data-caesar]").forEach(function (root) {
    root.hidden = false;
    setUp(root);
  });
})();
