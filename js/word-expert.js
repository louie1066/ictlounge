/* Word Expert (word-expert/ pages, built by generate.py from content/word-expert): Microsoft's MO-111 skills for the Word-style page of js/word-course.js.
   It loads after js/word-advanced.js and before js/word-course.js. No other course loads this file. Its styles are in css/word-expert.css.

   Every part adds its buttons with part(fn) and its checks to MORE.checks. What a learner sets in a box (not on the page itself) is kept in "jobs", so it is saved with the page.
   The check "state" reads any of it: {"k": "lang.ui", "is": "es"}, or "has" and "lacks" for a list. "says" gives names for values.

   Parts of this file, and the words for "tools":
   1. Settings and languages: "qat" (Quick Access Toolbar), "opttabs" (Customize Ribbon), "normfont" (Font box with Set As Default, New), "proof" (Set Proofing Language), "langopt" (Language options), "translate", "rtl"
   2. Versions and protection: "versions" (with "versions": [{"when", "by", "paras"}]), "compare" (with "docs": {"a.docx": {"paras", "by"}}), "textfile" (with "src": {"rules.docx": [lines]}), "except" (with "cc", "protect"), "encrypt", "inspect", "a11y"
   3. Find, replace and paste: "findx" (Find and Replace with special characters, wildcards and formats), "pasteopts" (with "clip": {"from", "paras", "styles"}: what is on the clipboard)
   4. Styles and page layout: "xstyles" (paragraph, character and linked styles, Based on, next style, page rules), "tstyle" (table styles), "organizer" (with "from": {"company.docx": {"styles"}}), "hyph" (with "hy": {"documentation": "doc|u|men|ta|tion"}, "slim": true),
      "linenos", "suppress" (this paragraph has no line number, or no hyphens)
   5. One look for every document: "themes" (Themes, Colors, Fonts; with "from": {"company.docx": {"theme": {name, c, f, cset, fset}}} also Browse for Themes), "tlook" (theme colors and fonts for words), "ssets" (style sets), "attach" (Document Template, with "from": {"company.dotx": {"styles"}})
   6. Building blocks: "bblocks" (Quick Parts, AutoText, F3, Building Blocks Organizer; "jobs": {"bb": [...]}, "bbfiles": more templates to save in), "galleries" (Header, Cover Page and Watermark galleries)
   7. Captions and index: "captions" (Insert Caption with labels and Numbering, Update Fields), "tof" (Insert Table of Figures, Update Table), "index" (Mark Entry, Insert Index, Update Index; "showxe": false hides the entries at the start)
   8. Sources: "cite" (Insert Citation, Edit Citation, Edit Source, Manage Sources, Style, Bibliography, Update; "jobs": {"refs", "master", "cst"})
   9. Fields and forms: "fieldbox" (Quick Parts > Field), "fieldkeys" (update, lock, unlink, codes), "cprops" (Advanced Properties), "hfbox" (a field in the header), "controls" (all content controls, Design Mode, Properties; with "cc", "ctls": which buttons, "photos", "parts": {name: text} for the gallery), "repeat" (a repeating section)
   10. Mail merge for work: "envelope", "refine" (Find Duplicates, Find Recipient), "mmcheck" (Check for Errors), "mmmail" (Send Email Messages)
      "words": {"es": "Hola casa", "none": "GR-204"}: words of the page that are not English. A word with the wrong proofing language has a red line. "trans": {sentence: translation} */
