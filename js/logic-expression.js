/* Logic expressions, shared by the Truth Table Generator (js/truth-table.js) and the Logic Gate Simulator
   (js/logic-gates.js). Reads text such as "X = (A AND B) OR NOT C" into a tree, works out its output and writes it back as text.
   Everything is put on window.LogicExpression. */
(function () {
  "use strict";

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

  window.LogicExpression = { Problem: Problem, tokenise: tokenise, parse: parse, evaluate: evaluate,
    describe: describe, collect: collect, splitName: splitName };
})();
