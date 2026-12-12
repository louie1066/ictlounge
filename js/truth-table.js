/* Truth Table Generator (content/tools/truth-table.html).
   Reads a logic expression such as "X = (A AND B) OR NOT C", works out the output for every mix of 0s and 1s
   on the inputs, and draws the truth table. Working columns show each part of the expression on its own. */
(function () {
  "use strict";

  var MAX_INPUTS = 6;  // 6 inputs = 64 rows; more would be too long to read

  // Words and symbols the visitor can type, and the operator each one stands for.
  var WORDS = { AND: "AND", OR: "OR", NOT: "NOT", XOR: "XOR", NAND: "NAND", NOR: "NOR" };
  var SYMBOLS = {
    "!": "NOT", "~": "NOT", "¬": "NOT",
    "&": "AND", ".": "AND", "*": "AND", "∧": "AND", "·": "AND",
    "|": "OR", "+": "OR", "∨": "OR",
    "^": "XOR", "⊕": "XOR"
  };

  // A friendly error: the message is shown to the visitor as it is.
  function Problem(text) { this.text = text; }

  // 1. Split the text into tokens: inputs (single letters), operators and brackets.
  function tokenise(text) {
    var tokens = [], i = 0;
    while (i < text.length) {
      var ch = text[i];
      if (/\s/.test(ch)) { i++; continue; }
      if (/[A-Za-z]/.test(ch)) {
        var word = "";
        while (i < text.length && /[A-Za-z]/.test(text[i])) { word += text[i]; i++; }
        var upper = word.toUpperCase();
        if (WORDS[upper]) { tokens.push({ type: "op", op: WORDS[upper] }); }
        else if (word.length === 1) { tokens.push({ type: "input", name: upper }); }
        else {
          throw new Problem("“" + word + "” is not a word the tool knows. Use single letters for the inputs (A, B, C), " +
            "and AND, OR, NOT, XOR, NAND or NOR between them, with spaces, for example A AND B.");
        }
        continue;
      }
      if (ch === "(" || ch === ")") { tokens.push({ type: ch }); i++; continue; }
      if (SYMBOLS[ch]) { tokens.push({ type: "op", op: SYMBOLS[ch] }); i++; continue; }
      throw new Problem("The tool does not know the character “" + ch + "”. Use letters, brackets and the words AND, OR, NOT, XOR, NAND or NOR.");
    }
    return tokens;
  }

  // 2. Build a tree from the tokens. Without brackets, NOT is worked out first, then AND and NAND,
  //    then XOR, then OR and NOR (each level calls the one below it).
  function parse(tokens) {
    var pos = 0;
    function peek() { return tokens[pos]; }
    function isOp(names) { var t = peek(); return t && t.type === "op" && names.indexOf(t.op) !== -1; }

    function binaryLevel(names, next) {
      return function () {
        var left = next();
        while (isOp(names)) {
          var op = tokens[pos++].op;
          left = { op: op, a: left, b: next() };
        }
        return left;
      };
    }

    function notLevel() {
      if (isOp(["NOT"])) { pos++; return { op: "NOT", a: notLevel() }; }
      return primary();
    }

    function primary() {
      var t = peek();
      if (!t) { throw new Problem("The expression ends too soon. Add an input (such as A) after the last word."); }
      if (t.type === "input") { pos++; return { input: t.name }; }
      if (t.type === "(") {
        pos++;
        var inside = orLevel();
        if (!peek() || peek().type !== ")") { throw new Problem("A bracket is opened but not closed. Add a ) to close it."); }
        pos++;
        return inside;
      }
      if (t.type === ")") { throw new Problem("There is a ) with nothing before it, or a bracket that was never opened."); }
      throw new Problem(t.op + " needs an input before it. For example, write A " + t.op + " B, not " + t.op + " B on its own.");
    }

    var andLevel = binaryLevel(["AND", "NAND"], notLevel);
    var xorLevel = binaryLevel(["XOR"], andLevel);
    var orLevel = binaryLevel(["OR", "NOR"], xorLevel);

    if (tokens.length === 0) { throw new Problem("Type an expression, such as A AND B."); }
    var tree = orLevel();
    if (pos < tokens.length) {
      var extra = tokens[pos];
      if (extra.type === ")") { throw new Problem("There is a ) that was never opened. Check your brackets."); }
      throw new Problem("Two inputs or brackets are next to each other with no word between them. Add AND, OR or another word between them.");
    }
    return tree;
  }

  // Work out the output (0 or 1) of a tree for one row of input values, such as { A: 1, B: 0 }.
  function evaluate(node, values) {
    if (node.input) { return values[node.input]; }
    var a = evaluate(node.a, values);
    if (node.op === "NOT") { return 1 - a; }
    var b = evaluate(node.b, values);
    switch (node.op) {
      case "AND": return a & b;
      case "OR": return a | b;
      case "XOR": return a ^ b;
      case "NAND": return 1 - (a & b);
      case "NOR": return 1 - (a | b);
    }
    return 0;
  }

  // The tree written back as text. Every part with two inputs gets brackets when it sits inside another part,
  // so the order of working is always clear.
  function describe(node, inside) {
    if (node.input) { return node.input; }
    var text = node.op === "NOT"
      ? "NOT " + describe(node.a, true)
      : describe(node.a, true) + " " + node.op + " " + describe(node.b, true);
    return inside && node.op !== "NOT" ? "(" + text + ")" : text;
  }

  // The inputs used (sorted A to Z) and the parts to show as working columns (worked out first, listed first).
  function collect(tree) {
    var inputs = {}, parts = [], seen = {};
    (function walk(node) {
      if (node.input) { inputs[node.input] = true; return; }
      walk(node.a);
      if (node.b) { walk(node.b); }
      var text = describe(node, false);
      if (!seen[text]) { seen[text] = true; parts.push({ node: node, text: text }); }
    })(tree);
    return { inputs: Object.keys(inputs).sort(), parts: parts };
  }

  // Split "X = ..." into the output name and the expression. The "X =" part is optional.
  function splitName(text) {
    var m = /^\s*([A-Za-z][A-Za-z0-9]{0,9})\s*=(.*)$/.exec(text);
    if (m) { return { name: m[1].toUpperCase(), expression: m[2] }; }
    if (text.indexOf("=") !== -1) { throw new Problem("Put the output name before the = sign, for example X = A AND B."); }
    return { name: "X", expression: text };
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined) { e.textContent = text; }
    return e;
  }

  function setUp(root) {
    var input = root.querySelector("[data-input]");
    var example = root.querySelector("[data-example]");
    var working = root.querySelector("[data-working]");
    var output = root.querySelector("[data-output]");
    var message = root.querySelector("[data-message]");
    var note = root.querySelector("[data-note]");
    var copyButton = root.querySelector("[data-copy]");
    var startValue = input.value;
    var lastRows = null;   // the table as rows of text, for Copy table

    function showMessage(text, isError) {
      message.textContent = text;
      message.classList.toggle("nt-error", !!isError);
    }

    function update() {
      showMessage("", false);
      output.innerHTML = "";
      note.textContent = "";
      lastRows = null;
      copyButton.disabled = true;

      var built;
      try {
        if (input.value.trim() === "") { throw new Problem("Type an expression, such as A AND B."); }
        var split = splitName(input.value);
        var tree = parse(tokenise(split.expression));
        var found = collect(tree);
        if (found.inputs.indexOf(split.name) !== -1) {
          throw new Problem("The output is called " + split.name + ", which is also an input. Give the output a different letter, such as X or Q.");
        }
        if (found.inputs.length > MAX_INPUTS) {
          throw new Problem("This has " + found.inputs.length + " inputs. The tool takes up to " + MAX_INPUTS + " inputs (64 rows).");
        }
        built = { name: split.name, tree: tree, inputs: found.inputs, parts: found.parts };
      } catch (err) {
        if (err instanceof Problem) { showMessage(err.text, true); return; }
        throw err;
      }
      drawTable(built);
    }

    function drawTable(t) {
      var showWorking = working.checked;
      // Working columns: every part except the last one, which is the output itself.
      var middle = showWorking ? t.parts.slice(0, -1) : [];
      var whole = describe(t.tree, false);
      var n = t.inputs.length, rowCount = Math.pow(2, n), ones = 0;

      var wrap = el("div", "table-wrap");
      var table = el("table", "lesson-table tt-table");
      var title = "Truth table for " + t.name + " = " + whole;
      table.setAttribute("aria-label", title);  // the visible title sits above the table, not in a caption, so it is not squeezed to the table width

      var head = el("tr");
      var textRows = [[]];
      t.inputs.forEach(function (name) { var th = el("th", "tt-in", name); th.scope = "col"; head.appendChild(th); textRows[0].push(name); });
      middle.forEach(function (part, i) {
        var th = el("th", "tt-work" + (i === 0 ? " tt-first" : ""), part.text);
        th.scope = "col";
        head.appendChild(th);
        textRows[0].push(part.text);
      });
      var outHead = el("th", "tt-out tt-first", t.name);
      outHead.scope = "col";
      outHead.title = t.name + " = " + whole;
      head.appendChild(outHead);
      textRows[0].push(t.name);
      var thead = el("thead");
      thead.appendChild(head);
      table.appendChild(thead);

      // One row for each number from 0 to 2^n - 1, written in binary: A is the left-most (biggest) bit.
      var tbody = el("tbody");
      for (var r = 0; r < rowCount; r++) {
        var values = {}, tr = el("tr"), line = [];
        t.inputs.forEach(function (name, i) {
          values[name] = (r >> (n - 1 - i)) & 1;
          tr.appendChild(el("td", "tt-in", String(values[name])));
          line.push(values[name]);
        });
        middle.forEach(function (part, i) {
          var v = evaluate(part.node, values);
          tr.appendChild(el("td", "tt-work" + (i === 0 ? " tt-first" : ""), String(v)));
          line.push(v);
        });
        var result = evaluate(t.tree, values);
        ones += result;
        tr.appendChild(el("td", "tt-out tt-first" + (result ? " tt-one" : ""), String(result)));
        line.push(result);
        tbody.appendChild(tr);
        textRows.push(line);
      }
      table.appendChild(tbody);
      wrap.appendChild(table);
      output.appendChild(el("p", "tt-caption", title));
      output.appendChild(wrap);

      lastRows = textRows;
      copyButton.disabled = false;
      note.textContent = n + (n === 1 ? " input, so " : " inputs, so ") + rowCount + " rows. " +
        t.name + " is 1 in " + ones + " of the " + rowCount + " rows.";
    }

    // Copy the table as text, with a tab between columns, so it pastes into a spreadsheet or document as a table.
    function copyTable() {
      if (!lastRows) { return; }
      var text = lastRows.map(function (row) { return row.join("\t"); }).join("\n");
      function done() { showMessage("Table copied. Paste it into a document or spreadsheet.", false); }
      function fallback() {
        var box = el("textarea");
        box.value = text;
        box.setAttribute("readonly", "");
        box.style.position = "fixed";
        box.style.opacity = "0";
        document.body.appendChild(box);
        box.select();
        var ok = false;
        try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
        document.body.removeChild(box);
        if (ok) { done(); } else { showMessage("Your browser did not allow copying. Select the table and copy it instead.", true); }
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, fallback);
      } else { fallback(); }
    }

    input.addEventListener("input", function () { example.value = ""; update(); });
    example.addEventListener("change", function () {
      if (example.value) { input.value = example.value; update(); }
    });
    working.addEventListener("change", update);
    copyButton.addEventListener("click", copyTable);
    root.querySelector("[data-reset]").addEventListener("click", function () {
      input.value = startValue;
      example.value = "";
      working.checked = true;
      update();
      input.focus();
    });
    update();
  }

  document.querySelectorAll("[data-truthtable]").forEach(function (root) {
    root.hidden = false;
    setUp(root);
  });
})();
