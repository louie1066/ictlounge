/* Page view count. On news, gaming news, blog and unit test pages, tell /api/views that the page was loaded
   (every load counts, reloads included) and show the total in the <p data-view-count> element.
   No cookie or browser storage is used. The count stays hidden if the request fails (for example on a
   preview copy of the site that has no counter). */
(function () {
  "use strict";
  var el = document.querySelector("[data-view-count]");
  if (!el || !window.fetch) return;

  fetch("/api/views", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ path: location.pathname })
  })
    .then(function (response) { return response.ok ? response.json() : null; })
    .then(function (data) {
      if (!data || !data.count) return;
      el.textContent = data.count.toLocaleString("en-GB") + (data.count === 1 ? " view" : " views");
      el.hidden = false;
    })
    .catch(function () { /* offline or no counter: leave the count hidden */ });
})();
