/* Page view count. Tell /api/views that the page was loaded (every load counts, reloads included). The total is
   shown only on pages with a <p data-view-count> element: news, blog and unit tests. To show it on more pages, add one.
   No cookie or browser storage is used. The count stays hidden if the request fails (for example on a
   preview copy of the site that has no counter). */
(function () {
  "use strict";
  var el = document.querySelector("[data-view-count]");
  if (!window.fetch) return;

  // The quiz games call this each time a game starts. It is kept apart from the page views and never shown.
  window.countPlay = function () {
    fetch("/api/views", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: location.pathname, play: true })
    }).catch(function () { /* offline: the game carries on */ });
  };

  fetch("/api/views", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ path: location.pathname })
  })
    .then(function (response) { return response.ok ? response.json() : null; })
    .then(function (data) {
      if (!el || !data || !data.count) return;   // no element: counted, not shown
      el.textContent = data.count.toLocaleString("en-GB") + (data.count === 1 ? " view" : " views");
      el.hidden = false;
    })
    .catch(function () { /* offline or no counter: leave the count hidden */ });
})();
