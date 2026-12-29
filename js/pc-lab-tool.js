/* Activity "tool": a system tool, router page, start-up screen or recovery screen that a section script describes in data (contract: js/pc-lab.js).
   Used by Computer Basics Intermediate and Advanced. Nothing here can touch the visitor's own computer.
   config: {"lab":"tool",
     "look": "window" (default) | "web" (with "address") | "firmware" (UEFI) | "recovery" (blue start-up screen),
     "title": "Optimise Drives", "icon": icon name,
     "vars": {"trim": false, "drive": ""}         every value that can change: text, number or true/false. "" = nothing chosen
     "start": "main",
     "pages": {"main": {"title": "Your drives", "nav": "Drives" (optional: a link in the side list), "when": condition for that link, "body": [parts]}},
     "buttons": {"optimise": [cases]},
     "want": condition for state.done (optional)}
   Parts of a body (each may have "when": condition, so it only shows then). Text may hold {name of a var}:
     {"p": text}  {"h": heading}  {"note": text}  {"warn": text}
     {"facts": [[name, value], ...]}                            a list of names and values
     {"meter": label, "var": name, "max": number, "unit": "GB"} a bar
     {"table": [column names], "rows": [{"id", "cells": [...], "icon", "indent": 0-3, "when"}], "pick": var}   a row sets the var to its id ("pick" can be left out: only to read)
     {"tiles": [{"button": id, "label", "sub", "icon", "when"}]}    big buttons with a picture
     {"button": id, "label": text, "primary": true, "icon"}
     {"link": text, "go": page}
     {"switch": label, "var": name, "sub": text, "cases": [cases]}
     {"choice": label, "var": name, "options": [[value, label], ...], "cases": [cases]}
     {"input": label, "var": name, "hide": true (a password), "cases": [cases]}      saved with its own Save button
     {"disk": "Disk 0", "sub": "238 GB", "parts": [{"id", "label", "sub", "grow": size, "tone": "blue|green|grey|black|orange", "when"}], "pick": var}
   Cases: a list; the first one whose "if" holds is used ("if" left out: always).
     {"if": condition, "no": "why not"}       refused: nothing changes
     {"if": condition, "set": {var: value}, "add": {var: number}, "copy": {var: from var}, "go": page, "say": text, "busy": "Checking..."}
     For a switch, choice or input the new value is "to" in the condition, and the var gets it unless a case says no. With no cases it just changes.
   Condition: {var: value, ...} all must hold. Value: plain | {"not": x} | {"min": n} | {"max": n} | {"in": [..]} | {"has": "text"} | {"len": n} (at least n characters). A list of conditions: one must hold.
   acts: press{id} pick{var,to} turn{var,on} choose{var,to} type{var,text} go{page}
   state: v{all vars}, page, done. Checks: check("is", ..., what="v.trim", is_=True), check("did", ..., act="press", args={"id": "optimise"}). */
