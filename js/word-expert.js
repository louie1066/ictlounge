/* Word Expert (word-expert/ pages, built by generate.py from content/word-expert): Microsoft's MO-111 skills for the Word-style page of js/word-course.js.
   It loads after js/word-advanced.js and before js/word-course.js. No other course loads this file. Its styles are in css/word-expert.css.

   Every part adds its buttons with part(fn) and its checks to MORE.checks. What a learner sets in a box (not on the page itself) is kept in "jobs", so it is saved with the page.
   The check "state" reads any of it: {"k": "lang.ui", "is": "es"}, or "has" and "lacks" for a list. "says" gives names for values.

   Parts of this file, and the words for "tools":
   1. Settings and languages: "qat" (Quick Access Toolbar), "opttabs" (Customize Ribbon), "normfont" (Font box with Set As Default, New), "proof" (Set Proofing Language), "langopt" (Language options), "translate", "rtl"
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
      keep: function (next, t) { next.styled = true; var ok = env.swapKeep(next); env.draw(); env.showSel(); if (t) { env.say(t); } return ok; },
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
      p.menu(r, "qatm", "Customize Quick Access Toolbar", function () {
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
      b.pick("to", "Customize Quick Access Toolbar", ["For all documents (default)", "For this document"]);
      mine = b.pick("mine", "On the toolbar", l, undefined, 6);
      from.addEventListener("change", function () { b.fill(cmd, CMDS[from.value]); });
      b.btn("Add >>", false, function () { if (!cmd.value) { b.msg("Choose a command first."); return; } if (l.indexOf(cmd.value) < 0) { l.push(cmd.value); } b.msg(""); b.fill(mine, l, cmd.value); });
      b.btn("<< Remove", false, function () { if (!mine.value) { b.msg("Choose a command on the toolbar first."); return; } l = l.filter(function (x) { return x !== mine.value; }); b.msg(""); b.fill(mine, l); });
      b.btn("OK", true, function () { b.close(); jobs().qatfor = b.get.to.value === "For this document" ? "doc" : "all"; setQat(l, "Your toolbar has " + many(l.length, "button") + " now."); });
      b.btn("Cancel", false, b.close);
    }
    function tabs() { return jobs().tabs || ["Home", "Insert", "Draw", "Design", "Layout", "References", "Mailings", "Review", "View"]; }
    if (has("opttabs")) {
      p.button(p.row("File > Options"), "opttabs", "Customize Ribbon", function () {
        p.form("Word Options: Customize Ribbon", TABS.en.map(function (t, k) { return { k: "t" + k, label: t, type: "tick", v: tabs().indexOf(t) >= 0, sub: k ? "" : "Main Tabs" }; }), function (v) { jobs().tabs = TABS.en.filter(function (t, k) { return v["t" + k]; }); p.did("The ribbon shows " + many(jobs().tabs.length, "tab") + " now."); }, { name: "opttabs" });
      });
    }
    if (has("normfont")) {
      var f = p.row("Font"), fonts = Object.keys(K.FONTS).filter(function (k) { return !/^(hd|bd)$/.test(k); });
      p.button(f, "fontbox", "Font box", function () {
        var d = K.readLook(K.styleDef(env.paras, "normal").l), b = p.box("Font");
        b.pick("f", "Font", fonts.map(function (k) { return [k, K.FONTS[k]]; }), d.f || "aptos");
        b.pick("s", "Size", [10, 11, 12, 14, 16].map(String), String(d.s || 12));
        b.pick("c", "Font color", Object.keys(K.COLOURS).filter(function (k) { return /^(auto|darkblue|darkred|purple|blue)$/.test(k); }).map(function (k) { return [k, K.COLOURS[k][0]]; }), d.c || "auto");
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
  /* next part */
}());
