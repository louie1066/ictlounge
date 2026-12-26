/* Access Expert: runs a small part of VBA (Sections 6 and 7). On top of js/access-expert.js, access-layout.js and access-macro.js.

   What runs: Option Explicit, Sub and Function with arguments, Dim, Const, Set, If, Select Case, For, Do and While loops, Exit, On Error GoTo and Resume, MsgBox, InputBox, Debug.Print, Me, Forms, DoCmd (OpenForm, OpenReport, OpenQuery, Close,
   GoToRecord, RunCommand, RunSQL, RunMacro, ApplyFilter, SetWarnings), CurrentDb (Execute, OpenRecordset, CreateQueryDef), recordsets, Err, and the functions of js/access-sql.js. Anything else gets: "This page cannot run it. Try it in Access."
   Where the code is: "modules": [{"name": "Module1", "code": "..."}] -> st.C: {n, v}. The code of a form is f.code ("code" in "forms"). An event runs code when its property is [Event Procedure]: ev {v: 1} ("events": {"On Click": {"v": 1}}).
   Lines: "Code:" with the text under it, "[Create Module]", "[Save As: Name = Tools]", "[View Code]", "[Close Code]", "[Code Builder: Control = cmdShow; Event = On Click]", "[Run Sub: Name = Hello]", "[Compile]", "[Step Into]",
     "[Immediate Window: Type = ? WithTax(100)]", "[Convert Macros to Visual Basic]". A box that asks: "[Click cmdDelete] and answer: Yes".
   st.cod: "F:Job form" when the code of the form is on the screen. st.imm: the lines of the Immediate Window.
   Checks: x_call {"fn": "WithTax", "cases": [[[100], 110]]}. A date in a case is "#2027-01-08#". */
