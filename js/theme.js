/* Theme handling.
   Runs in <head> so the right theme is set before the page paints (no flash).
   Order of preference: saved choice in localStorage, then light mode. The visitor's system setting is
   not used, so the site opens in light mode on every device until someone picks dark (v201). */
(function () {
  var KEY = "fixwise-theme";
  var root = document.documentElement;

  var saved = null;
  try {
    saved = localStorage.getItem(KEY);
  } catch (e) {
    /* Storage blocked: the site opens in light mode. */
  }
  root.setAttribute("data-theme", saved || "light");
  // Lets the CSS switch to the phone menu only when JavaScript is available to open it.
  root.classList.add("js");

  // Every page opens at the top, also after a refresh: the browser must not restore an old scroll position.
  // Set here in <head>, before the page can be scrolled. A script that runs later must not call scrollTo(0, 0):
  // on a slow connection the visitor is already reading, and it pulls the page back up.
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";

  document.addEventListener("DOMContentLoaded", function () {
    var btn = document.getElementById("themeToggle");
    if (!btn) return;

    function refreshLabel() {
      var current = root.getAttribute("data-theme");
      // The button shows the mode it will switch to (the CSS picks the sun or moon icon from
      // the data-theme attribute); here only the accessible name changes.
      btn.setAttribute(
        "aria-label",
        current === "light" ? "Switch to dark mode" : "Switch to light mode"
      );
    }

    btn.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem(KEY, next);
      } catch (e) {
        /* Not saved, but the switch still works for this visit. */
      }
      refreshLabel();
    });

    refreshLabel();
  });
})();
