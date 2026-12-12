/* Share buttons on lesson, news, blog and tool pages. The button opens a menu of links.
   "Copy link" copies the page address; "More options" opens the browser's own share sheet, where it has one.
   The other options are plain links to that service, opened when pressed. The site keeps nothing. */
(function () {
  "use strict";

  var widgets = document.querySelectorAll("[data-share-widget]");
  Array.prototype.forEach.call(widgets, function (w) {
    var open = w.querySelector("[data-share-open]");
    var menu = w.querySelector("[data-share-menu]");
    var status = w.querySelector("[data-share-status]");
    var copy = w.querySelector("[data-share-copy]");
    var native = w.querySelector("[data-share-native]");
    var url = w.getAttribute("data-share-url");
    var title = w.getAttribute("data-share-title");

    function setOpen(state) {
      menu.hidden = !state;
      open.setAttribute("aria-expanded", state ? "true" : "false");
    }

    function say(text) { status.textContent = text; }

    // Copies the address with the clipboard API; if that is not allowed, uses a hidden text box instead.
    function copyLink() {
      function done() {
        say("Link copied. You can paste it anywhere.");
        setOpen(false);
      }
      function fallback() {
        var box = document.createElement("textarea");
        box.value = url;
        box.setAttribute("readonly", "");
        box.style.position = "fixed";
        box.style.opacity = "0";
        document.body.appendChild(box);
        box.select();
        var ok = false;
        try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
        document.body.removeChild(box);
        if (ok) { done(); } else { say("Could not copy automatically. Copy the address from your browser's address bar."); }
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(done, fallback);
      } else {
        fallback();
      }
    }

    open.addEventListener("click", function () {
      say("");
      setOpen(menu.hidden);
    });

    // Close the menu when the reader clicks elsewhere or presses Escape (focus goes back to the button).
    document.addEventListener("click", function (e) {
      if (!w.contains(e.target)) { setOpen(false); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !menu.hidden) {
        setOpen(false);
        open.focus();
      }
    });

    copy.addEventListener("click", copyLink);

    // Links to other services close the menu once pressed.
    Array.prototype.forEach.call(menu.querySelectorAll("a"), function (a) {
      a.addEventListener("click", function () { setOpen(false); });
    });

    // Only show "More options" where the browser has a share sheet.
    if (native && navigator.share) {
      native.hidden = false;
      native.querySelector("button").addEventListener("click", function () {
        setOpen(false);
        navigator.share({ title: title, url: url }).catch(function () { /* cancelled: nothing to do */ });
      });
    }
  });
})();