(function (G) {
  "use strict";
  var Lab = G.PcLab || (typeof window !== "undefined" && window.PcLab);

  /* ---------- 1. Rules ---------- */

  function test(value, want) {
    if (want === null || typeof want !== "object") { return value === want; }
    return Object.keys(want).every(function (k) {
      var w = want[k];
      switch (k) {
        case "not": return value !== w;
        case "min": return value >= w;
        case "max": return value <= w;
        case "in": return w.indexOf(value) >= 0;
        case "has": return String(value).toLowerCase().indexOf(String(w).toLowerCase()) >= 0;
        case "len": return String(value).length >= w;
      }
      throw new Error("The tool activity does not know the condition " + k);
    });
  }
  function holds(cond, v, to) {
    if (cond === undefined) { return true; }
    if (Array.isArray(cond)) { return cond.some(function (c) { return holds(c, v, to); }); }
    return Object.keys(cond).every(function (k) {
      if (k === "to") { return test(to, cond[k]); }
      if (!(k in v)) { throw new Error("The tool activity has no var called " + k); }
      return test(v[k], cond[k]);
    });
  }
  function fillIn(text, v) {
    return String(text).replace(/\{([a-z]\w*)\}/gi, function (all, k) {
      if (!(k in v)) { throw new Error("The tool activity has no var called " + k); }
      return v[k];
    });
  }
  function own(s, name) { if (!(name in s.v)) { throw new Error("The tool activity has no var called " + name); } }

  function run(s, cfg, cases, to, fallback) {   // returns the text to say
    var c = (cases || []).filter(function (one) { return holds(one["if"], s.v, to); })[0];
    if (!c) { if (fallback) { fallback(); return ""; } Lab.no("Nothing happens yet."); }
    if (c.no) { Lab.no(fillIn(c.no, s.v)); }
    if (fallback) { fallback(); }
    Object.keys(c.copy || {}).forEach(function (k) { own(s, k); own(s, c.copy[k]); s.v[k] = s.v[c.copy[k]]; });
    Object.keys(c.set || {}).forEach(function (k) { own(s, k); s.v[k] = c.set[k]; });
    Object.keys(c.add || {}).forEach(function (k) { own(s, k); s.v[k] = Math.round((s.v[k] + c.add[k]) * 10) / 10; });
    if (c.go) { open(s, cfg, c.go); }
    return c.say ? fillIn(c.say, s.v) : "";
  }
  function open(s, cfg, page) { if (!cfg.pages[page]) { throw new Error("The tool activity has no page called " + page); } s.page = page; }
  function shown(s, cfg) { return cfg.pages[s.page].body.filter(function (p) { return holds(p.when, s.v); }); }
  function part(s, cfg, key, name) {   // the part on this page that changes a var: a learner can only use what is on the screen
    var hit = shown(s, cfg).filter(function (p) { return p[key] !== undefined && (key === "table" || key === "disk" ? p.pick : p["var"]) === name; });
    if (!hit.length) { Lab.no("That is not on this page."); }
    return hit;
  }
  function settle(s, cfg) { s.done = cfg.want ? holds(cfg.want, s.v) : false; }
  function act(fn) { return function (s, a, cfg) { var text = fn(s, a || {}, cfg); settle(s, cfg); return text; }; }

  function verify(cfg) {   // mistakes in a section script show up in the node test
    Object.keys(cfg.pages).forEach(function (id) {
      cfg.pages[id].body.forEach(function (p) {
        var kinds = ["p", "h", "note", "warn", "facts", "meter", "table", "tiles", "button", "link", "switch", "choice", "input", "disk"].filter(function (k) { return p[k] !== undefined; });
        if (kinds.length !== 1) { throw new Error("Page " + id + " has a part of an unknown kind: " + JSON.stringify(p).slice(0, 90)); }
        (p.button ? [p.button] : (p.tiles || []).map(function (t) { return t.button; })).forEach(function (b) { if (!cfg.buttons || !cfg.buttons[b]) { throw new Error("There are no cases for the button " + b); } });
        if (p.link && !cfg.pages[p.go]) { throw new Error("The link " + p.link + " goes to a page that is not there"); }
        [p["var"], p.pick].forEach(function (k) { if (k !== undefined && !(k in cfg.vars)) { throw new Error("There is no var called " + k); } });
      });
    });
    Object.keys(cfg.buttons || {}).forEach(function (b) { cfg.buttons[b].forEach(function (c) { if (c.go && !cfg.pages[c.go]) { throw new Error("The button " + b + " goes to a page that is not there"); } }); });
  }

  var acts = {
    press: act(function (s, a, cfg) {
      var here = shown(s, cfg).some(function (p) { return p.button === a.id || (p.tiles || []).some(function (t) { return t.button === a.id && holds(t.when, s.v); }); });
      if (!here) { Lab.no("That button is not on this page."); }
      return run(s, cfg, cfg.buttons[a.id]);
    }),
    pick: act(function (s, a, cfg) {
      var ids = [];
      ["table", "disk"].forEach(function (key) {
        shown(s, cfg).forEach(function (p) { if (p[key] !== undefined && p.pick === a["var"]) { (p.rows || p.parts).forEach(function (r) { if (holds(r.when, s.v)) { ids.push(r.id); } }); } });
      });
      if (ids.indexOf(a.to) < 0) { Lab.no("That is not on this page."); }
      s.v[a["var"]] = a.to;
      return "";
    }),
    turn: act(function (s, a, cfg) {
      var p = part(s, cfg, "switch", a["var"])[0];
      if (s.v[a["var"]] === !!a.on) { Lab.no("It is already " + (a.on ? "on." : "off.")); }
      return run(s, cfg, p.cases, !!a.on, function () { s.v[a["var"]] = !!a.on; });
    }),
    choose: act(function (s, a, cfg) {
      var p = part(s, cfg, "choice", a["var"])[0];
      if (!p.options.some(function (o) { return o[0] === a.to; })) { Lab.no("That is not one of the choices."); }
      return run(s, cfg, p.cases, a.to, function () { s.v[a["var"]] = a.to; });
    }),
    type: act(function (s, a, cfg) {
      var p = part(s, cfg, "input", a["var"])[0], text = String(a.text === undefined ? "" : a.text).trim();
      if (!text) { Lab.no("Type something first."); }
      return run(s, cfg, p.cases, text, function () { s.v[a["var"]] = text; }) || "Saved.";
    }),
    go: act(function (s, a, cfg) {
      var from = shown(s, cfg).some(function (p) { return p.link && p.go === a.page; }), side = cfg.pages[a.page] && cfg.pages[a.page].nav && holds(cfg.pages[a.page].when, s.v);
      if (!from && !side) { Lab.no("There is no way to that page from here."); }
      open(s, cfg, a.page);
      return "";
    })
  };

  /* ---------- 2. Drawing ---------- */

  var ICON = {   // 24x24 line pictures
    drive: '<rect x="3" y="7" width="18" height="10" rx="2"/><path d="M6 13h6M17 13h.01"/>', disk: '<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="10" r="4"/><path d="M12 10l4 6"/>',
    usb: '<rect x="7" y="9" width="10" height="12" rx="2"/><path d="M9 9V3h6v6M11 5.5h.01M13 5.5h.01"/>', folder: '<path d="M3 6h6l2 2h10v11H3z"/>', file: '<path d="M6 3h8l4 4v14H6zM14 3v4h4"/>',
    picture: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M4 17l5-5 4 4 3-3 4 4"/><circle cx="16" cy="9" r="1.3"/>', video: '<rect x="3" y="6" width="12" height="12" rx="2"/><path d="M15 11l6-3v8l-6-3z"/>',
    shield: '<path d="M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z"/>', warn: '<path d="M12 4l9 16H3zM12 10v4M12 17h.01"/>', error: '<circle cx="12" cy="12" r="9"/><path d="M9 9l6 6M15 9l-6 6"/>',
    info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>', ok: '<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>', gear: '<circle cx="12" cy="12" r="3.2"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.2 2.2M16.2 16.2l2.2 2.2M5.6 18.4l2.2-2.2M16.2 7.8l2.2-2.2"/>',
    wifi: '<path d="M3 9c5-5 13-5 18 0M6 12.5c3.5-3.5 8.500-3.500 12 0M9 16c2-2 4-2 6 0M12 19h.01"/>', router: '<rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 16.500h.01M11 16.500h.01M7 13V5M17 13V5"/>',
    user: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/>', key: '<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l3 3"/>', lock: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
    globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c4 5 4 13 0 18M12 3c-4 5-4 13 0 18"/>', battery: '<rect x="3" y="8" width="16" height="9" rx="2"/><path d="M21 11v3M6 11v3M9 11v3"/>', printer: '<path d="M7 9V3h10v6M7 17H4V9h16v8h-3"/><rect x="7" y="14" width="10" height="7"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>', chip: '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>', screen: '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M9 20h6M12 16v4"/>',
    power: '<path d="M12 3v8M7 6a8 8 0 1010 0"/>', undo: '<path d="M4 9h10a5 5 0 010 10H8M4 9l4-4M4 9l4 4"/>', tools: '<path d="M14 7a4 4 0 015-4l-2.500 2.500 2 2L21 5a4 4 0 01-5 5L8 18a2 2 0 01-3-3z"/>', terminal: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M12 15h5"/>', app: '<rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/>'
  };
  function icon(name) {
    var n = G.document.createElement("span");
    n.className = "tool-icon tool-icon--" + name;
    n.setAttribute("aria-hidden", "true");
    n.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + (ICON[name] || ICON.gear) + "</svg>";
    return n;
  }
  var count = 0;

  function draw(box, ui) {
    var cfg = ui.cfg, frame = ui.el("div", "tool tool--" + (cfg.look || "window")), bar = ui.el("div", "tool-bar");
    if (cfg.icon) { bar.appendChild(icon(cfg.icon)); }
    bar.appendChild(ui.el("span", "tool-title", cfg.title));
    if (cfg.look === "web") { bar.appendChild(ui.el("span", "tool-address", cfg.address || "")); }
    frame.appendChild(bar);
    var mid = ui.el("div", "tool-mid"), side = ui.el("div", "tool-side"), page = ui.el("div", "tool-page"), busy = ui.el("div", "tool-busy");
    side.setAttribute("role", "group"); side.setAttribute("aria-label", "Pages");
    busy.hidden = true;
    mid.appendChild(side); mid.appendChild(page); mid.appendChild(busy); frame.appendChild(mid); box.appendChild(frame);
    box.toolParts = { side: side, page: page, busy: busy, drafts: {}, last: "" };
  }

  function update(box, ui) {
    var cfg = ui.cfg, s = ui.s, v = s.v, d = box.toolParts, D = G.document, was = d.page.contains(D.activeElement) || d.side.contains(D.activeElement) ? D.activeElement.getAttribute("data-key") : null;
    var el = ui.el;
    function press(node, key, name, args, busy) {   // a control that does one action
      node.setAttribute("data-key", key);
      node.addEventListener("click", function () {
        var still = G.matchMedia && G.matchMedia("(prefers-reduced-motion: reduce)").matches, out = ui.act(name, args);
        if (out.ok && busy && !still) {
          d.busy.textContent = busy; d.busy.hidden = false;
          G.setTimeout(function () { d.busy.hidden = true; }, 900);
        }
      });
      return node;
    }
    function busyText(id) { var c = cfg.buttons[id].filter(function (one) { return holds(one["if"], v); })[0]; return c && !c.no ? c.busy : ""; }
    if (d.last !== s.page) { d.drafts = {}; }

    d.side.textContent = "";
    Object.keys(cfg.pages).forEach(function (id) {
      var p = cfg.pages[id], b;
      if (!p.nav || !holds(p.when, v)) { return; }
      b = press(ui.button("tool-nav", p.nav), "nav-" + id, "go", { page: id });
      if (id === s.page) { b.setAttribute("aria-current", "page"); }
      d.side.appendChild(b);
    });
    d.side.hidden = !d.side.childNodes.length;

    d.page.textContent = "";
    if (cfg.pages[s.page].title) { d.page.appendChild(el("p", "tool-h1", fillIn(cfg.pages[s.page].title, v))); }
    shown(s, cfg).forEach(function (p, i) {
      var n, id = "tool-" + (++count);
      if (p.p !== undefined) { n = el("p", "", fillIn(p.p, v)); }
      else if (p.h !== undefined) { n = el("p", "tool-h2", fillIn(p.h, v)); }
      else if (p.note !== undefined || p.warn !== undefined) {
        n = el("div", p.warn !== undefined ? "tool-note tool-note--warn" : "tool-note");
        n.appendChild(icon(p.warn !== undefined ? "warn" : "info")); n.appendChild(el("p", "", fillIn(p.warn !== undefined ? p.warn : p.note, v)));
      } else if (p.facts) {
        n = el("dl", "tool-facts");
        p.facts.forEach(function (f) { var r = el("div"); r.appendChild(el("dt", "", fillIn(f[0], v))); r.appendChild(el("dd", "", fillIn(f[1], v))); n.appendChild(r); });
      } else if (p.meter !== undefined) {
        n = el("div", "tool-meter");
        var top = el("p", "", fillIn(p.meter, v) + ": " + v[p["var"]] + " of " + p.max + " " + (p.unit || "")), track = el("div", "tool-track"), bar = el("div", "tool-fill");
        bar.style.width = Math.max(1, Math.min(100, 100 * v[p["var"]] / p.max)) + "%";
        if (v[p["var"]] / p.max > .9) { bar.className += " is-full"; }
        track.appendChild(bar); n.appendChild(top); n.appendChild(track);
      } else if (p.table) {
        n = el("div", "tool-table"); n.setAttribute("role", "group"); n.setAttribute("aria-label", p.table.join(", "));
        var cols = "minmax(0, 1.6fr)" + new Array(p.table.length).join(" minmax(0, 1fr)"), head = el("div", "tool-row tool-row--head");
        head.style.gridTemplateColumns = cols; head.setAttribute("aria-hidden", "true");
        p.table.forEach(function (c) { head.appendChild(el("span", "", c)); });
        n.appendChild(head);
        p.rows.forEach(function (r) {
          if (!holds(r.when, v)) { return; }
          var row = p.pick ? press(ui.button("tool-row"), "pick-" + p.pick + r.id, "pick", { "var": p.pick, to: r.id }) : el("div", "tool-row");
          row.style.gridTemplateColumns = cols;
          if (p.pick) { row.setAttribute("aria-pressed", String(v[p.pick] === r.id)); }
          r.cells.forEach(function (c, k) {
            var cell = el("span", "tool-cell"), t = el("span", "", fillIn(c, v));
            if (!k) { cell.style.paddingLeft = (r.indent || 0) * 14 + "px"; if (r.icon) { cell.appendChild(icon(r.icon)); } }
            else { cell.appendChild(el("span", "tool-cellname", p.table[k] + ": ")); }
            cell.appendChild(t); row.appendChild(cell);
          });
          n.appendChild(row);
        });
      } else if (p.tiles) {
        n = el("div", "tool-tiles");
        p.tiles.forEach(function (t) {
          if (!holds(t.when, v)) { return; }
          var b = press(ui.button("tool-tile"), "press-" + t.button, "press", { id: t.button }, busyText(t.button)), w = el("span", "tool-tiletext");
          b.appendChild(icon(t.icon || "gear")); w.appendChild(el("strong", "", fillIn(t.label, v))); if (t.sub) { w.appendChild(el("span", "", fillIn(t.sub, v))); }
          b.appendChild(w); n.appendChild(b);
        });
      } else if (p.button) {
        n = press(ui.button("tool-btn" + (p.primary ? " is-primary" : "")), "press-" + p.button, "press", { id: p.button }, busyText(p.button));
        if (p.icon) { n.appendChild(icon(p.icon)); }
        n.appendChild(el("span", "", fillIn(p.label, v)));
      } else if (p.link) { n = press(ui.button("tool-link", fillIn(p.link, v)), "link-" + p.go + i, "go", { page: p.go }); }
      else if (p["switch"]) {
        n = el("div", "tool-setting");
        var words = el("div", "tool-words"), sw = press(ui.button("tool-switch"), "turn-" + p["var"], "turn", { "var": p["var"], on: !v[p["var"]] });
        words.appendChild(el("span", "tool-label", fillIn(p["switch"], v))); words.firstChild.id = id; if (p.sub) { words.appendChild(el("span", "tool-sub", fillIn(p.sub, v))); }
        sw.setAttribute("role", "switch"); sw.setAttribute("aria-checked", String(!!v[p["var"]])); sw.setAttribute("aria-labelledby", id);
        sw.appendChild(el("span", "tool-knob")); n.appendChild(words); n.appendChild(sw); n.appendChild(el("span", "tool-onoff", v[p["var"]] ? "On" : "Off"));
      } else if (p.choice) {
        n = el("div", "tool-choice"); n.setAttribute("role", "group"); n.setAttribute("aria-labelledby", id);
        var lab = el("p", "tool-label", fillIn(p.choice, v)), opts = el("div", "tool-options"); lab.id = id; n.appendChild(lab); n.appendChild(opts);
        p.options.forEach(function (o) {
          var b = press(ui.button("tool-option", fillIn(o[1], v)), "choose-" + p["var"] + o[0], "choose", { "var": p["var"], to: o[0] });
          b.setAttribute("aria-pressed", String(v[p["var"]] === o[0])); opts.appendChild(b);
        });
      } else if (p.input) {
        n = el("form", "tool-input");
        var l = el("label", "tool-label", fillIn(p.input, v)), f = el("input"), key = p["var"];
        l.htmlFor = f.id = id; f.type = "text"; f.autocomplete = "off"; f.spellcheck = false; f.setAttribute("autocapitalize", "off"); f.setAttribute("data-key", "input-" + key);
        f.value = d.drafts[key] !== undefined ? d.drafts[key] : v[key];
        f.addEventListener("input", function () { d.drafts[key] = f.value; });
        n.addEventListener("submit", function (e) { e.preventDefault(); var t = f.value; delete d.drafts[key]; if (!ui.act("type", { "var": key, text: t }).ok) { d.drafts[key] = t; update(box, ui); } });
        var save = el("button", "tool-btn", p.save || "Save"); save.type = "submit"; save.setAttribute("data-key", "save-" + key);
        n.appendChild(l); n.appendChild(f); n.appendChild(save);
      } else if (p.disk) {
        n = el("div", "tool-disk");
        var name = el("div", "tool-diskname"), strip = el("div", "tool-strip"); name.appendChild(icon("drive")); name.appendChild(el("strong", "", fillIn(p.disk, v))); name.appendChild(el("span", "", fillIn(p.sub || "", v)));
        p.parts.forEach(function (r) {
          if (!holds(r.when, v)) { return; }
          var b = p.pick ? press(ui.button("tool-part tone-" + (r.tone || "blue")), "pick-" + p.pick + r.id, "pick", { "var": p.pick, to: r.id }) : el("div", "tool-part tone-" + (r.tone || "blue"));
          if (p.pick) { b.setAttribute("aria-pressed", String(v[p.pick] === r.id)); }
          b.style.flexGrow = r.grow || 1; b.appendChild(el("strong", "", fillIn(r.label, v))); if (r.sub) { b.appendChild(el("span", "", fillIn(r.sub, v))); } strip.appendChild(b);
        });
        n.appendChild(name); n.appendChild(strip);
      }
      d.page.appendChild(n);
    });
    if (d.last && d.last !== s.page) { d.page.scrollTop = 0; }
    d.last = s.page;
    if (was) {   // the page was built again: put the keyboard back where it was
      var again = Array.prototype.filter.call(box.querySelectorAll("[data-key]"), function (x) { return x.getAttribute("data-key") === was; })[0];
      if (again) { again.focus({ preventScroll: true }); } else { box.focus({ preventScroll: true }); }
    }
  }

  Lab.add("tool", {
    init: function (cfg) {
      verify(cfg);
      var s = { v: cfg.vars || {}, page: "", done: false };
      open(s, cfg, cfg.start || Object.keys(cfg.pages)[0]); settle(s, cfg);
      Object.keys(cfg.pages).forEach(function (id) { cfg.pages[id].body.forEach(function (p) { holds(p.when, s.v); JSON.stringify(p, function (k, x) { if (typeof x === "string" && k !== "no" && k !== "say") { fillIn(x, s.v); } return x; }); }); });
      return s;
    },
    acts: acts, draw: draw, update: update
  });
}(typeof window !== "undefined" ? window : globalThis));
