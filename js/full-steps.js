/* Full screen tasks with the instructions on the left (all courses except Code with Clackety, which has its own version).
   When a task fills the screen and the window is wide enough, this script puts a panel on the left of it: the Cheat sheet button and a
   Hide / Show instructions button, then the step title, the instructions, the list of checks, the hint, the help, Submit and the result.

   Nothing is copied. The real parts of the page are moved into the panel, so their buttons keep working, and each one leaves a
   placeholder (an HTML comment) behind. Leaving full screen or making the window small puts every part back.
   With the instructions hidden, Submit and the result are back in the editor. A Submit that does not pass shows the instructions again,
   because the red notes are there.
   The panel sits inside the full screen box, because the browser's own full screen shows only what is inside that box.

   How it notices full screen: every editor changes a class on <html> when full screen starts or ends (hc-full-open, lg-no-scroll,
   c3-no-scroll). This script watches <html>, then looks for a box that matches VIEWS below.

   For an editor that needs something else (nothing here is needed by js/html-course.js):
   - VIEWS: add a line for a tool with another full screen class. "box" is the selector of the element that fills the screen,
     "button" its full screen button.
   - data-fs-keep on an element: it stays where it is.
   - The box gets the classes fs-on (this script is in charge) and fs-open (the instructions show), for the CSS in css/full-steps.css.
   - After every change of the room beside the panel the window gets a "resize" event, so boards and previews measure again.
   - window.FullSteps.refresh() moves the parts again, for an editor that built a new Submit button or result box in full screen. */
