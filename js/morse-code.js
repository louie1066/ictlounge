/* Morse Code (content/tools/morse-code.html).
   Changes text into Morse code (dots and dashes) and back again.
   Letters in a code are separated by a space, and words by " / ". */
(function () {
  "use strict";

  // The International Morse code table: each character and its code.
  var CODES = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "'": ".----.", "!": "-.-.--",
    "/": "-..-.", "(": "-.--.", ")": "-.--.-", "&": ".-...", ":": "---...",
    ";": "-.-.-.", "=": "-...-", "+": ".-.-.", "-": "-....-"
  };

  // The same table turned round, so a code can be looked up to find its character.
  var LETTERS = {};
  Object.keys(CODES).forEach(function (ch) { LETTERS[CODES[ch]] = ch; });

  // Change text into Morse code. Returns the code and a list of characters that have no code.
  function encode(text) {
    var words = text.toUpperCase().split(/\s+/).filter(function (w) { return w !== ""; });
    var missing = [];
    var codeWords = words.map(function (word) {
      var letters = [];
      word.split("").forEach(function (ch) {
        if (CODES.hasOwnProperty(ch)) { letters.push(CODES[ch]); }
        else if (missing.indexOf(ch) === -1) { missing.push(ch); }
      });
      return letters.join(" ");
    }).filter(function (w) { return w !== ""; });
    return { result: codeWords.join(" / "), missing: missing };
  }

  // Change Morse code into text. A "/" starts a new word. Returns the text and any unknown codes.
  function decode(code) {
    var tokens = code.trim().split(/\s+/).filter(function (t) { return t !== ""; });
    var unknown = [];
    var out = "";
    tokens.forEach(function (token) {
      if (token === "/") { out += " "; return; }
      if (LETTERS.hasOwnProperty(token)) { out += LETTERS[token]; }
      else if (unknown.indexOf(token) === -1) { unknown.push(token); }
    });
    return { result: out.replace(/ +/g, " ").trim(), unknown: unknown };
  }

  // Build the chart of characters and codes from the table above.
  function buildChart(container) {
    var wrap = document.createElement("div");
    wrap.className = "table-wrap";
    var table = document.createElement("table");
    table.className = "lesson-table nt-table";
    var head = document.createElement("thead");
    head.innerHTML = "<tr><th>Character</th><th>Morse code</th></tr>";
    table.appendChild(head);
    var body = document.createElement("tbody");
    Object.keys(CODES).forEach(function (ch) {
      var tr = document.createElement("tr");
      var th = document.createElement("th");
      th.scope = "row";
      th.textContent = ch;
      var td = document.createElement("td");
      td.textContent = CODES[ch];
      tr.appendChild(th);
      tr.appendChild(td);
      body.appendChild(tr);
    });
    table.appendChild(body);
    wrap.appendChild(table);
    container.appendChild(wrap);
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
      inputLabel.textContent = decoding ? "Type the Morse code" : "Type your text";
      outputLabel.textContent = decoding ? "Text" : "Morse code";
      input.placeholder = decoding ? "... --- ..." : "SOS";

      if (input.value.trim() === "") {
        message.textContent = decoding ? "Type some Morse code to change it." : "Type some text to change it.";
        return;
      }

      if (decoding) {
        var d = decode(input.value);
        if (d.unknown.length > 0) {
          message.textContent = "These codes are not Morse code and were left out: " + d.unknown.join(", ") + ".";
          message.classList.add("nt-error");
        }
        output.value = d.result;
      } else {
        var e = encode(input.value);
        if (e.missing.length > 0) {
          message.textContent = "These characters have no Morse code and were left out: " + e.missing.join(", ") + ".";
          message.classList.add("nt-error");
        }
        output.value = e.result;
        note.textContent = "Letters are separated by a space, and words by a /.";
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

  document.querySelectorAll("[data-morse]").forEach(function (root) {
    root.hidden = false;
    var chart = root.parentNode.querySelector("[data-chart]");
    if (chart) { buildChart(chart); }
    setUp(root);
  });
})();
