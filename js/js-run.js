/* JavaScript Basic course (js-course/ pages): running the learner's JavaScript safely. Used by js/html-course.js (the editor,
   data-course="js-course") and by js/js-worker.js (console mode). Exported as window.JsRun (self.JsRun in the worker).

   Parts of this file:
   1. The reader: splits code into words, strings, comments and brackets, keeping each one's line number
   2. The loop guard: adds a check to every loop (and every catch) on the same line, so line numbers never change
   3. Syntax errors: finds the line of a mistake before any code runs
   4. Error help: turns an error from any browser into one plain sentence with its line number
   5. Check your code: common beginner mistakes found by reading the code (curly quotes, Console.log, alert, var...)
   6. The runtime: the guard, the console and the switched-off tools. Its source text is put into the worker and the preview,
      so both run exactly the same code. It must not use anything outside its own function.
   7. Console mode: one Web Worker per run, with Stop and a 3 second limit
   8. Page mode: the preview page (sandbox="allow-scripts", no allow-same-origin) and hidden check pages
   9. Checks for Submit: output, uses, no_var, runs, code_has, code_lacks, dom_text, dom_style, dom_count, dom_class,
      click_then, input_then (both may have "random", a fixed Math.random, and "rounds", more turns on the same page)

   Why this is safe:
   - Console mode runs in a Web Worker: it has no page, no localStorage and no cookies, and fetch, XMLHttpRequest, indexedDB,
     importScripts and the like are deleted before the code runs. The worker is ended with terminate() after 3 seconds or on Stop,
     which the code cannot block.
   - Page mode runs in an iframe with sandbox="allow-scripts" and NOT allow-same-origin, so the page is a different origin from
     the site: it cannot read the site, its storage or its cookies. Without allow-modals, allow-popups and allow-top-navigation it
     cannot show alert or prompt, open windows or take over the tab. A Content-Security-Policy inside the page blocks network
     requests. Messages from it are only shown as plain text.
   - The loop guard stops a loop that runs for more than 2 seconds. eval and new Function are switched off, so code cannot
     build a loop the guard has not seen. */
