/* Solved past papers (lessons/<course>-<paper>-solved.html).
   js/quiz.js shuffles the answers of a past paper test each time it is taken, and saves the new order in this browser.
   This script puts the answers on the solved page in that same order, so the letters A to D match the test.
   If the test has not been taken in this browser, the page keeps the order it was built with. */
(function () {
  "use strict";
  var paper = document.querySelector(".quiz[data-paper]");
  if (!paper) return;
  var name = "paper-order:" + paper.getAttribute("data-paper");
  var note = document.querySelector(".pp-order-note");

  // Move the answers of every question into the saved order and rewrite the letters.
  function apply() {
    var order;
    try { order = JSON.parse(localStorage.getItem(name)); } catch (e) { return; }
    if (!order || typeof order !== "object") return;
    paper.querySelectorAll(".quiz-q").forEach(function (card) {
      var list = card.querySelector(".quiz-options");
      var saved = order[card.getAttribute("data-q")];
      // A tick table has rows instead of a list of options: its rows are moved in the same way.
      var isTable = !list;
      if (isTable) list = card.querySelector(".pp-ticks tbody");
      if (!list || !Array.isArray(saved)) return;
      var byValue = {};
      Array.prototype.forEach.call(list.children, function (el) { byValue[isTable ? el.getAttribute("data-row") : el.querySelector("input").value] = el; });
      // Skip a saved order that does not fit this question (the paper may have changed since the test was taken).
      if (saved.slice().sort().join() !== Object.keys(byValue).sort().join()) return;
      saved.forEach(function (value, pos) {
        list.appendChild(byValue[value]);
        if (!isTable) byValue[value].querySelector(".quiz-letter").textContent = "ABCD".charAt(pos);
      });
    });
    if (note) note.hidden = false;
  }

  apply();
  // The test was started again in another tab: follow its new order.
  window.addEventListener("storage", function (e) { if (e.key === name) apply(); });
  // The page was reopened with the Back button: read the order again.
  window.addEventListener("pageshow", function (e) { if (e.persisted) apply(); });
})();
