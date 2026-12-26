/* Word Expert, Section 11: the macro recorder and a small part of VBA. It comes after js/word-expert.js. The reading part (lex, parse, X) and the running part (Prog) are the ones of js/powerpoint-vba.js.

   What runs: Option Explicit, Sub and Function, Dim, Const, Set, If, Select Case, For, For Each, Do and While loops, With, Exit, MsgBox, InputBox, Debug.Print, text functions, and these objects:
   ActiveDocument (Paragraphs, Range, Content, Tables, Words, Characters, Styles, Name), Selection (TypeText, TypeParagraph, TypeBackspace, HomeKey, EndKey, MoveUp, MoveDown, MoveLeft, MoveRight, WholeStory, Find and all of Range), Paragraph (Range, Style, Alignment, SpaceAfter, SpaceBefore, KeepWithNext),
   Range (Text, Start, End, Font, ParagraphFormat, Style, Find, InsertAfter, InsertBefore, InsertParagraphAfter, Delete, Select, Paragraphs, Words, HighlightColorIndex), Font (Name, Size, Bold, Italic, Underline, Color), ParagraphFormat, Find with Replacement and Execute Replace:=wdReplaceAll, Table (Rows, Columns, Cell).
   Anything else says that this page cannot run it. A place in the text is counted as in Word: every paragraph mark is one letter.
   jobs: mods {file: {module: code}}, macs {name: {in: file, key, btn, d}}, ran {name: how many times it ran without an error}, said [words of MsgBox], trust {file: yes, no or ask}. Tools: "macros" (View > Macros), "recorder" (the actions that can be recorded), "vbe" (the editor), "macorg" (Organizer), "trust" */
