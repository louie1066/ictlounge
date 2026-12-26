/* PowerPoint Expert, Section 9: runs a small part of VBA on the slides of the page. It comes after js/powerpoint-expert.js. The reading part (lex, parse, X) is the one of Access Expert (js/access-vba.js).

   What runs: Option Explicit, Sub and Function, Dim, Const, Set, If, Select Case, For, For Each, Do and While loops, With, Exit, MsgBox, InputBox, Debug.Print, text functions (Len, UCase, LCase, Trim, Left, Right, Mid, InStr, Replace, Split) and these objects of PowerPoint:
   ActivePresentation (Slides, Name, SlideMaster.CustomLayouts, SlideShowWindow.View), Slides (Count, AddSlide, FindBySlideID is missing), Slide (SlideIndex, Shapes, Delete, Duplicate, MoveTo), Shapes (Count, HasTitle, Title, AddTextbox, AddShape),
   Shape (Name, Type, HasTextFrame, TextFrame.HasText, TextFrame.TextRange, AlternativeText, Left, Top, Width, Height, Fill.ForeColor.RGB, Visible, Delete), TextRange (Text, Font.Size, Font.Name, Font.Bold, Font.Color.RGB). Points: 28.35 for a centimetre. Anything else gets: "This page cannot run it."
   Presentation: "vbc" the code, "vbo" what MsgBox and Debug.Print said, "vbr": {name of a Sub: how many times it ran without an error}, "vba" the answers for InputBox. Object: "mac" the macro of a button (Insert > Action > Run macro).
   Lines: "[Code: line \u00a6 line]", "[Run Hello: line \u00a6 line]", "[Run Ask with answers Rosa / 3: line \u00a6 line]", "[Run macro of Rounded Rectangle 1, slide 1: Hello]".
   Checks: "code": "has" and "lacks" (words in the code, spaces do not count), "compile": true; "ran": "sub"; "said": "has"; "vbtest": "sub", "slides" (other slides to run it on), "ans", "said": [words], "want": [[slide, box or object, words]]; "macro": "of", "is". */
