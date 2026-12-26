/* Data Analysis Basic (data-course/): worksheet functions that only this course needs. It loads before js/excel-course.js, which asks for it with DS().
   Without this file the other Excel courses work as before.

   MEDIAN (the middle number), MODE.SNGL and MODE (the number that comes most often), PROPER, UPPER and LOWER (capital letters), and
   TEXT (a number or date as text, such as TEXT(A2,"dddd")). They follow Microsoft's pages (checked 26 Dec 2026):
   - MEDIAN of an even count is the average of the two numbers in the middle. Text and empty cells in a range are left out.
   - MODE.SNGL gives #N/A when no number comes twice. With a tie, it gives the one that comes first in the list.
   - PROPER gives a capital to the first letter and to each letter after a character that is not a letter. */
(function () {
  "use strict";
  var X = null;   // the helpers of js/excel-course.js
  var LIST = ["MEDIAN", "MODE.SNGL", "MODE", "PROPER", "UPPER", "LOWER", "TEXT"];

  function work(node, get) {
    var name = node.name, a = node.args, nums, seen = {}, best = 0, out = null, s, v;
    var need = function (lo, hi) { if (a.length < lo || a.length > hi) { throw new X.XlError("#N/A"); } };
    if (name === "MEDIAN" || name === "MODE.SNGL" || name === "MODE") {
      need(1, 255);
      nums = X.numbersOf(a, get);
      if (name === "MEDIAN") {
        if (!nums.length) { throw new X.XlError("#NUM!"); }
        nums = nums.slice().sort(function (p, q) { return p - q; });
        s = Math.floor(nums.length / 2);
        return nums.length % 2 ? nums[s] : (nums[s - 1] + nums[s]) / 2;
      }
      nums.forEach(function (n) { seen[n] = (seen[n] || 0) + 1; best = Math.max(best, seen[n]); });
      if (best < 2) { throw new X.XlError("#N/A"); }
      nums.some(function (n) { if (seen[n] === best) { out = n; return true; } return false; });
      return out;
    }
    if (name === "TEXT") {
      need(2, 2);
      v = X.evalNode(a[0], get); s = X.toText(X.evalNode(a[1], get));
      if (v === null) { v = 0; }
      return typeof v === "number" ? X.fmtValue(v, { nf: "custom", code: s }, "") : X.toText(v);
    }
    need(1, 1);
    s = X.toText(X.evalNode(a[0], get));
    if (name === "UPPER") { return s.toUpperCase(); }
    if (name === "LOWER") { return s.toLowerCase(); }
    return s.toLowerCase().replace(/(^|[^A-Za-z\u00C0-\u024F])([a-z\u00E0-\u024F])/g, function (m, p, q) { return p + q.toUpperCase(); });
  }

  var api = { list: LIST, work: work, use: function (lib) { X = lib; LIST.forEach(function (n) { if (X.FUNCS.indexOf(n) === -1) { X.FUNCS.push(n); } }); } };
  if (typeof window !== "undefined") { window.ExcelDataFns = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