(function () {
  "use strict";
  var node = typeof window === "undefined", Lab = node ? require("./access-expert.js") : window.AccessLab, S = Lab.S, same = Lab.same, bad = Lab.bad, cmd = Lab.cmd, low = Lab.low, D = S.D;
  var CON = { vbokonly: 0, vbokcancel: 1, vbyesno: 4, vbyes: 6, vbno: 7, vbok: 1, vbcancel: 2, vbcritical: 16, vbquestion: 32, vbexclamation: 48, vbinformation: 64, vbcrlf: "\n", vbnewline: "\n", vbnullstring: "", vbtab: "\t", acnormal: 0, acdesign: 1, acviewnormal: 0, acviewpreview: 2, acpreview: 2, acviewreport: 5, acviewlayout: 6, acform: 2, acreport: 3, actable: 0, acquery: 1, acdefault: -1,
    acprevious: 0, acnext: 1, acfirst: 2, aclast: 3, acgoto: 4, acnewrec: 5, acformadd: 0, acformedit: 1, acformreadonly: 2, acdialog: 3, acwindownormal: 0, accmdsaverecord: 97, accmddeleterecord: 223, accmdundo: 292, acsaveno: 2, acsaveyes: 1, acsaveprompt: 0, dbfailonerror: 128, dbopendynaset: 2, dbopensnapshot: 4, dbopentable: 1, vbred: 255, vbyellow: 65535, vbgreen: 65280, vbwhite: 16777215, vbblue: 16711680, acdatanormal: 0 };
  var NOPE = "This is VBA, but this page cannot run it. Try it in Access: ";
  function Bad(t, line) { var e = new Error(t); e.comp = true; e.line = line; return e; }   // a compile error
  function Run(n, t) { var e = new Error(t); e.num = n; return e; }   // a run-time error
  var NULL94 = "Invalid use of Null", MIS = "Type mismatch";

  /* ---------- Reading ---------- */
  function lex(s, line) {
    var out = [], re = /\s+|(')|(\d+\.?\d*|\.\d+)[#&!%@]?|"((?:[^"]|"")*)"|#(\d[^#]*)#|\[([^\]]+)\]|([A-Za-z_\u00c0-\u024f][\w\u00c0-\u024f]*)\$?|(:=|<=|>=|<>|=<|=>|[-+*\/\\&<>=(),.!:;^?])/g, end = 0, m;
    s = s.replace(/[\u201c\u201d]/g, '"').replace(/[\u2018\u2019]/g, "'").replace(/\u00a0/g, " ");
    while (end < s.length) {
      re.lastIndex = end; m = re.exec(s);
      if (!m || m.index !== end) { throw Bad(s.charAt(end) === '"' ? "A quotation mark is missing. Text needs one at each end." : "Syntax error near " + s.slice(end, end + 12), line); }
      if (m[1]) { break; }
      end = re.lastIndex;
      if (m[2] !== undefined) { out.push({ k: "n", v: Number(m[2]) }); } else if (m[3] !== undefined) { out.push({ k: "s", v: m[3].replace(/""/g, '"') }); } else if (m[4] !== undefined) { var d = S.toDate(m[4]); if (!d) { throw Bad("#" + m[4] + "# is not a date.", line); } out.push({ k: "d", v: d }); } else if (m[5] !== undefined) { out.push({ k: "w", v: m[5], b: true, sp: /\s/.test(s.charAt(m.index - 1)) }); } else if (m[6]) { out.push({ k: "w", v: m[6], sp: /\s/.test(s.charAt(m.index - 1)) }); } else if (m[7]) { out.push({ k: "o", v: m[7] === "=<" ? "<=" : m[7] === "=>" ? ">=" : m[7], sp: m.index === 0 || /\s/.test(s.charAt(m.index - 1)) }); }
    }
    return out;
  }
  var KW = /^(sub|function|end|if|then|else|elseif|select|case|for|to|step|next|do|loop|while|wend|until|dim|as|set|call|exit|on|error|goto|resume|const|private|public|option|and|or|not|xor|mod|like|is|nothing|new|each|in|with|let|static|byval|byref|optional|null|true|false|empty|me)$/i;
  function parse(code) {   // -> {opt: Option Explicit, p: [procedures]}
    var rows = [], raw = String(code || "").split("\n"), i, l, n, out = { opt: false, p: [], c: [] };
    for (i = 0; i < raw.length; i++) { l = raw[i]; n = i + 1; while (/\s_\s*$/.test(l) && i + 1 < raw.length) { l = l.replace(/_\s*$/, " ") + raw[++i]; } if (/^\s*(rem\b|attribute\b)/i.test(l)) { continue; } l = lex(l, n); if (l.length) { rows.push({ t: l, n: n }); } }
    // two statements on one line, with a colon. A name and a colon alone is a label
    rows = rows.reduce(function (a, r) { var cur = [], first = true; if (r.t.length === 2 && r.t[0].k === "w" && r.t[1].v === ":") { a.push(r); return a; } r.t.forEach(function (t) { if (t.k === "o" && t.v === ":") { if (cur.length) { a.push({ t: cur, n: r.n }); } cur = []; first = false; } else { cur.push(t); } }); if (cur.length) { a.push({ t: cur, n: r.n }); } return a; }, []);
    var at = 0, closed = false;   // closed: the last block ended with its End line
    function word(r, k, w) { return !!r && !!r.t[k] && r.t[k].k === "w" && !r.t[k].b && low(r.t[k].v) === w; }
    while (at < rows.length) {
      l = rows[at];
      if (word(l, 0, "option")) { if (word(l, 1, "explicit")) { out.opt = true; } at++; continue; }
      i = word(l, 0, "private") || word(l, 0, "public") ? 1 : 0;
      if (word(l, i, "sub") || word(l, i, "function")) { out.p.push(proc(l, i)); continue; }
      if (word(l, i, "const") || i && l.t[1] || word(l, 0, "dim")) { at++; out.c.push(line(l, word(l, i, "const") || word(l, 0, "dim") ? i : 0)); continue; }
      throw Bad("Only comments may appear outside a Sub or a Function. Put this line inside one.", l.n);
    }
    return out;
    function proc(l, i) {
      var fn = word(l, i, "function"), name = l.t[i + 1], P = X(l, i + 2), p = { fn: fn, n: name && name.v, a: [], l: l.n, priv: word(l, 0, "private") };
      if (!name || name.k !== "w") { throw Bad("A " + (fn ? "Function" : "Sub") + " needs a name.", l.n); }
      if (P.sign("(")) { P.i++; while (!P.sign(")")) { while (P.word("byval") || P.word("byref") || P.word("optional")) { P.i++; } var a = { n: P.name() }; if (P.word("as")) { P.i++; a.t = low(P.type()); } if (P.sign("=")) { P.i++; a.d = P.or(); } p.a.push(a); if (P.sign(",")) { P.i++; } else if (!P.sign(")")) { throw Bad("A round bracket or a comma is missing.", l.n); } } P.i++; }
      if (P.word("as")) { P.i++; p.t = low(P.type()); }
      P.done(); at++;
      p.b = block(p, fn ? "function" : "sub");
      return p;
    }
    function block(own, until) {   // the statements up to End Sub, End If, Next and so on. The caller reads the last line
      var b = [], r, w;
      for (;;) {
        r = rows[at];
        if (!r) { throw Bad({ "if": "Block If without End If", select: "Select Case without End Select", "for": "For without Next", "do": "Do without Loop", "while": "While without Wend", sub: "Expected End Sub", "function": "Expected End Function" }[until], own.l || own.n); }
        w = r.t[0].k === "w" && !r.t[0].b ? low(r.t[0].v) : "";
        if (w === "end" && r.t[1]) { if (word(r, 1, until)) { at++; closed = true; return b; } throw Bad((word(r, 1, "if") ? "End If without block If" : "Expected " + { "if": "End If", select: "End Select", "for": "Next", "do": "Loop", sub: "End Sub", "function": "End Function", "while": "Wend" }[until] + " before this line"), r.n); }
        if (until === "if" && (w === "else" || w === "elseif") || until === "select" && w === "case" || until === "for" && w === "next" || until === "do" && w === "loop" || until === "while" && w === "wend") { closed = false; return b; }
        if (/^(else|elseif|case|next|loop|wend)$/.test(w)) { throw Bad({ "else": "Else without If", "elseif": "Else without If", "case": "Case without Select Case", next: "Next without For", loop: "Loop without Do", wend: "Wend without While" }[w], r.n); }
        if (/^(sub|function|private|public)$/.test(w)) { throw Bad("Expected End " + (own.fn ? "Function" : "Sub") + " before the next procedure", r.n); }
        at++; b.push(line(r, 0));
      }
    }
    function line(r, i) {
      var P = X(r, i), w = r.t[i] && r.t[i].k === "w" && !r.t[i].b ? low(r.t[i].v) : "", s = { n: r.n, src: r.t }, x, l;
      if (r.t.length === 2 && r.t[1].v === ":" && r.t[0].k === "w") { s.k = "label"; s.v = r.t[0].v; return s; }
      if (w === "dim" || w === "static" || w === "private" || w === "public") { P.i++; s.k = "dim"; s.v = []; do { x = { n: P.name() }; if (P.sign("(")) { throw Bad(NOPE + "arrays", r.n); } if (P.word("as")) { P.i++; if (P.word("new")) { throw Bad(NOPE + "As New", r.n); } x.t = low(P.type()); } s.v.push(x); } while (P.sign(",") && ++P.i); P.done(); return s; }
      if (w === "const") { P.i++; s.k = "const"; s.v = P.name(); if (P.word("as")) { P.i++; P.type(); } P.need("="); s.x = P.or(); P.done(); return s; }
      if (w === "if") {
        P.i++; s.k = "if"; s.c = [[P.or(), null]];
        if (!P.word("then")) { throw Bad("Expected: Then", r.n); } P.i++;
        if (P.i < r.t.length) {   // one line
          l = r.t.slice(P.i); x = l.map(function (t) { return t.k === "w" && !t.b && low(t.v) === "else"; }).indexOf(true);
          s.c[0][1] = [line({ t: x >= 0 ? l.slice(0, x) : l, n: r.n }, 0)]; if (x >= 0) { s.e = [line({ t: l.slice(x + 1), n: r.n }, 0)]; } return s;
        }
        s.c[0][1] = block(s, "if");
        while (!closed) {
          l = rows[at++];
          if (s.e) { throw Bad("Else must be the last part of an If", l.n); }
          if (word(l, 0, "elseif")) { P = X(l, 1); x = P.or(); if (!P.word("then")) { throw Bad("Expected: Then", l.n); } P.i++; P.done(); s.c.push([x, null]); s.c[s.c.length - 1][1] = block(s, "if"); }
          else { if (l.t.length > 1) { throw Bad("Else stands alone on its line.", l.n); } x = block(s, "if"); s.e = x; }
        }
        return s;
      }
      if (w === "select") { P.i++; if (!P.word("case")) { throw Bad("Expected: Case", r.n); } P.i++; s.k = "select"; s.x = P.or(); P.done(); s.c = []; if (rows[at] && !word(rows[at], 0, "case") && !word(rows[at], 0, "end")) { throw Bad("Statements and labels invalid between Select Case and first Case", rows[at].n); }
        for (;;) { l = rows[at]; if (!l) { throw Bad("Select Case without End Select", r.n); } if (word(l, 0, "end")) { at++; return s; } at++; P = X(l, 1); if (P.word("else")) { P.i++; P.done(); s.e = block(s, "select"); if (!closed) { throw Bad("Case Else must be the last Case", rows[at].n); } return s; } x = []; do { if (P.word("is")) { P.i++; x.push({ o: P.op(), a: P.amp() }); } else { var v = P.or(); if (P.word("to")) { P.i++; x.push({ o: "to", a: v, b: P.or() }); } else { x.push({ o: "=", a: v }); } } } while (P.sign(",") && ++P.i); P.done(); s.c.push([x, block(s, "select")]); if (closed) { return s; } } }
      if (w === "for") { P.i++; if (P.word("each")) { throw Bad(NOPE + "For Each", r.n); } s.k = "for"; s.v = P.name(); P.need("="); s.a = P.or(); if (!P.word("to")) { throw Bad("Expected: To", r.n); } P.i++; s.b = P.or(); if (P.word("step")) { P.i++; s.s = P.or(); } P.done(); s.l = block(s, "for"); l = rows[at++]; if (l.t[1] && !same(l.t[1].v, s.v)) { throw Bad("Invalid Next control variable reference", l.n); } return s; }
      if (w === "do") { P.i++; s.k = "do"; if (P.word("while") || P.word("until")) { s.u = low(r.t[P.i++].v) === "until"; s.a = P.or(); } P.done(); s.l = block(s, "do"); l = rows[at++]; P = X(l, 1); if (P.word("while") || P.word("until")) { s.w = low(l.t[P.i++].v) === "until"; s.b = P.or(); } P.done(); return s; }
      if (w === "while") { P.i++; s.k = "do"; s.a = P.or(); P.done(); s.l = block(s, "while"); at++; return s; }
      if (w === "exit") { s.k = "exit"; s.v = low((r.t[1] || {}).v); return s; }
      if (w === "on") { P.i++; if (!P.word("error")) { throw Bad(NOPE + "On ... GoTo", r.n); } P.i++; s.k = "onerr"; if (P.word("resume")) { s.v = "next"; } else { P.i++; s.v = (r.t[P.i] || {}).v; } return s; }
      if (w === "resume") { s.k = "resume"; s.v = r.t[1] ? r.t[1].v : ""; return s; }
      if (w === "goto") { s.k = "goto"; s.v = (r.t[1] || {}).v; return s; }
      if (w === "with") { throw Bad(NOPE + "With", r.n); }
      if (w === "set" || w === "let") { P.i++; s.k = "set"; s.o = w === "set"; s.a = P.post(P.prim()); P.need("="); s.x = P.or(); P.done(); return s; }
      if (w === "call") { P.i++; s.k = "call"; s.a = P.post(P.prim()); P.done(); return s; }
      if (w === "end") { throw Bad("The line End closes the whole program. Did you mean End If or End Sub?", r.n); }
      // an assignment, or a Sub with its arguments
      s.a = P.post(P.prim(), true);
      if (P.sign("=")) { P.i++; s.k = "set"; s.x = P.or(); P.done(); return s; }
      s.k = "call"; if (P.i < r.t.length) { s.v = P.args(null); } P.done(); return s;
    }
  }
  function X(r, i) {   // the parts of one line
    var P = { i: i, t: r.t };
    function sign(o) { var t = P.t[P.i]; return !!t && t.k === "o" && t.v === o; }
    function word(w) { var t = P.t[P.i]; return !!t && t.k === "w" && !t.b && low(t.v) === w; }
    function no(t) { return Bad(t || "Syntax error", r.n); }
    P.sign = sign; P.word = word;
    P.need = function (o) { if (!sign(o)) { throw no("Expected: " + o); } P.i++; };
    P.name = function () { var t = P.t[P.i++]; if (!t || t.k !== "w" || !t.b && KW.test(t.v)) { throw no(t && t.k === "w" ? "\u201c" + t.v + "\u201d is a word of VBA. Choose another name." : "Expected: a name"); } return t.v; };
    P.type = function () { var a = P.t[P.i++]; if (!a || a.k !== "w") { throw no("Expected: a type, such as String or Long"); } a = a.v; if (sign(".")) { P.i++; a = P.t[P.i++].v; } if (!/^(string|integer|long|double|single|currency|date|boolean|variant|object|database|recordset|querydef|form|control|byte)$/i.test(a)) { throw no("User-defined type not defined: " + a); } return a; };
    P.done = function () { if (P.i < P.t.length) { throw no(P.t[P.i].v === "=" ? "Syntax error near =" : "Expected: end of statement. This part is too much: " + P.t.slice(P.i).map(function (t) { return t.v; }).join(" ")); } };
    P.op = function () { var t = P.t[P.i++]; if (!t || !/^(<=|>=|<>|<|>|=)$/.test(t.v)) { throw no("Expected: a sign such as >"); } return t.v; };
    function chain(next, ops) { var a = next(), o; while (P.t[P.i] && (P.t[P.i].k === "o" && ops.indexOf(P.t[P.i].v) >= 0 || P.t[P.i].k === "w" && !P.t[P.i].b && ops.indexOf(low(P.t[P.i].v)) >= 0)) { o = low(P.t[P.i++].v); a = { k: "op", o: o, a: a, b: next() }; } return a; }
    P.or = function () { return chain(function () { return chain(not, ["and"]); }, ["or", "xor"]); };
    function not() { if (word("not")) { P.i++; return { k: "not", a: not() }; } return chain(P.amp, ["=", "<>", "<", ">", "<=", ">=", "like", "is"]); }
    P.amp = function () { return chain(function () { return chain(function () { return chain(function () { return chain(function () { return chain(neg, ["*", "/"]); }, ["\\"]); }, ["mod"]); }, ["+", "-"]); }, ["&"]); };
    function neg() { if (sign("-")) { P.i++; return { k: "neg", a: neg() }; } if (sign("+")) { P.i++; } return chain(function () { return P.post(P.prim()); }, ["^"]); }
    P.prim = function () {
      var t = P.t[P.i++], a;
      if (!t) { throw no("Expected: expression. The line stops too soon."); }
      if (t.k === "n" || t.k === "s" || t.k === "d") { return { k: "v", v: t.v }; }
      if (t.k === "o") { if (t.v === "(") { a = P.or(); if (!sign(")")) { throw no("Expected: )"); } P.i++; return { k: "(", a: a }; } if (t.v === "." || t.v === "!") { throw no(NOPE + "a name that starts with " + t.v); } throw no("Expected: expression, before " + t.v); }
      a = low(t.v);
      if (!t.b) { if (a === "true" || a === "false") { return { k: "v", v: a === "true" }; } if (a === "null") { return { k: "v", v: null }; } if (a === "nothing") { return { k: "v", v: undefined }; } if (a === "empty") { return { k: "v", v: "" }; } if (a === "me") { return { k: "me" }; } if (KW.test(a)) { throw no("Expected: expression. The word " + t.v + " cannot be here."); } }
      return { k: "name", n: t.v, b: t.b };
    };
    P.post = function (a, stmt) {
      for (;;) {
        if (sign("(") && !(stmt && P.t[P.i].sp && a.k !== "v")) { P.i++; a = { k: "call", f: a, a: P.args(")") }; if (!sign(")")) { throw no("Expected: )"); } P.i++; continue; }
        if (sign(".") || sign("!")) { var bang = sign("!"), t = P.t[++P.i]; P.i++; if (!t || t.k !== "w") { throw no("Expected: a name after the " + (bang ? "!" : "dot")); } a = { k: "dot", o: a, n: t.v, x: bang }; continue; }
        return a;
      }
    };
    P.args = function (end) { var l = [], nm; if (end && sign(end)) { return l; } for (;;) { if (sign(",") || end && sign(end)) { l.push(null); } else { nm = P.t[P.i + 1] && P.t[P.i + 1].v === ":=" ? P.t[P.i].v : null; if (nm) { P.i += 2; } nm = [P.or(), nm]; l.push(nm[1] ? { k: "named", n: nm[1], a: nm[0] } : nm[0]); } if (sign(",")) { P.i++; if (P.i >= P.t.length && !end) { throw no("Expected: expression after the comma"); } continue; } return l; } };
    return P;
  }

  /* ---------- Running ---------- */
  function str(v) { return v === null || v === undefined ? "" : v === true ? "True" : v === false ? "False" : S.str(v); }
  function num(v) { if (v === null) { throw Run(94, NULL94); } if (v === "" || v === undefined) { if (v === "") { throw Run(13, MIS); } return 0; } if (typeof v === "boolean") { return v ? -1 : 0; } if (v instanceof D) { return v.n; } if (typeof v === "string") { if (/^\s*-?[\d.]+\s*$/.test(v)) { return Number(v); } throw Run(13, MIS); } if (typeof v === "object") { throw Run(13, MIS); } return v; }
  function zero(t) { return /^(integer|long|double|single|currency|byte)$/.test(t || "") ? 0 : t === "string" ? "" : t === "boolean" ? false : t === "date" ? new D(0) : undefined; }
  function fit(t, v) {   // a value for a variable with a type
    if (v === null && t && !/^(variant|object|database|recordset|querydef|form|control)$/.test(t)) { throw Run(94, NULL94); }
    if (/^(integer|long|byte)$/.test(t || "")) { v = num(v); v = S.FN.round[2]([v, 0]); if (t === "integer" && Math.abs(v) > 32767) { throw Run(6, "Overflow"); } return v; }
    if (/^(double|single|currency)$/.test(t || "")) { return num(v); }
    if (t === "string") { return str(v); }
    if (t === "boolean") { return !!num(v); }
    if (t === "date") { if (v instanceof D) { return v; } if (typeof v === "string") { v = S.toDate(v); if (!v) { throw Run(13, MIS); } return v; } return new D(num(v)); }
    return v;
  }
  function comp(a, b) { if (a === undefined) { a = typeof b === "string" ? "" : 0; } if (b === undefined) { b = typeof a === "string" ? "" : 0; } if (typeof a === "string" && typeof b === "string") { a = a.toLowerCase(); b = b.toLowerCase(); return a < b ? -1 : a > b ? 1 : 0; } a = num(a); b = num(b); return Math.abs(a - b) < 1e-9 ? 0 : a < b ? -1 : 1; }
  function test(o, a, b) { if (a === null || b === null) { return null; } var c = comp(a, b); return o === "=" ? c === 0 : o === "<>" ? c !== 0 : o === "<" ? c < 0 : o === ">" ? c > 0 : o === "<=" ? c <= 0 : c >= 0; }

  function Prog(st, home) {   // home: "F:Job form" or "C:Module1"
    var self = this, own = Lab.get(st, home), text = own ? (home.charAt(0) === "F" ? own.code : own.v) || "" : "";
    this.st = st; this.form = home.charAt(0) === "F" ? own : null; this.home = home; this.mod = parse(text); this.n = 0; this.text = text.split("\n"); this.g = {};
    this.mods = st.C.filter(function (c) { return "C:" + c.n !== home; }).map(function (c) { try { return parse(c.v); } catch (e) { return { p: [] }; } });
    this.mod.c.forEach(function (s) { if (s.k === "dim") { s.v.forEach(function (x) { self.g[low(x.n)] = { v: zero(x.t), t: x.t }; }); } else if (s.k === "const") { self.g[low(s.v)] = { v: self.val(s.x, { v: {} }), c: true }; } });
  }
  Prog.prototype.find = function (n) { var f = function (m) { return m.p.filter(function (p) { return same(p.n, n); })[0]; }; return f(this.mod) || this.mods.map(f).filter(function (p) { return p && !p.priv; })[0] || null; };
  Prog.prototype.compile = function (only) {   // names that are not declared
    var self = this;
    this.mod.p.forEach(function (p) {
      if (only && p !== only) { return; }
      var known = {}, labels = {};
      p.a.forEach(function (a) { known[low(a.n)] = 1; }); if (p.fn) { known[low(p.n)] = 1; }
      Object.keys(self.g).forEach(function (k) { known[k] = 1; });
      function names(x, line, call) {
        if (!x || typeof x !== "object") { return; }
        if (Array.isArray(x)) { x.forEach(function (y) { names(y, line); }); return; }
        if (x.k === "name") {
          var k = low(x.n);
          if (known[k] || CON[k] !== undefined || S.FN[k] || /^(docmd|currentdb|forms|err|debug|msgbox|inputbox|beep|date|now|time|dbengine|string|space|vba|nz|chr|isnull|reports|tempvars|application|instrrev|currentuser|environ)$/.test(k) || self.find(x.n)) { return; }
          if (self.form && Lab.look(self.st, self.form)(x.n) !== undefined || self.form && Lab.ctl(self.form, x.n)) { return; }
          if (call) { throw Bad("Sub or Function not defined: " + x.n, line); }
          if (self.mod.opt) { throw Bad("Variable not defined: " + x.n, line); }
          return;
        }
        if (x.k === "call") { names(x.f, line, true); names(x.a, line); return; }
        if (x.k === "dot") { names(x.o, line); return; }
        ["a", "b", "x"].forEach(function (y) { names(x[y], line); });
      }
      function walk(b) { b.forEach(function (s) { if (s.k === "dim") { s.v.forEach(function (x) { if (known[low(x.n)] === 2) { throw Bad("Duplicate declaration in current scope: " + x.n, s.n); } known[low(x.n)] = 2; }); } if (s.k === "const") { known[low(s.v)] = 1; } if (s.k === "label") { labels[low(s.v)] = 1; } }); b.forEach(function (s) {
        if (s.k === "call" && s.a.k === "name") { names(s.a, s.n, true); names(s.v, s.n); } else if (s.k === "for") { names({ k: "name", n: s.v }, s.n); names([s.a, s.b, s.s], s.n); walk(s.l); }
        else if (s.k === "if") { s.c.forEach(function (c) { names(c[0], s.n); walk(c[1]); }); if (s.e) { walk(s.e); } } else if (s.k === "select") { names(s.x, s.n); s.c.forEach(function (c) { c[0].forEach(function (y) { names([y.a, y.b], s.n); }); walk(c[1]); }); if (s.e) { walk(s.e); } }
        else if (s.k === "do") { names([s.a, s.b], s.n); walk(s.l); } else if (s.k === "set" || s.k === "call") { names([s.a, s.x, s.v], s.n); } else if (s.k === "const") { names(s.x, s.n); }
      }); }
      walk(p.b);
      p.b.forEach(function (s) { if (s.k === "onerr" && !/^(0|next)$/i.test(String(s.v)) && !labels[low(s.v)]) { throw Bad("Label not defined: " + s.v, s.n); } });
    });
  };
  Prog.prototype.tick = function (line) { this.line = line; if (++this.n > 30000) { throw Bad("The code runs and runs: a loop does not end. In Access, press Ctrl + Break. Check the line that should end the loop.", line); } };
  Prog.prototype.call = function (p, args, back) {   // runs a procedure. back: gets the last values of its arguments (Cancel)
    var self = this, f = { v: {}, p: p, on: "", err: null }, r, i;
    this.deep = (this.deep || 0) + 1; if (this.deep > 60) { throw Run(28, "Out of stack space"); }
    if (args.length > p.a.length || p.a.some(function (a, k) { return args[k] === undefined && a.d === undefined && !args.hasOwnProperty(k); })) { throw Bad("Wrong number of arguments: " + p.n + " needs " + p.a.length + ".", this.line); }
    p.a.forEach(function (a, k) { f.v[low(a.n)] = { v: fit(a.t, args.hasOwnProperty(k) ? args[k] : self.val(a.d, f)), t: a.t }; });
    if (p.fn) { f.v[low(p.n)] = { v: zero(p.t), t: p.t }; }
    i = 0;
    while (i < p.b.length) {
      try { r = this.run(p.b.slice(i), f, i); } catch (e) {
        if (e.num === undefined || !f.on || f.busy) { throw e; }
        e.at = f.at; f.err = e; this.err = { number: e.num, description: e.message };
        if (f.on === "next") { i = f.at + 1; continue; }
        f.busy = true; i = this.label(p, f.on); continue;
      }
      if (r && r.go !== undefined) { i = r.go; continue; }
      break;
    }
    this.deep--;
    if (back) { p.a.forEach(function (a, k) { back[k] = f.v[low(a.n)].v; }); }
    return p.fn ? f.v[low(p.n)].v : undefined;
  };
  Prog.prototype.label = function (p, n) { var i = p.b.map(function (s) { return s.k === "label" && same(s.v, n); }).indexOf(true); if (i < 0) { throw Bad("Label not defined: " + n, this.line); } return i; };
  Prog.prototype.run = function (b, f, top) {   // -> undefined, {exit: "sub"} or {go: place}
    var i, s, r, x, y, k, z, self = this;
    for (i = 0; i < b.length; i++) {
      s = b[i]; if (top !== undefined) { f.at = top + i; }
      if (s.k === "label") { continue; }
      this.tick(s.n);
      if (this.st.step && s.k !== "dim") { x = this.snap(f); }
      if (s.k === "dim") { s.v.forEach(function (v) { f.v[low(v.n)] = { v: zero(v.t), t: v.t }; }); continue; }
      if (s.k === "const") { f.v[low(s.v)] = { v: this.val(s.x, f), c: true }; continue; }
      if (s.k === "onerr") { f.on = String(s.v) === "0" ? "" : low(s.v); continue; }
      if (s.k === "set") { this.put(s.a, this.val(s.x, f, s.o), f, s.o); this.note(s, f); continue; }
      if (s.k === "call") { this.stmt(s, f); this.note(s, f); continue; }
      if (s.k === "exit") { return { exit: s.v }; }
      if (s.k === "goto") { return { go: this.label(f.p, s.v) }; }
      if (s.k === "resume") { if (!f.err) { throw Run(20, "Resume without error"); } y = f.err.at; f.err = null; f.busy = false; return { go: same(s.v, "next") ? y + 1 : s.v ? this.label(f.p, s.v) : y }; }
      if (s.k === "if") { r = undefined; x = false; for (k = 0; k < s.c.length && !x; k++) { y = this.val(s.c[k][0], f); x = y !== null && !!num(y); this.note(s, f, "the test is " + (x ? "True" : "False")); if (x) { r = this.run(s.c[k][1], f); } } if (!x && s.e) { r = this.run(s.e, f); } if (r) { return r; } continue; }
      if (s.k === "select") { x = this.val(s.x, f); y = false; r = undefined; this.note(s, f, "the value is " + str(x)); for (k = 0; k < s.c.length && !y; k++) { y = s.c[k][0].some(function (c) { return c.o === "to" ? test(">=", x, self.val(c.a, f)) && test("<=", x, self.val(c.b, f)) : test(c.o, x, self.val(c.a, f)); }); if (y) { r = this.run(s.c[k][1], f); } } if (!y && s.e) { r = this.run(s.e, f); } if (r) { return r; } continue; }
      if (s.k === "for") { x = num(this.val(s.a, f)); y = num(this.val(s.b, f)); z = s.s ? num(this.val(s.s, f)) : 1; for (; z >= 0 ? x <= y + 1e-9 : x >= y - 1e-9; x += z) { this.tick(s.n); this.put({ k: "name", n: s.v }, x, f); this.note(s, f); r = this.run(s.l, f); if (r) { if (r.exit === "for") { break; } return r; } x = num(this.val({ k: "name", n: s.v }, f)); } continue; }
      if (s.k === "do") { for (;;) { this.tick(s.n); if (s.a) { y = this.val(s.a, f); y = y !== null && !!num(y); this.note(s, f, "the test is " + (y ? "True" : "False")); if (y === !!s.u) { break; } } r = this.run(s.l, f); if (r) { if (r.exit === "do") { break; } return r; } if (s.b) { y = this.val(s.b, f); y = y !== null && !!num(y); if (y === !!s.w) { break; } } } continue; }
    }
  };
  Prog.prototype.snap = function () { };
  Prog.prototype.note = function (s, f, words) {   // one line of Step Into
    var st = this.st, l;
    if (!st.step || !st.trace || st.trace.length > 60) { return; }
    l = Object.keys(f.v).filter(function (k) { return !f.v[k].c && f.v[k].v !== undefined && typeof f.v[k].v !== "object" || f.v[k].v instanceof D; }).map(function (k) { return k + " = " + (typeof f.v[k].v === "string" ? '"' + f.v[k].v + '"' : f.v[k].v === null ? "Null" : str(f.v[k].v)); }).join(", ");
    st.trace.push("Line " + s.n + ": " + (this.text[s.n - 1] || "").trim() + (words ? "  \u2192 " + words : "") + (l ? "   (" + l + ")" : ""));
  };
  function isObj(v) { return v && typeof v === "object" && !(v instanceof D); }
  Prog.prototype.val = function (x, f, obj) {   // obj: keep an object as it is (Set, and the part before a dot)
    var v = this.look(x, f);
    return !obj && isObj(v) && v.is === "ctl" ? this.get(v, "value") : !obj && isObj(v) && v.is === "field" ? v.get() : v;
  };
  Prog.prototype.look = function (x, f) {
    var a, b, k = x.k, n, st = this.st, self = this;
    if (k === "v") { return x.v; }
    if (k === "(") { return this.val(x.a, f); }
    if (k === "me") { if (!this.form) { throw Bad("Invalid use of Me keyword. Me works only in the code of a form.", this.line); } return { is: "form", f: this.form }; }
    if (k === "neg") { a = this.val(x.a, f); return a === null ? null : -num(a); }
    if (k === "not") { a = this.val(x.a, f); return a === null ? null : typeof a === "boolean" ? !a : ~num(a); }
    if (k === "op") {
      a = this.val(x.a, f, x.o === "is"); b = this.val(x.b, f, x.o === "is");
      if (x.o === "is") { return (a === undefined) === (b === undefined) && (a === undefined || a === b); }
      if (x.o === "&") { return a === null && b === null ? null : str(a) + str(b); }
      if (x.o === "and") { if (a !== null && !num(a) || b !== null && !num(b)) { return false; } return a === null || b === null ? null : typeof a === "boolean" && typeof b === "boolean" ? true : num(a) & num(b); }
      if (x.o === "or") { if (a !== null && num(a) || b !== null && num(b)) { return true; } return a === null || b === null ? null : false; }
      if (x.o === "xor") { return !!num(a) !== !!num(b); }
      if (a === null || b === null) { return null; }
      if (/^(=|<>|<|>|<=|>=)$/.test(x.o)) { return test(x.o, a, b); }
      if (x.o === "like") { return S.like(a, b); }
      if (x.o === "+" && typeof a === "string" && typeof b === "string") { return a + b; }
      if ((x.o === "+" || x.o === "-") && a instanceof D !== b instanceof D) { return new D(x.o === "+" ? num(a) + num(b) : num(a) - num(b)); }
      a = num(a); b = num(b);
      if (/^(\/|\\|mod)$/.test(x.o) && b === 0) { throw Run(11, "Division by zero"); }
      return x.o === "+" ? a + b : x.o === "-" ? a - b : x.o === "*" ? a * b : x.o === "/" ? a / b : x.o === "^" ? Math.pow(a, b) : x.o === "mod" ? Math.round(a) % Math.round(b) : Math.trunc(Math.round(a) / Math.round(b));
    }
    if (k === "name") {
      n = low(x.n);
      if (f.v[n]) { return f.v[n].v; } if (this.g[n]) { return this.g[n].v; }
      if (CON[n] !== undefined) { return CON[n]; }
      if (n === "docmd" || n === "debug" || n === "err" || n === "forms" || n === "tempvars") { return { is: n }; }
      if (n === "currentdb") { return { is: "db" }; }
      if (n === "date" || n === "now") { return S.FN[n][2]([], { db: Lab.db(st) }); }
      if (this.form) { a = Lab.ctl(this.form, x.n); if (a) { return { is: "ctl", f: this.form, c: a }; } a = Lab.look(st, this.form)(x.n); if (a !== undefined) { return a; } }
      a = this.find(x.n); if (a) { return this.call(a, []); }
      return undefined;
    }
    if (k === "call") {
      if (x.f.k === "name") { n = low(x.f.n); if (!f.v[n] && !this.g[n]) { return this.func(n, x.f.n, x.a, f); } a = this.look(x.f, f); if (isObj(a) && a.is === "rs") { return a.r.field(str(this.val(x.a[0], f))); } throw Bad(NOPE + "arrays", this.line); }
      if (x.f.k === "dot") { return this.meth(this.look(x.f.o, f), x.f.n, x.a, f); }
      throw Bad("Syntax error", this.line);
    }
    if (k === "dot") { a = this.look(x.o, f); if (x.x && isObj(a)) { return this.bang(a, x.n); } return this.get(a, x.n, f); }
    throw Bad("Syntax error", this.line);
  };
  Prog.prototype.bang = function (o, n) { var c; if (o.is === "rs") { return o.r.field(n); } if (o.is === "forms") { return this.openForm(n); } if (o.is === "tempvars") { return this.st.tv[n] === undefined ? null : this.st.tv[n]; } if (o.is === "form") { c = Lab.ctl(o.f, n); if (c) { return { is: "ctl", f: o.f, c: c }; } c = Lab.look(this.st, o.f)(n); if (c === undefined) { throw Run(2465, "Microsoft Access can't find the field '" + n + "' referred to in your expression."); } return c; } throw Run(438, "Object doesn't support this property or method"); };
  Prog.prototype.openForm = function (n) { var f = Lab.get(this.st, "F:" + n); if (!f || this.st.tabs.indexOf("F:" + f.n) < 0) { throw Run(2450, "Microsoft Access cannot find the referenced form '" + n + "'."); } return { is: "form", f: f }; };
  Prog.prototype.args = function (a, f, names) { var self = this, l = []; a.forEach(function (x, i) { if (x && x.k === "named") { i = (names || []).map(low).indexOf(low(x.n)); if (i < 0) { throw Bad("Named argument not found: " + x.n, self.line); } l[i] = self.val(x.a, f); } else if (x) { l[i] = self.val(x, f); } }); return l; };
  Prog.prototype.func = function (n, name, a, f) {   // a function with brackets
    var p = this.find(name), v, st = this.st, self = this, c;
    if (p) { v = this.args(a, f, p.a.map(function (y) { return y.n; })); return this.call(p, v); }
    if (n === "msgbox") { v = this.args(a, f, ["Prompt", "Buttons", "Title"]); return this.msg(v); }
    if (n === "inputbox") { v = this.args(a, f, ["Prompt", "Title", "Default"]); return Lab.ask("input", str(v[0])); }
    if (n === "chr") { v = this.args(a, f); return String.fromCharCode(v[0]); }
    if (n === "currentdb") { return { is: "db" }; }
    if (n === "forms") { return this.openForm(str(this.val(a[0], f))); }
    if (n === "iif") { v = this.args(a, f); return v[0] !== null && num(v[0]) ? v[1] : v[2]; }
    if (n === "environ") { v = this.args(a, f); return /^(username|computername)$/i.test(str(v[0])) ? /^u/i.test(v[0]) ? st.U ? st.U.who : "Ana" : "OFFICE-PC" : ""; }   // the person who is signed in to Windows
    if (n === "time") { return S.FN.now[2]([], { db: {} }); }
    c = S.FN[n];
    if (!c) { throw Bad("Sub or Function not defined: " + name, this.line); }
    v = this.args(a, f);
    if (v.length < c[0] || v.length > c[1]) { throw Bad("Wrong number of arguments for " + name + ".", this.line); }
    for (c = 0; c < v.length; c++) { if (v[c] === undefined) { v[c] = null; } }
    if (n === "nz") { return v[0] === null ? v.length > 1 ? v[1] : "" : v[0]; }
    if (/^(cint|clng|cdbl|ccur|cdate|cstr)$/.test(n) && v[0] === null) { throw Run(94, NULL94); }
    if (/^(cint|clng|cdbl|ccur|round|int|abs)$/.test(n)) { num(v[0]); }
    if (v[0] === null && !/^(isnull|format|isdate|isnumeric|iif|val|d(lookup|count|sum|max|min|avg))$/.test(n)) { return null; }
    try { return S.FN[n][2](v, { db: Object.assign(Lab.db(st), {}) }); } catch (e) { if (!e.sql) { throw e; } throw Run(/Data type|mismatch/i.test(e.message) ? (/^d/.test(n) ? 3464 : 13) : /cannot find the input table/.test(e.message) ? 3078 : 2471, e.message); }
  };
  Prog.prototype.msg = function (v) { var b = v[1] === undefined ? 0 : v[1]; if (v[0] === null) { throw Run(94, NULL94); } if (b % 8 === 4) { return Lab.ask("yesno", str(v[0])) === "Yes" ? 6 : 7; } Lab.say(this.st, str(v[0]), v[2], { 16: "Critical", 32: "Warning?", 48: "Warning!", 64: "Information" }[b & 112]); return 1; };
  function sqlRun(st, sql, par) {   // -> the result, or throws the error number of Access
    var db = Lab.db(st), old = db.par, r;
    db.par = function (n, t) { var k = par && !t ? Object.keys(par).filter(function (x) { return same(x, n); })[0] : undefined; return k !== undefined ? par[k] : old(n, t); };
    r = S.run(sql, db);
    if (r.bad) { if (/Enter Parameter Value/.test(r.bad)) { throw Run(3061, "Too few parameters. Expected 1."); } throw Run(/cannot find the input/.test(r.bad) ? 3078 : /mismatch/i.test(r.bad) ? 3464 : /quotation|operator|missing|expects|read/i.test(r.bad) ? 3075 : 3085, /quotation|expects|read this|between|comma/i.test(r.bad) ? "Syntax error (missing operator) in query expression. The SQL was: " + sql : r.bad); }
    return r;
  }
  function Rs(st, sql, par) {   // a recordset
    var r = sqlRun(st, /^\s*(select|parameters)\b/i.test(sql) ? sql : "SELECT * FROM [" + sql + "]", par), self = this;
    if (r.act) { throw Run(3219, "Invalid operation."); }
    this.f = r.f; this.r = r.r; this.i = r.r.length ? 0 : -1; this.st = st; this.eof = !r.r.length; this.bof = this.eof;
    this.t = r.f.length && r.f[0].src !== undefined || !/^\s*select/i.test(sql) ? null : null;
    this.t = r.r.length && r.r[0].src !== undefined ? Lab.tab(st, (r.q.from[0] || {}).n) : Lab.tab(st, /^\s*select/i.test(sql) ? ((r.q && r.q.from[0]) || {}).n : sql);
    this.field = function (n) { var k = self.f.map(function (x) { return low(x.n.replace(/^.*\./, "")); }).indexOf(low(n)); if (k < 0) { throw Run(3265, "Item not found in this collection. (There is no field " + n + ")"); } return { is: "field", get: function () { if (self.ed && self.ed.hasOwnProperty(self.f[k].n)) { return S.inn(self.f[k].t, self.ed[self.f[k].n]); } if (self.eof || self.bof) { throw Run(3021, "No current record."); } return S.inn(self.f[k].t, self.r[self.i][k]); }, put: function (v) { if (!self.ed) { throw Run(3020, "Update or CancelUpdate without AddNew or Edit."); } self.ed[self.f[k].n] = S.out(v); } }; };
  }
  Prog.prototype.get = function (o, n, f) {   // a property
    var k = low(n), st = this.st, r, c;
    if (!isObj(o)) { if (o === undefined) { throw Run(91, "Object variable or With block variable not set"); } throw Run(424, "Object required"); }
    if (o.is === "form") {
      r = Lab.formRun(st, o.f);
      if (k === "newrecord") { return Lab.formNow(st, o.f).i < 0; } if (k === "dirty") { return Object.keys(r.d).length > 0; } if (k === "filter") { return r.fs || r.flt || ""; } if (k === "filteron") { return !!r.flt; } if (k === "caption") { return o.f.t; } if (k === "orderby") { return o.f.sort || ""; } if (k === "name") { return o.f.n; } if (k === "currentrecord") { return Lab.formNow(st, o.f).i + 1; } if (k === "recordsource") { return o.f.of; }
      c = Lab.ctl(o.f, n); if (c) { return { is: "ctl", f: o.f, c: c }; }
      if (/^(requery|refresh|undo|recalc|repaint|setfocus)$/.test(k)) { return this.meth(o, n, [], f); }
      if (k === "recordset" || k === "recordsetclone") { throw Bad(NOPE + "Me." + n, this.line); }
      c = Lab.look(st, o.f)(n); if (c !== undefined) { return c; }
      throw Bad("Method or data member not found: " + n, this.line);
    }
    if (o.is === "ctl") {
      if (k === "value") { r = Lab.ctlValue(st, o.f, o.c); return r === undefined ? null : r && r.bad ? null : r; } if (k === "enabled") { return !o.c.dis; } if (k === "visible") { return !o.c.inv; } if (k === "locked") { return !!o.c.lk; } if (k === "caption") { return o.c.l; } if (k === "name") { return o.c.n; } if (k === "oldvalue") { r = Lab.formNow(st, o.f); c = r.l.f.map(function (x) { return low(x.n); }).indexOf(low(o.c.src)); return c < 0 ? null : S.inn(r.l.f[c].t, r.r[c]); } if (k === "backcolor" || k === "forecolor") { return o.c[k] || 0; }
      if (/^(setfocus|undo|requery)$/.test(k)) { return this.meth(o, n, [], f); }
      throw Bad("Method or data member not found: " + n, this.line);
    }
    if (o.is === "err") { c = this.err || { number: 0, description: "" }; if (k === "number" || k === "description") { return c[k]; } if (k === "clear") { this.err = null; return undefined; } }
    if (o.is === "db") { if (k === "recordsaffected") { return this.hit || 0; } return this.meth(o, n, [], f); }
    if (o.is === "rs") { if (k === "eof") { return o.r.eof; } if (k === "bof") { return o.r.bof; } if (k === "recordcount") { return o.r.r.length; } if (k === "nomatch") { return !!o.r.nm; } return this.meth(o, n, [], f); }
    if (o.is === "qd" || o.is === "docmd" || o.is === "debug") { return this.meth(o, n, [], f); }
    throw Bad(NOPE + n, this.line);
  };
  Prog.prototype.put = function (x, v, f, set) {   // an assignment
    var n, o, k, r, st = this.st, c;
    if (x.k === "name") {
      n = low(x.n); o = f.v[n] || this.g[n];
      if (o) { if (o.c) { throw Bad("Assignment to constant not permitted: " + x.n, this.line); } if (isObj(v) && !set) { throw Run(91, "Object variable or With block variable not set. Use Set for an object."); } o.v = isObj(v) || v === undefined ? v : fit(o.t, v); return; }
      if (this.form && (c = Lab.ctl(this.form, x.n))) { this.put({ k: "dot", o: { k: "me" }, n: x.n }, v, f); return; }
      f.v[n] = { v: v }; return;
    }
    if (x.k === "call" && x.f.k === "dot" && low(x.f.n) === "parameters") { o = this.look(x.f.o, f); o.p[str(this.val(x.a[0], f))] = v; return; }
    if (x.k === "call") { o = this.look(x, f); if (isObj(o) && o.is === "field") { o.put(v); return; } throw Bad(NOPE + "this assignment", this.line); }
    if (x.k !== "dot") { throw Bad("Syntax error", this.line); }
    if (x.x) { o = this.look(x, f); if (isObj(o) && o.is === "ctl") { this.setCtl(o, v); return; } if (isObj(o) && o.is === "field") { o.put(v); return; } if (this.look(x.o, f).is === "tempvars") { st.tv[x.n] = S.out(v); return; } throw Run(438, "Object doesn't support this property or method"); }
    o = this.look(x.o, f); k = low(x.n);
    if (isObj(o) && o.is === "form") {
      r = Lab.formRun(st, o.f);
      if (k === "filter") { r.fs = str(v); if (r.flt) { r.flt = r.fs; } return; }
      if (k === "filteron") { if (num(v)) { r.flt = r.fs || ""; r.at = 0; c = Lab.formRows(st, o.f).bad; if (c) { r.flt = ""; throw Run(/Parameter/.test(c) ? 2465 : 3075, /quotation|expects|operator/i.test(c) ? "Syntax error in the filter: " + r.fs : c); } if (!r.flt) { delete r.flt; } } else { delete r.flt; } return; }
      if (k === "caption") { o.f.t = str(v); return; } if (k === "orderby") { r.sort = str(v); return; } if (k === "orderbyon") { return; } if (k === "recordsource") { o.f.of = str(v); return; }
      if (k === "dirty") { if (!num(v)) { c = Lab.saveRec(st, o.f); if (c) { throw Run(2101, c); } } return; }
      c = Lab.ctl(o.f, x.n); if (c) { this.setCtl({ f: o.f, c: c }, v); return; }
      throw Bad("Method or data member not found: " + x.n, this.line);
    }
    if (isObj(o) && o.is === "ctl") {
      if (k === "value") { this.setCtl(o, v); return; }
      c = { enabled: ["dis", 1], visible: ["inv", 1], locked: ["lk", 0] }[k];
      if (c) { if (!!num(v) !== !!c[1]) { o.c[c[0]] = true; } else { delete o.c[c[0]]; } return; }
      if (k === "caption") { o.c.l = str(v); return; } if (k === "backcolor" || k === "forecolor") { o.c[k] = num(v); return; }
      throw Bad(NOPE + x.n, this.line);
    }
    if (isObj(o) && o.is === "field" && k === "value") { o.put(v); return; }
    throw Run(438, "Object doesn't support this property or method");
  };
  Prog.prototype.setCtl = function (o, v) {   // code can write in a locked box, and it does not start the events of the box
    var st = this.st, r = Lab.formRun(st, o.f), w, i, y, c = o.c;
    if (/^=/.test(c.src || "")) { throw Run(2448, "You can't assign a value to this object."); }
    if (!c.src) { r.un[c.n] = v === null || v === undefined ? "" : S.out(v); return; }
    w = Lab.formNow(st, o.f); i = w.l.f.map(function (x) { return low(x.n); }).indexOf(low(c.src)); if (i < 0) { throw Run(2465, "There is no field " + c.src + "."); }
    if (w.l.f[i].t === "auto") { throw Run(2448, "You can't assign a value to this object."); }
    y = S.fit(w.l.f[i], v === undefined ? null : S.out(v)); if (y.bad) { throw Run(2113, "The value you entered isn't valid for this field."); }
    if (w.i < 0) { r.nw = true; } r.d[w.l.f[i].n] = y.v === null ? "" : w.l.f[i].t === "yesno" ? y.v : String(y.v);
  };
  Prog.prototype.meth = function (o, n, a, f) {   // a method
    var k = low(n), st = this.st, v, no, r, self = this, c, w;
    function out(t, num2) { if (t) { throw Run(num2 || 2501, t); } }
    if (!isObj(o)) { if (o === undefined) { throw Run(91, "Object variable or With block variable not set"); } throw Run(424, "Object required"); }
    if (o.is === "docmd") {
      if (k === "openform") { v = this.args(a, f, ["FormName", "View", "FilterName", "WhereCondition", "DataMode", "WindowMode", "OpenArgs"]); w = v[3] === undefined || v[3] === null ? "" : Lab.inlineForms(st, str(v[3]).replace(/^=/, ""), {}); no = Lab.openForm(st, str(v[0]), w, v[4] === 0 ? "add" : ""); if (no) { throw Run(/misspelled/.test(no) ? 2102 : /canceled/.test(no) ? 2501 : 3075, no); } return; }
      if (k === "openreport") { v = this.args(a, f, ["ReportName", "View", "FilterName", "WhereCondition", "WindowMode", "OpenArgs"]); r = Lab.get(st, "R:" + str(v[0])); if (!r) { throw Run(2103, "The report name '" + str(v[0]) + "' you entered in either the property sheet or macro is misspelled or refers to a report that doesn't exist."); } w = v[3] ? Lab.inlineForms(st, str(v[3]), {}) : ""; c = S.run("SELECT * FROM [" + r.of + "]" + (w ? " WHERE " + w : ""), Lab.db(st)); if (c.bad) { throw Run(3075, c.bad); } if (w) { r.flt = w; } else { delete r.flt; } Lab.did(st, v[1] === 2 || v[1] === 5 ? "openreport" : "print", { n: r.n, where: w, rows: c.r.length }); if (v[1] === 2 || v[1] === 5) { Lab.open(st, "R:" + r.n, "preview"); } else { Lab.say(st, "This page does not print. In Access, the report " + r.n + " would go to the printer now. Use acViewPreview to look at it first."); } return; }
      if (k === "openquery") { v = this.args(a, f); r = Lab.get(st, "Q:" + str(v[0])); if (!r) { throw Run(7874, "Microsoft Access can't find the object '" + str(v[0]) + "'."); } c = sqlRun(st, r.sql); if (c.act) { out(c.go(), 3022); Lab.did(st, "action", { n: r.n, act: c.act, rows: c.n }); } else { Lab.open(st, "Q:" + r.n, "data"); } return; }
      if (k === "close") { v = this.args(a, f, ["ObjectType", "ObjectName", "Save"]); if (v[1] !== undefined) { c = Lab.idOf(st, str(v[1])); if (c.charAt(0) === "F") { out(Lab.closeForm(st, c.slice(2))); } else if (c) { Lab.close(st, c); } } else if (this.form) { out(Lab.closeForm(st, this.form.n)); } else if (st.act) { Lab.close(st, st.act); } return; }
      if (k === "gotorecord") { v = this.args(a, f, ["ObjectType", "ObjectName", "Record", "Offset"]); r = v[1] ? Lab.get(st, "F:" + str(v[1])) : this.form || Lab.cur(st, "F"); if (!r) { throw Run(2046, "The command or action 'GoToRecord' isn't available now."); } out(Lab.moveTo(st, r, v[2] === 4 ? v[3] : ["prev", "next", "first", "last", "", "new"][v[2] === undefined ? 1 : v[2]]), 2105); return; }
      if (k === "runcommand") { v = this.args(a, f); r = this.form || Lab.cur(st, "F"); if (v[0] === 97) { out(r ? Lab.saveRec(st, r) : ""); return; } if (v[0] === 292) { Lab.formRun(st, r).d = {}; return; } if (v[0] === 223) { c = Lab.formNow(st, r); if (c.i < 0) { throw Run(2046, "The command or action 'DeleteRecord' isn't available now."); } out(Lab.del(st, c.l.t, c.r.src), 3200); return; } throw Bad(NOPE + "this command", this.line); }
      if (k === "runsql") { v = this.args(a, f); c = sqlRun(st, str(v[0])); if (!c.act) { throw Run(2342, "A RunSQL action requires an argument consisting of an SQL statement. A SELECT cannot run here."); } if (!st.nowarn) { if (Lab.ask("yesno", "You are about to " + { update: "update ", insert: "append ", "delete": "delete " }[c.act] + c.n + " row(s). Are you sure?") !== "Yes") { throw Run(2501, "The RunSQL action was canceled."); } } out(c.go(), 3022); this.hit = c.n; Lab.did(st, "action", { act: c.act, rows: c.n }); return; }
      if (k === "setwarnings") { v = this.args(a, f); if (num(v[0])) { delete st.nowarn; } else { st.nowarn = true; } return; }
      if (k === "runmacro") { v = this.args(a, f); r = Lab.get(st, "M:" + str(v[0])); if (!r) { throw Run(2485, "Microsoft Access cannot find the macro '" + str(v[0]) + "'."); } c = Lab.runActions(st, r.a, { f: this.form && this.form.n }); out(c.bad); return; }
      if (k === "applyfilter") { v = this.args(a, f, ["FilterName", "WhereCondition"]); this.put({ k: "dot", o: { k: "me" }, n: "Filter" }, str(v[1]), f); this.put({ k: "dot", o: { k: "me" }, n: "FilterOn" }, true, f); return; }
      if (k === "showallrecords") { r = this.form || Lab.cur(st, "F"); delete Lab.formRun(st, r).flt; return; }
      if (k === "requery" || k === "beep" || k === "hourglass" || k === "gotocontrol") { return; }
      if (k === "quit") { Lab.say(st, "Access would close now."); return; }
      throw Bad(NOPE + "DoCmd." + n, this.line);
    }
    if (o.is === "debug") { v = this.args(a, f); st.imm = (st.imm || []).concat([v.map(function (y) { return y === null ? "Null" : str(y); }).join(" ")]).slice(-40); return; }
    if (o.is === "form") { r = Lab.formRun(st, o.f); if (k === "undo") { r.d = {}; return; } if (k === "requery") { r.at = 0; return; } if (/^(refresh|recalc|repaint|setfocus)$/.test(k)) { return; } if (k === "controls") { v = str(this.val(a[0], f)); c = Lab.ctl(o.f, v); if (!c) { throw Run(2465, "Microsoft Access can't find the field '" + v + "' referred to in your expression."); } return { is: "ctl", f: o.f, c: c }; } }
    if (o.is === "ctl") { if (k === "setfocus") { st.focus = o.c.n; return; } if (k === "undo") { delete Lab.formRun(st, o.f).d[o.c.src]; return; } if (k === "requery") { return; } }
    if (o.is === "err") { if (k === "clear") { this.err = null; return; } if (k === "raise") { v = this.args(a, f, ["Number", "Source", "Description"]); throw Run(num(v[0]), v[2] ? str(v[2]) : "Application-defined or object-defined error"); } }
    if (o.is === "db") {
      if (k === "execute") { v = this.args(a, f); c = Lab.get(st, "Q:" + str(v[0])); r = sqlRun(st, c ? c.sql : str(v[0])); if (!r.act) { throw Run(3065, "Cannot execute a select query."); } no = r.go(); this.hit = no ? 0 : r.n; if (no && v[1] === 128) { throw Run(3022, no); } if (!no) { Lab.did(st, "action", { act: r.act, rows: r.n }); } return; }
      if (k === "openrecordset") { v = this.args(a, f); c = Lab.get(st, "Q:" + str(v[0])); return { is: "rs", r: new Rs(st, c ? c.sql : str(v[0])) }; }
      if (k === "createquerydef") { v = this.args(a, f); return { is: "qd", sql: str(v[1]), p: {} }; }
      if (k === "close") { return; }
      throw Bad(NOPE + n, this.line);
    }
    if (o.is === "qd") { if (k === "openrecordset") { return { is: "rs", r: new Rs(st, o.sql, o.p) }; } if (k === "execute") { r = sqlRun(st, o.sql, o.p); if (!r.act) { throw Run(3065, "Cannot execute a select query."); } out(r.go(), 3022); this.hit = r.n; Lab.did(st, "action", { act: r.act, rows: r.n }); return; } if (k === "recordsaffected") { return this.hit || 0; } if (k === "close") { return; } if (k === "parameters") { v = str(this.val(a[0], f)); return o.p[v]; } }
    if (o.is === "rs") {
      r = o.r;
      function on() { if (r.eof || r.bof) { throw Run(3021, "No current record."); } }
      if (k === "movenext") { if (r.eof) { throw Run(3021, "No current record."); } r.i++; r.eof = r.i >= r.r.length; return; }
      if (k === "moveprevious") { r.i--; r.bof = r.i < 0; return; }
      if (k === "movefirst" || k === "movelast") { if (!r.r.length) { throw Run(3021, "No current record."); } r.i = k === "movefirst" ? 0 : r.r.length - 1; r.eof = r.bof = false; return; }
      if (k === "close") { return; } if (k === "fields") { return r.field(str(this.val(a[0], f))); }
      if (k === "edit") { on(); r.ed = {}; r.nw = false; return; } if (k === "addnew") { r.ed = {}; r.nw = true; return; }
      if (k === "update") { if (!r.ed) { throw Run(3020, "Update or CancelUpdate without AddNew or Edit."); } if (!r.t) { throw Run(3027, "Cannot update. Database or object is read-only."); } v = {}; Object.keys(r.ed).forEach(function (y) { v[y] = r.ed[y] === null ? "" : r.ed[y]; }); out(Lab.put(st, r.t, r.nw ? -1 : r.r[r.i].src, v), 3022); if (!r.nw) { Object.keys(r.ed).forEach(function (y) { r.r[r.i][r.f.map(function (z) { return z.n; }).indexOf(y)] = r.ed[y]; }); } r.ed = null; return; }
      if (k === "delete") { on(); out(Lab.del(st, r.t, r.r[r.i].src), 3200); c = r.r[r.i].src; r.r.forEach(function (y) { if (y.src > c) { y.src--; } }); return; }
      if (k === "findfirst") { v = this.args(a, f); c = S.rowTest(str(v[0]), { n: "", f: r.f, r: r.r }, Lab.db(st)); if (c.bad) { throw Run(3077, "Syntax error in expression: " + str(v[0])); } w = r.r.map(function (y) { return c.test(y); }).indexOf(true); r.nm = w < 0; if (w >= 0) { r.i = w; r.eof = r.bof = false; } return; }
    }
    throw Run(438, "Object doesn't support this property or method: " + n);
  };
  Prog.prototype.stmt = function (s, f) {   // a Sub, or a method, with or without brackets
    var x = s.a, a = s.v || [], p, v;
    if (x.k === "call" && !s.v) { a = x.a; x = x.f; }
    if (x.k === "name") {
      p = this.find(x.n);
      if (p) { v = this.args(a, f, p.a.map(function (y) { return y.n; })); this.call(p, v); return; }
      if (same(x.n, "msgbox")) { this.msg(this.args(a, f, ["Prompt", "Buttons", "Title"])); return; }
      if (same(x.n, "beep")) { return; }
      if (S.FN[low(x.n)] || same(x.n, "inputbox")) { this.func(low(x.n), x.n, a, f); return; }
      throw Bad("Sub or Function not defined: " + x.n, this.line);
    }
    if (x.k === "dot") { this.meth(this.look(x.o, f), x.n, a, f); return; }
    throw Bad("Syntax error. This line does nothing.", this.line);
  };

  function go(st, home, name, args) {   // runs a procedure of a module or a form -> {bad, line} or {back: values of the arguments, v: the answer}
    var p, pr, back = [], v, was = st.step;
    try {
      p = new Prog(st, home); pr = p.find(name);
      if (!pr) { return { none: true }; }
      p.compile(pr);
      if (st.step) { st.trace = []; st.trt = "Step Into: " + pr.n; }
      v = p.call(pr, args || [], back);
      return { v: v, back: back, hit: p.hit };
    } catch (e) {
      if (e.comp) { return { bad: "Compile error" + (e.line ? " in line " + e.line : "") + ": " + e.message.replace(/^Compile error: /, ""), line: e.line, keep: true, comp: true }; }
      if (e.num !== undefined) { return { bad: "Run-time error '" + e.num + "'" + (p && p.line ? " in line " + p.line : "") + ": " + e.message, line: p && p.line, keep: true }; }
      if (e.need) { throw e; }
      throw e;
    }
  }
  Lab.fns = function (st) {   // the functions of the modules, for queries and macros
    var out = {};
    if (st.busyfn) { return out; }
    (st.C || []).forEach(function (c) { var m; try { m = parse(c.v); } catch (e) { return; } m.p.forEach(function (p) { if (p.fn && !p.priv) { out[p.n] = function (a) { var r; r = go(st, "C:" + c.n, p.n, a); if (r.bad) { throw S.err("#Error in " + p.n + ". " + r.bad); } return r.v === undefined ? null : r.v; }; out[p.n].kind = { string: "text", "boolean": "yesno", date: "date", currency: "money" }[p.t] || (p.t && p.t !== "variant" ? "number" : "text"); } }); });
    return out;
  };
  var EV = { "On Click": ["Click", ""], "Before Update": ["BeforeUpdate", "Cancel As Integer"], "After Update": ["AfterUpdate", ""], "On Open": ["Open", "Cancel As Integer"], "On Load": ["Load", ""], "On Current": ["Current", ""] };
  function procName(c, e) { return (c ? c.n.replace(/\W/g, "_") : "Form") + "_" + EV[e][0]; }
  Lab.code = function (st, f, c, e, h) {
    if (!h) { return null; }
    var r = go(st, "F:" + f.n, procName(c, e), EV[e][1] ? [0] : []);
    if (r.none) { return bad("There is no Sub " + procName(c, e) + " in the code of the form. Check its name."); }
    if (r.bad) { return r; }
    return EV[e][1] && num(r.back[0]) ? { stop: true } : {};
  };

  /* ---------- The editor ---------- */
  Lab.READ.push(function (st, base) { st.C = (base.modules || []).map(function (m) { return { n: m.name, v: m.code || "" }; }); });
  Lab.VIEW.C = [["code", "Code"]];
  Lab.VIEW.F.forEach(function (x) { var next = x[2]; x[2] = function (st) { var no = next(st); if (!no) { delete st.cod; } return no; }; });   // a click on a view closes the code
  function form(st) { var f = Lab.cur(st, "F"); return f && st.cod === st.act ? f : null; }
  function isCode(st) { return !!Lab.cur(st, "C") || !!form(st); }
  Lab.text = (function (next) { return function (st, kind, v, of) { var c; if (kind !== "Code") { return next ? next(st, kind, v, of) : null; } c = of ? Lab.get(st, "C:" + of) || Lab.get(st, "F:" + of) : Lab.cur(st, "C") || form(st); if (!c) { return bad("Open a module first."); } if (c.v !== undefined) { c.v = v; } else { c.code = v; } return "The code is changed."; }; }(Lab.text));
  Lab.draw.C = function (st) { return Lab.editor("Code", "Module " + Lab.cur(st, "C").n, Lab.cur(st, "C").v); };
  Lab.draw.F = (function (next) { return function (st) { var f = form(st); return f ? Lab.editor("Code", "Code of " + f.n + " (Form_" + f.n + ")", f.code || "") : next(st); }; }(Lab.draw.F));
  Lab.under = (function (next) { return function (st) { return (next ? next(st) : "") + (st.imm && st.imm.length ? '<div class="acx-imm"><p><strong>Immediate Window</strong></p><pre>' + st.imm.map(Lab.esc).join("\n") + "</pre></div>" : ""); }; }(Lab.under));
  cmd("newmod", "Create Module", "code", { tip: "Create > Macros & Code > Module", go: function (st) { var n = 1; while (Lab.get(st, "C:Module" + n)) { n++; } st.C.push({ n: "Module" + n, v: "Option Compare Database\nOption Explicit\n\n" }); Lab.open(st, "C:Module" + n, "code"); return "An empty module. Type your code under Option Explicit."; } });
  cmd("savec", "Save As", "copy", { on: Lab.on("C"), f: function (st) { return [{ k: "Name", t: "text", v: /^Module\d+$/.test(Lab.cur(st, "C").n) ? "" : Lab.cur(st, "C").n }]; }, go: function (st, v) { var n = v.Name.trim(), p; if (!n) { return bad("Type a name."); } if (Lab.get(st, "C:" + n) && !same(n, Lab.cur(st, "C").n)) { return bad("There is already a module with the name " + n + "."); } try { p = parse(Lab.cur(st, "C").v).p.some(function (x) { return same(x.n, n); }); } catch (e) { p = false; } if (p) { return bad("A module and a procedure in it must not have the same name. Choose another name."); } Lab.rename(st, st.act, n); return "The module is saved as " + n + "."; } });
  cmd("codeview", "View Code", "code", { on: function (st) { return !!Lab.cur(st, "F") && !form(st) && !st.mac; }, tip: "Form Design > Tools > View Code", go: function (st) { st.cod = st.act; if (st.view === "form") { st.view = "layout"; } return "This is the code of the form."; } });
  cmd("codeend", "Close Code", "form", { on: function (st) { return !!form(st); }, tip: "Close the Visual Basic Editor, or press Alt + F11", go: function (st) { delete st.cod; return "Back to the form."; } });
  cmd("builder", "Code Builder", "wizard", { on: function (st) { return Lab.on("F", ["layout"])(st) && !form(st) && !st.mac; }, tip: "Property Sheet > Event > the button with three dots > Code Builder", f: function (st) { var f = Lab.cur(st, "F"); return [{ k: "Control", t: "pick", o: ["Form"].concat(f.c.filter(function (c) { return c.k !== "label" && c.k !== "image"; }).map(function (c) { return c.n; })) }, { k: "Event", t: "pick", o: Object.keys(EV), note: "On Click is for a button. On Open, On Load and On Current are for the form." }]; }, go: function (st, v) {
    var f = Lab.cur(st, "F"), c = v.Control === "Form" ? null : Lab.ctl(f, v.Control), n;
    if ((v.Event === "On Click") !== !!(c && c.k === "button") && !(/Update/.test(v.Event) && !(c && c.k === "button")) && !(!c && /^On (Open|Load|Current)$/.test(v.Event))) { return bad((c ? c.n : "The form") + " does not have the event " + v.Event + " here."); }
    (c || f).ev = (c || f).ev || {}; (c || f).ev[v.Event] = { v: 1 }; n = procName(c, v.Event);
    if (!new RegExp("\\bsub\\s+" + n + "\\b", "i").test(f.code || "")) { f.code = (f.code || "Option Compare Database\nOption Explicit").replace(/\s+$/, "") + "\n\nPrivate Sub " + n + "(" + EV[v.Event][1] + ")\n\nEnd Sub\n"; }
    st.cod = st.act; return "Access wrote the first and the last line of " + n + ". Type your code between them.";
  } });
  function subs(st) { try { return parse(Lab.cur(st, "C").v).p.filter(function (p) { return !p.a.length; }).map(function (p) { return p.n; }); } catch (e) { return []; } }
  cmd("runsub", "Run Sub", "run", { on: Lab.on("C"), tip: "Click in the Sub, and press F5", f: function (st) { var l = subs(st); return l.length > 1 ? [{ k: "Name", t: "pick", o: l }] : []; }, go: function (st, v) {
    var c = Lab.cur(st, "C"), l = subs(st), r, p;
    if (!l.length) { try { p = parse(c.v); } catch (e) { if (!e.comp) { throw e; } return { bad: "Compile error" + (e.line ? " in line " + e.line : "") + ": " + e.message, keep: true }; } return bad(p.p.length ? "A Sub with arguments cannot run by itself. Test it in the Immediate Window." : "There is no Sub in this module yet."); }
    r = Lab.act(st, function () { return go(st, "C:" + c.n, v.Name || l[0]); }); Lab.did(st, "runsub", { n: v.Name || l[0], ok: !r.bad });
    return r.bad ? r : Lab.lastSaid || (v.Name || l[0]) + " ran.";
  } });
  cmd("compile", "Compile", "find", { on: isCode, tip: "Debug > Compile", go: function (st) { var p; try { p = new Prog(st, form(st) ? st.cod : st.act); p.compile(); } catch (e) { if (!e.comp) { throw e; } Lab.did(st, "compile", { ok: false }); return { bad: "Compile error" + (e.line ? " in line " + e.line : "") + ": " + e.message, keep: true }; } Lab.did(st, "compile", { ok: true }); return "No mistakes in the spelling and the form of the code. It can still do the wrong thing, so test it."; } });
  cmd("into", "Step Into", "order", { on: isCode, lit: function (st) { return !!st.step; }, tip: "Set a breakpoint (F9), and press F8", go: function (st) { if (st.step) { delete st.step; delete st.trace; } else { st.step = true; } return st.step ? "Run the code now. You will see each line, and the values of the variables." : "Step Into is off."; } });
  cmd("immediate", "Immediate Window", "sheet", { on: Lab.on("C"), tip: "Ctrl + G", f: function () { return [{ k: "Type", t: "text", v: "? ", note: "Start with ? to see an answer, such as ? 5 * 20" }]; }, go: function (st, v) {
    var s = v.Type.trim(), q = /^\?\s*(.+)$/.exec(s), c = Lab.cur(st, "C"), p, r, l;
    if (!s || s === "?") { return bad("Type something, such as ? 5 * 20."); }
    try { p = new Prog(st, "C:" + c.n); l = parse("Sub Now_()\n" + (q ? "Debug.Print " + q[1] : s) + "\nEnd Sub").p[0]; st.imm = (st.imm || []).concat([s]); p.mod.p.push(l); p.compile(l); p.call(l, []); } catch (e) { if (e.need) { throw e; } if (!e.comp && e.num === undefined) { throw e; } return bad(e.comp ? "Compile error: " + e.message : "Run-time error '" + e.num + "': " + e.message); }
    Lab.did(st, "immediate", { q: s, a: st.imm[st.imm.length - 1] }); return q ? st.imm[st.imm.length - 1] : "Done.";
  } });
  cmd("convert", "Convert Macros to Visual Basic", "code", { on: Lab.on("M"), tip: "Macro Design > Tools > Convert Macros to Visual Basic", go: function (st) {
    var m = Lab.cur(st, "M"), n = m.n.replace(/\W/g, "_"), l = ["Option Compare Database", "", "'------------------------------", "' " + m.n, "'------------------------------", "Function " + n + "()", "On Error GoTo " + n + "_Err", ""], q = function (s) { return /^=/.test(s || "") ? s.slice(1) : '"' + String(s || "").replace(/"/g, '""') + '"'; };
    function list(a, pre) { a.forEach(function (x) { var v = x.v || {}; if (x.a === "If") { l.push(pre + "If (" + x.c + ") Then"); list(x.t || [], pre + "    "); if (x.e) { l.push(pre + "Else"); list(x.e, pre + "    "); } l.push(pre + "End If"); return; } l.push(pre + ({ OpenForm: "DoCmd.OpenForm " + q(v["Form Name"]) + ", acNormal, \"\", " + q(v["Where Condition"]) + ", , acNormal", MessageBox: "Beep\n" + pre + "MsgBox " + q(v.Message) + ", vbOKOnly, " + q(v.Title), GoToRecord: "DoCmd.GoToRecord , \"\", ac" + ({ New: "NewRec", "Go To": "GoTo" }[v.Record] || v.Record), OpenReport: "DoCmd.OpenReport " + q(v["Report Name"]) + ", acViewPreview, \"\", " + q(v["Where Condition"]), CloseWindow: "DoCmd.Close , \"\"", OpenQuery: "DoCmd.OpenQuery " + q(v["Query Name"]), SaveRecord: "DoCmd.RunCommand acCmdSaveRecord" }[x.a] || "' " + x.a)); }); }
    list(m.a, "    ");
    l = l.concat(["", n + "_Exit:", "    Exit Function", "", n + "_Err:", "    MsgBox Err.Description", "    Resume " + n + "_Exit", "", "End Function"]);
    n = "Converted Macro- " + m.n; if (Lab.get(st, "C:" + n)) { return bad("There is already a module " + n + "."); }
    st.C.push({ n: n, v: l.join("\n").replace(/^\s*Beep\n/gm, "    Beep\n") }); Lab.open(st, "C:" + n, "code"); return "The new module is " + n + ". The macro is still there.";
  } });
  Lab.CHECK.x_call = function (c, st) {   // a function gives the right answers
    var h = st.C.filter(function (m) { try { return parse(m.v).p.some(function (p) { return p.fn && same(p.n, c.fn); }); } catch (e) { return new RegExp("function\\s+" + c.fn + "\\b", "i").test(m.v); } })[0], no = "";
    if (!h) { return [false, "no function " + c.fn]; }
    c.cases.forEach(function (k) { var a, r; if (no) { return; } a = k[0].map(function (v) { return typeof v === "string" && /^#.*#$/.test(v) ? S.toDate(v.slice(1, -1)) : v; }); r = go(Lab.copy(st), "C:" + h.n, c.fn, a); if (r.bad) { no = r.bad; } else { r = S.out(r.v); if (!(typeof r === "number" && typeof k[1] === "number" ? Math.abs(r - k[1]) < 0.005 : r === k[1])) { no = c.fn + "(" + k[0].map(function (v) { return typeof v === "string" && !/^#/.test(v) ? '"' + v + '"' : v === null ? "Null" : v; }).join(", ") + ") gives " + (r === null || r === "" ? "nothing" : r) + ", and not " + k[1]; } } });
    return [!no, no];
  };
  Object.assign(Lab, { vbaRun: go, vbaParse: parse });
}());
