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
      Checks: "pairs": "bt" and "bs": the smallest contrast; "fonts": "only": [fonts]; "prompt": "lay", "in": Title or Text, "has": [words]; "brand": nothing is wrong.
   3. Own graphics (Section 3). Objects "fz1" to "fz8" are freeforms (Freeform 1, ...): "mg" the tree of Merge Shapes or "pts" the points [x, y, smooth] from 0 to 1, "zf" the fill, "zp" a photo in it. "letters" (Big letters): "lw" words. "beanphoto", "canphoto", "cupphoto", "bottlephoto": photos, "rb" Remove Background. "ic_cup" ... icons: "gst" style, "iw" line weight, "ico" colour; "icl" (presentation) the icons to insert.
      Lines: "[Merge, slide 1: Rectangle 1, Oval 2, Subtract]" (first shape, second shape), "[Edit Points, slide 1: Freeform 1, point 2 to 10, 4]" (also "add after 2 at 12, 3", "delete 3", "smooth 2"), "[Insert Icon, slide 1: Cup, 3, 8]", "[Look of Cup icon to all icons, slide 1]", "[Remove Background, slide 1: Cup photo; keep spoon; remove lamp]".
      Checks: "merged", "corners", "iconset", "cutout", "altwords".
   4. Data stories (Section 4). Objects: "wfall" (Waterfall chart): "wd" [[name, number], ...], "wq" the names of the totals, "wtt" its title; "slope" (Slope chart): "sd" [[name, before, after], ...], "sy" the two years, "hs" the line with a colour, "sn" names beside the lines; "kpi1" to "kpi4" (KPI 1, ...): "kl", "kn", "kt", "ks".
      Presentation: "wfd" the numbers for a new waterfall chart. Lines: "[Insert Waterfall Chart, slide 1]", "[Waterfall data, slide 1: Rent = -8]", "[Set Waterfall chart, slide 1: Totals Start + Profit]", "[Insert a Tile, slide 1]". Checks: "adv", "wfall" and "fromzero".
   5. Interactive slides (Section 5). Slide: "tg" the triggers, see part 5. Object "roastvideo" (Roast video, 20 seconds): "bk" the bookmarks in seconds.
      Lines: "[Trigger, slide 1: Rounded Rectangle 1 > Text Box 3: Appear, With Previous]" (button > object), "[Remove trigger 2, slide 1]", "[Add Bookmark, slide 1: 12 seconds]". Checks: "clicked": "press", "show", "hide"; "bookmarks": "at".
   6. Work as a team (Section 6), see part 6. Slide: "rv" changes by others, "rd" they are read. Presentation: "cf" and "cx" conflicts, "vh" and "vr" versions, "ppl" the people of the form view "people".
      Lines: "[Set slide 2: Read on]", "[Resolve conflict 1: Changes by Others]", "[Restore version: Monday 16:40]", "[Copy slide 3 of version Monday 16:40 after slide 2]", "[Delete slide 4 at the end of the work]". Checks: "read", "settled", "restored", "cleanname".
   7. Present online and record (Section 7), see part 7. Nothing here uses the camera or the microphone. Objects "cameo" (Camera): "cma" shape, "cmb" blur; "inkart" (Ink): "ink" strokes, "irp" Ink Replay. Presentation: "sbt", "sbl", "sbo", "sbp" subtitles, "cap" and "cpx" caption lines, "rcd" the recording. Views "teams" and "film" for forms.
      Lines: "[Insert Cameo, slide 2]", "[Place Camera, slide 2: 25, 10, 8 x 8 cm]", "[Draw a circle around Rectangle 1, slide 2: Red]", "[Erase all ink, slide 2]", "[Caption 2: words]", "[Record slides 1, 2, with camera]". Checks: "nocover", "captext", "inked", "recorded".
   8. Designer and Copilot (Section 8), see part 8: ready ideas and ready answers. Lines: "[Designer, slide 2: Photo idea]" (or No Thanks), "[Ask Copilot: request]", "[Correct slide 2, line 1: words]", "[Correct slide 2, title: words]". Checks: "idea", "asked".
   9. The final check (Section 10), see part 9. Pane "a11y": errors, warnings and tips. Object "vtt": the caption file of a video. Presentation: "vtx" the text of the caption file, "mb" the big things in the file [[name, "pic" or "video" or "font", MB, cropped part from 0 to 1], ...] with "cpp", "cpc", "cpm" how they are compressed, "ssz" and "ssf" Slide Size.
      Lines: "[Caption file: line \u00a6 line]", "[Set Roast video, slide 1: Captions on]", "[Set presentation: Slide Size A4; ...]", "[Header Row on, slide 2]", "[Words of Text Box 1, slide 1: words]", "[Black words in Rectangle 2, slide 2]", "[Read Rectangle 1 last, slide 2]". Checks: "a11y": "only" or "not" (kinds of problem); "vttok": "n" captions, "has"; "small": "max" MB, "ppi": the smallest quality. */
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
  M.slideStep = function (l) { var hit = null; STEPS.some(function (f) { hit = f(l); return !!hit; }); if (hit) { DIDS.some(function (f) { hit.did = f(l); return !!hit.did; }); } return hit || old.slideStep(l); };   // did: a line that changes the slides and the presentation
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
        function put(x, words) { var all = copy(get(a.deck(), "fv") || {}); all[k] = all[k] || {}; if (x === "") { delete all[k][key]; } else { all[k][key] = x; } a.putDeck({ fv: all }, words); }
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
      m[2].split("; ").forEach(function (x) { var i = x.indexOf(" = "), v = x.slice(i + 3); if (i < 0) { throw new Error("Not an answer: " + x); } all[m[1]][x.slice(0, i)] = v === "on" ? true : v === "off" ? false : v; });
      return didAd(did, { fv: all });
    };
  });
  M.checks.form = function (c, st) {
    var ad = deckAd(st), d = (get(ad, "fm") || {})[c.of], v = answers(ad, c.of), bad = "";
    function name(k) { return d.f.filter(function (f) { return f[0] === k; })[0][1].replace(/[?:]$/, ""); }
    function now(k) { return v[k]; }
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

  /* ---------- 3. Draw your own graphics ---------- */
  var INKS = { teal: "Dark Teal", deep: "Deep Teal", white: "White", yellow: "Yellow", orange: "Orange", red: "Red", blue: "Blue", green: "Green", purple: "Purple", grey: "Grey" }, FZ = [1, 2, 3, 4, 5, 6, 7, 8].map(function (n) { return "fz" + n; });
  var OPS = { union: "Union", combine: "Combine", fragment: "Fragment", intersect: "Intersect", subtract: "Subtract" };
  function hexOf(k) { return (ppt().PAINTS[k] || ["", "#156082"])[1]; }
  function isFz(p) { return FZ.indexOf(p.pic) >= 0; }
  function r2(n) { return Math.round(n * 100) / 100; }
  set("object", "mg", "Merged", { free: true });
  set("object", "pts", "Points", { free: true });
  set("object", "zf", "Fill color", { fits: function (p) { return isFz(p) && !(p.ad && p.ad.zp) || p.pic === "letters"; }, v: INKS, d: "teal" });
  set("object", "zp", "Picture in it", { free: true });
  set("object", "lw", "Words", { fits: function (p) { return p.pic === "letters"; }, text: 12 });

  /* Photos of the course: drawings in parts. [name, words, svg in a box of 120 x 80, is it the subject?, does Remove Background keep it at first?] */
  var beans = [[12, 14, 20], [36, 10, -30], [62, 16, 40], [88, 10, 5], [110, 20, -40], [22, 36, -20], [48, 38, 30], [76, 36, -15], [102, 44, 35], [10, 60, 40], [34, 62, 0], [60, 60, -35], [88, 66, 20], [112, 70, 0]].map(function (b) { return '<g transform="translate(' + b[0] + " " + b[1] + ") rotate(" + b[2] + ')"><ellipse rx="13" ry="9" fill="#8a4b20" stroke="#3b1d0a"/><path d="M-12 0Q-4 -4 0 0T12 0" fill="none" stroke="#3b1d0a" stroke-width="2"/></g>'; }).join("");
  var cans = [0, 1, 2, 3, 4, 5].map(function (i) { return [0, 1, 2].map(function (j) { var c = ["#dc2626", "#2563eb", "#16a34a", "#f59e0b"][(i + j * 2) % 4]; return '<g transform="translate(' + (i * 20 + 1) + " " + (j * 27) + ')"><rect width="18" height="25" rx="3" fill="' + c + '"/><rect y="9" width="18" height="6" fill="#ffffff" opacity="0.8"/><ellipse cx="9" cy="2.5" rx="8" ry="2.5" fill="#e2e8f0"/></g>'; }).join(""); }).join("");
  var PHOTO = {
    beanphoto: ["Bean photo", '<rect width="120" height="80" fill="#5b3216"/>' + beans], canphoto: ["Can photo", '<rect width="120" height="80" fill="#475569"/>' + cans],
    cupphoto: ["Cup photo", [["wall", "the wall", '<rect width="120" height="56" fill="#cbd5e1"/><path d="M0 14H120M0 28H120M0 42H120M20 0V14M60 0V14M100 0V14M40 14V28M80 14V28M20 28V42M60 28V42M100 28V42M40 42V56M80 42V56" stroke="#94a3b8"/>', false, false], ["table", "the table", '<rect y="54" width="120" height="26" fill="#a16207"/>', false, false], ["lamp", "the lamp", '<path d="M96 0V12" stroke="#1f2937" stroke-width="2"/><path d="M86 26L91 11H101L106 26Z" fill="#facc15" stroke="#1f2937"/>', false, true],
      ["spoon", "the spoon", '<path d="M84 64L106 58" stroke="#475569" stroke-width="3"/><ellipse cx="109" cy="57" rx="6" ry="4" fill="#e2e8f0" stroke="#475569"/>', true, false], ["cup", "the cup", '<ellipse cx="54" cy="68" rx="30" ry="6" fill="#f8fafc" stroke="#475569" stroke-width="1.5"/><path d="M76 34C94 32 92 54 72 54" fill="none" stroke="#b91c1c" stroke-width="5"/><path d="M32 28H77L70 64H39Z" fill="#b91c1c"/><ellipse cx="54.500" cy="28" rx="22.500" ry="4.500" fill="#5b3216" stroke="#b91c1c" stroke-width="2"/>', true, true]]],
    bagphoto: ["Bag photo", [["wall", "the wall", '<rect width="120" height="62" fill="#bae6fd"/>', false, false], ["shelf", "the shelf", '<rect y="60" width="120" height="20" fill="#92400e"/>', false, false], ["plant", "the plant", '<path d="M14 40C4 24 10 16 18 36C20 14 32 14 24 38C36 24 40 32 28 44Z" fill="#15803d" stroke="#14532d"/><path d="M12 44H32L29 62H15Z" fill="#ea580c" stroke="#7c2d12"/>', false, true],
      ["bag", "the bag", '<path d="M46 12H84L88 72H42Z" fill="#7c4a21" stroke="#3b1d0a" stroke-width="1.5"/><path d="M46 12H84V20H46Z" fill="#5b3216"/>', true, true], ["label", "the label", '<rect x="50" y="30" width="30" height="24" fill="#fff6e5" stroke="#3b1d0a"/><ellipse cx="65" cy="42" rx="8" ry="5.500" fill="#1f6b4a"/>', true, false]]],
    bottlephoto: ["Bottle photo", [["wall", "the wall", '<rect width="120" height="60" fill="#fde68a"/>', false, false], ["shelf", "the shelf", '<rect y="58" width="120" height="22" fill="#78716c"/>', false, false], ["box", "the box", '<rect x="84" y="38" width="28" height="26" fill="#c2884b" stroke="#78350f"/><path d="M84 48H112" stroke="#78350f"/>', false, true],
      ["cap", "the cap", '<rect x="46" y="4" width="14" height="7" rx="2" fill="#1d4ed8"/>', true, false], ["bottle", "the bottle", '<path d="M48 11H58V20C68 26 68 32 68 40V68Q68 72 64 72H42Q38 72 38 68V40C38 32 38 26 48 20Z" fill="#22c55e" stroke="#14532d" stroke-width="1.5"/><rect x="38" y="42" width="30" height="14" fill="#f0fdf4"/>', true, true]]]
  };
  function parts(k) { return Array.isArray(PHOTO[k][1]) ? PHOTO[k][1] : null; }
  set("object", "rb", "Remove Background", { free: true });
  function kept(k, rb) { return parts(k).filter(function (q) { return rb.k.indexOf(q[0]) >= 0 || q[4] && rb.r.indexOf(q[0]) < 0; }).map(function (q) { return q[0]; }); }
  function photoArt(k, rb) { var l = parts(k), ok; if (!l) { return PHOTO[k][1]; } ok = rb && kept(k, rb); return l.filter(function (q) { return !ok || ok.indexOf(q[0]) >= 0; }).map(function (q) { return q[2]; }).join(""); }
  Object.keys(PHOTO).forEach(function (k) { A.own(k, PHOTO[k][0], 12, 8, function (p) { return '<svg viewBox="0 0 120 80" preserveAspectRatio="none">' + photoArt(k, get(p.ad, "rb")) + "</svg>"; }); });

  /* Merge Shapes. A result is a tree: a shape {s, x, y, w, h}, letters {s: "abc", t: words}, a photo {s: "photo"}, a freeform {s: "path", pts}, or {o: what was done, a, b}. All in cm from the corner of the new object ("w", "h" of the tree) */
  var maskNo = 0;
  function smooth(pts, w, h) {   // the outline of a freeform. pts: [x, y, is it smooth?] from 0 to 1
    var n = pts.length, d = "M" + r2(pts[0][0] * w) + " " + r2(pts[0][1] * h), i, a, b, z, y;
    function p(k) { return pts[(k + n) % n]; }
    for (i = 0; i < n; i++) {
      a = p(i); b = p(i + 1); z = p(i - 1); y = p(i + 2);
      if (!a[2] && !b[2]) { d += "L" + r2(b[0] * w) + " " + r2(b[1] * h); continue; }
      d += "C" + [a[2] ? a[0] + (b[0] - z[0]) / 5 : a[0], a[2] ? a[1] + (b[1] - z[1]) / 5 : a[1], b[2] ? b[0] - (y[0] - a[0]) / 5 : b[0], b[2] ? b[1] - (y[1] - a[1]) / 5 : b[1], b[0], b[1]].map(function (v, k) { return r2(v * (k % 2 ? h : w)); }).join(" ");
    }
    return d + "Z";
  }
  function lineOf(n) { return n.s === "path" ? smooth(n.pts, n.w, n.h) : n.s === "abc" || n.s === "photo" ? "M0 0H" + n.w + "V" + n.h + "H0Z" : ppt().outline(n.s, n.w, n.h, {}); }
  var WIDE = { A: 0.722, B: 0.722, C: 0.722, D: 0.722, E: 0.667, F: 0.611, G: 0.778, H: 0.722, I: 0.278, J: 0.556, K: 0.722, L: 0.611, M: 0.833, N: 0.722, O: 0.778, P: 0.667, Q: 0.778, R: 0.722, S: 0.667, T: 0.611, U: 0.722, V: 0.667, W: 0.944, X: 0.667, Y: 0.667, Z: 0.611, " ": 0.278 };   // Arial Bold
  function abc(w, h, t, col) {   // letters that fill the box
    var fs = r2(h * 1.26), n = r2(String(t).split("").reduce(function (q, c) { return q + (WIDE[c] || 0.58); }, 0) * fs) || 1;
    return '<g transform="scale(' + Math.round(w / n * 1e4) / 1e4 + ' 1)"><text x="0" y="' + r2(h * 0.94) + '" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="' + fs + '" textLength="' + n + '" lengthAdjust="spacingAndGlyphs" fill="' + col + '">' + esc(t) + "</text></g>";
  }
  function ink(n, col) {
    var id, a = n.a, b = n.b;
    if (n.o === "scale") { return '<g transform="translate(' + r2(n.x) + " " + r2(n.y) + ") scale(" + Math.round(n.fx * 1e4) / 1e4 + " " + Math.round(n.fy * 1e4) / 1e4 + ')">' + ink(a, col) + "</g>"; }
    if (n.o === "union") { return ink(a, col) + ink(b, col); }
    if (n.o === "combine") { return ink({ o: "subtract", a: a, b: b }, col) + ink({ o: "subtract", a: b, b: a }, col); }
    if (n.o) { id = "ppxm" + (++maskNo); return '<mask id="' + id + '" maskUnits="userSpaceOnUse" x="-50" y="-50" width="150" height="150">' + (n.o === "subtract" ? '<path d="M-50 -50H100V100H-50Z" fill="#ffffff"/>' + ink(b, "#000000") : ink(b, "#ffffff")) + '</mask><g mask="url(#' + id + ')">' + ink(a, col) + "</g>"; }
    return '<g transform="translate(' + r2(n.x) + " " + r2(n.y) + ')">' + (n.s === "abc" ? abc(n.w, n.h, n.t, col) : '<path d="' + lineOf(n) + '" fill="' + col + '"/>') + "</g>";
  }
  function flat(d) {   // the outline as points, to find out what is inside
    var out = [], x = 0, y = 0, re = /([MLHVACZ])([^MLHVACZ]*)/g, m, v, i, k, t;
    while ((m = re.exec(d))) {
      v = (m[2].match(/-?[\d.]+/g) || []).map(Number);
      if (m[1] === "H") { x = v[0]; out.push([x, y]); } else if (m[1] === "V") { y = v[0]; out.push([x, y]); } else if (m[1] === "M" || m[1] === "L") { for (i = 0; i < v.length; i += 2) { x = v[i]; y = v[i + 1]; out.push([x, y]); } }
      else if (m[1] === "C") { for (i = 0; i < v.length; i += 6) { for (k = 1; k <= 10; k++) { t = k / 10; out.push([0, 1].map(function (q) { var s = [x, y][q]; return Math.pow(1 - t, 3) * s + 3 * t * Math.pow(1 - t, 2) * v[i + q] + 3 * t * t * (1 - t) * v[i + 2 + q] + t * t * t * v[i + 4 + q]; })); } x = v[i + 4]; y = v[i + 5]; } }
      else if (m[1] === "A") { arc(out, x, y, v); x = v[5]; y = v[6]; }
    }
    return out;
  }
  function arc(out, x1, y1, v) {
    var rx = v[0] || 1e-6, ry = v[1] || 1e-6, x2 = v[5], y2 = v[6], dx = (x1 - x2) / 2 / rx, dy = (y1 - y2) / 2 / ry, q = dx * dx + dy * dy, g = (v[3] === v[4] ? -1 : 1) * Math.sqrt(Math.max(0, 1 - Math.min(1, q)) / (q || 1)), cx = g * dy + (x1 + x2) / 2 / rx, cy = -g * dx + (y1 + y2) / 2 / ry, a = Math.atan2(y1 / ry - cy, x1 / rx - cx), b = Math.atan2(y2 / ry - cy, x2 / rx - cx), k;
    if (q > 1) { cx = (x1 + x2) / 2 / rx; cy = (y1 + y2) / 2 / ry; a = Math.atan2(y1 / ry - cy, x1 / rx - cx); b = a + (v[4] ? Math.PI : -Math.PI); }
    if (v[4] && b <= a) { b += 2 * Math.PI; } if (!v[4] && b >= a) { b -= 2 * Math.PI; }
    for (k = 1; k <= 24; k++) { out.push([rx * (cx + Math.cos(a + (b - a) * k / 24)), ry * (cy + Math.sin(a + (b - a) * k / 24))]); }
  }
  function inside(n, x, y) {
    var a, b, l, i, j, on = false;
    if (n.o === "scale") { return inside(n.a, (x - n.x) / n.fx, (y - n.y) / n.fy); }
    if (n.o) { a = inside(n.a, x, y); b = inside(n.b, x, y); return n.o === "union" ? a || b : n.o === "intersect" ? a && b : n.o === "subtract" ? a && !b : a !== b; }
    x -= n.x; y -= n.y;
    if (x < 0 || y < 0 || x > n.w || y > n.h) { return false; }
    l = n._l || flat(lineOf(n));
    for (i = 0, j = l.length - 1; i < l.length; j = i++) { if (l[i][1] > y !== l[j][1] > y && x < (l[j][0] - l[i][0]) * (y - l[i][1]) / (l[j][1] - l[i][1]) + l[i][0]) { on = !on; } }
    return on;
  }
  function prep(n, on) { if (n.o) { prep(n.a, on); if (n.b) { prep(n.b, on); } } else if (on) { n._l = flat(lineOf(n)); } else { delete n._l; } return n; }
  function near(v, l, d) { return l.reduce(function (b, x) { return Math.abs(x - v) < d && Math.abs(x - v) < Math.abs(b - v) || b === v && Math.abs(x - v) < d ? x : b; }, v); }
  function bounds(n, w, h, xs, ys) { var N = 200, x0 = N, x1 = -1, y0 = N, y1 = -1, i, j, c = 0; prep(n, true); for (i = 0; i < N; i++) { for (j = 0; j < N; j++) { if (inside(n, (i + 0.5) * w / N, (j + 0.5) * h / N)) { c++; x0 = Math.min(x0, i); x1 = Math.max(x1, i); y0 = Math.min(y0, j); y1 = Math.max(y1, j); } } } prep(n, false); if (c < 20) { return null; } x0 = near(x0 * w / N, xs, w / N * 1.5); x1 = near((x1 + 1) * w / N, xs, w / N * 1.5); y0 = near(y0 * h / N, ys, h / N * 1.5); y1 = near((y1 + 1) * h / N, ys, h / N * 1.5); return { x: r2(x0), y: r2(y0), w: r2(x1 - x0), h: r2(y1 - y0) }; }
  function nodeOf(p, ox, oy) {   // an object as a part of the tree
    var a = p.ad || {}, x = r2(p.x - ox), y = r2(p.y - oy), t;
    if (isFz(p) && a.mg) { t = a.mg; return { o: "scale", a: t.n, x: x, y: y, fx: p.w / t.w, fy: p.h / t.h }; }
    if (isFz(p)) { return { s: "path", pts: a.pts, x: x, y: y, w: p.w, h: p.h }; }
    if (p.pic === "letters") { return { s: "abc", t: a.lw || "", x: x, y: y, w: p.w, h: p.h }; }
    return p.pic ? { s: "photo", x: x, y: y, w: p.w, h: p.h } : { s: p.shape, x: x, y: y, w: p.w, h: p.h };
  }
  function moved(n, dx, dy) { return !dx && !dy ? n : { o: "scale", a: n, x: -dx, y: -dy, fx: 1, fy: 1 }; }
  function canMerge(p) { return p.shape ? !M.isLine(p) && p.shape !== "text" : isFz(p) || p.pic === "letters" || !!PHOTO[p.pic]; }
  function putFz(s, box, ad) { var k = FZ.filter(function (f) { return !s.pics.some(function (p) { return p.pic === f; }); })[0], t, i; if (!k) { return s; } t = ppt().withPics(s, s.pics.concat([ppt().startSlide({ layout: "only", pics: [{ pic: k }] }, 0).pics[0]])); i = t.pics.length - 1; return ppt().withPics(t, t.pics.map(function (p, q) { return q === i ? ppt().picWith(p, Object.assign({ ad: ad }, box)) : p; })); }
  function merge(s, i, j, op) {   // the first shape (i) gives its look
    var p = s.pics[i], q = s.pics[j], ox = Math.min(p.x, q.x), oy = Math.min(p.y, q.y), w = r2(Math.max(p.x + p.w, q.x + q.w) - ox), h = r2(Math.max(p.y + p.h, q.y + q.h) - oy), a = nodeOf(p, ox, oy), b = nodeOf(q, ox, oy), f = p.shape ? p.fill || "white" : get(p.ad, "zf");
    var pf = PHOTO[p.pic] ? { k: p.pic, x: p.x, y: p.y, w: p.w, h: p.h } : (p.ad || {}).zp ? Object.assign({}, p.ad.zp) : null, out = ppt().withPics(s, s.pics.filter(function (x, k) { return k !== i && k !== j; })), any = false;
    (op === "fragment" ? [["subtract", a, b], ["intersect", a, b], ["subtract", b, a]] : [[op, a, b]]).forEach(function (x) {
      var n = { o: x[0], a: x[1], b: x[2] }, z = bounds(n, w, h, [p.x, p.x + p.w, q.x, q.x + q.w].map(function (v) { return v - ox; }), [p.y, p.y + p.h, q.y, q.y + q.h].map(function (v) { return v - oy; })), ad;
      if (!z) { return; }
      any = true;
      ad = { mg: { w: z.w, h: z.h, op: op, n: moved(n, z.x, z.y) }, zf: INKS[f] ? f : "teal" };
      if (pf) { ad.zp = Object.assign({}, pf, { x: r2((pf.x - ox - z.x) / z.w), y: r2((pf.y - oy - z.y) / z.h), w: r2(pf.w / z.w), h: r2(pf.h / z.h) }); }
      out = putFz(out, { x: r2(ox + z.x), y: r2(oy + z.y), w: z.w, h: z.h }, ad);
    });
    return any ? out : null;
  }
  FZ.forEach(function (k, i) {
    A.own(k, "Freeform " + (i + 1), 6, 6, function (p) {
      var a = p.ad || {}, t = a.mg, w = t ? t.w : p.w, h = t ? t.h : p.h, body = t ? ink(t.n, a.zp ? "#ffffff" : hexOf(get(a, "zf"))) : a.pts ? '<path d="' + smooth(a.pts, w, h) + '" fill="' + hexOf(get(a, "zf")) + '"/>' : "", id, f = a.zp;
      if (f) { id = "ppxm" + (++maskNo); body = '<mask id="' + id + '" maskUnits="userSpaceOnUse" x="-50" y="-50" width="150" height="150">' + body + '</mask><g mask="url(#' + id + ')"><g transform="translate(' + r2(f.x * w) + " " + r2(f.y * h) + ") scale(" + f.w * w / 120 + " " + f.h * h / 80 + ')">' + photoArt(f.k) + "</g></g>"; }
      return '<svg viewBox="0 0 ' + w + " " + h + '" preserveAspectRatio="none">' + body + "</svg>";
    });
  });
  A.own("letters", "Big letters", 20, 7, function (p) { return '<svg viewBox="0 0 ' + p.w + " " + p.h + '" preserveAspectRatio="none">' + abc(p.w, p.h, get(p.ad, "lw") || "", hexOf(get(p.ad, "zf"))) + "</svg>"; });
  pane("merge", "Merge Shapes", "Shape Format > Merge Shapes", {
    on: "slide", hint: "The first shape gives its colour to the result. With Subtract, the second shape is cut out of the first.",
    draw: function (a, body) {
      var s = a.here(), cfg = a.kit.cfg, l = s.pics.map(function (p, i) { return [i, ppt().objName(p)]; }).filter(function (x) { return canMerge(s.pics[x[0]]); }), one, two, row;
      function ok(v) { return l.some(function (x) { return x[0] === v; }); }
      if (l.length < 2) { body.appendChild(a.elx("p", "ppa-hint", "You need two shapes on this slide.")); return; }
      if (!ok(cfg._m1)) { cfg._m1 = (l.filter(function (x) { return s.pics[x[0]].pic === "letters"; })[0] || l[0])[0]; } if (!ok(cfg._m2) || cfg._m2 === cfg._m1) { cfg._m2 = l.filter(function (x) { return x[0] !== cfg._m1; })[0][0]; }
      one = a.field(body, "First shape", a.select(l, cfg._m1)); two = a.field(body, "Second shape", a.select(l, cfg._m2));
      one.setAttribute("data-set", "m1"); two.setAttribute("data-set", "m2");
      one.onchange = function () { cfg._m1 = Number(one.value); }; two.onchange = function () { cfg._m2 = Number(two.value); };
      row = a.row(body);
      Object.keys(OPS).forEach(function (o) {
        a.btn(row, OPS[o], function () {
          var i = Number(one.value), j = Number(two.value), at = a.st().at, r = i !== j && merge(a.st().slides[at], i, j, o);
          if (i === j) { a.say("Choose two different shapes.", true); return; }
          if (!r) { a.say("Nothing is left. The shapes must overlap.", true); return; }
          a.putSlides(a.st().slides.map(function (q, k) { return k === at ? r : q; }), OPS[o] + ": " + (o === "fragment" ? "the shapes are pieces now." : "the two shapes are one object now."));
        }, "op" + o);
      });
    }
  });
  pane("freeform", "Shape Fill", "Shape Format", { on: "object", fits: function (p) { return isFz(p) && !(p.ad && p.ad.zp) || p.pic === "letters"; }, none: "There is no freeform on this slide yet.", keys: ["lw", "zf"] });
  function named(s, n) { var i = s.pics.map(function (p) { return ppt().objName(p); }).indexOf(n); if (i < 0) { throw new Error("Something that is not on the slide: " + n); } return i; }
  function here(n, f) { return function (slides) { return slides.map(function (s, i) { return i === n - 1 ? f(s) : s; }); }; }
  function fzOf(s, c) { return s.pics.filter(function (p) { return isFz(p) && (!c.op || p.ad.mg && p.ad.mg.op === c.op); }); }
  M.checks.merged = function (c, st) {   // "op", "n" how many such objects, "fill", "photo", "letters": the words in it, "with": it was used before
    var s = st.slides[c.slide - 1], l = s ? fzOf(s, c) : [], who = "Slide " + c.slide + ": ", word;
    if (l.length < (c.n || 1)) { return who + (l.length ? "there " + (l.length === 1 ? "is 1 shape" : "are " + l.length + " shapes") + " made with " + OPS[c.op] : "there is no shape made with " + OPS[c.op] + " yet"); }
    if (c.fill && !l.some(function (p) { return get(p.ad, "zf") === c.fill && !p.ad.zp; })) { return who + "the new shape is " + INKS[get(l[0].ad, "zf")] + ". It should be " + INKS[c.fill]; }
    if (c.photo && !l.some(function (p) { return p.ad.zp && p.ad.zp.k === c.photo; })) { return who + "the picture is not in the new shape. Choose the picture as the first one"; }
    function words(n) { return n.s === "abc" ? n.t : (n.a ? words(n.a) : "") + (n.b ? words(n.b) : ""); }
    word = c.letters && !l.some(function (p) { return low(words(p.ad.mg.n)) === low(c.letters); });
    if (word) { return who + "the letters are not " + c.letters; }
    function did(n, o) { return !!n && (n.o === o || did(n.a, o) || did(n.b, o)); }
    return c["with"] && !l.some(function (p) { return did(p.ad.mg.n, c["with"]); }) ? who + "the shape was not made with " + OPS[c["with"]] : "";
  };

  M.checks.altwords = function (c, st, t) {   // the alt text of the object "of" has the words "has" and at least "min" words. "deco": true: it is marked as decorative
    var s = st.slides[c.slide - 1], k = s ? t.find(s, c.of)[0] : undefined, p = k === undefined ? null : s.pics[k], miss;
    if (!p) { return "The object is not on slide " + c.slide + " yet"; }
    if (c.deco) { return p.deco ? "" : ppt().objName(p) + " is not marked as decorative yet"; }
    if (!tidy(p.alt)) { return ppt().objName(p) + " has no alt text yet"; }
    miss = (c.has || []).filter(function (w) { return !has(p.alt, w); })[0];
    return miss ? "The alt text \u201c" + p.alt + "\u201d does not have " + miss : count(p.alt) < (c.min || 1) ? "The alt text \u201c" + p.alt + "\u201d is very short" : "";
  };

  /* Edit Points: the corners of a shape. A simple shape becomes a freeform when a point changes */
  var CORNERS = { rect: [[0, 0], [1, 0], [1, 1], [0, 1]], tri: [[0.5, 0], [1, 1], [0, 1]], diamond: [[0.5, 0], [1, 0.5], [0.5, 1], [0, 0.5]] };
  function hasPoints(p) { return !!CORNERS[p.shape] || isFz(p) && !!(p.ad || {}).pts; }
  function pointsOf(p) { return (p.shape ? CORNERS[p.shape] : p.ad.pts).map(function (q) { return [r2(p.x + q[0] * p.w), r2(p.y + q[1] * p.h), !!q[2]]; }); }   // in cm on the slide
  function putPoints(s, i, pts) {
    var p = s.pics[i], xs = pts.map(function (q) { return q[0]; }), ys = pts.map(function (q) { return q[1]; }), x = Math.min.apply(null, xs), y = Math.min.apply(null, ys), w = Math.max(0.2, Math.max.apply(null, xs) - x), h = Math.max(0.2, Math.max.apply(null, ys) - y);
    var ad = Object.assign({}, p.ad, { pts: pts.map(function (q) { return [Math.round((q[0] - x) / w * 1e4) / 1e4, Math.round((q[1] - y) / h * 1e4) / 1e4].concat(q[2] ? [1] : []); }) }), box = { x: r2(x), y: r2(y), w: r2(w), h: r2(h) }, t, last;
    if (!p.shape) { return ppt().withPics(s, s.pics.map(function (q, k) { return k === i ? ppt().picWith(q, Object.assign({ ad: ad }, box)) : q; })); }
    ad.zf = INKS[p.fill] ? p.fill : "teal"; ["fk", "tr", "sh", "d3"].forEach(function (k) { delete ad[k]; });
    t = putFz(ppt().withPics(s, s.pics.filter(function (q, k) { return k !== i; })), box, ad); last = t.pics[t.pics.length - 1];
    return ppt().withPics(t, t.pics.slice(0, i).concat([last], t.pics.slice(i, -1)));
  }
  function change(pts, k, c) { return pts.map(function (q, i) { return i === k ? [c.x === undefined ? q[0] : c.x, c.y === undefined ? q[1] : c.y, c.s === undefined ? q[2] : c.s] : q; }); }
  function between(pts, k) { var a = pts[k], b = pts[(k + 1) % pts.length]; return pts.slice(0, k + 1).concat([[r2((a[0] + b[0]) / 2), r2((a[1] + b[1]) / 2), false]], pts.slice(k + 1)); }
  pane("points", "Edit Points", "Shape Format > Edit Shape > Edit Points", {
    on: "object", fits: hasPoints, hint: "Drag a point in the picture. Or choose a point and type its place, in cm from the left and the top of the slide.",
    draw: function (a, body, i) {
      var p = a.here().pics[i], cfg = a.kit.cfg, pts, k, view, svg, sel, x, y, row, drag = -1;
      if (!p || !hasPoints(p)) { return; }
      pts = pointsOf(p); k = cfg._pt1 = Math.min(cfg._pt1 || 0, pts.length - 1);
      function put(next, words, at) { if (at !== undefined) { cfg._pt1 = at; } var n = a.st().at; a.putSlides(a.st().slides.map(function (s, q) { return q === n ? putPoints(s, i, next) : s; }), words); }
      function clamp(v, m) { return Math.max(0, Math.min(m, Math.round(v * 2) / 2)); }
      function pathOf(l) { return smooth(l.map(function (q) { return [q[0], q[1], q[2]]; }), 1, 1); }
      view = a.elx("div", "ppa-wide ppx-view ppx-points");
      view.innerHTML = '<svg viewBox="0 0 33.87 19.05" aria-hidden="true"><rect width="33.87" height="19.05" fill="#ffffff"/><path class="ppx-shape" d="' + pathOf(pts) + '" fill="' + hexOf(p.shape ? p.fill || "white" : get(p.ad, "zf")) + '" fill-opacity="0.5" stroke="#b91c1c" stroke-width="0.12"/>' + pts.map(function (q, n) { return '<circle data-i="' + n + '" cx="' + q[0] + '" cy="' + q[1] + '" r="0.6" fill="' + (n === k ? "#fde047" : "#111827") + '" stroke="#ffffff" stroke-width="0.12"/><text x="' + q[0] + '" y="' + (q[1] + 0.3) + '" text-anchor="middle" font-size="0.85" font-weight="700" fill="' + (n === k ? "#111827" : "#ffffff") + '" pointer-events="none">' + (n + 1) + "</text>"; }).join("") + "</svg>";
      body.appendChild(view); svg = view.firstChild;
      svg.onpointerdown = function (e) { var n = e.target.getAttribute("data-i"); if (n === null) { return; } e.preventDefault(); drag = Number(n); cfg._pt1 = drag; if (svg.setPointerCapture) { svg.setPointerCapture(e.pointerId); } };
      svg.onpointermove = function (e) { if (drag < 0) { return; } var b = svg.getBoundingClientRect(), c = svg.querySelector('[data-i="' + drag + '"]'); pts = change(pts, drag, { x: clamp((e.clientX - b.left) / b.width * 33.87, 33.5), y: clamp((e.clientY - b.top) / b.height * 19.05, 19) }); c.setAttribute("cx", pts[drag][0]); c.setAttribute("cy", pts[drag][1]); svg.querySelector(".ppx-shape").setAttribute("d", pathOf(pts)); };
      svg.onpointerup = svg.onpointercancel = function () { var n = drag; if (n < 0) { return; } drag = -1; put(pts, "Point " + (n + 1) + " is at " + pts[n][0] + " cm and " + pts[n][1] + " cm.", n); };
      sel = a.field(body, "Point", a.select(pts.map(function (q, n) { return [n, "Point " + (n + 1)]; }), k)); sel.setAttribute("data-set", "ptn"); sel.onchange = function () { cfg._pt1 = Number(sel.value); a.again(); };
      x = a.field(body, "From the left (cm)", a.input("number", pts[k][0], { min: 0, max: 33.8, step: 0.5 })); y = a.field(body, "From the top (cm)", a.input("number", pts[k][1], { min: 0, max: 19, step: 0.5 }));
      x.setAttribute("data-set", "ptx"); y.setAttribute("data-set", "pty");
      x.onchange = function () { put(change(pts, k, { x: Math.max(0, Math.min(33.87, Number(x.value) || 0)) }), "Point " + (k + 1) + " has moved."); }; y.onchange = function () { put(change(pts, k, { y: Math.max(0, Math.min(19.05, Number(y.value) || 0)) }), "Point " + (k + 1) + " has moved."); };
      row = a.row(body);
      a.btn(row, "Add Point", function () { if (pts.length > 11) { a.say("Twelve points are enough here.", true); return; } put(between(pts, k), "There is a new point after point " + (k + 1) + ".", k + 1); }, "ptadd");
      a.btn(row, "Delete Point", function () { if (pts.length < 4) { a.say("A shape needs at least three points.", true); return; } put(pts.filter(function (q, n) { return n !== k; }), "Point " + (k + 1) + " is deleted.", 0); }, "ptdel");
      a.btn(row, pts[k][2] ? "Corner Point" : "Smooth Point", function () { put(change(pts, k, { s: !pts[k][2] }), "Point " + (k + 1) + " is " + (pts[k][2] ? "a corner now." : "smooth now.")); }, "ptsm");
    }
  });
  M.checks.corners = function (c, st) {   // "n" points, "at": [[x, y], ...] there is a point here (0.6 cm near), "smooth" how many smooth ones
    var s = st.slides[c.slide - 1], best = "There is no shape with points on slide " + c.slide;
    (s ? s.pics.filter(function (p) { return hasPoints(p); }) : []).some(function (p) {
      var l = pointsOf(p), who = ppt().objName(p), n = l.filter(function (q) { return q[2]; }).length, miss = (c.at || []).filter(function (w) { return !l.some(function (q) { return Math.abs(q[0] - w[0]) < 0.61 && Math.abs(q[1] - w[1]) < 0.61; }); })[0];
      best = c.n && l.length !== c.n ? who + " has " + l.length + " points. It should have " + c.n : miss ? who + " has no point at " + miss[0] + " cm from the left and " + miss[1] + " cm from the top yet" : c.smooth && n < c.smooth ? who + " has " + (n ? "only " + n : "no") + (n === 1 ? " smooth point" : " smooth points") + " yet" : "";
      return !best;
    });
    return best;
  };

  /* Icons: they have a style, a line weight and a colour */
  var ICONS = { cup: ["Cup", '<path class="f" d="M3 8H16V14C16 18 13 19 9.500 19S3 18 3 14Z"/><path d="M16 9.500H18.500C21.500 9.500 21.500 14.500 18.500 14.500H16"/><path d="M7 2V5M12 2V5"/>'], bean: ["Bean", '<ellipse class="f" cx="12" cy="12" rx="9" ry="7"/><path class="d" d="M3.500 13C8 9 10 13 12 12S17 9 20.500 11"/>'], van: ["Van", '<path class="f" d="M2 5H14V16H2ZM14 9H19L22 12V16H14Z"/><circle class="w" cx="7" cy="17.500" r="2.500"/><circle class="w" cx="17.500" cy="17.500" r="2.500"/>'], shop: ["Shop", '<path class="f" d="M4 10V21H20V10"/><path class="f" d="M2 10L4 3H20L22 10Z"/><path class="d" d="M10 21V14H14V21"/>'], clock: ["Clock", '<circle class="f" cx="12" cy="12" r="9.500"/><path class="d" d="M12 6V12L16 14"/>'],
    leaf: ["Leaf", '<path class="f" d="M4 20C2 8 10 3 21 3C21 14 16 21 4 20Z"/><path class="d" d="M4 20L14 10"/>'], paper: ["Paper", '<path class="f" d="M5 2H15L19 6V22H5Z"/><path class="d" d="M8 10H16M8 14H16M8 18H13"/>'], can: ["Can", '<path class="f" d="M6 4V20C6 23 18 23 18 20V4"/><ellipse class="f" cx="12" cy="4" rx="6" ry="2"/><path class="d" d="M6 10H18"/>'], jar: ["Jar", '<path class="f" d="M7 6H17L19 10V22H5V10Z"/><path class="f" d="M7 2H17V6H7Z"/><path class="d" d="M8 13H16"/>'] };
  var ISTY = { line: "Line", solid: "Solid" };
  function isIcon(p) { return /^ic_/.test(p.pic || ""); }
  set("deck", "icl", "Icons", { free: true });
  set("object", "gst", "Style", { fits: isIcon, v: ISTY, d: "line" });
  set("object", "iw", "Line weight", { fits: function (p) { return isIcon(p) && get(p.ad, "gst") === "line"; }, num: [1, 6, 1, " pt"], d: 2 });
  set("object", "ico", "Icon color", { fits: isIcon, v: INKS, d: "teal" });
  Object.keys(ICONS).forEach(function (k) {
    A.own("ic_" + k, ICONS[k][0] + " icon", 4, 4, function (p) {
      var c = hexOf(get(p.ad, "ico")), solid = get(p.ad, "gst") === "solid", w = solid ? 1.2 : get(p.ad, "iw") * 0.7;
      return '<svg viewBox="-1 -1 26 26" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linejoin="round" stroke-linecap="round">' + ICONS[k][1].replace(/ class="(f|d|w)"/g, function (x, t) { return solid ? t === "f" ? ' fill="' + c + '"' : t === "d" ? ' stroke="#ffffff"' : ' fill="' + c + '" stroke="#ffffff"' : t === "w" ? ' fill="#ffffff"' : ""; }) + "</svg>";
    });
  });
  function putOwn(s, key, more) { var t = ppt().withPics(s, s.pics.concat([ppt().startSlide({ layout: "only", pics: [{ pic: key }] }, 0).pics[0]])), i = t.pics.length - 1; return ppt().withPics(t, t.pics.map(function (p, k) { return k === i ? ppt().picWith(p, more) : p; })); }
  pane("icons", "Icons", "Insert > Icons, and Graphics Format", {
    on: "object", fits: isIcon, none: "There is no icon on this slide yet.", keys: ["gst", "iw", "ico"], hint: "Insert an icon. Then give all the icons the same style, weight and colour.",
    draw: function (a, body, i) {
      var row = a.row(body), s = a.here(), p = s.pics[i];
      (get(a.deck(), "icl") || []).forEach(function (k) { a.btn(row, "Insert " + ICONS[k][0], function () { var n = a.st().at, q = a.here().pics.filter(isIcon).length; a.putSlides(a.st().slides.map(function (z, j) { return j === n ? putOwn(z, "ic_" + k, { x: 3 + q % 5 * 5.5, y: 8 }) : z; }), "The icon " + ICONS[k][0] + " is on the slide."); }, "ic" + k); });
      if (p && isIcon(p) && s.pics.filter(isIcon).length > 1) { a.btn(a.row(body), "Give This Look to All Icons", function () { var n = a.st().at; a.putSlides(a.st().slides.map(function (z, j) { return j === n ? sameIcons(z, i) : z; }), "All the icons have the look and the size of " + ppt().objName(p) + "."); }, "icall"); }
    }
  });
  function sameIcons(s, i) { var p = s.pics[i], l = {}; ["gst", "iw", "ico"].forEach(function (k) { l[k] = (p.ad || {})[k] || null; }); return ppt().withPics(s, s.pics.map(function (q) { return isIcon(q) ? ppt().picWith(q, { w: p.w, h: p.h, ad: Object.assign({}, q.ad, l) }) : q; })); }
  M.checks.iconset = function (c, st) {   // the icons "of" (keys of ICONS) are there, with one style, weight, colour and size. "want": {"gst", "iw", "ico", "w"}
    var s = st.slides[c.slide - 1], l = s ? s.pics.filter(isIcon) : [], miss = c.of.filter(function (k) { return !l.some(function (p) { return p.pic === "ic_" + k; }); })[0], bad = "", w = c.want || {};
    if (miss) { return "The icon " + ICONS[miss][0] + " is not on slide " + c.slide; }
    l.some(function (p) {
      var who = ppt().objName(p) + ": ";
      [["gst", "the style", ISTY], ["ico", "the colour", INKS], ["iw", "the line weight", null]].some(function (x) { var v = get(p.ad, x[0]), t = w[x[0]] === undefined ? get(l[0].ad, x[0]) : w[x[0]]; if (x[0] === "iw" && get(p.ad, "gst") === "solid" || v === t) { return false; } bad = who + x[1] + " is " + (x[2] ? x[2][v] : v + " pt") + ", not " + (x[2] ? x[2][t] : t + " pt"); return true; });
      if (!bad && (Math.abs(p.w - (w.w || l[0].w)) > 0.06 || Math.abs(p.h - (w.w || l[0].h)) > 0.06)) { bad = who + "it is " + p.w + " x " + p.h + " cm, not " + (w.w || l[0].w) + " x " + (w.w || l[0].h) + " cm"; }
      return !!bad;
    });
    return bad;
  };

  /* Remove Background: purple parts go away. The first guess of the program is never quite right */
  pane("removebg", "Remove Background", "Picture Format > Remove Background", {
    on: "object", fits: function (p) { return !!PHOTO[p.pic] && !!parts(p.pic); }, none: "There is no photo on this slide.",
    draw: function (a, body, i) {
      var p = a.here().pics[i], cfg = a.kit.cfg, k, rb, ok, view, row, tool = cfg._rt || "k";
      if (!p || !PHOTO[p.pic]) { return; }
      k = p.pic; rb = get(p.ad, "rb");
      if (!rb) { a.btn(a.row(body), "Remove Background", function () { a.obj(i, { rb: { k: [], r: [] } }, "Purple is what goes away. Now mark the areas that are wrong."); }, "rbgo"); return; }
      ok = kept(k, rb);
      view = a.elx("div", "ppa-wide ppx-view ppx-cut"); view.innerHTML = '<svg viewBox="0 0 120 80" aria-hidden="true">' + parts(k).map(function (q) { return '<g data-p="' + q[0] + '"' + (ok.indexOf(q[0]) < 0 ? ' class="ppx-gone"' : "") + ">" + q[2] + "</g>"; }).join("") + "</svg>";
      body.appendChild(a.elx("p", "ppa-hint", "Purple parts go away. Choose a tool, then click a part of the photo.")); body.appendChild(view);
      row = a.row(body);
      [["k", "Mark Areas to Keep"], ["r", "Mark Areas to Remove"]].forEach(function (x) { var b = a.btn(row, x[1], function () { cfg._rt = x[0]; a.again(); }, "rb" + x[0]); b.setAttribute("aria-pressed", String(tool === x[0])); if (tool === x[0]) { b.classList.add("ppx-on"); } });
      function mark(q) { var other = tool === "k" ? "r" : "k", n = { k: rb.k.slice(), r: rb.r.slice() }; n[other] = n[other].filter(function (z) { return z !== q; }); if (n[tool].indexOf(q) < 0) { n[tool].push(q); } a.obj(i, { rb: n }, (tool === "k" ? "Keep: " : "Remove: ") + parts(k).filter(function (z) { return z[0] === q; })[0][1] + "."); }
      view.onclick = function (e) { var g = e.target.closest("[data-p]"); if (g) { mark(g.getAttribute("data-p")); } };
      row = a.row(body); parts(k).forEach(function (q) { a.btn(row, q[1].replace(/^the /, "").replace(/^./, function (z) { return z.toUpperCase(); }), function () { mark(q[0]); }, "rbp" + q[0]); });
      row = a.row(body); a.btn(row, "Discard All Changes", function () { a.obj(i, { rb: null }, "The whole photo is back."); }, "rbno");
      body.appendChild(a.elx("p", "ppa-hint", "The slide already shows the result. In PowerPoint, click Keep Changes at the end."));
    }
  });
  M.checks.cutout = function (c, st) {
    var s = st.slides[c.slide - 1], p = s && s.pics.filter(function (q) { return q.pic === c.photo; })[0], rb = p && get(p.ad, "rb"), ok, bad;
    if (!p) { return "The photo is not on slide " + c.slide; }
    if (!rb) { return "The background is still there"; }
    ok = kept(c.photo, rb); bad = parts(c.photo).filter(function (q) { return ok.indexOf(q[0]) >= 0 !== q[3]; })[0];
    return bad ? bad[1].charAt(0).toUpperCase() + bad[1].slice(1) + (bad[3] ? " is gone. Mark it as an area to keep" : " is still there. Mark it as an area to remove") : "";
  };
  STEPS.push(function (l) {
    var m;
    if ((m = /^\[Merge, slide (\d+): (.+), (.+), (Union|Combine|Fragment|Intersect|Subtract)\]$/.exec(l))) { return here(m[1], function (s) { var r = merge(s, named(s, m[2]), named(s, m[3]), m[4].toLowerCase()); if (!r) { throw new Error("Nothing is left: " + l); } return r; }); }
    if ((m = /^\[Edit Points, slide (\d+): (.+), (?:point (\d+) to ([\d.]+), ([\d.]+)|add after (\d+) at ([\d.]+), ([\d.]+)|delete (\d+)|smooth (\d+))\]$/.exec(l))) {
      return here(m[1], function (s) { var i = named(s, m[2]), p = pointsOf(s.pics[i]); return putPoints(s, i, m[3] ? change(p, m[3] - 1, { x: Number(m[4]), y: Number(m[5]) }) : m[6] ? change(between(p, m[6] - 1), Number(m[6]), { x: Number(m[7]), y: Number(m[8]) }) : m[9] ? p.filter(function (q, k) { return k !== m[9] - 1; }) : change(p, m[10] - 1, { s: true })); });
    }
    if ((m = /^\[Insert Icon, slide (\d+): (\w+), ([\d.]+), ([\d.]+)\]$/.exec(l))) { return here(m[1], function (s) { return putOwn(s, "ic_" + Object.keys(ICONS).filter(function (k) { return ICONS[k][0] === m[2]; })[0], { x: Number(m[3]), y: Number(m[4]) }); }); }
    if ((m = /^\[Description of (.+), slide (\d+): (.+)\]$/.exec(l))) { return here(m[2], function (s) { var i = named(s, m[1]); return ppt().withPics(s, s.pics.map(function (p, k) { return k === i ? ppt().picWith(p, { alt: m[3] }) : p; })); }); }   // after a merge
    if ((m = /^\[Look of (.+) to all icons, slide (\d+)\]$/.exec(l))) { return here(m[2], function (s) { return sameIcons(s, named(s, m[1])); }); }
    if ((m = /^\[Remove Background, slide (\d+): ([^;]+)((?:; (?:keep|remove) \w+)*)\]$/.exec(l))) { return here(m[1], function (s) { var i = named(s, m[2]), rb = { k: [], r: [] }; m[3].split("; ").slice(1).forEach(function (x) { rb[x.charAt(0)].push(x.split(" ")[1]); }); return ppt().withPics(s, s.pics.map(function (p, k) { return k === i ? A.setObj(p, { rb: rb }) : p; })); }); }
    return null;
  });

  /* ---------- 4. Data stories ---------- */
  function txt(x, y, t, how, size, more) { return '<text x="' + r2(x) + '" y="' + r2(y) + '" font-family="Arial, Helvetica, sans-serif" font-size="' + (size || 0.64) + '" text-anchor="' + (how || "middle") + '" fill="#1f2937"' + (more || "") + ">" + esc(t) + "</text>"; }
  function box4(x, y, w, h, c) { return '<rect x="' + r2(x) + '" y="' + r2(y) + '" width="' + r2(w) + '" height="' + r2(Math.max(0.05, h)) + '" fill="' + c + '"/>'; }
  function draw4(p, inner) { return '<svg viewBox="0 0 ' + p.w + " " + p.h + '" preserveAspectRatio="none"><rect width="' + p.w + '" height="' + p.h + '" fill="#ffffff"/>' + inner + "</svg>"; }
  function signed(v) { return (v > 0 ? "+" : v < 0 ? "\u2212" : "") + Math.abs(v); }
  function names4() { return { tell: function (v) { return v && v.length ? [].concat(v).join(" + ") : "none"; }, read: function (w) { return w.split(" + "); }, free: true }; }
  set("deck", "wfd", "Numbers for the waterfall chart", { free: true });
  set("object", "wd", "Data", { free: true });
  set("object", "wq", "Totals", names4());
  set("object", "wtt", "Heading of the chart", { fits: function (p) { return p.pic === "wfall" || p.pic === "slope"; }, text: 60 });
  function bars4(p) {   // [{n, v, from, to, total}]: a total starts at 0 and shows its own number. Every other column starts where the last one ended
    var at = 0, tot = get(p.ad, "wq") || [];
    return (get(p.ad, "wd") || []).map(function (r) { var t = tot.indexOf(r[0]) >= 0, b = { n: r[0], v: r[1], total: t, from: t ? 0 : at, to: t ? r[1] : at + r[1] }; at = b.to; return b; });
  }
  A.own("wfall", "Waterfall chart", 29.2, 12.4, function (p) {
    var l = bars4(p), most = Math.max.apply(null, [1].concat(l.map(function (b) { return Math.max(b.from, b.to); }))), w = p.w, h = p.h, band = (w - 0.6) / Math.max(1, l.length), top = 2.4, end = h - 2.1, up = function (v) { return end - v / most * (end - top); }, out = txt(w / 2, 0.95, get(p.ad, "wtt") || "Chart Title", "middle", 0.8), C = { up: "#156082", down: "#c2410c", tot: "#475569" };
    l.forEach(function (b, i) {
      var x = 0.3 + band * i + band * 0.18, bw = band * 0.64, y = up(Math.max(b.from, b.to));
      out += box4(x, y, bw, up(Math.min(b.from, b.to)) - y, b.total ? C.tot : b.v < 0 ? C.down : C.up) + txt(x + bw / 2, y - 0.2, b.total ? b.v : signed(b.v), "middle", 0.66, ' font-weight="700"') + txt(x + bw / 2, end + 0.8, b.n, "middle", Math.min(0.64, band / Math.max(4, b.n.length) * 1.7));
      if (i < l.length - 1) { out += '<path d="M' + r2(x + bw) + " " + r2(up(b.to)) + "H" + r2(x + band) + '" stroke="#64748b" stroke-width="0.05"/>'; }
    });
    out += '<path d="M0.3 ' + r2(end) + "H" + r2(w - 0.3) + '" stroke="#1f2937" stroke-width="0.06"/>';
    [["Increase", C.up], ["Decrease", C.down], ["Total", C.tot]].forEach(function (g, i) { out += box4(w / 2 - 6.6 + i * 4.6, h - 0.75, 0.45, 0.45, g[1]) + txt(w / 2 - 5.95 + i * 4.6, h - 0.32, g[0], "start", 0.6); });
    return draw4(p, out);
  });
  pane("waterfall", "Waterfall Chart", "Insert > Chart > Waterfall", {
    on: "slide", draw: function (a, body) {
      var s = a.here(), i = s.pics.map(function (p) { return p.pic; }).indexOf("wfall"), d = get(a.deck(), "wfd"), p = s.pics[i], n = a.st().at, tot;
      if (i < 0) { if (!d) { body.appendChild(a.elx("p", "ppa-hint", "There is no waterfall chart on this slide.")); return; } a.btn(a.row(body), "Insert Waterfall Chart", function () { a.putSlides(a.st().slides.map(function (q, k) { return k === n ? putOwn(q, "wfall", { x: 2.33, y: 5.07, ad: { wd: d } }) : q; }), "The chart is on the slide, with the numbers of the worksheet."); }, "wfin"); return; }
      tot = get(p.ad, "wq") || [];
      a.control(body, "wtt", get(p.ad, "wtt"), function (v) { a.obj(i, { wtt: v }, "The chart has a new title."); });
      body.appendChild(a.elx("p", "ppa-hint", "The numbers of the chart. In PowerPoint, right-click a column for Set as Total."));
      get(p.ad, "wd").forEach(function (r, k) {
        var el = a.field(body, r[0], a.input("number", r[1], { step: 1 })), box = a.elx("label", "ppa-tick"), c = a.input("checkbox", tot.indexOf(r[0]) >= 0);
        el.setAttribute("data-set", "wv" + k); c.setAttribute("data-set", "wq" + k); box.appendChild(c); box.appendChild(a.elx("span", null, "Set " + r[0] + " as Total")); body.appendChild(box);
        el.onchange = function () { a.obj(i, { wd: get(p.ad, "wd").map(function (q, j) { return j === k ? [q[0], Number(el.value) || 0] : q; }) }, r[0] + " is " + (Number(el.value) || 0) + " now."); };
        c.onchange = function () { var l = get(p.ad, "wd").map(function (q) { return q[0]; }).filter(function (q) { return q === r[0] ? c.checked : tot.indexOf(q) >= 0; }); a.obj(i, { wq: l.length ? l : null }, r[0] + (c.checked ? " is a total now." : " is not a total now.")); };
      });
    }
  });

  /* Slope chart: a line chart with two points for each line */
  set("object", "sd", "Lines", { free: true });
  set("object", "sy", "Years", { free: true });
  set("object", "hs", "Highlight", { fits: function (p) { return p.pic === "slope"; }, text: 30 });
  set("object", "sn", "Names beside the lines", { fits: function (p) { return p.pic === "slope"; }, tick: true });
  A.own("slope", "Slope chart", 29.2, 12.4, function (p) {
    var l = get(p.ad, "sd") || [], hs = get(p.ad, "hs"), near4 = get(p.ad, "sn"), w = p.w, h = p.h, all = [].concat.apply([], l.map(function (r) { return [r[1], r[2]]; })), lo = Math.min.apply(null, all), hi = Math.max.apply(null, all), top = 2.8, end = h - (near4 ? 1 : 2), xa = w * 0.28, xb = w * 0.72, up = function (v) { return end - (v - lo) / Math.max(1, hi - lo) * (end - top); }, COL = ["#156082", "#c2410c", "#166534", "#7e22ce", "#a16207", "#0369a1"], y = get(p.ad, "sy") || ["", ""];
    var out = txt(w / 2, 0.95, get(p.ad, "wtt") || "Chart Title", "middle", 0.8) + txt(xa, 2, y[0], "middle", 0.7, ' font-weight="700"') + txt(xb, 2, y[1], "middle", 0.7, ' font-weight="700"') + '<path d="M' + r2(xa) + " 2.3V" + r2(end + 0.3) + "M" + r2(xb) + " 2.3V" + r2(end + 0.3) + '" stroke="#cbd5e1" stroke-width="0.06"/>';
    function places(k) { var o = l.map(function (r, i) { return [i, up(r[k])]; }).sort(function (a, b) { return a[1] - b[1]; }), z = {}; o.forEach(function (q, i) { if (i && q[1] - o[i - 1][1] < 0.75) { q[1] = o[i - 1][1] + 0.75; } z[q[0]] = q[1]; }); return z; }
    var pa = places(1), pb = places(2);
    l.forEach(function (r, i) {
      var on = hs && low(hs) === low(r[0]), c = hs ? on ? "#c2410c" : "#94a3b8" : COL[i % 6], b = on ? ' font-weight="700"' : "";
      out += '<path d="M' + r2(xa) + " " + r2(up(r[1])) + "L" + r2(xb) + " " + r2(up(r[2])) + '" stroke="' + c + '" stroke-width="' + (on ? 0.2 : 0.11) + '"/><circle cx="' + r2(xa) + '" cy="' + r2(up(r[1])) + '" r="0.2" fill="' + c + '"/><circle cx="' + r2(xb) + '" cy="' + r2(up(r[2])) + '" r="0.2" fill="' + c + '"/>';
      out += txt(xa - 0.5, pa[i] + 0.22, near4 ? r[0] + "  " + r[1] : r[1], "end", 0.62, b) + txt(xb + 0.5, pb[i] + 0.22, near4 ? r[2] + "  " + r[0] : r[2], "start", 0.62, b);
      if (!near4) { out += box4(1 + i * (w - 2) / l.length, h - 0.75, 0.45, 0.45, c) + txt(1.6 + i * (w - 2) / l.length, h - 0.32, r[0], "start", 0.58); }
    });
    return draw4(p, out);
  });
  pane("slope", "Slope Chart", "Format the slope chart", {
    on: "object", fits: function (p) { return p.pic === "slope"; }, keys: ["wtt", "sn"], hint: "A slope chart is a line chart with two points for each line. One line has a strong colour, the others are grey.",
    draw: function (a, body, i) { var p = a.here().pics[i], el; if (!p || p.pic !== "slope") { return; } el = a.field(body, "Highlight", a.select([["", "None: every line has its own colour"]].concat(get(p.ad, "sd").map(function (r) { return [r[0], r[0]]; })), get(p.ad, "hs"))); el.setAttribute("data-set", "hs"); el.onchange = function () { a.obj(i, { hs: el.value || null }, "Highlight: " + (el.value || "none") + "."); }; }
  });

  /* KPI tiles: one number, what it is compared with, and how it is going (a colour, a sign and a word) */
  var STAT = { good: ["On target", "#166534", "M0.05 0.35L0.3 0.6L0.75 0.05"], watch: ["Watch it", "#a16207", "M0.4 0V0.4M0.4 0.6V0.68"], bad: ["Off target", "#b91c1c", "M0.1 0.05L0.7 0.65M0.7 0.05L0.1 0.65"] };
  function isKpi(p) { return /^kpi\d$/.test(p.pic || ""); }
  set("object", "kl", "What it measures", { fits: isKpi, text: 24 });
  set("object", "kn", "Number", { fits: isKpi, text: 10 });
  set("object", "kt", "Compared with", { fits: isKpi, text: 28 });
  set("object", "ks", "Status", { fits: isKpi, v: { good: "On target", watch: "Watch it", bad: "Off target" } });
  [1, 2, 3, 4].forEach(function (n) {
    A.own("kpi" + n, "KPI " + n, 6.9, 4.6, function (p) {
      var s = STAT[get(p.ad, "ks")], c = s ? s[1] : "#475569", w = p.w, h = p.h, line = function (y, t, z, b) { return '<text x="0.5" y="' + r2(y * h) + '" font-family="Arial, Helvetica, sans-serif" font-size="' + z + '"' + (b ? ' font-weight="700"' : "") + ' fill="#1f2937">' + esc(t) + "</text>"; };
      return '<svg viewBox="0 0 ' + w + " " + h + '"><rect x="0.05" y="0.05" width="' + (w - 0.1) + '" height="' + (h - 0.1) + '" rx="0.2" fill="#f8fafc" stroke="' + c + '" stroke-width="0.1"/><rect x="0.05" y="0.05" width="' + (w - 0.1) + '" height="0.3" fill="' + c + '"/>' + line(0.25, get(p.ad, "kl") || "What?", 0.72) + line(0.56, get(p.ad, "kn") || "0", 1.35, true) + line(0.74, get(p.ad, "kt") || "", 0.66) + (s ? '<path transform="translate(0.5 ' + r2(h * 0.82) + ')" d="' + s[2] + '" stroke="' + c + '" stroke-width="0.14" fill="none" stroke-linecap="round"/><text x="1.6" y="' + r2(h * 0.94) + '" font-family="Arial, Helvetica, sans-serif" font-size="0.68" font-weight="700" fill="' + c + '">' + s[0] + "</text>" : "") + "</svg>";
    });
  });
  function putKpi(s, more) { var k = [1, 2, 3, 4].filter(function (n) { return !s.pics.some(function (p) { return p.pic === "kpi" + n; }); })[0]; return k ? putOwn(s, "kpi" + k, { x: r2(2.33 + (k - 1) * 7.43), y: 4.9, ad: more || null }) : s; }
  pane("kpi", "KPI Tile", "KPI tiles", {
    on: "object", fits: isKpi, none: "There is no tile on this slide yet.", keys: ["kl", "kn", "kt", "ks"], hint: "In PowerPoint, a tile is a rectangle with three text boxes, grouped. Here one button makes it.",
    draw: function (a, body) { if (a.here().pics.filter(isKpi).length < 4) { a.btn(a.row(body), "Insert a Tile", function () { var n = a.st().at; a.putSlides(a.st().slides.map(function (q, k) { return k === n ? putKpi(q) : q; }), "There is a new tile. Type its words."); }, "kpin"); } }
  });
  M.checks.wfall = function (c, st) {   // "data": the numbers, "totals": the names of the totals
    var s = st.slides[c.slide - 1], p = s && s.pics.filter(function (q) { return q.pic === "wfall"; })[0], d = p && get(p.ad, "wd"), t = p && get(p.ad, "wq") || [], bad;
    if (!p) { return "There is no waterfall chart on slide " + c.slide + " yet"; }
    bad = (c.data || []).filter(function (r, i) { return !d[i] || d[i][1] !== r[1]; })[0];
    if (bad) { return bad[0] + " is not " + bad[1]; }
    bad = (c.totals || []).filter(function (n) { return t.indexOf(n) < 0; })[0];
    if (bad) { return bad + " is not a total yet"; }
    bad = c.totals && t.filter(function (n) { return c.totals.indexOf(n) < 0; })[0];
    return bad ? bad + " is a step and not a total" : "";
  };
  M.checks.fromzero = function (c, st) {   // the value axis of the chart starts at 0
    var s = st.slides[c.slide - 1], o = s && s.pics.filter(function (p) { return p.chart; })[0], x = o && M.axisOf(o);
    return !o ? "There is no chart on slide " + c.slide : x.lo ? "The value axis starts at " + x.lo : "";
  };
  STEPS.push(function (l) {
    var m;
    if ((m = /^\[Insert Waterfall Chart, slide (\d+)\]$/.exec(l))) { return function (slides, ad) { return here(m[1], function (s) { return putOwn(s, "wfall", { x: 2.33, y: 5.07, ad: { wd: get(ad || {}, "wfd") } }); })(slides); }; }
    if ((m = /^\[Waterfall data, slide (\d+): (.+) = (-?\d+)\]$/.exec(l))) { return here(m[1], function (s) { return ppt().withPics(s, s.pics.map(function (p) { return p.pic === "wfall" ? A.setObj(p, { wd: p.ad.wd.map(function (r) { return r[0] === m[2] ? [r[0], Number(m[3])] : r; }) }) : p; })); }); }
    if ((m = /^\[Insert a Tile, slide (\d+)\]$/.exec(l))) { return here(m[1], function (s) { return putKpi(s); }); }
    return null;
  });

  /* ---------- 5. Interactive slides ---------- */
  /* "tg" of a slide: [{o: the button, w: what moves, t: effect, s: "click" or "with"}]. A click on the button plays its next step (one "click" and everything that is "with" it). After the last step it starts again, as in PowerPoint. o can also be "Bookmark 1" of the video */
  var TFX = ["appear", "fade", "fly", "zoom", "gone", "out", "pulse", "spin", "grow"];
  function tidyTg(l) { l = (Array.isArray(l) ? l : []).filter(function (e) { return e && TFX.indexOf(e.t) >= 0 && e.w && e.o; }).map(function (e) { return { o: String(e.o), w: String(e.w), t: e.t, s: e.s === "with" ? "with" : "click" }; }); return l.length ? l : null; }
  set("slide", "tg", "Triggers", { free: true });
  set("object", "bk", "Bookmarks", { free: true });
  function namesOf(s) { return s.pics.map(function (p) { return ppt().objName(p); }); }
  function marksOf(s) { var l = []; s.pics.forEach(function (p) { (p.ad && p.ad.bk || []).forEach(function (t, i) { l.push(["Bookmark " + (i + 1), t]); }); }); return l; }
  function tgOf(s) { var n = namesOf(s), b = marksOf(s).map(function (x) { return x[0]; }); return (tidyTg(s.ex.ad && s.ex.ad.tg) || []).filter(function (e) { return n.indexOf(e.w) >= 0 && (n.indexOf(e.o) >= 0 || b.indexOf(e.o) >= 0); }); }
  function stepsOf(s) { var o = {}; tgOf(s).forEach(function (e) { var l = o[e.o] = o[e.o] || []; if (e.s === "click" || !l.length) { l.push([]); } l[l.length - 1].push(e); }); return o; }
  function comes(t) { return A.FX[t][1] === "Entrance"; }
  function goes(t) { return A.FX[t][1] === "Exit"; }
  function hiddenAt(s) { var seen = {}, l = []; tgOf(s).forEach(function (e) { if (seen[e.w]) { return; } seen[e.w] = true; if (comes(e.t)) { l.push(e.w); } }); return l; }   // the first effect is an entrance: it is not there at the start
  function after(s, presses) {   // what you see after these clicks: {name: true or false}
    var v = {}, st = stepsOf(s), at = {};
    namesOf(s).forEach(function (n) { v[n] = true; }); hiddenAt(s).forEach(function (n) { v[n] = false; });
    presses.forEach(function (o) { var l = st[o]; if (!l || v[o] === false) { return; } at[o] = at[o] || 0; l[at[o] % l.length].forEach(function (e) { if (comes(e.t)) { v[e.w] = true; } else if (goes(e.t)) { v[e.w] = false; } }); at[o]++; });
    return v;
  }
  function sayObj(s, n) { var p = s.pics[namesOf(s).indexOf(n)], t = p && tidy(p.text || (p.ad || {}).lw); return t ? n + ": " + t.slice(0, 18) : n; }
  pane("trigger", "Trigger", "Animations > Trigger", {
    on: "slide", hint: "A trigger is a button. The effect plays only when somebody clicks this button.",
    draw: function (a, body) {
      var s = a.here(), cfg = a.kit.cfg, n = namesOf(s), l = tgOf(s), at = a.st().at, w, t, o, h, row, bm = marksOf(s).map(function (x) { return [x[0], "On Bookmark: " + x[0]]; });
      if (n.length < 2 && !bm.length) { body.appendChild(a.elx("p", "ppa-hint", "You need a button and a second object on this slide.")); return; }
      function list(k, label, opts, now, key) { var el = a.field(body, label, a.select(opts, opts.some(function (x) { return x[0] === cfg[k]; }) ? cfg[k] : now)); el.setAttribute("data-set", key); el.onchange = function () { cfg[k] = el.value; }; return el; }
      var opts = n.map(function (x) { return [x, sayObj(s, x)]; });
      w = list("_tw", "Object that moves", opts, n[1] || n[0], "tgw");
      t = list("_tt", "Effect", TFX.map(function (k) { return [k, A.FX[k][0] + " (" + A.FX[k][1] + ")"]; }), "appear", "tgt");
      o = list("_to", "Trigger: On Click of", opts.concat(bm), n[0], "tgo");
      h = list("_th", "Start", [["click", "On Click"], ["with", "With Previous"]], "click", "tgs");
      row = a.row(body);
      a.btn(row, "Add", function () { if (w.value === o.value && comes(t.value)) { a.say("A button that is not there cannot be clicked. Choose two different objects.", true); return; } a.slide(at, { tg: tidyTg(l.concat([{ o: o.value, w: w.value, t: t.value, s: h.value }])) }, "A click on " + o.value + " plays " + A.FX[t.value][0] + " for " + w.value + "."); }, "tgadd");
      l.forEach(function (e, i) { var p = a.elx("p", "ppx-tg ppa-wide", ""), b; p.appendChild(a.elx("span", null, (i + 1) + ". " + e.o + " \u2192 " + e.w + ": " + A.FX[e.t][0] + (e.s === "with" ? " (with)" : "") + " ")); body.appendChild(p); b = a.btn(p, "Remove", function () { var z = l.filter(function (x, k) { return k !== i; }); a.slide(at, { tg: z.length ? z : null }, "The effect is gone."); }, "tgrem" + i); b.setAttribute("aria-label", "Remove effect " + (i + 1)); });
    }
  });
  old.deckLook5 = M.deckLook;
  M.deckLook = function (root, st, slideEl, s) {   // a small flash beside each thing that a trigger moves
    old.deckLook5(root, st, slideEl, s);
    var g = slideEl.querySelector(":scope > .ppx-flash"), seen = {}, h = tgOf(s).map(function (e) { var p = s.pics[namesOf(s).indexOf(e.w)]; if (seen[e.w]) { return ""; } seen[e.w] = true; return '<span class="ppa-num" style="left:' + r2(Math.max(0, (p.x - 0.5) / 33.87 * 100)) + "%;top:" + r2(Math.max(0, (p.y - 0.6) / 19.05 * 100)) + '%">\u26A1</span>'; }).join("");
    if (g) { g.remove(); } if (h) { slideEl.insertAdjacentHTML("beforeend", '<span class="ppa-anmarks ppx-flash" aria-hidden="true">' + h + "</span>"); }
  };

  /* A video of 20 seconds, drawn here: green beans get brown. It plays in the show with a click */
  var LONG = 20, playing = null;
  function mixHex(a, b, k) { return "#" + [1, 3, 5].map(function (i) { var x = parseInt(a.slice(i, i + 2), 16), y = parseInt(b.slice(i, i + 2), 16); return ("0" + Math.round(x + (y - x) * k).toString(16)).slice(-2); }).join(""); }
  function frame(p, t) {
    var k = Math.max(0, Math.min(1, (t - 2) / 14)), c = mixHex("#8fae5d", "#4a2511", k), h = "", i, a;
    for (i = 0; i < 12; i++) { a = i * 2.4 + t * 0.9; h += '<ellipse cx="' + r2(80 + Math.cos(a) * (8 + i * 1.7)) + '" cy="' + r2(44 + Math.sin(a) * (7 + i * 1.5)) + '" rx="5" ry="3.5" transform="rotate(' + Math.round(a * 57) + " " + r2(80 + Math.cos(a) * (8 + i * 1.7)) + " " + r2(44 + Math.sin(a) * (7 + i * 1.5)) + ')" fill="' + c + '" stroke="#1f2937" stroke-width="0.6"/>'; }
    if (t >= 13) { h += '<path d="M66 10C60 4 72 0 66 -6M84 10C78 4 90 0 84 -6" fill="none" stroke="#94a3b8" stroke-width="3" transform="translate(0 ' + r2(6 - (t % 2)) + ')"/>'; }
    return '<svg viewBox="0 0 160 90"><rect width="160" height="90" fill="#e2e8f0"/><circle cx="80" cy="44" r="36" fill="#94a3b8" stroke="#1f2937" stroke-width="3"/><circle cx="80" cy="44" r="30" fill="#f8fafc"/>' + h + '<rect y="80" width="160" height="10" fill="#1f2937"/><rect x="22" y="84" width="110" height="2.500" fill="#64748b"/><rect x="22" y="84" width="' + r2(t / LONG * 110) + '" height="2.500" fill="#f59e0b"/>' + ((p.ad || {}).bk || []).map(function (b) { return '<circle cx="' + r2(22 + b / LONG * 110) + '" cy="85.200" r="2.600" fill="#fde047" stroke="#111827" stroke-width="0.6"/>'; }).join("") + (playing && playing.p === p.pic ? '<path d="M8 82.500V87.500M12 82.500V87.500" stroke="#ffffff" stroke-width="2"/>' : '<path d="M7 82L14 85L7 88Z" fill="#ffffff"/>') + '<text x="136" y="87.500" font-size="6" font-family="Arial, sans-serif" fill="#ffffff">0:' + ("0" + Math.floor(t)).slice(-2) + "</text></svg>";
  }
  A.own("roastvideo", "Roast video", 16, 9, function (p) { return frame(p, 0); });
  pane("bookmark", "Bookmarks", "Playback > Add Bookmark", {
    on: "object", fits: function (p) { return p.pic === "roastvideo"; }, none: "There is no video on this slide.", hint: "Move the video to a moment. Then add a bookmark there.",
    draw: function (a, body, i) {
      var p = a.here().pics[i], cfg = a.kit.cfg, t = cfg._vt || 0, view, r, l, row;
      if (!p || p.pic !== "roastvideo") { return; }
      l = get(p.ad, "bk") || [];
      view = a.elx("div", "ppa-wide ppx-view"); view.innerHTML = frame(p, t); body.appendChild(view);
      r = a.field(body, "Time of the video (seconds)", a.input("number", t, { min: 0, max: LONG, step: 1 })); r.setAttribute("data-set", "vt"); r.parentNode.classList.add("ppa-wide");
      r.oninput = function () { t = cfg._vt = Math.max(0, Math.min(LONG, Number(r.value) || 0)); view.innerHTML = frame(p, t); };
      row = a.row(body);
      a.btn(row, "Add Bookmark", function () { t = cfg._vt || 0; if (l.indexOf(t) >= 0) { a.say("There is a bookmark at this moment already.", true); return; } a.obj(i, { bk: l.concat([t]).sort(function (x, y) { return x - y; }) }, "There is a bookmark at " + t + " seconds."); }, "bkadd");
      l.forEach(function (b, k) { a.btn(row, "Remove Bookmark " + (k + 1) + " (" + b + " s)", function () { a.obj(i, { bk: l.length > 1 ? l.filter(function (x) { return x !== b; }) : null }, "The bookmark is gone."); }, "bkrem" + k); });
    }
  });

  /* Maps for clickable places. A place is at (x, y) from 0 to 160 and from 0 to 90 */
  A.own("townmap", "Town map", 24, 13.5, function () { return '<svg viewBox="0 0 160 90"><rect width="160" height="90" fill="#dcfce7"/><path d="M0 62C40 52 70 80 160 60V74C90 92 50 64 0 76Z" fill="#7dd3fc"/><path d="M0 30H160M52 0V60M112 0V64" stroke="#ffffff" stroke-width="7"/><path d="M0 30H160M52 0V60M112 0V64" stroke="#94a3b8" stroke-width="0.8"/>' + [[26, 18, "Station Road"], [82, 44, "Harbour"], [136, 18, "Mill Lane"]].map(function (q) { return '<rect x="' + (q[0] - 13) + '" y="' + (q[1] - 9) + '" width="26" height="15" fill="#fde68a" stroke="#78350f"/><path d="M' + (q[0] - 15) + " " + (q[1] - 9) + "L" + q[0] + " " + (q[1] - 16) + "L" + (q[0] + 15) + " " + (q[1] - 9) + 'Z" fill="#b91c1c"/><text x="' + q[0] + '" y="' + (q[1] + 1) + '" font-size="4" font-weight="700" font-family="Arial, sans-serif" text-anchor="middle" fill="#1f2937">' + q[2] + "</text>"; }).join("") + "</svg>"; });
  A.own("trailmap", "Trail map", 24, 13.5, function () { return '<svg viewBox="0 0 160 90"><rect width="160" height="90" fill="#bbf7d0"/><path d="M14 80C30 50 50 70 60 46S100 40 104 22S140 20 148 12" fill="none" stroke="#a16207" stroke-width="4" stroke-dasharray="6 3"/><ellipse cx="112" cy="62" rx="26" ry="14" fill="#7dd3fc" stroke="#0369a1"/>' + [[24, 26], [36, 20], [44, 32], [130, 34], [144, 40]].map(function (q) { return '<path d="M' + q[0] + " " + (q[1] - 12) + "L" + (q[0] + 8) + " " + (q[1] + 6) + "H" + (q[0] - 8) + 'Z" fill="#15803d"/>'; }).join("") + [[34, 44, "Old cedar"], [112, 62, "Frog pond"], [140, 20, "Bird tower"]].map(function (q) { return '<rect x="' + (q[0] - 15) + '" y="' + (q[1] - 5) + '" width="30" height="9" rx="2" fill="#ffffff" stroke="#1f2937"/><text x="' + q[0] + '" y="' + (q[1] + 1.4) + '" font-size="5" font-weight="700" font-family="Arial, sans-serif" text-anchor="middle" fill="#1f2937">' + q[2] + "</text>"; }).join("") + "</svg>"; });

  /* In the show */
  function stopVideo() { if (playing) { clearInterval(playing.timer); playing = null; } }
  old.showDone5 = M.showDone;
  M.showDone = function () { stopVideo(); old.showDone5(); };
  old.showDrawn5 = M.showDrawn;
  M.showDrawn = function (root, s, was, over, calm, note) {
    old.showDrawn5(root, s, was, over, calm, note);
    stopVideo();
    if (over || !s) { return; }
    var st = stepsOf(s), n = namesOf(s), els = Array.prototype.filter.call(root.children, function (x) { return x.classList.contains("ppt-pic"); }), at = {}, vid = s.pics.map(function (p) { return p.pic; }).indexOf("roastvideo");
    function el(w) { return els[n.indexOf(w)]; }
    function press(o) { var l = st[o], k = at[o] || 0; if (!l) { return; } l[k % l.length].forEach(function (e) { if (el(e.w)) { A.effect(el(e.w), { t: e.t, u: A.FX[e.t][2] }, !calm); } }); at[o] = k + 1; note.textContent = l[k % l.length].map(function (e) { return sayObj(s, e.w).replace(/^.*?: /, "") + ": " + A.FX[e.t][0]; }).join(", "); }
    hiddenAt(s).forEach(function (w) { if (el(w)) { A.lookOf7(el(w)).hide = true; A.dress7(el(w)); } });
    function button(x, label, f) {
      if (!x) { return; }
      x.style.cursor = "pointer"; x.setAttribute("tabindex", "0"); x.setAttribute("role", "button"); x.setAttribute("aria-label", label);
      x.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); f(); });
      x.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); e.stopPropagation(); f(); } });
    }
    Object.keys(st).forEach(function (o) { button(el(o), sayObj(s, o).replace(/^.*?: /, ""), function () { press(o); }); });
    if (vid >= 0) {
      button(els[vid], "Play or pause the video", function () {
        var p = s.pics[vid], art = els[vid].querySelector(".ppa-art"), t = at._t || 0, marks = marksOf(s);
        if (playing) { stopVideo(); art.innerHTML = frame(p, t); note.textContent = "Pause at " + Math.floor(t) + " seconds."; return; }
        if (t >= LONG) { t = 0; }
        note.textContent = "The video plays.";
        playing = { p: p.pic, timer: setInterval(function () {
          var b = t; t = Math.min(LONG, t + 0.25); at._t = t;
          art.innerHTML = frame(p, t);
          marks.forEach(function (m) { if (m[1] > b && m[1] <= t || !m[1] && !b) { press(m[0]); } });
          if (t >= LONG) { stopVideo(); art.innerHTML = frame(p, t); }
        }, 250) };
      });
    }
  };
  function find5(s, x) { var n = namesOf(s), i = n.indexOf(x), j = s.pics.map(function (p) { return low(p.text); }).indexOf(low(x)); return i >= 0 ? x : j >= 0 ? n[j] : /^Bookmark/.test(x) ? x : ""; }
  M.checks.clicked = function (c, st) {   // "press": what is clicked (names or words), "show" and "hide": what must be there and must not be there then
    var s = st.slides[c.slide - 1], v, bad = "", press = (c.press || []).map(function (x) { return find5(s, x); }), who = c.press && c.press.length ? "After a click on " + c.press.join(", then ") + ": " : "At the start: ";
    if (!s) { return "There is no slide " + c.slide; }
    v = after(s, press);
    (c.press || []).some(function (x, i) { bad = !press[i] ? "\u201c" + x + "\u201d is not on slide " + c.slide : !stepsOf(s)[press[i]] ? "A click on \u201c" + x + "\u201d does nothing yet" : ""; return !!bad; });
    if (bad) { return bad; }
    (c.show || []).some(function (x) { bad = v[find5(s, x)] ? "" : who + "\u201c" + x + "\u201d is not there"; return !!bad; });
    if (!bad) { (c.hide || []).some(function (x) { bad = v[find5(s, x)] ? who + "\u201c" + x + "\u201d is there, but it should not be" : ""; return !!bad; }); }
    return bad;
  };
  M.checks.bookmarks = function (c, st) { var s = st.slides[c.slide - 1], l = s ? marksOf(s).map(function (x) { return x[1]; }) : [], m = c.at.filter(function (t) { return l.indexOf(t) < 0; })[0]; return m !== undefined ? "There is no bookmark at " + m + " seconds" : l.length > c.at.length ? "There are too many bookmarks" : ""; };
  STEPS.push(function (l) {
    var m;
    if ((m = /^\[Trigger, slide (\d+): (.+) > (.+?): ([\w /]+?)(, With Previous)?\]$/.exec(l))) { return here(m[1], function (s) { var t = TFX.filter(function (k) { return A.FX[k][0] === m[4]; })[0]; if (!t) { throw new Error("No such effect: " + l); } if (!/^Bookmark/.test(m[2])) { named(s, m[2]); } named(s, m[3]); return A.setSlide(s, { tg: (tidyTg((s.ex.ad || {}).tg) || []).concat([{ o: m[2], w: m[3], t: t, s: m[5] ? "with" : "click" }]) }); }); }
    if ((m = /^\[Remove trigger (\d+), slide (\d+)\]$/.exec(l))) { return here(m[2], function (s) { var z = tidyTg((s.ex.ad || {}).tg).filter(function (e, i) { return i !== m[1] - 1; }); return A.setSlide(s, { tg: z.length ? z : null }); }); }
    if ((m = /^\[Add Bookmark, slide (\d+): (\d+) seconds\]$/.exec(l))) { return here(m[1], function (s) { return ppt().withPics(s, s.pics.map(function (p) { return p.pic === "roastvideo" ? A.setObj(p, { bk: ((p.ad || {}).bk || []).concat([Number(m[2])]).sort(function (x, y) { return x - y; }) }) : p; })); }); }
    if ((m = /^\[Remove Bookmark, slide (\d+): (\d+) seconds\]$/.exec(l))) { return here(m[1], function (s) { return ppt().withPics(s, s.pics.map(function (p) { return p.pic === "roastvideo" ? A.setObj(p, { bk: p.ad.bk.filter(function (t) { return t !== Number(m[2]); }) }) : p; })); }); }
    return null;
  });

  /* ---------- 6. Work as a team ---------- */
  var TEAM = { Rosa: "#c2410c", Emil: "#1d4ed8", Nadia: "#7e22ce", Tom: "#166534", Mina: "#a16207", You: "#0f766e" };
  function face(who) { return '<i class="ppx-face" style="background:' + (TEAM[who] || "#475569") + '">' + esc(who.charAt(0)) + "</i>"; }
  VIEW.people = function (v, ad) {   // who can do what: the answers of the form with the names of the people as keys
    var W = { "Can edit": "\u270E edit", "Can view": "\u25CB view", "No access": "\u2717 nothing" };
    return '<div class="ppx-people">' + Object.keys(TEAM).filter(function (n) { return n in v || (get(ad, "ppl") || []).indexOf(n) >= 0; }).map(function (n) { return "<p>" + face(n) + "<strong>" + n + "</strong> " + (W[v[n]] || "?") + "</p>"; }).join("") + "</div>";
  };
  set("deck", "ppl", "People", { free: true });

  /* Changes by others: "rv" of a slide: [{by: name, w: Title, Content or an object, t: what changed, no: it is not shown in PowerPoint}]. "rd": the learner has seen them */
  set("slide", "rv", "Changes", { free: true });
  set("slide", "rd", "Read", { tick: true });
  function rvOf(s) { return get(s.ex.ad, "rv") || []; }
  old.slideMark = M.slideMark;
  M.slideMark = function (s) { var l = rvOf(s); return old.slideMark(s) + (l.some(function (r) { return !r.no; }) && !get(s.ex.ad, "rd") ? '<span class="ppx-unread" aria-hidden="true"></span>' : ""); };
  old.deckLook6 = M.deckLook;
  M.deckLook = function (root, st, slideEl, s) {   // a turquoise frame around what others have changed
    old.deckLook6(root, st, slideEl, s);
    Array.prototype.forEach.call(slideEl.querySelectorAll(":scope > .ppx-frame"), function (e) { e.remove(); });
    if (get(s.ex.ad, "rd")) { return; }
    rvOf(s).filter(function (r) { return !r.no; }).forEach(function (r) {
      var p = s.pics[namesOf(s).indexOf(r.w)], b = p ? [p.x, p.y, p.w, p.h] : r.w === "Title" ? [2.33, 1.01, 29.21, 3.68] : [2.33, 5.07, 29.21, 12];
      slideEl.insertAdjacentHTML("beforeend", '<span class="ppx-frame" aria-hidden="true" style="left:' + r2(b[0] / 33.87 * 100) + "%;top:" + r2(b[1] / 19.05 * 100) + "%;width:" + r2(b[2] / 33.87 * 100) + "%;height:" + r2(b[3] / 19.05 * 100) + '%"><b>' + esc(r.by) + "</b></span>");
    });
  };
  pane("changes", "Changes", "What others have changed", {
    on: "slide", hint: "A blue dot beside a slide means: there is something new. The frame shows where.",
    draw: function (a, body) {
      var s = a.here(), l = rvOf(s), i = a.st().at, ul;
      if (!l.length) { body.appendChild(a.elx("p", "ppa-hint", "Nobody has changed this slide.")); return; }
      ul = a.elx("ul", "ppa-list ppa-wide"); l.filter(function (r) { return !r.no; }).forEach(function (r) { var li = a.elx("li"); li.innerHTML = face(r.by) + " " + esc(r.by) + ": " + esc(r.t); ul.appendChild(li); }); body.appendChild(ul);
      if (l.some(function (r) { return r.no; })) { body.appendChild(a.elx("p", "ppa-hint", "There may be more: PowerPoint does not mark new notes, deleted shapes, comments and animations.")); }
      a.control(body, "rd", get(s.ex.ad, "rd"), function (v) { a.slide(i, { rd: v }, v ? "The mark of slide " + (i + 1) + " is gone." : "The mark is back."); });
    }
  });
  M.checks.read = function (c, st) { var k = c.slides.filter(function (n) { return !st.slides[n - 1] || !get(st.slides[n - 1].ex.ad, "rd"); })[0]; return k ? "You have not looked at the changes on slide " + k + " yet" : ""; };

  /* Conflicts: "cf": [{slide: number, by: name, box: title or body, line: number, mine: words, theirs: words}], "cx": what the learner chose: {0: "mine"} */
  set("deck", "cf", "Conflicts", { free: true });
  set("deck", "cx", "Choices", { free: true });
  function setLine(s, box, line, t) { var l; if (!line) { return ppt().withText(s, box, t); } l = (s.text[box] || "").split("\n"); l[line - 1] = t; return ppt().withText(s, box, l.join("\n")); }
  function settle(slides, c, who) { return slides.map(function (s, i) { return i === c.slide - 1 ? setLine(s, c.box, c.line, who === "mine" ? c.mine : c.theirs) : s; }); }
  pane("conflicts", "Resolve Conflicts", "Resolve conflicts", {
    on: "deck", draw: function (a, body) {
      var l = get(a.deck(), "cf") || [], r = copy(get(a.deck(), "cx") || {}), cfg = a.kit.cfg, k = Math.min(cfg._cf || 0, l.length - 1), c = l[k], row, box;
      if (!c) { body.appendChild(a.elx("p", "ppa-hint", "There are no conflicts.")); return; }
      body.appendChild(a.elx("p", "ppa-hint", "Conflict " + (k + 1) + " of " + l.length + ", slide " + c.slide + ". Two people changed the same thing. Which one stays?"));
      box = a.elx("div", "ppa-wide ppx-two");
      [["mine", "My Changes", "You", c.mine], ["theirs", "Changes by Others", c.by, c.theirs]].forEach(function (x) {
        var d = a.elx("div", "ppx-side" + (r[k] === x[0] ? " is-on" : "")), b;
        d.innerHTML = "<p>" + face(x[2]) + " <strong>" + esc(x[2]) + "</strong></p><p>" + esc(x[3]) + "</p>"; box.appendChild(d);
        b = a.btn(d, x[1], function () { r[k] = x[0]; a.kit.did({ ad: Object.assign({}, (a.st().did || {}).ad, { cx: r }) }); a.putSlides(settle(a.st().slides, c, x[0]), "Slide " + c.slide + " has the words of " + (x[2] === "You" ? "you" : x[2]) + " now."); }, "cf" + x[0]);
        b.setAttribute("aria-pressed", String(r[k] === x[0]));
      });
      body.appendChild(box); row = a.row(body);
      [["Previous", -1], ["Next", 1]].forEach(function (x) { var b = a.btn(row, x[0], function () { cfg._cf = k + x[1]; a.again(); }, "cfgo" + x[0]); b.disabled = !l[k + x[1]]; });
    }
  });
  M.checks.settled = function (c, st) {   // "want": ["mine", "theirs"] one for each conflict, "why": [what to say when it is wrong]
    var ad = deckAd(st), l = get(ad, "cf") || [], r = get(ad, "cx") || {}, k = l.map(function (x, i) { return i; }).filter(function (i) { return !r[i]; })[0], bad;
    if (k !== undefined) { return "Conflict " + (k + 1) + " is still open"; }
    bad = c.want.map(function (w, i) { return i; }).filter(function (i) { return c.want[i] !== "any" && r[i] !== c.want[i]; })[0];
    return bad === undefined ? "" : "Conflict " + (bad + 1) + ": " + ((c.why || [])[bad] || "the other version is the right one");
  };

  /* Version History: "vh": [[time, name, [slides]], ...], the newest first. "vr": the time of the version that was restored */
  set("deck", "vh", "Versions", { free: true });
  set("deck", "vr", "Restored version", { text: 40 });
  function fromVersion(list, k) { return ppt().startSlides({ slides: k === undefined ? list : [list[k]] }).map(function (s) { return Object.assign({}, s, { from: -1 }); }); }
  function shortSlide(s) { var t = typeof s.title === "string" ? s.title : "", b = [].concat(s.body || []).map(function (x) { return typeof x === "string" ? x : x.t; }); return "<strong>" + esc(t) + "</strong>" + (b.length ? "<br>" + b.map(esc).join("<br>") : ""); }
  pane("versions", "Version History", "Version History", {
    on: "deck", hint: "Click a version to open it. Your file does not change until you restore it.",
    draw: function (a, body) {
      var l = get(a.deck(), "vh") || [], cfg = a.kit.cfg, k = cfg._vh, row, ol;
      l.forEach(function (v, i) { var b = a.btn(a.row(body), "", function () { cfg._vh = i; a.again(); }, "vh" + i); b.innerHTML = face(v[1]) + " " + esc(v[0]) + ", " + esc(v[1]); b.setAttribute("aria-pressed", String(k === i)); if (k === i) { b.classList.add("ppx-on"); } });
      if (k === undefined || !l[k]) { return; }
      ol = a.elx("ol", "ppa-wide ppx-version");
      l[k][2].forEach(function (s, i) { var li = a.elx("li"); li.innerHTML = shortSlide(s) + " "; a.btn(li, "Copy This Slide", function () { var at = a.st().at, z = a.st().slides; a.kit.setSlides(z.slice(0, at + 1).concat(fromVersion(l[k][2], i), z.slice(at + 1))); a.kit.goTo(at + 1); a.say("The old slide is in your file, after the slide that was open."); a.again(); }, "vc" + i).setAttribute("aria-label", "Copy slide " + (i + 1) + " into the file of today"); ol.appendChild(li); });
      body.appendChild(ol); row = a.row(body);
      a.btn(row, "Restore", function () { a.kit.did({ ad: Object.assign({}, (a.st().did || {}).ad, { vr: l[k][0] }) }); a.putSlides(fromVersion(l[k][2]), "The whole file is as it was: " + l[k][0] + "."); }, "vrestore");
    }
  });
  M.checks.restored = function (c, st) { var v = get(deckAd(st), "vr"); return c.is === null ? v ? "You restored the whole file. Copy only one slide" : "" : v === c.is ? "" : v ? "You restored the version " + v + ". It should be " + c.is : "You have not restored a version yet"; };

  M.checks.cleanname = function (c, st) { var n = tidy(answers(deckAd(st), "name").n); return !n ? "There is no file name yet" : /\s/.test(n) ? "The name \u201c" + n + "\u201d has a space in it" : /final|new|neu/i.test(n) ? "Take the words final and new out of the name" : ""; };   // the form "name", field "n"

  /* Two files side by side */
  pane("sidebyside", "Arrange All", "View > Arrange All", {
    on: "deck", hint: "Your file is on the left. The other copy is on the right. Read them line by line.",
    draw: function (a, body) {
      var op = get(a.deck(), "op") || {}, n = Object.keys(op)[0], d = a.elx("div", "ppa-wide ppx-two"), side = function (name, l) { return '<div class="ppx-side"><p><strong>' + esc(name) + '</strong></p><ol class="ppx-version">' + l.map(function (s) { return "<li>" + shortSlide(s) + "</li>"; }).join("") + "</ol></div>"; };
      if (!n) { return; }
      d.innerHTML = side("Your file", a.st().slides.map(function (s) { return { title: s.text.title || "", body: (s.text.body || "").split("\n").filter(Boolean) }; })) + side(n, op[n]);
      body.appendChild(d);
    }
  });
  STEPS.push(function (l) {
    var m;
    if ((m = /^\[Resolve conflict (\d+): (My Changes|Changes by Others)\]$/.exec(l))) { return function (slides, ad) { return settle(slides, get(ad, "cf")[m[1] - 1], m[2] === "My Changes" ? "mine" : "theirs"); }; }
    if ((m = /^\[Restore version: (.+)\]$/.exec(l))) { return function (slides, ad) { return fromVersion(get(ad, "vh").filter(function (v) { return v[0] === m[1]; })[0][2]); }; }
    if ((m = /^\[Copy slide (\d+) of version (.+) after slide (\d+)\]$/.exec(l))) { return function (slides, ad) { return slides.slice(0, Number(m[3])).concat(fromVersion(get(ad, "vh").filter(function (v) { return v[0] === m[2]; })[0][2], m[1] - 1), slides.slice(Number(m[3]))); }; }
    if ((m = /^\[Delete slide (\d+) at the end of the work\]$/.exec(l))) { return function (slides) { return slides.filter(function (s, i) { return i !== m[1] - 1; }); }; }
    return null;
  });
  DIDS.push(function (l) {
    var m = /^\[Resolve conflict (\d+): (My Changes|Changes by Others)\]$/.exec(l), v = /^\[Restore version: (.+)\]$/.exec(l);
    if (v) { return function (slides, did) { return didAd(did, { vr: v[1] }); }; }
    return m && function (slides, did) { var r = copy((did.ad || {}).cx || {}); r[m[1] - 1] = m[2] === "My Changes" ? "mine" : "theirs"; return didAd(did, { cx: r }); };
  });

  /* ---------- 7. Present online and record ---------- */
  function human(x, y, s, col) { return '<g transform="translate(' + x + " " + y + ") scale(" + s + ')"><circle cx="0" cy="-10" r="11" fill="#e0ac7e" stroke="#1f2937"/><path d="M-11 -12C-12 -26 12 -26 11 -12C6 -18 -4 -18 -11 -12Z" fill="#3b1d0a"/><path d="M-20 26C-20 4 20 4 20 26Z" fill="' + (col || "#1f6b4a") + '" stroke="#1f2937"/></g>'; }
  function word7(x, y, t, size, col, how) { return '<text x="' + x + '" y="' + y + '" font-family="Arial, sans-serif" font-size="' + (size || 8) + '" fill="' + (col || "#1f2937") + '" text-anchor="' + (how || "middle") + '">' + esc(t) + "</text>"; }
  VIEW.teams = function (v) {   // what the people in the meeting see. The form has the fields way, me and nav
    var live = v.way === "PowerPoint Live", h = '<rect width="240" height="135" fill="#292524"/>';
    if (!v.way) { return '<svg viewBox="0 0 240 135">' + h + word7(120, 70, "Nothing is shared yet", 10, "#ffffff") + "</svg>"; }
    h += '<rect x="10" y="10" width="' + (v.me === "Beside the slides" ? 160 : 220) + '" height="100" fill="#ffffff"/>' + word7(v.me === "Beside the slides" ? 90 : 105, 40, "Our new menu", 13) + word7(v.me === "Beside the slides" ? 90 : 105, 65, "Cold brew  2.90", 10);
    if (v.way === "Your whole screen") { h += '<rect x="10" y="100" width="220" height="10" fill="#1e3a8a"/><rect x="138" y="72" width="88" height="24" fill="#fef3c7" stroke="#1f2937"/>' + word7(182, 82, "Mail from the bank:", 7) + word7(182, 91, "your account ...", 7); }
    if (v.way === "One window") { h += '<rect x="10" y="10" width="220" height="9" fill="#c2410c"/>' + word7(40, 17, "PowerPoint", 6, "#ffffff"); }
    if (v.me === "Beside the slides") { h += '<rect x="176" y="10" width="54" height="100" fill="#cbd5e1"/>' + human(203, 72, 1.2); }
    if (v.me === "On the slide") { h += human(204, 80, 1.1); }
    if (live && v.nav) { h += '<path d="M14 120L22 115V125ZM42 115L50 120L42 125Z" fill="#fde047"/>' + word7(110, 123, "People can go to other slides", 8, "#ffffff"); } else { h += word7(120, 123, live ? "Everybody sees the same slide" : "No notes beside the slides for you", 8, "#ffffff"); }
    return '<svg viewBox="0 0 240 135" role="img" aria-label="What the people in the meeting see">' + h + "</svg>";
  };

  /* Cameo: a place for the camera on the slide. The page never uses the camera of the learner: it shows a drawn person */
  set("object", "cma", "Shape of the camera", { fits: function (p) { return p.pic === "cameo"; }, v: { rect: "Rectangle", round: "Rounded rectangle", circle: "Circle" }, d: "rect" });
  set("object", "cmb", "Blur the background", { fits: function (p) { return p.pic === "cameo"; }, tick: true });
  A.own("cameo", "Camera", 8, 8, function (p) {
    var w = p.w * 10, h = p.h * 10, c = get(p.ad, "cma"), id = "ppxm" + (++maskNo), blur = get(p.ad, "cmb"), s = Math.min(w, h) / 48, shape = c === "circle" ? '<ellipse cx="' + w / 2 + '" cy="' + h / 2 + '" rx="' + w / 2 + '" ry="' + h / 2 + '"/>' : '<rect width="' + w + '" height="' + h + '" rx="' + (c === "round" ? Math.min(w, h) / 7 : 0) + '"/>';
    return '<svg viewBox="0 0 ' + w + " " + h + '"><clipPath id="' + id + '">' + shape + '</clipPath><g clip-path="url(#' + id + ')"><rect width="' + w + '" height="' + h + '" fill="' + (blur ? "#cbd5e1" : "#bfdbfe") + '"/>' + (blur ? "" : '<path d="M' + w * 0.08 + " " + h * 0.2 + "h" + w * 0.24 + "v" + h * 0.5 + "h-" + w * 0.24 + 'Z" fill="#b45309"/><path d="M' + w * 0.72 + " " + h * 0.1 + "h" + w * 0.2 + "v" + h * 0.2 + "h-" + w * 0.2 + 'Z" fill="#dc2626"/>') + human(w / 2, h * 0.62, s) + "</g></svg>";
  });
  pane("cameo", "Cameo", "Insert > Cameo", {
    on: "slide", hint: "This page never uses your camera. It shows a drawing.",
    draw: function (a, body) {
      var s = a.here(), i = s.pics.map(function (p) { return p.pic; }).indexOf("cameo"), n = a.st().at, all = a.st().slides;
      function add(z) { return z.pics.some(function (p) { return p.pic === "cameo"; }) ? z : putOwn(z, "cameo", { x: 25, y: 10.2, w: 8, h: 8 }); }
      if (i < 0) { a.btn(a.row(body), "This Slide", function () { a.putSlides(all.map(function (z, k) { return k === n ? add(z) : z; }), "Your camera has a place on this slide."); }, "cmthis"); a.btn(body.lastChild, "All Slides", function () { a.putSlides(all.map(add), "Your camera has a place on every slide."); }, "cmall7"); return; }
      ["cma", "cmb"].forEach(function (k) { a.control(body, k, get(s.pics[i].ad, k), function (v) { var c = {}; c[k] = v; a.obj(i, c, SET[k].n + " has changed."); }); });
    }
  });
  function textHigh(s, box) { return (s.text[box] || "").split("\n").filter(function (x) { return x.trim(); }).reduce(function (n, x) { return n + Math.ceil(x.length / (box === "title" ? 34 : 58)) * 1.3; }, 0); }
  M.checks.nocover = function (c, st) {   // the object "of" covers no words and no other object of the slide, and it is on the slide
    var s = st.slides[c.slide - 1], p = s && s.pics.filter(function (q) { return q.pic === c.of.pic; })[0], bad = "";
    function hit(x, y, w, h) { return p.x + 0.05 < x + w && p.x + p.w - 0.05 > x && p.y + 0.05 < y + h && p.y + p.h - 0.05 > y; }
    if (c.gone) { return p ? "There is still a camera on slide " + c.slide : ""; }
    if (!p) { return ppt().PICS[c.of.pic][0] + " is not on slide " + c.slide + " yet"; }
    if (p.x < -0.05 || p.y < -0.05 || p.x + p.w > 33.92 || p.y + p.h > 19.1) { return ppt().objName(p) + " is not completely on the slide"; }
    if (s.lay === "title") { [["title", 7.2, 2.5, 0.95], ["subtitle", 10, 1.5, 0.45]].forEach(function (x) { var n = Math.min(25, tidy(s.text[x[0]]).length * x[3]); if (!bad && n && hit(16.93 - n / 2, x[1], n, x[2])) { bad = ppt().objName(p) + " covers the " + x[0]; } }); return bad; }
    if (tidy(s.text.title) && hit(2.33, 1.6, Math.min(29, s.text.title.length * 0.85), 2.4)) { return ppt().objName(p) + " covers the title"; }
    (s.text.body || "").split("\n").filter(function (x) { return x.trim(); }).forEach(function (x, i) { if (!bad && hit(2.33, 5.1 + i * 1.6, Math.min(29, 1.2 + x.length * 0.52), 1.4)) { bad = ppt().objName(p) + " covers the words \u201c" + x.slice(0, 30) + "\u201d"; } });
    s.pics.forEach(function (q) { if (!bad && q !== p && hit(q.x, q.y, q.w, q.h)) { bad = ppt().objName(p) + " covers " + ppt().objName(q); } });
    return bad;
  };

  /* Subtitles */
  var TONGUE = { en: "English", de: "German", es: "Spanish", fr: "French", hr: "Croatian" }, SAID = { en: "Welcome to our coffee talk.", de: "Willkommen zu unserem Kaffee-Vortrag.", es: "Bienvenidos a nuestra charla sobre el caf\u00e9.", fr: "Bienvenue \u00e0 notre conf\u00e9rence sur le caf\u00e9.", hr: "Dobro do\u0161li na na\u0161e predavanje o kavi." };
  set("deck", "sbt", "Always Use Subtitles", { tick: true });
  set("deck", "sbl", "Spoken Language", { v: TONGUE, d: "en" });
  set("deck", "sbo", "Subtitle Language", { v: TONGUE, d: "en" });
  set("deck", "sbp", "Position", { v: { bottom: "Bottom (Overlaid)", top: "Top (Overlaid)", below: "Below Slide", above: "Above Slide" }, d: "bottom" });
  pane("subtitles", "Subtitles", "Slide Show > Subtitle Settings", {
    on: "deck", hint: "The picture shows how it looks in the show. This page does not listen to you.",
    draw: function (a, body) {
      var ad = a.deck(), on = get(ad, "sbt"), pos = get(ad, "sbp"), out = pos === "below" || pos === "above", y = { bottom: 104, top: 12, below: 118, above: 2 }[pos], v = a.elx("div", "ppa-wide ppx-view");
      v.innerHTML = '<svg viewBox="0 0 240 135"><rect width="240" height="135" fill="#111827"/><rect x="' + (on && out ? 24 : 6) + '" y="' + (on && pos === "above" ? 22 : 4) + '" width="' + (on && out ? 192 : 228) + '" height="' + (on && out ? 108 : 127) + '" fill="#ffffff"/>' + word7(120, 60, "Where our coffee grows", 12) + word7(120, on && out ? 112 : 122, "Source: farm report 2026", 8) + (on ? '<rect x="30" y="' + y + '" width="180" height="15" fill="#000000" fill-opacity="0.85"/>' + word7(120, y + 11, SAID[get(ad, "sbo")], 8.5, "#ffffff") : "") + "</svg>";
      body.appendChild(v);
      ["sbt", "sbl", "sbo", "sbp"].forEach(function (k) { a.control(body, k, get(ad, k), function (x) { var c = {}; c[k] = x; a.putDeck(c, SET[k].n + " has changed."); }); });
    }
  });

  /* Caption lines of a video or a recording: "cap": [[start, end, words], ...]. The learner corrects the words ("cpx": {line: words}) */
  set("deck", "cap", "Captions", { free: true });
  set("deck", "cpx", "Corrected captions", { free: true });
  function capLines(ad) { var x = get(ad, "cpx") || {}; return (get(ad, "cap") || []).map(function (l, i) { return [l[0], l[1], x[i] === undefined ? l[2] : x[i]]; }); }
  pane("captions", "Captions", "Captions", {
    on: "deck", hint: "The computer wrote these captions. Read every line and correct what is wrong.",
    draw: function (a, body) {
      var l = capLines(a.deck());
      l.forEach(function (c, i) { var el = a.field(body, c[0] + " to " + c[1], a.input("text", c[2], { maxLength: 90 })); el.parentNode.classList.add("ppa-wide"); el.setAttribute("data-set", "cap" + i); el.onchange = function () { var x = copy(get(a.deck(), "cpx") || {}); x[i] = tidy(el.value); a.putDeck({ cpx: x }, "Line " + (i + 1) + " is changed."); }; });
    }
  });
  M.checks.captext = function (c, st) {   // "lines": {number from 1: [words that must be in it]}, "not": [words that must be gone]
    var l = capLines(deckAd(st)), bad = "";
    Object.keys(c.lines).some(function (n) { var w = c.lines[n].filter(function (x) { return !has(l[n - 1][2], x); })[0]; bad = w ? "Line " + n + " is \u201c" + l[n - 1][2] + "\u201d. The right word is not there yet" : ""; return !!bad; });
    if (!bad) { (c.not || []).some(function (w) { var k = l.map(function (x) { return low(x[2]); }).findIndex(function (t) { return (" " + t.replace(/[.,!?]/g, "") + " ").indexOf(" " + w + " ") >= 0; }); bad = k >= 0 ? "Line " + (k + 1) + " still has the wrong word " + w : ""; return !!bad; }); }
    return bad;
  };

  /* Ink: strokes on the slide, [x, y] in cm from the corner of the object. "irp": Ink Replay draws them again in the show */
  set("object", "ink", "Ink", { free: true });
  set("object", "irp", "Ink Replay", { fits: function (p) { return p.pic === "inkart"; }, tick: true });
  var PENS = { red: "#dc2626", blue: "#2563eb", green: "#16a34a", yellow: "#facc15" };
  function strokes(l) { return l.map(function (k) { return '<path d="M' + k.p.map(function (q) { return r2(q[0]) + " " + r2(q[1]); }).join("L") + '" fill="none" stroke="' + PENS[k.c] + '" stroke-opacity="' + (k.h ? 0.45 : 1) + '" stroke-width="' + (k.h ? 0.9 : 0.16) + '" stroke-linecap="round" stroke-linejoin="round"/>'; }).join(""); }
  A.own("inkart", "Ink", 10, 5, function (p) { var l = get(p.ad, "ink") || [], b = (p.ad || {}).ink ? inkBox(l) : [0, 0, p.w, p.h]; return '<svg viewBox="0 0 ' + b[2] + " " + b[3] + '" style="overflow:visible">' + strokes(l) + "</svg>"; });
  function inkBox(l) { var x = [], y = []; l.forEach(function (k) { k.p.forEach(function (q) { x.push(q[0]); y.push(q[1]); }); }); var a = Math.min.apply(null, x), b = Math.min.apply(null, y); return [a, b, Math.max(0.5, r2(Math.max.apply(null, x) - a)), Math.max(0.5, r2(Math.max.apply(null, y) - b))]; }
  function addInk(s, k) {   // k: {c, h, p} with places on the slide
    var i = s.pics.map(function (p) { return p.pic; }).indexOf("inkart"), p = s.pics[i], l = p ? get(p.ad, "ink").map(function (z) { return Object.assign({}, z, { p: z.p.map(function (q) { return [q[0] + p.x, q[1] + p.y]; }) }); }).concat([k]) : [k], b = inkBox(l), ad = Object.assign({}, p && p.ad, { ink: l.map(function (z) { return { c: z.c, h: z.h || undefined, p: z.p.map(function (q) { return [r2(q[0] - b[0]), r2(q[1] - b[1])]; }) }; }) }), box = { x: r2(b[0]), y: r2(b[1]), w: b[2], h: b[3], ad: ad };
    return p ? ppt().withPics(s, s.pics.map(function (q, n) { return n === i ? ppt().picWith(q, box) : q; })) : putOwn(s, "inkart", box);
  }
  function ringOf(x, y, w, h) { var l = [], i, a; for (i = 0; i <= 26; i++) { a = -1.4 + i / 24 * 2 * Math.PI; l.push([r2(x + w / 2 + Math.cos(a) * (w / 2 + 0.6 + i * 0.01)), r2(y + h / 2 + Math.sin(a) * (h / 2 + 0.6 + i * 0.01))]); } return l; }
  function inkTargets(s) { return s.pics.filter(function (p) { return p.pic !== "inkart"; }).map(function (p) { return [ppt().objName(p), p.x, p.y, p.w, p.h]; }); }
  pane("ink", "Draw", "Draw: pens and Ink Replay", {
    on: "slide", hint: "Draw in the picture with the mouse or a finger. Or use the button for a circle.",
    draw: function (a, body) {
      var s = a.here(), cfg = a.kit.cfg, n = a.st().at, i = s.pics.map(function (p) { return p.pic; }).indexOf("inkart"), pen = cfg._pen || "red", hi = !!cfg._hi, v, svg, now = null, row, sel, t = inkTargets(s), c;
      function put(k, w) { a.putSlides(a.st().slides.map(function (z, q) { return q === n ? addInk(z, k) : z; }), w); }
      row = a.row(body); Object.keys(PENS).forEach(function (k) { var b = a.btn(row, k.charAt(0).toUpperCase() + k.slice(1), function () { cfg._pen = k; a.again(); }, "pen" + k); b.insertAdjacentHTML("afterbegin", '<i class="ppx-dot" style="background:' + PENS[k] + '"></i>'); b.setAttribute("aria-pressed", String(pen === k)); if (pen === k) { b.classList.add("ppx-on"); } });
      c = a.input("checkbox", hi); c.setAttribute("data-set", "hi"); c.onchange = function () { cfg._hi = c.checked; }; row = a.elx("label", "ppa-tick"); row.appendChild(c); row.appendChild(a.elx("span", null, "Highlighter")); body.appendChild(row);
      v = a.elx("div", "ppa-wide ppx-view ppx-points");
      v.innerHTML = '<svg viewBox="0 0 33.87 19.05" aria-hidden="true"><rect width="33.87" height="19.05" fill="#ffffff"/>' + word7(2.4, 3.4, tidy(s.text.title), 1.4, "#1f2937", "start") + (s.text.body || "").split("\n").map(function (x, k) { return word7(3, 6.4 + k * 1.6, x, 1, "#1f2937", "start"); }).join("") + s.pics.map(function (p) { return p.pic === "inkart" ? '<g transform="translate(' + p.x + " " + p.y + ')">' + strokes(get(p.ad, "ink")) + "</g>" : '<rect x="' + p.x + '" y="' + p.y + '" width="' + p.w + '" height="' + p.h + '" fill="#e2e8f0" stroke="#64748b" stroke-width="0.08"/>' + word7(p.x + p.w / 2, p.y + p.h / 2 + 0.4, tidy(p.text) || ppt().objName(p), 1); }).join("") + "</svg>";
      body.appendChild(v); svg = v.firstChild;
      function at(e) { var b = svg.getBoundingClientRect(); return [r2(Math.max(0, Math.min(33.8, (e.clientX - b.left) / b.width * 33.87))), r2(Math.max(0, Math.min(19, (e.clientY - b.top) / b.height * 19.05)))]; }
      svg.onpointerdown = function (e) { e.preventDefault(); now = [at(e)]; if (svg.setPointerCapture) { svg.setPointerCapture(e.pointerId); } svg.insertAdjacentHTML("beforeend", '<path class="ppx-now" fill="none" stroke="' + PENS[pen] + '" stroke-width="0.16"/>'); };
      svg.onpointermove = function (e) { if (!now) { return; } var q = at(e), l = now[now.length - 1]; if (Math.abs(q[0] - l[0]) + Math.abs(q[1] - l[1]) > 0.25 && now.length < 160) { now.push(q); svg.querySelector(".ppx-now").setAttribute("d", "M" + now.map(function (z) { return z.join(" "); }).join("L")); } };
      svg.onpointerup = svg.onpointercancel = function () { var l = now; now = null; if (l && l.length > 2) { put({ c: pen, h: cfg._hi, p: l }, "Your ink is on the slide."); } else { a.again(); } };
      if (t.length) { sel = a.field(body, "Circle around", a.select(t.map(function (x) { return [x[0], sayObj(s, x[0])]; }), cfg._ring || t[0][0])); sel.setAttribute("data-set", "ringat"); sel.onchange = function () { cfg._ring = sel.value; }; a.btn(a.row(body), "Draw a Circle", function () { var x = t.filter(function (z) { return z[0] === sel.value; })[0]; put({ c: pen, h: cfg._hi, p: ringOf(x[1], x[2], x[3], x[4]) }, "There is a circle around " + sel.value + "."); }, "ring"); }
      if (i >= 0) { a.control(body, "irp", get(s.pics[i].ad, "irp"), function (x) { a.obj(i, { irp: x }, "Ink Replay: " + (x ? "on" : "off") + "."); }); a.btn(a.row(body), "Erase All Ink on This Slide", function () { a.putSlides(a.st().slides.map(function (z, q) { return q === n ? ppt().withPics(z, z.pics.filter(function (p) { return p.pic !== "inkart"; })) : z; }), "The ink is gone."); }, "inkoff"); }
    }
  });
  old.showDrawn7 = M.showDrawn;
  M.showDrawn = function (root, s, was, over, calm, note) {   // Ink Replay
    old.showDrawn7(root, s, was, over, calm, note);
    if (over || !s) { return; }
    var i = s.pics.map(function (p) { return p.pic; }).indexOf("inkart"), els = Array.prototype.filter.call(root.children, function (x) { return x.classList.contains("ppt-pic"); }), wait = 0;
    if (i < 0 || !get(s.pics[i].ad, "irp")) { return; }
    if (calm) { note.textContent = "Ink Replay: your device asks for less movement, so the ink is here at once."; return; }
    Array.prototype.forEach.call(els[i].querySelectorAll("path"), function (p) { var n = p.getTotalLength(); if (!p.animate) { return; } p.style.strokeDasharray = n + " " + n; p.animate([{ strokeDashoffset: n }, { strokeDashoffset: 0 }], { duration: 1200, delay: wait, fill: "backwards" }); wait += 1300; });
  };
  M.checks.inked = function (c, st) {   // there is ink around or on the object "of" of slide "slide", in the colour "col"; "replay": Ink Replay is on
    var s = st.slides[c.slide - 1], p = s && s.pics.filter(function (q) { return q.pic === "inkart"; })[0], o = c.of && s.pics.filter(function (q) { return ppt().objName(q) === c.of; })[0];
    if (!p) { return "There is no ink on slide " + c.slide + " yet"; }
    if (o && (p.x > o.x + o.w * 0.6 || p.x + p.w < o.x + o.w * 0.4 || p.y > o.y + o.h || p.y + p.h < o.y)) { return "The ink is not on " + c.of; }
    if (c.col && !get(p.ad, "ink").some(function (k) { return k.c === c.col; })) { return "The ink is not " + c.col; }
    return c.replay && !get(p.ad, "irp") ? "Ink Replay is off" : "";
  };

  /* The Record window: nothing is recorded here. "rcd": {slide number from 0: {t: seconds, m: microphone, c: camera}} */
  set("deck", "rcd", "Recording", { free: true });
  function timeFor(s) { return Math.max(4, Math.round(count(s.ex.no || "") / 2.3)); }   // about 140 words in a minute
  pane("recorder", "Record", "Record: from the beginning", {
    on: "slide", hint: "This is a practice window. It does not use your microphone or your camera.",
    draw: function (a, body) {
      var st = a.st(), i = st.at, s = a.here(), cfg = a.kit.cfg, all = copy(get(a.deck(), "rcd") || {}), r = all[i], v = a.elx("div", "ppa-wide ppx-rec"), row, sum;
      if (cfg._mic === undefined) { cfg._mic = false; cfg._cam = false; }
      v.innerHTML = '<p class="ppx-tele"><strong>Teleprompter</strong><br>' + (esc(tidy(s.ex.no || "")) || "This slide has no notes.") + "</p><p>Slide " + (i + 1) + " of " + st.slides.length + ": " + (r ? "\u25CF recorded, " + r.t + " seconds, " + (r.m ? "with your voice" : "<strong>no voice!</strong>") + (r.c ? ", with your camera" : "") : "not recorded yet") + "</p>";
      body.appendChild(v);
      [["_mic", "Microphone"], ["_cam", "Camera"]].forEach(function (x) { var c = a.input("checkbox", cfg[x[0]]), l = a.elx("label", "ppa-tick"); c.setAttribute("data-set", "rec" + x[0]); c.onchange = function () { cfg[x[0]] = c.checked; }; l.appendChild(c); l.appendChild(a.elx("span", null, x[1] + " on")); body.appendChild(l); });
      function put(k, val, w) { if (val) { all[k] = val; } else { delete all[k]; } a.putDeck({ rcd: Object.keys(all).length ? all : null }, w); }
      row = a.row(body);
      a.btn(row, r ? "Record Again" : "Record This Slide", function () { put(i, { t: timeFor(s), m: !!cfg._mic, c: !!cfg._cam }, "Slide " + (i + 1) + " is recorded" + (cfg._mic ? "." : ", but the microphone was off.")); }, "recgo");
      if (r) { a.btn(row, "Clear This Slide", function () { put(i, null, "The recording of slide " + (i + 1) + " is gone."); }, "recclear"); }
      if (i < st.slides.length - 1) { a.btn(row, "Next Slide", function () { a.kit.goTo(i + 1); a.again(); }, "recnext"); }
      sum = Object.keys(all).reduce(function (n, k) { return n + all[k].t; }, 0); body.appendChild(a.elx("p", "ppa-hint", "Length of the whole recording: " + sum + " seconds."));
    }
  });
  M.checks.recorded = function (c, st) {   // "slides": these are recorded, with voice; "cam": true or false for the camera; "none": these are not recorded
    var r = get(deckAd(st), "rcd") || {}, bad = "";
    c.slides.some(function (n) { var x = r[n - 1]; bad = !x ? "Slide " + n + " is not recorded yet" : !x.m ? "Slide " + n + " has no voice. The microphone was off" : "cam" in c && x.c !== c.cam ? "Slide " + n + (x.c ? " has the camera" : " does not have the camera") : ""; return !!bad; });
    return bad;
  };
  VIEW.film = function (v) {   // how big the exported video is. The field q has the quality
    var q = { "Ultra HD (4K)": [2160, 380], "Full HD (1080p)": [1080, 95], "HD (720p)": [720, 48], "Standard (480p)": [480, 22] }[v.q];
    return q ? "<p>A video of 5 minutes is about <strong>" + q[1] + " MB</strong> (our guess for these slides). " + (q[0] < 700 ? "Small text is hard to read." : q[0] > 2000 ? "It needs a long time, and most screens cannot show the difference." : "Text is sharp.") + "</p>" : "<p>Choose a quality to see the size of the file.</p>";
  };
  STEPS.push(function (l) {
    var m;
    if ((m = /^\[Insert Cameo, slide (\d+)\]$/.exec(l))) { return here(m[1], function (s) { return putOwn(s, "cameo", { x: 25, y: 10.2, w: 8, h: 8 }); }); }
    if (l === "[Insert Cameo on all slides]") { return function (slides) { return slides.map(function (s) { return putOwn(s, "cameo", { x: 25, y: 10.2, w: 8, h: 8 }); }); }; }
    if ((m = /^\[Place Camera, slide (\d+): ([\d.]+), ([\d.]+), ([\d.]+) x ([\d.]+) cm\]$/.exec(l))) { return here(m[1], function (s) { var i = named(s, "Camera"); return ppt().withPics(s, s.pics.map(function (p, k) { return k === i ? ppt().picWith(p, { x: Number(m[2]), y: Number(m[3]), w: Number(m[4]), h: Number(m[5]) }) : p; })); }); }
    if ((m = /^\[Draw a circle around (.+), slide (\d+): (\w+)\]$/.exec(l))) { return here(m[2], function (s) { var p = s.pics[named(s, m[1])]; return addInk(s, { c: m[3].toLowerCase(), p: ringOf(p.x, p.y, p.w, p.h) }); }); }
    if ((m = /^\[Erase all ink, slide (\d+)\]$/.exec(l))) { return here(m[1], function (s) { return ppt().withPics(s, s.pics.filter(function (p) { return p.pic !== "inkart"; })); }); }
    return null;
  });
  DIDS.push(function (l) {
    var m = /^\[Caption (\d+): (.+)\]$/.exec(l), r = /^\[Record slides? ([\d, ]+)(, with camera)?\]$/.exec(l);
    if (m) { return function (slides, did, ad) { var x = copy((did.ad || {}).cpx || (ad || {}).cpx || {}); x[m[1] - 1] = m[2]; return didAd(did, { cpx: x }); }; }
    return r && function (slides, did, ad) { var x = copy((did.ad || {}).rcd || (ad || {}).rcd || {}); r[1].split(", ").forEach(function (n) { x[n - 1] = { t: timeFor(slides[n - 1]), m: true, c: !!r[2] }; }); return didAd(did, { rcd: x }); };
  });

  /* ---------- 8. Designer and Copilot. Every idea and every answer is written by us: nothing goes to an AI ---------- */
  set("deck", "dgi", "Design ideas", { free: true });   // {slide number from 0: [[name, slide], ...]}
  set("deck", "dgc", "Chosen ideas", { free: true });   // {slide number: name}
  function useIdea(slides, i, slide) { return slides.map(function (s, k) { return k === i ? fromVersion([slide])[0] : s; }); }
  pane("designer", "Designer", "Designer: ideas for this slide", {
    on: "slide", hint: "These ideas are ready examples from this course. The real Designer makes new ones each time.",
    draw: function (a, body) {
      var i = a.st().at, l = (get(a.deck(), "dgi") || {})[i], c = copy(get(a.deck(), "dgc") || {}), box = a.elx("div", "ppa-wide ppx-two");
      if (!l) { body.appendChild(a.elx("p", "ppa-hint", "There are no ideas for this slide.")); return; }
      function pick(name, slides, w) { if (name) { c[i] = name; } else { delete c[i]; } a.kit.did({ ad: Object.assign({}, (a.st().did || {}).ad, { dgc: Object.keys(c).length ? c : null }) }); a.putSlides(slides, w); }
      l.forEach(function (x, k) {
        var d = a.elx("div", "ppx-side" + (c[i] === x[0] ? " is-on" : "")), z = fromVersion([x[1]])[0], b;
        d.innerHTML = '<div class="ppt-slide ppx-mini' + ppt().skinClass(z.skin) + '" aria-hidden="true">' + ppt().slideHtml(z, false, i + 1) + "</div>";
        b = a.btn(d, x[0], function () { pick(x[0], useIdea(a.st().slides, i, x[1]), "Slide " + (i + 1) + " has the " + x[0] + " now."); }, "dg" + k); b.setAttribute("aria-pressed", String(c[i] === x[0])); box.appendChild(d);
      });
      body.appendChild(box);
      a.btn(a.row(body), "No Thanks", function () { pick("none", a.st().slides, "You keep your own slide."); }, "dgno");
    }
  });
  M.checks.idea = function (c, st) { var v = (get(deckAd(st), "dgc") || {})[c.slide - 1]; return !v ? "You have not chosen an idea for slide " + c.slide + " yet" : c.is.indexOf(v) < 0 ? "Slide " + c.slide + ": " + (v === "none" ? "you kept the old slide" : v) + ". " + (c.why || "Another choice is better") : ""; };

  /* A request to Copilot: "aia": {"need": {part: [words, one of them is enough]}, "say": {part: what is missing}, "weak": [slides], "good": [slides]} */
  set("deck", "aia", "Ready answers", { free: true });
  set("deck", "aiq", "Request", { text: 400 });
  function askGaps(d, q) { return Object.keys(d.need).filter(function (k) { return !d.need[k].some(function (w) { return new RegExp(w, "i").test(q || ""); }); }); }
  pane("copilot", "Copilot", "Copilot: describe the presentation", {
    on: "deck", hint: "Nothing that you write here goes to an AI. The answers are ready examples from this course. Do not write private things.",
    draw: function (a, body) {
      var ad = a.deck(), d = get(ad, "aia"), q = get(ad, "aiq") || "", t = a.elx("textarea"), gaps = d && q ? askGaps(d, q) : [], ul;
      if (!d) { return; }
      t.rows = 4; t.maxLength = 400; t.value = a.kit.cfg._aiq === undefined ? q : a.kit.cfg._aiq; t.oninput = function () { a.kit.cfg._aiq = t.value; };
      a.field(body, "Your request", t); t.setAttribute("data-set", "aiq"); t.parentNode.classList.add("ppa-wide");
      a.btn(a.row(body), "Send", function () { var v = tidy(t.value), g; if (count(v) < 3) { a.say("Write your request first.", true); return; } g = askGaps(d, v); a.kit.did({ ad: Object.assign({}, (a.st().did || {}).ad, { aiq: v }) }); a.putSlides(fromVersion(g.length ? d.weak : d.good), g.length ? "The answer is weak. Read why." : "Your request is clear. The answer fits."); }, "aisend");
      if (q && gaps.length) { body.appendChild(a.elx("p", "ppa-hint", "The slides are weak, because your request does not say:")); ul = a.elx("ul", "ppa-list ppa-wide"); gaps.forEach(function (k) { ul.appendChild(a.elx("li", null, d.say[k])); }); body.appendChild(ul); }
      if (q && !gaps.length) { body.appendChild(a.elx("p", "ppa-hint", "\u2713 Your request says everything. Now check the slides.")); }
    }
  });
  M.checks.asked = function (c, st) { var ad = deckAd(st), d = get(ad, "aia"), q = get(ad, "aiq"), g = q ? askGaps(d, q) : []; return !q ? "You have not sent a request yet" : g.length ? "Your request does not say " + d.say[g[0]] : ""; };

  /* The facts of the company: a list to compare with. "fct": {"t": title, "l": [lines]} */
  set("deck", "fct", "Facts", { free: true });
  pane("facts", "Our Facts", "What we know: from our own files", { on: "deck", draw: function (a, body) { var f = get(a.deck(), "fct"), ul = a.elx("ul", "ppa-list ppa-wide"); if (!f) { return; } body.appendChild(a.elx("p", "ppa-hint", f.t)); f.l.forEach(function (x) { ul.appendChild(a.elx("li", null, x)); }); body.appendChild(ul); } });
  STEPS.push(function (l) {
    var m;
    if ((m = /^\[Designer, slide (\d+): (.+)\]$/.exec(l))) { return function (slides, ad) { return m[2] === "No Thanks" ? slides : useIdea(slides, m[1] - 1, get(ad, "dgi")[m[1] - 1].filter(function (x) { return x[0] === m[2]; })[0][1]); }; }
    if ((m = /^\[Ask Copilot: (.+)\]$/.exec(l))) { return function (slides, ad) { var d = get(ad, "aia"); return fromVersion(askGaps(d, m[1]).length ? d.weak : d.good); }; }
    if ((m = /^\[Correct slide (\d+), line (\d+): (.+)\]$/.exec(l))) { return here(m[1], function (s) { return setLine(s, "body", Number(m[2]), m[3]); }); }
    if ((m = /^\[Delete slide (\d+), line (\d+)\]$/.exec(l))) { return here(m[1], function (s) { return ppt().withText(s, "body", s.text.body.split("\n").filter(function (x, i) { return i !== m[2] - 1; }).join("\n")); }); }
    if ((m = /^\[Correct slide (\d+), title: (.+)\]$/.exec(l))) { return here(m[1], function (s) { return ppt().withText(s, "title", m[2]); }); }
    return null;
  });
  DIDS.push(function (l) {
    var m = /^\[Designer, slide (\d+): (.+)\]$/.exec(l), q = /^\[Ask Copilot: (.+)\]$/.exec(l);
    if (q) { return function (slides, did) { return didAd(did, { aiq: q[1] }); }; }
    return m && function (slides, did) { var c = copy((did.ad || {}).dgc || {}); c[m[1] - 1] = m[2] === "No Thanks" ? "none" : m[2]; return didAd(did, { dgc: c }); };
  });

  /* ---------- 9. The final check ---------- */
  set("object", "vtt", "Captions", { fits: function (p) { return p.pic === "roastvideo"; }, tick: true });
  set("deck", "vtx", "Caption file", { free: true });
  var LEVEL = [["Errors", "Some people cannot use this at all."], ["Warnings", "This is hard for many people."], ["Tips", "It works, but it can be better."]];
  var WHERE = { "Missing alt text": 0, "Missing slide title": 0, "No header row": 0, "No captions": 1, "Hard to read": 1, "Check reading order": 1, "Same title on two slides": 2 };
  var REPAIR = { "Missing alt text": "Describe the picture in Alt Text, or mark it as decorative.", "Missing slide title": "Write a title.", "No header row": "Turn on Header Row.", "No captions": "Insert a caption file.", "Hard to read": "Choose a darker or a lighter colour.", "Check reading order": "Open Reading Order, and move the objects.", "Same title on two slides": "Give each slide its own title." };
  function accessOf(slides) {   // the checker of PowerPoint Basic, and three more rules: [{kind, slide, what, pic}]
    var l = ppt().issuesOf(slides).slice(), P = ppt().PAINTS;
    slides.forEach(function (s, i) {
      s.pics.forEach(function (p, k) {
        var ink, back;
        if (p.table && !p.hr) { l.push({ kind: "No header row", slide: i, what: ppt().objName(p) + ", slide " + (i + 1), pic: k }); }
        if (p.pic === "roastvideo" && !get(p.ad, "vtt")) { l.push({ kind: "No captions", slide: i, what: ppt().objName(p) + ", slide " + (i + 1), pic: k }); }
        if (p.shape && !M.isLine(p) && tidy(p.text) && (p.fill || p.shape === "text")) { ink = p.tc ? P[p.tc][1] : p.shape === "text" ? "#111111" : "#ffffff"; back = p.fill ? P[p.fill][1] : "#ffffff"; if (ratio(ink, back) < 4.5) { l.push({ kind: "Hard to read", slide: i, what: ppt().objName(p) + ", slide " + (i + 1) + ": " + ratio(ink, back) + " : 1", pic: k }); } }
      });
    });
    return l.sort(function (a, b) { return WHERE[a.kind] - WHERE[b.kind] || a.slide - b.slide; });
  }
  pane("a11y", "Accessibility", "Review > Check Accessibility", {
    on: "deck", hint: "The list changes while you repair things. Click a line to go there.",
    draw: function (a, body) {
      var l = accessOf(a.st().slides);
      if (!l.length) { body.appendChild(a.elx("p", "ppa-hint", "\u2713 No problems found. Now read the slides once yourself.")); return; }
      LEVEL.forEach(function (v, n) {
        var mine = l.filter(function (x) { return WHERE[x.kind] === n; }), box = a.elx("div", "ppa-wide ppx-level ppx-level-" + n), h;
        if (!mine.length) { return; }
        h = a.elx("p", null); h.innerHTML = "<strong>" + v[0] + " (" + mine.length + ")</strong> " + v[1]; box.appendChild(h); body.appendChild(box);
        mine.forEach(function (x, k) { var b = a.btn(box, x.kind + ": " + x.what, function () { a.kit.goTo(x.slide); a.say(REPAIR[x.kind]); a.again(); }, "ac" + n + "-" + k); b.classList.add("ppx-find"); });
      });
    }
  });
  M.checks.a11y = function (c, st) {
    var l = accessOf(st.slides).filter(function (x) { return (!c.only || c.only.indexOf(x.kind) >= 0) && (!c.not || c.not.indexOf(x.kind) < 0); });
    return l.length ? l[0].kind + ": " + l[0].what + (l.length > 1 ? ". There " + (l.length === 2 ? "is 1 more problem" : "are " + (l.length - 1) + " more problems") : "") : "";
  };

  /* A caption file (WebVTT): WEBVTT, an empty line, then blocks of a time line and words */
  function readVtt(t) {   // {l: [[start, end, words]], bad: what is wrong, n: the line}
    var r = String(t || "").replace(/\s+$/, "").split("\n").map(function (x) { return x.replace(/\s+$/, ""); }), l = [], i = 1, m, w, last = 0, T = /^(?:(\d+):)?([0-5]\d):([0-5]\d)\.(\d{3})$/;
    function sec(x) { var q = T.exec(x); return q ? (q[1] || 0) * 3600 + q[2] * 60 + Number(q[3]) + q[4] / 1000 : null; }
    function bad(n, x) { return { l: l, bad: x, n: n }; }
    if (r[0] !== "WEBVTT") { return bad(1, "The first line must be WEBVTT, in capital letters"); }
    if (r.length > 1 && r[1]) { return bad(2, "After WEBVTT, there must be an empty line"); }
    while (i < r.length) {
      if (!r[i]) { i++; continue; }
      if (/^\d+$/.test(r[i]) && r[i + 1]) { i++; }
      m = r[i].split("-->");
      if (m.length !== 2) { return bad(i + 1, "Here a line with two times and the arrow --> must stand. Is there an empty line before each new caption?"); }
      m = m.map(function (x) { return sec(x.trim()); });
      if (m[0] === null || m[1] === null) { return bad(i + 1, "A time looks like this: 00:04.000 (minutes, colon, seconds, point, three numbers)"); }
      if (m[1] <= m[0]) { return bad(i + 1, "The end must be later than the start"); }
      if (m[0] < last - 0.001) { return bad(i + 1, "This caption starts before the last one ends"); }
      last = m[1]; w = []; i++;
      while (i < r.length && r[i]) { w.push(r[i]); i++; }
      if (!w.length) { return bad(i, "There are no words under this time"); }
      l.push([m[0], m[1], w.join(" ")]);
    }
    return l.length ? { l: l, bad: "" } : bad(2, "There are no captions in the file yet");
  }
  pane("vttfile", "Caption File", "Notepad: captions.vtt", {
    on: "deck", hint: "A caption file is only text. Each caption has a time and some words, with an empty line before it.",
    draw: function (a, body) {
      var t = a.elx("textarea", "ppx-ask ppx-vtt"), now = get(a.deck(), "vtx") || "", r = readVtt(now), row, ul;
      t.rows = 11; t.maxLength = 1500; t.value = now; t.spellcheck = false; t.setAttribute("data-set", "vtx");
      a.field(body, "captions.vtt", t); t.parentNode.classList.add("ppa-wide");
      row = a.row(body);
      t.onblur = function () { setTimeout(function () { if (t.isConnected && !row.contains(document.activeElement)) { keep(); } }, 0); };
      function keep() { if (t.value !== (get(a.deck(), "vtx") || "")) { a.kit.did({ ad: Object.assign({}, (a.st().did || {}).ad, { vtx: t.value }) }); } }
      a.btn(row, "Save and Test", function () { var x = readVtt(t.value); a.putDeck({ vtx: t.value }, x.bad ? "The file has a mistake." : "The file is right. It has " + x.l.length + " captions."); }, "vttgo");
      if (r.bad) { ul = a.elx("p", "ppa-wide ppx-vbad", "Line " + r.n + ". " + r.bad + "."); ul.setAttribute("role", "alert"); body.appendChild(ul); }
      else { ul = a.elx("ul", "ppa-list ppa-wide"); r.l.forEach(function (x) { ul.appendChild(a.elx("li", null, x[0] + " to " + x[1] + " seconds: " + x[2])); }); body.appendChild(ul); }
    }
  });
  pane("vttin", "Insert Captions", "Playback > Insert Captions", {
    on: "object", fits: function (p) { return p.pic === "roastvideo"; }, none: "There is no video on this slide.", hint: "Choose the file captions.vtt. It comes with the video from now on.",
    draw: function (a, body, i) {
      var p = a.here().pics[i], r = readVtt(get(a.deck(), "vtx")), on = p && get(p.ad, "vtt");
      if (!p || p.pic !== "roastvideo") { return; }
      a.btn(a.row(body), on ? "Remove Captions" : "Insert captions.vtt", function () { if (!on && r.bad) { a.say("The file does not work yet. Line " + r.n + ": " + r.bad + ".", true); return; } a.obj(i, { vtt: !on }, on ? "The video has no captions now." : "The video has captions now."); }, "vttput");
      if (on) { var u = a.elx("ul", "ppa-list ppa-wide"); r.l.forEach(function (x) { u.appendChild(a.elx("li", null, "At " + x[0] + " s: " + x[2])); }); body.appendChild(u); }
    }
  });
  M.checks.vttok = function (c, st) { var r = readVtt(get(deckAd(st), "vtx")), w; if (r.bad) { return "Line " + r.n + " of the caption file: " + r.bad; } w = (c.has || []).filter(function (x) { return !r.l.some(function (y) { return has(y[2], x); }); })[0]; return c.n && r.l.length !== c.n ? "The caption file has " + r.l.length + " captions. It should have " + c.n : w ? "No caption has the words \u201c" + w + "\u201d" : ""; };

  /* How big is the file? The numbers are examples: a picture gets smaller with the square of its quality */
  var PPI = { 330: "High fidelity (330 ppi)", 220: "Print (220 ppi)", 150: "Web (150 ppi)", 96: "E-mail (96 ppi)" }, FILM = { fhd: ["Full HD (1080p)", 0.45], hd: ["HD (720p)", 0.22], sd: ["Standard (480p)", 0.09] };
  set("deck", "mb", "Big things", { free: true });
  set("deck", "cpp", "Quality of pictures", { v: PPI });
  set("deck", "cpc", "Delete cropped areas of pictures", { tick: true });
  set("deck", "cpm", "Compress Media", { v: { fhd: FILM.fhd[0], hd: FILM.hd[0], sd: FILM.sd[0] } });
  function weights(ad) { return (get(ad, "mb") || []).map(function (x) { var k = 1, q = Number(get(ad, "cpp")), f = get(ad, "cpm"); if (x[1] === "pic") { if (get(ad, "cpc")) { k *= 1 - (x[3] || 0); } if (q) { k *= Math.pow(q / 330, 2); } } if (x[1] === "video" && f) { k *= FILM[f][1]; } return [x[0], Math.max(0.1, Math.round(x[2] * k * 10) / 10), x[2], x[1]]; }); }
  function total(ad) { return Math.round(weights(ad).reduce(function (n, x) { return n + x[1]; }, 0) * 10) / 10; }
  pane("squeeze", "File Size", "File > Info: how big is this file?", {
    on: "deck", hint: "Compress Pictures is on the tab Picture Format. Compress Media is in File > Info (Windows only). The sizes here are examples.",
    draw: function (a, body) {
      var ad = a.deck(), w = weights(ad), top = Math.max.apply(null, w.map(function (x) { return x[2]; })), v = a.elx("div", "ppa-wide ppx-bars");
      ["cpp", "cpc", "cpm"].forEach(function (k) { if (k === "cpm" ? w.some(function (x) { return x[3] === "video"; }) : w.some(function (x) { return x[3] === "pic"; })) { a.control(body, k, get(ad, k), function (z) { var c = {}; c[k] = z; a.putDeck(c, "The file has " + total(Object.assign({}, ad, c)) + " MB now."); }); } });
      v.innerHTML = w.map(function (x) { return "<p><span>" + esc(x[0]) + '</span><b style="width:' + Math.max(1, Math.round(x[1] / top * 55)) + '%"></b><em>' + x[1] + " MB</em></p>"; }).join("") + "<p><strong>Together: " + total(ad) + " MB</strong></p>";
      body.appendChild(v);
    }
  });
  M.checks.small = function (c, st) { var ad = deckAd(st), n = total(ad), q = Number(get(ad, "cpp")) || 330; return n > c.max ? "The file still has " + n + " MB. It should have " + c.max + " MB or less" : c.ppi && q < c.ppi ? "The pictures have only " + q + " ppi. That is too weak here: " + c.ppi + " ppi is the smallest" : c.film && (get(ad, "cpm") || "fhd") !== c.film ? "The video should be " + FILM[c.film][0] : ""; };

  /* Slide Size: a drawing of the slide in the new size. The slides in the editor stay wide */
  var PAGE = { wide: ["Widescreen (16:9)", 33.87, 19.05], std: ["Standard (4:3)", 25.4, 19.05], a4: ["A4 Paper", 27.52, 19.05], poster: ["Custom: poster 60 x 90 cm", 60, 90], square: ["Custom: square 20 x 20 cm", 20, 20] };
  set("deck", "ssz", "Slide Size", { v: { wide: PAGE.wide[0], std: PAGE.std[0], a4: PAGE.a4[0], poster: PAGE.poster[0], square: PAGE.square[0] }, d: "wide" });
  set("deck", "ssf", "Old objects", { v: { max: "Maximize", fit: "Ensure Fit" }, d: "fit" });
  pane("slidesize", "Slide Size", "Design > Slide Size", {
    on: "deck", keys: ["ssz", "ssf"], hint: "Under the choices, you see the open slide in the new size. The slides in the editor stay as they are.",
    draw: function (a, body) {
      var ad = a.deck(), z = PAGE[get(ad, "ssz")], s = a.here(), fit = get(ad, "ssf") !== "max", k = z[1] === 33.87 ? 1 : fit ? Math.min(z[1] / 33.87, z[2] / 19.05) : Math.max(z[1] / 33.87, z[2] / 19.05), dx = (z[1] - 33.87 * k) / 2, dy = (z[2] - 19.05 * k) / 2, v = a.elx("div", "ppa-wide ppx-size");
      v.innerHTML = '<svg viewBox="0 0 ' + z[1] + " " + z[2] + '" role="img" aria-label="' + esc("The slide as " + z[0]) + '"><rect width="100%" height="100%" fill="#ffffff"/><g transform="translate(' + r2(dx) + " " + r2(dy) + ") scale(" + r2(k) + ')">' + word7(2.4, 3.4, tidy(s.text.title), 1.5, "#1f2937", "start") + (s.text.body || "").split("\n").map(function (t, i) { return t ? word7(2.6, 6.6 + i * 1.7, "\u2022 " + t, 1, "#1f2937", "start") : ""; }).join("") + s.pics.map(function (p) { return '<rect x="' + p.x + '" y="' + p.y + '" width="' + p.w + '" height="' + p.h + '" fill="' + (p.shape ? hexOf(p.fill || "white") : "#94a3b8") + '" stroke="#334155" stroke-width="0.1"/>' + word7(p.x + p.w / 2, p.y + p.h / 2 + 0.35, tidy(p.text) || ppt().objName(p), 1, p.shape && p.fill ? "#ffffff" : "#111827"); }).join("") + "</g></svg>";
      body.appendChild(v);
    }
  });
  A.own("greenbus", "Bus", 14, 7, function () { return svgBox('<rect width="140" height="70" fill="#dbeafe"/><rect y="56" width="140" height="14" fill="#64748b"/><rect x="12" y="14" width="112" height="40" rx="6" fill="#15803d" stroke="#14532d" stroke-width="1.5"/>' + [20, 40, 60, 80].map(function (x) { return '<rect x="' + x + '" y="20" width="16" height="14" fill="#f0f9ff" stroke="#14532d"/>'; }).join("") + '<rect x="102" y="20" width="18" height="30" fill="#f0f9ff" stroke="#14532d"/><circle cx="34" cy="55" r="7" fill="#111827"/><circle cx="34" cy="55" r="3" fill="#cbd5e1"/><circle cx="96" cy="55" r="7" fill="#111827"/><circle cx="96" cy="55" r="3" fill="#cbd5e1"/><path d="M62 37l-7 8h6l-3 7 9-9h-6l4-6z" fill="#facc15"/>', 140, 70); });
  STEPS.push(function (l) { var m = /^\[Words of (.+), slide (\d+): (.+)\]$/.exec(l); return m && here(m[2], function (s) { var i = named(s, m[1]); return ppt().withPics(s, s.pics.map(function (p, k) { return k === i ? ppt().picWith(p, { text: m[3] }) : p; })); }); });
  STEPS.push(function (l) { var m = /^\[Black words in (.+), slide (\d+)\]$/.exec(l); return m && here(m[2], function (s) { var i = named(s, m[1]); return ppt().withPics(s, s.pics.map(function (p, k) { return k === i ? ppt().picWith(p, { tc: "black" }) : p; })); }); });
  STEPS.push(function (l) { var m = /^\[Read (.+) last, slide (\d+)\]$/.exec(l); return m && here(m[2], function (s) { var i = named(s, m[1]); return ppt().withPics(s, s.pics.filter(function (p, k) { return k !== i; }).concat([s.pics[i]])); }); });
  STEPS.push(function (l) { var m = /^\[Header Row on, slide (\d+)\]$/.exec(l); return m && here(m[1], function (s) { return ppt().withPics(s, s.pics.map(function (p) { return p.table ? ppt().picWith(p, { hr: true }) : p; })); }); });
  DIDS.push(function (l) { var m = /^\[Caption file: ([\s\S]+)\]$/.exec(l); return m && function (slides, did) { return didAd(did, { vtx: m[1].split(" \u00a6 ").map(function (x) { return x === "-" ? "" : x; }).join("\n") }); }; });

  M.exp = { STEPS: STEPS, DIDS: DIDS, VIEW: VIEW, didAd: didAd, deckAd: deckAd, esc: esc, tidy: tidy, low: low, count: count, has: has, copy: copy, ppt: ppt, svgBox: svgBox, piece: piece, rule: rule, ratio: ratio, eachLook: eachLook, flat: flat, lineOf: lineOf, photoArt: photoArt, ICONS: ICONS, PHOTO: PHOTO, putOwn: putOwn, named: named, here: here, INKS: INKS, hexOf: hexOf, r2: r2, human: human };
  if (NODE) { module.exports = M; }
}());
