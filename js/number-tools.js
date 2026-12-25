/* Number tools (Tools menu): three converters that run in the visitor's browser. Nothing is sent anywhere.
   A box marked data-numtool="base"  is the Number Base Converter (binary, denary, hex, octal and any base from 2 to 36),
   data-numtool="twos"  is the Two's Complement Converter (4, 8, 12 or 16 bits),
   data-numtool="text"  is the Text to Binary, ASCII and Hex converter (both directions).
   Each box starts hidden; this script shows it, so without JavaScript only the <noscript> note is seen. */
(function () {
  "use strict";

  var DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
  var MINUS = "−"; // a proper minus sign for display

  /* ---------- small helpers ---------- */

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) { node.className = cls; }
    if (text !== undefined) { node.textContent = text; }
    return node;
  }

  function pad(s, n) { while (s.length < n) { s = "0" + s; } return s; }

  // 11010110 -> "1101 0110" (groups of four, counted from the right)
  function group4(s) {
    var out = [];
    for (var i = s.length; i > 0; i -= 4) { out.unshift(s.slice(Math.max(0, i - 4), i)); }
    return out.join(" ");
  }

  function signed(n) { return n < 0 ? MINUS + Math.abs(n) : String(n); }

  // A table built with textContent only. cells can be strings or nodes; the first column can be a row heading.
  function makeTable(headers, rows, cls, rowHeads) {
    var wrap = el("div", "table-wrap");
    var table = el("table", "lesson-table nt-table" + (cls ? " " + cls : ""));
    if (headers) {
      var thead = el("thead");
      var hr = el("tr");
      headers.forEach(function (h) { hr.appendChild(el("th", "", h)); });
      thead.appendChild(hr);
      table.appendChild(thead);
    }
    var tbody = el("tbody");
    rows.forEach(function (cells) {
      var tr = el("tr");
      cells.forEach(function (c, i) {
        var cell = el(rowHeads && i === 0 ? "th" : "td");
        if (rowHeads && i === 0) { cell.setAttribute("scope", "row"); }
        if (typeof c === "string") { cell.textContent = c; } else if (c) { cell.appendChild(c); }
        tr.appendChild(cell);
      });
      tbody.appendChild(tr);
    });
    table.appendChild(tbody);
    wrap.appendChild(table);
    return wrap;
  }

  function copyButton(getText) {
    var btn = el("button", "pdf-small", "Copy");
    btn.type = "button";
    btn.addEventListener("click", function () {
      var text = getText();
      function done(ok) {
        btn.textContent = ok ? "Copied" : "Press Ctrl+C";
        setTimeout(function () { btn.textContent = "Copy"; }, 1500);
      }
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
      } else {
        var area = el("textarea");
        area.value = text;
        area.setAttribute("readonly", "");
        area.style.position = "fixed";
        area.style.opacity = "0";
        document.body.appendChild(area);
        area.select();
        var ok = false;
        try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
        document.body.removeChild(area);
        done(ok);
      }
    });
    return btn;
  }

  // Tap buttons for the first few options of a menu. "More" shows the menu itself for the rest.
  function chips(select, main) {
    var options = Array.from(select.options);
    var group = el("div", "nt-chips");
    group.setAttribute("role", "group");
    group.setAttribute("aria-label", select.labels[0].textContent);
    var open = false;
    function chip(text, press) {
      var btn = el("button", "nt-chip", text);
      btn.type = "button";
      btn.addEventListener("click", press);
      group.appendChild(btn);
      return btn;
    }
    var buttons = options.slice(0, main).map(function (o) {
      return chip(o.textContent, function () {
        open = false;
        select.value = o.value;
        select.dispatchEvent(new Event("change"));
      });
    });
    var more = options.length > main ? chip("More…", function () { open = !open; sync(); if (open) { select.focus(); } }) : null;
    function sync(close) {
      if (close === true) { open = false; }
      var extra = true;
      buttons.forEach(function (b, i) {
        var on = select.value === options[i].value;
        if (on) { extra = false; }
        b.setAttribute("aria-pressed", String(on));
      });
      if (more) { more.setAttribute("aria-pressed", String(extra)); more.setAttribute("aria-expanded", String(open || extra)); }
      select.hidden = !(more && (open || extra));
    }
    select.parentNode.insertBefore(group, select);
    sync();
    return sync;
  }

  // Buttons that fill the tool with a ready-made example.
  function examples(box, list, use) {
    list.forEach(function (item) {
      var btn = el("button", "nt-chip", item[0]);
      btn.type = "button";
      btn.addEventListener("click", function () { use(item); });
      box.appendChild(btn);
    });
  }

  // "Test yourself": random questions between binary, denary and hex, with a score.
  function setUpPractice(root) {
    var question = root.querySelector("[data-question]");
    var answer = root.querySelector("[data-answer]");
    var feedback = root.querySelector("[data-feedback]");
    var score = root.querySelector("[data-score]");
    var PAIRS = [[2, 10], [10, 2], [16, 10], [10, 16], [2, 16], [16, 2]];
    var value, bases, done, right = 0, asked = 0;
    function show(n, b) { var t = n.toString(b).toUpperCase(); return b === 2 ? group4(pad(t, 8)) : t; }
    function next() {
      bases = PAIRS[Math.floor(Math.random() * PAIRS.length)];
      value = 1 + Math.floor(Math.random() * 255);
      done = false;
      question.textContent = "Convert " + show(value, bases[0]) + " from " + baseName(bases[0]) + " into " + baseName(bases[1]) + ".";
      answer.value = "";
      feedback.textContent = "";
    }
    function check() {
      var parsed = parseNumber(answer.value, bases[1]);
      if (parsed.empty || done) { return; }
      if (parsed.error) { feedback.textContent = parsed.error; return; }
      var ok = parsed.value === BigInt(value);
      done = true;
      asked++;
      if (ok) { right++; }
      feedback.textContent = ok ? "Correct!" : "Not quite. The answer is " + show(value, bases[1]) + ".";
      score.textContent = "Score: " + right + " out of " + asked;
    }
    root.querySelector("[data-check]").addEventListener("click", check);
    root.querySelector("[data-next]").addEventListener("click", function () { next(); answer.focus(); });
    answer.addEventListener("keydown", function (e) { if (e.key === "Enter") { check(); } });
    next();
  }

  // A colour square followed by its hex code. hex is six hexadecimal digits.
  // With onPick, the square opens the colour picker and passes back the six digits chosen.
  function swatch(hex, onPick) {
    var box = el("span", "nt-swatch");
    var square;
    if (onPick) {
      square = el("input", "nt-square nt-pick");
      square.type = "color";
      square.value = "#" + hex.toLowerCase();
      square.setAttribute("aria-label", "Pick a different colour");
      square.addEventListener("change", function () { onPick(square.value.slice(1)); });
    } else {
      square = el("span", "nt-square");
      square.style.backgroundColor = "#" + hex;
      square.setAttribute("aria-hidden", "true");
    }
    box.appendChild(square);
    box.appendChild(el("span", "nt-code", "#" + hex));
    return box;
  }

  /* ---------- Number Base Converter ---------- */

  var NAMES = { 2: "binary", 8: "octal", 10: "denary", 16: "hexadecimal" };
  function baseName(b) { return NAMES[b] || "base " + b; }
  function allowedDigits(b) { return b <= 10 ? "0 to " + (b - 1) : "0 to 9 and A to " + DIGITS.charAt(b - 1); }

  function power(base, n) {
    var result = BigInt(1);
    var b = BigInt(base);
    for (var i = 0; i < n; i++) { result *= b; }
    return result;
  }

  // Reads the typed number in the given base. Returns {empty}, {error} or {value (BigInt), digits (array of numbers)}.
  function parseNumber(raw, base) {
    var s = raw.toUpperCase().replace(/[\s_,]/g, "");
    if (!s) { return { empty: true }; }
    if (s.charAt(0) === "-" || s.charAt(0) === MINUS) {
      return { error: "This tool works with whole numbers from 0 upwards. For negative numbers, use the Two’s Complement Converter." };
    }
    if (s.indexOf(".") >= 0) { return { error: "This tool works with whole numbers only, so please leave out the decimal point." }; }
    var prefix = { 2: "0B", 8: "0O", 16: "0X" }[base];
    if (prefix && s.indexOf(prefix) === 0 && s.length > 2) { s = s.slice(2); }
    if (s.length > 64) { return { error: "That number has more than 64 digits. Please use a shorter number." }; }
    var value = BigInt(0);
    var digits = [];
    for (var i = 0; i < s.length; i++) {
      var d = DIGITS.indexOf(s.charAt(i));
      if (d < 0 || d >= base) {
        return { error: "“" + s.charAt(i) + "” is not a " + baseName(base) + " digit. " +
          (NAMES[base] ? NAMES[base].charAt(0).toUpperCase() + NAMES[base].slice(1) : "Base " + base) + " uses the digits " + allowedDigits(base) + "." };
      }
      digits.push(d);
      value = value * BigInt(base) + BigInt(d);
    }
    return { value: value, digits: digits };
  }

  // The number read as ASCII: each group of 8 bits is one character.
  function asciiOf(value) {
    var bits = value.toString(2);
    bits = pad(bits, Math.ceil(bits.length / 8) * 8);
    var codes = bits.match(/.{8}/g).map(function (b) { return parseInt(b, 2); });
    function printable(n) { return n >= 32 && n <= 126; }
    if (codes.length === 1 && !printable(codes[0])) {
      return { shown: codes[0] > 127 ? "Not ASCII (codes go from 0 to 127)" : "Control code (nothing to show)", text: "" };
    }
    var text = codes.map(function (n) { return printable(n) ? String.fromCharCode(n) : "·"; }).join("");
    return { shown: codes.length === 1 && codes[0] === 32 ? "(space)" : text, text: codes.some(printable) ? text : "" };
  }

  function setUpBase(root) {
    var input = root.querySelector("[data-input]");
    var from = root.querySelector("[data-from]");
    var customWrap = root.querySelector("[data-custom-wrap]");
    var custom = root.querySelector("[data-custom]");
    var to = root.querySelector("[data-to]");
    var output = root.querySelector("[data-output]");
    var outCopy = root.querySelector("[data-output-copy]");
    var swapButton = root.querySelector("[data-swap]");
    var message = root.querySelector("[data-message]");
    var resultsWrap = root.querySelector("[data-results-wrap]");
    var results = root.querySelector("[data-results]");
    var note = root.querySelector("[data-note]");
    var working = root.querySelector("[data-working]");
    var target = root.querySelector("[data-target]");
    var steps = root.querySelector("[data-steps]");
    var reset = root.querySelector("[data-reset]");
    var bitsBox = root.querySelector("[data-bits]");
    var syncFrom = chips(from, 5);
    var syncTo = chips(to, 5);
    var shownValue = 0;
    var places = [128, 64, 32, 16, 8, 4, 2, 1];

    // Eight switches that show the number as a byte. Flipping one changes the number.
    var switches = places.map(function (place, i) {
      var cell = el("div", "nt-bitcell" + (i === 4 ? " nt-nibble" : ""));
      var btn = el("button", "bit-toggle", "0");
      btn.type = "button";
      btn.addEventListener("click", function () {
        var base = from.value === "custom" ? baseFrom(custom) || 10 : parseInt(from.value, 10);
        input.value = (shownValue ^ place).toString(base).toUpperCase();
        update();
      });
      cell.appendChild(el("span", "nt-bitlabel", String(place)));
      cell.appendChild(btn);
      bitsBox.querySelector("[data-bitrow]").appendChild(cell);
      return btn;
    });

    function drawSwitches(value) {
      bitsBox.hidden = value > 255;
      shownValue = bitsBox.hidden ? 0 : Number(value);
      switches.forEach(function (btn, i) {
        var on = (shownValue & places[i]) !== 0;
        btn.textContent = on ? "1" : "0";
        btn.classList.toggle("is-on", on);
        btn.setAttribute("aria-label", "Bit worth " + places[i]);
        btn.setAttribute("aria-pressed", String(on));
      });
    }

    function baseFrom(field) {
      var b = parseInt(field.value, 10);
      return b >= 2 && b <= 36 ? b : 0;
    }

    function fillTargets(extraBase, base) {
      var options = [[2, "Binary"], [16, "Hexadecimal"], [8, "Octal"]];
      if (extraBase && !NAMES[extraBase]) { options.push([extraBase, "Base " + extraBase]); }
      var keep = parseInt(target.value, 10);
      var allowed = options.map(function (o) { return o[0]; });
      if (allowed.indexOf(keep) < 0) { keep = base === 2 ? 16 : 2; }
      target.innerHTML = "";
      options.forEach(function (o) {
        var opt = el("option", "", o[1]);
        opt.value = String(o[0]);
        target.appendChild(opt);
      });
      target.value = String(keep);
    }

    function stepTitle(n, text) { return el("p", "nt-step-title", "Step " + n + ": " + text); }

    function renderSteps(value, digits, base, tb) {
      steps.innerHTML = "";
      var n = 0;
      if (base !== 10) {
        steps.appendChild(stepTitle(++n, "change the " + baseName(base) + " number into denary"));
        if (digits.length > 24) {
          steps.appendChild(el("p", "", "This number has " + digits.length + " digits, which is too many to lay out here. Multiply each digit by its place value and add the answers."));
        } else {
          var rows = [];
          var terms = [];
          digits.forEach(function (d, i) {
            var pos = digits.length - 1 - i;
            var place = power(base, pos);
            var product = place * BigInt(d);
            rows.push([d > 9 ? DIGITS.charAt(d) + " (" + d + ")" : String(d), place.toString(), product.toString()]);
            terms.push(product.toString());
          });
          steps.appendChild(makeTable(["Digit", "Place value", "Digit × place value"], rows, "nt-steps-table"));
          steps.appendChild(el("p", "nt-total", "Add them up: " + terms.join(" + ") + " = " + value.toString()));
        }
      }
      if (tb === base) {
        steps.appendChild(el("p", "nt-hint", "The number is already in " + baseName(tb) + ", so there is nothing more to change."));
        return;
      }
      steps.appendChild(stepTitle(++n, "change the denary number " + value.toString() + " into " + baseName(tb)));
      if (value === BigInt(0)) {
        steps.appendChild(el("p", "", "Zero is written 0 in every number system."));
        return;
      }
      var q = value;
      var big = BigInt(tb);
      var divRows = [];
      while (q > BigInt(0) && divRows.length <= 40) {
        var r = Number(q % big);
        var next = q / big;
        divRows.push([q.toString() + " ÷ " + tb, next.toString(), r > 9 ? r + " (" + DIGITS.charAt(r) + ")" : String(r)]);
        q = next;
      }
      if (q > BigInt(0)) {
        steps.appendChild(el("p", "", "This number needs more than 40 divisions, which is too many to lay out here. Keep dividing by " + tb + " and write down each remainder."));
        return;
      }
      steps.appendChild(el("p", "nt-hint", "Divide by " + tb + " again and again until the answer is 0. Write down each remainder."));
      steps.appendChild(makeTable(["Division", "Answer", "Remainder"], divRows, "nt-steps-table"));
      steps.appendChild(el("p", "nt-total", "Read the remainders from the bottom to the top: " + value.toString(tb).toUpperCase()));
    }

    function update() {
      customWrap.hidden = from.value !== "custom";
      var base = from.value === "custom" ? baseFrom(custom) : parseInt(from.value, 10);
      var toBase = to.value === "ascii" ? 0 : parseInt(to.value, 10);
      var extraBase = toBase && !NAMES[toBase] ? toBase : 0;
      syncFrom();
      syncTo();
      drawSwitches(0);
      output.value = "";
      outCopy.innerHTML = "";
      swapButton.disabled = !toBase;
      message.textContent = "";
      message.classList.remove("nt-error");
      resultsWrap.hidden = true;
      working.hidden = true;
      note.textContent = "";
      if (!base) { message.textContent = "Type a base from 2 to 36 for the number."; message.classList.add("nt-error"); return; }
      var parsed = parseNumber(input.value, base);
      if (parsed.empty) { message.textContent = "Type a number to convert it."; return; }
      if (parsed.error) { message.textContent = parsed.error; message.classList.add("nt-error"); return; }

      var value = parsed.value;
      drawSwitches(value);
      results.innerHTML = "";
      var list = [["Binary", 2], ["Full binary", 2, true], ["Denary", 10], ["Hexadecimal", 16], ["Octal", 8]];
      if (extraBase && !NAMES[extraBase]) { list.push(["Base " + extraBase, extraBase]); }
      list.forEach(function (item) {
        var text = value.toString(item[1]).toUpperCase();
        if (item[2]) { text = pad(text, Math.ceil(text.length / 8) * 8); }   // full bytes, with leading 0s
        var shown = el("span", item[1] === 2 ? "bits-nowrap nt-code" : "nt-code", item[1] === 2 ? group4(text) : text);
        var tr = el("tr");
        var th = el("th", "", item[0]);
        th.setAttribute("scope", "row");
        var td = el("td");
        td.appendChild(shown);
        var tdCopy = el("td", "nt-copy-cell");
        tdCopy.appendChild(copyButton(function () { return text; }));
        tr.appendChild(th);
        tr.appendChild(td);
        tr.appendChild(tdCopy);
        results.appendChild(tr);
      });
      var ascii = asciiOf(value);
      var asciiRow = el("tr");
      var asciiHead = el("th", "", "ASCII text");
      asciiHead.setAttribute("scope", "row");
      var asciiCell = el("td");
      asciiCell.appendChild(el("span", "nt-code", ascii.shown));
      var asciiCopyCell = el("td", "nt-copy-cell");
      if (ascii.text) { asciiCopyCell.appendChild(copyButton(function () { return ascii.text; })); }
      asciiRow.appendChild(asciiHead);
      asciiRow.appendChild(asciiCell);
      asciiRow.appendChild(asciiCopyCell);
      results.appendChild(asciiRow);
      if (value <= BigInt(0xFFFFFF)) {
        var hex = pad(value.toString(16).toUpperCase(), 6);
        var colourRow = el("tr");
        var colourHead = el("th", "", "Hex colour");
        colourHead.setAttribute("scope", "row");
        var colourCell = el("td");
        colourCell.appendChild(swatch(hex, function (picked) {
          var picking = from.value === "custom" ? baseFrom(custom) : parseInt(from.value, 10);
          input.value = BigInt("0x" + picked).toString(picking).toUpperCase();
          update();
          results.querySelector(".nt-pick").focus();
        }));
        var colourCopy = el("td", "nt-copy-cell");
        colourCopy.appendChild(copyButton(function () { return "#" + hex; }));
        colourRow.appendChild(colourHead);
        colourRow.appendChild(colourCell);
        colourRow.appendChild(colourCopy);
        results.appendChild(colourRow);
      }
      resultsWrap.hidden = false;

      var answer = toBase ? value.toString(toBase).toUpperCase() : ascii.shown;
      output.value = answer;
      if (toBase || ascii.text) { outCopy.appendChild(copyButton(function () { return toBase ? answer : ascii.text; })); }

      var bitCount = value.toString(2).length;
      var hexCount = value.toString(16).length;
      var bytes = Math.ceil(bitCount / 8);
      note.textContent = "In binary this number needs " + bitCount + " bit" + (bitCount === 1 ? "" : "s") + ", so it fits in " + bytes +
        " byte" + (bytes === 1 ? "" : "s") + ". In hexadecimal it needs " + hexCount + " digit" + (hexCount === 1 ? "" : "s") + ".";

      fillTargets(extraBase, base);
      renderSteps(value, parsed.digits, base, parseInt(target.value, 10));
      working.hidden = false;
    }

    input.addEventListener("input", update);
    from.addEventListener("change", update);
    custom.addEventListener("input", update);
    to.addEventListener("change", function () {
      update();
      if (to.value !== "ascii" && to.value !== "10" && !working.hidden) { target.value = to.value; update(); }
    });
    examples(root.querySelector("[data-examples]"), [["42"], ["156"], ["255"], ["18537"]], function (item) {
      from.value = "10";
      input.value = item[0];
      update();
    });
    setUpPractice(root.querySelector("[data-practice]"));
    swapButton.addEventListener("click", function () {
      var oldFrom = from.value === "custom" ? String(baseFrom(custom) || 10) : from.value;
      var answer = output.value;
      var newFrom = to.value;
      if (NAMES[newFrom]) { from.value = newFrom; } else { from.value = "custom"; custom.value = newFrom; }
      to.value = oldFrom;
      if (answer) { input.value = answer; }
      update();
    });
    target.addEventListener("change", function () {
      // Only the working changes, so run the whole update (it reads the target again).
      update();
    });
    reset.addEventListener("click", function () {
      input.value = "";
      from.value = "10";
      to.value = "2";
      syncTo(true);
      update();
      input.focus();
    });
    update();
  }

  /* ---------- Two's Complement Converter ---------- */

  function setUpTwos(root) {
    var width = root.querySelector("[data-width]");
    var denIn = root.querySelector("[data-denary]");
    var denMsg = root.querySelector("[data-denary-message]");
    var denOut = root.querySelector("[data-denary-out]");
    var bitRow = root.querySelector("[data-bitrow]");
    var binIn = root.querySelector("[data-binary]");
    var binMsg = root.querySelector("[data-binary-message]");
    var binOut = root.querySelector("[data-binary-out]");
    var rangeNote = root.querySelector("[data-range]");
    var bits = [];

    function wd() { return parseInt(width.value, 10); }

    // Place values, left to right: the first one is negative. For 8 bits: -128, 64, 32, ... 1.
    function placeValues(n) {
      var out = [];
      for (var i = 0; i < n; i++) { out.push((i === 0 ? -1 : 1) * Math.pow(2, n - 1 - i)); }
      return out;
    }

    function valueOf(bs) {
      var pv = placeValues(bs.length);
      var total = 0;
      bs.forEach(function (b, i) { if (b === 1) { total += pv[i]; } });
      return total;
    }

    function placeTable(bs) {
      var pv = placeValues(bs.length);
      var wrap = makeTable(null, [], "nt-places");
      var tbody = wrap.querySelector("tbody");
      var labels = [["Place value", pv.map(signed)], ["Bit", bs.map(String)],
        ["Value used", bs.map(function (b, i) { return signed(b === 1 ? pv[i] : 0); })]];
      labels.forEach(function (row) {
        var tr = el("tr");
        var th = el("th", "", row[0]);
        th.setAttribute("scope", "row");
        tr.appendChild(th);
        row[1].forEach(function (text, i) {
          var td = el("td", i > 0 && i % 4 === 0 ? "nt-nibble" : "", text);
          if (row[0] === "Bit" && i === 0) { td.className += " nt-signbit"; }
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
      return wrap;
    }

    function sumLine(bs) {
      var pv = placeValues(bs.length);
      var parts = [];
      bs.forEach(function (b, i) { if (b === 1) { parts.push(signed(pv[i])); } });
      return (parts.length ? parts.join(" + ") : "0") + " = " + signed(valueOf(bs));
    }

    function bitsOf(n, w) {
      return n >= 0 ? pad(n.toString(2), w) : pad((Math.pow(2, w) + n).toString(2), w);
    }

    function fillRange() {
      var w = wd();
      var half = Math.pow(2, w - 1);
      rangeNote.textContent = w + " bits can store whole numbers from " + MINUS + half + " to " + (half - 1) + ". That is " + Math.pow(2, w) + " different numbers.";
    }

    function updateDenary() {
      denOut.innerHTML = "";
      denMsg.textContent = "";
      denMsg.classList.remove("nt-error");
      var raw = denIn.value.replace(/\s/g, "").replace(MINUS, "-");
      if (!raw) { return; }
      if (!/^[+-]?\d{1,6}$/.test(raw)) {
        denMsg.textContent = "Type a whole number, such as 38 or -38.";
        denMsg.classList.add("nt-error");
        return;
      }
      var n = parseInt(raw, 10);
      var w = wd();
      var half = Math.pow(2, w - 1);
      if (n < -half || n > half - 1) {
        denMsg.textContent = signed(n) + " is outside the range " + MINUS + half + " to " + (half - 1) + ", so it cannot be stored in " + w + " bits. It would overflow.";
        denMsg.classList.add("nt-error");
        return;
      }
      var result = bitsOf(n, w);
      var line = el("p", "nt-answer");
      line.appendChild(document.createTextNode(signed(n) + " in " + w + "-bit two’s complement is "));
      line.appendChild(el("strong", "nt-code bits-nowrap", group4(result)));
      line.appendChild(document.createTextNode(" "));
      line.appendChild(copyButton(function () { return result; }));
      denOut.appendChild(line);

      var list = el("ol", "nt-list");
      if (n >= 0) {
        list.appendChild(el("li", "", "Write " + n + " in binary using " + w + " bits: " + group4(result) + "."));
        list.appendChild(el("li", "", "The left-most bit is the sign bit. It is 0, so the number is positive (or zero). Nothing else changes."));
      } else {
        var abs = bitsOf(-n, w);
        var flipped = abs.replace(/[01]/g, function (c) { return c === "0" ? "1" : "0"; });
        list.appendChild(el("li", "", "Ignore the minus sign and write " + (-n) + " in " + w + "-bit binary: " + group4(abs) + "."));
        list.appendChild(el("li", "", "Flip every bit (0 becomes 1 and 1 becomes 0): " + group4(flipped) + "."));
        list.appendChild(el("li", "", "Add 1: " + group4(result) + ". The left-most bit is 1, so the number is negative."));
      }
      denOut.appendChild(list);
      var bs = result.split("").map(Number);
      denOut.appendChild(el("p", "nt-hint", "Check it with place values. The left-most bit counts as a negative number."));
      denOut.appendChild(placeTable(bs));
      denOut.appendChild(el("p", "nt-total", "Add them up: " + sumLine(bs)));
    }

    function drawBits() {
      bitRow.innerHTML = "";
      var pv = placeValues(bits.length);
      bits.forEach(function (b, i) {
        var cell = el("div", "nt-bitcell" + (i > 0 && i % 4 === 0 ? " nt-nibble" : ""));
        cell.appendChild(el("span", "nt-bitlabel", signed(pv[i])));
        var btn = el("button", "bit-toggle" + (b === 1 ? " is-on" : ""), String(b));
        btn.type = "button";
        btn.setAttribute("aria-label", "Bit worth " + signed(pv[i]) + ", currently " + b + ". Press to change it.");
        btn.addEventListener("click", function () {
          bits[i] = bits[i] === 1 ? 0 : 1;
          binIn.value = group4(bits.join(""));
          drawBits();
          updateBinary(true);
        });
        cell.appendChild(btn);
        bitRow.appendChild(cell);
      });
    }

    function updateBinary(fromButtons) {
      binOut.innerHTML = "";
      binMsg.textContent = "";
      binMsg.classList.remove("nt-error");
      var w = wd();
      if (!fromButtons) {
        var raw = binIn.value.replace(/\s/g, "");
        if (/[^01]/.test(raw)) {
          binMsg.textContent = "Binary uses only the digits 0 and 1.";
          binMsg.classList.add("nt-error");
          return;
        }
        if (raw.length !== w) {
          binMsg.textContent = raw.length === 0 ? "" : "Type exactly " + w + " bits (you have typed " + raw.length + ").";
          if (raw.length) { binMsg.classList.add("nt-error"); }
          return;
        }
        bits = raw.split("").map(Number);
        drawBits();
      }
      var value = valueOf(bits);
      var unsigned = parseInt(bits.join(""), 2);
      var line = el("p", "nt-answer");
      line.appendChild(document.createTextNode(group4(bits.join("")) + " is "));
      line.appendChild(el("strong", "nt-code", signed(value)));
      line.appendChild(document.createTextNode(" in denary (two’s complement)."));
      binOut.appendChild(line);
      binOut.appendChild(el("p", "", bits[0] === 1
        ? "The left-most bit is 1, so the number is negative."
        : "The left-most bit is 0, so the number is positive (or zero)."));
      binOut.appendChild(placeTable(bits));
      binOut.appendChild(el("p", "nt-total", "Add them up: " + sumLine(bits)));
      binOut.appendChild(el("p", "nt-hint", "Read as an ordinary binary number with no sign, the same bits would be " + unsigned + "."));
    }

    function changeWidth() {
      var w = wd();
      fillRange();
      bits = [];
      for (var i = 0; i < w; i++) { bits.push(0); }
      binIn.value = group4(bits.join(""));
      binIn.maxLength = w + Math.ceil(w / 4);
      drawBits();
      updateBinary(true);
      updateDenary();
    }

    width.addEventListener("change", changeWidth);
    denIn.addEventListener("input", updateDenary);
    binIn.addEventListener("input", function () { updateBinary(false); });
    root.querySelector("[data-reset]").addEventListener("click", function () {
      width.value = "8";
      denIn.value = "-38";
      changeWidth();
      binIn.value = "1101 1010";
      updateBinary(false);
    });

    // Starting values: 8 bits, -38 and 1101 1010 (the same number).
    denIn.value = "-38";
    changeWidth();
    binIn.value = "1101 1010";
    updateBinary(false);
  }

  /* ---------- Text to Binary, ASCII and Hex ---------- */

  function codeSet(n) { return n < 128 ? "ASCII" : n < 256 ? "Extended ASCII" : "Unicode"; }

  function codeText(n, format) {
    if (format === "hex") { return pad(n.toString(16).toUpperCase(), n < 256 ? 2 : n < 65536 ? 4 : 6); }
    if (format === "denary") { return String(n); }
    return pad(n.toString(2), n < 256 ? 8 : n < 65536 ? 16 : 24);
  }

  function codesTable(chars) {
    var rows = chars.map(function (ch) {
      var n = ch.codePointAt(0);
      var shown = ch === " " ? "(space)" : n < 32 ? "(control)" : ch;
      var bin = el("span", "bits-nowrap", group4(codeText(n, "binary")));
      var set = el("span", n > 255 ? "charcodes-unicode" : "", codeSet(n));
      return [shown, String(n), codeText(n, "hex"), bin, set];
    });
    var wrap = makeTable(["Character", "Denary", "Hex", "Binary", "Smallest set"], rows, "charcodes-table");
    wrap.classList.add("charcodes");
    wrap.querySelectorAll("tbody tr td:first-child").forEach(function (td) { td.style.fontWeight = "700"; });
    return wrap;
  }

  function setUpText(root) {
    var from = root.querySelector("[data-from]");
    var to = root.querySelector("[data-to]");
    var input = root.querySelector("[data-input]");
    var output = root.querySelector("[data-output]");
    var inputLabel = root.querySelector("[data-input-label]");
    var outputLabel = root.querySelector("[data-output-label]");
    var outCopy = root.querySelector("[data-output-copy]");
    var delim = root.querySelector("[data-delim]");
    var delimWrap = root.querySelector("[data-delim-wrap]");
    var message = root.querySelector("[data-message]");
    var details = root.querySelector("[data-details]");
    var SHOW = 60;
    var SEPARATORS = { space: " ", comma: ",", commaspace: ", ", line: "\n", none: "" };
    var LABELS = { text: "Text", binary: "Binary", hex: "Hexadecimal", denary: "Denary" };
    var last = { from: from.value, to: to.value };
    var current = [];   // the characters now being converted
    var syncFrom = chips(from, 4);
    var syncTo = chips(to, 4);

    var VALID = {
      binary: { re: /^[01]{1,24}$/, say: "Binary codes use only 0 and 1.", base: 2 },
      hex: { re: /^(?:0X)?[0-9A-F]{1,6}$/, say: "Hex codes use 0 to 9 and A to F.", base: 16 },
      denary: { re: /^[0-9]{1,7}$/, say: "Denary codes use only the digits 0 to 9.", base: 10 }
    };

    // The typed codes as characters, or null (with a message) if one of them is not valid.
    function readCodes() {
      var kind = VALID[from.value];
      var tokens = input.value.trim().toUpperCase().split(/[\s,;]+/).filter(function (t) { return t; });
      // Codes typed as one long string are read in groups: 8 bits for binary, 2 digits for hex.
      if (from.value === "binary" && tokens.length === 1 && tokens[0].length > 8 && tokens[0].length % 8 === 0 && /^[01]+$/.test(tokens[0])) {
        tokens = tokens[0].match(/.{8}/g);
      }
      if (from.value === "hex" && tokens.length === 1 && tokens[0].length > 6 && tokens[0].length % 2 === 0 && /^[0-9A-F]+$/.test(tokens[0])) {
        tokens = tokens[0].match(/.{2}/g);
      }
      var chars = [];
      for (var i = 0; i < tokens.length; i++) {
        var t = tokens[i];
        if (!kind.re.test(t)) {
          message.textContent = "“" + t + "” is not a valid " + from.value + " code. " + kind.say;
          message.classList.add("nt-error");
          return null;
        }
        var n = parseInt(t.replace(/^0X/, ""), kind.base);
        if (n > 0x10FFFF || (n >= 0xD800 && n <= 0xDFFF)) {
          message.textContent = "“" + t + "” is not a Unicode character code (codes go up to 1114111, and 55296 to 57343 are not used).";
          message.classList.add("nt-error");
          return null;
        }
        chars.push(String.fromCodePoint(n));
      }
      return chars;
    }

    function codesOf(chars, format, separator) {
      return chars.map(function (ch) { return codeText(ch.codePointAt(0), format); }).join(separator);
    }

    function note(text) { details.appendChild(el("p", "nt-hint", text)); }

    function update() {
      syncFrom();
      syncTo();
      inputLabel.textContent = LABELS[from.value];
      outputLabel.textContent = LABELS[to.value];
      delimWrap.hidden = to.value === "text";
      input.maxLength = from.value === "text" ? 500 : 12500;
      output.value = "";
      outCopy.innerHTML = "";
      details.innerHTML = "";
      message.textContent = "";
      message.classList.remove("nt-error");
      current = (from.value === "text" ? Array.from(input.value) : readCodes()) || [];
      if (!current.length) { return; }

      var chars = current;
      var plain = chars.join("");
      if (to.value === "text") {
        output.value = chars.map(function (ch) {
          var n = ch.codePointAt(0);
          return (n < 32 && n !== 10 && n !== 9) || n === 127 ? "·" : ch;
        }).join("");
        if (output.value !== plain) { note("A dot stands for a control code, which has no character to show."); }
      } else {
        output.value = codesOf(chars, to.value, SEPARATORS[delim.value]);
      }
      var copied = to.value === "text" ? plain : output.value;
      outCopy.appendChild(copyButton(function () { return copied; }));
      outCopy.appendChild(downloadButton(copied));

      var uni = chars.some(function (ch) { return ch.codePointAt(0) > 255; });
      var ext = chars.some(function (ch) { return ch.codePointAt(0) > 127; });
      var bytes = chars.length;
      note(chars.length + " character" + (chars.length === 1 ? "" : "s") + ". " +
        (uni ? "Some characters are not in ASCII, so this text needs Unicode."
          : ext ? "Some characters are only in extended ASCII, so this text needs " + bytes + " byte" + (bytes === 1 ? "" : "s") + " (" + bytes * 8 + " bits)."
            : "Every character is in ASCII. With 8 bits for each character the text needs " + bytes + " byte" + (bytes === 1 ? "" : "s") + " (" + bytes * 8 + " bits)."));
      if (!ext) { details.appendChild(colourStrip(chars.slice(0, SHOW))); }
      details.appendChild(bitPicture(chars.slice(0, 12)));
      details.appendChild(codesTable(chars.slice(0, SHOW)));
      if (chars.length > SHOW) { note("The table shows the first " + SHOW + " characters. The result box has all of them."); }
    }

    // From and To cannot be the same, so picking one already in the other box exchanges them.
    function pick(changed, other, key) {
      if (changed.value === other.value) { other.value = last[key]; }
      last = { from: from.value, to: to.value };
      update();
    }

    from.addEventListener("change", function () { pick(from, to, "from"); });
    to.addEventListener("change", function () { pick(to, from, "to"); });
    input.addEventListener("input", update);
    delim.addEventListener("change", update);
    function downloadButton(text) {
      var btn = el("button", "pdf-small", "Save .txt");
      btn.type = "button";
      btn.addEventListener("click", function () {
        var link = el("a");
        link.href = URL.createObjectURL(new Blob([text], { type: "text/plain" }));
        link.download = "converted.txt";
        link.click();
        setTimeout(function () { URL.revokeObjectURL(link.href); }, 1000);
      });
      return btn;
    }

    // Three characters are three bytes: one each for red, green and blue. Spare bytes are 00.
    function colourStrip(chars) {
      var box = el("div");
      box.appendChild(el("p", "nt-step-title", "Your text as hex colours (3 characters make 1 colour)"));
      var list = el("div", "nt-colours");
      for (var i = 0; i < chars.length; i += 3) {
        var group = chars.slice(i, i + 3);
        var hex = group.map(function (ch) { return pad(ch.codePointAt(0).toString(16).toUpperCase(), 2); }).join("");
        while (hex.length < 6) { hex += "00"; }
        var item = swatch(hex);
        item.appendChild(el("span", "nt-colourtext", "“" + group.join("") + "”"));
        list.appendChild(item);
      }
      box.appendChild(list);
      return box;
    }

    // Each character drawn as a row of squares: filled for 1, empty for 0.
    function bitPicture(chars) {
      var box = el("div", "nt-picture");
      box.appendChild(el("p", "nt-step-title", "Bit picture (filled = 1)"));
      chars.forEach(function (ch) {
        var bits = pad(ch.codePointAt(0).toString(2), 8);
        var row = el("div", "nt-picrow");
        row.setAttribute("role", "img");
        row.setAttribute("aria-label", (ch === " " ? "space" : ch) + " is " + bits);
        row.appendChild(el("span", "nt-picchar", ch.trim() ? ch : "␣"));
        bits.split("").forEach(function (b, i) {
          row.appendChild(el("span", "nt-px" + (b === "1" ? " is-on" : "") + (i && (bits.length - i) % 4 === 0 ? " nt-gap" : "")));
        });
        box.appendChild(row);
      });
      return box;
    }

    examples(root.querySelector("[data-examples]"), [
      ["Hello World", "text", "binary", "Hello World"],
      ["ICT rocks!", "text", "hex", "ICT rocks!"],
      ["Secret message", "binary", "text", "01010111 01100101 01101100 01101100 00100000 01100100 01101111 01101110 01100101 00100001"]
    ], function (item) {
      from.value = item[1];
      to.value = item[2];
      last = { from: item[1], to: item[2] };
      input.value = item[3];
      update();
    });
    root.querySelector("[data-swap]").addEventListener("click", function () {
      var next = current.length ? (to.value === "text" ? current.join("") : codesOf(current, to.value, " ")) : input.value;
      var oldFrom = from.value;
      from.value = to.value;
      to.value = oldFrom;
      last = { from: from.value, to: to.value };
      input.value = next;
      update();
    });
    root.querySelector("[data-reset]").addEventListener("click", function () {
      from.value = "text";
      to.value = "binary";
      delim.value = "space";
      last = { from: "text", to: "binary" };
      input.value = "";
      update();
      input.focus();
    });
    input.value = "Go Team!";
    update();
  }

  /* ---------- start ---------- */

  var STARTERS = { base: setUpBase, twos: setUpTwos, text: setUpText };

  document.querySelectorAll("[data-numtool]").forEach(function (root) {
    var start = STARTERS[root.getAttribute("data-numtool")];
    if (!start) { return; }
    if (typeof BigInt === "undefined") {
      root.hidden = false;
      root.textContent = "This tool needs a newer browser. Please update your browser and reload the page.";
      return;
    }
    root.hidden = false;
    start(root);
  });
})();