(function (G) {
  "use strict";

  /* ---------- 1. The reader ---------- */

  var KEYWORDS = ("break case catch class const continue debugger default delete do else export extends false finally for function if " +
    "import in instanceof let new null of return super switch this throw true try typeof undefined var void while with yield async await").split(" ");
  var KW = {};
  KEYWORDS.forEach(function (k) { KW[k] = true; });
  var OPS = ["===", "!==", "**=", "...", ">>>", "=>", "==", "!=", "<=", ">=", "&&", "||", "??", "++", "--", "+=", "-=", "*=", "/=", "%=", "**", "?.", "<<", ">>"];
  var REGEX_AFTER_KW = { "return": 1, "typeof": 1, "case": 1, "do": 1, "else": 1, "in": 1, "of": 1, "new": 1, "delete": 1, "void": 1, "throw": 1, "instanceof": 1 };

  // tokens: { t: "id" | "kw" | "num" | "str" | "tpl" | "re" | "com" | "p" (punctuation), v (text), s, e (start and end), line, closed (strings) }
  function scan(code) {
    var toks = [], i = 0, n = code.length, line = 1, prev = null;
    function push(t, s, e, extra) {
      var tok = { t: t, v: code.slice(s, e), s: s, e: e, line: line };
      if (extra) { Object.keys(extra).forEach(function (k) { tok[k] = extra[k]; }); }
      toks.push(tok);
      if (t !== "com") { prev = tok; }
      return tok;
    }
    function newlines(a, b) { for (var k = a; k < b; k++) { if (code.charCodeAt(k) === 10) { line++; } } }
    function regexOk() {
      if (!prev) { return true; }
      if (prev.t === "p") { return !/^[)\]}]$/.test(prev.v) && prev.v !== "++" && prev.v !== "--"; }
      return prev.t === "kw" && !!REGEX_AFTER_KW[prev.v];
    }
    while (i < n) {
      var c = code[i], j, tok;
      if (c === "\n") { line++; i++; continue; }
      if (/\s/.test(c)) { i++; continue; }
      if (c === "/" && code[i + 1] === "/") {
        j = code.indexOf("\n", i);
        if (j < 0) { j = n; }
        push("com", i, j);
        i = j;
        continue;
      }
      if (c === "/" && code[i + 1] === "*") {
        j = code.indexOf("*/", i + 2);
        j = j < 0 ? n : j + 2;
        push("com", i, j);
        newlines(i, j);
        i = j;
        continue;
      }
      if (c === "\"" || c === "'") {
        j = i + 1;
        while (j < n && code[j] !== c && code[j] !== "\n") { j += code[j] === "\\" ? 2 : 1; }
        var closed = j < n && code[j] === c;
        push("str", i, closed ? j + 1 : j, { closed: closed });
        i = closed ? j + 1 : j;
        continue;
      }
      if (c === "`") {   // a template string, with ${ } inside it
        var startLine = line, depth = 0;
        j = i + 1;
        while (j < n) {
          var ch = code[j];
          if (ch === "\\") { j += 2; continue; }
          if (ch === "`" && depth === 0) { break; }
          if (ch === "$" && code[j + 1] === "{") { depth++; j += 2; continue; }
          if (ch === "}" && depth > 0) { depth--; }
          j++;
        }
        var tclosed = j < n;
        tok = push("tpl", i, tclosed ? j + 1 : n, { closed: tclosed });
        tok.line = startLine;
        newlines(i, tclosed ? j + 1 : n);
        i = tclosed ? j + 1 : n;
        continue;
      }
      if (c === "/" && regexOk()) {
        j = i + 1;
        var inClass = false;
        while (j < n && code[j] !== "\n") {
          if (code[j] === "\\") { j += 2; continue; }
          if (code[j] === "[") { inClass = true; } else if (code[j] === "]") { inClass = false; } else if (code[j] === "/" && !inClass) { break; }
          j++;
        }
        if (j < n && code[j] === "/") {
          j++;
          while (j < n && /[a-z]/i.test(code[j])) { j++; }
          push("re", i, j);
          i = j;
          continue;
        }
      }
      if (/[0-9]/.test(c) || (c === "." && /[0-9]/.test(code[i + 1] || ""))) {
        j = i + 1;
        while (j < n && /[0-9a-zA-Z_.]/.test(code[j])) { j++; }
        push("num", i, j);
        i = j;
        continue;
      }
      if (/[A-Za-z_$\u00c0-\uffff]/.test(c) && !/[\u2018\u2019\u201c\u201d]/.test(c)) {
        j = i + 1;
        while (j < n && /[\w$\u00c0-\uffff]/.test(code[j]) && !/[\u2018\u2019\u201c\u201d]/.test(code[j])) { j++; }
        var word = code.slice(i, j);
        push(KW[word] && !(prev && prev.v === "." && prev.t === "p") ? "kw" : "id", i, j);
        i = j;
        continue;
      }
      var op = null;
      for (var k = 0; k < OPS.length; k++) { if (code.substr(i, OPS[k].length) === OPS[k]) { op = OPS[k]; break; } }
      push("p", i, i + (op ? op.length : 1));
      i += op ? op.length : 1;
    }
    return toks;
  }

  function significant(code) { return scan(code).filter(function (t) { return t.t !== "com"; }); }
  var OPEN = { "(": ")", "[": "]", "{": "}" };
  // the index (in toks) of the bracket that closes toks[k], or -1
  function matchAt(toks, k) {
    var depth = 0;
    for (var i = k; i < toks.length; i++) {
      if (toks[i].t !== "p") { continue; }
      if (OPEN[toks[i].v]) { depth++; } else if (/^[)\]}]$/.test(toks[i].v)) { depth--; if (depth === 0) { return i; } }
    }
    return -1;
  }

  /* ---------- 2. The loop guard ---------- */
  // Every loop gets __cl_g(line): while (__cl_g(3) && (x < 10)), for (let i = 0; __cl_g(3) && (i < 5); i++), and a for...of loop
  // gets it as the first statement of its body. Every catch gets __cl_c(e) first, so a try...catch cannot hide the guard's stop.
  // Nothing is put on a new line, so error line numbers stay the same as the learner's code.
  function instrument(code) {
    var toks = significant(code), edits = [];
    function ins(at, text) { edits.push({ at: at, text: text }); }
    for (var k = 0; k < toks.length; k++) {
      var t = toks[k], before = toks[k - 1];
      if (t.t !== "kw" || (before && before.t === "p" && (before.v === "." || before.v === "?."))) { continue; }
      var L = t.line, open, close;
      if (t.v === "while") {
        open = k + 1;
        if (!toks[open] || toks[open].v !== "(") { continue; }
        close = matchAt(toks, open);
        if (close < 0) { continue; }
        ins(toks[open].e, "__cl_g(" + L + ") && (");
        ins(toks[close].s, ")");
      } else if (t.v === "for") {
        open = k + 1;
        if (toks[open] && toks[open].v === "await") { continue; }
        if (!toks[open] || toks[open].v !== "(") { continue; }
        close = matchAt(toks, open);
        if (close < 0) { continue; }
        var semis = [], depth = 0;
        for (var i = open + 1; i < close; i++) {
          var v = toks[i].t === "p" ? toks[i].v : "";
          if (OPEN[v]) { depth++; } else if (/^[)\]}]$/.test(v)) { depth--; } else if (v === ";" && depth === 0) { semis.push(i); }
        }
        if (semis.length === 2) {
          if (semis[1] === semis[0] + 1) { ins(toks[semis[0]].e, " __cl_g(" + L + ")"); }
          else { ins(toks[semis[0]].e, " __cl_g(" + L + ") && ("); ins(toks[semis[1]].s, ")"); }
        } else {   // for...of or for...in: guard the body
          var body = toks[close + 1];
          if (!body) { continue; }
          if (body.v === "{" && body.t === "p") { ins(body.e, "__cl_g(" + L + ");"); continue; }
          if (body.t === "kw" && /^(if|for|while|do|switch|try|function|class|let|const|var)$/.test(body.v)) { continue; }
          var end = -1, d2 = 0;
          for (var b = close + 1; b < toks.length; b++) {
            var w = toks[b].t === "p" ? toks[b].v : "";
            if (OPEN[w]) { d2++; } else if (/^[)\]}]$/.test(w)) { if (d2 === 0) { end = b; break; } d2--; } else if (w === ";" && d2 === 0) { end = b + 1; break; }
          }
          if (end < 0) { end = toks.length; }
          ins(body.s, "{__cl_g(" + L + ");");
          ins(end < toks.length ? toks[end].s : code.length, "}");
        }
      } else if (t.v === "catch") {
        open = k + 1;
        if (toks[open] && toks[open].v === "{") { ins(toks[open].s, "(__cl_e) "); ins(toks[open].e, "__cl_c(__cl_e);"); continue; }
        if (!toks[open] || toks[open].v !== "(") { continue; }
        close = matchAt(toks, open);
        if (close !== open + 2 || toks[open + 1].t !== "id" || !toks[close + 1] || toks[close + 1].v !== "{") { continue; }
        ins(toks[close + 1].e, "__cl_c(" + toks[open + 1].v + ");");
      }
    }
    edits.sort(function (a, b) { return b.at - a.at; });   // from the end, so earlier places do not move
    var out = code;
    edits.forEach(function (ed) { out = out.slice(0, ed.at) + ed.text + out.slice(ed.at); });
    return out;
  }

  /* ---------- 3. Syntax errors ---------- */
  // Compiling (new Function) only reads the code, it never runs it. Browsers often name the line after the mistake, so the line is
  // found by compiling the first 1, 2, 3... lines: the first line where a real mistake (not just "the code ended early") appears.
  var EOF_RE = /end of (input|script|file|data)|unexpected eof|missing \} (in|after)|unterminated template|got end of script|expected expression, got eof/i;
  function compileError(src) {
    try { new Function(src); return null; } catch (e) { return e && e.name === "SyntaxError" ? e : null; }   // eslint-disable-line no-new-func
  }
  // Brackets: the first closing bracket with no opener to match it (bad), and the ones still open at the end (open, inner last)
  function brackets(code) {
    var stack = [], toks = significant(code), bad = null;
    toks.forEach(function (t, k) {
      if (bad) { return; }
      if (t.t === "tpl" && !t.closed) { stack.push({ ch: "`", line: t.line, lastOnLine: false }); }
      if (t.t !== "p") { return; }
      if (OPEN[t.v]) { stack.push({ ch: t.v, line: t.line, lastOnLine: !toks[k + 1] || toks[k + 1].line !== t.line }); }
      else if (/^[)\]}]$/.test(t.v)) {
        if (stack.length && OPEN[stack[stack.length - 1].ch] === t.v) { stack.pop(); }
        else { bad = { ch: t.v, line: t.line, want: stack.length ? stack[stack.length - 1] : null }; }
      }
    });
    var com = scan(code).filter(function (t) { return t.t === "com" && /^\/\*/.test(t.v) && !/\*\/$/.test(t.v); })[0];
    return { bad: bad, open: stack, comment: com ? com.line : 0 };
  }
  function closers(open) { return open.slice().reverse().map(function (o) { return o.ch === "`" ? "`" : OPEN[o.ch]; }).join(""); }
  // A mistake before any code runs: { name: "SyntaxError", message, line, open (a bracket never closed), extra (a closing bracket
  // with nothing to match), want (the bracket it should have been) }, or null. Prefixes are compiled with their open brackets
  // closed for them, so the first prefix that will not compile shows the line of the mistake.
  function syntaxError(code) {
    var full = compileError(code);
    if (!full) { return null; }
    var all = brackets(code);
    if (all.comment) { return { name: "SyntaxError", message: full.message, line: all.comment, comment: true }; }
    if (all.bad) { return { name: "SyntaxError", message: full.message, line: all.bad.line, extra: all.bad.ch, want: all.bad.want ? all.bad.want.ch : "" }; }
    var lines = code.split("\n"), helped = null;
    for (var k = 1; k <= lines.length; k++) {
      var part = lines.slice(0, k).join("\n"), b = brackets(part), e = compileError(part + "\n" + closers(b.open));
      if (!e) { helped = b.open.filter(function (o) { return o.ch !== "{" && o.ch !== "`" && !o.lastOnLine; }).pop() || null; continue; }
      if (helped && helped.line < k) { return { name: "SyntaxError", message: e.message, line: helped.line, open: helped.ch }; }
      return { name: "SyntaxError", message: e.message, line: k };
    }
    var last = all.open[all.open.length - 1];
    return { name: "SyntaxError", message: full.message, line: last ? last.line : lines.length, open: last ? last.ch : "", eof: true };
  }

  /* ---------- 4. Error help ---------- */

  function esc(text) { return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function chip(text) { return "<code>" + esc(text) + "</code>"; }
  function distance(a, b) {
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) { d[0][j] = j; }
    for (i = 1; i <= a.length; i++) {
      for (j = 1; j <= b.length; j++) {
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      }
    }
    return d[a.length][b.length];
  }
  var KNOWN = ["console", "log", "Math", "Number", "String", "document", "window", "let", "const", "function", "return",
    "true", "false", "undefined", "null", "length", "push", "pop", "random", "floor", "round", "querySelector", "textContent",
    "addEventListener", "setTimeout", "setInterval", "parseInt", "toUpperCase", "toLowerCase", "includes", "indexOf", "join", "sort", "typeof"];
  function guessName(name, code) {
    var names = {};
    KNOWN.forEach(function (k) { names[k] = true; });
    significant(code || "").forEach(function (t) { if (t.t === "id") { names[t.v] = true; } });
    var best = null, bestD = 99;
    Object.keys(names).forEach(function (k) {
      if (k === name) { return; }
      var d = k.toLowerCase() === name.toLowerCase() ? 0.5 : distance(k, name);
      if (d < bestD && d <= (name.length > 4 ? 2 : 1)) { best = k; bestD = d; }
    });
    return best;
  }

  // err: { name, message, line, open, eof }. Returns { line, html } (html is safe: every piece of the message is escaped).
  function explain(err, code) {
    var m = String(err.message || ""), name = err.name || "Error", say = "", w;
    if (name === "LoopStop") {
      say = "This loop was still going after 2 seconds, so it was stopped. Check that the loop can end: does its test ever become false?";
    } else if (name === "TimeUp") {
      say = "Your code was still running after 3 seconds, so it was stopped. Look for a loop that never ends.";
    } else if (name === "SyntaxError") {
      if (err.comment) {
        say = "This " + chip("/*") + " comment is never closed. Add " + chip("*/") + " at its end.";
      } else if (err.extra) {
        say = err.want ? "This " + chip(err.extra) + " does not match the " + chip(err.want) + " before it. Use " + chip(OPEN[err.want]) + ", or check the brackets."
          : "This " + chip(err.extra) + " has nothing to close. Delete it, or add the opening bracket it needs.";
      } else if (err.eof && err.open) {
        say = err.open === "`" ? "This ` template string is never closed. Add a ` at its end."
          : "This " + chip(err.open) + " is never closed. Add a " + chip(OPEN[err.open]) + " to match it.";
      } else if (err.open) {
        say = "This " + chip(err.open) + " is not closed. Every " + chip(err.open) + " needs a " + chip(OPEN[err.open]) + ".";
      } else if (/missing \) after argument list|expected '\)'|expected an? '?\)'?/i.test(m)) {
        say = "A " + chip(")") + " is missing. Every " + chip("(") + " needs a matching " + chip(")") + ".";
      } else if (/missing initializer|missing = in const/i.test(m)) {
        say = "A " + chip("const") + " needs a value straight away, like " + chip("const DAYS = 7;") + ".";
      } else if (/has already been declared|redeclaration of/i.test(m)) {
        w = /'([^']+)'|(\w+)/.exec(m.replace(/^.*?(declared|of)\s*/i, "")) || /^Identifier '([^']+)'/.exec(m);
        say = "A name is made twice with let or const. Make a name once, then change it without let.";
      } else if (/[\u2018\u2019\u201c\u201d]/.test(code.split("\n")[(err.line || 1) - 1] || "")) {
        say = "This line has curly quote marks “ ” or ‘ ’. Code needs straight ones: \" or '.";
      } else if (EOF_RE.test(m)) {
        say = "The code ends too soon. A " + chip("}") + ", " + chip(")") + " or " + chip("]") + " is missing, or a quote mark is not closed.";
      } else if (/invalid or unexpected token|unterminated string|unexpected eol|illegal character|unexpected character|string literal/i.test(m)) {
        say = "JavaScript found a character it does not understand, or a quote mark that is not closed. Use the same quote mark at both ends of the text.";
      } else if (/unexpected identifier|unexpected token: identifier|missing ; before statement|unexpected token: name/i.test(m)) {
        say = "JavaScript found a word where it did not expect one. Check for a missing comma, bracket, quote mark or +, or a space inside a name.";
      } else if (/unexpected number|unexpected token: numeric|identifier starts immediately after numeric/i.test(m)) {
        say = "A number is in a place JavaScript did not expect. Check for a missing + or comma. A name cannot start with a number.";
      } else if (/unexpected string|unexpected token: string/i.test(m)) {
        say = "Text is in a place JavaScript did not expect. Check for a missing + or comma between the values.";
      } else if (/invalid left-hand side|invalid assignment target|left side of assignment/i.test(m)) {
        say = "The left side of " + chip("=") + " must be a name to store a value in. To compare two values, use " + chip("===") + ".";
      } else if ((w = /unexpected token '?([^'\s]+)'?/i.exec(m))) {
        say = "JavaScript did not expect " + chip(w[1]) + " here. Something before it may be missing, or it may be extra.";
      } else {
        say = "JavaScript cannot read this line. It said: " + esc(m);
      }
    } else if (name === "ReferenceError") {
      if ((w = /^(\S+) is not defined|^Can't find variable: (\S+)/.exec(m))) {
        var unknown = w[1] || w[2], guess = guessName(unknown, code);
        say = "JavaScript does not know the name " + chip(unknown) + ". Check the spelling" +
          (guess ? ". Did you mean " + chip(guess) + "?" : ", and make it with let or const before you use it.");
        if (guess && guess.toLowerCase() === unknown.toLowerCase()) { say += " JavaScript cares about capital letters."; }
      } else if ((w = /access '?(\w+)'? before initiali[sz]ation|lexical declaration '?(\w+)'?|uninitialized variable/i.exec(m))) {
        var early = w[1] || w[2];
        say = (early ? chip(early) : "A name") + " is used before the line that makes it. Move the let or const line higher up.";
      } else if (/invalid left-hand side|invalid assignment/i.test(m)) {
        say = "The left side of " + chip("=") + " must be a name. To compare two values, use " + chip("===") + ".";
      } else {
        say = "JavaScript does not know a name on this line. It said: " + esc(m);
      }
    } else if (name === "TypeError") {
      if (/constant variable|assign to const|readonly|read-only/i.test(m)) {
        w = /const '(\w+)'/.exec(m);
        say = (w ? chip(w[1]) : "This name") + " was made with " + chip("const") + ", so it cannot change. Use " + chip("let") + " if it needs to change.";
      } else if ((w = /(\S+) is not a function/i.exec(m))) {
        var fn = w[1].replace(/^\(|\)$/g, "").replace(/\.$/, "");
        say = chip(fn) + " is not a command JavaScript knows. Check the spelling and the capital letters, and that it is followed by brackets in the right place.";
      } else if (/null/i.test(m)) {
        say = "Something is " + chip("null") + ": there is nothing there. If you used querySelector, check the selector matches the HTML (a . for a class, a # for an id).";
      } else if (/undefined/i.test(m)) {
        say = "Something is " + chip("undefined") + ": it has no value yet. Check the spelling of the names on this line.";
      } else {
        say = "A value on this line cannot be used like that. JavaScript said: " + esc(m);
      }
    } else if (name === "RangeError") {
      say = /call stack|too much recursion/i.test(m) ? "A function keeps calling itself and never stops."
        : /array length/i.test(m) ? "An array length must be a whole number, 0 or more."
          : "A number on this line is too big or too small. JavaScript said: " + esc(m);
    } else {
      say = esc(name) + ": " + esc(m);
    }
    return { line: err.line || 0, html: say };
  }

  // The short message shown in red in the console, like a browser's console
  function consoleText(err) {
    if (err.name === "LoopStop") { return "Stopped: a loop ran for more than 2 seconds" + (err.line ? " (line " + err.line + ")" : "") + "."; }
    if (err.name === "TimeUp") { return "Stopped: the code ran for more than 3 seconds."; }
    if (err.name === "Stopped") { return "Stopped."; }
    return "Uncaught " + (err.name || "Error") + ": " + err.message + (err.line ? " (line " + err.line + ")" : "");
  }

  /* ---------- 5. Check your code ---------- */
  // Mistakes found by reading the code: [{ line, html, tip }]. tip: true for advice that does not stop the code working.
  function problems(code) {
    var out = [], toks = scan(code), sig = toks.filter(function (t) { return t.t !== "com"; });
    code.split("\n").forEach(function (text, k) {
      var stripped = text.replace(/\/\/.*$/, "");
      if (/[\u201c\u201d\u2018\u2019]/.test(stripped)) {
        out.push({ line: k + 1, html: "Curly quote marks “ ” or ‘ ’ do not work in code. Use straight ones: \" or '." });
      }
    });
    sig.forEach(function (t, k) {
      var nx = sig[k + 1], nx2 = sig[k + 2], nx3 = sig[k + 3];
      if (t.t === "id" && /^console$/i.test(t.v) && t.v !== "console" && nx && nx.v === ".") {
        out.push({ line: t.line, html: "Write " + chip("console") + " with a small c. JavaScript cares about capital letters." });
      }
      if (t.t === "id" && t.v === "console" && nx && nx.v === "." && nx2 && nx2.t === "id" && /^log$/i.test(nx2.v) && nx2.v !== "log") {
        out.push({ line: t.line, html: "Write " + chip("log") + " in small letters: " + chip("console.log") + "." });
      }
      if (t.t === "id" && t.v === "console" && nx && nx.v === "." && nx2 && nx2.v === "log" && (!nx3 || nx3.v !== "(")) {
        out.push({ line: t.line, html: chip("console.log") + " needs brackets after it, like " + chip("console.log(\"Hi\");") + "." });
      }
      if (t.t === "id" && /^(alert|prompt|confirm)$/.test(t.v) && nx && nx.v === "(" && !(sig[k - 1] && sig[k - 1].v === ".")) {
        out.push({ line: t.line, html: chip(t.v + "()") + " is not used in this course. Show messages with " + chip("console.log") +
          (t.v === "alert" ? "" : ", and read answers from an input box (Section 8)") + "." });
      }
      if (t.t === "kw" && t.v === "var") {
        out.push({ line: t.line, tip: true, html: "This course uses " + chip("let") + " and " + chip("const") + " instead of " + chip("var") + "." });
      }
      if (t.t === "kw" && t.v === "if" && nx && nx.v === "(") {
        var close = matchAt(sig, k + 1);
        for (var i = k + 2; i < close; i++) {
          if (sig[i].t === "p" && sig[i].v === "=") {
            out.push({ line: sig[i].line, html: "Inside " + chip("if ( )") + ", one " + chip("=") + " puts a value in. To compare, use " + chip("===") + "." });
            break;
          }
        }
      }
      if (t.t === "p" && (t.v === "==" || t.v === "!=")) {
        out.push({ line: t.line, tip: true, html: "Use " + chip(t.v + "=") + " instead of " + chip(t.v) + ". It also checks the type, so there are no surprises." });
      }
    });
    out.sort(function (a, b) { return a.line - b.line; });
    return out;
  }

  /* ---------- 6. The runtime ---------- */
  // Runs inside the worker (G = self) and inside the preview page (G = window). cfg: { send(message), limit (ms a run may stay in
  // loops), maxLines }. Returns { run(code), report(error) }. Everything it needs is inside this function, as its source text is copied.
  function runtime(G, cfg) {
    "use strict";
    var send = cfg.send, EVAL = G.eval, now = G.Date.now, DateRef = G.Date, setT = G.setTimeout, clearT = G.clearTimeout;
    var setI = G.setInterval, clearI = G.clearInterval, ErrorRef = G.Error, defineProp = Object.defineProperty;
    var limit = cfg.limit || 2000, maxLines = cfg.maxLines || 500;
    var t0 = 0, count = 0, dead = null, lines = 0, pending = 0;
    function Stop(line) { this.name = "LoopStop"; this.line = line; this.message = "a loop ran too long"; }
    function reset() { t0 = 0; count = 0; }
    // The loop guard: every 256 turns of any loop it looks at the clock. The timer that resets it can only run once the code in
    // progress has finished, so code that is still looping after "limit" ms is stopped.
    function guard(line) {
      if (dead) { throw dead; }
      if ((++count & 255) === 0) {
        var t = now.call(DateRef);
        if (!t0) { t0 = t; setT.call(G, reset, 0); }
        else if (t - t0 > limit) { dead = new Stop(line); throw dead; }
      }
      return true;
    }
    function rethrow() { if (dead) { throw dead; } }
    defineProp(G, "__cl_g", { value: guard, writable: false, configurable: false });
    defineProp(G, "__cl_c", { value: rethrow, writable: false, configurable: false });

    // Switch off ways to run code the guard has not seen
    var blocked = function () { throw new ErrorRef("eval and new Function are switched off in this course."); };
    G.eval = blocked;
    [function () {}, async function () {}, function* () {}].forEach(function (f) {   // eslint-disable-line no-empty-function
      try { defineProp(Object.getPrototypeOf(f), "constructor", { value: blocked }); } catch (e) { /* keep going */ }
    });
    G.Function = blocked;

    // The console: each value written as text (strings as they are, other values like a browser shows them)
    function show(v, depth, inside) {
      var t = typeof v;
      if (t === "string") { return inside ? JSON.stringify(v) : v; }
      if (t === "number") { return Object.is(v, -0) ? "-0" : String(v); }
      if (t === "bigint") { return String(v) + "n"; }
      if (v === null || t === "undefined" || t === "boolean" || t === "symbol") { return String(v); }
      if (t === "function") { return "function " + (v.name || "") + "()"; }
      if (v instanceof ErrorRef) { return v.name + ": " + v.message; }
      if (G.Node && v instanceof G.Node) {
        if (v.nodeType !== 1) { return "#" + (v.nodeName || "node").replace(/^#/, ""); }
        return "<" + v.tagName.toLowerCase() + (v.id ? " id=\"" + v.id + "\"" : "") + (v.className && typeof v.className === "string" ? " class=\"" + v.className + "\"" : "") + ">";
      }
      if (depth > 2) { return Array.isArray(v) ? "[...]" : "{...}"; }
      if (Array.isArray(v)) {
        var items = v.slice(0, 100).map(function (x) { return show(x, depth + 1, true); });
        if (v.length > 100) { items.push("... " + (v.length - 100) + " more"); }
        return "[" + items.join(", ") + "]";
      }
      var keys = Object.keys(v);
      var parts = keys.slice(0, 50).map(function (k) { return k + ": " + show(v[k], depth + 1, true); });
      if (keys.length > 50) { parts.push("..."); }
      return "{" + parts.join(", ") + "}";
    }
    function emit(level, args) {
      if (lines >= maxLines) {
        if (lines === maxLines) { lines++; send({ type: "log", level: "note", text: "There are more than " + maxLines + " lines, so the rest are not shown." }); }
        return;
      }
      lines++;
      var text;
      try { text = Array.prototype.map.call(args, function (a) { return show(a, 0, false); }).join(" "); } catch (e) { text = "(a value that cannot be shown)"; }
      send({ type: "log", level: level, text: text.length > 5000 ? text.slice(0, 5000) + "..." : text });
    }
    var con = {};
    ["log", "info", "debug", "table", "dir"].forEach(function (k) { con[k] = function () { emit("log", arguments); }; });
    con.warn = function () { emit("warn", arguments); };
    con.error = function () { emit("error", arguments); };
    con.clear = function () { lines = 0; send({ type: "clear" }); };
    G.console = con;
    G.alert = function () { emit("note", ["alert() is not used in this course. Use console.log to show a message."]); };
    G.prompt = function () { emit("note", ["prompt() is not used in this course. Section 8 shows how to read an input box."]); return null; };
    G.confirm = function () { emit("note", ["confirm() is not used in this course."]); return false; };

    // Timers only take functions (text in a timer would be code the guard has not seen). pending counts timers still to run.
    G.setTimeout = function (fn, ms) {
      if (typeof fn !== "function") { throw new G.TypeError("setTimeout needs a function, not text."); }
      var args = Array.prototype.slice.call(arguments, 2);
      pending++;
      var id = setT.call(G, function () { pending--; fn.apply(G, args); }, ms);
      return id;
    };
    G.clearTimeout = function (id) { clearT.call(G, id); };
    G.setInterval = function (fn, ms) {
      if (typeof fn !== "function") { throw new G.TypeError("setInterval needs a function, not text."); }
      var args = Array.prototype.slice.call(arguments, 2);
      return setI.call(G, function () { fn.apply(G, args); }, Math.max(10, ms || 0));
    };
    G.clearInterval = function (id) { clearI.call(G, id); };

    function lineOf(e) {
      var stack = e && typeof e.stack === "string" ? e.stack : "", m;
      if ((m = /script\.js:(\d+)/.exec(stack))) { return Number(m[1]); }
      if ((m = /> eval:(\d+)/.exec(stack))) { return Number(m[1]); }
      return e && typeof e.lineNumber === "number" ? e.lineNumber : 0;
    }
    function report(e) {
      if (e instanceof Stop) { send({ type: "error", name: "LoopStop", message: "", line: e.line }); return; }
      var name = e && typeof e === "object" && e.name ? String(e.name) : "Error";
      var message = e && typeof e === "object" && "message" in e ? String(e.message) : String(e);
      send({ type: "error", name: name, message: message, line: lineOf(e) });
    }
    function run(code) {
      try { EVAL(code + "\n//# sourceURL=script.js"); } catch (e) { report(e); }
    }
    return { run: run, report: report, pending: function () { return pending; }, stopped: function () { return !!dead; } };
  }

  /* ---------- 7. Console mode ---------- */
  var SCRIPT_BASE = (function () {
    var s = G.document && G.document.currentScript && G.document.currentScript.src;
    return s ? s.replace(/[^\/]*$/, "") : "";
  }());
  var VERSION = (function () {
    var s = G.document && G.document.currentScript && G.document.currentScript.src;
    var m = s && /\?[^#]*/.exec(s);
    return m ? m[0] : "";
  }());
  var HARD_LIMIT = 3000;   // ms: the worker is ended after this, whatever the code is doing

  /* Runs code in a new worker. on: { log(level, text), clear(), error(err), done() }. Returns { stop() }.
     A syntax error is found here first, so the worker never starts for code that cannot run. */
  function runConsole(code, on) {
    var finished = false, worker = null, timer = null;
    function finish(err) {
      if (finished) { return; }
      finished = true;
      clearTimeout(timer);
      if (worker) { worker.terminate(); }
      if (err) { on.error(err); }
      on.done();
    }
    var se = syntaxError(code);
    if (se) { setTimeout(function () { finish(se); }, 0); return { stop: function () {} }; }
    try { worker = new Worker(SCRIPT_BASE + "js-worker.js" + VERSION); } catch (e) {
      setTimeout(function () { finish({ name: "Error", message: "This browser could not start the code runner.", line: 0 }); }, 0);
      return { stop: function () {} };
    }
    worker.onmessage = function (e) {
      var d = e.data || {};
      if (finished) { return; }
      if (d.type === "log") { on.log(String(d.level || "log"), String(d.text)); }
      else if (d.type === "clear") { on.clear(); }
      else if (d.type === "error") { finish({ name: String(d.name), message: String(d.message), line: Number(d.line) || 0 }); }
      else if (d.type === "done") { finish(null); }
    };
    worker.onerror = function (e) {
      e.preventDefault();
      finish({ name: "Error", message: String(e.message || "error"), line: e.lineno || 0 });
    };
    timer = setTimeout(function () { finish({ name: "TimeUp", message: "", line: 0 }); }, HARD_LIMIT);
    worker.postMessage({ code: instrument(code), limit: 2000 });
    return { stop: function () { finish({ name: "Stopped", message: "", line: 0 }); } };
  }

  /* ---------- 8. Page mode ---------- */
  function token() {
    var a = new Uint32Array(4);
    (G.crypto || G.msCrypto).getRandomValues(a);
    return Array.prototype.map.call(a, function (x) { return x.toString(36); }).join("");
  }
  // No network, no plugins, no forms sent anywhere. Pictures may come from the web or from the learner's device.
  var CSP = "default-src 'none'; script-src 'unsafe-inline' 'unsafe-eval'; style-src 'unsafe-inline'; img-src data: blob: https:; " +
    "media-src data: blob: https:; font-src data:; form-action 'none'";
  function jsonScript(v) { return JSON.stringify(v).replace(/</g, "\\u003c").replace(/\u2028/g, "\\u2028").replace(/\u2029/g, "\\u2029"); }

  // What runs inside the page: the runtime, then (where the script tag was) the learner's code. probe: checks to carry out
  // after the page has loaded (hidden check pages only). This function's source is copied into the page.
  function pageMain(cfg, runtimeFn) {
    var parentWin = window.parent, post = parentWin.postMessage.bind(parentWin);
    function send(msg) { msg.cl = cfg.token; try { post(msg, "*"); } catch (e) { /* the editor has gone */ } }
    var out = [], errors = [];
    var rt = runtimeFn(window, { limit: 1500, maxLines: 300, send: function (msg) {
      if (msg.type === "log") { out.push(msg.text); }
      if (msg.type === "error") { errors.push(msg); }
      send(msg);
    } });
    window.addEventListener("error", function (e) { if (e.error !== undefined || e.message) { rt.report(e.error !== undefined && e.error !== null ? e.error : { name: "Error", message: e.message }); } e.preventDefault(); });
    window.addEventListener("unhandledrejection", function (e) { rt.report(e.reason); e.preventDefault(); });
    window.__cl_start = function () {
      delete window.__cl_start;
      rt.run(cfg.code);
    };
    if (!cfg.probe) { return; }
    if (cfg.probe.action && cfg.probe.action.random != null) {   // a fixed "random" number, so a game with a secret number can be checked
      Math.random = function () { return cfg.probe.action.random; };
    }
    // Hidden check page: after load, do the clicks and typing, wait, then measure
    var doc = document;
    function find(sel) { try { return doc.querySelector(sel); } catch (e) { return null; } }
    function findAll(sel) { try { return Array.prototype.slice.call(doc.querySelectorAll(sel)); } catch (e) { return []; } }
    function loose(t) { return String(t).toLowerCase().replace(/[,;:!?"'()]/g, " ").replace(/(^|[^\d])\.|\.(?!\d)/g, "$1 ").replace(/\s+/g, " ").trim(); }
    function styleOf(node, prop) { return getComputedStyle(node).getPropertyValue(prop).trim(); }
    function want(prop, value) {   // the browser's own form of a value, so red, #f00 and rgb(255, 0, 0) all match
      var p = doc.createElement("span");
      p.style.setProperty(prop, value);
      doc.body.appendChild(p);
      var v = styleOf(p, prop);
      p.remove();
      return v;
    }
    function measure(c) {
      var node, list, ok = false;
      if (c.type === "dom_text") {
        node = find(c.selector);
        if (node) {
          var text = loose("value" in node && /^(INPUT|TEXTAREA|SELECT)$/.test(node.tagName) ? node.value : node.textContent);
          ok = c.is != null ? text === loose(c.is) : text.indexOf(loose(c.has != null ? c.has : "")) !== -1 && (c.has != null || text !== "");
        }
      } else if (c.type === "dom_style") {
        node = find(c.selector);
        if (node) {
          var v = styleOf(node, c.prop);
          ok = c.is != null ? v === want(c.prop, c.is) : v.toLowerCase().indexOf(String(c.contains).toLowerCase()) !== -1;
        }
      } else if (c.type === "dom_count") {
        list = findAll(c.selector);
        if (c.text != null) { list = list.filter(function (x) { return loose(x.textContent).indexOf(loose(c.text)) !== -1; }); }
        ok = list.length >= (c.min != null ? c.min : 1) && (c.max == null || list.length <= c.max);
      } else if (c.type === "dom_class") {
        node = find(c.selector);
        ok = !!node && (c.has != null ? node.classList.contains(c.has) : !node.classList.contains(c.lacks));
      } else if (c.type === "output") {
        var joined = out.map(loose);
        if (c.lines) {
          var at = 0;
          ok = c.lines.every(function (l) { var k = joined.indexOf(loose(l), at); if (k < 0) { return false; } at = k + 1; return true; });
        } else if (c.has != null) { ok = loose(out.join("\n")).indexOf(loose(c.has)) !== -1; }
        else if (c.lacks != null) { ok = loose(out.join("\n")).indexOf(loose(c.lacks)) === -1; }
        else { ok = out.length >= (c.min || 1); }
      } else if (c.type === "runs") { ok = errors.length === 0; }
      return ok;
    }
    function act(c, next) {
      var steps = [];
      addSteps(c, steps);
      (c.rounds || []).forEach(function (r) { addSteps(r, steps); });   // more turns on the same page: { inputs, key, keyOn, hover, click, times }
      (function go() {
        var s = steps.shift();
        if (!s) { setT(next, Math.min(5000, c.wait || 0) + 30); return; }
        try { s(); } catch (e) { rt.report(e); }
        setT(go, 20);
      }());
    }
    function addSteps(c, steps) {
      (c.inputs || []).forEach(function (inp) { steps.push(function () {
        var box = find(inp.selector);
        if (!box) { return; }
        box.focus();
        box.value = String(inp.value);
        box.dispatchEvent(new Event("input", { bubbles: true }));
        box.dispatchEvent(new Event("change", { bubbles: true }));
      }); });
      if (c.key) { steps.push(function () {
        var target = (c.keyOn && find(c.keyOn)) || doc.activeElement || doc.body;
        target.dispatchEvent(new KeyboardEvent("keydown", { key: c.key, bubbles: true }));
        target.dispatchEvent(new KeyboardEvent("keyup", { key: c.key, bubbles: true }));
      }); }
      if (c.hover) { steps.push(function () { var h = find(c.hover); if (h) { h.dispatchEvent(new MouseEvent("mouseover", { bubbles: true })); } }); }
      for (var t = 0; t < (c.click ? (c.times || 1) : 0); t++) { steps.push(function () { var b = find(c.click); if (b) { b.click(); } }); }
    }
    var setT = window.setTimeout.bind(window);   // the learner's code may change setTimeout; this copy is taken first
    window.addEventListener("load", function () {
      setT(function () {
        var c = cfg.probe;
        function done(results) { send({ type: "probe", results: results, out: out.slice(0, 300), errors: errors.slice(0, 5) }); }
        if (c.action) {
          act(c.action, function () { done((c.action.checks || []).map(function (x) { try { return measure(x); } catch (e) { return false; } })); });
        } else {
          done(c.checks.map(function (x) { try { return measure(x); } catch (e) { return false; } }));
        }
      }, Math.min(5000, (cfg.probe.wait || 0)) + 60);
    });
  }

  // The page the preview shows: index.html with styles.css put in, and script.js put where its script tag is (or at the end of body).
  // build(html): the editor's own preview builder (stylesheets and pictures), from js/html-course.js.
  function pageDoc(html, script, tok, build, probe) {
    var page = build ? build(html) : html;
    var head = "<meta http-equiv=\"Content-Security-Policy\" content=\"" + CSP + "\">" +
      "<script>(" + pageMain.toString() + ")(" + jsonScript({ token: tok, code: instrument(script), probe: probe || null }) + ", " + runtime.toString() + ");</script>";
    var start = "<script>window.__cl_start && window.__cl_start();</script>";
    var tagRe = /<script\b[^>]*\bsrc\s*=\s*["']?(\.\/)?script\.js["']?[^>]*>\s*<\/script\s*>/i;
    page = tagRe.test(page) ? page.replace(tagRe, function () { return start; }) : (/<\/body\s*>/i.test(page) ? page.replace(/<\/body\s*>/i, function (b) { return start + b; }) : page + start);
    if (/<head\b[^>]*>/i.test(page)) { return page.replace(/<head\b[^>]*>/i, function (h) { return h + head; }); }
    return /<html\b[^>]*>/i.test(page) ? page.replace(/<html\b[^>]*>/i, function (h) { return h + "<head>" + head + "</head>"; }) : head + page;
  }

  // Shows a page in frame. on: { log(level, text), clear(), error(err) }. Returns { stop() }.
  function runPage(frame, html, script, build, on) {
    var tok = token(), stopped = false;
    var se = syntaxError(script);
    if (se) { setTimeout(function () { on.error(se); }, 0); }
    function listen(e) {
      if (stopped || e.source !== frame.contentWindow) { return; }
      var d = e.data;
      if (!d || typeof d !== "object" || d.cl !== tok) { return; }
      if (d.type === "log") { on.log(String(d.level || "log"), String(d.text).slice(0, 5000)); }
      else if (d.type === "clear") { on.clear(); }
      else if (d.type === "error") { on.error({ name: String(d.name).slice(0, 40), message: String(d.message).slice(0, 300), line: Number(d.line) || 0 }); }
    }
    window.addEventListener("message", listen);
    frame.setAttribute("sandbox", "allow-scripts");   // never with allow-same-origin: the page must stay a stranger to the site
    frame.srcdoc = se ? (build ? build(html) : html) : pageDoc(html, script, tok, build, null);
    return { stop: function () { stopped = true; window.removeEventListener("message", listen); } };
  }

  /* ---------- 9. Checks for Submit ---------- */
  var PAGE_CHECKS = { dom_text: 1, dom_style: 1, dom_count: 1, dom_class: 1 };
  function looseText(text) {
    return String(text).toLowerCase().replace(/[,;:!?"'()]/g, " ").replace(/(?<!\d)\.|\.(?!\d)/g, " ").replace(/\s+/g, " ").trim();
  }
  // The code with every comment blanked out (new lines kept), so code checks do not match text inside comments
  function stripJsComments(code) {
    var out = code;
    scan(code).forEach(function (t) { if (t.t === "com") { out = out.slice(0, t.s) + t.v.replace(/[^\n]/g, " ") + out.slice(t.e); } });
    return out;
  }
  // uses: { word } (a keyword or name such as let, const, for, if, function, Math.random, console.log; min, default 1), or { any: [words] }
  function countUses(code, word) {
    var sig = significant(code), parts = String(word).split("."), n = 0;
    if (word === "=>") { return sig.filter(function (t) { return t.v === "=>"; }).length; }
    if (word === "template") { return sig.filter(function (t) { return t.t === "tpl"; }).length; }
    for (var k = 0; k < sig.length; k++) {
      var ok = true;
      for (var p = 0; p < parts.length && ok; p++) {
        var t = sig[k + p * 2];
        ok = !!t && (t.t === "kw" || t.t === "id") && t.v === parts[p] && (p === parts.length - 1 || (sig[k + p * 2 + 1] && sig[k + p * 2 + 1].v === "."));
      }
      if (ok) { n++; }
    }
    return n;
  }
  // Code checks, worked out from the code alone; null for a check that needs a run
  function codeCheck(c, code) {
    if (c.type === "uses") {
      var words = c.any || [c.word];
      return words.some(function (w) { return countUses(code, w) >= (c.min || 1); });
    }
    if (c.type === "no_var") { return countUses(code, "var") === 0; }
    if (c.type === "code_has" || c.type === "code_lacks") {
      var text = c.comments ? code : stripJsComments(code);
      var found = (text.match(new RegExp(c.pattern, (c.flags || "i").replace("g", "") + "g")) || []).length;
      return c.type === "code_has" ? found >= (c.min || 1) : found === 0;
    }
    return null;
  }
  // Console mode: marks every check from the code and one run's output (lines) and error (or null). [{ ok, message }]
  function markConsole(checks, code, lines, err) {
    var joined = lines.map(looseText);
    return checks.map(function (c) {
      var ok = codeCheck(c, code);
      if (ok === null) {
        if (c.type === "runs") { ok = !err; }
        else if (c.type === "output") {
          if (c.lines) {
            var at = 0;
            ok = c.lines.every(function (l) { var k = joined.indexOf(looseText(l), at); if (k < 0) { return false; } at = k + 1; return true; });
            if (ok && c.exact) { ok = joined.length === c.lines.length; }
          } else if (c.has != null) { ok = looseText(lines.join("\n")).indexOf(looseText(c.has)) !== -1; }
          else if (c.lacks != null) { ok = looseText(lines.join("\n")).indexOf(looseText(c.lacks)) === -1; }
          else { ok = lines.length >= (c.min || 1); }
        } else { ok = false; }
      }
      return { ok: !!ok, message: ok ? "" : c.fail };
    });
  }
  /* Page mode: each check that clicks or types gets its own fresh hidden page (so one check's clicks do not change another's);
     all the other page checks share one. callback([{ ok, message }]). */
  function markPage(checks, html, script, build, callback) {
    var marks = checks.map(function (c) { var ok = codeCheck(c, script); return ok === null ? null : { ok: ok, message: ok ? "" : c.fail }; });
    var se = syntaxError(script);
    var jobs = [], plain = [];
    checks.forEach(function (c, k) {
      if (marks[k]) { return; }
      if (c.type === "click_then" || c.type === "input_then") { jobs.push({ action: c, idx: [k], wait: 0 }); }
      else { plain.push(k); }
    });
    if (plain.length) { jobs.unshift({ checks: plain.map(function (k) { return checks[k]; }), idx: plain, wait: Math.max.apply(null, plain.map(function (k) { return checks[k].wait || 0; })) }); }
    var notRun = se ? "The code has a mistake, so the page could not run it. Read the yellow box." : "The page did not finish loading. Is there a loop that never ends?";
    function next() {
      var job = jobs.shift();
      if (!job) { callback(marks); return; }
      if (se) { job.idx.forEach(function (k) { marks[k] = { ok: false, message: checks[k].fail + " " + notRun }; }); next(); return; }
      var frame = document.createElement("iframe"), tok = token(), over = false;
      frame.setAttribute("sandbox", "allow-scripts");
      frame.setAttribute("aria-hidden", "true");
      frame.tabIndex = -1;
      frame.style.cssText = "position:absolute;left:-10000px;top:0;width:800px;height:600px;border:0;visibility:hidden";
      function end(d) {
        if (over) { return; }
        over = true;
        window.removeEventListener("message", listen);
        clearTimeout(timer);
        frame.remove();
        var stuck = d && Array.isArray(d.errors) ? d.errors.filter(function (x) { return x && x.name === "LoopStop"; })[0] : null;
        if (stuck) {   // a loop that never ends fails every check of this page, even ones the page happened to pass
          job.idx.forEach(function (k) { marks[k] = { ok: false, message: checks[k].fail + " A loop in your code never ends" + (stuck.line ? " (line " + Number(stuck.line) + ")" : "") + ", so it was stopped." }; });
          next();
          return;
        }
        if (job.action) {
          var res = d && Array.isArray(d.results) ? d.results : [];
          var all = (job.action.checks || []).length > 0 && res.length === job.action.checks.length && res.every(function (r) { return r === true; });
          var k = job.idx[0];
          marks[k] = { ok: all, message: all ? "" : checks[k].fail + (d ? "" : " " + notRun) };
        } else {
          job.idx.forEach(function (k, i) {
            var ok = !!d && Array.isArray(d.results) && d.results[i] === true;
            marks[k] = { ok: ok, message: ok ? "" : checks[k].fail + (d ? "" : " " + notRun) };
          });
        }
        next();
      }
      function listen(e) {
        if (e.source !== frame.contentWindow || !e.data || e.data.cl !== tok || e.data.type !== "probe") { return; }
        end(e.data);
      }
      window.addEventListener("message", listen);
      var timer = setTimeout(function () { end(null); }, 6000 + Math.min(5000, job.wait || (job.action && job.action.wait) || 0));
      var probe = job.action ? { action: job.action, wait: 0 } : { checks: job.checks, wait: job.wait };
      frame.srcdoc = pageDoc(html, script, tok, build, probe);
      document.body.appendChild(frame);
    }
    next();
  }

  var api = { scan: scan, instrument: instrument, syntaxError: syntaxError, explain: explain, consoleText: consoleText, problems: problems,
    runtime: runtime, runConsole: runConsole, runPage: runPage, pageDoc: pageDoc, markConsole: markConsole, markPage: markPage,
    codeCheck: codeCheck, countUses: countUses, looseText: looseText, PAGE_CHECKS: PAGE_CHECKS };
  G.JsRun = api;
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}(typeof self !== "undefined" ? self : this));
