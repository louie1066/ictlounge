/* PowerPoint for IGCSE ICT (powerpoint-igcse/ pages): the parts of the slide editor that only this course needs.
   Load order: js/word-course.js, this file, js/powerpoint-course.js, js/py-course.js. js/powerpoint-course.js looks for window.PowerPointMore and works without it,
   so the PowerPoint Basic pages do not load this file.

   1. Import: Home > New Slide > Slides from Outline (Section 1)
   In a lesson, "deck" can have "files", the files that the learner can choose from. The deck needs the tools "new" and "layout", because the command is at the
   end of the New Slide list. generate.py checks the files (PPT_FILES).
     "files": [{"name": "volcano.txt", "text": "Volcanoes\n\tA volcano is an opening\n\t\tHot rock comes out"},
               {"name": "volcano.rtf", "look": "c:blue", "paras": [["Heading 1", "Volcanoes"], ["Heading 2", "A volcano is an opening"], ["Normal", "This line stays out"]]}]
   .txt: a line with no tab is the title of a new slide; one tab is a bullet, two tabs a sub-bullet.
   .rtf: Heading 1 is a title, Heading 2 a bullet, Heading 3 a sub-bullet. Other text stays out. With no Heading 1 or Heading 2 at all, every line is a slide. "look": the look that the headings
   bring with them (Home > Reset takes it away).
   The new slides come after the slide that is open, all with the layout Title and Content. What was there stays, so a new presentation keeps its empty first slide.
   Check "source": every slide of the file is there and no word has changed. "want": [["Volcanoes", ["A volcano is an opening", ...]], ...] (scripts/make_powerpoint_igcse_section1.py makes it from the file).
   Solution line: "[Slides from Outline: volcano.txt, after slide 1]". The slides themselves are in the solution too, so this line only tells the learner how they came there.

   2. The master slide (Section 2)
   A master is one short text, kept in the skin of every slide ("ma:..."), so saving, Undo, new slides and Reset treat it like a theme. It says only what is different from the theme:
     "t=f.times,s.40,b.1,c.darkblue,al.center;1=k.square;2=i.1,k.dash;bg=paleyellow;title.t=c.red"
   t: the title, 1 to 3: the levels of text, bg: the background (a key of BACKS). title.t: the title of one layout only (a layout master).
   f: font, s: size, c: colour, al: left, center or right, b, i, u: 1, k: bullet, a key of BULLETS.
   In a lesson: "deck": {"master": "t=c.red", ...} and "tools": ["master"].
   Check "master": "want" is a master as text. The slide master must have all that it says, and no layout that is used can say something else. Check "follows": no slide has direct
   formatting ("slides": [2, 3], or all).
   Solution lines: "[Master, Title: Times New Roman, 40 pt, Bold, Dark Blue, Center]", "[Master, Second level: Italic, Dash bullet]", "[Master, Two Content layout, Title: Red]" (words as in
   lookWords(); "Not bold" takes bold away, "Theme look" takes all of it away) and "[Master, background: Pale Yellow]".
   Slides that are only shown (questions, notes): generate.py writes the master as data-ppt-ma on the slide, and showMasters() draws it. */
