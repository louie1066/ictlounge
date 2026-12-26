/* SQL Basic (/sql-course/), SQL Intermediate (/sql-course-2/) and SQL Advanced (/sql-course-3/): reading SQL, explaining SQLite errors, marking tasks, and talking to the SQL worker.
   window.SqlRun (in the page) and self.SqlRun (in js/sql-worker.js, which loads this file too).

   Parts of this file:
   1. Reading SQL: blank out comments and quoted text, find the keywords, colour the code
   2. Help: turn an SQLite error into one plain sentence (with "did you mean"), and spot common mistakes by reading the code
   3. Marking (runs in the worker, where the data is): the check types result_equals, columns_are, row_count, uses, runs,
      table_state, refuses, trigger_works, schema_has, view_has and index_has
   4. The page side: one worker for the page, Run / Reset / Schema / Mark requests, a time limit and Stop
      (the page ends the worker with terminate(): a slow query cannot block that)
   5. The page side: the big data set (shop-large, Sections 3, 4, 5 and 9). Downloaded once in pieces (a progress bar), kept in the
      browser's Cache Storage, unzipped and opened read only in the worker. A new worker (after Stop) gets the bytes again
      from this page's memory, so nothing is downloaded twice. */
(function (G) {
  "use strict";

  /* ---------- 1. Reading SQL ---------- */

  // Replaces comments and the inside of quoted text with spaces (same length, so positions and line numbers still match).
  // Quoted names in "double quotes" are blanked too. An unclosed quote blanks to the end.
  function blank(sql) {
    var out = "", i = 0, n = sql.length;
    while (i < n) {
      var ch = sql[i], nx = sql[i + 1];
      if (ch === "-" && nx === "-") {
        var e = sql.indexOf("\n", i);
        if (e === -1) { e = n; }
        out += sql.slice(i, e).replace(/[^\n]/g, " ");
        i = e;
      } else if (ch === "/" && nx === "*") {
        var c = sql.indexOf("*/", i + 2);
        c = c === -1 ? n : c + 2;
        out += sql.slice(i, c).replace(/[^\n]/g, " ");
        i = c;
      } else if (ch === "'" || ch === "\"" || ch === "`") {
        var j = i + 1;
        while (j < n) {
          if (sql[j] === ch) { if (sql[j + 1] === ch) { j += 2; continue; } break; }
          j++;
        }
        out += ch + sql.slice(i + 1, j).replace(/[^\n]/g, " ") + (j < n ? ch : "");
        i = j < n ? j + 1 : n;
      } else {
        out += ch;
        i++;
      }
    }
    return out;
  }

  function lineAt(text, index) { return text.slice(0, index).split("\n").length; }

  // Words that SQLite (and this course) treats as keywords: coloured blue, and used for "did you mean"
  var KEYWORDS = ["SELECT", "FROM", "WHERE", "AND", "OR", "NOT", "ORDER", "BY", "ASC", "DESC", "LIMIT", "OFFSET", "DISTINCT", "AS",
    "INSERT", "INTO", "VALUES", "UPDATE", "SET", "DELETE", "CREATE", "TABLE", "DROP", "ALTER", "ADD", "COLUMN", "PRIMARY", "KEY",
    "FOREIGN", "REFERENCES", "AUTOINCREMENT", "NULL", "IS", "IN", "BETWEEN", "LIKE", "GROUP", "HAVING", "JOIN", "INNER", "LEFT",
    "ON", "DEFAULT", "UNIQUE", "CHECK", "INTEGER", "TEXT", "REAL", "DATE", "CASE", "WHEN", "THEN", "ELSE", "END", "IF", "EXISTS",
    "COUNT", "SUM", "AVG", "MIN", "MAX", "ROUND", "LENGTH", "UPPER", "LOWER", "STRFTIME", "TRUE", "FALSE",
    // SQL Intermediate. Last in the list, so on a tie "did you mean" still picks the words above
    "BEGIN", "COMMIT", "ROLLBACK", "TRANSACTION", "VIEW", "INDEX", "WITH", "RECURSIVE", "UNION", "OUTER", "CASCADE", "RESTRICT",
    "CONSTRAINT", "EXPLAIN", "COALESCE", "USING",
    // SQL Advanced
    "OVER", "PARTITION", "CROSS", "INTERSECT", "EXCEPT", "TRIGGER", "CONFLICT"];
  var KW_SET = {};
  KEYWORDS.forEach(function (k) { KW_SET[k] = true; });
  // Coloured as keywords, but never offered as "did you mean": ALL is too close to every short word
  ["ALL", "ROWS", "PRECEDING", "FOLLOWING", "CURRENT", "ROW"].forEach(function (k) { KW_SET[k] = true; });
  var FUNCS = { COUNT: 1, SUM: 1, AVG: 1, MIN: 1, MAX: 1, ROUND: 1, LENGTH: 1, UPPER: 1, LOWER: 1, STRFTIME: 1, COALESCE: 1,
    DATE: 1, ROW_NUMBER: 1, RANK: 1, DENSE_RANK: 1, LAG: 1, LEAD: 1, JULIANDAY: 1,
    TRIM: 1, REPLACE: 1, SUBSTR: 1, CAST: 1, JSON_EXTRACT: 1 };   // SQL Advanced

  function esc(text) { return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }

  // Words that are keywords only in a trigger or an UPSERT (before and after are also ordinary names, such as "AS before")
  function triggerWord(up, before, after) {
    return /^(BEFORE|AFTER)$/.test(up) ? /^\s+(INSERT|UPDATE|DELETE)\b/i.test(after) : /^(NEW|OLD|EXCLUDED)$/.test(up) ? /^\.\w/.test(after)
      : up === "DO" ? /^\s+(UPDATE|NOTHING)\b/i.test(after) : up === "NOTHING" ? /\bDO\s+$/i.test(before) : up === "OF" ? /\bUPDATE\s+$/i.test(before)
      : up === "RAISE" ? /^\s*\(/.test(after) : up === "ABORT" ? /\bRAISE\s*\(\s*$/i.test(before) : false;
  }
  // Coloured, escaped HTML for a piece of SQL (the same ce-* classes as the other course editors)
  var SQL_RE = /(--[^\n]*|\/\*[\s\S]*?(?:\*\/|$))|('(?:''|[^'])*'?)|("(?:""|[^"])*"?)|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_][A-Za-z0-9_]*\b)/g;
  function colour(text) {
    var out = "", last = 0, m;
    SQL_RE.lastIndex = 0;
    while ((m = SQL_RE.exec(text)) !== null) {
      if (m[0] === "") { SQL_RE.lastIndex++; continue; }
      out += esc(text.slice(last, m.index));
      var cls = m[1] ? "com" : m[2] ? "str" : m[3] ? "str" : m[4] ? "num" : "";
      if (m[5]) {
        var up = m[5].toUpperCase();
        cls = FUNCS[up] && /^\s*\(/.test(text.slice(m.index + m[0].length)) ? "fn" : KW_SET[up] || triggerWord(up, text.slice(Math.max(0, m.index - 12), m.index), text.slice(m.index + m[0].length, m.index + m[0].length + 12)) ? "kw" : "";
      }
      out += cls ? "<span class=\"ce-" + cls + "\">" + esc(m[0]) + "</span>" : esc(m[0]);
      last = m.index + m[0].length;
    }
    return out + esc(text.slice(last));
  }

  // Commands the course never needs and the worker refuses (they reach outside the learner's own database or change SQLite itself)
  var BLOCKED = /\b(ATTACH|DETACH|PRAGMA|VACUUM|REINDEX|ANALYZE|load_extension|readfile|writefile|edit|fts3_tokenizer)\b/i;
  function blocked(sql) {
    var m = BLOCKED.exec(blank(sql));
    return m ? m[1].toUpperCase() : "";
  }

  // Does the code use a keyword or symbol? "word" can be several words ("ORDER BY") or a symbol ("*", "||", "<>").
  // Comments and quoted text are left out; capital letters do not matter. Returns how many times.
  function countUses(sql, word) {
    var text = blank(sql), w = String(word).trim();
    var pattern = w.split(/\s+/).map(function (part) { return part.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }).join("\\s+");
    var wordy = /^[A-Za-z_]/.test(w);
    var re = new RegExp((wordy ? "\\b" : "") + pattern + (wordy && /[A-Za-z0-9_]$/.test(w) ? "\\b" : ""), "gi");
    return (text.match(re) || []).length;
  }

  /* ---------- 2. Help ---------- */

  function distance(a, b) {
    a = a.toLowerCase(); b = b.toLowerCase();
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) { d[0][j] = j; }
    for (i = 1; i <= a.length; i++) {
      for (j = 1; j <= b.length; j++) {
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) { d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1); }
      }
    }
    return d[a.length][b.length];
  }
  // The closest name in a list (at most 2 letters different, or 3 for long names), or ""
  // Mistakes in CREATE VIEW, CREATE INDEX, DROP INDEX and EXPLAIN QUERY PLAN (same arguments as ruleHelp, w in capitals)
  function viewHelp(stmt, w) {
    var g, start = Math.max(0, stmt.search(/\S/));
    if (/^\s*CREATE\s+OR\s+REPLACE\b/i.test(stmt)) { return { at: start, html: "SQLite has no " + code("OR REPLACE") + " here. Use " + code("DROP VIEW") + " first, then " + code("CREATE VIEW") + "." }; }
    if (/^\s*EXPLAIN\b/i.test(stmt) && !/^\s*EXPLAIN\s+QUERY\s+PLAN\s+\w/i.test(stmt) && /^(SELECT|PLAN|;|QUERY)$/.test(w)) {
      return { at: start, html: /^\s*EXPLAIN\s+QUERY\s+PLAN\s*;/i.test(stmt) ? "Take out the semicolon after " + code("PLAN") + ". The query comes straight after it." : "Write all three words: " + code("EXPLAIN QUERY PLAN") + ", then your query." };
    }
    if ((g = /^\s*CREATE\s+VIEW\s+(?:IF\s+NOT\s+EXISTS\s+)?(\w+)\s*\(?\s*(\w+)/i.exec(stmt)) && g[2].toUpperCase() === w) {
      if (w === "SELECT") { return { at: start, html: "Put " + code("AS") + " after the name of the view: " + code("CREATE VIEW " + g[1] + " AS") + "." }; }
      if (w !== "AS" && /\bAS\b/i.test(stmt.slice(g[0].length))) { return { at: start, html: "The name of a view is one word. Join the words with an underscore, like " + code(g[1] + "_" + g[2]) + "." }; }
    }
    if (/^\s*CREATE\s+(UNIQUE\s+)?INDEX\b/i.test(stmt)) {
      if (w === "ON" && /\bINDEX\s+ON\b/i.test(stmt)) { return { at: start, html: "Give the index a name before " + code("ON") + ", like " + code("CREATE INDEX visits_customer") + "." }; }
      if ((g = /\bON\s+(\w+)\s*(;|\w+|$)/i.exec(stmt)) && (g[2].toUpperCase() === w || w === ";" || w === "")) { return { at: g.index, html: "Put the column in round brackets after the table: " + code("ON " + g[1] + " (" + (/\w/.test(g[2]) ? g[2] : "column") + ")") + "." }; }
      if ((g = /\bINDEX\s+(?:IF\s+NOT\s+EXISTS\s+)?\w+\s+(\w+)/i.exec(stmt)) && g[1].toUpperCase() === w && w !== "ON") { return { at: g.index + g[0].length - g[1].length, html: "The word " + code("ON") + " is missing. Write " + code("ON") + " before the table name." }; }
    }
    if (w === "ON" && /^\s*DROP\s+INDEX\b/i.test(stmt)) { return { at: start, html: code("DROP INDEX") + " needs only the name of the index. Take out " + code("ON") + " and the table." }; }
    return null;
  }
  // Mistakes in the rules of a CREATE TABLE (CHECK, UNIQUE, REFERENCES, ON DELETE) and in BEGIN, COMMIT and ROLLBACK. stmt: the
  // statement that failed, with comments and quoted text blanked out; word: where SQL got stuck. Returns { at, html } or null.
  function ruleHelp(stmt, word) {
    var g, w = word.toUpperCase();
    if ((g = /^\s*(BEGIN|COMMIT|ROLLBACK)\s+(\w+)/i.exec(stmt)) && g[2].toUpperCase() === w) { return { at: g.index + g[0].search(/\S/), html: "Put a semicolon after " + code(g[1].toUpperCase()) + ": " + code(g[1].toUpperCase() + ";") }; }
    if (/^\s*ROLL\s+BACK\b/i.test(stmt)) { return { at: stmt.search(/\S/), html: code("ROLLBACK") + " is one word." }; }
    if (/^\s*START\s+TRANSACTION\b/i.test(stmt)) { return { at: stmt.search(/\S/), html: "In SQLite, start a transaction with " + code("BEGIN;") }; }
    if (w === "SELECT" && (g = /^\s*INSERT\b[\s\S]*?\bVALUES\s+SELECT\b/i.exec(stmt))) { return { at: g.index + g[0].search(/VALUES/i), html: "Take out " + code("VALUES") + ". " + code("INSERT ... SELECT") + " does not use it." }; }
    var vi = viewHelp(stmt, w);
    if (vi) { return vi; }
    if (!/^\s*CREATE\s+TABLE\b/i.test(stmt)) { return null; }
    if ((g = /\bCHECK\s+([^\s(]\w*)/i.exec(stmt)) && g[1].toUpperCase() === w) { return { at: g.index, html: "The test after " + code("CHECK") + " goes in round brackets, like " + code("CHECK (stars <= 5)") + "." }; }
    if ((g = /\b(SETNULL|SET_NULL)\b/i.exec(stmt))) { return { at: g.index, html: code("SET NULL") + " is two words, with a space." }; }
    if ((g = /\bON\s+DELETE\b(?:(?!,)[\s\S])*?\bREFERENCES\b/i.exec(stmt))) { return { at: g.index, html: code("ON DELETE") + " goes after " + code("REFERENCES") + ", not before it." }; }
    if ((g = /,\s*(ON\s+DELETE|REFERENCES|CHECK\s*\([^)]*\)\s*,?\s*REFERENCES)\b/i.exec(stmt)) && (w === "ON" || w === "REFERENCES")) { return { at: g.index, html: "Take out the comma before " + code(w === "ON" ? "ON DELETE" : "REFERENCES") + ". It is part of the same column." }; }
    if (w === "DELETE" && (g = /\bREFERENCES\s+\w+\s*(?:\([^)]*\))?\s*DELETE\b/i.exec(stmt))) { return { at: g.index + g[0].search(/DELETE$/i), html: "Write " + code("ON DELETE") + ", with the word " + code("ON") + " first." }; }
    if (word === "(" && (g = /[^\s,(]\s+(?:UNIQUE|PRIMARY\s+KEY)\s*\(/i.exec(stmt))) { return { at: g.index + g[0].search(/UNIQUE|PRIMARY/i), html: "Put a comma before " + code(/PRIMARY/i.test(g[0]) ? "PRIMARY KEY" : "UNIQUE") + ". A rule on two columns goes on its own, after the last column." }; }
    if ((g = /\b(UNIQUE|CHECK)\b/i.exec(stmt)) && g[1].toUpperCase() === w && /\(\s*$/.test(stmt.slice(0, g.index))) { return { at: g.index, html: "Write the columns first. A rule that starts with " + code(w) + " goes after the last column." }; }
    // A misspelt CHECK or REFERENCES: SQLite reads it as part of the column type and gets stuck at the word after the bracket
    var typo = /\b(\w+)(?:\s+(\w+))?\s*\(\s*(\w+)/g, guess = function (x) { return x && !KW_SET[x.toUpperCase()] ? closest(x.toUpperCase(), ["CHECK", "REFERENCES"]) : ""; };
    while ((g = typo.exec(stmt))) {
      if (g[3].toUpperCase() !== w) { continue; }
      var bad = guess(g[2]) ? g[2] : g[1], near = guess(bad);
      if (near) { return { at: g.index + g[0].indexOf(bad), html: "Is " + code(bad) + " a spelling mistake? Did you mean " + code(near) + "?" }; }
    }
    return null;
  }
  function closest(word, list) {
    var best = "", score = 99;
    list.forEach(function (k) {
      var s = distance(word, k);
      if (s < score && s <= (word.length > 6 ? 3 : 2) && word.toLowerCase() !== k.toLowerCase()) { score = s; best = k; }
    });
    return best;
  }

  function code(t) { return "<code>" + esc(t) + "</code>"; }

  // The line of the first place a word (not in a comment or quotes) appears, from position "from"
  // Where a word (not in a comment or quotes) first appears, from position "from"; -1 if it does not
  function lineOfIndex(sql, word, from) {
    var re = new RegExp((/^\w/.test(word) ? "\\b" : "") + word.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + (/\w$/.test(word) ? "\\b" : ""), "gi");
    re.lastIndex = from || 0;
    var m = re.exec(blank(sql));
    return m ? m.index : -1;
  }
  function lineOfWord(sql, word, from) {
    var text = blank(sql), w = word.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    var re = new RegExp((/^\w/.test(word) ? "\\b" : "") + w + (/\w$/.test(word) ? "\\b" : ""), "gi");
    re.lastIndex = from || 0;
    var m = re.exec(text);
    if (!m && from) { re.lastIndex = 0; m = re.exec(text); }
    return m ? lineAt(sql, m.index) : 0;
  }

  // The tables a query reads and the name each one goes by: [{ table, as }]. "FROM orders AS o" gives { table: "orders", as: "o" }
  function namesInQuery(sql, tables) {
    var out = [], re = /\b(?:FROM|JOIN)\s+([A-Za-z_]\w*)(?:\s+(AS\s+)?([A-Za-z_]\w*))?/gi, text = blank(sql), m;
    while ((m = re.exec(text))) {
      var known = tables.filter(function (t) { return t.toLowerCase() === m[1].toLowerCase(); })[0];
      if (known) { out.push({ table: known, at: m.index, as: m[3] && (m[2] || !KW_SET[m[3].toUpperCase()]) ? m[3] : known }); }
      if (m[3]) { re.lastIndex = m.index + m[0].length - m[3].length; }   // the word after the table can be the next JOIN
    }
    return out;
  }

  // Help for a dotted name that SQL cannot find (o.first_name): a table name used after it got a short name, a column that is in the
  // other table, or a short name that was never given. "" when it is only a spelling mistake in the column name
  function dottedHelp(dotted, sql, schema, tables) {
    var part = dotted.split("."), used = namesInQuery(sql, tables), same = function (a, b) { return a.toLowerCase() === b.toLowerCase(); };
    if (part.length !== 2 || !used.length) { return ""; }
    var own = used.filter(function (u) { return same(u.as, part[0]); })[0];
    var renamed = used.filter(function (u) { return same(u.table, part[0]) && !same(u.as, part[0]); })[0];
    if (!own && renamed) { return "In this query the " + code(renamed.table) + " table is called " + code(renamed.as) + ", so write " + code(renamed.as + "." + part[1]) + "."; }
    if (!own) { return "No table in this query is called " + code(part[0]) + ". Use one of these names before the dot: " + used.map(function (u) { return code(u.as); }).join(", ") + ". If a table is missing from the query, add its JOIN and ON lines first."; }
    var home = used.filter(function (u) {
      return (schema && schema.tables || []).some(function (t) { return t.name === u.table && t.columns.some(function (c) { return same(c.name, part[1]); }); });
    })[0];
    // Already comparing with that column (ON o.game_id = g.game_id): the two tables share no key, so a table between them is missing
    if (home && home.as !== own.as && new RegExp("\\b" + home.as + "\\s*\\.\\s*" + part[1] + "\\b", "i").test(blank(sql))) {
      return "The " + code(own.table) + " table has no column called " + code(part[1]) + ", so it cannot be linked to " + code(home.table) + " with it. Use a column that both tables have, or join the table that links them first.";
    }
    return home ? "The " + code(own.table) + " table has no column called " + code(part[1]) + ". It is in " + code(home.table) + ", so write " + code(home.as + "." + part[1]) + "." : "";
  }

  // The first subquery in FROM (or JOIN): its short name, the column names it gives with AS, and where its brackets are. null if there is none
  function derivedTable(sql) {
    var text = blank(sql), m = /\b(?:FROM|JOIN)\s*\(\s*SELECT\b/i.exec(text), depth = 0, i;
    if (!m) { return null; }
    var open = m.index + m[0].indexOf("(");
    for (i = open; i < text.length; i++) {
      if (text[i] === "(") { depth++; } else if (text[i] === ")" && --depth === 0) { break; }
    }
    var as = /^\)\s*(?:AS\s+)?([A-Za-z_]\w*)/i.exec(text.slice(i)), names = [], n, re = /\bAS\s+([A-Za-z_]\w*)/gi, inside = text.slice(open, i);
    while ((n = re.exec(inside))) { names.push(n[1]); }
    return { as: as && !KW_SET[as[1].toUpperCase()] ? as[1] : "", names: names, outside: text.slice(0, open) + " " + text.slice(i) };
  }

  // Help for a column that the outer query wants from a subquery in FROM. "" if the name is not used outside the brackets
  function derivedHelp(name, sql) {
    var d = derivedTable(sql), part = name.split("."), col = part[part.length - 1];
    if (!d || !new RegExp("\\b" + name.replace(".", "\\s*\\.\\s*") + "\\b", "i").test(d.outside)) { return ""; }
    if (part.length === 2 && d.as && part[0].toLowerCase() !== d.as.toLowerCase()) { return "The subquery in FROM is called " + code(d.as) + ", so write " + code(d.as + "." + col) + "."; }
    var near = closest(col, d.names);
    return "The subquery in FROM has no column called " + code(col) + "." + (near ? " Did you mean " + code(near) + "?" : " Inside its brackets, give the column that name with AS, like " + code("COUNT(*) AS " + col) + ".");
  }

  // Help for a mistake in a CASE or a subquery, found by its pattern (SQLite names only the word it got stuck at). stmt is the statement
  // with quoted text blanked out. Returns { at, html } or null
  function patternHelp(stmt, word) {
    var m, count = function (re) { return (stmt.match(re) || []).length; };
    if (/^SELECT$/i.test(word) && (m = /(?:[=<>]|\b(?:IN|FROM))\s+SELECT\b/i.exec(stmt))) { return { at: m.index, html: "Put the subquery in round brackets, like " + code("(SELECT ...)") + "." }; }
    if (word === "(" && (m = /\bNOT\s*\(\s*SELECT\b/i.exec(stmt))) { return { at: m.index, html: "The word " + code("IN") + " is missing. Write " + code("NOT IN") + " before the bracket." }; }
    if (/^AS$/i.test(word) && /\bFROM\s*\(\s*SELECT\b/i.test(stmt) && count(/\(/g) > count(/\)/g) && (m = /\bAS\b(?!([\s\S]*\bAS\b))/i.exec(stmt))) {
      return { at: m.index, html: "The bracket of the subquery is not closed. Put " + code(")") + " just before this " + code("AS") + "." };
    }
    if (word === ";" && (m = /;\s*\)/.exec(stmt))) { return { at: m.index, html: "Take out the semicolon inside the brackets. The semicolon goes at the very end." }; }
    if (!/\b(CASE|WHEN)\b/i.test(stmt)) { return null; }
    if (!/\bCASE\b/i.test(stmt)) { return { at: stmt.search(/\bWHEN\b/i), html: "Write " + code("CASE") + " before the first " + code("WHEN") + "." }; }
    if (word === "," && (m = /,\s*(WHEN|ELSE|END)\b/i.exec(stmt))) { return { at: m.index, html: "Take out the comma before " + code(m[1].toUpperCase()) + ". There are no commas inside a CASE." }; }
    if ((m = /\bWHEN\b(?:(?!\b(?:THEN|WHEN|ELSE|END)\b)[\s\S])*\b(?:WHEN|ELSE|END)\b/i.exec(stmt))) { return { at: m.index, html: "This " + code("WHEN") + " has no " + code("THEN") + ". Write " + code("THEN") + " and the value to show." }; }
    if (/^THEN$/i.test(word) && count(/\bWHEN\b/gi) < count(/\bTHEN\b/gi)) { return { at: stmt.search(/\bTHEN\b/i), html: "Write " + code("WHEN") + " before the test." }; }
    if (/^(AS|FROM|,|;)$/i.test(word) && count(/\bCASE\b/gi) > count(/\bEND\b/gi)) {
      m = new RegExp((/^\w/.test(word) ? "\\b" : "") + word + (/^\w/.test(word) ? "\\b" : ""), "i").exec(stmt.slice(stmt.search(/\bCASE\b/i)));
      return { at: stmt.search(/\bCASE\b/i) + (m ? m.index : 0), html: "The CASE is not finished. Write " + code("END") + " after the last value, then " + code("AS") + " and a name." };
    }
    return null;
  }

  /* ---------- Named steps (WITH), SQL Advanced ---------- */

  // Where the bracket that opens at "open" closes; the end of the text if it never does
  function closing(text, open) {
    for (var i = open, depth = 0; i < text.length; i++) {
      if (text[i] === "(") { depth++; } else if (text[i] === ")" && --depth === 0) { return i; }
    }
    return text.length;
  }
  // The column names a SELECT gives: the word after AS, or the column itself. "*" for every column
  function selectNames(body) {
    var from = body.search(/\bSELECT\b/i), depth = 0, item = "", items = [], i;
    if (from === -1) { return []; }
    for (i = from + 6; i < body.length; i++) {
      if (!depth && /^(FROM|WHERE|UNION|GROUP|ORDER|LIMIT)\b/i.test(body.slice(i)) && /\W/.test(body[i - 1])) { break; }
      if (body[i] === "(") { depth++; } else if (body[i] === ")") { depth--; }
      if (body[i] === "," && !depth) { items.push(item); item = ""; } else { item += body[i]; }
    }
    return items.concat(item).map(function (t) { var m = /(\*|[A-Za-z_]\w*)\s*$/.exec(t); return m ? m[1] : ""; }).filter(Boolean);
  }
  // The named steps of one statement, in order: [{ name, body, at (where the body starts), closed, cols, recursive }], with "end": where the
  // main query starts. Empty if there is no WITH
  function stepsIn(sql) {
    var text = blank(sql), out = [], w = /\bWITH\s+(?:RECURSIVE\s+)?/i.exec(text), at, m;
    out.end = 0;
    if (!w) { return out; }
    at = w.index + w[0].length;
    while ((m = /^\s*([A-Za-z_]\w*)\s*(?:\(([^()]*)\)\s*)?AS\s*\(/i.exec(text.slice(at)))) {
      var open = at + m[0].length - 1, shut = closing(text, open), body = text.slice(open + 1, shut);
      out.push({ name: m[1], body: body, at: open + 1, closed: shut < text.length, cols: m[2] ? m[2].split(",").map(function (c) { return c.trim(); }) : selectNames(body),
        recursive: new RegExp("\\b(?:FROM|JOIN|,)\\s+" + m[1] + "\\b", "i").test(body) });
      at = out.end = Math.min(text.length, shut + 1);
      m = /^\s*,/.exec(text.slice(at));
      if (!m) { break; }
      at += m[0].length;
    }
    return out;
  }
  // A recursive step with nothing to stop it ("none": no WHERE, LIMIT or ON in its second SELECT) or a rule that may be wrong ("rule"), or only a join ("join", as in a staff tree).
  // { name, kind, at } or null if no step is recursive
  function endless(sql) {
    var s = stepsIn(sql).filter(function (x) { return x.recursive; })[0];
    if (!s) { return null; }
    var second = s.body.search(/\bUNION\b/i);
    if (second === -1) { second = 0; }
    var select = s.body.slice(second).search(/\bSELECT\b/i);
    return { name: s.name, kind: /\b(WHERE|LIMIT)\b/i.test(s.body.slice(second)) ? "rule" : /\bON\b/i.test(s.body.slice(second)) ? "join" : "none", at: s.at + second + Math.max(0, select) };
  }
  function endlessHelp(sql) {
    var e = endless(sql);
    if (!e) { return null; }
    return { line: lineAt(sql, e.at), html: "The step " + code(e.name) + " never stops. " + (e.kind === "none" ? "It has no stopping rule. Add a " + code("WHERE") + " line to its second SELECT, like " + code("WHERE n < 10") + "."
      : e.kind === "join" ? "Check the " + code("ON") + " line in its second SELECT. Each round must find new rows, not the same rows again."
      : "Check two things in its second SELECT: it must change the value, like " + code("n + 1") + ", and the test in WHERE must become false in the end.") };
  }

  // Mistakes in the shape of a WITH query. stmt: the statement with quoted text blanked out; word: where SQL got stuck. { at, html } or null
  function withHelp(stmt, word) {
    var w = word.toUpperCase(), m, lead = "(?:\\bWITH\\s+(?:RECURSIVE\\s+)?|\\)\\s*,\\s*)";
    var find = function (tail) { return new RegExp(lead + tail, "i").exec(stmt); }, end = function (x) { return x.index + x[0].length - 1; };
    if ((m = /^[\s;]*([A-Za-z_]\w*)\s+AS\s*\(\s*SELECT\b/i.exec(stmt)) && m[1].toUpperCase() === w) { return { at: stmt.search(/\w/), html: "Write " + code("WITH") + " before the name of the first step: " + code("WITH " + m[1] + " AS (") + "." }; }
    if (/^(DAY|MONTH|YEAR)S?$/.test(w) && (m = new RegExp("[+-]\\s*\\d+\\s+" + word + "\\b", "i").exec(stmt))) { return { at: m.index, html: "Put the date step in single quotes: " + code("'" + m[0] + "'") + "." }; }
    if (!/\bWITH\b/i.test(stmt)) { return null; }
    if (w === "SELECT" && (m = find("([A-Za-z_]\\w*)\\s*\\(\\s*SELECT\\b"))) { return { at: end(m), html: "The word " + code("AS") + " is missing. Write " + code(m[1] + " AS (") + "." }; }
    if (w === "SELECT" && (m = find("([A-Za-z_]\\w*)\\s+AS\\s+SELECT\\b"))) { return { at: end(m), html: "Put the step in round brackets: " + code(m[1] + " AS (SELECT ...)") + "." }; }
    if (w === "SELECT" && (m = /\)\s*,\s*SELECT\b/i.exec(stmt))) { return { at: m.index, html: "Take out the comma after the last step. The main query comes straight after the bracket." }; }
    if ((m = /\)\s*,?\s*WITH\b(?:\s+(\w+))?/i.exec(stmt)) && (w === "WITH" || w === String(m[1]).toUpperCase())) { return { at: end(m), html: "Write " + code("WITH") + " only once, at the start. Put a comma between the steps." }; }
    if (w === "AS" && (m = /\bWITH\s+(?:RECURSIVE\s+)?AS\b/i.exec(stmt))) { return { at: m.index, html: "Give the step a name before " + code("AS") + ", like " + code("WITH totals AS (") + "." }; }
    if ((m = /\)\s*([A-Za-z_]\w*)\s+AS\s*\(/i.exec(stmt)) && m[1].toUpperCase() === w && !KW_SET[w]) { return { at: m.index, html: "Put a comma after this bracket, before the next step, " + code(m[1]) + "." }; }
    if ((m = find("([A-Za-z_]\\w*)\\s+([A-Za-z_]\\w*)")) && m[2].toUpperCase() === w && w !== "AS") {
      if (closest(m[1].toUpperCase(), ["RECURSIVE"])) { return { at: end(m), html: "Is " + code(m[1]) + " a spelling mistake? Did you mean " + code("RECURSIVE") + "?" }; }
      if (!KW_SET[w]) { return { at: end(m), html: "The name of a step is one word. Join the words with an underscore, like " + code(m[1] + "_" + m[2]) + "." }; }
    }
    var steps = stepsIn(stmt), last = steps[steps.length - 1];
    if (!last) { return null; }
    if (w === "SELECT") {   // a second SELECT inside a step, with nothing to join it on
      var two = /\bSELECT\b/gi, first = true, before;
      while ((m = two.exec(last.body))) {
        before = last.body.slice(0, m.index).replace(/\s+$/, "");
        if (!first && !/(\(|\bUNION|\bALL|\bEXCEPT|\bINTERSECT)$/i.test(before)) {
          return { at: last.at + m.index, html: last.closed ? "Put " + code("UNION ALL") + " between the two SELECTs of the step " + code(last.name) + "." : "The bracket of the step " + code(last.name) + " is not closed. Put " + code(")") + " before this SELECT." };
        }
        first = false;
      }
    }
    if (!KW_SET[w] && (w === "UNIONALL" || closest(w, ["UNION"]))) { m = new RegExp("\\b" + word + "\\b", "i").exec(stmt); return { at: m ? m.index : 0, html: "Is " + code(word) + " a spelling mistake? Did you mean " + code("UNION ALL") + ", with a space?" }; }
    if (last.closed && (m = /^\s*(\w+|;|$)/.exec(stmt.slice(steps.end))) && m[1].toUpperCase() === w && !/^(SELECT|INSERT|UPDATE|DELETE)$/.test(w)) {
      if (w === ";" && /\S/.test(stmt.slice(steps.end + m[0].length))) { return { at: steps.end + m[0].length - 1, html: "Take out this semicolon. The steps and the main query are one query, so the semicolon goes at the very end." }; }
      if (w === ";" || !w) { return { at: steps.end - 1, html: "The steps are ready, but the main query is missing. Add one at the end, like " + code("SELECT * FROM " + last.name + ";") }; }
      if (KW_SET[w]) { return { at: steps.end + m[0].length - 1, html: "The main query is missing its first line. After the last step, start with " + code("SELECT") + "." }; }
    }
    return null;
  }

  // Help for windows (SQL Advanced, Section 3). windowSyntax: patterns that are always a syntax error. windowMessage: SQLite's own messages.
  // stmt: the statement with text and comments blanked. Both return { at, html }, or null when the mistake is something else.
  function windowSyntax(stmt) {
    var m, x, ranks = "(ROW_NUMBER|DENSE_RANK|RANK)";
    if ((m = /\b(ROW|DENSE)\s+(NUMBER|RANK)\s*\(/i.exec(stmt))) { return { at: m.index, html: "This name is one word, with an underscore: " + code((m[1] + "_" + m[2]).toUpperCase() + "()") + "." }; }
    if ((m = new RegExp("\\b" + ranks + "\\s+OVER\\b", "i").exec(stmt))) { return { at: m.index, html: code(m[1].toUpperCase()) + " needs empty brackets after its name: " + code(m[1].toUpperCase() + "() OVER (...)") + "." }; }
    if ((m = /\bOVER\s+(PARTITION|ORDER)\b/i.exec(stmt))) { return { at: m.index, html: "Put round brackets after OVER, around " + code(m[1].toUpperCase() + " BY") + ": " + code("OVER (" + m[1].toUpperCase() + " BY ...)") + "." }; }
    if ((m = /\)\s*\(\s*(?:PARTITION|ORDER)\s+BY\b/i.exec(stmt))) { return { at: m.index, html: "The word " + code("OVER") + " is missing. Write it before the second bracket: " + code("OVER (...)") + "." }; }
    if ((m = /\)\s*([A-Za-z]+)\s*\(\s*(?:\w+\s+BY\b|\))/i.exec(stmt)) && !KW_SET[m[1].toUpperCase()] && closest(m[1].toUpperCase(), ["OVER"])) { return { at: m.index + 1, html: "Is " + code(m[1]) + " a spelling mistake? Did you mean " + code("OVER") + "?" }; }
    // Section 4: LAG, LEAD and the frame (ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
    if ((m = /\b(LAG|LEAD)\s+OVER\b/i.exec(stmt))) { return { at: m.index, html: code(m[1].toUpperCase()) + " needs a column in brackets after its name, like " + code(m[1].toUpperCase() + "(orders) OVER (...)") + "." }; }
    if (!/\bOVER\b/i.test(stmt)) { return null; }
    if ((m = /\)\s*ROWS?\s+BETWEEN\b/i.exec(stmt))) { return { at: m.index + m[0].search(/ROW/i), html: "The " + code("ROWS BETWEEN") + " part goes inside the brackets of OVER, after ORDER BY." }; }
    if ((m = /\bROW\s+BETWEEN\b/i.exec(stmt))) { return { at: m.index, html: "Write " + code("ROWS BETWEEN") + ", with an S." }; }
    if ((m = /\bROWS\s+BETWEEN\b[^()]*\b(ORDER|PARTITION)\s+BY\b/i.exec(stmt))) { return { at: m.index, html: "Inside OVER, " + code("ROWS BETWEEN") + " comes last. Put " + code(m[1].toUpperCase() + " BY") + " before it." }; }
    if ((m = /\bROWS\s+BETWEEN\s+(PRECEDING|FOLLOWING)\s+(\d+)/i.exec(stmt))) { return { at: m.index, html: "The number comes first: " + code(m[2] + " " + m[1].toUpperCase()) + "." }; }
    if ((m = /\bROWS\s+BETWEEN\s+(\d+)\s+([A-Za-z]+)/i.exec(stmt)) && !KW_SET[m[2].toUpperCase()] && closest(m[2].toUpperCase(), ["PRECEDING"])) { return { at: m.index, html: "Is " + code(m[2]) + " a spelling mistake? Did you mean " + code("PRECEDING") + "?" }; }
    if ((m = /\bROWS\s+BETWEEN\s+\d+\s+PRECEDING\s+(?!AND\b)\S/i.exec(stmt))) { return { at: m.index + m[0].length - 1, html: "BETWEEN needs AND. Write " + code("AND CURRENT ROW") + " after PRECEDING." }; }
    if ((m = /\bAND\s+CURRENT\s*\)/i.exec(stmt))) { return { at: m.index, html: "Write " + code("CURRENT ROW") + ". It is two words." }; }
    if ((m = /\bOVER\s*\(\s*([A-Za-z]+)\s+BY\b/i.exec(stmt)) && !KW_SET[m[1].toUpperCase()] && (x = closest(m[1].toUpperCase(), ["PARTITION", "ORDER"]))) { return { at: m.index + m[0].search(/\(/) + 1, html: "Is " + code(m[1]) + " a spelling mistake? Did you mean " + code(x + " BY") + "?" }; }
    if ((m = /\bPARTITION\s+(?!BY\b)\w+/i.exec(stmt))) { return { at: m.index, html: code("PARTITION BY") + " is two words. Add " + code("BY") + " after PARTITION." }; }
    if ((m = /\bOVER\s*\(\s*GROUP\s+BY\b/i.exec(stmt))) { return { at: m.index + m[0].search(/GROUP/i), html: "A window uses " + code("PARTITION BY") + ", not GROUP BY. GROUP BY goes after FROM." }; }
    if ((m = /\bOVER\s*\(\s*ORDER\s+BY\b[^()]*\bPARTITION\b/i.exec(stmt))) { return { at: m.index + m[0].length - 1, html: "Inside OVER, " + code("PARTITION BY") + " comes first, then " + code("ORDER BY") + "." }; }
    if ((m = /\b(PARTITION|ORDER)\s+BY\s*\)/i.exec(stmt))) { return { at: m.index, html: "Write a column name after " + code(m[1].toUpperCase() + " BY") + "." }; }
    return null;
  }
  // Section 5: UNION, INTERSECT and EXCEPT between two queries, and CAST. stmt: the statement with quoted text blanked out
  function setHelp(stmt, word) {
    var m, x, re = /\bCAST\s*\(/gi, end;
    if (/^(UNION|INTERSECT|EXCEPT)$/i.test(word) && /^[\s;]*(UNION|INTERSECT|EXCEPT)\b/i.test(stmt)) { return { at: stmt.search(/\w/), html: "Take out the semicolon before " + code(word.toUpperCase()) + ". The two SELECTs are one query, so the semicolon goes at the very end." }; }
    if (/^SELECT$/i.test(word) && (m = /\b(MINUS)\s+SELECT\b/i.exec(stmt))) { return { at: m.index, html: "This database does not have " + code("MINUS") + ". Use " + code("EXCEPT") + "." }; }
    if (/^SELECT$/i.test(word) && (m = /\b([A-Za-z]{5,})\s+SELECT\b/i.exec(stmt)) && !KW_SET[m[1].toUpperCase()] && (x = closest(m[1].toUpperCase(), /\bWITH\b/i.test(stmt) ? ["INTERSECT", "EXCEPT"] : ["INTERSECT", "EXCEPT", "UNION"]))) { return { at: m.index, html: "Is " + code(m[1]) + " a spelling mistake? Did you mean " + code(x) + "?" }; }
    if (/^ALL$/i.test(word) && (m = /\b(INTERSECT|EXCEPT)\s+ALL\b/i.exec(stmt))) { return { at: m.index, html: "Take out " + code("ALL") + ". Here, it works only with UNION." }; }
    while (/^(,|\)|AS|FROM|REAL|TEXT|INTEGER)$/i.test(word) && (m = re.exec(stmt))) {
      end = closing(stmt, m.index + m[0].length - 1);
      if (end === stmt.length && /^[^()]*(?:\([^()]*\))?[^()]*\bAS\s+(REAL|TEXT|INTEGER)\s+(?:AS|FROM)\b/i.test(stmt.slice(m.index + m[0].length))) { return { at: m.index, html: "The bracket of " + code("CAST") + " is not closed. Put " + code(")") + " after the type, like " + code("CAST(price AS REAL)") + "." }; }
      if (end < stmt.length && !/\bAS\s+\w+[\s\S]*$/i.test(stmt.slice(m.index + m[0].length, end))) { return { at: m.index, html: code("CAST") + " needs " + code("AS") + " and a type inside its brackets, like " + code("CAST(price AS REAL)") + "." }; }
    }
    if (/^ORDER$/i.test(word) && (m = /\b(UNION(?:\s+ALL)?|INTERSECT|EXCEPT)\s+ORDER\b/i.exec(stmt))) { return { at: m.index, html: "There is no second SELECT after " + code(m[1].toUpperCase()) + ". Write it before ORDER BY." }; }
    return null;
  }
  // Two SELECTs in a row with nothing between them. Used only when no other help fits
  function twoSelects(stmt, word) {
    var m = /^SELECT$/i.test(word) && /^[\s;]*SELECT\b[^();]*\bFROM\b[^();]*?\bSELECT\b/i.exec(stmt);
    return m ? { at: m[0].length - 6 + m.index, html: "Two SELECTs are next to each other. Put " + code("UNION") + " between them to make one list, or end the first one with a semicolon." } : null;
  }
  // A CASE with no END (pivot tables). Used only when no other help fits
  function caseHelp(stmt) {
    stmt = stmt.split(";")[0];
    if ((stmt.match(/\bCASE\b/gi) || []).length <= (stmt.match(/\bEND\b/gi) || []).length) { return null; }
    return { at: stmt.search(/\bCASE\b/i), html: "Every " + code("CASE") + " needs " + code("END") + ". Write it after the last value, before the bracket: " + code("ELSE 0 END)") + "." };
  }
  function windowMessage(msg, stmt) {
    var m, x, fn, inWhere = function (word) {   // the clause that cannot use a window
      return [["WHERE", /\bWHERE\b/gi], ["HAVING", /\bHAVING\b/gi]].map(function (c) {
        var hit, found = null;
        while ((hit = c[1].exec(stmt))) { if (new RegExp("^[^;]*?\\b" + word + "\\b", "i").test(stmt.slice(hit.index).replace(/\b(GROUP|ORDER)\s+BY[\s\S]*$/i, ""))) { found = { name: c[0], at: hit.index }; } }
        return found;
      }).filter(Boolean)[0];
    };
    if ((m = /misuse of aliased window function (\w+)/i.exec(msg))) {
      x = inWhere(m[1]);
      return x ? { at: x.at, html: code(x.name) + " runs before the window, so it cannot see " + code(m[1]) + " yet. Put this query in a named step with " + code("WITH") + ", then use WHERE on that step." }
        : { at: stmt.search(new RegExp("\\b" + m[1] + "\\b", "i")), html: code(m[1]) + " comes from a window, so it is not ready to use here. Make it in a named step first." };
    }
    if ((m = /misuse of window function (\w+)/i.exec(msg))) {
      fn = m[1].toUpperCase();
      x = new RegExp("\\b" + fn + "\\s*\\([^()]*\\)(?!\\s*OVER\\b)", "i").exec(stmt);
      if (x && /^(LAG|LEAD)$/.test(fn)) { return { at: x.index, html: code(fn) + " works only with " + code("OVER") + ". Write " + code(x[0] + " OVER (ORDER BY ...)") + "." }; }
      if (x && /^(ROW_NUMBER|RANK|DENSE_RANK)$/.test(fn)) { return { at: x.index, html: code(fn + "()") + " works only with " + code("OVER") + ". Write " + code(fn + "() OVER (ORDER BY ...)") + "." }; }
      x = inWhere(fn);
      return x ? { at: x.at, html: code(x.name) + " runs before the window, so it cannot use " + code(fn) + " with OVER. Make the value in a named step with " + code("WITH") + ", then use WHERE on that step." }
        : { at: Math.max(0, stmt.search(new RegExp("\\b" + fn + "\\b", "i"))), html: "A window function cannot go here. Make its value in a named step first, then use it in the main query." };
    }
    if ((m = /no such window: (\w+)/i.exec(msg))) { return { at: stmt.search(new RegExp("\\bOVER\\s*\\(?\\s*" + m[1] + "\\b", "i")), html: "Say what to do with " + code(m[1]) + ". Write " + code("OVER (PARTITION BY " + m[1] + ")") + " for groups, or " + code("OVER (ORDER BY " + m[1] + ")") + " for places." }; }
    if ((m = /(\w+)\(\) may not be used as a window function/i.exec(msg))) { return { at: stmt.search(new RegExp("\\b" + m[1] + "\\b", "i")), html: code("OVER") + " goes straight after the function that reads many rows, such as AVG or SUM, not after " + code(m[1]) + ". " + (/^ROUND$/i.test(m[1]) ? "Write " + code("ROUND(AVG(price) OVER (), 2)") + "." : "Move it inside the brackets.") }; }
    if ((m = /wrong number of arguments to function (SUM|AVG)\(\)/i.exec(msg)) && new RegExp("\\b" + m[1] + "\\s*\\(\\s*\\)", "i").test(stmt)) { return { at: stmt.search(new RegExp("\\b" + m[1] + "\\s*\\(", "i")), html: "Put a column name inside the brackets of " + code(m[1].toUpperCase() + "()") + "." }; }
    if ((m = /wrong number of arguments to function (ROW_NUMBER|RANK|DENSE_RANK)\b/i.exec(msg))) { return { at: stmt.search(new RegExp("\\b" + m[1] + "\\b", "i")), html: "Leave the brackets of " + code(m[1].toUpperCase() + "()") + " empty. The column goes in ORDER BY, inside OVER." }; }
    if ((m = /wrong number of arguments to function (LAG|LEAD)\b/i.exec(msg))) { return { at: stmt.search(new RegExp("\\b" + m[1] + "\\b", "i")), html: "Put a column name in the brackets, like " + code(m[1].toUpperCase() + "(orders)") + ". You can add how many rows to go, like " + code(m[1].toUpperCase() + "(orders, 12)") + "." }; }
    if (/unsupported frame specification/i.test(msg)) { return { at: Math.max(0, stmt.search(/\bROWS\b/i)), html: "The frame is the wrong way round. The earlier row comes first: " + code("ROWS BETWEEN 2 PRECEDING AND CURRENT ROW") + "." }; }
    if (/DISTINCT is not supported for window functions/i.test(msg)) { return { at: stmt.search(/\bDISTINCT\b/i), html: code("DISTINCT") + " does not work in a function that has OVER. Take it out, or count in a named step first." }; }
    return null;
  }

  // Help for a column that the main query wants from a named step. sql: the statement. "" if the main query does not read from a step
  function stepColumnHelp(name, sql, schema) {
    var steps = stepsIn(sql), col = name.split(".").pop(), like = function (a) { return function (b) { return String(b).toLowerCase() === a.toLowerCase(); }; };
    if (!steps.length || name.indexOf(".") !== -1) { return ""; }
    var main = blank(sql).slice(steps.end), s = steps.filter(function (x) { return new RegExp("\\b(?:FROM|JOIN)\\s+" + x.name + "\\b", "i").test(main); })[0];
    if (!s || !new RegExp("\\b" + col + "\\b", "i").test(main) || s.cols.some(like(col)) || s.cols.indexOf("*") !== -1) { return ""; }
    var near = closest(col, s.cols), real = (schema && schema.tables || []).some(function (t) { return t.columns.some(function (c) { return like(col)(c.name); }); });
    return "The step " + code(s.name) + " has no column called " + code(col) + "." + (near && !real ? " Did you mean " + code(near) + "?"
      : real ? " Add " + code(col) + " after SELECT inside the step, so the main query can use it." : " Inside the step, give a column that name with AS, like " + code("COUNT(*) AS " + col) + ".");
  }

  /* One plain sentence for an SQLite error. err: { message, at } (at: where the statement that failed starts in the code).
     schema: { tables: [{ name, columns: [{ name }] }] }. Returns { line, html }. */
  // Triggers and UPSERT (SQL Advanced, Section 6): the errors SQLite gives for them. trigs is the Tables panel's list, with each trigger's SQL
  function triggerHelp(err, sql, at, schema) {
    var msg = String(err && err.message || err || ""), trigs = schema && schema.triggers || [], stmt = blank(sql).slice(at), m, x;
    var line = function (k) { return lineAt(sql, at + Math.max(0, k)); }, first = Math.max(0, stmt.search(/\S/));
    var say = function (k, html) { return { line: line(k === undefined ? first : k), html: html }; };
    var columnsOf = function (name) { x = (schema && schema.tables || []).filter(function (t) { return t.name.toLowerCase() === String(name).toLowerCase(); })[0]; return x ? x.columns.map(function (c) { return c.name; }) : []; };
    if (err && err.trigger) {
      return say(undefined, "The trigger " + code(err.trigger) + " stopped this statement, so none of its changes were made. Its message is: <strong>" + esc(msg) + "</strong>");
    }
    if ((m = /trigger (\w+) already exists/i.exec(msg))) { return say(undefined, "There is already a trigger called " + code(m[1]) + ". Remove it first with " + code("DROP TRIGGER " + m[1] + ";") + ", or press Reset database."); }
    if ((m = /no such trigger: (\w+)/i.exec(msg))) {
      x = closest(m[1], trigs.map(function (t) { return t.name; }));
      return say(undefined, "There is no trigger called " + code(m[1]) + "." + (x ? " Did you mean " + code(x) + "?" : " Check the name in the Tables panel."));
    }
    if (/subqueries prohibited in CHECK/i.test(msg)) { return say(stmt.search(/\bCHECK\b/i), code("CHECK") + " can look only at its own row, so it cannot have a " + code("SELECT") + " inside. To look in another table, use a trigger."); }
    if (/RAISE\(\) may only be used within a trigger/i.test(msg)) { return say(stmt.search(/\bRAISE\b/i), code("RAISE") + " works only inside a trigger, between " + code("BEGIN") + " and " + code("END") + "."); }
    if (/cannot create INSTEAD OF trigger on table/i.test(msg)) { return say(undefined, code("INSTEAD OF") + " works only on a view. For a table, use " + code("BEFORE") + " or " + code("AFTER") + "."); }
    if (/cannot create (BEFORE|AFTER) trigger on view/i.test(msg)) { return say(undefined, "Put the trigger on a real table. This one is on a view."); }
    if (/ON CONFLICT clause does not match any PRIMARY KEY or UNIQUE constraint/i.test(msg)) { return say(stmt.search(/\bON\s+CONFLICT\b/i), "The column after " + code("ON CONFLICT") + " must be a " + code("PRIMARY KEY") + " or " + code("UNIQUE") + ", so that SQL can see if the row is already there."); }
    if ((m = /no such column: (\w+)\.(\w+)/i.exec(msg)) && !/^excluded$/i.test(m[1]) && /\bON\s+CONFLICT\b/i.test(stmt) && closest(m[1], ["excluded"])) { return say(stmt.search(new RegExp("\\b" + m[1] + "\\s*\\.", "i")), "Did you mean " + code("excluded." + m[2]) + "? The new row is called " + code("excluded") + "."); }
    // NEW, OLD and excluded with a column that is not there
    if ((m = /no such column: (NEW|OLD|excluded)\.(\w+)/i.exec(msg))) {
      var who = m[1].toUpperCase(), full = new RegExp("\\b" + m[1] + "\\s*\\.\\s*" + m[2] + "\\b", "i"), made = /^\s*CREATE\s+(?:TEMP\w*\s+)?TRIGGER\b/i.test(stmt);
      var spot = blank(sql).search(full), where = spot > -1 ? lineAt(sql, spot) : line(first);
      if (who === "EXCLUDED") {
        x = /\bINTO\s+(\w+)/i.exec(stmt);
        x = x && closest(m[2], columnsOf(x[1]));
        return { line: where, html: /\bON\s+CONFLICT\b/i.test(stmt) ? "The new row has no column called " + code(m[2]) + "." + (x ? " Did you mean " + code("excluded." + x) + "?" : " Check the Tables panel.") : code("excluded") + " works only after " + code("ON CONFLICT ... DO UPDATE") + "." };
      }
      var trig = trigs.filter(function (t) { return full.test(blank(t.sql)); })[0];
      if (!trig && !made) { return { line: where, html: code(who) + " works only inside a trigger." }; }
      var head = /\b(INSERT|UPDATE|DELETE)\b[\s\S]*?\bON\s+(\w+)/i.exec(blank(trig ? trig.sql : stmt)) || ["", "", ""], kind = head[1].toUpperCase(), name = trig ? "The trigger " + code(trig.name) : "This trigger";
      if (who === "OLD" && kind === "INSERT") { return { line: where, html: name + " runs after an INSERT, so there is no old row. Use " + code("NEW") + "." + (made ? "" : again(trig.name)) }; }
      if (who === "NEW" && kind === "DELETE") { return { line: where, html: name + " runs when a row is deleted, so there is no new row. Use " + code("OLD") + "." + (made ? "" : again(trig.name)) }; }
      x = closest(m[2], columnsOf(head[2]));
      return { line: where, html: "The table " + code(head[2]) + " has no column called " + code(m[2]) + "." + (x ? " Did you mean " + code(who + "." + x) + "?" : " Check the Tables panel.") + (made || !trig ? "" : again(trig.name)) };
    }
    // A mistake inside a trigger that shows only when it runs: the name is in the trigger, not in the statement
    if (/^\s*(INSERT|UPDATE|DELETE|REPLACE|WITH)\b/i.test(stmt)) {
      m = /no such (table|column): (?:main\.)?([\w.]+)/i.exec(msg) || /(constraint) failed: (\w+)\./i.exec(msg);
      var word = m && new RegExp("\\b" + m[2].replace(".", "\\.") + "\\b", "i"), here = stmt.split(";")[0];
      var by = word && !word.test(here) && trigs.filter(function (t) { return word.test(blank(t.sql)); })[0];
      if (by && m[1] !== "constraint") { return say(undefined, "The trigger " + code(by.name) + " ran, but it uses a " + m[1] + " called " + code(m[2]) + ", which is not there." + again(by.name)); }
      if (by) { x = explain({ message: msg, at: at }, sql, { tables: schema.tables, views: schema.views }); return { line: x.line, html: x.html + " This happened inside the trigger " + code(by.name) + "." }; }
    }
    m = /near "(.*)": syntax error/i.exec(msg);
    var w = m ? m[1].toUpperCase() : "";
    if (/^\s*CREATE\s+(?:OR\s+REPLACE\s+|TEMP\w*\s+)?TRIGGER\b/i.test(stmt)) { x = triggerSyntax(stmt, m ? w : null, msg); return x ? say(x.at, x.html) : null; }
    if (m && /^\s*(INSERT|WITH)\b/i.test(stmt)) { x = upsertSyntax(stmt, w); return x ? say(x.at, x.html) : null; }
    return null;
  }
  function again(name) { return " Remove the trigger with " + code("DROP TRIGGER " + name + ";") + ", then create it again."; }
  // Where SQL got stuck in CREATE TRIGGER. w: the word in capitals, or null when the code ends too soon
  function triggerSyntax(stmt, w, msg) {
    var g, begin = stmt.search(/\bBEGIN\b/i), head = begin === -1 ? stmt : stmt.slice(0, begin), body = begin === -1 ? "" : stmt.slice(begin);
    var find = function (re) { return Math.max(0, stmt.search(re)); };
    if (w === null) {
      if (!/incomplete input/i.test(msg)) { return null; }
      if (begin === -1) { return { at: 0, html: "This trigger has no body yet. Write " + code("BEGIN") + ", the statements it runs, then " + code("END;") + "." }; }
      if ((body.match(/\bEND\b/gi) || []).length <= (body.match(/\bCASE\b/gi) || []).length) { return { at: begin, html: "This " + code("BEGIN") + " has no " + code("END") + ". Write " + code("END;") + " after the last statement of the trigger." }; }
      return null;
    }
    if (w === "OR") { return { at: find(/\S/), html: "SQLite has no " + code("OR REPLACE") + " here. Use " + code("DROP TRIGGER") + " first, then " + code("CREATE TRIGGER") + "." }; }
    if (/^(BEFORE|AFTER)$/.test(w) && (g = /\b(INSERT|UPDATE|DELETE)\s+(BEFORE|AFTER)\b/i.exec(head))) { return { at: g.index, html: "Swap these two words: " + code(g[2].toUpperCase() + " " + g[1].toUpperCase()) + "." }; }
    if ((g = new RegExp("\\bTRIGGER\\s+(?:IF\\s+NOT\\s+EXISTS\\s+)?\\w+\\s+" + w.replace(/\W/g, "") + "\\b", "i").exec(head)) && !KW_SET[w] && !/^(BEFORE|AFTER)$/.test(w) && closest(w, ["BEFORE", "AFTER"])) { return { at: g.index + g[0].length - w.length, html: "SQL got stuck at " + code(w) + ". Did you mean " + code(closest(w, ["BEFORE", "AFTER"])) + "?" }; }
    if (/\bWHEN\b/i.test(head) && begin > -1 && (head.match(/\(/g) || []).length > (head.match(/\)/g) || []).length) { return { at: find(/\bWHEN\b/i), html: "A bracket in the " + code("WHEN") + " test is not closed." }; }
    if (w === "INTO" && (g = /\bINSERT\s+INTO\b/i.exec(head))) { return { at: g.index, html: "Here, write " + code("ON") + " before the table name, not INTO: " + code("AFTER INSERT ON order_items") + "." }; }
    if (w === "ON" && (g = /\bTRIGGER\s+(?:IF\s+NOT\s+EXISTS\s+)?\w+\s+ON\b/i.exec(head))) { return { at: g.index, html: "Say when it runs before you name the table: " + code("AFTER INSERT ON order_items") + "." }; }
    if ((g = /\bUPDATE\s+(\w+)(?:\s*,\s*\w+)*\s+ON\b/i.exec(head)) && g[1].toUpperCase() === w) { return { at: g.index, html: "The word " + code("OF") + " is missing. Write " + code("UPDATE OF " + g[1]) + "." }; }
    if ((g = /\b(?:INSERT|DELETE|UPDATE(?:\s+OF\s+\w+(?:\s*,\s*\w+)*)?)\s+(\w+)/i.exec(head)) && g[1].toUpperCase() === w && !/^(ON|OF)$/.test(w)) { return { at: g.index + g[0].length - g[1].length, html: "The word " + code("ON") + " is missing. Write it before the table name: " + code("ON " + g[1]) + "." }; }
    if (/^(UPDATE|INSERT|DELETE|SELECT)$/.test(w) && (g = new RegExp("\\bON\\s+\\w+[\\s\\S]*?\\b" + w + "\\b", "i").exec(head)) && (begin === -1 || !/\bWHEN\b/i.test(head))) { return { at: g.index + g[0].length - w.length, html: "Write " + code("BEGIN") + " on the line before this statement. The trigger's statements go between BEGIN and END." }; }
    if (begin === -1) { return null; }
    if (w === "WHEN" && !/\bCASE\b/i.test(body)) { return { at: begin + body.search(/\bWHEN\b/i), html: code("WHEN") + " goes before " + code("BEGIN") + ", straight after the table name." }; }
    if (w === "IF") { return { at: begin + body.search(/\bIF\b/i), html: "SQLite has no " + code("IF") + " here. Put the test in a " + code("WHEN") + " line before " + code("BEGIN") + "." }; }
    if (w === "SIGNAL") { return { at: begin + body.search(/\bSIGNAL\b/i), html: code("SIGNAL") + " is for MySQL. In SQLite, write " + code("SELECT RAISE(ABORT, 'message');") + "." }; }
    if ((g = /\bRAISE\s*\(\s*['"]/i.exec(body))) { return { at: begin + g.index, html: code("RAISE") + " needs two things: what to do, then the message. Write " + code("RAISE(ABORT, 'message')") + "." }; }
    if (w === "RAISE") { return { at: begin + body.search(/\bRAISE\b/i), html: "Put " + code("SELECT") + " before " + code("RAISE") + ": " + code("SELECT RAISE(ABORT, 'message');") + "." }; }
    if (w === "SET" && (g = /(^|;|\bBEGIN)\s*SET\b/i.exec(body))) { return { at: begin + g.index + g[0].length - 3, html: "In SQLite, a trigger cannot change " + code("NEW") + ". Use an " + code("UPDATE") + " statement on the table." }; }
    if (/^(COMMIT|ROLLBACK|BEGIN)$/.test(w) && new RegExp("\\bBEGIN\\b[\\s\\S]*\\b" + w + "\\b", "i").test(body)) { return { at: begin + body.toUpperCase().lastIndexOf(w), html: "Take out " + code(w) + ". The BEGIN in a trigger does not start a transaction, so only " + code("END;") + " finishes it." }; }
    if (w === "END") {
      if ((g = /\bBEGIN\s+END\b/i.exec(body))) { return { at: begin, html: "There is nothing between " + code("BEGIN") + " and " + code("END") + ". Write at least one statement there." }; }
      g = /[^;\s]\s*\bEND\b/i.exec(body);
      if (g) { return { at: begin + g.index, html: "Put a semicolon at the end of the statement before " + code("END") + "." }; }
    }
    if ((g = /;\s*(END)\s+(\w+)/i.exec(body)) && g[2].toUpperCase() === w) { return { at: begin + g.index + g[0].search(/END/i), html: "Put a semicolon after " + code("END") + ", so SQL knows that the trigger is finished." }; }
    return null;
  }
  // Where SQL got stuck in INSERT ... ON CONFLICT
  function upsertSyntax(stmt, w) {
    var g;
    if (w === "DUPLICATE") { return { at: stmt.search(/\bDUPLICATE\b/i), html: code("ON DUPLICATE KEY UPDATE") + " is for MySQL. In SQLite, write " + code("ON CONFLICT (column) DO UPDATE SET ...") + "." }; }
    if (!(g = /\bON\s+CONFLICT\b/i.exec(stmt))) { return null; }
    var on = g.index, tail = stmt.slice(on).split(";")[0];
    if ((g = /^ON\s+CONFLICT\s+(\w+)/i.exec(tail)) && g[1].toUpperCase() === w && w !== "DO") { return { at: on, html: /^(UPDATE|NOTHING)$/.test(w) ? "The word " + code("DO") + " is missing. Write " + code("DO " + w) + "." : "Put the column in round brackets: " + code("ON CONFLICT (" + g[1] + ")") + "." }; }
    if ((g = /\)\s*(UPDATE|NOTHING)\b/i.exec(tail)) && g[1].toUpperCase() === w) { return { at: on + g.index + g[0].length - w.length, html: "The word " + code("DO") + " is missing. Write " + code("DO " + w) + "." }; }
    if (w === "SET" && (g = /\bDO\s+SET\b/i.exec(tail))) { return { at: on + g.index, html: "Write " + code("DO UPDATE SET") + ". The word UPDATE is missing." }; }
    if ((g = /\bDO\s+UPDATE\s+(\w+)/i.exec(tail)) && g[1].toUpperCase() === w && w !== "SET") { return { at: on + g.index, html: /\bSET\b/i.test(tail) ? "Take out " + code(g[1]) + ". SQL knows the table already, so " + code("SET") + " comes straight after " + code("DO UPDATE") + "." : "Write " + code("SET") + " after " + code("DO UPDATE") + "." }; }
    return null;
  }
  function explain(err, sql, schema) {
    var msg = String(err && err.message || err || ""), at = err && err.at || 0, m;
    var views = schema && schema.views || [];
    var tables = (schema && schema.tables || []).concat(views).map(function (t) { return t.name; });
    var columns = [];
    views.forEach(function (v) { v.columns.forEach(function (c) { if (columns.indexOf(c.name) === -1) { columns.push(c.name); } }); });
    (schema && schema.tables || []).forEach(function (t) { t.columns.forEach(function (c) { if (columns.indexOf(c.name) === -1) { columns.push(c.name); } }); });
    var stmtLine = lineAt(sql, at), steps = stepsIn(sql.slice(at)), never = err && /^(time|rows)$/.test(err.kind) || /out of memory/i.test(msg) ? endlessHelp(sql) : null;
    // Each named step counts as a table with its own columns ("SELECT *" gives those of the table it reads)
    var real = tables;
    if (steps.length) {
      var made = steps.map(function (s) {
        var from = /\bFROM\s+(\w+)/i.exec(s.body), src = from && (schema && schema.tables || []).filter(function (t) { return t.name.toLowerCase() === from[1].toLowerCase(); })[0], names = [];
        s.cols.forEach(function (c) { if (c === "*") { (src ? src.columns : []).forEach(function (x) { names.push(x.name); }); } else { names.push(c); } });
        return { name: s.name, columns: names.map(function (c) { return { name: c }; }) };
      });
      schema = { tables: made.concat(schema && schema.tables || []), views: views };
      tables = made.map(function (t) { return t.name; }).concat(tables);
      made.forEach(function (t) { t.columns.forEach(function (c) { if (columns.indexOf(c.name) === -1) { columns.push(c.name); } }); });
    }
    if (never) { return { line: never.line, html: never.html + (err.kind === "time" ? " The database was reset." : "") }; }
    if (err && err.kind === "rows") { return { line: 0, html: "Your query makes more than 250,000 rows, so it was stopped. Look for a join with no ON line, or a test that is missing." }; }
    if (/out of memory/i.test(msg)) { return { line: 0, html: "Your query needed too much memory, so it was stopped. Look for a mistake that makes it far too big, then press Reset database." }; }
    if (err && err.kind === "time") {
      return { line: 0, html: "Your query took too long, so it was stopped. Check for a mistake that makes it far too big, then run it again. The database was reset." };
    }
    if (err && err.kind === "blocked") {
      return { line: lineOfWord(sql, err.word), html: code(err.word) + " is not used in this course, so it is switched off here. Take it out and run again." };
    }
    var trig = triggerHelp(err, sql, at, schema);
    if (trig) { return trig; }
    if ((m = /no such table: (?:main\.)?([\w.]+)/i.exec(msg))) {
      var t = closest(m[1], tables), old = stepsIn(sql.slice(0, at)).some(function (s) { return s.name.toLowerCase() === m[1].toLowerCase(); });
      if (old) { return { line: lineOfWord(sql, m[1], at) || stmtLine, html: "The step " + code(m[1]) + " worked only in the query above, which ended at its semicolon. Write the step again in this query." }; }
      if (!t && /sql-course-3/.test(G.location && G.location.pathname || "")) { return { line: lineOfWord(sql, m[1], at) || stmtLine, html: "There is no table or step called " + code(m[1]) + ". A step works only in the query that has its " + code("WITH") + ". For a table, check the Tables panel." }; }
      return { line: lineOfWord(sql, m[1], at) || stmtLine, html: "There is no table called " + code(m[1]) + "." +
        (t ? " Did you mean " + code(t) + "?" : " Check the spelling in the Tables panel.") };
    }
    if ((m = /no such column: ([\w.]+)/i.exec(msg))) {
      var fromStep = stepColumnHelp(m[1], sql.slice(at), { tables: (schema && schema.tables || []).slice(steps.length) });
      if (fromStep) { return { line: lineAt(sql, at + Math.max(steps.end, lineOfIndex(sql.slice(at), m[1], steps.end))), html: fromStep }; }
      var derived = derivedHelp(m[1], sql.slice(at));
      if (derived) { return { line: lineOfWord(sql, m[1], at) || stmtLine, html: derived }; }
      var inStep = steps.filter(function (s) { return s.recursive && s.cols.indexOf(m[1]) === -1 && new RegExp("\\bUNION\\b[\\s\\S]*\\b" + m[1].replace(".", "\\.") + "\\b", "i").test(s.body); })[0];
      if (inStep && /^[A-Za-z]\w*$/.test(m[1])) { return { line: lineAt(sql, at + inStep.at + inStep.body.search(/\bSELECT\b/i)), html: "The step " + code(inStep.name) + " has no column called " + code(m[1]) + ". Name it in the first SELECT with AS, like " + code("SELECT 1 AS " + m[1]) + "." }; }
      var dotted = dottedHelp(m[1], steps.length && lineOfIndex(sql.slice(at), m[1], steps.end) > -1 ? sql.slice(at + steps.end) : sql.slice(at), schema, tables);
      if (dotted) { return { line: lineOfWord(sql, m[1], at) || stmtLine, html: dotted }; }
      var name = m[1].replace(/^\w+\./, ""), c = closest(name, columns);
      // SELECT AVG(price) OVER () AS average, price - average: a new column's name does not work inside the same SELECT
      if (/\bOVER\b/i.test(blank(sql).slice(at)) && new RegExp("\\bAS\\s+" + name + "\\b", "i").test(blank(sql).slice(at))) { return { line: lineOfWord(sql, name, at) || stmtLine, html: "The name " + code(name) + " is made in this SELECT, so you cannot use it here yet. Write the whole function again, or make " + code(name) + " in a named step first." }; }
      if (/^NU+L*$/i.test(name)) { return { line: lineOfWord(sql, name, at) || stmtLine, html: "There is no column called " + code(name) + ". Did you mean " + code("NULL") + "?" }; }
      var isWord = /^[A-Za-z]+$/.test(name) && !c;
      return { line: lineOfWord(sql, name, at) || stmtLine, html: "There is no column called " + code(name) + "." +
        (c ? " Did you mean " + code(c) + "?" : isWord ? " If it is text, put it in single quotes, like " + code("'" + name + "'") + ". If it is a column, check the Tables panel." : " Check the spelling in the Tables panel.") };
    }
    if ((m = /table (\w+) has no column named (\w+)/i.exec(msg))) {
      var c2 = closest(m[2], columns);
      return { line: lineOfWord(sql, m[2], at) || stmtLine, html: "The table " + code(m[1]) + " has no column called " + code(m[2]) + "." + (c2 ? " Did you mean " + code(c2) + "?" : "") };
    }
    if ((m = /near "([^"]*)": syntax error/i.exec(msg))) {
      var word = m[1], kw = /^[A-Za-z]+$/.test(word) && !KW_SET[word.toUpperCase()] ? closest(word.toUpperCase(), KEYWORDS) : "";
      var line = lineOfWord(sql, word, at) || stmtLine;
      var pre = blank(sql).slice(0, lineOfIndex(sql, word, at));
      var pattern = windowSyntax(blank(sql).slice(at)) || setHelp(blank(sql).slice(at), word) || withHelp(blank(sql).slice(at), word) || ruleHelp(blank(sql).slice(at), word) || patternHelp(blank(sql).slice(at), word) || caseHelp(blank(sql).slice(at)) || twoSelects(blank(sql).slice(at), word);
      if (pattern) { return { line: lineAt(sql, at + pattern.at), html: pattern.html }; }
      // SQLite names only the word it got stuck at. If that word is also in the SELECT line, the first one is the wrong place to look,
      // so mistakes after GROUP or BY are found by their own pattern
      if (/^[A-Za-z_]\w*$/.test(word) && !KW_SET[word.toUpperCase()]) {
        var stmt = blank(sql).slice(at), g = new RegExp("\\bGROUP\\s+" + word + "\\b", "i").exec(stmt);
        if (g) { return { line: lineAt(sql, at + g.index), html: code("GROUP BY") + " is two words. Add " + code("BY") + " before " + code(word) + "." }; }
        g = new RegExp("\\b(?:GROUP|ORDER)\\s+BY\\s[^;]*?([A-Za-z_]\\w*)\\s+" + word + "\\b", "i").exec(stmt);
        var typo = g && kw && /\n\s*\w+$/.test(g[0]);   // a misspelt keyword at the start of the next line, such as HAVNG: said below
        if (g && !typo && !KW_SET[g[1].toUpperCase()]) { return { line: lineAt(sql, at + g.index + g[0].length - 1), html: "There is no comma between " + code(g[1]) + " and " + code(word) + ". Put a comma between the columns." }; }
      }
      if (/^BY$/i.test(word)) {
        var by = /([A-Za-z_]\w*)\s*$/.exec(pre), meant = by && !/^(GROUP|ORDER)$/i.test(by[1]) ? closest(by[1].toUpperCase(), ["GROUP", "ORDER"]) : "";
        if (meant) { return { line: line, html: "SQL got stuck at " + code(by[1]) + ". Did you mean " + code(meant + " BY") + "?" }; }
      }
      if (word === "-") { return { line: line, html: "A comment starts with two dashes, " + code("--") + ". One dash is a minus sign, so SQL got stuck at it." }; }
      var side = /^(AS|ON)$/i.test(word) && /\b(LEFT|INNER)\s+(?!JOIN\b|OUTER\b)\w+\s+(?:\w+\s+)?(?:AS|ON)\b/i.exec(blank(sql).slice(at));   // LEFT orders, or a misspelt JOIN
      if (side) { return { line: lineAt(sql, at + side.index), html: code(side[1].toUpperCase()) + " must be followed by " + code("JOIN") + ". Write " + code(side[1].toUpperCase() + " JOIN") + ", then the table name." }; }
      var joinWord = /^[A-Za-z]+$/.test(word) && new RegExp("\\b" + word + "\\s+JOIN\\b", "i").test(blank(sql).slice(at)) && closest(word.toUpperCase(), ["INNER", "LEFT", "CROSS"]);   // CROS JOIN
      if (joinWord && !KW_SET[word.toUpperCase()]) { return { line: line, html: "Is " + code(word) + " a spelling mistake? Did you mean " + code(joinWord + " JOIN") + "?" }; }
      if (/^[A-Za-z_]\w*$/.test(word) && /\bAS\s+\w+\s*$/i.test(pre)) { return { line: line, html: "An alias is one word, but SQL got stuck at " + code(word) + ". Join the words with an underscore, like " + code("game_name") + "." }; }
      if (/^FROM$/i.test(word) && /\bLIMIT\b/i.test(pre)) { return { line: lineOfWord(sql, "LIMIT") || line, html: code("LIMIT") + " must come after " + code("FROM") + ". It is the last line of the query." }; }
      var late;   // JOIN, GROUP BY, WHERE and HAVING written after a clause that must come later
      if (/^(INNER|LEFT|JOIN)$/i.test(word) && (late = /\b(WHERE|GROUP\s+BY|HAVING|ORDER\s+BY|LIMIT)\b/i.exec(pre.slice(at)))) { return { line: line, html: "Finish the join first. " + code("JOIN") + " and " + code("ON") + " must come before " + code(late[1].toUpperCase()) + "." }; }
      if (/^GROUP$/i.test(word) && (late = /\b(HAVING|ORDER\s+BY|LIMIT)\b/i.exec(pre.slice(at)))) { return { line: line, html: code("GROUP BY") + " must come before " + code(late[1].toUpperCase()) + ". Move the GROUP BY line up." }; }
      if (/^WHERE$/i.test(word) && (late = /\b(GROUP\s+BY|HAVING|ORDER\s+BY)\b/i.exec(pre.slice(at)))) { return { line: line, html: code("WHERE") + " must come before " + code(late[1].toUpperCase()) + "." + (/^ORDER/i.test(late[1]) ? "" : " It filters rows before they are grouped. To filter groups, use " + code("HAVING") + ".") }; }
      if (/^HAVING$/i.test(word) && (late = /\b(ORDER\s+BY|LIMIT)\b/i.exec(pre.slice(at)))) { return { line: line, html: code("HAVING") + " must come before " + code(late[1].toUpperCase()) + ". It goes straight after GROUP BY." }; }
      if (/^DISTINCT$/i.test(word) && !/\bSELECT\s*$/i.test(pre)) { return { line: line, html: code("DISTINCT") + " goes straight after " + code("SELECT") + ", before the column names." }; }
      if (/^[A-Za-z_]\w*$/.test(word) && /\bCREATE\s+TABLE\s+(IF\s+NOT\s+EXISTS\s+)?\w+\s*$/i.test(pre)) { return { line: line, html: "A table name is one word, but SQL got stuck at " + code(word) + ". Join the words with an underscore, like " + code("my_pets") + "." }; }
      if (word === ";") {
        var stuckText = blank(sql).slice(at, lineOfIndex(sql, word, at));
        if ((stuckText.match(/\(/g) || []).length > (stuckText.match(/\)/g) || []).length) { return { line: line, html: "A bracket is not closed. Every opening bracket " + code("(") + " needs a closing bracket " + code(")") + "." }; }
      }
      if (word === ")" && /,\s*$/.test(pre)) { return { line: line, html: "There is a comma just before the closing bracket. Take out the comma after the last column." }; }
      if (kw) { return { line: line, html: "SQL got stuck at " + code(word) + ". Did you mean " + code(kw) + "?" }; }
      if (/^\s*$/.test(blank(sql).slice(at, Math.max(at, lineOfIndex(sql, word, at)))) && /^[A-Za-z]+$/.test(word)) {
        return { line: line, html: "SQL got stuck at the first word, " + code(word) + ". A query that reads data starts with " + code("SELECT") + ", then " + code("FROM") + "." +
          (/^[ \t]*--.*\bSELECT\b/im.test(sql) ? " A line that starts with " + code("--") + " is a comment, so SQL ignores it. Is your SELECT line one?" : "") };
      }
      var prevWord = /(\w+)\s*$/.exec(blank(sql).slice(0, lineOfIndex(sql, word, at)));
      if (KW_SET[word.toUpperCase()] && prevWord && /^(FROM|INTO|UPDATE|TABLE|JOIN)$/i.test(prevWord[1])) {
        var tb = closest(word, tables);
        return { line: line, html: code(word) + " is an SQL keyword, so it cannot be a table name here." + (tb ? " Did you mean " + code(tb) + "?" : " Check the Tables panel.") };
      }
      var stuckAt = blank(sql).slice(at).search(new RegExp("\\b" + word.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b", "i"));
      var before = stuckAt === -1 ? "" : blank(sql).slice(at, at + stuckAt);
      if (/^[A-Za-z_]\w*$/.test(word) && !KW_SET[word.toUpperCase()] && /\bSELECT\b/i.test(before) && !/\bFROM\b/i.test(before)) {
        return { line: line, html: "SQL got stuck at " + code(word) + ". Is " + code("FROM") + " missing before it?" };
      }
      if (word === ",") { return { line: line, html: "SQL got stuck at a comma. Check for a comma that should not be there, such as one just before FROM." }; }
      if ((/^FROM$/i.test(word) || (/^AS$/i.test(word) && !/\bFROM\b/i.test(pre.slice(at)))) && (pre.slice(at).match(/\(/g) || []).length > (pre.slice(at).match(/\)/g) || []).length) {
        return { line: line, html: "A bracket is not closed before " + code(word.toUpperCase()) + ". Every opening bracket " + code("(") + " needs a closing bracket " + code(")") + "." };
      }
      if (word === "FROM" || word === "from") { return { line: line, html: "SQL got stuck at " + code("FROM") + ". Check the line before it: a comma at the end of the column list, or a missing column name, causes this." }; }
      return { line: line, html: "SQL got stuck at " + code(word) + ". Check that word and the one just before it: a missing comma, a missing quote mark or a misspelt keyword causes this." };
    }
    if (/incomplete input/i.test(msg)) {
      var lines = sql.replace(/\s+$/, "").split("\n").length;
      var early = steps.length && steps[steps.length - 1].closed && withHelp(blank(sql).slice(at).replace(/\s+$/, ""), "");
      if (early) { return { line: lineAt(sql, at + early.at), html: early.html }; }
      return { line: lines, html: "Your query ends too soon. Check for a missing closing quote mark " + code("'") + " or bracket " + code(")") + ", or an unfinished line." };
    }
    if (/unrecognized token: "?(.)/i.test(msg)) {
      var tok = /unrecognized token: "?([^"]*)"?/i.exec(msg)[1];
      var smart = /[\u2018\u2019\u201C\u201D]/.test(tok);
      return { line: lineOfWord(sql, tok.slice(0, 1), at) || stmtLine, html: smart ? "Curly quote marks do not work in SQL. Use the straight quote " + code("'") + " (the key next to Enter)."
        : "SQL does not understand " + code(tok) + ". Check for a quote mark that is not closed, or a symbol that should not be there." };
    }
    var doing = (/^\s*(\w+)/.exec(blank(sql).slice(at)) || ["", ""])[1].toUpperCase();   // the statement that failed: DELETE, UPDATE...
    if ((m = /UNIQUE constraint failed: ([\w.]+(?:, [\w.]+)+)/i.exec(msg))) {
      return { line: stmtLine, html: "Another row already has the same values in " + m[1].split(", ").map(code).join(" and ") + ". This table allows each pair only once." };
    }
    if ((m = /UNIQUE constraint failed: ([\w.]+)/i.exec(msg))) {
      return { line: stmtLine, html: "The value in " + code(m[1]) + " is already used in another row, and that column must be different in every row." };
    }
    if (doing === "DELETE" && (m = /NOT NULL constraint failed: ([\w.]+)/i.exec(msg))) {
      return { line: stmtLine, html: code("ON DELETE SET NULL") + " tries to empty " + code(m[1]) + ", but that column is " + code("NOT NULL") + ". Take NOT NULL off the foreign key column." };
    }
    if ((m = /foreign key mismatch - "?(\w+)"? referencing "?(\w+)/i.exec(msg))) {
      return { line: stmtLine, html: "The foreign key in " + code(m[1]) + " must point to the primary key of " + code(m[2]) + ". Check the column name after " + code("REFERENCES") + "." };
    }
    if ((m = /NOT NULL constraint failed: ([\w.]+)/i.exec(msg))) {
      return { line: stmtLine, html: "The column " + code(m[1]) + " must have a value. Give it one." };
    }
    if (/FOREIGN KEY constraint failed/i.test(msg)) {
      return { line: stmtLine, html: doing === "UPDATE" ? "A foreign key would point to a row that does not exist. Check the new number, and check that no other rows use the old one."
        : doing === "DELETE" || doing === "DROP" ? "Rows in another table still point to this one, so it cannot be removed. Deal with those rows first."
        : "A foreign key points to a row that does not exist. Use a number that is in the other table." };
    }
    if ((m = /CHECK constraint failed: (.+)$/i.exec(msg))) {
      return { line: stmtLine, html: "The value breaks this table's rule: " + code(m[1]) + ". Use a value that passes the CHECK." };
    }
    if ((m = /circular reference: (\w+)/i.exec(msg))) {
      return { line: lineOfWord(sql, m[1], at) || stmtLine, html: real.some(function (t) { return t.toLowerCase() === m[1].toLowerCase(); }) ? "The step has the same name as the table " + code(m[1]) + ". Give the step a name of its own."
        : steps.some(function (s) { return s.name.toLowerCase() === m[1].toLowerCase() && /\bUNION\b/i.test(s.body); }) ? "The second SELECT can use the name " + code(m[1]) + " only once, straight after " + code("FROM") + " or " + code("JOIN") + ", and not in a subquery."
        : "The step " + code(m[1]) + " reads from itself, but it has no starting row. Write a first SELECT, then " + code("UNION ALL") + ", then the SELECT that uses " + code(m[1]) + "." };
    }
    if ((m = /duplicate WITH table name: (\w+)/i.exec(msg))) {
      return { line: lineOfWord(sql, m[1], at) || stmtLine, html: "Two steps are both called " + code(m[1]) + ". Give each step its own name." };
    }
    if ((m = /SELECTs to the left and right of (.+) do not have the same number of result columns/i.exec(msg))) {
      return { line: lineOfWord(sql, m[1].split(" ")[0], at) || stmtLine, html: "The two SELECTs around " + code(m[1]) + " must give the same number of columns." };
    }
    if ((m = /(ORDER BY|LIMIT) clause should come after (.+) not before/i.exec(msg))) {
      return { line: lineOfWord(sql, m[1].split(" ")[0], at) || stmtLine, html: "Move " + code(m[1]) + " to the very end, after the last SELECT. It works on the whole list, so you write it once." };
    }
    if (/ORDER BY term does not match any column in the result set/i.test(msg)) {
      return { line: lineOfWord(sql, "ORDER", at) || stmtLine, html: "After two SELECTs, ORDER BY can use only the column names of the first one. Check the name, or give the column a name with " + code("AS") + " in the first SELECT." };
    }
    if ((m = /bad JSON path: '(.*)'/i.exec(msg))) {
      return { line: lineOfWord(sql, "JSON_EXTRACT", at) || stmtLine, html: "The path " + code("'" + m[1] + "'") + " is not right. A path starts with a dollar sign and a dot, like " + code("'$." + (/^\W*(\w+)/.exec(m[1]) || ["", "name"])[1] + "'") + "." };
    }
    if (/malformed JSON/i.test(msg)) {
      return { line: lineOfWord(sql, "JSON_EXTRACT", at) || stmtLine, html: "SQL cannot read this JSON. Check the curly brackets, the double quotes, the colon after each key, and the comma between the pairs." };
    }
    if ((m = /wrong number of arguments to function (TRIM|LOWER|REPLACE|SUBSTR)\b/i.exec(msg))) {
      return { line: lineOfWord(sql, m[1], at) || stmtLine, html: code(m[1].toUpperCase()) + " needs " + { TRIM: "one thing in its brackets: the text, like " + code("TRIM(city)"), LOWER: "one thing in its brackets: the text, like " + code("LOWER(city)"),
        REPLACE: "3 things: the text, what to find, and what to put there, like " + code("REPLACE(spent, '$', '')"), SUBSTR: "3 things: the text, where to start, and how many characters, like " + code("SUBSTR(joined, 7, 4)") }[m[1].toUpperCase()] + "." };
    }
    if (/recursive aggregate queries not supported/i.test(msg)) {
      return { line: stmtLine, html: "A total such as COUNT or SUM cannot go inside the recursive part. Finish the step first, then use the total in the main query." };
    }
    if ((m = /(?:recursive reference in a subquery|multiple (?:recursive )?references to recursive table|multiple recursive references): (\w+)/i.exec(msg))) {
      return { line: stmtLine, html: "The second SELECT can use the name " + code(m[1]) + " only once, straight after " + code("FROM") + " or " + code("JOIN") + ", and not in a subquery." };
    }
    if (/within a transaction/i.test(msg)) {
      return { line: stmtLine, html: "A transaction is already open. End it with " + code("COMMIT") + " or " + code("ROLLBACK") + " before you " + code("BEGIN") + " another." };
    }
    if ((m = /cannot (commit|rollback) - no transaction is active/i.exec(msg))) {
      return { line: stmtLine, html: "There is no open transaction to " + (/commit/i.test(m[1]) ? "save" : "undo") + ". Start one with " + code("BEGIN") + " first." };
    }
    if ((m = /cannot modify (\w+) because it is a view/i.exec(msg))) {
      return { line: stmtLine, html: code(m[1]) + " is a view: a saved query, not a table. Change the rows in the real table." };
    }
    if ((m = /(?:view|index) (\w+) already exists/i.exec(msg))) {
      return { line: stmtLine, html: "The name " + code(m[1]) + " is already used. Pick another name, or press Reset database to start again." };
    }
    if ((m = /use DROP (VIEW|TABLE) to delete (?:view|table) (\w+)/i.exec(msg))) {
      return { line: stmtLine, html: code(m[2]) + " is a " + m[1].toLowerCase() + ", so use " + code("DROP " + m[1].toUpperCase()) + "." };
    }
    if (/views may not be indexed/i.test(msg)) {
      return { line: stmtLine, html: "A view has no rows of its own, so it cannot have an index. Put the index on the base table." };
    }
    if ((m = /no such (view|index): (\w+)/i.exec(msg))) {
      return { line: lineOfWord(sql, m[2], at) || stmtLine, html: "There is no " + m[1] + " called " + code(m[2]) + ". Check the spelling in the Tables panel." };
    }
    var win = windowMessage(msg, blank(sql).slice(at));
    if (win) { return { line: lineAt(sql, at + Math.max(0, win.at)), html: win.html }; }
    if (/row value misused/i.test(msg)) {
      return { line: stmtLine, html: "One value is compared with several columns. Ask for one column after the " + code("SELECT") + " in brackets." };
    }
    if ((m = /sub-select returns (\d+) columns - expected 1/i.exec(msg))) {
      return { line: stmtLine, html: "The query in brackets gives " + m[1] + " columns, but only 1 fits here. Ask for one column after its " + code("SELECT") + "." };
    }
    if (/aggregate functions are not allowed in the GROUP BY/i.test(msg)) {
      return { line: lineOfWord(sql, "GROUP", at) || stmtLine, html: "Group by a column, such as " + code("genre") + ", not by a total such as COUNT or SUM." };
    }
    if (/HAVING clause on a non-aggregate query|GROUP BY clause is required before HAVING/i.test(msg)) {
      return { line: lineOfWord(sql, "HAVING", at) || stmtLine, html: code("HAVING") + " needs groups. Add a " + code("GROUP BY") + " line before it, or use " + code("WHERE") + " to filter rows." };
    }
    if ((m = /table (\w+) already exists/i.exec(msg))) {
      return { line: stmtLine, html: "A table called " + code(m[1]) + " already exists. Use another name, or press Reset database to start again." };
    }
    if ((m = /duplicate column name: (\w+)/i.exec(msg))) {
      if (/^\s*ALTER\s+TABLE\b/i.test(sql.slice(at))) { return { line: stmtLine, html: "The table has a column called " + code(m[1]) + " already. Press Reset database to start again." }; }
      return { line: stmtLine, html: "Two columns are both called " + code(m[1]) + ". Give each column its own name." };
    }
    if (/AUTOINCREMENT is only allowed on an INTEGER PRIMARY KEY/i.test(msg)) {
      return { line: stmtLine, html: code("AUTOINCREMENT") + " only works on a column whose type is exactly " + code("INTEGER") + ", followed by " + code("PRIMARY KEY") + ". Write INTEGER, not INT." };
    }
    if (/Cannot add a NOT NULL column with default value NULL/i.test(msg)) {
      return { line: stmtLine, html: "The rows that are already there would have nothing in a NOT NULL column. Add a " + code("DEFAULT") + " value, such as " + code("DEFAULT 0") + "." };
    }
    if (/datatype mismatch/i.test(msg)) {
      return { line: stmtLine, html: "A value is the wrong type for its column, such as text in a whole-number primary key." };
    }
    if ((m = /table "?(\w+)"? has more than one primary key/i.exec(msg))) {
      return { line: stmtLine, html: "A table has only one primary key. To use two columns, write " + code("PRIMARY KEY (first, second)") + " after the last column." };
    }
    if ((m = /(\d+) values for (\d+) columns/i.exec(msg))) {
      return { line: stmtLine, html: "You gave " + m[1] + " values for " + m[2] + " columns. Give one value for each column." };
    }
    if ((m = /table (\w+) has (\d+) columns but (\d+) values were supplied/i.exec(msg))) {
      return { line: stmtLine, html: "You gave " + m[3] + " values, but the " + code(m[1]) + " table has " + m[2] + " columns. Give one value for each column." };
    }
    if (/ambiguous column name: (\w+)/i.test(msg)) {
      var amb = /ambiguous column name: (?:\w+\.)?(\w+)/i.exec(msg)[1];
      // A self join: the same table twice, so the two copies need two short names
      var ambUses = namesInQuery(sql.slice(at), tables), twin = ambUses.filter(function (u, i) { return ambUses.some(function (v, k) { return k < i && v.table === u.table && !/\bSELECT\b|;/i.test(blank(sql.slice(at)).slice(v.at, u.at)); }); })[0];
      if (twin && (schema && schema.tables || []).some(function (t) { return t.name === twin.table && t.columns.some(function (c) { return c.name === amb; }); })) {
        var first = ambUses.filter(function (u) { return u.table === twin.table; })[0];
        return { line: lineOfWord(sql, amb, at) || stmtLine, html: first.as === twin.as || first.as === first.table || twin.as === twin.table
          ? "This query uses the " + code(twin.table) + " table twice. Give each copy its own short name, like " + code(twin.table + " AS a") + " and " + code(twin.table + " AS b") + ", and put the short name in front of every column."
          : "Both copies of " + code(twin.table) + " have a column called " + code(amb) + ". Put a short name in front, like " + code(first.as + "." + amb) + " or " + code(twin.as + "." + amb) + "." };
      }
      var ambTable = "games";
      (schema && schema.tables || []).some(function (t) {
        var has = t.columns.some(function (c) { return c.name === amb; });
        if (has && new RegExp("\\b" + t.name + "\\b", "i").test(sql)) { ambTable = t.name; return true; }
        return false;
      });
      var ambName = (namesInQuery(sql.slice(at), tables).filter(function (u) { return u.table === ambTable; })[0] || { as: ambTable }).as;   // its short name, if it has one
      return { line: lineOfWord(sql, amb, at) || stmtLine, html: "Two tables have a column called " + code(amb) + ". Put the table name in front, like " + code(ambName + "." + amb) + "." };
    }
    if ((m = /no such function: (\w+)/i.exec(msg))) {
      var fn = closest(m[1].toUpperCase(), Object.keys(FUNCS));
      return { line: lineOfWord(sql, m[1], at) || stmtLine, html: "SQL has no function called " + code(m[1]) + "." + (fn ? " Did you mean " + code(fn) + "?" : " Check the spelling.") };
    }
    if (/wrong number of arguments to function COALESCE/i.test(msg)) {
      return { line: lineOfWord(sql, "COALESCE", at) || stmtLine, html: code("COALESCE") + " needs at least two values: the column, a comma, then what to show in place of NULL." };
    }
    if (/misuse of aggregate/i.test(msg)) {
      var inner = /\b(?:AVG|SUM|MIN|MAX|COUNT)\s*\(\s*(?:AVG|SUM|MIN|MAX|COUNT)\s*\(/i.exec(blank(sql).slice(at));
      if (inner) { return { line: lineAt(sql, at + inner.index), html: "One total cannot go inside another. Work out the inside one first, in a subquery in " + code("FROM") + "." }; }
      var compared = /[=<>]\s*((?:AVG|SUM|MIN|MAX|COUNT)\s*\([^)]*\))/i.exec(blank(sql).slice(at));
      if (compared && /sql-course-[23]/.test(G.location && G.location.pathname || "")) {   // subqueries are not taught in SQL Basic
        return { line: lineAt(sql, at + compared.index), html: code(compared[1]) + " cannot go straight into WHERE. Put it in a subquery, like " + code("(SELECT " + compared[1] + " FROM ...)") + "." };
      }
      return { line: lineOfWord(sql, "WHERE", at) || stmtLine, html: "A total such as COUNT or SUM cannot go in WHERE. " + (/\bGROUP\s+BY\b/i.test(blank(sql)) ? "To test each group, use " + code("HAVING") + " after GROUP BY." : "Use it after SELECT instead.") };
    }
    if (/readonly|read-only/i.test(msg)) {
      return { line: stmtLine, html: "The big data set is read only: you can search it with SELECT, but not change it." };
    }
    return { line: stmtLine, html: "SQLite says: " + esc(msg) + "." };
  }

  // A short text for the result area when a query stops with an error
  function errorText(err) {
    if (err && err.kind === "time") { return "Stopped: the query took too long."; }
    if (err && err.kind === "stopped") { return "Stopped."; }
    if (err && err.kind === "rows") { return "Stopped: the query makes more than 250,000 rows."; }
    if (err && /out of memory/i.test(String(err.message))) { return "Stopped: the query needed too much memory."; }
    if (err && err.kind === "blocked") { return err.word + " is switched off in this course."; }
  if (err && err.kind === "data") { return String(err.message); }
  if (err && /readonly|read-only|query_only/i.test(String(err.message))) { return "The big data set is read only: you can search it, but not change it."; }
    if (err && err.trigger) { return "A trigger stopped this change: " + err.message; }
    return "Error: " + String(err && err.message || err);
  }

  // Mistakes found by reading the code (before or after a run). Each: { line, html, tip } (a tip is shown but not counted).
  function problems(sql) {
    var out = [], text = blank(sql), m;
    if ((m = /[\u2018\u2019\u201C\u201D]/.exec(sql))) {
      out.push({ line: lineAt(sql, m.index), html: "Curly quote marks do not work in SQL. Use the straight quote " + code("'") + "." });
    }
    var dq = /"/.exec(text);
    if (dq) {
      out.push({ line: lineAt(sql, dq.index), tip: true, html: "Put text in single quotes, like " + code("'Racing'") + ". Double quotes are for names in SQL." });
    }
    if (/\S/.test(text) && !/;$/.test(text.replace(/\s+$/, ""))) {
      out.push({ line: sql.replace(/\s+$/, "").split("\n").length, tip: true, html: "End your query with a semicolon " + code(";") + "." });
    }
    return out;
  }

  /* ---------- 3. Marking (in the worker) ---------- */

  // A value as text for comparing: numbers rounded to 6 places (so 0.1 + 0.2 equals 0.3), null as a marker
  function norm(v) {
    if (v === null || v === undefined) { return "\u0000null"; }
    if (typeof v === "number") { return String(Math.round(v * 1e6) / 1e6); }
    if (v instanceof Uint8Array) { return "\u0000blob" + v.length; }
    return String(v);
  }
  function rowKey(row) { return JSON.stringify(row.map(norm)); }
  function sameRows(a, b, ordered) {   // a, b: arrays of rows (arrays of values)
    if (a.length !== b.length) { return false; }
    var ka = a.map(rowKey), kb = b.map(rowKey);
    if (!ordered) { ka.sort(); kb.sort(); }
    for (var i = 0; i < ka.length; i++) { if (ka[i] !== kb[i]) { return false; } }
    return true;
  }
  // The same columns in any order: puts each table's columns in a fixed order (by their sorted values) before comparing
  function reorderColumns(set) {
    var cols = set.columns.map(function (c, k) { return { k: k, key: JSON.stringify(set.rows.map(function (r) { return norm(r[k]); }).sort()) }; });
    cols.sort(function (x, y) { return x.key < y.key ? -1 : x.key > y.key ? 1 : 0; });
    return set.rows.map(function (r) { return cols.map(function (c) { return r[c.k]; }); });
  }
  function rowsWord(n) { return n === 1 ? "1 row" : n.toLocaleString("en-GB") + " rows"; }
  function colsWord(n) { return n === 1 ? "1 column" : n + " columns"; }

  function workKey(t) { return t.do + "\n" + t.see; }
  /* Marks a task. mine and goal are runs of the learner's code and of the solution, each on a fresh copy of the database:
     { error, last: { columns, rows } (every row of the last result table, or null), after: { query: rows } (table_state queries), tries: { statement: error or "" } (refuses), saidNo: { statement: true } (a trigger's own message), works: { try: { rows, error } } (trigger_works), triggers: how many,
       tables and views: { name: [columns] }, indexes: [{ table, columns }] (for schema_has, view_has and index_has) }. Returns [{ ok, message }] in the order of checks. */
  function mark(checks, sql, mine, goal) {
    var tooBig = mine.error && (mine.error.kind === "rows" || /out of memory/i.test(mine.error.message));
    var failed = tooBig ? "Your query makes far too many rows, so it was stopped. " + (endless(sql) ? (endless(sql).kind === "join" ? "Check the ON line of the recursive query: it finds the same rows again and again." : "A recursive query needs a stopping rule, such as WHERE n < 10.") : "Look for a join with no ON line, or a test that is missing.")
      : mine.error ? "Your code stopped with an error, so this could not be checked. Read the yellow box under your code." : "";
    return checks.map(function (c) {
      var ok = false, message = c.fail, got = mine.last, want = goal.last;
      switch (c.type) {
        case "uses":
          var words = c.any || [c.word];
          ok = words.some(function (w) { return countUses(sql, w) >= (c.min || 1); });
          return { ok: ok, message: message };
        case "runs":
          return { ok: !mine.error, message: message };
      }
      if (failed) { return { ok: false, message: failed }; }
      switch (c.type) {
        case "result_equals":
          if (!got) { return { ok: false, message: c.fail + " Your code did not make a result table." }; }
          if (!want) { return { ok: false, message: "This task's answer could not be worked out. Press Reset database and try again." }; }
          if (got.columns.length !== want.columns.length) {
            return { ok: false, message: c.fail + " Your result has " + colsWord(got.columns.length) + "; the answer has " + colsWord(want.columns.length) + "." };
          }
          ok = c.col_order === false ? sameRows(reorderColumns(got), reorderColumns(want), !!c.order) : sameRows(got.rows, want.rows, !!c.order);
          if (!ok && got.rows.length !== want.rows.length) {
            message = c.fail + " Your result has " + rowsWord(got.rows.length) + "; the answer has " + rowsWord(want.rows.length) + ".";
          } else if (!ok && c.order && sameRows(got.rows, want.rows, false)) {
            message = c.fail + " You have the right rows, but in the wrong order.";
          }
          break;
        case "columns_are":
          if (!got) { return { ok: false, message: c.fail + " Your code did not make a result table." }; }
          var have = got.columns.map(function (x) { return String(x).toLowerCase(); }), need = c.columns.map(function (x) { return String(x).toLowerCase(); });
          ok = have.length === need.length && (c.order === false ? have.slice().sort().join("|") === need.slice().sort().join("|") : have.join("|") === need.join("|"));
          if (!ok) { message = c.fail + " Your columns: " + (got.columns.join(", ") || "none") + "."; }
          break;
        case "row_count":
          if (!got) { return { ok: false, message: c.fail + " Your code did not make a result table." }; }
          var n = got.rows.length;
          ok = ("is" in c ? n === c.is : true) && ("min" in c ? n >= c.min : true) && ("max" in c ? n <= c.max : true);
          if (!ok) { message = c.fail + " Your result has " + rowsWord(n) + "."; }
          break;
        case "table_state":
          var a = mine.after && mine.after[c.query], b = goal.after && goal.after[c.query];
          ok = !!a && !!b && a.error === undefined && sameRows(a.rows, b.rows, !!c.order);
          break;
        case "refuses":   // the learner's table must refuse each "refuse" statement because of a rule, and accept each "allow" one
          var said = mine.tries || {};
          ok = (c.refuse || []).every(function (q) { return /constraint failed/i.test(said[q] || "") || !!(mine.saidNo && mine.saidNo[q]); }) && (c.allow || []).every(function (q) { return said[q] === ""; });
          break;
        case "trigger_works":   // each "do" (hidden statements that fire the trigger) must leave the same rows in "see" as the solution's trigger does
          var bad = (c.tries || []).filter(function (t) {
            var a = mine.works && mine.works[workKey(t)], b = goal.works && goal.works[workKey(t)];
            return !(a && b && !a.error && sameRows(a.rows, b.rows, false));
          })[0];
          ok = !bad;
          if (bad && !mine.triggers) { message = c.fail + " There is no trigger yet."; }
          else if (bad && mine.works[workKey(bad)].error) { message = c.fail + " The trigger was made, but it stopped with an error when it ran: " + mine.works[workKey(bad)].error + "."; }
          break;
        case "schema_has":
          var cols = mine.tables && mine.tables[String(c.table).toLowerCase()];
          ok = !!cols && (c.columns || []).every(function (x) { return cols.indexOf(String(x).toLowerCase()) !== -1; });
          if (!cols) { message = c.fail + " There is no table called " + c.table + " yet."; }
          break;
        case "view_has":
          var vc = mine.views && mine.views[String(c.view).toLowerCase()];
          ok = !!vc && (c.columns || []).every(function (x) { return vc.indexOf(String(x).toLowerCase()) !== -1; });
          if (!vc) { message = c.fail + " There is no view called " + c.view + " yet."; }
          break;
        case "index_has":   // any name will do: it must be on this table and start with these columns, in this order
          ok = (mine.indexes || []).some(function (x) {
            return x.table === String(c.table).toLowerCase() && (c.columns || []).every(function (y, k) { return x.columns[k] === String(y).toLowerCase(); });
          });
          break;
      }
      return { ok: ok, message: message };
    });
  }

  var api = { blank: blank, colour: colour, blocked: blocked, countUses: countUses, explain: explain, errorText: errorText,
    problems: problems, mark: mark, workKey: workKey, sameRows: sameRows, closest: closest, endless: endless, stepsIn: stepsIn, KEYWORDS: KEYWORDS, CAP: 100 };

  /* ---------- 4. The page side ---------- */

  if (typeof document !== "undefined") {
    var script = document.currentScript;
    var base = script && script.src ? script.src.replace(/[^\/]*$/, "") : "../js/";
    var query = script && script.src && script.src.indexOf("?") !== -1 ? script.src.slice(script.src.indexOf("?")) : "";
    // Databases the worker makes itself (js/sql-worker.js, shop-visits): fewer rows on a small screen or a device with little memory
    var MADE = { "shop-visits": { rows: 1000000, small: 250000 } }, MADE_LIMIT = 30000;
    function madeRows(db) {
      var few = (navigator.deviceMemory && navigator.deviceMemory <= 4) || (window.matchMedia && window.matchMedia("(max-width: 767.98px)").matches);
      return MADE[db] ? (few ? MADE[db].small : MADE[db].rows) : 0;
    }
    var worker = null, nextId = 1, waiting = {}, timer = null, queued = [], sent = {};
    var LIMIT = 5000, BIG_LIMIT = 15000;   // ms before a query is stopped: the small shop, and the big data set

    function start() {
      sent = {};   // a new worker has no big data set yet
      worker = new Worker(base + "sql-worker.js" + query);
      worker.onmessage = function (e) {
        var d = e.data || {}, cb = waiting[d.id];
        if (!cb) { return; }
        delete waiting[d.id];
        if (!Object.keys(waiting).length) { clearTimeout(timer); timer = null; }
        cb(d);
      };
      worker.onerror = function (e) {
        e.preventDefault();
        endAll({ kind: "load", message: "The SQL engine could not start. Check your internet connection and reload the page." });
      };
    }
    // Ends the worker (Stop, or the time limit): every database in it is lost, so each editor starts again from the shop data
    function endAll(err) {
      if (worker) { worker.terminate(); worker = null; }
      clearTimeout(timer);
      timer = null;
      var list = waiting;
      waiting = {};
      Object.keys(list).forEach(function (id) { list[id]({ id: +id, error: err, reset: true }); });
      dropQueued(err);
      api.onReset && api.onReset();
    }
    function dropQueued(err) {
      var q = queued;
      queued = [];
      q.forEach(function (a) { a.cb({ error: err }); });
    }
    function post(msg, cb, limit) {
      if (!worker) { start(); }
      if (DATA[msg.db] && !sent[msg.db]) {   // the big data set: the worker unzips and opens these bytes before it does anything else
        worker.postMessage({ op: "data", name: msg.db, bytes: big[msg.db].bytes.slice(0) });
        sent[msg.db] = true;
      }
      if (MADE[msg.db]) { msg.size = madeRows(msg.db); limit = Math.max(limit || 0, MADE_LIMIT); }
      msg.id = nextId++;
      waiting[msg.id] = cb;
      worker.postMessage(msg);
      clearTimeout(timer);
      timer = setTimeout(function () { endAll({ kind: "time" }); }, (limit || LIMIT) * (DATA[msg.db] ? BIG_LIMIT / LIMIT : 1));
    }
    // A request for the big data set waits (with no time limit) until the file is here; the download starts if needed
    function ask(msg, cb, limit) {
      if (!DATA[msg.db] || big[msg.db].state === "ready") { post(msg, cb, limit); return; }
      queued.push({ msg: msg, cb: cb, limit: limit });
      api.download(msg.db);
    }
    // key: one editor's own database (kept between runs until Reset database); db: which file it starts from (shop-small)
    api.run = function (key, db, sql, cb) { ask({ op: "run", key: key, db: db, sql: sql, cap: api.CAP }, cb); };
    api.reset = function (key, db, cb) { ask({ op: "reset", key: key, db: db }, cb || function () {}, 20000); };
    api.schema = function (key, db, cb) { ask({ op: "schema", key: key, db: db }, cb, 20000); };
    api.mark = function (db, sql, solution, checks, cb) {
      ask({ op: "mark", db: db, sql: sql, solution: solution, checks: checks }, cb, LIMIT * 2);
    };
    api.madeRows = madeRows;   // how many rows a made database has on this device (0: it is a file)
    api.stop = function () {
      if (Object.keys(waiting).length) { endAll({ kind: "stopped" }); } else { dropQueued({ kind: "stopped" }); }
    };
    api.busy = function () { return Object.keys(waiting).length > 0 || queued.length > 0; };

    /* ---------- 5. The big data set ---------- */

    // v: change it whenever scripts/make_shop_db.py --large makes a new file, so browsers fetch the new one (and drop the old copy)
    var DATA = { "shop-large": { file: "shop-large.db.gz", v: "1", size: 2825938, label: "about 3 MB",
                 about: "this lesson searches the shop's big data: 1,000 games, 20,000 customers and 100,000 orders." },
                 // Data Analysis Intermediate: scripts/make_bikes_db.py makes this file (change v when it changes)
                 "bikes": { folder: "data-course-2", file: "bikes.db.gz", v: "1", size: 1188875, label: "about 1 MB",
                 about: "this lesson uses the Saltmarsh Bikes database, with 100,000 trips." } };
    var CACHE = "computelounge-sql-data", big = {};
    Object.keys(DATA).forEach(function (k) { big[k] = { state: "none", loaded: 0, total: DATA[k].size, bytes: null, message: "", fns: [] }; });
    function dataUrl(name) { return new URL("../files/" + (DATA[name].folder || "sql-course") + "/" + DATA[name].file + "?v=" + DATA[name].v, base).href; }
    function tell(name) { big[name].fns.slice().forEach(function (fn) { fn(api.dataState(name)); }); }
    function setState(name, state, message) { big[name].state = state; big[name].message = message || ""; tell(name); }
    function ready(name, bytes) {
      var b = big[name];
      b.bytes = bytes;
      b.loaded = b.total = bytes.length;
      setState(name, "ready");
      var q = queued;
      queued = [];
      q.forEach(function (a) { if (DATA[a.msg.db] && big[a.msg.db].state !== "ready") { queued.push(a); } else { post(a.msg, a.cb, a.limit); } });
    }
    function failed(name, message) {
      setState(name, "error", message);
      var q = queued;
      queued = [];
      q.forEach(function (a) { if (a.msg.db === name) { a.cb({ error: { kind: "data", message: message } }); } else { queued.push(a); } });
    }
    // Cache Storage can be missing (an http page) or refuse (some private windows): then the file stays in memory only
    function cacheOpen() {
      try { return typeof caches === "undefined" ? Promise.resolve(null) : caches.open(CACHE).catch(function () { return null; }); }
      catch (e) { return Promise.resolve(null); }
    }
    function fromCache(name) {
      return cacheOpen().then(function (c) { return c ? c.match(dataUrl(name)) : null; })
        .then(function (r) { return r ? r.arrayBuffer().then(function (b) { return new Uint8Array(b); }) : null; })
        .catch(function () { return null; });
    }
    function toCache(name, bytes) {
      cacheOpen().then(function (c) {
        if (!c) { return; }
        var path = new URL(dataUrl(name)).pathname;
        c.keys().then(function (keys) {   // remove copies of older versions of the same file
          keys.forEach(function (k) { if (new URL(k.url).pathname === path && k.url !== dataUrl(name)) { c.delete(k); } });
        });
        return c.put(dataUrl(name), new Response(bytes, { headers: { "Content-Type": "application/gzip" } }));
      }).catch(function () { /* not saved: it will download again next visit */ });
    }
    // Downloads in pieces, so the progress bar can move. Some servers unzip .gz files on the way: the worker checks for that.
    function fetchFile(name) {
      var b = big[name];
      return fetch(dataUrl(name)).then(function (r) {
        if (!r.ok) { throw new Error("status " + r.status); }
        var size = +r.headers.get("Content-Length");
        if (size > 0 && !r.headers.get("Content-Encoding")) { b.total = size; }
        if (!r.body || !r.body.getReader) { return r.arrayBuffer().then(function (x) { return new Uint8Array(x); }); }
        var reader = r.body.getReader(), parts = [], got = 0, shown = 0;
        function pump() {
          return reader.read().then(function (step) {
            if (step.done) {
              var all = new Uint8Array(got), at = 0;
              parts.forEach(function (p) { all.set(p, at); at += p.length; });
              return all;
            }
            parts.push(step.value);
            got += step.value.length;
            b.loaded = Math.min(got, b.total);
            if (got - shown > 65536) { shown = got; tell(name); }
            return pump();
          });
        }
        return pump();
      });
    }
    api.needsData = function (db) { return !!DATA[db]; };
    api.dataLabel = function (db) { return DATA[db] ? DATA[db].label : ""; };
    api.dataAbout = function (db) { return DATA[db] ? DATA[db].about : ""; };   // the sentence beside the download button
    // { state: "none" | "loading" | "ready" | "error", loaded, total (bytes), message }
    api.dataState = function (db) {
      var b = big[db];
      return b ? { state: b.state, loaded: b.loaded, total: b.total, message: b.message } : { state: "ready", loaded: 0, total: 0, message: "" };
    };
    api.watch = function (db, fn) {
      if (!big[db]) { return function () {}; }
      big[db].fns.push(fn);
      return function () { var i = big[db].fns.indexOf(fn); if (i !== -1) { big[db].fns.splice(i, 1); } };
    };
    // Opens a copy saved on an earlier visit, with no download. Calls back true if the data set is ready.
    api.peek = function (db, cb) {
      var b = big[db];
      if (!b || b.state === "ready") { if (cb) { cb(true); } return; }
      if (b.state !== "none") { if (cb) { cb(false); } return; }
      b.state = "checking";
      fromCache(db).then(function (bytes) {
        if (bytes && b.state === "checking") { ready(db, bytes); }
        else if (b.state === "checking") { b.state = "none"; tell(db); }
        if (cb) { cb(b.state === "ready"); }
      });
    };
    api.download = function (db) {
      var b = big[db];
      if (!b || b.state === "ready" || b.state === "loading") { return; }
      b.loaded = 0;
      b.total = DATA[db].size;
      setState(db, "loading");
      fromCache(db).then(function (saved) {
        if (saved) { return saved; }
        return fetchFile(db).then(function (bytes) { toCache(db, bytes); return bytes; });
      }).then(function (bytes) { ready(db, bytes); }, function (e) {
        var offline = typeof navigator !== "undefined" && navigator.onLine === false;
        var status = /status (\d+)/.exec(String(e && e.message));
        failed(db, offline ? "You are offline, so the data set could not be downloaded. Connect to the internet, then press Try again."
          : status ? "The data set could not be downloaded (error " + status[1] + "). Press Try again, or come back later."
          : "The data set could not be downloaded. Check your internet connection, then press Try again.");
      });
    };
  }

  G.SqlRun = api;
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}(typeof self !== "undefined" ? self : this));
