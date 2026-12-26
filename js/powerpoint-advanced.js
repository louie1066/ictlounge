/* PowerPoint Advanced (powerpoint-advanced/ pages): the parts of the slide editor that only this course needs.
   Load order: js/word-course.js, js/powerpoint-igcse.js, this file, js/powerpoint-course.js, js/py-course.js. It adds to window.PowerPointMore, so the other PowerPoint courses do not notice it.

   How it works: every new tool is a setting with a name and choices (SET). A setting belongs to an object, a slide or the presentation ("deck"), and it is kept as {key: value} in "ad":
     object: p.ad, slide: s.ex.ad, presentation: st.did.ad (what the lesson starts with is "ad" in the deck).
   So saving, Undo (objects and slides), copying and Reset work as for everything else. The look comes from classes in css/powerpoint-advanced.css: ppa-<key>-<value>.
   A pane is a box with controls that opens from the ribbon: "adv": ["sections"] in a deck gives the panes to a lesson.
   In a lesson: {"layout": "title", ..., "ad": {"sec": "Start"}}, {"shape": "rect", ..., "ad": {"tr": 40}} and "deck": {"slides": ..., "ad": {...}, "adv": [...]}.
   Solution lines: "[Set Rectangle 1, slide 2: Transparency 40%; Shadow Outer]", "[Set slide 3: Section Animals]", "[Set presentation: ...]". A setting goes away with "Section none".
   Check "adv": {"key", "is" (a list: one of them), "slide", "of"}: a setting has this value. "is": null: it is not set. "slides": on all these slides.

   1. Sections (Section 1): "sec" on a slide is the name of the section that starts there. Check "sections": "is": [["Start", 1], ["Animals", 3]], the name and the first slide of each section. */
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
  function get(ad, key) { return ad && ad[key] !== undefined ? ad[key] : SET[key].d !== undefined ? SET[key].d : SET[key].tick ? false : null; }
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

  M.adv = { SET: SET, PANES: PANES, set: set, pane: pane, sectionsOf: sectionsOf, setObj: setObj, setSlide: setSlide, get: get };
  if (NODE) { module.exports = M; }
}());
