/* Activity "keys": type lines, with a drawn UK keyboard that lights the next key.
   cfg: {lab:"keys", lines:[text...], keyboard:true}. Acts type{text} (all that is in the box for this line) and enter{}.
   State: line, typed, done. Capitals and punctuation count. init and acts use no DOM. */
(function () {
  "use strict";
  var G = typeof window !== "undefined" ? window : globalThis;
  var Lab = G.PcLab;

  function clean(text) {   // phone keyboards like to change quotes and spaces
    return String(text === undefined || text === null ? "" : text).replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/\u00a0/g, " ").replace(/[\r\n]/g, "");
  }
  function good(typed, want) { var i = 0; while (i < typed.length && i < want.length && typed[i] === want[i]) { i++; } return i; }

  /* Each row: [small label or plain character, shifted character, width, id] */
  function chars(plain, shifted) { return plain.split("").map(function (c, i) { return [c, shifted[i], 1, c]; }); }
  var ROWS = [
    chars("`1234567890-=", "¬!\"£$%^&*()_+").concat([["⌫ Back", "", 2, "back"]]),
    [["Tab", "", 1.5, "tab"]].concat(chars("qwertyuiop[]", "QWERTYUIOP{}"), [["", "", 1.5, "gap"]]),
    [["Caps", "", 1.75, "caps"]].concat(chars("asdfghjkl;'#", "ASDFGHJKL:@~"), [["Enter", "", 1.25, "enter"]]),
    [["Shift", "", 1.25, "lshift"]].concat(chars("\\zxcvbnm,./", "|ZXCVBNM<>?"), [["Shift", "", 2.75, "rshift"]]),
    [["", "", 4, "gapl"], ["Space", "", 7, "space"], ["", "", 4, "gapr"]]
  ];
  var LEFT = "`1234¬!\"£$qwertQWERTasdfgASDFGzxcvbZXCVB\\|%5";
  function keyFor(c) {
    if (c === " ") { return { id: "space", shift: false }; }
    var i, k, key;
    for (i = 0; i < ROWS.length; i++) {
      for (k = 0; k < ROWS[i].length; k++) {
        key = ROWS[i][k];
        if (key[3].length === 1 && key[0] === c) { return { id: key[3], shift: false }; }
        if (key[3].length === 1 && key[1] === c) { return { id: key[3], shift: LEFT.indexOf(c) >= 0 ? "rshift" : "lshift" }; }
      }
    }
    return null;
  }
  function next(s, cfg) {   // what to press now: {keys:[ids], text}
    if (s.done) { return { keys: [], text: "You have typed every line. Well done." }; }
    var want = cfg.lines[s.line], n = good(s.typed, want);
    if (n < s.typed.length) { return { keys: ["back"], text: "Something is not quite right. Press Backspace to remove it." }; }
    if (n === want.length) { return { keys: ["enter"], text: "Press Enter to end the line." }; }
    var c = want[n], key = keyFor(c);
    if (!key) { return { keys: [], text: "Next: " + c }; }
    var name = c === " " ? "the Space bar" : /[A-Z]/.test(c) ? "Shift and " + c : key.shift ? "Shift and " + key.id.toUpperCase() + " (for " + c + ")" : c.toUpperCase();
    return { keys: key.shift ? [key.shift, key.id] : [key.id], text: "Next key: " + name };
  }

  function draw(box, ui) {
    var d = box.labKeys = { keys: {} };
    d.top = ui.el("p", "lab-count");
    d.want = ui.el("p", "lab-line");
    d.want.setAttribute("aria-hidden", "true");
    var form = ui.el("form", "lab-form"), label = ui.el("label", "lab-label"), input = ui.el("input", "lab-input");
    d.label = ui.el("span", "lab-sr");
    input.type = "text";
    [["autocapitalize", "off"], ["autocomplete", "off"], ["autocorrect", "off"], ["spellcheck", "false"], ["enterkeyhint", "enter"]].forEach(function (a) { input.setAttribute(a[0], a[1]); });
    input.placeholder = "Type here";
    label.appendChild(d.label); label.appendChild(input);
    var enter = ui.button("lab-enter", "Enter ↵");
    enter.type = "submit";
    form.appendChild(label); form.appendChild(enter);
    input.addEventListener("input", function () { if (!ui.s.done) { ui.act("type", { text: input.value }); } });
    form.addEventListener("submit", function (e) { e.preventDefault(); if (!ui.s.done) { ui.act("enter", {}); input.focus(); } });
    d.input = input; d.enter = enter;
    d.hint = ui.el("p", "lab-ask");
    box.appendChild(d.top); box.appendChild(d.want); box.appendChild(form); box.appendChild(d.hint);
    if (ui.cfg.keyboard !== false) {
      var board = ui.el("div", "lab-board");
      board.setAttribute("aria-hidden", "true");
      ROWS.forEach(function (row) {
        var r = ui.el("div", "lab-row");
        row.forEach(function (key) {
          var k = ui.el("span", "lab-key" + (key[3].length > 1 ? " lab-key--wide" : "") + (/^gap/.test(key[3]) ? " lab-key--gap" : ""));
          k.style.flexGrow = key[2]; k.style.flexBasis = "0";
          k.setAttribute("data-key", key[3]);
          if (key[3].length === 1) {
            var letter = /[a-z]/.test(key[0]);
            if (!letter) { k.appendChild(ui.el("small", "", key[1])); }
            k.appendChild(ui.el("b", "", letter ? key[1] : key[0]));
          } else { k.textContent = key[0]; }
          d.keys[key[3]] = k;
          r.appendChild(k);
        });
        board.appendChild(r);
      });
      box.appendChild(board);
    }
  }

  function update(box, ui) {
    var d = box.labKeys, s = ui.s, lines = ui.cfg.lines, want = s.done ? lines[lines.length - 1] : lines[s.line], typed = s.done ? want : s.typed;
    d.top.textContent = s.done ? "All lines finished" : "Line " + (s.line + 1) + " of " + lines.length;
    d.label.textContent = "Type this line: " + want;
    d.want.textContent = "";
    var word = null, i;
    for (i = 0; i < want.length; i++) {   // words stay whole when a long line wraps
      var cls = i < typed.length ? (typed[i] === want[i] ? "is-good" : "is-wrong") : i === typed.length && !s.done ? "is-next" : "";
      var c = ui.el("span", "lab-ch " + cls, want[i]);
      if (want[i] === " ") { d.want.appendChild(c); word = null; continue; }
      if (!word) { word = ui.el("span", "lab-word"); d.want.appendChild(word); }
      word.appendChild(c);
    }
    if (d.input.value !== s.typed && clean(d.input.value) !== s.typed) { d.input.value = s.typed; }
    d.input.readOnly = s.done;
    d.enter.disabled = s.done;
    var n = next(s, ui.cfg);
    d.input.classList.toggle("is-wrong", n.keys[0] === "back");
    d.hint.textContent = n.text;
    Object.keys(d.keys).forEach(function (id) { d.keys[id].classList.toggle("is-next", n.keys.indexOf(id) >= 0); });
  }

  Lab.add("keys", {
    init: function (cfg) { return { line: 0, typed: "", done: !(cfg.lines || []).length }; },
    acts: {
      type: function (s, args) {
        if (s.done) { Lab.no("You have typed every line."); }
        var text = clean(args.text), last = s.log[s.log.length - 1];
        if (text.length > 200) { Lab.no("That is too long for this line."); }
        if (last && last[0] === "type") { s.log.pop(); }   // one entry for each line is enough to keep
        s.typed = text;
      },
      enter: function (s, args, cfg) {
        if (s.done) { Lab.no("You have typed every line."); }
        var want = cfg.lines[s.line];
        if (s.typed !== want) {
          Lab.no(good(s.typed, want) === s.typed.length ? "The line is not finished yet. Keep typing." : "Not quite the same yet. Press Backspace and fix it. Capitals and punctuation count.");
        }
        s.line += 1;
        s.typed = "";
        s.done = s.line === cfg.lines.length;
        return s.done ? "Well done. You typed every line." : "Good. Now the next line.";
      }
    },
    draw: draw,
    update: update
  });
}());