(function () {
  "use strict";
  var G = typeof window !== "undefined" ? window : globalThis, MORE = G.WordMore, W = null, K = null, first = MORE.init, PARTS = [], X = MORE.X = {};
  function el(tag, cls, text) { return K.elx(tag, cls, text); }
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function q2(t) { return "\u201c" + K.short(String(t)) + "\u201d"; }
  function dup(x) { return x === undefined ? x : JSON.parse(JSON.stringify(x)); }
  function part(fn) { PARTS.push(fn); }
  function get(o, path) { return path.split(".").reduce(function (v, k) { return v === undefined || v === null ? undefined : v[k]; }, o); }
  function many(n, one, more) { return n + " " + (n === 1 ? one : more || one + "s"); }
  var INIT = [];
  MORE.init = function (api) { W = api; K = api.k; first(api); INIT.forEach(function (f) { f(); }); };
  X.dup = dup; X.INIT = INIT; X.part = part; X.get = get;

  /* ---------- The tools of every part ----------
     p: {env, ui, B (buttons), bars, has, jobs(), menu, button, form, row(name), box(title), keep(paras): one step for Undo, did(text): the page is drawn again and says text} */
  var tools0 = MORE.tools;
  MORE.tools = function (env) {
    var res = tools0(env), B = {}, ui = MORE.kit(env, B), bars = res.bar || el("div", "wd-exbars"), shows = [], show = res.show, closed = res.closed;
    var p = { env: env, ui: ui, B: B, bars: bars, has: env.has, form: ui.form, jobs: function () { return env.jobs; },
      row: function (name) { var r = ui.group(name); bars.appendChild(r); return r; },
      sel: function () { if (env.composing) { env.finish(); } if (env.focused()) { env.readSel(); } return env.sel; },
      did: function (t, bad) { env.changed(); env.showSel(); env.say(t, bad); },
      keep: function (next, t) { if (!next.styles) { next = K.withStyles(next, env.paras.styles); } next.styled = true; var ok = env.swapKeep(next); env.draw(); env.showSel(); if (t) { env.say(t); } return ok; },
      load: function (d, t) { var next = W.startParas(d); next.styled = true; env.sel = { a: 0, b: 0 }; env.swapKeep(next); env.sel = { a: 0, b: 0 }; env.changed(); if (t) { env.say(t); } },
      /* A box that stays open while you work in it: lists, choices and buttons */
      box: function (title, note) {
        env.toolStart(title);
        var form = el("div", "wd-form"), row = el("p", "wd-savebox-buttons"), msg = el("p", "wd-savebox-msg"), b = {}, get2 = {};
        msg.setAttribute("role", "alert");
        env.toolBox.appendChild(form);
        if (note) { env.toolBox.appendChild(el("p", "wd-form-note", note)); }
        env.toolBox.appendChild(msg); env.toolBox.appendChild(row);
        b.get = get2; b.form = form;
        b.msg = function (t) { msg.textContent = t || ""; };
        b.pick = function (k, label, opts, v, size) { var l = el("label", "wd-field"), s = el("select"); s.setAttribute("data-k", k); if (size) { s.size = Math.min(size, Math.max(2, opts.length)); } b.fill(s, opts, v); l.appendChild(el("span", null, label)); l.appendChild(s); form.appendChild(l); get2[k] = s; return s; };
        b.fill = function (s, opts, v) { s.textContent = ""; opts.forEach(function (x) { var o = el("option", null, Array.isArray(x) ? x[1] : x); o.value = Array.isArray(x) ? x[0] : x; s.appendChild(o); }); if (v !== undefined) { s.value = v; } };
        b.text = function (k, label, v, area) { var l = el("label", "wd-field"), i = el(area ? "textarea" : "input"); if (area) { i.rows = area; } else { i.type = "text"; } i.style.width = "min(24rem, 100%)"; i.autocomplete = "off"; i.spellcheck = false; i.value = v || ""; i.setAttribute("data-k", k); l.appendChild(el("span", null, label)); l.appendChild(i); form.appendChild(l); get2[k] = i; return i; };
        b.tick = function (k, label, v) { var l = el("label", "wd-tick"), i = el("input"); i.type = "checkbox"; i.checked = !!v; i.setAttribute("data-k", k); l.appendChild(i); l.appendChild(el("span", null, label)); form.appendChild(l); get2[k] = i; return i; };
        b.add = function (node) { form.appendChild(node); return node; };
        b.head = function (t) { form.appendChild(el("p", "wd-form-sub", t)); };
        b.btn = function (label, main, fn) { return env.toolButton(row, label, main, fn); };
        b.close = function () { env.shutTool(!env.touchy()); };
        return b;
      } };
    p.menu = function (r, name, label, items) { return ui.menu(r, name, label, label, items); };
    p.button = function (r, name, label, fn) { return ui.button(r, name, label, label, fn); };
    res.bar = bars;
    PARTS.forEach(function (f) { var s = f(p); if (s) { shows.push(s); } });
    if (!bars.children.length) { res.bar = null; }
    res.closed = function () { closed(); ui.closed(); };
    res.show = function () { if (env.cfg.jobs && !Object.keys(env.jobs).length) { Object.assign(env.jobs, MORE.startJobs(env.cfg)); } show(); shows.forEach(function (s) { s(); }); };
    return res;
  };
  function atTop(env, node) { if (!node.parentNode && env.app && env.ribbon) { env.app.insertBefore(node, env.ribbon); } }

  MORE.checks.state = function (c, paras, ex) {
    var v = get(ex.jobs || {}, c.k), name = function (x) { var t = typeof x === "object" ? JSON.stringify(x) : String(x); return c.says && c.says[t] || t; }, no;
    if (v === undefined || v === null || v === "" && c.is !== "") { return "is" in c && c.is === null ? "" : "does not have this yet"; }
    if ("is" in c) { return JSON.stringify(v) === JSON.stringify(c.is) ? "" : c.is === null ? "still has " + name(v) : "has " + name(v) + " here"; }
    if (c.has) { no = c.has.filter(function (x) { return v.indexOf(x) < 0; })[0]; if (no !== undefined) { return "does not have " + name(no) + " yet"; } }
    if (c.lacks) { no = c.lacks.filter(function (x) { return v.indexOf(x) >= 0; })[0]; if (no !== undefined) { return "still has " + name(no); } }
    return "";
  };

  /* ---------- 1. Settings and languages (Section 1) ---------- */

  var LANGS = X.LANGS = { en: "English (United Kingdom)", es: "Spanish (Spain)", fr: "French (France)", de: "German (Germany)", it: "Italian (Italy)", ar: "Arabic (Egypt)", he: "Hebrew (Israel)" };
  var TABS = { en: ["Home", "Insert", "Draw", "Design", "Layout", "References", "Mailings", "Review", "View", "Developer"], es: ["Inicio", "Insertar", "Dibujar", "Dise\u00f1o", "Disposici\u00f3n", "Referencias", "Correspondencia", "Revisar", "Vista", "Programador"], fr: ["Accueil", "Insertion", "Dessin", "Conception", "Mise en page", "R\u00e9f\u00e9rences", "Publipostage", "R\u00e9vision", "Affichage", "D\u00e9veloppeur"] };
  var CMDS = { "Popular Commands": ["Email", "Format Painter", "New", "Open", "Quick Print", "Redo", "Save", "Spelling & Grammar", "Undo"], "Commands Not in the Ribbon": ["AutoFormat Now", "Calculate", "Speak"] };
  var SAID = { Speak: "Word reads the selected text aloud.", Calculate: "Word calculates the selected numbers.", "AutoFormat Now": "Word formats the whole document by itself.", "Quick Print": "Word prints one copy at once.", Email: "Word opens a new message with this document.", New: "Word opens a new blank document.", Open: "Word shows your files.", Save: "Word saves the document.", "Format Painter": "Word copies the look of the selected text.", "Spelling & Grammar": "Word checks the text." };
  var oldRL = MORE.readLook, oldWL = MORE.writeLook, oldPS = MORE.paraStart, oldRP = MORE.readPara, oldWP = MORE.writePara;
  var LOOKX = { la: /^[a-z]{2}$/ }, LOOKF = ["np"], PARAF = ["rl"], PARAX = {};   // more words of a look and of a paragraph format. Other parts add to these
  MORE.readLook = function (o, x) { var m = /^(\w\w):(.+)$/.exec(x); if (m && LOOKX[m[1]]) { if (LOOKX[m[1]].test(m[2])) { o[m[1]] = m[2]; } } else if (LOOKF.indexOf(x) >= 0) { o[x] = true; } else { oldRL(o, x); } };
  MORE.writeLook = function (o, out) { oldWL(o, out); Object.keys(LOOKX).forEach(function (k) { if (o[k]) { out.push(k + ":" + o[k]); } }); LOOKF.forEach(function (k) { if (o[k]) { out.push(k); } }); };
  MORE.paraStart = function (o) { oldPS(o); PARAF.forEach(function (k) { o[k] = false; }); Object.keys(PARAX).forEach(function (k) { o[k] = ""; }); };
  MORE.readPara = function (o, k, v, x) { if (PARAF.indexOf(x) >= 0) { o[x] = true; return true; } if (PARAX[k]) { if (PARAX[k].test(v)) { o[k] = v; } return true; } return oldRP(o, k, v, x); };
  MORE.writePara = function (o, out) { oldWP(o, out); PARAF.forEach(function (k) { if (o[k]) { out.push(k); } }); Object.keys(PARAX).forEach(function (k) { if (o[k]) { out.push(k + ":" + o[k]); } }); };

  function slips(paras, words) {   // the words with a red line: [{a, b, t}]
    var out = [], base = 0, of = {};
    if (!words) { return out; }
    Object.keys(words).forEach(function (l) { words[l].split(" ").forEach(function (w) { of[w.toLowerCase()] = l; }); });
    paras.forEach(function (p) {
      var re = /[A-Za-z\u00c0-\u024f][\w\u00c0-\u024f'\u2019-]*/g, m, ls = W.unpack(p);
      while ((m = re.exec(p.t))) { var o = K.readLook(ls[m.index]), l = of[m[0].toLowerCase()] || "en"; if (!o.np && (o.la || "en") !== l) { out.push({ a: base + m.index, b: base + m.index + m[0].length, t: m[0] }); } }
      base += p.t.length + 1;
    });
    return out;
  }
  X.slips = slips;
  MORE.marksOn = function (env, paras, add) { slips(paras, env.cfg.words).forEach(function (h) { add(h, "wd-err"); }); };

  part(function (p) {
    var env = p.env, has = p.has, jobs = p.jobs, strip = null, bar = null;
    if (has("qat") || has("opttabs") || has("langopt")) {
      strip = el("div", "wd-tabs");
      strip.setAttribute("role", "group"); strip.setAttribute("aria-label", "Tabs of the ribbon");
      if (has("qat")) { bar = el("div", "wd-qat"); bar.setAttribute("role", "group"); bar.setAttribute("aria-label", "Quick Access Toolbar"); }
    }
    function qat() { return jobs().qat || ["Save", "Undo", "Redo"]; }
    function setQat(l, t) { jobs().qat = l; p.did(t); }
    function addQ(c) { if (qat().indexOf(c) >= 0) { env.say(c + " is on the toolbar already."); return; } setQat(qat().concat([c]), c + " is on your Quick Access Toolbar now."); }
    if (has("qat")) {
      var r = p.row("Quick Access Toolbar");
      p.menu(r, "qatm", "Customise Quick Access Toolbar", function () {
        return ["New", "Open", "Save", "Email", "Quick Print", "Spelling & Grammar", "Undo", "Redo"].map(function (c) { return { label: c, on: qat().indexOf(c) >= 0, go: function () { if (qat().indexOf(c) >= 0) { setQat(qat().filter(function (x) { return x !== c; }), c + " is not on the toolbar any more."); } else { addQ(c); } } }; }).concat([{ label: "More Commands...", stay: true, go: more }]);
      });
      env.root.addEventListener("contextmenu", function (e) {   // right-click a button of the ribbon
        var b = e.target.closest && e.target.closest(".wd-rb"), t = b && b.textContent.trim();
        if (!b || !t) { return; }
        e.preventDefault();
        env.toolStart(t);
        var m = el("div", "wd-menu"), o = el("button", "wd-opt", "Add to Quick Access Toolbar");
        o.type = "button"; o.addEventListener("click", function () { env.shutTool(false); addQ(t); });
        m.appendChild(o); env.toolBox.appendChild(m); o.focus({ preventScroll: true });
      });
    }
    function more() {
      var b = p.box("Word Options: Quick Access Toolbar"), l = qat().slice(), from = b.pick("from", "Choose commands from", Object.keys(CMDS), "Popular Commands"), cmd = b.pick("cmd", "Commands", CMDS["Popular Commands"], undefined, 6), mine;
      b.pick("to", "Customise Quick Access Toolbar", ["For all documents (default)", "For this document"]);
      mine = b.pick("mine", "On the toolbar", l, undefined, 6);
      from.addEventListener("change", function () { b.fill(cmd, CMDS[from.value]); });
      b.btn("Add >>", false, function () { if (!cmd.value) { b.msg("Choose a command first."); return; } if (l.indexOf(cmd.value) < 0) { l.push(cmd.value); } b.msg(""); b.fill(mine, l, cmd.value); });
      b.btn("<< Remove", false, function () { if (!mine.value) { b.msg("Choose a command on the toolbar first."); return; } l = l.filter(function (x) { return x !== mine.value; }); b.msg(""); b.fill(mine, l); });
      b.btn("OK", true, function () { b.close(); jobs().qatfor = b.get.to.value === "For this document" ? "doc" : "all"; setQat(l, "Your toolbar has " + many(l.length, "button") + " now."); });
      b.btn("Cancel", false, b.close);
    }
    function tabs() { return jobs().tabs || ["Home", "Insert", "Draw", "Design", "Layout", "References", "Mailings", "Review", "View"]; }
    if (has("opttabs")) {
      p.button(p.row("File > Options"), "opttabs", "Customise Ribbon", function () {
        p.form("Word Options: Customise Ribbon", TABS.en.map(function (t, k) { return { k: "t" + k, label: t, type: "tick", v: tabs().indexOf(t) >= 0, sub: k ? "" : "Main Tabs" }; }), function (v) { jobs().tabs = TABS.en.filter(function (t, k) { return v["t" + k]; }); p.did("The ribbon shows " + many(jobs().tabs.length, "tab") + " now."); }, { name: "opttabs" });
      });
    }
    if (has("normfont")) {
      var f = p.row("Font"), fonts = Object.keys(K.FONTS).filter(function (k) { return !/^(hd|bd)$/.test(k); });
      p.button(f, "fontbox", "Font box", function () {
        var d = K.readLook(K.styleDef(env.paras, "normal").l), b = p.box("Font");
        b.pick("f", "Font", fonts.map(function (k) { return [k, K.FONTS[k]]; }), d.f || "aptos");
        b.pick("s", "Size", [10, 11, 12, 14, 16].map(String), String(d.s || 12));
        b.pick("c", "Font colour", Object.keys(K.COLOURS).filter(function (k) { return /^(auto|darkblue|darkred|purple|blue)$/.test(k); }).map(function (k) { return [k, K.COLOURS[k][0]]; }), d.c || "auto");
        b.btn("Set As Default", true, function () {
          var l = K.writeLook({ f: b.get.f.value, s: Number(b.get.s.value), c: b.get.c.value }), name = K.FONTS[b.get.f.value] + ", " + b.get.s.value + " pt";
          var q = p.box("Microsoft Word", "Do you want to set the default font to " + name + " for:");
          q.pick("to", "Choose one", [["doc", "This document only?"], ["all", "All documents based on the Normal template?"]], "doc");
          q.btn("OK", true, function () {
            var all = q.get.to.value === "all";
            q.close();
            jobs().norm = { l: l, to: all ? "all" : "doc" };
            p.keep(W.changeStyle(env.paras, "normal", { l: l, f: K.styleDef(env.paras, "normal").f }));
            p.did("The default font is " + name + (all ? " for all new documents." : " for this document only."));
          });
          q.btn("Cancel", false, q.close);
        });
        b.btn("OK", false, function () { b.close(); env.say("OK changes only the selected text. Use Set As Default for the default font."); });
        b.btn("Cancel", false, b.close);
      });
      p.button(f, "newblank", "New blank document", function () {
        var n = jobs().norm, l = n && n.to === "all" ? n.l : "";
        env.saved = null; jobs().fresh = true;
        p.load({ paras: [{ t: "" }], styles: { normal: { l: l, f: "" } } }, "This is a new blank document. Its font is " + W.formatOf(l).font + ", " + W.formatOf(l).size + " pt.");
      });
    }
    if (has("proof") || has("langopt") || has("translate")) {
      var g = p.row("Language");
      if (has("proof")) {
        p.button(g, "proof", "Set Proofing Language", function () {
          p.sel();
          var s = env.sel, at = K.find(env.paras, s.a), now = K.readLook(W.unpack(env.paras[at.i])[Math.min(at.o, Math.max(0, env.paras[at.i].t.length - 1))]);
          if (s.a === s.b) { env.say("Select the words first.", true); return; }
          p.form("Language", [{ k: "l", label: "Mark selected text as", type: "pick", v: now.la || "en", opts: Object.keys(LANGS).map(function (k) { return [k, LANGS[k]]; }) }, { k: "n", label: "Do not check spelling or grammar", type: "tick", v: now.np }], function (v) {
            p.keep(W.reshape(env.paras, s.a, s.b, function (x) { return W.changeLook(x, { la: v.l === "en" ? "" : v.l, np: v.n }); }), v.n ? "Word does not check these words any more." : "Word checks these words in " + LANGS[v.l] + " now.");
          }, { name: "proof" });
        });
      }
      if (has("langopt")) {
        p.button(g, "langopt", "Language Preferences", function () {
          var j = jobs().lang || { ui: "en", auth: ["en"], pref: "en" }, u = ["en", "es", "fr"];
          p.form("Word Options: Language", [{ k: "ui", label: "Set as Preferred", type: "pick", v: j.ui, opts: u.map(function (k) { return [k, LANGS[k]]; }), sub: "Office display language" }].concat(Object.keys(LANGS).map(function (k, n) { return { k: "a" + k, label: LANGS[k] + (/^(de|he)$/.test(k) ? " (Proofing available)" : " (Proofing installed)"), type: "tick", v: j.auth.indexOf(k) >= 0, sub: n ? "" : "Office authoring languages and proofing: Add a Language" }; }), [{ k: "p", label: "Preferred authoring language", type: "pick", v: j.pref, opts: Object.keys(LANGS).map(function (k) { return [k, LANGS[k]]; }) }]), function (v) {
            var a = Object.keys(LANGS).filter(function (k) { return v["a" + k]; }), was = j.ui;
            jobs().lang = { ui: v.ui, auth: a, pref: v.p };
            p.did((v.ui !== was ? "Restart Office so that your language changes take effect. Our page did that for you: look at the tabs." : "The languages are set.") + (a.some(function (k) { return /^(de|he)$/.test(k); }) ? " Word would now ask you to download proofing tools." : ""));
          }, { name: "langopt", check: function (v) { return v["a" + v.p] ? "" : "Add the preferred language to the list first."; } });
        });
      }
      if (has("translate")) {
        p.button(g, "translate", "Translate", function () {
          p.sel();
          var s = env.sel, T = env.cfg.trans || {}, t = env.text().slice(s.a, s.b).trim(), hit = Object.keys(T).filter(function (k) { return K.loose(k) === K.loose(t); })[0], b;
          if (!hit) { env.say("Select one whole sentence first. Our page can translate only the sentences of this task.", true); return; }
          b = p.box("Translator", "A computer made this translation. Ask a person who speaks the language to read it.");
          b.head("From: " + LANGS.en + (env.cfg.transto ? ". To: " + LANGS[env.cfg.transto] : ""));
          b.add(el("p", "wd-transout", T[hit]));
          b.btn("Insert", true, function () { b.close(); var lead = env.text().slice(s.a, s.b).search(/\S/); env.edit(s.a + lead, s.a + lead + t.length, T[hit], ""); env.say("The translation is in the place of the selected text."); });
          b.btn("Close", false, b.close);
        });
      }
    }
    if (has("rtl")) {
      var w = p.row("Paragraph");
      [["ltr", "Left-to-Right Text Direction", false], ["rtl", "Right-to-Left Text Direction", true]].forEach(function (x) { p.button(w, x[0], x[1], function () { p.sel(); p.keep(K.reform(env.paras, env.sel.a, env.sel.b, function (f) { return W.changePara(f, { rl: x[2] }); }), x[2] ? "The text starts at the right side now." : "The text starts at the left side now."); }); });
    }
    return function () {
      if (!strip) { return; }
      if (bar) {
        atTop(env, bar);
        bar.textContent = "";
        qat().forEach(function (c) { var b = el("button", "wd-qatb", c); b.type = "button"; b.title = c; b.addEventListener("click", function () { env.say(c + ": " + (SAID[c] || "this button does the same as the one on the ribbon.")); }); bar.appendChild(b); });
      }
      atTop(env, strip);
      strip.textContent = "";
      var l = TABS[jobs().lang && jobs().lang.ui] || TABS.en;
      TABS.en.forEach(function (t, k) { if (tabs().indexOf(t) >= 0) { strip.appendChild(el("span", "wd-tabname", l[k])); } });
    };
  });

  // Words with this proofing language ("is"), or that Word does not check ("skip")
  MORE.checks.proofing = function (c, paras) {
    var l = W.findAll(paras, c.words, { match: true }), bad = "", at = 0;
    if (!l.length) { return "does not have " + q2(c.words); }
    paras.forEach(function (p) {
      var ls = W.unpack(p);
      l.forEach(function (h) { for (var i = Math.max(h.a, at); i < Math.min(h.b, at + p.t.length) && !bad; i++) { var o = K.readLook(ls[i - at]); if (!/\S/.test(p.t.charAt(i - at))) { continue; } if (c.skip) { bad = o.np ? "" : "still checks " + q2(c.words); } else if (o.np) { bad = "does not check " + q2(c.words); } else if ((o.la || "en") !== c.is) { bad = "checks " + q2(c.words) + " in " + LANGS[o.la || "en"]; } } });
      at += p.t.length + 1;
    });
    return bad;
  };
  MORE.checks.no_slips = function (c, paras) { var l = slips(paras, c.words); return l.length ? "still has a red line under " + q2(l[0].t) : ""; };
  MORE.checks.direction = function (c, paras) { var bad = ""; c.on.some(function (w) { var p = paras.filter(function (x) { return x.t.indexOf(w) === 0; })[0]; bad = !p ? "does not have " + q2(w) : !!W.readPara(p.f).rl !== c.is ? "has " + q2(w) + " from the " + (c.is ? "left" : "right") : ""; return !!bad; }); return bad; };
  // The default font: {"font", "size"}. "to": all or doc. "fresh": the page is a new document, made after that
  MORE.checks.default_font = function (c, paras, ex) {
    var n = ex.jobs && ex.jobs.norm, f = n && W.formatOf(n.l), now = W.formatOf(K.styleDef(paras, "normal").l);
    if (!n) { return "has no new default font yet"; }
    if (f.font !== c.font || f.size !== c.size) { return "has the default font " + f.font + ", " + f.size + " pt"; }
    if (n.to !== c.to) { return n.to === "all" ? "has it for all documents" : "has it for one document only"; }
    return c.fresh && !ex.jobs.fresh ? "is still the old document" : c.fresh && (now.font !== c.font || now.size !== c.size) ? "is a new document that was made too early" : "";
  };

  /* ---------- 2. Versions and protection (Section 2) ----------
     A paragraph format can have lt:1 (text that is linked to a file: jobs.links {1: "rules.docx"}). A look can have ev (an exception: everyone may change it) and hid (hidden text).
     jobs: cmp {kind, o, r}, seenv and restored (Version History), links, files (the source files, after a change), enc {open, mod}, reopened */
  LOOKF.push("ev", "hid"); PARAX.lt = /^\d+$/;
  function setP(p, t, ls) { p.t = t; delete p.m; var m = K.pack(ls); if (m) { p.m = m; } return p; }
  function bits(t) { return t.match(/\s+|[\w\u00a3\u00c0-\u024f]+(?:[.:,\/'\u2019-][\w\u00c0-\u024f]+)*|[^]/g) || []; }
  function lcs(a, b, same) {   // pairs [i, j] of the parts that are the same, in order. same gives a number: the longest sum wins
    var n = a.length, m = b.length, T = [], i, j, out = [], s;
    for (i = 0; i <= n; i++) { T.push(new Array(m + 1).fill(0)); }
    for (i = n - 1; i >= 0; i--) { for (j = m - 1; j >= 0; j--) { s = same(a[i], b[j]); T[i][j] = Math.max(T[i + 1][j], T[i][j + 1], s ? s + T[i + 1][j + 1] : 0); } }
    i = j = 0;
    while (i < n && j < m) { s = same(a[i], b[j]); if (s && T[i][j] === s + T[i + 1][j + 1]) { out.push([i++, j++]); } else if (T[i + 1][j] >= T[i][j + 1]) { i++; } else { j++; } }
    return out;
  }
  function like(p, q) { if (p.t === q.t) { return 2; } var a = bits(p.t).filter(function (x) { return /\S/.test(x); }), b = bits(q.t).filter(function (x) { return /\S/.test(x); }), n = lcs(a, b, function (x, y) { return x === y ? 1 : 0; }).length, r = 2 * n / Math.max(1, a.length + b.length); return r >= 0.45 ? 1 + r / 2 : 0; }
  function marked(p, how, by) { var set = {}; set[how] = by; return setP(p, p.t, W.unpack(p).map(function (l) { return W.changeLook(l, set); })); }
  function compare(old, now, by) {   // -> the paragraphs of a third document, with the differences as tracked changes
    var a = K.copy(old), b = K.copy(now), pairs = lcs(a, b, like).concat([[a.length, b.length]]), out = [], i = 0, j = 0;
    pairs.forEach(function (x) {
      while (i < x[0]) { out.push(marked(a[i++], "td", by)); }
      while (j < x[1]) { out.push(marked(b[j++], "ti", by)); }
      if (x[0] >= a.length) { return; }
      var p = a[i++], q = b[j++], u = bits(p.t), v = bits(q.t), lp = W.unpack(p), lq = W.unpack(q), t = "", ls = [], m = 0, n = 0, pu = 0, pv = 0;
      lcs(u, v, function (c, d) { return c === d ? /\S/.test(c) ? 1 : 0.1 : 0; }).concat([[u.length, v.length]]).forEach(function (y) {
        while (m < y[0]) { u[m].split("").forEach(function (c) { t += c; ls.push(W.changeLook(lp[pu++], { td: by })); }); m++; }
        while (n < y[1]) { v[n].split("").forEach(function (c) { t += c; ls.push(W.changeLook(lq[pv++], { ti: by })); }); n++; }
        if (y[0] < u.length) { u[m].split("").forEach(function (c) { t += c; ls.push(lq[pv]); pu++; pv++; }); m++; n++; }
      });
      q = setP(q, t, ls); out.push(q);
    });
    return K.withStyles(out, now.styles);
  }
  function combine(one, two) {   // two copies of the same document, each with the changes of one person -> one document with both
    return K.withStyles(one.map(function (p, i) {
      var q = two[i], out = K.copy([p])[0], t = "", ls = [], A = walk(p), B = q ? walk(q) : null, k;
      if (!B || A.old !== B.old) { return out; }
      for (k = 0; k <= A.old.length; k++) {
        var x = A.ins[k] || [], y = B.ins[k] || [], sx = x.map(function (c) { return c[0]; }).join(""), sy = y.map(function (c) { return c[0]; }).join("");
        x.concat(sx === sy ? [] : y).forEach(function (c) { t += c[0]; ls.push(c[1]); });
        if (k < A.old.length) { t += A.old.charAt(k); ls.push(MARK(A.del[k], "td") ? A.del[k] : B.del[k]); }
      }
      return setP(out, t, ls);
    }), one.styles);
  }
  function MARK(l, k) { var m = l && new RegExp("(?:^| )" + k + ":(\\w+)").exec(l); return m ? m[1] : ""; }
  function walk(p) { var o = { old: "", ins: {}, del: [] }; W.unpack(p).forEach(function (l, n) { var c = p.t.charAt(n); if (MARK(l, "ti")) { (o.ins[o.old.length] = o.ins[o.old.length] || []).push([c, l]); } else { o.old += c; o.del.push(l); } }); return o; }
  X.compare = compare; X.combine = combine;
  function fileParas(lines, id) { return lines.map(function (t) { return K.para({ t: t, f: id ? "lt:" + id : "" }); }); }
  function linkOf(p) { return W.readPara(p.f).lt; }
  function putFile(paras, at, lines, id) { var out = K.copy(paras), empty = out[at] && !out[at].t; out.splice.apply(out, [empty ? at : at + 1, empty ? 1 : 0].concat(fileParas(lines, id))); return out; }
  function updateFile(paras, id, lines) { var out = K.copy(paras), at = out.map(linkOf).indexOf(String(id)), n = out.filter(function (p) { return linkOf(p) === String(id); }).length; if (at >= 0) { out.splice.apply(out, [at, n].concat(fileParas(lines, id))); } return out; }
  X.putFile = putFile; X.updateFile = updateFile;

  var guard0 = MORE.guard;
  function free(paras, a, b) {   // is this part an exception? For typing, the letter before the cursor must be one
    var base = 0, ok = true;
    if (a === b) { a--; }
    paras.forEach(function (p) { var ls = W.unpack(p); for (var i = Math.max(a, base); i < b && i <= base + p.t.length; i++) { if (i === base + p.t.length || !K.readLook(ls[i - base]).ev) { ok = false; } } base += p.t.length + 1; });
    return ok && a >= 0;
  }
  X.free = free;
  MORE.guard = function (env, a, b) { var p = env.jobs.prot; if (p && p.k === "read" && env.has("except")) { return a !== undefined && free(env.paras, a, b) ? "" : "This document is protected. You can change only the parts with a yellow background."; } return guard0(env, a, b); };

  function issues(paras) {   // the Accessibility Checker: [{t: a heading, on, k, n}]
    var out = [], low = {};
    W.pictures(paras).forEach(function (x, n) { if (x.pic.name !== "fd" && !x.pic.alt && !x.pic.deco) { out.push({ t: "Missing alt text", on: W.PICS[x.pic.name][0], k: "alt", n: n }); } });
    W.tables(paras).forEach(function (t, n) { if (!t.head) { out.push({ t: "No header row", on: "Table " + (n + 1), k: "head", n: n }); } });
    paras.forEach(function (p, i) { W.unpack(p).some(function (l, n) { if (!/\S/.test(p.t.charAt(n)) || p.t.charAt(n) === W.PIC || W.contrast(W.formatOf(l).hex, W.formatOf(l).back) >= 4.5 || low[i]) { return false; } low[i] = 1; out.push({ t: "Hard-to-read text contrast", on: p.t.split(W.PIC).join(""), k: "color", n: i }); return true; }); });
    return out;
  }
  function repair(paras, k, n, v) {
    var out = K.copy(paras), x, ls;
    if (k === "alt") { x = W.pictures(out)[n]; ls = W.unpack(out[x.i]); x.pic.alt = v; ls[x.o] = W.changeLook(ls[x.o], { pic: W.writePic(x.pic) }); return setP(out[x.i], out[x.i].t, ls) && out; }
    if (k === "head") { x = W.tables(out)[n]; ls = out[x.at].c.split(";"); ls[3] = "1"; out[x.at].c = ls.join(";"); return out; }
    setP(out[n], out[n].t, W.unpack(out[n]).map(function (l) { return W.changeLook(l, { c: "auto" }); })); return out;
  }
  function unhide(paras) { return K.withStyles(paras.map(function (p) { var q = K.copy([p])[0], ls = W.unpack(p), t = "", m = []; ls.forEach(function (l, n) { if (!K.readLook(l).hid) { t += p.t.charAt(n); m.push(l); } }); return p.t && !t ? null : setP(q, t, m); }).filter(Boolean), paras.styles); }
  function hidden(paras) { return paras.map(function (p) { return W.unpack(p).map(function (l, n) { return K.readLook(l).hid ? p.t.charAt(n) : ""; }).join(""); }).join(""); }
  X.issues = issues; X.repair = repair; X.unhide = unhide;

  part(function (p) {
    var env = p.env, has = p.has, jobs = p.jobs, pane = null;
    function look(d, name, btns) {   // another version, to look at
      if (!pane) { pane = el("div", "wd-merge"); env.desk.parentNode.insertBefore(pane, env.desk.nextSibling); }
      pane.textContent = "";
      var row = el("p", "wd-merge-nav"), h = el("div", "wd-view is-view");
      row.appendChild(el("span", "wd-print-name", name));
      btns.concat([["Close", shut]]).forEach(function (b) { env.toolButton(row, b[0], b[0] === "Restore", b[1]); });
      pane.appendChild(row); pane.appendChild(h);
      W.buildPage(h, { doc: { paras: d.paras, styles: d.styles, tools: [] }, noHelp: true });
      h.querySelector(".wd-page").setAttribute("contenteditable", "false");
      pane.hidden = false; env.desk.hidden = true;
    }
    function shut() { if (pane) { pane.hidden = true; env.desk.hidden = false; } }
    if (has("versions")) {
      p.menu(p.row("File"), "versions", "Version History", function () {
        return (env.cfg.versions || []).map(function (v) { return { label: v.when + ", " + v.by, on: jobs().restored === v.when, go: function () {
          jobs().seenv = (jobs().seenv || []).filter(function (x) { return x !== v.when; }).concat([v.when]);
          env.changed();
          look(v, "Version: " + v.when + ", " + v.by, [["Restore", function () { shut(); jobs().restored = v.when; p.load(v, "The version from " + v.when + " is the newest one now. The version that you had is still in the list."); }]]);
          env.say("You only look at this version. Your document has not changed.");
        } }; });
      });
    }
    if (has("compare")) {
      var names = Object.keys(env.cfg.docs || {}), opts = names.map(function (n) { return [n, n]; }), run = function (kind, v) {
        var a = env.cfg.docs[v.o], b = env.cfg.docs[v.r], next = kind === "compare" ? compare(W.startParas(a), W.startParas(b), v.by || b.by || "You") : combine(W.startParas(a), W.startParas(b)), n = MORE.changesOf(next).length;
        jobs().cmp = { kind: kind, o: v.o, r: v.r };
        env.saved = null; next.styled = true; env.sel = { a: 0, b: 0 }; env.swapKeep(next); env.changed();
        env.say(n ? "This is a new, third document with " + many(n, "change") + ". The two files did not change." : "Word found no differences.");
      };
      p.menu(p.row("Compare"), "compare", "Compare", function () {
        return [["compare", "Compare...", "Compare two versions of a document"], ["combine", "Combine...", "Combine changes from several people"]].map(function (k) { return { label: k[1], stay: true, go: function () {
          var fs = [{ k: "o", label: "Original document", type: "pick", v: names[0], opts: opts }, { k: "r", label: "Revised document", type: "pick", v: names[0], opts: opts }];
          if (k[0] === "compare") { fs.push({ k: "by", label: "Label changes with", type: "pick", v: "Mina", opts: ["Mina", "Theo", "Ana", "You"].map(function (x) { return [x, x]; }) }); }
          p.form(k[0] === "compare" ? "Compare Documents" : "Combine Documents", fs, function (v) { run(k[0], v); }, { check: function (v) { return v.o === v.r ? "Choose two different files." : ""; } });
        } }; });
      });
    }
    if (has("textfile")) {
      var t = p.row("Text from a file"), src = function (n) { return jobs().files && jobs().files[n] || env.cfg.src[n]; }, files = Object.keys(env.cfg.src || {});
      p.button(t, "textfile", "Object: Text from File", function () {
        p.sel();
        p.form("Insert File", [{ k: "f", label: "File", type: "pick", v: files[0], opts: files.map(function (n) { return [n, n]; }) }, { k: "l", label: "Button", type: "pick", v: "", opts: [["", "Insert"], ["1", "Insert as Text (link)"]] }], function (v) {
          var at = K.find(env.paras, env.sel.a).i, id = "";
          if (v.l) { jobs().links = jobs().links || {}; id = String(Object.keys(jobs().links).length + 1); jobs().links[id] = v.f; }
          p.keep(putFile(env.paras, at, src(v.f), id), v.l ? "The text of " + v.f + " is here, with a link to its file." : "The text of " + v.f + " is here. It is normal text now.");
        }, { name: "textfile", ok: "OK" });
      });
      p.menu(t, "opensrc", "Open the source file", function () {
        return files.map(function (n) { return { label: n, stay: true, go: function () {
          var b = p.box(n + " - Word", "This is the other file. Change a line and save it."), l = src(n).slice();
          l.forEach(function (x, i) { b.text("l" + i, "Line " + (i + 1), x); });
          b.btn("Save and close", true, function () { b.close(); jobs().files = jobs().files || {}; jobs().files[n] = l.map(function (x, i) { return b.get["l" + i].value.trim(); }); p.did(n + " is saved. Look at your document: is the text new there?"); });
          b.btn("Cancel", false, b.close);
        } }; });
      });
      p.button(t, "uplink", "Update Link", function () {
        var j = jobs().links || {}, next = env.paras;
        Object.keys(j).forEach(function (id) { next = updateFile(next, id, src(j[id])); });
        if (!Object.keys(j).length) { env.say("There is no linked text here.", true); return; }
        env.say(p.keep(next) ? "The linked text is the same as in its file again." : "The linked text is up to date.");
      });
      env.mount.addEventListener("keydown", function (e) { if (e.key === "F9" && !e.altKey && env.page.contains(e.target)) { e.preventDefault(); B9(); } });
    }
    function B9() { p.B.uplink.click(); }
    if (has("except")) {
      p.button(p.row("Exceptions"), "except", "Everyone", function () {
        if (jobs().prot) { env.say("Stop the protection first. Then you can choose other parts.", true); return; }
        p.sel();
        var s = env.sel;
        if (s.a === s.b) { env.say("Select the part that people may change first.", true); return; }
        var on = !free(env.paras, s.a, s.b);
        p.keep(W.reshape(env.paras, s.a, s.b, function (l) { return W.changeLook(l, { ev: on }); }), on ? "Everyone may change this part when the document is protected as read-only." : "This part is not an exception any more.");
      });
    }
    if (has("encrypt")) {
      var e = p.row("File > Info"), F = function (k, l, sub) { return { k: k, label: l, type: "text", v: "", sub: sub }; }, safe = "This is for practice. Never use one of your real passwords here. On this page we show the steps. Your file is not really encrypted.";
      p.menu(e, "protectdoc", "Protect Document", function () {
        return [{ label: "Encrypt with Password", stay: true, go: function () { p.form("Encrypt Document", [F("a", "Password"), F("b", "Reenter password")], function (v) { jobs().enc = Object.assign({}, jobs().enc, { open: v.a }); p.did(v.a ? "A password is required to open this document." : "The document has no password to open it any more."); }, { note: safe, check: function (v) { return v.a !== v.b ? "The two passwords are not the same." : ""; } }); } },
          { label: "Save As > Tools > General Options", stay: true, go: function () { p.form("General Options", [F("o", "Password to open"), F("m", "Password to modify")], function (v) { jobs().enc = { open: v.o, mod: v.m }; p.did(v.m && !v.o ? "Everyone can read the file. Only people with the password can save changes in it." : "The passwords are set."); }, { note: safe }); } }];
      });
      p.button(e, "reopen", "Close and open again", function () {
        var q = jobs().enc || {}, last = function (t) { jobs().reopened = true; p.did(t); }, mod = function () {
          if (!q.mod) { last("The document is open."); return; }
          var b = p.box("Password", "Type the password to modify, or open the document read-only."); b.text("p", "Password", "");
          b.btn("OK", true, function () { if (b.get.p.value !== q.mod) { b.msg("The password is incorrect."); return; } b.close(); last("The document is open, and you can save changes."); });
          b.btn("Read Only", false, function () { b.close(); last("The document is open as read-only. You can look at it, but you cannot save under this name."); });
        };
        if (q.open) { p.form("Password", [F("p", "Enter password to open file")], mod, { check: function (v) { return v.p === q.open ? "" : "The password is incorrect. Word cannot open the document."; } }); } else { mod(); }
      });
    }
    if (has("inspect") || has("a11y")) {
      var c = p.row("Check for Issues");
      if (has("inspect")) { p.button(c, "inspect", "Inspect Document", inspect); }
      if (has("a11y")) { p.button(c, "a11y", "Check Accessibility", access); }
    }
    function list(b, rows) { rows.forEach(function (r) { var d = el("div", "wd-find"); d.appendChild(el("span", null, r[0])); if (r[1]) { env.toolButton(d, r[1], false, r[2]); } b.add(d); }); }
    function inspect() {
      var b = p.box("Document Inspector", "Remove All cannot always be undone. Work on a copy."), n = MORE.commentsOf(env.paras, jobs()).length, g = W.setupOf(env.paras), j = jobs(), who = (j.props || {}).Author, again = function (t) { p.did(t); inspect(); };
      list(b, [n ? ["\u2757 Comments: " + n + " found", "Remove All comments", function () { j.cm = {}; env.swapKeep(W.reshape(env.paras, 0, env.text().length, function (l) { return W.changeLook(l, { cm: "" }); })); again("The comments are gone."); }] : ["\u2714 Comments: nothing found"],
        who ? ["\u2757 Document Properties and Personal Information: Author " + who, "Remove All properties", function () { j.props = Object.assign({}, j.props, { Author: "" }); again("The name of the author is gone."); }] : ["\u2714 Document Properties and Personal Information: nothing found"],
        g.h[0].trim() || g.f[0].trim() ? ["\u2757 Headers, Footers, and Watermarks: found. Look at them: maybe you need them", ""] : ["\u2714 Headers, Footers, and Watermarks: nothing found"],
        hidden(env.paras) ? ["\u2757 Hidden Text: found", "Remove All hidden text", function () { env.swapKeep(unhide(env.paras)); again("The hidden text is gone."); }] : ["\u2714 Hidden Text: nothing found"]]);
      b.btn("Close", true, b.close);
      jobs().inspected = true; env.changed();
    }
    function access() {
      var l = issues(env.paras), b = p.box("Accessibility"), fix = function (k, n, v, t) { p.keep(repair(env.paras, k, n, v)); env.say(t); access(); };
      if (!l.length) { b.head("No accessibility issues found. People with disabilities should not have difficulty reading this document."); }
      list(b, l.map(function (x) { return [x.t + ": " + K.short(x.on), { alt: "Add a description", head: "Use first row as header", color: "Change the font colour" }[x.k], function () { if (x.k !== "alt") { fix(x.k, x.n, "", "Repaired."); return; } p.form("Alt Text", [{ k: "a", label: "Describe the picture", type: "text", v: "", wide: true }], function (v) { fix("alt", x.n, v.a.trim(), "The picture has a description."); }, { check: function (v) { return v.a.trim() ? "" : "Type a description."; } }); }]; }));
      b.btn("Close", true, b.close);
    }
    return function () { if (pane && !pane.hidden && env.desk.hidden && !env.paras) { shut(); } };
  });

  MORE.checks.compared = function (c, paras, ex) { var j = ex.jobs && ex.jobs.cmp; return !j ? "is not the result of " + (c.kind === "combine" ? "Combine" : "Compare") + " yet" : j.kind !== c.kind ? "was made with " + (j.kind === "combine" ? "Combine" : "Compare") : j.o === c.r && j.r === c.o && c.kind === "compare" ? "has the two files the wrong way round, so old and new are mixed up" : c.kind === "compare" ? j.o !== c.o ? "has " + j.o + " as the original document" : j.r !== c.r ? "has " + j.r + " as the revised document" : "" : [j.o, j.r].sort().join() !== [c.o, c.r].sort().join() ? "is made from other files" : ""; };
  // Text from another file. "link": true (linked) or false (normal text). "fresh": it is the same as in the file now ("src" of the page)
  MORE.checks.linked_text = function (c, paras, ex) {
    var j = ex.jobs || {}, id = Object.keys(j.links || {}).filter(function (k) { return j.links[k] === c.file && paras.some(function (p) { return linkOf(p) === k; }); })[0], want = j.files && j.files[c.file] || c.lines, got = paras.filter(function (p) { return id ? linkOf(p) === id : !linkOf(p); }).map(function (p) { return p.t; }).join("\n");
    if (c.link && !id) { return got.indexOf(c.lines[0]) >= 0 ? "has the text of " + c.file + ", but without a link" : "has no text from " + c.file; }
    if (!c.link && id) { return "has the text of " + c.file + " with a link"; }
    if (c.changed && !(j.files && j.files[c.file] && K.loose(j.files[c.file].join("\n")).indexOf(K.loose(c.changed)) >= 0)) { return "has a source file that does not say " + q2(c.changed); }
    return got.indexOf(want.join("\n")) >= 0 ? "" : id ? "shows the old text of " + c.file : "does not have the text of " + c.file;
  };
  MORE.checks.exceptions = function (c, paras) {   // "is": the parts that everyone may change
    var got = [], now = "";
    paras.forEach(function (p) { W.unpack(p).concat([""]).forEach(function (l, n) { if (n < p.t.length && K.readLook(l).ev) { now += p.t.charAt(n); } else if (now) { got.push(now.trim()); now = ""; } }); });
    var no = c.is.filter(function (w) { return !got.some(function (g) { return K.loose(g) === K.loose(w); }); })[0], extra = got.filter(function (g) { return g && !c.is.some(function (w) { return K.loose(g) === K.loose(w); }); })[0];
    return no !== undefined && c.start ? got.length === c.is.length ? "" : "has another number of exceptions" : no !== undefined ? extra ? "has the exception " + q2(extra) : "has no exception for " + q2(no) : extra ? "also has the exception " + q2(extra) : "";
  };
  MORE.checks.no_hidden = function (c, paras) { var t = hidden(paras).trim(); return t ? "still has hidden text: " + q2(t) : ""; };
  MORE.checks.accessible = function (c, paras) { var l = issues(paras); return l.length ? "still has this problem: " + l[0].t + " (" + K.short(l[0].on) + ")" : ""; };

  /* ---------- 3. Find, replace and paste (Section 3) ----------
     jobs: fx [{f, r, w, n}] (every Replace All that found something), pasted (keep, merge, dest or text), pdef {same, docs, conf, prog} */
  var NOSUP = " is not a valid special character for the Find what box, or is not supported when the Use wildcards check box is selected.";
  function lit(c, inSet) { return /[\^$\\.*+?()[\]{}|\/]/.test(c) || inSet && c === "-" ? "\\" + c : c; }
  function pattern(f, wild) {   // the text of the box Find what -> {re} or {bad}
    var out = "", i = 0, c, d, m, open = 0;
    if (!wild) {
      while (i < f.length) {
        c = f.charAt(i++);
        if (c !== "^") { out += lit(c); continue; }
        d = f.charAt(i++);
        m = { p: "\\n", t: "\\t", l: "\\u000b", "?": "[^\\n]", "#": "[0-9]", $: "\\p{L}", w: "[ \\t]+", "^": "\\^", "+": "\u2014", "=": "\u2013" }[d];
        if (d === "1" && f.charAt(i) === "3") { i++; m = "\\n"; }
        if (!m) { return { bad: "^" + d + " is not a code that this page knows." }; }
        out += m;
      }
      return { re: out };
    }
    while (i < f.length) {
      c = f.charAt(i++);
      if (c === "\\") { if (/[0-9]/.test(f.charAt(i))) { return { bad: "\\" + f.charAt(i) + " belongs in the box Replace with." }; } out += lit(f.charAt(i++) || "\\"); }
      else if (c === "^") {
        m = /^(13|11|t|l)/.exec(f.slice(i));
        if (!m) { return { bad: "^" + f.charAt(i) + NOSUP + (f.charAt(i) === "p" ? " Use ^13." : "") }; }
        i += m[0].length; out += { 13: "\\n", 11: "\\u000b", t: "\\t", l: "\\u000b" }[m[0]];
      }
      else if (c === "?") { out += "[^]"; } else if (c === "*") { out += "[^]*?"; }
      else if (c === "@") { if (!out) { return { bad: "Put a character before @." }; } out += "+?"; }
      else if (c === "<") { out += "(?<![\\p{L}\\p{N}])(?=[\\p{L}\\p{N}])"; } else if (c === ">") { out += "(?<=[\\p{L}\\p{N}])(?![\\p{L}\\p{N}])"; }
      else if (c === "(") { open++; out += "("; } else if (c === ")") { if (--open < 0) { break; } out += ")"; }
      else if (c === "[") {
        m = /^(!?)((?:\\.|\^13|\^t|[^\]\\])+)\]/.exec(f.slice(i));
        if (!m) { return { bad: "The Find what text contains a Pattern Match expression which is not valid: a ] is missing." }; }
        i += m[0].length;
        d = m[2].replace(/\^13/g, "\n").replace(/\^t/g, "\t");
        var set = "", k = 0, x, y;
        while (k < d.length) { x = d.charAt(k); if (x === "\\") { set += lit(d.charAt(k + 1), true); k += 2; continue; } if (d.charAt(k + 1) === "-" && k + 2 < d.length) { y = d.charAt(k + 2); if (y < x) { return { bad: "The range " + x + "-" + y + " is not valid. The first character must come before the last one." }; } set += lit(x, true) + "-" + lit(y, true); k += 3; } else { set += x === "\n" ? "\\n" : x === "\t" ? "\\t" : lit(x, true); k++; } }
        out += "[" + (m[1] ? "^" : "") + set + "]";
      }
      else if (c === "{") { m = /^(\d+)(,(\d*))?\}/.exec(f.slice(i)); if (!m || !out || m[3] && Number(m[3]) < Number(m[1])) { return { bad: "The Find what text contains a Pattern Match expression which is not valid: look at the { }." }; } i += m[0].length; out += "{" + m[1] + (m[2] || "") + "}"; }
      else if (c === "]" || c === "}") { return { bad: "The Find what text contains a Pattern Match expression which is not valid: there is a " + c + " too many." }; }
      else { out += lit(c); }
    }
    return open ? { bad: "The Find what text contains a Pattern Match expression which is not valid: look at the ( )." } : { re: out };
  }
  function putText(r, m, wild) {   // the text of the box Replace with, for one place that was found
    return r.replace(/\\(\d)|\^(&|p|t|l|\^|\+|=|13)/g, function (all, g, c) { return g ? wild ? m[g] || "" : all : { "&": m[0], p: "\n", t: "\t", l: "\u000b", "^": "^", "+": "\u2014", "=": "\u2013", 13: "\u25af" }[c]; });
  }
  var LOOKF2 = { b: [{ b: true }, "Bold"], nb: [{ b: false }, "Not Bold"], i: [{ i: true }, "Italic"], ni: [{ i: false }, "Not Italic"], u: [{ u: true }, "Underline"], nu: [{ u: false }, "No underline"], "c:red": [{ c: "red" }, "Font colour: Red"], "c:darkblue": [{ c: "darkblue" }, "Font colour: Dark Blue"], "h:yellow": [{ h: "yellow" }, "Highlight"], "h:none": [{ h: "none" }, "No highlight"] };
  function hasLook(l, q) { var o = K.readLook(l); return Object.keys(q).every(function (k) { return k === "c" || k === "h" ? (o[k] || (k === "c" ? "auto" : "none")) === q[k] : !!o[k] === q[k]; }); }
  function search(paras, o) {   // o: {f, w, m, ff} -> {hits: [{a, b, m}]} or {bad}
    var t = W.textOf(paras), P = pattern(o.f || "", o.w), out = [], m, re, looks = [], styles = [];
    if (P.bad) { return P; }
    if (!P.re && !o.ff) { return { bad: "Type something in the box Find what." }; }
    paras.forEach(function (p, i) { looks = looks.concat(i ? [""] : [], W.unpack(p)); for (var n = 0; n <= p.t.length; n++) { styles.push(W.styleOf(p)); } });
    var fits = function (a, b) {
      if (!o.ff) { return true; }
      for (var i = a; i < b; i++) { if (t.charAt(i) === "\n") { continue; } if (/^st:/.test(o.ff) ? styles[i] !== o.ff.slice(3) : /^cs:/.test(o.ff) ? K.readLook(looks[i]).cs !== o.ff.slice(3) : !hasLook(looks[i], LOOKF2[o.ff][0])) { return false; } }
      return true;
    };
    if (!P.re) {   // only a format: every run of letters that has it
      for (var i = 0; i < t.length; i++) { if (t.charAt(i) !== "\n" && fits(i, i + 1)) { var a = i; while (i < t.length && t.charAt(i) !== "\n" && fits(i, i + 1)) { i++; } out.push({ a: a, b: i, m: [t.slice(a, i)] }); } }
      return { hits: out };
    }
    try { re = new RegExp(P.re, o.w || o.m ? "gu" : "giu"); } catch (e) { return { bad: "The Find what text contains a Pattern Match expression which is not valid." }; }
    while ((m = re.exec(t))) { if (!m[0]) { re.lastIndex++; continue; } if (fits(m.index, m.index + m[0].length)) { out.push({ a: m.index, b: m.index + m[0].length, m: m }); } }
    return { hits: out };
  }
  function replaceX(paras, o) {   // o: also r and rf -> {paras, n} or {bad}
    var s = search(paras, o), next = paras, styles = paras.styles;
    if (s.bad) { return s; }
    for (var i = s.hits.length - 1; i >= 0; i--) {
      var h = s.hits[i], keep = !o.r && o.rf, put = keep ? h.m[0] : putText(o.r || "", h.m, o.w), a = h.a, b = a + put.length;
      if (!keep && put !== h.m[0]) { next = K.withStyles(W.replace(next, h.a, h.b, put) || next, styles); }
      if (o.rf) { if (/^st:/.test(o.rf)) { next = W.giveStyle(next, next.filter(function (p) { var at = K.placeOfPara(next, next.indexOf(p)); return at <= Math.max(a, b - 1) && at + p.t.length >= a; }), o.rf.slice(3)); } else { next = K.withStyles(W.reshape(next, a, b, /^cs:/.test(o.rf) ? function (l) { return X.charStyle(next, l, o.rf.slice(3)); } : function (l) { return W.changeLook(l, LOOKF2[o.rf][0]); }), styles); } }
    }
    return { paras: next, n: s.hits.length };
  }
  X.search = search; X.replaceX = replaceX; X.pattern = pattern;

  var PASTES = { keep: "Keep Source Formatting", merge: "Merge Formatting", dest: "Use Destination Styles", text: "Keep Text Only" };
  function pasteAs(paras, at, clip, how) {   // puts the clipboard in place of the empty paragraph at, or under it
    var out = K.copy(paras), from = W.startParas(clip), empty = out[at] && !out[at].t, near = !empty && out[at] ? out[at].f || "" : "", made = from.map(function (p) {
      if (how === "keep") { return K.copy([p])[0]; }
      var key = W.styleOf(p), q = { t: p.t, k: false };
      if (how === "dest") { var d = K.styleDef(paras, key); return setP(K.withPara(q, (key === "normal" ? "" : "st:" + key + " ") + d.f), p.t, W.unpack(p).map(function (l) { var o = K.readLook(l), b = K.readLook(d.l); b.b = b.b || o.b && !K.readLook(K.styleDef(from, key).l).b; b.i = b.i || o.i; return K.writeLook(b); })); }
      return setP(K.withPara(q, near), p.t, W.unpack(p).map(function (l) { var o = K.readLook(l); return how === "merge" ? K.writeLook({ b: o.b && !K.readLook(K.styleDef(from, key).l).b, i: o.i, u: o.u }) : ""; }));
    });
    out.splice.apply(out, [empty ? at : at + 1, empty ? 1 : 0].concat(made));
    return K.withStyles(out, paras.styles);
  }
  X.pasteAs = pasteAs;

  part(function (p) {
    var env = p.env, jobs = p.jobs, sheet = null;
    if (p.has("findx")) {
      p.button(p.row("Editing"), "findx", "Find and Replace", function () {
        var b = p.box("Find and Replace"), last, S = W.STYLES, sty = Object.keys(S).filter(function (k) { return /^(normal|h[1-3]|title)$/.test(k) || env.paras.styles && env.paras.styles[k] && /^x-/.test(k); }), chars = X.charStyles ? X.charStyles(env.paras) : [], fm = [["", "(no format)"]].concat(Object.keys(LOOKF2).map(function (k) { return [k, LOOKF2[k][1]]; }), sty.map(function (k) { return ["st:" + k, "Style: " + S[k].name]; }), chars.map(function (k) { return ["cs:" + k[0], "Style: " + k[1]]; })), old = jobs().box || {};
        b.text("f", "Find what", old.f || ""); b.pick("ff", "Format to find", fm, ""); b.text("r", "Replace with", old.r || ""); b.pick("rf", "New format", fm, ""); b.tick("w", "Use wildcards", old.w); b.tick("m", "Match case", false);
        last = b.get.f;
        ["f", "r"].forEach(function (k) { b.get[k].classList.add("wd-code1"); b.get[k].setAttribute("autocapitalize", "off"); b.get[k].addEventListener("focus", function () { last = b.get[k]; }); });
        var row = el("div", "wd-chips"); row.setAttribute("role", "group"); row.setAttribute("aria-label", "Special");
        ["^p", "^t", "^13", "^&", "[0-9]", "{ }", "( )", "< >", "@", "\\1", "\\2"].forEach(function (c) { var i = el("button", "wd-opt", c); i.type = "button"; i.setAttribute("aria-label", "Special: insert " + c); i.addEventListener("click", function () { var a = last.selectionStart, z = last.selectionEnd, q = c.replace(" ", ""); last.value = last.value.slice(0, a) + q + last.value.slice(z); last.focus(); var n = a + (/ /.test(c) ? 1 : q.length); last.setSelectionRange(n, n); }); row.appendChild(i); });
        b.head("Special"); b.add(row);
        var v = function () { var o = { f: b.get.f.value, r: b.get.r.value, w: b.get.w.checked, m: b.get.m.checked, ff: b.get.ff.value, rf: b.get.rf.value }; jobs().box = { f: o.f, r: o.r, w: o.w }; return o; };
        b.btn("Find All", false, function () { var s = search(env.paras, v()); if (s.bad) { b.msg(s.bad); return; } env.setHits(s.hits, null); env.draw(); b.msg(s.hits.length ? "Word found " + many(s.hits.length, "item") + "." : "The search item was not found."); });
        b.btn("Replace All", true, function () {
          var o = v(), s = replaceX(env.paras, o);
          if (s.bad) { b.msg(s.bad); return; }
          env.setHits([], null);
          if (s.n) { jobs().fx = (jobs().fx || []).concat([{ f: o.f, r: o.r, w: o.w, n: s.n }]).slice(-20); }
          s.paras.styled = true; env.swapKeep(s.paras); env.sel = { a: 0, b: 0 }; env.changed();
          b.msg("All done. We made " + many(s.n, "replacement") + "." + (/\^13/.test(o.r) ? " Look at the page: ^13 in the box Replace with does not make a real paragraph mark. Use ^p there." : ""));
        });
        b.btn("Close", false, function () { env.setHits([], null); b.close(); env.draw(); });
        b.get.f.focus({ preventScroll: true });
      });
    }
    if (p.has("pasteopts")) {
      var r = p.row("Clipboard"), clip = env.cfg.clip, go = function (how) { p.sel(); var at = K.find(env.paras, env.sel.a).i; jobs().pasted = how; p.keep(pasteAs(env.paras, at, clip, how), "Pasted: " + PASTES[how] + "."); };
      p.menu(r, "pastem", "Paste", function () { return ["keep", "merge"].concat(clip.styles || clip.word ? ["dest"] : [], ["text"]).map(function (k) { return { label: PASTES[k], go: function () { go(k); } }; }); });
      p.button(r, "pastev", "Ctrl + V", function () { go((jobs().pdef || {})[clip.word ? "docs" : "prog"] || "keep"); });
      p.button(r, "pastedef", "Set Default Paste", function () {
        var d = jobs().pdef || {}, o = function (k) { return ["keep", "merge", "text"].concat(k === "conf" ? ["dest"] : []).map(function (x) { return [x, PASTES[x]]; }); };
        p.form("Word Options: Advanced", [["same", "Pasting within the same document"], ["docs", "Pasting between documents"], ["conf", "Pasting between documents when style definitions conflict"], ["prog", "Pasting from other programs"]].map(function (x, n) { return { k: x[0], label: x[1], type: "pick", v: d[x[0]] || (x[0] === "conf" ? "dest" : "keep"), opts: o(x[0]), sub: n ? "" : "Cut, copy, and paste" }; }), function (v) { jobs().pdef = v; p.did("From now on, Ctrl + V pastes in this way."); }, { name: "pastedef" });
      });
    }
    return function () {
      if (!p.has("pasteopts") || sheet || !env.app) { return; }
      sheet = el("div", "wd-clip");
      sheet.appendChild(el("p", "wd-clip-name", "On the clipboard, copied from " + clip.from + ":"));
      var h = el("div", "wd-view is-view"); sheet.appendChild(h);
      env.root.insertBefore(sheet, env.app);
      W.buildPage(h, { doc: { paras: clip.paras, styles: clip.styles, tools: [] }, noHelp: true });
      h.querySelector(".wd-page").setAttribute("contenteditable", "false");
    };
  });

  // Replace All was used with wildcards ("wild") and at most so many times ("max")
  MORE.checks.replaced = function (c, paras, ex) { var l = ex.jobs && ex.jobs.fx || [], w = l.filter(function (x) { return x.w; }); return !l.length ? "was not changed with Replace All yet" : c.wild && !w.length ? "was changed without wildcards" : c.max && l.length > c.max ? "needed " + l.length + " times Replace All" : ""; };
  // The words of the page, letter by letter, one line for each paragraph
  MORE.checks.lines = function (c, paras) {
    var got = paras.map(function (p) { return p.t; }), want = c.is, k;
    while (got.length > want.length && !got[got.length - 1]) { got.pop(); }
    for (k = 0; k < Math.max(got.length, want.length); k++) { if (got[k] !== want[k]) { return got[k] === undefined ? "ends before " + q2(want[k]) : want[k] === undefined ? "has a line too many: " + q2(got[k]) : got[k] === "" ? "has an empty line before " + q2(want[k]) : "says " + q2(got[k].replace(/\t/g, "\u2192")) + " in line " + (k + 1); } }
    return "";
  };
  // Every letter of the words has this look ("is": b, i, u, c), or none of it ("plain")
  MORE.checks.looks = function (c, paras) {
    var bad = "", at = 0, l = c.words === "*" ? [{ a: 0, b: 1e6 }] : c.words.reduce(function (m, w) { var h = W.findAll(paras, w, { match: true }); if (!h.length) { bad = "does not have " + q2(w); } return m.concat(c.every ? h : h.slice(0, 1)); }, []);
    if (bad) { return bad; }
    paras.forEach(function (p) { var ls = W.unpack(p); l.forEach(function (h) { for (var i = Math.max(h.a, at); i < Math.min(h.b, at + p.t.length) && !bad; i++) { if (!/[\p{L}\p{N}]/u.test(p.t.charAt(i - at))) { continue; } Object.keys(c.is).some(function (k) { var v = K.readLook(ls[i - at])[k], w = c.is[k]; if ((v || (k === "c" ? "auto" : k === "f" ? "aptos" : k === "s" ? 12 : k === "h" ? "none" : false)) === w) { return false; } bad = "has " + q2(p.t.slice(Math.max(0, i - at - 8), i - at + 12).trim()) + (k === "b" ? w ? " without bold" : " in bold" : k === "i" ? w ? " without italic" : " in italic" : k === "u" ? w ? " without a line under it" : " with a line under it" : " with another " + { c: "color", f: "font", s: "size", h: "highlight", cs: "character style" }[k]); return true; }); } }); at += p.t.length + 1; });
    return bad;
  };
  MORE.checks.pasted = function (c, paras, ex) { var h = ex.jobs && ex.jobs.pasted; return !h ? "has nothing pasted on it yet" : h !== c.is ? "was pasted with " + PASTES[h] : ""; };

  /* ---------- 4. Styles and page layout (Section 4) ----------
     A character style has the key y-Name, and its letters have cs:y-Name in their look. A style can also have nx (the style of the next paragraph) and ty (char or link).
     A paragraph format can have pb (page break before), sl (no line number) and dh (no hyphens). jobs: ts {name: {head, bold, band, line}}, tson [name of the style of each table], hy {m, zone, limit}, hyw [words], ln {m, from, by} */
  LOOKX.cs = /^[xy]-[^\s:]+$/; PARAF.push("pb", "sl", "dh");
  var own0 = MORE.ownStyles, KIT = MORE.styleKit;
  function ownC(k) { if (!W.STYLES[k]) { W.STYLES[k] = { name: k.slice(2).replace(/_/g, " "), l: "", f: "", own: true }; } return k; }
  MORE.ownStyles = function (styles) { own0(styles); Object.keys(styles || {}).forEach(function (k) { if (/^y-/.test(k)) { ownC(k); } }); };
  MORE.keepStyle = function (d, s) { if (s.nx) { d.nx = s.nx; } if (s.ty) { d.ty = s.ty; } };
  MORE.nextStyle = function (paras, head, q) { var k = K.styleDef(paras, W.styleOf(head)).nx, f; if (!k) { return; } f = K.styleDef(paras, k).f; delete q.f; K.withPara(q, (k === "normal" ? "" : "st:" + k + " ") + f); };
  var CK = ["b", "i", "u", "f", "s", "c", "ac", "h"];
  function charStyle(paras, l, key) {   // a letter gets a character style, or loses it (key "")
    var o = K.readLook(l), was = o.cs && K.readLook(K.styleDef(paras, o.cs).l), now = key && K.readLook(K.styleDef(paras, key).l);
    if (was) { CK.forEach(function (k) { if (was[k] && o[k] === was[k]) { delete o[k]; } }); }
    if (now) { CK.forEach(function (k) { if (now[k]) { o[k] = now[k]; } }); }
    o.cs = key || "";
    return K.writeLook(o);
  }
  X.charStyle = charStyle;
  X.charStyles = function (paras) { return Object.keys(paras.styles || {}).filter(function (k) { return /^y-/.test(k); }).map(function (k) { return [k, W.STYLES[k].name]; }); };
  function keyFor(name, type) { return (type === "char" ? "y-" : "x-") + name.trim().replace(/ /g, "_"); }
  function byName(paras, name) { return KIT.key(paras, name) || Object.keys(paras.styles || {}).filter(function (k) { return /^y-/.test(k) && W.STYLES[k].name === name; })[0] || ""; }
  function setStyle(paras, key, d) {   // a new style, or a changed one: the paragraphs and letters that use it follow, and so do the styles based on it
    var old = K.styleDef(paras, key) || { l: "", f: "" }, was = K.readLook(old.l), now = K.readLook(d.l), a = W.readPara(old.f), b = W.readPara(d.f), out, styles, fresh = !(paras.styles && paras.styles[key]) && /^[xy]-/.test(key);
    if (/^x-/.test(key)) { KIT.own(key); } else { ownC(key); }
    if (fresh || /^y-/.test(key)) { styles = Object.assign({}, paras.styles || {}); styles[key] = d; out = K.withStyles(K.copy(paras), styles); } else { out = W.changeStyle(paras, key, d); }
    out = K.withStyles(out.map(function (p) { return !p.m || p.m.every(function (x) { return x[1].indexOf("cs:" + key) < 0; }) ? p : setP(K.copy([p])[0], p.t, W.unpack(p).map(function (l) { var o = K.readLook(l); if (o.cs !== key) { return l; } CK.forEach(function (k) { if (was[k] && o[k] === was[k]) { delete o[k]; } if (now[k]) { o[k] = now[k]; } }); return K.writeLook(o); })); }), out.styles);
    if (fresh) { return out; }
    Object.keys(paras.styles || {}).forEach(function (k) {
      var e = out.styles && out.styles[k], l, o;
      if (k === key || !e || !/^[xy]-/.test(k) || (e.base || "normal") !== key) { return; }
      l = K.readLook(e.l); o = W.readPara(e.f);
      CK.forEach(function (x) { if ((l[x] || "") === (was[x] || "")) { if (now[x]) { l[x] = now[x]; } else { delete l[x]; } } });
      Object.keys(b).forEach(function (x) { if (x !== "st" && o[x] === a[x]) { o[x] = b[x]; } });
      out = setStyle(out, k, Object.assign({}, e, { l: K.writeLook(l), f: K.writePara(o) }));
    });
    return out;
  }
  X.setStyle = setStyle; X.byName = byName; X.keyFor = keyFor;

  function cellText(x, sh, bd, t, head) { return [x.r, x.c, x.rs, x.cs].join(",") + ";" + sh + ";" + bd + (x.r || x.c ? "" : ";" + (head ? 1 : 0) + ";" + t.w.join(",")); }
  function dressTable(paras, n, d) {   // table n gets the look of a table style
    var t = W.tables(paras)[n], out = K.copy(paras);
    if (!t) { return out; }
    t.cells.forEach(function (x, k) {
      var p = out[t.at + k], top = x.r === 0, sh = top ? d.head : d.band !== "none" && x.r % 2 ? d.band : "none", dark = /^(green|blue|darkblue|black)$/.test(sh);
      p.c = cellText(x, sh, { all: "tlbr", rows: "tb", none: "" }[d.line], t, true);
      setP(p, p.t, W.unpack(p).map(function (l) { return W.changeLook(l, { b: top ? !!d.bold : false, c: dark ? "white" : "auto" }); }));
    });
    return K.withStyles(out, paras.styles);
  }
  X.dressTable = dressTable;
  MORE.hyphens = function (env, h) {   // word parts with a place for a hyphen between them. It has no letters, so positions stay right
    var j = env.jobs && env.jobs.hy, w = env.cfg.hy;
    if (!w || !j || j.m === "none") { return h; }
    return h.replace(/[A-Za-z\u00c0-\u024f]{5,}/g, function (t) { var q = w[t.toLowerCase()], out = "", at = 0; if (!q || j.m === "manual" && (env.jobs.hyw || []).indexOf(t.toLowerCase()) < 0) { return t; } q.split("|").forEach(function (b, k) { out += (k ? '<span class="wd-sh"></span>' : "") + t.substr(at, b.length); at += b.length; }); return out; });
  };

  part(function (p) {
    var env = p.env, has = p.has, jobs = p.jobs, B = p.B, nums = null, seen = null;
    function styles() { return KIT.list(env.paras).concat(X.charStyles(env.paras).map(function (x) { return x[0]; })); }
    function nameOf(k) { return W.STYLES[k].name; }
    function typeOf(k) { var d = K.styleDef(env.paras, k); return /^y-/.test(k) ? "char" : d.ty || "para"; }
    if (has("xstyles")) {
      var r = p.row("Styles"), box = function (key) {
        var d = key ? K.styleDef(env.paras, key) : null, here = env.herePara(), used = W.styleOf(here), f = KIT.fields(env.paras, d ? d.l : W.unpack(here)[0] || K.styleDef(env.paras, used).l, d ? d.f : here.f || "", d ? d.base : used, d ? nameOf(key) : "Style1"), o = W.readPara(d ? d.f : here.f || ""), all = KIT.list(env.paras).map(function (k) { return [k, nameOf(k)]; }), sel = { a: env.sel.a, b: env.sel.b };
        if (d) { f[0].disabled = true; }
        f.splice(1, 0, { k: "ty", label: "Style type", type: "pick", v: d ? typeOf(key) : "para", disabled: !!d, opts: [["para", "Paragraph"], ["char", "Character"], ["link", "Linked (paragraph and character)"]] });
        f.splice(3, 0, { k: "nx", label: "Style for following paragraph", type: "pick", v: d && d.nx || "", opts: [["", "(this style)"]].concat(all) });
        f = f.concat([["kn", "Keep with next"], ["kl", "Keep lines together"], ["pb", "Page break before"], ["dh", "Don\u2019t hyphenate"]].map(function (x, n) { return { k: x[0], label: x[1], type: "tick", v: o[x[0]], sub: n ? "" : "Line and Page Breaks" }; }));
        p.form(key ? "Modify Style: " + nameOf(key) : "Create New Style from Formatting", f, function (v) {
          var q = KIT.from(v, d ? d.f : ""), g = W.readPara(q.f), k = key || keyFor(v.name, v.ty), next, l;
          ["kn", "kl", "pb", "dh"].forEach(function (x) { g[x] = v[x]; });
          q.f = K.writePara(g); if (v.nx) { q.nx = v.nx; } if (v.ty !== "para") { q.ty = v.ty; }
          if (v.ty === "char") {   // a character style keeps only what is different from Normal
            l = K.readLook(q.l); var nl = K.readLook(K.styleDef(env.paras, "normal").l); CK.forEach(function (x) { if (l[x] === nl[x]) { delete l[x]; } }); q.l = K.writeLook(l); q.f = "";
          }
          if (v.ty === "char") { ownC(k); } else { KIT.own(k); }
          next = setStyle(env.paras, k, q);
          if (!key) { next = apply(next, k, sel); }
          p.keep(next, key ? "The style " + nameOf(k) + " has changed, and all the text that uses it." : "There is a new style: " + nameOf(k) + ".");
        }, { check: function (v) { return !v.name.trim() ? "Type a name for the style." : /[:;|]/.test(v.name) ? "Use letters, digits, spaces and - only." : !key && byName(env.paras, v.name.trim()) ? "There is a style with this name already. Use Modify Style." : ""; } });
      };
      var apply = function (paras, k, s) {
        var part = s.a !== s.b, f = K.find(paras, s.a), z = K.find(paras, s.b), whole = f.o === 0 && z.o === paras[z.i].t.length;
        if (/^y-/.test(k) || (K.styleDef(paras, k).ty === "link" && part && !whole)) { return part ? K.withStyles(W.reshape(paras, s.a, s.b, function (l) { return charStyle(paras, l, k); }), paras.styles) : paras; }
        return W.giveStyle(paras, paras.slice(f.i, z.i + 1), k);
      };
      p.menu(r, "xstyle", "Styles", function () {
        return styles().map(function (k) { return { label: { para: "\u00b6 ", char: "a ", link: "\u00b6a " }[typeOf(k)] + nameOf(k), go: function () {
          p.sel();
          if (/^y-/.test(k) && env.sel.a === env.sel.b) { env.say("Select the words first. A character style is for words, not for the whole paragraph.", true); return; }
          p.keep(apply(env.paras, k, env.sel), "The style " + nameOf(k) + " is on " + (/^y-/.test(k) ? "the selected words." : "your text."));
        } }; }).concat([{ label: "Clear Formatting", go: function () { p.sel(); if (env.sel.a === env.sel.b) { env.say("Select the words first.", true); return; } p.keep(K.withStyles(W.reshape(env.paras, env.sel.a, env.sel.b, function (l) { return charStyle(env.paras, l, ""); }), env.paras.styles), "The character style is gone from these words."); } }]);
      });
      p.button(r, "xnew", "New Style", function () { p.sel(); box(""); });
      p.menu(r, "xmod", "Modify Style", function () { return styles().map(function (k) { return { label: nameOf(k), stay: true, go: function () { box(k); } }; }); });
    }
    if (has("organizer")) {
      p.button(p.row("Manage Styles"), "organizer", "Import/Export", function () {
        var from = env.cfg.from, names = Object.keys(from), b = p.box("Organiser: Styles"), file = b.pick("file", "In", names, names[0]), list = b.pick("st", "Styles in this file", [], undefined, 7), mine = b.pick("mine", "In your document", styles().map(function (k) { return [k, nameOf(k)]; }), undefined, 7), src, show = function () { src = from[file.value].styles; Object.keys(src).forEach(function (k) { if (/^x-/.test(k)) { KIT.own(k); } else if (/^y-/.test(k)) { ownC(k); } }); b.fill(list, Object.keys(src).map(function (k) { return [k, nameOf(k)]; })); };
        file.addEventListener("change", show); show(); list.multiple = true;
        b.btn("Copy ->", true, function () {
          var ks = Array.prototype.filter.call(list.options, function (o) { return o.selected; }).map(function (o) { return o.value; });
          if (!ks.length) { b.msg("Choose a style in the first list."); return; }
          p.keep(copyStyles(env.paras, src, ks)); b.fill(mine, styles().map(function (k) { return [k, nameOf(k)]; })); b.msg(many(ks.length, "style") + " copied. Text that uses " + (ks.length === 1 ? "this style" : "these styles") + " has the new look at once.");
        });
        b.btn("Close", false, b.close);
      });
    }
    if (has("tstyle")) {
      var tr = p.row("Table Design"), shades = Object.keys(W.SHADES).map(function (k) { return [k, W.SHADES[k][0]]; }), use = function (n, name) { var on = (jobs().tson || []).slice(); on[n] = name; jobs().tson = on; }, tbox = function (name) {
        var d = name ? jobs().ts[name] : { head: "darkblue", bold: true, band: "none", line: "all" };
        p.form(name ? "Modify Style: " + name : "Create New Style from Formatting", [{ k: "name", label: "Name", type: "text", v: name || "Table1", disabled: !!name }, { k: "ty", label: "Style type", type: "pick", v: "t", opts: [["t", "Table"]], disabled: true }, { k: "head", label: "Fill colour", type: "pick", v: d.head, opts: shades, sub: "Apply formatting to: Header row" }, { k: "bold", label: "Bold", type: "tick", v: d.bold }, { k: "band", label: "Fill colour", type: "pick", v: d.band, opts: shades, sub: "Apply formatting to: Odd banded rows" },
          { k: "line", label: "Borders", type: "pick", v: d.line, opts: [["all", "All Borders"], ["rows", "Top and bottom of each row"], ["none", "No Border"]], sub: "Apply formatting to: Whole table" }], function (v) {
          var next = env.paras; name = name || v.name.trim();
          jobs().ts = Object.assign({}, jobs().ts); jobs().ts[name] = { head: v.head, bold: v.bold, band: v.band, line: v.line };
          (jobs().tson || []).forEach(function (x, n) { if (x === name) { next = dressTable(next, n, jobs().ts[name]); } });
          p.keep(next); p.did((jobs().tson || []).indexOf(name) >= 0 ? "The style " + name + " has changed, and every table that uses it." : "The table style " + name + " is ready. Click in a table and choose it under Table Styles.");
        }, { check: function (v) { return v.name.trim() ? "" : "Type a name for the style."; } });
      };
      p.menu(tr, "tstyles", "Table Styles", function () {
        var T = Object.assign({ "Table Grid": { head: "none", bold: false, band: "none", line: "all" } }, jobs().ts);
        return Object.keys(T).map(function (n) { return { label: n, go: function () {
          p.sel();
          var i = K.find(env.paras, env.sel.a).i, all = W.tables(env.paras), at = all.map(function (t) { return i >= t.at && i < t.at + t.n; }).indexOf(true);
          if (at < 0) { env.say("Click in a table first.", true); return; }
          use(at, n); p.keep(dressTable(env.paras, at, T[n])); p.did("Table " + (at + 1) + " has the style " + n + ".");
        } }; }).concat([{ label: "New Table Style...", stay: true, go: function () { tbox(""); } }], Object.keys(jobs().ts || {}).map(function (n) { return { label: "Modify " + n + "...", stay: true, go: function () { tbox(n); } }; }));
      });
    }
    if (has("hyph") || has("linenos")) {
      var lay = p.row("Layout");
      if (has("hyph")) {
        p.menu(lay, "hyph", "Hyphenation", function () {
          var set = function (m, t) { jobs().hy = Object.assign({ zone: 0.75, limit: 0 }, jobs().hy, { m: m }); env.page.textContent = ""; p.did(t); };
          return [{ label: "None", on: !jobs().hy || jobs().hy.m === "none", go: function () { set("none", "Word does not break words."); } }, { label: "Automatic", on: !!jobs().hy && jobs().hy.m === "auto", go: function () { set("auto", "Word breaks long words at the end of a line, and does it again when the text changes."); } }, { label: "Manual", stay: true, go: function () {
            var l = Object.keys(env.cfg.hy), yes = [], ask = function () {
              if (!l.length) { jobs().hyw = yes; set("manual", "Hyphenation is complete: " + many(yes.length, "word") + "."); return; }
              var w = l.shift(), b = p.box("Manual Hyphenation: English");
              b.head("Hyphenate at: " + env.cfg.hy[w].split("|").join("-"));
              b.btn("Yes", true, function () { yes.push(w); b.close(); ask(); }); b.btn("No", false, function () { b.close(); ask(); }); b.btn("Cancel", false, b.close);
            };
            ask();
          } }, { label: "Hyphenation Options...", stay: true, go: function () { var h = jobs().hy || {}; p.form("Hyphenation", [{ k: "a", label: "Automatically hyphenate document", type: "tick", v: h.m === "auto" }, { k: "zone", label: "Hyphenation zone", type: "num", v: h.zone || 0.75, unit: "cm", min: 0.1, max: 5 }, { k: "limit", label: "Limit consecutive hyphens to", type: "num", v: h.limit || 0, max: 9, step: 1 }], function (v) { jobs().hy = { m: v.a ? "auto" : "none", zone: v.zone, limit: Math.round(v.limit) }; env.page.textContent = ""; p.did("The options are set." + (v.limit ? " Not more than " + many(Math.round(v.limit), "line") + " with a hyphen come one after the other." : "")); }, { note: "0 means: no limit. Our page shows where words can break. It does not count the lines." }); } }];
        });
      }
      if (has("linenos")) {
        p.menu(lay, "linenos", "Line Numbers", function () {
          return [["none", "None"], ["cont", "Continuous"], ["page", "Restart Each Page"], ["sec", "Restart Each Section"]].map(function (x) { return { label: x[1], on: (jobs().ln && jobs().ln.m || "none") === x[0], go: function () { jobs().ln = Object.assign({ from: 1, by: 1 }, jobs().ln, { m: x[0] }); p.did(x[0] === "none" ? "There are no line numbers." : "Every line has a number in the margin."); } }; }).concat([{ label: "Suppress for Current Paragraph", stay: true, go: function () { flag("sl", "This paragraph has no line numbers."); } }, { label: "Line Numbering Options...", stay: true, go: function () { var l = jobs().ln || {}; p.form("Line Numbers", [{ k: "a", label: "Add line numbering", type: "tick", v: l.m && l.m !== "none" }, { k: "from", label: "Start at", type: "num", v: l.from || 1, min: 1, max: 999, step: 1 }, { k: "by", label: "Count by", type: "num", v: l.by || 1, min: 1, max: 50, step: 1 }, { k: "m", label: "Numbering", type: "pick", v: l.m && l.m !== "none" ? l.m : "cont", opts: [["page", "Restart each page"], ["sec", "Restart each section"], ["cont", "Continuous"]] }], function (v) { jobs().ln = { m: v.a ? v.m : "none", from: Math.round(v.from), by: Math.round(v.by) }; p.did("The line numbers are set."); }); } }]);
        });
      }
    }
    function flag(k, t) { p.sel(); var on = !W.readPara(env.herePara().f)[k], set = {}; set[k] = on; p.keep(K.reform(env.paras, env.sel.a, env.sel.b, function (f) { return W.changePara(f, set); }), on ? t : "The setting is off again."); }
    if (has("suppress")) {
      p.button(p.row("Paragraph"), "dhyph", "Don\u2019t hyphenate", function () { flag("dh", "Word does not break words in this paragraph."); });
    }
    function lineNos() {   // the numbers in the margin, from the lines that the browser made
      var l = jobs().ln, desk = env.desk, n, d;
      if (!nums) { nums = el("div", "wd-linenos"); nums.setAttribute("aria-hidden", "true"); desk.appendChild(nums); if (typeof ResizeObserver !== "undefined") { new ResizeObserver(lineNos).observe(env.page); } }
      nums.textContent = ""; env.page.classList.toggle("has-nos", !!l && l.m !== "none");
      if (!l || l.m === "none" || !env.page.offsetWidth) { return; }
      n = l.from; d = desk.getBoundingClientRect();
      env.paras.forEach(function (q, i) {
        var node = env.page.childNodes[i], tops = [], g;
        if (!node || q.c || W.readPara(q.f).sl) { return; }
        g = document.createRange(); g.selectNodeContents(node);
        Array.prototype.forEach.call(g.getClientRects(), function (x) { if (x.height && !tops.some(function (y) { return Math.abs(y[0] - x.top) < x.height * 0.6; })) { tops.push([x.top, x.height]); } });
        if (!tops.length) { g = node.getBoundingClientRect(); tops = [[g.top, g.height]]; }
        tops.sort(function (a, b) { return a[0] - b[0]; }).forEach(function (y) { if (n % l.by === 0) { var e = el("span", null, String(n)); e.style.top = y[0] - d.top + desk.scrollTop + y[1] / 2 + "px"; e.style.left = env.page.getBoundingClientRect().left - d.left + 4 + "px"; nums.appendChild(e); } n++; });
      });
    }
    return function () {
      if (env.cfg.slim && !seen && env.page) { seen = true; env.page.classList.add("wd-slim"); }
      if (has("linenos") && env.desk) { lineNos(); }
    };
  });
  function copyStyles(paras, from, keys) { var out = K.copy(paras); keys.forEach(function (k) { if (/^x-/.test(k)) { KIT.own(k); } else if (/^y-/.test(k)) { ownC(k); } out = setStyle(out, k, dup(from[k])); }); return out; }
  X.copyStyles = copyStyles;

  // A style with this name: "type" (Paragraph, Character, Linked), "base" and "next" (names), kn, kl, pb, dh, and the settings of a style_def check
  MORE.checks.style_has = function (c, paras) {
    var k = byName(paras, c.style), d = k && K.styleDef(paras, k), o = d && W.readPara(d.f), q = {}, bad = "", T = { char: "Character", link: "Linked" }, name = function (x) { return W.STYLES[x || "normal"].name; };
    if (!k) { return "has no style " + q2(c.style) + " yet"; }
    Object.keys(c.is).some(function (x) {
      var v = c.is[x];
      if (x === "type") { var t = /^y-/.test(k) ? "Character" : T[d.ty] || "Paragraph"; bad = t === v ? "" : "has the style " + c.style + " as a " + t.toLowerCase() + " style"; }
      else if (x === "base") { bad = name(d.base) === v ? "" : "has the style " + c.style + " based on " + name(d.base); }
      else if (x === "next") { bad = (d.nx ? name(d.nx) : c.style) === v ? "" : "has " + (d.nx ? name(d.nx) : "the same style") + " after a paragraph with " + c.style; }
      else if (/^(kn|kl|pb|dh)$/.test(x)) { bad = !!o[x] === v ? "" : "has the style " + c.style + (v ? " without " : " with ") + { kn: "Keep with next", kl: "Keep lines together", pb: "Page break before", dh: "Don\u2019t hyphenate" }[x]; }
      else { q[x] = v; }
      return !!bad;
    });
    return bad || (Object.keys(q).length && (bad = KIT.bad(d.l, d.f, q)) ? "has a style " + c.style + " that " + bad : "");
  };
  // The first letters of paragraphs with a flag: {"on": [...], "is": {"sl": true}}. "only": no other paragraph has it
  MORE.checks.flags = function (c, paras) {
    var bad = "", names = { sl: "a line number", dh: "hyphenation" };
    paras.forEach(function (p) { var o = W.readPara(p.f), mine = c.on.some(function (w) { return K.loose(p.t).indexOf(K.loose(w)) === 0; }); Object.keys(c.is).forEach(function (k) { if (bad || !p.t.trim()) { return; } if (mine && !!o[k] !== c.is[k]) { bad = "has " + (c.is[k] ? "" : "no ") + names[k] + " for " + q2(p.t); } else if (!mine && c.only && !!o[k] === c.is[k]) { bad = "has " + (c.is[k] ? "no " : "") + names[k] + " for " + q2(p.t); } }); });
    return bad;
  };
  // A table style: "is": {head, bold, band, line}. "used": how many tables have it
  MORE.checks.table_style = function (c, paras, ex) {
    var j = ex.jobs || {}, d = j.ts && j.ts[c.name], n = (j.tson || []).filter(function (x) { return x === c.name; }).length, S = W.SHADES, bad = "";
    if (!d) { return "has no table style " + q2(c.name) + " yet"; }
    Object.keys(c.is || {}).some(function (k) { if (d[k] === c.is[k]) { return false; } bad = "has a table style with " + (k === "head" ? "the fill colour " + S[d.head][0] + " in the header row" : k === "band" ? "the fill colour " + S[d.band][0] + " in the banded rows" : k === "bold" ? (d.bold ? "" : "no ") + "bold text in the header row" : "other borders"); return true; });
    return bad || ("used" in c && n !== c.used ? "has " + many(n, "table") + " with this style" : "");
  };
  MORE.checks.no_style = function (c, paras) { return byName(paras, c.style) ? "also has the style " + c.style : ""; };
  // These words in the paragraph that starts with "at" have this character style
  MORE.checks.part_style = function (c, paras) { var p = paras.filter(function (q) { return K.loose(q.t).indexOf(K.loose(c.at)) === 0; })[0], a = p ? p.t.indexOf(c.words) : -1, k = byName(paras, c.style), ls; if (a < 0) { return "does not have " + q2(c.words); } ls = W.unpack(p).slice(a, a + c.words.length); return k && ls.every(function (l) { return K.readLook(l).cs === k; }) ? "" : "has " + q2(c.words) + " without the style " + c.style; };
  /* ---------- 5. One look for every document (Section 5) ----------
     A letter can have a theme color (tc:a1) and a theme font (tf:h headings, tf:b body), a paragraph or a cell a theme color as its fill (tz:a1). They get their values from the theme: jobs.th {name, c: color set, f: font set}.
     jobs: cset {name: {d2, a1, a2, a3, hl}}, fset {name: {h, b}}, thms {name: {c, f}}, ss {name: {style: {l, f}}}, sset (the style set in use), tpl {f, auto} (the template of this document) */
  LOOKX.tc = /^(d2|a[1-3]|hl)$/; LOOKX.tf = /^[hb]$/; PARAX.tz = /^(d2|a[1-3])$/; CK.push("tc", "tf");
  INIT.push(function () { K.LOOK0.tc = ""; K.LOOK0.tf = ""; });
  var CSETS = X.CSETS = { Office: { d2: "0E2841", a1: "156082", a2: "E97132", a3: "196B24", hl: "467886" }, "Office 2013 - 2022": { d2: "44546A", a1: "4472C4", a2: "ED7D31", a3: "A5A5A5", hl: "0563C1" }, Blue: { d2: "17406D", a1: "0F6FC6", a2: "009DD9", a3: "0BD0D9", hl: "F49100" }, Green: { d2: "455F51", a1: "549E39", a2: "8AB833", a3: "C0CF3A", hl: "6B9F25" } };
  var FSETS = X.FSETS = { Office: { h: "aptos", b: "aptos" }, "Office 2013 - 2022": { h: "calibri", b: "calibri" }, Arial: { h: "arial", b: "arial" }, "Times New Roman-Arial": { h: "times", b: "arial" }, Georgia: { h: "georgia", b: "georgia" } };
  var THMS = { Office: { c: "Office", f: "Office" }, "Office 2013 - 2022": { c: "Office 2013 - 2022", f: "Office 2013 - 2022" } };
  var SLOTS = { d2: "Text/Background - Dark 2", a1: "Accent 1", a2: "Accent 2", a3: "Accent 3", hl: "Hyperlink" };
  var SSETS = X.SSETS = {
    "Default": { title: ["s:28 tf:h", "ls:1 sa:4"], h1: ["s:20 tc:a1 tf:h", "sb:18 sa:4"], h2: ["s:16 tc:a1 tf:h", "sb:8 sa:4"] },
    "Basic (Simple)": { title: ["b s:24 tc:d2 tf:h", "ls:1 sa:6"], h1: ["b s:16 tc:d2 tf:h", "sb:12 sa:2"], h2: ["b s:13 tc:a1 tf:h", "sb:8 sa:2"] },
    "Centred": { title: ["s:26 tc:a1 tf:h", "ls:1 sa:8 al:center"], h1: ["s:18 tc:a1 tf:h", "sb:18 sa:6 al:center"], h2: ["i s:14 tc:a2 tf:h", "sb:10 sa:4 al:center"] },
    "Shaded": { title: ["b s:24 tc:a1 tf:h", "ls:1 sa:8"], h1: ["b s:14 c:white tf:h", "sb:10 sa:6 tz:a1"], h2: ["b s:12 tc:a1 tf:h", "sb:8 sa:4"] } };
  function lum(h) { var v = [0, 2, 4].map(function (k) { var x = parseInt(h.substr(k, 2), 16) / 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; }
  function ratio(h) { return Math.floor(1.05 / (lum(h) + 0.05) * 10) / 10; }   // contrast with white (1.05 / ...), rounded down
  X.ratio = ratio;
  function themeOf(j) { var t = j && j.th || { name: "Office", c: "Office", f: "Office" }; return { name: t.name, cn: t.c, fn: t.f, c: j && j.cset && j.cset[t.c] || CSETS[t.c] || CSETS.Office, f: j && j.fset && j.fset[t.f] || FSETS[t.f] || FSETS.Office }; }
  X.themeOf = themeOf;
  function paint(env) {
    if (!env.page || !(env.jobs && env.jobs.th || env.has && env.has("themes"))) { return; }
    var t = themeOf(env.jobs), s = env.page.style;
    env.page.classList.add("is-theme");
    Object.keys(SLOTS).forEach(function (k) { s.setProperty("--th-" + k, "#" + t.c[k]); });
    ["h", "b"].forEach(function (k) { s.setProperty("--th-" + k, "var(--thf-" + t.f[k] + ")"); });
  }
  var hy5 = MORE.hyphens, pc5 = null;
  MORE.hyphens = function (env, h) { paint(env); return hy5(env, h); };
  INIT.push(function () { pc5 = MORE.paraCss; MORE.paraCss = function (p, i, paras, grid, paged) { var m = /(?:^| )tz:(\w\w)/.exec(p.f || ""), css = pc5(p, i, paras, grid, paged); return m ? css + ";background:var(--th-" + m[1] + ")" + (p.c ? "" : ";padding-left:0.4em;padding-right:0.4em") : css; }; });
  function useSet(paras, set) { var out = paras; Object.keys(set).forEach(function (k) { var d = set[k]; out = setStyle(out, k, Array.isArray(d) ? { l: d[0], f: d[1] } : dup(d)); }); return out; }
  X.useSet = useSet;
  X.setNow = function (paras) { var o = {}; ["title", "h1", "h2"].forEach(function (k) { o[k] = dup(K.styleDef(paras, k)); o[k] = { l: o[k].l, f: o[k].f }; }); return o; };
  X.themeLook = function (l, k, v) { var o = K.readLook(l); if (k === "tc") { delete o.c; o.tc = v; } else { delete o.f; o.tf = v; } return K.writeLook(o); };

  part(function (p) {
    var env = p.env, has = p.has, jobs = p.jobs, r;
    function put(k, name, v) { var o = Object.assign({}, jobs()[k]); o[name] = v; jobs()[k] = o; }
    function now() { return Object.assign({ name: "Office", c: "Office", f: "Office" }, jobs().th); }
    function use(set, t) { jobs().th = Object.assign(now(), set); env.page.textContent = ""; p.did(t); }
    function keys(a, b) { return Object.keys(a).concat(Object.keys(b || {})); }
    if (has("themes")) {
      r = p.row("Design");
      p.menu(r, "themes", "Themes", function () {
        var T = Object.assign({}, THMS, jobs().thms), from = env.cfg.from || {};
        return Object.keys(T).map(function (n) { return { label: n, on: now().name === n, go: function () { use({ name: n, c: T[n].c, f: T[n].f }, "The document has the theme " + n + ". Colours and fonts changed together."); } }; })
          .concat(Object.keys(from).filter(function (n) { return from[n].theme; }).length ? [{ label: "Browse for Themes...", stay: true, go: function () {
            var b = p.box("Choose Theme or Themed Document"), f = b.pick("file", "File", Object.keys(from));
            b.btn("Open", true, function () { var t = from[f.value].theme; if (!t) { b.msg("This file has no theme of its own."); return; } if (t.cset) { put("cset", t.c, t.cset); } if (t.fset) { put("fset", t.f, t.fset); } b.close(); use({ name: t.name, c: t.c, f: t.f }, "The document has the theme from " + f.value + "."); });
            b.btn("Cancel", false, b.close);
          } }] : []).concat([{ label: "Save Current Theme...", stay: true, go: function () {
            p.form("Save Current Theme", [{ k: "name", label: "File name", type: "text", v: "Theme1" }, { k: "ty", label: "Save as type", type: "pick", v: "t", opts: [["t", "Office Theme (*.thmx)"]], disabled: true }], function (v) { var n = v.name.trim().replace(/\.thmx$/, ""); put("thms", n, { c: now().c, f: now().f }); use({ name: n }, "The theme " + n + " is saved. It is in the menu Themes now."); }, { check: function (v) { return v.name.trim() ? "" : "Type a name for the theme."; } });
          } }]);
      });
      p.menu(r, "thcolors", "Colours", function () {
        return keys(CSETS, jobs().cset).map(function (n) { return { label: n, on: now().c === n, go: function () { use({ c: n }, "The colours of the theme are " + n + "."); } }; }).concat([{ label: "Customise Colours...", stay: true, go: function () { colors(""); } }], Object.keys(jobs().cset || {}).map(function (n) { return { label: "Edit " + n + "...", stay: true, go: function () { colors(n); } }; }));
      });
      p.menu(r, "thfonts", "Fonts", function () {
        return keys(FSETS, jobs().fset).map(function (n) { return { label: n, on: now().f === n, go: function () { use({ f: n }, "The fonts of the theme are " + n + "."); } }; }).concat([{ label: "Customise Fonts...", stay: true, go: function () { fonts(""); } }], Object.keys(jobs().fset || {}).map(function (n) { return { label: "Edit " + n + "...", stay: true, go: function () { fonts(n); } }; }));
      });
    }
    function colors(name) {
      var c = name ? jobs().cset[name] : themeOf(jobs()).c, b = p.box(name ? "Edit Theme Colours" : "Create New Theme Colours", "Type the six signs of the colour code (Hex). The page shows the contrast with white: 4.5 or more is good for text."), rows = {};
      function clean(v) { return v.trim().replace(/^#/, "").toUpperCase(); }
      function show(k) { var h = clean(b.get[k].value), ok = /^[0-9A-F]{6}$/.test(h), n = ok && ratio(h); rows[k].style.background = ok ? "#" + h : "transparent"; rows[k].nextSibling.textContent = ok ? "contrast " + n + (n >= 4.5 ? " \u2713 good" : " \u2717 too light") : "not a colour code"; }
      Object.keys(SLOTS).forEach(function (k) {
        var i = b.text(k, SLOTS[k], "#" + c[k]), s = el("span", "wd-th-row"); i.style.width = "7rem"; i.setAttribute("autocapitalize", "characters");
        rows[k] = el("span", "wd-th-sw"); s.appendChild(rows[k]); s.appendChild(el("span", "wd-th-say")); i.parentNode.appendChild(s); i.addEventListener("input", function () { show(k); }); show(k);
      });
      b.text("name", "Name", name || "Custom 1"); if (name) { b.get.name.disabled = true; }
      b.btn("Save", true, function () {
        var o = {}, bad = "", n = b.get.name.value.trim();
        Object.keys(SLOTS).forEach(function (k) { o[k] = clean(b.get[k].value); if (!/^[0-9A-F]{6}$/.test(o[k])) { bad = bad || SLOTS[k] + ": type six signs, 0 to 9 and A to F."; } });
        if (bad || !n) { b.msg(bad || "Type a name for the colours."); return; }
        put("cset", n, o); b.close(); use({ c: n }, "The colour set " + n + " is saved, and the document uses it.");
      });
      b.btn("Cancel", false, b.close);
    }
    function fonts(name) {
      var f = name ? jobs().fset[name] : themeOf(jobs()).f, opts = Object.keys(K.FONTS).map(function (k) { return [k, K.FONTS[k]]; });
      p.form(name ? "Edit Theme Fonts" : "Create New Theme Fonts", [{ k: "h", label: "Heading font", type: "pick", v: f.h, opts: opts }, { k: "b", label: "Body font", type: "pick", v: f.b, opts: opts }, { k: "name", label: "Name", type: "text", v: name || "Custom 1", disabled: !!name }], function (v) { var n = name || v.name.trim(); put("fset", n, { h: v.h, b: v.b }); use({ f: n }, "The font set " + n + " is saved, and the document uses it."); }, { check: function (v) { return v.name.trim() ? "" : "Type a name for the fonts."; } });
    }
    if (has("tlook")) {
      r = p.row("Font");
      var put2 = function (k, v, t) { p.sel(); if (env.sel.a === env.sel.b) { env.say("Select the words first.", true); return; } p.keep(K.withStyles(W.reshape(env.paras, env.sel.a, env.sel.b, function (l) { return k === "c" || k === "f" ? W.changeLook(X.themeLook(l, "t" + (k === "c" ? "c" : "f"), ""), k === "c" ? { c: v } : { f: v }) : X.themeLook(l, k, v); }), env.paras.styles), t); };
      p.menu(r, "tcolor", "Font Colour", function () { return Object.keys(SLOTS).filter(function (k) { return k !== "hl"; }).map(function (k) { return { label: "Theme Colours: " + SLOTS[k], go: function () { put2("tc", k, "The words have the theme colour " + SLOTS[k] + "."); } }; }).concat(["red", "blue", "darkblue"].map(function (k) { return { label: "Standard Colours: " + K.COLOURS[k][0], go: function () { put2("c", k, "The words are " + K.COLOURS[k][0] + ". The theme cannot change this colour."); } }; })); });
      p.menu(r, "tfont", "Font", function () { return [["tf", "h", "Theme Fonts: (Headings)"], ["tf", "b", "Theme Fonts: (Body)"], ["f", "arial", "All Fonts: Arial"], ["f", "georgia", "All Fonts: Georgia"]].map(function (x) { return { label: x[2], go: function () { put2(x[0], x[1], x[0] === "tf" ? "The words follow the theme now." : "The theme cannot change this font."); } }; }); });
    }
    if (has("ssets")) {
      p.menu(p.row("Document Formatting"), "ssets", "Style Set", function () {
        var S = Object.assign({}, SSETS, jobs().ss);
        return Object.keys(S).map(function (n) { return { label: n, on: (jobs().sset || "Default") === n, go: function () { p.keep(useSet(env.paras, S[n])); jobs().sset = n; p.did("The document has the style set " + n + "."); } }; }).concat([{ label: "Save as a New Style Set...", stay: true, go: function () { p.form("Save as a New Style Set", [{ k: "name", label: "File name", type: "text", v: "Style set 1" }], function (v) { var n = v.name.trim(); put("ss", n, X.setNow(env.paras)); jobs().sset = n; p.did("The style set " + n + " is saved. You can use it in every document."); }, { check: function (v) { return v.name.trim() ? "" : "Type a name for the style set."; } }); } }]);
      });
    }
    if (has("attach")) {
      p.button(p.row("Developer"), "attach", "Document Template", function () {
        var from = env.cfg.from, t = jobs().tpl || { f: "Normal.dotm", auto: false }, b = p.box("Templates and Add-ins"), f = b.pick("file", "Document template", ["Normal.dotm"].concat(Object.keys(from).filter(function (n) { return /dotx$/.test(n); })), t.f);
        b.tick("auto", "Automatically update document styles", t.auto);
        b.btn("OK", true, function () {
          var n = f.value, a = b.get.auto.checked, s = from[n] && from[n].styles; b.close();
          if (a && s) { p.keep(copyStyles(env.paras, s, Object.keys(s))); }
          jobs().tpl = { f: n, auto: a }; if (from[n] && from[n].blocks) { jobs().bb = from[n].blocks.reduce(function (l, x) { return X.saveBlock(l, x); }, jobs().bb || []); } if (a && s) { jobs().tplup = n; }
          p.did("This document belongs to " + n + " now." + (a && s ? " Its styles are updated." : s ? " The styles did not change: the box for the update has no tick." : ""));
        });
        b.btn("Cancel", false, b.close);
      });
    }
    return function () { paint(env); };
  });
  // A color set of the learner: "is": {a1: "1F4E79"}, "pass": all these colors have a contrast of 4.5 or more with white
  MORE.checks.color_set = function (c, paras, ex) {
    var d = ex.jobs && ex.jobs.cset && ex.jobs.cset[c.name], bad = "";
    if (!d) { return "has no colour set " + q2(c.name) + " yet"; }
    Object.keys(c.is || {}).some(function (k) { if (d[k] === c.is[k]) { return false; } bad = "has #" + d[k] + " for " + SLOTS[k]; return true; });
    (c.pass || []).forEach(function (k) { if (!bad && ratio(d[k]) < 4.5) { bad = "has a colour that is too light for text: " + SLOTS[k] + ", contrast " + ratio(d[k]); } });
    return bad;
  };
  // The words follow the theme: "tc" and "tf" are the slots they must have
  MORE.checks.themed = function (c, paras) {
    var bad = "";
    paras.forEach(function (p) { if (bad || !c.on.some(function (w) { return K.loose(p.t).indexOf(K.loose(w)) === 0; })) { return; } W.unpack(p).forEach(function (l, i) { var o = K.readLook(l); if (bad || !p.t.charAt(i).trim()) { return; } if (c.tc && (o.c && o.c !== "auto" || (c.tc === "any" ? !o.tc : o.tc !== c.tc))) { bad = "has " + q2(p.t) + " with " + (o.c && o.c !== "auto" ? "the fixed colour " + K.COLOURS[o.c][0] : o.tc ? "the theme colour " + SLOTS[o.tc] : "no theme colour"); } else if (c.tf && (o.f && o.f !== "aptos" || o.tf !== c.tf)) { bad = "has " + q2(p.t) + " with " + (o.f && o.f !== "aptos" ? "the fixed font " + K.FONTS[o.f] : "another theme font"); } }); });
    return bad;
  };
  // A saved style set that was made from one of Word's sets
  MORE.checks.set_like = function (c, paras, ex) { var s = ex.jobs && ex.jobs.ss && ex.jobs.ss[c.name], w = SSETS[c.like], P = function (f) { return JSON.stringify(W.readPara(f)); }, L = function (l) { var o = K.readLook(l); return JSON.stringify(Object.keys(o).sort().map(function (k) { return [k, o[k]]; })); }; return !s ? "has no style set " + q2(c.name) + " yet" : s.h1 && L(s.h1.l) === L(w.h1[0]) && P(s.h1.f) === P(w.h1[1]) ? "" : "has a style set " + c.name + " with other headings"; };
  /* ---------- 6. Building blocks (Section 6) ----------
     jobs.bb: [{n: name, g: gallery, c: category, d: description, s: template, o: how (here, para, page), p: [paragraphs], part: only a part of a paragraph}]. jobs.wm: the words of the watermark. jobs.f3: how many times a name and F3 were used */
  var GALS = ["Quick Parts", "AutoText", "Cover Pages", "Footers", "Headers", "Tables", "Watermarks"], HOWS = { here: "Insert content only", para: "Insert content in its own paragraph", page: "Insert content in its own page" };
  function blockText(b) { return b.p.map(function (q) { return q.t; }).join(" / "); }
  function takeBlock(paras, s) {   // the selection as the content of a block
    var f = K.find(paras, s.a), z = K.find(paras, s.b), part = f.i === z.i && !(f.o === 0 && z.o === paras[z.i].t.length), l = K.copy(paras.slice(f.i, z.i + 1));
    if (part) { setP(l[0], l[0].t.slice(f.o, z.o), W.unpack(l[0]).slice(f.o, z.o)); delete l[0].f; }
    return { p: l.map(function (q) { return JSON.parse(JSON.stringify(q)); }), part: part };
  }
  function putBlock(paras, pos, b, len) {   // the paragraphs with the block at pos. len: so many letters before pos go (the name that was typed). {paras, at}
    var f = K.find(paras, pos), out = K.copy(paras), q = out[f.i], ls = W.unpack(q), from = f.o - (len || 0), add = K.copy(W.startParas({ paras: b.p })), base = 0, k;
    for (k = 0; k < f.i; k++) { base += out[k].t.length + 1; }
    if (len) { setP(q, q.t.slice(0, from) + q.t.slice(f.o), ls.slice(0, from).concat(ls.slice(f.o))); ls = W.unpack(q); }
    if (b.g === "Headers" || b.g === "Footers") { return { paras: W.setPage(K.withStyles(out, paras.styles), function (g) { g[b.g === "Headers" ? "h" : "f"] = [b.p[0].t, "left"]; }), at: base + from }; }
    if (b.g === "Cover Pages") { out.splice.apply(out, [0, 0].concat(add, [K.para("\f")])); return { paras: K.withStyles(out, paras.styles), at: 0 }; }
    if (b.part && b.o !== "para") { setP(q, q.t.slice(0, from) + add[0].t + q.t.slice(from), ls.slice(0, from).concat(W.unpack(add[0]), ls.slice(from))); return { paras: K.withStyles(out, paras.styles), at: base + from + add[0].t.length }; }
    if (b.o === "page") { add = [K.para("\f")].concat(add, [K.para("\f")]); }
    out.splice.apply(out, [q.t.trim() ? f.i + 1 : f.i, q.t.trim() ? 0 : 1].concat(add));
    if (q.t.trim()) { base += q.t.length + 1; }
    return { paras: K.withStyles(out, paras.styles), at: base + add.reduce(function (n, x) { return n + x.t.length + 1; }, -1) };
  }
  X.takeBlock = takeBlock; X.putBlock = putBlock;
  X.block = function (paras, name, from, to, set) {   // for scripts: a block from whole lines (their first words), or from words in one line
    var a = -1, z = -1, at = 0, r;
    paras.forEach(function (q) { if (a < 0 && q.t.indexOf(from) === 0) { a = at; } if (q.t.indexOf(to || from) === 0) { z = at + q.t.length; } at += q.t.length + 1; });
    if (set && set.words) { at = 0; paras.forEach(function (q) { var i = q.t.indexOf(set.words); if (i >= 0) { a = at + i; z = a + set.words.length; } at += q.t.length + 1; }); }
    r = takeBlock(paras, { a: a, b: z });
    return Object.assign({ n: name, g: "Quick Parts", c: "General", d: "", s: "Building Blocks.dotx", o: "here" }, set && set.is, r);
  };
  X.saveBlock = function (list, b) { return (list || []).filter(function (x) { return !(x.n === b.n && x.g === b.g && x.c === b.c); }).concat([b]); };

  part(function (p) {
    var env = p.env, has = p.has, jobs = p.jobs, r, on = false;
    function files() { return ["Building Blocks.dotx", "Normal.dotm"].concat(env.cfg.bbfiles || []); }
    function all() { return jobs().bb || []; }
    function add(b, len) {
      var x;
      p.sel();
      if (b.g === "Watermarks") { jobs().wm = b.p[0].t; p.did("The watermark is behind the text of every page."); return; }
      x = putBlock(env.paras, env.sel.a, b, len); p.keep(x.paras, "Word put in the building block " + b.n + "."); env.sel = { a: x.at, b: x.at }; env.showSel();
    }
    function fields(b) { return [{ k: "n", label: "Name", type: "text", v: b.n }, { k: "g", label: "Gallery", type: "pick", v: b.g, opts: GALS.map(function (g) { return [g, g]; }) }, { k: "c", label: "Category", type: "text", v: b.c }, { k: "d", label: "Description", type: "text", v: b.d }, { k: "s", label: "Save in", type: "pick", v: b.s, opts: files().map(function (g) { return [g, g]; }) }, { k: "o", label: "Options", type: "pick", v: b.o, opts: Object.keys(HOWS).map(function (k) { return [k, HOWS[k]]; }) }]; }
    function ok(v) { return !v.n.trim() ? "Type a name." : !v.c.trim() ? "Type a category. Word's own category is General." : ""; }
    function make(gal) {
      p.sel();
      if (env.sel.a === env.sel.b) { env.say("Select the text first. Then save it as a building block.", true); return; }
      var x = takeBlock(env.paras, env.sel), first = x.p.map(function (q) { return q.t.trim(); }).filter(Boolean)[0] || "";
      p.form("Create New Building Block", fields({ n: first.split(" ").slice(0, 2).join(" "), g: gal, c: "General", d: "", s: gal === "AutoText" ? "Normal.dotm" : files()[0], o: "here" }), function (v) {
        var b = { n: v.n.trim(), g: v.g, c: v.c.trim(), d: v.d.trim(), s: v.s, o: v.o, p: x.p, part: x.part }, n = all().length;
        jobs().bb = X.saveBlock(all(), b);
        p.did(jobs().bb.length === n ? "Word asks: redefine the building block entry? We say Yes. " + b.n + " has the new content." : "The building block " + b.n + " is in the gallery " + b.g + ".");
      }, { check: ok });
    }
    function f3() {   // the letters before the cursor are the name of a block
      p.sel();
      var f = K.find(env.paras, env.sel.a), t = env.paras[f.i].t.slice(0, f.o), b = all().filter(function (x) { return t.length >= x.n.length && t.slice(-x.n.length).toLowerCase() === x.n.toLowerCase() && !/[\p{L}\p{N}]/u.test(t.charAt(t.length - x.n.length - 1)); }).sort(function (x, y) { return y.n.length - x.n.length; })[0];
      if (!b) { env.say("The letters before the cursor are not the name of a building block.", true); return; }
      jobs().f3 = (jobs().f3 || 0) + 1; add(b, b.n.length);
    }
    function organizer() {
      var b = p.box("Building Blocks Organiser"), list = b.pick("bb", "Building blocks (name, gallery, category, template)", [], undefined, 8), see = b.add(el("p", "wd-bb-see")), sure = "";
      function show() { var x = all()[+list.value]; see.textContent = x ? "Preview: " + blockText(x) + (x.d ? " (" + x.d + ")" : "") : ""; sure = ""; b.msg(""); }
      function fill(n) { var l = all().map(function (x, k) { return [String(k), [x.n, x.g, x.c, x.s].join("  |  ")]; }).sort(function (x, y) { return x[1].toLowerCase() < y[1].toLowerCase() ? -1 : 1; }); b.fill(list, l, n === undefined ? l[0] && l[0][0] : String(n)); show(); }
      function now() { var x = all()[+list.value]; if (!x || list.selectedIndex < 0) { b.msg("Choose a building block."); return null; } return x; }
      list.addEventListener("change", show); fill();
      b.btn("Insert", false, function () { var x = now(); if (x) { b.close(); add(x); } });
      b.btn("Edit Properties...", false, function () {
        var x = now(), k = +list.value;
        if (!x) { return; }
        b.close();
        p.form("Modify Building Block", fields(x), function (v) { var l = all().slice(); l[k] = Object.assign({}, x, { n: v.n.trim(), g: v.g, c: v.c.trim(), d: v.d.trim(), s: v.s, o: v.o }); jobs().bb = l; p.did("The building block " + v.n.trim() + " has new properties. Its content is the same."); }, { check: ok });
      });
      b.btn("Delete", false, function () { var x = now(), k = +list.value; if (!x) { return; } if (sure !== x.n) { sure = x.n; b.msg("Are you sure you want to delete " + x.n + "? Click Delete again. The text on the page stays."); return; } jobs().bb = all().filter(function (y, i) { return i !== k; }); p.env.changed(); fill(); b.msg(x.n + " is deleted."); });
      b.btn("Close", true, b.close);
    }
    if (has("bblocks")) {
      r = p.row("Insert");
      p.menu(r, "qparts", "Quick Parts", function () {
        return all().filter(function (b) { return b.g === "Quick Parts"; }).map(function (b) { return { label: b.n + " (" + b.c + ")", go: function () { add(b); } }; }).concat(all().filter(function (b) { return b.g === "AutoText"; }).map(function (b) { return { label: "AutoText: " + b.n, go: function () { add(b); } }; }), [
          { label: "Save Selection to AutoText Gallery...", stay: true, go: function () { make("AutoText"); } }, { label: "Building Blocks Organiser...", stay: true, go: organizer }, { label: "Save Selection to Quick Part Gallery...", stay: true, go: function () { make("Quick Parts"); } }]);
      });
      p.button(r, "f3", "F3", f3);
    }
    if (has("galleries")) {
      r = p.row("Pages, Header and Footer");
      [["bbhead", "Header", "Headers"], ["bbcover", "Cover Page", "Cover Pages"], ["bbmark", "Watermark", "Watermarks"]].forEach(function (g) {
        p.menu(r, g[0], g[1], function () { return all().filter(function (b) { return b.g === g[2]; }).map(function (b) { return { label: b.n + " (" + b.c + ")", go: function () { add(b); } }; }).concat(g[2] === "Watermarks" ? [{ label: "Remove Watermark", go: function () { delete jobs().wm; p.did("There is no watermark."); } }] : [], [{ label: "Save Selection to " + g[1] + " Gallery...", stay: true, go: function () { make(g[2]); } }]); });
      });
    }
    return function () {
      if (has("bblocks") && !on && env.page) { on = true; env.page.addEventListener("keydown", function (e) { if (e.key === "F3" && !e.altKey) { e.preventDefault(); f3(); } else if (e.key === "F3") { e.preventDefault(); make("Quick Parts"); } }); }
      if (has("galleries")) { env.root.classList.toggle("has-wm", !!jobs().wm); env.root.style.setProperty("--wd-wm", '"' + String(jobs().wm || "").replace(/["\\]/g, "") + '"'); }
    };
  });
  // A building block with this name: "is": {g, c, s, o, d}, "says": texts that it must have, "lacks": texts that it must not have, "gone": it is deleted
  MORE.checks.block = function (c, paras, ex) {
    var b = (ex.jobs && ex.jobs.bb || []).filter(function (x) { return x.n.toLowerCase() === c.name.toLowerCase(); }), x = b[0], bad = "", N = { g: "in the gallery", c: "in the category", s: "saved in", o: "with the option", d: "with the description" }, t;
    if (c.gone) { return x ? "still has the building block " + q2(c.name) : ""; }
    if (!x) { return "has no building block " + q2(c.name) + " yet"; }
    if (b.length > 1) { return "has two building blocks with the name " + q2(c.name); }
    Object.keys(c.is || {}).some(function (k) { if (x[k] === c.is[k]) { return false; } bad = "has " + x.n + " " + N[k] + " " + (k === "o" ? q2(HOWS[x.o]) : x[k] || "(empty)"); return true; });
    if (bad) { return bad; }
    t = blockText(x); (c.says || []).some(function (w) { if (t.indexOf(w) >= 0) { return false; } bad = "has " + x.n + " without " + q2(w); return true; });
    (c.lacks || []).some(function (w) { if (bad || t.indexOf(w) < 0) { return false; } bad = "has " + x.n + " with " + q2(w); return true; });
    return bad;
  };
  // The header ("on": "h") or footer ("f") of the pages
  MORE.checks.page_head = function (c, paras) { var t = W.setupOf(paras)[c.on || "h"][0].trim(); return t === c.is ? "" : t ? "has " + q2(t) + " in the " + (c.on === "f" ? "footer" : "header") : "has nothing in the " + (c.on === "f" ? "footer" : "header"); };
  /* ---------- 7. Captions, figures and an index (Section 7) ----------
     A caption is a paragraph with the style Caption and cp:Label. A line of a table of figures has tg:Label, a line of the index ix:1 or ix:2 (a subentry). A space in a label is written _.
     An index entry is a field in the text: {XE "bats:brown"}, {XE "dog" \t "See pets"} or {XE "lift" \r "LiftPart"}, with the look xe (Word shows it only with the paragraph marks).
     jobs: labels [own labels], num {Label: {ch: true, sep: "-"}}, ix {cols, right} */
  PARAX.cp = PARAX.tg = /^[^\s:]+$/; PARAX.ix = /^[12]$/; LOOKF.push("xe");
  var SEPS = { "-": "- (hyphen)", ".": ". (period)", ":": ": (colon)", "\u2013": "\u2013 (en dash)" };
  function key7(l) { return l.replace(/ /g, "_"); }
  function cpOf(p) { if (!p.t.trim()) { return ""; } var m = /(?:^| )cp:(\S+)/.exec(p.f || ""); return m ? m[1].replace(/_/g, " ") : ""; }
  function paraWord(p, k) { var m = new RegExp("(?:^| )" + k + ":(\\S+)").exec(p.f || ""); return m ? m[1] : ""; }
  function chapterAt(paras, i) { var no = MORE.headNos(paras), k; for (k = i; k >= 0; k--) { if (/(^| )st:h1( |$)/.test(paras[k].f || "")) { return { at: k, n: no[k] }; } } return { at: -1, n: "" }; }
  function capNos(paras, num) {   // the number that every caption must have
    var seen = {};
    return paras.map(function (p, i) { var l = cpOf(p), s = num && num[l], c; if (!l) { return ""; } c = s && s.ch ? chapterAt(paras, i) : null; var k = l + (c ? "|" + c.at : ""); seen[k] = (seen[k] || 0) + 1; return (c ? (c.n || "0") + s.sep : "") + seen[k]; });
  }
  function capSplit(p) { var l = cpOf(p), m = new RegExp("^" + l.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + " ([0-9][0-9.:\\-\\u2013]*[0-9]|[0-9])").exec(p.t); return m ? { l: l, no: m[1], rest: p.t.slice(m[0].length) } : null; }
  function renumber(paras, num) {
    var no = capNos(paras, num), out = K.copy(paras);
    out.forEach(function (p, i) { var s = no[i] && capSplit(p), a, ls; if (!s || s.no === no[i]) { return; } a = s.l.length + 1; ls = W.unpack(p); setP(p, p.t.slice(0, a) + no[i] + s.rest, ls.slice(0, a).concat(no[i].split("").map(function () { return ls[a]; }), ls.slice(a + s.no.length))); });
    return K.withStyles(out, paras.styles);
  }
  function addCap(paras, i, o, num) {   // a caption for the thing at paragraph i. o: {l, t, above}
    var d = K.styleDef(paras, "caption"), out = K.copy(paras), t = out[i].c ? K.tableAt(paras, i) : null, at = t ? (o.above ? t.at : t.at + t.n) : o.above ? i : i + 1, words = o.t.trim();
    out.splice(at, 0, K.para({ t: o.l + " 0" + (words ? (/^[.:,)]/.test(words) ? "" : " ") + words : ""), look: d.l, f: "st:caption " + d.f + (o.above ? " kn" : "") + " cp:" + key7(o.l) }));
    return renumber(K.withStyles(out, paras.styles), num);
  }
  X.renumber = renumber; X.addCap = addCap;
  function pageOf(paras) { var o = W.pagesOf(paras).of; return function (i) { return MORE.pageLabel ? MORE.pageLabel(paras, o[i]) : o[i] + 1; }; }
  function groupAt(paras, k, v) { var at = -1, n = 0; paras.forEach(function (p, i) { if (paraWord(p, k) && (!v || paraWord(p, k) === v) && (at < 0 || i === at + n)) { if (at < 0) { at = i; } n++; } }); return at < 0 ? null : { at: at, n: n }; }
  function tofRows(paras, l) { var pg = pageOf(paras), out = []; paras.forEach(function (p, i) { if (cpOf(p) === l) { out.push([p.t, pg(i)]); } }); return out; }
  function putTof(paras, at, n, l) {   // the table of figures for one label, in place of n paragraphs
    var out = K.copy(paras), rows = tofRows(paras, l), f = "sa:4 tg:" + key7(l), line = function (r) { return K.para({ t: r[0] + "\t" + r[1], f: f }); };
    out.splice.apply(out, [at, n].concat(rows.length ? rows.map(line) : [K.para({ t: "No table of figures entries found.", f: f })]));
    if (!out[at + Math.max(1, rows.length)]) { out.push(K.para("")); }
    out = K.withStyles(out, paras.styles);
    tofRows(out, l).forEach(function (r, k) { out[at + k].t = r[0] + "\t" + r[1]; });
    return out;
  }
  function tofPages(paras, l) { var g = groupAt(paras, "tg", key7(l)), out = K.copy(paras), rows = tofRows(paras, l), k; for (k = 0; k < g.n; k++) { var q = out[g.at + k], t = q.t.split("\t")[0], r = rows.filter(function (x) { return x[0] === t; })[0]; if (r) { setP(q, t + "\t" + r[1], []); } } return K.withStyles(out, paras.styles); }
  X.tofHere = function (paras, i, l) { var g = groupAt(paras, "tg", key7(l)); return g ? putTof(paras, g.at, g.n, l) : putTof(paras, paras[i].t.trim() ? i + 1 : i, paras[i].t.trim() ? 0 : 1, l); };
  /* Index entries */
  function xesOf(paras) {
    var out = [], base = 0;
    paras.forEach(function (p, i) { var re = /\{ *XE +["\u201c]([^"\u201d]*)["\u201d]((?: *\\[trbi](?: *["\u201c][^"\u201d]*["\u201d])?)*) *\}/gi, m; while ((m = re.exec(p.t))) { var s = m[1].split(":"), t = /\\t *["\u201c]([^"\u201d]*)/.exec(m[2]), r = /\\r *["\u201c]([^"\u201d]*)/.exec(m[2]); out.push({ i: i, a: base + m.index, b: base + m.index + m[0].length, main: s[0].trim(), sub: (s[1] || "").trim(), see: t ? t[1] : "", range: r ? r[1] : "" }); } base += p.t.length + 1; });
    return out;
  }
  X.xesOf = xesOf;
  function code7(e) { return '{XE "' + e.main + (e.sub ? ":" + e.sub : "") + '"' + (e.see ? ' \\t "' + e.see + '"' : e.range ? ' \\r "' + e.range + '"' : "") + "}"; }
  function putXe(paras, pos, e) { var f = K.find(paras, pos), out = K.copy(paras), q = out[f.i], ls = W.unpack(q), t = code7(e), near = ls[Math.max(0, f.o - 1)] || ""; setP(q, q.t.slice(0, f.o) + t + q.t.slice(f.o), ls.slice(0, f.o).concat(t.split("").map(function () { return K.writeLook(Object.assign(K.readLook(near), { xe: true })); }), ls.slice(f.o))); return K.withStyles(out, paras.styles); }
  function markAll(paras, words, e) {   // after the first place in every paragraph, with the same capital letters. {paras, n}
    var spots = [], base = 0;
    paras.forEach(function (p) { var t = p.t.replace(/\{ *XE[^}]*\}/g, function (x) { return new Array(x.length + 1).join("\u0001"); }), re = new RegExp("(^|[^\\p{L}\\p{N}])(" + words.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")(?![\\p{L}\\p{N}])", "u"), m = paraWord(p, "tg") || paraWord(p, "ix") ? null : re.exec(t); if (m) { spots.push(base + m.index + m[0].length); } base += p.t.length + 1; });
    spots.reverse().forEach(function (s) { paras = putXe(paras, s, e); });
    return { paras: paras, n: spots.length };
  }
  X.putXe = putXe; X.markAll = markAll;
  X.markIn = function (paras, line, words, e) { var base = 0, pos = -1; paras.forEach(function (p) { var i = p.t.indexOf(words); if (pos < 0 && p.t.indexOf(line) === 0 && i >= 0) { pos = base + i + words.length; } base += p.t.length + 1; }); if (pos < 0) { throw new Error("no " + words + " in " + line); } return putXe(paras, pos, e); };
  function indexRows(paras) {   // [[level, words, pages or See]]
    var pg = pageOf(paras), of = {}, out = [], up = function (a, b) { return a.toLowerCase() < b.toLowerCase() ? -1 : 1; };
    xesOf(paras).forEach(function (e) {
      var o = of[e.main] = of[e.main] || { p: [], see: [], sub: {} }, x = e.sub ? (o.sub[e.sub] = o.sub[e.sub] || { p: [], see: [] }) : o, from = pg(e.i), to = from, base = 0, is = [];
      if (e.see) { x.see.push(e.see); return; }
      if (e.range) { paras.forEach(function (p, i) { if (W.unpack(p).some(function (l) { return K.readLook(l).bm === e.range; })) { is.push(i); } base++; }); if (is.length) { from = pg(is[0]); to = pg(is[is.length - 1]); } }
      x.p.push([from, from === to ? String(from) : from + "\u2013" + to]);
    });
    function say(x) { var s = []; x.p.sort(function (a, b) { return a[0] - b[0]; }).forEach(function (y) { if (s.indexOf(y[1]) < 0) { s.push(y[1]); } }); return s.concat(x.see).join(", "); }
    Object.keys(of).sort(up).forEach(function (k) { out.push([1, k, say(of[k])]); Object.keys(of[k].sub).sort(up).forEach(function (s) { out.push([2, s, say(of[k].sub[s])]); }); });
    return out;
  }
  X.indexRows = indexRows;
  function putIndex(paras, at, n, set) {
    var make = function (rows) { return rows.length ? rows.map(function (r) { return K.para({ t: r[1] + (r[2] ? (set.right ? "\t" : ", ") + r[2] : ""), f: "sa:0 ix:" + r[0] + (r[0] === 2 ? " in:0.5" : "") }); }) : [K.para({ t: "No index entries found.", f: "sa:0 ix:1" })]; }, out = K.copy(paras), rows = make(indexRows(paras));
    out.splice.apply(out, [at, n].concat(rows)); if (!out[at + rows.length]) { out.push(K.para("")); }
    out = K.withStyles(out, paras.styles); make(indexRows(out)).forEach(function (r, k) { out[at + k] = r; });
    return K.withStyles(out, paras.styles);
  }
  X.indexHere = function (paras, i, set) { var g = groupAt(paras, "ix"); return g ? putIndex(paras, g.at, g.n, set) : putIndex(paras, paras[i].t.trim() ? i + 1 : i, paras[i].t.trim() ? 0 : 1, set); };
  var dot0 = MORE.dotted;
  MORE.dotted = function (p) { return /(^| )(tg|ix):/.test(p.f || "") || !!dot0 && dot0(p); };
  X.capList = function (paras, l) { return paras.filter(function (p) { return cpOf(p) === l; }).map(function (p) { return p.t; }); };

  part(function (p) {
    var env = p.env, has = p.has, jobs = p.jobs, r, shown = false;
    function labels() { return ["Equation", "Figure", "Table"].concat(jobs().labels || []); }
    function here() { p.sel(); return K.find(env.paras, env.sel.a).i; }
    function refs() { return r = r || p.row("References"); }
    if (has("captions")) {
      p.button(refs(), "cap7", "Insert Caption", function () {
        var i = here(), last = jobs().lastcap || "Figure", b = p.box("Caption"), see = b.add(el("p", "wd-bb-see")), show = function () { var l = b.get.l.value, q = addCap(env.paras, i, { l: l, t: b.get.t.value, above: b.get.pos.value === "above" }, jobs().num), old = X.capList(env.paras, l), now = X.capList(q, l); see.textContent = now.filter(function (t, k) { return t !== old[k]; })[0] || now[now.length - 1]; };
        b.pick("l", "Label", labels(), last); b.text("t", "Caption (after the label and number)", ""); b.pick("pos", "Position", [["below", "Below selected item"], ["above", "Above selected item"]], last === "Table" ? "above" : "below");
        ["l", "t", "pos"].forEach(function (k) { b.get[k].addEventListener("input", show); b.get[k].addEventListener("change", show); }); show();
        b.btn("OK", true, function () { var l = b.get.l.value, o = { l: l, t: b.get.t.value, above: b.get.pos.value === "above" }; b.close(); jobs().lastcap = l; p.keep(addCap(env.paras, i, o, jobs().num), "The caption is " + (o.above ? "above" : "below") + " the item, and all captions with this label have the right number."); });
        b.btn("New Label...", false, function () { b.close(); p.form("New Label", [{ k: "n", label: "Label", type: "text", v: "" }], function (v) { jobs().labels = (jobs().labels || []).concat([v.n.trim()]); jobs().lastcap = v.n.trim(); p.did("The label " + v.n.trim() + " is in the list. Click Insert Caption again."); }, { check: function (v) { return !v.n.trim() ? "Type the label." : /[:|]/.test(v.n) ? "Use letters and spaces only." : labels().indexOf(v.n.trim()) >= 0 ? "This label is in the list already." : ""; } }); });
        b.btn("Numbering...", false, function () {
          var l = b.get.l.value, s = jobs().num && jobs().num[l] || { ch: false, sep: "-" }; b.close();
          p.form("Caption Numbering: " + l, [{ k: "ch", label: "Include chapter number", type: "tick", v: s.ch }, { k: "h", label: "Chapter starts with style", type: "pick", v: "h1", opts: [["h1", "Heading 1"]] }, { k: "sep", label: "Use separator", type: "pick", v: s.sep, opts: Object.keys(SEPS).map(function (k) { return [k, SEPS[k]]; }) }], function (v) {
            var n = Object.assign({}, jobs().num), any = MORE.headNos(env.paras).some(Boolean);
            n[l] = { ch: v.ch, sep: v.sep }; jobs().num = n; p.keep(renumber(env.paras, n));
            p.did(v.ch && !any ? "There are no numbered headings yet, so the chapter number is 0. Number the headings with Multilevel List, and then update the fields." : "The captions with the label " + l + " have the new numbers.", v.ch && !any);
          });
        });
        b.btn("Cancel", false, b.close);
        b.get.t.focus({ preventScroll: true });
      });
      p.button(refs(), "upd7", "Update Fields (F9)", function () { p.keep(renumber(env.paras, jobs().num), "Word counted the captions again. (In Word: Ctrl + A, then F9.)"); });
    }
    if (has("tof")) {
      p.button(refs(), "tof", "Insert Table of Figures", function () {
        var i = here();
        p.form("Table of Figures", [{ k: "num", label: "Show page numbers", type: "tick", v: true, disabled: true }, { k: "lead", label: "Tab leader", type: "pick", v: "d", opts: [["d", "......."]], disabled: true }, { k: "l", label: "Caption label", type: "pick", v: "Figure", opts: labels().map(function (x) { return [x, x]; }) }], function (v) { p.keep(X.tofHere(env.paras, i, v.l), "The list shows every caption with the label " + v.l + "."); });
      });
      p.menu(refs(), "utof", "Update Table", function () {
        var l = {}; env.paras.forEach(function (q) { var x = paraWord(q, "tg"); if (x) { l[x.replace(/_/g, " ")] = 1; } });
        var ks = Object.keys(l); if (!ks.length) { return [{ label: "(There is no table of figures yet)", go: function () { env.say("Insert a table of figures first.", true); } }]; }
        return [{ label: "Update page numbers only", go: function () { var q = env.paras; ks.forEach(function (x) { q = tofPages(q, x); }); p.keep(q, "Only the page numbers are new."); } }, { label: "Update entire table", go: function () { var q = env.paras; ks.forEach(function (x) { q = X.tofHere(q, 0, x); }); p.keep(q, "The list is made again: new words and new page numbers."); } }];
      });
    }
    if (has("index")) {
      p.button(refs(), "xe", "Mark Entry", function () {
        p.sel();
        var s = { a: env.sel.a, b: env.sel.b }, f = K.find(env.paras, s.a), z = K.find(env.paras, s.b), words = f.i === z.i ? env.paras[f.i].t.slice(f.o, z.o).trim() : "", bms = [], b = p.box("Mark Index Entry"), go = function (all) {
          var e = { main: b.get.m.value.trim(), sub: b.get.s.value.trim(), see: b.get.o.value === "see" ? b.get.see.value.trim() : "", range: b.get.o.value === "range" ? b.get.bm.value : "" }, x;
          if (!e.main) { b.msg("Type the main entry."); return; }
          if (/["{}]/.test(e.main + e.sub + e.see)) { b.msg("Please do not use quotation marks or { } in an entry."); return; }
          if (b.get.o.value === "range" && !e.range) { b.msg("Choose a bookmark for the page range."); return; }
          if (all && !words) { b.msg("Select the word on the page before you open this box. Then Mark All can look for it."); return; }
          x = all ? markAll(env.paras, words, e) : { paras: putXe(env.paras, s.b, e), n: 1 };
          b.close(); p.keep(x.paras, all ? "Word marked " + many(x.n, "paragraph") + " with " + q2(words) + "." : "The entry is marked."); pilcrow(true);
        };
        env.paras.forEach(function (q) { W.unpack(q).forEach(function (l) { var v = K.readLook(l).bm; if (v && bms.indexOf(v) < 0) { bms.push(v); } }); });
        b.text("m", "Main entry", words); b.text("s", "Subentry", ""); b.pick("o", "Options", [["page", "Current page"], ["see", "Cross-reference"], ["range", "Page range"]], "page"); b.text("see", "Cross-reference", "See "); b.pick("bm", "Bookmark", [""].concat(bms), "");
        function opts() { b.get.see.parentNode.hidden = b.get.o.value !== "see"; b.get.bm.parentNode.hidden = b.get.o.value !== "range"; }
        b.get.o.addEventListener("change", opts); opts();
        b.btn("Mark", true, function () { go(false); }); b.btn("Mark All", false, function () { go(true); }); b.btn("Close", false, b.close);
      });
      p.button(refs(), "index", "Insert Index", function () {
        var i = here(), x = jobs().ix || { cols: 2, right: false };
        p.form("Index", [{ k: "right", label: "Right align page numbers", type: "tick", v: x.right }, { k: "cols", label: "Columns", type: "num", v: x.cols, min: 1, max: 4, step: 1 }], function (v) { jobs().ix = { cols: Math.round(v.cols), right: v.right }; p.keep(X.indexHere(env.paras, i, jobs().ix), "The index is on the page. Our page shows it in one column."); });
      });
      p.button(refs(), "uix", "Update Index", function () { if (!groupAt(env.paras, "ix")) { env.say("Insert an index first.", true); return; } p.keep(X.indexHere(env.paras, 0, jobs().ix || {}), "The index is made again from the entries in the text."); });
    }
    function pilcrow(on) { if (env.page) { shown = on; env.page.classList.toggle("has-xe", on); } if (p.B.pil && p.B.pil.setAttribute) { p.B.pil.setAttribute("aria-pressed", String(on)); } }
    if (has("index")) { p.button(p.row("Paragraph"), "pil", "Show/Hide \u00b6 entries", function () { pilcrow(!shown); env.say(shown ? "You see the index entries in the text." : "The index entries are hidden. They are still there."); }); pilcrow(env.cfg.showxe !== false); }
    return function () { if (has("index") && env.page) { env.page.classList.toggle("has-xe", shown); } };
  });
  // The captions with one label: "is": their full texts, in order
  MORE.checks.captions = function (c, paras) { var got = X.capList(paras, c.cap), k; if (!got.length) { return "has no caption with the label " + c.cap; } for (k = 0; k < Math.max(got.length, c.is.length); k++) { if (got[k] !== c.is[k]) { return got[k] === undefined ? "has no caption " + q2(c.is[k]) : c.is[k] === undefined ? "has a caption too many: " + q2(got[k]) : "says " + q2(got[k]) + " in caption " + (k + 1) + " with the label " + c.cap; } } return ""; };
  // Where the captions stand: "above" or "below" a table or picture
  MORE.checks.cap_place = function (c, paras) { var bad = ""; paras.forEach(function (p, i) { if (bad || cpOf(p) !== c.cap) { return; } var q = paras[i + (c.is === "above" ? 1 : -1)]; if (!q || !(q.c || q.t.indexOf("\ufffc") >= 0)) { bad = "has the caption " + q2(p.t) + " in another place"; } }); return bad; };
  // The table of figures for a label is there and up to date
  MORE.checks.tof_ok = function (c, paras) {
    var g = groupAt(paras, "tg", key7(c.cap)), rows, got, bad;
    if (!g) { return "has no list for the label " + c.cap; }
    rows = tofRows(paras, c.cap); got = paras.slice(g.at, g.at + g.n).map(function (p) { return p.t.split("\t"); });
    bad = got.filter(function (x) { return !rows.some(function (y) { return y[0] === x[0]; }); })[0]; if (bad) { return "still says " + q2(bad[0]) + " in the list"; }
    bad = rows.filter(function (y) { return !got.some(function (x) { return y[0] === x[0]; }); })[0]; if (bad) { return "has a list without " + q2(bad[0]); }
    bad = got.filter(function (x, k) { return x[0] !== rows[k][0] || x[1] !== String(rows[k][1]); })[0]; return bad ? "has the wrong page or place for " + q2(bad[0]) + " in the list" : "";
  };
  // Index entries: "has": [{main, sub, see, range, n: how many}], "lacks": [main or main:sub]
  MORE.checks.entries = function (c, paras) {
    var l = xesOf(paras), bad = "", nm = function (e) { return q2(e.main + (e.sub ? ":" + e.sub : "") + (e.see ? " (" + e.see + ")" : "") + (e.range ? " with the page range " + e.range : "")); };
    (c.has || []).some(function (h) { var n = l.filter(function (e) { return e.main === h.main && e.sub === (h.sub || "") && e.see === (h.see || "") && e.range === (h.range || ""); }).length; if (!n) { bad = "has no entry " + nm(h); } else if (h.n && n !== h.n) { bad = "has the entry " + nm(h) + " " + many(n, "time"); } return !!bad; });
    (c.lacks || []).some(function (w) { if (!bad && l.some(function (e) { return e.main + (e.sub ? ":" + e.sub : "") === w; })) { bad = "still has the entry " + q2(w); } return !!bad; });
    return bad;
  };
  // The index is there and up to date. "cols", "right": its settings
  MORE.checks.index_ok = function (c, paras, ex) {
    var g = groupAt(paras, "ix"), set = ex.jobs && ex.jobs.ix || {}, now, k, a, b;
    if (!g) { return "has no index"; }
    if ("cols" in c && set.cols !== c.cols) { return "has an index with " + many(set.cols, "column"); }
    if ("right" in c && !!set.right !== c.right) { return "has an index " + (set.right ? "with" : "without") + " right-aligned page numbers"; }
    now = X.indexHere(paras, 0, set); k = groupAt(now, "ix"); a = paras.slice(g.at, g.at + g.n).map(function (p) { return p.t; }); b = now.slice(k.at, k.at + k.n).map(function (p) { return p.t; });
    for (k = 0; k < Math.max(a.length, b.length); k++) { if (a[k] !== b[k]) { return "has an old index: it does not match the entries in the text"; } }
    return "";
  };
  MORE.checks.heading_nos = function (c, paras) { var no = MORE.headNos(paras), bad = ""; paras.forEach(function (p, i) { if (!bad && /(^| )st:h1( |$)/.test(p.f || "") && p.t.trim() && !no[i]) { bad = "has no number at " + q2(p.t); } }); return bad; };
  MORE.checks.no_tof = function (c, paras) { return groupAt(paras, "tg", key7(c.cap)) ? "also has a list for the label " + c.cap : ""; };
  /* ---------- 8. Sources and bibliography (Section 8) ----------
     A citation is text with the look ct:Tag/pages/flags (flags: a = no author, y = no year). A line of the bibliography has bi:1.
     jobs: refs {tag: {k: book, web or report, au: "Varga, Ilona; Moss, Tom", corp, ti, y, city, pub, site, url, ph: a placeholder}} is the Current List, master (the same, for this computer), cst: apa or mla. The page writes APA (6th edition) and MLA (7th edition) as Word does */
  LOOKX.ct = /^[^\s:]+$/; PARAX.bi = /^1$/;
  var KINDS8 = { book: "Book", web: "Web site", report: "Report" }, CST = X.CST = { apa: "APA (Sixth Edition)", mla: "MLA (Seventh Edition)" };
  var F8 = { au: "Author (Last, First; Last, First)", corp: "Corporate author", ti: "Title", site: "Name of Web Site", y: "Year", city: "City", pub: "Publisher", url: "URL" }, SHOW8 = { book: ["au", "corp", "ti", "y", "city", "pub"], report: ["au", "corp", "ti", "y", "city", "pub"], web: ["au", "corp", "ti", "site", "y", "url"] };
  function people8(s) { return (s.au || "").split(";").map(function (x) { var a = x.split(","); return a.length === 1 && / /.test(x.trim()) ? { l: x.trim().split(" ").pop(), f: x.trim().split(" ").slice(0, -1).join(" ") } : { l: a[0].trim(), f: (a[1] || "").trim() }; }).filter(function (x) { return x.l; }); }
  function names8(s, st) {   // the name in a citation
    var p = people8(s), l = p.map(function (x) { return x.l; }), and = st === "apa" ? " & " : " and ";
    if (s.corp) { return s.corp; } if (!l.length) { return s.ti || "?"; }
    return l.length === 1 ? l[0] : l.length === 2 ? l[0] + and + l[1] : st === "apa" ? l.slice(0, -1).join(", ") + ", & " + l[l.length - 1] : l.slice(0, -1).join(", ") + " and " + l[l.length - 1];
  }
  function citeText(j, ct) {
    var c = ct.split("/"), s = (j.refs || {})[c[0]], st = j.cst || "apa", pg = (c[1] || "").replace(/_/g, " "), fl = c[2] || "", out;
    if (!s || s.ph) { return "(" + c[0] + ")"; }
    if (st === "mla") { return "(" + [fl.indexOf("a") >= 0 ? "" : names8(s, st), pg].filter(Boolean).join(" ") + ")"; }
    out = [fl.indexOf("a") >= 0 ? "" : names8(s, st), fl.indexOf("y") >= 0 ? "" : s.y || "n.d.", pg ? (/[-,\u2013]/.test(pg) ? "pp. " : "p. ") + pg : ""];
    return "(" + out.filter(Boolean).join(", ") + ")";
  }
  X.citeText = citeText;
  function bibBits(s, st) {   // the parts of a line in the bibliography: [text, italic]
    var p = people8(s), who, ini = function (f) { return f.split(/[ .]+/).filter(Boolean).map(function (x) { return x.charAt(0) + "."; }).join(" "); }, dot = function (t) { return /[.?!]$/.test(t) ? t : t + "."; };
    if (st === "apa") {
      who = s.corp || p.map(function (x) { return x.l + (x.f ? ", " + ini(x.f) : ""); }).reduce(function (a, x, k, l) { return a + (k ? k === l.length - 1 ? ", & " : ", " : "") + x; }, "");
      return [[(who ? dot(who) + " " : "") + "(" + (s.y || "n.d.") + "). "], [s.ti, true], [". " + (s.k === "web" ? "Retrieved from " + [s.site, s.url].filter(Boolean).join(": ") : dot([s.city, s.pub].filter(Boolean).join(": ")))]];
    }
    who = s.corp || p.map(function (x, k) { return k ? [x.f, x.l].filter(Boolean).join(" ") : [x.l, x.f].filter(Boolean).join(", "); }).reduce(function (a, x, k, l) { return a + (k ? k === l.length - 1 ? " and " : ", " : "") + x; }, "");
    return s.k === "web" ? [[(who ? dot(who) + " " : "")], [s.ti, true], [". " + [s.y, s.site].filter(Boolean).join(". ") + ". <" + (s.url || "") + ">."]] : [[(who ? dot(who) + " " : "")], [s.ti, true], [". " + [[s.city, s.pub].filter(Boolean).join(": "), s.y].filter(Boolean).join(", ") + "."]];
  }
  function bibLines(j) { var l = Object.keys(j.refs || {}).filter(function (t) { return !j.refs[t].ph; }).map(function (t) { return bibBits(j.refs[t], j.cst || "apa"); }), t = function (b) { return b.map(function (x) { return x[0]; }).join(""); }; return l.sort(function (a, b) { return t(a).toLowerCase() < t(b).toLowerCase() ? -1 : 1; }); }
  X.bibText = function (j) { return bibLines(j).map(function (b) { return b.map(function (x) { return x[0]; }).join(""); }); };
  function bibParas(j) { var l = bibLines(j); return l.length ? l.map(function (b) { var t = b.map(function (x) { return x[0]; }).join(""), ls = []; b.forEach(function (x) { for (var k = 0; k < x[0].length; k++) { ls.push(x[1] ? "i" : ""); } }); return setP(K.para({ t: t, f: "hg:1.27 sa:6 bi:1" }), t, ls); }) : [K.para({ t: "There are no sources in the current document.", f: "bi:1" })]; }
  function recite(paras, j) {   // every citation says what the sources and the style say now. The bibliography too, if there is one
    var out = K.copy(paras), g;
    out.forEach(function (p) {
      var ls = W.unpack(p), t = "", l2 = [], k = 0, c, e, n;
      if (!ls.some(function (l) { return l && l.indexOf("ct:") >= 0; })) { return; }
      while (k < ls.length) { c = K.readLook(ls[k]).ct; if (!c) { t += p.t.charAt(k); l2.push(ls[k]); k++; continue; } e = k; while (e < ls.length && K.readLook(ls[e]).ct === c) { e++; } n = citeText(j, c); t += n; n.split("").forEach(function () { l2.push(ls[k]); }); k = e; }
      setP(p, t, l2);
    });
    g = groupAt(out, "bi"); if (g) { out.splice.apply(out, [g.at, g.n].concat(bibParas(j))); }
    return K.withStyles(out, paras.styles);
  }
  X.recite = recite;
  function putCite(paras, pos, tag, j) { var f = K.find(paras, pos), out = K.copy(paras), q = out[f.i], ls = W.unpack(q), near = K.readLook(ls[Math.max(0, f.o - 1)] || ""), t = citeText(j, tag), sp = f.o && !/\s/.test(q.t.charAt(f.o - 1)) ? " " : ""; delete near.ct; setP(q, q.t.slice(0, f.o) + sp + t + q.t.slice(f.o), ls.slice(0, f.o).concat(sp ? [K.writeLook(near)] : [], t.split("").map(function () { return K.writeLook(Object.assign({}, near, { ct: tag })); }), ls.slice(f.o))); return K.withStyles(out, paras.styles); }
  X.citeAfter = function (paras, line, words, tag, j) { var base = 0, pos = -1; paras.forEach(function (p) { var i = p.t.indexOf(words); if (pos < 0 && p.t.indexOf(line) === 0 && i >= 0) { pos = base + i + words.length; } base += p.t.length + 1; }); if (pos < 0) { throw new Error("no " + words); } return putCite(paras, pos, tag, j); };
  X.reciteAs = function (paras, from, to, j, pos) {   // the citation gets other parts. pos: only the one at this place
    var out = K.copy(paras), f = pos === undefined ? null : K.find(paras, pos);
    out.forEach(function (p, i) {
      var ls = W.unpack(p), a = 0, b = ls.length;
      if (f) { if (i !== f.i) { return; } a = K.readLook(ls[f.o] || "").ct === from ? f.o : f.o - 1; b = a; while (a > 0 && K.readLook(ls[a - 1]).ct === from) { a--; } while (b < ls.length && K.readLook(ls[b]).ct === from) { b++; } }
      if (ls.some(function (l) { return K.readLook(l).ct === from; })) { setP(p, p.t, ls.map(function (l, n) { var o = K.readLook(l); if (n >= a && n < b && o.ct === from) { o.ct = to; } return K.writeLook(o); })); }
    });
    return recite(K.withStyles(out, paras.styles), j);
  };
  X.bibHere = function (paras, i, head, j) { var out = K.copy(paras), g = groupAt(paras, "bi"), at, add = bibParas(j); if (g) { return recite(paras, j); } at = paras[i].t.trim() ? i + 1 : i; if (head) { add.unshift(K.para({ t: head, look: K.styleDef(paras, "h1").l, f: "st:h1 " + K.styleDef(paras, "h1").f })); } out.splice.apply(out, [at, paras[i].t.trim() ? 0 : 1].concat(add)); if (!out[at + add.length]) { out.push(K.para("")); } return K.withStyles(out, paras.styles); };
  X.tagOf = function (s, refs) { var p = people8(s), b = (s.corp || p[0] && p[0].l || s.ti || "Src").replace(/[^A-Za-z]/g, "").slice(0, 3) + String(s.y || "").slice(-2), n = 0, t = b; while (refs && refs[t]) { t = b + ++n; } return t; };
  function cites(paras) { var out = []; paras.forEach(function (p, i) { var last = ""; W.unpack(p).forEach(function (l) { var c = K.readLook(l).ct || ""; if (c && c !== last) { out.push({ i: i, c: c }); } last = c; }); }); return out; }

  part(function (p) {
    var env = p.env, jobs = p.jobs, r;
    if (!p.has("cite")) { return; }
    r = p.row("Citations & Bibliography");
    function refs() { return jobs().refs || {}; }
    function put(k, tag, s) { var o = Object.assign({}, jobs()[k]); if (s) { o[tag] = s; } else { delete o[tag]; } jobs()[k] = o; }
    function show(s, t) { return (s.ph ? "? " + t + " (placeholder)" : names8(s, "apa") + ": " + (s.ti || "?") + " (" + (s.y || "n.d.") + ")"); }
    function redo(t) { p.keep(recite(env.paras, jobs())); p.did(t); }
    function here() { p.sel(); var f = K.find(env.paras, env.sel.a), ls = W.unpack(env.paras[f.i]); return K.readLook(ls[f.o] || "").ct || K.readLook(ls[f.o - 1] || "").ct || ""; }
    function sourceBox(tag, s, done) {   // Create Source and Edit Source
      var b = p.box(tag ? "Edit Source" : "Create Source"), opts = function () { Object.keys(F8).forEach(function (k) { b.get[k].parentNode.hidden = SHOW8[b.get.k.value].indexOf(k) < 0; }); };
      s = s || {}; b.pick("k", "Type of Source", Object.keys(KINDS8).map(function (k) { return [k, KINDS8[k]]; }), s.k || "book");
      Object.keys(F8).forEach(function (k) { b.text(k, F8[k], s[k] || ""); }); b.get.k.addEventListener("change", opts); opts();
      b.btn("OK", true, function () {
        var o = { k: b.get.k.value }, t = tag;
        SHOW8[o.k].forEach(function (k) { var v = b.get[k].value.trim(); if (v) { o[k] = v; } });
        if (!o.ti) { b.msg("Type the title."); return; } if (!o.au && !o.corp) { b.msg("Type an author, or a corporate author."); return; }
        if (o.au && /[;,] *$/.test(o.au)) { o.au = o.au.replace(/[;, ]+$/, ""); }
        if (!t) { t = X.tagOf(o, Object.assign({}, jobs().master, refs())); }
        b.close(); put("refs", t, o); put("master", t, o); done(t);
      });
      b.btn("Cancel", false, b.close); b.get.au.focus({ preventScroll: true });
    }
    p.menu(r, "cite", "Insert Citation", function () {
      p.sel(); var pos = env.sel.b, add = function (t) { var n = env.paras.reduce(function (k, q) { return k + q.t.length; }, 0), next = putCite(env.paras, pos, t, jobs()), e = pos + next.reduce(function (k, q) { return k + q.t.length; }, 0) - n; p.keep(next, "The citation is in your text."); env.sel = { a: e, b: e }; env.showSel(); };
      return Object.keys(refs()).map(function (t) { return { label: show(refs()[t], t), go: function () { add(t); } }; }).concat([{ label: "Add New Source...", stay: true, go: function () { sourceBox("", null, add); } }, { label: "Add New Placeholder...", stay: true, go: function () { p.form("Placeholder Name", [{ k: "n", label: "Name", type: "text", v: "Placeholder1" }], function (v) { put("refs", v.n.trim(), { ph: true }); add(v.n.trim()); }, { check: function (v) { return /^[A-Za-z][A-Za-z0-9]*$/.test(v.n.trim()) ? refs()[v.n.trim()] ? "There is a source with this name already." : "" : "Use letters and digits, without spaces."; } }); } }]);
    });
    p.button(r, "ecite", "Edit Citation", function () {
      var c = here(), at = env.sel.a, x = c.split("/"); if (!c) { env.say("Click in a citation first.", true); return; }
      p.form("Edit Citation", [{ k: "pg", label: "Pages", type: "text", v: (x[1] || "").replace(/_/g, " ") }, { k: "a", label: "Author", type: "tick", v: (x[2] || "").indexOf("a") >= 0, sub: "Suppress" }, { k: "y", label: "Year", type: "tick", v: (x[2] || "").indexOf("y") >= 0 }], function (v) { var n = [x[0], v.pg.trim().replace(/ /g, "_"), (v.a ? "a" : "") + (v.y ? "y" : "")].join("/").replace(/\/+$/, ""); p.keep(X.reciteAs(env.paras, c, n, jobs(), at), "The citation is changed."); });
    });
    p.button(r, "esrc", "Edit Source", function () { var c = here().split("/")[0]; if (!c) { env.say("Click in a citation first.", true); return; } sourceBox(c, refs()[c].ph ? {} : refs()[c], function () { redo("The source is changed. Every citation of it is new."); }); });
    p.button(r, "msrc", "Manage Sources", function () {
      var b = p.box("Source Manager"), m, c, fill = function () { var l = function (o, cur) { return Object.keys(o || {}).map(function (t) { return [t, (cur ? o[t].ph ? "" : cites(env.paras).some(function (x) { return x.c.split("/")[0] === t; }) ? "\u2713 " : "   " : "") + show(o[t], t)]; }); }; b.fill(m, l(jobs().master)); b.fill(c, l(refs(), true)); m.selectedIndex = c.selectedIndex = -1; };
      m = b.pick("ma", "Master List (this computer)", [], undefined, 6); c = b.pick("cu", "Current List (this document). \u2713 cited, ? placeholder", [], undefined, 6); fill();
      m.addEventListener("change", function () { c.selectedIndex = -1; }); c.addEventListener("change", function () { m.selectedIndex = -1; });
      function pickd() { var t = m.selectedIndex >= 0 ? ["master", m.value] : c.selectedIndex >= 0 ? ["refs", c.value] : null; if (!t) { b.msg("Choose a source in one of the lists."); } return t; }
      b.btn("Copy ->", false, function () { var t = pickd(); if (!t) { return; } if (t[0] !== "master") { b.msg("Choose a source in the Master List."); return; } put("refs", t[1], jobs().master[t[1]]); p.env.changed(); fill(); b.msg("The source is in the Current List now."); });
      b.btn("Delete", false, function () { var t = pickd(); if (!t) { return; } if (t[0] === "refs" && cites(env.paras).some(function (x) { return x.c.split("/")[0] === t[1]; })) { b.msg("You cannot delete a source that is cited in the text."); return; } put(t[0], t[1], null); p.env.changed(); fill(); b.msg("The source is deleted from this list."); });
      b.btn("Edit...", false, function () { var t = pickd(), s; if (!t) { return; } s = jobs()[t[0]][t[1]]; b.close(); sourceBox(t[1], s.ph ? {} : s, function () { redo("The source is changed in both lists."); }); });
      b.btn("New...", false, function () { b.close(); sourceBox("", null, function () { p.did("The new source is in both lists."); }); });
      b.btn("Close", true, b.close);
    });
    p.menu(r, "cstyle", "Style", function () { return Object.keys(CST).map(function (k) { return { label: CST[k], on: (jobs().cst || "apa") === k, go: function () { jobs().cst = k; redo("The citations and the bibliography have the style " + CST[k] + "."); } }; }); });
    p.menu(r, "bib", "Bibliography", function () { var i = K.find(env.paras, env.sel.a).i, go = function (h) { return function () { p.sel(); i = K.find(env.paras, env.sel.a).i; p.keep(X.bibHere(env.paras, i, h, jobs()), "The list has every source of the Current List."); }; }; return [{ label: "Bibliography", go: go("Bibliography") }, { label: "References", go: go("References") }, { label: "Works Cited", go: go("Works Cited") }, { label: "Insert Bibliography (no heading)", go: go("") }, { label: "Convert Bibliography to Static Text", go: function () { var q = K.copy(env.paras); q.forEach(function (x) { if (paraWord(x, "bi")) { x.f = x.f.replace(/ ?bi:1/, ""); } }); p.keep(K.withStyles(q, env.paras.styles), "The list is normal text now. You can correct it, but Word does not update it any more."); } }]; });
    p.button(r, "ubib", "Update Citations and Bibliography", function () { redo("Citations and bibliography are up to date."); });
  });
  // A source in the Current List with this title: "is": {au, corp, y, city, pub, site, url, k}. "gone": it is not in the list. "list": "master" for the other list
  MORE.checks.source = function (c, paras, ex) {
    var o = ex.jobs && ex.jobs[c.list || "refs"] || {}, t = Object.keys(o).filter(function (k) { return (o[k].ti || k).toLowerCase() === c.title.toLowerCase(); })[0], bad = "", N = c.list ? "the Master List" : "the Current List";
    if (c.gone) { return t ? "still has " + q2(c.title) + " in " + N : ""; }
    if (!t) { return "has no source " + q2(c.title) + " in " + N; }
    Object.keys(c.is || {}).some(function (k) { var v = k === "k" ? KINDS8[o[t].k] : o[t][k] || "", w = k === "k" ? KINDS8[c.is.k] : c.is[k]; if (K.loose(v).replace(/ *([;,]) */g, "$1 ") === K.loose(w)) { return false; } bad = "has " + q2(v || "(nothing)") + " for " + (k === "k" ? "Type of Source" : F8[k].split(" (")[0]) + " in " + q2(c.title); return true; });
    return bad;
  };
  // A citation of the source with this title in the paragraph that starts with "at". "pages", "flags" (a, y)
  MORE.checks.cited = function (c, paras, ex) {
    var o = ex.jobs && ex.jobs.refs || {}, i = paras.map(function (p) { return K.loose(p.t).indexOf(K.loose(c.at)) === 0; }).indexOf(true), l = cites(paras).filter(function (x) { return x.i === i; }), t = Object.keys(o).filter(function (k) { return (o[k].ti || k).toLowerCase() === c.title.toLowerCase(); })[0], hit = l.filter(function (x) { return x.c.split("/")[0] === t; })[0], x, bad;
    if (!t) { return "has no source " + q2(c.title) + " yet"; } if (!hit) { return "has no citation of " + q2(c.title) + " in the sentence " + q2(c.at); }
    x = hit.c.split("/"); bad = (x[1] || "") !== (c.pages || "") ? "has a citation with " + (x[1] ? "the page " + x[1] : "no page number") : (x[2] || "") !== (c.flags || "") ? "has other parts suppressed in the citation" : "";
    if (bad) { return bad; }
    return paras[i].t.indexOf(citeText(ex.jobs, hit.c)) < 0 ? "has an old citation. Update it" : c.before && paras[i].t.indexOf(citeText(ex.jobs, hit.c) + c.before) < 0 ? "has the citation in another place. It stands before the " + (c.before === "." ? "full stop" : q2(c.before)) : "";
  };
  MORE.checks.bib_ok = function (c, paras, ex) {
    var g = groupAt(paras, "bi"), want = X.bibText(ex.jobs || {}), got = g ? paras.slice(g.at, g.at + g.n).map(function (p) { return p.t; }) : [], k;
    if (!g) { return "has no bibliography"; } if (c.head && !(paras[g.at - 1] && paras[g.at - 1].t.trim() === c.head)) { return "has no heading " + q2(c.head) + " over the list"; }
    for (k = 0; k < Math.max(got.length, want.length); k++) { if (got[k] !== want[k]) { return "has an old bibliography. Update it"; } }
    if ("n" in c && want.length !== c.n) { return "has a bibliography with " + many(want.length, "source"); }
    return "";
  };
  /* ---------- 9. Fields and forms for work (Section 9) ----------
     A field of this part is a picture letter "fd" with the words X9 0 CODE (X9 L CODE when it is locked) and its last result. jobs: props {name: value} (document properties), fname (the file name).
     A control has a 4th part in its code: p=its own prompt; s=its style; d (cannot be deleted); e (cannot be edited). A paragraph of a repeating section has rs:1, rs:2 ... for its items. jobs.rep: {t: title} */
  PARAX.rs = /^\d+$/;
  var CODES9 = false, FB = { "Date and Time": { DATE: "Today\u2019s date" }, "Document Information": { AUTHOR: "The name of the author", DOCPROPERTY: "A property of the document", FILENAME: "The name of the file", NUMWORDS: "The number of words" }, "Links and References": { STYLEREF: "The text of the nearest paragraph with a style" } };
  var DF = ["dd/MM/yyyy", "d MMMM yyyy", "dddd, d MMMM yyyy"], TF = { "": "(none)", Upper: "UPPERCASE", Lower: "lowercase", Caps: "Title Case" };
  function x9(alt) { var m = /^X9 ([0L]) ([^]*)$/.exec(alt || ""); return m ? { lock: m[1] === "L", code: m[2] } : null; }
  function day9(d, f) { var M = "January February March April May June July August September October November December".split(" "), D = "Sunday Monday Tuesday Wednesday Thursday Friday Saturday".split(" "), t = function (n) { return (n < 10 ? "0" : "") + n; }; return f === DF[0] ? t(d.getDate()) + "/" + t(d.getMonth() + 1) + "/" + d.getFullYear() : (f === DF[2] ? D[d.getDay()] + ", " : "") + d.getDate() + " " + M[d.getMonth()] + " " + d.getFullYear(); }
  function value9(paras, j, code, i) {   // what a field shows now
    var k = code.split(" ")[0], f = /\\\* (\w+)/.exec(code), n = /"([^"]*)"/.exec(code.replace(/\\@.*/, "")), arg = n ? n[1] : (code.split(" ")[1] || "").replace(/^\\.*/, ""), v = "", key, q, a, b, pr = j.props || {};
    if (k === "DATE") { v = day9(new Date(), (/\\@ "([^"]*)"/.exec(code) || [0, DF[0]])[1]); }
    if (k === "AUTHOR") { v = pr.Author || ""; }
    if (k === "DOCPROPERTY") { v = pr[arg] || "Error! Unknown document property name."; }
    if (k === "FILENAME") { v = j.fname || "Document1.docx"; }
    if (k === "NUMWORDS") { v = String(paras.reduce(function (m, p) { return m + (p.t.replace(/\ufffc/g, "").match(/\S+/g) || []).length; }, 0)); }
    if (k === "STYLEREF") {
      key = W.STYLES.h1.name === arg ? "h1" : W.STYLES.h2.name === arg ? "h2" : W.STYLES.title.name === arg ? "title" : byName(paras, arg); q = function (p) { return p && W.styleOf(p) === key && p.t.trim(); };
      for (a = i; a >= 0 && !v; a--) { if (q(paras[a])) { v = paras[a].t; } } for (b = i + 1; b < paras.length && !v; b++) { if (q(paras[b])) { v = paras[b].t; } }
      v = v || "Error! No text of specified style in document.";
    }
    return f ? f[1] === "Upper" ? v.toUpperCase() : f[1] === "Lower" ? v.toLowerCase() : v.replace(/(^|\s)(\S)/g, function (m, s, c) { return s + c.toUpperCase(); }) : v;
  }
  function fields9(paras) { return W.pictures(paras).map(function (x) { var q = x.pic.name === "fd" && x9(x.pic.alt); return q ? { i: x.i, pos: x.pos, o: x.o, lock: q.lock, code: q.code, val: MORE.resultOf(x.pic) || "" } : null; }).filter(Boolean); }
  function look9(code, lock, val, l) { return MORE.rlook("X9 " + (lock ? "L " : "0 ") + code, val, l); }
  function setLetter(paras, i, o, fn) { var out = K.copy(paras), ls = W.unpack(out[i]); ls[o] = fn(ls[o] || ""); setP(out[i], out[i].t, ls); return K.withStyles(out, paras.styles); }
  function putLetter(paras, pos, fn) { var f = K.find(paras, pos), out = K.copy(paras), q = out[f.i], ls = W.unpack(q), near = W.changeLook(ls[Math.max(0, f.o - 1)] || "", { pic: "" }); setP(q, q.t.slice(0, f.o) + W.PIC + q.t.slice(f.o), ls.slice(0, f.o).concat([fn(near)], ls.slice(f.o))); return K.withStyles(out, paras.styles); }
  function endOf(paras, line) { var base = 0, pos = -1; paras.forEach(function (p) { if (pos < 0 && p.t.indexOf(line) === 0) { pos = base + p.t.length; } base += p.t.length + 1; }); if (pos < 0) { throw new Error("no line " + line); } return pos; }
  X.fields9 = fields9; X.value9 = value9;
  X.putField = function (paras, pos, code, j) { return putLetter(paras, pos, function (l) { return look9(code, false, value9(paras, j, code, K.find(paras, pos).i), l); }); };
  X.fieldEnd = function (paras, line, code, j) { return X.putField(paras, endOf(paras, line), code, j); };
  X.update9 = function (paras, j, pos) { fields9(paras).forEach(function (x) { if (x.lock || pos !== undefined && x.pos !== pos) { return; } var v = value9(paras, j, x.code, x.i); if (v !== x.val) { paras = setLetter(paras, x.i, x.o, function (l) { return look9(x.code, false, v, W.changeLook(l, { pic: "" })); }); } }); return paras; };
  X.lock9 = function (paras, pos, on) { var x = fields9(paras).filter(function (y) { return y.pos === pos; })[0]; return setLetter(paras, x.i, x.o, function (l) { return look9(x.code, on, x.val, W.changeLook(l, { pic: "" })); }); };
  X.unlink9 = function (paras, pos) { var x = fields9(paras).filter(function (y) { return y.pos === pos; })[0], out = K.copy(paras), q = out[x.i], ls = W.unpack(q), l = W.changeLook(ls[x.o], { pic: "" }); setP(q, q.t.slice(0, x.o) + x.val + q.t.slice(x.o + 1), ls.slice(0, x.o).concat(x.val.split("").map(function () { return l; }), ls.slice(x.o + 1))); return K.withStyles(out, paras.styles); };
  X.fieldAt = function (paras, line, n) { var l = fields9(paras).filter(function (x) { return paras[x.i].t.indexOf(line) === 0; }); if (!l[n || 0]) { throw new Error("no field in " + line); } return l[n || 0].pos; };
  /* Header: {STYLEREF Heading 1} and {DOCPROPERTY Contract} */
  MORE.hfField = function (code, c) {
    var m = /^(STYLEREF|DOCPROPERTY) (.+)$/.exec(code), at, l, of, k;
    if (!m || !c.env) { return ""; }
    if (m[1] === "DOCPROPERTY") { return (c.env.jobs.props || {})[m[2]] || "Error! Unknown document property name."; }
    l = c.env.paras; of = W.pagesOf(l).of; at = 0; for (k = 0; k < l.length; k++) { if (of[k] < c.k) { at = k; } else if (of[k] === c.k && value9([l[k]], {}, 'STYLEREF "' + m[2] + '"', 0).indexOf("Error!") !== 0) { at = k; break; } }
    return value9(l, {}, 'STYLEREF "' + m[2] + '"', at);
  };
  /* Controls */
  function setOf(q) { var o = {}; (q.set || "").split(";").forEach(function (x) { var m = /^(\w)(?:=(.*))?$/.exec(x); if (m) { o[m[1]] = m[2] === undefined ? true : m[2]; } }); return o; }
  function setText(o) { return ["p", "s"].filter(function (k) { return o[k]; }).map(function (k) { return k + "=" + String(o[k]).replace(/[;"]/g, ","); }).concat(["d", "e"].filter(function (k) { return o[k]; })).join(";"); }
  X.setOf = setOf; X.setText = setText;
  INIT.push(function () { var C = MORE.CC; C.combo = ["Combo Box", "Choose an item."]; C.pic = ["Picture", "Click the icon to add a picture."]; C.bbg = ["Building Block Gallery", "Choose a building block."]; });
  MORE.ccPrompt = function (q) { return setOf(q).p || ""; };
  var pic9 = null;
  INIT.push(function () {
    pic9 = MORE.picHtml;
    MORE.picHtml = function (o) {
      var q = o.name === "fd" && x9(o.alt), t, m, h;
      if (q) { t = CODES9 ? "{ " + q.code + " }" : MORE.resultOf(o) || ""; return '<span class="wd-fd wd-x9' + (CODES9 ? " is-code" : "") + (q.lock ? " is-locked" : "") + '" data-pic="fd" contenteditable="false" role="img" aria-label="' + esc(t) + '" data-t="' + esc(t) + '"></span>'; }
      h = pic9(o); m = o.name === "fd" && /^CC pic /.test(o.alt) && MORE.resultOf(o);
      return m ? h.replace('class="wd-fd wd-cc', 'style="--ccpic:url(\'' + K.PIC_DIR + m + '.svg\')" class="wd-fd wd-cc is-pic').replace(/data-t="[^"]*"/, 'data-t=""') : h;
    };
  });
  X.putCtl = function (paras, pos, q) { return putLetter(paras, pos, function (l) { return MORE.ccLook(q, "", l); }); };
  X.ctlEnd = function (paras, line, q) { return X.putCtl(paras, endOf(paras, line), q); };
  X.ctlSet = function (paras, title, set, val) {   // for scripts: other settings, or an answer, for every control with this title
    var n = 0; MORE.ccsOf(paras).forEach(function (q) { if (q.title !== title) { return; } n++; var now = Object.assign({ k: q.k, title: q.title, more: q.more, set: q.set }, set || {}), s = setOf(now).s; paras = setLetter(paras, q.i, q.o, function (l) { l = W.changeLook(l, { pic: "" }); return MORE.ccLook(now, val === undefined ? q.val : val, s ? charStyle(paras, l, s) : l); }); });
    if (!n) { throw new Error("no control " + title); } return paras;
  };
  function putStyle(paras, q, s) { return setLetter(paras, q.i, q.o, function (l) { var pc = K.readLook(l).pic; return W.changeLook(charStyle(paras, W.changeLook(l, { pic: "" }), s || ""), { pic: pc }); }); }
  var guard9 = MORE.guard;
  MORE.guard = function (env, a, b) {
    var no = guard9(env, a, b), bad;
    if (no || a === undefined || b === a || !env.has("controls")) { return no; }
    bad = MORE.ccsOf(env.paras).filter(function (q) { return q.pos >= a && q.pos < b && setOf(q).d; })[0];
    return bad ? "The control " + (bad.title || "here") + " cannot be deleted. It is locked in its properties." : "";
  };
  var more9 = MORE.ccMore;
  MORE.ccMore = function (env, q, name, ui, ccSet) {
    var s = setOf(q), said = function (v) { return v ? name + ": " + v : name + " is empty."; };
    if (env.design9) { ui.form("Design Mode: " + name, [{ k: "v", label: "Text of the empty control (the prompt)", type: "text", v: s.p || MORE.CC[q.k][1], wide: true }], function (v) { s.p = v.v.trim(); ccSet(env, q, { k: q.k, title: q.title, more: q.more, set: setText(s) }, q.val, "The empty control says: " + s.p); }); return true; }
    if (s.e) { env.say("The contents of " + name + " cannot be edited. They are locked.", true); return true; }
    if (q.k === "combo") { ui.form(name, [{ k: "v", label: "Choose an item", type: "pick", v: q.more.split("|").indexOf(q.val) >= 0 ? q.val : "", opts: [["", "Choose an item."]].concat(q.more.split("|").filter(Boolean).map(function (w) { return [w, w]; })) }, { k: "t", label: "Or type your own answer", type: "text", v: q.more.split("|").indexOf(q.val) < 0 ? q.val : "" }], function (v) { var x = v.t.trim() || v.v; ccSet(env, q, q, x, said(x)); }); return true; }
    if (q.k === "pic") { ui.form(name, [{ k: "v", label: "Insert Picture", type: "pick", v: q.val, opts: [["", "(no picture)"]].concat((env.cfg.photos || ["boat", "bicycle", "tree"]).map(function (w) { return [w, w + ".jpg"]; })) }], function (v) { ccSet(env, q, q, v.v, said(v.v)); }); return true; }
    if (q.k === "bbg") { ui.form(name, [{ k: "v", label: "Building block", type: "pick", v: "", opts: [["", "(choose)"]].concat(Object.keys(env.cfg.parts || {}).map(function (w) { return [w, w]; })) }], function (v) { var t = v.v ? env.cfg.parts[v.v] : ""; ccSet(env, q, q, t, said(t)); }); return true; }
    return more9 ? more9(env, q, name, ui, ccSet) : false;
  };
  /* A repeating section */
  function repRows(paras) { var out = []; paras.forEach(function (p, i) { var n = paraWord(p, "rs"); if (n) { (out[n - 1] = out[n - 1] || []).push(i); } }); return out.filter(Boolean); }
  X.repeat = function (paras, a, b) { var out = K.copy(paras), k; for (k = a; k <= b; k++) { out[k].f = W.changePara(out[k].f || "", { rs: "1" }); } return K.withStyles(out, paras.styles); };
  X.addItem = function (paras) { var g = repRows(paras), l = g[g.length - 1], out = K.copy(paras), add = K.copy(l.map(function (i) { return paras[i]; })); add.forEach(function (p) { p.f = W.changePara(p.f, { rs: String(g.length + 1) }); MORE.ccsOf([p]).forEach(function (q) { var ls = W.unpack(p); ls[q.o] = MORE.ccLook(q, "", W.changeLook(ls[q.o], { pic: "" })); setP(p, p.t, ls); }); }); out.splice.apply(out, [l[l.length - 1] + 1, 0].concat(add)); return K.withStyles(out, paras.styles); };
  X.fillItem = function (paras, n, title, val) { var g = repRows(paras)[n - 1], done = false; MORE.ccsOf(paras).forEach(function (q) { if (!done && g.indexOf(q.i) >= 0 && q.title === title) { done = true; paras = setLetter(paras, q.i, q.o, function (l) { return MORE.ccLook(q, val, W.changeLook(l, { pic: "" })); }); } }); if (!done) { throw new Error("no " + title); } return paras; };
  INIT.push(function () { var pc = MORE.paraCss; MORE.paraCss = function (p, i, paras, grid, paged) { var css = pc(p, i, paras, grid, paged), n = paraWord(p, "rs"); return n ? css + ";border-left:4px solid " + (n % 2 ? "#185abd" : "#15803d") + ";padding-left:0.5em" : css; }; });

  part(function (p) {
    var env = p.env, has = p.has, jobs = p.jobs, r;
    function redraw(t) { env.page.textContent = ""; p.did(t); }
    function near() { p.sel(); var l = fields9(env.paras), s = env.sel; return l.filter(function (x) { return x.pos >= s.a - 1 && x.pos < Math.max(s.b, s.a + 1); })[0]; }
    function props() { return jobs().props || {}; }
    if (has("fieldbox")) {
      r = p.row("Insert");
      p.button(r, "field9", "Quick Parts: Field", function () {
        p.sel();
        var pos = env.sel.b, b = p.box("Field"), c = b.pick("cat", "Categories", ["(All)"].concat(Object.keys(FB)), "(All)"), n = b.pick("name", "Field names", [], undefined, 6), about = b.add(el("p", "wd-bb-see")), g = b.pick("arg", "Property or style", [""]), f = b.pick("fmt", "Format", [""]), code = b.add(el("p", "wd-code1"));
        function names() { var o = {}; Object.keys(FB).forEach(function (k) { if (c.value === "(All)" || c.value === k) { Object.assign(o, FB[k]); } }); return o; }
        function text() { var k = n.value; return k + (k === "STYLEREF" ? ' "' + g.value + '"' : k === "DOCPROPERTY" ? " " + g.value : "") + (k === "DATE" ? ' \\@ "' + f.value + '"' : f.value ? " \\* " + f.value : ""); }
        function say() { code.textContent = "Field code: { " + text() + " }"; }
        function show() { var k = n.value; about.textContent = names()[k]; b.fill(g, k === "STYLEREF" ? ["Heading 1", "Heading 2", "Title"] : k === "DOCPROPERTY" ? Object.keys(props()) : [""]); g.parentNode.hidden = !/^(STYLEREF|DOCPROPERTY)$/.test(k); b.fill(f, k === "DATE" ? DF.map(function (x) { return [x, day9(new Date(), x)]; }) : Object.keys(TF).map(function (x) { return [x, TF[x]]; })); f.parentNode.hidden = k === "NUMWORDS"; say(); }
        function list() { b.fill(n, Object.keys(names()).sort().map(function (k) { return [k, { DATE: "Date", AUTHOR: "Author", DOCPROPERTY: "DocProperty", FILENAME: "FileName", NUMWORDS: "NumWords", STYLEREF: "StyleRef" }[k]]; })); n.selectedIndex = 0; show(); }
        c.addEventListener("change", list); n.addEventListener("change", show); g.addEventListener("change", say); f.addEventListener("change", say); list();
        b.btn("OK", true, function () { var t = text(); b.close(); p.keep(X.putField(env.paras, pos, t, jobs()), "The field is on your page."); env.sel = { a: pos + 1, b: pos + 1 }; env.showSel(); });
        b.btn("Cancel", false, b.close);
      });
    }
    if (has("fieldkeys")) {
      r = p.row("Fields");
      p.button(r, "fup", "Update (F9)", function () { p.keep(X.update9(env.paras, jobs()), "The fields have new results. Locked fields stay the same."); });
      p.button(r, "flock", "Lock (Ctrl + F11)", function () { var x = near(); if (!x) { env.say("Click next to a field first.", true); return; } p.keep(X.lock9(env.paras, x.pos, true)); redraw("The field is locked. F9 does not change it."); });
      p.button(r, "funlock", "Unlock (Ctrl + Shift + F11)", function () { var x = near(); if (!x) { env.say("Click next to a field first.", true); return; } p.keep(X.lock9(env.paras, x.pos, false)); redraw("The field is open again. F9 can change it."); });
      p.button(r, "funlink", "Unlink (Ctrl + Shift + F9)", function () { var x = near(); if (!x) { env.say("Click next to a field first.", true); return; } p.keep(X.unlink9(env.paras, x.pos), "The field is normal text now. It never changes again."); });
      p.button(r, "fcodes", "Codes (Alt + F9)", function () { CODES9 = !CODES9; redraw(CODES9 ? "You see the field codes. Click again to see the results." : "You see the results."); });
    }
    if (has("cprops")) {
      p.button(p.row("File > Info"), "cprops", "Advanced Properties", function () {
        var b = p.box("Document Properties: Custom"), l = b.pick("list", "Properties", [], undefined, 5), fill = function () { b.fill(l, Object.keys(props()).map(function (k) { return [k, k + ": " + props()[k]]; })); };
        b.text("n", "Name", ""); b.pick("ty", "Type", ["Text", "Date", "Number"]); b.text("v", "Value", ""); fill();
        l.addEventListener("change", function () { b.get.n.value = l.value; b.get.v.value = props()[l.value] || ""; });
        b.btn("Add / Modify", true, function () { var n = b.get.n.value.trim(), o = Object.assign({}, props()); if (!/^[A-Za-z][A-Za-z0-9]*$/.test(n)) { b.msg("Type a name without spaces."); return; } if (!b.get.v.value.trim()) { b.msg("Type the value."); return; } o[n] = b.get.v.value.trim(); jobs().props = o; p.env.changed(); fill(); b.msg(n + " is " + o[n] + "."); });
        b.btn("Delete", false, function () { var o = Object.assign({}, props()); if (l.selectedIndex < 0) { b.msg("Choose a property."); return; } delete o[l.value]; jobs().props = o; p.env.changed(); fill(); });
        b.btn("OK", false, b.close);
      });
    }
    if (has("hfbox")) {
      p.button(p.row("Header & Footer"), "hf9", "Field in the Header", function () {
        p.form("Header: Quick Parts > Field", [{ k: "n", label: "Field name", type: "pick", v: "STYLEREF", opts: [["STYLEREF", "StyleRef"], ["DOCPROPERTY", "DocProperty"], ["", "(remove the field)"]] }, { k: "s", label: "Style name (for StyleRef)", type: "pick", v: "Heading 1", opts: ["Heading 1", "Heading 2", "Title"].map(function (x) { return [x, x]; }) }, { k: "d", label: "Property (for DocProperty)", type: "pick", v: Object.keys(props())[0] || "", opts: Object.keys(props()).map(function (x) { return [x, x]; }) }], function (v) { p.keep(W.setPage(env.paras, function (g) { g.h = [v.n ? "{" + v.n + " " + (v.n === "STYLEREF" ? v.s : v.d) + "}" : "", "left"]; }), v.n ? "The field is in the header of every page." : "The header is empty."); });
      });
    }
    if (has("controls")) {
      r = p.row("Developer: Controls");
      (env.cfg.ctls || ["text", "drop", "combo", "date", "check", "pic", "bbg"]).forEach(function (k) { p.button(r, "ct" + k, MORE.CC[k][0], function () { p.sel(); var pos = env.sel.b; p.keep(X.putCtl(env.paras, pos, { k: k, title: "", more: k === "date" ? DF[0] : "", set: "" }), "The control is on your page. Click Properties to give it a title."); env.sel = { a: pos + 1, b: pos + 1 }; env.showSel(); }); });
      p.button(r, "design9", "Design Mode", function () { env.design9 = !env.design9; if (p.B.design9 && p.B.design9.setAttribute) { p.B.design9.setAttribute("aria-pressed", String(env.design9)); } env.app.classList.toggle("is-design", env.design9); env.say(env.design9 ? "Design Mode is on. Click an empty control to change its words." : "Design Mode is off. You can fill in the form."); });
      p.button(r, "ctprop", "Properties", function () {
        p.sel();
        var s = env.sel, q = MORE.ccsOf(env.paras).filter(function (x) { return x.pos >= s.a - 1 && x.pos < Math.max(s.b, s.a + 1); })[0], o, items, f, st;
        if (!q) { env.say("Click next to a control first, then click Properties.", true); return; }
        o = setOf(q); items = q.more.split("|"); st = [["", "(no style)"]].concat(X.charStyles(env.paras));
        f = [{ k: "t", label: "Title", type: "text", v: q.title }, { k: "s", label: "Use a style to format text", type: "pick", v: o.s || "", opts: st }, { k: "d", label: "Content control cannot be deleted", type: "tick", v: !!o.d, sub: "Locking" }, { k: "e", label: "Contents cannot be edited", type: "tick", v: !!o.e }]
          .concat(q.k === "drop" || q.k === "combo" ? [0, 1, 2, 3, 4, 5].map(function (i) { return { k: "i" + i, label: "Item " + (i + 1), type: "text", v: items[i] || "", sub: i ? "" : MORE.CC[q.k][0] + " Properties" }; }) : q.k === "date" ? [{ k: "m", label: "Display the date like this", type: "pick", v: q.more || DF[0], opts: DF.map(function (x) { return [x, day9(new Date(2027, 5, 5), x)]; }) }] : []);
        p.form("Content Control Properties", f, function (v) {
          var n = { k: q.k, title: v.t.trim(), more: q.k === "drop" || q.k === "combo" ? [0, 1, 2, 3, 4, 5].map(function (i) { return v["i" + i].trim().replace(/\|/g, "/"); }).filter(Boolean).join("|") : q.k === "date" ? v.m : q.more, set: setText({ p: o.p, s: v.s, d: v.d, e: v.e }) }, next;
          MORE.ccSet(env, q, n, q.val, ""); next = MORE.ccsOf(env.paras).filter(function (x) { return x.pos === q.pos; })[0]; if ((v.s || "") !== (o.s || "")) { p.keep(putStyle(env.paras, next, v.s)); } env.say("The properties of " + (n.title || "the control") + " are set.");
        });
      });
    }
    if (has("repeat")) {
      r = p.row("Repeating Section");
      p.button(r, "rep9", "Repeating Section Control", function () { p.sel(); var a = K.find(env.paras, env.sel.a).i, b = K.find(env.paras, env.sel.b).i; if (repRows(env.paras).length) { env.say("There is a repeating section on this page already.", true); return; } p.form("Repeating Section", [{ k: "t", label: "Title", type: "text", v: "" }], function (v) { jobs().rep = { t: v.t.trim() }; p.keep(X.repeat(env.paras, a, b), "These lines are one item. Click + to add the next item."); }); });
      p.button(r, "repadd", "+ Add an item", function () { if (!repRows(env.paras).length) { env.say("Make the repeating section first.", true); return; } p.keep(X.addItem(env.paras), "There is a new, empty item."); });
      p.button(r, "repdel", "Delete the last item", function () { var g = repRows(env.paras), l = g[g.length - 1], q; if (g.length < 2) { env.say("The section needs one item.", true); return; } q = K.copy(env.paras); q.splice(l[0], l.length); p.keep(K.withStyles(q, env.paras.styles), "The last item is gone."); });
    }
  });
  // A field in the line that starts with "at": "code" (letter by letter), "lock", "fresh": it shows what is true now, "val": its words
  MORE.checks.field9 = function (c, paras, ex) {
    var l = fields9(paras).filter(function (x) { return !c.at || K.loose(paras[x.i].t).indexOf(K.loose(c.at)) === 0; }), x = l.filter(function (y) { return y.code.replace(/"/g, "") === c.code.replace(/"/g, ""); })[0];
    if (c.gone) { return x ? "still has the field { " + c.code + " }" : ""; }
    if (!x) { return l[0] ? "has the field { " + l[0].code + " } there" : "has no field " + (c.at ? "in the line " + q2(c.at) : "yet"); }
    if ("lock" in c && x.lock !== c.lock) { return x.lock ? "has this field locked" : "has this field open, not locked"; }
    if ("val" in c && x.val !== c.val) { return "shows " + q2(x.val) + " in this field"; }
    return c.fresh && x.val !== value9(paras, ex.jobs || {}, x.code, x.i) ? "shows an old result: " + q2(x.val) : "";
  };
  // More settings of a control: "is": {p, s (the name of a style), d, e}
  MORE.checks.ctl = function (c, paras) {
    var q = MORE.ccsOf(paras).filter(function (x) { return K.loose(x.title) === K.loose(c.title); })[0], o, bad = "";
    if (!q) { return "has no control with the title " + q2(c.title); } o = setOf(q);
    Object.keys(c.is).some(function (k) { var v = k === "s" ? o.s ? W.STYLES[o.s].name : "" : k === "p" ? o.p || "" : !!o[k]; if (v === c.is[k]) { return false; } bad = k === "p" ? "says " + q2(v || MORE.CC[q.k][1]) + " in the empty control " + q.title : k === "s" ? "has " + q.title + (v ? " with the style " + v : " without a style") : "has " + q.title + (v ? " " : " not ") + (k === "d" ? "locked against deleting" : "locked against changes"); return true; });
    return bad;
  };
  // The items of the repeating section: "is": [{title: answer}], "n": how many
  MORE.checks.items = function (c, paras) {
    var g = repRows(paras), bad = "", l = MORE.ccsOf(paras);
    if (!g.length) { return "has no repeating section"; } if (c.lines && g[0].length !== c.lines) { return "has " + many(g[0].length, "line") + " in one item"; } if ("n" in c && g.length !== c.n) { return "has " + many(g.length, "item"); }
    (c.is || []).some(function (w, k) { return Object.keys(w).some(function (t) { var q = l.filter(function (x) { return g[k] && g[k].indexOf(x.i) >= 0 && x.title === t; })[0]; if (!q) { bad = "has no control " + q2(t) + " in item " + (k + 1); } else if (q.val !== w[t]) { bad = q.val ? "has " + q2(q.val) + " for " + t + " in item " + (k + 1) : "has no answer for " + t + " in item " + (k + 1); } return !!bad; }); });
    return bad;
  };
  /* ---------- 10. Mail merge for work (Section 10) ----------
     jobs: envl {size, ret, omit} (an envelope), chkok (Check for Errors found nothing), mail {to, sub, fmt} (the last merge to e-mail), found [words that Find Recipient looked for] */
  var ENVS10 = X.ENVS10 = { dl: ["DL (11 x 22 cm)", 11, 22], c5: ["C5 (16.2 x 22.9 cm)", 16.2, 22.9], c6: ["C6 (11.4 x 16.2 cm)", 11.4, 16.2] };
  INIT.push(function () { Object.keys(ENVS10).forEach(function (k) { K.PAPER[k] = [ENVS10[k][0].split(" ")[0], ENVS10[k][1], ENVS10[k][2]]; }); });
  X.envelope = function (paras, size, ret, omit) {   // a page as an envelope: the return address at the top left, a place for the address below
    var w = ENVS10[size][2], h = ENVS10[size][1], l = omit ? [""] : String(ret).split("\n"), out = l.map(function (t) { return K.para({ t: t, f: "sa:0 ls:1" }); }), old = paras.filter(function (p) { return p.t.indexOf(W.PIC) >= 0; })[0];
    out.push(K.para({ t: "", f: "sa:0 ls:1 il:" + Math.round((w * 0.45 - 1.5) * 10) / 10 + " sb:" + Math.round(h * 28 * 0.32) })); if (old) { setP(out[out.length - 1], old.t, W.unpack(old)); }
    return W.setPage(K.withStyles(out, paras.styles), function (g) { g.size = size; g.land = true; g.m = [1, 1, 1.5, 1]; });
  };
  function rowText(r, n) { return r.slice(0, n || 3).map(function (v) { return String(v); }).filter(Boolean).join(" "); }
  X.dups = function (l) {   // groups of records with the same first and last name
    var a = l.f.map(function (x) { return x.toLowerCase().replace(/[ _]/g, ""); }), i = a.indexOf("firstname"), k = a.indexOf("lastname"), of = {}, out = []; l.r.forEach(function (r, n) { var t = (String(r[i] || "") + " " + String(r[k] || "")).toLowerCase().trim(); (of[t] = of[t] || []).push(n); }); Object.keys(of).forEach(function (t) { if (t && of[t].length > 1) { out.push(of[t]); } }); return out;
  };
  X.badFields = function (paras, j) { var has = (j.list ? j.list.f : []).map(function (f) { return f.replace(/ /g, "_").toLowerCase(); }), out = []; W.pictures(paras).forEach(function (x) { var m = x.pic.name === "fd" && /MERGEFIELD "?([^" ]+)/.exec(x.pic.alt || ""); if (m && has.indexOf(m[1].toLowerCase()) < 0 && out.indexOf(m[1]) < 0) { out.push(m[1]); } }); return out; };
  X.swapField = function (paras, from, to) { W.pictures(paras).forEach(function (x) { if (x.pic.name !== "fd" || (x.pic.alt || "").indexOf("MERGEFIELD " + from) !== 0) { return; } paras = setLetter(paras, x.i, x.o, function (l) { return W.changeLook(l, { pic: K.readLook(l).pic.replace(encodeURIComponent("MERGEFIELD " + from), encodeURIComponent("MERGEFIELD " + to)) }); }); }); return paras; };
  X.putAddress = function (paras, i) { var base = 0, k; for (k = 0; k < i; k++) { base += paras[k].t.length + 1; } return putLetter(paras, base + paras[i].t.length, function (l) { return W.changeLook(l, { pic: "fd;2.9;0.1;line;0,0,0,0;ADDRESSBLOCK" }); }); };
  X.mails = function (paras, j) { var f = j.list.f.indexOf(j.mail.to); return MORE.people(j).map(function (n) { return j.list.r[n][f] || ""; }); };

  part(function (p) {
    var env = p.env, has = p.has, jobs = p.jobs, r;
    function list() { if (!jobs().list) { env.say("Click Select Recipients first and choose a list.", true); return null; } return jobs().list; }
    function off(l) { var x = Object.assign({}, jobs().rec); if (l.length) { x.off = l; } else { delete x.off; } if (Object.keys(x).length) { jobs().rec = x; } else { delete jobs().rec; } }
    if (has("envelope")) {
      p.button(p.row("Start Mail Merge"), "envel", "Envelopes", function () {
        var o = jobs().envl || { size: "dl", ret: "", omit: false }, b = p.box("Envelope Options"); b.pick("size", "Envelope size", Object.keys(ENVS10).map(function (k) { return [k, ENVS10[k][0]]; }), o.size); b.text("ret", "Return address", o.ret, 3); b.tick("omit", "Omit (no return address)", o.omit);
        b.btn("OK", true, function () { var v = { size: b.get.size.value, ret: b.get.ret.value.trim(), omit: b.get.omit.checked }; if (!v.omit && !v.ret) { b.msg("Type the return address, or tick Omit."); return; } b.close(); jobs().envl = v; p.keep(X.envelope(env.paras, v.size, v.ret, v.omit)); var e = env.paras.reduce(function (n, q) { return n + q.t.length + 1; }, -1); env.sel = { a: e, b: e }; p.did("The page is an envelope now. The cursor is in the place for the address."); });
        b.btn("Cancel", false, b.close);
      });
    }
    if (has("refine")) {
      r = p.row("Edit Recipient List: Refine");
      p.button(r, "dups", "Find Duplicates", function () {
        var l = list(), g, b, was; if (!l) { return; } g = X.dups(l); was = jobs().rec && jobs().rec.off || [];
        if (!g.length) { env.say("Word found no duplicates."); return; }
        b = p.box("Find Duplicates", "Word thinks that these entries are the same person. Take the tick away from the entries that you do not want.");
        g.forEach(function (x, n) { b.head("Group " + (n + 1)); x.forEach(function (k) { b.tick("r" + k, l.r[k].join(", "), was.indexOf(k) < 0); }); });
        b.btn("OK", true, function () { var a = was.slice(); g.forEach(function (x) { x.forEach(function (k) { var i = a.indexOf(k); if (b.get["r" + k].checked) { if (i >= 0) { a.splice(i, 1); } } else if (i < 0) { a.push(k); } }); }); b.close(); off(a.sort(function (x, y) { return x - y; })); p.did(many(MORE.people(jobs()).length, "person", "people") + " will get a letter."); });
        b.btn("Cancel", false, b.close);
      });
      p.button(r, "findr", "Find Recipient", function () {
        var l = list(), b, at = -1, show; if (!l) { return; } b = p.box("Find Entry"); b.text("t", "Find", ""); b.pick("f", "Look in", [["", "All fields"]].concat(l.f.map(function (f) { return [f, f]; })), ""); show = b.add(el("p", "wd-bb-see", "Type a word and click Find Next."));
        b.btn("Find Next", true, function () { var t = b.get.t.value.trim().toLowerCase(), n, k; if (!t) { b.msg("Type a word."); return; } b.msg(""); jobs().found = (jobs().found || []).concat([t]).slice(-10); for (n = 1; n <= l.r.length; n++) { k = (at + n) % l.r.length; if (l.r[k].some(function (v, c) { return (!b.get.f.value || l.f[c] === b.get.f.value) && String(v).toLowerCase().indexOf(t) >= 0; })) { at = k; show.textContent = "Record " + (k + 1) + ": " + l.r[k].join(", "); return; } } show.textContent = "This word is not in the list."; });
        b.btn("Close", false, function () { b.close(); p.env.changed(); });
      });
    }
    if (has("mmcheck") || has("mmmail")) { r = p.row("Preview Results and Finish"); }
    if (has("mmcheck")) {
      p.button(r, "mmchk", "Check for Errors", function () {
        if (!list()) { return; }
        p.form("Checking and Reporting Errors", [{ k: "h", label: "How do you want to check?", type: "pick", v: "sim", opts: [["sim", "Simulate the merge and report errors in a new document"], ["pause", "Complete the merge, pausing to report each error as it occurs"], ["all", "Complete the merge without pausing. Report errors in a new document"]] }], function () {
          var bad = X.badFields(env.paras, jobs()), b;
          if (!bad.length) { jobs().chkok = true; p.did("No mail merge errors have been found. Word does not look at empty or wrong data, so look at the letters too."); return; }
          jobs().chkok = false; b = p.box("Invalid Merge Field", "This merge field is used in the letter, but it is not in the list. Remove it, or choose the right field."); b.head("Field in the letter: " + bad[0]); b.pick("to", "Use this field from the list", jobs().list.f.map(function (f) { return [f.replace(/ /g, "_"), f]; }));
          b.btn("OK", true, function () { var t = b.get.to.value; b.close(); p.keep(X.swapField(env.paras, bad[0], t), bad[0] + " is " + t + " now. Check for errors again."); }); b.btn("Cancel", false, b.close);
        });
      });
    }
    if (has("mmmail")) {
      p.button(r, "mmmail", "Send Email Messages", function () {
        var l = list(), m = jobs().mail || {}; if (!l) { return; }
        p.form("Merge to E-mail", [{ k: "to", label: "To", type: "pick", v: m.to || l.f[0], opts: l.f.map(function (f) { return [f, f]; }), sub: "Message options" }, { k: "sub", label: "Subject line", type: "text", v: m.sub || "", wide: true }, { k: "fmt", label: "Mail format", type: "pick", v: m.fmt || "html", opts: [["att", "Attachment"], ["html", "HTML"], ["text", "Plain text"]] }], function (v) {
          var b, j, bad; jobs().mail = { to: v.to, sub: v.sub.trim(), fmt: v.fmt }; j = X.mails(env.paras, jobs()); bad = j.filter(function (t) { return !/^\S+@\S+\.\S+$/.test(String(t)); }).length; p.env.changed(); b = p.box("Outbox: " + many(j.length, "message"), "This is for practice. Nothing is sent."); b.pick("box", "Messages", j.map(function (t, n) { return [String(n), (t || "(no address)") + "  |  " + (v.sub.trim() || "(no subject)")]; }), undefined, 7); b.msg(bad ? many(bad, "message") + " cannot go out: the address is missing or wrong." : ""); b.btn("Close", true, b.close); env.say(many(j.length, "message") + " in the Outbox.");
        });
      });
    }
  });
  // An envelope: "is": {size, ret, omit}
  MORE.checks.envelope = function (c, paras, ex) { var e = ex.jobs && ex.jobs.envl, g = W.setupOf(paras); if (!e) { return "is not an envelope yet"; } if (g.size !== c.is.size) { return "has the envelope size " + ENVS10[g.size][0].split(" ")[0]; } if ("ret" in c.is && (e.omit || K.loose(e.ret) !== K.loose(c.is.ret))) { return e.omit ? "has no return address" : "has another return address"; } return c.is.omit && !e.omit ? "has a return address" : ""; };
  MORE.checks.no_bad_fields = function (c, paras, ex) { var b = X.badFields(paras, ex.jobs || {}); return b.length ? "has a field that is not in the list: " + b[0] : c.checked && !(ex.jobs && ex.jobs.chkok) ? "was not checked for errors yet" : ""; };
  MORE.checks.mailed = function (c, paras, ex) { var m = ex.jobs && ex.jobs.mail, N = { html: "HTML", att: "Attachment", text: "Plain text" }, l; if (!m) { return "is not merged to e-mail yet"; } if (m.to !== c.is.to) { return "sends the messages to the field " + m.to; } if (m.sub !== c.is.sub) { return "has the subject line " + (m.sub ? q2(m.sub) : "(empty)"); } if (m.fmt !== c.is.fmt) { return "has the mail format " + N[m.fmt]; } l = X.mails(paras, ex.jobs); return l.some(function (t) { return !/^\S+@\S+\.\S+$/.test(String(t)); }) ? "has a message without a right address" : "n" in c && l.length !== c.n ? "has " + many(l.length, "message") : ""; };
  /* next part */
}());
