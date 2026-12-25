/* Access Intermediate (for IGCSE ICT): the extra pages of the course, on top of js/access-course.js (window.AccessCourse).
   Load order: this file, js/access-course.js, js/py-course.js. It gives window.AccessMore.

   1. Import Text Wizard, Field Options page ("importMore": true in a step's "base"): a name, a data type and Do Not Import
      for each column of the file, and Advanced > Date Order. access-course.js does the import itself (importFile). */
(function () {
  "use strict";

  // The data types in the list of the wizard -> [type, size] of the engine
  var TYPES = [["Short Text", "text", ""], ["Long Integer", "number", "Long Integer"], ["Double", "number", "Double"], ["Currency", "money", ""], ["Date With Time", "date", ""], ["Yes/No", "yesno", ""]];
  function label(c) { return TYPES.filter(function (x) { return x[1] === c.type && (!x[2] || x[2] === (c.size || "Long Integer")); })[0][0]; }

  // o: what the wizard knows so far. h: helpers of access-course.js. back and next: the pages before and after
  function fieldPage(o, h, back, next) {
    var lines = h.splitCsv(o.file.text, o.sep), names = o.head ? lines.shift() : lines[0].map(function (x, i) { return "Field" + (i + 1); });
    var key = o.file.name + o.sep + o.head;
    if (o.colsFor !== key) { o.cols = h.importCols(names, lines, o.order); o.colsFor = key; o.keyName = ""; }
    var at = 0;
    var which = h.picker("Column", names.map(function (n, i) { return [String(i), n]; }), "0");
    var name = h.textField("Field Name", o.cols[0].name);
    var type = h.picker("Data Type", TYPES.map(function (x) { return [x[0], x[0]]; }), label(o.cols[0]));
    var skip = h.option("checkbox", "", "Do not import field (Skip)", false);
    var order = h.picker("Advanced: Date Order", [["MDY", "MDY"], ["DMY", "DMY"]], o.order);
    var look = h.elx("p", "acc-ask"), msg = h.message();
    function keep() { var c = o.cols[at], t = TYPES.filter(function (x) { return x[0] === type[1].value; })[0]; c.name = name[1].value.trim(); c.type = t[1]; c.size = t[2]; c.skip = skip[1].checked; }
    function show() {
      var c = o.cols[at];
      name[1].value = c.name; type[1].value = label(c); skip[1].checked = c.skip;
      look.textContent = "In the file: " + lines.slice(0, 4).map(function (l) { return l[at] || "(empty)"; }).join("  |  ");
    }
    which[1].addEventListener("change", function () { keep(); at = +which[1].value; show(); });
    order[1].addEventListener("change", function () {   // a new date order: Access reads the dates again
      keep();
      o.order = order[1].value;
      h.importCols(names, lines, o.order).forEach(function (x, i) { if (x.type === "date") { o.cols[i].type = "date"; o.cols[i].size = ""; } });
      show();
    });
    function leave(to) { keep(); h.shut(); to(); }
    function forward() {
      keep();
      var empty = o.cols.filter(function (c) { return !c.skip && !c.name; }).length;
      if (empty) { msg.textContent = "Every field needs a name."; return; }
      leave(next);
    }
    show();
    h.ask("Import Text Wizard", [which[0], look, name[0], type[0], skip[0], order[0], msg], h.foot(function () { leave(back); }, forward), h.keys(forward));
    which[1].focus({ preventScroll: true });
  }

  var api = { fieldPage: fieldPage };
  if (typeof window !== "undefined") { window.AccessMore = api; }
  if (typeof module !== "undefined") { module.exports = api; }
})();
