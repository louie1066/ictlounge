/* Goal Seek for Excel Advanced (Section 9). Loads before js/excel-advanced.js, which calls it when a sheet has "goalseek" in its "adv" list.

   Data > Forecast > What-If Analysis > Goal Seek: three boxes (Set cell, To value, By changing cell), then a Goal Seek Status box with OK and Cancel.
   The Set cell must hold a formula and the By changing cell a number (or nothing). The answer is typed over the old input, as in Excel, and Undo brings it back.
   Different from Excel: the status box says what will change, and the sheet changes after OK (Excel already shows the new numbers behind the box); the answer
   is exact to about 10 digits (Excel stops within about 0.001 of the target).

   Solution line: "Goal Seek: B9 to 0 by changing B3".
   Check: goal_seek ("cell": the Set cell, "to": the target, "by": the By changing cell): Goal Seek was used with these three boxes, and the Set cell still shows the target.
   Saved with the sheet's other extras ("_adv"): gs, the last searches on this sheet. */
(function () {
  "use strict";
  var X = null, KEEP = 6;

  // Tries inputs until the Set cell shows the target. sh: { cells, names, other }. Returns { x, val } or { why }
  function seek(sh, set, to, by) {
    var raw = sh.cells[set] || "", was = sh.cells[by] || "", tries = 0;
    if (!X.isFormula(raw)) { return { why: "The Set cell must hold a formula. " + set + (raw === "" ? " is empty." : " holds a typed value.") }; }
    if (X.isFormula(was)) { return { why: "The By changing cell must hold a typed number. " + by + " holds a formula." }; }
    var start = was === "" ? 0 : X.makeSheet(sh.cells, sh.names, sh.other).value(by);
    if (typeof start !== "number") { return { why: "The By changing cell must hold a number. " + by + " holds text." }; }
    var near = Math.max(1e-9, Math.abs(to) * 1e-12), best = null;
    function gap(x) {   // how far the result is from the target with x as the input
      var c = Object.assign({}, sh.cells), v;
      c[by] = String(x); tries++;
      v = X.makeSheet(c, sh.names, sh.other).value(set);
      v = typeof v === "number" ? v - to : NaN;
      if (!isNaN(v) && (!best || Math.abs(v) < Math.abs(best.g))) { best = { x: x, g: v }; }
      return v;
    }
    // Follow the slope, as Excel does
    var x0 = start, g0 = gap(x0), step = Math.max(Math.abs(x0) * 0.01, 0.01), x1 = x0 + step, g1 = gap(x1), x2;
    while (tries < 100 && Math.abs(best ? best.g : 1) > near && isFinite(g0) && isFinite(g1) && g1 !== g0) {
      x2 = x1 - g1 * (x1 - x0) / (g1 - g0);
      if (!isFinite(x2)) { break; }
      x0 = x1; g0 = g1; x1 = x2; g1 = gap(x1);
    }
    // Or look for two inputs on different sides of the target and halve the gap between them
    if (!best || Math.abs(best.g) > near) {
      var lo = null, hi = null, a = start, ga = gap(a), w, b, gb, k;
      for (w = Math.max(1, Math.abs(start) * 0.1), k = 0; k < 40 && lo === null; k++, w *= 1.6) {
        [start + w, start - w].some(function (v) { b = v; gb = gap(b); if (isFinite(ga) && isFinite(gb) && ga * gb < 0) { lo = a; hi = b; return true; } return false; });
      }
      for (k = 0; lo !== null && k < 200 && Math.abs(best.g) > near; k++) { b = (lo + hi) / 2; gb = gap(b); if (ga * gb > 0) { lo = b; ga = gb; } else { hi = b; } }
    }
    if (!best || Math.abs(best.g) > 0.001) { return { why: "Goal Seek may not have found a solution for " + set + ". Check that the formula in " + set + " uses " + by + ", and that the target is possible." }; }
    var tidy = Number(best.x.toPrecision(10)), g = gap(tidy);   // 25, not 25.000000000003
    if (Math.abs(g) > 0.001) { tidy = best.x; g = best.g; }
    return { x: tidy, val: Math.abs(g) < 1e-7 ? to : g + to };
  }

  function sheetOf(s, names, other) { return { cells: s.cells, names: names, other: other }; }
  // A cell of the task that must stay as it is cannot be changed by Goal Seek either
  function fixed(s, k) { return !!s.start && Object.prototype.hasOwnProperty.call(s.start.cells, k) && s.start.open.indexOf(k) === -1; }
  function look(s, op, names, other) {
    if (op.set !== op.by && fixed(s, op.by) && !X.isFormula(s.cells[op.by] || "")) { return { why: op.by + " is part of the task, so it stays as it is. Choose the input that you may change." }; }
    return seek(sheetOf(s, names, other), op.set, op.to, op.by);
  }
  function apply(s, op, names, other) {
    var got = look(s, op, names, other);
    if (got.why) { return got.why; }
    s.cells[op.by] = String(got.x);
    s.gs = (s.gs || []).concat([{ set: op.set, to: op.to, by: op.by }]).slice(-KEEP);
    return "";
  }

  function parseLine(t) {   // an op, null (a mistake in the line) or undefined (not one of these lines)
    if (!/^Goal Seek\b/i.test(t)) { return undefined; }
    var m = /^Goal Seek: ([A-Za-z]{1,3}\d+) to (-?\d+(?:\.\d+)?) by changing ([A-Za-z]{1,3}\d+)$/i.exec(t);
    return m && X.parseRef(m[1]) && X.parseRef(m[3]) ? { set: m[1].toUpperCase(), to: Number(m[2]), by: m[3].toUpperCase() } : null;
  }

  function check(c, s, names, other) {
    var list = s.gs || [], last = list[list.length - 1], v, hit = list.some(function (g) { return g.set === c.cell && g.by === c.by && Math.abs(g.to - c.to) < 1e-9; });
    if (!last) { return { ok: false, got: "Goal Seek is not used yet" }; }
    if (!hit) {
      return { ok: false, got: last.set !== c.cell ? "The Set cell was " + last.set + ". Which cell holds the result you want?" : last.by !== c.by ? "The By changing cell was " + last.by + ". Which input may change?" : "The To value was " + last.to + ". Read the target again" };
    }
    v = X.makeSheet(s.cells, names, other).value(c.cell);
    return { ok: typeof v === "number" && Math.abs(v - c.to) < 0.001, got: c.cell + " shows " + X.display(v) + " now. Run Goal Seek again" };
  }

  /* ---------- The box on the page ----------
     c: as in attach() of js/excel-advanced.js. h: { run(op, said, what), sheet(), names(), other() } */
  function attach(c, h) {
    var boxes = null, at = null;   // the open box, and the field that a click on the sheet fills in
    function open(old) {
      if (c.editing() && !c.commit()) { return; }
      var a = c.sel(), here = X.refKey(a.col, a.row), P, row = c.elx("div", "xl-panel-row");
      old = old || { set: here, to: "", by: "" };
      c.panelOpen("Goal Seek", "xl-gsbox"); P = c.panel();
      boxes = {};
      [["set", "Set cell"], ["to", "To value"], ["by", "By changing cell"]].forEach(function (f) {
        var lab = c.elx("label", "xl-panel-field"), inp = c.elx("input", "xl-dv-in");
        inp.type = "text"; inp.maxLength = 14; inp.value = old[f[0]]; inp.spellcheck = false;
        inp.setAttribute("autocomplete", "off"); inp.setAttribute("autocapitalize", "characters"); inp.setAttribute("autocorrect", "off");
        inp.addEventListener("focus", function () { at = f[0]; mark(); });
        inp.addEventListener("input", mark);
        inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
        lab.appendChild(c.elx("span", null, f[1])); lab.appendChild(inp); row.appendChild(lab);
        boxes[f[0]] = inp;
      });
      P.appendChild(row);
      P.appendChild(c.elx("p", "xl-ce-note", "Type a cell name, or put the cursor in a box and " + (c.coarse ? "tap" : "click") + " the cell on the sheet."));
      c.panelButtons("OK", go);
      (boxes[old.to === "" ? "to" : "set"]).focus();
      mark();
      c.say("Fill in the three boxes, then click OK.");
    }
    function ref(text) { var r = X.parseRef(String(text).trim().replace(/\$/g, "").toUpperCase()); return r && r.col <= c.cfg.cols && r.row <= c.cfg.rows ? X.refKey(r.col, r.row) : ""; }
    function isOpen() { return !!boxes && !c.panel().hidden && c.panel().contains(boxes.set); }
    function mark() {   // colour the two cells while the box is open
      var on = isOpen(), a = on ? ref(boxes.set.value) : "", b = on ? ref(boxes.by.value) : "";
      Object.keys(c.tds).forEach(function (k) { c.tds[k].classList.toggle("gs-set", k === a); c.tds[k].classList.toggle("gs-by", k === b && k !== a); });
    }
    function read() {
      var t = boxes.to.value.trim().replace(/[$,\s]/g, ""), op = { set: ref(boxes.set.value), by: ref(boxes.by.value), to: Number(t) };
      if (!op.set) { return fail("set", "Type one cell in the Set cell box, such as B9."); }
      if (t === "" || !isFinite(op.to)) { return fail("to", "Type a number in the To value box. A cell name does not work there."); }
      if (!op.by) { return fail("by", "Type one cell in the By changing cell box, such as B3."); }
      return op;
    }
    function fail(k, why) { c.say(why, true); boxes[k].focus(); return null; }
    function go() {
      var op = read(), got, old;
      if (!op) { return; }
      old = { set: op.set, to: String(op.to), by: op.by };
      got = look(h.sheet(), op, h.names(), h.other());
      if (got.why) { c.say(got.why, true); return; }
      var was = X.display(X.makeSheet(h.sheet().cells, h.names(), h.other()).value(op.by)) || "empty", now = X.display(got.x), P;
      c.panelOpen("Goal Seek Status", "xl-gsbox"); P = c.panel(); boxes = null; mark();
      P.appendChild(c.elx("p", null, "Goal Seeking with Cell " + op.set + " found a solution."));
      P.appendChild(c.elx("p", null, "Target value: " + X.display(op.to) + ". Current value: " + X.display(got.val) + "."));
      P.appendChild(c.elx("p", "gs-new", op.by + " changes from " + was + " to " + now + "."));
      c.panelButtons("OK", function () {
        c.closePanel(false);
        h.run(op, op.by + " now holds " + now + ", and " + op.set + " shows " + X.display(got.val) + ".", op.by + " holds " + was + " again");
        c.focusGrid();
      });
      var back = c.elx("button", "quiz-button pdf-secondary", "Change the boxes");
      back.type = "button";
      back.addEventListener("click", function () { open(old); });
      P.querySelector(".xl-panel-cancel").parentNode.appendChild(back);
      P.querySelector(".xl-panel-ok").focus();
      c.say("Goal Seek found a solution: " + op.by + " = " + now + ". Click OK to keep it, or Cancel to leave the sheet as it is.");
    }
    return {
      ribbon: function (group, btn) { var g = group("Data > Forecast"); btn(g, "xl-rb-adv", "Goal Seek\u2026", "What-If Analysis > Goal Seek: find the input that gives the result you want", function () { open(null); }); },
      onSel: function () { if (!isOpen() || at === "to" || !at) { return; } var a = c.sel(); boxes[at].value = X.refKey(a.col, a.row); mark(); },
      paint: mark,
      help: function () { return " Goal Seek: " + (c.coarse ? "tap" : "click") + " the cell with the result, then the Goal Seek\u2026 button."; }
    };
  }

  var api = { use: function (lib) { X = lib; }, seek: seek, apply: apply, parseLine: parseLine, checks: ["goal_seek"], check: check, attach: attach };
  if (typeof window !== "undefined") { window.ExcelGoalSeek = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
