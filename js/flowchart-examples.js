/* Flowcharts, part 2: the ready-made examples in the Flowchart Creator, written as pseudocode (js/flowchart-core.js draws them).
   window.FlowchartExamples = [{ id, title, code }]. scripts/test_flowchart_core.js runs every one. */
(function (list) {
  "use strict";
  if (typeof module !== "undefined" && module.exports) { module.exports = list; } else { window.FlowchartExamples = list; }
})([
  { id: "pass", title: "Pass or fail (one decision)", code: 'INPUT Score\nIF Score >= 50 THEN\n  OUTPUT "Pass"\nELSE\n  OUTPUT "Try again"\nENDIF' },
  { id: "tea", title: "Make a cup of tea (everyday steps)", code: "Fill the kettle\nSwitch it on\nREPEAT\n  Wait 30 seconds\nUNTIL Has the water boiled?\nPour the water on the tea bag\nIF Do you want milk? THEN\n  Add milk\nENDIF\nDrink your tea" },
  { id: "area", title: "Area of a rectangle (steps in order)", code: 'INPUT Length\nINPUT Width\nArea ← Length * Width\nOUTPUT "Area: ", Area' },
  { id: "table", title: "Times table (count with a loop)", code: "INPUT Number\nFOR Count ← 1 TO 5\n  Answer ← Number * Count\n  OUTPUT Count, \" x \", Number, \" = \", Answer\nNEXT Count" },
  { id: "total", title: "Add numbers until 0 is typed", code: 'Total ← 0\nINPUT Number\nWHILE Number <> 0 DO\n  Total ← Total + Number\n  INPUT Number\nENDWHILE\nOUTPUT "Total: ", Total' },
  { id: "password", title: "Password with three tries", code: 'Tries ← 0\nREPEAT\n  INPUT Password\n  Tries ← Tries + 1\nUNTIL Password = "tiger7" OR Tries = 3\nIF Password = "tiger7" THEN\n  OUTPUT "Welcome"\nELSE\n  OUTPUT "Locked out"\nENDIF' },
  { id: "largest", title: "Largest of five numbers", code: 'INPUT Largest\nFOR Count ← 2 TO 5\n  INPUT Number\n  IF Number > Largest THEN\n    Largest ← Number\n  ENDIF\nNEXT Count\nOUTPUT "Largest: ", Largest' },
  { id: "menu", title: "Menu choice (CASE)", code: 'INPUT Choice\nCASE OF Choice\n  1 : OUTPUT "New game"\n  2 : OUTPUT "Load game"\n  3 : OUTPUT "Settings"\n  OTHERWISE OUTPUT "Not on the menu"\nENDCASE' }
]);
