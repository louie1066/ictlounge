/* The Python phone test (/data-python-test.html): a data page with six cells, and a list of times to copy. Not a page for visitors. */
(function () {
  "use strict";
  var KEY = "computelounge-python-test", box = document.getElementById("data-test-results"), lines = [], runs = {}, t0 = performance.now();
  var past = "";
  try { past = localStorage.getItem(KEY) || ""; } catch (e) { /* private window */ }
  function draw() {
    var now = lines.concat(Object.keys(runs).map(function (k) { return "Cell " + k + ": " + runs[k]; })).join("\n");
    box.textContent = navigator.userAgent + "\nMemory: " + (navigator.deviceMemory ? navigator.deviceMemory + " GB or more" : "not told") + "\n\nThis start\n" + now + (past ? "\n\nThe start before\n" + past : "");
    try { localStorage.setItem(KEY, now); } catch (e) { /* only for this page then */ }
  }
  document.getElementById("data-test-copy").addEventListener("click", function () {
    var b = this;
    navigator.clipboard.writeText(box.textContent).then(function () { b.textContent = "Copied"; }, function () { b.textContent = "Select the text and copy it"; });
  });
  function file(name) { return fetch("files/data-course-3/" + name).then(function (r) { if (!r.ok) { throw new Error(name); } return r; }); }
  function bytes(r) { return r.arrayBuffer().then(function (b) { return new Uint8Array(b); }); }
  Promise.all([file("rain.csv").then(bytes), file("trips.csv.gz").then(bytes).then(function (b) {
    return b[0] === 0x1f && b[1] === 0x8b ? new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer().then(function (u) { return new Uint8Array(u); }) : b;
  })]).then(function (f) {
    window.DataPy.page(document.getElementById("data-test"), {
      packages: ["pandas"],
      files: { "rain.csv": f[0], "trips.csv": f[1] },
      cells: [
        "import pandas as pd\nrain = pd.read_csv(\"rain.csv\")\nrain",
        "wet = rain[\"rain_mm\"] > 0\nprint(\"Days with rain:\", wet.sum())\nrain[\"rain_mm\"].mean()",
        "trips = pd.read_csv(\"trips.csv\")\nplace = \"Harbour\"\nhere = trips[\"station\"] == place\ntrips[here]",
        "g = trips.groupby(\"station\")\ng[\"minutes\"].agg([\"count\", \"mean\"])",
        { code: "rain[\"Rain_mm\"].sum()", skip: true },
        { code: "n = 0\nwhile True:\n    n = n + 1", skip: true }
      ],
      onstate: function (name, info) {
        if (name === "ready") { lines.push("Ready after " + (info.ms / 1000).toFixed(1) + " s (page open for " + ((performance.now() - t0) / 1000).toFixed(1) + " s)"); draw(); }
        if (name === "stopped" || name === "failed") { lines.push(name + " " + (info.message || info.why || "")); draw(); }
      },
      onrun: function (n, r) { runs[n] = r.ended ? "ended by " + r.ended : r.broken ? "out of memory" : (r.ms / 1000).toFixed(2) + " s" + (r.error ? ", " + r.error.type : ""); draw(); }
    });
  }).catch(function (e) { box.textContent = "A file could not be opened: " + e.message; });
}());
