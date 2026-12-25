/* PHP Basic course (/php-course/): reading PHP, explaining its errors, showing the page it makes, and talking to the PHP worker.
   window.PhpRun. PHP itself runs in js/php-worker.js.

   Parts of this file:
   1. Reading PHP: splits a file into HTML, tags, variables, words, text, numbers and comments, and colours it
   2. The error log: turns PHP's own log into a list of { level, message, file, line }, and tidies the errors in the HTML
   3. Help: one plain sentence for each error (with "did you mean"), and tips for mistakes that give no error
   4. The preview: shows the HTML in an iframe with sandbox="" (no scripts, no forms, a stranger to the site)
   5. The engine: one worker for the page. load / run / stop, a time limit, and a fresh worker after Stop. The compiled PHP is
      kept in this page's memory, so a fresh worker starts without a download */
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
    "implode explode is_numeric is_string is_int htmlspecialchars date time var_dump print_r nl2br file_put_contents file_get_contents file_exists filter_var " +
    "array_key_exists array_map array_filter array_merge array_unique range strrev sprintf printf define").split(" ");
  function ends(k) { return !!k && (/^(var|num|str|id)$/.test(k.t) || /^(true|false|null)$/i.test(k.v) || k.v === ")" || k.v === "]" || k.v === "++" || k.v === "--"); }

  function parseHelp(msg, line, code) {
    var all = scan(code), sig = all.filter(function (k) { return k.t !== "com" && k.t !== "html"; }), m, i;
    var curly = all.filter(function (k) { return k.t === "id" && /[\u2018\u2019\u201c\u201d]/.test(k.v); })[0];
    if (curly) { return { line: curly.line, html: "The quotes on this line are curly (\u201c \u201d). PHP needs straight quotes: " + chip("\"") + " or " + chip("'") + "." }; }
    for (i = 1; i < sig.length; i++) {   // 'It's': the text ends at the apostrophe and a letter follows at once
      if (sig[i].t === "id" && sig[i - 1].t === "str" && sig[i].s === sig[i - 1].e && sig[i - 1].v[0] === "'" && sig[i].line === line) {
        return { line: line, html: "The apostrophe in the text ends the text too early. Put the text in double quotes: " + chip("\"It's\"") + "." };
      }
    }
    var long = all.filter(function (k) { return k.t === "str" && (!k.closed || k.last > k.line); })[0];
    if (long && line >= long.line) { return { line: long.line, html: "The text that starts on this line has no closing quote. Add " + chip(long.v[0]) + " at the end of the text." }; }
    if ((m = /^Unclosed '(.)' does not match '(.)'/.exec(msg)) || (m = /^Unclosed '(.)' on line (\d+) does not match '(.)'/.exec(msg))) {
      return { line: line, html: "The brackets do not match. " + chip(m[1]) + " was opened" + (m[3] ? " on line " + m[2] : "") + ", but " + chip(m[3] || m[2]) + " came before it was closed." };
    }
    if ((m = /^Unclosed '(.)'(?: on line (\d+))?/.exec(msg))) {
      return { line: +m[2] || line, html: "The bracket " + chip(m[1]) + " on this line is never closed. Add " + chip({ "{": "}", "(": ")", "[": "]" }[m[1]]) + " where its part ends." };
    }
    if ((m = /^Unmatched '(.)'/.exec(msg))) { return { line: line, html: "There is a " + chip(m[1]) + " here with no opening bracket before it. Delete it, or add the opening bracket." }; }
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
    var tok = sig[k], prev = sig[k - 1], before = sig[k - 2];
    if (/unexpected (integer|token) "/.test(msg) && prev && prev.v === "$") { return { line: line, html: "A variable name cannot start with a number. Use a letter after the " + chip("$") + "." }; }
    if (tok && prev && /^(=|\+=|-=|\+\+|--|\.=)$/.test(tok.v) && prev.t === "id") { return { line: prev.line, html: "Variable names need a dollar sign. Write " + chip("$" + prev.v) + ", not " + chip(prev.v) + "." }; }
    if (tok && prev && prev.t === "id" && (!before || /^[;{}]$/.test(before.v) || before.t === "tag") && /^(str|var|num|id)$/.test(tok.t)) {
      var w = nearest(prev.v, ["echo", "print", "return", "include", "require", "function", "foreach", "for", "while", "if", "else", "elseif"]);
      if (/^(let|var|const|int|string)$/i.test(prev.v)) { return { line: prev.line, html: "PHP does not use " + chip(prev.v) + " to make a variable. Start with the dollar sign." }; }
      return { line: prev.line, html: "PHP does not know the word " + chip(prev.v) + "." + (w ? " Did you mean " + chip(w) + "?" : " Check the spelling.") };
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

  // err: one item from readLog. code: the text of the file it is in. Returns { line, file, html }
  function explain(err, code) {
    var msg = err.message, m, line = err.line, out = function (html, l) { return { line: l || line, file: err.file, html: html }; };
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
    if ((m = /^Undefined variable (\$\S+)/.exec(text))) {
      delete vars[m[1]];
      var near = nearest(m[1], Object.keys(vars));
      return out("The variable " + chip(m[1]) + " has no value yet." + (near ? " Did you mean " + chip(near) + "?" : " Give it a value before you use it, and check the spelling."));
    }
    if ((m = /Call to undefined function (\S+?)\(\)/.exec(text))) {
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
    if (/A non-numeric value|A well formed/.test(text)) { return out("This line does maths with a value that is not only a number, such as " + chip("\"5 apples\"") + ". Use a plain number."); }
    if ((m = /Undefined array key ("?)([^"]*)\1/.exec(text))) {
      return out("There is no item " + chip(m[1] + m[2] + m[1]) + " in this array." + (m[1] ? " Check the spelling of the key." : " The first item is number 0, so the last one is one less than the count."));
    }
    if (/Array to string conversion/.test(text)) { return out("This line tries to print a whole array. Print one item, or use a " + chip("foreach") + " loop."); }
    if ((m = /(\S+)\(\) expects (?:exactly|at least|at most) (\d+) arguments?, (\d+) given/.exec(text))) {
      return out("The function " + chip(m[1] + "()") + " needs " + m[2] + " value" + (m[2] === "1" ? "" : "s") + " in its brackets. You gave it " + m[3] + ".");
    }
    if ((m = /Too few arguments to function (\S+?)\(\), (\d+) passed.*?(\d+) expected/.exec(text))) {
      return out("Your function " + chip(m[1] + "()") + " needs " + m[3] + " value" + (m[3] === "1" ? "" : "s") + " in its brackets. You gave it " + m[2] + ".", +(/ on line (\d+) and /.exec(text) || [])[1]);
    }
    if ((m = /(\S+)\(\): Argument #(\d+)(?: \((\$\w+)\))? must be of type (\S+), (\S+) given(?:, called in \S+ on line (\d+))?/.exec(text))) {
      return out("The function " + chip(m[1].replace(/^TypeError: /, "") + "()") + " needs " + kind(m[4]) + " for value " + m[2] + ", but it got " + kind(m[5]) + ".", +m[6]);
    }
    if ((m = /Failed open(?:ing)? (?:required )?'([^']+)'/.exec(text))) { return out("PHP cannot find the file " + chip(m[1]) + ". Check its name and its ending."); }
    if (/Failed to open stream/.test(text)) { return out("PHP cannot open the file on this line. Check its name and its ending."); }
    if ((m = /Cannot redeclare (?:function )?(\S+?)\(\)/.exec(text))) { return out("There are two functions called " + chip(m[1] + "()") + ". Give one of them another name."); }
    if (/UnhandledMatchError/.test(text)) { return out("No line of the " + chip("match") + " fits this value. Add a " + chip("default") + " line."); }
    return out("PHP says: " + esc(text.replace(/^(?:[A-Z]\w*)?(?:Error|Exception): /, "")) + ".");
  }
  // The help to show for a run: one sentence for each line with an error, three at most. files: the job's files
  function help(errors, files) {
    var list = [], seen = {};
    errors.slice().reverse().forEach(function (e) {   // include gives two warnings, and the second one is clearer
      var h = explain(e, (files || {})[e.file] || ""), key = h.file + ":" + h.line;
      if (!seen[key]) { seen[key] = true; list.unshift(h); }
    });
    return list.slice(0, 3);
  }
  function kind(t) {
    t = t.replace(/^\?/, "");
    return { string: "text", int: "a whole number", float: "a number", array: "an array", bool: "true or false", "null": "nothing (null)", "int|float": "a number" }[t] || "a value of type " + chip(t);
  }

  // Mistakes that give no error message. Returns [{ line, html }]
  function tips(code, html) {
    var list = [], toks = scan(code), hasPhp = toks.some(function (k) { return k.t === "tag"; }), m;
    if ((m = /<\?(?!php\b|=|xml)/i.exec(code))) { list.push({ line: lineAt(code, m.index), html: "Start PHP code with " + chip("<?php") + ". " + chip("<?") + " on its own is not enough." }); }
    else if (!hasPhp && (m = /^[ \t]*(echo\b|print\b|\$\w+\s*=)/m.exec(code))) { list.push({ line: lineAt(code, m.index + m[0].length), html: "This is sent as plain text, because PHP never started. Put " + chip("<?php") + " before your code." }); }
    toks.forEach(function (k, i) {
      if (k.t === "str" && k.v[0] === "'" && (m = /\$[A-Za-z_]\w*/.exec(k.v)) && toks.some(function (x) { return x.t === "var" && x.v === m[0]; })) {
        list.push({ line: k.line, html: "In single quotes, " + chip(m[0]) + " is printed as it is. Use double quotes to print its value." });
      }
      if (k.t === "word" && /^(if|elseif|while)$/i.test(k.v)) {   // if ($a = 5)
        for (var j = i + 1, open = 0; j < toks.length; j++) {
          if (toks[j].v === "(") { open++; } else if (toks[j].v === ")") { if (!--open) { break; } }
          else if (toks[j].v === "=" && open === 1) { list.push({ line: toks[j].line, html: "One " + chip("=") + " stores a value. To compare two values, use " + chip("===") + "." }); break; }
        }
      }
    });
    if (!list.length && html !== undefined && hasPhp && !html.trim()) { list.push({ line: 0, html: "Your code ran, but it sent nothing. Use " + chip("echo") + " to send something to the page." }); }
    return list;
  }
  function lineAt(code, i) { return code.slice(0, i).split("\n").length; }

  G.PhpRun = { scan: scan, colour: colour, readLog: readLog, explain: explain, help: help, tips: tips };
  if (typeof document === "undefined") { return; }

  /* ---------- 4. The preview ---------- */

  // The learner's page cannot run scripts, send forms, open windows or load anything from the internet
  G.PhpRun.show = function (frame, html) {
    var head = "<meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">" +
      "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; style-src 'unsafe-inline'; img-src data:\">" +
      "<style>html{background:#fff;color:#111;font-family:system-ui,sans-serif;overflow-wrap:anywhere}body{margin:12px}</style>";
    frame.setAttribute("sandbox", "");
    var doctype = /^\s*<!doctype[^>]*>/i.exec(html);
    frame.srcdoc = (doctype ? doctype[0] : "<!DOCTYPE html>") + head + (doctype ? html.slice(doctype[0].length) : html);
  };

  /* ---------- 5. The engine ---------- */

  var SRC = document.currentScript && document.currentScript.src || "js/php-run.js";
  var query = (/\?.*$/.exec(SRC) || [""])[0], base = SRC.replace(/[^/]*$/, "");
  var LIMIT = 5000;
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
      else if (d.type === "ready") { set("ready", { ms: d.ms }); send(); }
      else if (d.type === "failed") { broken(FAILS[d.message] || "PHP could not start on this device (" + d.message + ")."); }
      else if (!waiting || d.id !== waiting.id) { return; }
      else if (d.type === "flood") { kill("flood", d.html); }
      else if (d.type === "done") {
        if (d.broken) { kill(/Out of memory/.test(d.log) ? "memory" : "crash", d.html); return; }
        finish({ html: tidy(d.html), errors: readLog(d.log), ended: "", ms: d.ms });
      }
    };
    worker.postMessage({ op: "load", module: module });
  }
  function send() {   // the time limit starts when PHP is ready, not while it downloads
    if (!waiting || waiting.sent) { return; }
    waiting.sent = true;
    worker.postMessage(waiting.msg);
    timer = setTimeout(function () { kill("time"); }, LIMIT);
  }

  G.PhpRun.load = load;
  G.PhpRun.state = function () { return state; };
  G.PhpRun.watch = function (fn) { watchers.push(fn); fn(state); return function () { watchers = watchers.filter(function (x) { return x !== fn; }); }; };
  G.PhpRun.busy = function () { return !!waiting; };
  // job: { files: { "index.php": code }, main, get, post, method, keep }
  // cb({ html, errors, ended: "" | "time" | "stopped" | "flood" | "memory" | "crash" | "engine", message, ms })
  G.PhpRun.run = function (job, cb) {
    if (waiting) { return false; }
    var id = nextId++;
    waiting = { id: id, cb: cb, sent: false, msg: { op: "run", id: id, files: job.files, main: job.main || "index.php", get: job.get || {}, post: job.post || {}, method: job.method || "GET", keep: !!job.keep } };
    if (state.state === "ready" && worker) { send(); } else { load(); }
    return true;
  };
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
}(typeof self !== "undefined" ? self : this));
