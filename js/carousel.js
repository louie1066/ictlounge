/* Home page picture carousel (markup: generate.py home_carousel(); styles: css/styles.css, v316 block).
   Shows each picture for 5 seconds, then cross-fades to the next, in the order they appear in the page.
   The arrows move one picture at a time and restart the 5 seconds. The pause button stops and starts the rotation. */
(function () {
  var root = document.querySelector("[data-carousel]");
  if (!root) return;
  var slides = Array.prototype.slice.call(root.querySelectorAll(".carousel-slide"));
  if (slides.length < 2) return;

  var DELAY = 5000; // milliseconds each picture stays on screen
  var viewport = root.querySelector(".carousel-viewport");
  var prev = root.querySelector(".carousel-prev");
  var next = root.querySelector(".carousel-next");
  var toggle = root.querySelector(".carousel-toggle");
  var index = 0;
  var timer = null;
  var userPaused = false;   // set by the pause button
  var focusPaused = false;  // keyboard focus is inside the carousel
  var hoverPaused = false;  // mouse pointer is over the carousel
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion) userPaused = true; // no automatic movement for visitors who ask for less motion

  // Shows slide n (wrapping round at both ends) and hides the others from screen readers.
  function show(n) {
    index = (n + slides.length) % slides.length;
    slides.forEach(function (slide, i) {
      var active = i === index;
      slide.classList.toggle("is-active", active);
      slide.setAttribute("aria-hidden", active ? "false" : "true");
    });
  }

  function running() {
    return !userPaused && !focusPaused && !hoverPaused && !document.hidden;
  }

  // (Re)starts the 5 second timer. Called after every change, so a manual click always gets a full 5 seconds.
  function schedule() {
    clearTimeout(timer);
    timer = null;
    if (!running()) return;
    timer = setTimeout(function () {
      show(index + 1);
      schedule();
    }, DELAY);
  }

  // Screen readers are told about changes only when the rotation is not automatic.
  function update() {
    root.classList.toggle("is-paused", userPaused);
    viewport.setAttribute("aria-live", userPaused ? "polite" : "off");
    toggle.setAttribute("aria-label", userPaused ? "Start the slideshow" : "Pause the slideshow");
  }

  prev.addEventListener("click", function () { show(index - 1); schedule(); });
  next.addEventListener("click", function () { show(index + 1); schedule(); });
  toggle.addEventListener("click", function () { userPaused = !userPaused; update(); schedule(); });

  // Pause while a keyboard user is inside the carousel. Only keyboard focus counts (:focus-visible), so a mouse
  // click on an arrow does not stop the rotation.
  root.addEventListener("focusin", function (e) {
    var visible = true;
    try { visible = e.target.matches(":focus-visible"); } catch (err) { /* very old browsers: treat as keyboard */ }
    if (visible) { focusPaused = true; schedule(); }
  });
  root.addEventListener("focusout", function () { focusPaused = false; schedule(); });
  // Pause while the mouse pointer is over the picture, so a visitor can read the caption.
  // Touch screens send no hover, so this only affects mouse and trackpad users.
  root.addEventListener("pointerenter", function (e) {
    if (e.pointerType === "mouse") { hoverPaused = true; schedule(); }
  });
  root.addEventListener("pointerleave", function (e) {
    if (e.pointerType === "mouse") { hoverPaused = false; schedule(); }
  });

  // Swipe left or right on a touch screen to move one picture (item 5). A short movement is ignored,
  // so a normal tap or a scroll up or down the page does not change the picture.
  var startX = null;
  var startY = null;
  viewport.addEventListener("touchstart", function (e) {
    startX = e.touches[0].clientX;
    startY = e.touches[0].clientY;
  }, { passive: true });
  viewport.addEventListener("touchend", function (e) {
    if (startX === null) return;
    var dx = e.changedTouches[0].clientX - startX;
    var dy = e.changedTouches[0].clientY - startY;
    startX = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.5) {
      show(dx < 0 ? index + 1 : index - 1);
      schedule();
    }
  }, { passive: true });

  // Do not run in a background tab; start a fresh 5 seconds when the visitor comes back.
  document.addEventListener("visibilitychange", schedule);

  // The first slide is marked active in the HTML (so it shows without JavaScript). Clear that here and reflow,
  // so show(0) below is a real change and the slow zoom runs from the start, as it does for the other slides.
  // The CSS holds a zoomed picture for 1.2 seconds before it resets, so the reset is made instant here.
  var pictures = slides.map(function (slide) { return slide.querySelector("img"); });
  slides.forEach(function (slide) { slide.classList.remove("is-active"); });
  pictures.forEach(function (img) { if (img) img.style.transition = "none"; });
  void root.offsetWidth;                       // picture is now at normal size
  pictures.forEach(function (img) { if (img) img.style.transition = ""; });
  void root.offsetWidth;
  show(0);                                     // zoom starts from normal size
  update();
  schedule();
})();
