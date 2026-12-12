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

  // Play Morse code as beeps. A dot is 1 unit long and a dash is 3. Each unit is 80 ms.
  // Gaps: 1 unit between the beeps of a letter, 3 between letters and 7 between words (a "/").
  var audio = null, stopTimer = 0;
  function playMorse(code, onDone) {
    var AudioCtx = window.AudioContext || window.webkitAudioContext;
    if (!AudioCtx) { return null; }
    if (!audio) { audio = new AudioCtx(); }
    if (audio.state === "suspended") { audio.resume(); }
    var unit = 0.08, t = audio.currentTime + 0.1;
    var gain = audio.createGain();
    gain.gain.value = 0;
    gain.connect(audio.destination);
    var osc = audio.createOscillator();
    osc.frequency.value = 600;
    osc.connect(gain);
    code.split("").forEach(function (ch, i, all) {
      if (ch === "." || ch === "-") {
        var length = (ch === "." ? 1 : 3) * unit;
        gain.gain.setValueAtTime(0.4, t);          // beep on (the tiny ramp stops clicking)
        gain.gain.setValueAtTime(0.4, t + length - 0.005);
        gain.gain.linearRampToValueAtTime(0, t + length);
        t += length + unit;                        // the beep, then 1 unit of silence
      } else if (ch === " " && all[i - 1] !== "/" && all[i + 1] !== "/") {
        t += 2 * unit;                             // a letter gap is 3 units: 1 already added, 2 more
      } else if (ch === "/") {
        t += 6 * unit;                             // 1 unit after the last beep + 6 = a 7 unit word gap
      }
    });
    osc.start();
    osc.stop(t + 0.1);
    osc.onended = onDone;
    return osc;
  }

  function setUp(root) {
    var playButton = root.querySelector("[data-play]");
    var playing = null;
    function stop() {
      if (playing) { try { playing.onended = null; playing.stop(); } catch (err) { /* already stopped */ } }
      playing = null;
      playButton.textContent = "Play the sound";
    }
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

    playButton.addEventListener("click", function () {
      if (playing) { stop(); return; }
      // The Morse code is the result when coding text, and the typed text when decoding.
      var code = (mode.value === "decode" ? input.value : output.value).trim();
      if (!/[.\-]/.test(code)) {
        message.textContent = "Type something first, so there is Morse code to play.";
        return;
      }
      playing = playMorse(code, stop);
      if (!playing) {
        message.textContent = "Your browser cannot play sound here.";
        message.classList.add("nt-error");
        return;
      }
      playButton.textContent = "Stop the sound";
    });
    mode.addEventListener("change", function () { stop(); });
    input.addEventListener("input", stop);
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