(function () {
  "use strict";
  var ROOT = typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : {}, NODE = typeof module !== "undefined" && typeof require === "function";
  var M = NODE ? require("./powerpoint-expert.js") : ROOT.PowerPointMore, A = M.adv, E = M.exp, get = A.get, ppt = E.ppt, copy = E.copy, tidy = E.tidy;
  function low(t) { return String(t === undefined || t === null ? "" : t).toLowerCase(); }
  function same(a, b) { return low(a) === low(b); }
  var NOPE = "This is VBA, but this page cannot run it. Try it in PowerPoint: ";
  var CON = { vbokonly: 0, vbokcancel: 1, vbyesno: 4, vbyes: 6, vbno: 7, vbok: 1, vbcancel: 2, vbcritical: 16, vbquestion: 32, vbexclamation: 48, vbinformation: 64, vbcrlf: "\n", vbnewline: "\n", vbcr: "\n", vblf: "\n", vbnullstring: "", vbtab: "\t", vbred: 255, vbgreen: 65280, vbblue: 16711680, vbblack: 0, vbwhite: 16777215, vbyellow: 65535,
    msotrue: -1, msofalse: 0, msoautoshape: 1, msochart: 3, msogroup: 6, msoline: 9, msopicture: 13, msoplaceholder: 14, msomedia: 16, msotextbox: 17, msotable: 19, msoshaperectangle: 1, msoshaperoundedrectangle: 5, msoshapeoval: 9, msotextorientationhorizontal: 1, pplayouttitle: 1, pplayouttext: 2, pplayouttitleonly: 11, pplayoutblank: 12 };
  function Bad(t, line) { var e = new Error(t); e.comp = true; e.line = line; return e; }   // a compile error
  function Run(n, t) { var e = new Error(t); e.num = n; return e; }   // a run-time error
  var MIS = "Type mismatch";

  /* ---------- Reading ---------- */
  function lex(s, line) {
    var out = [], re = /\s+|(')|(\d+\.?\d*|\.\d+)[#&!%@]?|"((?:[^"]|"")*)"|#(\d[^#]*)#|\[([^\]]+)\]|([A-Za-z_\u00c0-\u024f][\w\u00c0-\u024f]*)\$?|(:=|<=|>=|<>|=<|=>|[-+*\/\\&<>=(),.!:;^?])/g, end = 0, m;
    s = s.replace(/[\u201c\u201d]/g, '"').replace(/[\u2018\u2019]/g, "'").replace(/\u00a0/g, " ");
    while (end < s.length) {
      re.lastIndex = end; m = re.exec(s);
      if (!m || m.index !== end) { throw Bad(s.charAt(end) === '"' ? "A quotation mark is missing. Text needs one at each end." : "Syntax error near " + s.slice(end, end + 12), line); }
      if (m[1]) { break; }
      end = re.lastIndex;
      if (m[2] !== undefined) { out.push({ k: "n", v: Number(m[2]) }); } else if (m[3] !== undefined) { out.push({ k: "s", v: m[3].replace(/""/g, '"') }); } else if (m[4] !== undefined) { throw Bad(NOPE + "dates", line); } else if (m[5] !== undefined) { out.push({ k: "w", v: m[5], b: true, sp: /\s/.test(s.charAt(m.index - 1)) }); } else if (m[6]) { out.push({ k: "w", v: m[6], sp: /\s/.test(s.charAt(m.index - 1)) }); } else if (m[7]) { out.push({ k: "o", v: m[7] === "=<" ? "<=" : m[7] === "=>" ? ">=" : m[7], sp: m.index === 0 || /\s/.test(s.charAt(m.index - 1)) }); }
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
        if (!r) { throw Bad({ "if": "Block If without End If", select: "Select Case without End Select", "for": "For without Next", "do": "Do without Loop", "while": "While without Wend", "with": "With without End With", sub: "Expected End Sub", "function": "Expected End Function" }[until], own.l || own.n); }
        w = r.t[0].k === "w" && !r.t[0].b ? low(r.t[0].v) : "";
        if (w === "end" && r.t[1]) { if (word(r, 1, until)) { at++; closed = true; return b; } throw Bad((word(r, 1, "if") ? "End If without block If" : "Expected " + { "if": "End If", select: "End Select", "for": "Next", "do": "Loop", sub: "End Sub", "function": "End Function", "while": "Wend", "with": "End With" }[until] + " before this line"), r.n); }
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
      if (w === "for") { P.i++; if (P.word("each")) { P.i++; s.k = "each"; s.v = P.name(); if (!P.word("in")) { throw Bad("Expected: In", r.n); } P.i++; s.a = P.or(); P.done(); s.l = block(s, "for"); l = rows[at++]; if (l.t[1] && !same(l.t[1].v, s.v)) { throw Bad("Invalid Next control variable reference", l.n); } return s; } s.k = "for"; s.v = P.name(); P.need("="); s.a = P.or(); if (!P.word("to")) { throw Bad("Expected: To", r.n); } P.i++; s.b = P.or(); if (P.word("step")) { P.i++; s.s = P.or(); } P.done(); s.l = block(s, "for"); l = rows[at++]; if (l.t[1] && !same(l.t[1].v, s.v)) { throw Bad("Invalid Next control variable reference", l.n); } return s; }
      if (w === "do") { P.i++; s.k = "do"; if (P.word("while") || P.word("until")) { s.u = low(r.t[P.i++].v) === "until"; s.a = P.or(); } P.done(); s.l = block(s, "do"); l = rows[at++]; P = X(l, 1); if (P.word("while") || P.word("until")) { s.w = low(l.t[P.i++].v) === "until"; s.b = P.or(); } P.done(); return s; }
      if (w === "while") { P.i++; s.k = "do"; s.a = P.or(); P.done(); s.l = block(s, "while"); at++; return s; }
      if (w === "exit") { s.k = "exit"; s.v = low((r.t[1] || {}).v); return s; }
      if (w === "on") { P.i++; if (!P.word("error")) { throw Bad(NOPE + "On ... GoTo", r.n); } P.i++; s.k = "onerr"; if (P.word("resume")) { s.v = "next"; } else { P.i++; s.v = (r.t[P.i] || {}).v; } return s; }
      if (w === "resume") { s.k = "resume"; s.v = r.t[1] ? r.t[1].v : ""; return s; }
      if (w === "goto") { s.k = "goto"; s.v = (r.t[1] || {}).v; return s; }
      if (w === "with") { P.i++; s.k = "with"; s.a = P.or(); P.done(); s.l = block(s, "with"); return s; }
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
    P.type = function () { var a = P.t[P.i++]; if (!a || a.k !== "w") { throw no("Expected: a type, such as String or Long"); } a = a.v; if (sign(".")) { P.i++; a = P.t[P.i++].v; } if (!/^(string|integer|long|double|single|boolean|variant|object|byte|presentation|slides?|shapes?|textrange|textframe|customlayout|powerpoint\.\w+)$/i.test(a)) { throw no("User-defined type not defined: " + a); } return a; };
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
      if (t.k === "o") { if (t.v === "(") { a = P.or(); if (!sign(")")) { throw no("Expected: )"); } P.i++; return { k: "(", a: a }; } if (t.v === ".") { P.i--; return { k: "with" }; } throw no("Expected: expression, before " + t.v); }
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

  /* ---------- Values ---------- */
  function str(v) { return v === null || v === undefined ? "" : v === true ? "True" : v === false ? "False" : typeof v === "object" ? (function () { throw Run(438, "Object doesn't support this property or method"); }()) : typeof v === "number" ? String(Math.round(v * 1e10) / 1e10) : String(v); }
  function num(v) { if (v === undefined) { return 0; } if (typeof v === "boolean") { return v ? -1 : 0; } if (typeof v === "string") { if (/^\s*-?\d*\.?\d+\s*$/.test(v)) { return Number(v); } throw Run(13, MIS); } if (typeof v === "object") { throw Run(13, MIS); } return v; }
  function zero(t) { return /^(integer|long|double|single|byte)$/.test(t || "") ? 0 : t === "string" ? "" : t === "boolean" ? false : undefined; }
  function fit(t, v) { if (/^(integer|long|byte)$/.test(t || "")) { return Math.round(num(v)); } if (/^(double|single)$/.test(t || "")) { return num(v); } if (t === "string") { return str(v); } if (t === "boolean") { return !!num(v); } return v; }
  function comp(a, b) { if (a === undefined) { a = typeof b === "string" ? "" : 0; } if (b === undefined) { b = typeof a === "string" ? "" : 0; } if (typeof a === "string" && typeof b === "string") { return a < b ? -1 : a > b ? 1 : 0; } a = num(a); b = num(b); return Math.abs(a - b) < 1e-9 ? 0 : a < b ? -1 : 1; }   // capital letters count, as in PowerPoint without Option Compare Text
  function test(o, a, b) { var c = comp(a, b); return o === "=" ? c === 0 : o === "<>" ? c !== 0 : o === "<" ? c < 0 : o === ">" ? c > 0 : o === "<=" ? c <= 0 : c >= 0; }
  function isObj(v) { return !!v && typeof v === "object"; }
  var FN = { len: function (a) { return str(a[0]).length; }, ucase: function (a) { return str(a[0]).toUpperCase(); }, lcase: function (a) { return str(a[0]).toLowerCase(); }, trim: function (a) { return str(a[0]).trim(); }, left: function (a) { return str(a[0]).slice(0, num(a[1])); }, right: function (a) { var n = num(a[1]); return n ? str(a[0]).slice(-n) : ""; },
    mid: function (a) { return a[2] === undefined ? str(a[0]).slice(num(a[1]) - 1) : str(a[0]).substr(num(a[1]) - 1, num(a[2])); }, instr: function (a) { return a.length > 2 ? str(a[1]).indexOf(str(a[2]), num(a[0]) - 1) + 1 : str(a[0]).indexOf(str(a[1])) + 1; }, replace: function (a) { return str(a[0]).split(str(a[1])).join(str(a[2])); }, val: function (a) { return parseFloat(str(a[0])) || 0; }, cstr: function (a) { return str(a[0]); }, cint: function (a) { return Math.round(num(a[0])); }, clng: function (a) { return Math.round(num(a[0])); }, int: function (a) { return Math.floor(num(a[0])); }, abs: function (a) { return Math.abs(num(a[0])); }, isnumeric: function (a) { return typeof a[0] === "number" || /^\s*-?\d*\.?\d+\s*$/.test(str(a[0])); },
    chr: function (a) { return String.fromCharCode(num(a[0])); }, rgb: function (a) { return num(a[0]) + num(a[1]) * 256 + num(a[2]) * 65536; }, split: function (a) { return { is: "array", l: str(a[0]).split(a[1] === undefined ? " " : str(a[1])) }; }, array: function (a) { return { is: "array", l: a.slice() }; }, ubound: function (a) { if (!isObj(a[0]) || a[0].is !== "array") { throw Run(13, MIS); } return a[0].l.length - 1; }, lbound: function () { return 0; }, iif: function (a) { return num(a[0]) ? a[1] : a[2]; } };

  /* ---------- The slides as objects. A slide is {is: "slide", id}: its data is in p.s ---------- */
  var CM = 28.3465, SIZE = { title: 44, subtitle: 24, body: 28, body2: 28 };
  function hexRgb(h) { return parseInt(h.slice(1, 3), 16) + parseInt(h.slice(3, 5), 16) * 256 + parseInt(h.slice(5, 7), 16) * 65536; }
  function nearest(n, list) { var c = [n & 255, n >> 8 & 255, n >> 16 & 255], best = "", most = 1e9; Object.keys(list).forEach(function (k) { var h = list[k], d = [1, 3, 5].reduce(function (q, i, j) { var v = parseInt(h.slice(i, i + 2), 16) - c[j]; return q + v * v; }, 0); if (d < most) { most = d; best = k; } }); return best; }
  var INK = { darkred: "#c00000", red: "#ff0000", orange: "#ffc000", yellow: "#ffff00", lightgreen: "#92d050", green: "#00b050", lightblue: "#00b0f0", blue: "#0070c0", darkblue: "#002060", purple: "#7030a0", lightgrey: "#bfbfbf" }, FACES = { aptos: "Aptos", arial: "Arial", calibri: "Calibri", comic: "Comic Sans MS", georgia: "Georgia", impact: "Impact", times: "Times New Roman", verdana: "Verdana" };
  A.set("object", "vf", "Font of the words", { fits: function (p) { return !!p.shape; }, v: FACES });
  function boxesOf(s) { return ["title", "subtitle", "body", "body2"].filter(function (b) { return b in s.text; }); }
  function lookSet(k, key, v) { var l = k.split(" ").filter(function (w) { return w && (key === "b" ? w !== "b" && w !== "b:off" : w.indexOf(key + ":") !== 0); }); if (v && !(key === "f" && v === "aptos")) { l.push(key === "b" ? "b" : key + ":" + v); } return l.map(function (w, i) { var r = ["b", "i", "u", "f", "s", "c", "h"].indexOf(w.split(":")[0]); return [r < 0 ? 9 : r, i, w]; }).sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; }).map(function (x) { return x[2]; }).join(" "); }   // always in the order of js/word-course.js
  function lookGet(s, b, key) { var f = (s.fmt[b] || [])[0], k = f && Array.isArray(f[0]) && f[0][0] ? f[0][0][1] : "", m = key === "b" ? /(^| )b( |$)/.exec(k) : new RegExp("(?:^| )" + key + ":(\\S+)").exec(k); return key === "b" ? !!m : m ? m[1] : ""; }
  function setLook(s, b, key, v) {
    var fmt = copy(s.fmt), lines = (s.text[b] || "").split("\n");
    fmt[b] = lines.map(function (t, i) { var f = (fmt[b] || [])[i] || [0, ""], p = Array.isArray(f[0]) ? f[0] : [[t.length, ""]]; return [p.map(function (x) { return [x[0], lookSet(x[1], key, v)]; }), f[1] || ""]; });
    return ppt().withFmt(s, fmt, s.pics);
  }
  function setWords(s, b, t) {   // new words keep the look of the first letter
    var f = (s.fmt[b] || [])[0], k = f && Array.isArray(f[0]) && f[0][0] ? f[0][0][1] : "", z = ppt().withText(s, b, t), fmt;
    if (!k) { return z; }
    fmt = copy(z.fmt); fmt[b] = t.split("\n").map(function (x) { return [[[x.length, k]], f[1] || ""]; });
    return ppt().withFmt(z, fmt, z.pics);
  }
  function uid(s) { return s._v || (s._v = ++uid.n); }
  uid.n = 0;

  function Prog(code, slides, opt) {
    var self = this;
    this.mod = parse(code); this.text = String(code).split("\n"); this.n = 0; this.out = []; this.jump = null; this.ans = (opt.ans || []).slice(); this.show = !!opt.show;
    this.g = opt.g || {}; this.list = slides.map(function (s) { return { s: s, k: {} }; });   // k: which objects are deleted
    this.mod.c.forEach(function (s) { if (s.k === "dim") { s.v.forEach(function (x) { if (!self.g[low(x.n)]) { self.g[low(x.n)] = { v: zero(x.t), t: x.t }; } }); } else if (s.k === "const") { self.g[low(s.v)] = { v: self.val(s.x, { v: {} }), c: true }; } });
  }
  Prog.prototype.find = function (n) { return this.mod.p.filter(function (p) { return same(p.n, n); })[0] || null; };
  Prog.prototype.compile = function () {   // names that are not declared, and double names
    var self = this, names0 = {};
    this.mod.p.forEach(function (p) { if (names0[low(p.n)]) { throw Bad("Ambiguous name detected: " + p.n, p.l); } names0[low(p.n)] = 1; });
    this.mod.p.forEach(function (p) {
      var known = {};
      p.a.forEach(function (a) { known[low(a.n)] = 1; }); if (p.fn) { known[low(p.n)] = 1; } Object.keys(self.g).forEach(function (k) { known[k] = 1; });
      function names(x, line, call) {
        if (!x || typeof x !== "object") { return; }
        if (Array.isArray(x)) { x.forEach(function (y) { names(y, line); }); return; }
        if (x.k === "name") {
          var k = low(x.n);
          if (known[k] || CON[k] !== undefined || FN[k] || /^(activepresentation|application|debug|msgbox|inputbox|slideshowwindows|activewindow|beep)$/.test(k) || self.find(x.n)) { return; }
          if (call) { throw Bad("Sub or Function not defined: " + x.n, line); }
          if (self.mod.opt) { throw Bad("Variable not defined: " + x.n, line); }
          return;
        }
        if (x.k === "call") { names(x.f, line, true); names(x.a, line); return; }
        if (x.k === "dot") { names(x.o, line); return; }
        ["a", "b", "x"].forEach(function (y) { names(x[y], line); });
      }
      function dims(b) { b.forEach(function (s) { if (s.k === "dim") { s.v.forEach(function (x) { if (known[low(x.n)] === 2) { throw Bad("Duplicate declaration in current scope: " + x.n, s.n); } known[low(x.n)] = 2; }); } if (s.k === "const") { known[low(s.v)] = 1; } [s.l, s.e].concat((s.c || []).map(function (c) { return c[1]; })).forEach(function (q) { if (Array.isArray(q)) { dims(q); } }); }); }
      function walk(b) {
        b.forEach(function (s) {
          if (s.k === "call" && s.a.k === "name") { names(s.a, s.n, true); names(s.v, s.n); } else if (s.k === "for") { names({ k: "name", n: s.v }, s.n); names([s.a, s.b, s.s], s.n); walk(s.l); } else if (s.k === "each") { names({ k: "name", n: s.v }, s.n); names(s.a, s.n); walk(s.l); } else if (s.k === "with") { names(s.a, s.n); walk(s.l); }
          else if (s.k === "if") { s.c.forEach(function (c) { names(c[0], s.n); walk(c[1]); }); if (s.e) { walk(s.e); } } else if (s.k === "select") { names(s.x, s.n); s.c.forEach(function (c) { c[0].forEach(function (y) { names([y.a, y.b], s.n); }); walk(c[1]); }); if (s.e) { walk(s.e); } }
          else if (s.k === "do") { names([s.a, s.b], s.n); walk(s.l); } else if (s.k === "set" || s.k === "call") { names([s.a, s.x, s.v], s.n); } else if (s.k === "const") { names(s.x, s.n); } else if (/^(onerr|goto|resume|label)$/.test(s.k)) { throw Bad(NOPE + "On Error and GoTo", s.n); }
        });
      }
      dims(p.b); walk(p.b);
    });
  };
  Prog.prototype.tick = function (line) { this.line = line; if (++this.n > 20000) { throw Bad("The code runs and runs: a loop does not end. In PowerPoint, press Ctrl + Break. Check the line that should end the loop.", line); } };
  Prog.prototype.call = function (p, args) {
    var self = this, f = { v: {}, w: [] };
    this.deep = (this.deep || 0) + 1; if (this.deep > 60) { throw Run(28, "Out of stack space"); }
    if (args.length > p.a.length || p.a.some(function (a, k) { return args[k] === undefined && a.d === undefined; })) { throw Bad("Wrong number of arguments: " + p.n + " needs " + p.a.length + ".", this.line); }
    p.a.forEach(function (a, k) { f.v[low(a.n)] = { v: fit(a.t, args[k] !== undefined ? args[k] : self.val(a.d, f)), t: a.t }; });
    if (p.fn) { f.v[low(p.n)] = { v: zero(p.t), t: p.t }; }
    this.run(p.b, f); this.deep--;
    return p.fn ? f.v[low(p.n)].v : undefined;
  };
  Prog.prototype.run = function (b, f) {   // -> undefined or {exit: "sub"}
    var i, s, r, x, y, k, z, self = this;
    for (i = 0; i < b.length; i++) {
      s = b[i]; this.tick(s.n);
      if (s.k === "dim") { s.v.forEach(function (v) { f.v[low(v.n)] = { v: zero(v.t), t: v.t }; }); continue; }
      if (s.k === "const") { f.v[low(s.v)] = { v: this.val(s.x, f), c: true }; continue; }
      if (s.k === "set") { x = this.val(s.x, f); if (s.o && !isObj(x) && x !== undefined) { throw Run(424, "Object required"); } if (!s.o && isObj(x) && x.is !== "array") { throw Run(91, "Object variable or With block variable not set. For an object, begin the line with Set."); } this.put(s.a, x, f); continue; }
      if (s.k === "call") { this.stmt(s, f); continue; }
      if (s.k === "exit") { return { exit: s.v }; }
      if (s.k === "if") { r = undefined; x = false; for (k = 0; k < s.c.length && !x; k++) { x = !!num(this.val(s.c[k][0], f)); if (x) { r = this.run(s.c[k][1], f); } } if (!x && s.e) { r = this.run(s.e, f); } if (r) { return r; } continue; }
      if (s.k === "select") { x = this.val(s.x, f); y = false; r = undefined; for (k = 0; k < s.c.length && !y; k++) { y = s.c[k][0].some(function (c) { return c.o === "to" ? test(">=", x, self.val(c.a, f)) && test("<=", x, self.val(c.b, f)) : test(c.o, x, self.val(c.a, f)); }); if (y) { r = this.run(s.c[k][1], f); } } if (!y && s.e) { r = this.run(s.e, f); } if (r) { return r; } continue; }
      if (s.k === "for") { x = num(this.val(s.a, f)); y = num(this.val(s.b, f)); z = s.s ? num(this.val(s.s, f)) : 1; for (; z >= 0 ? x <= y + 1e-9 : x >= y - 1e-9; x += z) { this.tick(s.n); this.put({ k: "name", n: s.v }, x, f); r = this.run(s.l, f); if (r) { if (r.exit === "for") { break; } return r; } x = num(this.val({ k: "name", n: s.v }, f)); } continue; }
      if (s.k === "each") { x = this.each(this.val(s.a, f)); for (k = 0; k < x.length; k++) { this.tick(s.n); this.put({ k: "name", n: s.v }, x[k], f); r = this.run(s.l, f); if (r) { if (r.exit === "for") { break; } return r; } } continue; }
      if (s.k === "with") { f.w.push(this.val(s.a, f)); r = this.run(s.l, f); f.w.pop(); if (r) { return r; } continue; }
      if (s.k === "do") { for (;;) { this.tick(s.n); if (s.a) { y = !!num(this.val(s.a, f)); if (y === !!s.u) { break; } } r = this.run(s.l, f); if (r) { if (r.exit === "do") { break; } return r; } if (s.b) { y = !!num(this.val(s.b, f)); if (y === !!s.w) { break; } } } continue; }
    }
  };
  Prog.prototype.args = function (a, f, names) { var self = this, l = []; (a || []).forEach(function (x, i) { if (x && x.k === "named") { i = (names || []).map(low).indexOf(low(x.n)); if (i < 0) { throw Bad("Named argument not found: " + x.n, self.line); } l[i] = self.val(x.a, f); } else if (x) { l[i] = self.val(x, f); } }); return l; };
  Prog.prototype.val = function (x, f) {
    var a, b, k = x.k, n, p;
    if (k === "v") { return x.v; }
    if (k === "(") { return this.val(x.a, f); }
    if (k === "with") { if (!f.w || !f.w.length) { throw Bad("Invalid or unqualified reference. A dot at the start of a line works only inside With.", this.line); } return f.w[f.w.length - 1]; }
    if (k === "me") { throw Bad("Invalid use of Me keyword.", this.line); }
    if (k === "neg") { return -num(this.val(x.a, f)); }
    if (k === "not") { a = this.val(x.a, f); return typeof a === "boolean" ? !a : ~num(a); }
    if (k === "op") {
      a = this.val(x.a, f); b = this.val(x.b, f);
      if (x.o === "is") { return a === b || isObj(a) && isObj(b) && this.key(a) === this.key(b); }
      if (x.o === "&") { return str(a) + str(b); }
      if (x.o === "and" || x.o === "or") { p = typeof a === "boolean" && typeof b === "boolean"; a = num(a); b = num(b); n = x.o === "and" ? a & b : a | b; return p ? !!n : n; }
      if (x.o === "xor") { return !!num(a) !== !!num(b); }
      if (/^(=|<>|<|>|<=|>=)$/.test(x.o)) { if (isObj(a) || isObj(b)) { throw Run(438, "Object doesn't support this property or method"); } return test(x.o, a, b); }
      if (x.o === "like") { return new RegExp("^" + str(b).replace(/[.+^${}()|\\]/g, "\\$&").replace(/\*/g, "[\\s\\S]*").replace(/\?/g, ".").replace(/#/g, "\\d") + "$").test(str(a)); }
      if (x.o === "+" && typeof a === "string" && typeof b === "string") { return a + b; }
      a = num(a); b = num(b);
      if (/^(\/|\\|mod)$/.test(x.o) && b === 0) { throw Run(11, "Division by zero"); }
      return x.o === "+" ? a + b : x.o === "-" ? a - b : x.o === "*" ? a * b : x.o === "/" ? a / b : x.o === "^" ? Math.pow(a, b) : x.o === "mod" ? Math.round(a) % Math.round(b) : Math.trunc(Math.round(a) / Math.round(b));
    }
    if (k === "name") {
      n = low(x.n);
      if (f.v[n]) { return f.v[n].v; } if (this.g[n]) { return this.g[n].v; }
      if (CON[n] !== undefined) { return CON[n]; }
      if (n === "activepresentation") { return { is: "pres" }; } if (n === "application") { return { is: "app" }; } if (n === "debug") { return { is: "debug" }; } if (n === "slideshowwindows") { return { is: "windows" }; }
      p = this.find(x.n); if (p) { return this.call(p, []); }
      return undefined;
    }
    if (k === "call") {
      if (x.f.k === "name") {
        n = low(x.f.n);
        if (f.v[n] || this.g[n]) { return this.item(this.val(x.f, f), this.args(x.a, f)); }
        p = this.find(x.f.n); if (p) { return this.call(p, this.args(x.a, f, p.a.map(function (y) { return y.n; }))); }
        if (n === "msgbox") { return this.msg(this.args(x.a, f, ["Prompt", "Buttons", "Title"])); }
        if (n === "inputbox") { a = this.args(x.a, f, ["Prompt", "Title", "Default"]); b = this.ans.length ? this.ans.shift() : str(a[2]); this.out.push(["ask", str(a[0]), b]); return b; }
        if (n === "slideshowwindows") { return { is: "window" }; }
        if (FN[n]) { return FN[n](this.args(x.a, f)); }
        throw Bad("Sub or Function not defined: " + x.f.n, this.line);
      }
      if (x.f.k === "dot") { return this.meth(this.val(x.f.o, f), x.f.n, x.a, f); }
      throw Bad("Syntax error", this.line);
    }
    if (k === "dot") { return this.get(this.val(x.o, f), x.n); }
    throw Bad("Syntax error", this.line);
  };
  Prog.prototype.msg = function (a) { var b = Math.round(num(a[1])) & 7, r = b === 4 || b === 3 ? 6 : 1; this.out.push(["msg", str(a[0])]); return r; };
  Prog.prototype.stmt = function (s, f) {
    var x = s.a, a = s.v || [], n, p;
    if (x.k === "call" && !s.v) { this.val(x, f); return; }
    if (x.k === "name") {
      n = low(x.n); p = this.find(x.n);
      if (p) { this.call(p, this.args(a, f, p.a.map(function (y) { return y.n; }))); return; }
      if (n === "msgbox") { this.msg(this.args(a, f, ["Prompt", "Buttons", "Title"])); return; }
      if (n === "beep") { return; }
      throw Bad("Sub or Function not defined: " + x.n, this.line);
    }
    if (x.k === "dot") { this.meth(this.val(x.o, f), x.n, a, f); return; }
    throw Bad("Expected: = or the name of a Sub", this.line);
  };
  Prog.prototype.put = function (x, v, f) {
    var n, o;
    if (x.k === "name") { n = low(x.n); o = f.v[n] || this.g[n]; if (o && o.c) { throw Bad("Assignment to constant not permitted: " + x.n, this.line); } if (o) { o.v = fit(o.t, v); } else { f.v[n] = { v: v }; } return; }
    if (x.k === "dot") { this.set(this.val(x.o, f), x.n, v); return; }
    throw Bad(NOPE + "this kind of =", this.line);
  };
  function NO(n) { return Run(438, "Object doesn't support this property or method: " + n + ". Or this page does not know it."); }
  /* Objects: {is: "slide", r: row}, {is: "shape", r: row, b: box} for a placeholder or {.., i: id} for an object, {is: "range" ...} */
  Prog.prototype.key = function (o) { return o.is + (o.r ? this.list.indexOf(o.r) : "") + (o.b || "") + (o.u === undefined ? "" : o.u); };
  Prog.prototype.slides = function () { return this.list.map(function (r) { return { is: "slide", r: r }; }); };
  Prog.prototype.shapes = function (r) {
    var l = boxesOf(r.s).map(function (b) { return { is: "shape", r: r, b: b }; });
    r.s.pics.forEach(function (p, i) { if (!r.u) { r.u = r.s.pics.map(function (q, k) { return k; }); r.next = r.u.length; } l.push({ is: "shape", r: r, u: r.u[i] }); });
    return l;
  };
  Prog.prototype.pic = function (o) { var i = (o.r.u || []).indexOf(o.u); if (i < 0) { throw Run(-2147188160, "Shape: Object does not exist."); } return i; };
  Prog.prototype.each = function (o) { if (!isObj(o)) { throw Run(424, "Object required"); } if (o.is === "slides") { return this.slides(); } if (o.is === "shapes") { return this.shapes(o.r); } if (o.is === "array") { return o.l.slice(); } if (o.is === "layouts") { return this.layouts(); } throw NO("For Each"); };
  Prog.prototype.layouts = function () { return ["title", "content", "section", "two", "only"].map(function (k, i) { return { is: "layout", k: k, n: i + 1 }; }); };
  function nameOf(self, o) { var l; if (o.b) { l = boxesOf(o.r.s); return { title: "Title", subtitle: "Subtitle", body: "Content Placeholder", body2: "Content Placeholder" }[o.b] + " " + (l.indexOf(o.b) + 1); } return ppt().objName(o.r.s.pics[self.pic(o)]); }
  Prog.prototype.item = function (o, a) {
    var l, k = a[0], self = this, hit;
    if (!isObj(o)) { throw Run(13, MIS); }
    if (o.is === "array") { k = Math.round(num(k)); if (k < 0 || k >= o.l.length) { throw Run(9, "Subscript out of range"); } return o.l[k]; }
    if (o.is !== "slides" && o.is !== "shapes" && o.is !== "layouts") { throw NO("()"); }
    l = this.each(o);
    if (typeof k === "string") { hit = o.is === "shapes" ? l.filter(function (x) { return nameOf(self, x) === k; })[0] : null; if (!hit) { throw Run(-2147188160, "Item " + k + " not found in the " + (o.is === "shapes" ? "Shapes" : "Slides") + " collection."); } return hit; }
    k = Math.round(num(k)); if (k < 1 || k > l.length) { throw Run(-2147188160, (o.is === "shapes" ? "Shapes" : "Slides") + "(" + k + "): Integer out of range. " + k + " is not in the valid range of 1 to " + l.length + "."); }
    return l[k - 1];
  };
  Prog.prototype.row = function (o) { if (this.list.indexOf(o.r) < 0) { throw Run(-2147188160, "Slide: Object does not exist."); } return o.r; };
  Prog.prototype.get = function (o, n) {
    var k = low(n), s, p, i, t, m;
    if (o === undefined) { throw Run(91, "Object variable or With block variable not set"); }
    if (!isObj(o)) { throw Run(424, "Object required"); }
    if (o.is === "app") { if (k === "activepresentation") { return { is: "pres" }; } if (k === "slideshowwindows") { return { is: "windows" }; } throw NO(n); }
    if (o.is === "pres") { if (k === "slides") { return { is: "slides" }; } if (k === "name") { return "Presentation1.pptm"; } if (k === "slidemaster") { return { is: "master" }; } if (k === "slideshowwindow") { return { is: "window" }; } if (k === "application") { return { is: "app" }; } throw NO(n); }
    if (o.is === "master") { if (k === "customlayouts") { return { is: "layouts" }; } throw NO(n); }
    if (o.is === "layout") { if (k === "name") { return { title: "Title Slide", content: "Title and Content", section: "Section Header", two: "Two Content", only: "Title Only" }[o.k]; } if (k === "index") { return o.n; } throw NO(n); }
    if (o.is === "window") { if (!this.show) { throw Run(-2147188160, "SlideShowWindow: There is no slide show. Run this macro from a button in the show."); } if (k === "view") { return { is: "view" }; } throw NO(n); }
    if (o.is === "slides" || o.is === "shapes" || o.is === "layouts") {
      if (k === "count") { return this.each(o).length; }
      if (o.is === "shapes" && k === "hastitle") { return "title" in o.r.s.text ? -1 : 0; }
      if (o.is === "shapes" && k === "title") { if (!("title" in o.r.s.text)) { throw Run(-2147188160, "Shapes.Title: Invalid request. This slide has no title placeholder."); } return { is: "shape", r: o.r, b: "title" }; }
      throw NO(n);
    }
    if (o.is === "slide") {
      if (k === "slideindex" || k === "slidenumber") { return this.list.indexOf(this.row(o)) + 1; } if (k === "shapes") { return { is: "shapes", r: this.row(o) }; } if (k === "name") { return "Slide" + (this.list.indexOf(this.row(o)) + 1); }
      if (k === "customlayout") { return this.layouts().filter(function (x) { return x.k === o.r.s.lay; })[0]; }
      if (k === "delete" || k === "duplicate") { return this.meth(o, n, []); }
      throw NO(n);
    }
    if (o.is === "shape") {
      s = o.r.s; p = o.b ? null : s.pics[i = this.pic(o)];
      if (k === "name") { return nameOf(this, o); }
      if (k === "type") { return o.b ? 14 : p.table ? 19 : p.chart ? 3 : p.shape ? p.shape === "text" ? 17 : M.isLine(p) ? 9 : 1 : 13; }
      if (k === "hastextframe") { return o.b || p.shape && !M.isLine(p) ? -1 : 0; } if (k === "hastable") { return p && p.table ? -1 : 0; } if (k === "haschart") { return p && p.chart ? -1 : 0; }
      if (k === "alternativetext") { return o.b ? "" : p.alt || ""; }
      if (k === "visible") { return -1; }
      if (k === "textframe") { if (!o.b && (!p.shape || M.isLine(p))) { throw Run(-2147024809, "The specified value is out of range. This object has no text."); } return { is: "frame", o: o }; }
      if (/^(left|top|width|height)$/.test(k)) { m = { left: "x", top: "y", width: "w", height: "h" }[k]; t = o.b ? (ppt().AREAS[s.lay] || ppt().AREAS.content)[o.b] || ppt().AREAS.content.body : null; return Math.round((t ? t["xywh".indexOf(m)] : p[m]) * CM * 10) / 10; }
      if (k === "fill") { if (o.b || !p.shape) { throw NO(n); } return { is: "fill", o: o }; }
      if (k === "delete") { return this.meth(o, n, []); }
      throw NO(n);
    }
    if (o.is === "fill") { if (k === "forecolor") { return { is: "fore", o: o.o }; } throw NO(n); }
    if (o.is === "fore") { if (k === "rgb") { p = o.o.r.s.pics[this.pic(o.o)]; return hexRgb(p.fill ? ppt().PAINTS[p.fill][1] : "#ffffff"); } throw NO(n); }
    if (o.is === "frame") { if (k === "hastext") { return this.words(o.o).trim() ? -1 : 0; } if (k === "textrange") { return { is: "range", o: o.o }; } throw NO(n); }
    if (o.is === "range") { if (k === "text") { return this.words(o.o); } if (k === "font") { return { is: "font", o: o.o }; } if (k === "length") { return this.words(o.o).length; } throw NO(n); }
    if (o.is === "font") {
      s = o.o.r.s; p = o.o.b ? null : s.pics[this.pic(o.o)];
      if (k === "size") { return p ? p.ts : Number(lookGet(s, o.o.b, "s")) || (s.lay === "title" && o.o.b === "title" ? 60 : SIZE[o.o.b]); } if (k === "bold") { return (p ? p.b : lookGet(s, o.o.b, "b")) ? -1 : 0; }
      if (k === "name") { return FACES[p ? (p.ad || {}).vf || "aptos" : lookGet(s, o.o.b, "f") || "aptos"]; } if (k === "color") { return { is: "ink", o: o.o }; } throw NO(n);
    }
    if (o.is === "ink") { if (k === "rgb") { p = o.o.b ? null : o.o.r.s.pics[this.pic(o.o)]; t = p ? p.tc && ppt().PAINTS[p.tc][1] : INK[lookGet(o.o.r.s, o.o.b, "c")]; return t ? hexRgb(t) : 0; } throw NO(n); }
    throw NO(n);
  };
  Prog.prototype.words = function (o) { return o.b ? o.r.s.text[o.b] || "" : o.r.s.pics[this.pic(o)].text || ""; };
  Prog.prototype.change = function (o, c) { var i = this.pic(o), s = o.r.s; o.r.s = ppt().withPics(s, s.pics.map(function (p, k) { return k === i ? ppt().picWith(p, c) : p; })); };
  Prog.prototype.set = function (o, n, v) {
    var k = low(n), p, m, c, z;
    if (o === undefined) { throw Run(91, "Object variable or With block variable not set"); }
    if (!isObj(o)) { throw Run(424, "Object required"); }
    if (o.is === "shape") {
      if (k === "alternativetext") { if (o.b) { throw NO(n); } this.change(o, { alt: str(v) }); return; }
      if (/^(left|top|width|height)$/.test(k)) { if (o.b) { throw Bad(NOPE + "moving a placeholder", this.line); } c = {}; c[{ left: "x", top: "y", width: "w", height: "h" }[k]] = num(v) / CM; this.change(o, c); return; }
      if (k === "name") { throw Bad(NOPE + "a new name for an object", this.line); }
      throw NO(n);
    }
    if (o.is === "range" && k === "text") { v = str(v).replace(/\r\n?/g, "\n"); if (o.o.b) { o.o.r.s = setWords(o.o.r.s, o.o.b, v); } else { this.change(o.o, { text: v }); } return; }
    if (o.is === "font") {
      p = o.o;
      if (k === "size") { v = num(v); if (!(v > 0 && v <= 4000)) { throw Run(-2147024809, "The specified value is out of range"); } z = ppt().SIZES.reduce(function (a, b) { return Math.abs(b - v) < Math.abs(a - v) ? b : a; }, 10); if (p.b) { p.r.s = setLook(p.r.s, p.b, "s", z); } else { this.change(p, { ts: z }); } return; }
      if (k === "bold") { v = !!num(v); if (p.b) { p.r.s = setLook(p.r.s, p.b, "b", v); } else { this.change(p, { b: v }); } return; }
      if (k === "name") { m = Object.keys(FACES).filter(function (f) { return same(FACES[f], v); })[0]; if (!m) { throw Bad("This page knows only these fonts: " + Object.keys(FACES).map(function (f) { return FACES[f]; }).join(", ") + ".", this.line); } if (p.b) { p.r.s = setLook(p.r.s, p.b, "f", m); } else { z = p.r.s.pics[this.pic(p)]; this.change(p, { ad: Object.assign({}, z.ad, { vf: m }) }); } return; }
      throw NO(n);
    }
    if (o.is === "ink" && k === "rgb") { p = o.o; v = num(v); if (p.b) { p.r.s = setLook(p.r.s, p.b, "c", nearest(v, INK)); } else { m = {}; Object.keys(ppt().PAINTS).forEach(function (q) { m[q] = ppt().PAINTS[q][1]; }); this.change(p, { tc: nearest(v, m) }); } return; }
    if (o.is === "fore" && k === "rgb") { m = {}; Object.keys(ppt().PAINTS).forEach(function (q) { m[q] = ppt().PAINTS[q][1]; }); this.change(o.o, { fill: nearest(num(v), m) }); return; }
    throw NO(n);
  };
  Prog.prototype.meth = function (o, n, a, f) {
    var k = low(n), v, l, i, self = this, s, t;
    if (o === undefined) { throw Run(91, "Object variable or With block variable not set"); }
    if (!isObj(o)) { throw Run(424, "Object required"); }
    if (o.is === "debug" && k === "print") { this.out.push(["print", this.args(a, f).map(str).join(" ")]); return; }
    if (o.is === "slides" && (k === "addslide" || k === "add")) {
      v = this.args(a, f, k === "add" ? ["Index", "Layout"] : ["Index", "pCustomLayout"]); i = Math.round(num(v[0]));
      if (i < 1 || i > this.list.length + 1) { throw Run(-2147188160, "Slides.AddSlide: Integer out of range. " + i + " is not in the valid range of 1 to " + (this.list.length + 1) + "."); }
      if (k === "addslide" && (!isObj(v[1]) || v[1].is !== "layout")) { throw Run(13, MIS + ". The second part must be a layout."); }
      t = k === "add" ? { 1: "title", 2: "content", 11: "only" }[num(v[1])] || "only" : v[1].k;
      s = ppt().startSlides({ slides: [Object.assign({ layout: t, title: "" }, t === "title" ? { subtitle: "" } : t === "only" ? {} : { body: [] }, t === "two" ? { body2: [] } : {}, this.list[0] ? { skin: this.list[0].s.skin } : {})] })[0];
      l = { s: Object.assign({}, s, { from: -1 }), k: {} }; this.list.splice(i - 1, 0, l); if (this.list.length > 60) { throw Bad("There are more than 60 slides now. Is the loop right?", this.line); } return { is: "slide", r: l };
    }
    if ((o.is === "slides" || o.is === "shapes" || o.is === "layouts") && (k === "item" || k === "range")) { if (k === "range") { throw Bad(NOPE + "Range", this.line); } return this.item(o, this.args(a, f)); }
    if (o.is === "slide") {
      i = this.list.indexOf(this.row(o));
      if (k === "delete") { if (this.list.length < 2) { throw Bad("This page keeps the last slide.", this.line); } this.list.splice(i, 1); return; }
      if (k === "duplicate") { l = { s: Object.assign({}, ppt().startSlides({ slides: [{ layout: "only", title: "" }] })[0], {}), k: {} }; s = this.list[i].s; l.s = Object.assign({}, s, { id: l.s.id, from: -1 }); this.list.splice(i + 1, 0, l); return { is: "slide", r: l }; }
      if (k === "moveto") { v = Math.round(num(this.args(a, f)[0])); if (v < 1 || v > this.list.length) { throw Run(-2147188160, "Slide.MoveTo: Integer out of range."); } l = this.list.splice(i, 1)[0]; this.list.splice(v - 1, 0, l); return; }
    }
    if (o.is === "shape" && k === "delete") { if (o.b) { o.r.s = ppt().withText(o.r.s, o.b, ""); return; } i = this.pic(o); s = o.r.s; o.r.s = ppt().withPics(s, s.pics.filter(function (p, q) { return q !== i; })); o.r.u.splice(i, 1); return; }
    if (o.is === "shapes" && (k === "addtextbox" || k === "addshape")) {
      v = this.args(a, f, [k === "addshape" ? "Type" : "Orientation", "Left", "Top", "Width", "Height"]); this.shapes(o.r);
      t = k === "addtextbox" ? "text" : { 1: "rect", 5: "round", 9: "oval" }[num(v[0])]; if (!t) { throw Bad(NOPE + "this shape", this.line); }
      s = ppt().insertShape(o.r.s, t); i = s.pics.length - 1;
      o.r.s = ppt().withPics(s, s.pics.map(function (p, q) { return q === i ? ppt().picWith(p, { x: num(v[1]) / CM, y: num(v[2]) / CM, w: num(v[3]) / CM, h: num(v[4]) / CM }) : p; }));
      if (!o.r.u) { o.r.u = []; o.r.next = 0; } o.r.u.push(o.r.next); o.r.next++; return { is: "shape", r: o.r, u: o.r.u[i] };
    }
    if (o.is === "windows" && k === "item") { return { is: "window" }; }
    if (o.is === "view") { if (k === "gotoslide") { v = Math.round(num(this.args(a, f)[0])); if (v < 1 || v > this.list.length) { throw Run(-2147188160, "View.GotoSlide: Integer out of range."); } this.jump = v; return; } if (k === "next") { this.jump = "next"; return; } if (k === "previous") { this.jump = "prev"; return; } if (k === "first") { this.jump = 1; return; } if (k === "exit") { this.jump = "exit"; return; } throw NO(n); }
    if (a && a.length) { v = this.get(o, n); return this.item(v, this.args(a, f)); }   // Slides(1), Shapes("Title 1")
    v = this.get(o, n); return v;
  };

  /* run(code, name of the Sub, slides, {ans, g, show}) -> {slides, out: [[kind, words]], bad, line, jump, g} */
  function run(code, sub, slides, opt) {
    var P, p, r = { slides: slides, out: [], bad: "", line: 0 };
    try {
      P = new Prog(code, slides, opt || {}); P.compile(); r.g = P.g;
      if (sub) { p = P.find(sub); if (!p) { throw Bad("There is no Sub with the name " + sub + "."); } if (p.a.length || p.fn) { throw Bad("The macro " + sub + " needs values in its brackets, so it cannot start alone."); } P.line = p.l; P.call(p, []); }
      r.slides = P.list.map(function (x) { return x.s; }); r.out = P.out; r.jump = P.jump;
    } catch (e) {
      if (e.num === undefined && !e.comp) { throw e; }
      r.bad = (e.comp ? "Compile error: " : "Run-time error '" + e.num + "': ") + e.message; r.line = e.line || (P && P.line) || 0; r.out = P ? P.out : [];
      if (P && !e.comp) { r.slides = P.list.map(function (x) { return x.s; }); }   // what was done before the error stays, as in PowerPoint
    }
    return r;
  }
  function subs(code) { try { return parse(code).p.filter(function (p) { return !p.fn && !p.a.length; }).map(function (p) { return p.n; }); } catch (e) { return (String(code).match(/^[ \t]*(?:Public |Private )?Sub +\w+/gim) || []).map(function (l) { return l.trim().split(/ +/).pop(); }); } }
  function needAsk(code) { return (String(code).replace(/^\s*'.*$/gm, "").match(/\bInputBox\b/gi) || []).length; }

  /* ---------- The editor ---------- */
  A.set("deck", "vbc", "Code", { free: true });
  A.set("deck", "vbo", "Messages", { free: true });
  A.set("deck", "vbr", "Macros that ran", { free: true });
  A.set("deck", "vba", "Answers", { free: true });
  A.set("object", "mac", "Run macro", { text: 40 });
  function sayOut(l) { return l.map(function (x) { return x[0] === "ask" ? "InputBox: " + x[1] + " \u2192 " + x[2] : (x[0] === "msg" ? "MsgBox: " : "Immediate: ") + x[1]; }); }
  A.pane("vba", "Visual Basic", "Visual Basic Editor: Module1", {
    on: "deck", hint: "This page runs a small part of VBA, and only on these slides. Your code stays in your browser.",
    draw: function (a, body) {
      var ad = a.deck(), cfg = a.kit.cfg, code = get(ad, "vbc") || "", wrap = a.elx("div", "ppa-wide ppx-code"), nums = a.elx("div", "ppx-lines"), t = a.elx("textarea"), names = subs(code), row, sel, out, ans = (get(ad, "vba") || []).slice(), n = needAsk(code), i, bad = cfg._vbad;
      function count() { var k = t.value.split("\n").length, h = ""; for (i = 1; i <= k; i++) { h += '<span' + (bad && bad.line === i ? ' class="is-bad"' : "") + ">" + i + "</span>"; } nums.innerHTML = h; t.rows = Math.max(8, Math.min(24, k + 1)); }
      function store(c) { a.kit.did({ ad: Object.assign({}, (a.st().did || {}).ad, c) }); }
      t.value = code; t.spellcheck = false; t.autocapitalize = "none"; t.setAttribute("autocorrect", "off"); t.wrap = "off"; t.setAttribute("data-set", "vbc"); t.setAttribute("aria-label", "VBA code");
      nums.setAttribute("aria-hidden", "true"); wrap.appendChild(nums); wrap.appendChild(t); body.appendChild(wrap); count();
      function keep() { if (t.isConnected && t.value.replace(/\s+$/, "") !== (get(a.deck(), "vbc") || "")) { store({ vbc: t.value.replace(/\s+$/, ""), vbr: null, vbo: null }); } }
      function away() { setTimeout(function () { if (!row.contains(document.activeElement)) { keep(); } }, 0); }   // to keep the code draws the box again. So not while somebody clicks Run or chooses a macro: Run keeps the code itself
      t.oninput = function () { bad = cfg._vbad = null; count(); fillSel(); };
      t.onblur = away;
      t.onkeydown = function (e) { if (e.key === "Enter") { var at = t.selectionStart, line = t.value.slice(0, at).split("\n").pop(), pad = /^\s*/.exec(line)[0]; e.preventDefault(); e.stopPropagation(); t.setRangeText("\n" + pad, at, t.selectionEnd, "end"); t.oninput(); } else { e.stopPropagation(); } };   // Enter keeps the spaces at the start, as in the real editor
      for (i = 0; i < n; i++) { (function (k) { var f = a.field(body, "Your answer in the InputBox" + (n > 1 ? " (" + (k + 1) + ")" : ""), a.input("text", ans[k] || "", { maxLength: 60 })); f.setAttribute("data-set", "vans" + k); f.onchange = function () { ans[k] = f.value; for (var q = 0; q < k; q++) { ans[q] = ans[q] || ""; } store({ vba: ans }); }; }(i)); }
      row = a.row(body); row.classList.add("ppx-vrow");
      row.addEventListener("focusout", away);
      sel = a.field(row, "Macro", a.select((names.length ? names : [""]).map(function (x) { return [x, x || "none"]; }), cfg._vsub && names.indexOf(cfg._vsub) >= 0 ? cfg._vsub : names[0] || "")); function fillSel() { var l = subs(t.value), was = sel.value; sel.innerHTML = ""; (l.length ? l : [""]).forEach(function (x) { var o = a.elx("option", null, x || "none"); o.value = x; sel.appendChild(o); }); sel.value = l.indexOf(was) >= 0 ? was : l[0] || ""; }
      sel.setAttribute("data-set", "vsub"); sel.onchange = function () { cfg._vsub = sel.value; };
      a.btn(row, "Run", function () {
        var c = t.value.replace(/\s+$/, ""), r = run(c, sel.value || subs(c)[0] || "", a.st().slides, { ans: get(a.deck(), "vba") || [] }), ran = copy(get(a.deck(), "vbr") || {}), name = sel.value || subs(c)[0];
        if (!name) { a.say("There is no macro yet. A macro starts with Sub and a name.", true); return; }
        if (!r.bad) { ran[low(name)] = (ran[low(name)] || 0) + 1; }
        bad = cfg._vbad = r.bad ? r : null; cfg._vsub = name;
        store({ vbc: c, vbr: ran, vbo: r.out.slice(-40) });
        a.putSlides(r.slides, r.bad ? "The macro stopped." : name + " is done.");
      }, "vrun");
      a.btn(row, "Compile", function () { var c = t.value.replace(/\s+$/, ""), r = run(c, "", a.st().slides, {}); bad = cfg._vbad = r.bad ? r : null; store({ vbc: c, vbr: c === (get(a.deck(), "vbc") || "") ? get(a.deck(), "vbr") : null }); a.kit.redraw(); a.say(r.bad ? "There is a mistake." : "No mistakes found. The code can run."); a.again(); }, "vcomp");
      if (bad) { out = a.elx("p", "ppa-wide ppx-vbad", (bad.line ? "Line " + bad.line + ". " : "") + bad.bad); out.setAttribute("role", "alert"); body.appendChild(out); }
      out = sayOut(get(ad, "vbo") || []);
      if (out.length) { var ul = a.elx("ul", "ppa-list ppa-wide"); out.forEach(function (x) { ul.appendChild(a.elx("li", null, x)); }); body.appendChild(ul); }
    }
  });
  A.pane("macroaction", "Action", "Insert > Action > Run macro", {
    on: "object", fits: function (p) { return !!p.shape && !M.isLine(p); }, hint: "On Mouse Click, in the slide show:",
    draw: function (a, body, i) {
      var p = a.here().pics[i], l = subs(get(a.deck(), "vbc") || ""), el; if (!p) { return; }
      el = a.field(body, "Run macro", a.select([["", "None"]].concat(l.map(function (n) { return [n, n]; })), get(p.ad, "mac"))); el.setAttribute("data-set", "mac");
      el.onchange = function () { a.obj(i, { mac: el.value || null }, el.value ? "A click on this object runs " + el.value + " in the show." : "The object runs no macro."); };
      if (!l.length) { body.appendChild(a.elx("p", "ppa-hint", "There is no macro in the code yet.")); }
    }
  });

  /* In the show: a click on an object with a macro. The variables at the top of the module keep their values until the show ends */
  var showG = null, DECKS = [], old = { deckLook: M.deckLook, showDrawn: M.showDrawn, showDone: M.showDone };
  M.deckLook = function (root, st, slideEl, s) { var d = DECKS.filter(function (x) { return x[0] === root; })[0]; if (d) { d[1] = st; } else { DECKS.push([root, st]); } old.deckLook(root, st, slideEl, s); };   // the presentation that a show belongs to
  M.showDone = function () { showG = null; old.showDone(); };
  function key(box, k) { box.dispatchEvent(new KeyboardEvent("keydown", { key: k, bubbles: true, cancelable: true })); }
  M.showDrawn = function (root, s, was, over, calm, note) {
    old.showDrawn(root, s, was, over, calm, note);
    if (over || !s || !s.pics.some(function (p) { return p.ad && p.ad.mac; })) { return; }
    var els = Array.prototype.filter.call(root.children, function (x) { return x.classList.contains("ppt-pic"); }), deck = (DECKS.filter(function (x) { return x[1].slides.indexOf(s) >= 0; })[0] || [])[1];
    if (!deck) { return; }
    s.pics.forEach(function (p, i) {
      var m = p.ad && p.ad.mac, x = els[i];
      if (!m || !x) { return; }
      function go() {
        var r = run(codeOf(deck), m, deck.slides, { show: true, g: showG || {} }), stage = root.closest(".ppt-show") || root;
        if (r.g) { showG = r.g; }
        note.textContent = r.bad ? r.bad + (r.line ? " (line " + r.line + ")" : "") : r.out.map(function (z) { return z[1]; }).join(" | ") || m + " is done.";
        if (r.jump && !r.bad) { var words = note.textContent; if (r.jump === "next") { key(stage, "PageDown"); } else if (r.jump === "prev") { key(stage, "PageUp"); } else if (r.jump === "exit") { key(stage, "Escape"); } else { String(r.jump).split("").forEach(function (d) { key(stage, d); }); key(stage, "Enter"); } if (r.out.length) { setTimeout(function () { note.textContent = words; }, 60); } }
      }
      x.style.cursor = "pointer"; x.setAttribute("tabindex", "0"); x.setAttribute("role", "button"); x.setAttribute("aria-label", tidy(p.text) || m);
      x.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); go(); });
      x.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); e.stopPropagation(); go(); } });
    });
  };

  /* ---------- Checks and solution lines ---------- */
  function bare(t) { return low(t).split("\n").map(function (l) { var q = false, i; for (i = 0; i < l.length; i++) { if (l[i] === '"') { q = !q; } else if (l[i] === "'" && !q) { return l.slice(0, i); } } return l; }).join("\n").replace(/\s+/g, ""); }
  function codeOf(st) { return get(E.deckAd(st), "vbc") || ""; }
  M.checks.code = function (c, st) {
    var code = codeOf(st), b = bare(code), miss, r;
    if (!code.trim()) { return "There is no code yet"; }
    if (c.compile) { r = run(code, "", st.slides, {}); if (r.bad) { return (r.line ? "Line " + r.line + ": " : "") + r.bad; } }
    miss = (c.has || []).filter(function (w) { return ![].concat(w).some(function (x) { return b.indexOf(bare(x)) >= 0; }); })[0];
    if (miss) { return "The code does not have " + [].concat(miss)[0] + " yet"; }
    miss = (c.lacks || []).filter(function (w) { return b.indexOf(bare(w)) >= 0; })[0];
    return miss ? "The code still has " + miss : "";
  };
  M.checks.ran = function (c, st) { var r = get(E.deckAd(st), "vbr") || {}; return r[low(c.sub)] ? "" : subs(codeOf(st)).some(function (n) { return same(n, c.sub); }) ? c.sub + " has not run without a mistake yet. Click Run" : "There is no macro with the name " + c.sub; };
  M.checks.said = function (c, st) { var l = (get(E.deckAd(st), "vbo") || []).map(function (x) { return low(x[1]); }), m = c.has.filter(function (w) { return !l.some(function (t) { return t.indexOf(low(w)) >= 0; }); })[0]; return m === undefined ? "" : l.length ? "The macro said \u201c" + l[l.length - 1].slice(0, 60) + "\u201d. It should say " + m : "The macro has not said anything yet"; };
  M.checks.vbtest = function (c, st) {   // the macro runs on other slides, so that a fixed number does not pass
    var s = ppt().startSlides({ slides: c.slides }), r = run(codeOf(st), c.sub, s, { ans: c.ans || [], show: !!c.jump }), said = r.out.map(function (x) { return low(x[1]); }).join(" | "), bad = "";
    if (r.bad) { return "On other slides the macro stops: " + r.bad; }
    (c.said || []).some(function (w) { bad = said.indexOf(low(w)) < 0 ? "On other slides the macro says \u201c" + (said || "nothing") + "\u201d. It should say " + w : ""; return !!bad; });
    (bad ? [] : c.lacks || []).some(function (w) { bad = said.indexOf(low(w)) >= 0 ? "On other slides the macro says " + w + ", but it should not" : ""; return !!bad; });
    (bad ? [] : c.want || []).some(function (w) { var z = r.slides[w[0] - 1], t = !z ? null : w[1] in z.text ? z.text[w[1]] : (z.pics[Number(w[1])] || {}).text; bad = t === null ? "On other slides the macro makes " + r.slides.length + " slides" : E.low(t) !== E.low(w[2]) ? "On other slides, slide " + w[0] + " says \u201c" + (t || "nothing") + "\u201d. It should say " + w[2] : ""; return !!bad; });
    if (!bad && c.count && r.slides.length !== c.count) { bad = "On other slides there are " + r.slides.length + " slides after the macro. There should be " + c.count; }
    return bad;
  };
  M.checks.looks = function (c, st) {   // the letters of a box or an object: "size", "font", "bold", "col" on the slides "slides"
    var bad = "";
    c.slides.some(function (n) {
      var s = st.slides[n - 1], who = "Slide " + n + ": "; if (!s) { bad = "There is no slide " + n; return true; }
      var v = c.of ? s.pics.filter(function (p) { return ppt().objName(p) === c.of; })[0] : null, g = v ? { size: v.ts, bold: !!v.b, font: (v.ad || {}).vf || "", col: v.tc } : { size: Number(lookGet(s, c.box || "title", "s")) || 0, bold: lookGet(s, c.box || "title", "b"), font: lookGet(s, c.box || "title", "f"), col: lookGet(s, c.box || "title", "c") };
      ["size", "font", "bold", "col"].some(function (k) { if (!(k in c) || g[k] === c[k]) { return false; } bad = who + { size: "the size of the words is not " + c.size + " pt", font: "the font is not " + FACES[c.font], bold: c.bold ? "the words are not bold" : "the words are bold", col: "the colour of the words is not right" }[k] + " yet"; return true; });
      return !!bad;
    });
    return bad;
  };
  M.checks.macro = function (c, st) { var s = st.slides[c.slide - 1], p = s && s.pics.filter(function (q) { return ppt().objName(q) === c.of; })[0], m = p && get(p.ad, "mac"); return !p ? c.of + " is not on slide " + c.slide : same(m, c.is) ? "" : m ? c.of + " runs " + m + ". It should run " + c.is : c.of + " does not run a macro yet"; };
  function lines(t) { return t.split(" \u00a6 ").join("\n").replace(/\u2003/g, "    "); }
  var RUN = /^\[Run (\w+)(?: with answers (.+?))?: ([\s\S]+)\]$/, last = null;
  E.STEPS.push(function (l) {
    var m = RUN.exec(l), o;
    if (m) { return function (slides) { last = run(lines(m[3]), m[1], slides, { ans: m[2] ? m[2].split(" / ") : [] }); if (last.bad) { throw new Error("The solution does not run: " + last.bad + " line " + last.line); } return last.slides; }; }
    o = /^\[Run macro of (.+), slide (\d+): (\w+)\]$/.exec(l);
    return o && function (slides) { return slides.map(function (s, i) { if (i !== o[2] - 1) { return s; } var k = E.named(s, o[1]); return ppt().withPics(s, s.pics.map(function (p, q) { return q === k ? A.setObj(p, { mac: o[3] }) : p; })); }); };
  });
  E.DIDS.push(function (l) {
    var c = /^\[Code: ([\s\S]+)\]$/.exec(l), m = RUN.exec(l);
    if (c) { return function (slides, did) { return E.didAd(did, { vbc: lines(c[1]) }); }; }
    return m && function (slides, did, ad) { var r = copy((did.ad || {}).vbr || {}); r[low(m[1])] = (r[low(m[1])] || 0) + 1; return E.didAd(did, { vbc: lines(m[3]), vbr: r, vbo: last ? last.out : [], vba: m[2] ? m[2].split(" / ") : null }); };
  });

  M.vba = { run: run, parse: parse, subs: subs };
  if (NODE) { module.exports = M; }
}());
