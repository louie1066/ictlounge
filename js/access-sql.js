/* Access Expert: reads and runs Access SQL (Sections 3 and 4), and works out expressions for the macros and the VBA of the later sections.
   Load order: this file, js/access-expert.js and the other files of Access Expert, js/access-course.js, js/py-course.js. It gives window.AccessSQL. It has no page parts, so Node can test it.

   db: { T: [{n: name, k: "KeyField", f: [{n, t, fm}], r: [[values]]}], Q: [{n: name, sql: text}], fn: {name: function} }.
   Types: text, long, number, money, date, yesno, auto. A date in a table is text such as "2027-01-08" (or "09:30:00"). In an expression it is a D (a number of days).

   What it knows: SELECT (DISTINCT, TOP n), FROM with INNER, LEFT and RIGHT JOIN (round brackets for more than one, as Access needs), (SELECT ...) AS x, WHERE, GROUP BY, HAVING, ORDER BY, UNION and UNION ALL,
   subqueries (IN, EXISTS and one value), UPDATE, INSERT INTO (VALUES or SELECT) and DELETE.
   run(sql, db) -> {f: [{n, t, fm}], r: [[values]]} for a SELECT, {act: "update" | "insert" | "delete", n: records, go: function} for the others, or {bad: what to tell the learner, at: position}.
   expr(text, scope, db) -> {v} or {bad}. scope: {name: value} or a function (name) -> value. */
