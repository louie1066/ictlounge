/* Access Advanced (for A-Level IT), Sections 3 to 10: the extra parts of the database, on top of js/access-course.js and js/access-igcse.js.
   Load order: js/access-igcse.js, this file, js/access-design.js, js/access-course.js, js/py-course.js. It gives window.AccessExtra. "adv": true in a step's "base" turns it on.

   1. Composite key: "key": ["MemberID", "SessionID"] in a table. The key of a table is then the text "MemberID;SessionID".
   2. Input mask: "mask": ">L00;0;_" in a text field. 0 a digit, 9 a digit or nothing, L a letter, ? a letter or nothing, A a letter or digit, > capital letters after this.
   3. Parameters: [Enter the town] in the criteria. The answers are in st.pv {prompt: what was typed}.
   4. Functions in a calculated field: Left, Right, Mid, Len, UCase, LCase, Trim, InStr, DateDiff, DateAdd, Year, Month, Day, Weekday, MonthName, Format, Date, Round, Int, Abs, IIf, Nz, and the sign &.
   5. Totals, crosstab, nested queries and the query types that change data. In a query: "totals": true, "kind": "crosstab" | "make" | "append" | "update" | "delete", "into": the table; in a column "total": "Sum",
      "cross": "row" | "col" | "value", "to": the field to append to, "update": the new value. "dup": ["Field"]: made by the Find Duplicates wizard. "of" can be a query.
   6. Reports: "groupHeader" and "groupFooter" (as "header"), and formulas such as ="Members in " & [Enter the town]. Export Text File.
   7. Forms, in "style": "calc": [{"label", "source", "format"}], "sub": {"of", "link", "fields"}, "buttons": ["Add Record"], "note": "Words", "mark": "MemberID".
   8. Menus: "menus": [{"name": "Main Menu", "kind": "switch" | "nav", "items": [["Add a member", "Open Form", "Member form"]]}].
   Checks: field_mask, query_same, query_kind, query_prompts, query_source, report_group_calc, report_says, exported, form_sub, form_calc, form_button, form_note, form_mark, menu. Their settings are at check(). */
