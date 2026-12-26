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
      Lines: "[Format Painter, slide 1: from Rectangle 2 to Oval 3]", "[Set as Default Shape: Rectangle 2, slide 1]", "[Distribute on slide 1: Horizontally, Align to Slide]", "[Save as Picture, slide 1: Fish 1 as fish.png]". Checks: "spread" ("of", "way": h or v), "defshape" ("is"), "savedpic" ("t", "n"). */
(function () {
  "use strict";
  var ROOT = typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : {}, NODE = typeof module !== "undefined" && typeof require === "function";
  var M = ROOT.PowerPointMore || (NODE ? require("./powerpoint-igcse.js") : null), old = {}, SET = {}, PANES = {}, MARKS = [], TIDY = [], DRAW = [];
  function ppt() { return ROOT.PowerPointCourse || (NODE ? require("./powerpoint-course.js") : null); }
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function same(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

  /* ---------- Settings ---------- */
  /* SET[key] = {n: name, on: "object", "slide" or "deck", v: {value: words} or a list, or num: [min, max, step, unit], or tick: true, or text: longest, or free: true (anything), fits: function (object), d: the value it has when it is not set, look: false: no class} */
  function set(on, key, n, more) { SET[key] = Object.assign({ n: n, on: on }, more); }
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
  var OWN = {};   // own kinds of object: {name, w, h, draw: function (p, w, h) -> the inside of an svg in a box of w x h cm, or html}
  function own(key, name, w, h, draw) { OWN[key] = draw; M.CLIP_PICS[key] = [name, w, h]; }
  DRAW.push(function (h, p) { return p.pic && OWN[p.pic] ? h.replace(/<img[^>]*>/, function (img) { return '<span class="ppa-art" role="img" aria-label="' + (/alt="([^"]*)"/.exec(img) || ["", ""])[1] + '">' + OWN[p.pic](p) + "</span>"; }).replace('class="ppt-pic', 'class="ppt-pic ppa-own') : h; });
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

  M.adv = { own: own, OWN: OWN, COLS: COLS, SET: SET, PANES: PANES, set: set, pane: pane, sectionsOf: sectionsOf, setObj: setObj, setSlide: setSlide, get: get };
  if (NODE) { module.exports = M; }
}());
