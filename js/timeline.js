/* Computing History Timeline (blog/computing-history-timeline/index.html). The timeline is a list of links that scrolls
   sideways; this script adds:
   1. Arrow buttons that move it about one screen at a time (greyed out at each end)
   2. Era buttons that jump to the first development of that era
   3. Drag to scroll with a mouse (touch screens already swipe), without opening a link at the end of a drag
   4. Left and right arrow keys while the timeline has focus
   5. From 1024px wide the cards snake instead of scrolling: row 1 runs left to right, row 2 right to left, and so on, with a
      connector at each turn. The page order (and Tab order) stays oldest first; only each card's grid row and column are set.
   6. Bold decade labels (1600s, 1900s, 1950s...) sit on the line.
   7. Ancient cards get a year flag (18,000 BCE start, 2500 BCE, 150 BCE, 100 BCE) on the empty side of the line.
   8. Small arrows on the line show which way to read it, wherever a stretch of line has no year label.
   Without JavaScript the timeline still scrolls (or wraps) and every link works. */
(function () {
  "use strict";

  var root = document.querySelector("[data-timeline]");
  if (!root) { return; }
  var view = root.querySelector("[data-tl-viewport]");
  var prev = root.querySelector("[data-tl-prev]");
  var next = root.querySelector("[data-tl-next]");
  var reduce = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  var wide = window.matchMedia ? window.matchMedia("(min-width: 1024px)") : { matches: false };
  var track = root.querySelector(".tl-track");
  var items = Array.prototype.slice.call(root.querySelectorAll(".tl-item"));

  // 5. Snake layout. Reads the column count the grid has right now and places each card in its row and column.
  function layoutSnake() {
    items.forEach(function (item) {
      item.style.gridRow = ""; item.style.gridColumn = ""; item.classList.remove("tl-item--rtl", "tl-item--below");
      var old = item.querySelector(".tl-turn");
      if (old) { old.remove(); }
      Array.prototype.forEach.call(item.querySelectorAll(".tl-dir"), function (a) { a.remove(); });
    });
    if (!wide.matches) { view.setAttribute("tabindex", "0"); addArrows(items.length); return; }
    view.removeAttribute("tabindex");   // nothing scrolls on a wide screen, so the box is not a stop for the keyboard
    var cols = getComputedStyle(track).gridTemplateColumns.split(" ").length;
    items.forEach(function (item, i) {
      var row = Math.floor(i / cols);
      var pos = i % cols;
      var leftToRight = row % 2 === 0;
      item.style.gridRow = String(row + 1);
      var column = leftToRight ? pos + 1 : cols - pos;
      item.style.gridColumn = String(column);
      if (column % 2 === 0) { item.classList.add("tl-item--below"); }   // odd columns above the line, even below: rows interlock
      if (!leftToRight) { item.classList.add("tl-item--rtl"); }   // labels sit at the side the line comes in from
      if (pos === cols - 1 && i < items.length - 1) {   // last card in the row: the line turns down to the next row
        var turn = document.createElement("span");
        turn.className = "tl-turn " + (leftToRight ? "tl-turn--right" : "tl-turn--left");
        turn.setAttribute("aria-hidden", "true");
        item.appendChild(turn);
      }
    });
    addArrows(cols);
  }
  // 8. Direction arrows on the line (cols = cards per row; one row when the timeline scrolls). An arrow goes where the line has room:
  //    between two cards with no year label beside the gap, before the first dot of a row, and after the last dot of a row (where
  //    the line turns down). On right-to-left rows the CSS flips the arrow.
  function free(item, side) { return !item.querySelector(".tl-year--" + side); }
  function arrow(item, where) {
    var a = document.createElement("span");
    a.className = "tl-dir tl-dir--" + where; a.setAttribute("aria-hidden", "true");
    item.appendChild(a);
  }
  function addArrows(cols) {
    items.forEach(function (item, i) {
      var pos = i % cols, last = i === items.length - 1;
      if (pos === 0 && free(item, "entry")) { arrow(item, "start"); }
      if (last) { return; }
      if (pos === cols - 1) { if (free(item, "exit")) { arrow(item, "end"); } }
      else if (free(item, "exit") && free(items[i + 1], "entry")) { arrow(item, "gap"); }
    });
  }
  // 6. Key years on the line. Each mark gets a bold label on the line. If a card falls in that period (data-year), the label sits
  //    just before the first of them; if none does, it sits just after the last card before that period, so the line still shows
  //    where, say, the 1920s start. A card has room for one label on each side of its dot; a mark with no room is left out.
  var marks = [1, 800, 1000, 1200, 1400, 1500, 1600, 1700, 1800];
  for (var y = 1900; y <= 2020; y += 10) { marks.push(y); }
  function yearOf(item) { return parseFloat(item.getAttribute("data-year")); }
  function addLabel(item, text, side) {
    if (item.querySelector(".tl-year--" + side)) { return; }
    var tag = document.createElement("span");
    tag.className = "tl-year tl-year--" + side; tag.setAttribute("aria-hidden", "true"); tag.textContent = text;
    item.appendChild(tag);
  }
  marks.forEach(function (m) {
    var span = m < 1900 ? 100 : 10, first = -1, before = -1;
    for (var i = 0; i < items.length; i++) {
      var yr = yearOf(items[i]);
      if (yr < m) { before = i; } else if (first < 0) { first = i; }
    }
    if (first >= 0 && yearOf(items[first]) < m + span) { addLabel(items[first], m === 1 ? "1 CE" : m + "s", "entry"); }
    else if (before >= 0) { addLabel(items[before], m === 1 ? "1 CE" : m + "s", "exit"); }
  });
  // 7. Ancient years: each card of the ancient era also gets a year flag on the empty side of the line (desktop snake only, the CSS
  //    hides it elsewhere), and the first one is marked as the start of the timeline. A year before -10000 is "years ago" in the
  //    data, so 20,000 years ago is shown as 18,000 BCE (2,000 years have passed since year 1).
  items.forEach(function (item, i) {
    if (item.getAttribute("data-era") !== "ancient") { return; }
    var yr = yearOf(item), n = yr <= -10000 ? Math.abs(yr) - 2000 : Math.abs(yr);
    var flag = document.createElement("span");
    flag.className = "tl-flag"; flag.setAttribute("aria-hidden", "true");
    flag.innerHTML = (i === 0 ? '<span class="tl-flag-start">Start</span>' : "") + (n >= 10000 ? n.toLocaleString("en") : String(n)) + " BCE";
    item.appendChild(flag);
  });
  var lastWidth = 0;
  function onResize() {
    var w = track.clientWidth;
    if (w !== lastWidth) { lastWidth = w; layoutSnake(); }
  }
  layoutSnake();
  lastWidth = track.clientWidth;
  window.addEventListener("resize", onResize);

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
      if (wide.matches) {   // snake layout: the page scrolls, not the timeline
        item.scrollIntoView({ block: "center", behavior: reduce ? "auto" : "smooth" });
      } else {
        view.scrollTo({ left: item.offsetLeft - 16, behavior: reduce ? "auto" : "smooth" });
      }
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