(function () {
  "use strict";
  var ROOT = typeof window !== "undefined" ? window : globalThis, MORE = ROOT.WordMore, X0 = MORE && MORE.X, W = null, K = null, first = MORE && MORE.init;
  if (!MORE || !X0) { return; }
  MORE.init = function (api) { W = api; K = api.k; first(api); };
  function low(t) { return String(t === undefined || t === null ? "" : t).toLowerCase(); }
  function same(a, b) { return low(a) === low(b); }
  var NOPE = "This is VBA, but this page cannot run it. Try it in Word: ";
  var CON = { vbokonly: 0, vbokcancel: 1, vbyesno: 4, vbyes: 6, vbno: 7, vbok: 1, vbcancel: 2, vbcritical: 16, vbquestion: 32, vbexclamation: 48, vbinformation: 64, vbcrlf: "\r\n", vbnewline: "\r\n", vbcr: "\r", vblf: "\n", vbnullstring: "", vbtab: "\t", vbred: 255, vbblue: 16711680, vbblack: 0, vbgreen: 65280,
    wdstory: 6, wdline: 5, wdparagraph: 4, wdword: 2, wdcharacter: 1, wdextend: 1, wdmove: 0, wdtoggle: 9999998, wdundefined: 9999999, wdreplaceall: 2, wdreplaceone: 1, wdreplacenone: 0, wdfindcontinue: 1, wdfindstop: 0, wdcollapseend: 0, wdcollapsestart: 1, wdnoprotection: -1,
    wdalignparagraphleft: 0, wdalignparagraphcenter: 1, wdalignparagraphright: 2, wdalignparagraphjustify: 3, wdunderlinesingle: 1, wdunderlinenone: 0, wdcolorred: 255, wdcolorblue: 16711680, wdcolordarkblue: 8388608, wdcolordarkred: 128, wdcolorgreen: 32768, wdcolorautomatic: -16777216, wdcolorblack: 0,
    wdyellow: 7, wdbrightgreen: 4, wdturquoise: 3, wdpink: 5, wdnohighlight: 0, wdstylenormal: -1, wdstyleheading1: -2, wdstyleheading2: -3, wdstyletitle: -63, wdselectionip: 1, wdselectionnormal: 2 };
  var MIS = "Type mismatch";
  function Bad(t, line) { var e = new Error(t); e.comp = true; e.line = line; return e; }   // a compile error
  function Run(n, t) { var e = new Error(t); e.num = n; return e; }   // a run-time error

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
        if (w === "end" && r.t[1]) { if (word(r, 1, until)) { at++; closed = true; return b; } throw Bad((word(r, 1, "if") ? "End If without block If" : { "if": "Block If without End If", select: "Select Case without End Select", "for": "For without Next", "do": "Do without Loop", sub: "Expected End Sub", "function": "Expected End Function", "while": "While without Wend", "with": "With without End With" }[until]), r.n); }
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
    P.type = function () { var a = P.t[P.i++]; if (!a || a.k !== "w") { throw no("Expected: a type, such as String or Long"); } a = a.v; if (sign(".")) { P.i++; a = P.t[P.i++].v; } if (!/^(string|integer|long|double|single|boolean|variant|object|byte|document|paragraphs?|range|selection|tables?|find|style|font|word\.\w+)$/i.test(a)) { throw no("User-defined type not defined: " + a); } return a; };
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

  /* ---------- Running ---------- */
  function Prog(code, slides, opt) {
    var self = this;
    this.mod = parse(code); this.text = String(code).split("\n"); this.n = 0; this.out = []; this.jump = null; this.ans = (opt.ans || []).slice(); this.wait = !!opt.ask;
    this.g = opt.g || {}; 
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
          if (known[k] || CON[k] !== undefined || FN[k] || /^(activedocument|selection|thisdocument|application|debug|msgbox|inputbox|beep)$/.test(k) || self.find(x.n)) { return; }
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
  Prog.prototype.tick = function (line) { this.line = line; if (++this.n > 20000) { throw Bad("The code runs and runs: a loop does not end. In Word, press Ctrl + Break. Check the line that should end the loop.", line); } };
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
      if (s.k === "set") { x = this.val(s.x, f); if (s.o && !isObj(x) && x !== undefined) { throw Run(424, "Object required"); } if (!s.o && isObj(x) && x.is !== "array" && x.is !== "style") { throw Run(91, "Object variable or With block variable not set. For an object, begin the line with Set."); } this.put(s.a, x, f); continue; }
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
      this.unk = !f.v[n] && !this.g[n]; if (f.v[n]) { return f.v[n].v; } if (this.g[n]) { return this.g[n].v; }
      if (CON[n] !== undefined) { return CON[n]; }
      if (n === "activedocument" || n === "thisdocument") { return { is: "doc" }; } if (n === "selection") { return { is: "sel" }; } if (n === "application") { return { is: "app" }; } if (n === "debug") { return { is: "debug" }; }
      p = this.find(x.n); if (p) { return this.call(p, []); }
      return undefined;
    }
    if (k === "call") {
      if (x.f.k === "name") {
        n = low(x.f.n);
        if (f.v[n] || this.g[n]) { return this.item(this.val(x.f, f), this.args(x.a, f)); }
        p = this.find(x.f.n); if (p) { return this.call(p, this.args(x.a, f, p.a.map(function (y) { return y.n; }))); }
        if (n === "msgbox") { return this.msg(this.args(x.a, f, ["Prompt", "Buttons", "Title"])); }
        if (n === "inputbox") { a = this.args(x.a, f, ["Prompt", "Title", "Default"]); if (!this.ans.length && this.wait) { b = new Error("ask"); b.asks = [str(a[0]), str(a[2])]; throw b; } b = this.ans.length ? this.ans.shift() : str(a[2]); this.out.push(["ask", str(a[0]), b]); return b; }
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
  function NO(n) { return Bad("Method or data member not found: " + n + ". Or this page does not know it."); }   // Word finds this before it runs the macro

  /* ---------- The document as objects. this.d = {paras, sel: {a, b}}. A place is a number of letters from the start, and every paragraph mark counts as one, as in Word ----------
     {is: "range", a, b, sel: true for the Selection}, {is: "para", i}, {is: "font", r}, {is: "pf", r}, {is: "find", r, f}, {is: "repl", f}, {is: "paras", r}, {is: "table", i}, {is: "words" ...} */
  var COL = { "255": "red", "16711680": "blue", "8388608": "darkblue", "128": "darkred", "192": "darkred", "32768": "green", "-16777216": "auto", "0": "auto", "8388736": "purple" }, HI = { 0: "none", 7: "yellow", 4: "lightgreen", 3: "turquoise", 5: "pink" };
  var STY = { "-1": "normal", "-2": "h1", "-3": "h2", "-63": "title", "-35": "caption" }, AL = { 0: "", 1: "center", 2: "right", 3: "justify" };
  Prog.prototype.key = function (o) { return o.is + "|" + (o.a === undefined ? o.i === undefined ? "" : o.i : o.a + "-" + o.b); };
  Prog.prototype.len = function () { return this.d.paras.reduce(function (n, p) { return n + p.t.length + 1; }, 0); };
  Prog.prototype.start = function (i) { var n = 0, k; for (k = 0; k < i; k++) { n += this.d.paras[k].t.length + 1; } return n; };
  Prog.prototype.range = function (a, b) { var r = { is: "range", a: a, b: b === undefined ? a : b }; this.live.push(r); return r; };
  Prog.prototype.pr = function (i) { var a = this.start(i); return this.range(a, a + this.d.paras[i].t.length + 1); };   // a whole paragraph with its mark
  Prog.prototype.keep = function (q) { q.styled = true; this.d.paras = K.withStyles(q, q.styles || this.d.paras.styles); };
  Prog.prototype.words9 = function (r) { var s = this.d.paras.map(function (p) { return p.t; }).join("\r") + "\r"; return s.slice(r.a, r.b); };
  Prog.prototype.edit = function (a, b, t) {   // other words between a and b. Everything after them moves
    var end = this.len() - 1, q, d; a = Math.min(a, end); b = Math.min(b, end); t = str(t).replace(/\r\n|\r/g, "\n");
    q = W.replace(this.d.paras, a, b, t); if (!q) { throw Bad(NOPE + "this change of the text", this.line); }
    this.keep(q); d = t.length - (b - a);
    this.live.concat([this.d.sel]).forEach(function (r) { if (r.a === r.b && r.a === a && a === b) { return; } ["a", "b"].forEach(function (k) { if (r[k] >= b && !(k === "a" && r[k] === b && a === b)) { r[k] += d; } else if (r[k] > a) { r[k] = a; } }); });
    return t.length;
  };
  Prog.prototype.looks = function (r, fn) { var b = Math.min(r.b, this.len() - 1); if (r.a >= b) { this.next = fn; return; } this.keep(W.reshape(this.d.paras, r.a, b, fn)); };
  Prog.prototype.ofs = function (r) { var ps = this.d.paras, n = 0, l = []; ps.forEach(function (p, i) { var e = n + p.t.length + 1; if (n < Math.max(r.b, r.a + 1) && e > r.a) { l.push(i); } n = e; }); return l; };   // the paragraphs of a range
  Prog.prototype.form = function (r, set) { var on = this.ofs(r); this.keep(K.withStyles(this.d.paras.map(function (p, i) { if (on.indexOf(i) < 0) { return p; } var q = K.copy([p])[0]; q.f = W.changePara(q.f || "", set); return q; }), this.d.paras.styles)); };
  Prog.prototype.styleKey = function (v) {
    var k = typeof v === "number" ? STY[v] : "", self = this; if (typeof v === "string") { k = Object.keys(W.STYLES).filter(function (x) { return low(W.STYLES[x].name) === low(v) && (!/^[xy]-/.test(x) || self.d.paras.styles && self.d.paras.styles[x]); })[0]; }
    if (!k) { throw Run(5834, "Item with specified name does not exist."); } return k;
  };
  Prog.prototype.each = function (o) {
    var self = this; if (!isObj(o)) { throw Run(424, "Object required"); } if (o.is === "array") { return o.l.slice(); }
    if (o.is === "paras") { return this.ofs(o.r).map(function (i) { return { is: "para", i: i }; }); } if (o.is === "tables") { return W.tables(this.d.paras).map(function (t, i) { return { is: "table", i: i }; }); }
    if (o.is === "words") { var t = this.words9(o.r), re = /[^\s.,;:!?"()]+\s*|[.,;:!?"()]+\s*|\r/g, m, l = []; while ((m = re.exec(t))) { l.push(this.range(o.r.a + m.index, o.r.a + m.index + m[0].length)); } return l; }
    if (o.is === "chars") { return this.words9(o.r).split("").map(function (c, i) { return self.range(o.r.a + i, o.r.a + i + 1); }); }
    throw NO("For Each");
  };
  Prog.prototype.item = function (o, a) {
    var l, k = a[0]; if (!isObj(o)) { throw Run(13, MIS); } if (o.is === "array") { k = Math.round(num(k)); if (k < 0 || k >= o.l.length) { throw Run(9, "Subscript out of range"); } return o.l[k]; }
    if (o.is === "styles") { return { is: "style", k: this.styleKey(k) }; } if (o.is === "rows") { k = Math.round(num(k)); return { is: "row", i: o.i, n: k - 1 }; }
    if (!/^(paras|tables|words|chars)$/.test(o.is)) { throw NO("()"); }
    l = this.each(o); k = Math.round(num(k)); if (k < 1 || k > l.length) { throw Run(5941, "The requested member of the collection does not exist."); } return l[k - 1];
  };
  function rangeOf(self, o) { if (o.is === "sel") { return self.d.sel; } if (o.is === "para") { return self.pr(o.i); } if (o.is === "row") { var t = W.tables(self.d.paras)[o.i], c = t.cells.map(function (x, k) { return x.r === o.n ? t.at + k : -1; }).filter(function (k) { return k >= 0; }); if (!c.length) { throw Run(5941, "The requested member of the collection does not exist."); } return self.range(self.start(c[0]), self.start(c[c.length - 1]) + self.d.paras[c[c.length - 1]].t.length); } return o; }
  function same9(self, r, fn) { var ls = [], at = 0; self.d.paras.forEach(function (p) { W.unpack(p).forEach(function (l, i) { if (at + i >= r.a && at + i < Math.max(r.b, r.a + 1)) { ls.push(fn(W.formatOf(l))); } }); at += p.t.length + 1; }); return !ls.length ? 9999999 : ls.every(function (x) { return x === ls[0]; }) ? ls[0] : 9999999; }   // wdUndefined
  Prog.prototype.get = function (o, n) {
    var k = low(n), s, r, l, self = this;
    if (o === undefined) { throw this.unk ? Run(424, "Object required") : Run(91, "Object variable or With block variable not set"); } if (!isObj(o)) { throw Run(424, "Object required"); }
    if (o.is === "app") { if (k === "activedocument") { return { is: "doc" }; } if (k === "selection") { return { is: "sel" }; } if (k === "screenupdating") { return true; } throw NO(n); }
    if (o.is === "doc") {
      if (k === "name") { return this.name || "Document1"; } if (k === "content") { return this.range(0, this.len()); } if (k === "range") { return this.range(0, this.len()); }
      if (/^(paragraphs|words|characters)$/.test(k)) { return { is: { p: "paras", w: "words", c: "chars" }[k.charAt(0)], r: this.range(0, this.len()) }; } if (k === "tables" || k === "styles") { return { is: k }; }
      throw NO(n);
    }
    if (/^(paras|tables|words|chars|rows)$/.test(o.is)) { if (k === "count") { return o.is === "rows" ? W.tables(this.d.paras)[o.i].rows : this.each(o).length; } l = o.is === "rows" ? [] : this.each(o); if (k === "first" && l.length) { return l[0]; } if (k === "last" && l.length) { return l[l.length - 1]; } throw NO(n); }
    if (o.is === "table") { if (k === "rows") { return { is: "rows", i: o.i }; } if (k === "columns") { return { is: "count", n: W.tables(this.d.paras)[o.i].w.length }; } throw NO(n); }
    if (o.is === "count") { if (k === "count") { return o.n; } throw NO(n); }
    if (o.is === "style") { if (k === "font") { return { is: "font", st: o.k }; } if (k === "paragraphformat") { return { is: "pf", st: o.k }; } if (k === "namelocal") { return W.STYLES[o.k].name; } throw NO(n); }
    if (o.is === "font") {
      s = o.st ? null : o.r; l = o.st ? W.formatOf(K.styleDef(this.d.paras, o.st).l) : null; r = function (f) { return l ? f(l) : same9(self, s, f); };
      if (k === "bold" || k === "italic") { return r(function (f) { return f[k] ? -1 : 0; }); } if (k === "size") { return r(function (f) { return f.size; }); } if (k === "name") { return r(function (f) { return f.font; }); } if (k === "underline") { return r(function (f) { return f.underline ? 1 : 0; }); }
      if (k === "color") { return r(function (f) { var h = f.hex; return f.colour === "Automatic" ? -16777216 : f.colour === "Dark Red" ? 192 : parseInt(h.slice(1, 3), 16) + parseInt(h.slice(3, 5), 16) * 256 + parseInt(h.slice(5, 7), 16) * 65536; }); } throw NO(n);
    }
    if (o.is === "pf") { l = W.readPara(o.st ? K.styleDef(this.d.paras, o.st).f : this.d.paras[this.ofs(o.r)[0]].f); if (k === "alignment") { return { center: 1, right: 2, justify: 3 }[l.al] || 0; } if (k === "spaceafter") { return l.sa; } if (k === "spacebefore") { return l.sb; } if (k === "keepwithnext") { return l.kn ? -1 : 0; } if (k === "pagebreakbefore") { return l.pb ? -1 : 0; } throw NO(n); }
    if (o.is === "find") { if (k === "replacement") { return { is: "repl", f: o.f }; } if (k === "found") { return !!o.f.found; } if (k === "text") { return o.f.text || ""; } if (/^(clearformatting|execute)$/.test(k)) { return this.meth(o, n, []); } throw NO(n); }
    if (o.is === "repl") { if (k === "font") { return { is: "font", rf: o.f }; } if (k === "text") { return o.f.put || ""; } throw NO(n); }
    r = rangeOf(this, o);
    if (o.is === "para") { if (k === "range") { return r; } if (k === "alignment" || k === "spaceafter" || k === "spacebefore" || k === "keepwithnext") { return this.get({ is: "pf", r: r }, n); } if (k === "format") { return { is: "pf", r: r }; } }
    if (k === "text") { return this.words9(r); } if (k === "start") { return r.a; } if (k === "end") { return r.b; } if (k === "font") { return { is: "font", r: r }; } if (k === "paragraphformat") { return { is: "pf", r: r }; } if (k === "range") { return this.range(r.a, r.b); }
    if (k === "style") { return W.STYLES[W.styleOf(this.d.paras[this.ofs(r)[0]])].name; } if (k === "bold" || k === "italic") { return this.get({ is: "font", r: r }, n); }
    if (/^(paragraphs|words|characters)$/.test(k)) { return { is: { p: "paras", w: "words", c: "chars" }[k.charAt(0)], r: r }; }
    if (k === "find") { if (o.is === "sel") { this.fs = this.fs || {}; return { is: "find", r: o, f: this.fs }; } r.fd = r.fd || {}; return { is: "find", r: r, f: r.fd }; }
    if (k === "type" && o.is === "sel") { return r.a === r.b ? 1 : 2; }
    if (/^(select|delete|insertparagraphafter|typeparagraph|typebackspace|wholestory|homekey|endkey|moveup|movedown|moveleft|moveright|collapse|clearformatting)$/.test(k)) { return this.meth(o, n, []); }
    throw NO(n);
  };
  function lookOf(self, k, v, was) {   // one property of Font as a change of a look
    var f;
    if (k === "bold" || k === "italic") { v = num(v); return k === "bold" ? { b: v === 9999998 ? !was : !!v } : { i: v === 9999998 ? !was : !!v }; }
    if (k === "underline") { return { u: num(v) !== 0 }; } if (k === "size") { v = num(v); if (v < 1 || v > 1638) { throw Run(5149, "The measurement must be between 1 pt and 1638 pt."); } return { s: v }; }
    if (k === "name") { f = Object.keys(K.FONTS).filter(function (x) { return low(K.FONTS[x]) === low(v); })[0]; if (!f) { throw Bad(NOPE + "the font " + v, self.line); } return { f: f }; }
    if (k === "color") { v = num(v); f = COL[v]; if (!f) { var c = [v & 255, v >> 8 & 255, v >> 16 & 255], most = 1e9; Object.keys(K.COLOURS).forEach(function (x) { var h = K.COLOURS[x][1], d = [1, 3, 5].reduce(function (m, p, i) { return m + Math.pow(parseInt(h.substr(p, 2), 16) - c[i], 2); }, 0); if (d < most) { most = d; f = x; } }); } return { c: f }; }
    throw NO(k);
  }
  function formOf(k, v) { v = num(v); if (k === "alignment") { return { al: AL[v] || "" }; } if (k === "spaceafter") { return { sa: v }; } if (k === "spacebefore") { return { sb: v }; } if (k === "keepwithnext") { return { kn: !!v }; } if (k === "pagebreakbefore") { return { pb: !!v }; } throw NO(k); }
  Prog.prototype.set = function (o, n, v) {
    var k = low(n), r, self = this, d, c, on;
    if (o === undefined) { throw this.unk ? Run(424, "Object required") : Run(91, "Object variable or With block variable not set"); } if (!isObj(o)) { throw Run(424, "Object required"); }
    if (o.is === "app") { if (k === "screenupdating") { return; } throw NO(n); }
    if (o.is === "font" && o.rf) { o.rf.look = Object.assign(o.rf.look || {}, lookOf(this, k, v)); return; }
    if (o.is === "font" && o.st || o.is === "pf" && o.st) { d = K.styleDef(this.d.paras, o.st); c = Object.assign({}, d); if (o.is === "font") { c.l = W.changeLook(d.l, lookOf(this, k, v, W.formatOf(d.l)[k])); } else { c.f = W.changePara(d.f, formOf(k, v)); } this.keep(MORE.X.setStyle(this.d.paras, o.st, c)); return; }
    if (o.is === "font") { on = same9(this, o.r, function (f) { return !!f[k]; }) === true; c = lookOf(this, k, v, on); this.looks(o.r, function (l) { return W.changeLook(l, c); }); return; }
    if (o.is === "pf") { this.form(o.r, formOf(k, v)); return; }
    if (o.is === "find") { if (k === "text") { o.f.text = str(v); return; } if (/^match(case|wildcards|wholeword)$/.test(k)) { o.f[k] = !!num(v); return; } if (/^(forward|wrap|format|matchsoundslike|matchallwordforms)$/.test(k)) { return; } if (k === "style") { throw Bad(NOPE + "Find with a style", this.line); } throw NO(n); }
    if (o.is === "repl") { if (k === "text") { o.f.put = str(v); return; } if (k === "style") { o.f.style = this.styleKey(isObj(v) ? W.STYLES[v.k].name : v); return; } throw NO(n); }
    r = rangeOf(this, o);
    if (k === "text") { if (o.is === "para") { throw NO(n); } c = this.edit(r.a, Math.min(r.b, this.len() - 1), v); r.b = r.a + c; return; }
    if (k === "style") { d = isObj(v) ? v.k : this.styleKey(v); on = this.ofs(r); this.keep(W.giveStyle(this.d.paras, on.map(function (i) { return self.d.paras[i]; }), d)); return; }
    if (k === "bold" || k === "italic") { this.set({ is: "font", r: r }, n, v); return; }
    if (k === "highlightcolorindex") { v = HI[num(v)]; if (!v) { throw Bad(NOPE + "this highlight color", this.line); } this.looks(r, function (l) { return W.changeLook(l, { h: v }); }); return; }
    if (o.is === "para" && /^(alignment|spaceafter|spacebefore|keepwithnext|pagebreakbefore)$/.test(k)) { this.form(r, formOf(k, v)); return; }
    if (/^(start|end)$/.test(k) && o.is !== "para") { r[k === "start" ? "a" : "b"] = num(v); return; }
    if (k === "font" || k === "find") { throw Run(438, "Object doesn't support this property or method: " + n); }
    throw NO(n);
  };
  Prog.prototype.move = function (dir, a) {   // HomeKey, EndKey, MoveUp, MoveDown, MoveLeft, MoveRight: a = [unit, count, extend]
    var s = this.d.sel, u = a[0], n = a[1] === undefined ? 1 : num(a[1]), ex = num(a[2]) === 1, ps = this.d.paras, end = this.len() - 1, at = this.back ? s.a : s.b, f, k, t, self = this;
    if (/key$/.test(dir)) { ex = num(a[1]) === 1; n = 1; u = u === undefined ? 5 : num(u); f = K.find(ps, at); at = u === 6 ? dir === "homekey" ? 0 : end : dir === "homekey" ? at - f.o : at - f.o + ps[f.i].t.length; }
    else {
      u = u === undefined ? /left|right/.test(dir) ? 1 : 5 : num(u); t = this.words9({ a: 0, b: end + 1 });
      if (!ex && s.a !== s.b && /left|right/.test(dir)) { at = dir === "moveleft" ? s.a : s.b; n--; }
      for (k = 0; k < n; k++) {
        f = K.find(ps, at);
        if (/up|down/.test(dir)) { if (dir === "movedown") { at = f.i + 1 < ps.length ? u === 4 || ex && u === 4 ? self.start(f.i + 1) : self.start(f.i + 1) + Math.min(f.o, ps[f.i + 1].t.length) : end; } else { at = u === 4 ? f.o ? self.start(f.i) : f.i ? self.start(f.i - 1) : 0 : f.i ? self.start(f.i - 1) + Math.min(f.o, ps[f.i - 1].t.length) : 0; } }
        else if (u === 2) { if (dir === "moveright") { while (at < end && /[^\s]/.test(t.charAt(at))) { at++; } while (at < end && /[ \r]/.test(t.charAt(at))) { at++; if (t.charAt(at - 1) === "\r") { break; } } } else { while (at > 0 && /\s/.test(t.charAt(at - 1))) { at--; } while (at > 0 && /[^\s]/.test(t.charAt(at - 1))) { at--; } } }
        else { at += dir === "moveright" ? 1 : -1; }
      }
    }
    at = Math.max(0, Math.min(end, at));
    if (!ex) { s.a = s.b = at; this.back = false; this.anchor = undefined; } else { if (this.anchor === undefined) { this.anchor = this.back ? s.b : s.a; } s.a = Math.min(this.anchor, at); s.b = Math.max(this.anchor, at); this.back = at < this.anchor; }
    this.next = null;
    return n;
  };
  Prog.prototype.type = function (t) { var s = this.d.sel, a = s.a, n = this.edit(s.a, s.b, t), f = this.next; if (f && n) { this.keep(W.reshape(this.d.paras, a, a + n, f)); } s.a = s.b = a + n; if (f) { this.next = f; } };
  Prog.prototype.replaceAll = function (o, all) {
    var f = o.f, end = this.len() - 1, whole = o.r.is === "sel" ? this.d.sel.a === this.d.sel.b : false, r = o.r.is === "sel" ? this.d.sel : o.r, a = whole ? 0 : r.a, b = whole ? end : Math.min(r.b, end), s = MORE.X.search(this.d.paras, { f: f.text || "", r: "", w: !!f.matchwildcards, m: !!f.matchcase, ff: "", rf: "" }), hits, self = this, n = 0;
    if (s.bad) { throw Run(5560, s.bad); }
    hits = s.hits.filter(function (h) { return h.a >= a && h.b <= b; });
    if (!all) { n = hits[0]; f.found = !!n; if (n && o.r.is === "sel") { this.d.sel.a = n.a; this.d.sel.b = n.b; } else if (n) { r.a = n.a; r.b = n.b; } return !!n; }
    if (!hits.length) { return false; }
    if (/\\\d|\^/.test(f.put || "")) { s = MORE.X.replaceX(this.d.paras, { f: f.text || "", r: f.put || "", w: !!f.matchwildcards, m: !!f.matchcase, ff: "", rf: "" }); if (s.bad) { throw Run(5560, s.bad); } this.keep(s.paras); return true; }
    hits.slice().reverse().forEach(function (h) { var put = f.put === undefined ? "" : f.put, keep2 = put === "" && (f.look || f.style), len = keep2 ? h.b - h.a : self.edit(h.a, h.b, put); if (f.look && len) { self.keep(W.reshape(self.d.paras, h.a, h.a + len, function (l) { return W.changeLook(l, f.look); })); } if (f.style) { self.keep(W.giveStyle(self.d.paras, [self.d.paras[K.find(self.d.paras, h.a).i]], f.style)); } n++; });
    return n > 0;
  };
  Prog.prototype.meth = function (o, n, a, f) {
    var k = low(n), self = this, v = function (names) { return self.args(a, f, names); }, r, x, t;
    if (o === undefined) { throw this.unk ? Run(424, "Object required") : Run(91, "Object variable or With block variable not set"); } if (!isObj(o)) { throw Run(424, "Object required"); }
    if (o.is === "debug") { if (k === "print") { this.out.push(["print", v([]).map(str).join(" ")]); return; } throw NO(n); }
    if (o.is === "doc") { if (k === "range") { x = v(["Start", "End"]); return this.range(x[0] === undefined ? 0 : num(x[0]), x[1] === undefined ? this.len() : Math.min(num(x[1]), this.len())); } if (k === "save" || k === "saveas2" || k === "printout" || k === "close") { throw Bad(NOPE + n, this.line); } }
    if (o.is === "app" && k === "run") { throw Bad(NOPE + n, this.line); }
    if (o.is === "table") { if (k === "cell") { x = v(["Row", "Column"]); t = W.tables(this.d.paras)[o.i]; r = -1; t.cells.forEach(function (c, i) { if (c.r === num(x[0]) - 1 && c.c === num(x[1]) - 1) { r = t.at + i; } }); if (r < 0) { throw Run(5941, "The requested member of the collection does not exist."); } return { is: "para", i: r }; } throw NO(n); }
    if (o.is === "find") {
      if (k === "clearformatting") { return; }
      if (k === "execute") { x = v(["FindText", "MatchCase", "MatchWholeWord", "MatchWildcards", "MatchSoundsLike", "MatchAllWordForms", "Forward", "Wrap", "Format", "ReplaceWith", "Replace"]); if (x[0] !== undefined) { o.f.text = str(x[0]); } if (x[1] !== undefined) { o.f.matchcase = !!num(x[1]); } if (x[3] !== undefined) { o.f.matchwildcards = !!num(x[3]); } if (x[9] !== undefined) { o.f.put = str(x[9]); } if (num(x[10]) === 1) { throw Bad(NOPE + "Replace:=wdReplaceOne", this.line); } return this.replaceAll(o, num(x[10]) === 2); }
      throw NO(n);
    }
    if (o.is === "repl") { if (k === "clearformatting") { delete o.f.look; delete o.f.style; return; } throw NO(n); }
    if (/^(paras|tables|words|chars|styles|rows)$/.test(o.is)) { if (k === "item") { return this.item(o, v(["Index"])); } throw NO(n); }
    if (/^(paragraphs|words|characters|tables|styles|rows)$/.test(k) && a.length) { return this.item(this.get(o, n), v(["Index"])); }
    r = rangeOf(this, o);
    if (k === "insertafter") { x = str(v(["Text"])[0]); t = Math.min(r.b, this.len() - 1); if (o.is !== "sel" && r.b > t || o.is === "para") { t = r.b - 1; } this.edit(t, t, x); r.b = Math.max(r.b, t + x.length); return; }
    if (k === "insertbefore") { x = str(v(["Text"])[0]); t = r.a; this.edit(t, t, x); r.a = t; return; }
    if (k === "insertparagraphafter") { t = Math.min(r.b, this.len() - 1); this.edit(t, t, "\n"); return; }
    if (k === "delete") { if (r.a === r.b) { this.edit(r.a, r.a + 1, ""); } else if (r.b >= this.len() && r.a > 0) { this.edit(r.a - 1, this.len() - 1, ""); } else { this.edit(r.a, r.b, ""); } return; }
    if (k === "select") { this.d.sel.a = r.a; this.d.sel.b = Math.min(r.b, this.len() - 1); this.anchor = undefined; return; }
    if (k === "collapse") { x = v(["Direction"])[0]; if (x !== undefined && num(x) === 0) { r.a = r.b; } else { r.b = r.a; } return; }
    if (o.is === "sel") {
      if (k === "typetext") { this.type(str(v(["Text"])[0])); return; } if (k === "typeparagraph") { this.type("\n"); return; } if (k === "typebackspace") { if (r.a === r.b) { if (r.a) { this.edit(r.a - 1, r.a, ""); } } else { this.edit(r.a, r.b, ""); } r.b = r.a; return; }
      if (k === "wholestory") { r.a = 0; r.b = this.len() - 1; return; } if (k === "homekey" || k === "endkey") { return this.move(k, v(["Unit", "Extend"])); } if (/^move(up|down|left|right)$/.test(k)) { return this.move(k, v(["Unit", "Count", "Extend"])); }
      if (/^(cut|copy|paste|typedate|insertfile|goto)$/.test(k)) { throw Bad(NOPE + n, this.line); }
    }
    throw NO(n);
  };

  /* Runs the Sub "name". d: {paras, sel}. opt: ans (answers for InputBox), ask (true: stop at a question without an answer). -> {ok, paras, sel, out, err, line, ask} */
  function run(code, name, d, opt) {
    var P, r = { ok: false, out: [], paras: d.paras, sel: d.sel }, p;
    opt = opt || {};
    try {
      P = new Prog(code, null, opt); P.d = { paras: K.withStyles(K.copy(d.paras), d.paras.styles), sel: { a: d.sel ? d.sel.a : 0, b: d.sel ? d.sel.b : 0 } }; P.live = []; P.name = opt.name; P.compile(); p = P.find(name);
      if (!p) { throw Bad("There is no macro with the name " + name + "."); } if (p.fn) { throw Bad("A Function does not run by itself."); }
      P.call(p, []); r.ok = true;
    } catch (e) { if (e.asks) { r.ask = e.asks; } else if (!e.comp && e.num === undefined) { throw e; } r.err = e.asks ? "" : (e.comp ? "Compile error: " : "Run-time error '" + e.num + "': ") + e.message; r.line = e.line || P && P.line; }
    if (/^Compile/.test(r.err || "")) { return r; }   // nothing has happened yet
    if (P) { r.out = P.out; if (P.d) { r.paras = P.d.paras; r.sel = { a: Math.min(P.d.sel.a, P.len() - 1), b: Math.min(P.d.sel.b, P.len() - 1) }; } }
    return r;
  }
  function compile(code) { try { var P = new Prog(code, null, {}); P.compile(); return ""; } catch (e) { if (!e.comp && e.num === undefined) { throw e; } return e.message + (e.line ? " (line " + e.line + ")" : ""); } }

  X0.vba = { run: run, compile: compile, parse: parse };

  /* ---------- The macros of the page ---------- */
  function codeOf(j, file) { var m = j.mods && j.mods[file] || {}; return Object.keys(m).map(function (k) { return m[k]; }).join("\n"); }
  function subsOf(code) { var out = [], m, re = /^\s*(?:Public\s+)?Sub\s+([A-Za-z]\w*)/gim; while ((m = re.exec(code))) { out.push(m[1]); } return out; }
  function allMacros(j) { var out = []; Object.keys(j.mods || {}).forEach(function (f) { Object.keys(j.mods[f]).forEach(function (m) { subsOf(j.mods[f][m]).forEach(function (n) { out.push({ f: f, m: m, n: n }); }); }); }); return out; }
  function setCode(j, f, m, code) { var o = JSON.parse(JSON.stringify(j.mods || {})); o[f] = o[f] || {}; if (code === null) { delete o[f][m]; } else { o[f][m] = code; } j.mods = o; }
  function dropSub(code, n) { return code.replace(new RegExp("^[ \\t]*Sub\\s+" + n + "\\b[\\s\\S]*?^[ \\t]*End Sub[ \\t]*\\n?", "im"), ""); }
  function putSub(j, f, m, n, lines, d) { var c = dropSub(j.mods && j.mods[f] && j.mods[f][m] || "", n).replace(/\s+$/, ""); setCode(j, f, m, (c ? c + "\n\n" : "") + "Sub " + n + "()\n" + (d ? "' " + d + "\n" : "") + lines.map(function (l) { return "  " + l; }).join("\n") + "\nEnd Sub\n"); }
  function badName(n) { return !n ? "Type a name for the macro." : /\s/.test(n) ? "A macro name cannot have a space." : !/^[A-Za-z]/.test(n) ? "A macro name starts with a letter." : !/^\w+$/.test(n) ? "Use only letters, digits and _." : ""; }
  X0.vbs = { putSub: putSub, setCode: setCode, dropSub: dropSub, codeOf: codeOf, all: allMacros, badName: badName };
  X0.vbaRun = function (paras, j, file, name, ans, sel) {   // for scripts: runs a macro of the page. {paras, sel}
    var r = run(codeOf(j, file), name, { paras: paras, sel: sel || { a: 0, b: 0 } }, { ans: ans }); if (!r.ok) { throw new Error(r.err + " line " + r.line); }
    j.ran = Object.assign({}, j.ran); j.ran[name] = (j.ran[name] || 0) + 1; j.said = (j.said || []).concat(r.out.filter(function (o) { return o[0] === "msg"; }).map(function (o) { return o[1]; })).slice(-20); return r;
  };
  var KEYS9 = [["Ctrl + Home: start of the document", "Selection.HomeKey Unit:=wdStory"], ["Ctrl + End: end of the document", "Selection.EndKey Unit:=wdStory"], ["Home: start of the line", "Selection.HomeKey Unit:=wdLine"], ["End: end of the line", "Selection.EndKey Unit:=wdLine"], ["Shift + End: select to the end of the line", "Selection.EndKey Unit:=wdLine, Extend:=wdExtend"],
    ["Ctrl + \u2193: next paragraph", "Selection.MoveDown Unit:=wdParagraph, Count:=1"], ["Ctrl + \u2191: paragraph before", "Selection.MoveUp Unit:=wdParagraph, Count:=1"], ["Ctrl + \u2192: next word", "Selection.MoveRight Unit:=wdWord, Count:=1"], ["Ctrl + A: select all", "Selection.WholeStory"], ["Enter: new paragraph", "Selection.TypeParagraph"]];
  function keyCode(e) {
    var c = e.ctrlKey || e.metaKey, s = e.shiftKey ? ", Extend:=wdExtend" : "", k = e.key;
    if (k === "Home" || k === "End") { return "Selection." + k + "Key Unit:=" + (c ? "wdStory" : "wdLine") + s; } if (k === "ArrowDown" || k === "ArrowUp") { return "Selection.Move" + k.slice(5) + " Unit:=" + (c ? "wdParagraph" : "wdLine") + ", Count:=1" + s; } if (k === "ArrowLeft" || k === "ArrowRight") { return "Selection.Move" + k.slice(5) + " Unit:=" + (c ? "wdWord" : "wdCharacter") + ", Count:=1" + s; }
    if (k === "Enter") { return "Selection.TypeParagraph"; } if (k === "Backspace") { return "Selection.TypeBackspace"; } if (c && /^[aA]$/.test(k)) { return "Selection.WholeStory"; } if (c && /^[bB]$/.test(k)) { return "Selection.Font.Bold = wdToggle"; } if (c && /^[iI]$/.test(k)) { return "Selection.Font.Italic = wdToggle"; }
    return "";
  }
  function vq(t) { return '"' + String(t).replace(/"/g, '""') + '"'; }

  X0.part(function (p) {
    var env = p.env, has = p.has, jobs = p.jobs, B = p.B, rec = null, bound = false, r, el = function (t, c, x) { return K.elx(t, c, x); };
    if (!["macros", "recorder", "vbe", "macorg", "trust"].some(has)) { return; }
    function files() { return (env.cfg.mfiles || ["Normal.dotm", "Document1.docm"]).slice(); }
    function put(x) { x.paras.styled = true; env.swapKeep(x.paras); env.sel = { a: x.sel.a, b: x.sel.b }; env.draw(); env.showSel(); }
    function now() { p.sel(); return { paras: env.paras, sel: { a: env.sel.a, b: env.sel.b } }; }
    var kept = null;   // the look that the next letters get, after Bold with nothing selected
    function act(line) {   // one thing that a person does: the same code runs and is recorded
      var d = now(), code = (kept ? kept + "\n" : "") + line, x = run("Sub M()\n" + code + "\nEnd Sub", "M", d), last;
      if (!x.ok) { env.say(x.err, true); return; }
      kept = /^Selection\.Font/.test(line) && d.sel.a === d.sel.b ? (kept ? kept + "\n" : "") + line : /^Selection\.TypeText/.test(line) ? kept : null;
      put(x);
      if (rec) { last = rec.l[rec.l.length - 1]; if (/^Selection\.TypeText/.test(line) && /^Selection\.TypeText/.test(last || "")) { rec.l[rec.l.length - 1] = last.slice(0, -1) + line.replace(/^Selection\.TypeText Text:="/, ""); } else { line.split("\n").forEach(function (l) { rec.l.push(l); }); } }
      env.say((rec ? "\u25cf Recorded: " : "Done: ") + line.split("\n")[0] + (/\n/.test(line) ? " ..." : ""));
    }
    function type(t) { act("Selection.TypeText Text:=" + vq(t)); }
    function labels() { if (B.recm && B.recm.firstChild) { B.recm.firstChild.textContent = rec ? "\u25a0 Stop Recording" : "Record Macro"; B.recm.classList.toggle("is-rec", !!rec); } env.app.classList.toggle("is-recording", !!rec); }
    function start(v) { rec = { n: v.n, f: v.s, l: [], v: v }; kept = null; labels(); env.say("\u25cf The recorder is on. Word writes down everything that you do. The mouse cannot select text now: use the keys."); if (!env.touchy()) { env.page.focus({ preventScroll: true }); env.showSel(); } }
    function stop() { var v = rec.v, m; putSub(jobs(), rec.f, "NewMacros", rec.n, rec.l, v.d); m = Object.assign({}, jobs().macs); m[rec.n] = { in: rec.f, key: v.a === "key" ? v.k : "", btn: v.a === "btn", d: v.d }; jobs().macs = m; rec = null; labels(); buttons(); p.did("The macro " + v.n + " is ready. It is in " + v.s + "."); }
    function say(out, t) { var l = out.filter(function (o) { return o[0] !== "ask"; }), b; if (!l.length) { env.say(t); return; } b = p.box("Microsoft Word"); l.forEach(function (o) { b.add(el("p", "wd-bb-see", (o[0] === "print" ? "Immediate window: " : "") + o[1])); }); b.btn("OK", true, b.close); env.say(t); }
    function go(file, name, done) {   // runs a macro. Questions of InputBox come one after the other
      var ans = [], d = now(), code = codeOf(jobs(), file);
      (function again() {
        var x = run(code, name, d, { ans: ans, ask: true, name: env.cfg.docname });
        if (x.ask) { p.form("Microsoft Word", [{ k: "t", label: x.ask[0], type: "text", v: x.ask[1], wide: true }], function (v) { ans.push(v.t); again(); }); return; }
        put(x);
        if (!x.ok) { env.changed(); if (done) { done(x); } else { env.say(x.err + (x.line ? " (line " + x.line + ")" : ""), true); } return; }
        jobs().ran = Object.assign({}, jobs().ran); jobs().ran[name] = (jobs().ran[name] || 0) + 1; jobs().said = (jobs().said || []).concat(x.out.filter(function (o) { return o[0] === "msg"; }).map(function (o) { return o[1]; })).slice(-20);
        env.changed(); if (done) { done(x); } say(x.out, "The macro " + name + " did its work.");
      }());
    }
    if (has("macros")) {
      r = p.row("View > Macros");
      p.button(r, "recm", "Record Macro", function () {
        if (rec) { stop(); return; }
        p.sel();
        p.form("Record Macro", [{ k: "n", label: "Macro name", type: "text", v: "Macro1" }, { k: "a", label: "Assign macro to", type: "pick", v: "", opts: [["", "(nothing)"], ["btn", "Button (Quick Access Toolbar)"], ["key", "Keyboard"]] }, { k: "k", label: "Press new shortcut key (for Keyboard)", type: "text", v: "Ctrl+Alt+" }, { k: "s", label: "Store macro in", type: "pick", v: files()[0], opts: files().map(function (f) { return [f, f === "Normal.dotm" ? "All Documents (Normal.dotm)" : /dotm$/.test(f) ? "Documents Based On " + f : f + " (document)"]; }) }, { k: "d", label: "Description", type: "text", v: "", wide: true }],
          function (v) { start({ n: v.n.trim(), a: v.a, k: v.k.trim().replace(/\s/g, ""), s: v.s, d: v.d.trim() }); }, { check: function (v) { return badName(v.n.trim()) || (v.a === "key" && !/^(Ctrl\+)?(Alt\+)?(Shift\+)?[A-Z0-9]$/i.test(v.k.trim().replace(/\s/g, "")) ? "Type a shortcut such as Ctrl+Alt+R." : v.a === "key" && /^Ctrl\+[CVXZASPBI]$/i.test(v.k.replace(/\s/g, "")) ? "Word uses this shortcut already. Choose Ctrl+Alt and a letter." : ""); } });
      });
      p.button(r, "viewm", "View Macros", function () {
        var b = p.box("Macros"), l, fill = function () { b.fill(l, allMacros(jobs()).map(function (m, k) { return [String(k), m.n + "  (" + m.f + ")"]; })); if (l.options.length) { l.selectedIndex = 0; } };
        l = b.pick("mac", "Macro name", [], undefined, 6); fill();
        function one() { var m = allMacros(jobs())[+l.value]; if (!m || l.selectedIndex < 0) { b.msg("There is no macro here. Record one first."); return null; } return m; }
        b.btn("Run", true, function () { var m = one(); if (m) { b.close(); go(m.f, m.n); } });
        if (has("vbe")) { b.btn("Edit", false, function () { var m = one(); if (m) { b.close(); editor(m.f + "|" + m.m, m.n); } }); }
        b.btn("Delete", false, function () { var m = one(), c, o; if (!m) { return; } c = dropSub(jobs().mods[m.f][m.m], m.n); setCode(jobs(), m.f, m.m, c.trim() ? c : null); o = Object.assign({}, jobs().macs); delete o[m.n]; jobs().macs = o; buttons(); env.changed(); fill(); b.msg("The macro " + m.n + " is deleted."); });
        if (has("macorg")) { b.btn("Organizer...", false, function () { b.close(); organizer(); }); }
        b.btn("Cancel", false, b.close);
      });
    }
    var bar = null;
    function buttons() {   // macros with a button or a shortcut
      if (!bar) { return; } bar.textContent = ""; var m = jobs().macs || {}, n = 0;
      Object.keys(m).forEach(function (k) { if (!m[k].btn && !m[k].key || !allMacros(jobs()).some(function (x) { return x.n === k; })) { return; } var b = el("button", "wd-rb wd-macb", (m[k].btn ? "\u2699 " : "") + k + (m[k].key ? " (" + m[k].key + ")" : "")); b.type = "button"; b.addEventListener("mousedown", function (e) { e.preventDefault(); }); b.addEventListener("click", function () { go(m[k].in, k); }); bar.appendChild(b); n++; });
      bar.parentNode.hidden = !n;
    }
    if (has("macros")) { r = p.row("Your macros"); bar = el("span", "wd-macbar"); r.appendChild(bar); }
    if (has("recorder")) {
      r = p.row("Home");
      p.button(r, "rb", "Bold", function () { act("Selection.Font.Bold = wdToggle"); }); p.button(r, "ri", "Italic", function () { act("Selection.Font.Italic = wdToggle"); });
      p.menu(r, "rs", "Font Size", function () { return [11, 12, 14, 16, 18, 24].map(function (n) { return { label: String(n), go: function () { act("Selection.Font.Size = " + n); } }; }); });
      p.menu(r, "rf", "Font", function () { return ["Arial", "Calibri", "Georgia", "Verdana"].map(function (n) { return { label: n, go: function () { act('Selection.Font.Name = "' + n + '"'); } }; }); });
      p.menu(r, "rc", "Font Color", function () { return [["Automatic", "wdColorAutomatic"], ["Red", "wdColorRed"], ["Dark Red", "wdColorDarkRed"], ["Dark Blue", "wdColorDarkBlue"], ["Green", "wdColorGreen"]].map(function (n) { return { label: n[0], go: function () { act("Selection.Font.Color = " + n[1]); } }; }); });
      p.menu(r, "rst", "Styles", function () { return ["Normal", "Heading 1", "Heading 2", "Title"].map(function (n) { return { label: n, go: function () { act('Selection.Style = ActiveDocument.Styles("' + n + '")'); } }; }); });
      p.menu(r, "ra", "Align", function () { return ["Left", "Center", "Right"].map(function (n) { return { label: n, go: function () { act("Selection.ParagraphFormat.Alignment = wdAlignParagraph" + n); } }; }); });
      p.menu(r, "rsp", "Space After", function () { return [0, 6, 12, 18].map(function (n) { return { label: n + " pt", go: function () { act("Selection.ParagraphFormat.SpaceAfter = " + n); } }; }); });
      p.button(r, "rr", "Replace", function () { p.sel(); p.form("Find and Replace", [{ k: "f", label: "Find what", type: "text", v: "" }, { k: "r", label: "Replace with", type: "text", v: "" }, { k: "b", label: "New format: bold", type: "tick" }], function (v) { act(["Selection.Find.ClearFormatting", "Selection.Find.Replacement.ClearFormatting"].concat(v.b ? ["Selection.Find.Replacement.Font.Bold = True"] : [], ["With Selection.Find", "  .Text = " + vq(v.f), "  .Replacement.Text = " + vq(v.r), "  .Forward = True", "  .Wrap = wdFindContinue", "End With", "Selection.Find.Execute Replace:=wdReplaceAll"]).join("\n")); }, { check: function (v) { return v.f ? "" : "Type what Word must find."; }, ok: "Replace All" }); });
      p.button(r, "rt", "Type Text", function () { p.sel(); p.form("Type at the cursor", [{ k: "t", label: "Text", type: "text", v: "", wide: true }], function (v) { if (v.t) { type(v.t); } }); });
      p.menu(r, "rk", "Keys", function () { return KEYS9.map(function (k) { return { label: k[0], go: function () { act(k[1]); } }; }); });
    }
    function editor(at, sub) {
      var j = jobs(), all = [], b, m, t, st, cur, lines;
      Object.keys(j.mods || {}).forEach(function (f) { Object.keys(j.mods[f]).forEach(function (x) { all.push([f + "|" + x, f + ": " + x]); }); });
      if (!all.length) { setCode(j, files()[0], "NewMacros", ""); all.push([files()[0] + "|NewMacros", files()[0] + ": NewMacros"]); }
      b = p.box("Microsoft Visual Basic for Applications"); m = b.pick("mod", "Module", all, at || all[0][0]); t = b.text("code", "Code", "", 14); t.classList.add("wd-vbe"); t.style.width = "100%"; t.setAttribute("wrap", "off"); t.setAttribute("autocapitalize", "off"); t.parentNode.classList.add("wd-vbe-wrap"); st = b.add(el("p", "wd-bb-see")); st.setAttribute("aria-live", "polite"); st.hidden = true;
      function where() { return m.value.split("|"); }
      function load() { cur = where(); t.value = jobs().mods[cur[0]][cur[1]] || ""; if (sub) { var i = t.value.search(new RegExp("Sub\\s+" + sub + "\\b", "i")); if (i > 0) { t.setSelectionRange(i, i); t.scrollTop = (t.value.slice(0, i).split("\n").length - 2) * 20; } sub = ""; } }
      function save() { setCode(jobs(), cur[0], cur[1], t.value); buttons(); }
      function tell(x, bad) { st.hidden = false; st.textContent = x; st.classList.toggle("is-bad", !!bad); }
      function mark(n) { var l = t.value.split("\n"), a = l.slice(0, n - 1).join("\n").length + (n > 1 ? 1 : 0); t.focus({ preventScroll: true }); t.setSelectionRange(a, a + (l[n - 1] || "").length); }
      m.addEventListener("change", load); t.addEventListener("input", save); load();
      t.addEventListener("keydown", function (e) { if (e.key === "Tab" && !e.shiftKey) { e.preventDefault(); var a = t.selectionStart; t.setRangeText("  ", a, t.selectionEnd, "end"); save(); } if (e.key === "F5") { e.preventDefault(); play(); } });
      function play() {   // the Sub with the cursor
        save(); var code = codeOf(jobs(), cur[0]), before = subsOf(t.value.slice(0, t.selectionStart + 1).replace(/[^\n]*$/, function (x) { return t.value.slice(t.selectionStart + 1 - x.length).split("\n")[0]; })), name = before[before.length - 1] || subsOf(t.value)[0], bad = compile(code);
        if (bad) { tell("Compile error: " + bad, true); lines = /\(line (\d+)\)$/.exec(bad); if (lines && Object.keys(jobs().mods[cur[0]]).length === 1) { mark(+lines[1]); } return; }
        if (!name) { tell("There is no Sub in this module.", true); return; }
        go(cur[0], name, function (x) { if (!x.ok) { tell(x.err + (x.line ? " (line " + x.line + ")" : ""), true); mark(x.line || 1); } else { tell("The macro " + name + " did its work. Look at the page."); } });
      }
      b.btn("\u25b6 Run (F5)", true, play);
      b.btn("Compile", false, function () { save(); var bad = compile(codeOf(jobs(), cur[0])); tell(bad ? "Compile error: " + bad : "No mistakes were found.", !!bad); });
      b.btn("Close", false, function () { save(); b.close(); p.env.changed(); });
    }
    if (has("vbe")) { p.button(p.row("Developer"), "vbe", "Visual Basic", function () { p.sel(); editor(""); }); }
    function organizer() {
      var b = p.box("Organizer: Macro Project Items"), a, z, la, lz, fs = files().concat(Object.keys(jobs().mods || {})).filter(function (f, k, l) { return l.indexOf(f) === k; }), mods = function (f) { return Object.keys(jobs().mods && jobs().mods[f] || {}); }, fill = function () { b.fill(la, mods(a.value)); b.fill(lz, mods(z.value)); la.selectedIndex = lz.selectedIndex = -1; };
      a = b.pick("fa", "In", fs, fs[0]); la = b.pick("la", "Modules in this file", [], undefined, 4); z = b.pick("fz", "To", fs, fs[1]); lz = b.pick("lz", "Modules in this file", [], undefined, 4); a.addEventListener("change", fill); z.addEventListener("change", fill); la.addEventListener("change", function () { lz.selectedIndex = -1; }); lz.addEventListener("change", function () { la.selectedIndex = -1; }); fill();
      b.btn("Copy ->", true, function () { var n = la.value; if (la.selectedIndex < 0) { b.msg("Choose a module in the first list."); return; } if (a.value === z.value) { b.msg("Choose two different files."); return; } if (mods(z.value).indexOf(n) >= 0) { b.msg("There is a module with the name " + n + " in this file already. Rename one of them first."); return; } setCode(jobs(), z.value, n, jobs().mods[a.value][n]); env.changed(); fill(); b.msg("The module " + n + " is in " + z.value + " now."); });
      b.btn("Rename...", false, function () { var f = la.selectedIndex >= 0 ? a.value : z.value, n = la.selectedIndex >= 0 ? la.value : lz.value; if (!n || la.selectedIndex < 0 && lz.selectedIndex < 0) { b.msg("Choose a module."); return; } b.close(); p.form("Rename", [{ k: "n", label: "New name", type: "text", v: n }], function (v) { var c = jobs().mods[f][n]; setCode(jobs(), f, n, null); setCode(jobs(), f, v.n.trim(), c); p.did("The module has the name " + v.n.trim() + " now. Open the Organizer again."); }, { check: function (v) { return badName(v.n.trim()) || (v.n.trim() !== n && mods(f).indexOf(v.n.trim()) >= 0 ? "There is a module with this name already." : ""); } }); });
      b.btn("Delete", false, function () { var f = la.selectedIndex >= 0 ? a.value : z.value, n = la.selectedIndex >= 0 ? la.value : lz.selectedIndex >= 0 ? lz.value : ""; if (!n) { b.msg("Choose a module."); return; } setCode(jobs(), f, n, null); env.changed(); fill(); b.msg(n + " is deleted from " + f + "."); });
      b.btn("Close", false, b.close);
    }
    if (has("macorg")) { p.button(p.row("Macros > Organizer"), "macorg", "Organizer", organizer); }
    if (has("trust")) {
      p.button(p.row("File > Open"), "trust", "Open the files", function () {
        var T = [["", "(decide)"], ["no", "Do not enable the macros"], ["yes", "Enable Content"], ["ask", "Ask the sender first"]];
        p.form("Files with macros", env.cfg.files.map(function (f, k) { return { k: "f" + k, label: f[1], type: "pick", v: (jobs().trust || {})[f[0]] || "", opts: T, sub: f[0] }; }), function (v) { var o = {}; env.cfg.files.forEach(function (f, k) { if (v["f" + k]) { o[f[0]] = v["f" + k]; } }); jobs().trust = o; p.did("You decided for " + Object.keys(o).length + " of " + env.cfg.files.length + " files."); });
      });
    }
    return function () {
      buttons(); labels();
      if (bound || !env.page) { return; } bound = true;
      env.root.addEventListener("keydown", function (e) {
        var c, m; if (!env.page.contains(e.target)) { return; }
        m = jobs().macs || {}; c = (e.ctrlKey ? "Ctrl+" : "") + (e.altKey ? "Alt+" : "") + (e.shiftKey ? "Shift+" : "") + String(e.key).toUpperCase(); Object.keys(m).some(function (k) { if (!rec && m[k].key && m[k].key.toUpperCase() === c.toUpperCase()) { e.preventDefault(); e.stopPropagation(); go(m[k].in, k); return true; } return false; });
        if (!rec) { return; } c = keyCode(e); if (c) { e.preventDefault(); e.stopPropagation(); act(c); }
      }, true);
      env.root.addEventListener("beforeinput", function (e) { if (!rec || !env.page.contains(e.target)) { return; } e.preventDefault(); e.stopPropagation(); if (e.inputType === "insertText" && e.data) { type(e.data); } else if (/^insert(Paragraph|LineBreak)$/.test(e.inputType)) { act("Selection.TypeParagraph"); } else if (e.inputType === "deleteContentBackward") { act("Selection.TypeBackspace"); } }, true);
      env.root.addEventListener("mousedown", function (e) { if (rec && env.page.contains(e.target)) { e.preventDefault(); e.stopPropagation(); env.page.focus({ preventScroll: true }); env.showSel(); env.say("The mouse cannot select text while you record. Use the keys, or the menu Keys.", true); } }, true);
    };
  });

  /* ---------- Checks ---------- */
  function flat(t) { return String(t).split("\n").map(function (l) { return l.replace(/'.*$/, ""); }).join("\n").replace(/ _\n/g, " ").toLowerCase().replace(/[ \t]+/g, ""); }
  function find9(j, name) { return allMacros(j).filter(function (m) { return low(m.n) === low(name); })[0]; }
  function subText(j, name) { var m = find9(j, name), x = m && new RegExp("Sub\\s+" + name + "\\b[\\s\\S]*?End Sub", "i").exec(j.mods[m.f][m.m]); return x ? x[0] : ""; }
  // A macro: "is": {in: the file, key, btn}, "gone"
  MORE.checks.macro = function (c, paras, ex) {
    var j = ex.jobs || {}, m = find9(j, c.name), s = j.macs && j.macs[m ? m.n : c.name] || {}, bad = ""; if (c.gone) { return m ? "still has the macro " + c.name : ""; } if (!m) { return "has no macro with the name " + c.name + " yet"; }
    Object.keys(c.is || {}).some(function (k) { var v = k === "in" ? m.f : k === "btn" ? !!s.btn : s[k] || ""; if (String(v).toLowerCase() === String(c.is[k]).toLowerCase()) { return false; } bad = k === "in" ? "has " + c.name + " in " + m.f : k === "btn" ? "has " + c.name + (v ? " with" : " without") + " a button" : "has " + (v ? "the shortcut " + v : "no shortcut") + " for " + c.name; return true; }); return bad;
  };
  // The code: "sub", "has" and "lacks" (words, spaces do not count), "compile": it has no mistakes
  MORE.checks.vcode = function (c, paras, ex) {
    var j = ex.jobs || {}, m = c.sub && find9(j, c.sub), t = c.sub ? subText(j, c.sub) : Object.keys(j.mods || {}).map(function (f) { return codeOf(j, f); }).join("\n"), f = flat(t), bad = "";
    if (c.sub && !m) { return "has no macro with the name " + c.sub; } if (c.compile) { bad = compile(m ? codeOf(j, m.f) : t); if (bad) { return "has a mistake in the code: " + bad; } }
    (c.has || []).some(function (w) { if (f.indexOf(flat(w)) >= 0) { return false; } bad = "has no " + w.replace(/\n/g, " / ") + " in the code" + (c.sub ? " of " + c.sub : ""); return true; }); (c.lacks || []).some(function (w) { if (bad || f.indexOf(flat(w)) < 0) { return false; } bad = "still has " + w + " in the code" + (c.sub ? " of " + c.sub : ""); return true; }); return bad;
  };
  MORE.checks.ran = function (c, paras, ex) { var n = ex.jobs && ex.jobs.ran || {}, k = Object.keys(n).filter(function (x) { return low(x) === low(c.name); })[0]; return k && n[k] >= (c.n || 1) ? "" : k ? "ran " + c.name + " only " + n[k] + " time" : "did not run " + c.name + " yet"; };
  MORE.checks.said9 = function (c, paras, ex) { var l = ex.jobs && ex.jobs.said || [], no = c.has.filter(function (w) { return !l.some(function (x) { return x.indexOf(w) >= 0; }); })[0]; return no === undefined ? "" : l.length ? "did not say \u201c" + no + "\u201d. The last message was \u201c" + l[l.length - 1] + "\u201d" : "has no message yet"; };
  // The macro runs on another page: "doc" {paras}, "ans", "said": [words], "then": checks for the page after it
  MORE.checks.vtest = function (c, paras, ex) {
    var j = ex.jobs || {}, m = find9(j, c.sub), x, s, bad = ""; if (!m) { return "has no macro with the name " + c.sub; } x = run(codeOf(j, m.f), m.n, { paras: W.startParas(c.doc), sel: c.sel || { a: 0, b: 0 } }, { ans: c.ans });
    if (!x.ok) { return "stops on another page: " + x.err; } s = x.out.filter(function (o) { return o[0] === "msg"; }).map(function (o) { return o[1]; }); (c.said || []).some(function (w, k) { if ((s[k] || "") === w) { return false; } bad = "says \u201c" + (s[k] || "") + "\u201d on another page. It should say \u201c" + w + "\u201d"; return true; });
    (c.then || []).some(function (q) { if (bad) { return true; } var t = MORE.checks[q.type](q, x.paras, { jobs: {} }); if (t) { bad = "works here, but on another page it " + t; } return !!t; }); return bad;
  };
  MORE.checks.trusted = function (c, paras, ex) { var t = ex.jobs && ex.jobs.trust || {}, bad = "", N = { yes: "Enable Content", no: "Do not enable", ask: "Ask the sender" }; Object.keys(c.is).some(function (f) { if (!t[f]) { bad = "has no decision for " + f; } else if (c.is[f].indexOf(t[f]) < 0) { bad = "says " + N[t[f]] + " for " + f + ". Look at it again"; } return !!bad; }); return bad; };
  // The modules of the files: "is": {file: [names]}
  MORE.checks.modules = function (c, paras, ex) { var m = ex.jobs && ex.jobs.mods || {}, bad = ""; Object.keys(c.is).some(function (f) { var a = Object.keys(m[f] || {}).sort(), b = c.is[f].slice().sort(); if (a.join() === b.join()) { return false; } bad = "has " + (a.length ? "the module" + (a.length > 1 ? "s " : " ") + a.join(" and ") : "no module") + " in " + f; return true; }); return bad; };
  MORE.checks.comment9 = function (c, paras, ex) { var t = subText(ex.jobs || {}, c.sub), l = t.split("\n").filter(function (x) { return /^\s*'/.test(x); }).map(function (x) { return x.replace(/^\s*'\s*/, "").trim(); }); return l.some(function (x) { return low(x).indexOf(low(c.has)) >= 0; }) ? "" : l.length ? "has the comment \u201c" + l[0] + "\u201d" : "has no comment in " + c.sub; };
  // The paragraph that starts with "at" has this style
  MORE.checks.used9 = function (c, paras) { var q = paras.filter(function (x) { return x.t.indexOf(c.at) === 0; })[0], s = q && W.STYLES[W.styleOf(q)].name; return !q ? "has no line \u201c" + c.at + "\u201d" : s === c.style ? "" : "has \u201c" + c.at + "\u201d with the style " + s; };
}());
