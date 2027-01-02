/* C++ Editor (Tools menu). Compiles and runs C++ in the visitor's browser with js/cpp-run.js (Clang in a Web Worker); code is never uploaded.
   It looks and works like the Python Editor (js/python-editor.js) and uses the same .py-* and .ce-* styles. It has no turtle and no trace table.
   The box marked data-cppeditor starts hidden and this script shows it, so without JavaScript only the <noscript> note is seen.
   js/cpp-help.js gives the syntax colours and the plain-English help for errors and warnings.

   Parts of this file:
   1. Example programs and small helpers
   2. The code box: a transparent <textarea> over a coloured <pre> (same idea as js/code-editor.js), with auto-indent
   3. Output box: buffered printing and the inline typing box
   4. Getting C++ ready: the download bar, in the background once the page is quiet
   5. Running: compile, run, Stop, the "still running" note
   6. Errors, crashes and tips
   7. Files that programs read and write
   8. Opening and downloading code, code inside a link
   9. Text size, full screen, drag bar, saving in localStorage, Reset and start-up */
(function () {
  "use strict";

  var root = document.querySelector("[data-cppeditor]");
  if (!root) { return; }

  /* ---------- 1. Example programs and helpers ---------- */

  var STARTER = [
    "// My first C++ program",
    "#include <iostream>",
    "#include <string>",
    "",
    "int main() {",
    "  std::string name;",
    "  std::cout << \"What is your name? \";",
    "  std::getline(std::cin, name);",
    "  std::cout << \"Hello, \"",
    "            << name << \"!\\n\";",
    "",
    "  int age = 0;",
    "  std::cout << \"How old are you? \";",
    "  std::cin >> age;",
    "  std::cout << \"Next year: \"",
    "            << age + 1 << \"\\n\";",
    "}"
  ].join("\n");

  // Each example: the group it is listed under, a name, a file name and the program.
  var EXAMPLES = [
    { group: "Start here", id: "io", label: "Input and output", file: "input_output.cpp", code: STARTER },
    { group: "Start here", id: "grades", label: "If and else: grades", file: "grades.cpp", code: [
      "#include <iostream>",
      "",
      "int main() {",
      "  int mark = 0;",
      "  std::cout << \"Mark out of 100: \";",
      "  std::cin >> mark;",
      "",
      "  // Test the highest grade first",
      "  if (mark >= 80) {",
      "    std::cout << \"Grade A\\n\";",
      "  } else if (mark >= 60) {",
      "    std::cout << \"Grade B\\n\";",
      "  } else if (mark >= 40) {",
      "    std::cout << \"Grade C\\n\";",
      "  } else {",
      "    std::cout << \"Grade U\\n\";",
      "  }",
      "}"
    ].join("\n") },
    { group: "Start here", id: "times", label: "For loop: times table", file: "times_table.cpp", code: [
      "#include <iostream>",
      "",
      "int main() {",
      "  int number = 0;",
      "  std::cout << \"Which times table? \";",
      "  std::cin >> number;",
      "",
      "  // i counts from 1 to 12",
      "  for (int i = 1; i <= 12; i++) {",
      "    std::cout << i << \" x \" << number;",
      "    std::cout << \" = \" << i * number;",
      "    std::cout << \"\\n\";",
      "  }",
      "}"
    ].join("\n") },
    { group: "Loops and checks", id: "guess", label: "While loop: guess the number", file: "guess_the_number.cpp", code: [
      "#include <iostream>",
      "#include <random>",
      "",
      "int main() {",
      "  // Pick a number from 1 to 20",
      "  std::random_device device;",
      "  std::mt19937 maker(device());",
      "  std::uniform_int_distribution<int>",
      "      range(1, 20);",
      "  int secret = range(maker);",
      "",
      "  int guess = 0;",
      "  int tries = 0;",
      "  while (guess != secret) {",
      "    std::cout << \"Guess 1 to 20: \";",
      "    if (!(std::cin >> guess)) {",
      "      return 1;  // not a number: stop",
      "    }",
      "    tries++;",
      "    if (guess < secret) {",
      "      std::cout << \"Too low\\n\";",
      "    } else if (guess > secret) {",
      "      std::cout << \"Too high\\n\";",
      "    }",
      "  }",
      "  std::cout << \"Correct! Tries: \"",
      "            << tries << \"\\n\";",
      "}"
    ].join("\n") },
    { group: "Loops and checks", id: "validate", label: "Range check that survives letters", file: "range_check.cpp", code: [
      "#include <iostream>",
      "#include <limits>",
      "",
      "int main() {",
      "  int number = 0;",
      "",
      "  while (true) {",
      "    std::cout << \"Enter 1 to 10: \";",
      "    if (std::cin >> number) {",
      "      if (number >= 1 && number <= 10) {",
      "        break;  // a good answer",
      "      }",
      "      std::cout << \"Out of range\\n\";",
      "    } else {",
      "      std::cout << \"Not a number\\n\";",
      "      std::cin.clear();  // reset cin",
      "      // Throw away the rest of the line",
      "      std::cin.ignore(",
      "          std::numeric_limits<",
      "              std::streamsize>::max(),",
      "          '\\n');",
      "    }",
      "  }",
      "  std::cout << \"Thank you: \"",
      "            << number << \"\\n\";",
      "}"
    ].join("\n") },
    { group: "Data and structure", id: "totals", label: "Total, highest and average", file: "scores.cpp", code: [
      "#include <iostream>",
      "#include <vector>",
      "",
      "int main() {",
      "  std::vector<int> scores =",
      "      {45, 78, 62, 91, 55, 83};",
      "  int total = 0;",
      "  int highest = scores[0];",
      "",
      "  for (int score : scores) {",
      "    total += score;",
      "    if (score > highest) {",
      "      highest = score;",
      "    }",
      "  }",
      "",
      "  // 1.0 * keeps the decimal places",
      "  double average =",
      "      1.0 * total / scores.size();",
      "",
      "  std::cout << \"Total: \"",
      "            << total << \"\\n\";",
      "  std::cout << \"Highest: \"",
      "            << highest << \"\\n\";",
      "  std::cout << \"Average: \"",
      "            << average << \"\\n\";",
      "}"
    ].join("\n") },
    { group: "Data and structure", id: "strings", label: "Strings: count the vowels", file: "vowels.cpp", code: [
      "#include <iostream>",
      "#include <string>",
      "",
      "int main() {",
      "  std::string word;",
      "  std::cout << \"Type a word: \";",
      "  std::cin >> word;",
      "",
      "  std::string all = \"aeiouAEIOU\";",
      "  int vowels = 0;",
      "  for (char letter : word) {",
      "    // npos means \"not found\"",
      "    if (all.find(letter) !=",
      "        std::string::npos) {",
      "      vowels++;",
      "    }",
      "  }",
      "",
      "  std::cout << \"Letters: \"",
      "            << word.size() << \"\\n\";",
      "  std::cout << \"Vowels: \"",
      "            << vowels << \"\\n\";",
      "}"
    ].join("\n") },
    { group: "Data and structure", id: "functions", label: "Functions", file: "functions.cpp", code: [
      "#include <iostream>",
      "#include <string>",
      "",
      "// void: does a job, returns nothing",
      "void showLine(int length) {",
      "  std::cout << std::string(length, '-')",
      "            << \"\\n\";",
      "}",
      "",
      "// int: sends a whole number back",
      "int area(int width, int height) {",
      "  return width * height;",
      "}",
      "",
      "int main() {",
      "  showLine(20);",
      "  std::cout << \"The area is \"",
      "            << area(6, 4) << \"\\n\";",
      "  showLine(20);",
      "}"
    ].join("\n") },
    { group: "Data and structure", id: "struct", label: "A list of structs", file: "pupils.cpp", code: [
      "#include <iostream>",
      "#include <string>",
      "#include <vector>",
      "",
      "// A struct groups related values",
      "struct Pupil {",
      "  std::string name;",
      "  int age;",
      "};",
      "",
      "int main() {",
      "  std::vector<Pupil> pupils = {",
      "      {\"Ana\", 12},",
      "      {\"Ben\", 13},",
      "      {\"Chen\", 12}};",
      "",
      "  for (const Pupil& p : pupils) {",
      "    std::cout << p.name << \" is \"",
      "              << p.age << \"\\n\";",
      "  }",
      "}"
    ].join("\n") },
    { group: "Files, classes and sorting", id: "file", label: "Save and read a file", file: "save_file.cpp", code: [
      "#include <fstream>",
      "#include <iostream>",
      "#include <string>",
      "",
      "int main() {",
      "  // Write two lines to a file",
      "  std::ofstream out(\"scores.txt\");",
      "  out << \"Ana 78\\n\";",
      "  out << \"Ben 64\\n\";",
      "  out.close();",
      "",
      "  // Read them back, line by line",
      "  std::ifstream in(\"scores.txt\");",
      "  if (!in) {",
      "    std::cout << \"Cannot open file\\n\";",
      "    return 1;",
      "  }",
      "  std::string line;",
      "  while (std::getline(in, line)) {",
      "    std::cout << line << \"\\n\";",
      "  }",
      "}"
    ].join("\n") },
    { group: "Files, classes and sorting", id: "class", label: "Class: a bank account", file: "bank_account.cpp", code: [
      "#include <iostream>",
      "",
      "class Account {",
      " public:",
      "  void deposit(int amount) {",
      "    if (amount > 0) {",
      "      balance += amount;",
      "    }",
      "  }",
      "",
      "  bool withdraw(int amount) {",
      "    if (amount <= 0 ||",
      "        amount > balance) {",
      "      return false;",
      "    }",
      "    balance -= amount;",
      "    return true;",
      "  }",
      "",
      "  int getBalance() const {",
      "    return balance;",
      "  }",
      "",
      " private:",
      "  int balance = 0;  // hidden outside",
      "};",
      "",
      "int main() {",
      "  Account account;",
      "  account.deposit(50);",
      "  if (!account.withdraw(80)) {",
      "    std::cout << \"Not enough money\\n\";",
      "  }",
      "  account.withdraw(20);",
      "  std::cout << \"Balance: \"",
      "            << account.getBalance()",
      "            << \"\\n\";",
      "}"
    ].join("\n") },
    { group: "Files, classes and sorting", id: "sort", label: "Sort with a lambda", file: "sort_names.cpp", code: [
      "#include <algorithm>",
      "#include <iostream>",
      "#include <string>",
      "#include <vector>",
      "",
      "int main() {",
      "  std::vector<std::string> names = {",
      "      \"Chen\", \"Bartholomew\",",
      "      \"Ana\", \"Priya\"};",
      "",
      "  // A lambda is a small function with",
      "  // no name. This one puts the",
      "  // shortest name first.",
      "  std::sort(",
      "      names.begin(), names.end(),",
      "      [](const std::string& a,",
      "         const std::string& b) {",
      "        return a.size() < b.size();",
      "      });",
      "",
      "  for (const std::string& name : names) {",
      "    std::cout << name << \"\\n\";",
      "  }",
      "}"
    ].join("\n") }
  ];

  var STORE_KEY = "computelounge-cpp-editor-v1";
  var SIZES = [10, 12, 14, 16, 18, 20, 24, 28, 32];   // text sizes in px for A- and A+
  var COARSE = window.matchMedia && window.matchMedia("(pointer: coarse)").matches;
  var MAX_OUTPUT = 200000;                     // characters kept in the output box
  var MAX_FILE = 500 * 1024;                   // largest code file that can be opened
  var MAX_DATA = 1024 * 1024;                  // largest file that can be added for a program to read
  var MAX_VIEW = 20000;                        // characters of a file shown by View
  var LONG_RUN_S = 10;                         // seconds of running before the "still running" note

  function $(selector) { return root.querySelector(selector); }

  function escapeHtml(text) {
    return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function element(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined) { e.textContent = text; }
    return e;
  }

  var statusLine = $("[data-status]");
  var statusText = $("[data-status-text]");
  var restoreBtn = $("[data-restore]");
  function say(text, bad) {
    statusText.textContent = text;
    statusLine.classList.toggle("ce-bad", !!bad);
  }

  /* ---------- 2. The code box ---------- */

  var panel = $("[data-panel]");
  var gutter = element("pre", "ce-gutter");
  gutter.setAttribute("aria-hidden", "true");
  var wrap = element("div", "ce-codewrap");
  var pre = element("pre", "ce-highlight");
  pre.setAttribute("aria-hidden", "true");
  var area = element("textarea", "ce-area");
  area.setAttribute("aria-label", "C++ code");
  area.setAttribute("aria-describedby", "cpp-keynote");
  area.setAttribute("wrap", "off");
  area.setAttribute("spellcheck", "false");
  area.setAttribute("autocomplete", "off");
  area.setAttribute("autocapitalize", "off");
  area.setAttribute("autocorrect", "off");
  var measure = element("div", "ce-measure");   // invisible copy of the text, used to count how many rows each line takes when Wrap is on
  measure.setAttribute("aria-hidden", "true");
  wrap.appendChild(pre);
  wrap.appendChild(area);
  wrap.appendChild(measure);
  panel.appendChild(gutter);
  panel.appendChild(wrap);

  var errorLine = 0;        // line number marked in red in the gutter (0 = none)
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
    pre.innerHTML = window.CppHelp.colour(text) + "\n";   // the extra line keeps the last empty line the same height as the textarea
    var lines = text.split("\n"), numbers = [];
    measureRows(lines);
    for (var i = 1; i <= lines.length; i++) {
      numbers.push(i === errorLine ? "<span class=\"py-errline\">" + i + "</span>" : String(i));
      for (var extra = rowCount[i - 1] - 1; extra > 0; extra--) { numbers.push(""); }
    }
    gutter.innerHTML = numbers.join("\n");
    syncScroll();
  }

  function syncScroll() {
    pre.scrollTop = area.scrollTop;
    pre.scrollLeft = area.scrollLeft;
    gutter.scrollTop = area.scrollTop;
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

  // The line without a // comment (one that is not inside quotes).
  function stripComment(line) {
    var q = null;
    for (var i = 0; i < line.length; i++) {
      var ch = line.charAt(i);
      if (q) { if (ch === "\\") { i++; } else if (ch === q) { q = null; } }
      else if (ch === "\"" || ch === "'") { q = ch; }
      else if (ch === "/" && line.charAt(i + 1) === "/") { return line.slice(0, i); }
    }
    return line;
  }

  function onKey(event) {
    if ((event.ctrlKey || event.metaKey) && event.key === "Enter") { event.preventDefault(); run(); return; }
    if (event.key === "Escape") { escapeArmed = true; return; }
    if (event.key === "Tab" && !event.ctrlKey && !event.altKey && !event.metaKey) {
      if (escapeArmed) { escapeArmed = false; return; }
      event.preventDefault();
      if (event.shiftKey) {
        // Shift+Tab takes up to two spaces off the start of the line
        var start = currentLineStart();
        var spaces = /^ {0,2}/.exec(area.value.slice(start))[0].length;
        if (spaces) {
          var keep = area.selectionStart;
          area.setSelectionRange(start, start + spaces);
          typeText("");
          area.setSelectionRange(Math.max(start, keep - spaces), Math.max(start, keep - spaces));
        }
      } else {
        typeText("  ");
      }
      return;
    }
    if (event.key === "Enter" && !event.shiftKey && !event.altKey && !event.ctrlKey && !event.metaKey && !event.isComposing) {
      // Enter keeps the indent of the line, and adds two spaces after a line that ends with {
      var before = area.value.slice(currentLineStart(), area.selectionStart);
      var indent = /^[ \t]*/.exec(before)[0];
      var opens = /\{\s*$/.test(stripComment(before));
      var inner = opens ? indent + "  " : indent;
      event.preventDefault();
      if (area.value.charAt(area.selectionEnd) === "}" && before.trim()) {
        // The } goes on its own line, and the cursor on a new line above it
        var outer = opens ? indent : indent.slice(0, -2);
        typeText("\n" + inner + "\n" + outer);
        var at = area.selectionStart - outer.length - 1;
        area.setSelectionRange(at, at);
      } else {
        typeText("\n" + inner);
      }
      return;
    }
    escapeArmed = false;
  }

  // Typing } on a line that has only spaces takes one level of indent off first. "beforeinput" also works with phone keyboards.
  var outdenting = false;
  area.addEventListener("beforeinput", function (event) {
    if (outdenting || event.inputType !== "insertText" || event.data !== "}" || area.selectionStart !== area.selectionEnd) { return; }
    var end = area.selectionStart, before = area.value.slice(currentLineStart(), end);
    if (!/^ +$/.test(before)) { return; }
    event.preventDefault();
    outdenting = true;
    area.setSelectionRange(end - Math.min(2, before.length), end);
    typeText("}");
    outdenting = false;
  });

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

  /* ---------- 3. Output box ---------- */

  var consoleBox = $("[data-console]");
  var pending = [];          // [class, text] pieces not yet on the page. Class "" is normal output, "cpp-err" is std::cerr
  var flushQueued = false;
  var totalChars = 0;

  function flush() {
    flushQueued = false;
    if (!pending.length) { return; }
    var inputBox = consoleBox.querySelector(".py-inwrap");
    pending.forEach(function (piece) {
      var node = piece[0] ? element("span", piece[0], piece[1]) : document.createTextNode(piece[1]);
      consoleBox.insertBefore(node, inputBox);   // insertBefore(null) adds at the end
      totalChars += piece[1].length;
    });
    pending = [];
    // Keep the box from growing without limit (printing inside an endless loop)
    while (totalChars > MAX_OUTPUT && consoleBox.firstChild && consoleBox.firstChild !== inputBox) {
      var first = consoleBox.firstChild, length = first.textContent.length, extra = totalChars - MAX_OUTPUT;
      if (length > extra) { first.textContent = first.textContent.slice(extra); totalChars -= extra; }
      else { consoleBox.removeChild(first); totalChars -= length; }
    }
    consoleBox.scrollTop = consoleBox.scrollHeight;
  }

  function write(text, isError) {
    var cls = isError ? "cpp-err" : "", last = pending[pending.length - 1];
    if (last && last[0] === cls) { last[1] += text; } else { pending.push([cls, text]); }
    if (!flushQueued) { flushQueued = true; requestAnimationFrame(flush); }
  }

  function writeError(text) {
    flush();
    if (consoleBox.textContent && !/\n$/.test(consoleBox.textContent)) { consoleBox.appendChild(document.createTextNode("\n")); }
    consoleBox.appendChild(element("span", "py-errtext", text));
    consoleBox.scrollTop = consoleBox.scrollHeight;
  }

  function clearConsole() {
    pending = [];
    totalChars = 0;
    consoleBox.textContent = "";
    note = null;
  }

  function removeInput() {
    var box = consoleBox.querySelector(".py-inwrap");
    if (box) { box.remove(); }
    waiting = false;
  }

  var waiting = false;   // true while the program waits for a line to be typed

  // The program wants a line: shows a text box at the end of the output. Enter sends the answer.
  function askInput(answer) {
    flush();
    var label = element("label", "py-inwrap");
    var box = element("input", "py-in");
    box.type = "text";
    box.setAttribute("autocomplete", "off");
    box.setAttribute("autocapitalize", "off");
    box.setAttribute("spellcheck", "false");
    label.appendChild(element("span", "visually-hidden", "Type your answer, then press Enter"));
    label.appendChild(box);
    consoleBox.appendChild(label);
    consoleBox.scrollTop = consoleBox.scrollHeight;
    waiting = true;
    waitStarted = Date.now();
    box.addEventListener("keydown", function (event) {
      if (event.key !== "Enter" || event.isComposing) { return; }
      event.preventDefault();
      var value = box.value;
      removeInput();
      waitedMs += Date.now() - waitStarted;
      write(value + "\n");
      flush();
      say("Running…");
      answer(value);
    });
    say("Waiting for your answer in the output box.");
    // The answer box opens the phone keyboard, which covers the output. Once the keyboard has finished opening, scroll the box above it.
    // It runs again when the box is tapped (some phones only open the keyboard on a tap).
    var showBox = function () { consoleBox.scrollTop = consoleBox.scrollHeight; SR.revealAboveKeyboard(box); };
    box.addEventListener("focus", showBox);
    box.focus({ preventScroll: true });
    if (document.activeElement !== box) { showBox(); }
  }

  // A line in the output box about what the editor is doing ("Compiling…"), with a small turning ring. It is removed before the program runs.
  var note = null;
  function showNote(text) {
    if (!note) {
      note = element("span", "cpp-note");
      note.appendChild(element("span", "cpp-spin"));
      note.lastChild.setAttribute("aria-hidden", "true");
      note.appendChild(element("span", "cpp-note-text"));
      note.appendChild(element("span", "cpp-secs"));
      note.lastChild.setAttribute("aria-hidden", "true");   // a screen reader does not read the seconds again and again
      consoleBox.appendChild(note);
    }
    if (note.children[1].textContent !== text) { note.children[1].textContent = text; }
  }
  function removeNote() {
    clearInterval(secondsTimer);
    if (note) { note.remove(); note = null; }
  }

  /* ---------- 4. Getting C++ ready ---------- */

  var loadBox = $("[data-load]");
  var loadBar = $("[data-load-bar]");
  var loadText = $("[data-load-text]");
  var isReady = false;       // the compiler is loaded and started
  var listening = false;     // onState has been given to CppRun.load (it stays for later loads)
  var loadWords = "Getting C++ ready…";

  // The bar keeps its room after it has finished (it only turns invisible), so nothing on the page jumps. The next Run takes the room away.
  function showLoad(text, part, total) {
    loadBox.hidden = false;
    loadBox.classList.remove("is-done", "is-failed");
    loadText.textContent = text;
    if (total) { loadBar.max = total; loadBar.value = part; } else { loadBar.removeAttribute("value"); }
  }

  function onLoadState(state) {
    if (state.state === "download") {
      var mb = function (n) { return Math.round(n / 1e6); };
      loadWords = "Getting C++ ready: " + mb(state.loaded) + " of " + mb(state.total) + " MB. You only wait for this once.";
      showLoad(loadWords, state.loaded, state.total);
    } else if (state.state === "starting") {
      loadWords = "Starting C++…";
      showLoad(loadWords);
    } else if (state.state === "ready") {
      isReady = true;
      loadBox.classList.add("is-done");
    }
    if (note && running && !isReady) { showNote(loadWords + " Your program will run by itself."); }
  }

  // Resolves when the compiler is ready. Safe to call again: after a failure it tries again.
  function getReady() {
    var first = !listening;
    listening = true;
    return window.CppRun.load(first ? onLoadState : undefined).then(function () {
      isReady = true;
      loadBox.classList.add("is-done");
    }, function (error) {
      isReady = false;
      loadWords = "Getting C++ ready…";
      loadBox.hidden = false;
      loadBox.classList.remove("is-done");
      loadBox.classList.add("is-failed");
      loadText.textContent = "C++ could not be loaded. Click Run to try again.";
      throw error;
    });
  }

  /* ---------- 5. Running ---------- */

  var runBtn = $("[data-run]");
  var stopBtn = $("[data-stop]");
  var supported = window.CppRun.supported();
  var running = false;
  var runNumber = 0;            // goes up on each Run and Stop, so an old compile or run that finishes late is ignored
  var compiling = Promise.resolve();   // the compiler takes one program at a time
  var runStarted = 0, waitStarted = 0, waitedMs = 0, longTimer = null, secondsTimer = null;

  function setRunning(state) {
    running = state;
    runBtn.disabled = state || !supported;
    stopBtn.disabled = !state;
    root.classList.toggle("py--running", state);
    clearInterval(longTimer);
    clearInterval(secondsTimer);
  }

  // Run is orange (the next button to press) until the code has been run, and again after every change, as in js/code-editor.js.
  function markRunNext(on) {
    if (on && supported) { runBtn.setAttribute("data-runfirst", ""); } else { runBtn.removeAttribute("data-runfirst"); }
  }

  var SR = window.ScrollReveal;   // js/scroll-reveal.js: the same glide-to-the-result helpers the course editors use
  var outputLabel = document.getElementById("cpp-output-label");

  // Compiles after any compile that Stop left behind has ended. Gives null if this run has been stopped in the meantime.
  function compileInTurn(code, number) {
    var result = compiling.then(function () { return number === runNumber ? window.CppRun.compile(code) : null; });
    compiling = result.catch(function () {});
    return result;
  }

  function run() {
    if (running || !supported) { return; }
    var typing = SR.keyboardOpen();   // measured before the keyboard closes (Android moves focus to the button, so focus alone is not enough)
    typing = SR.closeKeyboard() || typing;
    markRunNext(false);
    var code = area.value, number = ++runNumber;
    errorLine = 0;
    paint();
    helpBox.hidden = true;
    showTips([]);
    clearFiles();
    clearConsole();
    setRunning(true);
    if (isReady) { loadBox.hidden = true; }
    else {
      showLoad(loadWords);
      showNote(loadWords + " Your program will run by itself.");
      say("Getting C++ ready…");
    }
    // As in the course editors: close the keyboard and glide (smoothly) to the output, so the visitor sees the program from the first line.
    var shown = SR.reveal(consoleBox, typing, outputLabel);
    getReady().then(function () {
      if (number !== runNumber) { return; }
      var began = Date.now(), secs;
      showNote("Compiling…");
      secs = note.lastChild;
      say("Compiling…");
      secondsTimer = setInterval(function () {
        var s = Math.floor((Date.now() - began) / 1000);
        if (s >= 2) { secs.textContent = " " + s + " s"; }
      }, 500);
      compileInTurn(code, number).then(function (result) {
        if (number !== runNumber) { return null; }
        if (!result.ok) { removeNote(); showCompileError(result, code); return null; }
        return shown.then(function (moved) { return moved ? SR.pause(150) : null; }).then(function () {
          if (number === runNumber) { startProgram(result, code, number); }
        });
      }).catch(function () {
        if (number !== runNumber) { return; }
        isReady = false;   // the compiler stopped: the next Run starts a new one
        removeNote();
        setRunning(false);
        say("The compiler stopped. Your device may be low on memory. Close other tabs, then click Run again.", true);
      });
    }, function () {
      if (number !== runNumber) { return; }
      removeNote();
      setRunning(false);
      say("C++ could not be loaded. Check your internet connection and click Run again.", true);
      write("C++ could not be loaded. Check your internet connection and click Run again.\n", true);
    });
  }

  function startProgram(result, code, number) {
    removeNote();
    setRunning(true);   // also ends the seconds counter
    showTips(window.CppHelp.warnings(result, code) || []);
    say("Running…");
    runStarted = Date.now();
    waitedMs = 0;
    longTimer = setInterval(function () {
      var busy = Date.now() - runStarted - waitedMs - (waiting ? Date.now() - waitStarted : 0);
      if (!waiting && busy > LONG_RUN_S * 1000) {
        say("Still running after " + LONG_RUN_S + " seconds. If your program is stuck in a loop that never ends, click Stop.");
        clearInterval(longTimer);
      }
    }, 1000);
    window.CppRun.run(result.module, { ask: askInput, write: write, files: addedData() }).then(function (r) {
      if (number !== runNumber) { return; }
      flush();
      removeInput();
      showMadeFiles(r.files);
      if (r.end === "crash") { showCrash(r.crash, code); return; }
      setRunning(false);
      say(r.code ? "Program finished. It returned the code " + r.code + "." : "Program finished.");
    });
  }

  function stop() {
    if (!running) { return; }
    runNumber++;
    window.CppRun.stop();
    removeNote();
    flush();
    removeInput();
    setRunning(false);
    say("Program stopped.");
  }

  /* ---------- 6. Errors, crashes and tips ---------- */

  var helpBox = $("[data-help]");
  var helpText = $("[data-help-text]");
  var gotoBtn = $("[data-goto]");
  var fullMessage = $("[data-fullmsg]");
  var tipsBox = $("[data-tips]");
  var tipsTitle = $("[data-tips-title]");
  var tipsList = $("[data-tips-list]");

  // The red line in the output, the red line number and the yellow help box. info: { line, text, html } from js/cpp-help.js.
  function showError(info, status) {
    var line = info.line || 0;
    writeError((line ? "Error on line " + line + ": " : "Error: ") + info.text);
    setRunning(false);
    showTips([]);
    say(status + (line ? " on line " + line : "") + ".", true);
    helpText.innerHTML = info.html;
    gotoBtn.hidden = !line;
    gotoBtn.textContent = line ? "Show me line " + line : "";
    gotoBtn.setAttribute("data-line", line || "");
    helpBox.hidden = false;
    errorLine = line;
    paint();
    SR.reveal(helpBox);   // the yellow help box is under the output: glide down to it (nothing moves if it is already on screen)
  }

  function showCompileError(result, code) {
    var info = window.CppHelp.forCompile(result, code) || { line: 0, text: "The program could not be compiled.", html: "", more: 0 };
    if (info.more > 0) {
      info.html += "<p><strong>Fix this one first.</strong> " + (info.more === 1 ? "There is 1 more error after it, and it may go away." :
        "There are " + info.more + " more errors after it, and some may go away.") + "</p>";
    }
    fullMessage.hidden = !result.log;
    fullMessage.open = false;
    fullMessage.querySelector("pre").textContent = result.log;
    showError(info, "Your program did not run, because of an error");
  }

  function showCrash(crash, code) {
    fullMessage.hidden = true;
    showError(window.CppHelp.forCrash(crash, code), "Your program stopped because of an error");
  }

  // Warnings from the compiler: the program still runs, so they are shown calmly under the output.
  function showTips(tips) {
    tipsList.textContent = "";
    tipsBox.hidden = !tips.length;
    tipsTitle.textContent = tips.length > 1 ? "Tips" : "Tip";
    tips.forEach(function (tip) {
      var item = element("li");
      var words = element("div");
      words.innerHTML = tip.html || "<p>" + escapeHtml(tip.text) + "</p>";
      item.appendChild(words);
      if (tip.line) {
        var button = element("button", "quiz-button pdf-secondary py-goto", "Show me line " + tip.line);
        button.type = "button";
        button.addEventListener("click", function () { jumpTo(tip.line); });
        item.appendChild(button);
      }
      tipsList.appendChild(item);
    });
  }

  function jumpTo(n) {
    goToLine(n);
    area.scrollIntoView({ block: "nearest" });
  }

  /* ---------- 7. Files that programs read and write ----------
     Files live in memory for one run. Added files are given to every run as they were added; files a program made or changed
     are listed after the run. */

  var filesBox = $("[data-files]");
  var filesList = $("[data-files-list]");
  var filesCount = $("[data-files-count]");
  var addInput = $("[data-addfile]");
  var added = {};            // name -> bytes the visitor added
  var made = {};             // name -> bytes the last run made or changed
  var openedByRun = false;

  function addedData() {
    var data = {};
    Object.keys(added).forEach(function (name) { data[name] = added[name]; });
    return data;
  }

  function sameBytes(a, b) {
    if (a.length !== b.length) { return false; }
    for (var i = 0; i < a.length; i++) { if (a[i] !== b[i]) { return false; } }
    return true;
  }

  function sizeText(bytes) {
    if (bytes === 1) { return "1 byte"; }
    return bytes < 1024 ? bytes + " bytes" : (bytes / 1024).toFixed(1) + " KB";
  }

  // The bytes as text, or null if the file is not text.
  function asText(bytes) {
    try {
      var text = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
      return /[\x00-\x08\x0e-\x1f]/.test(text) ? null : text;
    } catch (e) { return null; }
  }

  function download(blob, name) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
  }

  function fileButton(text, name, action) {
    var button = element("button", "quiz-button pdf-secondary", text);
    button.type = "button";
    button.setAttribute("aria-label", text + " " + name);
    button.addEventListener("click", action);
    return button;
  }

  function fileRow(name) {
    var mine = added[name] !== undefined, changed = made[name] !== undefined;
    var bytes = changed ? made[name] : added[name];
    var item = element("li");
    var row = element("div", "cpp-filerow");
    row.appendChild(element("span", "cpp-filename", name));
    row.appendChild(element("span", "cpp-filesize", sizeText(bytes.length) + (mine ? ", added by you" + (changed ? ", changed by your program" : "") : "")));
    var view = element("pre", "cpp-fileview");
    view.hidden = true;
    view.tabIndex = 0;
    var viewBtn = fileButton("View", name, function () {
      var text = asText(bytes);
      view.hidden = !view.hidden;
      view.textContent = text === null ? "This file is not text, so it cannot be shown." :
        text.length > MAX_VIEW ? text.slice(0, MAX_VIEW) + "\n… (download the file to see the rest)" : text || "(the file is empty)";
      viewBtn.textContent = view.hidden ? "View" : "Hide";
      viewBtn.setAttribute("aria-label", viewBtn.textContent + " " + name);
    });
    row.appendChild(viewBtn);
    row.appendChild(fileButton("Download", name, function () { download(new Blob([bytes]), name.split("/").pop()); }));
    if (mine) {
      row.appendChild(fileButton("Remove", name, function () {
        delete added[name];
        delete made[name];
        drawFiles();
        say("Removed " + name + ".");
      }));
    }
    item.appendChild(row);
    item.appendChild(view);
    return item;
  }

  function drawFiles() {
    var names = Object.keys(added).concat(Object.keys(made).filter(function (n) { return added[n] === undefined; })).sort();
    filesList.textContent = "";
    names.forEach(function (name) { filesList.appendChild(fileRow(name)); });
    filesCount.textContent = names.length ? " (" + names.length + ")" : "";
  }

  function clearFiles() {
    if (!Object.keys(made).length) { return; }
    made = {};
    drawFiles();
  }

  function showMadeFiles(files) {
    made = {};
    var any = false;
    Object.keys(files).forEach(function (name) {
      if (added[name] === undefined || !sameBytes(added[name], files[name])) { made[name] = files[name]; any = true; }
    });
    drawFiles();
    if (any) {
      if (!filesBox.open) { openedByRun = true; filesBox.open = true; }
    } else if (openedByRun && !Object.keys(added).length) {
      openedByRun = false;
      filesBox.open = false;
    }
  }

  addInput.addEventListener("change", function () {
    var file = addInput.files && addInput.files[0];
    addInput.value = "";
    if (!file) { return; }
    if (file.size > MAX_DATA) { say("“" + file.name + "” is too big. Files up to 1 MB can be added.", true); return; }
    var reader = new FileReader();
    reader.onload = function () {
      added[file.name] = new Uint8Array(reader.result);
      delete made[file.name];
      drawFiles();
      say("Added " + file.name + ". Your program can open it by that name.");
    };
    reader.onerror = function () { say("“" + file.name + "” could not be read.", true); };
    reader.readAsArrayBuffer(file);
  });

  /* ---------- 8. Opening and downloading code, code inside a link ---------- */

  var fileInput = $("[data-file]");
  var nameBox = $("[data-filename]");
  var previous = null;   // code and file name before the last example, file or link replaced them

  function cleanName(name) {
    name = String(name || "").trim().replace(/[^A-Za-z0-9 ._-]/g, "").replace(/\s+/g, "_");
    if (!name) { name = "program"; }
    if (!/\.(cpp|cc|cxx|h|hpp)$/i.test(name)) { name = name.replace(/\.[^.]*$/, "") + ".cpp"; }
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
    showTips([]);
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
  var group = null;
  EXAMPLES.forEach(function (ex) {
    if (!group || group.label !== ex.group) {
      group = element("optgroup");
      group.label = ex.group;
      examples.appendChild(group);
    }
    var option = element("option", "", ex.label);
    option.value = ex.id;
    group.appendChild(option);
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
    download(new Blob([area.value.replace(/\n?$/, "\n")], { type: "text/x-c++src" }), name);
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
          (link.length > 8000 ? " The link is very long, so some apps may cut it short. For long programs, send the .cpp file instead." : ""));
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
      try { name = cleanName(decodeURIComponent(parts.name || "")); } catch (e) { name = "program.cpp"; }
      replaceCode(code, name, "Opened the code from the link. Click Run to try it.");
    }).catch(function () {
      say("The code in this link could not be opened. The link may be cut short, or this browser is too old to read it.", true);
    });
  }
  /* ---------- 9. Text size, full screen, drag bar, saving, Reset and start-up ---------- */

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
        if (SIZES.indexOf(data.px) !== -1) { sizeIndex = SIZES.indexOf(data.px); }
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
      replaceCode(STARTER, "program.cpp", "The code is back to the starter program.");
      clearConsole();
    });
  });

  runBtn.addEventListener("click", run);
  stopBtn.addEventListener("click", stop);
  gotoBtn.addEventListener("click", function () {
    var n = parseInt(gotoBtn.getAttribute("data-line"), 10);
    if (n) { jumpTo(n); }
  });

  var saved = load();
  area.value = saved === null ? STARTER : saved;
  // The compiler is fetched in the background once the page is quiet, so the first Run starts quickly.
  // Not on mobile data or with Data Saver on: 36 MB then waits for the first Run.
  var net = navigator.connection;
  var early = supported && !(net && (net.saveData || net.type === "cellular"));
  markRunNext(true);
  setRunning(false);
  if (!supported) { $("[data-old]").hidden = false; }
  if (early) { showLoad(loadWords); }
  applyWrap();
  applySize();
  root.hidden = false;
  syncScroll();
  openFromLink();
  window.addEventListener("hashchange", openFromLink);

  if (early) {
    var idle = window.requestIdleCallback || function (fn) { return setTimeout(fn, 2500); };
    window.addEventListener("load", function () { idle(function () { getReady().catch(function () { /* the bar says so; Run tries again */ }); }); });
  }
}());
