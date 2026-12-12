/* Base64 (content/tools/base64.html).
   Encodes text into Base64 text, or decodes Base64 back into text.
   Text is turned into bytes with UTF-8 first, so letters from other languages and emoji survive a round trip. */
(function () {
  "use strict";

  var BASE64 = /^[A-Za-z0-9+/]*={0,2}$/;

  function encode(text) {
    var bytes = new TextEncoder().encode(text);   // text to UTF-8 bytes
    var binary = "";
    bytes.forEach(function (b) { binary += String.fromCharCode(b); });
    return btoa(binary);                          // bytes to Base64 characters
  }

  // Returns { text } or { error } for Base64 that cannot be read.
  function decode(code) {
    var clean = code.replace(/\s+/g, "");
    if (!BASE64.test(clean) || clean.length % 4 === 1) {
      return { error: "This is not valid Base64. Base64 uses only letters A to Z and a to z, digits 0 to 9, + and /." };
    }
    while (clean.length % 4 !== 0) { clean += "="; }   // add any missing padding
    var binary;
    try { binary = atob(clean); } catch (err) { return { error: "This is not valid Base64." }; }
    var bytes = new Uint8Array(binary.length);
    for (var i = 0; i < binary.length; i++) { bytes[i] = binary.charCodeAt(i); }
    try {
      return { text: new TextDecoder("utf-8", { fatal: true }).decode(bytes) };   // bytes back to text
    } catch (err) {
      return { error: "The code decodes to bytes that are not text in UTF-8, so it cannot be shown as text." };
    }
  }

  function setUp(root) {
    var mode = root.querySelector("[data-mode]");
    var input = root.querySelector("[data-input]");
    var inputLabel = root.querySelector("[data-input-label]");
    var outputLabel = root.querySelector("[data-output-label]");
    var output = root.querySelector("[data-output]");
    var message = root.querySelector("[data-message]");
    var note = root.querySelector("[data-note]");
    var reset = root.querySelector("[data-reset]");

    function update() {
      message.textContent = "";
      message.classList.remove("nt-error");
      note.textContent = "";
      output.value = "";
      var decoding = mode.value === "decode";
      inputLabel.textContent = decoding ? "Type the Base64 code" : "Type your text";
      outputLabel.textContent = decoding ? "Text" : "Base64 code";
      input.placeholder = decoding ? "SGk=" : "Hi";

      if (input.value.trim() === "") {
        message.textContent = decoding ? "Type a Base64 code to decode it." : "Type some text to encode it.";
        return;
      }

      if (decoding) {
        var d = decode(input.value);
        if (d.error) {
          message.textContent = d.error;
          message.classList.add("nt-error");
          return;
        }
        output.value = d.text;
      } else {
        output.value = encode(input.value);
        note.textContent = "Base64 makes text longer: about one third bigger than the original.";
      }
    }

    mode.addEventListener("change", update);
    input.addEventListener("input", update);
    reset.addEventListener("click", function () {
      mode.value = "encode";
      input.value = "";
      update();
      input.focus();
    });
    update();
  }

  document.querySelectorAll("[data-base64]").forEach(function (root) {
    root.hidden = false;
    setUp(root);
  });
})();
