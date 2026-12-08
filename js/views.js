/* Page view count. GoatCounter (the script tag at the end of the page) counts the visit. This file asks GoatCounter for
   the total for this page and shows it in the <p data-view-count> element on lesson and weekly news pages.
   The count stays hidden if it cannot be loaded (for example when a visitor's ad blocker blocks GoatCounter). */
(function () {
  "use strict";
  var el = document.querySelector("[data-view-count]");
  var tag = document.querySelector("script[data-goatcounter]");
  if (!el || !tag) return;
  var base = tag.getAttribute("data-goatcounter").replace(/\/count$/, "");

  function pagePath() {
    try {
      if (window.goatcounter && window.goatcounter.get_data) {
        var data = window.goatcounter.get_data();
        if (data && data.p) return data.p;
      }
    } catch (e) { /* fall back to the address of the page */ }
    return location.pathname;
  }

  function show() {
    fetch(base + "/counter/" + encodeURIComponent(pagePath()) + ".json", { headers: { Accept: "application/json" } })
      .then(function (response) { return response.ok ? response.json() : null; })
      .then(function (data) {
        if (!data || !data.count) return;
        el.textContent = data.count + (data.count === "1" ? " view" : " views");
        el.hidden = false;
      })
      .catch(function () { /* blocked or offline: leave the count hidden */ });
  }

  // Wait until the page and GoatCounter's script have loaded, then a moment for the visit to be recorded.
  function start() { setTimeout(show, 1000); }
  if (document.readyState === "complete") start();
  else window.addEventListener("load", start);
})();