(function () {
  "use strict";
  var A = null, M = null, pv = {}, on = false;   // A and M: the helpers of access-course.js and access-igcse.js. pv: the answers to the prompts now
  function tidy(s) { return String(s === null || s === undefined ? "" : s).replace(/\s+/g, " ").trim(); }

  /* ---------- 2. Input masks ---------- */
  var MASK = { "0": "\\d", "9": "\\d?", "#": "[\\d+-]?", L: "[A-Za-z]", "?": "[A-Za-z]?", A: "[A-Za-z0-9]", a: "[A-Za-z0-9]?", "&": "[\\s\\S]", C: "[\\s\\S]?" };
  function maskParts(mask) {   // -> [{re, up: 1 capital, -1 small, 0 as typed} or {lit}]
    var s = String(mask).split(";")[0], out = [], i, c, up = 0;
    for (i = 0; i < s.length; i++) {
      c = s.charAt(i);
      if (c === ">" || c === "<") { up = c === ">" ? 1 : -1; } else if (c === "!") { continue; }
      else if (c === '"') { var e = s.indexOf('"', i + 1); if (e < 0) { e = s.length; } out.push({ lit: s.slice(i + 1, e) }); i = e; }
      else if (c === "\\") { out.push({ lit: s.charAt(++i) }); } else if (MASK[c]) { out.push({ re: MASK[c], up: up }); } else { out.push({ lit: c }); }
    }
    return out;
  }
  function badMask(s) { return !s || maskParts(s).some(function (x) { return x.re; }) ? "" : "An input mask needs signs such as 0 (a digit) or L (a letter), for example >L00."; }
  function masked(f, v) {   // what was typed -> {v} in the shape of the mask, or {bad}
    if (!f.im || v === null) { return { v: v }; }
    var p = maskParts(f.im), re = new RegExp("^" + p.map(function (x) { return x.lit !== undefined ? "(?:" + x.lit.replace(/[.*+?^${}()|\[\]\\\/]/g, "\\$&") + ")?" : "(" + x.re + ")"; }).join("") + "$"), m = re.exec(v), k = 0, out = "";
    if (!m) { return { bad: "The value does not fit the input mask " + f.im + " of " + f.n + ". Type it in that shape, or press Esc." }; }
    p.forEach(function (x) { if (x.lit !== undefined) { out += x.lit; } else { var c = m[++k]; out += x.up > 0 ? c.toUpperCase() : x.up < 0 ? c.toLowerCase() : c; } });
    return { v: out };
  }

  /* ---------- 3. Parameters ---------- */
  function isPrompt(s) { return /[A-Za-z]{2,}/.test(s) && !/^!?.-.$/.test(s); }
  function promptsIn(raw) {   // the prompts in criteria: [words] that are not between quotation marks
    var out = [];
    String(raw || "").replace(/"[^"]*"|\[([^\]]+)\]/g, function (x, p) { if (p && isPrompt(p) && out.indexOf(p) < 0) { out.push(p); } return x; });
    return out;
  }
  function literal(type, v) { return type === "date" ? "#" + v + "#" : type === "text" || type === "long" ? '"' + String(v).replace(/"/g, "") + '"' : String(v); }
  function criteria(raw, type, name, fields) {   // as parseCriteria in access-course.js, with [prompts]. The answers come from pv
    var list = promptsIn(raw), gone = false, bad = "", s, r;
    if (!list.length) { return A.parseCriteria(raw, type, name); }
    if (fields) { bad = list.filter(function (p) { return fields.some(function (f) { return A.same(f.n, p); }); })[0]; if (bad) { return { bad: "[" + bad + "] is the name of a field, so Access does not ask you for a value. Write a question, such as [Enter the " + bad.toLowerCase() + "]." }; } }
    if ((String(raw).match(/\[/g) || []).length !== (String(raw).match(/\]/g) || []).length) { return { bad: "A square bracket is missing. A prompt needs one at each end, such as [Enter the town]." }; }
    if ((String(raw).match(/"[^"]*"/g) || []).some(function (x) { var m = /\[([^\]]+)\]/.exec(x); return m && isPrompt(m[1]); })) { return { bad: "The prompt is between quotation marks, so Access reads it as plain words. Write it outside them, such as Like \"*\" & [Enter a word] & \"*\"." }; }
    s = String(raw).replace(/(?:"[^"]*"|\[[^\]]+\])(?:\s*&\s*(?:"[^"]*"|\[[^\]]+\]))*/g, function (part) {
      if (!promptsIn(part).length) { return part; }
      var joins = /&/.test(part), text = part.replace(/"([^"]*)"|\[([^\]]+)\]|\s*&\s*/g, function (x, q, p) {
        if (q !== undefined) { return q; }
        if (!p) { return ""; }
        var a = pv[p] === undefined || pv[p] === null ? "" : tidy(pv[p]);
        if (a === "" && !joins) { gone = true; return { date: "1-Jan-2000", number: "1", money: "1", auto: "1", yesno: "Yes" }[type] || "x"; }
        if (!joins) { r = A.readValue(type, a, name); if (r.bad) { bad = "\u201c" + a + "\u201d does not fit the field " + name + ". Run the query again and type " + ({ date: "a date, such as 5-Mar-2027", yesno: "Yes or No" }[type] || "a number") + "."; return type === "yesno" ? "Yes" : type === "date" ? "1-Jan-2000" : "1"; } }
        return a;
      });
      return literal(type, text);
    });
    if (bad) { return { bad: bad, answer: true }; }
    r = A.parseCriteria(s, type, name);
    return r.bad ? r : { test: gone ? function () { return false; } : r.test, text: tidy(raw).replace(/^like\b/i, "Like").replace(/^between\b/i, "Between").replace(/\band\b(?=\s*[\[#\d])/i, "And"), params: true };
  }
  function prompts(st, q, deep) {   // every question that the query asks, in the order of the grid. The queries under it ask first
    var out = [];
    function put(p) { if (!out.some(function (x) { return A.same(x, p); })) { out.push(p); } }
    if (!q || deep > 5) { return out; }
    q.tb.forEach(function (n) { if (!A.tableOf(st, n) && A.queryOf(st, n)) { prompts(st, A.queryOf(st, n), (deep || 0) + 1).forEach(put); } });
    q.cols.forEach(function (c) { if (c.x !== undefined) { askedIn(c.r !== undefined ? c.r : c.x).forEach(put); } if (c.up) { askedIn(c.up).forEach(put); } [0, 1].forEach(function (k) { promptsIn(c.c[k]).forEach(put); }); });
    return out;
  }
  function asksWords(n) { return /\s/.test(n) || /[?:]$/.test(n); }   // in a calculation, a name with spaces that is not a field is a question. A short one is a spelling mistake
  function askedIn(x) { return promptsIn(x).filter(asksWords); }

  /* ---------- 4. Expressions ---------- */
  var FN = {   // name: [fewest and most arguments, kind of the answer, function (values, kinds)]
    left: [2, 2, "text", function (a) { return str(a[0]).slice(0, a[1]); }], right: [2, 2, "text", function (a) { var s = str(a[0]); return a[1] > 0 ? s.slice(-a[1]) : ""; }],
    mid: [2, 3, "text", function (a) { return str(a[0]).substr(a[1] - 1, a[2] === undefined ? 1e4 : a[2]); }], len: [1, 1, "int", function (a) { return str(a[0]).length; }],
    ucase: [1, 1, "text", function (a) { return str(a[0]).toUpperCase(); }], lcase: [1, 1, "text", function (a) { return str(a[0]).toLowerCase(); }], trim: [1, 1, "text", function (a) { return str(a[0]).trim(); }],
    instr: [2, 2, "int", function (a) { return str(a[0]).toLowerCase().indexOf(str(a[1]).toLowerCase()) + 1; }],
    year: [1, 1, "int", function (a) { return day(a[0]).getUTCFullYear(); }], month: [1, 1, "int", function (a) { return day(a[0]).getUTCMonth() + 1; }], day: [1, 1, "int", function (a) { return day(a[0]).getUTCDate(); }],
    weekday: [1, 1, "int", function (a) { return day(a[0]).getUTCDay() + 1; }], hour: [1, 1, "int", function (a) { return Math.floor(Math.round(part(a[0]) * 86400) / 3600); }], minute: [1, 1, "int", function (a) { return Math.floor(Math.round(part(a[0]) * 86400) / 60) % 60; }],
    monthname: [1, 2, "text", function (a) { var n = M.MON[a[0] - 1]; return n === undefined ? null : a[1] ? n.slice(0, 3) : n; }],
    datediff: [3, 3, "int", function (a) { return diff(str(a[0]).toLowerCase(), a[1], a[2]); }], dateadd: [3, 3, "date", function (a) { return dateAdd(str(a[0]).toLowerCase(), a[1], a[2]); }],
    date: [0, 0, "date", function () { var d = new Date(); return Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5 + 25569; }],
    round: [1, 2, "same", function (a) { return round(a[0], a[1] || 0); }], int: [1, 1, "same", function (a) { return Math.floor(a[0] + 1e-9); }], abs: [1, 1, "same", function (a) { return Math.abs(a[0]); }],
    format: [2, 2, "text", function (a, k) { return a[0] === null ? "" : k[0] === "date" ? A.showValue("date", M.fromNum(a[0]), a[1]) : typeof a[0] === "number" ? A.showValue("number", a[0], a[1]) : str(a[0]); }],
    iif: [3, 3, "pick", null], nz: [1, 2, "same", function (a) { return a[0] === null ? (a[1] === undefined ? 0 : a[1]) : a[0]; }], isnull: [1, 1, "yesno", function (a) { return a[0] === null; }]
  };
  var AGG = { sum: "Sum", avg: "Avg", count: "Count", max: "Max", min: "Min" }, NAMES = { ucase: "UCase", lcase: "LCase", instr: "InStr", datediff: "DateDiff", dateadd: "DateAdd", monthname: "MonthName", iif: "IIf", isnull: "IsNull" };
  function fnName(n) { return NAMES[n] || AGG[n] || n.charAt(0).toUpperCase() + n.slice(1); }
  function str(v) { return v === null || v === undefined ? "" : String(v); }
  function day(n) { return new Date(Math.round((Math.floor(n + 1e-9) - 25569) * 864e5)); }
  function part(n) { return n - Math.floor(n); }
  function round(n, d) { var k = Math.pow(10, d), x = Number((n * k).toFixed(7)), r = Math.round(x); if (Math.abs(x % 1) === 0.5 && r % 2) { r -= 1; } return r / k; }   // Access rounds a half to the even number
  function diff(u, a, b) {
    var x = day(a), y = day(b);
    if (u === "yyyy") { return y.getUTCFullYear() - x.getUTCFullYear(); }
    if (u === "m") { return (y.getUTCFullYear() - x.getUTCFullYear()) * 12 + y.getUTCMonth() - x.getUTCMonth(); }
    if (u === "ww") { return Math.floor((b - y.getUTCDay() - (a - x.getUTCDay())) / 7 + 1e-9); }
    return u === "h" ? Math.floor(b * 24 + 1e-6) - Math.floor(a * 24 + 1e-6) : u === "n" ? Math.round((b - a) * 1440) : Math.floor(b + 1e-9) - Math.floor(a + 1e-9);
  }
  function dateAdd(u, n, d) { var x = day(d), y; if (u === "d") { return d + n; } if (u === "ww") { return d + n * 7; } y = new Date(Date.UTC(x.getUTCFullYear() + (u === "yyyy" ? n : 0), x.getUTCMonth() + (u === "m" ? n : 0), 1)); y = Date.UTC(y.getUTCFullYear(), y.getUTCMonth(), Math.min(x.getUTCDate(), new Date(Date.UTC(y.getUTCFullYear(), y.getUTCMonth() + 1, 0)).getUTCDate())); return y / 864e5 + 25569; }

  function parse(raw, agg) {   // an expression -> {tree, text, fields: [[name, table]]} or {bad}. agg: Sum, Avg and so on are allowed (reports)
    var s = String(raw || "").replace(/[\u201c\u201d]/g, '"').trim(), toks = [], i = 0, end = 0, m, fields = [], re = /\s*(?:(\d+\.?\d*|\.\d+)|"([^"]*)"|#([^#]+)#|\[([^\]]+)\](?:[!.]\[([^\]]+)\])?|([A-Za-z_]\w*)|(<=|>=|<>|[-+*\/\\&<>=(),;^]))/g;
    if (/[\u00d7\u00f7]/.test(s)) { return { bad: "Use * to multiply and / to divide." }; }
    if (/%/.test(s.replace(/"[^"]*"/g, ""))) { return { bad: "Access cannot read % in a calculation. Write 15% as 0.15." }; }
    if (/[$\u00a3\u20ac]/.test(s.replace(/"[^"]*"/g, ""))) { return { bad: "Leave out the money sign. Type only the number." }; }
    if ((s.match(/"/g) || []).length % 2) { return { bad: "A quotation mark is missing. Text needs one at each end, such as \"Paid\"." }; }
    if ((s.replace(/"[^"]*"/g, "").match(/\[/g) || []).length !== (s.replace(/"[^"]*"/g, "").match(/\]/g) || []).length) { return { bad: "A square bracket is missing. Each field name needs one at each end, such as [Fee]." }; }
    while ((m = re.exec(s)) && m.index === end) { end = re.lastIndex; toks.push(m[1] !== undefined ? ["n", Number(m[1]), m[1]] : m[2] !== undefined ? ["s", m[2]] : m[3] !== undefined ? ["d", m[3]] : m[4] !== undefined ? ["f", m[5] || m[4], m[5] ? m[4] : ""] : m[6] ? ["w", m[6]] : ["o", m[7]]); }
    if (s.slice(end).trim()) { return { bad: "Access cannot read this part: " + s.slice(end).trim() }; }
    function no(w) { return new Error(w || "This calculation is not finished. Check it from left to right."); }
    function is(o) { return toks[i] && toks[i][0] === "o" && toks[i][1] === o; }
    function word(w) { return toks[i] && toks[i][0] === "w" && toks[i][1].toLowerCase() === w; }
    function close() { if (!is(")")) { throw no("A round bracket is missing. Every ( needs a )."); } i++; }
    function one() {
      var t = toks[i++], n, a, f;
      if (!t) { throw no(); }
      if (t[0] === "n" || t[0] === "s") { return t; }
      if (t[0] === "d") { n = A.readValue("date", t[1], "This"); if (n.bad || !n.v) { throw no("Write a date like #5-Mar-2027#."); } return ["d", M.toNum(n.v), A.showValue("date", n.v)]; }
      if (t[0] === "f") { fields.push([t[1], t[2]]); return t; }
      if (t[0] === "w") {
        n = t[1].toLowerCase();
        if (is("(")) {
          i++; a = []; f = FN[n];
          if (!f && !(AGG[n] && agg)) { throw no(AGG[n] ? "In a query, " + AGG[n] + " belongs in the Total row, not in a calculation." : "Access does not know the function " + t[1] + "."); }
          if (AGG[n] && is("*")) { i++; close(); return ["agg", n, null]; }
          while (!is(")")) { a.push(either()); if (is(",") || is(";")) { i++; if (is(")")) { throw no(); } } else if (!is(")")) { throw no(toks[i] ? "Put a comma between the parts of " + fnName(n) + "." : "A round bracket is missing. Every ( needs a )."); } }
          i++;
          if (AGG[n]) { if (a.length !== 1) { throw no(fnName(n) + " needs one field."); } return ["agg", n, a[0]]; }
          if (a.length < f[0] || a.length > f[1]) { throw no(fnName(n) + " needs " + (f[0] === f[1] ? f[0] : f[0] + " or " + f[1]) + (f[1] === 1 ? " part" : " parts") + " between its brackets, and here there " + (a.length === 1 ? "is 1" : "are " + a.length) + "."); }
          if (/^date(diff|add)$/.test(n) && (a[0][0] !== "s" || !/^(yyyy|m|d|ww|h|n)$/i.test(a[0][1]))) { throw no("The first part of " + fnName(n) + " is a unit between quotation marks: \"yyyy\" for years, \"m\" for months or \"d\" for days."); }
          return ["fn", n, a];
        }
        if (/^(true|yes|on|false|no|off)$/.test(n)) { return ["b", /^(true|yes|on)$/.test(n), n.charAt(0).toUpperCase() + n.slice(1)]; }
        if (n === "null") { return ["null"]; }
        if (/^(and|or|not|is|mod)$/.test(n)) { throw no(); }
        if (FN[n]) { throw no(fnName(n) + " needs round brackets after it."); }
        fields.push([t[1], ""]); return ["f", t[1], ""];
      }
      if (t[1] === "-") { return ["neg", one()]; }
      if (t[1] === "(") { a = either(); close(); return ["(", a]; }
      throw no(t[1] === ")" ? "There is a ) with no ( before it." : t[1] === "=" ? "Take out the = sign at the start." : "");
    }
    function chain(next, ops) { var a = next(), o; while (toks[i] && toks[i][0] === "o" && ops.indexOf(toks[i][1]) >= 0) { o = toks[i++][1]; a = [o, a, next()]; } return a; }
    function pow() { return chain(one, ["^"]); }
    function times() { return chain(pow, ["*", "/", "\\"]); }
    function sum() { return chain(times, ["+", "-"]); }
    function join() { return chain(sum, ["&"]); }
    function comp() { var a = join(), o; if (word("is")) { i++; o = word("not"); if (o) { i++; } if (!word("null")) { throw no(); } i++; return ["isnull", a, !!o]; } if (toks[i] && toks[i][0] === "o" && /^(<=|>=|<>|<|>|=)$/.test(toks[i][1])) { o = toks[i++][1]; return [o, a, join()]; } return a; }
    function not() { if (word("not")) { i++; return ["not", not()]; } return comp(); }
    function both() { var a = not(); while (word("and")) { i++; a = ["and", a, not()]; } return a; }
    function either() { var a = both(); while (word("or")) { i++; a = ["or", a, both()]; } return a; }
    try {
      if (!s) { throw no("Type a calculation."); }
      if (/=\s*[<>]/.test(s)) { throw no("The signs are the wrong way round. Type >= or <=."); }
      var tree = either();
      if (i < toks.length) { throw no(is(")") ? "There is a ) with no ( before it." : "Two parts have no sign between them. Use + - * / or &."); }
      return { tree: tree, text: words(tree), fields: fields };
    } catch (e) { return { bad: e.message }; }
  }
  function words(t) {
    var k = t[0];
    return k === "n" ? t[2] : k === "s" ? '"' + t[1] + '"' : k === "d" ? "#" + t[2] + "#" : k === "f" ? (t[2] ? "[" + t[2] + "].[" + t[1] + "]" : "[" + t[1] + "]") : k === "b" ? t[2] : k === "null" ? "Null" : k === "neg" ? "-" + words(t[1]) : k === "(" ? "(" + words(t[1]) + ")"
      : k === "fn" ? fnName(t[1]) + "(" + t[2].map(words).join(",") + ")" : k === "agg" ? AGG[t[1]] + "(" + (t[2] ? words(t[2]) : "*") + ")" : k === "not" ? "Not " + words(t[1]) : k === "isnull" ? words(t[1]) + " Is " + (t[2] ? "Not " : "") + "Null" : /^(and|or)$/.test(k) ? words(t[1]) + (k === "and" ? " And " : " Or ") + words(t[2]) : k === "&" ? words(t[1]) + " & " + words(t[2]) : words(t[1]) + k + words(t[2]);
  }
  function fieldIn(t, x) { return t ? M.findField(t, x) : -1; }
  function kind(t, x) {   // int, dbl, money, date, text or yesno
    var a, b, f, k = x[0];
    if (k === "n") { return x[2].indexOf(".") >= 0 ? "dbl" : "int"; }
    if (k === "s" || k === "&" || k === "null") { return "text"; }
    if (k === "d") { return "date"; }
    if (k === "b" || /^(<=|>=|<>|<|>|=|and|or|not|isnull)$/.test(k)) { return "yesno"; }
    if (k === "f") { a = fieldIn(t, x); if (a < 0) { b = A.readValue("number", pv[x[1]] || "x", ""); return !b.bad ? "dbl" : A.readValue("date", pv[x[1]] || "x", "").bad ? "text" : "date"; } f = t.fields[a]; return f.t === "money" || f.t === "date" || f.t === "yesno" ? f.t : f.t === "auto" || f.t === "number" && f.s !== "Double" ? "int" : f.t === "number" ? "dbl" : "text"; }
    if (k === "neg" || k === "(") { return kind(t, x[1]); }
    if (k === "agg") { return x[1] === "count" ? "int" : x[1] === "avg" && kind(t, x[2]) === "int" ? "dbl" : kind(t, x[2]); }
    if (k === "fn") { f = FN[x[1]]; if (f[2] === "same") { return kind(t, x[2][0]); } if (f[2] === "pick") { a = kind(t, x[2][1]); b = kind(t, x[2][2]); return a === b ? a : x[2][1][0] === "null" ? b : x[2][2][0] === "null" ? a : /int|dbl|money/.test(a) && /int|dbl|money/.test(b) ? (a === "money" || b === "money" ? "money" : "dbl") : "text"; } return f[2]; }
    a = kind(t, x[1]); b = kind(t, x[2]);
    if (k === "+" && (a === "text" || b === "text")) { return "text"; }
    if (a === "date" || b === "date") { return a === b || /[*\/]/.test(k) ? "dbl" : "date"; }
    return k === "\\" ? "int" : k === "/" || k === "^" ? "dbl" : a === "dbl" || b === "dbl" ? "dbl" : a === "money" || b === "money" ? "money" : "int";
  }
  function clash(t, x) {   // a sum with text in it, such as [Town]*2
    var k = x[0], a;
    if (k === "fn") { for (a = 0; a < x[2].length; a++) { if (clash(t, x[2][a])) { return true; } } return /^(year|month|day|weekday)$/.test(x[1]) && kind(t, x[2][0]) === "text" || /^(round|int|abs)$/.test(x[1]) && kind(t, x[2][0]) === "text"; }
    if (k === "agg") { return !!x[2] && (clash(t, x[2]) || /^(sum|avg)$/.test(x[1]) && /text|yesno/.test(kind(t, x[2]))); }
    if (/^(neg|\(|not|isnull)$/.test(k)) { return clash(t, x[1]) || k === "neg" && kind(t, x[1]) === "text"; }
    if (x.length === 3 && !/^(n|f|d)$/.test(k)) { return clash(t, x[1]) || clash(t, x[2]) || /^[-*\/\\^]$/.test(k) && (kind(t, x[1]) === "text" || kind(t, x[2]) === "text") || k === "+" && (kind(t, x[1]) === "text") !== (kind(t, x[2]) === "text") || /^(<=|>=|<|>|=|<>)$/.test(k) && (kind(t, x[1]) === "text") !== (kind(t, x[2]) === "text") && x[1][0] !== "null" && x[2][0] !== "null"; }
    return false;
  }
  function asText(t, x, v) { var k = kind(t, x); return v === null ? "" : k === "date" ? A.showValue("date", M.fromNum(v)) : k === "yesno" ? (v ? "-1" : "0") : k === "text" ? String(v) : String(Number(Number(v).toFixed(9))); }
  function work(t, x, v, rows) {   // the value. Dates are numbers here. rows: the records for Sum and so on
    var k = x[0], a, b, i;
    if (k === "n" || k === "s" || k === "d" || k === "b") { return x[1]; }
    if (k === "null") { return null; }
    if (k === "f") { i = fieldIn(t, x); if (i >= 0) { a = v ? v[i] : null; return a === undefined ? null : t.fields[i].t === "date" ? M.toNum(a) : a; } a = tidy(pv[x[1]]); if (!a) { return null; } b = kind(t, x); return b === "dbl" ? Number(A.readValue("number", a, "").v) : b === "date" ? M.toNum(A.readValue("date", a, "").v) : a; }
    if (k === "neg") { a = work(t, x[1], v, rows); return a === null ? null : -a; }
    if (k === "(") { return work(t, x[1], v, rows); }
    if (k === "agg") { b = (rows || []).map(function (r) { return x[2] ? work(t, x[2], r) : 1; }).filter(function (z) { return z !== null; }); return total(x[1], b); }
    if (k === "fn") {
      if (x[1] === "iif") { return work(t, x[2][work(t, x[2][0], v, rows) ? 1 : 2], v, rows); }
      a = x[2].map(function (z) { return work(t, z, v, rows); });
      if (!/^(nz|isnull|format|trim)$/.test(x[1]) && a.some(function (z) { return z === null; })) { return null; }
      return FN[x[1]][3](a, x[2].map(function (z) { return kind(t, z); }));
    }
    if (k === "not") { a = work(t, x[1], v, rows); return a === null ? null : !a; }
    if (k === "isnull") { return (work(t, x[1], v, rows) === null) !== x[2]; }
    a = work(t, x[1], v, rows); b = work(t, x[2], v, rows);
    if (k === "&") { return asText(t, x[1], a) + asText(t, x[2], b); }
    if (k === "and") { return a === false || b === false ? false : a === null || b === null ? null : !!a && !!b; }
    if (k === "or") { return a || b ? true : a === null || b === null ? null : false; }
    if (a === null || b === null) { return null; }
    if (/^(<=|>=|<>|<|>|=)$/.test(k)) { if (typeof a === "string") { a = a.toLowerCase(); b = String(b).toLowerCase(); } return k === "=" ? a === b : k === "<>" ? a !== b : k === "<" ? a < b : k === ">" ? a > b : k === "<=" ? a <= b : a >= b; }
    if (/^[\/\\]$/.test(k) && b === 0) { return null; }
    return k === "+" ? a + b : k === "-" ? a - b : k === "*" ? a * b : k === "/" ? a / b : k === "^" ? Math.pow(a, b) : Math.trunc(a / b);
  }
  function total(how, list) {
    if (how === "count") { return list.length; }
    if (!list.length) { return null; }
    if (how === "max" || how === "min") { return list.reduce(function (a, b) { var x = typeof a === "string" ? a.toLowerCase() : a, y = typeof b === "string" ? b.toLowerCase() : b; return (how === "max" ? y > x : y < x) ? b : a; }); }
    return Number((list.reduce(function (a, b) { return a + b; }, 0) / (how === "avg" ? list.length : 1)).toFixed(9));
  }
  function store(k, v) { return v === null || v === undefined || typeof v === "number" && !isFinite(v) ? (k === "yesno" ? false : null) : k === "date" ? M.fromNum(v) : k === "text" ? String(v) : k === "yesno" ? !!v : Number(Number(v).toFixed(9)); }
  function fieldOf(n, k) { return A.makeField(n, k === "money" ? "money" : k === "date" ? "date" : k === "text" ? "text" : k === "yesno" ? "yesno" : "number", k === "dbl" ? { size: "Double" } : null, -1); }
  function unknown(t, p) { return p.fields.filter(function (x) { return fieldIn(t, ["f", x[0], x[1]]) < 0 && !asksWords(x[0]); })[0]; }
  function lostWords(n) { return "Access does not know the field " + n + ", so it would ask you to Enter Parameter Value. Check the spelling."; }

  function parseCalc(raw) {   // "Name: calculation", as parseCalc in access-igcse.js
    var s = String(raw || "").replace(/[\u201c\u201d]/g, '"').trim(), at = s.replace(/"[^"]*"|\[[^\]]*\]/g, function (x) { return new Array(x.length + 1).join("x"); }).indexOf(":"), name = at >= 0 ? s.slice(0, at).trim() : "", x = at >= 0 ? s.slice(at + 1).trim() : s, p;
    if (!s || at < 0 && !/[-+*\/&(]/.test(s)) { return { bad: "Type a name, a colon and then the calculation, such as Full_Name: [First_Name] & \" \" & [Last_Name]." }; }
    if (/^=/.test(x) || /^=/.test(name)) { return { bad: "In a query, a calculation has no = at the start. Take out the = sign." }; }
    if (/[.!`\[\]]/.test(name)) { return { bad: "A field name cannot have any of these: . ! ` [ ]" }; }
    p = parse(x);
    return p.bad ? p : { name: name, tree: p.tree, text: p.text, fields: p.fields };
  }
  function calcOn(t, c) {
    var p = parseCalc(c.r !== undefined ? c.r : (c.f || "") + ": " + c.x), lost, k;
    if (p.bad) { return p; }
    if (A.fieldAt(t, p.name || "Expr1") >= 0 && !(p.tree[0] === "f")) { return { bad: "The table already has a field called " + p.name + ". Give the calculation a different name." }; }
    lost = unknown(t, p);
    if (lost) { return { bad: lostWords(lost[0]) }; }
    if (clash(t, p.tree)) { return { bad: "Data type mismatch: this calculation mixes text with numbers or dates. Use & to join text." }; }
    k = kind(t, p.tree);
    var f = fieldOf(p.name || "Expr1", k), i = p.tree[0] === "f" ? fieldIn(t, p.tree) : -1;
    if (i >= 0) { f = Object.assign({}, t.fields[i], { n: p.name || "Expr1", from: -1 }); }   // a new name for a field: it keeps its format
    return { p: p, f: f, get: function (v) { return store(k, work(t, p.tree, v)); } };
  }

  /* ---------- 5. Totals, crosstab, nested queries ---------- */
  var HOW = ["Group By", "Sum", "Avg", "Min", "Max", "Count", "Where"], KIND = { "": "Select", crosstab: "Crosstab", make: "Make Table", append: "Append", update: "Update", "delete": "Delete" };
  function readQuery(q, x) {   // the extra settings of a query from the content file
    if (x.totals || x.kind === "crosstab") { q.g = true; }
    if (x.kind) { q.k = x.kind; }
    if (x.into) { q.to = x.into; }
    if (x.dup) { q.dp = x.dup.slice(); }
    (x.grid || []).forEach(function (c, i) { var o = c[1] || {}, d = q.cols[i]; if (o.total) { d.g = o.total; } else if (q.g) { d.g = "Group By"; } if (o.cross) { d.cr = o.cross; } if (o.to) { d.to = o.to; } if (o.update !== undefined) { d.up = o.update; } });
  }
  function extra(q) { return q.k || q.g || q.to || q.dp ? { k: q.k, g: q.g, to: q.to, dp: q.dp } : null; }   // goes in the saved design
  function putExtra(q, x) { ["k", "g", "to", "dp"].forEach(function (n) { if (x && x[n] !== undefined) { q[n] = x[n]; } else { delete q[n]; } }); }
  var deep = 0;
  function asTable(st, n) {   // the result of a query as a table, for a query that uses it
    var q = A.queryOf(st, n), r;
    if (!q) { return null; }
    if (deep > 5 || q.k && q.k !== "crosstab") { return null; }
    deep++;
    r = A.runQuery(st, q);
    deep--;
    return r.bad ? { name: q.name, fields: [], rows: [], key: "", lock: true, bad: r.bad } : { name: q.name, key: "", lock: true, isq: true, fields: r.fields, rows: r.rows.map(function (x, i) { return { k: i + 1, from: i, v: x.v }; }) };
  }
  function outName(c) { return c.x !== undefined || !c.g || c.g === "Group By" || c.g === "Where" ? c.f : c.g + "Of" + c.f; }
  function group(st, q, t, at) {   // a query with the Total row. t: the source with its calculated fields, at(c): the place of a column in it
    var cols = q.cols.map(function (c, k) { return { c: c, f: at(c), k: k, g: c.g || "Group By" }; }).filter(function (x) { return x.f >= 0; }), before = [[], []], after = [[], []], bad = null, by, groups = {}, order = [], out, fields, show, src;
    cols.forEach(function (x) {
      var f = t.fields[x.f], agg = x.g !== "Group By" && x.g !== "Where";
      if ((x.g === "Sum" || x.g === "Avg") && /text|long|yesno/.test(f.t)) { bad = bad || { bad: x.g + " needs a field with numbers. " + f.n + " is " + A.TYPES[f.t] + ".", col: x.k, part: "g" }; return; }
      x.out = !agg ? Object.assign({}, f, { n: outName(x.c) }) : x.g === "Count" ? A.makeField(outName(x.c), "number", null, -1) : Object.assign({}, f, { n: outName(x.c), s: x.g === "Avg" && f.t === "number" ? "Double" : f.s, from: -1 });
      if (x.c.fm !== undefined || x.c.p !== undefined) { x.out = Object.assign({}, x.out, { f: x.c.fm !== undefined ? x.c.fm : x.out.f, p: x.c.p !== undefined ? x.c.p : x.out.p }); }
      x.c.c.forEach(function (y, r) { var p = criteria(y, x.out.t, x.out.n, t.fields); if (p.bad) { bad = bad || { bad: p.bad, col: x.k, part: r }; } else if (!p.empty) { (agg ? after : before)[r].push(agg ? [x, p.test] : [x.f, p.test]); } });
    });
    if (bad) { return bad; }
    show = cols.filter(function (x) { return x.g !== "Where" && (x.c.on || q.k === "crosstab"); });
    if (!show.length) { return { bad: "The result needs at least one field. Tick Show under a field." }; }
    function pass(rules, get) { var some = rules.filter(function (x) { return x.length; }); return !some.length || some.some(function (x) { return x.every(function (y) { return y[1](get(y[0])) === true; }); }); }
    by = cols.filter(function (x) { return x.g === "Group By"; });
    A.allRows(t).forEach(function (r) {
      if (!pass(before, function (f) { return r.v[f]; })) { return; }
      var key = JSON.stringify(by.map(function (x) { var v = r.v[x.f]; return typeof v === "string" ? v.toLowerCase() : v; }));
      if (!groups[key]) { groups[key] = []; order.push(key); }
      groups[key].push(r);
    });
    if (!by.length && !order.length) { groups.all = []; order.push("all"); }   // no groups: one line, also when nothing is found
    function value(x, rows) { var f = t.fields[x.f], list; if (x.g === "Group By") { return rows[0] ? rows[0].v[x.f] : null; } list = rows.map(function (r) { return r.v[x.f]; }).filter(function (v) { return v !== null && v !== undefined; }); if (x.g === "Count") { return list.length; } if (f.t === "date") { list = list.map(M.toNum); } list = total(x.g.toLowerCase(), list); return f.t === "date" && list !== null ? M.fromNum(list) : list; }
    if (q.k === "crosstab") { return cross(st, q, t, cols, order.map(function (k) { return groups[k]; }), value); }
    out = order.map(function (k) { var o = {}; cols.forEach(function (x) { if (x.g !== "Where") { o[x.k] = value(x, groups[k]); } }); return o; }).filter(function (o) { return pass(after, function (x) { return o[x.k]; }); });
    out.sort(function (a, b) { var i, c, x, plain = cols.some(function (y) { return y.c.s; }); for (i = 0; i < cols.length; i++) { x = cols[i]; if (x.g === "Where") { continue; } c = (plain ? x.c.s : x.g === "Group By" ? 1 : 0) ? A.compare(x.out, a[x.k], b[x.k]) * (x.c.s || 1) : 0; if (c) { return c; } } return 0; });
    fields = show.map(function (x) { return x.out; });
    src = Object.assign({}, t, { cc: t.cc || [] });
    return { name: q.name, q: q, st: st, src: src, at: show.map(function (x, i) { return i; }), fields: fields, lock: true, rows: out.map(function (o, i) { var v = show.map(function (x) { return o[x.k]; }); return { k: i + 1, from: i, src: { v: v }, v: v }; }) };
  }
  function cross(st, q, t, cols, groups, value) {   // row headings on the left, one column for each value of the column heading
    var row = cols.filter(function (x) { return x.c.cr === "row" && x.g === "Group By"; }), sum = cols.filter(function (x) { return x.c.cr === "row" && x.g !== "Group By"; }), col = cols.filter(function (x) { return x.c.cr === "col"; }), val = cols.filter(function (x) { return x.c.cr === "value"; }), heads = [], lines = {}, order = [], fields, rows;
    if (!row.length || col.length !== 1 || val.length !== 1) { return { bad: "A crosstab query needs at least one Row Heading, one Column Heading and one Value. Set them in the row Crosstab." }; }
    if (val[0].g === "Group By") { return { bad: "The Value needs a total, such as Sum or Count. Choose it in the row Total.", col: val[0].k, part: "g" }; }
    groups.forEach(function (g) {
      var r = JSON.stringify(row.map(function (x) { var v = g[0].v[x.f]; return typeof v === "string" ? v.toLowerCase() : v; })), h = g[0].v[col[0].f];
      if (!lines[r]) { lines[r] = { all: [], by: {} }; order.push(r); }
      lines[r].all = lines[r].all.concat(g);
      if (!heads.some(function (x) { return A.compare(col[0].out, x, h) === 0; })) { heads.push(h); }
      h = String(h).toLowerCase(); lines[r].by[h] = (lines[r].by[h] || []).concat(g);
    });
    heads.sort(function (a, b) { return A.compare(col[0].out, a, b); });
    fields = row.concat(sum).map(function (x) { return x.g === "Group By" ? x.out : Object.assign({}, x.out, { n: x.c.x !== undefined ? x.c.f : "Total Of " + x.c.f }); }).concat(heads.map(function (h) { return Object.assign({}, val[0].out, { n: A.shown(col[0].out, h) || "<>" }); }));
    rows = order.map(function (r) { return row.map(function (x) { return lines[r].all[0].v[x.f]; }).concat(sum.map(function (x) { return value(x, lines[r].all); }), heads.map(function (h) { var g = lines[r].by[String(h).toLowerCase()]; return g ? value(val[0], g) : null; })); });
    rows.sort(function (a, b) { for (var i = 0, c; i < row.length; i++) { c = A.compare(row[i].out, a[i], b[i]) * (row[i].c.s || 1); if (c) { return c; } } return 0; });
    return { name: q.name, q: q, st: st, src: Object.assign({}, t, { cc: t.cc || [] }), at: fields.map(function (x, i) { return i; }), fields: fields, lock: true, cross: true, rows: rows.map(function (v, i) { return { k: i + 1, from: i, src: { v: v }, v: v }; }) };
  }
  function onlyDouble(q, t, rows) {   // Find Duplicates: the records whose values in q.dp come more than once
    var at = q.dp.map(function (n) { return A.fieldAt(t, n); }), n = {};
    function key(r) { return JSON.stringify(at.map(function (i) { return String(r.v[i]).toLowerCase(); })); }
    A.allRows(t).forEach(function (r) { n[key(r)] = (n[key(r)] || 0) + 1; });
    return rows.filter(function (r) { return n[key(r)] > 1; }).sort(function (a, b) { return key(a) < key(b) ? -1 : key(a) > key(b) ? 1 : 0; });
  }

  // Queries that change data -> {n: how many records, lost: how many it cannot change, ask: the question of Access, go: function that does it} or {bad}
  function action(st, q) {
    var r, t, base, k = q.k, rows, out = [], lost = 0, why = "", to;
    pv = st.pv || {};
    if (k === "make") {
      r = A.runQuery(st, q);
      if (r.bad) { return r; }
      if (!q.to) { return { bad: "The new table has no name yet. Click Query Type and choose Make Table." }; }
      return { n: r.rows.length, lost: 0, old: !!A.tableOf(st, q.to), ask: "You are about to paste " + rowsText(r.rows.length) + " into a new table.", go: function () {
        var o = A.tableOf(st, q.to), x;
        if (o) { A.closeIn(st, o.name); st.tabs.splice(st.tabs.indexOf(o), 1); st.rel = st.rel.filter(function (y) { return !A.same(y.a, q.to) && !A.same(y.b, q.to); }); }
        x = A.newTable(st); A.closeIn(st, x.name); x.name = q.to; x.unsaved = false; x.view = ""; x.draft = null;
        x.fields = r.fields.map(function (f) { return A.makeField(f.n, f.t === "auto" ? "number" : f.t, { size: f.t === "text" || f.t === "number" ? f.s : undefined, format: f.f }, -1); });
        x.rows = r.rows.map(function (y, i) { return { k: i + 1, from: -1, v: y.v.slice() }; }); x.count = x.rows.length;
        A.openIn(st, q.name);
      } };
    }
    base = A.runQuery(st, Object.assign({}, q, { k: "", cols: q.cols.map(function (c) { return Object.assign({}, c, { on: true, s: 0 }); }) }));
    if (base.bad) { return base; }
    if (k === "append") {
      to = A.tableOf(st, q.to);
      if (!to) { return { bad: "Choose the table to append to. Click Query Type and choose Append." }; }
      var map = q.cols.map(function (c, i) { return [i, c.to ? A.fieldAt(to, c.to) : -1]; }).filter(function (x) { return x[1] >= 0; });
      if (!map.length) { return { bad: "The row Append To is empty. Choose the field of " + to.name + " for each column." }; }
      base.rows.forEach(function (x) {
        var row = A.newRecord(to), no = "";
        map.forEach(function (y) { var f = to.fields[y[1]], v = x.v[y[0]], c = v === null ? { v: null } : A.readValue(f.t, f.t === "yesno" ? (v ? "Yes" : "No") : typeof v === "number" ? String(v) : f.t === "date" && !/:/.test(v) ? v : String(v), f.n, f.s); if (c.bad) { no = "type"; } row.v[y[1]] = c.bad ? null : c.v; });
        if (A.keyProblem(Object.assign({}, to, { rows: to.rows.concat(out), hid: to.hid }), row)) { no = "key"; } else if (A.missing(to, row) >= 0) { no = "required"; } else if (A.relProblem(st, to, row.v, null)) { no = "link"; }
        if (no) { lost++; why = why || no; } else { out.push(row); }
      });
      return { n: base.rows.length, lost: lost, why: why, ask: "You are about to append " + rowsText(base.rows.length) + ".", go: function () { out.forEach(function (x) { to.rows.push(x); }); } };
    }
    if (q.tb.length !== 1 || !A.tableOf(st, q.tb[0])) { return { bad: "On this page, " + (k === "delete" ? "a delete" : "an update") + " query works on one table." }; }
    t = A.tableOf(st, q.tb[0]);
    rows = base.rows.map(function (x) { var s = x.src; return A.allRows(t).filter(function (y) { return y === s || s.k === y.k && s.from === y.from; })[0]; });
    if (k === "delete") {
      rows.forEach(function (x) { if (A.keptBy(st, t, x)) { lost++; } else { out.push(x); } });
      return { n: rows.length, lost: lost, why: "link", ask: "You are about to delete " + rowsText(rows.length) + " from the specified table.", go: function () { t.rows = t.rows.filter(function (x) { return out.indexOf(x) < 0; }); t.hid = (t.hid || []).filter(function (x) { return out.indexOf(x) < 0; }); } };
    }
    var ups = q.cols.filter(function (c) { return c.up; }), bad = null, sets = ups.map(function (c) { var f = t.fields[A.fieldAt(t, c.f)], p = updateOf(t, f, c.up); if (p.bad) { bad = bad || { bad: p.bad, col: q.cols.indexOf(c), part: "u" }; } return [A.fieldAt(t, c.f), p, f]; });
    if (bad) { return bad; }
    if (!ups.length) { return { bad: "The row Update To is empty. Type the new value under the field that must change." }; }
    rows.forEach(function (x) {
      var v = x.v.slice(), no = "";
      sets.forEach(function (s) { v[s[0]] = s[1].get(x.v); if (A.valueProblem(s[2], v[s[0]])) { no = "rule"; } });
      if (A.relProblem(st, t, v, x.v)) { no = "link"; }
      if (no) { lost++; why = why || no; } else { out.push([x, v]); }
    });
    return { n: rows.length, lost: lost, why: why, ask: "You are about to update " + rowsText(rows.length) + ".", go: function () { out.forEach(function (x) { x[0].v = x[1]; }); } };
  }
  function rowsText(n) { return n + (n === 1 ? " record" : " records"); }
  function updateOf(t, f, raw) {   // Update To -> {get: function (values), text} or {bad}
    var s = String(raw).trim(), p, k, want = f.t === "text" || f.t === "long" ? "text" : f.t;
    if (want === "text" && !/["\[\]&(]/.test(s)) { s = '"' + s + '"'; }   // Access puts the quotation marks round one word
    if (want === "date" && /^\d{1,2}[- ][A-Za-z]{3,9}[- ]\d{4}$/.test(s)) { s = "#" + s + "#"; }
    p = parse(s);
    if (p.bad) { return p; }
    if (unknown(t, p)) { return { bad: want !== "text" || /\[/.test(s) ? lostWords(unknown(t, p)[0]) + (/\[/.test(s) ? "" : " A field name needs square brackets.") : "Type text between quotation marks." }; }
    if (clash(t, p.tree)) { return { bad: "Data type mismatch: this calculation mixes text with numbers or dates." }; }
    k = kind(t, p.tree);
    if ((want === "text") !== (k === "text") || want === "yesno" && k !== "yesno" || want === "date" && k !== "date") { return { bad: "Data type mismatch: " + f.n + " is " + A.TYPES[f.t] + ", and the new value is not." }; }
    return { text: p.text, get: function (v) { var x = store(k, work(t, p.tree, v)); return x !== null && f.t === "number" && f.s === "Long Integer" ? round(x, 0) : f.t === "money" && x !== null ? round(x, 4) : x; } };
  }
  function lostText(x) { return { key: "because of key violations: a record with this primary key is there already", link: "because of key violations: another table has records that belong to it, or the linked record is not there", required: "because a required field is empty", rule: "because of validation rule violations", type: "because of a type conversion failure" }[x] || ""; }

  /* ---------- 6. Reports ---------- */
  function parseControl(raw) {   // "=Avg([Fee])" and also ="Bookings in " & [Enter the town]
    var s = String(raw || "").trim(), p, m;
    if (!s) { return { bad: "Type a formula, such as =Avg([Fee])." }; }
    if (s.charAt(0) !== "=") { return { bad: "A formula starts with =, such as =Avg([Fee])." }; }
    m = /^=\s*(average|mean|total)\s*\(/i.exec(s);
    if (m) { return { bad: "Access does not know " + m[1] + ". Use Sum, Avg, Max, Min or Count." + (/^(a|m)/i.test(m[1]) ? " The word for average is Avg." : "") }; }
    p = parse(s.slice(1), true);
    if (p.bad) { return p; }
    var t = p.tree;
    return { how: t[0] === "agg" ? AGG[t[1]] : "", field: t[0] === "agg" && t[2] && t[2][0] === "f" ? t[2][1] : "", tree: t, fields: p.fields, text: "=" + p.text };
  }
  function control(t, it, where, rows) {   // rows: the records of the group, or all of them. -> {text, n, field, how} or {text: "#Error", why}
    var p = parseControl(it.s), lost, k, v, list = rows || A.allRows(t), hasAgg = /"agg"/.test(JSON.stringify(p.tree || ""));
    if (p.bad) { return { text: "#Error", why: p.bad }; }
    if (hasAgg && (where === "ph" || where === "pf")) { return { text: "#Error", why: "A total cannot be in the page header or the page footer. Put it in the report footer or the group footer." }; }
    lost = unknown(t, p);
    if (lost) { return { text: "#Name?", why: "The report has no field called " + lost[0] + "." }; }
    if (clash(t, p.tree)) { return { text: "#Error", why: "This formula mixes text with numbers. " + (p.how ? p.how + " needs a field with numbers." : "Use & to join text.") }; }
    v = work(t, p.tree, list[0] ? list[0].v : null, list.map(function (r) { return r.v; }));
    k = kind(t, p.tree);
    v = store(k, v);
    return { text: v === null ? "" : k === "text" ? v : A.showValue(k === "date" ? "date" : k === "yesno" ? "yesno" : "number", v, it.fm || "", it.p), n: v, field: p.field, how: p.how };
  }

  /* ---------- 7. Forms. In f.m: cb: [{l, s, fm, p}] calculated controls, sub: {of, link, fields}, btn: [names], note, hl: the field that stands out ---------- */
  var BUTTONS = ["First Record", "Previous Record", "Next Record", "Last Record", "Add Record", "Save Record", "Close Form"];
  function readForm(f, s) { if (!s) { return; } if (s.calc) { f.m.cb = s.calc.map(function (c) { return { l: c.label, s: c.source, fm: c.format || "", p: c.decimals }; }); delete f.m.calc; } if (s.sub) { f.m.sub = { of: s.sub.of, link: s.sub.link, fields: s.sub.fields.slice() }; } if (s.buttons) { f.m.btn = s.buttons.slice(); delete f.m.buttons; } if (s.mark) { f.m.hl = s.mark; delete f.m.mark; } }
  function subRows(st, f, v) { var t = A.tableOf(st, f.of), c = A.tableOf(st, f.m.sub.of), i = A.fieldAt(t, f.m.sub.link), j = A.fieldAt(c, f.m.sub.link); return !v || v[i] === null ? [] : A.allRows(c).filter(function (r) { return r.v[j] !== null && A.same(r.v[j], v[i]); }); }
  function formCalc(st, f, b, v) { var t = A.tableOf(st, f.of), sub = f.m.sub && /Sum|Count|Avg|Max|Min/i.test(b.s) ? A.tableOf(st, f.m.sub.of) : null; return sub ? control(sub, b, "rf", subRows(st, f, v)) : control(t, b, "de", v ? [{ v: v }] : []); }
  function addSub(st, f, text) {   // a new record in the subform. The link field is filled in for you -> "" or what is wrong
    var m = f.m.sub, t = A.tableOf(st, f.of), c = A.tableOf(st, m.of), v = t.rows[Math.min(st.cur[t.name] || 0, t.rows.length - 1)], row, bad = "", miss;
    if (!v) { return "Save the record of the main form first."; }
    row = A.newRecord(c);
    row.v[A.fieldAt(c, m.link)] = v.v[A.fieldAt(t, m.link)];
    Object.keys(text).forEach(function (n) { var i = A.fieldAt(c, n), r; if (i < 0 || bad || c.fields[i].t === "auto" || A.same(n, m.link)) { return; } r = A.read(c.fields[i], text[n]); if (r.bad) { bad = r.bad; return; } row.v[i] = r.v; bad = A.valueProblem(c.fields[i], r.v); });
    if (bad) { return bad; }
    miss = A.missing(c, row);
    bad = miss >= 0 ? c.fields[miss].n + " cannot be empty." : A.keyProblem(c, row) || (A.relProblem(st, c, row.v, null) || {}).bad || "";
    if (!bad) { c.rows.push(row); }
    return bad;
  }

  /* ---------- Checks and steps ---------- */
  function named(st, c, list) { return c.name ? list.filter(function (o) { return [].concat(c.name).some(function (n) { return A.same(n, o.name); }); })[0] : list.filter(function (o) { return o.name === st.act; })[0] || list[list.length - 1]; }
  function plain(s) { return String(s).toLowerCase().replace(/[:\s]+/g, " ").trim(); }
  function thin(st) { return Object.assign({}, st, { tabs: st.tabs.map(function (t) { return Object.assign({}, t, { hid: [], rows: A.allRows(t).filter(function (r, i) { return i % 4 !== 2; }) }); }) }); }   // the same database with fewer records, so that a lucky answer does not pass
  function table(r, names) { return r.rows.map(function (x) { return JSON.stringify((names || x.v.map(function (y, i) { return i; })).map(function (i) { var v = x.v[i]; return typeof v === "number" ? Number(v.toFixed(5)) : v; })); }); }
  function sameResult(st, q, w, c, answers) {   // "" when both queries give the same result for these answers
    var p1 = prompts(st, q), p2 = prompts(st, w), keep = st.pv, a, b, x, y, at;
    if (p1.length !== p2.length) { return p1.length ? "a query that asks " + p1.length + (p1.length === 1 ? " question" : " questions") : "a query that asks nothing"; }
    function run(z, p) { st.pv = {}; p.forEach(function (n, i) { st.pv[n] = answers[i] === undefined ? "" : String(answers[i]); }); var r = A.runQuery(st, z); return r; }
    a = run(q, p1); b = run(w, p2); st.pv = keep; pv = keep || {};
    if (a.bad) { return "a query that cannot run (" + a.bad.replace(/\.$/, "") + ")"; }
    if (a.fields.length !== b.fields.length) { return a.fields.length + (a.fields.length === 1 ? " column" : " columns") + ": " + a.fields.map(function (f) { return f.n; }).join(", "); }
    if (c.names || b.cross) { x = b.fields.filter(function (f) { return A.fieldAt(a, f.n) < 0; })[0]; if (x) { return "no column " + x.n + " (there is " + a.fields.map(function (f) { return f.n; }).join(", ") + ")"; } at = b.fields.map(function (f) { return A.fieldAt(a, f.n); }); if (c.places && at.some(function (z, i) { return z !== i; })) { return "the columns in a different order"; } }
    x = table(a, at); y = table(b);
    if (!c.order) { x.sort(); y.sort(); }
    if (JSON.stringify(x) !== JSON.stringify(y)) { x = a.rows.length; return x !== b.rows.length ? rowsText(x) + (answers.length ? " when you type " + answers.map(function (z) { return z === "" ? "nothing" : z; }).join(" and ") : "") : c.order ? "the right number of records, but other values or another order" : "the right number of records, but other values"; }
    return "";
  }
  function check(c, st) {
    var t, f, q, r, x, y, got, w, i;
    if (c.type === "field_mask") {   // "pass": values that must fit, "stop": values that must not fit
      t = A.tableOf(st, c.table); f = t && t.fields[A.fieldAt(t, c.name)];
      if (!f) { return [false, "not there"]; }
      if (!f.im) { return [false, "no input mask"]; }
      x = (c.pass || []).filter(function (v) { return masked(f, v).bad; })[0]; y = (c.stop || []).filter(function (v) { return !masked(f, v).bad; })[0];
      return [!x && !y, x ? f.im + ", which stops " + x : f.im + ", which lets " + y + " in"];
    }
    if (c.type === "query_same") {   // "as": the right query. "answers": [["Saltmarsh"], [""]], one list for each test. "names": the names of the columns count, "places": their order, "order": the order of the records
      q = named(st, c, st.qs);
      if (!q) { return [false, "no query yet"]; }
      if (q.k && q.k !== "crosstab") { return [false, "a query of the type " + KIND[q.k]]; }
      w = A.readQuery(Object.assign({ name: "Right answer" }, c.as));
      x = (c.answers || [[]]).map(function (a) { return sameResult(st, q, w, c, a); }).filter(Boolean)[0];
      if (!x && !A.queryOf(st, q.tb[0])) { x = (c.answers || [[]]).map(function (a) { return sameResult(thin(st), q, w, c, a); }).filter(Boolean)[0]; if (x) { x = "the right result now, but not when the records change"; } }
      return [!x, x || ""];
    }
    if (c.type === "query_kind") { q = named(st, c, st.qs); if (!q) { return [false, "no query yet"]; } got = q.dp ? "duplicates" : q.k || (q.g ? "totals" : "select"); return [got === c.is && (!c.into || A.same(q.to, c.into)), { duplicates: "a Find Duplicates query", totals: "a query with totals", select: "a select query", crosstab: "a crosstab query", make: "a make table query for " + q.to, append: "an append query to " + q.to, update: "an update query", "delete": "a delete query" }[got]]; }
    if (c.type === "query_prompts") { q = named(st, c, st.qs); if (!q) { return [false, "no query yet"]; } got = prompts(st, q); return [got.length === c.is.length && c.is.every(function (w1) { return got.some(function (g) { return [].concat(w1).some(function (z) { return plain(z) === plain(g); }); }); }), got.length ? got.map(function (g) { return "[" + g + "]"; }).join(" and ") : "no question"]; }
    if (c.type === "query_source") { q = named(st, c, st.qs); return !q ? [false, "no query yet"] : [q.tb.length === 1 && A.same(q.tb[0], c.is), q.tb.join(" and ") || "nothing"]; }
    if (c.type === "exported") { x = (st.exp || []).filter(function (z) { return A.same(z.n, c.file); })[0]; return [!!x && (!c.of || A.same(x.of, c.of)), !x ? (st.exp || []).length ? st.exp.map(function (z) { return z.n; }).join(", ") : "no file yet" : "a file of " + x.of]; }
    if (c.type === "report_group_calc" || c.type === "report_says") {
      r = named(st, c, st.rs);
      if (!r) { return [false, "no report yet"]; }
      if (!r.m) { return [false, "a different kind of report"]; }
      t = A.srcOf(st, r);
      if (c.type === "report_group_calc") {   // "how" on "field" in the section "in" (gf or rf), "words": the label
        got = (r.m[c.in || "gf"] || []).filter(function (z) { return z.k === "c"; });
        x = got.filter(function (z) { var p = parseControl(z.s); return !p.bad && p.how === c.how && (c.how === "Count" || A.same(p.field, c.field)); })[0];
        if (!x) { return [false, got.length ? got.map(function (z) { return z.s; }).join(" and ") : "nothing in this section"]; }
        return [!c.words || [].concat(c.words).some(function (w2) { return plain(w2) === plain(x.l); }), x.l ? "the label \u201c" + x.l + "\u201d" : "no label beside it"];
      }
      y = [].concat(c.in || ["rh", "ph", "gh"]).map(function (k) { return (r.m[k] || []).map(function (z) { return z.k === "l" ? z.t : (z.l ? z.l + " " : "") + control(t, z, k, k === "gh" ? A.allRows(t).slice(0, 1) : null).text; }); });
      y = [].concat.apply([], y);   // report_says: a formula, not plain words, gives the text "has" for the answer "with"
      if (c.with) { x = st.pv; st.pv = {}; prompts(st, A.queryOf(st, r.of)).forEach(function (p, k) { st.pv[p] = c.with[k]; }); pv = st.pv; t = A.srcOf(st, r); y = [].concat.apply([], [].concat(c.in || ["rh", "ph", "gh"]).map(function (k) { return (r.m[k] || []).filter(function (z) { return z.k === "c"; }).map(function (z) { return (z.l ? z.l + " " : "") + control(t, z, k).text; }); })); st.pv = x; pv = x || {}; }
      return [y.some(function (s) { return [].concat(c.has).every(function (w3) { return plain(s).indexOf(plain(w3)) >= 0; }); }), y.join(" and ") || "nothing there"];
    }
    if (/^form_(sub|calc|button|note|mark)$/.test(c.type)) {
      f = named(st, c, st.fs);
      if (!f) { return [false, "no form yet"]; }
      t = A.tableOf(st, f.of);
      if (c.type === "form_note") { got = f.m.note || ""; return [[].concat(c.has).every(function (w4) { return plain(got).indexOf(plain(w4)) >= 0; }), got || "no instructions"]; }
      if (c.type === "form_mark") { return [!!f.m.hl && A.same(f.m.hl, c.field), f.m.hl || "nothing"]; }
      if (c.type === "form_button") { x = c.is.filter(function (b) { return (f.m.btn || []).indexOf(b) < 0; }); return [!x.length, (f.m.btn || []).join(", ") || "no buttons"]; }
      if (c.type === "form_sub") { x = f.m.sub; if (!x) { return [false, "no subform"]; } if (!A.same(x.of, c.of)) { return [false, "a subform of " + x.of]; } if (!A.same(x.link, c.link)) { return [false, "linked by " + x.link]; } return [!c.fields || c.fields.length === x.fields.length && c.fields.every(function (n) { return x.fields.some(function (z) { return A.same(z, n); }); }), "the fields " + x.fields.join(", ")]; }
      got = f.m.cb || [];   // form_calc: a box that gives the same values as "same", with the label "words"
      x = got.filter(function (b) { return t.rows.every(function (r1) { return formCalc(st, f, { s: b.s, fm: "" }, r1.v).text === formCalc(st, f, { s: c.same, fm: "" }, r1.v).text; }); })[0];
      if (!x) { return [false, got.length ? got.map(function (b) { return b.s; }).join(" and ") : "no calculated control"]; }
      return [!c.words || [].concat(c.words).some(function (w5) { return plain(w5) === plain(x.l); }), "the label \u201c" + x.l + "\u201d"];
    }
    if (c.type === "menu") {   // "kind": "switch" or "nav", "items": the objects that it opens, "exit": true for a line that closes the database
      x = named(st, c, st.mn || []);
      if (!x) { return [false, "no menu" + ((st.mn || []).length ? " with this name (there is " + st.mn[0].name + ")" : " yet")]; }
      if (c.kind && x.kind !== c.kind) { return [false, x.kind === "nav" ? "a Navigation Form" : "a switchboard"]; }
      i = (c.items || []).filter(function (n) { return !x.items.some(function (z) { return A.same(z[2], n); }); })[0];
      if (i) { return [false, "nothing that opens " + i]; }
      return [!c.exit || x.items.some(function (z) { return z[1] === "Exit"; }), "no line that closes the database"];
    }
    return null;
  }
  function menuBad(st, items) { var i, x; for (i = 0; i < items.length; i++) { x = items[i]; if (!x[0]) { return "Every line needs its words."; } if (x[1] !== "Exit" && !A.formOf(st, x[2]) && !A.repOf(st, x[2]) && !A.queryOf(st, x[2])) { return "Choose what \u201c" + x[0] + "\u201d opens."; } } return items.length ? "" : "Add a line first."; }
  function step(st, l) {   // the steps of a solution that are about this file
    var m, q = A.queryOf(st, st.act), f = A.formOf(st, st.act), r = A.repOf(st, st.act), c, x, p;
    function key(n) { return { "Group Header": "gh", "Group Footer": "gf", "Report Header": "rh", "Page Header": "ph", "Page Footer": "pf", "Report Footer": "rf" }[n]; }
    if ((m = /^\[Primary Key: (.+?) \+ (.+?)\]$/.exec(l))) { x = A.tableOf(st, st.act); x.draft.forEach(function (d) { d.pk = A.same(d.n, m[1]) || A.same(d.n, m[2]); }); return true; }
    if ((m = /^Field (\w+): Input Mask = (.+)$/.exec(l))) { x = A.tableOf(st, st.act).draft.filter(function (d) { return A.same(d.n, m[1]); })[0]; if (badMask(m[2])) { throw new Error(badMask(m[2])); } x.im = m[2]; return true; }
    if ((m = /^\[Find Duplicates Wizard: (.+?); (.+?); (.*?); (.+)\]$/.exec(l))) { x = m[2].split(", "); makeQuery(st, { of: m[1], dup: x, grid: x.concat(m[3] ? m[3].split(", ") : []).map(function (n) { return [n]; }) }, m[4]); return true; }
    if ((m = /^\[Crosstab Wizard: (.+?); (.+?); (.+?); (\w+) of (.+?); (.+)\]$/.exec(l))) { makeQuery(st, crossDesign(m[1], m[2].split(", "), m[3], m[5], m[4]), m[6]); return true; }
    if ((m = /^\[Switchboard: (.+)\]$/.exec(l))) { st.mn.push({ name: m[1], kind: "switch", items: [] }); A.openIn(st, m[1]); return true; }
    if ((m = /^\[Menu line: (.+?); (Open Form|Open Report|Open Query|Exit)(?:; (.+))?\]$/.exec(l))) { x = st.mn[st.mn.length - 1]; x.items.push([m[1], m[2], m[3] || ""]); p = menuBad(st, x.items); if (p) { throw new Error(p); } return true; }
    if ((m = /^\[Navigation Form: (.+?); (.+)\]$/.exec(l))) { x = { name: m[1], kind: "nav", items: m[2].split(", ").map(function (n) { return [n, A.formOf(st, n) ? "Open Form" : A.repOf(st, n) ? "Open Report" : "Open Query", n]; }) }; if (menuBad(st, x.items)) { throw new Error(menuBad(st, x.items)); } st.mn.push(x); A.openIn(st, m[1]); return true; }
    if ((m = /^\[Export (.+) as (.+)\]$/.exec(l))) { st.exp = (st.exp || []).concat({ n: m[2], of: m[1] }); return true; }
    if ((m = /^\[Open (.+) with: (.+)\]$/.exec(l))) { x = A.repOf(st, m[1]); p = prompts(st, A.queryOf(st, x ? x.of : m[1])); st.pv = {}; m[2].split("; ").forEach(function (v, i) { st.pv[p[i]] = v; }); A.openIn(st, m[1]); if (x) { x.view = "report"; } return true; }
    if (q) {
      if ((m = /^\[Add (?:query|table) (.+)\]$/.exec(l)) && A.queryOf(st, m[1])) { q.tb.push(A.queryOf(st, m[1]).name); return true; }
      if (l === "[Totals]") { setTotals(q, !q.g); return true; }
      if ((m = /^\[Query type: (Select|Crosstab|Make Table|Append|Update|Delete)(?:, (.+))?\]$/.exec(l))) { setKind(q, Object.keys(KIND).filter(function (k) { return KIND[k] === m[1]; })[0], m[2], st); return true; }
      if ((m = /^\[Run with: (.+)\]$/.exec(l))) { p = prompts(st, q); st.pv = {}; m[1].split("; ").forEach(function (v, i) { st.pv[p[i]] = v; }); x = A.runQuery(st, q); if (x.bad) { throw new Error(x.bad); } q.out = x; q.view = ""; return true; }
      if (l === "[Run]" && /^(make|append|update|delete)$/.test(q.k || "")) { x = action(st, q); if (x.bad) { throw new Error(x.bad); } x.go(); return true; }
      if ((m = /^Column (.+?)(?: \((\d)\))?: (.+)$/.exec(l)) && (/(Total|Crosstab|Append To|Update To) = /.test(m[3]) || m[2])) {
        c = q.cols.filter(function (d) { return A.same(d.f, m[1]); })[(m[2] || 1) - 1];
        if (!c) { throw new Error("no column: " + l); }
        m[3].split(/, (?=(?:Total|Crosstab|Append To|Update To|Sort|Show|Criteria|or) = )/).forEach(function (y) { var i = y.indexOf(" = "), k = y.slice(0, i), v = y.slice(i + 3); if (k === "Total") { c.g = v; if (v === "Where") { c.on = false; } } else if (k === "Crosstab") { c.cr = { "Row Heading": "row", "Column Heading": "col", Value: "value" }[v]; } else if (k === "Append To") { c.to = v; } else if (k === "Update To") { c.up = v; } else if (k === "Sort") { c.s = v === "Ascending" ? 1 : v === "Descending" ? -1 : 0; } else if (k === "Show") { c.on = v === "Yes"; } else { c.c[k === "or" ? 1 : 0] = v; } });
        return true;
      }
    }
    if (r && r.m) {
      if ((m = /^\[Label in (Group Header|Group Footer)(?:, (Left|Center|Right))?: (.+)\]$/.exec(l))) { (r.m[key(m[1])] = r.m[key(m[1])] || []).push({ k: "l", t: m[3], a: (m[2] || "left").toLowerCase() }); return true; }
      if ((m = /^\[Text Box in (Group Header|Group Footer|Report Header|Page Header|Page Footer|Report Footer): (.*?); (=.+?)(?:; ([^;"]+?))?(?:; (\d))?\]$/.exec(l))) { p = parseControl(m[3]); if (p.bad) { throw new Error(p.bad); } (r.m[key(m[1])] = r.m[key(m[1])] || []).push({ k: "c", l: m[2], s: p.text, fm: m[4] || "", p: m[5] === undefined ? undefined : +m[5] }); return true; }
    }
    if (f && f.m) {
      if ((m = /^\[Calculated box (.+?): (=.+?)(?:; (.+))?\]$/.exec(l))) { p = parseControl(m[2]); if (p.bad) { throw new Error(p.bad); } (f.m.cb = f.m.cb || []).push({ l: m[1], s: p.text, fm: m[3] || "" }); return true; }
      if ((m = /^\[Subform: (.+?); (.+?); Link = (\w+)\]$/.exec(l))) { f.m.sub = { of: m[1], link: m[3], fields: m[2].split(", ") }; return true; }
      if ((m = /^\[Button: (.+)\]$/.exec(l))) { (f.m.btn = f.m.btn || []).push(m[1]); return true; }
      if ((m = /^\[Form note: (.+)\]$/.exec(l))) { f.m.note = m[1]; return true; }
      if ((m = /^\[Highlight box (\w+)\]$/.exec(l))) { f.m.hl = m[1]; return true; }
      if ((m = /^\[Subform record: (.+)\]$/.exec(l))) { x = {}; m[1].split(", ").forEach(function (y) { var i = y.indexOf(" = "); x[y.slice(0, i)] = y.slice(i + 3); }); p = addSub(st, f, x); if (p) { throw new Error(p); } return true; }
    }
    return false;
  }
  function makeQuery(st, x, name) { var q = A.readQuery(Object.assign({ name: name }, x)); q.added = true; st.qs.push(q); A.openIn(st, name); return q; }
  function crossDesign(of, rows, col, value, how) { return { of: of, kind: "crosstab", grid: rows.map(function (n) { return [n, { total: "Group By", cross: "row" }]; }).concat([[col, { total: "Group By", cross: "col" }], [value, { total: how, cross: "value" }]]) }; }
  function setTotals(q, now) { q.g = now || undefined; if (!now) { delete q.g; } q.cols.forEach(function (c) { if (now) { c.g = c.g || "Group By"; } else { delete c.g; } }); }
  function setKind(q, k, to, st) {
    q.k = k; if (!k) { delete q.k; }
    if (to) { q.to = to; } else { delete q.to; }
    if (k === "crosstab") { setTotals(q, true); } else if (k && q.g && k !== "make" && k !== "append") { setTotals(q, false); }
    if (k !== "crosstab") { q.cols.forEach(function (c) { delete c.cr; }); }
    if (k === "append") { var t = A.tableOf(st, to); q.cols.forEach(function (c) { var i = t ? A.fieldAt(t, outName(c)) : -1; c.to = i < 0 ? "" : t.fields[i].n; }); } else { q.cols.forEach(function (c) { delete c.to; }); }
    if (k !== "update") { q.cols.forEach(function (c) { delete c.up; }); }
  }

  var api = { link: function (a, m) { A = a; M = m; }, now: function (st) { on = !!st.adv; pv = st.pv || {}; }, isOn: function () { return on; }, turn: function (x) { on = !!x; }, masked: masked, badMask: badMask, criteria: criteria, prompts: prompts, promptsIn: promptsIn, parse: parse, parseCalc: parseCalc, calcOn: calcOn, readQuery: readQuery, extra: extra, putExtra: putExtra,
    asTable: asTable, group: group, onlyDouble: onlyDouble, action: action, lostText: lostText, updateOf: updateOf, parseControl: parseControl, control: control, readForm: readForm, subRows: subRows, formCalc: formCalc, addSub: addSub, check: check, step: step, menuBad: menuBad, setTotals: setTotals, setKind: setKind,
    crossDesign: crossDesign, makeQuery: makeQuery, outName: outName, HOW: HOW, KIND: KIND, BUTTONS: BUTTONS, rowsText: rowsText };
  if (typeof window !== "undefined") { window.AccessExtra = api; }
  if (typeof module !== "undefined") { module.exports = api; }
})();
