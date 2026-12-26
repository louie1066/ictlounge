/* PowerPoint Expert (powerpoint-expert/ pages): the boxes, objects and checks that only this course needs. The looks are in css/powerpoint-expert.css: ppx-...
   Load order: js/word-course.js, js/powerpoint-igcse.js, js/powerpoint-advanced.js, this file, js/powerpoint-vba.js, js/powerpoint-course.js, js/py-course.js.
   It uses the settings, panes and own objects of js/powerpoint-advanced.js (M.adv: set, pane, own), so saving, Undo and Reset work as there. See the top of that file first.

   Forms: a box with questions, for work that happens around the slides (a brief, a setting in Teams). "ad" of the deck has "fm": {"brief": {"title", "label": on the ribbon, "hint", "view": a picture from VIEW, "f": [[key, label, what, more]]}}.
     what: a list of answers, "text" (more: the longest text) or "tick". "adv": ["form:brief"] gives the box to a lesson. The answers are in "fv": {"brief": {key: value}}.
     Line: "[Form brief: who = Visitors; go = Yes]". Check "form": "of": "brief", "want": {key: value or list}, "words": {key: [words in it]}, "min": {key: number of words}, "why": {key: what to say when it is wrong}.
   Check "says": the text of a box ("slide", "box", "line") or of an object ("of") has the words "has" (a list in it: one of them), not those in "lacks", and "min" to "max" words.
   1. The Storyline box (Section 1): all the titles under each other. Line: "[Storyline: 2 = title / 3 = title]". Check "storyline": "slides": [2, 3], "min": words in each title, "has": {"3": ["seats"]}, "not": [titles that only name a topic].
   2. Brand templates (Section 2). Presentation: "bt" and "bs" the colours of titles and shapes as #rrggbb (Text 2 and Accent 1), "pal": [["Bean", "#5b3216"]] what the Eyedropper can pick, "ef" Embed fonts, "pr": {layout: {"Title": words, "Text": words}} prompt text,
      "brd": {"fo": theme fonts, "f": [fonts], "logo": own object, "at": [x, y], "min": pt, "fills": [colours]} the rules for the Brand Check. Object: "lk" Lock, "lc" the version of a logo.
      Lines: "[Set presentation: Titles #5b3216; Shapes #1f6b4a]", "[Replace Fonts: Impact with Arial]", "[Insert Logo, slide 2: 28, 1]" (x and y), "[Prompt text, Photo Left: Title = What do we see?]", "[Set Rectangle 1, slide 2: Lock on]".
      Checks: "pairs": "bt" and "bs": the smallest contrast; "fonts": "only": [fonts]; "prompt": "lay", "in": Title or Text, "has": [words]; "brand": nothing is wrong. */
