/* Flowchart Creator (content/tools/flowchart-creator.html): puts the flowchart board on the tool page with everything switched on,
   and draws the symbols in the "flowchart symbols" table. The work is done in js/flowchart-core.js and js/flowchart-board.js. */
(function () {
  "use strict";
  const examples = window.FlowchartExamples;
  document.querySelectorAll("[data-flowchart]").forEach(function (box) {
    box.hidden = false;
    window.FlowchartBoard.create(box, { code: examples[0].code, scene: examples[0].scene, examples: examples, pseudocode: true, files: true });
  });
  document.querySelectorAll("[data-flowchart-symbol]").forEach(function (box) {
    const s = { id: 1, type: box.getAttribute("data-flowchart-symbol"), text: box.getAttribute("data-text"), x: 100, y: 10 };
    box.innerHTML = window.Flowchart.toSvg({ words: ["Yes", "No"], shapes: [s], lines: [] }, { background: false });
  });
})();
