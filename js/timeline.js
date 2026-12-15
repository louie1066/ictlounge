/* Computing History Timeline (blog/computing-history-timeline/index.html). The timeline is a list of links that scrolls
   sideways; this script adds:
   1. Arrow buttons that move it about one screen at a time (greyed out at each end)
   2. Era buttons that jump to the first development of that era
   3. Drag to scroll with a mouse (touch screens already swipe), without opening a link at the end of a drag
   4. Left and right arrow keys while the timeline has focus
   Without JavaScript the timeline still scrolls and every link works. */
(function () {
  "use strict";

  var root = document.querySelector("[data-timeline]");
  if (!root) { return; }
  var view = root.querySelector("[data-tl-viewport]");
  var prev = root.querySelector("[data-tl-prev]");
  var next = root.querySelector("[data-tl-next]");
  var reduce = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

  function scrollByScreens(direction) {
    view.scrollBy({ left: direction * view.clientWidth * 0.8, behavior: reduce ? "auto" : "smooth" });
  }

  // 1. Arrows: off at the ends, and both hidden when everything fits on the screen
  function updateArrows() {
    var max = view.scrollWidth - view.clientWidth;
    prev.disabled = view.scrollLeft <= 2;
    next.disabled = view.scrollLeft >= max - 2;
    root.classList.toggle("tl--fits", max <= 2);
  }
  prev.addEventListener("click", function () { scrollByScreens(-1); });
  next.addEventListener("click", function () { scrollByScreens(1); });
  view.addEventListener("scroll", updateArrows, { passive: true });
  window.addEventListener("resize", updateArrows);

  // 2. Era buttons: bring that era's first development to the left edge of the timeline
  root.querySelectorAll("[data-era-jump]").forEach(function (button) {
    button.addEventListener("click", function () {
      var item = root.querySelector('.tl-item[data-era="' + button.getAttribute("data-era-jump") + '"]');
      if (!item) { return; }
      view.scrollTo({ left: item.offsetLeft - 16, behavior: reduce ? "auto" : "smooth" });
      var link = item.querySelector("a");
      if (link) { link.focus({ preventScroll: true }); }
    });
  });

  // 3. Drag with a mouse. A drag of more than 5 pixels stops the click that would follow it.
  var down = false;
  var startX = 0;
  var startLeft = 0;
  var dragged = false;
  view.addEventListener("pointerdown", function (e) {
    if (e.pointerType !== "mouse" || e.button !== 0) { return; }
    down = true; dragged = false;
    startX = e.clientX; startLeft = view.scrollLeft;
  });
  window.addEventListener("pointermove", function (e) {
    if (!down) { return; }
    var dx = e.clientX - startX;
    if (Math.abs(dx) > 5) {
      dragged = true;
      root.classList.add("tl--dragging");
    }
    if (dragged) { view.scrollLeft = startLeft - dx; }
  });
  window.addEventListener("pointerup", function () {
    down = false;
    root.classList.remove("tl--dragging");
  });
  view.addEventListener("click", function (e) {
    if (dragged) { e.preventDefault(); dragged = false; }
  }, true);
  view.addEventListener("dragstart", function (e) { e.preventDefault(); });   // stops pictures being dragged out

  // 4. Arrow keys while the timeline itself has focus (links inside keep their normal Tab order)
  view.addEventListener("keydown", function (e) {
    if (e.target !== view) { return; }
    if (e.key === "ArrowRight") { e.preventDefault(); scrollByScreens(1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); scrollByScreens(-1); }
  });

  updateArrows();
})();
