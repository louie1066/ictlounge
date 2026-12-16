/* Timeline menu card (Computing History Timeline index and every development page).
   The list shows 8 links at a time and scrolls for the rest: this script measures the height of the first 8 links
   (their text wraps, so the height is not fixed) and passes it to the CSS as --tl-8. On a development page the list is
   scrolled so the current development is in the middle. Without JavaScript the whole list shows. */
(function () {
  "use strict";

  var LIMIT = 8;
  var list = document.querySelector("ol.tl-side");
  if (!list || list.children.length <= LIMIT) { return; }

  function size() {
    var height = list.children[LIMIT].offsetTop - list.children[0].offsetTop;   // from the first link to the top of the ninth
    list.style.setProperty("--tl-8", height + "px");
    list.classList.add("tl-side--scroll");
  }

  function showCurrent() {
    var current = list.querySelector('[aria-current="page"]');
    if (!current) { return; }
    var item = current.closest("li");
    list.scrollTop = Math.max(0, item.offsetTop - list.children[0].offsetTop - (list.clientHeight - item.offsetHeight) / 2);
  }

  size();
  showCurrent();
  window.addEventListener("load", function () { size(); showCurrent(); });   // fonts and pictures can change the line breaks
  window.addEventListener("resize", size);
})();
