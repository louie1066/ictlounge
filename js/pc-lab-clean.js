/* Activity "clean": turn off, unplug, pick the right tool and clean a screen, keyboard, air vents or mouse (contract: js/pc-lab.js).
   config: {"lab":"clean","item":"screen"|"keyboard"|"vents"|"mouse"}. The PC starts on and plugged in, with 4 dirty spots (1 to 4).
   state: power (true = on), plugged (true/false), tool (id or null), dirty (spots left), cleaned [spot numbers], wet, done. */
(function (G) {
  "use strict";

  var Lab = G.PcLab || (typeof window !== "undefined" && window.PcLab);
  var no = Lab.no;

  /* ---------- 1. Rules ---------- */

  var TOOLS = {
    cloth: "Dry microfibre cloth", damp: "Slightly damp cloth", air: "Can of compressed air", brush: "Soft brush",
    spray: "Spray straight on", towel: "Paper towel", vacuum: "Vacuum cleaner"
  };
  var NEVER = {
    spray: "Do not spray liquid straight on. It can run inside the edges and damage the parts.",
    towel: "Paper towel is rough. It can scratch the surface.",
    vacuum: "A vacuum cleaner can make static electricity, which can harm the parts inside."
  };
  var ITEMS = {
    screen: { name: "screen", right: ["cloth", "damp"], spots: ["Fingerprints", "Smudge", "Dust", "Sticky mark"],
      why: { air: "A can of air is for gaps. It will not lift marks off a screen and can leave a cold, wet patch.", brush: "A brush can drag grit across a screen and scratch it. Use a soft cloth." } },
    keyboard: { name: "keyboard", right: ["air", "brush", "damp"], spots: ["Crumbs", "Sticky keys", "Dust", "Hair and fluff"],
      why: { cloth: "A dry cloth slides over the gaps and leaves the dirt there. Try air, a brush or a slightly damp cloth." } },
    vents: { name: "air vents", right: ["air", "brush"], spots: ["Dust on the top vent", "Fluff on the fan", "Dust on the side vent", "Fluff on the bottom vent"],
      why: { damp: "Never put anything wet near the vents. Water could get inside.", cloth: "A cloth pushes dust further into the gaps. Use air or a soft brush." } },
    mouse: { name: "mouse", right: ["damp", "cloth"], spots: ["Grime on the left button", "Grime on the right button", "Marks on the left side", "Marks on the right side"],
      why: { air: "Air will not shift grime that is stuck on. Wipe the mouse with a cloth.", brush: "A brush will not shift grime that is stuck on. Wipe the mouse with a cloth." } }
  };

  function settle(s) {
    s.dirty = 4 - s.cleaned.length;
    s.done = !s.dirty && !s.wet && s.plugged && s.power;
  }
  function init(cfg) {
    var item = cfg.item || "screen";
    if (!ITEMS[item]) { throw new Error("The clean activity has no item called " + item); }
    var s = { item: item, power: true, plugged: true, tool: null, cleaned: [], wet: false };
    settle(s);
    return s;
  }

  var acts = {
    off: function (s) {
      if (!s.power) { no("It is already off."); }
      s.power = false;
      settle(s);
      return "The PC is shut down and off.";
    },
    unplug: function (s) {
      if (s.power) { no("Shut it down first. Do not pull the plug while the PC is on."); }
      if (!s.plugged) { no("It is already unplugged."); }
      s.plugged = false;
      settle(s);
      return "Unplugged. Now it is safe to clean.";
    },
    tool: function (s, a) {
      if (!TOOLS[a.id]) { no("There is no such tool here."); }
      if (NEVER[a.id]) { no(NEVER[a.id]); }
      s.tool = a.id;
      return "You picked up the " + TOOLS[a.id].toLowerCase() + ". Now pick a dirty spot.";
    },
    use: function (s, a) {
      var item = ITEMS[s.item], n = Number(a.spot);
      if (s.power) { no("The PC is still on. Shut it down before you clean."); }
      if (s.plugged) { no("Unplug it first. Then it cannot switch on or give a shock while you clean."); }
      if (!s.tool) { no("Pick a tool first."); }
      if (!item.spots[n - 1]) { no("There is no dirty spot there."); }
      if (s.cleaned.indexOf(n) >= 0) { no("That spot is already clean."); }
      if (item.right.indexOf(s.tool) < 0) { no(item.why[s.tool] || "That is not the right tool here."); }
      s.cleaned.push(n);
      if (s.tool === "damp") { s.wet = true; }
      settle(s);
      var text = item.spots[n - 1] + ": gone. ";
      if (s.tool === "air") { text += "Hold the can upright and use short bursts. "; }
      if (s.tool === "cloth") { text += "Wipe gently, without pressing hard. "; }
      return text + (s.dirty ? s.dirty + " to go." : s.wet ? "All clean. Let it dry before you plug it in." : "All clean. Now plug it in.");
    },
    dry: function (s) {
      if (!s.wet) { no("Nothing is wet."); }
      s.wet = false;
      settle(s);
      return "You waited, and it is dry now.";
    },
    plug: function (s) {
      if (s.plugged) { no("It is already plugged in."); }
      if (s.wet) { no("It is still wet. Let it dry first, because water and electricity do not mix."); }
      s.plugged = true;
      settle(s);
      return "Plugged in again.";
    },
    start: function (s) {
      if (s.power) { no("It is already on."); }
      if (!s.plugged) { no("Nothing happens. Plug it in first."); }
      s.power = true;
      settle(s);
      return s.dirty ? "It is on again, but some dirt is left." : "All done. A clean " + ITEMS[s.item].name + ", and it works.";
    }
  };

  /* ---------- 2. Drawing ---------- */

  var uid = 0;
  function R(x, y, w, h, f, r, s, sw, e) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r || 0) + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 2) + '"' : "") + (e || "") + "/>"; }
  function C(x, y, r, f, s, sw, e) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 2) + '"' : "") + (e || "") + "/>"; }
  function E(x, y, rx, ry, f, e) { return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '" fill="' + f + '"' + (e || "") + "/>"; }
  function P(d, f, s, sw, e) { return '<path d="' + d + '" fill="' + (f || "none") + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 2) + '" stroke-linecap="round" stroke-linejoin="round"' : "") + (e || "") + "/>"; }
  function grad(id, a, b, x2) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="' + (x2 || 0) + '" y2="1"><stop offset="0" stop-color="' + a + '"/><stop offset="1" stop-color="' + b + '"/></linearGradient>'; }

  var SPOTS = {
    screen: [[140, 85], [320, 72], [210, 165], [345, 170]],
    keyboard: [[85, 105], [200, 170], [300, 105], [395, 170]],
    vents: [[130, 80], [315, 110], [130, 215], [315, 225]],
    mouse: [[196, 80], [286, 80], [182, 200], [298, 200]]
  };

  function itemArt(item, p, on) {
    var out = "", i, j, shadow = ' filter="url(#' + p + 'sh)"';
    if (item === "screen") {
      out += P("M216 236h48l10 34h-68Z", "url(#" + p + "metal)") + E(240, 272, 86, 9, "url(#" + p + "metal)") + R(58, 18, 364, 222, "url(#" + p + "dark)", 14, "#111827", 2, shadow) +
        R(70, 30, 340, 192, on ? "url(#" + p + "sky)" : "url(#" + p + "off)", 4);
      if (on) { out += P("M70 180q90 -50 190 -8t150 -14V222H70Z", "#4ca64c") + C(108, 66, 16, "#fde047"); }
      else { out += P("M255 30h60L215 222h-60Z", "#ffffff", "", 0, ' opacity=".07"'); }
      out += C(240, 231, 3.5, on ? "#4ade80" : "#64748b");
    } else if (item === "keyboard") {
      out += R(16, 56, 448, 182, "url(#" + p + "dark)", 18, "#111827", 2, shadow);
      for (i = 0; i < 4; i++) { for (j = 0; j < 12 - (i % 2); j++) { out += R(32 + j * 35 + (i % 2) * 17, 70 + i * 32, 31, 28, "#0e1422", 5) + R(32 + j * 35 + (i % 2) * 17, 69 + i * 32, 31, 25, "url(#" + p + "key)", 5); } }
      out += R(130, 200, 210, 28, "url(#" + p + "key)", 6) + R(32, 200, 86, 28, "url(#" + p + "key)", 6) + R(354, 200, 94, 28, "url(#" + p + "key)", 6) + C(440, 62, 3.5, on ? "#4ade80" : "#64748b");
    } else if (item === "vents") {
      out += R(52, 16, 376, 266, "url(#" + p + "case)", 16, "#111827", 2, shadow) + R(62, 26, 356, 246, "none", 10, "#8592ab", 1, ' opacity=".5"');
      for (i = 0; i < 8; i++) { out += R(84 + i * 15, 46, 8, 72, "#0c111d", 4) + R(84 + i * 15, 182, 8, 68, "#0c111d", 4); }
      out += C(315, 110, 64, "#111827", "#94a3b8", 3);
      for (i = 0; i < 7; i++) { out += '<path d="M315 110C330 80 362 74 368 92C352 96 340 110 315 110Z" fill="#475569" transform="rotate(' + i * 51.4 + ' 315 110)"/>'; }
      out += C(315, 110, 15, "url(#" + p + "metal)") + C(315, 110, 40, "none", "#94a3b8", 2) + C(315, 110, 53, "none", "#94a3b8", 2);
      for (i = 0; i < 6; i++) { out += R(258, 198 + i * 10, 116, 5, "#0c111d", 2.5); }
      out += C(400, 260, 5, on ? "#4ade80" : "#64748b");
    } else {
      out += P("M240 26C244 6 290 14 300 2", "none", "#334155", 6) +
        P("M240 24C312 24 332 84 330 150C328 232 296 282 240 282C184 282 152 232 150 150C148 84 168 24 240 24Z", "url(#" + p + "key)", "#64748b", 2.5, shadow) +
        P("M240 26V122M152 112Q240 140 328 112", "none", "#8b95aa", 2.5) + R(230, 54, 20, 46, "url(#" + p + "dark)", 10) + P("M233 66h14M233 77h14M233 88h14", "none", "#94a3b8", 2) +
        P("M178 240Q240 276 302 240", "none", "#ffffff", 5, ' opacity=".7"') + C(240, 168, 6, on ? "#4ade80" : "#94a3b8");
    }
    return out;
  }

  function dirt(item, n, x, y) {
    var out = "", i, a, r;
    function at(k) { var t = k * 2.39996 + n; r = 4 + (k * 7) % 22; return [x + Math.round(Math.cos(t) * r), y + Math.round(Math.sin(t) * r * 0.75)]; }
    if (item === "screen" || item === "mouse") {
      var light = item === "screen", col = light ? "#f3e9d2" : "#8a6134";
      if (n === 1) {
        for (i = 3; i <= 18; i += 4) { out += '<ellipse cx="' + x + '" cy="' + y + '" rx="' + i + '" ry="' + i * 1.3 + '" fill="none" stroke="' + col + '" stroke-width="2" stroke-dasharray="' + (i * 3) + ' 5" opacity=".9"/>'; }
        return out;
      }
      out = E(x, y, 25, 17, col, ' opacity=".55" transform="rotate(' + (n * 27) + " " + x + " " + y + ')"') + E(x + 8, y - 4, 13, 10, col, ' opacity=".6"');
      for (i = 0; i < 9; i++) { a = at(i); out += C(a[0], a[1], 1.5 + i % 3, light ? "#ffffff" : "#5b3d1f", "", 0, ' opacity=".85"'); }
      return out;
    }
    if (item === "keyboard") {
      for (i = 0; i < 13; i++) {
        a = at(i);
        out += n === 2 ? E(a[0], a[1], 4 + i % 4, 3 + i % 3, "#b45309", ' opacity=".8"') : P("M" + a[0] + " " + a[1] + "l" + (3 + i % 4) + " " + (i % 3 - 3) + "l2 5Z", i % 2 ? "#d9a35b" : "#f0c987", "#7c4a12", 1);
      }
      if (n === 4) { out += P("M" + (x - 24) + " " + y + "q14 -20 26 0t24 -4", "none", "#3f2b1d", 1.6); }
      return out;
    }
    for (i = 0; i < 16; i++) { a = at(i); out += C(a[0], a[1], 4 + i % 5, i % 2 ? "#c9c0ae" : "#a89d88", "", 0, ' opacity=".9"'); }
    return out + P("M" + (x - 26) + " " + (y + 4) + "q16 -22 28 -2t26 -6M" + (x - 18) + " " + (y - 10) + "q20 26 36 12", "none", "#6f6453", 1.4);
  }

  function scene(s, p) {
    var out = "<defs>" + grad(p + "sheet", "#ffffff", "#dbe5f3") + grad(p + "dark", "#4b5872", "#182033", 1) + grad(p + "metal", "#f4f6fa", "#a9b3c5", 1) + grad(p + "case", "#59657e", "#252c3f", 1) +
      grad(p + "key", "#ffffff", "#c6cfdf") + grad(p + "sky", "#5aa9f5", "#cdeafe") + grad(p + "off", "#2b3346", "#0b0f19", 1) +
      '<filter id="' + p + 'sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#1e2f55" flood-opacity=".3"/></filter></defs>';
    out += R(0, 0, 480, 300, "url(#" + p + "sheet)", 14) + itemArt(s.item, p, s.power);
    SPOTS[s.item].forEach(function (q, i) {
      var n = i + 1;
      if (s.cleaned.indexOf(n) < 0) { out += dirt(s.item, n, q[0], q[1]); return; }
      if (s.wet) { out += [[-10, 2, 6], [8, -7, 4], [11, 9, 5]].map(function (d) { return C(q[0] + d[0], q[1] + d[1], d[2], "#7dd3fc", "#0369a1", 1.2, ' opacity=".85"') + C(q[0] + d[0] - 1.5, q[1] + d[1] - 1.5, 1.3, "#ffffff"); }).join(""); }
      else { out += P("M" + (q[0]) + " " + (q[1] - 12) + "q2 10 12 12q-10 2 -12 12q-2 -10 -12 -12q10 -2 12 -12Z", "#fbbf24", "#92400e", 1.2); }
    });
    return out;
  }

  function icon(id) {
    var art = "";
    if (id === "cloth" || id === "damp") {
      art = P("M7 12Q18 6 30 10T47 9L43 34Q32 39 23 35T9 36Z", id === "cloth" ? "#fbbf24" : "#38bdf8", "#1e3a5f", 1.5) + P("M14 17q11 -4 22 0M15 25q11 -4 22 0", "none", "#ffffff", 1.8, ' opacity=".8"');
      if (id === "damp") { art += P("M44 22q8 10 0 13q-8 -3 0 -13Z", "#e0f2fe", "#0369a1", 1.5); }
    } else if (id === "air") {
      art = R(14, 14, 18, 28, "#dc2626", 4, "#7f1d1d", 1.5) + R(18, 7, 10, 8, "#cbd5e1", 2, "#475569", 1.5) + P("M28 9H44", "none", "#b91c1c", 2.5) + P("M46 5l5 -3M47 9h6M46 13l5 3", "none", "#0369a1", 1.6) + R(14, 24, 18, 8, "#ffffff");
    } else if (id === "brush") {
      art = P("M46 6L27 24", "none", "#a16207", 7) + P("M24 21L32 29L19 42Q10 42 8 36Q9 30 24 21Z", "#475569", "#1e293b", 1.5) + P("M22 27l-9 10M26 31l-8 9", "none", "#cbd5e1", 1.4);
    } else if (id === "spray") {
      art = R(16, 19, 20, 24, "#a7f3d0", 5, "#065f46", 1.5) + R(21, 12, 10, 8, "#ffffff", 1, "#475569", 1.5) + P("M19 6H35V12H21Z", "#475569") + C(43, 7, 1.8, "#0369a1") + C(49, 4, 1.8, "#0369a1") + C(49, 12, 1.8, "#0369a1") + C(44, 13, 1.8, "#0369a1");
    } else if (id === "towel") {
      art = R(12, 9, 30, 28, "#ffffff", 3, "#64748b", 1.5) + P("M12 37l4 -4l4 4l4 -4l4 4l4 -4l4 4l4 -4l2 2", "none", "#64748b", 1.5) + [16, 24, 32].map(function (x) { return C(x + 2, 17, 1.5, "#cbd5e1") + C(x + 2, 26, 1.5, "#cbd5e1"); }).join("");
    } else {
      art = R(6, 26, 30, 15, "#7c3aed", 7, "#3b0764", 1.5) + C(13, 41, 4, "#1f2937") + C(30, 41, 4, "#1f2937") + P("M30 28C38 8 46 14 47 30", "none", "#475569", 4) + P("M42 30H52L50 37H44Z", "#1f2937");
    }
    return '<svg viewBox="0 0 54 46" width="48" height="41" aria-hidden="true" focusable="false">' + R(0, 0, 54, 46, "#f1f5fb", 8) + art + "</svg>";
  }

  /* ---------- 3. The screen ---------- */

  function draw(box, ui) {
    var v = box.clean = { p: "clean" + (++uid) + "-", spots: [], tools: {}, steps: {} };
    var s = ui.s, chips = ui.el("ul", "clean-chips");
    v.chips = [0, 1, 2, 3].map(function () { var li = ui.el("li", "clean-chip"); chips.appendChild(li); return li; });
    var stage = ui.el("div", "clean-stage");
    v.svg = G.document.createElementNS("http://www.w3.org/2000/svg", "svg");
    v.svg.setAttribute("viewBox", "0 0 480 300");
    v.svg.setAttribute("aria-hidden", "true");
    stage.appendChild(v.svg);
    SPOTS[s.item].forEach(function (q, i) {
      var b = ui.button("clean-spot", "", function () { ui.act("use", { spot: i + 1 }); });
      b.style.left = (q[0] / 4.8) + "%";
      b.style.top = (q[1] / 3) + "%";
      v.spots.push(b);
      stage.appendChild(b);
    });
    function row(cls, label, list) {
      var g = ui.el("div", cls);
      g.setAttribute("role", "group");
      g.setAttribute("aria-label", label);
      list.forEach(function (x) { g.appendChild(x); });
      return g;
    }
    function step(name, text) { var b = v.steps[name] = ui.button("clean-step", text, function () { ui.act(name); }); return b; }
    var tools = Object.keys(TOOLS).map(function (id) {
      var b = v.tools[id] = ui.button("clean-tool", "", function () { ui.act("tool", { id: id }); });
      b.innerHTML = icon(id);
      b.appendChild(ui.el("span", "clean-name", TOOLS[id]));
      return b;
    });
    box.appendChild(chips);
    box.appendChild(row("clean-steps", "Before you clean", [step("off", "Turn off"), step("unplug", "Unplug")]));
    box.appendChild(stage);
    box.appendChild(row("clean-tools", "Tools", tools));
    box.appendChild(row("clean-steps clean-steps--after", "After you clean", [step("dry", "Let it dry"), step("plug", "Plug in"), step("start", "Turn on")]));
  }

  function update(box, ui) {
    var v = box.clean, s = ui.s;
    v.svg.innerHTML = scene(s, v.p);
    var chips = [["Power: " + (s.power ? "on" : "off"), !s.power], ["Plug: " + (s.plugged ? "in" : "out"), !s.plugged],
      [s.wet ? "Wet" : "Dry", !s.wet], ["Spots left: " + s.dirty, !s.dirty]];
    v.chips.forEach(function (li, i) { li.textContent = chips[i][0]; li.classList.toggle("is-ok", chips[i][1]); });
    v.spots.forEach(function (b, i) {
      var gone = s.cleaned.indexOf(i + 1) >= 0, label = "Spot " + (i + 1) + ": " + ITEMS[s.item].spots[i] + (gone ? ", clean" : ", dirty");
      b.setAttribute("aria-label", label);
      b.title = label;
      b.classList.toggle("is-clean", gone);
    });
    Object.keys(v.tools).forEach(function (id) { v.tools[id].setAttribute("aria-pressed", s.tool === id ? "true" : "false"); });
  }

  Lab.add("clean", { init: init, acts: acts, draw: draw, update: update });
}(typeof globalThis !== "undefined" ? globalThis : window));
