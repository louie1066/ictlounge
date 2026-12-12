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

  function setUp(root) {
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