(function () {
  "use strict";

  var ROOT = typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : {}, NODE = typeof module !== "undefined" && typeof require === "function";
  function word() { return ROOT.WordCourse || (NODE ? require("./word-course.js") : null); }   // the other two files. Asked for when needed: js/powerpoint-course.js loads after this one
  function ppt() { return ROOT.PowerPointCourse || (NODE ? require("./powerpoint-course.js") : null); }
  var STYLE_LEVEL = { "Heading 1": 0, "Heading 2": 1, "Heading 3": 2 };

  function linesOf(file) {   // every line of a file: [{level (-1: it stays out), text, mark: the style name, or the number of tabs}]
    if (file.paras) {
      var styled = file.paras.some(function (p) { return p[0] === "Heading 1" || p[0] === "Heading 2"; });
      return file.paras.map(function (p) { return { level: !styled ? 0 : p[0] in STYLE_LEVEL ? STYLE_LEVEL[p[0]] : -1, text: p[1], mark: p[0] }; });
    }
    return String(file.text).split("\n").map(function (l) { var tabs = /^\t*/.exec(l)[0].length; return { level: Math.min(tabs, 3), text: l.slice(tabs), mark: tabs }; });
  }
  function slidesOf(file) {   // -> slides as in a lesson
    var out = [];
    linesOf(file).forEach(function (l) {
      if (l.level < 0) { return; }
      if (!l.level || !out.length) { out.push({ layout: "content", title: "", body: [] }); }
      var s = out[out.length - 1], line = { t: l.text };
      if (file.look && l.text) { line.look = file.look; }
      if (!l.level) { s.title = [line]; return; }
      if (l.level > 1) { line.f = "lv:" + Math.min(l.level - 1, 2); }
      s.body.push(line);
    });
    return out;
  }

  /* The Insert Outline box. kit: what js/powerpoint-course.js gives: files, box, button, elx, add(slides, words), close(), folder */
  function openOutline(kit) {
    var box = kit.box, elx = kit.elx, list = elx("div", "ppt-files"), look = elx("div", "ppt-file"), msg = elx("p", "wd-savebox-msg"), row = elx("p", "wd-savebox-buttons"), chosen = null;
    box.textContent = "";
    box.hidden = false;
    box.setAttribute("role", "group");
    box.setAttribute("aria-label", "Insert Outline");
    box.appendChild(elx("p", "wd-savebox-title", "Insert Outline"));
    box.appendChild(elx("p", "ppt-files-where", "Documents: choose a file to look at it, then click Insert."));
    list.setAttribute("role", "group");
    list.setAttribute("aria-label", "Files");
    look.hidden = true;
    look.setAttribute("aria-live", "polite");
    msg.setAttribute("role", "alert");
    kit.files.forEach(function (f) {
      var b = kit.button("wd-opt ppt-file-pick", f.name, function () { pick(f); });
      b.setAttribute("aria-pressed", "false");
      b.setAttribute("data-file", f.name);
      list.appendChild(b);
    });
    function pick(f) {
      chosen = f;
      msg.textContent = "";
      Array.prototype.forEach.call(list.children, function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-file") === f.name)); });
      look.innerHTML = fileHtml(f);
      look.hidden = false;
    }
    function go() {
      if (!chosen) { msg.textContent = "Choose a file first."; list.children[0].focus(); return; }
      var slides = slidesOf(chosen), n = slides.length;
      kit.close();
      kit.add(slides, n + (n === 1 ? " slide" : " slides") + " came in from " + chosen.name + ".");
    }
    row.appendChild(kit.button("quiz-button ppt-file-ok", "Insert", go));
    row.appendChild(kit.button("quiz-button pdf-secondary", "Cancel", kit.close));
    [list, look, msg, row].forEach(function (x) { box.appendChild(x); });
    box.onkeydown = function (e) { if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); kit.close(); } };
    list.children[0].focus({ preventScroll: true });
  }

  // The words of a file, with its tabs or its style names. ppt_file_html() in generate.py is the same
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function fileHtml(f) {
    return '<p class="ppt-file-name">' + esc(f.name) + "</p><ul>" + linesOf(f).map(function (l) {
      var mark = f.paras ? '<span class="ppt-file-style">' + esc(l.mark) + "</span>" : new Array(l.mark + 1).join('<span class="ppt-file-tab"><span class="visually-hidden">Tab </span><span aria-hidden="true">\u2192</span></span>');
      return "<li>" + mark + "<span>" + (l.text ? esc(l.text) : '<em class="ppt-file-empty">(empty line)</em>') + "</span></li>";
    }).join("") + "</ul>";
  }

  /* ---------- 2. The master slide ---------- */
  var BULLETS = { dot: ["Dot", "\\2022"], square: ["Square", "\\25AA"], dash: ["Dash", "\\2013"], arrow: ["Arrow", "\\27A2"], tick: ["Tick", "\\2713"], none: ["None", ""] };
  var FONTS = { aptos: ["Aptos", 'Aptos, Calibri, Carlito, "Segoe UI", Arial, sans-serif'], arial: ["Arial", "Arial, Helvetica, sans-serif"], calibri: ["Calibri", "Calibri, Carlito, sans-serif"],
    comic: ["Comic Sans MS", '"Comic Sans MS", "Comic Neue", "Chalkboard SE", cursive'], georgia: ["Georgia", 'Georgia, "Noto Serif", serif'], impact: ["Impact", 'Impact, "Arial Narrow", "Roboto Condensed", sans-serif'],
    times: ["Times New Roman", '"Times New Roman", Times, serif'], verdana: ["Verdana", 'Verdana, "DejaVu Sans", sans-serif'] };   // as .wd-f-... in css/styles.css
  var LAYS = ["title", "content", "section", "two", "only"], KEYS = ["t", "1", "2", "3"], PROPS = ["f", "s", "b", "i", "u", "c", "al", "k"];
  var KEY_NAMES = { t: "Title", 1: "First level", 2: "Second level", 3: "Third level" }, COLOURS = ["auto", "white", "darkred", "red", "orange", "yellow", "lightgreen", "green", "lightblue", "blue", "darkblue", "purple", "lightgrey"], LAY_NAMES = { title: "Title Slide", content: "Title and Content", section: "Section Header", two: "Two Content", only: "Title Only" };

  function keyName(lay, k) { return k === "1" && lay === "title" ? "Subtitle" : k === "1" && lay === "section" ? "Text" : KEY_NAMES[k]; }

  function readMaster(ma) {   // -> {"t": {f, s, ...}, "1": {...}, "title.t": {...}, bg: ""}
    var o = { bg: "" };
    String(ma || "").split(";").forEach(function (x) {
      var i = x.indexOf("="), k = x.slice(0, i), v = x.slice(i + 1), key = k.split(".");
      if (k === "bg") { o.bg = v; return; }
      if (i < 0 || KEYS.indexOf(key[key.length - 1]) < 0 || key.length > 2 || key.length === 2 && LAYS.indexOf(key[0]) < 0) { return; }
      v.split(",").forEach(function (y) { var j = y.indexOf("."), p = y.slice(0, j), w = y.slice(j + 1); if (PROPS.indexOf(p) >= 0 && /^[a-z0-9]+$/.test(w)) { (o[k] = o[k] || {})[p] = w; } });
    });
    return o;
  }
  function writeMaster(o) {   // always in the same order, so two masters can be compared as text
    var out = [];
    [""].concat(LAYS).forEach(function (l) { KEYS.forEach(function (k) { var x = o[(l ? l + "." : "") + k], v = x ? PROPS.filter(function (p) { return x[p]; }).map(function (p) { return p + "." + x[p]; }).join(",") : ""; if (v) { out.push((l ? l + "." : "") + k + "=" + v); } }); });
    return out.concat(o.bg ? ["bg=" + o.bg] : []).join(";");
  }
  function tidyMaster(ma) { return writeMaster(readMaster(ma)); }
  function changeMaster(ma, key, set) { var o = readMaster(ma); if (key === "bg") { o.bg = set; } else { o[key] = Object.assign({}, o[key], set); } return writeMaster(o); }
  /* What a line gets. The master says it for every layout, and a layout master can say something else. As in PowerPoint, some layouts have a look of their own that the slide master does not change:
     the big headings of Title Slide and Section Header, the size of the words under them, the centred Title Slide, and the grey words of Section Header */
  function masterLook(ma, lay, b, lv) {
    var o = readMaster(ma), under = b === "subtitle" || lay === "section" && b !== "title", k = b === "title" ? "t" : under ? "1" : String(lv + 1), base = Object.assign({}, o[k]);
    if (lay === "title" || lay === "section") { delete base.s; delete base.al; }
    if (under || b === "title") { delete base.k; }
    if (lay === "section" && under) { delete base.c; }
    return Object.assign(base, o[lay + "." + k]);
  }

  var made = {};   // the style rules of each master, made once
  function masterClass(ma) {
    if (!made[ma]) {
      made[ma] = "ppt-ma-" + (Object.keys(made).length + 1);
      if (typeof document !== "undefined") { var st = document.createElement("style"); st.textContent = masterCss(ma, "." + made[ma]); document.head.appendChild(st); }
    }
    return " " + made[ma];
  }
  function lookCss(l, sizes) {
    return (l.f && FONTS[l.f] ? "font-family:" + FONTS[l.f][1] + ";" : "") + (l.s && sizes ? "font-size:" + Math.round(l.s / 9.6 * 1000) / 1000 + "cqw;" : "") + (l.b ? "font-weight:700;" : "") + (l.i ? "font-style:italic;" : "") +
      (l.u ? "text-decoration:underline;" : "") + (l.c ? "color:" + HEX(l.c) + ";" : "") + (l.al ? "text-align:" + l.al + ";" : "");
  }
  function HEX(c) { return word().formatOf("c:" + c).hex; }
  function masterCss(ma, C) {
    var css = "", bg = readMaster(ma).bg;
    function rule(sel, body) { if (body) { css += sel + "{" + body + "}\n"; } }
    if (bg) { rule(C + ':not([class*="ppt-bg-"])', "--ppt-back:" + BACK_HEX(bg)); }
    LAYS.forEach(function (lay) {
      ["title", "subtitle", "body", "body2"].forEach(function (b) {
        if ((b === "subtitle") !== (lay === "title") && b !== "title" || lay === "only" && b !== "title" || b === "body2" && lay !== "two") { return; }
        var box = " .ppt-box-" + b + ".ppt-in-" + lay, one = b === "title" || b === "subtitle" || lay === "section";
        (one ? [0] : [0, 1, 2]).forEach(function (lv) {
          var l = masterLook(ma, lay, b, lv), not = lv ? "" : ":not(.ppt-lv-1,.ppt-lv-2)", notW = lv ? "" : ":not(.wd-lv-1,.wd-lv-2)", mark = l.k && BULLETS[l.k];
          var a = ".ppt-slide" + C + box + " .ppt-line" + (lv ? ".ppt-lv-" + lv : not), w = " .ppt-ed.is-rich .wd-page .wd-p" + (lv ? ".wd-lv-" + lv : notW), e = ".ppt-slide" + C + box + w;
          rule(a + "," + e, lookCss(l, true));
          if (mark) { rule(a + ":not(.is-empty,.ppt-plain)::before," + e + ":not(.is-empty)::before", l.k === "none" ? "content:none" : 'content:"' + mark[1] + '"'); if (l.k === "none") { rule(a + "," + e, "padding-left:0"); } }
          if (lay === "content" || lay === "title" && b === "subtitle") { rule(".ppt-panel" + C + " .ppt-ed-" + b + ".is-rich .wd-page .wd-p" + (lv ? ".wd-lv-" + lv : notW), lookCss(l, false)); }   // the typing box on phones
        });
      });
    });
    return css;
  }
  function BACK_HEX(k) { var P = ppt(); return P && P.BACKS[k] ? P.BACKS[k][1] : "#ffffff"; }

  function wordFor(p, v) {   // "Times New Roman", "40 pt", "Bold", "Dark Blue", "Center", "Dash bullet"
    return p === "f" ? FONTS[v][0] : p === "s" ? v + " pt" : p === "c" ? word().formatOf("c:" + v).colour : p === "al" ? { left: "Align Left", center: "Center", right: "Align Right" }[v] : p === "k" ? (v === "none" ? "No" : BULLETS[v][0]) + " bullet" : { b: "Bold", i: "Italic", u: "Underline" }[p];
  }
  function lookWords(x) { return PROPS.filter(function (p) { return x[p]; }).map(function (p) { return wordFor(p, x[p]); }).join(", "); }
  function readWord(w) {   // the other way round -> {f: "times"}, or null
    var m = /^(\d+) pt$/.exec(w), out = null;
    if (m) { return { s: m[1] }; }
    if ((m = /^Not (bold|italic|underline)$/.exec(w))) { out = {}; out[m[1].charAt(0)] = ""; return out; }
    [["f", Object.keys(FONTS)], ["c", COLOURS], ["al", ["left", "center", "right"]], ["k", Object.keys(BULLETS)], ["b", ["1"]], ["i", ["1"]], ["u", ["1"]]].forEach(function (x) {
      x[1].forEach(function (v) { if (!out && wordFor(x[0], v) === w) { out = {}; out[x[0]] = v === "auto" ? "" : v; } });
    });
    return out;
  }
  function masterStep(l) {   // a solution line about the master -> what it does to a master, or null
    var m = /^\[Master, (?:(.+) layout, )?(.+?): (.+)\]$/.exec(l);
    if (!m) { return null; }
    var lay = m[1] ? LAYS.filter(function (x) { return LAY_NAMES[x] === m[1]; })[0] : "", key = KEYS.filter(function (k) { return keyName(lay, k) === m[2]; })[0], B = ppt().BACKS, back = Object.keys(B).filter(function (k) { return B[k][0] === m[3]; })[0], sets;
    if (m[2] === "background" && back) { return function (ma) { return changeMaster(ma, "bg", back); }; }
    sets = m[3] === "Theme look" ? [{ f: "", s: "", b: "", i: "", u: "", c: "", al: "", k: "" }] : m[3].split(", ").map(readWord);
    if (lay === undefined || !key || sets.indexOf(null) >= 0) { throw new Error("A solution line that is not understood: " + l); }
    return function (ma) { return sets.reduce(function (x, set) { return changeMaster(x, (lay ? lay + "." : "") + key, set); }, ma); };
  }

  /* Slide Master view. kit: what js/powerpoint-course.js gives. The masters are on the left (or above, on a phone) and the open one is beside them. A line is chosen on the slide or with the
     buttons above it, because a line on a phone is only a few pixels high. Every change goes to all the slides at once and is one step for Undo */
  function masterView(kit) {
    var elx = kit.elx, el = elx("div", "ppt-master"), list = elx("div", "ppt-master-list"), side = elx("div", "ppt-master-side"), slide = elx("div"), bar = elx("div", "ppt-master-bar"), pick = elx("div", "ppt-master-pick"), panel = elx("div", "ppt-master-colours"), msg = elx("p", "ppt-master-note"), lay = "", key = "t", on = false, open = "", C = {};
    el.hidden = true;
    pick.setAttribute("role", "group");
    pick.setAttribute("aria-label", "Line to change");
    [""].concat(LAYS).forEach(function (l) { var b = kit.button("ppt-master-thumb" + (l ? "" : " is-top"), null, function () { lay = l; open = ""; if (!KEYS.some(function (k) { return k === key && hasKey(k); })) { key = "t"; } draw(); }); b.setAttribute("data-master", l || "top"); list.appendChild(b); });
    KEYS.forEach(function (k) { var b = kit.button("wd-opt", KEY_NAMES[k], function () { key = k; open = ""; draw(); }); b.setAttribute("data-key", k); pick.appendChild(b); });
    function hasKey(k) { return !lay || k === "t" || (lay === "title" || lay === "section" ? k === "1" : lay !== "only"); }
    function sel(name, label, options, fn) {
      var w = elx("label", "ppt-master-field", label), s = elx("select");
      s.setAttribute("data-set", name);
      options.forEach(function (o) { var x = elx("option", null, o[1]); x.value = o[0]; s.appendChild(x); });
      s.addEventListener("change", function () { fn(s.value); });
      w.appendChild(s); bar.appendChild(w); C[name] = s;
    }
    function shades(name, label, options, fn) {   // a list with colour squares. options: [value, name, colour]
      var w = elx("div", "ppt-master-field"), b = kit.button("wd-opt", null, function () { open = open === name ? "" : name; draw(); if (open) { (panel.querySelector("[aria-pressed=true]") || panel.firstChild).focus({ preventScroll: true }); } });
      b.setAttribute("data-set", name);
      w.appendChild(elx("span", "", label)); w.appendChild(b); bar.appendChild(w);
      C[name] = b;
      b._draw = function (now) {
        var at = options.filter(function (o) { return o[0] === now; })[0] || options[0];
        shade(b, at[2], at[1]);
        b.appendChild(elx("span", "ppt-master-down"));
        b.setAttribute("aria-label", label + ": " + at[1]);
        b.setAttribute("aria-expanded", String(open === name));
        if (open !== name) { return; }
        panel.setAttribute("aria-label", label);
        options.forEach(function (o) {
          var x = kit.button("wd-opt", null, function () { open = ""; fn(o[0]); draw(); b.focus({ preventScroll: true }); });
          shade(x, o[2], o[1]);
          x.setAttribute("data-value", o[0]);
          x.setAttribute("aria-pressed", String(o === at));
          panel.appendChild(x);
        });
      };
    }
    function shade(b, hex, name) { var d = elx("span", "wd-dot"); b.textContent = ""; d.style.background = hex || "none"; b.appendChild(d); b.appendChild(elx("span", "", name)); }
    function put(p, v) { var set = {}; set[p] = v; kit.set(changeMaster(kit.now(), (lay ? lay + "." : "") + key, set), (lay ? LAY_NAMES[lay] + " layout" : "Slide master") + ", " + keyName(lay, key).toLowerCase() + ": " + (v ? lookWords(set) : "back to the theme") + "."); }
    sel("f", "Font", [["", "Theme font"]].concat(Object.keys(FONTS).map(function (f) { return [f, FONTS[f][0]]; })), function (v) { put("f", v); });
    sel("s", "Size", [["", "Usual"]].concat(kit.sizes.map(function (n) { return [String(n), n + " pt"]; })), function (v) { put("s", v); });
    shades("c", "Color", COLOURS.map(function (c) { return [c === "auto" ? "" : c, kit.hex(c).colour, c === "auto" ? "" : kit.hex(c).hex]; }), function (v) { put("c", v); });
    [["b", "Bold"], ["i", "Italic"], ["u", "Underline"]].forEach(function (x) { var b = kit.button("wd-rb wd-rb-" + x[1].toLowerCase(), null, function () { put(x[0], b.getAttribute("aria-pressed") === "true" ? "" : "1"); }); b.innerHTML = "<span>" + x[1].charAt(0) + "</span>"; b.title = x[1]; b.setAttribute("aria-label", x[1]); b.setAttribute("data-set", x[0]); bar.appendChild(b); C[x[0]] = b; });
    sel("al", "Align", [["", "Usual"], ["left", "Left"], ["center", "Center"], ["right", "Right"]], function (v) { put("al", v); });
    sel("k", "Bullets", [["", "Usual"]].concat(Object.keys(BULLETS).map(function (k) { return [k, BULLETS[k][0]]; })), function (v) { put("k", v); });
    shades("bg", "Background Styles", [["", "Theme", "#ffffff"]].concat(Object.keys(kit.backs).map(function (k) { return [k, kit.backs[k][0], kit.backs[k][1]]; })), function (v) { kit.set(changeMaster(kit.now(), "bg", v), "Background of every slide: " + (v ? kit.backs[v][0] : "the theme") + "."); });
    slide.addEventListener("click", function (e) { var l = e.target.closest(".ppt-line"); if (l) { key = l.getAttribute("data-key"); open = ""; draw(); } });
    var shut = kit.button("quiz-button ppt-master-close", "Close Master View", function () { toggle(); });
    panel.setAttribute("role", "group");
    [pick, bar, panel, slide, msg, shut].forEach(function (x) { side.appendChild(x); });
    el.appendChild(list); el.appendChild(side);

    function sample(l) {   // the slide that a master shows
      var t = { title: "Click to edit Master title style" }, levels = "Edit Master text styles\nSecond level\nThird level", f = [[0, ""], [0, "lv:1"], [0, "lv:2"]], a = l || "content";
      if (a === "title") { t.subtitle = "Click to edit Master subtitle style"; } else if (a === "section") { t.body = "Edit Master text styles"; } else if (a !== "only") { t.body = levels; if (a === "two") { t.body2 = levels; } }
      return kit.slide(a, t, a === "content" || a === "two" ? { body: f, body2: f } : {}, kit.now());
    }
    function draw() {
      if (!on) { return; }
      [""].concat(LAYS).forEach(function (l, i) {
        var s = sample(l), b = list.children[i];
        b.innerHTML = '<span class="ppt-slide' + kit.cls(s.skin) + '" aria-hidden="true">' + kit.html(s, false) + "</span><span>" + (l ? LAY_NAMES[l] + " layout" : "Slide master") + "</span>";
        b.setAttribute("aria-pressed", String(l === lay));
      });
      var s = sample(lay), at = readMaster(kit.now())[(lay ? lay + "." : "") + key] || {};
      slide.className = "ppt-slide ppt-master-slide" + kit.cls(s.skin);
      slide.innerHTML = kit.html(s, false);
      Array.prototype.forEach.call(slide.querySelectorAll(".ppt-line"), function (l) { var k = l.closest(".ppt-box-title") ? "t" : l.classList.contains("ppt-lv-1") ? "2" : l.classList.contains("ppt-lv-2") ? "3" : "1"; l.setAttribute("data-key", k); l.classList.toggle("is-picked", k === key); });
      Array.prototype.forEach.call(pick.children, function (b) { var k = b.getAttribute("data-key"); b.hidden = !hasKey(k); b.textContent = keyName(lay, k); b.setAttribute("aria-pressed", String(k === key)); });
      ["f", "s", "al", "k"].forEach(function (p) { C[p].value = at[p] || ""; });
      panel.textContent = "";
      panel.hidden = !open;
      C.c._draw(at.c || "");
      C.bg._draw(readMaster(kit.now()).bg);
      ["b", "i", "u"].forEach(function (p) { C[p].setAttribute("aria-pressed", String(!!at[p])); C[p].hidden = !!lay; });
      ["s", "al", "bg"].forEach(function (p) { C[p].parentNode.hidden = !!lay; });
      C.k.parentNode.hidden = !!lay || key === "t";
      msg.textContent = lay ? "This is a layout master. A change here reaches only slides with the layout " + LAY_NAMES[lay] + "." : "This is the slide master. Click a line on the slide, then choose its look. A change here reaches every slide.";
    }
    function toggle() {
      on = !on;
      if (on) { kit.open(); lay = ""; key = "t"; open = ""; }
      el.hidden = !on;
      kit.app.classList.toggle("is-master", on);
      kit.app.querySelector(".ppt-rb-master").setAttribute("aria-pressed", String(on));
      if (on) { draw(); list.children[0].focus({ preventScroll: true }); } else { kit.close(); }
    }
    return { el: el, toggle: toggle, draw: draw, isOn: function () { return on; } };
  }

  /* Checks. t: helpers of js/powerpoint-course.js. -> "" when all is well, or what is wrong */
  var CHECKS = {
    source: function (c, st, t) {
      var used = [], wrong = "";
      c.want.some(function (w) {
        var at = -1;
        st.slides.some(function (s, i) { if (used.indexOf(i) < 0 && t.strict(s.text.title || "") === t.strict(w[0])) { at = i; } return at >= 0; });
        if (at < 0) { wrong = "The title " + t.shown(w[0]) + " is missing or has changed"; return true; }
        used.push(at);
        var have = [], s = st.slides[at];
        Object.keys(s.text).forEach(function (b) { if (b !== "title") { have = have.concat(s.text[b].split(/[\n\v]/).filter(function (x) { return x.trim(); }).map(t.strict)); } });
        w[1].some(function (l) { var k = have.indexOf(t.strict(l)); if (k < 0) { wrong = "On slide " + (at + 1) + ", the line " + t.shown(l) + " is missing or has changed"; } else { have.splice(k, 1); } return k < 0; });
        if (!wrong && have.length) { wrong = "Slide " + (at + 1) + " has a line that should not be there: " + t.shown(have[0]); }
        return !!wrong;
      });
      return wrong;
    },
    master: function (c, st) {
      var want = readMaster(c.want), have = readMaster((/(?:^| )ma:(\S+)/.exec(st.slides[0].skin) || ["", ""])[1]), wrong = "";   // every slide has the same master
      if (want.bg && have.bg !== want.bg) { return "On the slide master, the background should be " + ppt().BACKS[want.bg][0]; }
      Object.keys(want).some(function (k) {
        return k !== "bg" && Object.keys(want[k]).some(function (p) {
          var key = k.split("."), lay = key.length > 1 ? key[0] : "", other;
          if ((have[k] || {})[p] !== want[k][p]) { wrong = (lay ? "The " + LAY_NAMES[lay] + " layout" : "The slide master") + " still needs this: " + keyName(lay, key[key.length - 1]).toLowerCase() + ", " + wordFor(p, want[k][p]); return true; }
          other = lay ? [] : st.slides.map(function (s) { return s.lay; }).filter(function (l) { var x = have[l + "." + k]; return x && x[p] && x[p] !== want[k][p]; });
          if (other.length) { wrong = "The " + LAY_NAMES[other[0]] + " layout still has its own look (" + keyName(other[0], k).toLowerCase() + ": " + wordFor(p, have[other[0] + "." + k][p]) + ")"; }
          return !!wrong;
        });
      });
      return wrong;
    },
    follows: function (c, st) {
      var bad = st.slides.map(function (s, i) { return i + 1; }).filter(function (n) {
        var s = st.slides[n - 1];
        return (!c.slides || c.slides.indexOf(n) >= 0) && (/(^| )bg:/.test(s.skin) || Object.keys(s.fmt).some(function (b) { return s.fmt[b].some(function (x) { return x[0] || /al:|ls:|li:/.test(x[1]); }); }));
      });
      return bad.length > 1 ? "Slides " + bad.join(", ") + " have direct formatting" : bad.length ? "Slide " + bad[0] + " has direct formatting" : "";
    }
  };

  function showMasters() { document.querySelectorAll("[data-ppt-ma]").forEach(function (e) { e.className += masterClass(tidyMaster(e.getAttribute("data-ppt-ma"))); }); }
  if (typeof document !== "undefined") { document.addEventListener("DOMContentLoaded", showMasters); }   // this file is a "defer" script, so it runs before that

  var api = { masterStep: masterStep, tidyMaster: tidyMaster, readMaster: readMaster, changeMaster: changeMaster, masterLook: masterLook, masterClass: masterClass, masterBack: function (ma) { return readMaster(ma).bg; }, masterView: masterView, lookWords: lookWords, openOutline: openOutline, slidesOf: slidesOf, linesOf: linesOf, fileHtml: fileHtml, checks: CHECKS, isStep: function (l) { return /^\[Slides from Outline: .+, after slide \d+\]$/.test(l); } };
  ROOT.PowerPointMore = api;
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
