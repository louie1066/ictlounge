/* PHP Basic (/php-course/) and PHP and SQL (/php-course-2/): reading PHP, explaining its errors, showing the page it makes, and talking to the PHP worker.
   window.PhpRun. PHP itself runs in js/php-worker.js.

   Parts of this file:
   1. Reading PHP: splits a file into HTML, tags, variables, words, text, numbers and comments, and colours it
   2. The error log: turns PHP's own log into a list of { level, message, file, line }, and tidies the errors in the HTML
   3. Help: one plain sentence for each error (with "did you mean"), and tips for mistakes that give no error
   4. The preview: shows the HTML in an iframe with sandbox="" (no scripts, no forms, a stranger to the site). For pages with a form, a
      pretend browser (Section 8): one small script of ours in the iframe catches Send and links, and tells the page. Nothing is sent
   5. The engine: one worker for the page. load / run / stop, a time limit, and a fresh worker after Stop. The compiled PHP is
      kept in this page's memory, so a fresh worker starts without a download
   6. Marking: the checks of a task (PHP_CHECK_TYPES in generate.py) */
(function (G) {
  "use strict";

  /* ---------- 1. Reading PHP ---------- */

  var WORDS = {};
  ("abstract and array as break callable case catch class clone const continue declare default do echo else elseif empty enddeclare endfor " +
    "endforeach endif endswitch endwhile enum exit die extends final finally fn for foreach function global goto if implements include " +
    "include_once instanceof insteadof interface isset list match namespace new or print private protected public readonly require " +
    "require_once return static switch throw trait try unset use var while xor yield true false null int string float bool void").split(" ")
    .forEach(function (w) { WORDS[w] = true; });
  var OPS = ["<=>", "**=", "...", "===", "!==", "??=", "->", "=>", "::", "==", "!=", "<>", "<=", ">=", "&&", "||", "??", "++", "--", "+=", "-=", "*=", "/=", ".=", "%=", "**", "?->"];

  // tokens: { t: "html" | "tag" | "var" | "word" | "id" | "num" | "str" | "com" | "op", v, s, e, line, last (line it ends on), closed (str) }
  function scan(code) {
    var toks = [], i = 0, n = code.length, line = 1, php = false;
    function push(t, e, extra) {
      var v = code.slice(i, e), tok = { t: t, v: v, s: i, e: e, line: line };
      line += v.split("\n").length - 1;
      tok.last = line;
      if (extra) { tok.closed = extra.closed; }
      toks.push(tok);
      i = e;
    }
    while (i < n) {
      var c = code[i], m, j;
      if (!php) {
        m = /<\?(php(?=\s|$)|=)/i.exec(code.slice(i));
        if (!m) { push("html", n); break; }
        if (m.index) { push("html", i + m.index); }
        push("tag", i + m[0].length);
        php = true;
        continue;
      }
      if (c === "\n") { line++; i++; continue; }
      if (/\s/.test(c)) { i++; continue; }
      if (c === "?" && code[i + 1] === ">") { push("tag", i + 2); php = false; continue; }
      if (c === "#" && code[i + 1] !== "[" || c === "/" && code[i + 1] === "/") {   // to the end of the line, or to ?>
        m = /\n|\?>/.exec(code.slice(i));
        push("com", m ? i + m.index : n);
        continue;
      }
      if (c === "/" && code[i + 1] === "*") { j = code.indexOf("*/", i + 2); push("com", j === -1 ? n : j + 2, { closed: j !== -1 }); continue; }
      if (c === "\"" || c === "'" || c === "`") {
        j = i + 1;
        while (j < n && code[j] !== c) { j += code[j] === "\\" ? 2 : 1; }
        push("str", Math.min(j + 1, n), { closed: j < n });
        continue;
      }
      m = /^\$[A-Za-z_\u0080-\uffff][\w\u0080-\uffff]*/.exec(code.slice(i, i + 200));
      if (m) { push("var", i + m[0].length); continue; }
      m = /^[A-Za-z_\u0080-\uffff\\][\w\u0080-\uffff\\]*/.exec(code.slice(i, i + 200));
      if (m) { push(WORDS[m[0].toLowerCase()] ? "word" : "id", i + m[0].length); continue; }
      m = /^(0x[\da-f_]+|(\d[\d_]*)?\.?\d[\d_]*(e[+-]?\d+)?\.?(?!\d))/i.exec(code.slice(i, i + 60));
      if (m && /\d/.test(c + (code[i + 1] || "")) && (/\d/.test(c) || c === ".")) { push("num", i + m[0].replace(/\.$/, "").length); continue; }
      j = 1;
      OPS.forEach(function (o) { if (o.length > j && code.substr(i, o.length) === o) { j = o.length; } });
      push("op", i + j);
    }
    return toks;
  }
  function esc(text) { return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function chip(text) { return "<code>" + esc(text) + "</code>"; }

  // Coloured code as HTML. htmlColour(text): the editor's own colours for the HTML parts
  function colour(code, htmlColour) {
    var out = "", at = 0;
    scan(code).forEach(function (k) {
      out += esc(code.slice(at, k.s)) + (k.t === "html" ? (htmlColour ? htmlColour(k.v) : esc(k.v)) : k.t === "op" || k.t === "id" ? esc(k.v) : "<span class=\"ph-" + k.t + "\">" + esc(k.v) + "</span>");
      at = k.e;
    });
    return out + esc(code.slice(at));
  }

  /* ---------- 2. The error log ---------- */

  function tidy(text) {
    return text.replace(/PHP Request Startup: /g, "").replace(/#\d+ php-wasm run script\(1\): require\([^\n]*\)\n#(\d+) \{main\}/g, function (all, n) { return "#" + (n - 1) + " {main}"; })
      .replace(/(in |in <b>|#\d+ )\/www\//g, "$1");
  }
  function readLog(log) {
    var list = [];
    tidy(log).split(/^(?=PHP (?:[A-Z][a-z]+ )*(?:error|Warning|Notice|Deprecated):  )/m).forEach(function (part) {
      var m = /^PHP ([\w ]+?):  ([\s\S]*)$/.exec(part);
      if (!m) { return; }
      var body = m[2], at = /^([\s\S]*?) in (\S+?\.\w+)(?::(\d+)\nStack trace:[\s\S]*| on line (\d+)\s*)$/.exec(body);
      var where = / thrown in (\S+) on line (\d+)/.exec(body);
      list.push({ level: m[1], message: (at ? at[1] : body.split("\n")[0]).trim(), file: where ? where[1] : at ? at[2] : "", line: +(at && (at[3] || at[4]) || where && where[2] || 0) });
    });
    return list;
  }

  /* ---------- 3. Help ---------- */

  function distance(a, b) {
    var prev = [], i, j;
    for (j = 0; j <= b.length; j++) { prev[j] = j; }
    for (i = 1; i <= a.length; i++) {
      var row = [i];
      for (j = 1; j <= b.length; j++) { row[j] = Math.min(prev[j] + 1, row[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); }
      prev = row;
    }
    return prev[b.length];
  }
  function nearest(name, list) {
    var best = null, score = name.length <= 4 ? 1.5 : 2.5;
    list.forEach(function (x) {
      if (x === name) { return; }
      var d = x.toLowerCase() === name.toLowerCase() ? 0.5 : distance(name.toLowerCase(), x.toLowerCase());
      if (d < score) { score = d; best = x; }
    });
    return best;
  }
  var FUNCS = ("strlen strtoupper strtolower ucfirst ucwords str_replace trim substr strpos str_contains str_repeat number_format round floor ceil intdiv " +
    "random_int rand max min abs sqrt count sort rsort ksort asort arsort in_array array_sum array_push array_pop array_keys array_values array_reverse " +
    "implode explode is_numeric is_string is_int htmlspecialchars date time var_dump print_r nl2br file_put_contents file_get_contents file_exists file filter_var " +
    "array_key_exists array_map array_filter array_merge array_unique range strrev sprintf printf define").split(" ");
  function ends(k) { return !!k && (/^(var|num|str|id)$/.test(k.t) || /^(true|false|null)$/i.test(k.v) || k.v === ")" || k.v === "]" || k.v === "++" || k.v === "--"); }

  var CMP = /^(===|!==|==|!=|<>|<=|>=|<|>)$/;
  // The bracket that is open at token k, or the one that token k closes: its place in sig, or -1
  function opener(sig, k) {
    for (var i = k - 1, deep = 0; i >= 0; i--) {
      if (/^[)\]}]$/.test(sig[i].v)) { deep++; } else if (/^[(\[{]$/.test(sig[i].v) && !deep--) { return i; }
    }
    return -1;
  }
  function isWord(k, re) { return !!k && (k.t === "word" || k.t === "id") && re.test(k.v); }
  // The word before the round brackets that end at token i, such as if or match: its place in sig, or -1
  function headOf(sig, i) { return sig[i] && sig[i].v === ")" ? opener(sig, i) - 1 : -1; }
  function isMatch(sig, curly) { return !!sig[curly] && sig[curly].v === "{" && isWord(sig[headOf(sig, curly - 1)], /^match$/i); }

  // Mistakes in a decision (if, elseif, else, match). k: the token PHP did not expect. Returns { line, html } or null
  function decisionHelp(sig, k, line) {
    for (var j = k + 1; sig[k] && CMP.test(sig[k].v) && ends(sig[k - 1]) && sig[j] && sig[j].line === line; j++) {   // the same sign twice: take the one with no value before it
      if (sig[j].v === sig[k].v && !ends(sig[j - 1])) { k = j; }
    }
    var tok = sig[k], prev = sig[k - 1], before = sig[k - 2], next = sig[k + 1], open, head;
    function say(html, l) { return { line: l || line, html: html }; }
    if (!prev) { return null; }
    if (isMatch(sig, prev.v === "}" ? opener(sig, k - 1) : -1) && (!tok || tok.line > prev.last)) {   // match (...) { } with no semicolon
      return say("A " + chip("match") + " gives back a value, so it needs a semicolon after the last curly brace: " + chip("};") + ".", prev.last);
    }
    if (!tok) { return null; }
    if (isWord(prev, /^(if|elseif|while)$/i) && tok.v !== "(") { return say("Put the condition in round brackets: " + chip(prev.v + " (...) {") + "."); }
    if (isWord(prev, /^match$/i) && tok.v !== "(") { return say("Put the value in round brackets: " + chip("match (" + (tok.t === "var" ? tok.v : "...") + ") {") + "."); }
    if (tok.v === "{") {
      if (isWord(prev, /^then$/i)) { return say("PHP does not use the word " + chip(prev.v) + ". Delete it."); }
      if (prev.t === "id" && (!before || /^[;{}]$/.test(before.v)) && (/^esle$/i.test(prev.v) || nearest(prev.v, ["else"]))) { return say("PHP does not know the word " + chip(prev.v) + ". Did you mean " + chip("else") + "?"); }
      head = sig[headOf(sig, k - 1)];
      if (isWord(head, /^else$/i)) { return say(chip("else") + " has no condition. Delete the round brackets, or use " + chip("elseif") + "."); }
      if (head && head.t === "id" && (/^(elif|elsif|elsefi)$/i.test(head.v) || nearest(head.v, ["if", "elseif", "while", "match"]))) {
        return say("PHP does not know the word " + chip(head.v) + ". Did you mean " + chip(/^el/i.test(head.v) ? "elseif" : nearest(head.v, ["if", "elseif", "while", "match"])) + "?", head.line);
      }
    }
    if (isWord(tok, /^else(if)?$/i) && !isMatch(sig, opener(sig, k))) {
      open = prev.v === "}" ? opener(sig, k - 1) : -1;
      if (open > 0 && isWord(sig[open - 1], /^else$/i)) { return say(chip("else") + " must come last. Move this " + chip(tok.v) + " part above it."); }
      if (open > 1 && sig[open - 1].v === ";" && isWord(sig[headOf(sig, open - 2)], /^(if|elseif)$/i)) { return say("Delete the semicolon after the condition. It ends the " + chip("if") + " too early.", sig[open - 1].line); }
      if (open < 0) { return say("There is no finished " + chip("if") + " block before this " + chip(tok.v) + ". Check that the block ends with " + chip("}") + "."); }
      return say("This " + chip(tok.v) + " does not follow an " + chip("if") + " block.");
    }
    open = opener(sig, k);
    if (isMatch(sig, open)) {
      if (isWord(tok, /^else$/i)) { return say("In a " + chip("match") + ", use " + chip("default") + ", not " + chip("else") + "."); }
      if (tok.v === ";") { return say("In a " + chip("match") + ", each line ends with a comma, not a semicolon."); }
      if (/^[=:]$/.test(tok.v) || prev.v === "->" || tok.v === "->") { return say("In a " + chip("match") + ", an arrow " + chip("=>") + " points from the value to its result."); }
      if ((ends(prev) || isWord(prev, /^default$/i)) && (ends(tok) || isWord(tok, /^default$/i))) {
        for (var i = k - 1; i > open && sig[i].v !== "," && sig[i].v !== "=>"; i--) { /* back to the last sign */ }
        return sig[i].v === "=>" ? say("This line of the " + chip("match") + " needs a comma " + chip(",") + " at the end.", prev.last) :
          say("In a " + chip("match") + ", an arrow " + chip("=>") + " points from the value to its result.");
      }
    }
    if (sig[open] && sig[open].v === "(" && isWord(sig[open - 1], /^(if|elseif|while|for)$/i)) {
      if (tok.v === "=>") { return say("To ask if a value is more than or the same, write " + chip(">=") + ", not " + chip("=>") + "."); }
      if (prev.v === "=" && /^[<>]$/.test(tok.v)) { return say("The equals sign comes last: write " + chip(tok.v + "=") + ", not " + chip("=" + tok.v) + "."); }
      if (tok.v === "=" && (/^(=|==|===|!=|!==)$/.test(prev.v) || next && next.v === "=")) { return say("To compare two values, write " + chip("===") + ": three signs, with no spaces between them."); }
      if (tok.v === "=" && /^[<>!]$/.test(prev.v)) { return say("Write " + chip(prev.v === "!" ? "!==" : prev.v + "=") + " with no space in it."); }
      if (CMP.test(tok.v) && /^(&&|\|\||and|or)$/i.test(prev.v)) { return say("Write a full comparison on each side of " + chip(prev.v) + ", such as " + chip("$a > 3 " + prev.v + " $a < 9") + "."); }
      if (CMP.test(tok.v) && (before && CMP.test(before.v) || next && sig[k + 2] && CMP.test(sig[k + 2].v))) {
        return say("PHP cannot compare three values at once. Write two comparisons and join them, such as " + chip("$a >= 12 && $a <= 17") + ".");
      }
    }
    return null;
  }

  // Mistakes in the round brackets of a for loop. k: the token PHP did not expect. Returns { line, html } or null
  function loopHelp(sig, k, line) {
    var tok = sig[k], prev = sig[k - 1], open, head, i, deep = 0, semis = 0, commas = 0;
    function say(html) { return { line: line, html: html }; }
    if (!tok || !prev) { return null; }
    if (isWord(prev, /^for$/i) && tok.v !== "(") { return say("Put the three parts in round brackets: " + chip("for ($i = 1; $i <= 5; $i++) {") + "."); }
    open = opener(sig, k);
    head = sig[open - 1];
    if (!sig[open] || sig[open].v !== "(" || !head) { return null; }
    if (head.t === "id" && tok.v === ";" && /^(fro|ofr|fr|forr|foor|four)$/i.test(head.v)) { return say("PHP does not know the word " + chip(head.v) + ". Did you mean " + chip("for") + "?"); }
    if (!isWord(head, /^for$/i)) { return null; }
    for (i = open + 1; i < k; i++) {
      if (/^[(\[]$/.test(sig[i].v)) { deep++; } else if (/^[)\]]$/.test(sig[i].v)) { deep--; }
      else if (!deep && sig[i].v === ";") { semis++; } else if (!deep && sig[i].v === ",") { commas++; }
    }
    if (tok.t === "var" && isWord(prev, /^(let|var|const|int)$/i)) { return say("PHP does not use " + chip(prev.v) + " here. Delete it, and start with " + chip(tok.v) + "."); }
    if (tok.v === ";" && semis === 2) { return say("Delete the semicolon after the last part. Semicolons go only between the three parts."); }
    if (tok.v === ")" && /^[+-]$/.test(prev.v)) { return say("To " + (prev.v === "+" ? "add" : "take away") + " 1, write the sign two times: " + chip("$i" + prev.v + prev.v) + "."); }
    if (tok.v === ")" && semis < 2) {
      return say(commas ? "Put semicolons, not commas, between the three parts of " + chip("for") + "." :
        "A " + chip("for") + " loop has three parts, with semicolons between them: a start, a condition and a step, such as " + chip("$i++") + ".");
    }
    return null;
  }

  // Mistakes in foreach (...) and in a list in square brackets. k: the token PHP did not expect. Returns { line, html } or null
  function arrayHelp(sig, k, line) {
    var tok = sig[k], prev = sig[k - 1], open, head, i, as = false;
    function say(html, l) { return { line: l || line, html: html }; }
    if (!tok || !prev) { return null; }
    if (isWord(prev, /^for$/i) && isWord(tok, /^each$/i)) { return say("Write " + chip("foreach") + " as one word."); }
    if (isWord(prev, /^foreach$/i) && tok.v !== "(") { return say("Put round brackets after " + chip("foreach") + ": " + chip("foreach ($games as $game) {") + "."); }
    if (tok.v === "{" && prev.v === "=") { return say("Put a list in square brackets, not curly braces: " + chip("[\"Maze\", \"Race\"]") + "."); }
    if (tok.v === "{" && prev.t === "var" && sig[k + 2] && sig[k + 2].v === "}") { return say("To read one item, use square brackets: " + chip(prev.v + "[" + sig[k + 1].v + "]") + "."); }
    if (prev.v === "]" && sig[k - 2] && sig[k - 2].v === "[" && sig[k - 3] && sig[k - 3].t === "var" && ends(tok)) { return say("To add an item, put an equals sign after the empty brackets: " + chip(sig[k - 3].v + "[] = " + short(tok.v) + ";")); }
    open = opener(sig, k);
    head = sig[open - 1];
    if (!sig[open] || !head) { return null; }
    if (sig[open].v === "(" && head.v === "=" && tok.v === ",") { return say("Put a list in square brackets, not round ones: " + chip("[\"Maze\", \"Race\"]") + "."); }
    if (sig[open].v === "(" && isWord(tok, /^as$/i)) {
      if (isWord(head, /^for$/i)) { return say("To go through an array, use " + chip("foreach") + ", not " + chip("for") + "."); }
      if (head.t === "id" && nearest(head.v, ["foreach"])) { return say("PHP does not know the word " + chip(head.v) + ". Did you mean " + chip("foreach") + "?"); }
    }
    if (sig[open].v === "(" && isWord(head, /^foreach$/i)) {
      for (i = open + 1; i < k; i++) { as = as || isWord(sig[i], /^as$/i); }
      if (!as && ends(prev) && !isWord(tok, /^as$/i)) { return say("Write " + chip("as") + " between the array and the name for one item: " + chip("foreach ($games as $game) {") + "."); }
      if (as && tok.v === ")" && prev.t === "id") { return say("The name for one item needs a dollar sign: " + chip("$" + prev.v) + "."); }
      if (as && /^(=|,|:|->)$/.test(tok.v)) { return say("Put an arrow " + chip("=>") + " between the key and the value: " + chip("foreach ($cart as $k => $v) {") + "."); }
      return null;
    }
    if (sig[open].v !== "[") { return null; }
    if (tok.v === "=>" && head.v === "]" && head.last < sig[open].line) { return say("This record needs a comma " + chip(",") + " after its closing bracket " + chip("]") + ".", head.last); }
    if (/^(var|str|id)$/.test(head.t) || /^[)\]]$/.test(head.v)) { return null; }   // $games[0]: an index, not a list
    if (/^[=:]$/.test(tok.v) || tok.v === "->" || prev.v === "->") { return say("In an array, an arrow " + chip("=>") + " points from the key to its value."); }
    if (tok.v === ";" && sig[k + 1] && sig[k + 1].line === tok.line && /^(str|num)$/.test(sig[k + 1].t)) { return say("Put a comma between the items of a list, not a semicolon."); }
    if (ends(prev) && ends(tok) && /^(var|str|num|word)$/.test(tok.t)) {
      return say(tok.line > prev.last ? "This line needs a comma " + chip(",") + " at the end, because the list goes on." : "Put a comma " + chip(",") + " between " + chip(short(prev.v)) + " and " + chip(short(tok.v)) + ".", prev.last);
    }
    return null;
  }

  /* ---------- Functions and include ---------- */

  // The functions a file makes: { name: { at: place of the name in sig, open, end: places of the block's braces, returns, shows } }
  function functionsIn(sig) {
    var out = {};
    sig.forEach(function (k, i) {
      if (!isWord(k, /^function$/i) || !sig[i + 1] || sig[i + 1].t !== "id") { return; }
      var open = i + 2, end, deep = 0, f;
      while (open < sig.length && sig[open].v !== "{") { open++; }
      for (end = open; end < sig.length; end++) { if (sig[end].v === "{") { deep++; } else if (sig[end].v === "}" && !--deep) { break; } }
      f = out[sig[i + 1].v] = { name: sig[i + 1].v, at: i + 1, open: open, end: end, returns: false, shows: false };
      sig.slice(open, end).forEach(function (x, n, block) {
        if (isWord(x, /^return$/i) && block[n + 1] && block[n + 1].v !== ";") { f.returns = true; }
        if (/^(echo|print|print_r|var_dump|printf|<\?=|include|include_once|require|require_once)$/i.test(x.v) || x.t === "tag") { f.shows = true; }
      });
    });
    return out;
  }
  function codeOf(text) { return scan(text || "").filter(function (k) { return k.t !== "com" && k.t !== "html"; }); }
  function gives(sig, name, from, to) {   // is the variable given a value between two places?
    for (var i = from; i < to; i++) { if (sig[i].t === "var" && sig[i].v === name && (sig[i + 1] || {}).v === "=") { return true; } }
    return false;
  }

  // Mistakes in making or calling a function. k: the token PHP did not expect. Returns { line, html } or null
  var LISTS = /^(number_format|str_replace|in_array|intdiv|random_int|round|str_repeat)$/;   // PHP functions that take more than one value
  function functionHelp(sig, k, line) {
    var tok = sig[k], prev = sig[k - 1], before = sig[k - 2], open, head, i, deep;
    function say(html, l) { return { line: l || line, html: html }; }
    if (!tok || !prev) { return null; }
    if (/^(def|func|fun|fnc|sub|void|method)$/i.test(prev.v) && tok.t === "id" && (!before || /^[;{}]$/.test(before.v) || before.t === "tag")) { return say("To make a function, write the whole word " + chip("function") + ", not " + chip(prev.v) + "."); }
    if (isWord(prev, /^function$/i)) {
      if (tok.t === "var") { return say("A function name has no dollar sign. Write " + chip("function " + tok.v.slice(1) + "()") + "."); }
      if (tok.t === "num") { return say("A function name cannot start with a number. Start it with a letter."); }
      if (tok.t === "word") { return say("PHP uses the word " + chip(tok.v) + " for something else. Choose another name for your function."); }
    }
    if (isWord(before, /^function$/i) && prev.t === "id") {
      if (tok.v === "{") { return say("Put round brackets after the name of the function: " + chip("function " + prev.v + "() {") + "."); }
      if (/^(id|word)$/.test(tok.t)) { return say("A function name cannot have a space in it. Write " + chip(prev.v + "_" + tok.v) + "."); }
      if (tok.v === "-") { return say("A function name cannot have a hyphen in it. Write " + chip(prev.v + "_" + (sig[k + 1] || {}).v) + "."); }
    }
    i = headOf(sig, k - 1);
    if (prev.v === ")" && i > 0 && isWord(sig[i - 1], /^function$/i)) {   // function hi(); { or no curly brace
      if (tok.v === ";") { return say("Delete the semicolon after the round brackets. The block of the function comes next."); }
      if (tok.v !== ":") { return say("The code of a function goes in a block. Put a curly brace " + chip("{") + " after the round brackets.", prev.line); }
    }
    if (tok.v === ",") {   // return $a, $b;
      for (i = k - 1, deep = 0; i >= 0 && !/^[;{}]$/.test(sig[i].v); i--) {
        if (/^[)\]]$/.test(sig[i].v)) { deep++; } else if (/^[(\[]$/.test(sig[i].v)) { deep--; }
        if (deep < 0) { break; }
        if (isWord(sig[i], /^return$/i)) { return say(chip("return") + " gives back one value. To give back more, put them in an array: " + chip("return [$a, $b];")); }
      }
    }
    open = opener(sig, k);
    head = sig[open - 1];
    if (!sig[open] || sig[open].v !== "(" || !head || head.t !== "id") { return null; }
    if (isWord(sig[open - 2], /^function$/i)) {   // the parameters
      if (tok.v === ")" || tok.v === ",") {
        if (prev.t === "id") { return say("A parameter is a variable, so it needs a dollar sign: " + chip("$" + prev.v) + "."); }
        if (prev.t === "word") { return say("After the type " + chip(prev.v) + ", write the parameter, such as " + chip(prev.v + " $name") + "."); }
      }
      if (/^(str|num)$/.test(tok.t) && prev.v !== "=") { return say("Write a parameter here, such as " + chip("$name") + ". The value " + chip(short(tok.v)) + " goes in the brackets when you call the function."); }
      if (prev.t === "var" && tok.t === "var") { return say("Put a comma " + chip(",") + " between the parameters " + chip(prev.v) + " and " + chip(tok.v) + "."); }
      if (prev.t === "var" && (/^(id|word)$/.test(tok.t) || tok.v === ":")) {
        i = tok.v === ":" ? (sig[k + 1] || {}).v || "int" : tok.v;
        return say("Write the type before the parameter: " + chip(i + " " + prev.v) + ".");
      }
      return null;
    }
    if (tok.v === "," && /^[,(]$/.test(prev.v)) { return say("There is no value before this comma. Write a value for each parameter."); }
    if ((LISTS.test(head.v) || FUNCS.indexOf(head.v) === -1) && ends(prev) && ends(tok) && /^(var|str|num|id|word)$/.test(tok.t)) {
      return say("Put a comma " + chip(",") + " between " + chip(short(prev.v)) + " and " + chip(short(tok.v)) + ".", prev.last);
    }
    return null;
  }

  // The type a learner meant: integer or number in place of int or float
  var TYPES = { integer: "int", number: "float", num: "float", double: "float", decimal: "float", real: "float", text: "string", str: "string", boolean: "bool", list: "array" };

  // Errors about functions and include while the page runs. files: every file of the page. Returns { line, file, html } or null
  function functionErrors(text, err, files) {
    var m, line = err.line, sig = codeOf(files[err.file]), mine = functionsIn(sig), other, name, i, f, where;
    function say(html, l, file) { return { line: l || line, file: file || err.file, html: html }; }
    function others(test) { return Object.keys(files).filter(function (n) { return n !== err.file && /\.php$/i.test(n) && test(n); })[0]; }
    function loads(file, of) {   // the include and require lines for this file
      return codeOf(files[of]).filter(function (k, n, a) { return k.t === "str" && k.v.slice(1, -1) === file && (isWord(a[n - 1], /^(include|require)$/i) || (a[n - 1] || {}).v === "(" && isWord(a[n - 2], /^(include|require)$/i)); });
    }
    i = sig.filter(function (k) { return k.line === line && isWord(k, /^(include|require)(_once)?$/i); })[0];
    if (i && (m = /Undefined constant "(\w+)"/.exec(text))) {
      m = /^\s*\(?\s*([\w\/-]+(?:\.\w+)?)/.exec(files[err.file].slice(i.e));
      return say("The name of the file is text, so it needs quote marks: " + chip(i.v + " \"" + (m ? m[1] : "header.php") + "\";"));
    }
    if ((m = /Undefined constant "(\w+)"/.exec(text)) && (mine[m[1]] || others(function (n) { return functionsIn(codeOf(files[n]))[m[1]]; }))) {
      return say("To call the function " + chip(m[1]) + ", write round brackets after its name: " + chip(m[1] + "()") + ".");
    }
    if ((m = /^Undefined variable (\$\w+)/.exec(text))) {
      name = m[1];
      for (i in mine) {
        f = mine[i];
        if (sig[f.at].line <= line && (sig[f.end] || {}).line >= line && !gives(sig, name, f.open, f.end)) {   // inside a function: is it a variable of the page?
          if (gives(sig, name, 0, f.at) || gives(sig, name, f.end, sig.length) || others(function (n) { return gives(codeOf(files[n]), name, 0, codeOf(files[n]).length); })) {
            return say("The function " + chip(i + "()") + " cannot see " + chip(name) + ", because it is a variable of the page. Add " + chip(name) + " as a parameter, and put the value in the brackets when you call the function.");
          }
          return null;
        }
      }
      for (i in mine) {
        f = mine[i];
        if (gives(sig, name, f.open, f.end) && !gives(sig, name, 0, f.at) && !gives(sig, name, f.end, sig.length)) { return say(chip(name) + " works only inside the function " + chip(i + "()") + ". Use " + chip("return") + " to send its value back."); }
      }
      other = others(function (n) { return loads(err.file, n).length && gives(codeOf(files[n]), name, 0, codeOf(files[n]).length); });
      if (other) { return say("In " + chip(other) + ", " + chip(name) + " gets its value too late. Set it before the line that loads " + chip(err.file) + ".", loads(err.file, other)[0].line, other); }
    }
    if ((m = /Call to undefined function (\S+?)\(\)/.exec(text))) {
      other = others(function (n) { return functionsIn(codeOf(files[n]))[m[1]]; });
      if (other) { return say("The function " + chip(m[1] + "()") + " is in " + chip(other) + ". Load that file first: " + chip("require \"" + other + "\";")); }
      other = others(function (n) { return new RegExp("function\\s+" + m[1] + "\\s*\\(").test(files[n]); });
      if (other) { return say("The function " + chip(m[1] + "()") + " is in " + chip(other) + ", but that file does not start with " + chip("<?php") + ". Without it, PHP reads the code as HTML.", 1, other); }
    }
    if ((m = /Cannot redeclare (?:function )?(\S+?)\(\)(?: \(previously declared in (\S+?):(\d+)\))?/.exec(text))) {
      if (!m[2]) { return say("PHP already has a function called " + chip(m[1] + "()") + ". Choose another name for yours."); }
      if (m[2] === err.file && +m[3] === line) {   // the same file loaded two times
        where = Object.keys(files).filter(function (n) { return loads(err.file, n).length; })[0];
        i = where ? loads(err.file, where) : [];
        return say("The file " + chip(err.file) + " is loaded two times, so its functions are made twice. Load it one time, or use " + chip("require_once") + ".", (i[1] || i[0] || {}).line, where);
      }
    }
    if ((m = /^"(\w+)" will be interpreted as a class name/.exec(text)) || (m = /Argument #\d+ \(\$\w+\) must be of type (\w+), \w+ given/.exec(text)) && has(TYPES, m[1])) {
      return say("PHP has no type " + chip(m[1]) + ". Write " + chip(TYPES[m[1].toLowerCase()] || "int") + ".");
    }
    if ((m = /Implicit conversion from float(?:-string)? "?([\d.-]+)"? to int/.exec(text))) {   // 24.50 for int $price
      for (i in mine) {
        f = mine[i];
        if (sig[f.at].line <= line && sig[f.open] && sig[f.open].line >= line && sig.slice(f.at, f.open).some(function (k) { return isWord(k, /^int$/i); })) {
          return say("A parameter with the type " + chip("int") + " takes only whole numbers, but it got " + chip(m[1]) + ". For a number with a decimal part, use the type " + chip("float") + ".");
        }
      }
    }
    if ((m = /Cannot use (\w+) as default value for parameter (\$\w+) of type (\w+)/.exec(text))) { return say("The type of " + chip(m[2]) + " is " + chip(m[3]) + ", but its default value is " + kind(m[1]) + ". Change one of them."); }
    if ((m = /Optional parameter (\$\w+) declared before required parameter (\$\w+)/.exec(text))) { return say("Put a parameter with a default value last. Write " + chip(m[2]) + " first, and then " + chip(m[1]) + "."); }
    if ((m = /(\w+)\(\): Return value must be of type (\S+), (\w+) returned/.exec(text))) {
      return say(m[3] === "none" ? "The function " + chip(m[1] + "()") + " must give back " + kind(m[2]) + ", but it has no " + chip("return") + " here." : "The function " + chip(m[1] + "()") + " must give back " + kind(m[2]) + ", but it gave back " + kind(m[3]) + ".");
    }
    return null;
  }
  function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }

  // Tips for functions: never called, an answer that is not used, a call inside quote marks, no return
  function functionTips(code, files) {
    var sig = codeOf(code), mine = functionsIn(sig), all = {}, list = [], used = {};
    Object.keys(files || {}).forEach(function (n) { if (/\.php$/i.test(n)) { var toks = codeOf(files[n]), f = functionsIn(toks); Object.keys(f).forEach(function (k) { all[k.toLowerCase()] = f[k]; }); toks.forEach(function (k, i) { if (files[n] !== code && k.t === "id" && (toks[i + 1] || {}).v === "(") { used[k.v.toLowerCase()] = true; } }); } });
    Object.keys(mine).forEach(function (k) { all[k.toLowerCase()] = mine[k]; });   // HI() calls hi() too
    function tip(k, html) { list.push({ line: k.line, html: html }); }
    sig.forEach(function (k, i) {
      if (k.t === "str") {
        Object.keys(all).forEach(function (low) {
          var name = all[low].name, m = new RegExp("(^|[^\\w$])(" + name + "\\([^)]*\\)?)").exec(k.v.slice(1, -1));
          if (m) { used[low] = true; tip(k, "Inside quote marks, PHP does not call " + chip(name + "()") + ". Store the answer in a variable first: " + chip("$answer = " + short(m[2]) + ";")); }
        });
        return;
      }
      var f = k.t === "id" && has(all, k.v.toLowerCase()) && (sig[i + 1] || {}).v === "(" && !isWord(sig[i - 1], /^function$/i) ? all[k.v.toLowerCase()] : null, prev = sig[i - 1] || {}, end = i + 1, deep = 0;
      if (!f) { return; }
      if (!(mine[f.name] && i > f.open && i < f.end)) { used[f.name.toLowerCase()] = true; }   // a call in its own block does not count
      for (; end < sig.length; end++) { if (sig[end].v === "(") { deep++; } else if (sig[end].v === ")" && !--deep) { break; } }
      var alone = (/^[;{}]$/.test(prev.v) || prev.t === "tag" && prev.v !== "<?=") && (!sig[end + 1] || sig[end + 1].v === ";" || sig[end + 1].t === "tag");
      if (alone && f.returns && !f.shows) { tip(k, chip(k.v + "()") + " gives back an answer, but this line does not use it. Show it with " + chip("echo") + ", or store it in a variable."); }
      if (!alone && !f.returns && (!f.shows || prev.v === "=")) { tip(k, chip(k.v + "()") + " gives back nothing, because it has no " + chip("return") + "." + (f.shows ? " It only shows text." : " Add " + chip("return") + " to the function.")); }
    });
    Object.keys(mine).forEach(function (name) {
      if (!used[name.toLowerCase()]) { tip(sig[mine[name].at], "The function " + chip(name + "()") + " is never called, so its code does not run. Write its name and brackets under the function."); }
    });
    return list;
  }

  /* ---------- Forms ---------- */

  // Every form in the files: [{ file (where it sends), post, names: { name: true } }]. PHP parts are taken out first, so a > in them does not end a tag
  function formsIn(files) {
    var out = [];
    Object.keys(files || {}).forEach(function (n) {
      var text = String(files[n]).replace(/<\?(?:php|=)[\s\S]*?(\?>|$)/g, function (all) { return all.replace(/[<>"']/g, " "); });
      text.split(/(?=<form\b)/i).forEach(function (part) {
        var tag = /^<form\b[^>]*>/i.exec(part), names = {};
        if (!tag) { return; }
        var action = /\baction\s*=\s*["']?([^"'\s>?]*)/i.exec(tag[0]);
        (part.split(/<\/form/i)[0].match(/<(input|textarea|select)\b[^>]*>/gi) || []).forEach(function (t) { var m = /\bname\s*=\s*["']?([^"'\s>]+)/i.exec(t); if (m) { names[m[1]] = true; } });
        out.push({ file: action && action[1] || n, post: /\bmethod\s*=\s*["']?post/i.test(tag[0]), names: names });
      });
    });
    return out;
  }
  // The keys that a file reads: [{ from: "$_GET" or "$_POST", key, line }]
  function readsIn(sig) {
    return sig.reduce(function (list, k, i) {
      if (/^\$_(GET|POST)$/.test(k.v) && (sig[i + 1] || {}).v === "[" && (sig[i + 2] || {}).t === "str") { list.push({ from: k.v, key: sig[i + 2].v.slice(1, -1), line: k.line }); }
      return list;
    }, []);
  }
  // Why a key was not sent: the wrong array, or no box with this name. Returns HTML, or null. file: the page that reads it
  function notSent(read, file, files) {
    var forms = formsIn(files).filter(function (f) { return f.file === file; }), names = [], near, other = read.from === "$_GET" ? "$_POST" : "$_GET";
    if (!forms.length || Object.keys(files).some(function (n) { return new RegExp("[?&]" + read.key.replace(/\W/g, "\\$&") + "=").test(files[n]); })) { return null; }   // no form, or a link sends it
    forms.forEach(function (f) { names = names.concat(Object.keys(f.names)); });
    if (names.indexOf(read.key) === -1) {
      near = nearest(read.key, names) || names.length === 1 && names[0];
      return "No box in the form has the name " + chip(read.key) + "." + (near ? " Did you mean " + chip(near) + "?" : " Add " + chip("name=\"" + read.key + "\"") + " to the box, or change the key.");
    }
    if (forms.every(function (f) { return f.post !== (read.from === "$_POST"); })) {
      return read.from === "$_GET" ? "The form uses " + chip("method=\"post\"") + ", so its values are in " + chip(other) + ", not in " + chip("$_GET") + "." :
        "The form does not use POST, so its values are in " + chip(other) + ". Add " + chip("method=\"post\"") + " to the form tag, or read " + chip(other) + ".";
    }
    return null;
  }
  // Errors about values from a form. Returns HTML, or null
  function formErrors(text, err, files) {
    var sig = codeOf(files[err.file]), here = sig.filter(function (k) { return k.line === err.line; }), m, read, bad;
    bad = here.filter(function (k, i) { return k.t === "var" && /^\$_?(get|post)$/i.test(k.v) && !/^\$_(GET|POST)$/.test(k.v) && (here[i + 1] || {}).v === "["; })[0];
    if (bad && /^Undefined variable|array offset on null|Passing null/.test(text) && !gives(sig, bad.v, 0, sig.length)) { return "Write " + chip("$_" + bad.v.replace(/\W|_/g, "").toUpperCase()) + ", not " + chip(bad.v) + ": an underscore, and then capital letters."; }
    if ((m = /Undefined constant "_?(GET|POST)"/i.exec(text))) { return "The dollar sign is missing. Write " + chip("$_" + m[1].toUpperCase()) + "."; }
    if ((m = /Undefined constant "(\w*(?:VALIDATE|FILTER)\w*)"/i.exec(text))) { return "PHP does not know " + chip(m[1]) + ". For an email address, write " + chip("FILTER_VALIDATE_EMAIL") + "."; }
    if (/callback must|not callable/.test(text) && (m = here.filter(function (k, i) { return /^\$_(GET|POST)$/.test(k.v) && (here[i + 1] || {}).v === "("; })[0])) { return "Use square brackets: " + chip(m.v + "[\"name\"]") + "."; }
    read = readsIn(here)[0];
    if (/Undefined array key "/.test(text) || /Passing null to parameter/.test(text)) {
      m = /Undefined array key "([^"]*)"/.exec(text);
      if (m) { read = readsIn(here).filter(function (r) { return r.key === m[1]; })[0]; }
      return read ? notSent(read, err.file, files) || "No value with the name " + chip(read.key) + " was sent. On the first visit this is normal. Give a second value with " + chip("??") + ": " + chip(read.from + "[\"" + read.key + "\"] ?? \"\"") : null;
    }
    if (/Unsupported operand types: (string \S+ (int|float)|(int|float) \S+ string|string \S+ string)|A non-numeric value/.test(text) && readsIn(sig).length) {
      return "This line does maths with a value that is not a number. A visitor can type any text, or nothing. Check the value first, with " + chip("is_numeric()") + " or " + chip("ctype_digit()") + ".";
    }
    return null;
  }
  // Tips for forms that send, but not as planned. visit: what was sent ({ file, query, body }), html: the page that came back
  function formTips(code, files, html, visit) {
    var list = [], open = visit && visit.file || "index.php", seen = {}, m, re = /<(input|textarea|select)\b/gi, tag;
    readsIn(codeOf(code)).forEach(function (r) {
      var inAddress = r.from === "$_GET" && visit && new URLSearchParams(visit.query || "").has(r.key);   // game.php?id=3, typed or from a link
      var why = !seen[r.from + r.key] && !inAddress && notSent(r, open, files);
      seen[r.from + r.key] = true;
      if (why) { list.push({ line: r.line, html: why }); }
    });
    while ((m = re.exec(code)) && /<form\b/i.test(code)) {
      tag = code.slice(m.index).replace(/<\?(?:php|=)[\s\S]*?\?>/g, function (all) { return all.replace(/[<>]/g, " "); }).split(">")[0];
      if (!/\bname\s*=/i.test(tag) && !/\btype\s*=\s*["']?(submit|button|reset|image)/i.test(tag)) { list.push({ line: lineAt(code, m.index), html: "This box has no " + chip("name") + ", so its value is not sent. Add one, such as " + chip("name=\"game\"") + "." }); }
    }
    if (html && visit) {
      new URLSearchParams((visit.query || "") + "&" + (visit.body || "")).forEach(function (v, k) {
        if (/<[a-z!\/]/i.test(v) && html.indexOf(v.trim()) !== -1 && !seen.html) { seen.html = true; list.push({ line: 0, html: "The HTML that was typed in " + chip(k) + " is now part of your page. Show the value with " + chip("htmlspecialchars()") + ", so that it stays text." }); }
      });
      if (/&amp;(lt|gt|amp|quot|#0?39);/.test(html)) { list.push({ line: 0, html: chip("htmlspecialchars()") + " was used two times on the same value. Use it once, when you show the value." }); }
    }
    return list;
  }

  function parseHelp(msg, line, code) {
    var all = scan(code), sig = all.filter(function (k) { return k.t !== "com" && k.t !== "html"; }), m, i;
    var curly = all.filter(function (k) { return k.t === "id" && /[\u2018\u2019\u201c\u201d]/.test(k.v); })[0];
    if (curly) { return { line: curly.line, html: "The quotes on this line are curly (\u201c \u201d). PHP needs straight quotes: " + chip("\"") + " or " + chip("'") + "." }; }
    for (i = 1; i < sig.length; i++) {   // 'It's': the text ends at the apostrophe and a letter follows at once
      if (sig[i].t === "id" && sig[i - 1].t === "str" && sig[i].s === sig[i - 1].e && sig[i - 1].v[0] === "'" && sig[i].line === line) {
        if (SQL_START.test(sig[i - 1].v.slice(1))) { return { line: line, html: "SQL needs the single quotes, so put the whole query in double quotes: " + chip("\"SELECT ... = 'Maze'\"") + "." }; }
        return { line: line, html: "The apostrophe in the text ends the text too early. Put the text in double quotes: " + chip("\"It's\"") + "." };
      }
    }
    var long = all.filter(function (k) { return k.t === "str" && (!k.closed || k.last > k.line) &&
      !(k.closed && SQL_START.test(k.v.slice(1)) && !/;[ \t]*\n|\$\w+\s*(->|=[^=])/.test(k.v)); })[0];   // SQL over two or more lines is fine, if no PHP line is in it
    var inText = sig.filter(function (k) { return k.t === "str" && !(SQL_START.test(k.v.slice(1)) && /;[ \t]*\n/.test(k.v)) && k.v[0] === "\"" && k.last >= line && k.line <= line && (/\$\w+(\[[^\]"]*\])?\["$/.test(k.v) || /string content/.test(msg) && /(^|[^{])\$\w+\['/.test(k.v)); })[0];
    if (inText) {   // "$g["name"]" or "$g['name']"
      return { line: inText.line, html: "A key in quote marks does not work here, inside the text. Put the value in a variable first, such as " + chip("$name = $game[\"name\"];") + " and use " + chip("$name") + " in the text." };
    }
    if (long && line >= long.line) { return { line: long.line, html: "The text that starts on this line has no closing quote. Add " + chip(long.v[0]) + " at the end of the text." }; }
    if ((m = /^Unclosed '(.)' does not match '(.)'/.exec(msg)) || (m = /^Unclosed '(.)' on line (\d+) does not match '(.)'/.exec(msg))) {
      return { line: line, html: "The brackets do not match. " + chip(m[1]) + " was opened" + (m[3] ? " on line " + m[2] : "") + ", but " + chip(m[3] || m[2]) + " came before it was closed." };
    }
    if ((m = /^Unclosed '(.)'(?: on line (\d+))?/.exec(msg))) {
      return { line: +m[2] || line, html: "The bracket " + chip(m[1]) + " on this line is never closed. Add " + chip({ "{": "}", "(": ")", "[": "]" }[m[1]]) + " where its part ends." };
    }
    if ((m = /^Unmatched '(.)'/.exec(msg))) { return { line: line, html: "There is a " + chip(m[1]) + " here with no opening bracket before it. Delete it, or add the opening bracket." }; }
    if ((m = /^Unterminated comment starting line (\d+)/.exec(msg))) { return { line: +m[1], html: "The comment that starts on this line never ends. Add " + chip("*/") + " at its end." }; }
    m = /unexpected (?:token|variable|identifier|integer|floating-point number|double-quoted string|single-quoted string|string content|fully qualified name) "([\s\S]*?)"(?:, expecting ([\s\S]*))?$/.exec(msg);
    var what = m ? m[1] : /unexpected end of file/.test(msg) ? null : undefined, k = -1;
    if (what === undefined) { return { line: line, html: "PHP cannot read this line. It says: " + esc(msg) + "." }; }
    if (what === null) { k = sig.length; } else {
      for (i = 0; i < sig.length; i++) {
        var v = sig[i].t === "str" ? sig[i].v.slice(1, sig[i].closed ? -1 : undefined) : sig[i].v;
        if (sig[i].line <= line && sig[i].last >= line && (v === what || v.indexOf(what) === 0 && sig[i].t === "str")) {
          // the same word can be on the line twice: take the first one that has something wrong before it
          if (k === -1 || !(ends(sig[k - 1]) || /^\W$/.test(what))) { k = i; }
        }
      }
    }
    var tok = sig[k], prev = sig[k - 1], before = sig[k - 2], decision = null;
    if (tok && tok.v === ";" && before && before.v === "?" && ends(prev)) { return { line: line, html: "For a second value, write two question marks: " + chip("?? " + short(prev.v)) + "." }; }
    decision = k > 0 && objectHelp(sig, k, line);
    for (i = 1; tok && i < sig.length && !decision; i++) {   // a for line can hold the same sign many times: look at each one
      if (sig[i].v === tok.v && sig[i].line === line) { decision = functionHelp(sig, i, line) || arrayHelp(sig, i, line) || loopHelp(sig, i, line) || isWord(sig[opener(sig, i) - 1], /^for$/i) && decisionHelp(sig, i, line); }
    }
    decision = decision || k > 0 && (functionHelp(sig, k, line) || decisionHelp(sig, k, line));
    if (decision) { return decision; }
    if (tok && tok.v === "<" && sig[k + 1] && sig[k + 1].s === tok.e) {   // <p> typed inside PHP
      return { line: line, html: "This looks like HTML, but PHP is still running. Put " + chip("?>") + " on the line above it, or send it with " + chip("echo") + "." };
    }
    if (tok && prev && tok.t === "id" && prev.t === "str" && prev.e === tok.s && /^"[\s\S]*="$/.test(prev.v)) {   // "<li class="new">"
      return { line: line, html: "The quote mark after " + chip("=") + " ends the text too early. Inside double quotes, use single quotes: " + chip("='" + tok.v + "'") + "." };
    }
    if (/unexpected (integer|token) "/.test(msg) && prev && prev.v === "$") { return { line: line, html: "A variable name cannot start with a number. Use a letter after the " + chip("$") + "." }; }
    if (tok && prev && tok.v === "=" && prev.t === "id" && before && before.v === "-" && sig[k - 3] && sig[k - 3].t === "var") {   // $game-name = ...
      return { line: prev.line, html: "A variable name cannot have a hyphen in it. Write " + chip(sig[k - 3].v + "_" + prev.v) + "." };
    }
    if (tok && prev && tok.t === "id" && prev.t === "var" && tok.line === prev.line && sig[k + 1] && sig[k + 1].v === "=") {   // $game name = ...
      return { line: line, html: "A variable name cannot have a space in it. Write " + chip(prev.v + "_" + tok.v) + "." };
    }
    if (tok && prev && prev.v === "<?=" && /^(echo|print)$/i.test(tok.v)) {   // <?= echo $game ?>
      return { line: line, html: chip("<?=") + " already sends the value. Delete " + chip(tok.v) + "." };
    }
    if (tok && prev && tok.v === "/" && prev.v === "<") {   // <?= $game </h2>
      return { line: line, html: "PHP is still running when it gets to the HTML tag. Put " + chip("?>") + " before the tag." };
    }
    if (tok && prev && /^(=|\+=|-=|\+\+|--|\.=)$/.test(tok.v) && prev.t === "id") { return { line: prev.line, html: "Variable names need a dollar sign. Write " + chip("$" + prev.v) + ", not " + chip(prev.v) + "." }; }
    if (tok && prev && prev.t === "id" && (!before || /^[;{}]$/.test(before.v) || before.t === "tag") && /^(str|var|num|id)$/.test(tok.t)) {
      var w = nearest(prev.v, ["echo", "print", "return", "include", "require", "function", "foreach", "for", "while", "if", "else", "elseif"]);
      if (/^(let|var|const|int|string)$/i.test(prev.v)) { return { line: prev.line, html: "PHP does not use " + chip(prev.v) + " to make a variable. Start with the dollar sign." }; }
      return { line: prev.line, html: "PHP does not know the word " + chip(prev.v) + "." + (w ? " Did you mean " + chip(w) + "?" : " Check the spelling.") };
    }
    if (tok && ends(prev) && prev.t !== "str" && /^[xX\u00d7\u00f7\u2212\u2013\u2014]$/.test(tok.v)) {   // 5 x 3, 6 \u00f7 2, 5 \u2013 3
      return { line: line, html: /[xX\u00d7]/.test(tok.v) ? "To multiply, use a star " + chip("*") + ", not " + chip(tok.v) + "." : tok.v === "\u00f7" ? "To divide, use a forward slash " + chip("/") + ", not " + chip(tok.v) + "." : "This dash is too long for PHP. Type a plain minus sign " + chip("-") + "." };
    }
    if (tok && prev && tok.v === "=" && /^[-+*\/.]$/.test(prev.v) && prev.e < tok.s) {   // $total + = 5
      return { line: line, html: "Write " + chip(prev.v + "=") + " with no space in it." };
    }
    if (ends(prev) && (!tok || /^(word|var|id|str|num)$/.test(tok.t) || tok.v === "}")) {
      if (tok && tok.v === "}" && tok.line === prev.last) { return { line: line, html: "Something is missing before " + chip("}") + ". Add a semicolon " + chip(";") + "." }; }
      if (!tok || tok.line > prev.last) {
        return { line: prev.last, html: "This line needs a semicolon " + chip(";") + " at the end." };
      }
      if (tok.t === "word" && !/^(true|false|null)$/i.test(tok.v)) { return { line: line, html: "Something is missing before " + chip(tok.v) + ". Is it a semicolon " + chip(";") + "?" }; }
      if (prev.t === "id" && FUNCS.indexOf(prev.v) !== -1) { return { line: line, html: "A function needs brackets. Write " + chip(prev.v + "(" + short(tok.v) + ")") + "." }; }
      return { line: line, html: "Something is missing between " + chip(short(prev.v)) + " and " + chip(short(tok.v)) + ". To join two pieces of text, put a dot " + chip(".") + " between them." };
    }
    if (tok && /^[;{]$/.test(tok.v) && prev) {
      var open = [];
      for (i = k - 1; i >= 0 && !/^[;{}]$/.test(sig[i].v) && sig[i].t !== "tag"; i--) {   // brackets, read backwards
        if (/^[)\]]$/.test(sig[i].v)) { open.push(sig[i].v); } else if (/^[([]$/.test(sig[i].v) && !open.pop()) {
          return { line: line, html: "A bracket is not closed. Add " + chip(sig[i].v === "(" ? ")" : "]") + " before the " + chip(tok.v) + "." };
        }
      }
      if (prev.t === "op" && tok.v === ";" && !/^[)\]]$/.test(prev.v)) { return { line: line, html: "Something is missing after " + chip(prev.v) + ". Add a value, or delete the " + chip(prev.v) + "." }; }
    }
    if (what === null) { return { line: line, html: "The code stops too early. Look for a missing " + chip(";") + " or " + chip("}") + "." }; }
    if (/expecting ";"/.test(msg)) { return { line: line, html: "PHP did not expect " + chip(what) + " here. It was looking for a semicolon " + chip(";") + "." }; }
    return { line: line, html: "PHP did not expect " + chip(short(what)) + " here. Look at this line and the line above it." };
  }
  function short(t) { t = t.replace(/\s+/g, " "); return t.length > 24 ? t.slice(0, 22) + "\u2026" : t; }

  /* ---------- Databases (PHP and SQL) ---------- */

  var DB_WORDS = { PDO: ["query", "prepare", "exec", "lastInsertId", "beginTransaction", "commit", "rollBack"], PDOStatement: ["fetch", "fetchAll", "fetchColumn", "execute", "rowCount", "bindValue"] };
  var SQL_START = /^\s*(SELECT|INSERT|UPDATE|DELETE|CREATE|DROP|ALTER|REPLACE|WITH)\b/i;
  function owner(name) { return DB_WORDS.PDO.indexOf(name) !== -1 ? "PDO" : DB_WORDS.PDOStatement.indexOf(name) !== -1 ? "PDOStatement" : ""; }
  // The SQL that the line ran: the text in ->query(...), or the last text given to the variable there. Returns its token, or null
  function sqlOf(sig, line) {
    var best = null;
    for (var i = 0; i < sig.length; i++) {
      if (sig[i].v !== "(" || !sig[i - 1] || !/^(query|prepare|exec)$/i.test(sig[i - 1].v) || sig[i - 1].line > line) { continue; }
      var arg = sig[i + 1], tok = arg && arg.t === "str" ? arg : null;
      for (var j = i; arg && arg.t === "var" && !tok && j >= 0; j--) { if (sig[j].v === arg.v && sig[j + 1].v === "=" && sig[j + 2].t === "str") { tok = sig[j + 2]; } }
      best = tok || best;
    }
    return best;
  }
  // The places for values in some SQL: ["?", "?"] or [":genre", ":max"]. Text in quote marks does not count
  function holders(sql) { return sql.v.replace(/'[^']*'/g, "").match(/\?|:[a-z_]\w*/gi) || []; }
  // Mistakes with prepared queries that give no error, only a wrong or empty page
  function sqlTips(sig) {
    var list = [];
    function tip(k, html) { list.push({ line: k.line, html: html }); }
    sig.forEach(function (k, i) {
      if (!/^(query|prepare)$/i.test(k.v) || (sig[i - 1] || {}).v !== "->" || (sig[i + 1] || {}).v !== "(") { return; }
      var sql = sqlOf(sig, k.line), want = sql ? holders(sql) : [], name, next, j, m;
      if (/^query$/i.test(k.v)) {
        if (want.length) { tip(k, chip("query()") + " cannot fill in " + chip(want[0]) + ". Use " + chip("prepare()") + " and then " + chip("execute()") + "."); }
        return;
      }
      if (sql && (m = /ORDER\s+BY\s+(\?|:\w+)/i.exec(sql.v))) { tip(sql, chip(m[1]) + " stands for a value, not for the name of a column, so this does not sort. Write the column name in the SQL."); }
      if (sql && /\bSET\b(?:(?!\bWHERE\b)[\s\S])*\bAND\b/i.test(sql.v)) { tip(sql, "Between two columns after " + chip("SET") + ", write a comma, not " + chip("AND") + "."); }
      if (sql && /^.\s*(UPDATE|DELETE)\b/i.test(sql.v) && !/\bWHERE\b/i.test(sql.v)) { tip(sql, "There is no " + chip("WHERE") + ", so this " + (/^.\s*U/i.test(sql.v) ? "changes" : "deletes") + " every row in the table."); }
      if ((sig[i - 3] || {}).v !== "=" || (sig[i - 4] || {}).t !== "var") { return; }
      name = sig[i - 4].v;   // $stmt = $db->prepare(...)
      for (next = i; next < sig.length && !(sig[next].v === name && (sig[next + 1] || {}).v === "->" && /^execute$/i.test((sig[next + 2] || {}).v)); next++) { /* to $stmt->execute */ }
      if (next === sig.length) { tip(k, "This query is ready, but it never runs. Add " + chip(name + "->execute(...);") + " before you take the rows."); return; }
      j = next + 4;   // the first token in the round brackets
      if (!want.length || !sig[j]) { return; }
      if (sig[j].v !== "[" && sig[j].v !== ")") { return; }   // the values are in a variable
      var keys = [], count = 0, deep = 0, full = false;
      if (sig[j].v === "[") {
        for (j++; j < sig.length && (deep || sig[j].v !== "]"); j++) {
          if (/^[(\[]$/.test(sig[j].v)) { deep++; } else if (/^[)\]]$/.test(sig[j].v)) { deep--; }
          if (!deep && sig[j].v === ",") { count += full ? 1 : 0; full = false; } else { full = true; }
          if (!deep && sig[j].t === "str" && (sig[j + 1] || {}).v === "=>") { keys.push(sig[j].v.slice(1, -1).replace(/^:/, "")); }
        }
        count += full ? 1 : 0;
      }
      if (want[0] === "?") { if (count < want.length) { tip(sig[next], "The SQL has " + want.length + " question mark" + (want.length === 1 ? "" : "s") + ", but " + chip("execute()") + " gets " + (count || "no") + " value" + (count === 1 ? "" : "s") + "."); } return; }
      m = want.filter(function (w) { return keys.indexOf(w.slice(1)) === -1; })[0];
      if (m) { tip(sig[next], "The SQL has " + chip(m) + ", but " + chip("execute()") + " gets no value with this name. Add " + chip("\"" + m.slice(1) + "\" => ...") + "."); }
    });
    return list;
  }
  // db as js/sql-run.js wants it: only the tables of the file that the code opened
  function schemaOf(db, name) {
    var tables = [];
    (db || []).forEach(function (f) { if (!name || f.file === name) { tables = tables.concat(f.tables.map(function (t) { return { name: t.name, columns: t.columns.map(function (c) { return { name: c }; }) }; })); } });
    return { tables: tables, views: [] };
  }
  function dsnOf(sig) {   // the text that new PDO gets: { tok, name: "shop.db" }, or null
    for (var i = sig.length - 1; i >= 0; i--) {
      if (sig[i].t === "str" && /^.\s*sqlite:/i.test(sig[i].v)) { return { tok: sig[i], name: sig[i].v.slice(1, -1).replace(/^\s*sqlite:/i, "") }; }
    }
    return null;
  }
  function emptyFile(sig, db) {   // the code opened a file with no tables, and there is a file that has some
    var dsn = dsnOf(sig), full = (db || []).filter(function (f) { return f.tables.length; })[0];
    if (!dsn || !full || dsn.name === full.file || !(db || []).some(function (f) { return f.file === dsn.name && !f.tables.length; })) { return null; }
    return { line: dsn.tok.line, html: "There was no database file called " + chip(dsn.name) + ", so a new, empty one was made. Did you mean " + chip("sqlite:" + full.file) + "?" };
  }
  // Errors from PDO and SQLite while the page runs. Returns { line, file, html } or null
  function dbErrors(text, err, sig, db) {
    var m, line = err.line, here = sig.filter(function (k) { return k.line === line; }), at, name, own, sql, list;
    function say(html, l) { return { line: l || line, file: err.file, html: html }; }
    function before(word, sign) { for (var i = 2; i < here.length; i++) { if (here[i].v === word && here[i - 1].v === sign) { return here[i - 2]; } } return null; }   // $db in $db->query
    function made(v) { return sig.some(function (k, i) { return k.v === v && (sig[i + 1] || {}).v === "=" && isWord(sig[i + 2], /^new$/i); }); }   // $now = new DateTime()
    if ((m = /undefined function (\w+)\(\)/i.exec(text)) && (at = before(m[1], ".")) && at.t === "var" && made(at.v)) { return say("PHP uses an arrow " + chip("->") + " here, not a dot. Write " + chip(at.v + "->" + m[1] + "()") + "."); }
    if (/undefined function DateTime\(\)/i.test(text)) { return say("The word " + chip("new") + " is missing. Write " + chip("new DateTime(...)") + "."); }
    if ((m = /Class "(\w+)" not found/.exec(text)) && nearest(m[1], ["DateTime"])) { return say("PHP does not know the class " + chip(m[1]) + ". Did you mean " + chip("DateTime") + "?"); }
    if ((m = /Call to undefined method DateTime::(\w+)\(\)/.exec(text))) { name = nearest(m[1], ["format", "modify"]); return say("This object has no method " + chip(m[1] + "()") + "." + (name ? " Did you mean " + chip(name + "()") + "?" : " Check the spelling.")); }
    if ((m = /Undefined property: DateTime::\$(format|modify)/.exec(text))) { return say("A method needs round brackets. Write " + chip(m[1] + "(...)") + "."); }
    if (/Object of class DateTime could not/.test(text)) { return say("This variable holds an object, not text. Call one of its methods, such as " + chip("->format(\"Y\")") + "."); }
    if ((m = /undefined function (\w+)\(\)/i.exec(text)) && (own = owner(m[1]))) {
      at = before(m[1], ".");
      if (at && at.t === "var") { return say("PHP uses an arrow " + chip("->") + " here, not a dot. Write " + chip(at.v + "->" + m[1] + "()") + "."); }
      return say(chip(m[1] + "()") + " belongs to an object. Write the object and an arrow first: " + chip((own === "PDO" ? "$db->" : "$result->") + m[1] + "()") + ".");
    }
    if (/undefined function PDO\(\)/i.test(text)) { return say("The word " + chip("new") + " is missing. Write " + chip("new PDO(...)") + "."); }
    if ((m = /Class "(\w+)" not found/.exec(text)) && nearest(m[1], ["PDO"])) { return say("PHP does not know " + chip(m[1]) + ". Did you mean " + chip("PDO") + "? The last letter is O, not zero."); }
    if ((m = /Undefined constant "(P\w*D_\w+)"/.exec(text))) { return say("PHP does not know " + chip(m[1]) + ". Did you mean " + chip("PASSWORD_DEFAULT") + "?"); }
    if (/Undefined constant/.test(text) && here.some(function (k, i) { return /^sqlite$/i.test(k.v) && k.t === "id" && (here[i + 1] || {}).v === ":"; })) { return say("The address of the database is text, so it needs quote marks: " + chip("\"sqlite:shop.db\"") + "."); }
    if (/could not find driver|must be a valid data source name/.test(text)) { return say("PHP cannot read the address of the database. It starts with " + chip("sqlite:") + " and then the file name, such as " + chip("\"sqlite:shop.db\"") + "."); }
    if (/unable to open database file/.test(text)) { return say("PHP cannot open this database file. Check the name after " + chip("sqlite:") + "."); }
    if (/PDO::__construct\(\) expects/.test(text)) { return say("Say which database to open, such as " + chip("new PDO(\"sqlite:shop.db\")") + "."); }
    if (/file is not a database/.test(text)) { return say("This file is not a database. Check the name after " + chip("sqlite:") + "."); }
    if ((m = /Call to undefined method (PDO|PDOStatement)::(\w+)\(\)/.exec(text))) {
      own = owner(m[2]);
      if (own && m[2] === "execute") { return say(chip("execute()") + " belongs to a prepared query. First write " + chip("$stmt = $db->prepare($sql);") + " and then " + chip("$stmt->execute(...)") + "."); }
      if (own && m[2] === "rowCount") { return say(chip("rowCount()") + " belongs to the prepared query, not to the database. Write " + chip("$stmt->rowCount()") + "."); }
      if (own) { return say(own === "PDO" ? chip(m[2] + "()") + " belongs to the database, not to the result. Write " + chip("$db->" + m[2] + "()") + "." : chip(m[2] + "()") + " belongs to the result of a query, not to the database. Keep the result first, such as " + chip("$result = $db->query($sql);")); }
      name = nearest(m[2], DB_WORDS[m[1]]) || nearest(m[2], DB_WORDS.PDO.concat(DB_WORDS.PDOStatement));
      return say((m[1] === "PDO" ? "A database" : "A result") + " has no method " + chip(m[2] + "()") + "." + (name ? " Did you mean " + chip(name + "()") + "?" : " Check the spelling."));
    }
    if ((m = /Undefined property: (PDO|PDOStatement)::\$(\w+)/.exec(text))) {
      if (owner(m[2])) { return say("A method needs round brackets. Write " + chip(m[2] + "()") + "."); }
      return m[1] === "PDOStatement" ? say("This is the result of the query, not a row. First take a row with " + chip("fetch()") + ". Then write the column name in square brackets.") : null;
    }
    if (/Object of class PDOStatement could not|Cannot use object of type PDOStatement as array/.test(text)) { return say("This is the result of the query, not a row. First take a row: " + chip("$row = $result->fetch();")); }
    if (/Object of class PDO could not|Cannot use object of type PDO as array/.test(text)) { return say("This variable is the open database. You cannot print it. Send it a query first."); }
    if ((m = /member function (\w+)\(\) on (\w+)/.exec(text)) && (own = owner(m[1]))) {
      at = before(m[1], "->");
      if (!at || at.t !== "var") { return null; }
      list = sig.filter(function (k, i) { return k.t === "var" && (sig[i + 1] || {}).v === "="; }).map(function (k) { return k.v; });
      name = m[2] === "null" && list.indexOf(at.v) === -1 && nearest(at.v, list);
      if (name) { return say("The variable " + chip(at.v) + " has no value yet. Did you mean " + chip(name) + "?"); }
      if (m[2] === "true" && own !== "PDO") { return say(chip("execute()") + " gives back only true. The rows are in the prepared query, so write " + chip("$stmt->" + m[1] + "()") + "."); }
      if (own === "PDOStatement" && m[2] === "null" && at.v !== "$stmt" && sig.some(function (k, i) { return k.v === "$stmt" && (sig[i + 1] || {}).v === "="; })) { return say("The rows are in the prepared query. Write " + chip("$stmt->" + m[1] + "()") + "."); }
      if (m[1] === "execute") { return say(chip(at.v) + " is " + kind(m[2]) + ", not a prepared query. First write " + chip("$stmt = $db->prepare($sql);") + " and then " + chip("$stmt->execute(...)") + "."); }
      return say(own === "PDO" ? chip(at.v) + " is not an open database. First write " + chip(at.v + " = new PDO(...);") : chip(at.v) + " is " + kind(m[2]) + ", not the result of a query. Keep the result first, such as " + chip("$result = $db->query($sql);"));
    }
    if (/array offset on null/.test(text) && !sig.some(function (k) { return k.v === "fetch" || k.v === "fetchAll"; }) && sig.some(function (k, i) { return k.v === "query" && (sig[i - 1] || {}).v === "->"; }) &&
      (at = here.filter(function (k, i) { return k.t === "var" && (here[i + 1] || {}).v === "[" && !gives(sig, k.v, 0, sig.length); })[0])) {
      return say("The variable " + chip(at.v) + " has no row in it yet. First take one from the result: " + chip(at.v + " = $result->fetch();"));
    }
    function filled(v, method) {   // does the code have $games = ...->fetchAll()?
      return sig.some(function (k, i) {
        if (k.v !== v || (sig[i + 1] || {}).v !== "=") { return false; }
        for (var j = i + 2; j < sig.length && sig[j].v !== ";"; j++) { if (sig[j].v === method && sig[j - 1].v === "->") { return true; } }
        return false;
      });
    }
    // Lists of rows (Section 2). loop: the first variable in the foreach (...) on this line or above it
    var loop = sig.filter(function (k, i) { return i > 1 && k.t === "var" && k.line <= line && isWord(sig[i - 2], /^foreach$/i) && sig[i - 1].v === "("; }).pop();
    if (/Undefined array key "\w+"/.test(text) && (at = here.filter(function (k, i) { return k.t === "var" && (here[i + 1] || {}).v === "[" && (here[i + 2] || {}).t === "str" && filled(k.v, "fetchAll"); })[0])) {
      return say(chip(at.v) + " is the whole list, not one row. In a " + chip("foreach") + " loop, read the value from the row: " + chip("$game[\"title\"]") + ".");
    }
    if (loop && /array offset on (int|float|string)|offset of type string on string|Illegal string offset/.test(text) && filled(loop.v, "fetch")) {
      return say(chip(loop.v) + " holds only one row, because " + chip("fetch()") + " takes one. For a list, use " + chip("fetchAll()") + ".");
    }
    if (loop && loop.line === line && !gives(sig, loop.v, 0, sig.length) && /Undefined variable|null given/.test(text) && sig.some(function (k, i) { return k.v === "query" && (sig[i - 1] || {}).v === "->"; })) {
      at = here.filter(function (k, i) { return k.t === "var" && isWord(here[i - 1], /^as$/i) && filled(k.v, "fetchAll"); })[0];
      if (at) { return say("The two names are the wrong way round. First the list, then one row: " + chip("foreach (" + at.v + " as " + loop.v + ") {") + "."); }
      return say("The list " + chip(loop.v) + " has no rows yet. Above the loop, write " + chip(loop.v + " = $result->fetchAll();") + ".");
    }
    if (/count\(\).*PDOStatement given/.test(text)) { return say(chip("count()") + " cannot count a result. First take the rows: " + chip("$games = $result->fetchAll();") + " Then count the array."); }
    if (/array offset on false/.test(text) && sig.some(function (k) { return k.v === "fetch"; })) { return say("There is no row here. The query found nothing, or " + chip("fetch()") + " has already given you the last row."); }
    if ((m = /Undefined array key "(\w+)"/.exec(text)) && sig.some(function (k) { return /^fetch(All)?$/.test(k.v); }) && !here.some(function (k) { return /^\$_/.test(k.v); })) {
      at = here.filter(function (k, i) { return k.t === "str" && k.v.slice(1, -1) === m[1] && (here[i - 1] || {}).v === "["; })[0];
      list = [];
      schemaOf(db).tables.forEach(function (t) { t.columns.forEach(function (c) { list.push(c.name); }); });
      sql = sqlOf(sig, line);
      if (sql && list.indexOf(m[1]) !== -1) { return say("The query did not ask for the column " + chip(m[1]) + ". Add it after " + chip("SELECT") + "."); }
      name = nearest(m[1], list);
      if (name) { return say("The row has no column " + chip(m[1]) + ". Did you mean " + chip(name) + "?"); }
    }
    if (/headers (already|have already been) sent/.test(text)) {
      m = /(?:output started at|sent from) [^\s:]*?([\w-]+\.php)(?::| on line )(\d+)/.exec(text);
      return say(chip(/session/i.test(text) ? "session_start()" : /cookie/i.test(text) || here.some(function (k) { return /^setcookie$/i.test(k.v); }) ? "setcookie()" : "header()") + " must come before anything is sent to the browser." + (m ? " Line " + m[2] + " of " + chip(m[1]) + " has already sent something: HTML, an " + chip("echo") + " or an empty line above " + chip("<?php") + "." : ""));
    }
    if (/Undefined (global )?variable \$_SESSION/.test(text)) { return say("There is no session yet. Write " + chip("session_start();") + " at the top, before you use " + chip("$_SESSION") + "."); }
    if (/session is already active/.test(text)) { return say(chip("session_start()") + " runs two times. Keep only the first one."); }
    if (/no active session|uninitialized session/i.test(text)) { return say("There is no session yet. Write " + chip("session_start();") + " at the top of this page too."); }
    if (/UNIQUE constraint failed: (\S+)/.test(text)) { return say("This value is already in the table. The column " + chip(/failed: (\S+)/.exec(text)[1].replace(/^\w+\./, "")) + " cannot have the same value two times."); }
    if ((m = /NOT NULL constraint failed: \w+\.(\w+)/.exec(text))) { return say("The column " + chip(m[1]) + " must have a value, but it gets none. Check the column names, " + chip("VALUES") + " and the array in " + chip("execute()") + "."); }
    if (/Invalid parameter number|column index out of range/.test(text)) {
      sql = sqlOf(sig, line);
      if (sql && (m = /'[^']*?(:[a-z]\w*|\?)[^']*'/i.exec(sql.v))) {   // '?' or '%:find%'
        at = sql.line + sql.v.slice(0, m.index).split("\n").length - 1;
        return say(/%/.test(m[0]) ? "In quote marks, " + chip(m[1]) + " is only text. Write " + chip("LIKE " + m[1]) + " in the SQL, and put the " + chip("%") + " signs in the value: " + chip("\"%$q%\"") + "." : "Delete the quote marks around " + chip(m[1]) + ". In quote marks, it is only text and not a place for a value.", at);
      }
      if (sql && !holders(sql).length) { return say("The SQL has no place for a value. Write " + chip("?") + ", or a name such as " + chip(":id") + ", where the value goes."); }
      if (sql && holders(sql)[0] === "?") { return say("The number of values is wrong. Each " + chip("?") + " in the SQL needs one value in the array, in the same order."); }
      return say("The values do not match the names in the SQL. Each name, such as " + chip(":id") + ", needs one value with the same name.");
    }
    if (/^Attempt to read property|^Warning: Attempt to read property/.test(text) && (at = here.filter(function (k, i) { return k.t === "str" && (here[i + 1] || {}).v === "->"; })[0])) { return say("Between a name and its value, write " + chip("=>") + ", not " + chip("->") + ": " + chip(at.v + " => ...") + "."); }
    if (/PDOStatement::execute\(\).*must be of type/.test(text)) { return say("Give " + chip("execute()") + " an array, even for one value: " + chip("execute([\"id\" => $id])") + "."); }
    if (/PDO::(query|exec|prepare)\(\).*(must not be empty|expects at least 1)/.test(text)) { return say("There is no SQL here. Write a query as text in the brackets."); }
    if ((m = /^PDOException: SQLSTATE\[\w+\]: (?:General error|Integrity constraint violation|[\w ]+): \d+ ([\s\S]*)$/.exec(text))) {
      name = emptyFile(sig, db);
      if (name && /no such table/.test(m[1])) { name.file = err.file; return name; }
      sql = sqlOf(sig, line);
      if ((at = /^near "(:\w+|\?)": syntax error/.exec(m[1]))) { return say(chip(at[1]) + " cannot stand for a name or a word of SQL. It can only stand for a value, such as a text or a number."); }
      // SQL stopped at text that is not in the code, and a variable is in quote marks: its value, such as Kid's, has a quote mark
      at = /^near "([\s\S]*)": syntax error|^unrecognized token: "([\s\S]*)"/.exec(m[1]);
      own = sql && /'[^'$]*\{?(\$\w+)[^']*'/.exec(sql.v);
      at = at && (at[1] || at[2]);
      if (at && own && (/^\w+$/.test(at) ? sql.v.split(/\W+/).indexOf(at) : sql.v.indexOf(at)) === -1) {
        return say("The value in " + chip(own[1]) + " has a quote mark in it. The quote mark ends the text too early, and SQL cannot read the rest. This is why joining a value into SQL is not safe.");
      }
      if (sql && G.SqlRun && G.SqlRun.explain) {   // the same sentences as in the SQL courses
        own = dsnOf(sig);
        at = G.SqlRun.explain({ message: m[1] }, sql.v.slice(1, sql.closed ? -1 : undefined), schemaOf(db, own && (db || []).some(function (f) { return f.file === own.name; }) ? own.name : ""));
        return say(at.html.replace(/the Tables panel/g, "the Database tab").replace(/,? or press Reset database[^.]*\./i, ".").replace(/ Press Reset database[^.]*\./i, ""), sql.line + Math.max(at.line || 1, 1) - 1);
      }
      return say("The database says: " + esc(m[1]) + ".");
    }
    return null;
  }
  // Mistakes with -> and with SQL in the code, which stop PHP from reading it. k: the token PHP did not expect
  function objectHelp(sig, k, line) {
    var tok = sig[k], prev = sig[k - 1], before = sig[k - 2], open;
    function say(html, l) { return { line: l || line, html: html }; }
    if (!tok || !prev) { return null; }
    if (tok.v === "=>" && prev.t === "var" && sig[k + 1] && owner(sig[k + 1].v)) { return say("Write the arrow with a minus sign: " + chip(prev.v + "->" + sig[k + 1].v + "()") + "."); }
    if (tok.v === ">" && prev.v === "-" && before && before.t === "var") { return say("Write the arrow " + chip("->") + " with no space in it."); }
    for (open = k; open >= 0; open = opener(sig, open)) {   // ->query(SELECT ...)
      if (sig[open].v === "(" && sig[open + 1] && sig[open + 1].t === "id" && SQL_START.test(sig[open + 1].v + " ") && sig[open - 1] && /^(query|prepare|exec)$/i.test(sig[open - 1].v)) {
        return say("SQL is text in PHP, so put quote marks around the whole query.", sig[open + 1].line);
      }
    }
    if (prev.v === "=" && tok.t === "id" || before && before.v === "=" && prev.t === "id" && SQL_START.test(prev.v + " ")) {   // $sql = SELECT * FROM games;
      if (SQL_START.test((before && before.v === "=" ? prev.v : tok.v) + " ")) { return say("SQL is text in PHP, so put quote marks around the whole query."); }
    }
    return null;
  }

  // Errors about arrays while the page runs. sig: the tokens. Returns one sentence as HTML, or null
  function arrayErrors(text, sig, line) {
    var m, here = [], items = {};
    sig.forEach(function (k, i) {
      if (k.line === line) { here.push(i); }
      if (isWord(k, /^as$/i) && sig[i - 1].t === "var" && sig[i + 1] && sig[i + 1].t === "var") { items[sig[i - 1].v] = sig[i + 1].v; }   // $games as $game
    });
    function find(test) { var i = here.filter(test)[0]; return i === undefined ? null : i; }
    function member(name, i) {   // $games.length, $games->push(), $game.name
      var v = sig[i - 2].v;
      if (/^(length|count|size)$/i.test(name)) { return "To count the items, write " + chip("count(" + v + ")") + "."; }
      if (/^(push|add|append)$/i.test(name)) { return "To add an item, write " + chip(v + "[] = ") + " and then the new item."; }
      return "To read a named key, write " + chip(v + "[\"" + name + "\"]") + ".";
    }
    if ((m = /Undefined constant "(\w+)"|undefined function (\w+)\(\)|property "(\w+)" on array|member function (\w+)\(\) on array/.exec(text))) {
      var name = m[1] || m[2] || m[3] || m[4], at = find(function (i) { return i > 1 && sig[i].v === name && /^(\.|->)$/.test(sig[i - 1].v) && sig[i - 1].s === sig[i - 2].e && sig[i].s === sig[i - 1].e && sig[i - 2].t === "var"; });
      if (at !== null) { return member(name, at); }
      if (m[2] && /^(length|len|size)$/i.test(name)) { return "PHP does not know the function " + chip(name + "()") + ". To count the items of an array, use " + chip("count()") + "."; }
    }
    if (/callback must|not callable|Class "[^"]*" not found/.test(text) && (at = find(function (i) { return sig[i].t === "var" && sig[i + 1] && sig[i + 1].v === "("; })) !== null) {   // $count($a) or $a(0)
      return FUNCS.indexOf(sig[at].v.slice(1)) !== -1 ? "The name of a function has no dollar sign. Write " + chip(sig[at].v.slice(1) + "()") + "." : "To read one item, use square brackets, not round ones: " + chip(sig[at].v + "[0]") + ".";
    }
    if (/Attempt to assign property/.test(text) && find(function (i) { return isWord(sig[i], /^foreach$/i); }) !== null) { return "Put an arrow " + chip("=>") + " between the key and the value, not " + chip("->") + "."; }
    if (/Unsupported operand types: array \+/.test(text)) { return "You cannot add an item with a plus sign. Write " + chip("$games[] = ") + " and then the new item."; }
    if (/Cannot use \[\] for reading/.test(text)) { return "Empty brackets only add an item. To read one, put its number or key in the brackets: " + chip("$games[0]") + "."; }
    if (/could not be passed by reference/.test(text)) { return "Put the list in a variable first. Then write that variable in the brackets."; }
    if ((m = /Addition is not supported on type (\w+)/.exec(text))) { return chip("array_sum()") + " adds only numbers, but this array holds " + (m[1] === "array" ? "other arrays. Collect the numbers in a new array first." : "text too."); }
    if ((m = /foreach\(\) argument must be of type array\|object, (\w+) given|array offset on (\w+)$/.exec(text))) {
      if ((m[1] || m[2]) === "true") { return "This variable holds true, not an array. " + chip("sort()") + " changes the array itself, so write only " + chip("sort($games);") + ", with nothing in front of it."; }
      if (m[2]) { return "The value before the square brackets is not an array. It is " + kind(m[2]) + "."; }
      return m[1] === "null" ? "This array has no value yet. Write the array first, then " + chip("as") + ", then the name for one item: " + chip("foreach ($games as $game) {") + "." : chip("foreach") + " needs an array, but it got " + kind(m[1]) + ".";
    }
    if (/Undefined array key "/.test(text)) {
      at = find(function (i) { return items[sig[i].v] && sig[i + 1] && sig[i + 1].v === "[" && sig[i + 2] && (sig[i + 2].t === "str" || sig[i + 2].v === items[sig[i].v]); });
      if (at !== null) {
        var item = items[sig[at].v];
        return sig[at + 2].v === item ? chip(item) + " is the item itself, not its number. Write only " + chip(item) + "." : chip(sig[at].v) + " is the whole list. In the loop, one record is " + chip(item) + ", so write " + chip(item + "[" + sig[at + 2].v + "]") + ".";
      }
      at = find(function (i) { return sig[i].t === "var" && sig[i + 1] && sig[i + 1].v === "[" && sig[i + 2] && sig[i + 2].t === "str" && (sig[firstList(sig, sig[i].v)] || {}).v === "["; });
      if (at !== null) { return chip(sig[at].v) + " is a list of records. Say which record first: " + chip(sig[at].v + "[0][" + sig[at + 2].v + "]") + "."; }
    }
    if ((m = /Undefined array key (-?\d+)/.exec(text)) && find(function (i) { return sig[i].t === "var" && namedKeys(sig, sig[i].v); }) !== null) { return "This array has named keys, so there is no item " + chip(m[1]) + ". Use a key, such as " + chip("$price[\"Maze\"]") + "."; }
    if (/Array to string/.test(text) && find(function (i) { return sig[i].t === "str" && /\$\w+\[\w+\]\[/.test(sig[i].v); }) !== null) { return "Two pairs of brackets do not work inside text. Put the value in a variable first, such as " + chip("$name = $games[0][\"name\"];") + "."; }
    return null;
  }
  // Does the first $name = [...] in the code start with a named key? And is it a list of records, [[...], [...]]?
  function firstList(sig, name) { for (var i = 0; i < sig.length - 4; i++) { if (sig[i].v === name && sig[i + 1].v === "=" && sig[i + 2].v === "[") { return i + 3; } } return -1; }
  function namedKeys(sig, name) { var i = firstList(sig, name); return i !== -1 && sig[i + 1].v === "=>"; }

  // err: one item from readLog. code: the text of the file it is in. files: every file of the page. Returns { line, file, html }
  function explain(err, code, files, db) {
    var msg = err.message, m, line = err.line, out = function (html, l, file) { return { line: l || line, file: file || err.file, html: html }; };
    code = code || "";
    if (/^(Parse|Syntax) error$/.test(err.level) || /^syntax error|^Unclosed|^Unmatched/.test(msg)) {
      var p = parseHelp(msg.replace(/^syntax error, /, ""), line, code);
      p.file = err.file;
      return p;
    }
    var vars = {}, made = [];
    scan(code).forEach(function (k, i, a) {
      if (k.t === "var") { vars[k.v] = true; }
      if (k.t === "word" && /^function$/i.test(k.v) && a[i + 1] && a[i + 1].t === "id") { made.push(a[i + 1].v); }
    });
    var text = msg.replace(/^Uncaught /, "");
    var site = files || {}, ours;
    if (!files) { site[err.file] = code; }
    if ((m = /no such table: (\w+)/.exec(text))) {   // a ready file, such as staff.php, makes this table
      var maker = Object.keys(site).filter(function (n) { return n !== err.file && new RegExp("EXISTS\\s+" + m[1] + "\\b", "i").test(site[n]); })[0];
      if (maker && code.indexOf(maker) === -1) { return out("The file " + chip(maker) + " makes the table " + chip(m[1]) + ". Load it first: " + chip("require \"" + maker + "\";") + "."); }
    }
    ours = dbErrors(text, err, codeOf(site[err.file]), db);
    if (ours) { return ours; }
    ours = formErrors(text, err, site);
    if (ours) { return out(ours); }
    var array = arrayErrors(text, scan(code).filter(function (k) { return k.t !== "com" && k.t !== "html"; }), line);
    if (array) { return out(array); }
    ours = functionErrors(text, err, site);
    if (ours) { return ours; }
    if ((m = /^Undefined variable (\$\S+)/.exec(text))) {
      delete vars[m[1]];
      var near = nearest(m[1], Object.keys(vars));
      return out("The variable " + chip(m[1]) + " has no value yet." + (near ? " Did you mean " + chip(near) + "?" : " Give it a value before you use it, and check the spelling."));
    }
    if ((m = /Call to undefined function (\S+?)\(\)/.exec(text))) {
      Object.keys(files || {}).forEach(function (n) { made = made.concat(Object.keys(functionsIn(codeOf(files[n])))); });
      var f = nearest(m[1], FUNCS.concat(made));
      return out("PHP does not know the function " + chip(m[1] + "()") + "." + (f ? " Did you mean " + chip(f + "()") + "?" : " Check the spelling."));
    }
    if ((m = /Undefined constant "([^"]*)"/.exec(text))) {
      if (/[\u2018\u2019\u201c\u201d]/.test(m[1])) { return out("The quotes on this line are curly (\u201c \u201d). PHP needs straight quotes: " + chip("\"") + " or " + chip("'") + "."); }
      if (vars["$" + m[1]]) { return out("The dollar sign is missing. Write " + chip("$" + m[1]) + ", not " + chip(m[1]) + "."); }
      return out(chip(m[1]) + " is not in quotes, so PHP does not know what it is. Text needs quotes: " + chip("\"" + m[1] + "\"") + ". A variable needs a dollar sign: " + chip("$" + m[1]) + ".");
    }
    if (/^DivisionByZeroError|Division by zero|Modulo by zero/.test(text)) { return out("This line divides by zero. No computer can do that. Check the number after " + (/Modulo/.test(text) ? chip("%") : chip("/")) + "."); }
    if ((m = /Unsupported operand types: (\w+) (\S+) (\w+)/.exec(text))) {
      if (m[2] === "+" && (m[1] === "string" || m[3] === "string")) { return out("PHP cannot add text with " + chip("+") + ". To join text, use a dot: " + chip(".") + "."); }
      return out("PHP cannot use " + chip(m[2]) + " with " + kind(m[1]) + " and " + kind(m[3]) + ". Check the values on this line.");
    }
    if (/^(?:ValueError: )?random_int\(\): Argument #1.*less than or equal/.test(text)) { return out("Put the smallest number first in " + chip("random_int()") + ", such as " + chip("random_int(1, 6)") + "."); }
    if ((m = /Implicit conversion from float(?:-string)? "?([\d.-]+)"? to int/.exec(text))) { return out("This line needs whole numbers, but " + chip(m[1]) + " has a decimal part. Use whole numbers, or " + chip("round()") + " the number first."); }
    if (/A non-numeric value|A well formed/.test(text)) { return out("This line does maths with a value that is not only a number, such as " + chip("\"5 apples\"") + ". Use a plain number."); }
    if ((m = /Undefined array key ("?)([^"]*)\1/.exec(text))) {
      return out("There is no item " + chip(m[1] + m[2] + m[1]) + " in this array." + (m[1] ? " Check the spelling of the key." : " The first item is number 0, so the last one is one less than the count. If the keys are names, write the name in quote marks."));
    }
    if (/Array to string conversion/.test(text)) { return out("This line tries to print a whole array. Print one item, or use a " + chip("foreach") + " loop."); }
    if ((m = /(\S+)\(\) expects (?:exactly|at least|at most) (\d+) arguments?, (\d+) given/.exec(text))) {
      return out("The function " + chip(m[1] + "()") + " needs " + m[2] + " value" + (m[2] === "1" ? "" : "s") + " in its brackets. You gave it " + m[3] + ".");
    }
    if ((m = /Too few arguments to function (\S+?)\(\), (\d+) passed(?: in (\S+) on line (\d+))? and (exactly|at least) (\d+) expected/.exec(text))) {
      return out("Your function " + chip(m[1] + "()") + " needs " + (m[5] === "exactly" ? "" : "at least ") + m[6] + " value" + (m[6] === "1" ? "" : "s") + " in its brackets. You gave it " + m[2] + ".", +m[4], m[3]);
    }
    if ((m = /(\S+)\(\): Argument #(\d+)(?: \((\$\w+)\))? must be of type (\S+), (\S+) given(?:, called in (\S+) on line (\d+))?/.exec(text))) {
      return out("The function " + chip(m[1].replace(/^TypeError: /, "") + "()") + " needs " + kind(m[4]) + " for value " + m[2] + ", but it got " + kind(m[5]) + ".", +m[7], m[6]);
    }
    if ((m = /Failed open(?:ing)? (?:required )?'([^']+)'/.exec(text))) { return out("PHP cannot find the file " + chip(m[1]) + ". Check its name and its ending."); }
    if (/Failed to open stream/.test(text)) { return out("PHP cannot open the file on this line. Check its name and its ending."); }
    if ((m = /Cannot redeclare (?:function )?(\S+?)\(\)/.exec(text))) { return out("There are two functions called " + chip(m[1] + "()") + ". Give one of them another name."); }
    if (/UnhandledMatchError/.test(text)) { return out("No line of the " + chip("match") + " fits this value. Add a " + chip("default") + " line."); }
    return out("PHP says: " + esc(text.replace(/^(?:[A-Z]\w*)?(?:Error|Exception): /, "")) + ".");
  }
  // The help to show for a run: one sentence for each line with an error, three at most. files: the job's files. db: the databases after the run
  function help(errors, files, db) {
    var list = [], seen = {}, noRow = errors.some(function (e) { return /array offset on false/.test(e.message); });
    errors.filter(function (e) { return !(noRow && /Passing null to parameter/.test(e.message)); }).reverse().forEach(function (e) {   // include gives two warnings, and the second one is clearer
      var h = explain(e, (files || {})[e.file] || "", files, db), key = h.file + ":" + h.line;
      if (!seen[key]) { seen[key] = true; list.unshift(h); }
    });
    return list.slice(0, 3);
  }
  function kind(t) {
    t = t.replace(/^\?/, "");
    return { string: "text", int: "a whole number", float: "a number", array: "an array", bool: "true or false", "null": "nothing (null)", "int|float": "a number", "true": "true", "false": "false" }[t] || "a value of type " + chip(t);
  }

  // Mistakes that give no error message. Returns [{ line, html }]
  // Tips for loops that run, but not as planned. at: the place of for or while in toks. ended: the run was stopped at its limit
  function loopTips(toks, at, ended) {
    var list = [], isFor = /^for$/i.test(toks[at].v), parts = [[]], j, deep = 0, last, end, step, test, name;
    function tip(k, html) { list.push({ line: k.line, html: html }); }
    function changes(from, to, names) {   // is one of these variables given a new value between two places?
      for (var i = from; i < to; i++) {
        if (toks[i].t === "var" && names.indexOf(toks[i].v) !== -1 && (/^(\+\+|--|=|[-+*\/%.]=)$/.test((toks[i + 1] || {}).v) || /^(\+\+|--)$/.test((toks[i - 1] || {}).v))) { return true; }
      }
      return false;
    }
    if (!toks[at + 1] || toks[at + 1].v !== "(") { return list; }
    for (j = at + 1; j < toks.length; j++) {
      if (toks[j].v === "(" && !deep++) { continue; }
      if (toks[j].v === ")" && !--deep) { break; }
      if (toks[j].v === ";" && deep === 1) { parts.push([]); } else { parts[parts.length - 1].push(toks[j]); }
    }
    last = toks[j + 1];
    if (last && last.v === ";" && (isFor || (toks[j + 2] || {}).v === "{")) {
      tip(last, "The semicolon after the round brackets ends the loop too early, so the block is not repeated. Delete the semicolon.");
      return list;
    }
    for (end = j + 1, deep = 0; end < toks.length; end++) {   // the end of the block
      if (toks[end].v === "{") { deep++; } else if (toks[end].v === "}" && --deep <= 0) { break; }
    }
    test = isFor ? parts[1] || [] : parts[0];
    var names = test.filter(function (k) { return k.t === "var"; }).map(function (k) { return k.v; });
    if (isFor && test.length > 2 && test[0].t === "var" && test[1].v === "=") { tip(test[1], "One " + chip("=") + " stores a value, so the loop never ends. In the condition, use a sign such as " + chip("<=") + "."); }
    if (isFor && parts.length === 3) {
      step = parts[2];
      name = (step.filter(function (k) { return k.t === "var"; })[0] || {}).v;
      if (step.length === 3 && step[0].t === "var" && /^[-+]$/.test(step[1].v)) {
        tip(step[0], chip(name + " " + step[1].v + " " + step[2].v) + " does a sum, but " + chip(name) + " does not change. Write " + chip(step[2].v === "1" ? name + step[1].v + step[1].v : name + " " + step[1].v + "= " + step[2].v) + ".");
      } else if (step.length === 2 && test.length === 3 && test[0].v === name && /^(\+\+|--)$/.test(step[1].v)) {
        if (step[1].v === "--" && /^<=?$/.test(test[1].v)) { tip(step[0], chip(name + "--") + " counts down, but " + chip(test[1].v) + " is the test for counting up. To count up, write " + chip(name + "++") + ". To count down, test with " + chip(">=") + "."); }
        if (step[1].v === "++" && /^>=?$/.test(test[1].v)) { tip(step[0], chip(name + "++") + " counts up, but " + chip(test[1].v) + " is the test for counting down. To count down, write " + chip(name + "--") + ". To count up, test with " + chip("<=") + "."); }
      }
      if (ended && !step.length && names.length && !changes(j, end, names)) { tip(toks[at], "This loop has no step, so " + chip(names[0]) + " never changes. Write a step such as " + chip(names[0] + "++") + " after the second semicolon."); }
    }
    if (ended && !isFor && names.length && !changes(at, end, names)) { tip(toks[at], "Nothing in this loop changes " + names.filter(function (n, i) { return names.indexOf(n) === i; }).map(chip).join(" or ") + ", so the condition stays true. Add a line to the block that changes the value."); }
    return list;
  }

  // Tips for arrays: a semicolon after foreach (...), $a = sort($a), echo in_array(...), in_array on records, $games = "Golf"
  function arrayTips(toks, k) {
    var at = toks.indexOf(k), prev = toks[at - 1] || {}, next = toks[at + 1] || {}, end, deep = 0, first;
    function tip(html, l) { return [{ line: l || k.line, html: html }]; }
    if (k.v === "=") {
      first = firstList(toks, prev.v);
      return prev.t === "var" && first !== -1 && first < at && /^(str|num)$/.test(next.t) && (toks[at + 2] || {}).v === ";" ? tip("This replaces the whole list in " + chip(prev.v) + ". To add an item, write " + chip(prev.v + "[] = " + short(next.v) + ";")) : [];
    }
    if (next.v !== "(") { return []; }
    for (end = at + 1; end < toks.length; end++) { if (toks[end].v === "(") { deep++; } else if (toks[end].v === ")" && !--deep) { break; } }
    if (/^foreach$/i.test(k.v)) { return toks[end + 1] && toks[end + 1].v === ";" ? tip("The semicolon after the round brackets ends the loop too early, so the block runs only once. Delete the semicolon.", toks[end + 1].line) : []; }
    if (/sort$/i.test(k.v)) { return /^(=|echo|<\?=)$/i.test(prev.v) ? tip(chip(k.v + "()") + " changes the array itself and gives back only true. Write " + chip(k.v + "(" + ((toks[at + 2] || {}).v || "") + ");") + " on its own line.") : []; }
    first = firstList(toks, (toks[end - 1] || {}).v);
    if (first !== -1 && toks[first].v === "[") { return tip(chip("in_array()") + " does not look inside records. Collect the names in a new array first, and search that."); }
    return /^(echo|<\?=)$/i.test(prev.v) ? tip(chip("in_array()") + " gives true or false. The page shows true as 1 and false as nothing. Use it with " + chip("if") + ".") : [];
  }

  // ended: true when the run was stopped at its limit. files: every file of the page (optional), for functions in other files
  // visit: what was sent to the page (the pretend browser)
  function tips(code, html, ended, files, visit, db) {
    var list = [], toks = scan(code), hasPhp = toks.some(function (k) { return k.t === "tag"; }), m;
    if ((m = /<\?(?!php\b|=|xml)/i.exec(code))) { list.push({ line: lineAt(code, m.index), html: "Start PHP code with " + chip("<?php") + ". " + chip("<?") + " on its own is not enough." }); }
    else if (!hasPhp && (m = /^[ \t]*(echo\b|print\b|\$\w+\s*=)/m.exec(code))) { list.push({ line: lineAt(code, m.index + m[0].length), html: "This is sent as plain text, because PHP never started. Put " + chip("<?php") + " before your code." }); }
    var known = {};
    toks.forEach(function (k) { if (k.t === "var") { known[k.v] = true; } });
    toks.forEach(function (k, i) {
      if (k.t === "html" && (m = (k.v.match(/\$[A-Za-z_]\w*/g) || []).filter(function (v) { return known[v]; })[0])) {   // $game typed in the HTML
        list.push({ line: lineAt(code, k.s + k.v.indexOf(m)), html: "This " + chip(m) + " is in the HTML, so PHP does not see it. Write " + chip("<?= " + m + " ?>") + "." });
      }
      if (k.t === "str" && k.v[0] === "'" && (m = /\$[A-Za-z_]\w*/.exec(k.v)) && toks.some(function (x) { return x.t === "var" && x.v === m[0]; })) {
        list.push({ line: k.line, html: "In single quotes, " + chip(m[0]) + " is printed as it is. Use double quotes to print its value." });
      }
      var sign = toks[i + 1], after = toks[i + 2];
      if (k.v === "=" && k.t === "op" && sign && after && sign.s === k.e && (sign.v === "+" || sign.v === "-" && after.s > sign.e)) {   // $total =+ 5
        list.push({ line: k.line, html: chip("=" + sign.v) + " puts in a new value, and the old one is lost. To " + (sign.v === "+" ? "add to" : "take away from") + " the value, write " + chip(sign.v + "=") + "." });
      }
      if (/^(&&|\|\|)$/.test(k.v) && sign && after && (sign.t === "str" || sign.t === "num") && /^(\)|;|&&|\|\|)$/.test(after.v)) {   // $g === "Maze" || "Race"
        list.push({ line: sign.line, html: chip(short(sign.v)) + " on its own is not a question. Write a full comparison on each side of " + chip(k.v) + ", such as " + chip("$a === " + short(sign.v)) + "." });
      }
      if (k.v === "=" && sign && after && after.v === ";" && /^(["'])(true|false)\1$/i.test(sign.v)) {   // $open = "false"
        list.push({ line: sign.line, html: chip(sign.v) + " is text, because it has quote marks. PHP counts this text as true. For a Boolean, write " + chip(sign.v.slice(1, -1).toLowerCase()) + "." });
      }
      if (k.t === "word" && /^(for|while)$/i.test(k.v)) { list = list.concat(loopTips(toks.filter(function (x) { return x.t !== "com"; }), toks.slice(0, i).filter(function (x) { return x.t !== "com"; }).length, ended)); }
      if (k.t !== "html" && k.t !== "com" && /^(foreach|r?sort|ksort|in_array|=)$/i.test(k.v)) { list = list.concat(arrayTips(toks.filter(function (x) { return x.t !== "com"; }), k)); }
      if (k.t === "str" && k.v[0] === "\"" && k.v.indexOf("=") === -1 && (m = /\$\w+ ?\* ?(\$\w+|\d+)/.exec(k.v))) {   // "$i * 7"
        list.push({ line: k.line, html: "In quotes, PHP does not work out " + chip(m[0]) + ". It only shows the sum. Do you need the answer? Store it in a variable first." });
      }
      if (k.t === "word" && /^(if|elseif|while)$/i.test(k.v)) {   // if ($a = 5)
        for (var j = i + 1, open = 0; j < toks.length; j++) {
          if (toks[j].v === "(") { open++; } else if (toks[j].v === ")") { if (!--open) { break; } }
          else if (toks[j].v === "=" && open === 1 && !/^[<>=]$/.test((toks[j + 1] || {}).v) && toks[j - 1].v !== "=") { list.push({ line: toks[j].line, html: "One " + chip("=") + " stores a value. To compare two values, use " + chip("===") + "." }); break; }
        }
        for (j = i + 1, open = 0; j < toks.length; j++) {   // if (...); { }
          if (toks[j].v === "(") { open++; } else if (toks[j].v === ")" && !--open) { break; }
        }
        if (toks[j + 1] && toks[j + 1].v === ";" && !/^while$/i.test(k.v)) {
          list.push({ line: toks[j + 1].line, html: "The semicolon after the condition ends the " + chip(k.v) + " too early, so the block always runs. Delete the semicolon." });
        }
      }
    });
    toks.forEach(function (k, i) {   // header("Location: ...") with no exit after it
      if (!/^header$/i.test(k.v) || k.t !== "id" || !toks[i + 2]) { return; }
      var to = toks[i + 2];
      if (to.t === "var") { to = toks.filter(function (x, n) { return n > 1 && n < i && x.t === "str" && toks[n - 1].v === "=" && toks[n - 2].v === toks[i + 2].v; }).pop() || to; }   // header($to)
      if (!/^["']\s*Location\b/i.test(to.v)) { return; }
      if (!/^["']\s*Location:/i.test(to.v)) { list.push({ line: k.line, html: "The word " + chip("Location") + " needs a colon straight after it: " + chip("\"Location: index.php\"") + "." }); return; }
      for (var j = i + 2; j < toks.length && toks[j].v !== ";"; j++) { /* to the end of the line */ }
      do { j++; } while (toks[j] && toks[j].t === "com");
      if (!toks[j] || !/^(exit|die)$/i.test(toks[j].v)) { list.push({ line: k.line, html: "Write " + chip("exit;") + " after " + chip("header(...)") + ". Without it, PHP goes on with the rest of the page." }); }
    });
    list = list.concat(functionTips(code, files), files ? formTips(code, files, html, visit) : []);
    if (db) { list = sqlTips(codeOf(code)).concat(list); }
    var calls = codeOf(code), named = function (n) { return calls.filter(function (k, i) { return k.v === n && k.t === "id" && (calls[i + 1] || {}).v === "("; })[0]; };
    var box = calls.filter(function (k) { return /^\$_?session$/i.test(k.v); })[0];
    if (box && box.v !== "$_SESSION") { list.unshift({ line: box.line, html: "Write " + chip("$_SESSION") + ": an underscore, and then capital letters." }); }
    else if (box && !named("session_start") && !/^(tools|db)\.php$/.test((visit || {}).file || "")) { list.unshift({ line: box.line, html: "This page uses " + chip("$_SESSION") + ", but it never starts the session, so nothing is kept. Write " + chip("session_start();") + " under " + chip("<?php") + "." }); }
    if ((m = named("password_verify")) && /^\$(h|hash)$/i.test((calls[calls.indexOf(m) + 2] || {}).v)) { list.push({ line: m.line, html: "The typed password comes first, and then the hash: " + chip("password_verify($pw, $hash)") + "." }); }
    if (named("token_ok") && !named("token") && /<form/i.test(code)) { list.push({ line: named("token_ok").line, html: "This page checks the token, but its form does not send one. Add a hidden field with " + chip("name=\"token\"") + " and " + chip("value=\"<?= token() ?>\"") + "." }); }
    if ((m = calls.filter(function (k, i) { return /^===?$/.test(k.v) && [calls[i - 1], calls[i + 1]].some(function (x) { return x && /^\$(pw|pass|password)$/i.test(x.v); }) && [calls[i - 1], calls[i + 1]].some(function (x) { return x && /^(\$hash|\$h|\])$/i.test(x.v); }); })[0])) { list.push({ line: m.line, html: "A password and its hash are never the same text. Use " + chip("password_verify($pw, $hash)") + "." }); }
    if ((m = db && emptyFile(codeOf(code), db))) { list.unshift(m); }
    var code2 = toks.filter(function (k) { return k.t !== "com" && k.t !== "html"; }), empty = {};   // a result that fetchAll() has already emptied
    code2.forEach(function (k, i) {
      if (k.t !== "var") { return; }
      var next = (code2[i + 1] || {}).v, all = next === "->" && (code2[i + 2] || {}).v === "fetchAll";
      if (next === "=") { empty[k.v] = false; return; }
      if (empty[k.v] && (all || i > 1 && isWord(code2[i - 2], /^foreach$/i))) {
        list.push({ line: k.line, html: chip("fetchAll()") + " has already taken all the rows out of " + chip(k.v) + ". Use the array that you made with it." });
        empty[k.v] = false;
      } else if (all) { empty[k.v] = true; }
    });
    if (!list.length && html !== undefined && hasPhp && !html.trim()) { list.push({ line: 0, html: "Your code ran, but it sent nothing. Use " + chip("echo") + " to send something to the page." }); }
    return list;
  }
  function lineAt(code, i) { return code.slice(0, i).split("\n").length; }

  G.PhpRun = { scan: scan, colour: colour, readLog: readLog, explain: explain, help: help, tips: tips };
  if (typeof document === "undefined") { return; }

  /* ---------- 4. The preview ---------- */

  // The learner's page cannot run scripts, send forms, open windows or load anything from the internet
  // onSend (the pretend browser): called with { form: true, method, action, fields } or { form: false, href } when a visitor sends a form
  // or clicks a link, and with { typing: true, bottom } when a box gets the cursor (bottom: its lower edge in the frame), or { typing: false } when it leaves the box. The frame then allows scripts, but only the one below: the page's policy names its secret key (nonce), so scripts
  // and onclick in the learner's page stay off. The frame is still a stranger to this site (no allow-same-origin).
  function bridge(key) {
    function tell(d) { d.key = key; parent.postMessage(d, "*"); }
    addEventListener("submit", function (e) {
      e.preventDefault();
      var f = e.target, b = e.submitter, out = [];
      new FormData(f, b).forEach(function (v, k) { out.push([k, typeof v === "string" ? v : v.name]); });
      tell({ form: true, method: b && b.getAttribute("formmethod") || f.getAttribute("method") || "get", action: b && b.getAttribute("formaction") || f.getAttribute("action") || "", fields: out });
    });
    addEventListener("focusin", function (e) {   // a box to type in: the page scrolls it clear of the phone's keyboard
      var f = e.target;
      if (!/^(INPUT|TEXTAREA|SELECT)$/.test(f.tagName)) { return; }
      function where() { if (document.activeElement === f) { tell({ typing: true, bottom: f.getBoundingClientRect().bottom }); } }
      where();
      setTimeout(where, 200);   // the browser may have scrolled the page inside the preview
    });
    addEventListener("focusout", function () { tell({ typing: false }); });
    addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a, area");
      if (!a) { return; }
      e.preventDefault();
      if (a.getAttribute("href")) { tell({ form: false, href: a.getAttribute("href") }); }
    });
  }
  // Fields as a browser sends them: "game=Lava+Maze&qty=2". Line ends in a textarea are sent as \r\n
  function encode(fields) {
    return new URLSearchParams(fields.map(function (f) { return [f[0], String(f[1]).replace(/\r\n|\r|\n/g, "\r\n")]; })).toString();
  }
  function noRefresh(html) {   // <meta http-equiv="refresh"> would take the preview to another page
    if (!/http-equiv/i.test(html)) { return html; }
    var doc = new DOMParser().parseFromString(html, "text/html"), found = false;
    doc.querySelectorAll("meta[http-equiv]").forEach(function (m) { if (/^\s*refresh\s*$/i.test(m.getAttribute("http-equiv"))) { m.remove(); found = true; } });
    return found ? "<!DOCTYPE html>" + doc.documentElement.outerHTML : html;
  }
  G.PhpRun.show = function (frame, html, onSend) {
    var key = onSend ? Array.prototype.map.call(crypto.getRandomValues(new Uint8Array(16)), function (b) { return (b + 256).toString(16).slice(1); }).join("") : "";
    var head = "<meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">" +
      "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; style-src 'unsafe-inline'; img-src data:" + (key ? "; form-action 'none'; base-uri 'none'; script-src 'nonce-" + key + "'" : "") + "\">" +
      "<style>html{background:#fff;color:#111;font-family:system-ui,sans-serif;overflow-wrap:anywhere}body{margin:12px}" +
      (key ? "input,textarea,select,button{font:inherit;font-size:16px;max-width:100%;box-sizing:border-box}" : "") + "</style>" +
      (key ? "<script nonce=\"" + key + "\">(" + bridge + ")(\"" + key + "\")</" + "script>" : "");
    if (frame.phpHears) { window.removeEventListener("message", frame.phpHears); frame.phpHears = null; }
    if (key) {
      html = noRefresh(html);
      frame.phpHears = function (e) { if (e.source === frame.contentWindow && e.data && e.data.key === key) { onSend(e.data); } };
      window.addEventListener("message", frame.phpHears);
    }
    frame.setAttribute("sandbox", key ? "allow-scripts allow-forms" : "");
    var doctype = /^\s*<!doctype[^>]*>/i.exec(html);
    frame.srcdoc = (doctype ? doctype[0] : "<!DOCTYPE html>") + head + (doctype ? html.slice(doctype[0].length) : html);
  };

  /* The pretend browser's addresses. A visit is { file, query, method, body }: what PHP needs to run a page */
  var HOST = "pixelgames.example";
  // An address as typed, or the action or href of the page that is open (from: its visit). Gives { file, query }, { outside: true } for another website, or null for a place on the same page (#top)
  function address(text, from) {
    text = String(text).trim().replace(new RegExp("^((https?:)?//)?" + HOST.replace(".", "\\.") + "(?=/|\\?|$)", "i"), "").replace(/^(?=\?.)/, from ? from.file : "index.php");
    if (/^([a-z][a-z\d+.-]*:|\/\/)/i.test(text)) { return { outside: true }; }
    if (/^#/.test(text)) { return null; }
    var m = /^([^?#]*)(?:\?([^#]*))?/.exec(text), file = m[1].replace(/^(\.?\/)+/, "");
    try { file = decodeURIComponent(file); } catch (e) { /* as typed */ }
    return { file: file || "index.php", query: m[2] || "", method: "GET", body: "" };
  }
  // Where a form sends its fields. With no action, the page sends to itself
  function sending(from, method, action, fields) {
    var to = action.trim() ? address(action, from) : { file: from.file, query: from.query, method: "GET", body: "" }, data = encode(fields);
    if (!to || to.outside) { return to; }
    if (/^\s*post\s*$/i.test(method)) { to.method = "POST"; to.body = data; } else { to.query = data; }
    return to;
  }
  // The Database tab: a button for each table, then its rows. db: from run. The table that is open stays open after the next run
  G.PhpRun.showDb = function (box, db) {
    function add(to, tag, cls, text) { var x = document.createElement(tag); if (cls) { x.className = cls; } if (text != null) { x.textContent = text; } to.appendChild(x); return x; }
    var all = [], many = (db || []).length > 1;
    (db || []).forEach(function (f) { f.tables.forEach(function (t) { all.push({ key: f.file + "/" + t.name, label: (many ? f.file + ": " : "") + t.name, t: t }); }); });
    box.textContent = "";
    (db || []).filter(function (f) { return f.error || !f.tables.length; }).forEach(function (f) { add(box, "p", "hc-sqlnote", f.file + (f.error ? " cannot be read. It is not a database, or it is damaged." : " is an empty database. It has no tables.")); });
    if (!all.length) { if (!box.firstChild) { add(box, "p", "hc-sqlnote", "There is no database to show."); } return; }
    var bar = add(box, "div", "hc-dbbar"), foot = null, wrap = null;
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Tables");
    all.forEach(function (a) {
      a.b = add(bar, "button", "hc-dbbtn", a.label);
      a.b.type = "button";
      a.b.addEventListener("click", function () { box.phpTable = a.key; draw(a); });
    });
    function draw(a) {
      var t = a.t, n = Number(t.count);
      all.forEach(function (x) { x.b.setAttribute("aria-pressed", String(x === a)); });
      if (wrap) { wrap.remove(); foot.remove(); }
      foot = add(box, "p", "hc-sqlnote", (n === 1 ? "1 row" : n.toLocaleString("en-GB") + " rows") + (n > t.rows.length ? ". This shows the first " + t.rows.length + "." : ""));
      wrap = add(box, "div", "hc-sqltable-wrap hc-dbrows");
      wrap.tabIndex = 0;
      wrap.setAttribute("role", "region");
      wrap.setAttribute("aria-label", "Rows of " + t.name);
      var table = add(wrap, "table", "hc-sqltable"), tr = add(add(table, "thead"), "tr"), body = add(table, "tbody");
      t.columns.forEach(function (c) { add(tr, "th", "", c).scope = "col"; });
      t.rows.forEach(function (r) {
        tr = add(body, "tr");
        r.forEach(function (v) { add(tr, "td", v === null ? "is-null" : typeof v === "number" ? "is-num" : "", v === null ? "NULL" : v); });
      });
    }
    draw(all.filter(function (a) { return a.key === box.phpTable; })[0] || all[0]);
  };
  G.PhpRun.web = { host: HOST, address: address, sending: sending };

  /* ---------- 5. The engine ---------- */

  var SRC = document.currentScript && document.currentScript.src || "js/php-run.js";
  var query = (/\?.*$/.exec(SRC) || [""])[0], base = SRC.replace(/[^/]*$/, "");
  var LIMIT = 5000;
  var dbFiles = null, dbData = null;   // PHP and SQL: { "shop.db": address of the file }, and its bytes once they are here
  var worker = null, module = null, state = { state: "none", loaded: 0, total: 0, message: "" }, watchers = [], waiting = null, timer = null, nextId = 1;
  var FAILS = {
    network: "PHP could not be downloaded. Check your internet connection, then press Run again.",
    old: "This browser is too old to run PHP. Update it, or try another browser.",
    memory: "This device does not have enough free memory to run PHP. Close other tabs or apps, then reload the page."
  };

  function set(name, more) {
    state = { state: name, loaded: 0, total: 0, message: "", ms: 0 };
    Object.keys(more || {}).forEach(function (k) { state[k] = more[k]; });
    watchers.slice().forEach(function (fn) { fn(state); });
  }
  function end() {
    if (worker) { worker.terminate(); worker = null; }
    clearTimeout(timer);
  }
  function finish(result) {
    var w = waiting;
    waiting = null;
    clearTimeout(timer);
    if (w) { w.cb(result); }
  }
  // Ends the running code. A fresh worker starts at once, so the next Run is quick
  function kill(why, html) {
    end();
    finish({ html: tidy(html || ""), errors: [], ended: why, ms: 0 });
    set("none");
    load();
  }
  function broken(message) { end(); set("failed", { message: message }); finish({ html: "", errors: [], ended: "engine", message: message, ms: 0 }); }

  function getData() {   // the database files, one time for each page
    if (!dbFiles || dbData) { return Promise.resolve(); }
    var names = Object.keys(dbFiles);
    return Promise.all(names.map(function (n) {
      return fetch(new URL(dbFiles[n], SRC)).then(function (r) { if (!r.ok) { throw new Error("status " + r.status); } return r.arrayBuffer(); });
    })).then(function (all) {
      dbData = {};
      all.forEach(function (b, k) { dbData[names[k]] = new Uint8Array(b); });
    });
  }
  function load() {
    if (worker) { return; }
    set("loading");
    try { worker = new Worker(base + "php-worker.js" + query); } catch (e) { broken(FAILS.old); return; }
    var mine = worker;
    worker.onerror = function (e) { e.preventDefault(); if (mine === worker) { broken(state.state === "loading" ? FAILS.network : "PHP stopped working. Press Run to start it again."); } };
    worker.onmessage = function (e) {
      var d = e.data || {};
      if (mine !== worker) { return; }
      if (d.type === "progress") { set("loading", { loaded: d.loaded, total: d.total }); }
      else if (d.type === "starting") { set("starting"); }
      else if (d.type === "module") { module = d.module; }
      else if (d.type === "ready") {
        if (!dbFiles || dbData) { set("ready", { ms: d.ms }); send(); return; }
        getData().then(function () { if (mine === worker) { set("ready", { ms: d.ms }); send(); } }, function () { if (mine === worker) { broken(FAILS.network); } });
      }
      else if (d.type === "failed") { broken(FAILS[d.message] || "PHP could not start on this device (" + d.message + ")."); }
      else if (!waiting || d.id !== waiting.id) { return; }
      else if (d.type === "flood") { kill("flood", d.html); }
      else if (d.type === "done") {
        if (d.broken) { kill(/Out of memory/.test(d.log) ? "memory" : "crash", d.html); return; }
        finish({ html: tidy(d.html), errors: readLog(d.log), ended: "", ms: d.ms, db: d.db || null, headers: d.headers || [], status: d.status });
      }
    };
    worker.postMessage({ op: "load", module: module, db: !!dbFiles });
  }
  function send() {   // the time limit starts when PHP is ready, not while it downloads
    if (!waiting || waiting.sent) { return; }
    waiting.sent = true;
    if (dbData) { waiting.msg.data = dbData; }
    worker.postMessage(waiting.msg);
    timer = setTimeout(function () { kill("time"); }, LIMIT);
  }

  function fromObject(o) { return encode(Object.keys(o || {}).map(function (k) { return [k, o[k]]; })); }
  G.PhpRun.load = load;
  // PHP and SQL: call this before load(). Every run then starts with a fresh copy of these files: { "shop.db": "../files/sql-course/shop-small.db" }
  // (addresses as seen from this script's folder)
  G.PhpRun.database = function (list) { dbFiles = list; dbData = null; };
  G.PhpRun.state = function () { return state; };
  G.PhpRun.watch = function (fn) { watchers.push(fn); fn(state); return function () { watchers = watchers.filter(function (x) { return x !== fn; }); }; };
  G.PhpRun.busy = function () { return !!waiting; };
  // job: { files: { "index.php": code }, main, query, body, method, keep }. query and body are the raw text of a form ("game=Maze&qty=2");
  // get and post: the same as objects ({ game: "Maze" })
  // The pretend browser: it follows header("Location: ...") and keeps cookies. The result is the last page, with "at": where the browser is now, and
  // "went": [{ from, to, status }] for each redirect. A run without "keep" starts with no cookies, as a new visitor
  // cb({ html, errors, ended: "" | "time" | "stopped" | "flood" | "memory" | "crash" | "engine", message, ms, db })
  // db: what is in the database files after the run (READ in js/php-worker.js), or null
  G.PhpRun.run = function (job, cb) {
    if (!job.keep) { jar = {}; }
    var went = [], errors = [];
    function open(j) {
      return one(j, function (r) {
        var at = { file: j.main || "index.php", query: j.query || fromObject(j.get), body: j.body || fromObject(j.post), method: j.method || "GET" }, to = null;
        (r.headers || []).forEach(function (h) {
          var m = /^(Location|Set-Cookie):\s*([\s\S]*)$/i.exec(h);
          if (m && m[1].toLowerCase() === "location") { to = m[2].trim(); } else if (m) { keepCookie(m[2]); }
        });
        r.at = at;
        r.went = went;
        r.cookies = jar;
        r.errors = errors.concat(r.errors);   // a mistake on a page that then sends the browser away must not get lost
        if (to === null || r.ended || !/^30[1237]$/.test(String(r.status))) { cb(r); return; }
        var next = address(to, at);
        if (!next) { next = { file: at.file, query: at.query, method: "GET", body: "" }; }
        if (next.outside) { r.html = "<p>This page sends the browser to another website. The pretend browser opens only the pages of this example.</p>"; cb(r); return; }
        went.push({ from: at.file, to: next.file + (next.query ? "?" + next.query : ""), status: Number(r.status) });
        errors = r.errors;
        if (went.length > 10) { r.html = "<h1>Too many redirects</h1><p>The pages send the browser round and round.</p>"; r.round = true; cb(r); return; }
        if (!has(j.files, next.file)) { r.html = "<h1>Not Found</h1><p>The server has no file with the name " + esc(next.file) + ".</p>"; r.missing = next.file; r.at = next; cb(r); return; }
        open({ files: j.files, main: next.file, query: next.query, method: "GET", keep: true });
      });
    }
    return open(job);
  };
  var jar = {};
  function keepCookie(text) {   // "name=value; expires=...; Max-Age=60; path=/"
    var parts = text.split(";"), eq = parts[0].indexOf("="), name = parts[0].slice(0, eq).trim(), value = parts[0].slice(eq + 1).trim(), age = /;\s*max-age=(-?\d+)/i.exec(text), end = /;\s*expires=([^;]+)/i.exec(text);
    if (!name) { return; }
    if (age ? Number(age[1]) <= 0 : end && Date.parse(end[1]) <= Date.now()) { delete jar[name]; return; }
    try { jar[name] = decodeURIComponent(value.replace(/\+/g, " ")); } catch (e) { jar[name] = value; }
  }
  function one(job, cb) {
    if (waiting) { return false; }
    var id = nextId++;
    waiting = { id: id, cb: cb, sent: false, msg: { op: "run", id: id, files: job.files, main: job.main || "index.php", query: job.query || fromObject(job.get), body: job.body || fromObject(job.post), method: job.method || "GET", keep: !!job.keep, cookies: jar } };
    if (state.state === "ready" && worker) { send(); } else { load(); }
    return true;
  }
  G.PhpRun.stop = function () {
    if (!waiting) { return; }
    if (waiting.sent) { kill("stopped"); } else { finish({ html: "", errors: [], ended: "stopped", ms: 0 }); }   // still downloading: let that go on
  };
  // Plain sentences for a run that was ended
  G.PhpRun.ENDED = {
    time: "Your code ran for 5 seconds and was stopped. Look for a loop that never ends.",
    stopped: "You stopped the code.",
    flood: "Your code sent far too much and was stopped. Look for a loop that never ends.",
    memory: "Your code used all the memory and was stopped. Look for a loop that never ends, or a function that keeps calling itself.",
    crash: "PHP stopped working on this code. Change it, then press Run again."
  };

  /* ---------- 6. Marking ---------- */

  // Text to compare: capitals, spaces and most punctuation do not matter. A dot inside a number stays (4.99 is not 499)
  function loose(text) {
    return String(text).toLowerCase().replace(/[\u2018\u2019\u201c\u201d]/g, "'").replace(/\.(?!\d)|[,!?;:'"]/g, " ").replace(/\s+/g, " ").trim();
  }
  function pageOf(html) { return new DOMParser().parseFromString(html, "text/html"); }
  function wordsOf(html) {   // the text a visitor sees: two blocks side by side stay two words
    var doc = pageOf(html);
    doc.querySelectorAll("style, script, title").forEach(function (x) { x.remove(); });
    doc.querySelectorAll("p, div, li, h1, h2, h3, h4, h5, h6, td, th, br, tr, footer, header").forEach(function (x) { x.after(" "); });
    return loose(doc.body ? doc.body.textContent : "");
  }
  function pick(html, c) {   // the elements a check asks for: selector, and text that the element must hold
    return Array.prototype.filter.call(pageOf(html).querySelectorAll(c.selector), function (x) {
      return c.text != null ? loose(x.textContent).indexOf(loose(c.text)) !== -1 : !!x.textContent.trim();
    }).length;
  }
  function same(a, b) {
    if (typeof a === "number" && typeof b === "number") { return Math.abs(a - b) < 1e-6; }
    if (a && b && typeof a === "object" && typeof b === "object") {
      var ka = Object.keys(a), kb = Object.keys(b);
      return ka.length === kb.length && ka.every(function (k) { return same(a[k], b[k]); });
    }
    return a === b;
  }
  function literal(v) { return "json_decode('" + JSON.stringify(v).replace(/\\/g, "\\\\").replace(/'/g, "\\'") + "', true)"; }
  // The code with other start values: { "$age": 12 } changes the first "$age = ...;"
  function swap(code, set) {
    var edits = [];
    Object.keys(set).forEach(function (name) {
      var toks = scan(code).filter(function (k) { return k.t !== "com"; });
      for (var i = 0; i < toks.length - 2; i++) {
        if (toks[i].t !== "var" || toks[i].v !== name || toks[i + 1].v !== "=") { continue; }
        for (var j = i + 2; j < toks.length && toks[j].v !== ";" && toks[j].v !== "?>"; j++) { /* to the end of the statement */ }
        edits.push([toks[i + 2].s, toks[j - 1].e, literal(set[name])]);
        return;
      }
    });
    edits.sort(function (a, b) { return b[0] - a[0]; }).forEach(function (e) { code = code.slice(0, e[0]) + e[2] + code.slice(e[1]); });
    return code;
  }

  /* checks: [{ type, label, fail, ... }]. job: { files, main } as for run. r: what run gave back. runChecks: HtmlCourse.runChecks,
     which reads a finished page. Calls back with [{ ok, message }] in the same order.
       runs: no error, and the run was not ended
       shows: { text or texts (in this order) or lacks }: the words on the finished page
       has, count, attr, style, computed: as in js/html-course.js, on the HTML that was sent
       from_php: { selector, text (optional), min }: the element, or its text, was sent by PHP and not typed as HTML
       in_html: { selector, text (optional), after: true (optional: after the last closing tag) }: typed as HTML, outside PHP
       uses: { word or any: [words], min }: a word, function, variable or sign in the PHP code (comments and text do not count)
       comment: { kind: "line" or "block" (optional), min, text or pattern (optional) }
       code_has, code_lacks: { pattern, flags (default "i"), min, comments: true to look in comments too }
       var: { name: "$total", is }: the value at the end of the page
       call: { fn, args: [...], expect }: what the learner's function gives back (with "file", only that file runs, so a mistake in index.php does not matter)
       with: { set: { "$age": 12 }, get, post, checks: [...] }: run again with other values, then every inner check must pass
         or with: { open: "game.php?id=3", checks: [...] }: opens this address, so it can test another page of the site
       submit: { fill: { game: "Maze" }, open: "index.php?x=1" (optional), checks: [...] }: opens the page, fills in the learner's own form by
         the names of its boxes, sends it with its own method and action, then every inner check must pass on the answer page
         first: [{ who: "Ana" }] (optional): sends the form with these values before that. Files that the page saves stay between the sends
       path: { do: [{ open: "login.php", fill: { name: "Ana" } }, { open: "staff.php" }, { fill: {...} }, { post: "delete.php", send: { id: 3 } }], checks: [...] }: one visitor
         who goes from page to page. Saved data and cookies stay. fill: fills in and sends a form of the page that is open. post: sends values straight to a page, as an
         attacker can. The inner checks look at the last page
       goes: { to: "index.php" }: the page sent the browser there with header("Location: ..."). "to" can have a query ("game.php?id=3"), or be only the file. Best inside "submit"
         never: true (no "to"): the page did not send the browser anywhere
       table: { table: "games", count (optional), row: { title: "Lava Maze", price: 9.99 } (optional), lacks: true (optional: no row like that),
         match: { hash: "^\\$2y" } (optional: patterns for the same row), db (optional: the file name) }: the database after the run. In "submit" and "with" it is the database after that visit
     Every check that looks at one file takes "file" (default: the main file) */
  G.PhpRun.mark = function (checks, job, r, runChecks, callback) {
    var main = job.main || "index.php", out = [], n = 0;
    function files(extra) { var f = {}; Object.keys(job.files).forEach(function (k) { f[k] = job.files[k]; }); Object.keys(extra).forEach(function (k) { f[k] = extra[k]; }); return f; }
    function again(j, cb) { if (!G.PhpRun.run(j, cb)) { cb({ html: "", errors: [], ended: "busy" }); } }
    function ask(code, cb, file) {   // runs the page (or only this file) without showing it, then sends one value back as JSON
      again({ files: files({ "cl_check.php": "<?php ob_start(); include '" + (file || main) + "'; while (ob_get_level()) { ob_end_clean(); } echo 'CL:' . json_encode(" + code + ");" }), main: "cl_check.php" }, function (d) {
        var m = /^CL:([\s\S]*)$/.exec(d.html), v;
        try { v = m ? JSON.parse(m[1]) : undefined; } catch (e) { v = undefined; }
        cb(v);
      });
    }
    // Fills in the first form on this page that has all these boxes. Gives the visit that Send makes, or null
    function filled(d, fill) {
      var names = Object.keys(fill), fields = [], form = Array.prototype.filter.call(pageOf(d.html).querySelectorAll("form"), function (f) {
        return names.every(function (n) { return f.elements.namedItem(n); });
      })[0];
      if (!form || !d.at) { return null; }
      Array.prototype.forEach.call(form.elements, function (x) {
        if (!x.name || x.disabled || /^(submit|button|reset|image|file)$/.test(x.type) || /^(checkbox|radio)$/.test(x.type) && !x.checked) { return; }
        fields.push([x.name, names.indexOf(x.name) === -1 ? x.value : fill[x.name]]);
      });
      return sending(d.at, form.getAttribute("method") || "get", form.getAttribute("action") || "", fields);
    }
    function one(c, done) {
      if (r.ended && /^(var|call|with|submit|path)$/.test(c.type)) { done(false); return; }   // the page never ends: do not wait for it again
      var code = String(job.files[c.file || main] || ""), toks = scan(code), typed, k;
      switch (c.type) {
      case "table":
        var found = null;
        (r.db || []).forEach(function (f) { if (!c.db || f.file === c.db) { f.tables.forEach(function (t) { if (t.name.toLowerCase() === c.table.toLowerCase()) { found = found || t; } }); } });
        k = found && (c.row || c.match) ? found.rows.some(function (row) {
          return Object.keys(c.match || {}).every(function (col) { return new RegExp(c.match[col]).test(String(row[found.columns.indexOf(col)])); }) && Object.keys(c.row || {}).every(function (col) {
            var v = row[found.columns.indexOf(col)], want = c.row[col];
            return found.columns.indexOf(col) !== -1 && (want === null || v === null ? v === want : typeof want === "number" ? v !== "" && Math.abs(Number(v) - want) < 1e-6 : loose(v) === loose(want));
          });
        }) : true;
        done(!!found && (c.count == null || Number(found.count) === c.count) && (c.lacks ? !k : k));
        return;
      case "goes":
        var trips = r.went || [];
        done(c.never ? !trips.length : trips.some(function (t) { return t.to === c.to || c.to.indexOf("?") === -1 && t.to.split("?")[0] === c.to; }));
        return;
      case "runs": done(!r.errors.length && !r.ended); return;
      case "shows":
        var page = wordsOf(r.html), at = 0;
        if (c.lacks != null) { done(page.indexOf(loose(c.lacks)) === -1); return; }
        done((c.texts || [c.text]).every(function (t) { k = page.indexOf(loose(t), at); at = k + loose(t).length; return k !== -1; }));
        return;
      case "from_php":
        typed = toks.filter(function (x) { return x.t === "html"; }).map(function (x) { return x.v; }).join("");
        done(pick(r.html, c) - pick(typed, c) >= (c.min || 1));
        return;
      case "in_html":
        if (c.after) { for (k = toks.length - 1; k >= 0 && toks[k].v !== "?>"; k--) { /* the last closing tag */ } toks = k < 0 ? [] : toks.slice(k); }
        done(pick(toks.filter(function (x) { return x.t === "html"; }).map(function (x) { return x.v; }).join(""), c) >= (c.min || 1));
        return;
      case "uses":
        var words = (c.any || [c.word]).map(function (w) { return w.toLowerCase(); });
        done(toks.filter(function (x) { return x.t !== "html" && x.t !== "com" && x.t !== "str" && words.indexOf(x.v.toLowerCase()) !== -1; }).length >= (c.min || 1));
        return;
      case "comment":
        done(toks.filter(function (x) {
          return x.t === "com" && x.closed !== false && (!c.kind || (c.kind === "block") === /^\/\*/.test(x.v)) &&
            /[a-z0-9]/i.test(x.v) && (c.text == null || loose(x.v).indexOf(loose(c.text)) !== -1) && (!c.pattern || new RegExp(c.pattern, "i").test(x.v));
        }).length >= (c.min || 1));
        return;
      case "code_has": case "code_lacks":
        if (!c.comments) { toks.slice().reverse().forEach(function (x) { if (x.t === "com") { code = code.slice(0, x.s) + " " + code.slice(x.e); } }); code = code.replace(/<!--[\s\S]*?(-->|$)/g, " "); }
        k = (code.match(new RegExp(c.pattern, (c.flags == null ? "i" : c.flags).replace("g", "") + "g")) || []).length;
        done(c.type === "code_has" ? k >= (c.min || 1) : !k);
        return;
      case "var": ask("isset(" + c.name + ") ? [" + c.name + "] : []", function (v) { done(!!v && v.length === 1 && same(v[0], c.is)); }); return;
      case "call": ask("[" + c.fn + "(..." + literal(c.args || []) + ")]", function (v) { done(!!v && same(v[0], c.expect)); }, c.file); return;
      case "with":
        var f = {};
        f[main] = swap(String(job.files[main] || ""), c.set || {});
        var to = c.open ? address(c.open) : null, next = to ? { files: files(f), main: to.file, query: to.query } : { files: files(f), main: main, get: c.get, post: c.post, method: c.post ? "POST" : "GET" };
        if (to && !has(job.files, to.file)) { done(false); return; }
        again(next, function (d) { G.PhpRun.mark(c.checks, next, d, runChecks, function (marks) { done(marks.every(function (m) { return m.ok; })); }); });
        return;
      case "path":
        var todo = [], last = null, begun = false;
        (c["do"] || []).forEach(function (s) { if (s.open || s.post) { todo.push({ open: s.open, post: s.post, send: s.send }); } if (s.fill) { todo.push({ fill: s.fill }); } });
        (function next() {
          if (!todo.length) { G.PhpRun.mark(c.checks, { files: job.files, main: last.at.file, query: last.at.query }, last, runChecks, function (marks) { done(marks.every(function (m) { return m.ok; })); }); return; }
          var s = todo.shift(), to = s.fill ? last && filled(last, s.fill) : address(s.open || s.post);
          if (s.post) { to.method = "POST"; to.body = fromObject(s.send); }
          if (!to || to.outside || !has(job.files, to.file)) { done(false); return; }
          again({ files: job.files, main: to.file, query: to.query, body: to.body, method: to.method, keep: begun }, function (d) {
            begun = true;
            last = d;
            if (!d.at || d.ended) { done(false); return; }
            next();
          });
        }());
        return;
      case "submit":
        var at = address(c.open || main), fills = (c.first || []).concat([c.fill || {}]);
        (function send(n) {   // the first page starts with no saved files, and every page after it keeps them
          again({ files: job.files, main: at.file, query: at.query, keep: n > 0 }, function (d) {
            var to = filled(d, fills[n]);
            if (!to || to.outside || !has(job.files, to.file)) { done(false); return; }
            var answer = { files: job.files, main: to.file, query: to.query, body: to.body, method: to.method, keep: true };
            again(answer, function (d2) {
              if (n + 1 < fills.length) { send(n + 1); return; }
              G.PhpRun.mark(c.checks, answer, d2, runChecks, function (marks) { done(marks.every(function (m) { return m.ok; })); });
            });
          });
        }(0));
        return;
      default: runChecks([c], r.html, function (marks) { done(marks[0].ok); });
      }
    }
    (function step() {
      if (n === checks.length) { callback(out); return; }
      var c = checks[n++];
      one(c, function (ok) { out.push({ ok: !!ok, message: ok ? "" : c.fail }); step(); });
    }());
  };
}(typeof self !== "undefined" ? self : this));