(function () {
  "use strict";

  var VIEWS = [{ box: "[data-pc-task].hc-full", button: ".hc-fullbtn" },
    { box: ".lg--full", button: "[data-full]" },           // flowchart boards
    { box: ".c3--full", button: "[data-act=full]" }];      // 3D design
  var WIDE = window.matchMedia("(min-width: 1100px) and (min-height: 480px)");   // the same as in css/full-steps.css and Code with Clackety
  var OVER = "#pc-cheat, .pc-cheat-shade, .image-viewer";   // these open on top of the page: in full screen they must be inside the box
  var now = null;   // the task in full screen: { box, button, task, panel, head, body, foot, next, toggle, words, marks, raised, watcher, top }
                    // words, marks and raised are lists of moved parts: the instructions, Submit with the result, and the cheat sheet
  var pageTop = 0;   // how far the page was scrolled before full screen

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text) { e.textContent = text; }
    return e;
  }

  /* Moves node to the end of place, and notes in list where it came from. */
  function move(node, place, list) {
    var mark = document.createComment("full-steps");
    node.parentNode.insertBefore(mark, node);
    place.appendChild(node);
    list.push({ node: node, mark: mark });
  }
  function putBack(list) {
    list.splice(0).forEach(function (m) {
      if (m.mark.parentNode) { m.mark.parentNode.replaceChild(m.node, m.mark); } else { m.node.remove(); }   // no placeholder: the editor has drawn that part again
    });
  }
  /* The elements of parent that come before the one holding inner. */
  function before(parent, inner) {
    var list = [];
    for (var c = parent.firstElementChild; c && !c.contains(inner); c = c.nextElementSibling) { list.push(c); }
    return list;
  }

  function fill() {   // the parts go into the panel
    var step = now.task.closest("[data-pc-step]"), mount = now.task.querySelector("[data-pc-editor]");
    function take(nodes, place, list) {
      nodes.forEach(function (n) { if (!now.panel.contains(n) && !n.contains(now.panel) && !n.matches("[data-fs-keep], script, noscript")) { move(n, place, list); } });
    }
    take(before(step, now.task).concat(before(now.task, mount)), now.body, now.words);
    take(now.task.querySelectorAll(".pc-ladder"), now.body, now.words);
    take(now.task.querySelectorAll(".pc-submit"), now.foot, now.marks);
    take(now.task.querySelectorAll(".pc-result"), now.foot, now.marks);
    now.foot.appendChild(now.next);   // under the result
    now.watcher.disconnect();
    now.foot.querySelectorAll(".pc-result").forEach(function (n) { now.watcher.observe(n, { attributes: true, attributeFilter: ["class", "hidden"], childList: true }); });
  }
  /* After a Submit: the result is in view, and so is the first red note. The page does not move. */
  function marked() {
    var result = now && now.task.querySelector(".pc-result");
    if (!result || result.hidden) { return; }
    if (!now.box.classList.contains("fs-open")) {
      if (!result.classList.contains("is-fail")) { return; }
      draw(true);
      measure();
    }
    now.foot.scrollTop = Math.max(0, result.offsetTop - now.foot.offsetTop - 8);
    var bad = now.body.querySelector("li.is-fail");
    if (!bad) { return; }
    var r = bad.getBoundingClientRect(), v = now.body.getBoundingClientRect();
    if (r.top < v.top || r.bottom > v.bottom) { now.body.scrollTop += r.top - v.top - 40; }
  }

  function draw(open) {
    now.box.classList.toggle("fs-open", open);
    now.body.hidden = now.foot.hidden = !open;
    now.toggle.textContent = open ? "Hide instructions" : "Show instructions";
    if (open) { fill(); } else { putBack(now.marks); }
  }
  function measure() { window.dispatchEvent(new Event("resize")); }
  function shut() {   // closes the cheat sheet or the enlarged picture; true if one was open
    var was = false;
    now.raised.forEach(function (m) {
      var x = m.node.querySelector(".calc-close, .image-viewer-close");
      if (x && !m.node.hidden) { was = true; x.click(); }
    });
    return was;
  }

  function enter(view, box) {
    var task = box.closest("[data-pc-task]");
    now = { box: box, button: view.button, task: task, words: [], marks: [], raised: [], watcher: new MutationObserver(marked), top: pageTop };
    now.panel = el("section", "fs-panel");
    now.panel.setAttribute("aria-label", "Task instructions");
    now.head = el("div", "fs-head");
    now.body = el("div", "fs-body");
    now.body.tabIndex = 0;   // the arrow keys scroll it
    now.foot = el("div", "fs-foot");
    now.next = el("p", "fs-next", "Exit full screen to carry on with the lesson.");   // shows after a pass
    now.toggle = el("button", "quiz-button pdf-secondary fs-toggle");
    now.toggle.type = "button";
    now.toggle.addEventListener("click", function () { draw(!now.box.classList.contains("fs-open")); measure(); });
    [now.head, now.body, now.foot].forEach(function (n) { now.panel.appendChild(n); });
    var fab = document.querySelector(".pc-cheat-fab");
    if (fab) { move(fab, now.head, now.raised); }
    now.head.appendChild(now.toggle);
    box.insertBefore(now.panel, box.firstChild);
    document.querySelectorAll(OVER).forEach(function (n) { move(n, box, now.raised); });
    box.classList.add("fs-on");
    draw(true);
    measure();
  }
  function leave() {
    var was = now, full = was.box.matches(VIEWS.map(function (v) { return v.box; }).join(", "));   // still full screen: only the window got smaller
    var focus = document.activeElement, mine = was.panel.contains(focus) || was.raised.some(function (m) { return m.node.contains(focus); });
    shut();
    was.watcher.disconnect();
    [was.marks, was.words, was.raised].forEach(putBack);
    was.panel.remove();
    was.box.classList.remove("fs-on", "fs-open");
    now = null;
    var button = was.box.querySelector(was.button);
    if (!full) {   // the page is where it was, with the full screen button in view
      var place = function () {
        window.scrollTo({ top: was.top, behavior: "instant" });
        if (button) { button.scrollIntoView({ block: "nearest", behavior: "instant" }); }
      };
      place();
      if (document.fullscreenElement) { document.addEventListener("fullscreenchange", place, { once: true }); }   // the browser is still closing its full screen
    }
    if (mine) {   // moving a part takes the focus away from it
      var to = full && focus.isConnected && focus.getClientRects().length ? focus : button;
      if (to) { to.focus({ preventScroll: true }); }
    }
    measure();
  }

  function look() {
    var view = null, box = null;
    if (WIDE.matches) { VIEWS.some(function (v) { box = document.querySelector(v.box); view = v; return box; }); }
    if (box && !box.closest("[data-pc-task]")) { box = null; }   // an example, not a task
    if (now && now.box !== box) { leave(); }
    if (box && !now) { enter(view, box); }
  }
  new MutationObserver(look).observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
  WIDE.addEventListener("change", look);

  window.addEventListener("click", function () { if (!now) { pageTop = window.scrollY; } }, true);   // before the editor starts full screen, which makes the page shorter

  // Esc closes an open cheat sheet first. Without this the editor would leave full screen at the same time.
  // (In the browser's own full screen, Esc belongs to the browser and always leaves full screen.)
  window.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && now && !document.fullscreenElement && shut()) { e.stopImmediatePropagation(); }
  }, true);

  window.FullSteps = { views: VIEWS, refresh: function () { if (now && now.box.classList.contains("fs-open")) { fill(); measure(); } } };
}());
