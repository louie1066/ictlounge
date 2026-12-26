/* Word Expert (word-expert/ pages, built by generate.py from content/word-expert): Microsoft's MO-111 skills for the Word-style page of js/word-course.js.
   It loads after js/word-advanced.js and before js/word-course.js. No other course loads this file. Its styles are in css/word-expert.css.

   Every part adds its buttons with part(fn) and its checks to MORE.checks. What a learner sets in a box (not on the page itself) is kept in "jobs", so it is saved with the page.
   The check "state" reads any of it: {"k": "lang.ui", "is": "es"}, or "has" and "lacks" for a list. "says" gives names for values.

   Parts of this file, and the words for "tools":
   1. Settings and languages: "qat" (Quick Access Toolbar), "opttabs" (Customize Ribbon), "normfont" (Font box with Set As Default, New), "proof" (Set Proofing Language), "langopt" (Language options), "translate", "rtl"
   2. Versions and protection: "versions" (with "versions": [{"when", "by", "paras"}]), "compare" (with "docs": {"a.docx": {"paras", "by"}}), "textfile" (with "src": {"rules.docx": [lines]}), "except" (with "cc", "protect"), "encrypt", "inspect", "a11y"
   3. Find, replace and paste: "findx" (Find and Replace with special characters, wildcards and formats), "pasteopts" (with "clip": {"from", "paras", "styles"}: what is on the clipboard)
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
      list(b, l.map(function (x) { return [x.t + ": " + K.short(x.on), { alt: "Add a description", head: "Use first row as header", color: "Change the font color" }[x.k], function () { if (x.k !== "alt") { fix(x.k, x.n, "", "Repaired."); return; } p.form("Alt Text", [{ k: "a", label: "Describe the picture", type: "text", v: "", wide: true }], function (v) { fix("alt", x.n, v.a.trim(), "The picture has a description."); }, { check: function (v) { return v.a.trim() ? "" : "Type a description."; } }); }]; }));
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
  var LOOKF2 = { b: [{ b: true }, "Bold"], nb: [{ b: false }, "Not Bold"], i: [{ i: true }, "Italic"], ni: [{ i: false }, "Not Italic"], u: [{ u: true }, "Underline"], nu: [{ u: false }, "No underline"], "c:red": [{ c: "red" }, "Font color: Red"], "c:darkblue": [{ c: "darkblue" }, "Font color: Dark Blue"], "h:yellow": [{ h: "yellow" }, "Highlight"], "h:none": [{ h: "none" }, "No highlight"] };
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
  /* next part */
}());
