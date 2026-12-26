/* Word Advanced (word-advanced/ pages, built by generate.py from content/word-advanced).
   Mail merge and fields for the Word-style page of js/word-course.js. It loads after js/word-igcse.js and before js/word-course.js. No other course loads this file.

   Parts of this file:
   1. Field codes as data: how a code is read, and what it gives
   2. Lists of data: recipients, sort, filter
   3. The merge: one letter for each recipient, a directory, or sheets of labels
   4. How a field looks on the page
   5. The Mailings buttons and boxes, the preview and the merged document
   6. Checks for Submit
   7. Labels, and objects from Excel
   8. Long documents: numbered headings, cross-references, notes, contents lists, headers for the first and for even pages, page numbers in parts
   9. Work together: comments, Track Changes, the four views, Accept and Reject, Lock Tracking
  10. Templates (.dotx), form controls, and Restrict Editing

   A field is one character of its paragraph, like a picture, and its look has the code: "p:fd;2;0.1;line;0,0,0,0;MERGEFIELD%20Town". So Undo, copy and saved work need nothing new.
   The codes are those of Word: MERGEFIELD, IF, SKIPIF, NEXT, NEXTIF, FILLIN, ASK, REF, DATE, DOCPROPERTY, ADDRESSBLOCK, GREETINGLINE, MERGEREC and = (formula), with the switches \@ and \#.

   Content format (content/word-advanced/section-N.json), more than in js/word-igcse.js:
     "lists": {"members.xlsx": {"f": [field names], "r": [[values]]}}   the files of Select Recipients. A date is "2027-03-05", a number is a number
     "jobs": {"src": "members.xlsx"}   the letter is linked to this list from the start
     "tools": "mail" (Select Recipients, Insert Merge Field, Preview Results, Finish & Merge), "recip" (Edit Recipient List), "sortfilter", "editlist" (change the list itself), "blocks" (Address Block and
              Greeting Line), "rules" (or "rules:if,skip,fillin,ask,next,nextif,rec"), "codes" (Field codes and Edit Field), "newlist", "props" (document properties and today's date)
     jobs (what the learner did, kept with the page): {src, list, rec: {off, sort, filter}, kind, merged: {sign, answers, from, to, saved}} */