(function () {
  "use strict";
  var ROOT = typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : {}, NODE = typeof module !== "undefined" && typeof require === "function";
  var M = NODE ? require("./powerpoint-advanced.js") : ROOT.PowerPointMore, A = M.adv, set = A.set, pane = A.pane, get = A.get, SET = A.SET, old = {};
  function ppt() { return ROOT.PowerPointCourse || (NODE ? require("./powerpoint-course.js") : null); }
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function tidy(t) { return String(t === undefined || t === null ? "" : t).replace(/\s+/g, " ").trim(); }
  function low(t) { return tidy(t).toLowerCase(); }
  function count(t) { return tidy(t) ? tidy(t).split(" ").filter(function (w) { return /[^\s\u2013\u2014-]/.test(w); }).length : 0; }
  function deckAd(st) { return Object.assign({}, st.adv, (st.did || {}).ad); }
  function has(text, w) { return low(text).indexOf(String(w).toLowerCase()) >= 0; }
  function copy(o) { return JSON.parse(JSON.stringify(o)); }

  /* More solution lines: STEPS for the slides, DIDS for the presentation, as in js/powerpoint-advanced.js */
  var STEPS = [], DIDS = [];
  old.slideStep = M.slideStep; old.didStep = M.didStep;
  M.slideStep = function (l) { var hit = null; STEPS.some(function (f) { hit = f(l); return !!hit; }); return hit || old.slideStep(l); };
  M.didStep = function (l) { var hit = null; DIDS.some(function (f) { hit = f(l); return !!hit; }); return hit || old.didStep(l); };
  function didAd(did, change) { return { ad: Object.assign({}, did.ad, change) }; }

  /* ---------- Forms ---------- */
  var VIEW = {};   // name: function (values, deck settings) -> html of a picture over the questions
  set("deck", "fm", "Boxes", { free: true });
  set("deck", "fv", "Answers", { free: true });
  function answers(ad, k) { return (get(ad, "fv") || {})[k] || {}; }
  function formPane(k) {
    var name = "form:" + k;
    if (A.PANES[name]) { return; }
    pane(name, "", "", { on: "deck", draw: function (a, body) {
      var ad = a.deck(), d = (get(ad, "fm") || {})[k], v = answers(ad, k), view;
      if (!d) { return; }
      if (d.hint) { body.appendChild(a.elx("p", "ppa-hint", d.hint)); }
      if (d.view && VIEW[d.view]) { view = a.elx("div", "ppa-wide ppx-view"); view.innerHTML = VIEW[d.view](v, ad); body.appendChild(view); }
      d.f.forEach(function (f) {
        var key = f[0], now = v[key], el, box;
        function put(x, words) { var all = copy(get(a.deck(), "fv") || {}); all[k] = all[k] || {}; if (x === "" || x === false) { delete all[k][key]; } else { all[k][key] = x; } a.putDeck({ fv: all }, words); }
        if (Array.isArray(f[2])) { el = a.field(body, f[1], a.select([["", "Choose"]].concat(f[2].map(function (o) { return [o, o]; })), now)); el.onchange = function () { put(el.value, f[1] + ": " + (el.value || "nothing") + "."); }; if (f[2].some(function (o) { return o.length > 26; }) || f[1].length > 34) { el.parentNode.classList.add("ppa-wide"); } }
        else if (f[2] === "tick") { el = a.input("checkbox", now); box = a.elx("label", "ppa-tick ppa-wide"); box.appendChild(el); box.appendChild(a.elx("span", null, f[1])); body.appendChild(box); el.onchange = function () { put(el.checked, f[1] + ": " + (el.checked ? "on" : "off") + "."); }; }
        else { el = a.field(body, f[1], a.input("text", now, { maxLength: f[3] || 80 })); el.parentNode.classList.add("ppa-wide"); el.onchange = function () { put(tidy(el.value), f[1] + " is written down."); }; }
        el.setAttribute("data-set", "f-" + key);
      });
    } });
  }
  old.advanced = M.advanced;
  M.advanced = function (kit) {
    (kit.cfg.adv || []).forEach(function (n) {
      if (n.indexOf("form:") !== 0) { return; }
      var d = (get(kit.cfg.ad || {}, "fm") || {})[n.slice(5)];
      formPane(n.slice(5));
      if (d) { A.PANES[n].label = d.label || d.title; A.PANES[n].title = d.title; }
    });
    return old.advanced(kit);
  };
  DIDS.push(function (l) {
    var m = /^\[Form ([\w-]+): (.+)\]$/.exec(l);
    return m && function (slides, did, ad) {
      var all = copy((did.ad || {}).fv || (ad || {}).fv || {});
      all[m[1]] = all[m[1]] || {};
      m[2].split("; ").forEach(function (x) { var i = x.indexOf(" = "), v = x.slice(i + 3); if (i < 0) { throw new Error("Not an answer: " + x); } all[m[1]][x.slice(0, i)] = v === "on" ? true : v; });
      return didAd(did, { fv: all });
    };
  });
  M.checks.form = function (c, st) {
    var ad = deckAd(st), d = (get(ad, "fm") || {})[c.of], v = answers(ad, c.of), start = st.adv && (get(st.adv, "fv") || {})[c.of] || {}, bad = "";
    function name(k) { return d.f.filter(function (f) { return f[0] === k; })[0][1].replace(/[?:]$/, ""); }
    function now(k) { return v[k] === undefined ? start[k] : v[k]; }
    Object.keys(c.want || {}).some(function (k) {
      var x = now(k), w = [].concat(c.want[k]);
      if (w.some(function (y) { return y === false ? !x : y === true ? x === true : low(x) === low(y); })) { return false; }
      bad = d.title + ", " + name(k) + ": " + (x === undefined || x === "" ? "there is no answer yet" : (c.why || {})[k] || (x === true ? "this should be off" : "\u201c" + x + "\u201d is not the best answer"));
      return true;
    });
    if (!bad) { Object.keys(c.words || {}).some(function (k) { var miss = c.words[k].filter(function (w) { return !has(now(k), w); })[0]; bad = miss ? d.title + ", " + name(k) + ": " + (tidy(now(k)) ? "the word " + miss + " is not there" : "nothing is written yet") : ""; return !!bad; }); }
    if (!bad) { Object.keys(c.min || {}).some(function (k) { var n = count(now(k)); bad = n < c.min[k] ? d.title + ", " + name(k) + ": " + (n ? "only " + n + (n === 1 ? " word" : " words") + ". Write at least " + c.min[k] : "nothing is written yet") : ""; return !!bad; }); }
    return bad;
  };

  M.checks.says = function (c, st, t) {
    var s = st.slides[c.slide - 1], text, who = "Slide " + c.slide + (c.box === "title" ? ", title" : c.line ? ", point " + c.line : ""), n, miss, k;
    if (!s) { return "There is no slide " + c.slide; }
    if (c.of) { k = t.find(s, c.of)[0]; if (k === undefined) { return "It is not on slide " + c.slide + " yet"; } text = s.pics[k].text || ""; who = ppt().objName(s.pics[k]) + ", slide " + c.slide; }
    else { text = s.text[c.box || "body"] || ""; if (c.line) { text = text.split("\n").filter(function (x) { return x.trim(); })[c.line - 1] || ""; } }
    n = count(text);
    if (!n) { return who + ": nothing is written yet"; }
    miss = (c.has || []).filter(function (w) { return ![].concat(w).some(function (x) { return has(text, x); }); })[0];
    if (miss) { return who + ": \u201c" + tidy(text).slice(0, 60) + "\u201d does not have " + [].concat(miss).join(" or "); }
    miss = (c.lacks || []).filter(function (w) { return has(text, w); })[0];
    if (miss) { return who + ": " + miss + " is still there"; }
    return n < (c.min || 1) ? who + " has " + n + (n === 1 ? " word" : " words") + ". It needs at least " + c.min : c.max && n > c.max ? who + " has " + n + " words. " + c.max + " are enough" : "";
  };

  /* ---------- 1. The Storyline box ---------- */
  function setTitle(s, t) { return "title" in s.text ? ppt().withText(s, "title", tidy(t)) : s; }
  pane("storyline", "Storyline", "Storyline: only the titles", {
    on: "slide", hint: "Read the titles from first to last. Do they tell the whole story? You can change them here. In PowerPoint, Outline View shows them.",
    draw: function (a, body) {
      var slides = a.st().slides;
      slides.forEach(function (s, i) {
        var el = a.field(body, "Slide " + (i + 1), a.input("text", tidy(s.text.title), { maxLength: 90 }));
        el.parentNode.classList.add("ppa-wide"); el.setAttribute("data-set", "story" + i);
        el.disabled = !("title" in s.text) || s.locks.indexOf("title") >= 0;
        el.onchange = function () { a.putSlides(a.st().slides.map(function (q, k) { return k === i ? setTitle(q, el.value) : q; }), "Slide " + (i + 1) + " has a new title."); };
      });
    }
  });
  STEPS.push(function (l) {   // "[Storyline: 2 = We need new seats / 3 = ...]"
    var m = /^\[Storyline: (.+)\]$/.exec(l);
    return m && function (slides) { var w = {}; m[1].split(" / ").forEach(function (x) { var p = /^(\d+) = (.+)$/.exec(x); w[p[1]] = p[2]; }); return slides.map(function (s, i) { return w[i + 1] ? setTitle(s, w[i + 1]) : s; }); };
  });
  M.checks.storyline = function (c, st) {
    var bad = "";
    (c.slides || st.slides.map(function (s, i) { return i + 1; })).some(function (n) {
      var s = st.slides[n - 1], t = s ? tidy(s.text.title) : "", who = "Slide " + n, need = ((c.has || {})[n] || []).filter(function (w) { return ![].concat(w).some(function (x) { return has(t, x); }); })[0];
      bad = !s ? "There is no slide " + n : !t ? who + " has no title" : (c.not || []).some(function (x) { return low(x) === low(t); }) ? who + ": \u201c" + t + "\u201d only names the topic" : count(t) < (c.min || 4) ? who + ": \u201c" + t + "\u201d has " + count(t) + (count(t) === 1 ? " word" : " words") + ". Write a short sentence" : need ? who + ": the title does not say " + [].concat(need)[0] + " yet" : "";
      return !!bad;
    });
    return bad;
  };

  /* ---------- 2. Brand templates ---------- */
  var PIECES = {};   // own drawings of a company: {name: [say, w, h, function (version) -> svg inside a box of 100 x 100]}
  function svgBox(inner, w, h) { return '<svg viewBox="0 0 ' + (w || 100) + " " + (h || 100) + '">' + inner + "</svg>"; }
  var FONTS = { aptos: "Aptos", arial: "Arial", calibri: "Calibri", comic: "Comic Sans MS", georgia: "Georgia", impact: "Impact", times: "Times New Roman", verdana: "Verdana" };
  function hex6(t) { var m = /^#?([0-9a-f]{6})$/i.exec(tidy(t)); return m ? "#" + m[1].toLowerCase() : ""; }
  function light(h) { return [1, 3, 5].map(function (i) { var v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }).reduce(function (n, v, i) { return n + v * [0.2126, 0.7152, 0.0722][i]; }, 0); }
  function ratio(a, b) { var x = light(a), y = light(b); return Math.floor((Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05) * 10) / 10; }
  set("deck", "bt", "Titles", { size: 7 });
  set("deck", "bs", "Shapes", { size: 7 });
  set("deck", "pal", "Colours to pick", { free: true });
  set("deck", "ef", "Embed fonts in the file", { tick: true });
  set("deck", "pr", "Prompt text", { free: true });
  set("deck", "brd", "Brand rules", { free: true });
  set("object", "lk", "Lock", { tick: true });
  set("object", "lc", "Version", { fits: function (p) { return !!PIECES[p.pic]; }, v: { full: "Full colour", white: "White", black: "Black" }, d: "full" });
  function piece(key, name, w, h, art) { PIECES[key] = art; A.own(key, name, w, h, function (p) { return svgBox(art(get(p.ad, "lc") || "full")); }); }
  function inks(v, a, b) { return v === "white" ? ["#ffffff", "#ffffff", "none"] : v === "black" ? ["#111827", "#111827", "none"] : [a, b, "#fff6e5"]; }
  piece("thlogo", "Thimble Hill logo", 4, 4, function (v) { var c = inks(v, "#5b3216", "#1f6b4a"); return '<circle cx="50" cy="50" r="46" fill="' + c[2] + '" stroke="' + c[0] + '" stroke-width="5"/><path d="M24 42H66L61 74H29Z" fill="' + c[0] + '"/><path d="M65 47C82 45 82 66 62 66" fill="none" stroke="' + c[0] + '" stroke-width="5"/><path d="M14 84C32 70 62 70 86 84" fill="none" stroke="' + c[1] + '" stroke-width="6"/><path d="M38 34C32 26 44 24 38 15M53 34C47 26 59 24 53 15" fill="none" stroke="' + c[1] + '" stroke-width="4"/>'; });
  piece("kflogo", "Kingfisher logo", 4, 4, function (v) { var c = inks(v, "#0b4f6c", "#c2410c"); return '<rect x="4" y="4" width="92" height="92" fill="' + (v === "full" ? "#ffffff" : "none") + '" stroke="' + c[0] + '" stroke-width="5"/><path d="M12 40L46 34C52 20 78 20 80 40C84 62 66 80 44 82C54 70 52 60 44 48Z" fill="' + c[0] + '"/><path d="M46 52C54 60 54 70 46 80C66 78 72 66 70 54Z" fill="' + c[1] + '"/><circle cx="64" cy="36" r="4" fill="' + (v === "white" ? "#0b4f6c" : "#ffffff") + '"/>'; });

  /* The colours: every colour that is used gets one rule in a style element */
  var RULES = {};
  function rule(cls, css) { if (RULES[cls] || typeof document === "undefined") { return; } RULES[cls] = true; var el = document.getElementById("ppx-rules"); if (!el) { el = document.createElement("style"); el.id = "ppx-rules"; document.head.appendChild(el); } el.appendChild(document.createTextNode(css.replace(/&/g, "." + cls) + "\n")); }
  old.deckLook = M.deckLook;
  M.deckLook = function (root, st, slideEl, s) {
    var ad = deckAd(st), t = hex6(get(ad, "bt")), b = hex6(get(ad, "bs")), pr = s.ex.ad && s.ex.ad.lay && (get(ad, "pr") || {})[s.ex.ad.lay];
    if (t) { rule("ppa-bt-_" + t.slice(1), "& .ppt-box-title, & .ppt-box-title .wd-page { color: " + t + "; }"); }
    if (b) { rule("ppa-bs-_" + b.slice(1), '& .ppt-shape path[fill="#156082"] { fill: ' + b + "; }"); }
    old.deckLook(root, st, slideEl, s);
    [["title", "Title"], ["body", "Text"]].forEach(function (x) { var el = slideEl.querySelector(".ppt-box-" + x[0] + "[data-prompt]"); if (el) { el.setAttribute("data-prompt", pr && pr[x[1]] || "Click to add " + x[1].toLowerCase()); } });
  };
  function rate(n, min) { return n + " : 1 " + (n >= min ? "\u2713 passes" : "\u2717 is too weak"); }
  VIEW.ratio = function (v) {   // a form with the colours t (text) and b (background). The answer ends with the colour code
    var t = hex6((v.t || "").slice(-7)), b = hex6((v.b || "").slice(-7));
    if (!t || !b) { return "<p>Choose two colours to see them together.</p>"; }
    return '<p class="ppx-sample" style="color:' + t + ";background:" + b + '"><strong>Fresh coffee, every day</strong><br>Text of 18 pt</p><p>Contrast: <strong>' + rate(ratio(t, b), 4.5) + "</strong> (4.5 : 1 is the smallest for normal text)</p>";
  };
  pane("brandcolours", "Brand Colors", "Slide Master: Colors > Customize Colors", {
    on: "deck", hint: "Type a colour code, or click a colour to pick it, as with the Eyedropper.",
    draw: function (a, body) {
      var ad = a.deck(), pal = get(ad, "pal") || [];
      [["bt", "Titles (Text 2)", "Titles on a white slide"], ["bs", "Shapes (Accent 1)", "White words on this shape"]].forEach(function (x) {
        var now = hex6(get(ad, x[0])), el = a.field(body, x[1], a.input("text", now, { maxLength: 7, spellcheck: false })), row = a.row(body), p;
        function put(v, w) { var c = {}; c[x[0]] = v; a.putDeck(c, w); }
        el.setAttribute("data-set", x[0]);
        el.onchange = function () { var h = hex6(el.value); if (!h && tidy(el.value)) { a.say("A colour code has # and six signs, such as #5b3216.", true); return; } put(h || null, x[1] + " is now " + (h || "the usual colour") + "."); };
        pal.forEach(function (q, i) { var b = a.btn(row, q[0], function () { put(hex6(q[1]), x[1] + " is now " + q[0] + ", " + q[1] + "."); }, x[0] + i); b.insertAdjacentHTML("afterbegin", '<i class="ppx-dot" style="background:' + esc(q[1]) + '"></i>'); });
        if (now) { p = a.elx("p", "ppa-hint", x[2] + ": " + rate(ratio(now, "#ffffff"), 4.5)); body.appendChild(p); }
      });
    }
  });
  M.checks.pairs = function (c, st) {
    var ad = deckAd(st), bad = "";
    ["bt", "bs"].some(function (k) { var h, n; if (!(k in c)) { return false; } h = hex6(get(ad, k)); n = h && ratio(h, "#ffffff"); bad = !h ? "There is no brand colour for the " + (k === "bt" ? "titles" : "shapes") + " yet" : n < c[k] ? "The colour " + h + " has a contrast of only " + n + " : 1 with white" : ""; return !!bad; });
    return bad;
  };

  /* Fonts */
  function eachLook(s, f) {   // f(look) -> a new look, for every part of every line
    var fmt = {};
    Object.keys(s.fmt).forEach(function (b) { fmt[b] = s.fmt[b].map(function (x) { return [Array.isArray(x[0]) ? x[0].map(function (p) { return [p[0], f(p[1])]; }) : x[0], x[1]]; }); });
    return fmt;
  }
  function fontsIn(slides) { var l = []; slides.forEach(function (s, i) { eachLook(s, function (k) { var m = /(?:^| )f:(\w+)/.exec(k); if (m) { var h = l.filter(function (x) { return x[0] === m[1]; })[0]; if (!h) { l.push([m[1], [i + 1]]); } else if (h[1].indexOf(i + 1) < 0) { h[1].push(i + 1); } } return k; }); }); return l; }
  function swapFont(slides, from, to) { return slides.map(function (s) { var n = false, fmt = eachLook(s, function (k) { if ((" " + k + " ").indexOf(" f:" + from + " ") < 0) { return k; } n = true; return k.split(" ").map(function (w) { return w === "f:" + from ? "f:" + to : w; }).join(" "); }); return n ? ppt().withFmt(s, fmt, s.pics) : s; }); }
  pane("fonts", "Replace Fonts", "Home > Replace > Replace Fonts", {
    on: "deck", hint: "It changes a font on every slide at once. Only fonts that somebody chose by hand are in the list.",
    draw: function (a, body) {
      var l = fontsIn(a.st().slides), from, to;
      if (!l.length) { body.appendChild(a.elx("p", "ppa-hint", "All the text uses the theme fonts. There is nothing to replace.")); }
      else {
        from = a.field(body, "Replace", a.select(l.map(function (x) { return [x[0], FONTS[x[0]] + " (slide " + x[1].join(", ") + ")"]; }), l[0][0])); from.setAttribute("data-set", "ffrom");
        to = a.field(body, "With", a.select(Object.keys(FONTS).map(function (k) { return [k, FONTS[k]]; }), a.kit.cfg._fto || "arial")); to.setAttribute("data-set", "fto"); to.onchange = function () { a.kit.cfg._fto = to.value; };
        a.btn(a.row(body), "Replace", function () { a.putSlides(swapFont(a.st().slides, from.value, to.value), FONTS[from.value] + " is now " + FONTS[to.value] + " on every slide."); }, "fgo");
      }
      a.control(body, "ef", get(a.deck(), "ef"), function (v) { a.putDeck({ ef: v }, "Embed fonts in the file: " + (v ? "on" : "off") + "."); });
    }
  });
  function fontKey(n) { var k = Object.keys(FONTS).filter(function (x) { return FONTS[x] === n; })[0]; if (!k) { throw new Error("No such font: " + n); } return k; }
  M.checks.fonts = function (c, st) { var x = fontsIn(st.slides).filter(function (f) { return c.only.indexOf(f[0]) < 0; })[0]; return x ? FONTS[x[0]] + " is still on slide " + x[1].join(", ") : ""; };

  /* Lock: a locked object keeps its place, and it cannot be deleted. The change itself comes from js/powerpoint-course.js, so it is taken back here */
  pane("lock", "Lock", "Selection Pane: Lock", { on: "object", hint: "A locked object cannot be moved, resized or deleted. Unlock it first.", keys: ["lk"] });
  old.relink = M.relink;
  M.relink = function (was, now) {
    var block = now._block, out = now.map(function (s) {
      var o = was.filter(function (x) { return x.id === s.id; })[0], pics, names, touched = false;
      if (!o || o === s || !o.pics.some(function (p) { return p.ad && p.ad.lk; })) { return s; }
      pics = s.pics.slice(); names = pics.map(function (p) { return ppt().objName(p); });
      o.pics.forEach(function (p, i) {
        var k = names.indexOf(ppt().objName(p)), q = pics[k];
        if (!p.ad || !p.ad.lk || q === p) { return; }
        if (k < 0) { pics.splice(Math.min(i, pics.length), 0, p); names.splice(Math.min(i, names.length), 0, ppt().objName(p)); touched = true; }
        else if (q.ad && q.ad.lk && ["x", "y", "w", "h", "text", "fill"].some(function (v) { return q[v] !== p[v]; })) { pics[k] = p; touched = true; }
      });
      return touched ? ppt().withPics(s, pics) : s;
    });
    if (out.every(function (s, i) { return s === now[i]; })) { out = now; } else if (block) { out._block = block; }
    return old.relink(was, out);
  };

  /* Logo, prompt text and the Brand Check */
  function logoOf(ad) { return (get(ad, "brd") || {}).logo || "thlogo"; }
  function putLogo(s, key, x, y) { var t = ppt().withPics(s, s.pics.concat([ppt().startSlide({ layout: "only", pics: [{ pic: key }] }, 0).pics[0]])), i = t.pics.length - 1; return ppt().withPics(t, t.pics.map(function (p, k) { return k === i ? ppt().picWith(p, { x: x, y: y, alt: (key === "kflogo" ? "Kingfisher" : "Thimble Hill") + " logo" }) : p; })); }
  function logoSpot(ad) { return (get(ad, "brd") || {}).at || [29, 0.8]; }
  pane("logo", "Logo", "Insert the logo", {
    on: "slide", hint: "The logo comes in the place that the brand guide gives.",
    draw: function (a, body) {
      var s = a.here(), key = logoOf(a.deck()), i = s.pics.map(function (p) { return p.pic; }).indexOf(key), n = a.st().at, at = logoSpot(a.deck());
      if (i < 0) { a.btn(a.row(body), "Insert Logo", function () { a.putSlides(a.st().slides.map(function (q, k) { return k === n ? putLogo(q, key, at[0], at[1]) : q; }), "The logo is on the slide."); }, "logoin"); return; }
      a.control(body, "lc", get(s.pics[i].ad, "lc"), function (v) { a.obj(i, { lc: v }, "Version of the logo: " + v + "."); });
      a.btn(a.row(body), "Put It in Its Place", function () { a.putSlides(a.st().slides.map(function (q, k) { return k === n ? ppt().withPics(q, q.pics.map(function (p, j) { return j === i ? ppt().picWith(p, { x: at[0], y: at[1], w: 4, h: 4 }) : p; })) : q; }), "The logo has its right size and place."); }, "logofix");
    }
  });
  pane("prompt", "Prompt Text", "Slide Master: prompt text of a layout", {
    on: "deck", hint: "Write what belongs in each box. People see it until they type.",
    draw: function (a, body) {
      var lays = get(a.deck(), "lays") || [], cfg = a.kit.cfg, k = Math.max(0, Math.min(lays.length - 1, cfg._pl || 0)), l = lays[k], pr = copy(get(a.deck(), "pr") || {}), pick;
      if (!l) { body.appendChild(a.elx("p", "ppa-hint", "There are no layouts of your own yet.")); return; }
      pick = a.field(body, "Layout", a.select(lays.map(function (x, i) { return [i, x.n]; }), k)); pick.setAttribute("data-set", "prlay"); pick.onchange = function () { cfg._pl = Number(pick.value); a.again(); };
      ["Title"].concat(l.ph.some(function (p) { return p[0] !== "Picture"; }) ? ["Text"] : []).forEach(function (b) {
        var el = a.field(body, "Prompt in the box " + b, a.input("text", (pr[l.n] || {})[b] || "", { maxLength: 60, placeholder: "Click to add " + b.toLowerCase() })); el.parentNode.classList.add("ppa-wide"); el.setAttribute("data-set", "pr" + b);
        el.onchange = function () { pr[l.n] = pr[l.n] || {}; if (tidy(el.value)) { pr[l.n][b] = tidy(el.value); } else { delete pr[l.n][b]; } a.putDeck({ pr: pr }, "The box " + b + " has a new prompt."); };
      });
    }
  });
  M.checks.prompt = function (c, st) { var t = ((get(deckAd(st), "pr") || {})[c.lay] || {})[c["in"]], miss = (c.has || []).filter(function (w) { return !has(t, w); })[0]; return !t ? "The box " + c["in"] + " of the layout " + c.lay + " has no prompt text yet" : miss ? "The prompt is \u201c" + t + "\u201d. It does not have " + miss : count(t) < (c.min || 1) ? "The prompt \u201c" + t + "\u201d is very short" : ""; };
  function brandIssues(st) {
    var ad = deckAd(st), r = get(ad, "brd") || {}, l = [];
    st.slides.forEach(function (s, i) {
      var who = "Slide " + (i + 1) + ": ", skin = ppt().readSkin(s.skin), logos = s.pics.filter(function (p) { return p.pic === r.logo; }), small = 0, own = false;
      if (r.fo && skin.fo !== r.fo) { l.push(who + "it does not have the theme fonts of the brand"); }
      fontsIn([s]).forEach(function (f) { if ((r.f || []).indexOf(f[0]) < 0) { l.push(who + "the font " + FONTS[f[0]] + " is not in the brand guide"); } });
      ((s.fmt.title || [])[0] && Array.isArray(s.fmt.title[0][0]) ? s.fmt.title[0][0] : []).forEach(function (p) { if (/(^| )c:/.test(p[1])) { own = true; } });
      if (own) { l.push(who + "the title has a colour of its own"); }
      eachLook(s, function (k) { var m = /(?:^| )s:(\d+)/.exec(k); if (m && Number(m[1]) < (r.min || 18)) { small = m[1]; } return k; });
      if (small) { l.push(who + "text of " + small + " pt is too small. " + (r.min || 18) + " pt is the smallest"); }
      if (r.logo) { if (!logos.length) { l.push(who + "the logo is missing"); } else if (logos.length > 1) { l.push(who + "there are two logos"); } else if (Math.abs(logos[0].w - logos[0].h) > 0.06) { l.push(who + "the logo is stretched"); } else if (r.at && (Math.abs(logos[0].x - r.at[0]) > 0.06 || Math.abs(logos[0].y - r.at[1]) > 0.06)) { l.push(who + "the logo is not in its place"); } }
      s.pics.forEach(function (p) { if (r.fills && p.shape && p.fill && !M.isLine(p) && r.fills.indexOf(p.fill) < 0) { l.push(who + ppt().objName(p) + " has a colour that is not in the brand guide"); } });
    });
    return l;
  }
  pane("brandcheck", "Brand Check", "Brand Check", {
    on: "deck", hint: "A list for this course. In PowerPoint you compare the slides with the brand guide yourself.",
    draw: function (a, body) {
      var l = brandIssues(a.kit.full()), ul = a.elx("ul", "ppa-list ppa-wide");
      if (!l.length) { body.appendChild(a.elx("p", "ppa-hint", "\u2713 Everything follows the brand guide.")); return; }
      l.forEach(function (t) { ul.appendChild(a.elx("li", null, t)); }); body.appendChild(ul);
    }
  });
  M.checks.brand = function (c, st) { var l = brandIssues(st); return l.length ? l[0] + (l.length > 1 ? ". There " + (l.length === 2 ? "is 1 more problem" : "are " + (l.length - 1) + " more problems") : "") : ""; };
  STEPS.push(function (l) {
    var m;
    if ((m = /^\[Replace Fonts: (.+) with (.+)\]$/.exec(l))) { return function (slides) { return swapFont(slides, fontKey(m[1]), fontKey(m[2])); }; }
    if ((m = /^\[Insert Logo, slide (\d+): ([\d.]+), ([\d.]+)\]$/.exec(l))) { return function (slides, ad) { return slides.map(function (s, i) { return i === m[1] - 1 ? putLogo(s, logoOf(ad || {}), Number(m[2]), Number(m[3])) : s; }); }; }
    if ((m = /^\[Place Logo, slide (\d+): ([\d.]+), ([\d.]+)\]$/.exec(l))) { return function (slides) { return slides.map(function (s, i) { return i === m[1] - 1 ? ppt().withPics(s, s.pics.map(function (p) { return PIECES[p.pic] ? ppt().picWith(p, { x: Number(m[2]), y: Number(m[3]), w: 4, h: 4 }) : p; })) : s; }); }; }
    return null;
  });
  DIDS.push(function (l) { var m = /^\[Prompt text, (.+): (Title|Text) = (.+)\]$/.exec(l); return m && function (slides, did, ad) { var pr = copy((did.ad || {}).pr || (ad || {}).pr || {}); pr[m[1]] = pr[m[1]] || {}; pr[m[1]][m[2]] = m[3]; return didAd(did, { pr: pr }); }; });

  M.exp = { STEPS: STEPS, DIDS: DIDS, VIEW: VIEW, didAd: didAd, deckAd: deckAd, esc: esc, tidy: tidy, low: low, count: count, has: has, copy: copy, ppt: ppt, svgBox: svgBox, piece: piece, rule: rule, ratio: ratio, eachLook: eachLook };
  if (NODE) { module.exports = M; }
}());
