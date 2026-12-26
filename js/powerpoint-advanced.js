/* PowerPoint Advanced (powerpoint-advanced/ pages): the parts of the slide editor that only this course needs.
   Load order: js/word-course.js, js/powerpoint-igcse.js, this file, js/powerpoint-course.js, js/py-course.js. It adds to window.PowerPointMore, so the other PowerPoint courses do not notice it.

   How it works: every new tool is a setting with a name and choices (SET). A setting belongs to an object, a slide or the presentation ("deck"), and it is kept as {key: value} in "ad":
     object: p.ad, slide: s.ex.ad, presentation: st.did.ad (what the lesson starts with is "ad" in the deck).
   So saving, Undo (objects and slides), copying and Reset work as for everything else. The look comes from classes in css/powerpoint-advanced.css: ppa-<key>-<value>.
   A pane is a box with controls that opens from the ribbon: "adv": ["sections"] in a deck gives the panes to a lesson.
   In a lesson: {"layout": "title", ..., "ad": {"sec": "Start"}}, {"shape": "rect", ..., "ad": {"tr": 40}} and "deck": {"slides": ..., "ad": {...}, "adv": [...]}.
   Solution lines: "[Set Rectangle 1, slide 2: Transparency 40%; Shadow Outer]", "[Set slide 3: Section Animals]", "[Set presentation: ...]". A setting goes away with "Section none".
   Check "adv": {"key", "is" (a list: one of them), "slide", "of"}: a setting has this value. "is": null: it is not set. "slides": on all these slides.

   1. Sections (Section 1): "sec" on a slide is the name of the section that starts there. Check "sections": "is": [["Start", 1], ["Animals", 3]], the name and the first slide of each section.
   2. Layouts, masters and templates (Section 2). Presentation: "lays": [{"n": "Photo Left", "ph": [["Picture", "Left"], ["Text", "Right"]], "hb": true}] own layouts; "acc1", "txt2", "tcn" theme colours; "ms": [["Kids", "meadow"]] more slide masters;
      "hh", "hf", "hd", "hn" the handout master; "nz" the notes master; "sv": [["potx", "club"]] what was saved with another type. Slide: "lay" an own layout, "hb" Hide Background Graphics, "mst" another slide master.
      Lines: "[Insert Layout Photo Left: Picture Left, Text Right, Hide Background Graphics]", "[Layout Photo Left: Delete Text Right]" (also Insert, Rename, Hide Background Graphics on), "[Layout of slide 2: Photo Left (Picture Left, Text Right)]",
             "[Insert Slide Master Kids: Meadow]", "[Slide Master of slides 3 and 4: Kids (Meadow)]", "[Save as PowerPoint Template: club]".
      Checks: "ownlayout": "is" the name, "ph", "hb", "slides"; "masters": "is": [["Kids", "meadow"]], "slides": [3, 4], "of": "Kids"; "savedas": "t", "n".
   3. Shapes and pictures (Section 3). Object: "fk" kind of fill, "tr" Transparency, "sh" Shadow, "d3" 3-D effect; a picture: "br" and "ct" (percent), "rc" Recolor; the drawing "fishsvg" (an .svg file): "cv" Convert to Shape, "p1" and "p2" the colours of its parts.
      Presentation: "ds" the default shape, "gl" Gridlines, "gd" Guides, "sp": [["png", "Turtle 1", "turtle"]] objects that were saved as a picture.
      Lines: "[Format Painter, slide 1: from Rectangle 2 to Oval 3]", "[Set as Default Shape: Rectangle 2, slide 1]", "[Distribute on slide 1: Horizontally, Align to Slide]", "[Save as Picture, slide 1: Fish 1 as fish.png]". Checks: "spread" ("of", "way": h or v), "defshape" ("is"), "savedpic" ("t", "n").
   4. SmartArt and flowcharts (Section 4). Object {"pic": "smart", "ad": {"sk": "hier", "si": [["Boss", 0], ["Cook", 1]], "sc": colours, "ss": style}}. New shapes: diamond (Decision) and term (Terminator). A line or an arrow: "cn": {"a": [2, "b"], "b": [3, "t"]} is joined to shape 2 at the bottom and to shape 3 at the top, "cs" its type.
      Lines: "[Insert SmartArt, slide 2: Basic Process; Pick / Wash / Press]", "[Text Pane, slide 2: Boss / - Cook / - Waiter]", "[Convert to SmartArt, slide 2: Basic Cycle]", "[Convert SmartArt to text, slide 2]", "[Connect, slide 2: Rectangle 2 bottom to Decision 3 top, Elbow]", "[Change Arrow 5, slide 2: ... to ..., Straight]".
      Checks: "smart": "slide", "sk", "items": [["Boss", 0], ...] or ["Pick", ...], "sc", "ss", "none"; "joined": "links": [[of, of, type], ...], "max".
   5. Charts (Section 5), for a column chart: "s2" the second series is a line, "a2" it uses the secondary axis, "x2" the title of that axis, "gw" Gap Width, "ov" Series Overlap, "pf" and "pm" a picture in the columns, "hl" one column with another colour, "pb" and "cb" the colours of the plot area and the chart area, "gr" gridlines. Lines and checks: "[Set Chart 1, slide 2: ...]" and "adv".
   6. Data from other files (Section 6). The files of the lesson are in "ad" of the deck: "fl": {"prices.xlsx": [[cells]]}, "wf": ["plan.docx"], "op": {"old.pptx": [slides]}, "wo": {"plan.docx": [[words, heading level]]}, "pi": ["kite"]. Object {"pic": "sheet", "ad": {"xd": cells, "xf": file, "xm": "link", "xi": icon, "xu": "man"}}; a picture has "pl".
      Lines: "[Paste Special, slide 2: prices.xlsx as Worksheet Object]" (Table, Link; ", Icon"), "[Insert Object, slide 2: plan.docx, Icon]", "[Worksheet, slide 2: B3 = 12]", "[Update Links]", "[Change Source, slide 2: prices.xlsx]", "[Break Link, slide 2]", "[Insert kite.png, slide 2: Link to File]", "[Reuse Slides after slide 2: old.pptx, slides 1, 3; Keep source formatting]", "[Slides from Outline after slide 1: plan.docx]". Check "sheet".
   7. Animation (Section 7). Slide: "tl" the list of the Animation Pane (see part 7), "mo" Morph, "md" its duration, "me" Objects, Words or Characters. The show in js/powerpoint-course.js asks timeline(), tlWait(), tlBring() and showDrawn() for a slide with "tl" or Morph.
      Lines: "[Animation, slide 2: Add Oval 3 Fly In, With Previous, Delay 0.5, Duration 2, After animation Grey]", "[Animation, slide 2: Change 1 After Previous]", "[Animation, slide 2: Remove 2]", "[Animation, slide 2: Move 3 to 1]". Check "timeline": "is": [{"w": "Oval 3", "t": "fly", "s": "with"}].
   8. Video, voice and 3D (Section 8). A clip: "t1" and "t2" Trim, "f1" and "f2" Fade, "vo" Volume; a sound also "ac" Play Across Slides, "sa" Stop after slides, "lo" Loop. Presentation: "wv": {address: title} online videos, "wi": ["Mail"] windows of the practice screen. Slide: "na" seconds of voice.
      Objects "web", "screenrec", "bottle3" and "boat3" ("my" turn, "mx" tilt, "zo" zoom, "a3" animation). Lines: "[Online video, slide 2: https://...]", "[Screen Recording, slide 2: only Shop]" or "the whole screen without Mail, Bank" ("; no sound", "; no pointer"), "[Insert 3D Boat, slide 2]". Checks: "voice", "screenrec".
   9. Custom shows, Zoom and the pen (Section 9). Presentation: "cw": [{"n": "Kids", "s": [titles of slides]}], "pc" the pen colour, "iu" what was used in the show. Object: "cl" and "cr" a link to a custom show. Object {"pic": "zoom", "ad": {"zt": "section", "zn": name, "zr": true}}. Slides are found by their titles, so the titles must be different.
      Lines: "[New Custom Show Kids: Welcome / Penguins]" (also Edit), "[Copy Custom Show Kids: Teachers]", "[Remove Custom Show Kids]", "[Slide Zoom on slide 1: Penguins; Return to Zoom]", "[Section Zoom on slide 1: Animals]", "[Summary Zoom: Penguins / Tickets]", "[In the show: Pen, Erase, Black]". Checks: "customshow", "zoom", "inshow".
   10. Share, check and protect (Section 10). Slide: "cm": [{"a": "Mia", "t": "words", "r": [replies], "done": true}] comments. Presentation: "pt", "pa", "pk", "po" properties, "ps" practice passwords, "pw" and "pv" the passwords to open and to modify, "mf" Mark as Final, "ro" Always Open Read-Only. "types" in the deck: the file types of Save as Type.
      Lines: "[Comment, slide 2: words]", "[Reply to comment 1, slide 2: words]", "[Resolve comment 1, slide 2]" (also Delete), "[Document Inspector: Comments]" (also Presentation Notes, Document Properties and Author). Checks: "comment", "inspected": "of": ["comments", "props", "notes"]. */
