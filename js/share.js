/* Share buttons on lesson, news, blog and tool pages. On a phone the button opens the browser's own share sheet.
   Elsewhere it opens a menu: "Copy link" copies the page address; the other options are plain links to that
   service, opened when pressed. The site keeps nothing. */
(function () {
  "use strict";

  var widgets = document.querySelectorAll("[data-share-widget]");
  Array.prototype.forEach.call(widgets, function (w) {
    var open = w.querySelector("[data-share-open]");
    var menu = w.querySelector("[data-share-menu]");
    var status = document.querySelector("[data-share-status]");   // the message line under the title row
    var copy = w.querySelector("[data-share-copy]");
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

    // A phone with a share sheet gets that sheet. If it cannot open, the menu opens instead.
    var phone = window.matchMedia && window.matchMedia("(pointer: coarse)").matches;
    open.addEventListener("click", function () {
      say("");
      if (phone && navigator.share) {
        navigator.share({ title: title, url: url }).catch(function (err) {
          if (err && err.name === "AbortError") { return; } // the reader closed the sheet: say nothing
          setOpen(true);
        });
        return;
      }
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

  });
})();
