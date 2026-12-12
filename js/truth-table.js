/* Truth Table Generator (content/tools/truth-table.html).
   Reads a logic expression such as "X = (A AND B) OR NOT C", works out the output for every mix of 0s and 1s
   on the inputs, and draws the truth table. Working columns show each part of the expression on its own. */
(function () {
  "use strict";

  var MAX_INPUTS = 6;  // 6 inputs = 64 rows; more would be too long to read

  // The expression reader is shared with the Logic Gate Simulator (js/logic-expression.js, loaded first).
  var L = window.LogicExpression;
  var Problem = L.Problem, tokenise = L.tokenise, parse = L.parse, evaluate = L.evaluate,
    describe = L.describe, collect = L.collect, splitName = L.splitName;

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