(function () {
  "use strict";
  var ROOT = typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : {}, NODE = typeof module !== "undefined" && typeof require === "function";
  var M = ROOT.PowerPointMore || (NODE ? require("./powerpoint-igcse.js") : null), old = {}, SET = {}, PANES = {}, MARKS = [], TIDY = [], DRAW = [];
  function ppt() { return ROOT.PowerPointCourse || (NODE ? require("./powerpoint-course.js") : null); }
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function same(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

  /* ---------- Settings ---------- */
  /* SET[key] = {n: name, on: "object", "slide" or "deck", v: {value: words} or a list, or num: [min, max, step, unit], or tick: true, or text: longest, or free: true (anything), fits: function (object), d: the value it has when it is not set, look: false: no class} */
  function set(on, key, n, more) { if (SET[key]) { throw new Error("Two settings use the key " + key); } SET[key] = Object.assign({ n: n, on: on }, more); }
  function wordOf(key, v) {   // a value in words
    var d = SET[key];
    if (v === undefined || v === null || v === "") { return d.d !== undefined && d.d !== v ? wordOf(key, d.d) : "none"; }
    if (d.tell) { return d.tell(v); }
    return d.v ? d.v[v] || String(v) : d.num ? v + d.num[3] : d.tick ? v ? "on" : "off" : String(v);
  }
  function fromWord(key, w) {
    var d = SET[key], hit;
    if (w === "none") { return null; }
    if (d.read) { return d.read(w); }
    if (d.v) { hit = Object.keys(d.v).filter(function (k) { return d.v[k] === w; })[0]; if (hit === undefined) { throw new Error("No such choice: " + d.n + " " + w); } return hit; }
    return d.num ? parseFloat(w) : d.tick ? w === "on" : w;
  }
  function tidyOne(key, v) {   // null: it is not a value of this setting, or it is the usual one
    var d = SET[key];
    if (!d || v === null || v === undefined || v === "") { return null; }
    if (d.v) { v = String(v); if (!(v in d.v)) { return null; } } else if (d.num) { v = Number(v); if (!isFinite(v)) { return null; } v = Math.round(Math.max(d.num[0], Math.min(d.num[1], v)) * 100) / 100; } else if (d.tick) { v = v === true; } else if (d.text) { v = String(v).replace(/\s+/g, " ").trim().slice(0, d.text); }
    return v === "" || same(v, d.d === undefined ? d.tick ? false : null : d.d) ? null : v;
  }
  function tidyAll(ad, on) {   // -> {key: value} in one order, or null when nothing is set
    var o = {}, any = false;
    if (!ad || typeof ad !== "object") { return null; }
    Object.keys(SET).forEach(function (k) { var v = SET[k].on === on ? tidyOne(k, ad[k]) : null; if (v !== null) { o[k] = v; any = true; } });
    return any ? o : null;
  }
  function classes(ad) { return ad ? Object.keys(ad).filter(function (k) { return SET[k] && SET[k].look !== false && !SET[k].free && !SET[k].text; }).map(function (k) { return " ppa-" + k + "-" + String(ad[k]).replace(/[^\w-]/g, "_"); }).join("") : ""; }
  function get(ad, key) { return ad && ad[key] !== undefined && ad[key] !== null ? ad[key] : SET[key].d !== undefined ? SET[key].d : SET[key].tick ? false : null; }
  function deckAd(st) { return Object.assign({}, st.adv, (st.did || {}).ad); }
  function setObj(p, change) { return ppt().picWith(p, { ad: Object.assign({}, p.ad, change) }); }
  function setSlide(s, change) { return ppt().withExtra(s, { ad: Object.assign({}, s.ex.ad, change) }); }
  function changePic(s, i, change) { return ppt().withPics(s, s.pics.map(function (p, k) { return k === i ? setObj(p, change) : p; })); }

  /* ---------- What js/powerpoint-course.js asks for ---------- */
  ["keep", "keepChart", "extra", "linkedPic", "relink", "keepDid", "slideStep", "didStep"].forEach(function (k) { old[k] = M[k]; });
  function withAd(o, q) { var a = tidyAll(q.ad, "object"); if (a) { o.ad = a; } else { delete o.ad; } return o; }
  M.keep = function (o, q) { return withAd(old.keep(o, q), q); };
  M.keepChart = function (o, q) { return withAd(old.keepChart(o, q), q); };
  M.extra = function (p) { var x = old.extra(p), a = tidyAll(p.ad, "object"); return a ? Object.assign({}, x, { ad: a }) : x; };
  M.keepSlide = function (o, x) { var a = tidyAll(x.ad, "slide"); if (a) { o.ad = a; } };
  M.keepDid = function (o, x) { old.keepDid(o, x); if (x.ad && typeof x.ad === "object") { var a = {}; Object.keys(SET).forEach(function (k) { if (SET[k].on === "deck" && k in x.ad) { a[k] = tidyOne(k, x.ad[k]); } }); if (Object.keys(a).length) { o.ad = a; } } };   // null is kept: it was set in the lesson and the learner took it away
  M.linkedPic = function (h, p) {
    DRAW.forEach(function (f) { h = f(h, p) || h; });
    if (p.ad) { h = h.replace('class="ppt-pic', 'class="ppt-pic' + classes(p.ad)); }
    return old.linkedPic(h, p);
  };
  M.slideMark = function (s) { return MARKS.map(function (f) { return f(s) || ""; }).join("") + (s.ex.ad && classes(s.ex.ad) ? '<i hidden class="ppa-mark' + classes(s.ex.ad) + '"></i>' : ""); };   // css: .ppt-slide:has(.ppa-...)
  M.tidyPics = function (pics) { TIDY.forEach(function (f) { pics = f(pics) || pics; }); return pics; };
  M.relink = function (was, now) { var block = now._block; now = old.relink(was, now); return block ? now : keepSections(was, now); };   // _block: a whole section moved

  function split(l) { return l.split("; ").map(function (w) { var k = Object.keys(SET).filter(function (x) { return w.indexOf(SET[x].n + " ") === 0; }).sort(function (a, b) { return SET[b].n.length - SET[a].n.length; }); if (!k.length) { throw new Error("No such setting: " + w); } return [k, w]; }); }
  function changes(l, on) { var o = {}; split(l).forEach(function (x) { var k = x[0].filter(function (y) { return SET[y].on === on; })[0]; if (!k) { throw new Error("Not a setting here: " + x[1]); } o[k] = fromWord(k, x[1].slice(SET[k].n.length + 1)); }); return o; }
  var STEPS = [], DIDS = [];   // more solution lines: function (line) -> function (slides) or null
  M.slideStep = function (l) {
    var m = /^\[Set slide (\d+): (.+)\]$/.exec(l), o = !m && /^\[Set (.+?), slide (\d+): (.+)\]$/.exec(l), hit = null;
    if (m) { return function (slides) { return slides.map(function (s, i) { return i === m[1] - 1 ? setSlide(s, changes(m[2], "slide")) : s; }); }; }
    if (o) {
      return function (slides) {
        return slides.map(function (s, i) {
          if (i !== o[2] - 1) { return s; }
          var k = s.pics.map(function (p) { return ppt().objName(p); }).indexOf(o[1]);
          if (k < 0) { throw new Error("Something that is not on the slide: " + l); }
          return changePic(s, k, changes(o[3], "object"));
        });
      };
    }
    STEPS.some(function (f) { hit = f(l); return !!hit; });
    return hit || old.slideStep(l);
  };
  M.didStep = function (l) {
    var m = /^\[Set presentation: (.+)\]$/.exec(l), hit = null;
    if (m) { return function (slides, did) { return { ad: Object.assign({}, did.ad, changes(m[1], "deck")) }; }; }
    DIDS.some(function (f) { hit = f(l); return !!hit; });
    return hit || old.didStep(l);
  };

  M.checks.adv = function (c, st, t) {
    var list = c.key ? [[c.key, c.is]] : Object.keys(c.want).map(function (k) { return [k, c.want[k]]; });
    function bad(ad, who) {
      var out = "";
      list.some(function (x) {
        var d = SET[x[0]], v = get(ad, x[0]), want = [].concat(x[1] === null ? [null] : x[1]), ok = d.free ? same(v, x[1]) : want.some(function (w) { return d.text && w && v ? t.strict(v).toLowerCase() === t.strict(w).toLowerCase() : same(v, w) || String(v) === String(w); });
        if (!ok) { out = who + ": " + d.n + " is " + wordOf(x[0], v) + ". It should be " + want.map(function (w) { return wordOf(x[0], w); }).join(" or "); }
        return !ok;
      });
      return out;
    }
    var on = SET[list[0][0]].on, s = c.slide ? st.slides[c.slide - 1] : null, its, got = "";
    if (on === "deck") { return bad(deckAd(st), c.who || "In this presentation"); }
    if (on === "slide") { (c.slides || [c.slide]).some(function (n) { got = st.slides[n - 1] ? bad(st.slides[n - 1].ex.ad, "Slide " + n) : "There is no slide " + n; return !!got; }); return got; }
    its = c.of ? t.find(s, c.of).map(function (k) { return s.pics[k]; }) : s.pics;
    if (!its.length) { return "The object is not on slide " + c.slide + " yet"; }
    its.some(function (p) { var b = bad(p.ad, ppt().objName(p)); got = got || b; if (!b) { got = ""; } return !b; });
    return got;
  };

  /* ---------- Panes ---------- */
  /* PANES[name] = {label: on the ribbon, title: of the box, on: "object", "slide" or "deck", keys: [...], fits: function (object), hint, draw: function (kit, body): more than controls} */
  function pane(name, label, title, more) { PANES[name] = Object.assign({ label: label, title: title }, more); }
  M.advanced = function (kit) {   // kit: see buildDeck() in js/powerpoint-course.js
    var elx = kit.elx, on = "", pick = -1, B = {}, api = {};
    (kit.cfg.adv || []).forEach(function (name) {
      var p = PANES[name];
      B[name] = kit.ribbonButton("ppt-rb-adv ppt-rb-adv-" + name + " wd-rb-menu", p.label, "", p.title, function () { if (on === name && !kit.box.hidden) { close(); return; } pick = -1; open(name); });
      B[name].setAttribute("aria-expanded", "false");
    });
    function close() { on = ""; kit.closeText(); Object.keys(B).forEach(function (k) { B[k].setAttribute("aria-expanded", "false"); }); }
    function field(body, label, el) { var l = elx("label", "wd-field ppa-field"); l.appendChild(elx("span", null, label)); l.appendChild(el); body.appendChild(l); return el; }
    function select(list, now) { var s = elx("select"); list.forEach(function (x) { var o = elx("option", null, x[1]); o.value = x[0]; s.appendChild(o); }); s.value = now === null || now === undefined ? "" : String(now); return s; }
    function input(type, now, more) { var i = elx("input"); i.type = type; i.autocomplete = "off"; Object.assign(i, more); if (type === "checkbox") { i.checked = !!now; } else { i.value = now === null || now === undefined ? "" : now; } return i; }
    function control(body, key, now, put) {
      var d = SET[key], el;
      if (d.v) { el = field(body, d.n, select((d.d === undefined ? [["", "None"]] : []).concat(d.order ? d.order.map(function (k) { return [k, d.v[k]]; }) : Object.keys(d.v).map(function (k) { return [k, d.v[k]]; })), now)); el.onchange = function () { put(el.value || null); }; }
      else if (d.num) { el = field(body, d.n + (d.num[3].trim() ? " (" + d.num[3].trim() + ")" : ""), input("number", now, { min: d.num[0], max: d.num[1], step: d.num[2] })); el.onchange = function () { put(el.value === "" ? null : Number(el.value)); }; }
      else if (d.tick) { el = input("checkbox", now); var l = elx("label", "ppa-tick"); l.appendChild(el); l.appendChild(elx("span", null, d.n)); body.appendChild(l); el.onchange = function () { put(el.checked); }; }
      else { el = field(body, d.n, input("text", now, { maxLength: d.text || 60 })); el.onchange = function () { put(el.value); }; }
      el.setAttribute("data-set", key);
      return el;
    }
    function again() { var k = on; kit.after(function () { if (k) { open(k, true); } }); }
    function putSlides(list, words) { kit.setSlides(list); kit.say(words); again(); }
    function putDeck(change, words) { kit.did({ ad: Object.assign({}, (kit.st().did || {}).ad, change) }); kit.redraw(); kit.say(words); again(); }
    function open(name, stay) {
      var p = PANES[name], had = stay && kit.root.contains(document.activeElement) ? document.activeElement.getAttribute("data-set") : "", body, s;
      kit.openBox(p.title);
      Object.keys(B).forEach(function (k) { B[k].setAttribute("aria-expanded", String(k === name)); });
      on = name;
      body = elx("div", "ppa-pane");
      if (p.hint) { body.appendChild(elx("p", "ppa-hint", p.hint)); }
      kit.box.appendChild(body);
      s = kit.here();
      if (p.on === "object") {
        var its = s.pics.map(function (o, i) { return [i, ppt().objName(o)]; }).filter(function (x) { return !p.fits || p.fits(s.pics[x[0]]); }), now = s.pics.indexOf(kit.at());
        if (!its.length) { body.appendChild(elx("p", "ppa-hint", p.none || "There is nothing on this slide that you can change here.")); }
        else {
          if (its.some(function (x) { return x[0] === now; })) { pick = now; } else if (!its.some(function (x) { return x[0] === pick; })) { pick = its[0][0]; }
          var who = field(body, "Object", select(its, pick));
          who.setAttribute("data-set", "who");
          who.onchange = function () { kit.leave(); pick = Number(who.value); again(); };
          (p.keys || []).filter(function (k) { return !SET[k].fits || SET[k].fits(s.pics[pick]); }).forEach(function (k) {
            control(body, k, get(s.pics[pick].ad, k), function (v) { var c = {}; c[k] = v; api.obj(pick, c, SET[k].n + ": " + wordOf(k, tidyOne(k, v)) + "."); });
          });
        }
      } else {
        (p.keys || []).forEach(function (k) {
          var where = SET[k].on;
          control(body, k, get(where === "slide" ? s.ex.ad : deckAd(kit.full()), k), function (v) { var c = {}; c[k] = v; if (where === "slide") { api.slide(kit.st().at, c, SET[k].n + ": " + wordOf(k, tidyOne(k, v)) + "."); } else { putDeck(c, SET[k].n + ": " + wordOf(k, tidyOne(k, v)) + "."); } });
        });
      }
      if (p.draw) { p.draw(api, body, pick); }
      var row = elx("p", "wd-savebox-buttons");
      row.appendChild(kit.button("quiz-button pdf-secondary ppa-close", "Close", close));
      body.appendChild(row);
      if (stay) { var f = had && kit.box.querySelector('[data-set="' + had + '"]'); if (f) { f.focus({ preventScroll: true }); } } else { var first = kit.box.querySelector("select, input, textarea, button"); if (first && !kit.phone()) { first.focus({ preventScroll: true }); } }
    }
    api = {
      kit: kit, elx: elx, field: field, select: select, input: input, control: control, close: close, again: again, putSlides: putSlides, putDeck: putDeck, here: kit.here, st: kit.st, say: kit.say,
      deck: function () { return deckAd(kit.full()); }, get: get,
      btn: function (body, label, fn, key) { var b = kit.button("quiz-button pdf-secondary ppa-btn", label, fn); b.setAttribute("data-set", key || label); body.appendChild(b); return b; },
      row: function (body, cls) { var r = elx("div", "ppa-row" + (cls ? " " + cls : "")); body.appendChild(r); return r; },
      obj: function (i, change, words) { var n = kit.st().at; putSlides(kit.st().slides.map(function (s, k) { return k === n ? changePic(s, i, change) : s; }), words); },
      slide: function (i, change, words) { putSlides(kit.st().slides.map(function (s, k) { return k === i ? setSlide(s, change) : s; }), words); }
    };
    return { close: close, open: open };
  };

  /* ---------- 1. Sections ---------- */
  set("slide", "sec", "Section", { text: 40 });
  function sectionsOf(slides) {   // [{n: name, at: its first slide, end: the slide after its last one}]
    var l = [];
    slides.forEach(function (s, i) { var n = s.ex.ad && s.ex.ad.sec; if (n) { l.push({ n: n, at: i }); } });
    if (l.length && l[0].at) { l.unshift({ n: "Default Section", at: 0, auto: true }); }
    return l.map(function (x, i) { x.end = l[i + 1] ? l[i + 1].at : slides.length; return x; });
  }
  function keepSections(was, now) {   // the first slide of a section is deleted or moved away: the name stays with the next slide of the section
    if (!was.some(function (s) { return s.ex.ad && s.ex.ad.sec; }) || was === now) { return now; }
    var ids = now.map(function (s) { return s.id; });
    if (was.length === now.length && was.every(function (s, i) { return s.id === ids[i]; })) { return now; }
    sectionsOf(was).forEach(function (x) {
      if (x.auto || x.end - x.at < 2) { return; }
      var a = ids.indexOf(was[x.at].id), b = ids.indexOf(was[x.at + 1].id);
      if (b < 0 || a >= 0 && a === b - 1) { return; }
      if (a >= 0) { now = now.map(function (s, i) { return i === a ? setSlide(s, { sec: null }) : s; }); }
      now = now.map(function (s, i) { return i === b ? setSlide(s, { sec: x.n }) : s; });
      if (a >= 0 && a === b + 1) { return; }
    });
    return now;
  }
  M.secOf = function (s, i, slides) { var x = sectionsOf(slides).filter(function (y) { return y.at === i; })[0]; return x ? x.n : ""; };
  pane("sections", "Section", "Sections", {
    on: "slide", hint: "A section starts at the slide that is open, and goes on until the next section.",
    draw: function (a, body) {
      var st = a.st(), i = st.at, list = sectionsOf(st.slides), here = a.here().ex.ad && a.here().ex.ad.sec, name = a.field(body, here ? "New name for this section" : "Name of the new section", a.input("text", here || "", { maxLength: 40 })), row = a.row(body);
      name.setAttribute("data-set", "secname");
      function put(words) { if (!name.value.trim()) { a.say("Type a name first.", true); name.focus(); return; } a.slide(i, { sec: name.value }, words); }
      if (here) {
        a.btn(row, "Rename Section", function () { put("The section has a new name."); });
        a.btn(row, "Remove Section", function () { a.slide(i, { sec: null }, "The section is gone. Its slides stay."); });
      } else { a.btn(row, "Add Section", function () { put("A new section starts at slide " + (i + 1) + "."); }); }
      name.onkeydown = function (e) { if (e.key === "Enter") { e.preventDefault(); row.firstChild.click(); } };
      if (!list.length) { return; }
      var ul = a.elx("ol", "ppa-list");
      list.forEach(function (x, k) {
        var li = a.elx("li"), n = x.end - x.at;
        li.appendChild(a.elx("span", null, x.n + " (" + (n === 1 ? "slide " + (x.at + 1) : "slides " + (x.at + 1) + " to " + x.end) + ")"));
        [["Move Section Up", -1], ["Move Section Down", 1]].forEach(function (d) {
          var o = list[k + d[1]], b;
          if (!o || o.auto || x.auto) { return; }
          b = a.btn(li, d[1] < 0 ? "\u2191" : "\u2193", function () { var s = st.slides, f = d[1] < 0 ? o : x, g = d[1] < 0 ? x : o, l = s.slice(0, f.at).concat(s.slice(g.at, g.end), s.slice(f.at, f.end), s.slice(g.end)); l._block = true; a.putSlides(l, x.n + " has moved."); }, "sec" + d[1] + k);
          b.setAttribute("aria-label", d[0] + ": " + x.n);
        });
        ul.appendChild(li);
      });
      body.appendChild(ul);
    }
  });
  STEPS.push(function (l) {   // "[Move section Prices before Contact]"
    var m = /^\[Move section (.+) before (.+)\]$/.exec(l);
    return m && function (slides) {
      var x = sectionsOf(slides), a = x.filter(function (y) { return y.n === m[1]; })[0], b = x.filter(function (y) { return y.n === m[2]; })[0], block, rest;
      if (!a || !b) { throw new Error("No such section: " + l); }
      block = slides.slice(a.at, a.end);
      rest = slides.filter(function (s) { return block.indexOf(s) < 0; });
      rest.splice.apply(rest, [rest.indexOf(slides[b.at]), 0].concat(block));
      return rest;
    };
  });
  M.checks.sections = function (c, st) {
    var l = sectionsOf(st.slides), low = function (t) { return String(t).toLowerCase().replace(/\s+/g, " ").trim(); }, bad = "";
    if (!l.length) { return c.is.length ? "There are no sections yet" : ""; }
    c.is.some(function (x, i) {
      var y = l[i];
      bad = !y ? "There is no section called " + x[0] + " yet" : low(y.n) !== low(x[0]) ? "Section " + (i + 1) + " is called " + y.n + ". It should be " + x[0] : y.at + 1 !== x[1] ? "The section " + y.n + " starts at slide " + (y.at + 1) + ". It should start at slide " + x[1] : "";
      return !!bad;
    });
    return bad || (l.length > c.is.length ? "There is one section too many: " + l[c.is.length].n : "");
  };

  /* ---------- 2. Layouts, masters and templates ---------- */
  var KINDS = ["Text", "Picture", "Chart", "Table", "Content"], PLACES = ["Left", "Right", "Top", "Bottom", "Full"], ACC = { red: "Dark Red", orange: "Orange", green: "Green", purple: "Purple", blue: "Blue", pink: "Pink" };
  set("slide", "lay", "Custom Layout", { text: 40 });
  set("slide", "lt", "Text place", { v: { l: "Left", r: "Right", t: "Top", b: "Bottom", f: "Full", n: "No text" } });   // these two follow the layout
  set("slide", "lp", "Picture place", { v: { l: "Left", r: "Right", t: "Top", b: "Bottom", f: "Full" } });
  set("slide", "hb", "Hide Background Graphics", { tick: true });
  set("slide", "mst", "Slide Master", { text: 40 });
  set("deck", "lays", "Layouts", { free: true });
  set("deck", "tcn", "Name of the theme colours", { text: 30 });
  set("deck", "acc1", "Accent 1", { v: ACC });
  set("deck", "txt2", "Text 2 (titles)", { v: ACC });
  set("deck", "ms", "Slide masters", { free: true });
  set("deck", "hh", "Handout header", { text: 40 });
  set("deck", "hf", "Handout footer", { text: 40 });
  set("deck", "hd", "Date on handouts", { v: { on: "on", off: "off" }, d: "on" });
  set("deck", "hn", "Page number on handouts", { v: { on: "on", off: "off" }, d: "on" });
  set("deck", "nz", "Notes text size", { v: { 12: "12 pt", 16: "16 pt", 20: "20 pt" }, d: "12" });
  set("deck", "sv", "Saved files", { free: true });
  var TYPES = { potx: "PowerPoint Template (*.potx)", thmx: "Office Theme (*.thmx)", pptx: "PowerPoint Presentation (*.pptx)", ppsx: "PowerPoint Show (*.ppsx)", pdf: "PDF (*.pdf)", mp4: "MPEG-4 Video (*.mp4)", png: "PNG (*.png)", jpg: "JPEG (*.jpg)", rtf: "Outline/RTF (*.rtf)" };
  function typeName(t) { return TYPES[t].replace(/ \(.*/, ""); }
  var lastLook = "";
  M.deckLook = function (root, st, slideEl, s) {
    var a = deckAd(st), c = classes(tidyAll(a, "deck"));
    lastLook = c;
    if (root._ppa !== c) { root._ppa = c; root.className = root.className.replace(/ ppa-[\w-]+/g, "") + c; }
    slideEl.className = slideEl.className.replace(/ ppa-[\w-]+/g, "") + classes(s.ex.ad);
    var g = slideEl.querySelector(":scope > .ppa-ghost"), p = s.ex.ad && s.ex.ad.lp;
    if (g) { g.remove(); }
    if (p && !hasPicture(s)) { slideEl.insertAdjacentHTML("beforeend", ghost(p)); }
  };
  M.showLook = function () { return lastLook; };
  function hasPicture(s) { return s.pics.some(function (o) { return !!o.pic; }); }
  function ghost(p) { return '<span class="ppa-ghost is-' + p + '" aria-hidden="true">Picture</span>'; }
  MARKS.push(function (s) { return s.ex.ad && s.ex.ad.lp && !hasPicture(s) ? ghost(s.ex.ad.lp) : ""; });
  function layoutOf(st, n) { return (get(deckAd(st), "lays") || []).filter(function (l) { return l.n.toLowerCase() === String(n).toLowerCase(); })[0]; }
  function putLayout(s, l) {   // the slide gets this layout. l: null, back to its own one
    var t = l && l.ph.filter(function (p) { return p[0] !== "Picture"; })[0], p = l && l.ph.filter(function (x) { return x[0] === "Picture"; })[0];
    return setSlide(s, { lay: l ? l.n : null, lt: l ? t ? t[1].charAt(0).toLowerCase() : "n" : null, lp: p ? p[1].charAt(0).toLowerCase() : null, hb: l && l.hb ? true : l ? null : s.ex.ad && s.ex.ad.hb });
  }
  function follow(slides, lays, was, now) { return slides.map(function (s) { var n = s.ex.ad && s.ex.ad.lay, l; if (!n) { return s; } if (n === was) { n = now; } l = lays.filter(function (x) { return x.n === n; })[0]; return putLayout(s, l || null); }); }
  pane("layouts", "Layouts", "Slide Master: layouts", {
    on: "deck", hint: "Make a layout of your own. The boxes that you insert are placeholders.",
    draw: function (a, body) {
      var lays = JSON.parse(JSON.stringify(get(a.deck(), "lays") || [])), kit = a.kit, k = Math.max(0, Math.min(lays.length - 1, kit.cfg._lay || 0)), l = lays[k], row;
      function put(list, words, was, now) { kit.setSlides(follow(a.st().slides, list, was, now)); a.putDeck({ lays: list.length ? list : null }, words); }
      row = a.row(body);
      a.btn(row, "Insert Layout", function () { lays.push({ n: "Custom Layout" + (lays.length ? " " + (lays.length + 1) : ""), ph: [] }); kit.cfg._lay = lays.length - 1; put(lays, "A new layout, with a title and nothing else."); });
      if (!l) { return; }
      if (lays.length > 1) { var pick = a.field(body, "Layout", a.select(lays.map(function (x, i) { return [i, x.n]; }), k)); pick.setAttribute("data-set", "laypick"); pick.onchange = function () { kit.cfg._lay = Number(pick.value); a.again(); }; }
      var name = a.field(body, "Name of this layout", a.input("text", l.n, { maxLength: 40 }));
      name.setAttribute("data-set", "layname");
      name.onchange = function () { var was = l.n; if (!name.value.trim()) { return; } l.n = name.value.replace(/\s+/g, " ").trim(); put(lays, "The layout is called " + l.n + ".", was, l.n); };
      var kind = a.field(body, "Insert Placeholder", a.select(KINDS.map(function (x) { return [x, x]; }), "Text")), place = a.field(body, "Place", a.select(PLACES.map(function (x) { return [x, x]; }), "Left"));
      kind.setAttribute("data-set", "phkind"); place.setAttribute("data-set", "phplace");
      row = a.row(body);
      a.btn(row, "Insert Placeholder", function () { if (l.ph.some(function (p) { return p[1] === place.value; })) { a.say("There is a placeholder in that place already. Delete it first.", true); return; } l.ph.push([kind.value, place.value]); put(lays, kind.value + " placeholder: " + place.value + "."); });
      var tick = a.elx("label", "ppa-tick"), box = a.input("checkbox", l.hb);
      box.setAttribute("data-set", "layhb");
      tick.appendChild(box); tick.appendChild(a.elx("span", null, "Hide Background Graphics")); body.appendChild(tick);
      box.onchange = function () { l.hb = box.checked; if (!l.hb) { delete l.hb; } put(lays, "Hide Background Graphics is " + (l.hb ? "on" : "off") + " for this layout."); };
      var view = a.elx("div", "ppa-layview ppa-wide");
      view.innerHTML = '<span class="is-title">Title</span>' + l.ph.map(function (p) { return '<span class="is-' + p[1].toLowerCase() + '">' + p[0] + "</span>"; }).join("");
      view.setAttribute("aria-hidden", "true");
      body.appendChild(view);
      if (l.ph.length) {
        row = a.row(body);
        l.ph.forEach(function (p, i) { a.btn(row, "Delete " + p[0] + " (" + p[1] + ")", function () { l.ph.splice(i, 1); put(lays, "The placeholder is gone."); }, "phdel" + i); });
      }
      row = a.row(body);
      a.btn(row, "Use it on slide " + (a.st().at + 1), function () { var at = a.st().at; a.putSlides(a.st().slides.map(function (s, i) { return i === at ? putLayout(s, l) : s; }), "Slide " + (at + 1) + " has the layout " + l.n + "."); }, "layuse");
      if (a.here().ex.ad && a.here().ex.ad.lay) { a.btn(row, "Back to the usual layout", function () { var at = a.st().at; a.putSlides(a.st().slides.map(function (s, i) { return i === at ? setSlide(putLayout(s, null), { hb: null }) : s; }), "Slide " + (at + 1) + " has its usual layout."); }, "layback"); }
    }
  });
  pane("hidebg", "Hide Graphics", "Format Background", { on: "slide", hint: "This is for the slide that is open.", keys: ["hb"] });
  pane("colours", "Theme Colors", "Create New Theme Colors", { on: "deck", hint: "Every shape and title that follows the theme changes at once.", keys: ["tcn", "acc1", "txt2"] });
  function masterRows(st) { return [["1", "The first slide master"]].concat((get(deckAd(st), "ms") || []).map(function (m) { return [m[0], m[0] + " (" + ppt().THEMES[m[1]][0] + ")"]; })); }
  function onMaster(st, s, name) { var m = (get(deckAd(st), "ms") || []).filter(function (x) { return x[0].toLowerCase() === String(name).toLowerCase(); })[0], one = st.slides.filter(function (x) { return !(x.ex.ad && x.ex.ad.mst); })[0]; return ppt().withSkin(setSlide(s, { mst: m ? m[0] : null }), { th: m ? m[1] : one ? ppt().readSkin(one.skin).th : "plain", v: 1 }); }
  pane("masters", "Slide Masters", "Slide masters in this file", {
    on: "deck", hint: "One file can have more than one slide master. Then choose which slides follow which one.",
    draw: function (a, body) {
      var full = a.kit.full(), list = (get(a.deck(), "ms") || []).slice(), T = ppt().THEMES, name = a.field(body, "Name of the new master", a.input("text", "", { maxLength: 30 })), th = a.field(body, "Its theme", a.select(Object.keys(T).map(function (k) { return [k, T[k][0]]; }), "meadow")), row = a.row(body), at = a.st().at, now = a.here().ex.ad && a.here().ex.ad.mst;
      name.setAttribute("data-set", "msname"); th.setAttribute("data-set", "msth");
      a.btn(row, "Insert Slide Master", function () { var n = name.value.replace(/\s+/g, " ").trim(); if (!n) { a.say("Type a name first.", true); name.focus(); return; } if (list.some(function (m) { return m[0].toLowerCase() === n.toLowerCase(); })) { a.say("There is a master with that name already.", true); return; } a.putDeck({ ms: list.concat([[n, th.value]]) }, "The slide master " + n + " is in the file. No slide uses it yet."); });
      if (!list.length) { return; }
      var use = a.field(body, "Slide " + (at + 1) + " follows", a.select(masterRows(full), now || "1"));
      use.setAttribute("data-set", "msuse");
      use.onchange = function () { a.putSlides(a.st().slides.map(function (s, i) { return i === at ? onMaster(full, s, use.value) : s; }), "Slide " + (at + 1) + " follows " + (use.value === "1" ? "the first slide master" : use.value) + " now."); };
    }
  });
  function page(rows, cls) { return '<div class="ppa-page ' + (cls || "") + '" aria-hidden="true">' + rows + "</div>"; }
  pane("handout", "Handout Master", "Handout master", {
    on: "deck", hint: "These words are on every page of your handouts, not on the slides.", keys: ["hh", "hf", "hd", "hn"],
    draw: function (a, body) { var d = a.deck(), v = a.elx("div", "ppa-wide"); v.innerHTML = page('<span class="is-tl">' + esc(d.hh || "") + '</span><span class="is-tr">' + (get(d, "hd") === "on" ? "Today" : "") + '</span><i></i><i></i><i></i><span class="is-bl">' + esc(d.hf || "") + '</span><span class="is-br">' + (get(d, "hn") === "on" ? "1" : "") + "</span>"); body.appendChild(v); }
  });
  pane("notesmaster", "Notes Master", "Notes master", { on: "deck", hint: "This changes the text of every notes page when you print it.", keys: ["nz"] });
  pane("saveas", "Save as Type", "Save As", {
    on: "deck", draw: function (a, body) {
      var types = a.kit.cfg.types || ["pptx", "potx", "thmx"], t = a.field(body, "Save as type", a.select(types.map(function (k) { return [k, TYPES[k]]; }), a.kit.cfg._type || types[0])), n = a.field(body, "File name", a.input("text", a.kit.cfg._name || "", { maxLength: 60 })), where = a.elx("p", "ppa-hint"), row = a.row(body), list = (get(a.deck(), "sv") || []).slice();
      t.setAttribute("data-set", "svtype"); n.setAttribute("data-set", "svname");
      function say() { where.textContent = { potx: "Folder: Documents > Custom Office Templates", thmx: "Folder: Document Themes" }[t.value] || "Folder: Documents"; }
      t.onchange = function () { a.kit.cfg._type = t.value; say(); };
      n.oninput = function () { a.kit.cfg._name = n.value; };
      say();
      row.parentNode.insertBefore(where, row);
      a.btn(row, "Save", function () { var name = n.value.trim().replace(/\.[a-z0-9]{3,4}$/i, ""); if (!name) { a.say("Type a file name first.", true); n.focus(); return; } a.kit.cfg._name = ""; a.putDeck({ sv: list.filter(function (x) { return !(x[0] === t.value && x[1] === name); }).concat([[t.value, name]]) }, name + "." + t.value + " is saved."); }, "svsave");
      if (list.length) { var ul = a.elx("ul", "ppa-list"); list.forEach(function (x) { ul.appendChild(a.elx("li", null, x[1] + "." + x[0])); }); body.appendChild(ul); }
    }
  });
  DIDS.push(function (l) {
    var m = /^\[Insert Layout (.+?): (.+)\]$/.exec(l), n = /^\[Insert Slide Master (.+): (.+)\]$/.exec(l), s = /^\[Save as (.+): (.+)\]$/.exec(l), t;
    function add(key, x) { return function (slides, did, start) { var a = Object.assign({}, did.ad), was = a[key] || (start && start[key]) || []; a[key] = was.concat([x]); return { ad: a }; }; }
    if (m) { var o = { n: m[1], ph: m[2].split(", ").filter(function (w) { return w !== "Hide Background Graphics" && w !== "Title only"; }).map(function (w) { return w.split(" "); }) }; if (/Hide Background/.test(m[2])) { o.hb = true; } return add("lays", o); }
    var e = /^\[Layout (.+?): (Insert|Delete|Rename|Hide Background Graphics) ?(.*)\]$/.exec(l);
    if (e) {
      return function (slides, did, start) {
        var a = Object.assign({}, did.ad), list = JSON.parse(JSON.stringify(a.lays || start.lays)), o = list.filter(function (x) { return x.n === e[1]; })[0];
        if (!o) { throw new Error("No such layout: " + l); }
        if (e[2] === "Insert") { o.ph.push(e[3].split(" ")); } else if (e[2] === "Delete") { o.ph = o.ph.filter(function (p) { return p.join(" ") !== e[3]; }); } else if (e[2] === "Rename") { o.n = e[3]; } else if (e[3] === "off") { delete o.hb; } else { o.hb = true; }
        a.lays = list;
        return { ad: a };
      };
    }
    if (n) { return add("ms", [n[1], Object.keys(ppt().THEMES).filter(function (k) { return ppt().THEMES[k][0] === n[2]; })[0]]); }
    t = s && Object.keys(TYPES).filter(function (k) { return typeName(k) === s[1]; })[0];
    return t ? add("sv", [t, s[2]]) : null;
  });
  function numbers(w) { return w.split(/, | and /).map(Number); }
  STEPS.push(function (l) {   // the slides are changed before the presentation, so the line says what the layout or the master is
    var m = /^\[Layout of slides? ([\d, and]+): (.+?) \((.+)\)\]$/.exec(l), n = /^\[Slide Master of slides? ([\d, and]+): (.+) \((.+)\)\]$/.exec(l);
    if (m) { var o = { n: m[2], ph: m[3].split(", ").filter(function (w) { return w !== "Hide Background Graphics"; }).map(function (w) { return w.split(" "); }), hb: /Hide Background/.test(m[3]) }; return function (slides) { return slides.map(function (s, i) { return numbers(m[1]).indexOf(i + 1) >= 0 ? putLayout(s, o) : s; }); }; }
    var f = /^\[Slide (\d+) follows the first slide master again: (.+)\]$/.exec(l);
    if (f) { return function (slides) { return slides.map(function (s, i) { return i === f[1] - 1 ? ppt().withSkin(setSlide(s, { mst: null }), { th: Object.keys(ppt().THEMES).filter(function (k) { return ppt().THEMES[k][0] === f[2]; })[0], v: 1 }) : s; }); }; }
    if (n) { return function (slides) { return slides.map(function (s, i) { return numbers(n[1]).indexOf(i + 1) >= 0 ? ppt().withSkin(setSlide(s, { mst: n[2] }), { th: Object.keys(ppt().THEMES).filter(function (k) { return ppt().THEMES[k][0] === n[3]; })[0], v: 1 }) : s; }); }; }
    return null;
  });
  M.checks.ownlayout = function (c, st) {
    var l = layoutOf(st, c.is), w = "The layout " + c.is, miss;
    if (!l) { return "There is no layout called " + c.is + " yet"; }
    miss = (c.ph || []).filter(function (p) { return !l.ph.some(function (q) { return q[0] === p[0] && q[1] === p[1]; }); })[0];
    if (miss) { return w + " has no " + miss[0] + " placeholder at the place " + miss[1]; }
    if (c.ph && l.ph.length > c.ph.length) { return w + " has a placeholder too many"; }
    if ("hb" in c && !!l.hb !== c.hb) { return "Hide Background Graphics is " + (l.hb ? "on" : "off") + " for the layout " + c.is; }
    miss = (c.slides || []).filter(function (n) { var s = st.slides[n - 1]; return !s || !s.ex.ad || String(s.ex.ad.lay || "").toLowerCase() !== c.is.toLowerCase(); })[0];
    if (miss) { return "Slide " + miss + " does not have the layout " + c.is + " yet"; }
    miss = c.slides && st.slides.map(function (s, i) { return i + 1; }).filter(function (n) { var s = st.slides[n - 1]; return c.slides.indexOf(n) < 0 && s.ex.ad && String(s.ex.ad.lay || "").toLowerCase() === c.is.toLowerCase(); })[0];
    return miss ? "Slide " + miss + " should not have the layout " + c.is : "";
  };
  M.checks.masters = function (c, st) {
    var ms = get(deckAd(st), "ms") || [], low = function (t) { return String(t || "").toLowerCase(); }, bad = "";
    c.is.some(function (x) { var m = ms.filter(function (y) { return low(y[0]) === low(x[0]); })[0]; bad = !m ? "There is no slide master called " + x[0] + " yet" : m[1] !== x[1] ? "The slide master " + x[0] + " has the theme " + ppt().THEMES[m[1]][0] : ""; return !!bad; });
    if (bad || !c.of) { return bad; }
    st.slides.some(function (s, i) { var on = low(s.ex.ad && s.ex.ad.mst) === low(c.of), want = c.slides.indexOf(i + 1) >= 0; bad = on === want ? "" : "Slide " + (i + 1) + (want ? " does not follow " : " should not follow ") + c.of + (want ? " yet" : ""); return !!bad; });
    return bad;
  };
  M.checks.savedas = function (c, st) {
    var l = get(deckAd(st), "sv") || [], low = function (t) { return String(t).toLowerCase().replace(/[ _-]+/g, " "); }, hit = l.filter(function (x) { return x[0] === c.t; });
    return !l.length ? "Nothing is saved yet" : !hit.length ? "It is saved as " + typeName(l[l.length - 1][0]) + ", and not as " + typeName(c.t) : c.n && !hit.some(function (x) { return low(x[1]) === low(c.n); }) ? "The file is called " + hit[hit.length - 1][1] : "";
  };

  /* ---------- 3. Shapes and pictures ---------- */
  var SAY = {};   // SAY[key]: what a screen reader says when an own object has no alt text
  var OWN = {};   // own kinds of object: {name, w, h, draw: function (p, w, h) -> the inside of an svg in a box of w x h cm, or html}
  function own(key, name, w, h, draw) { OWN[key] = draw; M.CLIP_PICS[key] = [name, w, h]; }
  DRAW.push(function (h, p) { return p.pic && OWN[p.pic] ? h.replace(/<img[^>]*>/, function (img) { return '<span class="ppa-art" role="img" aria-label="' + ((/alt="([^"]*)"/.exec(img) || ["", ""])[1] || esc(SAY[p.pic] ? SAY[p.pic](p) : M.CLIP_PICS[p.pic][0])) + '">' + OWN[p.pic](p) + "</span>"; }).replace('class="ppt-pic', 'class="ppt-pic ppa-own') : h; });
  function isShape(p) { return !!p.shape && !M.isLine(p) && p.shape !== "text"; }
  function isPicture(p) { return !!p.pic && !OWN[p.pic]; }
  var COLS = { orange: ["Orange", "#f59e0b"], red: ["Red", "#dc2626"], blue: ["Blue", "#2563eb"], green: ["Green", "#16a34a"], purple: ["Purple", "#7e22ce"], yellow: ["Yellow", "#fde047"], grey: ["Grey", "#94a3b8"] };
  function colNames() { var o = {}; Object.keys(COLS).forEach(function (k) { o[k] = COLS[k][0]; }); return o; }
  set("object", "fk", "Fill", { fits: isShape, v: { solid: "Solid fill", grad: "Gradient fill", waves: "Picture fill: Waves", wood: "Texture: Wood", canvas: "Texture: Canvas" }, d: "solid" });
  set("object", "tr", "Transparency", { fits: isShape, num: [0, 100, 5, "%"], d: 0 });
  set("object", "sh", "Shadow", { fits: function (p) { return isShape(p) || isPicture(p); }, v: { outer: "Outer", inner: "Inner", persp: "Perspective" } });
  set("object", "d3", "3-D effect", { fits: isShape, v: { bevel: "Bevel", depth: "Depth", rot: "Rotation" } });
  set("object", "br", "Brightness", { fits: isPicture, num: [-100, 100, 10, "%"], d: 0 });
  set("object", "ct", "Contrast", { fits: isPicture, num: [-100, 100, 10, "%"], d: 0 });
  set("object", "rc", "Recolor", { fits: isPicture, v: { gray: "Grayscale", wash: "Washout", bw: "Black and White", sepia: "Sepia" } });
  set("object", "cv", "Convert to Shape", { fits: function (p) { return p.pic === "fishsvg"; }, tick: true });
  set("object", "p1", "Colour of the body", { fits: function (p) { return p.pic === "fishsvg" && p.ad && p.ad.cv; }, v: colNames(), d: "orange" });
  set("object", "p2", "Colour of the fins", { fits: function (p) { return p.pic === "fishsvg" && p.ad && p.ad.cv; }, v: colNames(), d: "orange" });
  set("deck", "ds", "Default shape", { free: true });
  set("deck", "gl", "Gridlines", { tick: true });
  set("deck", "gd", "Guides", { tick: true });
  set("deck", "sp", "Saved pictures", { free: true });
  var made = 0;
  DRAW.push(function (h, p) {
    var a = p.ad, id, fill, defs = "", f;
    if (!a) { return h; }
    if (isShape(p) && (a.fk || a.tr)) {
      id = "ppa" + (++made);
      fill = (/ fill="(#[0-9a-f]+|none)"/i.exec(h) || ["", "none"])[1];
      f = a.fk === "grad" ? '<linearGradient id="' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + (fill === "none" ? "#156082" : fill) + '" stop-opacity="0.35"/><stop offset="1" stop-color="' + (fill === "none" ? "#156082" : fill) + '"/></linearGradient>' :
        a.fk === "waves" ? '<pattern id="' + id + '" width="2.4" height="1.2" patternUnits="userSpaceOnUse"><rect width="2.4" height="1.2" fill="#0369a1"/><path d="M0 0.6Q0.6 0 1.2 0.6T2.4 0.6" fill="none" stroke="#bae6fd" stroke-width="0.16"/></pattern>' :
          a.fk === "wood" ? '<pattern id="' + id + '" width="3" height="0.8" patternUnits="userSpaceOnUse"><rect width="3" height="0.8" fill="#8a5a2b"/><path d="M0 0.2C1 0 2 0.4 3 0.2M0 0.6C1 0.4 2 0.8 3 0.6" fill="none" stroke="#5c3a17" stroke-width="0.08"/></pattern>' :
            a.fk === "canvas" ? '<pattern id="' + id + '" width="0.4" height="0.4" patternUnits="userSpaceOnUse"><rect width="0.4" height="0.4" fill="#57534e"/><path d="M0 0H0.4M0 0V0.4" stroke="#78716c" stroke-width="0.12"/></pattern>' : "";
      if (f) { defs = "<defs>" + f + "</defs>"; h = h.replace(/ fill="(?:#[0-9a-f]+|none)"/i, ' fill="url(#' + id + ')"'); }
      if (a.tr) { h = h.replace("<path ", '<path fill-opacity="' + (1 - a.tr / 100) + '" '); }
      if (defs) { h = h.replace(/(<svg[^>]*>)/, "$1" + defs); }
    }
    if (isPicture(p) && (a.br || a.ct || a.rc)) {
      f = (a.rc === "gray" ? "grayscale(1) " : a.rc === "sepia" ? "sepia(1) " : a.rc === "bw" ? "grayscale(1) contrast(8) " : a.rc === "wash" ? "opacity(0.3) " : "") + (a.br ? "brightness(" + (1 + a.br / 100) + ") " : "") + (a.ct ? "contrast(" + (1 + a.ct / 100) + ")" : "");
      h = h.replace(/(<img[^>]* style=")/, "$1filter:" + f.trim() + ";");
    }
    return h;
  });
  own("fishsvg", "Fish drawing", 9, 6, function (p) {
    var a = p.ad || {}, b = COLS[get(a, "p1")][1], f = COLS[get(a, "p2")][1];
    return '<svg viewBox="0 0 90 60" preserveAspectRatio="none"><path d="M60 30L86 12V48Z" fill="' + f + '" stroke="#1f2937" stroke-width="2"/><path d="M30 14Q40 0 52 14Z" fill="' + f + '" stroke="#1f2937" stroke-width="2"/><ellipse cx="36" cy="31" rx="32" ry="19" fill="' + b + '" stroke="#1f2937" stroke-width="2"/><circle cx="18" cy="27" r="3.5" fill="#1f2937"/></svg>';
  });
  pane("effects", "Shape Format", "Format Shape", { on: "object", fits: isShape, keys: ["fk", "tr", "sh", "d3"] });
  pane("picture", "Picture Format", "Format Picture", {
    on: "object", fits: isPicture, keys: ["br", "ct", "rc", "sh"],
    draw: function (a, body, i) { if (i >= 0 && a.here().pics[i]) { a.btn(a.row(body), "Reset Picture", function () { a.obj(i, { br: null, ct: null, rc: null, sh: null }, "The picture has its own colours again."); }); } }
  });
  pane("svg", "Graphics Format", "Graphics Format", { on: "object", fits: function (p) { return p.pic === "fishsvg"; }, hint: "An .svg drawing is one object, until you convert it.", keys: ["cv", "p1", "p2"] });
  var LOOKS = ["fill", "line", "wt", "ts", "tc", "b"];
  function lookOf(p) { var o = {}; LOOKS.forEach(function (k) { o[k] = p[k]; }); o.ad = {}; ["fk", "tr", "sh", "d3"].forEach(function (k) { if (p.ad && p.ad[k]) { o.ad[k] = p.ad[k]; } }); return o; }
  function paint(s, from, to) { var l = s.pics.map(function (p) { return ppt().objName(p); }), a = s.pics[l.indexOf(from)]; if (!a || l.indexOf(to) < 0) { throw new Error("Something that is not on the slide: " + from + ", " + to); } return ppt().withPics(s, s.pics.map(function (p, i) { return i === l.indexOf(to) ? ppt().picWith(p, lookOf(a)) : p; })); }
  pane("painter", "Format Painter", "Format Painter", {
    on: "slide", hint: "Copy the look of one shape to another. The words, the size and the place stay.",
    draw: function (a, body) {
      var l = a.here().pics.filter(isShape).map(function (p) { return ppt().objName(p); }), now = a.kit.at();
      if (l.length < 2) { body.appendChild(a.elx("p", "ppa-hint", "You need two shapes on this slide.")); return; }
      var from = a.field(body, "Take the look of", a.select(l.map(function (n) { return [n, n]; }), now && now.shape && l.indexOf(ppt().objName(now)) >= 0 ? ppt().objName(now) : a.kit.cfg._from || l[0])), to = a.field(body, "Give it to", a.select(l.map(function (n) { return [n, n]; }), l[1]));
      from.setAttribute("data-set", "from"); to.setAttribute("data-set", "to");
      a.btn(a.row(body), "Paint", function () { var at = a.st().at; a.kit.cfg._from = from.value; if (from.value === to.value) { a.say("Choose two different shapes.", true); return; } a.putSlides(a.st().slides.map(function (s, i) { return i === at ? paint(s, from.value, to.value) : s; }), to.value + " has the look of " + from.value + " now."); });
    }
  });
  var defShape = null;
  old.fresh = M.fresh;
  M.fresh = function (o) { return defShape && o.shape !== "text" && !M.isLine(o) ? Object.assign({}, defShape) : old.fresh(o); };
  pane("default", "Set as Default", "Set as Default Shape", {
    on: "object", fits: isShape, hint: "New shapes in this presentation will look like this one. The shapes that are there do not change.",
    draw: function (a, body, i) { var p = a.here().pics[i]; if (p && isShape(p)) { a.btn(a.row(body), "Set as Default Shape", function () { a.putDeck({ ds: lookOf(p) }, "New shapes will look like " + ppt().objName(p) + "."); }); } if (get(a.deck(), "ds")) { body.appendChild(a.elx("p", "ppa-hint", "A default shape is set. Insert a shape to see it.")); } }
  });
  old.deckLook3 = M.deckLook;
  M.deckLook = function (root, st, slideEl, s) { defShape = get(deckAd(st), "ds"); old.deckLook3(root, st, slideEl, s); };
  pane("view", "Show", "Show gridlines and guides", { on: "deck", hint: "These lines help you to line things up. They are never in the slide show or on paper.", keys: ["gl", "gd"] });
  function spread(s, way) {   // Distribute with Align to Slide: the same space between the shapes, and at the two edges of the slide
    var size = way === "h" ? ["x", "w", 33.87] : ["y", "h", 19.05], l = s.pics.map(function (p, i) { return i; }).filter(function (i) { return !M.isLine(s.pics[i]) && !s.pics[i].table && !s.pics[i].chart; }).sort(function (a, b) { return s.pics[a][size[0]] - s.pics[b][size[0]]; }), sum = l.reduce(function (n, i) { return n + s.pics[i][size[1]]; }, 0), gap = (size[2] - sum) / (l.length + 1), at = gap, set1 = {};
    l.forEach(function (i) { set1[i] = at; at += s.pics[i][size[1]] + gap; });
    return ppt().withPics(s, s.pics.map(function (p, i) { var c = {}; if (!(i in set1)) { return p; } c[size[0]] = set1[i]; return ppt().picWith(p, c); }));
  }
  pane("arrange", "Align to Slide", "Align: Align to Slide", {
    on: "slide", hint: "All the shapes and pictures of this slide get the same space, also at the edges.",
    draw: function (a, body) { var row = a.row(body); [["Distribute Horizontally", "h"], ["Distribute Vertically", "v"]].forEach(function (x) { a.btn(row, x[0], function () { var at = a.st().at; a.putSlides(a.st().slides.map(function (s, i) { return i === at ? spread(s, x[1]) : s; }), x[0] + ", on the slide."); }); }); }
  });
  pane("savepic", "Save as Picture", "Save as Picture", {
    on: "object", hint: "Right-click an object in PowerPoint to find this command.",
    draw: function (a, body, i) {
      var p = a.here().pics[i], cfg = a.kit.cfg, t, n, list = (get(a.deck(), "sp") || []).slice();
      if (!p) { return; }
      t = a.field(body, "Save as type", a.select([["png", "PNG (*.png)"], ["jpg", "JPEG (*.jpg)"], ["gif", "GIF (*.gif)"], ["bmp", "Bitmap (*.bmp)"]], cfg._pt || "png")); n = a.field(body, "File name", a.input("text", cfg._pn || "Picture1", { maxLength: 40 }));
      t.setAttribute("data-set", "sptype"); n.setAttribute("data-set", "spname");
      t.onchange = function () { cfg._pt = t.value; }; n.oninput = function () { cfg._pn = n.value; };
      a.btn(a.row(body), "Save", function () { var name = n.value.trim().replace(/\.[a-z]{3}$/i, ""); if (!name) { a.say("Type a file name first.", true); return; } cfg._pn = ""; a.putDeck({ sp: list.concat([[t.value, ppt().objName(p), name]]) }, name + "." + t.value + " is saved."); }, "spsave");
      if (list.length) { var ul = a.elx("ul", "ppa-list"); list.forEach(function (x) { ul.appendChild(a.elx("li", null, x[2] + "." + x[0] + ": " + x[1])); }); body.appendChild(ul); }
    }
  });
  STEPS.push(function (l) {
    var m = /^\[Format Painter, slide (\d+): from (.+) to (.+)\]$/.exec(l), d = /^\[Distribute on slide (\d+): (Horizontally|Vertically), Align to Slide\]$/.exec(l);
    return m ? function (slides) { return slides.map(function (s, i) { return i === m[1] - 1 ? paint(s, m[2], m[3]) : s; }); } : d ? function (slides) { return slides.map(function (s, i) { return i === d[1] - 1 ? spread(s, d[2] === "Vertically" ? "v" : "h") : s; }); } : null;
  });
  DIDS.push(function (l) {
    var m = /^\[Set as Default Shape: (.+), slide (\d+)\]$/.exec(l), p = /^\[Save as Picture, slide \d+: (.+) as (.+)\.(png|jpg|gif|bmp)\]$/.exec(l);
    return m ? function (slides, did) { return { ad: Object.assign({}, did.ad, { ds: lookOf(slides[m[2] - 1].pics.filter(function (o) { return ppt().objName(o) === m[1]; })[0]) }) }; } :
      p ? function (slides, did) { return { ad: Object.assign({}, did.ad, { sp: ((did.ad || {}).sp || []).concat([[p[3], p[1], p[2]]]) }) }; } : null;
  });
  M.checks.spread = function (c, st, t) {
    var s = st.slides[c.slide - 1], k = c.way === "v" ? ["y", "h", 19.05] : ["x", "w", 33.87], l = t.find(s, c.of).map(function (i) { return s.pics[i]; }).sort(function (a, b) { return a[k[0]] - b[k[0]]; }), at = 0, gaps = [];
    if (l.length < (c.min || 2)) { return "The objects are not all on slide " + c.slide; }
    l.forEach(function (p) { gaps.push(p[k[0]] - at); at = p[k[0]] + p[k[1]]; });
    gaps.push(k[2] - at);
    if (!c.edges) { gaps = gaps.slice(1, -1); }
    return Math.max.apply(null, gaps) - Math.min.apply(null, gaps) > 0.3 ? "The spaces are not the same yet: the smallest is " + Math.min.apply(null, gaps).toFixed(1) + " cm and the biggest is " + Math.max.apply(null, gaps).toFixed(1) + " cm" : "";
  };
  M.checks.defshape = function (c, st) { var d = get(deckAd(st), "ds"), P = ppt().PAINTS, bad = ""; if (!d) { return "There is no default shape yet"; } Object.keys(c.is).some(function (k) { bad = d[k] !== c.is[k] ? "The default shape has " + (k === "fill" ? "the fill " + (d.fill ? P[d.fill][0] : "none") : "another look") : ""; return !!bad; }); return bad; };
  M.checks.savedpic = function (c, st) { var l = get(deckAd(st), "sp") || [], hit = l.filter(function (x) { return x[0] === c.t && x[1].indexOf(c.of || "") === 0; }), low = function (x) { return String(x).toLowerCase().replace(/[ _-]+/g, " "); }; return !l.length ? "Nothing is saved as a picture yet" : !hit.length ? "The last picture is " + l[l.length - 1][1] + " as ." + l[l.length - 1][0] : hit.some(function (x) { return low(x[2]) === low(c.n); }) ? "" : "The file is called " + hit[hit.length - 1][2]; };

  /* ---------- 4. SmartArt and flowcharts ---------- */
  Object.assign(M.SHAPES, { diamond: ["Decision", 7, 4.5, [0.22, 0.22, 0.78, 0.78]], term: ["Terminator", 7, 2.4, [0.08, 0, 0.92, 1]] });
  old.outline = M.outline;
  M.outline = function (k, w, h, o) {   // ppt_more_outline() in generate.py is the same
    var r = N(Math.min(h, w) / 2), n = N;
    if (k === "diamond") { return "M" + n(w / 2) + " 0L" + n(w) + " " + n(h / 2) + "L" + n(w / 2) + " " + n(h) + "L0 " + n(h / 2) + "Z"; }
    if (k === "term") { return "M" + r + " 0L" + n(w - r) + " 0A" + r + " " + r + " 0 0 1 " + n(w - r) + " " + n(h) + "L" + r + " " + n(h) + "A" + r + " " + r + " 0 0 1 " + r + " 0Z"; }
    return old.outline(k, w, h, o);
  };
  function N(v) { return String(Math.round(v * 100) / 100); }
  var KIND = { process: "Basic Process", cycle: "Basic Cycle", hier: "Organization Chart", pyramid: "Basic Pyramid", list: "Vertical Box List" };
  function isSmart(p) { return p.pic === "smart"; }
  set("object", "sk", "SmartArt layout", { fits: isSmart, v: KIND, d: "process" });
  set("object", "sc", "Change Colors", { fits: isSmart, v: { accent: "Accent 1", colorful: "Colorful", dark: "Dark" }, d: "accent" });
  set("object", "ss", "SmartArt Style", { fits: isSmart, v: { simple: "Simple Fill", white: "White Outline", three: "3-D Polished" }, d: "simple" });
  set("object", "si", "Text Pane", { fits: function () { return false; }, free: true });
  function itemsOf(p) { return get(p.ad, "si") || [["", 0], ["", 0], ["", 0]]; }
  function treeOf(items) {   // [{t, kids: [...]}]: the levels of the Text Pane as a tree
    var top = { kids: [] }, way = [top];
    items.forEach(function (x) { var lv = Math.min(x[1], way.length - 1), n = { t: x[0], kids: [] }; way = way.slice(0, lv + 1); way[lv].kids.push(n); way.push(n); });
    return top.kids;
  }
  var RAIN = ["#156082", "#9a3412", "#166534", "#6b21a8", "#0f4c81", "#7f1d1d"];
  function smartLay(p) {   // where everything is, in cm from the top left corner of the diagram. scripts/make_powerpoint_advanced_practice.py draws the same from scripts/dump_powerpoint_advanced.js. b: boxes, l: lines [x, y, x, y, arrow]
    var k = get(p.ad, "sk"), tree = treeOf(itemsOf(p)), n = tree.length || 1, w = p.w, h = p.h, b = [], l = [];
    function add(x, y, bw, bh, node, i, more) { b.push(Object.assign({ x: x, y: y, w: bw, h: bh, t: node.t, i: i }, more)); }
    if (k === "process") {
      var gap = Math.min(2.2, w * 0.3 / n), bw = (w - gap * (n - 1)) / n, bh = Math.min(h, Math.max(3.5, bw * 0.75)), y = (h - bh) / 2;
      tree.forEach(function (t, i) { add(i * (bw + gap), y, bw, bh, t, i, { kids: t.kids }); if (i) { l.push([i * (bw + gap) - gap + 0.25, h / 2, i * (bw + gap) - 0.25, h / 2, 1]); } });
    } else if (k === "list") {
      var g = 0.35, lh = (h - g * (n - 1)) / n;
      tree.forEach(function (t, i) { add(0, i * (lh + g), t.kids.length ? w * 0.34 : w, lh, t, i); if (t.kids.length) { add(w * 0.34, i * (lh + g), w * 0.66, lh, { t: "" }, i, { pale: true, kids: t.kids }); } });
    } else if (k === "pyramid") {
      var ph = h / n, pw = Math.min(w * 0.62, h * 1.5);
      tree.forEach(function (t, i) { add((w - pw) / 2, i * ph, pw, ph, t, i, { cut: [0.5 - (i / n) / 2, 0.5 + (i / n) / 2, 0.5 + ((i + 1) / n) / 2, 0.5 - ((i + 1) / n) / 2], room: pw * Math.max(0.42, (i + 0.55) / n) }); });
    } else if (k === "cycle") {
      var ch = Math.min(3, h * 0.27), cw = Math.min(w * 0.3, 7.4), rx = Math.min((w - cw) / 2, (h - ch) * 0.85), ry = (h - ch) / 2, at = function (a) { return [w / 2 + rx * Math.sin(a), h / 2 - ry * Math.cos(a)]; };
      tree.forEach(function (t, i) { var c = at(i * 2 * Math.PI / n); add(c[0] - cw / 2, c[1] - ch / 2, cw, ch, t, i); });
      if (n > 1) {
        tree.forEach(function (t, i) {   // a short arrow between two boxes, along the ring
          var a0 = i * 2 * Math.PI / n, a1 = (i + 1) * 2 * Math.PI / n, s, e, step = (a1 - a0) / 40, free = function (a) { var c = at(a); return b.every(function (q) { return c[0] < q.x - 0.15 || c[0] > q.x + q.w + 0.15 || c[1] < q.y - 0.15 || c[1] > q.y + q.h + 0.15; }); };
          for (s = a0; s < a1 && !free(s); s += step) { /* the first free place */ }
          for (e = a1; e > s && !free(e); e -= step) { /* the last one */ }
          if (e > s) { s = at(s); e = at(e); l.push([s[0], s[1], e[0], e[1], 1]); }
        });
      }
    } else {
      var deep = function (t) { return 1 + t.reduce(function (m, x) { return Math.max(m, x.kids.length ? deep(x.kids) : 0); }, 0); }, wide = function (t) { return t.kids.length ? t.kids.reduce(function (s, x) { return s + wide(x); }, 0) : 1; }, rows = deep(tree), all = tree.reduce(function (s, t) { return s + wide(t); }, 0) || 1, uw = w / all, hh = Math.min(3.2, h / (rows + (rows - 1) * 0.45)), step = rows > 1 ? (h - hh) / (rows - 1) : 0, nw = Math.min(uw * 0.9, 9), put = function (list, x0, row, up) {
        list.forEach(function (t) { var mine = wide(t) * uw, cx = x0 + mine / 2, y0 = rows > 1 ? row * step : (h - hh) / 2; add(cx - nw / 2, y0, nw, hh, t, row); if (up) { var mid = (up[1] + y0) / 2; l.push([up[0], up[1], up[0], mid, 0], [up[0], mid, cx, mid, 0], [cx, mid, cx, y0, 0]); } put(t.kids, x0, row + 1, [cx, y0 + hh]); x0 += mine; });
      };
      put(tree, 0, 0, null);
    }
    var c = get(p.ad, "sc"), size = 32, words = function (q) { return [q.t].concat((q.kids || []).map(function (x) { return "\u2022 " + x.t; })).filter(Boolean); };
    b.forEach(function (q) {
      q.col = c === "colorful" ? RAIN[q.i % RAIN.length] : c === "dark" ? "#334155" : "#156082";
      var room = (q.room || q.w) - 0.6;
      while (size > 9 && (words(q).some(function (t) { return t.split(" ").some(function (x) { return x.length * size * 0.0353 * 0.58 > room; }); }) || words(q).reduce(function (s, t) { return s + Math.ceil(t.length * size * 0.0353 * 0.54 / room); }, 0) * size * 0.0353 * 1.2 > q.h - 0.3)) { size--; }
    });
    return { b: b, l: l, size: size };
  }
  function smartHtml(p) {
    var a = smartLay(p), st = get(p.ad, "ss"), q = function (v) { return Math.round(v / SW * 10000) / 100 + "cqw"; };
    return '<svg class="ppa-lines" viewBox="0 0 ' + N(p.w) + " " + N(p.h) + '" preserveAspectRatio="none">' + a.l.map(function (x) {
      var dx = x[2] - x[0], dy = x[3] - x[1], long = Math.sqrt(dx * dx + dy * dy) || 1, ux = dx / long, uy = dy / long, s = Math.min(0.7, long * 0.6);
      return '<path d="M' + N(x[0]) + " " + N(x[1]) + "L" + N(x[2] - (x[4] ? ux * s : 0)) + " " + N(x[3] - (x[4] ? uy * s : 0)) + '" stroke="#64748b" stroke-width="' + (x[4] ? 0.22 : 0.09) + '" fill="none"/>' + (x[4] ? '<path fill="#64748b" d="M' + N(x[2]) + " " + N(x[3]) + "L" + N(x[2] - ux * s - uy * s * 0.6) + " " + N(x[3] - uy * s + ux * s * 0.6) + "L" + N(x[2] - ux * s + uy * s * 0.6) + " " + N(x[3] - uy * s - ux * s * 0.6) + 'Z"/>' : "");
    }).join("") + "</svg>" + a.b.map(function (b) {
      var cut = b.cut ? "clip-path:polygon(" + b.cut.map(function (v, i) { return N(v * 100) + "% " + (i < 2 ? "0" : "100%"); }).join(",") + ");" : "";
      return '<span class="ppa-sa is-' + st + (b.pale ? " is-pale" : "") + (b.cut ? " is-cut" : "") + '" style="left:' + q(b.x) + ";top:" + q(b.y) + ";width:" + q(b.w) + ";height:" + q(b.h) + ";background-color:" + (b.pale ? "#e2e8f0" : b.col) + ";font-size:" + q(a.size * 0.0353) + ";" + cut + '"><span' + (b.room ? ' style="max-width:' + q(b.room) + '"' : "") + ">" + (b.pale ? "" : esc(b.t || "[Text]")) + (b.kids || []).map(function (x) { return '<span class="is-kid">\u2022 ' + esc(x.t || "[Text]") + "</span>"; }).join("") + "</span></span>";
    }).join("");
  }
  SAY.smart = function (p) { return KIND[get(p.ad, "sk")] + ": " + itemsOf(p).map(function (x) { return x[0] || "empty"; }).join(", "); };
  own("smart", "SmartArt", 29.21, 12.09, smartHtml);
  function readItems(t) { return t.split(" / ").map(function (x) { var m = /^(-*)\s*(.*)$/.exec(x); return [m[2], m[1].length]; }); }   // "Boss / - Cook / - Waiter"
  function smartAt(s) { return s.pics.map(isSmart).indexOf(true); }
  function addSmart(s, kind, items) { var P = ppt(), t = P.insertPic(s, "smart"), i = t.pics.length - 1; return changePic(t, i, { sk: kind, si: items || [["", 0], ["", 0], ["", 0]] }); }
  function toSmart(s, kind) {
    var items = [];
    (s.text.body || "").split("\n").forEach(function (t, i) { var m = /(?:^| )lv:(\d)/.exec(((s.fmt.body || [])[i] || [])[1] || ""); if (t.trim()) { items.push([t.trim(), m ? Number(m[1]) : 0]); } });
    return items.length ? addSmart(ppt().withText(s, "body", ""), kind, items) : null;
  }
  function toText(s) {
    var i = smartAt(s), items = itemsOf(s.pics[i]), P = ppt(), t = P.withPics(s, s.pics.filter(function (p, k) { return k !== i; }));
    if (t.lay === "only" || t.lay === "title") { t = P.withLayout(t, "content"); }
    return P.withText(t, "body", items.map(function (x) { return x[0]; }).join("\n"), items.some(function (x) { return x[1]; }) ? items.map(function (x) { return [0, x[1] ? "lv:" + Math.min(4, x[1]) : ""]; }) : null);
  }
  function onSlide(a, fn, words) { var at = a.st().at; a.putSlides(a.st().slides.map(function (s, i) { return i === at ? fn(s) : s; }), words); }
  pane("smartart", "SmartArt", "SmartArt", {
    on: "slide",
    draw: function (a, body) {
      var s = a.here(), i = smartAt(s), cfg = a.kit.cfg, row, kind;
      if (i < 0) {
        kind = a.field(body, "Choose a SmartArt graphic", a.select(Object.keys(KIND).map(function (k) { return [k, KIND[k]]; }), cfg._sk || "process"));
        kind.setAttribute("data-set", "sakind"); kind.onchange = function () { cfg._sk = kind.value; };
        row = a.row(body);
        a.btn(row, "Insert SmartArt", function () { cfg._row = 0; onSlide(a, function (x) { return addSmart(x, kind.value); }, KIND[kind.value] + " is on the slide. Type the words in the Text Pane."); });
        if ((s.text.body || "").trim()) { a.btn(row, "Convert to SmartArt", function () { cfg._row = 0; onSlide(a, function (x) { return toSmart(x, kind.value); }, "The list is a " + KIND[kind.value] + " now."); }); }
        return;
      }
      var items = itemsOf(s.pics[i]).map(function (x) { return x.slice(); }), at = Math.max(0, Math.min(items.length - 1, cfg._row || 0)), n = a.elx("div", "ppa-textpane ppa-wide");
      ["sk", "sc", "ss"].forEach(function (k) { a.control(body, k, get(s.pics[i].ad, k), function (v) { var c = {}; c[k] = v; a.obj(i, c, SET[k].n + ": " + wordOf(k, v) + "."); }); });
      n.appendChild(a.elx("strong", null, "Text Pane"));
      function put(words, row2) { cfg._row = row2 === undefined ? at : row2; a.obj(i, { si: items }, words); }
      items.forEach(function (x, k) {
        var inp = a.input("text", x[0], { maxLength: 60 }), line = a.elx("div", "ppa-tline" + (k === at ? " is-on" : ""));
        inp.setAttribute("data-set", "row" + k); inp.setAttribute("aria-label", "Line " + (k + 1) + ", level " + (x[1] + 1)); inp.style.marginLeft = x[1] * 1.5 + "rem"; inp.placeholder = "[Text]";
        inp.onfocus = function () { at = cfg._row = k; n.querySelectorAll(".ppa-tline").forEach(function (e, z) { e.classList.toggle("is-on", z === k); }); tools(); };
        inp.onchange = function () { items[k][0] = inp.value.replace(/\s+/g, " ").trim(); put("Line " + (k + 1) + ": " + (items[k][0] || "empty") + ".", at); };
        inp.onkeydown = function (e) { if (e.key === "Enter") { e.preventDefault(); items[k][0] = inp.value.trim(); items.splice(k + 1, 0, ["", x[1]]); put("There is a new line.", k + 1); setTimeout(function () { var f = a.kit.box.querySelector('[data-set="row' + (k + 1) + '"]'); if (f) { f.focus(); } }, 0); } };
        line.appendChild(inp); n.appendChild(line);
      });
      body.appendChild(n);
      row = a.row(body);
      function end(k) { var e = k + 1; while (e < items.length && items[e][1] > items[k][1]) { e++; } return e; }   // a line and the lines under it
      var B = {
        "Add Shape After": function () { var e = end(at); items.splice(e, 0, ["", items[at][1]]); put("There is a new shape.", e); },
        "Promote": function () { for (var k = at, e = end(at); k < e; k++) { items[k][1]--; } put("One level up."); },
        "Demote": function () { for (var k = at, e = end(at); k < e; k++) { items[k][1]++; } put("One level down."); },
        "Move Up": function () { var e = end(at), k = at - 1, part; while (k > 0 && items[k][1] > items[at][1]) { k--; } part = items.splice(at, e - at); items.splice.apply(items, [k, 0].concat(part)); put("The shape has moved.", k); },
        "Move Down": function () { var e = end(at), f = end(e), part = items.splice(at, e - at); items.splice.apply(items, [f - part.length, 0].concat(part)); put("The shape has moved.", f - part.length); },
        "Delete Shape": function () { var lv = items[at][1]; items.splice(at, 1); for (var k = at; k < items.length && items[k][1] > lv; k++) { items[k][1]--; } put("The shape is gone.", Math.max(0, at - 1)); }
      }, btns = {};
      Object.keys(B).forEach(function (k) { btns[k] = a.btn(row, k, B[k]); });
      function tools() {
        var up = at - 1; while (up >= 0 && items[up][1] > items[at][1]) { up--; }
        btns.Promote.disabled = !items[at][1]; btns.Demote.disabled = !at || items[at][1] > items[at - 1][1] || items[at][1] > 2; btns["Move Up"].disabled = up < 0 || items[up][1] !== items[at][1];
        btns["Move Down"].disabled = end(at) >= items.length || items[end(at)][1] !== items[at][1]; btns["Delete Shape"].disabled = items.length < 2; btns["Add Shape After"].disabled = items.length > 11;
      }
      tools();
      row = a.row(body);
      a.btn(row, "Convert to Text", function () { onSlide(a, toText, "The diagram is a list now."); });
      a.btn(row, "Delete SmartArt", function () { onSlide(a, function (x) { return ppt().withPics(x, x.pics.filter(function (p, k) { return k !== i; })); }, "The SmartArt is gone."); });
    }
  });
  M.checks.smart = function (c, st, t) {
    var s = st.slides[c.slide - 1], i = s ? smartAt(s) : -1, p, bad = "", got, low = function (x) { return t.strict(x).toLowerCase(); };
    if (i < 0) { return c.none ? "" : "There is no SmartArt on slide " + c.slide + " yet"; }
    if (c.none) { return "There is still a SmartArt on slide " + c.slide; }
    p = s.pics[i]; got = itemsOf(p);
    if (c.sk && [].concat(c.sk).indexOf(get(p.ad, "sk")) < 0) { return "The SmartArt is a " + KIND[get(p.ad, "sk")] + ". It should be " + [].concat(c.sk).map(function (k) { return KIND[k]; }).join(" or "); }
    if (c.items) {
      c.items.some(function (x, k) { var y = got[k], at = x.join ? x : [x, 0]; bad = !y ? "The Text Pane has no line for " + at[0] + " yet" : low(y[0]) !== low(at[0]) ? "Line " + (k + 1) + " of the Text Pane is " + (y[0] || "empty") + ". It should be " + at[0] : y[1] !== at[1] ? y[0] + " is on level " + (y[1] + 1) + ". It should be on level " + (at[1] + 1) : ""; return !!bad; });
      if (!bad && got.length > c.items.length) { bad = "The Text Pane has one line too many: " + (got[c.items.length][0] || "an empty line"); }
      if (bad) { return bad; }
    }
    ["sc", "ss"].some(function (k) { if (c[k] && [].concat(c[k]).indexOf(get(p.ad, k)) < 0) { bad = SET[k].n + " is " + wordOf(k, get(p.ad, k)) + ". It should be " + [].concat(c[k]).map(function (v) { return wordOf(k, v); }).join(" or "); } return !!bad; });
    return bad;
  };

  /* Connectors: "cn" is what a line or an arrow is joined to, {a: [id of a shape, side], b: [...]}, side t, r, b or l. Its ends follow the shapes each time a slide is made */
  var SIDES = { t: "top", r: "right", b: "bottom", l: "left" }, SW = 33.87, nowSlide = null;
  set("object", "cn", "Joined to", { fits: function () { return false; }, free: true, look: false });
  set("object", "cs", "Connector type", { fits: M.isLine, v: { straight: "Straight", elbow: "Elbow", curve: "Curved" }, d: "straight" });
  function site(p, side) { return { x: side === "l" ? p.x : side === "r" ? p.x + p.w : p.x + p.w / 2, y: side === "t" ? p.y : side === "b" ? p.y + p.h : p.y + p.h / 2 }; }
  function byId(pics, id) { return pics.filter(function (p) { return p.shape && !M.isLine(p) && p.id === id; })[0]; }
  function endsOf(o) { return [{ x: o.fx ? o.x + o.w : o.x, y: o.fy ? o.y + o.h : o.y }, { x: o.fx ? o.x : o.x + o.w, y: o.fy ? o.y : o.y + o.h }]; }
  function fromEnds(e) { return { x: Math.min(e[0].x, e[1].x), y: Math.min(e[0].y, e[1].y), w: Math.abs(e[0].x - e[1].x), h: Math.abs(e[0].y - e[1].y), fx: e[0].x > e[1].x, fy: e[0].y > e[1].y }; }
  TIDY.push(function (pics) {
    if (!pics.some(function (p) { return p.ad && p.ad.cn; })) { return pics; }
    return pics.map(function (p) {
      var c = p.ad && p.ad.cn, e, out = {}, any = false;
      if (!c || !M.isLine(p)) { return p; }
      e = endsOf(p);
      ["a", "b"].forEach(function (k, i) { var o = c[k] && SIDES[c[k][1]] && byId(pics, c[k][0]); if (o) { out[k] = c[k]; e[i] = site(o, c[k][1]); any = true; } });
      return ppt().picWith(p, Object.assign(fromEnds(e), { ad: Object.assign({}, p.ad, { cn: any ? out : null }) }));
    });
  });
  old.pulled = M.pulled;
  M.pulled = function (o, d, dx, dy, straight) {   // the end of a line that comes close to the middle of a side joins that shape
    var to = old.pulled(o, d, dx, dy, straight), was, now, i, best = null, c;
    if (!M.isLine(o) || !nowSlide || !M.advOn) { return to; }
    was = endsOf(o); now = endsOf(Object.assign({}, o, to)); i = Math.abs(was[0].x - now[0].x) + Math.abs(was[0].y - now[0].y) > 0.01 ? 0 : 1;
    nowSlide.pics.forEach(function (p) { if (p.shape && p.shape !== "text" && !M.isLine(p)) { Object.keys(SIDES).forEach(function (k) { var z = site(p, k), far = Math.sqrt(Math.pow(z.x - now[i].x, 2) + Math.pow(z.y - now[i].y, 2)); if (far < 0.9 && (!best || far < best[0])) { best = [far, p.id, k, z]; } }); } });
    c = Object.assign({}, (o.ad || {}).cn); delete c[i ? "b" : "a"];
    if (best) { c[i ? "b" : "a"] = [best[1], best[2]]; now[i] = best[3]; }
    return Object.assign(fromEnds(now), { ad: Object.assign({}, o.ad, { cn: c.a || c.b ? c : null }) });
  };
  function routeOf(p) {   // the corners of an elbow or a curved connector, in cm on the slide
    var e = endsOf(p), c = (p.ad || {}).cn || {}, a = e[0], b = e[1], s = c.a ? c.a[1] : Math.abs(b.x - a.x) >= Math.abs(b.y - a.y) ? "h" : "v", t = c.b ? c.b[1] : s, flat = function (k) { return k === "l" || k === "r" || k === "h"; }, m;
    if (flat(s) && flat(t)) { m = s === t && s !== "h" ? (s === "r" ? Math.max(a.x, b.x) + 1.2 : Math.min(a.x, b.x) - 1.2) : (a.x + b.x) / 2; return [a, { x: m, y: a.y }, { x: m, y: b.y }, b]; }
    if (!flat(s) && !flat(t)) { m = s === t && s !== "v" ? (s === "b" ? Math.max(a.y, b.y) + 1.2 : Math.min(a.y, b.y) - 1.2) : (a.y + b.y) / 2; return [a, { x: a.x, y: m }, { x: b.x, y: m }, b]; }
    return flat(s) ? [a, { x: b.x, y: a.y }, b] : [a, { x: a.x, y: b.y }, b];
  }
  function bentPath(p) {   // in cm from the top left corner of the line
    var r = routeOf(p).map(function (q) { return { x: q.x - p.x, y: q.y - p.y }; }), n = r.length - 1, from = r[n - 1], to = r[n], long = Math.abs(to.x - from.x) + Math.abs(to.y - from.y) || 1, ux = (to.x - from.x) / long, uy = (to.y - from.y) / long, s = Math.min(long, Math.max(p.wt, 2.25) * 4.5 * 0.0353), head = p.hd === undefined ? p.shape === "arrow" : p.hd === "end", z = head ? { x: to.x - ux * s, y: to.y - uy * s } : to, P = function (q) { return N(q.x) + " " + N(q.y); }, d;
    if (p.ad.cs === "curve") { d = "M" + P(r[0]) + (n === 3 ? "C" + P(r[1]) + " " + P(r[2]) + " " + P(z) : "Q" + P(r[1]) + " " + P(z)); } else { d = "M" + r.slice(0, n).map(P).join("L") + "L" + P(z); }
    return [d, head ? "M" + P(to) + "L" + N(z.x - uy * s / 2) + " " + N(z.y + ux * s / 2) + "L" + N(z.x + uy * s / 2) + " " + N(z.y - ux * s / 2) + "Z" : ""];
  }
  DRAW.push(function (h, p) {
    var d, a = p.ad || {};
    if (!M.isLine(p)) { return h; }
    if (a.cn) { h = h.replace('class="ppt-pic', 'class="ppt-pic ppa-joined' + (a.cn.a && a.cn.b ? "2" : "1")); }
    if (!a.cs) { return h; }
    d = bentPath(p);
    h = h.replace(/<path d="[^"]*" fill="([^"]*)"/, '<path d="' + d[1] + '" fill="$1" stroke="none"/><path d="' + d[0] + '" fill="none"').replace(/(class="ppt-hit" d=")[^"]*"/, '$1' + d[0] + '" style="fill:none"');
    return h.replace('class="ppt-lineart"', 'class="ppt-lineart" overflow="visible"');
  });
  function join(s, i, a, as, b, bs, type) { return ppt().withPics(s, s.pics.map(function (p, k) { return k === i ? setObj(p, { cn: { a: [a, as], b: [b, bs] }, cs: type }) : p; })); }
  function lineBetween(s, a, as, b, bs, type) { var t = ppt().insertShape(s, "arrow"), i = t.pics.length - 1; t = ppt().withPics(t, t.pics.map(function (p, k) { return k === i ? ppt().picWith(p, { wt: 2.25, line: "deep" }) : p; })); return join(t, i, a, as, b, bs, type); }
  pane("connect", "Connector", "Connector", {
    on: "slide", hint: "A connector joins the middle of a side of one shape to a side of another shape.",
    draw: function (a, body) {
      var s = a.here(), name = function (p) { var t = ppt().objName(p); return p.text ? t + ": " + p.text.slice(0, 18) : t; }, shapes = s.pics.filter(function (p) { return p.shape && p.shape !== "text" && !M.isLine(p); }), cons = s.pics.filter(M.isLine), cfg = a.kit.cfg, now = a.kit.at(), who, p, c, f = {};
      if (shapes.length < 2) { body.appendChild(a.elx("p", "ppa-hint", "You need two shapes on this slide.")); return; }
      if (now && M.isLine(now)) { cfg._con = now.id; }
      p = cons.filter(function (x) { return x.id === cfg._con; })[0];
      who = a.field(body, "Connector", a.select([["", "New connector"]].concat(cons.map(function (x) { return [x.id, ppt().objName(x) + (x.ad && x.ad.cn && x.ad.cn.a && x.ad.cn.b ? "" : " (not joined)")]; })), p ? p.id : ""));
      who.setAttribute("data-set", "conwho"); who.onchange = function () { cfg._con = Number(who.value); a.kit.leave(); a.again(); };
      c = p ? (p.ad || {}).cn || {} : cfg._new || (cfg._new = { a: [shapes[0].id, "b"], b: [shapes[1].id, "t"], cs: "straight" });
      function change() {
        var type = f.cs.value;
        if (!p) { cfg._new = { a: [Number(f.as.value), f.ad.value], b: [Number(f.bs.value), f.bd.value], cs: type }; return; }
        if (!f.as.value || !f.bs.value) { onSlide(a, function (x) { return ppt().withPics(x, x.pics.map(function (q) { return q.id === p.id && M.isLine(q) ? setObj(q, { cs: type }) : q; })); }, "The connector has changed."); return; }
        if (f.as.value === f.bs.value) { a.say("Choose two different shapes.", true); return; }
        onSlide(a, function (x) { return join(x, x.pics.map(function (q) { return M.isLine(q) && q.id === p.id; }).indexOf(true), Number(f.as.value), f.ad.value, Number(f.bs.value), f.bd.value, type); }, "The connector has changed.");
      }
      [["as", "From", 0, "a"], ["ad", "Side", 1, "a"], ["bs", "To", 0, "b"], ["bd", "Side", 1, "b"]].forEach(function (x) {
        var v = c[x[3]] ? c[x[3]][x[2]] : "";
        f[x[0]] = a.field(body, (x[0] === "ad" ? "Side of the first shape" : x[0] === "bd" ? "Side of the second shape" : x[1]), a.select(x[2] ? Object.keys(SIDES).map(function (k) { return [k, SIDES[k]]; }) : (v ? [] : [["", "Not joined"]]).concat(shapes.map(function (q) { return [q.id, name(q)]; })), v || (x[2] ? "t" : "")));
        f[x[0]].setAttribute("data-set", "con" + x[0]); f[x[0]].onchange = change;
      });
      f.cs = a.field(body, "Type", a.select([["straight", "Straight"], ["elbow", "Elbow"], ["curve", "Curved"]], p ? get(p.ad, "cs") : c.cs)); f.cs.setAttribute("data-set", "contype"); f.cs.onchange = change;
      if (!p) { a.btn(a.row(body), "Add Connector", function () { change(); var n = cfg._new; if (n.a[0] === n.b[0]) { a.say("Choose two different shapes.", true); return; } cfg._new = null; onSlide(a, function (x) { return lineBetween(x, n.a[0], n.a[1], n.b[0], n.b[1], n.cs); }, "The two shapes are joined."); }); }
      else { a.btn(a.row(body), "Delete Connector", function () { a.kit.leave(); cfg._con = 0; onSlide(a, function (x) { return ppt().withPics(x, x.pics.filter(function (q) { return !(M.isLine(q) && q.id === p.id); })); }, "The connector is gone."); }); }
    }
  });
  old.deckLook4 = M.deckLook;
  M.deckLook = function (root, st, slideEl, s) { nowSlide = s; M.advOn = true; old.deckLook4(root, st, slideEl, s); };
  function sideOf(w) { return Object.keys(SIDES).filter(function (k) { return SIDES[k] === w; })[0]; }
  STEPS.push(function (l) {
    var KN = function (w) { return Object.keys(KIND).filter(function (k) { return KIND[k] === w; })[0]; }, one = function (n, f) { return function (slides) { return slides.map(function (s, i) { return i === n - 1 ? f(s) : s; }); }; }, m;
    if ((m = /^\[Insert SmartArt, slide (\d+): ([^;]+?)(?:; (.+))?\]$/.exec(l))) { return one(m[1], function (s) { return addSmart(s, KN(m[2]), m[3] ? readItems(m[3]) : null); }); }
    if ((m = /^\[Text Pane, slide (\d+): (.+)\]$/.exec(l))) { return one(m[1], function (s) { return changePic(s, smartAt(s), { si: readItems(m[2]) }); }); }
    if ((m = /^\[Convert to SmartArt, slide (\d+): (.+)\]$/.exec(l))) { return one(m[1], function (s) { return toSmart(s, KN(m[2])); }); }
    if ((m = /^\[Convert SmartArt to text, slide (\d+)\]$/.exec(l))) { return one(m[1], toText); }
    m = /^\[(Connect|Change (.+?)), slide (\d+): (.+?) (top|right|bottom|left) to (.+?) (top|right|bottom|left), (Straight|Elbow|Curved)\]$/.exec(l);
    return m && one(m[3], function (s) {
      var id = function (n) { var p = s.pics.filter(function (q) { return ppt().objName(q) === n; })[0]; if (!p) { throw new Error("Something that is not on the slide: " + n + " in " + l); } return p.id; }, type = m[8] === "Curved" ? "curve" : m[8].toLowerCase();
      return m[2] ? join(s, s.pics.map(function (q) { return ppt().objName(q) === m[2]; }).indexOf(true), id(m[4]), sideOf(m[5]), id(m[6]), sideOf(m[7]), type) : lineBetween(s, id(m[4]), sideOf(m[5]), id(m[6]), sideOf(m[7]), type);
    });
  });
  M.checks.joined = function (c, st, t) {   // "links": [[from: an "of", to: an "of", type or ""], ...], "loose": true: no connector may be free
    var s = st.slides[c.slide - 1], cons = s.pics.filter(M.isLine), bad = "", say = function (p) { return p.text || ppt().objName(p); };
    c.links.some(function (x) {
      var a = s.pics[t.find(s, x[0])[0]], b = s.pics[t.find(s, x[1])[0]], hit;
      if (!a || !b) { bad = "A shape of the flowchart is not on slide " + c.slide; return true; }
      hit = cons.filter(function (p) { var n = p.ad && p.ad.cn; return n && n.a && n.b && n.a[0] === a.id && n.b[0] === b.id; });
      bad = !hit.length ? cons.some(function (p) { var n = p.ad && p.ad.cn; return n && n.a && n.b && n.a[0] === b.id && n.b[0] === a.id; }) && !c.links.some(function (y) { return y[0].id === x[1].id && y[1].id === x[0].id; }) ? "The connector between " + say(a) + " and " + say(b) + " goes the wrong way" : "There is no connector from " + say(a) + " to " + say(b) + " that is joined at both ends" : x[2] && !hit.some(function (p) { return get(p.ad, "cs") === x[2]; }) ? "The connector from " + say(a) + " to " + say(b) + " is " + wordOf("cs", get(hit[0].ad, "cs")) + ". It should be " + wordOf("cs", x[2]) : "";
      return !!bad;
    });
    if (!bad && c.max && cons.length > c.max) { bad = "There are " + cons.length + " connectors. " + c.max + " are enough"; }
    return bad;
  };

  /* ---------- 5. Charts ---------- */
  function isCol(p) { return p.chart === "column"; }
  function twoUp(p) { return isCol(p) && p.data[0].length > 2; }
  var AREA = { pyellow: ["Pale Yellow", "#fff6cc"], pblue: ["Pale Blue", "#dbeafe"], pgreen: ["Pale Green", "#dcfce7"], pgrey: ["Light Grey", "#e5e7eb"] }, ART = {
    berry: ["Berry", 1, '<circle cx="50" cy="58" r="38" fill="#ea580c"/><path d="M50 22L30 8L46 10L50 0L56 10L72 8Z" fill="#166534"/><circle cx="36" cy="48" r="7" fill="#fdba74"/>'],
    drop: ["Water drop", 1.25, '<path d="M50 4C70 40 86 56 86 78A36 36 0 0 1 14 78C14 56 30 40 50 4Z" fill="#0369a1" transform="scale(1 0.86)"/>'],
    fishy: ["Fish", 0.6, '<path d="M4 50C24 6 66 6 78 44L98 14V86L78 56C66 94 24 94 4 50Z" fill="#c2570c"/><circle cx="24" cy="40" r="5" fill="#ffffff"/>'] };
  function firsts(o) { var r = {}; Object.keys(o).forEach(function (k) { r[k] = o[k][0]; }); return r; }
  set("object", "s2", "Second series", { fits: twoUp, v: { col: "Clustered Column", line: "Line" }, d: "col" });
  set("object", "a2", "Axis of the second series", { fits: twoUp, v: { p: "Primary Axis", s: "Secondary Axis" }, d: "p" });
  set("object", "x2", "Title of the secondary axis", { fits: function (p) { return twoUp(p) && p.ad && p.ad.a2 === "s"; }, text: 40 });
  set("object", "gw", "Gap Width", { fits: isCol, num: [0, 500, 10, "%"], d: 219 });
  set("object", "ov", "Series Overlap", { fits: twoUp, num: [-100, 100, 10, "%"], d: -27 });
  set("object", "pf", "Picture in the columns", { fits: isCol, v: firsts(ART) });
  set("object", "pm", "How to fill", { fits: function (p) { return isCol(p) && p.ad && p.ad.pf; }, v: { stretch: "Stretch", stack: "Stack", scale: "Stack and Scale with 1" }, d: "stretch" });
  set("object", "hl", "Colour one column", { fits: isCol, v: { 1: "Column 1", 2: "Column 2", 3: "Column 3", 4: "Column 4", 5: "Column 5", 6: "Column 6" } });
  set("object", "pb", "Plot Area fill", { fits: isCol, v: firsts(AREA) });
  set("object", "cb", "Chart Area fill", { fits: isCol, v: firsts(AREA) });
  set("object", "gr", "Chart gridlines", { fits: isCol, v: { on: "on", off: "off" }, d: "on" });
  var PLOTKEYS = ["s2", "a2", "gw", "ov", "pf", "hl", "pb", "gr", "cb"];
  old.isPlot = M.isPlot; old.plot = M.plot;
  function mine(o) { return isCol(o) && o.ad && PLOTKEYS.some(function (k) { return o.ad[k] !== undefined; }); }
  M.isPlot = function (o) { return old.isPlot(o) || mine(o); };
  M.plot = function (k) {   // k: see plot() in js/powerpoint-igcse.js
    var o = k.o, a = o.ad;
    if (!mine(o)) { return old.plot(k); }
    var one = function (l) { return k.nums.map(function (r) { return r.filter(function (v, j) { return l(j); }); }); }, second = a.a2 === "s" && k.nums[0].length > 1, line = a.s2 === "line", A = M.axisOf(o, one(function (j) { return j !== 1 || !second; })), B = second ? M.axisOf({ chart: "column", data: o.data }, one(function (j) { return j === 1; })) : A;
    var em = k.em, wide = function (l) { return Math.max.apply(null, l.map(function (t) { return k.wide(String(t), em); })); }, x0 = (o.vt ? 0.95 : 0.25) + wide(A.marks) + 0.15, x1 = k.w - (second ? 0.35 + wide(B.marks) + (a.x2 ? 0.8 : 0) : 0.2), top = k.top + (o.lab ? 0.85 : 0.35), end = k.end, lowY = end - 0.12, band, under, out = k.out;
    if (o.ct) { end -= 0.85; }
    band = (x1 - x0) / k.rows.length; under = k.under(band);
    end -= Math.max.apply(null, under.map(function (l) { return l.length; })) * 0.76 + 0.1;
    var up = function (v, S) { return end - (Math.max(S.lo, Math.min(S.hi, v)) - S.lo) / (S.hi - S.lo) * (end - top); }, path = function (cls, d, more) { out.push('<path class="' + cls + '" d="' + d + '"' + (more || "") + "/>"); };
    if (a.cb) { out.unshift('<rect width="' + N(o.w) + '" height="' + N(o.h) + '" fill="' + AREA[a.cb][1] + '"/>'); }
    if (a.pb) { out.push('<rect x="' + N(x0) + '" y="' + N(top) + '" width="' + N(x1 - x0) + '" height="' + N(end - top) + '" fill="' + AREA[a.pb][1] + '"/>'); }
    A.marks.forEach(function (v, i) { if (!i || a.gr !== "off") { path("ppt-gridline" + (i ? "" : " is-axis"), "M" + N(x0) + " " + N(up(v, A)) + "H" + N(x1)); } k.txt(x0 - 0.15, up(v, A) + em * 0.36, String(v), "end"); });
    if (second) { B.marks.forEach(function (v) { k.txt(x1 + 0.15, up(v, B) + em * 0.36, String(v), "start"); }); }
    var cols = k.names.map(function (x, j) { return j; }).filter(function (j) { return !(line && j === 1); }), n = cols.length, gap = (a.gw === undefined ? 219 : a.gw) / 100, lap = (a.ov === undefined ? -27 : a.ov) / 100, bar = band / (gap + n - (n - 1) * lap), pts = [];
    k.nums.forEach(function (r, i) {
      cols.forEach(function (j, z) {
        var v = r[j], S = j === 1 ? B : A, x = x0 + band * i + bar * gap / 2 + z * bar * (1 - lap), y, h, art = a.pf && j === 0 && ART[a.pf], t, high, box = second && j === 1 ? bar : bar;
        if (v === null) { return; }
        y = up(v, S); h = end - y;
        if (art && h > 0.01) {
          high = a.pm === "stack" ? bar * art[1] : a.pm === "scale" ? h / Math.max(1, v - S.lo) : h;
          out.push('<svg x="' + N(x) + '" y="' + N(y) + '" width="' + N(bar) + '" height="' + N(h) + '" viewBox="0 0 ' + N(bar) + " " + N(h) + '" preserveAspectRatio="none" style="overflow:hidden">');
          for (t = h; t > 0.01 && high > 0.1; t -= high) { out.push('<svg x="0" y="' + N(t - high) + '" width="' + N(bar) + '" height="' + N(high) + '" viewBox="0 0 100 100" preserveAspectRatio="' + (a.pm === "scale" ? "xMidYMid meet" : "none") + '">' + art[2] + "</svg>"); }
          out.push("</svg>");
        } else if (h > 0.004) { out.push('<rect class="ppt-c' + (j + 1) + '" x="' + N(x) + '" y="' + N(y) + '" width="' + N(box) + '" height="' + N(h) + '"' + (a.hl && j === 0 ? ' style="fill:' + (Number(a.hl) === i + 1 ? "#c2410c" : "#94a3b8") + '"' : "") + "/>"); }
        if (o.lab) { k.txt(x + bar / 2, y - 0.2, N(v), "middle"); }
      });
      if (line && r[1] !== null && r[1] !== undefined) { pts.push([x0 + band * (i + 0.5), up(r[1], B), r[1]]); }
      under[i].forEach(function (t, j) { k.txt(x0 + band * (i + 0.5), end + 0.72 + j * 0.76, t, "middle"); });
    });
    if (pts.length) {
      path("ppa-serline", "M" + pts.map(function (p) { return N(p[0]) + " " + N(p[1]); }).join("L"));
      pts.forEach(function (p) { out.push('<circle class="ppt-c2" cx="' + N(p[0]) + '" cy="' + N(p[1]) + '" r="0.16"/>'); if (o.lab) { k.txt(p[0], p[1] - 0.35, N(p[2]), "middle"); } });
    }
    if (o.ct) { k.txt((x0 + x1) / 2, lowY, k.cut(o.ct, x1 - x0, em), "middle"); }
    [[o.vt, 0.75, -90], [second && a.x2, k.w - 0.3, -90]].forEach(function (t) { if (t[0]) { var y = N((top + end) / 2); out.push('<text x="' + N(t[1]) + '" y="' + y + '" font-size="' + N(em) + '" text-anchor="middle" transform="rotate(' + t[2] + " " + N(t[1]) + " " + y + ')">' + esc(k.cut(t[0], end - top + 1.2, em)) + "</text>"); } });
  };
  old.axisWords = M.axisWords;
  M.axisWords = function (o) { var a = o.ad || {}; return old.axisWords(o) + (a.s2 === "line" ? "; the second series is a line" : "") + (a.a2 === "s" ? "; the second series uses the secondary axis" + (a.x2 ? ", " + a.x2 : "") : "") + (a.hl ? "; column " + a.hl + " has another colour" : ""); };
  pane("combo", "Combo Chart", "Change Chart Type: Combo", { on: "object", fits: twoUp, keys: ["s2", "a2", "x2"], none: "Open a slide with a column chart that has two series." });
  pane("series", "Format Series", "Format Data Series", { on: "object", fits: isCol, keys: ["gw", "ov", "pf", "pm", "hl"], none: "There is no column chart on this slide." });
  pane("areas", "Format Areas", "Format Plot Area and Chart Area", { on: "object", fits: isCol, keys: ["pb", "cb", "gr"], none: "There is no column chart on this slide." });

  /* ---------- 6. Data from other files ---------- */
  function isSheet(p) { return p.pic === "sheet"; }
  set("deck", "fl", "Excel files", { free: true });
  set("deck", "wf", "Other files", { free: true });
  set("deck", "op", "Presentations", { free: true });
  set("deck", "wo", "Word outlines", { free: true });
  set("deck", "pi", "Picture files", { free: true });
  set("object", "xd", "Cells", { fits: function () { return false; }, free: true });
  set("object", "xm", "Kind of object", { fits: function () { return false; }, v: { embed: "Embedded", link: "Linked", pic: "Picture" }, d: "embed" });
  set("object", "xf", "Source file", { fits: function () { return false; }, text: 60 });
  set("object", "xi", "Display as icon", { fits: isSheet, tick: true });
  set("object", "xu", "Update", { fits: function (p) { return isSheet(p) && p.ad && p.ad.xm === "link"; }, v: { auto: "Automatic", man: "Manual" }, d: "auto" });
  set("object", "pl", "How the picture was inserted", { fits: function () { return false; }, v: { ins: "Insert", link: "Link to File", both: "Insert and Link" }, d: "ins" });
  function gridHtml(cells, cls) { return '<span class="ppa-grid ' + (cls || "") + '" style="grid-template-columns:repeat(' + cells[0].length + ',1fr)">' + cells.map(function (r, i) { return r.map(function (c) { return '<span class="' + (i ? "" : "is-head") + (/^[\d.,% ]+$/.test(c) ? " is-num" : "") + '">' + esc(c) + "</span>"; }).join(""); }).join("") + "</span>"; }
  own("sheet", "Worksheet", 16, 6, function (p) {
    var a = p.ad || {}, name = a.xf || "Worksheet", word = /\.docx$/.test(name);
    if (a.xi || !a.xd) { return '<svg viewBox="0 0 100 100"><path d="M26 6H62L78 22V70H26Z" fill="#ffffff" stroke="#475569" stroke-width="3"/><path d="M62 6V22H78" fill="none" stroke="#475569" stroke-width="3"/><rect x="16" y="32" width="38" height="28" fill="' + (word ? "#1d4ed8" : "#15803d") + '"/><text x="35" y="53" font-size="21" font-weight="700" text-anchor="middle" fill="#ffffff">' + (word ? "W" : "X") + '</text><text x="50" y="90" font-size="' + Math.min(15, 165 / name.length) + '" text-anchor="middle" fill="#1f2937">' + esc(name) + "</text></svg>"; }
    return gridHtml(a.xd);
  });
  SAY.sheet = function (p) { var a = p.ad || {}; return a.xi || !a.xd ? "Icon of the file " + a.xf : "Table from " + (a.xf || "Excel") + ": " + a.xd.map(function (r) { return r.join(", "); }).join("; "); };
  function linkState(p, ad) { var f = get(ad, "fl") || {}, n = p.ad.xf; return f[n] ? p.ad.xd && !same(f[n], p.ad.xd) ? "old" : "ok" : (get(ad, "wf") || []).indexOf(n) >= 0 ? "ok" : "lost"; }
  function linksOf(slides) { var l = []; slides.forEach(function (s, i) { s.pics.forEach(function (p, k) { if (isSheet(p) && p.ad && p.ad.xm === "link") { l.push([i, k, p]); } }); }); return l; }
  function putFile(s, name, cells, how, icon) {   // how: table, embed or link
    var P = ppt(), t, i, w, h;
    if (how === "table") { t = P.insertTable(s, cells[0].length, cells.length); i = t.pics.length - 1; return P.withPics(t, t.pics.map(function (p, k) { return k === i ? P.picWith(p, { table: cells }) : p; })); }
    t = P.insertPic(s, "sheet"); i = t.pics.length - 1;
    w = icon || !cells ? 5 : Math.min(29, cells[0].length * 6.6); h = icon || !cells ? 5 : Math.min(12, cells.length * 1.5);
    return P.withPics(t, t.pics.map(function (p, k) { return k === i ? P.picWith(p, { w: w, h: h, x: (33.87 - w) / 2, y: 5.6, ad: { xd: cells || null, xf: name, xm: how, xi: !!icon || !cells } }) : p; }));
  }
  function updateLinks(slides, ad, at, k) { var f = get(ad, "fl") || {}; return slides.map(function (s, i) { return s.pics.some(isSheet) && (at === undefined || at === i) ? ppt().withPics(s, s.pics.map(function (p, j) { return isSheet(p) && p.ad && p.ad.xm === "link" && f[p.ad.xf] && p.ad.xd && (k === undefined || k === j) ? setObj(p, { xd: f[p.ad.xf] }) : p; })) : s; }); }
  function changeSource(slides, i, k, name, ad) { return slides.map(function (s, n) { return n === i ? changePic(s, k, { xf: name, xd: (get(ad, "fl") || {})[name] || s.pics[k].ad.xd }) : s; }); }
  function gridEdit(a, body, cells, words, put) {
    var g = a.elx("div", "ppa-cells ppa-wide");
    g.style.gridTemplateColumns = "2rem repeat(" + cells[0].length + ", minmax(0, 1fr))";
    g.appendChild(a.elx("span"));
    cells[0].forEach(function (x, c) { g.appendChild(a.elx("span", "is-letter", "ABCDEF".charAt(c))); });
    cells.forEach(function (r, i) { g.appendChild(a.elx("span", "is-letter", String(i + 1))); r.forEach(function (x, c) { var e = a.input("text", x, { maxLength: 30 }), n = "ABCDEF".charAt(c) + (i + 1); e.setAttribute("aria-label", "Cell " + n); e.setAttribute("data-set", "cell" + n); e.onchange = function () { var l = cells.map(function (q) { return q.slice(); }); l[i][c] = e.value.trim(); put(l, "Cell " + n + ": " + (e.value.trim() || "empty") + "." + words); }; g.appendChild(e); }); });
    body.appendChild(g);
  }
  pane("paste", "Paste Special", "Paste Special", {
    on: "slide", hint: "The cells of the Excel file are copied. Choose how to paste them.",
    draw: function (a, body) {
      var fl = get(a.deck(), "fl") || {}, cfg = a.kit.cfg, names = Object.keys(fl), f, how, icon, v;
      f = a.field(body, "Copied from", a.select(names.map(function (n) { return [n, n]; }), cfg._f || names[0])); f.setAttribute("data-set", "pastefile"); f.onchange = function () { cfg._f = f.value; a.again(); };
      how = a.field(body, "Paste as", a.select([["table", "Table"], ["embed", "Microsoft Excel Worksheet Object"], ["link", "Paste link: Worksheet Object"]], cfg._h || "table")); how.setAttribute("data-set", "pastehow"); how.onchange = function () { cfg._h = how.value; };
      icon = a.control(body, "xi", false, function () { /* read on OK */ });
      v = a.elx("div", "ppa-wide"); v.innerHTML = gridHtml(fl[f.value || names[0]], "is-view"); body.appendChild(v);
      a.btn(a.row(body), "OK", function () { onSlide(a, function (s) { return putFile(s, f.value, fl[f.value], how.value, icon.checked); }, f.value + (how.value === "table" ? " is a table of the slide now." : how.value === "embed" ? " is embedded: the slide has its own copy." : " is linked: the slide shows the file.")); }, "pasteok");
    }
  });
  pane("object", "Object", "Insert Object: Create from file", {
    on: "slide", hint: "Choose a file. It can be an Excel workbook or a Word document.",
    draw: function (a, body) {
      var ad = a.deck(), fl = get(ad, "fl") || {}, names = Object.keys(fl).concat(get(ad, "wf") || []), f, link, icon, t;
      f = a.field(body, "File", a.select(names.map(function (n) { return [n, n]; }), a.kit.cfg._f || names[0])); f.setAttribute("data-set", "objfile"); f.onchange = function () { a.kit.cfg._f = f.value; };
      t = a.elx("label", "ppa-tick"); link = a.input("checkbox", false); link.setAttribute("data-set", "objlink"); t.appendChild(link); t.appendChild(a.elx("span", null, "Link")); body.appendChild(t);
      icon = a.control(body, "xi", false, function () { /* read on OK */ });
      a.btn(a.row(body), "OK", function () { onSlide(a, function (s) { return putFile(s, f.value, fl[f.value] || null, link.checked ? "link" : "embed", icon.checked); }, f.value + " is on the slide."); }, "objok");
    }
  });
  pane("sheet", "Open Worksheet", "The worksheet in Excel", {
    on: "object", fits: function (p) { return isSheet(p) && p.ad && p.ad.xd; }, none: "There is no worksheet on this slide.",
    draw: function (a, body, i) {
      var p = a.here().pics[i], ad = a.deck(), fl = get(ad, "fl") || {}, n;
      if (!p || !isSheet(p) || !p.ad || !p.ad.xd) { return; }
      n = p.ad.xf;
      if (p.ad.xm === "pic") { body.appendChild(a.elx("p", "ppa-hint", "The link is broken. This is only a picture now, so you cannot open it.")); }
      else if (p.ad.xm === "link") {
        if (!fl[n]) { body.appendChild(a.elx("p", "ppa-hint", "The linked file isn't available: " + n + ".")); }
        else { body.appendChild(a.elx("p", "ppa-hint", "You are in the file " + n + ". Change a cell. Then update the link in the box Links.")); gridEdit(a, body, fl[n], " The Excel file is saved.", function (l, w) { var o = Object.assign({}, fl); o[n] = l; a.putDeck({ fl: o }, w); }); }
      } else { body.appendChild(a.elx("p", "ppa-hint", "This copy is inside the presentation. The file " + n + " does not change.")); gridEdit(a, body, p.ad.xd, "", function (l, w) { a.obj(i, { xd: l }, w); }); }
    }
  });
  pane("svgicon", "Object Format", "Format Object", { on: "object", fits: isSheet, keys: ["xi"], none: "There is no worksheet on this slide." });
  var STATE = { ok: "OK", old: "the file has new numbers", lost: "file not found" };
  pane("links", "Links", "Edit Links to Files", {
    on: "deck",
    draw: function (a, body) {
      var ad = a.deck(), st = a.st(), l = linksOf(st.slides), cfg = a.kit.cfg, who, x, row, names = Object.keys(get(ad, "fl") || {}).concat(get(ad, "wf") || []), src;
      if (!l.length) { body.appendChild(a.elx("p", "ppa-hint", "This presentation has no links to files.")); return; }
      who = a.field(body, "Link", a.select(l.map(function (y, i) { return [i, "Slide " + (y[0] + 1) + ": " + y[2].ad.xf + " (" + STATE[linkState(y[2], ad)] + ")"]; }), l[cfg._l] ? cfg._l : 0)); who.setAttribute("data-set", "linkwho"); who.parentNode.classList.add("ppa-wide"); who.onchange = function () { cfg._l = Number(who.value); a.again(); };
      x = l[cfg._l] || l[0];
      a.control(body, "xu", get(x[2].ad, "xu"), function (v) { putAt({ xu: v }, "Update: " + wordOf("xu", v) + "."); });
      function putAt(c, w) { a.putSlides(st.slides.map(function (s, i) { return i === x[0] ? changePic(s, x[1], c) : s; }), w); }
      src = a.field(body, "New source file", a.select(names.map(function (n) { return [n, n]; }), names[0])); src.setAttribute("data-set", "linksrc");
      row = a.row(body);
      a.btn(row, "Update Now", function () { if (linkState(x[2], ad) === "lost") { a.say("The file " + x[2].ad.xf + " is not there. Use Change Source.", true); return; } a.putSlides(updateLinks(st.slides, ad, x[0], x[1]), "The slide has the numbers of the file now."); });
      a.btn(row, "Change Source", function () { a.putSlides(changeSource(st.slides, x[0], x[1], src.value, ad), "The link goes to " + src.value + " now."); });
      a.btn(row, "Break Link", function () { putAt({ xm: "pic", xu: null }, "The link is broken. The slide keeps a picture of the numbers."); });
    }
  });
  pane("picfile", "Pictures", "Insert Picture", {
    on: "slide",
    draw: function (a, body) {
      var l = get(a.deck(), "pi") || [], P = ppt(), f = a.field(body, "File", a.select(l.map(function (k) { return [k, k + ".png"]; }), l[0])), row, names = SET.pl.v;
      f.setAttribute("data-set", "picfile"); row = a.row(body);
      Object.keys(names).forEach(function (k) { a.btn(row, names[k], function () { onSlide(a, function (s) { var t = P.insertPic(s, f.value); return changePic(t, t.pics.length - 1, { pl: k }); }, f.value + ".png is on the slide: " + names[k] + "."); }); });
    }
  });
  function readRaw(list, keep) { return ppt().startSlides({ slides: list }).map(function (s) { return setSlide(Object.assign({}, s, { from: -1 }), { kf: keep ? true : null }); }); }
  set("slide", "kf", "Keep source formatting", { tick: true });
  function reuse(slides, at, file, which, keep) {   // which: numbers from 1. They come after slide "at"
    var raw = which.map(function (n) { var o = Object.assign({}, file[n - 1]); if (!keep) { o.skin = slides[0].skin; } return o; });
    return slides.slice(0, at).concat(readRaw(raw, keep), slides.slice(at));
  }
  function fromOutline(slides, at, rows) {
    var l = [];
    rows.forEach(function (r) { if (r[1] === 1) { l.push({ layout: "content", title: r[0], body: [], skin: slides[0].skin }); } else if (r[1] && l.length) { l[l.length - 1].body.push(r[1] > 2 ? { t: r[0], f: "lv:1" } : r[0]); } });
    return slides.slice(0, at).concat(readRaw(l), slides.slice(at));
  }
  pane("reuse", "Reuse Slides", "Reuse Slides", {
    on: "slide", hint: "The new slide comes after the slide that is open.",
    draw: function (a, body) {
      var op = get(a.deck(), "op") || {}, cfg = a.kit.cfg, names = Object.keys(op), f, keep, t, row;
      f = a.field(body, "Insert slide from", a.select(names.map(function (n) { return [n, n]; }), cfg._o || names[0])); f.setAttribute("data-set", "reusefile"); f.onchange = function () { cfg._o = f.value; a.again(); };
      t = a.elx("label", "ppa-tick"); keep = a.input("checkbox", cfg._keep); keep.setAttribute("data-set", "reusekeep"); keep.onchange = function () { cfg._keep = keep.checked; }; t.appendChild(keep); t.appendChild(a.elx("span", null, "Keep source formatting")); body.appendChild(t);
      function add(which, words) { var at = a.st().at; a.kit.setSlides(reuse(a.st().slides, at + 1, op[f.value], which, keep.checked)); a.kit.goTo(at + which.length); a.say(words); a.again(); }
      row = a.row(body);
      op[f.value].forEach(function (s, i) { a.btn(row, (i + 1) + ". " + s.title, function () { add([i + 1], "The slide " + s.title + " is in your presentation."); }, "reuse" + i); });
      a.btn(a.row(body), "Insert All Slides", function () { add(op[f.value].map(function (s, i) { return i + 1; }), "All the slides are in your presentation."); });
    }
  });
  pane("outline", "Slides from Outline", "Slides from Outline", {
    on: "slide", hint: "Word file: each Heading 1 makes a slide. Heading 2 becomes a bullet. Normal text is left out.",
    draw: function (a, body) {
      var wo = get(a.deck(), "wo") || {}, names = Object.keys(wo), f = a.field(body, "Word file", a.select(names.map(function (n) { return [n, n]; }), names[0])), v = a.elx("ul", "ppa-list ppa-outline");
      f.setAttribute("data-set", "outfile");
      function view() { v.textContent = ""; wo[f.value].forEach(function (r) { v.appendChild(a.elx("li", "is-h" + r[1], (r[1] ? "Heading " + r[1] : "Normal") + ": " + r[0])); }); }
      f.onchange = view; view(); body.appendChild(v);
      a.btn(a.row(body), "Insert", function () { var at = a.st().at; a.kit.setSlides(fromOutline(a.st().slides, at + 1, wo[f.value])); a.kit.goTo(at + 1); a.say("The headings are slides now."); a.again(); }, "outok");
    }
  });
  STEPS.push(function (l) {
    var one = function (n, f) { return function (slides, ad) { return slides.map(function (s, i) { return i === n - 1 ? f(s, ad) : s; }); }; }, m, HOW = { "Table": "table", "Worksheet Object": "embed", "Link": "link" }, sheetAt = function (s) { return s.pics.map(isSheet).lastIndexOf(true); };
    if ((m = /^\[Paste Special, slide (\d+): (.+?) as (Table|Worksheet Object|Link)(, Icon)?\]$/.exec(l))) { return one(m[1], function (s, ad) { return putFile(s, m[2], get(ad, "fl")[m[2]], HOW[m[3]], !!m[4]); }); }
    if ((m = /^\[Insert Object, slide (\d+): ([^,]+)(, Link)?(, Icon)?\]$/.exec(l))) { return one(m[1], function (s, ad) { return putFile(s, m[2], (get(ad, "fl") || {})[m[2]] || null, m[3] ? "link" : "embed", !!m[4]); }); }
    if ((m = /^\[Worksheet, slide (\d+): ([A-F])(\d) = (.*)\]$/.exec(l))) { return one(m[1], function (s) { var k = sheetAt(s), c = s.pics[k].ad.xd.map(function (r) { return r.slice(); }); c[m[3] - 1]["ABCDEF".indexOf(m[2])] = m[4]; return changePic(s, k, { xd: c }); }); }
    if ((m = /^\[Delete the worksheet, slide (\d+)\]$/.exec(l))) { return one(m[1], function (s) { return ppt().withPics(s, s.pics.filter(function (p) { return !isSheet(p); })); }); }
    if (l === "[Update Links]") { return function (slides, ad) { return updateLinks(slides, ad); }; }
    if ((m = /^\[Break Link, slide (\d+)\]$/.exec(l))) { return one(m[1], function (s) { return changePic(s, sheetAt(s), { xm: "pic", xu: null }); }); }
    if ((m = /^\[Change Source, slide (\d+): (.+)\]$/.exec(l))) { return function (slides, ad) { return changeSource(slides, m[1] - 1, sheetAt(slides[m[1] - 1]), m[2], ad); }; }
    if ((m = /^\[Insert (\w+)\.png, slide (\d+): (Insert|Link to File|Insert and Link)\]$/.exec(l))) { return one(m[2], function (s) { var t = ppt().insertPic(s, m[1]); return changePic(t, t.pics.length - 1, { pl: fromWord("pl", m[3]) }); }); }
    if ((m = /^\[Reuse Slides after slide (\d+): (.+?), slides? ([\d, ]+)(; Keep source formatting)?\]$/.exec(l))) { return function (slides, ad) { return reuse(slides, Number(m[1]), get(ad, "op")[m[2]], m[3].split(", ").map(Number), !!m[4]); }; }
    if ((m = /^\[Slides from Outline after slide (\d+): (.+)\]$/.exec(l))) { return function (slides, ad) { return fromOutline(slides, Number(m[1]), get(ad, "wo")[m[2]]); }; }
    return null;
  });
  M.checks.sheet = function (c, st) {   // "file", "mode", "icon", "cell": ["B3", "12"], "fresh": the numbers of the file, "only": no other worksheet on the slide
    var s = st.slides[c.slide - 1], l = s ? s.pics.filter(isSheet) : [], hit = l.filter(function (p) { return !c.file || p.ad && p.ad.xf === c.file; }), p, m;
    if (!l.length) { return c.gone ? "" : "There is no worksheet on slide " + c.slide + " yet"; }
    if (c.gone) { return "There is still a worksheet on slide " + c.slide; }
    if (!hit.length) { return "The worksheet on slide " + c.slide + " comes from " + (l[0].ad && l[0].ad.xf) + ". It should come from " + c.file; }
    if (c.only && l.length > 1) { return "There is more than one worksheet on slide " + c.slide; }
    p = hit[hit.length - 1];
    if (c.mode && get(p.ad, "xm") !== c.mode) { return "The worksheet is " + { embed: "embedded", link: "linked", pic: "only a picture" }[get(p.ad, "xm")] + ". It should be " + { embed: "embedded", link: "linked", pic: "a picture without a link" }[c.mode]; }
    if (typeof c.icon === "boolean" && !!p.ad.xi !== c.icon) { return c.icon ? "The file does not show as an icon" : "The file shows as an icon, not as a table"; }
    if (c.cell) { m = p.ad.xd && p.ad.xd[c.cell[0].slice(1) - 1]["ABCDEF".indexOf(c.cell[0].charAt(0))]; if (String(m).trim() !== c.cell[1]) { return "Cell " + c.cell[0] + " of the worksheet is " + (m || "empty") + ". It should be " + c.cell[1]; } }
    if (c.fresh && linkState(p, deckAd(st)) !== "ok") { return linkState(p, deckAd(st)) === "old" ? "The worksheet on slide " + c.slide + " still has the old numbers" : "The file " + p.ad.xf + " is not found"; }
    return "";
  };

  /* ---------- 7. Animation ---------- */
  /* "tl" of a slide is the list in the Animation Pane: [{w: the object, t: the effect, s: click, with or after, d: Delay, u: Duration, a: After animation, g: what comes together, x: length of a path in cm}].
     A slide with "tl" is played here, and not by js/powerpoint-course.js. What the basic course calls an animation ("an") is not used then */
  var FX = { appear: ["Appear", "Entrance", 0], fade: ["Fade", "Entrance", 0.5], fly: ["Fly In", "Entrance", 0.5], wipe: ["Wipe", "Entrance", 0.5], zoom: ["Zoom", "Entrance", 0.5],
    pulse: ["Pulse", "Emphasis", 0.5], spin: ["Spin", "Emphasis", 2], grow: ["Grow/Shrink", "Emphasis", 2], color: ["Fill Color", "Emphasis", 1],
    gone: ["Disappear", "Exit", 0], out: ["Fade Out", "Exit", 0.5], flyout: ["Fly Out", "Exit", 0.5],
    right: ["Line Right", "Motion Paths", 2], left: ["Line Left", "Motion Paths", 2], up: ["Line Up", "Motion Paths", 2], down: ["Line Down", "Motion Paths", 2], arc: ["Arc", "Motion Paths", 2], loop: ["Loop", "Motion Paths", 2] };
  var STARTED = { click: "On Click", "with": "With Previous", after: "After Previous" }, AFTER = { dim: "Grey", hide: "Hide After Animation", next: "Hide on Next Mouse Click" }, GROUPS = { para: "By Paragraph", series: "By Series", cat: "By Category" };
  function isPath(t) { return FX[t][1] === "Motion Paths"; }
  function tidyTl(l) {
    if (!Array.isArray(l)) { return null; }
    l = l.filter(function (e) { return e && FX[e.t] && e.w; }).map(function (e) {
      var o = { w: String(e.w), t: e.t, s: STARTED[e.s] ? e.s : "click", d: Math.round(Math.max(0, Math.min(30, Number(e.d) || 0)) * 100) / 100, u: Math.round(Math.max(0, Math.min(30, e.u === undefined || e.u === null || e.u === "" ? FX[e.t][2] : Number(e.u) || 0)) * 100) / 100 };
      if (AFTER[e.a]) { o.a = e.a; }
      if (GROUPS[e.g]) { o.g = e.g; }
      if (isPath(e.t)) { o.x = Math.round(Math.max(1, Math.min(30, Number(e.x) || 8)) * 10) / 10; }
      return o;
    });
    return l.length ? l : null;
  }
  set("slide", "tl", "Animations", { free: true });
  set("slide", "mo", "Morph", { tick: true });
  set("slide", "md", "Morph duration", { num: [0.5, 10, 0.25, " s"], d: 2 });
  set("slide", "me", "Morph effect", { v: { obj: "Objects", word: "Words", chr: "Characters" }, d: "obj" });
  function namesOn(s) { return s.pics.map(function (p) { return ppt().objName(p); }).concat((s.text.body || "").trim() ? ["Content"] : [], (s.text.title || "").trim() ? ["Title"] : []); }
  function tlOf(s) { var n = namesOn(s); return (tidyTl(s.ex.ad && s.ex.ad.tl) || []).filter(function (e) { return n.indexOf(e.w) >= 0; }); }
  function partsOf(s, e) {   // [part number or -1 for the whole thing]
    var p, n;
    if (e.g === "para" && e.w === "Content") { return ppt().pointsOf(s, "body").map(function (x, i) { return i; }); }
    p = s.pics.filter(function (q) { return ppt().objName(q) === e.w; })[0];
    if (!p || !p.chart || e.g !== "series" && e.g !== "cat") { return [-1]; }
    n = e.g === "series" ? p.data[0].length - 1 : p.data.length - 1;
    return Array.apply(null, Array(n)).map(function (x, i) { return i; });
  }
  M.timeline = function (s) {   // the clicks of a slide: [{fx: [[effect, part, start time in ms]], words}], with .first for what starts by itself
    var l = tlOf(s), out = [], cur, at = 0, end = 0;
    if (!l.length) { return null; }
    out.tl = true; cur = out.first = { fx: [], words: "" };
    l.forEach(function (e) {
      partsOf(s, e).forEach(function (part, i) {
        var how = i && e.s === "with" ? "click" : e.s;
        if (how === "click") { cur = { fx: [], words: "" }; out.push(cur); at = end = 0; } else if (how === "after") { at = end; }
        cur.fx.push([e, part, (at + e.d) * 1000]);
        cur.words += (cur.words ? ", " : "") + sayWho(s, e, part) + ": " + FX[e.t][0];
        end = Math.max(end, at + e.d + e.u);
      });
    });
    return out;
  };
  function sayWho(s, e, part) {
    var p = s.pics.filter(function (q) { return ppt().objName(q) === e.w; })[0];
    if (e.w === "Content" && part >= 0) { return s.text.body.split("\n").filter(function (x) { return x.trim(); })[part] || e.w; }
    return p && p.chart && part >= 0 ? e.g === "series" ? p.data[0][part + 1] : p.data[part + 1][0] : p && p.text ? p.text.replace(/\n/g, " ") : p && p.alt ? p.alt : e.w;
  }
  function elsOf(root, s, e, part) {
    var i = s.pics.map(function (p) { return ppt().objName(p); }).indexOf(e.w), box, p, bars, seen = {};
    if (i < 0) { box = root.querySelector(".ppt-box-" + (e.w === "Title" ? "title" : "body")); return !box ? [] : part < 0 ? [box] : (ppt().pointsOf(s, "body")[part] || []).map(function (n) { return box.querySelectorAll(".ppt-line")[n]; }).filter(Boolean); }
    box = Array.prototype.filter.call(root.children, function (x) { return x.classList.contains("ppt-pic"); })[i];
    if (!box || part < 0) { return box ? [box] : []; }
    p = s.pics[i];
    bars = Array.prototype.slice.call(box.querySelectorAll('[class*="ppt-c"]')).filter(function (x) { return /(^| )ppt-c\d/.test(x.getAttribute("class")); });
    if (p.leg) { bars = bars.slice(p.data[0].length - 1); }
    return bars.filter(function (x) { var c = Number(/ppt-c(\d)/.exec(x.getAttribute("class"))[1]) - 1; seen[c] = (seen[c] === undefined ? -1 : seen[c]) + 1; return e.g === "series" ? c === part : seen[c] === part; });
  }
  var KEEP = [], timers = [];   // KEEP: what each thing looks like now: [element, {hide, x, y, r, z, dim, col}]
  function lookOf7(el) { var k = KEEP.filter(function (x) { return x[0] === el; })[0]; if (!k) { k = [el, { x: 0, y: 0, r: 0, z: 1 }]; KEEP.push(k); } return k[1]; }
  function dress7(el) {
    var k = lookOf7(el), svg = el.ownerSVGElement, rot = el.classList.contains("ppa-d3-rot") ? "perspective(60cqw) rotateY(32deg) " : "";
    el.style.visibility = k.hide ? "hidden" : "";
    el.style.transform = k.x || k.y || k.r || k.z !== 1 ? "translate(" + k.x + (svg ? "px," : "cqw,") + k.y + (svg ? "px)" : "cqw)") + " " + rot + "rotate(" + k.r + "deg) scale(" + k.z + ")" : "";
    el.style.filter = k.dim ? "grayscale(1) opacity(0.4)" : k.col ? "hue-rotate(150deg) saturate(1.6)" : "";
    if (svg) { el.style.transformBox = "fill-box"; el.style.transformOrigin = "center"; }
  }
  function pathOf(e) { var x = e.x / 33.87 * 100, l = { right: [[0, 0], [x, 0]], left: [[0, 0], [-x, 0]], up: [[0, 0], [0, -x]], down: [[0, 0], [0, x]] }[e.t], i, a; if (l) { return l; } l = []; for (i = 0; i <= 24; i++) { a = i / 24 * Math.PI * (e.t === "loop" ? 2 : 1); l.push(e.t === "loop" ? [x / 2 * Math.sin(a), x / 2 * (1 - Math.cos(a))] : [x / 2 * (1 - Math.cos(a)), -x / 3 * Math.sin(a)]); } return l; }
  function effect(el, e, run) {   // one effect on one thing. run: move it now; else only what is left after it
    var k = lookOf7(el), t = e.t, ms = run ? e.u * 1000 : 0, frames = null, was = { x: k.x, y: k.y, r: k.r, z: k.z }, tr = function (x, y, r, z) { return "translate(" + (was.x + x) + "cqw," + (was.y + y) + "cqw) rotate(" + (was.r + r) + "deg) scale(" + was.z * z + ")"; };
    if (FX[t][1] === "Entrance") { k.hide = false; k.dim = k.col = false; frames = { fade: [{ opacity: 0 }, { opacity: 1 }], fly: [{ transform: tr(0, 60, 0, 1) }, { transform: tr(0, 0, 0, 1) }], wipe: [{ clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0 0 0)" }], zoom: [{ transform: tr(0, 0, 0, 0.05), opacity: 0 }, { transform: tr(0, 0, 0, 1), opacity: 1 }] }[t]; }
    else if (t === "pulse") { frames = [{ transform: tr(0, 0, 0, 1) }, { transform: tr(0, 0, 0, 1.12), opacity: 0.6 }, { transform: tr(0, 0, 0, 1) }]; }
    else if (t === "spin") { frames = [{ transform: tr(0, 0, 0, 1) }, { transform: tr(0, 0, 360, 1) }]; }
    else if (t === "grow") { k.z = was.z * 1.5; frames = [{ transform: tr(0, 0, 0, 1) }, { transform: tr(0, 0, 0, 1.5) }]; }
    else if (t === "color") { k.col = true; }
    else if (FX[t][1] === "Exit") { k.hide = true; frames = { out: [{ opacity: 1, visibility: "visible" }, { opacity: 0, visibility: "visible" }], flyout: [{ transform: tr(0, 0, 0, 1), visibility: "visible" }, { transform: tr(0, 60, 0, 1), visibility: "visible" }] }[t]; }
    else { var p = pathOf(e), z = p[p.length - 1]; k.x = was.x + z[0]; k.y = was.y + z[1]; frames = p.map(function (q) { return { transform: tr(q[0], q[1], 0, 1) }; }); }
    dress7(el);
    if (ms && frames && el.animate) { el.animate(frames, { duration: ms, easing: frames.length > 3 ? "linear" : "ease-in-out" }); }
  }
  function later(ms, f, run) { if (run && ms) { timers.push(setTimeout(f, ms)); } else { f(); } }
  function stop7() { timers.forEach(clearTimeout); timers = []; }
  function playClick(root, s, c, run) {
    c.fx.forEach(function (x) { later(x[2], function () { elsOf(root, s, x[0], x[1]).forEach(function (el) { effect(el, x[0], run); if (x[0].a === "hide") { later(x[0].u * 1000, function () { lookOf7(el).hide = true; dress7(el); }, run); } }); }, run); });
  }
  function closeClick(root, s, c) { c.fx.forEach(function (x) { if (x[0].a === "dim" || x[0].a === "next") { elsOf(root, s, x[0], x[1]).forEach(function (el) { lookOf7(el)[x[0].a === "dim" ? "dim" : "hide"] = true; dress7(el); }); } }); }   // the next click has come
  M.tlWait = function (root, s, clicks, n, run) {   // the slide as it is after n clicks. run: what starts by itself moves
    var first = {};
    stop7(); KEEP = [];
    Array.prototype.forEach.call(root.querySelectorAll(".ppt-pic, .ppt-line, .ppt-box, svg *"), function (el) { if (el.getAnimations) { el.getAnimations().forEach(function (a) { a.cancel(); }); } if (el.style.visibility || el.style.transform && !el.closest("text")) { el.style.visibility = ""; if (el.classList.contains("ppt-pic") || el.classList.contains("ppt-line") || /(^| )ppt-c\d/.test(el.getAttribute("class") || "")) { el.style.transform = ""; } } if (el.classList.contains("ppt-pic") || el.classList.contains("ppt-line")) { el.style.filter = ""; } });
    [clicks.first].concat(clicks).forEach(function (c) { c.fx.forEach(function (x) { elsOf(root, s, x[0], x[1]).forEach(function (el) { var id = [x[0].w, x[1]].join(); if (!first[id] && FX[x[0].t][1] === "Entrance") { lookOf7(el).hide = true; dress7(el); } }); first[[x[0].w, x[1]].join()] = true; }); });
    playClick(root, s, clicks.first, run && !n);
    for (var i = 0; i < n; i++) { closeClick(root, s, i ? clicks[i - 1] : clicks.first); playClick(root, s, clicks[i], false); }
  };
  M.tlBring = function (root, s, clicks, n, calm) { stop7(); M.tlWait(root, s, clicks, n, false); closeClick(root, s, n ? clicks[n - 1] : clicks.first); playClick(root, s, clicks[n], !calm); return clicks[n].words; };
  function twin(o, list) { return list.map(function (q) { return o.pic ? q.pic === o.pic : o.shape ? q.shape === o.shape && q.id === o.id : !!o.chart === !!q.chart && !!o.table === !!q.table && !q.pic && !q.shape; }).indexOf(true); }
  var shown = null;
  M.showDrawn = function (root, s, was, over, calm, note) {   // after a slide is drawn in the show
    var before = shown, a = (!over && s && s.ex.ad) || {}, t = !over && s && M.timeline(s);
    shown = over ? null : s;
    if (over || !was) { return; }
    if (t && t.first.fx.length) { if (calm) { note.textContent = "Moves by itself: " + t.first.words + ". Your device asks for less movement, so it is done at once."; } else { M.tlWait(root, s, t, 0, true); } }
    if (!a.mo || was === "black" || !before) { return; }
    if (calm) { note.textContent = "This slide comes in with Morph. Your device asks for less movement, so it is here at once."; return; }
    Array.prototype.filter.call(root.children, function (x) { return x.classList.contains("ppt-pic"); }).forEach(function (el, i) {
      var p = s.pics[i], k = twin(p, before.pics), o = before.pics[k], q = function (v) { return v / 33.87 * 100; };
      if (!el.animate || !p) { return; }
      el.style.transformOrigin = "0 0";
      el.animate(o ? [{ transform: "translate(" + q(o.x - p.x) + "cqw," + q(o.y - p.y) + "cqw) scale(" + o.w / (p.w || 1) + "," + o.h / (p.h || 1) + ")" }, { transform: "none" }] : [{ opacity: 0 }, { opacity: 1 }], { duration: get(a, "md") * 1000, easing: "ease-in-out" });
    });
  };
  M.showDone = function () { stop7(); shown = null; };
  function marks7(s) {   // the numbers and the paths on the slide in the editor
    var n = 0, g = tlOf(s), seen = {}, svg = "";
    var h = g.map(function (e) {
      var p = s.pics.filter(function (q) { return ppt().objName(q) === e.w; })[0], c, x = p ? p.x : 0.6, y = p ? p.y : e.w === "Title" ? 1 : 5, l;
      if (e.s === "click") { n++; }
      if (p && isPath(e.t)) { c = [p.x + p.w / 2, p.y + p.h / 2]; l = pathOf(e).map(function (v) { return N(c[0] + v[0] * 0.3387) + " " + N(c[1] + v[1] * 0.3387); }); svg += '<path d="M' + l.join("L") + '" fill="none" stroke="#475569" stroke-width="0.09" stroke-dasharray="0.3 0.2"/><circle cx="' + l[0].split(" ")[0] + '" cy="' + l[0].split(" ")[1] + '" r="0.22" fill="#16a34a"/><circle cx="' + l[l.length - 1].split(" ")[0] + '" cy="' + l[l.length - 1].split(" ")[1] + '" r="0.22" fill="#dc2626"/>'; }
      seen[e.w] = (seen[e.w] || 0) + 1;
      return '<span class="ppa-num" style="left:' + N(Math.max(0, (x + (seen[e.w] - 1) * 1.4 - 0.5) / 33.87 * 100)) + "%;top:" + N(Math.max(0, (y - 0.6) / 19.05 * 100)) + '%">' + n + "</span>";
    }).join("");
    return h || svg ? '<span class="ppa-anmarks" aria-hidden="true">' + (svg ? '<svg viewBox="0 0 33.87 19.05">' + svg + "</svg>" : "") + h + "</span>" : "";
  }
  old.deckLook7 = M.deckLook;
  M.deckLook = function (root, st, slideEl, s) { old.deckLook7(root, st, slideEl, s); var g = slideEl.querySelector(":scope > .ppa-anmarks"), h = marks7(s); if (g) { g.remove(); } if (h) { slideEl.insertAdjacentHTML("beforeend", h); } };
  function tellFx(e, i) { return (i + 1) + ". " + e.w + ": " + FX[e.t][0] + (e.s === "click" ? "" : e.s === "with" ? " (with)" : " (after)"); }
  pane("anpane", "Animation Pane", "Animation Pane", {
    on: "slide",
    draw: function (a, body) {
      var s = a.here(), cfg = a.kit.cfg, l = tlOf(s), at = Math.min(cfg._fx || 0, l.length - 1), names = namesOn(s), obj, kind, row, e, who, sel, now = a.kit.at();
      if (!names.length) { body.appendChild(a.elx("p", "ppa-hint", "There is nothing on this slide to animate.")); return; }
      function put(list, words, n) { cfg._fx = n === undefined ? at : n; a.slide(a.st().at, { tl: tidyTl(list) }, words); }
      if (now && names.indexOf(ppt().objName(now)) >= 0) { cfg._an = ppt().objName(now); }
      obj = a.field(body, "Object", a.select(names.map(function (n) { var p = s.pics.filter(function (q) { return ppt().objName(q) === n; })[0]; return [n, p && p.text ? n + ": " + p.text.slice(0, 16) : n]; }), names.indexOf(cfg._an) >= 0 ? cfg._an : names[0])); obj.setAttribute("data-set", "anobj"); obj.onchange = function () { a.kit.leave(); cfg._an = obj.value; };
      kind = a.elx("select");
      ["Entrance", "Emphasis", "Exit", "Motion Paths"].forEach(function (g) { var og = a.elx("optgroup"); og.label = g; Object.keys(FX).forEach(function (k) { if (FX[k][1] === g) { var o = a.elx("option", null, FX[k][0]); o.value = k; og.appendChild(o); } }); kind.appendChild(og); });
      kind.value = cfg._ek || "fade"; a.field(body, "Effect", kind); kind.setAttribute("data-set", "aneffect"); kind.onchange = function () { cfg._ek = kind.value; };
      row = a.row(body);
      a.btn(row, "Add Animation", function () { cfg._an = obj.value; put(l.concat([{ w: obj.value, t: kind.value, s: "click" }]), FX[kind.value][0] + " for " + obj.value + ".", l.length); });
      if (!l.length) { return; }
      e = l[at];
      sel = a.field(body, "Animations on this slide", a.select(l.map(function (x, i) { return [i, tellFx(x, i)]; }), at)); sel.setAttribute("data-set", "anpick"); sel.parentNode.classList.add("ppa-wide"); sel.onchange = function () { cfg._fx = Number(sel.value); a.again(); };
      function change(c, w) { put(l.map(function (x, i) { return i === at ? Object.assign({}, x, c) : x; }), w); }
      function pick(label, opts, v, key, w) { var f = a.field(body, label, a.select(opts, v)); f.setAttribute("data-set", "an" + key); f.onchange = function () { var c = {}; c[key] = f.value; change(c, w + ": " + f.options[f.selectedIndex].text + "."); }; }
      function num(label, v, key, max, stepBy) { var f = a.field(body, label, a.input("number", v, { min: key === "x" ? 1 : 0, max: max, step: stepBy })); f.setAttribute("data-set", "an" + key); f.onchange = function () { var c = {}; c[key] = f.value; change(c, label + ": " + f.value + "."); }; }
      function pairs(o) { return Object.keys(o).map(function (k) { return [k, o[k]]; }); }
      pick("Start", pairs(STARTED), e.s, "s", "Start");
      num("Delay (s)", e.d, "d", 30, 0.25); num("Duration (s)", e.u, "u", 30, 0.25);
      if (isPath(e.t)) { num("Length of the path (cm)", e.x, "x", 30, 1); }
      pick("After animation", [["", "Don't Dim"]].concat(pairs(AFTER)), e.a || "", "a", "After animation");
      who = s.pics.filter(function (q) { return ppt().objName(q) === e.w; })[0];
      if (e.w === "Content" || who && who.chart) { pick("Effect Options", [["", "As One Object"]].concat(e.w === "Content" ? [["para", GROUPS.para]] : [["series", GROUPS.series], ["cat", GROUPS.cat]]), e.g || "", "g", "Effect Options"); }
      row = a.row(body);
      var up = a.btn(row, "Move Earlier", function () { var x = l.slice(); x.splice(at - 1, 0, x.splice(at, 1)[0]); put(x, "It comes earlier now.", at - 1); }), dn = a.btn(row, "Move Later", function () { var x = l.slice(); x.splice(at + 1, 0, x.splice(at, 1)[0]); put(x, "It comes later now.", at + 1); });
      up.disabled = !at; dn.disabled = at >= l.length - 1;
      a.btn(row, "Remove Animation", function () { put(l.filter(function (x, i) { return i !== at; }), "The animation is gone.", Math.max(0, at - 1)); }, "anremove");
      a.btn(row, "Play This Slide", function () { a.kit.runShow(a.st().at); }, "anplay");
    }
  });
  pane("morph", "Morph", "Transitions: Morph", { on: "slide", hint: "The same objects must be on the slide before. Duplicate that slide, then move or resize them here.", keys: ["mo", "md", "me"], draw: function (a, body) { a.btn(a.row(body), "Play From the Slide Before", function () { a.kit.runShow(Math.max(0, a.st().at - 1)); }, "moplay"); } });
  function byWord(o, w) { return Object.keys(o).filter(function (k) { return (Array.isArray(o[k]) ? o[k][0] : o[k]) === w; })[0]; }
  function fxWords(words, e) {
    words.forEach(function (w) {
      var m;
      if (byWord(STARTED, w)) { e.s = byWord(STARTED, w); } else if ((m = /^Delay ([\d.]+)$/.exec(w))) { e.d = Number(m[1]); } else if ((m = /^Duration ([\d.]+)$/.exec(w))) { e.u = Number(m[1]); } else if ((m = /^Length ([\d.]+)$/.exec(w))) { e.x = Number(m[1]); }
      else if ((m = /^After animation (.+)$/.exec(w))) { e.a = byWord(AFTER, m[1]) || ""; } else if (byWord(GROUPS, w)) { e.g = byWord(GROUPS, w); } else if (w === "As One Object") { e.g = ""; } else if (byWord(FX, w)) { e.t = byWord(FX, w); } else { throw new Error("No such animation word: " + w); }
    });
    return e;
  }
  STEPS.push(function (l) {
    var m = /^\[Animation, slide (\d+): (Add|Change|Remove|Move) (.+)\]$/.exec(l);
    return m && function (slides) {
      return slides.map(function (s, i) {
        if (i !== m[1] - 1) { return s; }
        var t = (tlOf(s)).slice(), w = m[3].split(", "), x, n, k;
        if (m[2] === "Add") { k = Object.keys(FX).filter(function (q) { return w[0].slice(-FX[q][0].length - 1) === " " + FX[q][0]; })[0]; n = k && w[0].slice(0, -FX[k][0].length - 1); if (!k || namesOn(s).indexOf(n) < 0) { throw new Error("Cannot animate: " + l + ". On the slide: " + namesOn(s).join(", ")); } t.push(fxWords(w.slice(1), { w: n, t: k, s: "click" })); }
        else if (m[2] === "Remove") { t.splice(m[3] - 1, 1); }
        else if (m[2] === "Move") { x = /^(\d+) to (\d+)$/.exec(m[3]); t.splice(x[2] - 1, 0, t.splice(x[1] - 1, 1)[0]); }
        else { x = /^(\d+) (.+)$/.exec(w[0]); t[x[1] - 1] = fxWords([x[2]].concat(w.slice(1)), Object.assign({}, t[x[1] - 1])); }
        return setSlide(s, { tl: tidyTl(t) });
      });
    };
  });
  M.checks.timeline = function (c, st) {   // "is": the list in the pane, with the parts that count: [{w, t, s, d, u, a, g, x}]
    var s = st.slides[c.slide - 1], l = s ? tlOf(s) : [], bad = "", F = { t: ["the effect", function (v) { return FX[v] ? FX[v][0] : v; }], s: ["Start", function (v) { return STARTED[v]; }], d: ["Delay", String], u: ["Duration", String], a: ["After animation", function (v) { return AFTER[v] || "Don't Dim"; }], g: ["Effect Options", function (v) { return GROUPS[v] || "As One Object"; }], x: ["the length of the path", String] };
    c.is.some(function (x, i) {
      var e = l[i], who = "Slide " + c.slide + ", animation " + (i + 1);
      if (!e) { bad = "Slide " + c.slide + " has " + (l.length ? "only " + l.length + (l.length === 1 ? " animation" : " animations") : "no animations") + " in the Animation Pane. There should be " + c.is.length; return true; }
      if (e.w !== x.w) { bad = who + " is for " + e.w + ". It should be for " + x.w; return true; }
      Object.keys(F).some(function (k) { var v = e[k] === undefined ? "" : e[k], w = x[k]; if (w === undefined || [].concat(w).some(function (z) { return String(z) === String(v); })) { return false; } bad = who + " (" + e.w + "): " + F[k][0] + " is " + F[k][1](v) + ". It should be " + [].concat(w).map(F[k][1]).join(" or "); return true; });
      return !!bad;
    });
    return bad || (l.length > c.is.length ? "Slide " + c.slide + " has " + l.length + " animations. " + c.is.length + " are enough" : "");
  };

  /* ---------- 8. Video, voice and 3D ---------- */
  var LEN = { marblerun: 6, puppetshow: 5, windturbine: 5, drumbeat: 3.2, finishbell: 2, trainwhistle: 2.4 };
  function isMedia(k) { return function (p) { return !!p.pic && !!M.MEDIA[p.pic] && (k ? M.MEDIA[p.pic][3] === k : /video|audio/.test(M.MEDIA[p.pic][3])); }; }
  set("object", "t1", "Start Time", { fits: isMedia("video"), num: [0, 6, 0.5, " s"], d: 0 });
  set("object", "t2", "End Time", { fits: isMedia("video"), num: [0, 6, 0.5, " s"] });
  set("object", "f1", "Fade In", { fits: isMedia(), num: [0, 5, 0.25, " s"], d: 0 });
  set("object", "f2", "Fade Out", { fits: isMedia(), num: [0, 5, 0.25, " s"], d: 0 });
  set("object", "vo", "Volume", { fits: isMedia(), v: { low: "Low", mid: "Medium", high: "High", mute: "Mute" }, d: "high" });
  set("object", "ac", "Play Across Slides", { fits: isMedia("audio"), tick: true });
  set("object", "sa", "Stop after slides", { fits: function (p) { return isMedia("audio")(p) && p.ad && p.ad.ac; }, num: [1, 99, 1, ""], d: 99 });
  set("object", "lo", "Loop until Stopped", { fits: isMedia(), tick: true });
  var BG = null;   // the background music: {el, left: slides, 0: the slide where it started is still open}
  function quiet() { if (BG) { BG.el.pause(); BG = null; } }
  M.clipPlays = function (v, p) {   // js/powerpoint-igcse.js starts a clip in the show
    var a = p.ad || {}, vol = { low: 0.25, mid: 0.55, high: 1, mute: 0 }[get(a, "vo")], from = a.t1 || 0, to = a.t2 || 0, sound = isMedia("audio")(p), over = false;
    if (sound && a.ac) { quiet(); BG = { el: new ROOT.Audio(v.src), left: get(a, "sa"), p: p }; BG.el.loop = !!a.lo; BG.el.volume = vol; BG.el.play().catch(function () { /* the learner has not clicked yet */ }); v.muted = true; return; }
    v.loop = !!a.lo && !to; if (sound) { v.volume = vol; }
    if (from) { v.addEventListener("loadedmetadata", function () { v.currentTime = from; }); }
    v.addEventListener("timeupdate", function () {
      var end = to || v.duration || 99, t = v.currentTime, k = Math.min(a.f1 ? (t - from) / a.f1 : 1, a.f2 ? (end - t) / a.f2 : 1);
      k = Math.max(0, Math.min(1, k));
      if (sound) { v.volume = vol * k; } else if (a.f1 || a.f2) { v.style.opacity = k; }
      if (to && t >= to && !over) { if (a.lo) { v.currentTime = from; } else { over = true; v.pause(); v.dispatchEvent(new Event("ended")); } }
    });
  };
  old.showDrawn8 = M.showDrawn; old.showDone8 = M.showDone;
  M.showDrawn = function (root, s, was, over, calm, note) {
    if (BG && was && !(s && !over && s.pics.indexOf(BG.p) >= 0)) { BG.left--; if (over || BG.left <= 0) { quiet(); } }
    old.showDrawn8(root, s, was, over, calm, note);
    turn3(root, s, over, calm, note);
  };
  M.showDone = function () { quiet(); cancelTurn(); old.showDone8(); };
  if (typeof document !== "undefined") { document.addEventListener("click", function (e) { if (BG && e.target.closest && e.target.closest(".ppt-show-sound")) { if (/on/.test(e.target.textContent)) { BG.el.pause(); } else { BG.el.play(); } } }); }
  pane("trim", "Trim Video", "Trim Video and Fade", { on: "object", fits: isMedia("video"), none: "There is no video on this slide.", keys: ["t1", "t2", "f1", "f2", "vo"], draw: function (a, body, i) {
    var p = a.here().pics[i], x, w;
    if (!p || !LEN[p.pic]) { return; }
    x = LEN[p.pic]; w = p.ad || {};
    var bar = a.elx("div", "ppa-trim ppa-wide"), keep = a.elx("span"); keep.style.left = (w.t1 || 0) / x * 100 + "%"; keep.style.width = Math.max(2, ((w.t2 || x) - (w.t1 || 0)) / x * 100) + "%"; bar.appendChild(keep); body.appendChild(bar);
    body.appendChild(a.elx("p", "ppa-hint", "The whole clip is " + x + " seconds long. The dark part of the bar plays."));
    a.btn(a.row(body), "Play This Slide", function () { a.kit.runShow(a.st().at); }, "trimplay");
  } });
  pane("audio", "Playback", "Audio: Playback", { on: "object", fits: isMedia("audio"), none: "There is no sound on this slide.", keys: ["ac", "sa", "lo", "vo", "f1", "f2"], draw: function (a, body, i) { if (a.here().pics[i] && isMedia("audio")(a.here().pics[i])) { a.btn(a.row(body), "Play From This Slide", function () { a.kit.runShow(a.st().at); }, "audioplay"); } } });

  /* An online video. This page never opens one: it shows a picture */
  set("deck", "wv", "Videos on the internet", { free: true });
  set("object", "wa", "Address", { fits: function () { return false; }, text: 80 });
  set("object", "wt", "Title of the video", { fits: function () { return false; }, text: 60 });
  own("web", "Online video", 16, 9, function (p) {
    var a = p.ad || {};
    return '<svg viewBox="0 0 160 90"><rect width="160" height="90" fill="#0c4a6e"/><path d="M0 66Q20 58 40 66T80 66T120 66T160 66V90H0Z" fill="#0ea5e9"/><circle cx="80" cy="42" r="15" fill="#ffffff"/><path d="M75 33L90 42L75 51Z" fill="#b91c1c"/><rect width="160" height="15" fill="#082f49"/><text x="5" y="10.5" font-size="8" fill="#ffffff">' + esc(a.wt || "Online video") + "</text></svg>";
  });
  SAY.web = function (p) { return "Online video: " + ((p.ad || {}).wt || ""); };
  function webVideo(s, url, ad) { var t = ppt().insertPic(s, "web"); return changePic(t, t.pics.length - 1, { wa: url, wt: get(ad, "wv")[url] }); }
  pane("online", "Online Videos", "Insert Video: Online Videos", { on: "slide", hint: "Copy the address of the video and paste it here. On this page you see only a picture of the video.", draw: function (a, body) {
    var wv = get(a.deck(), "wv") || {}, f = a.field(body, "Address of the video", a.input("text", a.kit.cfg._url || "", { maxLength: 80, inputMode: "url", spellcheck: false })), ul;
    f.setAttribute("data-set", "weburl"); f.parentNode.classList.add("ppa-wide"); f.oninput = function () { a.kit.cfg._url = f.value; };
    a.btn(a.row(body), "Insert", function () { var u = f.value.trim(); if (!wv[u]) { a.say("There is no video at this address. Check every letter, or copy it again.", true); return; } a.kit.cfg._url = ""; onSlide(a, function (s) { return webVideo(s, u, a.deck()); }, wv[u] + " is on the slide."); }, "webok");
    ul = a.elx("ul", "ppa-list"); Object.keys(wv).forEach(function (u) { var li = a.elx("li"); li.appendChild(a.elx("span", null, wv[u] + ": " + u)); a.btn(li, "Copy", function () { a.kit.cfg._url = u; a.again(); a.say("The address is copied and pasted into the box."); }, "copy" + u).setAttribute("aria-label", "Copy the address of " + wv[u]); ul.appendChild(li); }); body.appendChild(ul);
  } });

  /* Recording: a practice version. It never uses the microphone, the camera or the screen */
  set("slide", "na", "Voice recording", { num: [0, 600, 1, " s"], look: false });
  MARKS.push(function (s) { return s.ex.ad && s.ex.ad.na ? VOICE : ""; });
  var VOICE = '<span class="ppa-voice" role="img" aria-label="A voice recording"><svg viewBox="0 0 24 24"><path d="M4 9H9L14 4V20L9 15H4Z" fill="#334155"/><path d="M17 8Q20 12 17 16" fill="none" stroke="#334155" stroke-width="2"/></svg></span>';
  old.deckLook8 = M.deckLook;
  M.deckLook = function (root, st, slideEl, s) { old.deckLook8(root, st, slideEl, s); var g = slideEl.querySelector(":scope > .ppa-voice"); if (g) { g.remove(); } if (s.ex.ad && s.ex.ad.na) { slideEl.insertAdjacentHTML("beforeend", VOICE); } };
  pane("record", "Record", "Record your voice", { on: "slide", hint: "This is a practice version. Your microphone stays off, and nothing is recorded or sent. In PowerPoint, your voice is recorded.", draw: function (a, body) {
    var cfg = a.kit.cfg, n = a.st().at, now = get(a.here().ex.ad, "na"), row, t = a.elx("p", "ppa-hint"), text = a.here().ex.no;
    if (text) { body.appendChild(a.elx("p", "ppa-hint ppa-notes", "Your notes: " + text)); }
    t.setAttribute("role", "status"); body.appendChild(t); row = a.row(body);
    if (cfg._rec) {
      var show = function () { t.textContent = "Recording slide " + (n + 1) + ": " + Math.round((Date.now() - cfg._rec) / 1000) + " seconds"; };
      show(); clearInterval(cfg._tick); cfg._tick = setInterval(function () { if (!t.isConnected) { clearInterval(cfg._tick); return; } show(); }, 500);
      a.btn(row, "Stop", function () { var s = Math.max(1, Math.round((Date.now() - cfg._rec) / 1000)); clearInterval(cfg._tick); cfg._rec = 0; a.slide(n, { na: s }, "Slide " + (n + 1) + " has a recording of " + s + (s === 1 ? " second." : " seconds.")); }, "recstop");
      return;
    }
    t.textContent = now ? "Slide " + (n + 1) + " has a recording of " + now + " seconds." : "Slide " + (n + 1) + " has no recording.";
    a.btn(row, now ? "Record Again" : "Start Recording", function () { cfg._rec = Date.now(); a.again(); }, "recstart");
    if (now) { a.btn(row, "Clear Recording on Current Slide", function () { a.slide(n, { na: null }, "The recording of this slide is gone."); }, "recclear"); }
    if (a.st().slides.some(function (s) { return s.ex.ad && s.ex.ad.na; })) { a.btn(row, "Clear Recordings on All Slides", function () { a.putSlides(a.st().slides.map(function (s) { return setSlide(s, { na: null }); }), "All the recordings are gone."); }, "recall"); }
  } });
  M.checks.voice = function (c, st) {   // "slides": they have a recording of at least "min" seconds. "none": they have none
    var bad = "";
    (c.none || []).some(function (n) { var v = get((st.slides[n - 1] || { ex: {} }).ex.ad, "na"); bad = v ? "Slide " + n + " still has a recording" : ""; return !!bad; });
    if (!bad) { (c.slides || []).some(function (n) { var v = get((st.slides[n - 1] || { ex: {} }).ex.ad, "na"); bad = !v ? "Slide " + n + " has no recording yet" : v < (c.min || 1) ? "The recording on slide " + n + " is only " + v + (v === 1 ? " second" : " seconds") + " long" : ""; return !!bad; }); }
    return bad;
  };
  set("deck", "wi", "Windows on the screen", { free: true });
  set("object", "sr", "Recording", { fits: function () { return false; }, free: true });
  own("screenrec", "Screen recording", 16, 9, function (p) {
    var a = (p.ad || {}).sr || { see: [] }, n = a.see.length || 1;
    return '<svg viewBox="0 0 160 90"><rect width="160" height="90" fill="#475569"/>' + a.see.map(function (w, i) { var x = 6 + i * 10, y = 6 + i * 9; return '<rect x="' + x + '" y="' + y + '" width="' + (n === 1 ? 148 : 112) + '" height="' + (n === 1 ? 78 : 58) + '" fill="#ffffff" stroke="#0f172a"/><rect x="' + x + '" y="' + y + '" width="' + (n === 1 ? 148 : 112) + '" height="10" fill="#1e3a8a"/><text x="' + (x + 3) + '" y="' + (y + 7.5) + '" font-size="6.5" fill="#ffffff">' + esc(w) + "</text>"; }).join("") + '<circle cx="80" cy="48" r="12" fill="#ffffff" stroke="#0f172a"/><path d="M76 41L88 48L76 55Z" fill="#b91c1c"/></svg>';
  });
  SAY.screenrec = function (p) { return "Screen recording. It shows: " + ((p.ad || {}).sr || { see: [] }).see.join(", "); };
  function screenRec(s, area, closed, ad, mic, ptr) { var see = area ? [area] : (get(ad, "wi") || []).filter(function (w) { return closed.indexOf(w) < 0; }), t = ppt().insertPic(s, "screenrec"); return changePic(t, t.pics.length - 1, { sr: { see: see, area: area ? 1 : 0, mic: mic ? 1 : 0, ptr: ptr ? 1 : 0 } }); }
  pane("screen", "Screen Recording", "Screen Recording", { on: "slide", hint: "This is a practice version: these windows are not on your real screen, and nothing is recorded.", draw: function (a, body) {
    var wi = get(a.deck(), "wi") || [], cfg = a.kit.cfg, c = cfg._closed || (cfg._closed = []), area, mic, ptr, list = a.elx("div", "ppa-wide ppa-row"), open;
    list.setAttribute("role", "group"); list.setAttribute("aria-label", "Open windows");
    wi.forEach(function (w) { a.btn(list, (c.indexOf(w) >= 0 ? "Open " : "Close ") + w, function () { var k = c.indexOf(w); if (k >= 0) { c.splice(k, 1); } else { c.push(w); } a.again(); a.say(w + (k >= 0 ? " is open." : " is closed.")); }, "win" + w); });
    body.appendChild(list); open = wi.filter(function (w) { return c.indexOf(w) < 0; });
    area = a.field(body, "Select Area", a.select([["", "The whole screen"]].concat(open.map(function (w) { return [w, "Only the window " + w]; })), open.indexOf(cfg._area) >= 0 ? cfg._area : "")); area.setAttribute("data-set", "scarea"); area.onchange = function () { cfg._area = area.value; };
    [["Audio", "_mic"], ["Record Pointer", "_ptr"]].forEach(function (x, i) { var l = a.elx("label", "ppa-tick"), e = a.input("checkbox", cfg[x[1]] === undefined ? true : cfg[x[1]]); e.setAttribute("data-set", "sc" + i); e.onchange = function () { cfg[x[1]] = e.checked; }; l.appendChild(e); l.appendChild(a.elx("span", null, x[0])); body.appendChild(l); if (i) { ptr = e; } else { mic = e; } });
    a.btn(a.row(body), "Record", function () { if (!open.length) { a.say("All the windows are closed. There is nothing to record.", true); return; } onSlide(a, function (s) { return screenRec(s, area.value, c, a.deck(), mic.checked, ptr.checked); }, "The recording is on the slide. It shows: " + (area.value || open.join(", ")) + "."); }, "screc");
  } });
  M.checks.screenrec = function (c, st) {   // "sees": it shows this window, "not": it does not show these, "mic": true or false, "ptr"
    var s = st.slides[c.slide - 1], l = s ? s.pics.filter(function (p) { return p.pic === "screenrec" && p.ad && p.ad.sr; }) : [], r = l.length && l[l.length - 1].ad.sr, bad;
    if (!r) { return "There is no screen recording on slide " + c.slide + " yet"; }
    if (l.length > 1) { return "There are " + l.length + " recordings on slide " + c.slide + ". Delete the old one"; }
    if (r.see.indexOf(c.sees) < 0) { return "The recording does not show " + c.sees; }
    bad = (c.not || []).filter(function (w) { return r.see.indexOf(w) >= 0; })[0];
    if (bad) { return "People can see " + bad + " in the recording"; }
    return "mic" in c && !!r.mic !== c.mic ? "The recording has " + (r.mic ? "sound" : "no sound") : "ptr" in c && !!r.ptr !== c.ptr ? "The recording " + (r.ptr ? "shows" : "does not show") + " the pointer" : "";
  };

  /* 3D models: turned and drawn here. A model is a list of faces: [colour, [x, y, z], ...], y goes up, the front looks at the viewer (z) */
  var VIEWS = { front: ["Front", 0, 0], left: ["Left", 90, 0], right: ["Right", -90, 0], back: ["Back", 180, 0], top: ["Top", 0, 90], above: ["Above Front Right", -45, 30] };
  function lathe(rings, n) { var f = []; rings.slice(1).forEach(function (r, i) { var q = rings[i]; for (var k = 0; k < n; k++) { var a = k / n * 2 * Math.PI, b = (k + 1) / n * 2 * Math.PI, p = function (y) { return function (t) { return [y[1] * Math.sin(t), y[0], y[1] * Math.cos(t)]; }; }; f.push([typeof r[2] === "function" ? r[2](k, n) : r[2], p(q)(a), p(q)(b), p(r)(b), p(r)(a)]); } }); return f; }
  function boxOf(c, x0, x1, y0, y1, z0, z1) { return [[c, [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], [c, [x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0]], [c, [x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0]], [c, [x1, y0, z0], [x1, y0, z1], [x1, y1, z1], [x1, y1, z0]], [c, [x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], [c, [x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]]]; }
  var BODY3 = { bottle: lathe([[-1, 0, ""], [-1, 0.42, "#0e7490"], [-0.35, 0.42, "#0e7490"], [0.25, 0.42, function (k, n) { return k < n / 4 || k >= n * 3 / 4 ? "#fde047" : "#ffffff"; }], [0.5, 0.36, "#0e7490"], [0.72, 0.15, "#0e7490"], [0.84, 0.15, "#0e7490"], [0.84, 0.19, "#b91c1c"], [1, 0.19, "#b91c1c"], [1, 0, "#dc2626"]], 20),
    boat: boxOf("#b91c1c", -0.95, 0.75, -0.5, -0.15, -0.35, 0.35).concat([["#b91c1c", [0.75, -0.5, -0.35], [0.75, -0.5, 0.35], [1.15, -0.15, 0]], ["#b91c1c", [0.75, -0.5, 0.35], [0.75, -0.15, 0.35], [1.15, -0.15, 0]], ["#b91c1c", [0.75, -0.5, -0.35], [0.75, -0.15, -0.35], [1.15, -0.15, 0]], ["#f59e0b", [0.75, -0.15, -0.35], [0.75, -0.15, 0.35], [1.15, -0.15, 0]]], boxOf("#f8fafc", -0.55, 0.25, -0.15, 0.3, -0.22, 0.22), boxOf("#1d4ed8", -0.4, -0.15, 0.3, 0.7, -0.1, 0.1)) };
  function is3(p) { return p.pic === "bottle3" || p.pic === "boat3"; }
  function mix3(c, k) { return "#" + [1, 3, 5].map(function (i) { return ("0" + Math.round(Math.max(0, Math.min(255, parseInt(c.slice(i, i + 2), 16) * k))).toString(16)).slice(-2); }).join(""); }
  function draw3(name, my, mx, zo) {
    var a = my * Math.PI / 180, b = mx * Math.PI / 180, f = BODY3[name].map(function (x) {
      var q = x.slice(1).map(function (v) { var X = v[0] * Math.cos(a) + v[2] * Math.sin(a), Z = -v[0] * Math.sin(a) + v[2] * Math.cos(a); return [X, v[1] * Math.cos(b) - Z * Math.sin(b), v[1] * Math.sin(b) + Z * Math.cos(b)]; }), u = q[1].map(function (n, i) { return n - q[0][i]; }), w = q[2].map(function (n, i) { return n - q[0][i]; }), m = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], l = Math.sqrt(m[0] * m[0] + m[1] * m[1] + m[2] * m[2]) || 1, s = m[2] < 0 ? -1 : 1;
      return { c: x[0] || "#334155", q: q, z: q.reduce(function (n, v) { return n + v[2]; }, 0) / q.length, k: 0.62 + 0.42 * Math.max(0, (m[0] * -0.35 + m[1] * 0.55 + m[2] * 0.75) * s / l) };
    }).sort(function (x, y) { return x.z - y.z; }), size = 38 * zo / 100;
    return '<svg viewBox="0 0 100 100">' + f.map(function (x) { var c = mix3(x.c, x.k); return '<path d="M' + x.q.map(function (v) { return N(50 + v[0] * size) + " " + N(50 - v[1] * size); }).join("L") + 'Z" fill="' + c + '" stroke="' + c + '" stroke-width="0.4" stroke-linejoin="round"/>'; }).join("") + "</svg>";
  }
  set("deck", "md3", "3D models", { free: true });
  set("object", "my", "Turn left or right", { fits: is3, num: [-180, 180, 15, "\u00b0"], d: 0 });
  set("object", "mx", "Tilt up or down", { fits: is3, num: [-90, 90, 15, "\u00b0"], d: 0 });
  set("object", "zo", "Zoom", { fits: is3, num: [50, 200, 10, "%"], d: 100 });
  set("object", "a3", "3D animation", { fits: is3, v: { turn: "Turntable", swing: "Swing", arrive: "Arrive" } });
  [["bottle3", "3D Bottle", "bottle"], ["boat3", "3D Boat", "boat"]].forEach(function (x) { own(x[0], x[1], 10, 10, function (p) { return draw3(x[2], get(p.ad, "my"), get(p.ad, "mx"), get(p.ad, "zo")); }); SAY[x[0]] = function (p) { return x[1] + ", turned " + get(p.ad, "my") + " degrees, tilted " + get(p.ad, "mx") + " degrees"; }; });
  pane("model", "3D Model", "3D Model", { on: "slide", draw: function (a, body) {
    var s = a.here(), i = s.pics.map(is3).lastIndexOf(true), row = a.row(body), p = s.pics[i];
    if (!p) { [["bottle3", "Insert Bottle"], ["boat3", "Insert Boat"]].forEach(function (x) { a.btn(row, x[1], function () { onSlide(a, function (q) { return ppt().insertPic(q, x[0]); }, "The model is on the slide. Turn it."); }); }); return; }
    function go(c, w) { a.obj(i, c, w); }
    [["\u2190 Turn", { my: -15 }], ["Turn \u2192", { my: 15 }], ["\u2191 Tilt", { mx: -15 }], ["\u2193 Tilt", { mx: 15 }]].forEach(function (x) { a.btn(row, x[0], function () { var k = Object.keys(x[1])[0], v = get(p.ad, k) + x[1][k], c = {}; if (k === "my") { v = v > 180 ? v - 360 : v < -180 ? v + 360 : v; } c[k] = v; go(c, wordOf("my", get(k === "my" ? c : p.ad, "my")) + " and " + wordOf("mx", get(k === "mx" ? c : p.ad, "mx")) + "."); }); });
    var v = a.field(body, "3D Model Views", a.select([["", "Choose a view"]].concat(Object.keys(VIEWS).map(function (k) { return [k, VIEWS[k][0]]; })), Object.keys(VIEWS).filter(function (k) { return VIEWS[k][1] === get(p.ad, "my") && VIEWS[k][2] === get(p.ad, "mx"); })[0] || ""));
    v.setAttribute("data-set", "view3"); v.onchange = function () { if (v.value) { go({ my: VIEWS[v.value][1], mx: VIEWS[v.value][2] }, "View: " + VIEWS[v.value][0] + "."); } };
    ["my", "mx", "zo", "a3"].forEach(function (k) { a.control(body, k, get(p.ad, k), function (n) { var c = {}; c[k] = n; go(c, SET[k].n + ": " + wordOf(k, tidyOne(k, n)) + "."); }); });
    row = a.row(body);
    a.btn(row, "Reset 3D Model", function () { go({ my: null, mx: null, zo: null }, "The model looks to the front again."); });
    a.btn(row, "Play This Slide", function () { a.kit.runShow(a.st().at); }, "play3");
    a.btn(row, "Delete Model", function () { onSlide(a, function (q) { return ppt().withPics(q, q.pics.filter(function (o, k) { return k !== i; })); }, "The model is gone."); });
  } });
  var turning = 0;
  function cancelTurn() { if (turning) { cancelAnimationFrame(turning); turning = 0; } }
  function turn3(root, s, over, calm, note) {   // the 3D animations start by themselves when the slide opens
    cancelTurn();
    var l = over || !s ? [] : s.pics.filter(function (p) { return is3(p) && p.ad && p.ad.a3; }), t0;
    if (!l.length) { return; }
    if (calm) { note.textContent = "The model has the animation " + wordOf("a3", l[0].ad.a3) + ". Your device asks for less movement, so it stands still."; return; }
    var pics = Array.prototype.filter.call(root.children, function (x) { return x.classList.contains("ppt-pic"); });
    function step(t) {
      t0 = t0 || t; var k = Math.min(1, (t - t0) / 4000), e = k * k * (3 - 2 * k);
      l.forEach(function (p) { var el = pics[s.pics.indexOf(p)], art = el && el.querySelector(".ppa-art"), kind = p.ad.a3, my = get(p.ad, "my"), zo = get(p.ad, "zo"); if (art) { art.innerHTML = draw3(p.pic === "boat3" ? "boat" : "bottle", kind === "turn" ? my + 360 * e : kind === "swing" ? my + 40 * Math.sin(k * 4 * Math.PI) * (1 - k) : my - 180 * (1 - e), get(p.ad, "mx"), kind === "arrive" ? Math.max(5, zo * e) : zo); } });
      turning = k < 1 && root.isConnected ? requestAnimationFrame(step) : 0;
    }
    turning = requestAnimationFrame(step);
  }
  STEPS.push(function (l) {
    var one = function (n, f) { return function (slides, ad) { return slides.map(function (s, i) { return i === n - 1 ? f(s, ad) : s; }); }; }, m;
    if ((m = /^\[Online video, slide (\d+): (\S+)\]$/.exec(l))) { return one(m[1], function (s, ad) { return webVideo(s, m[2], ad); }); }
    if ((m = /^\[Delete the (online video|recording), slide (\d+)\]$/.exec(l))) { return one(m[2], function (s) { return ppt().withPics(s, s.pics.filter(function (p) { return p.pic !== (m[1] === "recording" ? "screenrec" : "web"); })); }); }
    if ((m = /^\[Insert 3D (Bottle|Boat), slide (\d+)\]$/.exec(l))) { return one(m[2], function (s) { return ppt().insertPic(s, m[1].toLowerCase() + "3"); }); }
    if ((m = /^\[Screen Recording, slide (\d+): (?:only (.+?)|the whole screen without (.+?))(; no sound)?(; no pointer)?\]$/.exec(l))) { return one(m[1], function (s, ad) { return screenRec(s, m[2] || "", (m[3] || "").split(", "), ad, !m[4], !m[5]); }); }
    return null;
  });

  /* ---------- 9. Custom shows, Zoom and the pen ---------- */
  var KITS = [], ALLSLIDES = [], ROUTE = null, SHOWKIT = null, SHOWSLIDES = [];   // ROUTE: a part of the presentation that is playing: {list: slide numbers from 0, back: the slide to return to or -1}
  function titleOf(s) { return (s.text.title || "").replace(/\s+/g, " ").trim(); }
  function indexOfTitle(slides, t) { return slides.map(titleOf).indexOf(t); }
  old.advanced9 = M.advanced;
  M.advanced = function (kit) { KITS.push(kit); return old.advanced9(kit); };
  set("deck", "cw", "Custom shows", { free: true });
  set("object", "cl", "Link to a custom show", { fits: function (p) { return isShape(p) || isPicture(p); }, text: 40 });
  set("object", "cr", "Show and return", { fits: function (p) { return !!(p.ad && p.ad.cl); }, tick: true });
  function showsOf(ad) { return get(ad, "cw") || []; }
  function listOf(slides, titles) { return titles.map(function (t) { return indexOfTitle(slides, t); }).filter(function (i) { return i >= 0; }); }
  pane("custom", "Custom Show", "Custom Shows", {
    on: "deck", hint: "Choose some slides and their order. The presentation itself does not change.",
    draw: function (a, body) {
      var l = JSON.parse(JSON.stringify(showsOf(a.deck()))), cfg = a.kit.cfg, k = Math.max(0, Math.min(l.length - 1, cfg._cs || 0)), c = l[k], row = a.row(body), slides = a.st().slides, name, box, ol;
      function put(words, n) { if (n !== undefined) { cfg._cs = n; } a.putDeck({ cw: l.length ? l : null }, words); }
      a.btn(row, "New", function () { l.push({ n: "Custom Show " + (l.length + 1), s: [] }); put("A new custom show. Give it a name and choose the slides.", l.length - 1); }, "csnew");
      if (!c) { return; }
      a.btn(row, "Copy", function () { l.push({ n: "Copy of " + c.n, s: c.s.slice() }); put("There is a copy of " + c.n + ".", l.length - 1); }, "cscopy");
      a.btn(row, "Remove", function () { l.splice(k, 1); put(c.n + " is gone. The slides are still in the presentation.", Math.max(0, k - 1)); }, "csdel");
      a.btn(row, "Show", function () { var r = listOf(slides, c.s); if (!r.length) { a.say("This custom show has no slides yet.", true); return; } ROUTE = { list: r, back: -1 }; a.kit.runShow(r[0]); }, "csshow");
      box = a.field(body, "Custom show", a.select(l.map(function (x, i) { return [i, x.n + " (" + x.s.length + (x.s.length === 1 ? " slide)" : " slides)")]; }), k)); box.setAttribute("data-set", "cspick"); box.onchange = function () { cfg._cs = Number(box.value); a.again(); };
      name = a.field(body, "Slide show name", a.input("text", c.n, { maxLength: 40 })); name.setAttribute("data-set", "csname"); name.onchange = function () { var t = name.value.replace(/\s+/g, " ").trim(); if (!t) { return; } l[k].n = t; put("The custom show is called " + t + "."); };
      body.appendChild(a.elx("p", "ppa-hint", "Slides in presentation. Click one to add it."));
      row = a.row(body);
      slides.forEach(function (s, i) { var t = titleOf(s), b = a.btn(row, (i + 1) + ". " + (t || "no title"), function () { c.s.push(t); put(t + " is in the custom show."); }, "csadd" + i); b.disabled = !t || c.s.indexOf(t) >= 0; });
      ol = a.elx("ol", "ppa-list ppa-wide");
      c.s.forEach(function (t, i) {
        var li = a.elx("li"), b; li.appendChild(a.elx("span", null, t));
        [["\u2191", -1, "Up"], ["\u2193", 1, "Down"]].forEach(function (d) { b = a.btn(li, d[0], function () { c.s.splice(i + d[1], 0, c.s.splice(i, 1)[0]); put(t + " has moved."); }, "csmove" + d[2] + i); b.setAttribute("aria-label", d[2] + ": " + t); b.disabled = !c.s[i + d[1]]; });
        a.btn(li, "Remove", function () { c.s.splice(i, 1); put(t + " is not in the custom show now."); }, "csrem" + i).setAttribute("aria-label", "Remove " + t);
        ol.appendChild(li);
      });
      if (c.s.length) { body.appendChild(a.elx("p", "ppa-hint", "Slides in custom show, in this order:")); body.appendChild(ol); }
    }
  });
  pane("customlink", "Link to Show", "Action Settings: Hyperlink to Custom Show", {
    on: "object", fits: function (p) { return isShape(p) || isPicture(p); }, none: "There is no shape on this slide.",
    draw: function (a, body, i) {
      var p = a.here().pics[i], l = showsOf(a.deck()), s;
      if (!p) { return; }
      s = a.field(body, "Custom show", a.select([["", "None"]].concat(l.map(function (x) { return [x.n, x.n]; })), get(p.ad, "cl") || "")); s.setAttribute("data-set", "clshow");
      s.onchange = function () { a.obj(i, { cl: s.value || null, cr: s.value ? get(p.ad, "cr") : null }, s.value ? "A click on it opens " + s.value + "." : "There is no link now."); };
      if (p.ad && p.ad.cl) { a.control(body, "cr", get(p.ad, "cr"), function (v) { a.obj(i, { cr: v }, "Show and return: " + (v ? "on" : "off") + "."); }); }
      a.btn(a.row(body), "Play This Slide", function () { a.kit.runShow(a.st().at); }, "clplay");
    }
  });

  /* Zoom: a small picture of a slide. zt: slide, or section. zn: the title of the slide or the name of the section. zr: Return to Zoom (a section always returns, as in PowerPoint) */
  set("object", "zt", "Kind of zoom", { fits: function () { return false; }, v: { slide: "Slide Zoom", section: "Section Zoom" }, d: "slide" });
  set("object", "zn", "Zoom to", { fits: function () { return false; }, text: 60 });
  set("object", "zr", "Return to Zoom", { fits: function (p) { return p.pic === "zoom" && get(p.ad, "zt") === "slide"; }, tick: true });
  function zoomAt(slides, p) { var a = p.ad || {}, x; if (get(a, "zt") === "section") { x = sectionsOf(slides).filter(function (y) { return y.n === a.zn; })[0]; return x ? x.at : -1; } return indexOfTitle(slides, a.zn); }
  var deep = 0;
  own("zoom", "Zoom", 8, 4.5, function (p) {
    var l = SHOWSLIDES.length ? SHOWSLIDES : ALLSLIDES, i = zoomAt(l, p), s = l[i], h;
    if (!s || deep) { return '<span class="ppa-zoom is-lost"><span>' + esc((p.ad || {}).zn || "Zoom") + "</span></span>"; }
    deep++; try { h = ppt().slideHtml(s, false, i + 1); } finally { deep--; }
    return '<span class="ppa-zoom"><span class="ppt-slide' + ppt().skinClass(s.skin) + classes(s.ex.ad) + '">' + h + "</span></span>";
  });
  SAY.zoom = function (p) { return "Zoom to " + ((p.ad || {}).zn || ""); };
  old.deckLook9 = M.deckLook;
  M.deckLook = function (root, st, slideEl, s) { var was = ALLSLIDES; ALLSLIDES = st.slides; if (was !== st.slides && s.pics.some(function (p) { return p.pic === "zoom"; })) { Array.prototype.forEach.call(slideEl.querySelectorAll(":scope > .ppa-own"), function (el, k) { var z = s.pics.filter(function (p) { return OWN[p.pic]; })[k], art = el.querySelector(".ppa-art"); if (z && z.pic === "zoom" && art) { art.innerHTML = OWN.zoom(z); } }); } old.deckLook9(root, st, slideEl, s); };
  function addZoom(s, kind, name, ret, spot) { var t = ppt().insertPic(s, "zoom"), i = t.pics.length - 1; return ppt().withPics(t, t.pics.map(function (p, k) { return k === i ? ppt().picWith(p, Object.assign({ box: "", ad: { zt: kind, zn: name, zr: kind === "slide" ? ret : null } }, spot || { x: 3 + (i % 3) * 9.6, y: (s.text.body || "").trim() ? 12.6 : 5.6 + Math.floor(i / 3) * 5.6, w: 8, h: 4.5 })) : p; })); }
  function summary(slides, picks) {   // picks: titles. A new slide comes before the first one, each pick starts a section, and the new slide has a zoom to each section
    var at = Math.min.apply(null, listOf(slides, picks)), l = slides.map(function (s) { return picks.indexOf(titleOf(s)) >= 0 && !(s.ex.ad && s.ex.ad.sec) ? setSlide(s, { sec: titleOf(s) }) : s; }), n = picks.length, cols = n > 4 ? 3 : Math.min(n, 2), w = cols === 3 ? 8.6 : 11, s;
    s = setSlide(Object.assign({}, ppt().startSlides({ slides: [{ layout: "only", title: "Summary", skin: slides[0].skin }] })[0], { from: -1 }), { sec: "Summary Section" });
    picks.slice().sort(function (x, y) { return indexOfTitle(slides, x) - indexOfTitle(slides, y); }).forEach(function (t, i) { var sec = l[indexOfTitle(slides, t)].ex.ad.sec; s = addZoom(s, "section", sec, null, { x: (33.87 - cols * w - (cols - 1) * 1.2) / 2 + (i % cols) * (w + 1.2), y: 5 + Math.floor(i / cols) * (w * 0.5625 + 0.7), w: w, h: w * 0.5625 }); });
    return l.slice(0, at).concat([s], l.slice(at));
  }
  pane("zoom", "Zoom", "Insert Zoom", {
    on: "slide",
    draw: function (a, body) {
      var st = a.st(), slides = st.slides, cfg = a.kit.cfg, kind, row, sec = sectionsOf(slides).filter(function (x) { return !x.auto; }), z = a.here().pics.filter(function (p) { return p.pic === "zoom"; });
      kind = a.field(body, "Kind of zoom", a.select([["summary", "Summary Zoom"], ["section", "Section Zoom"], ["slide", "Slide Zoom"]], cfg._zk || "slide")); kind.setAttribute("data-set", "zkind"); kind.onchange = function () { cfg._zk = kind.value; a.again(); };
      if (kind.value === "summary") {
        var picks = cfg._zp || (cfg._zp = []);
        body.appendChild(a.elx("p", "ppa-hint", "Tick the first slide of each part. A new slide comes before them, with a small picture for each part."));
        slides.forEach(function (s, i) { var t = titleOf(s), l = a.elx("label", "ppa-tick"), e = a.input("checkbox", picks.indexOf(t) >= 0); if (!t) { return; } e.setAttribute("data-set", "zs" + i); e.onchange = function () { var k = picks.indexOf(t); if (k >= 0) { picks.splice(k, 1); } else { picks.push(t); } }; l.appendChild(e); l.appendChild(a.elx("span", null, (i + 1) + ". " + t)); body.appendChild(l); });
        a.btn(a.row(body), "Insert Summary Zoom", function () { var p = picks.filter(function (t) { return indexOfTitle(slides, t) >= 0; }); if (p.length < 2) { a.say("Tick two slides or more.", true); return; } var l = summary(slides, p), at = l.map(function (s) { return s.from === -1 && titleOf(s) === "Summary"; }).lastIndexOf(true); cfg._zp = null; a.kit.setSlides(l); a.kit.goTo(at); a.say("The summary slide is ready. Play it and click a picture."); a.again(); }, "zsum");
      } else {
        var names = kind.value === "section" ? sec.map(function (x) { return x.n; }) : slides.filter(function (s, i) { return i !== st.at && titleOf(s); }).map(titleOf), to;
        if (!names.length) { body.appendChild(a.elx("p", "ppa-hint", "This presentation has no sections yet.")); }
        else {
          to = a.field(body, kind.value === "section" ? "Section" : "Slide", a.select(names.map(function (n) { return [n, n]; }), names.indexOf(cfg._zt) >= 0 ? cfg._zt : names[0])); to.setAttribute("data-set", "zto"); to.onchange = function () { cfg._zt = to.value; };
          a.btn(a.row(body), "Insert", function () { onSlide(a, function (s) { return addZoom(s, kind.value, to.value, false); }, "The zoom to " + to.value + " is on the slide."); }, "zins");
        }
      }
      if (z.length) {
        var i = a.here().pics.indexOf(a.kit.at()), at = a.here().pics[i] && a.here().pics[i].pic === "zoom" ? i : a.here().pics.indexOf(z[Math.min(z.length - 1, cfg._zi || 0)]), p = a.here().pics[at], pick = a.field(body, "Zooms on this slide", a.select(z.map(function (q, k) { return [k, wordOf("zt", get(q.ad, "zt")) + ": " + q.ad.zn]; }), z.indexOf(p)));
        pick.setAttribute("data-set", "zpick"); pick.onchange = function () { a.kit.leave(); cfg._zi = Number(pick.value); a.again(); };
        if (get(p.ad, "zt") === "slide") { a.control(body, "zr", get(p.ad, "zr"), function (v) { a.obj(at, { zr: v }, "Return to Zoom: " + (v ? "on" : "off") + "."); }); }
        row = a.row(body);
        a.btn(row, "Delete This Zoom", function () { a.kit.leave(); onSlide(a, function (s) { return ppt().withPics(s, s.pics.filter(function (q, k) { return k !== at; })); }, "The zoom is gone. The slide that it showed is still there."); }, "zdel");
        a.btn(row, "Play This Slide", function () { a.kit.runShow(st.at); }, "zplay");
      }
    }
  });

  /* The show: a route through some slides, links to custom shows, and clicks on a zoom */
  M.route = function (i, d) {   // the next slide of the part that is playing, or null: the usual way
    if (!ROUTE) { return null; }
    var k = ROUTE.list.indexOf(i), n;
    if (i < 0) { return ROUTE.list[0]; }
    if (k < 0) { return null; }
    n = ROUTE.list[k + d];
    return n !== undefined ? n : ROUTE.back >= 0 ? ROUTE.back : -1;
  };
  old.player9 = M.player; old.linkShow9 = M.linkShow; old.showLook9 = M.showLook;
  M.player = function (kit, slides) { SHOWSLIDES = slides; return old.player9(kit, slides); };
  M.linkShow = function (kit) {
    var o = old.linkShow9(kit);
    function mineOf(el) { var top = el.closest(".ppt-scene"), s = SHOWSLIDES[kit.at()], i = top && s ? Array.prototype.filter.call(top.querySelector(":scope > .ppt-slide:not(.ppt-old)").children, function (x) { return x.classList.contains("ppt-pic"); }).map(function (x) { return x.contains(el); }).indexOf(true) : -1, p = i >= 0 && s.pics[i]; return p && p.ad && (p.ad.cl || p.pic === "zoom") ? p : null; }
    return { log: o.log,
      draw: function (node) { o.draw(node); var s = SHOWSLIDES[kit.at()]; Array.prototype.filter.call(node.children, function (x) { return x.classList.contains("ppt-pic"); }).forEach(function (e, i) { var p = s.pics[i]; if (p && p.ad && (p.ad.cl || p.pic === "zoom")) { e.tabIndex = 0; e.setAttribute("role", "link"); e.setAttribute("data-ln", ""); e.style.cursor = "pointer"; e.setAttribute("aria-label", p.ad.cl ? "Custom show " + p.ad.cl : SAY.zoom(p)); } }); },
      follow: function (el) {
        var p = mineOf(el), i = kit.at(), l, c, x;
        if (!p) { return o.follow(el); }
        if (PEN) { return true; }
        if (p.ad.cl) {
          c = showsOf(SHOWKIT ? deckAd(SHOWKIT.full()) : {}).filter(function (y) { return y.n === p.ad.cl; })[0]; l = c ? listOf(SHOWSLIDES, c.s) : [];
          if (!l.length) { kit.note("The custom show " + p.ad.cl + " is not there, or it has no slides."); return true; }
          ROUTE = { list: l, back: p.ad.cr ? i : -1 };
        } else {
          x = zoomAt(SHOWSLIDES, p);
          if (x < 0) { kit.note("This zoom is broken: the slide is not there any more."); return true; }
          if (get(p.ad, "zt") === "section") { c = sectionsOf(SHOWSLIDES).filter(function (y) { return y.at === x; })[0]; l = []; for (var k = c.at; k < c.end; k++) { l.push(k); } ROUTE = { list: l, back: i }; } else { l = [x]; ROUTE = p.ad.zr ? { list: l, back: i } : null; }
        }
        kit.go(l[0]);
        return true;
      } };
  };
  M.showLook = function (cfg) { SHOWKIT = KITS.filter(function (k) { return cfg && k.cfg.adv && k.cfg.adv === cfg.adv; })[0] || null; INK = {}; USED9 = {}; PEN = ""; return old.showLook9(); };

  /* The pen: P is taken by "the slide before", so it is Ctrl + P, as in PowerPoint. The drawings are gone when the show ends */
  var PEN = "", INK = {}, USED9 = {}, NOWAT = null, INKS = { red: ["Red", "#dc2626"], blue: ["Blue", "#2563eb"], green: ["Green", "#16a34a"], black: ["Black", "#111827"] };
  set("deck", "pc", "Pen color", { v: firsts(INKS), d: "red", look: false });
  set("deck", "iu", "Used in the show", { free: true });
  pane("pen", "Pen", "Set Up Slide Show: pen color", { on: "deck", hint: "In the show: Pen, Eraser, Black and White are at the bottom. Keys: Ctrl + P pen, Ctrl + A arrow, E erase all, B black, W white. No mouse? With the pen on, Enter underlines the title.", keys: ["pc"], draw: function (a, body) { a.btn(a.row(body), "Play From This Slide", function () { a.kit.runShow(a.st().at); }, "penplay"); } });
  function hasPen() { return !!SHOWKIT && (SHOWKIT.cfg.adv || []).indexOf("pen") >= 0; }
  function used9(k) { USED9[k] = (USED9[k] || 0) + 1; }
  function penLayer() { return document.querySelector(".ppt-show .ppa-ink"); }
  function drawInk() { var g = penLayer(); if (g) { g.innerHTML = (INK[NOWAT] || []).map(function (l) { return '<path d="M' + l.map(function (p) { return N(p[0]) + " " + N(p[1]); }).join("L") + '"/>'; }).join(""); } }
  function setPen(k) {
    PEN = k; var g = penLayer();
    if (g) { g.classList.toggle("is-on", !!k); g.style.cursor = k === "pen" ? "crosshair" : k ? "cell" : ""; }
    document.querySelectorAll(".ppa-penbtn[data-pen]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-pen") === k)); });
  }
  function erase() { if ((INK[NOWAT] || []).length) { INK[NOWAT] = []; used9("er"); drawInk(); } }
  function penUi(root, s) {
    var bar = document.querySelector(".ppt-show .ppt-show-bar"), stage = root.parentNode, kit = SHOWKIT, g, line = null, col = INKS[get(deckAd(kit.full()), "pc")][1];
    if (!bar.querySelector(".ppa-penbtn")) {
      [["Pen", "pen", function () { setPen(PEN === "pen" ? "" : "pen"); }], ["Eraser", "eraser", function () { setPen(PEN === "eraser" ? "" : "eraser"); }], ["Erase all", "", erase], ["Black", "", function () { key9("b"); }], ["White", "", function () { key9("w"); }]].forEach(function (x) { var b = kit.button("ppt-show-btn ppa-penbtn", x[0], x[2]); if (x[1]) { b.setAttribute("data-pen", x[1]); b.setAttribute("aria-pressed", "false"); } bar.insertBefore(b, bar.lastChild); });
    }
    g = penLayer(); if (g) { g.remove(); }
    stage.insertAdjacentHTML("beforeend", '<svg class="ppa-ink" viewBox="0 0 1600 900" preserveAspectRatio="none" style="stroke:' + col + '" aria-hidden="true"></svg>');
    g = penLayer(); NOWAT = SHOWSLIDES.indexOf(s); drawInk(); setPen(PEN);
    function at(ev) { var r = g.getBoundingClientRect(); return [(ev.clientX - r.left) / r.width * 1600, (ev.clientY - r.top) / r.height * 900]; }
    g.onpointerdown = function (ev) { ev.preventDefault(); g.setPointerCapture(ev.pointerId); line = [at(ev)]; if (PEN === "pen") { (INK[NOWAT] = INK[NOWAT] || []).push(line); } };
    g.onpointermove = function (ev) { if (!line) { return; } var p = at(ev); if (PEN === "pen") { line.push(p); drawInk(); } else { var l = INK[NOWAT] || [], n = l.length; INK[NOWAT] = l.filter(function (q) { return !q.some(function (v) { return Math.abs(v[0] - p[0]) + Math.abs(v[1] - p[1]) < 30; }); }); if (INK[NOWAT].length < n) { used9("er"); drawInk(); } } };
    g.onpointerup = function () { if (line && PEN === "pen" && line.length > 1) { used9("pen"); } line = null; };
    g.onclick = function (ev) { ev.stopPropagation(); };
  }
  function key9(k) { var box = document.querySelector(".ppt-show"); if (box) { box.dispatchEvent(new KeyboardEvent("keydown", { key: k, bubbles: true, cancelable: true })); } }
  if (typeof document !== "undefined") {
    document.addEventListener("keydown", function (e) {
      var box = document.querySelector(".ppt-show"), k = e.key.toLowerCase();
      if (!box || !hasPen()) { return; }
      if ((e.ctrlKey || e.metaKey) && (k === "p" || k === "a")) { e.preventDefault(); e.stopPropagation(); setPen(k === "p" ? "pen" : ""); return; }
      if (e.ctrlKey || e.metaKey || e.altKey) { return; }
      if (k === "e") { erase(); e.preventDefault(); e.stopPropagation(); }
      else if (k === "b" || k === ".") { used9("bl"); } else if (k === "w" || k === ",") { used9("wh"); }
      else if (k === "enter" && PEN === "pen" && !e.target.closest("button")) { (INK[NOWAT] = INK[NOWAT] || []).push([[110, 215], [900, 215]]); used9("pen"); drawInk(); e.preventDefault(); e.stopPropagation(); }
    }, true);
  }
  old.showDrawn9 = M.showDrawn; old.showDone9 = M.showDone;
  M.showDrawn = function (root, s, was, over, calm, note) { if (ROUTE && s && SHOWSLIDES.indexOf(s) === ROUTE.back) { ROUTE = null; } old.showDrawn9(root, s, was, over, calm, note); if (hasPen() && !over) { penUi(root, s); } };
  M.showDone = function () { old.showDone9(); ROUTE = null; if (SHOWKIT && Object.keys(USED9).length) { var did = SHOWKIT.st().did || {}, u = Object.assign({}, (did.ad || {}).iu); Object.keys(USED9).forEach(function (k) { u[k] = 1; }); SHOWKIT.did({ ad: Object.assign({}, did.ad, { iu: u }) }); } SHOWKIT = null; PEN = ""; setTimeout(function () { SHOWSLIDES = []; }, 0); };

  STEPS.push(function (l) {
    var one = function (n, f) { return function (slides, ad) { return slides.map(function (s, i) { return i === n - 1 ? f(s, ad) : s; }); }; }, m;
    if ((m = /^\[(Slide|Section) Zoom on slide (\d+): (.+?)(; Return to Zoom)?\]$/.exec(l))) { return one(m[2], function (s) { return addZoom(s, m[1].toLowerCase(), m[3], !!m[4]); }); }
    if ((m = /^\[Summary Zoom: (.+)\]$/.exec(l))) { return function (slides) { return summary(slides, m[1].split(" / ")); }; }
    if ((m = /^\[Delete the zooms, slide (\d+)\]$/.exec(l))) { return one(m[1], function (s) { return ppt().withPics(s, s.pics.filter(function (p) { return p.pic !== "zoom"; })); }); }
    return null;
  });
  DIDS.push(function (l) {
    var m = /^\[(New Custom Show|Edit Custom Show|Copy Custom Show|Remove Custom Show) ([^:\]]+?)(?:: (.+))?\]$/.exec(l), u = /^\[In the show: (.+)\]$/.exec(l);
    if (u) { return function (slides, did) { var o = Object.assign({}, (did.ad || {}).iu); u[1].split(", ").forEach(function (w) { o[{ Pen: "pen", Erase: "er", Black: "bl", White: "wh" }[w]] = 1; }); return { ad: Object.assign({}, did.ad, { iu: o }) }; }; }
    return m && function (slides, did, start) {
      var cs = JSON.parse(JSON.stringify((did.ad || {}).cw || (start || {}).cw || [])), c = cs.filter(function (x) { return x.n === m[2]; })[0];
      if (m[1] !== "New Custom Show" && !c) { throw new Error("No such custom show: " + l); }
      if (m[1] === "New Custom Show") { cs.push({ n: m[2], s: m[3].split(" / ") }); } else if (m[1] === "Edit Custom Show") { c.s = m[3].split(" / "); } else if (m[1] === "Copy Custom Show") { cs.push({ n: m[3] || "Copy of " + c.n, s: c.s.slice() }); } else { cs.splice(cs.indexOf(c), 1); }
      return { ad: Object.assign({}, did.ad, { cw: cs.length ? cs : null }) };
    };
  });
  M.checks.customshow = function (c, st, t) {   // "is": [{n, s}] all the custom shows, in any order; "gone": the name of one that is not there
    var l = showsOf(deckAd(st)), low = function (x) { return t.strict(x).toLowerCase(); }, bad = "";
    if (c.gone) { return l.some(function (x) { return low(x.n) === low(c.gone); }) ? "The custom show " + c.gone + " is still there" : ""; }
    c.is.some(function (w) {
      var x = l.filter(function (y) { return low(y.n) === low(w.n); })[0], miss, more;
      if (!x) { bad = "There is no custom show called " + w.n + " yet"; return true; }
      miss = w.s.filter(function (y) { return x.s.indexOf(y) < 0; })[0]; more = x.s.filter(function (y) { return w.s.indexOf(y) < 0; })[0];
      bad = miss ? w.n + " does not have the slide " + miss : more ? w.n + " has a slide too many: " + more : same(x.s, w.s) ? "" : "The slides of " + w.n + " are in another order: " + x.s.join(", ");
      return !!bad;
    });
    return bad || (c.max && l.length > c.max ? "There are " + l.length + " custom shows. There should be " + c.max : "");
  };
  M.checks.zoom = function (c, st) {   // "to": a list of names, "zt": slide or section, "ret": Return to Zoom, "max"
    var s = st.slides[c.slide - 1], z = s ? s.pics.filter(function (p) { return p.pic === "zoom"; }) : [], bad = "";
    c.to.some(function (n) { var p = z.filter(function (q) { return q.ad && q.ad.zn === n && (!c.zt || get(q.ad, "zt") === c.zt); })[0]; bad = !p ? "Slide " + c.slide + " has no " + (c.zt ? wordOf("zt", c.zt) : "zoom") + " to " + n + " yet" : zoomAt(st.slides, p) < 0 ? "The zoom to " + n + " is broken" : "ret" in c && !!p.ad.zr !== c.ret ? "The zoom to " + n + (p.ad.zr ? " returns" : " does not return") : ""; return !!bad; });
    return bad || (z.length > (c.max || c.to.length) ? "There are " + z.length + " zooms on slide " + c.slide + ". " + (c.max || c.to.length) + " are enough" : "");
  };
  M.checks.inshow = function (c, st) { var u = get(deckAd(st), "iu") || {}, W = { pen: "You have not drawn with the pen yet", er: "You have not erased anything yet", bl: "You have not used the black screen yet", wh: "You have not used the white screen yet" }, k = c.did.filter(function (x) { return !u[x]; })[0]; return k ? W[k] : ""; };

  /* ---------- 10. Comments, checks and passwords ---------- */
  set("slide", "cm", "Comments", { free: true });   // [{a: author, t: words, r: [{a, t}], done}]
  set("deck", "sh1", "Show Comments", { v: { on: "on", off: "off" }, d: "on", look: false });
  function cmOf(s) { return JSON.parse(JSON.stringify(get(s.ex.ad, "cm") || [])); }
  function putCm(s, l) { return setSlide(s, { cm: l.length ? l : null }); }
  old.deckLook10 = M.deckLook;
  M.deckLook = function (root, st, slideEl, s) {
    old.deckLook10(root, st, slideEl, s);
    var g = slideEl.querySelector(":scope > .ppa-comments"), n = cmOf(s).length, open = cmOf(s).filter(function (c) { return !c.done; }).length;
    if (g) { g.remove(); }
    if (n && get(deckAd(st), "sh1") === "on") { slideEl.insertAdjacentHTML("beforeend", '<span class="ppa-comments' + (open ? "" : " is-done") + '" role="img" aria-label="' + n + (n === 1 ? " comment" : " comments") + '"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 4H21V17H12L7 21V17H3Z" fill="#fde047" stroke="#1f2937" stroke-width="1.5"/></svg><b>' + n + "</b></span>"); }
  };
  MARKS.push(function (s) { return cmOf(s).length ? '<span class="ppa-comments is-small" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 4H21V17H12L7 21V17H3Z" fill="#fde047" stroke="#1f2937" stroke-width="1.5"/></svg></span>' : ""; });
  pane("comments", "Comments", "Comments", {
    on: "slide",
    draw: function (a, body) {
      var st = a.st(), i = st.at, l = cmOf(a.here()), row, box, all = st.slides.map(function (s, k) { return cmOf(s).length ? k : -1; }).filter(function (k) { return k >= 0; }), cfg = a.kit.cfg;
      function put(list, words) { a.slide(i, { cm: list.length ? list : null }, words); }
      row = a.row(body);
      [["Previous", -1], ["Next", 1]].forEach(function (d) { var to = d[1] > 0 ? all.filter(function (k) { return k > i; })[0] : all.filter(function (k) { return k < i; }).pop(), b = a.btn(row, d[0], function () { a.kit.goTo(to); a.say("Slide " + (to + 1) + " has a comment."); a.again(); }, "cm" + d[0]); b.disabled = to === undefined; b.setAttribute("aria-label", d[0] + " comment"); });
      if (all.length) { a.btn(row, "Delete All Comments in This Presentation", function () { a.putSlides(st.slides.map(function (s) { return putCm(s, []); }), "All the comments are gone."); }, "cmall"); }
      a.control(body, "sh1", get(a.deck(), "sh1"), function (v) { a.putDeck({ sh1: v }, "Show Comments: " + v + "."); });
      l.forEach(function (c, k) {
        var d = a.elx("div", "ppa-thread ppa-wide" + (c.done ? " is-done" : "")), r, p = a.elx("p"), q;
        p.appendChild(a.elx("strong", null, c.a + ": ")); p.appendChild(document.createTextNode(c.t)); d.appendChild(p);
        (c.r || []).forEach(function (x) { q = a.elx("p", "is-reply"); q.appendChild(a.elx("strong", null, x.a + ": ")); q.appendChild(document.createTextNode(x.t)); d.appendChild(q); });
        if (c.done) { d.appendChild(a.elx("p", "ppa-hint", "Resolved")); }
        r = a.elx("div", "ppa-row"); d.appendChild(r);
        if (!c.done) {
          var inp = a.input("text", "", { maxLength: 200 }); inp.setAttribute("aria-label", "Reply to " + c.a); inp.placeholder = "Reply"; inp.setAttribute("data-set", "reply" + k); r.appendChild(inp);
          a.btn(r, "Reply", function () { var t = inp.value.trim(); if (!t) { a.say("Type your reply first.", true); inp.focus(); return; } l[k].r = (c.r || []).concat([{ a: "You", t: t }]); put(l, "Your reply is there."); }, "send" + k);
        }
        a.btn(r, c.done ? "Reopen" : "Resolve Thread", function () { if (c.done) { delete l[k].done; } else { l[k].done = true; } put(l, c.done ? "The thread is resolved." : "The thread is open again."); }, "done" + k);
        a.btn(r, "Delete Thread", function () { l.splice(k, 1); put(l, "The thread is gone."); }, "del" + k);
        body.appendChild(d);
      });
      box = a.field(body, "New comment on this slide", a.input("text", cfg._cm || "", { maxLength: 200 })); box.setAttribute("data-set", "cmnew"); box.parentNode.classList.add("ppa-wide"); box.oninput = function () { cfg._cm = box.value; };
      a.btn(a.row(body), "Post Comment", function () { var t = box.value.trim(); if (!t) { a.say("Type your comment first.", true); box.focus(); return; } cfg._cm = ""; put(l.concat([{ a: "You", t: t }]), "Your comment is on slide " + (i + 1) + "."); }, "cmpost");
    }
  });
  M.checks.comment = function (c, st) {   // "by": the author, "has": words in it, "reply": words in a reply of the learner, "done": resolved, "count": how many on the slide or, without "slide", in the presentation
    var low = function (t) { return String(t).toLowerCase(); }, l = c.slide ? cmOf(st.slides[c.slide - 1]) : st.slides.reduce(function (x, s) { return x.concat(cmOf(s)); }, []), where = c.slide ? "Slide " + c.slide : "The presentation", hit, r, miss;
    if ("count" in c) { return l.length === c.count ? "" : where + " has " + l.length + (l.length === 1 ? " comment" : " comments") + ". It should have " + c.count; }
    hit = l.filter(function (x) { return x.a === c.by; });
    if (!hit.length) { return where + (c.by === "You" ? " has no comment from you yet" : " has no comment from " + c.by); }
    hit = hit[hit.length - 1];
    miss = (c.has || []).filter(function (w) { return low(hit.t).indexOf(low(w)) < 0; })[0];
    if (miss) { return "Your comment does not have the word " + miss; }
    if (c.reply) { r = (hit.r || []).filter(function (x) { return x.a === "You"; }); if (!r.length) { return "The comment of " + c.by + " has no reply from you yet"; } miss = c.reply.filter(function (w) { return low(r[r.length - 1].t).indexOf(low(w)) < 0; })[0]; if (miss) { return "Your reply does not have the word " + miss; } }
    return "done" in c && !!hit.done !== c.done ? "The comment of " + c.by + (hit.done ? " is resolved" : " is still open") : "";
  };

  /* Properties and the Document Inspector */
  set("deck", "pt", "Title", { text: 80 });
  set("deck", "pa", "Author", { text: 60 });
  set("deck", "pk", "Tags", { text: 80 });
  set("deck", "po", "Company", { text: 60 });
  pane("props", "Properties", "File > Info: Properties", { on: "deck", hint: "Everybody who gets the file can read this.", keys: ["pt", "pa", "pk", "po"] });
  var ISSUES = [["comments", "Comments", function (st) { return st.slides.reduce(function (n, s) { return n + cmOf(s).length; }, 0); }], ["props", "Document Properties and Author", function (st, ad) { return ["pt", "pa", "pk", "po"].filter(function (k) { return get(ad, k); }).length; }], ["notes", "Presentation Notes", function (st) { return st.slides.filter(function (s) { return s.ex.no; }).length; }], ["ink", "Hidden slides (only a hint: they are not removed)", function (st) { return st.slides.filter(function (s) { return s.ex.hd; }).length; }]];
  pane("inspect", "Inspect", "Document Inspector", {
    on: "deck", hint: "It looks for things that you may not want to share. Save a copy first: what you remove here may not come back.",
    draw: function (a, body) {
      var st = a.st(), ad = a.deck(), cfg = a.kit.cfg;
      a.btn(a.row(body), cfg._insp ? "Reinspect" : "Inspect", function () { cfg._insp = true; a.again(); a.say("The inspection is ready."); }, "inspect");
      if (!cfg._insp) { return; }
      ISSUES.forEach(function (x) {
        var n = x[2](st, ad), d = a.elx("div", "ppa-thread ppa-wide" + (n ? "" : " is-done")), r;
        d.appendChild(a.elx("p", null, (n ? "! " : "\u2713 ") + x[1] + ": " + (n ? n + " found" : "nothing found")));
        if (n && x[0] !== "ink") {
          r = a.elx("div", "ppa-row"); d.appendChild(r);
          a.btn(r, "Remove All", function () {
            if (x[0] === "props") { a.putDeck({ pt: null, pa: null, pk: null, po: null }, "The properties are gone."); return; }
            a.putSlides(st.slides.map(function (s) { return x[0] === "notes" ? ppt().withExtra(s, { no: "" }) : putCm(s, []); }), x[1] + ": all removed.");
          }, "rm" + x[0]).setAttribute("aria-label", "Remove all: " + x[1]);
        }
        body.appendChild(d);
      });
    }
  });
  M.checks.inspected = function (c, st) { var ad = deckAd(st), bad = ISSUES.filter(function (x) { return c.of.indexOf(x[0]) >= 0 && x[2](st, ad); })[0]; return bad ? bad[1] + ": " + bad[2](st, ad) + " still in the file" : ""; };

  /* Passwords. The page keeps only passwords that the lesson gives ("ps"), so nobody saves a real one here */
  set("deck", "ps", "Practice passwords", { free: true });
  set("deck", "pw", "Password to open", { text: 40, look: false });
  set("deck", "pv", "Password to modify", { text: 40, look: false });
  set("deck", "mf", "Mark as Final", { tick: true });
  set("deck", "ro", "Always Open Read-Only", { tick: true });
  pane("password", "Password", "Save As > Tools > General Options", {
    on: "deck", hint: "Never type a real password on this page. Use only the practice passwords.",
    draw: function (a, body) {
      var ad = a.deck(), F = {}, ps = get(ad, "ps") || [];
      body.appendChild(a.elx("p", "ppa-hint ppa-notes", "Practice passwords: " + ps.join(", ")));
      ["pw", "pv"].forEach(function (k) { var f = F[k] = a.field(body, SET[k].n, a.input("text", get(ad, k) || "", { maxLength: 40, spellcheck: false, autocapitalize: "none" })); f.setAttribute("data-set", k); f.setAttribute("data-1p-ignore", ""); f.setAttribute("data-lpignore", "true"); });
      a.btn(a.row(body), "OK", function () {
        var c = {}, bad = false;
        ["pw", "pv"].forEach(function (k) { var v = F[k].value.trim(); if (v && ps.indexOf(v) < 0) { bad = true; F[k].value = ""; } c[k] = v || null; });
        if (bad) { a.say("That is not a practice password, so this page does not keep it. Capital letters count.", true); return; }
        a.putDeck(c, (c.pw ? "People need a password to open the file. " : "Everybody can open the file. ") + (c.pv ? "They need a password to change it." : "There is no password to change it."));
      }, "pwok");
    }
  });
  pane("protect", "Protect", "File > Info: Protect Presentation", {
    on: "deck", keys: ["mf", "ro"],
    draw: function (a, body) { var ad = a.deck(); if (get(ad, "mf")) { body.appendChild(a.elx("p", "ppa-final ppa-wide", "MARKED AS FINAL. An author has marked this presentation as final to discourage editing.")); a.btn(a.row(body), "Edit Anyway", function () { a.putDeck({ mf: null }, "You can edit again. The mark is gone."); }, "editany"); } }
  });
  STEPS.push(function (l) {
    var one = function (n, f) { return function (slides) { return slides.map(function (s, i) { return i === n - 1 ? putCm(s, f(cmOf(s))) : s; }); }; }, m;
    if ((m = /^\[Comment, slide (\d+): (.+)\]$/.exec(l))) { return one(m[1], function (c) { return c.concat([{ a: "You", t: m[2] }]); }); }
    if ((m = /^\[Reply to comment (\d+), slide (\d+): (.+)\]$/.exec(l))) { return one(m[2], function (c) { c[m[1] - 1].r = (c[m[1] - 1].r || []).concat([{ a: "You", t: m[3] }]); return c; }); }
    if ((m = /^\[(Resolve|Reopen|Delete) comment (\d+), slide (\d+)\]$/.exec(l))) { return one(m[3], function (c) { if (m[1] === "Delete") { c.splice(m[2] - 1, 1); } else if (m[1] === "Reopen") { delete c[m[2] - 1].done; } else { c[m[2] - 1].done = true; } return c; }); }
    if (l === "[Document Inspector: Comments]") { return function (slides) { return slides.map(function (s) { return putCm(s, []); }); }; }
    if (l === "[Document Inspector: Presentation Notes]") { return function (slides) { return slides.map(function (s) { return ppt().withExtra(s, { no: "" }); }); }; }
    return null;
  });
  DIDS.push(function (l) { return l === "[Document Inspector: Document Properties and Author]" ? function (slides, did) { return { ad: Object.assign({}, did.ad, { pt: null, pa: null, pk: null, po: null }) }; } : null; });

  M.adv = { own: own, OWN: OWN, COLS: COLS, SET: SET, PANES: PANES, set: set, pane: pane, sectionsOf: sectionsOf, setObj: setObj, setSlide: setSlide, get: get, smartLay: smartLay, routeOf: routeOf, draw3: draw3, FX: FX, effect: effect, lookOf7: lookOf7, dress7: dress7 };
  if (NODE) { module.exports = M; }
}());
