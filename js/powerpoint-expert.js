/* PowerPoint Expert (powerpoint-expert/ pages): the boxes, objects and checks that only this course needs. The looks are in css/powerpoint-expert.css: ppx-...
   Load order: js/word-course.js, js/powerpoint-igcse.js, js/powerpoint-advanced.js, this file, js/powerpoint-vba.js, js/powerpoint-course.js, js/py-course.js.
   It uses the settings, panes and own objects of js/powerpoint-advanced.js (M.adv: set, pane, own), so saving, Undo and Reset work as there. See the top of that file first.

   Forms: a box with questions, for work that happens around the slides (a brief, a setting in Teams). "ad" of the deck has "fm": {"brief": {"title", "label": on the ribbon, "hint", "view": a picture from VIEW, "f": [[key, label, what, more]]}}.
     what: a list of answers, "text" (more: the longest text) or "tick". "adv": ["form:brief"] gives the box to a lesson. The answers are in "fv": {"brief": {key: value}}.
     Line: "[Form brief: who = Visitors; go = Yes]". Check "form": "of": "brief", "want": {key: value or list}, "words": {key: [words in it]}, "min": {key: number of words}, "why": {key: what to say when it is wrong}.
   Check "says": the text of a box ("slide", "box", "line") or of an object ("of") has the words "has" (a list in it: one of them), not those in "lacks", and "min" to "max" words.
   1. The Storyline box (Section 1): all the titles under each other. Line: "[Storyline: 2 = title / 3 = title]". Check "storyline": "slides": [2, 3], "min": words in each title, "has": {"3": ["seats"]}, "not": [titles that only name a topic]. */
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
    return m && function (slides, did) {
      var all = copy((did.ad || {}).fv || {});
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

  M.exp = { STEPS: STEPS, DIDS: DIDS, VIEW: VIEW, didAd: didAd, deckAd: deckAd, esc: esc, tidy: tidy, low: low, count: count, has: has, copy: copy, ppt: ppt };
  if (NODE) { module.exports = M; }
}());
