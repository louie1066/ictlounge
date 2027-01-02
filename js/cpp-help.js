/* Help with C++ for beginners: window.CppHelp. Used by the C++ Editor and the C++ courses. Only part 8 works with the page.
   It reads what the compiler (CppRun.compile) or a running program (CppRun.run) said and explains it in everyday words.

   Parts of this file:
   1. Small helpers
   2. Colouring the code
   3. Reading the learner's code: comments and text taken out, brackets, names
   4. Missing #include lines
   5. Compiler errors: a table of [pattern in the message, explanation]
   6. Compiler warnings worth showing
   7. Crashes
   8. Typing in a code box: the keys

   CppHelp.colour(code)              -> HTML: the code with <span class="ce-XXX">  (com, str, kw, num, fn, tag, attr)
   CppHelp.forCompile(result, code)  -> null, or { line, text, html, more } for the first error
   CppHelp.warnings(result, code)    -> [{ line, text, html }], at most 5
   CppHelp.missingIncludes(code)     -> [{ name, header, line }]
   CppHelp.forCrash(crash, code)     -> { line, text, html }
   CppHelp.plain(code)               -> the code with its comments blanked out
   CppHelp.typing(area, onRun)       adds the keys to a textarea
   Tests: python3 scripts/test_cpp_help.py */
