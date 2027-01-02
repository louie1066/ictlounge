/* Python Editor (Tools menu). Runs Python in the visitor's browser with Skulpt (js/vendor/skulpt.min.js); code is never uploaded.
   The box marked data-pyeditor starts hidden and this script shows it, so without JavaScript only the <noscript> note is seen.

   Parts of this file:
   1. Example programs and small helpers
   2. Syntax colouring for Python
   3. The code box: a transparent <textarea> over a coloured <pre> (same idea as js/code-editor.js), with auto-indent
   4. Output box: buffered printing and the inline input() box
   5. Running: loading Skulpt on first use, Run, Stop, the "still running" note, turtle drawing
   6. Friendly error help: plain-English explanations of Python's error messages
   7. Files and links: open and download .py, code inside a link
   8. Text size, full screen, saving in localStorage, Reset and start-up
   9. Trace table: runs the program one line at a time and shows each variable's value, like an IGCSE trace table */
(function () {
  "use strict";

  var root = document.querySelector("[data-pyeditor]");
  if (!root) { return; }

  // Folder of this script, so Skulpt can be loaded from js/vendor/ on the first Run (it is about 1 MB).
  var SCRIPT_BASE = (function () {
    var s = document.currentScript && document.currentScript.src;
    return s ? s.replace(/[^\/]*$/, "") : "../js/";
  }());

  /* ---------- 1. Example programs and helpers ---------- */

  var STARTER = [
    "# My first Python program",
    "name = input(\"What is your name? \")",
    "print(\"Hello,\", name + \"!\")",
    "",
    "age = int(input(\"How old are you? \"))",
    "print(\"Next year you will be\", age + 1)"
  ].join("\n");

  var EXAMPLES = [
    { id: "hello", label: "Input and output", file: "input_output.py", code: STARTER },
    { id: "grades", label: "If, elif and else: grades", file: "grades.py", code: [
      "mark = int(input(\"Enter a mark out of 100: \"))",
      "",
      "if mark >= 80:",
      "    grade = \"A\"",
      "elif mark >= 60:",
      "    grade = \"B\"",
      "elif mark >= 40:",
      "    grade = \"C\"",
      "else:",
      "    grade = \"U\"",
      "",
      "print(\"Your grade is\", grade)"
    ].join("\n") },
    { id: "times", label: "For loop: times table", file: "times_table.py", code: [
      "number = int(input(\"Which times table? \"))",
      "",
      "for count in range(1, 13):",
      "    answer = count * number",
      "    print(count, \"x\", number, \"=\", answer)"
    ].join("\n") },
    { id: "guess", label: "While loop: guess the number", file: "guess_the_number.py", code: [
      "import random",
      "",
      "secret = random.randint(1, 20)",
      "guess = 0",
      "tries = 0",
      "",
      "while guess != secret:",
      "    guess = int(input(\"Guess a number from 1 to 20: \"))",
      "    tries = tries + 1",
      "    if guess < secret:",
      "        print(\"Too low\")",
      "    elif guess > secret:",
      "        print(\"Too high\")",
      "",
      "print(\"Correct! You took\", tries, \"tries.\")"
    ].join("\n") },
    { id: "validate", label: "Validation: range check", file: "range_check.py", code: [
      "# Keep asking until the number is between 1 and 10",
      "number = int(input(\"Enter a number from 1 to 10: \"))",
      "",
      "while number < 1 or number > 10:",
      "    print(\"That is not between 1 and 10. Try again.\")",
      "    number = int(input(\"Enter a number from 1 to 10: \"))",
      "",
      "print(\"Thank you. You entered\", number)"
    ].join("\n") },
    { id: "totals", label: "Totalling, counting, maximum and average", file: "scores.py", code: [
      "scores = [45, 78, 62, 91, 55, 83]",
      "",
      "total = 0",
      "highest = scores[0]",
      "passed = 0",
      "",
      "for score in scores:",
      "    total = total + score",
      "    if score > highest:",
      "        highest = score",
      "    if score >= 50:",
      "        passed = passed + 1",
      "",
      "average = total / len(scores)",
      "print(\"Total:\", total)",
      "print(\"Highest:\", highest)",
      "print(\"Number who passed:\", passed)",
      "print(\"Average:\", round(average, 1))"
    ].join("\n") },
    { id: "strings", label: "Working with strings", file: "strings.py", code: [
      "word = input(\"Type a word: \")",
      "",
      "print(\"Length:\", len(word))",
      "print(\"Capitals:\", word.upper())",
      "print(\"First letter:\", word[0])",
      "print(\"Backwards:\", word[::-1])",
      "",
      "vowels = 0",
      "for letter in word.lower():",
      "    if letter in \"aeiou\":",
      "        vowels = vowels + 1",
      "print(\"Vowels:\", vowels)"
    ].join("\n") },
    { id: "functions", label: "Functions and procedures", file: "functions.py", code: [
      "# A procedure does a job. A function also sends a value back with return.",
      "def show_line(length):",
      "    print(\"-\" * length)",
      "",
      "def rectangle_area(width, height):",
      "    return width * height",
      "",
      "show_line(20)",
      "area = rectangle_area(6, 4)",
      "print(\"The area is\", area)",
      "show_line(20)"
    ].join("\n") },
    { id: "search", label: "Linear search", file: "linear_search.py", code: [
      "names = [\"Ana\", \"Ben\", \"Chen\", \"Dev\", \"Eva\"]",
      "target = input(\"Which name are you looking for? \")",
      "",
      "found = False",
      "position = 0",
      "while position < len(names) and not found:",
      "    if names[position] == target:",
      "        found = True",
      "    else:",
      "        position = position + 1",
      "",
      "if found:",
      "    print(target, \"is at position\", position)",
      "else:",
      "    print(target, \"is not in the list\")"
    ].join("\n") },
    { id: "bubble", label: "Bubble sort", file: "bubble_sort.py", code: [
      "numbers = [29, 4, 72, 15, 8, 51]",
      "print(\"Before:\", numbers)",
      "",
      "swapped = True",
      "last = len(numbers) - 1",
      "while swapped:",
      "    swapped = False",
      "    for i in range(last):",
      "        if numbers[i] > numbers[i + 1]:",
      "            temp = numbers[i]",
      "            numbers[i] = numbers[i + 1]",
      "            numbers[i + 1] = temp",
      "            swapped = True",
      "    last = last - 1",
      "",
      "print(\"After:\", numbers)"
    ].join("\n") },
    { id: "square", label: "Turtle: square and triangle", file: "turtle_shapes.py", code: [
      "import turtle",
      "",
      "t = turtle.Turtle()",
      "t.color(\"blue\")",
      "",
      "# A square: 4 sides, turn 90 degrees each time",
      "for side in range(4):",
      "    t.forward(100)",
      "    t.right(90)",
      "",
      "t.penup()",
      "t.goto(-150, 0)",
      "t.pendown()",
      "t.color(\"red\")",
      "",
      "# A triangle: 3 sides, turn 120 degrees each time",
      "for side in range(3):",
      "    t.forward(100)",
      "    t.left(120)"
    ].join("\n") },
    { id: "spiral", label: "Turtle: colour spiral", file: "turtle_spiral.py", code: [
      "import turtle",
      "",
      "screen = turtle.Screen()",
      "screen.bgcolor(\"black\")",
      "",
      "t = turtle.Turtle()",
      "t.speed(0)",
      "colours = [\"red\", \"orange\", \"yellow\", \"green\", \"cyan\", \"violet\"]",
      "",
      "for step in range(100):",
      "    t.color(colours[step % 6])",
      "    t.forward(step * 1.8)",
      "    t.left(61)",
      "",
      "t.hideturtle()"
    ].join("\n") }
  ];

  var STORE_KEY = "computelounge-python-editor-v1";
  var SIZES = [10, 12, 14, 16, 18, 20, 24, 28, 32];   // text sizes in px for A- and A+
  var OLD_SIZES = [14, 16, 18, 20, 24, 28, 32];       // the list before 10 and 12 were added: older saved code holds a position in this list
  var COARSE = window.matchMedia && window.matchMedia("(pointer: coarse)").matches;
  var MAX_OUTPUT = 200000;                     // characters kept in the output box
  var MAX_FILE = 500 * 1024;                   // largest .py file that can be opened
  var LONG_RUN_S = 10;                         // seconds of running before the "still running" note

  function $(selector) { return root.querySelector(selector); }

  function escapeHtml(text) {
    return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function span(cls, text) { return "<span class=\"ce-" + cls + "\">" + escapeHtml(text) + "</span>"; }

  var statusLine = $("[data-status]");
  var statusText = $("[data-status-text]");
  var restoreBtn = $("[data-restore]");
  function say(text, bad) {
    statusText.textContent = text;
    statusLine.classList.toggle("ce-bad", !!bad);
  }

  /* ---------- 2. Syntax colouring ---------- */

  var PY_KEYWORDS = "False|None|True|and|as|assert|async|await|break|class|continue|def|del|elif|else|except|finally|for|from|" +
    "global|if|import|in|is|lambda|nonlocal|not|or|pass|raise|return|try|while|with|yield";
  var PY_BUILTINS = "print|input|int|float|str|bool|len|range|list|dict|set|tuple|round|abs|min|max|sum|sorted|type|open|" +
    "enumerate|zip|chr|ord|bin|hex|isinstance|reversed|map|filter|any|all|pow|divmod";
  var PY_RE = new RegExp(
    "(#[^\\n]*)" +                                                                               // 1 comment
    "|((?:[rRbBfFuU]{1,2})?(?:\"\"\"[\\s\\S]*?(?:\"\"\"|$)|'''[\\s\\S]*?(?:'''|$)" +              // 2 string (triple quotes)
    "|\"(?:\\\\.|[^\"\\\\\\n])*\"?|'(?:\\\\.|[^'\\\\\\n])*'?))" +                                // ... or one line
    "|(\\b(?:" + PY_KEYWORDS + ")\\b)" +                                                         // 3 keyword
    "|(\\b(?:" + PY_BUILTINS + ")\\b(?=\\s*\\())" +                                              // 4 built-in function
    "|(\\b\\d+(?:\\.\\d+)?(?:[eE][+-]?\\d+)?\\b)" +                                              // 5 number
    "|(\\b[A-Za-z_][\\w]*(?=\\s*\\())", "g");                                                    // 6 function call or def

  function colourPython(text) {
    var out = "", last = 0, m;
    PY_RE.lastIndex = 0;
    while ((m = PY_RE.exec(text)) !== null) {
      if (m[0] === "") { PY_RE.lastIndex++; continue; }
      out += escapeHtml(text.slice(last, m.index));
      var cls = m[1] ? "com" : m[2] ? "str" : m[3] ? "kw" : m[4] ? "tag" : m[5] ? "num" : m[6] ? "fn" : "";
      out += cls ? span(cls, m[0]) : escapeHtml(m[0]);
      last = m.index + m[0].length;
    }
    return out + escapeHtml(text.slice(last));
  }

  /* ---------- 3. The code box ---------- */

  var panel = $("[data-panel]");
  var gutter = document.createElement("pre");
  gutter.className = "ce-gutter";
  gutter.setAttribute("aria-hidden", "true");
  var wrap = document.createElement("div");
  wrap.className = "ce-codewrap";
  var pre = document.createElement("pre");
  pre.className = "ce-highlight";
  pre.setAttribute("aria-hidden", "true");
  var area = document.createElement("textarea");
  area.className = "ce-area";
  area.setAttribute("aria-label", "Python code");
  area.setAttribute("aria-describedby", "py-keynote");
  area.setAttribute("wrap", "off");
  area.setAttribute("spellcheck", "false");
  area.setAttribute("autocomplete", "off");
  area.setAttribute("autocapitalize", "off");
  area.setAttribute("autocorrect", "off");
  var measure = document.createElement("div");   // invisible copy of the text, used to count how many rows each line takes when Wrap is on
  measure.className = "ce-measure";
  measure.setAttribute("aria-hidden", "true");
  wrap.appendChild(pre);
  wrap.appendChild(area);
  wrap.appendChild(measure);
  panel.appendChild(gutter);
  panel.appendChild(wrap);

  var errorLine = 0;        // line number marked in red in the gutter (0 = none)
  var traceLine = 0;        // line about to run while tracing, marked in yellow (0 = none)
  var traceBar = document.createElement("div");   // yellow bar behind the line about to run
  traceBar.className = "py-tracebar";
  traceBar.hidden = true;
  wrap.insertBefore(traceBar, area);
  var escapeArmed = false;  // true after Esc, so the next Tab leaves the box
  var wrapOn = true;        // Wrap: on/off (set at start-up)
  var rowStart = [];        // rowStart[i] = how many rows of text come before line i + 1 (the same as i when Wrap is off)
  var rowCount = [];        // rowCount[i] = how many rows line i + 1 takes (1 unless Wrap is on and the line is long)

  // With Wrap on, a long line takes more than one row, so its number is followed by empty rows. The invisible copy (.ce-measure) gets the
  // same font and the same width as the text inside the typing box, and each line's height is read from it. The coloured copy gets a right
  // padding that matches the typing box's scroll bar, so both wrap at exactly the same place.
  function measureRows(lines) {
    var cs = window.getComputedStyle(area), i;
    var padLeft = parseFloat(cs.paddingLeft) || 0, padRight = parseFloat(cs.paddingRight) || 0;
    var width = area.clientWidth - padLeft - padRight;
    rowStart = []; rowCount = [];
    if (!wrapOn || width <= 0) {   // Wrap off, or the box is hidden: one row per line
      pre.style.paddingRight = "";
      for (i = 0; i < lines.length; i++) { rowStart.push(i); rowCount.push(1); }
      return;
    }
    pre.style.paddingRight = (wrap.clientWidth - area.clientWidth + padRight) + "px";
    var row = parseFloat(cs.lineHeight) || 20, html = "", total = 0;
    measure.style.width = width + "px";
    measure.style.fontFamily = cs.fontFamily; measure.style.fontSize = cs.fontSize; measure.style.lineHeight = cs.lineHeight;
    measure.style.letterSpacing = cs.letterSpacing; measure.style.tabSize = cs.tabSize;
    for (i = 0; i < lines.length; i++) { html += "<div>" + (escapeHtml(lines[i]) || " ") + "</div>"; }
    measure.innerHTML = html;
    for (i = 0; i < lines.length; i++) {
      var rows = Math.max(1, Math.round(measure.children[i].offsetHeight / row));
      rowStart.push(total); rowCount.push(rows); total += rows;
    }
    measure.innerHTML = "";
  }

  function paint() {
    var text = area.value;
    pre.innerHTML = colourPython(text) + "\n";   // the extra line keeps the last empty line the same height as the textarea
    var lines = text.split("\n"), numbers = [];
    measureRows(lines);
    for (var i = 1; i <= lines.length; i++) {
      numbers.push(i === errorLine ? "<span class=\"py-errline\">" + i + "</span>" :
        i === traceLine ? "<span class=\"py-traceno\">" + i + "</span>" : String(i));
      for (var extra = rowCount[i - 1] - 1; extra > 0; extra--) { numbers.push(""); }
    }
    gutter.innerHTML = numbers.join("\n");
    syncScroll();
  }

  function syncScroll() {
    pre.scrollTop = area.scrollTop;
    pre.scrollLeft = area.scrollLeft;
    gutter.scrollTop = area.scrollTop;
    placeTraceBar();
  }

  // Types text at the cursor. insertText keeps Undo working; setRangeText is the fallback.
  function typeText(text) {
    var done = false;
    try { done = document.execCommand("insertText", false, text); } catch (e) { done = false; }
    if (!done) {
      area.setRangeText(text, area.selectionStart, area.selectionEnd, "end");
      area.dispatchEvent(new Event("input", { bubbles: true }));
    }
  }

  function currentLineStart() { return area.value.lastIndexOf("\n", area.selectionStart - 1) + 1; }

  function onKey(event) {
    if ((event.ctrlKey || event.metaKey) && event.key === "Enter") { event.preventDefault(); run(); return; }
    if (event.key === "Escape") { escapeArmed = true; return; }
    if (event.key === "Tab" && !event.ctrlKey && !event.altKey && !event.metaKey) {
      if (escapeArmed) { escapeArmed = false; return; }
      event.preventDefault();
      if (event.shiftKey) {
        // Shift+Tab takes up to four spaces off the start of the line
        var start = currentLineStart();
        var spaces = /^ {0,4}/.exec(area.value.slice(start))[0].length;
        if (spaces) {
          var keep = area.selectionStart;
          area.setSelectionRange(start, start + spaces);
          typeText("");
          area.setSelectionRange(Math.max(start, keep - spaces), Math.max(start, keep - spaces));
        }
      } else {
        typeText("    ");
      }
      return;
    }
    if (event.key === "Enter" && !event.shiftKey && !event.altKey && !event.ctrlKey && !event.metaKey && !event.isComposing) {
      // Enter keeps the indent of the line, and adds four spaces after a line that ends with a colon
      var lineStart = currentLineStart();
      var before = area.value.slice(lineStart, area.selectionStart);
      var indent = /^[ \t]*/.exec(before)[0];
      if (/:\s*(#.*)?$/.test(before)) { indent += "    "; }
      event.preventDefault();
      typeText("\n" + indent);
      return;
    }
    escapeArmed = false;
  }

  area.addEventListener("input", function () {
    if (errorLine) { errorLine = 0; }
    markRunNext(true);
    paint();
    saveSoon();
  });
  area.addEventListener("scroll", syncScroll);
  area.addEventListener("keydown", onKey);
  area.addEventListener("blur", function () { escapeArmed = false; });

  function setCode(code) {
    if (tracing && running) { stop(); }
    area.value = code;
    errorLine = 0;
    markRunNext(true);
    area.scrollTop = 0;
    paint();
    saveSoon();
  }

  // Selects line n in the code box and scrolls to it.
  function goToLine(n) {
    var lines = area.value.split("\n");
    n = Math.max(1, Math.min(n, lines.length));
    var start = 0;
    for (var i = 0; i < n - 1; i++) { start += lines[i].length + 1; }
    area.focus();
    area.setSelectionRange(start, start + lines[n - 1].length);
    var lineHeight = parseFloat(getComputedStyle(area).lineHeight) || 20;
    area.scrollTop = Math.max(0, ((rowStart[n - 1] || 0) - 2) * lineHeight);
    syncScroll();
  }

  /* ---------- 4. Output box ---------- */

  var consoleBox = $("[data-console]");
  var pending = "";
  var flushQueued = false;
  var totalChars = 0;

  function flush() {
    flushQueued = false;
    if (!pending) { return; }
    var node = document.createTextNode(pending);
    var inputBox = consoleBox.querySelector(".py-inwrap");
    consoleBox.insertBefore(node, inputBox);   // insertBefore(null) adds at the end
    totalChars += pending.length;
    pending = "";
    // Keep the box from growing without limit (a print inside an endless loop)
    while (totalChars > MAX_OUTPUT && consoleBox.firstChild && consoleBox.firstChild !== inputBox) {
      var first = consoleBox.firstChild;
      totalChars -= (first.textContent || "").length;
      consoleBox.removeChild(first);
    }
    consoleBox.scrollTop = consoleBox.scrollHeight;
  }

  function write(text, isEcho) {
    if (tracing && !isEcho) { trace.out += text; }
    pending += text;
    if (!flushQueued) { flushQueued = true; requestAnimationFrame(flush); }
  }

  function writeLine(text, cls) {
    flush();
    var line = document.createElement("span");
    line.className = cls;
    line.textContent = text;
    consoleBox.appendChild(line);
    totalChars += text.length;
    consoleBox.scrollTop = consoleBox.scrollHeight;
  }

  function clearConsole() {
    pending = "";
    totalChars = 0;
    consoleBox.textContent = "";
  }

  var inputWait = null;   // { reject } while input() is waiting

  // input(): shows the prompt, then a text box at the end of the output. Enter sends the answer.
  function askInput(prompt) {
    write(prompt == null ? "" : String(prompt));
    flush();
    return new Promise(function (resolve, reject) {
      var label = document.createElement("label");
      label.className = "py-inwrap";
      var hidden = document.createElement("span");
      hidden.className = "visually-hidden";
      hidden.textContent = "Type your answer, then press Enter";
      var box = document.createElement("input");
      box.type = "text";
      box.className = "py-in";
      box.setAttribute("autocomplete", "off");
      box.setAttribute("autocapitalize", "off");
      box.setAttribute("spellcheck", "false");
      label.appendChild(hidden);
      label.appendChild(box);
      consoleBox.appendChild(label);
      consoleBox.scrollTop = consoleBox.scrollHeight;
      waitStarted = Date.now();
      inputWait = { reject: function (e) { label.remove(); inputWait = null; reject(e); } };
      box.addEventListener("keydown", function (event) {
        if (event.key !== "Enter" || event.isComposing) { return; }
        event.preventDefault();
        var value = box.value;
        label.remove();
        inputWait = null;
        waitedMs += Date.now() - waitStarted;
        write(value + "\n", true);   // the typed answer is not output, so it stays out of the trace table
        flush();
        traceButtons();
        resolve(value);
      });
      traceButtons();
      say("Waiting for your answer in the output box.");
      // The answer box opens the phone keyboard, which covers the output. Once the keyboard has finished opening, scroll the box above it.
      // It runs again when the box is tapped (some phones only open the keyboard on a tap).
      var showBox = function () { consoleBox.scrollTop = consoleBox.scrollHeight; SR.revealAboveKeyboard(box); };
      box.addEventListener("focus", showBox);
      box.focus({ preventScroll: true });
      if (document.activeElement !== box) { showBox(); }
    });
  }

  /* ---------- 5. Running ---------- */

  var runBtn = $("[data-run]");
  var stopBtn = $("[data-stop]");
  var turtleBox = $("[data-turtlebox]");
  var turtleTarget = $("[data-turtle]");
  var helpBox = $("[data-help]");
  var helpText = $("[data-help-text]");
  var gotoBtn = $("[data-goto]");

  var running = false;
  var stopRequested = false;
  var runStarted = 0, waitStarted = 0, waitedMs = 0, longTimer = null;
  var skulptLoading = null;
  var STOP = { stopped: true };   // thrown to end a run when Stop is pressed
  var tracing = false;            // true while a program runs in trace mode

  function loadScript(src) {
    return new Promise(function (resolve, reject) {
      var s = document.createElement("script");
      s.src = src;
      s.onload = resolve;
      s.onerror = function () { reject(new Error("load")); };
      document.head.appendChild(s);
    });
  }

  function loadSkulpt() {
    if (window.Sk && window.Sk.builtinFiles) { return Promise.resolve(); }
    if (!skulptLoading) {
      skulptLoading = loadScript(SCRIPT_BASE + "vendor/skulpt.min.js")
        .then(function () { return loadScript(SCRIPT_BASE + "vendor/skulpt-stdlib.js"); })
        .catch(function (e) { skulptLoading = null; throw e; });
    }
    return skulptLoading;
  }

  function readModule(name) {
    if (window.Sk.builtinFiles === undefined || window.Sk.builtinFiles.files[name] === undefined) {
      throw "File not found: '" + name + "'";
    }
    return window.Sk.builtinFiles.files[name];
  }

  function usesTurtle(code) { return /^\s*(import\s+turtle|from\s+turtle\s+import)\b/m.test(code); }

  function setRunning(state) {
    running = state;
    runBtn.disabled = state;
    traceStartBtn.disabled = state;
    stopBtn.disabled = !state;
    root.classList.toggle("py--running", state);
    if (longTimer) { clearInterval(longTimer); longTimer = null; }
  }

  function resetTurtle() {
    var old = window.Sk && window.Sk.TurtleGraphics;
    if (old && typeof old.reset === "function") { try { old.reset(); } catch (e) { /* nothing to stop */ } }
    turtleTarget.textContent = "";
  }

  // Skulpt thinks that the drawing is always full size (400 x 400). When it is shown smaller or larger (phones, small windows, full screen),
  // this gives Skulpt the place of the mouse as it would be at full size, before Skulpt reads it.
  ["mousedown", "mouseup", "mousemove"].forEach(function (type) {
    turtleBox.addEventListener(type, function (event) {
      var box = turtleTarget.getBoundingClientRect(), left = box.left + turtleTarget.clientLeft, top = box.top + turtleTarget.clientTop;   // without the border
      var canvas = turtleTarget.querySelector("canvas") || { width: 400, height: 400 };   // no canvas yet: nothing has been drawn
      if (!turtleTarget.clientWidth || !turtleTarget.clientHeight) { return; }
      var x = left + (event.clientX - left) * canvas.width / turtleTarget.clientWidth;
      var y = top + (event.clientY - top) * canvas.height / turtleTarget.clientHeight;
      Object.defineProperty(event, "clientX", { value: x });
      Object.defineProperty(event, "clientY", { value: y });
    }, true);
  });

  // Skulpt stops the page from scrolling when a game key is pressed, but not while the key is held down. This does the same for a held key.
  var gameKeys = {};   // gameKeys[key] = true if the program uses this key
  turtleBox.addEventListener("keydown", function (event) {
    if (!event.repeat) { gameKeys[event.key] = event.defaultPrevented; }
    else if (gameKeys[event.key]) { event.preventDefault(); }
  });

  var eventError = null;   // a mistake in a function that a click, a key or a timer started, while the main program was still running

  // A mistake in a function that a click, a key or a timer started: shown like any other error. Only the first one of each run is shown.
  function watchEvents(code) {
    var current = true;
    stopWatching();
    stopWatching = function () { current = false; };
    window.Sk.uncaughtException = function (err) {
      if (!current || area.value !== code) { return; }   // from an earlier run, or the code has changed since
      current = false;
      if (!running) { showError(err, code); return; }
      eventError = err;                                  // end the main program first: startProgram() then shows this error
      stop();
    };
  }
  var stopWatching = function () {};

  // Run is orange (the next button to press) until the code has been run, and again after every change, as in js/code-editor.js.
  function markRunNext(on) {
    if (on) { runBtn.setAttribute("data-runfirst", ""); } else { runBtn.removeAttribute("data-runfirst"); }
  }
  markRunNext(true);

  var SR = window.ScrollReveal;   // js/scroll-reveal.js: the same glide-to-the-result helpers the course editors use
  var outputLabel = document.getElementById("py-output-label");

  function run(traceMode) {
    if (running) { return; }
    var typing = SR.keyboardOpen();   // measured before the keyboard closes (Android moves focus to the button, so focus alone is not enough)
    typing = SR.closeKeyboard() || typing;
    markRunNext(false);
    var code = area.value;
    tracing = traceMode === true;
    showTracePanel(tracing);
    stopRequested = false;
    errorLine = 0;
    paint();
    helpBox.hidden = true;
    clearConsole();
    setRunning(true);
    say("Loading Python…");
    // As in the course editors: close the keyboard, glide (smoothly) to the output or the drawing, and only then start the program,
    // so the visitor sees it from the first line. A short pause after a scroll lets the eye catch up.
    var turtleRun = usesTurtle(code);
    turtleBox.hidden = !turtleRun;
    var shown = SR.reveal(turtleRun ? turtleBox : consoleBox, typing, turtleRun ? null : outputLabel);
    Promise.all([loadSkulpt(), shown]).then(function (done) {
      return done[1] ? SR.pause(150) : null;
    }).then(function () {
      if (stopRequested) { throw STOP; }
      startProgram(code);
    }).catch(function (e) {
      if (e === STOP) { finish("Program stopped."); return; }
      setRunning(false);
      traceEnd();
      say("Python could not be loaded. Check your internet connection and click Run again.", true);
    });
  }

  function startProgram(code) {
    var Sk = window.Sk;
    var turtle = usesTurtle(code);
    resetTurtle();
    turtleBox.hidden = !turtle;
    root.classList.toggle("py--turtle", turtle);
    Sk.configure({
      output: write,
      read: readModule,
      inputfun: askInput,
      inputfunTakesPrompt: true,
      __future__: Sk.python3,
      execLimit: null,       // no time limit: the Stop button ends a program instead
      yieldLimit: 100,       // let the page breathe every 100 ms, so Stop and the output box keep working
      debugging: tracing,    // trace mode: Skulpt pauses before each line of the visitor's code
      breakpoints: function (file) { return file === "<stdin>.py"; }
    });
    Sk.TurtleGraphics = { target: turtleTarget, width: 400, height: 400 };
    eventError = null;
    watchEvents(code);
    runStarted = Date.now();
    waitedMs = 0;
    say(tracing ? "Tracing. Click Step to run the first line." : "Running…");
    if (tracing) { traceStart(code); }
    longTimer = tracing ? null : setInterval(function () {
      var busy = Date.now() - runStarted - waitedMs - (inputWait ? Date.now() - waitStarted : 0);
      if (!inputWait && busy > LONG_RUN_S * 1000) {
        say("Still running after " + LONG_RUN_S + " seconds. If your program is stuck in a loop that never ends, click Stop.");
        clearInterval(longTimer);
        longTimer = null;
      }
    }, 1000);
    var handlers = { "*": function () { if (stopRequested) { throw STOP; } } };
    if (tracing) { handlers["Sk.debug"] = tracePause; handlers["Sk.delay"] = tracePause; }
    Sk.misceval.asyncToPromise(function () {
      return Sk.importMainWithBody("<stdin>", false, code, true);
    }, handlers)
      .then(function () {
        traceFinal();
        finish(tracing ? "Trace finished. The table shows every change, line by line." :
          turtle ? "Program finished. Your drawing is under the output." : "Program finished.");
      }, function (err) {
        if (err === TRACE_FULL) { traceFinal(); finish("The trace stopped after " + TRACE_MAX_ROWS + " rows, to keep the table readable. Click Run to run the whole program."); return; }
        if (eventError) { traceFinal(); showError(eventError, code); return; }
        if (err === STOP || stopRequested) { traceFinal(); finish("Program stopped."); return; }
        traceFinal();
        showError(err, code);
      });
  }

  function finish(message) {
    flush();
    setRunning(false);
    if (inputWait) { inputWait.reject(STOP); }
    traceEnd();
    say(message);
  }

  function stop() {
    if (!running) { return; }
    stopRequested = true;
    if (inputWait) { inputWait.reject(STOP); }
    if (traceWait) { traceWait.reject(STOP); }
    if (!window.Sk || !window.Sk.builtinFiles) { return; }
    // A program waiting on a turtle animation ends at its next step; this makes sure the buttons come back.
    setTimeout(function () {
      if (!running || !stopRequested) { return; }
      if (eventError) { showError(eventError, area.value); } else { finish("Program stopped."); }
    }, 400);
  }

  function errorInfo(err) {
    var type = (err && err.tp$name) || "Error";
    var message = "";
    if (err && err.args && err.args.v && err.args.v.length) { message = String(err.args.v[0].v !== undefined ? err.args.v[0].v : err.args.v[0]); }
    else { message = String(err && err.toString ? err.toString() : err).replace(/^\w+:\s*/, ""); }
    var line = 0;
    if (err && err.traceback && err.traceback.length) { line = err.traceback[0].lineno || 0; }
    message = message.replace(/ on line \d+$/, "");
    return { type: type, message: message, line: line };
  }

  function showError(err, code) {
    var info = errorInfo(err);
    flush();
    if (consoleBox.lastChild && !/\n$/.test(consoleBox.textContent)) { write("\n"); flush(); }
    // Python reports a missing bracket on the line where it gives up (the next line), so the line shown is the one the help points to
    var help = explain(info, code);
    var target = help.line || info.line;
    writeLine((target ? "Error on line " + target + ": " : "Error: ") + info.type + ": " + info.message, "py-errtext");
    setRunning(false);
    traceEnd();
    say("Your program stopped because of an error" + (target ? " on line " + target : "") + ".", true);
    helpText.innerHTML = help.html;
    gotoBtn.hidden = !target;
    gotoBtn.textContent = target ? "Show me line " + target : "";
    gotoBtn.setAttribute("data-line", target || "");
    helpBox.hidden = false;
    errorLine = target || 0;
    paint();
    SR.reveal(helpBox);   // the yellow help box is under the output: glide down to it (nothing moves if it is already on screen)
  }

  /* ---------- 6. Friendly error help ---------- */

  function c(text) { return "<code>" + escapeHtml(text) + "</code>"; }
  function p(html) { return "<p>" + html + "</p>"; }

  function indentOf(line) { return /^[ \t]*/.exec(line)[0].replace(/\t/g, "    ").length; }
  function stripComment(line) {
    // drops a # comment that is not inside quotes
    var q = null;
    for (var i = 0; i < line.length; i++) {
      var ch = line.charAt(i);
      if (q) { if (ch === "\\") { i++; } else if (ch === q) { q = null; } }
      else if (ch === "\"" || ch === "'") { q = ch; }
      else if (ch === "#") { return line.slice(0, i); }
    }
    return line;
  }

  // Finds the first bracket that is still open after the code (strings and comments are skipped). Returns its line or 0.
  function openBracketLine(code) {
    var stack = [], line = 1, q = null, triple = false;
    for (var i = 0; i < code.length; i++) {
      var ch = code.charAt(i);
      if (ch === "\n") { line++; if (q && !triple) { q = null; } continue; }
      if (q) {
        if (ch === "\\") { i++; continue; }
        if (triple ? code.substr(i, 3) === q + q + q : ch === q) { if (triple) { i += 2; } q = null; }
        continue;
      }
      if (ch === "#") { while (i + 1 < code.length && code.charAt(i + 1) !== "\n") { i++; } continue; }
      if (ch === "\"" || ch === "'") { triple = code.substr(i, 3) === ch + ch + ch; q = ch; if (triple) { i += 2; } continue; }
      if ("([{".indexOf(ch) !== -1) { stack.push({ ch: ch, line: line }); }
      else if (")]}".indexOf(ch) !== -1) { stack.pop(); }
    }
    return stack.length ? stack[0].line : 0;
  }

  function oddQuotes(line) {
    var t = stripComment(line), q = null;
    for (var i = 0; i < t.length; i++) {
      var ch = t.charAt(i);
      if (q) { if (ch === "\\") { i++; } else if (ch === q) { q = null; } }
      else if (ch === "\"" || ch === "'") { q = ch; }
    }
    return q !== null;
  }

  // How many letters must change to turn one word into the other (swapped neighbours count as one change).
  function distance(a, b) {
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) { d[0][j] = j; }
    for (i = 1; i <= a.length; i++) {
      for (j = 1; j <= b.length; j++) {
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1));
        if (i > 1 && j > 1 && a.charAt(i - 1) === b.charAt(j - 2) && a.charAt(i - 2) === b.charAt(j - 1)) {
          d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);   // two letters swapped round counts as one mistake
        }
      }
    }
    return d[a.length][b.length];
  }

  var BLOCK_START = /^\s*(if|elif|else|for|while|def|class|try|except|finally|with)\b/;

  function explainSyntax(info, code) {
    var lines = code.split("\n");
    var n = info.line || 1;
    var line = lines[n - 1] || "";
    var prevN = n - 1;
    while (prevN > 0 && !stripComment(lines[prevN - 1]).trim()) { prevN--; }
    var prev = prevN > 0 ? stripComment(lines[prevN - 1]) : "";
    var bare = stripComment(line).replace(/\s+$/, "");

    if (/unindent does not match/.test(info.message)) {
      return { html: p("The spaces at the start of line " + n + " do not line up with any line above it.") +
        p("Make it start in exactly the same place as the other lines in its block. Each level is usually pushed in by four spaces."), line: n };
    }
    var openLine = openBracketLine(lines.slice(0, n - 1).join("\n"));
    if (/EOF in multi-line/.test(info.message) || openLine) {
      var where = openLine || openBracketLine(code) || n;
      return { html: p("A bracket opened on line " + where + " is never closed.") +
        p("Every " + c("(") + " needs a " + c(")") + ", every " + c("[") + " needs a " + c("]") + " and every " + c("{") + " needs a " + c("}") + ". Python reads on to the next line looking for the closing bracket, which is why the error can point at a later line."), line: where };
    }
    if (/expected an indented block/.test(info.message) || (prevN > 0 && /:\s*$/.test(prev) && indentOf(line) <= indentOf(prev) && bare)) {
      return { html: p("Line " + prevN + " ends with a colon, so the line after it must be pushed in (indented).") +
        p("Put four spaces at the start of line " + n + ". All the lines inside the block need the same spaces."), line: n };
    }
    if (/unexpected indent/.test(info.message) || (bare && indentOf(line) > indentOf(prev) && !/:\s*$/.test(prev))) {
      return { html: p("Line " + n + " has spaces at the start, but it should not be pushed in.") +
        p("Only the lines inside an " + c("if") + ", a loop or a " + c("def") + " are indented. Remove the spaces, or line it up with the line above."), line: n };
    }
    if (/^\s*else\s+if\b/.test(bare)) {
      return { html: p("Python does not use " + c("else if") + ". Write " + c("elif") + " instead, for example " + c("elif score > 50:")), line: n };
    }
    if (oddQuotes(line)) {
      return { html: p("Some text on line " + n + " is missing its closing quote mark.") +
        p("Text must start and end with the same kind of quote, for example " + c("\"Hello\"") + " or " + c("'Hello'") + "."), line: n };
    }
    var block = BLOCK_START.exec(bare);
    if (block && !/:$/.test(bare)) {
      return { html: p("Line " + n + " starts with " + c(block[1]) + ", so it must end with a colon " + c(":") + ".") +
        p("For example: " + c(block[1] === "else" ? "else:" : block[1] === "for" ? "for i in range(5):" : block[1] === "def" ? "def greet():" : block[1] + " score > 50:")), line: n };
    }
    if (/^\s*(if|elif|while)\b/.test(bare) && /[^=!<>]=[^=]/.test(bare.replace(/^\s*\w+/, ""))) {
      return { html: p("Line " + n + " uses a single " + c("=") + " in a condition.") +
        p("One " + c("=") + " stores a value. To compare two values, use two: " + c("==") + ". For example " + c("if answer == 5:")), line: n };
    }
    if (block && block[1] === "else" && /^\s*else\s+\S/.test(bare.replace(/:$/, "") + " ")) {
      return { html: p("An " + c("else") + " never has a condition. Use " + c("elif") + " if you want to test something."), line: n };
    }
    return { html: p("Python could not understand line " + n + ". This is a syntax error: the code is not written in a way Python accepts.") +
      p("Check the spelling, brackets, quote marks, colons and commas on this line and the line above it."), line: n };
  }

  function explain(info, code) {
    var m = info.message, t = info.type, n = info.line, match;
    if (t === "SyntaxError" || t === "IndentationError" || t === "TabError") { return explainSyntax(info, code); }

    if (t === "NameError" && (match = /name '([^']+)'/.exec(m))) {
      var name = match[1];
      var known = PY_BUILTINS.split("|").concat(PY_KEYWORDS.split("|"));
      var lower = name.toLowerCase();
      for (var k = 0; k < known.length; k++) {
        if (known[k].toLowerCase() === lower && known[k] !== name) {
          return { html: p("Python cannot find anything called " + c(name) + ".") +
            p("Python is case-sensitive, so capital letters matter. Write " + c(known[k]) + " instead.") };
        }
      }
      var names = {};
      (code.match(/\b[A-Za-z_]\w*\b/g) || []).concat(known).forEach(function (w) { names[w] = true; });
      var best = "", bestD = 3;
      Object.keys(names).forEach(function (w) {
        if (w === name) { return; }
        var d = distance(w.toLowerCase(), lower);
        if (d < bestD && d <= Math.max(1, Math.floor(name.length / 3))) { best = w; bestD = d; }
      });
      return { html: p("Python cannot find anything called " + c(name) + " on line " + n + ".") +
        (best ? p("Did you mean " + c(best) + "? Check the spelling.") : "") +
        p("A variable must be given a value before it is used, for example " + c(name + " = 0") + ". If you meant it as text, put it in quote marks: " + c("\"" + name + "\"") + ".") };
    }

    if (t === "TypeError") {
      if (/concatenate|for \+: '(int|float)' and 'str'|for \+: 'str' and '(int|float)'/.test(m)) {
        return { html: p("Line " + n + " tries to join text and a number with " + c("+") + ". Python cannot add these together.") +
          p("To join them as text, turn the number into text: " + c("\"Age: \" + str(age)") + ". Or use commas in print: " + c("print(\"Age:\", age)") + ".") +
          p("If the value came from " + c("input()") + " and you want to do maths with it, turn it into a number first: " + c("age = int(input(\"Age? \"))") + ".") };
      }
      if (/'str' and '(int|float)'|'(int|float)' and 'str'|not supported between instances of/.test(m)) {
        return { html: p("Line " + n + " mixes text and numbers in a sum or a comparison.") +
          p(c("input()") + " always gives text, even when you type digits. Turn it into a number with " + c("int(input())") + " for whole numbers or " + c("float(input())") + " for decimals.") };
      }
      if (/not callable/.test(m)) {
        return { html: p("Line " + n + " puts brackets " + c("( )") + " after something that is not a function.") +
          p("Check for a missing " + c("*") + " in a sum, for example " + c("2(x + 1)") + " should be " + c("2 * (x + 1)") + ", or a variable that has the same name as a function.") };
      }
      if (/argument/.test(m)) {
        return { html: p("Line " + n + " gives a function the wrong number of values.") +
          p("Look at the " + c("def") + " line of the function: it needs one value for each name in its brackets.") };
      }
      if (/indices must be integers/.test(m)) {
        return { html: p("Line " + n + " uses a position in a list or string that is not a whole number.") +
          p("Positions must be whole numbers. Use " + c("int()") + " to turn the value into one, or use " + c("//") + " to divide and get a whole number.") };
      }
      if (/not iterable/.test(m)) {
        return { html: p("Line " + n + " tries to loop through something that is not a list, string or range.") +
          p("To repeat a number of times, use " + c("for i in range(10):") + " instead of " + c("for i in 10:") + ".") };
      }
      return { html: p("Line " + n + " uses a value of the wrong type, for example text where a number is needed.") +
        p("Check the type of each value. " + c("int()") + ", " + c("float()") + " and " + c("str()") + " turn a value into a whole number, a decimal or text.") };
    }

    if (t === "ValueError" && (match = /invalid literal for (int|float)\(\)[^:]*: (.*)$/.exec(m))) {
      return { html: p(c(match[1] + "()") + " could not turn " + c(match[2].replace(/^'|'$/g, "")) + " into a number.") +
        p(match[1] === "int" ? c("int()") + " only works with whole numbers such as " + c("42") + ". For a decimal such as " + c("3.5") + ", use " + c("float()") + ". If the user typed a word, ask again." : c("float()") + " only works with numbers such as " + c("3.5") + ".") };
    }
    if (t === "ZeroDivisionError") {
      return { html: p("Line " + n + " divides by zero, which is impossible.") +
        p("Check that the number you divide by is not 0 first, for example " + c("if count != 0:") + ".") };
    }
    if (t === "IndexError") {
      return { html: p("Line " + n + " asks for a position that is not in the list or string.") +
        p("Positions start at 0, so a list with 5 items has positions 0 to 4. " + c("len(my_list)") + " gives the number of items, and the last position is one less than that.") };
    }
    if (t === "KeyError") {
      return { html: p("Line " + n + " looks up " + c(m) + " in a dictionary, but that key is not in it.") +
        p("Check the spelling and capital letters, or test first with " + c("if key in my_dict:") + ".") };
    }
    if (t === "AttributeError") {
      if ((match = /module 'turtle' has no attribute '(\w+)'/.exec(m))) {
        var onScreen = /^(bgcolor|bgpic|title|setup|screensize|tracer|update|colormode|listen|onkey|onclick|onscreenclick|ontimer|exitonclick|window_width|window_height|clearscreen|resetscreen)$/.test(match[1]);
        return { html: p("In this editor, " + c(match[1]) + " cannot be used straight from the turtle module.") +
          p(onScreen ? "Make a screen first: " + c("screen = turtle.Screen()") + ", then use " + c("screen." + match[1] + "(...)") + "."
            : "Make a turtle first: " + c("t = turtle.Turtle()") + ", then use " + c("t." + match[1] + "(...)") + ".") };
      }
      match = /'(\w+)' object has no attribute '(\w+)'/.exec(m);
      var kinds = { int: "a whole number", float: "a decimal number", str: "text (a string)", list: "a list", dict: "a dictionary", NoneType: "None (no value)" };
      return { html: p("Line " + n + (match ? " uses " + c("." + match[2]) + " on " + (kinds[match[1]] || "a " + match[1]) + ", which does not have it." : " uses a method or value that does not exist.")) +
        p("Check the spelling of the method. Also check that the variable holds the kind of value you think, for example " + c(".append()") + " only works on lists.") };
    }
    if (t === "ImportError" || t === "ModuleNotFoundError") {
      return { html: p("This module is not available in the editor.") +
        p("You can use " + c("math") + ", " + c("random") + ", " + c("time") + ", " + c("string") + " and " + c("turtle") + ". Big add-on modules such as " + c("numpy") + " and " + c("pygame") + " only work in Python on a computer.") };
    }
    if (t === "RecursionError" || /call stack/.test(m)) {
      return { html: p("A function keeps calling itself and never stops.") +
        p("A function that calls itself needs a stopping case, for example " + c("if n == 0: return 1") + ", that is reached in the end.") };
    }
    if (t === "ExternalError" && /open/.test(m)) {
      return { html: p("This editor cannot save files, so " + c("open()") + " for writing does not work here.") +
        p("Print the data instead, or run the program in Python on a computer.") };
    }
    return { html: p("Read the red message above. The first word is the kind of error, and the line number shows where Python stopped." + (n ? " Look at line " + n + " and the line above it." : "")) };
  }

  /* ---------- 7. Files and links ---------- */

  var fileInput = $("[data-file]");
  var nameBox = $("[data-filename]");
  var previous = null;   // code and file name before the last example, file or link replaced them

  function cleanName(name) {
    name = String(name || "").trim().replace(/[^A-Za-z0-9 ._-]/g, "").replace(/\s+/g, "_");
    if (!name) { name = "program"; }
    if (!/\.py$/i.test(name)) { name = name.replace(/\.[^.]*$/, "") + ".py"; }
    return name;
  }

  // Replaces the code, keeping the old code so "Bring back my previous code" can restore it.
  function replaceCode(code, name, message) {
    if (area.value.trim() && area.value !== code) {
      previous = { code: area.value, name: nameBox.value };
      restoreBtn.hidden = false;
    } else {
      previous = null;
      restoreBtn.hidden = true;
    }
    setCode(code);
    if (name) { nameBox.value = name; }
    helpBox.hidden = true;
    say(message);
  }

  restoreBtn.addEventListener("click", function () {
    if (!previous) { return; }
    var back = previous;
    previous = null;
    restoreBtn.hidden = true;
    setCode(back.code);
    nameBox.value = back.name;
    saveSoon();
    say("Your previous code is back.");
  });

  var examples = $("[data-examples]");
  EXAMPLES.forEach(function (ex) {
    var option = document.createElement("option");
    option.value = ex.id;
    option.textContent = ex.label;
    examples.appendChild(option);
  });
  examples.addEventListener("change", function () {
    var ex = EXAMPLES.filter(function (e) { return e.id === examples.value; })[0];
    examples.value = "";
    if (!ex) { return; }
    replaceCode(ex.code, ex.file, "Opened the example “" + ex.label + "”. Click Run to try it.");
  });

  fileInput.addEventListener("change", function () {
    var file = fileInput.files && fileInput.files[0];
    fileInput.value = "";
    if (!file) { return; }
    if (file.size > MAX_FILE) { say("“" + file.name + "” is too big. Files up to 500 KB can be opened.", true); return; }
    var reader = new FileReader();
    reader.onload = function () {
      replaceCode(String(reader.result).replace(/\r\n?/g, "\n"), cleanName(file.name), "Opened “" + file.name + "”.");
    };
    reader.onerror = function () { say("“" + file.name + "” could not be read.", true); };
    reader.readAsText(file);
  });

  $("[data-download]").addEventListener("click", function () {
    var name = cleanName(nameBox.value);
    nameBox.value = name;
    var blob = new Blob([area.value.replace(/\n?$/, "\n")], { type: "text/x-python" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
    say("Downloaded " + name + ".");
  });

  nameBox.addEventListener("change", function () { nameBox.value = cleanName(nameBox.value); saveSoon(); });

  // Code inside a link: "#code=z..." is the code squashed with deflate (CompressionStream), "#code=p..." is plain.
  function toBase64Url(bytes) {
    var bin = "";
    for (var i = 0; i < bytes.length; i += 0x8000) { bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)); }
    return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }
  function fromBase64Url(text) {
    var bin = atob(text.replace(/-/g, "+").replace(/_/g, "/"));
    var bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) { bytes[i] = bin.charCodeAt(i); }
    return bytes;
  }
  function streamBytes(bytes, stream) {
    return new Response(new Blob([bytes]).stream().pipeThrough(stream)).arrayBuffer().then(function (b) { return new Uint8Array(b); });
  }

  function encodeCode(code) {
    var bytes = new TextEncoder().encode(code);
    if (typeof CompressionStream === "function") {
      return streamBytes(bytes, new CompressionStream("deflate-raw")).then(function (z) { return "z" + toBase64Url(z); })
        .catch(function () { return "p" + toBase64Url(bytes); });
    }
    return Promise.resolve("p" + toBase64Url(bytes));
  }

  function decodeCode(text) {
    var kind = text.charAt(0), bytes = fromBase64Url(text.slice(1));
    if (kind === "p") { return Promise.resolve(new TextDecoder().decode(bytes)); }
    if (kind === "z" && typeof DecompressionStream === "function") {
      return streamBytes(bytes, new DecompressionStream("deflate-raw")).then(function (b) { return new TextDecoder().decode(b); });
    }
    return Promise.reject(new Error("unsupported"));
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).catch(function () { return fallbackCopy(text); });
    }
    return fallbackCopy(text);
  }
  function fallbackCopy(text) {
    var box = document.createElement("textarea");
    box.value = text;
    box.setAttribute("readonly", "");
    box.style.position = "fixed";
    box.style.opacity = "0";
    document.body.appendChild(box);
    box.select();
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    box.remove();
    return ok ? Promise.resolve() : Promise.reject(new Error("copy"));
  }

  $("[data-codelink]").addEventListener("click", function () {
    var code = area.value;
    if (!code.trim()) { say("There is no code to put in a link yet.", true); return; }
    encodeCode(code).then(function (packed) {
      var link = location.origin + location.pathname + "#code=" + packed + "&name=" + encodeURIComponent(cleanName(nameBox.value));
      return copyText(link).then(function () {
        say("Link copied. Anyone who opens it sees this code in the editor." +
          (link.length > 8000 ? " The link is very long, so some apps may cut it short. For long programs, send the .py file instead." : ""));
      }, function () {
        say("The link could not be copied automatically. Your browser blocked it.", true);
      });
    });
  });

  // Opens code from a link (#code=...), keeping the visitor's own code so it can be brought back.
  function openFromLink() {
    var hash = location.hash.replace(/^#/, "");
    if (!/^code=/.test(hash)) { return; }
    var parts = {};
    hash.split("&").forEach(function (pair) {
      var i = pair.indexOf("=");
      if (i > 0) { parts[pair.slice(0, i)] = pair.slice(i + 1); }
    });
    if (history.replaceState) { history.replaceState(null, "", location.pathname + location.search); }
    decodeCode(parts.code).then(function (code) {
      var name = "";
      try { name = cleanName(decodeURIComponent(parts.name || "")); } catch (e) { name = "program.py"; }
      replaceCode(code, name, "Opened the code from the link. Click Run to try it.");
    }).catch(function () {
      say("The code in this link could not be opened. The link may be cut short, or this browser is too old to read it.", true);
    });
  }

  /* ---------- 9. Trace table ----------
     Skulpt is run with debugging on, so it pauses before each line of the visitor's code ("Sk.debug"), and at the top of
     every loop pass ("Sk.delay"). At each pause this part reads the variables, compares them with the last pause, and adds
     a row for each line that changed a value or printed something, as in an IGCSE trace table.
     Module variables are in the frame's $loc; a function's own variables (and its parameters) are in its $tmps. */

  var TRACE_MAX_ROWS = 500;
  var TRACE_FULL = { full: true };                   // thrown when the table reaches TRACE_MAX_ROWS
  var TRACE_SPEEDS = [0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 20];   // lines per second for Auto, slider 1 to 10
  var traceBox = $("[data-trace]");
  var traceStartBtn = $("[data-trace-start]");
  var traceStepBtn = $("[data-trace-step]");
  var traceAutoBtn = $("[data-trace-auto]");
  var traceSpeed = $("[data-trace-speed]");
  var traceEndBtn = $("[data-trace-end]");
  var traceStopBtn = $("[data-trace-stop]");
  var traceCopyBtn = $("[data-trace-copy]");
  var traceNext = $("[data-trace-next]");
  var traceHead = $("[data-trace-head]");
  var traceBody = $("[data-trace-body]");
  var traceScroll = $("[data-trace-scroll]");
  var traceWait = null;   // { resolve, reject } while the trace is paused before a line
  var trace = null;       // the table and what was seen at the last pause
  var autoTimer = null;

  function showTracePanel(on) {
    if (on) { traceHead.innerHTML = ""; traceBody.textContent = ""; traceNext.textContent = "Loading Python…"; }
    traceBox.hidden = !on;
    root.classList.toggle("py--trace", on);
  }

  function traceStart(code) {
    trace = {
      lines: code.split("\n"), defs: {}, columns: [], names: {}, rows: [], out: "", globals: null,
      prev: null, snap: {}, auto: false, toEnd: false, lastYield: Date.now()
    };
    area.readOnly = true;   // editing would make the line numbers wrong
    traceHead.innerHTML = "";
    traceBody.textContent = "";
    traceCopyBtn.disabled = true;
    drawHead();
    setAuto(false);
    traceButtons();
    traceNext.textContent = "Starting…";
  }

  // Name of the function that line n is inside: the nearest "def" above it that is pushed in less.
  function enclosingDef(n) {
    if (trace.defs[n] !== undefined) { return trace.defs[n]; }
    var lines = trace.lines, ind = indentOf(lines[n - 1] || ""), name = "";
    for (var i = n - 2; i >= 0; i--) {
      if (!lines[i].trim()) { continue; }
      var li = indentOf(lines[i]);
      if (li < ind) {
        var m = /^\s*def\s+([A-Za-z_]\w*)/.exec(lines[i]);
        if (m) { name = m[1]; break; }
        ind = li;
      }
    }
    trace.defs[n] = name;
    return name;
  }

  // Where a name is first written in the code; a function's variables are looked for from its def line.
  function firstUse(v) {
    var code = trace.lines.join("\n"), from = 0;
    if (v.fn) {
      var d = new RegExp("^\\s*def\\s+" + v.fn + "\\b", "m").exec(code);
      if (d) { from = d.index; }
    }
    var m = new RegExp("\\b" + v.name + "\\b").exec(code.slice(from));
    return m ? from + m.index : code.length;
  }

  // The loop variables of a "for" line, for example "for i, x in ..." gives i and x.
  function loopTargets(n) {
    var m = /^\s*for\s+(.+?)\s+in\b/.exec(trace.lines[n - 1] || ""), names = {};
    if (m) { m[1].replace(/[()\[\]\s]/g, "").split(",").forEach(function (x) { if (x) { names[x] = true; } }); }
    return names;
  }

  // Python's own way of showing a value, for example 'Ana' for text. Modules, functions and other objects are left out.
  function reprOf(value) {
    var text;
    try { text = window.Sk.misceval.objectRepr(value); } catch (e) { return null; }
    text = String(text && text.v !== undefined ? text.v : text);
    if (text.charAt(0) === "<" && text.charAt(text.length - 1) === ">") { return null; }
    return text.length > 200 ? text.slice(0, 199) + "…" : text;
  }

  function snapshot(frames) {
    var vals = {};
    frames.forEach(function (fr, i) {
      var source = i === 0 ? (fr.frame.$gbl || fr.frame.$loc || {}) : (fr.frame.$tmps || {});
      var fn = i === 0 ? "" : fr.fn;
      Object.keys(source).forEach(function (k) {
        if (k.charAt(0) === "$" || k.slice(0, 2) === "__" || source[k] === undefined) { return; }
        var text = reprOf(source[k]);
        if (text === null) { return; }
        var name = k.replace(/_\$rw\$$/, "");   // Skulpt adds _$rw$ to names that JavaScript keeps for itself, such as length
        vals[(fn ? fn + "." : "") + name] = { name: name, fn: fn, text: text };
      });
    });
    return vals;
  }

  // Works out which line each change belongs to, and adds the rows.
  // prev is the pause before; cur is this pause (null when the program has ended).
  function record(vals, cur, loopPause) {
    var prev = trace.prev, out = trace.out, buckets = [];
    trace.out = "";
    function bucket(line) {
      for (var i = 0; i < buckets.length; i++) { if (buckets[i].line === line) { return buckets[i]; } }
      var b = { line: line, vals: {}, out: "" };
      buckets.push(b);
      return b;
    }
    if (prev) {
      var depth = cur ? cur.depth : 1;
      // After a function returns, a change (such as area = rectangle_area(6, 4)) belongs to the line that called it
      var changeLine = depth < prev.depth ? prev.lines[depth - 1] : prev.line;
      var targets = loopPause ? loopTargets(cur.line) : {};
      var prefix = cur && cur.fn ? cur.fn + "." : "";
      var isTarget = function (k) { return k === prefix + vals[k].name && targets[vals[k].name] === true; };
      var changed = Object.keys(vals).filter(function (k) { return !trace.snap[k] || trace.snap[k].text !== vals[k].text; });
      if (out) { bucket(prev.line).out = out; }
      changed.forEach(function (k) { if (!isTarget(k)) { bucket(changeLine).vals[k] = vals[k].text; } });
      // The loop variable gets its next value at the top of the loop, so it belongs to the "for" line
      changed.forEach(function (k) { if (isTarget(k)) { bucket(cur.line).vals[k] = vals[k].text; } });
      var newColumn = false;
      changed.forEach(function (k) { trace.names[k] = vals[k]; });
      // New columns go in the order the names first appear in the code (Skulpt lists a function's variables A to Z)
      changed.filter(function (k) { return trace.columns.indexOf(k) === -1; })
        .sort(function (a, b) { return firstUse(vals[a]) - firstUse(vals[b]); })
        .forEach(function (k) { trace.columns.push(k); newColumn = true; });
      if (newColumn) { drawHead(); redrawRows(); }
      buckets.forEach(addRow);
    }
    trace.snap = vals;
  }

  function drawHead() {
    var html = "<tr><th scope=\"col\">Line</th>";
    trace.columns.forEach(function (k) {
      var v = trace.names[k];
      html += "<th scope=\"col\">" + escapeHtml(v.name) + (v.fn ? "<span class=\"py-trace-scope\">in " + escapeHtml(v.fn) + "()</span>" : "") + "</th>";
    });
    traceHead.innerHTML = html + "<th scope=\"col\">Output</th></tr>";
  }

  function rowHtml(row) {
    var html = "<td>" + row.line + "</td>";
    trace.columns.forEach(function (k) { html += "<td>" + (row.vals[k] !== undefined ? escapeHtml(row.vals[k]) : "") + "</td>"; });
    return html + "<td>" + escapeHtml(row.out.replace(/\n$/, "")) + "</td>";
  }

  function redrawRows() {
    traceBody.innerHTML = trace.rows.map(function (r) { return "<tr>" + rowHtml(r) + "</tr>"; }).join("");
  }

  function addRow(row) {
    trace.rows.push(row);
    var old = traceBody.querySelector(".is-new");
    if (old) { old.classList.remove("is-new"); }
    var tr = document.createElement("tr");
    tr.className = "is-new";
    tr.innerHTML = rowHtml(row);
    traceBody.appendChild(tr);
    traceScroll.scrollTop = traceScroll.scrollHeight;
    traceCopyBtn.disabled = false;
  }

  // Called by Skulpt at each pause. Returning nothing lets Skulpt carry on by itself; returning a promise holds the program there.
  function tracePause(susp) {
    if (stopRequested) { throw STOP; }
    var Sk = window.Sk, frames = [], s = susp, last = null;
    while (s instanceof Sk.misceval.Suspension) {
      if (s.$filename === "<stdin>.py" && s.$lineno) { frames.push({ frame: s, line: s.$lineno }); }
      last = s;
      s = s.child;
    }
    if (!frames.length || !last || last.$filename !== "<stdin>.py") { return; }   // not a pause in the visitor's code
    var loopPause = susp.data.type === "Sk.delay";
    var here = frames[frames.length - 1];
    var cur = { line: here.line, depth: frames.length, fn: enclosingDef(here.line), lines: frames.map(function (f) { return f.line; }), loop: loopPause };
    frames.forEach(function (f, i) { f.fn = i ? enclosingDef(f.line) : ""; });
    trace.globals = frames[0].frame.$gbl || frames[0].frame.$loc;
    var prev = trace.prev;
    // A loop's first pass pauses twice on the same line with nothing in between: keep only the first pause
    if (loopPause && prev && !prev.loop && prev.line === cur.line && prev.depth === cur.depth) { return; }
    record(snapshot(frames), cur, loopPause);
    trace.prev = cur;
    if (trace.rows.length >= TRACE_MAX_ROWS) { throw TRACE_FULL; }
    showTraceLine(cur.line);
    return new Promise(function (resolve, reject) {
      traceWait = { resolve: resolve, reject: reject };
      traceButtons();
      if (trace.toEnd) {
        // Run to end: carry straight on, but let the page draw about every 30 ms
        if (Date.now() - trace.lastYield > 30) { trace.lastYield = Date.now(); setTimeout(traceGo, 0); } else { traceGo(); }
      } else if (trace.auto) {
        autoTimer = setTimeout(traceGo, 1000 / TRACE_SPEEDS[traceSpeed.value - 1]);
      }
    }).then(function () { return susp.resume(); });
  }

  // Lets the paused program run its next line.
  function traceGo() {
    clearTimeout(autoTimer);
    if (!traceWait) { return; }
    var w = traceWait;
    traceWait = null;
    traceButtons();
    if (!trace.toEnd) { say(trace.auto ? "Tracing automatically. Click Pause to stop at a line." : "Tracing. Click Step to run the next line."); }
    w.resolve();
  }

  function showTraceLine(n) {
    traceLine = n;
    paint();
    var text = (trace.lines[n - 1] || "").trim();
    traceNext.innerHTML = "Next line to run: <strong>line " + n + "</strong> <code>" + escapeHtml(text) + "</code>";
    // Scroll the code box so the line is in view
    var lh = parseFloat(getComputedStyle(area).lineHeight) || 20;
    var top = (rowStart[n - 1] === undefined ? n - 1 : rowStart[n - 1]) * lh, rows = rowCount[n - 1] || 1;
    if (top < area.scrollTop || top + rows * lh > area.scrollTop + area.clientHeight - 20) {
      area.scrollTop = Math.max(0, top - 2 * lh);
      syncScroll();
    }
  }

  function placeTraceBar() {
    if (!traceLine) { traceBar.hidden = true; return; }
    var lh = parseFloat(getComputedStyle(area).lineHeight) || 20;
    var padTop = parseFloat(getComputedStyle(area).paddingTop) || 0;
    traceBar.hidden = false;
    traceBar.style.height = (rowCount[traceLine - 1] || 1) * lh + "px";   // a wrapped line is marked over all of its rows
    traceBar.style.transform = "translateY(" + (padTop + (rowStart[traceLine - 1] === undefined ? traceLine - 1 : rowStart[traceLine - 1]) * lh - area.scrollTop) + "px)";
  }

  // The program has ended: changes made by the last line go into the table.
  // Only the main program's variables can still be read, so the function variables seen last are kept as they were.
  function traceFinal() {
    if (!tracing || !trace || !trace.prev || !trace.globals) { return; }
    var vals = snapshot([{ frame: { $gbl: trace.globals }, fn: "" }]);
    Object.keys(trace.snap).forEach(function (k) { if (trace.snap[k].fn) { vals[k] = trace.snap[k]; } });
    record(vals, null, false);
  }

  function traceEnd() {
    if (!trace || !tracing) { tracing = false; return; }
    clearTimeout(autoTimer);
    traceWait = null;
    tracing = false;
    traceLine = 0;
    area.readOnly = false;
    paint();
    setAuto(false);
    trace.toEnd = false;
    traceButtons();
    traceNext.textContent = trace.rows.length ? "The trace has ended. " + trace.rows.length + " row" + (trace.rows.length === 1 ? "" : "s") + " in the table." : "The trace has ended. No variable changed and nothing was printed.";
  }

  function setAuto(on) {
    if (trace) { trace.auto = on; }
    traceAutoBtn.textContent = on ? "❚❚ Pause" : "▶ Auto";
    traceAutoBtn.setAttribute("aria-pressed", on ? "true" : "false");
  }

  function traceButtons() {
    var live = tracing && running;
    var paused = live && !!traceWait && !inputWait;
    traceStepBtn.disabled = !paused || (trace && (trace.auto || trace.toEnd));
    traceAutoBtn.disabled = !live || (trace && trace.toEnd);
    traceEndBtn.disabled = !live || (trace && trace.toEnd);
    traceStopBtn.disabled = !live;
  }

  traceStartBtn.addEventListener("click", function () { run(true); });
  traceStepBtn.addEventListener("click", traceGo);
  traceAutoBtn.addEventListener("click", function () {
    if (!trace || !tracing) { return; }
    setAuto(!trace.auto);
    traceButtons();
    if (trace.auto) { traceGo(); } else { clearTimeout(autoTimer); say("Paused. Click Step to run the next line, or Auto to carry on."); }
  });
  traceEndBtn.addEventListener("click", function () {
    if (!trace || !tracing) { return; }
    trace.toEnd = true;
    setAuto(false);
    traceButtons();
    say("Running to the end…");
    traceGo();
  });
  traceStopBtn.addEventListener("click", stop);
  traceSpeed.addEventListener("input", function () {
    traceSpeed.setAttribute("aria-valuetext", TRACE_SPEEDS[traceSpeed.value - 1] + " lines a second");
  });

  // Copy as text: columns split by tabs, so it pastes into Word or Excel as a table.
  traceCopyBtn.addEventListener("click", function () {
    if (!trace || !trace.rows.length) { return; }
    var clean = function (t) { return String(t).replace(/\s*\n\s*/g, " ").replace(/\t/g, " ").trim(); };
    var head = ["Line"].concat(trace.columns.map(function (k) { var v = trace.names[k]; return v.fn ? v.name + " (in " + v.fn + ")" : v.name; }), ["Output"]);
    var lines = [head.join("\t")].concat(trace.rows.map(function (r) {
      return [r.line].concat(trace.columns.map(function (k) { return r.vals[k] !== undefined ? clean(r.vals[k]) : ""; }), [clean(r.out)]).join("\t");
    }));
    copyText(lines.join("\n") + "\n").then(function () {
      say("Trace table copied. Paste it into Word, Excel or Google Sheets.");
    }, function () {
      say("The table could not be copied automatically. Your browser blocked it.", true);
    });
  });

  /* ---------- 8. Text size, full screen, saving, Reset and start-up ---------- */

  var sizeIndex = Math.max(0, SIZES.indexOf(COARSE ? 16 : 14));   // phones and tablets start at 16px, computers at 14px

  function applySize() {
    root.style.setProperty("--py-fs", SIZES[sizeIndex] + "px");
    $("[data-smaller]").disabled = sizeIndex === 0;
    $("[data-bigger]").disabled = sizeIndex === SIZES.length - 1;
    paint();
  }
  $("[data-smaller]").addEventListener("click", function () { if (sizeIndex > 0) { sizeIndex--; applySize(); saveSoon(); } });
  $("[data-bigger]").addEventListener("click", function () { if (sizeIndex < SIZES.length - 1) { sizeIndex++; applySize(); saveSoon(); } });

  // Full screen: the editor covers the page (works on every phone), and the browser's own full screen is used where it exists.
  var fullBtn = $("[data-full]");
  function setFull(state) {
    root.classList.toggle("py--full", state);
    document.documentElement.classList.toggle("py-full-open", state);
    fullBtn.textContent = state ? "Exit full screen" : "Full screen";
    fullBtn.setAttribute("aria-pressed", state ? "true" : "false");
    syncScroll();
  }
  fullBtn.addEventListener("click", function () {
    var on = !root.classList.contains("py--full");
    setFull(on);
    if (on && root.requestFullscreen) { root.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
    if (!on && document.fullscreenElement && document.exitFullscreen) { document.exitFullscreen().catch(function () {}); }
  });
  document.addEventListener("fullscreenchange", function () {
    if (!document.fullscreenElement && root.classList.contains("py--full")) { setFull(false); }
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && root.classList.contains("py--full") && !document.fullscreenElement &&
        document.activeElement !== area && !(document.activeElement && document.activeElement.classList.contains("py-in"))) {
      setFull(false);
    }
  });

  // Wrap: on/off. On by default, so students can see the end of every line. The choice is kept under its own localStorage key.
  var WRAP_KEY = STORE_KEY + "-wrap";
  var wrapButton = $("[data-wrap]");
  try { if (localStorage.getItem(WRAP_KEY) === "off") { wrapOn = false; } } catch (e) { /* storage is off: wrap stays on */ }
  function applyWrap() {
    root.classList.toggle("ce--wrap", wrapOn);
    wrapButton.textContent = wrapOn ? "Wrap: on" : "Wrap: off";
    wrapButton.setAttribute("aria-pressed", wrapOn ? "true" : "false");
    area.setAttribute("wrap", wrapOn ? "soft" : "off");
    paint();
  }
  wrapButton.addEventListener("click", function () {
    wrapOn = !wrapOn;
    applyWrap();
    try { localStorage.setItem(WRAP_KEY, wrapOn ? "on" : "off"); } catch (e) { /* storage is off or full */ }
  });

  // Drag bar between the code box and the output (computers, 1024px and up; the bar is hidden below that, where the boxes are stacked).
  // It sets how much of the width each side gets. The columns read --ce-colA and --ce-colB and the bar reads --ce-split (css/styles.css).
  // Pointer capture keeps the drag going over the output box. Mouse, touch and pen all work. Arrow keys move it by 2% (10% with Shift),
  // Home or a double click puts it back to the starting width. The width is kept under its own localStorage key.
  var SPLIT_KEY = STORE_KEY + "-split";
  var SPLIT_START = 0.535;                                   // the code box starts a little wider than the output (1.15 : 1)
  var SPLIT_MIN = 0.25, SPLIT_MAX = 0.75, SPLIT_GAP = 20;   // each side keeps at least a quarter of the width; the gap between the columns is 20px
  var workspace = $(".py-workspace");
  var splitBar = document.createElement("div");
  splitBar.className = "ce-split";
  splitBar.setAttribute("role", "separator");
  splitBar.setAttribute("aria-orientation", "vertical");
  splitBar.setAttribute("aria-label", "Width of the code box");
  splitBar.setAttribute("aria-valuemin", String(SPLIT_MIN * 100));
  splitBar.setAttribute("aria-valuemax", String(SPLIT_MAX * 100));
  splitBar.tabIndex = 0;
  workspace.appendChild(splitBar);
  var splitRatio = SPLIT_START;
  try {
    var savedSplit = parseFloat(localStorage.getItem(SPLIT_KEY));
    if (savedSplit >= SPLIT_MIN && savedSplit <= SPLIT_MAX) { splitRatio = savedSplit; }
  } catch (e) { /* storage is off: the two sides start at the normal widths */ }
  function applySplit() {
    splitRatio = Math.max(SPLIT_MIN, Math.min(SPLIT_MAX, splitRatio));
    root.style.setProperty("--ce-colA", (splitRatio * 100).toFixed(2) + "fr");
    root.style.setProperty("--ce-colB", ((1 - splitRatio) * 100).toFixed(2) + "fr");
    root.style.setProperty("--ce-split", splitRatio.toFixed(4));
    splitBar.setAttribute("aria-valuenow", String(Math.round(splitRatio * 100)));
  }
  function saveSplit() {
    try { localStorage.setItem(SPLIT_KEY, splitRatio.toFixed(4)); } catch (e) { /* storage is off or full */ }
  }
  splitBar.addEventListener("pointerdown", function (event) {
    if (event.button !== 0) { return; }
    event.preventDefault();
    splitBar.setPointerCapture(event.pointerId);
    splitBar.classList.add("is-dragging");
    splitBar.focus();
  });
  splitBar.addEventListener("pointermove", function (event) {
    if (!splitBar.hasPointerCapture(event.pointerId)) { return; }
    var box = workspace.getBoundingClientRect();
    splitRatio = (event.clientX - box.left - SPLIT_GAP / 2) / (box.width - SPLIT_GAP);
    applySplit();
  });
  function endDrag(event) {
    if (!splitBar.hasPointerCapture(event.pointerId)) { return; }
    splitBar.releasePointerCapture(event.pointerId);
    splitBar.classList.remove("is-dragging");
    saveSplit();
  }
  splitBar.addEventListener("pointerup", endDrag);
  splitBar.addEventListener("pointercancel", endDrag);
  splitBar.addEventListener("dblclick", function () { splitRatio = SPLIT_START; applySplit(); saveSplit(); });
  splitBar.addEventListener("keydown", function (event) {
    var step = event.shiftKey ? 0.1 : 0.02;
    if (event.key === "ArrowLeft") { splitRatio -= step; }
    else if (event.key === "ArrowRight") { splitRatio += step; }
    else if (event.key === "Home") { splitRatio = SPLIT_START; }
    else { return; }
    event.preventDefault();
    applySplit();
    saveSplit();
  });
  applySplit();

  // When the code box changes width (the bar is dragged, the window is resized, full screen, a scroll bar appears), the wrapped rows are measured again.
  if (window.ResizeObserver) {
    new ResizeObserver(function () { if (wrapOn) { paint(); } }).observe(area);
  } else {
    window.addEventListener("resize", function () { if (wrapOn) { paint(); } });
  }

  var saveTimer = null;
  function saveSoon() {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(function () {
      try { localStorage.setItem(STORE_KEY, JSON.stringify({ code: area.value, name: nameBox.value, px: SIZES[sizeIndex] })); } catch (e) { /* storage blocked or full */ }
    }, 400);
  }

  function load() {
    try {
      var data = JSON.parse(localStorage.getItem(STORE_KEY) || "null");
      if (data && typeof data.code === "string") {
        if (typeof data.name === "string") { nameBox.value = cleanName(data.name); }
        // The size is saved in px. Code saved before 10px and 12px were added holds a position in the old list instead, so that is converted.
        var savedPx = typeof data.px === "number" ? data.px : (typeof data.size === "number" ? OLD_SIZES[data.size] : 0);
        if (SIZES.indexOf(savedPx) !== -1) { sizeIndex = SIZES.indexOf(savedPx); }
        return data.code;
      }
    } catch (e) { /* nothing saved, or storage blocked */ }
    return null;
  }

  // Reset asks first in a popup (js/confirm-dialog.js), so the toolbar never changes size.
  var resetBtn = $("[data-reset]");
  resetBtn.addEventListener("click", function () {
    window.siteConfirm({
      title: "Reset your code?",
      message: "Reset replaces your code with the starter program. Your own code will be lost.",
      confirmText: "Yes, reset"
    }).then(function (ok) {
      if (!ok) { say("Reset cancelled."); return; }
      stop();
      replaceCode(STARTER, "program.py", "The code is back to the starter program.");
      clearConsole();
    });
  });

  runBtn.addEventListener("click", function () { run(false); });
  stopBtn.addEventListener("click", stop);
  gotoBtn.addEventListener("click", function () {
    var n = parseInt(gotoBtn.getAttribute("data-line"), 10);
    if (n) {
      if (root.classList.contains("py--full")) { /* stay in full screen */ }
      goToLine(n);
      area.scrollIntoView({ block: "nearest" });
    }
  });

  var saved = load();
  area.value = saved === null ? STARTER : saved;
  applyWrap();
  applySize();
  root.hidden = false;
  syncScroll();
  openFromLink();
  window.addEventListener("hashchange", openFromLink);

  // Fetch Python in the background once the page is quiet, so the first Run starts quickly.
  var idle = window.requestIdleCallback || function (fn) { return setTimeout(fn, 2500); };
  window.addEventListener("load", function () { idle(function () { loadSkulpt().catch(function () { /* tried again on Run */ }); }); });
}());
