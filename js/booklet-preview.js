/* Booklet preview (unit pages, generate.py booklet_card). The pages are a scrolling row that already works without
   JavaScript. This script reveals the controls: previous and next arrows, a page counter, thumbnails and full screen.
   Only the free preview pages exist on the site, so there is nothing else to protect here. */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function init(box) {
    var strip = box.querySelector(".bk-strip");
    var pages = strip.children;
    var prev = box.querySelector(".bk-prev");
    var next = box.querySelector(".bk-next");
    var count = box.querySelector(".bk-count");
    var full = box.querySelector(".bk-full");
    var thumbs = box.querySelector(".bk-thumbs");
    var free = box.querySelectorAll(".bk-page:not(.bk-locked)").length;
    var total = parseInt((count.textContent.match(/of (\d+)/) || [])[1], 10) || pages.length;
    var current = 0, ticking = false;
    var word = /^Free/.test(count.textContent) ? "free preview" : "preview";   // free guides say "Preview"

    function step() {
      return pages.length > 1 ? pages[1].offsetLeft - pages[0].offsetLeft : strip.clientWidth;
    }
    function show(i) {
      current = i;
      var locked = i >= free;
      count.textContent = locked
        ? "Page " + (i + 1) + " of " + total + ": in the full booklet"
        : "Page " + (i + 1) + " of " + total + " (" + word + ")";
      prev.disabled = i <= 0;
      next.disabled = i >= pages.length - 1;
      if (thumbs) {
        var buttons = thumbs.querySelectorAll(".bk-thumb");
        for (var k = 0; k < buttons.length; k++) {
          if (k === i) { buttons[k].setAttribute("aria-current", "true"); } else { buttons[k].removeAttribute("aria-current"); }
        }
      }
    }
    function go(i) {
      i = Math.max(0, Math.min(pages.length - 1, i));
      strip.scrollTo({ left: i * step(), behavior: reduce ? "auto" : "smooth" });
      show(i);
    }
    function onScroll() {
      if (ticking) { return; }
      ticking = true;
      requestAnimationFrame(function () {
        ticking = false;
        var i = Math.round(strip.scrollLeft / step());
        if (i !== current) { show(i); }
      });
    }

    prev.hidden = false; next.hidden = false; thumbs.hidden = false;
    prev.addEventListener("click", function () { go(current - 1); });
    next.addEventListener("click", function () { go(current + 1); });
    strip.addEventListener("scroll", onScroll, { passive: true });
    strip.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); go(current + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(current - 1); }
    });
    thumbs.addEventListener("click", function (e) {
      var b = e.target.closest(".bk-thumb");
      if (b) { go(parseInt(b.getAttribute("data-page"), 10) - 1); }
    });

    if (document.fullscreenEnabled && full) {
      full.hidden = false;
      full.addEventListener("click", function () {
        if (document.fullscreenElement) { document.exitFullscreen(); } else { box.requestFullscreen(); }
      });
      document.addEventListener("fullscreenchange", function () {
        var on = document.fullscreenElement === box;
        full.textContent = on ? "Exit full screen" : "Full screen";
        requestAnimationFrame(function () { strip.scrollTo({ left: current * step(), behavior: "auto" }); });
      });
    }
    show(0);
  }

  var boxes = document.querySelectorAll("[data-booklet-viewer]");
  for (var n = 0; n < boxes.length; n++) { init(boxes[n]); }
})();