(function (G) {
  "use strict";

  /* ---------- 1. Small helpers ---------- */
  function escapeHtml(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function c(code) { return "<code>" + escapeHtml(code) + "</code>"; }
  function p() { return "<p>" + Array.prototype.join.call(arguments, "") + "</p>"; }
  function article(type) { return (/^[aeiou]/i.test(type) ? "an " : "a ") + c(type); }
  function has(list, word) { return list.split(" ").indexOf(word) >= 0; }
  function short(s, max) { s = String(s).trim(); return s.length > (max || 30) ? s.slice(0, (max || 30) - 3) + "..." : s; }
  function indentOf(s) { return /^[ \t]*/.exec(s)[0].replace(/\t/g, "    ").length; }

  // How many letters must change to turn one word into the other (swapped neighbours count as one change).
  function distance(a, b) {
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) { d[0][j] = j; }
    for (i = 1; i <= a.length; i++) {
      for (j = 1; j <= b.length; j++) {
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1));
        if (i > 1 && j > 1 && a.charAt(i - 1) === b.charAt(j - 2) && a.charAt(i - 2) === b.charAt(j - 1)) { d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1); }
      }
    }
    return d[a.length][b.length];
  }
  function closest(word, choices) {
    var best = "", bestD = 3, limit = word.length < 3 ? 0 : word.length < 6 ? 1 : 2;
    choices.forEach(function (w) {
      var d = distance(word.toLowerCase(), w.toLowerCase());
      if (w !== word && d < bestD && d <= limit) { best = w; bestD = d; }
    });
    return best;
  }

  /* ---------- 2. Colouring the code ---------- */
  var KEYWORDS = "alignas alignof and asm auto bool break case catch char char16_t char32_t class const constexpr const_cast continue decltype default delete do double dynamic_cast else enum explicit export extern false final float for friend goto if inline int long mutable namespace new noexcept not nullptr operator or override private protected public register reinterpret_cast return short signed sizeof size_t static static_assert static_cast struct switch template this thread_local throw true try typedef typeid typename union unsigned using virtual void volatile wchar_t while xor";
  var TOKEN = new RegExp(
    "(\\/\\/[^\\n]*|\\/\\*[\\s\\S]*?(?:\\*\\/|$(?![\\s\\S])))" +                        // 1 comment
    "|((?:\\b(?:u8|[uUL]))?\\bR\"([^()\\\\\\s\"]{0,16})\\([\\s\\S]*?(?:\\)\\3\"|$(?![\\s\\S]))" +   // 2 text: raw (3 its delimiter)
    "|(?:\\b(?:u8|[uUL]))?\"(?:\\\\[\\s\\S]|[^\"\\\\\\n])*\"?" +                        // ... "text", one line
    "|(?:\\b(?:u8|[uUL]))?'(?:\\\\.|[^'\\\\\\n])*'?)" +                                 // ... 'a'
    "|(^[ \\t]*#[ \\t]*[A-Za-z_]*)([ \\t]*<[^>\\n]*>)?" +                               // 4 preprocessor word, 5 <header>
    "|(\\b\\d(?:[eEpP][+-]|'?[\\w.])*|\\B\\.\\d(?:[eE][+-]|'?[\\w.])*)" +               // 6 number
    "|\\b(std)::([A-Za-z_]\\w*)" +                                                       // 7 std, 8 the name after it
    "|(\\b(?:" + KEYWORDS.replace(/ /g, "|") + ")\\b)" +                                 // 9 keyword or built-in type
    "|(\\b[A-Za-z_]\\w*(?=[ \\t]*\\())|([A-Za-z_]\\w*)", "gm");                         // 10 function name, 11 other word
  function span(cls, text) { return "<span class=\"ce-" + cls + "\">" + escapeHtml(text) + "</span>"; }

  function colour(code) {
    var out = "", last = 0, m;
    code = String(code);
    TOKEN.lastIndex = 0;
    while ((m = TOKEN.exec(code)) !== null) {
      out += escapeHtml(code.slice(last, m.index));
      last = m.index + m[0].length;
      if (m[1]) { out += span("com", m[0]); }
      else if (m[2]) { out += span("str", m[0]); }
      else if (m[4]) { out += span("tag", m[4]) + (m[5] ? span("tag", m[5]) : ""); }
      else if (m[6]) { out += span("num", m[0]); }
      else if (m[7]) { out += "std::" + span("attr", m[8]); }
      else if (m[9]) { out += span("kw", m[0]); }
      else if (m[10]) { out += span("fn", m[0]); }
      else { out += escapeHtml(m[0]); }
    }
    return out + escapeHtml(code.slice(last));
  }

  /* ---------- 3. Reading the learner's code ---------- */
  // Two copies of the code with the same lines and columns: "text" has no comments, "bare" has no comments and no words inside quotes.
  function read(code) {
    code = String(code || "").replace(/\r/g, "");
    function blank(s) { return s.replace(/[^\n]/g, " "); }
    var text = "", bare = "", last = 0, m;
    TOKEN.lastIndex = 0;
    while ((m = TOKEN.exec(code)) !== null) {
      var word = m[0], seen = m[0];
      if (m[1]) { word = seen = blank(m[0]); }
      else if (m[2]) { seen = m[0].length < 2 ? m[0] : m[0].charAt(0) + blank(m[0].slice(1, -1)) + m[0].slice(-1); }
      text += code.slice(last, m.index) + word;
      bare += code.slice(last, m.index) + seen;
      last = m.index + m[0].length;
    }
    text += code.slice(last);
    bare += code.slice(last);
    return { code: code, lines: code.split("\n"), text: text.split("\n"), bare: bare.split("\n"), all: bare };
  }

  // Walks through the { } brackets. depth[i] = how many are open at the start of line i + 1.
  function braces(x) {
    var open = [], depth = [], wrong = null, extra = 0, lastTop = 0;
    x.bare.forEach(function (row, i) {
      depth.push(open.length);
      for (var j = 0; j < row.length; j++) {
        if (row.charAt(j) === "{") { open.push(i + 1); }
        else if (row.charAt(j) === "}") {
          if (!open.length) { extra = extra || i + 1; continue; }
          var from = open.pop();
          if (!open.length) { lastTop = i + 1; }
          // a } that is further left than the line with its {: that { probably lost its own }
          if (!wrong && /^\s*\}/.test(row) && indentOf(row) < indentOf(x.bare[from - 1]) && !/^\s*\{/.test(x.bare[from - 1])) { wrong = from; }
        }
      }
    });
    return { depth: depth, unclosed: open, wrong: wrong, extra: extra, lastTop: lastTop };
  }

  var TYPES = "int double float char bool void auto long short unsigned signed size_t string wchar_t";
  // Every name the learner made: variables, parameters, functions, types. [{ name, line, kind }]
  function names(x) {
    var list = [], own = [], m;
    var types = /\b(?:struct|class|enum(?:\s+class)?|typename|using|namespace)\s+([A-Za-z_]\w*)/g;
    while ((m = types.exec(x.all)) !== null) { if (m[1] !== "std") { own.push(m[1]); } }
    var start = "(?:\\b(?:" + TYPES.replace(/ /g, "|") + (own.length ? "|" + own.join("|") : "") + ")\\b|\\bstd::\\w+(?:<[^;(){}]*>)?|\\b(?:vector|array|map|set|unordered_map|unordered_set|stack|queue|priority_queue|deque|list|pair|unique_ptr|shared_ptr|optional)\\s*<[^;(){}]*>)";
    var decl = new RegExp(start + "(?:\\s*[*&]+\\s*|\\s+)(?:const\\s+)?([A-Za-z_]\\w*)(\\s*\\()?", "g");
    x.bare.forEach(function (row, i) {
      decl.lastIndex = 0;
      while ((m = decl.exec(row)) !== null) {
        if (has(KEYWORDS, m[1])) { continue; }
        list.push({ name: m[1], line: i + 1, kind: m[2] && !/=/.test(row.slice(0, m.index)) ? "function" : "variable" });
        if (!m[2]) {   // int a = 1, b = 2;
          var rest = row.slice(decl.lastIndex).split(";")[0], more;
          while (/\([^()]*\)|\{[^{}]*\}/.test(rest)) { rest = rest.replace(/\([^()]*\)|\{[^{}]*\}/g, ""); }
          var comma = /,\s*[*&]?\s*([A-Za-z_]\w*)\s*(?=[=,\[]|$)/g;
          while (!/[()]/.test(rest) && (more = comma.exec(rest)) !== null) { list.push({ name: more[1], line: i + 1, kind: "variable" }); }
        }
      }
    });
    own.forEach(function (n) {
      for (var i = 0; i < x.bare.length; i++) { if (new RegExp("\\b(struct|class|enum|typename|using|namespace)\\b.*\\b" + n + "\\b").test(x.bare[i])) { list.push({ name: n, line: i + 1, kind: "type" }); return; } }
    });
    return list;
  }
  function find(list, name) { return list.filter(function (d) { return d.name === name; }); }
  // The first line of code that matches, or 0. only: true gives 0 when more than one line matches.
  function lineOf(x, re, only) {
    var found = 0;
    for (var i = 0; i < x.bare.length; i++) {
      var n = (x.bare[i].match(new RegExp(re.source, "g")) || []).length;
      if (n && !only) { return i + 1; }
      if (n && (found || n > 1)) { return 0; }
      if (n) { found = i + 1; }
    }
    return found;
  }
  // The values or parameters between the brackets that start at position "from" (the place of "("), split at the commas.
  function between(text, from) {
    var depth = 0, parts = [], part = "";
    for (var i = from; i < text.length; i++) {
      var ch = text.charAt(i);
      if ("([{<".indexOf(ch) >= 0) { depth++; if (depth === 1) { continue; } }
      else if (")]}>".indexOf(ch) >= 0) { depth--; if (!depth) { if (part.trim() || parts.length) { parts.push(part.trim()); } return parts; } }
      else if (ch === "," && depth === 1) { parts.push(part.trim()); part = ""; continue; }
      part += ch;
    }
    return null;
  }

  /* ---------- 4. Missing #include lines ---------- */
  // Each row: [headers that give the name (the first is the one to write), names]
  var STRINGY = "string sstream fstream stdexcept regex";
  var MOVERS = "utility algorithm memory vector string map unordered_map set unordered_set array deque queue stack list tuple optional functional";
  var HEADERS = [
    ["iostream", "cout cin cerr clog"], ["iostream ostream istream fstream sstream", "endl"],
    [STRINGY, "string to_string stoi stol stoll stod stof getline"], ["vector", "vector"], ["array", "array"], ["map", "map multimap"],
    ["unordered_map", "unordered_map"], ["set", "set multiset"], ["unordered_set", "unordered_set"], ["stack", "stack"], ["queue", "queue priority_queue"],
    ["deque stack queue", "deque"], ["list", "list"], ["iomanip", "setprecision setw setfill"], ["cmath math.h", "sqrt pow round floor ceil fabs log log10 exp sin cos tan hypot fmod"],
    ["cstdlib stdlib.h cmath math.h", "abs"], ["cstdlib stdlib.h", "rand srand exit atoi abort system"], ["cctype ctype.h", "toupper tolower isdigit isalpha isalnum isspace isupper islower ispunct"],
    ["ctime time.h", "time clock"], ["fstream", "ifstream ofstream fstream"], ["sstream", "stringstream istringstream ostringstream"],
    ["random", "mt19937 random_device uniform_int_distribution uniform_real_distribution default_random_engine"],
    ["memory", "unique_ptr shared_ptr weak_ptr make_unique make_shared"], [MOVERS, "move swap pair make_pair forward"], ["tuple", "tuple make_tuple"],
    ["algorithm", "sort stable_sort find find_if count count_if reverse shuffle min max min_element max_element clamp binary_search unique remove remove_if transform for_each all_of any_of none_of"],
    ["numeric", "accumulate iota gcd lcm"], ["functional", "function"], ["optional", "optional nullopt"],
    ["stdexcept", "runtime_error logic_error invalid_argument out_of_range overflow_error length_error domain_error"], ["exception stdexcept", "exception"],
    ["limits", "numeric_limits"], ["chrono", "chrono"], ["cassert assert.h", "assert"]
  ];
  var WHERE = {};
  HEADERS.forEach(function (row) { row[1].split(" ").forEach(function (n) { WHERE[n] = row[0].split(" "); }); });
  var TYPE_NAMES = "string vector array map multimap unordered_map set multiset unordered_set stack queue priority_queue deque list ifstream ofstream fstream stringstream istringstream ostringstream mt19937 random_device uniform_int_distribution uniform_real_distribution default_random_engine unique_ptr shared_ptr weak_ptr pair tuple function optional runtime_error logic_error invalid_argument out_of_range exception numeric_limits";
  var PLAIN = "cout cin cerr clog endl nullopt chrono";
  var C_NAMES = "sqrt pow round floor ceil fabs abs toupper tolower isdigit isalpha isalnum isspace isupper islower ispunct rand srand time exit atoi assert";   // also written without std::

  function included(x) {
    var list = [];
    x.text.forEach(function (row) { var m = /^\s*#\s*include\s*[<"]([^>"]+)[>"]/.exec(row); if (m) { list.push(m[1]); } });
    return list;
  }
  function covered(name, inc) { return WHERE[name].some(function (h) { return inc.indexOf(h) >= 0; }) || inc.indexOf("bits/stdc++.h") >= 0; }

  function missingIncludes(code) {
    var x = read(code), inc = included(x), out = [], done = {}, mine = {};
    names(x).forEach(function (d) { mine[d.name] = true; });
    var all = /\busing\s+namespace\s+std\b/.test(x.all);
    x.bare.forEach(function (row, i) {
      if (/^\s*(#|using\s)/.test(row)) { return; }
      var re = /(\bstd\s*::\s*|\.\s*|->\s*|::\s*)?\b([A-Za-z_]\w*)\b(\s*[(<{]|\s+[A-Za-z_]|\s*[&*]+\s*[A-Za-z_]|\s*::)?/g, m;
      while ((m = re.exec(row)) !== null) {
        if (m[3]) { re.lastIndex -= m[3].replace(/^\s+/, "").length; }   // the next word may start there
        var name = m[2], before = m[1] || "", after = (m[3] || "").trim().charAt(0), std = /^std/.test(before);
        if (!WHERE.hasOwnProperty(name) || (before && !std)) { continue; }
        if (!std) {
          var usingIt = all || new RegExp("\\busing\\s+std\\s*::\\s*" + name + "\\b").test(x.all);
          if (mine[name] || !(usingIt || has(C_NAMES, name))) { continue; }
          if (!has(PLAIN, name) && (has(TYPE_NAMES, name) ? !after || (after === "(" && !/exception|error|argument|range|pair|tuple/.test(name)) : after !== "(")) { continue; }
        }
        var header = WHERE[name][0];
        if (!done[header] && !covered(name, inc)) {
          done[header] = true;
          out.push({ name: (std ? "std::" : "") + name, header: header, line: i + 1 });
        }
      }
    });
    return out;
  }
  function addInclude(header) { return "Add " + c("#include <" + header + ">") + " at the top of the program."; }

  /* ---------- 5. Compiler errors ---------- */
  // "std::string" instead of "basic_string<char>", without the "(aka ...)" part
  function tidy(text) {
    return String(text).replace(/ \(aka '[^']*'\)/g, "").replace(/^main\.o: /, "").replace(/std::__\w+::/g, "std::").replace(/ in C\+\+ are a Clang extension/, " are not part of standard C++");
  }
  var HEADER_NAMES = "iostream string vector array map unordered_map set unordered_set stack queue deque list iomanip cmath cctype fstream sstream random memory utility algorithm numeric functional optional stdexcept exception limits cstdlib ctime chrono cassert cstdio cstring climits thread tuple".split(" ");
  var EXAMPLE = { int: "5", double: "2.5", float: "2.5", char: "'a'", bool: "true", "std::string": "\"Ana\"", auto: "0", long: "5" };

  function semicolon(x) {
    var row = x.bare[x.n - 1] || "", src = x.src.trim(), m;
    if ((m = /^\s*(int|double|float|char|bool|std::string|auto)\s+([A-Za-z_]\w*)\s+([A-Za-z_]\w*)\s*(=|;)/.exec(row)) && !has(KEYWORDS, m[2])) {
      return p("A name cannot have a space in it, so " + c(m[2] + " " + m[3]) + " does not work.") +
        p("Join the words, for example " + c(m[2] + m[3].charAt(0).toUpperCase() + m[3].slice(1)) + " or " + c(m[2] + "_" + m[3]) + ".");
    }
    if (/<</.test(row) && /(""|\b[A-Za-z_]\w*\b|\))[ \t]+(""|[A-Za-z_]|std::)/.test(row.replace(/"[^"]*"/g, "\"\"").replace(/^.*?<</, ""))) {
      return p("Something is missing between two of the things on this line. Usually it is " + c("<<") + ".") +
        p("Put " + c("<<") + " before each new thing you print: " + c("std::cout << \"Age \" << age;"));
    }
    if (/^\s*\}?\s*else\s*\(/.test(row)) {
      return p(c("else") + " cannot have a condition after it.") + p("To test something else, write " + c("else if (x < 0) {") + ".");
    }
    if (/struct|class/.test(x.msg)) {
      var kind = /class/.test(x.msg) ? "class" : "struct";
      return p("A " + c(kind) + " needs a semicolon after its closing bracket.") + p("Change " + c("}") + " to " + c("};") + " at the end of the " + c(kind) + ".");
    }
    if (/'for'/.test(x.msg)) {
      return p("The three parts inside the brackets of a " + c("for") + " loop are split by semicolons.") + p("Write it like this: " + c("for (int i = 0; i < 5; i++)"));
    }
    return p("A semicolon " + c(";") + " is missing. It shows where an instruction ends.") +
      p("Add " + c(";") + " at the end of line " + x.n + (src && src.length < 28 && (!/[;{}]$/.test(src) || /=.*\}$/.test(src)) ? ": " + c(src + ";") : ".") +
        (/;$/.test(src) ? " If it is there already, look for a symbol that is missing in the middle of the line, such as " + c("+") + " or a comma." : ""));
  }

  function outside(x) {
    var closed = x.b.lastTop && x.b.lastTop < x.n ? x.b.lastTop : 0, extra = x.b.extra >= x.n;
    if (closed && extra) {
      var k = x.n - 1;
      while (k > 0 && !/^\s*(if|for|while|else)\b[^{;]*$/.test(x.bare[k - 1])) { k--; }
      if (k && x.warns.some(function (w) { return /misleading indentation/.test(w.text); })) {
        return { line: k, html: p("A " + c("{") + " is missing at the end of line " + k + ".") +
          p("Without it, only one line belongs to the " + c(/^\s*(\w+)/.exec(x.bare[k - 1])[1]) + ". Then a later " + c("}") + " closes " + c("main") + " too soon.") };
      }
      return p("This line is outside every function. The " + c("}") + " on line " + closed + " closed the function before it.") +
        p("Check your brackets. Either that " + c("}") + " is one too many, or a " + c("{") + " is missing above it.");
    }
    var head = /^\s*([A-Za-z_]\w*)\s*\([^;]*\)\s*\{/.exec(x.bare[x.n - 1] || "");
    if (head && !has("if for while switch", head[1])) {
      return p("A function needs a type in front of its name: what it gives back.") + p("Write " + c("void " + head[1] + "() {") + " if it gives back nothing.");
    }
    return p("This instruction is outside every function.") +
      p("Instructions such as printing, " + c("if") + " and loops must go inside the " + c("{ }") + " of " + c("int main()") + " or another function.");
  }

  function quotes(x) {
    var row = x.src.replace(/\/\/.*$/, ""), m = /'((?:\\.|[^'\\]){2,})'/.exec(x.now);
    if (m) {
      return p("Text needs double quotes. Single quotes " + c("' '") + " are only for one character, such as " + c("'a'") + ".") +
        p("Write " + c("\"" + short(m[1], 25) + "\"") + " instead.");
    }
    if ((row.replace(/\\./g, "").replace(/'"'/g, "").match(/"/g) || []).length % 2) {
      return p("Some text on this line is missing a double quote.") + p("Text needs one at the start and one at the end: " + c("\"Hello\""));
    }
    return null;
  }

  function capitalOrSpelling(x, name) {
    var known = KEYWORDS.split(" ").concat(Object.keys(WHERE), ["main", "std"], x.names.map(function (d) { return d.name; }));
    for (var i = 0; i < known.length; i++) {
      if (known[i] !== name && known[i].toLowerCase() === name.toLowerCase()) {
        return p("Capital letters matter in C++, so " + c(name) + " and " + c(known[i]) + " are different.") + p("Write " + c(known[i]) + " instead.");
      }
    }
    return null;
  }

  function needStd(x, name) {
    var header = WHERE[name] && WHERE[name][0], usingStd = /\busing\s+namespace\s+std\b/.test(x.all);
    if (header && !covered(name, x.inc) && (usingStd || name === "cout" || name === "cin" || name === "endl" || x.msg.indexOf("std::") < 0)) {
      return p("The program does not know " + c(name) + " yet. It is part of " + c("<" + header + ">") + ".") +
        p(addInclude(header) + (usingStd ? "" : " Then write " + c("std::" + name) + "."));
    }
    return p(c(name) + " is part of the standard library, so it needs " + c("std::") + " in front of it.") +
      p("Write " + c("std::" + name) + " instead.");
  }

  // True when the two lines are inside different functions (or classes): the brackets close completely between them.
  function otherBlock(x, one, two) {
    var from = Math.min(one, two), to = Math.max(one, two);
    for (var i = from; i < to; i++) { if (x.b.depth[i] === 0) { return x.b.depth[one - 1] > 0; } }
    return false;
  }
  function undeclared(x, m) {
    var name = m[1], hint = m[2] || "", row = x.bare[x.n - 1] || "", d = find(x.names, name), k;
    if (name === "std") {
      var used = /std::(\w+)/.exec(row), head = used && WHERE[used[1]] ? WHERE[used[1]][0] : "iostream";
      return p("The program does not know " + c("std::" + (used ? used[1] : "")) + " yet. A line is missing at the top.") + p(addInclude(head));
    }
    if (/^\s*include\b/.test(row)) { return p("The " + c("#") + " is missing in front of " + c("include") + ".") + p("Write it like this: " + c("#include <iostream>")); }
    if (name === "elif") { return p("C++ has no " + c("elif") + ".") + p("Write " + c("else if") + " instead: " + c("} else if (x < 0) {")); }
    if (name === "then") { return p("C++ does not use the word " + c("then") + ".") + p("Put the condition in round brackets, then " + c("{") + ": " + c("if (x > 0) {")); }
    if ((name === "print" || name === "println") && !d.length) {
      return p("C++ has no " + c(name) + " instruction here. To show something, use " + c("std::cout") + ".") +
        p("Write " + c("std::cout << \"Hi\" << std::endl;") + " and put " + c("#include <iostream>") + " at the top.");
    }
    if (name === "input" && !d.length) {
      return p("C++ has no " + c("input") + " instruction. To read what is typed, use " + c("std::cin") + ".") +
        p("Make the variable first, then fill it:<br>" + c("std::string name;") + "<br>" + c("std::cin >> name;"));
    }
    if ((name === "str" || name === "String") && !d.length) { return unknownType(x, name); }
    if (name === "len" && !d.length) { return p("C++ has no " + c("len") + " instruction.") + p("For the length of text or a list, write " + c("name.size()") + "."); }
    if (WHERE[name] && !d.length) { return needStd(x, name); }
    if (name === "size_t") { return p(c("size_t") + " is the type the library uses for sizes. It needs " + c("std::") + " in front of it here.") + p("Write " + c("std::size_t") + " instead."); }
    if ((k = capitalOrSpelling(x, name)) !== null) { return k; }
    if (!d.length && new RegExp("^\\s*" + name + "\\s+[A-Za-z_]\\w*\\s*([;=({\\[]|$)").test(row)) { return unknownType(x, name); }
    var later = d.filter(function (v) { return v.line > x.n; })[0], earlier = d.filter(function (v) { return v.line < x.n; })[0];
    var called = new RegExp("\\b" + name + "\\s*\\(").test(row);
    var isFunction = d.some(function (v) { return v.kind === "function" && x.b.depth[v.line - 1] === 0; });
    if (isFunction && later) {
      return p("The function " + c(name) + " is written below the place where it is used. C++ reads from top to bottom.") +
        p("Move the function above this line. Or put its first line, ending in " + c(";") + ", near the top:") +
        p(c(short(x.lines[later.line - 1].replace(/\{.*$/, ""), 45).trim() + ";"));
    }
    if (d[0] && d[0].kind === "variable" && otherBlock(x, d[0].line, x.n)) {
      return p(c(name) + " was made inside another function, on line " + d[0].line + ". Each function only knows its own variables.") +
        p("Send it in the round brackets, or make a variable here.");
    }
    if (earlier && /^\s*for\s*\(.*\)\s*;/.test(x.bare[earlier.line - 1])) {
      return { line: earlier.line, html: p("There is a semicolon straight after " + c("for (...)") + " on line " + earlier.line + ". That ends the loop at once.") + p("Remove that " + c(";") + ", so that " + c(name) + " can be used in the lines below.") };
    }
    if (later && !earlier) {
      return p(c(name) + " is used here before it is made on line " + later.line + ".") + p("Move the line that makes " + c(name) + " above this one.");
    }
    if (earlier) {
      return p(c(name) + " was made on line " + earlier.line + ", but only inside a pair of " + c("{ }") + " (or a loop or function).") +
        p("It stops existing at the closing bracket. To use it here, make it before the opening " + c("{") + ".");
    }
    var guess = hint.replace(/^std::/, "");
    if (!guess || !(find(x.names, guess).length || has(KEYWORDS, guess))) {
      guess = closest(name, x.names.map(function (v) { return v.name; }).concat(["cout", "cin", "endl", "string", "vector", "while", "return", "double", "switch"]));
    }
    if (guess) {
      return p("Nothing called " + c(name) + " has been made.") + p("Did you mean " + c((WHERE[guess] && !find(x.names, guess).length ? "std::" : "") + guess) + "? Check the spelling.");
    }
    if (called) {
      return p("There is no function called " + c(name) + ".") + p("Check the spelling, or write the function above the place where you use it.");
    }
    return p("Nothing called " + c(name) + " has been made.") +
      p("A variable needs a type the first time, for example " + c("int " + short(name, 20) + " = 0;") + " If you meant it as text, use quotes: " + c("\"" + short(name, 20) + "\""));
  }

  function unknownType(x, name) {
    if (name === "def") {
      return p("C++ does not use " + c("def") + " to make a function.") +
        p("Start with the type it gives back, or " + c("void") + " for nothing: " + c("void greet() {"));
    }
    if (name === "str" || name === "String") { return p("The type for text is " + c("std::string") + ".") + p("Write it like this and add " + c("#include <string>") + ": " + c("std::string name;")); }
    if (name === "boolean" || name === "Boolean") { return p("The type for true or false is called " + c("bool") + ".") + p("For example: " + c("bool done = false;")); }
    var guess = closest(name, TYPES.split(" ").concat(x.names.filter(function (d) { return d.kind === "type"; }).map(function (d) { return d.name; })));
    if (guess) { return p("There is no type called " + c(name) + ".") + p("Did you mean " + c((guess === "string" ? "std::" : "") + guess) + "? Check the spelling."); }
    return p("There is no type called " + c(name) + ".") + p("Check the spelling. If it is your own " + c("struct") + " or " + c("class") + ", write it above this line.");
  }

  function noMember(x, m) {
    var name = m[1], type = m[2], row = x.src, guess = "";
    if (/^namespace/.test(type) || type === "std") {
      var out = x.b.depth[x.n - 1] === 0 && /<<|>>/.test(row);
      if (out) { return outside(x); }
      if (WHERE[name]) { return covered(name, x.inc) ? null : p("The program does not know " + c("std::" + name) + " yet.") + p(addInclude(WHERE[name][0])); }
      guess = m[3] || closest(name, Object.keys(WHERE));
      if (guess && guess.toLowerCase() === name.toLowerCase()) { return p("Capital letters matter in C++.") + p("Write " + c("std::" + guess) + " instead of " + c("std::" + name) + "."); }
      return p("The standard library has nothing called " + c("std::" + name) + ".") + p(guess ? "Did you mean " + c("std::" + guess) + "?" : "Check the spelling.");
    }
    var list = /^(std::)?(vector|deque|list)/.test(type), text = /string/.test(type);
    if (list && (name === "push" || name === "add" || name === "append" || name === "push_Back")) {
      return p("To add something to the end of a " + c("std::" + /vector|deque|list/.exec(type)[0]) + ", use " + c("push_back") + ".") + p("Write " + c(".push_back(5)") + " instead of " + c("." + name) + ".");
    }
    if ((list && /^(length|Size|count|len)$/.test(name)) || (text && /^(len|Length|count)$/.test(name))) {
      return p("There is no " + c("." + name) + " here. To find how many items there are, use " + c(".size()") + ".") + p("For example: " + c("int n = name.size();"));
    }
    if (text || list) {
      guess = closest(name, "size length push_back pop_back substr find append erase insert empty clear front back at begin end".split(" "));
      return p((text ? "Text" : "This list") + " has nothing called " + c(name) + ".") +
        p(guess ? "Did you mean " + c("." + guess) + "? Check the spelling and capital letters." : "Check the spelling. " + c(".size()") + " gives the number of " + (text ? "characters." : "items."));
    }
    guess = closest(name, x.names.map(function (d) { return d.name; }));
    return p(c(type) + " has nothing called " + c(name) + ".") +
      p(guess ? "Did you mean " + c(guess) + "? Check the spelling and capital letters." : "Check the spelling, or add " + c(name) + " inside " + c(type) + ".");
  }

  // The two types that an operator such as << or == cannot work with
  function operands(x, m) {
    var a = tidy(m[1]), b = tidy(m[2]), at = x.now.slice(Math.max(0, x.col - 1)), op = (/^(<<=?|>>=?|==|!=|<=|>=|&&|\|\||\+=|-=|[-+*\/%<>])/.exec(at) || [""])[0];
    var own = function (t) { var n = t.replace(/^const /, ""); return find(x.names, n).some(function (d) { return d.kind === "type"; }) ? n : ""; };
    var thing = own(b) || own(a);
    if (/ostream|istream/.test(a)) {
      var out = /ostream/.test(a), word = out ? "std::cout" : "std::cin", right = out ? "<<" : ">>";
      if (op !== right && (op === "<<" || op === ">>" || op === "<" || op === ">")) {
        return p("The arrows point the wrong way for " + c(word) + ".") + p("Use " + c(right) + " with " + c(word) + ": " + c(out ? "std::cout << \"Hi\";" : "std::cin >> age;"));
      }
      if (/^const /.test(b) && !out) { return p("This tries to type into a " + c("const") + " variable, which can never change.") + p("Remove " + c("const") + " from the line where it is made."); }
      if (thing && new RegExp("\\benum\\b[^;{]*\\b" + thing + "\\b").test(x.all)) {
        return p(c(word) + " does not know how to " + (out ? "print" : "read") + " a value of the " + c("enum") + " " + c(thing) + ".") +
          p(out ? "To print its number, write " + c("static_cast<int>(value)") + "." : "Read a number first, then turn it into " + c(thing) + ".");
      }
      if (thing) {
        return p(c(word) + " does not know how to " + (out ? "print" : "read") + " " + article(thing) + ".") +
          p((out ? "Print" : "Read") + " its parts one at a time, for example " + c(word + " " + right + " item.name;"));
      }
      if (/vector|array|map|set|deque|list/.test(b)) {
        return p("A whole list cannot be " + (out ? "printed" : "read") + " in one go.") + p("Use a loop, one item at a time:<br>" + c("for (auto item : list) {") + "<br>" + c("  std::cout << item << \" \";") + "<br>" + c("}"));
      }
      return p(c(word) + " cannot " + (out ? "print" : "read") + " this kind of value.") + p("Check what is after each " + c(right) + ".");
    }
    if (thing) {
      var need = x.lib ? (/sort|min|max/.test(x.src) ? "<" : "==") : op || "==";
      return p("C++ does not know how to use " + c(need) + " with your type " + c(thing) + ".") +
        p("Compare or use one part of it, such as " + c("a.score " + need + " b.score") + ", or write " + c("operator" + need) + " for " + c(thing) + ".");
    }
    if (/const char\[/.test(a) && /const char\[/.test(b)) {
      return p(c("+") + " cannot join two pieces of text in quotes.") + p("Make the first one a " + c("std::string") + ": " + c("std::string(\"Hi \") + \"Sam\""));
    }
    if (/string|char/.test(a + b) && /int|double|float|long/.test(a.replace(/char/, "") + " " + b.replace(/char/, ""))) {
      if (op === "+" || op === "+=") {
        return p("This uses " + c("+") + " to join text and a number. C++ cannot do that.") +
          p("Turn the number into text first: " + c("text + std::to_string(5)"));
      }
      return p("This line mixes text and a number.") +
        p("Text can only be compared with text, such as " + c("name == \"5\"") + ". " + c("std::stoi(name)") + " turns text into a whole number.");
    }
    if (op === "%") { return p(c("%") + " (the remainder) only works with whole numbers.") + p("Use " + c("int") + " variables, or " + c("std::fmod(a, b)") + " for decimals."); }
    return p(c(op || "This operator") + " does not work between " + c(a) + " and " + c(b) + ".") + p("Check that both sides are the kind of value you expect.");
  }

  // A value of one type where another type is needed. to, from: the compiler's names for them
  function mismatch(x, to, from) {
    to = tidy(to).replace(/^const /, ""); from = tidy(from);
    var row = x.bare[x.n - 1] || "", q = quotes(x);
    if (q) { return q; }
    if (to === "bool" && /\b(if|while)\s*\(.*[^=!<>]=[^=]/.test(row)) { return equals(); }
    if (from === "void") { return p("This function gives nothing back, because it is " + c("void") + ". So there is no value to use.") + p("Change " + c("void") + " to a type such as " + c("int") + " and use " + c("return") + " inside the function."); }
    if (/\*/.test(to) && !/\*/.test(from)) { return p("A pointer stores an address (where a value is kept), not the value itself.") + p("Put " + c("&") + " before the name to get its address: " + c("int* p = &x;")); }
    var loop = /\bfor\s*\([^;]*?\b([A-Za-z_]\w*)\s*:\s*([A-Za-z_]\w*)/.exec(row);
    if (loop) { return p("The type of the loop variable " + c(loop[1]) + " does not match the items in " + c(loop[2]) + ".") + p("Let C++ choose the type: " + c("for (auto " + loop[1] + " : " + loop[2] + ") {")); }
    var num = /^(int|double|float|long|unsigned|short)/;
    if (to === "std::string") {
      return p("This puts a " + (from === "char" ? "single character" : num.test(from) ? "number" : c(from)) + " where text (" + c("std::string") + ") is needed.") +
        p(num.test(from) ? "Turn the number into text: " + c("std::to_string(5)") : "Text goes in double quotes: " + c("\"a\""));
    }
    if (to === "char" && /const char\[/.test(from)) { return p("A " + c("char") + " holds one character, and it uses single quotes.") + p("Write " + c("char letter = 'a';") + " or use " + c("std::string") + " for text."); }
    if (num.test(to) && /const char|string/.test(from)) {
      return p("This puts text where a number (" + c(to) + ") is needed.") +
        p(/char/.test(from) ? "Write a number without quotes, such as " + c("5") + ", or use " + c("std::string") + " to keep text." : "To turn text into a whole number, use " + c("std::stoi(text)") + ".");
    }
    if (num.test(to) && /\*/.test(from)) { return p("This puts an address where a number is needed.") + p(c("new") + " gives a pointer (an address). For an ordinary variable, write " + c("int x = 0;")); }
    return p("This line puts " + article(from) + " where " + article(to) + " is needed.") + p("The two types must match. Check the type of each variable on this line.");
  }

  function equals() {
    return p("A single " + c("=") + " stores a value. It does not compare.") + p("To ask whether two things are equal, use " + c("==") + ": " + c("if (x == 5) {"));
  }
  function constant(x, name) {
    var row = x.bare[x.n - 1] || "";
    if (/\b(if|while)\s*\([^=]*[^=!<>+\-*\/]=[^=]/.test(row)) { return equals(); }
    return p((name ? c(name) : "This value") + " is " + c("const") + ", so it can never be changed.") +
      p("If it needs to change, remove the word " + c("const") + " from the place where " + (name ? c(name) : "it") + " is made.");
  }

  function wrongCall(m, x) {
    var name = m[1], at = new RegExp("\\b" + name + "\\s*\\(").exec(x.now), given = at ? between(x.now, at.index + at[0].length - 1) : null;
    if (name === "getline") { return p(c("std::getline") + " needs two things: where to read from, and a " + c("std::string") + " to fill.") + p("Write " + c("std::getline(std::cin, name);")); }
    if (name === "max" || name === "min") { return p("The two values given to " + c("std::" + name) + " must be the same type.") + p("For example, use " + c("2.0") + " and " + c("1.5") + ", not " + c("2") + " and " + c("1.5") + "."); }
    var found = find(x.names, name).filter(function (d) { return d.kind === "function" && d.line !== x.n; });
    if (found.length === 1 && given) {
      var head = x.bare.slice(found[0].line - 1).join("\n"), params = between(head, head.indexOf("("));
      if (params && params.length === 1 && params[0] === "void") { params = []; }
      if (/\btemplate\b/.test((x.bare[found[0].line - 2] || "") + x.bare[found[0].line - 1])) {
        if (!given.length) { return p(c(name) + " is a template, and there are no values to work out the type from.") + p("Name the type yourself: " + c(name + "<int>()")); }
        return p(c(name) + " is a template: C++ must work out the type from the values you give it. Here it cannot.") +
          p("Give values of the same type, or name the type yourself: " + c(name + "<double>(...)"));
      }
      if (params) {
        var least = params.filter(function (s) { return s.indexOf("=") < 0; }).length;
        if (given.length < least || given.length > params.length) {
          return p("The function " + c(name) + " needs " + params.length + " value" + (params.length === 1 ? "" : "s") + ", but this line gives it " + given.length + ".") +
            p("Look at line " + found[0].line + ": " + c(short(x.lines[found[0].line - 1].replace(/\{.*$/, ""), 45)));
        }
        for (var i = 0; i < given.length; i++) {
          if (/^[^&]*&(?!&)/.test(params[i]) && !/\bconst\b/.test(params[i]) && /^\w+$/.test(given[i]) && new RegExp("\\bconst\\b[^;()]*\\b" + given[i] + "\\b\\s*[=;{]").test(x.all)) {
            return p(c(given[i]) + " is " + c("const") + ", but " + c(name) + " takes a reference " + c("&") + " that lets it change the value.") + p("If " + c(name) + " changes nothing, add " + c("const") + " before the type in its brackets.");
          }
          if (/^[^&]*&(?!&)/.test(params[i]) && !/\bconst\b/.test(params[i]) && /^(-?\d|"|')/.test(given[i])) {
            return p("The function " + c(name) + " takes a reference " + c("&") + ", so it may change the value. It needs a variable, not " + c(short(x.src.slice(at.index + at[0].length).split(/[,)]/)[i] || given[i], 20)) + ".") +
              p("Put the value in a variable first, then pass the variable.");
          }
        }
      }
      return p("The values given to " + c(name) + " are not the types it needs.") + p("Look at line " + found[0].line + ": " + c(short(x.lines[found[0].line - 1].replace(/\{.*$/, ""), 45)));
    }
    return p("No version of " + c(name) + " takes these values.") + p("Check how many values are in the brackets, and the type of each one.");
  }

  // [pattern in the compiler's message, function (match, context) -> HTML, { line, html } or null to try the next row]
  var ERRORS = [
    [/^'([^']+)' file not found/, function (m, x) {
      var name = m[1].replace(/\.(h|hpp)$/, "").toLowerCase(), guess = HEADER_NAMES.indexOf(name) >= 0 ? name : closest(name, HEADER_NAMES);
      return p("There is no header called " + c(m[1]) + ". A header is a file that " + c("#include") + " brings into your program.") +
        p(guess ? "Write " + c("#include <" + guess + ">") + " instead." : "Check the spelling, for example " + c("#include <iostream>") + ".");
    }],
    [/invalid preprocessing directive/, function () { return p("The word after " + c("#") + " is not spelled correctly.") + p("Write it like this: " + c("#include <iostream>")); }],
    [/unterminated \/\* comment/, function () { return p("A comment starts with " + c("/*") + " here, but it is never closed.") + p("Add " + c("*/") + " where the comment should end."); }],
    [/unexpected character <U\+20[12]|<U\+201|not allowed in an identifier|unexpected character/, function (m, x) {
      return /[\u2018\u2019\u201c\u201d]/.test(x.src) ? p("This line has curly quotes, often from copying out of a document.") + p("Delete them and type straight quotes: " + c("\"Hi\""))
        : p("This line has a character that C++ cannot use.") + p("Delete it and type it again with the keyboard.");
    }],
    [/invalid digit '\d' in octal constant/, function () { return p("C++ reads a whole number that starts with " + c("0") + " in a different way (base 8), so this number is not allowed.") + p("Write " + c("9") + ", not " + c("09") + "."); }],
    [/function definition is not allowed here/, function (m, x) {
      if (x.b.unclosed.length) {
        return p("A new function starts here, but the one above it is not finished.") + p("Add the missing " + c("}") + " before this line.");
      }
      return p("A function cannot be written inside another function.") + p("Move it out, above " + c("int main()") + ".");
    }],
    [/^expected '\}'|^expected '\}' /, function (m, x) { return missingBrace(x); }],
    [/unexpected ';' before '\}'/, function (m, x) { return p("A " + c("}") + " is missing in the list of values on this line.") + p("Close the list before the semicolon: " + c("{1, 2, 3};")); }],
    [/extraneous closing brace/, function () { return p("There is one " + c("}") + " too many, or a " + c("{") + " is missing higher up.") + p("Each " + c("{") + " needs exactly one " + c("}") + "."); }],
    [/expected function body after function declarator/, function (m, x) {
      var k = x.n - 1;
      while (k > 1 && !x.bare[k - 1].trim()) { k--; }
      if (/\)\s*(const)?\s*$/.test(x.bare[k - 1] || "")) {
        return { line: k, html: p("A " + c("{") + " is missing after the first line of the function.") + p("Write " + c(short(x.lines[k - 1], 35) + " {") + " and end the function with " + c("}") + ".") };
      }
      return null;
    }],
    [/^expected '\(' after '(\w+)'/, function (m, x) {
      var word = m[1], at = x.now.lastIndexOf(word), cond = at < 0 ? "" : x.now.slice(at + word.length).split(/[{:]/)[0].trim();
      if (word === "for") { return p("A " + c("for") + " loop needs round brackets with three parts.") + p("Write " + c("for (int i = 0; i < 5; i++) {")); }
      return p("The condition after " + c(word) + " must be inside round brackets " + c("( )") + ".") +
        p("Write " + c(word + " (" + (cond && cond.charAt(0) !== "(" ? short(cond, 22).replace(/\)+$/, "") : "x > 0") + ") {") + (/:\s*$/.test(x.now) ? " and no colon at the end." : ""));
    }],
    [/^expected '\)'/, function (m, x) {
      if (/\b\w+\s*\(\s*\d+\s+\d/.test(x.bare[x.n - 1] || "")) { return p("A comma is missing between the values in the brackets.") + p("Write " + c("add(1, 2)") + ", not " + c("add(1 2)") + "."); }
      return quotes(x) || p("A closing round bracket " + c(")") + " is missing on this line.") + p("Count the brackets: every " + c("(") + " needs its own " + c(")") + ".");
    }],
    [/^extraneous '\)'/, function () { return p("There is one " + c(")") + " too many on this line.") + p("Count the brackets: every " + c(")") + " needs a " + c("(") + " before it."); }],
    [/^expected '\]'/, function () { return p("A closing square bracket " + c("]") + " is missing on this line.") + p("Write the position like this: " + c("numbers[0]")); }],
    [/^expected '>'/, function (m, x) {
      return /#\s*include/.test(x.src) ? p("The " + c(">") + " is missing after the header name.") + p("Write it like this: " + c("#include <iostream>"))
        : p("A " + c(">") + " is missing on this line.") + p("Close it after the type: " + c("std::vector<int> numbers;"));
    }],
    [/^expected ';'/, function (m, x) { return quotes(x) || semicolon(x); }],
    [/'break' statement not in|'continue' statement not in/, function (m) {
      var word = /break/.test(m[0]) ? "break" : "continue";
      return p(c(word) + " only works inside a loop" + (word === "break" ? " or a " + c("switch") : "") + ".") + p("Move it inside the " + c("{ }") + " of a loop, or remove it.");
    }],
    [/duplicate case value '?([^']*)'?/, function (m) { return p("Two " + c("case") + " lines in this " + c("switch") + " have the same value.") + p("Give each " + c("case") + " a different value, or delete one."); }],
    [/cannot jump from switch statement/, function () { return p("A variable is made inside one " + c("case") + " without its own brackets.") + p("Put " + c("{ }") + " round that case:<br>" + c("case 1: {") + "<br>" + c("  int y = 2;") + "<br>" + c("  break;") + "<br>" + c("}")); }],
    [/case value is not a constant expression/, function () { return p("A " + c("case") + " needs a fixed value, such as " + c("case 5:") + " or " + c("case 'a':") + ". It cannot use a variable or a test.") + p("For other tests, use " + c("if") + " and " + c("else if") + "."); }],
    [/statement requires expression of integer type|is not implicitly convertible to 'int'/, function (m, x) {
      return p(c("switch") + " only works with whole numbers, single characters and " + c("enum") + " values. It cannot test text.") + p("For text, use " + c("if (name == \"Ana\") {") + " and " + c("else if") + ".");
    }],
    [/^(?:use of undeclared identifier|no template named) '([^']+)'(?:; did you mean '([^']+)'\?)?/, function (m, x) {
      if (x.b.depth[x.n - 1] === 0 && x.b.extra) { return outside(x); }
      return undeclared(x, m);
    }],
    [/^unknown type name '([^']+)'(?:; did you mean '([^']+)'\?)?/, function (m, x) {
      if (m[2] === "std::" + m[1]) { return needStd(x, m[1]); }
      return unknownType(x, m[1]);
    }],
    [/^no (?:member|type|template) named '([^']+)' in (namespace 'std'|'[^']+')(?:; did you mean (?:simply )?'([^']+)')?/, function (m, x) {
      return noMember(x, [m[0], m[1], /^namespace/.test(m[2]) ? m[2] : tidy(m[2]).replace(/^'|'$/g, ""), m[3]]);
    }],
    [/implicit instantiation of undefined template 'std::(?:basic_)?(\w+)/, function (m) {
      var name = m[1], header = WHERE[name] ? WHERE[name][0] : name;
      return p("The program only partly knows " + c("std::" + name) + ". A line is missing at the top.") + p(addInclude(header));
    }],
    [/deduction of template arguments of 'std::(\w+)'/, function (m) { return p(c("std::" + m[1]) + " needs to know the type of the things it holds.") + p("Write the type in angle brackets: " + c("std::" + m[1] + "<int> items;")); }],
    [/member reference type '(.+)' is a pointer/, function () { return p("This is a pointer (it stores the address of something). With a pointer, use " + c("->") + " instead of a dot.") + p("For example: " + c("p->name")); }],
    [/member reference type '(.+)' is not a pointer/, function () { return p(c("->") + " is only for pointers (things that store an address). This is not one.") + p("Use a dot instead: " + c("player.name")); }],
    [/member reference base type '(.+)' is not a structure or union/, function (m) {
      var t = tidy(m[1]);
      if (/\[\d*\]/.test(t)) { return p("A plain array has no functions, so you cannot put a dot after its name.") + p("For its length, use " + c("std::size(numbers)") + ", or use a " + c("std::vector") + " instead."); }
      return p("This is " + article(t) + ", a simple value. It has no parts or functions to use with a dot.") + p("Check the name before the dot.");
    }],
    [/reference to non-static member function must be called/, function (m, x) {
      var name = (/^(\w+)/.exec(x.now.slice(x.col - 1).replace(/^[\w\s]*(\.|->)/, "")) || /\.(\w+)/.exec(x.src) || [])[1] || "size";
      return p("To use a function, you need round brackets after its name, even with nothing inside.") + p("Write " + c(name + "()") + ", not " + c(name) + ".");
    }],
    [/reference to overloaded function could not be resolved/, function (m, x) {
      if (/cout\b.*>>/.test(x.src)) { return p("The arrows point the wrong way for " + c("std::cout") + ".") + p("Every arrow on this line must be " + c("<<") + "."); }
      if (/std::end\b(?!\s*\()/.test(x.src)) { return p(c("std::end") + " is something else. The new line word is " + c("std::endl") + ", with an " + c("l") + " at the end.") + p("Write " + c("<< std::endl;")); }
      return p("A function name on this line has no round brackets after it, or the wrong thing follows it.") + p("Check for a missing " + c("()") + " or a missing " + c("<<") + ".");
    }],
    [/invalid operands to binary expression \('([^']+)'(?: \(aka '[^']*'\))? and '([^']+)'/, function (m, x) { return operands(x, m); }],
    [/comparison between pointer and integer/, function () { return p("This compares text in quotes with a number.") + p("Compare a number with a number, or text with a " + c("std::string") + ": " + c("name == \"5\"")); }],
    [/cannot assign to variable '([^']+)' with const-qualified/, function (m, x) { return constant(x, m[1]); }],
    [/cannot assign to non-static data member within const member function '([^']+)'/, function (m) {
      return p("The function " + c(m[1]) + " is marked " + c("const") + ", which is a promise not to change anything in the object.") + p("Remove " + c("const") + " after its brackets, or do not change the value here.");
    }],
    [/'this' argument to member function '([^']+)' has type 'const/, function (m) {
      return p("This object is " + c("const") + " (it must not change), but " + c(m[1]) + " is not marked as safe for that.") + p("If " + c(m[1]) + " changes nothing, write " + c("const") + " after its brackets: " + c("void " + m[1] + "() const {"));
    }],
    [/cannot assign to|drops 'const' qualifier|read-only variable/, function (m, x) { return constant(x, ""); }],
    [/no viable overloaded '='|no matching member function for call to '(\w+)'/, function (m, x) {
      var obj = (/([A-Za-z_]\w*)\s*(?:\[[^\]]*\])?\s*(?:\.\s*\w+\s*\(|=)/.exec(x.bare[x.n - 1] || "") || [])[1];
      if (obj && new RegExp("\\bconst\\b[^;()]*[\\s&*>]" + obj + "\\b").test(x.all)) { return constant(x, obj); }
      return p("This value is the wrong type to go here.") + p("Check what kind of value " + (obj ? c(obj) + " holds" : "this holds") + ". A list of " + c("int") + " cannot take text, for example.");
    }],
    [/array type '.+' is not assignable/, function () { return p("You cannot give a whole array new values with " + c("=") + " after it is made.") + p("Set one item at a time, " + c("a[0] = 1;") + ", or use " + c("std::vector") + "."); }],
    [/expression is not assignable/, function (m, x) {
      if (/\b(if|while)\s*\(/.test(x.src)) { return equals(); }
      var row = x.bare[x.n - 1] || "";
      if (row.split("[").length > row.split("]").length) { return p("A closing square bracket " + c("]") + " is missing on this line.") + p("Write the position like this: " + c("numbers[0] = 5;")); }
      return p("The left side of " + c("=") + " must be a variable that can store something.") + p("Write the variable first: " + c("total = a + b;") + " To compare two values, use " + c("==") + ".");
    }],
    [/no viable conversion from returned value of type '([^']+)'(?: \(aka '[^']*'\))? to function return type '([^']+)'/, function (m, x) { return returnType(x, m[2], m[1]); }],
    [/cannot initialize return object of type '([^']+)'(?: \(aka '[^']*'\))? with an \w+ of type '([^']+)'/, function (m, x) { return returnType(x, m[1], m[2]); }],
    [/no viable conversion from '([^']+)'(?: \(aka '[^']*'\))? to '([^']+)'/, function (m, x) { return mismatch(x, m[2], m[1]); }],
    [/cannot initialize a (?:variable|parameter) of type '([^']+)'(?: \(aka '[^']*'\))? with an \w+ of type '([^']+)'/, function (m, x) {
      if (/setw|setprecision|getw/.test(x.src) && /FILE/.test(m[1])) { return p("The program does not know " + c("std::setw") + " or a similar word yet.") + p(addInclude("iomanip")); }
      return mismatch(x, m[1], m[2]);
    }],
    [/assigning to '([^']+)'(?: \(aka '[^']*'\))? from incompatible type '([^']+)'/, function (m, x) { return mismatch(x, m[1], m[2]); }],
    [/non-void function '([^']+)' should return a value/, function (m) { return p("The function " + c(m[1]) + " must give a value back, so " + c("return") + " on its own is not enough.") + p("Write a value after it, such as " + c("return 0;")); }],
    [/void function '([^']+)' should not return a value/, function (m) {
      return p("The function " + c(m[1]) + " is " + c("void") + ", which means it gives nothing back.") + p("Use " + c("return;") + " on its own, or change " + c("void") + " to the type of the value.");
    }],
    [/^no matching function for call to '([^']+)'/, wrongCall],
    [/no matching constructor for initialization of '([^']+)'/, function (m, x) {
      var t = tidy(m[1]), struct = !new RegExp("\\b" + t + "\\s*\\(").test(x.all);
      if (struct) { return p(c(t) + " has no constructor (a function that sets up a new object) for round brackets.") + p("Give its values in curly brackets, in order: " + c(short(t, 15) + " item{5};")); }
      return p("A constructor is the function that sets up a new object. The one for " + c(t) + " does not match the values given here.") +
        p("Give it the values it asks for, such as " + c(short(t, 15) + " item(5);") + " Look for " + c(t + "(") + " inside " + c(t) + ".");
    }],
    [/implicitly-deleted default constructor of '([^']+)'/, function (m) {
      return p(c(tidy(m[1])) + " cannot be made empty, because something inside it must be given a value (such as a " + c("const") + " or a reference).") + p("Give the value when you make it: " + c(short(tidy(m[1]), 15) + " item{5};"));
    }],
    [/implicitly-deleted copy constructor of '(?:std::)?unique_ptr/, function () { return p("A " + c("std::unique_ptr") + " has only one owner, so it cannot be copied.") + p("Hand it over with " + c("std::move(p)") + ". After that, " + c("p") + " is empty."); }],
    [/(?:variable type|object of abstract class type) '([^']+)'/, function (m, x) {
      var f = /virtual\s+[^;{]*?\b(\w+)\s*\([^;{]*\)[^;{]*=\s*0/.exec(x.all);
      return p(c(tidy(m[1])) + " is abstract: it has a function with no code (marked " + c("= 0") + "), so no object of it can be made.") +
        p("Make a class based on it that writes " + (f ? c(f[1] + "()") : "every such function") + ", and create that instead.");
    }],
    [/marked 'override'|does not override/, function (m, x) {
      return p(c("override") + " says this function replaces a " + c("virtual") + " one in the base class (the class it is built on). There is no such match.") +
        p("In the base class, mark the function " + c("virtual") + ". The name and the brackets must be the same in both.");
    }],
    [/'([^']+)' is a (private|protected) member of '([^']+)'/, function (m) {
      return p(c(m[1]) + " is " + m[2] + " in " + c(m[3]) + ", so code outside the class cannot use it.") +
        p("Put it under " + c("public:") + " in the class, or use a public function that does the job.");
    }],
    [/calling a (private|protected) constructor of class '([^']+)'/, function (m) { return p("The constructor of " + c(m[2]) + " (the function that sets up a new object) is " + m[1] + ".") + p("Put " + c("public:") + " above it in the class."); }],
    [/variable '([^']+)' cannot be implicitly captured/, function (m) { return p("A lambda (a function without a name) can only use " + c(m[1]) + " if you list it in the square brackets.") + p("Write " + c("[" + m[1] + "]") + " instead of " + c("[]") + "."); }],
    [/^redefinition of '([^']+)'|duplicate member '([^']+)'/, function (m, x) {
      var name = m[1] || m[2], first = find(x.names, name)[0];
      if (/^\s*for\s*\(.*,.*</.test(x.src)) { return semicolon({ bare: x.bare, n: x.n, src: x.src, msg: "'for'" }); }
      var made = p(c(name) + " has already been made" + (first && first.line < x.n ? " on line " + first.line : "") + ".");
      if (first && first.kind !== "variable") { return made + p("Two things cannot share this name like that. Delete one, or give one of them a different name."); }
      return made +
        p("To change its value, write it without a type: " + c(short(name, 20) + " = 5;") + " Or choose a different name.");
    }],
    [/differ only in their return type/, function () { return p("Two functions have the same name and the same values in the brackets, but give back different types.") + p("Give one of them a different name."); }],
    [/cannot be narrowed|narrowing/, function () { return p("Curly brackets " + c("{ }") + " do not let a value lose part of itself, such as the part after a decimal point.") + p("Use " + c("double") + " to keep it, or write " + c("static_cast<int>(x)") + " to cut it off on purpose."); }],
    [/invalid range expression of type '([^']+)'/, function (m) { return p(c("for (... : ...)") + " goes through the items of a list. " + c(tidy(m[1])) + " is not a list.") + p("To count up to a number, write " + c("for (int i = 0; i < n; i++)")); }],
    [/cannot build range expression with array function parameter/, function () { return p("Inside a function, an array sent to it no longer knows its length, so this loop cannot work.") + p("Use a " + c("std::vector") + " for the parameter instead."); }],
    [/range-based for loop requires type/, function () { return p("The loop variable needs a type.") + p("Write " + c("for (auto item : list) {")); }],
    [/excess elements in \w+ initializer/, function () { return p("There are more values in the curly brackets than there is room for.") + p("Make the size bigger, or leave it empty: " + c("int a[] = {1, 2, 3};")); }],
    [/needs an explicit size or an initializer/, function () { return p("C++ needs to know how big this array is.") + p("Give a size, " + c("int a[5];") + ", or give the values: " + c("int a[] = {1, 2};")); }],
    [/variable length array/, function () { return p("The size of this array must be a fixed number that is known before the program runs.") + p("Use " + c("std::vector<int> a(n);") + " when the size is in a variable."); }],
    [/declaration of reference variable '([^']+)' requires/, function (m) { return p("A reference " + c("&") + " is another name for a variable, so it must be told which one.") + p("Write " + c("int& " + m[1] + " = score;")); }],
    [/variable '([^']+)' with deduced type 'auto' requires|default initialization of an object of const type/, function () {
      return p("This variable needs a value when it is made.") + p("Give it one, for example " + c("auto n = 0;") + " or " + c("const int max = 10;"));
    }],
    [/subscripted value is not an array/, function () { return p("Square brackets " + c("[ ]") + " pick one item from a list, array or text. This is not one of those.") + p("Check the name before " + c("[") + "."); }],
    [/called object type '([^']+)' is not a function/, function (m) { return p("Round brackets come after a function name. The thing here is " + article(tidy(m[1])) + ", not a function.") + p("Check for a missing " + c("*") + ", or a variable with the same name as a function."); }],
    [/indirection requires pointer operand/, function () { return p("A " + c("*") + " before a name means \"the value at this address\". It only works on a pointer (a variable that stores an address).") + p("Remove the " + c("*") + " here."); }],
    [/cannot use dot operator on a type|is not a class, namespace, or enumeration/, function (m) {
      return /dot/.test(m[0]) ? p("This puts a dot after the name of a type. Make an object first.") + p("For example: " + c("Player p;") + " then " + c("p.score = 1;"))
        : p(c("::") + " comes after the name of a class or namespace. For an object, use a dot.") + p("Write " + c("p.score") + ", not " + c("p::score") + ".");
    }],
    [/anonymous (class|struct) must be a definition|declaration does not declare anything/, function () { return keywordName(); }],
    [/'main' must return 'int'/, function () { return p(c("main") + " must be written with " + c("int") + " in front of it.") + p("Write " + c("int main() {")); }],
    [/main cannot be declared as a variable/, function () { return p("The round brackets after " + c("main") + " are missing.") + p("Write " + c("int main() {")); }],
    [/empty character constant/, function () { return p("There is nothing between the single quotes.") + p("A " + c("char") + " needs one character, such as " + c("' '") + " for a space. For empty text, use " + c("\"\"") + "."); }],
    [/^expected expression|^expected statement/, function (m, x) {
      var row = x.bare[x.n - 1] || "", q = quotes(x);
      if (q) { return q; }
      if (/^\s*\}?\s*else\b/.test(row)) { return elseAlone(x); }
      if (/=>|=</.test(row)) { return p("The symbols are the wrong way round.") + p("Write " + c(">=") + " for \"at least\" and " + c("<=") + " for \"at most\"."); }
      if (/''/.test(row)) { return p("There is nothing between the single quotes.") + p("For empty text, use " + c("\"\"") + "."); }
      if (/else\s+if[^{]*$|\bif\s*\([^)]*$/.test(row)) { return p("A closing bracket " + c(")") + " is missing on this line."); }
      return p("Something is missing on this line. There is a symbol with nothing after it, or an extra one.") + p("Check this line and the line above for a missing value or bracket.");
    }],
    [/^expected unqualified-id|a type specifier is required/, function (m, x) {
      var row = x.bare[x.n - 1] || "", prev = x.bare[x.n - 2] || "";
      if (/\b(int|double|char|bool|float|std::string)\s+\d/.test(row)) { return p("A name cannot start with a number.") + p("Write " + c("x2") + " instead of " + c("2x") + "."); }
      if (/\b(int|double|char|bool|float|std::string)\s+(new|delete|class|this|default|case|switch|for|if|while|return|operator|int|double)\b/.test(row)) { return keywordName(); }
      if (/\)\s*;\s*\{?\s*$/.test(row) && /\{\s*$/.test(row) || (/^\s*\{/.test(row) && /\)\s*;\s*$/.test(prev))) {
        return p("There is a semicolon between the first line of the function and its " + c("{") + ".") + p("Remove it: " + c("int add(int a) {"));
      }
      if (x.b.depth[x.n - 1] === 0) { return outside(x); }
      return null;
    }]
  ];
  function keywordName() { return p("One of the names here is a word that C++ already uses, such as " + c("class") + " or " + c("new") + ".") + p("Choose a different name."); }
  function returnType(x, to, from) {
    return p("This " + c("return") + " gives back " + (/const char\[/.test(from) ? "a piece of text" : "a value of type " + c(tidy(from))) + ", but the function says it gives back " + c(tidy(to)) + ".") +
      p("Change the value, or change the type written before the function name.");
  }
  function missingBrace(x) {
    var n = x.b.wrong || x.b.unclosed[x.b.unclosed.length - 1];
    if (!n) { return p("A closing bracket " + c("}") + " is missing.") + p("Every " + c("{") + " needs its own " + c("}") + "."); }
    return { line: n, html: p("A " + c("}") + " is missing. It seems to belong to the " + c("{") + " on line " + n + ".") +
      p("Count the brackets: every " + c("{") + " needs its own " + c("}") + ". Lining them up helps you to see which one is missing.") };
  }
  function elseAlone(x) {
    var k = x.n - 1, row = x.bare[x.n - 1];
    while (k > 0 && !/\bif\b/.test(x.bare[k - 1])) { k--; }
    var head = k ? x.bare[k - 1] : "";
    if (/\bif\s*\(.*\)\s*;/.test(head)) {
      return { line: k, html: p("There is a semicolon straight after " + c("if (...)") + " on line " + k + ". That ends the " + c("if") + " at once, so the " + c("else") + " is left on its own.") + p("Remove that " + c(";") + ".") };
    }
    if (k && !/\{/.test(head) && !/^\s*\}/.test(row)) {
      return p("This " + c("else") + " has no " + c("if") + " to belong to. Without " + c("{ }") + ", an " + c("if") + " controls only one line.") + p("Put " + c("{") + " after the condition and " + c("}") + " before " + c("else") + ".");
    }
    return p("This " + c("else") + " does not come straight after an " + c("if") + " block.") + p("Write it like this: " + c("} else {") + " right after the " + c("if") + " block.");
  }

  function linkError(x, message) {
    var m = /undefined symbol: (?:[\w:<>]+ )?(~?[\w:]+)(\()?/.exec(message);
    if (!m) { return { line: 0, html: p("The program could not be put together. Something is named but never written.") + p("Check that every function you declare also has its code in " + c("{ }") + ".") }; }
    var name = m[1], parts = name.split("::"), last = parts[parts.length - 1];
    if (name === "main") {
      var wrong = lineOf(x, /\b[Mm][Aa][Ii][Nn]\s*\(/);
      return { line: wrong, html: p("Every program needs a function called " + c("main") + ". It is where the program starts.") +
        p(wrong ? "Capital letters matter. Write " + c("int main()") + " in small letters." : "Add " + c("int main() {") + " and end it with " + c("}") + ".") };
    }
    if (!m[2] && parts.length > 1) {
      return { line: lineOf(x, new RegExp("\\bstatic\\b.*\\b" + last + "\\b")), html: p("The " + c("static") + " member " + c(name) + " is announced in the class but never made.") +
        p("Write " + c("inline static") + " inside the class, with a value: " + c("inline static int " + last + " = 0;")) };
    }
    return { line: lineOf(x, new RegExp("\\b" + last + "\\s*\\(")), html: p("The function " + c(name + "()") + " is announced, but its code is never written.") +
      p("Add its body in " + c("{ }") + ". Check that the name and the values in the brackets match exactly.") };
  }

  function forCompile(result, code) {
    var messages = result && result.messages || [];
    var errors = messages.filter(function (m) { return m.level === "error"; });
    if (!errors.length) {
      return result && result.ok === false ? { line: 0, text: "The program could not be made.", html: p("Something went wrong while making the program. Read the messages above."), more: 0 } : null;
    }
    var e = errors[0], x = read(code), n = e.line > 0 && e.line <= x.lines.length ? e.line : 0, message = tidy(e.text), out = null;
    x.n = n; x.col = e.column; x.lib = e.library; x.msg = message;
    x.inc = included(x); x.b = braces(x); x.names = names(x);
    x.src = x.lines[n - 1] || ""; x.now = x.text[n - 1] || "";
    x.warns = messages.filter(function (m) { return m.level === "warning"; });
    if (e.link) { out = linkError(x, message); }
    for (var i = 0; !out && i < ERRORS.length; i++) {
      var m = ERRORS[i][0].exec(message);
      if (m) { out = ERRORS[i][1](m, x); }
    }
    if (!out) {
      out = quotes(x) || p(n ? "Line " + n + " is not written in a way that C++ understands." : "Part of this program is not written in a way that C++ understands.") +
        p("Check the spelling, brackets, quotes and semicolons" + (n ? " on this line and the line above it." : "."));
    }
    if (typeof out === "string") { out = { line: n, html: out }; }
    return { line: out.line, text: message, html: out.html, more: errors.length - 1 };
  }

  /* ---------- 6. Compiler warnings worth showing ---------- */
  var WARNINGS = [
    [/variable '([^']+)' is (?:used )?uninitialized|field '([^']+)' is uninitialized/, function (m) { var v = m[1] || m[2]; return p(c(v) + " may be used before it has a value, so it can hold anything. Give it a value when you make it, for example " + c(short(v, 20) + " = 0") + "."); }],
    [/result of an assignment as a condition/, function () { return p("A single " + c("=") + " stores a value instead of comparing. To compare, use " + c("==") + ": " + c("if (x == 5)")); }],
    [/(if statement|for loop|while loop) has empty body/, function (m) { return p("The semicolon " + c(";") + " straight after the brackets ends the " + c(m[1].split(" ")[0]) + " at once, so the lines below do not belong to it. Remove it."); }],
    [/equality comparison result unused/, function () { return p("This line only compares two values and then forgets the answer. To store a value, use one " + c("=") + ": " + c("x = 5;")); }],
    [/(?:relational|inequality) comparison result unused|expression result unused/, function () { return p("Part of this line works something out and then throws the answer away. Check for a missing " + c("=") + " or " + c("<<") + ", or a comma that should be " + c("&&") + "."); }],
    [/adding '[^']+' to a string/, function () { return p(c("+") + " does not join a number or a letter to text in quotes. It skips along the text instead. Use " + c("<<") + " to print them one after the other, or " + c("std::to_string") + "."); }],
    [/multi-character character constant/, function () { return p("Single quotes are for one character only. For text, use double quotes: " + c("\"hello\"")); }],
    [/does not return a value/, function () { return p("This function promises to give back a value, but it can reach the end without " + c("return") + ". Add a " + c("return") + " for every path."); }],
    [/'&&' within '\|\|'/, function () { return p("This mixes " + c("&&") + " and " + c("||") + ". C++ does " + c("&&") + " first. Add round brackets to show what you mean: " + c("(a && b) || c")); }],
    [/use of logical '(?:&&|\|\|)' with constant/, function () { return p("One side of " + c("&&") + " or " + c("||") + " is a fixed value. Each side needs a full test: " + c("x == 1 || x == 2")); }],
    [/comparison .*is always (true|false)|comparisons always evaluate to (true|false)/, function (m) { return p("This test is always " + (m[1] || m[2]) + ", whatever the values are. Check the numbers and symbols in it."); }],
    [/logical not is only applied to the left/, function () { return p(c("!") + " only applies to the first value here. Use " + c("x != 2") + ", or put brackets round the whole test."); }],
    [/comparison against a string literal|result of comparison against/, function () { return p("This compares addresses, not the letters. Use " + c("std::string") + " to compare text."); }],
    [/implicit conversion from '(?:double|float)' to '([^']+)'/, function (m) { return p("A decimal number is being put into " + c(m[1]) + ", so the part after the point is lost. Use " + c("double") + " to keep it."); }],
    [/reference to stack memory|address of stack memory/, function () { return p("This gives back the address of a variable that stops existing when the function ends. Return the value itself instead."); }],
    [/will be initialized after field/, function () { return p("The values after the " + c(":") + " are set in the order the members are written in the class, not the order here. Use the same order in both places."); }],
    [/assigning value of variable of type '[^']+' to itself/, function () { return p("This puts a variable into itself, so nothing changes. In a class, write " + c("this->age = age;") + " or use a different name."); }],
    [/empty parentheses interpreted as a function/, function () { return p("The empty " + c("()") + " makes this announce a function, not an object. Remove the brackets."); }],
    [/has lower precedence than/, function () { return p("C++ does these operators in a different order from the one you may expect. Put round brackets round the part to do first."); }],
    [/array index -?\d+ is (?:past the end|before the beginning)/, function () { return p("This position is not in the array. Positions start at " + c("0") + ", so an array of 3 has 0, 1 and 2."); }],
    [/(?:division|remainder) by zero is undefined/, function () { return p("This divides by zero, which has no answer."); }],
    [/overflow in expression/, function () { return p("This number is too big for the type. Use " + c("long long") + " for very large whole numbers."); }],
    [/'delete' applied to a pointer that was allocated with 'new\[\]'/, function () { return p("Memory made with " + c("new[]") + " must be freed with " + c("delete[]") + "."); }],
    [/misleading indentation/, function () { return p("This line is pushed in as if it belongs to the " + c("if") + " or loop above, but it does not. Use " + c("{ }") + " round all the lines that belong together."); }],
    [/ignoring return value of function declared with 'nodiscard'/, function (m, row) {
      return /\.empty\s*\(\s*\)\s*;/.test(row) ? p(c(".empty()") + " only asks whether something is empty. To empty it, use " + c(".clear()") + ".")
        : p("This line gets an answer from a function and then does nothing with it. Store it in a variable or print it.");
    }],
    [/variable length arrays/, function () { return p("An array size should be a fixed number. This may work here but not elsewhere. Use " + c("std::vector") + " instead."); }]
  ];

  function warnings(result, code) {
    var x = read(code), out = [], done = {};
    function add(line, text, html) { if (!done[line]) { done[line] = true; out.push({ line: line, text: text, html: html }); } }
    (result && result.messages || []).forEach(function (w) {
      if (w.level !== "warning" || w.library) { return; }
      for (var i = 0; i < WARNINGS.length; i++) {
        var m = WARNINGS[i][0].exec(w.text);
        if (m) { add(w.line, tidy(w.text), WARNINGS[i][1](m, x.text[w.line - 1] || "")); return; }
      }
    });
    x.text.forEach(function (row, i) {   // c == 'y' || 'Y' is always true, and the compiler says nothing
      var lit = "('(?:\\\\.|[^'\\\\])'|\"[^\"]*\"|-?[1-9]\\d*)", m = new RegExp("==\\s*" + lit + "\\s*\\|\\|\\s*" + lit + "\\s*(?=\\)|\\|\\|)").exec(row);
      if (m && /\b(if|while)\b/.test(row)) {
        add(i + 1, "This test is always true.", p("This test is always true, because " + c(short(m[2], 12)) + " on its own counts as true. Say what to compare each time: " + c("x == " + short(m[1], 8) + " || x == " + short(m[2], 8))));
      }
    });
    missingIncludes(code).forEach(function (u) {
      out.push({ line: u.line, text: "Missing #include <" + u.header + ">",
        html: p("This line uses " + c(u.name) + ". " + addInclude(u.header) + " Without it, the program may not work on another computer.") });
    });
    return out.sort(function (a, b) { return a.line - b.line; }).slice(0, 5);
  }

  /* ---------- 7. Crashes ---------- */
  // "St13runtime_error" -> "std::runtime_error", "5Empty" -> "Empty", "N1a4OopsE" -> "a::Oops"
  function typeName(raw) {
    var simple = { d: "double", f: "float", c: "char", b: "bool", l: "long", j: "unsigned int", x: "long long" };
    if (simple[raw]) { return simple[raw]; }
    if (/basic_string/.test(raw)) { return "std::string"; }
    var std = /^St/.test(raw), s = raw.replace(/^St/, "").replace(/^N/, ""), parts = [], m;
    while ((m = /^(\d+)/.exec(s))) {
      parts.push(s.substr(m[1].length, +m[1]));
      s = s.slice(m[1].length + +m[1]);
    }
    return parts.length ? (std ? "std::" : "") + parts.join("::") : "";
  }

  // [pattern in the C++ library's own check, what went wrong, what to do]
  var LIBRARY = [
    [/vector\[\] index out of bounds|array<T, N>|deque::operator\[\] index/, "This program asked for a position that is not in the list.", function () { return "Positions start at " + c("0") + ", so a list of 3 items has 0, 1 and 2. Check the position is less than " + c(".size()") + "."; }],
    [/string index out of bounds/, "This program asked for a letter position that is not in the text.", function () { return "Positions start at " + c("0") + ". Check the position is less than " + c(".size()") + "."; }],
    [/erase\(iterator/, "This program tried to remove an item that is not there, using " + "<code>erase</code>.", function () { return "Check that the item exists first. " + c("v.end()") + " is the place after the last item, not an item."; }],
    [/optional operator/, "This program read a " + "<code>std::optional</code>" + " that holds no value.", function () { return "Test it first: " + c("if (answer) {") + " then use " + c("*answer") + "."; }],
    [/Bad bounds passed to std::clamp/, "<code>std::clamp</code> was given a low limit that is above the high limit.", function () { return "The order is value, low, high: " + c("std::clamp(x, 1, 10)"); }],
    [/detected nullptr/, "This program tried to make text from an empty pointer (" + "<code>nullptr</code>" + ", a pointer that points at nothing).", function () { return "Give the pointer some text first, or use an empty " + c("std::string") + "."; }],
    [/(front|back|pop_front|pop_back)\b.*empty|string is (?:already )?empty/, "", null]
  ];

  function library(crash, x) {
    var message = (/failed: ([\s\S]*?)\s*$/.exec(crash.text) || ["", crash.text])[1];
    for (var i = 0; i < LIBRARY.length; i++) {
      var m = LIBRARY[i][0].exec(message);
      if (!m) { continue; }
      if (LIBRARY[i][2]) { return { text: message, html: p(LIBRARY[i][1]) + p(LIBRARY[i][2]()) }; }
      var what = (/\b(pop_front|pop_back|front|back)\b/.exec(message) || ["back"])[0], html;
      var adapter = /\b(std::)?(stack|queue|priority_queue)\s*</.exec(x.all);
      if (adapter) {
        var type = adapter[2];
        return { text: message, html: p("This program used an empty " + c("std::" + type) + ", perhaps with " + c("top()") + ", " + c("front()") + " or " + c("pop()") + ".") +
          p("Check it first: " + c("if (!items.empty()) {")) };
      }
      var isText = /string/.test(message);
      html = p("This program used " + c(what + "()") + " on " + (isText ? "empty text" : "an empty list") + ", so there was nothing to " + (/pop/.test(what) ? "remove" : "read") + ".") +
        p("Check it first: " + c("if (!" + (isText ? "word" : "items") + ".empty()) {"));
      return { text: message, html: html, line: lineOf(x, new RegExp("\\." + what + "\\s*\\("), true) };
    }
    return { text: message, html: p("A check inside the standard library stopped the program, because something was used in a way that is not allowed.") + p("Check the positions and sizes you use with lists and text.") };
  }

  // An exception: something "thrown" to say that a problem happened. line: only when just one place can have thrown it.
  function thrown(crash, x) {
    var kind = crash.kind, what = String(crash.text), name = kind === "other" ? typeName(what) : kind === "text" || kind === "number" ? "" : typeName(kind);
    if (kind === "other") { what = ""; }
    var line = 0, throws = lineOf(x, /\bthrow\b/, true), text = !name || what.indexOf(name) >= 0 ? what : name + (what ? ": " + what : "");
    var src = throws ? x.text[throws - 1] : "", last = name.replace(/^.*::/, "");
    if (throws && (kind === "number" ? new RegExp("throw\\s+" + what + "\\b").test(src) : kind === "text" ? src.indexOf("\"" + what + "\"") >= 0 : last && new RegExp("\\b" + last + "\\b").test(src))) { line = throws; }
    var only = function (re, others) { return others && others.test(x.all) ? 0 : lineOf(x, re, true); };
    var catchIt = p("To handle it, put the risky lines in " + c("try { }") + " and add " + c("catch (const std::exception& e) { }") + " after it.");
    var html, m = /^sto(i|d|l|ll|f): (no conversion|out of range)/.exec(what);
    if (m) {
      line = only(new RegExp("\\bsto" + m[1] + "\\s*\\("));
      html = p(c("std::sto" + m[1]) + (m[2] === "no conversion" ? " was given text that does not start with a number, such as " + c("\"abc\"") + " or empty text." : " was given a number too big to fit.")) +
        p("Check what was typed before you convert it, or use " + c("try") + " and " + c("catch") + " to ask again.");
    } else if (name === "std::out_of_range" && /^(vector|basic_string|array::at|deque|map::at|unordered_map::at)/.test(what)) {
      if (/map::at/.test(what)) {
        html = p(c(".at()") + " looked for a key that is not in the map.") + p("Check first: " + c("if (ages.count(name)) {"));
      } else {
        var string = /string/.test(what);
        html = p((/\.substr\s*\(/.test(x.all) && string ? c(".substr()") + " or " + c(".at()") : c(".at()")) + " was given a position that is not in the " + (string ? "text." : "list.")) +
          p("Positions start at " + c("0") + ". The last one is " + c(".size() - 1") + ".");
      }
      line = only(/\.at\s*\(/, /\.(substr|erase|insert|replace|compare|append)\s*\(|\bsto[ildf]/);
    } else if (name === "std::bad_alloc" || name === "std::length_error") {
      html = p("The program asked for more memory than it can have.") +
        p("Look for a loop that never stops adding to a list, or a size that is huge or below zero.");
    } else if (name === "std::bad_optional_access") {
      line = only(/\.value\s*\(\s*\)/);
      html = p(c(".value()") + " was used on a " + c("std::optional") + " that holds no value.") + p("Check first: " + c("if (answer) {"));
    } else if (kind === "text" || kind === "number") {
      html = p("The program used " + c("throw") + " to report a problem, and nothing caught it. It sent " + (kind === "text" ? "the message " : "the number ") + c(short(what, 60)) + ".") +
        p("To handle it, put the risky lines in " + c("try { }") + " and add " + c("catch (...) { }") + " after it.");
    } else {
      html = p("The program stopped because of an exception (a signal that something went wrong)" + (name ? " of type " + c(name) : "") + " that nothing caught." +
        (what && what !== name ? " Its message: " + c(short(what, 60)) : "")) + (kind === "other" ? p("To handle it, put the risky lines in " + c("try { }") + " and add " + c("catch (...) { }") + " after it.") : catchIt);
    }
    return { line: line, text: text || "uncaught exception", html: html };
  }

  function recursive(x) {
    var b = braces(x);
    return names(x).some(function (d) {
      if (d.kind !== "function" || d.name === "main") { return false; }
      var i = d.line - 1, body = x.bare[i];
      while (i + 1 < x.bare.length && (b.depth[i + 1] > b.depth[d.line - 1] || body.indexOf("{") < 0)) { body += "\n" + x.bare[++i]; }
      return new RegExp("\\b" + d.name + "\\s*\\(").test(body.slice(body.indexOf("{") + 1)) && body.indexOf("{") >= 0;
    });
  }

  function forCrash(crash, code) {
    var x = read(code), n = crash.line || 0, kind = crash.kind, out;
    function say(text, html, line) { return { line: line === undefined ? n : line, text: text, html: html }; }
    if (kind === "null") {
      return say("Used an empty pointer", p("This line uses a pointer that points at nothing (" + c("nullptr") + ", or an empty " + c("std::unique_ptr") + "). A pointer stores the address of something.") +
        p("Make it point at something first, or check it: " + c("if (p != nullptr) {")));
    }
    if (kind === "overflow") {
      return say("Whole number too big", p("The answer of this " + c(crash.text || "+") + " does not fit in a whole number of this type. The biggest " + c("int") + " is " + c("2147483647") + ".") +
        p("Use " + c("long long") + " for bigger numbers, and check that a loop is not adding for ever."));
    }
    if (kind === "divide") {
      return say("Division problem", p("This line divides by zero (or uses " + c("%") + " with zero), or the answer is too big for the type.") + p("Check the number first: " + c("if (count != 0) {")));
    }
    if (kind === "index") {
      return say("Position " + crash.text + " is not in the array", p("This line asks for position " + c(crash.text) + " of an array, and there is no such position.") +
        p("Positions start at " + c("0") + ", so an array of 3 items has 0, 1 and 2."));
    }
    if (kind === "return") {
      return say("A function ended without return", p("A function reached its end without " + c("return") + ", but it promised to give back a value.") + p("Add a " + c("return") + " that works in every case, often just before the last " + c("}") + "."));
    }
    if (kind === "library") {
      out = library(crash, x);
      return say(out.text, out.html, out.line || n);
    }
    if (kind === "stack") {
      var rec = recursive(x), big = lineOf(x, /\b(int|double|char|float|bool|long)\s+\w+\s*\[\s*\d{6,}/);
      if (big) { return say("Out of memory", p("This array is too big to fit in the memory for ordinary variables.") + p("Make it smaller, or use " + c("std::vector<int> a(1000000);")), big); }
      if (rec) {
        return say("Too many calls", p("A function that calls itself kept going until the memory for calls ran out.") +
          p("It needs a stopping case that it really reaches, such as " + c("if (n <= 0) { return 0; }")));
      }
      return say("Memory error", p("The program used memory that it should not.") +
        p("This usually means a position far outside an array or list, or a function that keeps calling itself."));
    }
    if (kind === "abort") {
      var asserts = lineOf(x, /\bassert\s*\(/, true);
      if (lineOf(x, /\bassert\s*\(/) && !/\b(abort|terminate|noexcept|throw)\b/.test(x.all)) {
        return say("An assert was false", p(c("assert") + " stops the program when its test is false. The message in the output shows which test.") + p("Find out why the test is false, and fix the values."), asserts);
      }
      return say("The program was stopped", p("The program stopped itself suddenly.") +
        p("This can be " + c("abort()") + ", a false " + c("assert") + ", or an exception thrown where it is not allowed, such as in a " + c("noexcept") + " function."), 0);
    }
    if (kind === "flood") {
      return say("Too much output", p("The program printed or saved far too much, so it was stopped.") + p("This is usually a loop that never ends. Check that its condition becomes false."), 0);
    }
    if (/^(text|number)$/.test(kind) || typeName(kind) || (kind === "other" && typeName(String(crash.text)))) { return thrown(crash, x); }
    return say(String(crash.text || "Unknown problem"), p("The program stopped because of a problem that has no simple explanation.") + p("Check the last part of the program that ran."));
  }

  /* ---------- 8. Typing in a code box ---------- */
  // The keys of a C++ code box (a <textarea>), for the tool and the lessons: Tab and Shift+Tab, Enter that keeps the indent, } that moves one
  // level out, Esc then Tab to leave the box, and Ctrl+Enter, which calls onRun.
  function typing(area, onRun) {
    var escapeArmed = false;   // true after Esc, so the next Tab leaves the box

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
      if ((event.ctrlKey || event.metaKey) && event.key === "Enter") { event.preventDefault(); onRun(); return; }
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

    area.addEventListener("keydown", onKey);
    area.addEventListener("blur", function () { escapeArmed = false; });
  }

  G.CppHelp = { colour: colour, typing: typing, plain: function (code) { return read(code).text.join("\n"); }, forCompile: forCompile, warnings: warnings, missingIncludes: missingIncludes, forCrash: forCrash };
}(window));
