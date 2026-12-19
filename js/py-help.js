/* Friendly Python help for the Python Course (js/py-course.js).
   Syntax colouring and plain-English explanations of Python's error messages, written for 12 to 14 year olds.
   Copied from sections 2 and 6 of js/python-editor.js (the Python Editor tool, which keeps its own copy and is unchanged),
   plus "Did you mean" help for misspelt turtle commands.
   Gives window.PyHelp: colour(code) returns coloured HTML; errorInfo(err) reads a Skulpt error; explain(info, code)
   returns { html, line } with the explanation and the line to mark. */
(function () {
  "use strict";

  function escapeHtml(text) {
    return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function span(cls, text) { return "<span class=\"ce-" + cls + "\">" + escapeHtml(text) + "</span>"; }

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

  function errorInfo(err) {
    var type = (err && err.tp$name) || "Error";
    var message = "";
    if (err && err.args && err.args.v && err.args.v.length) { message = String(err.args.v[0].v !== undefined ? err.args.v[0].v : err.args.v[0]); }
    else { message = String(err && err.toString ? err.toString() : err).replace(/^\w+:\s*/, ""); }
    var line = 0;
    // The traceback starts with the innermost frame, which can be inside the course's hidden turtle helper
    // (_course_check.py). Use the learner's own program (<stdin>.py) so the line is one they can see.
    if (err && err.traceback && err.traceback.length) {
      var frame = err.traceback[0];
      for (var i = 0; i < err.traceback.length; i++) {
        if (/^<stdin>/.test(err.traceback[i].filename || "")) { frame = err.traceback[i]; break; }
      }
      line = frame.lineno || 0;
    }
    message = message.replace(/ on line \d+$/, "");
    return { type: type, message: message, line: line };
  }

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

  // Turtle commands used in the Python Course, for "Did you mean" help when one is misspelt.
  var TURTLE_COMMANDS = ["forward", "backward", "left", "right", "penup", "pendown", "pensize", "color", "pencolor", "fillcolor",
    "begin_fill", "end_fill", "speed", "shape", "hideturtle", "showturtle", "goto", "setheading", "circle", "dot", "write",
    "home", "clear", "stamp", "xcor", "ycor", "heading", "position", "width"];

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

    if (t === "TypeError" && /^write\(\) argument must be str/.test(m)) {   // virtual files (Python Course 2 Section 8)
      return { html: p("Line " + n + " writes a number to a file, but " + c("write()") + " only takes text (a string).") +
        p("Turn the number into text first, and add the new line yourself: " + c("f.write(str(score) + \"\\n\")") + ".") };
    }
    if (t === "FileNotFoundError") {
      return { html: p("Line " + n + " opens a file to read it, but there is no file called " + c((/'([^']*)'/.exec(m) || [, "that"])[1]) + ".") +
        p("Check the spelling and the " + c(".txt") + " at the end. The Files panel shows the files that exist. To make a new file, open it with " + c("\"w\"") + " or " + c("\"a\"") + ".") };
    }
    if (t === "ValueError" && /closed file/.test(m)) {
      return { html: p("Line " + n + " uses a file after it was closed.") +
        p("Do all your reading or writing before " + c("f.close()") + ", or keep it indented inside the " + c("with") + " block.") };
    }
    if (t === "ValueError" && /cannot be read|cannot be written|invalid mode/.test(m)) {
      return { html: p("Line " + n + " uses a file in the wrong mode.") +
        p("Open with " + c("\"r\"") + " to read, " + c("\"w\"") + " to write a new file, or " + c("\"a\"") + " to add to the end.") };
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
      var called = /^(\w+)\(\)\s+takes\s+(\d+)\s+positional\s+arguments?\s+but\s+(\d+)\s+(?:was|were)\s+given/.exec(m);
      if (called && TURTLE_COMMANDS.indexOf(called[1]) !== -1) {   // a turtle command: Python also counts the turtle itself, so take 1 off both numbers
        var needs = Number(called[2]) - 1, given = Number(called[3]) - 1;
        return { html: p("Line " + n + " gives " + c(called[1] + "()") + " " + given + (given === 1 ? " value" : " values") + ", but it needs " + (needs === 0 ? "nothing" : needs === 1 ? "1 value" : needs + " values") + " in its brackets.") +
          p(needs === 0 ? "Leave the brackets empty: " + c("t." + called[1] + "()") + "." + (called[1] === "begin_fill" ? " To choose a fill colour, use " + c("t.fillcolor(\"orange\")") + " on the line before." : "") : "Check the cheat sheet for how " + c(called[1] + "()") + " is used.") };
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
      if (match && match[1] === "Turtle") {   // a misspelt turtle command: suggest the nearest real one
        var guess = "", guessD = 3;
        TURTLE_COMMANDS.forEach(function (w) {
          var d = distance(w, match[2].toLowerCase());
          if (d < guessD) { guess = w; guessD = d; }
        });
        return { html: p("Line " + n + " uses " + c("." + match[2]) + ", but a turtle does not have a command with that name.") +
          p(guess ? "Did you mean " + c("." + guess + "()") + "? Check the spelling." : "Check the spelling. Turtle commands are written in small letters, for example " + c("t.forward(100)") + ".") };
      }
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

  window.PyHelp = { colour: colourPython, errorInfo: errorInfo, explain: explain, escapeHtml: escapeHtml };
}());