(function () {
  "use strict";
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], LONG = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  function D(n) { this.n = n; }
  D.prototype.valueOf = function () { return this.n; };
  D.prototype.toString = function () { return showDate(this); };
  function low(s) { return String(s).trim().toLowerCase(); }
  function same(a, b) { return low(a) === low(b); }
  function err(t, at) { var e = new Error(t); e.sql = true; e.at = at; return e; }
  function day(n) { return new Date(Math.round((Math.floor(n + 1e-9) - 25569) * 864e5)); }
  function serial(y, m, d) { return Date.UTC(y, m, d) / 864e5 + 25569; }
  function toDate(s) {   // "2027-01-08", "8-Jan-2027", "09:30:00" -> D, or null
    var m, x = String(s).trim(), t = 0, k;
    m = /(?:^|\s)(\d{1,2}):(\d{2})(?::(\d{2}))?$/.exec(x);
    if (m) { t = (+m[1] * 3600 + +m[2] * 60 + +(m[3] || 0)) / 86400; x = x.slice(0, m.index).trim(); if (!x) { return new D(t); } }
    m = /^(\d{4})-(\d{1,2})-(\d{1,2})$/.exec(x);
    if (m) { m = [0, +m[1], +m[2] - 1, +m[3]]; } else {
      m = /^(\d{1,2})[\s\-\/.]+([a-z]{3})[a-z]*[\s\-\/.,]+(\d{4}|\d{2})$/i.exec(x);
      if (m) { k = MON.map(low).indexOf(low(m[2])); m = k < 0 ? null : [0, +m[3] < 100 ? 2000 + +m[3] : +m[3], k, +m[1]]; } else {
        m = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(x);   // in SQL, Access reads #3/8/2027# as month / day / year
        m = m ? (+m[1] > 12 ? [0, +m[3], +m[2] - 1, +m[1]] : [0, +m[3], +m[1] - 1, +m[2]]) : null;
      }
    }
    if (!m) { return null; }
    k = new Date(Date.UTC(m[1], m[2], m[3]));
    return k.getUTCDate() === m[3] && k.getUTCMonth() === m[2] ? new D(serial(m[1], m[2], m[3]) + t) : null;
  }
  function two(n) { return ("0" + n).slice(-2); }
  function clock(n) { var s = Math.round((n - Math.floor(n + 1e-9)) * 86400); return two(Math.floor(s / 3600)) + ":" + two(Math.floor(s / 60) % 60) + ":" + two(s % 60); }
  function showDate(d) { var x = day(d.n); return d.n < 1 ? clock(d.n) : x.getUTCDate() + "-" + MON[x.getUTCMonth()] + "-" + x.getUTCFullYear() + (d.n % 1 > 1e-6 ? " " + clock(d.n) : ""); }
  function fromD(d) { var x = day(d.n); return d.n < 1 ? clock(d.n) : x.toISOString().slice(0, 10); }
  function inn(t, v) { return v === undefined || v === null ? null : t === "date" ? toDate(v) : v; }   // a value of a table -> a value of an expression
  function out(v) { return v instanceof D ? fromD(v) : typeof v === "number" ? Number(v.toFixed(9)) : v === undefined ? null : v; }
  function str(v) { return v === null || v === undefined ? "" : v === true ? "-1" : v === false ? "0" : v instanceof D ? showDate(v) : typeof v === "number" ? String(Number(v.toFixed(9))) : String(v); }
  function commas(n) { return Math.abs(n).toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
  function show(t, v, fm) {   // a value of a table as Access shows it
    if (t === "yesno") { return v === null ? "" : v ? "Yes" : "No"; }
    if (v === null || v === undefined) { return ""; }
    if (t === "money") { return (v < 0 ? "-$" : "$") + commas(v); }
    if (t === "date") { var d = toDate(v); return !d ? String(v) : fm ? format(d, fm) : showDate(d).replace(/^(\d\d:\d\d):00$/, "$1"); }
    if (fm === "Fixed") { return Number(v).toFixed(2); }
    if (fm === "Percent") { return (v * 100).toFixed(2) + "%"; }
    return typeof v === "number" ? String(Number(v.toFixed(4))) : String(v);
  }
  function format(v, f) {
    var x, s = String(f), n;
    if (v === null) { return ""; }
    if (v instanceof D) {
      x = day(v.n);
      if (/^long date$/i.test(s)) { s = "dddd, d mmmm yyyy"; } else if (/^medium date$/i.test(s)) { s = "dd-mmm-yy"; } else if (/^short date$/i.test(s)) { s = "dd/mm/yyyy"; }
      n = clock(v.n).split(":");
      return s.replace(/\\(.)|d{1,4}|m{1,4}|y{4}|yy|h{1,2}|n{1,2}|s{1,2}/gi, function (p, q) {
        if (q) { return q; }
        p = p.toLowerCase();
        return p === "dddd" ? DAYS[x.getUTCDay()] : p === "ddd" ? DAYS[x.getUTCDay()].slice(0, 3) : p === "dd" ? two(x.getUTCDate()) : p === "d" ? x.getUTCDate() : p === "mmmm" ? LONG[x.getUTCMonth()] : p === "mmm" ? MON[x.getUTCMonth()] : p === "mm" ? two(x.getUTCMonth() + 1) : p === "m" ? x.getUTCMonth() + 1
          : p === "yyyy" ? x.getUTCFullYear() : p === "yy" ? two(x.getUTCFullYear() % 100) : p === "hh" ? n[0] : p === "h" ? +n[0] : p === "nn" ? n[1] : p === "n" ? +n[1] : p === "ss" ? n[2] : +n[2];
      });
    }
    if (typeof v !== "number") { return str(v); }
    if (/^currency$/i.test(s)) { return show("money", v); }
    if (/^(fixed|standard)$/i.test(s)) { return /^f/i.test(s) ? v.toFixed(2) : (v < 0 ? "-" : "") + commas(v); }
    if (/^percent$/i.test(s)) { return (v * 100).toFixed(2) + "%"; }
    x = /^([^0#]*)([0#,]*)(\.(0+))?(%?)$/.exec(s);
    if (!x) { return str(v); }
    n = (x[5] ? v * 100 : v).toFixed(x[4] ? x[4].length : 0);
    if (x[2].indexOf(",") >= 0) { n = n.replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
    while (n.split(".")[0].length < x[2].replace(/[^0]/g, "").length) { n = "0" + n; }
    return x[1] + n + x[5];
  }

  /* ---------- Reading ---------- */
  var KEY = /^(select|distinct|top|from|where|group|having|order|by|inner|left|right|join|on|as|and|or|not|in|like|between|is|null|union|all|asc|desc|update|set|insert|into|values|delete|exists|percent|mod|true|false|full|outer)$/i;
  function lex(s) {   // -> [{k: "n" number, "s" text, "d" date, "b" [name], "w" word, "o" sign, v, at}]
    var out = [], re = /\s+|(--[^\n]*)|(\d+\.?\d*|\.\d+)|"((?:[^"]|"")*)"|'((?:[^']|'')*)'|#([^#\n]*)#|\[([^\]\n]*)\]|([A-Za-z_\u00c0-\u024f][\w\u00c0-\u024f]*)|(<=|>=|<>|!=|==|[-+*\/\\&<>=(),;.^!])/g, m, end = 0;
    s = String(s).replace(/[\u201c\u201d]/g, '"').replace(/[\u2018\u2019]/g, "'").replace(/\u00a0/g, " ");
    while (end < s.length) {
      re.lastIndex = end; m = re.exec(s);
      if (!m || m.index !== end) {
        m = s.charAt(end);
        throw err(m === '"' || m === "'" ? "A quotation mark is missing. Text needs one at each end, such as \"Fenwick\"." : m === "#" ? "A # is missing. A date needs one at each end, such as #8-Jan-2027#." : m === "[" ? "A square bracket is missing. A name needs one at each end, such as [First Name]." : m === "%" ? "Access uses * and not % for \u201cany letters\u201d." : "Access cannot read the sign " + m + " here.", end);
      }
      end = re.lastIndex;
      if (m[1] !== undefined) { if (!out.length) { continue; } throw err("Access allows a comment only at the start of a query. Take out the part after --.", m.index); }
      if (m[2] !== undefined) { out.push({ k: "n", v: Number(m[2]), at: m.index }); } else if (m[3] !== undefined) { out.push({ k: "s", v: m[3].replace(/""/g, '"'), at: m.index }); } else if (m[4] !== undefined) { out.push({ k: "s", v: m[4].replace(/''/g, "'"), at: m.index }); }
      else if (m[5] !== undefined) { var d = toDate(m[5]); if (!d) { throw err("#" + m[5] + "# is not a date. Write a date such as #8-Jan-2027#.", m.index); } out.push({ k: "d", v: d, raw: m[5], at: m.index }); }
      else if (m[6] !== undefined) { out.push({ k: "b", v: m[6].trim(), at: m.index }); } else if (m[7]) { out.push({ k: "w", v: m[7], at: m.index }); } else if (m[8]) { if (m[8] === "!=" || m[8] === "==") { throw err(m[8] === "!=" ? "In Access, \u201cnot equal\u201d is <> and not !=." : "Access uses one = sign.", m.index); } out.push({ k: "o", v: m[8], at: m.index }); }
    }
    out.end = s.length;
    return out;
  }
  function parser(s) {
    var T = lex(s), i = 0;
    function word(w) { var t = T[i]; return !!t && t.k === "w" && low(t.v) === w; }
    function sign(o) { var t = T[i]; return !!t && t.k === "o" && t.v === o; }
    function take(w) { if (word(w)) { i++; return true; } return false; }
    function at() { return T[i] ? T[i].at : T.end; }
    function near() { return T[i] ? "\u201c" + s.slice(T[i].at, T[i + 3] ? T[i + 3].at : undefined).trim() + "\u201d" : "the end"; }
    function need(w, tip) { if (!take(w)) { throw err(tip || "Access expects " + w.toUpperCase() + " before " + near() + ".", at()); } }
    function open() { if (!sign("(")) { throw err("Access expects ( before " + near() + ".", at()); } i++; }
    function shut() { if (!sign(")")) { throw err("A round bracket is missing. Every ( needs a ).", at()); } i++; }
    function name(what) { var t = T[i]; if (!t || t.k !== "b" && (t.k !== "w" || KEY.test(t.v))) { throw err("Access expects " + (what || "a name") + " before " + near() + ".", at()); } i++; return t.v; }

    /* expressions */
    function or() { var a = and(), p; while (word("or")) { p = at(); i++; a = { k: "or", a: a, b: and(), at: p }; } return a; }
    function and() { var a = not(), p; while (word("and")) { p = at(); i++; a = { k: "and", a: a, b: not(), at: p }; } return a; }
    function not() { if (word("not") && !(T[i + 1] && low(T[i + 1].v) === "exists")) { i++; return { k: "not", a: not() }; } return comp(); }
    function comp() {
      var a = amp(), o, n, p = at(), x;
      for (;;) {
        if (T[i] && T[i].k === "o" && /^(<=|>=|<>|<|>|=)$/.test(T[i].v)) { o = T[i++].v; if (T[i] && T[i].k === "o" && /^[<>=]$/.test(T[i].v)) { throw err("The signs are the wrong way round. Write >= or <= or <>.", T[i].at); } if (word("null")) { throw err("Nothing is ever equal to Null. Write Is Null or Is Not Null.", p); } a = { k: "cmp", o: o, a: a, b: amp(), at: p }; continue; }
        n = false;
        if (word("not") && T[i + 1] && /^(in|like|between)$/i.test(T[i + 1].v)) { n = true; i++; }
        if (take("like")) { a = { k: "like", a: a, b: amp(), n: n, at: p }; continue; }
        if (take("between")) { x = amp(); need("and", "Between needs two values with And: Between 10 And 20."); a = { k: "between", a: a, b: x, c: amp(), n: n, at: p }; continue; }
        if (take("in")) { open(); if (word("select")) { x = { k: "in", a: a, q: query(), n: n, at: p }; } else { x = { k: "in", a: a, l: [or()], n: n, at: p }; while (sign(",")) { i++; x.l.push(or()); } } shut(); a = x; continue; }
        if (take("is")) { n = take("not"); need("null", "After Is, write Null or Not Null."); a = { k: "null", a: a, n: n }; continue; }
        return a;
      }
    }
    function chain(next, ops) { var a = next(), o, p; while (T[i] && (T[i].k === "o" && ops.indexOf(T[i].v) >= 0 || T[i].k === "w" && ops.indexOf(low(T[i].v)) >= 0)) { p = at(); o = low(T[i++].v); a = { k: "op", o: o, a: a, b: next(), at: p }; } return a; }
    function amp() { return chain(plus, ["&"]); }
    function plus() { return chain(mod, ["+", "-"]); }
    function mod() { return chain(whole, ["mod"]); }
    function whole() { return chain(times, ["\\"]); }
    function times() { return chain(minus, ["*", "/"]); }
    function minus() { if (sign("-")) { i++; return { k: "neg", a: minus() }; } if (sign("+")) { i++; } return chain(one, ["^"]); }
    function one() {
      var t = T[i], x, a, n;
      if (!t) { throw err("The SQL stops too soon. Something is missing at the end.", T.end); }
      if (t.k === "n" || t.k === "s" || t.k === "d") { i++; return { k: "v", v: t.v, d: t.raw, at: t.at }; }
      if (sign("(")) { i++; x = word("select") ? { k: "sub", q: query(), at: t.at } : { k: "(", a: or() }; shut(); return x; }
      if (word("null")) { i++; return { k: "v", v: null }; }
      if (word("true") || word("false")) { i++; return { k: "v", v: low(t.v) === "true" }; }
      if (word("exists") || word("not")) { n = take("not"); need("exists"); open(); x = { k: "exists", q: query(), n: n }; shut(); return x; }
      if (t.k === "w" && !KEY.test(t.v) || t.k === "w" && /^(left|right)$/i.test(t.v) && T[i + 1] && T[i + 1].v === "(") {
        if (T[i + 1] && T[i + 1].k === "o" && T[i + 1].v === "(") {
          i += 2; a = [];
          if (sign("*")) { i++; shut(); return { k: "fn", f: low(t.v), star: true, a: a, at: t.at, n: t.v }; }
          if (word("distinct")) { throw err("Access has no " + t.v + "(DISTINCT ...). Use a query with DISTINCT inside another query.", at()); }
          while (!sign(")")) { a.push(or()); if (sign(",")) { i++; } else if (!sign(")")) { throw err(T[i] ? "Put a comma between the parts of " + t.v + "." : "A round bracket is missing. Every ( needs a ).", at()); } }
          i++;
          return { k: "fn", f: low(t.v), a: a, at: t.at, n: t.v };
        }
      }
      if (t.k === "b" || t.k === "w" && !KEY.test(t.v)) {
        i++; x = { k: "f", n: t.v, t: "", at: t.at, br: t.k === "b" };
        while (sign(".") || sign("!")) { i++; if (sign("*")) { i++; return { k: "all", t: x.n }; } x = { k: "f", t: x.t ? x.t + "!" + x.n : x.n, n: name("a field name"), at: t.at, br: x.br }; }
        return x;
      }
      if (sign("*")) { throw err("The * is in a place where Access cannot read it.", at()); }
      throw err(t.k === "w" ? "Access does not expect the word " + t.v.toUpperCase() + " here. Is something missing before it, or is there a comma too many?" : t.v === ")" ? "There is a ) with no ( before it, or something is missing in the brackets." : "Something is missing before " + near() + ".", t.at);
    }

    /* statements */
    function source() {
      var x, p = at();
      if (sign("(")) { i++; if (word("select")) { x = { k: "sub", q: query(), at: p }; shut(); take("as"); x.as = name("a name for the query in brackets, such as AS Totals,"); return x; } x = joins(true); shut(); return x; }
      x = { k: "tab", n: name("the name of a table"), at: p };
      if (take("as")) { x.as = name("a short name"); } else if (T[i] && (T[i].k === "b" || T[i].k === "w" && !KEY.test(T[i].v))) { x.as = name(); }
      return x;
    }
    function joins() {
      var a = source(), how, p, n = 0;
      while (/^(inner|left|right|join|full|outer)$/i.test(T[i] && T[i].k === "w" ? T[i].v : "")) {
        p = at(); how = low(T[i].v);
        if (how === "join") { throw err("Access needs the kind of join. Write INNER JOIN, LEFT JOIN or RIGHT JOIN.", p); }
        if (how === "full") { throw err("Access has no FULL OUTER JOIN. Use a LEFT JOIN and a RIGHT JOIN with UNION.", p); }
        if (n++) { throw err("Access needs round brackets when there is more than one join: FROM (A INNER JOIN B ON ...) INNER JOIN C ON ...", p); }
        i++; take("outer"); need("join");
        a = { k: "join", how: how, a: a, b: source(), at: p };
        need("on", "A join needs ON and the two fields: ON Customers.CustomerID = Jobs.CustomerID."); a.on = or();
      }
      return a;
    }
    function select() {
      var q = { k: "select", cols: [], from: [], at: at() }, x;
      need("select");
      if (take("distinct")) { q.distinct = true; }
      if (take("top")) { if (!T[i] || T[i].k !== "n") { throw err("TOP needs a number: SELECT TOP 5 ...", at()); } q.top = T[i++].v; if (take("percent")) { q.percent = true; } }
      do {
        if (word("from")) { throw err("There is a comma too many before FROM, or no field after SELECT.", at()); }
        if (sign("*")) { i++; q.cols.push({ x: { k: "all" } }); } else { x = { at: at(), x: or() }; if (take("as")) { if (T[i] && T[i].k === "s") { throw err("After AS, write the new name without quotation marks. A name with a space needs [ ].", at()); } x.as = name("the new name after AS"); } else if (T[i] && (T[i].k === "b" || T[i].k === "w" && !KEY.test(T[i].v))) { throw err("A comma is missing before " + near() + ", or the word AS.", at()); } x.end = at(); q.cols.push(x); }
      } while (sign(",") && ++i);
      if (take("from")) { do { q.from.push(joins()); } while (sign(",") && ++i); }
      if (take("where")) { q.where = or(); }
      if (take("group")) { need("by", "Write GROUP BY."); q.group = []; do { q.group.push(or()); } while (sign(",") && ++i); }
      if (word("where") && q.group) { throw err("WHERE goes before GROUP BY. To choose groups, use HAVING.", at()); }
      if (take("having")) { q.having = or(); }
      return q;
    }
    function query() {
      var q = select(), all, p;
      while (word("union")) { i++; all = take("all"); q = { k: "union", all: all, a: q, b: select() }; }
      if (take("order")) { need("by", "Write ORDER BY."); q.order = []; do { p = at(); q.order.push({ x: or(), at: p, desc: take("desc") || (take("asc"), false) }); } while (sign(",") && ++i); }
      if (/^(where|group|having|from|select)$/i.test(T[i] && T[i].k === "w" ? T[i].v : "")) { throw err(T[i].v.toUpperCase() + " is in the wrong place. The order is SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY.", at()); }
      return q;
    }
    function statement() {
      var q, x;
      if (!T.length) { throw err("The SQL window is empty. Type a query that starts with SELECT.", 0); }
      if (word("select")) { q = query(); }
      else if (take("update")) { q = { k: "update", from: [joins()], set: [] }; need("set", "UPDATE needs SET: UPDATE Jobs SET Paid = True WHERE ..."); do { x = one(); if (x.k !== "f") { throw err("SET needs a field, then = and the new value.", at()); } if (!sign("=")) { throw err("SET needs = between the field and the new value.", at()); } i++; q.set.push([x, amp()]); } while (sign(",") && ++i); if (take("where")) { q.where = or(); } }
      else if (take("insert")) { need("into"); q = { k: "insert", into: name("the name of a table"), cols: [] }; if (sign("(")) { i++; do { q.cols.push(name("a field name")); } while (sign(",") && ++i); shut(); } if (take("values")) { open(); q.vals = [or()]; while (sign(",")) { i++; q.vals.push(or()); } shut(); } else if (word("select")) { q.q = query(); } else { throw err("After INSERT INTO comes VALUES (...) or a SELECT.", at()); } }
      else if (take("delete")) { q = { k: "delete" }; if (sign("*")) { i++; } else if (T[i] && !word("from")) { x = one(); } need("from"); q.from = [joins()]; if (take("where")) { q.where = or(); } }
      else { throw err("A query starts with SELECT, UPDATE, INSERT INTO or DELETE. This one starts with " + near() + ".", at()); }
      if (sign(";")) { i++; }
      if (T[i]) { throw err(T[i - 1] && T[i - 1].v === ";" ? "There is text after the ;. A query ends there." : "Access cannot read this part: " + near() + ". Is a comma, a sign or AND missing before it?", at()); }
      return q;
    }
    return { statement: statement, expression: function () { var x; if (!T.length) { throw err("Type an expression.", 0); } if (sign("=")) { i++; } x = or(); if (T[i]) { throw err(sign(")") ? "There is a ) with no ( before it." : "Two parts have no sign between them, near " + near() + ".", at()); } return x; } };
  }

  /* ---------- Working out ---------- */
  var AGG = { sum: 1, avg: 1, count: 1, min: 1, max: 1 };
  function num(v, at) { if (v === true) { return -1; } if (v === false) { return 0; } if (v instanceof D) { return v.n; } if (typeof v === "string") { if (/^\s*-?[\d.]+\s*$/.test(v)) { return Number(v); } throw err("Data type mismatch in criteria expression. \u201c" + v + "\u201d is text, and Access needs a number here.", at); } return v; }
  function cmp(a, b, at) {
    if (typeof a === "string" !== (typeof b === "string")) { throw err("Data type mismatch in criteria expression. One side is text and the other side is a number or a date. Text needs \" \", a date needs # #, and a number needs nothing.", at); }
    if (typeof a === "string") { a = a.toLowerCase(); b = b.toLowerCase(); return a < b ? -1 : a > b ? 1 : 0; }
    a = num(a); b = num(b);
    return Math.abs(a - b) < 1e-9 ? 0 : a < b ? -1 : 1;
  }
  function order(a, b) { return a === null ? b === null ? 0 : -1 : b === null ? 1 : typeof a === "string" !== (typeof b === "string") ? 0 : cmp(a, b); }
  function like(v, p) { return new RegExp("^" + String(p).replace(/\[!/g, "[^").replace(/\[([^\]]*)\]|[.+^${}()|\\]|\*|\?|#/g, function (x) { return x.charAt(0) === "[" && x.length > 2 ? (x.length === 3 && /[*?#]/.test(x) ? "\\" + x.charAt(1) : x) : x === "*" ? "[\\s\\S]*" : x === "?" ? "[\\s\\S]" : x === "#" ? "\\d" : "\\" + x; }) + "$", "i").test(str(v)); }
  function round(n, d) { var k = Math.pow(10, d || 0), x = Number((n * k).toFixed(7)), r = Math.round(x); if (Math.abs(x % 1) === 0.5 && r % 2) { r -= 1; } return r / k; }
  function parts(u, a, b) { var x = day(a), y = day(b); u = low(u); if (u === "yyyy") { return y.getUTCFullYear() - x.getUTCFullYear(); } if (u === "m") { return (y.getUTCFullYear() - x.getUTCFullYear()) * 12 + y.getUTCMonth() - x.getUTCMonth(); } if (u === "h") { return Math.floor(b * 24 + 1e-6) - Math.floor(a * 24 + 1e-6); } if (u === "n") { return Math.round((b - a) * 1440); } if (u === "ww") { return Math.floor((b - y.getUTCDay() - (a - x.getUTCDay())) / 7 + 1e-9); } return Math.floor(b + 1e-9) - Math.floor(a + 1e-9); }
  function dateAdd(u, n, d) { u = low(u); if (u === "d") { return new D(d.n + n); } if (u === "ww") { return new D(d.n + 7 * n); } if (u === "h") { return new D(d.n + n / 24); } if (u === "n") { return new D(d.n + n / 1440); } var x = day(d.n), y = new Date(Date.UTC(x.getUTCFullYear() + (u === "yyyy" ? n : 0), x.getUTCMonth() + (u === "m" ? n : 0), 1)), last = new Date(Date.UTC(y.getUTCFullYear(), y.getUTCMonth() + 1, 0)).getUTCDate(); return new D(serial(y.getUTCFullYear(), y.getUTCMonth(), Math.min(last, x.getUTCDate())) + d.n % 1); }
  var FN = {   // name: [fewest, most parts, function, kind of the answer]
    left: [2, 2, function (a) { return str(a[0]).slice(0, a[1]); }, "text"], right: [2, 2, function (a) { return a[1] > 0 ? str(a[0]).slice(-a[1]) : ""; }, "text"], mid: [2, 3, function (a) { return str(a[0]).substr(a[1] - 1, a[2] === undefined ? 1e4 : a[2]); }, "text"], len: [1, 1, function (a) { return str(a[0]).length; }, "number"],
    ucase: [1, 1, function (a) { return str(a[0]).toUpperCase(); }, "text"], lcase: [1, 1, function (a) { return str(a[0]).toLowerCase(); }, "text"], trim: [1, 1, function (a) { return str(a[0]).trim(); }, "text"], instr: [2, 2, function (a) { return low(str(a[0])).indexOf(low(str(a[1]))) + 1; }, "number"], replace: [3, 3, function (a) { return str(a[0]).split(str(a[1])).join(str(a[2])); }, "text"],
    year: [1, 1, function (a) { return day(num(a[0])).getUTCFullYear(); }, "number"], month: [1, 1, function (a) { return day(num(a[0])).getUTCMonth() + 1; }, "number"], day: [1, 1, function (a) { return day(num(a[0])).getUTCDate(); }, "number"], weekday: [1, 1, function (a) { return day(num(a[0])).getUTCDay() + 1; }, "number"], weekdayname: [1, 2, function (a) { return DAYS[a[0] - 1].slice(0, a[1] ? 3 : 20); }, "text"], monthname: [1, 2, function (a) { return (a[1] ? MON : LONG)[a[0] - 1]; }, "text"],
    date: [0, 0, function (a, c) { return c.db.today ? toDate(c.db.today) : (a = new Date(), new D(serial(a.getFullYear(), a.getMonth(), a.getDate()))); }, "date"], now: [0, 0, function (a, c) { a = new Date(); return new D((c.db.today ? toDate(c.db.today).n : serial(a.getFullYear(), a.getMonth(), a.getDate())) + (a.getHours() * 60 + a.getMinutes()) / 1440); }, "date"],
    datediff: [3, 3, function (a) { return parts(a[0], num(a[1]), num(a[2])); }, "number"], dateadd: [3, 3, function (a) { return dateAdd(a[0], a[1], a[2]); }, "date"], dateserial: [3, 3, function (a) { return new D(serial(a[0], a[1] - 1, a[2])); }, "date"],
    round: [1, 2, function (a) { return round(num(a[0]), a[1]); }, 0], int: [1, 1, function (a) { return Math.floor(num(a[0]) + 1e-9); }, "number"], abs: [1, 1, function (a) { return Math.abs(num(a[0])); }, 0], format: [2, 2, function (a) { return format(a[0], a[1]); }, "text"],
    nz: [1, 2, function (a) { return a[0] === null ? a[1] === undefined ? 0 : a[1] : a[0]; }, 0], isnull: [1, 1, function (a) { return a[0] === null; }, "yesno"], iif: [3, 3, null, 1], val: [1, 1, function (a) { return parseFloat(str(a[0])) || 0; }, "number"], isdate: [1, 1, function (a) { return a[0] instanceof D || a[0] !== null && !!toDate(a[0]); }, "yesno"], isnumeric: [1, 1, function (a) { return a[0] !== null && /^\s*-?[\d.]+\s*$/.test(str(a[0])); }, "yesno"],
    cstr: [1, 1, function (a) { return str(a[0]); }, "text"], cint: [1, 1, function (a) { return round(num(a[0])); }, "number"], clng: [1, 1, function (a) { return round(num(a[0])); }, "number"], ccur: [1, 1, function (a) { return round(num(a[0]), 4); }, "money"], cdbl: [1, 1, function (a) { return num(a[0]); }, "number"], cdate: [1, 1, function (a) { var d = a[0] instanceof D ? a[0] : toDate(a[0]); if (!d) { throw err("Type mismatch. \u201c" + a[0] + "\u201d is not a date."); } return d; }, "date"],
    dlookup: [2, 3, function (a, c) { return domain("lookup", a, c); }, 2], dcount: [2, 3, function (a, c) { return domain("count", a, c); }, "number"], dsum: [2, 3, function (a, c) { return domain("sum", a, c); }, 2], dmax: [2, 3, function (a, c) { return domain("max", a, c); }, 2], dmin: [2, 3, function (a, c) { return domain("min", a, c); }, 2], davg: [2, 3, function (a, c) { return domain("avg", a, c); }, 2]
  };
  function domain(how, a, c) {   // DLookup, DCount and so on
    var r = run("SELECT " + (a[0] === "*" ? "*" : a[0]) + " FROM [" + String(a[1]).replace(/[\[\]]/g, "") + "]" + (a[2] ? " WHERE " + a[2] : ""), c.db), v;
    if (r.bad) { throw err(/Data type mismatch/.test(r.bad) ? r.bad : r.bad + " (in D" + how.charAt(0).toUpperCase() + how.slice(1) + ")"); }
    if (how === "count") { return r.r.filter(function (x) { return a[0] === "*" || x[0] !== null; }).length; }
    v = r.r.map(function (x) { return inn(r.f[0].t, x[0]); });
    return how === "lookup" ? v.length ? v[0] : null : total(how, v);
  }
  function total(how, list) {
    list = list.filter(function (v) { return v !== null; });
    if (how === "count") { return list.length; }
    if (!list.length) { return null; }
    if (how === "min" || how === "max") { return list.reduce(function (a, b) { return (cmp(b, a) < 0) === (how === "min") ? b : a; }); }
    return list.reduce(function (a, b) { return a + num(b); }, 0) / (how === "avg" ? list.length : 1);
  }
  function hasAgg(x) { return !!x && typeof x === "object" && (x.k === "fn" && !!AGG[x.f] || x.k !== "sub" && ["a", "b", "c"].some(function (p) { return Array.isArray(x[p]) ? x[p].some(hasAgg) : hasAgg(x[p]); }) || Array.isArray(x.l) && x.l.some(hasAgg)); }

  // c: {db, cols: [{t: table name, f: field}], row: [values], up: the c of the query around it, rows: the rows of a group, look: function (name, table) for other names}
  function find(c, x) {
    var hit = [], i, f;
    for (i = 0; i < c.cols.length; i++) { f = c.cols[i]; if (same(f.f.n, x.n) && (!x.t || same(f.t, x.t))) { hit.push(i); } }
    if (hit.length > 1) { throw err("The specified field '[" + x.n + "]' could refer to more than one table. Write the table first, such as " + c.cols[hit[0]].t + "." + x.n + ".", x.at); }
    return hit.length ? hit[0] : -1;
  }
  function lost(x, c) {
    var t = x.t && c.cols.length && !c.cols.some(function (f) { return same(f.t, x.t); });
    return err(t ? "Access asks: Enter Parameter Value " + x.t + "." + x.n + ". There is no table called " + x.t + " in FROM." : "Access asks: Enter Parameter Value " + (x.t ? x.t + "." : "") + x.n + ". It does not know this name. Check the spelling" + (x.br ? "." : ", or put text in quotation marks."), x.at);
  }
  function val(x, c) {
    var a, b, i, f, k = x.k, r;
    if (k === "v") { return x.v; }
    if (k === "(") { return val(x.a, c); }
    if (k === "f") {
      for (f = c; f; f = f.up) { i = find(f, x); if (i >= 0) { return f.row ? f.row[i] : null; } if (f.look) { a = f.look(x.n, x.t); if (a !== undefined) { return a; } } }
      if (c.db && c.db.par) { a = c.db.par(x.n, x.t); if (a !== undefined) { return a; } }   // a box of an open form, or a parameter of VBA
      throw lost(x, c);
    }
    if (k === "neg") { a = val(x.a, c); return a === null ? null : -num(a, x.at); }
    if (k === "op") {
      a = val(x.a, c); b = val(x.b, c);
      if (x.o === "&") { return a === null && b === null ? null : str(a) + str(b); }
      if (a === null || b === null) { return null; }
      if (x.o === "+" && typeof a === "string" && typeof b === "string") { return a + b; }
      if (a instanceof D !== b instanceof D && (x.o === "+" || x.o === "-")) { return new D(x.o === "+" ? num(a) + num(b) : num(a) - num(b)); }
      a = num(a, x.at); b = num(b, x.at);
      if (/^(\/|\\|mod)$/.test(x.o) && b === 0) { throw err("Division by zero.", x.at); }
      return x.o === "+" ? a + b : x.o === "-" ? a - b : x.o === "*" ? a * b : x.o === "/" ? a / b : x.o === "\\" ? Math.trunc(round(a) / round(b)) : x.o === "mod" ? round(a) % round(b) : Math.pow(a, b);
    }
    if (k === "cmp") { a = val(x.a, c); b = val(x.b, c); if (a === null || b === null) { return null; } i = cmp(a, b, x.at); return x.o === "=" ? i === 0 : x.o === "<>" ? i !== 0 : x.o === "<" ? i < 0 : x.o === ">" ? i > 0 : x.o === "<=" ? i <= 0 : i >= 0; }
    if (k === "and") { a = val(x.a, c); b = val(x.b, c); return a !== null && !num(a) || b !== null && !num(b) ? false : a === null || b === null ? null : true; }
    if (k === "or") { a = val(x.a, c); b = val(x.b, c); return a !== null && !!num(a) || b !== null && !!num(b) ? true : a === null || b === null ? null : false; }
    if (k === "not") { a = val(x.a, c); return a === null ? null : !num(a); }
    if (k === "null") { return (val(x.a, c) === null) !== !!x.n; }
    if (k === "like") { a = val(x.a, c); b = val(x.b, c); return a === null || b === null ? null : like(a, b) !== !!x.n; }
    if (k === "between") { a = val(x.a, c); b = val(x.b, c); r = val(x.c, c); if (a === null || b === null || r === null) { return null; } i = cmp(a, b, x.at) >= 0 && cmp(a, r, x.at) <= 0 || cmp(a, r, x.at) >= 0 && cmp(a, b, x.at) <= 0; return i !== !!x.n; }
    if (k === "in") {
      a = val(x.a, c); b = x.q ? inner(x, c, 1) : x.l.map(function (y) { return val(y, c); });
      if (a === null) { return null; }
      if (b.some(function (v) { return v !== null && cmp(a, v, x.at) === 0; })) { return !x.n; }
      return b.some(function (v) { return v === null; }) ? null : !!x.n;
    }
    if (k === "sub") { b = inner(x, c, 1); if (b.length > 1) { throw err("At most one record can be returned by this subquery. It gives " + b.length + ". Use In, or a total such as Avg or Max.", x.at); } return b.length ? b[0] : null; }
    if (k === "exists") { return (inner(x, c, 0).length > 0) !== !!x.n; }
    if (k === "all") { throw err("The * cannot be here."); }
    if (AGG[x.f]) {
      if (!c.rows) { throw err("Cannot have an aggregate function such as " + x.n + " here. In WHERE, use a field. To choose groups, use HAVING.", x.at); }
      if (x.star) { return c.rows.length; }
      if (x.a.length !== 1) { throw err(x.n + " needs one field between its brackets.", x.at); }
      return total(x.f, c.rows.map(function (w) { return val(x.a[0], { db: c.db, cols: c.cols, row: w, up: c.up, look: c.look }); }));
    }
    f = FN[x.f];
    if (!f) { a = own(c.db, x.f); if (a) { return a(x.a.map(function (y) { return val(y, c); })); } throw err("Undefined function '" + x.n + "' in expression. Access does not know a function with this name.", x.at); }
    if (x.a.length < f[0] || x.a.length > f[1]) { throw err("The function " + x.n + " has the wrong number of parts in its brackets.", x.at); }
    if (x.f === "iif") { a = val(x.a[0], c); return val(x.a[a !== null && num(a) ? 1 : 2], c); }
    a = x.a.map(function (y) { return val(y, c); });
    if (!/^(nz|isnull|format|isdate|isnumeric|cstr|d(lookup|count|sum|max|min|avg))$/.test(x.f) && a.some(function (v) { return v === null; })) { return null; }
    return f[2](a, c);
  }
  function own(db, n) { var k = Object.keys(db.fn || {}).filter(function (y) { return same(y, n); })[0]; return k && db.fn[k]; }
  function inner(x, c, one) { var r = select(x.q, c.db, c); if (one && r.f.length !== 1) { throw err("A query in brackets must give one column here.", x.at); } return r.r.map(function (y) { return y[0]; }); }
  function kind(x, c) {   // the type of an answer
    var a, b, i, f, k = x.k;
    if (k === "f") { for (f = c; f; f = f.up) { i = find(f, x); if (i >= 0) { return f.cols[i].f; } } return { t: "text" }; }
    if (k === "(" || k === "neg") { return kind(x.a, c); }
    if (k === "v") { return { t: x.v === null ? "" : typeof x.v === "string" ? "text" : typeof x.v === "boolean" ? "yesno" : x.v instanceof D ? "date" : "number" }; }
    if (k === "op") { a = kind(x.a, c).t; b = kind(x.b, c).t; return { t: x.o === "&" || a === "text" && b === "text" ? "text" : (a === "date") !== (b === "date") ? "date" : (a === "money" || b === "money") && !(x.o === "/" && a === b) ? "money" : "number" }; }
    if (/^(cmp|and|or|not|null|like|between|in|exists)$/.test(k)) { return { t: "yesno" }; }
    if (k === "sub") { return select(x.q, c.db, c, true).f[0]; }
    if (AGG[x.f]) { return x.f === "count" ? { t: "number" } : { t: kind(x.a[0], c).t.replace("auto", "number") }; }
    f = FN[x.f];
    if (!f) { a = own(c.db, x.f); return { t: a && a.kind || "text" }; }
    if (x.f === "nz" && x.a[1] && kind(x.a[0], c).t === "") { return kind(x.a[1], c); }
    if (f[3] === 0) { return { t: kind(x.a[0], c).t }; }
    if (f[3] === 1) { a = kind(x.a[1], c).t; b = kind(x.a[2], c).t; return { t: !a ? b : !b || a === b ? a : /money/.test(a + b) && !/text|date/.test(a + b) ? "money" : /text|long/.test(a + b) ? "text" : "number" }; }
    if (f[3] === 2) { try { a = run("SELECT " + x.a[0].v + " FROM [" + String(x.a[1].v).replace(/[\[\]]/g, "") + "]", c.db); return { t: a.bad ? "text" : a.f[0].t }; } catch (e) { return { t: "text" }; } }
    return { t: f[3] };
  }

  var deep = 0;
  function tableOf(db, n) { return db.T.filter(function (t) { return same(t.n, n); })[0]; }
  function source(s, db, up) {   // -> {cols, rows}
    var t, q, r, a, b, rows, c, cols;
    if (s.k === "join") {
      a = source(s.a, db, up); b = source(s.b, db, up); cols = a.cols.concat(b.cols); rows = [];
      a.cols.forEach(function (x) { if (b.cols.some(function (y) { return same(x.t, y.t); })) { throw err("The table " + x.t + " is there twice. Give it a second name with AS.", s.at); } });
      var got = {}, gone = b.rows.map(function () { return true; }), no = function (n) { return n.map(function () { return null; }); };
      c = { db: db, cols: cols, up: up, row: null };
      a.rows.forEach(function (x, i) { b.rows.forEach(function (y, j) { c.row = x.concat(y); if (val(s.on, c)) { rows.push(c.row); got[i] = 1; gone[j] = false; } }); if (s.how === "left" && !got[i]) { rows.push(x.concat(no(b.cols))); } });
      if (!a.rows.length || !b.rows.length) { c.row = no(cols); val(s.on, c); }
      if (s.how === "right") { b.rows.forEach(function (y, j) { if (gone[j]) { rows.push(no(a.cols).concat(y)); } }); }
      return { cols: cols, rows: rows };
    }
    if (s.k === "sub") { r = select(s.q, db, up); return { cols: r.f.map(function (f) { return { t: s.as, f: f }; }), rows: r.r }; }
    t = tableOf(db, s.n);
    if (t) { if (t.gone) { throw err("'" + t.gone + "' is not a valid path. Access cannot find the file of the linked table " + t.n + "."); } return { cols: t.f.map(function (f) { return { t: s.as || t.n, f: f }; }), rows: t.r.map(function (r, i) { var y = r.map(function (v, k) { return inn(t.f[k].t, v); }); y.src = i; return y; }), t: t }; }
    q = (db.Q || []).filter(function (x) { return same(x.n, s.n); })[0];
    if (!q) { throw err("The Access database engine cannot find the input table or query '" + s.n + "'. Make sure it exists and that its name is spelled correctly.", s.at); }
    if (++deep > 8) { deep = 0; throw err("Circular reference caused by '" + q.n + "'. A query cannot use itself."); }
    try { a = parser(q.sql).statement(); if (!/^(select|union)$/.test(a.k)) { throw err("The query " + q.n + " changes data, so another query cannot use its result.", s.at); } r = select(a, db, null); } finally { deep = Math.max(0, deep - 1); }
    return { cols: r.f.map(function (f) { return { t: s.as || q.n, f: f }; }), rows: r.r };
  }
  function from(list, db, up) {
    return list.map(function (s) { return source(s, db, up); }).reduce(function (a, b) { var rows = []; a.rows.forEach(function (x) { b.rows.forEach(function (y) { rows.push(x.concat(y)); }); }); return { cols: a.cols.concat(b.cols), rows: rows }; });
  }
  function key(v) { return v === null || v === undefined ? "\u0000" : typeof v === "string" ? "s" + v.toLowerCase() : "n" + num(v); }
  function text(x) {   // an expression as text, to compare it with another one
    if (Array.isArray(x)) { return x.map(text).join(","); }
    if (!x || typeof x !== "object") { return low(String(x)); }
    return x.k === "(" ? text(x.a) : x.k === "f" ? "[" + low(x.n) + "]" : x.k === "v" ? key(x.v) : x.k + (x.o || x.f || "") + (x.n === true ? "!" : "") + "(" + ["a", "b", "c", "l"].map(function (p) { return x[p] ? text(x[p]) : ""; }).join(";") + ")";
  }
  function plain(x, group, c, inAgg) {   // in a query with totals, every field outside Sum and so on must be in GROUP BY
    if (!x || typeof x !== "object" || inAgg) { return; }
    if (group.some(function (g) { return text(g) === text(x); })) { return; }
    if (x.k === "f") { if (find(c, x) < 0) { val(x, c); return; } throw err("Your query does not include the specified expression '" + x.n + "' as part of an aggregate function. Add " + x.n + " to GROUP BY, or put it in a function such as Max.", x.at); }
    if (x.k === "fn" && AGG[x.f] || x.k === "sub") { return; }
    ["a", "b", "c", "l"].forEach(function (p) { [].concat(x[p] || []).forEach(function (y) { plain(y, group, c); }); });
  }
  function select(q, db, up, dry) {   // -> {f: fields, r: rows with values of expressions}
    var a, b, s, c, cols, fields, rows, groups, keys, list, out, seen, n;
    if (q.k === "union") {
      a = select(q.a, db, up); b = select(q.b, db, up);
      if (a.f.length !== b.f.length) { throw err("The number of columns in the two selected tables or queries of a union query do not match. The first part has " + a.f.length + " and the next part has " + b.f.length + "."); }
      out = { f: a.f, r: a.r.concat(b.r) };
      if (!q.all) { out.r = once(out.r).sort(function (x, y) { for (var i = 0, z; i < x.length; i++) { z = order(x[i], y[i]); if (z) { return z; } } return 0; }); }
      if (q.order) { c = { db: db, cols: out.f.map(function (f) { return { t: "", f: f }; }) }; keys = q.order.map(function (o) { return { x: o.x, d: o.desc, i: o.x.k === "v" && typeof o.x.v === "number" ? o.x.v - 1 : -1 }; }); out.r = sorted(out.r, keys, function (r, k) { return k.i >= 0 ? r[k.i] : val(k.x, { db: db, cols: c.cols, row: r }); }); }
      return out;
    }
    if (!q.from.length) { s = { cols: [], rows: [[]] }; } else { s = from(q.from, db, up); }
    c = { db: db, cols: s.cols, up: up, row: null };
    n = 0;
    cols = [];
    q.cols.forEach(function (x) {
      if (x.x.k === "all") { var hit = s.cols.filter(function (f) { return !x.x.t || same(f.t, x.x.t); }); if (!hit.length) { throw err(q.from.length ? "There is no table called " + x.x.t + " in FROM." : "SELECT * needs FROM and the name of a table."); } hit.forEach(function (f) { cols.push({ x: { k: "f", t: f.t, n: f.f.n }, n: f.f.n, t: f.t }); }); return; }
      cols.push({ x: x.x, n: x.as || (x.x.k === "f" ? x.x.n : "Expr" + (1000 + n++)), t: x.x.k === "f" ? x.x.t || (find(c, x.x) >= 0 ? s.cols[find(c, x.x)].t : "") : "", as: !!x.as });
      if (x.as && x.x.k !== "f" && refers(x.x, x.as) && find(c, { n: x.as, t: "" }) >= 0) { throw err("Circular reference caused by alias '" + x.as + "' in query definition's SELECT list. Give the new field another name.", x.at); }
    });
    fields = cols.map(function (x) { var k = kind(x.x, c); return { n: x.n, t: k.t || "text", fm: k.fm, src: x.x.k === "f" ? { t: x.t, n: x.x.n } : null }; });
    fields.forEach(function (f, i) { if (fields.some(function (g, j) { return j !== i && same(g.n, f.n); }) && cols[i].t && !cols[i].as) { f.long = cols[i].t + "." + f.n; } });
    fields.forEach(function (f) { if (f.long) { f.n = f.long; delete f.long; } });
    if (dry) { return { f: fields, r: [] }; }
    rows = s.rows;
    function each(x, r) { c.row = r; c.rows = null; return val(x, c); }
    if (!rows.length) { cols.concat(q.where ? [{ x: q.where }] : []).forEach(function (x) { if (!hasAgg(x.x)) { each(x.x, s.cols.map(function () { return null; })); } }); }
    if (q.where) { if (hasAgg(q.where)) { val(q.where, c); throw err("Cannot have an aggregate function in WHERE clause. To choose groups, use HAVING.", q.where.at); } rows = rows.filter(function (r) { var v = each(q.where, r); return v !== null && !!num(v); }); }
    list = (q.order || []).map(function (o) {
      if (o.x.k === "v" && typeof o.x.v === "number") { if (!cols[o.x.v - 1]) { throw err("ORDER BY " + o.x.v + ": there is no column with this number.", o.at); } return { x: cols[o.x.v - 1].x, d: o.desc }; }
      if (o.x.k === "f" && !o.x.t && find(c, o.x) < 0 && cols.some(function (y) { return y.as && same(y.n, o.x.n); })) { throw err("Access asks: Enter Parameter Value " + o.x.n + ". ORDER BY cannot use a new name from AS. Write the calculation again, or the number of the column.", o.at); }
      return { x: o.x, d: o.desc };
    });
    if (q.group || q.having || cols.some(function (x) { return hasAgg(x.x); }) || list.some(function (x) { return hasAgg(x.x); })) {
      (q.group || []).forEach(function (g) { if (g.k === "f" && find(c, g) < 0 && cols.some(function (y) { return y.as && same(y.n, g.n); })) { throw err("Access asks: Enter Parameter Value " + g.n + ". GROUP BY cannot use a new name from AS. Write the calculation again.", g.at); } if (hasAgg(g)) { throw err("GROUP BY cannot have a total such as Sum. Put only the group fields there.", g.at); } });
      cols.concat(list).forEach(function (x) { plain(x.x, q.group || [], c); });
      if (q.having) { plain(q.having, q.group || [], c); }
      groups = {}; keys = [];
      rows.forEach(function (r) { var k = (q.group || []).map(function (g) { return key(each(g, r)); }).join("\u0001"); if (!groups[k]) { groups[k] = []; keys.push(k); } groups[k].push(r); });
      if (!keys.length && !q.group) { groups[""] = []; keys = [""]; }
      rows = keys.map(function (k) { return { row: groups[k][0] || s.cols.map(function () { return null; }), rows: groups[k] }; });
      each = function (x, r) { c.row = r.row; c.rows = r.rows; return val(x, c); };
      if (q.having) { rows = rows.filter(function (r) { var v = each(q.having, r); return v !== null && !!num(v); }); }
      if (!list.length && q.group) { rows = sorted(rows, q.group.map(function (g) { return { x: g }; }), function (r, k) { return each(k.x, r); }); }
    } else { list.forEach(function (x) { if (x.x.k === "f") { each(x.x, s.cols.map(function () { return null; })); } }); }
    if (list.length) { rows = sorted(rows, list, function (r, k) { return each(k.x, r); }); }
    if (q.top !== undefined && !q.distinct) {
      n = q.percent ? Math.ceil(rows.length * q.top / 100) : q.top;
      if (list.length && n && rows.length > n) { a = list.map(function (k) { return each(k.x, rows[n - 1]); }); while (rows.length > n && list.every(function (k, i) { return order(each(k.x, rows[n]), a[i]) === 0; })) { n++; } }   // Access keeps records that are equal to the last one
      rows = rows.slice(0, n);
    }
    out = rows.map(function (r) { var y = cols.map(function (x) { return each(x.x, r); }); y.src = r.src; return y; });
    if (q.distinct) { out = once(out); if (!list.length) { out.sort(function (x, y) { for (var i = 0, z; i < x.length; i++) { z = order(x[i], y[i]); if (z) { return z; } } return 0; }); } if (q.top !== undefined) { out = out.slice(0, q.top); } }
    seen = null;
    return { f: fields, r: out };
  }
  function refers(x, n) { return !!x && typeof x === "object" && (x.k === "f" && same(x.n, n) || ["a", "b", "c", "l"].some(function (p) { return [].concat(x[p] || []).some(function (y) { return refers(y, n); }); })); }
  function once(rows) { var seen = {}; return rows.filter(function (r) { var k = r.map(key).join("\u0001"); if (seen[k]) { return false; } seen[k] = 1; return true; }); }
  function sorted(rows, keys, get) {
    return rows.map(function (r, i) { return { r: r, i: i, k: keys.map(function (k) { return get(r, k); }) }; }).sort(function (a, b) { for (var i = 0, z; i < keys.length; i++) { z = order(a.k[i], b.k[i]); if (z) { return keys[i].d ? -z : z; } } return a.i - b.i; }).map(function (x) { return x.r; });
  }
  function fit(t, f, v, at) {   // a value for a field of a table, as it is stored. The same rules as Access, in short
    if (v === null || v === "") { return f.t === "yesno" ? false : null; }
    if (f.t === "yesno") { return typeof v === "string" ? /^(yes|true|-1)$/i.test(v) : !!num(v); }
    if (f.t === "date") { v = v instanceof D ? v : typeof v === "number" ? new D(v) : toDate(v); if (!v) { throw err("Type conversion failure: " + f.n + " needs a date.", at); } return fromD(v); }
    if (/^(number|money|auto)$/.test(f.t)) { if (typeof v === "string" && !/^\s*-?[\d.]+\s*$/.test(v)) { throw err("Type conversion failure: " + f.n + " needs a number, and \u201c" + v + "\u201d is text.", at); } return Number(num(v).toFixed(6)); }
    return str(v);
  }
  function change(q, db) {
    var t, s, c, hit = [], rows, x, cols, bad;
    if (q.k === "insert") {
      t = tableOf(db, q.into);
      if (!t) { throw err("Could not find output table '" + q.into + "'."); }
      if (t.lock) { throw err("You cannot change the data of " + t.n + ": this linked table is read-only."); }
      cols = (q.cols.length ? q.cols : t.f.map(function (f) { return f.n; })).map(function (n) { var i = t.f.map(function (f) { return low(f.n); }).indexOf(low(n)); if (i < 0) { throw err("The INSERT INTO statement contains the following unknown field name: '" + n + "'."); } return i; });
      rows = q.vals ? [q.vals.map(function (v) { return val(v, { db: db, cols: [] }); })] : select(q.q, db, null).r;
      if (rows[0] && rows[0].length !== cols.length) { throw err("Number of query values and destination fields are not the same. There are " + cols.length + " fields and " + rows[0].length + " values."); }
      rows = rows.map(function (r) { var y = t.f.map(function (f) { return f.t === "yesno" ? false : f.dv !== undefined && f.dv !== "" ? fit(t, f, f.dv === "Date()" ? val({ k: "fn", f: "date", a: [] }, { db: db, cols: [] }) : f.dv) : null; }); cols.forEach(function (i, k) { y[i] = fit(t, t.f[i], r[k]); }); t.f.forEach(function (f, i) { if (f.t === "auto" && y[i] === null) { y[i] = "auto"; } }); return y; });
      return { act: "insert", n: rows.length, t: t.n, go: function () { rows.forEach(function (r) { t.f.forEach(function (f, i) { if (r[i] === "auto") { r[i] = t.r.reduce(function (m, z) { return Math.max(m, z[i] || 0); }, 0) + 1; } }); }); bad = db.guard && db.guard("insert", t, rows); if (bad) { return bad; } rows.forEach(function (r) { t.r.push(r); if (db.after) { db.after("insert", t, r, null); } }); } };
    }
    s = q.from[0]; if (s.k !== "tab") { throw err("On this page, UPDATE and DELETE work with one table. Use a query in WHERE for a second one."); }
    t = tableOf(db, s.n);
    if (!t) { throw err("The Access database engine cannot find the input table or query '" + s.n + "'.", s.at); }
    if (t.lock) { throw err("You cannot change the data of " + t.n + ": this linked table is read-only."); }
    c = { db: db, cols: t.f.map(function (f) { return { t: s.as || t.n, f: f }; }) };
    c.row = t.f.map(function () { return null; }); if (q.where) { val(q.where, c); }
    rows = source({ k: "tab", n: t.n }, db, null).rows;
    rows.forEach(function (r, i) { c.row = r; var v = q.where ? val(q.where, c) : true; if (v !== null && num(v)) { hit.push(i); } });
    if (q.k === "delete") { return { act: "delete", n: hit.length, t: t.n, go: function () { bad = db.guard && db.guard("delete", t, hit.map(function (i) { return t.r[i]; })); if (bad) { return bad; } s = hit.map(function (i) { return t.r[i]; }); t.r = t.r.filter(function (_, i) { return hit.indexOf(i) < 0; }); if (db.after) { s.forEach(function (y) { db.after("delete", t, y, y); }); } } }; }
    cols = q.set.map(function (y) { x = find(c, y[0]); if (x < 0) { throw lost(y[0], c); } if (t.f[x].t === "auto") { throw err("You cannot change " + t.f[x].n + ". It is an AutoNumber."); } return x; });
    x = hit.map(function (i) { c.row = rows[i]; var y = t.r[i].slice(); q.set.forEach(function (z, k) { y[cols[k]] = fit(t, t.f[cols[k]], val(z[1], c), z[0].at); }); return y; });
    return { act: "update", n: hit.length, t: t.n, go: function () { bad = db.guard && db.guard("update", t, x, hit); if (bad) { return bad; } hit.forEach(function (i, k) { var old = t.r[i]; t.r[i] = x[k]; if (db.after) { db.after("update", t, x[k], old); } }); } };
  }
  function run(sql, db) {
    try {
      var q = parser(String(sql).replace(/^\s*parameters\b[^;]*;/i, function (x) { return x.replace(/[^\n]/g, " "); })).statement(), r;
      deep = 0;
      if (q.k !== "select" && q.k !== "union") { return change(q, db); }
      r = select(q, db, null);
      return { f: r.f, r: r.r.map(function (x) { var y = x.map(out); y.src = x.src; return y; }), q: q };
    } catch (e) { if (!e.sql) { throw e; } return { bad: e.message, at: e.at }; }
  }
  function expr(s, look, db) {
    try { var v = val(typeof s === "string" ? parser(s).expression() : s, { db: db || { T: [] }, cols: [], look: typeof look === "function" ? look : function (n) { var k = Object.keys(look || {}).filter(function (x) { return same(x, n); })[0]; return k === undefined ? undefined : look[k]; } }); return { v: v }; }
    catch (e) { if (!e.sql) { throw e; } return { bad: e.message, at: e.at }; }
  }
  function rowTest(where, t, db, look) {   // a condition such as [Town]="Fenwick" as a test for the rows of a table or result t
    var x, c;
    try { x = parser(where).expression(); c = { db: db, cols: t.f.map(function (f) { return { t: t.n || "", f: f }; }), look: look }; c.row = t.f.map(function () { return null; }); val(x, c); } catch (e) { if (!e.sql) { throw e; } return { bad: e.message }; }
    return { test: function (r) { c.row = r.map(function (v, i) { return inn(t.f[i].t, v); }); var v = val(x, c); return v !== null && !!num(v); } };
  }

  /* ---------- A design as SQL, and SQL as a design ---------- */
  function q1(n) { return /^[A-Za-z_]\w*$/.test(n) && !KEY.test(n) ? n : "[" + n + "]"; }
  function lit(v, t) { return v; }
  function toSql(d) {   // d: {tables: [names], joins: [{a, af, b, bf, how}], cols: [{f, t, x: calculation, as, total, sort, show, c: [criteria, or]}], totals} -> SQL as Access writes it
    var named = function (c) { return c.x ? c.x : q1(c.t) + "." + q1(c.f); }, tot = function (c) { return d.totals && c.total && !/^(Group By|Where)$/.test(c.total) ? c.total + "(" + named(c) + ")" : named(c); };
    var cols = d.cols.filter(function (c) { return c.show !== false && c.total !== "Where"; }).map(function (c) { return tot(c) + (c.as || c.x || tot(c) !== named(c) ? " AS " + q1(c.as || (c.x ? "Expr1" : c.total + "Of" + c.f)) : ""); });
    var used = [], src = "", crit = function (k, having) { var l = d.cols.filter(function (c) { return c.c && c.c[k] && (!d.totals || (c.total === "Where") !== having); }).map(function (c) { return "((" + tot(c) + ")" + test(c.c[k]) + ")"; }); return l.length ? l.join(" AND ") : ""; };
    function test(s) { s = String(s).trim(); return /^(<|>|=)/.test(s) ? s : /^(like|between|in|is|not)\b/i.test(s) ? " " + s.replace(/^\w+/, function (w) { return w.charAt(0).toUpperCase() + w.slice(1).toLowerCase(); }) : "=" + s; }
    (d.joins || []).forEach(function (j) {
      var how = { left: "LEFT", right: "RIGHT" }[j.how] || "INNER", on = " ON " + q1(j.a) + "." + q1(j.af) + " = " + q1(j.b) + "." + q1(j.bf);
      if (!src) { src = q1(j.a) + " " + how + " JOIN " + q1(j.b) + on; used = [j.a, j.b]; return; }
      var next = used.indexOf(j.a) >= 0 ? j.b : j.a;
      if (next === j.a) { how = { LEFT: "RIGHT", RIGHT: "LEFT" }[how] || how; }
      src = "(" + src + ") " + how + " JOIN " + q1(next) + on; used.push(next);
    });
    d.tables.forEach(function (t) { if (used.indexOf(t) < 0) { src += (src ? ", " : "") + q1(t); } });
    var w = [crit(0, false), crit(1, false)].filter(Boolean), h = d.totals ? [crit(0, true), crit(1, true)].filter(Boolean) : [], g = d.totals ? d.cols.filter(function (c) { return (c.total || "Group By") === "Group By"; }).map(named) : [], o = d.cols.filter(function (c) { return c.sort; }).map(function (c) { return tot(c) + (/^desc/i.test(c.sort) ? " DESC" : ""); });
    if (!d.totals) { w = [crit2(0), crit2(1)].filter(Boolean); }
    function crit2(k) { var l = d.cols.filter(function (c) { return c.c && c.c[k]; }).map(function (c) { return "((" + named(c) + ")" + test(c.c[k]) + ")"; }); return l.join(" AND "); }
    return "SELECT " + cols.join(", ") + "\nFROM " + src + (w.length ? "\nWHERE (" + w.map(function (x) { return w.length > 1 ? "(" + x + ")" : x; }).join(" OR ") + ")" : "") + (g.length ? "\nGROUP BY " + g.join(", ") : "") + (h.length ? "\nHAVING (" + h.map(function (x) { return h.length > 1 ? "(" + x + ")" : x; }).join(" OR ") + ")" : "") + (o.length ? "\nORDER BY " + o.join(", ") : "") + ";";
  }
  function words(x) {   // an expression as SQL text
    var k = x.k;
    return k === "v" ? (x.v === null ? "Null" : typeof x.v === "string" ? '"' + x.v.replace(/"/g, '""') + '"' : x.v instanceof D ? "#" + (x.d || showDate(x.v)) + "#" : x.v === true ? "True" : x.v === false ? "False" : String(x.v)) : k === "(" ? "(" + words(x.a) + ")" : k === "f" ? (x.t ? "[" + x.t + "].[" : "[") + x.n + "]" : k === "neg" ? "-" + words(x.a) : k === "op" ? words(x.a) + (x.o === "&" || x.o === "mod" ? " " + x.o + " " : x.o) + words(x.b)
      : k === "fn" ? x.n + "(" + (x.star ? "*" : x.a.map(words).join(",")) + ")" : k === "cmp" ? words(x.a) + x.o + words(x.b) : k === "and" || k === "or" ? words(x.a) + (k === "and" ? " And " : " Or ") + words(x.b) : k === "not" ? "Not " + words(x.a) : k === "null" ? words(x.a) + " Is " + (x.n ? "Not " : "") + "Null" : k === "like" ? words(x.a) + (x.n ? " Not" : "") + " Like " + words(x.b)
      : k === "between" ? words(x.a) + (x.n ? " Not" : "") + " Between " + words(x.b) + " And " + words(x.c) : k === "in" && x.l ? words(x.a) + (x.n ? " Not" : "") + " In (" + x.l.map(words).join(",") + ")" : "(...)";
  }
  function toDesign(sql, db) {   // SQL -> the design, or {bad: why Design View cannot show it}
    var q, d = { tables: [], joins: [], cols: [], totals: false }, no = "Design View cannot show this query. Access opens it in SQL View.", c;
    try { q = parser(sql).statement(); if (q.k !== "select") { return { bad: q.k === "union" ? "A UNION query has no Design View. Access opens it in SQL View." : no }; } c = from(q.from, db, null); } catch (e) { if (!e.sql) { throw e; } return { bad: e.message, at: e.at }; }
    function src(s) { if (s.k === "sub") { throw 0; } if (s.k === "tab") { if (s.as) { throw 0; } d.tables.push((tableOf(db, s.n) || { n: s.n }).n); return; } src(s.a); src(s.b); var o = s.on; while (o.k === "(") { o = o.a; } if (o.k !== "cmp" || o.o !== "=" || o.a.k !== "f" || o.b.k !== "f") { throw 0; } var a = where(o.a), b = where(o.b), flip = d.tables.indexOf(a.t) > d.tables.indexOf(b.t); if (flip) { var z = a; a = b; b = z; } d.joins.push({ a: a.t, af: a.n, b: b.t, bf: b.n, how: s.how === "inner" ? "" : s.how }); }
    function where(x) { var i = find({ cols: c.cols }, x); if (i < 0) { throw lost(x, { cols: c.cols }); } return { t: c.cols[i].t, n: c.cols[i].f.n }; }
    function col(x) { var o; if (x.k === "(") { return col(x.a); } if (x.k === "fn" && AGG[x.f] && x.a.length === 1) { o = col(x.a[0]); o.total = x.f.charAt(0).toUpperCase() + x.f.slice(1); return o; } if (x.k === "f") { o = where(x); return { f: o.n, t: o.t, c: ["", ""] }; } return { x: words(x), f: "", t: "", c: ["", ""] }; }
    function get(x) { var n = col(x), k = d.cols.filter(function (y) { return y.f === n.f && y.t === n.t && (y.x || "") === (n.x || "") && (y.total || "Group By") === (n.total || "Group By"); })[0]; if (!k) { k = n; k.show = false; if (d.totals && !k.total) { k.total = "Group By"; } d.cols.push(k); } return k; }
    function put(x, row, tot) {
      if (x.k === "(") { put(x.a, row, tot); return; }
      if (x.k === "and") { put(x.a, row, tot); put(x.b, row, tot); return; }
      var k = get(x.a && x.k !== "not" ? x.a : (function () { throw 0; }())), s = words(x).slice(words(x.a).length).trim().replace(/^=/, "");
      if (tot) { k = k.total === "Group By" && !k.show ? k : (k = { f: k.f, t: k.t, x: k.x, c: ["", ""], show: false }, d.cols.push(k), k); k.total = "Where"; }
      if (k.c[row]) { throw 0; }
      k.c[row] = s;
    }
    function crit(x, tot) { while (x.k === "(") { x = x.a; } if (x.k === "or") { put(x.a, 0, tot); put(x.b, 1, tot); } else { put(x, 0, tot); } }
    try {
      if (q.distinct || q.top !== undefined) { d.note = (q.distinct ? "Unique Values: Yes" : "") + (q.top !== undefined ? (q.distinct ? ". " : "") + "Top Values: " + q.top : ""); d.keep = { distinct: q.distinct, top: q.top, percent: q.percent }; }
      q.from.forEach(src);
      d.totals = !!q.group || q.cols.some(function (x) { return hasAgg(x.x); });
      q.cols.forEach(function (x) { if (x.x.k === "all") { d.cols.push({ f: "*", t: x.x.t || d.tables[0], c: ["", ""], show: true }); return; } var k = col(x.x); k.show = true; if (x.as) { k.as = x.as; } if (d.totals && !k.total) { k.total = hasAgg(x.x) ? "Expression" : "Group By"; } d.cols.push(k); });
      (q.group || []).forEach(function (g) { get(g).total = "Group By"; });
      if (q.where) { crit(q.where, d.totals); }
      if (q.having) { crit(q.having, false); }
      (q.order || []).forEach(function (o) { get(o.x).sort = o.desc ? "Descending" : "Ascending"; });
    } catch (e) { return { bad: e && e.sql ? e.message : no }; }
    return d;
  }

  var api = { run: run, expr: expr, rowTest: rowTest, parse: function (s) { try { return parser(s).statement(); } catch (e) { if (!e.sql) { throw e; } return { bad: e.message, at: e.at }; } }, parseExpr: function (s) { try { return parser(s).expression(); } catch (e) { if (!e.sql) { throw e; } return { bad: e.message, at: e.at }; } }, words: words, toSql: toSql, toDesign: toDesign, show: show, str: str, toDate: toDate, fromD: fromD, D: D, inn: inn, out: out, fit: function (f, v) { try { return { v: fit(null, f, v) }; } catch (e) { if (!e.sql) { throw e; } return { bad: e.message }; } }, format: format, same: same, cmp: cmp, order: order, FN: FN, val: val, err: err, like: like };
  if (typeof window !== "undefined") { window.AccessSQL = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