(function () {
  "use strict";
  var G = typeof window !== "undefined" ? window : globalThis, MORE = G.WordMore, W = null, K = null, first = MORE.init;
  if (!MORE) { return; }
  function el(tag, cls, text) { return K.elx(tag, cls, text); }
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function squash(t) { return String(t).replace(/\s+/g, " ").trim(); }
  MORE.init = function (api) { W = api; K = api.k; W.PICS.fd = ["Field", 2, 0.5]; W.STYLES.h3 = { name: "Heading 3", l: "s:14 c:teal", f: "sb:8 sa:4" }; W.STYLES.toc3 = { name: "TOC 3", l: "", f: "sa:6 in:2" }; first(api); };

  /* ---------- 1. Field codes ---------- */

  /* A code -> a list of parts: {w: word}, {q: [text or {n: code parts}]} for "text" and {n: parts} for a field inside. Gives {bad: "..."} if it cannot be read */
  function read(code) {
    var i = 0, s = String(code).replace(/[\u201c\u201d]/g, '"').replace(/[\u00a0\n]/g, " "), bad = "";
    function parts(inside) {
      var out = [], w = "";
      function put() { if (w) { out.push({ w: w }); w = ""; } }
      while (i < s.length && !bad) {
        var c = s.charAt(i);
        if (c === "}") { if (!inside) { bad = "There is a } too many."; break; } put(); i++; return out; }
        if (c === "{") { put(); i++; out.push({ n: parts(true) }); continue; }
        if (c === '"') { put(); i++; out.push({ q: text() }); continue; }
        if (/\s/.test(c)) { put(); i++; continue; }
        if (/[<>=]/.test(c) && !/\\/.test(w) && out.length) { put(); w = c; i++; while (/[<>=]/.test(s.charAt(i))) { w += s.charAt(i++); } put(); continue; }
        w += c; i++;
      }
      put();
      if (inside && !bad) { bad = "A } is missing."; }
      return out;
    }
    function text() {   // up to the next ", with fields inside
      var out = [], t = "";
      while (i < s.length && !bad) {
        var c = s.charAt(i);
        if (c === '"') { i++; if (t || !out.length) { out.push(t); } return out; }
        if (c === "{") { if (t) { out.push(t); t = ""; } i++; out.push({ n: parts(true) }); continue; }
        t += c; i++;
      }
      bad = bad || 'A " is missing.';
      return out;
    }
    var p = parts(false);
    return bad ? { bad: bad } : { p: p };
  }
  function kindOf(code) { var m = /^\s*(=|[A-Za-z]+)/.exec(code); return m ? m[1].toUpperCase() : ""; }
  var KINDS = { MERGEFIELD: 1, IF: 1, SKIPIF: 1, NEXT: 1, NEXTIF: 1, FILLIN: 1, ASK: 1, REF: 1, DATE: 1, DOCPROPERTY: 1, LINK: 1, EMBED: 1, ADDRESSBLOCK: 1, GREETINGLINE: 1, MERGEREC: 1, "=": 1 };
  function badCode(code) {   // what is wrong with a code, or ""
    var r = read(code), k = kindOf(code);
    if (!squash(code)) { return "Type the code first."; }
    if (r.bad) { return r.bad; }
    if (!KINDS[k] && !(MORE.fieldKinds || {})[k]) { return "The first word must be the name of a field, such as MERGEFIELD or IF."; }
    if (k === "IF" || k === "SKIPIF" || k === "NEXTIF") {
      var a = r.p.slice(1);
      if (!a[1] || !/^(=|<>|<|>|<=|>=)$/.test(a[1].w || "")) { return "After " + k + " you need a field, a sign such as = or >, and a value."; }
      if (a.length < 3) { return "The value to compare with is missing."; }
      if (k === "IF" && a.length < 4) { return "The text for IF is missing. Put it between two \" signs."; }
      if (k === "IF" && a.length > 5) { return "There is something after the second text. Look at the \" signs."; }
    }
    return r.p.reduce(function deep(m, x) {   // the fields inside
      if (m) { return m; }
      if (x.n) { var w = x.n[0] && x.n[0].w; return !w ? "There is an empty { }." : !KINDS[w.charAt(0) === "=" ? "=" : w.toUpperCase()] ? "\u201c" + w + "\u201d is not the name of a field." : x.n.reduce(deep, ""); }
      return x.q ? x.q.filter(function (y) { return y.n; }).reduce(deep, "") : "";
    }, "");
  }

  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  function isDate(v) { return typeof v === "string" && /^\d{4}-\d\d-\d\d$/.test(v); }
  function dateOf(v) {   // a date of a list, or one that is typed as day/month/year -> a Date, or null
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(v), n = /^(\d{1,2})[\/.](\d{1,2})[\/.](\d{4})$/.exec(String(v).trim());
    return m ? new Date(+m[1], m[2] - 1, +m[3]) : n ? new Date(+n[3], n[2] - 1, +n[1]) : null;
  }
  function two(n) { return (n < 10 ? "0" : "") + n; }
  function dateText(d, pic) {   // \@ "d MMMM yyyy"
    return pic.replace(/'([^']*)'|d{1,4}|D{1,4}|M{1,4}|y{2,4}|Y{2,4}|h{1,2}|H{1,2}|m{1,2}/g, function (w, q) {
      if (q !== undefined) { return q; }
      switch (w) {
        case "d": case "D": return d.getDate();
        case "dd": case "DD": return two(d.getDate());
        case "ddd": case "DDD": return DAYS[d.getDay()].slice(0, 3);
        case "dddd": case "DDDD": return DAYS[d.getDay()];
        case "M": return d.getMonth() + 1;
        case "MM": return two(d.getMonth() + 1);
        case "MMM": return MONTHS[d.getMonth()].slice(0, 3);
        case "MMMM": return MONTHS[d.getMonth()];
        case "yy": case "YY": return String(d.getFullYear()).slice(2);
        case "m": return d.getMinutes();
        case "mm": return two(d.getMinutes());
      }
      return /^y/i.test(w) ? d.getFullYear() : w === "HH" ? two(d.getHours()) : w === "H" ? d.getHours() : d.getHours() % 12 || 12;
    });
  }
  function numText(v, pic) {   // \# "£#,##0.00"
    var m = /[#0,.]*[#0][#0,.]*/.exec(pic), n = Number(v), neg = n < 0;
    if (!m || isNaN(n)) { return String(v); }
    var p = m[0].split("."), dec = (p[1] || "").replace(/[^#0]/g, "").length, least = p[0].replace(/[^0]/g, "").length, t = Math.abs(n).toFixed(dec).split(".");
    while (t[0].length < least) { t[0] = "0" + t[0]; }
    if (!least && t[0] === "0") { t[0] = ""; }
    if (p[0].indexOf(",") >= 0) { t[0] = t[0].replace(/\B(?=(\d{3})+$)/g, ","); }
    return (neg ? "-" : "") + pic.slice(0, m.index) + t[0] + (dec ? "." + t[1] : "") + pic.slice(m.index + m[0].length);
  }
  function plainValue(v) { if (v === null || v === undefined) { return ""; } if (isDate(v)) { var d = dateOf(v); return d.getMonth() + 1 + "/" + d.getDate() + "/" + d.getFullYear(); } return String(v); }   // without a switch, Word shows a date with the month first
  function numberOf(v) { var t = String(v).trim().replace(/^[\u00a3$\u20ac]/, "").replace(/,(?=\d{3})/g, ""); return t !== "" && /^-?\d*\.?\d+$/.test(t) ? Number(t) : NaN; }
  function compare(a, op, b) {   // the two values of a rule
    var x = numberOf(a), y = numberOf(b), n;
    if (isDate(a) && dateOf(b)) { x = +dateOf(a); y = +dateOf(b); }
    if (!isNaN(x) && !isNaN(y)) { n = x < y ? -1 : x > y ? 1 : 0; } else {
      a = plainValue(a); b = String(b);
      if (/[*?]/.test(b) && (op === "=" || op === "<>")) { n = new RegExp("^" + b.replace(/[.+^${}()|[\]\\]/g, "\\$&").replace(/\*/g, ".*").replace(/\?/g, ".") + "$").test(a) ? 0 : 1; } else { n = a < b ? -1 : a > b ? 1 : 0; }
    }
    return op === "=" ? n === 0 : op === "<>" ? n !== 0 : op === "<" ? n < 0 : op === ">" ? n > 0 : op === "<=" ? n <= 0 : n >= 0;
  }

  /* What a field gives. c: {list, rec (the row, or null after the last one), no, answers, marks (answers of Ask), props, go: {skip, next}} */
  function valueOf(c, name) {
    if (!c.list) { return undefined; }
    var k = c.list.f.map(fieldKey).indexOf(fieldKey(name));
    return k < 0 ? undefined : c.rec ? c.rec[k] : "";
  }
  function fieldKey(n) { return String(n).replace(/^"|"$/g, "").trim().replace(/[ \-]/g, "_").toLowerCase(); }   // in a merge field Word writes a space of a field name as _
  function flat(x, c) {   // a part -> its text
    return x.w !== undefined ? x.w : x.n ? run(x.n, c) : x.q.map(function (y) { return typeof y === "string" ? y : run(y.n, c); }).join("");
  }
  function switchOf(p, s, c) { for (var k = 1; k < p.length; k++) { if (p[k].w === s) { return p[k + 1] ? flat(p[k + 1], c) : ""; } if (p[k].w && p[k].w.indexOf(s) === 0 && p[k].w.length > 2) { return p[k].w.slice(2); } } return null; }
  function shaped(v, p, c) {
    var d = switchOf(p, "\\@", c), n = switchOf(p, "\\#", c), t;
    if (d !== null && dateOf(v)) { return dateText(dateOf(v), d); }
    if (n !== null && !isNaN(numberOf(v))) { return numText(numberOf(v), n); }
    t = plainValue(v);
    var f = switchOf(p, "\\*", c);
    return f && /^upper$/i.test(f) ? t.toUpperCase() : t;
  }
  function sum(t) {   // + - * / and ( ) with numbers
    var i = 0, s = t.replace(/\s+/g, "");
    function add() { var v = mul(), o; while ((o = s.charAt(i)) === "+" || o === "-") { i++; var w = mul(); v = o === "+" ? v + w : v - w; } return v; }
    function mul() { var v = one(), o; while ((o = s.charAt(i)) === "*" || o === "/") { i++; var w = one(); v = o === "*" ? v * w : v / w; } return v; }
    function one() {
      if (s.charAt(i) === "-") { i++; return -one(); }
      if (s.charAt(i) === "(") { i++; var v = add(); if (s.charAt(i) !== ")") { return NaN; } i++; return v; }
      var m = /^[\u00a3$\u20ac]?[\d,]*\.?\d+%?/.exec(s.slice(i));
      if (!m) { return NaN; }
      i += m[0].length;
      return /%$/.test(m[0]) ? numberOf(m[0].slice(0, -1)) / 100 : numberOf(m[0]);
    }
    var v = add();
    return i < s.length ? NaN : v;
  }
  function answer(kind, p, c) {   // Fill-in and Ask: the text that was typed, or the default
    var at = kind === "ASK" ? 2 : 1, prompt = p[at] ? flat(p[at], c) : "", once = p.some(function (x) { return x.w === "\\o"; }), def = switchOf(p, "\\d", c), key = prompt + "|" + (once ? "*" : c.no);
    if (c.asks) { if (!c.asks.some(function (x) { return x.key === key; })) { c.asks.push({ key: key, prompt: prompt, def: def || "", no: c.no, once: once }); } }
    return c.answers && key in c.answers ? c.answers[key] : def || "";
  }
  function pickName(c, names) { for (var k = 0; k < names.length; k++) { var v = valueOf(c, names[k]); if (v !== undefined) { return plainValue(v); } } return ""; }
  var NAME = { title: ["Title"], first: ["First_Name", "Forename", "FirstName", "First"], last: ["Last_Name", "Surname", "Family_Name", "LastName", "Last"], street: ["Address", "Address_1", "Street"], street2: ["Address_2"], town: ["Town", "City"], code: ["Postcode", "Postal_Code", "ZIP_Code", "Post_Code"] };
  var GREET = { "Title Last": function (n) { return n.title && n.last ? n.title + " " + n.last : ""; }, First: function (n) { return n.first; }, "First Last": function (n) { return n.first && n.last ? n.first + " " + n.last : ""; } };
  function run(p, c) {
    var k = p[0] && p[0].w || "", kind = k.charAt(0) === "=" ? "=" : k.toUpperCase(), a, v, ok, n = {};
    if (kind === "MERGEFIELD") { v = valueOf(c, p[1] ? flat(p[1], c) : ""); return v === undefined ? "Error! MergeField was not found in header record of data source." : v === "" || v === null ? "" : shaped(v, p, c); }
    if (kind === "IF" || kind === "SKIPIF" || kind === "NEXTIF") {
      a = p.slice(1);
      ok = a.length > 2 && compare(raw(a[0], c), a[1].w, raw(a[2], c));
      if (kind === "IF") { return ok ? flat(a[3], c) : a[4] ? flat(a[4], c) : ""; }
      if (ok && kind === "SKIPIF") { c.go.skip = true; }
      if (ok && kind === "NEXTIF") { c.next(); }
      return "";
    }
    if (kind === "NEXT") { c.next(); return ""; }
    if (kind === "MERGEREC") { return c.rec ? String(c.no + 1) : ""; }
    if (kind === "FILLIN") { return answer(kind, p, c); }
    if (kind === "ASK") { c.marks[fieldKey(flat(p[1] || { w: "" }, c))] = answer(kind, p, c); return ""; }
    if (kind === "REF") { v = c.marks[fieldKey(flat(p[1] || { w: "" }, c))]; return v === undefined ? "Error! Reference source not found." : v; }
    if (kind === "DATE") { v = switchOf(p, "\\@", c); a = new Date(); return dateText(a, v || "dd/MM/yyyy"); }
    if (kind === "DOCPROPERTY") { v = (c.props || {})[flat(p[1] || { w: "" }, c)]; return v === undefined ? "Error! Unknown document property name." : v; }
    if (kind === "ADDRESSBLOCK" || kind === "GREETINGLINE") {
      Object.keys(NAME).forEach(function (w) { n[w] = pickName(c, NAME[w]); });
      if (!c.rec) { return ""; }
      if (kind === "ADDRESSBLOCK") { return [[n.title, n.first, n.last].filter(Boolean).join(" "), n.street, n.street2, n.town, n.code].filter(Boolean).join("\u000b"); }
      v = /^(Dear|To|Hello)?\s*(Title Last|First Last|First)?\s*(.?)$/.exec(switchOf(p, "\\f", c) || "Dear Title Last,") || [];
      a = (GREET[v[2]] || GREET["Title Last"])(n);
      return a ? (v[1] ? v[1] + " " : "") + a + (v[3] || "") : switchOf(p, "\\e", c) || "Dear Sir or Madam,";
    }
    if (kind === "=") {
      a = [k.slice(1)].concat(p.slice(1, p.reduce(function (m, x, at) { return m || (x.w === "\\#" ? at : 0); }, 0) || p.length).map(function (x) { var t = flat(x, c); return x.n && isNaN(numberOf(t)) ? "0" : t; })).join(" ");
      v = sum(a);
      return isNaN(v) ? "!Syntax Error" : switchOf(p, "\\#", c) !== null ? numText(v, switchOf(p, "\\#", c)) : String(Math.round(v * 100) / 100);
    }
    return (MORE.fieldKinds || {})[kind] ? MORE.fieldKinds[kind](p, c, flat, switchOf) : "";
  }
  function raw(x, c) {   // for a rule: the value itself, so a date is compared as a date
    if (x.n && /^MERGEFIELD$/i.test(x.n[0] && x.n[0].w) && x.n.length === 2) { var v = valueOf(c, flat(x.n[1], c)); return v === undefined || v === null ? "" : v; }
    return flat(x, c);
  }

  /* ---------- 2. Lists of data ---------- */

  var OPS = [["=", "Equal to"], ["<>", "Not equal to"], ["<", "Less than"], [">", "Greater than"], ["<=", "Less than or equal"], [">=", "Greater than or equal"], ["blank", "Is blank"], ["full", "Is not blank"]];
  function fits(row, list, rule) {   // rule: [field, sign, value]
    var v = row[list.f.map(fieldKey).indexOf(fieldKey(rule[0]))];
    return rule[1] === "blank" ? plainValue(v) === "" : rule[1] === "full" ? plainValue(v) !== "" : (plainValue(v) !== "" || rule[1] === "<>") && compare(typeof v === "string" && !isDate(v) ? v.toLowerCase() : v, rule[1], String(rule[2]).toLowerCase());
  }
  function people(jobs) {   // the rows of the list that get a letter, in order: [row number]
    var list = jobs.list, rec = jobs.rec || {}, out = [];
    if (!list) { return out; }
    list.r.forEach(function (row, k) {
      if ((rec.off || []).indexOf(k) >= 0) { return; }
      var groups = [[]];
      (rec.filter || []).forEach(function (x, n) { if (n && x[3] === "or") { groups.push([]); } groups[groups.length - 1].push(x); });   // And goes before Or
      if ((rec.filter || []).length && !groups.some(function (g) { return g.every(function (x) { return fits(row, list, x); }); })) { return; }
      out.push(k);
    });
    (rec.sort || []).slice().reverse().forEach(function (s) {
      var c = list.f.map(fieldKey).indexOf(fieldKey(s[0]));
      out = out.map(function (k, n) { return [k, n]; }).sort(function (x, y) {
        var a = list.r[x[0]][c], b = list.r[y[0]][c], p = numberOf(a), q = numberOf(b), d = !isNaN(p) && !isNaN(q) ? p - q : String(a).toLowerCase() < String(b).toLowerCase() ? -1 : String(a).toLowerCase() > String(b).toLowerCase() ? 1 : 0;
        return (s[1] ? -d : d) || x[1] - y[1];
      }).map(function (x) { return x[0]; });
    });
    return out;
  }

  /* ---------- 3. The merge ---------- */

  function isField(l) { var o = l && K.picIn(l); return o && o.name === "fd" ? o.alt : null; }
  function look(code, l) { return W.changeLook(l || "", { pic: ["fd", Math.max(0.5, Math.min(16, Math.round(shown(code).length * 2.1) / 10)), 0.1, "line", "0,0,0,0", encodeURIComponent(code)].join(";") }); }
  function filled(paras, c) {   // the paragraphs of one letter, with the results in place of the fields
    var out = [];
    paras.forEach(function (p) {
      if (p.t.indexOf(W.PIC) < 0) { out.push(p); return; }
      var ls = W.unpack(p), t = "", m = [], only = true, all = "", gone = false;
      p.t.split("").forEach(function (ch, k) {
        var code = ch === W.PIC ? isField(ls[k]) : null, v;
        if (code !== null && !c.show && /^(LINK|EMBED)$/.test(kindOf(code))) { t += ch; m.push(ls[k]); only = false; return; }   // a table or a chart from Excel stays an object
        if (code === null) { t += ch; m.push(ls[k]); all += ch; if (/\S/.test(ch)) { only = false; } return; }
        v = c.show ? c.show(code) : run(read(code).p || [], c);
        if (kindOf(code) !== "MERGEFIELD") { only = false; } else if (v === "") { gone = true; }
        t += v; all += v;
        v.split("").forEach(function () { m.push(W.changeLook(ls[k], { pic: "" })); });
      });
      if (p.c && c.labels && !c.rec) { t = ""; m = []; }   // no more records: this label stays empty
      if (only && gone && !t.trim() && !p.c) { return; }   // as in Word: a line with nothing but an empty merge field is not printed
      var q = { t: t, k: false }, pk = K.pack(m);
      if (pk) { q.m = pk; }
      if (p.f) { q.f = p.f; }
      if (p.c) { q.c = p.c; }
      out.push(q);
    });
    if (paras.styles) { out.styles = paras.styles; }
    return out.length ? out : [{ t: "", k: false }];
  }
  /* -> {docs: [{no, row, paras}], asks}. all: Skip Record If does nothing (Preview Results shows every recipient) */
  function merge(paras, jobs, o) {
    var who = people(jobs), docs = [], asks = [], m = jobs.merged || {}, at = 0, marks = {};
    o = o || {};
    while (at < who.length) {
      var from = at, c = { list: jobs.list, rec: jobs.list.r[who[at]], no: at, answers: o.answers || m.answers, marks: marks, props: jobs.props, go: {}, asks: asks, next: null, labels: jobs.kind === "labels" };
      c.next = (function (x) { return function () { at++; x.no = at; x.rec = at < who.length ? jobs.list.r[who[at]] : null; }; }(c));
      var ps = filled(paras, c);
      if (!(c.go.skip && !o.all)) { docs.push({ no: from, row: who[from], paras: ps }); }
      at++;
    }
    if (jobs.kind === "directory") {
      var one = docs.reduce(function (l, d) { var x = d.paras; return l.concat(x.length > 1 && !x[x.length - 1].t ? x.slice(0, -1) : x); }, []);   // the empty line at the end only separates the records
      if (paras.styles) { one.styles = paras.styles; }
      return { docs: docs.length ? [{ no: 0, row: 0, paras: one }] : [], each: docs, asks: asks };
    }
    return { docs: docs, each: docs, asks: asks };
  }
  function sign(paras, jobs) { var t = MORE.stamp(paras) + JSON.stringify([jobs.list || 0, jobs.rec || 0, jobs.kind || 0, jobs.props || 0]), h = 7, i; for (i = 0; i < t.length; i++) { h = (h * 31 + t.charCodeAt(i)) >>> 0; } return h.toString(36); }
  function wordsOf(d) { return W.textOf(d.paras).replace(/\u000b/g, "\n"); }

  /* ---------- 4. How a field looks ---------- */

  function shown(code) {   // what the page shows when the codes are off
    var k = kindOf(code), p = read(code).p || [], n = p[1] && (p[1].w || p[1].q && p[1].q.join("")) || "";
    if (k === "MERGEFIELD") { return "\u00ab" + n.replace(/ /g, "_") + "\u00bb"; }
    if (k === "REF") { return "\u00ab" + n + "\u00bb"; }
    if (k === "DATE") { return run(p, {}); }
    return { ADDRESSBLOCK: "\u00abAddressBlock\u00bb", GREETINGLINE: "\u00abGreetingLine\u00bb", NEXT: "\u00abNext Record\u00bb", NEXTIF: "\u00abNext Record If...\u00bb", SKIPIF: "\u00abSkip Record If...\u00bb", MERGEREC: "\u00abMerge Record #\u00bb", IF: "\u00abIf...\u00bb", FILLIN: "\u00abFill-in\u00bb", ASK: "\u00abAsk\u00bb", "=": "\u00ab= formula\u00bb", DOCPROPERTY: "\u00ab" + n + "\u00bb", LINK: "Linked object", EMBED: "Embedded object" }[k] || "\u00ab" + k + "\u00bb";
  }
  function codeText(code) { return "{ " + squash(code) + " }"; }
  var ENVS = [], NOW = null, LAST = null, oldMarks = MORE.listMarks, oldPic = MORE.picHtml;
  MORE.listMarks = function (paras) { NOW = ENVS.filter(function (e) { return e.env.paras === paras; })[0] || null; if (NOW) { NOW.k = 0; } return MORE.moreMarks ? MORE.moreMarks(paras, oldMarks(paras)) : oldMarks(paras); };
  MORE.picHtml = function (o) {
    if (o.name !== "fd") { return oldPic(o); }
    var codes = NOW && NOW.codes, t = MORE.fieldHtml && !codes && MORE.fieldHtml(o, NOW, NOW ? NOW.env : LAST), k = kindOf(o.alt);
    if (t) { return t; }
    t = codes ? codeText(o.alt) : k === "DOCPROPERTY" && NOW ? run(read(o.alt).p || [], { props: NOW.env.jobs.props || NOW.env.cfg.props, marks: {} }) : shown(o.alt);
    return '<span class="wd-fd' + (codes ? " is-code" : "") + '" data-pic="fd" contenteditable="false" role="img" aria-label="' + esc(t) + '" data-t="' + esc(t) + '"></span>';   // the words are in the CSS (::before), so the cursor cannot get inside the field
  };

  /* ---------- 5. The buttons ---------- */

  function startJobs(cfg) { var j = JSON.parse(JSON.stringify(cfg.jobs || {})); if (j.src && !j.list) { j.list = JSON.parse(JSON.stringify(cfg.lists[j.src])); } return j; }
  MORE.startJobs = startJobs;
  function wrote(env) { return (env.cfg.tools || []).filter(function (t) { return /^rules/.test(t); })[0] || ""; }
  var oldTools = MORE.tools;
  MORE.tools = function (env) {
    var res = oldTools(env), me = { env: env, codes: false, k: 0 }, has = env.has;
    ENVS.push(me);
    env.cfg.props = env.cfg.props || { Title: "Sailing letter", Author: "Mina Okoro", Company: "Otter Bay Sailing School" };
    if (!has("mail") && !has("codes") && !has("cc")) { return res; }
    var B = {}, ui = MORE.kit(env, B), bars = res.bar || el("div", "wd-exbars"), pv = el("div", "wd-merge"), view = null, tabs = el("div", "wd-doctabs"), nav = {};
    res.bar = bars;
    pv.hidden = tabs.hidden = true;
    tabs.setAttribute("role", "group");
    tabs.setAttribute("aria-label", "Open documents");
    me.view = function () { return view; };

    function jobs() { return env.jobs; }
    function list() { return jobs().list || null; }
    function noList() { env.say("Click Select Recipients first. Then Word knows the names of the fields.", true); }
    function put(code, said) {   // a new field at the cursor
      stop();
      if (env.composing) { env.finish(); }
      if (env.focused()) { env.readSel(); }
      var a = env.sel.a, z = env.sel.b, here = fieldAt();
      if (here !== null) { a = z; }
      var l = W.changeLook(env.lookHere() || "", { pic: "" });
      if (!env.change(a, z, W.PIC, "", [look(code, l)])) { return; }
      env.sel = { a: a + 1, b: a + 1 };
      if (!env.touchy() && !env.focused()) { env.page.focus({ preventScroll: true }); }
      env.draw();
      env.showSel();
      env.say(said || shown(code) + " is on your page.");
    }
    function fieldAt() {   // the place of the selected field, or of the one just before the cursor. null: none
      var s = env.sel, t = W.textOf(env.paras), hit = function (n) { if (t.charAt(n) !== W.PIC) { return null; } var f = K.find(env.paras, n); return isField(W.unpack(env.paras[f.i])[f.o]) === null ? null : n; };
      return s.b === s.a + 1 ? hit(s.a) : null;
    }
    function nearField() { var n = fieldAt(), t = W.textOf(env.paras), s = env.sel; if (n !== null) { return n; } n = s.a > 0 && t.charAt(s.a - 1) === W.PIC ? s.a - 1 : t.charAt(s.a) === W.PIC ? s.a : null; if (n === null) { return null; } var f = K.find(env.paras, n); return isField(W.unpack(env.paras[f.i])[f.o]) === null ? null : n; }
    function codeHere(n) { var f = K.find(env.paras, n); return isField(W.unpack(env.paras[f.i])[f.o]); }
    function choose(n) { env.sel = { a: n, b: n + 1 }; env.lastKind = ""; if (env.touchy()) { env.page.blur(); } else { env.page.focus({ preventScroll: true }); } env.showSel(); env.draw(); }

    // A click on a field selects it. js/word-course.js would show the tools of a picture
    env.root.addEventListener("mousedown", function (e) {
      var s = e.target.closest && e.target.closest('.wd-page [data-pic="fd"]');
      if (!s || e.button || !env.page.contains(s)) { return; }
      e.preventDefault();
      e.stopPropagation();
      var x = W.pictures(env.paras)[Array.prototype.indexOf.call(env.page.querySelectorAll("[data-pic]"), s)];
      if (!x) { return; }
      if (env.composing) { env.finish(); }
      choose(x.pos);
      if (MORE.fieldClick && MORE.fieldClick(env, me, x, ui)) { return; }
      env.say("The field is selected: " + codeText(x.pic.alt));
    }, true);
    env.root.classList.add("wd-fds");
    me.put = put; me.ui = ui; me.B = B; me.bars = bars; me.choose = choose; me.fieldAt = fieldAt; me.nearField = nearField; me.codeHere = codeHere;

    // --- The merged document and the preview
    function build(d) {   // one letter, to look at
      var h = el("div", "wd-view is-view"), g = env.cfg.page;
      var made = W.buildPage(h, { doc: { paras: d.paras.map(function (p) { var q = { t: p.t.replace(/\u000b/g, "\n") }; if (p.m) { q.m = p.m; } if (p.f) { q.f = p.f; } if (p.c) { q.c = p.c; } return q; }), styles: env.cfg.styles || d.paras.styles, page: g, tools: [] }, noHelp: true }), page = h.querySelector(".wd-page");
      page.setAttribute("contenteditable", "false");
      page.setAttribute("aria-readonly", "true");
      page.setAttribute("aria-label", "Finished letter");
      return made && h;
    }
    function stop() { if (view) { view = null; pv.hidden = true; env.desk.hidden = false; if (B.preview) { B.preview.setAttribute("aria-pressed", "false"); } showTabs(); } }
    me.stop = stop;
    function show() {   // view: {kind: "preview" or "merged", k}
      if (!view) { return; }
      var m = view.kind === "preview" ? merge(env.paras, jobs(), { all: true }) : cut(merge(env.paras, jobs())), n = m.docs.length, d;
      view.k = Math.max(0, Math.min(n - 1, view.k));
      d = m.docs[view.k];
      pv.textContent = "";
      LAST = env;
      var row = el("p", "wd-merge-nav"), name = el("span", "wd-print-name", view.kind === "preview" ? "Preview: " + (jobs().kind === "labels" ? "sheet " : "record ") + (view.k + 1) + " of " + n : (jobs().kind === "directory" ? "Directory1" : jobs().kind === "labels" ? "Labels1: sheet " + (view.k + 1) + " of " + n : docNameOf() + ": letter " + (view.k + 1) + " of " + n));
      [["\u25c0", "Record before", -1], ["\u25b6", "Next record", 1]].forEach(function (x, i) {
        var b = el("button", "wd-key", x[0]);
        b.type = "button";
        b.setAttribute("aria-label", x[1]);
        b.disabled = x[2] < 0 ? view.k === 0 : view.k >= n - 1;
        b.addEventListener("click", function () { view.k += x[2]; show(); var again = pv.querySelectorAll(".wd-key")[i]; if (again && !again.disabled) { again.focus({ preventScroll: true }); } });
        if (i) { row.appendChild(name); }
        row.appendChild(b);
      });
      pv.appendChild(row);
      if (d) { pv.appendChild(build(d)); } else { pv.appendChild(el("p", "wd-form-note", "Nobody gets a letter. Look at your recipients and rules.")); }
      pv.hidden = false;
      env.desk.hidden = true;
      if (B.preview) { B.preview.setAttribute("aria-pressed", view.kind === "preview" ? "true" : "false"); }
      if (view.kind === "preview") { jobs().seen = (jobs().seen || []).filter(function (x) { return x !== view.k; }).concat([view.k]).slice(-40); env.changed(); }
      showTabs();
    }
    function cut(m) { var g = jobs().merged || {}; if (g.from !== undefined) { m.docs = m.docs.filter(function (d) { return d.no >= g.from && d.no <= g.to; }); } return m; }
    function docNameOf() { var g = jobs().merged; return g && g.saved ? g.saved.name + ".docx" : { labels: "Labels1", directory: "Directory1" }[jobs().kind] || "Letters1"; }
    function showTabs() {
      var g = jobs().merged, old = g && g.sign !== sign(env.paras, jobs());
      tabs.hidden = !g;
      tabs.textContent = "";
      if (!g) { return; }
      [[MORE.docName(env), !view || view.kind === "preview", function () { stop(); env.say("This is the master document, with its fields."); }], [docNameOf() + (old ? " (old)" : ""), !!view && view.kind === "merged", function () {
        if (old) { env.say("You have changed the letter or the list since the merge. Click Finish & Merge again to make new letters.", true); return; }
        view = { kind: "merged", k: 0 }; show(); env.say("This is the merged document. It has no fields any more.");
      }]].forEach(function (x) {
        var b = el("button", "wd-doctab", x[0]);
        b.type = "button";
        b.setAttribute("aria-pressed", x[1] ? "true" : "false");
        b.addEventListener("mousedown", function (e) { e.preventDefault(); });
        b.addEventListener("click", x[2]);
        tabs.appendChild(b);
      });
    }
    me.merged = function () { return !!view && view.kind === "merged"; };
    function finish(from, to) {
      var m = merge(env.paras, jobs(), { answers: {} }), g = { answers: {} };
      if (from !== undefined) { g.from = from; g.to = to; m.asks = m.asks.filter(function (x) { return x.once || x.no >= from && x.no <= to; }); }
      ask(m.asks.slice(), g, function () {
        var was = jobs().merged;
        g.sign = sign(env.paras, jobs());
        if (was && was.saved && was.sign === g.sign && JSON.stringify(was.answers) === JSON.stringify(g.answers) && was.from === g.from && was.to === g.to) { g.saved = was.saved; }
        jobs().merged = g;
        env.changed();
        view = { kind: "merged", k: 0 };
        show();
        var n = cut(merge(env.paras, jobs())).each.length;
        env.say(jobs().kind === "directory" ? "Word made one new document with " + n + (n === 1 ? " record." : " records.") : jobs().kind === "labels" ? "Word made a new document with your labels." : "Word made one new document with " + n + (n === 1 ? " letter." : " letters.") + " Use the arrows to look at each one.");
      });
    }
    function ask(l, g, done) {   // the questions of Fill-in and Ask, one after the other
      if (!l.length) { done(); return; }
      var x = l.shift(), who = people(jobs())[x.no], row = list().r[who], name = x.once ? "" : row.slice(0, 3).filter(function (v) { return typeof v === "string" && v && !isDate(v); }).slice(-2).join(" ");
      ui.form("Microsoft Word", [{ k: "t", label: x.prompt || "(no question)", type: "text", v: x.def, wide: true }], function (v) { g.answers[x.key] = v.t; ask(l, g, done); }, { note: x.once ? "Your answer is used in every letter." : "Record " + (x.no + 1) + (name ? ": " + name : "") + "." });
    }

    // --- Mailings
    if (has("mail")) {
      var row = ui.group("Mailings");
      if (has("kinds")) {
        ui.menu(row, "startmm", "Start Mail Merge", "Start Mail Merge", function () {
          return [["letters", "Letters"], ["directory", "Directory"]].concat(MORE.labelBox ? [["labels", "Labels"]] : []).map(function (x) { return { label: x[1], on: (jobs().kind || "letters") === x[0], stay: x[0] === "labels", go: function () { stop(); if (x[0] === "labels") { MORE.labelBox(env, me); return; } jobs().kind = x[0]; delete jobs().merged; env.changed(); showTabs(); env.say("The merge makes " + (x[0] === "directory" ? "a directory: all the records in one document." : "letters: one for each record.")); } }; });
        });
      }
      ui.menu(row, "recips", "Select Recipients", "Select Recipients", function () {
        return (has("newlist") ? [{ label: "Type a New List", stay: true, go: function () { stop(); grid({ f: ["Title", "First_Name", "Last_Name", "Address", "Town", "Postcode"], r: [["", "", "", "", "", ""]] }, "New Address List"); } }] : []).concat(Object.keys(env.cfg.lists || {}).map(function (f) {
          return { label: "Use an Existing List: " + f, on: jobs().src === f, go: function () {
            stop();
            jobs().src = f;
            jobs().list = JSON.parse(JSON.stringify(env.cfg.lists[f]));
            delete jobs().rec;
            env.changed();
            env.say("The letter is linked to " + f + ": " + list().r.length + " records with " + list().f.length + " fields.");
          } };
        }));
      });
      if (has("recip")) { ui.button(row, "edlist", "Edit Recipient List", "Edit Recipient List", function () { if (!list()) { noList(); return; } stop(); recipBox(); }); }
      if (has("blocks")) {
        ui.button(row, "adblock", "Address Block", "Address Block", function () { if (!list()) { noList(); return; } put("ADDRESSBLOCK"); });
        ui.button(row, "greet", "Greeting Line", "Greeting Line", function () {
          if (!list()) { noList(); return; }
          ui.form("Insert Greeting Line", [{ k: "a", label: "Greeting line format", type: "pick", v: "Dear", opts: [["Dear", "Dear"], ["To", "To"], ["", "(none)"]] }, { k: "b", label: "Name", type: "pick", v: "Title Last", opts: [["Title Last", "Mr Randall"], ["First", "Joshua"], ["First Last", "Joshua Randall"]] }, { k: "c", label: "Sign", type: "pick", v: ",", opts: [[",", ","], [":", ":"], ["", "(none)"]] },
            { k: "e", label: "For names that Word cannot use", type: "pick", v: "Dear Sir or Madam,", opts: [["Dear Sir or Madam,", "Dear Sir or Madam,"], ["To Whom It May Concern:", "To Whom It May Concern:"]] }], function (v) { put('GREETINGLINE \\f "' + squash(v.a + " " + v.b) + v.c + '" \\e "' + v.e + '"'); }, { name: "greet" });
        });
      }
      ui.menu(row, "insfield", "Insert Merge Field", "Insert Merge Field", function () {
        if (!list()) { noList(); return [{ label: "No list yet: click Select Recipients", go: function () {} }]; }
        return list().f.map(function (f) { return { label: f.replace(/ /g, "_"), go: function () { put("MERGEFIELD " + f.replace(/ /g, "_")); } }; });
      });
      if (wrote(env)) { rules(row); }
      if (has("labels") && MORE.labelTools) { MORE.labelTools(env, me, row); }
      ui.button(row, "preview", "Preview Results", "Preview Results", function () {
        if (!list()) { noList(); return; }
        env.shutTool(false);
        if (view && view.kind === "preview") { stop(); env.say("You see the fields again. Now you can change the letter."); return; }
        view = { kind: "preview", k: 0 };
        show();
        env.say((jobs().kind === "labels" ? "This is how the labels will look. Use the arrows to see each sheet." : "This is how the letters will look. Use the arrows to see each person.") + " Click Preview Results again to go back.");
      });
      B.preview.setAttribute("aria-pressed", "false");
      ui.menu(row, "finish", "Finish & Merge", "Finish & Merge", function () {
        return [{ label: "Edit Individual Documents", stay: true, go: function () {
          if (!list()) { noList(); return; }
          stop();
          var n = people(jobs()).length;
          ui.form("Merge to New Document", [{ k: "w", label: "Merge records", type: "pick", v: "all", opts: [["all", "All"], ["part", "From and To"]] }, { k: "a", label: "From", type: "num", v: 1, min: 1, max: Math.max(1, n) }, { k: "b", label: "To", type: "num", v: n, min: 1, max: Math.max(1, n) }], function (v) { if (v.w === "all") { finish(); } else { finish(v.a - 1, v.b - 1); } }, { check: function (v) { return !n ? "The list has nobody in it. Look at your filter." : v.w === "part" && v.b < v.a ? "To cannot be less than From." : ""; } });
        } }, { label: "Print Documents", go: function () { env.say("This is for practice, so nothing is printed. Choose Edit Individual Documents: then you can check the letters first."); } }];
      });
      bars.appendChild(row);
    }

    /* A box with a table */
    function tableBox(title, heads, rows2, note) {   // rows2: [[cell: text or an element]]
      env.toolStart(title);
      var box = el("div", "wd-gridbox"), t = el("table", "wd-grid"), h = el("tr");
      heads.forEach(function (x) { var c = el("th"); c.scope = "col"; if (typeof x === "string") { c.textContent = x; } else { c.appendChild(x); } h.appendChild(c); });
      t.appendChild(h);
      rows2.forEach(function (r) { var tr = el("tr"); r.forEach(function (x) { var c = el("td"); if (typeof x === "string") { c.textContent = x; } else { c.appendChild(x); } tr.appendChild(c); }); t.appendChild(tr); });
      box.tabIndex = 0;
      box.setAttribute("role", "region");
      box.setAttribute("aria-label", title + ", table");
      box.appendChild(t);
      env.toolBox.appendChild(box);
      if (note) { env.toolBox.appendChild(el("p", "wd-form-note", note)); }
      var row2 = el("p", "wd-savebox-buttons");
      env.toolBox.appendChild(row2);
      return row2;
    }
    function setRec(fn) { var r = JSON.parse(JSON.stringify(jobs().rec || {})); fn(r); Object.keys(r).forEach(function (k) { if (!r[k].length) { delete r[k]; } }); if (Object.keys(r).length) { jobs().rec = r; } else { delete jobs().rec; } env.changed(); }
    function recipBox() {
      var l = list(), rec = jobs().rec || {}, inn = people({ list: l, rec: { filter: rec.filter, sort: rec.sort } }), ticks = [];
      var r = tableBox("Mail Merge Recipients", [""].concat(l.f), inn.map(function (k) {
        var i = el("input");
        i.type = "checkbox";
        i.checked = (rec.off || []).indexOf(k) < 0;
        i.setAttribute("aria-label", l.r[k].slice(0, 3).map(plainValue).join(" "));
        ticks.push([k, i]);
        return [i].concat(l.r[k].map(plainValue));
      }), inn.length + " of " + l.r.length + " records are here." + (rec.filter ? " The filter hides the others." : ""));
      env.toolButton(r, "OK", true, function () { setRec(function (x) { x.off = (x.off || []).filter(function (k) { return inn.indexOf(k) < 0; }).concat(ticks.filter(function (q) { return !q[1].checked; }).map(function (q) { return q[0]; })); }); env.shutTool(false); var n = people(jobs()).length; env.say(n + (n === 1 ? " person gets a letter." : " people get a letter.")); });
      if (has("sortfilter")) {
        env.toolButton(r, "Sort...", false, function () { sortBox(); });
        env.toolButton(r, "Filter...", false, function () { filterBox(); });
      }
      if (has("editlist")) { env.toolButton(r, "Edit...", false, function () { grid(l, jobs().src || "New Address List"); }); }
      env.toolButton(r, "Cancel", false, function () { env.shutTool(false); });
    }
    function names(none) { return (none ? [["", "(none)"]] : []).concat(list().f.map(function (f) { return [f, f]; })); }
    function sortBox() {
      var s = (jobs().rec || {}).sort || [], way = [["0", "Ascending"], ["1", "Descending"]];
      ui.form("Filter and Sort: Sort Records", [{ k: "a", label: "Sort by", type: "pick", v: s[0] ? s[0][0] : "", opts: names(true) }, { k: "x", label: "Order", type: "pick", v: s[0] && s[0][1] ? "1" : "0", opts: way }, { k: "b", label: "Then by", type: "pick", v: s[1] ? s[1][0] : "", opts: names(true) }, { k: "y", label: "Order", type: "pick", v: s[1] && s[1][1] ? "1" : "0", opts: way }],
        function (v) { setRec(function (r) { r.sort = [[v.a, v.x === "1" ? 1 : 0], [v.b, v.y === "1" ? 1 : 0]].filter(function (q) { return q[0]; }); }); recipBox(); });
    }
    function filterBox() {
      var f = (jobs().rec || {}).filter || [], fs = [];
      [0, 1, 2].forEach(function (n) {
        var x = f[n] || ["", "=", "", "and"];
        if (n) { fs.push({ k: "j" + n, label: "And / Or", type: "pick", v: x[3] || "and", opts: [["and", "And"], ["or", "Or"]], sub: "Rule " + (n + 1) }); } else { fs.push({ k: "j0", label: "", type: "pick", v: "and", opts: [["and", "And"]], disabled: true, sub: "Rule 1" }); }
        fs.push({ k: "f" + n, label: "Field", type: "pick", v: x[0], opts: names(true) }, { k: "c" + n, label: "Comparison", type: "pick", v: x[1], opts: OPS }, { k: "v" + n, label: "Compare to", type: "text", v: x[2] });
      });
      fs[0].skip = true;
      ui.form("Filter and Sort: Filter Records", fs, function (v) { setRec(function (r) { r.filter = [0, 1, 2].filter(function (n) { return v["f" + n]; }).map(function (n) { var need = !/^(blank|full)$/.test(v["c" + n]); return [v["f" + n], v["c" + n], need ? v["v" + n].trim() : "", v["j" + n]]; }); }); recipBox(); },
        { check: function (v) { return [0, 1, 2].some(function (n) { return v["f" + n] && !/^(blank|full)$/.test(v["c" + n]) && !v["v" + n].trim(); }) ? "Type a value to compare with." : ""; } });
      var hide = env.toolBox.querySelector('[data-k="j0"]');
      if (hide) { hide.parentNode.hidden = true; }
    }
    function grid(l, title) {   // the list itself, to change it. Names of fields are in the first row
      var f = l.f.slice(), r = l.r.map(function (x) { return x.slice(); });
      var put2 = function () { var i = env.toolBox.querySelectorAll("[data-cell]"); Array.prototype.forEach.call(i, function (x) { var a = x.getAttribute("data-cell").split(","), v = x.value.trim(); if (a[0] === "h") { f[a[1]] = v; } else { r[a[0]][a[1]] = back(v, r[a[0]][a[1]]); } }); };
      var inp = function (v, at, name) { var i = el("input", "wd-cellin"); i.type = "text"; i.value = isDate(v) ? v.slice(8) + "/" + v.slice(5, 7) + "/" + v.slice(0, 4) : plainValue(v); i.setAttribute("data-cell", at); i.setAttribute("aria-label", name); i.autocomplete = "off"; i.spellcheck = false; return i; };
      var row = tableBox(title === "New Address List" ? title : title + " - edit the list", f.map(function (x, k) { return inp(x, "h," + k, "Field name " + (k + 1)); }), r.map(function (x, n) { return x.map(function (v, k) { return inp(v, n + "," + k, f[k] + ", record " + (n + 1)); }); }), title === "New Address List" ? "The first row has the field names." : "The first row has the field names. In Excel, you change the list in the workbook itself, save it and close it.");
      env.toolButton(row, "OK", true, function () {
        put2();
        var low = f.map(fieldKey), bad = f.some(function (x) { return !x; }) ? "Every column needs a field name." : low.some(function (x, k) { return low.indexOf(x) !== k; }) ? "Two columns have the same field name." : "";
        if (bad) { env.say(bad, true); return; }
        r = r.filter(function (x) { return x.some(function (v) { return v !== ""; }); });
        jobs().list = { f: f, r: r };
        jobs().src = title === "New Address List" ? "New list" : title;
        if (r.length !== l.r.length) { delete jobs().rec; }
        env.shutTool(false);
        env.changed();
        env.say("The list has " + r.length + (r.length === 1 ? " record" : " records") + " and " + f.length + " fields.");
      });
      env.toolButton(row, "New Entry", false, function () { put2(); r.push(f.map(function () { return ""; })); grid({ f: f, r: r }, title); var i = env.toolBox.querySelector('[data-cell="' + (r.length - 1) + ',0"]'); if (i) { i.focus(); } });
      env.toolButton(row, "Delete Last Entry", false, function () { put2(); if (r.length > 1) { r.pop(); } grid({ f: f, r: r }, title); });
      env.toolButton(row, "Add a Column", false, function () { put2(); f.push(""); r.forEach(function (x) { x.push(""); }); grid({ f: f, r: r }, title); var i = env.toolBox.querySelector('[data-cell="h,' + (f.length - 1) + '"]'); if (i) { i.focus(); } });
      env.toolButton(row, "Cancel", false, function () { env.shutTool(false); });
    }
    function back(v, was) { var d = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(v); return d ? d[3] + "-" + two(+d[2]) + "-" + two(+d[1]) : typeof was === "number" && !isNaN(numberOf(v)) ? numberOf(v) : v; }

    // --- Rules
    function quote(t) { return '"' + String(t).replace(/"/g, "\u2019\u2019") + '"'; }
    function cond(v) { return "{ MERGEFIELD " + v.f.replace(/ /g, "_") + " } " + (v.c === "blank" ? '= ""' : v.c === "full" ? '<> ""' : v.c + " " + quote(v.v)); }
    function rules(row) {
      var only = (wrote(env).split(":")[1] || "ask,fillin,if,rec,next,nextif,skip").split(","), three = function () { return [{ k: "f", label: "Field name", type: "pick", v: list().f[0], opts: names() }, { k: "c", label: "Comparison", type: "pick", v: "=", opts: OPS }, { k: "v", label: "Compare to", type: "text", v: "" }]; };
      var need = function (v) { return !/^(blank|full)$/.test(v.c) && !v.v.trim() ? "Type a value to compare with." : ""; };
      var R = {
        ask: ["Ask...", function () { ui.form("Insert Word Field: Ask", [{ k: "b", label: "Bookmark", type: "text" }, { k: "p", label: "Prompt", type: "text", wide: true }, { k: "d", label: "Default bookmark text", type: "text" }, { k: "o", label: "Ask once", type: "tick" }], function (v) { put("ASK " + v.b.trim() + " " + quote(v.p) + (v.d ? " \\d " + quote(v.d) : "") + (v.o ? " \\o" : "")); }, { check: function (v) { return !/^[A-Za-z]\w*$/.test(v.b.trim()) ? "Type a bookmark name with no spaces." : v.p.trim() ? "" : "Type the question for the Prompt."; } }); }],
        fillin: ["Fill-in...", function () { ui.form("Insert Word Field: Fill-in", [{ k: "p", label: "Prompt", type: "text", wide: true }, { k: "d", label: "Default fill-in text", type: "text" }, { k: "o", label: "Ask once", type: "tick" }], function (v) { put("FILLIN " + quote(v.p) + (v.d ? " \\d " + quote(v.d) : "") + (v.o ? " \\o" : "")); }, { check: function (v) { return v.p.trim() ? "" : "Type the question for the Prompt."; } }); }],
        "if": ["If...Then...Else...", function () { ui.form("Insert Word Field: IF", three().concat([{ k: "y", label: "Insert this text", type: "text", wide: true }, { k: "n", label: "Otherwise insert this text", type: "text", wide: true }]), function (v) { put("IF " + cond(v) + " " + quote(v.y) + " " + quote(v.n)); }, { check: function (v) { return need(v) || (/[{}\u00ab\u00bb]/.test(v.y + v.n) ? "A field cannot be typed here. Make the rule first. Then click it and use Edit Field." : v.y || v.n ? "" : "Type a text to insert."); } }); }],
        rec: ["Merge Record #", function () { put("MERGEREC"); }],
        next: ["Next Record", function () { put("NEXT"); }],
        nextif: ["Next Record If...", function () { ui.form("Insert Word Field: Next Record If", three(), function (v) { put("NEXTIF " + cond(v)); }, { check: need }); }],
        skip: ["Skip Record If...", function () { ui.form("Insert Word Field: Skip Record If", three(), function (v) { put("SKIPIF " + cond(v)); }, { check: need }); }]
      };
      ui.menu(row, "rules", "Rules", "Rules", function () { if (!list()) { noList(); return []; } return only.map(function (k) { return { label: R[k][0], stay: !/^(rec|next)$/.test(k), go: function () { stop(); R[k][1](); } }; }); });
    }

    // --- Field codes, Edit Field, document properties
    if (has("codes")) {
      var cr = ui.group("Fields");
      ui.button(cr, "fcodes", "Field codes", "Show or hide field codes (Alt + F9)", function () { stop(); me.codes = !me.codes; B.fcodes.setAttribute("aria-pressed", me.codes ? "true" : "false"); env.draw(); env.showSel(); env.say(me.codes ? "The page shows the codes of the fields." : "The codes are hidden."); });
      B.fcodes.classList.add("wd-rb-codes");
      B.fcodes.setAttribute("aria-pressed", "false");
      ui.button(cr, "edfield", "Edit Field", "Edit Field: change the code of the field at the cursor", function () { stop(); if (env.focused()) { env.readSel(); } var n = nearField(); if (n === null) { env.say("Click a field first, then click Edit Field.", true); return; } codeBox(codeHere(n), n); });
      if (has("newfield")) { ui.button(cr, "newfield", "Insert Field { }", "Insert an empty field (Ctrl + F9)", function () { stop(); codeBox("", null); }); }
      bars.appendChild(cr);
      env.root.addEventListener("keydown", function (e) { if (e.key === "F9" && e.altKey) { e.preventDefault(); B.fcodes.click(); } });
    }
    function codeBox(code, at) {
      env.toolStart(at === null ? "Insert Field" : "Edit Field");
      var t = el("textarea", "wd-codein"), msg = el("p", "wd-savebox-msg"), row = el("p", "wd-savebox-buttons"), help = el("p", "wd-codehelp");
      t.value = squash(code); t.rows = 4; t.spellcheck = false; t.setAttribute("autocapitalize", "off"); t.setAttribute("aria-label", "Field code, without the outside { }");
      msg.setAttribute("role", "alert");
      var ins = function (x, back2) { var a = t.selectionStart, z = t.selectionEnd; t.value = t.value.slice(0, a) + x + t.value.slice(z); t.focus(); t.setSelectionRange(a + x.length - (back2 || 0), a + x.length - (back2 || 0)); };
      if (list()) {
        var s = el("select"); s.setAttribute("aria-label", "Insert a merge field"); s.appendChild(el("option", null, "Insert merge field..."));
        list().f.forEach(function (f) { s.appendChild(el("option", null, f.replace(/ /g, "_"))); });
        s.addEventListener("change", function () { if (s.selectedIndex) { ins("{ MERGEFIELD " + s.value + " }"); s.selectedIndex = 0; } });
        help.appendChild(s);
      }
      [["IF", 'IF { MERGEFIELD } = "" "" ""'], ["{ }", "{  }", 2], ['" "', '""', 1]].concat([["\\@", ' \\@ "d MMMM yyyy"'], ["\\#", ' \\# "\u00a30.00"']]).forEach(function (x) {
        if (x[0] === "IF" && !wrote(env)) { return; }
        var b = el("button", "wd-opt", x[0]); b.type = "button"; b.title = "Type " + squash(x[1]);
        b.addEventListener("click", function () { ins(x[0] === "IF" && t.value ? "{ " + x[1] + " }" : x[1], x[2]); });
        help.appendChild(b);
      });
      env.toolBox.appendChild(t); env.toolBox.appendChild(help); env.toolBox.appendChild(msg);
      env.toolButton(row, "OK", true, function () {
        var v = squash(t.value.replace(/[\u201c\u201d]/g, '"')).replace(/^\{(.*)\}$/, function (m, x) { return read(x).bad ? m : x; }), bad = badCode(v);
        if (bad) { msg.textContent = bad; return; }
        env.shutTool(false);
        if (at === null) { put(squash(v)); return; }
        var f = K.find(env.paras, at), l = W.unpack(env.paras[f.i])[f.o];
        env.sel = { a: at, b: at + 1 };
        env.change(at, at + 1, W.PIC, "", [look(squash(v), l)]);
        env.sel = { a: at + 1, b: at + 1 };
        env.draw(); env.showSel();
        env.say("The field is now " + codeText(v));
      });
      env.toolButton(row, "Cancel", false, function () { env.shutTool(!env.touchy()); });
      env.toolBox.appendChild(row);
      t.focus({ preventScroll: true });
      t.setSelectionRange(t.value.length, t.value.length);
    }
    me.codeBox = codeBox;
    if (has("props")) {
      var pr = ui.group("Insert");
      ui.menu(pr, "docprop", "Document Property", "Quick Parts: Document Property", function () { return Object.keys(env.cfg.props).map(function (k) { return { label: k, go: function () { jobs().props = env.cfg.props; put("DOCPROPERTY " + k); } }; }); });
      ui.button(pr, "today", "Date & Time", "Date & Time", function () {
        var d = new Date();
        ui.form("Date and Time", [{ k: "f", label: "Available formats", type: "pick", v: "d MMMM yyyy", opts: ["dd/MM/yyyy", "d MMMM yyyy", "dddd, d MMMM yyyy", "d-MMM-yy"].map(function (x) { return [x, dateText(d, x)]; }) }, { k: "a", label: "Update automatically", type: "tick" }], function (v) { if (v.a) { put('DATE \\@ "' + v.f + '"'); } else { env.edit(env.sel.a, env.sel.b, dateText(d, v.f), ""); env.say("The date is normal text. It will not change."); } });
      });
      bars.appendChild(pr);
    }
    if (MORE.moreTools) { MORE.moreTools.forEach(function (f) { f(env, me, ui, bars, B); }); }

    var oldShow = res.show, oldClosed = res.closed, set = false;
    res.show = function () {
      var j = env.jobs, start = env.cfg.jobs;
      if (start && !Object.keys(j).length) { Object.assign(j, startJobs(env.cfg)); }   // the page starts with a list that is linked already
      oldShow();
      if (!set && env.desk && env.desk.parentNode) { set = true; env.desk.parentNode.insertBefore(pv, env.desk.nextSibling); env.app.insertBefore(tabs, env.ribbon); }
      if (view) { return; }
      showTabs();
    };
    res.closed = function () { oldClosed(); ui.closed(); };
    me.show = show; me.reset = stop;
    return res;
  };
  var oldSave = MORE.save;
  MORE.save = function (env, as) {   // with the merged document in front, Save As saves that one
    var me = ENVS.filter(function (e) { return e.env === env; })[0];
    if (!me || !me.merged || !me.merged()) { oldSave(env, as); return; }
    var g = env.jobs.merged, ui = MORE.kit(env, {}), fs = env.cfg.save.folders || ["Documents"];
    ui.form("Save As", [{ k: "name", label: "File name", type: "text", v: g.saved ? g.saved.name : "Letters1", wide: true }, { k: "folder", label: "Folder", type: "pick", v: g.saved ? g.saved.folder : fs[0], opts: fs.map(function (x) { return [x, x]; }) }], function (v) {
      g.saved = { name: v.name.trim().replace(/\.docx$/i, ""), folder: v.folder };
      env.changed();
      me.show();
      env.say("The finished letters are saved as " + g.saved.name + ".docx in " + v.folder + ".");
    }, { ok: "Save", check: function (v) { return K.badName(v.name); } });
  };

  /* ---------- 6. Checks ---------- */

  function low(t) { return String(t).replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/[\u2013\u2014]/g, "-").replace(/\u00a0/g, " "); }
  function whoIs(list, row, key) { return plainValue(list.r[row][list.f.map(fieldKey).indexOf(fieldKey(key || "First_Name"))]); }
  function keyOf(list, c) { return c.key || (list.f.map(fieldKey).indexOf("first_name") >= 0 ? "First_Name" : list.f[0]); }
  function made(paras, ex, c) { var j = ex.jobs || {}; if (!j.list) { return { bad: "is not linked to a list yet" }; } var m = merge(paras, j); return { m: m, list: j.list, key: keyOf(j.list, c) }; }
  MORE.merge = merge; MORE.people = people; MORE.runCode = function (code, c) { return run(read(code).p || [], c); }; MORE.badCode = badCode; MORE.readCode = read; MORE.fieldOf = isField; MORE.fieldLook = look; MORE.filled = filled; MORE.kindOf = kindOf; MORE.shown = shown; MORE.codeText = codeText; MORE.fieldKey = fieldKey; MORE.dateText = dateText;
  MORE.sign = sign;
  function allCodes(paras) { return W.pictures(paras).filter(function (x) { return x.pic.name === "fd"; }).map(function (x) { return x.pic.alt; }); }
  var norm = function (t) { return squash(low(t)).replace(/\s*([{}<>=]+)\s*/g, "$1").toLowerCase(); };

  MORE.checks.linked = function (c, paras, ex) { var j = ex.jobs || {}; return !j.src ? "is not linked to a list yet" : j.src !== c.is ? "is linked to " + j.src : ""; };
  /* The people who get a letter. "is": [first names, or the field "key"]. "order": true also looks at the order */
  MORE.checks.who = function (c, paras, ex) {
    var x = made(paras, ex, c), got, want = c.is, more, less;
    if (x.bad) { return x.bad; }
    got = (x.m.each.length ? x.m.each : []).map(function (d) { return whoIs(x.list, d.row, x.key); });
    more = got.filter(function (n) { return want.indexOf(n) < 0; })[0]; less = want.filter(function (n) { return got.indexOf(n) < 0; })[0];
    if (more !== undefined) { return "makes a letter for " + (more || "somebody with no name"); }
    if (less !== undefined) { return "makes no letter for " + less; }
    if (got.length !== want.length) { return "makes " + got.length + " letters"; }
    if (c.order) { var k = got.map(function (n, i) { return n === want[i]; }).indexOf(false); if (k >= 0) { return "has " + got[k] + " in place " + (k + 1); } }
    return "";
  };
  /* The finished letter of one person ("for"). "has" and "lacks": texts, letter by letter, with their spaces. "\n" is a new line */
  MORE.checks.letter = function (c, paras, ex) {
    var x = made(paras, ex, c), d, t, bad = "";
    if (x.bad) { return x.bad; }
    d = x.m.each.filter(function (q) { return whoIs(x.list, q.row, x.key) === c["for"]; })[0];
    if (!d) { return "makes no letter for " + c["for"]; }
    t = low(wordsOf(d));
    (c.has || []).some(function (w) {
      if (t.indexOf(low(w)) >= 0) { return false; }
      var say2 = w.replace(/\n/g, " / "), tight = low(w).replace(/\s/g, "");
      bad = t.replace(/\s/g, "").indexOf(tight) >= 0 ? "has \u201c" + say2 + "\u201d with the wrong spaces or lines" : t.toLowerCase().indexOf(low(w).toLowerCase()) >= 0 ? "has \u201c" + say2 + "\u201d with the wrong capital letters" : "does not have \u201c" + say2 + "\u201d";
      return true;
    });
    if (!bad) { (c.lacks || []).some(function (w) { if (t.indexOf(low(w)) < 0) { return false; } bad = "has \u201c" + w.replace(/\n/g, " / ") + "\u201d"; return true; }); }
    return bad;
  };
  // No letter has two spaces together, a space before a comma or a full stop, two empty lines, or an error
  MORE.checks.neat = function (c, paras, ex) {
    var x = made(paras, ex, c), bad = "";
    if (x.bad) { return x.bad; }
    if (!x.m.each.length) { return "makes no letters"; }
    x.m.each.some(function (d) { var t = wordsOf(d), n = whoIs(x.list, d.row, x.key); bad = /Error!|!Syntax/.test(t) ? "has an error message" : /\S  +\S/.test(t) ? "has two spaces together" : / [,.!?]/.test(t) ? "has a space before a comma or a full stop" : /\n[ ]*\n[ ]*\n/.test(t) ? "has two empty lines together" : ""; if (bad) { bad += ": see the letter for " + (n || "record " + (d.no + 1)); } return !!bad; });
    return bad;
  };
  // A field with these pieces in its code, such as ["SKIPIF", "Town"]. "count": how many of them. "none": true, there is no such field
  MORE.checks.code = function (c, paras) {
    var n = allCodes(paras).filter(function (x) { return c.has.every(function (w) { return norm(x).indexOf(norm(w)) >= 0; }); }).length;
    if (c.none) { return n ? "still has it" : ""; }
    if (c.under) { var i = paras.map(function (p) { return p.t.indexOf(c.under) === 0; }).indexOf(true) + 1, q = i && paras[i]; return n && q && q.t.indexOf(W.PIC) >= 0 && norm(allCodes([q])[0] || "").indexOf(norm(c.has[0])) >= 0 ? "" : n ? "has it in another place" : "does not have it yet"; }
    return "count" in c ? n === c.count ? "" : "has " + n + " of them" : n ? "" : "does not have it yet";
  };
  // The list. "fields": the exact names, in order. "rows": how many. "at": [[value of the key field, field, value]]
  MORE.checks.list_is = function (c, paras, ex) {
    var l = ex.jobs && ex.jobs.list, bad = "";
    if (!l) { return "is not there yet"; }
    if (c.fields) { c.fields.some(function (f, k) { if (l.f[k] === f) { return false; } bad = l.f[k] === undefined ? "has no field " + f : "has the field name " + l.f[k] + " in place " + (k + 1); return true; }); if (!bad && l.f.length > c.fields.length) { bad = "has " + l.f.length + " fields"; } }
    if (!bad && "rows" in c && l.r.length !== c.rows) { bad = "has " + l.r.length + (l.r.length === 1 ? " record" : " records"); }
    if (!bad) { (c.at || []).some(function (q) { var key = keyOf(l, c), row = l.r.map(function (r, k) { return k; }).filter(function (k) { return whoIs(l, k, key) === q[0]; })[0], v; if (row === undefined) { bad = "has no record for " + q[0]; return true; } v = l.r[row][l.f.map(fieldKey).indexOf(fieldKey(q[1]))]; if (v === undefined || plainValue(v) !== plainValue(q[2])) { bad = "has \u201c" + plainValue(v) + "\u201d as the " + q[1] + " of " + q[0]; return true; } return false; }); }
    return bad;
  };
  // Finish & Merge was used, and nothing has changed since. "name" and "folder": the finished letters are saved
  MORE.checks.merged = function (c, paras, ex) {
    var j = ex.jobs || {}, g = j.merged;
    if (!g) { return "are not made yet"; }
    if (g.sign !== sign(paras, j)) { return "are old: you changed the letter or the list after the merge"; }
    if (g.from !== undefined && !c.part) { return "are only a part of the list"; }
    if (!c.name) { return ""; }
    if (!g.saved) { return "are not saved yet"; }
    if (g.saved.name !== c.name) { return "are saved as " + g.saved.name + (g.saved.name.toLowerCase() === c.name.toLowerCase() ? " (look at the capital letters)" : ""); }
    return c.folder && g.saved.folder !== c.folder ? "are in the folder " + g.saved.folder : "";
  };
  MORE.checks.kind = function (c, paras, ex) { var k = ex.jobs && ex.jobs.kind || "letters"; return k === c.is ? "" : "makes " + (k === "directory" ? "a directory" : k); };
  // Recipients were chosen with a tool: "filter", "sort" or "off" (the tick boxes)
  MORE.checks.recip = function (c, paras, ex) { var r = ex.jobs && ex.jobs.rec || {}; return r[c.is] && r[c.is].length ? "" : { filter: "has no filter yet", sort: "is not sorted yet", off: "still has every tick" }[c.is]; };
  MORE.checks.seen = function (c, paras, ex) { var s = ex.jobs && ex.jobs.seen || []; return s.length >= c.is ? "" : s.length ? "were not all looked at: " + s.length + " of " + c.is : "were not looked at yet"; };

  var oldFinished = MORE.finished;
  MORE.finished = function (d) {   // the sign of a merge is worked out from the finished page
    var f = oldFinished(d);
    if (f.jobs.merged && !f.jobs.merged.sign) { f.jobs.merged = Object.assign({ answers: {} }, f.jobs.merged, { sign: sign(f.paras, f.jobs) }); }
    return f;
  };

  /* ---------- 7. Labels, and objects from Excel (Section 5) ----------
     "tools": "kinds" (Start Mail Merge), "labels" (Update Labels), "newlabel" (New Label: the learner's own size), "xl" (Paste from Excel, with "xl": {"file", "what", "cells": [[...]], "then": [[...]], "chart": true})
     jobs.label: {name, h, w (cm), a, d (how many across and down)}. A sheet of labels is a table with one cell for each label. jobs.xl: 1 when the workbook has changed */

  var LABELS = [["CL-23", 5, 8, 2, 3], ["CL-24", 4, 8, 2, 4], ["CL-34", 4, 5.2, 3, 4]];   // name, height, width, across, down
  function sheetOf(l) {   // the empty sheet: every label but the first one starts with Next Record
    var t = W.newTable(l.a, l.d), k = Math.min(1, 15.6 / (l.w * l.a));
    t.head = false;
    t.w = t.w.map(function () { return Math.round(l.w * k * 10) / 10; });
    t.cells.forEach(function (x) { var o = W.readPara("ls:1 sa:0"); o.rh = Math.round(l.h * k * 10) / 10; x.p.f = K.writePara(o); x.sh = "none"; if (x.r || x.c) { setText(x.p, W.PIC, [look("NEXT", "")]); } });
    return W.tableParas(t).concat([{ t: "", k: false }]);
  }
  function setText(p, t, ls) { var m = K.pack(ls); p.t = t; delete p.m; if (m) { p.m = m; } }
  function updated(paras) {   // Update Labels: the first label goes into all the others, after Next Record
    var next = K.copy(paras), first = next[0], t = first.t, ls = W.unpack(first);
    if (!first.c) { return null; }
    next.forEach(function (p, n) { if (n && p.c) { setText(p, W.PIC + t, [look("NEXT", "")].concat(ls)); var a = W.readPara(first.f), b = W.readPara(p.f); a.rh = b.rh; p.f = K.writePara(a); } });
    return next;
  }
  MORE.sheetOf = sheetOf; MORE.updated = updated;
  function setPage(env, next, said) { env.swapKeep(K.withStyles(next, env.paras.styles)); env.sel = { a: 0, b: 0 }; env.draw(); env.showSel(); env.say(said); }
  function useLabel(env, l) {
    env.jobs.kind = "labels"; env.jobs.label = l; delete env.jobs.merged;
    setPage(env, sheetOf(l), "The page is a sheet of labels now: " + l.a + " across and " + l.d + " down. Click in the first label.");
    env.changed();
  }
  MORE.labelBox = function (env) {
    if (env.focused()) { env.readSel(); }
    var ui = MORE.kit(env, {}), now = env.jobs.label;
    ui.form("Label Options", [{ k: "p", label: "Product number", type: "pick", v: LABELS[0][0], opts: LABELS.map(function (x) { return [x[0], x[0] + ": " + x[3] + " across, " + x[4] + " down, " + x[2] + " \u00d7 " + x[1] + " cm"]; }) }], function (v) {
      var x = LABELS.filter(function (q) { return q[0] === v.p; })[0];
      useLabel(env, { name: x[0], h: x[1], w: x[2], a: x[3], d: x[4] });
    }, { note: (now ? "Your labels now: " + now.name + ". " : "") + "Word empties the page before it makes the sheet." });
    if (!env.has("newlabel")) { return; }
    env.toolButton(env.toolBox.querySelector(".wd-savebox-buttons"), "New Label...", false, function () {
      ui.form("Label Details", [{ k: "n", label: "Label name", type: "text", v: "" }, { k: "h", label: "Label height", type: "num", v: 3, unit: "cm" }, { k: "w", label: "Label width", type: "num", v: 6, unit: "cm" }, { k: "a", label: "Number across", type: "num", v: 2, min: 1, max: 6 }, { k: "d", label: "Number down", type: "num", v: 3, min: 1, max: 12 }, { k: "g", label: "Page size", type: "pick", v: "A4", opts: [["A4", "A4 (21 \u00d7 29.7 cm)"]] }], function (v) {
        useLabel(env, { name: v.n.trim(), h: v.h, w: v.w, a: Math.round(v.a), d: Math.round(v.d) });
      }, { check: function (v) { return !v.n.trim() ? "Type a name for the label." : !(v.h >= 1) || !(v.w >= 1) ? "A label is at least 1 cm high and 1 cm wide." : !(v.a >= 1) || !(v.d >= 1) || v.a > 6 || v.d > 12 ? "Look at the number across and down." : v.w * v.a > 21 ? "These labels are wider than the page: " + v.a + " \u00d7 " + v.w + " cm." : v.h * v.d > 29.7 ? "These labels are higher than the page: " + v.d + " \u00d7 " + v.h + " cm." : ""; } });
    });
  };
  MORE.labelTools = function (env, me, row) {
    me.ui.button(row, "uplabels", "Update Labels", "Update Labels: copy the first label to all the others", function () {
      if (env.jobs.kind !== "labels") { env.say("This works only with labels. Click Start Mail Merge > Labels first.", true); return; }
      me.stop();
      var next = updated(env.paras);
      if (!next || !next[0].t.trim()) { env.say("The first label is empty. Put the fields in it first.", true); return; }
      setPage(env, next, "Every label has the fields of the first one now. The others start with \u00abNext Record\u00bb.");
      env.changed();
    });
  };
  function cellsOf(o, env) { var x = env && env.cfg.xl; return x ? kindOf(o.alt) === "LINK" && env.jobs.xl ? x.then : x.cells : null; }
  var oldHtml = MORE.fieldHtml;
  MORE.fieldHtml = function (o, now, env) {
    if (!/^(LINK|EMBED)$/.test(kindOf(o.alt))) { return oldHtml ? oldHtml(o, now, env) : ""; }
    var c = cellsOf(o, env), kind = kindOf(o.alt) === "LINK" ? "Linked" : "Embedded", top, body;
    if (!c) { return ""; }
    if (/Chart/.test(o.alt)) {
      top = Math.max.apply(null, c.slice(1).map(function (r) { return Number(r[1]); }));
      body = '<svg viewBox="0 0 ' + (c.length - 1) * 70 + ' 130" aria-hidden="true">' + c.slice(1).map(function (r, k) { var h = Math.round(80 * r[1] / top); return '<rect x="' + (k * 70 + 15) + '" y="' + (105 - h) + '" width="40" height="' + h + '" fill="#185abd"/><text x="' + (k * 70 + 35) + '" y="' + (98 - h) + '" text-anchor="middle" font-size="15">' + esc(r[1]) + '</text><text x="' + (k * 70 + 35) + '" y="123" text-anchor="middle" font-size="15">' + esc(r[0]) + "</text>"; }).join("") + "</svg>";
    } else { body = '<span class="wd-xlgrid" style="grid-template-columns:repeat(' + c[0].length + ',auto)">' + c.map(function (r, k) { return r.map(function (v) { return "<span" + (k ? "" : ' class="is-head"') + ">" + esc(v) + "</span>"; }).join(""); }).join("") + "</span>"; }
    return '<span class="wd-xl' + (/Chart/.test(o.alt) ? " is-chart" : "") + '" data-pic="fd" contenteditable="false" role="img" aria-label="' + kind + " " + (/Chart/.test(o.alt) ? "chart: " : "table: ") + esc(c.map(function (r) { return r.join(" "); }).join(", ")) + '">' + body + "</span>";
  };
  MORE.moreTools = (MORE.moreTools || []).concat([function (env, me, ui, bars) {
    var x = env.cfg.xl;
    if (!env.has("xl") || !x) { return; }
    var row = ui.group("Excel"), kind = x.chart ? "Excel.Chart.8" : "Excel.Sheet.12";
    ui.menu(row, "xlpaste", "Paste from Excel", "Paste from Excel: " + x.what, function () {
      return [["Embed Workbook: " + x.what, "EMBED " + kind, "is embedded: it is a part of your document now."], ["Link Data: " + x.what, "LINK " + kind + ' "' + x.file + '"', "is linked: it shows what is in " + x.file + "."]].map(function (q) { return { label: q[0], go: function () { me.put(q[1], x.what + " " + q[2]); } }; });
    });
    ui.button(row, "xledit", "Change the workbook", "Change " + x.file + " in Excel, then update the links", function () {
      me.stop();
      env.jobs.xl = env.jobs.xl ? 0 : 1;
      env.changed(); env.draw(); env.showSel();
      env.say(env.jobs.xl ? x.file + " has new numbers, and Word has updated its links. Look which objects changed." : x.file + " has its old numbers again.");
    });
    bars.appendChild(row);
  }]);

  // The label size. "is": {name, h, w, a, d}
  MORE.checks.label = function (c, paras, ex) {
    var l = ex.jobs && ex.jobs.kind === "labels" && ex.jobs.label, N = { name: "name", h: "label height", w: "label width", a: "number across", d: "number down" }, bad = "";
    if (!l) { return "is not a sheet of labels yet"; }
    Object.keys(c.is).some(function (k) { if (l[k] === c.is[k]) { return false; } bad = "has the " + N[k] + " " + l[k]; return true; });
    return bad;
  };
  // The whole finished merge, for labels, a directory and Next Record. "has": texts in this order, letter by letter. "lacks". "count": [text, how often]. "docs": how many sheets or letters
  MORE.checks.result = function (c, paras, ex) {
    var x = made(paras, ex, c), t, at = 0, bad = "";
    if (x.bad) { return x.bad; }
    t = low(x.m.docs.map(wordsOf).join("\n"));
    (c.has || []).some(function (w) {
      var i = t.indexOf(low(w), at);
      if (i >= 0) { at = i + w.length; return false; }
      var q = "\u201c" + w.replace(/\n/g, " / ") + "\u201d";
      bad = t.indexOf(low(w)) >= 0 ? "has " + q + " in the wrong place" : t.replace(/\s/g, "").indexOf(low(w).replace(/\s/g, "")) >= 0 ? "has " + q + " with the wrong spaces or lines" : "does not have " + q;
      return true;
    });
    if (!bad) { (c.lacks || []).some(function (w) { if (t.indexOf(low(w)) < 0) { return false; } bad = "has \u201c" + w.replace(/\n/g, " / ") + "\u201d"; return true; }); }
    if (!bad && c.count) { var n = t.split(low(c.count[0])).length - 1; if (n !== c.count[1]) { bad = "has \u201c" + c.count[0] + "\u201d " + (n === 1 ? "once" : n + " times"); } }
    if (!bad && c.docs && x.m.docs.length !== c.docs) { bad = "has " + x.m.docs.length + (x.m.docs.length === 1 ? " page" : " pages"); }
    if (!bad && /Error!|!Syntax/.test(t)) { bad = "has an error message"; }
    return bad;
  };

  /* ---------- 8. Long documents (Section 6) ----------
     "tools" (on a page with "flow"): "multi" (Multilevel List), "xref" (Cross-reference, Update Field), "notes" (footnotes and endnotes), "toc" (Table of Contents, Update Table), "hfopts" (with "hf": Different First Page, Different
     Odd & Even Pages), "numfmt" (with "hf": Format Page Numbers).
     A paragraph format can have: hn (the heading has a number; it is in the style too), rf:3 (the hidden bookmark of a cross-reference), tl:2d (on the title of the contents list: how many levels, and d dots, n none or l line)
     and pn:i_1 (on a section break: number format, and the number to start at). "page" can have df and h1, f1 (first page), oe and h2, f2 (even pages) and pn (the last section).
     A cross-reference is a field with its result behind the code: "p:fd;1;0.1;line;0,0,0,0;REF%20_Ref3%20%5Cr%20%5Ch;%3D2.1". A note is a field too: NOTE foot 1 "text" */

  var oldStart = MORE.paraStart, oldReadP = MORE.readPara, oldWriteP = MORE.writePara, oldSetup = MORE.readSetup, MOREF = { rf: /^\d+$/, tl: /^[1-3][dnl]$/, pn: /^[1iIaA]_\d*$/ };
  MORE.paraStart = function (o) { oldStart(o); o.hn = false; };
  MORE.readPara = function (o, k, v, x) {
    if (x === "hn") { o.hn = true; return true; }
    if (MOREF[k]) { if (MOREF[k].test(v)) { o[k] = v; } return true; }
    return oldReadP(o, k, v, x);
  };
  MORE.writePara = function (o, out) { oldWriteP(o, out); if (o.hn) { out.push("hn"); } Object.keys(MOREF).forEach(function (k) { if (o[k]) { out.push(k + ":" + o[k]); } }); };
  MORE.readSetup = function (g, x) {
    g = oldSetup(g, x);
    if (!g.flow) { return g; }
    var line = function (v) { return [String((Array.isArray(v) ? v[0] : v) || "").replace(/[\n\f\u000b\ufffc]/g, " ").slice(0, 240), "left"]; };
    [["df", "1"], ["oe", "2"]].forEach(function (q) { if (x[q[0]] || x["h" + q[1]] || x["f" + q[1]]) { g[q[0]] = !!x[q[0]]; g["h" + q[1]] = line(x["h" + q[1]]); g["f" + q[1]] = line(x["f" + q[1]]); } });
    if (MOREF.pn.test(x.pn || "")) { g.pn = x.pn; }
    return g;
  };
  function fieldsIn(paras) { return W.pictures(paras).filter(function (x) { return x.pic.name === "fd"; }); }
  function resultOf(o) { return o.x ? decodeURIComponent(o.x).slice(1) : null; }
  function rlook(code, result, l, w) { return W.changeLook(l || "", { pic: ["fd", w || Math.max(0.5, Math.min(16, Math.round(result.length * 2.1) / 10)), 0.1, "line", "0,0,0,0", encodeURIComponent(code), encodeURIComponent("=" + result)].join(";") }); }
  MORE.rlook = rlook; MORE.resultOf = resultOf;
  KINDS.PAGEREF = 1;

  // Numbered headings
  function headNos(paras) {
    var n = [0, 0, 0];
    return paras.map(function (p) {
      var m = /(?:^| )st:h([1-3])(?: |$)/.exec(p.f || ""), v;
      if (!m || !/(^| )hn( |$)/.test(p.f) || !K.words(p.t)) { return ""; }
      v = m[1] - 1;
      n[v]++;
      for (var k = v + 1; k < 3; k++) { n[k] = 0; }
      return n.slice(0, v + 1).join(".");
    });
  }
  MORE.headNo = function (paras, i) { var x = headNos(paras)[i]; return x ? x + " " : ""; };
  MORE.moreMarks = function (paras, list) { headNos(paras).forEach(function (x, i) { if (x) { list[i] = x; } }); return list; };
  function numbered(paras, on) {
    ["h1", "h2", "h3"].forEach(function (k) { var d = K.styleDef(paras, k), q = { l: d.l, f: W.changePara(d.f, { hn: on }) }; if (d.base) { q.base = d.base; } paras = W.changeStyle(paras, k, q); });
    paras.styled = true;
    return paras;
  }
  MORE.numbered = numbered;

  // Page numbers
  function romanOf(n) { var out = ""; [[100, "c"], [90, "xc"], [50, "l"], [40, "xl"], [10, "x"], [9, "ix"], [5, "v"], [4, "iv"], [1, "i"]].forEach(function (x) { while (n >= x[0]) { out += x[1]; n -= x[0]; } }); return out; }
  function numLabel(n, f) { return f === "i" ? romanOf(n) : f === "I" ? romanOf(n).toUpperCase() : f === "a" || f === "A" ? String.fromCharCode((f === "a" ? 96 : 64) + Math.max(1, Math.min(26, n))) : n; }
  function pnOf(paras, s) { return ((s.end ? W.readPara(paras[s.to].f).pn : W.setupOf(paras).pn) || "1_").split("_"); }
  function pageNos(paras, l) {   // the number of every page: [{n, label, k: its section}]
    var n = 0;
    return Array.apply(null, Array(l.n)).map(function (x, p) { var k = l.first[p], f = pnOf(paras, l.secs[k]); n = (!p || l.first[p - 1] !== k) && f[1] !== "" ? Number(f[1]) : n + 1; return { n: n, label: numLabel(n, f[0]), k: k }; });
  }
  MORE.pageLabel = function (paras, p) { if (!W.setupOf(paras).flow) { return p + 1; } var x = pageNos(paras, MORE.layout(paras))[p]; return x ? x.label : p + 1; };
  function setPn(paras, k, v) {   // the number format of section k
    var s = MORE.sections(paras)[k], out = K.copy(paras);
    if (s.end) { var o = W.readPara(out[s.to].f); if (v === "1_") { delete o.pn; } else { o.pn = v; } out[s.to].f = K.writePara(o); return out; }
    return W.setPage(out, function (g) { if (v === "1_") { delete g.pn; } else { g.pn = v; } });
  }

  // Headers and footers for the first page and for even pages
  function partOf(g, no, p) { return g.df && !p ? "1" : g.oe && no.n % 2 === 0 ? "2" : ""; }
  MORE.hfFor = function (paras, l, g, p) { var no = pageNos(paras, l)[p] || { n: p + 1, label: p + 1 }, x = partOf(g, no, p); return { h: g["h" + x], f: g["f" + x], label: no.label }; };
  MORE.hfSlot = function (paras, p, on) { var g = W.setupOf(paras); return on + partOf(g, pageNos(paras, MORE.layout(paras))[p] || { n: p + 1 }, p); };
  MORE.hfName = function (env, hf) { var g = W.setupOf(env.paras), x = MORE.hfSlot(env.paras, hf.k, hf.on).slice(1); return "The " + (x === "1" ? "first page " : x === "2" ? "even page " : g.oe ? "odd page " : "") + (hf.on === "h" ? "header" : "footer"); };
  MORE.numMore = function (env, hf, ui, back) {
    if (!env.has("numfmt")) { return []; }
    return [{ label: "Format Page Numbers...", stay: true, go: function () {
      var l = MORE.layout(env.paras), k = l.first[hf.k], f = pnOf(env.paras, l.secs[k]), on = hf.on, page = hf.k;
      ui.form("Page Number Format" + (l.secs.length > 1 ? ": section " + (k + 1) : ""), [{ k: "f", label: "Number format", type: "pick", v: f[0], opts: [["1", "1, 2, 3, ..."], ["i", "i, ii, iii, ..."], ["I", "I, II, III, ..."], ["a", "a, b, c, ..."]] }, { k: "w", label: "Page numbering", type: "pick", v: f[1] === "" ? "go" : "at", opts: [["go", "Continue from previous section"], ["at", "Start at"]] },
        { k: "n", label: "Start at", type: "num", v: f[1] === "" ? 1 : Number(f[1]), min: 0, max: 99, step: 1 }], function (v) {
        var next = setPn(env.paras, k, v.f + "_" + (v.w === "at" ? Math.round(v.n) : ""));
        next.styled = true;
        env.swapKeep(next);
        back(on, page);
        env.say("The page numbers of " + (l.secs.length > 1 ? "section " + (k + 1) : "the document") + " have changed.");
      });
    } }];
  };
  MORE.PAGE_TOOLS.push(function (env, ui, bar, o) {
    if (!env.has("hfopts")) { return; }
    var B = {}, flip = function (name, key, label) {
      B[key] = ui.button(o.hfRow, name, label, label, function () {
        var hf = o.hf, on = hf.on, k = hf.k, now = !W.setupOf(env.paras)[key], n = key === "df" ? "1" : "2";
        o.set(function (g) { g[key] = now; g["h" + n] = g["h" + n] || ["", "left"]; g["f" + n] = g["f" + n] || ["", "left"]; }, "");
        o.edithf(on, k);
        env.say(label + " is " + (now ? "on. " + MORE.hfName(env, o.hf) + " is in front of you." : "off."));
      });
    };
    flip("dfirst", "df", "Different First Page");
    flip("doddeven", "oe", "Different Odd & Even Pages");
    [["prevhf", "Previous", -1], ["nexthf", "Next", 1]].forEach(function (x) { ui.button(o.hfRow, x[0], x[1], x[1] + " header or footer", function () { var hf = o.hf, k = hf.k + x[2]; if (k < 0 || k >= MORE.layout(env.paras).n) { env.say("There is no " + (x[2] < 0 ? "page before" : "next page") + "."); return; } o.edithf(hf.on, k); env.say(MORE.hfName(env, o.hf) + ", page " + (k + 1) + "."); }); });
    env.hfOpts = function () { var g = W.setupOf(env.paras); Object.keys(B).forEach(function (k) { B[k].setAttribute("aria-pressed", g[k] ? "true" : "false"); }); };
    env.hfOpts();
  });

  // Footnotes and endnotes
  function noteOf(code) { var m = /^NOTE (foot|end) (\d+) "([^]*)"$/.exec(code); return m ? { kind: m[1], id: Number(m[2]), t: m[3] } : null; }
  function notesOf(paras) {   // every note, with its number: [{kind, id, t, no, i, o, pos}]
    var n = { foot: 0, end: 0 };
    return fieldsIn(paras).map(function (x) { var q = noteOf(x.pic.alt); if (!q) { return null; } n[q.kind]++; q.no = q.kind === "foot" ? String(n.foot) : romanOf(n.end); q.i = x.i; q.o = x.o; q.pos = x.pos; return q; }).filter(Boolean);
  }
  MORE.noteCm = function (pic, width) { var q = pic.name === "fd" && noteOf(pic.alt); return q && q.kind === "foot" ? 0.2 + 0.45 * Math.ceil((q.t.length + 3) * 0.185 / Math.max(4, width)) : 0; };
  function noteLook(q, l) { return W.changeLook(l || "", { pic: ["fd", 0.2, 0.1, "line", "0,0,0,0", encodeURIComponent("NOTE " + q.kind + " " + q.id + ' "' + q.t.replace(/"/g, "\u2019\u2019") + '"')].join(";") }); }
  MORE.noteLook = noteLook;
  var fieldPic = MORE.picHtml;
  MORE.picHtml = function (o) {
    var q = o.name === "fd" && noteOf(o.alt), me;
    if (!q) { return fieldPic(o); }
    me = NOW ? notesOf(NOW.env.paras).filter(function (x) { return x.id === q.id && x.kind === q.kind; })[0] : null;
    me = me ? me.no : "1";
    return '<span class="wd-fd wd-note" data-pic="fd" contenteditable="false" role="img" aria-label="' + (q.kind === "foot" ? "Footnote " : "Endnote ") + me + ": " + esc(q.t) + '" data-t="' + me + '"></span>';
  };
  MORE.sheetMore = function (env, sheet, p, o) {
    var list = notesOf(env.paras), geo = o.s.geo, mine, ends, put = function (l, css, name) {
      var d = el("div", "wd-notes");
      d.style.cssText = css + ";left:" + geo.left * o.S + "px;right:" + geo.m[3] * o.S + "px";
      d.setAttribute("data-kind", name);
      l.forEach(function (q) { var x = el("p"); x.appendChild(el("sup", null, q.no)); x.appendChild(DOCU.createTextNode(" " + q.t)); d.appendChild(x); });
      sheet.appendChild(d);
    };
    if (env.hfOpts && !p) { env.hfOpts(); }
    if (!list.length) { return; }
    mine = list.filter(function (q) { return q.kind === "foot" && pageOfNote(o.l, q) === p; });
    if (mine.length) { put(mine, "bottom:" + geo.m[1] * o.S + "px", "foot"); }
    ends = list.filter(function (q) { return q.kind === "end"; });
    if (o.last && ends.length) { put(ends, "top:" + (Math.max.apply(null, Array.prototype.map.call(o.page.children, function (x) { return x.offsetTop + x.offsetHeight; })) - o.s.top + 8) + "px", "end"); }
  };
  var DOCU = typeof document !== "undefined" ? document : null;
  function pageOfNote(l, q) { var f = l.frags.filter(function (x) { return !x.cells && x.i === q.i && x.u && x.u.lines[x.a].a <= q.o && q.o < x.u.lines[x.b - 1].b; })[0]; return f ? f.page : l.of[q.i]; }
  function noteBox(env, ui, kind, was) {
    var name = kind === "foot" ? "Footnote" : "Endnote";
    ui.form(was ? name + " " + was.no : "Insert " + name, [{ k: "t", label: "Text of the note", type: "text", v: was ? was.t : "", wide: true }], function (v) {
      var list = notesOf(env.paras), q = { kind: kind, id: was ? was.id : list.reduce(function (m, x) { return Math.max(m, x.id); }, 0) + 1, t: v.t.trim() }, a = was ? was.pos : env.sel.b, f = K.find(env.paras, a);
      if (!was && env.paras[f.i].c) { env.say("On our page, a note cannot be in a table.", true); return; }
      if (!env.change(a, was ? a + 1 : a, W.PIC, "", [noteLook(q, W.changeLook(was ? W.unpack(env.paras[f.i])[f.o] : env.lookHere() || "", { pic: "" }))])) { return; }
      env.sel = { a: a + 1, b: a + 1 };
      env.draw(); env.showSel();
      q = notesOf(env.paras).filter(function (x) { return x.id === q.id; })[0];
      env.say(name + " " + q.no + (was ? " has changed." : " is there. Its text is " + (kind === "foot" ? "at the foot of the page." : "at the end of the document.")));
    }, { check: function (v) { return v.t.trim() ? "" : "Type the text of the note."; }, note: was ? "To delete the note, delete its number in the text." : "In Word, you type the note at the " + (kind === "foot" ? "foot of the page." : "end of the document.") });
  }
  var oldClick = MORE.fieldClick;
  MORE.fieldClick = function (env, me, x, ui) {
    var q = noteOf(x.pic.alt), n;
    if (q) { n = notesOf(env.paras).filter(function (y) { return y.pos === x.pos; })[0]; if (env.has("notes")) { noteBox(env, ui, n.kind, n); } else { env.say((n.kind === "foot" ? "Footnote " : "Endnote ") + n.no + ": " + n.t); } return true; }
    return oldClick ? oldClick(env, me, x, ui) : false;
  };

  // Cross-references. The result stays old until Update Field
  function refTo(code) { var m = /^(REF|PAGEREF) _Ref(\d+)( \\r)?/.exec(code); return m ? { page: m[1] === "PAGEREF", id: m[2], num: !!m[3] } : null; }
  function refTarget(paras, q) { return paras.map(function (p) { return (" " + (p.f || "") + " ").indexOf(" rf:" + q.id + " ") >= 0; }).indexOf(true); }
  function captionLabel(p) { var m = /^\S+ \d+/.exec(p.t); return m ? m[0] : p.t; }
  function refNow(paras, code) {   // what the field shows after Update Field
    var q = refTo(code), i = refTarget(paras, q);
    if (i < 0) { return q.page ? "Error! Bookmark not defined." : "Error! Reference source not found."; }
    if (q.page) { return String(MORE.pageLabel(paras, W.pagesOf(paras).of[i])); }
    return q.num ? headNos(paras)[i] || "0" : K.isCaption(paras[i]) ? captionLabel(paras[i]) : K.words(paras[i].t);
  }
  function updateRefs(paras, test) {   // -> {paras, n: how many results have changed}
    var out = K.copy(paras), n = 0, seen = 0;
    fieldsIn(paras).forEach(function (x) {
      if (!refTo(x.pic.alt) || test && !test(x.pos)) { return; }
      var now = refNow(paras, x.pic.alt), ls = W.unpack(out[x.i]);
      seen++;
      if (now === resultOf(x.pic)) { return; }
      n++;
      ls[x.o] = rlook(x.pic.alt, now, W.changeLook(ls[x.o], { pic: "" }));
      out[x.i].m = K.pack(ls);
    });
    return { paras: out, n: n, seen: seen };
  }
  MORE.refNow = refNow; MORE.updateRefs = updateRefs; MORE.notesOf = notesOf; MORE.headNos = headNos;
  var refHtml = MORE.fieldHtml;
  MORE.fieldHtml = function (o, now, env) {
    if (!refTo(o.alt)) { return refHtml ? refHtml(o, now, env) : ""; }
    var t = resultOf(o) || "";
    return '<span class="wd-fd wd-ref' + (/^Error!/.test(t) ? " is-bad" : "") + '" data-pic="fd" contenteditable="false" role="img" aria-label="Cross-reference: ' + esc(t) + '" data-t="' + esc(t) + '"></span>';
  };
  function refUpdate(env, all) {
    var s = env.sel, whole = all || s.b - s.a >= env.text().length, r = updateRefs(env.paras, whole ? null : function (pos) { return s.a === s.b ? pos === s.a || pos === s.a - 1 : pos >= s.a && pos < s.b; });
    if (!r.seen) { env.say(whole ? "There is no cross-reference on the page yet." : "Click a cross-reference first, then update it. Update All does all of them.", true); return; }
    env.swapKeep(r.paras); env.draw(); env.showSel();
    env.say(r.n ? r.n + (r.n === 1 ? " cross-reference has" : " cross-references have") + " a new result." : "Nothing had to change.");
  }
  function refBox(env, ui) {
    var heads = [], figs = [], nos = headNos(env.paras);
    env.paras.forEach(function (p, i) { var m = /^h([1-3])$/.exec(W.styleOf(p)); if (m && K.words(p.t)) { heads.push([String(i), (nos[i] ? nos[i] + " " : "") + K.words(p.t)]); } else if (K.isCaption(p)) { figs.push([String(i), K.short(p.t)]); } });
    if (!heads.length && !figs.length) { env.say("There is no heading or caption to refer to.", true); return; }
    var HOW = { head: [["text", "Heading text"], ["num", "Heading number"], ["page", "Page number"]], fig: [["text", "Only label and number"], ["page", "Page number"]] };
    var fillIn = function (sel, opts) { sel.textContent = ""; opts.forEach(function (x) { var q = el("option", null, x[1]); q.value = x[0]; sel.appendChild(q); }); };
    ui.form("Cross-reference", [{ k: "t", label: "Reference type", type: "pick", v: heads.length ? "head" : "fig", opts: (heads.length ? [["head", "Heading"]] : []).concat(figs.length ? [["fig", "Figure"]] : []), change: function (g) { fillIn(g.h, HOW[g.t.value]); fillIn(g.i, g.t.value === "head" ? heads : figs); } },
      { k: "h", label: "Insert reference to", type: "pick", v: "text", opts: HOW[heads.length ? "head" : "fig"] }, { k: "i", label: "For which one", type: "pick", v: (heads[0] || figs[0])[0], opts: heads.length ? heads : figs }], function (v) {
      var next = K.copy(env.paras), i = Number(v.i), o = W.readPara(next[i].f), a = env.sel.a, code, res;
      if (!o.rf) { o.rf = String(next.reduce(function (m, p) { return Math.max(m, Number(W.readPara(p.f).rf) || 0); }, 0) + 1); next[i].f = K.writePara(o); }
      code = (v.h === "page" ? "PAGEREF" : "REF") + " _Ref" + o.rf + (v.h === "num" ? " \\r" : "") + " \\h";
      res = refNow(next, code);
      var put = W.replace(next, a, env.sel.b, W.PIC, [rlook(code, res, W.changeLook(env.lookHere() || "", { pic: "" }))]);
      if (!put) { env.say("That text is locked.", true); return; }
      env.swapKeep(put);
      env.sel = { a: a + 1, b: a + 1 };
      env.draw(); env.showSel();
      env.say("The cross-reference says \u201c" + res + "\u201d.");
    }, { ok: "Insert" });
  }

  // The contents list
  MORE.tocKeep = function (p) { var t = W.styleOf(p) === "toct" && W.readPara(p.f).tl; return t ? " tl:" + t : ""; };
  function tocSet(paras) { var p = paras.filter(function (q) { return W.styleOf(q) === "toct"; })[0], t = p && W.readPara(p.f).tl || "3d"; return { levels: Number(t.charAt(0)), leader: t.charAt(1), at: p ? paras.indexOf(p) : -1 }; }
  MORE.tocWant = function (paras, list) { var n = tocSet(paras).levels; return list.filter(function (h) { return h.level <= n; }); };
  function tocMake(paras, at, n, tl) { var out = K.copy(paras); out.splice(at, n, K.para({ t: "Contents", f: "st:toct" + (tl && tl !== "3d" ? " tl:" + tl : "") })); return W.buildToc(out, at, 1); }
  MORE.tocMake = tocMake;
  function tocSpan(paras) { var at = tocSet(paras).at, n = 0; while (at >= 0 && paras[at + n] && W.isToc(paras[at + n])) { n++; } return { at: at, n: n }; }
  function tocPut(env, tl) {
    var s = tocSpan(env.paras), f = K.find(env.paras, env.sel.a), p = env.paras[f.i], empty = !p.t && !p.c;
    if (s.at < 0 && p.c) { env.say("Click outside the table first.", true); return; }
    var at = s.at >= 0 ? s.at : f.i + (f.o && !empty ? 1 : 0), next = tocMake(env.paras, at, s.at >= 0 ? s.n : empty ? 1 : 0, tl), pos;
    env.swapKeep(next);
    pos = K.placeOfPara(env.paras, at);
    env.sel = { a: pos, b: pos };
    env.draw(); env.showSel();
    env.say(W.headings(env.paras).length ? "Word made the list from your headings." : "The list is empty, because no text has a heading style yet.");
  }

  MORE.PAGE_TOOLS.push(function (env, ui, bar) {
    if (env.has("multi")) {
      var m = ui.group("Paragraph");
      ui.menu(m, "multi", "Multilevel List", "Multilevel List", function () { return [["1 Heading 1, 1.1 Heading 2, 1.1.1 Heading 3", true], ["None", false]].map(function (x) { return { label: x[0], go: function () { env.say(env.swapKeep(numbered(env.paras, x[1])) ? x[1] ? "Every heading has a number now. Word counts for you." : "The headings have no numbers any more." : "It was like that already."); env.showSel(); } }; }); });
      bar.appendChild(m);
    }
    if (!["toc", "xref", "notes"].some(env.has)) { return; }
    var r = ui.group("References");
    if (env.has("toc")) {
      ui.menu(r, "tocm", "Table of Contents", "Table of Contents", function () {
        return [{ label: "Automatic Table 1", go: function () { tocPut(env, "3d"); } }, { label: "Custom Table of Contents...", stay: true, go: function () {
          var t = tocSet(env.paras);
          ui.form("Table of Contents", [{ k: "l", label: "Tab leader", type: "pick", v: t.leader, opts: [["d", "......."], ["l", "_______"], ["n", "(none)"]] }, { k: "n", label: "Show levels", type: "num", v: t.levels, min: 1, max: 3, step: 1 }], function (v) { tocPut(env, Math.round(v.n) + v.l); });
        } }];
      });
      ui.button(r, "tocup2", "Update Table", "Update Table", function () {
        if (tocSet(env.paras).at < 0) { env.say("There is no contents list yet. Click Table of Contents first.", true); return; }
        ui.form("Update Table of Contents", [{ k: "w", label: "What to update", type: "pick", v: "num", opts: [["num", "Update page numbers only"], ["all", "Update entire table"]] }], function (v) {
          var s = tocSpan(env.paras), did = env.swapKeep(v.w === "all" ? W.buildToc(env.paras, s.at, s.n) : W.tocNumbers(env.paras));
          env.draw(); env.showSel();
          env.say(!did ? "Nothing in the list had to change." : v.w === "all" ? "The list matches your headings and pages again." : "The page numbers are right again. The words in the list did not change.");
        });
      });
    }
    if (env.has("notes")) { [["foot", "Insert Footnote"], ["end", "Insert Endnote"]].forEach(function (x) { ui.button(r, "note" + x[0], x[1], x[1], function () { if (env.focused()) { env.readSel(); } noteBox(env, ui, x[0], null); }); }); }
    if (env.has("xref")) {
      ui.button(r, "xref", "Cross-reference", "Cross-reference", function () { if (env.focused()) { env.readSel(); } refBox(env, ui); });
      ui.button(r, "refup", "Update Field", "Update Field (F9)", function () { if (env.focused()) { env.readSel(); } refUpdate(env, false); });
      ui.button(r, "refall", "Update All", "Update all the fields (Ctrl + A, then F9)", function () { refUpdate(env, true); });
      env.mount.addEventListener("keydown", function (e) { if (e.key === "F9" && !e.altKey && env.page.contains(e.target)) { e.preventDefault(); env.readSel(); refUpdate(env, false); } });
    }
    bar.appendChild(r);
  });

  function starts(paras, w) { return paras.map(function (p) { return !W.isToc(p) && K.loose(p.t).indexOf(K.loose(w)) === 0; }).indexOf(true); }
  function q2(t) { return "\u201c" + K.short(t) + "\u201d"; }
  // The headings of the document. "is": [[level, words]]
  MORE.checks.outline = function (c, paras) {
    var got = [], bad = "";
    paras.forEach(function (p) { var m = /^h([1-3])$/.exec(W.styleOf(p)); if (m && K.words(p.t)) { got.push([Number(m[1]), K.words(p.t)]); } });
    c.is.some(function (x, k) {
      var g = got[k], i = starts(paras, x[1]);
      if (g && g[0] === x[0] && K.loose(g[1]) === K.loose(x[1])) { return false; }
      bad = i < 0 ? "does not have " + q2(x[1]) : !/^h[1-3]$/.test(W.styleOf(paras[i])) ? "has " + q2(x[1]) + " without a heading style" : W.styleOf(paras[i]) !== "h" + x[0] ? "has " + q2(x[1]) + " as " + W.STYLES[W.styleOf(paras[i])].name : "has " + (g ? q2(g[1]) + " where " + q2(x[1]) + " should be" : q2(x[1]) + " in another place");
      return true;
    });
    return bad || (got.length > c.is.length ? "has too many headings: " + q2(got.filter(function (g) { return !c.is.some(function (x) { return K.loose(x[1]) === K.loose(g[1]); }); }).concat(got)[0][1]) : "");
  };
  // The numbers of headings: {"Safety": "2.1"}. "" is no number
  MORE.checks.numbers = function (c, paras) { var n = headNos(paras), bad = ""; Object.keys(c.is).some(function (w) { var i = starts(paras, w); if (i >= 0 && n[i] === c.is[w]) { return false; } bad = i < 0 ? "does not have " + q2(w) : n[i] ? "has the number " + n[i] + " for " + q2(w) : "has no number for " + q2(w); return true; }); return bad; };
  // A cross-reference in the paragraph that starts with "at" (words before the field), to the paragraph that starts with "to". "what": text, num or page. Its result is up to date
  MORE.checks.xref = function (c, paras) {
    var i = starts(paras, c.at), t = starts(paras, c.to), list, one, q, k;
    if (i < 0) { return "is missing: " + q2(c.at) + " is not on the page"; }
    list = fieldsIn(paras).filter(function (x) { return x.i === i && refTo(x.pic.alt); });
    if (!list.length) { return "has no cross-reference yet"; }
    one = list.filter(function (x) { q = refTo(x.pic.alt); return refTarget(paras, q) === t && (q.page ? "page" : q.num ? "num" : "text") === c.what; })[0];
    if (!one) {
      q = refTo(list[0].pic.alt); k = refTarget(paras, q);
      return k < 0 ? "has a cross-reference to something that is gone" : k !== t ? "has a cross-reference to " + q2(paras[k].t) : "has a cross-reference to the " + (q.page ? "page number" : q.num ? "heading number" : "words") + ", not to the " + { page: "page number", num: "heading number", text: "words" }[c.what];
    }
    k = refNow(paras, one.pic.alt);
    return resultOf(one.pic) === k ? "" : "still says " + q2(resultOf(one.pic)) + ", but it should be " + q2(k) + " now";
  };
  MORE.checks.refs_fresh = function (c, paras) { var bad = ""; fieldsIn(paras).some(function (x) { if (!refTo(x.pic.alt)) { return false; } var k = refNow(paras, x.pic.alt); if (/^Error/.test(k)) { bad = "has a cross-reference to something that is gone"; } else if (k !== resultOf(x.pic)) { bad = "has an old cross-reference: " + q2(resultOf(x.pic)) + " should be " + q2(k); } return !!bad; }); return bad; };
  // A note. "what": foot or end. "after": the words right before its number. "has": words of its text. "count": how many notes of this kind
  MORE.checks.note = function (c, paras) {
    var l = notesOf(paras).filter(function (q) { return q.kind === c.what; }), name = c.what === "foot" ? "footnote" : "endnote", one, before;
    if ("count" in c) { return l.length === c.count ? "" : "has " + l.length + " " + name + (l.length === 1 ? "" : "s"); }
    if (!l.length) { return "has no " + name + " yet"; }
    before = function (q) { return paras[q.i].t.slice(0, q.o).split(W.PIC).join(""); };
    one = l.filter(function (q) { return K.loose(q.t).indexOf(K.loose(c.has)) >= 0; })[0];
    if (!one) { return "has no " + name + " that says " + q2(c.has); }
    return before(one).slice(-c.after.length) === c.after ? "" : "has the number of this " + name + " after " + q2(before(one).slice(-24).replace(/^\S*\s/, ""));
  };
  MORE.checks.toc_is = function (c, paras) { var t = tocSet(paras); return t.at < 0 ? "is not there yet" : "levels" in c && t.levels !== c.levels ? "shows " + t.levels + (t.levels === 1 ? " level" : " levels") : c.leader && t.leader !== c.leader ? "has " + { d: "dots", l: "a line", n: "nothing" }[t.leader] + " between the words and the numbers" : ""; };
  // The header or footer ("on") of the "first" or the "even" pages, as in header_part
  MORE.checks.hf_page = function (c, paras) {
    var g = W.setupOf(paras), n = c.page === "first" ? "1" : "2";
    if (!g[n === "1" ? "df" : "oe"]) { return "has the same header and footer on " + (n === "1" ? "the first page" : "odd and even pages"); }
    var out = W.setPage(K.copy(paras), function (x) { x.h = g["h" + n]; x.f = g["f" + n]; }), bad = "", parts = MORE.hfParts(g[(c.on === "header" ? "h" : "f") + n][0]);
    if (c.empty) { return parts.join("").trim() ? "has " + q2(parts.join(" ").trim()) + " in the " + c.on + " of the " + c.page + " page" : ""; }
    bad = MORE.checks.header_part({ on: c.on, is: c.is }, out);
    return bad ? bad + " of the " + (c.page === "first" ? "first page" : "even pages") : "";
  };
  // The page numbers that the pages show: {"Contents": "i", "Introduction": "1"}: words at the start of a paragraph on that page
  MORE.checks.page_label = function (c, paras) { var l = MORE.layout(paras), no = pageNos(paras, l), bad = ""; Object.keys(c.is).some(function (w) { var i = -1, x; paras.forEach(function (p, k) { if (i < 0 && K.loose(p.t).indexOf(K.loose(w)) === 0 && (!W.isToc(p) || W.styleOf(p) === "toct")) { i = k; } }); x = i < 0 ? "" : String(no[l.of[i]].label); if (x === c.is[w]) { return false; } bad = i < 0 ? "does not have " + q2(w) : "has the number " + x + " on the page with " + q2(w); return true; }); return bad; };

  /* ---------- 9. Work on a document together (Section 7) ----------
     "tools": "comments", "track" (Track Changes and the four views), "accept" (Accept, Reject, Previous, Next), "lock" (Lock Tracking)
     A letter that was added has ti:Mina in its look (who added it), a deleted one has td:Mina, and a letter with a comment has cm:2 (the number of the comment).
     jobs: cm {2: {by, t, re: [{by, t}], done}}, track ("all", "mine" or ""), view ("all", "simple", "none", "orig"), views (the ones that were used), lock (the password). The learner is "You" */

  var ME = "You", oldReadL = MORE.readLook, oldWriteL = MORE.writeLook, MARKS = ["ti", "td", "cm"], VIEWS = [["simple", "Simple Markup"], ["all", "All Markup"], ["none", "No Markup"], ["orig", "Original"]];
  MORE.readLook = function (o, x) { var m = /^(ti|td|cm):(\w+)$/.exec(x); if (m) { o[m[1]] = m[2]; } else { oldReadL(o, x); } };
  MORE.writeLook = function (o, out) { oldWriteL(o, out); MARKS.forEach(function (k) { if (o[k]) { out.push(k + ":" + o[k]); } }); };
  function markOf(l, k) { var m = l && new RegExp("(?:^| )" + k + ":(\\w+)").exec(l); return m ? m[1] : ""; }
  function setP(p, t, ls) { p.t = t; delete p.m; var m = K.pack(ls); if (m) { p.m = m; } }
  // Every change of the text goes through here. -> {paras, at: the cursor}, {no: a message}, or null for the usual way
  MORE.tracked = function (env, a, b, put, looks, kind) {
    var stop = MORE.guard ? MORE.guard(env, a, b) : "";
    if (stop) { return { no: stop }; }
    if (!["comments", "track", "accept"].some(env.has)) { return null; }
    var paras = env.paras, on = !!env.jobs.track, f = K.find(paras, a), z = K.find(paras, b), ls = W.unpack(paras[f.i]), left = ls[f.o - 1], right = ls[f.o], side = left === undefined ? right === undefined ? K.styleDef(paras, W.styleOf(paras[f.i])).l : right : left;
    if (paras.slice(f.i, z.i + 1).some(function (p) { return p.k || p.c; })) { return null; }
    var fresh = { ti: on ? ME : "", td: "", pic: "" }, inside = markOf(left, "cm"), put2 = put.split("").map(function (c, n) { var l = looks ? looks[n] : side; return W.changeLook(l || "", Object.assign({ cm: !looks && inside && inside === markOf(right, "cm") ? inside : "" }, looks ? { ti: fresh.ti, td: "" } : fresh)); });
    if (!on) { var next = W.replace(paras, a, b, put, put2); return next ? { paras: next, at: a + put.length } : null; }
    var out = K.copy(paras), end = b;
    for (var i = f.i; i <= z.i; i++) {
      var from = i === f.i ? f.o : 0, to = i === z.i ? z.o : out[i].t.length, q = W.unpack(out[i]), t = "", m = [];
      out[i].t.split("").forEach(function (c, n) {
        if (n < from || n >= to) { t += c; m.push(q[n]); return; }
        if (markOf(q[n], "ti") === ME) { end--; return; }   // your own new text just goes
        t += c; m.push(markOf(q[n], "td") ? q[n] : W.changeLook(q[n], { td: ME }));
      });
      setP(out[i], t, m);
    }
    if (put) { out = W.replace(out, end, end, put, put2); }
    return { paras: out, at: put ? end + put.length : kind === "fwd" ? end : a };
  };
  function changesOf(paras) {   // [{a, b, kind: "ins" or "del", by, t}], in order
    var out = [], base = 0;
    paras.forEach(function (p) {
      W.unpack(p).forEach(function (l, n) {
        var d = markOf(l, "td"), by = d || markOf(l, "ti"), k = d ? "del" : "ins", x = out[out.length - 1];
        if (!by) { return; }
        if (x && x.b === base + n && x.kind === k && x.by === by && n) { x.b++; x.t += p.t.charAt(n); } else { out.push({ a: base + n, b: base + n + 1, kind: k, by: by, t: p.t.charAt(n) }); }
      });
      base += p.t.length + 1;
    });
    return out;
  }
  function decide(paras, ch, yes) {   // accept (yes) or reject one change
    var base = 0, out = [], gone = (ch.kind === "ins") !== yes;
    K.copy(paras).forEach(function (p) {
      var q = W.unpack(p), t = "", m = [], was = p.t;
      p.t.split("").forEach(function (c, n) { var at = base + n; if (at < ch.a || at >= ch.b) { t += c; m.push(q[n]); } else if (!gone) { t += c; m.push(W.changeLook(q[n], ch.kind === "ins" ? { ti: "" } : { td: "" })); } });
      base += p.t.length + 1;
      setP(p, t, m);
      if (!was || t || p.c) { out.push(p); }
    });
    return K.withStyles(out.length ? out : [K.para("")], paras.styles);
  }
  function decideAll(paras, yes) { changesOf(paras).reverse().forEach(function (c) { paras = decide(paras, c, yes); }); return paras; }
  function readAs(p, old) { return W.unpack(p).map(function (l, n) { return markOf(l, old ? "ti" : "td") ? "" : p.t.charAt(n); }).join(""); }   // a paragraph after all the changes, or before them (old)
  function commentsOf(paras, jobs) {   // [{id, a, b, on, d}], in order
    var out = [], base = 0;
    paras.forEach(function (p) {
      W.unpack(p).forEach(function (l, n) { var id = markOf(l, "cm"), x; if (!id || !(jobs.cm || {})[id]) { return; } x = out.filter(function (y) { return y.id === id; })[0]; if (x) { x.b = base + n + 1; x.on += p.t.charAt(n); } else { out.push({ id: id, a: base + n, b: base + n + 1, on: p.t.charAt(n), d: jobs.cm[id] }); } });
      base += p.t.length + 1;
    });
    return out;
  }
  MORE.changesOf = changesOf; MORE.decide = decide; MORE.decideAll = decideAll; MORE.commentsOf = commentsOf; MORE.readAs = readAs;

  var tools8 = MORE.tools, APPS = 0;
  MORE.tools = function (env) {
    var res = tools8(env), has = env.has;
    if (!["comments", "track", "accept"].some(has)) { return res; }
    var B = {}, ui = MORE.kit(env, B), bars = res.bar || el("div", "wd-exbars"), list = el("div", "wd-cmts"), css = el("style"), mark = "wd-rv-" + (++APPS), placed = false, row;
    res.bar = bars;
    list.setAttribute("role", "region");
    list.setAttribute("aria-label", "Comments");
    function jobs() { return env.jobs; }
    function pick(x) {   // shows a change or a comment on the page
      env.sel = { a: x.a, b: x.b };
      env.lastKind = "";
      if (env.touchy()) { env.page.blur(); env.setHits([{ a: x.a, b: x.b }], { a: x.a, b: x.b }); } else { env.page.focus({ preventScroll: true }); }
      env.draw(); env.showSel(); env.follow();
    }
    function tell(c) { return c.by + (c.kind === "ins" ? " added " : " deleted ") + q2(c.t.trim() || "a space") + "."; }
    function ready() { if (env.composing) { env.finish(); } if (env.focused()) { env.readSel(); } env.shutTool(false); env.setHits([], null); }
    function hereIn(l) { var s = env.sel; return l.filter(function (c) { return s.a === s.b ? c.a <= s.a && s.a < c.b : c.a < s.b && c.b > s.a; })[0] || null; }
    function step(l, d, none) {   // the next or the previous one, and round again
      ready();
      if (!l.length) { env.say(none, true); return null; }
      var now = hereIn(l), s = env.sel.a, x = d > 0 ? l.filter(function (c) { return now ? c.a > now.a : c.a >= s; })[0] || l[0] : l.filter(function (c) { return now ? c.a < now.a : c.a < s; }).pop() || l[l.length - 1];
      pick(x);
      return x;
    }

    if (has("comments")) {
      row = ui.group("Comments");
      ui.button(row, "newcm", "New Comment", "New Comment", function () {
        ready();
        var r = env.sel.a === env.sel.b ? env.reach() : { a: env.sel.a, b: env.sel.b }, l = commentsOf(env.paras, jobs());
        if (!r || r.a === r.b || !env.text().slice(r.a, r.b).trim()) { env.say("Select the words for your comment first.", true); return; }
        if (hereIn(l)) { env.say("There is a comment here already. Click Reply under it.", true); return; }
        ui.form("New comment on " + q2(env.text().slice(r.a, r.b)), [{ k: "t", label: "Start a conversation", type: "text", v: "", wide: true }], function (v) {
          var id = String(Object.keys(jobs().cm || {}).reduce(function (m, k) { return Math.max(m, Number(k)); }, 0) + 1);
          jobs().cm = jobs().cm || {};
          jobs().cm[id] = { by: ME, t: v.t.trim(), re: [], done: false };
          env.swapKeep(W.reshape(env.paras, r.a, r.b, function (x) { return W.changeLook(x, { cm: id }); }));
          env.draw(); env.showSel();
          env.say("Your comment is there. The text itself did not change.");
        }, { ok: "Post", check: function (v) { return v.t.trim() ? "" : "Type your comment."; } });
      });
      [["prevcm", "Previous Comment", -1], ["nextcm", "Next Comment", 1]].forEach(function (x) { ui.button(row, x[0], x[1], x[1], function () { var c = step(commentsOf(env.paras, jobs()), x[2], "There are no comments."); if (c) { env.say(c.d.by + ": " + c.d.t); } }); });
      bars.appendChild(row);
    }
    function locked() { if (!jobs().lock) { return false; } env.say("Tracking is locked. Unlock it with the password first: Track Changes > Lock Tracking.", true); return true; }
    function setTrack(v) { jobs().track = v; env.changed(); env.say(v ? "Track Changes is on" + (v === "mine" ? " for your own changes" : " for everyone") + ". Word marks what is added and deleted." : "Track Changes is off. The old changes stay until somebody accepts or rejects them."); }
    if (has("track") || has("accept")) {
      row = ui.group("Tracking");
      if (has("track")) {
        ui.menu(row, "track", "Track Changes", "Track Changes", function () {
          return [["all", "For Everyone"], ["mine", "Just Mine"]].map(function (x) { return { label: x[1], on: jobs().track === x[0], go: function () { if (locked()) { return; } setTrack(jobs().track === x[0] ? "" : x[0]); } }; }).concat(has("lock") ? [{ label: "Lock Tracking...", on: !!jobs().lock, stay: true, go: function () {
            if (jobs().lock) { ui.form("Unlock Tracking", [{ k: "p", label: "Password", type: "text", v: "" }], function () { jobs().lock = ""; env.changed(); env.say("Tracking is not locked any more."); }, { check: function (v) { return v.p === jobs().lock ? "" : "This password is not right."; } }); return; }
            ui.form("Lock Tracking", [{ k: "p", label: "Enter password", type: "text", v: "" }, { k: "r", label: "Reenter to confirm", type: "text", v: "" }], function (v) { jobs().lock = v.p; if (!jobs().track) { jobs().track = "all"; } env.changed(); env.say("Tracking is locked. Nobody can turn it off, accept or reject without the password."); }, { note: "This is for practice. Never use one of your real passwords here.", check: function (v) { return !v.p ? "Type a password. (Word lets you leave it empty.)" : v.p !== v.r ? "The two passwords are not the same." : ""; } });
          } }] : []);
        });
      }
      ui.menu(row, "view", "All Markup", "Display for Review", function () { return VIEWS.map(function (x) { return { label: x[1], on: (jobs().view || "all") === x[0], go: function () { jobs().view = x[0]; jobs().views = (jobs().views || []).filter(function (v) { return v !== x[0]; }).concat([x[0]]); env.changed(); env.say({ simple: "Simple Markup: the new text, and a red line beside each paragraph with a change.", all: "All Markup: you see everything that was added and deleted.", none: "No Markup: the document as it will be if you accept everything. The changes are still there.", orig: "Original: the document as it was before the changes." }[x[0]]); } }; }); });
      if (has("accept")) {
        [["accept", "Accept", true], ["reject", "Reject", false]].forEach(function (x) {
          var one = function (go) {
            if (locked()) { return; }
            ready();
            var l = changesOf(env.paras), c = hereIn(l), n;
            if (!l.length) { env.say("There are no changes in the document.", true); return; }
            if (!c) { c = step(l, 1, ""); env.say(tell(c) + " Click " + x[1] + " again for this one."); return; }
            env.swapKeep(decide(env.paras, c, x[2]));
            env.sel = { a: Math.min(c.a, env.text().length), b: Math.min(c.a, env.text().length) };
            l = changesOf(env.paras);
            n = l.filter(function (y) { return y.a >= c.a; })[0] || l[0];
            if (go && n) { pick(n); env.say((x[2] ? "Accepted. " : "Rejected. ") + "Next: " + tell(n)); } else { env.draw(); env.showSel(); env.say((x[2] ? "Accepted." : "Rejected.") + (l.length ? "" : " That was the last change.")); }
          };
          ui.menu(row, x[0], x[1], x[1], function () {
            var all = function (off) { if (locked()) { return; } var n = changesOf(env.paras).length; ready(); env.swapKeep(decideAll(env.paras, x[2])); if (off) { jobs().track = ""; } env.sel = { a: 0, b: 0 }; env.changed(); env.showSel(); env.say(n ? n + (n === 1 ? " change is " : " changes are ") + (x[2] ? "accepted" : "rejected") + "." + (off ? " Track Changes is off." : "") : "There are no changes in the document."); };
            return [{ label: x[1] + " and Move to Next", stay: true, go: function () { one(true); } }, { label: x[1] + " This Change", stay: true, go: function () { one(false); } }, { label: x[1] + " All Changes", stay: true, go: function () { all(false); } }, { label: x[1] + " All Changes and Stop Tracking", stay: true, go: function () { all(true); } }];
          });
        });
        [["prevch", "Previous Change", -1], ["nextch", "Next Change", 1]].forEach(function (x) { ui.button(row, x[0], x[1], x[1], function () { var c = step(changesOf(env.paras), x[2], "There are no changes in the document."); if (c) { env.say(tell(c)); } }); });
      }
      bars.appendChild(row);
    }

    function cards() {
      var l = commentsOf(env.paras, jobs()), done = [];
      list.textContent = "";
      list.hidden = !l.length;
      if (l.length) { list.appendChild(el("p", "wd-cmts-title", l.length + (l.length === 1 ? " comment" : " comments"))); }
      l.forEach(function (c) {
        var d = c.d, box = el("div", "wd-cmt" + (d.done ? " is-done" : "")), say = function (x, cls) { var p = el("p", cls); p.appendChild(el("strong", null, x.by + ": ")); p.appendChild(document.createTextNode(x.t)); return p; }, row2 = el("p", "wd-cmt-row"), go = el("button", "wd-cmt-on", q2(c.on.trim()));
        if (d.done) { done.push(c.id); }
        go.type = "button";
        go.title = "Show these words on the page";
        go.addEventListener("click", function () { ready(); pick(c); env.say("The comment belongs to these words."); });
        box.appendChild(go);
        if (d.done) { box.appendChild(el("span", "wd-cmt-tag", "Resolved")); }
        box.appendChild(say(d));
        d.re.forEach(function (r) { box.appendChild(say(r, "wd-cmt-re")); });
        if (has("comments")) {
          (d.done ? [["Reopen", function () { d.done = false; env.changed(); env.say("The comment is open again."); }]] : [["Reply", function () { ui.form("Reply to " + d.by, [{ k: "t", label: "Reply", type: "text", v: "", wide: true }], function (v) { d.re.push({ by: ME, t: v.t.trim() }); env.changed(); env.say("Your reply is under the comment."); }, { ok: "Post", check: function (v) { return v.t.trim() ? "" : "Type your reply."; } }); }],
            ["Resolve thread", function () { d.done = true; env.changed(); env.say("Resolved: the comment is gray now. It is still in the document."); }]]).concat([["Delete thread", function () { env.swapKeep(W.reshape(env.paras, c.a, c.b, function (x) { return markOf(x, "cm") === c.id ? W.changeLook(x, { cm: "" }) : x; })); env.draw(); env.say("The comment is deleted, with all its replies."); }]]).forEach(function (x) {
            var b = el("button", "wd-opt", x[0]);
            b.type = "button";
            b.setAttribute("aria-label", x[0] + ": " + d.t);
            b.addEventListener("click", x[1]);
            row2.appendChild(b);
          });
          box.appendChild(row2);
        }
        list.appendChild(box);
      });
      css.textContent = done.map(function (id) { return "." + mark + " .wd-page .wd-cm-" + id; }).join(",") + (done.length ? "{background:#e5e7eb;border-color:#9ca3af}" : "");
    }
    var show = res.show, closed = res.closed, seen = "";
    res.show = function () {
      if (env.cfg.jobs && !Object.keys(jobs()).length) { Object.assign(jobs(), JSON.parse(JSON.stringify(env.cfg.jobs))); }
      show();
      if (!placed && env.desk && env.desk.parentNode) { placed = true; env.desk.parentNode.insertBefore(list, env.desk.nextSibling); env.app.appendChild(css); env.app.classList.add(mark, "wd-review"); }
      if (!placed) { return; }
      var v = jobs().view || "all", now = JSON.stringify([jobs().cm || 0, commentsOf(env.paras, jobs()).map(function (c) { return [c.id, c.on, c.a]; })]);
      env.app.setAttribute("data-view", v);
      if (B.view) { B.view.firstChild.textContent = VIEWS.filter(function (x) { return x[0] === v; })[0][1]; }
      if (B.track) { B.track.firstChild.textContent = "Track Changes: " + (jobs().lock ? "Locked" : jobs().track ? "On" : "Off"); B.track.classList.toggle("is-on", !!jobs().track); }
      if (now !== seen) { seen = now; cards(); }
    };
    res.closed = function () { closed(); ui.closed(); };
    return res;
  };

  // A comment on the words "on". "by": who wrote it. "has": words in it. "reply": words in a reply of the learner. "done": true or false. "gone": it is deleted. "count": how many comments there are
  MORE.checks.comment = function (c, paras, ex) {
    var l = commentsOf(paras, ex.jobs || {}), on = K.loose(c.on || ""), one;
    if ("count" in c) { return l.length === c.count ? "" : "has " + l.length + (l.length === 1 ? " comment" : " comments"); }
    one = l.filter(function (x) { return K.loose(x.on).indexOf(on) >= 0 && (!c.by || x.d.by === c.by); })[0];
    if (c.gone) { return one ? "still has the comment on " + q2(one.on) : ""; }
    if (!one) { return "has no comment " + (c.by === ME ? "of yours " : "") + "on " + q2(c.on); }
    if (c.has && K.loose(one.d.t).indexOf(K.loose(c.has)) < 0) { return "has the comment " + q2(one.d.t) + " on " + q2(c.on); }
    if (c.reply && !one.d.re.some(function (r) { return r.by === ME && K.loose(r.t).indexOf(K.loose(c.reply)) >= 0; })) { return one.d.re.some(function (r) { return r.by === ME; }) ? "has another reply under the comment on " + q2(c.on) : "has no reply of yours under the comment on " + q2(c.on); }
    if ("done" in c && !!one.d.done !== c.done) { return c.done ? "has the comment on " + q2(c.on) + ", but it is still open" : "has the comment on " + q2(c.on) + ", but it is resolved already"; }
    return "";
  };
  // Nothing is left: "changes" and "comments"
  MORE.checks.clean = function (c, paras, ex) { var n = changesOf(paras).length, m = commentsOf(paras, ex.jobs || {}).length; return c.changes && n ? "still has " + n + (n === 1 ? " change" : " changes") + " to accept or reject" : c.comments && m ? "still has " + m + (m === 1 ? " comment" : " comments") : ""; };
  // How the document reads after all the changes ("has", "lacks"), or before them ("was"), letter by letter
  MORE.checks.reads = function (c, paras) {
    var now = low(paras.map(function (p) { return readAs(p); }).join("\n")), was = low(paras.map(function (p) { return readAs(p, true); }).join("\n")), bad = "";
    (c.has || []).some(function (w) { if (now.indexOf(low(w)) >= 0) { return false; } bad = now.replace(/\s/g, "").indexOf(low(w).replace(/\s/g, "")) >= 0 ? "has " + q2(w) + " with the wrong spaces" : "does not say " + q2(w); return true; });
    if (!bad) { (c.lacks || []).some(function (w) { if (now.indexOf(low(w)) < 0) { return false; } bad = "still says " + q2(w); return true; }); }
    if (!bad) { (c.was || []).some(function (w) { if (was.indexOf(low(w)) >= 0) { return false; } bad = "does not show the old words " + q2(w) + " any more, so the change was not tracked"; return true; }); }
    return bad;
  };
  // A tracked change. "what": ins or del, "t": its words, "by": who made it. "gone": it is not there any more
  MORE.checks.change = function (c, paras) {
    var one = changesOf(paras).filter(function (x) { return x.kind === c.what && x.by === (c.by || ME) && K.loose(x.t).indexOf(K.loose(c.t)) >= 0; })[0];
    return c.gone ? one ? "still has the change " + q2(one.t) : "" : one ? "" : K.loose(paras.map(function (p) { return readAs(p); }).join(" ")).indexOf(K.loose(c.t)) >= 0 === (c.what === "ins") ? "has " + (c.what === "ins" ? q2(c.t) : "no " + q2(c.t) + " any more") + ", but Track Changes was off" : c.what === "ins" ? "does not have " + q2(c.t) + " yet" : "still has " + q2(c.t);
  };
  MORE.checks.tracking = function (c, paras, ex) { var j = ex.jobs || {}, now = j.lock ? "locked" : j.track ? "on" : "off"; return now !== c.is && !(c.is === "on" && now === "locked") ? "has Track Changes " + now : c.who && j.track !== c.who ? "tracks " + (j.track === "mine" ? "only your changes" : "the changes of everyone") : c.password && j.lock !== c.password ? "is locked with another password" : ""; };
  MORE.checks.viewed = function (c, paras, ex) { var v = ex.jobs && ex.jobs.views || [], no = c.is.filter(function (x) { return v.indexOf(x) < 0; })[0]; return no ? "was not looked at in " + VIEWS.filter(function (x) { return x[0] === no; })[0][1] : c.now && ex.jobs.view !== c.now ? "is shown in another view" : ""; };

  /* ---------- 10. Templates and forms (Section 8) ----------
     "tools": "template" (New from a template, Open a template, and the file type .dotx in Save As), "cc" (answers in a form can be filled in), "dev" (with "cc": the controls of the Developer tab), "protect" (Restrict Editing)
     "templates": {"NOTICE": {"paras", "styles"}}   the templates that are there from the start
     jobs: tpls {name: {paras, styles, folder}} (saved by the learner), from (the template of this document), prot {k: forms, read, comments or tracked, pw}
     A control is a field with its answer behind the code, as in part 8: CC text "Name", CC date "Day" "dd/MM/yyyy", CC drop "Boat" "Gull|Heron", CC check "Member" */

  var TPL_FOLDER = "Custom Office Templates";
  function plainParas(paras) { return JSON.parse(JSON.stringify(paras.map(function (p) { var q = { t: p.t }; ["m", "f", "c"].forEach(function (k) { if (p[k]) { q[k] = p[k]; } }); return q; }))); }
  MORE.typesFor = function (env, types) { return env.has("template") ? Object.assign({ docx: types.docx, dotx: "Word Template (*.dotx)" }, types) : types; };
  MORE.typeChange = function (g) { if (g.type.value === "dotx" && Array.prototype.some.call(g.folder.options, function (o) { return o.value === TPL_FOLDER; })) { g.folder.value = TPL_FOLDER; } };   // Word goes to this folder by itself
  MORE.onSaved = function (env) {
    var s = env.saved;
    if (!env.has("template") || !s || s.type !== "dotx") { return; }
    env.jobs.tpls = env.jobs.tpls || {};
    env.jobs.tpls[s.name] = { paras: plainParas(env.paras), styles: env.paras.styles || null, folder: s.folder };
  };
  function templates(env) { return Object.assign({}, env.cfg.templates || {}, env.jobs.tpls || {}); }
  var tools9 = MORE.tools;
  MORE.tools = function (env) {
    var res = tools9(env);
    if (!env.has("template")) { return res; }
    var B = {}, ui = MORE.kit(env, B), bars = res.bar || el("div", "wd-exbars"), row = ui.group("File"), closed = res.closed, show = res.show;
    res.bar = bars;
    function load(t) {
      var next = W.startParas({ paras: t.paras, styles: t.styles || undefined, page: env.cfg.page });
      next.styled = true;
      env.sel = { a: 0, b: 0 };
      env.swapKeep(next);
      env.sel = { a: 0, b: 0 };
      env.draw(); env.changed();
    }
    ui.menu(row, "newtpl", "New", "New document from a template", function () {
      return Object.keys(templates(env)).map(function (n) { return { label: "Personal: " + n, go: function () { env.saved = null; env.jobs.from = n; delete env.jobs.opened; load(templates(env)[n]); env.say("This is a new document. It is a copy of the template " + n + ", and it has no name yet."); } }; }).concat(Object.keys(templates(env)).length ? [] : [{ label: "No templates yet. Save one first.", go: function () {} }]);
    });
    ui.menu(row, "opentpl", "Open", "Open a template to change it", function () {
      return Object.keys(templates(env)).map(function (n) { return { label: TPL_FOLDER + ": " + n + ".dotx", go: function () { var t = templates(env)[n]; env.jobs.from = ""; env.saved = { name: n, folder: t.folder || TPL_FOLDER, type: "dotx", text: "" }; load(t); env.saved.text = MORE.stamp(env.paras); env.changed(); env.say("This is the template itself. What you change here is in every new document."); } }; });
    });
    bars.insertBefore(row, bars.firstChild);
    res.closed = function () { closed(); ui.closed(); };
    res.show = function () { if (env.cfg.jobs && !Object.keys(env.jobs).length) { Object.assign(env.jobs, JSON.parse(JSON.stringify(env.cfg.jobs))); } show(); };
    return res;
  };

  // Form controls
  KINDS.CC = 1;
  var CC = { text: ["Plain Text", "Click or tap here to enter text."], date: ["Date Picker", "Click or tap to enter a date."], drop: ["Drop-Down List", "Choose an item."], check: ["Check Box", ""] };
  function ccOf(code) { var m = /^CC (\w+) "([^"]*)"(?: "([^"]*)")?(?: "([^"]*)")?$/.exec(squash(code)); return m && CC[m[1]] ? { k: m[1], title: m[2], more: m[3] || "", set: m[4] || "" } : null; }   // set: js/word-expert.js
  function ccCode(q) { return "CC " + q.k + ' "' + q.title.replace(/"/g, "\u2019\u2019") + '"' + (q.more || q.set ? ' "' + (q.more || "").replace(/"/g, "\u2019\u2019") + '"' : "") + (q.set ? ' "' + q.set + '"' : ""); }
  function ccHint(q) { return MORE.ccPrompt && MORE.ccPrompt(q) || CC[q.k][1]; }
  function ccLook(q, val, l) { var t = q.k === "check" ? "X" : val || ccHint(q); return val ? rlook(ccCode(q), val, l, Math.max(0.5, Math.min(12, Math.round(t.length * 2.1) / 10))) : W.changeLook(l || "", { pic: ["fd", Math.max(0.5, Math.min(12, Math.round(t.length * 2.1) / 10)), 0.1, "line", "0,0,0,0", encodeURIComponent(ccCode(q))].join(";") }); }
  function ccsOf(paras) { return fieldsIn(paras).map(function (x) { var q = ccOf(x.pic.alt); if (!q) { return null; } q.i = x.i; q.pos = x.pos; q.o = x.o; q.val = resultOf(x.pic) || ""; return q; }).filter(Boolean); }
  MORE.ccLook = ccLook; MORE.ccsOf = ccsOf;
  var ccPic = MORE.picHtml;
  MORE.picHtml = function (o) {
    var q = o.name === "fd" && ccOf(o.alt), v = q && (resultOf(o) || ""), t;
    if (!q) { return ccPic(o); }
    t = q.k === "check" ? v ? "\u2612" : "\u2610"   : v || ccHint(q);
    return '<span class="wd-fd wd-cc' + (v || q.k === "check" ? "" : " is-empty") + (q.k === "check" ? " is-check" : "") + '" data-pic="fd" contenteditable="false" role="img" title="' + esc(q.title || CC[q.k][0]) + '" aria-label="' + esc((q.title || CC[q.k][0]) + ": " + (q.k === "check" ? v ? "ticked" : "not ticked" : t)) + '" data-t="' + esc(t) + '"></span>';
  };
  function ccSet(env, q, now, val, said) {   // changes the control at q.pos
    var next = K.copy(env.paras), ls = W.unpack(next[q.i]);
    ls[q.o] = ccLook(now, val, W.changeLook(ls[q.o], { pic: "" }));
    next[q.i].m = K.pack(ls);
    env.swapKeep(next);
    env.sel = { a: q.pos + 1, b: q.pos + 1 };
    env.draw();
    env.say(said);
  }
  var PROT = { forms: "Filling in forms", tracked: "Tracked changes", comments: "Comments", read: "No changes (Read only)" };
  MORE.CC = CC; MORE.ccSet = ccSet; MORE.PROT = PROT;
  MORE.guard = function (env) { var p = env.jobs.prot; return !p || !env.has("protect") && !env.has("cc") ? "" : p.k === "forms" ? "The form is protected. Only the answers can change: click one to fill it in." : "This document is protected: " + PROT[p.k] + "."; };
  var ccClick = MORE.fieldClick;
  MORE.fieldClick = function (env, me, x, ui) {
    var q = ccOf(x.pic.alt), p = env.jobs.prot;
    if (!q) { return ccClick(env, me, x, ui); }
    q = ccsOf(env.paras).filter(function (y) { return y.pos === x.pos; })[0];
    if (p && p.k !== "forms") { env.say(MORE.guard(env), true); return true; }
    var name = q.title || CC[q.k][0];
    if (MORE.ccMore && MORE.ccMore(env, q, name, ui, ccSet)) { return true; }
    if (q.k === "check") { ccSet(env, q, q, q.val ? "" : "1", name + (q.val ? ": not ticked." : ": ticked.")); return true; }
    if (q.k === "text") { ui.form(name, [{ k: "v", label: "Your answer", type: "text", v: q.val, wide: true }], function (v) { ccSet(env, q, q, v.v.trim(), v.v.trim() ? name + ": " + v.v.trim() : name + " is empty."); }); }
    if (q.k === "drop") { ui.form(name, [{ k: "v", label: "Choose an item", type: "pick", v: q.val, opts: [["", "Choose an item."]].concat(q.more.split("|").filter(Boolean).map(function (w) { return [w, w]; })) }], function (v) { ccSet(env, q, q, v.v, v.v ? name + ": " + v.v : name + " is empty."); }); }
    if (q.k === "date") {
      var g = ui.form(name, [{ k: "v", label: "Date", type: "text", v: "" }], function (v) { var t = v.v ? dateText(dateOf(v.v), q.more || "dd/MM/yyyy") : ""; ccSet(env, q, q, t, t ? name + ": " + t : name + " is empty."); });
      g.v.type = "date";
    }
    return true;
  };
  MORE.moreTools = (MORE.moreTools || []).concat([function (env, me, ui, bars, B) {
    if (!env.has("cc")) { return; }
    if (env.has("dev")) {
      var row = ui.group("Controls");
      Object.keys(CC).forEach(function (k) { ui.button(row, "cc" + k, CC[k][0], CC[k][0] + " Content Control", function () { me.put(ccCode({ k: k, title: "", more: k === "date" ? "dd/MM/yyyy" : "" }), "The control is on your page. Click Properties to give it a title" + (k === "drop" ? " and its items." : ".")); }); });
      ui.button(row, "ccprop", "Properties", "Content Control Properties", function () {
        if (MORE.guard(env)) { env.say(MORE.guard(env), true); return; }
        if (env.focused()) { env.readSel(); }
        var n = me.nearField(), q = ccsOf(env.paras).filter(function (y) { return y.pos === n; })[0], items;
        if (!q) { env.say("Click a control first, then click Properties.", true); return; }
        items = q.more.split("|");
        ui.form("Content Control Properties", [{ k: "t", label: "Title", type: "text", v: q.title }].concat(q.k === "drop" ? [0, 1, 2, 3, 4, 5].map(function (i) { return { k: "i" + i, label: "Item " + (i + 1), type: "text", v: items[i] || "", sub: i ? "" : "Drop-Down List Properties" }; }) : q.k === "date" ? [{ k: "d", label: "Display the date like this", type: "pick", v: q.more || "dd/MM/yyyy", opts: ["dd/MM/yyyy", "d MMMM yyyy", "dddd, d MMMM yyyy"].map(function (x) { return [x, dateText(new Date(2027, 5, 5), x)]; }) }] : []), function (v) {
          var now = { k: q.k, title: v.t.trim(), more: q.k === "drop" ? [0, 1, 2, 3, 4, 5].map(function (i) { return v["i" + i].trim().replace(/\|/g, "/"); }).filter(Boolean).join("|") : q.k === "date" ? v.d : "" };
          ccSet(env, q, now, q.k === "drop" && now.more.split("|").indexOf(q.val) < 0 ? "" : q.val, "The properties of " + (now.title || "the control") + " are set.");
        });
      });
      bars.appendChild(row);
    }
    if (env.has("protect")) {
      var pr = ui.group("Protect");
      ui.button(pr, "protect", "Restrict Editing", "Restrict Editing", function () {
        var p = env.jobs.prot;
        if (p) {
          var off = function () { env.jobs.prot = null; env.changed(); env.say("The protection is off. You can change everything again."); };
          if (!p.pw) { env.shutTool(false); off(); return; }
          ui.form("Unprotect Document", [{ k: "p", label: "Password", type: "text", v: "" }], off, { check: function (v) { return v.p === p.pw ? "" : "This password is not right."; } });
          return;
        }
        ui.form("Restrict Editing", [{ k: "k", label: "Allow only this type of editing", type: "pick", v: "read", opts: ["tracked", "comments", "forms", "read"].map(function (k) { return [k, PROT[k]]; }) }, { k: "p", label: "Enter new password (optional)", type: "text", v: "", sub: "Start enforcement" }, { k: "r", label: "Reenter password to confirm", type: "text", v: "" }], function (v) { env.jobs.prot = { k: v.k, pw: v.p }; env.changed(); env.say("The document is protected: " + PROT[v.k] + "."); },
          { ok: "Yes, Start Enforcing Protection", note: "This is for practice. Never use one of your real passwords here.", check: function (v) { return v.p !== v.r ? "The two passwords are not the same." : ""; } });
      });
      bars.appendChild(pr);
    }
    env.ccShow = function () {
      var p = env.jobs.prot;
      env.app.classList.toggle("is-prot", !!p);
      if (B.protect) { B.protect.firstChild.textContent = p ? "Stop Protection" : "Restrict Editing"; }
      Object.keys(CC).forEach(function (k) { if (B["cc" + k]) { B["cc" + k].disabled = !!p; } });
      if (B.ccprop) { B.ccprop.disabled = !!p; }
    };
  }]);
  var tools10 = MORE.tools;
  MORE.tools = function (env) { var res = tools10(env), show = res.show; if (env.has("cc")) { res.show = function () { show(); if (env.ccShow && env.app) { env.ccShow(); } }; } return res; };

  // A control with this title. "what": text, date, drop or check. "at": how its paragraph starts. "items", "format", "value" (true for a ticked box, "" for empty)
  MORE.checks.cc = function (c, paras) {
    var l = ccsOf(paras), one = l.filter(function (q) { return K.loose(q.title) === K.loose(c.title); })[0], near = l.filter(function (q) { return c.at && K.loose(paras[q.i].t).indexOf(K.loose(c.at)) === 0; })[0], v;
    if (!one) { return near ? "has a control there, but its title is " + (near.title ? q2(near.title) : "empty") : "has no control with the title " + q2(c.title); }
    if (c.what && one.k !== c.what) { return "has a " + CC[one.k][0] + " with the title " + q2(c.title); }
    if (c.at && K.loose(paras[one.i].t).indexOf(K.loose(c.at)) !== 0) { return "has the control " + q2(c.title) + " in another line"; }
    if (c.items) { v = one.more.split("|"); var bad = c.items.filter(function (x, k) { return v[k] !== x; })[0]; if (bad || v.length !== c.items.length) { return bad ? "has a list without the item " + q2(bad) + " in place " + (c.items.indexOf(bad) + 1) : "has a list with " + v.length + " items"; } }
    if (c.format && one.more !== c.format) { return "has another date format in " + q2(c.title); }
    if ("value" in c) { if (c.value === true ? !one.val : one.val !== c.value) { return one.k === "check" ? "has " + q2(c.title) + (one.val ? " with a tick" : " without a tick") : one.val ? "has the answer " + q2(one.val) + " in " + q2(c.title) : "has no answer in " + q2(c.title); } }
    return "";
  };
  MORE.checks.protection = function (c, paras, ex) { var p = ex.jobs && ex.jobs.prot; return c.is === "off" ? p ? "is still protected" : "" : !p ? "is not protected yet" : p.k !== c.is ? "is protected with " + q2(PROT[p.k]) : "password" in c && p.pw !== c.password ? p.pw ? "has another password" : "has no password" : ""; };
  // A template that the learner saved: its name, and texts that it "has" or "lacks"
  MORE.checks.template = function (c, paras, ex) {
    var all = ex.jobs && ex.jobs.tpls || {}, t = all[c.name], bad = "", w;
    if (!t) { w = Object.keys(all)[0]; return w ? "is called " + w : "is not saved yet"; }
    w = low(t.paras.map(function (p) { return p.t; }).join("\n"));
    (c.has || []).some(function (x) { if (w.indexOf(low(x)) >= 0) { return false; } bad = "does not have " + q2(x); return true; });
    if (!bad) { (c.lacks || []).some(function (x) { if (w.indexOf(low(x)) < 0) { return false; } bad = "still has " + q2(x); return true; }); }
    return bad;
  };
  MORE.checks.made_from = function (c, paras, ex) { var f = ex.jobs && ex.jobs.from; return f === c.is ? "" : f ? "is made from " + f : "is not made from the template"; };
}());
