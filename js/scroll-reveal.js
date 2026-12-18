/* Shared "glide to the result" helpers for the HTML, CSS and JavaScript Editor and the Python Editor (Tools menu).
   They do the same job as the helpers in js/py-course.js that the course editors use: on a phone, close the soft keyboard,
   then scroll smoothly just far enough to show the preview or output below the header.
   window.ScrollReveal = { keyboardOpen, closeKeyboard, reveal, revealAboveKeyboard, pause, REDUCE }. */
(function () {
  "use strict";

  var REDUCE = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

  // True if a text box had focus (the keyboard then needs a moment to close). Radio buttons do not open a keyboard.
  function closeKeyboard() {
    var a = document.activeElement;
    if (a && (a.tagName === "TEXTAREA" || a.tagName === "INPUT") && a.type !== "radio") { a.blur(); return true; }
    return false;
  }

  // Soft keyboard detection: the visible height shrinks while the keyboard is open (visualViewport on iOS, the window on Android).
  // The tallest height seen for this screen width is remembered; much less than that means the keyboard is up or still closing.
  function viewH() { return window.visualViewport ? window.visualViewport.height : window.innerHeight; }
  var maxView = viewH(), lastW = window.innerWidth;
  function noteView() {
    if (window.innerWidth !== lastW) { lastW = window.innerWidth; maxView = viewH(); }   // rotated or resized: start again
    else if (viewH() > maxView) { maxView = viewH(); }
  }
  window.addEventListener("resize", noteView);
  if (window.visualViewport) { window.visualViewport.addEventListener("resize", noteView); }
  function keyboardOpen() { noteView(); return viewH() < maxView - 120; }

  // Calls fn once the visible height has stopped changing (keyboard fully closed), after at least minWait ms, at most about 1.5 s.
  function waitForViewport(fn, minWait) {
    var last = viewH(), stable = 0, t0 = Date.now();
    (function tick() {
      setTimeout(function () {
        var h = viewH(), spent = Date.now() - t0;
        if (Math.abs(h - last) < 1) { stable++; } else { stable = 0; last = h; }
        if ((stable >= 2 && spent >= minWait && !keyboardOpen()) || spent > 1500) { fn(); } else { tick(); }
      }, 100);
    })();
  }

  // The part of the page the visitor can see, in getBoundingClientRect numbers: below the header, above the keyboard.
  function visibleBox() {
    var vv = window.visualViewport;
    var vTop = vv ? vv.offsetTop : 0, vH = viewH();
    var head = document.querySelector(".site-header");
    var top = Math.max(vTop, head ? head.getBoundingClientRect().bottom : 0) + 12;
    return { top: top, bottom: vTop + vH - 12 };
  }

  // Where to scroll so rectangle r is in view, or null if it already is.
  function scrollFor(r) {
    var v = visibleBox();
    if (r.top < v.top || r.height > v.bottom - v.top) { return window.scrollY + r.top - v.top; }   // above the screen, or taller than it: show its top
    if (r.bottom > v.bottom) { return window.scrollY + r.bottom - v.bottom; }                      // below the screen: show its bottom edge
    return null;
  }

  // Resolves when a smooth scroll has stopped (the page has not moved for 3 checks), at most about 1 s.
  function scrollSettled() {
    return new Promise(function (done) {
      var last = window.scrollY, still = 0, t0 = Date.now();
      (function tick() {
        setTimeout(function () {
          if (Math.abs(window.scrollY - last) < 1) { still++; } else { still = 0; last = window.scrollY; }
          if (still >= 3 || Date.now() - t0 > 1000) { done(); } else { tick(); }
        }, 50);
      })();
    });
  }

  // Scrolls straight away; resolves true (after the scroll ends) if the page moved. from: an element just above target (its heading)
  // that should be in view too.
  function scrollToNow(target, from) {
    if (!target || target.hidden || !target.getClientRects().length) { return Promise.resolve(false); }
    var r = target.getBoundingClientRect();
    if (from && from.getClientRects().length) {
      var f = from.getBoundingClientRect();
      r = { top: Math.min(f.top, r.top), bottom: r.bottom, height: r.bottom - Math.min(f.top, r.top) };
    }
    var y = scrollFor(r);
    if (y === null) { return Promise.resolve(false); }
    window.scrollTo({ top: Math.max(0, y), behavior: REDUCE ? "auto" : "smooth" });
    return scrollSettled().then(function () { return true; });
  }

  // Scrolls just enough to show target below the header, smoothly. Waits first if the keyboard is up or closing.
  // Resolves true once the page has stopped moving (false if nothing needed to move and no keyboard closed).
  function reveal(target, wait, from) {
    return new Promise(function (done) {
      if (!target) { done(false); return; }
      var closing = wait || keyboardOpen();
      var go = function () { scrollToNow(target, from).then(function (moved) { done(moved || closing); }); };
      if (closing) { waitForViewport(go, wait ? 300 : 0); } else { setTimeout(go, 30); }
    });
  }

  // Calls fn when the visible height has stopped changing (the keyboard has finished opening or closing), 250 ms to 1.2 s.
  function waitForSettle(fn) {
    var last = viewH(), stable = 0, t0 = Date.now();
    (function tick() {
      setTimeout(function () {
        var h = viewH(), spent = Date.now() - t0;
        if (Math.abs(h - last) < 1) { stable++; } else { stable = 0; last = h; }
        if ((stable >= 2 && spent >= 250) || spent > 1200) { fn(); } else { tick(); }
      }, 100);
    })();
  }

  // For a box the visitor is about to type in: once the keyboard has finished opening, scroll just far enough that the box
  // (and its heading, from) sits above the keyboard. A slow keyboard is handled too: if the visible height changes again within
  // the next 2.5 seconds, it scrolls again. Safe to call again, for example when the box is tapped.
  function revealAboveKeyboard(target, from) {
    var again = null;
    var go = function () { waitForSettle(function () { if (target.isConnected) { scrollToNow(target, from); } }); };
    var onResize = function () { clearTimeout(again); again = setTimeout(go, 150); };
    window.addEventListener("resize", onResize);
    if (window.visualViewport) { window.visualViewport.addEventListener("resize", onResize); }
    setTimeout(function () {
      clearTimeout(again);
      window.removeEventListener("resize", onResize);
      if (window.visualViewport) { window.visualViewport.removeEventListener("resize", onResize); }
    }, 2500);
    go();
  }

  function pause(ms) { return new Promise(function (done) { setTimeout(done, ms); }); }

  window.ScrollReveal = { keyboardOpen: keyboardOpen, closeKeyboard: closeKeyboard, reveal: reveal, revealAboveKeyboard: revealAboveKeyboard, pause: pause, REDUCE: REDUCE };
})();
